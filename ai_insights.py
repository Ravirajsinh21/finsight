import pandas as pd
from groq import Groq
from dotenv import load_dotenv
import os
from datetime import datetime

# Load API keys
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Load our stock data
print("📊 Loading stock data...")
df = pd.read_csv("stock_data.csv")

# Prepare a summary of the data to send to Claude
def prepare_data_summary(df):
    summary = []
    
    for symbol in df["symbol"].unique():
        stock_df = df[df["symbol"] == symbol].copy()
        
        # Calculate key metrics
        latest_close = stock_df["close"].iloc[-1]
        oldest_close = stock_df["close"].iloc[0]
        price_change = ((latest_close - oldest_close) / oldest_close) * 100
        avg_volume = stock_df["volume"].mean()
        anomaly_count = stock_df["anomaly"].sum()
        max_daily_return = stock_df["daily_return"].max()
        min_daily_return = stock_df["daily_return"].min()
        
        summary.append(f"""
        Stock: {symbol}
        - Price Change over period: {price_change:.2f}%
        - Latest Close Price: ${latest_close:.2f}
        - Average Daily Volume: {avg_volume:,.0f}
        - Number of Anomalies (>5% daily move): {anomaly_count}
        - Biggest single day gain: {max_daily_return:.2f}%
        - Biggest single day loss: {min_daily_return:.2f}%
        """)
    
    return "\n".join(summary)

def generate_ai_insights(data_summary):
    print("🤖 Generating AI insights...")
    
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    message = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"""You are a financial data analyst. Analyze the following stock data summary and provide:
                1. A brief overall market summary (2-3 sentences)
                2. Key insights for each stock (1-2 sentences each)
                3. Any notable anomalies or risk flags
                4. A brief recommendation for further investigation

                Here is the data:
                {data_summary}

                Please write in clear, professional language suitable for a business report."""
            }
        ]
    )
    
    return message.choices[0].message.content

# Save insights to a file
def save_insights(insights):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    report = f"""
=====================================
FINSIGHT AI ANALYSIS REPORT
Generated: {timestamp}
=====================================

{insights}

=====================================
Data Source: Alpha Vantage API
Pipeline: Python ETL (extract.py)
Dashboard: Tableau Public
AI Model: Claude (Anthropic)
=====================================
"""
    
    with open("ai_insights_report.txt", "w") as f:
        f.write(report)
    
    print("✅ AI insights saved to ai_insights_report.txt!")
    return report

# Run everything
data_summary = prepare_data_summary(df)
insights = generate_ai_insights(data_summary)
report = save_insights(insights)

print("\n" + report)