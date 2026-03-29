from llm_client import ask_llm

def run_agent4(agent3_result: dict) -> dict:
    """
    Агент 4 — Критик и верификатор.
    Проверяет весь отчёт на согласованность и качество.
    """
    
    role = agent3_result["role"]
    skill_map = agent3_result["skill_map"]
    salary_table = agent3_result["salary_table"]
    learning_path = agent3_result["learning_path"]
    gap_analysis = agent3_result["gap_analysis"]
    portfolio_project = agent3_result["portfolio_project"]
    
    prompt = f"""
Ты критик и верификатор карьерного отчёта для роли: "{role}"

Проверь весь отчёт на качество и согласованность:

SKILL_MAP:
{skill_map}

SALARY_TABLE:
{salary_table}

LEARNING_PATH:
{learning_path}

GAP_ANALYSIS:
{gap_analysis}

PORTFOLIO_PROJECT:
{portfolio_project}

Верни JSON строго в таком формате:
{{
    "quality_score": 85,
    "quality_reason": "Обоснование оценки в 1-2 предложения",
    "is_consistent": true,
    "warnings": [
        "Навык Flask помечен как declining, но присутствует в learning_path",
        "Зарплата Junior выглядит завышенной для регионов"
    ]
}}

Правила проверки:
- Проверь: есть ли навыки с trend=declining в learning_path — это противоречие, добавь в warnings
- Проверь: соответствуют ли зарплаты уровню навыков для данной роли
- Проверь: есть ли в portfolio_project.skills_demonstrated навыки из skill_map
- quality_score от 0 до 100, целое число
- is_consistent = false если warnings содержит серьёзные противоречия
- warnings может быть пустым массивом [] если всё хорошо, но минимум проверь 3 аспекта
- Только JSON, никаких пояснений
"""
    
    result = ask_llm(prompt)
    result["role"] = role
    result["skill_map"] = skill_map
    result["salary_table"] = salary_table
    result["market_trend"] = agent3_result["market_trend"]
    result["market_trend_reason"] = agent3_result["market_trend_reason"]
    result["top_employers"] = agent3_result["top_employers"]
    result["learning_path"] = learning_path
    result["gap_analysis"] = gap_analysis
    result["portfolio_project"] = portfolio_project
    return result