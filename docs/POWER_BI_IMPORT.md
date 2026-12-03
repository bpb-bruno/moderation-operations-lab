# Power BI Import and Report Setup

## 1. Import the simulated data

In Power BI Desktop:

1. Select **Home > Get data > Text/CSV**.
2. Import the files from `data/bi_csv/`.
3. Set the delimiter to comma if Power BI does not detect it automatically.
4. Confirm UTF-8 encoding.
5. Keep the tables as separate analytical outputs unless you are creating a normalized model.

## 2. Recommended report pages

### Page 1 — Operations Overview

Use cards for:

- Items decided
- Escalation rate
- Median handling time
- SLA breach rate

Use a horizontal bar chart for escalation rate by category and an area/line chart for weekly throughput. Add a table for pressure points.

### Page 2 — Throughput and Cost

Use cards for median handling, items per hour, cost per decision and cost per correct decision. Add a category bar chart and a scatter plot for the efficiency frontier.

### Page 3 — Quality and Agreement

Use cards for observed agreement, Cohen's kappa, Krippendorff's alpha and QA override rate. Add category-level alpha and an agreement table.

### Page 4 — Sensitive Content and Risk

Use the DAX measures in `powerbi/dax/Sensitive_Content_Moderation_Measures.dax` for a transactional model. With the current aggregate CSVs, use `Risk_KPIs.csv` and `Missed_Severe_Weekly.csv` for the static portfolio view.

### Page 5 — Taxonomy Gaps

Use purity, ambiguous clusters and taxonomy changes to create an action-oriented governance page.

## 3. Suggested relationships for an expanded model

For a production-style model, create:

```text
DimDate[Date]             1 ---- *  ModerationDecisions[DecisionDate]
DimCategory[Category]     1 ---- *  ModerationDecisions[Category]
DimSeverity[Severity]     1 ---- *  ModerationDecisions[Severity]
DimReviewer[ReviewerID]   1 ---- *  ModerationDecisions[ReviewerID]
DimPolicy[PolicyVersion]  1 ---- *  ModerationDecisions[PolicyVersion]
```

Use single-direction relationships from dimensions to facts. Avoid many-to-many relationships unless a documented bridge table is required.

## 4. Theme guidance

Use a dark theme with:

```text
Canvas: #777777
Panel: #050505
Card: #F4F4F4
Purple navigation: #9B78E8
Blue trend: #4DA3FF
Critical: #B93855
High: #FF8A46
Medium: #D2AE00
Low: #18A957
```

Keep red and pink reserved for exceptions and severe-risk communication. Do not use the critical color for ordinary series.

## 5. Important limitation

The repository contains synthetic aggregate outputs. The DAX measures require a transactional table with row-level fields. Do not infer that the aggregate CSVs are a production-ready moderation data model.
