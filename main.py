# Import database connection and query functions
from dataframe import sqlite_to_dataframe
from queries import *  # noqa: F403

# Import Streamlit for dashboard visualization
import streamlit as st # type: ignore # noqa: F403

# Create database connection from CSV data
conn = sqlite_to_dataframe()


def title_description():
    """Display dashboard title and description"""
    st.title("Subscription Cohort Analysis")
    st.subheader("App to Analyze Subscription Cohorts")

    st.markdown("This app allows you to analyze subscription cohorts using data from a CSV file." \
    " The data is loaded into a SQLite database, and various queries are executed to provide insights" \
    " into subscription trends and behaviors.")



def kpi_cards():
    """Display active and cancelled subscription metrics"""
    st.subheader("Key Performance Indicators (KPIs)")
    
    # Query database for subscription counts
    active_results = query_active_subscriptions(conn)
    cancelled_results = query_cancelled_subscriptions(conn)

    # Extract numbers from DataFrames
    active_number = active_results.iloc[0, 0]
    cancelled_number = cancelled_results.iloc[0, 0]

    # Create two columns for side-by-side display
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border= True):
            st.metric("Active Subscriptions", active_number)

    with col2:
        with st.container(border= True):
            st.metric("Cancelled Subscriptions", cancelled_number)

    
def status_breakdown_display():
    """Show active vs cancelled breakdown with bar chart"""
    st.subheader("Subscription Status Breakdown")
    
    # Get data and set status as index for chart
    breakdown_results = cancellations(conn).set_index('status')
    st.bar_chart(breakdown_results, horizontal=True, height=250)


def same_day_cancellations_display():
    """Display customers who cancelled on signup day"""
    st.subheader("Same Day Cancellations")
    
    # Query for same-day cancellations using sub-select
    same_day_results = same_day_cancellations(conn)
    st.dataframe(same_day_results, hide_index=True, column_config={
        "customer_id": "Customer ID",
        "created_date": "Created Date",
        "canceled_date": "Canceled Date"
    })
    
    # Calculate and display total count
    total = len(same_day_results)
    with st.container(border=True):
        st.metric("Total Same Day Cancellations", total)


def first_month_cancellations_display():
    """Show customers who cancelled within first 30 days"""
    st.subheader("First Month Cancellations")
    
    # Query using date calculations in SQL
    first_month_results = first_month_cancellations(conn)
    st.dataframe(first_month_results, hide_index=True, column_config={
        "customer_id": "Customer ID",
        "created_date": "Created Date",
        "canceled_date": "Canceled Date",
        "days_subscribed": "Days Subscribed"
    })
    
    # Calculate and display total count
    total = len(first_month_results)
    with st.container(border=True):
        st.metric("Total First Month Cancellations", total)
    
def compared_to_active():
    """Calculate and display overall cancellation rate percentage"""
    st.subheader("Cancellations Compared to Active Subscriptions")
    
    # Get breakdown data with status as index
    breakdown_results = cancellations(conn).set_index('status')
    
    # Extract individual counts from DataFrame
    active_number = breakdown_results.loc['active', 'COUNT(*)']
    cancelled_number = breakdown_results.loc['cancelled', 'COUNT(*)']
    
    # Calculate percentage of total that cancelled
    cancellation_rate = (cancelled_number / (active_number + cancelled_number)) * 100
    with st.container(border=True):
        st.metric(
                "Cancellation Rate", 
                f"{cancellation_rate:.2f}%",
                delta=f"{cancellation_rate:.2f}%",
                delta_color="inverse"
                )


def final_display():
    """Main function to orchestrate dashboard display order"""
    title_description()
    kpi_cards()
    status_breakdown_display()
    same_day_cancellations_display()
    first_month_cancellations_display()
    compared_to_active()

# Run the dashboard when script is executed
if __name__ == "__main__":
    final_display()

#Adding a line for testing git commit