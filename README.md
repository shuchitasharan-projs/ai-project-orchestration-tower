# AI Project Orchestration Tower

**An executive command centre for program and portfolio management.**

▶ **Live demo:** https://ai-project-orchestration-tower-vwzvzds6a65riukj2ndg3t.streamlit.app/

> All projects, people and dates belong to **Meridian Digital, a fictional company**. Risk scoring is a transparent **rule-based engine**, not machine learning.

---

## The problem

In large delivery portfolios, the most dangerous risk usually isn't the delay you can see. It's what that delay quietly does to work in other teams. Say an API contract slips by a few days. Three projects that depend on it stay "In Progress" and "Low risk" on paper, until they suddenly aren't.

Status reports list tasks. Leaders need to see **chains**: what is blocked, what it is blocking, and where a decision would unlock the most work.

## What the Tower does

| Section | What it answers |
|---|---|
| **Overview** | How healthy is the portfolio? KPIs, project health by business priority, delivery and risk mix |
| **Dependency Network** | Where are the delay chains? Each project is a lane, tasks sit at their due dates, and arrows show how a delay spreads across teams |
| **Risk Heatmap** | Where is risk concentrated? Projects against time-to-due, owner load (key-person risk), and risk by priority |
| **Project Drill-down** | What's happening inside one project? Task path, full detail, and links to other projects |
| **Interventions** | What needs attention today? Action cards with the reasons each task is flagged, a recommended action, and its downstream impact, plus a watchlist of hidden exposure |
| **Executive Brief** | What does leadership need to know? A one-page report with a headline, priority actions, pending decisions and delay chains, downloadable as Markdown |
| **Task Register** | The full task list, with filters and CSV export |

A **simulation day** selector applies scripted, fictional status updates (Day 2 → Day 3) so you can watch the engine re-score the portfolio as things change.

## How risk is scored

Each open task is scored by fixed, explainable rules, applied in this order:

1. **High**: the task is Delayed, or its direct dependency is Delayed
2. **Medium**: a business decision is required
3. **Medium**: it's due within 5 days of the review date
4. **Low**: otherwise

Completed tasks are marked **Closed**.

**Cascade exposure** is tracked separately. It follows the dependency chain all the way up and flags any open task with a delayed task anywhere above it. This surfaces tasks the scoring rules rate "Low" because their *direct* dependency looks fine, even though the work further up is already late.

## Design choices

- **Explainable before intelligent.** Every flag can be traced back to a rule a program manager would recognise. The engine is designed so a predictive model could be added later, but none is claimed today.
- **Leadership-first.** Every screen answers a question an executive would actually ask, and the brief can be read in under two minutes.
- **Colour means something.** Red and amber are used only for risk and status, and always come with a text label.

## Tech stack

Python · Streamlit · pandas · Plotly. It's deployed on Streamlit Community Cloud and uses no external services or APIs.

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dark theme lives in `.streamlit/config.toml`.

## About

Built by **Shuchita Sharan**, program manager (payments, platforms and enterprise delivery), as a portfolio prototype exploring how program offices can move from status reporting to dependency-aware decision support.
