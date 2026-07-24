import google.generativeai as genai

genai.configure(api_key="Your key")

model = genai.GenerativeModel("gemini-flash-lite-latest")

class GeminiAnalyzer:

    def analyze(self, history_df, downloads_df):

        history = history_df.head(20).to_string(index=False)
        downloads = downloads_df.head(20).to_string(index=False)

        prompt = f"""
You are an expert Cyber Security Analyst.

Analyze the browser history and downloaded files.

Browser History:
{history}

Downloads:
{downloads}

Return ONLY valid JSON.

Do not include markdown.
Do not include ```json.
Do not include explanations.
Do not include extra text.

Return exactly in this format:

{{
    "threat_level":"",
    "risk_score":"",
    "summary":"",
    "suspicious_websites":[
    ],
    "suspicious_downloads":[
    ],
    "recommendations":[
    ]
}}


"""

        try:
            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            print("ERROR TYPE:", type(e))
            print("ERROR:", str(e))
            raise