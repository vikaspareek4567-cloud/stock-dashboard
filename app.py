 elif menu == "Swing Algo Screener":
    st.subheader("🎯 Live Swing Algo Setup Screener")
    st.markdown("यह स्क्रीनर चुनिंदा लोकप्रिय NSE स्टॉक्स का लाइव डेटा स्कैन करके उनके ब्रेकआउट या मूविंग एवरेज सेटअप की जांच करता है।")
    
    setup_type = st.selectbox("Select Trading Setup", ["Moving Average Support / Bullish", "Momentum Breakout Check"])
    
    if st.button("Run Live Screener Scan"):
        with st.spinner("Scanning market data... Please wait."):
            # कुछ प्रमुख लिक्विड स्टॉक्स की लिस्ट जिन पर स्कैन चलाया जाएगा
            scan_stocks = ["TATAMOTORS.NS", "RELIANCE.NS", "INFY.NS", "SBIN.NS", "TCS.NS", "ITC.NS", "AXISBANK.NS", "SUNPHARMA.NS", "MARUTI.NS", "NTPC.NS"]
            scanner_results = []
            
            for stock in scan_stocks:
                try:
                    df_s = yf.download(stock, period="3mo", progress=False)
                    if isinstance(df_s.columns, pd.MultiIndex):
                        df_s.columns = df_s.columns.droplevel(1)
                        
                    if not df_s.empty and len(df_s) >= 50:
                        df_s['SMA_50'] = df_s['Close'].rolling(window=50).mean()
                        curr_p = float(df_s['Close'].iloc[-1])
                        sma_50_val = float(df_s['SMA_50'].iloc[-1])
                        prev_p = float(df_s['Close'].iloc[-2])
                        chg_pct = ((curr_p - prev_p) / prev_p) * 100
                        
                        # लॉजिक: यदि कीमत 50 SMA से ऊपर है तो बुलिश सेटअप माना जाएगा
                        if curr_p > sma_50_val:
                            status = "Bullish / Above 50 DMA"
                            action = "Active Setup"
                        else:
                            status = "Below 50 DMA"
                            action = "Watch / Avoid"
                            
                        scanner_results.append({
                            "Stock Ticker": stock,
                            "Live Price (₹)": f"{curr_p:.2f}",
                            "1Day Change (%)": f"{chg_pct:+.2f}%",
                            "Setup Status": status,
                            "Action": action
                        })
                except Exception:
                    pass
                    
            if scanner_results:
                st.success(f"सफलतापूर्वक {len(scanner_results)} स्टॉक्स का लाइव स्कैन पूरा हुआ!")
                st.table(pd.DataFrame(scanner_results))
            else:
                st.error("डेटा स्कैन करने में कोई समस्या आई। कृपया पुनः प्रयास करें।")