#!/usr/bin/env python3
"""
将字幕文件列表分批，生成并发处理计划。
每批默认 5 个文件，可根据系统负载调整。
"""

import sys
import json
import math


def create_batches(files, batch_size=5):
    """
    将文件列表按指定大小分批。

    Args:
        files: 文件路径列表
        batch_size: 每批文件数量，默认 5

    Returns:
        分批计划，每批包含 batch_id 和 files
    """
    batches = []
    total = len(files)
    num_batches = math.ceil(total / batch_size)

    for i in range(num_batches):
        start = i * batch_size
        end = min(start + batch_size, total)
        batch_files = files[start:end]

        batches.append({
            "batch_id": i + 1,
            "files": batch_files,
            "count": len(batch_files)
        })

    return {
        "total_files": total,
        "batch_size": batch_size,
        "total_batches": num_batches,
        "batches": batches
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python batch_processor.py <json_file> [batch_size]", file=sys.stderr)
        print("  json_file: scan_subtitles.py 的输出文件", file=sys.stderr)
        sys.exit(1)

    json_file = sys.argv[1]
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 5

    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error reading {json_file}: {e}", file=sys.stderr)
        sys.exit(1)

    files = data.get("files", [])
    if not files:
        print("No subtitle files found.", file=sys.stderr)
        sys.exit(0)

    plan = create_batches(files, batch_size)
    print(json.dumps(plan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
