[English](README.md) · 简体中文

# T3 Code 主题（Orca 插件）

为 [Orca](https://github.com/stablyai/orca) 打造的中性深色与浅色应用及终端主题，强调高对比度与零偏色。

> **免责声明：** 本插件是**灵感源自 T3 Code 的非官方主题**，与 T3 Code 无任何隶属、背书或维护关系。

## 预览

![预览](assets/preview.png)

## 包含内容

这是一个纯数据插件（`execution: "data"`）——不会运行任何代码，也不申请任何额外权限。

| 类型 | 名称 | 文件 |
| :--- | :--- | :--- |
| 应用主题（深色） | T3 Code Dark | `themes/dark.json` |
| 应用主题（浅色） | T3 Code Light | `themes/light.json` |
| 终端主题（深色） | T3 Code Dark | `terminal/dark.json` |
| 终端主题（浅色） | T3 Code Light | `terminal/light.json` |

### 配色亮点

- **深色模式：** 纯黑背景（`#000000`），分层中性灰用于侧边栏与卡片，柔和文字对比度与清晰可读的蓝色链接（`#8fb8ff`）。
- **浅色模式：** 纯白背景（`#ffffff`），柔和中性灰界面层与边框，深炭色文字（`#171717`）与利落蓝色链接（`#2563eb`）。
- **配套终端配色：** 为深色与浅色模式分别调校的完整 16 色 ANSI 调色板。

## 环境要求

- Orca `>= 1.4.246`

## 安装

### 从 Orca Store 安装

上架 Orca Store 后，搜索 **T3 Code Theme**（`gomez5757`）即可直接在 Orca 中安装。

### 从 GitHub（CLI）安装

```sh
orca plugin install https://github.com/gomez5757/orca-plugin-t3-code-theme
```

### 从本地克隆运行（开发调试）

```sh
git clone https://github.com/gomez5757/orca-plugin-t3-code-theme
cd orca-plugin-t3-code-theme
orca plugin validate .
orca plugin dev watch .
```

结束后按 `Ctrl-C` 即可卸载开发模式插件。

## 自定义

直接编辑 JSON 文件即可调整任意主题令牌或 ANSI 颜色：

- 应用主题变量位于 `themes/dark.json` 与 `themes/light.json`。未填写的变量会由 Orca 根据 `--background` 和 `--foreground` 自动推导。
- 终端配色位于 `terminal/dark.json` 与 `terminal/light.json`。

仓库还附带辅助脚本 `build.py`，可从 OKLCH 调色板源重新生成基础主题与终端 JSON 文件：

```sh
python build.py path/to/palette.json
```

提示：随附的主题文件在生成结果基础上包含少量手工微调（如链接颜色、标签指示器、加粗对话文字和 worktree 分隔线）。重新运行 `build.py` 前请先备份你的修改。

## 验证

```sh
orca plugin validate .
orca plugin inspect .
```

## 许可证

[MIT](LICENSE) © 2026 gomez5757
