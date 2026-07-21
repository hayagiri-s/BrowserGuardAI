import os
import glob


class BrowserDetector:

    def __init__(self):
        self.browsers = {}

    def detect(self):

        local = os.getenv("LOCALAPPDATA")
        roaming = os.getenv("APPDATA")

        chrome = os.path.join(
            local,
            "Google",
            "Chrome",
            "User Data",
            "Default",
            "History"
        )

        edge = os.path.join(
            local,
            "Microsoft",
            "Edge",
            "User Data",
            "Default",
            "History"
        )

        brave = os.path.join(
            local,
            "BraveSoftware",
            "Brave-Browser",
            "User Data",
            "Default",
            "History"
        )

        firefox_profiles = glob.glob(
            os.path.join(
                roaming,
                "Mozilla",
                "Firefox",
                "Profiles",
                "*"
            )
        )

        firefox = None

        for profile in firefox_profiles:
            db = os.path.join(profile, "places.sqlite")
            if os.path.exists(db):
                firefox = db
                break

        self.browsers = {
            "Chrome": chrome if os.path.exists(chrome) else None,
            "Edge": edge if os.path.exists(edge) else None,
            "Brave": brave if os.path.exists(brave) else None,
            "Firefox": firefox
        }

        return self.browsers