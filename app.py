import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Pro Stock & Signal Dashboard", layout="wide")

st.title("⚡ Pro Stock Dashboard with AI Buy/Sell Signals")

# साइडबार वॉचलिस्ट और पोर्टफोलियो इनपुट्स
st.sidebar.header("Portfolio & Watchlist Settings")
default_watchlist = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "TATAMOTORS.NS"]
watchlist_input = st.sidebar.text_area("Watchlist Tickers (comma separated)", value=", ".join(default_watchlist))
watchlist = [t.strip().upper() for t in watchlist_input.split(",") if t.strip()]

st.sidebar.subheader("Enter Holding Details")
holdings = {}
for t in watchlist:
    col_q, col_p = st.sidebar.columns(2)
    qty = col_q.number_input(f"Qty ({t})", min_value=0, value=10, key=f"qty_{t}")
    buy_p = col_p.number_input(f"Buy Price ({t})", min_value=0.0, value=1000.0, key=f"buy_{t}")
    holdings[t] = {"qty": qty, "buy_price": buy_p}

selected_ticker = st.sidebar.selectbox("Select Stock for Detailed Chart", watchlist)
period_option = st.sidebar.selectbox("Select Time Period", ["1mo", "6mo", "1y", "5y"])

# पोर्टफोलियो और सिग्नल समरी कैलकुलेशन
st.subheader("📊 Portfolio P&L & Smart Signals Overview")
portfolio_data = []
total_investment = 0
total_current_value = 0

for t in watchlist:
    try:
        stock_obj = yf.Ticker(t)
        df_hist = stock_obj.history(period="3mo")
        if not df_hist.empty:
            current_price = df_hist['Close'].iloc[-1]
            prev_close = df_hist['Close'].iloc[-2] if len(df_hist) > 1 else current_price
            change = current_price - prev_close
            pct_change = (change / prev_close) * 100
            
            # टेक्निकल इंडिकेटर्स (SMA और RSI)
            df_hist['SMA_50'] = df_hist['Close'].rolling(window=20).mean()
            delta = df_hist['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            df_hist['RSI'] = 100 - (100 / (1 + rs))
            
            latest_rsi = df_hist['RSI'].iloc[-1]
            latest_sma = df_hist['SMA_50'].iloc[-1]
            
            # स्मार्ट बाय/सेल लॉजिक
            signal = "🟡 HOLD"
            if latest_rsi < 40 and current_price > latest_sma:
                signal = "🟢 STRONG BUY"
            elif latest_rsi > 70:
                signal = "🔴 OVERBOUGHT (SELL)"
            elif current_price < latest_sma:
                signal = "🔴 BEARISH (SELL)"
            
            qty = holdings[t]["qty"]
            buy_price = holdings[t]["buy_price"]
            investment = qty * buy_price
            current_val = qty * current_price
            pnl = current_val - investment
            pnl_pct = (pnl / investment * 100) if investment > 0 else 0
            
            total_investment += investment
            total_current_value += current_val
            
            portfolio_data.append({
                "Ticker": t,
                "Current Price (₹)": round(current_price, 2),
                "Change (%)": round(pct_change, 2),
                "RSI": round(latest_rsi, 2) if not pd.isna(latest_rsi) else 50,
                "Smart Signal": signal,
                "P&L (₹)": round(pnl, 2),
                "P&L (%)": round(pnl_pct, 2)
            })
    except:
        pass

if portfolio_data:
    df_portfolio = pd.DataFrame(portfolio_data)
    st.dataframe(df_portfolio, use_container_width=True)
    
    total_pnl = total_current_value - total_investment
    total_pnl_pct = (total_pnl / total_investment * 100) if total_investment > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Investment", f"₹{total_investment:,.2f}")
    col2.metric("Current Portfolio Value", f"₹{total_current_value:,.2f}")
    col3.metric("Total Net P&L", f"₹{total_pnl:,.2f}", delta=f"{total_pnl_pct:.2f}%")

    # पोर्टफोलियो को परमानेंट सीएसवी के रूप में डाउनलोड करने का बटन
    csv_portfolio = df_portfolio.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Complete Portfolio P&L Report as CSV",
        data=csv_portfolio,
        file_name="my_portfolio_report.csv",
        mime="text/csv"
    )

# चुने गए शेयर का डिटेल्ड चार्ट
if selected_ticker:
    st.subheader(f"📈 Advanced Chart & Signals: {selected_ticker}")
    stock = yf.Ticker(selected_ticker)
    df = stock.history(period=period_option)
    
    if not df.empty:
        fig = go.Figure(data=[go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name=selected_ticker
        )])
        fig.update_layout(title=f"{selected_ticker} Candlestick Chart", xaxis_rangeslider_visible=False, height=500, template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("No data found.")