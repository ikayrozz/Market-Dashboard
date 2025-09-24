# Dashboard with equity (SPY), forex (USD), commodities (Gold ($GC=F), crude oil ($WTI, or $USO), wheat ($ZW=F))), bonds ($^TNX) Inflation-linked bonds).
# Data about growth, inflation, volatility, and yield.
# Data goes back as far as possible, with widget slider to choose time frame.

# import streamlit as st 
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Getting the data for SPY (daily)
# Closing prices only
# spy = yf.download("SPY")['Close']
# spy.to_csv("spy_data.csv")
# print(spy.index)
# print('\n\n\n\n')

# Data Download
def data_download(ticker, filename):
    data = yf.download(ticker)['Close']
    data.to_csv(filename)

ticker_filename = {
    "SPY": "spy.csv",
    "DX-Y.NYB": "usd.csv",
    "GC=F": "gold.csv",
    "WTI": "wti.csv",
    "ZW=F": "wheat.csv",
    "^TNX": "bonds.csv"
}

sanitized_ticker = {ticker:filename.replace('.csv', '') for ticker, filename in ticker_filename.items()}

for ticker, filename in ticker_filename.items():
    data_download(ticker, filename)

# Sanity Checks
# Check for missing values
def check_na(data):
    null_sum = data.isna().sum()
    null_percentage = null_sum/len(data)
    print(f"Ratio of missing values: {null_percentage}\n Count of missing values: {null_sum}")
    
def fill_missing_values(df):
    '''
    Fill missing values using FFILL method, input is the dataframe, and output is the filled dataframe
    '''
    df = df.ffill().dropna()
    return df

def plot_df(ticker):
    data = pd.read_csv(ticker_filename[ticker])
    plt.figure()
    plt.title(sanitized_ticker[ticker])
    plt.plot(data.index, data[ticker])
    plt.savefig(sanitized_ticker[ticker] + '.png')

for ticker in ticker_filename.keys():
    print(f"Checking {ticker}")
    data = pd.read_csv(ticker_filename[ticker], index_col=0, parse_dates=True)
    check_na(data)
    print()
    data = fill_missing_values(data)
    plot_df(ticker)

# spy = pd.read_csv('spy.csv', index_col=0, parse_dates=True)
# spy = fill_missing_values(spy)
# plot_df('SPY')
# print(spy.head())
# check_na(spy)


# # Check for missing values
# missing_values = data.isnull().sum() # number is zero, no missing values

# Plot the data
# spy.plot(label='SPY')
# plt.ylabel("SPY Closing Price")
# plt.title("SPY Closing Price Over Time")
# plt.yscale('log')

# # forex using USD index
# usd['DX-Y.NYB'].plot(label='USD Index')

# plt.legend()
# plt.show()



# ------ Future Work ------
# Write a short function to deal with the missing values
# Scale the data
# Write small functions for each of the data preprocessing steps and then one main function to call them all
# Create a function that does plotting in a systematic way
# Inshallah we will use streamlit

