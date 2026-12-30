# EV Adoption and Charging Demand in India

Which states are adopting electric vehicles (EVs) fastest, and where is public charging stretched?

**Tools:** Python (pandas, matplotlib), PostgreSQL, Power BI

## Dashboard

### 1. Overview
![Overview](images/overview.png)

### 2. State Comparison
![State comparison](images/state_comparison.png)

### 3. Charging Gap
![Charging gap](images/charging_gap.png)

## Key findings
- EV share of registrations rose from 4.71% in 2022 to 8.05% in 2025, and is 10.51% in part-year 2026.
- Yearly EV growth was 49% (2023), 28% (2024) and 16% (2025).
- In part-year 2026, Uttar Pradesh had the most EVs and Tripura had the highest EV share.
- Chandigarh, Assam and Bihar had the most EVs (2022–2025) per charging station.

## Data
| Source | Used for |
|---|---|
| Vahan dashboard | State-wise, fuel-wise registrations, 2022–2026 |
| Press Information Bureau annexure (2025) | Public charging stations by state |

EV means `PURE EV` + `ELECTRIC(BOV)`. Hybrids are excluded.

## Data cleaning (Python)
- Split the report title from the column names
- Removed `Total` rows
- Combined five years and calculated `ev_share`

Full script: [data_cleaning.py](data_cleaning.py)

## SQL analysis
Queries are in the `sql` folder. Example: top 5 states by EV share in each year.

```sql
WITH ranked AS (
    SELECT year, state, ev_share,
           RANK() OVER (PARTITION BY year ORDER BY ev_share DESC) AS rnk
    FROM ev_registrations
)
SELECT * FROM ranked
WHERE rnk <= 5
ORDER BY year, rnk;
```

## Python charts
![EV share by year](images/ev_share_by_year.png)
![Top 10 states, 2025](images/top_states_2025.png)

## Project structure
```
Ev_adoption_analysis/
├── Datasets/
│   ├── raw/       Vahan CSVs and charger PDF
│   └── cleaned/   analysis-ready CSVs
├── images/      dashboard screenshots and charts
├── powerbi/     Power BI report
├── sql/         SQL queries
├── data_cleaning.py
├── eda.py       charts
└── README.md
```

## Limitations
- 2026 is part-year and is not comparable with full-year totals.
- Charger and registration data are from different dates.
- EVs registered before 2022 are not counted.
- EVs are not broken down by type (two-wheeler, three-wheeler, car, etc.).