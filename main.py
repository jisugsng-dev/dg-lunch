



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
# 2. 화면 디자인 CSS
# ==========================================

st.markdown("""
<style>

/* 전체 배경 */
.stApp {
    background-color: #fff9f3;
}

/* 기본 화면 여백 */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* 제목 */
.main-title {
    text-align: center;
    color: #ed89a5;
    font-size: 38px;
    font-weight: 900;
    margin-bottom: 15px;
}

/* 날짜 */
.sub-title {
    text-align: center;
    color: #a87961;
    font-size: 19px;
    margin-bottom: 35px;
}

/* 안내 문구 */
.guide {
    color: #593c32;
    font-size: 16px;
    margin-bottom: 25px;
}

/* 메뉴 카드 */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #fffdfb;
    border: 1px solid #f5dce2;
    border-radius: 18px;
    padding: 10
