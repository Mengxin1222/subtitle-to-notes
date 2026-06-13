#!/usr/bin/env python3
"""
扫描目录下的字幕文件，返回有序列表。
支持 .txt .srt .vtt 格式。
"""

import os
import sys
import json


def scan_subtitles(directory, extensions=None):
    """
    扫描指定目录下的字幕文件。

    Args:
        directory: 要扫描的目录路径
        extensions: 文件扩展名列表，默认 ['.txt', '.srt', '.vtt']

    Returns:
        按文件名排序的完整路径列表
    """
    if extensions is None:
        extensions = ['.txt', '.srt', '.vtt']

    files = []
    for filename in sorted(os.listdir(directory)):
        if any(filename.endswith(ext) for ext in extensions):
            files.append(os.path.join(directory, filename))

    return files


def main():
    if len(sys.argv) < 2:
        print("Usage: python scan_subtitles.py <directory>", file=sys.stderr)
        sys.exit(1)

    directory = sys.argv[1]
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory", file=sys.stderr)
        sys.exit(1)

    files = scan_subtitles(directory)

    # 确定输出目录
    output_dir = os.path.join(os.path.abspath(directory), "notes")

    # 输出 JSON 格式，方便其他脚本或程序解析
    result = {
        "directory": os.path.abspath(directory),
        "output_dir": output_dir,
        "count": len(files),
        "files": files
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
