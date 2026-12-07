# UAD-ng 中文版（非官方）

Universal Android Debloater Next Generation 的社区汉化版本，基于上游 v1.3.1（GPL-3.0）。

**本项目为个人汉化，非官方发布，与 Universal-Debloater-Alliance 无隶属关系。**

## 是什么

- 在 PC 上通过 ADB 管理 Android 设备的预装应用与系统组件：禁用、卸载（仅当前用户）、恢复。
- 本版在原版基础上做了中文本地化，并关闭了两项会覆盖中文内容的功能（见“与原版的差异”）。

## 界面

应用列表与中文说明：

![应用列表](docs/screenshot-main.png)

设置页：

![设置页](docs/screenshot-settings.png)

## 汉化范围

| 部分 | 状态 |
|---|---|
| 界面文字（导航、按钮、设置、弹窗、错误提示、过滤器、枚举值） | 已全部中文化 |
| 应用说明（本机安装的全部 299 个包） | 已全部中文化，含 AOSP / 高通 / Google / 小米系 |
| 内嵌字体 | Noto Sans SC（SIL OFL 1.1） |
| 日志与开发者输出（`uadng.log`） | 保持英文 |
| 包名、URL、专有名词 | 保持原文 |

## 与原版的差异

1. 界面中文化，应用说明按本机实测逐条整理为中文。
2. 关闭远程清单拉取（原版启动时从 GitHub 下载英文 `uad_lists.json` 并覆盖内嵌数据），改为只读内嵌/本地数据。
3. 关闭自更新，避免更新后被官方英文版覆盖。
4. 内嵌中文字体，避免中文显示为方框。

## 使用

1. 手机开启 USB 调试并授权电脑。
2. 运行 `uad-ng-zh.exe`。
3. 选择设备 → 用过滤器筛选（建议移除 / 进阶 / 专家 / 不安全）→ 勾选 → 检查所选应用 → 应用。

> 注意：原版的“禁用失败会自动回退为卸载”逻辑仍然保留。对 `com.android.updater` 等 MIUI 受保护包操作前请先了解风险——在 MIUI 12.5 上卸载 updater 会导致 system_server 崩溃循环。

## 构建

见 `docs/BUILD.md`。常规环境：

```bash
cargo build --release -p uad-gui --bin uad-ng --no-default-features --features "img"
```

## 许可

- 代码与上游资源：GNU GPL v3.0（见 `LICENSE`），本衍生版同样以 GPL-3.0 发布。
- 内嵌字体 Noto Sans SC：SIL Open Font License 1.1（见 `third_party/Noto-OFL.txt`）。
- 修改说明见 `NOTICE.md`，完整源码见 `uad-ng-zh-v1.3.1-source.zip` 或 `patches/`。

## 免责

本工具会修改设备应用状态。误用系统关键包可能导致功能异常甚至无法开机。使用前请确认已备份数据，并优先使用“禁用”而非“卸载”。
