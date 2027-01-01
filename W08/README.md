# W08｜API＋Pandas＋Visualization

## 1. 作品簡介與執行結果
- **本週目標**：使用Python、Requests、Pandas與Matplotlib向Open-Meteo API取得未來48小時逐時天氣預報，轉換為DataFrame進行統計運算，並繪製溫度與降雨機率變化折線圖[source: 135]
- **執行畫面 / 圖表 / 網頁連結**：
<img width="1100" height="500" alt="Figure_1" src="https://github.com/user-attachments/assets/ebe220ac-569a-4564-afd9-00e7ff64975a" />
<img width="1100" height="500" alt="Figure_2" src="https://github.com/user-attachments/assets/9fca0eee-09cc-485d-9334-3f8d303ff8ec" />

## 2. 本週核心觀察與 Challenge
- **我的數據觀察 / 測試結果**：
  - 透過溫度折線圖可以明顯看出日夜溫差規律，氣溫通常在清晨降至最低，並於午後13:00～15:00達到全天最高峰
  - 改抓澎湖座標並加入風速資料後，發現海島風速數值明顯偏高，且單看平均降雨機率無法得知何時會下雨，必須搭配降雨機率折線圖找出峰值時段（注意：API資料為動態預報，不代表實際已發生的觀測紀錄[source: 120, 132]

- **Challenge 挑戰紀錄**：
  - [x] 本週專注完成基礎功能
  - [x] 已完成進階挑戰：修改API經緯度座標為澎湖（23.57, 119.58）觀察不同地點氣候（Challenge 1），並在 `hourly` 參數加入 `wind_speed_10m` 計算平均風速與最高風速輸出於終端機（Challenge 2）[source: 123, 124]

## 3. 遇到的問題與解決方式
- **卡關點**：Matplotlib圖表標題若輸入中文會變成方框亂碼，且X軸48小時的時間標籤擠在一起嚴重重疊，同時第一張圖彈出時程式會暫停等待[source: 131, 134]。
- **怎麼解決的**：圖表標題與座標軸統一改用英文標示，並加上 `plt.xticks(rotation=45)` 與 `plt.tight_layout()` 解決文字重疊[source: 131]；觀察完第一張溫度圖並關閉視窗後，程式就會自動彈出第二張降雨機率圖[source: 134]

## 4. 本週反思（Reflection）
1. **回顧W07取得的API回傳資料（通常是JSON格式），到了W08是透過什麼機制被轉換成容易閱讀的二維表格？**
   透過 `response.json()` 解析出包含多個等長陣列（List）的字典 `data["hourly"]`，再傳入 `pd.DataFrame()`，Pandas會自動將字典的Key轉為欄位名稱並將同索引位置的值垂直對齊成二維表格[source: 105]
2. **Pandas DataFrame這種結構化的資料型態，對後續的資料分析與處理提供了什麼具體的幫助？**
   不用再自己寫雙重迴圈逐筆比對陣列索引，只要透過欄位名稱就能直接呼叫 `.mean()`、`.max()`、`.min()` 等內建函式快速算出統計摘要，也能直接交給Matplotlib繪製時間序列圖表[source: 103, 108, 109]
