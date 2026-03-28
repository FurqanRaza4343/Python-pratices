import requests
import os
from dotenv import load_dotenv

load_dotenv(r"D:\GENERATIVE AI AND CHAT BOAT\Python pratices\.env")

API_KEY = os.getenv("MISTRAL_API_KEY")

conversation_history = []

def generate_meme_caption(situation):
    conversation_history.append({
        "role": "user",
        "content": f"Generate a funny meme caption for this situation: {situation}"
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
                "content": "You are a meme expert. Create hilarious and relatable meme captions. Give top text and bottom text separately like real memes. Never repeat captions."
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

print("😂 Meme Caption Generator")
print("'quit' likho band karne ke liye\n")

while True:
    situation = input("Kaunsi situation ka meme banana hai? → ")

    if situation.lower() == 'quit':
        print("Meme lord ban gaye! 👑")
        break

    caption = generate_meme_caption(situation)
    print(f"\n🎭 Meme Caption:\n{caption}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")