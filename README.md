<div align="center">

# ✉️ Hi2 Mail Checker Bot

**Check whether `@hi2.in` and `@telegmail.com` usernames are taken or free, one at a time or hundreds at once, straight from Telegram.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?logo=telegram&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Hosting](https://img.shields.io/badge/Host-Render%20%2B%20VPS-46E3B7)
![Payments](https://img.shields.io/badge/Payments-UPI%20QR-6C3CE1)

</div>

---

## 📑 Contents

- [Features](#-features)
- [How it works](#-how-it-works)
- [User journey](#-user-journey)
- [Plans and limits](#-plans-and-limits)
- [Bulk checking](#-bulk-checking)
- [Payment flow](#-payment-flow)
- [Admin panel](#-admin-panel)
- [Database](#-database)
- [Project files](#-project-files)
- [Setup and deployment](#-setup-and-deployment)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Security notes](#-security-notes)

---

## ✨ Features

| | Feature | Details |
|---|---|---|
| 🔎 | **Single mode** | Send `john` or `john@hi2.in` and get Taken / Not Taken with a live spinner |
| 📦 | **Bulk mode** | Paste up to 500 addresses (spaces, commas or new lines) and get results in chunks of 20 |
| ⭐ | **Premium plans** | 100 / 200 / unlimited checks per day, paid by UPI QR |
| 💳 | **Manual approval** | Users send a payment screenshot, the admin approves with one tap |
| 🔒 | **Force join** | Users must join the required group and channels before they can use the bot |
| 🎁 | **Free checks** | Redeem codes, refer friends, or complete tasks to earn bonus checks |
| 🚫 | **Ban-safe join** | Users banned from a required chat still get in; admins get Unban / Ignore buttons |
| 💬 | **Group auto-reply** | Replies with the bot link when someone mentions `hi2`, `fake mail`, `telegmail` (editable words, per-group switch) |
| 🛠 | **Admin panel** | Stats, users, premium list, broadcast, bans, tokens, tasks, backups |
| 💾 | **Auto backups** | The database is sent to your log channel every 30 minutes and restores with `/restore` |
| 📊 | **Check reports** | Last hour, today, all time, plus a list of recently found free names |
| 🛡 | **Safe input** | Every address is validated strictly before it touches the mail server |

---

## 🧠 How it works

The bot never guesses. It asks the real mail server whether it would accept mail for an address and reads the reply (an SMTP `RCPT TO` probe on port 25). Port 25 is blocked on hosts like Render, so the probe runs on a small **checker API** on a VPS, and the bot calls it over HTTPS.

```mermaid
flowchart LR
    U([👤 Telegram user]) -->|messages and buttons| T[Telegram servers]
    T -->|polling| B

    subgraph R[☁️ Render, the bot host]
        B[🤖 bot.py<br/>UI, limits, payments, admin]
        DB[(🗄 SQLite<br/>users, plans, logs)]
        B <--> DB
    end

    B -->|HTTPS + API key| CF[🔒 Cloudflare Tunnel]

    subgraph V[🖥 VPS with port 25 open]
        CF --> API[⚙️ checker_api.py]
        API --> E[🔬 engine.py<br/>pacing, session reuse]
    end

    E -->|SMTP RCPT TO, port 25| MX[(📮 mail server)]
    MX -->|250 or 550 + reply text| E
    E -->|taken / not_taken / unknown| API
    B -->|backups + logs| L[📢 Log channel]
```

### How a verdict is decided

Both outcomes come back as a `550` error, so the bot reads the **reply text**, not just the code.

```mermaid
flowchart TD
    A[RCPT TO reply] --> B{Text says<br/>does not exist?}
    B -- yes --> F[🍀 NOT TAKEN<br/>address is free]
    B -- no --> C{Text says<br/>blocked or exists?}
    C -- yes --> T[❌ TAKEN]
    C -- no --> D{Code 250?}
    D -- yes --> T
    D -- no --> E{Throttle signal?<br/>421 / 450 / 451 / 452<br/>or 'try again'}
    E -- yes --> W[⏳ Back off, retry]
    W --> A
    E -- no --> G{Code 550 to 554?}
    G -- yes --> T
    G -- no --> U[❔ UNKNOWN<br/>not counted against limit]
```

---

## 🧭 User journey

```mermaid
flowchart TD
    S([/start]) --> M[🏠 Main menu]
    M --> SM[✉️ Single mode]
    M --> BM[📦 Bulk mode]
    M --> PR[⭐ My Premium]
    M --> ST[📊 My Statistics]
    M --> BP[💳 Buy Premium]
    M --> RD[⚡ Redeem]
    M --> FC[🎁 Free Checks]

    SM -->|send a name| R1[Live check, then result card]
    BM -->|paste a list| R2[Chunked results, then summary]
    FC --> RF[👥 Refer and earn]
    FC --> TK[📝 Tasks]
    FC --> RD

    R1 --> LIM{Checks left?}
    R2 --> LIM
    LIM -- no --> BP
    LIM -- yes --> M
```

---

## 🔒 Force join, referrals and banned users

Every user must be in all required chats before the bot responds to them. Admins skip the check.

| Required to use the bot | Type |
|---|---|
| `@ecochamber` | Group |
| `@linksfromerebus` | Channel |
| `@HitsfromHaze` | Channel |

```mermaid
flowchart TD
    N([New user opens the referral link]) --> S[/start/]
    S --> G{Status in the<br/>3 required chats?}
    G -- "not joined" --> J[🔒 Join screen<br/>buttons to each chat + Verify]
    J -->|taps Verify| G
    G -- "banned in a chat" --> B[✅ Let in anyway<br/>admin gets Unban / Ignore]
    G -- "joined all" --> P[🎉 Referrer gets +40 bonus checks<br/>paid once, only now]
    P --> M[🏠 Main menu unlocked]
    B --> M2[🏠 Main menu unlocked<br/>no referral reward yet]
```

**Referrals:** a referral only counts once the new user has **started the bot and joined every required chat**. The referrer is paid once, never twice. A user who is banned from a chat has not really joined, so the reward waits until they actually join.

**Leaving later:** if a user leaves a required chat, the bot locks again until they rejoin.

### Users banned from a required chat

A banned user can't join that chat, so they are **let in anyway**. The admins get a message:

> 🚫 **Banned from a required chat**: user, chat, and two buttons: **Unban** / **Ignore**

| Button | What happens | Effect on the user's access |
|---|---|---|
| ✅ Unban | The bot unbans them in that chat (needs the "ban users" right) | None. They are asked to join like everyone else afterwards. |
| ❌ Ignore | Closes the notice and does not ask again | None. They keep using the bot. |

Each user and chat pair is reported once. If the user is banned again after an unban, the admins are told again.

### Extra tasks

Join-and-earn tasks are made by you inside the bot, so the bot does not need to be in those chats: **Admin Panel → Tasks → Add Task** (title, description with the link, reward). Users send a screenshot, and you approve or reject it.

> ⚠️ **The bot must be an admin in the 3 required chats.** Telegram only tells a bot who has joined if it is an admin there. If the bot can't check a chat, users are not locked out, and the owner gets a warning naming the chat. To unban users, the bot also needs the "ban users" right in those chats.

To change the required chats, edit the `FORCE_SUB` list near the top of `bot.py`.

---

## 💬 Auto-reply in groups

In groups the bot **stays silent**. The one exception is when someone writes a trigger word, such as `hi2`, `fake mail`, `fakemail` or `telegmail`. It then replies to that message:

> Use **Erebus Fake Mail checker** (link to the bot)
> 👾 @your_bot_username  `[ Open Bot ]`

```mermaid
flowchart TD
    M([Message in a group]) --> A{From a bot, or<br/>a command?}
    A -- "/stopreply /startreply<br/>by an admin" --> T[Switch this group on or off]
    A -- "any other command or bot" --> X[Ignore]
    A -- "normal message" --> O{Auto-reply on<br/>globally and here?}
    O -- no --> X
    O -- yes --> W{Contains a<br/>trigger word?}
    W -- no --> X
    W -- yes --> C{Cooldown passed?<br/>20 s per group<br/>120 s per person}
    C -- no --> X
    C -- yes --> R[💬 Reply with the bot link]
```

- Words are matched as **whole words**, so `hi2` matches "hi2.in" but not "chi2".
- Matching ignores capital letters and extra spaces (`FAKE   Mail` works).
- Cooldowns stop the bot from spamming a busy group.
- Edit the default words from the admin panel or with `/addword`.

**Turning it off:**

| Where | How |
|---|---|
| One group | Send `/stopreply` there (bot admins and group admins). `/startreply` turns it back on. |
| One group, from the bot | Admin Panel → Group Replies → tap the group |
| All groups | Admin Panel → Group Replies → Turn All Off, or `/groupreply off` |

> ⚠️ **Telegram privacy mode:** by default a bot only sees commands in groups, so it can't read normal messages. Fix it in [@BotFather](https://t.me/BotFather): `/mybots` → your bot → **Bot Settings** → **Group Privacy** → **Turn off**. If it still doesn't react, remove the bot from the group and add it again. Making the bot a group admin also works.

---

## 💎 Plans and limits

| Plan | Checks per day | Duration | Price |
|---|---|---|---|
| 🆓 Free | 40 | Always | Free |
| ⭐ Premium 100 | 100 | 7 days | ₹21 |
| ⭐ Premium 200 | 200 | 7 days | ₹31 |
| 👑 Premium Unlimited | ∞ | 7 days | ₹49 |

> Daily limits reset at midnight **IST**. Bonus checks (codes, referrals, tasks) are used **after** the daily allowance runs out. Results marked *Unknown* are never charged.

---

## 📦 Bulk checking

Bulk runs in chunks of 20 with a live countdown between them, which keeps the mail server happy and Telegram's flood limits safe.

```mermaid
flowchart LR
    I[📋 Pasted list] --> V{Valid format?<br/>name@hi2.in or<br/>name@telegmail.com}
    V -- no --> X[❌ Rejected, shows bad entries]
    V -- yes --> D[Remove duplicates]
    D --> Q{Within limit?}
    Q -- no --> C[✂️ Trim to what is allowed]
    Q -- yes --> P
    C --> P[⚙️ Parallel checks, 20 per chunk]
    P --> CD[⏱ Cooldown with progress bar]
    CD --> P
    P --> SUM[📊 Final summary]
```

| Plan type | Cooldown |
|---|---|
| Free / Premium | 5 s after every 20 mails, 10 s after every 60 |
| Unlimited | 10 s after every 100 mails |

Limits: **500 addresses per batch**, one job per user at a time.

---

## 💳 Payment flow

```mermaid
sequenceDiagram
    autonumber
    actor U as 👤 User
    participant B as 🤖 Bot
    actor A as 🛠 Admin
    participant D as 🗄 Database

    U->>B: Buy Premium, picks a plan
    B->>U: UPI QR code with exact amount
    U->>U: Pays in any UPI app
    U->>B: Sends payment screenshot
    B->>D: Saves payment as pending
    B->>A: Screenshot with Approve and Reject buttons
    alt Approved
        A->>B: Approve
        B->>D: Activates plan, +7 days
        B->>U: 🎉 Premium activated
    else Rejected
        A->>B: Reject
        B->>U: ❌ Could not be verified
    end
```

---

## 🛠 Admin panel

Open it with `/admin` or the **Admin Panel** button. Admins are the `OWNER_ID` plus anyone in `ADMIN_IDS`.

| Button | What it does |
|---|---|
| 📊 Statistics | Users, active users, premium count, revenue, pending payments |
| 👥 Users / ⭐ Premium Users | Latest users and active subscribers |
| 📢 Broadcast | Send any message or media to every user, with confirmation |
| 📤 Export Users | CSV of all users |
| 🚫 Ban / Unban | Block or restore access |
| 📈 Check Report | Hour / day / all-time stats and latest free names |
| 💾 Backup / Restore | Manual backup, and restore from a backup file |
| 🎟 Tokens | Create and delete redeem codes |
| 📝 Tasks | Create tasks and approve proofs |
| 💬 Group Replies | Switch groups on or off, add and remove trigger words |

### Admin commands

```text
/userinfo @username                      user details
/premium @username days [p100|p200|unl]  grant premium
/removepremium @username                 remove premium
/setlimit @username number|default       custom daily limit
/givechecks @username number             add bonus checks
/msg @username your message              message one user
/ban @username     /unban @username
/token [CODE] checks max_users [days]    create redeem code
/tokens   /deltoken CODE                 list / delete codes
/tasks    /users   /stats   /admin
/words   /addword word, word   /delword word   /groupreply on|off
(in a group)  /stopreply   /startreply
/backup   /restore   /smtp               backups, checker health
```

---

## 🗄 Database

SQLite, created automatically on first run.

```mermaid
erDiagram
    USERS ||--o| PREMIUM : has
    USERS ||--o{ USAGE_DAILY : uses
    USERS ||--o{ PAYMENTS : makes
    USERS ||--o{ CHECK_LOG : runs
    USERS ||--o{ TOKEN_USES : redeems
    USERS ||--o{ TASK_SUBS : submits
    TOKENS ||--o{ TOKEN_USES : "used by"
    TASKS ||--o{ TASK_SUBS : receives

    USERS {
        int user_id PK
        text username
        int banned
        int bonus
        int ref_count
    }
    PREMIUM {
        int user_id PK
        text plan
        int expires_at
    }
    PAYMENTS {
        int id PK
        int user_id
        text plan
        int amount
        text status
    }
    CHECK_LOG {
        int id PK
        text email
        text result
        int ts
    }
```

Also stored: `broadcasts`, `tokens`, `token_uses`, `tasks`, `task_subs`, `usage_daily`, `ban_notices`, `group_settings`, `trigger_words`, `settings`.

---

## 📁 Project files

```text
.
├── bot.py             # Telegram bot: menus, limits, payments, admin, backups
├── engine.py          # Availability engine (SMTP probe or remote checker call)
├── checker_api.py     # Tiny HTTP service for the VPS (port 25 side)
├── requirements.txt   # requests, dnspython, qrcode[pil]
├── render.yaml        # Optional Render blueprint
└── .env.example       # All settings, with comments
```

| Where it runs | Files |
|---|---|
| ☁️ Render (or any host) | `bot.py`, `engine.py`, `requirements.txt` |
| 🖥 VPS with port 25 open | `checker_api.py`, `engine.py`, `requirements.txt` |

---

## 🚀 Setup and deployment

### 1. Create the bot
1. Open [@BotFather](https://t.me/BotFather), run `/newbot`, and copy the token.
2. Get your numeric ID from any "user ID" bot. This is your `OWNER_ID`.
3. Create a **private channel**, add your bot as admin, and copy its ID (`-100…`) for `LOG_CHANNEL`.
4. Add the bot as **admin** in `@ecochamber`, `@linksfromerebus` and `@HitsfromHaze` (with the "ban users" right if you want the Unban button to work). Force join does not work without this.
5. To use group auto-replies, turn **Group Privacy** off in BotFather (see [Auto-reply in groups](#-auto-reply-in-groups)).

### 2. Start the checker on the VPS

```bash
git clone <your-repo> && cd <your-repo>
pip install -r requirements.txt

export CHECKER_KEY=$(openssl rand -hex 16)   # copy this value, you need it twice
echo "$CHECKER_KEY"
nohup python3 checker_api.py > checker.log 2>&1 &

curl -s http://127.0.0.1:8080/health         # expect {"ok": true, ...}
```

Expose it over HTTPS with a Cloudflare quick tunnel (no open ports needed):

```bash
curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb -o cf.deb
dpkg -i cf.deb
nohup cloudflared tunnel --url http://localhost:8080 > tunnel.log 2>&1 &
sleep 8
grep -o 'https://[a-z0-9-]*\.trycloudflare\.com' tunnel.log | head -1
```

> ⚠️ Quick-tunnel addresses change whenever `cloudflared` restarts. Update `CHECKER_URL` when that happens, or use a named tunnel for a permanent address.

### 3. Deploy the bot on Render
1. Push `bot.py`, `engine.py`, `requirements.txt` (and optionally `render.yaml`) to a **private** GitHub repo.
2. On Render, create a **Web Service** from the repo.
   - Build command: `pip install -r requirements.txt`
   - Start command: `python bot.py`
3. Add the environment variables from the table below, then deploy.
4. Open the bot and send `/smtp`. You should see ✅ **remote checker**.

### Running everything on one VPS instead
Skip the tunnel and Render. Leave `CHECKER_URL` empty and run `python3 bot.py` on the VPS. The bot then probes port 25 itself.

---

## ⚙️ Configuration

Set these as environment variables (Render → Environment). Never commit them.

| Variable | Required | Purpose |
|---|:---:|---|
| `BOT_TOKEN` | ✅ | Token from BotFather |
| `OWNER_ID` | ✅ | Your Telegram ID: admin rights, payment approvals |
| `UPI_ID` | ✅ | Your UPI ID. Buy Premium is disabled if empty |
| `UPI_NAME` | | Name shown in the UPI app |
| `CHECKER_URL` | ✅* | Tunnel address of your VPS checker |
| `CHECKER_KEY` | ✅* | Shared secret, at least 16 characters, same on both sides |
| `LOG_CHANNEL` | ⭐ | Channel for logs and automatic backups |
| `ADMIN_IDS` | | Extra admins, comma separated |
| `DB_PATH` | | Database file. Use `/var/data/checker.sqlite3` with a Render disk |
| `FREE_DAILY` | | Free checks per day (default 40) |
| `BULK_MAX` | | Addresses per bulk batch (default 500) |
| `REF_BONUS` | | Bonus checks per referral (default 40) |
| `BOT_TITLE`, `CREDIT`, `SUPPORT_HANDLE`, `CHANNEL_URL`, `CHANNEL_HANDLE` | | Branding and links |

\* Required when the bot runs on Render. Leave empty only if the bot runs on the same VPS as the checker.

---

## 🩺 Troubleshooting

| Symptom in `/smtp` or checks | Cause | Fix |
|---|---|---|
| `remote ConnectionError` | Wrong or outdated `CHECKER_URL`, or the tunnel stopped | Get the current tunnel address, update Render, redeploy |
| `remote HTTP 401` | Key mismatch | Make `CHECKER_KEY` identical on Render and the VPS |
| Lists the domains with `OSError: [Errno 101] Network is unreachable` | Bot is probing port 25 itself on a host that blocks it | Set `CHECKER_URL` and `CHECKER_KEY` on the bot, redeploy |
| `ValueError: server_hostname cannot be an empty string` | Old `engine.py` | Update `engine.py` on the VPS and restart the checker |
| Results always `unknown` | Checker not running, or still on the old engine | `curl` the `/check` endpoint on the VPS (see below), restart if needed |
| Users and payments vanish after a deploy | Render free disk is wiped on restart | Use a persistent disk, or `/restore` the latest backup |
| You get a "Force-join problem" message | Bot is not an admin in that chat, or the username is wrong | Make the bot admin there and check the spelling in `FORCE_SUB` |
| Bot never reacts to keywords in a group | Group Privacy is still on in BotFather | Turn it off, then remove and re-add the bot to the group |
| Unban button says "Telegram refused" | Bot lacks the "ban users" right in that chat | Give the bot that admin right |
| `getUpdates failed ... 409` | Two copies of the bot share one token | Stop the other instance |

Test the checker directly on the VPS:

```bash
curl -s -X POST http://127.0.0.1:8080/check \
  -H "X-API-Key: $CHECKER_KEY" -H "Content-Type: application/json" \
  -d '{"email":"somename@hi2.in"}'
# {"result": "taken"}  or  {"result": "not_taken"}
```

---

## 🔐 Security notes

- Keep the repo **private** and keep tokens, keys and the database **out of Git**. Use a `.gitignore` for `.env`, `*.sqlite3` and logs.
- Use a long random `CHECKER_KEY` and rotate it if it ever appears in a chat or a screenshot.
- Every address is checked against a strict pattern before it reaches the mail server, so commands cannot be injected through user input.
- Only addresses on the two supported domains are accepted.
- Payments are approved by a human. Check each screenshot against your UPI app before approving.

---

<div align="center">

Built with Python, SQLite and the Telegram Bot API.

</div>
