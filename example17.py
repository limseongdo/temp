import streamlit as st

st.title("수강 신청")
with st.form("signup"):
    name = st.text_input("이름")
    email = st.text_input("이메일")
    hours = st.number_input("주당 학습 시간", min_value=0, max_value=40, value=5)
    submitted = st.form_submit_button("신청")
if submitted:
    errors = []
    if not name.strip():
        errors.append("이름을 입력하세요.")
    if "@" not in email:
        errors.append("이메일 형식을 확인하세요.")
    if hours < 2:
        errors.append("주당 2시간 이상이 필요합니다.")
    if errors:
        for message in errors:
            st.error(message)
    else:   
        st.success(f"{name.strip()}님, 신청이 접수되었습니다.")