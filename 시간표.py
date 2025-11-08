import streamlit as st
import pandas as pd
import numpy as np

data = {
    '요일': ['월', '화', '수', '목', '금'],
    '1교시': [np.nan, '대글2', '세계문학', '창작의세계', '컴탐'], # 'nan'은 빈칸 처리
    '2교시': [np.nan, '전공', '대글2', '신입생세미나', '인공지능입문'],
    '3교시': ['창작의 세계', '디지털조각','세계문학',np.nan, np.nan]
}

df = pd.DataFrame(data)

st.markdown("# 나의 수업시간표")
st.markdown("## 정적 시간표")
st.table(df)

json_data = {
    "컴탐": {
        "교수": "변해선",
        "강의실": "26동 104호"
    },
    "창작의세계": {
        "교수": "ㅁㅁㅁ",
        "강의실": "9동 119호"
    },
    "세계문학": {
        "교수": "ㅇㅇㅇ",
        "강의실": "83동 402호"
    }
}
st.write("### JSON 데이터")
st.json(json_data)
#________________________________
st.markdown("# 이번 학기 요약 (st.metric)")
col1, col2 = st.columns(2) 

# 2. 첫 번째 컬럼에 '수강 과목 수' 메트릭을 표시합니다.
with col1:
    # label: 수강 과목 수
    # value: 5
    st.metric(
        label="수강 과목 수", 
        value=8
        # delta 인수가 없으면 차이값은 표시되지 않습니다.
    )

# 3. 두 번째 컬럼에 '총 학점' 메트릭을 표시합니다.
with col2:
    # label: 총 학점
    # value: 15
    # delta: 이전 값과의 차이 (+3)
    st.metric(
        label="총 학점", 
        value=19, 
        delta="+1" # 이미지에서처럼 이전 대비 +3 증가를 표시합니다. (숫자가 양수면 초록색 위 화살표)
        # delta_color="inverse"나 "off"를 사용하여 색상을 제어할 수 있습니다.
    )
