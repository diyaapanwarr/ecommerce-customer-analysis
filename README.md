# 🛒 E-Commerce Customer Behaviour Analysis

An end-to-end data analytics project analyzing customer behaviour 
for a UK-based online retail store using Python, Pandas, and Streamlit.

## 🔴 Live Demo
👉 [Click here to view the live dashboard](<your-streamlit-link-here>)

---

## 📌 Business Problem
A UK-based e-commerce company wanted to understand their customer 
base better — who their best customers are, who is at risk of 
churning, and where to focus their marketing budget for maximum ROI.

---

## 📊 Dataset
- **Source:** UCI Machine Learning Repository (via Kaggle)
- **Size:** 541,909 transactions | 4,338 customers | 37 countries
- **Period:** December 2010 – December 2011
- **Features:** InvoiceNo, StockCode, Description, Quantity, 
  InvoiceDate, UnitPrice, CustomerID, Country

---

## 🎯 What I Did

### 1. Data Cleaning
- Removed 135,080 rows with missing CustomerIDs
- Removed cancelled orders (InvoiceNo starting with 'C')
- Removed 5,268 duplicate records
- Engineered `TotalPrice` column (Quantity × UnitPrice)

### 2. Exploratory Data Analysis
- Monthly revenue trend analysis
- Top 10 countries by revenue
- Top 10 best selling products

### 3. RFM Segmentation
Segmented 4,338 customers into 7 groups based on:
- **Recency** — How recently did they purchase?
- **Frequency** — How often do they purchase?
- **Monetary** — How much do they spend?

---

## 💡 Key Business Insights

| Segment | Customers | Avg Revenue |
|---|---|---|
| Champions | 490 (11.3%) | £9,050 |
| Loyal Customers | 1,033 (23.8%) | £2,097 |
| At Risk | 465 (10.7%) | £1,655 |
| Lost Customers | 1,421 (32.8%) | £440 |

### Recommendations
1. **Champions** — Reward with loyalty programs and early product access
2. **Loyal Customers** — Upsell premium products, request referrals
3. **At Risk** — Send personalised win-back emails with discounts immediately
4. **Lost Customers** — Last-chance reactivation campaign, then deprioritize ad spend

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core analysis |
| Pandas | Data cleaning & manipulation |
| Matplotlib / Seaborn | Static visualizations |
| Plotly | Interactive charts |
| Streamlit | Web app & deployment |

---

## 📁 Project Structure

---

## 🚀 Run Locally
```bash
git clone https://github.com/yourusername/ecommerce-customer-analysis
cd ecommerce-customer-analysis
pip install -r requirements.txt
streamlit run app.py
```

---

## 👩‍💻 About Me
Built by **Diya Panwar** — CS Engineer transitioning into Data Analytics.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/diya-panwar)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/yourusername)