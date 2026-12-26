Marketing Campaign Sales Analysis

An exploratory data analysis (EDA) and interactive dashboard built with Python and Streamlit to evaluate the effectiveness of three retail promotional campaigns across 137 store locations.

Project Overview

Businesses run multiple promotional campaigns without always knowing which one truly drives higher revenue. This project analyzes 4 weeks of retail sales data (548 records across 10 regional markets and 3 market sizes) to compare promotion performance and support data-driven marketing budget decisions.

Key Insights

• Top-Performing Campaign: Promotion 1 generated the highest average weekly sales ($58.1K), outperforming Promotion 3 ($55.4K) and Promotion 2 ($47.3K).
• Market Segmentation: Analyzed sales distribution across Small, Medium, and Large market sizes as well as store age to identify consistent revenue patterns.

Project Structure

• marketing_analysis.py – Data cleaning, statistical analysis, and exploratory visualizations.
• dashboard.py – Interactive Streamlit web application to explore promotion metrics.
• WA_Marketing-Campaign.csv – Retail campaign dataset (548 records).

Tech Stack

• Language: Python
• Data Manipulation & Analysis: Pandas
• Data Visualization: Matplotlib, Seaborn
• Web Dashboard: Streamlit

How to Run Locally

1. Clone this repository:bash
git clone https://github.com/sofiyafathima16-sketch/marketing-campaign-sales-analysis.git
Use code with caution.
2. Install required libraries:bash
pip install pandas matplotlib seaborn streamlit
Use code with caution.
3. Run the Streamlit dashboard:bash
streamlit run dashboard.py
Use code with caution.
