# Project Delivery Intelligence

**Which initiative should we staff next—and what would that decision displace?**

An applied data and AI showcase connecting project demand, recorded skills and existing commitments to a staffing proposal that a manager can review. The scenario is a fictional commerce platform balancing partner growth, billing controls, access assurance and customer retention.

![Project Delivery Intelligence: project demand, skill evidence and commitments](assets/hero.svg)

[![Checks](https://github.com/prashbarot/project-delivery-intelligence/actions/workflows/checks.yml/badge.svg)](https://github.com/prashbarot/project-delivery-intelligence/actions/workflows/checks.yml)
![Data: synthetic](https://img.shields.io/badge/data-entirely_synthetic-648775)
![License: MIT](https://img.shields.io/badge/license-MIT-d78355)

## The decision, made tangible

A launch has unassigned test-design work. One contributor has coordination expertise; another has recorded testing skills and 12 modelled hours of weekly headroom. A third has integration skills but no spare capacity. The useful outcome is an explained proposal: what the evidence supports, what remains unknown, and which existing commitments would need to move.

The public app lets you:

- Explore **four initiatives, 32 work items and eight fictional contributors**.
- Select **one task and one person**, keeping the assessment scope explicit.
- Inspect supporting competencies, missing evidence and a separate capacity check.
- Compare sample evidence across the pool without confusing a reporter with an assignee.
- Export a reviewable assessment; no assignments or HR updates are performed.

## Run the application

Python 3.11 or later. No cloud account, API key or Oracle connection is required.

```bash
git clone https://github.com/prashbarot/project-delivery-intelligence.git
cd project-delivery-intelligence
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

**A two-minute rehearsal:** open **Task assessment**, choose **Partner launch readiness → Design onboarding test cases**, evaluate **Avery Stone**, then **Jordan Ellis**. The first has no direct testing evidence; the second has the two core competencies and 12 modelled hours against an 8-hour request. Then choose **Build integration retry handling → Casey Bennett** to see skill alignment with a capacity constraint. [Full walkthrough](docs/demo-guide.md).

## Enterprise architecture explored

The private implementation explored Oracle AI Data Platform, Oracle Fusion Cloud HCM and Oracle Integration. It combined project-source ingestion and BICC-derived worker identities in Bronze/Silver, with selected competency records requested on demand through an OIC MCP Gateway. A separately tested ontology and Deep Insights path explored business concepts and task/person relationships.

![Enterprise reference architecture](assets/architecture.svg)

The public repository is a **portable synthetic illustration**. Private cloud resources, original source data, customer identity, workforce records and connection settings are excluded. The code here does not call an AI DP agent, BICC, Fusion HCM or an MCP gateway. Its matching functions are transparent, deterministic checks—not autonomous LLM agents.

| Capability | Public edition | Enterprise pattern explored |
| --- | --- | --- |
| Project evidence | Synthetic local JSON | Jira-style API records → Object Storage → Bronze/Silver |
| Worker identity | Fictional contributor IDs | Selected HCM BICC fields joined to project accounts |
| Competencies | Synthetic talent profiles | Bounded live HCM lookup through OIC MCP Gateway |
| Workload | Explicit synthetic weekly plan | A separate planning input, with availability requiring confirmation |
| Assessment | Exact comparison against stated core skills | Tool-using AI DP agent interprets task and retrieved evidence |
| Ontology | Relational example and documented boundaries | Separate ontology-backed exploration with Deep Insights |
| Source changes | Documented incremental pattern | Full Jira delta replay is not represented as a verified capability here |

## Why the distinctions matter

**Skill evidence and capacity answer different questions.** A strong skill match can still have no spare hours. A free person may lack the recorded specialist evidence the task needs. Missing evidence is not proof of inability, and assignment to an epic is not proof of delivery capacity.

**Ontology and live tools have complementary roles.** A business model can distinguish projects, tasks, assignees and reporters. Live tools can retrieve current competency evidence. The public project does not claim that ontology alone improves accuracy, that OWL reasoning is configured, or that its ontology is already integrated with the staffing agent.

**A proposal is not an action.** The app neither ranks employment eligibility nor writes assignments. A manager reviews task experience, availability and the effect on other work before deciding.

## Repository map

| Path | Purpose |
| --- | --- |
| `app.py` | Streamlit portfolio, assessment and evidence views |
| `engine.py` | Transparent evidence comparison and workload arithmetic |
| `data/portfolio.json` | Newly generated, fully synthetic public dataset |
| `assets/` | Original editable SVG visuals and app styling |
| `docs/architecture.md` | Evidence boundaries, ingestion and integration design |
| `docs/demo-guide.md` | Rehearsed comparison sequences and expected results |
| `docs/ontology.sql` | Small relational model with primary/foreign keys |
| `tests/` | Checks for scope, missing evidence, capacity and source integrity |

## Validate

```bash
python -m unittest discover -s tests -v
```

The checks include a Streamlit interaction test. They exercise the synthetic example; they are not evidence of enterprise model accuracy, operational readiness or production performance.

Built by **[Prash Barot](https://github.com/prashbarot)**. Independent demonstration; Oracle product names describe the implementation context and do not imply endorsement.
