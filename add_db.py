from app.db import DB

db = DB()

# 先手動塞一筆，確認寫入正常（之後改成你的感測值）
temperature = 25.3
humidity = 61.2
ph = 7.25
do = 12.0

db.insert_measurement(temperature, humidity, ph, do)
print("✅ 已寫入一筆資料")

print(db.get_all_measurements())