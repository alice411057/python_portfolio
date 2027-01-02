# Part 1
import requests
 #Hisings park: 57.74677797571942, 11.916012401740666
url = "https://api.open-meteo.com/v1/forecast"
params = {
    # [Challenge 1] 修改查詢城市為澎湖（原台北為 25.03, 121.56）
    "latitude": 23.57,
    "longitude": 119.57,
    "current": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "apparent_temperature,"
        "wind_speed_10m,"
        "is_day,"          # [Challenge 2] 新增白天(1)/夜晚(0)欄位
        "pressure_msl"     # [Challenge 3] 從 JSON 結構發現並新增海平面氣壓欄位
    ),
    "timezone": "Asia/Taipei"
}

# 2. 發送 HTTP GET 請求並檢查狀態
response = requests.get(url, params=params, timeout=10)
response.raise_for_status()

# 3. 取得 JSON 並存入變數
data = response.json()
current = data["current"]

time = current["time"]
temperature = current["temperature_2m"]
humidity = current["relative_humidity_2m"]
apparent_temperature = current["apparent_temperature"]
wind_speed = current["wind_speed_10m"]
is_day = current["is_day"]
pressure = current["pressure_msl"]

# 4. Terminal 格式化顯示結果
print("=" * 40)
print("API Weather Explorer (Penghu)")
print("=" * 40)
print(f"資料時間：{time}")
print(f"目前溫度：{temperature} °C")
print(f"相對濕度：{humidity} %")
print(f"體感溫度：{apparent_temperature} °C")
print(f"風速：{wind_speed} km/h")
print(f"白天/夜晚：{'白天' if is_day == 1 else '夜晚'} ({is_day})")
print(f"海平面氣壓：{pressure} hPa")
print("=" * 40)