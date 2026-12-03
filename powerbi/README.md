# Power BI Assets

This directory contains Power BI-oriented documentation and DAX measures for the Moderation Operations Lab.

## DAX file

Open `dax/Sensitive_Content_Moderation_Measures.dax` and copy the measures into Power BI Desktop through **Modeling > New measure**.

The file includes:

- Total Decisions
- Sensitive Content Decisions
- Missed Sensitive Content Decisions
- Missed Severe Content Rate
- Sensitive Escalation Rate
- Sensitive Override Rate
- Average Sensitive Handling Time
- Severity Weighted Error
- Target and status measures

The measures are written for a transactional table named `ModerationDecisions`. Rename the table or fields if your model differs.

The aggregate CSVs in `data/bi_csv/` do not contain one row per decision, so the DAX file is a model contract for the next iteration rather than a direct calculation over every aggregate table.
