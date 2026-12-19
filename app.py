"""Public synthetic showcase: project delivery, people evidence and planning trade-offs."""

import json
from html import escape
from pathlib import Path
import pandas as pd
import streamlit as st
from engine import load_portfolio, find, headroom, assess, validate

ROOT = Path(__file__).parent
st.set_page_config(
    page_title="Project Delivery Intelligence", page_icon="◈", layout="wide"
)
st.markdown(
    "<style>" + (ROOT / "assets/style.css").read_text() + "</style>",
    unsafe_allow_html=True,
)
data = load_portfolio()
validate(data)
with st.sidebar:
    st.markdown("### ◈ Delivery intelligence")
    page = st.radio(
        "Workspace", ["Portfolio", "Task assessment", "Evidence & architecture"]
    )
    st.divider()
    st.caption("PUBLIC SYNTHETIC EDITION")
    st.write("A small, explorable example of evidence-led workforce planning.")
    st.caption(
        "Runs locally. No Oracle account, cloud agent, HCM connection or credentials required."
    )
    st.markdown(
        "[Source & walkthrough](https://github.com/prashbarot/project-delivery-intelligence)"
    )

if page == "Portfolio":
    st.markdown(
        '<div class="eyebrow">PROJECTS × PEOPLE × DELIVERY</div>',
        unsafe_allow_html=True,
    )
    st.title("Put the right expertise behind the next priority.")
    st.markdown(
        '<div class="intro">See the work. Understand existing commitments. Make a staffing proposal you can explain.</div>',
        unsafe_allow_html=True,
    )
    st.image(str(ROOT / "assets/hero.svg"), use_container_width=True)
    cols = st.columns(4)
    for col, (label, value) in zip(
        cols,
        [
            ("Initiatives", len(data["projects"])),
            ("Work items", len(data["tasks"])),
            ("Fictional contributors", len(data["people"])),
            (
                "Unassigned work items",
                sum(t["assignee_id"] is None for t in data["tasks"]),
            ),
        ],
    ):
        col.metric(label, value)
    st.subheader("A portfolio with competing demands")
    cols = st.columns(2)
    for i, p in enumerate(data["projects"]):
        ts = [t for t in data["tasks"] if t["project_id"] == p["id"]]
        with cols[i % 2]:
            st.markdown(
                f'<article class="project" style="border-top-color:{p["accent"]}"><div class="eyebrow">{escape(p["category"].upper())}</div><h3>{escape(p["name"])}</h3><p>{escape(p["outcome"])}</p><strong>{sum(t["assignee_id"] is None for t in ts)} unassigned / {len(ts)} work items</strong></article>',
                unsafe_allow_html=True,
            )
    st.info(
        "Start with Partner launch readiness → Design onboarding test cases. Assess Avery Stone, then Jordan Ellis. Keep the task unchanged so the comparison is meaningful."
    )
    st.caption(
        "Illustrative business outcomes; no measured customer results or financial ROI are claimed."
    )

elif page == "Task assessment":
    st.markdown(
        '<div class="eyebrow">ONE TASK. ONE PERSON. VISIBLE EVIDENCE.</div>',
        unsafe_allow_html=True,
    )
    st.title("Could this person help deliver the work?")
    project_id = st.selectbox(
        "Initiative",
        [p["id"] for p in data["projects"]],
        format_func=lambda x: find(data["projects"], x)["name"],
    )
    tasks = [t for t in data["tasks"] if t["project_id"] == project_id]
    task_id = st.selectbox(
        "Work item",
        [t["id"] for t in tasks],
        index=3 if project_id == "PRJ01" else 0,
        format_func=lambda x: next(
            t["id"] + " · " + t["title"] for t in tasks if t["id"] == x
        ),
    )
    task = find(tasks, task_id)
    person_id = st.selectbox(
        "Person",
        [p["id"] for p in data["people"]],
        format_func=lambda x: find(data["people"], x)["name"]
        + " · "
        + find(data["people"], x)["role"],
    )
    person = find(data["people"], person_id)
    context = (task_id, person_id)
    if st.session_state.get("context") != context:
        st.session_state.pop("result", None)
        st.session_state["context"] = context
    assignee = (
        find(data["people"], task["assignee_id"])["name"]
        if task["assignee_id"]
        else "Unassigned"
    )
    st.caption(
        f"Current assignee: {assignee} · Reporter: {find(data['people'],task['reporter_id'])['name']}"
    )
    st.write(task["description"])
    st.markdown("**Core skills requested:** " + " · ".join(task["required_skills"]))
    if st.button("Evaluate local evidence →", type="primary"):
        st.session_state["result"] = assess(task, person)
    if "result" in st.session_state:
        result = st.session_state["result"]
        st.subheader(result["recommendation"])
        a, b, c = st.columns(3)
        a.metric("Skill evidence", result["fit"])
        b.metric("Modelled headroom", f"{result['headroom']} h/week")
        c.metric("Task request", f"{result['requested_hours']} h/week")
        st.write("**Capacity:** " + result["capacity"])
        if result["capacity_gap"]:
            st.warning(
                f"A {result['capacity_gap']} h/week gap must be resolved. Skills alignment does not create available time."
            )
        l, r = st.columns(2)
        with l:
            st.markdown("#### Supporting evidence")
            for s in result["supported_skills"]:
                st.write("✓ " + s)
            if not result["supported_skills"]:
                st.write("No direct match in the synthetic competency record.")
        with r:
            st.markdown("#### Evidence to confirm")
            for s in result["missing_evidence"]:
                st.write("○ " + s)
            if not result["missing_evidence"]:
                st.write(
                    "Core skills are present in the sample. Confirm domain experience, access and availability."
                )
        st.markdown("#### Existing weekly commitments")
        st.dataframe(
            pd.DataFrame(person["commitments"]),
            hide_index=True,
            use_container_width=True,
        )
        st.markdown("#### Before a staffing decision")
        for check in result["next_checks"]:
            st.write("• " + check)
        st.caption(
            "Deterministic comparison of synthetic fixtures. No LLM inference or live HCM call. No assignment has been made."
        )
        st.download_button(
            "Download reviewable assessment",
            data=json.dumps(result, indent=2),
            file_name=f"assessment_{task_id}_{person_id}.json",
            mime="application/json",
        )
    with st.expander("Inspect the recorded skill profile"):
        st.write(person["recorded_skills"])
        st.caption(person["skills_source"] + " · " + person["workload_source"])
    with st.expander("Compare the whole sample pool"):
        st.caption(
            "A checklist across the same task requirements, not an automated employment ranking. Missing evidence is not proof of inability."
        )
        st.dataframe(
            pd.DataFrame(
                [
                    {
                        "Person": p["name"],
                        "Evidence": assess(task, p)["fit"],
                        "Headroom h/week": headroom(p),
                        "Capacity gap h/week": assess(task, p)["capacity_gap"],
                    }
                    for p in data["people"]
                ]
            ),
            hide_index=True,
            use_container_width=True,
        )

else:
    st.markdown(
        '<div class="eyebrow">UNDERSTAND THE FOUNDATION</div>', unsafe_allow_html=True
    )
    st.title("A decision is only as good as its evidence.")
    st.image(str(ROOT / "assets/architecture.svg"), use_container_width=True)
    st.subheader("Public example and enterprise implementation")
    st.dataframe(
        pd.DataFrame(
            [
                {
                    "Evidence": "Project work",
                    "Public example": "Synthetic JSON work items",
                    "Enterprise pattern": "Jira API → Object Storage → Bronze / Silver",
                },
                {
                    "Evidence": "Identity",
                    "Public example": "Fictional contributor IDs",
                    "Enterprise pattern": "Selected Fusion HCM BICC fields → Bronze / Silver identity join",
                },
                {
                    "Evidence": "Skills",
                    "Public example": "Local synthetic competency fixtures",
                    "Enterprise pattern": "On-demand HCM talent-profile lookup through OIC MCP Gateway",
                },
                {
                    "Evidence": "Workload",
                    "Public example": "Explicit synthetic weekly commitments",
                    "Enterprise pattern": "Governed planning data; actual availability confirmed separately",
                },
                {
                    "Evidence": "Assessment",
                    "Public example": "Deterministic skill checklist",
                    "Enterprise pattern": "AI DP agent interprets task and evidence; manager reviews proposal",
                },
                {
                    "Evidence": "Ontology",
                    "Public example": "Illustrative relational model in documentation",
                    "Enterprise pattern": "Separate ontology / Deep Insights exploration; not wired into the staffing flow here",
                },
            ]
        ),
        hide_index=True,
        use_container_width=True,
    )
    st.subheader("Trace one conclusion")
    st.write(
        "Jordan's sample profile records test design and quality assurance. The onboarding test-design task requests those skills. Jordan has 12 modelled hours free against an 8-hour request. Those are sufficient grounds for a review conversation, not proof of real-world availability or approval to assign the task."
    )
    with st.expander("Inspect the synthetic source data"):
        st.json(data, expanded=False)
    st.markdown(
        "See **docs/architecture.md** and **docs/demo-guide.md** in the repository for the layer boundaries, change-ingestion pattern and rehearsal sequence."
    )

st.divider()
st.caption(
    "Project Delivery Intelligence · Public synthetic demonstration · Built by Prash Barot · Human review before staffing changes"
)
