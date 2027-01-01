# W09｜Streamlit

## 1. 作品簡介與執行結果
- **本週目標**：使用Python與Streamlit製作第一個網頁應用程式「我的學習名片」，透過網頁文字輸入框、按鈕與條件判斷，讓使用者在瀏覽器輸入資料後即時生成個人名片
- **執行畫面 / 圖表 / 網頁連結**：
<img width="1904" height="1074" alt="image" src="https://github.com/user-attachments/assets/a237dec6-5fdf-46d6-8a34-02b8cefa1bd3" />

## 2. 本週核心觀察與 Challenge
- **我的數據觀察 / 測試結果**：
  - 完整輸入「姓名」與「感興趣的資訊主題」並點擊按鈕後，畫面會顯示綠色成功提示、個人學習名片內容與氣球彩蛋特效
  - 若任一欄位留白或只輸入空白鍵就點擊按鈕，程式會透過 `strip()` 與 `if/else` 判斷並顯示黃色警告訊息提醒補填

- **Challenge 挑戰紀錄**：
  - [x] 本週專注完成基礎功能
  - [x] 已完成進階挑戰：完成4個任務，包含增加個人學習目標文字（Task 01）、在欄位標籤加上 `*` 提示必填（Task 02）、優化個人介紹標題與文案（Task 03），以及在建立成功時加入 `st.balloons()` 氣球彩蛋特效（Task 04）。

## 3. 遇到的問題與解決方式
- **卡關點**：修改程式碼後瀏覽器畫面沒有自動更新，以及在終端機直接輸入 `streamlit run app.py` 時出現找不到指令的錯誤
- **怎麼解決的**：確認 VS Code 按下 `Ctrl + S` 儲存檔案並在網頁右上角點選「Always rerun」啟用自動更新；啟動指令則改用 `python -m streamlit run app.py` 成功運行

## 4. 本週反思（Reflection）
1. **Streamlit 解決了傳統Python程式的什麼問題？**
   傳統Python程式只能在終端機（黑底白字）執行與輸入資料，一般人很難直接使用；Streamlit能用純Python語法快速將程式轉換為網頁介面，讓不會寫程式的人也能透過瀏覽器輕鬆操作
2. **st.text_input() 與input()有什麼不同？**
   `input()` 是在終端機等待使用者打字並按Enter才繼續執行；`st.text_input()` 則是在網頁上建立互動式文字輸入框，使用者輸入內容後會即時回傳給Python變數並觸發畫面重新執行更新
