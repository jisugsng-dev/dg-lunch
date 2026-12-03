




import streamlit as st
import urllib.request
import urllib.parse
import json

# ==========================================
# 1. 페이지 기본 설정
# ==========================================

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="wide"
)

# ==========================================
# 2. 화면 디자인
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #fff9f3;
}

.block-container {
    padding-top: 2rem;
    max-width: 1500px;
}

.main-title {
    text-align: center;
    color: #ed89a5;
    font-size: 38px;
    font-weight: 900;
    margin-bottom: 15px;
}

.sub-title {
    text-align: center;
    color: #a87961;
    font-size: 19px;
    margin-bottom: 35px;
}

.guide {
    color: #593c32;
    font-size: 16px;
    margin-bottom: 25px;
}

.menu-name {
    color: #593c32;
    font-size: 18px;
    font-weight: 800;
    text-align: center;
    min-height: 48px;
    display: flex;
    justify-content: center;
    align-items: center;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #fffdfb;
    border: 1px solid #f5dce2;
    border-radius: 18px;
    padding: 10px;
}

div.stButton > button {
    width: 100%;
    border-radius: 30px;
    background-color: #ffe1e9;
    color: #e65b82;
    border: 1px solid #ffb5c8;
    font-size: 17px;
    font-weight: bold;
    min-height: 43px;
}

div.stButton > button:hover {
    background-color: #ffc5d6;
    color: #d83e6b;
}

.popular-title {
    text-align: center;
    color: #ed89a5;
    font-size: 27px;
    font-weight: 900;
    margin-top: 25px;
}

.popular-menu {
    text-align: center;
    color: #a87961;
    font-size: 21px;
    font-weight: bold;
    padding: 8px;
}

.image-fallback {
    background-color: #fff0f3;
    border: 1px dashed #efb1c2;
    border-radius: 12px;
    padding: 55px 10px;
    text-align: center;
    color: #bd8294;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. 급식 메뉴 설정
# ==========================================

menus = [
    {
        "name": "친환경잡곡밥",
        "search": ["Korean multigrain rice", "mixed grain rice"]
    },
    {
        "name": "꿀호떡",
        "search": ["Korean hotteok", "Korean sweet pancake"]
    },
    {
        "name": "설렁탕",
        "search": ["Seolleongtang Korean soup", "Korean ox bone soup"]
    },
    {
        "name": "고등어무조림",
        "search": ["Korean braised mackerel radish", "braised mackerel"]
    },
    {
        "name": "시금치나물",
        "search": ["Korean spinach namul", "seasoned spinach Korean"]
    },
    {
        "name": "미트볼데리야끼볶음",
        "search": ["teriyaki meatballs", "glazed meatballs"]
    },
    {
        "name": "배추김치",
        "search": ["Korean napa cabbage kimchi", "baechu kimchi"]
    }
]


# ==========================================
# 4. 음식 사진 검색 및 다운로드
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_food_image(search_words):

    for keyword in search_words:

        try:
            params = {
                "action": "query",
                "generator": "search",
                "gsrsearch": f"filetype:bitmap {keyword}",
                "gsrnamespace": 6,
                "gsrlimit": 10,
                "prop": "imageinfo",
                "iiprop": "url",
                "iiurlwidth": 700,
                "format": "json",
                "formatversion": 2
            }

            api_url = (
                "https://commons.wikimedia.org/w/api.php?"
                + urllib.parse.urlencode(params)
            )

            request = urllib.request.Request(
                api_url,
                headers={
                    "User-Agent": "DugeunDugeunLunch/1.0"
                }
            )

            with urllib.request.urlopen(
                request, timeout=15
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            pages = data.get("query", {}).get("pages", [])

            for page in pages:

                image_info = page.get("imageinfo", [])

                if not image_info:
                    continue

                info = image_info[0]

                image_url = (
                    info.get("thumburl")
                    or info.get("url")
                )

                if not image_url:
                    continue

                # 실제 이미지 파일 다운로드
                image_request = urllib.request.Request(
                    image_url,
                    headers={
                        "User-Agent": "DugeunDugeunLunch/1.0"
                    }
                )

                with urllib.request.urlopen(
                    image_request, timeout=20
                ) as image_response:

                    content_type = image_response.headers.get(
                        "Content-Type", ""
                    )

                    if not content_type.startswith("image/"):
                        continue

                    image_data = image_response.read()

                    if len(image_data) > 0:
                        return {
                            "image": image_data,
                            "source": info.get("descriptionurl", "")
                        }

        except Exception:
            continue

    return None


# ==========================================
# 5. 하트 투표 데이터
# ==========================================

if "likes" not in st.session_state:

    st.session_state.likes = {
        menu["name"]: 0 for menu in menus
    }


# 하트 버튼을 누르면 해당 메뉴의 숫자만 증가
def add_like(menu_name):

    st.session_state.likes[menu_name] += 1


# ==========================================
# 6. 제목과 날짜
# ==========================================

st.markdown(
    '<div class="main-title">💗 두근두근 급식실 💗</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    '🔴 12월 3일 (목) 점심 메뉴 🔴'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="guide">'
    '오늘 가장 맛있는 메뉴에 하트를 눌러 주세요! 👍'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 7. 메뉴 카드 표시
# ==========================================

# PC에서 한 줄에 4개씩 표시
for start in range(0, len(menus), 4):

    menu_row = menus[start:start + 4]

    columns = st.columns(4, gap="medium")

    for col, menu in zip(columns, menu_row):

        menu_name = menu["name"]

        with col:

            with st.container(border=True):

                # 음식 사진 검색 및 다운로드
                with st.spinner("사진 불러오는 중..."):

                    food_image = get_food_image(
                        tuple(menu["search"])
                    )

                # 실제 사진 표시
                if food_image:

                    st.image(
                        food_image["image"],
                        use_container_width=True
                    )

                    # 사진 출처 표시
                    if food_image["source"]:

                        st.markdown(
                            f'<div style="text-align:center;'
                            f'font-size:10px;">'
                            f'<a href="{food_image["source"]}" '
                            f'target="_blank">'
                            f'사진 출처: Wikimedia Commons'
                            f'</a></div>',
                            unsafe_allow_html=True
                        )

                else:

                    # 사진을 불러오지 못한 경우
                    st.markdown(
                        '<div class="image-fallback">'
                        '📷 사진을 불러오지 못했어요.'
                        '<br>잠시 후 다시 확인해 주세요.'
                        '</div>',
                        unsafe_allow_html=True
                    )

                # 메뉴 이름
                st.markdown(
                    f'<div class="menu-name">'
                    f'{menu_name}'
                    f'</div>',
                    unsafe_allow_html=True
                )

                # 하트 투표 버튼
                st.button(
                    f"💗 {st.session_state.likes[menu_name]}",
                    key=f"like_{menu_name}",
                    on_click=add_like,
                    args=(menu_name,),
                    use_container_width=True
                )


# ==========================================
# 8. 오늘의 인기 메뉴
# ==========================================

st.divider()

st.markdown(
    '<div class="popular-title">'
    '💕 오늘의 인기 메뉴 💕'
    '</div>',
    unsafe_allow_html=True
)

# 가장 많은 하트 수 확인
max_likes = max(st.session_state.likes.values())

if max_likes > 0:

    # 공동 1위 메뉴 모두 표시
    popular_menus = [
        name
        for name, count in st.session_state.likes.items()
        if count == max_likes
    ]

    for menu_name in popular_menus:

        st.markdown(
            f'<div class="popular-menu">'
            f'🏆 {menu_name} 💗 {max_likes}표'
            f'</div>',
            unsafe_allow_html=True
        )

else:

    st.markdown(
        '<div class="popular-menu">'
        '아직 투표가 없어요!'
        '<br>마음에 드는 메뉴에 하트를 눌러 주세요 💗'
        '</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 9. 하단 안내
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#c49a9a;
                font-size:13px;">
        💗 오늘도 맛있는 점심시간 되세요! 💗
        <br>
        두근두근 급식실
    </div>
    """,
    unsafe_allow_html=True
)
