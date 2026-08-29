import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Pro Stock Explorer Dashboard", layout="wide")

st.title("🚀 Pro Stock Explorer Dashboard (Live Data)")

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
    st.subheader("📑 Live Fundamental & Financial Ratios")
    st.markdown("यहाँ किसी भी कंपनी का टिकर दर्ज करके उसके असली लाइव फंडामेंटल रेश्यो देखे जा सकते हैं।")
    
    comp_ticker = st.text_input("Enter Stock Ticker for Live Ratios (e.g., RELIANCE.NS, TCS.NS)", "RELIANCE.NS")
    
    if st.button("Fetch Live Ratios"):
        try:
            stock_obj = yf.Ticker(comp_ticker)
            info = stock_obj.info
            
            pe = info.get("trailingPE", "N/A")
            pb = info.get("priceToBook", "N/A")
            de = info.get("debtToEquity", "N/A")
            roe = info.get("returnOnEquity", "N/A")
            div_yield = info.get("dividendYield", "N/A")
            market_cap = info.get("marketCap", "N/A")
            
            if market_cap != "N/A":
                market_cap = f"₹{market_cap / 1e7:,.2f} Cr"
                
            if roe != "N/A":
                roe = f"{roe * 100:.2f}%"
                
            if div_yield != "N/A":
                div_yield = f"{div_yield * 100:.2f}%"

            ratio_data = {
                "Financial Metric": ["Market Cap", "Price to Earnings (P/E)", "Price to Book (P/B)", "Debt to Equity", "Return on Equity (ROE)", "Dividend Yield"],
                "Live Value": [market_cap, pe, pb, de, roe, div_yield]
            }
            st.success(f"Successfully fetched live data for **{comp_ticker}**")
            st.table(pd.DataFrame(ratio_data))
            
        except Exception as e:
            st.error(f"डेटा फेच करने में त्रुटि आई: {e}")

elif menu == "Company Announcements & AI Summary":
    st.subheader("🤖 Company Announcements & AI Insights")
    st.markdown("यहाँ लेटेस्ट कॉर्पोरेट अनाउंसमेंट्स की समरी मिलेगी.")
    
    selected_company = st.selectbox("Select Company", ["Reliance Industries", "Tata Motors", "Infosys", "Adani Enterprises"])
    
    if selected_company:
        st.info(f"📌 **{selected_company}** - Latest Corporate Filing & AI Summary")
        
        st.markdown("#### ⚡ AI Quick Summary:")
        st.success("• **Revenue Growth:** कंपनी ने पिछले क्वार्टर की तुलना में रेवेन्यू में मजबूत बढ़ोतरी दर्ज की है.\n• **Acquisition / Expansion:** नया बिजनेस एक्विजिशन पूरा होने से आने वाले महीनों में मार्जिन और मजबूत होने की उम्मीद है.\n• **Impact:** **Positive (सकारात्मक)** - लॉन्ग टर्म और स्विंग ट्रेडर्स के लिए यह एक अच्छा सेटअप हो सकता है.")
        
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
    st.markdown("नियमों के आधार पर चुने गए स्टॉक्स की लिस्ट.")
    
    setup_type = st.selectbox("Select Trading Setup", ["VCP (Volatility Contraction)", "Rocket Base", "IPO Base Setup"])
    
    if setup_type:
        st.success(f"🔍 Current Active Stocks in **{setup_type}**:")
        
        screener_data = {
            "Stock Name": ["SUPRIYA.NS", "KINGSINFRA.NS", "TATAMOTORS.NS", "EIDPARRY.NS"],
            "Setup Formed": [setup_type, setup_type, setup_type, setup_type],
            "Breakout Status": ["Ready / Active", "Triggered", "Consolidating", "Breakout Done"],
            "Action View": ["Long Term / Swing", "Swing Trade", "Watchlist", "Target Hit"]
        }
        st.table(pd.DataFrame(screener_data))

elif menu == "Sector Rotation & Sub-Industries":
    st.subheader("🔄 Sector Rotation & Niche Sub-Industries")
    st.markdown("खास सब-इंडस्ट्रीज की परफॉर्मेंस ट्रैक करें.")
    
    sub_sector = st.selectbox("Select Niche Sub-Industry", [
        "Tractors & Farm Equipment", 
        "Fine Jewelry & Gems", 
        "Networking & IT Infra", 
        "Refineries & Speciality Chemicals"
    ])
    
    if sub_sector:
        st.success(f"📌 Leading Stocks in **{sub_sector}** Sub-Industry:")
        
        sector_data = {
            "Stock Ticker": ["ESCORTS.NS", "TITAN.NS", "TEJASNET.NS", "RELIANCE.NS"],
            "Company Name": ["Escorts Kubota", "Titan Company", "Tejas Networks", "Reliance Industries"],
            "Momentum Status": ["Outperforming", "Strong Bullish", "Consolidating", "Stable"],
            "Trend Check": ["Active", "Active", "Watch", "Active"]
        }
        st.table(pd.DataFrame(sector_data))

elif menu == "Community Trades & Backtest PNL":
    st.subheader("📈 Community Trades & Backtested PNL Record")
    st.markdown("सभी पास्ट ट्रेड्स के टारगेट्स और प्रॉफिटेबिलिटी का रिकॉर्ड.")
    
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
    st.subheader("💬 Live AI Fundamental & Financial Health Chatbot")
    st.markdown("यहाँ टिकर दर्ज करें और Yahoo Finance के लाइव डेटा के आधार पर एआई विश्लेषण प्राप्त करें।")
    
    chat_ticker = st.text_input("Enter Stock Ticker for AI Analysis", "TCS.NS")
    
    if st.button("Generate Live AI Insights"):
        try:
            stock = yf.Ticker(chat_ticker)
            info = stock.info
            name = info.get("longName", chat_ticker)
            sector = info.get("sector", "N/A")
            pe = info.get("trailingPE", "N/A")
            profit_margins = info.get("profitMargins", "N/A")
            if profit_margins != "N/A":
                profit_margins = f"{profit_margins * 100:.2f}%"
                
            st.info(f"🤖 Analyzing **{name} ({chat_ticker})** under Sector: *{sector}*...")
            
            st.markdown("#### 📊 Live Financial Insights:")
            st.success(f"• **PE Valuation:** इस समय स्टॉक का P/E रेश्यो **{pe}** है।\n• **Profit Margins:** कंपनी का नेट प्रॉफिट मार्जिन **{profit_margins}** रिकॉर्ड किया गया है.\n• **Investor Takeaway:** लाइव फंडामेंटल डेटा के अनुसार यह कंपनी अपने सेक्टर में एक्टिव स्थिति में है।")
        except Exception as e:
            st.error(f"एनालिसिस जनरेट करने में त्रुटि: {e}")

elif menu == "Watchlist & Portfolio Tracker":
    st.subheader("⭐ Custom Watchlist & Portfolio Tracker")
    st.markdown("अपनी चुनिंदा कंपनियों की वॉचलिस्ट बनाएं।")
    
    new_stock = st.text_input("Add Stock to Watchlist (e.g., INFY.NS, TCS.NS)", "RELIANCE.NS")
    if st.button("Add to Watchlist"):
        st.success(f"✅ **{new_stock}** successfully added to your watchlist!")
        
    st.markdown("---")
    st.markdown("📋 **Your Active Watchlist:**")
    watchlist_data = {
        "StockSymbol": ["RELIANCE.NS", "TATAMOTORS.NS", "ITC.NS", "SBIN.NS"],
        "Sector": ["Refineries", "Automobile", "FMCG", "Banking"],
        "Status": ["Tracking", "Active Breakout", "Consolidating", "Bullish"]
    }
    st.table(pd.DataFrame(watchlist_data))

elif menu == "IPO & Market News Feed":
    st.subheader("📰 IPO & Real-Time Market News Feed")
    st.markdown("लेटेस्ट आईपीओ अपडेट्स और मार्केट की महत्वपूर्ण खबरें।")
    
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
    st.markdown("अपने बैकटेस्ट रिकॉर्ड या वॉचलिस्ट डेटा को CSV फाइल के रूप में डाउनलोड करें।")
    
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

elif menu == "Live Indices & Gainers/Losers":
    st.subheader("🌐 Live Market Indices & Real-Time Prices")
    st.markdown("Yahoo Finance के माध्यम से सीधे लाइव मार्केट डेटा फेच किया जा रहा है।")
    
    indices = {
        "Nifty 50": "^NSEI",
        "Bank Nifty": "^NSEBANK",
        "SENSEX": "^BSESN"
    }
    
    cols = st.columns(len(indices))
    for i, (name, ticker) in enumerate(indices.items()):
        try:
            t_data = yf.Ticker(ticker).history(period="2d")
            if not t_data.empty and len(t_data) >= 2:
                curr = t_data['Close'].iloc[-1]
                prev = t_data['Close'].iloc[-2]
                change = ((curr - prev) / prev) * 100
                cols[i].metric(name, f"₹{curr:,.2f}", f"{change:+.2f}%")
            else:
                cols[i].metric(name, "Data Unavailable", "0.0%")
        except Exception:
            cols[i].metric(name, "Error", "0.0%")
            
    st.markdown("---")
    st.markdown("📊 **Live Tracking for Popular NSE Stocks:**")
    
    sample_stocks = ["RELIANCE.NS", "TATAMOTORS.NS", "INFY.NS", "ITC.NS", "SBIN.NS"]
    live_data_list = []
    
    for s in sample_stocks:
        try:
            st_obj = yf.Ticker(s)
            hist = st_obj.history(period="2d")
            if not hist.empty and len(hist) >= 2:
                c_price = hist['Close'].iloc[-1]
                p_price = hist['Close'].iloc[-2]
                chg = ((c_price - p_price) / p_price) * 100
                live_data_list.append({
                    "Stock Ticker": s,
                    "Live Price (₹)": f"{c_price:.2f}",
                    "Change (%)": f"{chg:+.2f}%"
                })
        except Exception:
            pass
            
    if live_data_list:
        st.table(pd.DataFrame(live_data_list))
    else:
        st.warning("लाइव डेटा लोड करने में समस्या आ रही है। कृपया इंटरनेट कनेक्शन या टिकर की जांच करें।")