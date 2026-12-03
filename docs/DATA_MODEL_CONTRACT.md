# Data Model Contract

## Synthetic aggregate tables

The files in `data/bi_csv/` are dashboard-oriented outputs. Their purpose is to make the portfolio analysis reproducible and importable into Power BI.

Read `Data_Dictionary.csv` for the table-level field descriptions.

## Optional transactional table for DAX

The DAX measures expect a table named `ModerationDecisions` with one row per moderation decision.

| Field | Suggested type | Description |
|---|---|---|
| DecisionID | Text | Synthetic or production-safe decision identifier |
| DecisionDate | Date | Date on which the decision was finalized |
| Category | Text | Moderation policy category |
| Severity | Text | Low, Medium, High or Critical |
| ExpectedDecision | Text | Reference/QA outcome: Violation or No Violation |
| FinalDecision | Text | Production decision: Violation or No Violation |
| IsEscalated | Boolean | Whether the item was sent to senior review |
| IsOverride | Boolean | Whether QA changed the original decision |
| HandlingSeconds | Decimal | Decision handling time in seconds |
| ReviewerID | Text | Pseudonymous reviewer identifier |
| PolicyVersion | Text | Policy version used for the decision |

## Governance constraints

- Never store raw sensitive content in this portfolio repository.
- Use pseudonymous identifiers and protect re-identification keys outside the BI model.
- Document the definition of a missed severe case before publishing a KPI.
- Version policy and taxonomy changes so trends remain interpretable.
- Apply row-level security and least-privilege access in a production Power BI workspace.
