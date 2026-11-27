import io
import pandas as pd
import streamlit as st

st.title("CSV 미리보기")
uploaded = st.file_uploader("CSV 파일", type=["csv"])
if uploaded is None:
    st.info("CSV 파일을 올리면 행 수와 열 이름을 보여 줍니다.")
    st.stop()
try:
    df = pd.read_csv(io.BytesIO(uploaded.getvalue()), encoding="utf-8")
except (UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError):
    st.error("UTF-8 CSV 파일인지 확인하세요.")
    st.stop()
missing = {"product", "quantity", "price"} - set(df.columns)
if missing:
    st.error(f"없는 열: {', '.join(sorted(missing))}")
else :
    st.success(f"{len(df)}행, 열: {', '.join(df.columns)}")
    st.dataframe(df, hide_index=True)