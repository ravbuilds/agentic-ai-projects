import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("LLAMA_API_KEY")

def call_llama(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-70b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.5,
        "max_tokens": 2000
    }

    r = requests.post("https://api.llama-api.com/chat", json=payload, headers=headers)
    return r.json()["choices"][0]["message"]["content"]


def generate_script(chunks):
    combined = "\n".join(chunks[:6])

    prompt = f"""
    You are a professional podcast host.

    Convert the following text into a highly engaging podcast script.
    Make it conversational, informative, and easy to understand.
    Add intro, transitions, examples, and a strong conclusion.

    Content:
    {combined}
    """

    return call_llama(prompt)