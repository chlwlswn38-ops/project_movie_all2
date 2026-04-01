import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# 대상 영화 목록
target_movies = ["왕과 사는 남자", "명량", "기생충", "사도", "올빼미", "남산의 부장들", "헤어질 결심"]

# 페이지 설정
st.set_page_config(
    page_title="K-Movie Strategic Insight Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# [디자인] 커스텀 CSS 적용 (Dark Navy & Gold)
st.markdown("""
    <style>
    :root {
        --primary-color: #C9A84C;
        --background-color: #0D1B2A;
        --secondary-bg: #1B263B;
        --text-color: #E0E1DD;
    }
    .stApp {
        background-color: var(--background-color);
        color: var(--text-color);
    }
    .stMetric {
        background-color: var(--secondary-bg);
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid var(--primary-color);
    }
    h1, h2, h3 {
        color: var(--primary-color) !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
        color: #777;
    }
    .stTabs [aria-selected="true"] {
        color: var(--primary-color) !important;
        border-bottom: 2px solid var(--primary-color) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 데이터 로드 함수
@st.cache_data
def load_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_path = os.path.join(os.path.dirname(current_dir), "data")
    master = pd.read_csv(os.path.join(base_path, "movie_master.csv"))
    audience = pd.read_csv(os.path.join(base_path, "kobis_audience.csv"))
    # 관객수 데이터 날짜 처리
    if 'targetDt' in audience.columns:
        audience['targetDt'] = pd.to_datetime(audience['targetDt'], format='%Y%m%d')
    elif 'target_date' in audience.columns:
        audience['target_date'] = pd.to_datetime(audience['target_date'], format='%Y%m%d')
    
    # 누적 관객수 추출을 위한 전처리 (각 영화별 최대 audiAcc)
    summary = audience.groupby('movieNm')['audiAcc'].max().reset_index()
    summary = pd.merge(summary, master, on='movieNm', how='left')
    
    return master, audience, summary

master, audience, summary = load_data()

# 사이드바 설정
st.sidebar.title("💎 K-Movie Insights")
st.sidebar.image("https://img.icons8.com/wired/128/c9a84c/movie-projector.png", width=100)
st.sidebar.markdown("---")
selected_movie = st.sidebar.selectbox("대상 영화 선택", ["전체"] + list(master['movieNm'].unique()))

# 메인 타이틀
st.title("🎬 K-Movie Strategic Insight Dashboard")
st.markdown("#### 영화 '왕과 사는 남자' 및 천만 흥행작 성과 분석 리포트")

# 탭 구성
tabs = st.tabs([
    "📊 Overview", 
    "📈 Trend", 
    "🎯 Performance", 
    "🔥 Buzz", 
    "💬 Voice", 
    "💰 Investment"
])

# --- Tab 1: Overview ---
with tabs[0]:
    st.subheader("시장 성과 요약")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("총 분석 영화 수", f"{len(master)}편")
    with col2:
        top_movie = summary.loc[summary['audiAcc'].idxmax()]
        st.metric("최고 관객수", top_movie['movieNm'], f"{top_movie['audiAcc']/10000:,.0f}만")
    with col3:
        avg_audi = summary['audiAcc'].mean()
        st.metric("평균 관객수", f"{avg_audi/10000:,.0f}만")
    with col4:
        st.metric("역주행 모델", "왕과 사는 남자")

    st.markdown("### 영화별 주요 지표 비교")
    st.dataframe(summary[['movieNm', 'openDt', 'audiAcc', 'budget', 'popularity']].rename(columns={
        'movieNm': '영화명', 'openDt': '개봉일', 'audiAcc': '누적관객', 'budget': '제작비(est)', 'popularity': '관심도'
    }), use_container_width=True)

# --- Tab 2: Box Office Trend ---
with tabs[1]:
    st.subheader("개봉 후 일별 관객 추이 (D+N)")
    
    # D+N 계산을 위한 전처리
    audience['days_since_release'] = audience.groupby('movieNm').cumcount() + 1
    
    fig_trend = px.line(
        audience, 
        x='days_since_release', 
        y='audiAcc', 
        color='movieNm',
        labels={'days_since_release': '개봉 후 경과일', 'audiAcc': '누적 관객수'},
        title="영화별 누적 관객 증가 곡선",
        template="plotly_dark",
        color_discrete_sequence=px.colors.qualitative.Antique
    )
    fig_trend.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_trend, use_container_width=True)
    
    st.info("💡 **왕과 사는 남자**는 개봉 2주차부터 급격한 기울기 상승을 보이는 전형적인 '역주행형' 곡선을 그립니다.")

# --- Tab 3: Performance Analysis ---
with tabs[2]:
    st.subheader("성공 지표 다각도 분석")
    
    col_p1, col_p2 = st.columns(2)
    
    with col_p1:
        # 가상의 데이터로 레이더 차트 구성 (예시)
        categories = ['관객수', '평점', '화제성', '수익성', '작품성']
        fig_radar = go.Figure()
        
        for movie in target_movies[:3]: # 상위 3개만 표시
            fig_radar.add_trace(go.Scatterpolar(
                r=[8, 9, 7, 8, 9], # 가상의 점수
                theta=categories,
                fill='toself',
                name=movie
            ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            showlegend=True,
            template="plotly_dark",
            title="주요 영화 밸런스 분석"
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        
    with col_p2:
        # 제작비 대비 ROI 버블 차트
        fig_bubble = px.scatter(
            summary, 
            x='budget', 
            y='audiAcc', 
            size='audiAcc', 
            color='movieNm',
            hover_name='movieNm',
            log_x=True,
            title="제작비 규모 대비 흥행 성과 (ROI)",
            template="plotly_dark"
        )
        st.plotly_chart(fig_bubble, use_container_width=True)

# --- Tab 4: Buzz & Sentiment ---
with tabs[3]:
    st.subheader("미디어 반응 및 감성 지표")
    
    # 상위 7개 영화 감성 데이터 (추후 실제 데이터 연결)
    sent_data = {
        '영화명': target_movies,
        '긍정': [75, 82, 88, 65, 78, 80, 85],
        '중립': [15, 10, 7, 20, 12, 10, 10],
        '부정': [10, 8, 5, 15, 10, 10, 5]
    }
    df_sent = pd.DataFrame(sent_data)
    
    fig_sent = px.bar(
        df_sent, 
        x='영화명', 
        y=['긍정', '중립', '부정'],
        title="관객/뉴스 감성 비율",
        barmode='stack',
        color_discrete_map={'긍정': '#2ECC71', '중립': '#F1C40F', '부정': '#E74C3C'},
        template="plotly_dark"
    )
    st.plotly_chart(fig_sent, use_container_width=True)

# --- Tab 5: Audience Voice ---
with tabs[4]:
    st.subheader("관객 키워드 및 리뷰 키워드 분석")
    st.markdown("#### 🗣️ 실시간 관객 소리")
    
    # 키워드 하이라이트 (예시)
    cols = st.columns(3)
    keywords = ["#몰입감", "#반전_소름", "#연기력_폭발", "#역대급_엔딩", "#가족과함께", "#눈물_주의"]
    for i, kw in enumerate(keywords):
        cols[i % 3].button(kw, key=f"kw_{i}")
    
    st.markdown("---")
    st.write("📢 **주요 관람평:** '왕과 사는 남자는 처음엔 조용했지만 뒤로 갈수록 강력한 메시지가 있네요.'")

# --- Tab 6: Investment Strategy ---
with tabs[5]:
    st.subheader("투자 시뮬레이션 및 골든타임 분석")
    
    st.markdown("### 🧮 BEP 시뮬레이터")
    budget_input = st.slider("제작비 설정 (단위: 억)", 50, 300, 150)
    ticket_price = 15000
    bep_audi = (budget_input * 100000000) / (ticket_price * 0.5) # 대략적인 계산
    
    st.write(f"예상 손익분기점(BEP) 관객수: **{bep_audi/10000:,.1f}만 명**")
    
    st.markdown("### 🚨 72시간 골든타임 지표 (EWS)")
    st.success("대기 수요(Pre-demand): **안정권 (Green)**")
    st.warning("초기 드롭률(Drop-rate): **주의 (Orange)**")

# 푸터
st.markdown("---")
st.markdown("<div style='text-align: center; color: #777;'>© 2026 Movie Strategic Insight. All Rights Reserved.</div>", unsafe_allow_html=True)
