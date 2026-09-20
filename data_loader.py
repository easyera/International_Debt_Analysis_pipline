import pandas as pd
from DB.db import execute_many


COUNTRY_FILE = 'data/processed/Country_details.csv'
INDICATOR_FILE = 'data/processed/Indicator_details.csv'
DEBT_FILE = 'data/processed/Country_debt_value.csv'


def insert_countries():
    df = pd.read_csv(COUNTRY_FILE)

    query = """
        INSERT INTO countries (country_code, country_name, region, income_group)
        VALUES (%s, %s, %s, %s)
    """

    data = df[
        ["country code", "country name", "region", "income group"]
    ].itertuples(index=False, name=None)

    execute_many(query, list(data))


def insert_indicators():
    df = pd.read_csv(INDICATOR_FILE)

    query = """
        INSERT INTO indicators (indicator_code, indicator_name, category)
        VALUES (%s, %s, %s)
    """

    data = df[
        ["series code", "indicator name", "category"]
    ].itertuples(index=False, name=None)

    execute_many(query, list(data))


def insert_debt_data():
    df = pd.read_csv(DEBT_FILE)

    query = """
        INSERT INTO debt_data (country_code, indicator_code, year, value)
        VALUES (%s, %s, %s, %s)
    """

    data = df[
        ["country code", "series code", "years", "values"]
    ].itertuples(index=False, name=None)

    execute_many(query, list(data))


# run
# insert_countries()
# insert_indicators()
# insert_debt_data()
