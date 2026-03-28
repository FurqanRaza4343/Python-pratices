import requests
import os
from dotenv import load_dotenv

load_dotenv()  # .env file read karta hai

API_KEY = os.getenv("MISTRAL_API_KEY")  # ← Apni key daalo

conversation_history = []

def generate_wish(name, relation, tone):
    conversation_history.append({
        "role": "user",
        "content": f"Write birthday wish for my {relation} named {name} in {tone} tone."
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
                "content": "You are an expert at writing heartfelt birthday wishes. Remember all people the user asked wishes for."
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

print("🎂 AI Birthday Wish Writer")
print("'quit' likho band karne ke liye\n")

while True:
    name = input("Kiska birthday hai? → ")

    if name.lower() == 'quit':
        print("Sab ko wishes! 🎉")
        break

    relation = input("Relation kya hai? (friend/mother/boss) → ")
    tone = input("Tone? (funny/emotional/formal) → ")

    wish = generate_wish(name, relation, tone)
    print(f"\n🎉 Birthday Wish:\n{wish}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")
    