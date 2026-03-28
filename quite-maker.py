import requests
import os
from dotenv import load_dotenv

load_dotenv()  # .env file read karta hai

API_KEY = os.getenv("MISTRAL_API_KEY") # ← Apni key daalo

conversation_history = []

def generate_quote(mood):
    conversation_history.append({
        "role": "user",
        "content": f"I am feeling {mood} today. Give me a powerful quote with explanation."
    })

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "mistral-small-latest",
        "temperature": 0.4,
        "messages": [
            {
                "role": "system",
                "content": "You are a life coach. Give powerful motivational quotes based on mood. Remember previous moods shared and give related advice."
            }
        ] + conversation_history
    }

    response = requests.post(
        "https://api.mistral.ai/v1/chat/completions",
        headers=headers,
        json=body
    )

    data = response.json()

    if response.status_code != 200:
        print(f"\n❌ Error {response.status_code}: {data}")
        return "Error aaya!"

    ai_reply = data["choices"][0]["message"]["content"]

    conversation_history.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply

print("✨ Motivational Quote Maker")
print("'quit' likho band karne ke liye\n")

while True:
    mood = input("Aaj kaisa feel kar rahe ho? → ")

    if mood.lower() == 'quit':
        print("Motivated raho! 💪")
        break

    quote = generate_quote(mood)
    print(f"\n🌟 Quote:\n{quote}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")