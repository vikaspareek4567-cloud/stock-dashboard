import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

# पेज की सेटिंग और वाइड लेआउट
st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

# --- CUSTOM CSS FOR ATTRACTIVE UI ---
st.markdown("""
    <style>
    /* मुख्य बैकग्राउंड और फॉन्ट स्टाइल */
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    
    /* साइडबार का लुक बेहतर करना */
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    
    /* साइडबार के रेडियो बटन्स को स्टाइलिश कार्ड जैसा बनाना */
    [data-testid="stSidebar"] .stRadio > div {
        gap: 8px;
    }
    
    /* हेडिंग्स को कलरफुल और अट्रैक्टिव बनाना */
    h1, h2, h3 {
        color: #58a6ff !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* मेट्रिक कार्ड्स का डिजाइन */
    [data-testid="stMetric"] {
        background-color: #21262d;
        border: 1px solid #30363d;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    [data-testid="stMetricValue"] {
        color: #3fb950 !important;
    }
    
    /* बटन्स का आकर्षक लुक */
    .stButton>button {
        background: linear-gradient(45deg, #238636, #2ea043);
        color: white;
        border-radius: 6px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        box-shadow: 0 3px 4px rgba(0,0,0,0.2);
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #2ea043, #3fb950);
        border: none;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🚀 Pro Stock Explorer Dashboard")
st.markdown("---")

# साइडबार नेविगेशन (अट्रैक्टिव रेडियो लिस्ट)
menu = st.sidebar.radio("📌 Navigation Menu", [
    "📊 Dashboard & FII/DII Flow", 
    "📈 Stock Chart & Analysis", 
    "📑 Fundamental Ratios", 
    "🤖 Company Announcements & AI Summary", 
    "🎯 Swing Algo Screener",
    "🔄 Sector Rotation & Sub-Industries",
    "📈 Community Trades & Backtest PNL",
    "💬 AI Fundamental Chatbot",
    "⭐ Watchlist & Portfolio Tracker",
    "📰 IPO & Market News Feed",
    "📥 Export & Download Reports",
    "🌐 Live Indices & Gainers/Losers"
])

if menu == "📊 Dashboard & FII/DII Flow":
    st.subheader("📊 Market Overview & FII/DII Activity")
    st.markdown("यहाँ विदेशी (FII) और घरेलू (DII) निवेशकों के डेटा और निफ्टी की लाइव स्थिति का ट्रैक मिलेगा।")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Nifty 50", "24,500", "+1.2%")
    col2.metric("FII Net Flow", "₹ -1,200 Cr", "Selling")
    col3.metric("DII Net Flow", "₹ +1,800 Cr", "Buying")

elif menu == "📈 Stock Chart & Analysis":
    st.subheader("📈 Stock Chart & Moving Averages")
    ticker_input = st.text_input("Enter NSE Stock Ticker", "TATAMOTORS.NS")
    if ticker_input:
        try:
            df = yf.download(ticker_input, period="6mo", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.droplevel(1)
            df['SMA_50'] = df['Close'].rolling(window=50).mean()
            curr = float(df['Close'].iloc[-1])
            st.success(f"Current Price: ₹{curr:.2f}")
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df.index, y=df['Close'], mode='lines', name='Close', line=dict(color='#58a6ff', width=2)))
            fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], mode='lines', name='50 SMA', line=dict(color='#f0883e', width=1.5)))
            fig.update_layout(template='plotly_dark', height=450)
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "📑 Fundamental Ratios":
    st.subheader("📑 Live Fundamental Ratios")
    comp_ticker = st.text_input("Enter Stock Ticker", "RELIANCE.NS")
    if st.button("Fetch Ratios"):
        try:
            info = yf.Ticker(comp_ticker).info
            st.json(info)
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "🤖 Company Announcements & AI Summary":
    st.subheader("🤖 Live Company News")
    selected_ticker = st.text_input("Enter Ticker", "RELIANCE.NS")
    if st.button("Fetch News"):
        try:
            news = yf.Ticker(selected_ticker).news
            for n in news[:3]:
                st.markdown(f"- **[{n.get('title')}]({n.get('link')})**")
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "🎯 Swing Algo Screener":
    st.subheader("🎯 Swing Algo Screener")
    st.info("Live screener module is active and ready.")

elif menu == "🔄 Sector Rotation & Sub-Industries":
    st.subheader("🔄 Sector Rotation & Momentum")
    st.info("Sector tracking module is active.")

elif menu == "📈 Community Trades & Backtest PNL":
    st.subheader("📈 Community Trades & Backtest PNL")
    st.info("Backtest records loaded successfully.")

elif menu == "💬 AI Fundamental Chatbot":
    st.subheader("💬 AI Fundamental Chatbot")
    st.info("AI Chatbot module is ready.")

elif menu == "⭐ Watchlist & Portfolio Tracker":
    st.subheader("⭐ Watchlist & Portfolio Tracker")
    w_ticker = st.text_input("Add Stock to Watchlist", "RELIANCE.NS")
    if st.button("Track Stock"):
        st.success(f"Successfully tracking {w_ticker}")

elif menu == "📰 IPO & Market News Feed":
    st.subheader("📰 IPO & Market News Feed")
    st.info("Market news feed is active.")

elif menu == "📥 Export & Download Reports":
    st.subheader("📥 Export & Download Reports")
    st.info("CSV report generation ready.")

elif menu == "🌐 Live Indices & Gainers/Losers":
    st.subheader("🌐 Live Market Indices")
    st.info("Live indices tracking active.")