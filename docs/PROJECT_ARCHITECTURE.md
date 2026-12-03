# Project Architecture

## System overview

The project is organized as a small portfolio system with four layers:

1. **Synthetic data layer** — CSV tables representing operational, quality, cost, risk and taxonomy outputs.
2. **BI modeling layer** — Power BI relationships, measures and visual design guidance.
3. **Presentation layer** — a static dashboard implemented with HTML, CSS and vanilla JavaScript.
4. **Governance layer** — assumptions, data dictionary, simulated-data statement, privacy boundaries and taxonomy recommendations.

```text
Synthetic CSV data
        |
        v
Power BI model + DAX measures  ------->  Executive / operational report
        |
        +------------------------------>  Moderation Operations Lab dashboard
        |
        +------------------------------>  Governance findings and taxonomy actions
```

## Dashboard pages

### Operations Overview

Shows decision volume, escalation rate, handling time, SLA breach rate, escalation by category, weekly throughput and pressure points.

### Throughput and Cost

Shows handling time, items per hour, cost per decision, cost per correct decision and the efficiency frontier.

### Quality and Agreement

Shows observed agreement, Cohen's kappa, Krippendorff's alpha and QA override behavior.

### Sensitive Content and Risk

Shows severity-weighted error, missed severe rate by week and a synthetic override log without moderated content.

### Taxonomy Gaps

Shows weak clusters, purity, ambiguous category pairs and proposed taxonomy changes.

## Design system

- Background: graphite gray.
- Analytical panels: near-black.
- KPI cards: light gray/white for fast scanning.
- Navigation accent: purple.
- Trend accent: blue.
- Severity palette: red/pink for critical, orange for high, amber for medium and green for low.
- Typography: system sans-serif stack for portability.
- Interaction: keyboard-accessible tabs with ARIA roles and reduced-motion support.

## Modeling principle

The dashboard is intentionally a presentation layer. The CSV package is intentionally decomposed into analytical outputs, while the DAX file defines how a future transactional fact table can support more robust interactive calculations.

For production implementation, use a star schema with a moderation fact table and shared dimensions for Date, Category, Severity, Reviewer and Policy version.
