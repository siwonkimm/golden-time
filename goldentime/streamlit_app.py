import streamlit as st
import time
# ==========================================================================
# 1. Page Configuration & Aesthetic CSS Injection
# ==========================================================================
st.set_page_config(
    page_title="골든타임 케어 | 실시간 응급 증상 분류 및 트리아지",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="collapsed"
)
# Custom premium CSS styling (slate/dark medical theme)
CUSTOM_CSS = """
<style>
    /* Global Background and Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=Outfit:wght@300;400;500;600;700;800&display=swap');
    
    .stApp {
        background-color: #090e1a;
        background-image: 
            radial-gradient(at 0% 0%, rgba(37, 99, 235, 0.12) 0px, transparent 50%),
            radial-gradient(at 100% 100%, rgba(0, 242, 254, 0.08) 0px, transparent 50%);
        color: #f8fafc;
        font-family: 'Outfit', 'Noto Sans KR', sans-serif !important;
    }
    
    /* Hide Streamlit components */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Header Ticker */
    .ticker-container {
        background: #0d1222;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        padding: 8px 20px;
        display: flex;
        align-items: center;
        overflow: hidden;
        border-radius: 8px;
        margin-bottom: 25px;
    }
    
    .ticker-title {
        background: #ef4444;
        color: white;
        font-weight: 700;
        font-size: 11px;
        padding: 4px 8px;
        border-radius: 4px;
        margin-right: 15px;
        white-space: nowrap;
        animation: flash 1.5s infinite;
    }
    
    .ticker-content {
        font-size: 13px;
        color: #94a3b8;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    
    /* Card Container */
    .glass-card {
        background: rgba(26, 34, 56, 0.5);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 25px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 20px;
    }
    
    .glass-card:hover {
        border-color: rgba(37, 99, 235, 0.25);
    }
    
    .card-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 15px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        padding-bottom: 10px;
    }
    
    .step-num {
        background: rgba(37, 99, 235, 0.15);
        border: 1px solid #2563eb;
        color: #00f2fe;
        font-weight: 700;
        width: 28px;
        height: 28px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 14px;
    }
    
    .card-header h2 {
        font-size: 1.25rem;
        margin: 0;
        font-weight: 700;
        color: #f8fafc;
    }
    
    /* Triage Report Cards */
    .urgency-card {
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 5px solid #2563eb;
    }
    
    .urgency-card.level-red {
        background: rgba(239, 68, 68, 0.08);
        border-color: #ef4444;
        border-left-width: 6px;
    }
    
    .urgency-card.level-yellow {
        background: rgba(245, 158, 11, 0.08);
        border-color: #f59e0b;
        border-left-width: 6px;
    }
    
    .urgency-card.level-green {
        background: rgba(16, 185, 129, 0.08);
        border-color: #10b981;
        border-left-width: 6px;
    }
    
    .urgency-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 10px;
        align-items: center;
    }
    
    .urgency-badge {
        font-weight: 800;
        font-size: 15px;
    }
    
    .level-red .urgency-badge { color: #fca5a5; }
    .level-yellow .urgency-badge { color: #fde047; }
    .level-green .urgency-badge { color: #86efac; }
    
    .urgency-score {
        font-size: 11px;
        color: #94a3b8;
        background: rgba(255,255,255,0.05);
        padding: 2px 8px;
        border-radius: 10px;
    }
    
    .urgency-card h3 {
        font-size: 1.2rem;
        font-weight: 700;
        margin-top: 5px;
        margin-bottom: 8px;
    }
    
    .urgency-card p {
        font-size: 13.5px;
        color: #cbd5e1;
        line-height: 1.5;
    }
    
    /* Result Section Details */
    .result-section {
        margin-bottom: 15px;
    }
    
    .result-section h4 {
        font-size: 13px;
        color: #64748b;
        text-transform: uppercase;
        margin-bottom: 6px;
        font-weight: 600;
    }
    
    .dept-recommendation {
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 8px;
        padding: 12px;
    }
    
    .dept-tag {
        color: #00f2fe;
        font-weight: 700;
        font-size: 14.5px;
        margin-bottom: 4px;
    }
    
    .dept-explanation {
        font-size: 13px;
        color: #94a3b8;
    }
    
    /* Instructions */
    .first-aid-list {
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 8px;
        padding: 12px 12px 12px 25px;
        margin: 0;
    }
    
    .first-aid-list li {
        font-size: 13px;
        color: #cbd5e1;
        margin-bottom: 6px;
    }
    
    /* Simulated Hospitals */
    .hospital-card-html {
        background: rgba(26, 34, 56, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 10px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        transition: transform 0.2s;
    }
    
    .hospital-card-html:hover {
        transform: translateX(4px);
        border-color: rgba(37, 99, 235, 0.25);
    }
    
    .hosp-name {
        font-size: 15px;
        font-weight: 700;
        margin-bottom: 3px;
    }
    
    .hosp-dist {
        font-size: 11.5px;
        color: #64748b;
    }
    
    .hosp-status-tag {
        padding: 2px 8px;
        border-radius: 10px;
        font-size: 10.5px;
        font-weight: 700;
        display: inline-block;
    }
    
    .hosp-status-tag.available { background: rgba(16, 185, 129, 0.15); color: #86efac; border: 1px solid rgba(16, 185, 129, 0.3); }
    .hosp-status-tag.busy { background: rgba(245, 158, 11, 0.15); color: #fde047; border: 1px solid rgba(245, 158, 11, 0.3); }
    .hosp-status-tag.refused { background: rgba(239, 68, 68, 0.15); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.3); }
    
    .hosp-bed-info {
        text-align: right;
    }
    
    .hosp-beds {
        font-size: 15px;
        font-weight: 800;
    }
    
    .hosp-beds span {
        font-size: 11px;
        font-weight: 500;
        color: #64748b;
    }
    
    /* Heartbeat animation for CPR */
    .cpr-visual-animation {
        position: relative;
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: rgba(239, 68, 68, 0.1);
        border: 2px solid #ef4444;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 15px auto;
    }
    
    .cpr-heartbeat {
        width: 25px;
        height: 25px;
        background: #ef4444;
        clip-path: path("M12,21.35L10.55,20.03C5.4,15.36 2,12.27 2,8.5C2,5.41 4.42,3 7.5,3C9.24,3 10.91,3.81 12,5.08C13.09,3.81 14.76,3 16.5,3C19.58,3 22,5.41 22,8.5C22,12.27 18.6,15.36 13.45,20.03L12,21.35Z");
        animation: pulseHeart 0.54s infinite alternate;
    }
    
    .cpr-pulse-ring {
        position: absolute;
        width: 100%;
        height: 100%;
        border-radius: 50%;
        border: 2px solid #ef4444;
        animation: ripple 1.08s infinite linear;
    }
    
    /* Standard buttons styling to prevent white-on-white text */
    div.stButton > button {
        background-color: rgba(26, 34, 56, 0.85) !important;
        color: #cbd5e1 !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }
    div.stButton > button:hover {
        background-color: rgba(37, 99, 235, 0.15) !important;
        color: #00f2fe !important;
        border-color: #2563eb !important;
        box-shadow: 0 0 10px rgba(0, 242, 254, 0.2) !important;
    }
    div.stButton > button:active {
        background-color: rgba(37, 99, 235, 0.3) !important;
    }
    
    /* Keep primary button prominent */
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #ef4444, #b91c1c) !important;
        color: white !important;
        border: none !important;
        font-weight: 800 !important;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3) !important;
    }
    div.stButton > button[kind="primary"]:hover {
        filter: brightness(1.15) !important;
        color: white !important;
        box-shadow: 0 4px 20px rgba(239, 68, 68, 0.5) !important;
    }
    /* Emergency call buttons styling */
    .emergency-button-red {
        background: linear-gradient(135deg, #ef4444, #b91c1c) !important;
        color: white !important;
        border: none !important;
        font-weight: 800 !important;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.4) !important;
        animation: heartbeat 2s infinite !important;
    }
    
    /* Keyframes */
    @keyframes flash {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }
    
    @keyframes pulseHeart {
        from { transform: scale(1); }
        to { transform: scale(1.15); }
    }
    
    @keyframes ripple {
        from { transform: scale(1); opacity: 0.8; }
        to { transform: scale(1.5); opacity: 0; }
    }
    
    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        14% { transform: scale(1.05); }
        28% { transform: scale(1); }
        42% { transform: scale(1.05); }
        70% { transform: scale(1); }
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
# ==========================================================================
# 2. Symptom Database (KTAS triage data in Python)
# ==========================================================================
SYMPTOM_DATABASE = {
    # HEAD (머리)
    '극심한 두통': {
        'urgency': 'red',
        'score': 92,
        'title': '급성 뇌혈관 질환 의증 (뇌출혈/뇌경색)',
        'desc': '평생 처음 겪는 듯한 극심한 두통, 망치로 머리를 맞은 듯한 충격은 지주막하 출혈 등 매우 위급한 뇌혈관 질환의 신호일 수 있습니다.',
        'dept': '신경외과 / 신경과',
        'deptDesc': '응급 두부 CT/MRI 및 즉각적인 수술적 치료가 가능한 권역응급의료센터로 가야 합니다.',
        'instructions': [
            '즉시 119에 신고하고 움직임을 최소화하세요.',
            '절대 약(타이레놀 등)이나 음식을 섭취하지 마세요. (흡인성 폐렴 및 마취 방해 예방)',
            '의식이 희미해지면 옆으로 눕혀 기도를 확보하세요.'
        ]
    },
    '안면 마비': {
        'urgency': 'red',
        'score': 95,
        'title': '급성 뇌졸중 (Stroke) 의증',
        'desc': '한쪽 얼굴에 마비가 오거나, 웃을 때 입꼬리가 비대칭으로 올라가며, 발음이 어눌해지는 증상은 뇌경색의 전형적인 골든타임 신호입니다.',
        'dept': '신경과 / 신경외과',
        'deptDesc': '증상 발생 후 3시간(최대 4.5시간) 이내에 혈전용해술(tPA) 처치가 필요하므로 즉시 이동해야 합니다.',
        'instructions': [
            '증상이 처음 시작된 시간(Onset Time)을 정확히 기록해 두세요.',
            '환자를 억지로 일으켜 세우거나 걷게 하지 마세요.',
            '구급차를 이용하여 뇌졸중 치료가 가능한 거점 종합병원으로 이동하세요.'
        ]
    },
    '의식 저하': {
        'urgency': 'red',
        'score': 98,
        'title': '뇌손상 또는 혼수 초기단계 (의식 장애)',
        'desc': '말을 걸어도 반응이 없거나 횡설수설하며 깨우기 힘든 의식 저하는 뇌, 심장, 심각한 감염, 또는 저혈당 등으로 인한 위급 상태입니다.',
        'dept': '응급의학과 / 신경외과',
        'deptDesc': '중환자 집중 치료 및 응급 소생술이 즉각적으로 가능한 대형 대학병원 응급실 이송이 필요합니다.',
        'instructions': [
            '숨을 쉬는지 확인하고, 의식이 없다면 119 신고 후 CPR을 준비하세요.',
            '기도가 막히지 않도록 구토를 하면 고개를 옆으로 돌려주세요.',
            '목뼈 부상이 의심되지 않는 한 편평한 곳에 눕히고 다리를 높여주세요.'
        ]
    },
    '어지러움': {
        'urgency': 'yellow',
        'score': 65,
        'title': '전정신경염 또는 신경계 이상 의증',
        'desc': '사물이 빙빙 도는 느낌이 들며 구토를 동반하거나, 걸을 때 중심을 잡기 힘든 증상입니다. 뇌간 뇌졸중과의 구분이 필요합니다.',
        'dept': '이비인후과 / 신경과',
        'deptDesc': '귀의 문제일 수 있으나 말더듬, 편마비 등이 동반된다면 즉시 응급실로 가야 합니다.',
        'instructions': [
            '낙상 예방을 위해 즉시 자리에 앉거나 누우세요.',
            '갑자기 머리를 움직이지 말고 시선을 한곳에 고정하세요.',
            '증상이 지속되거나 걸을 수 없다면 당일 병원 응급실 또는 신경과를 방문하세요.'
        ]
    },
    '두통/감기 기운': {
        'urgency': 'green',
        'score': 25,
        'title': '단순 두통 또는 급성 상기도 감염',
        'desc': '열이 미열이거나 기침, 콧물과 함께 동반되는 욱신거리는 두통으로, 응급실보다는 일반 외래 진료로 충분히 완화 가능합니다.',
        'dept': '가정의학과 / 내과 / 이비인후과',
        'deptDesc': '인근 의원급 의료기관(내과, 이비인후과)을 이용하시면 대기 시간과 진료비를 대폭 아낄 수 있습니다.',
        'instructions': [
            '충분한 수분 섭취와 휴식을 취하세요.',
            '타이레놀 등 해열진통제를 복용하며 경과를 관찰하세요.',
            '고열이 지속되거나 목이 뻣뻣해진다면 병원 외래 진료를 받으세요.'
        ]
    },
    # CHEST (가슴)
    '가슴 통증': {
        'urgency': 'red',
        'score': 97,
        'title': '급성 심근경색증 (Myocardial Infarction)',
        'desc': '가슴 정중앙이 쥐어짜이거나 코끼리가 짓누르는 듯한 묵직한 통증, 턱이나 왼쪽 어깨로 뻗치는 방사통은 심장 혈관이 막혔을 때 발생합니다.',
        'dept': '순환기내과 / 흉부외과',
        'deptDesc': '24시간 응급 관상동맥 중재술(PCI)이 즉시 가능한 대학병원 응급의료센터로 직행해야 합니다.',
        'instructions': [
            '절대 스스로 운전해서 병원에 가지 마시고 119 구급차를 부르세요.',
            '환자를 편안히 앉히고 상체를 30도 정도 올려 호흡을 편하게 해주세요.',
            '상태가 급격히 나빠져 심정지가 발생하면 즉시 심폐소생술(CPR)을 실시하세요.'
        ]
    },
    '호흡 곤란': {
        'urgency': 'red',
        'score': 94,
        'title': '급성 호흡부전 또는 아나필락시스 쇼크',
        'desc': '말 한마디도 이어가기 힘들 정도로 숨이 차거나, 쌕쌕거리는 숨소리, 입술이 파래지는 청색증은 급격한 산소 부족 상태를 나타냅니다.',
        'dept': '호흡기내과 / 알레르기내과',
        'deptDesc': '기도 확보 및 응급 산소 공급, 에피네프린 투여 등이 필요한 초응급 상황입니다.',
        'instructions': [
            '타이트한 옷의 단추나 벨트를 풀어 압박을 없애주세요.',
            '앉은 자세를 취하게 하여 폐의 팽창 공간을 확보해 줍니다.',
            '의식이 흐려지면 기도를 확보하고 인공호흡을 준비하세요.'
        ]
    },
    '가슴 답답함': {
        'urgency': 'yellow',
        'score': 60,
        'title': '협심증 또는 심하지 않은 부정맥 의증',
        'desc': '계단을 오르거나 운동할 때 가슴이 뻐근하다가 쉬면 호전되는 가슴 답답함 증상입니다. 심근경색으로 발전할 위험이 있습니다.',
        'dept': '순환기내과',
        'deptDesc': '응급실 방문 혹은 지체 없이 당일 순환기내과 외래 진료를 예약하여 심전도 및 부하 검사를 진행하십시오.',
        'instructions': [
            '모든 활동을 즉시 중단하고 편안한 자세로 안정하십시오.',
            '답답함이 15분 이상 지속되거나 짓누르는 통증으로 변하면 즉시 119를 부르십시오.',
            '찬 공기에 갑자기 노출되지 않도록 하십시오.'
        ]
    },
    # ABDOMEN (복부)
    '급성 복통': {
        'urgency': 'yellow',
        'score': 70,
        'title': '급성 충수염(맹장염) 또는 복막염 의증',
        'desc': '오른쪽 아래 복부의 극심한 통증, 누르면 아프다가 뗄 때 자지러지게 아픈 반발 압통, 고열을 동반한 복부 팽만은 응급 수술이 필요할 수 있습니다.',
        'dept': '외과 / 소화기내과',
        'deptDesc': '수술실 및 외과 전문의가 상주하는 종합병원 응급실 또는 전문 외과 병원 방문이 필요합니다.',
        'instructions': [
            '아무것도 먹거나 마시지 마세요. (물 포함 금식 - 응급 수술 대비)',
            '아픈 부위에 온찜질을 하지 마세요. 염증을 악화시켜 충수가 터질 수 있습니다.',
            '통증이 배 전체로 퍼지고 딱딱해지면 즉시 응급실로 가야 합니다.'
        ]
    },
    '구토/설사': {
        'urgency': 'green',
        'score': 35,
        'title': '급성 장염 또는 음식물 독성 반응',
        'desc': '잦은 설사와 구토를 동반하며 가벼운 복통이 있으나 탈수가 심하지 않고 의식이 또렷한 상태입니다. 수액 치료와 약물 처방으로 조절됩니다.',
        'dept': '소화기내과 / 소아청소년과',
        'deptDesc': '가까운 동네 내과나 소아과 외래 진료 및 수액 클리닉을 방문하시면 충분히 치료 가능합니다.',
        'instructions': [
            '탈수 예방을 위해 이온음료나 미지근한 물을 조금씩 자주 드세요.',
            '지사제를 임의로 남용하면 장내 독소 배출이 안 될 수 있으니 의사 처방을 받으세요.',
            '소변 배출이 전혀 없고 입술이 마르는 등 심한 탈수 시에는 수액 치료를 받으십시오.'
        ]
    },
    # LIMBS / PELVIS (팔/다리/골반)
    '팔/다리 마비': {
        'urgency': 'red',
        'score': 93,
        'title': '편측성 운동성 마비 (뇌신경계 손상)',
        'desc': '한쪽 팔과 다리에 갑자기 힘이 빠져 숟가락을 떨어뜨리거나 다리를 절며 중심을 잡지 못하는 증상으로, 급성 뇌혈관 질환의 강력한 지표입니다.',
        'dept': '신경과 / 재활의학과',
        'deptDesc': '뇌손상 진행을 최소화하기 위한 막힌 혈관 개통술 등이 응급으로 필요합니다.',
        'instructions': [
            '마비가 나타난 시각을 확인하세요.',
            '절대 마비된 부위를 억지로 주무르거나 침을 따지 마십시오.',
            '119에 즉시 연락해 뇌졸중 집중치료실(Stroke Unit)이 있는 병원으로 가십시오.'
        ]
    },
    '골절 의심': {
        'urgency': 'yellow',
        'score': 55,
        'title': '근골격계 골절 또는 중증 인대 손상',
        'desc': '외상 후 뼈 부위가 변형되었거나 극심한 통증으로 해당 부위를 전혀 움직일 수 없고 붓기가 심한 상태입니다. 2차 신경/혈관 손상을 막아야 합니다.',
        'dept': '정형외과',
        'deptDesc': 'X-ray 및 CT 촬영이 가능하고 부목 고정 및 응급 정복술이 가능한 정형외과 종합병원을 가십시오.',
        'instructions': [
            '다친 부위를 임의로 맞추려 하거나 굽히지 마십시오.',
            '나무판자나 단단한 종이 박스를 부목 삼아 다친 부위 위아래 관절까지 고정해 움직임을 막으세요.',
            '피부가 뚫려 뼈가 노출된 개방성 골절은 수건으로 가볍게 덮고 즉시 응급실로 가십시오.'
        ]
    },
    '발목 염좌': {
        'urgency': 'green',
        'score': 30,
        'title': '단순 인대 염좌 및 연부조직 손상',
        'desc': '발목을 접질려 통증과 부종이 있으나 딛고 일어설 수 있는 정도의 가벼운 인대 손상입니다. 응급 수술보다는 보존적 치료 대상입니다.',
        'dept': '정형외과 / 한의원 / 통증의학과',
        'deptDesc': '가까운 정형외과나 한의원에 방문하여 물리치료 및 깁스/테이핑 처방을 받으십시오.',
        'instructions': [
            'PRICE 규칙 적용: 보호(Protect), 휴식(Rest), 냉찜질(Ice), 압박(Compress), 올림(Elevate).',
            '24~48시간 동안은 온찜질 대신 냉찜질을 해 붓기를 빼주십시오.',
            '체중 부하를 최대한 피하고 압박 밴드로 지지하십시오.'
        ]
    },
    # BACK (척추/등)
    '등 통증 (찢어지는 듯한)': {
        'urgency': 'red',
        'score': 96,
        'title': '급성 대동맥 박리 (Aortic Dissection)',
        'desc': '등 뒤나 가슴 쪽에 칼로 찢어발기는 듯한, 또는 척추를 타고 내려가는 극심한 통증입니다. 혈관 파열 시 사망률이 극히 높은 초응급 질환입니다.',
        'dept': '흉부외과 / 순환기내과',
        'deptDesc': '응급 인조혈관 치환술 등이 즉각 실시되어야 하므로 심장수술이 가능한 3차 병원 응급센터로 가야 합니다.',
        'instructions': [
            '환자의 움직임을 절대 금지하고 그 자리에 눕히십시오.',
            '혈압이 급상승하지 않도록 흥분을 가라앉히고 심호흡을 시키십시오.',
            '지체 없이 119를 부르고 상황을 설명하십시오.'
        ]
    },
    '요통/허리 디스크': {
        'urgency': 'green',
        'score': 32,
        'title': '급성 요추 염좌 또는 디스크 통증',
        'desc': '물건을 들다 삐끗한 허리 통증이나 다리 저림 증상입니다. 배뇨 장애나 다리 마비가 동반되지 않는 한 응급실 치료의 필요성은 낮습니다.',
        'dept': '정형외과 / 신경외과 / 마취통증의학과',
        'deptDesc': '외래 진료를 통해 정밀 진단을 받고 소염진통제 주사 및 도수치료 등을 진행하는 것이 효과적입니다.',
        'instructions': [
            '단단한 바닥에 무릎 밑에 베개를 받치고 누워 척추 압박을 줄이세요.',
            '통증 초기 2-3일은 염증 완화를 위해 냉찜질을 하세요.',
            '허리를 굽히거나 비트는 동작을 삼가세요.'
        ]
    },
    # GENERAL (전신/기타)
    '고열 (39도 이상)': {
        'urgency': 'yellow',
        'score': 68,
        'title': '급성 고열 및 전신 패혈증 의증',
        'desc': '체온이 39도 이상으로 올라가며 심한 오한, 호흡 곤란, 또는 소아의 경우 열성 경련을 동반하는 경우 뇌손상이나 패혈증으로 진행할 수 있어 조기 처치가 요구됩니다.',
        'dept': '감염내과 / 소아청소년과 / 내과',
        'deptDesc': '해열제 투약 및 원인 규명을 위한 혈액 배양 검사 등이 가능한 응급실 방문이 필요합니다.',
        'instructions': [
            '해열제를 복용시키고 옷을 가볍게 입혀 열 발산을 도우십시오.',
            '미지근한 물을 수건에 적셔 목, 겨드랑이 등을 부드럽게 닦아주세요. (찬물 절대 금지)',
            '소아가 의식을 잃고 눈이 돌아가는 경련을 하면 눕히고 고개를 옆으로 돌려 기도를 확보한 뒤 시간을 측정하십시오.'
        ]
    },
    '심한 출혈': {
        'urgency': 'red',
        'score': 90,
        'title': '활동성 다량 출혈 및 혈량성 쇼크 위험',
        'desc': '상처 부위에서 동맥혈이 뿜어져 나오거나 압박해도 피가 멈추지 않는 상태로, 급격한 저혈압 쇼크 및 장기 부전을 초래할 수 있습니다.',
        'dept': '외과 / 응급의학과',
        'deptDesc': '신속한 응급 지혈술, 봉합 수술 및 수혈이 가능한 응급실로 가야 합니다.',
        'instructions': [
            '깨끗한 수건이나 거즈로 상처 부위를 강하게 직접 압박하십시오.',
            '다친 부위를 심장보다 높은 위치로 올려 출혈 속도를 늦추십시오.',
            '지혈대를 쓸 경우 지혈대를 묶은 시각을 적어두고 119 구급대원에게 알려주세요.'
        ]
    }
}
GENERIC_RESPONSES = {
    'red': {
        'urgency': 'red',
        'score': 85,
        'title': '중증 응급 증상 (KTAS 1-2단계 의증)',
        'desc': '입력하신 증상은 생명이나 신체 기능에 즉각적인 위험을 초래할 수 있는 고위험 징후들을 포함하고 있습니다. 지체 없이 전문 의료 처치를 받아야 합니다.',
        'dept': '응급의학과 / 종합 응급의료센터',
        'deptDesc': '전반적인 응급 진단과 처치가 즉각적으로 실행될 수 있는 대학병원 및 권역응급센터를 방문하십시오.',
        'instructions': [
            '즉시 119에 전화하여 현재 상태를 정확히 전달하십시오.',
            '구급대원 도착 전까지 몸을 따뜻하게 유지하고 안정을 취하십시오.',
            '물이나 음식, 약물을 섭취하지 마십시오.'
        ]
    },
    'yellow': {
        'urgency': 'yellow',
        'score': 60,
        'title': '긴급 방문 요망 증상 (KTAS 3단계 의증)',
        'desc': '현재 즉각적인 생명의 위협은 확인되지 않으나, 방치할 경우 상태가 악화되거나 중증 응급으로 진행될 가능성이 농후한 증상입니다.',
        'dept': '관련 전문의 진료과 또는 종합병원 응급실',
        'deptDesc': '당일 내에 진료가 가능한 종합병원 외래 또는 가까운 응급실을 방문하여 진단을 받으십시오.',
        'instructions': [
            '가까운 종합병원 응급실 전화 후 수용 여부를 먼저 체크하세요.',
            '더 심한 통증이나 고열이 발생하면 즉시 119에 도움을 청하십시오.',
            '충분한 안정을 취하고 무리한 거동을 피하십시오.'
        ]
    },
    'green': {
        'urgency': 'green',
        'score': 30,
        'title': '경증/외래 진료 권장 (KTAS 4-5단계 의증)',
        'desc': '생체 징후가 안정적이며, 급성 악화 가능성이 매우 낮은 경증 증상입니다. 응급실 이용 시 오랜 대기와 고액의 응급의료관리료가 부과될 수 있습니다.',
        'dept': '동네 의원 (내과, 소아과, 정형외과, 이비인후과 등)',
        'deptDesc': '가까운 로컬 의원급 의료기관에 방문하여 정규 진료 시간 내에 차분히 진료받으시는 것을 적극 권장합니다.',
        'instructions': [
            '가까운 연계 병/의원을 검색하여 정규 외래 진료를 예약하십시오.',
            '불필요한 응급실 이용을 피해 실제 응급 환자에게 응급실 병상을 양보할 수 있습니다.',
            '증상이 갑자기 심해지거나 고열이 동반될 시 재평가하십시오.'
        ]
    }
}
BODY_PART_SYMPTOMS = {
    '머리 (Head/Neck)': ['극심한 두통', '안면 마비', '의식 저하', '어지러움', '두통/감기 기운'],
    '가슴/흉부 (Chest)': ['가슴 통증', '호흡 곤란', '가슴 답답함'],
    '복부 (Abdomen)': ['급성 복통', '구토/설사'],
    '팔/다리 (Limbs)': ['팔/다리 마비', '골절 의심', '발목 염좌', '심한 출혈'],
    '등/허리 (Back)': ['등 통증 (찢어지는 듯한)', '요통/허리 디스크'],
    '전신/기타 (General)': ['고열 (39도 이상)', '심한 출혈']
}
MOCK_HOSPITALS = [
    {
        'name': '서울대학교병원 (권역응급의료센터)',
        'distance': '1.4km',
        'duration': '6분',
        'bedsAvailable': 4,
        'bedsTotal': 22,
        'status': 'busy',
        'statusText': '소아 응급 접수 불가 / 성인 대기 지연',
        'tel': '02-2072-2114'
    },
    {
        'name': '고려대학교 안암병원 (지역응급의료센터)',
        'distance': '0.8km',
        'duration': '3분',
        'bedsAvailable': 8,
        'bedsTotal': 18,
        'status': 'available',
        'statusText': '성인/소아 진료 즉시 가능 (대기 약 15분)',
        'tel': '02-920-5114'
    },
    {
        'name': '경희대학교병원 (지역응급의료센터)',
        'distance': '3.1km',
        'duration': '12분',
        'bedsAvailable': 2,
        'bedsTotal': 15,
        'status': 'busy',
        'statusText': '정형외과 수술 불가 (당직의 부재) / 내과 지연',
        'tel': '02-958-8114'
    },
    {
        'name': '국립중앙의료원 (중앙응급의료센터)',
        'distance': '2.5km',
        'duration': '10분',
        'bedsAvailable': 0,
        'bedsTotal': 20,
        'status': 'refused',
        'statusText': '병상 포화 상태 - 긴급 환자 외 이송 거부 중',
        'tel': '02-2260-7114'
    }
]
# Initialize Session State
if 'selected_body_part' not in st.session_state:
    st.session_state.selected_body_part = '머리 (Head/Neck)'
if 'search_query' not in st.session_state:
    st.session_state.search_query = ''
if 'triage_result' not in st.session_state:
    st.session_state.triage_result = None
if 'analysis_completed' not in st.session_state:
    st.session_state.analysis_completed = False
# Helper: perform symptom analysis
def analyze_symptoms(query):
    query = query.strip()
    if not query:
        return
        
    st.session_state.search_query = query
    
    # 1. Direct match check
    if query in SYMPTOM_DATABASE:
        st.session_state.triage_result = SYMPTOM_DATABASE[query]
    else:
        # 2. Fuzzy Keyword search
        red_keywords = ['가슴', '통증', '숨', '호흡', '마비', '어눌', '뇌', '심장', '출혈', '피가', '의식', '기절', '정지', '안면']
        yellow_keywords = ['열', '고열', '어지러움', '복통', '배가', '부러', '골절', '맹장', '염증']
        
        result = None
        for key, val in SYMPTOM_DATABASE.items():
            if query in key or key in query:
                result = val
                break
                
        if not result:
            severity = 'green'
            has_red = any(kw in query for kw in red_keywords)
            has_yellow = any(kw in query for kw in yellow_keywords)
            
            if has_red:
                severity = 'red'
            elif has_yellow:
                severity = 'yellow'
                
            result = GENERIC_RESPONSES[severity].copy()
            result['title'] = f'입력 증상: "{query}" 관련 분석'
            
        st.session_state.triage_result = result
    
    st.session_state.analysis_completed = True
# Helper: reset state
def reset_triage():
    st.session_state.search_query = ''
    st.session_state.triage_result = None
    st.session_state.analysis_completed = False
    st.session_state.selected_body_part = '머리 (Head/Neck)'
# Dialog Definition: 119 Call Modal
@st.dialog("🚨 119 긴급전화 연결 및 환자 정보")
def call_119_dialog():
    st.write("실제 119(소방청 응급 의료 센터) 긴급 통화를 연결하시겠습니까?")
    
    if st.session_state.triage_result:
        res = st.session_state.triage_result
        summary_text = (
            f"**[구급대원 전달용 환자 상태 브리핑]**\n\n"
            f"🗣️ **주증상**: {st.session_state.search_query}\n"
            f"🏥 **AI 임상 예측**: {res['title']}\n"
            f"🔴 **트리아지 심각도**: {'중증 응급 (KTAS 1-2단계)' if res['urgency']=='red' else '긴급 방문 요망 (KTAS 3단계)'}\n"
            f"⚡ **최우선 처치 수칙**: {res['instructions'][0]}"
        )
    else:
        summary_text = "환자의 현재 기입된 구체적인 응급 증상이 없습니다. 즉시 연결하여 구두로 보고하십시오."
        
    st.info(summary_text)
    
    st.caption("Tip: 통화 연결 시 구급대원에게 위 브리핑 내용을 그대로 말씀해 주시면 신속한 수용 병원 수색에 큰 도움이 됩니다.")
    
    c1, c2 = st.columns(2)
    with c1:
        if st.button("취소", use_container_width=True):
            st.rerun()
    with c2:
        # Open tel: link
        st.markdown(
            '<a href="tel:119" target="_blank" style="text-decoration:none;"><button class="emergency-button-red" style="width:100%; border:none; border-radius:4px; padding:8px; color:white; font-weight:700; cursor:pointer;">📞 119 전화 연결</button></a>',
            unsafe_allow_html=True
        )
# ==========================================================================
# 3. Main Application Header & News Ticker
# ==========================================================================
# Ticker Bar HTML
st.markdown(
    """
    <div class="ticker-container">
        <div class="ticker-title">실시간 응급 현황</div>
        <div class="ticker-content">
            🚨 서울권역 응급실 평균 병상 혼잡도: <span style="color:#fde047; font-weight:700;">보통 (64%)</span> | 
            📍 내 주변 수용 가능 응급실: <span style="color:#86efac; font-weight:700;">5곳 운영 중</span> | 
            ⚡ 심정지환자 골든타임 확보율: <span style="color:#93c5fd; font-weight:700;">89.4% 기록</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
# Title & Description
st.markdown(
    """
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-weight: 900; font-size: 2.3rem; margin-bottom: 10px; line-height:1.2;">
            응급실 뺑뺑이 없는 사회를 위한<br>
            <span style="background: linear-gradient(135deg, #00f2fe, #2563eb); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">실시간 AI 증상 분류 서비스</span>
        </h1>
        <p style="color:#94a3b8; max-width:700px; margin: 0 auto; font-size:1.05rem;">
            보건복지부 응급 환자 분류 기준(KTAS)을 준용한 알고리즘으로 현재 증상의 위험도를 분석하고, 실시간 수용 가능한 인근 응급실을 안내합니다.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
# Nav Bar Simulated 119 Trigger
col_logo, col_space, col_119_btn = st.columns([2, 5, 2.5])
with col_logo:
    st.markdown(
        '<div style="font-size:22px; font-weight:800; letter-spacing:1px; color:#f8fafc;">⚡ GOLDEN<b style="color:#2563eb;">TIME</b></div>',
        unsafe_allow_html=True
    )
with col_119_btn:
    if st.button("🚨 119 긴급통화", key="nav_119", use_container_width=True):
        call_119_dialog()
st.markdown("<br>", unsafe_allow_html=True)
# ==========================================================================
# 4. Core Layout Columns (Left: Input & Parts, Right: Analysis Result)
# ==========================================================================
left_col, right_col = st.columns([1.1, 0.9])
with left_col:
    st.markdown(
        """
        <div class="card-header">
            <span class="step-num">1</span>
            <h2>증상 입력 및 부위 선택</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # 4.1 Symptom Input (Search & Autocomplete Combination)
    search_options = ["직접 입력/선택 안함"] + list(SYMPTOM_DATABASE.keys())
    selected_search = st.selectbox(
        "가장 가까운 증상을 검색하거나 선택하세요",
        search_options,
        index=0,
        help="직접 입력하시려면 아래 입력창을 이용해 주세요."
    )
    
    typed_symptom = st.text_input(
        "또는 구체적인 증상을 직접 입력하세요",
        placeholder="예: 가슴이 쥐어짜듯 아픔, 오른쪽 안면 마비, 발목 접지름...",
        key="typed_input"
    )
    
    # Analyze Trigger Button
    if st.button("🔬 증상 정밀 분석 시작", use_container_width=True, type="primary"):
        # Select box takes priority if chosen
        if selected_search != "직접 입력/선택 안함":
            query_to_analyze = selected_search
        else:
            query_to_analyze = typed_symptom
            
        if query_to_analyze:
            with st.spinner("AI 임상 의사결정 모델 분석 중..."):
                time.sleep(1.0)
                analyze_symptoms(query_to_analyze)
        else:
            st.warning("증상을 선택하거나 입력해 주세요.")
            
    # Popular Tag Buttons
    st.markdown("<div style='font-size:12px; color:#64748b; margin-top:8px;'>자주 찾는 증상:</div>", unsafe_allow_html=True)
    tags = ['가슴 통증', '극심한 두통', '호흡 곤란', '의식 저하', '발목 염좌']
    col_tags = st.columns(len(tags))
    for idx, tag_name in enumerate(tags):
        with col_tags[idx]:
            if st.button(tag_name, key=f"tag_{idx}", use_container_width=True):
                with st.spinner("AI 분석 진행 중..."):
                    time.sleep(0.8)
                    analyze_symptoms(tag_name)
                    st.rerun()
    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 25px 0;'/>", unsafe_allow_html=True)
    st.markdown("<h4>또는 아픈 부위 선택 후 증상 선택</h4>", unsafe_allow_html=True)
    # 4.2 Interactive Body region Selector Grid
    body_parts = list(BODY_PART_SYMPTOMS.keys())
    col_parts_1 = st.columns(3)
    col_parts_2 = st.columns(3)
    
    for i, part in enumerate(body_parts[:3]):
        with col_parts_1[i]:
            active_class = "border-color: #2563eb; color:#00f2fe; background:rgba(37,99,235,0.15);" if st.session_state.selected_body_part == part else ""
            if st.button(part, key=f"part_btn_{i}", use_container_width=True):
                st.session_state.selected_body_part = part
                st.rerun()
                
    for i, part in enumerate(body_parts[3:]):
        with col_parts_2[i]:
            active_class = "border-color: #2563eb; color:#00f2fe; background:rgba(37,99,235,0.15);" if st.session_state.selected_body_part == part else ""
            if st.button(part, key=f"part_btn_{i+3}", use_container_width=True):
                st.session_state.selected_body_part = part
                st.rerun()
    # Show symptoms corresponding to the selected part
    st.markdown(f"<div style='margin-top:15px; color:#00f2fe; font-size:14px; font-weight:700;'>📍 {st.session_state.selected_body_part} 관련 응급 징후 목록</div>", unsafe_allow_html=True)
    related_symptoms = BODY_PART_SYMPTOMS[st.session_state.selected_body_part]
    
    c_syms = st.columns(2)
    for index, sym in enumerate(related_symptoms):
        col_idx = index % 2
        with c_syms[col_idx]:
            if st.button(sym, key=f"rel_sym_{index}", use_container_width=True):
                with st.spinner("AI 분석 진행 중..."):
                    time.sleep(0.8)
                    analyze_symptoms(sym)
                    st.rerun()
with right_col:
    st.markdown(
        """
        <div class="card-header">
            <span class="step-num">2</span>
            <h2>AI 증상 분석 리포트</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # 4.3 Diagnostic Report Display
    if not st.session_state.analysis_completed or not st.session_state.triage_result:
        # Placeholder Initial State
        st.markdown(
            """
            <div style="text-align: center; padding: 60px 20px; display: flex; flex-direction: column; align-items: center; justify-content: center;">
                <div style="width: 60px; height: 60px; border-radius: 50%; background: rgba(37, 99, 235, 0.15); border: 1px solid #2563eb; color: #00f2fe; display: flex; align-items: center; justify-content: center; margin: 0 auto 15px;">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28">
                        <circle cx="12" cy="12" r="10"></circle>
                        <line x1="12" y1="8" x2="12" y2="12"></line>
                        <line x1="12" y1="16" x2="12.01" y2="16"></line>
                    </svg>
                </div>
                <h3 style="font-size: 1.15rem; font-weight: 700; margin-bottom: 5px;">환자의 증상을 선택/입력해 주세요</h3>
                <p style="color:#64748b; font-size:13.5px; max-width:320px; margin: 0 auto 20px;">
                    검색창에 아픈 곳을 적거나 아래 신체 부위를 탭하시면 실시간 응급 환자 분류 체계에 맞춰 정밀 가이드가 생성됩니다.
                </p>
                <div style="display:flex; gap:15px; justify-content:center;">
                    <span style="font-size:12px; color:#cbd5e1;"><span style="display:inline-block; width:8px; height:8px; border-radius:50%; background:#ef4444; margin-right:5px; box-shadow: 0 0 5px #ef4444;"></span>즉시 응급실</span>
                    <span style="font-size:12px; color:#cbd5e1;"><span style="display:inline-block; width:8px; height:8px; border-radius:50%; background:#f59e0b; margin-right:5px; box-shadow: 0 0 5px #f59e0b;"></span>당일 진료</span>
                    <span style="font-size:12px; color:#cbd5e1;"><span style="display:inline-block; width:8px; height:8px; border-radius:50%; background:#10b981; margin-right:5px; box-shadow: 0 0 5px #10b981;"></span>경증 외래</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        res = st.session_state.triage_result
        
        # Render Urgency Triage Card
        st.markdown(
            f"""
            <div class="urgency-card level-{res['urgency']}">
                <div class="urgency-header">
                    <div class="urgency-badge">
                        {'🔴 즉시 응급실 이송 (KTAS 1-2단계)' if res['urgency']=='red' else ('🟡 당일 병원 방문 (KTAS 3단계)' if res['urgency']=='yellow' else '🟢 일반 외래 진료 권장 (KTAS 4-5단계)')}
                    </div>
                    <div class="urgency-score">위험도 점수: {res['score']}/100</div>
                </div>
                <h3>{res['title']}</h3>
                <p>{res['desc']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Recommended Department HTML Card
        st.markdown(
            f"""
            <div class="result-section">
                <h4>추천 진료과</h4>
                <div class="dept-recommendation">
                    <div class="dept-tag">{res['dept']}</div>
                    <div class="dept-explanation">{res['deptDesc']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Emergency Checklist
        inst_html = "".join([f"<li>{inst}</li>" for inst in res['instructions']])
        st.markdown(
            f"""
            <div class="result-section">
                <h4>상황별 응급 대처 수칙</h4>
                <ul class="first-aid-list">
                    {inst_html}
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Call 119 Button
        if res['urgency'] == 'red':
            if st.button("🚨 119 즉시 신고 및 환자 브리핑", key="call_119_action", use_container_width=True):
                call_119_dialog()
                
        # Action Grid (Reset & Finder Scroll)
        c_act1, c_act2 = st.columns(2)
        with c_act1:
            if st.button("🔄 다시 진단하기", use_container_width=True):
                reset_triage()
                st.rerun()
        with c_act2:
            st.markdown(
                '<a href="#er-status-board" style="text-decoration:none;"><button style="width:100%; border:1px solid rgba(255,255,255,0.08); background:rgba(255,255,255,0.02); color:#94a3b8; font-weight:600; padding:8px; border-radius:4px; cursor:pointer;">📍 인근 응급실 확인</button></a>',
                unsafe_allow_html=True
            )
st.markdown("<br><br>", unsafe_allow_html=True)
# ==========================================================================
# 5. ER Status Dashboard (Bouncing ER prevention simulator)
# ==========================================================================
st.markdown("<div id='er-status-board'></div>", unsafe_allow_html=True)
st.markdown("### 📍 실시간 응급 병상 상황판")
st.markdown("환자 수용 거부(응급실 뺑뺑이)를 방지하기 위해, 인근 종합병원의 가용 병상 정보와 실시간 혼잡도를 안내합니다.")
# Location & Statistics
sum_c1, sum_c2, sum_c3 = st.columns(3)
with sum_c1:
    st.info("**내 위치 정보**\n\n서울 성북구 삼선동 (가상GPS 매칭)")
with sum_c2:
    st.success("**내 주변 수용 종합 응급실**\n\n4개소 가용 운영 중")
with sum_c3:
    st.warning("**평균 대기/진료 지연 시간**\n\n약 42분 내외")
# Render Hospital Cards in Custom HTML
for hosp in MOCK_HOSPITALS:
    tag_class = hosp['status']
    tag_text = '접수 가능' if hosp['status']=='available' else ('혼잡' if hosp['status']=='busy' else '우회 권고')
    
    bed_color = "#86efac" if hosp['bedsAvailable'] > 5 else ("#fde047" if hosp['bedsAvailable'] > 0 else "#fca5a5")
    
    st.markdown(
        f"""
        <div class="hospital-card-html">
            <div style="flex-grow:1.2;">
                <div class="hosp-name">{hosp['name']}</div>
                <div class="hosp-dist">📍 내 위치에서 {hosp['distance']} (차량 {hosp['duration']} 소요)</div>
            </div>
            <div style="flex-grow:1.0;">
                <span class="hosp-status-tag {tag_class}">{tag_text}</span>
                <div style="font-size: 11px; color: #94a3b8; margin-top:3px;">{hosp['statusText']}</div>
            </div>
            <div class="hosp-bed-info" style="flex-grow:0.8; text-align:right;">
                <div class="hosp-beds" style="color: {bed_color};">{hosp['bedsAvailable']} <span style="font-weight:400; color:#64748b;">/ {hosp['bedsTotal']} 병상</span></div>
                <div style="font-size: 10.5px; color: #64748b;">가용 병상</div>
            </div>
            <div style="flex-grow:0.5; text-align:right; display:flex; gap:8px; justify-content:flex-end;">
                <a href="tel:{hosp['tel']}" style="text-decoration:none;">
                    <button style="background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.08); color:#94a3b8; font-weight:700; padding:6px 12px; border-radius:6px; cursor:pointer;" onclick="alert('{hosp['name']} 연락처: {hosp['tel']}')">📞 전화</button>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
st.markdown("<br><br>", unsafe_allow_html=True)
# ==========================================================================
# 6. Interactive First Aid Guides (Tabs)
# ==========================================================================
st.markdown("### 💡 골든타임 응급처치 요령")
st.markdown("구조대원이 현장에 도착하기 전까지 실시해야 하는 핵심 생존 법칙입니다.")
tab1, tab2, tab3 = st.tabs(["💓 심폐소생술 (CPR)", "🧠 뇌졸중 자가진단 (FAST)", "🥖 기도폐쇄 (하임리히)"])
with tab1:
    c_tab1, c_anim1 = st.columns([1.2, 0.8])
    with c_tab1:
        st.markdown(
            """
            #### 기적을 만드는 4분의 골든타임
            심정지 목격 즉시 119 신고 후 아래 순서에 맞게 고강도 압박을 시작하십시오.
            
            1. **반응 확인**: 어깨를 가볍게 두드리며 "괜찮으세요?" 소리쳐 의식을 확인합니다.
            2. **도움 요청**: 특정 사람을 지목하여 119 신고 및 자동심장충격기(AED) 확보를 지시합니다.
            3. **가슴 압박**: 가슴 정중앙(복장뼈 아래쪽 절반)을 깍지 낀 손으로 매분 100~120회 빈도로 강하고(약 5cm 깊이) 빠르게 압박합니다.
            4. **인공호흡 (선택)**: 인공호흡 요령이 미숙하다면 구급대 도착 시까지 가슴 압박만 지속합니다.
            """,
            unsafe_allow_html=True
        )
    with c_anim1:
        # Cardiac Rhythm Beater Animation
        st.markdown(
            """
            <div class="cpr-visual-animation">
                <div class="cpr-heartbeat"></div>
                <div class="cpr-pulse-ring"></div>
            </div>
            <div style="text-align:center; font-size:12px; color:#ef4444; font-weight:700;">110 BPM (Stayin' Alive 템포)</div>
            <div style="text-align:center; font-size:11px; color:#64748b; margin-top:5px;">위 심박 가이드 리듬에 맞춰 가슴 압박을 실시하세요.</div>
            """,
            unsafe_allow_html=True
        )
with tab2:
    c_tab2, c_img2 = st.columns([1.2, 0.8])
    with c_tab2:
        st.markdown(
            """
            #### 뇌졸중 식별을 위한 F.A.S.T 법칙
            뇌세포 손상은 시간이 지날수록 되돌릴 수 없습니다. 다음 3가지 중 하나라도 이상하면 즉시 119로 연락하십시오.
            
            - 🧠 **F - Face (얼굴 마비)**: 웃을 때 양볼이 비대칭으로 쳐지거나 입꼬리가 올라가지 않는가?
            - 💪 **A - Arms (팔 마비)**: 양팔을 앞으로 뻗었을 때 한쪽 팔이 힘없이 떨어지는가?
            - 🗣️ **S - Speech (언어 장애)**: 발음이 어눌해지거나 문장을 끝맺지 못하는가?
            - ⏱️ **T - Time (시간 엄수)**: 증상이 나타난 시간을 즉시 확인하고 119에 탑승해 권역 응급의료센터로 직행!
            """,
            unsafe_allow_html=True
        )
    with c_img2:
        st.markdown(
            """
            <div style="background:rgba(18, 24, 41, 0.5); border:1px solid rgba(255,255,255,0.06); border-radius:12px; padding:25px; text-align:center; height:160px; display:flex; flex-direction:column; align-items:center; justify-content:center;">
                <span style="font-size:32px;">🧠</span>
                <span style="font-weight:700; color:#00f2fe; margin-top:8px;">골든타임 3시간</span>
                <span style="font-size:11px; color:#64748b; margin-top:3px;">뇌졸중 혈전용해술 제한 시간</span>
            </div>
            """,
            unsafe_allow_html=True
        )
with tab3:
    c_tab3, c_img3 = st.columns([1.2, 0.8])
    with c_tab3:
        st.markdown(
            """
            #### 기도 폐쇄 대처: 하임리히법 (Heimlich)
            음식물 등으로 기도가 막혀 말을 하지 못하거나 청색증이 올 때 사용하는 구급 처치입니다.
            
            1. 환자의 뒤에 서서 양팔로 허리를 감싸 안습니다.
            2. 한 손으로 주먹을 쥐고 다른 손으로 주먹을 감쌉니다.
            3. 주먹 쥔 부분을 환자의 명치와 배꼽 중간 지점에 댑니다.
            4. 환자의 상체를 살짝 숙이게 한 뒤, 안쪽 위로 빠르게 당겨 압박합니다. 
            
            *(구급대 도착 시까지 혹은 이물질 탈출 시까지 반복)*
            """,
            unsafe_allow_html=True
        )
    with c_img3:
        st.markdown(
            """
            <div style="background:rgba(18, 24, 41, 0.5); border:1px solid rgba(255,255,255,0.06); border-radius:12px; padding:25px; text-align:center; height:160px; display:flex; flex-direction:column; align-items:center; justify-content:center;">
                <span style="font-size:32px; font-weight:800; color:#ef4444; animation: flash 1s infinite;">↑</span>
                <span style="font-weight:700; color:#cbd5e1; margin-top:8px;">명치 안쪽 상방 압박</span>
                <span style="font-size:11px; color:#64748b; margin-top:3px;">강하고 빠르게 밀어올리기</span>
            </div>
            """,
            unsafe_allow_html=True
        )
st.markdown("<br><hr style='border-color: rgba(255,255,255,0.08);'/><br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align: center; color:#64748b; font-size:11.5px; line-height:1.7;">
        © 2026 GOLDENTIME Care. 본 서비스는 응급 의료 자문 및 보조 도구로, 실제 의사의 진료와 처방을 대체할 수 없습니다. 위급 상황 시 즉시 119로 연락하십시오.
    </div>
    """,
    unsafe_allow_html=True
)
