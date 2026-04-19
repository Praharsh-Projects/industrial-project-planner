from datetime import date

from app.planner import Task, build_schedule, risk_level


def test_schedule_builds_in_order():
    schedule = build_schedule(date(2026, 4, 1), [Task("A", 3), Task("B", 2, ["A"])])
    assert schedule[1]["start"] == schedule[0]["finish"]


def test_risk_levels():
    assert risk_level(20, 3) == "High"
    assert risk_level(30, 1) == "Medium"
    assert risk_level(80, 0) == "Low"
