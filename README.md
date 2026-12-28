# demo-tool

> 一句话说清它解决什么麻烦：把杂乱的文件名、标题批量规范成可排序的小写短横线格式。

[![CI](https://github.com/hanshuiyinsuo/demo-tool/actions/workflows/ci.yml/badge.svg)](https://github.com/hanshuiyinsuo/demo-tool/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## 为什么需要它

从微信、网盘、扫描仪导出的文件，名字常常是 `扫描件 001 最终版(2).PDF` 这样，排序混乱、搜索困难。这个工具把任意标题压成稳定、可排序、跨平台安全的文件名主干。

## 5 分钟跑起来

```bash
git clone https://github.com/hanshuiyinsuo/demo-tool.git
cd demo-tool
pip install -e ".[dev]"
demo-tool "扫描件 001 最终版(2).PDF"
```

输出：

```
扫描件-001-最终版-2.pdf
```

## 用法

```bash
# 单个
demo-tool "Quarterly Report 2026 Q4!.xlsx"

# 批量：打印目录下所有文件的目标名，不实际改名
demo-tool --dry-run ./some-dir
```

## 效果对比

| 原始文件名 | 处理后 |
| --- | --- |
| `扫描件 001 最终版(2).PDF` | `扫描件-001-最终版-2.pdf` |
| `Quarterly Report 2026 Q4!.xlsx` | `quarterly-report-2026-q4.xlsx` |
| `___a   b___` | `a-b` |

## 已知限制

- 只处理文件名主干，不改扩展名以外的内容
- 超过 `max_length`（默认 60 字符）会被截断

## 开发

```bash
pip install -e ".[dev]"
ruff check .
pytest -q
```

## 许可证

MIT，见 [LICENSE](LICENSE)。