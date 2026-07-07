# AI Company Orchestrator

一个面向 Codex Skill 的“AI 公司调度器”：把用户视为董事长，把不同 AI 能力组织成公司里的角色、部门和员工，通过董事会、执行经理、HR、猎头、秘书、架构师、逻辑师、代码工程师等角色协作完成任务。

这个项目的核心不是“多个模型一起回答”，而是让每个角色有明确权力、边界、提示词、输入输出和交接关系。

## 核心机制

- 董事长：用户本人，拥有任务目标、方向裁决和最终验收权。
- 董事会：在重大任务前提出建议、风险和方案，并暂停等待董事长裁决。
- 执行经理 / HRD：负责拆解任务、调度员工、验收结果、返工和换人。
- HR：负责招聘、解雇、合并员工，编写临时员工系统提示词，并可在授权后把员工永久写入 skill。
- 猎头：负责从 GitHub、公开仓库、模板库等来源寻找优秀智能体候选，再交给 HR 处理入职。
- 秘书：负责记录董事长指令、董事会讨论、执行过程、HR 人事动作、产物和最终结果，并生成独立记录目录。
- 架构师：判断代码项目或非代码任务级别，决定执行复杂度。
- 逻辑师：只在写代码时出现，负责检查组件之间的逻辑关系。
- 代码工程师：隔离上下文，只接收架构师和逻辑师整理后的任务单，避免被董事会讨论或无关上下文污染。

## 直达命令

小任务不需要启动整个公司流程，可以直接点名：

```text
@HR 给我优化这个员工提示词
@HRD 去找一篇关于 RAG 评估的论文
@猎头 去 GitHub 找几个适合做代码审查的智能体候选
```

其中：

- `@HR` 处理人事、岗位、提示词、员工优化、永久入职。
- `@HRD` 是执行经理直达别名，处理轻量执行和快速调度。
- `@猎头` 用于寻找外部候选员工，再交由 HR 面试、润色提示词和入职。

## 目录结构

```text
ai-company-orchestrator/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── permanent-employee-template.md
│   └── secretary-log-template.md
├── references/
│   ├── board-protocol.md
│   ├── direct-command-protocol.md
│   ├── execution-manager-protocol.md
│   ├── execution-role-protocol.md
│   ├── hr-talent-pool.md
│   ├── organization-map.md
│   ├── permanent-employee-protocol.md
│   ├── prompt-templates.md
│   ├── role-library.md
│   ├── secretary-ledger.md
│   ├── system-prompts.md
│   ├── permanent-employees/
│   │   └── index.md
│   └── resident-prompts/
│       ├── board.md
│       ├── chairman.md
│       ├── execution-manager.md
│       ├── external-resource-officer.md
│       ├── headhunter.md
│       ├── hr.md
│       ├── result-presenter.md
│       └── secretary.md
└── scripts/
    └── new_secretary_log.py
```

## 秘书记录目录

秘书不只写一段摘要，而是生成独立记录目录：

```text
company-records/YYYYMMDD-HHMM-{task-slug}/
├── 00-index.md
├── 01-board.md
├── 02-chairman-decisions.md
├── 03-execution.md
├── 04-talent-pool.md
├── 05-artifacts.md
├── 06-final-output.md
└── artifacts/
```

创建记录目录：

```bash
python ai-company-orchestrator/scripts/new_secretary_log.py --goal "任务摘要" --output company-records
```

## 永久员工库

临时员工默认只在当前任务中有效。HR 可以在董事长授权后，将优秀员工写入：

```text
ai-company-orchestrator/references/permanent-employees/
```

每个永久员工一个独立档案，并在 `index.md` 中登记。

## 校验

使用 Codex skill-creator 自带校验脚本：

```bash
python C:\Users\admin\.codex\skills\.system\skill-creator\scripts\quick_validate.py C:\Users\admin\Desktop\jb\ai-company-orchestrator
```

当前 skill 已通过校验。

