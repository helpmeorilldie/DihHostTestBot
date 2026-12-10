    for u in _orig_get_updates(offset):
        try:    consumed = _handle_extra(u)
        except Exception as e:
            print(f"{spy28}[!] ui error: {e}{reset}"); consumed = True
            if 'callback_query' in u: answer_callback(u['callback_query'].get('id'), 'Something went wrong, please try again.', True)
        keep.append({'update_id': u.get('update_id')} if consumed else u)
    return keep

init_db()
if LOG_CHANNEL:
    threading.Thread(target=_log_worker, daemon=True).start()
    threading.Thread(target=_backup_worker, daemon=True).start()
if not OWNER_ID:
    print(f"{spy28}[!] OWNER_ID not set - admin panel and payment approval are disabled{reset}")
if not LOG_CHANNEL:
    print(f"{spy28}[!] LOG_CHANNEL not set - channel logging is off{reset}")
if qrcode is None:
    print(f"{spy28}[!] qrcode missing (pip install \"qrcode[pil]\") - users will only see the UPI id{reset}")


# ═══════════════════════════════════════════════════════════════════════════
#  HI2 CHECKER FIX
#  Replaces check_hi2_email (same name, same return values: taken / not_taken /
#  unknown). solve_recaptcha_hi2 is untouched.
# ═══════════════════════════════════════════════════════════════════════════
MIN_GAP      = 0.4
CONFIRM_FREE = 'auto'  # 'auto' = double-check a "free" only right after the server blocked us; True = always; False = never
MAX_TRIES    = 3
BULK_WORKERS = 5
_LASTBLK     = [0.0]
_SAMPLES     = [0]
HI2_DEBUG    = 'hi2_debug.log'

_BLOCK_WORDS = ('captcha', 'recaptcha', 'too many', 'rate limit', 'ratelimit', 'limit exceeded',
                'forbidden', 'blocked', 'access denied', 'cloudflare', 'try again', 'temporarily',
                'denied', 'robot', 'suspicious', '<html', '<!doctype')
_LAST_REQUEST = [0.0]
_REQUEST_LOCK = threading.Lock()

def _hi2_dump(why, r):
    try:
        with open(HI2_DEBUG, 'a', encoding='utf-8') as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {why} status={getattr(r, 'status_code', '?')} "
                    f"body={(getattr(r, 'text', '') or '')[:400]!r}\\n")
    except Exception:
        pass

def _hi2_classify(r):
    """-> 'taken' | 'not_taken' | 'blocked' | 'unknown'"""
    body = (r.text or '').lower(); code = r.status_code
    if code in (403, 429) or code >= 500: return 'blocked'
    try: j = r.json()
    except Exception: j = None
    if isinstance(j, dict):
        if j.get('available') is False: return 'taken'
        if j.get('error') and 'taken' in str(j).lower(): return 'taken'
    if 'already taken' in body: return 'taken'
    if any(w in body for w in _BLOCK_WORDS): return 'blocked'
    if isinstance(j, dict):
        if j.get('available') is True: return 'not_taken'
        if j.get('error'): return 'unknown'
        return 'not_taken'
    if code == 200 and body.strip(): return 'not_taken'
    return 'unknown'

def _hi2_once(prefix, domain, attempt):
    s = build_session(seed_cookies=(attempt % 2 == 1))
    try:
        with _REQUEST_LOCK:
            wait = MIN_GAP - (time.time() - _LAST_REQUEST[0])
            if wait > 0: time.sleep(wait)
            _LAST_REQUEST[0] = time.time()
        token = solve_recaptcha_hi2(s)
        if not token:
            _LASTBLK[0] = time.time()
            return 'blocked'
        headers = {'User-Agent': s.headers['User-Agent'], 'Accept': 'application/json, text/plain, */*',
                   'Accept-Language': 'en-US,en;q=0.5', 'Content-Type': 'application/x-www-form-urlencoded',
                   'Authorization': 'Basic bnVsbA==', 'Origin': 'https://hi2.in', 'Referer': 'https://hi2.in/'}
        r = s.post('https://hi2.in/api/custom', headers=headers,
                   data={'domain': domain, 'prefix': prefix, 'recaptcha': token}, timeout=15)
        v = _hi2_classify(r)
        if v in ('unknown', 'blocked'): _hi2_dump(v, r)
        elif v == 'not_taken' and _SAMPLES[0] < 5: _SAMPLES[0] += 1; _hi2_dump('sample-free', r)
        if v == 'blocked': _LASTBLK[0] = time.time()
        return v
    except Exception:
        return 'unknown'
    finally:
        try: s.close()
        except Exception: pass

def _need_confirm():
    if CONFIRM_FREE is True: return True
    if not CONFIRM_FREE: return False
    return (time.time() - _LASTBLK[0]) < 180

def check_hi2_email(email):
    if '@' not in email: return 'unknown'
    prefix, domain = email.split('@', 1); domain = domain.lower()
    for attempt in range(MAX_TRIES):
        v = _hi2_once(prefix, domain, attempt)
        if v == 'taken': return 'taken'
        if v == 'not_taken':
            if not _need_confirm(): return 'not_taken'
            v2 = _hi2_once(prefix, domain, attempt + 1)
            if v2 == 'taken': return 'taken'
            if v2 == 'not_taken': return 'not_taken'
        time.sleep(0.3 + random.random() * 0.5)
    return 'unknown'

print(f"{spy28}[i] checker running{reset}")

run_bot()
