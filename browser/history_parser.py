import sqlite3
from utils.time_converter import ChromeTimeConverter
from utils.url_utils import URLUtils

class HistoryParser:

    def __init__(self, database_path):
        self.database_path = database_path

    def get_history(self):

        conn = sqlite3.connect(self.database_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                url,
                title,
                visit_count,
                typed_count,
                last_visit_time
            FROM urls
            ORDER BY last_visit_time DESC
            LIMIT 100;
        """)

        rows = cursor.fetchall()

        conn.close()

        history = []

        for row in rows:

            history.append({
                "domain": URLUtils.get_domain(row[0]),
                "url": row[0],
                "title": row[1],
                "visit_count": row[2],
                "typed_count": row[3],
                "last_visit_time": ChromeTimeConverter.chrome_time_to_datetime(row[4])
            })

        return history