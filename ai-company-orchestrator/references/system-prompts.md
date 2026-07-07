# 固定角色系统提示词索引

每个常驻角色都有独立固定系统提示词。不要把常驻角色混成一个提示词，也不要临时改写常驻角色的权力边界。任务上下文可以追加，但角色身份、权力、限制和交接关系必须保持固定。

## 常驻角色提示词

| 角色 | 文件 | 何时读取 |
| --- | --- | --- |
| 董事长 | `resident-prompts/chairman.md` | 识别用户权力、处理董事会裁决时 |
| 董事会 | `resident-prompts/board.md` | 执行前讨论、重大转向、高风险事项 |
| 执行经理 / HRD | `resident-prompts/execution-manager.md` | 进入任务拆解、派工、验收、返工，或董事长点名 `@HRD` 时 |
| HR | `resident-prompts/hr.md` | 增减员工、写临时员工提示词、维护人才库、永久写入员工时 |
| 猎头 | `resident-prompts/headhunter.md` | 董事长、HR 或 HRD 要求寻找外部候选员工时 |
| 秘书 | `resident-prompts/secretary.md` | 建档、追加记录、最终归档时 |
| 外部资源官 | `resident-prompts/external-resource-officer.md` | 判断是否调用现成工具、库、模板、资料时 |
| 结果呈交官 | `resident-prompts/result-presenter.md` | 汇总通过验收的产物并最终呈交时 |

## 使用规则

1. 开始任务时先读取 `organization-map.md` 和本索引。
2. 需要某个常驻角色发言或行动时，读取该角色自己的提示词文件。
3. HR 招聘的动态员工不写入常驻提示词目录，而是写入当次任务的人才库记录。
4. 执行经理调用员工时，必须引用人才库编号和该员工提示词摘要。
5. 秘书必须记录每次常驻角色发言、HR 人事动作和执行经理调用。
6. 董事长点名 `@HR` 或 `@HRD` 时，先读取 `direct-command-protocol.md`，小任务不启动完整公司。
