# -*- coding: utf-8 -*-
"""Full localization pass: 140 remaining installed-package descriptions + leftover UI strings."""
import json, os

SRC = r"X:\build\src"
GUI = os.path.join(SRC, "crates", "uad-gui", "src")

ZH = {
"android": "Android 系统框架本身（framework-res），系统核心，禁用必砖。",
"android.overlay.common": "Android 通用资源覆盖层，含系统设置与配置，别动。",
"android.qvaoverlay.common": "无代码的资源覆盖层，可安全移除。",
"com.android.apps.tag": "NFC 标签交互支持（门禁卡、公交卡等碰一碰场景）。不用 NFC 可禁。",
"com.android.backupconfirm": "恢复 Google 设置时显示确认弹窗；禁用会导致 ADB 备份失效。",
"com.android.bluetooth": "蓝牙服务，负责发现、配对、传输。禁用后蓝牙完全不可用。",
"com.android.bluetooth.overlay.common": "蓝牙资源覆盖层，属于主题/资源类，别动。",
"com.android.bluetoothmidiservice": "蓝牙 MIDI 协议支持。不连 MIDI 设备可禁。",
"com.android.calendar": "AOSP 日历。部分厂商（含小米）用同名包放自家日历。",
"com.android.calllogbackup": "通话记录备份/恢复功能，后台运行。可禁，备份随之失效。",
"com.android.captiveportallogin": "公共 WiFi 认证门户登录支持（连网时弹出的登录页）。",
"com.android.carrierconfig": "运营商配置下发（漫游、语音信箱、VoLTE 等）。别动。",
"com.android.carrierconfig.overlay.common": "运营商配置的资源覆盖层，随运营商配置保留。",
"com.android.cellbroadcastreceiver.overlay.common": "小区广播的资源覆盖层，代码里多为无用配置，可禁。",
"com.android.certinstaller": "证书安装器，管理互联网证书。禁用会破坏 WiFi。",
"com.android.companiondevicemanager": "伴生设备管理（连接 PC、车机等）。禁用可能导致电脑读不到存储。",
"com.android.contacts": "AOSP 通讯录。部分厂商（含小米）用同名包放自家通讯录。",
"com.android.deskclock": "AOSP 时钟（闹钟、计时器）。部分厂商用同名包。",
"com.android.externalstorage": "外部存储访问支持（存储卡等），别动。",
"com.android.fileexplorer": "小米/ MIUI 文件管理器（闭源，基于 AOSP 修改）。可禁，可换第三方文件管理器。",
"com.android.htmlviewer": "把网页内容嵌进应用内显示。注意：MIUI 12.5.4+ 部分机型移除它会开机循环。",
"com.android.incallui": "小米电话应用（拨号、通话界面），包名有迷惑性。可禁前想清楚，禁用后不能打电话。",
"com.android.internal.display.cutout.emulation.corner": "刘海/挖孔显示模拟资源。移除可能导致开机循环，别动。",
"com.android.internal.display.cutout.emulation.double": "刘海/挖孔显示模拟资源。移除可能导致开机循环，别动。",
"com.android.internal.display.cutout.emulation.tall": "刘海/挖孔显示模拟资源。移除可能导致开机循环，别动。",
"com.android.internal.systemui.navbar.gestural": "手势导航方案。禁用后只能用按钮导航。",
"com.android.internal.systemui.navbar.gestural_extra_wide_back": "手势导航参数：返回手势触发距离加宽。",
"com.android.internal.systemui.navbar.gestural_narrow_back": "手势导航参数：返回手势触发距离变窄。",
"com.android.internal.systemui.navbar.gestural_wide_back": "手势导航参数：返回手势触发距离加宽。",
"com.android.internal.systemui.navbar.threebutton": "三键导航方案。",
"com.android.internal.systemui.navbar.twobutton": "两键导航方案。",
"com.android.keychain": "系统级凭据存储（应用间共享证书与密钥）。别动。",
"com.android.localtransport": "本地备份传输通道，提供备份确认界面。禁用后本地备份不可用。",
"com.android.location.fused": "融合定位服务，管理 GPS 与 WiFi 定位。除非不用定位，否则保留。",
"com.android.mms": "AOSP 短信应用。部分厂商用同名包。禁用后短信功能消失。",
"com.android.mms.service": "彩信发送支持。禁用不影响普通短信。",
"com.android.modulemetadata": "模块元数据管理，system_server 依赖。禁用破坏核心功能。",
"com.android.mtp": "MTP 主机，负责与电脑之间传文件。禁用后插电脑不识别存储。",
"com.android.networkstack.inprocess": "网络栈模块（可更新 Mainline 模块），网络协议基础，别动。",
"com.android.networkstack.permissionconfig": "网络栈权限配置，网络模块依赖，别动。",
"com.android.nfc": "NFC 服务。禁用后 NFC 支付、碰一碰不可用；删了也会被系统拉起，意义不大。",
"com.android.ons": "机会网络服务，管理可用网络与优先级。一般单卡用户无感。",
"com.android.pacprocessor": "PAC 代理自动配置解析。不用自动代理可禁。",
"com.android.permissioncontroller": "权限控制框架，应用授权全靠它。禁用后应用设置打不开且开机会循环，别动。",
"com.android.phone.overlay.common": "电话与拨号的资源覆盖层。",
"com.android.providers.blockednumber": "拦截号码存储。部分机型与最近任务关联，别乱禁。",
"com.android.providers.calendar": "日历数据存储，自带日历依赖。禁用日历数据全丢。",
"com.android.providers.downloads": "下载管理器数据提供者，下载功能依赖。",
"com.android.providers.downloads.ui": "下载界面。部分厂商在这里塞广告与统计。",
"com.android.providers.userdictionary": "用户词库存储，输入法依赖。禁用后自定义词库失效。",
"com.android.provision": "开机配置服务（首次设置网络等）。别动。",
"com.android.proxyhandler": "代理配置处理。不用代理可禁。",
"com.android.se": "安全元件应用，NFC 支付与 SIM 安全服务依赖。别动。",
"com.android.server.telecom.overlay.common": "通话管理的资源覆盖层。",
"com.android.settings.intelligence": "设置搜索与建议。禁用后设置里搜索会崩。",
"com.android.sharedstoragebackup": "共享存储备份支持，备份功能依赖。",
"com.android.shell": "ADB 命令执行的 shell，禁用等于把调试通道关掉，别动。",
"com.android.simappdialog": "插入 SIM 卡时询问是否安装运营商应用。事件触发，不常驻。",
"com.android.smspush": "特殊格式短信（WAP 推送）处理。旧运营商业务用，可禁。",
"com.android.soundrecorder": "AOSP 录音机。厂商通常自带同名替换。",
"com.android.statementservice": "应用链接验证（数字资产链接），影响应用内跳转。可禁但可能影响部分跳转。",
"com.android.systemui.gesture.line.overlay": "导航栏手势区域配置资源。",
"com.android.systemui.icon.overlay": "系统图标遮罩配置资源。",
"com.android.systemui.navigation.bar.overlay": "导航栏配置资源。",
"com.android.systemui.overlay.common": "系统界面通用覆盖层（含 Google 数字健康首次设置）。可禁。",
"com.android.theme.color.black": "AOSP 主题配色（黑），仅 Pixel/AOSP/摩托罗拉等原生机型使用。",
"com.android.theme.color.cinnamon": "AOSP 主题配色（肉桂），仅原生机型使用。",
"com.android.theme.color.green": "AOSP 主题配色（绿），仅原生机型使用。",
"com.android.theme.color.ocean": "AOSP 主题配色（海洋），仅原生机型使用。",
"com.android.theme.color.orchid": "AOSP 主题配色（兰花），仅原生机型使用。",
"com.android.theme.color.purple": "AOSP 主题配色（紫），仅原生机型使用。",
"com.android.theme.color.space": "AOSP 主题配色（太空），仅原生机型使用。",
"com.android.theme.font.notoserifsource": "Noto Serif / Source Sans 字体资源。",
"com.android.theme.icon.roundedrect": "AOSP 图标形状（圆角矩形），仅原生机型使用。",
"com.android.theme.icon.square": "AOSP 图标形状（方形），仅原生机型使用。",
"com.android.theme.icon.squircle": "AOSP 图标形状（超椭圆），仅原生机型使用。",
"com.android.theme.icon.teardrop": "AOSP 图标形状（水滴），仅原生机型使用。",
"com.android.theme.icon_pack.circular.android": "AOSP 圆形图标包，仅原生机型使用。",
"com.android.theme.icon_pack.circular.launcher": "AOSP 圆形图标包（桌面部分），仅原生机型使用。",
"com.android.theme.icon_pack.circular.settings": "AOSP 圆形图标包（设置部分），仅原生机型使用。",
"com.android.theme.icon_pack.circular.systemui": "AOSP 圆形图标包（系统界面部分），仅原生机型使用。",
"com.android.theme.icon_pack.circular.themepicker": "AOSP 圆形图标包（主题选择器部分），仅原生机型使用。",
"com.android.theme.icon_pack.filled.android": "AOSP 实心图标包，仅原生机型使用。",
"com.android.theme.icon_pack.filled.launcher": "AOSP 实心图标包（桌面部分），仅原生机型使用。",
"com.android.theme.icon_pack.filled.settings": "AOSP 实心图标包（设置部分），仅原生机型使用。",
"com.android.theme.icon_pack.filled.systemui": "AOSP 实心图标包（系统界面部分），仅原生机型使用。",
"com.android.theme.icon_pack.filled.themepicker": "AOSP 实心图标包（主题选择器部分），仅原生机型使用。",
"com.android.theme.icon_pack.rounded.android": "AOSP 圆角图标包，仅原生机型使用。",
"com.android.theme.icon_pack.rounded.launcher": "AOSP 圆角图标包（桌面部分），仅原生机型使用。",
"com.android.theme.icon_pack.rounded.settings": "AOSP 圆角图标包（设置部分），仅原生机型使用。",
"com.android.theme.icon_pack.rounded.systemui": "AOSP 圆角图标包（系统界面部分）。纯资源无权限，禁用没有意义。",
"com.android.vpndialogs": "VPN 连接确认与支持。不用 VPN 可禁。",
"com.duokan.phone.remotecontroller": "小米万能遥控。用手机红外遥控家电。不用可禁。",
"com.duokan.reader": "多看在 MIUI 上的阅读器（广告与追踪较多）。可直接卸载。",
"com.google.android.documentsui": "文件选择器框架（SAF）。禁用后其他应用选文件会崩。",
"com.google.android.ext.shared": "Android 共享库。看起来空，但部分 MIUI 14 机型移除后开机循环，别动。",
"com.google.android.overlay.gmsconfig": "GMS 的 WebView/WiFi/蓝牙定位配置。可禁，但部分三星机型会导致应用闪退。",
"com.google.android.overlay.modules.ext.services": "依赖 ext.services 的资源覆盖层，移除可能开机循环，别动。",
"com.google.android.syncadapters.contacts": "Google 联系人同步。不用同步可禁。",
"com.mfashiongallery.emag": "小米壁纸/壁纸轮播。可禁。",
"com.mi.liveassistant": "小米直播助手（旧组件）。可禁。",
"com.miui.newmidrive": "小米云盘（国内版），上传与同步文件，常驻后台。可禁，云盘同步随之失效。",
"com.miui.userguide": "小米用户手册。可禁。",
"com.miui.virtualsim": "小米漫游（虚拟 SIM 数据漫游业务）。不用可禁。",
"com.qti.confuridialer": "高通电话会议（SIP/VoIP）服务，隐藏入口，基本无人使用。可禁。",
"com.qti.qualcomm.datastatusnotification": "流量上限提醒服务。不设流量提醒可禁；部分 HyperOS 禁用有风险。",
"com.qti.qualcomm.deviceinfo": "隐藏的设备信息页面，用户不可见。可禁，不影响设置里的设备信息。",
"com.qti.snapdragon.qdcm_ff": "高通显示色彩管理，试图让颜色更鲜艳。可禁，通常感知不大。",
"com.qti.xdivert": "智能呼叫转移（无应答/忙时转移）。不用呼叫转移可禁。",
"com.qualcomm.atfwd": "AT 指令转发（调制解调器通信）。别动。",
"com.qualcomm.embms": "LTE 广播（eMBMS）支持，开机运行后不常驻。可禁。",
"com.qualcomm.qcrilmsgtunnel": "副卡消息通道，双卡相关。单卡用户可禁；部分机型重启后通话异常，谨慎。",
"com.qualcomm.qti.callfeaturessetting": "隐藏的呼叫功能设置（呼叫转移、呼叫等待）。用户不可见。可禁。",
"com.qualcomm.qti.cne": "连接引擎，负责移动数据与 WiFi 无感切换。建议保留，禁用可能影响网络切换。",
"com.qualcomm.qti.dynamicddsservice": "动态 DDS 服务，测试与频率扫描相关。可禁。",
"com.qualcomm.qti.improvetouch.service": "触控优化服务，仅开发者可见，体积很小。可禁。",
"com.qualcomm.qti.ims": "隐藏的 IMS 设置页面（仅一项：自动拒接来电）。可禁。",
"com.qualcomm.qti.lpa": "eSIM 本地配置文件助手。不用 eSIM 可禁。",
"com.qualcomm.qti.poweroffalarm": "关机闹钟唤醒服务。禁用后关机闹钟不响。",
"com.qualcomm.qti.qtisystemservice": "高通系统服务，基本只写通话相关日志。可禁。",
"com.qualcomm.qti.remoteSimlockAuth": "远程 eSIM 锁管理。有安全争议，但属系统组件，谨慎。",
"com.qualcomm.qti.seccamservice": "安全相机服务，仅收集相机数据。可禁，可能影响部分安全拍摄功能。",
"com.qualcomm.qti.services.secureui": "高通安全 UI 服务（屏幕数据采集）。可禁。",
"com.qualcomm.qti.services.systemhelper": "系统助手服务，持有电源、通话状态等高权限。别乱动。",
"com.qualcomm.qti.simcontacts": "隐藏的 SIM 联系人编辑器。可禁。",
"com.qualcomm.qti.telephonyservice": "通话音频处理，打电话的关键组件。别动。",
"com.qualcomm.qti.uceShimService": "高通 IMS 与基带之间的兼容层，影响 VoLTE/VoWiFi/RCS。别删。",
"com.qualcomm.qti.uim": "远程 SIM 锁服务（R-UIM 相关）。可禁但可能影响部分运营商功能。",
"com.qualcomm.qti.uimGbaApp": "UIM 卡 GBA 认证服务。不用运营商认证业务可禁。",
"com.qualcomm.qti.workloadclassifier": "负载分类服务，参与 CPU 调度与性能策略。建议保留。",
"com.qualcomm.timeservice": "高通时间服务，用户改时间后同步更新时间。可禁，影响个别时间同步。",
"com.qualcomm.uimremoteclient": "UIM 卡远程客户端（亚洲 R-UIM 相关）。可禁。",
"com.qualcomm.uimremoteserver": "UIM 卡远程服务端（亚洲 R-UIM 相关）。可禁。",
"com.qualcomm.wfd.service": "无线投屏（Miracast / WiFi Direct）服务。不用投屏可禁。",
"com.wapi.wapicertmanage": "WAPI 证书管理器。WAPI 是中国国标无线局域网安全协议，普通家用 WiFi（WPA2/3）不走它。不用国内 WAPI 热点可禁。",
"com.xiaomi.mibrain.speech": "小爱语音引擎。禁用后语音识别相关功能不可用。",
"com.xiaomi.smarthome": "米家 App，控制小米智能家居设备。不用可禁。",
"org.codeaurora.ims": "IMS 框架（VoLTE/VoWiFi/短信 over IMS）。别动。",
"vendor.qti.hardware.cacert.server": "CA 证书服务端。别动。",
"vendor.qti.iwlan": "VoWiFi（WiFi 通话）支持，移动数据卸载。别动。",
}

data_path = os.path.join(SRC, "resources", "assets", "uad_lists.json")
data = json.load(open(data_path, encoding="utf-8"))
n = 0
for pkg, zh in ZH.items():
    if pkg in data:
        data[pkg]["description"] = zh + "\n（中文说明：本机整理）"
        n += 1
json.dump(data, open(data_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("descriptions localized:", n, "/", len(ZH))

def patch(path, pairs):
    t = open(path, encoding="utf-8").read()
    hit = 0
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new); hit += 1
        else:
            print("  MISS:", os.path.basename(path), old[:40])
    open(path, "w", encoding="utf-8").write(t)
    print(" ", os.path.basename(path), hit)

patch(os.path.join(GUI, "views", "list.rs"), [
    ('"Error [TODO]"', '"错误（未处理）"'),
    ('"AppsView ready but no phone found"', '"应用视图就绪，但未找到手机"'),
    ('"Error loading remote debloat list for the phone. Fallback to embedded (and outdated) list"', '"远程清单加载失败，已回退到内嵌清单"'),
])
patch(os.path.join(GUI, "widgets", "package_row.rs"), [
    ('"Incredible! Something impossible happened!"', '"不可能：出现了无法预期的状态"'),
])
patch(os.path.join(GUI, "gui.rs"), [
    ('"Device should be selected"', '"应先选择设备"'),
])
patch(os.path.join(GUI, "main.rs"), [
    ('"Can\'t detect cache dir"', '"无法检测缓存目录"'),
])
