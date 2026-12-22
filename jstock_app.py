import streamlit as st

from jstock_prediction import (
    get_stock_data,
    calculate_moving_averages,
    calculate_rsi,
    generate_signal
)

st.set_page_config(page_title="Stock Predictor")

st.title("Stock Trading Predictor")

st.write("Analyze stock prices using moving averages and RSI.")

# List of available stock files
stock_files = [
    "AOSL.csv",
    "AP.csv",
    "APA.csv",
    "APAM.csv",
    "APD.csv",
    "APDN.csv"
]

# Let the user select a stock
ticker = st.selectbox("Choose a stock:", stock_files)

if st.button("Analyze Stock"):

    data = get_stock_data(ticker)

    if data.empty:
        st.error("No stock data found.")

    else:
        data = calculate_moving_averages(data)
        data = calculate_rsi(data)

        signal = generate_signal(data)

        st.subheader("Trading Signal")

        if signal == "BUY":
            st.success(signal)

        elif signal == "SELL":
            st.error(signal)

        else:
            st.warning(signal)

        latest = data.iloc[-1]

        col1, col2, col3 = st.columns(3)

        col1.metric("Current Price", f"${latest['Close']:.2f}")
        col2.metric("SMA 20", f"${latest['SMA_20']:.2f}")
        col3.metric("SMA 50", f"${latest['SMA_50']:.2f}")

        st.metric("RSI", f"{latest['RSI']:.2f}")

        st.subheader("Stock Price Chart")
        st.line_chart(data[["Close", "SMA_20", "SMA_50"]])

        st.subheader("RSI Chart")
        st.line_chart(data["RSI"])

        st.subheader("Latest Stock Information")
        st.dataframe(data.tail())

