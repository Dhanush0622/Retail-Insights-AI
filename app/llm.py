import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env from project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, ".env")

load_dotenv(env_path)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

client = OpenAI(api_key=api_key)


def fast_llm(prompt: str):

    response = client.chat.completions.create(
        model="gpt-4o-mini",   # ⭐ BEST for assignments
        temperature=0,
        messages=[
            {"role": "system", "content": "You are a precise retail data analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
