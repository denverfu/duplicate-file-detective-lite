---
name: duplicate-file-detective-lite
description: 免费、只读地扫描本地文件夹，按文件内容 SHA-256 查找完全重复的文件并生成 CSV 清单。用于整理下载目录、查找重复照片/文档/安装包、磁盘清理前审计、批量去重前生成清单时；不用于自动删除、移动、覆盖或上传原文件。
---

# 重复文件侦探·体验版

## 能力

1. 递归扫描用户指定的文件夹，默认跳过隐藏文件、隐藏目录和符号链接。
2. 先按文件大小分组，再以 SHA-256 校验内容，避免仅凭文件名误判。
3. 生成 `duplicates.csv`，列出分组、内容摘要、文件大小、份数、理论重复占用和路径。
4. 生成 `errors.csv`，列出无法读取或扫描期间发生变化的文件。

## 使用方法

确认目标文件夹和输出目录后运行：

```bash
python3 scripts/find_duplicates_lite.py "<待扫描文件夹>" --output "<报告输出目录>"
```

仅依赖 Python 3 标准库。扫描完成后，向用户报告重复组数、重复文件数、理论重复占用和异常数量，并提供 CSV 位置。

## 示例

**用户**：“检查我的下载目录，看看有哪些内容完全相同的文件，但不要删除任何东西。”

**执行**：

```bash
python3 scripts/find_duplicates_lite.py "~/Downloads" --output "./duplicate-report"
```

**输出**：

- `duplicates.csv`：完整重复分组清单；
- `errors.csv`：未能完成检测的文件；
- 终端摘要：重复组数、重复文件数和理论重复占用。

## 安全边界

- 不上传、删除、移动、重命名或修改源文件。
- 不扫描用户未指定的目录，不跟随符号链接。
- “理论重复占用”只是每组保留一份后的估算，不表示已经释放空间。
- 交付清单后停止；没有用户新的明确指令，不建议删除具体文件。

完整版另提供 HTML 可视化报告、JSON 摘要、排除规则、隐藏文件和文件大小筛选，项目主页见：[duplicate-file-detective-lite](https://github.com/denverfu/duplicate-file-detective-lite)。
