# Industrial Project Planner

> A lightweight planning dashboard for industrial project coordination, milestone tracking, and status review.

## What it does
This project builds a simple schedule and status dashboard for an industrial project. It provides milestone sequencing, a timeline view, and a basic risk indicator so progress can be reviewed clearly in planning meetings.

## Why I built it
I wanted a tool that makes project coordination easier to follow. The core idea is to keep the logic readable and make the current plan obvious at a glance.

## Features
- Milestone sequencing
- Dependency-aware planning
- Timeline visualization
- Basic progress and blocker scoring
- Simple management notes for status review

## Tech stack
- Python
- Streamlit
- pandas
- Plotly
- pytest

## Quick start
```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Limitations
- This is a planning and communication tool, not a full project management suite.
- The risk scoring is intentionally lightweight.
- It is designed for clarity and discussion, not enterprise workflow automation.

## Testing
```bash
pytest
```

## Docker
```bash
docker compose up --build
```
