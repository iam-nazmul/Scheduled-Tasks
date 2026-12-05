# Prompts + Schedulers (Approach B)

Run any prompt on **Claude, ChatGPT (OpenAI) or Gemini** automatically, using a small Python script and a scheduler.

```
prompts-schedulers/
├── run_task.py              # sends a prompt to an LLM and saves the result
├── requirements.txt         # SDKs
├── .env.example             # copy to .env and add API keys
├── prompts/                 # one prompt file per task
│   ├── daily-news.md
│   ├── daily-learning.md
│   └── weekly-review.md
├── schedulers/
│   ├── crontab.txt          # cron lines (Mac must be awake)
│   └── launchd/             # macOS launchd job + install.sh
└── outputs/                 # results land here
```

The cloud schedule is at [../.github/workflows/scheduled-task.yml](../.github/workflows/scheduled-task.yml). It must stay in the repo root's `.github/` folder for GitHub to find it.

## Quick start

```bash
cd ~/Desktop/Scheduled_Tasks/prompts-schedulers
python3 -m pip install -r requirements.txt
cp .env.example .env                                 # add your API keys + model names
python3 run_task.py claude prompts/daily-news.md     # test once
./schedulers/launchd/install.sh                      # schedule it (daily 07:30)
```

## Usage

```bash
python3 run_task.py <claude|openai|gemini|all> <prompt_file>
```

- `all` runs the same prompt on every provider (useful for comparing them).
- Output is saved to `outputs/<prompt>_<provider>_<date>_<time>.md`.
- Set `SLACK_WEBHOOK_URL` in `.env` to also post results to Slack.

## Add a new task

1. Create `prompts/my-task.md` with the prompt.
2. Test it: `python3 run_task.py claude prompts/my-task.md`
3. Schedule it with **one** of these:
   - **cron:** add a line like those in `schedulers/crontab.txt`
   - **launchd:** copy the `.plist` in `schedulers/launchd/`, change `Label`, the prompt file and the time, then run `./schedulers/launchd/install.sh`
   - **GitHub Actions:** add a `cron:` line and a matching branch in the "Pick task" step of the workflow

## Remove the schedules

```bash
./schedulers/launchd/install.sh remove   # launchd
crontab -e                               # delete the lines for cron
```

See [../Instruction.md](../Instruction.md) section B for full details and troubleshooting.
