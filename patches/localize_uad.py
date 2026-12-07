# -*- coding: utf-8 -*-
"""Localize UAD-ng GUI strings to Chinese (exact literal replacement)."""
import os, json, re

SRC = r"X:\build\src"
GUI = os.path.join(SRC, "crates", "uad-gui", "src")
CORE = os.path.join(SRC, "crates", "uad-core", "src")

MAP = {
    "widgets/navigation_menu.rs": [
        ("Reboot", "重启设备"),
        ("Refresh apps (Ctrl+Shift+5)", "刷新应用 (Ctrl+Shift+5)"),
        ("Reboot device (Ctrl+Shift+R)", "重启设备 (Ctrl+Shift+R)"),
        ("Apps", "应用"),
        ("About", "关于"),
        ("Update", "更新"),
        ("Finding connected devices...", "正在查找已连接的设备…"),
        ("No devices/emulators found", "未找到设备或模拟器"),
        ("Updating please wait...", "正在更新，请稍候…"),
        ("Failed to update to {}", "更新到 {} 失败"),
        ("Update available: {} -> {}", "发现新版本：{} → {}"),
    ],
    "widgets/package_row.rs": [
        ("Disable", "禁用"),
        ("Uninstall", "卸载"),
        ("Enable", "启用"),
        ("Restore", "恢复"),
        ("Error", "错误"),
    ],
    "views/list.rs": [
        ("Downloading latest {NAME} lists from GitHub. Please wait...", "正在从 GitHub 下载最新的 {NAME} 清单，请稍候…"),
        ("No internet?", "没有网络？"),
        ("Finding connected devices...", "正在查找已连接的设备…"),
        ("ADB is not installed on your system, install ADB and relaunch application.", "系统未安装 ADB，请安装后重新启动本程序。"),
        ("Read on how to get started.", "查看入门指南。"),
        ("Pulling packages from the device. Please wait...", "正在从设备读取应用列表，请稍候…"),
        ("Updating {NAME}. Please wait...", "正在更新 {NAME}，请稍候…"),
        ("Restoring device: {device}", "正在恢复设备：{device}"),
        ("Failed to download update", "下载更新失败"),
        ("Go back", "返回"),
        ("Search packages...", "搜索应用…"),
        ("Deselect all", "取消全选"),
        ("Select all", "全选"),
        ("Review selection ({})", "检查所选应用（{}）"),
        ("Export current selection ({})", "导出当前选择（{}）"),
        ("ADB is not authorized to access this user!", "ADB 未被授权访问此用户！"),
        ("Fallback Actions Performed:", "已执行回退操作："),
        ("Dismiss", "关闭"),
        ("Review your selection", "检查你的选择"),
        ("The action for the selected user will be applied to all other users", "所选用户的操作将应用到其他所有用户"),
        ("Cancel", "取消"),
        ("Apply", "应用"),
        ("Disable", "禁用"),
        ("Uninstall", "卸载"),
        ("Enable", "启用"),
        ("Restore", "恢复"),
        ("Impossible", "不可能"),
        ("No packages selected for this user", "该用户没有选中任何应用"),
        ("UAD-list type must be selected", "必须选择清单类型"),
        ("pack-state must be selected", "必须选择应用状态"),
        ("removal recommendation must be selected", "必须选择移除建议"),
        ("User must be selected", "必须选择用户"),
        ("remains uninstalled", "保持卸载状态"),
        ("was disabled", "已禁用"),
        ("was enabled", "已启用"),
        ("unexpected state (error determining state)", "状态异常（无法判定）"),
        ("does not exist on device", "设备上不存在"),
        ("Package '{pkg_name}' was {} but {} instead. Fallback: {fallback_action}", "应用 '{pkg_name}' 预期为 {}，实际为 {}。回退操作：{fallback_action}"),
        ("Package '{pkg_name}' verification failed: {err}", "应用 '{pkg_name}' 校验失败：{err}"),
        ("Shell cannot change component state", "Shell 无法修改组件状态"),
        ("Attempted recovery for {pkg_name}", "已尝试恢复 {pkg_name}"),
        ("Failed to export current selection: {err:?}", "导出当前选择失败：{err:?}"),
        ("Failed to perform ADB operation", "ADB 操作执行失败"),
        ("Copied!", "已复制！"),
        ("Copy error", "复制失败"),
        ("Success", "成功"),
        ("Close", "关闭"),
    ],
    "views/settings.rs": [
        ("Theme", "主题"),
        ("General", "常规"),
        ("Current device", "当前设备"),
        ("Backup / Restore", "备份 / 恢复"),
        (" (I KNOW WHAT I AM DOING)", "（我清楚自己在做什么）"),
        ("Most unsafe packages are known to bootloop the device if removed.", "多数“不安全”级应用被移除后可能导致设备无法开机。"),
        ("Choose backup folder", "选择备份文件夹"),
        ("Current folder: ", "当前文件夹："),
        ("The following settings only affect the currently selected device:", "以下设置仅影响当前选中的设备："),
        ("This will not affect the following protected work profile users: ", "以下受保护的工作资料用户不受影响："),
        ("Affect all the users of the device (not only the selected user)", "影响设备上的所有用户（不仅是当前用户）"),
        ("In many cases, it's better to disable a package instead of uninstalling it", "多数情况下，禁用应用比卸载更稳妥"),
        ("Unavailable", "不可用"),
        ("Clear and disable packages instead of uninstalling them", "清除数据并禁用应用，而不是卸载"),
        ("Backup", "备份"),
        ("Restore", "恢复"),
        ("No backup", "无备份"),
        ("Open backup directory", "打开备份目录"),
        ("Export", "导出"),
        ("Backup the current state of the phone", "备份手机当前状态"),
        ("Restore the state of the device", "恢复设备状态"),
        ("Export uninstalled packages with their description", "导出已卸载应用及其说明"),
        ("Selected: user {}", "当前用户：{}"),
        ("No device detected", "未检测到设备"),
        ("Success", "成功"),
        ("Close", "关闭"),
        ("[BACKUP] Backup successfully created", "【备份】备份创建成功"),
        ("[BACKUP FAILED] Backup creation failed: {err:?}", "【备份失败】创建备份失败：{err:?}"),
        ("RESTORE", "恢复"),
        ("Restore completed with {} packages skipped (not found on device)", "恢复完成，{} 个应用被跳过（设备上不存在）"),
        ("Device is not connected", "设备未连接"),
        ("Device state is already restored", "设备状态已是恢复后的状态"),
        ("Restore completed successfully", "恢复完成"),
        ("[RESTORE] Restoring backup {}", "【恢复】正在恢复备份 {}"),
        ("Failed to export list of uninstalled packages: {err:?}", "导出已卸载应用列表失败：{err:?}"),
    ],
    "views/about.rs": [
        ("GitHub page", "GitHub 项目页"),
        ("Have an issue?", "遇到问题？"),
        ("Locate the logfiles", "定位日志文件"),
        ("Wiki", "使用文档"),
        ("(No update available)", "(无可用更新)"),
        ("({} available)", "(有 {} 可用)"),
        ("Couldn't fetch ADB version. Is it installed?", "无法获取 ADB 版本，是否已安装？"),
        ("Update", "更新"),
        ("{NAME} package list: v{}", "{NAME} 应用清单：v{}"),
        ("{NAME} version: v{}", "{NAME} 版本：v{}"),
    ],
    "gui.rs": [
        ("{NAME} update has been downloaded!", "{NAME} 更新已下载完成！"),
        ("Failed to update {NAME}: {error}", "更新 {NAME} 失败：{error}"),
        ("Failed to update {NAME}!", "更新 {NAME} 失败！"),
        ("Could not remove temp update file: {e}", "无法删除临时更新文件：{e}"),
        ("Couldn't load font: {error:?}", "字体加载失败：{error:?}"),
    ],
}

def apply(path, pairs):
    txt = open(path, encoding="utf-8").read()
    done = 0
    for old, new in pairs:
        needle = '"' + old + '"'
        if needle in txt:
            txt = txt.replace(needle, '"' + new + '"')
            done += 1
        else:
            print("  miss:", path.split("\\")[-1], repr(old))
    open(path, "w", encoding="utf-8").write(txt)
    print(" ", path.split("\\")[-1], "->", done, "strings")

for rel, pairs in MAP.items():
    p = os.path.join(GUI, rel.replace("/", os.sep))
    apply(p, pairs)

# enum Display labels used in UI pick lists (Display only, not as_str / serde)
p = os.path.join(CORE, "uad_lists.rs")
t = open(p, encoding="utf-8").read()
t = t.replace('Self::All => "All lists",', 'Self::All => "全部清单",')
t = t.replace('Self::Aosp => "aosp",\n            Self::Carrier => "carrier",\n            Self::Google => "google",\n            Self::Misc => "misc",\n            Self::Oem => "oem",\n            Self::Pending => "pending",\n            Self::Unlisted => "unlisted",',
              'Self::Aosp => "AOSP 原生",\n            Self::Carrier => "运营商",\n            Self::Google => "Google",\n            Self::Misc => "其他",\n            Self::Oem => "厂商预装",\n            Self::Pending => "待分类",\n            Self::Unlisted => "未收录",')
t = t.replace('Self::All => "All states",\n                Self::Enabled => "Enabled",\n                Self::Uninstalled => "Uninstalled",\n                Self::Disabled => "Disabled",',
              'Self::All => "全部状态",\n                Self::Enabled => "已安装",\n                Self::Uninstalled => "已卸载",\n                Self::Disabled => "已禁用",')
t = t.replace('Self::All => "All removals",\n            Self::Recommended => "Recommended",\n            Self::Advanced => "Advanced",\n            Self::Expert => "Expert",\n            Self::Unsafe => "Unsafe",',
              'Self::All => "全部建议",\n            Self::Recommended => "建议移除",\n            Self::Advanced => "进阶",\n            Self::Expert => "专家",\n            Self::Unsafe => "不安全",')
open(p, "w", encoding="utf-8").write(t)
print("core uad_lists.rs updated")

# data descriptions: replace with Chinese for packages in our curated catalog
cat = json.load(open(os.path.join(r"D:\文档\deepseek-harness\default-workspace\mix3", "debloat-catalog.merged.json"), encoding="utf-8"))
cn = {e["pkg"]: e["desc"] for e in cat}
data_path = os.path.join(SRC, "resources", "assets", "uad_lists.json")
data = json.load(open(data_path, encoding="utf-8"))
n = 0
for pkg, desc in cn.items():
    if pkg in data:
        data[pkg]["description"] = desc + "\n（中文说明：本机整理，参考 UAD-ng 分级与 DebloatCN 清单）"
        n += 1
json.dump(data, open(data_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("data localized:", n, "packages")
