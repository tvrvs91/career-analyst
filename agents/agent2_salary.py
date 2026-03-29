from llm_client import ask_llm

def run_agent2(agent1_result: dict) -> dict:
    """
    Агент 2 — Оценщик зарплат.
    Принимает skill_map, возвращает salary_table.
    """
    
    role = agent1_result["role"]
    skill_map = agent1_result["skill_map"]
    
    prompt = f"""
Ты оцениваешь зарплаты для IT-специальности: "{role}"

Ключевые навыки специалиста:
{skill_map}

Верни JSON строго в таком формате:
{{
    "salary_table": {{
        "Junior": {{
            "Москва": {{"min": 80, "median": 110, "max": 150}},
            "Регионы РФ": {{"min": 50, "median": 75, "max": 100}},
            "Remote USD": {{"min": 800, "median": 1200, "max": 1800}}
        }},
        "Middle": {{
            "Москва": {{"min": 150, "median": 220, "max": 300}},
            "Регионы РФ": {{"min": 100, "median": 150, "max": 220}},
            "Remote USD": {{"min": 2000, "median": 3000, "max": 4500}}
        }},
        "Senior": {{
            "Москва": {{"min": 280, "median": 380, "max": 500}},
            "Регионы РФ": {{"min": 200, "median": 280, "max": 380}},
            "Remote USD": {{"min": 4000, "median": 5500, "max": 8000}}
        }},
        "Lead": {{
            "Москва": {{"min": 450, "median": 600, "max": 800}},
            "Регионы РФ": {{"min": 300, "median": 420, "max": 580}},
            "Remote USD": {{"min": 6000, "median": 8000, "max": 12000}}
        }}
    }},
    "market_trend": "growing",
    "market_trend_reason": "Спрос на Python-разработчиков стабильно растёт из-за AI/ML направления.",
    "top_employers": ["Яндекс", "Сбер", "VK", "Озон", "Авито"]
}}

Правила:
- Все суммы в тыс. руб. кроме Remote USD
- market_trend только: growing / stable / declining
- top_employers ровно 3-5 компаний
- Только JSON, никаких пояснений
"""
    
    result = ask_llm(prompt)
    result["role"] = role
    result["skill_map"] = skill_map
    return result