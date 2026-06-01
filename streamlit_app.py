import streamlit as st

# 1. 페이지 설정
st.set_page_config(
    page_title="나의 멋진 자기소개",
    page_icon="✨",
    layout="centered"
)

# 2. 사이드바 구성 (프로필 요약)
with st.sidebar:
    st.header("프로필")
    # 이미지 파일이 있다면 주석을 해제하고 경로를 입력하세요.
    # st.image("profile.jpg", width=200) 
    st.subheader("홍길동 (Gildong Hong)")
    st.write("💻 풀스택 개발자 / 데이터 분석가")
    st.write("📧 email@example.com")
    st.markdown("---")
    st.write("💡 **Motto:** 어제보다 성장하는 오늘")

# 3. 메인 화면 구성
st.title("✨ 안녕하세요! 저를 소개합니다")
st.subheader("끊임없이 도전하고 배우는 개발자, 홍길동입니다.")

st.markdown("---")

# 4. 소개 섹션 (Tabs 활용)
tab1, tab2, tab3 = st.tabs(["📝 소개", "🛠 기술 스택", "🚀 프로젝트"])

with tab1:
    st.header("About Me")
    st.write(
        """
        안녕하세요! 새로운 기술을 익히고 문제를 해결하는 과정에서 즐거움을 느끼는 개발자입니다. 
        단순히 코드를 작성하는 것을 넘어, 사용자의 불편함을 해소하는 가치 있는 서비스를 만드는 것을 목표로 합니다.
        """
    )
    
    # 인터랙티브한 응원 버튼 추가
    if st.button("🎈 응원 메시지 보내기"):
        st.balloons()
        st.success("응원해 주셔서 감사합니다! 오늘 하루도 좋은 하루 보내세요! 😊")

with tab2:
    st.header("Skills")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### **Languages**")
        st.markdown("- Python (FastAPI, Streamlit)")
        st.markdown("- JavaScript / TypeScript")
        st.markdown("- HTML / CSS")
        
    with col2:
        st.markdown("### **Tools & Databases**")
        st.markdown("- Git / GitHub")
        st.markdown("- PostgreSQL / MySQL")
        st.markdown("- Docker")

with tab3:
    st.header("Projects")
    
    # 프로젝트 1
    st.subheader("1. AI 기반 데이터 시각화 웹 서비스")
    st.write("- **설명:** 사용자가 업로드한 CSV 데이터를 분석하고 자동으로 그래프를 그려주는 서비스")
    st.write("- **역할:** Streamlit을 활용한 프론트엔드 및 데이터 분석 파이프라인 구축")
    
    # 프로젝트 2
    st.subheader("2. 개인 포트폴리오 웹사이트")
    st.write("- **설명:** 나만의 이력과 프로젝트를 한눈에 볼 수 있는 웹페이지")
    st.write("- **역할:** 디자인 및 배포 전반 담당")

st.markdown("---")

# 5. 하단 푸터
st.caption("© 2026. Gildong Hong All rights reserved.")