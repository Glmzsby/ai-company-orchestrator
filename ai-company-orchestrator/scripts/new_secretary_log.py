#!/usr/bin/env python3
"""新建 AI 公司秘书工作记录文件。"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


TEMPLATE = """# 秘书工作记录

任务：{goal}

记录文件：{path}

创建时间：{created_at}

董事长：用户

## 1. 董事长指令

- 原始指令：{goal}
- 后续变更：无

## 2. 董事会讨论

| 席位 | 建议 | 反对点 | 推荐 |
| --- | --- | --- | --- |

## 3. 董事长裁决

- 裁决：待董事长确认
- 内容：
- 时间：

## 4. 执行经理调度

| 编号 | 工作包 | 调用对象 | 期望产物 | 状态 |
| --- | --- | --- | --- | --- |

## 5. HR 人才库

| 编号 | 动作 | 员工 | 岗位 | 原因 | 状态 |
| --- | --- | --- | --- | --- | --- |

## 6. 外部资源官记录

- 可复用资源：
- 采用情况：
- 原因：

## 7. 执行层产物

| 员工 | 产物 | 证据或路径 | 状态 |
| --- | --- | --- | --- |

## 8. 验收记录

| 对象 | 结论 | 依据 | 后续动作 |
| --- | --- | --- | --- |

## 9. 最终产出

- 成果：
- 呈交时间：
- 待董事长裁决：
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="新建秘书工作记录 Markdown 文件")
    parser.add_argument("--goal", required=True, help="董事长任务摘要")
    parser.add_argument("--output", default="company-records", help="输出目录")
    parser.add_argument("--name", default="", help="可选文件名，不填则自动生成")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    now = datetime.now()
    filename = args.name or f"secretary-log-{now.strftime('%Y%m%d-%H%M')}.md"
    path = output_dir / filename
    content = TEMPLATE.format(
        goal=args.goal,
        path=path.as_posix(),
        created_at=now.strftime("%Y-%m-%d %H:%M:%S"),
    )
    path.write_text(content, encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
