import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Binance Crypto Price Predictor")

symbol = st.text_input("أدخل رمز العملة (مثلاً: BTCUSDT):", "BTCUSDT")

if st.button("🔮 تنبّأ بالسعر"):
    try:
        url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1h&limit=100"
        data = requests.get(url).json()
        df = pd.DataFrame(data, columns=[
            "time","open","high","low","close","volume","close_time",
            "qav","num_trades","tbbav","tbqav","ignore"
        ])
        df["close"] = df["close"].astype(float)

        st.line_chart(df["close"])

        last_price = df["close"].iloc[-1]
        predicted = last_price * 1.02  # توقع بسيط +2%
        st.success(f"السعر الحالي: {last_price:.2f} 💰")
        st.info(f"السعر المتوقع بعد فترة قصيرة: {predicted:.2f} 🚀")

    except Exception as e:
        st.error("⚠️ حدث خطأ أثناء جلب البيانات أو التنبؤ.")
