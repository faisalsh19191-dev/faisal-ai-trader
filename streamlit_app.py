import streamlit as st
import yfinance as yf

st.title("🚀 Faisal AI Trader")

st.write("مرحبا فيصل 👋")
st.write("منصتك الذكية للأسهم")

symbol = st.text_input("ادخل رمز السهم (مثال: AAPL)")

if symbol:
    stock = yf.Ticker(symbol)
    data = stock.history(period="1d")

    if not data.empty:
        price = data["Close"].iloc[-1]
        st.success(f"السعر الحالي: ${price:.2f}")

        if price > data["Open"].iloc[-1]:
            st.write("📈 الاتجاه: صاعد")
            st.write("💡 التوصية: شراء")
        else:
            st.write("📉 الاتجاه: هابط")
            st.write("💡 التوصية: انتظار")

        target = price * 1.05
        stop = price * 0.95

        st.write(f"🎯 الهدف: ${target:.2f}")
        st.write(f"🛑 وقف الخسارة: ${stop:.2f}")
    else:
        st.error("السهم غير صحيح")
