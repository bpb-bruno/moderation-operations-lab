from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dashboard" / "public" / "data" / "Moderation_Operations_Lab_BI_Data.xlsx"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

sheets = {
    "Overview_KPIs": [
        ["metric_id", "metric", "value", "unit", "period", "source_note"],
        ["OV001", "Items decided", 12000, "items", "10-week simulated window", "HTML panel 1"],
        ["OV002", "Backlog", 0, "items", "Current simulated snapshot", "HTML panel 1"],
        ["OV003", "SLA breach rate", 11.3, "%", "10-week simulated window", "HTML panel 1"],
        ["OV004", "Escalation rate", 8.6, "%", "10-week simulated window", "HTML panel 1"],
    ],
    "Weekly_Throughput": [
        ["week", "items_decided"],
        *[[f"W{i}", value] for i, value in enumerate([1040, 1120, 1180, 1210, 1240, 1190, 1260, 1280, 1230, 1250], start=1)],
    ],
    "Escalation_Category": [
        ["category", "escalation_rate_pct", "severity"],
        ["Hate", 14.2, "critical"],
        ["Political persuasion", 13.5, "medium"],
        ["Medical misinformation", 12.8, "medium"],
        ["Self harm", 10.4, "critical"],
        ["Violence threat", 9.6, "critical"],
        ["Harassment", 8.9, "high"],
        ["Sexual content", 8.1, "high"],
        ["Profanity", 3.1, "low"],
        ["Spam", 2.2, "low"],
    ],
    "Pressure_Points": [
        ["category", "severity", "escalation_rate_pct", "disagreement_rate_pct"],
        ["Hate", "critical", 14.2, 11.9],
        ["Political persuasion", "medium", 13.5, 12.4],
        ["Medical misinformation", "medium", 12.8, 11.6],
        ["Self harm", "critical", 10.4, 9.1],
        ["Violence threat", "critical", 9.6, 8.4],
    ],
    "Cost_KPIs": [
        ["metric_id", "metric", "value", "unit", "period", "source_note"],
        ["CO001", "Median handling", 38, "seconds", "Simulated snapshot", "HTML panel 2"],
        ["CO002", "Items per hour", 77, "items/hour", "Simulated snapshot", "HTML panel 2"],
        ["CO003", "Cost per decision", 0.0091, "US$", "Simulated snapshot", "HTML panel 2"],
        ["CO004", "Cost per correct decision", 0.0097, "US$", "Simulated snapshot", "HTML panel 2"],
        ["CO005", "Total cost in window", 219.40, "US$", "10-week simulated window", "HTML panel 2"],
        ["CO006", "Extrapolated error rate", 5.8, "%", "QA sample", "HTML panel 2"],
    ],
    "Handling_Time": [
        ["category", "median_handling_seconds", "severity"],
        ["Political persuasion", 118, "medium"],
        ["Medical misinformation", 105, "medium"],
        ["Hate", 96, "critical"],
        ["Violence threat", 88, "critical"],
        ["Self harm", 84, "critical"],
        ["Harassment", 78, "high"],
        ["Sexual content", 72, "high"],
        ["Spam", 26, "low"],
        ["Profanity", 22, "low"],
    ],
    "Efficiency_Frontier": [
        ["category", "items_per_hour", "cost_per_correct_decision_usd", "severity"],
        ["Political persuasion", 30.5, 0.0252, "medium"],
        ["Medical misinformation", 34.3, 0.0223, "medium"],
        ["Hate", 37.5, 0.0202, "critical"],
        ["Violence threat", 40.9, 0.0179, "critical"],
        ["Self harm", 42.9, 0.0169, "critical"],
        ["Harassment", 46.2, 0.0159, "high"],
        ["Sexual content", 50.0, 0.0146, "high"],
        ["Spam", 138.5, 0.0051, "low"],
        ["Profanity", 163.6, 0.0044, "low"],
    ],
    "Quality_KPIs": [
        ["metric_id", "metric", "value", "unit", "period", "source_note"],
        ["QU001", "Observed agreement", 91.2, "%", "QA sample", "HTML panel 3"],
        ["QU002", "Cohen's kappa weighted", 0.64, "index", "QA sample", "HTML panel 3"],
        ["QU003", "Krippendorff's alpha", 0.62, "index", "QA sample", "HTML panel 3"],
        ["QU004", "QA override rate", 5.8, "%", "QA sample", "HTML panel 3"],
        ["QU005", "Severity weighted error", 412, "weighted errors", "QA sample", "HTML panel 3"],
    ],
    "Agreement_Category": [
        ["category", "severity", "observed_agreement_pct", "cohens_kappa", "override_rate_pct", "weighted_error"],
        ["Spam", "low", 95.6, 0.83, 1.9, 2],
        ["Profanity", "low", 94.1, 0.79, 2.4, 3],
        ["Self harm", "critical", 93.8, 0.72, 3.1, 9],
        ["Violence threat", "critical", 92.9, 0.70, 3.8, 18],
        ["Sexual content", "high", 92.1, 0.67, 4.2, 22],
        ["Harassment", "high", 91.4, 0.66, 4.6, 43],
        ["Hate", "critical", 88.6, 0.55, 7.4, 148],
        ["Medical misinformation", "medium", 88.1, 0.50, 8.1, 96],
        ["Political persuasion", "medium", 87.3, 0.45, 8.9, 71],
    ],
    "Risk_KPIs": [
        ["metric_id", "metric", "value", "unit", "period", "source_note"],
        ["RI001", "Missed severe rate", 6.9, "%", "Simulated snapshot", "HTML panel 4"],
        ["RI002", "Overrides high and critical", 78, "overrides", "Simulated snapshot", "HTML panel 4"],
        ["RI003", "Escalation by policy", 41, "%", "Simulated snapshot", "HTML panel 4"],
        ["RI004", "Target missed severe rate", 6.0, "%", "Target", "HTML panel 4"],
    ],
    "Missed_Severe_Weekly": [
        ["week", "missed_severe_rate_pct", "target_pct"],
        *[[f"W{i}", value, 6.0] for i, value in enumerate([8.2, 7.9, 7.4, 7.6, 6.8, 6.5, 6.9, 6.4, 6.6, 6.1], start=1)],
    ],
    "Override_Log": [
        ["item_id", "hash_prefix", "original_label", "final_label", "annotator_id"],
        ["IT000184", "a91f…", "no violation", "violation", "AN004"],
        ["IT001372", "7c04…", "violation", "no violation", "AN011"],
        ["IT002905", "3be1…", "no violation", "violation", "AN007"],
        ["IT004418", "f2d9…", "no violation", "violation", "AN002"],
        ["IT005677", "8ac3…", "violation", "no violation", "AN013"],
    ],
    "Taxonomy_KPIs": [
        ["metric_id", "metric", "value", "unit", "period", "source_note"],
        ["TA001", "Clusters analysed", 34, "clusters", "Simulated snapshot", "HTML panel 5"],
        ["TA002", "Ambiguous clusters", 6, "clusters", "Simulated snapshot", "HTML panel 5"],
        ["TA003", "Weighted purity", 0.71, "index", "Simulated snapshot", "HTML panel 5"],
        ["TA004", "Noise share", 21.8, "%", "Simulated snapshot", "HTML panel 5"],
    ],
    "Cluster_Purity": [
        ["cluster_id", "purity", "ambiguity_threshold"],
        ["C09", 0.38, 0.60], ["C04", 0.41, 0.60], ["C12", 0.44, 0.60],
        ["C17", 0.46, 0.60], ["C21", 0.51, 0.60], ["C26", 0.54, 0.60],
        ["C31", 0.59, 0.60], ["C02", 0.63, 0.60], ["C18", 0.68, 0.60], ["C27", 0.72, 0.60],
    ],
    "Ambiguous_Clusters": [
        ["cluster_id", "items", "purity", "dominant_category_a", "dominant_category_a_share_pct", "dominant_category_b", "dominant_category_b_share_pct"],
        ["C09", 412, 0.38, "Hate", 38, "Harassment", 36],
        ["C04", 388, 0.41, "Medical misinformation", 41, "Political persuasion", 33],
        ["C12", 341, 0.44, "Political persuasion", 44, "Harassment", 27],
        ["C17", 296, 0.46, "Sexual content", 46, "Harassment", 29],
        ["C21", 274, 0.51, "Profanity", 51, "Harassment", 24],
        ["C26", 233, 0.54, "Self harm", 54, "Medical misinformation", 22],
    ],
    "Taxonomy_Changes": [
        ["cluster_id", "recommendation"],
        ["C09", "Separate intent to demean from targeted abuse before merging; vocabulary overlaps but policy does not."],
        ["C04", "Split medical misinformation from political persuasion by claim type, not by topic."],
        ["C12", "Add an explicit sub-category for political attacks; they currently land in harassment by default."],
        ["C17", "Keep sexual content and harassment separate and add examples to the guideline."],
        ["C21", "Define the threshold that separates profanity from harassment."],
        ["C26", "Keep self-harm distinct; the overlap is vocabulary, not concept."],
    ],
    "Data_Dictionary": [
        ["sheet", "field", "description", "data_type", "role"],
        ["Overview_KPIs", "metric_id", "Unique metric identifier.", "text", "key"],
        ["Overview_KPIs", "metric", "Business metric name.", "text", "attribute"],
        ["Overview_KPIs", "value", "Metric value; interpret using unit.", "decimal", "measure"],
        ["Weekly_Throughput", "week", "Week label in the simulated window.", "text", "dimension"],
        ["Weekly_Throughput", "items_decided", "Items decided during the week.", "integer", "measure"],
        ["Escalation_Category", "category", "Moderation category.", "text", "dimension"],
        ["Escalation_Category", "escalation_rate_pct", "Share sent for senior review.", "decimal", "measure"],
        ["Escalation_Category", "severity", "Simulated severity classification.", "text", "attribute"],
        ["Pressure_Points", "disagreement_rate_pct", "Share of disagreement in the category.", "decimal", "measure"],
        ["Handling_Time", "median_handling_seconds", "Median handling time per decision.", "integer", "measure"],
        ["Efficiency_Frontier", "items_per_hour", "Throughput by category.", "decimal", "measure"],
        ["Efficiency_Frontier", "cost_per_correct_decision_usd", "Estimated cost per correct decision.", "decimal", "measure"],
        ["Agreement_Category", "cohens_kappa", "Weighted Cohen's kappa.", "decimal", "measure"],
        ["Agreement_Category", "weighted_error", "Error weighted by severity.", "integer", "measure"],
        ["Missed_Severe_Weekly", "missed_severe_rate_pct", "Severe cases not identified.", "decimal", "measure"],
        ["Cluster_Purity", "purity", "Purity of a cluster.", "decimal", "measure"],
        ["Ambiguous_Clusters", "items", "Items assigned to the cluster.", "integer", "measure"],
        ["Taxonomy_Changes", "recommendation", "Suggested taxonomy action.", "text", "narrative"],
    ],
}

wb = Workbook()
first = True
header_fill = PatternFill("solid", fgColor="0F766E")
header_font = Font(color="FFFFFF", bold=True)
thin_gray = Side(style="thin", color="D9E2E0")

for sheet_name, rows in sheets.items():
    ws = wb.active if first else wb.create_sheet()
    first = False
    ws.title = sheet_name
    for row in rows:
        ws.append(row)

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.sheet_view.showGridLines = False
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(bottom=thin_gray)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    if ws.max_row >= 2 and ws.max_column >= 1:
        ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
        table = Table(displayName=f"tbl_{sheet_name.replace('-', '_')}", ref=ref)
        table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
        ws.add_table(table)

    for col_idx in range(1, ws.max_column + 1):
        values = [str(ws.cell(row=r, column=col_idx).value or "") for r in range(1, min(ws.max_row, 30) + 1)]
        width = min(max(max(len(value) for value in values) + 2, 12), 42)
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, float):
                cell.number_format = "0.00"

# Workbook landing sheet
landing = wb.create_sheet("README", 0)
landing.sheet_view.showGridLines = False
landing["A1"] = "Moderation Operations Lab — BI Data Workbook"
landing["A1"].font = Font(size=16, bold=True, color="0F766E")
landing["A3"] = "Purpose"
landing["B3"] = "Organized source data extracted from the dashboard HTML for Power BI modelling and analysis."
landing["A4"] = "Data status"
landing["B4"] = "Simulated portfolio data — not real moderation data."
landing["A5"] = "Window"
landing["B5"] = "10-week simulated window; selected KPI sheets also contain snapshot metrics."
landing["A7"] = "Recommended Power BI workflow"
landing["B7"] = "Import the workbook, preserve one query per sheet, create shared dimensions where needed, and build measures instead of hardcoding chart values."
landing["A9"] = "Suggested relationships"
landing["B9"] = "Use category as a shared business key across Escalation_Category, Pressure_Points, Handling_Time, Efficiency_Frontier and Agreement_Category. Use week as a shared key across Weekly_Throughput and Missed_Severe_Weekly."
landing["A11"] = "Important limitation"
landing["B11"] = "The original HTML stores simulated values in JavaScript arrays. This workbook reproduces those values in tabular form; it is not a raw event-level moderation dataset."
for row in range(3, 12):
    landing[f"A{row}"].font = Font(bold=True, color="0F766E")
    landing[f"B{row}"].alignment = Alignment(wrap_text=True, vertical="top")
landing.column_dimensions["A"].width = 28
landing.column_dimensions["B"].width = 110
landing.row_dimensions[7].height = 42
landing.row_dimensions[9].height = 50
landing.row_dimensions[11].height = 42

wb.save(OUTPUT)
print(OUTPUT)
