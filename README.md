# 🎬 K-Movie Strategic Insight Dashboard

이 대시보드는 한국 영화 시장의 흥행 패턴과 전략적 인사이트를 제공하기 위해 개발되었습니다. 특히 영화 **'왕과 사는 남자'**의 역주행 흥행 사례를 중심으로 한 7편의 주요 영화 데이터를 분석합니다.

## 🚀 주요 기능
- **Overview**: 시장 성과 요약 및 영화별 KPI 비교
- **Trend**: 누적 관객 증가 곡선 (역주행 패턴 분석)
- **Performance**: 수익성(ROI) 및 밸런스 분석
- **Buzz & Sentiment**: 뉴스 및 소셜 미디어 감성 분석
- **Audience Voice**: 관객 키워드 및 리뷰 인사이트
- **Investment**: 손익분기점(BEP) 시뮬레이션 및 전조 증상(EWS) 관리

## 🛠 기술 스택
- **Runtime**: Python 3.11+
- **Framework**: Streamlit
- **Visualization**: Plotly
- **Data Styling**: Custom CSS (Dark Navy & Gold)

## 📦 설치 및 실행 방법
1. 저장소 클론:
   ```bash
   git clone https://github.com/chlwlswn38-ops/project_movie_all2.git
   cd project_movie_all2
   ```
2. 의존성 설치:
   ```bash
   pip install -r requirements.txt
   ```
3. 대시보드 실행:
   ```bash
   streamlit run src/app.py
   ```

## 📊 데이터 소스
- KOBIS (영화관입장권통합전산망)
- Naver DataLab 및 뉴스 감성 분석 데이터
- Watcha 관객 리뷰 통합 데이터
