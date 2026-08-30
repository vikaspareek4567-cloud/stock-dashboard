 elif menu == "Watchlist & Portfolio Tracker":
    st.subheader("⭐ Live Custom Watchlist Tracker")
    st.markdown("अपनी पसंद के स्टॉक्स जोड़ें और उनके लाइव दाम ट्रैक करें।")
    
    # यूजर से टिकर इनपुट लें
    user_ticker = st.text_input("Add Stock Ticker to Watchlist (e.g., RELIANCE.NS, TCS.NS, INFY.NS)", "RELIANCE.NS")
    
    if st.button("Add & Track Live"):
        try:
            st_data = yf.Ticker(user_ticker).history(period="2d")
            if not st_data.empty and len(st_data) >= 2:
                cp = st_data['Close'].iloc[-1]
                pp = st_data['Close'].iloc[-2]
                chg = ((cp - pp) / pp) * 100
                
                st.success(f"✅ **{user_ticker}** सफलतापूर्वक ट्रैक किया जा रहा है!")
                
                watch_df = pd.DataFrame([{
                    "Stock Ticker": user_ticker,
                    "Live Price (₹)": f"{cp:.2f}",
                    "Change (%)": f"{chg:+.2f}%",
                    "Status": "Active Tracking"
                }])
                st.table(watch_df)
            else:
                st.error("इस टिकर का डेटा नहीं मिल पाया। सही टिकर दर्ज करें (जैसे .NS जोड़कर)।")
        except Exception as e:
            st.error(f"त्रुटि: {e}")

elif menu == "IPO & Market News Feed":
    st.subheader("📰 Live Market News & IPO Updates")
    st.markdown("मार्केट की ताजा खबरें और लाइव अपडेट्स सीधे Yahoo Finance से।")
    
    try:
        # ब्रॉड मार्केट न्यूज के लिए ^NSEI (Nifty 50) की लाइव खबरें फेच करें
        nifty_ticker = yf.Ticker("^NSEI")
        market_news = nifty_ticker.news
        
        if market_news:
            st.markdown("🔥 **Latest Market & Financial News:**")
            for n in market_news[:5]:
                title = n.get('title', 'No Title')
                publisher = n.get('publisher', 'Financial Source')
                link = n.get('link', '#')
                st.markdown(f"- **[{title}]({link})** — *{publisher}*")
        else:
            st.info("वर्तमान में कोई नई बाजार खबर उपलब्ध नहीं है।")
            
    except Exception as e:
        st.warning(f"न्यूज लोड करने में समस्या: {e}")
        
    st.markdown("---")
    st.markdown("🚀 **Active IPO Watch:**")
    ipo_data = {
        "Company Name": ["Premier Energies", "Swiggy Ltd", "Hyundai Motor India"],
        "Price Band": ["₹425 - ₹450", "₹370 - ₹390", "₹1865 - ₹1960"],
        "IPO Status": ["Listed & Active", "Closed / Listing", "Open for Bidding"]
    }
    st.table(pd.DataFrame(ipo_data))