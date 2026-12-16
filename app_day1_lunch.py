import random

import streamlit as st

st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분", ["피곤함", "보통", "최고"])

menus = ["김치볶음밥", "돈까스", "제육볶음", "불고기", "비빔밥"]
cheers = ["오늘도 잘하고 있어요!", "맛있는 점심 먹고 힘내요!", "좋은 일이 생길 거예요!"]
colors = ["빨강", "파랑", "노랑", "초록", "보라"]

if st.button("오늘의 추천 뽑기!"):
    with st.container(border=True):
        st.subheader("오늘의 추천 메뉴")
        st.write(random.choice(menus))
    with st.container(border=True):
        st.subheader("오늘의 응원 한마디")
        st.write(random.choice(cheers))
    with st.container(border=True):
        st.subheader("행운의 색깔")
        st.write(random.choice(colors))
    st.balloons()
