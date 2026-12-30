# W12｜App Prototype

## 1. 作品簡介與執行結果
- **本週目標**：使用Streamlit製作應用程式原型，整合「學習概況」、「個別學生查詢」與「使用說明」三個功能，讓使用者能透過明確的操作流程完成特定學生表現查詢並獲得即時回饋
- **執行畫面 / 圖表 / 網頁連結**：
<img width="1911" height="1074" alt="image" src="https://github.com/user-attachments/assets/7456b5af-5bc2-46b8-b717-5c1eb125ada3" />
<img width="1911" height="1074" alt="image" src="https://github.com/user-attachments/assets/95da9906-4bfa-4f76-9c9b-4101f3689903" />

## 2. 本週核心觀察與 Challenge
- **我的數據觀察 / 測試結果**：
  - 12 筆模擬資料分布於 2 個班級，全班各科平均以國文（78.5 分）最高，其次為英文（75.8 分）與數學（72.6 分）
- **Challenge 挑戰紀錄**：
  - [x] 本週專注完成基礎功能
  - [x] 已完成進階挑戰：在「個別學生查詢」中加入三科平均是否達 80 分的學習摘要提示（Challenge 1），並新增科目下拉選單與字典對應，顯示單科成績及是否達到 60 分的及格判斷（Challenge 2）

## 3. 遇到的問題與解決方式
- **卡關點**：切換左側選單時，右邊畫面沒有跟著改變
- **怎麼解決的**：確認 st.sidebar.radio() 的選項文字與 if / elif 判斷的字串完全一致後，就能正常切換分頁

## 4. 本週反思（Reflection）
1. Target User：提供給「導師」使用，方便掌握班級整體與個別學生的學習表現
2. Core Task：讓導師能透過選單導覽，快速選定特定學生並查詢其班級、三科平均及各科成績明細
