#정상 CSV와 오류 CSV를 각각 준비하고 어떤 메시지가 나타나야 하는지 기록하세요.
#사용자에게 필수 열을 안내하는 설명을 추가합니다.
#1. 업로드 없음 처리
#2. 정상 3행 표시
#3. 잘못된 숫자 거부 
#4. 필수 열 이름 안내

import streamlit as st
from common import parse_sales
st.title("업로드 없음")
st.write("필수 열: product, quantity, price")
upload = st.file_uploader("UTF-8 CSV", type=["csv"])
if upload is not None:
    try :
        st.dataframe(parse_sales(upload.getvalue()))
    except ValueError as exc:
        st.error(str(exc))


