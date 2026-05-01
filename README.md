\# Multi-Agent Learning Assistant



\## 项目简介

本项目实现了一个基于多 Agent 协作的学习与编程辅助系统，用于自动完成任务拆解、代码生成与结果校验。



\## 系统架构

系统包含三个核心 Agent：

\- Task Agent：负责任务解析与步骤拆解

\- Execute Agent：根据任务步骤生成代码

\- Verify Agent：对生成代码进行结构与逻辑校验



\## 工作流程

用户输入任务 → Task Agent 拆解任务 → Execute Agent 生成代码 → Verify Agent 校验结果 → 输出最终结果



\## 示例

输入：

写一个函数计算平均值



输出：

自动生成 Python 代码并进行简单校验



\## 技术特点

\- 多 Agent 协作

\- 链式推理（Chain-of-Thought）

\- 闭环验证机制



\## 使用方式

```bash

python main.py

