import streamlit as st

# [TASK 03] 調整網頁文字內容，使作品更像真正的個人介紹頁面
st.title("關於我 / About Me — 我的學習名片")
st.write("歡迎來到我的個人學習空間！這裡記錄了我的學習方向與目標。")

st.subheader("基本資料")
# [TASK 02] 加上星號 * 提醒使用者哪些欄位是必填資料
name = st.text_input("請輸入姓名 *")
interest = st.text_input("請輸入感興趣的資訊主題 *")

# 按鈕觸發與防呆驗證
if st.button("建立我的學習名片"):
    if name.strip() == "" or interest.strip() == "":
        st.warning("⚠️ 請完整輸入姓名與感興趣的資訊主題！")
    else:
        # [TASK 04] 成功建立名片時加入彩蛋小驚喜
        st.balloons()
        st.success("✅ 學習名片建立完成！")
        
        st.write("### 🪪 我的學習名片")
        st.write("姓名：", name)
        st.write("興趣主題：", interest)
        # [TASK 01] 網頁中增加一段個人學習目標文字
        st.write("我的目標：我正在學習 Python 與 Streamlit，希望未來能透過網頁應用程式解決生活中的實際問題！")
