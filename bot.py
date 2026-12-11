import asyncio
import re
import sqlite3
import sys
from dataclasses import dataclass
from typing import Optional

from telebot import (
    custom_filters,
    TeleBot,
    types,
    util,
)
from telebot.apihelper import ApiException

# ============================================================
# Configuration
# ============================================================
ALLOWED = ("hi2.in", "telegmail.com")
MAILGEN = "https://mailgen-65ww.onrender.com/generate"
MAILGEN_KEY = "pdB8pTvpWIa2zKC1GAnWMWHuMN4P0-aX6cGCUycKUDk"
DOMAIN_ID = {"hi2.in": "1", "telegmail.com": "2"}

EMAIL_RE = re.compile(r"[a-z0-9][a-z0-9._%+\-]{0,63}@(hi2\.in|telegmail\.com)$", re.I)

FREE_SIGNALS = (
    "does not exist", "does not exists", "not exist",
    "deleted his telegram", "deleted their telegram",
    "no such user", "unknown user",
)
TAKEN_SIGNALS = (
    "blocked by the fakemail user", "blocked by user", "address blocked",
    "already exists", "already taken", "mailbox exists",
)

DB_PATH = "fakemail_checks.db"

BOT_TOKEN = "9122511489:AAEBDlnpHM5nyd3hGUSB_xufKAM_WZ5GVNE"  # <<<--- Set your bot token here


# ============================================================
# Store (SQLite)
# ============================================================
class Store:
    def __init__(self, path: str):
        self.lock = asyncio.Lock()
        self.con = sqlite3.connect(path, check_same_thread=False)
        self.con.execute(
            "CREATE TABLE IF NOT EXISTS checks("
            "email TEXT PRIMARY KEY, status TEXT, code INTEGER,"
            "detail TEXT, source TEXT, ts REAL)"
        )
        self.con.commit()

    def seen(self) -> set:
        with self.lock:
            rows = self.con.execute(
                "SELECT email FROM checks WHERE status IN ('TAKEN','AVAILABLE')"
            ).fetchall()
        return {r[0] for r in rows}

    def put(self, email: str, status: str, code: int, detail: str, source: str):
        with self.lock:
            self.con.execute(
                "INSERT OR REPLACE INTO checks VALUES (?,?,?,?,?,?)",
                (email, status, code, detail, source, __import__("time").time()),
            )
            self.con.commit()

    def dump(self, only=None):
        q = "SELECT email,status,code,detail,source FROM checks"
        if only:
            q += f" WHERE status='{only}'"
        with self.lock:
            return self.con.execute(q + " ORDER BY status, email").fetchall()

    def close(self):
        with self.lock:
            self.con.close()


# ============================================================
# SMTP Checker
# ============================================================
import socket
import smtplib
import urllib.error
import urllib.request
import json


def classify(code: int, text: str):
    t = (text or "").lower()
    for sig in FREE_SIGNALS:
        if sig in t:
            return "AVAILABLE", f"{code} free: {text[:90]}"
    for sig in TAKEN_SIGNALS:
        if sig in t:
            return "TAKEN", f"{code} exists: {text[:90]}"
    if code == 250:
        return "TAKEN", "250 accepted (mailbox exists)"
    if code in (421, 450, 451, 452):
        return "THROTTLE", f"{code} throttle"
    if code in (550, 551, 552, 553, 554):
        return "TAKEN", f"{code} rejected: {text[:90]}"
    return "UNKNOWN", f"unexpected {code}: {text[:90]}"


def normalize(raw: str) -> Optional[str]:
    e = raw.strip().lower().strip(".,;\"' ")
    return e if e and "@" in e and EMAIL_RE.match(e) else None


def check_email(email: str) -> tuple:
    """Check a single email and return (status, detail)."""
    domain = email.split("@", 1)[1]
    mx_host = "mx.checker.in"

    # Simple SMTP check (non-blocking, simplified for bot usage)
    try:
        s = smtplib.SMTP(timeout=15)
        s.connect(mx_host, 25)
        s.ehlo("mx.google.com")
        if s.has_extn("starttls"):
            s.starttls()
            s.ehlo("mx.google.com")

        code, txt = s.mail("postmaster@gmail.com")
        if code // 100 != 2:
            s.close()
            return "UNKNOWN", f"MAIL failed: {code}"

        code, txt = s.rcpt(f"TO:<{email}>")
        text = txt.decode(errors="ignore") if isinstance(txt, bytes) else str(txt or "")
        s.close()

        status, detail = classify(code, text)
        return status, detail
    except Exception as e:
        return "UNKNOWN", f"error: {type(e).__name__}"


def api_check(email: str) -> tuple:
    """Check via external API."""
    user, domain = email.split("@", 1)
    body = json.dumps(
        {"username": user, "domain": DOMAIN_ID.get(domain, "1"),
         "on_taken": "error", "max_retry": 0}
    ).encode()

    req = urllib.request.Request(
        MAILGEN,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json",
                 "X-API-Key": MAILGEN_KEY},
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            p = json.loads(r.read().decode())
        if p.get("error") == "EMAIL_TAKEN" or p.get("success") is False:
            return "TAKEN", "API: EMAIL_TAKEN"
        return "AVAILABLE", "API: address created"
    except urllib.error.HTTPError as e:
        t = ""
        try:
            t = e.read().decode()[:200]
        except Exception:
            pass
        if "EMAIL_TAKEN" in t:
            return "TAKEN", "API: EMAIL_TAKEN"
        return "UNKNOWN", f"API {e.code}"
    except Exception as e:
        return "UNKNOWN", f"API {type(e).__name__}"


def check_email_full(email: str) -> tuple:
    """Check email with SMTP fallback to API."""
    domain = email.split("@", 1)[1]
    if domain not in DOMAIN_ID:
        return "UNKNOWN", "Invalid domain"

    status, detail = check_email(email)
    if status != "UNKNOWN":
        return status, detail

    # Fallback to API
    return api_check(email)


# ============================================================
# Bot handlers
# ============================================================
store = Store(DB_PATH)
pacer_interval = 1.0 / 6.0  # 6 RCPTs per second global


bot = TeleBot(BOT_TOKEN, parse_mode="Markdown")


def is_valid_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email))


@bot.message_handler(commands=["start"])
def cmd_start(message: types.Message):
    txt = (
        "👋 *Hi!* Send me an email address (e.g. `user@hi2.in`) "
        "and I'll check if it's TAKEN or AVAILABLE.\n"
        "Or use /check <email> to check instantly."
    )
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        "🔍 Check Mail",
        callback_data="check_prompt"
    )
    markup.add(btn)
    bot.send_message(
        message.chat.id,
        txt,
        parse_mode="Markdown",
        reply_markup=markup,
    )


@bot.message_handler(commands=["check"])
def cmd_check(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        bot.send_message(
            message.chat.id,
            "Usage: `/check <email>`\nExample: `/check user@hi2.in`",
            parse_mode="Markdown",
        )
        return

    email = args[1].strip()
    if not is_valid_email(email):
        bot.send_message(
            message.chat.id,
            "❌ Invalid email. Must be `@hi2.in` or `@telegmail.com`",
            parse_mode="Markdown",
        )
        return

    status, detail = check_email_full(email)
    result_emoji = "✅" if status == "AVAILABLE" else "❌"
    bot.send_message(
        message.chat.id,
        f"{result_emoji} **{status}**\n`{detail}`",
        parse_mode="Markdown",
    )


@bot.message_handler(func=lambda m: True)
def handle_text(message: types.Message):
    txt = message.text.strip()
    if txt.startswith("/"):
        return

    email = normalize(txt)
    if not email:
        bot.send_message(
            message.chat.id,
            "❌ I didn't recognize an email address. "
            "Send `@hi2.in` or `@telegmail.com` addresses.",
            parse_mode="Markdown",
        )
        return

    status, detail = check_email_full(email)
    result_emoji = "✅" if status == "AVAILABLE" else "❌"
    bot.send_message(
        message.chat.id,
        f"{result_emoji} **{status}**\n`{detail}`",
        parse_mode="Markdown",
    )


@bot.callback_query_handler(func=lambda call: call.data == "check_prompt")
def cb_check_prompt(call: types.CallbackQuery):
    bot.answer_callback_query(call.id, "")
    msg = bot.send_message(
        call.message.chat.id,
        "📧 Send an email address to check (e.g. `user@hi2.in`):",
        parse_mode="Markdown",
    )
    # Set state to wait for next message - handled by general handler
    bot.register_next_step_by_type(
        message_types=["text"],
        target=call.message.chat.id,
        function=lambda m: process_check_email(bot, m, call.message.chat.id),
        select=True,
    )


async def process_check_email(bot_instance, message: types.Message, chat_id):
    email = message.text.strip()
    if not is_valid_email(email):
        bot_instance.send_message(
            chat_id,
            "❌ Invalid email. Must be `@hi2.in` or `@telegmail.com`",
            parse_mode="Markdown",
        )
        return

    status, detail = check_email_full(email)
    result_emoji = "✅" if status == "AVAILABLE" else "❌"
    bot_instance.send_message(
        chat_id,
        f"{result_emoji} **{status}**\n`{detail}`",
        parse_mode="Markdown",
    )

    # Add to inline keyboard markup for future references
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        "🔍 Check Again",
        callback_data="check_again"
    )
    markup.add(btn)
    bot_instance.send_message(
        chat_id,
        "🔄 Want to check another email?",
        parse_mode="Markdown",
        reply_markup=markup,
    )


@bot.callback_query_handler(func=lambda call: call.data == "check_again")
def cb_check_again(call: types.CallbackQuery):
    bot.answer_callback_query(call.id, "")
    msg = bot.send_message(
        call.message.chat.id,
        "📧 Send an email address to check:",
        parse_mode="Markdown",
    )
    bot.register_next_step_by_type(
        message_types=["text"],
        target=call.message.chat.id,
        function=lambda m: process_check_email(bot, m, call.message.chat.id),
        select=True,
    )


if __name__ == "__main__":
    print("🤖 Starting Telegram Fakemail Checker Bot...")
    print(f"DB: {DB_PATH}")
    print("Set BOT_TOKEN in the script before running.")
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print("\n🛑 Stopped")
        store.close()
