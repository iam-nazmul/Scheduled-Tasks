# How to Create Scheduled Tasks for Any LLM (Claude, ChatGPT, Gemini, …)

A **scheduled task** runs a prompt against an LLM automatically, at a set time or on a repeating schedule. Examples include a daily news summary, a weekly report, or an hourly check of a feed. You don't have to send the prompt yourself.

There are two ways to set one up:

| Approach | Best for | Needs code? | Runs when your computer is off? |
|---|---|---|---|
| **A. Built-in app features** | Personal reminders, daily summaries | No | Yes |
| **B. Script + scheduler** | The same task across several LLMs, your own data, custom output | A little | Only with a cloud scheduler |

---

## A. Built-in scheduling features

> **Ready-to-use files:** see [built-in/](built-in/README.md). It has 12 copy-paste prompts for reminders and daily summaries ([built-in/prompt-templates.md](built-in/prompt-templates.md)) and step-by-step guides for [Claude](built-in/claude.md), [ChatGPT](built-in/chatgpt.md) and [Gemini](built-in/gemini.md).

> These features change often and may depend on your subscription plan. Check each app's current settings or help pages before relying on them.

### Claude
- **Claude Code `/schedule`**: creates a cloud scheduled task that starts a Claude agent on a cron schedule or once at a set time. Example: `/schedule every weekday at 9am, review open PRs and summarize them`.
- **Claude Code `/loop`**: repeats a prompt at an interval, but only while your session stays open. Example: `/loop 10m check the deploy status`.

### ChatGPT
- **Tasks**: ask in plain language, for example *"Every Monday at 8am, give me a summary of AI news."* View, pause or delete tasks from the Tasks section in the app.

### Gemini
- **Scheduled actions**: ask in plain language, for example *"Every evening at 7pm, suggest a dinner recipe."* Manage them from the scheduled actions section in the Gemini app settings.

**Tips for writing a good scheduled prompt**
1. Say exactly **when** the task runs: day, time and time zone.
2. Say exactly **what** it should produce: format and length.
3. Make the prompt work on its own. Each run has no memory of your earlier chat.

---

## B. Script + scheduler (works with every LLM)

> **Ready-to-use files:** everything for this approach is in [prompts-schedulers/](prompts-schedulers/README.md): [run_task.py](prompts-schedulers/run_task.py), [prompts/](prompts-schedulers/prompts/), [.env.example](prompts-schedulers/.env.example), [requirements.txt](prompts-schedulers/requirements.txt), [schedulers/crontab.txt](prompts-schedulers/schedulers/crontab.txt) and [schedulers/launchd/](prompts-schedulers/schedulers/launchd/). The GitHub workflow stays at [.github/workflows/scheduled-task.yml](.github/workflows/scheduled-task.yml) because GitHub only looks there.
>
> **Quick start**
> ```bash
> cd ~/Desktop/Scheduled_Tasks/prompts-schedulers
> python3 -m pip install -r requirements.txt
> cp .env.example .env              # then add your API keys
> python3 run_task.py claude prompts/daily-news.md   # test once
> ./schedulers/launchd/install.sh   # schedule it (daily at 07:30)
> ```
> The finished script adds a few things to the simplified version below. It supports `all` (runs every provider), puts today's date at the start of the prompt, and posts to Slack if `SLACK_WEBHOOK_URL` is set.

### Step 1: Project layout

```
Scheduled_Tasks/
├── Instruction.md
├── README.md
├── built-in/                # approach A
├── .github/workflows/       # GitHub Actions schedule
└── prompts-schedulers/      # approach B
    ├── run_task.py          # calls the LLM
    ├── .env                 # API keys (never commit this)
    ├── requirements.txt
    ├── prompts/             # one prompt file per task
    ├── schedulers/          # crontab + launchd files
    └── outputs/             # results are saved here
```

### Step 2: Get API keys

| Provider | Get a key at | Environment variable |
|---|---|---|
| Claude (Anthropic) | console.anthropic.com | `ANTHROPIC_API_KEY` |
| ChatGPT (OpenAI) | platform.openai.com | `OPENAI_API_KEY` |
| Gemini (Google) | aistudio.google.com | `GEMINI_API_KEY` |

Put them in `.env`:

```
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
GEMINI_API_KEY=...
OPENAI_MODEL=<an OpenAI model name>
GEMINI_MODEL=<a Gemini model name>
```

Install the SDKs:

```bash
pip install anthropic openai google-genai python-dotenv
```

### Step 3: The script (`run_task.py`)

```python
"""Usage: python run_task.py <claude|openai|gemini> <prompt_file>"""
import os, sys, datetime, pathlib
from dotenv import load_dotenv

BASE = pathlib.Path(__file__).resolve().parent
load_dotenv(BASE / ".env")

provider, prompt_file = sys.argv[1], sys.argv[2]
prompt = (BASE / prompt_file).read_text()


def ask_claude(p):
    import anthropic
    r = anthropic.Anthropic().messages.create(
        model="claude-sonnet-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": p}],
    )
    return r.content[0].text


def ask_openai(p):
    from openai import OpenAI
    r = OpenAI().responses.create(model=os.environ["OPENAI_MODEL"], input=p)
    return r.output_text


def ask_gemini(p):
    from google import genai
    r = genai.Client().models.generate_content(
        model=os.environ["GEMINI_MODEL"], contents=p
    )
    return r.text


PROVIDERS = {"claude": ask_claude, "openai": ask_openai, "gemini": ask_gemini}

result = PROVIDERS[provider](prompt)

stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
out_dir = BASE / "outputs"
out_dir.mkdir(exist_ok=True)
(out_dir / f"{provider}_{stamp}.md").write_text(result)
print(f"Saved outputs/{provider}_{stamp}.md")
```

Test it once by hand:

```bash
cd prompts-schedulers
python3 run_task.py claude prompts/daily-news.md
```

### Step 4: Schedule it (choose one)

#### Option 1: cron (simplest; the computer must be awake)

```bash
crontab -e
```

Add a line. The format is `minute hour day-of-month month day-of-week`:

```
# Every weekday at 08:00
0 8 * * 1-5 cd ~/Desktop/Scheduled_Tasks/prompts-schedulers && /usr/bin/python3 run_task.py claude prompts/daily-news.md >> outputs/cron.log 2>&1
```

Common schedules:

| Cron expression | Meaning |
|---|---|
| `0 * * * *` | Every hour |
| `0 8 * * *` | Every day at 08:00 |
| `0 8 * * 1-5` | Weekdays at 08:00 |
| `0 9 * * 1` | Every Monday at 09:00 |
| `0 0 1 * *` | First day of every month |

> On macOS, cron may need **Full Disk Access** (System Settings → Privacy & Security) to read files on the Desktop.

#### Option 2: launchd (the native way on macOS; catches up after sleep)

Create `~/Library/LaunchAgents/com.user.scheduledtask.daily.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.user.scheduledtask.daily</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/YOUR_USER/Desktop/Scheduled_Tasks/prompts-schedulers/run_task.py</string>
    <string>claude</string>
    <string>prompts/daily-news.md</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>8</integer>
    <key>Minute</key><integer>0</integer>
  </dict>
  <key>StandardOutPath</key>
  <string>/tmp/scheduledtask.log</string>
  <key>StandardErrorPath</key>
  <string>/tmp/scheduledtask.err</string>
</dict>
</plist>
```

Load it:

```bash
launchctl load ~/Library/LaunchAgents/com.user.scheduledtask.daily.plist
launchctl start com.user.scheduledtask.daily     # run once now to test
```

Unload it with `launchctl unload <path-to-plist>`.

#### Option 3: GitHub Actions (cloud; runs while your computer is off)

1. Push this folder to a GitHub repository. Do **not** commit `.env`.
2. In the repository, open **Settings → Secrets and variables → Actions** and add each API key as a secret.
3. Create `.github/workflows/scheduled-task.yml`:

```yaml
name: Scheduled LLM task
on:
  schedule:
    - cron: "0 8 * * 1-5"   # UTC time!
  workflow_dispatch:         # allows manual runs

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r prompts-schedulers/requirements.txt
      - run: python run_task.py claude prompts/daily-news.md
        working-directory: prompts-schedulers
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          OPENAI_MODEL: ${{ vars.OPENAI_MODEL }}
          GEMINI_MODEL: ${{ vars.GEMINI_MODEL }}
      - uses: actions/upload-artifact@v4
        with:
          name: outputs
          path: prompts-schedulers/outputs/
```

> GitHub cron schedules use **UTC** and may start a few minutes late.

#### Option 4: No-code tools

Zapier, Make or n8n: add a **Schedule** trigger, then an **OpenAI / Anthropic / Google Gemini** action, then an output action such as email, Slack, Google Docs or Notion.

### Step 5 (optional): Deliver the results

Instead of only saving a file, have the script send the result by:
- **Email**: `smtplib` or a service such as SendGrid
- **Slack**: an incoming webhook (`requests.post(WEBHOOK_URL, json={"text": result})`)
- **Telegram**: the Bot API `sendMessage`

---

## Checklist

- [ ] Prompt file written and tested by hand
- [ ] API keys stored in `.env` or as cloud secrets, never in code or git
- [ ] Schedule chosen (cron, launchd, GitHub Actions or a no-code tool)
- [ ] Time zone confirmed (GitHub Actions uses UTC)
- [ ] Logs or outputs checked after the first scheduled run
- [ ] Spending limits set in each provider's console to avoid surprise costs

## Troubleshooting

| Problem | Fix |
|---|---|
| Task never runs | Check `crontab -l` / `launchctl list \| grep scheduledtask` / the Actions tab |
| `ModuleNotFoundError` | The scheduler uses a different Python; use the full path from `which python3` |
| Authentication error | The API key is missing from the scheduler's environment; load `.env` explicitly (the script does this) |
| Ran at the wrong time | Time zone mismatch; cron uses local time, GitHub Actions uses UTC |
| Permission denied on macOS | Give cron Full Disk Access, or move the project out of Desktop/Documents |
