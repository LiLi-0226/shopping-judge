import google.generativeai as genai

def get_verdict(api_key, model_name, product_a, product_b, system_instruction):
    """
    接收商品資訊與人格指令，呼叫 Gemini。
    """
    # 1. 設定 API
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name)

    # 2. 定義 Prompt
    # 我們將傳入的「性格描述」嵌入到 Prompt 的最上方
    prompt = f"""
    {system_instruction}
    
    請根據使用者提供的以下兩個商品資訊進行比較：
    【商品 A】：{product_a}
    【商品 B】：{product_b}
    
    請完成以下任務：
    1. **規格對決表**：製作一個 Markdown 表格，比較兩者的關鍵規格（價格、功能、優點、缺點）。
    2. **殘酷二選一**：請嚴格遵守你的「性格設定」，直接告訴使用者該買哪一個。
    3. **最終評價**：如果兩個都是垃圾，請發揮你的性格特色狠狠吐槽。
    
    請使用繁體中文回答。
    """

    # 3. 發送請求
    response = model.generate_content(prompt)
    return response.text