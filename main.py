
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")
st.write("오늘 가장 좋아하는 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# 오늘의 급식 메뉴
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 메뉴별 하트 수 초기화
# session_state를 사용하면 버튼을 눌러도 숫자가 유지됩니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 메뉴를 한 줄씩 표시하고 하트 버튼 만들기
for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 나란히 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍚 {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수가 1 증가합니다.
        if st.button(
            f"💗 {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

# 구분선
st.divider()

# 하트가 가장 많은 메뉴 확인
st.subheader("🏆 인기 급식 메뉴")

# 하트 수를 기준으로 메뉴 정렬
sorted_menus = sorted(
    menus,
    key=lambda menu: st.session_state.hearts[menu],
    reverse=True
)

# 인기 메뉴 순위 표시
for rank, menu in enumerate(sorted_menus, start=1):
    count = st.session_state.hearts[menu]
    st.write(f"{rank}위. {menu} ❤️ {count}개")

st.caption("맛있는 급식 메뉴에 하트를 보내 주세요! 💕")

