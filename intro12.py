import streamlit as st
st.title("과일 가게")
left, right = st.columns(2)
with left:
    st.header("메론")
    st.markdown("**품격 있는 선물** 메론입니다.")
with right:
    st.header("가격")
    st.write("10000원")
    st.sidebar.write("상품 설명을 읽고 가격을 확인해주세요.")