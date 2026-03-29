from llm_client import ask_llm

def run_agent1(role: str) -> dict:
    """
    Агент 1 — Аналитик рынка.
    Принимает название роли, возвращает skill_map.
    """
    
    prompt = f"""
Проанализируй IT-специальность: "{role}"

Верни JSON строго в таком формате:
{{
    "role": "{role}",
    "skill_map": {{
        "languages": [
            {{"name": "Python", "demand": "critical", "trend": "growing"}}
        ],
        "frameworks": [
            {{"name": "FastAPI", "demand": "important", "trend": "growing"}}
        ],
        "infrastructure": [
            {{"name": "Docker", "demand": "critical", "trend": "stable"}}
        ],
        "soft_skills": [
            {{"name": "Командная работа", "demand": "important", "trend": "stable"}}
        ]
    }}
}}

Правила:
- demand может быть только: critical / important / nice-to-have
- trend может быть только: growing / stable / declining
- В каждой категории минимум 3 навыка
- Только JSON, никаких пояснений
"""
    
    result = ask_llm(prompt)
    return result 