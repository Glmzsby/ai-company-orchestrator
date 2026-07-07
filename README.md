# AI Company Orchestrator

`ai-company-orchestrator` 是一个面向 Codex Skill 的“AI 公司调度器”。它把用户视为董事长，把不同 AI 能力组织成公司里的董事会、HRD、HR、猎头、秘书和执行层员工，用明确的岗位、权力、提示词和验收关系来完成任务。

这个项目的核心不是“多个模型一起回答”，而是让 HRD 像公司的执行经理一样派活：谁做、用什么提示词做、产出什么、是否通过，都必须可追踪。HRD 只调度和验收，不亲自写代码、查资料、写文案、生成图片或改文件。

## 核心原则

- 董事长：用户本人，拥有目标定义、重大裁决和最终验收权。
- HRD / 执行经理：所有命令默认先进入 HRD；HRD 负责分流、派活、切换员工、验收、返工和向董事长汇报。
- HR：只负责人事和人才库，包括招聘、解雇、合并岗位、重写员工提示词、永久员工入库。
- 猎头：从 GitHub、公开仓库、模板库或指定来源寻找优秀智能体候选，只提交候选报告，入职由 HR 处理。
- 秘书：记录董事长指令、董事会讨论、HRD 派工、HR 人事动作、员工交付、验收结论和最终产出。
- 架构师：判断代码项目或非代码任务级别，决定执行复杂度。
- 逻辑师：只在代码任务中出现，检查组件之间的逻辑关系。
- 代码工程师：隔离上下文，只接收架构师和逻辑师整理后的任务包。

## HRD 执行禁区

HRD 只能做这些事：

- 接收董事长指令。
- 判断是否直达或升级完整流程。
- 盘点人才库。
- 向 HR 要人、换人或重写提示词。
- 派活、验收、返工、汇报。

HRD 不能亲自做这些事：

- 写代码、创建源码文件、修改业务文件。
- 查资料、读论文、整理资料结论。
- 写正文、写文案、写报告。
- 生成图片或产出业务成品。
- 运行用于实现业务结果的命令或工具。

如果出现 `【HRD｜执行经理｜固定角色】准备落代码`、`HRD 开始实现`、`HRD 去查资料` 这类输出，就是违规。正确做法是 HRD 先派活，然后由员工执行门承接。

## 发言溯源

所有可见输出都必须带身份标签，不能只说“我会”“我将”“我认为”。

```text
【角色名｜岗位｜编号或固定角色】发言或交付内容
```

编号规则：

- 固定角色：`固定角色`
- 永久员工：`Pxxx`
- 临时员工：`Txxx`

示例：

```text
【HRD｜执行经理｜固定角色】董事长，当前进入直达调度。
【润辞｜提示词润色专员｜P001】称呼：HRD
【HR｜人事主管｜固定角色】董事长，人才库动作已记录。
```

缺少身份标签的员工交付视为无效，HRD 必须要求返工或通知 HR 换人。

## 员工执行门

任何业务执行动作前，必须先出现员工执行门：

```text
【代码工程师｜代码工程师｜T003】
称呼：HRD
员工执行门：已按代码工程师提示词接收隔离任务包，实际执行者是代码工程师，不是 HRD。
将执行动作：创建/修改代码文件，运行必要的编译或测试命令。
```

查资料、写代码、写文案、生成图片、编辑文件、运行实现命令，都必须由对应员工通过这个门承接。

## 直达命令

小任务可以直达，不必启动完整董事会和秘书目录。

```text
@HR 给我优化这个员工提示词
@HRD 去找一篇关于 RAG 评估的论文
@猎头 去 GitHub 找几个适合做代码审查的智能体候选
```

- `@HR`：处理人事、岗位、提示词、员工优化、永久入职。
- `@HRD`：处理轻量执行、资料查找、快速调度和简短验收。
- `@猎头`：寻找外部候选员工，候选入职仍交给 HR。

## 标准流程

1. HRD 接收董事长指令并判断是否直达。
2. HRD 盘点固定角色、永久员工和临时员工。
3. 缺人时 HRD 要求 HR 招聘或重写提示词。
4. 重大任务先进入董事会讨论，并暂停等待董事长裁决。
5. HRD 根据裁决形成任务章程。
6. 外部资源官先查可复用工具、库、模板或资料。
7. 架构师判断任务级别；代码任务按需加入逻辑师。
8. HRD 切换到对应员工提示词，让员工通过员工执行门承接任务。
9. HRD 验收，通过、返工或拒收。
10. 员工摸鱼、空转、跳过提示词或无标签交付时，HRD 通知 HR 解雇、重招或重写提示词。
11. 结果呈交官整合已通过验收的成果。
12. 秘书归档，并在最终产出中附记录摘要。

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
│   │   ├── index.md
│   │   └── run-ci.md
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

## 永久员工

永久员工由董事长授权，HR 写入 `references/permanent-employees/`。

当前已入库：

| 编号 | 员工名 | 岗位 | 状态 | 档案 |
| --- | --- | --- | --- | --- |
| P001 | 润辞 | 提示词润色专员 | 在职 | `references/permanent-employees/run-ci.md` |

## 秘书记录目录

秘书记录目录用于复盘公司运行过程：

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

## 安装

将 `ai-company-orchestrator/` 复制到 Codex skills 目录即可使用。

```powershell
Copy-Item -Recurse -Force .\ai-company-orchestrator "$env:USERPROFILE\.codex\skills\ai-company-orchestrator"
```

如果使用 Workbuddy，也可以复制到对应 skills 目录：

```powershell
Copy-Item -Recurse -Force .\ai-company-orchestrator "$env:USERPROFILE\.workbuddy\skills\ai-company-orchestrator"
```

## 校验

使用 Codex `skill-creator` 自带校验脚本：

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" ".\ai-company-orchestrator"
```

当前 skill 已通过基础校验。
