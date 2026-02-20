import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")
print(f"Loaded API Key: {api_key[:5]}...{api_key[-5:] if api_key else 'None'}")

if not api_key:
    print("Error: GROQ_API_KEY not found in environment variables.")
    exit(1)

try:
    client = Groq(api_key=api_key)
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": "Hello, is this working?",
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    print("API Test Successful!")
    print("Response:", chat_completion.choices[0].message.content)
except Exception as e:
    print(f"API Test Failed: {e}")
