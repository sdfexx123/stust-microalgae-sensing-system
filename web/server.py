from flask import Flask, render_template, request, jsonify
from datetime import datetime, timedelta

from app.db import DB
from app.config import ensure_dirs

app = Flask(__name__, template_folder="templates")

# 先確保 data/database 目錄存在
ensure_dirs()

db = DB()

@app.get("/")
def home():
    return render_template("index.html", active_page="dashboard")

@app.get("/analysis")
def analysis():
    return render_template("analysis.html", active_page="analysis")

@app.get("/settings")
def settings():
    return render_template("settings.html", active_page="settings")

@app.get("/help")
def help_page():
    return render_template("help.html", active_page="help")



def _rows_to_items(rows):
    # rows: [(id, timestamp, temperature, humidity, ph, do), ...]
    items = []
    for (rid, ts, t, h, ph, do) in rows:
        items.append({
            "id": rid,
            "timestamp": str(ts),     # SQLite DATETIME 通常會是字串
            "temperature": t,
            "humidity": h,
            "ph": ph,
            "do": do,
        })
    return items


@app.get("/api/measurements/day")
def api_measurements_day():
    """
    GET /api/measurements/day?date=YYYY-MM-DD
    回傳當天 00:00:00 ~ 23:59:59 的資料
    """
    date_str = request.args.get("date", "").strip()
    if not date_str:
        return jsonify({"ok": False, "error": "missing date, use ?date=YYYY-MM-DD"}), 400

    # 驗證日期格式
    try:
        d0 = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return jsonify({"ok": False, "error": "invalid date format, use YYYY-MM-DD"}), 400

    start = d0.strftime("%Y-%m-%d 00:00:00")
    end   = (d0 + timedelta(days=1) - timedelta(seconds=1)).strftime("%Y-%m-%d %H:%M:%S")
    rows = db.get_measurements_between(start, end)

    return jsonify({
        "ok": True,
        "date": date_str,
        "start": start,
        "end": end,
        "count": len(rows),
        "items": _rows_to_items(rows),
    })


# （可選）給你日後做自選區間更方便
@app.get("/api/measurements/range")
def api_measurements_range():
    """
    GET /api/measurements/range?start=YYYY-MM-DD%20HH:MM:SS&end=YYYY-MM-DD%20HH:MM:SS
    """
    start = request.args.get("start", "").strip()
    end   = request.args.get("end", "").strip()
    if not start or not end:
        return jsonify({"ok": False, "error": "missing start/end"}), 400

    # 簡單驗證（避免亂字串）
    try:
        datetime.strptime(start, "%Y-%m-%d %H:%M:%S")
        datetime.strptime(end, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return jsonify({"ok": False, "error": "invalid datetime format, use YYYY-MM-DD HH:MM:SS"}), 400

    rows = db.get_measurements_between(start, end)
    return jsonify({
        "ok": True,
        "start": start,
        "end": end,
        "count": len(rows),
        "items": _rows_to_items(rows),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
