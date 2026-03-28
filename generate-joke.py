import requests
import os
from dotenv import load_dotenv
# Exact path do .env ka
load_dotenv(r"D:\GENERATIVE AI AND CHAT BOAT\Python pratices\.env") # .env file read karta hai

API_KEY = os.getenv("MISTRAL_API_KEY") # ← Sahi key daalo

conversation_history = []

def generate_joke(topic):
    conversation_history.append({
        "role": "user",
        "content": f"Tell me a funny joke about: {topic}"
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
                "content": "You are a funny comedian. Tell clever and clean jokes. Never repeat jokes."
            }
        ] + conversation_history
    }

    response = requests.post(
        "https://api.mistral.ai/v1/chat/completions",
        headers=headers,
        json=body
    )

    # ✅ Pehle response check karo
    data = response.json()

    if response.status_code != 200:
        print(f"\n❌ Error {response.status_code}: {data}")
        return "Error aaya, upar dekho kya message hai"

    ai_reply = data["choices"][0]["message"]["content"]

    conversation_history.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply

print("🤣 AI Jokes Generator")
print("'quit' likho band karne ke liye\n")

while True:
    topic = input("Joke kis topic par chahiye? → ")

    if topic.lower() == 'quit':
        print("Khuda Hafiz! 😄")
        break

    joke = generate_joke(topic)
    print(f"\n🎭 Joke:\n{joke}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")
    print(f"Key: {API_KEY}")