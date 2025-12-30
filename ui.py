import streamlit as st

def render_header(current_style):
    """顯示標題，並顯示當前法官模式"""
    st.title("⚖️ 購物大判官 (The Shopping Judge)")
    st.markdown(f"### 🏛️ 當前值班法官：Running Mode - **{current_style}**")
    st.caption("猶豫不決？讓 AI 用最毒舌/理智的口吻幫你斬斷雜念。")

def render_inputs():
    """顯示左右兩欄輸入框，回傳 (商品A文字, 商品B文字)"""
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🥊 選手 A")
        product_a = st.text_area("商品 A 資訊", height=200, placeholder="貼上商品 A 的規格、價格或描述...", label_visibility="collapsed")

    with col2:
        st.markdown("### 🥊 選手 B")
        product_b = st.text_area("商品 B 資訊", height=200, placeholder="貼上商品 B 的規格、價格或描述...", label_visibility="collapsed")
    
    return product_a, product_b

def render_judge_button():
    return st.button("🔨 開庭判決！", type="primary")

def show_result(result_text):
    st.divider()
    st.markdown("## 📜 判決書")
    st.markdown(result_text)

def show_error(message):
    st.error(message)

def show_warning(message):
    st.warning(message)

# --- 新增功能：顯示歷史紀錄面板 ---
def show_history_panel(history_list):
    st.divider()
    st.markdown("## 🗄️ 歷史判決檔案室")
    st.caption("這裡存檔了你過去的查詢，方便你回顧與比較。")
    
    if not history_list:
        st.info("🕸️ 目前沒有歷史紀錄，趕快去審判幾個商品吧！")
        return

    # 倒序顯示，最新的紀錄在最上面
    for i, record in enumerate(history_list):
        # 標題：顯示案號與當時使用的模型
        title = f"案號 #{len(history_list)-i} | {record['time']} | {record['model']}"
        
        with st.expander(f"🕰️ {title}", expanded=False):
            st.markdown(f"**👨‍⚖️ 值班法官：{record['style']}**")
            
            # 顯示當時輸入的商品
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**🥊 選手 A**")
                st.info(record['a'])
            with c2:
                st.markdown("**🥊 選手 B**")
                st.info(record['b'])
            
            st.markdown("---")
            st.markdown("### 📝 當時判決結果")
            st.markdown(record['result'])