#!/usr/bin/env python3
"""新建 AI 公司秘书工作记录目录。"""

from __future__ import annotations

import argparse
import re
from datetime import datetime
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", value).strip("-")
    return slug[:40] or "task"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="新建秘书工作记录目录")
    parser.add_argument("--goal", required=True, help="董事长任务摘要")
    parser.add_argument("--output", default="company-records", help="输出根目录")
    parser.add_argument("--name", default="", help="可选目录名，不填则自动生成")
    return parser.parse_args()


def write(path: Path, content: str) -> None:
    path.write_text(content.strip() + "\n", encoding="utf-8")


def main() -> None:
    args = parse_args()
    now = datetime.now()
    dirname = args.name or f"{now.strftime('%Y%m%d-%H%M')}-{slugify(args.goal)}"
    record_dir = Path(args.output) / dirname
    artifacts_dir = record_dir / "artifacts"
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    created_at = now.strftime("%Y-%m-%d %H:%M:%S")
    write(
        record_dir / "00-index.md",
        f"""
# 秘书工作记录索引

任务：{args.goal}
记录目录：{record_dir.as_posix()}
创建时间：{created_at}
董事长：用户
当前状态：待董事会讨论

## 文件索引

- 01-board.md：董事会讨论
- 02-chairman-decisions.md：董事长裁决
        - 03-execution.md：HRD 调度与验收
- 04-talent-pool.md：HR 人才库
- 05-artifacts.md：产物与证据
- 06-final-output.md：最终产出
- artifacts/：交付物附件

## 最终摘要

- 董事会建议：
- 董事长裁决：
- 架构师级别判断：
        - HRD 派工：
- HR 人事动作：
- HR 永久写入：
- 猎头候选：
- 外部资源官建议：
- 逻辑师检查：
- 代码工程师交付：
- 验收结论：
- 最终产出：
""",
    )
    write(
        record_dir / "01-board.md",
        """
# 董事会讨论

| 席位 | 建议 | 反对点 | 推荐 |
| --- | --- | --- | --- |

## 建议包

## 暂停请示董事长
""",
    )
    write(
        record_dir / "02-chairman-decisions.md",
        f"""
# 董事长裁决

- 原始指令：{args.goal}
- 裁决记录：待董事长确认
- 修改记录：
- 授权范围：
""",
    )
    write(
        record_dir / "03-execution.md",
        """
# HRD 调度与验收

## 架构级别判断

## 执行章程

| 编号 | 工作包 | 调用对象 | 人才库编号 | 期望产物 | 状态 |
| --- | --- | --- | --- | --- | --- |

## 验收记录

| 对象 | 结论 | 依据 | 后续动作 |
| --- | --- | --- | --- |
""",
    )
    write(
        record_dir / "04-talent-pool.md",
        """
# HR 人才库

| 编号 | 动作 | 员工 | 岗位 | 原因 | 状态 |
| --- | --- | --- | --- | --- | --- |

## 临时员工提示词摘要
""",
    )
    write(
        record_dir / "05-artifacts.md",
        """
# 产物与证据

| 员工 | 产物 | 证据或路径 | 状态 |
| --- | --- | --- | --- |
""",
    )
    write(
        record_dir / "06-final-output.md",
        """
# 最终产出

- 成果：
- 呈交时间：
- 待董事长裁决：
- 剩余风险：
""",
    )
    print(record_dir)


if __name__ == "__main__":
    main()
