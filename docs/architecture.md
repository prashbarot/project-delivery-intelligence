# Evidence architecture

The application demonstrates one practical business question: **who has evidence of the required capability, and what is already using their time?**

## Four evidence boundaries

1. **Project records** describe work, its requirements, reporter and assignee. They do not establish verified employee skills.
2. **Worker identity** connects project accounts to people. Joining names without checking ambiguity can silently attach the wrong profile; a production implementation needs stable identifiers and controlled reconciliation.
3. **Talent profiles** provide recorded competency evidence. A missing record is a gap to investigate, not proof of inability or a basis for an adverse employment decision.
4. **Planning commitments** estimate capacity within a defined window. Contractual normal hours are not available hours, and an assignment count is not an effort estimate.

## Enterprise reference path

```mermaid
flowchart LR
    J[Jira task records] --> O[Object Storage landing]
    H[Fusion HCM] -->|Selected BICC identities| O
    O --> B[Bronze history and lineage]
    B --> S[Silver identity and project relationships]
    S --> A[AI DP staffing agent]
    P[Explicit workload plan] --> A
    A <-->|Read-only tool requests| M[OIC MCP Gateway]
    M <-->|Selected talent profile| H
    A --> R[Explained proposal]
    R --> U[Human review]
```

The public app replaces these remote sources with `data/portfolio.json`. There are no background calls or hidden cloud dependencies.

## Baselines and changes

A source extractor can collect new or changed issues since its last successful checkpoint and write a new JSON Lines delivery. Each line contains a complete changed issue, its stable ID, source update time and batch identity. This is an incremental delivery pattern, distinct from Delta Lake's storage format.

Bronze retains deliveries with source lineage and handles repeated delivery safely. Silver resolves the latest valid issue version using a documented ordering and tie-break rule. Deletions require an explicit source policy; timestamp polling alone does not detect every deletion. A source change must also reach the evidence used by an agent—updating a file alone does not guarantee its answer is current.

This repository documents the pattern; it does not contain a verified end-to-end Jira delta ingestion deployment.

## Agent scope and minimum necessary data

An enterprise assessment should be bound to the selected task and person. Supply checked project context and identity mappings, request only the required talent-profile fields, and retain enough trace information to explain the answer. Secrets belong in an approved credential mechanism, never in source control or notebook output.

The public `engine.assess` compares exact skill terms so the result is repeatable and easy to inspect. It does not interpret synonyms, proficiency, skill recency, domain experience or task duration. An LLM can interpret task language and explain evidence, but those conclusions need evaluation; the model should not invent requirements or evidence.

## Ontology extension

A minimal business model separates Project, Work Item and Person. `reported_by` and `assigned_to` are separate relationships, and a null assignee remains unassigned. `ontology.sql` illustrates that structure in Oracle Database using fictional data and a dedicated prefix.

Ontology discovery, enrichment and deployment are separate stages. A graph may be visible before enrichment finishes. Inspect and correct generated labels; a graph that mirrors foreign keys is not by itself a demonstration of new inferred knowledge. The separately explored Deep Insights path is not connected to this public staffing engine.

## Deployment boundary

The public repository runs locally with Python and Streamlit. The Oracle integration design is a reference for an enterprise implementation, not a deployment package. Platform support, permissions, service versions, operating costs and runtime behaviour must be validated in the target environment.

## Primary product references

- [Oracle AI Data Platform agents](https://www.oracle.com/ai-data-platform/agents/)
- [Remote MCP and other agent tools](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/agent-flow-tools.html)
- [Ontologies](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/ontology.html)
- [Deep Insights agents](https://docs.oracle.com/en/cloud/paas/ai-data-platform/aidug/deep-insights-agent.html)
