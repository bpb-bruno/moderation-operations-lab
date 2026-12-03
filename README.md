# Moderation Operations Lab

A simulated analytics project for content moderation operations, combining an interactive dark dashboard, Power BI-ready datasets, operational KPIs, quality metrics, risk monitoring and taxonomy governance.

> **Portfolio project — all figures are simulated.** This repository does not contain real moderation content, personal data or proprietary company information.

[![Status](https://img.shields.io/badge/status-portfolio%20case%20study-blue)](#project-status)
[![Focus](https://img.shields.io/badge/focus-content%20moderation%20analytics%20%7C%20risk%20%7C%20governance-green)](#what-this-project-demonstrates)
[![Technologies](https://img.shields.io/badge/technologies-power%20bi%20%7C%20dax%20%7C%20javascript%20%7C%20csv-orange)](#technologies-and-tools)
[![Data](https://img.shields.io/badge/data-synthetic%20%7C%20privacy--safe-purple)](#data-and-privacy)

Portuguese version: [Português](README.pt-BR.md)

## Why this project exists

Content moderation is not only a classification problem. It is also an operational system that must balance throughput, cost, reviewer agreement, escalation capacity, policy risk and taxonomy quality.

This project demonstrates how to turn those dimensions into an explainable, reusable analytics workflow suitable for BI, AI engineering and governance-oriented portfolios.

![Operations Overview dashboard](screens/1_Operations_Overview.jpg)

## Main capabilities

- Operations overview with decision volume, escalation rate, handling time and SLA breach rate.
- Throughput and cost analysis by category.
- Quality monitoring with observed agreement, Cohen's kappa, Krippendorff's alpha and QA overrides.
- Sensitive-content and risk monitoring, including missed severe cases and severity-weighted error.
- Taxonomy diagnostics using cluster purity and ambiguous-cluster analysis.
- An interactive responsive dashboard built with vanilla HTML, CSS and JavaScript.
- CSV datasets prepared for import into Power BI.
- DAX measures for sensitive-content moderation KPIs.
- Anonymized override examples that never display moderated content.

## Repository structure

```text
.
├── README.md
├── LICENSE
├── .gitignore
├── dashboard/
│   ├── README.md
│   ├── package.json
│   ├── server.js
│   └── public/
│       ├── index.html
│       └── routes.json
├── data/
│   ├── README.txt
│   └── bi_csv/
│       ├── Overview_KPIs.csv
│       ├── Weekly_Throughput.csv
│       ├── Escalation_Category.csv
│       ├── Pressure_Points.csv
│       ├── Cost_KPIs.csv
│       ├── Handling_Time.csv
│       ├── Efficiency_Frontier.csv
│       ├── Quality_KPIs.csv
│       ├── Agreement_Category.csv
│       ├── Risk_KPIs.csv
│       ├── Missed_Severe_Weekly.csv
│       ├── Override_Log.csv
│       ├── Taxonomy_KPIs.csv
│       ├── Cluster_Purity.csv
│       ├── Ambiguous_Clusters.csv
│       ├── Taxonomy_Changes.csv
│       └── Data_Dictionary.csv
├── docs/
│   ├── PROJECT_ARCHITECTURE.md
│   ├── POWER_BI_IMPORT.md
│   ├── DATA_MODEL_CONTRACT.md
│   ├── TODO.md
│   └── TODO_original_pt-BR.md
├── powerbi/
│   ├── README.md
│   └── dax/
│       └── Sensitive_Content_Moderation_Measures.dax
└── tools/
    ├── build_bi_workbook.py
    └── requirements.txt
```

## Run the dashboard locally

The dashboard has no external runtime dependencies.

```bash
cd dashboard
npm start
```

Then open `http://localhost:3000` in a browser.

Alternatively:

```bash
node dashboard/server.js
```

The dashboard contains five sections:

1. Operations Overview
2. Throughput and Cost
3. Quality and Agreement
4. Sensitive Content and Risk
5. Taxonomy Gaps

The dark interface follows a control-room visual language: graphite background, black analytical panels, light KPI cards, purple navigation and severity colors for risk communication.

![Throughput and Cost dashboard](screens/2_Throughput_and_Cost.jpg)

## Use the datasets in Power BI

1. Download or clone the repository.
2. Open Power BI Desktop.
3. Choose **Get data > Text/CSV**.
4. Import the CSVs from `data/bi_csv/`.
5. Read `Data_Dictionary.csv` before building visuals.
6. Use `docs/POWER_BI_IMPORT.md` for the recommended report pages and relationships.
7. Use the DAX file in `powerbi/dax/` after creating or mapping the transactional moderation table.

The current CSV files are intentionally separated by analytical subject. They represent the simulated dashboard data and are not a substitute for a production fact table.

## DAX for sensitive-content moderation

The repository includes reusable measures in:

```text
powerbi/dax/Sensitive_Content_Moderation_Measures.dax
```

The measures assume a transactional table named `ModerationDecisions` with fields such as `DecisionID`, `DecisionDate`, `Severity`, `ExpectedDecision`, `FinalDecision`, `IsEscalated`, `IsOverride` and `HandlingSeconds`. Rename the table or columns in the DAX if your Power BI model uses different names.

The main KPI is **Missed Severe Content Rate**:

```text
Missed severe cases / sensitive-content cases
```

where sensitive content means `High` or `Critical` severity, and a missed case is an expected violation that was finalized as `No Violation`.

![Taxonomy Gaps dashboard](screens/4_Taxonomy_Gaps.jpg)

## Data and privacy

All values are simulated for portfolio purposes. The project does not expose the content of moderated items. Override examples contain only synthetic identifiers, shortened hashes and labels.

Do not connect this demo directly to production moderation data without adding access controls, row-level security, retention rules, privacy review, audit logging and a documented data classification process.

## Reproducibility

`tools/build_bi_workbook.py` is retained as a reproducible generator for the workbook version of the simulated data. The CSV package is the recommended Power BI input because it is simple, portable and easy to inspect in version control.

## Suggested GitHub presentation

- Add a screenshot of the dashboard to `assets/` and reference it near the top of this README.
- Add a short GIF or screen recording only if it demonstrates tab navigation or filtering.
- Keep the dataset description visible so viewers do not mistake synthetic figures for real operational results.
- Pin the repository if this project is part of your data-to-AI and governance portfolio.

## License

This project is released under the MIT License. See `LICENSE`.

## Author

Bruno P. Brito

Data generalist focused on analytics engineering, data governance, Power BI, semantic modelling, data quality and decision-support solutions.
