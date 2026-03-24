

#Imports
import sqlite3
import pandas as pd


def sqlite_to_dataframe():
    """Load CSV into SQLite database and return connection"""
    # Read subscription data from CSV file
    datafields = pd.read_csv('data/Subscription Cohort Analysis Data.csv')

    # Create or connect to SQLite database file
    conn = sqlite3.connect('subscriptions.db')
    
    # Load DataFrame into database, replacing if exists
    datafields.to_sql('subscriptions', conn, index=False, if_exists='replace')
    
    # Return connection for running queries
    return conn







