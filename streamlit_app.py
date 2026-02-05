import streamlit as st

st.set_page_config(
    page_title="FLYREADY - 매일 아침 항공 뉴스 브리핑",
    page_icon="✈️",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&display=swap');

html, body, [class*="st-"] {
    font-family: 'Noto Sans KR', sans-serif;
}

.hero {
    text-align: center;
    padding: 60px 20px 40px;
}

.hero-title {
    font-size: 3.2rem;
    font-weight: 900;
    background: linear-gradient(135deg, #0EA5E9, #3B82F6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 8px;
}

.hero-subtitle {
    font-size: 1.15rem;
    color: #64748B;
    margin-bottom: 32px;
    line-height: 1.7;
}

.kakao-btn {
    display: inline-block;
    background-color: #FEE500;
    color: #3C1E1E;
    padding: 14px 36px;
    border-radius: 12px;
    font-size: 1.05rem;
    font-weight: 700;
    text-decoration: none;
    transition: all 0.2s;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.kakao-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 16px rgba(0,0,0,0.15);
    color: #3C1E1E;
}

.section-title {
    font-size: 1.6rem;
    font-weight: 700;
    text-align: center;
    color: #1E293B;
    margin-bottom: 8px;
}

.section-desc {
    text-align: center;
    color: #64748B;
    margin-bottom: 32px;
    font-size: 0.95rem;
}

.feature-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 40px;
}

@media (max-width: 640px) {
    .feature-grid {
        grid-template-columns: 1fr;
    }
    .hero-title {
        font-size: 2.4rem;
    }
}

.feature-card {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 24px;
    text-align: center;
}

.feature-icon {
    font-size: 2rem;
    margin-bottom: 8px;
}

.feature-name {
    font-size: 1.05rem;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 6px;
}

.feature-desc {
    font-size: 0.88rem;
    color: #64748B;
    line-height: 1.5;
}

.chat-bubble-wrap {
    max-width: 420px;
    margin: 0 auto 40px;
    background: #B2C7D9;
    border-radius: 20px;
    padding: 24px 16px;
}

.chat-profile {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
}

.chat-profile-icon {
    width: 36px;
    height: 36px;
    background: #fff;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    font-weight: 700;
    color: #0EA5E9;
}

.chat-profile-name {
    font-size: 0.85rem;
    color: #1E293B;
    font-weight: 500;
}

.chat-bubble {
    background: #FFFFFF;
    border-radius: 0 16px 16px 16px;
    padding: 16px;
    font-size: 0.82rem;
    line-height: 1.75;
    color: #1E293B;
    white-space: pre-line;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}

.step-container {
    display: flex;
    flex-direction: column;
    gap: 20px;
    max-width: 500px;
    margin: 0 auto 40px;
}

.step-item {
    display: flex;
    align-items: flex-start;
    gap: 16px;
}

.step-number {
    flex-shrink: 0;
    width: 44px;
    height: 44px;
    background: linear-gradient(135deg, #0EA5E9, #3B82F6);
    color: white;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 1.1rem;
}

.step-text {
    padding-top: 8px;
}

.step-text strong {
    display: block;
    color: #1E293B;
    font-size: 1rem;
    margin-bottom: 2px;
}

.step-text span {
    color: #64748B;
    font-size: 0.88rem;
}

.divider {
    border: none;
    border-top: 1px solid #E2E8F0;
    margin: 48px 0;
}

.footer {
    text-align: center;
    padding: 32px 20px;
    background: #F8FAFC;
    border-radius: 16px;
    margin-top: 20px;
}

.footer-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 12px;
}

.footer-info {
    font-size: 0.82rem;
    color: #94A3B8;
    line-height: 1.8;
}

.cta-section {
    text-align: center;
    padding: 40px 20px;
    background: linear-gradient(135deg, #F0F9FF, #E0F2FE);
    border-radius: 20px;
    margin-bottom: 40px;
}

.cta-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 8px;
}

.cta-desc {
    color: #64748B;
    margin-bottom: 24px;
    font-size: 0.95rem;
}
</style>
""", unsafe_allow_html=True)

# ── 히어로 섹션 ──
st.markdown("""
<div class="hero">
    <div class="hero-title">FLYREADY</div>
    <div class="hero-subtitle">
        매일 아침 9시, 항공 뉴스가 카톡으로 도착합니다.<br>
        AI가 엄선한 핵심 뉴스 5개를 한눈에 확인하세요.
    </div>
    <a href="https://pf.kakao.com/_ZxhXRX" target="_blank" class="kakao-btn">
        카카오톡 채널 추가하기
    </a>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── 서비스 소개 ──
st.markdown('<div class="section-title">이런 서비스예요</div>', unsafe_allow_html=True)
st.markdown('<div class="section-desc">바쁜 아침, 항공 뉴스만 빠르게 확인하세요</div>', unsafe_allow_html=True)

st.markdown("""
<div class="feature-grid">
    <div class="feature-card">
        <div class="feature-icon">⏰</div>
        <div class="feature-name">매일 오전 9시 자동 발송</div>
        <div class="feature-desc">별도 조작 없이 매일 아침<br>카카오톡으로 뉴스가 도착해요</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">✈️</div>
        <div class="feature-name">항공 뉴스 5개 엄선</div>
        <div class="feature-desc">국내외 항공사 뉴스 중<br>가장 중요한 5개만 골라드려요</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <div class="feature-name">AI 분석 트렌드</div>
        <div class="feature-desc">AI가 뉴스를 분석해<br>업계 흐름을 쉽게 정리해요</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">💬</div>
        <div class="feature-name">쉬운 설명</div>
        <div class="feature-desc">어려운 항공 용어도<br>누구나 이해할 수 있게 풀어써요</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── 메시지 예시 ──
st.markdown('<div class="section-title">이렇게 도착해요</div>', unsafe_allow_html=True)
st.markdown('<div class="section-desc">실제 발송되는 메시지 미리보기</div>', unsafe_allow_html=True)

st.markdown("""
<div class="chat-bubble-wrap">
    <div class="chat-profile">
        <div class="chat-profile-icon">FR</div>
        <div class="chat-profile-name">FLYREADY</div>
    </div>
    <div class="chat-bubble">☀️ 오늘의 브리핑

02월 05일 항공 뉴스 총정리

━━━━━━━━━━━━━━━━

✈️ 오늘의 FLYREADY

1️⃣ 에어서울, '지각왕 항공사' 불명예

에어서울이 국내 항공사 중 가장 높은 지연율을 기록했어요.
진에어로의 흡수합병을 앞두고 있는 상황이에요.
→ 승무원 준비생들은 시간 관리와 고객 응대 능력을 더욱 중요하게 준비해야 해요.

2️⃣ 아시아나항공, 2025년 영업손실 전환

아시아나항공이 2025년 영업손실 3,425억원을 기록했어요.
→ 국내 항공업계는 수익성 회복을 위한 전략적 노선 운영이 필요해요.

━━━━━━━━━━━━━━━━

💡 오늘의 키워드
#에어서울지연 #아시아나적자 #AI화물특수

━━━━━━━━━━━━━━━━

오늘도 파이팅! 🙌✈️</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── 이용 방법 ──
st.markdown('<div class="section-title">이용 방법</div>', unsafe_allow_html=True)
st.markdown('<div class="section-desc">3단계로 간단하게 시작하세요</div>', unsafe_allow_html=True)

st.markdown("""
<div class="step-container">
    <div class="step-item">
        <div class="step-number">1</div>
        <div class="step-text">
            <strong>카카오톡 채널 추가</strong>
            <span>아래 버튼을 눌러 FLYREADY 채널을 추가하세요</span>
        </div>
    </div>
    <div class="step-item">
        <div class="step-number">2</div>
        <div class="step-text">
            <strong>매일 아침 9시 자동 수신</strong>
            <span>추가만 하면 매일 뉴스가 자동으로 도착해요</span>
        </div>
    </div>
    <div class="step-item">
        <div class="step-number">3</div>
        <div class="step-text">
            <strong>항공 뉴스 확인</strong>
            <span>5개 핵심 뉴스와 오늘의 키워드를 확인하세요</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── CTA ──
st.markdown("""
<div class="cta-section">
    <div class="cta-title">지금 바로 시작하세요</div>
    <div class="cta-desc">채널 추가 한 번이면 매일 아침 뉴스가 찾아갑니다</div>
    <a href="https://pf.kakao.com/_ZxhXRX" target="_blank" class="kakao-btn">
        카카오톡 채널 추가하기
    </a>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── 푸터 (사업자 정보) ──
st.markdown("""
<div class="footer">
    <div class="footer-title">사업자 정보</div>
    <div class="footer-info">
        상호: 셀릭스 | 대표: 김률환<br>
        사업자등록번호: 680-52-00955<br>
        업태: 도매 및 소매업 | 종목: 전자상거래 소매업<br>
        소재지: 경기도 양주시 고암길 305-40, 403동 1002호<br>
        개업일: 2024년 12월 19일<br>
        문의: flyready.team@gmail.com
    </div>
</div>
""", unsafe_allow_html=True)
