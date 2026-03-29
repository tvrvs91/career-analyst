from agents.agent1_skills import run_agent1
from agents.agent2_salary import run_agent2
from agents.agent3_advisor import run_agent3
from agents.agent4_critic import run_agent4
import json

result1 = run_agent1("Backend Python Developer")
print("=== Агент 1 готов ===")

result2 = run_agent2(result1)
print("=== Агент 2 готов ===")

result3 = run_agent3(result2)
print("=== Агент 3 готов ===")

result4 = run_agent4(result3)
print("=== Агент 4 готов ===")

print(json.dumps(result4, ensure_ascii=False, indent=2))
