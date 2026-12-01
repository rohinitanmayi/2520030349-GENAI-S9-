import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")
    raise SystemExit(1)

print("Groq API key loaded successfully!")

client = Groq(api_key=api_key)

prompt = "What is Artificial Intelligence? Explain in simple words."

try:
    print("\nConnecting to Groq...")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print("\nAI Response:")
    print(response.choices[0].message.content)

except Exception as e:
    print("\nSomething went wrong:")
    print(type(e).__name__, e)

print("\nProgram completed!")