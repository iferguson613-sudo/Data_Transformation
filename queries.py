# Import pandas for SQL query execution
import pandas as pd

def query_active_subscriptions(conn):
    """Count subscriptions with no cancellation date"""
    query ="""
    Select COUNT(*)
    FROM subscriptions
    WHERE canceled_date IS NULL
    """
    results = pd.read_sql_query(query, conn)
    return results

def query_cancelled_subscriptions(conn):
    """Count subscriptions that have been cancelled"""
    query ="""
    Select COUNT(*)
    FROM subscriptions
    WHERE canceled_date IS NOT NULL
    """
    results = pd.read_sql_query(query, conn)
    return results

def same_day_cancellations(conn):
    """Find customers who cancelled on same day created"""
    query = """
    Select customer_id, created_date, canceled_date
    FROM subscriptions
    WHERE canceled_date = created_date AND canceled_date IS NOT NULL
    """
    results = pd.read_sql_query(query, conn)
    return results

def cancellations(conn):
    """Use CTE to categorize and count subscription status"""
    query = """
    WITH subscriber_status AS (
        SELECT
            customer_id,
        CASE
            WHEN canceled_date IS NULL THEN 'active'
            ELSE 'cancelled'
        END AS status
    FROM subscriptions
    )
    SELECT status, COUNT(*)
    FROM subscriber_status
    GROUP BY status
    """
    results = pd.read_sql_query(query, conn)
    return results

def first_month_cancellations(conn):
    """Find customers who cancelled within 30 days of subscribing"""
    query = """
    SELECT 
        customer_id, 
        created_date, 
        canceled_date,
        julianday(canceled_date) - julianday(created_date) as days_subscribed
    FROM subscriptions
    WHERE canceled_date IS NOT NULL 
      AND julianday(canceled_date) - julianday(created_date) <= 30
    """
    results = pd.read_sql_query(query, conn)
    return results