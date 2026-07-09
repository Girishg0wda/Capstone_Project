# 📈 Bluestock Mutual Fund Analytics & Investment Intelligence

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite-green?logo=sqlite)
![Power BI](https://img.shields.io/badge/Dashboard-PowerBI-yellow?logo=powerbi)
![Streamlit](https://img.shields.io/badge/WebApp-Streamlit-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-blue)

An end-to-end **Mutual Fund Analytics Platform** that automates data ingestion, financial analytics, risk assessment, investment recommendations, and business intelligence dashboards using **Python, SQLite, Power BI, and Streamlit**.

---

# 🚀 Project Overview

This project demonstrates a complete financial analytics pipeline starting from raw AMFI mutual fund data to interactive dashboards.

The platform performs:

- Automated ETL Pipeline
- Historical NAV Analysis
- Financial Performance Analytics
- Risk Assessment (VaR & CVaR)
- Mutual Fund Recommendation Engine
- SQLite Data Warehouse
- Interactive Power BI Dashboard
- Streamlit Web Application

---

# 🎯 Business Problem

Investors often struggle to compare mutual funds because data is spread across multiple platforms and raw NAV data does not provide meaningful insights.

This project centralizes historical mutual fund information into a single analytics platform that automatically calculates performance metrics, evaluates investment risk, and recommends suitable funds based on objective financial indicators.

---

# 🎯 Objectives

- Build an automated ETL pipeline
- Design a Financial Data Warehouse
- Compute investment performance metrics
- Analyze investment risk
- Build a recommendation engine
- Develop interactive dashboards
- Deploy analytics using Streamlit

---

# 🏗 Solution Architecture

```text
                 AMFI NAV Data
                       │
                       ▼
             Python ETL Pipeline
                       │
                       ▼
               SQLite Database
                       │
        ┌──────────────┴──────────────┐
        ▼                             ▼
 Performance Analytics         Risk Analytics
        │                             │
        └──────────────┬──────────────┘
                       ▼
            Recommendation Engine
                       │
          ┌────────────┴─────────────┐
          ▼                          ▼
    Power BI Dashboard        Streamlit Web App
```

---

# 🛠 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python 3 |
| Data Processing | Pandas, NumPy |
| Database | SQLite |
| Visualization | Plotly, Matplotlib |
| Dashboard | Power BI |
| Web Framework | Streamlit |
| Version Control | Git & GitHub |
| IDE | VS Code |

---

# 📂 Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── db/
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   ├── compute_metrics.py
│   ├── risk_metrics.py
│   ├── recommender.py
│   └── sqlite_loader.py
│
├── notebooks/
│   └── 02_EDA.ipynb
│
├── dashboard/
│   └── Mutual_Fund_Dashboard.pbix
│
├── streamlit_app/
│
├── sql/
│
├── screenshots/
│
├── reports/
│
├── presentation/
│
├── requirements.txt
│
└── README.md
```

---

# ⚙ ETL Pipeline

The ETL workflow automates data extraction, cleaning, transformation, and storage.

```text
AMFI NAV Data
      │
      ▼
Extract
      │
      ▼
Transform
      │
      ▼
Historical NAV
      │
      ▼
Performance Metrics
      │
      ▼
Risk Metrics
      │
      ▼
SQLite Warehouse
      │
      ▼
Dashboards
```

---

# 🗄 Data Warehouse

### Dimension Tables

- dim_fund
- dim_date

### Fact Tables

- fact_nav
- fact_transactions
- fact_performance
- fact_aum

---

# 📊 Performance Metrics

The platform calculates:

- CAGR
- Annual Return
- Annualized Volatility
- Sharpe Ratio
- Sortino Ratio
- Maximum Drawdown
- Trading Days

---

# ⚠ Risk Analytics

Computed financial risk metrics:

- Historical Value at Risk (VaR)
- Conditional Value at Risk (CVaR)
- Annual Volatility
- Downside Deviation
- Worst Daily Return
- Best Daily Return

---

# 🤖 Recommendation Engine

The recommendation engine ranks mutual funds using a weighted scoring model.

| Metric | Weight |
|---------|-------:|
| CAGR | 40% |
| Sharpe Ratio | 30% |
| Low Volatility | 20% |
| Low Drawdown | 10% |

Funds with insufficient trading history are automatically excluded.

---

# 📈 Power BI Dashboard

The dashboard consists of four interactive pages.

### Executive Dashboard

- KPIs
- NAV Trends
- Category Analysis

### Performance Dashboard

- CAGR Comparison
- Performance Ranking

### Risk Dashboard

- VaR
- CVaR
- Volatility
- Drawdown

### Recommendation Dashboard

- Top Recommended Funds
- Risk vs Return
- Recommendation Score

---

# 🌐 Streamlit Web Application

The Streamlit application provides a modern web interface with:

- 🏠 Home Page
- 📊 Executive Dashboard
- 🔍 Fund Explorer
- 🤖 Recommendation Engine
- ⚠ Risk Analytics

Launch locally using:

```bash
streamlit run streamlit_app/app.py
```

---

# 📊 Project Statistics

| Metric | Value |
|---------|------:|
| Mutual Funds | 40 |
| Historical NAV Records | 84,015 |
| Investor Transactions | 50,000 |
| Power BI Dashboard Pages | 4 |
| Streamlit Pages | 5 |
| EDA Charts | 10+ |
| Performance Metrics | 7 |
| Risk Metrics | 6 |

---

# 📸 Dashboard Screenshots

## Executive Dashboard

![Executive Dashboard](screenshots/executive_dashboard.png)

---

## Performance Dashboard

![Performance Dashboard](screenshots/performance_dashboard.png)

---

## Risk Dashboard

![Risk Dashboard](screenshots/risk_dashboard.png)

---

## Recommendation Dashboard

![Recommendation Dashboard](screenshots/recommendation_dashboard.png)

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Girishg0wda/bluestock_mf_capstone.git
cd bluestock_mf_capstone
```

Create a virtual environment:

```bash
python -m venv .env
```

Activate:

Windows

```bash
.env\Scripts\activate
```

Linux / macOS

```bash
source .env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶ Run the Project

Run the ETL pipeline:

```bash
python scripts/etl_pipeline.py
```

Download historical NAV:

```bash
python scripts/live_nav_fetch.py
```

Compute performance metrics:

```bash
python scripts/compute_metrics.py
```

Generate risk metrics:

```bash
python scripts/risk_metrics.py
```

Generate recommendations:

```bash
python scripts/recommender.py
```

Load SQLite database:

```bash
python scripts/sqlite_loader.py
```

Launch Streamlit:

```bash
streamlit run streamlit_app/app.py
```

---

# 📚 Key Learnings

- Financial Data Engineering
- ETL Pipeline Automation
- SQLite Data Warehouse Design
- Financial Performance Analytics
- Portfolio Risk Analysis
- Recommendation Systems
- Business Intelligence with Power BI
- Interactive Analytics using Streamlit

---

# 🔮 Future Enhancements

- Live NAV API Integration
- Portfolio Optimization (Markowitz)
- Monte Carlo Simulation
- Machine Learning-based Fund Recommendations
- Cloud Deployment
- FastAPI REST API
- Automated Email Reports

---

# 👨‍💻 Author

**Girisha S R**

AI & ML Engineer | Python Developer | Data Analytics Enthusiast

- GitHub: https://github.com/Girishg0wda/BLUESTOCK-MF-ANALYTICS
- LinkedIn: https://www.linkedin.com/in/girisha-s-r

---

# ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.