# -*- coding: utf-8 -*-
import json, os

SRC = r"X:\build\src"
GUI = os.path.join(SRC, "crates", "uad-gui", "src")

def patch(path, pairs):
    t = open(path, encoding="utf-8").read()
    n = 0
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new)
            n += 1
        else:
            print("  MISS:", path, old[:50])
    open(path, "w", encoding="utf-8").write(t)
    print(path.split("\\")[-1], "->", n)

# 1) settings leftovers
patch(os.path.join(GUI, "views", "settings.rs"), [
    ('Allow to uninstall packages marked as \\"unsafe\\"（我清楚自己在做什么）',
     '允许卸载标记为“不安全”的应用（我清楚自己在做什么）'),
    ('Note: If you have previous backups, you will need to transfer them manually to newly changed backup folder to be able to use Restore functionality',
     '提示：如果之前已有备份，更换文件夹后需要手动把旧备份迁移过去，恢复功能才能识别。'),
])
# 2) helper text
patch(os.path.join(GUI, "helpers.rs"), [
    ('Choose a backup location', '选择备份位置'),
])
# 3) theme names
patch(os.path.join(GUI, "theme.rs"), [
    ('"Auto (follow system theme)"', '"自动（跟随系统主题）"'),
    ('"Dark"', '"深色"'),
    ('"Light"', '"浅色"'),
    ('"Auto"', '"自动"'),
])

# 4) add Chinese descriptions for the 27 remaining Xiaomi/MIUI packages
ZH = {
 "android.miui.overlay": ("MIUI 资源覆盖层", "MIUI 系统资源覆盖层，属于框架资源，禁用可能导致界面异常。"),
 "com.miui.accessibility": ("无障碍服务", "语音朗读、开关控制等无障碍功能依赖它。不用可保留，影响读屏类 App。"),
 "com.miui.aod": ("息屏显示", "锁屏外的息屏时钟与通知。禁用后息屏显示消失。"),
 "com.miui.audioeffect": ("音频效果", "耳机/扬声器音效处理（杜比等）。禁用后音效设置失效。"),
 "com.miui.cit": ("硬件检测", "工厂硬件自检（CIT）。日常不用，禁用无感。"),
 "com.miui.documentsuioverlay": ("文档界面覆盖层", "文件管理器的界面资源覆盖层，随文件管理保留。"),
 "com.miui.guardprovider": ("安全防护服务", "密码保险箱与部分安全校验。禁用可能影响相关功能。"),
 "com.miui.misound": ("小米音效", "耳机音效与听感增强。禁用后音效调节不可用。"),
 "com.miui.nextpay": ("小米支付组件", "小米支付旧版组件。禁用可能影响小米生态内支付。"),
 "com.miui.phrase": ("短语预测", "输入联想与短句预测组件。禁用后联想能力略降。"),
 "com.miui.smsextra": ("短信增强", "验证码提取、卡片短信等增强功能。禁用后短信功能变基础。"),
 "com.miui.systemui.carriers.overlay": ("运营商界面覆盖层", "运营商相关的系统界面资源，属于框架层，别动。"),
 "com.miui.systemui.devices.overlay": ("设备界面覆盖层", "设备相关的系统界面资源，属于框架层，别动。"),
 "com.miui.systemui.overlay.devices.android": ("系统界面覆盖层", "系统 UI 设备资源覆盖层，别动。"),
 "com.miui.voiceassist": ("小爱同学", "语音助手主程序。禁用后语音助手与唤醒都不可用。"),
 "com.miui.voicetrigger": ("语音唤醒", "小爱唤醒词常驻监听。禁用可省电，唤醒随之失效。"),
 "com.miui.vpnsdkmanager": ("VPN SDK 管理", "第三方 VPN 接入的 SDK 管理。使用 VPN 应用时保留。"),
 "com.xiaomi.aiasst.service": ("小爱服务", "小爱视觉/语音的后台服务。禁用相关识别功能消失。"),
 "com.xiaomi.aiasst.vision": ("小爱视觉", "拍照识物、文字识别等视觉能力。禁用后相关入口不可用。"),
 "com.xiaomi.bluetooth": ("小米蓝牙扩展", "蓝牙的 MIUI 增强服务。禁用可能影响部分蓝牙联动功能。"),
 "com.xiaomi.bluetooth.overlay": ("蓝牙资源覆盖层", "蓝牙界面资源覆盖层，属于框架层，别动。"),
 "com.xiaomi.bsp.gps.nps": ("GPS 网络辅助", "高通 GPS 网络辅助定位。禁用可能影响定位速度与精度。"),
 "com.xiaomi.gamecenter.sdk.service": ("小米游戏 SDK", "渠道游戏的登录与支付依赖它。禁用后部分游戏无法登录。"),
 "com.xiaomi.location.fused": ("融合定位服务", "系统定位融合服务。禁用会影响定位，别动。"),
 "com.xiaomi.market": ("小米应用商店", "应用商店。禁用后无法用它更新/安装应用，可用第三方商店替代。"),
 "com.xiaomi.misettings": ("小米设置组件", "MIUI 设置相关组件，属于系统框架，别动。"),
 "miui.systemui.plugin": ("系统 UI 插件", "系统界面插件机制，属于框架层，别动。"),
}
data_path = os.path.join(SRC, "resources", "assets", "uad_lists.json")
data = json.load(open(data_path, encoding="utf-8"))
n = 0
for pkg, (name, desc) in ZH.items():
    if pkg in data:
        data[pkg]["description"] = desc + "\n（中文说明：本机整理）"
        n += 1
json.dump(data, open(data_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("descriptions added:", n, "/", len(ZH))
