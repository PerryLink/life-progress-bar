# 🕐 Life Progress Bar

> Visualize the passage of time and make every day count

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Poetry](https://img.shields.io/badge/poetry-managed-blue.svg)](https://python-poetry.org/)

A minimalist command-line tool that displays your life progress as a visual progress bar. Using "anxiety" as motivation to cherish every moment.

## ✨ Features

- **Visual Progress Bar** - Intuitive display of life progress
- **Color-Coded Stages** - Green → Yellow → Red transitions based on progress
- **Motivational Messages** - Stage-specific reminders to inspire action
- **Lightning Fast** - One command, instant results
- **Precise Calculation** - Age calculated down to the day

## 🚀 Quick Start

### Installation

```bash
pip install git+https://github.com/PerryLink/life-progress-bar.git
```

### Usage

```bash
# Specify birthdate directly
life-progress-bar --birthdate 1990-01-01

# Short form
lpb -b 1990-01-01

# Interactive mode
life-progress-bar
```

### Example Output

```
🕐 人生进度条
人生进度 ████████████████░░░░░░░░░░░░░░░░░░░░ 42.5%

╭─────────── 📊 统计信息 ───────────╮
│                                    │
│ 出生日期: 1990-01-01              │
│ 当前年龄: 34.17 岁                │
│ 已过天数: 12,478 天               │
│ 剩余天数: 16,722 天               │
│ 进度: 42.50%                      │
│                                    │
│ 💡 青春正好,莫负韶华!             │
│                                    │
╰────────────────────────────────────╯
```

## 📖 User Guide

### Date Format Support

The tool accepts multiple date formats:
- `YYYY-MM-DD` (e.g., 1990-01-01)
- `YYYY/MM/DD` (e.g., 1990/01/01)
- `YYYYMMDD` (e.g., 19900101)

### Progress Stages

| Progress | Color | Message |
|---------|------|---------|
| 0-25% | 🟢 Green | Life has just begun, cherish it! |
| 25-50% | 🟢 Green | Youth is now, seize the day! |
| 50-75% | 🟡 Yellow | Life is half over, time waits for none! |
| 75-90% | 🔴 Red | Balance running low, cherish every day! |
| 90-100% | 🔴 Red | The sunset is beautiful, but dusk is near... |

## 📁 Project Structure

```
life-progress-bar/
├── src/
│   └── life_progress_bar/
│       ├── __init__.py          # Version info
│       ├── __main__.py          # Entry point
│       ├── cli.py               # Click CLI interface
│       ├── core.py              # Core calculation logic
│       └── display.py           # Rich display logic
├── .gitignore
├── LICENSE
├── README.md
├── CONTRIBUTING.md
└── pyproject.toml
```

## 🛠️ Tech Stack

- **Python 3.10+** - Core language
- **Click** - CLI framework for elegant command-line interfaces
- **Rich** - Terminal formatting and beautiful progress bars
- **Poetry** - Dependency management and packaging

## 💻 Development

```bash
# Clone the repository
git clone https://github.com/PerryLink/life-progress-bar.git
cd life-progress-bar

# Install dependencies
poetry install

# Run locally
poetry run life-progress-bar -b 1990-01-01
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to contribute to this project.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Copyright 2026 PerryLink (novelnexusai@outlook.com)

## 💡 Inspiration

This project was inspired by the lack of awareness about the passage of time. When we see a concrete progress bar, we feel a greater sense of urgency to do what truly matters.

---

⭐ If this project helps you, please give it a star!

---

# 🕐 人生进度条

> 用可视化的方式感知时间流逝,让每一天都更有意义

[![Python 版本](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Poetry](https://img.shields.io/badge/poetry-managed-blue.svg)](https://python-poetry.org/)

一个简洁的命令行工具,通过进度条展示你的人生进度,用"焦虑感"激励你珍惜时间。

## ✨ 特性

- **可视化进度条** - 直观展示人生进度
- **颜色分级** - 绿色→黄色→红色,随进度变化
- **扎心文案** - 根据不同阶段给出提醒
- **极简设计** - 一条命令,立即查看
- **精确计算** - 精确到天的年龄计算

## 🚀 快速开始

### 安装

```bash
pip install git+https://github.com/PerryLink/life-progress-bar.git
```

### 使用

```bash
# 直接指定出生日期
life-progress-bar --birthdate 1990-01-01

# 简写
lpb -b 1990-01-01

# 交互式输入
life-progress-bar
```

### 示例输出

参见上方英文部分的示例输出。

## 📖 使用指南

### 支持的日期格式

工具支持多种日期格式:
- `YYYY-MM-DD` (例如: 1990-01-01)
- `YYYY/MM/DD` (例如: 1990/01/01)
- `YYYYMMDD` (例如: 19900101)

### 进度分级

| 进度范围 | 颜色 | 提示文案 |
|---------|------|---------|
| 0-25% | 🟢 绿色 | 人生才刚开始,好好珍惜! |
| 25-50% | 🟢 绿色 | 青春正好,莫负韶华! |
| 50-75% | 🟡 黄色 | 人生过半,时不我待! |
| 75-90% | 🔴 红色 | 余额不足,请珍惜每一天! |
| 90-100% | 🔴 红色 | 夕阳无限好,只是近黄昏... |

## 📁 项目结构

```
life-progress-bar/
├── src/
│   └── life_progress_bar/
│       ├── __init__.py          # 版本信息
│       ├── __main__.py          # 入口点
│       ├── cli.py               # Click命令行接口
│       ├── core.py              # 核心计算逻辑
│       └── display.py           # Rich显示逻辑
├── .gitignore
├── LICENSE
├── README.md
├── CONTRIBUTING.md
└── pyproject.toml
```

## 🛠️ 技术栈

- **Python 3.10+** - 核心语言
- **Click** - CLI框架,提供优雅的命令行接口
- **Rich** - 终端格式化和精美的进度条
- **Poetry** - 依赖管理和打包工具

## 💻 开发

```bash
# 克隆仓库
git clone https://github.com/PerryLink/life-progress-bar.git
cd life-progress-bar

# 安装依赖
poetry install

# 本地运行
poetry run life-progress-bar -b 1990-01-01
```

## 🤝 贡献

欢迎贡献! 请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何为本项目做出贡献。

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

版权所有 2026 PerryLink (novelnexusai@outlook.com)

## 💡 灵感来源

这个项目的灵感来自于对时间流逝的感知缺失。我们常常觉得时间还很多,但当看到一个具体的进度条时,会更有紧迫感去做真正重要的事情。

---

⭐ 如果这个项目对你有帮助,请给个 Star!
