import os
import sys
import time
import json
import random
import requests
import threading
try:
    from colorama import Fore, Style, init
    init()
except Exception:
    os.system('pip install colorama')
    from colorama import Fore, Style, init

from flask import Flask, send_from_directory
from threading import Thread

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "index.html")


@app.route("/health")
def health():
    return "OK", 200


def run():
    app.run(host="0.0.0.0", port=10000)


def keep_alive():
    server = Thread(target=run, daemon=True)
    server.start()


keep_alive()

BOT_TOKEN = "8554922121:AAEjcD9bvFk-0k_S30gApSAxQqTcc4w6Drg"
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

_l = 'Cʜᴀɴɴᴇʟ🪭'
_k = 'mode_bulk'
_j = 'mode_single'
_i = 'reply_markup'
_h = 'parse_mode'
_g = 'chat_id'
_f = 'result'
_e = 'application/x-www-form-urlencoded'
_d = 'Origin'
_c = 'Content-Type'
_b = 'https://hi2.in/'
_a = 'en-US,en;q=0.5'
_Z = 'application/json, text/plain, */*'
_Y = 'Accept-Language'
_X = 'Accept'
_W = 'hi2.in'
_V = '\x1b[38;5;195m'
_U = '\x1b[38;5;159m'
_T = '\x1b[38;5;117m'
_S = '\x1b[38;5;213m'
_R = '\x1b[38;5;183m'
_Q = '\x1b[1m'
_P = '\x1b[0m'
_O = 'back_menu'
_N = 'https://t.me/linksfromerebus'
_M = 'url'
_L = 'message_id'
_K = 'Referer'
_J = 'callback_data'
_I = True
_H = 'inline_keyboard'
_G = 'not_taken'
_F = 'User-Agent'
_E = 'taken'
_D = '@'
_C = 'id'
_B = 'text'
_A = None

reset = _P
bold = _Q
spy1 = _R
spy2 = _S
spy3 = _T
spy4 = '\x1b[38;5;157m'
spy5 = '\x1b[38;5;219m'
spy6 = '\x1b[38;5;147m'
spy7 = _U
spy8 = '\x1b[38;5;225m'
spy9 = _V
spy10 = '\x1b[38;5;121m'
spy11 = '\x1b[38;5;216m'
spy12 = '\x1b[38;5;222m'
spy13 = '\x1b[38;5;189m'
spy14 = '\x1b[38;5;211m'
spy15 = '\x1b[38;5;151m'
spy16 = '\x1b[38;5;223m'
spy17 = '\x1b[38;5;200m'
spy18 = _V
spy19 = '\x1b[38;5;230m'
spy20 = _S
spy21 = '\x1b[38;5;105m'
spy22 = _T
spy23 = '\x1b[38;5;228m'
spy24 = '\x1b[38;5;170m'
spy25 = '\x1b[38;5;114m'
spy26 = '\x1b[38;5;224m'
spy27 = _R
spy28 = '\x1b[38;5;208m'
spy29 = _U
spy30 = '\x1b[38;5;220m'

SUPPORTED_DOMAINS = [_W, 'telegmail.com']
RECAPTCHA_SITEKEY = '6LfEUPkgAAAAAKTgbMoewQkWBEQhO2VPL4QviKct'
RECAPTCHA_CO = 'aHR0cHM6Ly9oaTIuaW46NDQz'
RECAPTCHA_V = 'XrIDux0s7SoNe6_IHkjGC92W'
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 OPR/108.0.0.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36 Edg/123.0.0.0',
    'Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Mobile Safari/537.36',
]
DEFAULT_COOKIES = {
    '__eoi': 'ID=84791c9b377760ae:T=1785815548:RT=1792303549:S=AA-AfjbAwxHu8AEDm58GilHT3t8P',
    '__gads': 'ID=d35d042016429679:T=1785815548:RT=1792303548:S=ALNI_MZSbvQNM9tUxE_CmZnXbUQWGG3kdQ',
    '__gpi': 'UID=0000145fbef21f84:T=1785815548:RT=1792303549:S=ALNI_MY_LJgZNcPDvOPq2U5kNuOWvCQotQ',
    '_ga': 'GA1.1.1815008449.1785815546',
    '_ga_02VF9D5F26': 'GS2.1.s1792303540$o18$g0$t1792303540$j60$l0$h0',
    'FCCDCF': '[null,null,null,null,null,null,[[32,"[\\"42eb93fe-68c7-4034-96db-c13bb605dd03\\",[1785815556,751000000]]"]]]',
    'FCNEC': '[["AKsRol8RF5LPgmRao6cebT6eoNufsXC40Wwgytn794ql_B5zzX--7wmkvDU6Esk0nXehFzYvJZ2jRdoE9CPO20HK1fSnQ8aIrv0vxQGTzJXI38I3eBti2LaIXRtHZiYACNxOjS3mWLkn0GetUYHYnWDfEOvrLJkhyQ=="]]',
}


def build_session(seed_cookies=True):
    s = requests.Session()
    s.headers.update({
        _F: random.choice(USER_AGENTS), _X: _Z, _Y: _a,
        'Accept-Encoding': 'gzip, deflate, br', 'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'empty', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Site': 'same-origin',
        'TE': 'trailers',
    })
    if seed_cookies:
        for k, v in DEFAULT_COOKIES.items():
            s.cookies.set(k, v, domain=_W)
    return s


def solve_recaptcha_hi2(session):
    try:
        anchor = (f"https://www.google.com/recaptcha/api2/anchor?ar=1&k={RECAPTCHA_SITEKEY}"
                  f"&co={RECAPTCHA_CO}&hl=en&v={RECAPTCHA_V}&size=invisible")
        r = session.get(anchor, timeout=12, headers={_F: random.choice(USER_AGENTS), _K: _b})
        if 'recaptcha-token" value="' not in r.text:
            return None
        tok = r.text.split('recaptcha-token" value="')[1].split('"')[0]
        payload = (f"v={RECAPTCHA_V}&reason=q&c={tok}&k={RECAPTCHA_SITEKEY}"
                   f"&co={RECAPTCHA_CO}&hl=en&size=invisible")
        h = {_F: random.choice(USER_AGENTS), _K: anchor, _c: _e, _d: 'https://www.google.com'}
        r2 = session.post('https://www.google.com/recaptcha/enterprise/reload',
                          data=payload, headers=h, timeout=12)
        if 'resp","' not in r2.text:
            return None
        return r2.text.split('resp","')[1].split('"')[0]
    except Exception:
        return None


# ── legacy checker (superseded by the strict one at the bottom) ──────────────
def check_hi2_email(email):
    if '@' not in email:
        return 'unknown'
    prefix, domain = email.split('@', 1)
    s = build_session()
    tok = solve_recaptcha_hi2(s)
    if not tok:
        return 'unknown'
    try:
        r = s.post('https://hi2.in/api/custom', timeout=15, headers={
            _F: s.headers[_F], _X: _Z, _Y: _a, _c: _e, 'Authorization': 'Basic bnVsbA==',
            _d: 'https://hi2.in', _K: _b,
        }, data={'domain': domain, 'prefix': prefix, 'recaptcha': tok})
        b = r.text.lower()
        if 'already taken' in b:
            return 'taken'
        return 'not_taken'
    except Exception:
        return 'unknown'


SPINNER = ['◜', '◠', '◝', '◞', '◡', '◟']


def animate_check(chat_id, email, stop_event, frames_per_sec=0.5):
    holder = {'id': None}

    def loop():
        i = 0
        while not stop_event.is_set():
            f = SPINNER[i % len(SPINNER)]
            t = f"◌ 𝑪𝒉𝒆𝒄𝒌𝒊𝒏𝒈❕‣ <code>{email}</code> {f}"
            if holder['id'] is None:
                holder['id'] = send_message(chat_id, t)
            else:
                edit_message(chat_id, holder['id'], t)
            i += 1
            time.sleep(1 / frames_per_sec)

    th = threading.Thread(target=loop, daemon=True)
    th.start()

    def finish(result_text):
        stop_event.set()
        th.join(timeout=2)
        if holder['id'] is None:
            send_message(chat_id, result_text)
        else:
            edit_message(chat_id, holder['id'], result_text)

    return finish


def get_updates(offset=None):
    try:
        r = requests.get(f"{API_URL}/getUpdates", params={'timeout': 30, 'offset': offset}, timeout=35)
        return r.json().get(_f, [])
    except Exception:
        return []


def send_message(chat_id, text, parse_mode='HTML', reply_markup=None):
    d = {_g: chat_id, _B: text, _h: parse_mode}
    if reply_markup:
        d[_i] = json.dumps(reply_markup)
    try:
        return requests.post(f"{API_URL}/sendMessage", data=d, timeout=10).json().get(_f, {}).get(_L)
    except Exception:
        return None


def edit_message(chat_id, message_id, text, parse_mode='HTML', reply_markup=None):
    d = {_g: chat_id, _L: message_id, _B: text, _h: parse_mode}
    if reply_markup:
        d[_i] = json.dumps(reply_markup)
    try:
        requests.post(f"{API_URL}/editMessageText", data=d, timeout=10)
    except Exception:
        pass


def answer_callback(callback_query_id, text=None, show_alert=False):
    d = {'callback_query_id': callback_query_id}
    if text:
        d[_B] = text
        d['show_alert'] = show_alert
    try:
        requests.post(f"{API_URL}/answerCallbackQuery", data=d, timeout=10)
    except Exception:
        pass


def send_welcome(chat_id):
    text = (
        "𝑬𝒓𝒆𝒃𝒖𝒔°\n"
        "&#160;&#160;&#160;╭───────────╮\n"
        "&#160;&#160;&#160;│🎫  Hɪ2 Mᴀɪʟ Cʜᴇᴄᴋᴇʀ \n"
        "&#160;&#160;&#160;╰───────────╯\n\n"
        "&#160;&#160;<b>Wᴇʟᴄᴏᴍᴇ💐 Tᴏ 𝑬𝒓𝒆𝒃𝒖𝒔\n"
        "&#160;&#160;Fᴀᴋᴇ Mᴀɪʟ Cʜᴇᴄᴋᴇʀ Bᴏᴛ👾</b>\n\n"
        "╭───<b>Mᴀɪʟ Cʜᴇᴄᴋ Mᴏᴅᴇs</b>───╮\n"
        "&#160;&#160;╭─ 1 · Sɪɴɢʟᴇ Cʜᴇᴄᴋ\n"
        "&#160;&#160;╰➤ Check one email address\n"
        "&#160;&#160;╭─ 2 · Bᴜʟᴋ Cʜᴇᴄᴋ\n"
        "&#160;&#160;╰➤ Process multiple addresses\n"
        "╰───────────────╯\n"
        "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage  \n"
    )
    keyboard = {
        _H: [
            [{_B: "◈ Sɪɴɢʟᴇ Mᴏᴅᴇ", _J: _j}, {_B: "▤ Bᴜʟᴋ Mᴏᴅᴇ", _J: _k}],
            [{_B: "Jᴏɪɴ Cʜᴀɴɴᴇʟ🪭", _M: _N}],
        ]
    }
    send_message(chat_id, text, reply_markup=keyboard)


def send_single_prompt(chat_id, message_id=None):
    text = (
        "&#160;&#160;&#160;&#160;╭──────╮\n"
        "&#160;&#160;&#160;&#160;│Sɪɴɢʟᴇ Mᴏᴅᴇ\n"
        "&#160;&#160;&#160;&#160;╰──────╯\n\n"
        "╭───<b>Iɴᴘᴜᴛ Dᴇᴛᴀɪʟs</b>───╮\n"
        "&#160;&#160;&#160;Sᴇɴᴅ A Uꜱᴇʀɴᴀᴍᴇ\n"
        "&#160;&#160;&#160;Oʀ Eᴍᴀɪʟ Aᴅᴅʀᴇꜱꜱ\n"
        "&#160;⌁ <b>Exᴀᴍᴘʟᴇ</b>\n"
        "&#160;&#160;╭─ · <code>john</code>\n"
        "&#160;&#160;╰➤· <code>john@hi2.in</code>\n"
        "╰─────────────╯\n"
        "◈ Yᴏᴜʀ Rᴇǫᴜᴇꜱᴛ Wɪʟʟ Bᴇ Pʀᴏᴄᴇꜱꜱᴇᴅ\n"
        "&#160; Aꜰᴛᴇʀ Yᴏᴜ Sᴜʙᴍɪᴛ Yᴏᴜʀ Iɴᴘᴜᴛ.\n\n"
        "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage"
    )
    keyboard = {_H: [[{_B: "₰ Bᴀᴄᴋ Tᴏ Mᴇɴᴜ", _J: _O}]]}
    if message_id:
        edit_message(chat_id, message_id, text, reply_markup=keyboard)
    else:
        send_message(chat_id, text, reply_markup=keyboard)


def send_bulk_prompt(chat_id, message_id=None):
    text = (
        "&#160;&#160;&#160;&#160;&#160;&#160;╭──────╮\n"
        "&#160;&#160;&#160;&#160;&#160;&#160;│Bᴜʟᴋ Mᴏᴅᴇ\n"
        "&#160;&#160;&#160;&#160;&#160;&#160;╰──────╯\n\n"
        "╭───<b>Iɴᴘᴜᴛ Dᴇᴛᴀɪʟs</b>───╮\n"
        "&#160;&#160;&#160;Sᴇɴᴅ Eᴍᴀɪʟs Sᴇᴘᴀʀᴀᴛᴇᴅ Bʏ\n"
        "&#160;&#160;&#160;Sᴘᴀᴄᴇs\n"
        "&#160;⌁ <b>Exᴀᴍᴘʟᴇ</b>\n"
        "&#160;&#160;╭─ · <code>john@hi2.in</code>\n"
        "&#160;&#160;╰➤· <code>jane@hi2.in</code> <code>Haze@hi2.in</code>\n"
        "╰─────────────╯\n"
        "◈ Yᴏᴜʀ Rᴇǫᴜᴇꜱᴛ Wɪʟʟ Bᴇ Pʀᴏᴄᴇꜱꜱᴇᴅ\n"
        "&#160;Aꜰᴛᴇʀ Yᴏᴜ Sᴜʙᴍɪᴛ Yᴏᴜʀ Iɴᴘᴜᴛ.\n"
        "&#160;⌁ <i>Uꜱᴇ /start Tᴏ Rᴇᴛᴜʀɴ Tᴏ Mᴀɪɴ Mᴇɴᴜ.</i>\n\n"
        "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage"
    )
    keyboard = {_H: [[{_B: '‹ Bᴀᴄᴋ Tᴏ Mᴇɴᴜ', _J: _O}]]}
    if message_id:
        edit_message(chat_id, message_id, text, reply_markup=keyboard)
    else:
        send_message(chat_id, text, reply_markup=keyboard)


def run_bot():
    offset = 0
    modes = {}
    while True:
        try:
            for u in get_updates(offset=offset + 1):
                uid_ = u.get('update_id')
                if uid_ and uid_ >= offset:
                    offset = uid_
                if 'callback_query' in u:
                    cb = u['callback_query']
                    chat = cb['message']['chat'][_C]
                    mid = cb['message'][_L]
                    data = cb.get('data', '')
                    answer_callback(cb[_C])
                    if data == _j:
                        modes[chat] = 'single'; send_single_prompt(chat, mid)
                    elif data == _k:
                        modes[chat] = 'bulk'; send_bulk_prompt(chat, mid)
                    elif data == _O:
                        modes.pop(chat, None); send_welcome(chat)
                elif 'message' in u:
                    m = u['message']
                    chat = m['chat'][_C]
                    txt = (m.get(_B) or '').strip()
                    if txt in ('/start', '/help'):
                        modes.pop(chat, None); send_welcome(chat); continue
                    if not txt or txt.startswith('/'):
                        continue
                    mode = modes.get(chat)
                    if mode == 'single':
                        process_single(chat, txt)
                    elif mode == 'bulk':
                        process_bulk(chat, txt)
                    else:
                        send_welcome(chat)
            time.sleep(0.1)
        except KeyboardInterrupt:
            print(f"\n{spy28}[!] shutdown{reset}")
            break
        except Exception as ex:
            print(f"{spy28}[!] error: {ex}{reset}")
            time.sleep(4)


# ═══════════════════════════════════════════════════════════════════════════
#  EREBUS UI + ACCOUNTS LAYER
# ═══════════════════════════════════════════════════════════════════════════
import re as _re
import html as _html
import queue as _queue
import sqlite3
import contextlib as _ctx
import datetime as _dt
from io import BytesIO
from urllib.parse import quote as _quote
try:
    import qrcode
except Exception:
    os.system(f'"{sys.executable}" -m pip install "qrcode[pil]"')
    try:
        import qrcode
    except Exception:
        qrcode = None

# ─────────────────────────── CONFIG — EDIT THESE ───────────────────────────
OWNER_ID = 6592441427
ADMIN_IDS = []
LOG_CHANNEL = "-1004331130989"
UPI_ID = os.getenv("UPI_ID", "Ahmadammar@fam")
UPI_NAME = os.getenv("UPI_NAME", "Erebus Premium")
DB_PATH = os.getenv("DB_PATH", "erebus_checker.sqlite3")
EMOJI_FILE = os.getenv("EMOJI_FILE", "emoji_ids.json")
USE_CUSTOM_EMOJI = os.getenv("USE_CUSTOM_EMOJI", "1") == "1"

FREE_DAILY = 40
BULK_MAX = 500
CHUNK_SIZE = 20
CHUNK_COOLDOWN = 5
LONG_COOLDOWN_EVERY = 60
LONG_COOLDOWN = 10
UNL_COOLDOWN_EVERY = 100
UNL_COOLDOWN = 10
BACKUP_EVERY = 30 * 60
MAX_PENDING = 3
PLANS = {
    'p100': {'name': 'Premium 100', 'limit': 100, 'days': 7, 'price': 21},
    'p200': {'name': 'Premium 200', 'limit': 200, 'days': 7, 'price': 31},
    'unl': {'name': 'Premium Unlimited', 'limit': None, 'days': 7, 'price': 49},
}
CHANNEL_URL = 'https://t.me/linksfromerebus'
try:
    LOG_CHANNEL = int(LOG_CHANNEL)
except Exception:
    pass
if LOG_CHANNEL == 0:
    LOG_CHANNEL = None

# ─────────────────────────── UI KIT ────────────────────────────────────────
_SMALL_CAPS = str.maketrans("abcdefghijklmnopqrstuvwxyz", "ᴀʙᴄᴅᴇғɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢ")


def sc(text):
    def word(w):
        if any(c.isdigit() or c in "@/₹_<>&" for c in w) or (w.isupper() and len(w) > 1):
            return w
        m = _re.search(r"[A-Za-z]", w)
        if not m:
            return w
        i = m.end()
        return w[:i - 1] + w[i - 1].upper() + w[i:].translate(_SMALL_CAPS)
    return "".join(p if p.isspace() else word(p) for p in _re.split(r"(\s+)", text))


EMOJI = {
    "title": "✨", "star": "⭐", "camera": "📸", "bolt": "⚡", "user": "👤", "id": "🆔",
    "bot": "👾", "dev": "👨‍💻", "ok": "✅", "err": "❌", "warn": "⚠️", "time": "⏱",
    "pay": "💳", "box": "📦", "money": "💰", "calendar": "📅", "bell": "🔔", "ban": "🚫",
    "admin": "🛠", "mail": "✉️", "link": "🔗", "channel": "📢", "group": "👥",
    "stats": "📊", "lock": "🔒", "ghost": "👻", "home": "🏠", "bank": "🏦",
    "party": "🎉", "pin": "📝", "spin": "🌀",
}
DEFAULT_EMOJI_IDS = {
    "title": "5424972470023104089", "star": "5438496463044752972", "bolt": "5224607267797606837",
    "ok": "5206607081334906820", "err": "5210952531676504517", "warn": "5447644880824181073",
    "time": "5440621591387980068", "pay": "5444856076954520455", "box": "6046233639644042899",
    "money": "5278467510604160626", "calendar": "5413879192267805083", "bell": "5458603043203327669",
    "ban": "5260293700088511294", "admin": "5341715473882955310", "mail": "5253742260054409879",
    "link": "5271604874419647061", "channel": "5424818078833715060", "group": "5332724926216428039",
    "stats": "5231200819986047254", "lock": "5296369303661067030", "ghost": "5431609822288033666",
    "bank": "5332455502917949981", "party": "5276032951342088188", "pin": "5397782960512444700",
    "spin": "5375338737028841420",
}
EMOJI_IDS = {}


def load_emoji_ids():
    EMOJI_IDS.clear()
    if not USE_CUSTOM_EMOJI:
        return
    EMOJI_IDS.update(DEFAULT_EMOJI_IDS)
    try:
        with open(EMOJI_FILE, 'r', encoding='utf-8') as f:
            EMOJI_IDS.update({k: str(v) for k, v in json.load(f).items() if k in EMOJI})
    except Exception:
        pass


load_emoji_ids()


def E(name):
    fb = EMOJI.get(name, "•")
    cid = EMOJI_IDS.get(name)
    return f'<tg-emoji emoji-id="{cid}">{fb}</tg-emoji>' if cid else fb


def P(name):
    return EMOJI.get(name, "•")


def btn(text, emoji=None, style=None, **kw):
    b = {'text': sc(text), '_fb': EMOJI.get(emoji, '') if emoji else ''}
    cid = EMOJI_IDS.get(emoji) if emoji else None
    if cid:
        b['icon_custom_emoji_id'] = cid
    elif emoji:
        b['text'] = f"{EMOJI.get(emoji, '')} {b['text']}"
    if style:
        b['style'] = style
    b.update(kw)
    return b


def kb(*rows):
    return {'inline_keyboard': [list(r) for r in rows]}


def _mk(markup, plain=False):
    if not markup:
        return None
    out = []
    for r in markup['inline_keyboard']:
        nr = []
        for b in r:
            b = dict(b)
            fb = b.pop('_fb', '')
            if plain:
                if b.pop('icon_custom_emoji_id', None) and fb:
                    b['text'] = f"{fb} {b['text']}"
                b.pop('style', None)
            nr.append(b)
        out.append(nr)
    return json.dumps({'inline_keyboard': out})


SEP = "──────────────────"


def bq(t):
    return f"<blockquote>{t}</blockquote>"


def head(emoji, title, tail=""):
    return f"{E(emoji)} <b>{sc(title)}</b>{tail}"


def row(emoji, label, value):
    return f"{E(emoji)} <b>{sc(label)}</b> ➛ {value}"


def esc(v):
    return _html.escape(str(v))


# ─────────────────────────── telegram plumbing ─────────────────────────────
_TG_EMO = _re.compile(r'<tg-emoji emoji-id="\d+">(.*?)</tg-emoji>', _re.S)


def _plainify(t):
    return _TG_EMO.sub(r'\1', t or '')


def _call(method, data=None, files=None, timeout=20):
    try:
        d = {k: v for k, v in (data or {}).items() if v is not None}
        r = requests.post(f"{API_URL}/{method}", data=d, files=files, timeout=timeout).json()
        ra = (r.get('parameters') or {}).get('retry_after') if not r.get('ok') else None
        if ra and int(ra) <= 5:
            time.sleep(int(ra) + 0.5)
            if files:
                return r
            r = requests.post(f"{API_URL}/{method}", data=d, files=files, timeout=timeout).json()
        return r
    except Exception:
        return {}


def _desc(r):
    return str(r.get('description', '')).lower()


def send_message(chat_id, text, parse_mode='HTML', reply_markup=None, **kw):
    d = {'chat_id': chat_id, 'text': text, 'parse_mode': parse_mode,
         'link_preview_options': json.dumps({'is_disabled': True})}
    d.update(kw)
    if reply_markup:
        d['reply_markup'] = _mk(reply_markup)
    r = _call('sendMessage', d)
    if not r.get('ok') and r.get('error_code') == 400:
        d['text'] = _plainify(text)
        if reply_markup:
            d['reply_markup'] = _mk(reply_markup, True)
        r2 = _call('sendMessage', d)
        if r2.get('ok'):
            r = r2
    return (r.get('result') or {}).get('message_id')


def _edit_raw(chat_id, message_id, text, reply_markup=None, parse_mode='HTML'):
    d = {'chat_id': chat_id, 'message_id': message_id, 'text': text, 'parse_mode': parse_mode,
         'link_preview_options': json.dumps({'is_disabled': True})}
    if reply_markup is not None:
        d['reply_markup'] = _mk(reply_markup)
    r = _call('editMessageText', d)
    if not r.get('ok') and r.get('error_code') == 400 and 'not modified' not in _desc(r):
        d['text'] = _plainify(text)
        if reply_markup is not None:
            d['reply_markup'] = _mk(reply_markup, True)
        r = _call('editMessageText', d)
    return r


def edit_message(chat_id, message_id, text, parse_mode='HTML', reply_markup=None):
    _edit_raw(chat_id, message_id, text, reply_markup, parse_mode)


def send_photo(chat_id, photo, caption, reply_markup=None):
    def go(plain):
        d = {'chat_id': chat_id, 'caption': _plainify(caption) if plain else caption, 'parse_mode': 'HTML'}
        if reply_markup:
            d['reply_markup'] = _mk(reply_markup, plain)
        if isinstance(photo, (bytes, bytearray)):
            return _call('sendPhoto', d, files={'photo': ('upi_qr.png', bytes(photo))}, timeout=30)
        d['photo'] = photo
        return _call('sendPhoto', d, timeout=30)
    r = go(False)
    if not r.get('ok') and r.get('error_code') == 400:
        r = go(True)
    return (r.get('result') or {}).get('message_id')


def send_document(chat_id, filename, content, caption=''):
    if isinstance(content, str):
        content = content.encode('utf-8')
    return _call('sendDocument', {'chat_id': chat_id, 'caption': caption, 'parse_mode': 'HTML'},
                 files={'document': (filename, content)}, timeout=60)


def _del(chat_id, message_id):
    _call('deleteMessage', {'chat_id': chat_id, 'message_id': message_id}, timeout=10)


_TRASH, _PANEL, _CB, _LAST = {}, {}, {}, {}
_tl = threading.Lock()


def remember(chat_id, mid):
    if mid:
        with _tl:
            _TRASH.setdefault(chat_id, []).append(mid)
    return mid


def sweep(chat_id, keep=None):
    with _tl:
        ids = _TRASH.pop(chat_id, [])
    for m in ids:
        if m != keep:
            _del(chat_id, m)


def tidy(chat_id, mid):
    if mid:
        _del(chat_id, mid)


def tidy_last(chat_id):
    with _tl:
        mid = _LAST.pop(chat_id, None)
    if mid:
        _del(chat_id, mid)


def notice(chat_id, text, ttl=8, reply_markup=None):
    mid = send_message(chat_id, text, reply_markup=reply_markup)
    if mid:
        t = threading.Timer(ttl, _del, args=(chat_id, mid))
        t.daemon = True
        t.start()
    return mid


def show_panel(chat_id, text, markup):
    old = _PANEL.pop(chat_id, None)
    if old:
        _del(chat_id, old)
    mid = send_message(chat_id, text, reply_markup=markup)
    if mid:
        _PANEL[chat_id] = mid
    return mid


def safe_edit(cb, text, markup=None):
    msg = cb.get('message') or {}
    chat = msg.get('chat', {}).get('id')
    mid = msg.get('message_id')
    if msg.get('photo'):
        _del(chat, mid)
        new = send_message(chat, text, reply_markup=markup)
        if new:
            _PANEL[chat] = new
        return
    r = _edit_raw(chat, mid, text, markup)
    if not r.get('ok') and 'not modified' not in _desc(r):
        new = send_message(chat, text, reply_markup=markup)
        if new:
            _PANEL[chat] = new


# ─────────────────────────── database ──────────────────────────────────────
@_ctx.contextmanager
def db():
    con = sqlite3.connect(DB_PATH, timeout=15)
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
            joined_at INTEGER NOT NULL, last_seen INTEGER NOT NULL,
            banned INTEGER NOT NULL DEFAULT 0, custom_limit INTEGER);
        CREATE TABLE IF NOT EXISTS premium(
            user_id INTEGER PRIMARY KEY, plan TEXT NOT NULL, expires_at INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS usage_daily(
            user_id INTEGER NOT NULL, day TEXT NOT NULL, count INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY(user_id, day));
        CREATE TABLE IF NOT EXISTS payments(
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, plan TEXT NOT NULL,
            days INTEGER NOT NULL, amount INTEGER NOT NULL, file_id TEXT,
            status TEXT NOT NULL DEFAULT 'pending', created_at INTEGER NOT NULL, reviewed_at INTEGER);
        CREATE TABLE IF NOT EXISTS broadcasts(
            id INTEGER PRIMARY KEY AUTOINCREMENT, admin_id INTEGER, sent INTEGER, failed INTEGER, created_at INTEGER);
        CREATE TABLE IF NOT EXISTS check_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, email TEXT NOT NULL,
            result TEXT NOT NULL, ts INTEGER NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_check_log_ts ON check_log(ts);
        CREATE TABLE IF NOT EXISTS tokens(
            code TEXT PRIMARY KEY, checks INTEGER NOT NULL, max_uses INTEGER NOT NULL,
            used INTEGER NOT NULL DEFAULT 0, expires_at INTEGER, created_at INTEGER NOT NULL,
            active INTEGER NOT NULL DEFAULT 1);
        CREATE TABLE IF NOT EXISTS token_uses(
            code TEXT NOT NULL, user_id INTEGER NOT NULL, used_at INTEGER NOT NULL, PRIMARY KEY(code, user_id));
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, description TEXT NOT NULL,
            reward INTEGER NOT NULL, active INTEGER NOT NULL DEFAULT 1, created_at INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS task_subs(
            id INTEGER PRIMARY KEY AUTOINCREMENT, task_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
            file_id TEXT, status TEXT NOT NULL DEFAULT 'pending', created_at INTEGER NOT NULL, reviewed_at INTEGER);
        """)
        for _col, _typ in (("bonus", "INTEGER NOT NULL DEFAULT 0"), ("bonus_used", "INTEGER NOT NULL DEFAULT 0"),
                           ("referred_by", "INTEGER"), ("ref_count", "INTEGER NOT NULL DEFAULT 0")):
            try:
                con.execute(f"ALTER TABLE users ADD COLUMN {_col} {_typ}")
            except Exception:
                pass


_IST = _dt.timezone(_dt.timedelta(hours=5, minutes=30))


def _now():
    return int(time.time())


def _today():
    return _dt.datetime.now(_IST).strftime('%Y-%m-%d')


def _fmt(ts):
    return _dt.datetime.fromtimestamp(ts, _IST).strftime('%d %b %Y, %I:%M %p IST') if ts else '-'


def _dshort(ts):
    return _dt.datetime.fromtimestamp(ts, _IST).strftime('%d %b %Y')


def is_admin(uid):
    return bool(uid) and (uid == OWNER_ID or uid in ADMIN_IDS)


def get_user(uid):
    with db() as con:
        return con.execute("SELECT * FROM users WHERE user_id=?", (uid,)).fetchone()


def is_banned(uid):
    r = get_user(uid)
    return bool(r and r['banned'])


def find_user(token):
    token = token.strip()
    with db() as con:
        if token.lstrip('-').isdigit():
            return con.execute("SELECT * FROM users WHERE user_id=?", (int(token),)).fetchone()
        return con.execute("SELECT * FROM users WHERE lower(username)=?", (token.lstrip('@').lower(),)).fetchone()


def _label(r):
    return f"@{r['username']}" if r['username'] else (r['name'] or str(r['user_id']))


def _utag(uid, name='', username=''):
    n = esc(name or 'User')
    u = f" (@{esc(username)})" if username else ''
    return f'<a href="tg://user?id={uid}">{n}</a>{u} <code>{uid}</code>'


def _utag_id(uid):
    r = get_user(uid)
    return _utag(uid, r['name'] if r else '', r['username'] if r else '')


def plan_info(uid):
    with db() as con:
        r = con.execute("SELECT plan,expires_at FROM premium WHERE user_id=?", (uid,)).fetchone()
    if r and r['expires_at'] > _now() and r['plan'] in PLANS:
        return r['plan'], r['expires_at']
    return None, 0


def user_limit(uid):
    if is_admin(uid):
        return None
    key, _x = plan_info(uid)
    if key:
        return PLANS[key]['limit']
    r = get_user(uid)
    if r and r['custom_limit'] is not None:
        return r['custom_limit']
    return FREE_DAILY


def used_today(uid):
    with db() as con:
        r = con.execute("SELECT count FROM usage_daily WHERE user_id=? AND day=?", (uid, _today())).fetchone()
    return r['count'] if r else 0


def bonus_of(uid):
    r = get_user(uid)
    return int(r['bonus'] or 0) if r else 0


def remaining(uid):
    lim = user_limit(uid)
    return None if lim is None else max(0, lim - used_today(uid)) + bonus_of(uid)


def add_usage(uid, n=1):
    if n <= 0:
        return
    lim = user_limit(uid)
    daily_part, bonus_part = n, 0
    if lim is not None:
        daily_part = min(n, max(0, lim - used_today(uid)))
        bonus_part = n - daily_part
    with db() as con:
        if daily_part:
            con.execute("INSERT INTO usage_daily(user_id,day,count) VALUES(?,?,?) "
                        "ON CONFLICT(user_id,day) DO UPDATE SET count=count+excluded.count",
                        (uid, _today(), daily_part))
        if bonus_part:
            con.execute("UPDATE users SET bonus=MAX(0,COALESCE(bonus,0)-?), "
                        "bonus_used=COALESCE(bonus_used,0)+? WHERE user_id=?",
                        (bonus_part, bonus_part, uid))


def total_checks(uid):
    with db() as con:
        n = con.execute("SELECT COALESCE(SUM(count),0) n FROM usage_daily WHERE user_id=?", (uid,)).fetchone()['n']
        r = con.execute("SELECT bonus_used FROM users WHERE user_id=?", (uid,)).fetchone()
    return n + (int(r['bonus_used'] or 0) if r else 0)


def grant(uid, key, days=None, extend=True):
    days = days or PLANS[key]['days']
    base = _now()
    cur, exp = plan_info(uid)
    if extend and cur == key and exp > base:
        base = exp
    expiry = base + days * 86400
    with db() as con:
        con.execute("INSERT INTO premium(user_id,plan,expires_at) VALUES(?,?,?) "
                    "ON CONFLICT(user_id) DO UPDATE SET plan=excluded.plan, expires_at=excluded.expires_at",
                    (uid, key, expiry))
    return expiry


def pending_payments(uid=None):
    with db() as con:
        if uid is None:
            return con.execute("SELECT COUNT(*) n FROM payments WHERE status='pending'").fetchone()['n']
        return con.execute("SELECT COUNT(*) n FROM payments WHERE user_id=? AND status='pending'", (uid,)).fetchone()['n']


# ─────────────────────────── channel logging queue ─────────────────────────
_LOGQ = _queue.Queue()


def log(text):
    if LOG_CHANNEL:
        _LOGQ.put(('m', text))


def log_photo(file_id, caption):
    if LOG_CHANNEL:
        _LOGQ.put(('p', file_id, caption))


def log_doc(name, content, caption=''):
    if LOG_CHANNEL:
        _LOGQ.put(('d', name, content, caption))


def _log_worker():
    while True:
        item = _LOGQ.get()
        for _try in range(3):
            try:
                if item[0] == 'm':
                    r = _call('sendMessage', {'chat_id': LOG_CHANNEL, 'text': item[1], 'parse_mode': 'HTML',
                                              'link_preview_options': json.dumps({'is_disabled': True})})
                elif item[0] == 'p':
                    r = _call('sendPhoto', {'chat_id': LOG_CHANNEL, 'photo': item[1],
                                            'caption': item[2], 'parse_mode': 'HTML'})
                else:
                    r = send_document(LOG_CHANNEL, item[1], item[2], item[3])
                if r.get('ok'):
                    break
                ra = (r.get('parameters') or {}).get('retry_after')
                if ra:
                    time.sleep(min(int(ra), 30))
                    continue
                if r.get('description'):
                    print(f"{spy28}[!] log channel: {r.get('description')}{reset}")
                break
            except Exception:
                break
        time.sleep(1.2)


def backup_now(reason='backup', chat_id=None):
    try:
        tmp = DB_PATH + '.bak'
        s = sqlite3.connect(DB_PATH)
        d = sqlite3.connect(tmp)
        s.backup(d)
        d.close()
        s.close()
        with open(tmp, 'rb') as f:
            data = f.read()
        os.remove(tmp)
        stamp = _dt.datetime.now(_IST).strftime('%Y%m%d_%H%M')
        name = f'erebus_backup_{stamp}.sqlite3'
        cap = (f"💾 <b>{sc('Database backup')}</b> ‣ {esc(reason)}\n"
               f"{P('calendar')} {_fmt(_now())}\n{P('box')} {len(data) // 1024} KB")
        log_doc(name, data, cap)
        if chat_id:
            send_document(chat_id, name, data, cap)
        return True
    except Exception as e:
        print(f"{spy28}[!] backup failed: {e}{reset}")
        return False


def _backup_worker():
    time.sleep(60)
    while True:
        backup_now('auto · every 30 min')
        time.sleep(BACKUP_EVERY)


def _download_file(file_id):
    r = _call('getFile', {'file_id': file_id})
    path = (r.get('result') or {}).get('file_path')
    if not path:
        return None
    try:
        resp = requests.get(f"https://api.telegram.org/file/bot{BOT_TOKEN}/{path}", timeout=90)
        return resp.content if resp.ok else None
    except Exception:
        return None


def restore_from_bytes(data):
    tmp = DB_PATH + '.restore'
    try:
        with open(tmp, 'wb') as f:
            f.write(data)
        src = sqlite3.connect(tmp)
        try:
            if src.execute("PRAGMA integrity_check").fetchone()[0] != 'ok':
                return False, 'The file is corrupted.'
            names = {r[0] for r in src.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if not {'users', 'premium', 'usage_daily', 'payments'} <= names:
                return False, 'This is not an Erebus backup file.'
            cur = sqlite3.connect(DB_PATH)
            sf = sqlite3.connect(DB_PATH + '.before_restore')
            cur.backup(sf)
            sf.close()
            cur.close()
            dst = sqlite3.connect(DB_PATH, timeout=30)
            try:
                src.backup(dst)
            finally:
                dst.close()
        finally:
            src.close()
        init_db()
        return True, ''
    except Exception as e:
        return False, str(e)
    finally:
        try:
            os.remove(tmp)
        except Exception:
            pass


# ─────────────────────────── check log + admin report ──────────────────────
def log_check(uid, email, result):
    try:
        with db() as con:
            con.execute("INSERT INTO check_log(user_id,email,result,ts) VALUES(?,?,?,?)",
                        (uid, email, result, _now()))
    except Exception as e:
        print(f"{spy28}[!] check log: {e}{reset}")


def _check_counts(since=None):
    with db() as con:
        if since is None:
            rs = con.execute("SELECT result, COUNT(*) n FROM check_log GROUP BY result").fetchall()
        else:
            rs = con.execute("SELECT result, COUNT(*) n FROM check_log WHERE ts>=? GROUP BY result",
                             (since,)).fetchall()
    d = {r['result']: r['n'] for r in rs}
    t, f, u = d.get('taken', 0), d.get('not_taken', 0), d.get('unknown', 0)
    return t + f + u, t, f, u


def check_report_text():
    now = _now()
    day0 = now - (now + 19800) % 86400
    lines = [bq(f"{E('stats')} {sc('Check report')}"), ""]
    for name, since in (('Last 1 hour', now - 3600), ('Today', day0), ('All time', None)):
        tot, t, f, u = _check_counts(since)
        lines += [f"{E('calendar')} <b>{sc(name)}</b>",
                  row('mail', 'Checks Done', tot),
                  f"{E('err')} {sc('Taken')} ➛ <b>{t}</b>  ·  {E('ok')} {sc('Free')} ➛ <b>{f}</b>  ·  ❔ {sc('Unknown')} ➛ <b>{u}</b>",
                  ""]
    with db() as con:
        rs = con.execute("SELECT email, MAX(ts) AS lt FROM check_log WHERE result='not_taken' AND ts>=? "
                         "GROUP BY email ORDER BY lt DESC LIMIT 10", (now - 3600,)).fetchall()
    lines += [SEP, f"{E('ok')} <b>{sc('Latest free mails (last 1 hour)')}</b>"]
    if rs:
        for i, r in enumerate(rs, 1):
            tm = _dt.datetime.fromtimestamp(r['lt'], _IST).strftime('%I:%M %p')
            lines.append(f"{i}. <code>{esc(r['email'])}</code> · {tm}")
    else:
        lines.append(sc('None found in the last hour.'))
    lines += ["", f"{E('time')} {sc('Updated')} {_fmt(now)}"]
    return "\n".join(lines)


# ─────────────────────────── users: register / export ──────────────────────
def register(frm, ref=None):
    uid = frm.get('id')
    if not uid:
        return
    name = ((frm.get('first_name') or '') + ' ' + (frm.get('last_name') or '')).strip()
    un = frm.get('username') or ''
    new = False
    credited = None
    with db() as con:
        if con.execute("SELECT 1 FROM users WHERE user_id=?", (uid,)).fetchone():
            con.execute("UPDATE users SET username=?, name=?, last_seen=? WHERE user_id=?",
                        (un, name, _now(), uid))
        else:
            rb = ref if (ref and ref != uid and con.execute(
                "SELECT 1 FROM users WHERE user_id=?", (ref,)).fetchone()) else None
            con.execute("INSERT INTO users(user_id,username,name,joined_at,last_seen,referred_by) "
                        "VALUES(?,?,?,?,?,?)", (uid, un, name, _now(), _now(), rb))
            new = True
            if rb:
                con.execute("UPDATE users SET bonus=COALESCE(bonus,0)+?, "
                            "ref_count=COALESCE(ref_count,0)+1 WHERE user_id=?", (REF_BONUS, rb))
                credited = rb
        total = con.execute("SELECT COUNT(*) n FROM users").fetchone()['n']
    if credited:
        send_message(credited, "\n".join([
            bq(f"{E('party')} {sc('New referral!')}"), "",
            row('user', 'Joined', esc(name or 'User')),
            row('bolt', 'You Got', f"+{REF_BONUS} {sc('bonus checks')}"),
            row('star', 'Bonus Balance', bonus_of(credited))]),
            reply_markup=kb([btn('Free Checks', 'party', callback_data='free')]))
    if new:
        log(f"{P('title')} <b>{sc('New user')}</b> #{total}\n{_utag(uid, name, un)}\n"
            f"{P('calendar')} {_fmt(_now())}")


def users_csv():
    out = ["id,username,name,plan,plan_expires,used_today,total_checks,joined,last_seen,banned"]
    with db() as con:
        rs = con.execute("SELECT * FROM users ORDER BY joined_at").fetchall()
    for r in rs:
        key, exp = plan_info(r['user_id'])
        nm = (r['name'] or '').replace('"', "'")
        out.append(f"{r['user_id']},{r['username'] or ''},\"{nm}\",{PLANS[key]['name'] if key else 'Free'},"
                   f"{_fmt(exp) if key else ''},{used_today(r['user_id'])},{total_checks(r['user_id'])},"
                   f"{_fmt(r['joined_at'])},{_fmt(r['last_seen'])},{r['banned']}")
    return "\n".join(out), len(rs)


def export_users(chat_id):
    csv_, n = users_csv()
    cap = f"{P('group')} <b>{sc('All users')}</b> ‣ {n}"
    send_document(chat_id, 'erebus_users.csv', csv_, cap)
    log_doc('erebus_users.csv', csv_, cap)


# ─────────────────────────── screens ───────────────────────────────────────
def _lim_txt(uid):
    lim = user_limit(uid)
    b = bonus_of(uid)
    base = f"{min(used_today(uid), lim) if lim is not None else used_today(uid)} / {'∞' if lim is None else lim}"
    return base + (f"  (+{b} {sc('bonus')})" if b and lim is not None else '')


def home_text(uid, name):
    key, exp = plan_info(uid)
    if is_admin(uid):
        plan = sc('Admin')
    elif key:
        plan = f"{sc(PLANS[key]['name'])} ({_dshort(exp)})"
    else:
        plan = sc('Free')
    return "\n".join([
        bq(f"{E('user')} {sc('Welcome')}, {esc(name or 'friend')}"),
        head('title', 'Hi2 Mail Checker', ' ❗️'),
        "",
        row('star', 'Plan', plan),
        row('mail', 'Today', _lim_txt(uid)),
        row('box', 'Bulk Limit', f"{BULK_MAX} / {sc('batch')}"),
        SEP,
        f"{E('bolt')} {sc('Pick a mode to start checking')}",
        "", "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage",
    ])


def home_kb(uid):
    rows = [
        [btn('Single Mode', 'mail', callback_data='mode_single'), btn('Bulk Mode', 'box', callback_data='mode_bulk')],
        [btn('My Premium', 'star', callback_data='mypremium'), btn('My Statistics', 'stats', callback_data='mystats')],
        [btn('Buy Premium', 'pay', style='primary', callback_data='buy')],
        [btn('Redeem', 'bolt', callback_data='redeem'), btn('Free Checks', 'party', callback_data='free')],
        [btn('Updates', 'channel', url=CHANNEL_URL)],
    ]
    if is_admin(uid):
        rows.append([btn('Admin Panel', 'admin', callback_data='admin')])
    return kb(*rows)


def back_kb(*top):
    return kb(*top, [btn('Main Menu', 'home', callback_data='back_menu')])


def send_welcome(chat_id):
    r = get_user(chat_id)
    text = home_text(chat_id, (r['name'] if r else '') or '')
    markup = home_kb(chat_id)
    cbm = _CB.pop(chat_id, None)
    if cbm:
        mid, is_photo = cbm
        if not is_photo:
            res = _edit_raw(chat_id, mid, text, markup)
            if res.get('ok') or 'not modified' in _desc(res):
                _PANEL[chat_id] = mid
                return
        _del(chat_id, mid)
    show_panel(chat_id, text, markup)


def send_single_prompt(chat_id, message_id=None):
    text = "\n".join([
        bq(f"{E('mail')} {sc('Single mode')}"), "",
        row('pin', 'Input', sc('Send a username or email address')),
        row('pin', 'Example', "<code>john</code>  <code>john@hi2.in</code>"),
        row('mail', 'Today', _lim_txt(chat_id)),
        SEP,
        f"{E('bolt')} {sc('Your request is processed after you submit your input.')}",
        "", "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage",
    ])
    markup = back_kb()
    if message_id:
        _edit_raw(chat_id, message_id, text, markup)
    else:
        send_message(chat_id, text, reply_markup=markup)


def send_bulk_prompt(chat_id, message_id=None):
    text = "\n".join([
        bq(f"{E('box')} {sc('Bulk mode')}"), "",
        row('pin', 'Format', "<code>name@hi2.in</code>  <code>name@telegmail.com</code>"),
        row('pin', 'Separate By', sc('Space, comma or new line')),
        row('pin', 'Example', "<code>john@hi2.in, jane@telegmail.com</code>"),
        row('box', 'Max Per Batch', BULK_MAX),
        row('time', 'Cooldown', f"{CHUNK_COOLDOWN}s / {CHUNK_SIZE} {sc('mails')}"),
        row('mail', 'Today', _lim_txt(chat_id)),
        SEP,
        f"{E('bolt')} {sc('Your request is processed after you submit your input.')}",
        f"{E('pin')} {sc('Use /start to return to the main menu.')}",
        "", "Bʏ ‣ 𝑯𝒂𝒛𝒆 @Noxmirage",
    ])
    markup = back_kb()
    if message_id:
        _edit_raw(chat_id, message_id, text, markup)
    else:
        send_message(chat_id, text, reply_markup=markup)


def limit_text(uid):
    return "\n".join([
        bq(f"{E('ban')} {sc('Daily limit reached')}"), "",
        row('mail', 'Used Today', _lim_txt(uid)),
        row('time', 'Resets', f"{sc('Midnight')} IST"),
        SEP,
        f"{E('star')} {sc('Go premium or earn free checks to keep checking today.')}",
    ])


def send_limit(chat_id):
    send_message(chat_id, limit_text(chat_id),
                 reply_markup=back_kb([btn('Buy Premium', 'pay', style='primary', callback_data='buy')],
                                      [btn('Free Checks', 'party', callback_data='free')]))


def plans_text():
    lines = [bq(f"{E('pay')} {sc('Premium plans')}"), "",
             row('user', 'Free', f"{FREE_DAILY} / {sc('day')}")]
    for k, p in PLANS.items():
        lim = sc('Unlimited') if p['limit'] is None else f"{p['limit']} / {sc('day')}"
        lines.append(row('star', p['name'], f"₹{p['price']} · {lim} · {p['days']} {sc('days')}"))
    lines += [SEP, f"{E('pay')} {sc('Select a plan to get your payment QR.')}"]
    return "\n".join(lines)


def plans_kb():
    rows = [[btn(f"{p['name']} — ₹{p['price']}", 'star', callback_data=f"plan:{k}")] for k, p in PLANS.items()]
    rows.append([btn('Free Checks', 'party', callback_data='free')])
    rows.append([btn('Main Menu', 'home', callback_data='back_menu')])
    return kb(*rows)


def upi_link(price, note):
    return f"upi://pay?pa={UPI_ID}&pn={_quote(UPI_NAME)}&am={price}&cu=INR&tn={_quote(note)}"


def make_qr(data):
    if qrcode is None:
        return None
    try:
        q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
        q.add_data(data)
        q.make(fit=True)
        buf = BytesIO()
        q.make_image(fill_color="black", back_color="white").save(buf)
        return buf.getvalue()
    except Exception:
        return None


def _my_premium_text(uid):
    key, exp = plan_info(uid)
    if key:
        lim = PLANS[key]['limit']
        return "\n".join([
            bq(f"{E('star')} {sc('Premium member')}"), "",
            row('star', 'Plan', sc(PLANS[key]['name'])),
            row('calendar', 'Active Until', _fmt(exp)),
            row('bolt', 'Daily Limit', sc('Unlimited') if lim is None else lim),
            row('mail', 'Used Today', _lim_txt(uid)),
        ]), True
    return "\n".join([
        bq(f"{E('user')} {sc('You are on the free plan')}"), "",
        row('bolt', 'Daily Limit', user_limit(uid)),
        row('mail', 'Used Today', _lim_txt(uid)),
        SEP, f"{E('star')} {sc('Go premium for 100, 200 or unlimited checks a day.')}",
    ]), False


# ─────────────────────────── checking UI ───────────────────────────────────
_STATUS = {'taken': ('err', 'Tᴀᴋᴇɴ'), 'not_taken': ('ok', 'Nᴏᴛ Tᴀᴋᴇɴ')}


def animate_check(chat_id, email, stop_event, frames_per_sec=0.5):
    holder = {'id': None}

    def loop():
        i = 0
        while not stop_event.is_set():
            f = SPINNER[i % len(SPINNER)]
            t = f"{E('spin')} <b>{sc('Checking')}</b> ➛ <code>{esc(email)}</code> {f}"
            if holder['id'] is None:
                holder['id'] = send_message(chat_id, t)
            else:
                edit_message(chat_id, holder['id'], t)
            i += 1
            stop_event.wait(1 / frames_per_sec)

    th = threading.Thread(target=loop, daemon=True)
    th.start()

    def finish(result_text, reply_markup=None):
        stop_event.set()
        th.join(timeout=3)
        if holder['id'] is None:
            send_message(chat_id, result_text, reply_markup=reply_markup)
        else:
            _edit_raw(chat_id, holder['id'], result_text, reply_markup)

    return finish


_BUSY, _bl = set(), threading.Lock()


def _acquire(uid):
    with _bl:
        if uid in _BUSY:
            return False
        _BUSY.add(uid)
        return True


def _release(uid):
    with _bl:
        _BUSY.discard(uid)


def _result_kb():
    return back_kb([btn('Channel', 'channel', url=CHANNEL_URL)])


def _single_job(chat, email):
    try:
        stop = threading.Event()
        fin = animate_check(chat, email, stop)
        res = check_hi2_email(email)
        stop.set()
        log_check(chat, email, res)
        if res != 'unknown':
            add_usage(chat, 1)
        if res in _STATUS:
            e, label = _STATUS[res]
            status = f"{E(e)} <b>{label}</b>"
        else:
            status = "💭 <b>Uɴᴋɴᴏᴡɴ</b>"
        rem = remaining(chat)
        text = "\n".join([
            bq(f"{E('stats')} {sc('Availability report')} 💐"), "",
            row('mail', 'Email', f"<code>{esc(email)}</code>"),
            row('star', 'Status', status),
            row('bolt', 'Left Today', '∞' if rem is None else rem),
        ])
        fin(text, _result_kb())
        log(f"{P('mail')} <b>{sc('Single check')}</b>\n{_utag_id(chat)}\n"
            f"{P('mail')} <code>{esc(email)}</code> ➛ <b>{res}</b>")
    except Exception as ex:
        print(f"{spy28}[!] single job: {ex}{reset}")
    finally:
        _release(chat)


def process_single(chat_id, raw_input):
    tidy_last(chat_id)
    A = (raw_input or '').strip().lower()
    if not A:
        return
    if '@' in A:
        h, d = A.split('@', 1)
        if d not in SUPPORTED_DOMAINS:
            send_message(chat_id, "\n".join([
                bq(f"{E('err')} {sc('Invalid domain')}"), "",
                sc('Please use one of the supported domains'),
                "<code>" + ", ".join('@' + x for x in SUPPORTED_DOMAINS) + "</code>"]),
                reply_markup=back_kb())
            return
        email = f"{h}@{d}"
    else:
        email = f"{A}@hi2.in"
    rem = remaining(chat_id)
    if rem is not None and rem < 1:
        return send_limit(chat_id)
    if not _acquire(chat_id):
        return notice(chat_id, f"{E('warn')} {sc('Your previous check is still running, please wait.')}", ttl=6)
    threading.Thread(target=_single_job, args=(chat_id, email), daemon=True).start()


def _bulk_render(lines, header_extra=''):
    return "\n".join([bq(f"{E('stats')} {sc('Availability report')} 💐"), ""] + lines +
                     ([header_extra] if header_extra else []))


def _cooldown_secs(done, total, unlimited):
    if done >= total:
        return 0
    if unlimited:
        return UNL_COOLDOWN if done % UNL_COOLDOWN_EVERY == 0 else 0
    if done % LONG_COOLDOWN_EVERY == 0:
        return LONG_COOLDOWN
    if done % CHUNK_SIZE == 0:
        return CHUNK_COOLDOWN
    return 0


def _bulk_job(chat, items):
    try:
        n = len(items)
        unlimited = user_limit(chat) is None
        from concurrent.futures import ThreadPoolExecutor
        pool = ThreadPoolExecutor(BULK_WORKERS)
        futs = {}
        cnt = {'t': 0, 'f': 0, 'u': 0}
        all_lines = []
        chunk_lines = []
        mid = None
        parts = (n + CHUNK_SIZE - 1) // CHUNK_SIZE

        def render(part, extra=''):
            tail = f" · {part}/{parts}" if parts > 1 else ''
            return "\n".join([bq(f"{E('stats')} {sc('Availability report')} 💐{tail}"), ""]
                             + chunk_lines + ([extra] if extra else []))

        for i, em in enumerate(items, 1):
            part = (i - 1) // CHUNK_SIZE + 1
            cur = f"{E('spin')} <b>{sc('Checking')}</b> ➛ <code>{esc(em)}</code> ({i}/{n})"
            if (i - 1) % CHUNK_SIZE == 0:
                for j in range(i, min(i + CHUNK_SIZE, n + 1)):
                    futs[j] = pool.submit(check_hi2_email, items[j - 1])
            if (i - 1) % CHUNK_SIZE == 0:
                chunk_lines = []
                mid = send_message(chat, render(part, cur))
            elif mid:
                _edit_raw(chat, mid, render(part, cur))
            try:
                res = futs.pop(i).result()
            except Exception:
                res = 'unknown'
            log_check(chat, em, res)
            if res == 'taken':
                a, b_ = '❌', 'Tᴀᴋᴇɴ'
                cnt['t'] += 1
            elif res == 'not_taken':
                a, b_ = '🍀', 'Fʀᴇᴇ'
                cnt['f'] += 1
            else:
                a, b_ = '❔', 'Uɴᴋɴᴏᴡɴ'
                cnt['u'] += 1
            if res != 'unknown':
                add_usage(chat, 1)
            line = f"{i}. {a} <code>{esc(em)}</code> ➛ <b>{b_}</b>"
            chunk_lines.append(line)
            all_lines.append(line)
            time.sleep(0.2)
            wait = _cooldown_secs(i, n, unlimited)
            if wait and mid:
                end = time.time() + wait
                last_left = None
                while True:
                    left = int(end - time.time() + 0.99)
                    if left <= 0:
                        break
                    if left != last_left:
                        last_left = left
                        done_blocks = int(10 * (wait - left) / wait)
                        bar = '█' * done_blocks + '░' * (10 - done_blocks)
                        _edit_raw(chat, mid, render(part, "\n".join([
                            SEP,
                            f"{E('time')} <b>{sc('Cooldown')}</b> ➛ <b>{left}s</b>",
                            f"<code>{bar}</code>",
                            f"{E('bolt')} {sc('Next')} {CHUNK_SIZE} {sc('mails start automatically')}"])))
                    time.sleep(0.3)
            elif wait:
                time.sleep(wait)
            if mid and (i % CHUNK_SIZE == 0 or i == n):
                _edit_raw(chat, mid, render(part))
        rem = remaining(chat)
        final = "\n".join([
            bq(f"{E('stats')} {sc('Bulk summary')} 💐"), "",
            row('ok', 'Total Checked', n),
            row('err', 'Taken', cnt['t']) + "  ·  " + row('ok', 'Free', cnt['f']),
            row('bolt', 'Left Today', '∞' if rem is None else rem),
            row('channel', 'Channel', '@ErebusRedirect'),
        ] + ([f"{E('warn')} {sc('Unknown results are not counted against your limit.')}"] if cnt['u'] else []))
        send_message(chat, final, reply_markup=_result_kb())
        body = ''
        for l in all_lines:
            if len(body) + len(l) > 3200:
                break
            body += l + "\n"
        log(f"{P('box')} <b>{sc('Bulk check')}</b> ‣ {n}\n{_utag_id(chat)}\n" + body)
    except Exception as ex:
        print(f"{spy28}[!] bulk job: {ex}{reset}")
    finally:
        try:
            pool.shutdown(wait=False)
        except Exception:
            pass
        _release(chat)


def _bulk_pattern():
    doms = '|'.join(_re.escape(d) for d in SUPPORTED_DOMAINS)
    return _re.compile(r'^[a-z0-9][a-z0-9._-]{0,63}@(?:' + doms + r')$')


def _bulk_rejected(C, bad):
    lines = [bq(f"{E('err')} {sc('Wrong format')}"), "",
             row('pin', 'Format', "<code>name@hi2.in</code>  <code>name@telegmail.com</code>"),
             row('pin', 'Separate By', sc('Space, comma or new line')),
             row('pin', 'Example', "<code>john@hi2.in, jane@telegmail.com</code>"), SEP]
    if bad:
        lines.append(f"{E('err')} <b>{sc('Not accepted')}</b>")
        lines += [f"• <code>{esc(t[:40])}</code>" for t in bad[:10]]
        if len(bad) > 10:
            lines.append(f"… +{len(bad) - 10}")
        lines.append(SEP)
    lines.append(f"{E('bolt')} {sc('Rewrite your list in the correct format and send it again.')}")
    notice(C, "\n".join(lines), ttl=40, reply_markup=back_kb())


def process_bulk(chat_id, text):
    C = chat_id
    tokens = [t for t in _re.split(r'[,\s]+', (text or '').strip().lower()) if t]
    pat = _bulk_pattern()
    bad = [t for t in tokens if not pat.match(t)]
    if not tokens or bad:
        with _tl:
            _LAST.pop(C, None)
        return _bulk_rejected(C, bad)
    tidy_last(C)
    seen = set()
    B = []
    for t in tokens:
        if t not in seen:
            seen.add(t)
            B.append(t)
    rem = remaining(C)
    if rem is not None and rem < 1:
        return send_limit(C)
    allowed = BULK_MAX if rem is None else min(BULK_MAX, rem)
    total = len(B)
    if total > allowed:
        why = (f"{sc('Max')} {BULK_MAX} {sc('emails per batch')}" if allowed == BULK_MAX
               else f"{sc('Only')} {rem} {sc('checks left today')}")
        send_message(C, "\n".join([
            bq(f"{E('warn')} {sc('Limit applied')}"), "",
            f"{E('pin')} {why}",
            f"{E('ok')} {sc('Checking first')} <b>{allowed}</b> {sc('of')} <b>{total}</b>"]),
            reply_markup=None if allowed == BULK_MAX else kb(
                [btn('Buy Premium', 'pay', style='primary', callback_data='buy')]))
        B = B[:allowed]
    if not _acquire(C):
        return notice(C, f"{E('warn')} {sc('Your previous check is still running, please wait.')}", ttl=6)
    threading.Thread(target=_bulk_job, args=(C, B), daemon=True).start()


# ─────────────────────────── admin screens ─────────────────────────────────
def admin_text():
    return "\n".join([bq(f"{E('admin')} {sc('Admin panel')}"), "",
                      row('pay', 'Pending Payments', pending_payments())])


def admin_kb():
    return kb(
        [btn('Statistics', 'stats', callback_data='astats'), btn('Users', 'user', callback_data='ausers')],
        [btn('Premium Users', 'star', callback_data='apremium'), btn('Broadcast', 'channel', callback_data='abroadcast')],
        [btn('Export Users', 'group', callback_data='aexport'), btn('Ban / Unban', 'ban', style='danger', callback_data='aban')],
        [btn('User Info', 'id', callback_data='auserinfo'), btn('Message One User', 'mail', callback_data='amsg')],
        [btn('Check Report', 'stats', style='primary', callback_data='acheck')],
        [btn('Backup Now', 'box', callback_data='abackup'), btn('Restore Backup', 'lock', style='danger', callback_data='arestore')],
        [btn('Create Token', 'lock', callback_data='atoken'), btn('Tokens', 'box', callback_data='atokens')],
        [btn('Tasks', 'pin', callback_data='atasks')],
        [btn('Main Menu', 'home', callback_data='back_menu')])


def _admin_stats_text():
    day0 = _now() - (_now() + 19800) % 86400
    with db() as con:
        total = con.execute("SELECT COUNT(*) n FROM users").fetchone()['n']
        active = con.execute("SELECT COUNT(*) n FROM users WHERE last_seen>=?", (_now() - 7 * 86400,)).fetchone()['n']
        prem = con.execute("SELECT COUNT(*) n FROM premium WHERE expires_at>?", (_now(),)).fetchone()['n']
        banned = con.execute("SELECT COUNT(*) n FROM users WHERE banned=1").fetchone()['n']
        joined = con.execute("SELECT COUNT(*) n FROM users WHERE joined_at>=?", (day0,)).fetchone()['n']
        checks = con.execute("SELECT COALESCE(SUM(count),0) n FROM usage_daily WHERE day=?", (_today(),)).fetchone()['n']
        rev = con.execute("SELECT COALESCE(SUM(amount),0) n FROM payments WHERE status='approved'").fetchone()['n']
    return "\n".join([
        bq(f"{E('stats')} {sc('Admin statistics')}"), "",
        row('group', 'Total Users', total), row('bolt', 'Active 7 Days', active),
        row('star', 'Premium Users', prem), row('ban', 'Banned Users', banned),
        row('title', 'Joined Today', joined), row('mail', 'Checks Today', checks),
        row('money', 'Revenue', f"₹{rev}"), row('pay', 'Pending Payments', pending_payments())])


def _restore_prompt():
    return "\n".join([bq(f"{E('lock')} {sc('Restore backup')}"), "",
                      f"{E('pin')} {sc('Send the backup file (erebus_backup_*.sqlite3) as a document now.')}",
                      f"{E('warn')} {sc('This replaces the current database. A safety copy is kept on the server.')}",
                      sc('Send /cancel to stop.')])


def _admin_help_text():
    return "\n".join([bq(f"{E('id')} {sc('Admin commands')}"), "",
                      "<code>/userinfo @username</code>",
                      "<code>/premium @username days [p100|p200|unl]</code>",
                      "<code>/removepremium @username</code>",
                      "<code>/setlimit @username number|default</code>",
                      "<code>/msg @username your message</code>",
                      "<code>/ban @username</code>  <code>/unban @username</code>",
                      "<code>/users</code>  <code>/stats</code>  <code>/admin</code>",
                      "<code>/backup</code>  <code>/restore</code>",
                      "<code>/token [CODE] checks max_users [days]</code>",
                      "<code>/tokens</code>  <code>/deltoken CODE</code>  <code>/tasks</code>",
                      "<code>/givechecks @username number</code>",
                      "<code>/proxies</code>  <code>/addproxy ip:port</code>  <code>/calibrate name@hi2.in</code>"])


def _userinfo_text(r):
    uid = r['user_id']
    key, exp = plan_info(uid)
    return "\n".join([
        bq(f"{E('user')} {sc('User info')}"), "",
        row('user', 'Name', esc(r['name'] or '-') + (f" (@{esc(r['username'])})" if r['username'] else '')),
        row('id', 'ID', f"<code>{uid}</code>"),
        row('star', 'Plan', sc(PLANS[key]['name']) + f" ({_dshort(exp)})" if key else sc('Free')),
        row('mail', 'Today', _lim_txt(uid)), row('box', 'Total Checks', total_checks(uid)),
        row('calendar', 'Joined', _fmt(r['joined_at'])), row('time', 'Last Seen', _fmt(r['last_seen'])),
        row('ban', 'Banned', sc('Yes') if r['banned'] else sc('No'))])


# ─────────────────────────── payments ──────────────────────────────────────
def _pay_caption(pid, verdict=''):
    with db() as con:
        p = con.execute("SELECT * FROM payments WHERE id=?", (pid,)).fetchone()
        u = con.execute("SELECT * FROM users WHERE user_id=?", (p['user_id'],)).fetchone()
    handle = f"@{u['username']}" if u and u['username'] else 'no username'
    return "\n".join([
        bq(f"{E('pay')} {sc('New payment request')} #{pid}"), "",
        row('user', 'User', f"{esc(u['name'] if u else '')} ({esc(handle)})"),
        row('id', 'ID', f"<code>{p['user_id']}</code>"),
        row('box', 'Plan', sc(PLANS[p['plan']]['name']) + f" ({p['days']} {sc('days')})"),
        row('money', 'Amount', f"₹{p['amount']}"), SEP,
        verdict or sc('Check the screenshot, then approve or reject.')])


def _pay_submit(uid, chat, m, st):
    key = st['plan']
    p = PLANS[key]
    fid = m['photo'][-1]['file_id']
    with db() as con:
        pid = con.execute("INSERT INTO payments(user_id,plan,days,amount,file_id,status,created_at) "
                          "VALUES(?,?,?,?,?,'pending',?)",
                          (uid, key, p['days'], p['price'], fid, _now())).lastrowid
    STATE.pop(uid, None)
    markup = kb([btn('Approve', 'ok', style='success', callback_data=f"payok:{pid}"),
                 btn('Reject', 'err', style='danger', callback_data=f"payno:{pid}")])
    fwd = send_photo(OWNER_ID, fid, _pay_caption(pid), markup) if OWNER_ID else None
    log_photo(fid, _plainify(_pay_caption(pid)))
    sweep(chat)
    if fwd:
        tidy(chat, m['message_id'])
    send_message(chat, "\n".join([
        bq(f"{E('ok')} {sc('Screenshot received')}"), "",
        row('pin', 'Payment', f"#{pid}"), row('time', 'Status', sc('Waiting for approval')), SEP,
        f"{E('bell')} {sc('You will get a message here as soon as it is approved.')}"]),
        reply_markup=back_kb())


def notify_premium(uid, key, expiry):
    lim = PLANS[key]['limit']
    t = "\n".join([bq(f"{E('party')} {sc('Congratulations!')}"),
                   head('star', 'Premium Activated', ' ❗️'), "",
                   row('box', 'Plan', sc(PLANS[key]['name'])),
                   row('calendar', 'Valid Till', _fmt(expiry)),
                   row('bolt', 'Daily Limit', sc('Unlimited') if lim is None else lim)])
    return bool(send_message(uid, t, reply_markup=back_kb()))


def _review(cb, approve):
    uid = cb['from']['id']
    if not is_admin(uid):
        return answer_callback(cb['id'], 'Not allowed.', True)
    pid = int(cb['data'].split(':')[1])
    status = 'approved' if approve else 'rejected'
    with db() as con:
        done = con.execute("UPDATE payments SET status=?, reviewed_at=? WHERE id=? AND status='pending'",
                           (status, _now(), pid)).rowcount
        p = con.execute("SELECT * FROM payments WHERE id=?", (pid,)).fetchone()
    if not done or not p:
        return answer_callback(cb['id'], 'Already reviewed.', True)
    target = p['user_id']
    if approve:
        exp = grant(target, p['plan'])
        ok = notify_premium(target, p['plan'], exp)
        verdict = f"{E('ok')} <b>{sc('Approved')}</b> — {sc('until')} {_dshort(exp)}"
        log(f"{P('ok')} <b>{sc('Payment approved')}</b> #{pid}\n{_utag_id(target)}\n"
            f"{sc(PLANS[p['plan']]['name'])} · ₹{p['amount']} · {sc('until')} {_dshort(exp)}")
        threading.Thread(target=backup_now, args=('payment',), daemon=True).start()
    else:
        ok = bool(send_message(target, "\n".join([
            bq(f"{E('err')} {sc('Payment rejected')}"), "", sc('Your payment could not be verified.'),
            f"{sc('If you think this is a mistake, contact')} @Noxmirage"]), reply_markup=back_kb()))
        verdict = f"{E('err')} <b>{sc('Rejected')}</b>"
        log(f"{P('err')} <b>{sc('Payment rejected')}</b> #{pid}\n{_utag_id(target)}")
    if not ok:
        verdict += f"\n{E('warn')} {sc('User could not be notified.')}"
    msg = cb.get('message') or {}
    _call('editMessageCaption', {'chat_id': msg['chat']['id'], 'message_id': msg['message_id'],
                                 'caption': _pay_caption(pid, verdict), 'parse_mode': 'HTML',
                                 'reply_markup': json.dumps({'inline_keyboard': []})})
    answer_callback(cb['id'], 'Done.')


# ─────────────────────────── broadcast ─────────────────────────────────────
def _broadcast_job(admin_chat, src, status_mid):
    with db() as con:
        ids = [r['user_id'] for r in con.execute("SELECT user_id FROM users WHERE banned=0")]
    sent = failed = 0
    n = len(ids)
    for i, u in enumerate(ids, 1):
        ok = False
        for _t in range(3):
            r = _call('copyMessage', {'chat_id': u, 'from_chat_id': src[0], 'message_id': src[1]})
            if r.get('ok'):
                ok = True
                break
            ra = (r.get('parameters') or {}).get('retry_after')
            if ra:
                time.sleep(min(int(ra), 30))
                continue
            break
        sent += ok
        failed += (not ok)
        if i % 25 == 0 and status_mid:
            edit_message(admin_chat, status_mid, f"{E('spin')} {sc('Broadcasting')} {i}/{n}")
        time.sleep(0.05)
    with db() as con:
        con.execute("INSERT INTO broadcasts(admin_id,sent,failed,created_at) VALUES(?,?,?,?)",
                    (OWNER_ID, sent, failed, _now()))
    rep = "\n".join([head('ok', 'Broadcast Finished', ' ❗️'), "", row('ok', 'Delivered', sent),
                     row('err', 'Failed', failed), row('group', 'Total', n)])
    if status_mid:
        _edit_raw(admin_chat, status_mid, rep, back_kb())
    else:
        send_message(admin_chat, rep, reply_markup=back_kb())
    _del(*src)
    log(f"{P('channel')} <b>{sc('Broadcast finished')}</b>\n{P('ok')} {sent} · {P('err')} {failed} · {P('group')} {n}")


# ─────────────────────────── update interceptor ────────────────────────────
STATE = {}

import secrets as _secrets

REF_BONUS = 40
_BOT_USER = {}
_RFAIL = {}


def bot_username():
    if not _BOT_USER.get('n'):
        r = _call('getMe')
        _BOT_USER['n'] = (r.get('result') or {}).get('username') or ''
    return _BOT_USER['n']


def _ref_link(uid):
    u = bot_username()
    return f"https://t.me/{u}?start=ref_{uid}" if u else ''


def _go_free_kb(*top):
    return kb(*top, [btn('Free Checks', 'party', callback_data='free')],
              [btn('Main Menu', 'home', callback_data='back_menu')])


def free_text(uid):
    r = get_user(uid)
    return "\n".join([
        bq(f"{E('party')} {sc('Free checks')}"), "",
        row('bolt', 'Bonus Balance', bonus_of(uid)),
        row('group', 'Referrals', int(r['ref_count'] or 0) if r else 0), SEP,
        f"{E('bolt')} {sc('Redeem')} ➛ {sc('use a token code')}",
        f"{E('group')} {sc('Refer')} ➛ +{REF_BONUS} {sc('checks per friend')}",
        f"{E('pin')} {sc('Tasks')} ➛ {sc('complete tasks, earn checks')}",
        "", f"{E('star')} {sc('Bonus checks are used after your daily checks.')}"])


def free_kb():
    return kb([btn('Redeem Code', 'bolt', callback_data='redeem'), btn('Refer & Earn', 'group', callback_data='refer')],
              [btn('Tasks', 'pin', callback_data='tasks')],
              [btn('Main Menu', 'home', callback_data='back_menu')])


def redeem_prompt():
    return "\n".join([bq(f"{E('bolt')} {sc('Redeem code')}"), "",
                      f"{E('pin')} {sc('Send your token code now.')}", sc('Send /cancel to stop.')])


def _redeem_locked(uid):
    now = time.time()
    l = [t for t in _RFAIL.get(uid, []) if now - t < 600]
    _RFAIL[uid] = l
    return len(l) >= 5


def redeem_token(uid, code):
    code = (code or '').strip().upper()
    with db() as con:
        t = con.execute("SELECT * FROM tokens WHERE code=? AND active=1", (code,)).fetchone()
        if not t:
            return 'invalid', None
        if t['expires_at'] and t['expires_at'] < _now():
            return 'expired', None
        if con.execute("SELECT 1 FROM token_uses WHERE code=? AND user_id=?", (code, uid)).fetchone():
            return 'used', None
        if con.execute("UPDATE tokens SET used=used+1 WHERE code=? AND used<max_uses", (code,)).rowcount == 0:
            return 'exhausted', None
        con.execute("INSERT INTO token_uses(code,user_id,used_at) VALUES(?,?,?)", (code, uid, _now()))
        con.execute("UPDATE users SET bonus=COALESCE(bonus,0)+? WHERE user_id=?", (t['checks'], uid))
    return 'ok', t['checks']


def create_token(a):
    a = list(a)
    code = None
    if a and not a[0].isdigit():
        code = _re.sub(r'[^A-Za-z0-9_-]', '', a[0]).upper()[:24]
        a = a[1:]
        if len(code) < 3:
            return None, 'format'
    if len(a) not in (2, 3) or not all(x.isdigit() for x in a):
        return None, 'format'
    checks, maxu = int(a[0]), int(a[1])
    days = int(a[2]) if len(a) == 3 else 0
    if checks < 1 or maxu < 1:
        return None, 'format'
    if not code:
        code = 'ER' + _secrets.token_hex(3).upper()
    with db() as con:
        if con.execute("SELECT 1 FROM tokens WHERE code=?", (code,)).fetchone():
            return None, 'exists'
        con.execute("INSERT INTO tokens(code,checks,max_uses,used,expires_at,created_at,active) "
                    "VALUES(?,?,?,0,?,?,1)",
                    (code, checks, maxu, _now() + days * 86400 if days else None, _now()))
    return code, ''


def token_created_text(code):
    with db() as con:
        t = con.execute("SELECT * FROM tokens WHERE code=?", (code,)).fetchone()
    return "\n".join([bq(f"{E('ok')} {sc('Token created')}"), "",
                      row('lock', 'Code', f"<code>{esc(code)}</code>"), row('bolt', 'Checks', t['checks']),
                      row('group', 'Max Users', t['max_uses']),
                      row('calendar', 'Expires', _dshort(t['expires_at']) if t['expires_at'] else sc('Never'))])


def admin_tokens_screen():
    with db() as con:
        ts = con.execute("SELECT * FROM tokens WHERE active=1 ORDER BY created_at DESC LIMIT 12").fetchall()
    lines = [bq(f"{E('lock')} {sc('Tokens')}"), ""]
    if not ts:
        lines.append(sc('No active tokens.'))
    for t in ts:
        exp = _dshort(t['expires_at']) if t['expires_at'] else sc('Never')
        lines.append(f"<code>{esc(t['code'])}</code> ➛ {t['checks']} {sc('checks')} · {t['used']}/{t['max_uses']} · {exp}")
    rows = [[btn(f"Delete {t['code']}", 'err', style='danger', callback_data=f"tokdel:{t['code']}")] for t in ts[:8]]
    rows += [[btn('Create Token', 'ok', style='success', callback_data='atoken')],
             [btn('Admin Panel', 'admin', callback_data='admin')]]
    return "\n".join(lines), kb(*rows)


def token_prompt():
    return "\n".join([bq(f"{E('lock')} {sc('Create token')}"), "",
                      f"{E('pin')} {sc('Send')}: <code>checks max_users [days]</code>",
                      f"{sc('Example')}: <code>50 10 7</code> ({sc('50 checks, 10 users, valid 7 days')})",
                      f"{sc('Custom code')}: <code>PROMO 50 10</code>", sc('Send /cancel to stop.')])


def refer_text(uid):
    r = get_user(uid)
    link = _ref_link(uid)
    lines = [bq(f"{E('group')} {sc('Refer & earn')}"), "",
             row('bolt', 'Per Referral', f"+{REF_BONUS} {sc('checks')}"),
             row('group', 'Referred', int(r['ref_count'] or 0) if r else 0),
             row('star', 'Bonus Balance', bonus_of(uid)), SEP]
    if link:
        lines += [f"{E('link')} {sc('Your link')}", f"<code>{esc(link)}</code>", "",
                  f"{E('pin')} {sc('You get the bonus when a NEW user starts the bot with your link.')}"]
    else:
        lines.append(f"{E('warn')} {sc('Link is unavailable right now, try again later.')}")
    return "\n".join(lines)


def refer_kb(uid):
    link = _ref_link(uid)
    rows = []
    if link:
        share = "https://t.me/share/url?url=" + _quote(link) + "&text=" + _quote(
            "Check Hi2 mail availability free!")
        rows.append([btn('Share Link', 'channel', url=share)])
    rows.append([btn('Back', 'home', callback_data='free')])
    return kb(*rows)


def task_status(uid, tid):
    with db() as con:
        r = con.execute("SELECT status FROM task_subs WHERE task_id=? AND user_id=? ORDER BY "
                        "CASE status WHEN 'approved' THEN 0 WHEN 'pending' THEN 1 ELSE 2 END, id DESC LIMIT 1",
                        (tid, uid)).fetchone()
    return r['status'] if r else None


def tasks_screen(uid):
    with db() as con:
        ts = con.execute("SELECT * FROM tasks WHERE active=1 ORDER BY id DESC LIMIT 20").fetchall()
    lines = [bq(f"{E('pin')} {sc('Tasks')}"), "", row('bolt', 'Bonus Balance', bonus_of(uid)), SEP]
    if not ts:
        lines.append(sc('No tasks right now. Check back soon!'))
    else:
        lines.append(f"{E('pin')} {sc('Pick a task, finish it and send a screenshot as proof.')}")
    rows = []
    for t in ts:
        mark = {'approved': '✅ ', 'pending': '⏳ '}.get(task_status(uid, t['id']), '')
        rows.append([btn(f"{mark}{t['title']} (+{t['reward']})", 'pin', callback_data=f"task:{t['id']}")])
    rows.append([btn('Back', 'home', callback_data='free')])
    return "\n".join(lines), kb(*rows)


def task_detail(uid, tid):
    with db() as con:
        t = con.execute("SELECT * FROM tasks WHERE id=? AND active=1", (tid,)).fetchone()
    if not t:
        return None, None
    st = task_status(uid, tid)
    stline = {'approved': f"{E('ok')} {sc('Completed')}",
              'pending': f"{E('time')} {sc('Waiting for approval')}"}.get(st, '')
    text = "\n".join([bq(f"{E('pin')} {sc('Task')}"), "", row('pin', 'Title', esc(t['title'])),
                      row('bolt', 'Reward', f"+{t['reward']} {sc('checks')}"), SEP, esc(t['description'])]
                     + (["", stline] if stline else []))
    rows = []
    if st not in ('approved', 'pending'):
        rows.append([btn('Submit Proof', 'camera', style='success', callback_data=f"tsub:{tid}")])
    rows.append([btn('Back To Tasks', 'home', callback_data='tasks')])
    return text, kb(*rows)


def _task_caption(sid, verdict=''):
    with db() as con:
        s = con.execute("SELECT * FROM task_subs WHERE id=?", (sid,)).fetchone()
        t = con.execute("SELECT * FROM tasks WHERE id=?", (s['task_id'],)).fetchone()
        u = con.execute("SELECT * FROM users WHERE user_id=?", (s['user_id'],)).fetchone()
    handle = f"@{u['username']}" if u and u['username'] else 'no username'
    return "\n".join([bq(f"{E('pin')} {sc('Task proof')} #{sid}"), "",
                      row('user', 'User', f"{esc(u['name'] if u else '')} ({esc(handle)})"),
                      row('id', 'ID', f"<code>{s['user_id']}</code>"),
                      row('pin', 'Task', esc(t['title'] if t else '?')),
                      row('bolt', 'Reward', f"+{t['reward'] if t else 0} {sc('checks')}"), SEP,
                      verdict or sc('Check the screenshot, then approve or reject.')])


def _task_submit(uid, chat, m, st):
    tid = st['task']
    fid = m['photo'][-1]['file_id']
    with db() as con:
        t = con.execute("SELECT * FROM tasks WHERE id=? AND active=1", (tid,)).fetchone()
    if not t:
        STATE.pop(uid, None)
        tidy(chat, m['message_id'])
        return notice(chat, f"{E('err')} {sc('This task is no longer available.')}", ttl=8)
    if task_status(uid, tid) in ('approved', 'pending'):
        STATE.pop(uid, None)
        tidy(chat, m['message_id'])
        return notice(chat, f"{E('warn')} {sc('You already submitted this task.')}", ttl=8)
    with db() as con:
        sid = con.execute("INSERT INTO task_subs(task_id,user_id,file_id,status,created_at) "
                          "VALUES(?,?,?,'pending',?)", (tid, uid, fid, _now())).lastrowid
    STATE.pop(uid, None)
    markup = kb([btn('Approve', 'ok', style='success', callback_data=f"tkok:{sid}"),
                 btn('Reject', 'err', style='danger', callback_data=f"tkno:{sid}")])
    fwd = send_photo(OWNER_ID, fid, _task_caption(sid), markup) if OWNER_ID else None
    log_photo(fid, _plainify(_task_caption(sid)))
    sweep(chat)
    if fwd:
        tidy(chat, m['message_id'])
    send_message(chat, "\n".join([bq(f"{E('ok')} {sc('Proof received')}"), "",
                                  row('pin', 'Task', esc(t['title'])), row('time', 'Status', sc('Waiting for approval')),
                                  SEP, f"{E('bell')} {sc('You will get your checks here as soon as it is approved.')}"]),
                 reply_markup=kb([btn('Tasks', 'pin', callback_data='tasks')],
                                 [btn('Main Menu', 'home', callback_data='back_menu')]))


def _review_task(cb, approve):
    uid = cb['from']['id']
    if not is_admin(uid):
        return answer_callback(cb['id'], 'Not allowed.', True)
    sid = int(cb['data'].split(':')[1])
    dup = False
    with db() as con:
        s = con.execute("SELECT * FROM task_subs WHERE id=?", (sid,)).fetchone()
        t = con.execute("SELECT * FROM tasks WHERE id=?", (s['task_id'],)).fetchone() if s else None
        if s and approve and con.execute(
                "SELECT 1 FROM task_subs WHERE task_id=? AND user_id=? AND status='approved' AND id!=?",
                (s['task_id'], s['user_id'], sid)).fetchone():
            dup = True
        status = 'approved' if (approve and not dup) else 'rejected'
        done = con.execute("UPDATE task_subs SET status=?, reviewed_at=? WHERE id=? AND status='pending'",
                           (status, _now(), sid)).rowcount if s else 0
        if done and status == 'approved':
            con.execute("UPDATE users SET bonus=COALESCE(bonus,0)+? WHERE user_id=?", (t['reward'], s['user_id']))
    if not done:
        return answer_callback(cb['id'], 'Already reviewed.', True)
    target = s['user_id']
    if status == 'approved':
        ok = bool(send_message(target, "\n".join([bq(f"{E('party')} {sc('Task approved!')}"), "",
                                                  row('pin', 'Task', esc(t['title'])),
                                                  row('bolt', 'You Got', f"+{t['reward']} {sc('checks')}"),
                                                  row('star', 'Bonus Balance', bonus_of(target))]),
                                reply_markup=_go_free_kb()))
        verdict = f"{E('ok')} <b>{sc('Approved')}</b> — +{t['reward']} {sc('checks')}"
    else:
        ok = bool(send_message(target, "\n".join([bq(f"{E('err')} {sc('Task proof rejected')}"), "",
                                                  row('pin', 'Task', esc(t['title'] if t else '?')),
                                                  sc('Your proof could not be verified. You can submit it again.')]),
                                reply_markup=_go_free_kb()))
        verdict = f"{E('err')} <b>{sc('Rejected')}</b>" + (f" ({sc('already rewarded')})" if dup else '')
    log(f"{P('ok') if status == 'approved' else P('err')} <b>{sc('Task ' + status)}</b> #{sid}\n{_utag_id(target)}")
    if not ok:
        verdict += f"\n{E('warn')} {sc('User could not be notified.')}"
    msg = cb.get('message') or {}
    _call('editMessageCaption', {'chat_id': msg['chat']['id'], 'message_id': msg['message_id'],
                                 'caption': _plainify(_task_caption(sid, verdict)), 'parse_mode': 'HTML',
                                 'reply_markup': json.dumps({'inline_keyboard': []})})
    answer_callback(cb['id'], 'Done.')


def admin_tasks_screen():
    with db() as con:
        ts = con.execute("SELECT * FROM tasks WHERE active=1 ORDER BY id DESC LIMIT 15").fetchall()
        pend = con.execute("SELECT COUNT(*) n FROM task_subs WHERE status='pending'").fetchone()['n']
    lines = [bq(f"{E('pin')} {sc('Tasks')}"), "", row('time', 'Pending Proofs', pend), SEP]
    if not ts:
        lines.append(sc('No active tasks.'))
    for t in ts:
        lines.append(f"#{t['id']} <b>{esc(t['title'])}</b> ➛ +{t['reward']} {sc('checks')}")
    rows = [[btn(f"Delete #{t['id']} {t['title'][:20]}", 'err', style='danger', callback_data=f"tkdel:{t['id']}")]
            for t in ts]
    rows += [[btn('Add Task', 'ok', style='success', callback_data='atkadd')],
             [btn('Admin Panel', 'admin', callback_data='admin')]]
    return "\n".join(lines), kb(*rows)


def _admin_command(uid, chat, m, text):
    parts = text.split()
    cmd = parts[0].split('@')[0].lower()
    a = parts[1:]
    tidy(chat, m['message_id'])
    usage = lambda s: notice(chat, "Usage: <code>" + s + "</code>", ttl=10)
    nf = lambda: notice(chat, f"{E('warn')} {sc('User not found. They must have started the bot.')}", ttl=8)
    if cmd == '/admin':
        show_panel(chat, admin_text(), admin_kb()); return True
    if cmd == '/stats':
        notice(chat, _admin_stats_text(), ttl=30); return True
    if cmd == '/backup':
        threading.Thread(target=backup_now, args=('manual', chat), daemon=True).start()
        notice(chat, f"{E('ok')} {sc('Backup is being sent.')}", ttl=6); return True
    if cmd == '/restore':
        STATE[uid] = {'k': 'restore'}
        remember(chat, send_message(chat, _restore_prompt())); return True
    if cmd == '/token':
        code, err = create_token(a)
        if code:
            notice(chat, token_created_text(code), ttl=60)
        elif err == 'exists':
            notice(chat, f"{E('warn')} {sc('That code already exists.')}", ttl=8)
        else:
            usage('/token [CODE] checks max_users [days]')
        return True
    if cmd == '/tokens':
        t_, k_ = admin_tokens_screen(); show_panel(chat, t_, k_); return True
    if cmd == '/deltoken':
        if len(a) != 1:
            usage('/deltoken CODE'); return True
        with db() as con:
            n = con.execute("UPDATE tokens SET active=0 WHERE code=?", (a[0].upper(),)).rowcount
        notice(chat, f"{E('ok')} {sc('Token deleted.')}" if n else f"{E('warn')} {sc('Token not found.')}", ttl=8)
        return True
    if cmd == '/tasks':
        t_, k_ = admin_tasks_screen(); show_panel(chat, t_, k_); return True
    if cmd == '/givechecks':
        if len(a) != 2 or not a[1].isdigit() or int(a[1]) < 1:
            usage('/givechecks @username number'); return True
        r = find_user(a[0])
        if not r:
            nf(); return True
        with db() as con:
            con.execute("UPDATE users SET bonus=COALESCE(bonus,0)+? WHERE user_id=?", (int(a[1]), r['user_id']))
        send_message(r['user_id'], "\n".join([bq(f"{E('party')} {sc('Bonus checks added!')}"), "",
                                              row('bolt', 'You Got', f"+{a[1]} {sc('checks')}"),
                                              row('star', 'Bonus Balance', bonus_of(r['user_id']))]),
                     reply_markup=back_kb())
        notice(chat, f"{E('ok')} +{a[1]} {sc('checks for')} {esc(_label(r))}", ttl=10); return True
    if cmd == '/users':
        export_users(chat); return True
    if cmd == '/userinfo':
        if len(a) != 1:
            usage('/userinfo @username'); return True
        r = find_user(a[0])
        notice(chat, _userinfo_text(r), ttl=30) if r else nf()
        return True
    if cmd == '/premium':
        if len(a) not in (2, 3) or not a[1].isdigit() or int(a[1]) < 1 or (len(a) == 3 and a[2] not in PLANS):
            usage('/premium @username days [p100|p200|unl]'); return True
        r = find_user(a[0])
        if not r:
            nf(); return True
        key = a[2] if len(a) == 3 else 'unl'
        exp = grant(r['user_id'], key, int(a[1]), extend=False)
        ok = notify_premium(r['user_id'], key, exp)
        notice(chat, f"{E('star')} {sc('Premium granted to')} {esc(_label(r))} {sc('until')} {_dshort(exp)} ❗️\n"
               + (f"{E('bell')} {sc('User has been notified.')}" if ok else f"{E('warn')} {sc('Could not notify the user.')}"),
               ttl=15)
        log(f"{P('star')} <b>{sc('Premium granted')}</b>\n{_utag_id(r['user_id'])}\n"
            f"{sc(PLANS[key]['name'])} · {sc('until')} {_dshort(exp)}")
        return True
    if cmd == '/removepremium':
        if len(a) != 1:
            usage('/removepremium @username'); return True
        r = find_user(a[0])
        if not r:
            nf(); return True
        with db() as con:
            con.execute("DELETE FROM premium WHERE user_id=?", (r['user_id'],))
        notice(chat, f"{E('ok')} {sc('Premium removed for')} {esc(_label(r))}", ttl=10); return True
    if cmd == '/setlimit':
        if len(a) != 2 or not (a[1].isdigit() or a[1].lower() == 'default'):
            usage('/setlimit @username number|default'); return True
        r = find_user(a[0])
        if not r:
            nf(); return True
        v = None if a[1].lower() == 'default' else int(a[1])
        with db() as con:
            con.execute("UPDATE users SET custom_limit=? WHERE user_id=?", (v, r['user_id']))
        notice(chat, f"{E('ok')} {sc('Daily limit for')} {esc(_label(r))} ➛ "
                     f"{f'{v}/day' if v is not None else f'default ({FREE_DAILY}/day)'}", ttl=10)
        return True
    if cmd in ('/ban', '/unban'):
        if len(a) != 1:
            usage(cmd + ' @username'); return True
        r = find_user(a[0])
        if not r:
            nf(); return True
        if is_admin(r['user_id']):
            notice(chat, f"{E('warn')} {sc('You cannot ban an admin.')}", ttl=6); return True
        with db() as con:
            con.execute("UPDATE users SET banned=? WHERE user_id=?", (1 if cmd == '/ban' else 0, r['user_id']))
        notice(chat, f"{E('ok')} {esc(_label(r))} ➛ {sc('banned') if cmd == '/ban' else sc('unbanned')}", ttl=10)
        log(f"{P('ban')} <b>{sc('Banned') if cmd == '/ban' else sc('Unbanned')}</b>\n{_utag_id(r['user_id'])}")
        return True
    if cmd == '/proxies':
        notice(chat, px_status(), ttl=40); return True
    if cmd == '/addproxy':
        if len(a) != 1:
            usage('/addproxy ip:port  or  user:pass@ip:port'); return True
        if px_add(a[0]):
            try:
                with open(PROXY_FILE, 'a', encoding='utf-8') as f:
                    f.write(a[0] + "\n")
            except Exception:
                pass
            notice(chat, f"{E('ok')} {sc('Proxy added.')}", ttl=8)
        else:
            notice(chat, f"{E('warn')} {sc('Invalid or already in the pool.')}", ttl=8)
        return True
    if cmd == '/calibrate':
        if len(a) != 1:
            usage('/calibrate name@hi2.in'); return True
        threading.Thread(target=_calibrate, args=(chat, a[0]), daemon=True).start(); return True
    if cmd == '/msg':
        p3 = text.split(maxsplit=2)
        if len(p3) != 3:
            usage('/msg @username your message'); return True
        r = find_user(p3[1])
        if not r:
            nf(); return True
        ok = bool(send_message(r['user_id'], p3[2], parse_mode=None))
        notice(chat, (f"{E('ok')} {sc('Message delivered to')} " if ok else f"{E('err')} {sc('Could not deliver to')} ")
               + esc(_label(r)), ttl=10)
        return True
    return False


def _handle_state_message(uid, chat, m, st):
    k = st['k']
    text = (m.get('text') or '').strip()
    mid = m['message_id']
    if k == 'shot':
        if m.get('photo'):
            _pay_submit(uid, chat, m, st)
        else:
            tidy(chat, mid)
            notice(chat, f"{E('warn')} {sc('Please send the screenshot as a photo, or /cancel to stop.')}", ttl=6)
    elif k == 'bc' and is_admin(uid):
        with db() as con:
            n = con.execute("SELECT COUNT(*) n FROM users WHERE banned=0").fetchone()['n']
        STATE[uid] = {'k': 'bcok', 'src': (chat, mid)}
        sweep(chat)
        remember(chat, send_message(chat, "\n".join([
            bq(f"{E('channel')} {sc('Confirm broadcast')}"), "",
            row('group', 'Recipients', n), SEP, sc('Send this message to every user?')]),
            reply_markup=kb([btn('Send', 'ok', style='success', callback_data='abc_go'),
                             btn('Cancel', 'err', style='danger', callback_data='abc_no')])))
    elif k == 'dm_t' and is_admin(uid):
        tidy(chat, mid)
        r = find_user(text) if text else None
        if not r:
            return notice(chat, f"{E('warn')} {sc('User not found. They must have started the bot. Try again or /cancel.')}", ttl=8)
        sweep(chat)
        STATE[uid] = {'k': 'dm_x', 'to': r['user_id'], 'label': _label(r)}
        remember(chat, send_message(chat, f"{E('pin')} {sc('Now send the message for')} {esc(_label(r))}"))
    elif k == 'dm_x' and is_admin(uid):
        tidy(chat, mid)
        STATE.pop(uid, None)
        sweep(chat)
        ok = bool(send_message(st['to'], text, parse_mode=None)) if text else False
        notice(chat, (f"{E('ok')} {sc('Message delivered to')} " if ok else f"{E('err')} {sc('Could not deliver to')} ")
               + esc(st['label']), ttl=10)
    elif k == 'restore' and is_admin(uid):
        doc = m.get('document')
        tidy(chat, mid)
        if not doc:
            return notice(chat, f"{E('warn')} {sc('Send the backup file as a document, or /cancel to stop.')}", ttl=8)
        if (doc.get('file_size') or 0) > 20 * 1024 * 1024:
            return notice(chat, f"{E('err')} {sc('File is too big (max 20 MB).')}", ttl=8)
        STATE.pop(uid, None)
        sweep(chat)
        wait_mid = send_message(chat, f"{E('spin')} {sc('Restoring backup...')}")
        data = _download_file(doc['file_id'])
        ok, err = restore_from_bytes(data) if data else (False, 'Could not download the file.')
        if wait_mid:
            _del(chat, wait_mid)
        if ok:
            notice(chat, f"{E('ok')} <b>{sc('Backup restored')}</b>\n"
                         f"{sc('Users, premium, payments and logs were loaded.')}", ttl=20)
            log(f"{P('ok')} <b>{sc('Backup restored')}</b> ‣ {esc(doc.get('file_name') or '')}")
        else:
            notice(chat, f"{E('err')} {sc('Restore failed')}: {esc(err)}\n"
                         f"{sc('Your current data was not changed.')}", ttl=15)
    elif k == 'redeem':
        tidy(chat, mid)
        if not text:
            return
        if _redeem_locked(uid):
            return notice(chat, f"{E('ban')} {sc('Too many wrong codes. Try again in 10 minutes.')}", ttl=8)
        status, val = redeem_token(uid, text)
        if status == 'ok':
            STATE.pop(uid, None)
            _RFAIL.pop(uid, None)
            show_panel(chat, "\n".join([bq(f"{E('party')} {sc('Code redeemed!')}"), "",
                                        row('bolt', 'Added', f"+{val} {sc('checks')}"),
                                        row('star', 'Bonus Balance', bonus_of(uid))]), _go_free_kb())
        else:
            if status == 'invalid':
                _RFAIL.setdefault(uid, []).append(time.time())
            msg = {'invalid': 'This code is invalid.', 'expired': 'This code has expired.',
                   'used': 'You already used this code.', 'exhausted': 'This code has reached its limit.'}[status]
            notice(chat, f"{E('err')} {sc(msg)}\n{sc('Send another code or /cancel.')}", ttl=8)
    elif k == 'tshot':
        if m.get('photo'):
            _task_submit(uid, chat, m, st)
        else:
            tidy(chat, mid)
            notice(chat, f"{E('warn')} {sc('Please send the proof as a photo, or /cancel to stop.')}", ttl=6)
    elif k == 'tkn' and is_admin(uid):
        tidy(chat, mid)
        code, err = create_token(text.split())
        if not code:
            return notice(chat, f"{E('warn')} " + (sc('That code already exists.') if err == 'exists'
                                                  else sc('Wrong format. Example: 50 10 7')), ttl=8)
        STATE.pop(uid, None)
        sweep(chat)
        show_panel(chat, token_created_text(code), kb([btn('Tokens', 'lock', callback_data='atokens')],
                                                      [btn('Admin Panel', 'admin', callback_data='admin')]))
    elif k == 'tk_t' and is_admin(uid):
        tidy(chat, mid)
        if not text:
            return
        STATE[uid] = {'k': 'tk_d', 'title': text[:60]}
        sweep(chat)
        remember(chat, send_message(chat, f"{E('pin')} {sc('Now send the task description (include the link).')}\n"
                                          f"{sc('Send /cancel to stop.')}"))
    elif k == 'tk_d' and is_admin(uid):
        tidy(chat, mid)
        if not text:
            return
        STATE[uid] = {'k': 'tk_r', 'title': st['title'], 'desc': text[:800]}
        sweep(chat)
        remember(chat, send_message(chat, f"{E('bolt')} {sc('How many checks should this task give? Send a number.')}"))
    elif k == 'tk_r' and is_admin(uid):
        tidy(chat, mid)
        if not text.isdigit() or int(text) < 1:
            return notice(chat, f"{E('warn')} {sc('Send a number like 25.')}", ttl=6)
        with db() as con:
            con.execute("INSERT INTO tasks(title,description,reward,active,created_at) VALUES(?,?,?,1,?)",
                        (st['title'], st['desc'], int(text), _now()))
        STATE.pop(uid, None)
        sweep(chat)
        t_, k_ = admin_tasks_screen()
        show_panel(chat, t_, k_)


def _handle_callback(cb):
    frm = cb.get('from', {})
    uid = frm.get('id')
    data = cb.get('data', '') or ''
    msg = cb.get('message') or {}
    chat = msg.get('chat', {}).get('id')
    mid = msg.get('message_id')
    register(frm)
    if is_banned(uid) and not is_admin(uid):
        answer_callback(cb['id'], 'Access disabled.', True); return True
    if data in ('mode_single', 'mode_bulk', 'back_menu'):
        STATE.pop(uid, None)
        if chat:
            sweep(chat, keep=mid)
        if data == 'back_menu':
            _CB[chat] = (mid, bool(msg.get('photo')))
        return False
    admin_data = data in ('admin', 'astats', 'ausers', 'apremium', 'abroadcast', 'aexport', 'aban', 'auserinfo',
                          'amsg', 'abc_go', 'abc_no', 'acheck', 'abackup', 'arestore', 'atoken', 'atokens',
                          'atasks', 'atkadd') or data.startswith(
        ('payok:', 'payno:', 'tkok:', 'tkno:', 'tkdel:', 'tokdel:'))
    if admin_data and not is_admin(uid):
        answer_callback(cb['id'], 'Not allowed.', True); return True
    if data.startswith('payok:') or data.startswith('payno:'):
        _review(cb, data.startswith('payok:')); return True
    if data.startswith(('tkok:', 'tkno:')):
        _review_task(cb, data.startswith('tkok:')); return True
    answer_callback(cb['id'])
    if data not in ('abc_go', 'abc_no'):
        STATE.pop(uid, None)
    if data == 'buy':
        STATE.pop(uid, None); sweep(chat, keep=mid); safe_edit(cb, plans_text(), plans_kb())
    elif data.startswith('plan:') and data[5:] in PLANS:
        key = data[5:]
        p = PLANS[key]
        lim = sc('Unlimited') if p['limit'] is None else f"{p['limit']} / {sc('day')}"
        caption = "\n".join([
            bq(f"{E('pay')} {sc('Pay')} ₹{p['price']} ➛ {sc(p['name'])}"), "",
            row('bank', 'UPI ID', f"<code>{esc(UPI_ID)}</code>"), row('money', 'Amount', f"₹{p['price']}"),
            row('bolt', 'Limit', lim), row('calendar', 'Validity', f"{p['days']} {sc('days')}"), SEP,
            f"1️⃣ {sc('Scan this QR with any UPI app')}", f"2️⃣ {sc('Pay the exact amount')}",
            f"3️⃣ {sc('Tap the button below and send the screenshot')}"])
        markup = kb([btn("I've Paid — Send Screenshot", 'ok', style='success', callback_data=f"paid:{key}")],
                    [btn('Back To Plans', 'home', callback_data='buy')])
        sweep(chat)
        qr = make_qr(upi_link(p['price'], p['name']))
        if qr:
            sent = send_photo(chat, qr, caption, markup)
        else:
            sent = send_message(chat, caption + f"\n\n{E('warn')} {sc('QR is unavailable, please pay to the UPI ID above.')}",
                                reply_markup=markup)
        remember(chat, sent)
        _del(chat, mid)
    elif data.startswith('paid:') and data[5:] in PLANS:
        if pending_payments(uid) >= MAX_PENDING:
            return answer_callback(cb['id'], 'You already have pending payments. Please wait for approval.', True) or True
        STATE[uid] = {'k': 'shot', 'plan': data[5:]}
        remember(chat, send_message(chat, f"{E('camera')} {sc('Send your payment screenshot now as a photo.')}\n"
                                          f"{sc('Send /cancel to stop.')}"))
    elif data == 'mypremium':
        t, has = _my_premium_text(uid)
        safe_edit(cb, t, back_kb([btn('Extend Premium' if has else 'Buy Premium', 'pay',
                                     style='primary', callback_data='buy')]))
    elif data == 'mystats':
        key, exp = plan_info(uid)
        r = get_user(uid)
        safe_edit(cb, "\n".join([bq(f"{E('stats')} {sc('Your statistics')}"), "",
                                 row('box', 'Total Checked', total_checks(uid)), row('mail', 'Today', _lim_txt(uid)),
                                 row('star', 'Plan', sc(PLANS[key]['name']) if key else sc('Free')),
                                 row('calendar', 'Joined', _dshort(r['joined_at']) if r else '-')]), back_kb())
    elif data == 'admin':
        safe_edit(cb, admin_text(), admin_kb())
    elif data == 'astats':
        safe_edit(cb, _admin_stats_text(), admin_kb())
    elif data == 'ausers':
        with db() as con:
            rs = con.execute("SELECT * FROM users ORDER BY joined_at DESC LIMIT 25").fetchall()
            n = con.execute("SELECT COUNT(*) n FROM users").fetchone()['n']
        lines = [bq(f"{E('group')} {sc('Latest 25 users')} ({n} {sc('total')})"), ""]
        lines += [f"{E('user')} {esc(_label(r))} ➛ <code>{r['user_id']}</code>" for r in rs]
        safe_edit(cb, "\n".join(lines), admin_kb())
    elif data == 'apremium':
        with db() as con:
            rs = con.execute("SELECT u.user_id,u.username,u.name,p.plan,p.expires_at FROM premium p "
                             "JOIN users u ON u.user_id=p.user_id WHERE p.expires_at>? "
                             "ORDER BY p.expires_at", (_now(),)).fetchall()
        lines = [bq(f"{E('star')} {sc('Active premium users')}"), ""]
        if not rs:
            lines.append(sc('None yet.'))
        for r in rs[:40]:
            lines.append(f"{E('star')} {esc(_label(r))} ➛ {sc(PLANS[r['plan']]['name'])} · {_dshort(r['expires_at'])}")
        safe_edit(cb, "\n".join(lines), admin_kb())
    elif data == 'aexport':
        export_users(chat)
    elif data == 'acheck':
        safe_edit(cb, check_report_text(), kb([btn('Refresh', 'spin', callback_data='acheck')],
                                              [btn('Admin Panel', 'admin', callback_data='admin')]))
    elif data == 'abackup':
        threading.Thread(target=backup_now, args=('manual', chat), daemon=True).start()
        notice(chat, f"{E('ok')} {sc('Backup is being sent.')}", ttl=6)
    elif data == 'arestore':
        STATE[uid] = {'k': 'restore'}
        remember(chat, send_message(chat, _restore_prompt()))
    elif data == 'free':
        sweep(chat, keep=mid); safe_edit(cb, free_text(uid), free_kb())
    elif data == 'redeem':
        sweep(chat, keep=mid); STATE[uid] = {'k': 'redeem'}
        safe_edit(cb, redeem_prompt(), kb([btn('Back', 'home', callback_data='free')]))
    elif data == 'refer':
        safe_edit(cb, refer_text(uid), refer_kb(uid))
    elif data == 'tasks':
        sweep(chat, keep=mid)
        t_, k_ = tasks_screen(uid)
        safe_edit(cb, t_, k_)
    elif data.startswith('task:') and data[5:].isdigit():
        t_, k_ = task_detail(uid, int(data[5:]))
        if t_:
            safe_edit(cb, t_, k_)
        else:
            notice(chat, f"{E('err')} {sc('This task is no longer available.')}", ttl=6)
    elif data.startswith('tsub:') and data[5:].isdigit():
        tid = int(data[5:])
        if task_status(uid, tid) in ('approved', 'pending'):
            return answer_callback(cb['id'], 'You already submitted this task.', True) or True
        with db() as con:
            ok_t = con.execute("SELECT 1 FROM tasks WHERE id=? AND active=1", (tid,)).fetchone()
        if not ok_t:
            return answer_callback(cb['id'], 'Task is no longer available.', True) or True
        STATE[uid] = {'k': 'tshot', 'task': tid}
        remember(chat, send_message(chat, f"{E('camera')} {sc('Send your proof screenshot now as a photo.')}\n"
                                          f"{sc('Send /cancel to stop.')}"))
    elif data == 'atoken':
        STATE[uid] = {'k': 'tkn'}; remember(chat, send_message(chat, token_prompt()))
    elif data == 'atokens':
        t_, k_ = admin_tokens_screen(); safe_edit(cb, t_, k_)
    elif data.startswith('tokdel:'):
        with db() as con:
            con.execute("UPDATE tokens SET active=0 WHERE code=?", (data[7:],))
        t_, k_ = admin_tokens_screen(); safe_edit(cb, t_, k_)
    elif data == 'atasks':
        t_, k_ = admin_tasks_screen(); safe_edit(cb, t_, k_)
    elif data == 'atkadd':
        STATE[uid] = {'k': 'tk_t'}
        remember(chat, send_message(chat, f"{E('pin')} {sc('Send the task title (example: Watch our video).')}\n"
                                          f"{sc('Send /cancel to stop.')}"))
    elif data.startswith('tkdel:') and data[6:].isdigit():
        with db() as con:
            con.execute("UPDATE tasks SET active=0 WHERE id=?", (int(data[6:]),))
        t_, k_ = admin_tasks_screen(); safe_edit(cb, t_, k_)
    elif data == 'aban':
        safe_edit(cb, "\n".join([bq(f"{E('ban')} {sc('Ban / unban')}"), "", "<code>/ban @username</code>",
                                 "<code>/unban @username</code>"]), admin_kb())
    elif data == 'auserinfo':
        safe_edit(cb, _admin_help_text(), admin_kb())
    elif data == 'abroadcast':
        STATE[uid] = {'k': 'bc'}
        remember(chat, send_message(chat, f"{E('channel')} {sc('Send the message to broadcast to all users.')}\n"
                                          f"{sc('Text, photo or any media works.')} {sc('Send /cancel to stop.')}"))
    elif data == 'amsg':
        STATE[uid] = {'k': 'dm_t'}
        remember(chat, send_message(chat, f"{E('mail')} {sc('Send the @username or numeric ID of the person to message.')}\n"
                                          f"{sc('Send /cancel to stop.')}"))
    elif data == 'abc_go':
        st = STATE.pop(uid, None)
        if not st or st.get('k') != 'bcok':
            return True
        sweep(chat)
        smid = send_message(chat, f"{E('spin')} {sc('Broadcasting...')}")
        threading.Thread(target=_broadcast_job, args=(chat, st['src'], smid), daemon=True).start()
    elif data == 'abc_no':
        st = STATE.pop(uid, None); sweep(chat)
        if st and st.get('src'):
            _del(*st['src'])
        notice(chat, f"{E('err')} {sc('Broadcast cancelled.')}", ttl=5)
    else:
        return False
    return True


def _handle_message(m):
    frm = m.get('from', {})
    uid = frm.get('id')
    chat = m.get('chat', {}).get('id')
    if not uid or m.get('chat', {}).get('type') != 'private':
        return True
    text = (m.get('text') or '').strip()
    mid = m['message_id']
    ref = None
    if text.startswith('/start'):
        pp = text.split()
        if len(pp) > 1 and pp[1].startswith('ref_') and pp[1][4:].isdigit():
            ref = int(pp[1][4:])
    register(frm, ref)
    if is_banned(uid) and not is_admin(uid):
        if text == '/start':
            tidy(chat, mid)
        notice(chat, f"{E('ban')} {sc('Your access has been disabled.')}", ttl=15)
        return True
    cmd = text.split()[0].split('@')[0].lower() if text.startswith('/') else ''
    if cmd in ('/start', '/help'):
        STATE.pop(uid, None); tidy(chat, mid); sweep(chat)
        if len(text.split()) > 1:
            send_welcome(chat)
            return True
        return False
    if cmd == '/cancel':
        st = STATE.pop(uid, None); tidy(chat, mid); sweep(chat)
        if st and st.get('src'):
            _del(*st['src'])
        if st:
            notice(chat, f"{E('err')} {sc('Cancelled.')}", ttl=5)
            if st['k'] == 'shot':
                send_welcome(chat)
        return True
    if cmd in ('/premium', '/buy', '/plan') and not (is_admin(uid) and len(text.split()) > 1):
        tidy(chat, mid); STATE.pop(uid, None); sweep(chat)
        old = _PANEL.pop(chat, None)
        if old:
            _del(chat, old)
        _PANEL[chat] = send_message(chat, plans_text(), reply_markup=plans_kb())
        return True
    if cmd and is_admin(uid):
        if _admin_command(uid, chat, m, text):
            return True
    st = STATE.get(uid)
    if st:
        _handle_state_message(uid, chat, m, st)
        return True
    if m.get('photo') or m.get('document') or m.get('sticker'):
        tidy(chat, mid)
        return True
    if text and not cmd:
        with _tl:
            _LAST[chat] = mid
    return False


def _handle_extra(u):
    if 'callback_query' in u:
        return _handle_callback(u['callback_query'])
    if 'message' in u:
        return _handle_message(u['message'])
    return False


def _poll(offset=None):
    try:
        r = requests.get(f"{API_URL}/getUpdates",
                         params={'timeout': 25, 'offset': offset,
                                 'allowed_updates': json.dumps(['message', 'callback_query'])},
                         timeout=35).json()
    except Exception as e:
        print(f"{spy28}[!] network: {e}{reset}")
        time.sleep(2)
        return []
    if not r.get('ok'):
        print(f"{spy28}[!] getUpdates failed: {r.get('description')}{reset}")
        if r.get('error_code') == 409:
            print(f"{spy28}[!] ANOTHER copy of this bot is running with the same token - stop the old one.{reset}")
        time.sleep(3)
        return []
    return r.get('result', [])


_orig_get_updates = _poll


def get_updates(offset=None):
    keep = []
    for u in _orig_get_updates(offset):
        try:
            consumed = _handle_extra(u)
        except Exception as e:
            print(f"{spy28}[!] ui error: {e}{reset}")
            consumed = True
            if 'callback_query' in u:
                answer_callback(u['callback_query'].get('id'), 'Something went wrong, please try again.', True)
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
#  HI2 CHECKER (strict) + HEALTH-CHECKED PROXY POOL
#  check_hi2_email() -> 'taken' | 'not_taken' | 'unknown'
#  'not_taken' is only returned when a DIFFERENT route confirms it.
# ═══════════════════════════════════════════════════════════════════════════
import concurrent.futures as cf
from collections import deque

try:
    import socks  # noqa: F401   PySocks, required for socks4 / socks5 routes
except Exception:
    os.system(f'"{sys.executable}" -m pip install PySocks')
    try:
        import socks  # noqa: F401
    except Exception:
        pass

HI2_URL = 'https://hi2.in/api/custom'
PROXY_FILE = os.getenv('PROXY_FILE', 'proxies.txt')
ALLOW_DIRECT = True
CONFIRM_FREE = os.getenv('CONFIRM_FREE', '1') == '1'
MAX_TRIES = 6
BULK_WORKERS = 4
PROXY_TIMEOUT = int(os.getenv('PROXY_TIMEOUT', '10'))
PX_RECHECK = int(os.getenv('PX_RECHECK', '1200'))
PX_MIN_ALIVE = 2
MIN_GAP = 0.35
HI2_DEBUG = 'hi2_debug.log'
AUTO_FREE_PROXIES = os.getenv('AUTO_FREE_PROXIES', '0') == '1'
FREE_PROXY_MAX = 25
FREE_PROXY_SOURCES = [
    'https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt',
    'https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt',
    'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=5000&country=all',
]

PROXIES = []

PROXY_SEED = """
104.161.23.122:5019
180.158.91.151:7890
89.111.181.247:1080
180.172.69.86:7890
180.178.56.106:1080
183.239.47.36:7890
82.114.228.67:1080
206.123.156.233:6922
206.123.156.233:22313
206.123.156.193:7091
175.178.45.227:1080
104.161.23.122:5011
104.161.23.122:5009
172.245.84.89:7890
103.231.12.249:1080
103.177.176.100:1080
174.138.165.122:26482
103.59.145.49:1080
100.24.35.128:1080
77.110.126.90:1080
77.110.119.136:1080
77.110.119.129:1080
67.201.39.14:4145
64.225.42.129:3011
64.225.42.129:3008
128.90.129.177:47004
64.225.42.129:3000
64.188.31.14:10808
62.60.151.74:1081
59.46.216.131:30001
194.67.74.6:10808
193.221.203.192:1080
74.119.147.209:4145
72.223.188.92:4145
206.123.156.236:6642
206.123.156.236:18431
188.225.47.171:1080
72.195.34.58:4145
72.49.49.11:31034
193.25.215.182:22222
47.251.127.154:1080
104.161.23.122:5021
139.180.196.38:10808
157.245.155.242:4100
157.245.155.242:50125
130.94.69.16:7890
129.153.194.16:1080
129.150.55.126:8080
128.90.49.167:1080
157.245.155.242:50129
124.16.107.55:7890
155.138.128.185:1080
154.219.125.240:58367
140.245.12.130:8080
144.24.84.140:7890
144.31.201.58:10808
147.93.147.221:1080
152.32.230.12:7890
152.53.53.166:1080
154.217.249.167:1080
131.153.163.26:55143
157.245.155.242:50132
122.234.89.144:7890
120.238.66.126:7890
167.99.22.93:1088
109.120.185.119:1080
107.174.183.177:1080
107.173.199.99:1080
107.172.20.143:1080
107.152.32.98:7014
171.229.203.120:20002
171.229.224.28:1080
109.248.200.2:1080
111.201.213.22:1080
120.24.186.212:1080
119.134.224.151:7890
119.134.178.251:7890
162.240.96.211:1080
164.92.199.49:1081
115.190.165.227:7890
165.154.227.13:1080
132.243.28.55:1080
104.161.23.122:5072
43.134.182.81:1080
47.238.227.76:1011
38.76.190.38:1080
206.123.156.248:38762
206.123.156.188:6524
8.217.230.229:1011
195.19.50.85:1080
195.19.51.50:1080
8.210.106.207:1011
13.212.140.213:1080
205.185.113.92:1080
47.82.87.234:1080
42.115.123.3:1111
45.8.93.178:1080
212.58.132.5:1080
47.83.157.119:1011
43.161.217.219:1080
43.161.239.147:1080
43.134.58.45:1080
43.162.114.110:1080
206.123.156.248:31999
43.166.218.53:1080
206.123.156.191:35629
13.213.11.30:5555
156.238.225.58:7890
206.123.156.182:4478
158.178.198.31:1080
92.42.102.236:1080
93.90.231.101:1080
178.17.57.222:1080
178.46.159.165:1080
178.47.142.219:1080
178.47.142.252:1080
178.208.88.28:1080
179.43.159.98:1080
89.19.216.3:1080
46.62.214.3:1080
31.130.152.120:443
46.8.31.130:1080
94.131.80.182:1080
45.144.49.156:1080
37.220.83.249:1080
167.71.42.89:1080
109.191.114.251:1080
109.191.19.188:1080
103.76.53.10:7890
171.25.158.95:1080
109.62.151.30:1080
103.147.152.12:1080
173.212.239.43:1080
164.132.168.87:50161
95.217.103.18:4567
95.140.148.113:1080
176.114.86.151:1080
94.230.127.180:1080
159.100.18.225:443
176.98.185.178:1080
161.97.118.197:1080
176.98.185.167:1080
107.189.20.61:1080
37.128.240.189:1080
212.48.150.38:1080
171.22.120.200:1080
185.47.55.110:1080
80.90.183.221:1080
194.67.100.80:1080
144.31.119.190:10808
194.28.162.12:1080
144.31.189.114:1080
213.165.38.234:1080
5.255.99.75:1080
195.19.51.79:1080
144.31.228.15:8080
147.45.216.35:8443
5.141.29.96:1080
194.67.116.149:10808
144.31.117.3:10808
144.31.107.195:10808
132.243.235.134:1080
195.19.49.38:1080
195.19.48.243:1080
51.250.41.136:1080
194.67.120.221:1080
62.113.119.32:1080
62.171.162.59:1080
213.226.125.174:1080
195.19.49.119:1080
144.31.30.124:1080
188.132.173.190:8888
150.241.106.113:1080
152.53.144.223:1080
212.227.149.126:1080
77.239.109.85:1080
212.227.41.58:1080
185.192.109.235:1080
84.47.150.125:1080
77.50.235.130:1080
130.185.120.214:1080
84.54.217.219:1080
195.133.8.226:1080
206.123.156.191:37352
46.249.102.207:1080
77.239.106.24:1080
212.224.88.212:443
80.67.218.53:1080
195.19.48.226:1080
206.123.156.178:36303
131.153.163.166:33303
174.138.165.186:53165
174.138.165.202:8251
206.123.156.215:10066
206.123.156.248:12081
152.69.202.73:1080
206.123.156.192:4091
185.121.13.73:1080
212.33.248.45:1080
206.123.156.213:14419
206.123.156.221:42941
206.123.156.211:40747
47.243.201.253:1011
206.123.156.211:42656
144.124.232.204:443
206.123.156.238:5919
206.123.156.192:4322
206.123.156.227:9049
206.123.156.226:25889
119.148.62.42:22122
206.123.156.214:9071
206.123.156.215:13736
206.123.156.188:40447
206.123.156.182:4931
169.155.50.87:1080
206.123.156.193:6954
206.123.156.236:34612
206.123.156.192:4227
206.123.156.248:6042
193.233.86.198:1080
206.123.156.238:5828
206.123.156.243:4097
174.138.163.52:8236
206.123.156.235:21593
47.243.232.67:1011
185.234.64.62:1081
206.123.156.233:4830
185.225.40.122:1080
206.123.156.248:5501
131.153.163.26:23160
77.239.112.110:1080
206.123.156.182:7231
131.153.163.26:9905
131.153.1.46:37234
206.123.156.236:5673
8.218.42.11:1011
206.123.156.198:12392
131.153.163.26:55935
206.123.156.182:16144
131.153.163.166:55812
206.123.156.182:12923
64.176.36.91:1080
131.153.163.166:27671
195.19.49.128:1080
206.123.156.236:39478
206.123.156.211:44163
188.242.163.28:21
206.123.156.211:47802
131.153.163.163:50274
131.153.163.28:34575
206.123.156.182:11938
93.183.68.41:1080
206.123.156.192:9976
206.123.156.231:40656
206.123.156.193:6275
206.123.156.226:36706
206.123.156.226:38573
64.225.42.129:3006
174.138.165.212:9230
93.177.116.84:1080
46.8.31.104:1080
206.123.156.178:8368
206.123.156.191:36304
206.123.156.187:7346
206.123.156.178:9438
206.123.156.195:28338
206.123.156.220:17619
206.123.156.191:4169
38.23.34.11:40003
157.245.143.65:7890
194.87.76.53:1080
206.123.156.189:5062
47.243.133.171:1011
206.123.156.220:14109
120.24.22.233:1080
206.123.156.220:4470
206.123.156.188:5492
175.107.244.164:1080
206.123.156.231:5411
89.44.86.33:1080
98.170.57.231:4145
174.138.165.179:55322
206.123.156.248:27218
174.138.163.52:9273
45.8.98.142:30010
47.238.255.197:1011
8.219.70.174:443
111.67.103.162:1080
206.123.156.207:10700
116.204.75.78:1111
174.138.165.219:21621
113.132.178.66:1080
206.123.156.248:12966
206.123.156.193:16799
174.138.163.52:8671
206.123.156.192:4930
206.123.156.178:4354
206.123.156.194:6865
206.123.156.192:6340
206.123.156.178:4149
206.123.156.178:46118
206.123.156.193:15099
206.123.156.178:35109
174.138.163.52:9284
206.123.156.207:6977
206.123.156.192:16061
206.123.156.191:31193
131.153.163.26:22956
206.123.156.248:5243
38.64.61.15:1080
206.123.156.248:5858
47.238.79.105:1080
98.178.72.30:4145
206.123.156.248:23861
206.123.156.248:26213
206.123.156.178:35094
47.77.216.82:1080
131.153.163.28:27915
206.123.156.231:5350
131.153.163.28:21416
206.123.156.248:27426
151.252.80.124:1080
89.22.228.61:1080
62.60.149.161:1080
131.153.163.26:33686
206.123.156.211:47437
206.123.156.236:42690
206.123.156.211:43511
65.20.105.241:10001
131.153.163.166:57099
206.123.156.211:42532
74.119.144.60:4145
206.123.156.203:8791
116.105.76.114:1080
8.217.85.179:1011
212.220.113.31:1080
206.123.156.182:9142
206.123.156.178:4061
206.123.156.211:27217
206.123.156.195:29370
206.123.156.192:5202
131.153.163.164:35813
185.8.21.140:1080
206.123.156.192:4876
206.123.156.178:48983
206.123.156.198:7122
206.123.156.178:31065
206.123.156.224:5170
206.123.156.254:4106
67.210.146.50:11080
206.123.156.195:7711
131.153.163.166:20244
206.123.156.211:46732
35.237.28.196:2222
94.181.44.97:7777
5.149.203.190:1080
174.138.165.206:30073
206.123.156.189:4924
43.153.44.133:9050
176.119.147.198:1080
206.123.156.178:10611
131.153.163.166:22156
91.218.140.166:1080
206.123.156.195:24240
206.123.156.231:26380
206.123.156.182:4038
131.153.163.26:24801
206.123.156.178:4168
206.123.156.193:8835
206.123.156.178:8873
47.243.117.172:1011
206.123.156.192:35721
206.123.156.178:40777
206.123.156.226:43915
80.74.30.239:1080
206.123.156.192:11074
72.195.34.60:27391
94.241.173.165:1080
131.153.163.26:33372
188.191.164.55:4890
206.123.156.178:4653
206.123.156.178:8466
206.123.156.178:11643
206.123.156.189:8272
206.123.156.178:32267
42.248.121.138:1024
37.27.43.13:30544
206.123.156.178:46547
206.123.156.178:4459
46.146.210.123:1080
192.210.179.34:1080
68.71.242.118:4145
194.58.37.234:65200
206.123.156.248:5463
206.123.156.191:7494
47.238.173.39:1011
206.123.156.192:4149
206.123.156.178:49041
212.113.106.198:987
206.123.156.225:8232
103.66.46.150:69
102.68.83.9:1080
157.245.155.242:50131
131.153.163.166:20211
206.123.156.195:30105
116.104.200.73:1080
174.138.165.130:24028
147.45.221.189:1080
103.248.47.230:1080
131.153.163.26:22741
157.245.155.242:50122
131.153.163.26:26219
206.123.156.209:6727
206.123.156.220:38066
206.123.156.191:4820
174.138.165.92:53673
131.153.163.28:24483
206.123.156.254:4831
206.123.156.189:6173
131.153.163.164:54797
206.123.156.254:4528
103.134.220.49:1080
206.123.156.192:4966
206.123.156.248:5603
206.123.156.209:16199
72.195.101.99:4145
201.165.172.14:1080
176.53.206.230:1080
206.123.156.182:8816
206.123.156.224:8138
206.123.156.194:40400
178.63.155.151:8888
206.123.156.182:5880
115.139.106.254:1080
89.169.177.15:1080
50.114.102.187:1080
97.74.237.222:45219
206.123.156.192:20788
114.130.175.146:1088
206.123.156.211:48511
65.109.185.200:1080
206.123.156.178:5330
206.123.156.192:4996
107.155.55.190:1080
82.202.129.68:1080
206.123.156.220:26484
206.123.156.204:38224
94.131.123.241:1080
178.63.155.151:8978
206.123.156.211:47593
43.165.6.179:1080
206.123.156.182:16083
221.225.50.40:8989
206.123.156.211:14210
206.123.156.182:7267
206.123.156.248:47872
206.123.156.178:4822
206.123.156.191:36900
206.123.156.211:48473
206.123.156.182:13521
206.123.156.182:14477
124.16.111.147:7890
206.123.156.182:16164
206.123.156.182:5854
150.241.97.172:1080
206.123.156.211:48324
206.123.156.211:48201
147.45.221.150:8443
206.123.156.178:9379
206.123.156.178:9365
206.123.156.191:20409
131.153.163.166:30463
206.123.156.178:31010
131.153.163.166:34244
206.123.156.182:4963
206.123.156.213:8375
206.123.156.178:5769
163.192.24.33:1080
62.76.233.113:1080
194.87.54.48:8080
206.123.156.228:5089
206.123.156.243:5504
93.189.144.150:1080
168.245.197.146:80
68.1.210.189:4145
206.123.156.195:21680
103.85.112.134:1080
206.123.156.233:38681
192.210.196.4:1080
206.123.156.236:5008
206.123.156.192:7665
206.123.156.221:42058
206.123.156.226:18399
50.85.1.212:1080
206.123.156.220:6938
206.123.156.197:10921
86.104.72.219:1082
206.123.156.197:7848
206.123.156.228:5003
72.207.109.5:4145
213.27.29.153:51000
206.123.156.193:14042
206.123.156.254:5090
91.205.131.251:1080
95.78.118.172:1080
95.64.134.98:4890
206.123.156.226:5010
206.123.156.226:5697
138.124.187.175:1080
8.218.116.220:1011
206.123.156.226:37040
176.117.105.231:10820
103.154.47.50:8080
206.123.156.220:22889
206.123.156.248:31382
194.87.238.214:7890
118.195.139.254:1080
206.123.156.220:14022
46.8.112.212:1080
47.83.151.50:1011
151.241.128.73:1080
206.123.156.220:26789
89.110.69.231:30459
206.123.156.220:24320
68.71.249.153:48606
206.123.156.204:22220
206.123.156.203:8625
206.123.156.207:8833
206.123.156.215:7205
206.123.156.207:5701
206.123.156.198:4221
206.123.156.220:12420
206.123.156.236:31989
206.123.156.193:5270
206.123.156.248:48220
206.123.156.220:4338
206.123.156.224:7041
206.123.156.233:5564
206.123.156.187:5498
206.123.156.178:34418
119.148.11.141:22122
206.123.156.178:34450
98.182.171.161:4145
47.238.234.194:1011
38.76.191.133:1080
116.202.6.132:1080
125.122.15.44:8080
47.238.210.231:1011
206.123.156.178:13880
107.152.32.98:7018
195.91.129.101:1337
103.144.127.117:1080
206.123.156.178:9599
206.123.156.178:9401
119.148.20.109:22122
206.123.156.178:9093
221.225.50.57:8989
80.92.204.47:1081
185.125.201.149:7443
93.184.4.254:1080
206.123.156.182:4582
72.195.114.169:4145
157.245.155.242:50130
95.80.103.215:1080
120.220.197.195:59999
206.123.156.233:4590
206.123.156.233:4593
206.123.156.233:4622
206.123.156.201:5503
206.123.156.233:4626
206.123.156.197:6847
206.123.156.201:4887
206.123.156.217:12181
206.123.156.178:28368
206.123.156.217:10305
206.123.156.178:10525
14.212.198.20:1111
206.123.156.195:6024
206.123.156.203:5743
47.238.124.20:1011
206.123.156.188:6295
206.123.156.233:4934
80.72.180.122:1080
176.111.255.46:1080
206.123.156.225:6581
206.123.156.209:4011
206.123.156.182:13436
206.123.156.188:7210
77.239.109.126:1080
206.123.156.182:9658
206.123.156.233:7039
85.113.12.130:1080
206.123.156.217:8253
206.123.156.213:6605
91.107.239.221:10390
206.123.156.217:6496
206.123.156.214:5711
206.123.156.214:6357
174.138.165.78:20258
89.19.215.51:7687
206.123.156.227:15311
162.211.180.216:10808
158.247.240.61:1080
146.235.231.249:1080
147.45.186.28:1080
150.107.249.54:1080
138.124.127.183:1080
103.236.134.210:1080
106.75.250.161:7890
109.120.135.20:1080
152.70.237.238:3128
206.123.156.204:4587
117.82.50.36:8989
94.241.173.73:1080
94.241.169.176:1080
206.123.156.224:5945
206.123.156.197:20329
206.123.156.217:10743
141.105.68.238:1080
87.255.28.101:1080
206.123.156.187:5699
47.238.211.125:1011
195.58.48.148:1080
206.123.156.191:38637
47.94.255.116:7890
47.83.194.147:1011
206.123.156.178:4972
206.123.156.178:5396
47.76.153.11:1011
43.251.86.65:1080
43.162.99.202:1080
206.123.156.248:48242
206.123.156.189:4653
47.83.141.79:1011
37.204.230.182:1080
37.195.116.73:1080
8.218.91.248:1011
47.243.59.250:1011
206.123.156.182:15651
80.244.174.177:1080
109.172.30.195:1080
185.209.29.226:1080
206.123.156.236:15214
174.138.165.206:53692
72.56.13.208:1080
206.123.156.248:4326
195.19.48.233:1080
182.184.119.180:1080
5.45.125.201:1080
213.230.121.41:1080
85.198.70.89:1080
89.124.79.162:1080
123.0.25.156:9090
5.255.103.55:1080
14.167.165.6:1080
86.104.72.220:1081
123.56.28.165:7890
79.134.4.192:1080
5.255.117.250:1080
5.255.113.177:1080
92.101.193.58:1080
43.161.249.251:1080
66.42.224.229:41679
49.87.152.9:8989
98.170.57.249:4145
47.238.197.190:1011
66.103.200.156:1080
47.237.116.215:1080
68.71.249.158:4145
69.61.200.104:36181
94.233.120.194:1080
206.123.156.254:5327
5.42.123.61:1080
47.76.142.44:1011
106.52.215.138:7890
107.152.32.98:7015
95.80.103.216:1080
206.123.156.217:9969
131.153.163.164:24038
195.46.183.181:1080
165.101.114.175:1080
206.123.156.193:14787
131.153.163.164:31115
170.64.170.204:1080
206.123.156.178:4013
185.21.141.238:1080
131.153.163.166:56338
154.9.226.185:1080
206.123.156.191:37972
206.123.156.192:35869
149.62.186.244:1080
185.218.137.242:1080
195.19.49.58:1080
206.123.156.224:9885
188.225.58.218:1080
206.123.156.182:16464
195.190.121.154:1080
194.87.243.239:1080
206.123.156.193:5591
206.123.156.189:38582
174.138.165.188:60001
131.153.163.164:25580
157.245.155.242:50126
206.123.156.189:9189
206.123.156.201:4160
174.138.165.130:54236
151.241.154.160:1080
206.123.156.192:6820
206.123.156.192:4707
206.123.156.178:4814
174.138.165.210:8780
206.123.156.228:4111
147.45.231.249:8443
206.123.156.178:41532
131.153.163.164:23637
206.123.156.178:45963
206.123.156.254:7719
206.123.156.211:42542
206.123.156.192:27864
206.123.156.220:5004
206.123.156.248:12576
185.49.110.155:1080
188.120.227.46:1080
174.138.165.180:38409
62.113.116.89:1080
206.123.156.236:13982
206.123.156.191:37425
206.123.156.192:4472
174.138.165.250:8001
77.232.142.77:31336
206.123.156.233:6194
206.123.156.235:6402
171.5.26.211:1080
132.243.21.133:1080
206.123.156.188:8331
134.175.238.113:1080
206.123.156.254:5833
131.153.163.166:26776
120.24.62.245:1080
206.123.156.188:8181
131.153.163.164:30690
206.123.156.220:9633
206.123.156.220:9035
206.123.156.220:8444
43.106.21.170:1080
206.123.156.204:5812
5.79.163.26:1080
45.118.146.219:1080
206.123.156.248:47690
206.123.156.189:9091
129.158.233.231:2020
206.123.156.220:8370
5.101.118.68:1080
43.156.8.189:1080
98.175.31.222:4145
14.167.152.225:1080
206.123.156.187:5729
206.123.156.238:32978
195.80.51.98:1080
206.123.156.178:34308
206.123.156.248:22380
206.123.156.189:5386
206.123.156.189:6197
45.144.28.116:1080
206.123.156.182:6494
131.153.163.26:55664
174.138.165.186:34678
91.223.32.106:1080
206.123.156.227:15587
206.123.156.197:31275
206.123.156.198:7957
206.123.156.203:4649
206.123.156.226:10519
206.123.156.203:7015
101.32.115.140:1111
206.123.156.209:4573
206.123.156.211:18994
206.123.156.220:11884
131.153.163.28:50990
131.153.163.28:37224
131.153.163.26:58252
206.123.156.215:26568
206.123.156.178:5569
206.123.156.193:4464
131.153.163.28:32543
206.123.156.192:15616
206.123.156.236:11417
206.123.156.236:42266
206.123.156.220:9483
206.123.156.192:8290
206.123.156.236:33188
206.123.156.233:27072
188.68.186.18:1080
206.123.156.236:7125
206.123.156.243:4925
206.123.156.238:5100
206.123.156.182:16169
206.123.156.182:5331
68.71.241.33:4145
206.123.156.238:6554
206.123.156.182:16146
131.153.163.28:63735
206.123.156.188:5833
70.166.167.38:57728
131.153.163.164:35288
177.52.25.34:1080
206.123.156.191:24480
206.123.156.195:26673
206.123.156.235:6754
160.22.200.60:69
72.207.113.97:4145
185.234.66.82:1081
103.66.168.177:8080
206.123.156.192:36551
131.153.163.166:24033
131.153.163.26:35999
socks5
72.195.34.59:4145
85.105.194.113:4153
201.20.79.182:5678
72.214.108.67:4145
103.194.88.226:1080
80.65.80.230:5678
103.154.76.52:8080
83.56.15.57:5678
190.93.188.197:1080
160.250.54.9:9000
98.188.47.150:4145
193.233.86.198:1080
88.245.138.87:1080
77.85.168.253:4145
116.96.166.82:1080
125.26.210.50:4145
144.124.253.249:1080
72.223.188.67:4145
110.93.205.50:5678
171.6.148.155:5678
27.75.156.55:1080
181.205.173.242:1080
93.183.68.41:1080
103.155.42.38:1080
64.225.42.129:3006
128.90.129.177:47004
217.150.43.253:1080
157.245.143.65:7890
78.38.67.210:3636
89.222.132.31:3629
64.124.145.1:1080
105.27.180.194:1080
171.6.26.142:4153
77.233.214.47:9050
182.253.144.75:4153
8.219.70.174:443
27.65.115.220:1080
88.87.79.18:3629
98.178.72.21:10919
115.74.152.243:1080
212.103.118.77:5678
92.42.8.5:4145
103.182.240.75:1080
91.147.235.203:4145
103.26.209.206:1080
202.5.50.151:1080
113.11.183.202:4145
65.20.105.241:10001
74.119.144.60:4145
98.178.72.30:4145
79.175.41.237:1080
62.60.149.161:1080
74.62.23.242:39593
117.18.20.42:12
185.8.21.140:1080
171.7.76.58:5678
102.164.251.242:4153
79.106.170.126:4145
5.188.30.213:1080
8.220.143.77:1080
115.74.155.131:1080
109.187.163.253:1080
85.116.120.106:3629
105.214.69.249:5678
91.218.140.166:1080
188.150.229.60:5678
98.191.0.47:4145
185.159.128.140:1080
102.68.83.9:1080
89.107.26.241:4145
72.195.34.60:27391
81.16.9.222:3629
116.100.217.221:1080
167.250.137.129:1080
150.107.247.137:1080
37.27.43.13:30544
125.27.146.128:4145
125.24.129.17:4145
186.33.57.86:1080
179.151.236.212:4145
68.71.240.210:4145
91.147.235.162:4153
67.201.33.10:25283
98.188.47.132:4145
50.114.102.187:1080
72.195.101.99:4145
101.51.97.185:4145
97.74.237.222:45219
64.64.152.248:39593
115.139.106.254:1080
94.131.123.241:1080
105.27.181.2:1080
171.4.89.52:5678
186.96.16.117:1080
181.205.113.218:1080
76.81.6.107:31008
185.234.66.87:1082
5.254.178.160:10801
124.248.185.25:1080
61.191.119.134:10800
27.65.241.138:1080
114.46.137.61:4145
50.172.193.250:1080
91.92.78.207:4145
72.207.109.5:4145
116.111.46.43:1080
43.165.6.179:1080
221.225.50.40:8989
68.71.252.38:4145
36.90.223.16:4153
98.190.239.3:4145
124.16.111.147:7890
103.85.112.134:1080
86.104.72.219:1082
150.241.97.172:1080
109.167.83.167:5678
197.230.117.57:1080
194.87.54.48:8080
50.85.1.212:1080
68.1.210.163:4145
212.75.222.6:4153
171.247.242.0:1080
109.232.106.150:52435
95.178.108.189:5678
194.87.104.85:1080
27.147.153.179:1080
98.175.31.195:4145
83.219.1.130:5678
27.75.145.162:1080
213.210.67.186:3629
171.248.223.141:1080
103.205.128.22:4145
171.5.8.49:5678
46.8.112.212:1080
103.154.47.50:8080
181.49.22.141:1080
68.71.249.153:48606
64.49.67.164:5678
27.65.31.40:1080
102.69.144.66:1080
62.201.212.198:4673
177.136.124.46:56113
46.8.48.143:1080
185.234.64.66:1082
176.118.232.12:5678
89.250.148.154:4145
46.188.2.42:5678
83.220.46.106:4145
125.122.15.44:8080
113.160.227.201:1080
182.253.143.97:1080
221.225.50.57:8989
105.214.80.139:5678
105.214.80.111:5678
91.192.25.158:4145
171.5.6.220:4145
91.247.250.215:4145
103.86.116.193:1080
171.253.62.7:1080
98.170.57.241:4145
149.62.230.50:1080
176.100.117.108:1080
116.96.165.58:1080
5.23.104.251:1080
75.81.166.118:39593
83.168.101.27:5678
27.68.168.167:1080
1.20.254.32:4153
80.92.204.47:1081
49.229.36.171:4153
85.10.201.144:42872
72.205.0.93:4145
14.241.242.177:1080
68.71.243.14:4145
46.8.60.2:1080
116.104.1.241:1080
95.188.83.253:1080
37.193.125.68:1090
58.218.169.186:10800
43.162.99.202:1080
50.238.47.86:32100
72.207.33.64:4145
103.99.27.186:1080
103.87.170.110:1080
147.45.186.28:1080
50.174.248.190:1080
157.20.189.110:5678
149.86.146.207:1080
158.247.253.121:1080
47.94.255.116:7890
105.214.74.202:5678
51.250.6.232:1080
152.70.237.238:3128
116.96.10.145:1080
116.96.12.46:1080
105.214.72.86:5678
61.7.147.227:4145
105.214.34.113:5678
116.98.115.210:1080
58.247.113.130:5678
116.111.44.202:1080
72.56.13.208:1080
117.82.50.36:8989
119.6.178.80:1080
103.164.106.117:4145
103.155.130.90:1080
72.195.34.35:27360
72.195.34.41:4145
106.75.250.161:7890
89.134.125.5:4153
94.241.169.176:1080
185.233.184.165:1080
94.181.33.149:40840
27.75.157.3:1080
27.75.153.199:1080
188.113.174.12:3629
27.73.18.59:1080
193.160.209.58:1080
27.65.241.53:1080
27.65.240.154:1080
27.65.240.131:1080
27.65.114.204:1080
91.107.239.221:10390
14.241.159.68:1080
89.19.215.51:7687
213.87.101.134:1080
185.190.154.121:4145
98.182.147.97:4145
79.101.45.94:56921
171.247.96.228:1080
171.253.61.207:1080
171.7.120.212:5678
77.238.79.111:5678
182.253.147.181:1080
171.247.178.142:1080
98.103.88.158:46104
95.182.107.210:1080
42.48.46.137:1080
49.0.87.62:1080
14.241.134.156:1080
115.74.154.132:1080
114.130.89.94:1080
114.41.103.89:5678
5.45.125.201:1080
66.42.224.229:41679
27.65.113.251:1080
116.96.167.217:1080
50.229.132.115:1080
185.178.185.100:1080
113.53.61.246:4153
123.56.28.165:7890
46.8.104.176:1080
118.172.49.168:4153
27.75.148.210:1080
149.62.186.244:1080
116.104.43.117:1080
125.25.224.231:4145
171.248.217.9:1080
67.201.58.190:4145
105.214.73.173:5678
98.170.57.249:4145
94.198.211.217:5678
69.61.200.104:36181
223.206.198.136:4153
98.191.0.37:4145
103.177.67.67:1080
103.144.183.194:1080
105.214.99.21:5678
72.205.0.67:4145
101.108.72.183:5678
103.167.156.88:1080
103.154.2.41:1080
86.104.72.220:1081
68.71.249.158:4145
47.237.116.215:1080
85.198.70.89:1080
106.52.215.138:7890
171.248.221.242:1080
171.248.221.99:1080
95.164.7.128:1080
58.235.170.51:5678
78.128.124.108:5678
96.36.50.99:39593
64.201.87.248:8899
89.151.134.157:3629
171.5.26.211:1080
160.250.226.94:1081
58.18.39.58:10800
103.80.168.9:1080
85.114.45.210:4153
185.155.98.48:9000
50.250.205.21:32100
2.27.54.161:1080
77.65.50.118:34159
92.86.92.126:42740
120.24.62.245:1080
98.175.31.222:4145
77.232.142.77:31336
62.113.116.89:1080
114.241.247.1:1080
188.120.227.46:1080
83.218.186.22:5678
91.211.100.35:44744
154.79.251.168:1080
171.4.185.241:4153
45.144.28.116:1080
188.143.169.22:33333
27.147.153.34:10888
205.177.85.130:39593
103.76.170.254:1080
50.192.195.69:39792
190.14.5.164:5678
68.71.241.33:4145
185.234.66.82:1081
69.167.30.223:1080
82.132.19.108:4153
72.195.34.58:4145
118.172.49.83:4153
92.247.31.130:1080
85.163.43.208:48293
185.98.208.98:28000
82.204.198.28:1080
37.193.71.189:1080
175.100.37.171:1080
93.183.175.6:5678
128.90.128.68:1080
80.90.183.221:1080
182.253.230.25:5678
64.188.31.14:10808
183.239.47.36:7890
115.190.165.227:7890
185.160.13.112:1080
31.7.86.35:1080
105.214.77.121:5678
105.214.63.252:5678
45.146.243.133:1080
45.144.49.156:1080
176.214.78.230:5678
103.216.50.210:1080
178.44.42.29:5678
179.43.159.98:1080
43.162.114.110:1080
107.172.20.143:1080
180.178.56.106:1080
103.236.88.246:7890
42.115.123.3:1111
180.158.91.151:7890
182.253.92.135:5678
185.192.109.235:1080
185.230.190.195:1080
194.67.116.149:10808
84.47.150.125:1080
64.225.42.129:3008
64.225.42.129:3011
109.248.200.2:1080
67.201.39.14:4145
205.185.113.92:1080
90.69.171.177:4145
89.19.216.3:1080
213.173.75.222:5678
14.224.129.33:1080
109.120.185.119:1080
194.67.100.80:1080
194.67.74.6:10808
115.74.157.178:1080
105.214.79.99:5678
64.225.42.129:3000
105.214.87.194:1080
186.225.149.81:4145
187.95.52.99:4145
188.93.64.242:4153
64.225.42.129:3001
114.27.86.147:5678
107.173.18.53:7890
193.158.12.141:4153
91.225.77.138:1080
107.174.183.177:1080
176.98.185.178:1080
138.2.94.85:7890
124.120.110.47:5678
103.160.205.244:8080
49.87.198.164:8989
150.241.106.113:1080
152.53.53.166:1080
129.150.55.126:8080
124.16.107.55:7890
154.73.64.30:1080
89.111.181.247:1080
156.238.225.58:7890
128.90.49.167:1080
72.223.188.92:4145
103.81.194.20:8888
129.153.194.16:1080
51.250.41.136:1080
139.180.196.38:10808
130.94.69.16:7890
144.24.84.140:7890
144.31.107.195:10808
144.31.117.3:10808
144.31.119.190:10808
144.31.189.114:1080
144.31.201.58:10808
144.31.228.15:8080
140.245.12.130:8080
125.27.104.206:4153
147.45.216.35:8443
158.178.198.31:1080
74.119.147.209:4145
47.251.127.154:1080
103.167.156.92:1080
171.43.64.87:7890
171.229.203.120:20002
171.229.224.28:1080
77.110.119.129:1080
103.76.53.10:7890
171.247.247.245:1080
103.177.176.100:1080
72.49.49.11:31034
70.166.167.55:57745
77.239.109.85:1080
46.8.31.130:1080
101.51.97.189:4153
46.62.214.3:1080
122.234.89.144:7890
164.92.199.49:1081
164.132.168.87:50161
164.138.36.87:5678
120.238.66.126:7890
101.51.160.16:5678
119.134.224.151:7890
171.4.191.29:5678
46.249.102.207:1080
46.227.29.79:1080
119.134.178.251:7890
103.147.152.12:1080
173.212.239.43:1080
31.172.133.253:4153
194.67.120.221:1080
91.223.52.141:5678
68.71.247.130:4145
46.8.60.34:1080
46.161.4.153:4444
77.110.119.136:1080
sock4
221.153.92.39:80
219.249.37.107:80
200.24.153.79:8080
196.206.43.4:1221
196.65.237.126:1221
196.65.236.194:1221
192.232.48.20:8080
186.96.160.220:999
174.138.171.165:63854
174.138.171.165:58209
174.138.171.165:39291
174.138.171.165:36970
174.138.171.164:54504
174.138.171.163:28991
174.138.170.62:8217
174.138.170.60:34740
174.138.165.252:59357
174.138.165.218:59773
174.138.165.210:29425
174.138.165.210:23059
174.138.165.203:20632
174.138.165.202:54285
174.138.165.202:24286
174.138.165.202:22835
174.138.165.189:62147
128.90.129.177:47004
174.138.165.181:23107
174.138.165.180:51173
174.138.165.180:39004
174.138.165.180:37644
174.138.165.180:34933
174.138.165.180:30182
174.138.165.180:28630
174.138.165.180:26027
174.138.165.180:23027
174.138.165.180:9184
174.138.165.180:8192
174.138.165.178:55816
174.138.165.178:20856
174.138.165.133:38124
174.138.165.133:36336
174.138.165.133:30361
174.138.165.133:27818
174.138.165.133:25217
174.138.165.133:24957
174.138.165.133:9791
174.138.165.133:9189
174.138.165.131:24304
174.138.165.126:23627
174.138.165.125:30080
174.138.165.125:25772
174.138.165.122:8001
174.138.165.92:54691
174.138.165.91:21121
174.138.165.75:35959
174.138.165.75:24194
174.138.165.74:23701
174.138.165.74:20133
174.138.163.52:9820
174.138.163.52:9803
174.138.163.52:9493
174.138.163.52:9481
174.138.163.52:9453
174.138.163.52:9452
174.138.163.52:9402
174.138.163.52:9296
174.138.163.52:9284
174.138.163.52:9277
174.138.163.52:9184
174.138.163.52:9108
174.138.163.52:8940
174.138.163.52:8915
174.138.163.52:8903
174.138.163.52:8882
174.138.163.52:8793
174.138.163.52:8785
174.138.163.52:8780
174.138.163.52:8763
174.138.163.52:8683
174.138.163.52:8671
174.138.163.52:8159
171.4.85.82:8080
160.22.35.91:8080
158.160.215.167:8123
157.15.210.117:8080
149.104.105.253:8080
147.91.22.150:80
144.21.43.49:1080
142.93.202.130:3128
131.153.163.166:57099
131.153.163.166:50466
131.153.163.166:29238
131.153.163.166:27922
131.153.163.166:23642
131.153.163.164:54584
131.153.163.164:21600
131.153.163.28:56342
131.153.163.28:55305
131.153.163.28:54551
131.153.163.28:33390
131.153.163.28:32621
131.153.163.28:32437
131.153.163.28:30088
131.153.163.28:29563
131.153.163.28:27915
131.153.163.28:26557
131.153.163.28:25865
131.153.163.28:21537
131.153.163.28:21416
131.153.163.28:21415
131.153.163.28:9900
131.153.163.28:8621
131.153.163.28:8158
131.153.163.26:55621
131.153.163.26:35795
131.153.163.26:33686
131.153.163.26:33675
131.153.163.26:32559
131.153.163.26:31792
131.153.163.26:30559
131.153.163.26:29237
131.153.163.26:22956
131.153.163.26:20795
131.153.163.26:20702
131.153.163.26:8897
131.153.163.26:8607
121.101.130.181:8080
116.171.106.78:3443
110.76.147.25:8090
103.169.130.154:8080
103.154.49.160:8080
103.151.20.131:80
103.94.52.70:3128
103.87.149.14:80
88.193.151.157:80
85.214.107.177:80
62.182.204.81:88
47.113.147.71:80
39.129.25.66:8060
38.127.179.159:37234
38.7.23.118:999
15.229.247.3:1080
15.229.207.119:1080
212.252.71.20:8080
179.48.25.1:8095
176.118.196.3:8080
174.138.174.174:30705
174.138.171.165:58252
174.138.170.60:20251
174.138.165.218:56270
174.138.165.213:53323
174.138.165.213:8230
174.138.165.211:30083
174.138.165.210:30367
174.138.165.210:8142
174.138.165.204:20078
174.138.165.186:21106
174.138.165.180:55899
174.138.165.131:23380
174.138.165.122:23542
174.138.165.77:37082
162.240.19.30:80
154.27.196.131:999
131.153.163.166:56123
131.153.163.164:35813
113.192.48.75:8080
110.74.195.34:25
103.174.214.206:8090
103.174.161.6:8082
41.216.186.158:8080
38.224.150.82:999
5.181.178.89:555
193.187.193.31:8080
192.232.48.1:8181
185.200.38.221:8085
174.138.171.165:24976
174.138.171.154:20292
174.138.165.254:35726
174.138.165.250:23403
174.138.165.206:30073
174.138.165.204:23492
174.138.165.178:20750
174.138.165.126:8019
174.138.165.78:23422
174.138.165.75:36392
174.138.163.52:8220
174.138.162.250:9050
160.22.199.4:8082
157.10.97.133:8080
149.28.200.40:3129
136.239.193.140:8080
131.222.250.39:8080
131.153.163.166:57484
131.153.163.166:57251
131.153.163.166:55876
131.153.163.166:54604
131.153.163.166:54329
131.153.163.166:36474
131.153.163.166:31325
131.153.163.166:30068
131.153.163.166:23181
131.153.163.166:22885
131.153.163.166:22156
131.153.163.166:20648
131.153.163.166:20244
124.122.241.246:8080
119.94.181.119:8080
113.177.120.88:8080
103.180.119.166:8090
103.176.96.81:8080
103.173.162.255:8080
103.154.230.123:8090
103.109.3.110:8080
102.214.252.102:8080
60.246.182.143:80
58.136.96.218:8080
190.94.212.44:999
186.33.45.195:8080
185.191.106.41:8081
176.88.65.190:8080
174.138.171.162:38842
174.138.170.62:8099
174.138.170.60:20146
174.138.165.218:33439
174.138.165.214:38033
174.138.165.210:32657
174.138.165.204:35601
174.138.165.203:23120
174.138.165.202:22504
174.138.165.179:58118
174.138.165.179:31657
174.138.165.179:26914
174.138.165.179:25502
174.138.165.179:21426
174.138.165.179:20152
174.138.165.91:22170
174.138.165.90:52472
174.138.165.76:38130
174.138.165.75:21132
174.138.163.52:9359
174.138.163.52:8228
174.138.163.52:8117
131.153.163.166:54687
131.153.163.166:52878
131.153.163.166:38192
131.153.163.166:33383
131.153.163.166:31686
131.153.163.166:30487
131.153.163.166:25362
131.153.163.166:23958
131.153.163.166:22726
131.153.163.164:56150
131.153.163.164:56002
131.153.163.164:30060
131.153.163.164:8254
131.153.163.162:53055
131.153.163.162:8001
131.153.163.28:52937
131.153.163.26:55087
131.153.163.26:53683
131.153.163.26:50469
131.153.163.26:37603
131.153.163.26:37456
131.153.163.26:36774
131.153.163.26:36342
131.153.163.26:35829
131.153.163.26:35779
131.153.163.26:34860
131.153.163.26:33993
131.153.163.26:33900
131.153.163.26:33617
131.153.163.26:33572
131.153.163.26:31619
131.153.163.26:31422
131.153.163.26:30929
131.153.163.26:30662
131.153.163.26:30176
131.153.163.26:29322
131.153.163.26:26875
131.153.163.26:26651
131.153.163.26:23477
131.153.163.26:22984
131.153.163.26:20807
131.153.163.26:20346
131.153.163.26:20058
131.153.163.26:8936
131.153.163.26:8782
131.153.163.26:8716
129.154.225.163:8100
123.20.13.201:10009
120.28.214.110:8080
113.89.54.184:8888
103.199.117.110:8080
103.156.74.163:8080
103.50.25.40:8080
89.43.132.250:8080
89.43.132.169:8080
45.167.126.4:999
38.156.13.38:999
197.255.125.12:80
196.206.47.240:1221
196.206.41.139:1221
196.1.97.198:80
174.138.171.165:36223
174.138.165.211:63610
174.138.165.202:20469
174.138.165.181:26090
174.138.165.179:63796
174.138.165.179:57123
174.138.165.179:50463
174.138.165.179:36768
174.138.165.179:29246
174.138.165.179:22862
174.138.165.179:22371
174.138.165.131:23884
174.138.165.78:20104
174.138.165.75:38651
174.138.165.75:30415
174.138.165.74:54160
174.138.165.74:39051
174.138.163.52:8072
131.153.163.166:31383
131.153.163.163:32026
131.153.163.26:36876
131.153.163.26:33372
131.153.163.26:33106
131.153.163.26:32079
131.153.163.26:31745
131.153.163.26:31052
131.153.163.26:30831
131.153.163.26:26219
131.153.163.26:22741
103.142.255.32:8080
102.0.5.92:8080
101.255.158.173:1111
72.56.126.80:443
65.108.203.37:28080
193.43.149.54:8080
176.88.166.176:8080
176.88.166.171:8080
174.138.174.174:56070
174.138.165.254:36646
174.138.165.219:35751
174.138.165.211:30408
174.138.165.210:24551
174.138.165.178:36670
174.138.165.178:36207
174.138.165.178:32259
174.138.165.178:29242
174.138.165.131:54186
174.138.165.131:38532
174.138.165.130:30448
174.138.165.92:53673
174.138.165.92:27450
174.138.165.91:23355
174.138.165.90:21740
174.138.165.78:53645
174.138.165.78:31003
174.138.165.75:56393
174.138.165.75:56297
174.138.165.75:23807
174.138.165.75:22317
174.138.165.74:55847
174.138.165.74:21223
174.138.163.52:9401
174.138.163.52:9053
168.222.254.136:8888
163.61.112.243:8080
160.19.41.61:80
131.153.163.166:35896
131.153.163.28:24483
112.208.164.52:8082
103.231.236.198:8182
103.172.23.206:1080
103.158.28.132:8090
103.157.117.238:8080
103.83.0.235:8080
103.53.44.91:8080
93.177.126.79:8088
89.43.132.177:8080
38.191.218.54:999
36.66.195.148:8080
212.175.88.214:8080
202.58.66.44:8080
202.51.199.34:8080
194.186.248.97:80
186.148.160.8:999
182.253.40.39:8080
176.117.104.167:8080
176.12.72.62:3128
174.138.174.174:54312
174.138.171.165:53587
174.138.171.165:39011
174.138.171.165:38243
174.138.171.165:36932
174.138.171.156:53531
174.138.165.250:8106
174.138.165.214:27110
174.138.165.203:62328
174.138.165.188:27150
174.138.165.187:8013
174.138.165.178:27303
174.138.165.131:52784
174.138.165.126:63647
174.138.165.91:21977
174.138.165.78:8013
174.138.165.77:30993
165.101.43.67:8080
146.196.40.146:8080
141.148.170.136:3128
131.222.251.114:8080
121.101.131.139:8586
116.171.106.15:3443
113.192.1.154:8181
111.229.159.212:7890
103.248.9.85:8080
103.120.44.250:8080
103.103.42.89:8080
88.119.139.237:53281
81.17.146.38:8080
65.108.203.36:28080
38.211.76.203:999
38.49.150.131:999
36.64.241.218:8080
5.181.178.24:8080
202.47.188.187:8080
194.124.36.132:8080
180.191.1.195:8081
179.60.191.19:8080
174.138.174.174:55622
174.138.174.174:53953
174.138.171.165:54431
174.138.171.165:36011
174.138.171.165:20753
174.138.171.157:8016
174.138.170.60:30048
174.138.165.250:20668
174.138.165.218:20716
174.138.165.213:58038
174.138.165.213:36099
174.138.165.211:38434
174.138.165.211:22830
174.138.165.210:54051
174.138.165.210:20223
174.138.165.206:8250
174.138.165.204:37359
174.138.165.204:34884
174.138.165.203:30149
174.138.165.189:36258
174.138.165.189:30162
174.138.165.189:28740
174.138.165.187:31858
174.138.165.187:23214
174.138.165.187:8003
174.138.165.186:22851
174.138.165.178:62783
174.138.165.178:57490
174.138.165.178:57169
174.138.165.178:57026
174.138.165.178:57009
174.138.165.178:53461
174.138.165.178:50185
174.138.165.178:39203
174.138.165.178:38552
174.138.165.178:38029
174.138.165.178:37757
174.138.165.178:37366
174.138.165.178:37236
174.138.165.178:37173
174.138.165.178:37137
174.138.165.178:37131
174.138.165.178:37109
174.138.165.178:36867
174.138.165.178:36789
174.138.165.178:35664
174.138.165.178:30795
174.138.165.178:30333
174.138.165.178:30293
174.138.165.178:30043
174.138.165.178:29930
174.138.165.178:29770
174.138.165.178:28596
174.138.165.178:28151
174.138.165.178:27704
174.138.165.178:26508
174.138.165.178:25285
174.138.165.178:24625
174.138.165.178:23879
174.138.165.178:22897
174.138.165.178:22861
174.138.165.178:22586
174.138.165.178:20172
174.138.165.178:8840
174.138.165.133:21567
174.138.165.131:21192
174.138.165.130:34742
174.138.165.130:20519
174.138.165.94:38037
174.138.165.92:21692
174.138.165.90:54344
174.138.165.90:22567
174.138.165.77:20424
174.138.165.74:30702
174.138.165.74:21744
174.138.163.52:9366
174.138.163.52:8773
174.138.163.52:8224
147.45.221.150:8443
131.153.163.166:54343
131.153.163.166:54236
131.153.163.166:34244
131.153.163.166:31771
131.153.163.166:31004
131.153.163.166:29617
131.153.163.166:28726
131.153.163.166:28211
131.153.163.166:24013
131.153.163.166:23482
131.153.163.166:22164
131.153.163.166:21356
131.153.163.166:20233
131.153.163.166:20140
131.153.163.166:8133
131.153.163.164:37591
131.153.163.164:21562
131.153.163.164:8229
131.153.163.163:28595
131.153.163.26:8254
124.107.39.186:8082
124.16.111.147:7890
119.93.119.191:8081
103.157.79.74:8080
103.81.255.141:8080
102.214.112.157:8080
89.43.132.199:8080
86.104.72.219:1082
82.69.119.68:49200
57.128.188.167:9002
57.128.188.167:8204
57.128.171.43:80
212.95.167.193:95
212.67.31.235:8080
196.65.234.32:1221
195.62.50.40:8080
194.87.43.46:8080
190.97.242.233:999
190.60.60.37:8080
188.132.150.48:8080
186.192.97.162:8080
182.160.108.210:12331
182.155.254.159:80
176.88.168.107:8080
174.138.171.165:20260
174.138.171.163:8013
174.138.171.154:36134
174.138.165.254:55892
174.138.165.254:38208
174.138.165.252:8786
174.138.165.250:8142
174.138.165.219:22470
174.138.165.214:33721
174.138.165.210:38297
174.138.165.206:20286
174.138.165.206:9483
174.138.165.186:31266
174.138.165.181:8254
174.138.165.133:38229
174.138.165.78:21502
174.138.165.74:8230
174.138.163.52:9357
174.138.163.52:8669
171.4.4.59:8080
163.227.248.17:8181
163.47.158.60:8080
160.248.7.177:80
160.191.63.29:8080
157.15.82.92:8080
131.222.251.92:8080
131.222.249.149:8080
131.153.163.28:50962
116.105.19.108:8080
114.249.119.63:7890
107.175.207.230:7890
103.184.54.165:8080
103.169.38.222:8080
103.165.157.109:3125
103.162.106.57:8080
103.154.47.50:8080
103.122.66.225:7777
103.83.80.70:8080
103.46.186.242:8080
103.16.226.172:8080
91.228.217.195:8989
64.176.6.165:13920
58.84.16.214:1231
57.128.188.167:9028
49.146.242.97:8080
41.128.72.71:1981
35.209.198.222:80
5.175.151.66:8080
223.205.200.42:8080
182.160.120.107:12331
174.138.171.158:62192
174.138.171.158:52785
174.138.171.158:9368
174.138.165.250:20129
174.138.165.218:9255
174.138.165.218:8950
174.138.165.213:37884
174.138.165.181:30089
174.138.165.178:8109
174.138.165.122:9358
103.138.145.130:8090
83.219.145.106:3128
52.140.40.92:80
46.249.100.124:80
38.199.30.130:999
223.205.93.21:8080
210.177.178.148:80
206.206.126.177:2412
196.206.88.84:1221
196.206.37.214:1221
196.65.238.11:1221
182.160.106.146:12331
174.138.165.253:62740
174.138.165.253:20360
174.138.165.250:55202
174.138.165.219:22476
174.138.165.219:8250
174.138.165.214:8677
174.138.165.210:26586
174.138.165.210:26280
174.138.165.210:23523
174.138.165.206:32191
174.138.165.206:21269
174.138.165.204:54475
174.138.165.189:62783
174.138.165.189:28770
174.138.165.178:20113
174.138.165.178:8019
174.138.165.133:56650
174.138.165.133:52897
174.138.165.133:50172
174.138.165.133:35091
174.138.165.131:63543
174.138.165.131:57531
174.138.165.131:56181
174.138.165.131:51200
174.138.165.131:39323
174.138.165.131:36027
174.138.165.131:35672
174.138.165.131:32506
174.138.165.131:30978
174.138.165.131:30527
174.138.165.131:28785
174.138.165.131:28440
174.138.165.131:28100
174.138.165.131:26810
174.138.165.131:26078
174.138.165.131:23965
174.138.165.131:23603
174.138.165.131:20773
174.138.165.131:20442
174.138.165.131:20066
174.138.165.130:8001
174.138.165.126:26032
174.138.165.90:30212
174.138.165.90:24603
174.138.165.90:21681
174.138.165.75:22070
174.138.165.75:8254
174.138.163.52:9483
174.138.163.52:9373
174.138.163.52:9067
174.138.163.52:8884
174.138.163.52:8681
174.138.163.52:8092
160.19.19.170:3125
157.66.192.157:8080
155.212.167.165:8118
149.86.159.112:8080
139.162.16.201:80
113.89.61.76:7890
113.22.113.75:8080
112.118.187.149:8080
103.193.145.59:8080
103.188.168.65:8080
103.180.118.150:8080
103.156.17.39:8818
103.155.167.82:8082
102.218.41.98:8082
97.74.87.226:80
96.30.79.84:8081
87.76.1.80:8080
43.153.28.68:3128
38.76.191.133:1080
8.217.90.53:8888
174.138.171.162:28153
174.138.165.218:22054
174.138.165.213:54531
174.138.165.189:20790
174.138.165.180:21116
174.138.165.133:54441
141.11.241.252:3125
103.183.8.135:8181
103.55.252.30:3125
60.249.94.208:3128
58.27.206.37:8080
190.60.61.51:999
182.253.181.12:8080
180.191.23.26:8081
179.1.236.18:999
177.234.210.47:999
175.194.173.105:3128
174.138.171.156:63697
174.138.171.156:57790
174.138.171.154:20528
174.138.171.154:9182
174.138.165.252:8252
174.138.165.250:24391
174.138.165.219:20152
174.138.165.206:8106
174.138.165.204:24729
174.138.165.187:8220
174.138.165.74:8104
167.250.56.81:8080
131.222.251.144:8080
116.80.79.244:3172
103.251.8.255:8282
103.203.234.147:8080
103.148.178.10:80
103.142.61.183:8080
103.122.65.54:8080
103.101.216.66:8080
103.76.108.227:1256
102.68.77.47:8080
88.1.150.79:3128
85.112.65.130:8080
58.147.189.63:8081
47.105.98.23:3128
38.183.146.57:8080
8.243.162.34:3128
207.180.254.198:8080
200.125.169.118:999
196.206.93.84:1221
196.206.44.202:1221
196.206.42.193:1221
196.206.41.233:1221
196.206.41.83:1221
196.206.34.107:1221
196.65.241.50:1221
196.65.235.246:1221
195.231.69.203:80
194.147.35.21:8082
194.59.247.34:10808
193.160.209.58:1080
190.43.92.213:999
186.65.109.21:81
185.225.41.4:8080
185.225.40.70:8080
184.82.167.18:8080
183.162.197.197:8060
180.191.231.46:8082
180.94.23.51:8090
179.1.182.23:999
175.139.211.38:8080
174.138.171.163:29146
174.138.170.62:8047
174.138.165.253:54270
174.138.165.218:36692
174.138.165.218:30504
174.138.165.214:25128
174.138.165.213:54394
174.138.165.213:32285
174.138.165.212:29991
174.138.165.212:25217
174.138.165.210:30685
174.138.165.210:30077
174.138.165.210:20002
174.138.165.206:55010
174.138.165.206:53692
174.138.165.204:23170
174.138.165.202:8230
174.138.165.189:32268
174.138.165.186:22834
174.138.165.180:32918
174.138.165.178:32152
174.138.165.130:54428
174.138.165.122:39382
174.138.165.122:20037
174.138.165.91:24852
174.138.165.90:24143
174.138.165.78:20258
174.138.165.77:21180
174.138.163.52:9371
174.138.163.52:9230
174.138.163.52:8687
174.138.163.52:8550
174.138.163.52:8061
173.181.142.228:80
170.83.242.208:999
169.159.128.76:8865
168.110.52.228:3128
163.172.53.142:80
161.248.226.7:80
160.179.227.40:1221
160.25.119.101:8181
158.160.215.167:8126
157.66.67.16:8080
157.20.244.194:7777
152.32.132.190:7890
150.158.41.67:7890
149.86.140.245:8080
144.31.132.20:3128
143.44.171.42:8080
131.222.252.203:8080
131.222.251.204:8080
131.222.249.126:8080
131.153.163.164:35899
131.153.163.163:8001
123.58.199.232:8168
119.94.112.68:8081
113.11.2.212:8080
109.198.107.237:3128
106.75.250.161:7890
103.247.14.67:1111
103.231.236.234:8182
103.189.250.47:8080
103.189.119.239:8080
103.185.43.218:8085
103.176.96.23:8080
103.175.245.205:8080
103.165.157.206:8088
103.163.111.56:1111
103.162.16.45:8080
103.68.215.57:8181
103.29.4.137:8080
102.129.170.224:37234
102.0.31.92:8080
102.0.24.58:8080
102.0.23.186:8080
102.0.10.6:8080
101.71.143.237:8092
94.241.169.176:1080
89.200.217.250:8080
89.43.134.23:8080
89.43.133.42:8080
85.198.96.76:1080
84.252.73.103:1080
64.181.240.152:3128
47.238.103.100:8888
47.236.72.18:8888
47.83.168.191:4000
43.153.39.251:1080
43.143.108.2:9701
38.224.223.173:999
38.199.66.10:999
38.191.212.83:999
38.123.220.70:999
38.60.196.214:80
14.143.222.113:10181
13.222.54.120:1080
5.10.230.93:8080
203.95.199.7:8080
196.206.45.5:1221
196.206.40.64:1221
195.26.224.135:80
193.239.86.180:80
190.181.26.194:80
188.165.199.207:80
185.235.16.12:80
185.17.153.178:8080
183.110.216.128:8090
181.119.84.221:8080
180.194.128.135:8081
178.130.41.157:7890
177.234.244.214:999
174.138.171.165:46400
174.138.171.165:30296
174.138.171.165:27854
174.138.170.62:8229
174.138.170.62:8101
174.138.170.62:8019
174.138.170.60:30414
174.138.170.60:30150
174.138.170.60:20279
174.138.165.252:8142
174.138.165.219:58740
174.138.165.219:35863
174.138.165.218:21029
174.138.165.218:9308
174.138.165.214:38753
174.138.165.214:28415
174.138.165.214:20017
174.138.165.213:38152
174.138.165.213:31035
174.138.165.212:21334
174.138.165.210:56209
174.138.165.210:35868
174.138.165.210:32045
174.138.165.189:55740
174.138.165.189:29064
174.138.165.189:8252
174.138.165.188:28805
174.138.165.188:23360
174.138.165.187:22309
174.138.165.179:38193
174.138.165.178:30364
174.138.165.178:21474
174.138.165.131:36239
174.138.165.126:24284
174.138.165.126:9074
174.138.165.78:22001
174.138.165.76:38806
174.138.163.52:9253
174.138.163.52:9238
174.138.163.52:8789
174.138.163.52:8778
174.138.163.52:8059
168.194.0.249:252
159.75.148.104:7890
159.75.100.162:80
158.160.215.167:8127
158.160.83.90:3128
131.153.163.166:56338
131.153.163.166:39254
131.153.163.166:34055
131.153.163.166:30633
131.153.163.166:22839
131.153.163.164:56752
131.153.163.164:55874
131.153.163.164:38352
131.153.163.164:38277
131.153.163.164:31115
131.153.163.164:30484
131.153.163.164:30076
131.153.163.164:25580
131.153.163.164:24038
131.153.163.164:20190
131.153.163.163:34280
131.153.163.163:25029
131.153.163.163:20870
131.153.163.28:56316
131.153.163.28:51242
131.153.163.28:37540
131.153.163.28:34674
131.153.163.28:34219
131.153.163.28:31772
131.153.163.28:31253
131.153.163.28:8253
123.56.28.165:7890
122.116.125.115:8888
121.204.140.3:8081
120.132.52.172:8888
120.26.123.95:8010
119.194.72.67:80
119.95.170.51:8082
112.209.35.142:8081
110.136.5.249:8080
109.194.34.246:8082
106.52.215.138:7890
103.213.97.78:80
103.191.169.162:3125
103.156.248.60:8080
103.155.246.151:8080
103.113.26.7:8080
103.80.82.32:8080
103.63.190.72:8080
102.218.195.188:8080
102.129.170.247:37234
102.129.170.134:37234
101.255.64.242:8080
93.171.157.249:8080
86.104.72.220:1081
85.214.204.79:80
82.115.60.66:80
78.28.152.111:80
65.108.103.19:80
57.128.188.167:9157
47.98.242.7:84
46.47.197.210:3128
46.35.9.110:80
45.4.58.222:8080
39.109.113.97:4090
38.123.220.221:999
38.123.220.105:999
38.19.111.74:8080
37.79.248.25:80
34.122.187.196:80
31.10.83.158:8080
13.80.134.180:80
1.117.62.217:8080
197.164.101.13:1976
184.82.171.51:8080
180.191.228.85:5050
180.148.25.190:3128
174.138.171.156:20452
174.138.165.252:50398
174.138.165.252:20056
174.138.165.213:57277
174.138.165.204:20912
174.138.165.187:8780
174.138.165.181:50621
174.138.165.179:54704
174.138.165.130:58195
174.138.165.130:57497
174.138.165.130:36528
174.138.165.130:24422
174.138.165.130:22472
174.138.165.130:22363
174.138.165.130:20830
174.138.165.130:20049
174.138.165.126:63800
174.138.165.126:51964
174.138.165.126:22818
174.138.165.126:20238
174.138.165.91:37037
174.138.163.52:8889
174.138.163.52:8729
131.222.251.45:8080
131.222.247.69:8080
131.153.163.166:38374
131.153.163.166:35683
131.153.163.166:21711
131.153.163.166:21409
131.153.163.164:50856
131.153.163.164:28282
131.153.163.28:62342
131.153.163.28:35831
131.153.163.28:32955
131.153.163.28:27380
131.153.163.28:22003
131.153.163.26:20240
122.3.156.201:8082
116.171.106.26:3443
103.19.78.130:8090
103.19.58.139:8080
89.43.134.88:8080
77.93.89.128:47146
41.59.200.27:3030
8.243.126.136:8801
191.102.254.70:8085
190.43.92.164:999
185.225.41.157:8080
182.252.94.80:8080
174.138.171.165:22798
174.138.171.164:8790
174.138.165.220:21870
174.138.165.219:32874
174.138.165.218:34142
174.138.165.213:56204
174.138.165.212:29878
174.138.165.210:54274
174.138.165.210:31382
174.138.165.204:20473
174.138.165.204:20181
174.138.165.203:38536
174.138.165.179:9439
174.138.165.130:58257
174.138.165.130:56420
174.138.165.130:56176
174.138.165.130:55234
174.138.165.130:54355
174.138.165.130:54086
174.138.165.130:52758
174.138.165.130:52376
174.138.165.130:50513
174.138.165.130:50437
174.138.165.130:50249
174.138.165.130:50127
174.138.165.130:38787
174.138.165.130:38661
174.138.165.130:37345
174.138.165.130:36905
174.138.165.130:36581
174.138.165.130:36517
174.138.165.130:36328
174.138.165.130:35553
174.138.165.130:35522
174.138.165.130:33162
174.138.165.130:33076
174.138.165.130:33019
174.138.165.130:32531
174.138.165.130:28787
174.138.165.130:28551
174.138.165.130:27849
174.138.165.130:26792
174.138.165.130:26539
174.138.165.130:24757
174.138.165.130:24322
174.138.165.130:23103
174.138.165.130:22220
174.138.165.130:21886
174.138.165.130:21513
174.138.165.130:20638
174.138.165.130:9399
174.138.165.130:9061
174.138.165.130:8768
174.138.165.130:8155
174.138.165.126:55611
174.138.165.126:39785
174.138.165.126:30917
174.138.165.126:29710
174.138.165.126:29655
174.138.165.126:28721
174.138.165.126:24497
174.138.165.126:23873
174.138.165.122:53199
174.138.165.77:26158
170.78.208.230:999
163.61.112.247:8080
160.179.227.13:1221
157.20.207.67:1111
154.27.196.2:8080
131.222.247.231:8080
131.153.163.166:38023
131.153.163.166:37105
131.153.163.166:26776
131.153.163.166:20540
131.153.163.165:8001
131.153.163.164:57123
131.153.163.164:30690
123.20.13.201:10007
120.28.139.2:8082
119.134.169.36:7890
116.254.118.180:80
113.192.48.37:8080
103.193.126.150:8888
103.165.157.238:1056
103.146.54.25:8080
103.125.56.83:8080
102.0.11.176:8080
94.68.245.147:8080
89.43.132.233:8080
5.42.127.197:3128
222.127.220.173:9999
205.235.1.36:999
203.146.80.98:8080
181.78.204.29:999
180.191.21.49:8081
179.1.182.20:999
174.138.171.164:8949
174.138.171.162:53045
174.138.165.254:35609
174.138.165.250:36647
174.138.165.218:56074
174.138.165.218:54554
174.138.165.218:36626
174.138.165.214:8903
174.138.165.210:33158
174.138.165.210:8170
174.138.165.206:23035
174.138.165.204:54078
174.138.165.189:27867
174.138.165.186:8001
174.138.165.179:50070
174.138.165.179:38121
174.138.165.133:56464
174.138.165.131:51568
174.138.165.130:31591
174.138.165.126:52943
174.138.165.122:8013
174.138.165.76:21522
174.138.165.75:35869
174.138.163.52:8782
164.138.205.241:8080
163.61.55.173:1111
154.58.138.231:8088
154.58.138.227:8080
143.208.84.2:8589
139.28.49.106:8080
131.153.163.164:27145
131.153.163.164:24891
131.153.163.28:56102
131.153.163.28:55464
131.153.163.28:37462
131.153.163.28:33152
131.153.163.28:32175
131.153.163.28:30076
131.153.163.28:29456
131.153.163.28:27253
131.153.163.28:26258
131.153.163.28:23069
131.153.163.28:8250
131.153.163.26:58252
131.153.163.26:50591
131.153.163.26:30288
131.153.163.26:25003
124.6.141.83:8082
115.72.60.111:8080
113.192.30.43:8090
112.198.135.187:8082
103.236.143.55:8080
103.183.8.59:8181
103.176.96.136:8080
103.156.17.12:8818
103.147.230.130:8090
103.137.35.2:80
103.124.137.205:8080
103.115.196.98:8080
103.108.63.91:8080
103.97.140.226:8080
102.0.22.96:8080
97.76.251.138:8080
92.62.149.82:8080
91.121.63.51:1080
89.43.132.242:8080
62.193.118.57:1981
58.147.186.226:8097
49.48.83.137:8080
36.68.28.179:8080
202.154.18.25:8080
202.46.144.49:3317
195.142.250.38:8080
194.87.190.127:3128
174.138.171.165:27835
174.138.171.164:20160
174.138.165.254:21533
174.138.165.253:21482
174.138.165.252:53484
174.138.165.219:38557
174.138.165.219:24942
174.138.165.218:37009
174.138.165.218:36593
174.138.165.218:34518
174.138.165.213:62970
174.138.165.213:29464
174.138.165.210:33481
174.138.165.204:53559
174.138.165.204:23332
174.138.165.203:32039
174.138.165.202:38722
174.138.165.202:36164
174.138.165.202:21503
174.138.165.188:30709
174.138.165.182:31902
174.138.165.182:20602
174.138.165.180:50130
174.138.165.179:57655
174.138.165.179:29555
174.138.165.130:34471
174.138.165.130:33316
174.138.165.126:56584
174.138.165.126:52961
174.138.165.126:52296
174.138.165.126:50242
174.138.165.126:38595
174.138.165.126:36761
174.138.165.126:36372
174.138.165.126:32975
174.138.165.126:29898
174.138.165.126:28968
174.138.165.126:28492
174.138.165.126:27658
174.138.165.126:26251
174.138.165.126:26169
174.138.165.126:25881
174.138.165.126:25747
174.138.165.126:25635
174.138.165.126:25382
174.138.165.126:23957
174.138.165.126:23725
174.138.165.126:22237
174.138.165.126:21515
174.138.165.126:20884
174.138.165.126:20866
174.138.165.126:20520
174.138.165.126:9881
174.138.165.125:63691
174.138.165.125:29202
174.138.165.125:28350
174.138.165.125:27166
174.138.165.125:26454
174.138.165.125:25572
174.138.165.125:24991
174.138.165.125:24134
174.138.165.125:23689
174.138.165.125:23268
174.138.165.125:8125
174.138.165.122:63348
174.138.165.122:56952
174.138.165.122:56746
174.138.165.122:52513
174.138.165.122:51315
174.138.165.122:51099
174.138.165.122:39964
174.138.165.122:39754
174.138.165.122:38806
174.138.165.122:35948
174.138.165.122:35844
174.138.165.122:32627
174.138.165.122:30329
174.138.165.122:29950
174.138.165.122:29286
174.138.165.122:28454
174.138.165.122:27782
174.138.165.122:26146
174.138.165.122:25883
174.138.165.122:25647
174.138.165.122:24897
174.138.165.122:24896
174.138.165.122:24485
174.138.165.122:24354
174.138.165.122:23421
174.138.165.122:23246
174.138.165.122:22991
174.138.165.122:22791
174.138.165.122:22414
174.138.165.122:22136
174.138.165.122:21750
174.138.165.122:21711
174.138.165.122:21057
174.138.165.122:20870
174.138.165.122:20754
174.138.165.122:20732
174.138.165.122:20720
174.138.165.122:20595
174.138.165.122:20363
174.138.165.122:9895
174.138.165.122:9894
174.138.165.122:8893
174.138.165.122:8792
174.138.165.74:53451
174.138.163.52:9628
174.138.163.52:9182
174.138.163.52:8790
174.138.163.52:8713
174.138.163.52:8709
174.138.162.234:37234
171.235.161.185:8080
154.18.255.102:8080
131.153.163.166:24033
131.153.163.164:57712
131.153.163.164:55130
131.153.163.164:27590
131.153.163.163:21619
131.153.163.28:63735
131.153.163.28:50257
131.153.163.28:31485
131.153.163.26:50711
131.153.163.26:39012
131.153.163.26:37161
131.153.163.26:36819
131.153.163.26:36514
131.153.163.26:34615
131.153.163.26:32808
131.153.163.26:31676
131.153.163.26:31191
131.153.163.26:31017
131.153.163.26:20098
115.147.171.114:8082
109.224.242.6:8080
103.191.254.135:8080
103.176.94.234:1080
103.156.17.158:8818
89.43.134.62:8080
85.117.61.112:8080
78.134.20.48:8080
66.231.71.76:999
38.46.214.205:8080
38.7.21.116:999
201.234.96.45:999
174.138.165.253:23079
174.138.165.218:21376
174.138.165.214:38815
174.138.165.214:31619
174.138.165.213:9068
174.138.165.210:20533
174.138.165.202:20916
174.138.165.189:24573
174.138.165.187:21041
174.138.165.180:58633
174.138.165.180:22413
174.138.165.133:9949
174.138.165.131:26791
174.138.165.130:8250
174.138.165.125:29889
174.138.165.125:29172
174.138.165.125:28903
174.138.165.125:28636
174.138.165.125:28084
174.138.165.125:28069
174.138.165.125:27627
174.138.165.125:26970
174.138.165.125:24563
174.138.165.125:23979
174.138.165.125:22677
174.138.165.125:21726
174.138.165.125:21658
174.138.165.94:33888
174.138.165.76:52885
174.138.165.76:24053
174.138.165.75:35999
174.138.163.52:9485
174.138.163.52:8930
161.49.219.181:8082
147.45.76.207:3128
131.153.163.166:54263
131.153.163.166:37397
131.153.163.166:36816
131.153.163.166:33389
131.153.163.166:32652
131.153.163.166:25573
131.153.163.166:24514
131.153.163.166:20205
131.153.163.164:35345
131.153.163.164:31762
131.153.163.164:20101
131.153.163.28:51635
131.153.163.28:50294
131.153.163.28:34105
131.153.163.26:55143
131.153.163.26:32507
103.187.113.100:8080
103.107.136.70:8081
51.81.6.158:3128
49.48.42.73:8080
43.155.138.148:3128
38.183.146.149:8080
223.84.151.86:30005
221.231.13.198:1080
221.153.152.43:80
218.252.192.228:80
218.252.100.222:80
218.108.131.186:17890
217.25.221.247:8080
212.231.191.23:80
212.224.88.212:443
212.127.95.235:8081
212.47.232.28:80
205.209.64.196:8080
203.175.100.147:8181
203.95.198.169:8080
203.95.198.123:8080
203.95.196.159:8080
203.95.196.150:8080
203.95.196.63:8080
203.19.38.114:1080
202.133.88.173:80
202.61.204.51:80
201.222.50.218:80
201.140.185.41:8081
196.206.44.184:1221
196.206.43.42:1221
196.65.236.18:1221
195.123.221.46:8081
195.114.209.50:80
194.67.116.149:10808
194.67.74.6:10808
193.123.227.123:8080
193.43.159.200:80
190.119.132.61:80
188.191.165.159:70
183.239.47.36:7890
183.215.23.242:9091
181.119.97.24:999
180.172.69.86:8118
180.172.61.209:8888
180.158.91.151:7890
179.43.159.98:1080
178.184.30.38:8081
178.140.3.161:5678
176.106.241.50:80
176.99.134.183:8090
176.98.185.178:1080
176.61.151.123:80
175.101.240.38:80
174.138.171.166:29238
174.138.171.165:36228
174.138.171.165:28815
174.138.170.62:8012
174.138.170.60:31603
174.138.170.60:31117
174.138.170.60:30371
174.138.170.60:20491
174.138.170.60:8142
174.138.165.254:37341
174.138.165.219:35592
174.138.165.218:22088
174.138.165.213:31902
174.138.165.210:31340
174.138.165.210:30651
174.138.165.178:38521
174.138.165.133:55578
174.138.165.130:46767
174.138.165.125:55845
174.138.165.125:54021
174.138.165.125:39805
174.138.165.125:35957
174.138.165.125:28174
174.138.165.125:26979
174.138.165.125:25234
174.138.165.125:25167
174.138.165.125:23589
174.138.165.125:22393
174.138.165.125:22288
174.138.165.125:21871
174.138.165.125:9862
174.138.165.122:63739
174.138.165.122:63652
174.138.165.122:58198
174.138.165.122:56964
174.138.165.122:56946
174.138.165.122:56943
174.138.165.122:56890
174.138.165.122:56664
174.138.165.122:55939
174.138.165.122:55544
174.138.165.122:54736
174.138.165.122:54675
174.138.165.122:54423
174.138.165.122:52727
174.138.165.122:52698
174.138.165.122:51557
174.138.165.122:51276
174.138.165.122:50896
174.138.165.122:39890
174.138.165.122:39796
174.138.165.122:37265
174.138.165.122:36969
174.138.165.122:36332
174.138.165.122:35903
174.138.165.122:35559
174.138.165.122:34322
174.138.165.122:32996
174.138.165.122:32152
174.138.165.122:31273
174.138.165.122:30211
174.138.165.122:30143
174.138.165.122:30070
174.138.165.122:29791
174.138.165.122:28833
174.138.165.122:28266
174.138.165.122:27568
174.138.165.122:26482
174.138.165.122:26341
174.138.165.122:26190
174.138.165.122:25197
174.138.165.122:23812
174.138.165.122:23673
174.138.165.122:23369
174.138.165.122:23311
174.138.165.122:21377
174.138.165.122:20406
174.138.165.122:20197
174.138.165.122:9069
174.138.165.122:8908
174.138.165.75:40856
174.138.165.75:40854
174.138.163.52:9455
174.138.163.52:9436
174.138.163.52:9310
174.138.163.52:9254
174.138.163.52:9251
174.138.163.52:9227
174.138.163.52:8950
174.138.163.52:8949
174.138.163.52:8800
174.138.163.52:8759
174.138.163.52:8001
174.138.119.88:80
172.245.84.89:7890
172.200.72.48:80
171.116.224.176:8888
171.43.64.87:7890
168.138.50.91:80
163.172.167.48:80
160.179.247.161:1221
160.179.247.125:1221
160.179.247.42:1221
160.179.246.88:1221
160.179.244.165:1221
160.179.244.92:1221
160.179.244.41:1221
160.179.244.1:1221
160.179.242.247:1221
160.179.242.198:1221
160.179.241.229:1221
160.179.241.174:1221
160.179.241.137:1221
160.179.241.5:1221
160.179.240.159:1221
160.179.240.108:1221
160.179.240.69:1221
160.179.240.38:1221
160.179.239.142:1221
160.179.238.136:1221
160.179.237.208:1221
160.179.236.58:1221
160.179.236.45:1221
160.179.236.43:1221
160.179.236.28:1221
160.179.236.9:1221
160.179.235.79:1221
160.179.233.148:1221
160.179.232.28:1221
160.179.231.232:1221
160.179.231.123:1221
160.179.231.86:1221
160.179.231.31:1221
160.179.231.7:1221
160.179.230.162:1221
160.179.230.160:1221
160.179.230.72:1221
160.179.229.163:1221
160.179.229.154:1221
160.179.229.131:1221
160.179.229.120:1221
160.179.229.116:1221
160.179.229.86:1221
160.179.228.250:1221
160.179.228.216:1221
160.179.228.177:1221
160.179.228.89:1221
160.179.228.83:1221
160.179.227.224:1221
160.179.227.141:1221
160.179.227.126:1221
160.179.227.60:1221
160.179.226.210:1221
160.179.226.192:1221
160.179.226.151:1221
160.179.226.109:1221
160.179.226.80:1221
160.179.225.219:1221
160.179.225.103:1221
160.179.225.92:1221
160.179.225.30:1221
160.179.225.20:1221
160.179.224.126:1221
160.179.224.122:1221
159.65.245.255:80
158.160.215.167:8124
157.245.143.65:7890
156.238.225.58:7890
155.212.217.19:8118
154.19.39.220:8090
153.0.171.163:8085
152.69.208.104:1080
150.241.106.113:1080
149.28.137.172:8888
146.56.133.63:1080
144.172.100.226:1111
144.31.201.58:10808
144.31.148.42:8080
144.31.119.190:10808
144.31.107.195:10808
144.24.84.140:7890
143.198.135.176:80
143.42.66.91:80
141.98.153.86:80
139.196.46.164:8888
139.180.196.38:10808
138.2.94.85:7890
131.153.163.164:21899
131.153.163.26:54527
130.94.69.16:7890
129.150.55.126:8080
125.39.236.19:8080
124.222.86.149:5678
124.122.253.56:8080
124.108.6.20:8085
124.16.107.55:7890
123.159.210.132:8085
123.139.36.47:8118
123.127.4.247:85
123.56.232.96:9998
122.234.89.144:7890
121.29.196.49:7890
120.55.240.71:8647
120.26.0.11:8880
119.134.224.151:7890
119.134.178.251:7890
118.31.43.236:80
115.190.165.227:7890
115.147.61.241:8082
115.127.31.66:8080
113.208.119.142:9002
113.204.79.230:9091
113.160.132.26:8080
113.90.244.120:8085
112.5.33.40:7890
110.42.49.207:8888
109.191.229.182:8081
109.191.48.124:8081
109.120.185.119:1080
107.174.218.124:7890
107.173.18.53:7890
107.172.20.143:1080
106.75.216.134:8080
106.75.37.246:7890
106.75.18.244:7890
104.161.23.122:5072
104.161.23.122:5030
104.161.23.122:5021
104.161.23.122:5019
104.161.23.122:5011
104.161.23.122:5009
104.131.163.228:1080
103.236.88.246:7890
103.216.51.2:8080
103.216.50.11:8080
103.147.152.12:1080
103.118.47.205:8080
103.118.44.250:8080
103.118.44.140:8080
103.76.53.10:7890
103.51.223.133:8080
103.51.205.100:1080
102.129.170.129:37234
102.129.170.109:37234
102.129.170.99:37234
101.132.222.120:80
100.24.27.175:1080
95.217.103.18:4567
95.66.138.21:8880
93.183.82.231:1080
89.188.242.243:80
89.111.181.247:1080
89.58.55.33:80
87.226.22.225:80
87.120.205.164:444
84.47.150.125:1080
83.168.74.163:8080
82.114.228.67:1080
80.74.54.148:3128
79.110.200.148:8081
79.110.200.27:8000
79.110.196.134:8081
77.38.244.214:80
74.176.195.135:80
65.20.237.105:8080
64.188.31.14:10808
62.213.13.54:3128
61.186.243.6:9002
61.158.175.38:9002
60.247.225.197:8880
59.46.216.131:30001
57.128.188.167:9635
57.128.188.167:9276
57.128.188.167:9221
57.128.188.167:9165
57.128.188.167:9151
57.128.188.167:9145
52.229.30.3:80
51.250.41.136:1080
51.141.175.118:80
50.114.33.196:8080
50.114.33.175:8080
48.210.225.96:80
47.238.233.216:8888
47.115.221.69:9090
45.239.175.60:8080
41.74.91.244:80
40.89.145.14:80
39.175.75.53:30001
39.106.192.29:8443
39.105.27.30:3128
38.191.194.18:999
38.76.190.38:1080
37.110.147.13:80
36.138.53.26:10017
34.81.160.132:80
34.44.49.215:80
27.109.158.122:80
23.247.136.254:80
15.229.6.99:1080
15.228.234.8:1080
15.228.228.95:1080
15.228.200.172:1080
15.228.192.118:1080
15.228.177.194:1080
15.228.121.167:1080
8.212.168.222:8080
8.212.167.186:8080
5.252.33.13:2025
5.206.41.52:80
4.213.167.178:80
4.213.98.253:80
2.78.60.10:3129
2.27.54.167:8082
196.65.238.191:1221
174.138.171.165:22146
174.138.171.158:8827
174.138.165.250:52022
174.138.165.250:34242
174.138.165.218:21412
174.138.165.214:55882
174.138.165.212:26682
174.138.165.210:56261
174.138.165.206:53686
174.138.165.179:59801
174.138.165.178:54213
174.138.165.178:33481
174.138.165.178:28870
174.138.165.126:27743
174.138.165.91:20773
174.138.165.90:37197
174.138.165.76:22506
174.138.163.52:9952
174.138.163.52:9377
174.138.163.52:9279
174.138.163.52:9274
174.138.163.52:8947
174.138.163.52:8938
174.138.163.52:8926
174.138.163.52:8867
174.138.163.52:8791
149.50.231.164:8085
131.153.163.166:30761
131.153.163.166:21961
131.153.163.166:21346
131.153.163.163:57004
131.153.163.28:54758
131.153.163.28:50928
131.153.163.28:38346
131.153.163.26:31754
131.153.163.26:31499
103.247.14.222:8080
103.247.14.221:8080
103.189.250.121:8080
103.189.223.38:8080
103.187.136.9:3838
103.171.240.170:8090
103.145.34.210:1111
102.129.170.227:37234
38.199.30.57:999
38.127.179.83:37234
193.43.140.81:8080
188.132.249.241:8080
188.132.249.216:8080
176.117.104.175:8080
175.144.60.126:8080
174.138.165.210:53229
174.138.165.204:20381
174.138.165.189:26935
174.138.165.187:31197
174.138.165.187:25536
174.138.165.133:31224
174.138.165.125:51246
174.138.165.125:38370
174.138.165.122:38627
174.138.165.122:8250
174.138.165.90:39012
174.138.165.77:38045
174.138.165.74:34571
131.222.251.119:8080
131.153.163.166:37288
131.153.163.164:37509
131.153.163.164:36992
131.153.163.28:54433
131.153.163.28:39866
131.153.163.28:33157
131.153.163.28:30621
131.153.163.28:30012
131.153.163.28:8789
131.153.163.26:37749
131.153.163.26:31367
131.153.163.26:30387
131.153.163.26:29167
120.28.213.247:5050
113.192.1.146:8181
103.227.24.36:8080
103.168.44.83:8081
103.162.63.71:8080
103.154.230.116:8090
103.13.204.20:8080
101.201.225.47:80
85.121.53.198:80
85.117.56.82:8080
45.174.243.128:999
38.49.133.178:999
36.50.56.165:8080
212.252.73.43:8080
205.209.64.21:8080
197.164.101.14:1976
196.65.240.232:1221
181.119.84.134:8080
180.191.120.70:8081
174.138.171.165:51802
174.138.171.154:57327
174.138.165.250:33633
174.138.165.218:56052
174.138.165.212:28717
174.138.165.212:9230
174.138.165.210:8216
174.138.165.204:55656
174.138.165.204:37290
174.138.165.204:20890
174.138.165.204:20743
174.138.165.131:8104
174.138.165.131:8019
174.138.165.130:30418
174.138.165.126:30667
174.138.165.92:52949
174.138.165.76:54173
174.138.165.76:21778
174.138.165.75:34214
174.138.165.75:8142
174.138.165.74:53664
174.138.163.52:8923
158.160.215.167:8125
154.65.39.8:80
139.28.49.214:8080
131.222.251.95:8080
131.153.163.166:57503
131.153.163.166:56329
131.153.163.166:55206
131.153.163.166:39401
131.153.163.166:36467
131.153.163.164:57360
131.153.163.164:57324
131.153.163.164:30267
131.153.163.164:28773
131.153.163.164:28072
131.153.163.164:26615
131.153.163.164:25471
131.153.163.164:20010
131.153.163.163:54621
131.153.163.163:50274
131.153.163.28:55229
131.153.163.26:55181
131.153.163.26:33084
131.153.163.26:32914
131.153.163.26:21312
131.153.163.26:8742
124.122.115.165:8080
122.144.6.41:3888
109.224.242.38:8080
103.242.107.122:8080
103.184.54.11:8080
103.171.241.26:8080
103.99.27.43:3125
103.65.237.92:5678
103.61.16.9:8097
102.164.212.12:8080
95.78.161.82:7777
89.43.135.42:8080
84.51.0.61:8080
81.31.234.70:80
72.56.90.169:3128
45.175.171.71:8085
41.216.186.197:80
38.171.255.84:3128
36.95.17.15:80
174.138.165.210:63798
174.138.165.204:32589
174.138.165.94:63578
174.138.163.52:9776
174.138.163.52:9774
174.138.163.52:9293
174.138.163.52:8609
131.153.163.166:55023
131.153.163.166:54317
131.153.163.166:54208
131.153.163.166:54086
131.153.163.166:33488
131.153.163.166:33303
131.153.163.166:32704
131.153.163.166:30895
131.153.163.166:27671
131.153.163.164:57057
131.153.163.162:36941
131.153.163.28:56729
131.153.163.28:56117
131.153.163.28:55047
131.153.163.28:52355
131.153.163.28:52199
131.153.163.28:51837
131.153.163.28:51764
131.153.163.28:50321
131.153.163.28:37587
131.153.163.28:37403
131.153.163.28:37380
131.153.163.28:36822
131.153.163.28:36806
131.153.163.28:36715
131.153.163.28:35850
131.153.163.28:34313
131.153.163.28:34293
131.153.163.28:34262
131.153.163.28:34188
131.153.163.28:34149
131.153.163.28:34124
131.153.163.28:34002
131.153.163.28:33724
131.153.163.28:33242
131.153.163.28:32780
131.153.163.28:32654
131.153.163.28:32548
131.153.163.28:31890
131.153.163.28:31483
131.153.163.28:31427
131.153.163.28:31425
131.153.163.28:31212
131.153.163.28:31005
131.153.163.28:27644
131.153.163.28:27385
131.153.163.28:9947
131.153.163.26:62491
131.153.163.26:58053
131.153.163.26:56016
131.153.163.26:55935
131.153.163.26:55835
131.153.163.26:55794
131.153.163.26:55072
131.153.163.26:54229
131.153.163.26:53352
131.153.163.26:53274
131.153.163.26:52673
131.153.163.26:52668
131.153.163.26:52657
131.153.163.26:51709
131.153.163.26:51433
131.153.163.26:51009
131.153.163.26:50120
131.153.163.26:39891
131.153.163.26:38012
131.153.163.26:37882
131.153.163.26:37842
131.153.163.26:37796
131.153.163.26:37678
131.153.163.26:37332
131.153.163.26:37313
131.153.163.26:37072
131.153.163.26:36954
131.153.163.26:36926
131.153.163.26:36765
131.153.163.26:36621
131.153.163.26:36455
131.153.163.26:36437
131.153.163.26:35759
131.153.163.26:34492
131.153.163.26:34175
131.153.163.26:33590
131.153.163.26:33511
131.153.163.26:32973
131.153.163.26:32963
131.153.163.26:32296
131.153.163.26:30794
131.153.163.26:30413
131.153.163.26:30064
131.153.163.26:8845
203.175.103.9:3125
203.95.198.165:8080
196.206.89.210:1221
195.133.92.203:1080
185.85.111.18:80
183.109.79.187:80
182.253.159.46:8080
174.138.171.165:62443
174.138.171.165:38567
174.138.171.165:28940
174.138.165.219:63688
174.138.165.219:55842
174.138.165.218:63742
174.138.165.212:29089
174.138.165.210:30256
174.138.165.210:24781
174.138.165.202:20099
174.138.165.202:8251
174.138.165.189:34431
174.138.165.182:55975
174.138.165.182:50452
174.138.165.182:25321
174.138.165.182:20521
174.138.165.181:55559
174.138.165.180:8793
174.138.165.131:54036
174.138.165.131:34771
174.138.165.131:24703
174.138.165.126:27623
174.138.165.125:56385
174.138.165.125:21694
174.138.165.124:31982
174.138.165.94:20084
174.138.165.92:22328
174.138.165.90:24487
174.138.165.76:38242
174.138.165.76:21093
174.138.165.76:20457
174.138.165.76:8012
174.138.165.75:21638
174.138.165.75:21095
174.138.163.52:9968
174.138.163.52:9829
174.138.163.52:9283
174.138.163.52:9064
174.138.163.52:8779
174.138.163.52:8612
174.138.163.52:8167
174.138.163.52:8142
173.212.246.157:3128
154.0.12.163:80
152.230.215.123:80
150.136.163.51:80
131.222.247.253:8080
131.222.210.155:8080
131.153.163.166:55970
131.153.163.166:54350
131.153.163.166:50559
131.153.163.166:50163
131.153.163.166:37814
131.153.163.166:31003
131.153.163.166:30336
131.153.163.166:23670
131.153.163.164:52335
131.153.163.164:52312
131.153.163.164:39019
131.153.163.164:35199
131.153.163.164:34375
131.153.163.164:31899
131.153.163.164:31009
131.153.163.164:30781
131.153.163.164:30432
131.153.163.164:22887
131.153.163.164:22788
131.153.163.164:21728
131.153.163.164:20073
131.153.163.163:53414
131.153.163.162:54118
131.153.163.162:37406
131.153.163.162:29828
131.153.163.28:39885
131.153.163.28:37850
131.153.163.28:33790
131.153.163.28:32213
131.153.163.28:31968
131.153.163.28:20707
131.153.163.26:52936
131.153.163.26:52149
131.153.163.26:39816
131.153.163.26:37592
131.153.163.26:36618
131.153.163.26:36562
131.153.163.26:36552
131.153.163.26:35763
131.153.163.26:35131
131.153.163.26:32393
131.153.163.26:32327
131.153.163.26:32237
131.153.163.26:31203
131.153.163.26:31031
131.153.163.26:30861
131.153.163.26:30463
131.153.163.26:30295
131.153.163.26:30034
131.153.163.26:28926
131.153.163.26:26069
131.153.163.26:25581
131.153.163.26:22991
131.153.163.26:21319
131.153.163.26:21142
131.153.163.26:9905
131.153.163.26:8946
131.153.1.46:37234
103.169.130.130:8080
103.154.230.114:8090
103.153.185.65:8080
103.147.52.97:3125
103.67.84.74:8080
103.46.186.161:8080
196.206.95.17:1221
195.62.50.30:8080
176.88.166.222:8080
174.138.171.165:36662
174.138.171.162:27116
174.138.165.250:8176
174.138.165.219:21648
174.138.165.218:32434
174.138.165.204:21649
174.138.165.189:54431
174.138.165.188:8220
174.138.165.178:9481
174.138.165.133:20420
174.138.163.52:9400
174.138.163.52:9273
174.138.163.52:8946
160.22.206.45:3125
131.153.163.166:36447
131.153.163.166:34175
131.153.163.166:26071
131.153.163.166:20953
131.153.163.166:20131
131.153.163.28:50167
116.12.45.122:9595
103.172.70.195:1111
128.90.129.177:47004
103.133.24.123:8080
103.125.36.120:8080
103.102.12.86:1111
103.85.53.78:8080
89.43.134.35:8080
49.49.61.32:8080
49.48.144.5:8080
49.48.65.32:8080
38.211.32.241:8080
38.127.172.243:37234
38.7.21.118:999
8.140.219.249:3128
202.138.231.1:8888
202.47.87.5:9090
196.206.92.146:1221
196.206.43.4:1221
174.138.171.165:63854
174.138.171.165:58209
174.138.171.165:39291
174.138.171.165:36970
174.138.171.164:54504
174.138.171.163:28991
174.138.170.62:8217
174.138.170.62:8216
174.138.170.62:8142
174.138.170.60:34740
174.138.165.252:59357
174.138.165.218:59773
174.138.165.210:58047
174.138.165.210:38397
174.138.165.210:29425
174.138.165.210:23059
174.138.165.203:20632
174.138.165.202:54285
174.138.165.202:24286
174.138.165.202:22835
174.138.165.189:62147
174.138.165.189:26548
174.138.165.181:23107
174.138.165.180:51173
174.138.165.180:39004
174.138.165.180:37644
174.138.165.180:28630
174.138.165.180:26027
174.138.165.180:23027
174.138.165.180:9184
174.138.165.178:20856
174.138.165.133:38124
174.138.165.133:36336
174.138.165.133:30361
174.138.165.133:27818
174.138.165.133:25217
174.138.165.133:24957
174.138.165.133:9791
174.138.165.133:9189
174.138.165.131:24304
174.138.165.126:23627
174.138.165.125:30080
174.138.165.125:25772
174.138.165.92:54691
174.138.165.91:21121
174.138.165.75:35959
174.138.165.75:24194
174.138.165.74:23701
174.138.165.74:20133
174.138.163.52:9820
174.138.163.52:9803
174.138.163.52:9493
174.138.163.52:9481
174.138.163.52:9453
174.138.163.52:9452
174.138.163.52:9402
174.138.163.52:9284
174.138.163.52:9277
174.138.163.52:9184
174.138.163.52:9108
174.138.163.52:9049
174.138.163.52:8940
174.138.163.52:8915
174.138.163.52:8903
174.138.163.52:8882
174.138.163.52:8785
174.138.163.52:8780
174.138.163.52:8763
174.138.163.52:8683
174.138.163.52:8671
174.138.163.52:8229
174.138.163.52:8159
174.138.163.52:8099
158.160.215.167:8123
157.20.233.223:3125
157.20.130.64:3125
157.20.128.119:8080
157.15.80.170:7777
131.222.251.86:8080
131.153.163.166:57099
131.153.163.166:23642
131.153.163.28:55305
131.153.163.28:32437
131.153.163.28:29563
131.153.163.28:27915
131.153.163.28:26557
131.153.163.28:21416
131.153.163.28:9900
131.153.163.28:8621
131.153.163.26:55621
131.153.163.26:33686
131.153.163.26:31792
131.153.163.26:30559
131.153.163.26:29237
131.153.163.26:22956
131.153.163.26:20795
131.153.163.26:20702
131.153.163.26:8897
125.162.220.18:8080
125.27.94.156:8080
125.27.51.11:8080
124.104.188.156:8080
121.130.177.28:8888
115.72.35.42:8080
114.141.54.148:8080
113.192.31.90:8080
113.23.157.45:1231
112.208.164.118:8081
103.178.171.93:8080
103.176.97.108:3128
103.141.244.139:8080
103.131.61.75:8080
49.146.246.251:8080
49.48.143.197:8080
49.48.115.240:8081
41.139.163.59:8080
38.19.236.65:8080
31.131.248.51:3129
15.229.247.3:1080
15.229.207.119:1080
2.27.32.81:3128
185.225.43.164:8080
174.138.171.165:58252
174.138.170.60:20251
174.138.165.218:56270
174.138.165.213:53323
174.138.165.186:21106
174.138.165.180:55899
174.138.165.131:23380
174.138.165.131:8013
174.138.165.122:23542
174.138.165.77:37082
174.138.165.76:37017
160.22.198.17:8082
131.153.163.166:56123
131.153.163.164:35813
124.120.46.66:8080
122.54.166.184:8082
113.192.31.225:8080
103.173.162.201:8080
103.156.75.194:3125
103.80.214.41:8080
72.56.87.46:3128
59.153.16.105:20909
38.123.220.108:999
38.10.91.119:8084
185.118.51.230:3128
174.138.171.165:24976
174.138.171.163:8251
174.138.171.154:20292
174.138.165.254:35726
174.138.165.218:9187
174.138.165.213:8220
174.138.165.210:32896
174.138.165.206:30073
174.138.165.204:23492
174.138.165.189:26745
174.138.165.181:27741
174.138.165.178:51247
174.138.165.178:20291
174.138.165.78:23422
174.138.165.75:36392
154.27.196.80:999
154.18.255.137:8080
144.31.255.9:1080
131.222.250.144:8080
131.221.65.106:8090
131.153.163.166:57484
131.153.163.166:54604
131.153.163.166:54329
131.153.163.166:22885
131.153.163.166:22156
131.153.163.166:20244
109.127.82.83:8080
103.180.126.138:8080
102.217.122.198:8080
78.155.64.122:8080
49.146.57.112:8080
45.190.79.40:999
5.129.233.140:3128
182.160.124.54:12331
174.138.171.166:8252
174.138.171.162:38842
174.138.170.60:20146
174.138.165.250:31110
174.138.165.218:33439
174.138.165.214:38033
174.138.165.210:32657
174.138.165.204:35601
174.138.165.203:23120
174.138.165.202:22504
174.138.165.189:36545
174.138.165.186:20012
174.138.165.179:58118
174.138.165.179:33306
174.138.165.179:31657
174.138.165.179:26914
174.138.165.179:25502
174.138.165.179:22370
174.138.165.179:21426
174.138.165.179:20152
174.138.165.91:22170
174.138.165.90:52472
174.138.165.76:38130
174.138.165.75:21132
174.138.163.52:9359
174.138.163.52:8117
171.247.82.237:8080
157.66.174.245:8080
131.153.163.166:54687
131.153.163.166:25362
131.153.163.166:25221
131.153.163.166:22726
131.153.163.164:56150
131.153.163.162:53055
131.153.163.26:53683
131.153.163.26:33617
131.153.163.26:31422
131.153.163.26:26651
131.153.163.26:22984
131.153.163.26:20807
131.153.163.26:8936
131.153.163.26:8716
124.106.152.86:8081
123.20.13.201:10009
103.208.103.6:8080
103.46.4.133:3125
91.144.30.145:8080
38.211.27.9:8090
223.205.99.193:8080
196.206.47.240:1221
196.206.41.139:1221
196.65.235.50:1221
185.153.92.1:3128
182.53.23.67:8080
180.191.230.134:5050
176.226.204.8:8080
174.138.171.165:36223
174.138.171.165:22559
174.138.165.252:20967
174.138.165.219:8019
174.138.165.211:63610
174.138.165.202:20469
174.138.165.190:9240
174.138.165.189:28776
174.138.165.188:26863
174.138.165.187:8774
174.138.165.181:26090
174.138.165.179:63796
174.138.165.179:57123
174.138.165.179:50581
174.138.165.179:50463
174.138.165.179:38223
174.138.165.179:38039
174.138.165.179:36768
174.138.165.179:29246
174.138.165.179:22862
174.138.165.179:22371
174.138.165.131:23884
174.138.165.126:30063
174.138.165.94:36883
174.138.165.78:20104
174.138.165.75:38651
174.138.165.75:30415
174.138.165.74:54160
174.138.165.74:39051
174.138.163.52:9247
174.138.163.52:8072
164.138.205.237:8080
150.251.152.204:3128
144.124.227.88:3128
131.153.163.166:31795
131.153.163.166:31383
131.153.163.26:36876
131.153.163.26:33106
131.153.163.26:31745
131.153.163.26:31052
131.153.163.26:22741
124.217.76.113:8082
118.173.245.6:8080
103.220.23.127:8080
103.189.119.87:8080
103.175.238.102:8082
103.160.68.107:8081
103.158.121.181:8080
103.152.238.77:1080
103.122.66.167:7777
103.107.117.242:8080
95.190.193.74:3128
91.217.33.161:8080
83.222.7.205:3128
72.56.126.80:443
49.48.46.203:8080
5.134.48.59:8080
1.4.146.5:8080
194.124.36.137:8080
190.235.208.105:8080
185.145.124.173:8080
180.191.59.10:8081
174.138.165.254:36646
174.138.165.213:36967
174.138.165.210:24551
174.138.165.178:36670
174.138.165.178:36207
174.138.165.178:30192
174.138.165.178:29242
174.138.165.131:63499
174.138.165.131:38532
174.138.165.130:30448
174.138.165.92:53673
174.138.165.92:27450
174.138.165.91:23355
174.138.165.78:8104
174.138.165.75:56393
174.138.165.75:56297
174.138.165.75:23807
174.138.165.75:22317
174.138.165.74:55847
174.138.165.74:21223
174.138.163.52:9053
171.7.100.184:8080
131.222.210.167:8080
131.153.163.166:35896
131.153.163.28:24483
103.214.82.92:8090
103.163.135.67:7777
103.139.98.118:8080
103.126.173.231:8080
103.76.12.158:8080
103.68.215.61:8080
91.218.244.153:8989
91.144.30.93:8080
89.43.133.197:8080
84.22.42.41:8080
78.188.230.81:3310
65.108.203.35:18080
51.159.66.158:3128
2.83.243.148:7777
202.47.189.27:1111
196.206.47.122:1221
190.181.47.226:3128
182.160.107.45:12331
174.138.174.174:54312
174.138.174.174:53539
174.138.171.165:53587
174.138.171.165:39011
174.138.171.165:38243
174.138.171.165:36932
174.138.171.156:53531
174.138.165.214:27110
174.138.165.178:27303
174.138.165.126:63647
174.138.165.126:8250
174.138.165.77:30993
174.138.165.74:8109
157.15.112.41:8080
154.73.29.157:8080
111.229.208.200:8118
103.177.10.253:8080
103.13.235.26:8080
89.151.133.216:8080
45.174.243.24:999
34.101.184.164:3128
27.147.245.189:7735
15.204.151.142:3128
223.206.50.235:8080
223.204.117.179:8080
212.175.88.202:8080
190.97.239.23:999
182.53.202.208:8080
182.53.185.243:8080
176.88.166.174:8080
174.138.174.174:53953
174.138.171.165:36011
174.138.171.165:20753
174.138.171.163:8252
174.138.170.60:30048
174.138.170.60:8016
174.138.165.219:20308
174.138.165.218:20716
174.138.165.213:58038
174.138.165.213:36099
174.138.165.211:38434
174.138.165.211:22830
174.138.165.210:54051
174.138.165.210:20223
174.138.165.204:37359
174.138.165.204:34945
174.138.165.204:34884
174.138.165.203:30149
174.138.165.189:36258
174.138.165.189:28740
174.138.165.186:22851
174.138.165.178:62783
174.138.165.178:57490
174.138.165.178:57169
174.138.165.178:57026
174.138.165.178:57009
174.138.165.178:53461
174.138.165.178:38407
174.138.165.178:37173
174.138.165.178:37131
174.138.165.178:37109
174.138.165.178:36867
174.138.165.178:30333
174.138.165.178:30293
174.138.165.178:29930
174.138.165.178:29770
174.138.165.178:26508
174.138.165.178:24625
174.138.165.178:23879
174.138.165.178:22897
174.138.165.178:22861
174.138.165.178:22586
174.138.165.178:20172
174.138.165.133:21567
174.138.165.130:34742
174.138.165.130:20519
174.138.165.126:27009
174.138.165.94:38037
174.138.165.92:21692
174.138.165.90:54344
174.138.165.90:22567
174.138.165.74:30702
174.138.163.52:9366
174.138.163.52:8224
154.19.39.133:8080
144.79.75.222:8888
141.227.151.98:3128
131.153.163.166:54343
131.153.163.166:54236
131.153.163.166:34244
131.153.163.166:32375
131.153.163.166:31771
131.153.163.166:31199
131.153.163.166:31004
131.153.163.166:30463
131.153.163.166:29617
131.153.163.166:24013
131.153.163.166:23482
131.153.163.166:22164
131.153.163.166:21356
131.153.163.166:20445
131.153.163.166:20140
131.153.163.166:8133
131.153.163.164:37591
131.153.163.164:21562
124.16.111.147:7890
112.203.122.13:8082
103.203.234.41:3127
103.173.138.236:1111
103.105.54.185:8080
103.76.109.203:80
103.76.107.11:8080
102.213.248.72:8080
89.43.134.10:8080
86.104.72.219:1082
58.11.15.163:8080
57.128.188.167:9002
49.49.209.79:8080
49.49.58.74:8080
38.127.172.219:37234
38.49.159.54:999
8.154.21.175:3128
223.206.51.135:8080
212.108.115.56:7890
200.10.30.5:8083
176.117.104.162:8080
174.138.171.165:20260
174.138.165.254:38208
174.138.165.219:22470
174.138.165.219:8254
174.138.165.218:20297
174.138.165.218:8251
174.138.165.214:33721
174.138.165.210:38297
174.138.165.125:55961
174.138.165.78:21502
174.138.165.74:8228
174.138.163.52:9357
174.138.163.52:8669
174.138.163.52:8109
171.5.182.158:8080
165.101.179.35:3125
160.19.19.7:8080
157.20.128.29:8080
148.224.58.34:8080
130.61.85.228:8888
116.12.46.243:9595
110.136.6.14:8080
103.189.249.133:1111
103.154.47.50:8080
103.105.54.184:3125
103.99.136.22:8080
103.61.16.92:8080
89.43.132.226:8080
79.106.229.115:8989
65.108.203.36:18080
64.176.6.165:13920
57.128.188.167:9028
45.198.20.153:3125
45.174.243.146:999
5.58.97.89:8080
174.138.171.166:26217
174.138.171.165:9481
174.138.171.158:62192
174.138.171.158:52785
174.138.165.218:8950
174.138.165.126:50627
174.138.165.122:9358
103.147.35.27:3128
102.0.17.74:8080
89.43.132.19:8080
206.206.126.177:2412
197.164.20.178:1981
191.195.125.167:8080
185.130.214.197:3128
185.97.200.14:1080
182.52.100.102:8080
174.138.171.165:22286
174.138.171.157:8254
174.138.171.154:51747
174.138.165.253:62740
174.138.165.253:20360
174.138.165.250:55202
174.138.165.250:20136
174.138.165.219:22476
174.138.165.214:8677
174.138.165.213:34707
174.138.165.213:31140
174.138.165.210:33548
174.138.165.210:26586
174.138.165.210:26280
174.138.165.210:23523
174.138.165.206:21269
174.138.165.204:54475
174.138.165.189:62783
174.138.165.180:30764
174.138.165.133:56650
174.138.165.133:52897
174.138.165.133:50172
174.138.165.131:63543
174.138.165.131:57531
174.138.165.131:51200
174.138.165.131:39323
174.138.165.131:36027
174.138.165.131:35881
174.138.165.131:35672
174.138.165.131:32506
174.138.165.131:30978
174.138.165.131:30527
174.138.165.131:28785
174.138.165.131:28440
174.138.165.131:26078
174.138.165.131:23965
174.138.165.131:23603
174.138.165.131:20066
174.138.165.130:23722
174.138.165.90:30212
174.138.165.90:24603
174.138.165.90:21681
174.138.165.90:20693
174.138.165.75:22070
174.138.165.75:8220
174.138.163.52:9483
174.138.163.52:9373
174.138.163.52:9239
174.138.163.52:9067
174.138.163.52:8681
174.138.163.52:8092
157.15.40.251:7777
155.212.167.165:8118
131.222.251.43:8080
131.153.163.164:8001
128.90.136.126:3128
125.25.223.240:8080
112.208.230.84:8081
103.199.117.43:8080
103.194.46.42:8082
103.172.121.61:7778
103.171.255.109:8080
103.156.17.235:8818
103.126.86.98:7777
103.106.219.172:8081
103.13.235.66:3125
91.176.4.2:8888
89.43.133.145:8080
80.92.204.47:1081
38.250.126.225:999
38.76.191.133:1080
174.138.171.155:39321
174.138.165.130:8765
161.248.191.115:8080
118.67.219.130:8080
103.167.169.139:8181
103.158.11.209:32650
103.134.242.161:8080
217.29.209.22:8865
204.157.251.234:999
203.175.103.11:3125
203.29.26.63:8080
190.103.16.78:999
185.200.36.108:8080
180.191.232.48:5050
179.1.13.52:999
177.234.244.210:999
174.138.171.164:8254
174.138.171.156:63697
174.138.171.156:57790
174.138.171.154:20528
174.138.171.154:9182
174.138.165.186:20028
157.20.207.51:1111
131.222.251.246:8080
131.222.251.50:8080
112.65.132.181:3128
103.175.240.71:1080
103.173.138.153:3125
103.153.247.110:8080
103.97.140.71:8080
49.49.89.247:8888
8.243.163.39:999
223.205.96.100:8080
209.250.253.81:443
203.160.174.82:8091
202.154.19.11:8082
200.110.173.240:999
200.106.124.193:3128
196.206.45.90:1221
196.206.44.202:1221
196.206.42.193:1221
196.206.42.185:1221
196.206.41.83:1221
196.206.34.107:1221
196.65.241.50:1221
196.65.235.246:1221
195.58.48.148:1080
194.59.247.34:10808
190.121.135.9:8080
185.200.38.115:8080
184.82.163.15:8080
182.160.114.106:12331
180.191.233.18:5050
178.208.187.96:8090
176.117.105.246:8080
174.138.171.165:58190
174.138.171.165:33159
174.138.171.163:22015
174.138.171.163:8062
174.138.165.253:54270
174.138.165.218:36692
174.138.165.218:30504
174.138.165.218:8252
174.138.165.214:25128
174.138.165.213:54394
174.138.165.213:32285
174.138.165.212:25217
174.138.165.210:54279
174.138.165.210:30685
174.138.165.210:30077
174.138.165.210:20002
174.138.165.210:8250
174.138.165.206:53692
174.138.165.204:23170
174.138.165.130:54428
174.138.165.122:20037
174.138.165.91:24852
174.138.165.90:24143
174.138.165.78:33698
174.138.165.78:20258
174.138.165.75:8104
174.138.163.52:9230
174.138.163.52:8687
174.138.163.52:8550
174.138.163.52:8061
168.110.52.228:3128
160.179.227.40:1221
160.22.198.19:8082
160.22.197.157:3125
160.22.60.115:8080
160.19.19.100:8080
160.19.16.101:8181
158.160.215.167:8126
152.32.132.190:7890
141.253.109.31:3128
137.59.47.73:3128
131.222.252.102:8080
131.222.247.70:8080
131.153.163.166:8251
131.153.163.164:35899
131.153.163.163:8254
125.160.213.245:8080
119.82.242.6:8080
119.18.146.65:10001
112.201.220.47:8082
112.78.32.50:8080
110.232.85.86:6060
110.136.95.15:8080
106.75.250.161:7890
106.10.55.212:1121
103.250.128.16:8082
103.247.23.228:8080
103.247.23.120:1111
103.214.251.53:8080
103.194.47.53:8082
103.178.194.95:8181
103.176.96.22:8080
103.174.237.190:3125
103.174.131.187:3128
103.174.131.169:3128
103.165.157.153:3125
103.159.194.169:8085
103.151.227.134:3125
103.149.228.249:3125
103.147.246.138:1080
103.145.34.112:1111
103.125.18.25:8080
103.109.173.174:80
103.106.219.215:1111
103.106.219.107:8081
103.81.64.82:8080
102.129.170.224:37234
101.32.243.189:80
94.241.169.176:1080
94.102.193.91:8080
80.82.55.71:80
64.181.240.152:3128
49.156.22.42:8082
49.48.50.244:8080
45.59.122.132:80
38.156.72.45:8080
37.187.109.70:10111
13.222.54.120:1080
8.219.97.248:80
222.129.141.73:9000
213.131.85.26:1976
195.133.44.205:7777
180.211.93.108:8080
180.211.93.105:8080
179.228.168.247:8085
179.1.113.113:999
178.130.41.157:7890
176.120.107.200:8080
174.138.171.165:46400
174.138.171.165:30296
174.138.171.163:8220
174.138.170.62:8229
174.138.170.62:8109
174.138.170.62:8101
174.138.170.60:30414
174.138.170.60:30150
174.138.170.60:20279
174.138.165.219:35863
174.138.165.218:21029
174.138.165.214:28415
174.138.165.214:20017
174.138.165.213:38152
174.138.165.212:21334
174.138.165.210:35868
174.138.165.210:32045
174.138.165.189:29064
174.138.165.188:28805
174.138.165.188:23360
174.138.165.187:22309
174.138.165.178:30364
174.138.165.178:21474
174.138.165.126:24284
174.138.165.123:8220
174.138.165.78:22001
174.138.165.76:38806
174.138.165.74:8251
174.138.163.52:9253
174.138.163.52:9238
174.138.163.52:8789
174.138.163.52:8778
174.138.163.52:8059
168.205.255.238:80
165.99.56.253:3125
163.227.135.146:8080
160.19.18.204:8080
159.89.172.54:8888
159.75.148.104:7890
158.160.83.90:3128
157.20.253.17:3128
157.15.116.26:8082
157.10.179.125:3125
157.10.90.102:3125
155.212.164.117:3128
139.135.65.178:8082
131.222.249.147:8080
131.222.249.133:8080
131.153.163.166:56338
131.153.163.166:39254
131.153.163.166:34055
131.153.163.166:30633
131.153.163.166:22839
131.153.163.164:56291
131.153.163.164:55874
131.153.163.164:54992
131.153.163.164:38352
131.153.163.164:32926
131.153.163.164:31115
131.153.163.164:25580
131.153.163.164:24038
131.153.163.164:20190
131.153.163.163:34280
131.153.163.163:20870
131.153.163.162:51881
131.153.163.162:33226
131.153.163.28:56316
131.153.163.28:51242
131.153.163.28:37540
131.153.163.28:34674
131.153.163.28:34219
131.153.163.28:31772
131.153.163.28:31253
123.56.28.165:7890
121.204.140.3:8081
120.132.52.172:8888
120.28.218.15:8082
113.53.3.138:8081
113.11.179.39:8080
110.136.5.249:8080
103.228.236.43:8080
103.204.210.208:8080
103.199.117.117:8080
103.191.72.10:8082
103.176.97.112:8082
103.176.97.57:8082
103.161.130.157:8080
103.154.77.205:1111
103.130.63.6:1080
103.125.212.26:8080
103.125.117.3:3125
103.124.137.78:8080
103.93.93.122:8081
103.53.79.198:8080
103.39.65.212:7890
103.18.76.254:3125
102.129.170.247:37234
102.129.170.134:37234
102.0.20.110:8080
95.70.235.241:8080
92.53.76.123:8080
89.43.132.91:8080
86.104.72.220:1081
81.30.156.63:8080
58.69.182.53:8085
49.156.20.60:8080
49.48.138.95:8080
45.239.48.98:999
45.229.17.74:999
42.96.16.158:1311
38.191.219.85:999
38.52.148.18:3125
197.164.101.13:1976
186.148.184.18:999
177.234.217.85:999
176.88.166.219:8080
174.138.171.156:20452
174.138.165.252:50398
174.138.165.252:21444
174.138.165.252:20056
174.138.165.252:8220
174.138.165.219:37798
174.138.165.219:33475
174.138.165.213:57277
174.138.165.179:54704
174.138.165.178:8230
174.138.165.133:9235
174.138.165.130:58195
174.138.165.130:57497
174.138.165.130:39902
174.138.165.130:36528
174.138.165.130:24834
174.138.165.130:24422
174.138.165.130:22472
174.138.165.130:22363
174.138.165.130:20830
174.138.165.130:20049
174.138.165.126:53080
174.138.165.126:51964
174.138.165.126:22818
174.138.165.126:20238
174.138.165.125:30354
174.138.165.91:37037
174.138.163.52:8889
174.138.163.52:8729
160.187.174.121:8080
160.187.174.114:8080
131.153.163.166:38374
131.153.163.166:35683
131.153.163.166:21711
131.153.163.166:8001
131.153.163.164:50856
131.153.163.164:23367
131.153.163.28:62342
131.153.163.28:55718
131.153.163.28:37869
131.153.163.28:35831
131.153.163.28:32955
131.153.163.28:27380
131.153.163.28:22003
131.153.163.26:36444
131.153.163.26:20240
103.203.233.90:3125
103.172.44.14:8080
103.168.44.101:8080
103.93.93.142:3125
102.0.30.80:8080
49.156.22.194:8082
45.174.243.142:999
31.132.151.158:8080
24.152.58.158:999
5.102.109.41:999
200.57.28.140:999
188.225.37.219:3128
188.190.177.47:8989
188.132.150.253:8080
174.138.171.165:22798
174.138.171.164:8790
174.138.171.156:9343
174.138.165.220:21870
174.138.165.220:8013
174.138.165.219:32874
174.138.165.210:31382
174.138.165.204:20473
174.138.165.204:20181
174.138.165.130:58257
174.138.165.130:56176
174.138.165.130:54086
174.138.165.130:52376
174.138.165.130:50547
174.138.165.130:50513
174.138.165.130:50437
174.138.165.130:50127
174.138.165.130:38787
174.138.165.130:37345
174.138.165.130:37338
174.138.165.130:36581
174.138.165.130:36517
174.138.165.130:35553
174.138.165.130:33019
174.138.165.130:28787
174.138.165.130:28551
174.138.165.130:27849
174.138.165.130:26792
174.138.165.130:24757
174.138.165.130:24322
174.138.165.130:23702
174.138.165.130:23103
174.138.165.130:22220
174.138.165.130:21886
174.138.165.130:21312
174.138.165.130:20638
174.138.165.130:9399
174.138.165.130:9061
174.138.165.130:8768
174.138.165.130:8002
174.138.165.126:55611
174.138.165.126:39785
174.138.165.126:29710
174.138.165.126:29655
174.138.165.126:28721
174.138.165.126:24497
174.138.165.126:23873
174.138.165.122:53199
174.138.165.122:52546
174.138.165.122:8220
171.97.35.143:8081
160.179.227.13:1221
157.66.57.98:8080
157.20.208.151:8080
131.153.163.166:38023
131.153.163.166:37105
131.153.163.166:26776
131.153.163.164:57123
131.153.163.164:30690
131.153.163.164:26874
123.20.13.201:10007
120.28.216.197:8082
119.134.169.36:7890
116.254.118.180:80
109.224.242.209:8080
109.194.17.191:8282
103.231.236.202:8182
103.193.126.150:8888
103.176.97.118:8082
103.170.22.44:8080
103.158.242.58:83
103.155.199.71:8090
103.149.42.246:3125
103.138.123.196:8090
103.109.1.38:8080
103.16.118.78:8070
102.129.170.53:37234
78.109.34.192:8080
69.75.140.157:8080
45.173.12.140:1994
38.224.231.81:999
223.206.206.187:8080
185.191.106.0:8081
181.78.208.227:999
174.138.171.164:8949
174.138.165.250:36647
174.138.165.219:8072
174.138.165.218:56074
174.138.165.210:8170
174.138.165.179:50070
174.138.165.179:38121
174.138.165.131:51568
174.138.165.126:52943
174.138.165.75:35869
174.138.165.74:20167
174.138.163.52:8782
149.50.231.161:8080
131.222.251.194:8080
131.222.247.55:8080
131.153.163.164:27145
131.153.163.164:23023
131.153.163.162:20193
131.153.163.28:56102
131.153.163.28:27253
131.153.163.28:26258
131.153.163.28:23069
131.153.163.26:58252
131.153.163.26:25003
103.255.146.238:8080
103.204.46.130:8090
103.178.176.14:8080
103.174.122.88:8080
103.153.190.43:8080
103.134.245.9:3172
103.122.64.163:8080
103.120.76.34:8085
103.22.99.137:3125
89.43.134.41:8080
89.43.133.151:8080
47.79.20.5:8888
45.190.76.120:999
185.234.66.82:1081
184.82.166.230:8080
181.209.96.157:999
180.94.23.27:8080
174.138.171.165:27835
174.138.165.253:21482
174.138.165.252:53484
174.138.165.219:55758
174.138.165.219:38557
174.138.165.218:37009
174.138.165.218:36593
174.138.165.218:34518
174.138.165.213:54607
174.138.165.213:29464
174.138.165.210:8230
174.138.165.204:53559
174.138.165.204:23332
174.138.165.202:21503
174.138.165.188:30709
174.138.165.182:31902
174.138.165.180:50130
174.138.165.179:57655
174.138.165.133:27706
174.138.165.130:34471
174.138.165.130:33316
174.138.165.126:56883
174.138.165.126:53719
174.138.165.126:52961
174.138.165.126:52296
174.138.165.126:50242
174.138.165.126:38595
174.138.165.126:36761
174.138.165.126:36372
174.138.165.126:29898
174.138.165.126:29395
174.138.165.126:28968
174.138.165.126:28523
174.138.165.126:28492
174.138.165.126:26251
174.138.165.126:26169
174.138.165.126:25881
174.138.165.126:25747
174.138.165.126:25635
174.138.165.126:25382
174.138.165.126:23957
174.138.165.126:23725
174.138.165.126:22237
174.138.165.126:21515
174.138.165.126:20884
174.138.165.126:20866
174.138.165.126:9881
174.138.165.126:9445
174.138.165.125:63691
174.138.165.125:28350
174.138.165.125:27166
174.138.165.125:26454
174.138.165.125:25572
174.138.165.125:24991
174.138.165.125:24134
174.138.165.125:23689
174.138.165.125:23268
174.138.165.125:22980
174.138.165.125:8125
174.138.165.122:63348
174.138.165.122:56746
174.138.165.122:52513
174.138.165.122:52384
174.138.165.122:51315
174.138.165.122:51099
174.138.165.122:50372
174.138.165.122:39754
174.138.165.122:38806
174.138.165.122:36705
174.138.165.122:35948
174.138.165.122:32627
174.138.165.122:30329
174.138.165.122:29950
174.138.165.122:29479
174.138.165.122:28454
174.138.165.122:27782
174.138.165.122:26146
174.138.165.122:25883
174.138.165.122:25647
174.138.165.122:24897
174.138.165.122:24485
174.138.165.122:24354
174.138.165.122:23246
174.138.165.122:22991
174.138.165.122:22791
174.138.165.122:22414
174.138.165.122:21750
174.138.165.122:20870
174.138.165.122:20754
174.138.165.122:20732
174.138.165.122:20720
174.138.165.122:20595
174.138.165.122:20363
174.138.165.122:9894
174.138.165.122:9819
174.138.165.122:8893
174.138.165.122:8792
174.138.165.74:53451
174.138.163.52:9182
174.138.163.52:8790
174.138.163.52:8713
174.138.163.52:8709
174.138.162.234:37234
160.191.192.45:8090
154.27.196.56:999
131.153.163.166:30604
131.153.163.166:24033
131.153.163.166:23543
131.153.163.164:57712
131.153.163.164:55130
131.153.163.164:27590
131.153.163.163:21619
131.153.163.28:63735
131.153.163.28:50257
131.153.163.28:31485
131.153.163.26:50711
131.153.163.26:39012
131.153.163.26:37161
131.153.163.26:36819
131.153.163.26:36514
131.153.163.26:34615
131.153.163.26:31676
131.153.163.26:20098
103.234.35.133:3128
103.193.144.1:8080
103.188.173.101:1080
103.180.126.114:8080
103.153.190.49:3128
103.147.134.133:3125
103.122.64.232:8080
103.99.27.178:8082
103.18.78.35:8080
89.43.135.41:8080
174.138.165.253:23079
174.138.165.214:38815
174.138.165.210:20533
174.138.165.202:20916
174.138.165.180:22413
174.138.165.125:29889
174.138.165.125:29172
174.138.165.125:28903
174.138.165.125:28636
174.138.165.125:28084
174.138.165.125:28069
174.138.165.125:27627
174.138.165.125:26970
174.138.165.125:24563
174.138.165.125:23979
174.138.165.125:22677
174.138.165.125:21726
174.138.165.94:33888
174.138.165.76:52885
174.138.165.75:35999
174.138.163.52:8930
171.236.200.73:80
165.101.231.145:8080
163.223.116.85:8080
154.179.194.148:8080
147.45.76.207:3128
140.227.61.201:3128
131.153.163.166:54263
131.153.163.166:36816
131.153.163.166:33389
131.153.163.166:32652
131.153.163.166:25573
131.153.163.166:24514
131.153.163.166:20205
131.153.163.164:31762
131.153.163.164:20101
131.153.163.28:51635
131.153.163.28:30985
131.153.163.26:55143
61.19.145.66:8080
43.252.106.66:8080
223.205.79.89:8080
223.205.76.208:8080
223.204.112.53:8080
223.204.49.174:8080
223.204.12.205:8080
218.108.131.186:17890
217.77.102.18:3128
213.24.238.111:3128
212.237.219.141:3128
212.224.88.212:443
212.175.88.213:8080
202.165.94.170:8082
196.206.44.184:1221
196.206.43.42:1221
196.65.236.18:1221
195.123.221.46:8081
195.19.217.200:3128
194.190.214.166:8080
194.67.116.149:10808
194.58.57.116:3128
194.58.42.190:3128
190.94.244.30:8080
187.62.65.4:8080
185.225.43.43:8080
184.82.170.216:8080
183.239.47.36:7890
182.253.162.184:8090
182.253.151.34:3128
182.52.66.162:8080
180.194.114.216:8082
180.191.235.152:8082
180.191.52.90:5050
180.191.0.171:8082
180.172.69.86:8118
179.189.126.46:8080
179.43.159.98:1080
178.207.15.61:3128
176.117.104.178:8080
176.98.185.178:1080
175.145.253.245:8081
174.138.171.166:29238
174.138.171.165:28815
174.138.170.62:8236
174.138.170.62:8012
174.138.170.60:31603
174.138.170.60:31117
174.138.170.60:30371
174.138.170.60:20491
174.138.170.60:8142
174.138.170.60:8032
174.138.170.60:8019
174.138.165.254:37341
174.138.165.219:35592
174.138.165.218:22088
174.138.165.213:31902
174.138.165.210:31340
174.138.165.210:30651
174.138.165.178:9285
174.138.165.133:55578
174.138.165.130:46767
174.138.165.130:8072
174.138.165.125:55845
174.138.165.125:54021
174.138.165.125:39805
174.138.165.125:35957
174.138.165.125:28174
174.138.165.125:26979
174.138.165.125:25234
174.138.165.125:25167
174.138.165.125:23589
174.138.165.125:22288
174.138.165.125:21871
174.138.165.125:9862
174.138.165.122:63739
174.138.165.122:63652
174.138.165.122:58198
174.138.165.122:56946
174.138.165.122:56943
174.138.165.122:56664
174.138.165.122:55939
174.138.165.122:55544
174.138.165.122:54736
174.138.165.122:54675
174.138.165.122:54106
174.138.165.122:52727
174.138.165.122:52698
174.138.165.122:51557
174.138.165.122:51276
174.138.165.122:50896
174.138.165.122:39890
174.138.165.122:39796
174.138.165.122:37265
174.138.165.122:36332
174.138.165.122:35935
174.138.165.122:34322
174.138.165.122:32996
174.138.165.122:32152
174.138.165.122:31273
174.138.165.122:30211
174.138.165.122:30143
174.138.165.122:30070
174.138.165.122:29791
174.138.165.122:28833
174.138.165.122:28266
174.138.165.122:27568
174.138.165.122:26482
174.138.165.122:26341
174.138.165.122:26190
174.138.165.122:25197
174.138.165.122:23812
174.138.165.122:23369
174.138.165.122:23311
174.138.165.122:21377
174.138.165.122:20406
174.138.165.122:20197
174.138.165.122:9069
174.138.165.122:8908
174.138.165.75:40856
174.138.165.75:40854
174.138.163.52:9455
174.138.163.52:9436
174.138.163.52:9310
174.138.163.52:9254
174.138.163.52:9251
174.138.163.52:9227
174.138.163.52:8950
174.138.163.52:8949
174.138.163.52:8800
174.138.163.52:8759
174.138.163.52:8252
174.138.163.52:8178
174.138.163.52:8016
172.245.84.89:7890
172.245.57.202:8085
171.43.64.87:7890
171.7.97.155:8080
171.6.212.132:8080
171.6.106.249:8080
171.5.130.83:8080
170.106.65.199:3128
168.138.109.191:3128
165.99.250.180:8082
165.99.239.90:3125
164.92.238.42:8888
163.227.183.14:8085
163.223.150.82:8080
161.248.188.150:3128
161.248.188.66:3128
161.35.235.84:3128
160.250.73.138:8082
160.179.247.161:1221
160.179.247.125:1221
160.179.247.42:1221
160.179.246.88:1221
160.179.244.165:1221
160.179.244.92:1221
160.179.244.41:1221
160.179.244.1:1221
160.179.242.247:1221
160.179.242.198:1221
160.179.241.229:1221
160.179.241.174:1221
160.179.241.137:1221
160.179.241.5:1221
160.179.240.159:1221
160.179.240.108:1221
160.179.240.69:1221
160.179.240.38:1221
160.179.239.142:1221
160.179.238.136:1221
160.179.237.208:1221
160.179.236.58:1221
160.179.236.45:1221
160.179.236.43:1221
160.179.236.28:1221
160.179.236.9:1221
160.179.235.79:1221
160.179.233.148:1221
160.179.232.28:1221
160.179.231.232:1221
160.179.231.123:1221
160.179.231.86:1221
160.179.231.31:1221
160.179.231.7:1221
160.179.230.162:1221
160.179.230.160:1221
160.179.230.72:1221
160.179.229.163:1221
160.179.229.154:1221
160.179.229.131:1221
160.179.229.120:1221
160.179.229.116:1221
160.179.229.86:1221
160.179.228.250:1221
160.179.228.177:1221
160.179.228.89:1221
160.179.228.83:1221
160.179.227.224:1221
160.179.227.141:1221
160.179.227.126:1221
160.179.227.60:1221
160.179.226.210:1221
160.179.226.192:1221
160.179.226.151:1221
160.179.226.109:1221
160.179.226.80:1221
160.179.225.219:1221
160.179.225.103:1221
160.179.225.92:1221
160.179.225.30:1221
160.179.225.20:1221
160.179.224.126:1221
160.179.224.122:1221
160.22.223.15:1111
160.22.134.63:1111
160.20.38.49:3125
160.19.18.127:8181
159.65.151.121:3128
158.160.215.167:8124
157.245.143.65:7890
157.66.3.42:1111
156.238.225.58:7890
155.212.217.19:8118
154.160.53.2:8888
152.70.198.2:1080
152.69.208.104:1080
152.53.118.18:8888
150.241.106.113:1080
148.230.4.241:999
147.45.77.6:3128
146.56.133.63:1080
144.172.106.104:3128
144.31.201.58:10808
144.31.148.42:8080
144.31.119.190:10808
144.31.117.3:10808
144.31.68.246:3128
143.20.185.82:3128
139.180.196.38:10808
139.135.79.218:8082
139.135.77.166:8085
138.2.156.101:3128
138.2.94.85:7890
134.236.29.139:8080
134.236.10.243:8080
131.153.163.164:37232
131.153.163.164:21899
131.153.163.26:54527
130.94.69.16:7890
129.159.239.33:3128
129.150.55.126:8080
126.209.13.2:8085
125.160.125.248:8082
125.26.20.62:8080
125.24.186.162:8080
124.222.86.149:5678
124.217.78.74:8081
124.217.5.100:5050
124.217.0.192:5050
124.122.105.216:8081
124.122.2.129:8080
124.121.177.138:8080
124.121.122.38:8080
124.83.111.211:8081
124.83.105.164:8082
124.83.98.114:8085
124.16.107.55:7890
123.139.36.47:8118
123.112.243.183:9000
122.234.89.144:7890
122.54.177.124:8082
121.29.196.49:7890
120.238.66.126:7890
120.50.18.58:5555
120.28.138.1:8081
119.134.224.151:7890
119.134.178.251:7890
119.95.173.138:8082
119.28.51.157:3128
116.68.160.158:1111
115.231.181.40:8128
115.147.61.241:8082
115.147.53.238:8082
114.130.92.61:8090
113.192.2.249:8090
113.160.132.26:8080
112.211.33.234:8082
112.209.55.62:8082
112.208.172.90:8081
112.204.108.42:8082
112.203.202.94:8082
112.202.237.119:8082
112.201.191.123:8080
112.198.132.34:8082
112.5.33.40:7890
111.230.27.213:3128
110.136.49.238:8080
110.76.145.118:1111
110.76.145.114:1111
110.76.145.111:1111
110.42.49.207:8888
109.120.185.119:1080
109.71.246.44:8888
109.62.214.58:8080
107.174.218.124:7890
107.172.20.143:1080
106.75.37.246:7890
106.75.18.244:7890
105.214.17.21:8090
104.251.180.167:8888
104.168.153.19:3128
104.161.23.122:5072
104.161.23.122:5030
104.161.23.122:5021
104.161.23.122:5019
104.161.23.122:5011
104.161.23.122:5009
104.131.163.228:1080
103.236.88.246:7890
103.235.67.158:8082
103.229.124.56:3128
103.217.98.169:8090
103.204.209.248:8090
103.194.46.25:8082
103.188.173.16:8082
103.177.8.133:1111
103.176.97.211:8082
103.176.97.204:8082
103.176.97.74:8082
103.176.97.35:8082
103.176.96.228:8082
103.176.96.218:8082
103.176.96.158:8082
103.176.96.51:8082
103.176.96.32:8082
103.175.238.206:8082
103.175.236.138:8082
103.171.183.148:7777
103.169.255.205:8080
103.168.91.114:3128
103.168.91.111:3128
103.167.156.90:8085
103.167.61.162:3128
103.166.158.239:1111
103.166.33.89:3125
103.165.151.19:1111
103.163.132.178:3128
103.162.221.164:3125
103.156.219.118:8080
103.156.16.205:8818
103.154.77.245:1111
103.154.77.46:1111
103.154.77.36:1111
103.154.77.33:1111
103.154.77.22:1111
103.153.246.78:8090
103.147.152.12:1080
103.147.134.117:8082
103.147.134.114:8082
103.145.34.65:8080
103.130.63.15:1080
103.118.224.19:5678
103.103.115.11:3125
103.80.214.243:1111
103.76.53.10:7890
103.75.198.118:8080
103.56.207.38:3125
103.51.205.100:1080
103.44.19.228:1111
103.44.11.66:1111
103.41.200.4:1111
103.39.65.241:7890
103.24.213.196:8082
103.15.214.120:8080
103.4.76.96:1111
102.129.170.166:37234
102.129.170.129:37234
102.129.170.109:37234
102.129.170.99:37234
101.255.209.181:1111
101.255.144.204:8085
101.109.225.240:8080
100.24.27.175:1080
95.217.103.18:4567
93.183.82.231:1080
89.43.132.81:8085
84.47.150.125:1080
82.114.228.67:1080
82.67.114.12:8888
80.242.56.181:3128
64.188.31.14:10808
62.210.201.210:3128
62.171.139.75:3128
58.69.233.18:5050
58.69.165.196:5050
57.128.188.167:9276
57.128.188.167:9221
57.128.188.167:9165
57.128.188.167:9151
57.128.188.167:9145
54.155.127.16:8888
52.67.117.187:3128
51.250.41.136:1080
49.151.189.147:8082
49.151.187.152:8082
49.151.186.222:8082
49.151.185.44:8082
49.149.181.193:8082
49.146.247.166:8082
49.146.63.102:8082
49.144.25.216:8082
49.144.23.145:8082
49.144.19.102:8082
49.144.17.54:8082
49.49.11.109:8080
49.48.64.112:8080
49.48.43.21:8080
47.243.92.199:3128
47.238.233.216:8888
47.91.104.88:3128
47.91.65.23:3128
47.89.184.18:3128
45.146.243.133:1080
43.251.205.146:8080
43.200.174.49:3128
43.167.210.174:3128
43.153.153.8:3128
38.180.106.188:3128
38.76.190.38:1080
36.95.102.87:8080
36.83.133.73:8090
31.133.32.102:3128
20.164.75.153:8080
15.229.6.99:1080
15.228.234.8:1080
15.228.228.95:1080
15.228.200.172:1080
15.228.192.118:1080
15.228.177.194:1080
15.228.121.167:1080
14.143.222.113:57748
14.143.222.113:57738
14.143.222.113:26702
14.143.222.113:26701
14.143.222.113:10184
8.213.151.128:3128
8.212.168.222:8080
8.212.167.186:8080
8.209.255.13:3128
5.252.33.13:2025
3.101.133.120:80
2.27.54.167:8082
1.231.81.166:3128
1.180.87.146:22300
195.142.250.40:8080
185.225.42.51:8080
179.1.48.48:8080
174.138.171.165:22146
174.138.171.164:54252
174.138.171.158:8827
174.138.165.250:34242
174.138.165.250:30079
174.138.165.218:36124
174.138.165.218:21412
174.138.165.212:26682
174.138.165.210:56261
174.138.165.202:20343
174.138.165.180:20649
174.138.165.179:59801
174.138.165.178:54213
174.138.165.178:33481
174.138.165.122:24407
174.138.165.91:20773
174.138.165.91:8001
174.138.165.76:22506
174.138.163.52:9952
174.138.163.52:9377
174.138.163.52:9279
174.138.163.52:9274
174.138.163.52:9057
174.138.163.52:8947
174.138.163.52:8938
174.138.163.52:8926
174.138.163.52:8867
174.138.163.52:8791
131.222.247.88:8080
131.153.163.163:57004
131.153.163.28:54758
131.153.163.28:50928
131.153.163.28:38346
131.153.163.26:56126
131.153.163.26:31754
131.153.163.26:31499
103.186.62.61:8080
103.160.205.51:8080
102.129.170.227:37234
45.225.204.11:999
204.157.251.178:999
203.8.223.254:3000
202.47.185.162:8080
200.69.83.203:999
181.188.255.99:999
181.78.240.121:999
180.191.59.251:8081
176.235.182.72:8080
176.115.146.232:8080
176.88.166.162:8080
174.138.165.210:20764
174.138.165.189:26935
174.138.165.188:26067
174.138.165.187:31197
174.138.165.187:25536
174.138.165.133:31224
174.138.165.130:32813
174.138.165.125:38370
174.138.165.94:34311
174.138.165.90:39012
174.138.165.77:38045
174.138.165.75:20110
164.138.205.232:8080
163.223.78.69:8080
163.61.55.243:8081
157.10.184.115:8080
154.27.196.13:999
149.86.144.38:8080
143.47.180.39:7890
138.99.176.139:999
138.59.11.209:999
131.222.251.107:8080
131.222.251.103:8080
131.222.210.168:8080
131.153.163.163:33973
131.153.163.28:33157
131.153.163.28:30012
131.153.163.28:8789
131.153.163.26:29167
103.185.110.44:8080
103.174.123.4:8090
103.155.166.225:8181
103.144.146.2:8080
103.124.138.149:8080
103.120.221.129:8083
103.94.10.254:8080
103.76.151.129:8181
103.73.193.28:8080
103.31.235.250:3125
103.19.58.134:8080
95.214.123.76:8080
89.43.133.165:8080
79.106.108.147:8079
50.210.162.140:8080
49.156.44.10:8080
45.229.17.17:999
45.126.250.34:8080
190.93.179.1:999
190.60.61.169:8080
188.226.89.87:8080
188.132.222.154:8080
181.119.64.21:999
180.253.179.154:8080
179.1.146.23:999
177.93.33.55:999
174.138.171.165:51802
174.138.165.250:33633
174.138.165.218:56052
174.138.165.218:20762
174.138.165.213:34762
174.138.165.212:28717
174.138.165.212:9230
174.138.165.204:55656
174.138.165.204:37290
103.13.235.30:3125
102.69.236.152:443
91.217.81.131:1080
82.115.60.51:80
58.136.87.224:8080
51.159.28.39:80
43.245.249.22:7878
38.49.143.218:999
38.23.34.11:40003
31.131.248.48:3129
5.181.178.111:8080
5.161.103.41:88
http
"""

_pl = threading.Lock()
_POOL = {}
_LASTBLK = [0.0]
_SAMPLES = [0]
_RECENT = deque(maxlen=25)
_WARNED = [0.0]

TAKEN_WORDS = ('already taken', 'already in use', 'already exists', 'already used', 'is taken',
               'not available', 'is unavailable', 'name is used', 'username is used',
               'email exists', 'is already registered', 'taken')
FREE_WORDS = ('not taken', 'is available', 'is free', 'not registered', 'does not exist')
BLOCK_WORDS = ('captcha', 'recaptcha', 'too many', 'rate limit', 'ratelimit', 'limit exceeded',
               'forbidden', 'blocked', 'access denied', 'cloudflare', 'try again', 'temporarily',
               'denied', 'robot', 'suspicious', 'just a moment', '<html', '<!doctype')


def _mk_route(url, free=False):
    return {'url': url, 'next': 0.0, 'fails': 0, 'ok': 0, 'bad': 0, 'cool': 0.0,
            'state': 'direct' if url is None else 'new', 'free': free}


def _seed_urls():
    scheme, out = 'http', []
    for raw in PROXY_SEED.splitlines():
        s = raw.strip()
        if not s:
            continue
        low = s.lower()
        if low in ('socks5', 'socks5h'):
            scheme = 'socks5h'
            continue
        if low in ('socks4', 'sock4', 'socks4a'):
            scheme = 'socks4a'
            continue
        if low in ('http', 'https'):
            scheme = 'http'
            continue
        out.append(s if '://' in s else f'{scheme}://{s}')
    return out


def _px_norm(p):
    p = (p or '').strip()
    if not p or p.startswith('#'):
        return None
    return p if '://' in p else 'http://' + p


def _px_mask(url):
    return 'direct' if not url else _re.sub(r'//[^@/]*@', '//***@', url)


def _px_test(url):
    try:
        r = requests.get('https://api.ipify.org', proxies={'http': url, 'https': url}, timeout=PROXY_TIMEOUT)
        return (r.text or '').strip() if r.status_code == 200 else None
    except Exception:
        return None


def _px_probe(url):
    ok = _px_test(url)
    with _pl:
        e = _POOL.get(url)
        if not e:
            return
        if ok:
            e['state'] = 'alive'
            e['fails'] = 0
            e['cool'] = 0.0
        elif e['state'] == 'new':
            e['state'] = 'dead'


def px_add(p, free=False):
    url = _px_norm(p)
    if not url:
        return False
    with _pl:
        if url in _POOL:
            return False
        _POOL[url] = _mk_route(url, free)
    threading.Thread(target=_px_probe, args=(url,), daemon=True).start()
    return True


def px_load():
    for p in _seed_urls():
        px_add(p)
    for p in PROXIES:
        px_add(p)
    try:
        with open(PROXY_FILE, encoding='utf-8') as f:
            for line in f:
                px_add(line)
    except Exception:
        pass
    with _pl:
        if 'direct' not in _POOL:
            _POOL['direct'] = _mk_route(None)


def px_check_all():
    with _pl:
        items = [u for u in _POOL if u != 'direct']
    if not items:
        return 0
    alive = 0
    with cf.ThreadPoolExecutor(80) as ex:
        futs = {ex.submit(_px_test, u): u for u in items}
        for f in cf.as_completed(futs):
            u = futs[f]
            ip = f.result()
            with _pl:
                e = _POOL.get(u)
                if not e:
                    continue
                if ip:
                    e['state'] = 'alive'
                    e['fails'] = 0
                    e['cool'] = 0.0
                    alive += 1
                else:
                    e['state'] = 'dead'
    print(f"{spy28}[i] proxy health check: {alive}/{len(items)} alive{reset}")
    return alive


def _px_pick(used=None, max_wait=15):
    ex = {id(x) for x in (used or [])}
    deadline = time.time() + max_wait
    while True:
        now_ = time.time()
        with _pl:
            everything = list(_POOL.values())
            ready = [e for e in everything if e['cool'] <= now_ and id(e) not in ex]
            cands = [e for e in ready if e['state'] == 'alive']
            if not cands:
                cands = [e for e in ready if e['state'] == 'new']
            if not cands and sum(1 for e in everything if e['state'] == 'alive') < PX_MIN_ALIVE:
                cands = [e for e in ready if e['state'] == 'direct']
            if cands:
                e = max(cands, key=lambda x: ((x['ok'] + 1) / (x['ok'] + x['bad'] + 2), -x['next']))
                start = max(now_, e['next'])
                e['next'] = start + MIN_GAP + random.uniform(0.05, 0.35) + min(e['fails'], 6) * 1.2
                return e, start
            if not everything:
                return None, 0
            wait = min(e['cool'] for e in everything) - now_
        if time.time() + min(max(wait, 0.4), 8) > deadline:
            return None, 0
        time.sleep(min(max(wait, 0.4), 8))


def _px_mark(e, verdict):
    with _pl:
        if verdict in ('taken', 'not_taken'):
            e['ok'] += 1
            e['fails'] = 0
            e['cool'] = 0.0
            if e['url']:
                e['state'] = 'alive'
            return
        e['bad'] += 1
        e['fails'] += 1
        if verdict == 'blocked':
            _LASTBLK[0] = time.time()
            e['cool'] = time.time() + min(20 * (2 ** (e['fails'] - 1)), 900)
        elif verdict == 'conn':
            e['cool'] = time.time() + min(90 * e['fails'], 3600)
            if e['fails'] >= 3 and e['url']:
                e['state'] = 'dead'
        else:
            if e['fails'] >= 4:
                e['cool'] = time.time() + 120
            if e['fails'] >= 6 and e['url']:
                e['state'] = 'dead'
        if e['free'] and e['ok'] == 0 and e['fails'] >= 3:
            _POOL.pop(e['url'], None)


def px_status():
    now_ = time.time()
    with _pl:
        es = list(_POOL.values())
    alive = sum(1 for e in es if e['state'] == 'alive')
    dead = sum(1 for e in es if e['state'] == 'dead')
    lines = [bq(f"{E('link')} {sc('Proxy pool')}"), "",
             row('ok', 'Alive', alive), row('err', 'Dead', dead),
             row('time', 'Pending', len(es) - alive - dead), SEP]
    for e in sorted([x for x in es if x['url']], key=lambda x: -(x['ok']))[:15]:
        st = f"{sc('cooling')} {int(e['cool'] - now_)}s" if e['cool'] > now_ else e['state']
        lines.append(f"{E('ok') if e['ok'] else E('time')} <code>{esc(_px_mask(e['url']))}</code> ➛ "
                     f"{e['ok']}✓ {e['bad']}✗ · {st}")
    if not [x for x in es if x['url']]:
        lines.append(sc('Empty.'))
    return "\n".join(lines)


def _px_worker():
    time.sleep(8)
    px_check_all()
    while True:
        time.sleep(PX_RECHECK)
        px_check_all()


def _free_proxy_worker():
    pat = _re.compile(r'^\d{1,3}(?:\.\d{1,3}){3}:\d{2,5}$')
    while True:
        try:
            found = set()
            for src in FREE_PROXY_SOURCES:
                try:
                    for ln in requests.get(src, timeout=20).text.splitlines()[:600]:
                        if pat.match(ln.strip()):
                            found.add(ln.strip())
                except Exception:
                    continue
            cands = random.sample(sorted(found), min(len(found), 150))
            with cf.ThreadPoolExecutor(40) as ex:
                good = [p for p in ex.map(lambda p: p if _px_test('http://' + p) else None, cands) if p]
            with _pl:
                have = sum(1 for e in _POOL.values() if e['free'])
            for p in good:
                if have >= FREE_PROXY_MAX:
                    break
                if px_add(p, free=True):
                    have += 1
        except Exception as ex:
            print(f"{spy28}[!] free proxy fetch: {ex}{reset}")
        time.sleep(1800)


def _hi2_dump(why, r, route=None):
    try:
        if os.path.exists(HI2_DEBUG) and os.path.getsize(HI2_DEBUG) > 2_000_000:
            os.replace(HI2_DEBUG, HI2_DEBUG + '.1')
        with open(HI2_DEBUG, 'a', encoding='utf-8') as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {why} "
                    f"via={_px_mask((route or {}).get('url'))} "
                    f"status={getattr(r, 'status_code', '?')} "
                    f"body={((getattr(r, 'text', '') or '')[:400])!r}\n")
    except Exception:
        pass


def _hi2_classify(r, prefix=''):
    code = r.status_code
    body = r.text or ''
    low = body.lower()
    if code in (403, 429) or code >= 500:
        return 'blocked'
    try:
        j = r.json()
    except Exception:
        j = None

    if isinstance(j, dict):
        for k in ('prefix', 'username', 'name', 'email'):
            v = j.get(k)
            if isinstance(v, str) and v:
                got = v.split('@')[0].lower().strip()
                if got and prefix and got != prefix.lower().strip():
                    return 'unknown'
        if isinstance(j.get('available'), bool):
            return 'not_taken' if j['available'] else 'taken'
        for k in ('taken', 'exists', 'registered', 'used'):
            if isinstance(j.get(k), bool):
                return 'taken' if j[k] else 'not_taken'
        err = j.get('error')
        if isinstance(err, bool):
            return 'taken' if err else 'not_taken'
        if isinstance(err, str) and err.strip():
            e = err.lower()
            if any(w in e for w in TAKEN_WORDS):
                return 'taken'
            if any(w in e for w in FREE_WORDS):
                return 'not_taken'
            if any(w in e for w in ('captcha', 'token', 'too many', 'rate', 'limit')):
                return 'blocked'
            return 'unknown'
        if j.get('success') is False:
            return 'unknown'
        if j:
            return 'not_taken'
        return 'unknown'

    if any(w in low for w in ('already taken', 'already in use', 'already exists', 'is taken')):
        return 'taken'
    if any(w in low for w in BLOCK_WORDS):
        return 'blocked'
    return 'unknown'


def _hi2_once(prefix, domain, attempt, route):
    s = build_session(seed_cookies=(attempt % 2 == 0))
    if route and route.get('url'):
        s.proxies = {'http': route['url'], 'https': route['url']}
    try:
        token = solve_recaptcha_hi2(s)
        if not token:
            return 'blocked'
        headers = {'User-Agent': s.headers['User-Agent'],
                   'Accept': 'application/json, text/plain, */*',
                   'Accept-Language': 'en-US,en;q=0.5',
                   'Content-Type': 'application/x-www-form-urlencoded',
                   'X-Requested-With': 'XMLHttpRequest',
                   'Authorization': 'Basic bnVsbA==',
                   'Origin': 'https://hi2.in', 'Referer': 'https://hi2.in/'}
        r = s.post(HI2_URL, headers=headers,
                   data={'domain': domain, 'prefix': prefix, 'recaptcha': token}, timeout=15)
        v = _hi2_classify(r, prefix)
        if v in ('unknown', 'blocked'):
            _hi2_dump(v, r, route)
        elif v == 'not_taken' and _SAMPLES[0] < 5:
            _SAMPLES[0] += 1
            _hi2_dump('sample-free', r, route)
        return v
    except Exception:
        return 'conn'
    finally:
        try:
            s.close()
        except Exception:
            pass


def _note(v):
    _RECENT.append(1 if v == 'not_taken' else 0)
    if len(_RECENT) == 25 and sum(_RECENT) == 25 and time.time() - _WARNED[0] > 300:
        _WARNED[0] = time.time()
        print(f"{spy28}[!] last 25 checks were ALL 'free' - the reply format may have changed. "
              f"Check {HI2_DEBUG}{reset}")


def check_hi2_email(email):
    if '@' not in email:
        return 'unknown'
    prefix, domain = email.split('@', 1)
    prefix, domain = prefix.strip(), domain.strip().lower()
    if not prefix or not domain:
        return 'unknown'

    votes, used = [], []
    for attempt in range(MAX_TRIES):
        e, start = _px_pick(used)
        if e is None:
            break
        if start > time.time():
            time.sleep(start - time.time())
        v = _hi2_once(prefix, domain, attempt, e)
        used.append(e)
        _px_mark(e, v)
        if v in ('conn', 'blocked', 'unknown'):
            votes.append(v)
            continue

        if v == 'taken':
            votes.append('taken')
            if e['ok'] >= 1 and e['fails'] == 0:
                return 'taken'
            if len(votes) >= 2 and votes[-2] == 'taken':
                return 'taken'
            continue

        votes.append('not_taken')
        if not CONFIRM_FREE and e['ok'] >= 2 and e['fails'] == 0:
            return 'not_taken'
        for _ in range(2):
            e2, st2 = _px_pick(used)
            if e2 is None:
                break
            if st2 > time.time():
                time.sleep(st2 - time.time())
            v2 = _hi2_once(prefix, domain, attempt + 1, e2)
            used.append(e2)
            _px_mark(e2, v2)
            if v2 == 'taken':
                return 'taken'
            if v2 == 'not_taken':
                return 'not_taken'
        if len(votes) >= 2 and votes[-1] == 'not_taken' and votes[-2] == 'not_taken':
            return 'not_taken'
        time.sleep(0.3 + random.random() * 0.4)

    t = votes.count('taken')
    f = votes.count('not_taken')
    if t and not f:
        return 'taken'
    if f and not t:
        return 'not_taken'
    return 'unknown'


def _calibrate(chat, email):
    if '@' not in email:
        return send_message(chat, f"{E('warn')} {sc('Use name@hi2.in')}")
    p, d = email.split('@', 1)
    out = []
    for i in range(2):
        e, st = _px_pick()
        if e is None:
            break
        if st > time.time():
            time.sleep(st - time.time())
        s = build_session()
        if e.get('url'):
            s.proxies = {'http': e['url'], 'https': e['url']}
        tok = solve_recaptcha_hi2(s)
        if not tok:
            out.append('no captcha token')
            continue
        try:
            r = s.post(HI2_URL, timeout=15, headers={
                'User-Agent': s.headers['User-Agent'],
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept': 'application/json, text/plain, */*',
                'Authorization': 'Basic bnVsbA==',
                'Origin': 'https://hi2.in', 'Referer': 'https://hi2.in/'},
                data={'domain': d, 'prefix': p, 'recaptcha': tok})
            out.append(f"status={r.status_code} verdict={_hi2_classify(r, p)}\n{(r.text or '')[:350]}")
        except Exception as ex:
            out.append(f"conn error: {ex}")
    send_message(chat, "<b>Calibration</b>\n\n<code>" + esc("\n\n".join(out)) + "</code>")


px_load()
threading.Thread(target=_px_worker, daemon=True).start()
if AUTO_FREE_PROXIES:
    threading.Thread(target=_free_proxy_worker, daemon=True).start()
print(f"{spy28}[i] {len(_POOL)} routes queued, health check running in background{reset}")

run_bot()
