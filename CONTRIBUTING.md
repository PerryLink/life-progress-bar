# Contributing to Life Progress Bar

Thank you for your interest in contributing to Life Progress Bar!

## Project Status

This is currently a personal project maintained by [PerryLink](https://github.com/PerryLink). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

## How to Report Issues

If you encounter any bugs or have feature requests, please:

1. Check the [existing issues](https://github.com/PerryLink/life-progress-bar/issues) to avoid duplicates
2. Create a new issue with a clear title and description
3. Include:
   - Your Python version
   - Your operating system
   - Steps to reproduce the issue
   - Expected vs actual behavior
   - Any relevant error messages or screenshots

## Development Environment Setup

### Prerequisites

- Python 3.10 or higher
- Poetry (for dependency management)

### Setup Steps

1. Fork and clone the repository:
```bash
git clone https://github.com/PerryLink/life-progress-bar.git
cd life-progress-bar
```

2. Install Poetry (if not already installed):
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

3. Install dependencies:
```bash
poetry install
```

4. Run the tool locally:
```bash
poetry run life-progress-bar -b 1990-01-01
```

## Code Standards

This project follows [PEP 8](https://peps.python.org/pep-0008/) style guidelines for Python code.

### Key Guidelines

- Use 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black formatter default)
- Use descriptive variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise

### Code Formatting

We recommend using [Black](https://github.com/psf/black) for automatic code formatting:

```bash
poetry add --group dev black
poetry run black src/
```

## Pull Request Process

1. **Create a feature branch**:
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**:
   - Write clean, readable code
   - Follow PEP 8 guidelines
   - Add comments where necessary

3. **Test your changes**:
```bash
poetry run life-progress-bar -b 1990-01-01
```

4. **Commit your changes**:
```bash
git add .
git commit -m "Add: brief description of your changes"
```

5. **Push to your fork**:
```bash
git push origin feature/your-feature-name
```

6. **Create a Pull Request**:
   - Go to the original repository on GitHub
   - Click "New Pull Request"
   - Select your feature branch
   - Provide a clear description of your changes
   - Reference any related issues

### Pull Request Guidelines

- Keep PRs focused on a single feature or fix
- Write clear commit messages
- Update documentation if needed
- Ensure your code passes all checks

## Commit Message Format

Use clear, descriptive commit messages:

- `Add: new feature description`
- `Fix: bug description`
- `Update: improvement description`
- `Docs: documentation changes`
- `Refactor: code restructuring`

## Questions?

If you have any questions about contributing, feel free to:
- Open an issue for discussion
- Contact the maintainer at novelnexusai@outlook.com

---

Thank you for contributing to Life Progress Bar! 🎉

---

# 贡献指南

感谢你对 Life Progress Bar 项目的关注!

## 项目状态

这是一个由 [PerryLink](https://github.com/PerryLink) 个人维护的项目。虽然欢迎贡献,但请注意这个项目主要由一个人开发和维护。

## 如何报告问题

如果你遇到任何 bug 或有功能建议,请:

1. 检查[现有 issues](https://github.com/PerryLink/life-progress-bar/issues) 避免重复
2. 创建新 issue,提供清晰的标题和描述
3. 包含以下信息:
   - Python 版本
   - 操作系统
   - 重现问题的步骤
   - 期望行为 vs 实际行为
   - 相关错误信息或截图

## 开发环境搭建

### 前置要求

- Python 3.10 或更高版本
- Poetry (依赖管理工具)

### 搭建步骤

1. Fork 并克隆仓库:
```bash
git clone https://github.com/PerryLink/life-progress-bar.git
cd life-progress-bar
```

2. 安装 Poetry (如果尚未安装):
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

3. 安装依赖:
```bash
poetry install
```

4. 本地运行:
```bash
poetry run life-progress-bar -b 1990-01-01
```

## 代码规范

本项目遵循 [PEP 8](https://peps.python.org/pep-0008/) Python 代码风格指南。

### 关键规范

- 使用 4 个空格缩进(不使用 tab)
- 最大行长度: 88 字符 (Black 格式化工具默认值)
- 使用描述性的变量和函数名
- 为函数和类添加文档字符串
- 保持函数专注和简洁

### 代码格式化

推荐使用 [Black](https://github.com/psf/black) 进行自动代码格式化:

```bash
poetry add --group dev black
poetry run black src/
```

## Pull Request 流程

1. **创建功能分支**:
```bash
git checkout -b feature/your-feature-name
```

2. **进行修改**:
   - 编写清晰、可读的代码
   - 遵循 PEP 8 规范
   - 在必要处添加注释

3. **测试修改**:
```bash
poetry run life-progress-bar -b 1990-01-01
```

4. **提交修改**:
```bash
git add .
git commit -m "Add: 简要描述你的修改"
```

5. **推送到你的 fork**:
```bash
git push origin feature/your-feature-name
```

6. **创建 Pull Request**:
   - 访问 GitHub 上的原始仓库
   - 点击 "New Pull Request"
   - 选择你的功能分支
   - 提供清晰的修改描述
   - 引用相关的 issues

### Pull Request 指南

- 保持 PR 专注于单一功能或修复
- 编写清晰的提交信息
- 如需要,更新文档
- 确保代码通过所有检查

## 提交信息格式

使用清晰、描述性的提交信息:

- `Add: 新功能描述`
- `Fix: bug 描述`
- `Update: 改进描述`
- `Docs: 文档修改`
- `Refactor: 代码重构`

## 有问题?

如果你对贡献有任何疑问,欢迎:
- 开启 issue 进行讨论
- 联系维护者: novelnexusai@outlook.com

---

感谢你为 Life Progress Bar 做出贡献! 🎉
