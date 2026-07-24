from ai.gemini_analyzer import GeminiAnalyzer


class BrowserAI:

    def __init__(self):
        self.ai = GeminiAnalyzer()

    def analyze(self, history_df, downloads_df):

        report = self.ai.analyze(history_df, downloads_df)

        prediction = "Analysis Complete"

        confidence = "Gemini Flash Lite"

        return prediction, confidence, report