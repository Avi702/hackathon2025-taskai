# TaskAI — Smart Study Scheduler

> 🏆 **Winner — University of Delaware Honors Hackathon 2025**
> **Best Functional Implementation**

TaskAI is an AI-powered study scheduler that turns a student's real class
schedule into a personalized, conflict-free plan of study sessions — then lays
it all out on an interactive calendar you can filter and export.

Tell it your major, drop in your courses (typed in, or uploaded straight from
the university's WebReg export), add your clubs and activities, and TaskAI uses
Google Gemini to generate a full semester of study sessions that never collide
with a class, a meeting, or your sleep.

---

## Why it won "Best Functional Implementation"

The award recognized that TaskAI is a **complete, working product**, not a
mockup. Every step of the user journey is wired end to end:

- **Real data in.** Parses the actual WebReg/calendar CSV that University of
  Delaware students download — grouping rows into courses and inferring meeting
  days, times, and semester bounds automatically.
- **Real intelligence in the middle.** Builds an explicit map of every blocked
  time slot (classes, clubs, sleep) and prompts Gemini to schedule *around*
  them, then validates and parses the model's output before trusting it.
- **Real, usable output.** Renders a full interactive calendar (study sessions,
  classes, and activities), with live filters and one-click export to a CSV that
  imports cleanly into Google Calendar / Outlook.

---

## Features

| Feature | What it does |
| --- | --- |
| 🎓 **Major-aware** | Uses your major to weight how much study time each subject gets. |
| 📤 **CSV upload** | Drop in a WebReg export — courses, meeting times, and semester dates are detected automatically. |
| ⌨️ **Manual entry** | Prefer to type it in? A day-tile picker and time fields make it quick. |
| 🎯 **Activities** | Add clubs and extracurriculars by clicking-and-dragging directly on the calendar. |
| 🤖 **AI scheduling** | Gemini generates 50–80 study sessions that respect every blocked time slot. |
| 💡 **Study tips** | A second AI pass returns tailored, subject-specific study advice. |
| 📅 **Interactive calendar** | Powered by FullCalendar, with toggle filters for study / class / activity events. |
| 📥 **Export** | Download the whole schedule as a calendar-ready CSV. |

---

## How it works

```
        ┌──────────┐     ┌──────────────┐     ┌─────────────────┐
 You →  │  Drafter │  →  │  Cloudflare  │  →  │  Google Gemini  │
        │   (UI)   │     │ Worker proxy │     │     (LLM)       │
        └──────────┘     └──────────────┘     └─────────────────┘
             │                                         │
             │  blocked-time map (classes/clubs/sleep) │
             └───────────────► prompt ─────────────────┘
                                  │
                   pipe-delimited study sessions
                                  │
                          ▼ parsed & validated ▼
                    FullCalendar view + CSV export
```

1. **Collect** — the app walks you through major → courses → activities,
   storing everything in a single typed `State` dataclass.
2. **Constrain** — before calling the model, TaskAI computes a per-day list of
   blocked time slots so the AI is told exactly when *not* to schedule.
3. **Generate** — Gemini is asked for sessions in a strict
   `DATE|START|END|COURSE|DESCRIPTION` format that's cheap to parse and
   validate; a second call produces study tips.
4. **Render** — study sessions, recurring class meetings, and activities are
   expanded across the semester and drawn on an interactive calendar.

The Gemini API key is never shipped to the browser: requests are proxied
through a small **Cloudflare Worker**, keeping credentials server-side.

---

## Tech stack

- **[Drafter](https://drafter-edu.github.io/drafter/)** — Python web framework
  (state-driven, route-per-function) used for the whole UI.
- **Google Gemini** — large language model for schedule generation and tips.
- **Cloudflare Workers** — lightweight proxy that hides the API key.
- **FullCalendar** — interactive calendar rendering and drag-to-create events.
- **Python 3.10+** — standard library `datetime`/`json` for parsing and date math.

---

## Running it locally

The project uses [`uv`](https://docs.astral.sh/uv/) for dependency management
(a virtual environment is already vendored in `.venv/`).

```bash
# from this directory
uv sync          # install dependencies (or: pip install -r requirements)
uv run main.py   # start the local Drafter dev server
```

Then open the URL Drafter prints in your terminal (typically
`http://localhost:8080`).

### Running the tests

```bash
uv run tests.py
```

The test suite covers the CSV parsers (both the simple and WebReg formats) and
the semester-date detection.

---

## Deployment

The `main` branch deploys automatically to **GitHub Pages** via the workflow in
[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml), which compiles
the Drafter app into a static site.

---

## Project layout

```
main.py        # The entire app: data model, CSV parsing, routes, AI calls, calendar UI
tests.py       # Unit tests for the parsing/date logic
meta.py        # Site-wide metadata placeholder
pyproject.toml # Project metadata and dependencies
```

---

## Team

Built at the **University of Delaware Honors Hackathon 2025** by:

- **Avneet Aurora**
- **Chitraksh Uppal**
