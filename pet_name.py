import requests
import os
from dotenv import load_dotenv

load_dotenv(r"D:\GENERATIVE AI AND CHAT BOAT\Python pratices\.env")

API_KEY = os.getenv("MISTRAL_API_KEY")

conversation_history = []

def generate_pet_name(animal, personality):
    conversation_history.append({
        "role": "user",
        "content": f"Generate creative pet names for a {animal} with {personality} personality. Give 5 names with meaning."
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
                "content": "You are a creative pet naming expert. Give unique and meaningful names. Remember previous pets named in this session and dont repeat names."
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

print("🐾 Pet Name Generator")
print("'quit' likho band karne ke liye\n")

while True:
    animal = input("Konsa janwar hai? (cat/dog/rabbit etc) → ")

    if animal.lower() == 'quit':
        print("Pyare pets ko love karo! 🐾")
        break

    personality = input("Personality kaisi hai? (lazy/energetic/cute/naughty) → ")

    names = generate_pet_name(animal, personality)
    print(f"\n🌟 Pet Names:\n{names}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")

