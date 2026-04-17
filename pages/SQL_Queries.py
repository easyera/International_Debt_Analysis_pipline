import streamlit as st
import DB.sql_queries as q

st.title("🧠 SQL Queries")

queries = {
    "Distinct Countries": q.q1_distinct_countries,
    "Total Countries": q.q2_count_countries,
    "Total Indicators": q.q3_count_indicators,
    "First 10 Records": q.q4_first_10_records,
    "Total Global Debt": q.q5_total_global_debt,
    "Unique Indicators": q.q6_unique_indicators,
    "Records per Country": q.q7_records_per_country,
    "Debt > 1B": q.q8_debt_gt_1billion,
    "Min Max Avg": q.q9_min_max_avg,
    "Total Records": q.q10_total_records,
    "Total Debt per Country": q.q11_total_debt_per_country,
    "Top 10 Countries": q.q12_top_10_countries,
    "Avg Debt per Country": q.q13_avg_debt_per_country,
    "Total Debt per Indicator": q.q14_total_debt_per_indicator,
    "Highest Indicator": q.q15_highest_indicator,
    "Lowest Country": q.q16_lowest_country,
    "Country Indicator Combo": q.q17_country_indicator_combo,
    "Indicator Count per Country": q.q18_indicator_count_per_country,
    "Above Global Avg": q.q19_above_global_avg,
    "Rank Countries": q.q20_rank_countries,
    "Top 5 Indicators": q.q21_top_5_indicators,
    "Country Contribution": q.q22_country_contribution,
    "Top 3 per Indicator": q.q23_top_3_per_indicator,
    "Diff Max Min": q.q24_diff_max_min,
    "Top 10 View": q.q25_top_10_view,
    "Debt Category": q.q26_debt_category,
    "Cumulative Debt": q.q27_cumulative_debt,
    "Indicator Above Avg": q.q28_indicator_above_avg,
    "Country > 5%": q.q29_country_gt_5_percent,
    "Dominant Indicator per Country": q.q30_dominant_indicator_per_country,
}

selected = st.selectbox("Select Query", [""] + list(queries.keys()))

if selected:
    data = queries[selected]()
    st.dataframe(data, use_container_width=True)
