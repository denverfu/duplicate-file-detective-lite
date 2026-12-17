---
name: duplicate-file-detective-lite
description: Read-only local duplicate file detection using size buckets and SHA-256, with CSV reports. Use when organizing Downloads, photos, documents, installers, or archives, or before disk cleanup and deduplication, especially when the user requires no uploads, deletion, moves, or changes to source files.
---

# Duplicate File Detective Lite

A free, read-only workflow for finding byte-identical files in a user-specified local folder and producing evidence the user can review before cleanup.

## When to Use This Skill

- Find duplicate photos, documents, installers, or backups with different filenames.
- Audit a Downloads folder or archive before disk cleanup or deduplication.
- Produce a CSV list of exact duplicates without uploading or changing files.

## What This Skill Does

1. **Limits scope**: Scans only the selected folder and skips hidden paths and symlinks.
2. **Verifies content**: Groups candidates by size and verifies exact matches with SHA-256.
3. **Reports results**: Writes `duplicates.csv` with groups, hashes, sizes, paths, and estimated duplicate usage.
4. **Discloses failures**: Writes `errors.csv` for unreadable files and files changed during scanning.
5. **Preserves originals**: Never uploads, deletes, moves, renames, or modifies source files.

## How to Use

### Basic Usage

> Check my Downloads folder for identical files, but do not delete anything.

Run from this skill directory, replacing the paths with the user's selected folders:

```bash
python3 scripts/find_duplicates_lite.py "<待扫描文件夹>" --output "<报告输出目录>"
```

### Advanced Usage

Review the generated files instead of asking the agent to choose files for deletion:

- `duplicates.csv`: Complete duplicate groups and file paths.
- `errors.csv`: Files not fully inspected; disclose these limitations to the user.
- Terminal JSON summary: Duplicate groups, duplicate files, estimated duplicate usage, and error count.

## Example

**User**: "检查我的下载目录，看看有哪些内容完全相同的文件，但不要删除任何东西。"

**Run**:

```bash
python3 scripts/find_duplicates_lite.py "~/Downloads" --output "./duplicate-report"
```

**Output**:

```json
{
  "success": true,
  "duplicate_groups": 3,
  "duplicate_files": 7,
  "potential_reclaimable_bytes": 13571,
  "error_count": 0,
  "read_only": true
}
```

**Credit:** Original workflow and implementation by [@denverfu](https://github.com/denverfu), released under MIT.

## Tips

- Treat “potential reclaimable bytes” as an estimate, not space already freed.
- Stop after delivering the CSV and summary unless the user gives a new instruction.
- Do not recommend a specific file for deletion based only on its name or path.
- The full report edition adds HTML and JSON reports plus filtering options; see the [project page](https://github.com/denverfu/duplicate-file-detective-lite).

## Common Use Cases

- Organizing Downloads and desktop folders.
- Auditing photo and document archives before backup.
- Creating an evidence list before manual deduplication.
