

import streamlit as st
import sqlite3

# ==========================================
# 1. 페이지 기본 설정
# ==========================================

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="wide"
)

# ==========================================
# 2. 디자인 꾸미기 (CSS)
# ==========================================

st.markdown("""
<style>
    /* 전체 배경 */
    .stApp {
        background-color: #FFF9F0;
    }

    /* 제목 */
    .main-title {
        text-align: center;
        color: #E88CA5;
        font-size: 42px;
        font-weight: bold;
        padding: 15px;
    }

    /* 날짜 */
    .date-title {
        text-align: center;
        color: #98765B;
        font-size: 20px;
        margin-bottom: 25px;
    }

    /* 메뉴 카드 */
    .menu-card {
        background-color: #FFFFFF;
        border: 1px solid #F4D9B5;
        border-radius: 15px;
        padding: 10px;
        text-align: center;
        margin-bottom: 8px;
    }

    /* 메뉴 이름 */
    .menu-name {
        color: #49372B;
        font-size: 16px;
        font-weight: bold;
        min-height: 45px;
        display: flex;
        justify-content: center;
        align-items: center;
    }

    /* 인기 메뉴 */
    .ranking-title {
        color: #E88CA5;
        font-size: 25px;
        font-weight: bold;
        text-align: center;
        padding: 15px;
    }

   
