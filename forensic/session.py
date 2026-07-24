import pandas as pd


class SessionReconstructor:

    def __init__(self, history, gap_minutes=30):

        self.df = pd.DataFrame(history)

        self.gap = gap_minutes

        if not self.df.empty:

            self.df["last_visit_time"] = pd.to_datetime(
                self.df["last_visit_time"]
            )

            self.df = self.df.sort_values(
                by="last_visit_time"
            )

    # ----------------------------------
    # Assign Session Numbers
    # ----------------------------------

    def reconstruct(self):

        if self.df.empty:
            return pd.DataFrame()

        sessions = []

        session_id = 1

        previous_time = None

        for _, row in self.df.iterrows():

            current_time = row["last_visit_time"]

            if previous_time is not None:

                difference = (
                    current_time - previous_time
                ).total_seconds() / 60

                if difference > self.gap:
                    session_id += 1

            sessions.append(session_id)

            previous_time = current_time

        result = self.df.copy()

        result["Session"] = sessions

        return result

    # ----------------------------------
    # Session Summary
    # ----------------------------------

    def get_session_summary(self):

        session_df = self.reconstruct()

        if session_df.empty:
            return pd.DataFrame()

        summary = []

        for session_id, group in session_df.groupby("Session"):

            start_time = group["last_visit_time"].min()

            end_time = group["last_visit_time"].max()

            duration = (
                end_time - start_time
            ).total_seconds() / 60

            summary.append({

                "Session": session_id,

                "Start Time": start_time,

                "End Time": end_time,

                "Duration (min)": round(duration, 2),

                "Pages Visited": len(group),

                "Unique Domains": group["domain"].nunique(),

                "First Website": group.iloc[0]["domain"],

                "Last Website": group.iloc[-1]["domain"]

            })

        return pd.DataFrame(summary)