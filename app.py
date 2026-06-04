import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE SETTINGS
st.set_page_config(
    page_title="Supply Chain Shock Platform",
    layout="wide"
)

# HEADER
st.title("🌍 Global Supply Chain Shock Intelligence Platform")

st.write("""
Analyze how global disruptions affect industries,
consumers, and investments.
""")

# SIDEBAR
st.sidebar.header("Shock Simulator")

scenario = st.sidebar.selectbox(
    "Choose Scenario",
    [
        "Taiwan Semiconductor Disruption"
    ]
)

severity = st.sidebar.slider(
    "Shock Severity (%)",
    10,
    50,
    40
)

# KPI METRICS
st.subheader("📊 Global Impact Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Countries Affected", str(severity // 2))
col2.metric("Revenue Loss", f"${severity * 0.1:.1f}B")
col3.metric("Price Increase", f"{severity // 2}%")
col4.metric("Supply Delay", f"{severity // 5} Weeks")

# INDUSTRY RISK DATA
industries = [
    "Electronics",
    "EV",
    "Gaming",
    "Telecom",
    "Consumer Tech"
]

risk_scores = [
    severity + 50,
    severity + 35,
    severity + 45,
    severity + 20,
    severity + 40

]

df = pd.DataFrame({
    "Industry": industries,
    "Risk Score": risk_scores
})

# INDUSTRY ANALYSIS
st.subheader("🏭 Industry Risk Analysis")

st.dataframe(df)

# BAR CHART
fig = px.bar(
    df,
    x="Industry",
    y="Risk Score",
    title="Industry Risk Scores"
)

st.plotly_chart(fig, use_container_width=True)

# PIE CHART
fig2 = px.pie(
    df,
    names="Industry",
    values="Risk Score",
    title="Industry Risk Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# GLOBAL RISK ANALYSIS
st.subheader("🌎 Global Supply Chain Risk Analysis")

country_df = pd.DataFrame({
    "Country": ["Taiwan", "China", "USA", "Japan", "South Korea"],
    "Risk Score": [
        severity + 55,
        severity + 40,
        severity + 30,
        severity + 20,
        severity + 25
    ]
})

st.dataframe(country_df)

fig3 = px.bar(
    country_df,
    x="Country",
    y="Risk Score",
    title="Country Risk Exposure"
)

st.plotly_chart(fig3, use_container_width=True)

# CONSUMER IMPACT
st.subheader("🛒 Consumer Impact Analyzer")

consumer_df = pd.DataFrame({
    "Product": [
        "Smartphones",
        "Laptops",
        "EV Cars",
        "Gaming Consoles"
    ],
    "Price Increase %": [
    severity // 2,
    severity // 3,
    severity // 4,
    severity // 2 + 5
]
    
})

st.dataframe(consumer_df)

fig4 = px.bar(
    consumer_df,
    x="Product",
    y="Price Increase %",
    title="Expected Product Price Increase"
)

st.plotly_chart(fig4, use_container_width=True)

# INVESTMENT DASHBOARD
st.subheader("📈 Investment Intelligence Dashboard")

# DYNAMIC INVESTMENT DATA

if severity < 25:

    buy_df = pd.DataFrame({
        "Sector": [
            "AI Chip Companies",
            "Cloud Computing"
        ],
        "Recommendation": [
            "BUY",
            "BUY"
        ]
    })

    risk_df = pd.DataFrame({
        "Sector": [
            "Consumer Electronics"
        ],
        "Recommendation": [
            "MODERATE RISK"
        ]
    })

elif severity < 40:

    buy_df = pd.DataFrame({
        "Sector": [
            "Local Semiconductor Firms",
            "AI Chip Companies"
        ],
        "Recommendation": [
            "BUY",
            "BUY"
        ]
    })

    risk_df = pd.DataFrame({
        "Sector": [
            "Smartphone Brands",
            "Gaming Hardware"
        ],
        "Recommendation": [
            "HIGH RISK",
            "HIGH RISK"
        ]
    })

else:

    buy_df = pd.DataFrame({
        "Sector": [
            "Domestic Chip Manufacturing",
            "AI Infrastructure"
        ],
        "Recommendation": [
            "STRONG BUY",
            "BUY"
        ]
    })

    risk_df = pd.DataFrame({
        "Sector": [
            "Consumer Electronics",
            "EV Manufacturing",
            "Smartphone Brands"
        ],
        "Recommendation": [
            "HIGH RISK",
            "HIGH RISK",
            "SEVERE RISK"
        ]
    })

col1, col2 = st.columns(2)

with col1:
    st.write("### ✅ Buy Opportunities")
    st.dataframe(buy_df)

with col2:
    st.write("### ⚠ High Risk Industries")
    st.dataframe(risk_df)

# EXECUTIVE SUMMARY
st.subheader("📝 Executive Summary")

summary = f"""
A {severity}% disruption in Taiwan semiconductor production
may significantly impact electronics, EV manufacturing,
gaming, and telecom industries globally.

Consumer electronics prices are expected to rise,
while product shortages and shipment delays may occur.

Businesses highly dependent on semiconductor imports
face increased operational and financial risk.
"""

st.info(summary)