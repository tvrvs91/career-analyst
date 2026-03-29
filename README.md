# Мультиагентная система анализа карьерного рынка IT

Система из 4 последовательных агентов, которая принимает название IT-специальности и возвращает структурированный карьерный отчёт.

## Установка
```bash
pip install groq python-dotenv
```

Создай файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

Вставь свой Groq API ключ в `.env`.

## Запуск
```bash
python main.py --role "Backend Python Developer"
python main.py --role "ML Engineer"
python main.py --role "iOS Developer (Swift)"
```

Отчёты сохраняются в `report.json` и `report.md`.

## Агенты

| Агент | Роль | Вход | Выход |
|-------|------|------|-------|
| Agent 1 | Аналитик рынка | Название роли | `skill_map` |
| Agent 2 | Оценщик зарплат | `skill_map` | `salary_table` |
| Agent 3 | Карьерный советник | `skill_map` + `salary_table` | `learning_path`, `gap_analysis`, `portfolio_project` |
| Agent 4 | Критик | Полный JSON | `quality_score`, `warnings`, `is_consistent` |

## Примеры отчётов

Готовые отчёты находятся в папке `examples/`:
- `examples/TC01` — Backend Python Developer
- `examples/TC02` — ML Engineer  
- `examples/TC03` — iOS Developer (Swift)

## LLM провайдер

Используется [Groq](https://console.groq.com) — модель `llama-3.3-70b-versatile`.
