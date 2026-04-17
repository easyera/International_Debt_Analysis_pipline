from DB.db import fetch_all

def q1_distinct_countries():
    return fetch_all("SELECT DISTINCT country_name FROM countries")

def q2_count_countries():
    return fetch_all("SELECT COUNT(*) AS total_countries FROM countries")

def q3_count_indicators():
    return fetch_all("SELECT COUNT(*) AS total_indicators FROM indicators")

def q4_first_10_records():
    return fetch_all("SELECT * FROM debt_data LIMIT 10")

def q5_total_global_debt():
    return fetch_all("""
        SELECT SUM(value) AS total_debt
        FROM debt_data
        WHERE indicator_code = 'DT.DOD.DECT.CD'
    """)

def q6_unique_indicators():
    return fetch_all("SELECT DISTINCT indicator_name FROM indicators")

def q7_records_per_country():
    return fetch_all("""
        SELECT country_code, COUNT(*) AS total_records
        FROM debt_data
        GROUP BY country_code
    """)

def q8_debt_gt_1billion():
    return fetch_all("""
        SELECT * FROM debt_data
        WHERE value > 1000000000
    """)

def q9_min_max_avg():
    return fetch_all("""
        SELECT MIN(value) AS min_value,
               MAX(value) AS max_value,
               AVG(value) AS avg_value
        FROM debt_data
    """)

def q10_total_records():
    return fetch_all("SELECT COUNT(*) AS total_records FROM debt_data")


def q11_total_debt_per_country():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
    """)

def q12_top_10_countries():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
        ORDER BY total_debt DESC
        LIMIT 10
    """)

def q13_avg_debt_per_country():
    return fetch_all("""
        SELECT c.country_name, AVG(d.value) AS avg_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        GROUP BY c.country_name
    """)

def q14_total_debt_per_indicator():
    return fetch_all("""
        SELECT i.indicator_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN indicators i ON d.indicator_code = i.indicator_code
        GROUP BY i.indicator_name
    """)

def q15_highest_indicator():
    return fetch_all("""
        SELECT i.indicator_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN indicators i ON d.indicator_code = i.indicator_code
        GROUP BY i.indicator_name
        ORDER BY total_debt DESC
        LIMIT 1
    """)

def q16_lowest_country():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
        ORDER BY total_debt ASC
        LIMIT 1
    """)

def q17_country_indicator_combo():
    return fetch_all("""
        SELECT country_code, indicator_code, SUM(value) AS total
        FROM debt_data
        GROUP BY country_code, indicator_code
    """)

def q18_indicator_count_per_country():
    return fetch_all("""
        SELECT country_code, COUNT(DISTINCT indicator_code) AS total_indicators
        FROM debt_data
        GROUP BY country_code
    """)

def q19_above_global_avg():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
        HAVING total_debt > (
            SELECT AVG(value) FROM debt_data
        )
    """)

def q20_rank_countries():
    return fetch_all("""
        SELECT country_name, total_debt,
               RANK() OVER (ORDER BY total_debt DESC) AS rank_position
        FROM (
            SELECT c.country_name, SUM(d.value) AS total_debt
            FROM debt_data d
            JOIN countries c ON d.country_code = c.country_code
            WHERE d.indicator_code = 'DT.DOD.DECT.CD'
            GROUP BY c.country_name
        ) t
    """)


def q21_top_5_indicators():
    return fetch_all("""
        SELECT i.indicator_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN indicators i ON d.indicator_code = i.indicator_code
        GROUP BY i.indicator_name
        ORDER BY total_debt DESC
        LIMIT 5
    """)

def q22_country_contribution():
    return fetch_all("""
        SELECT c.country_name,
               SUM(d.value) AS total_debt,
               (SUM(d.value) / (SELECT SUM(value) FROM debt_data WHERE indicator_code='DT.DOD.DECT.CD')) * 100 AS percent
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
    """)

def q23_top_3_per_indicator():
    return fetch_all("""
        SELECT *
        FROM (
            SELECT c.country_name, i.indicator_name, d.value,
                   RANK() OVER (PARTITION BY i.indicator_code ORDER BY d.value DESC) AS rnk
            FROM debt_data d
            JOIN countries c ON d.country_code = c.country_code
            JOIN indicators i ON d.indicator_code = i.indicator_code
        ) t
        WHERE rnk <= 3
    """)

def q24_diff_max_min():
    return fetch_all("""
        SELECT country_code,
               MAX(value) - MIN(value) AS difference
        FROM debt_data
        GROUP BY country_code
    """)

def q25_top_10_view():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        GROUP BY c.country_name
        ORDER BY total_debt DESC
        LIMIT 10
    """)

def q26_debt_category():
    return fetch_all("""
        SELECT country_code,
               SUM(value) AS total_debt,
               CASE
                   WHEN SUM(value) > 100000000000 THEN 'High'
                   WHEN SUM(value) > 10000000000 THEN 'Medium'
                   ELSE 'Low'
               END AS category
        FROM debt_data
        GROUP BY country_code
    """)

def q27_cumulative_debt():
    return fetch_all("""
        SELECT country_name, total_debt,
               SUM(total_debt) OVER (ORDER BY total_debt DESC) AS cumulative
        FROM (
            SELECT c.country_name, SUM(d.value) AS total_debt
            FROM debt_data d
            JOIN countries c ON d.country_code = c.country_code
            GROUP BY c.country_name
        ) t
    """)

def q28_indicator_above_avg():
    return fetch_all("""
        SELECT indicator_code, AVG(value) AS avg_value
        FROM debt_data
        GROUP BY indicator_code
        HAVING avg_value > (SELECT AVG(value) FROM debt_data)
    """)

def q29_country_gt_5_percent():
    return fetch_all("""
        SELECT c.country_name,
               SUM(d.value) / (SELECT SUM(value) FROM debt_data) * 100 AS percent
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        GROUP BY c.country_name
        HAVING percent > 5
    """)

def q30_dominant_indicator_per_country():
    return fetch_all("""
        SELECT *
        FROM (
            SELECT country_code, indicator_code, SUM(value) AS total,
                   RANK() OVER (PARTITION BY country_code ORDER BY SUM(value) DESC) AS rnk
            FROM debt_data
            GROUP BY country_code, indicator_code
        ) t
        WHERE rnk = 1
    """)

