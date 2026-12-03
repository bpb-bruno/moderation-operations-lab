Moderation Operations Lab — BI CSV package

This folder contains synthetic portfolio data extracted from the dashboard outputs. It is not real moderation data and does not represent a production operation.

Power BI workflow:
1. Select Home > Get data > Text/CSV.
2. Import the CSV files required for the analysis.
3. Use Data_Dictionary.csv to understand the fields and analytical roles.
4. Create shared Category and Week dimensions if you build a normalized model.
5. Use the DAX file under powerbi/dax/ only after mapping a transactional moderation table.

All files use UTF-8 with BOM and comma delimiters for broad compatibility.
