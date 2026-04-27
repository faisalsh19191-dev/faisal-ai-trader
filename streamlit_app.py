import streamlit as st

st.title("🚀 Faisal AI Trader")

st.write("مرحبا فيصل 👋")
st.write("منصتك الذكية للأسهم شغالة بنجاح!")

symbol = st.text_input("ادخل رمز السهم (مثال: AAPL)")

if symbol:
    st.success(f"تم إدخال السهم: {symbol}")
