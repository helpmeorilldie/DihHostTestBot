#!/usr/bin/env python3
# Erebus — hi2.in mail availability checker
# credit: Haze @Noxmirage
import os
import re
import sys
import json
import time
import html
import random
import string
import sqlite3
import threading
import traceback
import contextlib
import datetime as _dt
from concurrent.futures import ThreadPoolExecutor

import requests
from flask import Flask, send_from_directory
from threading import Thread

# ─────────────────────────────── config ───────────────────────────────
BOT_TOKEN   = os.getenv("BOT_TOKEN", "8554922121:AAEjcD9bvFk-0k_S30gApSAxQqTcc4w6Drg")
API         = f"https://api.telegram.org/bot{BOT_TOKEN}"
OWNER_ID    = 6592441427
ADMIN_IDS   = set()
LOG_CHANNEL = os.getenv("LOG_CHANNEL", "-1004331130989")
CHANNEL     = "https://t.me/linksfromerebus"
UPI_ID      = os.getenv("UPI_ID", "Ahmadammar@fam")
UPI_NAME    = os.getenv("UPI_NAME", "Erebus Premium")
DB_PATH     = os.getenv("DB_PATH", "erebus_checker.sqlite3")
PORT        = int(os.getenv("PORT", "10000"))
CREDIT      = "Haze @Noxmirage"

SUPPORTED_DOMAINS = {"hi2.in", "telegmail.com"}

FREE_DAILY          = 40
BULK_MAX            = 500
CHUNK_SIZE          = 20
CHUNK_COOLDOWN      = 5
LONG_COOLDOWN_EVERY = 60
LONG_COOLDOWN       = 10
UNL_COOLDOWN_EVERY  = 100
UNL_COOLDOWN        = 10
BACKUP_EVERY        = 30 * 60
MAX_PENDING         = 3

PLANS = {
    "p100": {"name": "Premium 100",       "limit": 100,  "days": 7, "price": 21},
    "p200": {"name": "Premium 200",       "limit": 200,  "days": 7, "price": 31},
    "unl":  {"name": "Premium Unlimited", "limit": None, "days": 7, "price": 49},
}

app = Flask(__name__)


@app.route("/")
def home():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    if os.path.exists(p):
        return send_from_directory(os.path.dirname(p), "index.html")
    return "Erebus running", 200


@app.route("/health")
def health():
    return "OK", 200


def _serve():
    app.run(host="0.0.0.0", port=PORT)


def keep_alive():
    Thread(target=_serve, daemon=True).start()


# ─────────────────────────────── database ───────────────────────────────
@contextlib.contextmanager
def db():
    con = sqlite3.connect(DB_PATH, timeout=20)
    con.row_factory = sqlite3.Row
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def init_db():
    with db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY, username TEXT, name TEXT,
            joined_at INTEGER NOT NULL, banned INTEGER DEFAULT 0,
            bonus INTEGER DEFAULT 0, custom_limit INTEGER,
            referred_by INTEGER
        );
        CREATE TABLE IF NOT EXISTS premium(
            user_id INTEGER PRIMARY KEY, plan TEXT, expires_at INTEGER
        );
        CREATE TABLE IF NOT EXISTS usage_daily(
            user_id INTEGER, day TEXT, count INTEGER DEFAULT 0,
            PRIMARY KEY(user_id, day)
        );
        CREATE TABLE IF NOT EXISTS payments(
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
            plan TEXT, amount INTEGER, file_id TEXT,
            status TEXT DEFAULT 'pending', created_at INTEGER,
            decided_at INTEGER, note TEXT
        );
        CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
        """)


_IST = _dt.timezone(_dt.timedelta(hours=5, minutes=30))


def _now():
    return int(time.time())


def _today():
    return _dt.datetime.now(_IST).strftime("%Y-%m-%d")


def _fmt(ts):
    if not ts:
        return "-"
    return _dt.datetime.fromtimestamp(ts, _IST).strftime("%d %b %Y, %I:%M %p IST")


def esc(v):
    return html.escape(str(v))


def is_admin(uid):
    return bool(uid) and (uid == OWNER_ID or uid in ADMIN_IDS)


def get_user(uid):
    with db() as con:
        return con.execute("SELECT * FROM users WHERE user_id=?", (uid,)).fetchone()


def touch_user(uid, name="", username=""):
    with db() as con:
        con.execute(
            "INSERT INTO users(user_id,username,name,joined_at) VALUES(?,?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET username=excluded.username, name=excluded.name",
            (uid, username or "", name or "", _now()),
        )


def is_banned(uid):
    r = get_user(uid)
    return bool(r and r["banned"])


def find_user(token):
    token = token.strip()
    with db() as con:
        if token.lstrip("-").isdigit():
            return con.execute("SELECT * FROM users WHERE user_id=?", (int(token),)).fetchone()
        return con.execute(
            "SELECT * FROM users WHERE lower(username)=?", (token.lstrip("@").lower(),)
        ).fetchone()


def _tag(uid):
    r = get_user(uid)
    if not r:
        return f"<code>{uid}</code>"
    name = esc(r["name"] or "User")
    uname = f" (@{esc(r['username'])})" if r["username"] else ""
    return f'<a href="tg://user?id={uid}">{name}</a>{uname} <code>{uid}</code>'


def plan_info(uid):
    with db() as con:
        r = con.execute("SELECT plan,expires_at FROM premium WHERE user_id=?", (uid,)).fetchone()
    if not r:
        return None, 0
    if r["expires_at"] and r["expires_at"] < _now():
        return None, 0
    if r["plan"] not in PLANS:
        return None, 0
    return r["plan"], r["expires_at"]


def user_limit(uid):
    if is_admin(uid):
        return None
    plan, _ = plan_info(uid)
    if plan:
        return PLANS[plan]["limit"]
    r = get_user(uid)
    if r and r["custom_limit"] is not None:
        return r["custom_limit"]
    return FREE_DAILY


def used_today(uid):
    with db() as con:
        r = con.execute(
            "SELECT count FROM usage_daily WHERE user_id=? AND day=?", (uid, _today())
        ).fetchone()
    return r["count"] if r else 0


def bonus_of(uid):
    r = get_user(uid)
    return int(r["bonus"] or 0) if r else 0


def remaining(uid):
    lim = user_limit(uid)
    if lim is None:
        return None
    return max(0, lim - used_today(uid)) + bonus_of(uid)


def add_usage(uid, n=1):
    lim = user_limit(uid)
    with db() as con:
        r = con.execute(
            "SELECT count FROM usage_daily WHERE user_id=? AND day=?", (uid, _today())
        ).fetchone()
        used = r["count"] if r else 0
        room = 0 if lim is None else max(0, lim - used)
        daily = min(n, room)
        if daily:
            con.execute(
                "INSERT INTO usage_daily(user_id,day,count) VALUES(?,?,?) "
                "ON CONFLICT(user_id,day) DO UPDATE SET count=count+?",
                (uid, _today(), daily, daily),
            )
        rest = n - daily
        if rest:
            con.execute("UPDATE users SET bonus=MAX(0, bonus-?) WHERE user_id=?", (rest, uid))


def grant_premium(uid, key, days=None):
    days = days or PLANS[key]["days"]
    base = _now()
    _, cur = plan_info(uid)
    if cur and cur > base:
        base = cur
    until = base + days * 86400
    with db() as con:
        con.execute(
            "INSERT INTO premium(user_id,plan,expires_at) VALUES(?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET plan=?, expires_at=?",
            (uid, key, until, key, until),
        )
    return until


def drop_premium(uid):
    with db() as con:
        con.execute("DELETE FROM premium WHERE user_id=?", (uid,))


# ─────────────────────────────── telegram ───────────────────────────────
def _call(method, data=None, files=None, timeout=25):
    try:
        if files:
            return requests.post(f"{API}/{method}", data=data or {}, files=files,
                                 timeout=90).json()
        return requests.post(f"{API}/{method}", data=data or {}, timeout=timeout).json()
    except Exception:
        return {}


def send_message(chat_id, text, reply_markup=None, plain=False):
    d = {"chat_id": chat_id, "text": text}
    if not plain:
        d["parse_mode"] = "HTML"
    if reply_markup:
        d["reply_markup"] = json.dumps(reply_markup)
    r = _call("sendMessage", d)
    if not r.get("ok") and "parse" in str(r.get("description", "")).lower():
        d.pop("parse_mode", None)
        d["text"] = re.sub(r"<[^>]+>", "", text)
        r = _call("sendMessage", d)
    return (r.get("result") or {}).get("message_id")


def edit_message(chat_id, message_id, text, reply_markup=None):
    if not message_id:
        return send_message(chat_id, text, reply_markup)
    d = {"chat_id": chat_id, "message_id": message_id, "text": text, "parse_mode": "HTML"}
    if reply_markup:
        d["reply_markup"] = json.dumps(reply_markup)
    r = _call("editMessageText", d)
    if not r.get("ok") and "parse" in str(r.get("description", "")).lower():
        d.pop("parse_mode", None)
        d["text"] = re.sub(r"<[^>]+>", "", text)
        _call("editMessageText", d)
    return message_id


def answer_callback(cb_id, text=None, alert=False):
    d = {"callback_query_id": cb_id}
    if text:
        d["text"] = text
        d["show_alert"] = alert
    _call("answerCallbackQuery", d)


def send_photo(chat_id, photo, caption=""):
    return _call("sendPhoto", {"chat_id": chat_id, "caption": caption,
                               "parse_mode": "HTML"},
                 files={"photo": ("qr.png", photo)})


def send_document(chat_id, name, content, caption=""):
    if isinstance(content, str):
        content = content.encode()
    return _call("sendDocument", {"chat_id": chat_id, "caption": caption},
                 files={"document": (name, content)})


def get_updates(offset=None):
    try:
        r = requests.get(f"{API}/getUpdates",
                         params={"timeout": 30, "offset": offset}, timeout=40)
        return r.json().get("result", [])
    except Exception:
        return []


def log_channel(text, plain=False):
    if LOG_CHANNEL:
        send_message(LOG_CHANNEL, text, plain=plain)


# ═══════════════════════════════════════════════════════════════════════
#  CHECKER — direct, v3 captcha, real /api/custom contract
# ═══════════════════════════════════════════════════════════════════════
HI2_BASE   = "https://hi2.in"
HI2_URL    = HI2_BASE + "/api/custom"
HI2_CONFIG = HI2_BASE + "/api/config"

RECAPTCHA_SITEKEY = "6LfEUPkgAAAAAKTgbMoewQkWBEQhO2VPL4QviKct"
RECAPTCHA_CO      = "aHR0cHM6Ly9oaTIuaW46NDQz"
RECAPTCHA_V       = "XrIDux0s7SoNe6_IHkjGC92W"
RECAPTCHA_ANCHOR  = "https://www.google.com/recaptcha/api2/anchor"
RECAPTCHA_RELOAD  = "https://www.google.com/recaptcha/api2/reload"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

MIN_GAP      = 0.9
BULK_WORKERS = 3
MAX_TRIES    = 4

TAKEN_WORDS   = ("already", "taken", "exist", "in use", "used", "unavailable",
                 "not available", "registered", "occupied", "duplicate", "not free")
FREE_WORDS    = ("available", "is free", "success", "created", "valid", "ok")
CAPTCHA_WORDS = ("captcha", "recaptcha", "token", "verification")
BLOCK_WORDS   = ("rate", "limit", "too many", "busy", "blocked", "forbidden",
                 "cloudflare", "just a moment", "challenge", "try again", "maintenance")

_gap_lock     = threading.Lock()
_log_lock     = threading.Lock()
_last_start   = [0.0]
_block_until  = [0.0]
_captcha_fail = [0]


def _log(msg):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), msg)
    try:
        print(line, flush=True)
    except Exception:
        pass
    try:
        with _log_lock:
            with open("hi2_debug.log", "a", encoding="utf-8") as fh:
                fh.write(line + "\n")
    except Exception:
        pass


def build_session():
    s = requests.Session()
    s.headers.update({
        "User-Agent": UA,
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "Origin": HI2_BASE,
        "Referer": HI2_BASE + "/",
        "sec-ch-ua": '"Chromium";v="131", "Not_A Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "DNT": "1",
    })
    return s


def _warm(s):
    try:
        s.get(HI2_BASE + "/", timeout=20, headers={
            "Sec-Fetch-Dest": "document", "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none", "Upgrade-Insecure-Requests": "1",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        })
    except Exception as e:
        _log("warm err %s" % e)


def _discover_sitekey(s):
    global RECAPTCHA_SITEKEY
    try:
        r = s.get(HI2_BASE + "/", timeout=20)
        m = re.search(r"render=([A-Za-z0-9_\-]{35,45})", r.text or "")
        if m and m.group(1) != RECAPTCHA_SITEKEY:
            RECAPTCHA_SITEKEY = m.group(1)
            _log("sitekey updated %s" % RECAPTCHA_SITEKEY)
    except Exception:
        pass


def _cb():
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(10))


def solve_captcha(s, force_reload=False):
    cb = _cb()
    v = RECAPTCHA_V
    anchor_url = "%s?ar=1&k=%s&co=%s&hl=en&v=%s&size=invisible&cb=%s" % (
        RECAPTCHA_ANCHOR, RECAPTCHA_SITEKEY, RECAPTCHA_CO, RECAPTCHA_V, cb)

    if not force_reload:
        try:
            r = s.get(anchor_url, timeout=25, headers={
                "Sec-Fetch-Dest": "iframe", "Sec-Fetch-Mode": "navigate",
                "Sec-Fetch-Site": "cross-site", "Referer": HI2_BASE + "/",
            })
            page = r.text or ""
            mv = (re.search(r'"v"\s*:\s*"([A-Za-z0-9_\-]{16,})"', page)
                  or re.search(r"&v=([A-Za-z0-9_\-]{16,})", page)
                  or re.search(r"v\s*=\s*'([A-Za-z0-9_\-]{16,})'", page))
            if mv:
                v = mv.group(1)
            mt = re.search(r'id="recaptcha-token"[^>]*value="([^"]+)"', page)
            if mt and mt.group(1):
                return mt.group(1)
            _log("anchor gave no token (%s)" % r.status_code)
        except Exception as e:
            _log("anchor err %s" % e)

    for _ in range(2):
        try:
            r = s.post(RECAPTCHA_RELOAD,
                       params={"k": RECAPTCHA_SITEKEY, "v": v, "co": RECAPTCHA_CO,
                               "hl": "en", "size": "invisible", "reason": "q", "c": cb},
                       data={"v": v, "reason": "q", "c": cb, "k": RECAPTCHA_SITEKEY,
                             "co": RECAPTCHA_CO, "hl": "en", "size": "invisible"},
                       timeout=25, headers={
                           "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                           "X-Requested-With": "XMLHttpRequest",
                           "Origin": "https://www.google.com",
                           "Referer": anchor_url,
                           "Sec-Fetch-Site": "cross-site",
                       })
            t = r.text or ""
            m = (re.search(r'\["rresp","([^"]+)"', t)
                 or re.search(r'"rresp"\s*,\s*"([^"]+)"', t))
            if m and m.group(1):
                return m.group(1)
            _log("reload miss %s %r" % (r.status_code, t[:140]))
        except Exception as e:
            _log("reload err %s" % e)
        time.sleep(0.7)
    return None


def _throttle():
    with _gap_lock:
        now = time.time()
        wait = max(_block_until[0], _last_start[0] + MIN_GAP) - now
        if wait > 0:
            time.sleep(min(wait, 12))
        _last_start[0] = time.time()


def _classify(status, body):
    low = (body or "").lower()
    if status in (401, 403, 429, 503) and not any(w in low for w in ("captcha", "email")):
        return "block", body

    j = None
    try:
        j = json.loads(body)
    except Exception:
        pass

    if isinstance(j, dict):
        if j.get("email") and not j.get("error"):
            return "not_taken", str(j.get("email"))
        for k in ("error", "detail", "message", "msg", "reason", "status"):
            val = j.get(k)
            if val:
                t = str(val).lower()
                if any(w in t for w in CAPTCHA_WORDS):
                    return "captcha", t
                if any(w in t for w in TAKEN_WORDS):
                    return "taken", t
                if any(w in t for w in FREE_WORDS):
                    return "not_taken", t
                if any(w in t for w in BLOCK_WORDS):
                    return "block", t
                return "unknown", t
        for k, val in j.items():
            if isinstance(val, bool):
                kl = k.lower()
                if kl in ("available", "is_available", "free", "is_free"):
                    return ("not_taken" if val else "taken"), "%s=%s" % (k, val)
                if kl in ("exists", "is_taken", "taken", "registered", "used"):
                    return ("taken" if val else "not_taken"), "%s=%s" % (k, val)

    if any(w in low for w in CAPTCHA_WORDS) and status >= 400:
        return "captcha", body
    if any(w in low for w in TAKEN_WORDS):
        return "taken", body
    if status == 200 and any(w in low for w in FREE_WORDS):
        return "not_taken", body
    if any(w in low for w in BLOCK_WORDS):
        return "block", body
    return "unknown", body


def _once(prefix, domain, s, force_reload=False):
    tok = solve_captcha(s, force_reload=force_reload)
    if not tok:
        return "captcha", "no token"
    _throttle()
    try:
        r = s.post(HI2_URL,
                   data={"domain": domain, "prefix": prefix, "recaptcha": tok},
                   timeout=30,
                   headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                            "X-Requested-With": "XMLHttpRequest"})
    except Exception as e:
        return "net", str(e)
    body = (r.text or "")[:1500]
    res, detail = _classify(r.status_code, body)
    _log("%s@%s -> %s %s %r" % (prefix, domain, r.status_code, res, str(detail)[:120]))
    return res, "HTTP %s %s" % (r.status_code, detail)


def check_hi2_email(email):
    email = (email or "").strip().lower()
    if "@" not in email:
        return "invalid"
    prefix, domain = email.split("@", 1)
    if domain not in SUPPORTED_DOMAINS:
        return "unsupported"

    s = build_session()
    _warm(s)
    if _captcha_fail[0] >= 3:
        _discover_sitekey(s)

    for i in range(MAX_TRIES):
        res, detail = _once(prefix, domain, s, force_reload=(i >= 1))
        _log("attempt %d %s -> %s (%s)" % (i + 1, email, res, str(detail)[:120]))
        if res in ("not_taken", "taken"):
            _captcha_fail[0] = 0
            return res
        if res == "captcha":
            _captcha_fail[0] += 1
        if res == "block":
            _block_until[0] = time.time() + (2 ** i) * 2.0
        time.sleep(0.5 + i * 0.4)
    return "unknown"


def _calibrate(email):
    email = (email or "").strip().lower()
    if "@" not in email:
        return "usage: /calibrate name@hi2.in"
    prefix, domain = email.split("@", 1)
    s = build_session()
    _warm(s)
    out = ["sitekey=" + RECAPTCHA_SITEKEY]
    tok = solve_captcha(s)
    out.append("token=" + ("ok len %d" % len(tok) if tok else "FAILED"))
    if not tok:
        return "\n".join(out)
    _throttle()
    try:
        r = s.post(HI2_URL, data={"domain": domain, "prefix": prefix, "recaptcha": tok},
                   timeout=30,
                   headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                            "X-Requested-With": "XMLHttpRequest"})
        out.append("status=" + str(r.status_code))
        out.append("body=" + (r.text or "")[:600])
        out.append("verdict=" + _classify(r.status_code, r.text or "")[0])
    except Exception as e:
        out.append("error=" + str(e))
    return "\n".join(out)


def _selftest():
    time.sleep(3)
    try:
        s = build_session()
        _warm(s)
        _discover_sitekey(s)
        lines = ["api=" + HI2_URL, "sitekey=" + RECAPTCHA_SITEKEY]
        tok = solve_captcha(s)
        lines.append("token=" + ("ok" if tok else "FAILED"))
        if tok:
            try:
                _throttle()
                rc = s.post(HI2_CONFIG, data={"recaptcha": tok}, timeout=25,
                            headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                                     "X-Requested-With": "XMLHttpRequest"})
                lines.append("config=%s %r" % (rc.status_code, (rc.text or "")[:120]))
            except Exception as e:
                lines.append("config=err %s" % e)
            p = "zz" + "".join(random.choice(string.ascii_lowercase) for _ in range(8))
            try:
                _throttle()
                r = s.post(HI2_URL, data={"domain": "hi2.in", "prefix": p, "recaptcha": tok},
                           timeout=30,
                           headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                                    "X-Requested-With": "XMLHttpRequest"})
                lines.append("custom=%s" % r.status_code)
                lines.append("body=" + (r.text or "")[:250].replace("\n", " "))
                lines.append("verdict=" + _classify(r.status_code, r.text or "")[0])
            except Exception as e:
                lines.append("custom=err %s" % e)
        msg = "[selftest] " + " | ".join(lines)
        _log(msg)
        send_message(OWNER_ID, "SELFTEST\n" + msg, plain=True)
    except Exception as e:
        _log("selftest crashed %s" % e)


# ─────────────────────────────── ui ───────────────────────────────
SEP = "──────────────────"


def btn(text, data):
    return {"text": text, "callback_data": data}


def kb(*rows):
    return {"inline_keyboard": [list(r) for r in rows]}


def status_label(res):
    return {
        "not_taken": "✅ FREE",
        "taken": "❌ TAKEN",
        "unknown": "⚠️ UNKNOWN",
        "invalid": "🚫 INVALID",
        "unsupported": "🚫 DOMAIN",
    }.get(res, "⚠️ UNKNOWN")


def main_menu(uid):
    rows = [
        [btn("🔎 Single Check", "mode_single"), btn("📦 Bulk Check", "mode_bulk")],
        [btn("👤 My Account", "account"), btn("💎 Premium", "premium")],
        [btn("🎟 Redeem", "redeem"), btn("❓ Help", "help")],
        [btn("📢 Channel", "channel")],
    ]
    if is_admin(uid):
        rows.insert(0, [btn("🛠 Admin Panel", "admin")])
    return kb(*rows)


def menu_text(uid):
    lim = user_limit(uid)
    left = remaining(uid)
    left_s = "∞" if left is None else left
    lim_s = "∞" if lim is None else lim
    return (
        "<b>𝑬𝒓𝒆𝒃𝒖𝒔°</b>\n"
        f"<blockquote>Hɪ2 Mᴀɪʟ Cʜᴇᴄᴋᴇʀ</blockquote>\n\n"
        f"<b>Dᴀɪʟʏ Lɪᴍɪᴛ</b> ➛ {left_s}/{lim_s}\n"
        f"<b>Dᴏᴍᴀɪɴs</b> ➛ hi2.in, telegmail.com\n\n"
        f"{SEP}\nPick a mode below."
    )


def show_menu(chat_id, message_id=None, uid=None):
    uid = uid or chat_id
    return edit_message(chat_id, message_id, menu_text(uid), main_menu(uid))


def back_row():
    return [btn("‹ Back To Menu", "back_menu")]


# ─────────────────────────────── flows ───────────────────────────────
modes = {}


def _parse_emails(raw):
    parts = re.split(r"[\s,;]+", (raw or "").strip().lower())
    out, bad = [], []
    for p in parts:
        if not p:
            continue
        if "@" not in p or p.split("@")[-1] not in SUPPORTED_DOMAINS:
            bad.append(p)
        else:
            out.append(p)
    seen, uniq = set(), []
    for e in out:
        if e not in seen:
            seen.add(e)
            uniq.append(e)
    return uniq, bad


def _gate(chat_id, uid, count):
    left = remaining(uid)
    if left is not None and count > left:
        send_message(chat_id, f"🚫 <b>Limit reached.</b> Need {count}, have {left}.\n"
                              "Get more with /premium or redeem a code.")
        return False
    return True


def process_single(chat_id, raw):
    uid = chat_id
    emails, bad = _parse_emails(raw)
    if not emails:
        send_message(chat_id, "⚠️ No valid address. Example: <code>name@hi2.in</code>")
        return
    email = emails[0]
    if not _gate(chat_id, uid, 1):
        return
    mid = send_message(chat_id, f"◌ Checking <code>{esc(email)}</code> …")
    res = check_hi2_email(email)
    add_usage(uid, 1)
    text = (f"<b>📧 Aᴅᴅʀᴇss</b> ➛ <code>{esc(email)}</code>\n"
            f"<b>📌 Sᴛᴀᴛᴜs</b> ➛ {status_label(res)}\n\n{SEP}\n")
    if res == "unknown":
        text += "<i>Server gave no clear answer. Try again in a moment.</i>"
    edit_message(chat_id, mid, text, kb(back_row()))
    log_channel(f"🔎 {_tag(uid)} ➛ <code>{esc(email)}</code> ➛ {status_label(res)}")


def process_bulk(chat_id, raw):
    uid = chat_id
    emails, bad = _parse_emails(raw)
    if not emails:
        send_message(chat_id, "⚠️ No valid addresses found.")
        return
    if len(emails) > BULK_MAX:
        emails = emails[:BULK_MAX]
        send_message(chat_id, f"ℹ️ Capped at {BULK_MAX} addresses.")
    if not _gate(chat_id, uid, len(emails)):
        return

    total = len(emails)
    mid = send_message(chat_id, f"◌ Checking 0/{total} …")
    results, done = [], [0]
    plan, _ = plan_info(uid)
    unlimited = (plan == "unl") or is_admin(uid)
    long_every = UNL_COOLDOWN_EVERY if unlimited else LONG_COOLDOWN_EVERY
    long_sleep = UNL_COOLDOWN if unlimited else LONG_COOLDOWN
    lock = threading.Lock()

    def work(addr):
        res = check_hi2_email(addr)
        with lock:
            results.append((addr, res))
            done[0] += 1
        return res

    try:
        for i in range(0, total, CHUNK_SIZE):
            chunk = emails[i:i + CHUNK_SIZE]
            with ThreadPoolExecutor(max_workers=BULK_WORKERS) as pool:
                list(pool.map(work, chunk))
            edit_message(chat_id, mid, f"◌ Checking {done[0]}/{total} …")
            if done[0] % long_every < CHUNK_SIZE and done[0] < total:
                time.sleep(long_sleep)
            elif done[0] < total:
                time.sleep(CHUNK_COOLDOWN)
    except Exception as e:
        _log("bulk err %s" % e)

    add_usage(uid, len(results))
    free = [a for a, r in results if r == "not_taken"]
    taken = [a for a, r in results if r == "taken"]
    unk = [a for a, r in results if r not in ("not_taken", "taken")]

    body = [f"<b>📊 Rᴇsᴜʟᴛs</b>  ({len(results)}/{total})\n"]
    for a, r in results:
        body.append(f"{status_label(r)} <code>{esc(a)}</code>")
    summary = (f"\n{SEP}\n✅ <b>Fʀᴇᴇ</b> ➛ {len(free)}\n"
               f"❌ <b>Tᴀᴋᴇɴ</b> ➛ {len(taken)}\n⚠️ <b>Uɴᴋɴᴏᴡɴ</b> ➛ {len(unk)}")
    text = "\n".join(body)[:3800] + summary
    edit_message(chat_id, mid, text, kb(back_row()))

    if total > 12:
        send_document(chat_id, "erebus_results.txt",
                      "\n".join(f"{a} -> {r}" for a, r in results),
                      caption=f"{total} checked · {len(free)} free")
    if bad:
        send_message(chat_id, "⚠️ <b>Skipped</b>\n" + "\n".join(f"• {esc(b)}" for b in bad[:20]))
    log_channel(f"📦 {_tag(uid)} bulk {total} · free {len(free)} · taken {len(taken)}")


# ─────────────────────────────── account / premium ───────────────────────────────
def account_text(uid):
    r = get_user(uid)
    plan, exp = plan_info(uid)
    lim = user_limit(uid)
    return (
        f"<b>👤 Aᴄᴄᴏᴜɴᴛ</b>\n{SEP}\n"
        f"<b>ID</b> ➛ <code>{uid}</code>\n"
        f"<b>Name</b> ➛ {esc((r['name'] if r else '') or '-')}\n"
        f"<b>Plan</b> ➛ {(PLANS[plan]['name'] if plan else 'Free')}\n"
        f"<b>Expires</b> ➛ {_fmt(exp) if plan else '-'}\n"
        f"<b>Daily limit</b> ➛ {'∞' if lim is None else lim}\n"
        f"<b>Used today</b> ➛ {used_today(uid)}\n"
        f"<b>Bonus checks</b> ➛ {bonus_of(uid)}\n"
        f"<b>Joined</b> ➛ {_fmt(r['joined_at'] if r else 0)}\n"
    )


def premium_text():
    lines = ["<b>💎 Pʀᴇᴍɪᴜᴍ</b>", SEP, ""]
    for k, p in PLANS.items():
        lim = "∞" if p["limit"] is None else p["limit"]
        lines.append(f"• <b>{p['name']}</b> — {lim}/day — ₹{p['price']} / {p['days']}d")
    lines += ["", "<i>Payment via UPI. Pick a plan to see the address.</i>"]
    return "\n".join(lines)


def premium_kb():
    return kb(*[[btn(f"{p['name']} — ₹{p['price']}", f"plan:{k}")] for k, p in PLANS.items()],
              back_row())


def pending_count(uid):
    with db() as con:
        r = con.execute("SELECT COUNT(*) c FROM payments WHERE user_id=? AND status='pending'",
                        (uid,)).fetchone()
    return r["c"]


def start_payment(chat_id, uid, key):
    if pending_count(uid) >= MAX_PENDING:
        send_message(chat_id, "⏳ You already have pending payments. Wait for review.")
        return
    p = PLANS[key]
    with db() as con:
        cur = con.execute(
            "INSERT INTO payments(user_id,plan,amount,created_at) VALUES(?,?,?,?)",
            (uid, key, p["price"], _now()))
        pid = cur.lastrowid
    text = (f"<b>💳 Pᴀʏᴍᴇɴᴛ</b>\n{SEP}\n"
            f"<b>Plan</b> ➛ {p['name']}\n"
            f"<b>Amount</b> ➛ ₹{p['price']}\n"
            f"<b>UPI</b> ➛ <code>{esc(UPI_ID)}</code>\n"
            f"<b>Name</b> ➛ {esc(UPI_NAME)}\n\n"
            f"Order <code>#{pid}</code>\n"
            "Pay, then send the screenshot here.")
    markup = kb([btn("✅ I've Paid", f"paid:{pid}")], back_row())
    qr = None
    try:
        import qrcode
        from io import BytesIO
        upi = f"upi://pay?pa={UPI_ID}&pn={UPI_NAME}&am={p['price']}&cu=INR&tn={pid}"
        img = qrcode.make(upi)
        buf = BytesIO()
        img.save(buf, format="PNG")
        qr = buf.getvalue()
    except Exception:
        qr = None
    if qr:
        send_photo(chat_id, qr, caption=text)
        send_message(chat_id, "Send the screenshot after paying.", markup)
    else:
        send_message(chat_id, text, markup)


def take_screenshot(chat_id, uid, file_id):
    with db() as con:
        r = con.execute(
            "SELECT * FROM payments WHERE user_id=? AND status='pending' "
            "ORDER BY id DESC LIMIT 1", (uid,)).fetchone()
        if not r:
            send_message(chat_id, "⚠️ No pending order. Start from /premium.")
            return
        con.execute("UPDATE payments SET file_id=? WHERE id=?", (file_id, r["id"]))
    send_message(chat_id, f"✅ Screenshot received for <code>#{r['id']}</code>. Awaiting review.")
    markup = kb([[btn("✅ Approve", f"apv:{r['id']}"), btn("❌ Reject", f"rej:{r['id']}")]])
    cap = (f"🧾 <b>Payment #{r['id']}</b>\n{_tag(uid)}\n"
           f"Plan ➛ {PLANS[r['plan']]['name']} · ₹{r['amount']}")
    if LOG_CHANNEL:
        _call("sendPhoto", {"chat_id": LOG_CHANNEL, "caption": cap,
                            "parse_mode": "HTML",
                            "reply_markup": json.dumps(markup)},
              files={"photo": file_id} if False else None)
        _call("sendPhoto", {"chat_id": LOG_CHANNEL, "photo": file_id,
                            "caption": cap, "parse_mode": "HTML",
                            "reply_markup": json.dumps(markup)})


def approve_payment(admin_id, pid):
    with db() as con:
        r = con.execute("SELECT * FROM payments WHERE id=?", (pid,)).fetchone()
        if not r or r["status"] != "pending":
            return "not pending"
        con.execute("UPDATE payments SET status='paid', decided_at=? WHERE id=?", (_now(), pid))
    until = grant_premium(r["user_id"], r["plan"])
    send_message(r["user_id"],
                 f"✅ <b>Payment approved</b>\n{PLANS[r['plan']]['name']} until {_fmt(until)}")
    return f"approved #{pid}"


def reject_payment(admin_id, pid, note="Payment not confirmed"):
    with db() as con:
        r = con.execute("SELECT * FROM payments WHERE id=?", (pid,)).fetchone()
        if not r or r["status"] != "pending":
            return "not pending"
        con.execute("UPDATE payments SET status='rejected', decided_at=?, note=? WHERE id=?",
                    (_now(), note, pid))
    send_message(r["user_id"], f"❌ Payment <code>#{pid}</code> rejected.\n<i>{esc(note)}</i>")
    return f"rejected #{pid}"


# ─────────────────────────────── admin ───────────────────────────────
def admin_text():
    with db() as con:
        u = con.execute("SELECT COUNT(*) c FROM users").fetchone()["c"]
        p = con.execute("SELECT COUNT(*) c FROM premium WHERE expires_at>?", (_now(),)).fetchone()["c"]
        q = con.execute("SELECT COUNT(*) c FROM payments WHERE status='pending'").fetchone()["c"]
        t = con.execute("SELECT COUNT(*) c FROM usage_daily WHERE day=?", (_today(),)).fetchone()["c"]
    return (f"<b>🛠 Aᴅᴍɪɴ</b>\n{SEP}\n"
            f"Users ➛ {u}\nActive premium ➛ {p}\nPending payments ➛ {q}\nChecks today ➛ {t}")


def admin_kb():
    return kb([btn("🧾 Pending Payments", "ap_list"), btn("📊 Stats", "admin")],
              [btn("➕ Add Premium", "ap_add"), btn("➖ Remove Premium", "ap_rm")],
              [btn("🚫 Ban", "ap_ban"), btn("♻️ Unban", "ap_unban")],
              [btn("📣 Broadcast", "ap_bc")],
              back_row())


def pending_list(chat_id):
    with db() as con:
        rows = con.execute("SELECT * FROM payments WHERE status='pending' ORDER BY id LIMIT 10").fetchall()
    if not rows:
        send_message(chat_id, "No pending payments.")
        return
    for r in rows:
        cap = (f"<b>#{r['id']}</b> {_tag(r['user_id'])}\n"
               f"{PLANS.get(r['plan'], {}).get('name', r['plan'])} · ₹{r['amount']}\n"
               f"{_fmt(r['created_at'])}")
        markup = kb([[btn("✅ Approve", f"apv:{r['id']}"), btn("❌ Reject", f"rej:{r['id']}")]])
        if r["file_id"]:
            _call("sendPhoto", {"chat_id": chat_id, "photo": r["file_id"], "caption": cap,
                                "parse_mode": "HTML", "reply_markup": json.dumps(markup)})
        else:
            send_message(chat_id, cap + "\n<i>no screenshot</i>", markup)


# ─────────────────────────────── backup ───────────────────────────────
def backup_loop():
    while True:
        time.sleep(BACKUP_EVERY)
        try:
            with open(DB_PATH, "rb") as fh:
                send_document(LOG_CHANNEL, f"backup_{int(time.time())}.sqlite3", fh.read(),
                              caption="🗄 database backup")
        except Exception as e:
            _log("backup err %s" % e)


# ─────────────────────────────── welcome ───────────────────────────────
def send_welcome(chat_id, name):
    text = (
        f"<b>𝑬𝒓𝒆𝒃𝒖𝒔°</b>\n"
        f"<blockquote>🎫 Hɪ2 Mᴀɪʟ Cʜᴇᴄᴋᴇʀ</blockquote>\n\n"
        f"Welcome, <b>{esc(name)}</b>.\n"
        f"Check whether a hi2.in or telegmail.com address is free.\n\n"
        f"<b>Dᴀɪʟʏ Fʀᴇᴇ</b> ➛ {FREE_DAILY} checks\n"
        f"<b>Cʀᴇᴅɪᴛ</b> ➛ {CREDIT}\n\n{SEP}\nPick a mode."
    )
    send_message(chat_id, text, main_menu(chat_id))


# ─────────────────────────────── router ───────────────────────────────
def handle_callback(cb):
    uid = cb["from"]["id"]
    chat_id = cb["message"]["chat"]["id"]
    mid = cb["message"]["message_id"]
    data = cb.get("data", "")
    answer_callback(cb["id"])

    if is_banned(uid):
        edit_message(chat_id, mid, "🚫 You are banned.")
        return

    if data == "back_menu":
        show_menu(chat_id, mid, uid)
    elif data == "mode_single":
        modes[uid] = "single"
        edit_message(chat_id, mid, "🔎 Send the address to check.\nExample: <code>name@hi2.in</code>",
                     kb(back_row()))
    elif data == "mode_bulk":
        modes[uid] = "bulk"
        edit_message(chat_id, mid,
                     f"📦 Send addresses, one per line or comma separated.\nMax {BULK_MAX}.",
                     kb(back_row()))
    elif data == "account":
        edit_message(chat_id, mid, account_text(uid), kb(back_row()))
    elif data == "premium":
        edit_message(chat_id, mid, premium_text(), premium_kb())
    elif data == "help":
        edit_message(chat_id, mid,
                     f"<b>❓ Hᴇʟᴘ</b>\n{SEP}\n"
                     "Single ➛ one address.\nBulk ➛ many addresses.\n"
                     "Statuses ➛ FREE, TAKEN, UNKNOWN.\n"
                     "UNKNOWN means the server did not answer clearly — retry.\n\n"
                     f"Channel ➛ {CHANNEL}", kb(back_row()))
    elif data == "channel":
        edit_message(chat_id, mid, f"📢 {CHANNEL}", kb(back_row()))
    elif data == "redeem":
        modes[uid] = "redeem"
        edit_message(chat_id, mid, "🎟 Send your redeem code.", kb(back_row()))
    elif data.startswith("plan:"):
        start_payment(chat_id, uid, data.split(":")[1])
    elif data.startswith("paid:"):
        modes[uid] = "shot"
        edit_message(chat_id, mid, "📸 Send the payment screenshot now.", kb(back_row()))
    elif data.startswith("apv:") or data.startswith("rej:"):
        if not is_admin(uid):
            return
        pid = int(data.split(":")[1])
        msg = approve_payment(uid, pid) if data.startswith("apv:") else reject_payment(uid, pid)
        answer_callback(cb["id"], msg, True)
        edit_message(chat_id, mid, admin_text(), admin_kb())
    elif data == "admin" and is_admin(uid):
        edit_message(chat_id, mid, admin_text(), admin_kb())
    elif data == "ap_list" and is_admin(uid):
        pending_list(chat_id)
    elif data == "ap_add" and is_admin(uid):
        modes[uid] = "addprem"
        edit_message(chat_id, mid, "Send: <code>user_id plan_key days</code>\n"
                                   "Keys: p100, p200, unl", kb(back_row()))
    elif data == "ap_rm" and is_admin(uid):
        modes[uid] = "rmprem"
        edit_message(chat_id, mid, "Send: <code>user_id</code>", kb(back_row()))
    elif data == "ap_ban" and is_admin(uid):
        modes[uid] = "ban"
        edit_message(chat_id, mid, "Send: <code>user_id</code>", kb(back_row()))
    elif data == "ap_unban" and is_admin(uid):
        modes[uid] = "unban"
        edit_message(chat_id, mid, "Send: <code>user_id</code>", kb(back_row()))
    elif data == "ap_bc" and is_admin(uid):
        modes[uid] = "broadcast"
        edit_message(chat_id, mid, "Send the broadcast text (HTML allowed).", kb(back_row()))


def handle_text(msg):
    uid = msg["from"]["id"]
    chat_id = msg["chat"]["id"]
    name = msg["from"].get("first_name") or "User"
    text = (msg.get("text") or "").strip()
    if not text:
        return
    touch_user(uid, name, msg["from"].get("username") or "")

    if is_banned(uid):
        send_message(chat_id, "🚫 You are banned. Contact the owner.")
        return

    low = text.lower()
    if low.startswith("/start"):
        parts = text.split()
        if len(parts) > 1 and parts[1].isdigit() and int(parts[1]) != uid:
            r = get_user(uid)
            if r and not r["referred_by"]:
                with db() as con:
                    con.execute("UPDATE users SET referred_by=? WHERE user_id=?", (int(parts[1]), uid))
                    con.execute("UPDATE users SET bonus=bonus+5 WHERE user_id=?", (int(parts[1]),))
        modes.pop(uid, None)
        send_welcome(chat_id, name)
        return
    if low.startswith("/menu"):
        modes.pop(uid, None)
        show_menu(chat_id, None, uid)
        return
    if low.startswith("/premium"):
        send_message(chat_id, premium_text(), premium_kb())
        return
    if low.startswith("/account"):
        send_message(chat_id, account_text(uid), kb(back_row()))
        return
    if low.startswith("/calibrate"):
        if not is_admin(uid):
            send_message(chat_id, "Admin only.")
            return
        parts = text.split(maxsplit=1)
        if len(parts) < 2:
            send_message(chat_id, "usage: /calibrate name@hi2.in")
            return
        send_message(chat_id, "running…")
        send_message(chat_id, _calibrate(parts[1]))
        return
    if low.startswith("/admin"):
        if not is_admin(uid):
            return
        send_message(chat_id, admin_text(), admin_kb())
        return
    if low.startswith("/id"):
        send_message(chat_id, f"<code>{uid}</code>")
        return

    mode = modes.get(uid)
    if mode == "single":
        process_single(chat_id, text)
    elif mode == "bulk":
        process_bulk(chat_id, text)
    elif mode == "redeem":
        modes.pop(uid, None)
        code = text.strip().upper()
        with db() as con:
            r = con.execute("SELECT value FROM settings WHERE key=?", ("redeem:" + code,)).fetchone()
            if not r:
                send_message(chat_id, "❌ Invalid code.")
                return
            con.execute("DELETE FROM settings WHERE key=?", ("redeem:" + code,))
        until = grant_premium(uid, r["value"])
        send_message(chat_id, f"🎟 Redeemed: {PLANS[r['value']]['name']} until {_fmt(until)}")
    elif mode == "shot":
        modes.pop(uid, None)
        if msg.get("photo"):
            take_screenshot(chat_id, uid, msg["photo"][-1]["file_id"])
        else:
            send_message(chat_id, "📸 Send it as a photo.")
            modes[uid] = "shot"
    elif mode == "addprem" and is_admin(uid):
        modes.pop(uid, None)
        try:
            u, key, days = text.split()
            u, days = int(u), int(days)
            assert key in PLANS
        except Exception:
            send_message(chat_id, "Format: user_id plan_key days")
            return
        until = grant_premium(u, key, days)
        send_message(chat_id, f"✅ {u} → {key} until {_fmt(until)}")
        send_message(u, f"💎 Premium granted: {PLANS[key]['name']} until {_fmt(until)}")
    elif mode == "rmprem" and is_admin(uid):
        modes.pop(uid, None)
        try:
            u = int(text)
        except Exception:
            return
        drop_premium(u)
        send_message(chat_id, f"✅ Premium removed from {u}")
    elif mode in ("ban", "unban") and is_admin(uid):
        modes.pop(uid, None)
        try:
            u = int(text)
        except Exception:
            return
        with db() as con:
            con.execute("UPDATE users SET banned=? WHERE user_id=?", (1 if mode == "ban" else 0, u))
        send_message(chat_id, f"✅ {u} {'banned' if mode == 'ban' else 'unbanned'}")
    elif mode == "broadcast" and is_admin(uid):
        modes.pop(uid, None)
        with db() as con:
            rows = con.execute("SELECT user_id FROM users WHERE banned=0").fetchall()
        ok = 0
        for r in rows:
            if send_message(r["user_id"], text):
                ok += 1
                time.sleep(0.05)
        send_message(chat_id, f"📣 sent {ok}/{len(rows)}")
    elif text and "@" in text:
        process_single(chat_id, text)
    else:
        show_menu(chat_id, None, uid)


def handle_photo(msg):
    uid = msg["from"]["id"]
    chat_id = msg["chat"]["id"]
    if modes.get(uid) == "shot":
        modes.pop(uid, None)
        take_screenshot(chat_id, uid, msg["photo"][-1]["file_id"])
    else:
        send_message(chat_id, "ℹ️ Send a photo only while paying.")


def run_bot():
    offset = 0
    while True:
        try:
            for u in get_updates(offset=offset + 1):
                oid = u.get("update_id")
                if oid and oid >= offset:
                    offset = oid
                try:
                    if "callback_query" in u:
                        handle_callback(u["callback_query"])
                    elif "message" in u:
                        m = u["message"]
                        if m.get("photo"):
                            handle_photo(m)
                        else:
                            handle_text(m)
                except Exception:
                    _log("update err\n" + traceback.format_exc())
        except Exception:
            _log("poll err\n" + traceback.format_exc())
            time.sleep(2)


def boot():
    init_db()
    keep_alive()
    threading.Thread(target=backup_loop, daemon=True).start()
    threading.Thread(target=_selftest, daemon=True).start()
    print("Erebus online")
    run_bot()


if __name__ == "__main__":
    boot()
