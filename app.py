import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="ASX Financial Data Dashboard", layout="wide")

st.title("ASX Financial Data Dashboard")

# Load data
data = pd.read_csv("data/asx_prices.csv")

# Convert Date column to datetime
data["Date"] = pd.to_datetime(data["Date"])

# Set Date as index for financial calculations
price_data = data.set_index("Date")

st.subheader("Raw ASX Price Data")
st.dataframe(price_data)

# -----------------------------
# Calculate daily returns
# -----------------------------
# Calculate daily returns as the percentage change from the previous trading day
# Formula: ((today's price - previous trading day's price) / previous trading day's price) * 100
daily_returns = price_data.pct_change().dropna() * 100 # Drop rows with missing values

# # Display the calculated daily returns
# st.subheader("Daily Returns Data")
# st.dataframe(daily_returns)


# -----------------------------
# Chart 1: Price history
# -----------------------------
st.subheader("Chart 1: Price History for ASX Stocks")

fig_price = px.line(
    price_data,
    x=price_data.index, # use date as x-axis value
    y=price_data.columns, # show 5 tickers in a single plot
    title="Adjusted Closing Price History",
    labels={
        "value": "Adjusted Close Price", # set new name for y-axis
        "Date": "Date",
        "variable": "Ticker"
    }
)

fig_price.update_layout(
    title_font_size=22
)
st.plotly_chart(fig_price, width="stretch") # show the plot

# -----------------------------
# Chart 2: Correlation heatmap
# -----------------------------
st.subheader("Chart 2: Correlation Heatmap")

# Create a correlation matrix showing how the daily returns of different stocks move together
correlation_matrix = daily_returns.corr()

fig_corr = px.imshow(
    correlation_matrix, # use the correlation matrix as the data for the heatmap
    text_auto=True, # show values inside each cell
    title="Correlation of Daily Returns",
    labels=dict(color="Correlation"), # set the label for the color scale
    color_continuous_scale="RdBu_r", # use a red-blue color scale for the heatmap
    zmin=-1,
    zmax=1
)

fig_corr.update_layout(
    title_font_size=22
)
st.plotly_chart(fig_corr, width="stretch")

# -----------------------------
# Chart 3: Returns distribution
# -----------------------------
st.subheader("Chart 3: Daily Returns Distribution")

# Create a dropdown menu for users to select one stock ticker
selected_ticker = st.selectbox(
    "Select a ticker to view return distribution:",
    daily_returns.columns # use stock tickers as the dropdown options
)

# Create a histogram to show the distribution of daily returns for the selected ticker
fig_hist = px.histogram(
    daily_returns, # use the daily returns data
    x=selected_ticker, # plot the daily returns for the selected ticker
    nbins=50, # divide the return values into 50 bins
    title=f"Distribution of Daily Returns: {selected_ticker}",
    labels={selected_ticker: "Daily Return (%)"} # set the x-axis label
)

fig_hist.update_layout(
    title_font_size=22
)
st.plotly_chart(fig_hist, width="stretch")

# Optional summary statistics
st.subheader("Daily Returns Summary Statistics")
st.dataframe(daily_returns.describe())