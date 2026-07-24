import os
import shutil



class HistoryExtractor:
    """
    Copies browser history databases into the temp folder
    without modifying the original evidence.
    """

    def __init__(self, temp_folder="temp"):
        self.temp_folder = temp_folder

        if not os.path.exists(self.temp_folder):
            os.makedirs(self.temp_folder)

    def copy_history(self, browser_name, history_path):

        # Check if the history database exists
        if history_path is None:
            raise FileNotFoundError(f"{browser_name} history file not found.")

        if not os.path.exists(history_path):
            raise FileNotFoundError(history_path)



        destination = os.path.join(
            self.temp_folder,
            f"{browser_name}_History.db"
        )
        # Remove previous copied database
        if os.path.exists(destination):
            os.remove(destination)

        # Copy original database
        shutil.copy2(history_path, destination)

        # Verify copy
        if not os.path.exists(destination):
            raise Exception("Failed to copy history database.")

        return destination