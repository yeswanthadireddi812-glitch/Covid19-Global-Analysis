\# COVID-19 Global Data Analysis Dashboard



\## Project Overview

An end-to-end Data Analytics project that analyzes global COVID-19 data using Python, MySQL, Microsoft Excel and Power BI.



The project explores reported COVID-19 cases, deaths, country-level statistics and continent-level trends through data cleaning, SQL analysis and interactive dashboards.



\## Project Objectives

\- Clean and prepare COVID-19 datasets.

\- Analyze cases and deaths across countries and continents.

\- Identify the top 10 countries by cases and deaths.

\- Calculate the case fatality rate.

\- Build Excel and Power BI dashboards for data visualization.



\## Technologies Used

\- \*\*Python:\*\* Data cleaning, analysis and visualization.

\- \*\*Pandas:\*\* Data manipulation.

\- \*\*MySQL:\*\* Database storage and SQL analysis.

\- \*\*Microsoft Excel:\*\* Reporting and dashboard creation.

\- \*\*Power BI:\*\* Interactive dashboards, DAX measures, charts and slicers.

\- \*\*Git and GitHub:\*\* Version control and project hosting.



\## Project Structure



```text

COVID19-Global-Analysis/

│

├── dashboard/

│   └── COVID19\_Global\_Analysis\_Dashboard.pbix

│

├── reports/

│   ├── COVID19\_Global\_Analysis.xlsx

│   ├── latest\_country\_statistics.csv

│   ├── monthly\_cases.png

│   ├── monthly\_deaths.png

│   ├── top\_10\_cases.png

│   ├── top\_10\_deaths.png

│   └── other analysis reports

│

├── scripts/

│   ├── clean\_data.py

│   ├── eda\_analysis.py

│   ├── visualization.py

│   ├── prepare\_mysql\_data.py

│   ├── export\_sql\_data.py

│   └── other scripts

│

└── .gitignore

```



\## Key Project Results



| Metric | Result |

|---|---:|

| Countries / records in Excel report | 237 |

| Total reported cases | 779,216,969 |

| Total reported deaths | 7,115,052 |

| Overall case fatality rate | 0.91% |



\*These totals reflect the country-level records used in this project.\*



\## Power BI Dashboard Features

\- Total Cases KPI

\- Total Deaths KPI

\- Case Fatality Rate KPI

\- Total Countries KPI

\- Top 10 Countries by Cases

\- Top 10 Countries by Deaths

\- Cases by Continent

\- Case Fatality Rate by Continent

\- Cases by Continent Pie Chart

\- Continent and Country slicers



\## Excel Dashboard

The Excel workbook includes KPI cards, formatted country statistics and charts for the top countries by cases and deaths.



\## How to Run the Python Scripts



1\. Clone this repository.

2\. Install the required Python packages.

3\. Install and configure MySQL if you want to run the database workflow.

4\. Obtain the source COVID-19 datasets separately; large CSV files are excluded from this repository.

5\. Run the scripts from the project root directory.



Example:



```bash

python scripts/clean\_data.py

python scripts/eda\_analysis.py

python scripts/visualization.py

```



\## Author

\*\*Yeswanth\*\*



GitHub: \[yeswanthadireddi812-glitch](https://github.com/yeswanthadireddi812-glitch)



\## Project Repository

\[COVID19-Global-Analysis](https://github.com/yeswanthadireddi812-glitch/Covid19-Global-Analysis)



\## Power BI Dashboard Preview



!\[COVID-19 Power BI Dashboard](screenshots/powerbi\_dashboard.png)

