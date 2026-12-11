"""
smtp_engine.py - SMTP RCPT availability engine for the Erebus Hi2 bot.

Drop-in replacement for the captcha/proxy engine. Exposes the same
check_hi2_email(email) -> 'taken' | 'not_taken' | 'unknown'.

Verdicts come from the SMTP reply TEXT (both outcomes share 550):
    250 Accepted ............................ exists -> taken
    550 ... blocked by the FakeMail User .... exists -> taken
    550 ... does not exist / deleted ........ free   -> not_taken
No captcha, no proxies.

Thread-safe: bulk mode calls check_hi2_email from several threads; they share
a small pool of reusable SMTP sessions per domain and one global rate limiter.
"""
import json
import re
import smtplib
import socket
import threading
import time
import urllib.error
import urllib.request

try:
    import dns.resolver
    HAVE_DNS = True
except ImportError:
    HAVE_DNS = False

# ───────────────────────── settings ─────────────────────────
MX_HOST = "mx.checker.in"          # fallback if DNS lookup fails
HELO = "mx.google.com"
SENDER = "postmaster@gmail.com"
MX_TTL = 3600
TIMEOUT = 15.0
RETRIES = 2
RATE = 6.0                         # RCPTs per second, all users combined
MAX_PER_CONN = 250                 # RCPTs before a session reconnects
POOL_PER_DOMAIN = 4                # max parallel SMTP sessions per domain
IDLE_MAX = 25                      # seconds; older idle sessions reconnect
DEBUG_FILE = "smtp_debug.log"      # unrecognised replies are saved here

# The API fallback CREATES the address when it is free (side effect), so it is OFF.
USE_API_FALLBACK = False
MAILGEN = "https://mailgen-65ww.onrender.com/generate"
MAILGEN_KEY = ""                   # put your key here only if you enable the fallback
DOMAIN_ID = {"hi2.in": "1", "telegmail.com": "2"}

_EMAIL_RE = re.compile(r"^[a-z0-9][a-z0-9._%+\-]{0,63}@(hi2\.in|telegmail\.com)$", re.I)

FREE_SIGNALS = ("does not exist", "does not exists", "not exist",
                "deleted his telegram", "deleted their telegram",
                "no such user", "unknown user")
TAKEN_SIGNALS = ("blocked by the fakemail user", "blocked by user", "address blocked",
                 "already exists", "already taken", "mailbox exists")
THROTTLE_SIGNALS = ("too many", "rate limit", "ratelimit", "throttl", "slow down",
                    "try again", "greylist", "temporarily")
THROTTLE_CODES = {421, 450, 451, 452}

STATS = {"taken": 0, "not_taken": 0, "unknown": 0, "throttled": 0}
_stats_lock = threading.Lock()


def _bump(k):
    with _stats_lock:
        STATS[k] = STATS.get(k, 0) + 1


def _dump(why, code, text):
    try:
        with open(DEBUG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {why} code={code} text={text[:300]!r}\n")
    except Exception:
        pass


# ───────────────────────── MX ─────────────────────────
_mx_cache, _mx_lock = {}, threading.Lock()


def resolve_mx(domain):
    now = time.time()
    with _mx_lock:
        hit = _mx_cache.get(domain)
        if hit and hit[1] > now:
            return hit[0]
    mx = None
    if HAVE_DNS:
        try:
            res = dns.resolver.Resolver(configure=True)
            res.timeout, res.lifetime = 4, 4
            ans = sorted(res.resolve(domain, "MX"), key=lambda r: r.preference)
            mx = str(ans[0].exchange).rstrip(".") if ans else None
        except Exception:
            mx = None
    mx = mx or MX_HOST
    with _mx_lock:
        _mx_cache[domain] = (mx, now + MX_TTL)
    return mx


# ───────────────────────── verdict ─────────────────────────
def classify(code, text):
    t = (text or "").lower()
    for sig in FREE_SIGNALS:
        if sig in t:
            return "AVAILABLE"
    for sig in TAKEN_SIGNALS:
        if sig in t:
            return "TAKEN"
    if code == 250:
        return "TAKEN"
    if code in THROTTLE_CODES or any(s in t for s in THROTTLE_SIGNALS):
        return "THROTTLE"
    if code in (550, 551, 552, 553, 554):
        return "TAKEN"
    return "UNKNOWN"


# ───────────────────────── pacing ─────────────────────────
class Pacer:
    """Global token bucket + adaptive backoff."""

    def __init__(self, per_sec):
        self.interval = 1.0 / per_sec if per_sec > 0 else 0.0
        self.lock = threading.Lock()
        self.next_slot = time.time()
        self.pause_until = 0.0
        self.strikes = 0

    def wait(self):
        with self.lock:
            pause = self.pause_until - time.time()
        if pause > 0:
            time.sleep(min(pause, 60))
        if not self.interval:
            return
        with self.lock:
            slot = max(time.time(), self.next_slot)
            self.next_slot = slot + self.interval
        delay = slot - time.time()
        if delay > 0:
            time.sleep(delay)

    def penalise(self):
        with self.lock:
            self.strikes = min(self.strikes + 1, 6)
            back = min(2 ** self.strikes, 60)
            self.pause_until = max(self.pause_until, time.time() + back)
        return back

    def reward(self):
        with self.lock:
            if self.strikes:
                self.strikes -= 1


# ───────────────────────── SMTP session ─────────────────────────
class Session:
    def __init__(self, domain):
        self.domain = domain
        self.smtp = None
        self.in_txn = False
        self.budget = 0
        self.last = 0.0

    def open(self):
        self.close()
        s = smtplib.SMTP(timeout=TIMEOUT)
        s.connect(resolve_mx(self.domain), 25)
        s.ehlo(HELO)
        if s.has_extn("starttls"):
            s.starttls()
            s.ehlo(HELO)
        self.smtp = s
        self.in_txn = False
        self.budget = MAX_PER_CONN
        self.last = time.time()

    def close(self):
        if self.smtp:
            try:
                self.smtp.docmd("QUIT")
                self.smtp.close()
            except Exception:
                pass
        self.smtp = None
        self.in_txn = False

    def _new_txn(self):
        code, txt = self.smtp.mail(SENDER)
        if code // 100 != 2:
            raise smtplib.SMTPSenderRefused(code, txt, SENDER)
        self.in_txn = True

    def rcpt(self, email):
        if self.smtp is not None and time.time() - self.last > IDLE_MAX:
            self.close()                       # stale idle connection -> reconnect
        if self.smtp is None:
            self.open()
        if not self.in_txn:
            self._new_txn()
        code, txt = self.smtp.docmd("RCPT", f"TO:<{email}>")
        text = txt.decode(errors="ignore") if isinstance(txt, bytes) else str(txt or "")
        self.last = time.time()
        if code == 421:
            self.close()
        elif code in (452, 503) and self.in_txn:
            try:
                self.smtp.docmd("RSET")
            except Exception:
                pass
            self.in_txn = False
        self.budget -= 1
        if self.budget <= 0:
            self.close()
        return code, text


class _Pool:
    def __init__(self):
        self.cv = threading.Condition()
        self.idle = {}
        self.count = {}

    def acquire(self, domain):
        with self.cv:
            while True:
                lst = self.idle.get(domain)
                if lst:
                    return lst.pop()
                if self.count.get(domain, 0) < POOL_PER_DOMAIN:
                    self.count[domain] = self.count.get(domain, 0) + 1
                    return Session(domain)
                self.cv.wait(timeout=1)

    def release(self, domain, sess):
        with self.cv:
            self.idle.setdefault(domain, []).append(sess)
            self.cv.notify()


_pool = _Pool()
_pacer = Pacer(RATE)


# ───────────────────────── optional API fallback ─────────────────────────
def _api(email):
    user, domain = email.split("@", 1)
    body = json.dumps({"username": user, "domain": DOMAIN_ID.get(domain, "1"),
                       "on_taken": "error", "max_retry": 0}).encode()
    req = urllib.request.Request(MAILGEN, data=body, method="POST",
                                 headers={"Content-Type": "application/json", "X-API-Key": MAILGEN_KEY})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            p = json.loads(r.read().decode())
        if p.get("error") == "EMAIL_TAKEN" or p.get("success") is False:
            return "TAKEN"
        return "AVAILABLE"
    except urllib.error.HTTPError as e:
        try:
            if "EMAIL_TAKEN" in e.read().decode()[:200]:
                return "TAKEN"
        except Exception:
            pass
        return "UNKNOWN"
    except Exception:
        return "UNKNOWN"


# ───────────────────────── public API used by the bot ─────────────────────────
_MAP = {"TAKEN": "taken", "AVAILABLE": "not_taken"}


def check_hi2_email(email):
    email = (email or "").strip().lower()
    if not _EMAIL_RE.match(email):
        return "unknown"
    domain = email.split("@", 1)[1]
    sess = _pool.acquire(domain)
    status, code, text = "UNKNOWN", None, ""
    try:
        for attempt in range(RETRIES + 1):
            _pacer.wait()
            try:
                code, text = sess.rcpt(email)
                status = classify(code, text)
            except (smtplib.SMTPException, socket.timeout, OSError) as e:
                status, code, text = "UNKNOWN", None, f"session {type(e).__name__}"
                sess.close()
            if status == "THROTTLE":
                _bump("throttled")
                time.sleep(min(_pacer.penalise(), 20))
                continue
            if status != "UNKNOWN":
                _pacer.reward()
                break
            if attempt < RETRIES:
                time.sleep(1.0 + attempt)
        if status == "UNKNOWN" and USE_API_FALLBACK and MAILGEN_KEY:
            status = _api(email)
    except Exception as e:
        status, text = "UNKNOWN", f"error {type(e).__name__}"
    finally:
        _pool.release(domain, sess)
    verdict = _MAP.get(status, "unknown")
    if verdict == "unknown":
        _dump("unrecognised", code, text)
    _bump(verdict)
    return verdict


# ───────────────────────── admin helpers (replace the old proxy ones) ─────────────────────────
def smtp_status():
    with _stats_lock:
        s = dict(STATS)
    return ("<b>SMTP engine</b>\n"
            f"Rate cap: {RATE}/s · sessions/domain: {POOL_PER_DOMAIN}\n"
            f"Taken: {s['taken']} · Free: {s['not_taken']} · Unknown: {s['unknown']} · Throttled: {s['throttled']}")


def px_add(_p, free=False):
    return False       # proxies are not used by the SMTP engine
