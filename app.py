import streamlit as st
import yfinance as yf
import pandas as pd
import ta
import plotly.graph_objects as go

st.set_page_config(layout="wide")

st.title("📊 מערכת ניתוח מניות וקריפטו")

symbol = st.text_input("הכנס סימול (לדוגמה: AAPL או BTC-USD)", "AAPL")
timeframe = st.selectbox("בחר טווח זמן", ["1d", "1wk", "1mo"])

if st.button("נתח"):

    df = yf.download(symbol, period="1y", interval=timeframe)

    if df.empty:
        st.error("לא נמצאו נתונים לסימול הזה")
    else:
        df["EMA9"] = df["Close"].ewm(span=9).mean()

