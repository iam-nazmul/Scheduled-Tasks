"""Run a prompt against an LLM and save the result.

Usage:
    python3 run_task.py <claude|openai|gemini|all> <prompt_file>

Examples:
    python3 run_task.py claude prompts/daily-news.md
    python3 run_task.py all prompts/weekly-review.md
"""
import datetime
import json
import os
import pathlib
import sys
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent

# Load .env if python-dotenv is installed (cloud runners use real env vars instead).
try:
    from dotenv import load_dotenv

    load_dotenv(BASE / ".env")
except ImportError:
    pass


def ask_claude(prompt: str) -> str:
    import anthropic

    r = anthropic.Anthropic().messages.create(
        model=os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5"),
        max_tokens=int(os.environ.get("MAX_TOKENS", "2000")),
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in r.content if b.type == "text")


def ask_openai(prompt: str) -> str:
    from openai import OpenAI

    r = OpenAI().responses.create(model=os.environ["OPENAI_MODEL"], input=prompt)
    return r.output_text


def ask_gemini(prompt: str) -> str:
    from google import genai

    r = genai.Client().models.generate_content(
        model=os.environ["GEMINI_MODEL"], contents=prompt
    )
    return r.text


PROVIDERS = {"claude": ask_claude, "openai": ask_openai, "gemini": ask_gemini}


def notify_slack(text: str) -> None:
    """Post to Slack if SLACK_WEBHOOK_URL is set."""
    url = os.environ.get("SLACK_WEBHOOK_URL")
    if not url:
        return
    req = urllib.request.Request(
        url,
        data=json.dumps({"text": text[:39000]}).encode(),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(req, timeout=30)


def run(provider: str, prompt_path: pathlib.Path) -> bool:
    prompt = prompt_path.read_text()
    today = datetime.date.today().strftime("%A, %d %B %Y")
    prompt = f"Today is {today}.\n\n{prompt}"

    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out_dir = BASE / "outputs"
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / f"{prompt_path.stem}_{provider}_{stamp}.md"

    try:
        result = PROVIDERS[provider](prompt)
    except Exception as e:  # keep going for other providers when using "all"
        print(f"[{provider}] ERROR: {e}", file=sys.stderr)
        return False

    out_file.write_text(result)
    print(f"[{provider}] saved {out_file.relative_to(BASE)}")
    notify_slack(f"*{prompt_path.stem}* ({provider})\n\n{result}")
    return True


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in [*PROVIDERS, "all"]:
        print(__doc__)
        return 2

    prompt_path = (BASE / sys.argv[2]).resolve()
    if not prompt_path.is_file():
        print(f"Prompt file not found: {prompt_path}", file=sys.stderr)
        return 2

    providers = list(PROVIDERS) if sys.argv[1] == "all" else [sys.argv[1]]
    ok = [run(p, prompt_path) for p in providers]
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
