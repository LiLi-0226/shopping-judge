import streamlit as st
import config

def render_sidebar():
    """
    渲染側邊欄
    回傳: (api_key, selected_style_name, selected_model)
    """
    api_key = config.API_KEY
    
    with st.sidebar:
        st.header("⚙️ 設定面板")
        
        if api_key:
            st.success("✅ API Key 已載入 (免輸入模式)")
        else:
            st.error("❌ 未偵測到 API Key，請檢查 config.py")
            
        st.divider()
        
        st.header("🤖 模型選擇")
        # 這裡會預設抓到 config.AVAILABLE_MODELS 的第一個 (即 gemini-3)
        selected_model = st.selectbox(
            "選擇 AI 版本：",
            config.AVAILABLE_MODELS,
            index=0 
        )
        
        st.divider()
        
        st.header("🎭 判官性格")
        style_options = list(config.JUDGE_STYLES.keys())
        selected_style = st.selectbox(
            "選擇法官風格：",
            style_options
        )
        
        st.divider()
        
        # --- 新增：歷史紀錄控制區 ---
        st.header("📜 檔案室")
        # 使用 toggle 開關，key="show_history" 會自動存入 session_state
        st.toggle("顯示歷史判決紀錄", value=False, key="show_history")
        
        # 清空按鈕
        if st.button("🗑️ 清空所有紀錄"):
            st.session_state.history = []
            st.rerun() # 重新整理頁面
            
        st.markdown("---")
        
    return api_key, selected_style, selected_model