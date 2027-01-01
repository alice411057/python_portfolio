import requests
import pandas as pd
import matplotlib.pyplot as plt

# 1. 設定 Open-Meteo API
url = "https://api.open-meteo.com/v1/forecast"
params = {
    # [Challenge 1] 修改查詢地點為澎湖馬公（原台北為 25.03, 121.56）
    "latitude": 23.57,
    "longitude": 119.58,
    # [Challenge 2] 在 hourly 加入 wind_speed_10m（10公尺風速）
    "hourly": "temperature_2m,precipitation_probability,wind_speed_10m",
    "forecast_days": 2,
    "timezone": "Asia/Taipei"
}

# 發送 API Request
response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
data = response.json()

# 2. 將 hourly 資料整理成 DataFrame 與時間格式化
df = pd.DataFrame(data["hourly"])
df["time"] = pd.to_datetime(df["time"])

# 顯示資料基本資訊
print("=" * 50)
print("Mini Weather Dashboard (Penghu)")
print("=" * 50)
print("資料筆數：", len(df))
print("資料形狀：", df.shape)
print("資料欄位：", list(df.columns))
print("\n前五筆資料：")
print(df.head())

# 3. 計算溫度、降雨機率與風速統計摘要
temperature_mean = df["temperature_2m"].mean()
temperature_max = df["temperature_2m"].max()
temperature_min = df["temperature_2m"].min()

rain_probability_mean = df["precipitation_probability"].mean()
rain_probability_max = df["precipitation_probability"].max()

# [Challenge 2] 計算平均風速與最高風速
wind_speed_mean = df["wind_speed_10m"].mean()
wind_speed_max = df["wind_speed_10m"].max()

# 顯示統計摘要
print("\n=== Weather Summary ===")
print(f"資料筆數：{len(df)}")
print(f"平均溫度：{temperature_mean:.1f} °C")
print(f"最高溫度：{temperature_max:.1f} °C")
print(f"最低溫度：{temperature_min:.1f} °C")
print(f"平均降雨機率：{rain_probability_mean:.1f} %")
print(f"最高降雨機率：{rain_probability_max:.1f} %")
print(f"平均風速：{wind_speed_mean:.1f} km/h")
print(f"最高風速：{wind_speed_max:.1f} km/h")
print("=" * 50)

# 4. 繪製溫度變化折線圖
plt.figure(figsize=(11, 5))
plt.plot(df["time"], df["temperature_2m"], marker="o", label="Temperature")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Hourly Temperature Forecast (Penghu)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

# 5. 繪製降雨機率變化折線圖
plt.figure(figsize=(11, 5))
plt.plot(df["time"], df["precipitation_probability"], marker="o", label="Precipitation Probability")
plt.xlabel("Time")
plt.ylabel("Probability (%)")
plt.title("Hourly Precipitation Probability (Penghu)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
