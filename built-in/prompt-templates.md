# Prompt Templates: Personal Reminders & Daily Summaries

Copy a template, replace the `[brackets]`, and paste it into Claude, ChatGPT or Gemini.
Each template states **when** the task runs, **what** it does, and the **format** of the result, so every run works without your earlier chat.

> Always include your **time zone**, for example `Asia/Dhaka` or `GMT+6`.

---

## Personal reminders

### 1. One-time reminder
```
On [Friday, 12 December] at [5:00 PM] [time zone], remind me to [submit the monthly report].
Keep it to one line and start with "⏰ Reminder:".
```

### 2. Daily habit reminder
```
Every day at [9:00 PM] [time zone], remind me to [drink water / read 20 pages / take medicine].
Add one short motivational sentence. Keep it under 30 words.
```

### 3. Weekday work start
```
Every weekday (Mon–Fri) at [8:30 AM] [time zone], send me a short start-of-day reminder:
- Check email and calendar
- Pick my top 3 priorities
- [any custom item]
Format as a checklist.
```

### 4. Weekly reminder
```
Every [Sunday] at [7:00 PM] [time zone], remind me to [plan next week / pay bills / back up my laptop].
Include a 3-item checklist for the task.
```

### 5. Monthly reminder
```
On the [1st] of every month at [10:00 AM] [time zone], remind me to [pay rent / review subscriptions / check budget].
```

### 6. Countdown to an event
```
Every day at [8:00 AM] [time zone] until [31 December 2026], tell me how many days are left until [my exam / product launch]
and suggest one small task I can do today to prepare.
```

---

## Daily summaries

### 7. Morning news briefing
```
Every day at [7:30 AM] [time zone], give me a news briefing on [AI / technology / business / Bangladesh / world news].
- 5 most important stories from the last 24 hours
- One sentence each, plus why it matters
- Include the source name for each
Keep it under 200 words.
```

### 8. Industry / topic watch
```
Every weekday at [9:00 AM] [time zone], search for new developments about [ERPNext / Frappe / Claude / my competitor X].
Summarize only what is genuinely new since yesterday in 3–5 bullet points with links.
If nothing important happened, just say "No major updates today."
```

### 9. Weather + day plan
```
Every day at [7:00 AM] [time zone], tell me today's weather in [Dhaka] and suggest what to wear,
and whether I need an umbrella. Two short lines only.
```

### 10. Learning bite
```
Every day at [8:00 PM] [time zone], teach me one concept about [Python / SQL / English vocabulary / finance].
Include: a simple explanation, one example, and one quick question to test myself.
Don't repeat earlier topics.
```

### 11. Weekly review
```
Every [Friday] at [5:00 PM] [time zone], give me a weekly review prompt:
1. What did I finish this week?
2. What got blocked and why?
3. Top 3 priorities for next week
Format as a short fill-in template.
```

### 12. Market / price watch
```
Every weekday at [4:00 PM] [time zone], summarize today's movement for [Bitcoin / gold / USD-BDT / stock symbol].
Give the price, % change, and one sentence on the main reason.
```

---

## Writing your own

Use this structure:

```
[When: every day / weekday / Monday / date] at [time] [time zone],
[what to do: remind me / summarize / search / teach me]
about [topic].
Format: [bullets / checklist / one line], under [N] words.
[Edge case: if nothing new, say so briefly.]
```

**Do**
- Give one clear task per scheduled prompt
- Set a length limit so notifications stay readable
- Say what to do when there's nothing to report

**Don't**
- Rely on earlier messages in the chat; each run starts fresh
- Put passwords, card numbers or other secrets in a scheduled prompt
