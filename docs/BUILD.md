# 构建说明

## 常规构建（Linux / macOS）

```bash
# 依赖：Rust stable、系统图形依赖（iced/winit 所需）
cargo build --release -p uad-gui --bin uad-ng --no-default-features --features "img"
# 产物：target/release/uad-ng
```

说明：

- 本版使用 iced 的 tiny-skia 渲染后端（`Cargo.toml` 中 iced 依赖设为 `default-features = false, features = ["advanced","tiny-skia","thread-pool","crisp"]`），避免依赖 wgpu。
- `--no-default-features --features "img"` 关闭了自更新（`self-update`）。

## Windows（本发布包的构建方式）

本机环境存在两个问题，记录如下供复现：

1. **MinGW 链接器无法处理非 ASCII 路径**（工作区路径含中文）。解决：把源码与工具链放到 ASCII 路径，并用 `tools/wrap.c` 作为链接器 shim，把 `@response` 文件里的非 ASCII 路径改写为 ASCII 映射路径（`X:\...`）。
2. **缺少 dlltool**：使用 WinLibs MinGW-w64 提供 `dlltool.exe` 并加入 PATH。

步骤概要：

```powershell
# 1) 安装 GNU target 工具链
rustup-init.exe -y --default-host x86_64-pc-windows-gnu --profile minimal
# 2) 准备 WinLibs MinGW（提供 dlltool/gcc/ld）
# 3) 编译链接 shim
x86_64-w64-mingw32-gcc.exe -O2 -municode -finput-charset=UTF-8 -o uadlink.exe tools/wrap.c -lshell32
# 4) 配置链接器（按需修改路径）
#    [target.x86_64-pc-windows-gnu]
#    linker = "X:/path/to/uadlink.exe"
# 5) 构建
cargo build --release -p uad-gui --bin uad-ng --no-default-features --features "img"
```

`tools/cargo-config.sample.toml` 是示例配置；`tools/wrap.c` 中硬编码了本机的路径前缀，移植到其他机器时需要改成对应路径。

## 汉化数据

`resources/assets/uad_lists.json` 已包含中文说明。若需要在运行时覆盖缓存，可把它复制到：

- Windows：`%LOCALAPPDATA%\uad\uad_lists.json`

本版已关闭远程拉取，重启后会优先读取该缓存或内嵌数据。
