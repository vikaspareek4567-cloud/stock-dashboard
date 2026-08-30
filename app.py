 elif menu == "Stock Chart Technicals":
    st.subheader("Professional Candlestick Chart with Multi-Timeframe, RSI, MACD & Volume")
    
    stock_options = [
        "MARUTI.NS", "RELIANCE.NS", "TATAMOTORS.NS", "TCS.NS", "INFY.NS", 
        "SBIN.NS", "HDFCBANK.NS", "ICICIBANK.NS", "ITC.NS", "WIPRO.NS", 
        "ZOMATO.NS", "PAYTM.NS", "ADANIENT.NS", "BAJFINANCE.NS"
    ]
    
    col_s1, col_s2, col_s3 = st.columns([2, 1, 1])
    ticker_input = col_s1.selectbox("Select or Search NSE Ticker", stock_options, index=0)
    custom_ticker = col_s2.text_input("Or Type Custom Ticker", "")
    active_ticker = custom_ticker.upper().strip() if custom_ticker else ticker_input

    # Timeframe selection for professional trading view
    tf_choice = col_s3.selectbox("Select Timeframe", ["Daily (1D)", "Weekly (1W)", "Monthly (1M)"], index=0)
    interval_map = {"Daily (1D)": "1d", "Weekly (1W)": "1wk", "Monthly (1M)": "1mo"}
    selected_interval = interval_map[tf_choice]

    col_i1, col_i2, col_i3, col_i4 = st.columns(4)
    show_sma = col_i1.checkbox("50 SMA", value=True)
    show_rsi = col_i2.checkbox("RSI (14)", value=True)
    show_macd = col_i3.checkbox("MACD", value=True)
    show_vol = col_i4.checkbox("Volume", value=True)

    if active_ticker:
        try:
            df = yf.download(active_ticker, period="2y", interval=selected_interval, progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.droplevel(1)
            
            if df.empty:
                st.error("No data found for this ticker and timeframe.")
            else:
                df['SMA_50'] = df['Close'].rolling(window=50).mean()
                
                delta = df['Close'].diff()
                gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
                loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
                rs = gain / loss
                df['RSI'] = 100 - (100 / (1 + rs))
                
                exp1 = df['Close'].ewm(span=12, adjust=False).mean()
                exp2 = df['Close'].ewm(span=26, adjust=False).mean()
                df['MACD'] = exp1 - exp2
                df['Signal_Line'] = df['MACD'].ewm(span=9, adjust=False).mean()

                curr = float(df['Close'].iloc[-1])
                st.success(f"Stock: {active_ticker} | Timeframe: {tf_choice} | LTP: ₹{curr:.2f}")

                row_heights = [0.5]
                subplot_titles = [f"{active_ticker} ({tf_choice}) Candlestick & SMA"]
                if show_rsi:
                    row_heights.append(0.2)
                    subplot_titles.append("Relative Strength Index (RSI)")
                if show_macd:
                    row_heights.append(0.2)
                    subplot_titles.append("MACD & Signal Line")
                if show_vol:
                    row_heights.append(0.2)
                    subplot_titles.append("Volume")

                fig = make_subplots(rows=len(row_heights), cols=1, shared_xaxes=True, vertical_spacing=0.05, row_heights=row_heights, subplot_titles=subplot_titles)

                fig.add_trace(go.Candlestick(
                    x=df.index,
                    open=df['Open'],
                    high=df['High'],
                    low=df['Low'],
                    close=df['Close'],
                    name='Candlestick',
                    increasing_line_color='#238636', decreasing_line_color='#f85149'
                ), row=1, col=1)

                if show_sma:
                    fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], mode='lines', name='50 SMA', line=dict(color='#f0883e', width=1.5, dash='dash')), row=1, col=1)

                current_row = 2
                if show_rsi:
                    fig.add_trace(go.Scatter(x=df.index, y=df['RSI'], mode='lines', name='RSI', line=dict(color='#d2a8ff', width=1.5)), row=current_row, col=1)
                    fig.add_hline(y=70, line_dash="dash", line_color="red", row=current_row, col=1)
                    fig.add_hline(y=30, line_dash="dash", line_color="green", row=current_row, col=1)
                    current_row += 1

                if show_macd:
                    fig.add_trace(go.Scatter(x=df.index, y=df['MACD'], mode='lines', name='MACD', line=dict(color='#3fb950', width=1.5)), row=current_row, col=1)
                    fig.add_trace(go.Scatter(x=df.index, y=df['Signal_Line'], mode='lines', name='Signal', line=dict(color='#f85149', width=1.5)), row=current_row, col=1)
                    current_row += 1

                if show_vol:
                    fig.add_trace(go.Bar(x=df.index, y=df['Volume'], name='Volume', marker_color='#238636'), row=current_row, col=1)

                fig.update_layout(template='plotly_dark', height=750, showlegend=False, xaxis_rangeslider_visible=False)
                st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error loading timeframe chart: {e}")