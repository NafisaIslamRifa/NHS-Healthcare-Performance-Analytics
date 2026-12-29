# NHS Healthcare Performance & Waiting List Analytics

An end-to-end healthcare data analytics project using publicly available NHS England Referral-to-Treatment (RTT) data to investigate waiting-list trends, provider performance, treatment delays and operational challenges.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=flat&logo=microsoftexcel&logoColor=white)

## 1. Project Overview

This independent portfolio project analyses NHS healthcare performance across England using 12 months of Referral-to-Treatment (RTT) waiting-time data, covering April 2025 to March 2026.

The project demonstrates an end-to-end data analytics workflow, including data collection, cleaning, transformation, exploratory data analysis, database integration, SQL querying, KPI reporting and business intelligence.

The primary objective is to transform publicly available healthcare data into actionable insights that could support operational performance monitoring and evidence-based decision-making.

## 2. Dataset Overview

| Metric | Coverage |
|---|---:|
| Total Records | 41,515 |
| NHS Provider Codes | 152 |
| Treatment Specialties | 23 |
| Provider Regions | 7 |
| Monthly Datasets | 12 |
| Reporting Period | April 2025 – March 2026 |
| Data Source | NHS England |

### Official Data Source

[NHS England – Referral to Treatment Waiting Times Data 2025–26](https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/)

The project uses monthly Incomplete Provider datasets containing aggregated waiting-time statistics.

The dataset does not contain personally identifiable patient information. Independent-sector data are outside the selected scope of this analysis.

## 3. Business Objectives

- Analyse healthcare waiting-list trends across NHS providers.
- Evaluate performance against the 18-week RTT standard.
- Identify providers with the largest treatment backlogs.
- Investigate pathways waiting longer than 18 and 52 weeks.
- Compare healthcare performance across regions and treatment specialties.
- Monitor key performance indicators through analytical reports.
- Identify operational areas requiring further investigation.

## 4. Tools and Technologies

| Category | Tools and Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn |
| Database Management | PostgreSQL, pgAdmin 4 |
| Database Querying | SQL |
| Reporting and Analysis | Microsoft Excel |
| Business Intelligence | Power BI (planned) |
| Development Environment | Visual Studio Code |
| Version Control | Git, GitHub |

## 5. Project Architecture

```mermaid
flowchart TD
    A[NHS England Open Data] --> B[12 Monthly Excel Datasets]
    B --> C[Python Data Cleaning]
    C --> D[Data Transformation and Validation]
    D --> E[Processed Analytical Dataset]
    E --> F[Exploratory Data Analysis]
    E --> G[PostgreSQL Database]
    G --> H[SQL Business Analysis]
    E --> I[Microsoft Excel Reporting]
    E -. Planned .-> J[Power BI Dashboard]
    H --> K[Business Insights]
    I --> K
    J --> K
```

## 6. Project Implementation

### 6.1 Data Collection and Cleaning

- Consolidated 12 monthly NHS England datasets into a structured analytical dataset.
- Standardised reporting dates, provider identifiers, specialty codes and numerical fields.
- Prepared waiting-time measures for analytical reporting.
- Calculated additional performance metrics.
- Exported the processed dataset for SQL analysis and Excel reporting.

**Tools:** Python, Pandas, NumPy, OpenPyXL.

### 6.2 Exploratory Data Analysis

- Examined 41,515 records covering 152 provider codes, 23 treatment specialties and seven provider regions.
- Investigated waiting-list volumes and treatment delays.
- Examined provider-level performance and waiting-time distributions.
- Prepared analytical outputs for further investigation.

**Tools:** Python, Pandas, Matplotlib, Seaborn.

### 6.3 PostgreSQL Database Integration

- Created a PostgreSQL database named `nhs_analytics`.
- Imported the processed healthcare dataset into the `nhs_waiting_times` table.
- Verified dataset coverage using SQL aggregation queries.
- Established a structured database for further business analysis.

**Tools:** PostgreSQL, pgAdmin 4, SQL, Psycopg2.

### 6.4 Microsoft Excel Reporting

- Developed an executive summary containing key healthcare performance indicators.
- Created provider-level PivotTables to compare waiting-list volumes.
- Calculated RTT performance and target achievement status.
- Applied conditional formatting to identify below-target performance.
- Implemented reporting-month and region slicers for interactive filtering.
- Prepared provider-level visualisations.

**Tools:** Microsoft Excel, PivotTables, PivotCharts, SUMIFS, conditional formatting and slicers.

### 6.5 Power BI Dashboard — Planned

The next phase of the project will include:

- Interactive executive performance dashboard.
- NHS provider performance analysis.
- Treatment specialty analysis.
- Regional performance comparisons.
- Monthly waiting-list trends.
- DAX measures and calculated KPIs.
- Interactive slicers and drill-through reports.

## 7. Key Performance Indicators

| KPI | Description |
|---|---|
| Total Waiting Pathways | Total incomplete pathways in the selected reporting month |
| Within 18 Weeks | Pathways waiting within the 18-week threshold |
| Over 18 Weeks | Pathways exceeding 18 weeks |
| Over 52 Weeks | Pathways exceeding 52 weeks |
| RTT Performance | Percentage of waiting pathways within 18 weeks |
| RTT Standard | 92% |
| Performance Gap | Difference between actual performance and the standard |

### RTT Performance Formula

RTT Performance (%) = (Within 18 Weeks / Total Waiting Pathways) × 100

## 8. Key Findings

### March 2026 Performance Summary

| Performance Indicator | Result |
|---|---:|
| Total Waiting Pathways | 6,573,190 |
| Within 18 Weeks | 4,253,071 |
| Over 18 Weeks | 2,320,119 |
| Over 52 Weeks | 90,173 |
| RTT Performance | 64.70% |
| RTT Standard | 92.00% |
| Performance Gap | -27.30 percentage points |

### Business Insights

- Approximately 35.30% of waiting pathways exceeded the 18-week threshold in the analysed March 2026 dataset.
- More than 90,000 pathways exceeded 52 weeks.
- Observed RTT performance was 27.30 percentage points below the 92% standard.
- Differences in backlog volumes across NHS providers highlight opportunities for further operational investigation.

### Providers with the Largest Waiting Lists

| NHS Provider | Total Waiting Pathways |
|---|---:|
| Mid and South Essex NHS Foundation Trust | 173,933 |
| Manchester University NHS Foundation Trust | 165,568 |
| Royal Free London NHS Foundation Trust | 133,309 |
| Northern Care Alliance NHS Foundation Trust | 129,021 |
| Barts Health NHS Trust | 121,430 |

These results represent the selected project dataset rather than official national estimates.

## 9. SQL Analysis

### Dataset Coverage

```sql
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT provider_code) AS total_providers,
    COUNT(DISTINCT specialty_code) AS total_specialties,
    COUNT(DISTINCT region_code) AS total_regions,
    COUNT(DISTINCT reporting_month) AS total_months,
    MIN(reporting_month) AS start_date,
    MAX(reporting_month) AS end_date
FROM nhs_waiting_times;
```

### Monthly Waiting-List Performance

```sql
SELECT
    reporting_month,
    SUM(total_waiting) AS total_waiting,
    SUM(within_18_weeks) AS within_18_weeks,
    SUM(total_waiting) - SUM(within_18_weeks) AS over_18_weeks,
    SUM(over_52_weeks) AS over_52_weeks,
    ROUND(
        100.0 * SUM(within_18_weeks)
        / NULLIF(SUM(total_waiting), 0),
        2
    ) AS rtt_performance_pct
FROM nhs_waiting_times
GROUP BY reporting_month
ORDER BY reporting_month;
```

### Top 10 Providers by Waiting List

```sql
SELECT
    provider_name,
    SUM(total_waiting) AS total_waiting
FROM nhs_waiting_times
WHERE reporting_month = (
    SELECT MAX(reporting_month)
    FROM nhs_waiting_times
)
GROUP BY provider_code, provider_name
ORDER BY total_waiting DESC
LIMIT 10;
```

## 10. Repository Structure

```text
NHS-Healthcare-Performance-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── 01_data_cleaning.py
│   ├── 02_exploratory_analysis.py
│   └── 03_database_integration.py
│
├── sql/
│   ├── create_tables.sql
│   └── business_analysis.sql
│
├── excel/
│
├── dashboards/
│
├── reports/
│
├── .gitignore
├── requirements.txt
└── README.md
```

Raw and processed datasets are maintained locally. Source datasets can be downloaded from NHS England. Empty directories may not appear on GitHub.

## 11. Installation and Usage

### Step 1: Clone the Repository

```bash
git clone https://github.com/NafisaIslamRifa/NHS-Healthcare-Performance-Analytics.git

cd NHS-Healthcare-Performance-Analytics
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the Dataset

Download the 12 monthly Incomplete Provider Excel files from NHS England and place them in the `data/raw/` directory.

Check the expected filenames and worksheet names in the cleaning script before execution.

### Step 5: Run Data Cleaning

```bash
python scripts/01_data_cleaning.py
```

### Step 6: Run Exploratory Data Analysis

```bash
python scripts/02_exploratory_analysis.py
```

### Step 7: Database Integration

Create a PostgreSQL database named:

```text
nhs_analytics
```

Configure your local database connection and run:

```bash
python scripts/03_database_integration.py
```

### Step 8: Business Reporting

- Execute analytical SQL queries using PostgreSQL or pgAdmin.
- Import the processed dataset into Microsoft Excel.
- Develop KPI reports and interactive visualisations.

## 12. Methodological Considerations

- Waiting pathways do not necessarily represent unique patients.
- Each reporting month represents a waiting-list snapshot.
- Monthly waiting-list totals should not be added together to estimate unique annual pathways.
- Aggregated RTT performance is calculated using weighted pathway counts rather than averaging individual provider percentages.
- Waiting-time thresholds overlap; pathways exceeding 52 weeks are also included within the over-18-week category.
- Missing submissions, subsequent revisions and dataset coverage may affect comparisons with official national statistics.
- Waiting-list volumes alone cannot establish the causes of operational delays.

## 13. Business Recommendations

- Prioritise further investigation of providers with substantial long-wait backlogs.
- Monitor 18-week and 52-week waiting-time indicators regularly.
- Examine treatment specialties experiencing sustained waiting-list pressure.
- Investigate regional variations alongside service demand and operational capacity.
- Establish consistent performance reporting to support evidence-based decisions.

## 14. Project Status

- [x] NHS dataset collection
- [x] Data cleaning and transformation
- [x] Exploratory data analysis
- [x] PostgreSQL database integration
- [x] SQL dataset validation
- [x] Excel executive summary
- [x] Excel provider analysis
- [ ] Additional SQL business analysis
- [ ] Specialty and regional reporting
- [ ] Monthly trend reporting
- [ ] Interactive Power BI dashboard
- [ ] Final business insights report

## 15. Skills Demonstrated

- Data Cleaning and Transformation
- Exploratory Data Analysis
- Data Validation
- SQL Aggregation and Querying
- PostgreSQL Database Management
- Microsoft Excel
- PivotTables and PivotCharts
- KPI Development
- Performance Reporting
- Data Visualisation
- Business Analytics
- Healthcare Analytics
- Analytical Problem Solving
- Data Storytelling
- Git and GitHub

## 16. Future Enhancements

- Develop interactive Power BI dashboards using DAX and Power Query.
- Automate monthly dataset ingestion and report generation.
- Implement additional data-quality validation checks.
- Introduce dimensional data modelling.
- Explore time-series forecasting for healthcare waiting-list demand.
- Develop a comprehensive executive performance report.

## 17. Author

**Nafisa Islam Rifa**

- MSc Data Science — Distinction, University of Greenwich, UK.
- BSc Computer Science and Engineering — United International University.
- Interests: Data Analytics, Business Intelligence, Healthcare Analytics and Artificial Intelligence.

**GitHub:** [NafisaIslamRifa](https://github.com/NafisaIslamRifa)

## 18. Acknowledgements

- NHS England for providing publicly available healthcare performance data.
- University of Greenwich for academic and technical foundations in Data Science.

---

This is an independent data analytics portfolio project developed using publicly available NHS England data. It is not commissioned by, affiliated with or endorsed by the NHS.
