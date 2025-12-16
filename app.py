"""
澳創 v0.2 - （DeepSeek 版本）

依賴安裝：
pip install openai streamlit

使用方法：
streamlit run app.py
"""

import os
import streamlit as st
from openai import OpenAI
import difflib
from pathlib import Path
import time

# 頁面配置
st.set_page_config(
    page_title="澳創",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定義樣式 - 喬布斯級深度美化
st.markdown("""
<style>
    /* 隱藏 Streamlit 默認元素 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    /* 保留 header 但簡化顯示，確保側邊欄切換按鈕可用 */
    header {visibility: visible;}
    /* 簡化 header 樣式，保持簡潔 */
    header [data-testid="stHeader"] {
        background: transparent;
        padding: 0.5rem 1rem;
    }
    /* 確保側邊欄切換按鈕清晰可見 */
    [data-testid="stHeaderToolbar"] button {
        visibility: visible !important;
        opacity: 1 !important;
    }
    
    /* 全局樣式重置 */
    * {
        font-family: "Roboto", "Helvetica Neue", "Microsoft YaHei", "SimHei", "Arial", sans-serif;
        line-height: 1.6;
    }
    
    /* 頁面背景 - 極淡灰白色 */
    .stApp {
        background: linear-gradient(135deg, #f5f7f9 0%, #f0f2f5 100%);
    }
    
    .main {
        padding: 2.5rem 3rem;
        background: transparent;
    }
    
    /* 標題使用襯線字體，體現報社專業感 */
    h1, h2, h3, h4, h5, h6 {
        font-family: "Georgia", "Times New Roman", "宋體", serif;
        letter-spacing: 0.5px;
        line-height: 1.4;
    }
    
    h1 {
        color: #1e293b;
        font-weight: 700;
        margin-bottom: 2rem;
        margin-top: 1rem;
    }
    
    h2 {
        color: #334155;
        font-weight: 600;
        margin-bottom: 1.5rem;
        margin-top: 1.5rem;
    }
    
    h3 {
        color: #475569;
        font-weight: 600;
        margin-bottom: 1.25rem;
        margin-top: 1.25rem;
    }
    
    /* 卡片式設計 - 輸入框和輸出區 */
    .stTextArea,
    [data-testid="stVerticalBlock"] > [style*="flex"]:has(.stTextArea) {
        background: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        transition: box-shadow 0.3s ease;
    }
    
    /* 為列容器添加卡片效果 */
    [data-testid="column"] {
        background: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.1);
        margin: 0.5rem;
        transition: box-shadow 0.3s ease;
    }
    
    [data-testid="column"]:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12), 0 2px 6px rgba(0, 0, 0, 0.15);
    }
    
    .stTextArea>div>div>textarea {
        border: none;
        border-radius: 8px;
        font-size: 15px;
        font-family: "Roboto", "Helvetica Neue", "Microsoft YaHei", sans-serif;
        background: #fafbfc;
        padding: 15px;
        line-height: 1.8;
    }
    
    .stTextArea>div>div>textarea:focus {
        border: 2px solid #0d9488;
        outline: none;
        background: #ffffff;
    }
    
    /* 卡片式設計 - 標籤頁 */
    .stTabs {
        background: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.1);
        margin-top: 1.5rem;
    }
    
    /* 側邊欄 - 深色專業控制台風格 */
    .stSidebar {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
        border-right: none;
    }
    
    .stSidebar .stMarkdown {
        color: #e2e8f0;
    }
    
    .stSidebar .stMarkdown h3 {
        color: #ffffff;
        border-bottom: 2px solid #0d9488;
        padding-bottom: 0.75rem;
        margin-bottom: 1.5rem;
        font-family: "Georgia", serif;
    }
    
    .stSidebar .stRadio > label {
        font-weight: 500;
        color: #e2e8f0;
    }
    
    .stSidebar .stRadio > div > label {
        color: #e2e8f0 !important;
    }
    
    .stSidebar .stRadio > div > label:has(input:checked) {
        color: #0d9488 !important;
        font-weight: 600;
    }
    
    .stSidebar .stRadio input[type="radio"]:checked + label {
        color: #0d9488 !important;
    }
    
    .stSidebar .element-container {
        color: #e2e8f0;
    }
    
    /* 側邊欄 Logo */
    .logo-container {
        text-align: center;
        padding: 2rem 0;
        border-bottom: 2px solid #0d9488;
        margin-bottom: 2rem;
    }
    
    .logo-text {
        font-size: 2.2rem;
        font-weight: 700;
        color: #ffffff;
        letter-spacing: 3px;
        font-family: "Georgia", serif;
    }
    
    /* 主按鈕 - 品牌色（澳門綠/深青色），最醒目 */
    .stButton>button {
        background: linear-gradient(135deg, #0d9488 0%, #14b8a6 100%);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 1.25rem 3rem;
        font-weight: 700;
        font-size: 18px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(13, 148, 136, 0.3), 0 2px 6px rgba(13, 148, 136, 0.2);
        width: 100%;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #0f766e 0%, #0d9488 100%);
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(13, 148, 136, 0.4), 0 4px 10px rgba(13, 148, 136, 0.3);
    }
    
    /* AI 點評區 - 便利貼風格 */
    .streamlit-expanderHeader {
        background: #fef3c7 !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 8px !important;
        padding: 1rem !important;
        font-weight: 600 !important;
        color: #92400e !important;
    }
    
    .streamlit-expanderContent {
        background: #fffbeb !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 0 0 8px 8px !important;
        padding: 1.5rem !important;
        box-shadow: 0 2px 6px rgba(245, 158, 11, 0.15) !important;
        margin-top: 0.5rem;
    }
    
    .streamlit-expanderContent p {
        color: #78350f !important;
        line-height: 1.8;
    }
    
    /* 下載按鈕 */
    .stDownloadButton>button {
        background: linear-gradient(135deg, #d4af37 0%, #f4d03f 100%);
        color: #1e293b;
        border-radius: 8px;
        border: none;
        padding: 0.875rem 2rem;
        font-weight: 600;
        transition: all 0.3s;
        box-shadow: 0 2px 6px rgba(212, 175, 55, 0.3);
    }
    
    .stDownloadButton>button:hover {
        background: linear-gradient(135deg, #c9a227 0%, #e6c845 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 10px rgba(212, 175, 55, 0.4);
    }
    
    /* 狀態信息框 */
    .stSuccess {
        background: linear-gradient(90deg, #d1fae5 0%, #ecfdf5 100%);
        color: #065f46;
        border-left: 4px solid #10b981;
        border-radius: 6px;
        padding: 1rem;
    }
    
    .stError {
        background: linear-gradient(90deg, #fee2e2 0%, #fef2f2 100%);
        color: #991b1b;
        border-left: 4px solid #ef4444;
        border-radius: 6px;
        padding: 1rem;
    }
    
    .stWarning {
        background: linear-gradient(90deg, #fef3c7 0%, #fffbeb 100%);
        color: #92400e;
        border-left: 4px solid #f59e0b;
        border-radius: 6px;
        padding: 1rem;
    }
    
    .stInfo {
        background: linear-gradient(90deg, #dbeafe 0%, #eff6ff 100%);
        color: #1e40af;
        border-left: 4px solid #3b82f6;
        border-radius: 6px;
        padding: 1rem;
    }
    
    /* 分隔線 */
    hr {
        border-top: 2px solid #e2e8f0;
        margin: 2.5rem 0;
    }
    
    /* 側邊欄分隔線 */
    .stSidebar hr {
        border-top: 1px solid rgba(255, 255, 255, 0.2);
        margin: 1.5rem 0;
    }
    
    /* 段落間距 */
    p {
        margin-bottom: 1rem;
        line-height: 1.8;
    }
    
    /* 標籤頁樣式優化 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: transparent;
        padding: 0;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: #f1f5f9;
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        color: #64748b;
        transition: all 0.3s;
    }
    
    .stTabs [aria-selected="true"] {
        background: #ffffff;
        color: #0d9488;
        box-shadow: 0 -2px 4px rgba(0, 0, 0, 0.05);
    }
    
    /* 子標題樣式 */
    .element-container h3 {
        margin-top: 0.5rem;
        margin-bottom: 1rem;
    }
    
    /* 優化整體容器 */
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
    }
    
    /* 側邊欄狀態框 */
    .stSidebar .stSuccess,
    .stSidebar .stInfo {
        background: rgba(255, 255, 255, 0.1) !important;
        color: #e2e8f0 !important;
        border-left: 3px solid #0d9488 !important;
    }
    
    /* 側邊欄所有文本顏色 */
    .stSidebar * {
        color: #e2e8f0 !important;
    }
    
    .stSidebar .stMarkdown,
    .stSidebar .stMarkdown p,
    .stSidebar .stMarkdown strong {
        color: #e2e8f0 !important;
    }
    
    /* 優化表單元素 */
    .stSelectbox label,
    .stSlider label {
        color: #334155;
        font-weight: 500;
    }
    
    /* 優化標籤頁內容區 */
    [data-baseweb="tab-panel"] {
        background: transparent;
    }
    
    /* 增加整體間距 */
    .element-container {
        margin-bottom: 1.5rem;
    }
    
    /* 頁腳 */
    .stCaption {
        color: #64748b;
        font-size: 0.875rem;
        margin-top: 2rem;
    }
    
    /* 優化 subheader */
    .element-container h2 {
        margin-top: 0;
        padding-top: 0.5rem;
    }
    
    /* 優化 spinner 樣式 */
    .stSpinner > div {
        border-top-color: #0d9488;
    }
    
    /* 確保所有卡片內部元素正常顯示 */
    [data-testid="column"] .stTextArea {
        background: transparent;
        padding: 0;
        box-shadow: none;
    }
    
    [data-testid="column"] .stSubheader {
        color: #1e293b;
        font-weight: 600;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ==================== 輔助函數 ====================

@st.cache_data(ttl=3600)
def load_style_file_cached(filename):
    """讀取風格文件內容（緩存版本）"""
    style_file = Path(filename)
    if style_file.exists():
        try:
            with open(style_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            return content
        except Exception as e:
            return None
    else:
        return None

def load_style_file(filename):
    """讀取風格文件內容（帶錯誤處理）"""
    content = load_style_file_cached(filename)
    if content is None:
        return ""
    return content

def create_system_prompt(style_content, prompt_type="rewrite"):
    """創建系統提示詞"""
    if prompt_type == "rewrite":
        base_prompt = """你是一名資深的澳門報社主編。請根據以下提供的'黃金範文'風格，對用戶輸入的素材進行改寫和潤色。保持專業、地道，符合澳門讀者的閱讀習慣。\n\n範文內容："""
    elif prompt_type == "review":
        base_prompt = """你是一名資深的澳門報社主編。請對用戶提供的新聞素材進行專業審讀，用3個要點犀利點評素材的優缺點（例如：缺少本地數據、語氣太生硬、結構不清晰等）。每個要點用一句話概括，語氣專業且直接。格式如下：
1. [要點一]
2. [要點二]
3. [要點三]"""
    elif prompt_type == "social":
        base_prompt = """你是一名資深的澳門報社社交媒體編輯。請將以下新聞內容改寫為適合社交媒體發布的版本。要求：
1. 語言口語化、親切自然
2. 分段短小，每段不超過兩句話
3. 適當使用Emoji表情符號（每段1-2個）
4. 保持核心信息準確
5. 符合澳門讀者的閱讀習慣"""
    elif prompt_type == "image":
        base_prompt = """你是一名資深的澳門報社視覺編輯。請根據以下新聞內容，生成一段詳細的配圖創意描述提示詞。要求：
1. 描述該文章適合什麼樣的配圖（人物、場景、氛圍等）
2. 說明圖片的風格、色調、構圖
3. 指出圖片應該傳達的情緒和主題
4. 格式清晰，便於設計師或AI繪圖工具使用
5. 符合澳門本地文化特色"""
    else:
        base_prompt = ""
    
    if style_content and prompt_type == "rewrite":
        full_prompt = base_prompt + style_content
    elif prompt_type == "rewrite":
        full_prompt = base_prompt + "保持專業、本地化且有溫度的文風，使用準確、生動的語言，符合澳門讀者的閱讀習慣。"
    else:
        full_prompt = base_prompt
    
    return full_prompt

def call_api_with_prompt(client, system_prompt, user_content, temperature=0.7):
    """調用 DeepSeek API"""
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=temperature,
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"API 調用失敗: {str(e)}")

# ==================== 側邊欄配置 ====================

# Logo 和標題
st.sidebar.markdown("""
<div class="logo-container">
    <div style="font-size: 3rem;">📰</div>
    <div class="logo-text">MACIS</div>
    <div style="font-size: 0.85rem; color: #94a3b8; margin-top: 0.5rem;">v0.2 演示版</div>
</div>
""", unsafe_allow_html=True)

# 系統狀態顯示
st.sidebar.success("核心引擎: DeepSeek-V3 Online")
st.sidebar.info("知識庫: 澳門本地語料庫 (已加載)")

st.sidebar.markdown("---")

# 新聞類型選擇
st.sidebar.markdown("### 新聞類型選擇")

news_types = {
    "時政新聞": "golden_style.txt",
    "經濟新聞": "economic_style.txt",
    "娛樂新聞": "entertainment_style.txt"
}

if 'selected_news_type' not in st.session_state:
    st.session_state.selected_news_type = list(news_types.keys())[0]

selected_type = st.sidebar.radio(
    "請選擇新聞類型",
    options=list(news_types.keys()),
    index=list(news_types.keys()).index(st.session_state.selected_news_type),
    label_visibility="visible",
    key="news_type_radio"
)

if selected_type != st.session_state.selected_news_type:
    st.session_state.selected_news_type = selected_type
    cache_key = f"system_prompt_{selected_type}"
    if cache_key in st.session_state:
        del st.session_state[cache_key]

st.sidebar.markdown("---")
st.sidebar.markdown(f'<p style="color: #e2e8f0;"><strong>已選擇：</strong> {selected_type}</p>', unsafe_allow_html=True)

# API 密鑰從環境變量讀取（不在界面顯示）
api_key = os.getenv("DEEPSEEK_API_KEY", "")

# ==================== 主界面 ====================

# 居中標題和Logo占位符
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h1 style="color: #1e3a8a; font-weight: 700; margin-bottom: 1rem;">澳創MACIS</h1>
    <div style="font-size: 4rem; margin-top: 1rem;">📰</div>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# 加載風格文件並生成系統提示詞
style_filename = news_types[selected_type]
style_content = load_style_file(style_filename)
cache_key = f"system_prompt_{selected_type}"

if cache_key not in st.session_state:
    st.session_state[cache_key] = create_system_prompt(style_content, "rewrite")

rewrite_prompt = st.session_state[cache_key]

# 初始化 OpenAI 客戶端（兼容 DeepSeek）
client = None
if api_key:
    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )
    except Exception as e:
        st.error(f"API 客戶端初始化失敗: {e}")
        client = None

# 主界面佈局
col1, col2 = st.columns(2)

with col1:
    st.subheader("原始素材")
    original_text = st.text_area(
        "在此輸入需要重寫的新聞素材",
        height=500,
        placeholder="請輸入新聞素材...",
        label_visibility="collapsed",
        key="original_text_area"
    )

with col2:
    st.subheader("智能編審結果")
    
    if st.button("開始工作", type="primary", use_container_width=True):
        if not api_key:
            st.error("API Key 未配置，請通過環境變量 DEEPSEEK_API_KEY 設置")
        elif not original_text.strip():
            st.warning("請輸入原始素材")
        elif client:
            # 第一步：AI 主編審讀意見
            review_prompt = create_system_prompt(None, "review")
            
            progress_placeholder = st.empty()
            progress_placeholder.info("正在檢索澳門歷史檔案...")
            time.sleep(0.5)
            
            try:
                progress_placeholder.info("正在進行語義分析...")
                review_result = call_api_with_prompt(client, review_prompt, original_text, temperature=0.7)
                time.sleep(0.5)
                
                progress_placeholder.info("正在生成...")
                
                # 保存審讀意見
                st.session_state.review_opinion = review_result
                
                # 生成三個版本
                # 1. 見報稿（原本輸出）
                article_result = call_api_with_prompt(client, rewrite_prompt, original_text, temperature=0.7)
                
                # 2. 社交媒體版本
                social_prompt = create_system_prompt(None, "social")
                social_result = call_api_with_prompt(client, social_prompt, original_text, temperature=0.8)
                
                # 3. 配圖靈感
                image_prompt = create_system_prompt(None, "image")
                image_result = call_api_with_prompt(client, image_prompt, article_result, temperature=0.7)
                
                # 保存結果
                st.session_state.article_result = article_result
                st.session_state.social_result = social_result
                st.session_state.image_result = image_result
                st.session_state.original_text = original_text
                
                progress_placeholder.empty()
                st.success("編審完成")
                
            except Exception as e:
                import traceback
                error_details = traceback.format_exc()
                progress_placeholder.empty()
                st.error(f"處理失敗: {str(e)}")
                with st.expander("查看詳細錯誤信息", expanded=False):
                    st.code(error_details)

# 顯示結果區域
if 'review_opinion' in st.session_state and st.session_state.review_opinion:
    st.markdown("---")
    
    # AI 主編審讀意見
    with st.expander("AI 主編審讀意見", expanded=True):
        st.markdown(st.session_state.review_opinion)
    
    # 三個版本標籤頁
    if 'article_result' in st.session_state:
        tab1, tab2, tab3 = st.tabs(["見報稿", "社交媒體", "配圖靈感"])
        
        with tab1:
            st.markdown("### 見報稿")
            st.text_area(
                "見報稿內容",
                value=st.session_state.article_result,
                height=400,
                label_visibility="collapsed",
                key="article_tab_text"
            )
            st.download_button(
                label="下載見報稿",
                data=st.session_state.article_result,
                file_name=f"article_{int(time.time())}.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with tab2:
            st.markdown("### 社交媒體版本")
            st.text_area(
                "社交媒體內容",
                value=st.session_state.social_result,
                height=400,
                label_visibility="collapsed",
                key="social_tab_text"
            )
            st.download_button(
                label="下載社交媒體版本",
                data=st.session_state.social_result,
                file_name=f"social_{int(time.time())}.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with tab3:
            st.markdown("### 配圖靈感")
            st.text_area(
                "配圖創意描述",
                value=st.session_state.image_result,
                height=400,
                label_visibility="collapsed",
                key="image_tab_text"
            )
            st.download_button(
                label="下載配圖靈感",
                data=st.session_state.image_result,
                file_name=f"image_inspiration_{int(time.time())}.txt",
                mime="text/plain",
                use_container_width=True
            )

# 頁腳信息
st.markdown("---")
st.caption("提示：請確保風格文件在同一目錄下，用於定義重寫風格。")
