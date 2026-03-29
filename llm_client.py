import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(prompt: str, system: str = None) -> dict:
    """Отправляет промпт в LLM и возвращает распарсенный JSON."""
    
    if system is None:
        system = "Ты аналитик IT-рынка. Отвечай ТОЛЬКО валидным JSON без markdown, без ```json, без пояснений."
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
    )
    
    raw = response.choices[0].message.content.strip()
    
    # На случай если модель обернула ответ в ```
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()
    
    return json.loads(raw)