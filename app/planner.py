from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class Task:
    name: str
    duration_days: int
    depends_on: list[str] = field(default_factory=list)


def build_schedule(start: date, tasks: list[Task]) -> list[dict]:
    finish_dates = {}
    schedule = []

    for task in tasks:
        dependency_finish = start
        if task.depends_on:
            dependency_finish = max(finish_dates[dep] for dep in task.depends_on)
        task_start = dependency_finish
        task_finish = task_start + timedelta(days=task.duration_days)
        finish_dates[task.name] = task_finish
        schedule.append(
            {
                "task": task.name,
                "start": task_start.isoformat(),
                "finish": task_finish.isoformat(),
                "duration_days": task.duration_days,
                "depends_on": ", ".join(task.depends_on) if task.depends_on else "-",
            }
        )
    return schedule


def overall_duration(schedule: list[dict]) -> int:
    if not schedule:
        return 0
    return (date.fromisoformat(schedule[-1]["finish"]) - date.fromisoformat(schedule[0]["start"])).days


def risk_level(progress: int, blockers: int) -> str:
    if blockers > 2:
        return "High"
    if progress < 50:
        return "Medium"
    return "Low"
