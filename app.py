import streamlit as st
import config
import auth
import ui
import ai_judge
from datetime import datetime # 引入時間模組

# 1. 設定頁面
config.setup_page()

# --- 初始化歷史紀錄 (若不存在則建立空列表) ---
if "history" not in st.session_state:
    st.session_state.history = []

# 2. 顯示側邊欄 (接收 3 個變數)
api_key, judge_style_name, model_name = auth.render_sidebar()

# 3. 顯示主標題
ui.render_header(judge_style_name)

# 4. 顯示輸入框
item_a, item_b = ui.render_inputs()

# 5. 按鈕邏輯
if ui.render_judge_button():
    if not api_key:
        ui.show_error("❌ 錯誤：未偵測到 API Key，請檢查 config.py 設定！")
    elif not item_a or not item_b:
        ui.show_warning("📄 請提供兩位選手（商品）的資訊，法官才能判決。")
    else:
        try:
            # 顯示載入動畫
            with st.spinner(f"👩‍⚖️ {judge_style_name} 正在使用 {model_name} 審閱卷宗..."):
                
                # 取得 Prompt
                system_prompt = config.JUDGE_STYLES[judge_style_name]
                
                # 呼叫 AI
                result = ai_judge.get_verdict(api_key, model_name, item_a, item_b, system_prompt)
                
                # --- 儲存到歷史紀錄 ---
                new_record = {
                    "a": item_a,
                    "b": item_b,
                    "result": result,
                    "style": judge_style_name,
                    "model": model_name,
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                # 將新紀錄插入到列表最前面 (最新的在最上面)
                st.session_state.history.insert(0, new_record)
                                # 顯示本次結果
                ui.show_result(result)
                
        except Exception as e:
            ui.show_error(f"⚠️ 發生錯誤：{str(e)}")

# --- 6. 顯示歷史紀錄區塊 ---
# 讀取 auth.py 中設定的 toggle 狀態 (key="show_history")
if st.session_state.get("show_history", False):
    ui.show_history_panel(st.session_state.history)