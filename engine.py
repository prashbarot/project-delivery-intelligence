"""Transparent evidence comparison for a synthetic public demonstration.

These functions are deterministic; they do not call an LLM, Oracle or an MCP server.
A missing competency record is missing evidence, not proof of inability.
"""

import json
from pathlib import Path

ROOT = Path(__file__).parent


def load_portfolio():
    return json.loads((ROOT / "data/portfolio.json").read_text())


def find(items, record_id):
    return next(item for item in items if item["id"] == record_id)


def headroom(person):
    return person["weekly_capacity"] - sum(c["hours"] for c in person["commitments"])


def assess(task, person):
    required = task["required_skills"]
    recorded = {s.casefold(): s for s in person["recorded_skills"]}
    supported = [s for s in required if s.casefold() in recorded]
    missing = [s for s in required if s.casefold() not in recorded]
    fit = (
        "Supported by sample evidence"
        if not missing
        else "Partial evidence" if supported else "Not established"
    )
    free = headroom(person)
    requested = task["weekly_hours_requested"]
    capacity = (
        "Modelled headroom covers request"
        if free >= requested
        else "Reprioritisation needed"
    )
    if not missing and free >= requested:
        recommendation = "Propose for a manager conversation"
    elif not missing:
        recommendation = "Skills align; resolve the capacity gap first"
    elif supported:
        recommendation = "Confirm missing specialist evidence before proposing"
    else:
        recommendation = "Gather relevant skill evidence before proposing"
    return {
        "task_id": task["id"],
        "person_id": person["id"],
        "fit": fit,
        "supported_skills": supported,
        "missing_evidence": missing,
        "headroom": free,
        "requested_hours": requested,
        "capacity": capacity,
        "capacity_gap": max(0, requested - free),
        "recommendation": recommendation,
        "next_checks": [
            "Confirm recent experience for this exact task.",
            "Confirm availability with the person and their manager.",
            "Review the effect on existing commitments before any assignment.",
        ],
        "evidence_mode": "Synthetic local fixtures; no live HCM lookup",
        "assignment_performed": False,
    }


def validate(data):
    ids = {k: {r["id"] for r in data[k]} for k in ["projects", "tasks", "people"]}
    for key in ids:
        assert len(ids[key]) == len(data[key]), f"Duplicate {key} ID"
    for task in data["tasks"]:
        assert task["project_id"] in ids["projects"]
        assert task["reporter_id"] in ids["people"]
        assert task["assignee_id"] is None or task["assignee_id"] in ids["people"]
        assert task["required_skills"] and task["weekly_hours_requested"] > 0
    for p in data["people"]:
        assert 0 <= headroom(p) <= p["weekly_capacity"]
    return True
