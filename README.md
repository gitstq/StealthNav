<p align="center">
  <a href="#简体中文">简体中文</a> &nbsp;|&nbsp;
  <a href="#繁體中文">繁體中文</a> &nbsp;|&nbsp;
  <a href="#english">English</a>
</p>

---

<h1 align="center">
  <img src="https://img.shields.io/badge/version-v1.0.0-blue.svg" alt="version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="license" />
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen.svg" alt="zero dependencies" />
</h1>

<p align="center">
  <strong>StealthNav</strong> — 轻量级浏览器指纹分析与反检测引擎<br/>
  <em>Lightweight Browser Fingerprint Analysis & Anti-Detection Engine</em>
</p>

---

<a id="简体中文"></a>

# 🎉 项目介绍

> **你的浏览器比你想象的更"透明"。**

StealthNav 是一款**轻量级浏览器指纹分析与反检测引擎**，旨在帮助开发者、安全研究人员和隐私爱好者深入了解浏览器指纹追踪的工作原理，并获取切实可行的反检测建议。

在当今互联网环境中，即使你不使用 Cookie，网站依然可以通过 **Canvas 指纹、WebGL 渲染、AudioContext 音频特征、字体枚举** 等 30 余种信号来唯一标识你的浏览器。StealthNav 的使命就是**让这些隐形的追踪手段无所遁形**。

### 为什么选择 StealthNav？

- **零外部依赖** — 纯 Python 标准库实现，`pip install` 即用，不引入任何第三方包
- **全面覆盖** — 采集 30+ 指纹信号，涵盖主流追踪手段
- **智能分析** — 基于信息熵计算唯一性评分，自动判定风险等级
- **实用建议** — 针对每个高风险信号给出具体的缓解方案
- **多格式输出** — 支持 JSON / HTML / Markdown / Text 四种报告格式

---

# ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 🔍 **浏览器指纹采集** | 采集 **30+** 指纹信号，包括 User-Agent、Canvas、WebGL、Audio、字体列表、插件、时区、语言偏好、硬件信息等 |
| 📊 **唯一性评分** | 基于信息熵分析，计算指纹唯一性百分比，自动划分风险等级（低 / 中 / 高 / 极高） |
| 🛡️ **反检测建议** | 针对每个高风险信号，生成**具体、可操作**的缓解建议，而非泛泛而谈 |
| 📝 **多格式报告** | 支持 **JSON / HTML / Markdown / Text** 四种输出格式，适配不同使用场景 |
| ⚖️ **指纹对比** | 支持两个指纹文件的深度对比分析，快速定位差异信号 |
| 📦 **零依赖** | 纯 Python 标准库实现，无需安装任何第三方包，`pip install` 一键搞定 |

---

# 🚀 快速开始

## 环境要求

- **Python** >= 3.8
- **操作系统**：Windows / macOS / Linux 均可
- **网络**：无需联网，完全离线运行

## 安装步骤

```bash
# 从 PyPI 安装（推荐）
pip install stealthnav

# 从源码安装
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## 命令示例

```bash
# 扫描当前环境，输出完整指纹报告
stealthnav scan

# 导出为 JSON 格式
stealthnav scan -f json

# 生成 HTML 报告并保存到文件
stealthnav scan -f html -o report.html

# 静默模式 — 仅显示唯一性评分
stealthnav scan --quiet

# 对比两个指纹文件
stealthnav compare fingerprint1.json fingerprint2.json

# 列出所有采集的信号类型
stealthnav signals
```

---

# 📖 详细使用指南

## 子命令一览

### `scan` — 指纹扫描

核心命令，扫描当前浏览器环境的指纹信息并生成报告。

```bash
stealthnav scan [选项]
```

| 参数 | 缩写 | 说明 | 默认值 |
|------|------|------|--------|
| `--format` | `-f` | 输出格式：`json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | 输出文件路径（不指定则输出到终端） | 标准输出 |
| `--quiet` | `-q` | 静默模式，仅显示唯一性评分 | 关闭 |
| `--verbose` | `-v` | 详细模式，展示每个信号的采集过程 | 关闭 |

**使用场景：**

```bash
# 场景一：日常隐私检测
stealthnav scan

# 场景二：生成报告用于存档
stealthnav scan -f json -o my_fingerprint.json

# 场景三：生成美观的 HTML 报告分享给团队
stealthnav scan -f html -o privacy_report.html

# 场景四：快速查看评分，不关心细节
stealthnav scan --quiet

# 场景五：调试模式，排查采集问题
stealthnav scan --verbose
```

### `compare` — 指纹对比

对比两个指纹文件，输出差异分析。

```bash
stealthnav compare <文件1> <文件2> [选项]
```

| 参数 | 缩写 | 说明 | 默认值 |
|------|------|------|--------|
| `--format` | `-f` | 输出格式：`json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | 输出文件路径 | 标准输出 |

**使用场景：**

```bash
# 场景一：对比不同浏览器的指纹差异
stealthnav compare chrome_fp.json firefox_fp.json

# 场景二：对比反检测前后的效果
stealthnav compare before.json after.json -f html -o comparison.html
```

### `signals` — 信号列表

列出 StealthNav 支持采集的所有指纹信号类型。

```bash
stealthnav signals
```

输出示例：

```
StealthNav 支持的指纹信号 (共 32 项):

  1. user_agent       — 用户代理字符串
  2. canvas           — Canvas 2D 渲染指纹
  3. webgl            — WebGL 渲染器与供应商信息
  4. audio            — AudioContext 音频指纹
  5. fonts            — 系统已安装字体列表
  6. plugins          — 浏览器插件列表
  7. timezone         — 系统时区
  8. language         — 语言偏好设置
  9. hardware         — 硬件并发数与设备内存
  ...
```

## 评分体系说明

StealthNav 基于信息熵理论计算指纹唯一性：

| 风险等级 | 唯一性范围 | 含义 |
|----------|-----------|------|
| 🟢 低风险 | 0% — 30% | 你的指纹较为常见，难以被唯一追踪 |
| 🟡 中风险 | 30% — 60% | 你的指纹具有一定辨识度，存在被追踪的可能 |
| 🟠 高风险 | 60% — 85% | 你的指纹高度独特，被精准追踪的概率很大 |
| 🔴 极高风险 | 85% — 100% | 你的指纹几乎独一无二，强烈建议采取反检测措施 |

---

# 💡 设计思路与迭代规划

## 设计理念

StealthNav 的设计遵循三大原则：

1. **零依赖哲学** — 不引入任何第三方库，降低供应链风险，确保在任何 Python 环境中都能稳定运行
2. **实用主义** — 不止于"发现问题"，更要"解决问题"。每个高风险信号都附带具体的缓解建议
3. **隐私优先** — 所有计算均在本地完成，不发送任何数据到外部服务器

## 架构概览

```
stealthnav/
├── cli/                # 命令行接口
│   ├── scan.py         #   scan 子命令
│   ├── compare.py      #   compare 子命令
│   └── signals.py      #   signals 子命令
├── core/
│   ├── collector.py    #   指纹采集引擎
│   ├── analyzer.py     #   唯一性分析引擎
│   └── advisor.py      #   反检测建议生成器
├── exporters/
│   ├── json_exporter.py
│   ├── html_exporter.py
│   ├── markdown_exporter.py
│   └── text_exporter.py
└── signals/            #   各类指纹信号采集器
    ├── user_agent.py
    ├── canvas.py
    ├── webgl.py
    ├── audio.py
    └── ...
```

## 迭代规划

- [x] **v1.0.0** — 核心功能发布：指纹采集、唯一性评分、多格式报告、指纹对比
- [ ] **v1.1.0** — 新增浏览器扩展集成，支持实时指纹监控
- [ ] **v1.2.0** — 新增自动化反检测配置生成（一键生成浏览器启动参数）
- [ ] **v2.0.0** — 引入指纹数据库，支持与全球指纹分布进行对比
- [ ] **v2.1.0** — 支持 CI/CD 集成，在自动化测试中检测指纹一致性

---

# 📦 安装与部署指南

## 方式一：PyPI 安装（推荐）

```bash
pip install stealthnav
```

## 方式二：从源码安装

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## 方式三：开发模式安装

如果你希望参与开发，建议使用可编辑模式安装：

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install -e .
```

## 验证安装

```bash
stealthnav --version
# 输出: StealthNav v1.0.0

stealthnav signals
# 列出所有支持的指纹信号
```

## 卸载

```bash
pip uninstall stealthnav
```

---

# 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论你是提交 Bug 报告、改进文档，还是贡献代码，都是对项目的巨大支持。

## 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交更改：`git commit -m "feat: 添加你的功能描述"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

## 提交规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

| 类型 | 说明 |
|------|------|
| `feat` | 新功能 |
| `fix` | Bug 修复 |
| `docs` | 文档更新 |
| `style` | 代码格式调整（不影响逻辑） |
| `refactor` | 代码重构 |
| `test` | 测试相关 |
| `chore` | 构建/工具链相关 |

## 行为准则

- 尊重每一位贡献者
- 保持友好的沟通氛围
- 代码变更需附带相应的测试
- 文档与代码同步更新

---

# 📄 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="繁體中文"></a>

# 🎉 專案介紹

> **你的瀏覽器比你想像的更「透明」。**

StealthNav 是一款**輕量級瀏覽器指紋分析與反偵測引擎**，旨在幫助開發者、安全研究人員和隱私愛好者深入理解瀏覽器指紋追蹤的運作原理，並獲取切實可行的反偵測建議。

在當今網際網路環境中，即使你不使用 Cookie，網站依然可以透過 **Canvas 指紋、WebGL 渲染、AudioContext 音訊特徵、字型列舉** 等 30 餘種訊號來唯一標識你的瀏覽器。StealthNav 的使命就是**讓這些隱形的追蹤手段無所遁形**。

### 為什麼選擇 StealthNav？

- **零外部依賴** — 純 Python 標準函式庫實作，`pip install` 即用，不引入任何第三方套件
- **全面覆蓋** — 採集 30+ 指紋訊號，涵蓋主流追蹤手段
- **智慧分析** — 基於資訊熵計算唯一性評分，自動判定風險等級
- **實用建議** — 針對每個高風險訊號給出具體的緩解方案
- **多格式輸出** — 支援 JSON / HTML / Markdown / Text 四種報告格式

---

# ✨ 核心特性

| 特性 | 說明 |
|------|------|
| 🔍 **瀏覽器指紋採集** | 採集 **30+** 指紋訊號，包括 User-Agent、Canvas、WebGL、Audio、字型列表、外掛、時區、語言偏好、硬體資訊等 |
| 📊 **唯一性評分** | 基於資訊熵分析，計算指紋唯一性百分比，自動劃分風險等級（低 / 中 / 高 / 極高） |
| 🛡️ **反偵測建議** | 針對每個高風險訊號，生成**具體、可操作**的緩解建議，而非泛泛而談 |
| 📝 **多格式報告** | 支援 **JSON / HTML / Markdown / Text** 四種輸出格式，適配不同使用場景 |
| ⚖️ **指紋對比** | 支援兩個指紋檔案的深度對比分析，快速定位差異訊號 |
| 📦 **零依賴** | 純 Python 標準函式庫實作，無需安裝任何第三方套件，`pip install` 一鍵搞定 |

---

# 🚀 快速開始

## 環境要求

- **Python** >= 3.8
- **作業系統**：Windows / macOS / Linux 均可
- **網路**：無需連網，完全離線執行

## 安裝步驟

```bash
# 從 PyPI 安裝（推薦）
pip install stealthnav

# 從原始碼安裝
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## 指令示例

```bash
# 掃描當前環境，輸出完整指紋報告
stealthnav scan

# 匯出為 JSON 格式
stealthnav scan -f json

# 生成 HTML 報告並儲存到檔案
stealthnav scan -f html -o report.html

# 靜默模式 — 僅顯示唯一性評分
stealthnav scan --quiet

# 對比兩個指紋檔案
stealthnav compare fingerprint1.json fingerprint2.json

# 列出所有採集的訊號類型
stealthnav signals
```

---

# 📖 詳細使用指南

## 子指令一覽

### `scan` — 指紋掃描

核心指令，掃描當前瀏覽器環境的指紋資訊並生成報告。

```bash
stealthnav scan [選項]
```

| 參數 | 縮寫 | 說明 | 預設值 |
|------|------|------|--------|
| `--format` | `-f` | 輸出格式：`json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | 輸出檔案路徑（不指定則輸出到終端） | 標準輸出 |
| `--quiet` | `-q` | 靜默模式，僅顯示唯一性評分 | 關閉 |
| `--verbose` | `-v` | 詳細模式，展示每個訊號的採集過程 | 關閉 |

**使用場景：**

```bash
# 場景一：日常隱私檢測
stealthnav scan

# 場景二：生成報告用於存檔
stealthnav scan -f json -o my_fingerprint.json

# 場景三：生成美觀的 HTML 報告分享給團隊
stealthnav scan -f html -o privacy_report.html

# 場景四：快速查看評分，不關心細節
stealthnav scan --quiet

# 場景五：除錯模式，排查採集問題
stealthnav scan --verbose
```

### `compare` — 指紋對比

對比兩個指紋檔案，輸出差異分析。

```bash
stealthnav compare <檔案1> <檔案2> [選項]
```

| 參數 | 縮寫 | 說明 | 預設值 |
|------|------|------|--------|
| `--format` | `-f` | 輸出格式：`json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | 輸出檔案路徑 | 標準輸出 |

**使用場景：**

```bash
# 場景一：對比不同瀏覽器的指紋差異
stealthnav compare chrome_fp.json firefox_fp.json

# 場景二：對比反偵測前後的效果
stealthnav compare before.json after.json -f html -o comparison.html
```

### `signals` — 訊號列表

列出 StealthNav 支援採集的所有指紋訊號類型。

```bash
stealthnav signals
```

輸出示例：

```
StealthNav 支援的指紋訊號 (共 32 項):

  1. user_agent       — 使用者代理字串
  2. canvas           — Canvas 2D 渲染指紋
  3. webgl            — WebGL 渲染器與供應商資訊
  4. audio            — AudioContext 音訊指紋
  5. fonts            — 系統已安裝字型列表
  6. plugins          — 瀏覽器外掛列表
  7. timezone         — 系統時區
  8. language         — 語言偏好設定
  9. hardware         — 硬體並行數與裝置記憶體
  ...
```

## 評分體系說明

StealthNav 基於資訊熵理論計算指紋唯一性：

| 風險等級 | 唯一性範圍 | 含義 |
|----------|-----------|------|
| 🟢 低風險 | 0% — 30% | 你的指紋較為常見，難以被唯一追蹤 |
| 🟡 中風險 | 30% — 60% | 你的指紋具有一定辨識度，存在被追蹤的可能 |
| 🟠 高風險 | 60% — 85% | 你的指紋高度獨特，被精準追蹤的機率很大 |
| 🔴 極高風險 | 85% — 100% | 你的指紋幾乎無可取代，強烈建議採取反偵測措施 |

---

# 💡 設計思路與迭代規劃

## 設計理念

StealthNav 的設計遵循三大原則：

1. **零依賴哲學** — 不引入任何第三方函式庫，降低供應鏈風險，確保在任何 Python 環境中都能穩定執行
2. **實用主義** — 不止於「發現問題」，更要「解決問題」。每個高風險訊號都附帶具體的緩解建議
3. **隱私優先** — 所有運算均在本地完成，不傳送任何資料到外部伺服器

## 架構概覽

```
stealthnav/
├── cli/                # 命令列介面
│   ├── scan.py         #   scan 子指令
│   ├── compare.py      #   compare 子指令
│   └── signals.py      #   signals 子指令
├── core/
│   ├── collector.py    #   指紋採集引擎
│   ├── analyzer.py     #   唯一性分析引擎
│   └── advisor.py      #   反偵測建議生成器
├── exporters/
│   ├── json_exporter.py
│   ├── html_exporter.py
│   ├── markdown_exporter.py
│   └── text_exporter.py
└── signals/            #   各類指紋訊號採集器
    ├── user_agent.py
    ├── canvas.py
    ├── webgl.py
    ├── audio.py
    └── ...
```

## 迭代規劃

- [x] **v1.0.0** — 核心功能發佈：指紋採集、唯一性評分、多格式報告、指紋對比
- [ ] **v1.1.0** — 新增瀏覽器擴充功能整合，支援即時指紋監控
- [ ] **v1.2.0** — 新增自動化反偵測設定生成（一鍵生成瀏覽器啟動參數）
- [ ] **v2.0.0** — 引入指紋資料庫，支援與全球指紋分佈進行對比
- [ ] **v2.1.0** — 支援 CI/CD 整合，在自動化測試中檢測指紋一致性

---

# 📦 安裝與部署指南

## 方式一：PyPI 安裝（推薦）

```bash
pip install stealthnav
```

## 方式二：從原始碼安裝

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## 方式三：開發模式安裝

如果你希望參與開發，建議使用可編輯模式安裝：

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install -e .
```

## 驗證安裝

```bash
stealthnav --version
# 輸出: StealthNav v1.0.0

stealthnav signals
# 列出所有支援的指紋訊號
```

## 解除安裝

```bash
pip uninstall stealthnav
```

---

# 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論你是提交 Bug 回報、改進文件，還是貢獻程式碼，都是對專案的巨大支持。

## 貢獻流程

1. **Fork** 本儲存庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交變更：`git commit -m "feat: 新增你的功能描述"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

## 提交規範

請遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

| 類型 | 說明 |
|------|------|
| `feat` | 新功能 |
| `fix` | Bug 修復 |
| `docs` | 文件更新 |
| `style` | 程式碼格式調整（不影響邏輯） |
| `refactor` | 程式碼重構 |
| `test` | 測試相關 |
| `chore` | 建置/工具鏈相關 |

## 行為準則

- 尊重每一位貢獻者
- 保持友善的溝通氛圍
- 程式碼變更需附帶相應的測試
- 文件與程式碼同步更新

---

# 📄 開源協議

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="english"></a>

# 🎉 Introduction

> **Your browser is more "transparent" than you think.**

StealthNav is a **lightweight browser fingerprint analysis and anti-detection engine** designed to help developers, security researchers, and privacy enthusiasts understand how browser fingerprint tracking works — and get actionable advice on how to mitigate it.

In today's web ecosystem, even without cookies, websites can uniquely identify your browser through **30+ signals** such as Canvas fingerprints, WebGL rendering, AudioContext audio features, font enumeration, and more. StealthNav's mission is to **make these invisible tracking methods visible**.

### Why StealthNav?

- **Zero external dependencies** — Built entirely with Python's standard library. `pip install` and you're good to go
- **Comprehensive coverage** — Collects 30+ fingerprint signals covering all mainstream tracking techniques
- **Smart analysis** — Entropy-based uniqueness scoring with automatic risk level classification
- **Actionable advice** — Specific, practical mitigation suggestions for every high-risk signal
- **Multi-format output** — Export reports in **JSON / HTML / Markdown / Text** formats

---

# ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔍 **Fingerprint Collection** | Collects **30+** fingerprint signals including User-Agent, Canvas, WebGL, Audio, font list, plugins, timezone, language preferences, hardware info, and more |
| 📊 **Uniqueness Scoring** | Entropy-based analysis calculating fingerprint uniqueness percentage with automatic risk classification (Low / Medium / High / Critical) |
| 🛡️ **Anti-Detection Advice** | Generates **specific, actionable** mitigation recommendations for each high-risk signal — no generic advice here |
| 📝 **Multi-Format Reports** | Supports **JSON / HTML / Markdown / Text** output formats to suit different workflows |
| ⚖️ **Fingerprint Comparison** | Deep comparison of two fingerprint files to quickly pinpoint differing signals |
| 📦 **Zero Dependencies** | Pure Python standard library implementation — no third-party packages required |

---

# 🚀 Quick Start

## Prerequisites

- **Python** >= 3.8
- **OS**: Windows / macOS / Linux
- **Network**: No internet connection required — runs entirely offline

## Installation

```bash
# Install from PyPI (recommended)
pip install stealthnav

# Install from source
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## Command Examples

```bash
# Scan current environment and output a full fingerprint report
stealthnav scan

# Export as JSON format
stealthnav scan -f json

# Generate an HTML report and save to file
stealthnav scan -f html -o report.html

# Quiet mode — show only the uniqueness score
stealthnav scan --quiet

# Compare two fingerprint files
stealthnav compare fingerprint1.json fingerprint2.json

# List all collected signal types
stealthnav signals
```

---

# 📖 Detailed Usage Guide

## Commands Overview

### `scan` — Fingerprint Scanning

The core command. Scans your current browser environment for fingerprint information and generates a report.

```bash
stealthnav scan [options]
```

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--format` | `-f` | Output format: `json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | Output file path (prints to stdout if omitted) | stdout |
| `--quiet` | `-q` | Quiet mode — only display the uniqueness score | Off |
| `--verbose` | `-v` | Verbose mode — show the collection process for each signal | Off |

**Use Cases:**

```bash
# Use case 1: Daily privacy check
stealthnav scan

# Use case 2: Generate a report for archiving
stealthnav scan -f json -o my_fingerprint.json

# Use case 3: Generate a polished HTML report to share with your team
stealthnav scan -f html -o privacy_report.html

# Use case 4: Quick score check — skip the details
stealthnav scan --quiet

# Use case 5: Debug mode — troubleshoot collection issues
stealthnav scan --verbose
```

### `compare` — Fingerprint Comparison

Compare two fingerprint files and output a detailed diff analysis.

```bash
stealthnav compare <file1> <file2> [options]
```

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--format` | `-f` | Output format: `json` / `html` / `markdown` / `text` | `text` |
| `--output` | `-o` | Output file path | stdout |

**Use Cases:**

```bash
# Use case 1: Compare fingerprints across different browsers
stealthnav compare chrome_fp.json firefox_fp.json

# Use case 2: Compare before and after anti-detection measures
stealthnav compare before.json after.json -f html -o comparison.html
```

### `signals` — Signal List

Lists all fingerprint signal types that StealthNav supports.

```bash
stealthnav signals
```

Example output:

```
StealthNav supported fingerprint signals (32 total):

  1. user_agent       — User agent string
  2. canvas           — Canvas 2D rendering fingerprint
  3. webgl            — WebGL renderer and vendor info
  4. audio            — AudioContext audio fingerprint
  5. fonts            — Installed system font list
  6. plugins          — Browser plugin list
  7. timezone         — System timezone
  8. language         — Language preferences
  9. hardware         — Hardware concurrency and device memory
  ...
```

## Scoring System

StealthNav calculates fingerprint uniqueness based on information entropy theory:

| Risk Level | Uniqueness Range | Meaning |
|------------|-----------------|---------|
| 🟢 Low | 0% — 30% | Your fingerprint is fairly common — hard to track uniquely |
| 🟡 Medium | 30% — 60% | Your fingerprint has some distinctiveness — tracking is possible |
| 🟠 High | 60% — 85% | Your fingerprint is highly unique — high probability of precise tracking |
| 🔴 Critical | 85% — 100% | Your fingerprint is nearly one-of-a-kind — anti-detection measures strongly recommended |

---

# 💡 Design Philosophy & Roadmap

## Design Principles

StealthNav is built on three core principles:

1. **Zero Dependency Philosophy** — No third-party libraries, reducing supply chain risk and ensuring stable execution in any Python environment
2. **Pragmatism** — It's not enough to "find problems" — we "solve them." Every high-risk signal comes with specific mitigation advice
3. **Privacy First** — All computation happens locally. No data is ever sent to external servers

## Architecture Overview

```
stealthnav/
├── cli/                # Command-line interface
│   ├── scan.py         #   scan subcommand
│   ├── compare.py      #   compare subcommand
│   └── signals.py      #   signals subcommand
├── core/
│   ├── collector.py    #   Fingerprint collection engine
│   ├── analyzer.py     #   Uniqueness analysis engine
│   └── advisor.py      #   Anti-detection advice generator
├── exporters/
│   ├── json_exporter.py
│   ├── html_exporter.py
│   ├── markdown_exporter.py
│   └── text_exporter.py
└── signals/            #   Individual fingerprint signal collectors
    ├── user_agent.py
    ├── canvas.py
    ├── webgl.py
    ├── audio.py
    └── ...
```

## Roadmap

- [x] **v1.0.0** — Core release: fingerprint collection, uniqueness scoring, multi-format reports, fingerprint comparison
- [ ] **v1.1.0** — Browser extension integration for real-time fingerprint monitoring
- [ ] **v1.2.0** — Automated anti-detection config generation (one-click browser launch parameters)
- [ ] **v2.0.0** — Fingerprint database for comparison against global fingerprint distributions
- [ ] **v2.1.0** — CI/CD integration for fingerprint consistency checks in automated testing

---

# 📦 Installation & Deployment Guide

## Option 1: PyPI Installation (Recommended)

```bash
pip install stealthnav
```

## Option 2: Install from Source

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install .
```

## Option 3: Development Mode

If you'd like to contribute to the project, install in editable mode:

```bash
git clone https://github.com/gitstq/StealthNav.git
cd StealthNav
pip install -e .
```

## Verify Installation

```bash
stealthnav --version
# Output: StealthNav v1.0.0

stealthnav signals
# Lists all supported fingerprint signals
```

## Uninstall

```bash
pip uninstall stealthnav
```

---

# 🤝 Contributing

We welcome and appreciate every contributor! Whether you're filing a bug report, improving documentation, or contributing code — it all makes a huge difference.

## How to Contribute

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add your feature description"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

## Commit Convention

Please follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation update |
| `style` | Code formatting (no logic changes) |
| `refactor` | Code refactoring |
| `test` | Test-related changes |
| `chore` | Build/tooling changes |

## Code of Conduct

- Respect every contributor
- Maintain a friendly and inclusive communication atmosphere
- Code changes should include corresponding tests
- Keep documentation in sync with code changes

---

# 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
