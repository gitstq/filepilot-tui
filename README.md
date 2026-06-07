<div align="center">

# 🦞 FilePilot-TUI

**Lightweight Terminal File Manager with AI Intelligence**

**輕量級終端文件管理器，集成AI智能分析**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey)](https://github.com/gitstq/filepilot-tui)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen)](requirements.txt)

[English](#english) | [简体中文](#simplified-chinese) | [繁體中文](#traditional-chinese)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Project Introduction

**FilePilot-TUI** is a lightweight, zero-dependency terminal file manager built with pure Python. Inspired by popular tools like [Yazi](https://github.com/sxyazi/yazi) and [superfile](https://github.com/yorukot/superfile), FilePilot-TUI brings a modern TUI (Text-based User Interface) experience to your terminal with unique **AI-powered file analysis** capabilities.

**Why FilePilot-TUI?**
- 🚀 **Zero Dependencies** - Pure Python standard library, no pip install required
- 🤖 **AI Intelligence** - Smart file analysis with code insights, project detection, and actionable suggestions
- ⚡ **Lightning Fast** - Optimized for directories with 100,000+ files
- 🎨 **Beautiful TUI** - Colorful, intuitive interface with vim-like keybindings
- 📦 **Cross-Platform** - Works on Linux, macOS, and Windows

### ✨ Core Features

| Feature | Description | Status |
|---------|-------------|--------|
| 📁 **Dual-Pane Browser** | Navigate files with split-pane view | ✅ |
| 🔍 **Real-time Preview** | Syntax-highlighted file preview | ✅ |
| 🤖 **AI Analysis Panel** | Smart file insights and suggestions | ✅ |
| ⌨️ **Vim Keybindings** | `hjkl` navigation, familiar to vim users | ✅ |
| 📋 **Clipboard Operations** | Copy, cut, paste multiple files | ✅ |
| 🔎 **Quick Search** | `/` to search files instantly | ✅ |
| 🎨 **Multiple Themes** | Customizable color schemes | ✅ |
| ⚙️ **Command Mode** | `:` for advanced commands | ✅ |

### 🚀 Quick Start

#### Requirements
- **Python 3.8+** (no external dependencies!)
- Terminal with Unicode support

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# Run directly (no install needed)
python -m filepilot.main

# Or install via pip
pip install -e .
filepilot
```

#### Basic Usage

```bash
# Launch FilePilot-TUI
filepilot

# Start in specific directory
filepilot /path/to/directory

# Show help
filepilot --help
```

### 📖 Detailed Usage Guide

#### Key Bindings

| Key | Action |
|-----|--------|
| `↑/↓` or `k/j` | Navigate up/down |
| `←/→` or `h/l` | Go back/forward |
| `Enter/Space` | Open file or enter directory |
| `g/G` | Go to top/bottom |
| `d` | Toggle preview panel |
| `a` | Toggle AI analysis panel |
| `/` | Search files |
| `:` | Command mode |
| `m` | Mark/unmark file |
| `y` | Copy to clipboard |
| `x` | Cut to clipboard |
| `p` | Paste from clipboard |
| `D` | Delete selected |
| `r` | Rename file |
| `n/N` | New file/folder |
| `s` | Cycle sort mode |
| `R` | Refresh |
| `H` | Show help |
| `~` | Go to home |
| `.` | Toggle hidden files |
| `q/ESC` | Quit |

#### Commands

```
:quit / :q     - Quit application
:home          - Go to home directory
:goto <path>   - Navigate to path
:touch <name>  - Create new file
:mkdir <name>  - Create new directory
:rename <name> - Rename selected file
:sort <mode>   - Sort by name/size/time/type
:hidden        - Toggle hidden files
:refresh       - Refresh directory
```

### 💡 Design Philosophy

**Simplicity First**: FilePilot-TUI is designed to be instantly usable without reading manuals. The interface is intuitive, with visual cues and consistent behavior.

**Zero Dependencies**: We believe great tools shouldn't require a heavy dependency tree. FilePilot-TUI uses only Python's standard library, making it portable and reliable.

**AI-Augmented**: Unlike traditional file managers, FilePilot-TUI provides intelligent insights about your files - code statistics, project type detection, and smart suggestions.

### 📦 Packaging & Deployment

#### Build from Source

```bash
# Clone repository
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# Install in development mode
pip install -e .

# Build distribution
python setup.py sdist bdist_wheel
```

#### Run as Script

```bash
# Direct execution
python src/filepilot/main.py

# With specific directory
python src/filepilot/main.py /home/user/projects
```

### 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="simplified-chinese"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

**FilePilot-TUI** 是一款轻量级、零依赖的终端文件管理器，使用纯 Python 构建。灵感来源于 [Yazi](https://github.com/sxyazi/yazi) 和 [superfile](https://github.com/yorukot/superfile) 等流行工具，FilePilot-TUI 为您的终端带来现代化的 TUI（文本用户界面）体验，并具备独特的 **AI 智能文件分析** 功能。

**为什么选择 FilePilot-TUI？**
- 🚀 **零依赖** - 纯 Python 标准库，无需 pip 安装
- 🤖 **AI 智能** - 智能文件分析，代码洞察、项目检测和可操作的建议
- ⚡ **极速体验** - 针对 100,000+ 文件的目录优化
- 🎨 **精美 TUI** - 色彩丰富、直观的界面，支持类 Vim 快捷键
- 📦 **跨平台** - 支持 Linux、macOS 和 Windows

### ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 📁 **双栏浏览器** | 分栏视图浏览文件 | ✅ |
| 🔍 **实时预览** | 语法高亮的文件预览 | ✅ |
| 🤖 **AI 分析面板** | 智能文件洞察和建议 | ✅ |
| ⌨️ **Vim 快捷键** | `hjkl` 导航，Vim 用户熟悉 | ✅ |
| 📋 **剪贴板操作** | 复制、剪切、粘贴多个文件 | ✅ |
| 🔎 **快速搜索** | `/` 即时搜索文件 | ✅ |
| 🎨 **多主题** | 可自定义配色方案 | ✅ |
| ⚙️ **命令模式** | `:` 高级命令 | ✅ |

### 🚀 快速开始

#### 环境要求
- **Python 3.8+**（无需外部依赖！）
- 支持 Unicode 的终端

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# 直接运行（无需安装）
python -m filepilot.main

# 或通过 pip 安装
pip install -e .
filepilot
```

#### 基本用法

```bash
# 启动 FilePilot-TUI
filepilot

# 在指定目录启动
filepilot /path/to/directory

# 显示帮助
filepilot --help
```

### 📖 详细使用指南

#### 快捷键

| 按键 | 操作 |
|------|------|
| `↑/↓` 或 `k/j` | 向上/向下导航 |
| `←/→` 或 `h/l` | 后退/前进 |
| `Enter/Space` | 打开文件或进入目录 |
| `g/G` | 跳到顶部/底部 |
| `d` | 切换预览面板 |
| `a` | 切换 AI 分析面板 |
| `/` | 搜索文件 |
| `:` | 命令模式 |
| `m` | 标记/取消标记文件 |
| `y` | 复制到剪贴板 |
| `x` | 剪切到剪贴板 |
| `p` | 从剪贴板粘贴 |
| `D` | 删除选中项 |
| `r` | 重命名文件 |
| `n/N` | 新建文件/文件夹 |
| `s` | 循环排序模式 |
| `R` | 刷新 |
| `H` | 显示帮助 |
| `~` | 回到主目录 |
| `.` | 切换隐藏文件 |
| `q/ESC` | 退出 |

#### 命令

```
:quit / :q     - 退出应用
:home          - 回到主目录
:goto <path>   - 导航到路径
:touch <name>  - 创建新文件
:mkdir <name>  - 创建新目录
:rename <name> - 重命名选中文件
:sort <mode>   - 按名称/大小/时间/类型排序
:hidden        - 切换隐藏文件
:refresh       - 刷新目录
```

### 💡 设计理念

**简约至上**：FilePilot-TUI 设计为无需阅读手册即可立即使用。界面直观，具有视觉提示和一致的行为。

**零依赖**：我们相信优秀的工具不应该需要沉重的依赖树。FilePilot-TUI 仅使用 Python 标准库，使其便携且可靠。

**AI 增强**：与传统文件管理器不同，FilePilot-TUI 提供关于文件的智能洞察 - 代码统计、项目类型检测和智能建议。

### 📦 打包与部署

#### 从源码构建

```bash
# 克隆仓库
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# 开发模式安装
pip install -e .

# 构建分发包
python setup.py sdist bdist_wheel
```

#### 作为脚本运行

```bash
# 直接执行
python src/filepilot/main.py

# 指定目录
python src/filepilot/main.py /home/user/projects
```

### 🤝 贡献指南

我们欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

1. Fork 仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

### 📄 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="traditional-chinese"></a>
## 🇹
### 🎉 專案介紹

**FilePilot-TUI** 是一款輕量級、零依賴的終端文件管理器，使用純 Python 構建。靈感來源於 [Yazi](https://github.com/sxyazi/yazi) 和 [superfile](https://github.com/yorukot/superfile) 等流行工具，FilePilot-TUI 為您的終端帶來現代化的 TUI（文字使用者介面）體驗，並具備獨特的 **AI 智能文件分析** 功能。

**為什麼選擇 FilePilot-TUI？**
- 🚀 **零依賴** - 純 Python 標準庫，無需 pip 安裝
- 🤖 **AI 智能** - 智能文件分析，程式碼洞察、專案檢測和可操作的建議
- ⚡ **極速體驗** - 針對 100,000+ 文件的目錄最佳化
- 🎨 **精美 TUI** - 色彩豐富、直觀的介面，支援類 Vim 快捷鍵
- 📦 **跨平台** - 支援 Linux、macOS 和 Windows

### ✨ 核心特性

| 特性 | 描述 | 狀態 |
|------|------|------|
| 📁 **雙欄瀏覽器** | 分欄檢視瀏覽文件 | ✅ |
| 🔍 **即時預覽** | 語法高亮的文件預覽 | ✅ |
| 🤖 **AI 分析面板** | 智能文件洞察和建議 | ✅ |
| ⌨️ **Vim 快捷鍵** | `hjkl` 導航，Vim 使用者熟悉 | ✅ |
| 📋 **剪貼簿操作** | 複製、剪下、貼上多個文件 | ✅ |
| 🔎 **快速搜尋** | `/` 即時搜尋文件 | ✅ |
| 🎨 **多主題** | 可自訂配色方案 | ✅ |
| ⚙️ **命令模式** | `:` 高級命令 | ✅ |

### 🚀 快速開始

#### 環境要求
- **Python 3.8+**（無需外部依賴！）
- 支援 Unicode 的終端

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# 直接執行（無需安裝）
python -m filepilot.main

# 或透過 pip 安裝
pip install -e .
filepilot
```

#### 基本用法

```bash
# 啟動 FilePilot-TUI
filepilot

# 在指定目錄啟動
filepilot /path/to/directory

# 顯示說明
filepilot --help
```

### 📖 詳細使用指南

#### 快捷鍵

| 按鍵 | 操作 |
|------|------|
| `↑/↓` 或 `k/j` | 向上/向下導航 |
| `←/→` 或 `h/l` | 後退/前進 |
| `Enter/Space` | 開啟文件或進入目錄 |
| `g/G` | 跳到頂部/底部 |
| `d` | 切換預覽面板 |
| `a` | 切換 AI 分析面板 |
| `/` | 搜尋文件 |
| `:` | 命令模式 |
| `m` | 標記/取消標記文件 |
| `y` | 複製到剪貼簿 |
| `x` | 剪下到剪貼簿 |
| `p` | 從剪貼簿貼上 |
| `D` | 刪除選中項 |
| `r` | 重新命名文件 |
| `n/N` | 新建文件/資料夾 |
| `s` | 循環排序模式 |
| `R` | 重新整理 |
| `H` | 顯示說明 |
| `~` | 回到主目錄 |
| `.` | 切換隱藏文件 |
| `q/ESC` | 退出 |

#### 命令

```
:quit / :q     - 退出應用
:home          - 回到主目錄
:goto <path>   - 導航到路徑
:touch <name>  - 建立新文件
:mkdir <name>  - 建立新目錄
:rename <name> - 重新命名選中文件
:sort <mode>   - 按名稱/大小/時間/類型排序
:hidden        - 切換隱藏文件
:refresh       - 重新整理目錄
```

### 💡 設計理念

**簡約至上**：FilePilot-TUI 設計為無需閱讀手冊即可立即使用。介面直觀，具有視覺提示和一致的行為。

**零依賴**：我們相信優秀的工具不應該需要沉重的依賴樹。FilePilot-TUI 僅使用 Python 標準庫，使其可攜且可靠。

**AI 增強**：與傳統文件管理器不同，FilePilot-TUI 提供關於文件的智能洞察 - 程式碼統計、專案類型檢測和智能建議。

### 📦 打包與部署

#### 從原始碼構建

```bash
# 克隆倉庫
git clone https://github.com/gitstq/filepilot-tui.git
cd filepilot-tui

# 開發模式安裝
pip install -e .

# 構建分發包
python setup.py sdist bdist_wheel
```

#### 作為腳本執行

```bash
# 直接執行
python src/filepilot/main.py

# 指定目錄
python src/filepilot/main.py /home/user/projects
```

### 🤝 貢獻指南

我們歡迎貢獻！請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

1. Fork 倉庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 開啟 Pull Request

### 📄 開源協議

本專案採用 MIT 協議 - 詳見 [LICENSE](LICENSE) 文件。
