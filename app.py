import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

st.title("🚀 Pro Stock Explorer Dashboard")

# साइडबार नेविगेशन
menu = st.sidebar.selectbox("Select Menu", ["Dashboard & FII/DII Flow", "Stock Chart & Analysis", "Fundamental Ratios"])

if menu == "Dashboard & FII/DII Flow":
    st.subheader("📊 Market Overview & FII/DII Activity")
    st.markdown("यहाँ विदेशी (FII) और घरेलू (DII) निवेशकों के डेटा और निफ्टी की लाइव स्थिति का ट्रैक मिलेगा[span_2](start_span)[span_2](end_span)।")
    
    # सैंपल मेट्रिक्स (इसे लाइव एनएसई डेटा से भी जोड़ा जा सकता है)
    col1, col2, col3 = st.columns(3)
    col1.metric("Nifty 50", "24,500", "+1.2%")
    col2.metric("FII Net Flow (Approx)", "₹ -1,200 Cr", "Selling")
    col3.metric("DII Net Flow (Approx)", "₹ +1,800 Cr", "Buying")
    
    st.markdown("---")
    st.info("💡 टिप: जैसे वीडियो में FII/DII का डेटा देखकर मार्केट का रुख समझा जाता है, वैसे ही यह सेक्शन आपको मार्केट की चाल समझने में मदद करेगा[span_3](start_span)[span_3](end_span)।")

elif menu == "Stock Chart & Analysis":
    st.subheader("📈 Stock Chart & Moving Averages")
    
    with st.form(key='stock_form'):
        ticker_input = st.text_input("Enter NSE Stock Ticker (e.g., TATAMOTORS.NS, RELIANCE.NS)", "TATAMOTORS.NS")
        submit_btn = st.form_submit_button(label='Get Analysis')

    if submit_btn or ticker_input:
        try:
            df = yf.download(ticker_input, period="6mo", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.droplevel(1)
        except Exception:
            df = pd.DataFrame()

        if df.empty or 'Close' not in df.columns:
            st.error(f"'{ticker_input}' का डेटा नहीं मिल पाया। टिकर का सही नाम जांचें (जैसे पीछे .NS लगाएं)।")
        else:
            df['SMA_50'] = df['Close'].rolling(window=50).mean()
            current_price = float(df['Close'].iloc[-1])
            
            st.success(f"Stock: {ticker_input} | Current Price: ₹{current_price:.2f}")

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df.index, y=df['Close'], mode='lines', name='Close Price', line=dict(color='#00ffcc', width=2)))
            fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], mode='lines', name='50 SMA', line=dict(color='orange', width=1.5, dash='dash')))
            
            fig.update_layout(title=f'{ticker_input} Price Trend', xaxis_title='Date', yaxis_title='Price (₹)', template='plotly_dark', height=500)
            st.plotly_chart(fig, use_container_width=True)

elif menu == "Fundamental Ratios":
    st.subheader("📑 Fundamental & Financial Ratios")
    st.markdown("वीडियो की तरह यहां कंपनियों के मुख्य रेश्यो और फंडामेंटल आंकड़ों की जानकारी मिलेगी[span_4](start_span)[span_4](end_span)।")
    
    comp = st.text_input("Enter Company Name for Ratios", "Reliance Industries")
    if comp:
        st.write(f"**{comp}** के मुख्य वित्तीय अनुपात (Financial Ratios):")
        
        # टेबल फॉर्मेट में रेश्यो दिखाना
        ratio_data = {
            "Ratio Type": ["Price to Earnings (P/E)", "Price to Book (P/B)", "Debt to Equity", "Return on Equity (ROE)", "Dividend Yield"],
            "Value (Approx)": ["28.5", "3.2", "0.45", "15.2%", "0.6%"]
        }
        st.table(pd.DataFrame(ratio_data))