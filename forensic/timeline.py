import pandas as pd


class Timeline:

    def __init__(self, history):

        self.df = pd.DataFrame(history)

        if not self.df.empty:
            self.df["last_visit_time"] = pd.to_datetime(
                self.df["last_visit_time"]
            )

            self.df = self.df.sort_values(
                by="last_visit_time"
            )

    # -----------------------------------
    # Complete Chronological Timeline
    # -----------------------------------

    def get_events(self):

        if self.df.empty:
            return pd.DataFrame()

        return self.df[
            [
                "last_visit_time",
                "domain",
                "title",
                "url"
            ]
        ]

    # -----------------------------------
    # Visits Per Day
    # -----------------------------------

    def daily_activity(self):

        if self.df.empty:
            return pd.DataFrame()

        temp = self.df.copy()

        temp["Date"] = temp["last_visit_time"].dt.date

        return (
            temp.groupby("Date")
            .size()
            .reset_index(name="Visits")
        )

    # -----------------------------------
    # Visits Per Hour
    # -----------------------------------

    def hourly_activity(self):

        if self.df.empty:
            return pd.DataFrame()

        temp = self.df.copy()

        temp["Hour"] = temp["last_visit_time"].dt.hour

        return (
            temp.groupby("Hour")
            .size()
            .reset_index(name="Visits")
        )

    # -----------------------------------
    # First Visit
    # -----------------------------------

    def first_visit(self):

        if self.df.empty:
            return None

        return self.df.iloc[0]

    # -----------------------------------
    # Last Visit
    # -----------------------------------

    def last_visit(self):

        if self.df.empty:
            return None

        return self.df.iloc[-1]