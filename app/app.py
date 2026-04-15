# import streamlit as st
# import pandas as pd
# from src.data_cleaning import clean_data
# from src.rfm_analysis import create_rfm, segment_customers

# st.set_page_config(page_title="Customer Segmentation", layout="wide")

# st.title("🛒 Customer Segmentation Dashboard")

# # Load Data
# df = pd.read_csv("data/online_retail.csv")
# df = clean_data(df)

# rfm = create_rfm(df)
# rfm = segment_customers(rfm)

# # Sidebar Filters
# st.sidebar.header("Filters")
# segment_filter = st.sidebar.multiselect(
#     "Select Segment",
#     options=rfm['Segment'].unique(),
#     default=rfm['Segment'].unique()
# )

# filtered_rfm = rfm[rfm['Segment'].isin(segment_filter)]

# # KPIs
# col1, col2, col3 = st.columns(3)

# col1.metric("Total Customers", len(filtered_rfm))
# col2.metric("Avg Monetary", round(filtered_rfm['Monetary'].mean(), 2))
# col3.metric("Avg Frequency", round(filtered_rfm['Frequency'].mean(), 2))

# # Charts
# st.subheader("Customer Segmentation Count")
# st.bar_chart(filtered_rfm['Segment'].value_counts())

# st.subheader("Top Customers by Spending")
# top_customers = filtered_rfm.sort_values(by="Monetary", ascending=False).head(10)
# st.dataframe(top_customers)





import streamlit as st
import pandas as pd
from src.data_cleaning import clean_data
from src.rfm_analysis import create_rfm, segment_customers

# Page config
st.set_page_config(page_title="Customer Analytics Dashboard", layout="wide")

# Custom CSS (🔥 Makes it look professional)
st.markdown("""
    <style>
        .main {
            background-color: #0E1117;
        }
        .stMetric {
            background-color: #1E1E1E;
            padding: 15px;
            border-radius: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("📊 Customer Analytics Dashboard")

# Load Data
df = pd.read_csv("data/online_retail.csv")
df = clean_data(df)

rfm = create_rfm(df)
rfm = segment_customers(rfm)

# Sidebar
st.sidebar.header("🔍 Filters")

segment_filter = st.sidebar.multiselect(
    "Select Customer Segment",
    options=rfm['Segment'].unique(),
    default=rfm['Segment'].unique()
)

filtered_rfm = rfm[rfm['Segment'].isin(segment_filter)]

# ---------------- KPI SECTION ----------------
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("👥 Total Customers", len(filtered_rfm))
col2.metric("💰 Avg Spending", round(filtered_rfm['Monetary'].mean(), 2))
col3.metric("🔁 Avg Frequency", round(filtered_rfm['Frequency'].mean(), 2))
col4.metric("⏱ Avg Recency", round(filtered_rfm['Recency'].mean(), 2))

# ---------------- CHARTS ----------------
st.markdown("---")
st.subheader("📊 Customer Segmentation Overview")

col1, col2 = st.columns(2)

with col1:
    st.write("### Segment Distribution")
    st.bar_chart(filtered_rfm['Segment'].value_counts())

with col2:
    st.write("### Spending Distribution")
    st.line_chart(filtered_rfm['Monetary'])

# ---------------- TOP CUSTOMERS ----------------
st.markdown("---")
st.subheader("🏆 Top Customers")

top_customers = filtered_rfm.sort_values(by="Monetary", ascending=False).head(10)
st.dataframe(top_customers, use_container_width=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit | Data Analyst Portfolio Project")