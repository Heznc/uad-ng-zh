# NOTICE — 修改声明

本衍生版基于：

- 项目：Universal Android Debloater Next Generation
- 上游：https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation
- 版本：v1.3.1（main 分支，构建时版本号 1.3.1）
- 许可：GNU GPL v3.0

## 修改内容（GPLv3 §5a 声明）

1. **界面中文化**：修改 `crates/uad-gui/src/` 下 `views/list.rs`、`views/settings.rs`、`views/about.rs`、`widgets/navigation_menu.rs`、`widgets/package_row.rs`、`gui.rs`、`theme.rs`、`helpers.rs`、`main.rs` 中的用户可见字符串。
2. **应用说明中文化**：`resources/assets/uad_lists.json` 中为本机安装的 299 个包写入中文说明（其余上游条目保持英文）。
3. **关闭远程清单拉取**：`gui.rs` 中 `LoadUadList(true)` 改为 `LoadUadList(false)`，改为只读内嵌/本地缓存数据。
4. **关闭自更新**：构建时使用 `--no-default-features --features "img"`，不启用 `self-update`。
5. **内嵌中文字体**：新增 `resources/assets/cjk.ttf`（Noto Sans SC，OFL 1.1），`gui.rs` 启动时加载并将默认字体设为 `Noto Sans SC`。
6. **构建适配**：本机 Windows 环境因非 ASCII 路径与 MinGW 链接器问题，额外使用 `tools/wrap.c`（链接器路径改写 shim）与 `.cargo/config.toml`。该适配不影响上游源码逻辑，常规 Linux/macOS 构建不需要它。

## 源码与补丁

- 完整源码：`uad-ng-zh-v1.3.1-source.zip`
- 修改对照（unified diff）：`patches/source-changes.patch`
- 汉化数据脚本：`patches/localize_uad*.py`

修改日期：2026-12-07
