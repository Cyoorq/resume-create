# Resume Create

这是一个简单的工具，用于将 Markdown 格式的个人简历转换为美观的 HTML 格式。本项目使用 [uv](https://github.com/astral-sh/uv) 管理依赖。

## 功能

- 将 Markdown 文件转换为 HTML。
- 支持自定义 CSS 样式。
- 快速生成，易于定制。
- 使用 `uv` 进行现代化的包管理。

## 安装

首先，确保你已经安装了 `uv`。如果尚未安装，可以访问 [uv 官网](https://docs.astral.sh/uv/getting-started/installation/) 查看安装指南。

克隆仓库并同步依赖：

```bash
git clone https://github.com/ruyu/resume-create.git
cd resume-create
uv sync
```

## 使用方法

1. 编辑 `resume.md`，填入你的个人简历内容。
2. （可选）修改 `style.css` 来自定义样式。
3. 运行转换脚本：

```bash
uv run convert.py
```

转换后的 HTML 文件将保存为 `resume.html`。

## 目录结构

- `convert.py`: 核心转换脚本。
- `resume.md`: 你的简历 Markdown 文件。
- `style.css`: 简历的 CSS 样式文件。
- `template.html`: HTML 模板文件。
- `pyproject.toml`: 项目配置文件和依赖说明。

## 许可证

本项目采用 [MIT 许可证](LICENSE)。
