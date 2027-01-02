# W07｜API

## 1. 作品簡介與執行結果
- **本週目標**：使用Python的 `requests` 套件向Open-Meteo Forecast API發送HTTP GET請求，解析回傳的JSON格式資料，並在終端機格式化印出指定城市的即時天氣資訊
- **執行畫面 / 圖表 / 網頁連結**：
<img width="373" height="217" alt="image" src="https://github.com/user-attachments/assets/046484c4-ee82-4105-b4db-560ce7b2411f" />

## 2. 本週核心觀察與 Challenge
- **我的數據觀察 / 測試結果**：
  - 將座標改為澎湖（23.57, 119.57）後，成功取得即時天氣數據，發現海島風速數值明顯較高，且體感溫度會隨風速與濕度與實際氣溫產生落差
  - 透過 `is_day` 回傳值（`1` 為白天、`0` 為夜晚）與 `pressure_msl` 氣壓數值，能更完整掌握當地即時氣候狀態

- **Challenge 挑戰紀錄**：
  - [x] 本週專注完成基礎功能
  - [x] 已完成進階挑戰：修改經緯度參數查詢澎湖天氣（Challenge 1），在API參數新增 `is_day` 判斷白天或夜晚（Challenge 2），並透過閱讀完整 JSON 結構新增 `pressure_msl` 海平面氣壓欄位輸出（Challenge 3）

## 3. 遇到的問題與解決方式
- **卡關點**：一開始連線時API網址漏掉 `api.` 前綴導致回傳網頁HTML而非JSON，引發 `JSONDecodeError`；另外若 `current` 欄位拼錯字（如大小寫或底線錯誤）也會出現 `KeyError`
- **怎麼解決的**：確認API端點網址與 `params` 參數拼字完全正確，並先印出 `data["current"]` 的鍵值核對欄位名稱，再進行字典取值與格式化輸出

## 4. 本週反思（Reflection）
1. **資料來源與處理機制（以前：資料 → Python，今天：＿＿ → Python？）**
   今天是「**API（網路即時資料 / JSON） → Python**」，不再依賴事先下載好的靜態CSV檔案，而是讓程式主動連線取得即時更新的外部資料
2. **JSON轉換與資料結構（API回傳的JSON，經由 `response.json()` 後會轉換成Python的 ＿＿ 資料結構？）**
   會轉換成Python的 **Dictionary（字典）** 資料結構（包含巢狀字典如 `data["current"]`），讓我們能直接透過Key名稱精準提取所需的天氣數值
