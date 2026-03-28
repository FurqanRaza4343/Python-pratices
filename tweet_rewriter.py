import requests
import os
from dotenv import load_dotenv

load_dotenv(r"D:\GENERATIVE AI AND CHAT BOAT\Python pratices\.env")

API_KEY = os.getenv("MISTRAL_API_KEY")

conversation_history = []

def rewrite_tweet(tweet, style):
    conversation_history.append({
        "role": "user",
        "content": f"Rewrite this tweet in {style} style: {tweet}"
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
                "content": "You are a social media expert. Rewrite tweets to make them more engaging. Remember previous tweets in this session."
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

print("🐦 AI Tweet Rewriter")
print("'quit' likho band karne ke liye\n")

while True:
    tweet = input("Tweet likho jo rewrite karni hai → ")

    if tweet.lower() == 'quit':
        print("Twitter par chaaye jao! 🚀")
        break

    style = input("Style? (funny/professional/viral/emotional) → ")

    result = rewrite_tweet(tweet, style)
    print(f"\n✨ Rewritten Tweet:\n{result}")
    print(f"\n📝 Memory: {len(conversation_history)} messages saved")
    print("-" * 40 + "\n")