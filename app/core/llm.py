import os
import openai
import requests

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def ask_llm(prompt: str, use_local=False):
    if use_local or not OPENAI_API_KEY:
        return ask_local_llm(prompt)
    else:
        return ask_openai(prompt)


# ------------------ OpenAI ------------------
def ask_openai(prompt):
    client = openai.OpenAI(api_key=OPENAI_API_KEY)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful website assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content


# ------------------ Local LLM (Ollama) ------------------
def ask_local_llm(prompt):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )
    return res.json()["response"]
