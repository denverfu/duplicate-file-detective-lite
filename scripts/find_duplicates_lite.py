#!/usr/bin/env python3
"""Read-only duplicate detector: size buckets plus SHA-256, CSV output only."""

import argparse
import csv
import hashlib
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

CHUNK = 1024 * 1024


def hash_file(path, expected_size):
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(CHUNK)
            if not chunk:
                break
            digest.update(chunk)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise OSError("文件在读取期间发生变化")
    if after.st_size != expected_size:
        raise OSError("文件大小在扫描期间发生变化")
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description="只读查找内容完全相同的文件")
    parser.add_argument("folder", help="待扫描文件夹")
    parser.add_argument("--output", required=True, help="CSV 输出目录")
    args = parser.parse_args()

    root = Path(args.folder).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    if not root.is_dir():
        print(f"错误：目标不是有效文件夹：{root}", file=sys.stderr)
        return 2
    if output == root:
        print("错误：输出目录不能与扫描目录相同", file=sys.stderr)
        return 2
    output.mkdir(parents=True, exist_ok=True)

    by_size = defaultdict(list)
    errors = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        current = Path(dirpath)
        if current.resolve() == output:
            dirnames[:] = []
            continue
        dirnames[:] = [
            name for name in dirnames
            if not name.startswith(".") and not (current / name).is_symlink()
        ]
        for name in filenames:
            if name.startswith("."):
                continue
            path = current / name
            if path.is_symlink():
                continue
            try:
                if path.is_file():
                    size = path.stat().st_size
                    if size > 0:
                        by_size[size].append(path)
            except OSError as exc:
                errors.append({"path": str(path), "error": str(exc)})

    groups = []
    for size, candidates in by_size.items():
        if len(candidates) < 2:
            continue
        by_digest = defaultdict(list)
        for path in candidates:
            try:
                by_digest[hash_file(path, size)].append(path)
            except OSError as exc:
                errors.append({"path": str(path), "error": str(exc)})
        for digest, paths in by_digest.items():
            if len(paths) > 1:
                groups.append({
                    "digest": digest,
                    "size": size,
                    "paths": sorted(paths, key=str),
                })

    groups.sort(key=lambda g: (-(len(g["paths"]) - 1) * g["size"], g["digest"]))
    with (output / "duplicates.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "group_id", "sha256", "size_bytes", "file_count",
            "theoretical_reclaimable_bytes", "file_path",
        ])
        for index, group in enumerate(groups, 1):
            reclaimable = (len(group["paths"]) - 1) * group["size"]
            for path in group["paths"]:
                writer.writerow([
                    f"D{index:04d}", group["digest"], group["size"],
                    len(group["paths"]), reclaimable, str(path),
                ])

    with (output / "errors.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "error"])
        writer.writeheader()
        writer.writerows(errors)

    duplicate_files = sum(len(group["paths"]) for group in groups)
    reclaimable = sum((len(group["paths"]) - 1) * group["size"] for group in groups)
    print(json.dumps({
        "success": True,
        "duplicate_groups": len(groups),
        "duplicate_files": duplicate_files,
        "potential_reclaimable_bytes": reclaimable,
        "error_count": len(errors),
        "output": str(output),
        "read_only": True,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
