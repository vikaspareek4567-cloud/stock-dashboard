    elif menu == "Live Indices & Gainers/Losers":
    st.subheader("🌐 Live Market Indices & Real-Time Prices")
    st.markdown("Yahoo Finance के माध्यम से सीधे लाइव मार्केट डेटा फेच किया जा रहा है।")
    
    # इंडेक्स टिकर्स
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