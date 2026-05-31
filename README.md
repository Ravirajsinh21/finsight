# FinSight — Financial Data Intelligence Platform

An end-to-end financial data pipeline that automatically fetches, validates, analyzes, and visualizes stock market data — with an AI layer that generates plain-English insights.

---

## What it does

- Extracts live stock data from Alpha Vantage API (JPM, RY, TD, BAC)
- Validates data quality : checks for missing values, negative prices, zero volume
- Detects anomalies : flags days with more than 5% price movement automatically
- Visualizes trends, volume, returns and anomalies in an interactive Tableau dashboard
- Generates AI insights : uses LLM to automatically produce a plain-English analyst report
---

## Live Links

- Tableau Dashboard: https://public.tableau.com/app/profile/ravirajsinh.mahavirsinh.jadeja/viz/FinSight-FinancialDataIntelligence/FinSightFinancialDataIntelligenceDashboard

- AI Insights Report: See ai_insights_report.txt in this repo

---

## Tech Stack

- Data Source: Alpha Vantage API
- ETL Pipeline: Python, Pandas, Requests
- Data Validation: Custom Python validation checks
- Anomaly Detection: Statistical threshold detection
- Dashboard: Tableau Public
- AI Layer: Groq LLM (llama-3.3-70b)
- Version Control: Git, GitHub
---

## How to Run

1. Clone the repo
   git clone https://github.com/Ravirajsinh21/finsight.git
   cd finsight

2. Create virtual environment
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies
   pip install requests pandas groq python-dotenv

4. Set up your .env file
   ALPHA_VANTAGE_KEY=your_key_here
   GROQ_API_KEY=your_key_here

5. Run the ETL pipeline
   python extract.py

6. Generate AI insights
   python ai_insights.py

---

## Project Structure

finsight/
   extract.py             - ETL pipeline, fetch, validate, detect anomalies
   ai_insights.py         - AI layer, generates plain English analyst report
   stock_data.csv         - Clean processed stock data
   ai_insights_report.txt - Latest AI generated report
   .gitignore             - Ignores .env and venv
   README.md              - This file

---

Built as a demonstration of end-to-end data engineering, analytics, and AI integration skills.