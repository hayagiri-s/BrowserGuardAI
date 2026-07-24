import sqlite3
import pandas as pd
import os

class DownloadScanner:

    def __init__(self, database_path):

        self.database_path = database_path

    # -----------------------------------
    # Convert Chrome Timestamp
    # -----------------------------------

    @staticmethod
    def chrome_time_to_datetime(chrome_time):

        if chrome_time == 0:
            return ""

        return (
            pd.Timestamp("1601-01-01")
            + pd.to_timedelta(chrome_time, unit="us")
        ).strftime("%d-%b-%Y %H:%M:%S")

    # -----------------------------------
    # Download State
    # -----------------------------------

    @staticmethod
    def get_state(state):

        states = {
            0: "In Progress",
            1: "Completed",
            2: "Cancelled",
            3: "Interrupted"
        }

        return states.get(state, "Unknown")

    # -----------------------------------
    # Danger Type
    # -----------------------------------

    @staticmethod
    def get_danger_type(danger):

        danger_types = {
            0: "Safe",
            1: "Dangerous",
            2: "Malicious",
            3: "Uncommon",
            4: "Potentially Unsafe"
        }

        return danger_types.get(danger, "Unknown")

    # -----------------------------------
    # Read Downloads
    # -----------------------------------

    def get_downloads(self):

        conn = sqlite3.connect(self.database_path)

        query = """
        SELECT
            current_path,
            target_path,
            tab_url,
            start_time,
            received_bytes,
            total_bytes,
            state,
            danger_type
        FROM downloads
        ORDER BY start_time DESC
        """

        try:

            df = pd.read_sql_query(query, conn)

        except Exception:

            conn.close()

            return pd.DataFrame()

        conn.close()

        if df.empty:
            return df

        # Convert timestamps
        df["start_time"] = df["start_time"].apply(
            self.chrome_time_to_datetime
        )

        # Convert enums
        df["state"] = df["state"].apply(
            self.get_state
        )

        df["danger_type"] = df["danger_type"].apply(
            self.get_danger_type
        )

        # Convert Bytes → KB
        df["received_kb"] = (
            df["received_bytes"] / 1024
        ).round(2)

        df["total_kb"] = (
            df["total_bytes"] / 1024
        ).round(2)

        df.rename(
            columns={
                "current_path": "Current Path",
                "target_path": "Target Path",
                "tab_url": "Source URL",
                "start_time": "Downloaded At",
                "state": "Status",
                "danger_type": "Danger",
                "received_kb": "Received (KB)",
                "total_kb": "Total Size (KB)"
            },
            inplace=True
        )
        # Extract File Name
        df["File Name"] = df["Target Path"].apply(
            lambda x: os.path.basename(x) if x else "Unknown"
        )

        return df[
            [
                "File Name",
                "Downloaded At",
                "Source URL",
                "Status",
                "Danger",
                "Received (KB)",
                "Total Size (KB)"
            ]
        ]