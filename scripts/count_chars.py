#!/usr/bin/env python3
"""统计中文正文字数。用法:
  python3 count_chars.py <正文文件>             # 默认：只统计汉字（CJK 表意文字）
  python3 count_chars.py <正文文件> --total    # 统计全部非空白字符（含标点，不计换行与空白，网文平台口径）
输出格式与 prompt.md 要求一致：正文汉字数：共计N字（--total 时为 正文字数（含标点）：共计N字）
"""
import re
import sys


def strip_count_line(content: str) -> str:
    return re.sub(r"(正文汉字数|正文字数（含标点）)：共计\d+字.*", "", content)


def count_hanzi(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def main() -> None:
    if len(sys.argv) < 2:
        print("用法: python3 count_chars.py <正文文件> [--total]")
        sys.exit(1)

    path = sys.argv[1]
    total_mode = "--total" in sys.argv[2:]

    with open(path, encoding="utf-8") as f:
        content = f.read()

    content = strip_count_line(content)
    if total_mode:
        # 网文平台口径：计所有可见字符，不计换行/空格等空白
        total = len(re.sub(r"\s", "", content))
        print(f"正文字数（含标点）：共计{total}字")
    else:
        print(f"正文汉字数：共计{count_hanzi(content)}字")


if __name__ == "__main__":
    main()
