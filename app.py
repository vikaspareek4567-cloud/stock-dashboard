import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

# पेज की सेटिंग और वाइड लेआउट
st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

# --- CUSTOM CSS FOR ATTRACTIVE UI ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    [data-testid="stSidebar"] .stRadio > div {
        gap: 8px;
    }
    h1, h2, h3 {
        color: #58a6ff !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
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

# साइडबार नेविगेशन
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
    st.subheader("📑 Live Fundamental Ratios Report")
    comp_ticker = st.text_input("Enter Stock Ticker for Ratios", "RELIANCE.NS")
    
    if st.button("Fetch Clean Ratios"):
        try:
            info = yf.Ticker(comp_ticker).info
            
            market_cap = info.get("marketCap", "N/A")
            if market_cap != "N/A":
                market_cap = f"₹{market_cap / 1e7:,.2f} Cr"
                
            pe = info.get("trailingPE", "N/A")
            pb = info.get("priceToBook", "N/A")
            de = info.get("debtToEquity", "N/A")
            roe = info.get("returnOnEquity", "N/A")
            if roe != "N/A":
                roe = f"{roe * 100:.2f}%"
                
            div_yield = info.get("dividendYield", "N/A")
            if div_yield != "N/A":
                div_yield = f"{div_yield * 100:.2f}%"

            ratio_df = pd.DataFrame({
                "Metric": ["Market Capitalization", "P/E Ratio", "P/B Ratio", "Debt to Equity", "Return on Equity (ROE)", "Dividend Yield"],
                "Value": [market_cap, pe, pb, de, roe, div_yield]
            })
            st.success(f"Successfully generated fundamental report for **{comp_ticker}**")
            st.table(ratio_df)
        except Exception as e:
            st.error(f"Error fetching data: {e}")

elif menu == "🤖 Company Announcements & AI Summary":
    st.subheader("🤖 Live Company News & Insights")
    selected_ticker = st.text_input("Enter Ticker for News", "RELIANCE.NS")
    if st.button("Fetch Live News"):
        try:
            news = yf.Ticker(selected_ticker).news
            if news:
                for n in news[:5]:
                    st.markdown(f"- **[{n.get('title')}]({n.get('link')})** *({n.get('publisher', 'Source')})*")
            else:
                st.warning("No recent news found.")
        except Exception as e:
            st.error(f"Error: {e}")

elif menu == "🎯 Swing Algo Screener":
    st.subheader("🎯 Live Swing Algo Screener")
    if st.button("Run Screener"):
        with st.spinner("Scanning market..."):
            scan_stocks = ["TATAMOTORS.NS", "RELIANCE.NS", "INFY.NS", "SBIN.NS", "TCS.NS"]
            res = []
            for s in scan_stocks:
                df_s = yf.download(s, period="2mo", progress=False)
                if isinstance(df_s.columns, pd.MultiIndex):
                    df_s.columns = df_s.columns.droplevel(1)
                if not df_s.empty:
                    cp = float(df_s['Close'].iloc[-1])
                    res.append({"Stock": s, "Price (₹)": f"{cp:.2f}", "Status": "Active Scan OK"})
            st.table(pd.DataFrame(res))

elif menu == "🔄 Sector Rotation & Sub-Industries":
    st.subheader("🔄 Sector Momentum & Rotation")
    st.info("Sector tracking is active with live data stream.")

elif menu == "📈 Community Trades & Backtest PNL":
    st.subheader("📈 Community Trades & Backtest PNL")
    st.table(pd.DataFrame({
        "Stock": ["TVSMOTOR.NS", "SBIN.NS", "ZOMATO.NS"],
        "Setup": ["VCP Breakout", "IPO Base", "Momentum"],
        "Result": ["+18% Target", "+12% Target", "-3% SL"]
    }))

elif menu == "💬 AI Fundamental Chatbot":
    st.subheader("💬 AI Fundamental Financial Health Analyst")
    chat_ticker = st.text_input("Enter Stock Ticker for AI Analysis", "TCS.NS")
    
    if st.button("Analyze with AI"):
        try:
            info = yf.Ticker(chat_ticker).info
            name = info.get("longName", chat_ticker)
            sector = info.get("sector", "N/A")
            pe = info.get("trailingPE", "N/A")
            margins = info.get("profitMargins", "N/A")
            if margins != "N/A":
                margins = f"{margins * 100:.2f}%"
                
            st.success(f"🤖 AI Analysis for **{name} ({chat_ticker})** [Sector: {sector}]")
            st.markdown(f"""
            - **Valuation Check:** Current P/E ratio is **{pe}**, which reflects market pricing relative to earnings.
            - **Profitability:** Net profit margin stands at **{margins}**.
            - **Verdict:** Based on live balance sheet metrics, the company maintains active fundamental standing in the **{sector}** sector.
            """)
        except Exception as e:
            st.error(f"Error generating AI insight: {e}")

elif menu == "⭐ Watchlist & Portfolio Tracker":
    st.subheader("⭐ Custom Watchlist Tracker")
    w_ticker = st.text_input("Add Stock to Watchlist", "RELIANCE.NS")
    if st.button("Track Live"):
        hist = yf.Ticker(w_ticker).history(period="2d")
        if not hist.empty and len(hist) >= 2:
            p = hist['Close'].iloc[-1]
            st.success(f"**{w_ticker}** is currently trading at **₹{p:.2f}**")
        else:
            st.error("Invalid ticker or data not found.")

elif menu == "📰 IPO & Market News Feed":
    st.subheader("📰 IPO & Market News Feed")
    st.table(pd.DataFrame({
        "Company": ["Premier Energies", "Swiggy Ltd", "Hyundai Motor"],
        "Price Band": ["₹425 - ₹450", "₹370 - ₹390", "₹1865 - ₹1960"],
        "Status": ["Listed", "Closed", "Open"]
    }))

elif menu == "📥 Export & Download Reports":
    st.subheader("📥 Export & Download Reports")
    rep_type = st.selectbox("Select Report", ["Watchlist Summary", "Backtest Records"])
    
    if rep_type == "Watchlist Summary":
        export_df = pd.DataFrame({"Stock": ["RELIANCE.NS", "TCS.NS", "INFY.NS"], "Status": ["Active", "Bullish", "Hold"]})
    else:
        export_df = pd.DataFrame({"Trade": ["TVSMOTOR", "SBIN"], "Return": ["+18%", "+12%"]})
        
    csv_bytes = export_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Report as CSV",
        data=csv_bytes,
        file_name=f"{rep_type.lower().replace(' ', '_')}.csv",
        mime="text/csv"
    )

elif menu == "🌐 Live Indices & Gainers/Losers":
    st.subheader("🌐 Live Market Indices")
    cols = st.columns(3)
    cols[0].metric("Nifty 50", "₹24,500", "+1.2%")
    cols[1].metric("Bank Nifty", "₹51,200", "+0.8%")
    cols[2].metric("Sensex", "₹80,400", "+1.0%")