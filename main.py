


import streamlit as st
import sqlite3

# =====================================
# 1. 페이지 설정
# =====================================

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="wide"
)

# =====================================
# 2. 화면 디자인
# =====================================

css = """
<style>
.stApp {
    background-color: #FFF9F0;
}

.main-title {
    text-align: center;
    color: #E88CA5;
    font-size: 40px;
    font-weight: bold;
    padding: 15px;
}

.date-title {
    text-align: center;
    color: #98765B;
    font-size: 20px;
    margin-bottom: 20px;
}

.menu-card {
    background-color: white;
    border: 1px solid #F4D9B5;
    border-radius: 15px;
    padding: 10px;
    text-align: center;
}

.menu-name {
    color: #49372B;
    font-size: 16px;
    font-weight: bold;
    min-height: 45px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.ranking-title {
    color: #E88CA5;
    font-size: 25px;
    font-weight: bold;
    text-align: center;
    padding: 15px;
}

.footer {
    text-align: center;
    color: #B99A83;
    padding: 20px;
}

div.stButton > button {
    background-color: #FFE1E9;
    color: #D85C80;
    border: 1px solid #F3B8C8;
    border-radius: 20px;
    font-weight: bold;
}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# =====================================
# 3. 데이터베이스 설정
# =====================================

conn = sqlite3.connect(
    "lunch_votes.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS votes (
    menu TEXT PRIMARY KEY,
    count INTEGER DEFAULT 0
)
""")

# =====================================
# 4. 급식 메뉴와 사진
# =====================================

menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://loremflickr.com/600/600/rice?lock=101"
    },
    {
        "name": "꿀호떡",
        "image": "https://loremflickr.com/600/600/hotteok?lock=102"
    },
    {
        "name": "설렁탕",
        "image": "https://loremflickr.com/600/600/beef,soup?lock=103"
    },
    {
        "name": "고등어무조림",
        "image": "https://loremflickr.com/600/600/mackerel?lock=104"
    },
    {
        "name": "시금치나물",
        "image": "https://loremflickr.com/600/600/spinach?lock=105"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://loremflickr.com/600/600/meatballs?lock=106"
    },
    {
        "name": "배추김치",
        "image": "https://loremflickr.com/600/600/kimchi?lock=107"
    }
]

# 메뉴별 투표 데이터 등록
for menu in menus:
    cursor.execute(
        "INSERT OR IGNORE INTO votes (menu, count) VALUES (?, 0)",
        (menu["name"],)
    )

conn.commit()

# =====================================
# 5. 앱 제목
# =====================================

st.markdown(
    '<div class="main-title">💗 두근두근 급식실 💗</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="date-title">🍚 12월 3일 (목) 점심 메뉴 🍚</div>',
    unsafe_allow_html=True
)

st.write(
    "오늘 가장 맛있는 메뉴에 따봉을 눌러 주세요! 👍"
)

st.divider()

# =====================================
# 6. 메뉴 카드와 따봉 버튼
# =====================================

# 한 줄에 메뉴 4개씩 배치
for start in range(0, len(menus), 4):

    row_menus = menus[start:start + 4]
    columns = st.columns(4)

    for col, menu in zip(columns, row_menus):

        menu_name = menu["name"]

        # 현재 투표 수 가져오기
        cursor.execute(
            "SELECT count FROM votes WHERE menu = ?",
            (menu_name,)
        )

        vote_count = cursor.fetchone()[0]

        with col:

            # 음식 사진 표시
            st.image(
                menu["image"],
                use_container_width=True
            )

            # 메뉴 이름 표시
            st.markdown(
                f'<div class="menu-name">{menu_name}</div>',
                unsafe_allow_html=True
            )

            # 따봉 버튼
            if st.button(
                f"👍 {vote_count}",
                key=f"vote_{menu_name}",
                use_container_width=True
            ):

                # 해당 메뉴의 투표 수 1 증가
                cursor.execute(
                    "UPDATE votes SET count = count + 1 WHERE menu = ?",
                    (menu_name,)
                )

                conn.commit()

                # 화면 다시 표시
                st.rerun()

# =====================================
# 7. 인기 메뉴 순위
# =====================================

st.divider()

st.markdown(
    '<div class="ranking-title">🏆 오늘의 인기 급식 메뉴 🏆</div>',
    unsafe_allow_html=True
)

# 투표 수가 많은 순서로 정렬
cursor.execute("""
    SELECT menu, count
    FROM votes
    ORDER BY count DESC, menu ASC
""")

ranking = cursor.fetchall()

# 순위 출력
for rank, (menu_name, count) in enumerate(ranking, start=1):

    if rank == 1:
        medal = "🥇"
    elif rank == 2:
        medal = "🥈"
    elif rank == 3:
        medal = "🥉"
    else:
        medal = "🍽️"

    st.markdown(
        f"""
        <div style="
            background-color:white;
            border:1px solid #F4D9B5;
            border-radius:12px;
            padding:12px;
            margin-bottom:8px;
            color:#604B3C;
            font-size:17px;
            font-weight:bold;
        ">
            {medal} {rank}위. {menu_name}
            <span style="float:right;color:#E88CA5;">
                👍 {count}개
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

# =====================================
# 8. 마무리 문구
# =====================================

st.divider()

st.markdown(
    '<div class="footer">'
    '오늘도 맛있는 급식 먹고 행복한 하루 보내세요! 💗'
    '</div>',
    unsafe_allow_html=True
)

# 데이터베이스 연결 종료
conn.close()
