import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import DB.queries as queries

st.set_page_config(page_title="International Debt Analysis", layout="wide")

# ── Style ─────────────────────────────────────
st.markdown("""
    <style>
        .metric-card {
            background: #1e2130;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            border: 1px solid #2e3250;
        }
        .metric-value { font-size: 28px; font-weight: bold; color: #4fc3f7; }
        .metric-label { font-size: 13px; color: #aaa; margin-top: 5px; }
    </style>
""", unsafe_allow_html=True)


global_debt = queries.get_global_debt()
top_countries = queries.get_top_countries()
yearly_trend = queries.get_yearly_trend()
indicator_dist = queries.get_indicator_distribution()
country_contrib = queries.get_country_contribution()
region_data = queries.get_region_summary()
income_data = queries.get_income_group_summary()
countries_list = queries.get_countries_list()

# ── Header ────────────────────────────────────
st.markdown("<h1 style='text-align:center'>🌍 International Debt Analysis Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray'>World Bank Debt Data — External Debt Overview</p>", unsafe_allow_html=True)
st.divider()

# ── KPI Cards ─────────────────────────────────
total = global_debt[0]['total_debt'] if global_debt else 0 # type: ignore
top_country = top_countries[0] if top_countries else {}
num_countries = len(country_contrib)
num_years = len(yearly_trend)


col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""<div class='metric-card'>
        <div class='metric-value'>${total:.2f}T</div>
        <div class='metric-label'>🌐 Total Global Debt</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""<div class='metric-card'>
        <div class='metric-value'>{top_country.get('country_name','—')}</div>
        <div class='metric-label'>🏆 Highest Debt Country</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""<div class='metric-card'>
        <div class='metric-value'>{num_countries}</div>
        <div class='metric-label'>🗺️ Countries Tracked</div>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown(f"""<div class='metric-card'>
        <div class='metric-value'>{num_years}</div>
        <div class='metric-label'>📅 Years of Data</div>
    </div>""", unsafe_allow_html=True)

st.divider()

# ── Chart 1 & 2 ───────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🏆 Top 10 Debtor Countries")
    df = pd.DataFrame(top_countries)
    fig = px.bar(df, x='total_debt', y='country_name', orientation='h',
                 color='total_debt', color_continuous_scale='Blues',
                 labels={'total_debt': 'Total Debt (USD)', 'country_name': ''})
    fig.update_layout(showlegend=False, coloraxis_showscale=False,
                      plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### 📈 Global Debt Yearly Trend")
    df = pd.DataFrame(yearly_trend)
    fig = px.line(df, x='year', y='total_debt',
                  labels={'total_debt': 'Total Debt (USD)', 'year': 'Year'},
                  line_shape='spline')
    fig.update_traces(line_color='#4fc3f7', line_width=3)
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

# ── Chart 3 & 4 ───────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🌏 Debt by Region")
    df = pd.DataFrame(region_data)
    fig = px.pie(df, names='region', values='total_debt',
                 hole=0.4, color_discrete_sequence=px.colors.qualitative.Set3)
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### 💰 Debt by Income Group")
    df = pd.DataFrame(income_data)
    fig = px.bar(df, x='income_group', y='total_debt',
                 color='income_group', color_discrete_sequence=px.colors.qualitative.Pastel,
                 labels={'total_debt': 'Total Debt (USD)', 'income_group': ''})
    fig.update_layout(showlegend=False, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

# ── Chart 5 ───────────────────────────────────
st.markdown("#### 📊 Top 10 Debt Indicators")
df = pd.DataFrame(indicator_dist)
fig = px.bar(df, x='indicator_name', y='total',
             color='total', color_continuous_scale='Teal',
             labels={'total': 'Total Value', 'indicator_name': ''})
fig.update_layout(xaxis_tickangle=-30, coloraxis_showscale=False,
                  plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig, use_container_width=True)

# ── Chart 6 — Country Contribution Treemap ────
st.markdown("#### 🗺️ Country Debt Contribution")
df = pd.DataFrame(country_contrib).head(30)
fig = px.treemap(df, path=['country_name'], values='total_debt',
                 color='total_debt', color_continuous_scale='RdYlGn_r')
fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig, use_container_width=True)

# ── Chart 7 — Country drill down ──────────────
st.divider()
st.markdown("#### 🔍 Country Drill Down — Yearly Debt Trend")

country_map = {c['country_name']: c['country_code'] for c in countries_list} # type: ignore
selected_country = st.selectbox("Select Country", options=list(country_map.keys()))

if selected_country:
    country_trend = queries.get_country_year_trend(country_map[selected_country])
    if country_trend:
        df = pd.DataFrame(country_trend)
        fig = px.area(df, x='year', y='total_debt',
                      labels={'total_debt': 'Total Debt (USD)', 'year': 'Year'},
                      title=f"{selected_country} — Debt Over Time")
        fig.update_traces(line_color='#f48fb1', fillcolor='rgba(244,143,177,0.2)')
        fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.caption("No data available for this country")