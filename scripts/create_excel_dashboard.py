
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

FILE = "reports/COVID19_Global_Analysis.xlsx"

print("Loading COVID-19 data...")

wb = load_workbook(FILE)
ws = wb["COVID19_Global_Analysis"]

# Read country data
headers = [cell.value for cell in ws[1]]
records = []

for row in ws.iter_rows(min_row=2, values_only=True):
    records.append(dict(zip(headers, row)))

# Remove existing dashboard if rerunning
if "Dashboard" in wb.sheetnames:
    del wb["Dashboard"]

dash = wb.create_sheet("Dashboard", 0)

# Dashboard title
dash.merge_cells("A1:J2")
dash["A1"] = "COVID-19 GLOBAL ANALYSIS DASHBOARD"
dash["A1"].font = Font(size=20, bold=True, color="FFFFFF")
dash["A1"].fill = PatternFill("solid", fgColor="17365D")
dash["A1"].alignment = Alignment(horizontal="center", vertical="center")
dash.row_dimensions[1].height = 30
dash.row_dimensions[2].height = 20

# Calculate KPIs
valid = [
    r for r in records
    if r["total_cases"] is not None
    and r["total_deaths"] is not None
]

countries = len(records)
total_cases = sum(r["total_cases"] for r in valid)
total_deaths = sum(r["total_deaths"] for r in valid)
death_rate = (total_deaths / total_cases * 100) if total_cases else 0

# KPI cards
kpis = [
    ("A4:B4", "A5:B6", "TOTAL COUNTRIES", countries),
    ("C4:D4", "C5:D6", "TOTAL CASES", total_cases),
    ("E4:F4", "E5:F6", "TOTAL DEATHS", total_deaths),
    ("G4:H4", "G5:H6", "CASE FATALITY RATE", death_rate / 100),
]

for title_range, value_range, label, value in kpis:
    dash.merge_cells(title_range)
    dash.merge_cells(value_range)

    title_cell = dash[title_range.split(":")[0]]
    value_cell = dash[value_range.split(":")[0]]

    title_cell.value = label
    title_cell.font = Font(bold=True, color="FFFFFF", size=11)
    title_cell.fill = PatternFill("solid", fgColor="4472C4")
    title_cell.alignment = Alignment(horizontal="center")

    value_cell.value = value
    value_cell.font = Font(bold=True, color="17365D", size=18)
    value_cell.fill = PatternFill("solid", fgColor="D9EAF7")
    value_cell.alignment = Alignment(horizontal="center", vertical="center")

    if label == "CASE FATALITY RATE":
        value_cell.number_format = "0.00%"
    else:
        value_cell.number_format = "#,##0"

# Prepare top 10 cases
top_cases = sorted(
    [r for r in records if r["total_cases"] is not None],
    key=lambda x: x["total_cases"],
    reverse=True
)[:10]

# Prepare top 10 deaths
top_deaths = sorted(
    [r for r in records if r["total_deaths"] is not None],
    key=lambda x: x["total_deaths"],
    reverse=True
)[:10]

# Write chart source data
dash["A9"] = "Country"
dash["B9"] = "Total Cases"

for i, r in enumerate(top_cases, start=10):
    dash.cell(i, 1, r["country"])
    dash.cell(i, 2, r["total_cases"])

dash["D9"] = "Country"
dash["E9"] = "Total Deaths"

for i, r in enumerate(top_deaths, start=10):
    dash.cell(i, 4, r["country"])
    dash.cell(i, 5, r["total_deaths"])

# Style chart data headers
for cell in ["A9", "B9", "D9", "E9"]:
    dash[cell].font = Font(bold=True, color="FFFFFF")
    dash[cell].fill = PatternFill("solid", fgColor="4472C4")

# Cases chart
chart1 = BarChart()
chart1.type = "bar"
chart1.style = 10
chart1.title = "Top 10 Countries - Total Cases"
chart1.y_axis.title = "Country"
chart1.x_axis.title = "Total Cases"
chart1.height = 9
chart1.width = 17

data = Reference(dash, min_col=2, min_row=9, max_row=19)
cats = Reference(dash, min_col=1, min_row=10, max_row=19)
chart1.add_data(data, titles_from_data=True)
chart1.set_categories(cats)
chart1.legend = None
dash.add_chart(chart1, "A21")

# Deaths chart
chart2 = BarChart()
chart2.type = "bar"
chart2.style = 11
chart2.title = "Top 10 Countries - Total Deaths"
chart2.y_axis.title = "Country"
chart2.x_axis.title = "Total Deaths"
chart2.height = 9
chart2.width = 17

data = Reference(dash, min_col=5, min_row=9, max_row=19)
cats = Reference(dash, min_col=4, min_row=10, max_row=19)
chart2.add_data(data, titles_from_data=True)
chart2.set_categories(cats)
chart2.legend = None
dash.add_chart(chart2, "J21")

# Formatting
for col in range(1, 11):
    dash.column_dimensions[get_column_letter(col)].width = 18

dash.sheet_view.showGridLines = False
dash.freeze_panes = "A9"

dash.merge_cells("A40:J41")
dash["A40"] = (
    "Note: KPIs use the latest available record for each country. "
    "Reporting dates may differ between countries. "
    "Case fatality rate = total deaths / total cases."
)
dash["A40"].alignment = Alignment(wrap_text=True, vertical="center")
dash["A40"].font = Font(italic=True, color="666666", size=10)

wb.save(FILE)
wb.close()

print("===================================")
print("COVID-19 DASHBOARD CREATED!")
print("Total countries:", countries)
print("Total cases:", f"{total_cases:,.0f}")
print("Total deaths:", f"{total_deaths:,.0f}")
print("Case fatality rate:", f"{death_rate:.2f}%")
print("Dashboard worksheet: Dashboard")
print("Saved:", FILE)
print("===================================")
