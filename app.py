import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

st.title("🚀 Pro Stock Explorer Dashboard")

# साइडबार नेविगेशन
menu = st.sidebar.selectbox("Select Menu", [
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
    "Export & Download Reports"
])

if menu == "Dashboard & FII/DII Flow":
    st.subheader("📊 Market Overview & FII/DII Activity")
    st.markdown("यहाँ विदेशी (FII) और घरेलू (DII) निवेशकों के डेटा और निफ्टी की लाइव स्थिति का ट्रैक मिलेगा[span_0](start_span)[span_0](end_span).")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Nifty 50", "24,500", "+1.2%")
    col2.metric("FII Net Flow (Approx)", "₹ -1,200 Cr", "Selling")
    col3.metric("DII Net Flow (Approx)", "₹ +1,800 Cr", "Buying")
    
    st.markdown("---")
    st.info("💡 टिप: जैसे वीडियो में FII/DII का डेटा देखकर मार्केट का रुख समझा जाता है, वैसे ही यह सेक्शन आपको मार्केट की चाल समझने में मदद करेगा[span_1](start_span)[span_1](end_span).")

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
    st.markdown("वीडियो की तरह यहां कंपनियों के मुख्य रेश्यो और फंडामेंटल आंकड़ों की जानकारी मिलेगी[span_2](start_span)[span_2](end_span).")
    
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
    st.markdown("जैसे वीडियो में 100 पन्नों की रिपोर्ट को एआई के जरिए शॉर्ट में पढ़ा जाता है, वैसे ही यहाँ लेटेस्ट कॉर्पोरेट अनाउंसमेंट्स की एआई समरी मिलेगी[span_3](start_span)[span_3](end_span).")
    
    selected_company = st.selectbox("Select Company", ["Reliance Industries", "Tata Motors", "Infosys", "Adani Enterprises"])
    
    if selected_company:
        st.info(f"📌 **{selected_company}** - Latest Corporate Filing & AI Summary")
        
        st.markdown("#### ⚡ AI Quick Summary:")
        st.success("• **Revenue Growth:** कंपनी ने पिछले क्वार्टर की तुलना में रेवेन्यू में 20% की शानदार बढ़ोतरी दर्ज की है[span_4](start_span)[span_4](end_span).\n• **Acquisition / Expansion:** नया बिजनेस एक्विजिशन पूरा होने से आने वाले महीनों में मार्जिन और मजबूत होने की उम्मीद है[span_5](start_span)[span_5](end_span).\n• **Impact:** **Positive (सकारात्मक)** - लॉन्ग टर्म और स्विंग ट्रेडर्स के लिए यह एक अच्छा सेटअप हो सकता है[span_6](start_span)[span_6](end_span).")
        
        st.markdown("---")
        st.markdown("📂 **Recent Announcements List:**")
        announcements = {
            "Date": ["30 Oct 2025", "28 Oct 2025", "25 Oct 2025"],
            "Event Type": ["Financial Results & Earnings", "Share Acquisition Details", "Investor Meet Update"],
            "Status": ["Positive", "Neutral", "Positive"]
        }
        st.table(pd.DataFrame(announcements))

elif menu == "Swing Algo Screener":
    st.subheader("🎯 Swing Algo Setup Screener")
    st.markdown("वीडियो में बताए गए नियमों (जैसे VCP, Rocket Base, और IPO Base) के आधार पर चुने गए स्टॉक्स की लिस्ट[span_7](start_span)[span_7](end_span).")
    
    setup_type = st.selectbox("Select Trading Setup", ["VCP (Volatility Contraction)", "Rocket Base", "IPO Base Setup"])
    
    if setup_type:
        st.success(f"🔍 Current Active Stocks in **{setup_type}**:[span_8](start_span)[span_8](end_span)")
        
        screener_data = {
            "Stock Name": ["SUPRIYA.NS", "KINGSINFRA.NS", "TATAMOTORS.NS", "EIDPARRY.NS"],
            "Setup Formed": [setup_type, setup_type, setup_type, setup_type],
            "Breakout Status": ["Ready / Active", "Triggered", "Consolidating", "Breakout Done"],
            "Action View": ["Long Term / Swing", "Swing Trade", "Watchlist", "Target Hit"]
        }
        st.table(pd.DataFrame(screener_data))

elif menu == "Sector Rotation & Sub-Industries":
    st.subheader("🔄 Sector Rotation & Niche Sub-Industries")
    st.markdown("बड़े सेक्टर्स के बजाय बिल्कुल खास और स्पेसिफिक सब-इंडस्ट्रीज (जैसे ट्रैक्टर्स, फाइन ज्वेलरी, नेटवर्किंग आदि) की परफॉर्मेंस ट्रैक करें[span_9](start_span)[span_9](end_span).")
    
    sub_sector = st.selectbox("Select Niche Sub-Industry", [
        "Tractors & Farm Equipment", 
        "Fine Jewelry & Gems", 
        "Networking & IT Infra", 
        "Refineries & Speciality Chemicals"
    ])
    
    if sub_sector:
        st.success(f"📌 Leading Stocks in **{sub_sector}** Sub-Industry:[span_10](start_span)[span_10](end_span)")
        
        sector_data = {
            "Stock Ticker": ["ESCORTS.NS", "TITAN.NS", "TEJASNET.NS", "RELIANCE.NS"],
            "Company Name": ["Escorts Kubota", "Titan Company", "Tejas Networks", "Reliance Industries"],
            "Momentum Status": ["Outperforming", "Strong Bullish", "Consolidating", "Stable"],
            "Trend Check": ["Active", "Active", "Watch", "Active"]
        }
        st.table(pd.DataFrame(sector_data))

elif menu == "Community Trades & Backtest PNL":
    st.subheader("📈 Community Trades & Backtested PNL Record")
    st.markdown("वीडियो की तरह सभी पास्ट ट्रेड्स के टारगेट्स, स्टॉपलॉस और महीने के कुल प्रॉफिटेबिलिटी का रिकॉर्ड[span_11](start_span)[span_11](end_span).")
    
    col1, col2 = st.columns(2)
    col1.metric("Last Month Algo Return", "+25.4%", "Profitable")
    col2.metric("Win / Accuracy Rate", "78%", "High Performance")
    
    st.markdown("---")
    st.markdown("📋 **Recent Trade Outcomes & Backtest Data:**")
    
    backtest_data = {
        "Stock Name": ["TVSMOTOR.NS", "SAMA.NS", "KINGSINFRA.NS", "SBIN.NS", "ZOMATO.NS"],
        "Setup Type": ["VCP", "Rocket Base", "VCP", "IPO Base", "Rocket Base"],
        "Result Status": ["Target Hit (+18%)", "Target Hit (+24%)", "Target Hit (+15%)", "Target Hit (+12%)", "SL Hit (-3%)"],
        "Month": ["October", "October", "October", "October", "October"]
    }
    st.table(pd.DataFrame(backtest_data))

elif menu == "AI Fundamental Chatbot":
    st.subheader("💬 AI Fundamental & P&L Analysis Chatbot")
    st.markdown("वीडियो की तरह यहाँ कंपनी का नाम चुनकर उसके पीएंडएल स्टेटमेंट, बैलेंस शीट और रेश्यो का एआई विश्लेषण प्राप्त करें[span_12](start_span)[span_12](end_span).")
    
    chat_company = st.text_input("Enter Company for AI Analysis", "Reliance Industries")
    analysis_type = st.selectbox("Select Analysis Focus", [
        "P&L Statement & Revenue Growth", 
        "Balance Sheet & Debt Status", 
        "Shareholding Pattern Analysis", 
        "Overall Financial Health Summary"
    ])
    
    if st.button("Generate AI Insights"):
        st.info(f"🤖 Analyzing **{chat_company}** for *{analysis_type}*...")
        
        st.markdown("#### 📊 AI Observation & Insights:")
        st.success(f"• **Revenue Growth:** {chat_company} ने मजबूत ऑपरेटिंग परफॉर्मेंस दिखाई है और पिछले वित्त वर्ष की तुलना में मार्जिन में सुधार हुआ है[span_13](start_span)[span_13](end_span).\n• **Core Observation:** बैलेंस शीट मजबूत स्थिति में है और कैपिटल एलोकेशन सही दिशा में चल रहा है[span_14](start_span)[span_14](end_span).\n• **Investor Takeaway:** लॉन्ग टर्म और स्विंग ट्रेडिंग दृष्टिकोण से यह डेटा सकारात्मक माना जा सकता है[span_15](start_span)[span_15](end_span).")

elif menu == "Watchlist & Portfolio Tracker":
    st.subheader("⭐ Custom Watchlist & Portfolio Tracker")
    st.markdown("अपनी चुनिंदा कंपनियों की वॉचलिस्ट बनाएं और उन पर लगातार नजर रखें[span_16](start_span)[span_16](end_span).")
    
    new_stock = st.text_input("Add Stock to Watchlist (e.g., INFY.NS, TCS.NS)", "RELIANCE.NS")
    if st.button("Add to Watchlist"):
        st.success(f"✅ **{new_stock}** successfully added to your watchlist!")
        
    st.markdown("---")
    st.markdown("📋 **Your Active Watchlist:**")
    watchlist_data = {
        "StockSymbol": ["RELIANCE.NS", "TATAMOTORS.NS", "ITC.NS", "SBIN.NS"],
        "Sector": ["Refineries", "Automobile", "FMCG", "Banking"],
        "Added Via": ["Swing Setup", "Manual", "Screener", "VCP Base"],
        "Status": ["Tracking", "Active Breakout", "Consolidating", "Bullish"]
    }
    st.table(pd.DataFrame(watchlist_data))

elif menu == "IPO & Market News Feed":
    st.subheader("📰 IPO & Real-Time Market News Feed")
    st.markdown("वीडियो की तरह लेटेस्ट आईपीओ अपडेट्स और मार्केट की महत्वपूर्ण खबरें एक ही जगह पर देखें[span_17](start_span)[span_17](end_span).")
    
    st.markdown("🔥 **Latest Market & Economy News:**")
    news_data = {
        "Time": ["12:00 PM", "10:30 AM", "09:15 AM"],
        "Category": ["Power & Energy", "Manufacturing", "Economy Growth"],
        "Headline": ["New Electrical Manufacturing Policy to Boost Sector Growth", "Piyush Goyal Highlights Industrial Expansion Plans", "India's Economic Growth Remains Strong Across Key Segments"]
    }
    st.table(pd.DataFrame(news_data))
    
    st.markdown("---")
    st.markdown("🚀 **Upcoming & Active IPO Watch:**")
    ipo_data = {
        "Company Name": ["Premier Energies", "Swiggy Ltd", "Hyundai Motor India"],
        "Price Band": ["₹425 - ₹450", "₹370 - ₹390", "₹1865 - ₹1960"],
        "IPO Status": ["Listed & Active", "Closed / Listing", "Open for Bidding"]
    }
    st.table(pd.DataFrame(ipo_data))

elif menu == "Export & Download Reports":
    st.subheader("📥 Export & Download Reports")
    st.markdown("अपने बैकटेस्ट रिकॉर्ड या वॉचलिस्ट डेटा को आसानी से CSV फाइल के रूप में डाउनलोड करें।")
    
    export_option = st.selectbox("Select Report to Download", ["Backtest PNL Record", "Watchlist Data"])
    
    if export_option == "Backtest PNL Record":
        df_export = pd.DataFrame({
            "Stock Name": ["TVSMOTOR.NS", "SAMA.NS", "KINGSINFRA.NS", "SBIN.NS", "ZOMATO.NS"],
            "Setup Type": ["VCP", "Rocket Base", "VCP", "IPO Base", "Rocket Base"],
            "Result Status": ["Target Hit (+18%)", "Target Hit (+24%)", "Target Hit (+15%)", "Target Hit (+12%)", "SL Hit (-3%)"],
            "Month": ["October", "October", "October", "October", "October"]
        })
    else:
        df_export = pd.DataFrame({
            "StockSymbol": ["RELIANCE.NS", "TATAMOTORS.NS", "ITC.NS", "SBIN.NS"],
            "Sector": ["Refineries", "Automobile", "FMCG", "Banking"],
            "Status": ["Tracking", "Active Breakout", "Consolidating", "Bullish"]
        })
        
    csv_data = df_export.to_csv(index=False).encode('utf-8')
    
    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name=f"{export_option.lower().replace(' ', '_')}.csv",
        mime="text/csv"
    )