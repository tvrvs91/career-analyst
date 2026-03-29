from llm_client import ask_llm

def run_agent3(agent2_result: dict) -> dict:
    """
    Агент 3 — Карьерный советник.
    Принимает skill_map + salary_table, возвращает learning_path, gap_analysis, portfolio_project.
    """
    
    role = agent2_result["role"]
    skill_map = agent2_result["skill_map"]
    salary_table = agent2_result["salary_table"]
    
    prompt = f"""
Ты карьерный советник для IT-специальности: "{role}"

Навыки специалиста:
{skill_map}

Зарплатная вилка Junior в Москве: {salary_table["Junior"]["Москва"]} тыс. руб.

Верни JSON строго в таком формате:
{{
    "learning_path": [
        {{
            "phase": 1,
            "name": "Foundation",
            "duration_days": 30,
            "topics": ["Тема 1", "Тема 2", "Тема 3"],
            "resources": [
                {{"title": "Название курса", "type": "курс", "url": "https://..."}},
                {{"title": "Название книги", "type": "книга", "url": "https://..."}}
            ],
            "milestone": "Что умеет делать после этой фазы"
        }},
        {{
            "phase": 2,
            "name": "Practice",
            "duration_days": 30,
            "topics": ["Тема 1", "Тема 2", "Тема 3"],
            "resources": [
                {{"title": "Название", "type": "документация", "url": "https://..."}},
                {{"title": "Название", "type": "курс", "url": "https://..."}}
            ],
            "milestone": "Что умеет делать после этой фазы"
        }},
        {{
            "phase": 3,
            "name": "Portfolio",
            "duration_days": 30,
            "topics": ["Тема 1", "Тема 2"],
            "resources": [
                {{"title": "Название", "type": "курс", "url": "https://..."}},
                {{"title": "Название", "type": "книга", "url": "https://..."}}
            ],
            "milestone": "Что умеет делать после этой фазы"
        }}
    ],
    "gap_analysis": {{
        "quick_wins": [
            {{"skill": "Название навыка", "action": "Что сделать", "duration": "2-4 недели"}}
        ],
        "long_term": [
            {{"skill": "Название навыка", "action": "Что сделать", "duration": "3+ месяца"}}
        ]
    }},
    "portfolio_project": {{
        "name": "Название проекта",
        "description": "Подробное описание что делает проект",
        "skills_demonstrated": ["Python", "FastAPI", "PostgreSQL"],
        "dataset_or_task": "Конкретная задача или датасет"
    }}
}}

Правила:
- Ровно 3 фазы в learning_path
- В каждой фазе минимум 2 ресурса
- skills_demonstrated минимум 3 технологии из skill_map
- quick_wins минимум 2 пункта, long_term минимум 2 пункта
- Только JSON, никаких пояснений
"""
    
    result = ask_llm(prompt)
    result["role"] = role
    result["skill_map"] = skill_map
    result["salary_table"] = salary_table
    result["market_trend"] = agent2_result["market_trend"]
    result["market_trend_reason"] = agent2_result["market_trend_reason"]
    result["top_employers"] = agent2_result["top_employers"]
    return result