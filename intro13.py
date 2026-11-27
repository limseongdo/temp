import streamlit as st

st.title("구매 금액 계산")
name = st.text_input("메론")
price = st.number_input("단가", min_value=1, value=8000)
quantity = st.number_input("수량", min_value=1, value=3)
total = price * quantity
st.metric("총액", f"{total:,}원")

if st.button("구매 금액"):
    st.write(f"{name.strip()} {quantity:,}개 총 {total:,}원입니다.")