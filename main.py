from agents.task_agent import analyze_task
from agents.execute_agent import generate_code
from agents.verify_agent import verify_code

task = "写一个函数，计算列表的平均值"

steps = analyze_task(task)
code = generate_code(steps)
result = verify_code(code)

print("任务拆解：", steps)
print("生成代码：\n", code)
print("校验结果：", result)