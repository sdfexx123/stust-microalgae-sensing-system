from app.db import DB
from web.server import app
from app.config import ensure_dirs

def main():
    ensure_dirs() 
    app.run(host="0.0.0.0", port=5000, debug=True)
    db = DB()

    # 先手動塞一筆，確認寫入正常（之後改成你的感測值）
    temperature = 25.3
    humidity = 61.2
    ph = 7.25

    db.insert_measurement(temperature, humidity, ph)
    print("✅ 已寫入一筆資料")


if __name__ == "__main__":
    main()