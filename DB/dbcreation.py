from db import execute_one

# 🔹 create database
def create_database():
    query = "CREATE DATABASE IF NOT EXISTS International_Debt_Analysis"
    execute_one(query)

def countries_table():
    query = """
        CREATE TABLE countries (
            country_code VARCHAR(10) PRIMARY KEY,
            country_name VARCHAR(100),
            region VARCHAR(100),
            income_group VARCHAR(100)
        )
    """
    execute_one(query)


def indicators_table():
    query = """
        CREATE TABLE indicators (
            indicator_code VARCHAR(50) PRIMARY KEY,
            indicator_name TEXT,
            category VARCHAR(50)
        )
    """
    execute_one(query)


def debt_data_table():
    query = """
        CREATE TABLE debt_data (
            id INT PRIMARY KEY AUTO_INCREMENT,
            country_code VARCHAR(10),
            indicator_code VARCHAR(50),
            year INT,
            value DOUBLE,

            FOREIGN KEY (country_code) REFERENCES countries(country_code),
            FOREIGN KEY (indicator_code) REFERENCES indicators(indicator_code),

            UNIQUE (country_code, indicator_code, year)
        )
    """
    execute_one(query)

# create_database()  # run once

countries_table()
indicators_table()
debt_data_table()