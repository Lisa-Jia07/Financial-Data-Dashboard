import yfinance as yf
import pandas as pd
import os

# ASX stock tickers
# 创建一个股票代码列表
tickers = ['BHP.AX', 'CBA.AX', 'WES.AX', 'CSL.AX', 'NAB.AX']

# Create data folder if it does not exist
os.makedirs('data', exist_ok=True)

# Download adjusted close prices from Yahoo Finance
# 只保留调整后收盘价
data = yf.download(tickers, start='2022-01-01', auto_adjust=False)['Adj Close']

# Save to CSV
data.to_csv('data/asx_prices.csv')

print("Data downloaded successfully!")
print(data.head())
print(data.tail())