import streamlit as st
import time

# ---------------------------------------------------------
# 1. 초기 설정 및 데이터 구성
# ---------------------------------------------------------

# 페이지 기본 설정
st.set_page_config(
    page_title="귀멸의 칼날 퀴즈",
    page_icon="⚔️",
    layout="centered"
)

# 커스텀 CSS (심플한 배경 및 폰트 스타일)
st.markdown("""
    <style>
    .stApp {
        background-color: #f0f2f6;
    }
    .main-title {
        font-size: 3rem;
        font-weight: bold;
        color: #b71c1c; /* 붉은색 계열 */
        text-align: center;
        margin-bottom: 20px;
    }
    .question-box {
        background-color: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
    .score-board {
        font-size: 1.2rem;
        color: #333;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 퀴즈 데이터 (질문 7개)
# 실제 이미지 URL이 있다면 'img_url'을 실제 이미지 주소로 변경하세요.
# 현재는 퀴즈를 바로 풀 수 있도록 힌트가 포함된 플레이스홀더 이미지를 사용합니다.
QUIZ_DATA = [
    {
        "answer": ["카마도 탄지로", "탄지로"],
        "hint": "초록색과 검은색 체크무늬 하오리. 물의 호흡과 해의 호흡 사용자.",
        "img_url": "https://via.placeholder.com/400x300/2ecc71/ffffff?text=Character+1",
        "color_desc": "초록/검정 체크무늬"
    },
    {
        "answer": ["카마도 네즈코", "네즈코"],
        "hint": "탄지로의 여동생. 대나무를 물고 있으며, 분홍색 눈동자를 가짐.",
        "img_url": "https://via.placeholder.com/400x300/ff69b4/ffffff?text=Character+2",
        "color_desc": "분홍색 기모노"
    },
    {
        "answer": ["아가츠마 젠이츠", "젠이츠"],
        "hint": "노란색 머리와 노란색 하오리. 잠들면 강해지는 번개의 호흡 사용자.",
        "img_url": "https://via.placeholder.com/400x300/f1c40f/ffffff?text=Character+3",
        "color_desc": "노란색 하오리"
    },
    {
        "answer": ["하시비라 이노스케", "이노스케"],
        "hint": "멧돼지 탈을 쓰고 상의를 탈의함. 짐승의 호흡 사용자.",
        "img_url": "https://via.placeholder.com/400x300/3498db/ffffff?text=Character+4",
        "color_desc": "멧돼지 탈"
    },
    {
        "answer": ["토미오카 기유", "기유"],
        "hint": "수주(물의 지주). 반반 하오리를 입고 있으며 과묵한 성격.",
        "img_url": "https://via.placeholder.com/400x300/2c3e50/ffffff?text=Character+5",
        "color_desc": "반반 하오리"
    },
    {
        "answer": ["코쵸우 시노부", "시노부", "코초우 시노부"],
        "hint": "충주(벌레의 지주). 나비 모양의 하오리. 독을 사용하여 오니를 멸살.",
        "img_url": "https://via.placeholder.com/400x300/9b59b6/ffffff?text=Character+6",
        "color_desc": "나비 하오리"
    },
    {
        "answer": ["렌고쿠 쿄쥬로", "렌고쿠", "쿄쥬로"],
        "hint": "염주(불꽃의 지주). 불타는 듯한 머리카락과 망토. '맛있다!'",
        "img_url": "https://via.placeholder.com/400x300/e74c3c/ffffff?text=Character+7",
        "color_desc": "불꽃 망토"
    }
]

# ---------------------------------------------------------
# 2. 세션 상태 초기화 (변수 관리)
# ---------------------------------------------------------
if 'step' not in st.session_state:
    st.session_state.step = 'start' # start, quiz, result
if 'current_idx' not in st.session_state:
    st.session_state.current_idx = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'user_answer_history' not in st.session_state:
    st.session_state.user_answer_history = []

# ---------------------------------------------------------
# 3. 함수 정의
# ---------------------------------------------------------

def start_game():
    st.session_state.step = 'quiz'
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.user_answer_history = []

def check_answer():
    user_input = st.session_state.get("user_input_key", "").strip()
    current_q = QUIZ_DATA[st.session_state.current_idx]
    
    # 정답 체크 (공백 제거 후 비교)
    is_correct = False
    clean_input = user_input.replace(" ", "")
    
    for ans in current_q['answer']:
        if clean_input == ans.replace(" ", ""):
            is_correct = True
            break
            
    if is_correct:
        st.session_state.score += 1
        st.toast("정답입니다! 🎉", icon="✅")
    else:
        st.toast(f"틀렸습니다! 정답은 '{current_q['answer'][0]}' 입니다.", icon="❌")
    
    # 기록 저장
    st.session_state.user_answer_history.append({
        "q": st.session_state.current_idx + 1,
        "correct": is_correct,
        "user_input": user_input,
        "answer": current_q['answer'][0]
    })
    
    # 다음 문제로 넘어가거나 결과 페이지로 이동
    time.sleep(1.0) # 토스트 메시지를 볼 시간
    if st.session_state.current_idx < len(QUIZ_DATA) - 1:
        st.session_state.current_idx += 1
        # 입력창 초기화를 위해 input key 변경 로직이 필요하지만
        # streamlit은 rerun 시 위젯 상태를 유지하려 하므로 값 비우기가 까다로움.
        # 여기서는 간단히 리스트 인덱스 증가만 처리
    else:
        st.session_state.step = 'result'

def restart_game():
    st.session_state.step = 'start'
    st.session_state.current_idx = 0
    st.session_state.score = 0

# ---------------------------------------------------------
# 4. 화면 구성 (UI)
# ---------------------------------------------------------

# (1) 시작 화면
if st.session_state.step == 'start':
    st.markdown("<div class='main-title'>⚔️ 귀멸의 칼날<br>캐릭터 퀴즈</div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.write("총 7문제의 캐릭터 이름 맞추기 퀴즈입니다.")
        st.write("그림(또는 힌트)을 보고 캐릭터의 이름을 맞춰보세요!")
        st.image("https://via.placeholder.com/600x300/000000/ffffff?text=Demon+Slayer+Quiz", use_container_width=True)
        
        st.markdown("### 준비 되셨나요?")
        if st.button("게임 시작하기", use_container_width=True, type="primary"):
            start_game()
            st.rerun()

# (2) 퀴즈 진행 화면
elif st.session_state.step == 'quiz':
    current_q = QUIZ_DATA[st.session_state.current_idx]
    progress = (st.session_state.current_idx + 1) / len(QUIZ_DATA)
    
    st.progress(progress, text=f"문제 {st.session_state.current_idx + 1} / {len(QUIZ_DATA)}")
    
    st.markdown(f"<div class='score-board'>현재 점수: {st.session_state.score}점</div>", unsafe_allow_html=True)

    with st.container():
        st.markdown("<div class='question-box'>", unsafe_allow_html=True)
        
        # 이미지 출력
        st.image(current_q['img_url'], caption=f"힌트: {current_q['color_desc']}", use_container_width=True)
        st.info(f"💡 힌트: {current_q['hint']}")
        
        # 정답 입력 폼
        with st.form(key=f"q_form_{st.session_state.current_idx}"):
            user_input = st.text_input("이 캐릭터의 이름은 무엇일까요?", key="user_input_key")
            submit_btn = st.form_submit_button("정답 확인", type="primary")
            
            if submit_btn:
                check_answer()
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)

# (3) 결과 화면
elif st.session_state.step == 'result':
    st.balloons()
    st.markdown("<div class='main-title'>결과 발표</div>", unsafe_allow_html=True)
    
    total_q = len(QUIZ_DATA)
    score = st.session_state.score
    accuracy = (score / total_q) * 100
    
    # 칭호 결정
    rank = ""
    if score == 7:
        rank = "🔥 염주 (지주급) - 완벽합니다!"
        color = "#e74c3c"
    elif score >= 5:
        rank = "⚔️ 갑 (키노에) - 훌륭한 실력입니다."
        color = "#f1c40f"
    elif score >= 3:
        rank = "🗡️ 계 (미즈노토) - 더 정진하세요."
        color = "#3498db"
    else:
        rank = "🍙 카쿠시 - 다시 공부하고 오세요!"
        color = "#95a5a6"

    # 결과 카드
    st.markdown(f"""
        <div style="background-color: white; padding: 20px; border-radius: 10px; text-align: center; border: 2px solid {color};">
            <h2>당신의 점수</h2>
            <h1 style="color: {color}; font-size: 4rem; margin: 0;">{accuracy:.1f}%</h1>
            <h3>({score} / {total_q} 정답)</h3>
            <hr>
            <h2>당신의 등급</h2>
            <h2 style="color: {color};">{rank}</h2>
        </div>
    """, unsafe_allow_html=True)
    
    st.write("") # 여백
    
    # 상세 결과 보기
    with st.expander("상세 결과 보기"):
        for record in st.session_state.user_answer_history:
            icon = "✅" if record['correct'] else "❌"
            st.write(f"{icon} 문제 {record['q']}: 입력 '{record['user_input']}' / 정답 '{record['answer']}'")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("다시 도전하기", use_container_width=True, type="primary"):
            restart_game()
            st.rerun()
