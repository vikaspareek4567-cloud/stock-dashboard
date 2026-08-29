import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Dashboard", layout="wide")

st.title("⚡ Pro Stock Dashboard with Smart Signals")

# 1. सीधा सर्च बॉक्स - जो मन करे वो शेयर टाइप करो
ticker_input = st.text_input("Enter NSE Stock Ticker (e.g., TATAMOTORS.NS, RELIANCE.NS, ZOMATO.NS)", "TATAMOTORS.NS")

if ticker_input:
    try:
        # डेटा डाउनलोड करना
        df = yf.download(ticker_input, period="6mo", progress=False)
        
        # अगर yfinance मल्टीइंडेक्स कॉलम देता है तो उसे ठीक करना
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.droplevel(1)
            
    except Exception as e:
        df = pd.DataFrame()

    # चेक करना कि डेटा सही से आया या नहीं
    if df.empty or 'Close' not in df.columns:
        st.error(f"'{ticker_input}' का डेटा नहीं मिल पाया। कृपया टिकर का नाम चेक करें (जैसे पीछे .NS लगाना न भूलें)।")
    else:
        # 50 दिन का मूविंग एवरेज निकालना
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        # लेटेस्ट प्राइस निकालना
        current_price = float(df['Close'].iloc[-1])
        
        st.success(f"Successfully Loaded: {ticker_input} | Current Price: ₹{current_price:.2f}")

        # चार्ट दिखने का फंक्शन
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df.index, 
            y=df['Close'], 
            mode='lines', 
            name=f'{ticker_input} Close Price',
            line=dict(color='#00ffcc', width=2)
        ))
        
        if 'SMA_50' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index, 
                y=df['SMA_50'], 
                mode='lines', 
                name='50-day SMA',
                line=dict(color='orange', width=1.5, dash='dash')
            ))
            
        fig.update_layout(
            title=f'{ticker_input} - Price & Moving Average Trend',
            xaxis_title='Date',
            yaxis_title='Price (₹)',
            template='plotly_dark',
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)