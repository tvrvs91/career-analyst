import argparse
import json
import os
from datetime import datetime

from agents.agent1_skills import run_agent1
from agents.agent2_salary import run_agent2
from agents.agent3_advisor import run_agent3
from agents.agent4_critic import run_agent4


def generate_markdown(report: dict) -> str:
    """Генерирует читаемый MD-отчёт из финального JSON."""
    role = report["role"]
    st = report["salary_table"]
    mp = report["market_trend"]
    mr = report["market_trend_reason"]
    employers = ", ".join(report["top_employers"])
    qs = report["quality_score"]
    qr = report["quality_reason"]
    warnings = report.get("warnings", [])
    consistent = report["is_consistent"]

    md = f"""# Карьерный отчёт: {role}
_Сгенерировано: {report["generated_at"]}_

---

## 1. Навыки

"""
    for category, skills in report["skill_map"].items():
        md += f"### {category}\n"
        for s in skills:
            md += f"- **{s['name']}** — {s['demand']}, тренд: {s['trend']}\n"
        md += "\n"

    md += f"""---

## 2. Зарплаты

| Грейд | Москва (тыс. руб.) | Регионы РФ (тыс. руб.) | Remote (USD) |
|-------|-------------------|------------------------|--------------|
"""
    for grade in ["Junior", "Middle", "Senior", "Lead"]:
        m = st[grade]["Москва"]
        r = st[grade]["Регионы РФ"]
        u = st[grade]["Remote USD"]
        md += f"| {grade} | {m['min']}–{m['max']} | {r['min']}–{r['max']} | {u['min']}–{u['max']} |\n"

    md += f"""
**Тренд рынка:** {mp} — {mr}  
**Топ работодатели:** {employers}

---

## 3. План обучения (90 дней)

"""
    for phase in report["learning_path"]:
        md += f"### Фаза {phase['phase']}: {phase['name']} ({phase['duration_days']} дней)\n"
        md += f"**Темы:** {', '.join(phase['topics'])}\n\n"
        md += "**Ресурсы:**\n"
        for r in phase["resources"]:
            md += f"- [{r['title']}]({r['url']}) ({r['type']})\n"
        md += f"\n**Milestone:** {phase['milestone']}\n\n"

    md += "---\n\n## 4. Gap-анализ\n\n### Быстрые победы (2–4 недели)\n"
    for item in report["gap_analysis"]["quick_wins"]:
        md += f"- **{item['skill']}**: {item['action']}\n"

    md += "\n### Долгосрочные цели (3+ месяца)\n"
    for item in report["gap_analysis"]["long_term"]:
        md += f"- **{item['skill']}**: {item['action']}\n"

    proj = report["portfolio_project"]
    md += f"""
---

## 5. Проект для портфолио

**{proj['name']}**  
{proj['description']}  
**Технологии:** {', '.join(proj['skills_demonstrated'])}  
**Задача:** {proj['dataset_or_task']}

---

## 6. Оценка качества

- **Quality Score:** {qs}/100
- **Вердикт:** {"✅ Отчёт согласован" if consistent else "⚠️ Есть противоречия"}
- **Обоснование:** {qr}
"""
    if warnings:
        md += "\n**Предупреждения:**\n"
        for w in warnings:
            md += f"- {w}\n"

    return md


def main():
    parser = argparse.ArgumentParser(description="Мультиагентный анализ карьерного рынка IT")
    parser.add_argument("--role", required=True, help='Название специальности, например "Backend Python Developer"')
    parser.add_argument("--output-dir", default=".", help="Папка для сохранения отчётов")
    args = parser.parse_args()

    role = args.role
    output_dir = args.output_dir
    os.makedirs(output_dir, exist_ok=True)

    print(f"\n🚀 Запуск анализа для роли: {role}\n")

    print("⚙️  Агент 1: анализ навыков...")
    result1 = run_agent1(role)
    print("✅ Готово\n")

    print("⚙️  Агент 2: оценка зарплат...")
    result2 = run_agent2(result1)
    print("✅ Готово\n")

    print("⚙️  Агент 3: карьерный план...")
    result3 = run_agent3(result2)
    print("✅ Готово\n")

    print("⚙️  Агент 4: проверка качества...")
    result4 = run_agent4(result3)
    print("✅ Готово\n")

    result4["generated_at"] = datetime.now().isoformat()

    # Сохраняем JSON
    json_path = os.path.join(output_dir, "report.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result4, f, ensure_ascii=False, indent=2)

    # Сохраняем MD
    md_path = os.path.join(output_dir, "report.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(generate_markdown(result4))

    print(f"📄 Отчёты сохранены:")
    print(f"   {json_path}")
    print(f"   {md_path}")
    print(f"\n📊 Quality Score: {result4['quality_score']}/100")
    print(f"🔍 Предупреждений: {len(result4.get('warnings', []))}")
    print(f"✅ Согласованность: {result4['is_consistent']}\n")


if __name__ == "__main__":
    main()