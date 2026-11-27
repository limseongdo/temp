import time
from pathlib import Path
import pandas as pd
import streamlit as st

st.title("캐시로 읽기 속도 비교")
csv_path = Path(__file__).resolve().parents[2] / "data" / "sales.csv"

@st.cache_data
def load(path):
    time.sleep(1)
    return pd.read_csv(path)

start = time.perf_counter()
df = load(str(csv_path))
elapsed = time.perf_counter() - start
st.dataframe(df, hide_index=True)
st.write(f"읽기 시간: {elapsed:.2f}초")
if st.button("캐시 지우기"):
    load.clear()
    st.info("다음 실행에서 파일을 다시 읽습니다.")