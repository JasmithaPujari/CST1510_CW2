from groq import Groq
import os

client = Groq(api_key=os.getenv("AI_API_KEY"))

prompt = "whats your name"

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role":"user", "content":prompt}],
)
reply = completion.choices[0].message.content
print(reply)