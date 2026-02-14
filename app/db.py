import sqlite3
from .config import SQLITE_PATH


class DB:
    def __init__(self, path=SQLITE_PATH):
        self.path = path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.path)

    def _init_db(self):
        """
        初始化資料庫結構。
        
        若 measurements 資料表不存在，則自動建立，
        用於儲存微藻培養環境之感測量測資料，
        包含時間戳記、溫度、濕度與 pH 數值。
        """
        with self._connect() as conn:
            conn.execute("""
            CREATE TABLE IF NOT EXISTS measurements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                
                temperature REAL,
                humidity REAL,
                ph REAL,
                do REAL
            )
            """)

    def insert_measurement(self, temperature: float, humidity: float, ph: float, do: float):
        """
        新增一筆微藻培養感測資料至資料庫。

        會將溫度、濕度與 pH 數值連同系統自動產生的時間戳記
        一起寫入 SQLite 的 measurements 資料表中。

        參數：
            temperature (float)：培養環境溫度，單位為攝氏度（°C）。
            humidity (float)：環境相對濕度，單位為百分比（%）。
            ph (float)：培養液酸鹼值（pH）。
            do (float)：水中的氧氣濃度。

        回傳：
            None
        """
        with self._connect() as conn:
            conn.execute("""
                INSERT INTO measurements (temperature, humidity, ph, do)
                VALUES (?, ?, ?, ?)
            """, (temperature, humidity, ph, do))
    
    def get_all_measurements(self):
        """
        取得資料庫中所有感測資料，並依時間由舊到新排序。

        適用：
            - 匯出完整資料
            - 畫整段時間序列圖
            - 全量分析

        回傳：
            list[tuple]：每筆資料為
                (id, timestamp, temperature, humidity, ph, do)
        """
        with self._connect() as conn:
            cursor = conn.execute("""
                SELECT id, timestamp, temperature, humidity, ph, do
                FROM measurements
                ORDER BY timestamp ASC
            """)
            return cursor.fetchall()
        
    def get_measurements_between(self, start_time: str, end_time: str):
        """
        依指定時間區間查詢感測資料，並依時間由舊到新排序。

        參數：
            start_time (str)：起始時間，建議格式 'YYYY-MM-DD HH:MM:SS'
            end_time (str)：結束時間，建議格式 'YYYY-MM-DD HH:MM:SS'

        回傳：
            list[tuple]：每筆資料為
                (id, timestamp, temperature, humidity, ph, do)
        """
        with self._connect() as conn:
            cursor = conn.execute("""
                SELECT id, timestamp, temperature, humidity, ph, do
                FROM measurements
                WHERE timestamp BETWEEN ? AND ?
                ORDER BY timestamp ASC
            """, (start_time, end_time))
            return cursor.fetchall()


