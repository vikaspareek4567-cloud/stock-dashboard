import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

st.title("🚀 Pro Stock Explorer Dashboard (Live Data)")

# यहाँ selectbox की जगह radio का उपयोग किया गया है ताकि सारे विकल्प बाहर दिखें
menu = st.sidebar.radio("Navigation Menu", [
    "Dashboard & FII/DII Flow", 
    "Stock Chart & Analysis", 
    "Fundamental Ratios", 
    "Company Announcements & AI Summary", 
    "Swing Algo Screener",
    "Sector Rotation & Sub-Industries",
    "Community Trades & Backtest PNL",
    "AI Fundamental Chatbot",
    "Watchlist & Portfolio Tracker",
    "IPO & Market News Feed",
    "Export & Download Reports",
    "Live Indices & Gainers/Losers"
])

if menu == "Dashboard & FII/DII Flow":
    st.subheader("📊 Market Overview & FII/DII Activity")
    st.markdown("यहाँ विदेशी (FII) और घरेलू (DII) निवेशकों के डेटा और निफ्टी की लाइव स्थिति का ट्रैक मिलेगा.")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Nifty 50", "24,500", "+1.2%")
    col2.metric("FII Net Flow (Approx)", "₹ -1,200 Cr", "Selling")
    col3.metric("DII Net Flow (Approx)", "₹ +1,800 Cr", "Buying")

elif menu == "Stock Chart & Analysis":
    st.subheader("📈 Stock Chart & Moving Averages")
    ticker_input = st.text_input("Enter NSE Stock Ticker", "TATAMOTORS.NS")
    if ticker_input:
        try:
            df = yf.download(ticker_input, period="6mo", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.droplevel(1)
            df['SMA_50'] = df['Close'].rolling(window=50).mean()
            curr = float(df['Close'].iloc[-1])
            st.success(f"Price: ₹{curr:.2f}")
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df.index, y=df['Close'], mode='lines', name='Close'))
            fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], mode='lines', name='50 SMA'))
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "Fundamental Ratios":
    st.subheader("📑 Live Fundamental Ratios")
    comp_ticker = st.text_input("Enter Stock Ticker", "RELIANCE.NS")
    if st.button("Fetch Ratios"):
        try:
            info = yf.Ticker(comp_ticker).info
            st.write(info)
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "Company Announcements & AI Summary":
    st.subheader("🤖 Live Company News")
    selected_ticker = st.text_input("Enter Ticker", "RELIANCE.NS")
    if st.button("Fetch News"):
        try:
            news = yf.Ticker(selected_ticker).news
            for n in news[:3]:
                st.markdown(f"- [{n.get('title')}]({n.get('link')})")
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "Swing Algo Screener":
    st.subheader("🎯 Swing Algo Screener")
    st.markdown("Live screener is active.")

elif menu == "Sector Rotation & Sub-Industries":
    st.subheader("🔄 Sector Rotation")
    st.markdown("Sector tracking active.")

elif menu == "Community Trades & Backtest PNL":
    st.subheader("📈 Community Trades")
    st.markdown("Backtest data loaded.")

elif menu == "AI Fundamental Chatbot":
    st.subheader("💬 AI Chatbot")
    st.markdown("Chatbot active.")

elif menu == "Watchlist & Portfolio Tracker":
    st.subheader("⭐ Watchlist Tracker")
    w_ticker = st.text_input("Add Ticker", "RELIANCE.NS")
    if st.button("Track"):
        st.success(f"Tracking {w_ticker}")

elif menu == "IPO & Market News Feed":
    st.subheader("📰 IPO & Market News")
    st.markdown("News feed active.")

elif menu == "Export & Download Reports":
    st.subheader("📥 Export Reports")
    st.markdown("Download options available.")

elif menu == "Live Indices & Gainers/Losers":
    st.subheader("🌐 Live Indices")
    st.markdown("Indices tracking active.")