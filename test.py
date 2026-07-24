import google.generativeai as genai

# Replace with your actual API key
genai.configure(api_key="yourkey")

print("=" * 80)
print("Testing Gemini Models")
print("=" * 80)

for m in genai.list_models():

    if "generateContent" not in m.supported_generation_methods:
        continue

    model_name = m.name.replace("models/", "")

    print(f"\nTesting: {model_name}")

    try:
        model = genai.GenerativeModel(model_name)

        response = model.generate_content("Say Hello")

        print("✅ SUCCESS")
        print("Response:", response.text[:100])

    except Exception as e:
        print("❌ FAILED")
        print(type(e).__name__)
        print(e)

print("\nFinished.")