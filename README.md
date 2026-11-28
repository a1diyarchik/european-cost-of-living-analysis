
# 🌍 European Cost of Living & Affordability Analytics

**Live Dashboard:** [Explore the Interactive Dashboard](https://european-cost-of-living-analytics.streamlit.app)

An end-to-end data analytics project exploring the relationship
between consumer price levels, net earnings, and purchasing
power across European countries using official Eurostat data.

## 📌 Project Overview

The objective of this project is to investigate economic
affordability across Europe by analyzing historical price
levels, income differences, and consumer expenditure categories.

The project covers the complete data analytics lifecycle,
from data collection and preprocessing to statistical analysis,
SQL queries, data visualization, and interactive dashboard
development.

## 🖥️ Dashboard Preview

![Dashboard Overview](screenshots/01_overview.png)

## 🎯 Research Questions

- Which European countries have the lowest price levels?
- Which countries offer the highest price-adjusted earnings?
- How have relative price levels changed between 2014 and 2025?
- What is the relationship between income and consumer prices?
- How do consumer price categories differ across countries?

## 📊 Dataset Overview

All datasets were obtained from Eurostat,
the official statistical office of the European Union.

| Dataset | Raw Records | Cleaned Records |
|---|---:|---:|
| Price Level Indices | 516 | 444 |
| Annual Net Earnings | 199,986 | 368 |
| Consumer Price Levels | 154,743 | 720 |

### Data Sources

- [Price Level Indices](https://ec.europa.eu/eurostat/databrowser/view/tec00120/default/table?lang=en)
- [Annual Net Earnings](https://ec.europa.eu/eurostat/databrowser/view/earn_nt_net/default/table?lang=en)
- [Consumer Price Levels](https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind_1/default/table?lang=en)

### Data Coverage

- 37 countries with general price level data
- 32 countries with integrated historical income and price data
- 368 integrated observations
- Historical period: 2014–2025
- Consumer category coverage: 2022–2025

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical computations |
| SQL | Data querying and analysis |
| SQLite | Relational database |
| Matplotlib | Statistical visualization |
| Seaborn | Exploratory data analysis |
| SciPy | Statistical analysis |
| Plotly | Interactive visualizations |
| Streamlit | Interactive web dashboard |
| Git & GitHub | Version control and documentation |

## 🔄 Data Analytics Workflow

1. Data Collection
2. Data Inspection
3. Data Cleaning and Preprocessing
4. Data Integration
5. Feature Engineering
6. Exploratory Data Analysis
7. Statistical Analysis
8. SQL Analysis
9. Interactive Dashboard Development

## 🧹 Data Cleaning

The preprocessing pipeline includes:

- Removal of irrelevant columns
- Standardization of column names
- Missing value inspection
- Duplicate detection
- Filtering by country and year
- Currency standardization through source filtering
- Selection of comparable earnings profiles
- Preservation of Eurostat observation flags

The cleaned datasets were merged using country codes
and reference years.

## 📐 Methodology

### Monthly Net Earnings

Monthly Net Earnings = Annual Net Earnings / 12

### Price-Adjusted Earnings

Price-Adjusted Earnings =
Monthly Net Earnings / Price Level Index × 100

The price level index uses the European Union average
as its reference value (EU = 100).

The earnings profile represents a single worker without
children earning 100% of the average wage.

## 📈 Key Findings

### Statistical Summary — 2025

Based on 27 countries with matched income and price data:

| Indicator | Result |
|---|---:|
| Average Monthly Net Earnings | €2,371.84 |
| Average Price Level Index | 97.94 |
| Average Price-Adjusted Monthly Earnings | 2,342.02 |
| Pearson Correlation | 0.946 |
| P-value | 9.71652 × 10⁻¹⁴ |

### Countries with the Highest Price-Adjusted Earnings

| Country | Monthly Net Earnings (EUR) | Price-Adjusted Earnings |
|---|---:|---:|
| Luxembourg | 4,656.38 | 3,540.97 |
| Austria | 3,528.91 | 3,122.93 |
| Netherlands | 3,399.45 | 2,940.70 |
| Ireland | 3,918.90 | 2,877.31 |
| Germany | 3,044.56 | 2,811.23 |

### Main Insights

- A strong positive linear relationship was observed
  between income and consumer price levels.
- Higher nominal salaries do not necessarily translate
  into proportionally higher purchasing power.
- Luxembourg recorded the highest price-adjusted
  monthly earnings among countries with matched data in 2025.
- Bulgaria, Romania, and Poland had some of the lowest
  price levels within the matched 2025 dataset.

## 📉 Exploratory Data Analysis

### Cost of Living Ranking

![Cost of Living](visualizations/01_cost_of_living.png)

### Monthly Net Earnings

![Monthly Earnings](visualizations/02_monthly_earnings.png)

### Purchasing Power Comparison

![Purchasing Power](visualizations/03_purchasing_power.png)

### Historical Price Level Trends

![Price Trends](visualizations/04_price_trends.png)

### Income vs Cost of Living

![Correlation Analysis](visualizations/05_income_vs_prices.png)

### Consumer Price Comparison

![Consumer Heatmap](visualizations/06_consumer_heatmap.png)

## 🗄️ SQL Analysis

A SQLite database was developed to store and query
the processed economic datasets.

The database contains four tables:

- price_levels
- net_earnings
- consumer_prices
- affordability

Eight analytical SQL queries were implemented, covering:

- Country rankings
- Purchasing power analysis
- Annual economic trends
- Price level comparisons
- Historical changes
- Consumer category analysis
- Year-over-year earnings growth

SQL techniques include:

- JOIN
- GROUP BY
- Aggregate functions
- Common Table Expressions (CTEs)
- Window functions
- DENSE_RANK()
- LAG()

SQL queries are available in [analysis.sql](sql/analysis.sql).

## 🌐 Interactive Dashboard

The Streamlit dashboard includes five sections.

### 1. Overview

![Overview](screenshots/01_overview.png)

### 2. Income and Purchasing Power

![Purchasing Power](screenshots/02_purchasing_power.png)

### 3. Historical Trends

![Historical Trends](screenshots/03_historical_trends.png)

### 4. Consumer Prices

![Consumer Prices](screenshots/04_consumer_prices.png)

### 5. Data Explorer

![Data Explorer](screenshots/05_data_explorer.png)

Dashboard features include:

- Interactive European choropleth map
- Country and year filters
- Key performance indicators
- Interactive charts
- Consumer price heatmap
- CSV data export

## 📁 Project Structure

```text
european-cost-of-living-analysis/
├── .streamlit/
│   └── config.toml
├── data/
│   ├── raw/
│   └── processed/
├── database/
├── sql/
│   ├── analysis.sql
│   └── results/
├── src/
│   ├── data_inspection.py
│   ├── data_cleaning.py
│   ├── data_integration.py
│   ├── exploratory_analysis.py
│   ├── create_database.py
│   └── sql_analysis.py
├── visualizations/
├── screenshots/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Usage

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the data processing pipeline

```bash
python src/data_inspection.py
python src/data_cleaning.py
python src/data_integration.py
python src/exploratory_analysis.py
python src/create_database.py
python src/sql_analysis.py
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## ⚠️ Limitations

- Country coverage varies across datasets and years.
- Country averages are unweighted.
- Price-adjusted earnings are a relative purchasing
  power measure, not actual disposable savings.
- Relative price level changes do not directly measure inflation.
- Statistical correlation does not imply causation.
- The results do not represent individual student budgets.

## 🔮 Future Improvements

- Automated data collection using the Eurostat API
- Additional housing and rental market analysis
- Automated data validation and testing
- Student affordability index
- Integration of unemployment and taxation indicators

## 👨‍💻 Author

**Aldiyar Nassyrov**

Computer Science Student | Aspiring Data Analyst

Interests: Data Analytics, Data Science,
Business Intelligence and Data Visualization.

## 📚 Data Source

Eurostat — European Commission

https://ec.europa.eu/eurostat/
