import streamlit as st
import pandas as pd
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(page_title="E-Commerce Customer Analysis", page_icon="🛒", layout="wide")

# Title
st.title("🛒 E-Commerce Customer Behaviour Analysis")
st.markdown("**An end-to-end customer analytics dashboard built with Python & Streamlit**")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv', encoding='ISO-8859-1')
    df = df.dropna(subset=['CustomerID'])
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
    df = df[df['Quantity'] > 0]
    df = df[df['UnitPrice'] > 0]
    df['CustomerID'] = df['CustomerID'].astype(int)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    df['Month'] = df['InvoiceDate'].dt.to_period('M').astype(str)
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
countries = ['All'] + sorted(df['Country'].unique().tolist())
selected_country = st.sidebar.selectbox("Select Country", countries)

if selected_country != 'All':
    df = df[df['Country'] == selected_country]

# KPI Cards
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"£{df['TotalPrice'].sum():,.0f}")
col2.metric("Total Orders", f"{df['InvoiceNo'].nunique():,}")
col3.metric("Total Customers", f"{df['CustomerID'].nunique():,}")
col4.metric("Total Products", f"{df['StockCode'].nunique():,}")

st.markdown("---")

# Monthly Revenue Trend
st.subheader("📈 Monthly Revenue Trend")
monthly = df.groupby('Month')['TotalPrice'].sum().reset_index()
fig1 = px.line(monthly, x='Month', y='TotalPrice',
               markers=True, color_discrete_sequence=['steelblue'])
fig1.update_layout(xaxis_title="Month", yaxis_title="Revenue (£)")
st.plotly_chart(fig1, use_container_width=True)

st.markdown("---")

# Top Countries and Top Products side by side
col1, col2 = st.columns(2)

with col1:
    st.subheader("🌍 Top 10 Countries by Revenue")
    top_countries = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10).reset_index()
    fig2 = px.bar(top_countries, x='TotalPrice', y='Country',
                  orientation='h', color_discrete_sequence=['steelblue'])
    fig2.update_layout(xaxis_title="Revenue (£)", yaxis_title="")
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("🏆 Top 10 Best Selling Products")
    top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10).reset_index()
    fig3 = px.bar(top_products, x='Quantity', y='Description',
                  orientation='h', color_discrete_sequence=['seagreen'])
    fig3.update_layout(xaxis_title="Quantity Sold", yaxis_title="")
    st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# RFM Analysis
st.subheader("👥 RFM Customer Segmentation")

reference_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
rfm = df.groupby('CustomerID').agg(
    Recency=('InvoiceDate', lambda x: (reference_date - x.max()).days),
    Frequency=('InvoiceNo', 'nunique'),
    Monetary=('TotalPrice', 'sum')
).reset_index()

rfm['R_Score'] = pd.qcut(rfm['Recency'], q=4, labels=[4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=4, labels=[1,2,3,4])
rfm['M_Score'] = pd.qcut(rfm['Monetary'].rank(method='first'), q=4, labels=[1,2,3,4])

def segment_customer(row):
    r, f, m = int(row['R_Score']), int(row['F_Score']), int(row['M_Score'])
    if r == 4 and f == 4 and m == 4:
        return 'Champions'
    elif r >= 3 and f >= 3:
        return 'Loyal Customers'
    elif r == 4 and f <= 2:
        return 'New Customers'
    elif r >= 3 and f <= 2:
        return 'Potential Loyalists'
    elif r == 2 and f >= 3:
        return 'At Risk'
    elif r <= 2 and f <= 2 and m >= 3:
        return 'Big Spenders at Risk'
    else:
        return 'Lost Customers'

rfm['Segment'] = rfm.apply(segment_customer, axis=1)

# Segment charts
col1, col2 = st.columns(2)

with col1:
    seg_counts = rfm['Segment'].value_counts().reset_index()
    seg_counts.columns = ['Segment', 'Count']
    fig4 = px.pie(seg_counts, names='Segment', values='Count',
                  title='Customer Distribution by Segment',
                  color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig4, use_container_width=True)

with col2:
    seg_revenue = rfm.groupby('Segment')['Monetary'].sum().sort_values(ascending=False).reset_index()
    fig5 = px.bar(seg_revenue, x='Monetary', y='Segment',
                  orientation='h', title='Revenue by Segment',
                  color_discrete_sequence=['steelblue'])
    fig5.update_layout(xaxis_title="Revenue (£)", yaxis_title="")
    st.plotly_chart(fig5, use_container_width=True)

# RFM Scatter
st.subheader("🔵 Recency vs Monetary Value")
fig6 = px.scatter(rfm, x='Recency', y='Monetary', color='Segment',
                  size='Frequency', hover_data=['CustomerID'],
                  color_discrete_sequence=px.colors.qualitative.Set2)
fig6.update_layout(xaxis_title="Recency (Days)", yaxis_title="Monetary Value (£)")
st.plotly_chart(fig6, use_container_width=True)

st.markdown("---")

# Business Insights
st.subheader("💡 Business Insights & Recommendations")

col1, col2 = st.columns(2)
with col1:
    st.success("🏆 **Champions (11.3%)** — Avg £9,050 revenue. Reward with loyalty programs and early product access.")
    st.info("💙 **Loyal Customers (23.8%)** — Avg £2,097 revenue. Upsell premium products and request referrals.")
    st.warning("⚠️ **At Risk (10.7%)** — Send personalised win-back emails with discounts immediately.")

with col2:
    st.info("🌱 **New Customers** — Onboard with welcome offers to convert into Loyal Customers.")
    st.warning("💸 **Big Spenders at Risk** — High value but disengaged. Priority for reactivation campaigns.")
    st.error("❌ **Lost Customers (32.8%)** — Last-chance reactivation campaign, then deprioritize ad spend.")

st.markdown("---")
st.markdown("Built by **Diya Panwar** | [LinkedIn](https://www.linkedin.com/in/diyaapanwarr) | [GitHub](https://github.com/diyaapanwarr)")