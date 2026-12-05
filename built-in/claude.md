# Claude: Scheduled Tasks

> Feature names and plan availability change. If something below doesn't match your app, check the Claude help center (support.claude.com) for "scheduled tasks".

## Option 1: Claude app (claude.ai / desktop)
If your plan shows a scheduled tasks option in the Claude app:
1. Start a new chat and paste a prompt from [prompt-templates.md](prompt-templates.md).
2. Confirm the time, frequency and time zone.
3. Manage (pause, edit, delete) from the scheduled tasks area in the app.

Connect **Gmail, Google Calendar, Notion** etc. under **Settings → Connectors** if you want summaries of your own data, for example:
```
Every weekday at 8:00 AM Asia/Dhaka, list today's Google Calendar events and any unread important emails from yesterday, as bullet points.
```

## Option 2: Claude Code `/schedule` (cloud, runs while your computer is off)
1. Open Claude Code (terminal, VS Code or the desktop app).
2. Type:
   ```
   /schedule every day at 7:30 AM Asia/Dhaka: give me a 5-story AI news briefing, one sentence each, under 200 words
   ```
3. Claude creates a cloud scheduled task. Manage it with `/schedule` (list, update, run now, delete).

## Option 3: Claude Code `/loop` (short-term, session only)
For repeating something **while your session stays open**:
```
/loop 30m remind me to stand up and stretch
```
It stops when you close the session, so use it for short-term tasks, not daily ones.

## Notes
- Each scheduled run starts fresh. Put all needed context in the prompt.
- For reminders that must arrive at an exact time on your phone, ChatGPT Tasks or Gemini Scheduled actions may notify you more directly. Claude is strongest for summaries and research tasks.
