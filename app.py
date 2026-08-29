import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

st.title("🚀 Pro Stock Explorer Dashboard")

# साइडबार नेविगेशन
menu = st.sidebar.selectbox("Select Menu", ["Dashboard & FII/DII Flow", "Stock Chart & Analysis", "Fundamental Ratios", "Company Announcements & AI Summary"])

if menu == "Dashboard & FII/DII Flow":
    st.subheader("📊 Market Overview & FII/DII Activity")
    st.markdown("यहाँ विदेशी (FII) और घरेलू (DII) निवेशकों के डेटा और निफ्टी की लाइव स्थिति का ट्रैक मिलेगा.")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Nifty 50", "24,500", "+1.2%")
    col2.metric("FII Net Flow (Approx)", "₹ -1,200 Cr", "Selling")
    col3.metric("DII Net Flow (Approx)", "₹ +1,800 Cr", "Buying")
    
    st.markdown("---")
    st.info("💡 टिप: जैसे वीडियो में FII/DII का डेटा देखकर मार्केट का रुख समझा जाता है, वैसे ही यह सेक्शन आपको मार्केट की चाल समझने में मदद करेगा.")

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
    st.markdown("वीडियो की तरह यहां कंपनियों के मुख्य रेश्यो और फंडामेंटल आंकड़ों की जानकारी मिलेगी.")
    
    comp = st.text_input("Enter Company Name for Ratios", "Reliance Industries")
    if comp:
        st.write(f"**{comp}** के मुख्य वित्तीय अनुपात (Financial Ratios):")
        
        ratio_data = {
            "Ratio Type": ["Price to Earnings (P/E)", "Price to Book (P/B)", "Debt to Equity", "Return on Equity (ROE)", "Dividend Yield"],
            "Value (Approx)": ["28.5", "3.2", "0.45", "15.2%", "0.6%"]
        }
        st.table(pd.DataFrame(ratio_data))

elif menu == "Company Announcements & AI Summary":
    st.subheader("🤖 Company Announcements & AI Insights")
    st.markdown("जैसे वीडियो में 100 पन्नों की रिपोर्ट को एआई के जरिए शॉर्ट में पढ़ा जाता है, वैसे ही यहाँ लेटेस्ट कॉर्पोरेट अनाउंसमेंट्स की एआई समरी मिलेगी.")
    
    selected_company = st.selectbox("Select Company", ["Reliance Industries", "Tata Motors", "Infosys", "Adani Enterprises"])
    
    if selected_company:
        st.info(f"📌 **{selected_company}** - Latest Corporate Filing & AI Summary")
        
        # सैंपल एआई समरी कार्ड
        st.markdown("#### ⚡ AI Quick Summary:")
        st.success("• **Revenue Growth:** कंपनी ने पिछले क्वार्टर की तुलना में रेवेन्यू में 20% की शानदार बढ़ोतरी दर्ज की है.\n• **Acquisition / Expansion:** नया बिजनेस एक्विजिशन पूरा होने से आने वाले महीनों में मार्जिन और मजबूत होने की उम्मीद है.\n• **Impact:** **Positive (सकारात्मक)** - लॉन्ग टर्म और स्विंग ट्रेडर्स के लिए यह एक अच्छा सेटअप हो सकता है.")
        
        st.markdown("---")
        st.markdown("📂 **Recent Announcements List:**")
        announcements = {
            "Date": ["30 Oct 2025", "28 Oct 2025", "25 Oct 2025"],
            "Event Type": ["Financial Results & Earnings", "Share Acquisition Details", "Investor Meet Update"],
            "Status": ["Positive", "Neutral", "Positive"]
        }
        st.table(pd.DataFrame(announcements))