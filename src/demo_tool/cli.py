"""命令行入口：demo-tool 文本 或 demo-tool --dry-run 目录。"""

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__, slugify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="demo-tool",
        description="把杂乱的文件名规范成可排序的小写短横线格式",
    )
    parser.add_argument("target", help="要处理的文本，或 --dry-run 下的目录路径")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="把 target 当作目录，只打印改名预览，不修改磁盘",
    )
    parser.add_argument("--max-length", type=int, default=60, help="文件名主干最大长度，默认 60")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    if not args.dry_run:
        print(slugify(args.target, max_length=args.max_length))
        return 0

    directory = Path(args.target)
    if not directory.is_dir():
        print(f"不是目录：{directory}", file=sys.stderr)
        return 2

    changed = 0
    for item in sorted(directory.iterdir()):
        if not item.is_file():
            continue
        new_name = slugify(item.name, max_length=args.max_length)
        if new_name != item.name:
            print(f"{item.name}  ->  {new_name}")
            changed += 1

    print(f"\n共 {changed} 个文件需要改名（dry-run，未修改磁盘）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())