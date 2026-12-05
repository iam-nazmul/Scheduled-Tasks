# Scheduled Tasks for LLMs

Run prompts on **Claude, ChatGPT and Gemini** automatically, on a schedule you choose. Use it for personal reminders, daily briefings, weekly reviews and other recurring AI tasks.

## Choose an approach

| | Approach | Best for | Code needed | Runs while your computer is off |
|---|---|---|---|---|
| **A** | [Built-in app features](built-in/README.md) | Personal reminders, daily summaries | None | Yes |
| **B** | [Prompts + schedulers](prompts-schedulers/README.md) | One task across several LLMs, custom output, Slack delivery | A little Python | With GitHub Actions |

## Quick start

**Approach A (no code):** copy a prompt from [built-in/prompt-templates.md](built-in/prompt-templates.md), fill in the time and time zone, and paste it into a new chat in Claude, ChatGPT or Gemini.

**Approach B (script):**

```bash
cd prompts-schedulers
python3 -m pip install -r requirements.txt
cp .env.example .env                               # add your API keys
python3 run_task.py claude prompts/daily-news.md   # test once
./schedulers/launchd/install.sh                    # schedule it (daily 07:30)
```

## Project structure

```
Scheduled_Tasks/
├── Instruction.md            # full step-by-step guide (A + B)
├── built-in/                 # A: app guides + 12 prompt templates
├── prompts-schedulers/       # B: run_task.py, prompts, cron/launchd
└── .github/workflows/        # B: cloud schedule via GitHub Actions
```

## Documentation

- **[Instruction.md](Instruction.md)**: the complete guide, with setup, scheduling options, a checklist and troubleshooting
- **[built-in/README.md](built-in/README.md)**: [Claude](built-in/claude.md), [ChatGPT](built-in/chatgpt.md) and [Gemini](built-in/gemini.md) setup
- **[prompts-schedulers/README.md](prompts-schedulers/README.md)**: script usage, adding tasks and removing schedules

> **Security:** never commit `.env`. Store API keys as GitHub Secrets when you use GitHub Actions.
