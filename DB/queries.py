from DB.db import fetch_all


# ── Queries ───────────────────────────────────
def get_global_debt():
    return fetch_all("""
        SELECT SUM(value) AS total_debt
        FROM debt_data WHERE indicator_code = 'DT.DOD.DECT.CD'
    """)

def get_top_countries(limit=10):
    return fetch_all(f"""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
        ORDER BY total_debt DESC
        LIMIT {limit}
    """)

def get_yearly_trend():
    return fetch_all("""
        SELECT year, SUM(value) AS total_debt
        FROM debt_data
        WHERE indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY year ORDER BY year
    """)

def get_indicator_distribution():
    return fetch_all("""
        SELECT i.indicator_name, SUM(d.value) AS total
        FROM debt_data d
        JOIN indicators i ON d.indicator_code = i.indicator_code
        GROUP BY i.indicator_name
        ORDER BY total DESC LIMIT 10
    """)

def get_country_contribution():
    return fetch_all("""
        SELECT c.country_name, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.country_name
        ORDER BY total_debt DESC
    """)

def get_region_summary():
    return fetch_all("""
        SELECT c.region, SUM(d.value) AS total_debt, COUNT(DISTINCT c.country_code) AS countries
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.region
        ORDER BY total_debt DESC
    """)

def get_income_group_summary():
    return fetch_all("""
        SELECT c.income_group, SUM(d.value) AS total_debt
        FROM debt_data d
        JOIN countries c ON d.country_code = c.country_code
        WHERE d.indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY c.income_group
        ORDER BY total_debt DESC
    """)

def get_country_year_trend(country_code):
    return fetch_all("""
        SELECT year, SUM(value) AS total_debt
        FROM debt_data
        WHERE country_code = %s AND indicator_code = 'DT.DOD.DECT.CD'
        GROUP BY year ORDER BY year
    """, (country_code,))

def get_countries_list():
    return fetch_all("SELECT country_code, country_name FROM countries ORDER BY country_name")