# Duplicate File Detective Lite｜重复文件侦探·体验版

免费、只读的本地重复文件检测 Skill。按文件内容而不是文件名，找出完全相同的文件并生成 CSV 清单。

Free and read-only: find byte-identical files in a local folder and export duplicate groups to CSV. No uploads, deletion, third-party packages, or external services.

## 安装

```bash
npx -y skills add denverfu/duplicate-file-detective-lite
```

也可以直接下载本仓库中的 `SKILL.md` 和 `scripts/`，放入你的 Agent 技能目录。

## 使用

对 Agent 说：

> 检查我的下载目录，列出内容完全相同的文件，但不要删除任何东西。

或直接运行：

```bash
python3 scripts/find_duplicates_lite.py "<待扫描文件夹>" --output "<报告输出目录>"
```

输出：

- `duplicates.csv`：重复分组、SHA-256、大小、份数、理论重复占用和路径；
- `errors.csv`：无法读取或扫描期间发生变化的文件；
- 终端摘要：重复组数、重复文件数、理论重复占用和异常数。

## 安全边界

- 只扫描用户指定的文件夹；
- 默认跳过隐藏文件、隐藏目录和符号链接；
- 不上传、删除、移动、重命名或修改源文件；
- 理论重复占用只是估算，不表示已经释放空间。

## 免费版与完整版

| 能力 | 免费体验版 | SkillPay 完整版 |
| --- | --- | --- |
| 按内容查重并生成 CSV | 支持 | 支持 |
| 读取异常清单 | 支持 | 支持 |
| HTML 可视化报告 | — | 支持 |
| JSON 机器可读摘要 | — | 支持 |
| 排除规则、隐藏文件和大小筛选 | — | 支持 |

完整版获取：[支付宝 SkillPay 商品入口](https://skillpay.alipay.com/public/dfu)

真实效果演示：[duplicate-file-detective-demo](https://github.com/denverfu/duplicate-file-detective-demo)

## 许可

MIT，见 [LICENSE](LICENSE)。
