# 网页内容汇总



# ✅如何下载官方驱动程序

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-xia-zai-guan-fang-qu-dong-cheng-xu/ta-p/1350963](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-xia-zai-guan-fang-qu-dong-cheng-xu/ta-p/1350963)*

本文介绍如何下载官方驱动程序，尽量避免使用第三方及未知来源的驱动。

**准备工作**

|  |
| --- |
| [查询本机序列号](https://support.hp.com/cn-zh/document/ish_2898769-2609229-16) |
| [进入驱动下载页](https://support.hp.com/cn-zh/drivers/laptops) |

**【识别】**

将序列号输入到搜索框后【回车】，若弹出【无法识别】请按win键输入【系统信息】将【系统SKU】这一项填入。

![输入序列号1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123780iD3C162D062C6A9D7/image-size/large?v=v2&px=999 "输入序列号1.png")

**【下载】**

选择系统版本后点击【提交】

![选择系统版本1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123781i9B12443725943A3E/image-size/large?v=v2&px=999 "选择系统版本1.png")

选择所需的驱动，点击【下载】

![下载.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123782iC9A77DC40C35D754/image-size/large?v=v2&px=999 "下载.png")

**【安装】**

点击运行下载好的驱动

![安装.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123783i818786FD37A32719/image-size/large?v=v2&px=999 "安装.png")

点击【下一页】

![1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123784iBBC788769593E1AC/image-size/large?v=v2&px=999 "1.png")

选择【第一项】，点击【下一页】

![2.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123785i25ACF7BFDD46F5F6/image-size/large?v=v2&px=999 "2.png")

路径默认，点击【下一页】

![3.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123786i828A45B495D3C6AD/image-size/large?v=v2&px=999 "3.png")

耐心等待进度条完成后，再重启电脑即可。

![4.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123787i740777431A81EB46/image-dimensions/791x250?v=v2 "4.png")

# ✅edge更新后，看视频出现了爆音，电流样声音，乌拉乌拉不清楚。

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/edge-geng-xin-hou-kan-shi-pin-chu-xian-le-bao-yin-dian-liu-yang-sheng-yin-wu-la-wu-la-bu-qing-chu/ta-p/1350205](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/edge-geng-xin-hou-kan-shi-pin-chu-xian-le-bao-yin-dian-liu-yang-sheng-yin-wu-la-wu-la-bu-qing-chu/ta-p/1350205)*

## 问题

edge更新后，看视频出现了爆音，电流样声音，乌拉乌拉不清楚。

## 答案

1、通过Windows Update未发现异常，我将Windows最近几天推送的更新都卸载了，还能复现问题。   
2、正式版的Edge最新版本是138.0.3551.55，到官网下载了预览版月更和周更版本，周版本高于当前最新版本，均能复现问题。   
3、Microsoft Edge 已知问题网站不包含138内核版本的说明。 <https://learn.microsoft.com/en-us/deployedge/microsoft-edge-known-issues?tabs=Open>  
4、Microsoft Edge release schedule中能看到，延长稳定频道推送138.0.3551.55版本的日志是6月26日。 <https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule>  
5、Microsoft Edge 138.0.3551.55的更新说明也没有提到已知问题的说明。 Microsoft Edge 138 Web 平台发行说明（2025 年 6 月） - Microsoft Edge 开发人员文档 |Microsoft 学习   
6、强行降级了Edge版本到137.0.3296.93版本，测试功能一切正常。在同一台笔记本上安装了138.0.3551.55的BETA版本，测试能复现故障。  
  
综上所述，得出结论如下：   
1、问题的原因发生在138核心版本的更新上，Chrome浏览器也有人反馈在138核心版本也遇到相同问题。   
2、临时方案是更换不用此核心的浏览器即可解决问题，等微软发现并修复这个问题。   
3、如果非要用Edge浏览器，那么需要强制降级安装低版本的Edge，并在组策略中禁用Edge升级，或用命令行在防火墙中禁用，网上的注册表的方法不好用。   
  
补充： 强制降级安装低版本edge浏览器的方法： 低版本下载： <https://www.microsoft.com/en-us/edge/business/download?form=MA13H4&cs=3457492030> 在管理员命令提示符： msiexec /i "MicrosoftEdgeEnterpriseX64.msi" ALLOWDOWNGRADE=1 完成后，在管理员命令提示符下再输入： netsh advfirewall firewall add rule name="Disable Edge Updates" dir=out action=block program="C:\Program Files (x86)\Microsoft\EdgeUpdate\MicrosoftEdgeUpdate.exe" 在防火墙中禁用Edge Update程序更新

我在微软论坛也做了回复，详细请参考：  
[最近edge更新后，看视频出现了爆音，电流样声音，乌拉乌拉不清楚。 - Microsoft Community](https://answers.microsoft.com/zh-hans/microsoftedge/forum/all/%E6%9C%80%E8%BF%91edge%E6%9B%B4%E6%96%B0%E5%90%8E/34f9075c-b51c-43ed-8cf0-11c90062e4ce?page=1)

# ✅蓝屏，分析蓝屏，分析日志，蓝屏日志，

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/Windows-xi-tong-fen-xi-lan-ping-ri-zhi/ta-p/1343987](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/Windows-xi-tong-fen-xi-lan-ping-ri-zhi/ta-p/1343987)*

当计算机出现蓝屏故障时，可通过分析蓝屏日志定位问题根源。

**1：日志获取**

系统默认会将蓝屏日志存储于C:\Windows\Minidump目录。

![蓝屏.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121867i0F25B634ABF56366/image-size/large?v=v2&px=999 "蓝屏.png")

若该目录为空，可通过以下操作开启日志记录功能：按下 Windows 键，搜索「查看高级系统设置」，点击「启动和故障恢复」下的「设置」选项，勾选「将事件写入系统日志」，选择「小内存转储」并保存设置等待故障复现，日志会自动写入。

**2：日志分析**

使用微软官方调试工具 WinDbg 进行日志分析，该工具可直接从 Microsoft Store 下载。

![windbg.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121869iCDA01451878D0C8D/image-size/large?v=v2&px=999 "windbg.png")

**具体操作如下：**

安装完成后，将蓝屏日志文件拖放至 WinDbg窗口，待程序进度条加载完成

点击!analyze -v指令，等待分析进度完成。

![蓝屏1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121872i3543E453F432203B/image-size/large?v=v2&px=999 "蓝屏1.png")

**3：问题定位**

分析结果中的MODULE\_NAME字段会显示导致蓝屏的模块名称。

**![蓝屏2.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121873i0B9B7DD084A13446/image-size/large?v=v2&px=999 "蓝屏2.png")**

例如，本次分析中发现Netwtw12模块存在问题，经检索确认该模块与无线网卡驱动相关。更新无线网卡驱动程序后，经长时间测试验证，蓝屏问题得到彻底解决。

![蓝屏3.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121874i1395D143D9B3ECD1/image-size/large?v=v2&px=999 "蓝屏3.png")

[微软官网错误检查代码参考](https://learn.microsoft.com/zh-cn/windows-hardware/drivers/debugger/bug-check-code-reference2)

**WinDbg 等工具是分析蓝屏的“鱼”，而学会从数据中抽丝剥茧、深度思考、才是解决问题的“渔” 。**

# ✅惠普服务公众号：自助服务，温暖在线

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-fu-wu-gong-zhong-hao-zi-zhu-fu-wu-wen-nuan-zai-xian/ta-p/1341539](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-fu-wu-gong-zhong-hao-zi-zhu-fu-wu-wen-nuan-zai-xian/ta-p/1341539)*

**惠普服务公众号为用户提供一系列实用的自助功能，旨在让用户更加便捷地获取所需信息、解决各类问题。**

**24 小时智能小惠随时答疑**

![SongShuo_13-1745569696218.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121728iEB638F952C612D6A/image-size/medium?v=v2&px=400 "SongShuo_13-1745569696218.png")

使用产品过程中遇到疑问，无论是电脑运行卡顿、打印机无法打印，还是产品功能不了解，都可向小惠提问。它能迅速给出详细且准确的解答，涵盖常见问题的解决方案、使用教程等

**报修****及进展查询高效便捷**

![sj.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121726iB8FBBDF79C12E64A/image-dimensions/414x336?v=v2 "sj.jpg")

![网点.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121735iD0753B69115BFA3C/image-dimensions/395x287?v=v2 "网点.png")

自助报修：按照提示填写产品型号、故障描述等信息，就能快速完成报修流程。

进度查询：网点接单/测试维修/维修完成/等每个环节的状态清晰呈现。

保修查询：输入序列号即可查询保修起始、截止日期及保修范围等关键信息

售后网点：根据所在位置，精准定位附近的官方服务网点，同时能借助手机地图规划最佳路线，送修设备，及时解决问题。

**驱动下载**

![驱动.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121729iBAF7D048988BB8F7/image-size/medium?v=v2&px=400 "驱动.png")

精准下载：选定产品类型（如电脑、打印机等），自动筛选适配驱动。既可直接进行下载，也可以发送至邮箱备用。

**产品专区深度服务**

![Snipaste_2025-05-03_11-34-34.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121730i1464F331BC651FBA/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-34-34.png")

游戏产品专区：游戏产品专区可享受尊享服务。涵盖游戏画面设置、电脑性能优化、游戏卡顿等常见问题。

![Snipaste_2025-05-03_11-35-06.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121732iB5E83708104BADB2/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-35-06.png")

其他电脑专区：新机解包与优化设置功能，提供从开机、系统初始化到常用软件安装、性能优化的全程指导。

![Snipaste_2025-05-03_11-35-34.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121733i24BFB22906F0EF71/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-35-34.png")

打印机产品专区：专注打印机用户需求，提供多样服务。除驱动下载与安装指导外，还能解决打印常见问题，如字迹模糊、缺纸提示异常等，可按需查找故障解决方案。

**惠普服务公众号的自助功能，如同一位「全能管家」，将产品全生命周期的服务需求整合。从新手入门的驱动安装、新机设置，到日常使用的故障排查、保修查询，每一项功能都致力于让用户体验更高效、更省心。即刻关注「惠普服务」公众号，解锁一站式智能服务。**

![惠普服务公众号QR 1.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121253iC520C31E4FC61099/image-size/medium?v=v2&px=400 "惠普服务公众号QR 1.jpg")

# ✅惠普电脑管家Hp support assistant使用指南

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-dian-nao-guan-jiaHp-support-assistant-shi-yong-zhi-nan/ta-p/1332507](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-dian-nao-guan-jiaHp-support-assistant-shi-yong-zhi-nan/ta-p/1332507)*

欢迎使用惠普管家（HP Support Assistant），这是一款专为惠普电脑用户设计的智能管理工具

集成了多种实用功能，包括系统诊断、驱动更新、性能优化等，通过学习使用来确保系统安全稳定运行。

**软件安装：**

通常系统中会预装该软件，也可[手动下载](https://support.hp.com/cn-zh/help/hp-support-assistant)

首次运行可选是否登陆账户，访客身份不影响使用。

![SongShuo_0-1740968946073.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117905i4A9B219F4377D898/image-size/large?v=v2&px=999 "SongShuo_0-1740968946073.png")

**软件界面：**

左侧【产品信息】 :添加产品/使用建议/驱动更新/故障排除向导

中间【设备运行状况】:查看保修/存储容量/电池状态/Windows安全状态

右侧【修复与诊断】 ：针对故障进行诊断与修复

![SongShuo_1-1740969021896.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117906i1681233F3533E9E3/image-size/large?v=v2&px=999 "SongShuo_1-1740969021896.png")

 以下对重点功能做讲解

**驱动更新：**

自动扫描当前电脑上可更新驱动版本，便捷安装。

![SongShuo_2-1740969086860.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117907i249A88F01F052A48/image-size/large?v=v2&px=999 "SongShuo_2-1740969086860.png")

**保修信息：**

查询保修日期，若临近过保可及时进行延保

![SongShuo_3-1740969159354.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117908iDEAE5817750635D0/image-size/large?v=v2&px=999 "SongShuo_3-1740969159354.png")

**存储：**

查看当前硬盘信息，还可以进行硬件检测

![SongShuo_4-1740969220028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117909i37B8CCB03AD6A308/image-size/large?v=v2&px=999 "SongShuo_4-1740969220028.png")

**电池：**

查看电池状态，提示校准可进行手动校准，提示故障则需更换电池

![SongShuo_5-1740969336715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117910iE1EEA6B7076FA946/image-size/large?v=v2&px=999 "SongShuo_5-1740969336715.png")![SongShuo_6-1740969355792.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117911i97AF61A617BFB02C/image-size/large?v=v2&px=999 "SongShuo_6-1740969355792.png")

**Windows安全：**

检查系统安全方面的设置，例如若关闭了UAC账户控制，则提示不安全

![SongShuo_7-1740969394144.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117912iEF4F2D10EFF372F6/image-size/large?v=v2&px=999 "SongShuo_7-1740969394144.png")

**故障诊断：**

自助进行故障诊断及修复

![SongShuo_8-1740969445816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117913i7430D2214D28B181/image-size/large?v=v2&px=999 "SongShuo_8-1740969445816.png")

诊断演示：

![SongShuo_9-1740969464370.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117915i077EC70A74E55D5B/image-size/large?v=v2&px=999 "SongShuo_9-1740969464370.png")

诊断会从驱动/服务/系统设置等多个方面检测，故障解决率较高

![SongShuo_10-1740969477364.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117916iCF740DBD12EBA51E/image-size/large?v=v2&px=999 "SongShuo_10-1740969477364.png")

欢迎大家使用体验。

# ✅11代及12代处理器安装系统不识别硬盘解决方案

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/11dai-ji12dai-chu-li-qi-an-zhuang-xi-tong-bu-shi-bie-ying-pan-jie-jue-fang-an/ta-p/1331197](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/11dai-ji12dai-chu-li-qi-an-zhuang-xi-tong-bu-shi-bie-ying-pan-jie-jue-fang-an/ta-p/1331197)*

**安装系统时不识别硬盘，需要按照步骤载入硬盘驱动。**

**下载驱动：**

下载[驱动包](https://www.123865.com/s/tTXHjv-VB3Lh)，解压出VMD文件夹并复制到U盘根目录下

![1111.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117588iC74DA735F09C9158/image-size/medium?v=v2&px=400 "1111.png")

在安装界面点击【加载驱动程序】

![SongShuo_0-1740206326644.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117589i2C420602521B93F1/image-size/medium?v=v2&px=400 "SongShuo_0-1740206326644.png")

点击【浏览】选中U盘内的【VMD】文件夹后点击确定

![SongShuo_1-1740206609438.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117590i883E6742FEB07FF0/image-size/medium?v=v2&px=400 "SongShuo_1-1740206609438.png")

选中第一项，点击【安装】

![SongShuo_2-1740206966486.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117591i60F94F72C07033B0/image-size/medium?v=v2&px=400 "SongShuo_2-1740206966486.png")

安装后即可显示所有磁盘，即可正常安装系统。

![SongShuo_3-1740207181055.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117592iC549A32745E7D849/image-size/medium?v=v2&px=400 "SongShuo_3-1740207181055.png")

# ✅【技术分享】Windows 11 24H2系统访问共享文件夹提示：出现了扩展错误

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-Windows-11-24H2xi-tong-fang-wen-gong-xiang-wen-jian-jia-ti-shi-chu-xian-le-kuo-zhan-cuo-wu/ta-p/1319835](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-Windows-11-24H2xi-tong-fang-wen-gong-xiang-wen-jian-jia-ti-shi-chu-xian-le-kuo-zhan-cuo-wu/ta-p/1319835)*

在 Windows 11 24H2 中，微软对安全策略进行了调整，现在要求所有连接都必须进行SMB签名。这一变化导致用户以往使用的修改方法失效。当无法访问共享文件夹时，因为组织的安全策略会阻止未经身份验证的来宾访问，这些策略有助于保护您的电脑免受网络上不安全或恶意设备的侵害，但是当您没有通过验证需要访问时会出现错误提示如，0x80070035、0x800704f8、找不到网络路径（The network path was not found）、发生系统错误3227320323（System error 3227320323 has occurred）。

 

微软官方及论坛链接：

[https://techcommunity.microsoft.com/blog/filecab/accessing-a-third-party-nas-with-smb-in-windows-11-...](https://techcommunity.microsoft.com/blog/filecab/accessing-a-third-party-nas-with-smb-in-windows-11-24h2-may-fail/4154300)

<https://learn.microsoft.com/zh-cn/windows-server/storage/file-server/smb-signing?tabs=powershell>

 

 

解决方法：

所有的方法执行之前都需要转为本地账户，如果需要使用微软账户，可以正常取得共享文件夹访问权限的账户密码登陆后进行访问。

 

**方法一：使用 PowerShell** **命令**

**注意****：**SMB服务上不需要签名，未经身份验证的远程攻击者可以利用此攻击对SMB服务器进行中间人攻击。

已管理员身份运行系统自带的 PowerShell 窗口，依次输入以下命令：  
 

Set-SmbClientConfiguration -RequireSecuritySignature $false

   
输入后按回车，并根据提示按 Y 确认。  
 

Set-SmbClientConfiguration -EnableInsecureGuestLogons $true

   
同样，输入后按回车，并根据提示按 Y 确认。

 

![_0-1732499235981.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/114280i39C25559A5DD51B7/image-size/medium?v=v2&px=400 "_0-1732499235981.png")

 

**方法二：通过修改注册表**

新建一个文本文档，将以下内容复制粘贴进去：

 

Windows Registry Editor Version 5.00

 

[HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters]

"AllowInsecureGuestAuth"=dword:00000001

"RequireSecuritySignature"=dword:00000000

 

保存文件后，将文件扩展名从.txt更改为.reg，然后双击运行。请注意，修改注册表后需要重启系统才能生效。

 

![_1-1732499235982.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/114281iB754D34C59320D88/image-size/medium?v=v2&px=400 "_1-1732499235982.png")

 

**方法三：通过组策略进行设置（适用于除了家庭版支持组策略的系统）**

按Windows+R键，打开运行，输入gpedit.msc，打开本地组策略编辑器，定位至“本地计算机策略 > 计算机配置 > 管理模板 > 网络 > Lanman 工作站”，在此处启用“允许不安全的来宾登录”策略。  
   
继续在组策略编辑器中，定位至“本地计算机策略 > 计算机配置 > Windows 设置 > 安全设置 > 本地策略 > 安全选项”，然后禁用“Microsoft 网络客户端：对通信进行数字签名（始终）”策略。

 

 

Q&A

1. 使用命令或注册表项的方式修改后再次尝试访问依旧需要“输入网络凭证”。  
   解决方案：如果是微软账户，建议为本地账户。  
   ![_2-1732499235983.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/114282i52BC971C92C4EC6F/image-size/medium?v=v2&px=400 "_2-1732499235983.png")
2. 转换为本地账户后访问共享文件夹地址，提示“出现了扩展错误”。  
   解决方案：可以使用“Get-SmbClientConfiguration | FL RequireSecuritySignature”可以查看SMB 签名在 SMB 客户端的状态，

如果返回的信息为 **True**，则启用了 SMB 签名，需要执行命令将其禁用，如果返回的信息为 **False**，则表示禁用了 SMB 签名。

![_3-1732499235986.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/114283iEF58DDB60454415D/image-size/medium?v=v2&px=400 "_3-1732499235986.png")

1. 提示网络错误  
   解决方案：当前机器是否有正常连接网络，如果已经正常连接，可以再查看一下SMB签名是否已禁用。  
     
   ![_4-1732499235991.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/114284iD22398250A900252/image-size/medium?v=v2&px=400 "_4-1732499235991.png")

# ✅【技术分享】笔记本/台式机短按开机键无法开机

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-bi-ji-ben-tai-shi-ji-duan-an-kai-ji-jian-wu-fa-kai-ji/ta-p/1310528](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-bi-ji-ben-tai-shi-ji-duan-an-kai-ji-jian-wu-fa-kai-ji/ta-p/1310528)*

新版的bios中是有电源按钮防误触的功能，默认是开启的。如果启用此设置会将激活该按钮所需的按下时间增加到300毫秒。禁用设置后，按钮会在50毫秒内响应按键。（位置如图）

![_0-1727161042730.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111968i652DF73340EE4293/image-size/medium?v=v2&px=400 "_0-1727161042730.png")

操作完成之后建议通电后或关机再二次开机间隔10s以上测试。

# ✅【解决方案】关机重启后应用还在桌面需要如何设置？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-guan-ji-zhong-qi-hou-ying-yong-hai-zai-zhuo-mian-xu-yao-ru-he-she-zhi/ta-p/1302330](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-guan-ji-zhong-qi-hou-ying-yong-hai-zai-zhuo-mian-xu-yao-ru-he-she-zhi/ta-p/1302330)*

## 问题：关机重启后应用还在桌面需要如何设置？

## 答案

开始菜单-电源选项-登录选项设置-关闭自动保存可重启的应用，并在我重新登录时将他们重启的开关关闭，之后开始--电源--关机，之后开机尝试，就可以设置成功啦，快去试试吧~

![_1-1722306287311.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109799iB12AE69F74627788/image-size/medium?v=v2&px=400 "_1-1722306287311.png")![_0-1722306237665.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109798i02CA956E1E1A7198/image-size/medium?v=v2&px=400 "_0-1722306237665.png")

# ✅【解决方案】笔记本漏电怎么办？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-bi-ji-ben-lou-dian-zen-me-ban/ta-p/1303125](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-bi-ji-ben-lou-dian-zen-me-ban/ta-p/1303125)*

**漏电检查过程**

如果您机器**连接电源使用时，触碰外壳有电流感**，建议做以下排查步骤

此原因可能是因为使用的电源环境中，缺少了**【地线】**

首先要了解下，**【地线】定义**

![_4-1722828816217.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110028iD93C9A1788CCD2D9/image-size/medium?v=v2&px=400 "_4-1722828816217.png")

**地线**是在电系统或电子设备中，接大地、接外壳或接参考电位为零的导线。**一般电器上，地线接在外壳上**，以防电器因内部绝缘破坏外壳带电而引起的触电事故。**地线是接地装置的简称**。地线又分为**工作接地和安全性接地**。**为防止人们在使用家电及办公等电子设备时发生触电事故而采取的保护接地, 就是一种安全性接地护线。**

通过定义可以看出，如果您家中或者办公室中，墙面插座地线接地良好的话，即使机器内部漏电到外壳，因为外壳接了地线，电流也会通过地线直接导入大地，外壳电位为零，不会导致外壳带电。

![_5-1722828833217.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110029i389C8BE4244D857D/image-size/medium?v=v2&px=400 "_5-1722828833217.png")

所以需要检测家中或者办公室中的插座面板地线是否接地良好

**地线未接或者地线虚接，零线和地线接反，都会造成地线带电**

尽量**不要使用插线板测试**，**请更换不同屋子的墙上插座测试**

如果家中所有屋子测不出结果，可以将**机器带到办公室或者例如麦当劳等公共环境中的插座做测试**

建议使用**【相位仪】检测**。如果没有相位仪等专业仪器，以上对此的测试方法都能检测出来插座面板地线是否接地良好

不建议使用 感应检测电笔，可以使用**数字万用表检测**

![_6-1722828846562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110030i9FC6A0F9E532A6AE/image-size/medium?v=v2&px=400 "_6-1722828846562.png")

注意：笔记本电脑和家中大部电器设备一样，都有三项插头，**其中最上方的就是【接地】项**，外壳电流都会通过地线直接导入大地，可以防止人们在使用家电及办公等电子设备时发生触电事故而采取的保护接地。

并且，**大部分笔记本电脑外壳是金属材质**，**具有导电性**，所以**没有连接地线或者接地不良的情况下，触碰外壳就会有电流感。**

此情况**并非机器质量问题**，**替换到有地线或者接地良好的用电环境中即可解决。**

# ✅【使用指南】惠管家，e管家，惠普管家傻傻分不清楚？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-guan-jia-e-guan-jia-hui-pu-guan-jia-sha-sha-fen-bu-qing-chu/ta-p/1304341](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-guan-jia-e-guan-jia-hui-pu-guan-jia-sha-sha-fen-bu-qing-chu/ta-p/1304341)*

惠普管家HPSA：<https://support.hp.com/cn-zh/help/hp-support-assistant>

惠管家【白底】：<https://hp-static.coocare.com/download/download.html>

E管家：<http://wy.coocare.com/hpcloud/>

4006885080也可

# ✅【使用指南】Z8 G4 机型如何在BIOS里开启虚拟化

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-Z8-G4-ji-xing-ru-he-zaiBIOS-li-kai-qi-xu-ni-hua/ta-p/1304672](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-Z8-G4-ji-xing-ru-he-zaiBIOS-li-kai-qi-xu-ni-hua/ta-p/1304672)*

1. 开机时连续点击键盘【F10】，进入BIOS菜单。

![_0-1723792790013.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110416i8139E2F61FEBD27E/image-size/medium?v=v2&px=400 "_0-1723792790013.png")

2. 横向菜单选择【Security】，然后选择【System Options】选项。

![_1-1723792790016.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110417iDD0E5A6852B59976/image-size/medium?v=v2&px=400 "_1-1723792790016.png")

3. 找到虚拟化选项，对勾选中即为开启，对勾取消即为关闭。

![_2-1723792790018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110418iAA396419E4180652/image-size/medium?v=v2&px=400 "_2-1723792790018.png")

4.勾选完成后按【F10】键，选择【Yes】退出。

注：

VTx技术，是一个主虚拟化技术，正常如果要实现虚拟化的功能，则需要开启此项目；

VTd 技术，又称为虚拟I/O技术，此功能是在安装的虚拟系统中可以直接调用计算机的I/O设备，如果没有此功能，则安装的虚拟系统只能通过软件桥接计算机的I/O设备。

如果不清楚要实现哪种类型的虚拟化，建议将两项都开启。

# ✅【技术分享】打开屏幕盖子自动开机

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-da-kai-ping-mu-gai-zi-zi-dong-kai-ji/ta-p/1302230](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-da-kai-ping-mu-gai-zi-zi-dong-kai-ji/ta-p/1302230)*

可以在BIOS中Advanced->Boot Options中取消勾选Power On When Lid is Opened

![_2-1722236682460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109770i9A5C8079B59A5D75/image-size/medium?v=v2&px=400 "_2-1722236682460.png")  
![_1-1722236669498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109769i4C2DEDF507C505EB/image-size/medium?v=v2&px=400 "_1-1722236669498.png")

# ✅【解决方案】来消息自动弹窗怎么办？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-lai-xiao-xi-zi-dong-dan-chuang-zen-me-ban/ta-p/1302225](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-lai-xiao-xi-zi-dong-dan-chuang-zen-me-ban/ta-p/1302225)*

开始-设置--辅助功能--音频--闪烁活动窗口标题栏  
开始--设置--轻松使用--音频--闪烁活动窗口标题栏

![_0-1722236366534.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109767iEE105C5E16C21DEC/image-size/medium?v=v2&px=400 "_0-1722236366534.png")

# ✅【技术分享】win11系统下更改文本大小

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-win11xi-tong-xia-geng-gai-wen-ben-da-xiao/ta-p/1301767](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-win11xi-tong-xia-geng-gai-wen-ben-da-xiao/ta-p/1301767)*

![_0-1721899290789.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109622iB015FC86C533E49F/image-size/medium?v=v2&px=400 "_0-1721899290789.png")![_1-1721899290791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109623i31DE36367EBEF0CC/image-size/medium?v=v2&px=400 "_1-1721899290791.png")

1. 鼠标【左键】点击【开始】，选择【设置】![_2-1721899290877.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109624iDFBF83DF116D899F/image-size/medium?v=v2&px=400 "_2-1721899290877.png")![_3-1721899290791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109627i656809EBBAE6541B/image-size/medium?v=v2&px=400 "_3-1721899290791.png")
2. 在【系统】下找到【屏幕】--【缩放】，点进去

![_4-1721899290790.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109625iB147EF1CDAF75D17/image-size/medium?v=v2&px=400 "_4-1721899290790.png")![_5-1721899290839.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109626i222DA2AA1C066DE6/image-size/medium?v=v2&px=400 "_5-1721899290839.png")

1. 点击【文本大小】右侧小三角，点进去，拖到滑块，【应用】 ![_6-1721899290792.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109630iD594F31105B91F0E/image-size/medium?v=v2&px=400 "_6-1721899290792.png")

![_7-1721899290792.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109628iCBA89AD23C8EE49B/image-size/medium?v=v2&px=400 "_7-1721899290792.png")

**注：**

1. 此设置的默认值通常为【 最左侧】，越小显示会越清晰，全局文本生效。
2. 更改数值后，无需重启电脑。

**3**.开始--设置--辅助功能--文本大小—滑动大小—应用，也可 以更改

![_8-1721899290790.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109629iFF65D247565427C5/image-size/medium?v=v2&px=400 "_8-1721899290790.png")

# ✅【技术分享】win10系统下更改文本大小

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-win10xi-tong-xia-geng-gai-wen-ben-da-xiao/ta-p/1301755](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-win10xi-tong-xia-geng-gai-wen-ben-da-xiao/ta-p/1301755)*

1. 鼠标【左键】点击【开始】，选择【设置】

![_0-1721899017305.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109618i847EB653EC52C578/image-size/medium?v=v2&px=400 "_0-1721899017305.png")![_1-1721899017306.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109619i7695586AAC2C280A/image-size/medium?v=v2&px=400 "_1-1721899017306.png")

1. 在【windows设置】中找到【轻松使用】下【显示】，点进去

![_2-1721899017712.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109620i13CF63B681307E13/image-size/medium?v=v2&px=400 "_2-1721899017712.png")

1. 点击【放大文本】下面小三角，拖到滑块，【应用】

![_3-1721899017727.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109621i30385BA4EFE48AE9/image-size/medium?v=v2&px=400 "_3-1721899017727.png")

**注：**

1. 此设置的默认值通常为【 最左侧】，越小显示会越清晰，全局文本生效。
2. 更改数值后，无需重启电脑。

# ✅【解决方案】win11添加隐藏SSID的wifi网络

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-win11tian-jia-yin-cangSSID-dewifi-wang-luo/ta-p/1301750](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-win11tian-jia-yin-cangSSID-dewifi-wang-luo/ta-p/1301750)*

win11添加隐藏SSID的wifi网络

1、点击【开始】，选择【设置】

![_0-1721898864210.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109614i06FFDE6C1747FC78/image-size/medium?v=v2&px=400 "_0-1721898864210.png")

2、点击【网络和Internet】，选择【WLAN】

![_1-1721898864010.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109613iF6F072B60DA08FD7/image-size/medium?v=v2&px=400 "_1-1721898864010.png")

3、点击【WLAN】后，选择【管理已知网络】

![_2-1721898864179.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109615iFE2176D1D7620213/image-size/medium?v=v2&px=400 "_2-1721898864179.png")

4、点击【添加网络】

![_3-1721898863968.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109616iA260A7F7F34B8EEF/image-size/medium?v=v2&px=400 "_3-1721898863968.png")

5、在网络名称处，输入要加入的wifi网络的名称

在安全类型处，选择对应的选项【此选项要对应路由器中密码设置时，选择的安全类型】

在安全密钥处，输入要加入的wifi网络的密码

自动连接要勾选

即使此网络未广播也进行连接要勾选

最后点击保存，完成设置和连接

![_4-1721898863966.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109617iFFC10B6C24E95C75/image-size/medium?v=v2&px=400 "_4-1721898863966.png")

# ✅【解决方案】windows不是正版

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-windows-bu-shi-zheng-ban/ta-p/1301741](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-windows-bu-shi-zheng-ban/ta-p/1301741)*

**win7****系统提示“此windows副本不是正版”怎么办**

1. 点击左下角的“开始”按钮，然后在搜索框中输入“cmd”，按回车键，接着就会弹出如下图所示的窗口：

![_0-1721898244661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109610iA9D7461FF1AEFAD5/image-size/medium?v=v2&px=400 "_0-1721898244661.png")

接着在光标后面输入“SLMGR -REARM”（注意中间有空格）按回车键，当出现Windows script host窗口后点击“OK”，然后重启电脑即可。如下图所示：

![_1-1721898244634.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109611i61FFEA14361CBCAC/image-size/medium?v=v2&px=400 "_1-1721898244634.png")

以上就是“此windows副本不是正版”问题的解决方法了，有遇上“此windows副本不是正版”问题的朋友，可以按照上面所介绍的方法去解决。

![_2-1721898244662.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109612i93953873DCAD95BF/image-size/medium?v=v2&px=400 "_2-1721898244662.jpeg")

# ✅【技术分享】如何查看电脑里的WIFI密码

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-cha-kan-dian-nao-li-deWIFI-mi-ma/ta-p/1301732](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-cha-kan-dian-nao-li-deWIFI-mi-ma/ta-p/1301732)*

操作系统: Microsoft Windows 10 (64-bit)

**方式一：直接查看无线网络密码**

电脑连上需查看密码的无线网络后，右击桌面右下角的网络图标，依次选择【网络和Internet设置】【WLAN】【网络和共享中心】。

![_0-1721897988426.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109603i1B6DCA5F5E73EEC7/image-size/medium?v=v2&px=400 "_0-1721897988426.jpeg")

点击已连接的无线网络。

![_1-1721897988425.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109604i6644320D9418D282/image-size/medium?v=v2&px=400 "_1-1721897988425.jpeg")

依次点击【无线属性】【安全】，勾选下方【显示字符】即可。

![_2-1721897988424.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109605i9966C4B9CF7EE213/image-size/medium?v=v2&px=400 "_2-1721897988424.jpeg")![_3-1721897988439.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109606i36357098C844DAA1/image-size/medium?v=v2&px=400 "_3-1721897988439.jpeg")

**方式二：通过命令提示符查看无线网络密码**

首先，在开始菜单输入“cmd”进入命令提示符模式。

# ✅【技术分享】关闭通电自动开机

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-guan-bi-tong-dian-zi-dong-kai-ji/ta-p/1301736](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-guan-bi-tong-dian-zi-dong-kai-ji/ta-p/1301736)*

产品名称: 280 G4

操作系统: Microsoft Windows 10 (64-bit)

Advanced(先进)—boot options（启动选项）—after power loss（掉电之后）—power off

![_0-1721898113077.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109607i6C0ADC8FCFD2303F/image-size/medium?v=v2&px=400 "_0-1721898113077.png")

 

 

 

 

 

 

 

 

 

 

Advanced(先进)—power management options(电源管理选项)—s5maximum power savings（s5最大节能）--勾选

 

![_1-1721898113120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109608iB3D98AAE1019DDD1/image-size/medium?v=v2&px=400 "_1-1721898113120.png")

 

 

系统下操作：

计算机—右键管理—设备管理器—网络适配器—找到自己的网卡—右键点击属性—选择上方的电源管理—把允许此设备唤醒计算机的勾取消—确认

![_2-1721898113104.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/109609i76D77B50E0B952DF/image-size/medium?v=v2&px=400 "_2-1721898113104.png")

# ✅【解决方案】开机蓝屏并提示csagent.sys报错

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-kai-ji-lan-ping-bing-ti-shicsagent-sys-bao-cuo/ta-p/1300730](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-kai-ji-lan-ping-bing-ti-shicsagent-sys-bao-cuo/ta-p/1300730)*

## 问题

开机蓝屏并提示csagent.sys报错

## 答案

此问题怀疑和计算机安装的CrowdStrike安全软件更新有关，如果是公司使用的计算机建议联系公司IT确认。

如果是个人使用的计算机，可以参考下面方法尝试解决。

1、请访问<https://account.microsoft.com/devices/recoverykey>获取BitLocker恢复密钥。  
2、连续3次开机无法进入系统后，再次开机后可以选择高级选项，选择疑难解答，再选择命令提示符，输入BitLocker恢复密钥，在命令提示符窗口输入c:到C盘根目录，再输入cd C:\windows\system32\drivers，到C:\windows\system32\drivers目录，输入ren空格crowdstrike空格crowdstrikegan回车，文件名更改成功后重新启动计算机即可。（crowdstrikegan可以是任何名称）

# ✅【解决方案】电脑开机弹出BitLocker recovery无法进入系统

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-dian-nao-kai-ji-dan-chuBitLocker-recovery-wu-fa-jin-ru-xi-tong/ta-p/1293042](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-dian-nao-kai-ji-dan-chuBitLocker-recovery-wu-fa-jin-ru-xi-tong/ta-p/1293042)*

## 问题

**电脑开机弹出****BitLocker recovery无法进入系统**

![_0-1717133581721.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107166iC11B861B7F941035/image-size/medium?v=v2&px=400 "_0-1717133581721.png")

## 答案

* **如果记得所使用的微软账户：**  
  可直接打开下面链接登陆，按提示输入用户名密码，登陆后会自动跳转到BitLocker恢复密钥页面，找到对应的48位Key输入即可。  
  <https://account.microsoft.com/devices/recoverykey>
* **如果不记得所使用的微软账户：**  
  需要联系微软找回微软账户，方式如下：  
  ●  自助端：[自助找回微软账户](https://account.live.com/username/recover)  
  ●  Web端：[联系我们 - Microsoft 支持部门](https://support.microsoft.com/zh-cn/contactus/)  
  ●  电话端：4008203800
* **如果记得所使用的微软账户，但登陆后没有任何****BitLocker****恢复密钥的信息，有两种情况：**  
  ● 使用的可能是其他微软账户登陆的系统（建议回忆是否使用过其他微软账户登陆过系统，用其他微软账户查找BitLocker恢复密钥测试）  
  ● BitLocker恢复密钥上传到微软账号的过程中出现了问题（没有BitLocker恢复密钥硬盘无法解锁）

注意：使用Windows专业版系统，域账户遇到BitLocker恢复密钥问题，建议联系公司IT处理。

# ✅【技术分享】照相机无法使用，报错代码19

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-zhao-xiang-ji-wu-fa-shi-yong-bao-cuo-dai-ma19/ta-p/1292496](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-zhao-xiang-ji-wu-fa-shi-yong-bao-cuo-dai-ma19/ta-p/1292496)*

## 问题

windows系统【相机】无法使用，驱动程序报错代码19

![_0-1716879353206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107004i04D28E091947B71A/image-size/medium?v=v2&px=400 "_0-1716879353206.png")

## 答案

解决方法：

win+R输入regedit回车，打开注册表编辑器，

然后依次展开HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Control\Class\{ca3e7ab9-b4c3-4ae6-8251-579ef933890f} 之后，

在右面窗口找到并删除“upperfilter”项之后将照相机驱动卸载后点击扫描改动驱动设备后解决。

（重要数据请在操作前自行备份）

# ✅【解决方案】电脑屏幕显示变成了黑白色

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-dian-nao-ping-mu-xian-shi-bian-cheng-le-hei-bai-se/ta-p/1292511](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-dian-nao-ping-mu-xian-shi-bian-cheng-le-hei-bai-se/ta-p/1292511)*

## 问题

电脑屏幕显示变成了黑白色，该如何解决

![_0-1716880835142.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107009iA4CC987ACA70CD02/image-size/medium?v=v2&px=400 "_0-1716880835142.png")

## 答案

出现此类情况一般是开启了【颜色滤镜】功能导致，可在系统设置中【辅助功能】的【颜色滤镜】关闭即可

另外大多数出现此问题，都是因为键盘快捷建触发，建议将下方快捷方式触发也关闭掉。

![_1-1716880950775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107011iA4016427E0A70167/image-size/medium?v=v2&px=400 "_1-1716880950775.png")

# ✅【解决方案】如何关闭开机自动弹出 Windows PowerShell窗口

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-ru-he-guan-bi-kai-ji-zi-dong-dan-chu-Windows-PowerShell-chuang-kou/ta-p/1292492](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-ru-he-guan-bi-kai-ji-zi-dong-dan-chu-Windows-PowerShell-chuang-kou/ta-p/1292492)*

## 问题

开机时Windows Power Shell窗口自启动如何关闭？

## 答案

1：当Windows终端打开时，进入【设置】

![_0-1716878922861.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107001i6B6C92F7596B9C50/image-size/large?v=v2&px=999 "_0-1716878922861.png")

2：在【设置】中关闭【在计算机启动时启动】即可

![_1-1716879012009.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/107002i67AEFF69DA13F268/image-size/large?v=v2&px=999 "_1-1716879012009.png")

# ✅【解决方案】windows11系统如何暂时关闭Windows更新

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-windows11xi-tong-ru-he-zan-shi-guan-biWindows-geng-xin/ta-p/1290699](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-windows11xi-tong-ru-he-zan-shi-guan-biWindows-geng-xin/ta-p/1290699)*

关于Windows 更新问题，几多欢喜几多愁，使用过程中均会有遇到更新导致系统问题。众所周知，Windows更新为强制更新，因此无法彻底关闭，但是通过如下的方式可以暂时停止更新功能，在停止时间结束后系统会强制更新一次后可以再继续暂停。

win11暂停更新方式如下：

点击就【开始】--【设置】--【windows 更新】--【暂停更新】，可以选择暂停的时间

• 最小暂停1周

• 最多暂停5周

![Dannywu_1-1715835028671.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106483i355367BDD7E54931/image-size/medium?v=v2&px=400 "Dannywu_1-1715835028671.png")

同时，也可以通过，服务中关闭Windows update 暂停更新

# ✅【使用指南】windows11系统如何录屏

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-windows11xi-tong-ru-he-lu-ping/ta-p/1290706](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-windows11xi-tong-ru-he-lu-ping/ta-p/1290706)*

一、使用windows11自带的录制游戏功能

1. 点击【开始】--【设置】--【游戏】--【屏幕截图】

![Dannywu_6-1715835329272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106484iE9B2FDD6A808CFC8/image-size/medium?v=v2&px=400 "Dannywu_6-1715835329272.png")

2.将【录制游戏过程】改为【开】

![Dannywu_7-1715835345678.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106485i769C8EF60A336AD3/image-size/medium?v=v2&px=400 "Dannywu_7-1715835345678.png")

5.按组合键【WIN+alt+G】调出游戏栏，点击【开始录制】

![Dannywu_8-1715835366625.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106486iBC7AEC6FFBF4550C/image-size/medium?v=v2&px=400 "Dannywu_8-1715835366625.png")

6.当出现【停止录制】按钮后切换到游戏中即可

![Dannywu_9-1715835388725.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106487iD45CB9152BA00031/image-size/medium?v=v2&px=400 "Dannywu_9-1715835388725.png")

7.游戏界面中有缩小的【停止录制】如果录制完成直接点击【停止录制】即可

![Dannywu_10-1715835406077.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106488i04A2123F15DFBB06/image-size/medium?v=v2&px=400 "Dannywu_10-1715835406077.png")

8.默认录制的视频文件会保存在【C:\Users\您的用户名\Videos\Captures\】目录中

![Dannywu_11-1715835426313.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106489i181196BA08B13D93/image-size/medium?v=v2&px=400 "Dannywu_11-1715835426313.png")

二、 使用第三方录制软件

可以自行搜索【录制屏幕软件】但是涉及第三方软件测试问题，需要注意使用方式以及产品说明等

# ✅【技术分享】windows11系统如何设置时间与网络同步

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-windows11xi-tong-ru-he-she-zhi-shi-jian-yu-wang-luo-tong-bu/ta-p/1290725](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-windows11xi-tong-ru-he-she-zhi-shi-jian-yu-wang-luo-tong-bu/ta-p/1290725)*

1. 搜索【控制面板】，将其打开

![Dannywu_0-1715836650844.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106499i0808CB329FBA1F88/image-size/medium?v=v2&px=400 "Dannywu_0-1715836650844.png")

2.右上角【查看方式】改为【大图标】

![Dannywu_1-1715836666482.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106500i310DDA8B76B698AE/image-size/medium?v=v2&px=400 "Dannywu_1-1715836666482.png")

3.选择【日期和时间】选项

![Dannywu_2-1715837423732.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106501i6FBC979148E52D73/image-size/medium?v=v2&px=400 "Dannywu_2-1715837423732.png")

4.单击【Internet时间】菜单，点击【更改设置】选项

![Dannywu_3-1715837442534.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106502iAC728854B8CA9C8B/image-size/medium?v=v2&px=400 "Dannywu_3-1715837442534.png")

5.勾选【与Internet时间服务器同步】选项，点击【立即更新】后点击【确定】即可

温馨提示：时间同步主要受网络影响，如果时间无法校准，可以选择【服务器】切换测试或者更换网络或者其他时间段再次同步，多次同步时失败建议关闭网络自动同步功能减少自动同步错误的影响。

![Dannywu_4-1715837472247.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106503i9A6AEF17D59EA1B1/image-size/medium?v=v2&px=400 "Dannywu_4-1715837472247.png")

# ✅【使用指南】windows11系统如何更改本地账户名称

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-windows11xi-tong-ru-he-geng-gai-ben-de-zhang-hu-ming-cheng/ta-p/1290765](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-windows11xi-tong-ru-he-geng-gai-ben-de-zhang-hu-ming-cheng/ta-p/1290765)*

在使用微软帐户登录的时候，有些时候会因为网络问题，无法登录或者登录缓慢的问题，那么是否可以考虑切换到本地帐户来解决？可以做一下测试

1.同时按下Windows徽标键+R键，调出“运行”框；

![Dannywu_0-1715845694944.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106509i86CE2A60F17F378C/image-size/medium?v=v2&px=400 "Dannywu_0-1715845694944.png")

2.输入命令【control】，并点击【确定】，即可打开控制面板

![Dannywu_1-1715845715091.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106510i6EFCD3226F35305C/image-size/medium?v=v2&px=400 "Dannywu_1-1715845715091.png")

3.选择【用户账户】

![Dannywu_2-1715845730867.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106511i0795294F36B159DB/image-size/medium?v=v2&px=400 "Dannywu_2-1715845730867.png")

4.点击【用户帐户】

![Dannywu_3-1715845749997.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106512i1D304D4015970112/image-size/medium?v=v2&px=400 "Dannywu_3-1715845749997.png")

5.点击【更改帐户名称】

![Dannywu_4-1715845768462.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106513i833A9D793889E16A/image-size/medium?v=v2&px=400 "Dannywu_4-1715845768462.png")

6.输入新名称，点击【更改名称】即可

![Dannywu_5-1715845782612.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106514i3DB4C703B02BDD63/image-size/medium?v=v2&px=400 "Dannywu_5-1715845782612.png")

7.完成界面

![Dannywu_6-1715845797744.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106515i6DC024AEAAEA4881/image-size/medium?v=v2&px=400 "Dannywu_6-1715845797744.png")

# ✅【使用指南】键盘快捷按键（功能键）图标介绍

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-jian-pan-kuai-jie-an-jian-gong-neng-jian-tu-biao-jie-shao/ta-p/1290791](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-jian-pan-kuai-jie-an-jian-gong-neng-jian-tu-biao-jie-shao/ta-p/1290791)*

键盘快捷按键图标含义，以下图标受机型和配置的不同会有其中一部分按键，可以对照键盘实际图标参考，如果没有忽略即可。

**笔记本特殊按键图标**

![Dannywu_0-1715849942437.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106521i352AE94F13F7058A/image-size/medium?v=v2&px=400 "Dannywu_0-1715849942437.png")

F1~F12功能按键对应图标介绍

![Dannywu_1-1715849977960.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106522i74A3DBDBE39894E2/image-size/medium?v=v2&px=400 "Dannywu_1-1715849977960.png")

![Dannywu_2-1715849989063.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106523iE52DD66FE6297F79/image-size/medium?v=v2&px=400 "Dannywu_2-1715849989063.png")

台式键盘常见的图标介绍

![Dannywu_3-1715850027067.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106524i4BA8B87919A92E4D/image-size/medium?v=v2&px=400 "Dannywu_3-1715850027067.png")

# ✅【技术分享】windows11系统如何重置应用商店？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-windows11xi-tong-ru-he-zhong-zhi-ying-yong-shang-dian/ta-p/1290800](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-windows11xi-tong-ru-he-zhong-zhi-ying-yong-shang-dian/ta-p/1290800)*

1. 点击【开始】--【设置】--【系统】--【系统组件】

![1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106526i9C3B5A4CCA4CA57F/image-size/large?v=v2&px=999 "1.png")

2. 找到应用商店（Microsoft Store）点击【高级选项】

![2.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106528iF21D48BCEE0D43C9/image-size/large?v=v2&px=999 "2.png")

3. 可以选择【修复】或者【重置】

![3.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106529i6A3BF12273B54CE6/image-size/large?v=v2&px=999 "3.png")

# ✅【技术分享】瘦客户机如何设置需要连接的打印机和U盘（使用vmvare连接虚拟机）

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-ru-he-she-zhi-xu-yao-lian-jie-de-da-yin-ji-heU-pan-shi-yongvmvare-lian-jie-xu-ni-ji/ta-p/1290831](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-ru-he-she-zhi-xu-yao-lian-jie-de-da-yin-ji-heU-pan-shi-yongvmvare-lian-jie-xu-ni-ji/ta-p/1290831)*

瘦客户机 thinpro 7.2 使用vmvare连接虚拟机，如何设置需要连接的打印机和U盘，如下步骤可以参考

1、远程协议选择vmware

![Dannywu_0-1715861430975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106539iB3897D35D15988A7/image-size/medium?v=v2&px=400 "Dannywu_0-1715861430975.png")

2、rdp体验 勾选设备映射

![Dannywu_1-1715861445502.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106540i64678C98D44B4A20/image-size/medium?v=v2&px=400 "Dannywu_1-1715861445502.png")

3、打印机选项选择usb重定向

![Dannywu_2-1715861462560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106541i624F2739DC2B9B12/image-size/medium?v=v2&px=400 "Dannywu_2-1715861462560.png")

4、USB设备里面要选中要重定向的设备

![Dannywu_3-1715861520226.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106542iFA172B977D768754/image-size/medium?v=v2&px=400 "Dannywu_3-1715861520226.png")

# ✅【使用指南】WIN10系统如何更改微软账户名称

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-WIN10xi-tong-ru-he-geng-gai-wei-ruan-zhang-hu-ming-cheng/ta-p/1290839](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-WIN10xi-tong-ru-he-geng-gai-wei-ruan-zhang-hu-ming-cheng/ta-p/1290839)*

微软账户名称的修改，是需要登录到微软的官网进行修改：

1.点击开始—设置—账户，在这里会显示当前的微软账户名称，然后点击“管理我的Microsoft账户”；

![Dannywu_0-1715861675210.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106543i5A1BBEB20AAE8852/image-size/medium?v=v2&px=400 "Dannywu_0-1715861675210.png")

2..会弹出微软的网站并自动登录当前的微软账户，请选择页面中的用户名

![Dannywu_1-1715861695470.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106544iB75F275C2111F055/image-size/medium?v=v2&px=400 "Dannywu_1-1715861695470.png")

2-找到您的信息中-点击“编辑名称”；

![Dannywu_2-1715861723120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106545iD69AA2F9BB429011/image-size/medium?v=v2&px=400 "Dannywu_2-1715861723120.png")

3.可以重新编写当前的用户名信息，并输入页面中的验证码，然后点击“保存”

![Dannywu_3-1715861743164.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106546i24883E2DB7FD725B/image-size/medium?v=v2&px=400 "Dannywu_3-1715861743164.png")

4.微软官网更改后的界面;

![Dannywu_4-1715861764146.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106547iD918C2D7298E92E2/image-size/medium?v=v2&px=400 "Dannywu_4-1715861764146.png")

5.由于是在微软官网上修改的用户名称，所以当前电脑的账户信息有可能还是修改前的名称，这个会跟您当前的网络状态有关系，稍等一段时间之后，就会发现系统的账户信息也会发生改变；

![Dannywu_5-1715861799970.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106548iA4B69CEA682BB53B/image-size/medium?v=v2&px=400 "Dannywu_5-1715861799970.png")

6.重启机器之后，登录界面的名称也会发生改变。

# ✅【技术分享】如何更改显存大小？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-geng-gai-xian-cun-da-xiao/ta-p/1270783](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-geng-gai-xian-cun-da-xiao/ta-p/1270783)*

## 问题

战X2023和战99 2023移动工作站如何更改显存大小

## 答案

可以在BIOS下和系统中更改设置调整显存大小。

1. BIOS：Advanced->Build In Device中将Video memory size将下拉菜单改为Gaming Optimized，保存退出，进入系统生效。
2. 系统：打开AMD显卡控制台，依次选则【性能】->【调整】，将系统中的内存优化器右侧下拉菜单改成【游戏】，在提示窗口中选继续，重启系统后生效。

* 当系统内存为16G时，更改之后显卡独立显存为2G，
* 当系统内存为32G时，更改之后显卡独立显存为4G

(参考下面图片)

![_0-1704175177667.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/101171i22FCDED93AB76102/image-size/medium?v=v2&px=400 "_0-1704175177667.png")![_1-1704175177678.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/101170i0B54D5A6B6B2EDE9/image-size/medium?v=v2&px=400 "_1-1704175177678.png")![_2-1704175177686.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/101172i06084A5E4D36C4AA/image-size/medium?v=v2&px=400 "_2-1704175177686.png")

# ✅【使用指南】如何联系惠管家

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-ru-he-lian-xi-hui-guan-jia/ta-p/1276851](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-ru-he-lian-xi-hui-guan-jia/ta-p/1276851)*

一、有两种方式可以打开【惠管家】软件获取人工帮助

1. 双击桌面的【惠管家】图标

![Dannywu_7-1708430307215.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102825i89CA28037C49458E/image-size/medium?v=v2&px=400 "Dannywu_7-1708430307215.png")

如果桌面没有【惠管家】图标，也可以桌面左下角的【搜索框】中，搜索该软件

![Dannywu_8-1708430320018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102826i287F63FE26DBDF9C/image-size/medium?v=v2&px=400 "Dannywu_8-1708430320018.png")

2. 如果您桌面的右下角已经出现了一个小机器人，将鼠标移动过去，选择【求助】

![Dannywu_9-1708430328761.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102827i8CD43897867A5344/image-size/medium?v=v2&px=400 "Dannywu_9-1708430328761.png")

二、打开惠管家之后，就可以看到人工的队列，随意选择一个，就可以进行沟通

![Dannywu_10-1708430338708.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102828i8B2723B2A216BFE7/image-size/medium?v=v2&px=400 "Dannywu_10-1708430338708.png")

三、对于惠管家使用有任何的问题，根据软件的版本不同可以选择如下联系方式：

1） 左侧是蓝色边框，并显示有电话：400-688-5080

![Dannywu_11-1708430348012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102829iD98B55568A571C9F/image-size/medium?v=v2&px=400 "Dannywu_11-1708430348012.png")

2) 左边是白色边框，可在微信中联系【人工客服】帮您反馈

![Dannywu_12-1708430357991.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/102830iCB40C4E78AD5BA0F/image-size/medium?v=v2&px=400 "Dannywu_12-1708430357991.png")

# ✅【技术分享】

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-ying-dui-hui-pu-bi-ji-ben-zai-qi-dong-guo-cheng-zhong-fa-chu-bi-sheng-huo-zhi-shi-deng-shan-shuo/ta-p/1260899](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-ying-dui-hui-pu-bi-ji-ben-zai-qi-dong-guo-cheng-zhong-fa-chu-bi-sheng-huo-zhi-shi-deng-shan-shuo/ta-p/1260899)*

问题

如何应对惠普笔记本在启动过程中发出哔声或指示灯闪烁

答案

在笔记本电脑上执行电源重置（或硬重置）将删除计算机内存中的所有信息，但不会删除任何个人数据。

1. 关闭计算机。
2. 断开交流电源适配器连接。
3. 取出光驱中的所有光盘。
4. 取出内存卡插槽中的内存卡。
5. 断开所有不必要的外围设备，如打印机、扫描仪、外接硬盘以及 USB 闪存驱动器。
6. 拔下交流电源适配器后，按住电源按钮约 15 秒。
7. 重新连接交流电源适配器，然后启动计算机

如果问题仍然存在，请在本社区内提出详细问题，以便进一步解答。

# ✅【常见问题】惠普游戏本添加内存后系统提示

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-you-xi-ben-tian-jia-nei-cun-hou-xi-tong-ti-shi-nei-cun-su-du-di-yu-yu-qi/ta-p/1260910](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-you-xi-ben-tian-jia-nei-cun-hou-xi-tong-ti-shi-nei-cun-su-du-di-yu-yu-qi/ta-p/1260910)*

## **问题**

惠普游戏本加装DDR5 5600MHz 内存模块后，系统提示内存速度低于预期

## **答案**

如果客户配置了第三方供应商生产的 5600 MHz DDR5 内存模块的电脑会出现此问题。

解决方案：建议额外安装的内存模块与电脑已安装的模块相同的品牌和规格。

# ✅【使用指南】

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ruan-jian-hui-xiao-wei-ru-he-xia-zai/ta-p/1260926](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ruan-jian-hui-xiao-wei-ru-he-xia-zai/ta-p/1260926)*

## 问题

惠小微如何下载

## 答案

参考如下两个链接下载：

1、<https://www.microsoft.com/store/apps/9NXGP82LMGJV>  
2、<https://apps.microsoft.com/detail/9NXGP82LMGJV>

2023/11/23更新，新增下载方式，在浏览器地址栏输入以下信息打开：  
ms-windows-store://pdp/?productid=9NXGP82LMGJV

# ✅【技术分享】惠普电脑机开机提示Sure Start Recovery与520

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ji-kai-ji-ti-shiSure-Start-Recovery-yu520/ta-p/1260927](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ji-kai-ji-ti-shiSure-Start-Recovery-yu520/ta-p/1260927)*

## 问题

惠普电脑开机提示Sure Start Recovery与代码520怎么办？

## 答案

如果使用定制带有驱动的镜像安装系统到计算机，且驱动和当前计算机的某些硬件不匹配，就可能触发HP Sure Start报警，需要找到问题驱动卸载，或使用HP或微软镜像全新安装系统即可解决问题。

# ✅【技术分享】IE浏览器自动弹出Edge浏览器

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-IE-liu-lan-qi-zi-dong-dan-chuEdge-liu-lan-qi/ta-p/1260945](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-IE-liu-lan-qi-zi-dong-dan-chuEdge-liu-lan-qi/ta-p/1260945)*

## 问题

打开Internet Explorer 11浏览器自动弹出Edge浏览器

## 答案

对 Internet Explorer 的支持已于 2022 年 6 月 15 日结束

在某些版本的 Windows 10 上通过Microsoft Edge 更新,将永久停用 Internet Explorer 11。 如果访问的任何网站需要 Internet Explorer 11，则可以在 Microsoft Edge 中使用 Internet Explorer 模式重新加载它。 建议使用 Microsoft Edge 实现更快、更安全、更现代的 Web 浏览体验。

[微软官方说明](https://support.microsoft.com/zh-cn/windows/internet-explorer-%E5%B7%B2%E5%81%9C%E6%AD%A2%E5%B7%A5%E4%BD%9C-127e491b-ff1c-1e1a-f2ca-6b86ec4699a2)

# ✅【常见问题】惠普电脑磁盘属性为只读，无法向U盘或硬盘写入数据

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-dian-nao-ci-pan-shu-xing-wei-zhi-du-wu-fa-xiangU-pan-huo-ying-pan-xie-ru-shu-ju/ta-p/1260948](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-dian-nao-ci-pan-shu-xing-wei-zhi-du-wu-fa-xiangU-pan-huo-ying-pan-xie-ru-shu-ju/ta-p/1260948)*

## 问题

惠普电脑磁盘属性为只读，无法向U盘或硬盘写入数据

## 答案

参考下图，在系统下按Win+Q键打开搜索，输入CMD，以管理员身份打开管理员命令提示符。

依次输入，diskpart回车

显示所有磁盘，list disk回车

选中磁盘1，sel disk 1回车

清除磁盘只读属性，att disk clear readonly

此时磁盘1不再是只读属性，可以存入数据，

如需设置只读属性，输入att disk set readonly即可。

![_1-1698731360537.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98544iC40B615D18755353/image-size/medium?v=v2&px=400 "_1-1698731360537.png")

# ✅【使用指南】ZHAN X 7000/战X笔记本键盘背光灯设置

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-ZHAN-X-7000-zhanX-bi-ji-ben-jian-pan-bei-guang-deng-she-zhi/ta-p/1260960](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-ZHAN-X-7000-zhanX-bi-ji-ben-jian-pan-bei-guang-deng-she-zhi/ta-p/1260960)*

## 问题

如何设置ZHAN X 7000笔记本键盘背光一直亮

## 答案

* BIOS中【自动键盘背景光】选中时：  
  如果环境光线较亮，会自动关闭键盘背光。（即使背光键盘超时时间选的从不）
* BIOS中【自动键盘背景光】未选中时：  
  以背光键盘超时时间设置为准，如果设置为从不，系统下只要开启键盘背光，键盘背光会一直亮。

![_0-1698732674999.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98546i83753E959AA1AAFA/image-size/medium?v=v2&px=400 "_0-1698732674999.png")

# ✅【常见问题】惠普EliteBook 835/845/865 G10 CPU满功率设置

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-puEliteBook-835-845-865-G10-CPU-man-gong-lu-she-zhi/ta-p/1260229](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-puEliteBook-835-845-865-G10-CPU-man-gong-lu-she-zhi/ta-p/1260229)*

## 问题

HP EliteBook 835/845/865 G10 CPU最高频率只能到4.5GHz，跑不满怎么办？

## 答案

更新BIOS到01.03.02版本。  
845/865 G10  
<https://h30318.www3.hp.com/pub/softpaq/sp149001-149500/sp149489.exe>  
835 G10  
<https://h30318.www3.hp.com/pub/softpaq/sp149001-149500/sp149490.exe>

# ✅【技术分享】惠普笔记本开启Insert键功能

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-kai-qiInsert-jian-gong-neng/ta-p/1260231](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-kai-qiInsert-jian-gong-neng/ta-p/1260231)*

## 问题

在某些型号的惠普笔记本上没有Insert键，如何能使用该功能？

## 答案

可以在微软应用商店下载Microsoft PowerToys程序，通过此程序设置来设定某个按键输出Insert的功能。  
如下图，在Microsoft PowerToys中将Insert功能映射到Home键，在系统下按Home键就会实现Insert键的功能。

![_0-1698308764381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98317iB408C09D4CB06D48/image-size/medium?v=v2&px=400 "_0-1698308764381.png")

# ✅【技术分享】惠普电脑Windows 11系统下设置刷新率

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-naoWindows-11xi-tong-xia-she-zhi-shua-xin-lu/ta-p/1240712](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-naoWindows-11xi-tong-xia-she-zhi-shua-xin-lu/ta-p/1240712)*

## 问题

**Windows11系统的电脑，屏幕本身支持高刷新率或外接高刷屏，可在此系统界面检查是否保持高刷状态。**

## 答案

**鼠标右键单点桌面，选择【显示设置】，下拉页面找到【高级显示器设置】**

![SongShuo_1-1687944400421.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93394i27A88EE2BAEBC4DD/image-size/large?v=v2&px=999 "SongShuo_1-1687944400421.png")

**选择想要查看的屏幕，即可看到刷新率信息和调节选项**

![SongShuo_0-1687944302965.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93392i3D0B369139846D1B/image-size/large?v=v2&px=999 "SongShuo_0-1687944302965.png")

# ✅【技术分享】HP ZBook/移动工作站 Power G10  AMD CPU最高功率设置

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-HP-ZBook-yi-dong-gong-zuo-zhan-Power-G10-AMD-CPU-zui-gao-gong-lu-she-zhi/ta-p/1260209](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-HP-ZBook-yi-dong-gong-zuo-zhan-Power-G10-AMD-CPU-zui-gao-gong-lu-she-zhi/ta-p/1260209)*

## 问题

HP ZBook Power G10 AMD CPU最高频率只能到4.5GHz，跑不满怎么办？

## 答案

更新BIOS到01.03.00版本。  
<https://h30318.www3.hp.com/pub/softpaq/sp149001-149500/sp149429.exe>

# ✅【使用指南】惠普电脑Windows11系统下更改系统文件夹，微软商店软件路径

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naoWindows11xi-tong-xia-geng-gai-xi-tong-wen-jian-jia-wei-ruan-shang-dian-ruan-jian-lu-jing/ta-p/1246925](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naoWindows11xi-tong-xia-geng-gai-xi-tong-wen-jian-jia-wei-ruan-shang-dian-ruan-jian-lu-jing/ta-p/1246925)*

**C盘是电脑存放操作系统的重要分区，大家使用电脑尽量不要过多占用C盘空间，避免出现容量不足从而导致系统异常，本文教大家如何迁移系统部分文件夹和微软商店软件安装路径。**

**首先我们进入系统设置的【存储】**

![SongShuo_0-1691372481291.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/94906i807BE0696386FB50/image-size/medium?v=v2&px=400 "SongShuo_0-1691372481291.png")

**选择【高级存储设置】**

![SongShuo_1-1691372604780.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/94915i39C0AFD802F8BB38/image-size/medium?v=v2&px=400 "SongShuo_1-1691372604780.png")

**选择【保存新内容的地方】**

![SongShuo_2-1691372658991.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/94916i4DE32519F2CB66DD/image-size/medium?v=v2&px=400 "SongShuo_2-1691372658991.png")

**根据您的需求，修改指定项目到其他分区即可。**

![SongShuo_3-1691372720975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/94917i6531C970C4CE94C9/image-size/medium?v=v2&px=400 "SongShuo_3-1691372720975.png")

# ✅【使用指南】惠普电脑

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-guan-bi-yong-hu-zhang-hu-kong-zhi-dan-chuang/ta-p/1251651](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-guan-bi-yong-hu-zhang-hu-kong-zhi-dan-chuang/ta-p/1251651)*

**当启动电脑软件时，你是否也遇到过这个提示呢？**

![SongShuo_0-1693877519677.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96032i320C69F3CC07215D/image-size/medium?v=v2&px=400 "SongShuo_0-1693877519677.png")

**想要关闭它，非常简单，快来进行以下操作**

**首先我们按win+Q组合键打开搜索框并输入【UAC】打开【用户账户控制】**

![SongShuo_1-1693877615718.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96034iE1E32CB67639A531/image-size/medium?v=v2&px=400 "SongShuo_1-1693877615718.png")

**弹出窗口点击【是】**

![SongShuo_2-1693877699941.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96035iB640747C0DE21A5D/image-size/medium?v=v2&px=400 "SongShuo_2-1693877699941.png")

**将级别降至【最低】，点击【确定】**

![SongShuo_3-1693877851933.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96036iD7DE25E267FEA29C/image-size/medium?v=v2&px=400 "SongShuo_3-1693877851933.png")

弹出的窗口点击【是】

![SongShuo_4-1693877956665.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96037i5DF435A3F44AEC54/image-size/medium?v=v2&px=400 "SongShuo_4-1693877956665.png")

之后再启动软件，就不会出现之前的窗口提示了，快来试试看。

# ✅【使用指南】惠普电脑

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-she-zhi-jin-yongWindows11xi-tong-geng-xin-qu-dong-cheng-xu/ta-p/1252149](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-she-zhi-jin-yongWindows11xi-tong-geng-xin-qu-dong-cheng-xu/ta-p/1252149)*

1. 右击【此电脑】图标--点击【属性】

![Dannywu_5-1694008449580.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96191iF15CABEF0409E5C8/image-size/medium?v=v2&px=400 "Dannywu_5-1694008449580.png")

2. 选择【系统】--点击【高级系统设置】

![Dannywu_6-1694008494370.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96192i07FB714168ED225C/image-size/medium?v=v2&px=400 "Dannywu_6-1694008494370.png")

3. 选择【硬件】--点击【设备安装设置】

![Dannywu_7-1694008517954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96193iCABC57B5B1EF2AE7/image-size/medium?v=v2&px=400 "Dannywu_7-1694008517954.png")

4. 选择【否】--点击【保存更改】即可。

![Dannywu_8-1694008539005.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96194iCE49DD6823DA41D4/image-size/medium?v=v2&px=400 "Dannywu_8-1694008539005.png")

# ✅【技术分享】惠普电脑

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-zi-dai-jian-pan-wuinsert-jian-ru-he-she-zhi/ta-p/1252153](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-zi-dai-jian-pan-wuinsert-jian-ru-he-she-zhi/ta-p/1252153)*

目前惠普有些新出的笔记本没有“insert”按键，当我们需要使用这个按键的时候，可以尝试通过FN+E这个快捷键来实现，但有下面的3项需要注意。

**注意：**

1、由于insert键功能会跟软件本身是否支持有关，所以如果软件本身不支持insert键，那么不管是否有单独的insert键，都是无法实现此功能的。

2、在word里有insert键的选项，如果需要使用此功能需要如下操作：

●在word文档中点击文件-选项

![Dannywu_2-1694008880581.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96195iD8168523A7FCD0DC/image-size/medium?v=v2&px=400 "Dannywu_2-1694008880581.png")

●选择 高级，勾选【用Insert控制改写模式】

![Dannywu_3-1694008898242.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96196i8141C9098B22CB02/image-size/medium?v=v2&px=400 "Dannywu_3-1694008898242.png")

3、其他同样没有insert键的机型，这个快捷键是否有效需要实际测试，以实际测试结果为准。

# ✅【使用指南】惠普电脑在桌面设置微软商店图标

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-zai-zhuo-mian-she-zhi-wei-ruan-shang-dian-tu-biao/ta-p/1254070](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-zai-zhuo-mian-she-zhi-wei-ruan-shang-dian-tu-biao/ta-p/1254070)*

**首先点击【开始键】在开始菜单中选择【所有应用】**

![SongShuo_0-1695003198514.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96713i0580B1C8E6BC975E/image-size/medium?v=v2&px=400 "SongShuo_0-1695003198514.png")

**在【所有应用】中可以通过首字母拼音找到软件，这里举例【惠普管家】**

**（不要搜索软件名称，否则无法拖选）**

![SongShuo_1-1695003236056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96714iAB34333D5C7512CE/image-size/medium?v=v2&px=400 "SongShuo_1-1695003236056.png")

**然后鼠标拖住惠普管家软件到桌面，会出现【链接】字样的提示**

![SongShuo_3-1695003405248.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96716iA2E4FBFAAD2EC662/image-size/medium?v=v2&px=400 "SongShuo_3-1695003405248.png")

**此时松开鼠标左键即可将软件图标放置桌面了**

![SongShuo_4-1695003416204.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/96717i2666363CF087F757/image-size/medium?v=v2&px=400 "SongShuo_4-1695003416204.png")

# ✅【技术分享】惠普电脑

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-she-zhi-guan-biWindows-nei-he-ge-li/ta-p/1239803](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-she-zhi-guan-biWindows-nei-he-ge-li/ta-p/1239803)*

**本文为大家介绍如何关闭【内核隔离】**

**首先我们右键点击【开始】选择【设置】**

![SongShuo_0-1687574174388.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93108i2BF97E9B2FC74DFE/image-size/large?v=v2&px=999 "SongShuo_0-1687574174388.png")

**选择【隐私和安全性】点击【Windows 安全中心】**

![SongShuo_1-1687574298672.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93109iA87029E81EC4DE8F/image-size/large?v=v2&px=999 "SongShuo_1-1687574298672.png")

**点击【设备安全性】**

![SongShuo_2-1687574333472.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93110i183B52220A0DA8A4/image-size/large?v=v2&px=999 "SongShuo_2-1687574333472.png")

**点击【内核隔离详细信息】**

![SongShuo_3-1687574372342.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93111i176485AFF645C41D/image-size/large?v=v2&px=999 "SongShuo_3-1687574372342.png")

**将【内存完整性】处将其设置为【关】**

![SongShuo_4-1687574420573.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93112iD5D9413E5F5C9942/image-size/large?v=v2&px=999 "SongShuo_4-1687574420573.png")

**若弹出【用户账户控制】我们选择【是】**

![SongShuo_5-1687574476498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93113i698339C3957B851D/image-size/medium?v=v2&px=400 "SongShuo_5-1687574476498.png")

**重启电脑即可**

![SongShuo_6-1687574486087.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93114iF36629FAC3E4D9FA/image-size/medium?v=v2&px=400 "SongShuo_6-1687574486087.png")

# ✅【常见问题】惠普电脑桌面图标变白如何解决

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-dian-nao-zhuo-mian-tu-biao-bian-bai-ru-he-jie-jue/ta-p/1227189](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/chang-jian-wen-ti-hui-pu-dian-nao-zhuo-mian-tu-biao-bian-bai-ru-he-jie-jue/ta-p/1227189)*

**电脑桌面图标变白可尝试以下方法解决**

**1：首先我们进入桌面【此电脑】，点击右上角的【...】选择【选项】，点击【查看】将列表中的【隐藏受保护的操作系统文件】取消勾选，勾选【显示隐藏的文件、文件夹和驱动器】**

![SongShuo_0-1681450808755.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89880i59DEB4C1308882B9/image-size/large?v=v2&px=999 "SongShuo_0-1681450808755.png")

**返回桌面后，会多出两个【desktop.ini】文件，选中文件并按【shift+delete】键删除，****再重启电脑。**

**重启后文件会重新创建回来，此时刷新下桌面，看下程序图标是否恢复正常。**

![SongShuo_1-1681451250770.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89881i4F19F749C6FEC705/image-size/medium?v=v2&px=400 "SongShuo_1-1681451250770.png")

**2：依旧是开启【显示隐藏文件】状态，进入C:\Users\个人用户名\AppData\Local文件夹，下拉找到【lconCache】文件，并按shift+delete删除，重启电脑**

![SongShuo_2-1681451523684.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89882iE79DD6B5185B3775/image-size/large?v=v2&px=999 "SongShuo_2-1681451523684.png")

**3：右键白色图标软件，选择【属性】，点击【打开文件所在位置】，将自动选择到的文件右键点击，选择【发送到桌面快捷方式】**

![SongShuo_3-1681451616948.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89883i476D48BC87019180/image-size/large?v=v2&px=999 "SongShuo_3-1681451616948.png")

**4：部分软件的路径中还包含了多个图标文件，可以做替换使用，来刷新下图标。**

![SongShuo_4-1681451696350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89884i68C873694658DF7F/image-size/medium?v=v2&px=400 "SongShuo_4-1681451696350.png")

# ✅【技术分享】惠普电脑

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-she-zhi-kai-ji-zi-dong-kai-qi-xiao-jian-pan-gong-neng/ta-p/1225008](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-she-zhi-kai-ji-zi-dong-kai-qi-xiao-jian-pan-gong-neng/ta-p/1225008)*

## 问题

**开机时小键盘无法自动启用**

## 答案

**可通过修改注册表方式设置（注册表修改带有风险，建议提前备份注册表和个人文件）**

**同时按 Windows + R 组合按键，打开运行窗口，输入“regedit”，点击确定**

![SongShuo_0-1680511864311.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89269i19DF50628B243F07/image-size/medium?v=v2&px=400 "SongShuo_0-1680511864311.png")

依次展开【HKEY\_USERS】→【.DEFAULT】→【Control panel】→【Keyboard】

![SongShuo_2-1680511913531.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89271iF475F01A15138E01/image-size/medium?v=v2&px=400 "SongShuo_2-1680511913531.png")

**双击右侧的【InitialKeyboardIndicators】，把数值数据改为 2，点确定，关闭注册表编辑器，重启电脑即可。**

![SongShuo_3-1680511934227.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89272iD69BC346411B54E7/image-size/medium?v=v2&px=400 "SongShuo_3-1680511934227.png")

**备注：0 为小键盘数字默认关， 2为小键盘数字默认开**

# ✅【使用指南】惠普笔记本触摸板使用技巧

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-chu-mo-ban-shi-yong-ji-qiao/ta-p/1226293](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-chu-mo-ban-shi-yong-ji-qiao/ta-p/1226293)*

**本文主要向大家介绍笔记本触摸板的设置和功能**

**1：连接鼠标自动开启或关闭触摸板**

**在【触摸板】界面中展开选项，勾选【连接鼠标时让触摸板保持打开状态】可实现插入鼠标后触摸板保持可用状态，需要插入鼠标后禁用触摸板的话，取消选项的勾选即可。**

![SongShuo_0-1681102791445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89641iEA378771CD6AE95E/image-size/large?v=v2&px=999 "SongShuo_0-1681102791445.png")

**2：触摸板速度**

**用于调节触摸板在屏幕的鼠标指针移动速度，不影响外接鼠标速度，笔记本屏幕较大，可适当调高提高使用体验。**

![SongShuo_1-1681102981624.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89642i08CB26CB45A71C4C/image-size/large?v=v2&px=999 "SongShuo_1-1681102981624.png")

**3：手势操作，****可以说是触摸板的灵魂，运用好，办公娱乐的灵活性不输鼠标**

**（1）：触摸板双指单点实现双击操作**

**学会这个操作，再也不用单点文件后，再去触摸板右下角单点来触发双击了，效率直接提升**

![SongShuo_2-1681103648791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89646i8C55FA9549AB35FB/image-size/large?v=v2&px=999 "SongShuo_2-1681103648791.png")

**（2）：滚动和缩放**

**双指放在触摸板上同时向上或向下滑动，可实现页面滚动，轻松在网页或word文档翻阅，再也不用单点滚动条滑动了**

**双指捏合向内和外滑动，即可实现页面的缩放，放大功能**

![SongShuo_3-1681104269744.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89648iC307E646719E2719/image-size/large?v=v2&px=999 "SongShuo_3-1681104269744.png")

**（3）三指滑动**

**设置为【切换应用并显示桌面】，三指左右移动即可达成软件界面快捷切换**

![SongShuo_4-1681104786276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89649iC2BCE38FBF497F6C/image-size/large?v=v2&px=999 "SongShuo_4-1681104786276.png")

**设置为【更改音频和音量】，可以通过三指上下滑动调节【系统音量】，左右移动切换【曲目】**

![SongShuo_5-1681104807964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89650i8EB96966AA1571CF/image-size/large?v=v2&px=999 "SongShuo_5-1681104807964.png")

**三指单点可以实现打开【打开搜索】也可以自定义为其他选项**

![SongShuo_7-1681104971057.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89652i7CD999FF70F2CD68/image-size/large?v=v2&px=999 "SongShuo_7-1681104971057.png")

**（4）**

**四指滑动，设置为【切换桌面并显示桌面】**

**四指【向上滑动】可以打开【多任务视窗】，四指向下滑动可隐藏所有程序界面， 并【显示桌面】，堪称摸鱼必备手势**

**四指【左右移动】可以向前或向后切换桌面，轻松多桌面切换**

**四指【单点】可以打开【通知中心】，或者设置为其他选项**

![SongShuo_8-1681105393661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89654iF85B3BC1D1876F76/image-size/large?v=v2&px=999 "SongShuo_8-1681105393661.png")

**4：更多高级手势**

**系统预设无法满足需求？进入【高级手势】界面，就会发现新世界的大门，轻松实现自定义手势操作**

![SongShuo_9-1681105523075.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89655i9EA3C52083CF9348/image-size/large?v=v2&px=999 "SongShuo_9-1681105523075.png")

# ✅【解决方案】惠普电脑任务栏卡顿如何处理

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ren-wu-lan-ka-dun-ru-he-chu-li/ta-p/1226429](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ren-wu-lan-ka-dun-ru-he-chu-li/ta-p/1226429)*

最近再次遇到了“任务栏卡顿”的问题

可以尝试如下方法：

请先断开网络，然后在任务栏上，单击鼠标右键，选择【资讯和兴趣】将其改为【关闭】

![Dannywu_0-1681141125191.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89691i46CBFDB673BEDB03/image-size/medium?v=v2&px=400 "Dannywu_0-1681141125191.png")

# ✅【解决方案】惠普电脑如何使用HP recovery软件制作系统恢复U盘

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-shi-yongHP-recovery-ruan-jian-zhi-zuo-xi-tong-hui-fuU-pan/ta-p/1225599](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-shi-yongHP-recovery-ruan-jian-zhi-zuo-xi-tong-hui-fuU-pan/ta-p/1225599)*

**本文介绍商用PC如何使用HP recovery工具制作系统U盘**

**1：首先打开链接<https://ftp.ext.hp.com/pub/caps-softpaq/CloudRecovery/crsupportedplatform.html>**

**选择【Download Cloud Recovery Client】下载**

![SongShuo_0-1680832581223.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89473i4EC1AF7FE0D912F9/image-size/large?v=v2&px=999 "SongShuo_0-1680832581223.png")

**2：按照以下步骤进行安装**

![SongShuo_1-1680832643906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89474i9CC0AC7100D8B2B9/image-size/large?v=v2&px=999 "SongShuo_1-1680832643906.png")![SongShuo_2-1680832654368.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89475iEFBBC514067244EE/image-size/large?v=v2&px=999 "SongShuo_2-1680832654368.png")![SongShuo_3-1680832661496.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89476i4C924A6DA599BADB/image-size/large?v=v2&px=999 "SongShuo_3-1680832661496.png")![SongShuo_4-1680832669000.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89477i24CBCE42B64A371C/image-size/large?v=v2&px=999 "SongShuo_4-1680832669000.png")

**3：等待命令提示符窗口消失，按win+q组合键搜索recovery ，并以管理员身份打开【HP Cloud recovery】**

![SongShuo_5-1680832785989.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89478i51652DF6FB7C92BC/image-size/large?v=v2&px=999 "SongShuo_5-1680832785989.png")![SongShuo_6-1680832834922.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89479i001C6D771A51651A/image-size/large?v=v2&px=999 "SongShuo_6-1680832834922.png")![SongShuo_7-1680832845193.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89480i829767A0A1F882D3/image-size/large?v=v2&px=999 "SongShuo_7-1680832845193.png")

**工具会自动识别电脑序列号信息，并提供系统版本的选择，请选择出厂预装系统版本，系统安装后会联网自动激活。**

**（若需要恢复的PC已经无法正常运行系统，可以手动输入产品序列号为故障HP电脑下载镜像）**

![SongShuo_13-1680833504235.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89487i77C4462F50FE349A/image-size/large?v=v2&px=999 "SongShuo_13-1680833504235.png")  

**恢复选项 ：操作系统和驱动器**

**地区：Amencas and APJ**

**下载服务器：ASia**

![SongShuo_9-1680833191547.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89483iC97E1D64DF520860/image-size/large?v=v2&px=999 "SongShuo_9-1680833191547.png")

**选择需要制作的U盘，最低容量要求32G，软件制作会擦除U盘数据，数据请提前备份。**

![SongShuo_10-1680833217704.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89484i63F985424A4F4B15/image-size/large?v=v2&px=999 "SongShuo_10-1680833217704.png")![SongShuo_11-1680833272897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89485iEACDA4736194DA94/image-size/large?v=v2&px=999 "SongShuo_11-1680833272897.png")

**制作完毕退出软件，弹出U盘，之后就可以用来为电脑恢复系统了。**

![SongShuo_12-1680833337685.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89486i6070BB4CCA170135/image-size/large?v=v2&px=999 "SongShuo_12-1680833337685.png")

# ✅【使用指南】惠普电脑windows11调整任务栏对齐方式

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naowindows11diao-zheng-ren-wu-lan-dui-qi-fang-shi/ta-p/1225542](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naowindows11diao-zheng-ren-wu-lan-dui-qi-fang-shi/ta-p/1225542)*

很多小伙伴儿 都会遇到新机解包win11系统的时候发现任务栏与win10会有些不同，任务栏图标居中设计，难免会有些不习惯，那么怎么调整呢？如下方法可以参考：

1. 点击【开始】--【设置】

![Dannywu_4-1680790602807.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89459i4D686C8D35AED57C/image-size/medium?v=v2&px=400 "Dannywu_4-1680790602807.png")

2. 选择【个性化】--【任务栏】

![Dannywu_5-1680790612138.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89460iFFEFC560659AA7BA/image-size/medium?v=v2&px=400 "Dannywu_5-1680790612138.png")

3. 选择【任务栏行为】--【任务栏对齐方式】，默认是【居中 】

![Dannywu_6-1680790621656.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89461iB620486B98AC108C/image-size/medium?v=v2&px=400 "Dannywu_6-1680790621656.png")

4. 如果将【任务栏对齐方式】改为【左】

![Dannywu_7-1680790633050.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89462iAC1BA9044B0BCD02/image-size/medium?v=v2&px=400 "Dannywu_7-1680790633050.png")

# ✅【解决方案】惠普笔记本电脑相机报错0XA00F424F，照片无法保存

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-xiang-ji-bao-cuo0XA00F424F-zhao-pian-wu-fa-bao-cun/ta-p/1223686](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-xiang-ji-bao-cuo0XA00F424F-zhao-pian-wu-fa-bao-cun/ta-p/1223686)*

## 问题

**相机软件可以正常使用，但是无法保存图片**

![SongShuo_0-1679896245626.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88904iBFDCCB78323A88D4/image-size/large?v=v2&px=999 "SongShuo_0-1679896245626.png")

## 答案

**找到系统下的OneDrive程序，右键选择设置---点击备份---之后将页面的保存选项都取消勾选，然后点击确定。**

![SongShuo_1-1679896308242.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88905i73D91346861C3C15/image-size/large?v=v2&px=999 "SongShuo_1-1679896308242.png")

# ✅【解决方案】惠普电脑按下截图键后不出现“屏幕快照”提示，无法保存图片

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-an-xia-jie-tu-jian-hou-bu-chu-xian-ping-mu-kuai-zhao-ti-shi-wu-fa-bao-cun-tu-pian/ta-p/1224188](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-an-xia-jie-tu-jian-hou-bu-chu-xian-ping-mu-kuai-zhao-ti-shi-wu-fa-bao-cun-tu-pian/ta-p/1224188)*

## 问题

**屏幕快照功能由onedrive提供，可以在按下截图键后自动保存图片到文件夹中**

![SongShuo_0-1680141597321.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89050i5407D1C89BF01EAB/image-size/large?v=v2&px=999 "SongShuo_0-1680141597321.png")

## 答案

**按下截图键后无效，可优先查看onedrive软件是否开启，账户是否处于正常登录状态，检查屏幕快照选项是否开启。**

![SongShuo_1-1680141618448.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89051i6AE57EABBDDDDDB1/image-size/large?v=v2&px=999 "SongShuo_1-1680141618448.png")

# ✅【解决方案】惠普电脑提示《本地安全机构保护》需要重启

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ti-shi-ben-de-an-quan-ji-gou-bao-hu-xu-yao-zhong-qi/ta-p/1222750](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ti-shi-ben-de-an-quan-ji-gou-bao-hu-xu-yao-zhong-qi/ta-p/1222750)*

## 问题

**Windows安全中心-【本地安全机构保护】提示需要重启，多次重启后依旧会提示**

![_0-1679452328860.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88570i93393E8F3804E2C3/image-size/medium?v=v2&px=400 "_0-1679452328860.png")

## 答案

**第一步：win+R打开运行，输入regedit进入注册表**

**第二步：在注册表中找到路径计算机\HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa**

**第三步：把Lsa中RunAsPPL和RunAsPPLBoot两项数值改成2，重启电脑即可生效。**

**【注意：RunAsPPLBoot项可能没有，可以手动创建：右键新建-->DWORD(32位)值：命名为：RunAsPPLBoot 数值改成2】**

**注意：操作涉及到注册表修改，有理论上的系统风险，电脑有重要数据请提前备份**

# ✅【解决方案】惠普电脑设置关闭开机自动弹出的屏幕键盘

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-she-zhi-guan-bi-kai-ji-zi-dong-dan-chu-de-ping-mu-jian-pan/ta-p/1223100](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-she-zhi-guan-bi-kai-ji-zi-dong-dan-chu-de-ping-mu-jian-pan/ta-p/1223100)*

## 问题

**电脑每次开机，锁屏界面会自动弹出屏幕键盘**

![SongShuo_0-1679538843751.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88772iAE2E292D4CD4B7E3/image-size/medium?v=v2&px=400 "SongShuo_0-1679538843751.png")

## 答案

**打开【控制面板】-【轻松使用设置中心】-【更改登录设置】-取消勾选【不使用键盘输入（屏幕键盘）】选项，点击确定**

![SongShuo_1-1679538898536.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88773iFE491F8EE76F9BEB/image-size/medium?v=v2&px=400 "SongShuo_1-1679538898536.png")

# ✅【解决方案】惠普笔记本战X/ZHAN X如何升级内存及硬盘

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-zhanX-ZHAN-X-ru-he-sheng-ji-nei-cun-ji-ying-pan/ta-p/1220966](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-zhanX-ZHAN-X-ru-he-sheng-ji-nei-cun-ji-ying-pan/ta-p/1220966)*

**战X锐龙版（6000系列处理器）16及14英寸机型如何升级内存，硬盘**

**规格：**

**内存插槽数量：**

**2****个，可供升级替换（机器出厂是两根内存，插槽都会被占用，如果要升级，需要至少替换其中一根，13英寸为板载内存 无法更换）**

**硬盘接口配置：**

**1个M.2接口，支持2280尺寸的固态硬盘（13英寸也可更换）**

**M.2接口：**

**支持PCIe 4x4 NVMe协议固态硬盘,可选512GB/1TB/2TB容量**

**首先我们拆机前 一定要做好静电防护，可以佩戴静电防护手套，静电环，或拆机前触摸其他金属物品。**

**拧松机器上的五颗螺丝**

![SongShuo_0-1678872686470.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87730iF6E2D5CC8DCAAFE3/image-size/large?v=v2&px=999 "SongShuo_0-1678872686470.png")

**使用翘片，撬棒等专业工具，将机器后盖打开**

![SongShuo_1-1678872702673.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87731i1F6ADE86513C528D/image-size/large?v=v2&px=999 "SongShuo_1-1678872702673.png")

**打开后盖后，一定要注意做拆装硬件操作前 要断开（1）处的电池排线。**

![SongShuo_2-1678872719044.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87732i1EA4C43C5266FBFA/image-size/large?v=v2&px=999 "SongShuo_2-1678872719044.png")

**找到电脑的硬盘位**

![SongShuo_3-1678872735904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87733i4D473B08D68A54DA/image-size/large?v=v2&px=999 "SongShuo_3-1678872735904.png")

**拆开机器散热片**

![SongShuo_4-1678872756460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87734iB4637BA91FC165DA/image-size/large?v=v2&px=999 "SongShuo_4-1678872756460.png")![SongShuo_5-1678872766355.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87735iCC436523E7D9AC8C/image-size/large?v=v2&px=999 "SongShuo_5-1678872766355.png")

**内存：**

**内存插槽数量：2个，可供升级替换（机器出厂是两根内存，插槽都会被占用，如果要升级，需要至少替换其中一根）**

**支持的内存类型：DDR5-4800 SODIMM内存**

**支持的容量搭配：**

**16GB (8GB x 2或16GB x 1)**

**32GB (16GB x 2或32GB x 1)**

**64GB（32GB x 2）**

**找到图中内存位**

![SongShuo_6-1678872792829.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87736i116840130FDFBE8D/image-size/large?v=v2&px=999 "SongShuo_6-1678872792829.png")

**打开散热片**

![SongShuo_7-1678872811881.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87737i48210B1781FB1C73/image-size/large?v=v2&px=999 "SongShuo_7-1678872811881.png")

**即可看到盖板下的内存**

**两侧卡扣轻掰，就可以将内存取出**

**加装升级内存 将内存金手指位插入插槽，轻轻下压 两侧卡扣就会固定住内存**

![SongShuo_8-1678872834114.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87738iB81369988EC96DCF/image-size/large?v=v2&px=999 "SongShuo_8-1678872834114.png")

**最后大家记得将电源排线恢复连接，安装后盖，插电后开机耐心等待直到屏幕出现CMOS 502提示回车进入系统。进入系统后可以查看是否识别到新加设备，确定无误后关机，将螺丝拧上即可。**

# ✅【使用指南】惠普商用笔记本如何确认是否支持type

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-shang-yong-bi-ji-ben-ru-he-que-ren-shi-fou-zhi-chitype-c-jie-kou-chong-dian/ta-p/1220955](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-shang-yong-bi-ji-ben-ru-he-que-ren-shi-fou-zhi-chitype-c-jie-kou-chong-dian/ta-p/1220955)*

**1：系统下按fn+esc按键，弹出的HP System Information界面点击USB Type-C端口**

![SongShuo_0-1678872389493.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87727i89F8661E837C1D22/image-size/large?v=v2&px=999 "SongShuo_0-1678872389493.png")

**查看电力消耗者一项是否为【支持】，如显示支持则代表机器可以通过TYPE-C接口给电脑供电**

![SongShuo_1-1678872406018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87728i0EF75CBA3051F172/image-size/large?v=v2&px=999 "SongShuo_1-1678872406018.png")

**若按FN+ESC按键无反应，首先我们需要确认机器是否有用第三方防护软件优化过系统，例如电脑管家，安全卫士，我们需要进入软件的优化系统选项，在优化的服务项内将HP热键服务恢复启动。**

**若机器本身的HP服务型均为正常启动状态，可以再尝试更新官网上的热键驱动**

**[如何下载驱动](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-xia-zai-guan-fang-dian-nao-qu-dong/ta-p/1220887)**

![SongShuo_2-1678872454161.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87729i54AA777BDDC6F84D/image-size/large?v=v2&px=999 "SongShuo_2-1678872454161.png")

# ✅【解决方案】惠普笔记本设置不插电源屏幕亮度不变

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-she-zhi-bu-cha-dian-yuan-ping-mu-liang-du-bu-bian/ta-p/1220937](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-she-zhi-bu-cha-dian-yuan-ping-mu-liang-du-bu-bian/ta-p/1220937)*

**笔记本电脑不插电的情况下出现亮度下降，一般为电源计划节能设置，显卡节能设置有关。**

**1：设置电脑电源计划高性能**

**首先我们按win+Q键，输入【控制面板】，点击打开。**

![SongShuo_0-1678871071585.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87706i7B87522AA6E14A95/image-size/large?v=v2&px=999 "SongShuo_0-1678871071585.png")

**进入控制面板后右上角【查看方式】改为大图标，选择【电源选项】**

![SongShuo_1-1678871089266.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87707iB8CBFB4A144E1AD6/image-size/large?v=v2&px=999 "SongShuo_1-1678871089266.png")

**进入后选择左侧的【创建电源计划】，选择【高性能】**

![SongShuo_2-1678871109961.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87708iCA652F7F7D7499AA/image-size/large?v=v2&px=999 "SongShuo_2-1678871109961.png")![SongShuo_3-1678871130445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87709i0DF9184FF0959275/image-size/large?v=v2&px=999 "SongShuo_3-1678871130445.png")

**一直点击下一步，最后点击创建即可。**

**2：设置系统下节能状态不降低亮度**

**在win10以及win11的【电池】设置，将【节电状态下降低亮度】关闭**

![SongShuo_4-1678871164572.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87710i15216E1F87E20D56/image-size/large?v=v2&px=999 "SongShuo_4-1678871164572.png")

**3：设置显卡高性能-英特尔集显**

**系统下按****win+q组合键****输入英特尔，打开搜索到的英特尔显卡控制中心**

**（如无该款软件，可到****microsoft store****下载）**

![SongShuo_5-1678871201671.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87711i76CCBF6E89926E0E/image-size/large?v=v2&px=999 "SongShuo_5-1678871201671.png")

**我们找到【系统】****--****【功率】****-****将【使用电池】和【使用外接电源】下的选项都改为最高性能**

![SongShuo_6-1678871224144.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87712iCE8A93699B5EE629/image-size/large?v=v2&px=999 "SongShuo_6-1678871224144.png")

**AMD显卡**

**按win+q输入Redeon，进入AMD显卡控制台，选择设置全局图形 选择【显示器】GPU缩放开启，【Vari-Bright】选择禁用**

![SongShuo_7-1678871243934.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87713iD57639E2AC801F83/image-size/large?v=v2&px=999 "SongShuo_7-1678871243934.png")![SongShuo_8-1678871257094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87714i3467227079FDF516/image-size/large?v=v2&px=999 "SongShuo_8-1678871257094.png")

**4：若以上设置无效，可以考虑先将系统和BIOS更新至最新状态，替换下不同版本的显卡驱动测试下。**

[**如何更新BIOS**](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ru-he-geng-xin-ji-qi-deBIOS-xi-tong/ta-p/1220795)

[**如何下载驱动**](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-xia-zai-guan-fang-dian-nao-qu-dong/ta-p/1220887)

# ✅【使用指南】惠普电脑如何下载官方电脑驱动

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-xia-zai-guan-fang-dian-nao-qu-dong/ta-p/1220887](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-xia-zai-guan-fang-dian-nao-qu-dong/ta-p/1220887)*

**本文介绍如何查询及安装HP官网驱动**

**1：查询机器序列号信息**

**笔记本，台式机，显示器等产品在机身都会印有机器的序列号信息，笔记本在底部D壳，台式机一般在机箱侧面会有产品信息。**

**S/N#****Serial NO.**![SongShuo_0-1678867930293.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87658i4ED0B3829EA9171A/image-size/large?v=v2&px=999 "SongShuo_0-1678867930293.png")

![SongShuo_1-1678867941974.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87659iAD714C331B20B9A3/image-size/large?v=v2&px=999 "SongShuo_1-1678867941974.png")

**或按win+q键输入CMD，出现命令提示符应用后鼠标右键点击，选择以管理员身份运行，****输入wmic bios get serialnumber 回车就可以看到序列号信息。**

![SongShuo_2-1678867986185.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87660i4E4665C3FB152387/image-size/large?v=v2&px=999 "SongShuo_2-1678867986185.png")

**2：下载驱动**

**社区页面顶部选择【支持】，选择【软件与驱动程序】**

![SongShuo_3-1678868029568.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87661i12AD37076AE63B70/image-size/large?v=v2&px=999 "SongShuo_3-1678868029568.png")

**进入页面后，选择查询的产品类型**

![SongShuo_4-1678868052012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87662i96568C02697D8FE4/image-size/large?v=v2&px=999 "SongShuo_4-1678868052012.png")

**输入查询到的序列号，点击提交。**

![SongShuo_5-1678868070325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87663iBDADD4F1D3F5BAF6/image-size/large?v=v2&px=999 "SongShuo_5-1678868070325.png")

**选择所使用的操作系统及版本，点击送出**

![SongShuo_6-1678868092455.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87664iF359364B2237DC1D/image-size/large?v=v2&px=999 "SongShuo_6-1678868092455.png")

**然后机器所有驱动就会呈现在列表中，根据自己所需要的驱动展开类别，点击蓝色SP开头的链接即可开始下载****。**

![SongShuo_7-1678868112266.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87665iC6BB3CE528BA96B7/image-size/large?v=v2&px=999 "SongShuo_7-1678868112266.png")

**3：下载后点击打开文件**

![SongShuo_8-1678868134580.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87666iB67DEA30338A5D9A/image-size/large?v=v2&px=999 "SongShuo_8-1678868134580.png")

**点击下一页**

![SongShuo_9-1678868166936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87667i26FC827F6B2277EB/image-size/large?v=v2&px=999 "SongShuo_9-1678868166936.png")

**选择第一项，点击下一页**

![SongShuo_10-1678868188652.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87668i5A020A69929A9CB9/image-size/large?v=v2&px=999 "SongShuo_10-1678868188652.png")

**路径默认不动，点击下一页**

![SongShuo_11-1678868218735.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87669iB54FAE371CAC5EEE/image-size/large?v=v2&px=999 "SongShuo_11-1678868218735.png")

**耐心等待进度完成，会出现黑色命令窗口，窗口消失后 电脑重启即可。**

![SongShuo_12-1678868271967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87670i553085C73384EBD7/image-size/large?v=v2&px=999 "SongShuo_12-1678868271967.png")

# ✅【解决方案】惠普笔记本电脑电池常见问题及解决方法

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-dian-chi-chang-jian-wen-ti-ji-jie-jue-fang-fa/ta-p/1220811](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-dian-chi-chang-jian-wen-ti-ji-jie-jue-fang-fa/ta-p/1220811)*

**本文讲解下电池的几种常见问题，帮助大家解决使用上的疑惑**

**1****：电池提示校准**

**遇到电池容量显示异常，充电无法充到设定的电池保护数值范围，电池显示可用容量还有很多，但直接关机黑屏等情况，就需要考虑下是否是电池需要校准了。**

**我们可以使用机器的惠普管家软件对电池进行检测-进入软件主界面后选择电池- 【运行电池检查】就可以检测到电池是否需要校准了**

![SongShuo_0-1678862171464.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87603iD3AA0E56977FB537/image-size/large?v=v2&px=999 "SongShuo_0-1678862171464.png")![SongShuo_1-1678862189141.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87604i2E42C740FDC8E0BF/image-size/large?v=v2&px=999 "SongShuo_1-1678862189141.png")

**例如图上的显示就代表电池需要做校准。**

**如果没有安装惠普管家，也可以用自带的HP PC Hardware UEFI Diagnostics检测。电脑按下开机键的瞬间多次点击F2即可进入-选择中文-组件测试-电源测试-电池-运行一次  
（测试前将电源线拔掉，电量保持在90％左右，避免电池可用容量过多无法检测）**

**检测电池步骤：**

**1：首先把电脑的电量充满或者充到目前能达到的最大数值，然后关机电脑  
2​：将机器放置到20℃以上的环境  
3：连续按f2键并开机进入诊断工具界面，不需要进入系统,  
4：拔下电源适配器，在F2 UEFI检测中选择“组件测试”-“视频”-“显存检查”-“循环运行”来快速消耗电池电量，直到机器的电量消耗殆尽机器会自动关机  
5：重复以上操作2次就可以了**

**（UEFI检测工具界面为白色，鼠标可操控界面，如果进入F2界面后是黑色键盘操控的界面 则需要升级下版本）**

![SongShuo_2-1678862410716.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87605iD5476166B87A9975/image-size/large?v=v2&px=999 "SongShuo_2-1678862410716.png")

**2****：电脑无法充电**

**电脑出现间歇性无法充电，或者将电源线插入后指示灯闪烁电量无变化等，可以先尝试将机器的BIOS更新至官网最新版本，操作下静电释放。**

**（1）BIOS更新方法：[https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ru-he-geng-xin-ji-qi-deBIOS-xi-tong/ta-p/12...](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ru-he-geng-xin-ji-qi-deBIOS-xi-tong/ta-p/1220795)**

**（2）静电释放步骤：将电脑关机后，拔掉所有的外接设备包括电源线，然后长按开机键30秒，按够时间后插电开机试试。**

**（3）****排除静电影响后如果电池仍旧没有恢复正常使用的话，可以再用我们刚才的惠普管家和HP PC Hardware UEFI Diagnostics检测下电池**

**如果电池检测出现红色报错代码提示更换的话，就需要联系当地的维修站进一步处理了。**

![SongShuo_3-1678862524312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87606i04AF0F1D231A4812/image-size/medium?v=v2&px=400 "SongShuo_3-1678862524312.png")

**（4）电池检测正常，可以再对充电适配器做检测**

**3：电池弱**

**电脑开机报错提示电池可用容量低，并且实际续航时间也相比之前大大减少的话 一般是电池可用容量状态较低，电池是消耗品，随着使用时间的增加，电池会逐步老化出现此类提示**

![SongShuo_4-1678862657617.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87607i3B32CB4A7427FE05/image-size/large?v=v2&px=999 "SongShuo_4-1678862657617.png")

**建议如果机器有外带需求 可以尽快联系当地的维修站更换电池。**

# ✅【解决方案】惠普战66五代笔记本如何拆机以及加装硬盘和内存

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-zhan66wu-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1220767](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-zhan66wu-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1220767)*

**该电脑型号为双硬盘，双内存插槽配置**  
**出厂搭载单根内存或单块硬盘配置的电脑，可根据需求升级加装**

**硬盘规格：支持PCIE NVMe协议固态硬盘,可选256GB/512GB/1TB容量**

**内存规格：DDR4 3200 SODIMM内存****支持的容量搭配：  
4GB (4GB x 1)  
8GB (8GB x 1或4GB x 2)  
12GB (8GB x 1 + 4GB x 1)  
16GB (8GB x 2或16GB x 1)  
32GB (16GB x 2)**

**拆机注意事项：**

**拆机前一定做好静电防护，可穿戴静电防护手套，静电环，或触摸其他金属物品释放身体静电。**

**我们将电脑倒置于平整的桌面上，D壳出风口处为顶部。**

**电脑总共有五颗螺丝，需注意顶部的三颗螺丝是不脱落螺丝，只需拧松即可**  
**底部的两颗螺丝需要拧掉。**

![SongShuo_0-1678857250106.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87569i69951EDB4256296C/image-size/large?v=v2&px=999 "SongShuo_0-1678857250106.png")![SongShuo_2-1678857308715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87571i7600E4E79B34A44B/image-size/large?v=v2&px=999 "SongShuo_2-1678857308715.png")

**将螺丝松动后，从顶部缝隙较大的边框将翘片或者撬棒插入，沿着机身底壳四周将缝隙将缝隙扩大，机器底部的卡扣会随着缝隙扩大而松开。**

![SongShuo_3-1678857428139.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87572i51BF4B9E7B67C7F8/image-size/large?v=v2&px=999 "SongShuo_3-1678857428139.png")

**拿开底壳后可以看到电脑内部主板，做任何硬件替换前，一定要将电池的排线拔掉**

![SongShuo_4-1678857512122.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87573i1ABDBDC66B65429C/image-size/large?v=v2&px=999 "SongShuo_4-1678857512122.png")

**硬盘拆装：**

![SongShuo_6-1678857623378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87575iACDD14AAF7024EB0/image-size/medium?v=v2&px=400 "SongShuo_6-1678857623378.png")![SongShuo_7-1678857638715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87576i7C208D785C7D9EC0/image-size/medium?v=v2&px=400 "SongShuo_7-1678857638715.png")![SongShuo_8-1678857656076.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87577i322632771027C338/image-size/medium?v=v2&px=400 "SongShuo_8-1678857656076.png")

**将固定螺丝拆掉后，拔出硬盘即可。加装硬盘同理，将金手指（黄色金属部位）插入硬盘插槽后 固定螺丝。**

**注：若机器出厂是双硬盘，文章图片左下角标记【2242尺寸】的硬盘位，有可能会自带2230尺寸的硬盘+托架，此托架也可以添加2242尺寸的硬盘。  
反之，若机器出厂是单硬盘，文章图片左下角标记【2242尺寸】的硬盘位，不会自带硬盘托架，只能添加2242尺寸的硬盘**

**内存拆装：**

**掀起内存上的黑色防尘片，可以看到内存的插槽**

![SongShuo_9-1678858484771.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87581iDD369E955D44FC0A/image-size/medium?v=v2&px=400 "SongShuo_9-1678858484771.png")

**将购买的内存金手指部分斜插进入内存卡槽，内存插槽有防呆设计，如果内存正反错误是无法插入的。**

![SongShuo_10-1678858737366.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87582iB2C48E8BAABCF3FC/image-size/medium?v=v2&px=400 "SongShuo_10-1678858737366.png")![SongShuo_11-1678858819643.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87583iB0E40C201B49D2AD/image-size/medium?v=v2&px=400 "SongShuo_11-1678858819643.png")![SongShuo_12-1678858831701.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87584i10852E074217932D/image-size/medium?v=v2&px=400 "SongShuo_12-1678858831701.png")

**内存插好后 轻往下压，两侧卡扣会自动固定内存。**

![SongShuo_13-1678858841226.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87585i34DAFC94ADE9CB24/image-size/medium?v=v2&px=400 "SongShuo_13-1678858841226.png")

# ✅【技术分享】惠普电脑C盘容量空间不足，如何清理C盘空间

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-naoC-pan-rong-liang-kong-jian-bu-zu-ru-he-qing-liC-pan-kong-jian/ta-p/1220701](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-naoC-pan-rong-liang-kong-jian-bu-zu-ru-he-qing-liC-pan-kong-jian/ta-p/1220701)*

**C盘作为系统存放的分区，在磁盘中是最为重要的分区,随着系统长时间的使用，安装软件越来越多，会发现容量越来越少，甚至已经标红显示。别担心，试试下面的几个方法来清理下C盘。**

**（本文以Windows 11系统界面为例）**

**1：清理临时文件和开启存储感知**

**首先键盘按win+i组合键进入【系统设置】-找到【系统】-【存储】-点击【临时文件】**

![SongShuo_0-1678847172833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87539iF5A044A171CA7C52/image-size/large?v=v2&px=999 "SongShuo_0-1678847172833.png")

**【windows更新清理】项是电脑系统更新后，仍会保留之前的文件来用于方便回退系统更新的**  
**我们在做过系统更新后，测试系统稳定并没有出现什么异常的时候，那么这一项就可以清理掉。**

**【下载】项是很多人会忽略的地方，其实对应的就是C盘的【下载】文件夹，很多软件默认下载路径就是【下载】文件夹。软件安装后，忘记删除软件的安装包，会越攒越多，占用不小的C盘容量。**

![SongShuo_2-1678847667423.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87544iD63F11A71CC8ED66/image-size/large?v=v2&px=999 "SongShuo_2-1678847667423.png")

**经常手动来清理文件感觉很麻烦？其实这点系统也替我们想到了，【存储感知】功能就可以帮我们自动清理这些文件。**

**将存储感知选项开启，点击右侧小箭头进入详细设置界面**

![SongShuo_3-1678847881213.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87546iE516B050ACFBC749/image-size/medium?v=v2&px=400 "SongShuo_3-1678847881213.png")

**可以自定义运行频率，以及是否清理回收站及下载文件夹，非常方便。**

![SongShuo_4-1678848038632.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87547iF3B338BEAC8A79FF/image-size/large?v=v2&px=999 "SongShuo_4-1678848038632.png")

**2：管理休眠文件**

**系统中默认开启的【快速启动】功能，需要休眠状态支持，C盘根目录会生成一个休眠文件，占用容量还是比较大，可以手动来限制文件大小**

**首先打开【此电脑】找到【文件夹选项】取消勾选隐藏受保护的的操作系统文件，和勾选显示隐藏的文件，文件夹和驱动器**

![SongShuo_5-1678848400099.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87548iEAB7EEF696A8B93A/image-size/large?v=v2&px=999 "SongShuo_5-1678848400099.png")

**设置后就可以在C盘根目录下看到名字为hiberfil.sys的休眠文件**

![SongShuo_6-1678848502880.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87549i71342A7ECC488A56/image-size/large?v=v2&px=999 "SongShuo_6-1678848502880.png")

**我们可以手动限制下文件容量，按键盘win+Q组合键，搜索框输入CMD，【命令提示符】选择【以管理员身份运行】，输入Powercfg hibernate size 40 回车。**

![SongShuo_7-1678848604574.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87550i7AAE86A7E38B20B2/image-size/large?v=v2&px=999 "SongShuo_7-1678848604574.png")

**此命令可将休眠文件体积设置为运行内存的 40%(由于系统限制，40% 为最小值)，这样休眠文件就可以占用更少的空间。**

**如果不需要休眠功能，可以禁用它，命令提示符窗口输入powercfg -h off 回车，重启下电脑，根目录的文件会自动删除。**

**3：系统还原文件  
按win+i键，选择【系统】—【关于】-【系统保护】进入还原界面，这个功能是用于当电脑出现问题无法正常使用时，通过保存的还原点来恢复系统到出现问题前的系统状态。**

![SongShuo_8-1678848952223.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87551iD957B78D15B63A50/image-size/large?v=v2&px=999 "SongShuo_8-1678848952223.png")

**点击【配置】可以调节最大的磁盘使用量，系统会删除一些较旧的还原点来节省空间**  
**若不需要该功能，可以删除所有还原点，并禁用系统保护。**

![SongShuo_9-1678849074673.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87552i2A7FD329C40DAC47/image-size/large?v=v2&px=999 "SongShuo_9-1678849074673.png")

**4：良好使用习惯**

**（1）安装软件时，不要一直狂点下一步，记得查看软件是否支持自定义安装，将大容量软件安装到D盘或者其他分区。  
（2）在系统设置-系统-存储-高级存储设置-保存新内容的保存位置，可将默认的几个文件夹，如【文档】，【下载】修改为其他磁盘。  
（3）软件缓存文件夹更改下路径，例如网易云音乐在线听歌，缓存文件夹默认C盘，会占用不小的空间，这种设置在一些视频软件也会有，可以手动限制下缓存占用值，或者更改到其他目录。**

![SongShuo_10-1678849518678.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87555iCE677379F603A37E/image-size/medium?v=v2&px=400 "SongShuo_10-1678849518678.png")

# ✅【解决方案】惠普电脑如何重装系统

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-zhong-zhuang-xi-tong/ta-p/1220292](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-zhong-zhuang-xi-tong/ta-p/1220292)*

**我们在电脑的日常使用中可能难免会遇到一些无法解决的系统级别故障**  
**那可以参考本文章来了解下如何将电脑重装操作系统。**

（文章步骤以Windows11安装为例，Windows10内容基本一致）

**1：检测配置是否达标**

(电脑出厂预装win11系统的机型，可直接从文章第2步骤开始操作)

<https://www.microsoft.com/zh-cn/windows/windows-11#pchealthcheck>

**点击链接进入网页，选择【下载电脑健康状态检查应用】**

![SongShuo_0-1678694736284.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87387iF740DDE5A9B7BCF0/image-size/large?v=v2&px=999 "SongShuo_0-1678694736284.png")

**下载完成后，鼠标右键文件选择【管理员身份运行】，开始安装（若双击软件后闪退，可鼠标右键程序图标-属性-兼容性设置以win7运行）**

**勾选【我接受许可协议中的条款】**

![SongShuo_1-1678694856056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87388iBA4A85CAB7A25772/image-size/large?v=v2&px=999 "SongShuo_1-1678694856056.png")

**点击【完成】**

![SongShuo_2-1678694873727.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87389i997F334C898B0B55/image-size/large?v=v2&px=999 "SongShuo_2-1678694873727.png")

**点击立即检查，会自动检测机器是否符合安装win11的条件**

![SongShuo_3-1678694942710.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87390i423C337774386D93/image-size/large?v=v2&px=999 "SongShuo_3-1678694942710.png")

**提示满足要求后，就可以开始制作win11的系统U盘了**  
**若提示未满足，软件也会显示出不达标的配置**

![SongShuo_4-1678695093325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87391iB8BF235E7FC76103/image-size/large?v=v2&px=999 "SongShuo_4-1678695093325.png")

**2：制作系统U盘**

**制作前需要准备一个8G及以上容量的U盘，制作工具会格式化U盘的空间，U盘中有重要数据请提前备份出来。**

**windows 11:<https://www.microsoft.com/zh-cn/software-download/windows11>**

**windows 10:<https://www.microsoft.com/zh-cn/software-download/windows10>**

**两个版本系统制作U盘的步骤基本一致，选择创建Windows 11安装的【立即下载】**

![SongShuo_5-1678695266734.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87392iDFEB681267127DEC/image-size/large?v=v2&px=999 "SongShuo_5-1678695266734.png")

**打开下载好的文件，许可协议页面点击【接受】**

![SongShuo_6-1678695341120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87393iB7AE3D18EB7F0240/image-size/large?v=v2&px=999 "SongShuo_6-1678695341120.png")

**系统版本选择win11家庭中文版点击下一页，**

**注：预装家庭版系统的电脑安装后联网依旧是自动激活，如安装其他版本需自行激活。**

![SongShuo_7-1678695413301.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87394i51B3F3C32152B435/image-size/large?v=v2&px=999 "SongShuo_7-1678695413301.png")

**使用介质选择U盘，点击【下一页】**

![SongShuo_8-1678695466011.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87395i4C79C4B0DEC3F7F9/image-size/large?v=v2&px=999 "SongShuo_8-1678695466011.png")

**选择要制作系统的U盘，点击【下一步】**

![SongShuo_9-1678695560142.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87396i869AD9B51BB42FB8/image-size/large?v=v2&px=999 "SongShuo_9-1678695560142.png")

**开始下载 windows 11 镜像，请耐心等待**

![SongShuo_10-1678695618620.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87397iBF3DF5FF8D836876/image-size/large?v=v2&px=999 "SongShuo_10-1678695618620.png")

**提示就绪代表制作完成，点击【完成】软件会自动退出**

**注：软件自动退出后，请鼠标点击右小角托盘区域的U盘设备-弹出设备**  
**如果提示正在使用中，说明缓存并没有写入完毕，请耐心等待一段短时间再弹出。**

![SongShuo_11-1678695766138.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87399i43C2D84C1676A9C4/image-size/large?v=v2&px=999 "SongShuo_11-1678695766138.png")

**3：开始安装**

**机器关机状态下插入U盘，按下开机键的瞬间快速多次点击F9，进入快速启动选择菜单-选择U盘型号的USB选项  
（不同型号界面会有不同）**

![SongShuo_12-1678695860595.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87400i1F5C47629BC3142A/image-size/large?v=v2&px=999 "SongShuo_12-1678695860595.png")

**windows安装界面页面，选择【下一页】**

![SongShuo_13-1678695903171.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87401iEE4EC448BF317B7B/image-size/large?v=v2&px=999 "SongShuo_13-1678695903171.png")

**点击【现在安装】**

![SongShuo_14-1678695952404.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87402i8FAA0EF19F44AC33/image-size/large?v=v2&px=999 "SongShuo_14-1678695952404.png")

**勾选【我接受Microsoft 软件许可条款】后，点击【下一页】**

![SongShuo_15-1678696012272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87403i1202697967586E35/image-size/large?v=v2&px=999 "SongShuo_15-1678696012272.png")

**选择【自定义：仅安装windows（高级）】**

![SongShuo_16-1678696050712.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87404i708A4084606AB41A/image-size/large?v=v2&px=999 "SongShuo_16-1678696050712.png")

**如果电脑上没有重要数据需要保留，可将所有磁盘都依次点击删除，磁盘最终会呈现未分配状态**

**若其他盘有重要数据，只需对C盘选择格式化后，点击C盘选择下一步即可**

![SongShuo_17-1678696138823.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87406i6DB70FAD51E392C4/image-size/large?v=v2&px=999 "SongShuo_17-1678696138823.png")![SongShuo_19-1678696157808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87408iD8ADCE7454E71261/image-size/large?v=v2&px=999 "SongShuo_19-1678696157808.png")

**双硬盘机器删除所有分区后，会出现两个未分配，选择固态盘的磁盘点击下一步即可**

**进入系统内再做分区。**

![SongShuo_20-1678696279080.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87409iCE91FE4A9641F4FD/image-size/large?v=v2&px=999 "SongShuo_20-1678696279080.png")

**注：这一步如果没有任何磁盘出现，机器是11代/12代英特尔CPU请参考这篇文章**

**[11代及12代英特尔CPU电脑安装系统无法识别硬盘解决方法](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/11dai-ji12dai-ying-te-erCPU-dian-nao-an-zhuang-xi-tong-wu-fa-shi-bie-ying-pan-jie-jue-fang-fa/ta-p/1219521)**

**出现windows正在安装页面后，请耐心等待，系统会自动完成剩余安装步骤。**

![SongShuo_21-1678696377247.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87410iAAC937C07ED29247/image-size/large?v=v2&px=999 "SongShuo_21-1678696377247.png")

**安装完毕后，电脑会重启进入解包设置，请按照系统提示完成新系统的解包，即可进入桌面**

![SongShuo_22-1678696434967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87411iC093FB94CC1EDD57/image-size/large?v=v2&px=999 "SongShuo_22-1678696434967.png")

# ✅【解决方案】惠普电脑Windows 11系统如何设置使用微软账户密码登陆

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-naoWindows-11xi-tong-ru-he-she-zhi-shi-yong-wei-ruan-zhang-hu-mi-ma-deng-lu/ta-p/1220372](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-naoWindows-11xi-tong-ru-he-she-zhi-shi-yong-wei-ruan-zhang-hu-mi-ma-deng-lu/ta-p/1220372)*

## 问题

很多朋友咨询Windows 11如何设置开机不使用Pin码登陆，而用微软账户的密码登陆系统。

## 答案

系统下按Win+I打开设置，选择账户，再选择登陆选项，将为了提高安全性，仅允许对此设备上的 Microsoft 帐户使用Windows Hello登录(推荐)，关闭。

重启电脑即可。

![_0-1678718449025.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87437i49A103F975CA8A15/image-size/medium?v=v2&px=400 "_0-1678718449025.png")

# ✅【使用指南】惠普电脑注册产品有什么功能

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-zhu-ce-chan-pin-you-shen-me-gong-neng/ta-p/1220373](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-zhu-ce-chan-pin-you-shen-me-gong-neng/ta-p/1220373)*

## 问题

惠普注册产品的功能有什么用处？

[在此注册](https://register.hp.com/apac/flowPage/registration/index.do?execution=e1s1&cc=cn&lang=zh)

## 答案

在 support.hp.com 上设置您的个性化“我的仪表板”帐户，然后快速、轻松地通过 HP 注册产品！“我的仪表板”可连接适用于您产品的 HP 客户支持选项。其他优势包括：您产品的特定信息、保修状态、软件和驱动程序以及故障排除等等。

# ✅【解决方案】惠普电脑人脸和指纹识别提示不可用怎么办?

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ren-lian-he-zhi-wen-shi-bie-ti-shi-bu-ke-yong-zen-me-ban/ta-p/1220374](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ren-lian-he-zhi-wen-shi-bie-ti-shi-bu-ke-yong-zen-me-ban/ta-p/1220374)*

## 问题

人脸和指纹识别提示不可用怎么办？

## 答案

1. 登陆系统的账户不可以是Administrator账户。
2. 摄像头驱动问题导致IR功能无法使用，指纹驱动问题导致指纹功能不可用，更新官网驱动
3. 查看设备管理器，有没有生物识别设备Windows Hello Face Software Device或Fingerprint Sensor状态是否正常，如果没有，需要在应用中可选功能中添加Windows hello。
4. 重置 WinBio 数据库，在服务中禁用Windows Biometric Service服务，然后将C:\Windows\System32\WinBioDatabase文件夹备份，备份之后删除WinBioDatabase文件夹，然后重启Windows Biometric Service服务，再尝试重新查看Windows Hello 人脸识别或指纹功能。
5. 验证组策略设置，在运行中输入gpedit.msc本地策略编辑器，更改以下设置：  
   计算机>管理模板>系统>登录>启用便捷 PIN 登录 = 已启用  
   计算机>管理模板>Windows 组件>Windows Hello 企业版>使用生物特征 = 已启用  
   计算机>管理模板>Windows 组件>Windows Hello 企业版>使用 Windows Hello 企业版 = 未配置  
   计算机>管理模板>Windows 组件>生物特征>允许使用生物特征 = 已启用  
   计算机>管理模板>Windows 组件>生物特征>面部特征>配置增强式防欺骗 = 已禁用  
   计算机>管理模板>系统>关机>要求使用快速启动=禁用

# ✅【使用指南】惠普笔记本设置离开电脑屏幕亮度会自动变暗

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-she-zhi-li-kai-dian-nao-ping-mu-liang-du-hui-zi-dong-bian-an/ta-p/1220377](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-she-zhi-li-kai-dian-nao-ping-mu-liang-du-hui-zi-dong-bian-an/ta-p/1220377)*

## 问题

当离开笔记本电脑屏幕亮度会自动变暗

## 答案

惠普Elite系列大部分型号的笔记本支持HP Auto Lock and Awaker功能，可以做如下设置：

要在系统下设置 HP Auto Lock and Awake：

1. 选择开始 > 设置 > 系统 > 电源和电池。
2. 在电源和电池下，选择屏幕和睡眠。
3. 选择以下选项之一或两者皆选：

   * 选择**离开自动关闭屏幕**，在您离开电脑时关闭屏幕。
   * 选择**接近自动唤醒屏幕**，在您接近电脑时唤醒电脑。
4. 要了解更多设置，请选择更多选项，然后从以下选项中进行选择：

   * 选择当我与电脑处于以下距离时认为我已远离电脑，设置用户接近传感器认为您远离电脑的距离。
   * 选择**经过以下时间后关闭屏幕**，确定您离开电脑时，需要等待多长时间才会关闭屏幕。
   * 选择**当我与电脑处于以下距离时唤醒电脑**，确定您需要与电脑距离多近，才能将其唤醒。

# ✅【技术分享】惠普笔记本电脑战66 G6 AMD锐龙版笔记本常见问答

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-nao-zhan66-G6-AMD-rui-long-ban-bi-ji-ben-chang-jian-wen-da/ta-p/1220389](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-nao-zhan66-G6-AMD-rui-long-ban-bi-ji-ben-chang-jian-wen-da/ta-p/1220389)*

Q：战66 G6 AMD锐龙版笔记本系统第一次开机（解包）需要联网吗？

A：需要联网，登陆微软账户才能正常正常走完开机（解包）流程。

Q：战66 G6 AMD锐龙版笔记本有几个硬盘位？

A：有两个M.2硬盘位，默认主硬盘位为2280 PCIe NVMe，第二硬盘位为2242规格。

Q：战66 G6 AMD锐龙版笔记本能否用TYPE C电源适配器供电？

A：可以，默认为65w供电功率，建议选购惠普TYPE C接口的电源适配器。

Q：战66 G6 AMD锐龙版笔记本内部有几个散热风扇？

A：一个散热风扇。

Q ：战66 G6 AMD锐龙版笔记本TYPE C接口能输出视频信号吗？

A：支持视频信号输出，可以接TYPE C转DP/HDMI/VGA设备进行视频输出。

Q：战66 G6 AMD锐龙版笔记本如何使用HP Tamper Lock功能？

A：开机点F10进入BIOS，在Security选项中查找Smart Cover选项，可以进行该功能的设置。

Q：战66 G6 AMD锐龙版笔记本的HDMI接口是2.1标准吗？

A：是的。

Q：战66 G6 AMD锐龙版笔记本有几个内存插槽？

A：有两个内存插槽，是可拆卸的插槽。

Q：战66 G6 AMD锐龙版笔记本开机Logo是ZHAN的logo吗？

A：不是，是HP Logo。

Q：战66 G6 AMD锐龙版笔记本电脑机器的散热出风口在哪？

A：在屏轴位置。

Q：战66 G6 AMD锐龙版笔记本能玩Steam游戏吗？

A：虽然笔记本的显卡在商务轻薄笔记本当中还是很强大的，但玩Steam游戏还是推荐选择游戏本。

Q：战66 G6 AMD锐龙版笔记本可以接网线吗？

A：可以，有以太网卡接口。

Q：战66 G6 AMD锐龙版笔记本是什么时候上市的？

A：2023年3月上市。

# ✅【技术分享】如何判断惠普笔记本电脑是否存在硬件故障

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-pan-duan-hui-pu-bi-ji-ben-dian-nao-shi-fou-cun-zai-ying-jian-gu-zhang/ta-p/1220394](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-ru-he-pan-duan-hui-pu-bi-ji-ben-dian-nao-shi-fou-cun-zai-ying-jian-gu-zhang/ta-p/1220394)*

## 问题

如何判断笔记本电脑是否存在硬件故障

## 答案

可以下载HP PC Hardware Diagnostics UEFI 应用程序，此程序是一套全面的测试，有助于识别、隔离和诊断 HP 个人计算机可能存在的硬件问题。此工具在操作系统之外运行，易于使用，只需几个简单的步骤即可极大地帮助快速排除硬件问题。

下载安装地址：<https://support.hp.com/cn-zh/help/hp-pc-hardware-diagnostics>

选择安装HP PC Hardware Diagnostics UEFI 程序，之后开机按F2进行硬件检测。

# ✅【解决方案】惠普笔记本电脑连接扩展坞/docking出现问题怎么办？

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-lian-jie-kuo-zhan-wu-docking-chu-xian-wen-ti-zen-me-ban/ta-p/1220395](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-bi-ji-ben-dian-nao-lian-jie-kuo-zhan-wu-docking-chu-xian-wen-ti-zen-me-ban/ta-p/1220395)*

## 问题

笔记本电脑连接扩展坞出现问题怎么办？

## 答案

1、确保扩展坞使用的是原装功率足够的电源（如果有），不要用笔记本的电源给扩展坞供电。

2、扩展坞连接笔记本电脑之后，需要单独安装扩展坞的驱动，并保持最新版本。

常见的有：扩展坞固件更新程序、扩展坞网卡驱动、扩展坞音频驱动。

# ✅【技术分享】惠普笔记本电脑Drivelock常见问题及应用

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-naoDrivelock-chang-jian-wen-ti-ji-ying-yong/ta-p/1219816](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-naoDrivelock-chang-jian-wen-ti-ji-ying-yong/ta-p/1219816)*

1、Drivelock加密不需要设置BIOS管理员密码，并且密码不能为空。

![Dannywu_0-1678462408962.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87231i702AA398AF762670/image-size/medium?v=v2&px=400 "Dannywu_0-1678462408962.png")

2、Drivelock加密提醒是在进入选择菜单（ESC）界面之前触发的功能

![Dannywu_1-1678462433427.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87232iB3AE8783D4528BFE/image-size/medium?v=v2&px=400 "Dannywu_1-1678462433427.png")

3、设置Drivelock过程中提示如下报错：

driverlock security options

The hard drive's security state cannot be changed.

![Dannywu_2-1678462547824.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87233iC64003CA11E80146/image-size/medium?v=v2&px=400 "Dannywu_2-1678462547824.png")

原因是系统下重启进入的BIOS导致，需要再次关机（不要进入系统）进入BIOS设置Drivelock即可。

4、设置Drivelock的硬盘不是系统盘时候：开机不输入Drivelock密码进入系统后系统下是否可以识别到加密硬盘呢？

答：系统下磁盘管理中无法识别到加密硬盘、使用diskpart命令也看不见加密硬盘

备注：但在F2检测工具中是可以识别并且检测硬盘。

输入密码系统下截图：

![Dannywu_3-1678462620723.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87234i574E9151A0A3388F/image-size/medium?v=v2&px=400 "Dannywu_3-1678462620723.png")

![Dannywu_6-1678462656724.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87237i61D4B3A59F845821/image-size/medium?v=v2&px=400 "Dannywu_6-1678462656724.png")

不输入Drivelock密码系统下截图

![Dannywu_7-1678462677365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87238iF30A5877791A1E0D/image-size/medium?v=v2&px=400 "Dannywu_7-1678462677365.png")![Dannywu_9-1678462729063.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87240i124210ED6A6C9D78/image-size/medium?v=v2&px=400 "Dannywu_9-1678462729063.png")

5、加密硬盘拿到其他机器上使用需要输入密码？

答：需要

# ✅【技术分享】惠普笔记本电脑UEFI+GPT模式下的Windows10操作系统的部署和硬盘分区方式

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-naoUEFI-GPT-mo-shi-xia-deWindows10cao-zuo-xi-tong-de-bu-shu-he-ying-pan-fen-qu-fang-shi/ta-p/1219725](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-dian-naoUEFI-GPT-mo-shi-xia-deWindows10cao-zuo-xi-tong-de-bu-shu-he-ying-pan-fen-qu-fang-shi/ta-p/1219725)*

操作系统是用户和计算机交流的一个重要窗口。在计算机普及千家万户的伊始，人们了解和使用计算机往往是从操作系统开始的，如果操作系统或者其他软件出现严重异常的时候，最直接也是最有效的处理方法就是重装系统。本文对使用微软原版镜像重装系统以及硬盘分区方式进行研究，希望能否对大家有所帮助。

安装部署操作系统的方式有很多，常见的方式有：

（1）使用微软原版ISO镜像，写入光盘、U盘等存储设备，然后开机引导安装

特点：原汁原味，操作系统原本的模样，没有任何第三方软件或者驱动，推荐动手能力很强的用户（推荐）

（2）使用惠普云恢复工具，将引导文件写入U盘等外部存储设备，然后开机引导安装

特点：OEM厂商官方镜像，自带品牌机所需驱动和增值软件，操作简单，适合小白（推荐）

（3）使用第三方PE（大白菜、老毛桃等）引导，使用第三方镜像（深度技术、番茄花园等）部署

特点：符合国内某些特定商业模式，安装部署简单，节省时间和成本，适合电脑店装机。系统被篡改，可能自带各种流氓软件，设置病毒木马。（不推荐）

本文主要探讨第一种模式。Windows系统使用UEFI引导，硬盘采用GPT分区模式

一、启动盘准备

镜像获取途径：

使用Windows官方下载工具，就可以下载到官方原版镜像，并且自动写入到U盘、光盘等外部存储设备。

<https://msdn.itellyou.cn/>   从该网站上下载镜像，推荐使用软碟通等专业软件，将镜像文件写入到U盘、光盘等外部存储设备。

外设准备：

可以使用光盘、U盘、移动硬盘等外部存储设备作为启动盘。U盘或者移动硬盘的引导分区，建议使用FAT32格式。

引导方式：

品牌机或者兼容机，开机按F\* 键可以选择开启动项，具体按键顺序因品牌厂商设置而不同，用户可以自行百度。

二、Windows10系统中硬盘分区的默认结构和默认的大小（Windows8、 Windows11原理类似）：

1、起始扇区为2048，为了4K对齐，空出1024KB；

2、恢复、ESP、MSR分区：

恢复： 可选分区，用于存放系统恢复、加密保护工具等。  
ESP ：EFI 系统分区 (ESP)，存放系统文件以供引导启动  
MSR： Windows 系统特有分区，包含与其他系统分区有关的信息，供 Microsoft 应用程序使用。  
在预装系统的品牌机中（OEM）有可能存在15GB的“恢复”分区，其中存放的是Windows 恢复映像，由OEM厂商进行特定的配置。

GPT+UEFI模式下ESP必须保留，里面是引导文件（删除后无法引导系统启动），实际的测试中，ESP不可以删除，恢复分区和MSR分区（在DiskGenius中查看MSR分区无任何文件）删除的话，系统也是可以运行；这些由系统新建的额外分区占用的空间很小（才几百MB），对于几百GB的硬盘来说占用的空间影响非常小，且都是有一些作用的，不建议删除。

三、使用微软原版镜像对硬盘进行分区

使用第三方PE中的硬盘分区工具（diskgenius等），傻瓜式一键分区，这里不再赘述。

微软原版PE中自带 DiskPart分区工具，当然也可以运行diskgenius。

进入windows系统的安装界面,然后按S h i t f+F10，输入diskpart命令

配置示例：

select disk 0    //选择磁盘0，如果有多块磁盘，需要使用list disk命令查看当前磁盘序号  
clean          //清除所有分区  
convert gpt            //将磁盘转换为GPT模式  
create partition primary size=300           //创建主分区大小为300MB  
format quick fs=ntfs label="Windows RE tools"       //快速格式化为NTFS格式并设置卷标  
assign letter="T"                    //盘符分配为T  
set id="de94bba4-06d1-4d40-a16a-bfd50179d6ac"                  //设置特殊属性  
gpt attributes=0x8000000000000001                //设置属性：防止最终用户删除分区  
create partition efi size=100                                //创建EFI分区大小为100MB  
format quick fs=fat32 label="System"             //快速格式化为FAT32格式，卷标为system  
assign letter="S"  
create partition msr size=128                         //设置MSR分区大小为128MB  
create partition primary    size=102407      //创建主分区大小为100GB，此处为Windows系统盘  
format quick fs=ntfs label="Windows"  
assign letter="W"  
//以此类推可以分多个主分区  
list volume            //查看所有分区  
exit

备注：

为什么分区完成后在Windows系统中显示的总容量大小要比理论的大小要小呢？硬盘厂商设计的是1Gb＝1000Mb，而操作系统却认为1Gb＝1024Mb，而这个整数分区的公式既不是按照硬盘厂商的设计也不是按照操作系统的设计，而是另有误差。原因就是硬盘在分区和格式化之后还会在硬盘上占用一定的空间用来存储磁盘结构和数据位置等信息。

|  |  |  |
| --- | --- | --- |
| 分区大小（GB） | NTFS 格式设置大小（MB） | FAT32 格式设置大小（MB） |
| 10 G | 10245 MB | 10276 MB |
| 50 G | 51208 MB | 51396 MB |
| 100 G | 102407 MB | 102796 MB |
| 200 G | 204806 MB | 205596 MB |

建议的分区方式：

由于GPT分区表的优越性，作为更新的技术，后续也肯定是GPT分区表会越来越多，建议以GPT作为分区表，而不是MBR分区表，对于两者区别，请自己百度。

系统分区建议大小，小于200GB的硬盘建议分50GB作为系统盘，大于登录200GB的硬盘建议以100GB作为系统盘，如果硬盘空间大且软件多，可以扩充空间；

硬盘分区数越少越好。对于机械硬盘，分区越少，硬盘的寻道时间越短，速度就越快；分区越多，一是管理麻烦，二是对容量有损耗。所以应该根据硬盘大小和自己的需要，而分区越多，系统在启动时检测分区时所花的时间就越长。分区比较重要的逻辑是：将系统和资料分离独立，在系统崩溃后便于保留资料。Windows操作系统虽然比以前健壮了太多，但有时依然不得不重装，或者换系统。Win8/10有系统重置功能，文件系统已经要比以前好很多。以前效率不高、不是太健壮的FAT时代，有必要多个分区。但现在已经是NTFS时代，可靠健壮效率高。分区的减少，可以避免文件的在不同分区的长时间迁移，省时方便。所以，多分区是针对FAT的时代旧习惯，这种习惯在当下没有延续的必要。要知道，NTFS理论最大分区可以达到16EiB，微软为此做了足够的准备。

四、安装操作系统

按照原版镜像中的步骤，一步一步安装，傻瓜式操作，这里不再叙述。

五、驱动程序和其他软件

驱动程序建议在安装系统之前就下载好。品牌机可以在官网上下载全套驱动；对于组装机，可以在各个配件厂家官网上下载对应驱动。操作系统尽量选择厂家支持的版本，例如第八代酷睿平台的电脑，对Windows10的支持性较好，一般厂家也只会把Windows10的驱动放到官网上，个人建议没有特殊情况不要尝试安装Windows7或者其他版本的操作系统，官网上没有驱动的话只能通过第三方软件（例如驱动精灵、万能驱动等软件）安装驱动，一方面部分驱动不兼容，另一方面也会影响硬件性能的正常发挥。另外不建议使用Windows 10系统自动更新功能更新驱动，驱动匹配可能还没有驱动精灵准确。

如果确实需要在第六代、第七代、第八代酷睿平台上安装Windows7系统，需要将USB 3.0 或者某些硬盘驱动添加到原版镜像中，同时由于Windows 7跨越时间较长，有很多补丁和系统组件需要更新，这里推荐安装2016的大更新包，通过DISM++可以联网扫描更新补丁和系统组件，也可以将驱动添加到原版镜像，操作过程过于繁琐 ，这里不再叙述。

其他常用软件也建议从官网上下载。

# ✅惠普电脑如何使用重置恢复系统

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-dian-nao-ru-he-shi-yong-zhong-zhi-hui-fu-xi-tong/ta-p/1219476](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/hui-pu-dian-nao-ru-he-shi-yong-zhong-zhi-hui-fu-xi-tong/ta-p/1219476)*

**使用电脑时，难免会不小心遇到流氓软件捆绑安装，病毒感染系统，或调试电脑系统文件后导致无法正常使用。**

**推荐使用【重置此电脑】功能，来快速恢复系统。**

**重置过程中请连接好电源**

**系统可正常启动的重置方法**

1：设置界面选择【系统】，点击右侧的【恢复】

![SongShuo_0-1737264643048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116061i7CAA42B4B6B45A90/image-size/large?v=v2&px=999 "SongShuo_0-1737264643048.png")

2：点击【初始化电脑】

![SongShuo_1-1678339191122.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87100iE192B9DEFA40D67B/image-size/large?v=v2&px=999 "SongShuo_1-1678339191122.jpeg")

3：若需保留个人文件,请选择【保留我的文件】若需删除个人文件,请选择【删除所有内容】

![SongShuo_2-1678339417672.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87102i3D94B4363AF84856/image-size/large?v=v2&px=999 "SongShuo_2-1678339417672.jpeg")

注意：

即使选【保留我的文件】C盘软件依旧会删除，其他分区软件保留。

但软件重置后可能无法启动，需要重新安装。

**演示（保留文件）**

选择【下一页】

![SongShuo_3-1678339766242.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87104i5201197367D6013F/image-size/large?v=v2&px=999 "SongShuo_3-1678339766242.jpeg")

点击【重置】即可自动开始恢复系统。

![SongShuo_5-1678339910042.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87106iF365AB0169FA705C/image-size/large?v=v2&px=999 "SongShuo_5-1678339910042.jpeg")

**演示2：（删除所有内容）**

若只删除C盘数据，点击【下一页】--【重置】

![SongShuo_6-1678340193941.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87108i94AA1E84AC53A4F3/image-size/large?v=v2&px=999 "SongShuo_6-1678340193941.jpeg")

**若想删除全部数据，点击【更改设置】，将选项改为【是，所有驱动器】点击【确认】--选择【重置】**

![SongShuo_7-1678340331644.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87109i171A774BF36BB1B0/image-size/large?v=v2&px=999 "SongShuo_7-1678340331644.jpeg")

（清理数据选项默认为“否”，无需更改。改为“是”，会增加磁盘找回文件的难度，适用于将电脑出售给别人的情况）

**无法进入系统重置方法：**

1：关机状态按下【开机键】，迅速多次点击键盘上的F11键，进入WinRe界面，选择【疑难解答】

![SongShuo_8-1678341350689.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87112iE9538D6B314692EF/image-size/large?v=v2&px=999 "SongShuo_8-1678341350689.jpeg")

2：选择【重置此电脑】

![SongShuo_9-1678341426388.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87113i1D611DB54D99238B/image-size/large?v=v2&px=999 "SongShuo_9-1678341426388.jpeg")

2：输入磁盘密钥，点击此处**[查看](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-cha-zhaoBitlocker-mi-yao/ta-p/1225357)**

![SongShuo_1-1737264911704.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116062iF8AC67EEB83B8820/image-size/large?v=v2&px=999 "SongShuo_1-1737264911704.png")

4：保留文件选择【保留我的文件】  
       删除文件选择【删除所有内容】

![SongShuo_10-1678341533158.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87114i74ED299BDE08F097/image-size/large?v=v2&px=999 "SongShuo_10-1678341533158.jpeg")

4：选择【本地重新安装】

【本地】用本机恢复文件进行一个初始化恢复  
【云下载】从微软服务器下载系统文件进行恢复

![SongShuo_11-1678341690980.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87115iE14308C4F0480EEA/image-size/large?v=v2&px=999 "SongShuo_11-1678341690980.jpeg")

5：若选择【保留文件】点击【重置】即可

       若选择【删除所有内容】  
【仅安装了windows的驱动器】只会删除C盘文件（包含桌面）  
【所有驱动器】所有个人数据

根据个人需要选择，如果没有重要文件，推荐删除【所有驱动器】

![SongShuo_13-1678341973511.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87117i27A10A99E1CA9417/image-size/large?v=v2&px=999 "SongShuo_13-1678341973511.jpeg")

6：确认无误，点击【重置】即可。

![SongShuo_12-1678341962503.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87116i448E138935393B81/image-size/large?v=v2&px=999 "SongShuo_12-1678341962503.jpeg")

# ✅【解决方案】惠普电脑在11代及12代英特尔CPU环境下安装系统无法识别硬盘解决方法

*来源: [https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-zai11dai-ji12dai-ying-te-erCPU-huan-jing-xia-an-zhuang-xi-tong-wu-fa-shi-bie-ying-pan-jie-jue-fang-fa/ta-p/1219521](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-zai11dai-ji12dai-ying-te-erCPU-huan-jing-xia-an-zhuang-xi-tong-wu-fa-shi-bie-ying-pan-jie-jue-fang-fa/ta-p/1219521)*

**想要重装系统，制作好系统镜像后却发现安装过程中找不到硬盘？若电脑搭载的为11代及12代英特尔CPU机型，快来按照文章步骤操作下，即可解决问题。**

**[官网解释](https://support.hp.com/cn-zh/document/ish_4859781-4913033-16)**

**问题原因：Windows 11和Windows 10 介质创建工具不提供采用 Tiger Lake (TGL) 内存配置的计算机型号支持的存储驱动程序。如果您在启动时从 USB 闪存驱动器（而非从 Windows）安装 Windows 10/11可能会遇到中止**

**解决方法**

**1：下载硬盘驱动**

**链接：<https://ftp.hp.com/pub/softpaq/sp134501-135000/sp134521.exe>**

**将链接放在浏览器地址栏回车，即可自动下载驱动文件。**

**2：解压驱动**

**下载好的SP134521文件，使用压缩工具解压到已经做好的系统镜像U盘中**

![SongShuo_0-1678348929254.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87137iCC9BE7290B9D59BA/image-size/large?v=v2&px=999 "SongShuo_0-1678348929254.png")![SongShuo_1-1678348949417.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87138iCD1D6A4A5904540A/image-size/medium?v=v2&px=400 "SongShuo_1-1678348949417.png")

**解压后，可在U盘中看到对应的驱动文件**

![SongShuo_2-1678348985916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87139i2F2883051710E208/image-size/large?v=v2&px=999 "SongShuo_2-1678348985916.png")

**注：如果电脑没有压缩软件，可直接双击【sp134521】驱动图标，点击【下一步】--【接受条款】，在保存路径上，点击【change…】**

![SongShuo_3-1678349127746.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87140i27A59F7D7E4F9A56/image-size/medium?v=v2&px=400 "SongShuo_3-1678349127746.png")

**选择路径到已经做好系统镜像的U盘，点击【确定】，点击【下一步】即可。**

![SongShuo_4-1678349161564.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87141i945AC1A6510068A8/image-size/large?v=v2&px=999 "SongShuo_4-1678349161564.png")

**3：导入驱动**

**进入找不到磁盘分区的页面，选择【加载驱动程序】**

![SongShuo_6-1678349420379.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87143i2CBC4885714621B7/image-size/medium?v=v2&px=400 "SongShuo_6-1678349420379.png")

**点击【浏览】，选择到【U盘】，点击【确定】**

![SongShuo_7-1678349507175.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87144i84D309509259773B/image-size/medium?v=v2&px=400 "SongShuo_7-1678349507175.png")

**选择【dchu\_VMD】文件夹，点击【确定】**

![SongShuo_8-1678349556783.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87145i5898EEEEC6C75CB6/image-size/medium?v=v2&px=400 "SongShuo_8-1678349556783.png")

**选择【Intel RST vmd controller】,点击【下一步】**

![SongShuo_9-1678350051354.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87146i6A7870DCD2EAE987/image-size/medium?v=v2&px=400 "SongShuo_9-1678350051354.png")

**加载完成后即可识别到硬盘来继续安装系统操作了。**

![SongShuo_10-1678350133773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87147iD7CDBC63DB6F3D9E/image-size/medium?v=v2&px=400 "SongShuo_10-1678350133773.png")

# ✅【使用指南】中科方德系统安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-tian-jia-ben-deUSB-da-yin-ji-qu-dong/ta-p/1357206](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-tian-jia-ben-deUSB-da-yin-ji-qu-dong/ta-p/1357206)*

中科方德系统安装驱动-添加本地USB打印机驱动

**操作方法：**

1. 打开左下角【德】-搜索【打印机设置】

![_0-1755590160405.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125558i36225DF12F23C9A9/image-size/medium?v=v2&px=400 "_0-1755590160405.png")

2. 点击【添加】

![_1-1755590160407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125559i75381650A9AC7834/image-size/medium?v=v2&px=400 "_1-1755590160407.png")

3. 将打印机的数据线连接到电脑上，添加打印机页面自动识别到对应型号的打

印机-点击【前进】

![_2-1755590160409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125560iF3BDFFA1CA2BDF55/image-size/medium?v=v2&px=400 "_2-1755590160409.png")

4. 可安装选项：如果打印机加载了其他硬件，请勾选对应硬件名称-点击【前进】

![_3-1755590160411.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125561i9640890AAF2C82A7/image-size/medium?v=v2&px=400 "_3-1755590160411.png")

5. 描述打印机页面-点击【应用】

![_4-1755590160415.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125563iEB7126365F667F2C/image-size/medium?v=v2&px=400 "_4-1755590160415.png")

6. 打印测试页

![_5-1755590160418.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125562i66389D11CFA15B64/image-size/medium?v=v2&px=400 "_5-1755590160418.png")

# ✅【使用指南】中科方德系统安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-IP-de-zhi-tian-jia-ben-de-wang-luo-da-yin-ji-qu-dong/ta-p/1357198](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-IP-de-zhi-tian-jia-ben-de-wang-luo-da-yin-ji-qu-dong/ta-p/1357198)*

中科方德系统安装驱动-IP地址添加本地网络打印机驱动

**操作方法：**

1. 打开电脑左下角【德】-搜索【打印机设置】

![_0-1755589764264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125550iAB39DD95081AA79B/image-size/medium?v=v2&px=400 "_0-1755589764264.png")

2. 点击【添加】

![_1-1755589764281.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125548iA67653E18E6CA0C9/image-size/medium?v=v2&px=400 "_1-1755589764281.png")

3. 点击【查找网络打印机】-输入打印机IP地址-点击【查找】

![_2-1755589764302.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125549i15A60746396E0F82/image-size/medium?v=v2&px=400 "_2-1755589764302.png")

4. 如果弹出身份验证选项，请输入电脑的用户名和密码

![_3-1755589764345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125551iB866919A51605566/image-size/medium?v=v2&px=400 "_3-1755589764345.png")

5. 查找到对应IP地址的机器-点击【前进】

![_4-1755589764375.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125552iFCFB05319DCAEA4A/image-size/medium?v=v2&px=400 "_4-1755589764375.png")

6. 等待搜索

![_5-1755589764425.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125553iF1015899357EF84B/image-size/medium?v=v2&px=400 "_5-1755589764425.png")

7. 可安装选项：如果打印机有安装其他硬件，请勾选对应的硬件选项-点击【前

进】

![_6-1755589764491.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125555iC8CE252B9DD49957/image-size/medium?v=v2&px=400 "_6-1755589764491.png")

8. 描述打印机页面-点击【应用】

![_7-1755589764621.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125554i4EC480B299E1EB8C/image-size/medium?v=v2&px=400 "_7-1755589764621.png")

9. 打印测试页

![_8-1755589764655.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125556iFC4F3718A1509BC7/image-size/medium?v=v2&px=400 "_8-1755589764655.png")

10. 测试页已经提交

![_9-1755589764683.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125557iF74516267BD8B8A1/image-size/medium?v=v2&px=400 "_9-1755589764683.png")

# ✅【使用指南】银河麒麟系统添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-yin-he-qi-lin-xi-tong-tian-jia-da-yin-ji/ta-p/1357186](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-yin-he-qi-lin-xi-tong-tian-jia-da-yin-ji/ta-p/1357186)*

银河麒麟系统添加打印机

**操作方法：**

以银河麒麟V10为例

1 左下角点击开始，在所有程序中找到打开“软件商店”

![_0-1755589447183.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125536i6A43CAB33B192407/image-size/medium?v=v2&px=400 "_0-1755589447183.png")

2 在商店中搜索框输入“惠普”进行搜索，搜索结果中的“hplip 打印驱动”“惠普 uld 打印驱动”“uld 打印驱动依 赖”下载并安装。（**新增加更新，搜索不到驱动更换关键词****“全库搜索”然后安装图片所示结果**）

![_1-1755589447184.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125535i43046C7DF4150598/image-size/medium?v=v2&px=400 "_1-1755589447184.png")![_2-1755589447186.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125534iA3E6631B9D0AF6A1/image-size/medium?v=v2&px=400 "_2-1755589447186.png")![_3-1755589447188.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125537iF7101AE9B9A30544/image-size/medium?v=v2&px=400 "_3-1755589447188.png")

3 安装在软件商店中下载的惠普驱动之后，可以先尝试插入 usb 线，系统自动识别安装打印机。识别安装完成即可进 行正常打印，若未识别安装或网络连接查看后续步骤

![_4-1755589447192.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125538iDC55F149440FFFA6/image-size/medium?v=v2&px=400 "_4-1755589447192.png")

4 左下角点击开始，选择设置进入 (也可以选择HP设备管理器添加驱动程序)

![_5-1755589447200.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125539iB908EFAEAC0CD215/image-size/medium?v=v2&px=400 "_5-1755589447200.png")

5 在设置中点击“设备”进入

![_6-1755589447202.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125540iDA8524DB7196218B/image-size/medium?v=v2&px=400 "_6-1755589447202.png")

6 点击打印机选项，再点击+添加的打印机和扫描仪

![_7-1755589447207.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125542i6128C73F1DF79653/image-size/medium?v=v2&px=400 "_7-1755589447207.png")

7 点击+添加，进行添加打印机 USB 添加步骤

![_8-1755589447209.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125541i62FB344BD5EDA16E/image-size/medium?v=v2&px=400 "_8-1755589447209.png")

8 在添加界面选择搜索到的打印机选项，选择 HP Linux 映像及打印（HPLIP）再点击前进，自动搜索安装驱动

![_9-1755589447212.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125544i6B459459C409952E/image-size/medium?v=v2&px=400 "_9-1755589447212.png")

9 添加成功提示界面，点击应用，弹出打印测试页窗口，点击打印测试页，测试页成功打印

![_10-1755589447214.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125543i42536F1C0B78D70F/image-size/medium?v=v2&px=400 "_10-1755589447214.png")

10 弹出打印测试页窗口，点击打印测试页，测试页成功打印，网络安装步骤

![_11-1755589447221.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125545i108DF8024172A0E5/image-size/medium?v=v2&px=400 "_11-1755589447221.png")

11 点击添加之后在界面中点击网络打印机，在列表中选择使用的打印机，选择 HPLIP 之后点击前进添加成功

![_12-1755589447225.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125547i5CD44CD77CEF9C4E/image-size/medium?v=v2&px=400 "_12-1755589447225.png")

12 如果网络打印机中没有显示打印机选项，可以选择 AppSocket/HP JetDirect，在输入框中输入打印机 ip 地址，端号不做更改，填写完毕点击前进即可完成安装正常打印

![_13-1755589447229.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125546iCDCEB9A746C93C35/image-size/medium?v=v2&px=400 "_13-1755589447229.png")

# ✅【使用指南】银河麒麟使用HPLIP添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-yin-he-qi-lin-shi-yongHPLIP-tian-jia-da-yin-ji/ta-p/1357170](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-yin-he-qi-lin-shi-yongHPLIP-tian-jia-da-yin-ji/ta-p/1357170)*

银河麒麟使用HPLIP添加打印机

**操作方法：**

步骤1：打开应用商店，下载HP Lip软件

![_0-1755588465145.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125527i208F93B9D4AC6816/image-size/medium?v=v2&px=400 "_0-1755588465145.png")

步骤2：下载后在此界面点击安装

![_1-1755588465204.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125529i1EB3A02EC47EB940/image-size/medium?v=v2&px=400 "_1-1755588465204.png")

步骤3：在“开始”菜单中找到HP设备管理器

![_2-1755588465234.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125528i8E8FB79CC34B3DE0/image-size/medium?v=v2&px=400 "_2-1755588465234.png")

步骤4：选择“安装设备”（若没有弹出此界面单击界面最上方的“+”）

![_3-1755588465260.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125531i8DEFBB71906A0C47/image-size/medium?v=v2&px=400 "_3-1755588465260.png")

步骤5：选择连接方式（此处以USB连接为例）

![_4-1755588465288.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125533iD2FC5B6C74DC0D2C/image-size/medium?v=v2&px=400 "_4-1755588465288.png")

步骤6：选中所需打印机，单击下一步即可完成安装（此处以打印机4303为例）

![_5-1755588465308.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125532i176AAED95F528CDB/image-size/medium?v=v2&px=400 "_5-1755588465308.png")

# ✅【使用指南】统信系统如何查看IP地址

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1357161](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1357161)*

统信系统如何查看IP地址

**操作方法：**

**DOS命令查看方式**

1. 打开电脑左下角【开始】-搜索【终端】

![_0-1755587720194.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125520i513D966E3B44CC69/image-size/medium?v=v2&px=400 "_0-1755587720194.jpeg")

2. 打开终端页面，输入【ifconfig】

![_1-1755587720196.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125521i01ABB60586B3FAD7/image-size/medium?v=v2&px=400 "_1-1755587720196.jpeg")

3. 在加载出来的信息中找到【inet】，查看IP地址

![_2-1755587720206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125522iE04E54E437BDD45E/image-size/medium?v=v2&px=400 "_2-1755587720206.png")

**控制中心查看方法**

1. 打开【开始】-搜索【控制中心】打开

![_3-1755587720207.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125523i635D0E5B42DF7F4E/image-size/medium?v=v2&px=400 "_3-1755587720207.jpeg")

2. 点击【网络】

![_4-1755587720211.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125524iEBEF0BDFBD35D920/image-size/medium?v=v2&px=400 "_4-1755587720211.jpeg")

3.点击【网络详情】-查看【ipv4】

![_5-1755587720215.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125525i023263C947715DC4/image-size/medium?v=v2&px=400 "_5-1755587720215.jpeg")

**桌面直接查看方法**

点击工作栏右下角的网络图标可以直接显示出来IP地址

![_6-1755587720216.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125526i3A47444C5DE5010C/image-size/medium?v=v2&px=400 "_6-1755587720216.jpeg")

# ✅【使用指南】统信系统Xsacne扫描安装

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-xi-tongXsacne-sao-miao-an-zhuang/ta-p/1357147](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-xi-tongXsacne-sao-miao-an-zhuang/ta-p/1357147)*

统信系统Xsacne扫描安装

**操作方法：**

在系统自带的应用商店搜索Xsane进行安装

![_2-1755584498943.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125511iD4D614A0BCBE6248/image-size/medium?v=v2&px=400 "_2-1755584498943.png")

确保打印机和电脑在同一个局域网内，在此电脑的浏览器的地址栏中登录打印机的IP

地址是否可以登录EWS界面

![_3-1755584507973.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125512i0C0C26000066761E/image-size/medium?v=v2&px=400 "_3-1755584507973.png")

安装成功后可以看到同一个网络下的打印机型号，选择需要的打印机名称点击确定

![_4-1755584517320.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125513i097F8B58CF3A893F/image-size/medium?v=v2&px=400 "_4-1755584517320.png")

安装完成后界面，点击扫描就可以开始使用

![_5-1755584529933.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125514iC2517E0418A59F98/image-size/medium?v=v2&px=400 "_5-1755584529933.png")

通过各项功能可以调整关于扫描功能

（1）在平板或者ADF扫描

![_6-1755584548043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125515i3ED3CA4A2DDB3C93/image-size/medium?v=v2&px=400 "_6-1755584548043.png")

（2）选择扫描格式

![_7-1755584564027.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125516iE66CDAA66D6F1DAD/image-size/medium?v=v2&px=400 "_7-1755584564027.png")

（3）选择分辨率

![_8-1755584572678.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125517iFED572D0630204CA/image-size/medium?v=v2&px=400 "_8-1755584572678.png")

（4）选择颜色

![_9-1755584585158.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125518iAC10CC742093C44E/image-size/medium?v=v2&px=400 "_9-1755584585158.png")

（5）选择全色范围

![_10-1755584594267.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125519iA98BDFD50C03D4A1/image-size/medium?v=v2&px=400 "_10-1755584594267.png")

# ✅【使用指南】统信设置扫描到网络文件夹

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1357111](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xin-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1357111)*

统信设置扫描到网络文件夹

**操作方法：**

1. 设置文件夹权限，**文件夹**右键—**属性**，点击**共享管理**将**权限**改为**可读写**，**权限管理**中

的**所有者****/群组/其他**均改为**读写**

![_0-1755584086706.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125475iFC4FA2DE61B5B504/image-size/medium?v=v2&px=400 "_0-1755584086706.jpeg")![_1-1755584086710.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125476iD28DB8EFAA32C5B6/image-size/medium?v=v2&px=400 "_1-1755584086710.jpeg")

2. 选择打开终端，输入ifconfig查询电脑IP

![_2-1755584086722.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125477i7CC9608D3EBE1A55/image-size/medium?v=v2&px=400 "_2-1755584086722.jpeg")![_3-1755584086724.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125478i7D2355F0F09E7F3C/image-size/medium?v=v2&px=400 "_3-1755584086724.jpeg")![_4-1755584086746.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125480i086DA36EE3E2B58C/image-size/medium?v=v2&px=400 "_4-1755584086746.png")

3. 打开浏览器在输入网址位置输入打印机IP，进入打印机EWS，点击**扫描****—扫描到网**

**络文件夹****—快速设置—加号**

![_5-1755584086752.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125479iF380430D65D4FF37/image-size/medium?v=v2&px=400 "_5-1755584086752.jpeg")

4. 设置名称（该名称在打印机的面板上显示），说明（简单描述即可），启动选项选择为

“选择后立即启动”，然后点击下一步

![_6-1755584086754.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125481i9549FD2D0D938055/image-size/medium?v=v2&px=400 "_6-1755584086754.jpeg")

5. 网络路径填写的是**\\电脑IP\文件夹名**，**登陆身份验证选项**选择**始终使用一下凭证**，

身份验证处的**用户名和密码**为该电脑的开机用户名和密码；**安全****pin码**按用户需求设置即可，同时可以对扫描的文件夹进行文件的设置和编辑，然后点击**应用并测试**。

![_7-1755584086762.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125483i7E06D4973BA6FF87/image-size/medium?v=v2&px=400 "_7-1755584086762.jpeg")

6. 当应用并测试成功后，会提示已成功保存和测试设置，点击确定

![_8-1755584086763.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125482i6A171C19238FAFBF/image-size/medium?v=v2&px=400 "_8-1755584086763.jpeg")

7. 来到打印机屏幕上，点击上方齿轮的设置图标，点击扫描到，选择扫描到网络文件夹

![_9-1755584086895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125484i524139CB988616DE/image-size/medium?v=v2&px=400 "_9-1755584086895.png")![_10-1755584087033.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125486i439DCAAF9EFC1F43/image-size/medium?v=v2&px=400 "_10-1755584087033.png")

8. 点击扫描到网络文件夹后，则会看到之前在EWS界面中设置的名称“扫描”，则文件

就会扫到该文件夹下面

![_11-1755584087151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125485i5C6D6D2F07D9DF27/image-size/medium?v=v2&px=400 "_11-1755584087151.png")![_12-1755584087215.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125487i8588F24E976FB486/image-size/medium?v=v2&px=400 "_12-1755584087215.png")![_13-1755584087327.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125489iACB359AE196F75D1/image-size/medium?v=v2&px=400 "_13-1755584087327.png")![_14-1755584087389.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125488iC41E3B4B5E0A68CC/image-size/medium?v=v2&px=400 "_14-1755584087389.png")

9. 打开电脑桌面上的共享文件夹就会发现扫描的文件已经生成在该文件夹下了

![_15-1755584087390.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125490i6CBE9A403D5910BB/image-size/medium?v=v2&px=400 "_15-1755584087390.jpeg")

# ✅【使用指南】统信UOS桌面版操作系统ULD (Universal Linux Driver) 安装手...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tongULD-Universal-Linux-Driver-an-zhuang-shou-ce/ta-p/1357092](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tongULD-Universal-Linux-Driver-an-zhuang-shou-ce/ta-p/1357092)*

统信UOS桌面版操作系统ULD (Universal Linux Driver) 安装手册

**操作方法：**

# 一、安装驱动

1下载com.hp.uld-common和com.hp.uld-hp安装包。有x86，ARM，MIPS三种平台的驱动包，注意适用平台信息（正式环境可能是从应用商店下载）

2 双击com.hp.uld-common安装包，安装通用驱动。（注：离线安装时必须先安装通用驱动，联机安装时不需安装，在安装专用驱动时会自动下载安装通用驱动）（本指导书以MIPS平台为例）

![_0-1755583356551.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125464i1AD1A670E38C3D32/image-size/medium?v=v2&px=400 "_0-1755583356551.png")

3 点击“安装”

![_1-1755583356553.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125463i713116C7FD1FC9E1/image-size/medium?v=v2&px=400 "_1-1755583356553.png")

* 点击“完成”，通用驱动包安装完成

![_2-1755583356556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125465iD0CB7C8915AF53DC/image-size/medium?v=v2&px=400 "_2-1755583356556.png")

5 重复上面的步骤，双击com.hp.uld-hp安装包，安装专用驱动

![_3-1755583356566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125468iFBF41C546402CE9A/image-size/medium?v=v2&px=400 "_3-1755583356566.png")![_4-1755583356567.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125466iDB1549B28ABAFE6A/image-size/medium?v=v2&px=400 "_4-1755583356567.png")![_5-1755583356570.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125467i48762E7D897B3C1C/image-size/medium?v=v2&px=400 "_5-1755583356570.png")

**二、添加打印机（以网络安装****HP Laser MFP138pnw为例）**

* 点击“开始”菜单 ->“打印管理器”

![_6-1755583356625.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125471iF2215B50C9DAFD06/image-size/medium?v=v2&px=400 "_6-1755583356625.png")

2 进入“打印管理器”，确保打印机和计算机连在同一网络，点击“+”按钮添加打印机

![_7-1755583356627.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125469iB15A34B8AA0E20DD/image-size/medium?v=v2&px=400 "_7-1755583356627.png")

3 选择“自动查找”后，在打印机列表中选中目标打印机，驱动选项选择“手动选择驱动方案”，点击“下一步”

![_8-1755583356637.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125470i67ED3E81B1389CC0/image-size/medium?v=v2&px=400 "_8-1755583356637.png")

4 选择“本地驱动”，厂商为“HP”，型号”Laser Mfp 13x”，驱动为”HP Laser MFP 13x Series”，点击“安装驱动”

![_9-1755583356642.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125472i3004AB9BD3E11D61/image-size/medium?v=v2&px=400 "_9-1755583356642.png")

5 打印机驱动安装成功

![_10-1755583356647.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125473i6AEB5CFB2D00B943/image-size/medium?v=v2&px=400 "_10-1755583356647.png")

# ✅【使用指南】统信UOS桌面版操作系统hplip安装手册

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tonghplip-an-zhuang-shou-ce/ta-p/1357075](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tonghplip-an-zhuang-shou-ce/ta-p/1357075)*

统信UOS桌面版操作系统hplip安装手册

# 

**操作方法：**

# 一、安装驱动

下载com.hp.hplip安装包。有x86，ARM，MIPS三种平台的驱动包，注意适用平台信息（正式环境可能是从应用商店下载）

双击com.hp.hplip安装包，安装驱动。（本指导书以MIPS平台为例）

![_0-1755581645718.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125455iFE0665C59839BBFC/image-size/medium?v=v2&px=400 "_0-1755581645718.png")

点击“安装”

![_1-1755581645722.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125453iF407D1595094C568/image-size/medium?v=v2&px=400 "_1-1755581645722.png")

安装过程

![_2-1755581645724.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125454iC6B3874401CF801B/image-size/medium?v=v2&px=400 "_2-1755581645724.png")

点击“完成”以结束安装

![_3-1755581645726.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125456i68D3353ECDEDABC7/image-size/medium?v=v2&px=400 "_3-1755581645726.png")

# 二、添加打印机（以USB安装HP LaserJet M227为例）

点击“开始”菜单 -> 搜索“HP设备管理器”

![_4-1755581645765.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125458iD46A19CB49F33309/image-size/medium?v=v2&px=400 "_4-1755581645765.png")

进入“HP设备管理器”，确保打印机通过USB连接到计算机，点击“安装设备”

![_5-1755581645770.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125457i6F7DC13BAE8D4DC9/image-size/medium?v=v2&px=400 "_5-1755581645770.png")

选择连接（I/O)类型“通用串行总线(USB)”并点击“下一步”

![_6-1755581645773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125461iE46AE4C524F424FC/image-size/medium?v=v2&px=400 "_6-1755581645773.png")

选择已经与计算机USB连接的打印机，点击“下一步”

![_7-1755581645777.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125459i6BDFE37538CE9675/image-size/medium?v=v2&px=400 "_7-1755581645777.png")

点击“添加打印机”

![_8-1755581645781.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125460i532F289EEFDA4F62/image-size/medium?v=v2&px=400 "_8-1755581645781.png")

完成添加打印机

![_9-1755581645786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125462i079F7BBD969EB4B7/image-size/medium?v=v2&px=400 "_9-1755581645786.png")

# ✅【使用指南】麒麟系统自带扫描（网络）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-zi-dai-sao-miao-wang-luo/ta-p/1357063](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-zi-dai-sao-miao-wang-luo/ta-p/1357063)*

麒麟系统自带扫描（网络）

**操作方法：**

1. 单击“开始”菜单，选择“扫描”

![_0-1755581419878.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125449i1662602EF3D59635/image-size/medium?v=v2&px=400 "_0-1755581419878.png")

2. 打开后单击“设备”选择所需要的设备名称

![_1-1755581419890.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125448i3341512C83EE42AA/image-size/medium?v=v2&px=400 "_1-1755581419890.png")![_2-1755581419972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125450iAE8FA41ABDF42441/image-size/medium?v=v2&px=400 "_2-1755581419972.png")

**PS：注意此界面不要选择“ESCL”开头的设备名称，会有冲突**

3. 若此处没有搜索到所需打印机的名称，则需要打开HP设备管理器（HP

Lip）在此添加设备后重新打开“扫描”搜索设备即可

![_3-1755581419985.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125452i62389E62FFABCE7F/image-size/medium?v=v2&px=400 "_3-1755581419985.png")![_4-1755581419994.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125451i7B2F1254820D0440/image-size/medium?v=v2&px=400 "_4-1755581419994.png")

# ✅【使用指南】麒麟系统自带扫描（USB）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-zi-dai-sao-miao-USB/ta-p/1357057](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-zi-dai-sao-miao-USB/ta-p/1357057)*

麒麟系统自带扫描（USB）

**操作方法：**

以银河麒麟V10（SP1）为例

1 打印机和电脑通过USB线连接，电脑左下角点击开始，选择“扫描”

![_0-1755581220162.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125436i6F4978882660121E/image-size/medium?v=v2&px=400 "_0-1755581220162.png")

2 出现搜索界面，搜索到打印机，右侧可以调整扫描选项，之后可以选择“开始扫描”

![_1-1755581220165.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125434i27ECE0CA25012FF8/image-size/medium?v=v2&px=400 "_1-1755581220165.png")![_2-1755581220174.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125435i2DC2A0CA7E275296/image-size/medium?v=v2&px=400 "_2-1755581220174.png")

3 若出现以下提示，没有搜索到设备，“开始扫描”显示灰色无法选中；可以选右上角三个横线位置选择“刷新列表”重新搜索

![_3-1755581220177.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125438i5DD3F794D0682EE6/image-size/medium?v=v2&px=400 "_3-1755581220177.png")![_4-1755581220180.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125437iB6CF3610E58508DE/image-size/medium?v=v2&px=400 "_4-1755581220180.png")![_5-1755581220202.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125439iF5909930F978DE8F/image-size/medium?v=v2&px=400 "_5-1755581220202.png")

4 右侧扫描选项

**页数**：单页扫描、多页扫描

![_6-1755581220234.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125442iEDF2F50D3ECEEDA0/image-size/medium?v=v2&px=400 "_6-1755581220234.png")

**类型**：平板式、馈纸式、ADF双面

![_7-1755581220273.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125440iD81C435E805DC941/image-size/medium?v=v2&px=400 "_7-1755581220273.png")

**颜色**：黑白、灰度、彩色

![_8-1755581220333.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125441iB118DB68AE623CF2/image-size/medium?v=v2&px=400 "_8-1755581220333.png")

**分辨率**：

![_9-1755581220382.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125445i32F2DC4D56F81B18/image-size/medium?v=v2&px=400 "_9-1755581220382.png")

**尺寸**：A4、A5、A6

![_10-1755581220413.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125446iA3E37E5D86A51EE2/image-size/medium?v=v2&px=400 "_10-1755581220413.png")

**格式**：jpg、png、pdf、bmp、tiff

![_11-1755581220450.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125443i2B8EEBCD3878A2CC/image-size/medium?v=v2&px=400 "_11-1755581220450.png")

**扫描至**：双击点“扫描至后的方框”可以更改扫描位置

![_12-1755581220476.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125447i9E7A9F6FB71F209E/image-size/medium?v=v2&px=400 "_12-1755581220476.png")

# ✅【使用指南】麒麟系统设置双面打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-she-zhi-shuang-mian-da-yin/ta-p/1357043](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-she-zhi-shuang-mian-da-yin/ta-p/1357043)*

麒麟系统设置双面打印

**操作方法：**

**1 首先打开文档，点击打印选项（直接点击打印机选项或点击文件-打印-打印），点击双面打印即可；双面打印选项下方可选择长边翻转或短边翻转。**

![_0-1755580940150.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125425iF2273A1685F31509/image-size/medium?v=v2&px=400 "_0-1755580940150.png")![_1-1755580940307.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125427i15883BFEF86DB844/image-size/medium?v=v2&px=400 "_1-1755580940307.png")![_2-1755580940322.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125426i0359FB29F9BB3E53/image-size/medium?v=v2&px=400 "_2-1755580940322.png")

**2 如无法打印双面，需要在打印机属性中查看设置双面选项，点击左下角的开始，再所有程序中点击打印机选项**

![_3-1755580940548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125430i5F5510861FB51090/image-size/medium?v=v2&px=400 "_3-1755580940548.png")

**3 在打印机列表中，选中要使用的打印机图标，点击属性的选项**

![_4-1755580940565.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125429i675B8FD5A323EC86/image-size/medium?v=v2&px=400 "_4-1755580940565.png")

**4 点击高级设置，查看双面打印的选项，如显示是关，可更改为长边装订，点击确定即可**

![_5-1755580940573.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125428iB515399758E09058/image-size/medium?v=v2&px=400 "_5-1755580940573.png")![_6-1755580940580.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125431i8CFCFBCC034E91BA/image-size/medium?v=v2&px=400 "_6-1755580940580.png")

**5 然后在测试打印，双面打印的选项可以从打印时设置，或打印预览中设置，都可以进行操作和确认，如下方例图**

![_7-1755580940591.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125432iEE1C21BCA0A29E8F/image-size/medium?v=v2&px=400 "_7-1755580940591.png")![_8-1755580940607.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125433iC4334888A45AF2ED/image-size/medium?v=v2&px=400 "_8-1755580940607.png")

# ✅【使用指南】麒麟系统如何查看IP地址

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1357033](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1357033)*

麒麟系统如何查看IP地址

**操作方法：**

**DOS命令查看方法**

1. 打开电脑左下角【开始菜单】-搜索【终端】

![_0-1755580772543.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125418i1B3601902837E1E5/image-size/medium?v=v2&px=400 "_0-1755580772543.png")

2. 打开终端页面

![_1-1755580772548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125420i8AB419E459F085EA/image-size/medium?v=v2&px=400 "_1-1755580772548.png")

3. 输入【ifconfig】

![_2-1755580772550.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125419i51D8FF5350D46DFE/image-size/medium?v=v2&px=400 "_2-1755580772550.png")

4. 在加载出来的信息中找到inet后面的IP地址

![_3-1755580772562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125423i75D0C18AE4482ECA/image-size/medium?v=v2&px=400 "_3-1755580772562.png")

**设置中查看方法**

1. 打开电脑左下角【开始菜单】-搜索【设置】

![_4-1755580772563.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125421iD9F71517FD58CDEF/image-size/medium?v=v2&px=400 "_4-1755580772563.png")

2. 本台电脑链接的是有线网络，点击【有线网络】，点击已连接选项右侧的信息图标

![_5-1755580772566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125422i0B22A60E8B6EF4F2/image-size/medium?v=v2&px=400 "_5-1755580772566.png")

3. 【详情】里面可以查看到电脑的IP地址

![_6-1755580772570.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125424iBC9B67BB9E1BFCC3/image-size/medium?v=v2&px=400 "_6-1755580772570.png")

# ✅【使用指南】麒麟系统内置驱动添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-nei-zhi-qu-dong-tian-jia-da-yin-ji/ta-p/1357007](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-xi-tong-nei-zhi-qu-dong-tian-jia-da-yin-ji/ta-p/1357007)*

麒麟系统内置驱动添加打印机

**操作方法：**

1 点击左下角开始-设置-设备-打印机-添加打印机和扫描仪

![_0-1755573662855.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125407i6632DD6F4E8CF938/image-size/medium?v=v2&px=400 "_0-1755573662855.png")![_1-1755573662859.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125408iABC1B9E70B221E4E/image-size/medium?v=v2&px=400 "_1-1755573662859.png")

2 点击添加，USB 连接：选择搜索到的 usb 打印机选项，点击前进

![_2-1755573662862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125406iADE8DD1687CC1D3A/image-size/medium?v=v2&px=400 "_2-1755573662862.png")

网络连接：点击添加之后在界面中点击网络打印机，在列表中选择使用的打印机，点击前进

![_3-1755573662867.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125409i1C8FD798A580A746/image-size/medium?v=v2&px=400 "_3-1755573662867.png")

如果网络打印机中没有显示打印机选项，可以选择 **AppSocket/HP JetDirect**，在输入框中输 入打印机 ip 地址，端口号不做更改，填写完毕点击前进

![_4-1755573662872.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125410i017185915F2CEDB7/image-size/medium?v=v2&px=400 "_4-1755573662872.png")

3 提示搜索打印机驱动，之后弹出的界面选择厂商 HP 点击前进

![_5-1755573662883.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125411iC5C1083E9094CE7A/image-size/medium?v=v2&px=400 "_5-1755573662883.png")

4 在打印机型号列表中找到打印机型号点击前进（图片为实例打印机型号，选择实际机型）

![_6-1755573662887.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125412i75CC1BB4829D39C6/image-size/medium?v=v2&px=400 "_6-1755573662887.png")

5 确认打印机信息无误点击应用完成添加，弹出打印测试页界面打印完成添加。

![_7-1755573662890.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125414iD631D63FE75738EB/image-size/medium?v=v2&px=400 "_7-1755573662890.png")![_8-1755573662894.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125413i9D2C046856190C70/image-size/medium?v=v2&px=400 "_8-1755573662894.png")

# ✅【使用指南】麒麟统信系统如何打印测试页

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-tong-xin-xi-tong-ru-he-da-yin-ce-shi-ye/ta-p/1356996](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-tong-xin-xi-tong-ru-he-da-yin-ce-shi-ye/ta-p/1356996)*

麒麟统信系统如何打印测试页

**操作方法：**

1 左下角点击**开始****-设置-设备-打印机-添加打印机和扫描仪**

![_0-1755573545187.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125402iA45D73E48CBFBC96/image-size/medium?v=v2&px=400 "_0-1755573545187.png")![_1-1755573545191.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125400i39605D1D3870AC23/image-size/medium?v=v2&px=400 "_1-1755573545191.png")![_2-1755573545213.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125401iBE797C41F51BFED3/image-size/medium?v=v2&px=400 "_2-1755573545213.png")

2 在需要使用的打印机图标上右键点击**属性**，然后点击打印测试页完成打印

![_3-1755573545217.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125403iAF059748A3CD7F5A/image-size/medium?v=v2&px=400 "_3-1755573545217.png")![_4-1755573545221.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125404i28F99CA91BB01990/image-size/medium?v=v2&px=400 "_4-1755573545221.png")![_5-1755573545231.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125405i8D472684CECC0E23/image-size/medium?v=v2&px=400 "_5-1755573545231.png")

# ✅【使用指南】Windows添加麒麟或统信系统共享打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Windows-tian-jia-qi-lin-huo-tong-xin-xi-tong-gong-xiang-da-yin-ji/ta-p/1356989](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Windows-tian-jia-qi-lin-huo-tong-xin-xi-tong-gong-xiang-da-yin-ji/ta-p/1356989)*

Windows添加麒麟或统信系统共享打印机

**操作方法：**

查看麒麟或统信主机ip地址，左下角点击开始-终端-输入ifconfig -a查看ip地址

![_0-1755573176648.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125392i369A8F23FDC78791/image-size/medium?v=v2&px=400 "_0-1755573176648.png")![_1-1755573176652.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125391iA3C9E39818646CA9/image-size/medium?v=v2&px=400 "_1-1755573176652.png")

点击**设置****-设备-打印机-添加打印机-**然后点击左上角的**服务器**-**设置**，弹出的窗口勾选图片所示三个选项

![_2-1755573176655.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125393iD4F31A7589A2DF7B/image-size/medium?v=v2&px=400 "_2-1755573176655.png")![_3-1755573176662.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125394i58EAC690988B04A6/image-size/medium?v=v2&px=400 "_3-1755573176662.png")

在打印机图标上右键勾选上共享，然后在windows电脑正常连接共享打印机添加使用

![_4-1755573176670.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125395i4EE73F05B6CD1A00/image-size/medium?v=v2&px=400 "_4-1755573176670.png")

打开麒麟系统终端，输入ifconfig，查看IP地址为172.20.10.2

![_5-1755573176741.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125396iC0E98B19008B6BDE/image-size/medium?v=v2&px=400 "_5-1755573176741.png")

在Windows电脑上按“win”+“R”打开“运行”，输入\\172.20.10.2打开共享界面，找到共享打印机选择连接，提示找不到驱动程序，选择确定，然后厂商选择 HP，再选择对应打印机型号即可安装完成共享打印机

![_6-1755573176797.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125398i9AD2C5A6576A1956/image-size/medium?v=v2&px=400 "_6-1755573176797.png")

安装完成后，在windows电脑上选择对应打印机打印一张测试页查看，打印成功

![_7-1755573176844.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125399iBCE467EF1932BA86/image-size/medium?v=v2&px=400 "_7-1755573176844.png")![_8-1755573176866.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125397i72E07DF2D0937063/image-size/medium?v=v2&px=400 "_8-1755573176866.png")

# ✅【使用指南】麒麟如何查看系统是否识别到USB设备

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-ru-he-cha-kan-xi-tong-shi-fou-shi-bie-daoUSB-she-bei/ta-p/1356977](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-ru-he-cha-kan-xi-tong-shi-fou-shi-bie-daoUSB-she-bei/ta-p/1356977)*

麒麟如何查看系统是否识别到USB设备

**操作方法：**

1.将打印机开机，USB线插到电脑上，在电脑桌面上右键单击打开终端：

![_0-1755572506163.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125389i3D3A1187D69EEC0A/image-size/medium?v=v2&px=400 "_0-1755572506163.jpeg")![_1-1755572506170.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125388i351BA9CB9B83ADE2/image-size/medium?v=v2&px=400 "_1-1755572506170.jpeg")

2.在光标后面输入：lsusb，回车：

![_2-1755572506175.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125387iA4DE157FCF411515/image-size/medium?v=v2&px=400 "_2-1755572506175.jpeg")

3.回车后界面上就会出现电脑连接得USB设备，其中如果有所连接的打印机型号就是已经正确识别到了打印机，如果没有就是未识别到请更换USB口或USB线测试，本次测试以4104型号打印机测试，下图红框位置就是识别到的打印机：

![_3-1755572506189.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125390iE5DDF3BCEF4A4ADA/image-size/medium?v=v2&px=400 "_3-1755572506189.jpeg")

# ✅【使用指南】麒麟&统信系统需要发送驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-amp-tong-xin-xi-tong-xu-yao-fa-song-qu-dong/ta-p/1356972](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-amp-tong-xin-xi-tong-xu-yao-fa-song-qu-dong/ta-p/1356972)*

麒麟&统信系统需要发送驱动

PS：优先建议用户从电脑软件商店下载

# 一、和用户收集系统版本&芯片(CPU)&架构

1.打开电脑左下角菜单，点击设置<系统<通知关于<关于，查看系统版本以及芯片（CPU）

![_0-1755572128201.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125373i3E65CA67298756D6/image-size/medium?v=v2&px=400 "_0-1755572128201.png")

2.打开电脑左下角菜单，点击终端，输入代码：lscpu 后，敲击回车，如下图所示

![_1-1755572128235.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125374i263972FAC7B14D9D/image-size/medium?v=v2&px=400 "_1-1755572128235.png")

3.查看第一行架构

![_2-1755572128271.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125375i5705BC6D68C11862/image-size/medium?v=v2&px=400 "_2-1755572128271.png")

# 二、查看打印机和系统是否适配

1.麒麟系统输入网址：<https://eco.kylinos.cn/zoology/commercial.html?system_class=1>

![_3-1755572128277.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125378iF96B3D6C38297101/image-size/medium?v=v2&px=400 "_3-1755572128277.png")

2.选择用户对应系统版本、芯片、小版本号，然后输入产品名称；此时需要注意输入的型号，因为HP有很多产品，喷墨最好输入系列型号

下图以Deskjet 2332举例

输入Deskjet 2300，快速确定

![_4-1755572128279.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125376iC89E83AC8C5B33ED/image-size/medium?v=v2&px=400 "_4-1755572128279.png")

激光最好是输入数字型号加字母找寻，如无法快速查找，那么输入打印机完整名称（打印机面板正前方）

![_5-1755572128280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125377iD6880644AE784CD7/image-size/medium?v=v2&px=400 "_5-1755572128280.png")

3.统信系统输入：<https://ecology.chinauos.com/>，点击立即查看

![_6-1755572128301.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125381iD92B1DFF0FA89F23/image-size/medium?v=v2&px=400 "_6-1755572128301.png")

2.选择更多搜索条件

![_7-1755572128303.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125379iE3E834DE1561CB2A/image-size/medium?v=v2&px=400 "_7-1755572128303.png")

3.选择芯片和适配系统

喷墨机型需要输入关键字后，选择对应的型号

激光和麒麟一样，输入数字型号和字母，如无法查询，输入完整型号

![_8-1755572128306.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125380iCD2A8ACC3AB43DB1/image-size/medium?v=v2&px=400 "_8-1755572128306.png")

查询打印机适配后，可以继续下一步，如查询打印机未适配（目前查询看只有老旧机型和才上市的新机可能存在未适配情况，常见机型都已适配），建议用户更换系统使用，或者等待后续适配后使用；如用户强烈要求使用，可以升级，我们会帮助核实适配情况

# 三、发送打印机驱动程序

1.打开智慧树，选择 相关资料<国产系统<驱动下载 进入到下图界面

![_9-1755572128317.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125384i8069FE8715BE5C84/image-size/medium?v=v2&px=400 "_9-1755572128317.png")

2.根据用户提供的系统版本和芯片架构，发送驱动给到用户，最好两个驱动都发送给用户安装，

![_10-1755572128323.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125383i616E9E0F65EE2B50/image-size/medium?v=v2&px=400 "_10-1755572128323.png")![_11-1755572128327.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125382iF742D5538E36CF0B/image-size/medium?v=v2&px=400 "_11-1755572128327.png")

3.发送laser系列驱动给到用户，需要提醒用户，先双击安装common的安装包，再安装另外一个，顺序必须正确

![_12-1755572128327.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125385i17353941B2D4E7AB/image-size/medium?v=v2&px=400 "_12-1755572128327.png")

4.找到对应驱动后，右键选择驱动下载，然后选择复制链接地址，再发送给用户

![_13-1755572128335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125386i08FB819CB81215A4/image-size/medium?v=v2&px=400 "_13-1755572128335.png")

# ✅【使用指南】麒麟统信系统添加Windows共享打印机（主机Windows，客机麒麟统信）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-tong-xin-xi-tong-tian-jiaWindows-gong-xiang-da-yin-ji-zhu-jiWindows-ke-ji-qi-lin-tong-xin/ta-p/1356954](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-qi-lin-tong-xin-xi-tong-tian-jiaWindows-gong-xiang-da-yin-ji-zhu-jiWindows-ke-ji-qi-lin-tong-xin/ta-p/1356954)*

麒麟统信系统添加Windows共享打印机（主机Windows，客机麒麟统信）

**操作方法：**

1 在Windows电脑**控制面板**点击**程序****-启用或关闭Windows功能**-**打印和文件服务**打开LPD打印服务，关闭Windows防火墙

![_0-1755571383546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125369i4DCA8B262AE33DFC/image-size/medium?v=v2&px=400 "_0-1755571383546.png")

2 选择**打印机属性**-**共享**，**共享名不要有空格的名字**，否则UOS下共享空格还需要转义符定义

![_1-1755571383568.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125370iDB4A9B8043B97916/image-size/medium?v=v2&px=400 "_1-1755571383568.png")

3 在麒麟或统信电脑上点击**设置****-设备-打印机-添加打印机和扫描仪-添加-输入URI(URI查找)**，选择URL添加打印机，输入windows主机Ip地址和共享名（不要有空格）

![_2-1755571383588.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125371i392A73F14004BB56/image-size/medium?v=v2&px=400 "_2-1755571383588.png")

4 选择对应的驱动，完成添加之后打印测试

![_3-1755571383591.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125372i278D8AB19A753486/image-size/medium?v=v2&px=400 "_3-1755571383591.png")

# ✅【使用指南】UOS系统双面打印操作方法

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-UOS-xi-tong-shuang-mian-da-yin-cao-zuo-fang-fa/ta-p/1356949](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-UOS-xi-tong-shuang-mian-da-yin-cao-zuo-fang-fa/ta-p/1356949)*

UOS系统双面打印操作方法

**操作方法：**

* 点击左下角【开始】菜单，打开【打印管理器】

![_0-1755571133485.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125363iA2728C59461BE455/image-size/medium?v=v2&px=400 "_0-1755571133485.png")

* 以577打印机为例，选中打印机型号，点击【属性】

![_1-1755571133508.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125364iFE69E10607F11CA5/image-size/medium?v=v2&px=400 "_1-1755571133508.png")

* 找到【双面打印】选项展开

![_2-1755571133520.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125365i400005F621A0FDDA/image-size/medium?v=v2&px=400 "_2-1755571133520.png")

* 选择【双面，长边】或者【双面，短边】

![_3-1755571133536.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125368iB40940D374E40576/image-size/medium?v=v2&px=400 "_3-1755571133536.png")

* 打开任意一个多页文件，按【Ctrl+P】打开打印页面，点击【高级设置】

![_4-1755571133546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125366i9BAF14B3598D65A8/image-size/medium?v=v2&px=400 "_4-1755571133546.png")

5 勾选【双面打印】选择【长边翻转】或者【短边翻转】--点击打印

![_5-1755571133558.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/125367i831705F981AC8D3E/image-size/medium?v=v2&px=400 "_5-1755571133558.png")

# ✅【使用指南】OfficeJet Pro 9730 如何使用电脑扫描

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-ru-he-shi-yong-dian-nao-sao-miao/ta-p/1352047](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-ru-he-shi-yong-dian-nao-sao-miao/ta-p/1352047)*

OfficeJet Pro 9730 如何使用电脑扫描

**操作方法：**（请确保已经安装全功能驱动）

纸张放置：

1 如需扫描多页建议将多页纸张字面朝上放在机器最上方的文档进纸器中

![_1-1752136852748.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124269i66E5AA10060E2286/image-size/medium?v=v2&px=400 "_1-1752136852748.png")

2如需扫描单页建议直接向上打开打印机扫描仪盖板，将文件字面朝下放置在玻璃面板（朝左上角的基准位放置）

第一种操作：电脑端

![_2-1752136864686.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124270i8A79254F13E2FD63/image-size/medium?v=v2&px=400 "_2-1752136864686.png")

1 双击桌面上找到打印机的扫描软件HP  SCAN ，打开扫描的首页

![_3-1752136880028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124271i78146DE139BAAFD8/image-size/medium?v=v2&px=400 "_3-1752136880028.png")

2 如果详细设置，可以点击右上角的更多设置

![_4-1752136888173.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124272i9A09314A8331FE54/image-size/medium?v=v2&px=400 "_4-1752136888173.png")

3 扫描的详细设置

![_5-1752136899120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124273iD415865DC5E75E8C/image-size/medium?v=v2&px=400 "_5-1752136899120.png")

4 图像的详细设置

![_6-1752136910347.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124274i7AD5C95CD0D5850F/image-size/medium?v=v2&px=400 "_6-1752136910347.png")

5 文档的详细设置

![_7-1752136919094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124275iC4FAD91265A48A05/image-size/medium?v=v2&px=400 "_7-1752136919094.png")

6 目的地的详细设置

![_8-1752136930253.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124276i16807D4CB6A2E6E9/image-size/medium?v=v2&px=400 "_8-1752136930253.png")

7 回到软件主页面后建议直接点击扫描开始扫描

![_9-1752136937684.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124277i48590EA3367E1503/image-size/medium?v=v2&px=400 "_9-1752136937684.png")

8 等待扫描完成即可，扫描完成后如还需要修改扫描参数可以点击右边的调整项，扫描完成后，点击右下角的保存即可

![_10-1752136949895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124278i0798FD6057DAC7A6/image-size/medium?v=v2&px=400 "_10-1752136949895.png")

9保存还会出现保存路径的步骤，选择保存路径后保存即可

![_11-1752136958925.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124279i6660136AD3ADEEA1/image-size/medium?v=v2&px=400 "_11-1752136958925.png")

第二种操作：打印机面板

1 面板点击扫描

![_12-1752136966631.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124280i5D703BD80165C8F8/image-size/medium?v=v2&px=400 "_12-1752136966631.png")

2 点击扫描至计算机

![_13-1752136977176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124281i1AFBF7C4543CFA81/image-size/medium?v=v2&px=400 "_13-1752136977176.png")

3 选择计算机 即可

![_14-1752136993265.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124282iD5FAF023C50FD327/image-size/medium?v=v2&px=400 "_14-1752136993265.png")

# ✅【使用指南】OfficeJet Pro 9730 如何打印自检页

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-ru-he-da-yin-zi-jian-ye/ta-p/1351984](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-ru-he-da-yin-zi-jian-ye/ta-p/1351984)*

OfficeJet Pro 9730 如何打印自检页

打印机状态报告

操作方法：

打印一份“打印机状态报告”，查找有关打印机的常规信息，例如产品信息、连接设置和扫描设置。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触打印机状态报告，然后轻触打印。

随即会打印“打印机状态报告”。

![_0-1752135513670.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124217iBE14D0B16A60C477/image-size/medium?v=v2&px=400 "_0-1752135513670.png")

打印机网络配置报告

操作方法：

打印“网络配置报告”，找到重要的网络设置，例如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触网络配置报告，然后轻触打印。

随即会打印网络配置报告。

![_1-1752135513696.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124218iEEBA5A2F71C231E0/image-size/medium?v=v2&px=400 "_1-1752135513696.png")![_2-1752135513714.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124219i83994262253ED96F/image-size/medium?v=v2&px=400 "_2-1752135513714.png")![_3-1752135513753.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124221iC8901DF71E52064D/image-size/medium?v=v2&px=400 "_3-1752135513753.png")![_4-1752135513775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124220i38A55D90525DFD3C/image-size/medium?v=v2&px=400 "_4-1752135513775.png")

打印机质量诊断报告

操作方法：

打印“打印质量诊断报告”，检查是否需要清洁或校准打印头。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触打印质量诊断报告，然后轻触打印。

随即会打印“打印质量诊断报告”。

![_5-1752135513798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124222i89E61DCE771935EA/image-size/medium?v=v2&px=400 "_5-1752135513798.png")

打印机Wi-Fi网络测试结果报告

操作方法：

打印“Wi-Fi 网络测试结果报告”，找到网络设置，如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触 Wi-Fi 网络测试结果报告，然后轻触打印。

随即会打印“Wi-Fi 网络测试结果报告”。

![_6-1752135513810.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124223iB1889A2235BCCBAE/image-size/medium?v=v2&px=400 "_6-1752135513810.png")

打印机网络访问测试报告

操作方法：

打印“网络访问测试报告”，查看打印机状态、DNS 设置及 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触网络访问测试报告，然后轻触打印。

随即会打印“网络访问测试报告”。

![_7-1752135513861.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124224iB13780DD99E0F7BE/image-size/medium?v=v2&px=400 "_7-1752135513861.png")

# ✅【使用指南】OfficeJet Pro 9730 控制面板功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-kong-zhi-mian-ban-gong-neng/ta-p/1351975](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9730-kong-zhi-mian-ban-gong-neng/ta-p/1351975)*

OfficeJet Pro 9730 控制面板功能

将控制面板倾斜

将控制面板倾斜，以便于查看。从控制面板的左下角拉出，对位置进行调整。

![_0-1752135245412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124213i420B58AC4E049EF0/image-size/medium?v=v2&px=400 "_0-1752135245412.png")

控制面板显示

检查打印机状态、执行打印机任务以及更改打印机设置。

![_1-1752135245417.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124212i2E2C614C452C0E33/image-size/medium?v=v2&px=400 "_1-1752135245417.png")![_2-1752135245427.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124214i1F6D8B59A155262C/image-size/medium?v=v2&px=400 "_2-1752135245427.png")

功能按钮

![_3-1752135245429.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124216i55187F47AC269BA1/image-size/medium?v=v2&px=400 "_3-1752135245429.png")![_4-1752135245435.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124215i55119E1299D3242C/image-size/medium?v=v2&px=400 "_4-1752135245435.png")

# ✅【使用指南】OfficeJet Pro 9720&9730 首次设置打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9720-amp-9730-shou-ci-she-zhi-da-yin-ji/ta-p/1351969](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9720-amp-9730-shou-ci-she-zhi-da-yin-ji/ta-p/1351969)*

OfficeJet Pro 9720&9730 首次设置打印机

**操作方法：**

第一部分：从包装箱中取出打印机

从包装箱中取出打印机，然后撕掉所有胶带、不干胶标签和包装材料。

**警告：**为避免出现设置问题及潜在的打印机损坏，请务必先取出所有内部包装材料，合上所有挡盖并重新插入纸盘，然后再开启打印机。

1 从包装箱中取出打印机。

![_0-1752135057467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124196i88D6189AC0E504B4/image-size/medium?v=v2&px=400 "_0-1752135057467.png")

2 撕下打印机控制面板上的保护膜。

3 撕掉打印机外部的所有胶带和包装材料。

![_1-1752135057473.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124195i4990BCC4AEF9596D/image-size/medium?v=v2&px=400 "_1-1752135057473.png")

4 抬起扫描仪盖板，然后从扫描仪玻璃板上拿走保护泡沫。

![_2-1752135057477.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124197i43E45803CD41E94C/image-size/medium?v=v2&px=400 "_2-1752135057477.png")

5 放下扫描仪盖板。

6 从包装箱中取出所有硬件和材料。

第二部分：连接电源线并设置首选项

将打印机插入电源插座，打开打印机，然后设置首选项。

**注：**此时，请不要连接 USB 电缆。在安装软件期间，建立了与电脑的连接。

1 将电源线的一端连接到打印机的背面，然后将电源线的另一端连接到电源插座。

![_3-1752135057487.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124199iDD8897D1BBDF50F5/image-size/medium?v=v2&px=400 "_3-1752135057487.png")

2 如果打印机没有自动开启，请按下电源按钮。

3 在打印机控制面板中轻触您的首选语言，然后轻触确认。

![_4-1752135057493.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124198i98C202B49277B291/image-size/medium?v=v2&px=400 "_4-1752135057493.png")

4 轻触您所在的国家/地区，然后轻触确认。

第三部分：向进纸盘中装入纸张

向进纸盘中装入普通纸张。

1 打开进纸盘。

![_5-1752135057499.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124200i5EC5C0D417B3A6C3/image-size/medium?v=v2&px=400 "_5-1752135057499.png")

2 打开纸盘盖。

![_6-1752135057504.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124203i709CCD1BBE54BD8F/image-size/medium?v=v2&px=400 "_6-1752135057504.png")

3 将普通白纸装入进纸盘，短边朝前，打印面朝下。

![_7-1752135057511.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124201i76819F5464439A88/image-size/medium?v=v2&px=400 "_7-1752135057511.png")

4 向内滑动纸张导板，使其紧贴纸张边缘。

![_8-1752135057522.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124202i00CCF247C9E2E76A/image-size/medium?v=v2&px=400 "_8-1752135057522.png")

5 合上纸盘盖。

![_9-1752135057527.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124205i1AD90C58987EA17C/image-size/medium?v=v2&px=400 "_9-1752135057527.png")

6 合上进纸盘。

![_10-1752135057533.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124206i71B859BC441B5572/image-size/medium?v=v2&px=400 "_10-1752135057533.png")

7 拉出出纸盘延长板。

![_11-1752135057537.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124204i9E36083F2E5B5C96/image-size/medium?v=v2&px=400 "_11-1752135057537.png")

第四部分：安装墨盒

安装打印机附带的惠普墨盒。

1 打开前挡盖。

![_12-1752135057541.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124208i542AD269A082BC52/image-size/medium?v=v2&px=400 "_12-1752135057541.png")

将笔架移动到打印机的中央位置。

2 从包装中取出墨盒。

![_13-1752135057545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124207iDA9C1B8D1A1E4DD8/image-size/medium?v=v2&px=400 "_13-1752135057545.png")

3 将每个墨盒插入相应的插槽中。

**警告：**请仅抓住每个墨盒的两侧，以免出现打印质量问题和双手粘上墨水。

![_14-1752135057550.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124209iE4EA0FBE3873B401/image-size/medium?v=v2&px=400 "_14-1752135057550.png")

4 合上前挡盖。

![_15-1752135057553.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124210i862902C9A8B383AA/image-size/medium?v=v2&px=400 "_15-1752135057553.png")

5 当打印机完成初始化时，轻触确定。

第五部分：校准打印头

打印机将打印校准页，并校准打印头。

1 提示校准打印头时，请轻触确定。

随即会打印校准页。

2 打开扫描仪盖板，将校准页打印面朝下放在扫描仪玻璃板上，使其与指示的角对齐。

![_16-1752135057557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124211iCB53686E6EDB7718/image-size/medium?v=v2&px=400 "_16-1752135057557.png")

3 合上扫描仪盖板，然后轻触扫描。

打印机随即扫描校准页，并在控制面板上显示校准成功完成消息。

# ✅【使用指南】OfficeJet Pro 9130 控制面板功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9130-kong-zhi-mian-ban-gong-neng/ta-p/1351951](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9130-kong-zhi-mian-ban-gong-neng/ta-p/1351951)*

OfficeJet Pro 9130 控制面板功能

倾斜控制面板

倾斜控制面板更便于查看。推动控制面板的上部使其向上倾斜，推动下部使其向下倾斜。

![_0-1752134865615.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124193i233853EA826FA136/image-size/medium?v=v2&px=400 "_0-1752134865615.png")

控制面板显示屏  
检查打印机状态、执行打印机任务以及更改打印机设置。

![_1-1752134865618.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124191iD3AB05709CC748E1/image-size/medium?v=v2&px=400 "_1-1752134865618.png")![_2-1752134865623.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124192i291171960C7031A6/image-size/medium?v=v2&px=400 "_2-1752134865623.png")

功能按钮

![_3-1752134865626.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124194i59F396F0B3362927/image-size/medium?v=v2&px=400 "_3-1752134865626.png")

# ✅【使用指南】OfficeJet Pro 9120e如何恢复网络默认设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9120e-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1351946](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9120e-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1351946)*

### OfficeJet Pro 9120e如何恢复网络默认设置

V1.0

本文以OfficeJet Pro 9120e产品为例，适用于OfficeJet Pro 8120&8130

**操作方法：**

**方法一：在打印机屏幕上进行操作恢复网络默认设置**

1 以OfficeJet Pro 9120e机型为例，保证打印机**正常就绪**的前提下，打开**菜单**

![_0-1752134667813.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124169i4F5DDC24F115DD87/image-size/medium?v=v2&px=400 "_0-1752134667813.png")

2 进入菜单后，下滑查找并点击**设置**

![_1-1752134667836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124171iF08D4911C4BB0492/image-size/medium?v=v2&px=400 "_1-1752134667836.png")

3 点击进入到**设置**中后，查找并点击**网络**

![_2-1752134667848.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124170i669F8158CD3CBE74/image-size/medium?v=v2&px=400 "_2-1752134667848.png")

4进入**网络**后，下滑查找到**恢复网络设置**，点击**恢复**即可恢复网络默认设置

![_3-1752134667866.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124174i0EFF29D85E648B2D/image-size/medium?v=v2&px=400 "_3-1752134667866.png")

5 点击**恢复**后，会出现是否确实要恢复此打印机的原始网络设置，选择**是**

![_4-1752134667880.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124173iF4D3412E26A24538/image-size/medium?v=v2&px=400 "_4-1752134667880.png")

6 选择**是**后，等待恢复网络出厂设置，恢复成功后会显示**已恢复网络默认值**，点击**确定**即可**恢复成功**。

 

![_5-1752134667895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124172i01886AF1E9F0304F/image-size/medium?v=v2&px=400 "_5-1752134667895.png")

 

**方法二：在****EWS****后台进行操作恢复网络默认设置**

1以OfficeJet Pro 9120e机型为例，保证打印机**正常就绪，有充足纸张**的前提下，打开打印机的**菜单**

![_6-1752134667909.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124175i62039C364D0A70E9/image-size/medium?v=v2&px=400 "_6-1752134667909.png")

2 进入菜单后，下滑查找并点击**设置**

![_7-1752134667924.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124177i2B367BEB86976452/image-size/medium?v=v2&px=400 "_7-1752134667924.png")

3 点击进入到**设置**中后，查找并点击**网络**

![_8-1752134667936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124176i8218BCBAB166FE96/image-size/medium?v=v2&px=400 "_8-1752134667936.png")

4 进入**网络**后，下滑查找并点击**网络报告**

![_9-1752134667952.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124180i0E000D46C95439FA/image-size/medium?v=v2&px=400 "_9-1752134667952.png")

5 点击**网络报告**进入后，选择**网络配置报告**，点击**打印**即可，打印出来**网络配置报告**

![_10-1752134667964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124179iB7588E6480170A1B/image-size/medium?v=v2&px=400 "_10-1752134667964.png")

6 点击**打印**后，打印机会打印出**网络配置报告**，报告中展示出打印机的**IP****地址**

![_11-1752134667981.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124178i0F7EC12A69614D7C/image-size/medium?v=v2&px=400 "_11-1752134667981.png")

7-1 使用**电脑或者手机**进入到任意一个**浏览器**中，在**网址栏**中输入打印机的**IP****地址**，进入**EWS**

![_12-1752134667983.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124181i5AFACAA01D0CF904/image-size/medium?v=v2&px=400 "_12-1752134667983.png")

7-2 若显示出来**您的连接不是私密连接**，点击**高级**

![_13-1752134667987.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124182i54A60011AF7E02A3/image-size/medium?v=v2&px=400 "_13-1752134667987.png")

7-3 点击**高级**后，选择**继续前往，**即可进入到**EWS**

![_14-1752134667992.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124183i5D24F2C89D1CC655/image-size/medium?v=v2&px=400 "_14-1752134667992.png")![_15-1752134667999.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124185i0FDE12E1E9863C6E/image-size/medium?v=v2&px=400 "_15-1752134667999.png")

8 进入到**EWS**后，在**左侧的任务栏**中选择**常规**

![_16-1752134668004.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124184iA7D833E55ED602C2/image-size/medium?v=v2&px=400 "_16-1752134668004.png")

9 展开**常规**的选项后，选择**恢复默认设置**

![_17-1752134668011.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124186i276BB39E89B08973/image-size/medium?v=v2&px=400 "_17-1752134668011.png")

10 点击**恢复默认设置**后，会提示**输入****PIN****码**，根据提示**PIN****码会在位于打印机耗材检修区内部的标签，**输入PIN码后点击**登录**

![_18-1752134668016.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124188iE491862EEED7ED1C/image-size/medium?v=v2&px=400 "_18-1752134668016.png")![_19-1752134668040.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124189iA0D6868067EBE6ED/image-size/medium?v=v2&px=400 "_19-1752134668040.png")

11 **登录**成功后，点击**恢复网络设置，**开启**恢复网络设置，**点击**恢复，**即可成功**恢复网络设置**

![_20-1752134668044.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124187iF07CA12A313BBBDD/image-size/medium?v=v2&px=400 "_20-1752134668044.png")![_21-1752134668058.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124190i68C25C61056A2DD6/image-size/medium?v=v2&px=400 "_21-1752134668058.png")

# ✅【使用指南】OfficeJet Pro 9120 如何恢复出厂默认设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9120-ru-he-hui-fu-chu-chang-mo-ren-she-zhi/ta-p/1351921](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9120-ru-he-hui-fu-chu-chang-mo-ren-she-zhi/ta-p/1351921)*

OfficeJet Pro 9120 如何恢复出厂默认设置

本文以OfficeJet Pro 9120e产品为例，适用于OfficeJet Pro 8120&8130

**操作方法：**

1以OfficeJet Pro 9120e机型为例，保证打印机**正常就绪，有充足纸张**的前提下，打开打印机的**菜单**

![_0-1752134488175.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124152iD4675EB82B3C991D/image-size/medium?v=v2&px=400 "_0-1752134488175.png")

2  进入菜单后，下滑查找并点击**设置**

![_1-1752134488187.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124155iF7D8158D1B3C95DE/image-size/medium?v=v2&px=400 "_1-1752134488187.png")

3 点击进入到**设置**中后，查找并点击**网络**

![_2-1752134488199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124153i467367CB6C9E4C1A/image-size/medium?v=v2&px=400 "_2-1752134488199.png")

4 进入**网络**后，下滑查找并点击**网络报告**

![_3-1752134488213.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124158i7AC0BFD3CD41A188/image-size/medium?v=v2&px=400 "_3-1752134488213.png")

5 点击**网络报告**进入后，选择**网络配置报告**，点击**打印**即可，打印出来**网络配置报告**

![_4-1752134488246.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124157i6E8D4E9A68F35D6A/image-size/medium?v=v2&px=400 "_4-1752134488246.png")

6 点击**打印**后，打印机会打印出**网络配置报告**，报告中展示出打印机的**IP****地址**

![_5-1752134488258.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124156iB77BC2C16146DF9C/image-size/medium?v=v2&px=400 "_5-1752134488258.png")

7-1 使用**电脑或者手机**进入到任意一个**浏览器**中，在**网址栏**中输入打印机的**IP****地址**，进入**EWS**

![_6-1752134488259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124159i9B84C4E2C43D7F11/image-size/medium?v=v2&px=400 "_6-1752134488259.png")

7-2 若显示出来**您的连接不是私密连接**，点击**高级**

![_7-1752134488263.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124160iE70F68FD767E87F0/image-size/medium?v=v2&px=400 "_7-1752134488263.png")

7-3 点击**高级**后，选择**继续前往**后即可进入EWS

![_8-1752134488269.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124161i35F7769933316642/image-size/medium?v=v2&px=400 "_8-1752134488269.png")

![_9-1752134488277.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124163iE708C13A570EE473/image-size/medium?v=v2&px=400 "_9-1752134488277.png")

8 进入到**EWS**后，在**左侧的任务栏**中选择**常规**

![_10-1752134488282.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124162iE1BDCBE00BC9D943/image-size/medium?v=v2&px=400 "_10-1752134488282.png")

9 展开**常规**的选项后，选择**恢复默认设置**

![_11-1752134488287.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124164i2114104C1B90AC8F/image-size/medium?v=v2&px=400 "_11-1752134488287.png")

10 点击**恢复默认设置**后，会提示**输入****PIN****码**，根据提示**PIN****码会在位于打印机耗材检修区内部的标签，**输入PIN码后点击**登录**

![_12-1752134488293.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124166iDDD8B20C6F798993/image-size/medium?v=v2&px=400 "_12-1752134488293.png")

![_13-1752134488312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124167iFD330767B5A84157/image-size/medium?v=v2&px=400 "_13-1752134488312.png")

11 **登录**成功后，点击**恢复所有出厂设置，**点击**恢复，**即可**恢复出厂默认设置**

![_14-1752134488317.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124165iFF4261CD6CB6F656/image-size/medium?v=v2&px=400 "_14-1752134488317.png")

![_15-1752134488324.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124168i733DEC200B904080/image-size/medium?v=v2&px=400 "_15-1752134488324.png")

# ✅【使用指南】OfficeJet Pro 9110&9120&9130 首次设置打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-amp-9120-amp-9130-shou-ci-she-zhi-da-yin-ji/ta-p/1351880](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-amp-9120-amp-9130-shou-ci-she-zhi-da-yin-ji/ta-p/1351880)*

OfficeJet Pro 9110&9120&9130 首次设置打印机

**操作方法：**

第一部分：从包装箱中取出打印机

从包装箱中取出打印机，然后撕掉所有胶带、不干胶标签和包装材料。

**警告：**为避免出现设置问题及潜在的打印机损坏，请务必先取出所有内部包装材料，合上所有挡盖并重新插入纸盘，然后再开启打印机。

1 从包装箱中取出打印机。

2 撕下打印机控制面板上的保护膜。

3 撕掉打印机外部的所有胶带和包装材料。

![_0-1752133262894.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124120iED8659AB51260C1D/image-size/medium?v=v2&px=400 "_0-1752133262894.png")

4 抬起扫描仪盖板，然后从扫描仪玻璃板上拿走保护泡沫。

![_1-1752133262903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124121i71593CDD8A0ECFAC/image-size/medium?v=v2&px=400 "_1-1752133262903.png")

5 放下扫描仪盖板。

6 从包装箱中取出所有硬件和材料。

第二部分：连接电源线并设置首选项

将打印机插入电源插座，打开打印机，然后设置首选项。

**注：**此时，请不要连接 USB 电缆。在安装软件期间，会建立与计算机的连接。

1 将电源线的一端连接到打印机的背面，然后将电源线的另一端连接到电源插座。

![_2-1752133262904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124122iFCD60340FA52A56B/image-size/medium?v=v2&px=400 "_2-1752133262904.png")

2 如果打印机没有自动开启，请按下电源按钮。

3 在打印机控制面板中轻触您的首选语言，然后轻触确认。

4 轻触您所在的国家/地区，然后轻触确认。

第三部分：向进纸盘中装入纸张

将普通纸装入进纸盘，然后校准打印头。

1 打开进纸盘，撕掉所有包装材料，然后滑出纸张宽度导板。

![_3-1752133262907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124124iA38776006BE8A202/image-size/medium?v=v2&px=400 "_3-1752133262907.png")

2 将普通白纸装入进纸盘，短边朝前，打印面朝下。

![_4-1752133262909.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124123i89528D26CFA9AB00/image-size/medium?v=v2&px=400 "_4-1752133262909.png")

3 滑入纸张宽度导板，使其紧贴纸张边缘，然后合上进纸盘。

![_5-1752133262912.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124126i736D1426BB635733/image-size/medium?v=v2&px=400 "_5-1752133262912.png")

4 拉出出纸盘延长板。

![_6-1752133262914.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124127i29560EC74D3D1AAE/image-size/medium?v=v2&px=400 "_6-1752133262914.png")

第四部分：安装墨盒

安装打印机附带的惠普墨盒。

1 打开前挡盖。

![_7-1752133262916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124128i110E13CBEB7B2839/image-size/medium?v=v2&px=400 "_7-1752133262916.png")

2 打开墨盒检修门。

![_8-1752133262921.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124129iE01E59BAC7062E9D/image-size/medium?v=v2&px=400 "_8-1752133262921.png")

将笔架移动到打印机的中央位置。

3 从包装箱中取出墨盒，然后撕下墨盒上的保护膜。请务必小心，仅握住墨盒两侧。

![_9-1752133262922.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124130i450B2B392445C715/image-size/medium?v=v2&px=400 "_9-1752133262922.png")

4 将墨盒插入相应的插槽中。

![_10-1752133262934.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124131iF06ED03AB7BEBB72/image-size/medium?v=v2&px=400 "_10-1752133262934.png")

5 合上墨盒检修门，然后合上前挡盖。

![_11-1752133262944.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124132i6312916BCF11316F/image-size/medium?v=v2&px=400 "_11-1752133262944.png")

6 当打印机完成初始化时，轻触确定。

第五部分：校准打印头

打印机将打印校准页，并校准打印头。

1 提示校准打印头时，请轻触确定。

随即会打印校准页。

2 （仅限 OfficeJet Pro 9120）打开扫描仪盖板，将校准页打印面朝下放在扫描仪玻璃板上，使其与指示的角对齐。

![_12-1752133262949.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124133i91219786E61B1478/image-size/medium?v=v2&px=400 "_12-1752133262949.jpeg")

3 合上扫描仪盖板，然后轻触扫描。

打印机随即扫描校准页，并在控制面板上显示校准成功完成消息。

# ✅【使用指南】OfficeJet Pro 9110&9120&9130 如何打印自检页

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-amp-9120-amp-9130-ru-he-da-yin-zi-jian-ye/ta-p/1351865](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-amp-9120-amp-9130-ru-he-da-yin-zi-jian-ye/ta-p/1351865)*

OfficeJet Pro 9110&9120&9130 如何打印自检页

**操作方法：**

打印“打印机状态报告”

打印一份“打印机状态报告”，查找有关打印机的常规信息，例如产品信息、连接设置和扫描设置。

1 确保将纸张放入进纸盒中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触打印机状态报告，然后轻触打印。

随即会打印“打印机状态报告”。

![_0-1752133053077.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124114i848C4BBC15DB080F/image-size/large?v=v2&px=999 "_0-1752133053077.png")

打印“网络配置报告”

打印“网络配置报告”，找到重要的网络设置，例如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盒中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触网络配置报告，然后轻触打印。

随即会打印网络配置报告。

![_1-1752133053089.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124113i4A7335EC47B1A010/image-size/large?v=v2&px=999 "_1-1752133053089.png")![_2-1752133053096.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124112i17295429A07923AC/image-size/large?v=v2&px=999 "_2-1752133053096.png")![_3-1752133053102.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124116i8A18C37662367C33/image-size/large?v=v2&px=999 "_3-1752133053102.png")![_4-1752133053110.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124115i65B8880DE581B986/image-size/large?v=v2&px=999 "_4-1752133053110.png")

打印“打印质量诊断报告”

打印“打印质量诊断报告”，检查是否需要清洁或校准打印头。

1 确保将纸张放入进纸盒中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触打印质量诊断报告，然后轻触打印。

随即会打印“打印质量诊断报告”。

![_5-1752133053116.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124117iE825F011D4610D6B/image-size/large?v=v2&px=999 "_5-1752133053116.png")

打印“Wi-Fi 网络测试结果报告”

打印“Wi-Fi 网络测试结果报告”，找到网络设置，如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盒中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触 Wi-Fi 网络测试结果报告，然后轻触打印。

随即会打印“Wi-Fi 网络测试结果报告”。

![_6-1752133053120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124118i61490657DE8FCE59/image-size/large?v=v2&px=999 "_6-1752133053120.png")

打印“网络访问测试报告”

打印“网络访问测试报告”，查看打印机状态、DNS 设置及 IP 地址。

1 确保将纸张放入进纸盒中，然后开启打印机。

2 在打印机控制面板主屏幕中，轻触菜单。

3 滚动至实用程序，然后轻触工具。

4 轻触报告，然后轻触打印机状态报告。

5 轻触网络访问测试报告，然后轻触打印。

随即会打印“网络访问测试报告”。

![_7-1752133053128.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124119iB73B208C5126C237/image-size/large?v=v2&px=999 "_7-1752133053128.png")

# ✅【使用指南】OfficeJet Pro 9110 如何取出并更换墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-ru-he-qu-chu-bing-geng-huan-mo-he/ta-p/1351856](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-9110-ru-he-qu-chu-bing-geng-huan-mo-he/ta-p/1351856)*

OfficeJet Pro 9110 如何取出并更换墨盒

**操作方法：**

请用新的 HP 原装墨盒更换该墨盒。

1 启动打印机。

2 打开前挡盖。

![_0-1752132855435.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124106i656F6D64D9193E85/image-size/medium?v=v2&px=400 "_0-1752132855435.png")

3 提起墨盒检修门。

![_1-1752132855439.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124107i1E70378D8492E017/image-size/medium?v=v2&px=400 "_1-1752132855439.png")

4 等待托盘完全静止后，再继续操作。

5 按下墨盒前部，释放墨盒，然后将其从插槽中取出。

![_2-1752132855442.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124108i69E0B42E53D38FD9/image-size/medium?v=v2&px=400 "_2-1752132855442.png")

6 从包装中取出新墨盒。

7 将墨盒牢固地插入指示的插槽中。确保墨盒上颜色标记的字母与插槽上颜色标记的字母相符。

![_3-1752132855445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124111i174DD643FA843D51/image-size/medium?v=v2&px=400 "_3-1752132855445.png")

8 如果需要，请重复上述操作，更换其他墨盒。

9 关闭墨盒检修门。

![_4-1752132855447.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124110iF2937C10D355F26D/image-size/medium?v=v2&px=400 "_4-1752132855447.png")

10 合上前挡盖。

![_5-1752132855449.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124109i8D9AE371468AD080/image-size/medium?v=v2&px=400 "_5-1752132855449.png")

# ✅【使用指南】OfficeJet Pro 8120&8130 首次设置打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-shou-ci-she-zhi-da-yin-ji/ta-p/1351848](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-shou-ci-she-zhi-da-yin-ji/ta-p/1351848)*

OfficeJet Pro 8120&8130 首次设置打印机

**操作方法：**

第一部分：从包装箱中取出打印机

从包装箱中取出打印机，然后撕掉所有胶带、不干胶标签和包装材料。

**警告：**为避免出现设置问题及潜在的打印机损坏，请务必先拆除所有内部包装材料，关闭所有挡门并重新插入纸盒，然后再开启打印机。

1 从包装箱中取出打印机。

2 撕下打印机控制面板上的保护膜。

3 撕掉打印机外部的所有胶带和包装材料。

![_0-1752132674089.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124091i326458E4D423381B/image-size/medium?v=v2&px=400 "_0-1752132674089.png")

4 抬起扫描仪盖板，然后从扫描仪玻璃板上拿走保护泡沫。

![_1-1752132674094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124092i3F938158157D1C32/image-size/medium?v=v2&px=400 "_1-1752132674094.png")

5 放下扫描仪盖板。

6 从包装箱中取出所有硬件和材料。

第二部分：连接电源线并设置首选项

将打印机插入电源插座，打开打印机，然后设置首选项。

**注：**此时，请不要连接 USB 电缆。在安装软件期间，会建立与计算机的连接。

1 将电源线的一端连接到打印机的背面，然后将电源线的另一端连接到电源插座。

![_2-1752132674096.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124090iB2D45E314F34A2BF/image-size/medium?v=v2&px=400 "_2-1752132674096.png")

2 如果打印机没有自动开启，请按下电源按钮。

3 在打印机控制面板中触摸您的首选语言，然后触摸确认。

![_3-1752132674097.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124096iE554EEB688F11AAD/image-size/medium?v=v2&px=400 "_3-1752132674097.png")

4 触摸您所在的国家/地区，然后触摸确认。

第三部分：在进纸盒中放入纸张

将普通纸张放入进纸盒。

1 打开进纸盒，撕掉所有包装材料，然后滑出纸张宽度导板。

![_4-1752132674098.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124093iF81DE98BED8AD4B6/image-size/medium?v=v2&px=400 "_4-1752132674098.png")

2 将普通白纸放入进纸盒，短边朝前，打印面朝下。

![_5-1752132674100.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124094i9D0C5415EEA4E94E/image-size/medium?v=v2&px=400 "_5-1752132674100.png")

3 滑入纸张宽度导板，使其紧贴纸张边缘，然后合上进纸盒。

![_6-1752132674101.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124098iB60FE6613D28D7EF/image-size/medium?v=v2&px=400 "_6-1752132674101.png")

4 拉出出纸盒延长板。

![_7-1752132674103.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124097i66F10F22DC1D8FF8/image-size/medium?v=v2&px=400 "_7-1752132674103.png")

第四部分：安装墨盒

安装打印机附带的 HP 墨盒。

1 打开前挡盖。

![_8-1752132674104.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124100i26C1858D13E36F42/image-size/medium?v=v2&px=400 "_8-1752132674104.png")

2 打开墨盒检修门。

![_9-1752132674106.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124103iDFB9014CA2BFAF97/image-size/medium?v=v2&px=400 "_9-1752132674106.png")

托盘移动至打印机的中央。

3 打开墨盒包装。请务必小心，仅握住墨盒两侧。

![_10-1752132674109.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124102i0BE05D65987D7E21/image-size/medium?v=v2&px=400 "_10-1752132674109.png")

4 将墨盒插入相应的插槽中。

![_11-1752132674111.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124101iA38E71AFD1CA245E/image-size/medium?v=v2&px=400 "_11-1752132674111.png")

5 合上墨盒检修门，然后合上前挡盖。

![_12-1752132674113.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124104iA6A364BB7E4EF296/image-size/medium?v=v2&px=400 "_12-1752132674113.png")

6 当打印机完成初始化时，触摸确定。

第五部分：校准打印头

打印机将打印校准页，并校准打印头。

1 提示校准打印头时，请触摸确定。

随即打印校准页。

2 打开扫描仪盖板，将校准页打印面朝下放在扫描仪玻璃板上，使其与指示的角对齐。

![_13-1752132674117.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124105i5CC53F3FB789BA73/image-size/medium?v=v2&px=400 "_13-1752132674117.png")

3 合上扫描仪盖板，然后触摸扫描。

打印机随即扫描校准页，并在控制面板上显示校准成功完成消息。

# ✅【使用指南】OfficeJet Pro 8120&8130 如何更换墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-ru-he-geng-huan-mo-he/ta-p/1351811](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-ru-he-geng-huan-mo-he/ta-p/1351811)*

OfficeJet Pro 8120&8130 如何更换墨盒

**操作方法：**

当墨盒中的墨水余量太低且无法再提供良好的打印质量时，建议用新的原装 HP 墨盒更换旧墨盒。

**警告：**HP 建议您尽快更换缺失或损坏的墨盒，以避免打印质量问题以及可能出现的用墨过量或墨水系统损坏。绝不要在墨盒缺失时关闭打印机。

**注：**

* 如果墨水沾在衣物上，请用干布擦去，然后用凉水清洗衣物。热水会使墨水渗入衣物的纤维。
* 确保打印机已经开启。

1 打开前盖。

![_0-1752130937886.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124070i0E1799879B9BC4E8/image-size/medium?v=v2&px=400 "_0-1752130937886.png")

2 打开墨盒检修门，稍候片刻，直到墨盒托架停止移动。

![_1-1752130937889.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124071i00891FBDED8D6B6B/image-size/medium?v=v2&px=400 "_1-1752130937889.png")

3 按下墨盒的前部以释放墨盒，然后将其从插槽中取出。

![_2-1752130937892.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124072iCE6B263A5D5C6285/image-size/medium?v=v2&px=400 "_2-1752130937892.png")

4 从包装中取出新墨盒。

5 将每个墨盒牢固地插入指定槽中。确保墨盒上的彩色编码字母与插槽上的彩色编码字母相符。

![_3-1752130937895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124075i776B104F13ABFA63/image-size/medium?v=v2&px=400 "_3-1752130937895.png")

6 按照以下步骤更换其他墨盒。

7 关闭硒鼓检修门。

![_4-1752130937897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124074i39ABA5CA4FF75BF4/image-size/medium?v=v2&px=400 "_4-1752130937897.png")

8 关上前盖。

![_5-1752130937901.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124073iC65A3DD0D0D2C733/image-size/medium?v=v2&px=400 "_5-1752130937901.png")

# ✅【使用指南】OfficeJet Pro 8120&8130 如何打印自检页

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-ru-he-da-yin-zi-jian-ye/ta-p/1351803](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-ru-he-da-yin-zi-jian-ye/ta-p/1351803)*

OfficeJet Pro 8120&8130 如何打印自检页

打印打印机状态报告

操作方法：

打印一份“打印机状态报告”，查找有关打印机的常规信息，例如产品信息、连接设置和扫描设置。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，触摸菜单。

3 滚动至实用程序，然后触摸工具。

4 触摸报告，然后触摸状态报告。

5 触摸打印机状态报告，然后触摸打印。

随即打印“打印机状态报告”。

![_14-1752130350310.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124062i49C64CF24C2C92E5/image-size/large?v=v2&px=999 "_14-1752130350310.jpeg")

打印网络配置报告

操作方法：

打印“网络配置报告”，找到重要的网络设置，例如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，触摸菜单。

3 滚动至实用程序，然后触摸工具。

4 触摸报告，然后触摸状态报告。

5 触摸网络配置报告，然后触摸打印。

随即打印“网络配置报告”。

![_15-1752130350317.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124063iE44CC44CA98AC2C7/image-size/large?v=v2&px=999 "_15-1752130350317.jpeg")

![_16-1752130350330.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124064i08EF21D6B3425AE5/image-size/large?v=v2&px=999 "_16-1752130350330.jpeg")

![_17-1752130350338.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124065iB451EB5C20AC1362/image-size/large?v=v2&px=999 "_17-1752130350338.jpeg")

打印质量诊断报告

操作方法：

打印“打印质量诊断报告”，检查是否需要清洁或校准打印头。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，触摸菜单。

3 滚动至实用程序，然后触摸工具。

4 触摸报告，然后触摸状态报告。

5 触摸打印质量诊断报告，然后触摸打印。

随即打印“打印质量诊断报告”。

![_18-1752130350359.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124066iEDC48EAFAB39C43B/image-size/large?v=v2&px=999 "_18-1752130350359.png")

打印Wi-Fi网络测试结果报告

操作方法：

打印“Wi-Fi 网络测试结果报告”，找到网络设置，如网络状态和打印机 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，触摸菜单。

3 滚动至实用程序，然后触摸工具。

4 触摸报告，然后触摸状态报告。

5 触摸 Wi-Fi 网络测试结果报告，然后触摸打印。

随即打印“Wi-Fi 网络测试结果报告”。

![_19-1752130350367.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124067i1167ECB293D6161E/image-size/large?v=v2&px=999 "_19-1752130350367.jpeg")

打印网络访问测试报告

操作方法：

打印“网络访问测试报告”，查看打印机状态、DNS 设置及 IP 地址。

1 确保将纸张放入进纸盘中，然后开启打印机。

2 在打印机控制面板主屏幕中，触摸菜单。

3 滚动至实用程序，然后触摸工具。

4 触摸报告，然后触摸状态报告。

5 触摸网络访问测试报告，然后触摸打印。

随即打印“网络访问测试报告”。

![_20-1752130350378.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124068i2E35AFBD49997493/image-size/large?v=v2&px=999 "_20-1752130350378.jpeg")

# ✅【使用指南】OfficeJet Pro 8120&8130 控制面板功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-kong-zhi-mian-ban-gong-neng/ta-p/1351780](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-OfficeJet-Pro-8120-amp-8130-kong-zhi-mian-ban-gong-neng/ta-p/1351780)*

OfficeJet Pro 8120&8130 控制面板功能

倾斜控制面板

倾斜控制面板更便于查看。推动控制面板的上部使其向上倾斜，推动下部使其向下倾斜。

![_0-1752130138145.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124045i6D7E14B3FDE8F293/image-size/medium?v=v2&px=400 "_0-1752130138145.png")

控制面板显示屏

![_1-1752130138151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124043iCFFBAB705F2363DC/image-size/medium?v=v2&px=400 "_1-1752130138151.png")![_2-1752130138157.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124044iC04C2A135E568DF3/image-size/medium?v=v2&px=400 "_2-1752130138157.png")

功能按钮

![_3-1752130138162.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124046i73F1C6E85875710E/image-size/medium?v=v2&px=400 "_3-1752130138162.png")![_4-1752130138167.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124047i1641F4A42F809822/image-size/medium?v=v2&px=400 "_4-1752130138167.png")

# ✅【使用指南】Laser MFP 323sdn 如何使用有线网络连接安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-shi-yong-you-xian-wang-luo-lian-jie-an-zhuang-qu-dong/ta-p/1351774](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-shi-yong-you-xian-wang-luo-lian-jie-an-zhuang-qu-dong/ta-p/1351774)*

Laser MFP 323sdn 如何使用有线网络连接安装驱动

**操作方法：**

1 打开惠普官网【[WWW.HP.COM】](http://WWW.HP.COM】)

2 点击【支持】-【软件和驱动程序】

![_0-1752129979799.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124029iAD82F2D0F36A2839/image-size/medium?v=v2&px=400 "_0-1752129979799.jpeg")

3 选择【打印机】

![_1-1752129979811.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124028i0271C05B4141B6E4/image-size/medium?v=v2&px=400 "_1-1752129979811.jpeg")

4 搜索打印机型号

![_2-1752129979814.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124030iF073E1F83CBCF2A2/image-size/medium?v=v2&px=400 "_2-1752129979814.jpeg")

5 确认系统版本，点击下载

![_3-1752129979825.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124032iE745B18930D9B6F1/image-size/medium?v=v2&px=400 "_3-1752129979825.jpeg")

6 打开驱动

![_4-1752129979826.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124031iDB163D6453D2E4E3/image-size/medium?v=v2&px=400 "_4-1752129979826.jpeg")

7 勾选协议，点击【下一步】

![_5-1752129979845.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124033i634DDF4BC23B023E/image-size/medium?v=v2&px=400 "_5-1752129979845.jpeg")

8 选择对应连接方式（以网络连接为例）

![_6-1752129979852.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124034iAEBDB71CF25EF59F/image-size/medium?v=v2&px=400 "_6-1752129979852.jpeg")

9 点击【是，我将设置打印机的网络】

![_7-1752129979860.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124035i98C01DE1F94CD4AC/image-size/medium?v=v2&px=400 "_7-1752129979860.jpeg")

10 按提示连接对应电缆

![_8-1752129979868.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124036i59266A2AE2C9CD31/image-size/medium?v=v2&px=400 "_8-1752129979868.jpeg")

11 搜索到打印机，点击【下一步】

![_9-1752129979877.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124037iE8F2DC0B99BD2776/image-size/medium?v=v2&px=400 "_9-1752129979877.jpeg")

12 选择安装的驱动和软件（默认前三个即可）

![_10-1752129979884.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124039i66A7C6D267CB9FC8/image-size/medium?v=v2&px=400 "_10-1752129979884.jpeg")![_11-1752129979892.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124038i3E031CC510277AE9/image-size/medium?v=v2&px=400 "_11-1752129979892.jpeg")

13 可勾选测试页和监视器，点击完成

![_12-1752129979900.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124041i048D4650FDF41C86/image-size/medium?v=v2&px=400 "_12-1752129979900.jpeg")

14 监视器效果和测试页样张如下图所示

![_13-1752129979907.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124040i27BA0EE836F0F9D1/image-size/medium?v=v2&px=400 "_13-1752129979907.jpeg")![_14-1752129979945.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124042iD619C73AF07FA392/image-size/medium?v=v2&px=400 "_14-1752129979945.jpeg")

# ✅【使用指南】Laser MFP 323sdn 如何复印文件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-fu-yin-wen-jian/ta-p/1351756](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-fu-yin-wen-jian/ta-p/1351756)*

Laser MFP 323sdn 如何复印文件

**操作方法：**

1.机器在就绪状态下显示准备复印，右下角是复印的份数，按左右按键可以更改复印份数

![_0-1752129740412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124026i970804BFC8C5FFFC/image-size/medium?v=v2&px=400 "_0-1752129740412.png")

2. 如果需要自定义包括缩小/放大、暗度和原件等在内的复印设置，请按下菜单键进入复印功能进行设置

![_1-1752129740431.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124025i7C2AA01CA9BD6EAD/image-size/medium?v=v2&px=400 "_1-1752129740431.png")

3.纸张在玻璃板中放入左上角标志部位

![_2-1752129740449.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124024iB12808845201844A/image-size/medium?v=v2&px=400 "_2-1752129740449.png")

4.按下开始键开始复印，等待复印完成

# ✅【使用指南】Laser MFP 323sdn 如何复印身份证

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-fu-yin-shen-fen-zheng/ta-p/1351751](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323sdn-ru-he-fu-yin-shen-fen-zheng/ta-p/1351751)*

Laser MFP 323sdn 如何复印身份证

**操作方法：**

* 在打印机面板按下ID复印的按键

![_0-1752129558566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124020i943F0F3259697218/image-size/medium?v=v2&px=400 "_0-1752129558566.png")

2打印机面板会提示放入文档正面再按开始

![_1-1752129558598.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124019i7C642D1C6CEE99A8/image-size/medium?v=v2&px=400 "_1-1752129558598.png")

3此时ID卡正面朝下放入玻璃板的前半部分的中央

![_2-1752129558620.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124018i7EBDB381B68635D6/image-size/medium?v=v2&px=400 "_2-1752129558620.png")

4按下开始，机器开始扫描ID卡正面

![_3-1752129558663.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124023iB550643CA0AC86B9/image-size/medium?v=v2&px=400 "_3-1752129558663.png")

5正面扫描好之后面板会提示放入文档背面再按开始

![_4-1752129558683.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124021i427B1BC0C4D102D1/image-size/medium?v=v2&px=400 "_4-1752129558683.png")

6此时ID卡反面朝下放入玻璃板的前半部分的中央

![_5-1752129558713.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124022iD64F930C44C779B6/image-size/medium?v=v2&px=400 "_5-1752129558713.png")

7按下开始后机器开始扫描反面，扫描好后开始复印，等待复印结束

# ✅【使用指南】Laser MFP 323 指示灯闪烁

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323-zhi-shi-deng-shan-shuo/ta-p/1351743](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323-zhi-shi-deng-shan-shuo/ta-p/1351743)*

Laser MFP 323 指示灯闪烁

**控制面板按钮和指示灯**

![_0-1752129217465.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124011i3D3CE55EA6E8528E/image-size/medium?v=v2&px=400 "_0-1752129217465.png")

|  |  |  |
| --- | --- | --- |
| 数字 | 按钮/灯 | 描述 |
| 1 | 电源/唤醒 | 打开或关闭电源，或从省电模式中唤醒打印机。要关闭打印机，请按住此按钮 3 秒以上。 |
| 2 | 身份证复印件 | 在纸张的单面复印身份证的两面。 |
| 3 | 状态 LED 指示灯 | 指示打印机的状态。 |
| 4 | 返回 | 返回到上部菜单级别。 |
| 5 | 显示屏 | 显示当前状态并在作期间显示提示。 |
| 6 | 左/右箭头 | 滚动浏览可用选项并增加或减少值。 |
| 7 | OK按钮 | 确认选择。 |
| 8 | 菜单 | 打开 Menu（菜单）模式并滚动浏览可用菜单。 |
| 9 | 开始 | 启动作业。 |
| 10 | 停止/清除 | 取消操作。 |

状态LED指示灯

**状态****LED指示灯熄灭**

打印机脱机或处于省电模式。

![_1-1752129217466.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124009iCB659DD531C0EAC4/image-size/medium?v=v2&px=400 "_1-1752129217466.png")

**状态****LED为绿色并闪烁**

当背光灯闪烁时，打印机正在从计算机接收数据或正在进行打印作业。

![_2-1752129217467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124010i95316468AD4FF207/image-size/medium?v=v2&px=400 "_2-1752129217467.png")

**状态****LED为绿色并亮起**

打印机已联机并可供使用。

![_3-1752129217467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124013i2050E46EF38E3F4C/image-size/medium?v=v2&px=400 "_3-1752129217467.png")

**状态****LED为橙色并亮起**

发生卡纸。

![_4-1752129217468.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124012i1E4FD5DE8596E302/image-size/medium?v=v2&px=400 "_4-1752129217468.png")

清除卡纸。

**状态****LED为红色并闪烁**

打印机遇到轻微错误或碳粉盒已达到其预计的碳粉盒寿命。

![_5-1752129217468.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124015i9DE4CE88BC45D438/image-size/medium?v=v2&px=400 "_5-1752129217468.png")

如果打印恢复，则错误已解决，您无需执行任何操作。

如果这种情况仍然存在，则碳粉盒几乎已达到其预计的碳粉盒寿命。重新摇匀碳粉。如果打印质量不可接受，请更换碳粉盒。

**状态****LED为红色并亮起**

可能已发生以下情况之一：

|  |  |
| --- | --- |
| 故障原因 | 操作方法 |
| 进纸盒中没有纸张。 | 检查纸张并将其装入进纸盘。 |
| 碳粉盒几乎已达到其预计的墨粉盒寿命。 | 检查打印质量。如果打印质量不可接受，请重新摇匀碳粉。如果打印质量仍然不可接受，请更换碳粉盒。 |
| 成像装置几乎达到了其预计的使用寿命。 | 当成像单元达到其预计使用寿命时，打印将停止。更换成像单元。 |
| 打印机遇到重大错误。 | 重新启动打印机。如果问题仍然存在，请联系HP客户支持。 |

电源LED指示灯

**电源****LED指示灯呈蓝色和熄灭**

打印机处于就绪模式或已关闭电源。

![_6-1752129217469.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124016i6580DD816DDE178B/image-size/medium?v=v2&px=400 "_6-1752129217469.png")

打开打印机。

**电源****LED指示灯呈蓝色亮起**

打印机处于省电模式。

![_7-1752129217470.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/124017iD995F2C585D4B9C2/image-size/medium?v=v2&px=400 "_7-1752129217470.png")

# ✅【使用指南】Laser MFP 323 首次设置打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323-shou-ci-she-zhi-da-yin-ji/ta-p/1351688](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-323-shou-ci-she-zhi-da-yin-ji/ta-p/1351688)*

Laser MFP 323 首次设置打印机

要首次设置打印机，请从包装盒中取出打印机，装入纸张，连接电源线。

一、从包装盒中取出打印机

从包装箱中取出打印机，然后去除所有胶带、贴纸和包装材料。

* 从包装盒中取出打印机，然后取出打印机外部的所有胶带和包装材料。

![_0-1752112921538.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123979i2A0343D6211C8974/image-size/medium?v=v2&px=400 "_0-1752112921538.png")

* 从扫描仪玻璃板上取下保护垫。

![_1-1752112921546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123978iD9BD63519BEA90D1/image-size/medium?v=v2&px=400 "_1-1752112921546.png")

* 打开前盖，然后取下封垫、标签和纸张。

![_2-1752112921553.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123980i349D26B59EFB7331/image-size/medium?v=v2&px=400 "_2-1752112921553.png")![_3-1752112921555.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123981iA5F0239EBF2BD694/image-size/medium?v=v2&px=400 "_3-1752112921555.png")

二、安装墨粉盒

从打印机中取出墨粉盒，取下标签和保护盖，然后重新安装墨粉盒。

* 从打印机中取出碳粉盒。

![_4-1752112921560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123983i8705571A2C31C4DF/image-size/medium?v=v2&px=400 "_4-1752112921560.png")

* 取下标签和保护盖。

![_5-1752112921566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123982iA5EA403B1F923D09/image-size/medium?v=v2&px=400 "_5-1752112921566.png")

* 抓住墨粉盒的两侧，然后轻轻地左右摇动墨粉盒以分散墨粉。

![_6-1752112921570.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123984i14985C8269FE7B13/image-size/medium?v=v2&px=400 "_6-1752112921570.png")

* 重新安装墨粉盒。

![_7-1752112921577.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123985i34AD4C8C76D815D6/image-size/medium?v=v2&px=400 "_7-1752112921577.png")

* 合上前盖。

![_8-1752112921587.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123986i2B228ED3E86D9C31/image-size/medium?v=v2&px=400 "_8-1752112921587.png")

三、装入纸张

将一叠普通白纸装入纸盒。

* 打开纸盒。

![_9-1752112921595.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123987i9045DE3C34DBD9CC/image-size/medium?v=v2&px=400 "_9-1752112921595.png")

* 用双手握住纸叠，将纸叠弯曲成 U 形，向相反方向弯曲纸叠以松开卡住的纸张，

然后在平坦的表面上敲击纸叠的底部边缘，使叠纸叠四面均匀。

![_10-1752112921600.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123988i29E0C3DCF34D02E0/image-size/medium?v=v2&px=400 "_10-1752112921600.png")

* 滑出纸张导板，然后装入一叠纸张。

![_11-1752112921606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123989iD65E0CC538BAC458/image-size/medium?v=v2&px=400 "_11-1752112921606.png")![_12-1752112921609.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123990i460CA3B26C586AA2/image-size/medium?v=v2&px=400 "_12-1752112921609.png")

* 滑入纸张导板，直到它们靠在纸叠的边缘。
* 关闭纸盒。

![_13-1752112921612.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123992iE0259EF15D086283/image-size/medium?v=v2&px=400 "_13-1752112921612.png")

四、连接电源线

将打印机连接到电源插座并打开打印机。

1、将电源线插入打印机背面，然后将另一端插入电源插座。

2、按电源按钮。

![_14-1752112921619.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123991i101E034FBF5C3E99/image-size/medium?v=v2&px=400 "_14-1752112921619.png")

# ✅【使用指南】Laser 303&30330 指示灯闪烁

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-303-amp-30330-zhi-shi-deng-shan-shuo/ta-p/1351671](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-303-amp-30330-zhi-shi-deng-shan-shuo/ta-p/1351671)*

Laser 303&30330 指示灯闪烁

**控制面板按钮和指示灯**

![_0-1752111953340.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123968i3D915DC3637F2E5F/image-size/medium?v=v2&px=400 "_0-1752111953340.png")

|  |  |  |
| --- | --- | --- |
| **数字** | **按钮****/灯** | **描述** |
| 1 | 碳粉LED | 指示碳粉的状态。 |
| 2 | 配置表 | 打印演示页和网络配置报告。 |
| 3 | 取消 | 随时停止作或执行其他功能：取消当前作业。 |
| 4 | 电源/唤醒 | 打开或关闭电源，或从省电模式唤醒打印机。 |
| 5 | 状态LED指示灯 | 指示打印机的状态。 |

状态LED指示灯

**状态****LED指示灯熄灭**

打印机脱机或处于省电模式。

![_1-1752111953342.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123967iFD8BA70278A4FC9E/image-size/medium?v=v2&px=400 "_1-1752111953342.png")

**状态****LED为绿色并闪烁**

打印机正在从计算机接收数据或正在进行打印作业。

![_2-1752111953343.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123966i0CC53EEACB62A1DC/image-size/medium?v=v2&px=400 "_2-1752111953343.png")

**状态****LED为绿色并亮起**

打印机已联机并可供使用。

![_3-1752111953343.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123971iE8159960BC25B06E/image-size/medium?v=v2&px=400 "_3-1752111953343.png")

启动打印作业。

**状态****LED为红色并闪烁**

打印机遇到小错误。

![_4-1752111953344.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123970iC4B12CD10302E7D5/image-size/medium?v=v2&px=400 "_4-1752111953344.png")

问题解决后，打印将继续。

**状态****LED为红色并亮起**

可能已发生以下情况之一：

![_5-1752111953344.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123969i4BA54C593683A6E7/image-size/medium?v=v2&px=400 "_5-1752111953344.png")

|  |  |
| --- | --- |
| **故障原因** | **操作方法** |
| 前盖打开或未正确关闭。 | 检查并合上前盖。 |
| 进纸盒中没有纸张。 | 检查纸张并将其装入进纸盘。 |
| 成像装置几乎达到了其预计的使用寿命。 | 当成像单元达到其预计使用寿命时，打印将停止。更换成像单元。 |
| 打印机遇到重大错误。 | 重新启动打印机。如果问题仍然存在，请联系HP客户支持。 |

**状态****LED为橙色并闪烁**

固件升级正在进行中。

![_6-1752111953345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123974iB9B1EECC88368BB8/image-size/medium?v=v2&px=400 "_6-1752111953345.png")

**状态****LED为橙色并亮起**

发生卡纸。

![_7-1752111953345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123972iD1EDD96EE24958B7/image-size/medium?v=v2&px=400 "_7-1752111953345.png")

清除卡纸。

碳粉LED

**碳粉指示灯为橙色并熄灭**

碳粉盒处于正常容量。

![_8-1752111953346.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123973i4A41E010B886781F/image-size/medium?v=v2&px=400 "_8-1752111953346.png")

**碳粉指示灯为橙色并闪烁****/亮起**

碳粉盒几乎已达到其预计的碳粉盒寿命。

![_9-1752111953346.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123975i0D04C511AC9EFA00/image-size/medium?v=v2&px=400 "_9-1752111953346.png")

重新摇匀碳粉。如果打印质量不可接受，请更换碳粉盒。

电源LED指示灯

**电源****LED指示灯为蓝色且熄灭**

打印机处于就绪模式或已关闭电源。

![_10-1752111953347.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123977i23799552766D9384/image-size/medium?v=v2&px=400 "_10-1752111953347.png")

打开打印机。

**电源****LED指示灯呈蓝色亮起**

打印机处于省电模式。

![_11-1752111953348.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123976i9B3615DD2C1A07BB/image-size/medium?v=v2&px=400 "_11-1752111953348.png")

# ✅【使用指南】Laser 303&30330 首次设置打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-303-amp-30330-shou-ci-she-zhi-da-yin-ji/ta-p/1351655](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-303-amp-30330-shou-ci-she-zhi-da-yin-ji/ta-p/1351655)*

Laser 303&30330 首次设置打印机

要首次设置打印机，请从包装盒中取出打印机，装入纸张，连接电源线。

一、从包装盒中取出打印机

从包装箱中取出打印机，然后去除所有胶带、贴纸和包装材料。

1、从包装盒中取出打印机，然后取出打印机外部的所有胶带和包装材料。

![_0-1752111192956.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123950i293314BE014952FA/image-size/large?v=v2&px=999 "_0-1752111192956.png")

2、打开前盖。

![_1-1752111192960.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123951iD368A46592584830/image-size/large?v=v2&px=999 "_1-1752111192960.png")

3、取下垫子、标签和床单。

![_2-1752111192964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123952iB85303512444FC89/image-size/large?v=v2&px=999 "_2-1752111192964.png")![_3-1752111192964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123953i6849CA99DA1A815D/image-size/medium?v=v2&px=400 "_3-1752111192964.png")

二、安装墨粉盒

从打印机中取出墨粉盒，取下标签和保护盖，然后重新安装墨粉盒。

* 从打印机中取出碳粉盒。

![_4-1752111192966.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123955i9171748205B030AC/image-size/large?v=v2&px=999 "_4-1752111192966.png")

* 取下标签和保护盖。

![_5-1752111192968.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123954i47ED5A7A255BCC0B/image-size/large?v=v2&px=999 "_5-1752111192968.png")

* 抓住墨粉盒的两侧，然后轻轻地左右摇动墨粉盒以分散墨粉。

![_6-1752111192970.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123956i21FA8318C1A16AA7/image-size/large?v=v2&px=999 "_6-1752111192970.png")

* 重新安装墨粉盒。

![_7-1752111192973.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123958iD6FF2AE9E3E72C8E/image-size/large?v=v2&px=999 "_7-1752111192973.png")

* 合上前盖。

![_8-1752111192975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123957i52D5FC8627680ED5/image-size/large?v=v2&px=999 "_8-1752111192975.png")

三、装入纸张

将一叠普通白纸装入纸盒。

* 打开纸盒。

![_9-1752111192976.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123959i7936E2BB08659930/image-size/large?v=v2&px=999 "_9-1752111192976.png")

* 用双手握住纸叠，将纸叠弯曲成 U 形，向相反方向弯曲纸叠以松开卡住的

纸张，然后在平坦的表面上敲击纸叠的底部边缘，使叠纸叠四面均匀。

![_10-1752111192978.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123961iCCAB8E00C83F399B/image-size/large?v=v2&px=999 "_10-1752111192978.png")

* 滑出纸张导板，然后装入一叠纸张。

![_11-1752111192979.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123960iB0AEA36116437CEF/image-size/large?v=v2&px=999 "_11-1752111192979.png")![_12-1752111192980.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123962iDD4F67C25FADC6F3/image-size/large?v=v2&px=999 "_12-1752111192980.png")

4、滑入纸张导板，直到它们靠在纸叠的边缘。

5、关闭纸盒。

![_13-1752111192981.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123964iD86876A7847A9864/image-size/large?v=v2&px=999 "_13-1752111192981.png")

四、连接电源线

将打印机连接到电源插座并打开打印机。

1、将电源线插入打印机背面，然后将另一端插入电源插座。

2、按电源按钮。

![_14-1752111192982.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/123963i2E923AB59DA6EC45/image-size/large?v=v2&px=999 "_14-1752111192982.png")

# ✅【使用指南】Mac如何使用打印机扫描

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-shi-yong-da-yin-ji-sao-miao/ta-p/1347800](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-shi-yong-da-yin-ji-sao-miao/ta-p/1347800)*

Mac如何使用打印机扫描

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

使用打印机扫描的多种方式

**操作方法：**

将打印机开机，和电脑保持连接状态，且安装过打印机驱动。

分为三种扫描方式：

* HP Scan扫描
* 图像设备扫描
* HP Smart扫描

**HP Scan** **扫描方式**

1.电脑桌面点击左下角Finder。

2.点击应用程序

![_1-1749636196097.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122940iF1DFD9FE9AB69383/image-size/medium?v=v2&px=400 "_1-1749636196097.png")

3.点击HP Easy Scan，或在HP文件夹中点击。

![_2-1749636196115.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122941i34636F2AF6A31452/image-size/medium?v=v2&px=400 "_2-1749636196115.png")

4.点击右上角“扫描”

![_3-1749636196129.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122939i3AF5EBC9D7ACCE57/image-size/medium?v=v2&px=400 "_3-1749636196129.png")

5.提示“正在扫描”

![_4-1749636196137.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122942i73C73F7CDBD3501A/image-size/medium?v=v2&px=400 "_4-1749636196137.png")

6.扫描完毕左侧会出现扫描预览

如果无多页扫描任务，点击“完成”

![_5-1749636196163.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122943i3C1BA269D2DB7C94/image-size/medium?v=v2&px=400 "_5-1749636196163.png")

7.点击右下角“发送”—文件夹。

![_6-1749636196239.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122944iF45392E2FBDD165F/image-size/medium?v=v2&px=400 "_6-1749636196239.png")

8.可以自定义保存的名称、位置、格式

![_7-1749636196283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122945i8A867B7A321D6450/image-size/medium?v=v2&px=400 "_7-1749636196283.png")

9.设置完毕，点击“保存”

![_8-1749636196326.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122946i32905023FE454177/image-size/medium?v=v2&px=400 "_8-1749636196326.png")

**图像捕捉扫描方式**

1.电脑桌面，点击左下角“启动台”。

2.找到“图像设备”点击打开。

![_10-1749636196809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122947i128B03D76F3AE673/image-size/medium?v=v2&px=400 "_10-1749636196809.png")

3.会自动识别打印机，可以自定义保存文件位置，和扫描区域大小。

![_11-1749636196816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122948i4325A2009F06B121/image-size/medium?v=v2&px=400 "_11-1749636196816.png")

4.如需自定义其他设置，点击“显示详细信息”。

![_12-1749636196824.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122949iD02CA638287BA8FF/image-size/medium?v=v2&px=400 "_12-1749636196824.png")

5.可以修改颜色、分辨率、角度等

![_13-1749636196855.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122950i942E6566893503A5/image-size/medium?v=v2&px=400 "_13-1749636196855.png")

6.此种方式，需要手动框选保存图像区域。

![_14-1749636196885.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122952i42F3F3D81DD46ED9/image-size/medium?v=v2&px=400 "_14-1749636196885.png")

7.框选完毕，点击右下角“扫描”，弹出扫描结果。

![_15-1749636196916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122953i7828F8FD848706FB/image-size/medium?v=v2&px=400 "_15-1749636196916.png")![_16-1749636196942.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122951iFF00FFA01C282433/image-size/medium?v=v2&px=400 "_16-1749636196942.png")

8.保存扫描文件如下。

![_17-1749636196961.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122954iC0796719B39843FA/image-size/medium?v=v2&px=400 "_17-1749636196961.png")

**HP Smart****扫描方式**

需要下载安装好HP Smart，并完成打印机添加。

1. 电脑桌面，点击左下角“启动台”。

![_18-1749636197037.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122956iE56359B9781259E8/image-size/medium?v=v2&px=400 "_18-1749636197037.png")

2.找到HP Smart并打开。

![_19-1749636197060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122955i7BC73ACC42EE38FB/image-size/medium?v=v2&px=400 "_19-1749636197060.png")

3.需要打印状态为“准备就绪”，点击“打印机扫描”。

![_20-1749636197067.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122957i2765E145A2AE4D38/image-size/medium?v=v2&px=400 "_20-1749636197067.png")

4. 打开后软件会自定显示扫描预览界面，点击右下角“扫描”

![_21-1749636197074.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122958iCD49E12F6452EE4F/image-size/medium?v=v2&px=400 "_21-1749636197074.png")

5.如需扫描多页文件，可以继续点击扫描，无额外扫描任务，点击左上角“保存”。

![_22-1749636197086.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122959iDC1A62E3D5E7DAF0/image-size/medium?v=v2&px=400 "_22-1749636197086.png")

6.保存界面可以自定义文件名称、类型、大小，点击继续。

![_23-1749636197097.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122960i8B2E8F9A71D04EC0/image-size/medium?v=v2&px=400 "_23-1749636197097.png")

7.自定义保存位置后，点击“存储”。

![_24-1749636197107.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122961i52DACE1382B2111A/image-size/medium?v=v2&px=400 "_24-1749636197107.png")

8.提示“您的文件已保存”，点击确定。

![_25-1749636197140.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122962i88D31007E9B4DEAF/image-size/medium?v=v2&px=400 "_25-1749636197140.png")

9. 对应位置即可找到扫描文件。

![_26-1749636197173.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122963i1374D42E261E290E/image-size/medium?v=v2&px=400 "_26-1749636197173.png")

# ✅【使用指南】Mac如何设置纸张尺寸、布局等打印参数

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-she-zhi-zhi-zhang-chi-cun-bu-ju-deng-da-yin-can-shu/ta-p/1347774](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-she-zhi-zhi-zhang-chi-cun-bu-ju-deng-da-yin-can-shu/ta-p/1347774)*

Mac如何设置纸张尺寸、布局等打印参数

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

如何设置纸张尺寸、布局等打印参数

**操****作****方法：**

将打印机开机，和电脑保持连接状态，且安装好打印机驱动或完成打印机添加。

1.打开文件，点击左上角文件—打印。

![_0-1749635911254.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122925i7CAB9B5693817690/image-size/medium?v=v2&px=400 "_0-1749635911254.png")

2.出现打印设置界面，左侧为打印预览，红框内可以设置份数、打印页数和灰度打印。

![_1-1749635911265.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122923iE3C861C8563A98FE/image-size/medium?v=v2&px=400 "_1-1749635911265.png")

3.在“介质和质量”一栏中，可以设置纸张类型和打印质量。

![_2-1749635911279.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122924iD072641C7B586592/image-size/medium?v=v2&px=400 "_2-1749635911279.png")![_3-1749635911290.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122926i760DC5F71083040A/image-size/medium?v=v2&px=400 "_3-1749635911290.png")

4. 在“布局”一栏中，可以设置每张页数、布局方向、边框等。

![_4-1749635911302.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122927i410783A6D9316944/image-size/medium?v=v2&px=400 "_4-1749635911302.png")![_5-1749635911314.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122928iDAC0F0F288EE17A0/image-size/medium?v=v2&px=400 "_5-1749635911314.png")![_6-1749635911327.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122930i5226F78BBA37A44A/image-size/medium?v=v2&px=400 "_6-1749635911327.png")

5.在“纸张处理”一栏中，可以开启逐张打印、纸张顺序、和缩放适应纸张。

![_7-1749635911338.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122929iE4F10BD49E6961FD/image-size/medium?v=v2&px=400 "_7-1749635911338.png")![_8-1749635911350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122931i8345A32D0EF5675E/image-size/medium?v=v2&px=400 "_8-1749635911350.png")

开启适应缩放后，可以设置目标纸张大小或开启仅缩小。

![_9-1749635911361.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122932i939D052EFC2D6C7F/image-size/medium?v=v2&px=400 "_9-1749635911361.png")![_10-1749635911387.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122934iB88C903DF19700AE/image-size/medium?v=v2&px=400 "_10-1749635911387.png")

6.在“水印”一栏中，可以开启水印。

![_11-1749635911398.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122933iDB6A8B2A6BCA52C3/image-size/medium?v=v2&px=400 "_11-1749635911398.png")

支持自定义水印内容，方向和水印文字字体、

![_12-1749635911440.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122937i7116A5C19FBCC688/image-size/medium?v=v2&px=400 "_12-1749635911440.png")

7.在“打印机信息”一栏中，可以查看打印机名称、耗材余量等信息。

![_13-1749635911452.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122935i3CA561878C08B90A/image-size/medium?v=v2&px=400 "_13-1749635911452.png")

点击“更多信息”，会自动跳转到打印机EWS的耗材状态界面，进行自定义设置。

![_14-1749635911463.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122936i2A6B5C0FF943DDBC/image-size/medium?v=v2&px=400 "_14-1749635911463.png")![_15-1749635911478.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122938i29E8824FFBC3A294/image-size/medium?v=v2&px=400 "_15-1749635911478.png")

# ✅【使用指南】Mac如何设置灰度打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-she-zhi-hui-du-da-yin/ta-p/1347757](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-she-zhi-hui-du-da-yin/ta-p/1347757)*

Mac如何设置灰度打印

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

设置灰度打印

**操作****方法：**

将打印机开机，和电脑保持连接状态，且安装好打印机驱动或完成打印机添加。

**文件设置灰度打印**

1.打开需要打印的文件，点击左上角“文件”—打印

![_0-1749635600125.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122919iA91F5A003962D7DB/image-size/medium?v=v2&px=400 "_0-1749635600125.png")

2.点击按钮，关闭彩色打印。

![_1-1749635600139.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122917i65CA37210A665B8E/image-size/medium?v=v2&px=400 "_1-1749635600139.png")

3.左侧预览界面会变成黑白，灰度设置成功，点击右下角“打印”按钮即可。

![_2-1749635600150.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122918i2EB46C59E22B7FC8/image-size/medium?v=v2&px=400 "_2-1749635600150.png")

**图片设置灰度打印**

1.打开需要打印的图片，点击左上角“文件”—打印

![_3-1749635600199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122922iCE6A13AA4F696A32/image-size/medium?v=v2&px=400 "_3-1749635600199.png")

2. 点击按钮，关闭彩色打印。

![_4-1749635600230.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122921iB9A3196C53B1E1A3/image-size/medium?v=v2&px=400 "_4-1749635600230.png")

3.左侧预览界面会变成黑白，灰度设置成功，点击右下角“打印”按钮即可。

![_5-1749635600252.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122920i144CF1C02EAE0C69/image-size/medium?v=v2&px=400 "_5-1749635600252.png")

# ✅【使用指南】Laser MFP 1136w 如何修改复印设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-xiu-gai-fu-yin-she-zhi/ta-p/1347739](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-xiu-gai-fu-yin-she-zhi/ta-p/1347739)*

Laser MFP 1136w 如何修改复印设置

**操作方法：**

1将需要复印的稿件有字面朝下放在玻璃板上

![_0-1749628662474.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122909i02CB50719133A11B/image-size/medium?v=v2&px=400 "_0-1749628662474.png")

2在打印机待机状态下按下菜单按钮（···）

![_1-1749628662488.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122910iBE53351F7ABDC8EF/image-size/medium?v=v2&px=400 "_1-1749628662488.png")

3在菜单内可以看到有**复印功能**和**复印设置**的选项，选项内能修改原件尺寸、份数、缩小/放大、暗度、原件类型、自动分页，假如只需要**单次**使用对应的功能进入复印功能设置，假如需要固定对应的复印功能则进入复印设置的更改默认设置内设定。

![_2-1749628662504.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122911i73DF1B39778C0FEF/image-size/medium?v=v2&px=400 "_2-1749628662504.png")![_3-1749628662522.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122912iB6E3DF58CD7AD04B/image-size/medium?v=v2&px=400 "_3-1749628662522.png")

# ✅【使用指南】Laser MFP 1136w 如何修改WSD扫描设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-xiu-gaiWSD-sao-miao-she-zhi/ta-p/1347734](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-xiu-gaiWSD-sao-miao-she-zhi/ta-p/1347734)*

Laser MFP 1136w 如何修改WSD扫描设置

**操作方法：**

1 **Windows****系统的WSD功能**使用的是Windows系统（仅支持WIN7及以上系统）自带的软件 **Windows****传真和扫描**，设置参数也需要在 Windows系统中的扫描配置文件中修改 。

**注**：此功能仅限网络连接且电脑安装完整版驱动程序才可使用

![_0-1749628500489.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122903i0ED7D9C3463DB10C/image-size/large?v=v2&px=999 "_0-1749628500489.png")

2 以Windows传真和扫描 为例，在 **开始菜单**中找到此软件打开，如找不到可以 直接 搜索WFS 查找，也可以键盘同时 **按Windows键+R键**打开运行窗口 再 输入WFS回车也可以打开此软件。

![_1-1749628500506.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122904i2858CA4790F6DB65/image-size/medium?v=v2&px=400 "_1-1749628500506.png")![_2-1749628500507.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122902iD4B5F727095FE1D0/image-size/medium?v=v2&px=400 "_2-1749628500507.png")

3 打开Windows传真和扫描，左下角点击 **扫描选项**。

![_3-1749628500516.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122906iF4F9330F1ECD587B/image-size/medium?v=v2&px=400 "_3-1749628500516.png")

4点击 **工具菜单**中的 **扫描设置**。

![_4-1749628500542.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122907i5F717A3BC499F39A/image-size/medium?v=v2&px=400 "_4-1749628500542.png")

5打开扫描配置文件菜单，在 **扫描仪列表**中找到 对应的 打印机后选中，然后 **点击编辑**按钮 。

![_5-1749628500544.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122905i4298B8940FECA8D6/image-size/medium?v=v2&px=400 "_5-1749628500544.png")

6打开 **扫描配置文件编辑界面**，可以设置扫描参数，此类机器没有 **自动进纸器**所以来源只能选择 **平板**，在下面可以设置**颜色格式**、**文件类型**，**分辨率**，**亮度**，**对比度**，设置完成后点击 **右下角保存配置文件**将修改后的设置保存

![_6-1749628500548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122908i74EABB6CE29AACDD/image-size/medium?v=v2&px=400 "_6-1749628500548.png")

# ✅【使用指南】Laser MFP 1136w 面板点击WSD扫描提示不可用、搜不到计算机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-mian-ban-dian-jiWSD-sao-miao-ti-shi-bu-ke-yong-sou-bu-dao-ji-suan-ji/ta-p/1347726](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-mian-ban-dian-jiWSD-sao-miao-ti-shi-bu-ke-yong-sou-bu-dao-ji-suan-ji/ta-p/1347726)*

Laser MFP 1136w 面板点击WSD扫描提示不可用、搜不到计算机

**故障现象：**

屏幕点击扫描到WSD提示不可用

![_0-1749628212216.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122885i2784E0005F5E0364/image-size/medium?v=v2&px=400 "_0-1749628212216.png")

**操作方法：**

**注：扫描WSD仅适用于网络连接**

**步骤一：确认网络连接正常**

1在打印机开机状态按**菜单——Network——Network 配置——是**，打印打印机**网络配置页**

![_1-1749628212227.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122886iA9E1C4FED756F001/image-size/medium?v=v2&px=400 "_1-1749628212227.png")

2之后打印机就会自动打印出**网络配置页**，查看中间的打印机**IP地址**。如果**IP为0**说明无线**未连接**，请将打印机连接无线网络，之前已无线连接网络

![_2-1749628212242.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122887iC37162AF9E0F3B79/image-size/large?v=v2&px=999 "_2-1749628212242.png")

3在电脑中打开浏览器，在**网址栏输入IP**地址后回车尝试访问打印机**EWS界面**。 可以正常访问说明网络通讯正常；如**无法访问**，请确认打印机和电脑连接**同一路由器**。尝试重连或设置、重启路由器解决网络通讯问题。

![_3-1749628212245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122888iA6FC4D175B016E37/image-size/medium?v=v2&px=400 "_3-1749628212245.png")

**步骤二：重新添加打印机驱动**

1打开**控制面板**

![_4-1749628212279.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122890i72DC09E30E666E37/image-size/medium?v=v2&px=400 "_4-1749628212279.jpeg")

2点击**查看设备和打印机**

![_5-1749628212284.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122889iE9E3D0C26DDC215D/image-size/medium?v=v2&px=400 "_5-1749628212284.png")

3打开**设备和打印机**界面以后，点击**左上角**的**添加打印机**。

![_6-1749628212287.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122891i9600911680A138A2/image-size/medium?v=v2&px=400 "_6-1749628212287.png")

4选择**我所需的打印机未列出**。

![_7-1749628212290.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122893i551DF2590A7C7BBF/image-size/medium?v=v2&px=400 "_7-1749628212290.png")

5选择**使用IP地址或主机名添加打印机**，然后点击**下一步**。

![_8-1749628212292.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122892i11510DEA50C9387A/image-size/medium?v=v2&px=400 "_8-1749628212292.png")

6设备类型选择**Web服务设备**，**IP地址**输入刚刚网络配置页上的IP地址点击**下一步**等待添加完成。

![_9-1749628212294.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122894i5F3E4259B2B163E4/image-size/medium?v=v2&px=400 "_9-1749628212294.png")

7添加完成后会出现**打印机名称，**一般无需更改直接点击**下一步**。

![_10-1749628212296.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122895i09D91E7FE574F8B3/image-size/medium?v=v2&px=400 "_10-1749628212296.png")

8出现**打印机共享**，根据需要选择一般选择**不共享这台打印机**即可，选择后点击**下一步。**

![_11-1749628212297.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122896i282A3AD96BA100EC/image-size/medium?v=v2&px=400 "_11-1749628212297.png")

9添加完成后，可以打印测试页。点**完成，**打印出测试页。

![_12-1749628212299.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122897i1A5EB72206176993/image-size/medium?v=v2&px=400 "_12-1749628212299.png")

10把打印测试页放到打印机的扫描玻璃平台上，要扫描的文字朝下面放。

![_13-1749628212313.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122898iCA285463916B3E5B/image-size/medium?v=v2&px=400 "_13-1749628212313.jpeg")

11屏幕点击扫描，**准备扫描扫描到WSD -WSD PC列表-正在扫描-正在传送**。

![_14-1749628212336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122899i221C4C1380E46AF9/image-size/medium?v=v2&px=400 "_14-1749628212336.png")

12同时计算机上显示正在扫描的文件，完成WSD扫描。

![_15-1749628212347.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122901iA76C6A0F1AFF0E45/image-size/medium?v=v2&px=400 "_15-1749628212347.png")

13在扫描界面能看到要扫描的文档，点击后能看到预览文档。

![_16-1749628212356.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122900i37051BEB2AA092BD/image-size/medium?v=v2&px=400 "_16-1749628212356.png")

# ✅【使用指南】Laser MFP 115nw 无线连接显示脱机解决方法

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-115nw-wu-xian-lian-jie-xian-shi-tuo-ji-jie-jue-fang-fa/ta-p/1347707](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-115nw-wu-xian-lian-jie-xian-shi-tuo-ji-jie-jue-fang-fa/ta-p/1347707)*

Laser MFP 115nw 无线连接显示脱机解决方法

本文以Laser MFP 115nw为例，同样适用于111nw/115w/116w/117w型号打印机

操作方式以供参考，请以您实际界面为准

**操作方法：**

**一、检查网络连接状态**

首先检查打印机无线指示灯是否为常亮状态，**如闪烁请先配置打印机无线**

![_0-1749627608257.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122871i3D9AB4F104DBD81B/image-size/medium?v=v2&px=400 "_0-1749627608257.png")

在打印机面板，依次进入【系统设置】-【报告】，找到【Network配置】按OK打印出，查看打印机IP地址

![_1-1749627690308.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122872iD79246437F546A99/image-size/large?v=v2&px=999 "_1-1749627690308.png")

确保电脑和打印机在同一网络内，浏览器网址栏输入打印机IP地址进入，测试能否访问打印机后台界面，**如不能，请确认网络状态，或重新配置网络后测试**

![_2-1749627704247.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122873i7E5FBE9CFFDEB97F/image-size/medium?v=v2&px=400 "_2-1749627704247.png")

**如可以进入，请按步骤继续操作**

**二、添加打印机IP端口**

电脑搜索【控制面板】打开，点击【查看设备和打印机】

![_3-1749627719440.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122874i2A663BAA8212C703/image-size/medium?v=v2&px=400 "_3-1749627719440.png")

右键打印机图标，点击【打印机属性】

![_4-1749627733953.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122875iC628D44C2C335A85/image-size/medium?v=v2&px=400 "_4-1749627733953.png")

点击【端口】可以看到当前勾选为WSD端口，点击【添加端口】

![_5-1749627803954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122876iA3BFEDEFBCE4BCA9/image-size/medium?v=v2&px=400 "_5-1749627803954.png")

选择【Standard TCP/IP Port】，点击【新端口】

![_6-1749627820116.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122877i0AE8C13A4597FBE4/image-size/medium?v=v2&px=400 "_6-1749627820116.png")

下一步

![_7-1749627844793.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122878i84DE4D641AA9935E/image-size/medium?v=v2&px=400 "_7-1749627844793.png")

输入报告中的打印机IP地址，下一步

![_8-1749627855144.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122879i78050DC6E69A99E3/image-size/medium?v=v2&px=400 "_8-1749627855144.png")

点击【完成】-【关闭】

![_9-1749627869665.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122880i9AAD912A0D025478/image-size/medium?v=v2&px=400 "_9-1749627869665.png")![_10-1749627902199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122881iD5E561E897F17AD3/image-size/medium?v=v2&px=400 "_10-1749627902199.png")

点击【应用】，此时打印机IP的端口，对应的打印机名称也已生效，点击【确定】

![_11-1749627914809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122882i84A6BA532337D87C/image-size/medium?v=v2&px=400 "_11-1749627914809.png")

**三、打印测试**

此时打印机图标恢复，再次打印的任务状态也恢复正常

![_12-1749627932443.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122883iA31EBA9ED96BA63A/image-size/medium?v=v2&px=400 "_12-1749627932443.png")

如提示【已暂停】或【脱机使用打印机】，可在队列窗口点击左上角【打印机】，取消对应勾选即可

![_13-1749627943390.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122884i19B4E88B025F7F9D/image-size/medium?v=v2&px=400 "_13-1749627943390.png")

# ✅【使用指南】Laser MFP 115nw 打印机后台设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-115nw-da-yin-ji-hou-tai-she-zhi/ta-p/1347674](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-115nw-da-yin-ji-hou-tai-she-zhi/ta-p/1347674)*

Laser MFP 115nw 打印机后台设置

本文以HP Laser MFP 115nw为例，同样适用于111nw/115w/116w/117w打印机

**操作方法：**

**查看打印机无线直连密码&PIN码**

通过打印机面板的【菜单键】【方向键】【OK键】，依次进入【系统设置】-【报告】，找到【Network配置】按OK打印出

![_5-1749627138532.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122846i85500F2EA6EB3208/image-size/medium?v=v2&px=400 "_5-1749627138532.png")

**进入打印机后台页面**

通过报告无线直连密码，电脑连接至打印机无线直连网络

**提示无Internet为正常情况，请保持连接**

![_6-1749627163720.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122847i41406CD137C3954C/image-size/medium?v=v2&px=400 "_6-1749627163720.png")

打开浏览器，网址栏输入【192.168.223.1】按回车

![_7-1749627176656.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122848iB5831BB429DE5404/image-size/medium?v=v2&px=400 "_7-1749627176656.png")

安全提示点击【高级】-【继续访问】

![_8-1749627187720.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122849iF6EA891614FC8B1D/image-size/medium?v=v2&px=400 "_8-1749627187720.png")

点击右上角【登录】账号为【admin】，密码为报告的【PIN码】

![_9-1749627200540.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122850i8BBA22A09BB48B5E/image-size/medium?v=v2&px=400 "_9-1749627200540.png")![_10-1749627209864.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122851iA653A686ADB6EFEB/image-size/medium?v=v2&px=400 "_10-1749627209864.png")

点击【设置】-【机器设置】

![_11-1749627222139.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122852iE67BCDD8B69D67BB/image-size/medium?v=v2&px=400 "_11-1749627222139.png")

【系统】-【设置】中可以调节节能时间、自动关机时间、耗材管理等

![_12-1749627232180.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122853i2FDC978C2C70F3C3/image-size/medium?v=v2&px=400 "_12-1749627232180.png")

【系统】-【图像管理】中可以调节机器打印浓度

![_13-1749627244862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122854i15D341F0C49F2510/image-size/medium?v=v2&px=400 "_13-1749627244862.png")

【打印机】-【布局】&【复印】中可以调整打印边距、复印缩放、明暗度等

![_14-1749627263208.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122855i0D0528E3D6BEBDCF/image-size/medium?v=v2&px=400 "_14-1749627263208.png")

以上设置都会修改打印机的默认设置，后续使用都会以修改后的配置为准了

# ✅【使用指南】HP Laser MFP 116w 如何恢复网络默认设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1347623](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1347623)*

HP Laser MFP 116w 如何恢复网络默认设置

**操作方法：**

1点击菜单键后按右键找到Network点击OK键

![_0-1749626476086.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122805i7BD2CB8E65886FE3/image-size/large?v=v2&px=999 "_0-1749626476086.png")![_1-1749626476100.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122806i4CA3EC34307F5ED0/image-size/large?v=v2&px=999 "_1-1749626476100.png")

2按右键找到Wi-Fi点击OK键

![_2-1749626476112.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122807i7404F082D54DB86E/image-size/large?v=v2&px=999 "_2-1749626476112.png")

3按右键找到清除设置点击OK键

![_3-1749626476129.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122810iE69D9ECBA3F7FA4C/image-size/large?v=v2&px=999 "_3-1749626476129.png")

4点击OK键

![_4-1749626476143.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122809iBFBAAE80417D273C/image-size/large?v=v2&px=999 "_4-1749626476143.png")

5打印机开始恢复网络默认设置，网络默认设置恢复完成需要重启打印机

![_5-1749626476176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122808i7D572222EC2D22AC/image-size/large?v=v2&px=999 "_5-1749626476176.png")

6控制面板Wi-Fi指示灯呈蓝色闪烁状态

# ✅【使用指南】HP Laser MFP 116w 如何查找打印机Wi

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiWi-Fi-Direct-mi-ma/ta-p/1347614](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiWi-Fi-Direct-mi-ma/ta-p/1347614)*

HP Laser MFP 116w 如何查找打印机Wi-Fi Direct密码

**操作方法：**

1面板点击菜单键进入设置菜单，点击方向键找到Network点击OK键，点击方向键找到Network配置，按OK键打印Network配置报告页

![_0-1749625089785.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122801i42FB000B3D4A2FAF/image-size/large?v=v2&px=999 "_0-1749625089785.png")![_1-1749625089796.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122802iB7DFB44E91CE1CE5/image-size/large?v=v2&px=999 "_1-1749625089796.png")![_2-1749625089808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122803i8BE952915BEC69F0/image-size/large?v=v2&px=999 "_2-1749625089808.png")

2在Network配置页中找到WiFi Direct名称及密码

![_3-1749625089832.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122804i24B726C8741714B0/image-size/large?v=v2&px=999 "_3-1749625089832.png")

# ✅【使用指南】HP Laser MFP 116w 如何查找打印机IP地址

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiIP-de-zhi/ta-p/1347609](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiIP-de-zhi/ta-p/1347609)*

HP Laser MFP 116w 如何查找打印机IP地址

**操作方法：**

1面板点击菜单键进入设置菜单，点击方向键找到Network点击OK键，点击方向键找到Network配置，按OK键打印Network配置报告页

![_0-1749624845490.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122797iF7DC4D08A430BBFB/image-size/large?v=v2&px=999 "_0-1749624845490.png")![_1-1749624845510.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122798i2F08526CE2EE24B8/image-size/large?v=v2&px=999 "_1-1749624845510.png")![_2-1749624845524.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122799i11D294EEB8A9A267/image-size/large?v=v2&px=999 "_2-1749624845524.png")

2在Network配置页中找到IP地址

![_3-1749624845548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122800iC23E9C3F643304EA/image-size/large?v=v2&px=999 "_3-1749624845548.png")

# ✅【使用指南】HP Laser 102w 如何恢复网络默认设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1347604](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-hui-fu-wang-luo-mo-ren-she-zhi/ta-p/1347604)*

HP Laser 102w 如何恢复网络默认设置

**操作方法：**

1. 按住控制面板上的**无线按钮**约20秒。

![_0-1749624511291.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122795i30C1BB228AB281EC/image-size/medium?v=v2&px=400 "_0-1749624511291.png")

2. 在**注意LED指示灯!**和**电源LED指示灯**同时开始闪烁时，松开**无线按**

**钮**。

![_1-1749624511299.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122796i7A7D069C73C549AF/image-size/medium?v=v2&px=400 "_1-1749624511299.png")

# ✅【使用指南】HP Laser 102w 如何查找打印机Wi

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-cha-zhao-da-yin-jiWi-Fi-Direct-mi-ma/ta-p/1347601](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-cha-zhao-da-yin-jiWi-Fi-Direct-mi-ma/ta-p/1347601)*

HP Laser 102w 如何查找打印机Wi-Fi Direct密码

**操作方法：**

1在打印机面板按住**恢复/取消**键约10秒钟，直至电源键闪烁为止，然后松开，机器会打印出配置页和网络配置页

![_0-1749624270005.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122793iDB1AF0B8A8A36AD3/image-size/medium?v=v2&px=400 "_0-1749624270005.png")

2在网络配置页中找到WiFi Direct名称及密码

![_1-1749624270029.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122794i06ACB609B6D19B7E/image-size/large?v=v2&px=999 "_1-1749624270029.png")

# ✅【使用指南】HP Laser 102w 如何查找打印机EWS登录密码（PIN码）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-cha-zhao-da-yin-jiEWS-deng-lu-mi-ma-PIN-ma/ta-p/1347591](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-102w-ru-he-cha-zhao-da-yin-jiEWS-deng-lu-mi-ma-PIN-ma/ta-p/1347591)*

HP Laser 102w 如何查找打印机EWS登录密码（PIN码）

**使用场景：**

进入打印机**EWS设置界面**，请点击**右上角登录**选项，会弹出登录提示。

![_0-1749624056628.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122789iB74AF8F8DBC0F1AA/image-size/medium?v=v2&px=400 "_0-1749624056628.png")

默认账户ID：**admin**，密码请在打印的network配置上查找**8位数字的**PIN Number，点击登录。

![_1-1749624056630.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122790i47F4D32EF41BE67A/image-size/medium?v=v2&px=400 "_1-1749624056630.png")

**操作方法：**

1 打印**网络配置页**：按住**恢复/取消**按钮约10秒钟，直至电源LED慢速闪烁为止，然后松开。

![_2-1749624056641.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122791i08D81A84559CED83/image-size/medium?v=v2&px=400 "_2-1749624056641.png")

2 查看确认Network配置页中的8位数字的**PIN Number**。

![_3-1749624056661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122792i3BFCF848A0E1CCA2/image-size/large?v=v2&px=999 "_3-1749624056661.png")

# ✅【使用指南】DJ2386 如何校准墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-xiao-zhun-mo-he/ta-p/1347581](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-xiao-zhun-mo-he/ta-p/1347581)*

DJ2386 如何校准墨盒

**操作步骤：**

1首先请确保电脑已经安装有打印机驱动程序，点击桌面的DJ 2300图标或在开始菜单找到HP文件夹内的DJ 2300 series选项。

![_0-1749623793579.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122782iABC86334FD6111AC/image-size/medium?v=v2&px=400 "_0-1749623793579.png")

2打开打印机助手后在打印菜单中找到维护打印机并打开。

![_1-1749623793586.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122780iAF525D66AF83F54D/image-size/medium?v=v2&px=400 "_1-1749623793586.png")

3打开后在设备服务中可以找到校准墨盒选项，双击字母A图标。

![_2-1749623793592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122781i857140F7EB7DBE3A/image-size/medium?v=v2&px=400 "_2-1749623793592.png")

4出现校准页面，请先选择打印校准页面后点击下一步。

![_3-1749623793600.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122785iDDE6B84B7849371E/image-size/medium?v=v2&px=400 "_3-1749623793600.png")

5出现正在打印校准页提示，等待打印机打印完成出现扫描校准页提示，请不要直接点击扫描，先按照页面提示放置校准页。

![_4-1749623793606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122783i861F405AE990506C/image-size/medium?v=v2&px=400 "_4-1749623793606.png")![_5-1749623793613.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122784iDF2ED8DC0A2C65D3/image-size/medium?v=v2&px=400 "_5-1749623793613.png")

6将打印好的校准页放在玻璃面板上，请注意贴着右下角、字面朝下放置（参考校准页示例图）。

![_6-1749623793654.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122788i0A28A96C4A237F77/image-size/medium?v=v2&px=400 "_6-1749623793654.png")

7将校准页放置完成后在电脑上点击扫描来完成校准过程。

![_7-1749623793661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122786i2972E04701344179/image-size/medium?v=v2&px=400 "_7-1749623793661.png")

8等待提示校准完成，点击确定关闭窗口，校准操作完成，可以从玻璃面板取出校准页。校准墨盒有助于保证打印机可以维持最佳的打印质量。

![_8-1749623793667.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122787iABB4800714712CC4/image-size/medium?v=v2&px=400 "_8-1749623793667.png")

# ✅【使用指南】DJ2386 如何清洁墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-qing-jie-mo-he/ta-p/1347567](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-qing-jie-mo-he/ta-p/1347567)*

DJ2386 如何清洁墨盒

**操作步骤：**

1首先请确保电脑已经安装有打印机驱动程序，点击桌面的DJ 2300图标或在开始菜单找到HP文件夹内的DJ 2300 series选项。

![_0-1749623558043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122775iDB5329E12DD468B2/image-size/medium?v=v2&px=400 "_0-1749623558043.png")

2打开打印机助手后在打印菜单中找到维护打印机并打开。

![_1-1749623558070.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122774iBD9CE470A163A7F3/image-size/medium?v=v2&px=400 "_1-1749623558070.png")

3打开后在设备服务中可以找到清洁墨盒选项，双击字母A图标。

![_2-1749623558076.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122773iFD6658158DB4132D/image-size/medium?v=v2&px=400 "_2-1749623558076.png")

4出现正在清洁的提示，等待清洁完成打印机会自动打印一张打印质量诊断页

![_3-1749623558081.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122776i1FAF64F536288F14/image-size/medium?v=v2&px=400 "_3-1749623558081.png")![_4-1749623558089.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122777i151D4FF8DCD210DC/image-size/medium?v=v2&px=400 "_4-1749623558089.png")

5根据打印质量诊断页上的文字说明以及各个颜色显示状态来判断打印质量是否正常。

如果此页面正常，可以尝试打印其它文档进行确认；如果打印质量依旧有问题如缺行、缺色，请继续以下操作。

![_5-1749623558094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122778i47707268CCF7F774/image-size/medium?v=v2&px=400 "_5-1749623558094.png")

6清洁完成后电脑端会有清洁完成提示。如果打印质量正常点击完成即可；如果依旧有问题请尝试第二层清洁，进行深层次清洁。

![_6-1749623558101.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122779i126732CC77B2BFFC/image-size/medium?v=v2&px=400 "_6-1749623558101.png")

请注意清洁墨盒是是会消耗一定墨水的，一般来说不建议尝试超过两次以上的清洁操作以免墨水消耗太多。如果深层次清洁依旧无法解决打印质量问题，请根据打印质量诊断页判断有问题的颜色是彩色还是黑色来确认是哪个墨盒的问题，然后尝试更换新墨盒来解决质量问题。

# ✅【使用指南】DJ2386 如何安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-an-zhuang-qu-dong/ta-p/1347553](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2386-ru-he-an-zhuang-qu-dong/ta-p/1347553)*

DJ2386 如何安装驱动

**操作方法**：

1打开任意浏览器，在网址栏输入hp.com后回车进入页面，在网页右上角找到支持—软件与驱动程序，选择打印机。

![_0-1749623281499.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122753i309A566F99B4245E/image-size/medium?v=v2&px=400 "_0-1749623281499.png")

1-1打印机驱动同样可以在微信关注公众号“惠普服务”，在惠自助中找到驱动下载，选择未注册产品，产品类型选择打印机后输入打印机型号搜索打印机驱动。

![_1-1749623281545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122754i15C0E7B1E4796EF3/image-size/medium?v=v2&px=400 "_1-1749623281545.png")

2输入打印机名称，点击提交。

![_2-1749623281550.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122752i177AF3AD5CEEC689/image-size/medium?v=v2&px=400 "_2-1749623281550.png")

3进入驱动下载页面，点击软件—实用程序中驱动软件的下载按钮。

![_3-1749623281554.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122756iC39CE8EE1CD948D9/image-size/medium?v=v2&px=400 "_3-1749623281554.png")

4下载完成后双击运行驱动文件。

![_4-1749623281555.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122755i3E0BB05AF1C99E57/image-size/medium?v=v2&px=400 "_4-1749623281555.png")

5 双击运行安装…

![_5-1749623281561.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122757i4DA5DE97853631F1/image-size/medium?v=v2&px=400 "_5-1749623281561.png")

6 请等待加载打印机设置…

![_6-1749623281569.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122758i062F578149B5D94E/image-size/medium?v=v2&px=400 "_6-1749623281569.png")

7点击接受所有选项。

![_7-1749623281580.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122760i7DF719E658F24FD7/image-size/medium?v=v2&px=400 "_7-1749623281580.png")

8连接USB 线，点击继续按钮。

![_8-1749623281591.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122759iC9EC2CF087ECC46D/image-size/medium?v=v2&px=400 "_8-1749623281591.png")

9找到打印机，点击继续。

![_9-1749623281601.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122762iAC360F342BDE46E5/image-size/medium?v=v2&px=400 "_9-1749623281601.png")

10选择完整的软件和驱动程序，点击继续，等待安装。

![_10-1749623281618.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122763i6A99633CDED267E9/image-size/medium?v=v2&px=400 "_10-1749623281618.png")![_11-1749623281624.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122761i51458D433B290D69/image-size/medium?v=v2&px=400 "_11-1749623281624.png")

11勾选我已查看并接受安装协议和设置，点击接受按钮。

![_12-1749623281650.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122765i370EBFC6FC0AD3B5/image-size/medium?v=v2&px=400 "_12-1749623281650.png")

12点击不，谢谢。

![_13-1749623281679.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122766i67BDF5ECF2805C3A/image-size/medium?v=v2&px=400 "_13-1749623281679.png")![_14-1749623281701.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122764i20360C1E508BE18C/image-size/medium?v=v2&px=400 "_14-1749623281701.png")

13等待安装。

![_15-1749623281706.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122768iA82253BF39A8FE34/image-size/medium?v=v2&px=400 "_15-1749623281706.png")

14等待安装。

![_16-1749623281708.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122767i31BE373CDE0A7A26/image-size/medium?v=v2&px=400 "_16-1749623281708.png")

15 出现墨盒保护功能设置，如没有特别需要请选择禁用墨盒保护，点击下一步。

![_17-1749623281715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122769i9BC422A3CD04E722/image-size/medium?v=v2&px=400 "_17-1749623281715.png")

16出现设备信息填写，按提示填写后点击下一步（图中为示例填写）。

![_18-1749623281718.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122771i2CEA40CAEA5350DE/image-size/medium?v=v2&px=400 "_18-1749623281718.png")

17提示设置完成，点击完成关闭窗口即可。如出现网页弹窗提示注册，按需要选择是否注册，如无需要直接关闭网页即可。

![_19-1749623281722.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122770i84E8E0031C23DA4D/image-size/medium?v=v2&px=400 "_19-1749623281722.png")

# ✅【使用指南】DJ1280系列 如何清洁墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ1280xi-lie-ru-he-qing-jie-mo-he/ta-p/1347527](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ1280xi-lie-ru-he-qing-jie-mo-he/ta-p/1347527)*

DJ1280系列 如何清洁墨盒

**操作方法：**

1 打开HP Smart，点击打印机的图标

![_0-1749622505334.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122749iEA3D58F718DF346D/image-size/large?v=v2&px=999 "_0-1749622505334.png")

2 找到【打印质量工具】中的【清洁打印头】

![_1-1749622505341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122750i6CB7DAB21A9E4F28/image-size/large?v=v2&px=999 "_1-1749622505341.png")

3 会打印出一个出纸张

![_2-1749622505349.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122751i61C3043476DA0E03/image-size/large?v=v2&px=999 "_2-1749622505349.jpeg")

# ✅【使用指南】DJ1280系列 如何更换墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ1280xi-lie-ru-he-geng-huan-mo-he/ta-p/1347518](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ1280xi-lie-ru-he-geng-huan-mo-he/ta-p/1347518)*

DJ1280系列 如何更换墨盒

**操作方法：**

1 确定电源已开启。

2 取出墨盒。

A 打开墨盒检修盖，等待墨盒托架移至打印机的中间。

![_0-1749622117552.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122742i1924DBE9DD63E48D/image-size/medium?v=v2&px=400 "_0-1749622117552.png")

B 向下压以释放墨盒，然后将其从插槽中取出。

![_1-1749622117555.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122743i5150492E4DDF8F92/image-size/medium?v=v2&px=400 "_1-1749622117555.png")

3 插入新的墨盒。

A 从包装中取出墨盒。

![_2-1749622117556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122744iA31FE9A7EF32271C/image-size/medium?v=v2&px=400 "_2-1749622117556.png")

B 使用拉片撕下塑料带。

![_3-1749622117558.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122745i74B3F8947E1306D7/image-size/medium?v=v2&px=400 "_3-1749622117558.png")

**注：**请勿触碰墨盒上的电子触点。

C 将墨盒滑入槽内，直至卡入到位。

![_4-1749622117560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122746iBA9D9D8ABF932648/image-size/medium?v=v2&px=400 "_4-1749622117560.png")

D 合上墨盒检修盖。

![_5-1749622117562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122747iDE4A9F4F58528BD3/image-size/medium?v=v2&px=400 "_5-1749622117562.png")

**注：**安装上新墨盒后，HP 打印机软件会提示您在打印文档时对齐墨盒。

# ✅【使用指南】Color LaserJet Pro MFP 3388 如何恢复出厂默认设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Color-LaserJet-Pro-MFP-3388-ru-he-hui-fu-chu-chang-mo-ren-she-zhi/ta-p/1347509](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Color-LaserJet-Pro-MFP-3388-ru-he-hui-fu-chu-chang-mo-ren-she-zhi/ta-p/1347509)*

Color LaserJet Pro MFP 3388 如何恢复出厂默认设置

本文以Color LaserJet Pro MFP 3388fdw产品为例，适用于3388fdw/3388sdw

**操作方法：**

**1** **在打印机触摸屏恢复出厂设置**

1.在机器触摸屏面板中点击**菜单**

![_0-1749621729049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122738i3C1D5B363B196354/image-size/large?v=v2&px=999 "_0-1749621729049.png")

2.点击**工具**

![_1-1749621729077.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122737iCE718A02FD435668/image-size/large?v=v2&px=999 "_1-1749621729077.png")

3.点击**维护**

![_2-1749621729104.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122739iA889DEE91EA8B71C/image-size/large?v=v2&px=999 "_2-1749621729104.png")

4.选择**恢复设置**

![_3-1749621729129.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122740iEA2E99123FEEF612/image-size/large?v=v2&px=999 "_3-1749621729129.png")

5.点击**恢复所有出厂设置**

![_4-1749621729155.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122741i97E3BAE6B62A106F/image-size/large?v=v2&px=999 "_4-1749621729155.png")

# ✅惠普服务公众号：自助服务，温暖在线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/hui-pu-fu-wu-gong-zhong-hao-zi-zhu-fu-wu-wen-nuan-zai-xian/ta-p/1343449](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/hui-pu-fu-wu-gong-zhong-hao-zi-zhu-fu-wu-wen-nuan-zai-xian/ta-p/1343449)*

**惠普服务公众号为用户提供一系列实用的自助功能，旨在让用户更加便捷地获取所需信息、解决各类问题。**

**24 小时智能小惠随时答疑**

![SongShuo_13-1745569696218.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121728iEB638F952C612D6A/image-size/medium?v=v2&px=400 "SongShuo_13-1745569696218.png")

使用产品过程中遇到疑问，无论是电脑运行卡顿、打印机无法打印，还是产品功能不了解，都可向小惠提问。它能迅速给出详细且准确的解答，涵盖常见问题的解决方案、使用教程等

**报修****及进展查询高效便捷**

![sj.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121726iB8FBBDF79C12E64A/image-dimensions/414x336?v=v2 "sj.jpg")

![网点.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121735iD0753B69115BFA3C/image-dimensions/395x287?v=v2 "网点.png")

自助报修：按照提示填写产品型号、故障描述等信息，就能快速完成报修流程。

进度查询：网点接单/测试维修/维修完成/等每个环节的状态清晰呈现。

保修查询：输入序列号即可查询保修起始、截止日期及保修范围等关键信息

售后网点：根据所在位置，精准定位附近的官方服务网点，同时能借助手机地图规划最佳路线，送修设备，及时解决问题。

**驱动下载**

![驱动.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121729iBAF7D048988BB8F7/image-size/medium?v=v2&px=400 "驱动.png")

精准下载：选定产品类型（如电脑、打印机等），自动筛选适配驱动。既可直接进行下载，也可以发送至邮箱备用。

**产品专区深度服务**

![Snipaste_2025-05-03_11-34-34.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121730i1464F331BC651FBA/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-34-34.png")

游戏产品专区：游戏产品专区可享受尊享服务。涵盖游戏画面设置、电脑性能优化、游戏卡顿等常见问题。

![Snipaste_2025-05-03_11-35-06.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121732iB5E83708104BADB2/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-35-06.png")

其他电脑专区：新机解包与优化设置功能，提供从开机、系统初始化到常用软件安装、性能优化的全程指导。

![Snipaste_2025-05-03_11-35-34.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121733i24BFB22906F0EF71/image-size/medium?v=v2&px=400 "Snipaste_2025-05-03_11-35-34.png")

打印机产品专区：专注打印机用户需求，提供多样服务。除驱动下载与安装指导外，还能解决打印常见问题，如字迹模糊、缺纸提示异常等，可按需查找故障解决方案。

**惠普服务公众号的自助功能，如同一位「全能管家」，将产品全生命周期的服务需求整合。从新手入门的驱动安装、新机设置，到日常使用的故障排查、保修查询，每一项功能都致力于让用户体验更高效、更省心。即刻关注「惠普服务」公众号，解锁一站式智能服务。**

![惠普服务公众号QR 1.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121253iC520C31E4FC61099/image-size/medium?v=v2&px=400 "惠普服务公众号QR 1.jpg")

# ✅【使用指南】网络连接方式Win11电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342650](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342650)*

网络连接方式Win11电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746365297967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121534i501ABECE1D6DB1D6/image-size/large?v=v2&px=999 "_0-1746365297967.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746365297970.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121535iFD496F9AA1006ED1/image-size/large?v=v2&px=999 "_1-1746365297970.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746365297976.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121536i3DD4345FAED2AFEC/image-size/large?v=v2&px=999 "_2-1746365297976.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746365297982.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121539i497BE07B515E8F55/image-size/large?v=v2&px=999 "_3-1746365297982.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746365297989.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121538iB2D99C05F577CBA6/image-size/large?v=v2&px=999 "_4-1746365297989.png")

6 下载完成的驱动图标是这样的

![_5-1746365297990.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121537iE3D9D78B2132AA6D/image-size/large?v=v2&px=999 "_5-1746365297990.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_6-1746365298004.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121542i09223B9890150242/image-size/large?v=v2&px=999 "_6-1746365298004.png")

2 这是解压完成的驱动文件夹

![_7-1746365298013.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121540i7F0C86599CB467D1/image-size/large?v=v2&px=999 "_7-1746365298013.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标旁边的搜索框，输入【控制面板】，选择【控制面板】

![_8-1746365298023.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121541i79A77D62DB6F8E04/image-size/large?v=v2&px=999 "_8-1746365298023.png")

2 选择【查看设备和打印机】

![_9-1746365298029.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121544iB8179D0AF5112622/image-size/large?v=v2&px=999 "_9-1746365298029.png")

3 选择【打印机和扫描仪】

![_10-1746365298033.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121545i21CCA45629CE8937/image-size/large?v=v2&px=999 "_10-1746365298033.png")

4 选择【添加设备】

![_11-1746365298036.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121543iDFB99E201B94D061/image-size/large?v=v2&px=999 "_11-1746365298036.png")

5 稍等一会，在出现的界面中选择【手动添加】，一定不要从列表选择任何型号图标

![_12-1746365298040.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121546i37AFFC5FE54C6212/image-size/large?v=v2&px=999 "_12-1746365298040.png")

6 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_13-1746365298043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121547iAEFAC7C25FE8FBB1/image-size/large?v=v2&px=999 "_13-1746365298043.png")

7 选择【创建新端口】，端口类型【Standard TCP/IP Port】，点击【下一步】

![_14-1746365298045.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121548i830F088BEA396B64/image-size/large?v=v2&px=999 "_14-1746365298045.png")

8 输入【打印机现有IP地址】，端口名称会自动生成，点击【下一步】

![_15-1746365298046.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121549i797789D5D4451A5B/image-size/large?v=v2&px=999 "_15-1746365298046.png")

9 点击【从磁盘安装】

![_16-1746365298050.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121550i330178F04183283E/image-size/large?v=v2&px=999 "_16-1746365298050.png")

10 点击【浏览】

![_17-1746365298052.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121551i24DD939779A3039D/image-size/large?v=v2&px=999 "_17-1746365298052.png")

11 浏览到【解压的驱动文件夹】，选择任意【.inf】文件，点击【打开】

![_18-1746365298056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121554iC87A6E55ADDB3473/image-size/large?v=v2&px=999 "_18-1746365298056.png")

12 点击【确定】

![_19-1746365298058.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121552i578C1E6FD37CC6E2/image-size/large?v=v2&px=999 "_19-1746365298058.png")

13 选择【打印机】，点击【下一步】

![_20-1746365298060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121553i56A16918C968238D/image-size/large?v=v2&px=999 "_20-1746365298060.png")

14 点击【下一步】

![_21-1746365298062.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121556iEE2595283078859A/image-size/large?v=v2&px=999 "_21-1746365298062.png")

15 正在安装打印机

![_22-1746365298062.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121555iF3C64FDDD74DA06C/image-size/large?v=v2&px=999 "_22-1746365298062.png")

16 选择【不共享这台打印机】，点击【下一步】

![_23-1746365298065.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121557i538A2C80411F3135/image-size/large?v=v2&px=999 "_23-1746365298065.png")

17 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_24-1746365298067.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121558i8717319C861E2EDA/image-size/large?v=v2&px=999 "_24-1746365298067.png")

# ✅【使用指南】网络连接方式Win10电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342623](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342623)*

网络连接方式Win10电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746363958645.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121510iA5119CE019AAFEF3/image-size/large?v=v2&px=999 "_0-1746363958645.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746363958650.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121511iA6A45826A4128EBD/image-size/large?v=v2&px=999 "_1-1746363958650.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746363958658.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121512iAF9ACA2F73EAC03B/image-size/large?v=v2&px=999 "_2-1746363958658.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746363958661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121513iB4D72098CDD7A28C/image-size/large?v=v2&px=999 "_3-1746363958661.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746363958665.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121514i46552E89533B9F90/image-size/large?v=v2&px=999 "_4-1746363958665.png")

6 下载完成的驱动图标是这样的

![_5-1746363958673.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121515i0715E87927B8451C/image-size/large?v=v2&px=999 "_5-1746363958673.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_6-1746363958677.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121517iA030A56E4BE9E334/image-size/large?v=v2&px=999 "_6-1746363958677.png")

2 这是解压完成的驱动文件夹

![_7-1746363958694.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121518i87C83C30FFE73AE4/image-size/large?v=v2&px=999 "_7-1746363958694.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，搜索【控制面板】，选择【控制面板】

![_8-1746363958697.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121516i935F26E118277E4C/image-size/large?v=v2&px=999 "_8-1746363958697.png")

2 选择【查看设备和打印机】

![_9-1746363958702.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121521iAD0B11DEB6929C4E/image-size/large?v=v2&px=999 "_9-1746363958702.png")

3 选择【添加打印机】

![_10-1746363958706.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121520i291BEED6574ED122/image-size/large?v=v2&px=999 "_10-1746363958706.png")

4 选择【我所需的打印机未列出】

![_11-1746363958708.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121519i904D06DBD5218AB0/image-size/large?v=v2&px=999 "_11-1746363958708.png")

5 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_12-1746363958711.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121522iA11A8A8EEB9A955B/image-size/large?v=v2&px=999 "_12-1746363958711.png")

6 选择【创建新端口】，端口类型【Standard TCP/IP Port】，点击【下一步】

![_13-1746363958713.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121524i23E8770A091FAC57/image-size/large?v=v2&px=999 "_13-1746363958713.png")

7 输入【打印机现有IP地址】，端口名称会自动生成，点击【下一步】

![_14-1746363958715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121523i544CD0D06D5F85A9/image-size/large?v=v2&px=999 "_14-1746363958715.png")

8 点击【从磁盘安装】

![_15-1746363958719.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121525iEBB5C3A9FA6F2D51/image-size/large?v=v2&px=999 "_15-1746363958719.png")

9 点击【浏览】

![_16-1746363958720.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121526i95E2AF131F53DE2A/image-size/large?v=v2&px=999 "_16-1746363958720.png")

10 浏览到【解压的驱动文件夹】，选择【autorun.inf】，点击【打开】

![_17-1746363958725.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121527i97252EA4AA6ACEBA/image-size/large?v=v2&px=999 "_17-1746363958725.png")

11 点击【确定】

![_18-1746363958727.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121528iF3D1D97FEA6BC932/image-size/large?v=v2&px=999 "_18-1746363958727.png")

12 选择【打印机】，点击【下一步】

![_19-1746363958730.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121529i0E2CF24DC634E2E8/image-size/large?v=v2&px=999 "_19-1746363958730.png")

13 点击【下一步】

![_20-1746363958731.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121530i2DD6BD5D4981D733/image-size/large?v=v2&px=999 "_20-1746363958731.png")

14 正在安装打印机

![_21-1746363958732.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121531i4B1BED1662AD34F6/image-size/large?v=v2&px=999 "_21-1746363958732.png")

15 选择【不共享这台打印机】，点击【下一步】

![_22-1746363958735.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121533i5AD411020BE3FE91/image-size/large?v=v2&px=999 "_22-1746363958735.png")

16 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_23-1746363958737.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121532i821D5A0654074031/image-size/large?v=v2&px=999 "_23-1746363958737.png")

# ✅【使用指南】网络连接方式Win7电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin7dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342596](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin7dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342596)*

网络连接方式Win7电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746363527237.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121487i9CCF609CBCB70F47/image-size/large?v=v2&px=999 "_0-1746363527237.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746363527241.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121488iBFBE15A5DD92DB28/image-size/large?v=v2&px=999 "_1-1746363527241.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746363527249.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121489i024FE73EAB6977FF/image-size/large?v=v2&px=999 "_2-1746363527249.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746363527258.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121492i9950E26F345EA7E9/image-size/large?v=v2&px=999 "_3-1746363527258.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746363527263.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121491i906FEEC512CB507E/image-size/large?v=v2&px=999 "_4-1746363527263.png")

6 下载完成的驱动图标是这样的

![_5-1746363527264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121490i04E7F40FB8AC1D52/image-size/large?v=v2&px=999 "_5-1746363527264.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择 解压到当前文件夹

![_6-1746363527292.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121494i1E8F68C7E734685D/image-size/large?v=v2&px=999 "_6-1746363527292.png")

2 这是解压完成的驱动文件夹

![_7-1746363527321.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121495iD5EFB75DCC451F7D/image-size/large?v=v2&px=999 "_7-1746363527321.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，选择【所有程序】，选择【控制面板】

![_8-1746363527326.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121493i1B5DD31820F79F18/image-size/large?v=v2&px=999 "_8-1746363527326.jpeg")

2 选择【设备和打印机】

![_9-1746363527338.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121496i29D42B453112D60E/image-size/large?v=v2&px=999 "_9-1746363527338.jpeg")

3 选择【添加打印机】

![_10-1746363527343.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121497i078EE334F2345977/image-size/large?v=v2&px=999 "_10-1746363527343.png")

4 选择【添加本地打印机】

![_11-1746363527351.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121498i3F9AE79DBA04BD0A/image-size/large?v=v2&px=999 "_11-1746363527351.png")

5 选择【创建新端口】，端口类型【Standard TCP/IP Port】，点击【下一步】

![_12-1746363527359.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121499i7821441653D6546E/image-size/large?v=v2&px=999 "_12-1746363527359.png")

6 输入【打印机现有IP地址】，端口名称会自动生成，点击【下一步】

![_13-1746363527366.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121500i01EFF26534C0C688/image-size/large?v=v2&px=999 "_13-1746363527366.png")

7 点击【从磁盘安装】

![_14-1746363527376.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121501i75419401F33CF701/image-size/large?v=v2&px=999 "_14-1746363527376.png")

8 点击【浏览】

![_15-1746363527379.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121503i054949C4BB48DEE1/image-size/large?v=v2&px=999 "_15-1746363527379.png")

9 浏览到【解压的驱动文件夹】，选择【autorun.inf】，点击【打开】

![_16-1746363527389.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121504i27C90B63140FEDB8/image-size/large?v=v2&px=999 "_16-1746363527389.png")

10 点击【确定】

![_17-1746363527392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121502iD2B11AAA343A9B7C/image-size/large?v=v2&px=999 "_17-1746363527392.png")

11 选择【打印机】，点击【下一步】

![_18-1746363527400.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121507iDDA108A9F87AE051/image-size/large?v=v2&px=999 "_18-1746363527400.png")

12 点击【下一步】

![_19-1746363527407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121505i87D733AADA947647/image-size/large?v=v2&px=999 "_19-1746363527407.png")

13 正在安装打印机

![_20-1746363527412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121506i0B65AEB8D98504F2/image-size/large?v=v2&px=999 "_20-1746363527412.png")

14 选择【不共享这台打印机】，点击【下一步】

![_21-1746363527420.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121508i60590BE3B6DFB22B/image-size/large?v=v2&px=999 "_21-1746363527420.png")

15 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_22-1746363527429.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121509iE528567A7D9BF91F/image-size/large?v=v2&px=999 "_22-1746363527429.png")

# ✅【使用指南】如何重启Print Spooler

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-zhong-qiPrint-Spooler/ta-p/1342571](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-zhong-qiPrint-Spooler/ta-p/1342571)*

如何重启Print Spooler

**操作方法：**

1.鼠标右键点击桌面上的”此电脑”图标

![_0-1746363316886.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121481i4DEF3A214571277A/image-size/large?v=v2&px=999 "_0-1746363316886.png")

2.选择”管理“

![_1-1746363316934.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121480iD9A7452E9AF62F7B/image-size/large?v=v2&px=999 "_1-1746363316934.png")

3.双击“服务和应用程序”

![_2-1746363316940.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121479i9F643B2EE7C82117/image-size/large?v=v2&px=999 "_2-1746363316940.png")

4“双击服务”

![_3-1746363316947.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121482iC81C369C845C1D3B/image-size/large?v=v2&px=999 "_3-1746363316947.png")

5.在服务中按字母顺序找到P开头的“Print Spooler”

![_4-1746363316961.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121483i4D66A833484D0449/image-size/large?v=v2&px=999 "_4-1746363316961.png")

6.请确认启动类型是否为自动,如果是请单击选中“Print Spooler”

![_5-1746363316976.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121484i1EEACEC70F01B244/image-size/large?v=v2&px=999 "_5-1746363316976.png")

7.点击左上角的重启动

![_6-1746363316992.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121486iE89BA22DA059B3DD/image-size/large?v=v2&px=999 "_6-1746363316992.png")

8.如果不是请双击“Print spooler”将启动类型设置为自动，点击确定，如需重启动，请点击“停止”再点击“启动”。

![_7-1746363316997.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121485iA30BD00DF345612D/image-size/large?v=v2&px=999 "_7-1746363316997.png")

# ✅【使用指南】如何进入EWS页面

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-jin-ruEWS-ye-mian/ta-p/1342558](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-jin-ruEWS-ye-mian/ta-p/1342558)*

如何进入EWS页面

**操作方法：**

1.请在打印机上或者打印网络配置页查看打印机IP

![_0-1746360570773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121476iBA387BDFC1D29FE5/image-size/large?v=v2&px=999 "_0-1746360570773.png")

2.在和打印机连接同一网络的电脑或者手机，打开一个浏览器，在其网址栏输入打印机IP

![_1-1746360570779.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121475i4936A3BB2F5530D9/image-size/large?v=v2&px=999 "_1-1746360570779.png")

3.打开如下图中的打印机EWS页面

![_2-1746360570791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121477i9EDDBF52A7ADC189/image-size/large?v=v2&px=999 "_2-1746360570791.png")

# ✅【使用指南】如何查看是否识别USB打印支持

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-cha-kan-shi-fou-shi-bieUSB-da-yin-zhi-chi/ta-p/1342554](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-cha-kan-shi-fou-shi-bieUSB-da-yin-zhi-chi/ta-p/1342554)*

**如何查看是否识别USB打印支持**

**操作方法：**

1. 检查 USB 连接线与产品是否连接正确，是否使用 USB 原装数据线，是否打印机和电脑直线直连。
2. 依次右击 “ 桌面 ” 上 “ 此电脑”——点击 “ 管理 ”——“设备管理器”。

![_0-1746358003696.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121472i77FE0129768230CE/image-size/large?v=v2&px=999 "_0-1746358003696.png")

3.双击“管理”选项

![_1-1746358003757.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121471i17C080D1D2B2261D/image-size/large?v=v2&px=999 "_1-1746358003757.png")

4.双击“设备管理器”

![_2-1746358003771.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121470i1F77061457EF6BB5/image-size/large?v=v2&px=999 "_2-1746358003771.png")

3. 查看 “ 设备管理器 ” 中 ——“ 通用串行总线控制器 ”

![_3-1746358003786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121473iF582C3B3261CED96/image-size/large?v=v2&px=999 "_3-1746358003786.png")

4. 查看“通用窜行总线控制器”中是否有 “ USB打印支持 ”

![_4-1746358003801.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121474iFDE3BD746ECD37D0/image-size/large?v=v2&px=999 "_4-1746358003801.png")

# ✅【使用指南】喷墨打印机如何使用手机清洁和校准墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-pen-mo-da-yin-ji-ru-he-shi-yong-shou-ji-qing-jie-he-xiao-zhun-mo-he/ta-p/1342548](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-pen-mo-da-yin-ji-ru-he-shi-yong-shou-ji-qing-jie-he-xiao-zhun-mo-he/ta-p/1342548)*

喷墨打印机如何使用手机清洁和校准墨盒

本文中以DeskJet 4825为例，所有操作适用于（DeskJet 4825、4826、4828、4829、4877、DeskJet Plus 6078、6478、DeskJet 2700系列、DeskJet 2600系列、DeskJet 4100系列、Smart Tank 511、518、519、Smart Tank 67X、72X、75X、79X系列产品

**注意：**苹果手机需要在App Store/安卓手机需要在应用商店或应用宝下载HP Smart App

**操作方法：**

1 手机与打印机连接

情况一：如果打印机无线按钮常亮，说明打印机无线已经连接到网络中，手机和打印机只要连接同一个网络即可。

情况二：手机连接打印机Wi-Fi Direct，选择Wi-Fi Direct名称并且输入密码即可。

查看Wi-Fi Direct密码方法：打印机面板上按一下信息按钮，会打印出来一页打印机信息页，通过打印出来的信息页查找Wi-Fi Direct密码。

![_0-1746357794346.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121468iE3CE9FBBA5212612/image-size/large?v=v2&px=999 "_0-1746357794346.png")

2 打印机和手机连接完成后打开HP Smart App，创建并登录账户，点击HP DeskJet 4800 series图标

![_1-1746357794350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121466iDB8F1C65D4789040/image-size/large?v=v2&px=999 "_1-1746357794350.png")

3-1 在工具选项下，点击打印质量工具

![_2-1746357794352.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121467iE107CA871E4650CE/image-size/large?v=v2&px=999 "_2-1746357794352.png")

3-2 在工具选项下，点击校准和维护

![_3-1746357794354.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121469i158D348CA728B55B/image-size/large?v=v2&px=999 "_3-1746357794354.png")

# ✅【使用指南】Win11系统 如何添加IP端口

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-tian-jiaIP-duan-kou/ta-p/1342543](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-tian-jiaIP-duan-kou/ta-p/1342543)*

Win11系统 如何添加IP端口

**操作方法：**

1.点击桌面“控制面板”，或在桌面下面搜索栏里输入“控制面板”

![_0-1746357407004.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121450i6625A4EE22769D62/image-size/large?v=v2&px=999 "_0-1746357407004.jpeg")

2.选择“硬件和声音”下面的“查看设备和打印机”

![_1-1746357407010.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121451i9DF6211740E4319B/image-size/large?v=v2&px=999 "_1-1746357407010.jpeg")

3.点击“显示更多设备”

![_2-1746357407014.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121452iEE93ACC3317F5E4A/image-size/large?v=v2&px=999 "_2-1746357407014.jpeg")

4.点击“更多设备和打印机设置”

![_3-1746357407027.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121455iB8C0A8CE68CED3D6/image-size/large?v=v2&px=999 "_3-1746357407027.png")

5.在“设备和打印机”里右键点击所要查看的打印机图标

![_4-1746357407030.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121453iB77196B7769483A2/image-size/large?v=v2&px=999 "_4-1746357407030.jpeg")

6.点击“打印机属性”五个字

![_5-1746357407035.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121454i02C253F2308C6962/image-size/large?v=v2&px=999 "_5-1746357407035.jpeg")

7.点击“端口”标签

![_6-1746357407038.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121456i74872EE3E7BFD998/image-size/large?v=v2&px=999 "_6-1746357407038.jpeg")

8.下图中勾选的是WSD端口

![_7-1746357407040.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121457i1A9E794BDBC4D76A/image-size/large?v=v2&px=999 "_7-1746357407040.png")

9.如需添加打印机IP端口，请点击“添加端口”

![_8-1746357407042.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121458iC983929655B8FB30/image-size/large?v=v2&px=999 "_8-1746357407042.png")

10.选择“Standard TCP/IP Port”,点击”新端口“

![_9-1746357407043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121459i21C76B19BE4A645F/image-size/large?v=v2&px=999 "_9-1746357407043.png")

11.点击下一页

![_10-1746357407045.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121460i0BCCA6C58A0BD273/image-size/large?v=v2&px=999 "_10-1746357407045.png")

12.在第一行输入打印机IP地址，端口名默认不用填写点击“下一页“

![_11-1746357407047.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121461iEA121FD5D8A8478F/image-size/large?v=v2&px=999 "_11-1746357407047.png")

13.点击完成。

![_12-1746357407048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121462i0C76118F32E25D57/image-size/large?v=v2&px=999 "_12-1746357407048.png")

14.点击“关闭”

![_13-1746357407054.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121464i302EF914031DE158/image-size/large?v=v2&px=999 "_13-1746357407054.png")

15.点击右下角“应用”

![_14-1746357407056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121463i7C273E36634385CF/image-size/large?v=v2&px=999 "_14-1746357407056.png")

16.点击“确定”

![_15-1746357407059.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121465i63EC761835DBCAB3/image-size/large?v=v2&px=999 "_15-1746357407059.png")

# ✅【使用指南】Win11系统 如何查看端口

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-cha-kan-duan-kou/ta-p/1342526](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-cha-kan-duan-kou/ta-p/1342526)*

Win11系统 如何查看端口

**操作方法：**

1.点击桌面“控制面板”，或在桌面下面搜索栏里输入“控制面板”

![_0-1746356551206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121441i141AA86AE9CD0283/image-size/large?v=v2&px=999 "_0-1746356551206.png")

2.选择“硬件和声音”下面的“查看设备和打印机”

![_1-1746356573757.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121442iA840414FDFC548F9/image-size/large?v=v2&px=999 "_1-1746356573757.png")

3.点击“显示更多设备”

![_2-1746356612566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121443iAB9B019C1B821D29/image-size/large?v=v2&px=999 "_2-1746356612566.png")

4.点击“更多设备和打印机设置”

![_3-1746356657392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121444i446DD39089932907/image-size/large?v=v2&px=999 "_3-1746356657392.png")

5. 在“设备和打印机”里右键点击所要查看的打印机图标

![_4-1746356706431.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121446i53624DA7DE17556F/image-size/large?v=v2&px=999 "_4-1746356706431.png")

6.点击“打印机属性”五个字

![_5-1746357174358.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121447i7008F2B80F00DD28/image-size/large?v=v2&px=999 "_5-1746357174358.png")

7.点击“端口”标签

![_6-1746357215203.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121448iE661031944547FE0/image-size/large?v=v2&px=999 "_6-1746357215203.png")

8.可以看到列表中勾选了什么端口，例：此图片中勾选的是USB虚拟打印机端口

![_7-1746357251365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121449i72EBA6073703B23C/image-size/large?v=v2&px=999 "_7-1746357251365.png")

# ✅【使用指南】Win11系统 如何查看打印机正在干什么

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-cha-kan-da-yin-ji-zheng-zai-gan-shen-me/ta-p/1342500](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win11xi-tong-ru-he-cha-kan-da-yin-ji-zheng-zai-gan-shen-me/ta-p/1342500)*

Win11系统 如何查看打印机正在干什么

**操作方法：**

1.点击桌面“控制面板”，或在桌面下面搜索栏里输入“控制面板”

![_0-1746356204609.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121415iD7503B68FC2BF433/image-size/large?v=v2&px=999 "_0-1746356204609.jpeg")

2.选择“硬件和声音”下面的“查看设备和打印机”

![_1-1746356204614.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121416iDC9DF8A047DD0138/image-size/large?v=v2&px=999 "_1-1746356204614.jpeg")

3.点击“显示更多设备”

![_2-1746356204618.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121417i6609064EF6CB4099/image-size/large?v=v2&px=999 "_2-1746356204618.jpeg")

4.点击“更多设备和打印机设置”

![_3-1746356204636.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121420i5425483978D1FB86/image-size/large?v=v2&px=999 "_3-1746356204636.png")

5.在“设备和打印机”里右键点击所要查看的打印机图标

![_4-1746356204639.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121418i988D0128E1E3FAEB/image-size/large?v=v2&px=999 "_4-1746356204639.jpeg")

6.右键点击打印机图标

![_5-1746356204643.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121419iA36A45894AAD461F/image-size/large?v=v2&px=999 "_5-1746356204643.jpeg")

7.选择“查看现在正在打印什么”

![_6-1746356204645.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121422i14E54B195DC74157/image-size/large?v=v2&px=999 "_6-1746356204645.png")

8.点击左上角“打印机”

![_7-1746356204646.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121421i8BE610000A1FC47A/image-size/large?v=v2&px=999 "_7-1746356204646.png")

9.点击取消“暂停打印/脱机使用打印机”前面对勾

![_8-1746356204651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121423i9820BB049861EFB2/image-size/large?v=v2&px=999 "_8-1746356204651.png")

10.点击后对勾消失。

![_9-1746356204652.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121424iE8AE3187294C9440/image-size/large?v=v2&px=999 "_9-1746356204652.png")

# ✅【使用指南】Win10系统 如何添加IP端口

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-tian-jiaIP-duan-kou/ta-p/1342489](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-tian-jiaIP-duan-kou/ta-p/1342489)*

Win10系统 如何添加IP端口

操作方法：

1.在电脑桌面左下角搜索栏，输入“控制面板”

![_0-1746355709286.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121402i58ABA7BD600265F6/image-size/large?v=v2&px=999 "_0-1746355709286.png")

2.可以直接点击“查看设备和打印机”

![_1-1746355709318.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121401i8DBE2C4E6B3C968E/image-size/large?v=v2&px=999 "_1-1746355709318.png")

3.也可以在“控制面板”中“硬件和声音”下点击“查看设备和打印机”

![_2-1746355709323.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121400i8C7266628055E6BE/image-size/large?v=v2&px=999 "_2-1746355709323.png")

4.在“设备和打印机”里右键点击所要查看的打印机图标

![_3-1746355709326.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121404iB98D0819F014A032/image-size/large?v=v2&px=999 "_3-1746355709326.jpeg")

5.点击“打印机属性”五个字

![_4-1746355709331.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121405iE072FDC83D5EF7F0/image-size/large?v=v2&px=999 "_4-1746355709331.jpeg")

6.点击“端口”标签

![_5-1746355709334.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121403i8533B8BFDFABFB2A/image-size/large?v=v2&px=999 "_5-1746355709334.jpeg")

7.下图中勾选的是WSD端口

![_6-1746355709336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121406i7CDE35D8A6C2E4EA/image-size/large?v=v2&px=999 "_6-1746355709336.png")

8.如需添加打印机IP端口，请点击“添加端口”

![_7-1746355709338.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121407i299769863E164921/image-size/large?v=v2&px=999 "_7-1746355709338.png")

9.选择“Standard TCP/IP Port”,点击”新端口“

![_8-1746355709339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121408iB552CBF685BCC5DD/image-size/large?v=v2&px=999 "_8-1746355709339.png")

10.点击下一页

![_9-1746355709341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121409i7E383A34426AF7DF/image-size/large?v=v2&px=999 "_9-1746355709341.png")

11.在第一行输入打印机IP地址，端口名默认不用填写点击“下一页“

![_10-1746355709342.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121410iE4113470657E44E5/image-size/large?v=v2&px=999 "_10-1746355709342.png")

12.点击完成。

![_11-1746355709345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121411i5E947358493CE752/image-size/large?v=v2&px=999 "_11-1746355709345.png")

13.点击“关闭”

![_12-1746355709350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121414i3BD7BB68D28E5307/image-size/large?v=v2&px=999 "_12-1746355709350.png")

14.点击右下角“应用”

![_13-1746355709352.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121412i1023161B55DACF85/image-size/large?v=v2&px=999 "_13-1746355709352.png")

15.点击“确定”

![_14-1746355709355.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121413i3D9F17A5467AC29C/image-size/large?v=v2&px=999 "_14-1746355709355.png")

# ✅【使用指南】Win10系统 如何查看端口

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-cha-kan-duan-kou/ta-p/1342471](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-cha-kan-duan-kou/ta-p/1342471)*

Win10系统 如何查看端口

操作方法：

1.在电脑桌面左下角搜索栏，输入“控制面板”

![_0-1746355171780.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121395i0A46E84BB26F0F35/image-size/large?v=v2&px=999 "_0-1746355171780.png")

2.可以直接点击“查看设备和打印机”

![_1-1746355171812.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121394i512B1B4C948042D7/image-size/large?v=v2&px=999 "_1-1746355171812.png")

3.也可以在“控制面板”中“硬件和声音”下点击“查看设备和打印机”

![_2-1746355171816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121393i2F053C0D2180758C/image-size/large?v=v2&px=999 "_2-1746355171816.png")

4.在“设备和打印机”里右键点击所要查看的打印机图标

![_3-1746355171820.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121396i889314F4ECE887F0/image-size/large?v=v2&px=999 "_3-1746355171820.jpeg")

5.点击“打印机属性”五个字

![_4-1746355171824.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121397i878275000A2BF122/image-size/large?v=v2&px=999 "_4-1746355171824.jpeg")

6.点击“端口”标签

![_5-1746355171827.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121398i2BD592793B46A824/image-size/large?v=v2&px=999 "_5-1746355171827.jpeg")

7.可以看到列表中勾选了什么端口，例：此图片中勾选的是USB虚拟打印机端口

![_6-1746355171830.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121399iEE88A5CE6D536A9B/image-size/large?v=v2&px=999 "_6-1746355171830.jpeg")

# ✅【使用指南】Win10系统 如何查看打印机正在干什么

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-cha-kan-da-yin-ji-zheng-zai-gan-shen-me/ta-p/1342463](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Win10xi-tong-ru-he-cha-kan-da-yin-ji-zheng-zai-gan-shen-me/ta-p/1342463)*

Win10系统 如何查看打印机正在干什么

**操作方法：**

1.在电脑桌面左下角搜索栏，输入“控制面板”

![_0-1746354245470.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121386iE27852284E1B561E/image-size/large?v=v2&px=999 "_0-1746354245470.png")

2.可以直接点击“查看设备和打印机”

![_1-1746354245502.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121385i8E69B99E51042B00/image-size/large?v=v2&px=999 "_1-1746354245502.png")

3.也可以在“控制面板”中“硬件和声音”下点击“查看设备和打印机”

![_2-1746354245507.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121384i1E171D5432BB6004/image-size/large?v=v2&px=999 "_2-1746354245507.png")

4.在“设备和打印机”里右键点击所要查看的打印机图标

![_3-1746354245510.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121387iD8CB97ACE9C8011B/image-size/large?v=v2&px=999 "_3-1746354245510.jpeg")

5.右键点击打印机图标

![_4-1746354245513.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121388i6248C6E4D44B2152/image-size/large?v=v2&px=999 "_4-1746354245513.jpeg")

6.选择“查看现在正在打印什么”

![_5-1746354245517.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121389i96D993E0C5DA5A9E/image-size/large?v=v2&px=999 "_5-1746354245517.png")

7.点击左上角“打印机”

![_6-1746354245518.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121390iD4BD75E19979AFD3/image-size/large?v=v2&px=999 "_6-1746354245518.png")

8.点击取消“暂停打印/脱机使用打印机”前面对勾

![_7-1746354245522.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121392iC7FFCE4137D2B977/image-size/large?v=v2&px=999 "_7-1746354245522.png")

9.点击后对勾消失。

![_8-1746354245524.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121391i96275555077B9C91/image-size/large?v=v2&px=999 "_8-1746354245524.png")

# ✅【使用指南】USB线连接方式Win11电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342453](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342453)*

USB线连接方式Win11电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746353688205.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121358i7BAF7CD1819DC6F2/image-size/large?v=v2&px=999 "_0-1746353688205.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746353688210.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121359iF380C346787483BD/image-size/large?v=v2&px=999 "_1-1746353688210.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746353688229.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121361i7281B298880CD99D/image-size/large?v=v2&px=999 "_2-1746353688229.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746353688256.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121363i530B4C9A8C5E3B70/image-size/large?v=v2&px=999 "_3-1746353688256.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746353688261.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121364iC43451402DFB383F/image-size/large?v=v2&px=999 "_4-1746353688261.png")

6 下载完成的驱动图标是这样的

![_5-1746353688262.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121362i4FA46084543C3C75/image-size/large?v=v2&px=999 "_5-1746353688262.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_6-1746353688276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121367iDF0D5918B66CFC8E/image-size/large?v=v2&px=999 "_6-1746353688276.png")

2 这是解压完成的驱动文件夹

![_7-1746353688283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121365iC666FEEAC385BFCA/image-size/large?v=v2&px=999 "_7-1746353688283.png")

步骤三：手动添加驱动

1 点击电脑左下角 Windows图标旁边的搜索框，输入【控制面板】，选择【控制面板】

![_8-1746353688293.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121366iB979C33AEF24480E/image-size/large?v=v2&px=999 "_8-1746353688293.png")

2 选择【查看设备和打印机】

![_9-1746353688298.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121369iD18646FE6A6D1D58/image-size/large?v=v2&px=999 "_9-1746353688298.png")

3 选择【打印机和扫描仪】

![_10-1746353688303.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121370i6B0CC56E3AB3198F/image-size/large?v=v2&px=999 "_10-1746353688303.png")

4 选择【添加设备】

![_11-1746353688306.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121368iAD51A17BC800D3D2/image-size/large?v=v2&px=999 "_11-1746353688306.png")

5 稍等一会，在出现的界面中选择【手动添加】，一定不要从列表选择任何型号图标

![_12-1746353688309.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121371i670BCCA9F961913D/image-size/large?v=v2&px=999 "_12-1746353688309.png")

6 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_13-1746353688312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121373iF6D9F5C8474FE19E/image-size/large?v=v2&px=999 "_13-1746353688312.png")

7 选择【使用现有的端口：USB00X】

![_14-1746353688314.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121372i5F30196F1F4D7F17/image-size/large?v=v2&px=999 "_14-1746353688314.png")

8 点击【从磁盘安装】

![_15-1746353688318.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121374i43C5050536EEA3ED/image-size/large?v=v2&px=999 "_15-1746353688318.png")

9 点击【浏览】

![_16-1746353688319.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121375i668270C8FF6EC718/image-size/large?v=v2&px=999 "_16-1746353688319.png")

10 浏览到【解压的驱动文件夹】，选择任意【.inf】文件，点击【打开】

![_17-1746353688324.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121376i730AD26947373239/image-size/large?v=v2&px=999 "_17-1746353688324.png")

11 点击【确定】

![_18-1746353688326.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121377i2393D5FC42BC0122/image-size/large?v=v2&px=999 "_18-1746353688326.png")

12 选择【打印机】，点击【下一步】

![_19-1746353688328.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121379i4F071791EB28D424/image-size/large?v=v2&px=999 "_19-1746353688328.png")

13 点击【下一步】

![_20-1746353688330.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121378iE61D4E1884922223/image-size/large?v=v2&px=999 "_20-1746353688330.png")

14 正在安装打印机

![_21-1746353688330.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121380i602DC1D4CD04AC3C/image-size/large?v=v2&px=999 "_21-1746353688330.png")

15 选择【不共享这台打印机】，点击【下一步】

![_22-1746353688333.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121383i40DCBC9CFE1A9387/image-size/large?v=v2&px=999 "_22-1746353688333.png")

16 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_23-1746353688335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121382i6CA4697120A36062/image-size/large?v=v2&px=999 "_23-1746353688335.png")

# ✅【使用指南】USB线连接方式Win10电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342425](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342425)*

USB线连接方式Win10电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746352531300.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121335i0241528A768DB0A7/image-size/large?v=v2&px=999 "_0-1746352531300.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746352531305.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121336i241A850E471BE3CC/image-size/large?v=v2&px=999 "_1-1746352531305.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746352531314.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121337i1128514BCDCC0398/image-size/large?v=v2&px=999 "_2-1746352531314.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746352531322.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121338i9280E89959AD8352/image-size/large?v=v2&px=999 "_3-1746352531322.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746352531327.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121339i432EE3D41B04B803/image-size/large?v=v2&px=999 "_4-1746352531327.png")

6 下载完成的驱动图标是这样的

![_5-1746352531335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121340i526E223E18841C66/image-size/large?v=v2&px=999 "_5-1746352531335.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_6-1746352531339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121341i2A22749B3F8F5F0B/image-size/large?v=v2&px=999 "_6-1746352531339.png")

2 这是解压完成的驱动文件夹

![_7-1746352531362.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121343iDC60E256D8D3DEEC/image-size/large?v=v2&px=999 "_7-1746352531362.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，搜索【控制面板】，选择【控制面板】

![_8-1746352531366.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121342iB3733DF5E39351B3/image-size/large?v=v2&px=999 "_8-1746352531366.png")

2 选择【查看设备和打印机】

![_9-1746352531372.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121346iD65F5A023EE5C390/image-size/large?v=v2&px=999 "_9-1746352531372.png")

3 选择【添加打印机】

![_10-1746352531376.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121344iB07B48B3E03FAE9A/image-size/large?v=v2&px=999 "_10-1746352531376.png")

4 选择【我所需的打印机未列出】

![_11-1746352531378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121345i1BF2C89D0AC45FD7/image-size/large?v=v2&px=999 "_11-1746352531378.png")

5 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_12-1746352531382.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121347i020DBF38918D5298/image-size/large?v=v2&px=999 "_12-1746352531382.png")

6 选择【使用现有的端口：USB00X】

![_13-1746352531384.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121348i099F4ED41CF7465F/image-size/large?v=v2&px=999 "_13-1746352531384.png")

7 点击【从磁盘安装】

![_14-1746352531389.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121349i5572AB75FCB9EFAA/image-size/large?v=v2&px=999 "_14-1746352531389.png")

8 点击【浏览】

![_15-1746352531390.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121350iBA94E3D94617FB83/image-size/large?v=v2&px=999 "_15-1746352531390.png")

9 浏览到【解压的驱动文件夹】，选择【autorun.inf】，点击【打开】

![_16-1746352531395.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121351iE46AB0166C78AF4C/image-size/large?v=v2&px=999 "_16-1746352531395.png")

10 点击【确定】

![_17-1746352531397.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121352iC812D5AC98DE4F8A/image-size/large?v=v2&px=999 "_17-1746352531397.png")

11 选择【打印机】，点击【下一步】

![_18-1746352531400.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121353i9AC620CC9A25D84D/image-size/large?v=v2&px=999 "_18-1746352531400.png")

12 点击【下一步】

![_19-1746352531402.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121354iBAA285C84D5E82CB/image-size/large?v=v2&px=999 "_19-1746352531402.png")

13 正在安装打印机

![_20-1746352531403.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121355i4B8321612F66B3B3/image-size/large?v=v2&px=999 "_20-1746352531403.png")

14 选择【不共享这台打印机】，点击【下一步】

![_21-1746352531406.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121356i061BC47EA2807926/image-size/large?v=v2&px=999 "_21-1746352531406.png")

15 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_22-1746352531408.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121357i5CA8132770F3F4E6/image-size/large?v=v2&px=999 "_22-1746352531408.png")

# ✅【使用指南】USB线连接方式Win7电脑系统手动添加驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin7dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342398](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin7dian-nao-xi-tong-shou-dong-tian-jia-qu-dong/ta-p/1342398)*

USB线连接方式Win7电脑系统手动添加驱动

**操作方法：**

步骤一：关注【惠普服务】公众号，在【惠普服务】公众号里下载自己打印机对应电脑操作系统的驱动，本文档已M226打印机型号为例。

1 进入【惠普服务】公众号后，点击【惠自助】，选择【自助驱动下载】

![_0-1746351912359.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121310i08F50FF3421CDC7B/image-size/large?v=v2&px=999 "_0-1746351912359.png")

2 产品类型选择【打印机】，输入打印机产品型号数字部分【M226】，点击放大镜【搜索】按钮

![_1-1746351912365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121311i2E5827FAC494E462/image-size/large?v=v2&px=999 "_1-1746351912365.png")

3 选择您的【打印机产品型号】，点击【切换系统】来选择您使用的电脑操作系统，输入您的【邮箱】，选择您要下载的【驱动】 ，点击【发送】

![_2-1746351912392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121312iC74EBE00C847BC6E/image-size/large?v=v2&px=999 "_2-1746351912392.png")

4 会提示：提交成功，稍后请查看您的邮箱，点击【确认】

![_3-1746351912402.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121314i91C55DE298066D74/image-size/large?v=v2&px=999 "_3-1746351912402.png")

5 在您的邮箱里就会收到【惠普服务】给您发送的下载驱动链接，点击下载下方的【蓝色驱动链接】

![_4-1746351912407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121315iD7D49F4F969A2966/image-size/large?v=v2&px=999 "_4-1746351912407.png")

6 下载完成的驱动图标是这样的

![_5-1746351912409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121313i6D5D99268930A760/image-size/large?v=v2&px=999 "_5-1746351912409.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_6-1746351912435.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121317i800212C1336CA4E8/image-size/large?v=v2&px=999 "_6-1746351912435.png")

2 这是解压完成的驱动文件夹

![_7-1746351912458.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121318iDEEA6B6985D8C26F/image-size/large?v=v2&px=999 "_7-1746351912458.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，选择【所有程序】，选择【控制面板】

![_8-1746351912465.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121316i9C0FE657F68EE8C5/image-size/large?v=v2&px=999 "_8-1746351912465.jpeg")

2 选择【设备和打印机】

![_9-1746351912472.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121319i6FC39B4223B2ABF3/image-size/large?v=v2&px=999 "_9-1746351912472.jpeg")

3 选择【添加打印机】

![_10-1746351912477.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121320iBF46A5E7CE16A2C0/image-size/large?v=v2&px=999 "_10-1746351912477.png")

4 选择【添加本地打印机】

![_11-1746351912487.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121321iEEB927048CDD6448/image-size/large?v=v2&px=999 "_11-1746351912487.png")

5 选择【使用现有的端口：USB00X】

![_12-1746351912498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121323i9F8201287446A476/image-size/large?v=v2&px=999 "_12-1746351912498.png")

6 点击【从磁盘安装】

![_13-1746351912509.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121324iF4083ECCB72EBAC7/image-size/large?v=v2&px=999 "_13-1746351912509.png")

7 点击【浏览】

![_14-1746351912513.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121322iBE82B0CBD082BB2D/image-size/large?v=v2&px=999 "_14-1746351912513.png")

8 浏览到【解压的驱动文件夹】，选择【autorun.inf】，点击【打开】

![_15-1746351912523.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121326i2D4013AEB2F7F7DB/image-size/large?v=v2&px=999 "_15-1746351912523.png")

9 点击【确定】

![_16-1746351912528.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121325i37F2406B657A152D/image-size/large?v=v2&px=999 "_16-1746351912528.png")

10 选择【打印机】，点击【下一步】

![_17-1746351912537.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121327i90BD25EBC9A225CC/image-size/large?v=v2&px=999 "_17-1746351912537.png")

11 点击【下一步】

![_18-1746351912545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121328iD0D1DB37F773A9B0/image-size/large?v=v2&px=999 "_18-1746351912545.png")

12 正在安装打印机

![_19-1746351912552.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121329iAEC5B3712C5E1E28/image-size/large?v=v2&px=999 "_19-1746351912552.png")

13 选择【不共享这台打印机】，点击【下一步】

![_20-1746351912561.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121330i13DD399445323EBE/image-size/large?v=v2&px=999 "_20-1746351912561.png")

14 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_21-1746351912570.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121331iE41A39464FD6FA91/image-size/large?v=v2&px=999 "_21-1746351912570.png")

# ✅【使用指南】Mac如何网络方式添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-wang-luo-fang-shi-tian-jia-da-yin-ji/ta-p/1342367](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-wang-luo-fang-shi-tian-jia-da-yin-ji/ta-p/1342367)*

Mac如何网络方式添加打印机

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

网络方式添加打印机

**操作方法：**

将打印机开机，且打印机和电脑在一个局域网内。

1.点击左上角苹果图标—系统设置。

![_0-1746351421787.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121294iC9E9CE34191AF2FB/image-size/large?v=v2&px=999 "_0-1746351421787.png")

2.点击“打印机和扫描仪”

![_1-1746351421801.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121293iA4DAADD437BB7C74/image-size/large?v=v2&px=999 "_1-1746351421801.png")

3.点击“添加打印机、扫描仪或传真机”。

![_2-1746351421815.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121292iFB16D7B4EDE2CCC3/image-size/large?v=v2&px=999 "_2-1746351421815.png")

4.在默认界面一般会直接显示对应打印机，可以直接添加

如果没有，请点击“IP”添加。

![_3-1746351421822.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121295iB38146443E79FCCA/image-size/large?v=v2&px=999 "_3-1746351421822.png")

5.在地址栏中输入打印机IP地址，名称会自动同步，或可以自定义修改。

![_4-1746351421829.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121296i53DDFA963C35EFBC/image-size/large?v=v2&px=999 "_4-1746351421829.png")

6.点击蓝色位置，进行打印协议选择。

![_5-1746351421836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121297iBBB6DAE782104BB5/image-size/large?v=v2&px=999 "_5-1746351421836.png")

7.建议优先选择**IPP**协议。

（如果**IPP**协议提示无法连接，尝试选择“行试打印机监控程序-LPD”）

![_6-1746351421846.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121299i4BBAEFB359D6284F/image-size/large?v=v2&px=999 "_6-1746351421846.png")

8. 点击“使用”，选择合适的驱动程序

![_7-1746351421853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121298iC75ADFE52A525714/image-size/large?v=v2&px=999 "_7-1746351421853.png")

9.推荐选择**”**使用软件**”**，找到对应的打印机型号

（普通**PS**和普通**PCL**为**Mac**自带驱动，类似**windows** 通用驱动，但功能有限）

![_8-1746351421862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121300iCBD41AD27F1BC588/image-size/large?v=v2&px=999 "_8-1746351421862.png")![_9-1746351421877.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121303iC155255F3C7AB4D0/image-size/large?v=v2&px=999 "_9-1746351421877.png")

10. 完成驱动选择后，点击“添加”。

![_10-1746351421884.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121301iD5457422D9288749/image-size/large?v=v2&px=999 "_10-1746351421884.png")

11. 提示“正在设置设备”。点击“好”

![_11-1746351421895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121302i108247F1B2CA345B/image-size/large?v=v2&px=999 "_11-1746351421895.png")

12. 打印机添加完成，会在打印机队列中显示，且状态为“闲置”。

![_12-1746351421907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121304i8472C70955A47519/image-size/large?v=v2&px=999 "_12-1746351421907.png")

# ✅【使用指南】Mac如何打印Word文件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-da-yinWord-wen-jian/ta-p/1342347](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-da-yinWord-wen-jian/ta-p/1342347)*

Mac如何打印Word文件

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

如何打印Word文件

**操作****方法：**

将打印机开机，和电脑保持连接状态，且安装好打印机驱动或完成打印机添加。

1.打开Word文件，点击左上角“文件”—打印

![_0-1746351006940.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121290i2F7F279FA3576507/image-size/large?v=v2&px=999 "_0-1746351006940.png")

2. 点击此处，选择对应打印机。

![_1-1746351006954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121288iDFA1B661FEFFC8AE/image-size/large?v=v2&px=999 "_1-1746351006954.png")![_2-1746351006967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121289i379DAEC2F4BBD187/image-size/large?v=v2&px=999 "_2-1746351006967.png")

4. 点击右下角“打印”按钮。

![_3-1746351006977.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121291i2EE751F09B93A792/image-size/large?v=v2&px=999 "_3-1746351006977.png")

# ✅【使用指南】Mac如何打印PDF文件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-da-yinPDF-wen-jian/ta-p/1342338](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-he-da-yinPDF-wen-jian/ta-p/1342338)*

Mac如何打印PDF文件

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

如何打印PDF文件

**操作方法：**

将打印机开机，和电脑保持连接状态，且安装好打印机驱动或完成打印机添加。

1.打开PDF文件，点击左上角“文件”—打印

![_0-1746350697897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121285i6A3C02491C2AB24A/image-size/large?v=v2&px=999 "_0-1746350697897.png")

2.点击此处，选择对应打印机。

![_1-1746350697910.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121283iB96060C492070FDA/image-size/large?v=v2&px=999 "_1-1746350697910.png")![_2-1746350697924.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121284iD9E71E755D6DCB62/image-size/large?v=v2&px=999 "_2-1746350697924.png")

3.点击右下角“打印”按钮。

![_3-1746350697936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121286iE048436B04B0D78D/image-size/large?v=v2&px=999 "_3-1746350697936.png")

# ✅【使用指南】Mac如何USB方式添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-heUSB-fang-shi-tian-jia-da-yin-ji/ta-p/1342333](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Mac-ru-heUSB-fang-shi-tian-jia-da-yin-ji/ta-p/1342333)*

Mac如何USB方式添加打印机

**软件环境：**

□ 打印机型号：HP Smart Tank 518

□ 电脑操作系统：Mac OS Sonoma 14.3

**实验目的：**

USB方式添加打印机

**操作方法：**

将打印机开机，使用USB线连接打印机和电脑。（市面上部分Mac电脑没有USB接口，需要借助拓展坞或转接器）

首先确认电脑通过USB方式是否识别到打印机

1.点击左上角苹果图标—系统设置。

![_12-1746350446458.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121282i46301C37930B861A/image-size/large?v=v2&px=999 "_12-1746350446458.png")

2.点击通用—关于本机。

![_1-1746350358428.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121271i06ED9B71EC50734A/image-size/large?v=v2&px=999 "_1-1746350358428.png")

3.点击系统报告。

![_2-1746350358445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121272iED1EC154BBDDD32A/image-size/large?v=v2&px=999 "_2-1746350358445.png")

4.在“硬件”列表中，点击USB选项，查看是否识别到打印机。

![_3-1746350358461.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121273iB43AC98D3284C200/image-size/large?v=v2&px=999 "_3-1746350358461.png")

5.回到系统设置界面，滑动到底部，点击“打印机和扫描仪”。

![_4-1746350358477.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121275i0E9BC2616BD0BE6F/image-size/large?v=v2&px=999 "_4-1746350358477.png")

6.点击“添加打印机、扫描仪或传真机”。

![_5-1746350358491.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121274i3ACBE41AF1AB16F2/image-size/large?v=v2&px=999 "_5-1746350358491.png")

7.在“默认”界面，系统会自动识别到当前连接打印机。

![_6-1746350358516.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121276iF0D44EC626CE2231/image-size/large?v=v2&px=999 "_6-1746350358516.png")

8.选中打印机，点击“使用”以查找要安装的驱动程序。

可以选择系统自识别的驱动程序，或点击“选择软件”搜索对应打印机型号进行添加。

（普通**PS**和普通**PCL**为**Mac**自带驱动，类似**windows** 通用驱动，但功能有限）

![_7-1746350358527.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121278iEF80BF0A30CE5DC8/image-size/large?v=v2&px=999 "_7-1746350358527.png")![_8-1746350358543.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121279iA39E3C8B4093C0D6/image-size/large?v=v2&px=999 "_8-1746350358543.png")

9.完成驱动选择后，点击“添加”。

![_9-1746350358549.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121277i44821C815D347AE9/image-size/large?v=v2&px=999 "_9-1746350358549.png")

10.提示“正在设置设备”。

![_10-1746350358560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121280i017B6E1BE5242C91/image-size/large?v=v2&px=999 "_10-1746350358560.png")

11.打印机添加完成，会在打印机队列中显示，且状态为“闲置”。

![_11-1746350358574.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121281iC6C4FE7A08290320/image-size/large?v=v2&px=999 "_11-1746350358574.png")

# ✅【国产系统】银河麒麟系统添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-yin-he-qi-lin-xi-tong-tian-jia-da-yin-ji/ta-p/1340911](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-yin-he-qi-lin-xi-tong-tian-jia-da-yin-ji/ta-p/1340911)*

银河麒麟系统添加打印机

**操作方法：**

以银河麒麟V10为例

1 左下角点击开始，在所有程序中找到打开“软件商店”

![_0-1745221195684.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120845i28F9A00560249F04/image-size/large?v=v2&px=999 "_0-1745221195684.png")

2 在商店中搜索框输入“惠普”进行搜索，搜索结果中的“hplip 打印驱动”“惠普 uld 打印驱动”“uld 打印驱动依 赖”下载并安装。（**新增加更新，搜索不到驱动更换关键词“全库搜索”然后安装图片所示结果**）

![_1-1745221195687.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120843i5F6B546A2F87D772/image-size/large?v=v2&px=999 "_1-1745221195687.png")![_2-1745221195688.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120844iEB6875BC2FD0C4CE/image-size/large?v=v2&px=999 "_2-1745221195688.png")![_3-1745221195689.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120846i9B947EDCD0FCC09D/image-size/large?v=v2&px=999 "_3-1745221195689.png")

3 安装在软件商店中下载的惠普驱动之后，可以先尝试插入 usb 线，系统自动识别安装打印机。识别安装完成即可进 行正常打印，若未识别安装或网络连接查看后续步骤

![_4-1745221195690.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120847i6ACC99E6DC5DEA41/image-size/large?v=v2&px=999 "_4-1745221195690.png")

4 左下角点击开始，选择设置进入 (也可以选择HP设备管理器添加驱动程序)

![_5-1745221195692.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120848i5BDAC6E1E0240A9D/image-size/large?v=v2&px=999 "_5-1745221195692.png")

5 在设置中点击“设备”进入

![_6-1745221195693.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120849i10965B6F158BE267/image-size/large?v=v2&px=999 "_6-1745221195693.png")

6 点击打印机选项，再点击+添加的打印机和扫描仪

![_7-1745221195695.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120851i17BC2F8DF2A9103C/image-size/large?v=v2&px=999 "_7-1745221195695.png")

7 点击+添加，进行添加打印机 USB 添加步骤

![_8-1745221195696.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120850i1425EF85CA98C868/image-size/large?v=v2&px=999 "_8-1745221195696.png")

8 在添加界面选择搜索到的打印机选项，选择 HP Linux 映像及打印（HPLIP）再点击前进，自动搜索安装驱动

![_9-1745221195697.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120853i2E102FA221864C18/image-size/large?v=v2&px=999 "_9-1745221195697.png")

9 添加成功提示界面，点击应用，弹出打印测试页窗口，点击打印测试页，测试页成功打印

![_10-1745221195699.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120852i9B0D0C462EAEF498/image-size/large?v=v2&px=999 "_10-1745221195699.png")

10 弹出打印测试页窗口，点击打印测试页，测试页成功打印，网络安装步骤

![_11-1745221195700.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120854i3E7A3ABA9EA5024E/image-size/large?v=v2&px=999 "_11-1745221195700.png")

11 点击添加之后在界面中点击网络打印机，在列表中选择使用的打印机，选择 HPLIP 之后点击前进添加成功

![_12-1745221195702.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120855i3C32595CDA7B308A/image-size/large?v=v2&px=999 "_12-1745221195702.png")

12 如果网络打印机中没有显示打印机选项，可以选择 AppSocket/HP JetDirect，在输入框中输入打印机 ip 地址，端号不做更改，填写完毕点击前进即可完成安装正常打印

![_13-1745221195703.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120856i680D8ABBCC7D783C/image-size/large?v=v2&px=999 "_13-1745221195703.png")

# ✅【国产系统】银河麒麟使用HPLIP添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-yin-he-qi-lin-shi-yongHPLIP-tian-jia-da-yin-ji/ta-p/1340894](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-yin-he-qi-lin-shi-yongHPLIP-tian-jia-da-yin-ji/ta-p/1340894)*

银河麒麟使用HPLIP添加打印机

**操作方法：**

步骤1：打开应用商店，下载HP Lip软件

![_0-1745221036249.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120837iD83E00CE501D6689/image-size/large?v=v2&px=999 "_0-1745221036249.png")

步骤2：下载后在此界面点击安装

![_1-1745221036300.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120838i925E7DA36A5D2217/image-size/large?v=v2&px=999 "_1-1745221036300.png")

步骤3：在“开始”菜单中找到HP设备管理器

![_2-1745221036318.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120836i945A5312484B026B/image-size/large?v=v2&px=999 "_2-1745221036318.png")

步骤4：选择“安装设备”（若没有弹出此界面单击界面最上方的“+”）

![_3-1745221036333.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120839iB710B9AEEA3F8ED3/image-size/large?v=v2&px=999 "_3-1745221036333.png")

步骤5：选择连接方式（此处以USB连接为例）

![_4-1745221036360.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120841iD916A255A17F23DA/image-size/large?v=v2&px=999 "_4-1745221036360.png")

步骤6：选中所需打印机，单击下一步即可完成安装（此处以打印机4303为例）

![_5-1745221036378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120840i8A4234B37D357274/image-size/large?v=v2&px=999 "_5-1745221036378.png")

# ✅【国产系统】统信系统如何查看IP地址

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1340887](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1340887)*

统信系统如何查看IP地址

**操作方法：**

**DOS****命令查看方式**

1. 打开电脑左下角【开始】-搜索【终端】

![_0-1745220887016.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120829i411DD625B476DACB/image-size/large?v=v2&px=999 "_0-1745220887016.jpeg")

2. 打开终端页面，输入【ifconfig】

![_1-1745220887018.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120830iC9862F078BFCE3F2/image-size/large?v=v2&px=999 "_1-1745220887018.jpeg")

3. 在加载出来的信息中找到【inet】，查看IP地址

![_2-1745220887027.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120831i3C984DCB77B4DABA/image-size/large?v=v2&px=999 "_2-1745220887027.png")

**控制中心查看方法**

1. 打开【开始】-搜索【控制中心】打开

![_3-1745220887028.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120832i8F371119A84FF5F2/image-size/large?v=v2&px=999 "_3-1745220887028.jpeg")

2. 点击【网络】

![_4-1745220887032.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120833i379E9B362524AEF9/image-size/large?v=v2&px=999 "_4-1745220887032.jpeg")

3.点击【网络详情】-查看【ipv4】

![_5-1745220887035.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120834iAA61C81D01889A88/image-size/large?v=v2&px=999 "_5-1745220887035.jpeg")

**桌面直接查看方法**

点击工作栏右下角的网络图标可以直接显示出来IP地址

![_6-1745220887036.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120835i9E1E0A767B05DF0C/image-size/large?v=v2&px=999 "_6-1745220887036.jpeg")

# ✅【国产系统】统信系统Xsacne扫描安装

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-xi-tongXsacne-sao-miao-an-zhuang/ta-p/1340879](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-xi-tongXsacne-sao-miao-an-zhuang/ta-p/1340879)*

统信系统Xsacne扫描安装

**操作方法：**

1. 在系统自带的应用商店搜索Xsane进行安装

![_1-1745220351729.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120820iBA89DC2FE99CCDCA/image-size/medium?v=v2&px=400 "_1-1745220351729.png")

       2.确保打印机和电脑在同一个局域网内，在此电脑的浏览器的地址栏中登录打印机的IP

地址是否可以登录EWS界面

![_2-1745220393993.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120821i19B7B14AEEA353EF/image-size/medium?v=v2&px=400 "_2-1745220393993.png")

3. 安装成功后可以看到同一个网络下的打印机型号，选择需要的打印机名称点击确定

![_3-1745220418563.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120822iE5012A0E2AE7C4AD/image-size/medium?v=v2&px=400 "_3-1745220418563.png")

       4.安装完成后界面，点击扫描就可以开始使用

![_4-1745220476148.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120823i7AD923E698922097/image-size/large?v=v2&px=999 "_4-1745220476148.png")

     5.通过各项功能可以调整关于扫描功能

（1）在平板或者ADF扫描

![_5-1745220517915.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120824i564842BD461637AD/image-size/large?v=v2&px=999 "_5-1745220517915.png")

（2）选着扫描格式

![_6-1745220546093.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120825i5AB70F549946BA1D/image-size/large?v=v2&px=999 "_6-1745220546093.png")

（3）选择分辨率

![_7-1745220624441.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120826iEE3C462B04E89D9F/image-size/large?v=v2&px=999 "_7-1745220624441.png")

（4）选着颜色

![_8-1745220658915.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120827iAE0FD2001476FB9E/image-size/large?v=v2&px=999 "_8-1745220658915.png")

（5）选择全色范围

![_9-1745220680316.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120828iC3EB67E137D59307/image-size/large?v=v2&px=999 "_9-1745220680316.png")

# ✅【国产系统】统信设置扫描到网络文件夹

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1340868](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xin-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1340868)*

统信设置扫描到网络文件夹

**操作方法：**

1. 设置文件夹权限，**文件夹**右键—**属性**，点击**共享管理**将**权限**改为**可读写**，**权限管理**中

的**所有者/群组/其他**均改为**读写**

![_0-1745220100197.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120803i1E6FEE082EF12647/image-size/medium?v=v2&px=400 "_0-1745220100197.jpeg")![_1-1745220100200.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120804i5BD58272B5ECA8F5/image-size/medium?v=v2&px=400 "_1-1745220100200.jpeg")

2. 选择打开终端，输入ifconfig查询电脑IP

![_2-1745220100217.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120805iB0A1EF17CD0DAE04/image-size/medium?v=v2&px=400 "_2-1745220100217.jpeg")![_3-1745220100218.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120806i5E096F7B634A9115/image-size/medium?v=v2&px=400 "_3-1745220100218.jpeg")![_4-1745220100227.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120808iF570F895A901281C/image-size/medium?v=v2&px=400 "_4-1745220100227.png")

3. 打开浏览器在输入网址位置输入打印机IP，进入打印机EWS，点击**扫描—扫描到网**

**络文件夹—快速设置—加号**

![_5-1745220100231.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120807i342D2858C13982FA/image-size/medium?v=v2&px=400 "_5-1745220100231.jpeg")

4. 设置名称（该名称在打印机的面板上显示），说明（简单描述即可），启动选项选择为

“选择后立即启动”，然后点击下一步 

![_6-1745220100232.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120809i12489A1B6AED357A/image-size/medium?v=v2&px=400 "_6-1745220100232.jpeg")

5. 网络路径填写的是**\\电脑IP\文件夹名**，**登陆身份验证选项**选择**始终使用一下凭证**，

身份验证处的**用户名和密码**为该电脑的开机用户名和密码；**安全pin码**按用户需求设置即可，同时可以对扫描的文件夹进行文件的设置和编辑，然后点击**应用并测试**。

![_7-1745220100236.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120811i63E7EA5855EE0CE1/image-size/medium?v=v2&px=400 "_7-1745220100236.jpeg")

6. 当应用并测试成功后，会提示已成功保存和测试设置，点击确定

![_8-1745220100237.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120810i5C06D1C9E2A75FE5/image-size/medium?v=v2&px=400 "_8-1745220100237.jpeg")

7. 来到打印机屏幕上，点击上方齿轮的设置图标，点击扫描到，选择扫描到网络文件夹

![_9-1745220100295.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120812i3096EF7454207A53/image-size/medium?v=v2&px=400 "_9-1745220100295.png")![_10-1745220100404.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120814i23EBAE6E4C6C258B/image-size/medium?v=v2&px=400 "_10-1745220100404.png")

8. 点击扫描到网络文件夹后，则会看到之前在EWS界面中设置的名称“扫描”，则文件

就会扫到该文件夹下面 

![_11-1745220100465.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120813i6C50DA4F4317E20C/image-size/medium?v=v2&px=400 "_11-1745220100465.png")![_12-1745220100492.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120815i54F9E17FE943C26C/image-size/medium?v=v2&px=400 "_12-1745220100492.png")![_13-1745220100556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120817i8E46C8E1FEFE2978/image-size/medium?v=v2&px=400 "_13-1745220100556.png")![_14-1745220100595.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120816iE66503B625F115A8/image-size/medium?v=v2&px=400 "_14-1745220100595.png")

9. 打开电脑桌面上的共享文件夹就会发现扫描的文件已经生成在该文件夹下了

![_15-1745220100595.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120818iB4D2E90887C1EEF9/image-size/medium?v=v2&px=400 "_15-1745220100595.jpeg")

# ✅【国产系统】麒麟系统自带扫描（网络）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-zi-dai-sao-miao-wang-luo/ta-p/1340851](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-zi-dai-sao-miao-wang-luo/ta-p/1340851)*

麒麟系统自带扫描（网络）

**操作方法：**

1. 单击“开始”菜单，选择“扫描”

![_0-1745219822547.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120799iF13D0B1CE9A528B2/image-size/medium?v=v2&px=400 "_0-1745219822547.png")

2. 打开后单击“设备”选择所需要的设备名称

![_1-1745219822559.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120798i8E9435E6B88811F4/image-size/medium?v=v2&px=400 "_1-1745219822559.png")![_2-1745219822589.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120800i643AF3E12159C767/image-size/medium?v=v2&px=400 "_2-1745219822589.png")

**PS****：注意此界面不要选择“ESCL”开头的设备名称，会有冲突**

3. 若此处没有搜索到所需打印机的名称，则需要打开HP设备管理器（HP

Lip）在此添加设备后重新打开“扫描”搜索设备即可

![_3-1745219822596.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120801iBBDCD3802046AD04/image-size/medium?v=v2&px=400 "_3-1745219822596.png")![_4-1745219822602.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120802i44034E069B93BB4F/image-size/medium?v=v2&px=400 "_4-1745219822602.png")

# ✅【国产系统】麒麟系统自带扫描（USB）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-zi-dai-sao-miao-USB/ta-p/1340844](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-zi-dai-sao-miao-USB/ta-p/1340844)*

麒麟系统自带扫描（USB）

**操作方法：**

以银河麒麟V10（SP1）为例

1 打印机和电脑通过USB线连接，电脑左下角点击开始，选择“扫描”

![_0-1745219106932.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120785iFF191B8D9243FB27/image-size/medium?v=v2&px=400 "_0-1745219106932.png")

2 出现搜索界面，搜索到打印机，右侧可以调整扫描选项，之后可以选择“开始扫描”

![_1-1745219133794.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120786i34C2351FAB0558B8/image-size/medium?v=v2&px=400 "_1-1745219133794.png")![_2-1745219153217.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120787i93430E6783A6FEA8/image-size/medium?v=v2&px=400 "_2-1745219153217.png")

3 若出现以下提示，没有搜索到设备，“开始扫描”显示灰色无法选中；可以选右上角三个横线位置选择“刷新列表”重新搜索

![_3-1745219182710.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120788i4DB7BBFB95070601/image-size/medium?v=v2&px=400 "_3-1745219182710.png")![_4-1745219197308.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120789iA162E7F62B0D8B61/image-size/medium?v=v2&px=400 "_4-1745219197308.png")![_5-1745219219350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120790i3CA599DCE23BDEA0/image-size/medium?v=v2&px=400 "_5-1745219219350.png")

4 右侧扫描选项

**页数**：单页扫描、多页扫描

![_6-1745219249499.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120791iE07CDDE5532C0B2B/image-size/medium?v=v2&px=400 "_6-1745219249499.png")

**类型**：平板式、馈纸式、ADF双面

![_7-1745219274349.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120792i3EBA9A66DB382CF0/image-size/medium?v=v2&px=400 "_7-1745219274349.png")

**颜色**：黑白、灰度、彩色

![_8-1745219297775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120793iCFE09809E234B698/image-size/medium?v=v2&px=400 "_8-1745219297775.png")

**分辨率**：

![_9-1745219322605.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120794i61B681EFDEBD2CF2/image-size/medium?v=v2&px=400 "_9-1745219322605.png")

**尺寸**：A4、A5、A6

![_10-1745219351903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120795iAF0693DA5B86F58E/image-size/medium?v=v2&px=400 "_10-1745219351903.png")

**格式**：jpg、png、pdf、bmp、tiff

![_11-1745219379860.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120796i51D727B14E9DA13B/image-size/medium?v=v2&px=400 "_11-1745219379860.png")

**扫描至**：双击点“扫描至后的方框”可以更改扫描位置

![_12-1745219420835.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120797iE84E3487EC33AEB7/image-size/medium?v=v2&px=400 "_12-1745219420835.png")

# ✅【国产系统】麒麟系统设置双面打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-she-zhi-shuang-mian-da-yin/ta-p/1340829](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-she-zhi-shuang-mian-da-yin/ta-p/1340829)*

麒麟系统设置双面打印

**操作方法：**

**1** **首先打开文档，点击打印选项（直接点击打印机选项或点击文件-打印-打印），点击双面打印即可；双面打印选项下方可选择长边翻转或短边翻转。**

![_0-1745218539663.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120776iE8AD050417F53BA8/image-size/large?v=v2&px=999 "_0-1745218539663.png")![_1-1745218539733.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120778i66EF6346DDA5D020/image-size/large?v=v2&px=999 "_1-1745218539733.png")![_2-1745218539740.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120777i7DE823531980B29B/image-size/large?v=v2&px=999 "_2-1745218539740.png")

**2** **如无法打印双面，需要在打印机属性中查看设置双面选项，点击左下角的开始，再所有程序中点击打印机选项**

![_3-1745218539849.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120781i7C7CB2B6A00D5BC3/image-size/large?v=v2&px=999 "_3-1745218539849.png")

**3** **在打印机列表中，选中要使用的打印机图标，点击属性的选项**

![_4-1745218539858.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120780i80E3303DC48403F7/image-size/large?v=v2&px=999 "_4-1745218539858.png")

**4** **点击高级设置，查看双面打印的选项，如显示是关，可更改为长边装订，点击确定即可**

![_5-1745218539862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120779i270E8B943B83863D/image-size/large?v=v2&px=999 "_5-1745218539862.png")![_6-1745218539866.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120782i38ED2E193DDA1FDF/image-size/large?v=v2&px=999 "_6-1745218539866.png")

**5** **然后在测试打印，双面打印的选项可以从打印时设置，或打印预览中设置，都可以进行操作和确认，如下方例图**

![_7-1745218539871.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120783iEB03941E3F649B9C/image-size/large?v=v2&px=999 "_7-1745218539871.png")![_8-1745218539877.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120784i8544616B9924E56E/image-size/large?v=v2&px=999 "_8-1745218539877.png")

# ✅【国产系统】麒麟系统如何查看IP地址

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1340819](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-ru-he-cha-kanIP-de-zhi/ta-p/1340819)*

麒麟系统如何查看IP地址

**操作方法：**

**DOS****命令查看方法**

1. 打开电脑左下角【开始菜单】-搜索【终端】

![_0-1745218277250.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120769iF4137C5FB6405EB1/image-size/large?v=v2&px=999 "_0-1745218277250.png")

2. 打开终端页面

![_1-1745218277253.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120770i533B3FDC5BBDDB79/image-size/large?v=v2&px=999 "_1-1745218277253.png")

3. 输入【ifconfig】

![_2-1745218277254.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120771iFEE888F7DFD8DC29/image-size/large?v=v2&px=999 "_2-1745218277254.png")

4. 在加载出来的信息中找到inet后面的IP地址

![_3-1745218277264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120774iE38E9AF1750CFE26/image-size/large?v=v2&px=999 "_3-1745218277264.png")

**设置中查看方法**

1. 打开电脑左下角【开始菜单】-搜索【设置】

![_4-1745218277265.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120772iFB32E64F5A3D07EC/image-size/large?v=v2&px=999 "_4-1745218277265.png")

2. 本台电脑链接的是有线网络，点击【有线网络】，点击已连接选项右侧的信息图标

![_5-1745218277268.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120773iA90BD56DB20817FC/image-size/large?v=v2&px=999 "_5-1745218277268.png")

3. 【详情】里面可以查看到电脑的IP地址

![_6-1745218277272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120775i0DDC95FD236F0F2E/image-size/large?v=v2&px=999 "_6-1745218277272.png")

# ✅【国产系统】麒麟系统内置驱动添加打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-nei-zhi-qu-dong-tian-jia-da-yin-ji/ta-p/1340811](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-xi-tong-nei-zhi-qu-dong-tian-jia-da-yin-ji/ta-p/1340811)*

麒麟系统内置驱动添加打印机

**操作方法：**

1 点击左下角开始-设置-设备-打印机-添加打印机和扫描仪

![_0-1745217928543.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120762i8A876744BBE7593E/image-size/large?v=v2&px=999 "_0-1745217928543.png")![_1-1745217928549.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120760iF9EFC70EEE64BA03/image-size/large?v=v2&px=999 "_1-1745217928549.png")

2 点击添加，USB 连接：选择搜索到的 usb 打印机选项，点击前进

![_2-1745217928552.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120761iBF0ADFC189200131/image-size/large?v=v2&px=999 "_2-1745217928552.png")

网络连接：点击添加之后在界面中点击网络打印机，在列表中选择使用的打印机，点击前进

![_3-1745217928557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120765iCBF8156DCFA1E925/image-size/large?v=v2&px=999 "_3-1745217928557.png")

如果网络打印机中没有显示打印机选项，可以选择 **AppSocket/HP JetDirect**，在输入框中输 入打印机 ip 地址，端口号不做更改，填写完毕点击前进

![_4-1745217928560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120763iC72536E6FB5E0978/image-size/large?v=v2&px=999 "_4-1745217928560.png")

3 提示搜索打印机驱动，之后弹出的界面选择厂商 HP 点击前进

![_5-1745217928563.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120764i6F5C156E79FF3987/image-size/large?v=v2&px=999 "_5-1745217928563.png")

4 在打印机型号列表中找到打印机型号点击前进（图片为实例打印机型号，选择实际机型）

![_6-1745217928565.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120766i63869574C2647490/image-size/large?v=v2&px=999 "_6-1745217928565.png")

5 确认打印机信息无误点击应用完成添加，弹出打印测试页界面打印完成添加。

![_7-1745217928567.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120767i82F98B23FC0E6B2A/image-size/large?v=v2&px=999 "_7-1745217928567.png")![_8-1745217928569.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120768iCEE6920401AAB510/image-size/large?v=v2&px=999 "_8-1745217928569.png")

# ✅【国产系统】麒麟统信系统如何打印测试页

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-tong-xin-xi-tong-ru-he-da-yin-ce-shi-ye/ta-p/1340800](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-tong-xin-xi-tong-ru-he-da-yin-ce-shi-ye/ta-p/1340800)*

麒麟统信系统如何打印测试页

**操作方法：**

1 左下角点击**开始-设置-设备-打印机-添加打印机和扫描仪**

![_0-1745217570387.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120754iA2EFC6E20A7BC5FE/image-size/large?v=v2&px=999 "_0-1745217570387.png")![_1-1745217570393.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120752iDB94D0C2F0C7A242/image-size/large?v=v2&px=999 "_1-1745217570393.png")![_2-1745217570399.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120753iEC7EC415694F1F7A/image-size/large?v=v2&px=999 "_2-1745217570399.png")

2 在需要使用的打印机图标上右键点击**属性**，然后点击打印测试页完成打印

![_3-1745217570403.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120755i805069BEEAAA1576/image-size/large?v=v2&px=999 "_3-1745217570403.png")![_4-1745217570405.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120756i31971E083DCD264D/image-size/large?v=v2&px=999 "_4-1745217570405.png")![_5-1745217570409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120757i73D212C732592122/image-size/large?v=v2&px=999 "_5-1745217570409.png")

# ✅【国产系统】Windows添加麒麟或统信系统共享打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-Windows-tian-jia-qi-lin-huo-tong-xin-xi-tong-gong-xiang-da-yin-ji/ta-p/1340791](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-Windows-tian-jia-qi-lin-huo-tong-xin-xi-tong-gong-xiang-da-yin-ji/ta-p/1340791)*

Windows添加麒麟或统信系统共享打印机

**操作方法：**

查看麒麟或统信主机ip地址，左下角点击开始-终端-输入ifconfig -a查看ip地址

![_0-1745217366313.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120745iEAF99209842C3EAE/image-size/large?v=v2&px=999 "_0-1745217366313.png")![_1-1745217366316.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120744i860BBFDE584B4843/image-size/large?v=v2&px=999 "_1-1745217366316.png")

点击**设置-设备-打印机-添加打印机-**然后点击左上角的**服务器**-**设置**，弹出的窗口勾选图片所示三个选项

![_2-1745217366317.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120743iFD998D741E4B54A2/image-size/large?v=v2&px=999 "_2-1745217366317.png")![_3-1745217366319.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120747i4E24949F71A2F9E1/image-size/large?v=v2&px=999 "_3-1745217366319.png")

在打印机图标上右键勾选上共享，然后在windows电脑正常连接共享打印机添加使用

![_4-1745217366321.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120746i0FDE400707428B3A/image-size/large?v=v2&px=999 "_4-1745217366321.png")

打开麒麟系统终端，输入ifconfig，查看IP地址为172.20.10.2

![_5-1745217366326.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120748iD3F5C4EE36F96845/image-size/large?v=v2&px=999 "_5-1745217366326.png")

在Windows电脑上按“win”+“R”打开“运行”，输入\\172.20.10.2打开共享界面，找到共享打印机选择连接，提示找不到驱动程序，选择确定，然后厂商选择 HP，再选择对应打印机型号即可安装完成共享打印机

![_6-1745217366330.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120750i9A55E2EBF763F08F/image-size/large?v=v2&px=999 "_6-1745217366330.png")

安装完成后，在windows电脑上选择对应打印机打印一张测试页查看，打印成功

![_7-1745217366334.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120751iBE5E921D3C465340/image-size/large?v=v2&px=999 "_7-1745217366334.png")![_8-1745217366338.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120749iBC09314C15F7D6A5/image-size/large?v=v2&px=999 "_8-1745217366338.png")

# ✅【国产系统】麒麟如何查看系统是否识别到USB设备

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-ru-he-cha-kan-xi-tong-shi-fou-shi-bie-daoUSB-she-bei/ta-p/1340611](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-ru-he-cha-kan-xi-tong-shi-fou-shi-bie-daoUSB-she-bei/ta-p/1340611)*

麒麟如何查看系统是否识别到USB设备

**操作方法：**

1.将打印机开机，USB线插到电脑上，在电脑桌面上右键单击打开终端：

![_0-1745114700770.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120693iE187115C25589DED/image-size/large?v=v2&px=999 "_0-1745114700770.jpeg")

 

![_1-1745114700778.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120691iCC2192A3AFB68265/image-size/large?v=v2&px=999 "_1-1745114700778.jpeg")

2.在光标后面输入：lsusb，回车：

![_2-1745114700782.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120692iC2E4D4B6EF122B2E/image-size/large?v=v2&px=999 "_2-1745114700782.jpeg")

3.回车后界面上就会出现电脑连接得USB设备，其中如果有所连接的打印机型号就是已经正确识别到了打印机，如果没有就是未识别到请更换USB口或USB线测试，本次测试以4104型号打印机测试，下图红框位置就是识别到的打印机：

![_3-1745114700793.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120694i2B00CEE7B843B374/image-size/large?v=v2&px=999 "_3-1745114700793.jpeg")

# ✅【国产系统】麒麟&统信系统需要发送驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-amp-tong-xin-xi-tong-xu-yao-fa-song-qu-dong/ta-p/1340605](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-amp-tong-xin-xi-tong-xu-yao-fa-song-qu-dong/ta-p/1340605)*

麒麟&统信系统需要发送驱动

PS：优先建议用户从电脑软件商店下载

# 一、和用户收集系统版本&芯片(CPU)&架构

1.打开电脑左下角菜单，点击设置<系统<通知关于<关于，查看系统版本以及芯片（CPU）

![_0-1745114361099.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120677i5FBB17F675A4886E/image-size/large?v=v2&px=999 "_0-1745114361099.png")

2.打开电脑左下角菜单，点击终端，输入代码：lscpu 后，敲击回车，如下图所示

![_1-1745114361103.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120678iBCCD0BFDDF0AE64D/image-size/large?v=v2&px=999 "_1-1745114361103.png")

3.查看第一行架构

![_2-1745114361107.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120679i94B178F98FE2527E/image-size/large?v=v2&px=999 "_2-1745114361107.png")

# 二、查看打印机和系统是否适配

1.麒麟系统输入网址：<https://eco.kylinos.cn/zoology/commercial.html?system_class=1>

![_3-1745114361109.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120682i7376D287701A7213/image-size/large?v=v2&px=999 "_3-1745114361109.png")

2.选择用户对应系统版本、芯片、小版本号，然后输入产品名称；此时需要注意输入的型号，因为HP有很多产品，喷墨最好输入系列型号

下图以Deskjet 2332举例

输入Deskjet 2300，快速确定

![_4-1745114361111.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120680i8777F5A010F2383E/image-size/large?v=v2&px=999 "_4-1745114361111.png")

激光最好是输入数字型号加字母找寻，如无法快速查找，那么输入打印机完整名称（打印机面板正前方）

![_5-1745114361112.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120681i64F3A0D26AE3A223/image-size/large?v=v2&px=999 "_5-1745114361112.png")

3.统信系统输入：<https://ecology.chinauos.com/>，点击立即查看

![_6-1745114361114.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120685i8C298D58F8F483D7/image-size/large?v=v2&px=999 "_6-1745114361114.png")

2.选择更多搜索条件

![_7-1745114361115.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120683i178911E43154B560/image-size/large?v=v2&px=999 "_7-1745114361115.png")

3.选择芯片和适配系统

喷墨机型需要输入关键字后，选择对应的型号

激光和麒麟一样，输入数字型号和字母，如无法查询，输入完整型号

![_8-1745114361116.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120684iB2FDA4E960B863D2/image-size/large?v=v2&px=999 "_8-1745114361116.png")

查询打印机适配后，可以继续下一步，如查询打印机未适配（目前查询看只有老旧机型和才上市的新机可能存在未适配情况，常见机型都已适配），建议用户更换系统使用，或者等待后续适配后使用；如用户强烈要求使用，可以升级，我们会帮助核实适配情况

# 三、发送打印机驱动程序

1.打开智慧树，选择 相关资料<国产系统<驱动下载 进入到下图界面

![_9-1745114361118.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120686iF9057E152CD1570E/image-size/large?v=v2&px=999 "_9-1745114361118.png")

2.根据用户提供的系统版本和芯片架构，发送驱动给到用户，最好两个驱动都发送给用户安装，

![_10-1745114361120.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120688i9F38877B7D130C75/image-size/large?v=v2&px=999 "_10-1745114361120.png")![_11-1745114361122.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120687iCA02C321D6A107EA/image-size/large?v=v2&px=999 "_11-1745114361122.png")

3.发送laser系列驱动给到用户，需要提醒用户，先双击安装common的安装包，再安装另外一个，顺序必须正确

![_12-1745114361124.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120689i7485143B9B8A4A47/image-size/large?v=v2&px=999 "_12-1745114361124.png")

4.找到对应驱动后，右键选择驱动下载，然后选择复制链接地址，再发送给用户

![_13-1745114361125.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120690i866FEB71F4EE857F/image-size/large?v=v2&px=999 "_13-1745114361125.png")

# ✅【国产系统】中科方德系统安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-tian-jia-ben-deUSB-da-yin-ji-qu-dong/ta-p/1340590](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-tian-jia-ben-deUSB-da-yin-ji-qu-dong/ta-p/1340590)*

中科方德系统安装驱动-添加本地USB打印机驱动

**操作方法：**

1. 打开左下角【德】-搜索【打印机设置】

![_0-1745114182010.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120673iA2F137D9D8C6B345/image-size/large?v=v2&px=999 "_0-1745114182010.png")

2. 点击【添加】

![_1-1745114182012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120672i4C845091EE52B764/image-size/large?v=v2&px=999 "_1-1745114182012.png")

3. 将打印机的数据线连接到电脑上，添加打印机页面自动识别到对应型号的打

印机-点击【前进】

![_2-1745114182014.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120671i2625E96796E3C70F/image-size/large?v=v2&px=999 "_2-1745114182014.png")

4. 可安装选项：如果打印机加载了其他硬件，请勾选对应硬件名称-点击【前进】

![_3-1745114182016.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120674i896EF9CB24BFBD05/image-size/large?v=v2&px=999 "_3-1745114182016.png")

5. 描述打印机页面-点击【应用】

![_4-1745114182020.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120676i8DCD9979368BA3A3/image-size/large?v=v2&px=999 "_4-1745114182020.png")

6. 打印测试页

![_5-1745114182023.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120675i48D01192C61D686D/image-size/large?v=v2&px=999 "_5-1745114182023.png")

# ✅【国产系统】中科方德系统安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-IP-de-zhi-tian-jia-ben-de-wang-luo-da-yin-ji-qu-dong/ta-p/1340583](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-zhong-ke-fang-de-xi-tong-an-zhuang-qu-dong-IP-de-zhi-tian-jia-ben-de-wang-luo-da-yin-ji-qu-dong/ta-p/1340583)*

中科方德系统安装驱动-IP地址添加本地网络打印机驱动

**操作方法：**

1. 打开电脑左下角【德】-搜索【打印机设置】

![_0-1745114032904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120662iBF9991F625B4B403/image-size/large?v=v2&px=999 "_0-1745114032904.png")

2. 点击【添加】

![_1-1745114032907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120661iE316A510714BE7EC/image-size/large?v=v2&px=999 "_1-1745114032907.png")

3. 点击【查找网络打印机】-输入打印机IP地址-点击【查找】

![_2-1745114032913.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120663i71164559F3F78476/image-size/large?v=v2&px=999 "_2-1745114032913.png")

4. 如果弹出身份验证选项，请输入电脑的用户名和密码

![_3-1745114032925.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120664iA1AA50534C73F7D3/image-size/large?v=v2&px=999 "_3-1745114032925.png")

5. 查找到对应IP地址的机器-点击【前进】

![_4-1745114032931.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120665i05FD5EA88DF9C882/image-size/large?v=v2&px=999 "_4-1745114032931.png")

6. 等待搜索

![_5-1745114032938.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120666i6DABF91E985EE7D1/image-size/large?v=v2&px=999 "_5-1745114032938.png")

7. 可安装选项：如果打印机有安装其他硬件，请勾选对应的硬件选项-点击【前

进】

![_6-1745114032940.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120667iE475FAFB1E2149EE/image-size/large?v=v2&px=999 "_6-1745114032940.png")

8. 描述打印机页面-点击【应用】

![_7-1745114032944.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120668iA1822D4DA1DFF2B7/image-size/large?v=v2&px=999 "_7-1745114032944.png")

9. 打印测试页

![_8-1745114032949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120669i26D67815C18880B7/image-size/large?v=v2&px=999 "_8-1745114032949.png")

10. 测试页已经提交

![_9-1745114032954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120670i48848F569CA7579E/image-size/large?v=v2&px=999 "_9-1745114032954.png")

# ✅【国产系统】统信UOS桌面版操作系统ULD (Universal Linux Driver) 安装手...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tongULD-Universal-Linux-Driver-an-zhuang-shou-ce/ta-p/1340571](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tongULD-Universal-Linux-Driver-an-zhuang-shou-ce/ta-p/1340571)*

统信UOS桌面版操作系统ULD (Universal Linux Driver) 安装手册

**操作方法：**

# 一、安装驱动

1下载com.hp.uld-common和com.hp.uld-hp安装包。有x86，ARM，MIPS三种平台的驱动包，注意适用平台信息（正式环境可能是从应用商店下载）

2 双击com.hp.uld-common安装包，安装通用驱动。（注：离线安装时必须先安装通用驱动，联机安装时不需安装，在安装专用驱动时会自动下载安装通用驱动）（本指导书以MIPS平台为例）

![_0-1745113642693.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120650iA0F0F56B5F2993A6/image-size/large?v=v2&px=999 "_0-1745113642693.png")

3 点击“安装”

![_1-1745113670549.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120651i26A5470F44901667/image-size/large?v=v2&px=999 "_1-1745113670549.png")

4 点击“完成”，通用驱动包安装完成

![_2-1745113706997.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120652iE7056F1460D064F4/image-size/large?v=v2&px=999 "_2-1745113706997.png")

5 重复上面的步骤，双击com.hp.uld-hp安装包，安装专用驱动

![_3-1745113727264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120653iC028D03356A7C347/image-size/large?v=v2&px=999 "_3-1745113727264.png")![_4-1745113734730.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120654iC62157BD798F35EE/image-size/large?v=v2&px=999 "_4-1745113734730.png")![_5-1745113743578.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120655iA5BFA6790A946B86/image-size/large?v=v2&px=999 "_5-1745113743578.png")

**二、添加打印机（以网络安装HP Laser MFP138pnw为例）**

1点击“开始”菜单 ->“打印管理器”

![_6-1745113769572.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120656i612E9DED545F9B73/image-size/large?v=v2&px=999 "_6-1745113769572.png")

2 进入“打印管理器”，确保打印机和计算机连在同一网络，点击“+”按钮添加打印机

![_7-1745113785108.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120657i9CA645AB1B0225C9/image-size/large?v=v2&px=999 "_7-1745113785108.png")

3 选择“自动查找”后，在打印机列表中选中目标打印机，驱动选项选择“手动选择驱动方案”，点击“下一步”

![_8-1745113799717.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120658i5A1CB114917BDFAC/image-size/large?v=v2&px=999 "_8-1745113799717.png")

4 选择“本地驱动”，厂商为“HP”，型号”Laser Mfp 13x”，驱动为”HP Laser MFP 13x Series”，点击“安装驱动”

![_9-1745113815865.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120659iAD52A7B1134C7290/image-size/large?v=v2&px=999 "_9-1745113815865.png")

5 打印机驱动安装成功

![_10-1745113828605.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120660i55852222926FD943/image-size/large?v=v2&px=999 "_10-1745113828605.png")

# ✅【国产系统】统信UOS桌面版操作系统hplip安装手册

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tonghplip-an-zhuang-shou-ce/ta-p/1339940](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-tong-xinUOS-zhuo-mian-ban-cao-zuo-xi-tonghplip-an-zhuang-shou-ce/ta-p/1339940)*

统信UOS桌面版操作系统hplip安装手册

# 

**操作方法：**

# 一、安装驱动

下载com.hp.hplip安装包。有x86，ARM，MIPS三种平台的驱动包，注意适用平台信息（正式环境可能是从应用商店下载）

双击com.hp.hplip安装包，安装驱动。（本指导书以MIPS平台为例）

![_0-1744724448176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120465i3DD21118F5F52A44/image-size/large?v=v2&px=999 "_0-1744724448176.png")

点击“安装”

![_1-1744724474822.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120466i571A0AFD972163E1/image-size/large?v=v2&px=999 "_1-1744724474822.png")

安装过程

![_2-1744724492715.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120467i3655C46280F612AB/image-size/large?v=v2&px=999 "_2-1744724492715.png")

点击“完成”以结束安装

![_3-1744724510051.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120468iF0104D0370CF53CA/image-size/large?v=v2&px=999 "_3-1744724510051.png")

# 二、添加打印机（以USB安装HP LaserJet M227为例）

点击“开始”菜单 -> 搜索“HP设备管理器”

![_4-1744724532996.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120469i5CEF6D5576B4E152/image-size/large?v=v2&px=999 "_4-1744724532996.png")

进入“HP设备管理器”，确保打印机通过USB连接到计算机，点击“安装设备”

![_5-1744724557283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120470iFB9D84FBD7642434/image-size/large?v=v2&px=999 "_5-1744724557283.png")

选择连接（I/O)类型“通用串行总线(USB)”并点击“下一步”

![_6-1744724578970.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120471i696AB61B3474860D/image-size/large?v=v2&px=999 "_6-1744724578970.png")

选择已经与计算机USB连接的打印机，点击“下一步”

![_7-1744724610482.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120472iA32CD6EA66F89932/image-size/large?v=v2&px=999 "_7-1744724610482.png")

点击“添加打印机”

![_8-1744724629716.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120473i96B8E40D230FAD66/image-size/large?v=v2&px=999 "_8-1744724629716.png")

完成添加打印机

![_9-1744724647067.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120474i2B1162A4C062D918/image-size/large?v=v2&px=999 "_9-1744724647067.png")

# ✅【国产系统】麒麟统信系统添加Windows共享打印机（主机Windows，客机麒麟统信）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-tong-xin-xi-tong-tian-jiaWindows-gong-xiang-da-yin-ji-zhu-jiWindows-ke-ji-qi-lin-tong-xin/ta-p/1339731](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-qi-lin-tong-xin-xi-tong-tian-jiaWindows-gong-xiang-da-yin-ji-zhu-jiWindows-ke-ji-qi-lin-tong-xin/ta-p/1339731)*

麒麟统信系统添加Windows共享打印机（主机Windows，客机麒麟统信）

**操作方法：**

1 在Windows电脑**控制面板**点击**程序-启用或关闭Windows功能**-**打印和文件服务**打开LPD打印服务，关闭Windows防火墙

![_0-1744612490904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120421i55C33D8D12B86FB9/image-size/large?v=v2&px=999 "_0-1744612490904.png")

2 选择**打印机属性**-**共享**，**共享名不要有空格的名字**，否则UOS下共享空格还需要转义符定义

![_1-1744612490909.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120423i33E995916AA1B38A/image-size/large?v=v2&px=999 "_1-1744612490909.png")

3 在麒麟或统信电脑上点击**设置-设备-打印机-添加打印机和扫描仪-添加-输入URI(URI查找)**，选择URL添加打印机，输入windows主机Ip地址和共享名（不要有空格）

![_2-1744612490912.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120422i68EBECDEB24B217B/image-size/large?v=v2&px=999 "_2-1744612490912.png")

4 选择对应的驱动，完成添加之后打印测试

![_3-1744612490915.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120424i0A1C947ED2A7BBBF/image-size/large?v=v2&px=999 "_3-1744612490915.png")

# ✅【国产系统】UOS系统双面打印操作方法

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-UOS-xi-tong-shuang-mian-da-yin-cao-zuo-fang-fa/ta-p/1339725](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/guo-chan-xi-tong-UOS-xi-tong-shuang-mian-da-yin-cao-zuo-fang-fa/ta-p/1339725)*

UOS系统双面打印操作方法

**操作方法：**

* 点击左下角【开始】菜单，打开【打印管理器】

![_0-1744612041806.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120415i094103D030F4D4DF/image-size/large?v=v2&px=999 "_0-1744612041806.png")

* 以577打印机为例，选中打印机型号，点击【属性】

![_1-1744612041823.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120416i3A6F94C9DAE45EBA/image-size/large?v=v2&px=999 "_1-1744612041823.png")

* 找到【双面打印】选项展开

![_2-1744612041837.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120417i99ABCD9E997B452D/image-size/large?v=v2&px=999 "_2-1744612041837.png")

* 选择【双面，长边】或者【双面，短边】

![_3-1744612041854.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120420iD8F892EBFB6C6358/image-size/large?v=v2&px=999 "_3-1744612041854.png")

* 打开任意一个多页文件，按【Ctrl+P】打开打印页面，点击【高级设置】

![_4-1744612041866.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120418i300FD3C74B5D68E2/image-size/large?v=v2&px=999 "_4-1744612041866.png")

5 勾选【双面打印】选择【长边翻转】或者【短边翻转】--点击打印

![_5-1744612041878.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120419iA45578B0029FA2FB/image-size/large?v=v2&px=999 "_5-1744612041878.png")

# ✅【使用指南】M208 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-M208-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336929](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-M208-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336929)*

M208 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

开机后**长按信息键**直到下方三个按键**常亮**，此时请同时按住上方**无线键**和**取消键**5秒后松手，将打印机网络恢复默认状态。

![_0-1742957307410.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119623iE3129B307D65DA07/image-size/large?v=v2&px=999 "_0-1742957307410.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_1-1742957307432.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119622i9E4B1A24CB60CC0B/image-size/large?v=v2&px=999 "_1-1742957307432.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742957307448.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119621iC915EF7D928D2A80/image-size/large?v=v2&px=999 "_2-1742957307448.png")![_3-1742957307462.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119626iAEC04EF5732037D0/image-size/large?v=v2&px=999 "_3-1742957307462.png")![_4-1742957307472.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119624i1936D016EE37C97B/image-size/large?v=v2&px=999 "_4-1742957307472.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742957307481.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119625iAED62F240A82BFE3/image-size/large?v=v2&px=999 "_5-1742957307481.png")![_6-1742957307485.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119628i130BBBA8109BA668/image-size/large?v=v2&px=999 "_6-1742957307485.png")![_7-1742957307489.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119629i5D473B12DDE191AB/image-size/large?v=v2&px=999 "_7-1742957307489.png")

3 点击搜索到的【M208 LaserJet】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742957307491.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119627i0B15760E77987A1C/image-size/large?v=v2&px=999 "_8-1742957307491.png")![_9-1742957307499.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119632i0851895CC9FABEA8/image-size/large?v=v2&px=999 "_9-1742957307499.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1742957307502.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119631iD5EFDD31CE189799/image-size/large?v=v2&px=999 "_10-1742957307502.png")![_11-1742957307504.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119630iBF95773D00F7B275/image-size/large?v=v2&px=999 "_11-1742957307504.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742957307508.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119633iA1403324FB226484/image-size/large?v=v2&px=999 "_12-1742957307508.png")![_13-1742957307513.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119635iD4D509D584653BED/image-size/large?v=v2&px=999 "_13-1742957307513.png")![_14-1742957307516.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119634i97353A098EDD9602/image-size/large?v=v2&px=999 "_14-1742957307516.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742957307520.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119636iFBA9F646FD396AEB/image-size/large?v=v2&px=999 "_15-1742957307520.png")

7 至此打印机无线配置完成

![_16-1742957307527.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119637i5C17A20C3081D749/image-size/large?v=v2&px=999 "_16-1742957307527.png")

# ✅【使用指南】M208 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-M208-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336910](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-M208-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336910)*

M208 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

开机后**长按信息键**直到下方三个按键**常亮**，此时请同时按住上方**无线键**和**取消键**5秒后松手，将打印机网络恢复默认状态。

![_0-1742956677786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119609iDD0F625636BDE4F1/image-size/large?v=v2&px=999 "_0-1742956677786.png")

**步骤二：**下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742956677802.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119607i93D2E566E078C3D4/image-size/large?v=v2&px=999 "_1-1742956677802.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742956677825.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119608iCAA41AF652FF1B58/image-size/large?v=v2&px=999 "_2-1742956677825.png")

2隐私许可点击【全部接受】

![_3-1742956677849.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119612i95855CDC440BBB6A/image-size/large?v=v2&px=999 "_3-1742956677849.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742956677857.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119611i1251006FC9CB146F/image-size/large?v=v2&px=999 "_4-1742956677857.png")![_5-1742956677862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119610i53A6805B764A60C0/image-size/large?v=v2&px=999 "_5-1742956677862.png")

4 点击搜索到的【M208 LaserJet】打印机信号

![_6-1742956677865.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119613iAAB1A3743104561E/image-size/large?v=v2&px=999 "_6-1742956677865.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_7-1742956677870.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119614i1DA53A84124B9216/image-size/large?v=v2&px=999 "_7-1742956677870.png")![_8-1742956677876.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119615iFF13150EEFCAFB0C/image-size/large?v=v2&px=999 "_8-1742956677876.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742956677882.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119616iB969A80860C6E641/image-size/large?v=v2&px=999 "_9-1742956677882.png")![_10-1742956677893.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119618iB783DEA80FEAAA95/image-size/large?v=v2&px=999 "_10-1742956677893.png")![_11-1742956677898.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119617i6B6F0AE0A4A0DF0B/image-size/large?v=v2&px=999 "_11-1742956677898.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1742956677903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119619i69CBB70986F1B589/image-size/large?v=v2&px=999 "_12-1742956677903.png")

8 进入HP Smart主页面，至此无线配置完成

![_13-1742956677916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119620i550F2AA80920C392/image-size/large?v=v2&px=999 "_13-1742956677916.png")

# ✅【使用指南】LaserJet Tank 2506dw 如何使用苹果手机实现微信云打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1336847](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1336847)*

LaserJet Tank 2506dw 如何使用苹果手机实现微信云打印

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**恢复打印机网络默认设置

开机后长按**信息键**直到下方三个按键常亮，此时请同时按住**无线键**和**取消键**5秒后松手，将打印机信号重置为初始状态。

![_0-1742896031686.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119555i0B032B8099CBD383/image-size/large?v=v2&px=999 "_0-1742896031686.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_1-1742896031719.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119556i3A8CCC125DBD20FF/image-size/large?v=v2&px=999 "_1-1742896031719.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742896031736.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119554iE32C850A41586231/image-size/large?v=v2&px=999 "_2-1742896031736.png")![_3-1742896031754.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119559iE334C2C07E3B94CF/image-size/large?v=v2&px=999 "_3-1742896031754.png")![_4-1742896031763.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119557iD4E10121F3012D10/image-size/large?v=v2&px=999 "_4-1742896031763.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742896031772.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119558i352E06BCF8BA9A1A/image-size/large?v=v2&px=999 "_5-1742896031772.png")![_6-1742896031776.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119560iDAA20A84229753F6/image-size/large?v=v2&px=999 "_6-1742896031776.png")![_7-1742896031780.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119562iB82891E4C6491717/image-size/large?v=v2&px=999 "_7-1742896031780.png")

3 点击搜索到的【2506 LaserJet Tank】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742896031784.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119561i1241431745CC1DDF/image-size/large?v=v2&px=999 "_8-1742896031784.png")![_9-1742896031792.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119565i35DCDBCAA8E53FD1/image-size/large?v=v2&px=999 "_9-1742896031792.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1742896031795.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119564iA867F5FB5894D0FD/image-size/large?v=v2&px=999 "_10-1742896031795.png")![_11-1742896031798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119563iA476654FBE737758/image-size/large?v=v2&px=999 "_11-1742896031798.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742896031802.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119566i4CF2F0A7AB2C1A21/image-size/large?v=v2&px=999 "_12-1742896031802.png")![_13-1742896031807.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119568i31057C64745F06CA/image-size/large?v=v2&px=999 "_13-1742896031807.png")![_14-1742896031810.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119567i22895CA3535A2C76/image-size/large?v=v2&px=999 "_14-1742896031810.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742896031814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119569i805D18742008D53B/image-size/large?v=v2&px=999 "_15-1742896031814.png")

7 至此设置打印机无线连接步骤已全部完成

![_16-1742896031821.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119570iE468E409A751E700/image-size/large?v=v2&px=999 "_16-1742896031821.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信打印】磁贴

![_17-1742896031827.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119571iB149A39509DF6639/image-size/large?v=v2&px=999 "_17-1742896031827.png")

2 互连打印服务界面选择【全部接受】，显示正在启用Web服务

![_18-1742896031836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119573iEDE1FA00A1212897/image-size/large?v=v2&px=999 "_18-1742896031836.png")![_19-1742896031842.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119572i6582AF5631F1DC11/image-size/large?v=v2&px=999 "_19-1742896031842.png")

3 如果打印机没有自动打印出来欢迎页，可点击【打印欢迎页】选项，会出现操作提示界面

![_20-1742896031853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119574i629A9B2FB1D37592/image-size/large?v=v2&px=999 "_20-1742896031853.png")![_21-1742896031865.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119577i3A99749583F2F2EF/image-size/large?v=v2&px=999 "_21-1742896031865.png")

4 此时请参考下面的方法进行操作，打开HP Smart进入主页面，点击【打印机图标】，点击【高级设置】，点击右上角【三个横】选项

![_22-1742896031872.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119576i4BAEA0247CC63D7F/image-size/large?v=v2&px=999 "_22-1742896031872.png")![_23-1742896031881.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119575i080172A3D130BE4F/image-size/large?v=v2&px=999 "_23-1742896031881.png")![_24-1742896031891.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119578i56C0473297589702/image-size/large?v=v2&px=999 "_24-1742896031891.png")

5 点击【HP Web服务】，点击【Web服务设置】，点击【确定】

![_25-1742896031897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119579i75C79B5E678B3EE3/image-size/large?v=v2&px=999 "_25-1742896031897.png")![_26-1742896031906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119580iDCF042EF57F354D0/image-size/large?v=v2&px=999 "_26-1742896031906.png")

6 点击【显示详细信息】，点击【访问此网站】，第一行用户名输入【admin】，第二行密码输入打印机【PIN码】，点击【登录】

注意：PIN码可在打印机内靠近硒鼓区域的标签上查找

![_27-1742896031917.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119582i07153495F160A6F3/image-size/large?v=v2&px=999 "_27-1742896031917.png")![_28-1742896031931.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119583i032BCFC8C774B303/image-size/large?v=v2&px=999 "_28-1742896031931.png")![_29-1742896031936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119581iE455DEA507A0D677/image-size/large?v=v2&px=999 "_29-1742896031936.png")

7 点击【打印信息表】

![_30-1742896031944.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119584i0D38F2E35383388A/image-size/large?v=v2&px=999 "_30-1742896031944.png")

8 打印出来带有二维码的欢迎页如下图所示：

![_31-1742896031996.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119586i5CD4FD625A803E84/image-size/large?v=v2&px=999 "_31-1742896031996.png")

9 打开微信【扫一扫】，扫描一下刚刚打印出来带有二维码的欢迎页，扫描二维码后提示【绑定打印机】，点击【开始打印】

![_32-1742896032003.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119585iADC704225E3938DF/image-size/large?v=v2&px=999 "_32-1742896032003.png")![_33-1742896032007.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119587i1792447CE677F85B/image-size/large?v=v2&px=999 "_33-1742896032007.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_34-1742896032085.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119588iFC0068B520FE89E7/image-size/large?v=v2&px=999 "_34-1742896032085.png")![_35-1742896032102.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119589iA2CCF55468B6C5B8/image-size/large?v=v2&px=999 "_35-1742896032102.png")![_36-1742896032105.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119590i7A5C3CD415EB8D35/image-size/large?v=v2&px=999 "_36-1742896032105.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_37-1742896032111.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119592i15D1ADC8519E4759/image-size/large?v=v2&px=999 "_37-1742896032111.png")![_38-1742896032117.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119591iC4F4701715717DD8/image-size/large?v=v2&px=999 "_38-1742896032117.png")

3 正在打印，请耐心等待…

![_39-1742896032127.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119593iC6ADA983D8CC0A27/image-size/large?v=v2&px=999 "_39-1742896032127.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_40-1742896032145.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119595i917C1E5E0FD45494/image-size/large?v=v2&px=999 "_40-1742896032145.png")![_41-1742896032160.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119594i1AE14AB7B8DC9905/image-size/large?v=v2&px=999 "_41-1742896032160.png")

2 勾选要打印的图片，点击下方【原图】，点击右下角【确定】

![_42-1742896032162.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119596i30D85292DDF53539/image-size/large?v=v2&px=999 "_42-1742896032162.png")![_43-1742896032167.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119597iEE1B8B94F8114EBC/image-size/large?v=v2&px=999 "_43-1742896032167.png")

3 正在打印，请耐心等待…

![_44-1742896032176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119598iE8FAFA46125117EE/image-size/large?v=v2&px=999 "_44-1742896032176.png")

# ✅【使用指南】LaserJet Tank 2506dw 如何使用安卓手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336797](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336797)*

LaserJet Tank 2506dw 如何使用安卓手机实现微信云打印功能

**操作方法：**

**步骤一：**恢复打印机网络默认设置

开机后长按**信息键**直到下方三个按键常亮，此时请同时按住**无线键**和**取消键**5秒后松手，将打印机信号重置为初始状态。

![_0-1742894595607.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119525i626372BF2CA70A69/image-size/large?v=v2&px=999 "_0-1742894595607.png")

**步骤二：**下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742894595615.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119523iF2E6800DCC52C902/image-size/large?v=v2&px=999 "_1-1742894595615.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742894595633.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119524iF1C96D48277916D5/image-size/large?v=v2&px=999 "_2-1742894595633.png")

2 隐私许可点击【全部接受】

![_3-1742894595645.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119528iE0705E4FBC8882C0/image-size/large?v=v2&px=999 "_3-1742894595645.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742894595651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119527i00D7B39BBDC7E8AB/image-size/large?v=v2&px=999 "_4-1742894595651.png")![_5-1742894595654.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119526i999F9E848E3C3E68/image-size/large?v=v2&px=999 "_5-1742894595654.png")

4 点击搜索到的【2506 LaserJet Tank】打印机信号

![_6-1742894595657.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119529i9ADB26DD54FB9C77/image-size/large?v=v2&px=999 "_6-1742894595657.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_7-1742894595659.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119530i10966747DED9747F/image-size/large?v=v2&px=999 "_7-1742894595659.png")![_8-1742894595662.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119531i6C8CF1657F7E120C/image-size/large?v=v2&px=999 "_8-1742894595662.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742894595666.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119532i1AE55BBD8E7E31E2/image-size/large?v=v2&px=999 "_9-1742894595666.png")![_10-1742894595673.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119534iC98B91FA4EC7B166/image-size/large?v=v2&px=999 "_10-1742894595673.png")![_11-1742894595677.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119533iB184FBFB99AB56E1/image-size/large?v=v2&px=999 "_11-1742894595677.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1742894595680.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119535i58937D241660F1C0/image-size/large?v=v2&px=999 "_12-1742894595680.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742894595688.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119536i7985E9B184F5AAFA/image-size/large?v=v2&px=999 "_13-1742894595688.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信云打印】磁贴

![_14-1742894595695.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119537i5B12DF19F5016438/image-size/large?v=v2&px=999 "_14-1742894595695.png")

2 互连打印服务界面选择【全部接受】，提示正在设置打印机，此过程可能需要几分钟完成

![_15-1742894595702.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119539i63CB9ADBD3F4EAA8/image-size/large?v=v2&px=999 "_15-1742894595702.png")![_16-1742894595704.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119538iE42A3923AB11FCE3/image-size/large?v=v2&px=999 "_16-1742894595704.png")

3 点击【前往小程序】，勾选【同意优化打印机】，点击【绑定打印机】，点击【开始打印】

![_17-1742894595713.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119540iE2DB5956D255ED4E/image-size/large?v=v2&px=999 "_17-1742894595713.png")![_18-1742894595718.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119542i1A40FE85241DFA3F/image-size/large?v=v2&px=999 "_18-1742894595718.png")![_19-1742894595721.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119541iA61B2C21978CE00D/image-size/large?v=v2&px=999 "_19-1742894595721.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_20-1742894595734.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119543i8749750360925D26/image-size/large?v=v2&px=999 "_20-1742894595734.png")![_21-1742894595746.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119546i61BDB358515E1D6F/image-size/large?v=v2&px=999 "_21-1742894595746.png")![_22-1742894595748.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119544i424B14890F3DDA60/image-size/large?v=v2&px=999 "_22-1742894595748.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_23-1742894595751.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119545i935A7A6A1DC3A034/image-size/large?v=v2&px=999 "_23-1742894595751.png")![_24-1742894595755.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119547i27CE1EB4A700D4BF/image-size/large?v=v2&px=999 "_24-1742894595755.png")

3 正在打印，请耐心等待…

![_25-1742894595763.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119548i960FCF74E8CC78FF/image-size/large?v=v2&px=999 "_25-1742894595763.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_26-1742894595776.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119549i7178D52624F9EB09/image-size/large?v=v2&px=999 "_26-1742894595776.png")![_27-1742894595787.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119551iFAC4DDC3632A88C8/image-size/large?v=v2&px=999 "_27-1742894595787.png")

2 找到要打印的照片，按个人需求可点击下方【原图】，点击右下角【确定】，调整打印设置选项后点击【打印】

![_28-1742894595799.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119552i8F44A18913D9CBDA/image-size/large?v=v2&px=999 "_28-1742894595799.png")![_29-1742894595803.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119550i516B382A59638291/image-size/large?v=v2&px=999 "_29-1742894595803.png")

3 正在打印，请耐心等待…

![_30-1742894595809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119553iFDF02AF1548FFEB7/image-size/large?v=v2&px=999 "_30-1742894595809.png")

# ✅【使用指南】LaserJet Tank 2506dw 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336763](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336763)*

LaserJet Tank 2506dw 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**恢复打印机网络默认设置

开机后长按**信息键**直到下方三个按键常亮，此时请同时按住**无线键**和**取消键**5秒后松手，将打印机信号重置为初始状态。

![_0-1742894196987.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119505i112F0C63432A9074/image-size/large?v=v2&px=999 "_0-1742894196987.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_1-1742894197006.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119506i15E1736F5EF83B83/image-size/large?v=v2&px=999 "_1-1742894197006.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742894197021.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119504i2590081A4AD4CD74/image-size/large?v=v2&px=999 "_2-1742894197021.png")![_3-1742894197033.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119509i50C141CE9EEB4810/image-size/large?v=v2&px=999 "_3-1742894197033.png")![_4-1742894197040.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119507iFC1660E42DD24648/image-size/large?v=v2&px=999 "_4-1742894197040.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742894197049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119508i73F6F59D360F868F/image-size/large?v=v2&px=999 "_5-1742894197049.png")![_6-1742894197053.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119510i625083179A5FC722/image-size/large?v=v2&px=999 "_6-1742894197053.png")![_7-1742894197056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119511iD7A75E58103B44BB/image-size/large?v=v2&px=999 "_7-1742894197056.png")

3 点击搜索到的【2506 LaserJet Tank】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742894197057.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119512iA47C3E7F1E7AE9C8/image-size/large?v=v2&px=999 "_8-1742894197057.png")![_9-1742894197064.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119515i4B5340D87D718432/image-size/large?v=v2&px=999 "_9-1742894197064.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1742894197066.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119513iD7DE01DC7474EC25/image-size/large?v=v2&px=999 "_10-1742894197066.png")![_11-1742894197068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119514i43E03B16968F2AE2/image-size/large?v=v2&px=999 "_11-1742894197068.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742894197071.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119517i37890D844EE4F183/image-size/large?v=v2&px=999 "_12-1742894197071.png")![_13-1742894197075.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119518i9D1A6C6A5FC97485/image-size/large?v=v2&px=999 "_13-1742894197075.png")![_14-1742894197078.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119516iA23D5799AF9EE99C/image-size/large?v=v2&px=999 "_14-1742894197078.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742894197081.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119519i1691CDE1091C928E/image-size/large?v=v2&px=999 "_15-1742894197081.png")

7 至此设置打印机无线连接步骤已全部完成

![_16-1742894197086.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119520i758C8A0A61876DAD/image-size/large?v=v2&px=999 "_16-1742894197086.png")

# ✅【使用指南】LaserJet Tank 2506dw 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336743](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-LaserJet-Tank-2506dw-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336743)*

LaserJet Tank 2506dw 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

**步骤一：**恢复打印机网络默认设置

开机后长按**信息键**直到下方三个按键常亮，此时请同时按住**无线键**和**取消键**5秒后松手，将打印机信号重置为初始状态。

![_0-1742893188357.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119491iE5453E0A26549634/image-size/large?v=v2&px=999 "_0-1742893188357.png")

**步骤二：**下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742893188371.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119490i455C3B7A64B7F9D9/image-size/large?v=v2&px=999 "_1-1742893188371.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742893188384.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119492iE2EC5407536CF7D7/image-size/large?v=v2&px=999 "_2-1742893188384.png")

2 隐私许可点击【全部接受】

![_3-1742893188398.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119495iE904B8854462F92F/image-size/large?v=v2&px=999 "_3-1742893188398.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742893188404.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119494i91F1E3D098C008D8/image-size/large?v=v2&px=999 "_4-1742893188404.png")![_5-1742893188407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119493iAB400A63173B89B7/image-size/large?v=v2&px=999 "_5-1742893188407.png")

4 点击搜索到的【2506 LaserJet Tank】打印机信号

![_6-1742893188409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119496iB7E76672981C667E/image-size/large?v=v2&px=999 "_6-1742893188409.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_7-1742893188412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119498i7061E8528AB3B4CC/image-size/large?v=v2&px=999 "_7-1742893188412.png")![_8-1742893188415.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119497i0D7E5FEC06560BA1/image-size/large?v=v2&px=999 "_8-1742893188415.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742893188418.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119499i3505096B47069209/image-size/large?v=v2&px=999 "_9-1742893188418.png")![_10-1742893188426.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119501iC3B2E62961BDC5AC/image-size/large?v=v2&px=999 "_10-1742893188426.png")![_11-1742893188430.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119500i379F8997C98D4D10/image-size/large?v=v2&px=999 "_11-1742893188430.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1742893188433.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119502i6374DF1804D829FB/image-size/large?v=v2&px=999 "_12-1742893188433.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742893188440.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119503i48772A5568BDF4E4/image-size/large?v=v2&px=999 "_13-1742893188440.png")

# ✅【使用指南】DJ4800系列 如何使用苹果手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336728](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336728)*

DJ4800系列 如何使用苹果手机实现微信云打印功能

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742892540801.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119449i82712B876CED4660/image-size/large?v=v2&px=999 "_0-1742892540801.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载HP Smart，然后打开下载完成的HP Smart App

![_1-1742892540820.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119451iEC32DB9E983DD1B8/image-size/large?v=v2&px=999 "_1-1742892540820.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742892540833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119450i42B4C20BB59129C1/image-size/large?v=v2&px=999 "_2-1742892540833.png")![_3-1742892540846.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119454i69C8B2CD90BB792B/image-size/large?v=v2&px=999 "_3-1742892540846.png")![_4-1742892540854.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119452i57DCC7022E08A590/image-size/large?v=v2&px=999 "_4-1742892540854.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742892540862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119453i93EB9F62D3F704A3/image-size/large?v=v2&px=999 "_5-1742892540862.png")![_6-1742892540865.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119455i0145C0BCAB6FA59D/image-size/large?v=v2&px=999 "_6-1742892540865.png")![_7-1742892540868.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119456iD180550E1280A5D4/image-size/large?v=v2&px=999 "_7-1742892540868.png")

3 点击搜索到的【DeskJet 4800 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742892540871.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119457iDF207C8123DFA27C/image-size/large?v=v2&px=999 "_8-1742892540871.png")![_9-1742892540878.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119460i577FE7F748BE6F0C/image-size/large?v=v2&px=999 "_9-1742892540878.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1742892540880.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119458iFB2395F38B8DA521/image-size/large?v=v2&px=999 "_10-1742892540880.png")![_11-1742892540883.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119459i60BB763D1E53FFD9/image-size/large?v=v2&px=999 "_11-1742892540883.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742892540886.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119461i43E213EC1867D68E/image-size/large?v=v2&px=999 "_12-1742892540886.png")![_13-1742892540890.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119463i34F83D41C4F12883/image-size/large?v=v2&px=999 "_13-1742892540890.png")![_14-1742892540892.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119462iFF4AA1D17635AC3B/image-size/large?v=v2&px=999 "_14-1742892540892.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742892540896.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119464i4C6E217EEF61CF17/image-size/large?v=v2&px=999 "_15-1742892540896.png")

7 至此设置打印机无线连接步骤已全部完成

![_16-1742892540901.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119465i6B0650746C0D7FEB/image-size/large?v=v2&px=999 "_16-1742892540901.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信打印】磁贴

![_17-1742892540907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119466i7A294689E35FF5D7/image-size/large?v=v2&px=999 "_17-1742892540907.png")

2 互连打印服务界面选择【全部接受】，显示正在启用Web服务

![_18-1742892540914.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119467iAA226AA2BD32528D/image-size/large?v=v2&px=999 "_18-1742892540914.png")![_19-1742892540919.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119468i62A77D9AEDC154FB/image-size/large?v=v2&px=999 "_19-1742892540919.png")

3 点击【打印欢迎页】，显示正在打印欢迎页

![_20-1742892540928.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119469i35E49E52CE380254/image-size/large?v=v2&px=999 "_20-1742892540928.png")![_21-1742892540933.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119470iCA26DA147A14F4D2/image-size/large?v=v2&px=999 "_21-1742892540933.png")

4 打印出来带有二维码的欢迎页如下图所示：

![_22-1742892540969.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119472i0583F8476B1C4061/image-size/large?v=v2&px=999 "_22-1742892540969.png")

5 打开微信【扫一扫】，扫描一下刚刚打印出来带有二维码的欢迎页

![_23-1742892540972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119471iA98A7FC6DB3DC11F/image-size/large?v=v2&px=999 "_23-1742892540972.png")![_24-1742892540985.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119475iDDB22F6D6CC92EC6/image-size/large?v=v2&px=999 "_24-1742892540985.png")

6 扫描二维码后提示【绑定打印机】，点击【开始打印】

![_25-1742892540998.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119474i942CEA958258F9FA/image-size/large?v=v2&px=999 "_25-1742892540998.png")![_26-1742892541008.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119473i9D5DCE5A0E73CA79/image-size/large?v=v2&px=999 "_26-1742892541008.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_27-1742892541019.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119478iBE95F27C5397147C/image-size/large?v=v2&px=999 "_27-1742892541019.png")![_28-1742892541028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119477iE18C11167A48989E/image-size/large?v=v2&px=999 "_28-1742892541028.png")![_29-1742892541030.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119476i8A92A94FD8C934FD/image-size/large?v=v2&px=999 "_29-1742892541030.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_30-1742892541033.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119479i15CB6CF54DA49F59/image-size/large?v=v2&px=999 "_30-1742892541033.png")![_31-1742892541038.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119480i462140A6383A7C3D/image-size/large?v=v2&px=999 "_31-1742892541038.png")

3 打印结果通知点击【允许】，正在打印，请耐心等待…

![_32-1742892541042.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119481i3962F04A24861D4F/image-size/large?v=v2&px=999 "_32-1742892541042.png")![_33-1742892541049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119482i31F09AB06F88081D/image-size/large?v=v2&px=999 "_33-1742892541049.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_34-1742892541060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119484iE267B4E3E18AD08A/image-size/large?v=v2&px=999 "_34-1742892541060.png")![_35-1742892541068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119483iBE499F042716E1EE/image-size/large?v=v2&px=999 "_35-1742892541068.png")

2 勾选要打印的图片，点击下方【原图】，点击右下角【确定】

![_36-1742892541071.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119485iD7EF64E7AF7BDA39/image-size/large?v=v2&px=999 "_36-1742892541071.png")![_37-1742892541078.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119487iBA14D53A64ACDC7A/image-size/large?v=v2&px=999 "_37-1742892541078.png")

3 打印结果通知点击【允许】，正在打印，请耐心等待…

![_38-1742892541084.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119486iC69DD79FEBDE5EFD/image-size/large?v=v2&px=999 "_38-1742892541084.png")![_39-1742892541092.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119488i3CFC83A76BC08573/image-size/large?v=v2&px=999 "_39-1742892541092.png")

# ✅【使用指南】DJ4800系列 如何使用安卓手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336684](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336684)*

DJ4800系列 如何使用安卓手机实现微信云打印功能

**操作方法：**

步骤一：恢复打印机网络默认设置

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742891485786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119418i60193F5F59E8AEE3/image-size/large?v=v2&px=999 "_0-1742891485786.png")

步骤二：下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742891485799.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119417iA263EAC55808A9DF/image-size/large?v=v2&px=999 "_1-1742891485799.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742891485814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119419i821D99E707CDDAB8/image-size/large?v=v2&px=999 "_2-1742891485814.png")

2 隐私许可点击【全部接受】

![_3-1742891485828.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119422iBB1229C7682E0D04/image-size/large?v=v2&px=999 "_3-1742891485828.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742891485835.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119421iC67F529B4A7E477D/image-size/large?v=v2&px=999 "_4-1742891485835.png")![_5-1742891485839.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119420i27EED52F6A9B88F5/image-size/large?v=v2&px=999 "_5-1742891485839.png")

4 点击搜索到的【DeskJet 4800 series】打印机信号，搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_6-1742891485842.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119424i8D7BCC24C74B8DBD/image-size/large?v=v2&px=999 "_6-1742891485842.png")![_7-1742891485846.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119423i0A06A9EE14BDB2D0/image-size/large?v=v2&px=999 "_7-1742891485846.png")![_8-1742891485850.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119425iA83FB994BEB27C37/image-size/large?v=v2&px=999 "_8-1742891485850.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742891485855.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119427i4CE61FC0913214B5/image-size/large?v=v2&px=999 "_9-1742891485855.png")![_10-1742891485863.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119428iBF23A55EE0B15426/image-size/large?v=v2&px=999 "_10-1742891485863.png")![_11-1742891485867.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119426iCC226C58C5737D31/image-size/large?v=v2&px=999 "_11-1742891485867.png")

6 设置完成页面可点击【跳过打印页面】

![_12-1742891485873.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119429i1AB95C61A7F3FBF6/image-size/large?v=v2&px=999 "_12-1742891485873.png")

7 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742891485885.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119431i5092F06CC9F6B76F/image-size/large?v=v2&px=999 "_13-1742891485885.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信云打印】磁贴

![_14-1742891485894.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119430iAA1D6F8A4CF71DB2/image-size/large?v=v2&px=999 "_14-1742891485894.png")

2 互连打印服务界面选择【全部接受】，提示正在设置打印机，此过程可能需要几分钟完成

![_15-1742891485903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119433iAE83010CCCD11B6C/image-size/large?v=v2&px=999 "_15-1742891485903.png")![_16-1742891485904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119432iFDF0EDA0ACD002C3/image-size/large?v=v2&px=999 "_16-1742891485904.png")

3 点击【前往小程序】，点击【绑定打印机】，点击【开始打印】

![_17-1742891485916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119434iC67827BD426D249C/image-size/large?v=v2&px=999 "_17-1742891485916.png")![_18-1742891485921.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119436i0197A7F569BCA76B/image-size/large?v=v2&px=999 "_18-1742891485921.png")![_19-1742891485923.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119435i22A68E20B5D91143/image-size/large?v=v2&px=999 "_19-1742891485923.png")

步骤五：微信打印文档和照片

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_20-1742891485937.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119437iAB5DCD1B49620CC0/image-size/large?v=v2&px=999 "_20-1742891485937.png")![_21-1742891485970.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119440i434C4427A92D0612/image-size/large?v=v2&px=999 "_21-1742891485970.png")![_22-1742891485972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119438i3B67D2948E6B0A90/image-size/large?v=v2&px=999 "_22-1742891485972.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_23-1742891485976.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119439iDB6C5B2A0E74DBF9/image-size/large?v=v2&px=999 "_23-1742891485976.png")![_24-1742891485980.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119441i91EE1F82F93190A7/image-size/large?v=v2&px=999 "_24-1742891485980.png")

3 正在打印，请耐心等待…

![_25-1742891485989.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119442i2B9680584D99DFBB/image-size/large?v=v2&px=999 "_25-1742891485989.png")

微信打印照片

1 选择【照片打印】，点击【从手机相册中选择】

![_26-1742891486003.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119443iE11502CAEEC05D61/image-size/large?v=v2&px=999 "_26-1742891486003.png")![_27-1742891486014.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119446i959A2BEC0C9CBB95/image-size/large?v=v2&px=999 "_27-1742891486014.png")

2 勾选要打印的图片，点击下方【原图】，点击右上角【完成】

![_28-1742891486016.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119444iAE6B17BED6598D24/image-size/large?v=v2&px=999 "_28-1742891486016.png")![_29-1742891486021.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119445i15FE862A808994A3/image-size/large?v=v2&px=999 "_29-1742891486021.png")

3 正在打印，请耐心等待…

![_30-1742891486030.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119447iA720137A67FFEB06/image-size/large?v=v2&px=999 "_30-1742891486030.png")

# ✅【使用指南】DJ4800系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336648](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336648)*

DJ4800系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742890670721.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119400i66A89FB293E42651/image-size/large?v=v2&px=999 "_0-1742890670721.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载HP Smart，然后打开下载完成的HP Smart App

![_1-1742890670745.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119402i67ADDCAE5CA46E84/image-size/large?v=v2&px=999 "_1-1742890670745.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742890670758.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119401iCE0128EA131A18D5/image-size/large?v=v2&px=999 "_2-1742890670758.png")![_3-1742890670775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119405iC9BE6E38D91D3325/image-size/large?v=v2&px=999 "_3-1742890670775.png")![_4-1742890670783.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119403iF458A4409951979C/image-size/large?v=v2&px=999 "_4-1742890670783.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742890670791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119404iAA0AC1FEC58513D4/image-size/large?v=v2&px=999 "_5-1742890670791.png")![_6-1742890670794.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119407iDBC80A1B4088CFE7/image-size/large?v=v2&px=999 "_6-1742890670794.png")![_7-1742890670798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119406iA20D9888BD8573F4/image-size/large?v=v2&px=999 "_7-1742890670798.png")

3 点击搜索到的【DeskJet 4800 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742890670801.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119408iCFD9A32798FE6492/image-size/large?v=v2&px=999 "_8-1742890670801.png")![_9-1742890670807.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119411iA5A3C839E6B47F2E/image-size/large?v=v2&px=999 "_9-1742890670807.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1742890670810.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119409i5CE864F3A1BE2505/image-size/large?v=v2&px=999 "_10-1742890670810.png")![_11-1742890670812.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119410i9F181BED728623B1/image-size/large?v=v2&px=999 "_11-1742890670812.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742890670815.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119412i550584DD24A8AF76/image-size/large?v=v2&px=999 "_12-1742890670815.png")![_13-1742890670820.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119414iB3E44AAA87412089/image-size/large?v=v2&px=999 "_13-1742890670820.png")![_14-1742890670822.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119413i3E3238F3D7430C9F/image-size/large?v=v2&px=999 "_14-1742890670822.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742890670825.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119415iC14C1651655CC170/image-size/large?v=v2&px=999 "_15-1742890670825.png")

7 至此设置打印机无线连接步骤已全部完成

![_16-1742890670832.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119416i80597E68B73BEF60/image-size/large?v=v2&px=999 "_16-1742890670832.png")

# ✅【使用指南】DJ4800系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336630](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4800xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336630)*

DJ4800系列 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

**步骤一：**恢复打印机网络默认设置

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742890342238.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119386iFB39D6D88769F2BB/image-size/large?v=v2&px=999 "_0-1742890342238.png")

**步骤二：**下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742890342252.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119387iE4C2243F11605601/image-size/large?v=v2&px=999 "_1-1742890342252.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742890342272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119388iED72789C2FAD5E6A/image-size/large?v=v2&px=999 "_2-1742890342272.png")

2 隐私许可点击【全部接受】

![_3-1742890342285.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119391i9D4CA04C71FB6980/image-size/large?v=v2&px=999 "_3-1742890342285.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742890342294.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119390i0377284BEC35C509/image-size/large?v=v2&px=999 "_4-1742890342294.png")![_5-1742890342298.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119389iDAC59FC7A36EE6D7/image-size/large?v=v2&px=999 "_5-1742890342298.png")

4 点击搜索到的【DeskJet 4800 series】打印机信号，搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_6-1742890342301.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119392iF9376091B111A71A/image-size/large?v=v2&px=999 "_6-1742890342301.png")![_7-1742890342304.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119394i4CF481B85DF04CFE/image-size/large?v=v2&px=999 "_7-1742890342304.png")![_8-1742890342308.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119393i2C517202064ED228/image-size/large?v=v2&px=999 "_8-1742890342308.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742890342311.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119395i05C294B698C1C288/image-size/large?v=v2&px=999 "_9-1742890342311.png")![_10-1742890342319.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119397i3895471D90B23150/image-size/large?v=v2&px=999 "_10-1742890342319.png")![_11-1742890342323.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119396iC0DE18657CF4D1DF/image-size/large?v=v2&px=999 "_11-1742890342323.png")

6 设置完成页面可点击【跳过打印页面】

![_12-1742890342328.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119398i80368923FA1E5231/image-size/large?v=v2&px=999 "_12-1742890342328.png")

7 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742890342339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119399iA714589C712DEDAF/image-size/large?v=v2&px=999 "_13-1742890342339.png")

# ✅【使用指南】DJ4200系列 如何使用苹果手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336610](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336610)*

DJ4200系列 如何使用苹果手机实现微信云打印功能

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742889044351.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119348i0E84879CF4AD7C5B/image-size/large?v=v2&px=999 "_0-1742889044351.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_1-1742889044377.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119350iEE8770AC92AD76FA/image-size/large?v=v2&px=999 "_1-1742889044377.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742889044396.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119349iFBB3630DE8FED7B3/image-size/large?v=v2&px=999 "_2-1742889044396.png")![_3-1742889044408.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119353iD708A8B2D44F929F/image-size/large?v=v2&px=999 "_3-1742889044408.png")![_4-1742889044416.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119351iC24CF0CA32E21FCD/image-size/large?v=v2&px=999 "_4-1742889044416.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742889044424.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119352i148458990388E983/image-size/large?v=v2&px=999 "_5-1742889044424.png")![_6-1742889044427.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119356i1DFA3CFA658A5F1C/image-size/large?v=v2&px=999 "_6-1742889044427.png")![_7-1742889044431.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119355iF5ED0897108885BB/image-size/large?v=v2&px=999 "_7-1742889044431.png")

3 点击搜索到的【DeskJet 4200 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742889044433.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119354i0B694B18BA4CCC28/image-size/large?v=v2&px=999 "_8-1742889044433.png")![_9-1742889044440.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119359i9136AE2BF599FAA7/image-size/large?v=v2&px=999 "_9-1742889044440.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持2.4G网络

![_10-1742889044442.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119357iCEE35731A3265C77/image-size/large?v=v2&px=999 "_10-1742889044442.png")![_11-1742889044445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119358i437DD76599AAA1C8/image-size/large?v=v2&px=999 "_11-1742889044445.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742889044448.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119360i4814FFAB084E80E8/image-size/large?v=v2&px=999 "_12-1742889044448.png")![_13-1742889044451.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119362i36FC2A681746B7AC/image-size/large?v=v2&px=999 "_13-1742889044451.png")![_14-1742889044454.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119361i355EB37C7BA825AB/image-size/large?v=v2&px=999 "_14-1742889044454.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742889044457.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119363iEB22E7216EB30D0D/image-size/large?v=v2&px=999 "_15-1742889044457.png")

7 至此打印机无线配置完成

![_16-1742889044463.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119364iCB586006A55501E8/image-size/large?v=v2&px=999 "_16-1742889044463.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信打印】磁贴

![_17-1742889044469.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119365iC71649DC37C83589/image-size/large?v=v2&px=999 "_17-1742889044469.png")

2 互连打印服务界面选择【全部接受】，显示正在启用Web服务

![_18-1742889044476.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119366i6549A4744F62E826/image-size/large?v=v2&px=999 "_18-1742889044476.png")![_19-1742889044482.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119367i50CFD28E699E4EE0/image-size/large?v=v2&px=999 "_19-1742889044482.png")

3 点击【打印欢迎页】，显示正在打印欢迎页

![_20-1742889044491.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119368i65554C3DF502090B/image-size/large?v=v2&px=999 "_20-1742889044491.png")![_21-1742889044496.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119370i2309B7F049C4DCAF/image-size/large?v=v2&px=999 "_21-1742889044496.png")

4 打印出来带有二维码的欢迎页如下图所示：

![_22-1742889044534.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119371i890535D277DEFB64/image-size/large?v=v2&px=999 "_22-1742889044534.png")

5 打开微信【扫一扫】，扫描一下刚刚打印出来带有二维码的欢迎页

![_23-1742889044537.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119369i008469AD048D9250/image-size/large?v=v2&px=999 "_23-1742889044537.png")![_24-1742889044549.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119374iE232481C453001DC/image-size/large?v=v2&px=999 "_24-1742889044549.png")

6 扫描二维码后提示【绑定打印机】，点击【开始打印】

![_25-1742889044554.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119373i516E87D429E829C3/image-size/large?v=v2&px=999 "_25-1742889044554.png")![_26-1742889044556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119372i473F6E467C5D0C8D/image-size/large?v=v2&px=999 "_26-1742889044556.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_27-1742889044569.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119377iDC7B4B8926584234/image-size/large?v=v2&px=999 "_27-1742889044569.png")![_28-1742889044581.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119376iB10708731DA5ADC0/image-size/large?v=v2&px=999 "_28-1742889044581.png")![_29-1742889044583.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119375iB6A2944D70230584/image-size/large?v=v2&px=999 "_29-1742889044583.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_30-1742889044587.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119379iF3AAB3F8ACD06FCC/image-size/large?v=v2&px=999 "_30-1742889044587.png")![_31-1742889044590.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119378i94DEB708EF7A19AC/image-size/large?v=v2&px=999 "_31-1742889044590.png")

3 正在打印，请耐心等待…

![_32-1742889044624.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119380iED86748953A6D75D/image-size/large?v=v2&px=999 "_32-1742889044624.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_33-1742889044638.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119382i6842934D4692F6A3/image-size/large?v=v2&px=999 "_33-1742889044638.png")![_34-1742889044650.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119383iCF9CC90FF095D8FB/image-size/large?v=v2&px=999 "_34-1742889044650.png")

2 勾选要打印的图片，点击下方【原图】，点击右下角【确定】

![_35-1742889044651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119381iD1677442FCEE7F5B/image-size/large?v=v2&px=999 "_35-1742889044651.png")![_36-1742889044655.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119384i6683D2F4A9C0F802/image-size/large?v=v2&px=999 "_36-1742889044655.png")

3 正在打印，请耐心等待…

![_37-1742889044662.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119385i9F409BBB1A533EE7/image-size/large?v=v2&px=999 "_37-1742889044662.png")

# ✅【使用指南】DJ4200系列 如何使用安卓手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336569](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1336569)*

DJ4200系列 如何使用安卓手机实现微信云打印功能

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742888609076.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119317i259841F5018E4602/image-size/large?v=v2&px=999 "_0-1742888609076.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742888609094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119318i18E42F34827C0B03/image-size/large?v=v2&px=999 "_1-1742888609094.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742888609107.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119319iF90DA45E8F1ED436/image-size/large?v=v2&px=999 "_2-1742888609107.png")

2 隐私许可点击【全部接受】

![_3-1742888609128.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119322iBC68E9E85CDB3276/image-size/large?v=v2&px=999 "_3-1742888609128.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742888609133.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119321i78ED90169CCE52E9/image-size/large?v=v2&px=999 "_4-1742888609133.png")![_5-1742888609137.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119320iF6BBE2EDF7F27CB5/image-size/large?v=v2&px=999 "_5-1742888609137.png")

4 点击搜索到的【DeskJet 4200 series】打印机信号

![_6-1742888609141.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119323iD0A2E9D671462A3B/image-size/large?v=v2&px=999 "_6-1742888609141.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_7-1742888609143.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119324iFD9ED117B9E28D2F/image-size/large?v=v2&px=999 "_7-1742888609143.png")![_8-1742888609148.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119325i4655A4384AE442BC/image-size/large?v=v2&px=999 "_8-1742888609148.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742888609151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119326i296BA231B382697E/image-size/large?v=v2&px=999 "_9-1742888609151.png")![_10-1742888609159.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119328i0C4C215E716DB97C/image-size/large?v=v2&px=999 "_10-1742888609159.png")![_11-1742888609163.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119327i4C31A7FFBF5B74A5/image-size/large?v=v2&px=999 "_11-1742888609163.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1742888609168.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119329i038A36CEA88A610D/image-size/large?v=v2&px=999 "_12-1742888609168.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742888609176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119330i29F681324409EDFE/image-size/large?v=v2&px=999 "_13-1742888609176.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信云打印】磁贴

![_14-1742888609183.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119331i4E28FAD697964634/image-size/large?v=v2&px=999 "_14-1742888609183.png")

2 互连打印服务界面选择【全部接受】，提示正在设置打印机，此过程可能需要几分钟完成

![_15-1742888609192.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119333iA67159F1B76A092E/image-size/large?v=v2&px=999 "_15-1742888609192.png")![_16-1742888609193.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119332i9A3D6CCC5A4C94E2/image-size/large?v=v2&px=999 "_16-1742888609193.png")

3 点击【前往小程序】，点击【绑定打印机】，点击【开始打印】

![_17-1742888609205.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119334i5C03CF5353ED5DD3/image-size/large?v=v2&px=999 "_17-1742888609205.png")![_18-1742888609210.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119336i84A88155F783BBAD/image-size/large?v=v2&px=999 "_18-1742888609210.png")![_19-1742888609212.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119335i512D5FE715309014/image-size/large?v=v2&px=999 "_19-1742888609212.png")

步骤五：微信打印文档和照片

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_20-1742888609226.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119337i5E353038DF4A24A5/image-size/large?v=v2&px=999 "_20-1742888609226.png")![_21-1742888609239.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119340i826784DDFF2B1E60/image-size/large?v=v2&px=999 "_21-1742888609239.png")![_22-1742888609241.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119338i9B2372502563D5B9/image-size/large?v=v2&px=999 "_22-1742888609241.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_23-1742888609244.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119339i1BECBECD6C10401A/image-size/large?v=v2&px=999 "_23-1742888609244.png")![_24-1742888609248.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119341iBD9E6BDB3A60CEF8/image-size/large?v=v2&px=999 "_24-1742888609248.png")

3 正在打印，请耐心等待…

![_25-1742888609255.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119342i3DA25942609E3378/image-size/large?v=v2&px=999 "_25-1742888609255.png")

微信打印照片

1 选择【照片打印】，点击【从手机相册中选择】

![_26-1742888609269.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119343i68EBBC10D69E45EA/image-size/large?v=v2&px=999 "_26-1742888609269.png")![_27-1742888609280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119345i0B467324410DD5C0/image-size/large?v=v2&px=999 "_27-1742888609280.png")

2 勾选要打印的图片，点击下方【原图】，点击右上角【确定】，点击【打印】

![_28-1742888609294.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119346i2348864B647182B9/image-size/large?v=v2&px=999 "_28-1742888609294.png")![_29-1742888609299.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119344i3A16D279B6980876/image-size/large?v=v2&px=999 "_29-1742888609299.png")

3 正在打印，请耐心等待…

![_30-1742888609304.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119347i79AF472987188717/image-size/large?v=v2&px=999 "_30-1742888609304.png")

# ✅【使用指南】DJ4200系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336536](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336536)*

DJ4200系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742888341437.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119299iD9D40F9F948ECC29/image-size/large?v=v2&px=999 "_0-1742888341437.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_1-1742888341460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119301iB3DCC454E729646A/image-size/large?v=v2&px=999 "_1-1742888341460.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1742888341509.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119300i3D5DDB3B2E2CAB96/image-size/large?v=v2&px=999 "_2-1742888341509.png")![_3-1742888341521.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119304i071E69035FB6BD54/image-size/large?v=v2&px=999 "_3-1742888341521.png")![_4-1742888341531.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119302iBA5B22BBFBBE0B54/image-size/large?v=v2&px=999 "_4-1742888341531.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1742888341540.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119303iACB878C47411DB45/image-size/large?v=v2&px=999 "_5-1742888341540.png")![_6-1742888341543.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119305iF6252578F0A20308/image-size/large?v=v2&px=999 "_6-1742888341543.png")![_7-1742888341546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119306i181716BDCD67DEF8/image-size/large?v=v2&px=999 "_7-1742888341546.png")

3 点击搜索到的【DeskJet 4200 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1742888341548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119308i1CFB1F9DCF41C693/image-size/large?v=v2&px=999 "_8-1742888341548.png")![_9-1742888341555.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119311iDE1D752A16CF95A5/image-size/large?v=v2&px=999 "_9-1742888341555.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持2.4G网络

![_10-1742888341557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119309iE4E61D6E4240073E/image-size/large?v=v2&px=999 "_10-1742888341557.png")![_11-1742888341563.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119310i3E36D28B05522B52/image-size/large?v=v2&px=999 "_11-1742888341563.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1742888341566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119312iDC68EF62AC0DDCB0/image-size/large?v=v2&px=999 "_12-1742888341566.png")![_13-1742888341571.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119314i5700AEEDBB752691/image-size/large?v=v2&px=999 "_13-1742888341571.png")![_14-1742888341573.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119313iA8CF3B7AF0049BEA/image-size/large?v=v2&px=999 "_14-1742888341573.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1742888341576.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119315i2BDAFF04C47F7305/image-size/large?v=v2&px=999 "_15-1742888341576.png")

7 至此打印机无线配置完成

![_16-1742888341583.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119316iD9FBE947E08B671E/image-size/large?v=v2&px=999 "_16-1742888341583.png")

# ✅【使用指南】DJ4200系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336513](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4200xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1336513)*

DJ4200系列 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1742887784335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119282i431BB262710B6067/image-size/large?v=v2&px=999 "_0-1742887784335.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1742887784348.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119283i0DD4D05E46F89152/image-size/large?v=v2&px=999 "_1-1742887784348.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1742887784365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119284iC40E8FBE8AB70BB0/image-size/large?v=v2&px=999 "_2-1742887784365.png")

2 隐私许可点击【全部接受】

![_3-1742887784378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119287i69B6CBB7A7DFADF6/image-size/large?v=v2&px=999 "_3-1742887784378.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1742887784384.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119286i25B13C83C95EB0F6/image-size/large?v=v2&px=999 "_4-1742887784384.png")![_5-1742887784388.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119285i7EC445EF21C02612/image-size/large?v=v2&px=999 "_5-1742887784388.png")

4 点击搜索到的【DeskJet 4200 series】打印机信号

![_6-1742887784391.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119288i34CAF3FC4ABA2F6E/image-size/large?v=v2&px=999 "_6-1742887784391.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_7-1742887784394.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119289i662FFD2B3EF0874A/image-size/large?v=v2&px=999 "_7-1742887784394.png")![_8-1742887784396.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119290iD656697C56C028B3/image-size/large?v=v2&px=999 "_8-1742887784396.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1742887784399.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119291i4EE02425051BB2FD/image-size/large?v=v2&px=999 "_9-1742887784399.png")![_10-1742887784406.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119293i960CD941CD67CA53/image-size/large?v=v2&px=999 "_10-1742887784406.png")![_11-1742887784411.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119292i8A20DCF676DDFAD8/image-size/large?v=v2&px=999 "_11-1742887784411.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1742887784416.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119294iAEFCA1FD8F9581D1/image-size/large?v=v2&px=999 "_12-1742887784416.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1742887784424.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119295i207BD297394DF8A5/image-size/large?v=v2&px=999 "_13-1742887784424.png")

# ✅【使用指南】DJ2800系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2800xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333631](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2800xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333631)*

DJ2800系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_14-1741343891070.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118342i6042A6F83576EBAD/image-size/large?v=v2&px=999 "_14-1741343891070.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_15-1741343891089.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118344i2A9CFF6A785CEE24/image-size/large?v=v2&px=999 "_15-1741343891089.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_16-1741343891102.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118343iAAE977BE690CE2B7/image-size/large?v=v2&px=999 "_16-1741343891102.png")

![_17-1741343891115.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118347iA2496E7F5FC99B87/image-size/large?v=v2&px=999 "_17-1741343891115.png")

![_18-1741343891123.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118345i301705888552E014/image-size/large?v=v2&px=999 "_18-1741343891123.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_19-1741343891130.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118346iBE742B81F5BDB78A/image-size/large?v=v2&px=999 "_19-1741343891130.png")

![_20-1741343891133.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118348iFB92470C4B81CE7D/image-size/large?v=v2&px=999 "_20-1741343891133.png")

![_21-1741343891136.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118350i40E94F842F2E5A84/image-size/large?v=v2&px=999 "_21-1741343891136.png")

3 点击搜索到的【DeskJet 2800 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_22-1741343891138.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118349i07CD4AC1FC01B67C/image-size/large?v=v2&px=999 "_22-1741343891138.png")

![_23-1741343891145.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118353iDC7A517D47256877/image-size/large?v=v2&px=999 "_23-1741343891145.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持2.4G网络

![_24-1741343891147.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118351iC169AE9EA9F00361/image-size/large?v=v2&px=999 "_24-1741343891147.png")

![_25-1741343891149.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118352i5820B1F819E05ECA/image-size/large?v=v2&px=999 "_25-1741343891149.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_26-1741343891152.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118354i06104F01EE90BBC5/image-size/large?v=v2&px=999 "_26-1741343891152.png")

![_27-1741343891156.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118355iD42CEFE23E2B6939/image-size/large?v=v2&px=999 "_27-1741343891156.png")

![_28-1741343891158.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118356i4B9EBF16CC011DA9/image-size/large?v=v2&px=999 "_28-1741343891158.png")

6 设置完成页面可点击【跳过打印页面】

![_29-1741343891161.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118357i544DDBB82F8E0229/image-size/large?v=v2&px=999 "_29-1741343891161.png")

7 至此打印机无线配置完成

![_30-1741343891168.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118358i3642D55FDCF13292/image-size/large?v=v2&px=999 "_30-1741343891168.png")

# ✅【使用指南】DJ2800系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2800xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333599](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2800xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333599)*

DJ2800系列 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1741343577325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118314iD1B3F7B867C08E4A/image-size/large?v=v2&px=999 "_0-1741343577325.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1741343577338.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118315iFB94AEDA507AE6C8/image-size/large?v=v2&px=999 "_1-1741343577338.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1741343577351.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118316i646549BCB02F5E08/image-size/large?v=v2&px=999 "_2-1741343577351.png")

2 隐私许可点击【全部接受】

![_3-1741343577365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118319iD9A71070934C3C9E/image-size/large?v=v2&px=999 "_3-1741343577365.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【使用应用时允许】

![_4-1741343577370.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118318iC274CB53F805DFC0/image-size/large?v=v2&px=999 "_4-1741343577370.png")![_5-1741343577374.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118317i19098D3E69E28B22/image-size/large?v=v2&px=999 "_5-1741343577374.png")

4 点击搜索到的【DeskJet 2800 series】打印机信号

![_6-1741343577376.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118320iF5E7A7F78EAC000C/image-size/large?v=v2&px=999 "_6-1741343577376.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_7-1741343577379.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118322iDABB2466048C5FFA/image-size/large?v=v2&px=999 "_7-1741343577379.png")![_8-1741343577381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118321i31EC79D9B1A8BF34/image-size/large?v=v2&px=999 "_8-1741343577381.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1741343577384.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118323i50A0CD9B9F056928/image-size/large?v=v2&px=999 "_9-1741343577384.png")![_10-1741343577391.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118325i2409AEBEA05D9206/image-size/large?v=v2&px=999 "_10-1741343577391.png")![_11-1741343577396.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118324i231A98D6402C0F94/image-size/large?v=v2&px=999 "_11-1741343577396.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1741343577399.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118326i4C7A49D3AE9A3E9D/image-size/large?v=v2&px=999 "_12-1741343577399.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1741343577404.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118327i5D843F640496E03E/image-size/large?v=v2&px=999 "_13-1741343577404.png")

# ✅【使用指南】DJ2700系列 如何使用苹果手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1333584](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1333584)*

DJ2700系列 如何使用苹果手机实现微信云打印功能

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**恢复打印机网络默认设置

将打印机开机，等待打印机电源按钮常亮，同时按住取消和无线按钮，直到打印机电源按钮闪烁后松手，等待打印机网络恢复完成。

![_0-1741342944967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118278i8E08E3B9EBD7CE3B/image-size/large?v=v2&px=999 "_0-1741342944967.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_1-1741342944985.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118280i4B4F89978D380363/image-size/large?v=v2&px=999 "_1-1741342944985.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1741342944998.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118279iF801EF5C20174D31/image-size/large?v=v2&px=999 "_2-1741342944998.png")![_3-1741342945012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118283iFD51F4AD21237143/image-size/large?v=v2&px=999 "_3-1741342945012.png")![_4-1741342945020.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118281i73561F499AE1F346/image-size/large?v=v2&px=999 "_4-1741342945020.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1741342945028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118282iF54852C8D500DB16/image-size/large?v=v2&px=999 "_5-1741342945028.png")![_6-1741342945032.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118284i30411DEE9C2471AD/image-size/large?v=v2&px=999 "_6-1741342945032.png")![_7-1741342945035.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118285i1D4B08E966825016/image-size/large?v=v2&px=999 "_7-1741342945035.png")

3 点击搜索到的【DeskJet 2700 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1741342945038.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118286i5850AAA1591FFB7C/image-size/large?v=v2&px=999 "_8-1741342945038.png")![_9-1741342945044.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118289i2C1E71737A5E4DF4/image-size/large?v=v2&px=999 "_9-1741342945044.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1741342945047.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118287i34E61944147DA4A7/image-size/large?v=v2&px=999 "_10-1741342945047.png")![_11-1741342945049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118288i825829DCF8F40008/image-size/large?v=v2&px=999 "_11-1741342945049.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1741342945053.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118290i4735CA501B55B341/image-size/large?v=v2&px=999 "_12-1741342945053.png")![_13-1741342945056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118292i08CBEE2640FB32A6/image-size/large?v=v2&px=999 "_13-1741342945056.png")![_14-1741342945059.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118291i8FADB9E1F019783B/image-size/large?v=v2&px=999 "_14-1741342945059.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1741342945062.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118293i1FEAEDC87F28771B/image-size/large?v=v2&px=999 "_15-1741342945062.png")

7 至此打印机无线配置完成

![_16-1741342945069.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118294i2F0676E442CCFD90/image-size/large?v=v2&px=999 "_16-1741342945069.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信打印】磁贴

![_17-1741342945095.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118295i19F54BDE1F1C8C89/image-size/large?v=v2&px=999 "_17-1741342945095.png")

2 互连打印服务界面选择【全部接受】，显示正在启用Web服务

![_18-1741342945102.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118296i27E7FF145BC2F336/image-size/large?v=v2&px=999 "_18-1741342945102.png")![_19-1741342945107.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118297i47C2D6C357BB7984/image-size/large?v=v2&px=999 "_19-1741342945107.png")

3 点击【打印欢迎页】，显示正在打印欢迎页

![_20-1741342945116.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118298iD5A5EE7AAA6F4935/image-size/large?v=v2&px=999 "_20-1741342945116.png")![_21-1741342945122.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118299iB4E12FDE94636BB6/image-size/large?v=v2&px=999 "_21-1741342945122.png")

4 打印出来带有二维码的欢迎页如下图所示：

![_22-1741342945159.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118301i958AD83E47119115/image-size/large?v=v2&px=999 "_22-1741342945159.png")

5 打开微信【扫一扫】，扫描一下刚刚打印出来带有二维码的欢迎页

![_23-1741342945163.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118300i014527C7E76CCAF8/image-size/large?v=v2&px=999 "_23-1741342945163.png")![_24-1741342945175.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118304i1EDAFA3314966E9B/image-size/large?v=v2&px=999 "_24-1741342945175.png")

6 扫描二维码后提示【绑定打印机】，点击【开始打印】

![_25-1741342945180.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118303iDEF9A4A70C692E94/image-size/large?v=v2&px=999 "_25-1741342945180.png")![_26-1741342945182.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118302iFC8E03E735B605C6/image-size/large?v=v2&px=999 "_26-1741342945182.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_27-1741342945195.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118307i4ABC3E676D74F93D/image-size/large?v=v2&px=999 "_27-1741342945195.png")![_28-1741342945207.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118306iD6AD93D31AC386BF/image-size/large?v=v2&px=999 "_28-1741342945207.png")![_29-1741342945209.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118305i255EFD811E1EFCCF/image-size/large?v=v2&px=999 "_29-1741342945209.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】，请耐心等待打印结果…

![_30-1741342945214.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118309iCCCD5A5C95AF2DA6/image-size/large?v=v2&px=999 "_30-1741342945214.png")![_31-1741342945218.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118308iF3A5A1CDB7FA4F5D/image-size/large?v=v2&px=999 "_31-1741342945218.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_32-1741342945232.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118310i56E324F156D17252/image-size/large?v=v2&px=999 "_32-1741342945232.png")![_33-1741342945243.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118313i1B06C5C94D1D2F32/image-size/large?v=v2&px=999 "_33-1741342945243.png")

2 勾选要打印的图片，点击下方【原图】，点击右下角【确定】，点击【打印】，请耐心等待打印结果…

![_34-1741342945244.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118311i2BC62FFF46AC8DB5/image-size/large?v=v2&px=999 "_34-1741342945244.png")![_35-1741342945248.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118312i1DF3CD48E8750E29/image-size/large?v=v2&px=999 "_35-1741342945248.png")

# ✅【使用指南】DJ2700系列 如何使用安卓手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1333547](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1333547)*

DJ2700系列 如何使用安卓手机实现微信云打印功能

**操作方法：**

**步骤一：**恢复打印机网络默认设置

将打印机开机，等待打印机电源按钮常亮，同时按住取消和无线按钮，直到打印机电源按钮闪烁后松手，等待打印机网络恢复完成。

![_0-1741342664777.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118249i88A9853E6CADF11B/image-size/large?v=v2&px=999 "_0-1741342664777.png")

**步骤二：**下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1741342664789.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118250iA7F0CC1EFE895409/image-size/large?v=v2&px=999 "_1-1741342664789.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1741342664804.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118251i0C0839DD6D314CE4/image-size/large?v=v2&px=999 "_2-1741342664804.png")

2 隐私许可点击【全部接受】

![_3-1741342664816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118254i9451F756EA0A724B/image-size/large?v=v2&px=999 "_3-1741342664816.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1741342664822.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118253i0F36788436932425/image-size/large?v=v2&px=999 "_4-1741342664822.png")![_5-1741342664825.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118252iE7440AC8192AC104/image-size/large?v=v2&px=999 "_5-1741342664825.png")

4 点击搜索到的【DeskJet 2700 series】打印机信号

![_6-1741342664828.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118255i7C7A773B18540637/image-size/large?v=v2&px=999 "_6-1741342664828.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_7-1741342664830.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118256i349F044D754ED5D3/image-size/large?v=v2&px=999 "_7-1741342664830.png")![_8-1741342664833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118257i7E476EBBC4E6D68D/image-size/large?v=v2&px=999 "_8-1741342664833.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_9-1741342664836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118258iF854EA9D11BB988B/image-size/large?v=v2&px=999 "_9-1741342664836.png")![_10-1741342664843.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118260iCF625B0CDA0BA625/image-size/large?v=v2&px=999 "_10-1741342664843.png")![_11-1741342664848.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118259i8AB29CED6129857A/image-size/large?v=v2&px=999 "_11-1741342664848.png")

7 设置完成页面可点击【跳过打印页面】

![_12-1741342664851.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118261i34AE9976ABB2C3F5/image-size/large?v=v2&px=999 "_12-1741342664851.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_13-1741342664862.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118262i573AD8DA58640D2C/image-size/medium?v=v2&px=400 "_13-1741342664862.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信云打印】磁贴

![_14-1741342664873.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118263i2199BF0F771E3146/image-size/medium?v=v2&px=400 "_14-1741342664873.png")

2 互连打印服务界面选择【全部接受】，提示正在设置打印机，此过程可能需要几分钟完成

![_15-1741342664897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118265i21D7861DF17AED1D/image-size/medium?v=v2&px=400 "_15-1741342664897.png")![_16-1741342664898.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118264i1C2B30122A43DA7E/image-size/medium?v=v2&px=400 "_16-1741342664898.png")

3 点击【前往小程序】，点击【绑定打印机】，点击【开始打印】

![_17-1741342664909.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118266i3E039F507A358FD5/image-size/medium?v=v2&px=400 "_17-1741342664909.png")![_18-1741342664913.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118268i5A1BC5ADA988DB26/image-size/medium?v=v2&px=400 "_18-1741342664913.png")![_19-1741342664915.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118267iED30E353EBB6133F/image-size/medium?v=v2&px=400 "_19-1741342664915.png")

步骤五：微信打印文档和照片

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_20-1741342664929.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118269i2D5092C643DDC4BF/image-size/medium?v=v2&px=400 "_20-1741342664929.png")![_21-1741342664940.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118272i129C49E1522338A1/image-size/medium?v=v2&px=400 "_21-1741342664940.png")![_22-1741342664942.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118270iA9F69CAB65EA2679/image-size/medium?v=v2&px=400 "_22-1741342664942.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】，请耐心等待打印结果…

![_23-1741342664945.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118271iA9E9855CCF827A0C/image-size/medium?v=v2&px=400 "_23-1741342664945.png")![_24-1741342664949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118273i108E3A10A837FF2D/image-size/medium?v=v2&px=400 "_24-1741342664949.png")

微信打印照片

1 选择【照片打印】，点击【从手机相册中选择】

![_25-1741342664962.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118275iA9C3775A9721D3A9/image-size/medium?v=v2&px=400 "_25-1741342664962.png")![_26-1741342664972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118274i402F3C6A0D0B5E5D/image-size/medium?v=v2&px=400 "_26-1741342664972.png")

2 勾选要打印的图片，点击下方【原图】，点击右下角【确定】，点击【打印】，请耐心等待打印结果…

![_27-1741342664985.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118277i574708C312E4F73E/image-size/medium?v=v2&px=400 "_27-1741342664985.png")![_28-1741342664990.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118276i47B3073CA856100C/image-size/medium?v=v2&px=400 "_28-1741342664990.png")

# ✅【使用指南】DJ2700系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333513](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333513)*

DJ2700系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**恢复打印机网络默认设置

将打印机开机，等待打印机电源按钮常亮，同时按住取消和无线按钮，直到打印机电源按钮闪烁后松手，等待打印机网络恢复完成。

![_0-1741340627475.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118231iDF397C2DADA73806/image-size/large?v=v2&px=999 "_0-1741340627475.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_1-1741340627495.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118233i6937652163E0B548/image-size/large?v=v2&px=999 "_1-1741340627495.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1741340627509.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118232i9356A45D1FDB85CD/image-size/large?v=v2&px=999 "_2-1741340627509.png")![_3-1741340627522.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118236i10A184934DE9578F/image-size/large?v=v2&px=999 "_3-1741340627522.png")![_4-1741340627529.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118234iCB1C1ECF2372A7DC/image-size/large?v=v2&px=999 "_4-1741340627529.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_5-1741340627537.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118235i4266562BAFF6D409/image-size/large?v=v2&px=999 "_5-1741340627537.png")![_6-1741340627540.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118237i2A0086025424781A/image-size/large?v=v2&px=999 "_6-1741340627540.png")![_7-1741340627543.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118239i7E82C80AB925041A/image-size/large?v=v2&px=999 "_7-1741340627543.png")

3 点击搜索到的【DeskJet 2700 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_8-1741340627546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118238iFB27BEDF7DEE6DCB/image-size/large?v=v2&px=999 "_8-1741340627546.png")![_9-1741340627552.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118242iC0D8F99DA4161B36/image-size/large?v=v2&px=999 "_9-1741340627552.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1741340627555.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118240i496892E49445EE98/image-size/large?v=v2&px=999 "_10-1741340627555.png")![_11-1741340627557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118241i9A67DA5EBE5D170E/image-size/large?v=v2&px=999 "_11-1741340627557.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_12-1741340627560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118243iCCDDAFCDFC535019/image-size/large?v=v2&px=999 "_12-1741340627560.png")![_13-1741340627564.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118245i2936693C489298E9/image-size/large?v=v2&px=999 "_13-1741340627564.png")![_14-1741340627567.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118244iA2CA57556A3EA8F9/image-size/large?v=v2&px=999 "_14-1741340627567.png")

6 设置完成页面可点击【跳过打印页面】

![_15-1741340627570.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118246iB4C7ACF647DD582B/image-size/large?v=v2&px=999 "_15-1741340627570.png")

7 至此打印机无线配置完成

![_16-1741340627576.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118247iC67D50BC6DA173C3/image-size/large?v=v2&px=999 "_16-1741340627576.png")

# ✅【使用指南】DJ2700系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333426](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ2700xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1333426)*

DJ2700系列 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

**步骤一：**恢复打印机网络默认设置

将打印机开机，等待打印机电源按钮常亮，同时按住取消和无线按钮，直到打印机电源按钮闪烁后松手，等待打印机网络恢复完成。

![_14-1741316612213.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118195i670D6EE22BF52261/image-size/large?v=v2&px=999 "_14-1741316612213.png")

**步骤二：**下载HP Smart App

请在手机对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_15-1741316612222.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118196iD86759D3643BC2F6/image-size/large?v=v2&px=999 "_15-1741316612222.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_16-1741316612236.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118197iFD8FF117D5D6CFB6/image-size/large?v=v2&px=999 "_16-1741316612236.png")

2 隐私许可点击【全部接受】

![_17-1741316612249.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118200iABD74066B84C89BB/image-size/large?v=v2&px=999 "_17-1741316612249.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_18-1741316612254.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118199i78CDD20DE97F13ED/image-size/large?v=v2&px=999 "_18-1741316612254.png")

![_19-1741316612259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118198i6837F62BC0C52443/image-size/large?v=v2&px=999 "_19-1741316612259.png")

4 点击搜索到的【DeskJet 2700 series】打印机信号

![_20-1741316612261.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118201iF149D9229ED688A0/image-size/large?v=v2&px=999 "_20-1741316612261.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_21-1741316612264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118202i071B4AC1ACB8C6BB/image-size/large?v=v2&px=999 "_21-1741316612264.png")

![_22-1741316612266.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118203i2433EE4253FD74B1/image-size/large?v=v2&px=999 "_22-1741316612266.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_23-1741316612269.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118204i9CAFB777C86F3722/image-size/large?v=v2&px=999 "_23-1741316612269.png")

![_24-1741316612276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118206i1BCD5BCA678887F0/image-size/large?v=v2&px=999 "_24-1741316612276.png")

![_25-1741316612280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118205i739B1A72941A8A3A/image-size/large?v=v2&px=999 "_25-1741316612280.png")

7 设置完成页面可点击【跳过打印页面】

![_26-1741316612283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118207i9661F8C484AF4240/image-size/large?v=v2&px=999 "_26-1741316612283.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_27-1741316612293.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118208i18752EA90C3F04EA/image-size/large?v=v2&px=999 "_27-1741316612293.png")

# ✅【使用指南】网络连接方式Win11电脑系统手动添加驱动（替换Deskjet 1000打印机系列

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329270](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329270)*

网络连接方式Win11电脑系统手动添加驱动（替换Deskjet 1000打印机系列-J110）

**操作方法：**

步骤一：官网下载驱动

1 打开电脑浏览器，地址栏中输入惠普官网地址[www.hp.com](http://www.hp.com)，进入惠普官网后点击【支持】，点击【软件与驱动程序】

![_0-1739164829887.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116982i0BB7C8EF82DE77A0/image-size/large?v=v2&px=999 "_0-1739164829887.png")

2 选择产品类型【打印机】

![_1-1739164829893.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116983i89818B749D10B4F5/image-size/large?v=v2&px=999 "_1-1739164829893.png")

3 输入【1000】，点击放大镜【搜索】按钮

![_2-1739164829895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116981iA3694E5E1954E5D9/image-size/large?v=v2&px=999 "_2-1739164829895.png")

4 选择【HP打印机】，选择【HP Deskjet 1000打印机系列-J110 】

![_3-1739164829898.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116984i46EC9EAFAB18C005/image-size/large?v=v2&px=999 "_3-1739164829898.png")![_4-1739164829901.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116985i161DE17BC0E415FB/image-size/large?v=v2&px=999 "_4-1739164829901.png")

5 进入软件和驱动程序后选择【电脑操作系统】，找到驱动程序，找到要下载的驱动程序，点击【下载】

![_5-1739164829914.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116986iDDDBADCD283E187A/image-size/large?v=v2&px=999 "_5-1739164829914.png")

6 下载完成的驱动图标是这样的

![_6-1739164829915.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116987i63829A7559AFED59/image-size/large?v=v2&px=999 "_6-1739164829915.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_7-1739164829920.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116988i7D8AE64E36954AEB/image-size/large?v=v2&px=999 "_7-1739164829920.png")

2 这是解压完成的驱动文件夹

![_8-1739164829926.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116989iFEA1846BCD6F26AF/image-size/large?v=v2&px=999 "_8-1739164829926.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标旁边的搜索框，输入【控制面板】，选择【控制面板】

![_9-1739164829936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116992i13A6EAE76B63ACD2/image-size/large?v=v2&px=999 "_9-1739164829936.png")

2 选择【查看设备和打印机】

![_10-1739164829943.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116990i61F9C6570D3AC00A/image-size/large?v=v2&px=999 "_10-1739164829943.png")

3 选择【打印机和扫描仪】

![_11-1739164829947.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116991i8E70D6EEA73CF49D/image-size/large?v=v2&px=999 "_11-1739164829947.png")

4 选择【添加设备】

![_12-1739164829950.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116994i91372711ECB89C5D/image-size/large?v=v2&px=999 "_12-1739164829950.png")

5 稍等一会，在出现的界面中选择【手动添加】，一定不要从列表选择任何型号图标

![_13-1739164829954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116993i8A963F5B9404D10E/image-size/large?v=v2&px=999 "_13-1739164829954.png")

6 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_14-1739164829958.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116995iD6172D119064C540/image-size/large?v=v2&px=999 "_14-1739164829958.png")

7 选择【创建新端口】，端口类型【Standard TCP/IP Port】，点击【下一步】

![_15-1739164829960.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116996iF0B327D91EF69F5F/image-size/large?v=v2&px=999 "_15-1739164829960.png")

8 输入【打印机现有IP地址】，端口名称会自动生成，点击【下一步】

![_16-1739164829962.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116997iD13BAA361FD0E710/image-size/large?v=v2&px=999 "_16-1739164829962.png")

9 点击【从磁盘安装】

![_17-1739164829966.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116998i28D37B3655E9C20B/image-size/large?v=v2&px=999 "_17-1739164829966.png")

10 点击【浏览】

![_18-1739164829967.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116999iBCDAD1104615056D/image-size/large?v=v2&px=999 "_18-1739164829967.png")

11 浏览到【解压的驱动文件夹】，选择【Autorun.inf】，点击【打开】

![_19-1739164829971.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117001i74DF3446189FE0A1/image-size/large?v=v2&px=999 "_19-1739164829971.png")

12 点击【确定】

![_20-1739164829973.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117000iF5B7046FC87B0F32/image-size/large?v=v2&px=999 "_20-1739164829973.png")

13 选择【打印机】，点击【下一步】

![_21-1739164829975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117002iD991369F34222349/image-size/large?v=v2&px=999 "_21-1739164829975.png")

14 点击【下一步】

![_22-1739164829977.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117004iA3C6C77BD64D722C/image-size/large?v=v2&px=999 "_22-1739164829977.png")

15 正在安装打印机

![_23-1739164829978.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117003iC22D3774140A9C03/image-size/large?v=v2&px=999 "_23-1739164829978.png")

16 选择【不共享这台打印机】，点击【下一步】

![_24-1739164829980.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117005i742B31AC15961D35/image-size/large?v=v2&px=999 "_24-1739164829980.png")

17 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_25-1739164829983.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117006iCD558690F7ADFF02/image-size/large?v=v2&px=999 "_25-1739164829983.png")

# ✅【使用指南】网络连接方式Win10电脑系统手动添加驱动（替换Deskjet 1000打印机系列

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329238](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-wang-luo-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329238)*

网络连接方式Win10电脑系统手动添加驱动（替换Deskjet 1000打印机系列-J110）

**操作方法：**

步骤一：官网下载驱动

1 打开电脑浏览器，地址栏中输入惠普官网地址[www.hp.com](http://www.hp.com)，进入惠普官网后点击【支持】，点击【软件与驱动程序】

![_0-1739164509309.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116957i0F165FEF3570AAD8/image-size/large?v=v2&px=999 "_0-1739164509309.png")

2 选择产品类型【打印机】

![_1-1739164509316.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116956iDB9B2DFAB5AD4DC8/image-size/large?v=v2&px=999 "_1-1739164509316.png")

3 输入【1000】，点击放大镜【搜索】按钮

![_2-1739164509318.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116955i7A7630AC7A78C53B/image-size/large?v=v2&px=999 "_2-1739164509318.png")

4 选择【HP打印机】，选择【HP Deskjet 1000打印机系列-J110 】

![_3-1739164509322.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116958i7F81E17DD2472EDC/image-size/large?v=v2&px=999 "_3-1739164509322.png")![_4-1739164509325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116959iBF1216F2D55F36CE/image-size/large?v=v2&px=999 "_4-1739164509325.png")

5 进入软件和驱动程序后选择【电脑操作系统】，找到驱动程序，找到要下载的驱动程序，点击【下载】

![_5-1739164509335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116960i0DB87A1CAE9B2A31/image-size/large?v=v2&px=999 "_5-1739164509335.png")

6 下载完成的驱动图标是这样的

![_6-1739164509336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116961iFC774B7EEC927C88/image-size/large?v=v2&px=999 "_6-1739164509336.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_7-1739164509341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116962iC0468079E1D08276/image-size/large?v=v2&px=999 "_7-1739164509341.png")

2 这是解压完成的驱动文件夹

![_8-1739164509347.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116963i8D6444AF5DF871A8/image-size/large?v=v2&px=999 "_8-1739164509347.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，搜索【控制面板】，选择【控制面板】

![_9-1739164509350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116964i738F4DAE8FCD20A7/image-size/large?v=v2&px=999 "_9-1739164509350.png")

2 选择【查看设备和打印机】

![_10-1739164509355.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116966iB48EC7534C98F6B9/image-size/large?v=v2&px=999 "_10-1739164509355.png")

3 选择【添加打印机】

![_11-1739164509359.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116965iBD6221E8E76FF07A/image-size/large?v=v2&px=999 "_11-1739164509359.png")

4 选择【我所需的打印机未列出】

![_12-1739164509361.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116967i36F52F7D9096F766/image-size/large?v=v2&px=999 "_12-1739164509361.png")

5 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_13-1739164509365.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116968i1937AA445D70B0EC/image-size/large?v=v2&px=999 "_13-1739164509365.png")

6 选择【创建新端口】，端口类型【Standard TCP/IP Port】，点击【下一步】

![_14-1739164509367.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116969iB9EC03AC2F4B4CB5/image-size/large?v=v2&px=999 "_14-1739164509367.png")

7 输入【打印机现有IP地址】，端口名称会自动生成，点击【下一步】

![_15-1739164509368.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116970iDF5AC115716C500D/image-size/large?v=v2&px=999 "_15-1739164509368.png")

8 点击【从磁盘安装】

![_16-1739164509372.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116973iCD489C474CADD036/image-size/large?v=v2&px=999 "_16-1739164509372.png")

9 点击【浏览】

![_17-1739164509373.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116971i13C72AFA4F6DA32D/image-size/large?v=v2&px=999 "_17-1739164509373.png")

10 浏览到【解压的驱动文件夹】，选择【autorun.inf】，点击【打开】

![_18-1739164509377.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116975i7451E7254E5413FF/image-size/large?v=v2&px=999 "_18-1739164509377.png")

11 点击【确定】

![_19-1739164509378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116976i0B62032EC5A8E622/image-size/large?v=v2&px=999 "_19-1739164509378.png")

12 选择【打印机】，点击【下一步】

![_20-1739164509381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116974i8A3DFC6892D39D23/image-size/large?v=v2&px=999 "_20-1739164509381.png")

13 点击【下一步】

![_21-1739164509382.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116977i4E6801765EF5CD42/image-size/large?v=v2&px=999 "_21-1739164509382.png")

14 正在安装打印机

![_22-1739164509383.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116978i1213EF579BCFABBC/image-size/large?v=v2&px=999 "_22-1739164509383.png")

15 选择【不共享这台打印机】，点击【下一步】

![_23-1739164509386.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116979iAA4DEFA4B7B0F5E2/image-size/large?v=v2&px=999 "_23-1739164509386.png")

16 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_24-1739164509389.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116980iD14553EC86AED99D/image-size/large?v=v2&px=999 "_24-1739164509389.png")

# ✅【使用指南】USB线连接方式Win11电脑系统手动添加驱动（替换Deskjet 1000打印机系列

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329208](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin11dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329208)*

USB线连接方式Win11电脑系统手动添加驱动（替换Deskjet 1000打印机系列-J110）

**操作方法：**

步骤一：官网下载驱动

1 打开电脑浏览器，地址栏中输入惠普官网地址[www.hp.com](http://www.hp.com)，进入惠普官网后点击【支持】，点击【软件与驱动程序】

![_0-1739163908748.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116930i09C76C024ACFBA5D/image-size/large?v=v2&px=999 "_0-1739163908748.png")

2 选择产品类型【打印机】

![_1-1739163908754.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116931iFD765209897F31B9/image-size/large?v=v2&px=999 "_1-1739163908754.png")

3 输入【1000】，点击放大镜【搜索】按钮

![_2-1739163908757.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116929i6172E991F4D8FF77/image-size/large?v=v2&px=999 "_2-1739163908757.png")

4 选择【HP打印机】，选择【HP Deskjet 1000打印机系列-J110 】

![_3-1739163908761.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116932i909E8DD25130A292/image-size/large?v=v2&px=999 "_3-1739163908761.png")![_4-1739163908764.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116933i4D934C7A5C027CF8/image-size/large?v=v2&px=999 "_4-1739163908764.png")

5 进入软件和驱动程序后选择【电脑操作系统】，找到驱动程序，找到要下载的驱动程序，点击【下载】

![_5-1739163908775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116934i4AE67E031C9C069E/image-size/large?v=v2&px=999 "_5-1739163908775.png")

6 下载完成的驱动图标是这样的

![_6-1739163908776.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116935iC3F93B4F54F2DB27/image-size/large?v=v2&px=999 "_6-1739163908776.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_7-1739163908781.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116936i7DEFEEE8C5851FFD/image-size/large?v=v2&px=999 "_7-1739163908781.png")

2 这是解压完成的驱动文件夹

![_8-1739163908787.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116937i55F29C79B4A022F9/image-size/large?v=v2&px=999 "_8-1739163908787.png")

步骤三：手动添加驱动

1 点击电脑左下角 Windows图标旁边的搜索框，输入【控制面板】，选择【控制面板】

![_9-1739163908798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116940i9DDE178D3D51DCF6/image-size/large?v=v2&px=999 "_9-1739163908798.png")

2 选择【查看设备和打印机】

![_10-1739163908804.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116939i0953B9F6D8AE62CD/image-size/large?v=v2&px=999 "_10-1739163908804.png")

3 选择【打印机和扫描仪】

![_11-1739163908808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116938i7D11171BBBB66907/image-size/large?v=v2&px=999 "_11-1739163908808.png")

4 选择【添加设备】

![_12-1739163908811.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116942i2992359C17AF98CE/image-size/large?v=v2&px=999 "_12-1739163908811.png")

5 稍等一会，在出现的界面中选择【手动添加】，一定不要从列表选择任何型号图标

![_13-1739163908815.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116941i073E4AA4624F8781/image-size/large?v=v2&px=999 "_13-1739163908815.png")

6 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_14-1739163908818.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116943iB8EB2547774247EC/image-size/large?v=v2&px=999 "_14-1739163908818.png")

7 选择【使用现有的端口：USB00X】

![_15-1739163908821.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116944i831329377D1A121B/image-size/large?v=v2&px=999 "_15-1739163908821.png")

8 点击【从磁盘安装】

![_16-1739163908825.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116946i2B36548A1EB685BF/image-size/large?v=v2&px=999 "_16-1739163908825.png")

9 点击【浏览】

![_17-1739163908826.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116945i60B56E3740092C21/image-size/large?v=v2&px=999 "_17-1739163908826.png")

10 浏览到【解压的驱动文件夹】，选择【Autorun.inf】，点击【打开】

![_18-1739163908830.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116949i2CB1AA57A2D04CDB/image-size/large?v=v2&px=999 "_18-1739163908830.png")

11 点击【确定】

![_19-1739163908832.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116947iAE30561A047C44BD/image-size/large?v=v2&px=999 "_19-1739163908832.png")

12 选择【打印机】，点击【下一步】

![_20-1739163908834.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116948i2A143F2AF2CEFE59/image-size/large?v=v2&px=999 "_20-1739163908834.png")

13 点击【下一步】

![_21-1739163908836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116952i9DCA5841CFA8D2DC/image-size/large?v=v2&px=999 "_21-1739163908836.png")

14 正在安装打印机

![_22-1739163908837.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116950iB12E2F1F39C75A26/image-size/large?v=v2&px=999 "_22-1739163908837.png")

15 选择【不共享这台打印机】，点击【下一步】

![_23-1739163908840.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116951i0E675906517940CC/image-size/large?v=v2&px=999 "_23-1739163908840.png")

16 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_24-1739163908842.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116953i6836FCB0AD010C54/image-size/large?v=v2&px=999 "_24-1739163908842.png")

# ✅【使用指南】USB线连接方式Win10电脑系统手动添加驱动（替换Deskjet 1000打印机系列

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329177](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-USB-xian-lian-jie-fang-shiWin10dian-nao-xi-tong-shou-dong-tian-jia-qu-dong-ti-huanDeskjet-1000da-yin-ji-xi-lie-J110/ta-p/1329177)*

USB线连接方式Win10电脑系统手动添加驱动（替换Deskjet 1000打印机系列-J110）

**操作方法：**

步骤一：官网下载驱动

1 打开电脑浏览器，地址栏中输入惠普官网地址[www.hp.com](http://www.hp.com)，进入惠普官网后点击【支持】，点击【软件与驱动程序】

![_0-1739163415736.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116904i539074968746084C/image-size/large?v=v2&px=999 "_0-1739163415736.png")

2 选择产品类型【打印机】

![_1-1739163415741.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116905iB721D91801157340/image-size/large?v=v2&px=999 "_1-1739163415741.png")

3 输入【1000】，点击放大镜【搜索】按钮

![_2-1739163415743.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116903i9FF5CB8A01A95956/image-size/large?v=v2&px=999 "_2-1739163415743.png")

4 选择【HP打印机】，选择【HP Deskjet 1000打印机系列-J110 】

![_3-1739163415749.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116907i9D84904D8D57B735/image-size/large?v=v2&px=999 "_3-1739163415749.png")![_4-1739163415751.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116906i5D9FCD128C9667C3/image-size/large?v=v2&px=999 "_4-1739163415751.png")

5 进入软件和驱动程序后选择【电脑操作系统】，找到驱动程序，找到要下载的驱动程序，点击【下载】

![_5-1739163415761.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116908i02C6A8A04D2F0316/image-size/large?v=v2&px=999 "_5-1739163415761.png")

6 下载完成的驱动图标是这样的

![_6-1739163415761.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116909i9ECF8BB40AD7181A/image-size/large?v=v2&px=999 "_6-1739163415761.png")

步骤二：将下载完成的驱动解压到文件夹

1 鼠标右键点击下载完成的驱动图标，选择【解压到当前文件夹】

![_7-1739163415766.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116910iB39880EBA0CC7EA4/image-size/large?v=v2&px=999 "_7-1739163415766.png")

2 这是解压完成的驱动文件夹

![_8-1739163415773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116911i8B079D9D8CEA30BE/image-size/large?v=v2&px=999 "_8-1739163415773.png")

步骤三：手动添加驱动

1 点击电脑左下角Windows图标，搜索【控制面板】，选择【控制面板】

![_9-1739163415777.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116912iFAF8B74674185E31/image-size/large?v=v2&px=999 "_9-1739163415777.png")

2 选择【查看设备和打印机】

![_10-1739163415782.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116914iC7C5E7311B99ED66/image-size/large?v=v2&px=999 "_10-1739163415782.png")

3 选择【添加打印机】

![_11-1739163415786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116913iEBEDE80FC88D0FED/image-size/large?v=v2&px=999 "_11-1739163415786.png")

4 选择【我所需的打印机未列出】

![_12-1739163415788.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116916iA8199E2CFD2FBC55/image-size/large?v=v2&px=999 "_12-1739163415788.png")

5 选择【通过手动设置添加本地打印机或网络打印机】，点击【下一步】

![_13-1739163415791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116917i95D6F7AD184F42DF/image-size/medium?v=v2&px=400 "_13-1739163415791.png")

6 选择【使用现有的端口：USB00X】

![_14-1739163415793.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116915i2B14E1C01622F33D/image-size/large?v=v2&px=999 "_14-1739163415793.png")

7 点击【从磁盘安装】

![_15-1739163415797.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116920i1AD7F3D2C508CBA4/image-size/large?v=v2&px=999 "_15-1739163415797.png")

8 点击【浏览】

![_16-1739163415798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116918i774C6C91AA1A2135/image-size/large?v=v2&px=999 "_16-1739163415798.png")

9 浏览到【解压的驱动文件夹】，选择【Autorun.inf】，点击【打开】

![_17-1739163415802.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116919i3335AD47FF5CF237/image-size/large?v=v2&px=999 "_17-1739163415802.png")

10 点击【确定】

![_18-1739163415804.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116921i50C102D3AA8BC9BF/image-size/large?v=v2&px=999 "_18-1739163415804.png")

11 选择【打印机】，点击【下一步】

![_19-1739163415807.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116922i717C90989109BAA4/image-size/large?v=v2&px=999 "_19-1739163415807.png")

12 点击【下一步】

![_20-1739163415808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116923i7E53D89AB7E167E0/image-size/large?v=v2&px=999 "_20-1739163415808.png")

13 正在安装打印机

![_21-1739163415809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116924i6FC6746B3FA73798/image-size/large?v=v2&px=999 "_21-1739163415809.png")

14 选择【不共享这台打印机】，点击【下一步】

![_22-1739163415812.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116925i09F4BCC9327931EF/image-size/large?v=v2&px=999 "_22-1739163415812.png")

15 勾选【设置为默认打印机】，点击【打印测试页】，点击【完成】

![_23-1739163415814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116926i5E376AE7B3B8921B/image-size/large?v=v2&px=999 "_23-1739163415814.png")

# ✅【使用指南】Smart Tank 588 如何使用手机清洁和校准墨盒

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-588-ru-he-shi-yong-shou-ji-qing-jie-he-xiao-zhun-mo-he/ta-p/1329135](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-588-ru-he-shi-yong-shou-ji-qing-jie-he-xiao-zhun-mo-he/ta-p/1329135)*

Smart Tank 588 如何使用手机清洁和校准墨盒

**操作方法：**

**步骤一：添加打印机到HP Smart**

1打印一张打印机信息报告，按打印机**【i】**键，

![_0-1739156623181.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116881i2649D7BB2F45A7AC/image-size/large?v=v2&px=999 "_0-1739156623181.jpeg")

2查看Wi-Fi Direct密码

![_1-1739156623189.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116883i20C86481ECCAC8E4/image-size/large?v=v2&px=999 "_1-1739156623189.jpeg")

3连接打印机Wi-Fi Direct

![_2-1739156623194.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116882i100D49DB06AB8CB6/image-size/large?v=v2&px=999 "_2-1739156623194.jpeg")

4若打印机Wi-Fi Direct关闭

5先按【信息键】点亮控制打印机面板，再按【信息按键】和【无线按键】打开Wi-Fi Direct如图所示

![_3-1739156623203.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116885i0A958884BB756692/image-size/large?v=v2&px=999 "_3-1739156623203.jpeg")

6成功后如图显示

![_4-1739156623206.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116884i35DD708E83AAB3C5/image-size/large?v=v2&px=999 "_4-1739156623206.jpeg")

7登录HP Smart，点击**【设置或添加打印机】**

![_5-1739156623210.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116886iDB59FBAA7044C8F7/image-size/large?v=v2&px=999 "_5-1739156623210.jpeg")![_6-1739156623213.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116887i0AB0DBFDEAD0C4A5/image-size/large?v=v2&px=999 "_6-1739156623213.jpeg")![_7-1739156623215.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116888i845591ADE10A3173/image-size/large?v=v2&px=999 "_7-1739156623215.jpeg")

8打开HP Smart，点击已有添加设备

9从HP Smart 中选中打印设备

![_8-1739156623219.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116889i539BC13E09DB5FFD/image-size/large?v=v2&px=999 "_8-1739156623219.jpeg")

**步骤二：点击校准和维护**

安卓手机点击【**打印质量工具】**，苹果手机点击【**校准和维护】**

![_9-1739156623223.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116891iA6291B2E6843521E/image-size/large?v=v2&px=999 "_9-1739156623223.jpeg")

**步骤三：校准打印头**

1选择校准打印头

![_10-1739156623225.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116890iAC8B910C88858975/image-size/large?v=v2&px=999 "_10-1739156623225.png")

2打印校准页

![_11-1739156623235.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116892i8547022936306C36/image-size/large?v=v2&px=999 "_11-1739156623235.jpeg")

3将校准页正面朝下放到玻璃板板上

![_12-1739156623239.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116895i044D70D76A9FD212/image-size/large?v=v2&px=999 "_12-1739156623239.jpeg")

4点击【确认】进行校

![_13-1739156623240.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116894i411383AA5F76365C/image-size/large?v=v2&px=999 "_13-1739156623240.jpeg")

**步骤四：清洁打印头**

![_14-1739156623243.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116893iF07164CDC327FC68/image-size/large?v=v2&px=999 "_14-1739156623243.png")

若对清洁满意则点击【**完成**】即可，若不满意则进行【**级别2清洁**】

![_15-1739156623245.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116896iD996561CE8C4128B/image-size/large?v=v2&px=999 "_15-1739156623245.jpeg")![_16-1739156623249.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116897i1C234A88C808A71B/image-size/large?v=v2&px=999 "_16-1739156623249.jpeg")

# ✅【使用指南】Smart Tank 580系列 如何使用苹果手机实现微信云打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1329113](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1329113)*

Smart Tank 580系列 如何使用苹果手机实现微信云打印

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成。

![_0-1739155610464.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116843iFBED518DCC78ACCD/image-size/large?v=v2&px=999 "_0-1739155610464.png")![_1-1739155610479.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116844i46C9624950DB242F/image-size/large?v=v2&px=999 "_1-1739155610479.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_2-1739155610496.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116845i6AA2808A0E14630C/image-size/large?v=v2&px=999 "_2-1739155610496.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_3-1739155610511.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116847i3E72E332017C6675/image-size/large?v=v2&px=999 "_3-1739155610511.png")![_4-1739155610523.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116848i1F05E9BA46989778/image-size/large?v=v2&px=999 "_4-1739155610523.png")![_5-1739155610532.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116846i296B82FE76E81B80/image-size/large?v=v2&px=999 "_5-1739155610532.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_6-1739155610542.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116851i94E24120634B20BD/image-size/large?v=v2&px=999 "_6-1739155610542.png")![_7-1739155610545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116849i3345A99C658D779D/image-size/large?v=v2&px=999 "_7-1739155610545.png")![_8-1739155610548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116850i815472A64396367F/image-size/large?v=v2&px=999 "_8-1739155610548.png")

3 点击搜索到的【Smart Tank 580-590 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_9-1739155610551.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116853i05F15C3854079647/image-size/large?v=v2&px=999 "_9-1739155610551.png")![_10-1739155610576.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116854i0241B127C69CCC64/image-size/large?v=v2&px=999 "_10-1739155610576.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持单一2.4G网络，如果您的Wi-Fi是5G或双频合一信号，需要更改后再进行连接

![_11-1739155610579.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116852i93543E6EF797F089/image-size/large?v=v2&px=999 "_11-1739155610579.png")![_12-1739155610581.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116855i22A8BF33E7C0BF33/image-size/large?v=v2&px=999 "_12-1739155610581.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_13-1739155610585.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116856i13211F76F1EA3307/image-size/large?v=v2&px=999 "_13-1739155610585.png")![_14-1739155610589.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116857iB2C55F92AF2CE0C4/image-size/large?v=v2&px=999 "_14-1739155610589.png")![_15-1739155610592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116858i0D668F315F7B6FB4/image-size/large?v=v2&px=999 "_15-1739155610592.png")

6 设置完成页面可点击【跳过打印页面】

![_16-1739155610596.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116859i4EB8CFAE59C61816/image-size/large?v=v2&px=999 "_16-1739155610596.png")

7 至此打印机无线配置完成

![_17-1739155610603.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116860i02B854DE90200E81/image-size/large?v=v2&px=999 "_17-1739155610603.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信打印】磁贴

![_18-1739155610610.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116861i2CC73FD9D6202574/image-size/large?v=v2&px=999 "_18-1739155610610.png")

2 互连打印服务界面选择【全部接受】，显示正在启用Web服务

![_19-1739155610618.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116862iE6984DFFF2435F80/image-size/large?v=v2&px=999 "_19-1739155610618.png")![_20-1739155610623.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116863i51C1E17B249086CC/image-size/large?v=v2&px=999 "_20-1739155610623.png")

3 点击【打印欢迎页】，显示正在打印欢迎页

![_21-1739155610632.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116865i571DF30E5F3252F2/image-size/large?v=v2&px=999 "_21-1739155610632.png")![_22-1739155610637.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116864iBE780A44D69CD081/image-size/large?v=v2&px=999 "_22-1739155610637.png")

4 打印出来带有二维码的欢迎页如下图所示：

![_23-1739155610672.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116866iAE32BF909501DE6A/image-size/large?v=v2&px=999 "_23-1739155610672.png")

5 打开微信【扫一扫】，扫描一下刚刚打印出来带有二维码的欢迎页

![_24-1739155610675.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116867i7DFFA7A75CFB33EC/image-size/large?v=v2&px=999 "_24-1739155610675.png")![_25-1739155610686.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116869i056A51970971194F/image-size/large?v=v2&px=999 "_25-1739155610686.png")

6 扫描二维码后提示【绑定打印机】，点击【开始打印】

![_26-1739155610690.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116868i15AC95E47DB52058/image-size/large?v=v2&px=999 "_26-1739155610690.png")![_27-1739155610693.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116870i708241721642BAD0/image-size/large?v=v2&px=999 "_27-1739155610693.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_28-1739155610705.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116872iF0889EC92B18AE93/image-size/large?v=v2&px=999 "_28-1739155610705.png")![_29-1739155610717.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116871i4E1A334039BD20FE/image-size/large?v=v2&px=999 "_29-1739155610717.png")![_30-1739155610719.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116873i41DAE3DD9D275127/image-size/large?v=v2&px=999 "_30-1739155610719.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_31-1739155610724.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116874iE9C5923510DEDB8E/image-size/large?v=v2&px=999 "_31-1739155610724.png")![_32-1739155610729.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116875i43B203605A7913F0/image-size/large?v=v2&px=999 "_32-1739155610729.png")

3 正在打印，请耐心等待…

![_33-1739155610740.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116876iAD4348125FFC02C9/image-size/large?v=v2&px=999 "_33-1739155610740.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_34-1739155610753.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116878iE287AE8FBEF8CF61/image-size/large?v=v2&px=999 "_34-1739155610753.png")![_35-1739155610767.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116877iEE75089A7BBE3F95/image-size/large?v=v2&px=999 "_35-1739155610767.png")

2 找到要打印的照片，调整打印设置后点击【打印】

![_36-1739155610776.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116879iAF4132C8C70D849B/image-size/large?v=v2&px=999 "_36-1739155610776.png")

3 正在打印，请耐心等待…

![_37-1739155610787.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116880iC1626A999409C31B/image-size/large?v=v2&px=999 "_37-1739155610787.png")

# ✅【使用指南】Smart Tank 580系列 如何使用安卓手机实现微信云打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1329072](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1329072)*

Smart Tank 580系列 如何使用安卓手机实现微信云打印

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1739155257778.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116813iB83A6489EB0DDCAA/image-size/large?v=v2&px=999 "_0-1739155257778.png")![_1-1739155257790.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116814i4DE99CCE6DCC8B04/image-size/large?v=v2&px=999 "_1-1739155257790.png")

**步骤二：**下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_2-1739155257799.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116812iDFDD2D632E0F5951/image-size/large?v=v2&px=999 "_2-1739155257799.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_3-1739155257813.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116817i362B3502072DD0B2/image-size/large?v=v2&px=999 "_3-1739155257813.png")

2隐私许可点击【全部接受】

![_4-1739155257827.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116816i6AE735CA198BC224/image-size/large?v=v2&px=999 "_4-1739155257827.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_5-1739155257833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116815iAC576D916F2A3CBE/image-size/large?v=v2&px=999 "_5-1739155257833.png")![_6-1739155257836.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116819i7E9AFB793F461219/image-size/large?v=v2&px=999 "_6-1739155257836.png")

4 点击搜索到的【Smart Tank 580-590 series】打印机信号

![_7-1739155257840.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116818i57F737947C013C5A/image-size/large?v=v2&px=999 "_7-1739155257840.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_8-1739155257844.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116820i12FCA212773AB537/image-size/large?v=v2&px=999 "_8-1739155257844.png")![_9-1739155257847.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116821iBBF7D99285922CAC/image-size/large?v=v2&px=999 "_9-1739155257847.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_10-1739155257853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116822i5CD1DBC27B42EEA9/image-size/large?v=v2&px=999 "_10-1739155257853.png")![_11-1739155257861.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116823i94EF414952EED423/image-size/large?v=v2&px=999 "_11-1739155257861.png")![_12-1739155257865.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116825iE9B3A817BF781089/image-size/large?v=v2&px=999 "_12-1739155257865.png")

7 设置完成页面可点击【跳过打印页面】

![_13-1739155257870.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116824iD930BCC4AD18C1D1/image-size/large?v=v2&px=999 "_13-1739155257870.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_14-1739155257876.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116826iB06671874C08564D/image-size/large?v=v2&px=999 "_14-1739155257876.png")

步骤四：启用微信打印并绑定打印机

1 点击【微信云打印】磁贴

![_15-1739155257883.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116828iB1484A97F6887DB7/image-size/large?v=v2&px=999 "_15-1739155257883.png")

2 互连打印服务界面选择【全部接受】，提示正在设置打印机，此过程可能需要几分钟完成

![_16-1739155257891.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116829iE3ED0C90E749CE8E/image-size/large?v=v2&px=999 "_16-1739155257891.png")![_17-1739155257892.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116827iA29FE1FD620E2FBC/image-size/large?v=v2&px=999 "_17-1739155257892.png")

3 点击【前往小程序】，点击【绑定打印机】，点击【开始打印】

![_18-1739155257903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116832i01C938EE63613581/image-size/large?v=v2&px=999 "_18-1739155257903.png")![_19-1739155257907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116831i8F77F874111ECFBF/image-size/large?v=v2&px=999 "_19-1739155257907.png")![_20-1739155257909.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116830iF56FFA4F073A5949/image-size/large?v=v2&px=999 "_20-1739155257909.png")

步骤五：微信打印文档和照片

微信打印文档

1 选择【文档打印】，选择【从聊天记录中选择】，选择【文件传输助手】（找到自己要打印文件位置即可）

![_21-1739155257938.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116835iD7B5FD40D2448B3E/image-size/large?v=v2&px=999 "_21-1739155257938.png")![_22-1739155257949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116834i46B2FD8E1C3106D2/image-size/large?v=v2&px=999 "_22-1739155257949.png")![_23-1739155257951.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116833iA3624A78A93BDD49/image-size/large?v=v2&px=999 "_23-1739155257951.png")

2 选择要打印的文件，点击右下方【确定】，点击【打印】

![_24-1739155257956.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116836i5B2DE2F26D008EA9/image-size/large?v=v2&px=999 "_24-1739155257956.png")![_25-1739155257961.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116837i99927A5F35C5C9BF/image-size/large?v=v2&px=999 "_25-1739155257961.png")

3 正在打印，请耐心等待…

![_26-1739155257971.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116838iFE174CB73428DF1A/image-size/large?v=v2&px=999 "_26-1739155257971.png")

微信打印照片

1 选择【照片打印】，点击【从聊天记录中选择】

![_27-1739155257984.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116841iD27869FA194EB39F/image-size/large?v=v2&px=999 "_27-1739155257984.png")![_28-1739155257994.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116840iE1CADCD5905D6C0B/image-size/large?v=v2&px=999 "_28-1739155257994.png")

2 找到要打印的照片，调整打印设置选项后点击【打印】，请耐心等待打印结果…

![_29-1739155257999.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116839i1F76447157C9F5A6/image-size/large?v=v2&px=999 "_29-1739155257999.png")

# ✅【使用指南】Smart Tank 580系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1329037](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1329037)*

Smart Tank 580系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成。

![_0-1739154779853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116794i52781769926A96E0/image-size/large?v=v2&px=999 "_0-1739154779853.png")![_1-1739154779864.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116793iE6F51A51326F0DE7/image-size/large?v=v2&px=999 "_1-1739154779864.png")

**步骤二：**下载HP Smart App

苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_2-1739154779882.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116795i6BFD8E039A2D0047/image-size/large?v=v2&px=999 "_2-1739154779882.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_3-1739154779898.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116798i5BE586D798D4FAD6/image-size/large?v=v2&px=999 "_3-1739154779898.png")![_4-1739154779910.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116797iDC637ECC9C0614C0/image-size/large?v=v2&px=999 "_4-1739154779910.png")![_5-1739154779917.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116796i1BCC0895C608C543/image-size/large?v=v2&px=999 "_5-1739154779917.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_6-1739154779926.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116801i16FCD46297B87C3E/image-size/large?v=v2&px=999 "_6-1739154779926.png")![_7-1739154779928.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116799i2F9A5599341263AF/image-size/large?v=v2&px=999 "_7-1739154779928.png")![_8-1739154779932.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116800iF8720FB9A72E4716/image-size/large?v=v2&px=999 "_8-1739154779932.png")

3 点击搜索到的【Smart Tank 580-590 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_9-1739154779935.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116802iE3ECADB62C1AEC7B/image-size/large?v=v2&px=999 "_9-1739154779935.png")![_10-1739154779941.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116804iC88EECD0A9252CC0/image-size/large?v=v2&px=999 "_10-1739154779941.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持单一2.4G网络，如果您的Wi-Fi是5G或双频合一信号，需要更改后再进行连接

![_11-1739154779943.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116803iA294E16CEF5C6537/image-size/large?v=v2&px=999 "_11-1739154779943.png")![_12-1739154779945.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116805iE0F4AC83E577749F/image-size/large?v=v2&px=999 "_12-1739154779945.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_13-1739154779949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116806iDA7E346DA6F98C74/image-size/large?v=v2&px=999 "_13-1739154779949.png")![_14-1739154779953.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116807i12E3B73D901BA430/image-size/large?v=v2&px=999 "_14-1739154779953.png")![_15-1739154779955.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116808i1E9304811418479F/image-size/large?v=v2&px=999 "_15-1739154779955.png")

6 设置完成页面可点击【跳过打印页面】

![_16-1739154779958.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116809i892E83B64B8C09DC/image-size/large?v=v2&px=999 "_16-1739154779958.png")

7 至此打印机无线配置完成

![_17-1739154779964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116810i889CD6A48812DF15/image-size/large?v=v2&px=999 "_17-1739154779964.png")

# ✅【使用指南】Smart Tank 580系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1329018](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Smart-Tank-580xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1329018)*

Smart Tank 580系列 安卓手机使用打印机HP Setup信号设置无线

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

**步骤一：**将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1739154515635.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116780i33653E1310BAFAF1/image-size/large?v=v2&px=999 "_0-1739154515635.png")![_1-1739154515647.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116779i012AA09743146E56/image-size/large?v=v2&px=999 "_1-1739154515647.png")

**步骤二：**下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_2-1739154515658.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116778i05699C5AEE2D3FC1/image-size/large?v=v2&px=999 "_2-1739154515658.png")

**步骤三：**将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_3-1739154515671.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116783i5940F418D0D8A7E7/image-size/large?v=v2&px=999 "_3-1739154515671.png")

2隐私许可点击【全部接受】

![_4-1739154515685.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116782i8CFAE1B285FA4AED/image-size/large?v=v2&px=999 "_4-1739154515685.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_5-1739154515691.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116781i7B3E4838E18AF36E/image-size/large?v=v2&px=999 "_5-1739154515691.png")![_6-1739154515694.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116784iBD6D5B3F8F9BBD4B/image-size/large?v=v2&px=999 "_6-1739154515694.png")

4 点击搜索到的【Smart Tank 580-590 series】打印机信号

![_7-1739154515698.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116785i51BE53F9F5760B37/image-size/large?v=v2&px=999 "_7-1739154515698.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_8-1739154515702.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116786i425BC7748D6318B3/image-size/large?v=v2&px=999 "_8-1739154515702.png")![_9-1739154515706.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116787i2CCBCAEF8DF5E32B/image-size/large?v=v2&px=999 "_9-1739154515706.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_10-1739154515712.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116788iADB5E8BF585F5A8A/image-size/large?v=v2&px=999 "_10-1739154515712.png")![_11-1739154515719.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116789i3648EEB3D4C8BFE5/image-size/large?v=v2&px=999 "_11-1739154515719.png")![_12-1739154515723.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116790iEB8DBF6DC7848165/image-size/large?v=v2&px=999 "_12-1739154515723.png")

7 设置完成页面可点击【跳过打印页面】

![_13-1739154515728.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116791i089E5071639582A6/image-size/large?v=v2&px=999 "_13-1739154515728.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_14-1739154515736.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116792i99373F94F2AC3DFB/image-size/large?v=v2&px=999 "_14-1739154515736.png")

# ✅【使用指南】Laser MFP1136w 如何手动双面打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP1136w-ru-he-shou-dong-shuang-mian-da-yin/ta-p/1329000](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP1136w-ru-he-shou-dong-shuang-mian-da-yin/ta-p/1329000)*

Laser MFP1136w 如何手动双面打印

**操作步骤：**

1电脑左下角**放大镜**的搜索上输入**控制面板**，再打开控制面板。

![_0-1739154236141.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116772i4EBB1FE9ECC2E2EE/image-size/large?v=v2&px=999 "_0-1739154236141.png")

2在**控制面板**中，点开**设备和打印机**，选Laser MFP1136w打印机的图片，右击点开**打印首选项**。

![_1-1739154236148.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116771iF11714606CA403F5/image-size/medium?v=v2&px=400 "_1-1739154236148.png")

3打开首选项后可以看到**六个标签**，点开**基本**标签页，找到**手动双面打印**选项展开后可以看到**长边**和**短边**两个选项，长边为**左右翻页**，短边为**上下翻页**，一般选择**长边**即可。选择后右边就会出现对应的**效果展示**。（请注意此处设置手动双面打印后默认打印**就是手动双面模式**了）

![_2-1739154236151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116770i339703711BE8C7C6/image-size/large?v=v2&px=999 "_2-1739154236151.png")

4**确定**后打开要打印的新文档，点击左上角的**打印**选项，即可开始打印。

![_3-1739154236154.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116773i754F7FDA136B78F8/image-size/large?v=v2&px=999 "_3-1739154236154.png")

5偶数页打印完成后，按照**电脑提示**将打印完偶数页的纸张重新**放入打印机**。打印机会提示**手动加载按开始键，**重新**放入纸张。**注意打印出的纸张直接放入打印机即可，**不要变换顺序白纸面朝上。**

![_4-1739154236158.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116774iD2CA66842545898A/image-size/large?v=v2&px=999 "_4-1739154236158.png")

6按打印机的**开始**键打印机开始打印第二面奇数页，等待打印作业完成即可。

![_5-1739154236164.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116775i7783A163959F5441/image-size/large?v=v2&px=999 "_5-1739154236164.png")![_6-1739154236170.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116777i0331B480A6742078/image-size/large?v=v2&px=999 "_6-1739154236170.png")![_7-1739154236182.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116776i79429E66D83F8E8D/image-size/large?v=v2&px=999 "_7-1739154236182.png")

# ✅【使用指南】Laser MFP 1136w 如何使用安卓手机设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-shi-yong-an-zhuo-shou-ji-she-zhi-wu-xian/ta-p/1328987](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-Laser-MFP-1136w-ru-he-shi-yong-an-zhuo-shou-ji-she-zhi-wu-xian/ta-p/1328987)*

Laser MFP 1136w 如何使用安卓手机设置无线

**注**：此机器仅支持2.4G的网络

**操作方法：**

1查看**Wi-Fi Direct**信号名和密码，点击**无线键**按**右键**找到**Wi-Fi Direct**按**ok键**，在按**右键**找到**设备名称**按**ok键**可查看**Wi-Fi Direct**信号名，点击**返回键**后按**右键**找到**Network密钥**按**ok键**可查看**Wi-Fi Direct**密码

![_0-1739153731810.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116750i5440630ACE0E4D8B/image-size/large?v=v2&px=999 "_0-1739153731810.png")![_1-1739153731833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116749i79C00A62CEB1385C/image-size/large?v=v2&px=999 "_1-1739153731833.png")![_2-1739153731851.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116748i675F4A59F142C1AD/image-size/large?v=v2&px=999 "_2-1739153731851.png")

2手机打开**设置**选择**WiFi**找到打印机命名的网络连接输入密码连接（信息页标记位置可以找到信号名和密码）若提示WiFi无法上网是否继续使用请点击**使用**

![_3-1739153731857.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116751i5EFDADB74A9A6B25/image-size/large?v=v2&px=999 "_3-1739153731857.png")![_4-1739153731882.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116753i2E77DAB063AB36ED/image-size/large?v=v2&px=999 "_4-1739153731882.png")![_5-1739153731902.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116752iDE2FD94BD7CC7E19/image-size/large?v=v2&px=999 "_5-1739153731902.png")![_6-1739153731904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116754iB952C5131C1E6816/image-size/large?v=v2&px=999 "_6-1739153731904.png")

3手机打开浏览器，地址栏输入192.168.223.1进入网页，如提示安全警告请点击**继续**浏览。

![_7-1739153731937.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116755i9AA670305E033E59/image-size/large?v=v2&px=999 "_7-1739153731937.png")![_8-1739153731946.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116756i8A9FBF36DA59B01E/image-size/large?v=v2&px=999 "_8-1739153731946.png")

4进入EWS后台点击右上角**登录**

![_9-1739153731949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116760i62EEAEFBD00942AE/image-size/large?v=v2&px=999 "_9-1739153731949.png")![_10-1739153731951.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116758i6F7FE97359BBAED7/image-size/large?v=v2&px=999 "_10-1739153731951.png")

5 ID输入**admin** 默认密码为空，点击**登录，**提示更改密码点击**否**

![_11-1739153731953.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116757i23EE612E1687A50D/image-size/large?v=v2&px=999 "_11-1739153731953.png")![_12-1739153731958.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116762i9CE5983D59779384/image-size/large?v=v2&px=999 "_12-1739153731958.png")

6点击**设置**后点击**网络设置**

![_13-1739153731973.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116763i4D3C75F5D9BB4527/image-size/large?v=v2&px=999 "_13-1739153731973.png")

7选择**WiFi**后点击WiFi设置右侧的**向导**

![_14-1739153731976.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116761i3E15992C81D444DF/image-size/large?v=v2&px=999 "_14-1739153731976.jpeg")

8选择您要连接的无线点击**下一步**输入无线密码后点击**下一步**

![_15-1739153731983.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116766i9376EE1FD54013AD/image-size/large?v=v2&px=999 "_15-1739153731983.png")![_16-1739153731986.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116764i5835099A1D1707A4/image-size/large?v=v2&px=999 "_16-1739153731986.png")

9点击**应用**跳转到下一界面点击**确定**此时打印机控制面板WiFi指示灯**呈蓝色常亮状态，**WiFi已设置成功

![_17-1739153731988.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116765i6D29AD9490BA6002/image-size/large?v=v2&px=999 "_17-1739153731988.png")![_18-1739153731989.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116767i1D65733C1CBDBE00/image-size/large?v=v2&px=999 "_18-1739153731989.png")![_19-1739153732001.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116768iC4E64D3D01497E3A/image-size/large?v=v2&px=999 "_19-1739153732001.png")

# ✅【使用指南】HP Laser MFP 116w 通过EWS设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-tong-guoEWS-she-zhi-wu-xian/ta-p/1328867](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-tong-guoEWS-she-zhi-wu-xian/ta-p/1328867)*

HP Laser MFP 116w 通过EWS设置无线

以HP Laser MFP 116w 为例，本文适配于苹果/安卓手机操作，同样适用于115w/115nw/117w打印机系列，操作方式以供参考，请以您实际界面为准。

**操作方法：**

一、恢复打印机网络默认

将打印机开机，就绪状态下，按一下面板的【无线键】、通过按【右方向键】，找到【Wi-Fi默认设置】，按【OK键】等待恢复完成，即可在手机Wi-Fi界面，找到打印机HP Setup信号进行连接

注意：后续操作需始终保持此网络连接

![_0-1739092688326.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116711i8B6CBEBF654D48C8/image-size/large?v=v2&px=999 "_0-1739092688326.png")

二、进入打印机EWS后台网页

手机浏览器，网址栏内输入【192.168.223.1】进入

![_1-1739092730072.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116712i16AB54376C005E63/image-size/large?v=v2&px=999 "_1-1739092730072.png")

出现安全提示：（本文以苹果手机界面示例）

苹果手机：【显示详细信息】-【访问此网站】

安卓手机：【继续浏览】

![_2-1739092755519.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116713i00A33A0F88D79D2C/image-size/large?v=v2&px=999 "_2-1739092755519.png")

![_3-1739092785339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116714i41413264360DD3CC/image-size/large?v=v2&px=999 "_3-1739092785339.png")

进入后台网页中，滑动到右上角点击【登录】

![_4-1739092802343.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116715i98D3F9E3FAC62958/image-size/large?v=v2&px=999 "_4-1739092802343.png")

账号名为【admin】，如直接登录，提示密码错误，可打印报告查看密码

![_5-1739092821490.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116716iA5097624F7093669/image-size/large?v=v2&px=999 "_5-1739092821490.png")

打印报告：

同样在打印机面板操作，依次进入对应菜单，打印【Network配置报告】，其中的【PIN Number】8位数字即为登录密码

![_6-1739092835226.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116717iBE0498C2643AA56C/image-size/large?v=v2&px=999 "_6-1739092835226.png")

三、配置无线

使用密码登录后

点击【设置】-【网络设置】-【Wi-Fi】-【向导】

在列表中【点选】给打印机连接的网络，【下一步】

输入【两遍】Wi-Fi密码，【下一步】

确认Wi-Fi名称无误，点击【应用】

注意：此打印机仅支持单一2.4GHz频段无线

![_7-1739092854110.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116718iE7D45446AB7EC973/image-size/large?v=v2&px=999 "_7-1739092854110.png")

![_8-1739092866096.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116719iD4633CAA5FB11D13/image-size/large?v=v2&px=999 "_8-1739092866096.png")

![_9-1739092874146.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116720i233CB1A7981DA382/image-size/large?v=v2&px=999 "_9-1739092874146.png")

配置成功后，网页会有如下提示，且打印机面板的无线指示灯，也会变成常亮状态，至此打印机无线配置完毕

![_10-1739092886698.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116721i3F8A46C6E7CCA86A/image-size/large?v=v2&px=999 "_10-1739092886698.png")

# ✅【使用指南】HP Laser MFP 116w 如何使用ID复印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-shi-yongID-fu-yin/ta-p/1328832](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-shi-yongID-fu-yin/ta-p/1328832)*

HP Laser MFP 116w 如何使用ID复印

**操作方法：**

1点击控制面板上的**ID复印**键

![_0-1739092351055.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116681i18506114905825EB/image-size/large?v=v2&px=999 "_0-1739092351055.png")

2打开扫描上盖，将证件的一面放在平板玻璃上，位置如图片所示

![_1-1739092351068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116682i6F567215E296FE75/image-size/large?v=v2&px=999 "_1-1739092351068.png")

3放好证件后根据打印机控制面板提示，点击**开始**键进行扫描复印

![_2-1739092351093.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116683i32BB8EFE8240D862/image-size/large?v=v2&px=999 "_2-1739092351093.png")![_3-1739092351108.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116685i4CDE49E8D423D4D3/image-size/large?v=v2&px=999 "_3-1739092351108.png")

4复印完第一页后屏幕会自动提示如下图

![_4-1739092351128.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116686i197CD6AB8F35170B/image-size/large?v=v2&px=999 "_4-1739092351128.png")

5将证件另一面放在平板玻璃相同位置之后按**开始**

![_5-1739092351143.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116684iC59A25FDA63929F0/image-size/large?v=v2&px=999 "_5-1739092351143.png")![_6-1739092351164.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116688iE0C843CD193D82F0/image-size/large?v=v2&px=999 "_6-1739092351164.png")![_7-1739092351178.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116687i04322551F89ABC98/image-size/large?v=v2&px=999 "_7-1739092351178.png")

6等待一段时间后复印成功

# ✅【使用指南】HP Laser MFP 116w 如何设置自定义尺寸打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-she-zhi-zi-ding-yi-chi-cun-da-yin/ta-p/1328823](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-she-zhi-zi-ding-yi-chi-cun-da-yin/ta-p/1328823)*

HP Laser MFP 116w 如何设置自定义尺寸打印

**操作方法：**

1电脑左下角**放大镜**的搜索上输入**控制面板**，再打开控制面板

![_0-1739092139316.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116675iC0DC1F8A1CADB464/image-size/large?v=v2&px=999 "_0-1739092139316.png")

2在**控制面板**中，点开**设备和打印机**，选择打印机和扫描仪，点击HP Laser MFP 116w打印机驱动，点开**打印首选项**

![_1-1739092139325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116673i4956388732BA2BC1/image-size/large?v=v2&px=999 "_1-1739092139325.png")![_2-1739092139333.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116674i75F2C67656B3A476/image-size/large?v=v2&px=999 "_2-1739092139333.png")

3打开**设备和打印机**界面以后，点击HP Laser MFP 116w打印机驱动，**选择打印机属性**

![_3-1739092139336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116676i2704BFBB8BA7F0CE/image-size/large?v=v2&px=999 "_3-1739092139336.png")

4打开打印机属性后，点击**设备选项**标签页打开**自定义纸张尺寸设置**

![_4-1739092139341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116677i7FC7D291BBE326A2/image-size/large?v=v2&px=999 "_4-1739092139341.png")

5输入**自定义名称及纸张的尺寸**点击**添加**即可，添加完成后点击**确定**

![_5-1739092139343.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116678i9AFA267AA795901F/image-size/large?v=v2&px=999 "_5-1739092139343.png")

6完成自定义尺寸后，在**设备和打印机**中重新选中打印机图标**右击选择打印首选项**

![_6-1739092139346.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116679i7561267F6EC4EB35/image-size/large?v=v2&px=999 "_6-1739092139346.png")

7打开打印首选项后点击**纸张**标签，在**原始大小**中即可看到刚刚自定义完成的尺寸选择即可

![_7-1739092139352.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116680i68E622C7612B784A/image-size/large?v=v2&px=999 "_7-1739092139352.png")

# ✅【使用指南】HP Laser MFP 116w 如何查找打印机EWS登录密码（PIN码）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiEWS-deng-lu-mi-ma-PIN-ma/ta-p/1328811](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-ru-he-cha-zhao-da-yin-jiEWS-deng-lu-mi-ma-PIN-ma/ta-p/1328811)*

HP Laser MFP 116w 如何查找打印机EWS登录密码（PIN码）

**使用场景：**

进入打印机**EWS设置界面**，请点击**右上角登录**选项，会弹出登录提示。

默认账户ID：**admin**，密码请在打印的network配置上查找**8位数字的**PIN Number，点击登录。

![_0-1739091709904.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116665iDBD8FE471A8CCD52/image-size/large?v=v2&px=999 "_0-1739091709904.png")![_1-1739091709907.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116666iDEBFFC65E0878A01/image-size/large?v=v2&px=999 "_1-1739091709907.png")

**操作方法：**

1.面板点击菜单键进入设置菜单，点击方向键找到Network点击OK键，点击方向键找到Network配置，按OK键打印Network配置报告页。

![_2-1739091709916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116667iB23B3D8DC8EC520B/image-size/large?v=v2&px=999 "_2-1739091709916.png")![_3-1739091709926.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116668iFA43399D16E5AD95/image-size/large?v=v2&px=999 "_3-1739091709926.png")![_4-1739091709938.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116669iEB3562E5A4B07C97/image-size/large?v=v2&px=999 "_4-1739091709938.png")

2.查看确认Network配置页中的8位数字的PIN Number。

![_5-1739091709966.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116670iF1B9DA2B68B45DD6/image-size/large?v=v2&px=999 "_5-1739091709966.png")

# ✅【使用指南】HP Laser MFP 116w Windows系统如何使用无线网络连接安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-Windows-xi-tong-ru-he-shi-yong-wu-xian-wang-luo-lian-jie-an-zhuang-qu-dong/ta-p/1328804](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-Windows-xi-tong-ru-he-shi-yong-wu-xian-wang-luo-lian-jie-an-zhuang-qu-dong/ta-p/1328804)*

HP Laser MFP 116w Windows系统如何使用无线网络连接安装驱动

**操作方法：**

**步骤一：下载驱动**

1打开电脑浏览器，地址栏中输入HP官网地址**[www.hp.com](http://www.hp.com)**，进入官网后点击**支持**，点击**软件与驱动程序。**

![_0-1739090949287.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116648i3246F8DA6DBA7EC2/image-size/large?v=v2&px=999 "_0-1739090949287.png")

2点击**打印机**，搜索**机器型号数字部分**，然后选择**您的打印机**

![_1-1739090949298.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116646i6D6511546B955236/image-size/large?v=v2&px=999 "_1-1739090949298.png")

3进入软件和驱动程序后选择**电脑操作系统**，找到**驱动程序-全功能驱动安装程序**，点击**下载**

![_2-1739090949310.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116647i21AEE56D1AABFCC9/image-size/medium?v=v2&px=400 "_2-1739090949310.png")

**步骤二：安装驱动**

1驱动下载完成后，找到驱动文件并双击运行

![_3-1739090949311.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116649iF6668852C9BE2226/image-size/large?v=v2&px=999 "_3-1739090949311.png")

2出现解压提示，等待即可

![_4-1739090949315.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116650iFA1BED490C2B2473/image-size/large?v=v2&px=999 "_4-1739090949315.png")

3出现安装界面，点击下一步即可

![_5-1739090949319.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116651iBFC64F346DC8462B/image-size/large?v=v2&px=999 "_5-1739090949319.png")

4勾选**“我已阅读并接受本许可协议的条款”**后点下一步

![_6-1739090949328.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116652iE5C5B5709232AD7F/image-size/large?v=v2&px=999 "_6-1739090949328.png")

5打印机连接类型选择，**选择无线网络连接**后点击下一步

![_7-1739090949335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116654i7852E393C84D58CA/image-size/large?v=v2&px=999 "_7-1739090949335.png")

6选择无线网络连接有**两个选项**：第一个选项为**设置打印机的无线网络连接**（通过电脑设置），第二个选项适用于打印机**已经连接到无线网络**的场景（之前已经设置过无线连接）。

如果是新机**未设置过**网络连接请选择**选项一**。

![_8-1739090949340.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116653iBF5E81A7D499D13C/image-size/large?v=v2&px=999 "_8-1739090949340.png")

7无线设置方法有两个选择：使用**无线直连**以及使用**USB电缆**。一般**推荐选择**使用USB电缆。选择**使用USB电缆**后点击下一步

![_9-1739090949345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116655i44A3BB182884C5CA/image-size/large?v=v2&px=999 "_9-1739090949345.png")

8出现连接USB线提示，按提示连接USB线（也可以先连接好）后点击下一步

![_10-1739090949355.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116657iECB7F2DFE12F5298/image-size/large?v=v2&px=999 "_10-1739090949355.png")

9出现无线网络选择界面，选择需要连接的路由下一步。请注意打印机**必须和电脑连接同一网络**，否则会出现无法发现网络中的打印机的问题。

![_11-1739090949364.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116656iC04500889CB5D481/image-size/large?v=v2&px=999 "_11-1739090949364.png")

10输入**路由器密码**后点击下一步

![_12-1739090949368.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116658i682BA1B3A5EFCDF1/image-size/large?v=v2&px=999 "_12-1739090949368.png")

11等待无线网络连接完成

![_13-1739090949371.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116659i63E8A7D3B87E8D76/image-size/large?v=v2&px=999 "_13-1739090949371.png")

12无线连接设置完成，按提示拔掉USB线后点击下一步进入驱动程序安装界面

![_14-1739090949383.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116660i819D2AF36154BD71/image-size/large?v=v2&px=999 "_14-1739090949383.png")

13出现驱动软件安装选项，OCR可根据需求自行勾选，点击下一步

![_15-1739090949389.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116662iDDE8287B140FD257/image-size/large?v=v2&px=999 "_15-1739090949389.png")

14出现提示正在安装软件，耐心等待安装

![_16-1739090949393.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116661i8A7499FF0532658E/image-size/large?v=v2&px=999 "_16-1739090949393.png")![_17-1739090949398.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116663iD813AC2F301E0956/image-size/large?v=v2&px=999 "_17-1739090949398.png")

15出现驱动安装完成提示，可以**勾选打印测试页**测试能否正常打印或者点击完成后直接尝试打印自己的文档

![_18-1739090949402.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116664i031DC134D887CD73/image-size/large?v=v2&px=999 "_18-1739090949402.png")

# ✅【使用指南】HP Laser MFP 116w Windows系统如何使用USB线连接安装驱动

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-Windows-xi-tong-ru-he-shi-yongUSB-xian-lian-jie-an-zhuang-qu-dong/ta-p/1328653](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-116w-Windows-xi-tong-ru-he-shi-yongUSB-xian-lian-jie-an-zhuang-qu-dong/ta-p/1328653)*

HP Laser MFP 116w Windows系统如何使用USB线连接安装驱动

本文以HP Laser MFP 116w为例，适用于111nw/112a/115a/115w/115nw/117w

本文以Windows 11系统为例，适用于Windows 10

**操作方法：**

**步骤一：下载驱动**

1打开电脑浏览器，地址栏中输入HP官网地址**[www.hp.com](http://www.hp.com)**，进入官网后点击**支持**，点击**软件与驱动程序。**

![_0-1739004924111.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116581i04809E671B94E3B6/image-size/large?v=v2&px=999 "_0-1739004924111.png")

2 点击**打印机**，搜索**机器型号数字部分**，然后选择**您的打印机**

![_1-1739004975048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116582i13828C1F6E985778/image-size/large?v=v2&px=999 "_1-1739004975048.png")

3进入软件和驱动程序后选择**电脑操作系统**，找到**驱动程序-全功能驱动安装程序**，点击**下载**

![_2-1739005015228.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116583i47F7E7CB3076CA7A/image-size/large?v=v2&px=999 "_2-1739005015228.png")

**步骤二：下载驱动**

1驱动下载完成后，找到驱动文件并双击运行

![_3-1739005042394.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116584i5B191D6395CD4B1F/image-size/large?v=v2&px=999 "_3-1739005042394.png")

2出现解压提示，等待即可

![_4-1739005057189.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116585i0AFD7DCDB8B06F93/image-size/large?v=v2&px=999 "_4-1739005057189.png")

3出现安装界面，点击下一步即可

![_5-1739005103243.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116586i1A8585CD3FA4CA72/image-size/large?v=v2&px=999 "_5-1739005103243.png")

4**勾选“我已阅读并接受本许可协议的条款”**后点下一步

![_6-1739005103252.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116587i252E102BEB92D21F/image-size/large?v=v2&px=999 "_6-1739005103252.png")

5打印机连接类型选择，**选择USB连接**后点击下一步

![_7-1739005151475.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116588i009D18E1F9FF4769/image-size/large?v=v2&px=999 "_7-1739005151475.png")

6出现驱动软件安装选项，OCR可根据需求自行勾选，点击下一步

![_8-1739005167452.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116589iE5FD521A5E65393A/image-size/large?v=v2&px=999 "_8-1739005167452.png")

7出现提示正在安装软件，耐心等待安装

![_9-1739005167457.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116591i729FE892381A7C86/image-size/large?v=v2&px=999 "_9-1739005167457.png")

8出现驱动安装完成提示，可以**勾选打印测试页**测试能否正常打印，或者点击完成后直接尝试打印自己的文档。

![_10-1739005167460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116590iD98DC38EF742DC6A/image-size/large?v=v2&px=999 "_10-1739005167460.png")

# ✅【使用指南】HP Laser MFP 111nw&115w&115nw&116w&117w WIN7...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-111nw-amp-115w-amp-115nw-amp-116w-amp-117w/ta-p/1328635](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-Laser-MFP-111nw-amp-115w-amp-115nw-amp-116w-amp-117w/ta-p/1328635)*

HP Laser MFP 111nw&115w&115nw&116w&117w WIN7系统如何无线连接安装驱动

**操作方法：**

1 电脑打开浏览器在网址栏输入**hp.com**进入官网，点击左上角**支持**—**软件与驱动程序**。

![_1-1739003188562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116565iF1E6FD767987E7BE/image-size/large?v=v2&px=999 "_1-1739003188562.png")

2 产品类型选择打印机，输入打印机型号（以115w为例）点击搜索。

![_2-1739003211259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116566iCE6943E922B1BE9B/image-size/large?v=v2&px=999 "_2-1739003211259.png")

3 进入驱动下载页面，需要手动选择驱动系统版本，请选择Windows 10。

![_3-1739003235007.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116567i7976DB8031B18133/image-size/medium?v=v2&px=400 "_3-1739003235007.png")

4 选择系统版本后点击提交。

![_4-1739003265711.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116568iB57C781107122B1F/image-size/large?v=v2&px=999 "_4-1739003265711.png")

5 驱动页面重新加载打开，点击打开**驱动程序**，下载全功能驱动软件。

![_5-1739003290573.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116569iC42D9983A65CF4C3/image-size/large?v=v2&px=999 "_5-1739003290573.png")

6 驱动下载完成后，找到驱动文件并双击运行，点击下一步。

![_6-1739003363982.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116570i841A917D8BF94B16/image-size/medium?v=v2&px=400 "_6-1739003363982.png")

7 由于系统版本较低，可坑会出现关于数字签名提示，直接关闭，勾选同意协议，点击下一步。

![_7-1739003393386.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116571iC4B04E5A8D896EE1/image-size/large?v=v2&px=999 "_7-1739003393386.png")

8 打印机连接类型选择，以无线网络连接为例，选择后点击下一步，打印机尚未联网，选择“是，我将设置无线网络”。

![_8-1739003429531.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116572iDB27CCFB36DA0D16/image-size/large?v=v2&px=999 "_8-1739003429531.png")

9 无线设置方法有两个选择，推荐选择使用USB电缆，点击下一步。按提示连接USB线。

![_9-1739003461082.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116573iBE337A468AFEEC83/image-size/large?v=v2&px=999 "_9-1739003461082.png")

10 电脑检测到附近的无线网络信号，选择需要连接的网络点击下一步。电脑如果是无线联网，Wi-Fi密码自动填充无需填写，如果是有线网络连接，需要手动输入Wi-Fi密码。

11 请注意打印机必须和电脑连接同一网络，否则会出现无法发现网络中的打印机的问题。

![_10-1739003540919.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116574i5DC60E4D5B04F546/image-size/large?v=v2&px=999 "_10-1739003540919.png")

12 等待无线网络连接完成，按提示拔掉USB线后点击下一步进入驱动程序安装界面，无需修改安装选项，点击下一步进行驱动安装。

![_11-1739003571406.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116575i74E7AC77C0514E4E/image-size/large?v=v2&px=999 "_11-1739003571406.png")

13 耐心等待驱动安装完成，由于系统版本原因安装过程会出现2次安全验证弹窗，请**点击始终安装**。

![_12-1739003840756.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116576iB94FCE542A5DA54B/image-size/large?v=v2&px=999 "_12-1739003840756.png")

14 驱动安装完成，可以勾选打印测试页测试能否正常打印，或者点击完成后直接尝试打印自己的文档。建议勾选启用打印机状态监视器选项。

![_13-1739003868022.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116577iC2D9B1C6F094A782/image-size/large?v=v2&px=999 "_13-1739003868022.png")

15 勾选状态监视器选项后，打印后桌面右下角会有打印机状态提示。当打印机出现问题如缺纸、卡纸等故障也能看到报错，方便排查故障原因。

![_14-1739003908857.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116578i526E45373422B5CE/image-size/large?v=v2&px=999 "_14-1739003908857.png")

# ✅【使用指南】DJ4900系列 苹果手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4900xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1328619](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4900xi-lie-ping-guo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1328619)*

DJ4900系列 苹果手机使用打印机HP Setup信号设置无线

注意：目前HP Smart最新版本为17.35.1，建议在苹果系统手机APP Store里下载最新版本HP Smart

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1739002541750.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116555i4503DFB708EE4289/image-size/medium?v=v2&px=400 "_0-1739002541750.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_1-1739002646127.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116556i7EDA3536DF556989/image-size/medium?v=v2&px=400 "_1-1739002646127.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后选择【无线局域网与蜂窝网络】，选择【设置新打印机】，应用程序和打印机隐私许可界面选择【全部接受】

![_2-1739002663980.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116557i576552F570ECFCA0/image-size/large?v=v2&px=999 "_2-1739002663980.png")

2 提示HP Smart跟踪活动点击【允许】，提示查找并连接到本地网络上的设备点击【允许】，HP Smart想要使用蓝牙点击【允许】

![_3-1739002696280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116558i8215FA2B100DC14F/image-size/large?v=v2&px=999 "_3-1739002696280.png")

3 点击搜索到的【DeskJet 4900 series】打印机信号以设置此打印机，提示HP Smart使用位置点击【使用App时允许】

![_4-1739002733592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116559iBD77A3A1270CD603/image-size/medium?v=v2&px=400 "_4-1739002733592.png")

4 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持2.4G网络

![_5-1739002750772.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116560i1CE8BB88C33008BB/image-size/medium?v=v2&px=400 "_5-1739002750772.png")

5 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

![_6-1739002770757.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116561iB42C95DBEA362E95/image-size/large?v=v2&px=999 "_6-1739002770757.png")

6 设置完成页面可点击【跳过打印页面】

![_7-1739002791341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116562i5387D9D4BC537629/image-size/large?v=v2&px=999 "_7-1739002791341.png")

7 至此打印机无线配置完成

![_8-1739002833785.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116563iC47F33B20C3FC076/image-size/medium?v=v2&px=400 "_8-1739002833785.png")

# ✅【使用指南】DJ4900系列 安卓手机使用打印机HP Setup信号设置无线

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4900xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1328603](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-DJ4900xi-lie-an-zhuo-shou-ji-shi-yong-da-yin-jiHP-Setup-xin-hao-she-zhi-wu-xian/ta-p/1328603)*

**注意：**目前HP Smart最新版本为17.25.xx，建议在安卓系统手机应用商店里下载HP Smart最新版本

**操作方法：**

步骤一：将打印机网络恢复默认状态

打印机电源按钮常亮时，同时按住取消和无线按钮，直到打印机电源按钮闪烁时松手。

![_0-1739000411259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116541i9BD6CE8274F4447C/image-size/medium?v=v2&px=400 "_0-1739000411259.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

**注意：**小米手机可在应用商店里下载应用宝，在应用宝里下载最新版本HP Smart

![_1-1739000449807.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116542i8F42A9C23E904094/image-size/medium?v=v2&px=400 "_1-1739000449807.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，点击【设置新打印机】

![_2-1739000465409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116543i1DD3E0368682948F/image-size/medium?v=v2&px=400 "_2-1739000465409.png")

2 隐私许可点击【全部接受】

![_3-1739000488532.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116544iD0F6F8462405673C/image-size/medium?v=v2&px=400 "_3-1739000488532.png")

3 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_4-1739000517632.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116545i4C7D8B2769054EB0/image-size/medium?v=v2&px=400 "_4-1739000517632.png")

4 点击搜索到的【DeskJet 4900 series】打印机信号

![_5-1739000532367.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116546i5AD8245CDFD68AE2/image-size/medium?v=v2&px=400 "_5-1739000532367.png")

5 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_6-1739000554814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116547iB949C6FF7C4BDBAD/image-size/medium?v=v2&px=400 "_6-1739000554814.png")![_7-1739000559829.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116548i5B58429C0B66596D/image-size/medium?v=v2&px=400 "_7-1739000559829.png")

6 按照提示按下打印机上闪烁的【信息】按钮，提示打印机更新时可根据个人需求进行选择，点击【应用】

![_8-1739000584906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116549i3BCE1ACA30434FBC/image-size/large?v=v2&px=999 "_8-1739000584906.png")

7 设置完成页面可点击【跳过打印页面】

![_9-1739000605698.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116550i88B8ADBD74EF4148/image-size/medium?v=v2&px=400 "_9-1739000605698.png")

8 进入HP Smart主页面，至此打印机无线配置完成

![_10-1739000621328.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116551iC7017353D88A35E6/image-size/medium?v=v2&px=400 "_10-1739000621328.png")

# ✅【技术分享】HP 4004d如何设置A5纸张横向进纸打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-HP-4004d-ru-he-she-zhiA5zhi-zhang-heng-xiang-jin-zhi-da-yin/ta-p/1291657](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-HP-4004d-ru-he-she-zhiA5zhi-zhang-heng-xiang-jin-zhi-da-yin/ta-p/1291657)*

1，将A5纸张横向放入纸盒中，将挡板挡好，挡紧。

2，使用电脑通过USB连接打印机，在电脑下载HP SMART软件，并安装。

3，打开HP SMART软件，可以访问HP 4004d的控制页面，找到常规纸盒设置选项--A5进纸方向，选择为横向，点击应用。

注明，如果通过打开HP SMART软件，访问HP 4004d的控制页面显示空白，建议打开[www.hp.com下载最新固件并安装，可以解决这一问题。](http://www.hp.com下载最新固件并安装，可以解决这一问题。)

# ✅【使用指南】打印机提示输入用户名和密码怎么办？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-da-yin-ji-ti-shi-shu-ru-yong-hu-ming-he-mi-ma-zen-me-ban/ta-p/1291663](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-da-yin-ji-ti-shi-shu-ru-yong-hu-ming-he-mi-ma-zen-me-ban/ta-p/1291663)*

打印机提示输入用户名和密码怎么办？（适用于HP Color LaserJet Pro 4203 打印机 ）

从打印机控制面板访问某些设置时，打印机可能会提示输入用户名和密码。

出于安全考虑，打印机控制面板中的某些设置已锁定。要访问这些设置，请使用您的用户名和密码 (PIN) 登录。

注： 

如果管理员已经配置了用户名和密码，或者已将默认 PIN 码更改为自定义 PIN 码，请联系打印机管理员，获取用户名和密码。

选择登录方法并登录。

1. 在控制面板上，按向下按钮选择登录方法，然后按确定。
2. 选择设备管理员，然后按确定。
3. 选择输入密码，按确定，然后输入密码。
4. 默认密码是位于前挡盖内标签上的 PIN 码。

# ✅【使用指南】如何连接到 HP Smart Admin

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-lian-jie-dao-HP-Smart-Admin-HP-LaserJet-Pro-duo-gong-neng-yi-ti-ji-3101-3108/ta-p/1291800](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-lian-jie-dao-HP-Smart-Admin-HP-LaserJet-Pro-duo-gong-neng-yi-ti-ji-3101-3108/ta-p/1291800)*

将您的打印机连接到 HP Smart Admin，即可访问基于云的功能和服务以及其他打印解决方案。

注： 

连接到 HP Smart Admin 是可选步骤。如果您对访问基于云的功能和服务不感兴趣，请跳过这些步骤。

如果您选择跳过此步骤，系统会提示您下载 HP Smart 打印驱动程序。

1. 在您的计算机上，打开 Web 浏览器并访问 [hpsmart.com/connect](https://hpsmart.com/connect)，打开 HP Smart Setup。
2. 在 HP Smart Setup 页面，单击继续。
3. 为打印机选择帐户类型（公司托管或个人），然后单击创建帐户或登录。

   在下一个屏幕上，系统会提示您创建 HP 帐户。

   如果您之前已经创建了 HP 帐户，则需要使用创建帐户时使用的电子邮件地址和密码登录。
4. 请输入您的名字和姓氏、电子邮件地址、国家/地区和帐户密码，然后单击创建帐户，创建 HP 帐户。

   注： 

   如果您过去已经创建了 HP 帐户，请使用您的电子邮件地址和密码登录。

   验证码会发送到您创建 HP 帐户时输入的电子邮件地址。
5. 在文本字段中输入验证码（通过电子邮件接收），然后单击验证。验证帐户后，单击继续。
6. 出现提示时，指定打印机所有者，单击复选框以接受 HP Smart Admin 使用条款，然后单击继续。
7. 当提示输入配对码时，输入您在上一步（步骤 6）中检索到的配对码，然后单击继续。

   当配对码被接受时，将显示一条消息。
8. 按照屏幕说明操作，为打印机命名，然后单击继续。如果您不希望为打印机命名，请单击跳过。

   当您的打印机成功连接到 HP Smart Admin 时，会显示一条消息。
9. 单击继续，查看其他设置选项（包括设置打印功能并发送测试页、设置扫描目标位置和设置打印机传真的选项）。
10. 请单击“设置打印功能并发送测试页”选项旁边的设置，然后单击“安装 HP Smart”旁边的安装，来安装 HP Smart 打印驱动程序。

    完成 HP Smart 安装后，单击完成。
11. 在“完成打印机设置”屏幕的底部，单击转至 HP Smart Admin，打开 HP Smart Admin 仪表板。

    在 HP Smart Admin 仪表板中，您可以管理打印机、监控打印使用情况、邀请其他用户从其设备启用打印功能、加入 HP Instant Ink 的免费试用计划以及注册其他打印解决方案，提高打印效率。

# ✅【使用指南】如何让通过软件连接打印机

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-rang-tong-guo-ruan-jian-lian-jie-da-yin-ji-HP-LaserJet-Pro-duo-gong-neng-yi-ti-ji-3101-3108/ta-p/1291807](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-rang-tong-guo-ruan-jian-lian-jie-da-yin-ji-HP-LaserJet-Pro-duo-gong-neng-yi-ti-ji-3101-3108/ta-p/1291807)*

选择此方法时，打印机控制面板上会显示一条消息，指示您访问 [hpsmart.com/setup](https://hpsmart.com/setup)（在您计算机上的 Web 浏览器中）安装 HP Easy Start 软件并继续设置。

**注：**

**如果您此时不想安装打印机软件，请触摸打印机控制面板上的稍后连接。系统提示您在打印机控制面板上设置日期和时间。**

1. 在您的计算机上，打开 Web 浏览器并访问 [hpsmart.com/setup](https://hpsmart.com/setup)，然后单击安装 HP Easy Start，下载该软件。
2. 下载软件后，单击 .exe 文件，打开 HP Easy Start。按照软件中的提示接受最终用户许可协议。然后该软件会在您的网络上搜索打印机。

   找到打印机后，即会在屏幕上显示打印机。

   如果没有列出您的打印机，请单击我的打印机未显示。
3. 在“找到打印机”屏幕上，单击继续，将您的打印机连接到 Wi-Fi。

   **注：**

   **使用软件将打印机连接到 Wi-Fi 时，在设置过程中您的计算机必须位于打印机附近。**

   **重要：**

   **如果您在两小时内没有连接到无线网络，则必须重新启动打印机。**

   为确认您靠近打印机，软件中会显示一条消息，其中包含在打印机控制面板上选择“允许”的指示。
4. 在打印机控制面板屏幕上，触摸允许。

   HP Easy Start 即会配置打印机并将其添加到网络。软件中显示“网络设置”屏幕。

   **注：**

   **如果您的网络需要设置代理，请在软件中单击编辑代理设置，输入设置，然后单击应用。**
5. 在“网络设置”屏幕上，单击继续。

   打印机检查固件更新。如果提示继续固件更新，请单击是。
6. 当软件出现提示时，单击生成配对码。

   配对码随即出现在打印机控制面板上。
7. 记下下一步（步骤 7）中需要的配对码。

   **注：**

   **配对码的有效时间仅为 2 小时。执行 HP Smart Setup（在步骤 7 中）过程中，如果您未在两小时内输入配对码，则会自动生成新的配对码。**
8. 在软件屏幕，单击打开 HP Smart Admin，在 Web 浏览器中打开 [hpsmart.com/connect](https://hpsmart.com/connect) 页面。
9. 继续执行**步骤 7**，按照说明连接到 HP Smart。

   注： 

   **连接到 HP Smart Admin 的步骤（步骤 7）是可选步骤。如果您不希望将打印机连接到 HP Smart Admin，您可以在此处停止。**

   **如果您跳过连接到 HP Smart Admin 的步骤，系统会提示您下载 HP Smart 打印驱动程序。**

# ✅【使用指南】HP LaserJet Pro MFP

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-LaserJet-Pro-MFP-tong-guo-da-yin-ji-kong-zhi-mian-ban-fa-song-chuan-zhen/ta-p/1291595](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-LaserJet-Pro-MFP-tong-guo-da-yin-ji-kong-zhi-mian-ban-fa-song-chuan-zhen/ta-p/1291595)*

请按照下面的说明使用打印机控制面板发送传真。

1, 装入文档：

1. 如果您在扫描仪玻璃板上装入原稿，请将其面朝下放在玻璃板上，与左后角对齐。
2. 如果您将多页文稿装入文档进纸器中，请将其面朝上装入，然后调整纸张导板，使其紧贴纸叠。

**注： 如果文档同时位于文档进纸器和扫描仪玻璃板，打印机将处理文档进纸器中的文档，而不是扫描仪玻璃板上的文档。**  
2, 在打印机控制面板上，轻触传真图标。

3, 要输入传真号码，请执行以下操作之一：

1. 轻触输入传真号码字段，然后使用小键盘输入传真号码。要发送到多个传真号码，请在输入每个传真号码后轻触暂停按钮。输入完所有传真号码后，轻触完成按钮。
2. 轻触输入传真号码字段旁边的地址簿图标以打开地址簿。
3. 轻触传真要发送到的每个联系人，在完成后轻触添加。

**注： 添加按钮将显示您正在添加的联系人的个数。**  
4, 检查传真号是否正确，然后轻触确认。

5, 轻触发送以发送传真。

**注： 如果您是从扫描仪玻璃板发送传真，并且您的文档包含多个页面，请遵照控制面板提示来确认和装入其他页面。**

# ✅【使用指南】如何从软件发送传真 (Windows)？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-cong-ruan-jian-fa-song-chuan-zhen-Windows/ta-p/1291604](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-cong-ruan-jian-fa-song-chuan-zhen-Windows/ta-p/1291604)*

在 Windows 中使用 HP 通用传真驱动程序传真文档。仅在打印机软件安装程序中包含 HP 通用传真驱动程序时，此选项才可用。（HP LaserJet Pro MFP）

发送传真的步骤根据规格的不同而异。以下是最典型的步骤。

1， 从软件程序中，选择打印选项。

2， 从打印机列表中选择 HP 通用传真驱动程序，然后单击打印。

“HP 传真查找器”对话框将打开。

3， 在 HP 传真查找器对话框中，选择要使用的 HP 打印机。

对话框包括多个选项，例如从最近用过的打印机列表中选择打印机、按 IP 地址查找打印机、搜索网络打印机或选择本地设备。

4， 选择打印机后，单击传真。

“发送传真”对话框将打开。

5， 在收件人字段中输入一个或多个收件人的传真号码，然后单击添加。

**注： 要调整传真设置，请单击设置按钮。**  
6， 准备好发送传真后，单击发送传真。

# ✅【使用指南】如何使用 HP Send Fax 软件发送传真

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-Send-Fax-ruan-jian-fa-song-chuan-zhen/ta-p/1291606](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-Send-Fax-ruan-jian-fa-song-chuan-zhen/ta-p/1291606)*

如果您有硬拷贝传真，但想要添加数字封面或扫描其它页面，请使用 HP Send Fax 软件。

**注： 仅在打印机软件安装程序中包含 HP 通用传真驱动程序（适用于 Windows）时，此选项才可用。**

1. 装入文档：

   * 如果您在扫描仪玻璃板上装入原稿，请将其面朝下放在玻璃板上，与左后角对齐。
   * 如果您将多页文稿装入文档进纸器中，请将其面朝上装入，然后调整纸张导板，使其紧贴纸叠。
2. 在计算机上，单击 Windows 图标打开“开始”菜单，导航到 HP 文件夹并单击，然后单击 HP 发送传真。

   “HP 传真查找器”对话框将打开。
3. 在 HP 传真查找器对话框中，选择要使用的 HP 打印机。

   对话框包括多个选项，例如从最近用过的打印机列表中选择打印机、按 IP 地址查找打印机、搜索网络打印机或选择本地设备。
4. 选择打印机后，单击传真。

   “发送传真”对话框将打开。
5. 在收件人字段中输入一个或多个收件人的传真号码，然后单击添加。

   **注： 要调整传真设置，请单击设置按钮。**
6. 单击添加扫描，然后按照屏幕上的提示从玻璃板或文档进纸器扫描页面。
7. 如果需要，单击添加封面，根据需要填写字段，单击保存，然后单击 完成。
8. 准备好发送传真后，单击发送传真。

# ✅【使用指南】如何使用 HP 打印机或传真机（ Windows 系统）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-Windows-xi-tong/ta-p/1291628](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-Windows-xi-tong/ta-p/1291628)*

从文档“打印”菜单或使用 HP 打印机助手发送传真，并使用 HP 数字传真接收传真。

在开始操作前，请确认您的打印机已连接至电话线路，并能够收发传真，而且在计算机上安装了 HP 全功能驱动程序和软件。如果您尚未安装该软件，请转至 [123.hp.com](https://123.hp.com/)（英文）。

**从文档“打印”菜单发送传真** (Windows)：打开您想要传真的文档，单击文件 > 打印 > 打印机，选择名称中含有**传真**的打印机（例如：传真 - HP OfficeJet Pro 6970），然后单击打印，以打开发送传真窗口。

**从 HP 打印机助手发送传真** (Windows)：单击打印机、扫描及传真选项卡，然后单击传真 > 发送传真，以打开发送传真窗口，您可在此窗口输入传真号码并更改设置和首选项。

**将传真保存至计算机或电子邮件**：通过 HP 打印机软件设置 **HP 数字传真**，将传入的传真保存至计算机或网络上的某个文件夹中，或者将其转发到您的电子邮件收件箱。

有关使用“数字传真”的更多信息，请转至 [HP 打印机 - 使用 HP 数字传真以便在计算机或电子邮件中接收传真](https://support.hp.com/cn-zh/document/ish_2892871-2525099-16)。

# ✅【使用指南】如何使用 HP 打印机或传真机接收传真

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-jie-shou-chuan-zhen/ta-p/1291627](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-jie-shou-chuan-zhen/ta-p/1291627)*

## 按打印机上的传真按钮，手动接收传入的传真。否则，打印机或传真机会自动接收传入的传真，进行打印，并转发至电子邮件，或将其保存到计算机上的某个文件夹中，具体情况视您的传真接收设置而定。

以下设置位于打印机控制面板的传真或设置菜单上，或 HP 软件中。

* **应答模式/自动接听**：如果您希望传真机在指定响铃次数后接听电话并接受传真，请开启该功能。如果该功能处于关闭状态，则您必须从打印机控制面板手动接收传入传真。
* **应答前响铃次数**：设置在打印机接听电话前的响铃次数。如果是和语音通话共享电话线路，请选择一个可以让您接听电话的响铃次数。如果是和答录机共享电话线路，请选择比答录机多两次的响铃次数，以便答录机在打印机之前应答。
* **双面传真打印**：根据您的打印机型号，打开双面传真打印选项，以便在纸张的两面打印传入的传真。
* **将传真保存至计算机或电子邮件**：通过 HP 打印机软件设置 **HP 数字传真**，将传入的传真保存至计算机或网络上的某个文件夹中，或者将其转发到您的电子邮件收件箱。

  有关使用“数字传真”的更多信息，请转至 [HP 打印机 - 使用 HP 数字传真以便在计算机或电子邮件中接收传真](https://support.hp.com/cn-zh/document/ish_2892871-2525099-16)。

# ✅【使用指南】如何使用 HP 打印机或传真机发送传真

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-fa-song-chuan-zhen/ta-p/1291607](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-shi-yong-HP-da-yin-ji-huo-chuan-zhen-ji-fa-song-chuan-zhen/ta-p/1291607)*

#### 将文档放入打印机，拨打打印机控制面板上的接收传真号码，然后发送传真。

1. 如果您知道收件人在家或在家办公并与他们的传真机共用电话线路，则给他们打电话告诉他们您正在发送传真。
2. 放入需要传真的文档。

   **扫描仪玻璃板**：提起扫描仪盖板，根据打印机上的参考线将原件打印面朝下放置到玻璃板上，然后合上扫描仪盖板。

   **自动文档进纸器 (ADF)**：根据纸盒上的参考线，放入单页或多页文档。对于大多数机型，文档的打印面朝上，上边缘在前。调整纸张宽度导板，使其轻轻靠着纸张边缘。
3. 请确保在进纸盒中放入空白纸张，以便打印可能需要打印的任何传真报告。
4. 在打印机上，拨打接收传真号码，包括外线接入码和长途电话国家代码和地区代码。如果您使用快速拨号，请确认已保存的号码包括数字间的破折号。
5. 按下黑色、彩色或发送按钮，发送传真。

   * 如果您听到忙音，则接收传真的电话线路处于忙碌状态。稍后再次尝试发送传真。
   * 如果您听到某人接听电话的声音，请等待他们手动接收传真，或者如果您怀疑电话号码错误，请从控制面板取消传真。
   * 如果您听到尖锐的声响，则正在发送您的传真。

   打印传真报告。
6. 阅读传真报告，确认传真发送成功，或者如果出现错误，请了解如何解决问题。

# ✅【解决方案】HP LaserJet Pro MFP

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-HP-LaserJet-Pro-MFP-chuan-zhen-nei-cun-yi-man-de-chu-li-jian-yi/ta-p/1291640](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-HP-LaserJet-Pro-MFP-chuan-zhen-nei-cun-yi-man-de-chu-li-jian-yi/ta-p/1291640)*

1. **解决方案 1**：关闭打印机，然后重新开启。
2. **解决方案 2**：从存储器中删除已存储的传真。

   1. 从打印机控制面板上的主屏幕中：将屏幕顶部的选项卡向下滑动以打开“仪表板”，然后轻触“设置”图标 。
   2. 滚动至传真设置并轻触，然后轻触工具。
   3. 轻触清除传真日志/内存，然后轻触清除以确认。
3. **解决方案 3**：将较大的传真作业分成几个小作业，然后分别传真它们。

# ✅【使用指南】如何下载惠普打印机驱动？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-xia-zai-hui-pu-da-yin-ji-qu-dong/ta-p/1260398](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-xia-zai-hui-pu-da-yin-ji-qu-dong/ta-p/1260398)*

1，打开浏览器，输入网址[www.hp.com](http://www.hp.com，回车，打开HP官网。)，回车，打开HP官网。

2，如下图，选择支持，然后选择软件与驱动程序 。

![Tsingddi_0-1698401878796.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98366iA6C05359DEC8A729/image-size/medium?v=v2&px=400 "Tsingddi_0-1698401878796.png")

3，选择打印机

![Tsingddi_1-1698401949407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98367iAE0FB7F3E5ED7155/image-size/medium?v=v2&px=400 "Tsingddi_1-1698401949407.png")

4，输入打印机型号

![Tsingddi_2-1698402046875.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98368i1A75E7B6190625E2/image-size/medium?v=v2&px=400 "Tsingddi_2-1698402046875.png")

5，可以打开下载页面，可以根据需要下载驱动，软件或者固件程序。

![Tsingddi_3-1698402083920.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98369iB9ADBFC775B51A47/image-size/medium?v=v2&px=400 "Tsingddi_3-1698402083920.png")

# ✅【技术分享】惠普 LaserJet Pro 系列如何更新打印机固件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-LaserJet-Pro-xi-lie-ru-he-geng-xin-da-yin-ji-gu-jian/ta-p/1260401](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-LaserJet-Pro-xi-lie-ru-he-geng-xin-da-yin-ji-gu-jian/ta-p/1260401)*

HP 定期为打印机提供固件更新，以帮助解决任何已知问题并添加新功能（包括新的 Web 服务应用程序）。要获取所有最新更新，必须更新打印机上的固件。

有**两种支持的方法（在下方列出）可更新打印机上的固件**。

## 方法 1：使用打印机控制面板更新固件

使用该方法，可通过使用打印机控制面板来更新固件（仅适用于联网打印机），并可将打印机设置为在有新的更新可用时自动更新固件。

**必须**将打印机连接到互联网，才能通过网络连接更新固件。

注： 

这些步骤因控制面板的类型而异。

通常是找到面板的设置--服务--固件更新，打印机会自动检查固件版本然后进行自动更新。

## 方法 2：使用 HP Printer Update 实用程序更新固件

使用此方法手动下载并安装 HP Printer Update 实用程序。

注： 

此方法是对通过 USB 电缆连接到计算机的打印机唯一可用的固件更新选项。此方法还适用于连接到网络的打印机。

注： 

您必须已安装打印驱动程序，才能使用此方法。

### 准备更新

1. 打印网络设置页或打印机状态页以检查当前固件版本。

   1. 在打印机控制面板上，按 OK 以显示主屏幕。
   2. 使用箭头按钮导航到*设置*，然后按 OK。
   3. 导航到*报告*菜单并打开它。
   4. 选择*打印机网络配置报告*以打印网络设置页或选择*打印机状态报告*。
   5. 记下所安装的固件版本。

      注： 

      升级固件后，版本将更改为 925.2119A。
2. 下载固件文件。

   1. 访问 [www.hp.com/go/support](http://www.hp.com/go/support)，单击软件和驱动程序，然后单击打印机。
   2. 在搜索字段中键入打印机名称，然后选择提交。
   3. 在固件部分中，查找固件更新文件。
   4. 单击下载，然后将文件保存到计算机。

### 更新固件 - Windows

1. 导航到保存该 .exe 文件的位置。
2. 双击该文件以开始升级过程。

   随后将打开打印机实用程序。
3. 等待该实用程序查找通过 USB 或网络连接到 PC 的打印机。
4. 选择要升级其固件的打印机，然后选择更新。

1. 随后即开始固件升级。

   注： 

   控制面板将显示升级状态。首先将显示正在更新...，然后在传输文件后，消息将变为正在下载...。
2. 下载完毕后，请等待打印机重新引导至`就绪`状态。它将自动重新引导。
3. 要确认打印机固件升级已成功，请按照以前遵循的步骤打印*打印机网络配置报告*或*打印机状态报告*，然后检查固件版本。
4. 单击确定按钮以关闭该实用程序。

# ✅【使用指南】惠普LaserJet Pro MFP 如何使用 HP Scan 软件进行扫描 (Wind...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-shi-yong-HP-Scan-ruan-jian-jin-xing-sao-miao-Windows/ta-p/1260405](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-shi-yong-HP-Scan-ruan-jian-jin-xing-sao-miao-Windows/ta-p/1260405)*

# HP LaserJet Pro MFP - 使用 HP Scan 软件进行扫描 (Windows)

了解 Windows 版 HP Scan 软件。

还可使用 HP Smart 应用程序从打印机扫描文档和照片、用电脑相机拍摄物体或将扫描工具用于保存在电脑上的文件。使用 HP Smart 并将打印机与 HP 帐户配对，即可访问高级扫描功能，如扫描到云位置。

有关用 HP Smart 设置和使用扫描功能的信息，请访问 [hpsmart.com](https://www.hpsmart.com/)。

## 从计算机扫描

在 Windows 中使用 HP Scan 软件，从计算机而不是从打印机控制面板启动扫描。您可以将扫描的图像保存为一个文件，或将其发送到另一个软件应用程序。

1. 根据打印机上的指示灯将文档装入文档进纸器或扫描仪玻璃板上。
2. 打开 HP Printer Assistant：

   * **Windows 11**：从开始菜单中，依次单击所有应用、HP 文件夹，然后选择打印机名称。
   * **Windows 10**：从开始菜单中，单击 HP 文件夹，然后选择打印机名称。
   * **Windows 8.1**：单击开始屏幕左下角的向下箭头，然后选择打印机名称。
   * **Windows 8**：右击开始屏幕上的空白区域，单击应用程序栏中的所有应用程序，然后选择打印机名称。
   * **Windows 7：**从计算机桌面中，单击开始，选择所有程序，单击 HP，单击打印机的文件夹，然后选择打印机名称。
3. 在 HP Printer Assistant 中选择扫描，然后选择扫描文档或照片。
4. 调整设置（如有必要）。
5. 单击 Scan (扫描) 。

# ✅【使用指南】惠普LaserJet Pro MFP如何扫描到电子邮件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-sao-miao-dao-dian-zi-you-jian/ta-p/1260410](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-sao-miao-dao-dian-zi-you-jian/ta-p/1260410)*

# 了解如何直接从打印机扫描文档并用电子邮件发送它。

还可使用 HP Smart 应用程序从打印机扫描文档和照片、用电脑相机拍摄物体或将扫描工具用于保存在电脑上的文件。使用 HP Smart 并将打印机与 HP 帐户配对，即可访问高级扫描功能，如扫描到云位置。

有关用 HP Smart 设置和使用扫描功能的信息，请访问 [hpsmart.com](https://www.hpsmart.com/)。

## 从打印机通过电子邮件发送扫描的文档

按以下这些步骤从打印机扫描文档并将它直接发送到电子邮件地址或联系人列表。扫描的文件将以电子邮件附件的形式发送到该地址。

**要使用此功能**，**打印机必须连接到网络**，并且**必须配置了“扫描到电子邮件”功能**。

**有关如何配置该功能的说明**，请转到 HP LaserJet Pro MFP - 设置“扫描到电子邮件”。

除了下面的步骤以外，还可观看以下关于如何扫描到电子邮件的视频。

1. 根据打印机上的指示灯将文档装入文档进纸器或扫描仪玻璃板上。
2. 从打印机控制面板上的主屏幕中，轻触扫描图标，然后轻触电子邮件。
3. 如果出现提示，请在登录屏幕中输入登录信息。

   这会将发件人地址设置为与登录信息关联的电子邮件地址。
4. 输入一个或多个电子邮件收件人：

   * 轻触输入电子邮件地址以使用小键盘输入电子邮件地址，然后轻触完成。
   * 轻触“通讯薄”图标
   * 以选择通讯簿中的个人或组联系人。

     1. 从列表中选择要使用的通讯簿，如果需要，请输入密码。
     2. 选择要发送到的个人或组联系人。
     3. 轻触继续。
5. 轻触主题以添加主题行。
6. 如果要预览扫描或更改扫描选项，请执行以下操作：

   * 要预览扫描，请轻触“预览”图标 或轻触以预览。（扫描预览选项因打印机型号而异。）
   * 对于其它扫描选项，请轻触“设置”图标
7. 轻触发送或开始扫描。

# ✅【使用指南】惠普LaserJet Pro MFP 如何设置“扫描到网络文件夹”

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1260411](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-sao-miao-dao-wang-luo-wen-jian-jia/ta-p/1260411)*

# 通过“扫描到网络文件夹”功能，可将文档直接扫描到网络文件夹。打印机必须连接到网络，并且网络管理员必须设置“扫描到网络文件夹”功能，然后才能使用它。

还可使用 HP Smart 应用程序从打印机扫描文档和照片、用电脑相机拍摄物体或将扫描工具用于保存在电脑上的文件。使用 HP Smart 并将打印机与 HP 帐户配对，即可访问高级扫描功能，如扫描到云位置。

有关用 HP Smart 设置和使用扫描功能的信息，请访问 [hpsmart.com](https://www.hpsmart.com/)。

可通过**两种方法**配置“扫描到网络文件夹”功能：(1) 使用“扫描到网络文件夹向导”（在 Windows 中），该向导作为完整软件安装的一部分安装在打印机的 HP 程序组中，或者 (2) 使用 HP 内嵌式 Web 服务器 (EWS)。

查看下面**开始操作前**部分中的信息，然后单击用于设置“扫描到网络文件夹”功能的方法部分，再按照提供的步骤操作。

## 方法 1：使用“扫描至网络文件夹设置向导 (Windows)”

1. 打开 HP Printer Assistant：

   * **Windows 11**：从开始菜单中，依次单击所有应用、HP 文件夹，然后选择打印机名称。
   * **Windows 10**：从开始菜单中，单击 HP 文件夹，然后选择打印机名称。
   * **Windows 8.1**：单击开始屏幕左下角的向下箭头，然后选择打印机名称。
   * **Windows 8**：右击开始屏幕上的空白区域，单击应用程序栏中的所有应用程序，然后选择打印机名称。
   * **Windows 7：**从计算机桌面中，单击开始，选择所有程序，单击 HP，单击打印机的文件夹，然后选择打印机名称。
2. 在 HP Printer Assistant 中选择扫描，然后选择扫描到网络文件夹向导。

   注： 

   如果扫描到网络文件夹向导选项不可用，请跳至本文档中的**方法 2：使用 HP 内嵌式 Web 服务器**部分。
3. 在网络文件夹配置文件对话框中，单击新建按钮。

   此时将打开扫描到网络文件夹设置对话框。
4. 在 1.开始页上的显示名称字段中输入文件夹名称。这是将显示在打印机控制面板上的名称。
5. 使用以下方法之一填写目标文件夹字段：

   * 手动输入文件路径。
   * 单击浏览按钮，导航到文件夹位置。
   * 按以下步骤创建共享文件夹：

     1. 单击共享路径。
     2. 在管理网络共享对话框中，单击新建。
     3. 在共享名称字段中，输入要显示的共享文件夹的名称。
     4. 要填写“文件夹路径”字段，请单击浏览按钮，然后选择以下选项之一。完成后，单击确定。

        + 浏览到计算机上的现有文件夹。
        + 单击新建文件夹，以创建新文件夹。
     5. 如果共享的路径需要说明，请在说明字段中输入说明。
     6. 在共享类型字段中选择以下选项之一，然后单击应用。

        + 公用
        + 私人

        注： 

        为安全起见，HP 建议您选择私人作为共享类型。
     7. 当显示“已成功创建共享”消息时，单击确定。
     8. 选择目标文件夹对应的复选框，然后单击确定。
6. 要在计算机桌面上创建网络文件夹的快捷方式，请选中创建网络文件夹的桌面快捷方式复选框。
7. 如果要求必须在打印机控制面板上输入 PIN 后，打印机才能将扫描的文档发送到网络文件夹，请在安全 PIN 字段中键入一个四位数的 PIN，然后在确认安全 PIN 字段中重新输入此 PIN。单击下一步。

   注： 

   HP 建议创建 PIN 以保护目标文件夹。创建后，每次必须在打印机控制面板上输入 PIN 才能将扫描件发送至网络文件夹。
8. 在 2.身份验证页中，输入用于登录到此计算机的 Windows 用户名和 Windows 密码，然后单击下一步。
9. 在 3. 配置页面上，按以下步骤选择默认扫描设置：

   1. 从文档类型下拉菜单中，选择所扫描文件的默认文件格式。
   2. 从颜色首选项下拉菜单中，选择黑白或彩色。
   3. 从纸张尺寸下拉菜单中，选择所扫描文件的默认纸张尺寸。
   4. 从质量设置下拉菜单中，选择所扫描文件的默认分辨率。

      注： 

      分辨率较高的图像每英寸点数 (dpi) 较多，因此可以显示更多细节。分辨率较低的图像每英寸点数较少，因而显示的细节较少，但文件大小更小。
   5. 在文件名前缀字段中，输入文件名前缀（例如，MyScan）。
   6. 单击下一步。
10. 在 4.完成页中，查看信息并确认所有设置都是正确的。如果存在错误，请单击后退按钮以更正错误。如果设置正确无误，请单击保存并测试按钮以测试配置。
11. 当显示“祝贺您！”消息时，单击完成以完成配置。
12. 网络文件夹配置文件对话框立即显示新添加的发件人电子邮件配置文件。单击完成退出向导。

## 方法 2：使用 HP 嵌入式 Web 服务器 (EWS)

### 第 1 步：从 Web 浏览器访问 HP 嵌入式 Web 服务器 (EWS)

按以下这些步骤获取打印机的 IP 地址，然后使用它从 Web 浏览器访问内嵌式 Web 服务器 (EWS)。

注： 

必须先将打印机连接到基于 IP 的网络，然后才能访问 EWS。

1. 获得打印机 IP 地址。

   从打印机控制面板上的主屏幕中，轻触“无线”图标 

    或“以太网”图标 ，以查看打印机的 IP 地址或主机名。
2. 打开内嵌式 Web 服务器。

   1. 在电脑上，打开 Web 浏览器，在地址栏中键入在打印机控制面板上显示的 IP 地址或主机名。

      浏览器地址栏中的 IP 地址示例

      按下计算机键盘上的 Enter 键。
   2. 注： 

      如果浏览器显示一条消息，指示访问该网站可能不安全，则选择继续浏览该网站的选项。访问此网站**不会**损害电脑。

      随后将打开 EWS。

### （可选）使用 PIN 访问打印机设置

内嵌式 Web 服务器 (EWS) 打开后，可能会提示您输入 PIN 以访问打印机设置。

注： 

只有管理员可更改出厂设置的 PIN（即默认 PIN）。

按以下这些步骤使用出厂默认 PIN 访问打印机设置：

1. 打开打印机的碳粉盒挡盖以获取默认 PIN。

   1. 按前挡盖释放按钮以打开碳粉盒挡盖。
   2. 找到碳粉盒挡盖内的标签以查看出厂默认凭据。

      出厂默认凭据包括“用户名”和“PIN”。

   碳粉盒挡盖内默认 PIN 的位置务必记下碳粉盒挡盖内标签上的 PIN。
2. 合上碳粉盒挡盖。
3. 打印一份打印机状态报告以确认是否更改了该 PIN 码。

   1. 在内嵌式 Web 服务器 (EWS) 中的用 PIN 登录屏幕上，单击位于提交和取消按钮下的打印报告获取 PIN。

      随后打印机将打印一份打印机状态报告。
   2. 在打印机状态报告页面上的**连接设置**部分中，找到**打印机 PIN**。
   3. 检查**打印机 PIN** 列出的是默认 PIN 码还是**设置了自定义用户密码**。

      注： 

      如果更改了默认 PIN 码，则打印机状态报告页面中的**打印机 PIN** 将列出**设置了自定义用户密码**。

      打印机状态报告：更改了默认 PIN 时的打印机 PIN

      在 EWS 中的用 PIN 登录屏幕上，输入 PIN。
4. * 如果未更改默认 PIN，请输入默认 PIN 码。

     注： 

     默认 PIN 码应与位于碳粉盒挡盖内侧的标签上的 PIN 或位于打印机状态报告上的**打印机 PIN** 完全一样。
   * 如果更改了默认 PIN，请在 PIN 文本框中输入新密码。

   用 PIN 登录单击提交。
5. 输入正确的 PIN 后，即可配置打印机设置。

   注： 

   如果输错 PIN 码三次，则您的 PIN 将被锁定。

   要在尝试三次失败后在 EWS 中输入正确的 PIN，请：关闭 EWS 浏览器标签页，打开新的浏览器标签页以访问 EWS，然后尝试输入正确的 PIN 码。

### 第 2 步：配置“扫描到网络文件夹”功能

按以下这些步骤在 EWS 中配置“扫描到网络文件夹”功能。

1. 在 EWS 主页上，单击设置选项卡。
2. 在左窗格中，依次单击控制面板自定义、快速设置。
3. 单击“添加”图标
4. 从类型下拉列表中，选择扫描到网络文件夹，输入对于快速设置要在控制面板上显示的名称，然后按屏幕上的说明添加网络文件夹的快速设置配置文件。完成后，单击下一步。
5. 按屏幕上的说明设置网络文件夹、身份验证要求以及扫描和文件配置。设置完成后，请单击应用。

   注：

   * 将以下格式用于网络路径：`\\server\folder`。

     “server”为该共享文件夹所在服务器的名称，“folder”为该共享文件夹的名称。

   提示：

   要验证配置，请单击应用并测试。

注： 

可为将来“扫描到网络文件夹快速设置”更改默认扫描和文件设置。在 EWS 中，单击扫描选项卡，从左窗格中单击扫描到网络文件夹，然后单击默认设置。

# ✅【使用指南】惠普LaserJet Pro MFP 如何设置默认复印设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-mo-ren-fu-yin-she-zhi/ta-p/1260417](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-mo-ren-fu-yin-she-zhi/ta-p/1260417)*

了解如何使用打印机控制面板设置默认复印设置。

可将复印设置的任意组合保存为用于每项复印作业的默认设置。还可以恢复出厂默认设置。

注： 

这些步骤因控制面板的类型而异。

## 具有白色背景的触摸屏控制面板

对于具有背景为白色的触摸屏控制面板的 LaserJet Pro MFP 型号，按照以下步骤操作。

1. 从打印机控制面板上的主屏幕中，轻触复印图标，然后根据控制面板执行以下操作：

   * 轻触设置。
   * 依次轻触文档、“设置”图标
   * ![Tsingddi_2-1698403869077.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98375i2959042140943B26/image-size/medium?v=v2&px=400 "Tsingddi_2-1698403869077.png")
   * ![Tsingddi_4-1698403889339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98377iD0D7A0624B6AF0C8/image-dimensions/105x74?v=v2 "Tsingddi_4-1698403889339.png")
2. 更改默认复印设置：

   * **要设置自定义默认复印设置**：

     1. 选择复印设置以符合您的偏好设置。
     2. 滚动至并轻触保存当前设置。

        这会将您的选择保存为新的默认设置。
   * **恢复出厂默认复印设置**：

     根据控制面板，滚动至还原默认值或还原出厂默认值并轻触它。

   ## 具有黑色背景的触摸屏控制面板

   对于具有背景为黑色的触摸屏控制面板的 LaserJet Pro MFP 型号，按照以下步骤操作。

   具有黑色背景的触摸屏

   ![Tsingddi_6-1698403936262.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98378i682462F2491B0B2E/image-size/medium?v=v2&px=400 "Tsingddi_6-1698403936262.png")![Tsingddi_7-1698403945354.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98379i50F5F8D2EC6F20C6/image-size/medium?v=v2&px=400 "Tsingddi_7-1698403945354.png")

   1. 从打印机控制面板的主屏幕中，轻触复印图标，然后轻触设置。
   2. 更改默认复印设置：

      * **要设置自定义默认复印设置：**

        1. 配置复印设置以符合您的偏好设置，然后滚动至并轻触设置为新的默认值。
        2. 轻触是。
      * **恢复出厂默认复印设置**

        1. 滚动至并轻触恢复默认值。
        2. 轻触 OK。

# ✅【技术分享】惠普 LaserJet Pro MFP 如何提高复印质量

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-LaserJet-Pro-MFP-ru-he-ti-gao-fu-yin-zhi-liang/ta-p/1260418](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-LaserJet-Pro-MFP-ru-he-ti-gao-fu-yin-zhi-liang/ta-p/1260418)*

错误的复印设置、电源问题或墨水及碳粉会造成复印件的褪色、模糊不清或与原件颜色不同。

注： 

请确保待复印原件的质量足够高。如果原件的分辨率较低或质量较差，请使用 HP 扫描软件将其扫描至计算机，对其进行编辑，以提高图像质量，然后打印所需份数。

按照指定顺序执行以下任务。执行每个任务后都使用打印机，查看问题是否得到解决。

### 更改复印设置，以提高打印质量

通过打印机控制面板调整颜色、对比度和增强功能，以提高复印质量。

注： 

许多没有控制面板菜单显示器的打印机都使用无法更改的默认复印设置。要提高打印速度或打印质量，或者更改复印件的尺寸，请使用惠普扫描软件扫描原稿、编辑设置，然后打印多份扫描文档或照片。

1. 在打印机控制面板上，触摸复印、复印文档或复印照片。
2. 触摸设置或齿轮图标 

   ，以打开复印作业选项。
3. 滚动以访问并更改以下复印设置。

   * 纸张类型：选择待复印的普通纸或照片纸类型。
   * 质量：选择可用的复印质量等级。
   * 更亮/更暗或对比度：如果原件褪色或太亮，将复印件调亮或调暗。
   * 优化或增强：选择您要复印的项目类型，以应用自动改进质量，例如锐化文本和图像边缘或改善照片褪色情况。
   * HP Copy Fix：让打印机自动提高复印质量并调整歪斜。
4. 选择保存当前的设置或设置为新的默认设置，为未来复印作业保留该设置。

### 重置打印机

重置打印机，以从打印机错误或故障中恢复。

1. 如果您的打印机使用的是可充电电池，请将其取出。
2. **启动打印机后**，从打印机上拔下电源线。
3. 拔下电源插座上的电源线。
4. 等待 60 秒。
5. 重新将电源线插入到墙上插座以及连接到打印机。

   注： 

   HP 建议将打印机电源线直接插入到墙上插座。
6. 启动打印机，完成重置。

### 检查扫描仪头的功能

如果您使用的是平板扫描仪，请在扫描过程中观察扫描仪头，查看它是否正常工作。

1. 取下扫描仪玻璃板上的所有文件或照片。
2. 稍微抬起扫描仪盖板，然后按复印按钮或图标。
3. 查看扫描仪。扫描仪头应亮起并在玻璃板的整个长度移动。

   如果扫描仪指示灯没有亮起或移动，[联系 HP 客户支持](https://support.hp.com/contact-hp) 请送修打印机。

### 排除打印质量问题

在“HP 客户支持”上根据打印机型号查找改善打印质量的步骤。

转至 [HP 客户支持](https://support.hp.com/)，然后在搜索栏中输入您的打印机型号。浏览您的打印机支持页面，找到打印质量文档。

# ✅【技术分享】惠普LaserJet Pro MFP 如何更改纸张尺寸和纸张类型设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-geng-gai-zhi-zhang-chi-cun-he-zhi-zhang-lei-xing-she-zhi/ta-p/1260419](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-geng-gai-zhi-zhang-chi-cun-he-zhi-zhang-lei-xing-she-zhi/ta-p/1260419)*

重新放入纸张，以便打印机检测到纸张尺寸，然后确保复印尺寸设置正确无误。

### 重新放入纸张

确保已将纸张正确地放入打印机。

1. 从进纸盒中取出纸叠。
2. 重新放入纸张，确保纸张宽度导板轻轻贴靠纸叠边缘。
3. 如果打印机控制面板上显示一条用于确认纸张类型和尺寸的消息，若尺寸正确，请触摸确定，否则，请触摸更改或修改，更改纸张类型和尺寸。

### 更改复印尺寸设置

通过打印机控制面板菜单调整复印设置和纸张尺寸，以放大或缩小复印尺寸。

注： 

许多没有控制面板菜单显示器的打印机都使用无法更改的默认复印设置。要提高打印速度或打印质量，或者更改复印件的尺寸，请使用惠普扫描软件扫描原稿、编辑设置，然后打印多份扫描文档或照片。

1. 在打印机控制面板上，触摸复印、复印文档或复印照片，然后选择适合复印作业的任何可用的基本设置。
2. 触摸设置或齿轮图标 

   ，以打开复印作业选项。
3. 滚动以访问并更改以下复印设置。

   * 调整尺寸或尺寸：更改复印件的大小。更改尺寸选项包括多个预设：在原件尺寸的 25% - 50% 之间自定义尺寸、调整到页面大小及实际尺寸设置，以进行无边距复印。
   * 纸张尺寸：选择待复印的普通纸或照片纸尺寸，或选择自动，以便让打印机自动检测放入纸盒的纸张。
   * 纸张类型：选择待复印的普通纸或照片纸类型。
   * 纸盒选择：选择已放入待复印纸张的进纸盒。
4. 选择保存当前的设置或设置为新的默认设置，为未来复印作业保留该设置。

# ✅【使用指南】惠普LaserJet Pro MFP 如何放入要进行复印的原件

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-fang-ru-yao-jin-xing-fu-yin-de-yuan-jian/ta-p/1260422](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-fang-ru-yao-jin-xing-fu-yin-de-yuan-jian/ta-p/1260422)*

在开启打印机的情况下，将原件放在扫描仪玻璃板上或文档进纸器中。

* **扫描仪玻璃板**：提起扫描仪盖板，根据打印机上的参考线将原件打印面朝下放置到玻璃板上，然后合上扫描仪盖板。

  ![Tsingddi_0-1698404317721.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98380i7A3132E0BC40EB7E/image-size/medium?v=v2&px=400 "Tsingddi_0-1698404317721.png")

  **自动文档进纸器 (ADF)**：根据纸盒上的参考线，放入单页或多页文档。对于大多数机型，文档的打印面朝上，上边缘在前。调整纸张宽度导板，使其轻轻靠着纸张边缘。

  警告： 

  ADF 机制可能会损坏照片。要复印照片，请使用其他方法，例如扫描仪玻璃板或移动设备相机与 HP Smart 应用程序。

  ![Tsingddi_1-1698404337233.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98381i6E0B94F1293F5F75/image-size/medium?v=v2&px=400 "Tsingddi_1-1698404337233.png")

  **文档进纸器**：沿打印机上的参考线放入原件。对于大多数打印机，放入项目时打印面朝上，但移动打印机在放入项目时打印面朝下。为防止出现卡纸和复印质量问题，请勿复印太厚或太硬（压弯时没有压痕）的项目。

# ✅【使用指南】如何在不带控制面板菜单的惠普打印机上进行复印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-zai-bu-dai-kong-zhi-mian-ban-cai-dan-de-hui-pu-da-yin-ji-shang-jin-xing-fu-yin/ta-p/1260427](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-ru-he-zai-bu-dai-kong-zhi-mian-ban-cai-dan-de-hui-pu-da-yin-ji-shang-jin-xing-fu-yin/ta-p/1260427)*

配备基本控制面板的打印机（无触摸屏或文本菜单显示屏）支持基本的复印功能，如份数或彩色或黑白复印。

1. 确保将纸张装入主纸盘中，然后开启打印机。
2. 将原件装入扫描仪。

   * 扫描仪玻璃板：提起扫描仪盖板，根据打印机上的参考线将原件打印面朝下放置到玻璃板上，然后合上扫描仪盖板。

     ![Tsingddi_0-1698404477165.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98382iA0104F0EA300D8BC/image-size/medium?v=v2&px=400 "Tsingddi_0-1698404477165.png")

     自动文档进纸器 (ADF)：根据纸盘上的参考线，装入单页或多页文档。对于大多数型号，装入文档时打印面朝上，上边缘在前。调整纸张宽度导板，使其轻轻紧贴纸张边缘。

     警告： 

     ADF 装置可能会损坏照片。要复印或扫描照片，请使用其他方法，如使用扫描仪玻璃板或安装了 HP Smart 应用程序的移动设备摄像头。

     ![Tsingddi_1-1698404495384.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98383i6E0ABD2FED1A5C98/image-size/medium?v=v2&px=400 "Tsingddi_1-1698404495384.png")
     1. 设置并开始复印作业。

        + **喷墨打印机**：按开始复印彩色或开始复印黑白按钮，开始复印作业。如果您需要复印多份，请快速按下该按钮，复印所需份数。最后一次按下此按钮后开始启动复印作业。

          示例：“开始复印彩色”按钮

          ![Tsingddi_8-1698404530201.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98384i45C1BB8CD7BCEDF7/image-size/medium?v=v2&px=400 "Tsingddi_8-1698404530201.png")

          示例：“开始复印黑白”按钮

          ![Tsingddi_9-1698404546999.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98385iB0AA81F890A6976D/image-size/medium?v=v2&px=400 "Tsingddi_9-1698404546999.png")
        + **激光打印机**：按份数按钮 ，设置按钮 ， 或复印设置/菜单按钮 ，选择所需份数，然后按开始复印按钮 ，开始复印作业。

     如果无法接受使用打印机基本复印设置得到的复印质量，请使用 HP 扫描软件（HP Smart 应用程序）将原件扫描至计算机，然后使用编辑工具提高原件质量。随后，您可以打印多份扫描文件。

# ✅【使用指南】惠普打印机如何进行双面复印（附带控制面板菜单的打印机）

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-ji-ru-he-jin-xing-shuang-mian-fu-yin-fu-dai-kong-zhi-mian-ban-cai-dan-de-da-yin-ji/ta-p/1260430](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-ji-ru-he-jin-xing-shuang-mian-fu-yin-fu-dai-kong-zhi-mian-ban-cai-dan-de-da-yin-ji/ta-p/1260430)*

通过平板扫描仪玻璃板或自动文档进纸器 (ADF) 进行双面复印。打印机会提示您翻转页面。

注： 

如果您的打印机不支持双面复印，则您可以手动复印两面。复印第一面，然后将其放入纸盒。测试另一面的复印效果，确认要先放入复印纸的哪个边以及哪一面朝上。

1. 将原件装入扫描仪。

   * 扫描仪玻璃板：提起扫描仪盖板，根据打印机上的参考线将原件打印面朝下放置到玻璃板上，然后合上扫描仪盖板。

     ![Tsingddi_0-1698404681649.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98386i785DC7BA9EE644B3/image-size/medium?v=v2&px=400 "Tsingddi_0-1698404681649.png")

     自动文档进纸器 (ADF)：根据纸盘上的参考线，装入单页或多页文档。对于大多数型号，装入文档时打印面朝上，上边缘在前。调整纸张宽度导板，使其轻轻紧贴纸张边缘。

     警告： 

     ADF 装置可能会损坏照片。要复印或扫描照片，请使用其他方法，如使用扫描仪玻璃板或安装了 HP Smart 应用程序的移动设备摄像头。

     ![Tsingddi_1-1698404705773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98387i377BCF888D25B0B8/image-size/medium?v=v2&px=400 "Tsingddi_1-1698404705773.png")
     1. 在打印机控制面板上，触摸复印或复印文档。
     2. 触摸设置或齿轮图标 ，查看更多复印设置。
     3. 打开双面复印菜单，然后启用该功能。

        + 触摸启动或选择设置名称旁的复选框。
        + 触摸菜单以显示双面复印选项列表。
     4. 开始复印作业。如果出现提示，请放入第二面或将文档翻面。

# ✅【使用指南】惠普LaserJet Pro MFP 如何设置边到边复印？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-bian-dao-bian-fu-yin/ta-p/1260431](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-she-zhi-bian-dao-bian-fu-yin/ta-p/1260431)*

本产品不能进行完整的边到边打印。页面周围有 4 毫米（1/6 英寸）的不可打印页边。

### 有关打印或扫描边缘经过裁剪的文档的注意事项

当打印或扫描经过裁剪的文档时，请注意以下事项：

* 如果原件尺寸小于输出尺寸，请移动原件，使其与扫描仪图标指示的边角相距 4 厘米（1/6 英寸）。在此位置重新进行复印或扫描。
* 当原件尺寸是您想要的输出复印件尺寸时，请使用缩小/放大功能减小图像尺寸，以使复印件不被裁剪。

# ✅【技术分享】惠普LaserJet Pro MFP 如何清洁文档进纸器中的拾纸轮和分纸垫

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-qing-jie-wen-dang-jin-zhi-qi-zhong-de-shi-zhi-lun-he-fen-zhi-dian/ta-p/1260435](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-qing-jie-wen-dang-jin-zhi-qi-zhong-de-shi-zhi-lun-he-fen-zhi-dian/ta-p/1260435)*

如果文档进纸器遇到纸张处理问题，例如卡纸或多页进纸，请清洁文档进纸器的拾纸轮和分隔垫。

1. 打开文档进纸器盖板。

   发送通知打开文档进纸器盖板

   ![Tsingddi_0-1698404903972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98388i1AFAED50045055E4/image-size/medium?v=v2&px=400 "Tsingddi_0-1698404903972.png")

   2，使用蘸水的无绒布擦拭拾纸轮和分隔垫，以消除灰尘。

   警告： 

   对于打印机的任何部分，均不可使用研磨剂、丙酮、苯、氨、酒精或四氯化碳；这样会损坏打印机。请勿将液体直接倒在玻璃板或压板上。这些液体可能会渗入打印机并造成损坏。

   文档进纸器中的拾纸轮和分隔垫位置

   ![Tsingddi_1-1698404921379.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98389i3EBE81A68BE60FA1/image-size/medium?v=v2&px=400 "Tsingddi_1-1698404921379.png")

   3，合上文档进纸器盖板。

   合上文档进纸器盖板

   ![Tsingddi_2-1698404947021.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98390i490AD658837A232A/image-size/medium?v=v2&px=400 "Tsingddi_2-1698404947021.png")

# ✅【技术分享】惠普LaserJet Pro MFP 如何在电脑上检查扫描仪的分辨率和颜色设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-zai-dian-nao-shang-jian-cha-sao-miao-yi-de-fen-bian-lu-he-yan-se-she-zhi/ta-p/1260438](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-ru-he-zai-dian-nao-shang-jian-cha-sao-miao-yi-de-fen-bian-lu-he-yan-se-she-zhi/ta-p/1260438)*

如果您正在打印扫描图像，且未获得预期质量，则可能在扫描仪软件中选择了不符合您需要的分辨率或颜色设置。

分辨率和颜色会影响扫描图像的以下特性：

* 图像清晰度
* 纹理梯度（光滑或粗糙）
* 扫描时间
* 文件大小

扫描分辨率以每英寸像素 (ppi) 计算。

注： 

扫描 ppi 级别与打印 dpi（每英寸点数）级别不可互换。

彩色、灰度级和黑白将定义可能的颜色数。扫描仪硬件分辨率最大可调整到 1200 ppi。

分辨率和颜色规则表列出了符合扫描需要所能遵循的简单提示。

注： 

调高分辨率和颜色的值后创建的文件体积较大，会占用磁盘空间，并会拖慢扫描处理速度。设置分辨率和颜色前，请先确定扫描图像的用途。

### 分辨率和颜色规则

下表介绍了适用于各种扫描作业类型的推荐分辨率和颜色设置。

注： 

默认分辨率为 200 ppi。

![Tsingddi_0-1698405103820.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98391iC3D4039314576F48/image-size/medium?v=v2&px=400 "Tsingddi_0-1698405103820.png")

### 颜色设置

扫描时您可将颜色值设置为以下设置。

![Tsingddi_1-1698405132401.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98392i6CF791604D1F4B06/image-size/medium?v=v2&px=400 "Tsingddi_1-1698405132401.png")

# ✅【使用指南】惠普LaserJet Pro MFP打印机如何检查扫描仪玻璃板上是否有灰尘和污渍

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-da-yin-ji-ru-he-jian-cha-sao-miao-yi-bo-li-ban-shang-shi-fou-you-hui-chen-he-wu-zi/ta-p/1260439](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-da-yin-ji-ru-he-jian-cha-sao-miao-yi-bo-li-ban-shang-shi-fou-you-hui-chen-he-wu-zi/ta-p/1260439)*

随着时间的推移，碎屑颗粒可能会聚集到扫描仪玻璃板和白色塑料衬底上，这可能会影响性能。按以下过程清洁扫描仪。

1. 按“电源”按钮以关闭打印机，然后从电源插座拔下电源线。
2. 打开扫描仪盖板。
3. 使用蘸有无腐蚀性玻璃清洁剂的软布或海绵清洁扫描仪玻璃板、文档进纸器条带及白色塑料衬底（扫描仪盖板下方）。

   警告： 

   对于打印机的任何部分，均不可使用研磨剂、丙酮、苯、氨、酒精或四氯化碳；这样会损坏打印机。请勿将液体直接倒在玻璃板或压板上。这些液体可能会渗入打印机并造成损坏。
4. 用软皮或纤维海绵擦干玻璃板和白色塑料部分以免出现污迹。
5. 将电源线连接至电源插座，然后按“电源”按钮打开打印机电源。

# ✅【使用指南】惠普LaserJet Pro MFP 如何发送传真

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-fa-song-chuan-zhen/ta-p/1260440](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-ru-he-fa-song-chuan-zhen/ta-p/1260440)*

使用本文档中的信息，从打印机或第三方软件程序发送传真。了解如何使用快速拨号和群组拨号条目。

单击下面的标题可展开各个部分并查看说明。

## 通过打印机控制面板发送传真

请按照下面的说明使用打印机控制面板发送传真。

1. 装入文档：

   * 如果您在扫描仪玻璃板上装入原稿，请将其面朝下放在玻璃板上，与左后角对齐。
   * 如果您将多页文稿装入文档进纸器中，请将其面朝上装入，然后调整纸张导板，使其紧贴纸叠。

   注： 

   如果文档同时位于文档进纸器和扫描仪玻璃板，打印机将处理文档进纸器中的文档，而不是扫描仪玻璃板上的文档。
2. 在打印机控制面板上，轻触传真图标。
3. 要输入传真号码，请执行以下操作之一：

   * 轻触输入传真号码字段，然后使用小键盘输入传真号码。要发送到多个传真号码，请在输入每个传真号码后轻触暂停按钮。输入完所有传真号码后，轻触完成按钮。
   * 轻触输入传真号码字段旁边的地址簿图标以打开地址簿。

     轻触传真要发送到的每个联系人，在完成后轻触添加。

     注： 

     添加按钮将显示您正在添加的联系人的个数。
4. 检查传真号是否正确，然后轻触确认。
5. 轻触发送以发送传真。

   注： 

   如果您是从扫描仪玻璃板发送传真，并且您的文档包含多个页面，请遵照控制面板提示来确认和装入其他页面。

   ## 从软件发送传真 (Windows)

   在 Windows 中使用 HP 通用传真驱动程序传真文档。仅在打印机软件安装程序中包含 HP 通用传真驱动程序时，此选项才可用。

   发送传真的步骤根据规格的不同而异。以下是最典型的步骤。

   1. 从软件程序中，选择打印选项。
   2. 从打印机列表中选择 HP 通用传真驱动程序，然后单击打印。

      “HP 传真查找器”对话框将打开。
   3. 在 HP 传真查找器对话框中，选择要使用的 HP 打印机。

      对话框包括多个选项，例如从最近用过的打印机列表中选择打印机、按 IP 地址查找打印机、搜索网络打印机或选择本地设备。
   4. 选择打印机后，单击传真。

      “发送传真”对话框将打开。
   5. 在收件人字段中输入一个或多个收件人的传真号码，然后单击添加。

      注： 

      要调整传真设置，请单击设置按钮。
   6. 准备好发送传真后，单击发送传真。

   ## 使用 HP Send Fax 软件发送传真

   如果您有硬拷贝传真，但想要添加数字封面或扫描其它页面，请使用 HP Send Fax 软件。

   注： 

   仅在打印机软件安装程序中包含 HP 通用传真驱动程序（适用于 Windows）时，此选项才可用。

   1. 装入文档：

      * 如果您在扫描仪玻璃板上装入原稿，请将其面朝下放在玻璃板上，与左后角对齐。
      * 如果您将多页文稿装入文档进纸器中，请将其面朝上装入，然后调整纸张导板，使其紧贴纸叠。
   2. 在计算机上，单击 Windows 图标打开“开始”菜单，导航到 HP 文件夹并单击，然后单击 HP 发送传真。

      “HP 传真查找器”对话框将打开。
   3. 在 HP 传真查找器对话框中，选择要使用的 HP 打印机。

      对话框包括多个选项，例如从最近用过的打印机列表中选择打印机、按 IP 地址查找打印机、搜索网络打印机或选择本地设备。
   4. 选择打印机后，单击传真。

      “发送传真”对话框将打开。
   5. 在收件人字段中输入一个或多个收件人的传真号码，然后单击添加。

      注： 

      要调整传真设置，请单击设置按钮。
   6. 单击添加扫描，然后按照屏幕上的提示从玻璃板或文档进纸器扫描页面。
   7. 如果需要，单击添加封面，根据需要填写字段，单击保存，然后单击 完成。
   8. 准备好发送传真后，单击发送传真。

# ✅【技术分享】惠普LaserJet Pro MFP M427 ,M429,4104打印机如何清除出纸槽...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-M427-M429-4104da-yin-ji-ru-he-qing-chu-chu-zhi-cao-zhong-de-ka-zhi/ta-p/1260449](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puLaserJet-Pro-MFP-M427-M429-4104da-yin-ji-ru-he-qing-chu-chu-zhi-cao-zhong-de-ka-zhi/ta-p/1260449)*

## 清除出纸槽中的卡纸

使用以下步骤检查出纸槽中的所有可能卡纸之处是否有纸张。发生卡塞后，控制面板将显示帮助清除卡塞的动画。

1. 如果看见出纸槽中有纸张，请抓住纸张前缘将其取出。

   ****图片 : 取出卡纸****![Tsingddi_1-1698405644183.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98394iEA91B6A598215C11/image-size/medium?v=v2&px=400 "Tsingddi_1-1698405644183.png")
2. 抬起扫描仪组合件。

   ****图片 : 打开扫描仪组合件****![Tsingddi_2-1698405656668.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98395iA418775C80B3EE00/image-size/medium?v=v2&px=400 "Tsingddi_2-1698405656668.png")
3. 取出所有卡纸。

   ****图片 : 取出卡纸****![Tsingddi_3-1698405665048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98396i228CB8E6A522C7F8/image-size/medium?v=v2&px=400 "Tsingddi_3-1698405665048.png")
4. 合上扫描仪组合件。

   ****图片 : 合上扫描仪组件****![Tsingddi_4-1698405673859.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98397i74B9CA825DDDF332/image-size/medium?v=v2&px=400 "Tsingddi_4-1698405673859.png")
5. 打开后挡盖。

   ****图片 : 打开后挡盖****![Tsingddi_5-1698405689244.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98398i054D4E78C77F3C6F/image-size/medium?v=v2&px=400 "Tsingddi_5-1698405689244.png")
6. 取出后挡盖区域的任何卡纸。

   ****图片 : 取出卡纸****![Tsingddi_6-1698405701569.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98399i7D0AB76CCEF37DE8/image-size/medium?v=v2&px=400 "Tsingddi_6-1698405701569.png")
7. 合上后挡盖。

   ****图片 : 合上后挡盖****![Tsingddi_7-1698405711696.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98400i96E019E688E9A867/image-size/medium?v=v2&px=400 "Tsingddi_7-1698405711696.png")

# ✅【解决方案】惠普LaserJet Pro 打印机如何解决单色打印质量问题

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-hui-puLaserJet-Pro-da-yin-ji-ru-he-jie-jue-dan-se-da-yin-zhi-liang-wen-ti/ta-p/1260451](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-hui-puLaserJet-Pro-da-yin-ji-ru-he-jie-jue-dan-se-da-yin-zhi-liang-wen-ti/ta-p/1260451)*

使用以下信息解决**单色**（黑白）HP LaserJet Pro 打印机上的打印质量和图像质量问题。

故障排除步骤可帮助解决以下缺陷：

* 空白页面
* 黑色页面
* 卷曲纸张
* 深色或浅色条带
* 深色或浅色条纹
* 打印件不清晰
* 灰色背景或深色打印件
* 打印过浅
* 松散的碳粉
* 碳粉过少
* 有散开的点状碳粉
* 图像偏斜
* 墨迹污痕
* 有条纹

## 打印质量故障排除

要解决打印质量问题，请按顺序执行以下步骤。

1. 更新打印机固件
2. 使用不同软件程序打印
3. 检查打印作业的纸张类型设置
4. 检查碳粉盒状态
5. 打印清洁页
6. 直观地检查碳粉盒
7. 检查纸张和打印环境
8. 设置个别纸盘的对齐情况
9. 尝试不同的打印驱动程序
10. 检查经济模式设置
11. 调整打印浓度

# ✅【使用指南】惠普LaserJet Pro 打印机怎样检查纸张和打印环境

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-da-yin-ji-zen-yang-jian-cha-zhi-zhang-he-da-yin-huan-jing/ta-p/1260452](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-da-yin-ji-zen-yang-jian-cha-zhi-zhang-he-da-yin-huan-jing/ta-p/1260452)*

照以下步骤操作，确保使用的纸张符合 HP 规格，以及打印机位于适当的打印环境中。

#### 第 1 步：使用符合 HP 规格的纸张

某些打印质量问题是因使用不符合 HP 规格的纸张而引起的。

* 始终使用此打印机支持的纸张类型和重量。
* 确保纸张质量优良，无划损、缺口、破损、污点、浮粒、灰尘、折皱、脱墨、订书钉和卷曲边。
* 使用以前未打印过的纸张。
* 使用不包含金属材料的纸张，如闪光剂。
* 使用激光打印机专用纸张。**不要**使用专用于喷墨打印机的纸张。
* 不要使用粗糙的纸张。一般而言，使用的纸张越光滑，打印质量就越好。

#### 第 2 步：检查环境

环境可直接影响打印质量，同时是造成打印质量或送纸问题的常见原因。

尝试采用以下解决方案：

* 从有过堂风的位置（如打开的窗户或门或空调通风口）移走打印机。
* 确保打印机所处的温度或湿度未超出产品规格。
* 请勿将打印机置于橱柜等密闭空间中。
* 请将打印机放在稳固的水平面上。
* 移走任何阻挡打印机通风口的物体。打印机需要在包括顶部的各个侧面都保持良好通风。
* 防止打印机接触粉尘、灰尘、蒸气、油脂或其他可能残留在打印机内部的物质。

# ✅【解决方案】如何解决惠普LaserJet Pro MFP  4104 打印机升级固件之后报错 DD0...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-puLaserJet-Pro-MFP-4104-da-yin-ji-sheng-ji-gu-jian-zhi-hou-bao-cuo-DD000F58/ta-p/1260175](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-puLaserJet-Pro-MFP-4104-da-yin-ji-sheng-ji-gu-jian-zhi-hou-bao-cuo-DD000F58/ta-p/1260175)*

**故障描述**

HP 4104打印机从2226版本固件升级之后报错 DD000F58。

通过打印机的复位无法解决这个问题。

**解决办法**

这个报错是升级固件之后产生的报错，需要联系HP，请HP上门工程师上门升级底层的固件以解决此问题。

# ✅【解决方案】如何解决惠普打印机报错 0xC9C60006问题（LaserJet Pro MFP 41...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-pu-da-yin-ji-bao-cuo-0xC9C60006wen-ti-LaserJet-Pro-MFP-4101-4104/ta-p/1260167](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-pu-da-yin-ji-bao-cuo-0xC9C60006wen-ti-LaserJet-Pro-MFP-4101-4104/ta-p/1260167)*

**问题描述**

打印机在45分钟之内开关机次数大于9次，出现此提示信息的原因是打印机的内部自我保护机制。

**解决办法**

不需要更换任何零件，将打印机关机，并拔掉电源线。

等待45分钟以上，然后再插入打印机的电源线开机测试。

# ✅【使用指南】惠普LaserJet Pro MFP 4104 如何使用双面复印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-4104-ru-he-shi-yong-shuang-mian-fu-yin/ta-p/1260208](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-MFP-4104-ru-he-shi-yong-shuang-mian-fu-yin/ta-p/1260208)*

HP LaserJet Pro MFP 4104 如何使用双面复印

1，打开打印机。

2，选择面板上的复印按钮。

![Tsingddi_0-1698305604234.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98310i318D81DDE6359551/image-dimensions/326x253?v=v2 "Tsingddi_0-1698305604234.png")

3，选择文档。

![Tsingddi_1-1698305620352.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98311i242DF041E37808A9/image-dimensions/329x241?v=v2 "Tsingddi_1-1698305620352.png")

4，选择双面设置。

![Tsingddi_2-1698305633816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98312iC1B3E039260F1E09/image-dimensions/330x269?v=v2 "Tsingddi_2-1698305633816.png")

5，根据需要选择双面复印选项。

 ![Tsingddi_3-1698305644572.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98313iCC575EC01F9DEE38/image-dimensions/329x257?v=v2 "Tsingddi_3-1698305644572.png")

HP LaserJet Pro MFP 4104仅支持以下几种尺寸的双面打印Letter/ Legal/ Oficio (8.5 x 13)/ A4。

# ✅【技术分享】使用安卓手机连接惠普打印机（HP LaserJet Pro MFP 4104）无法打印P...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-shi-yong-an-zhuo-shou-ji-lian-jie-hui-pu-da-yin-ji-HP-LaserJet-Pro-MFP-4104-wu-fa-da-yinPDF-wen-jian-zen-me-ban/ta-p/1260201](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-shi-yong-an-zhuo-shou-ji-lian-jie-hui-pu-da-yin-ji-HP-LaserJet-Pro-MFP-4104-wu-fa-da-yinPDF-wen-jian-zen-me-ban/ta-p/1260201)*

**故障描述**

HP LaserJet Pro MFP 4104安卓手机连接打印机无法打印PDF文件，有的PDF文件可以打印。

**解决办法**

1，通过手机在线商店下载惠普打印服务插件。

2，打开惠普打印服务插件应用，点击设置--高级设置--Android打印渲染--启用

参考下图设置方法

![Tsingddi_0-1698304879417.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98308i40205215CF26BD62/image-size/medium?v=v2&px=400 "Tsingddi_0-1698304879417.png")![Tsingddi_1-1698304883897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98309iF067BCFDCEFF7CA2/image-size/medium?v=v2&px=400 "Tsingddi_1-1698304883897.png")

# ✅【使用指南】安卓手机无线直连惠普打印机LaserJet Pro MFP 4104 进行打印如何操作？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-an-zhuo-shou-ji-wu-xian-zhi-lian-hui-pu-da-yin-jiLaserJet-Pro-MFP-4104-jin-xing-da-yin-ru-he-cao-zuo/ta-p/1260194](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-an-zhuo-shou-ji-wu-xian-zhi-lian-hui-pu-da-yin-jiLaserJet-Pro-MFP-4104-jin-xing-da-yin-ru-he-cao-zuo/ta-p/1260194)*

HP LaserJet Pro MFP 4104带有无线功能型号的打印机，可以支持通过手机直接连接打印机进行打印，而不通过路由器或者USB线路等连接方式。

下面的方法是使用安卓手机使用无线直接连接打印。

1，首先需要手机下载HP 打印服务插件。

2，打开打印机，参考下图中的两个图片，选择无线直接连接的选项，参考打印机屏幕上的无线热点名称及密码。

3，手机打开无线功能，选择打印机的无线热点，输入密码。

4，打开需要打印的文件，选择发送--惠普打印服务插件，选择打印机型号，点击打印。

![Tsingddi_0-1698303150545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98305i044F107B17D24F8B/image-size/medium?v=v2&px=400 "Tsingddi_0-1698303150545.png")![Tsingddi_1-1698303208312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/98306iA3B6F025BACE6D56/image-dimensions/359x285?v=v2 "Tsingddi_1-1698303208312.png")

# ✅【技术分享】惠普Smart Tank 588打印机 如何使用苹果手机实现微信云打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puSmart-Tank-588da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1223036](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-puSmart-Tank-588da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1223036)*

Smart Tank 588 如何使用苹果手机实现微信云打印

本文以Smart Tank 588机型为例，适用于Smart Tank 582/583/585/588/589系列型号

**操作方法：**

**第一部分：苹果手机设置无线方法**

步骤一：将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1679480919461.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88708i111DB64588CE0322/image-size/medium?v=v2&px=400 "_0-1679480919461.png")![_1-1679480919474.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88709i5B42E23B45F6092E/image-size/medium?v=v2&px=400 "_1-1679480919474.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_2-1679480919494.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88710i81DDF6740FB413CC/image-size/medium?v=v2&px=400 "_2-1679480919494.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后点击【全部接受】，点击【继续】，点击【允许】

![_3-1679480919507.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88713iE2A20C07FF96FB3B/image-size/medium?v=v2&px=400 "_3-1679480919507.png")![_4-1679480919512.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88711iF72EFBA652101A9D/image-size/medium?v=v2&px=400 "_4-1679480919512.png")![_5-1679480919533.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88712iE24AE7A2E6CBA992/image-size/medium?v=v2&px=400 "_5-1679480919533.png")

2 提示登录界面可点击【暂时跳过】进入App主界面，这里请选择【设置新打印机】，提示连接本地网络设备点击【好】

**注意：**无需登录也可正常使用HP Smart功能

![_6-1679480919554.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88716iCE05EEFA3E7A3651/image-size/medium?v=v2&px=400 "_6-1679480919554.png")![_7-1679480919558.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88714i6236A80C692F5879/image-size/medium?v=v2&px=400 "_7-1679480919558.png")

3 点击【开始】，点击【Wi-Fi】，点击【继续】

![_8-1679480919565.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88715i01B2AFECCCBFA341/image-size/medium?v=v2&px=400 "_8-1679480919565.png")![_9-1679480919569.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88717i4967C13321039151/image-size/medium?v=v2&px=400 "_9-1679480919569.png")

4 点击【继续】，显示“HP Smart”想要使用蓝牙，点击【好】

![_10-1679480919579.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88718iB3B0C897666516EE/image-size/medium?v=v2&px=400 "_10-1679480919579.png")![_11-1679480919588.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88719iC7C4BB7E45ECB194/image-size/medium?v=v2&px=400 "_11-1679480919588.png")

5 点击搜索到的【Smart Tank 580-590 series】打印机信号，以设置此打印机

![_12-1679480919591.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88720iBF1D99C759CDD3B9/image-size/medium?v=v2&px=400 "_12-1679480919591.png")

6 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持单一2.4G网络，如果您的Wi-Fi是5G或双频合一信号，需要更改后再进行连接

![_13-1679480919595.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88721i80FC31791DA3A635/image-size/medium?v=v2&px=400 "_13-1679480919595.png")![_14-1679480919602.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88722i3B2BB7FB8191C9A2/image-size/medium?v=v2&px=400 "_14-1679480919602.png")![_15-1679480919606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88723i4453ACD39EE64369/image-size/medium?v=v2&px=400 "_15-1679480919606.png")

7 按照提示按下打印机上闪烁的【信息】按钮，等待配置完成，提示打印机已连接到Wi-Fi，点击【继续】

![_16-1679480919612.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88725i3E22992525B9E1A3/image-size/medium?v=v2&px=400 "_16-1679480919612.png")![_17-1679480919618.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88724i8346E95E2436D7CF/image-size/medium?v=v2&px=400 "_17-1679480919618.png")![_18-1679480919622.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88726i56690D0D217EC2D4/image-size/medium?v=v2&px=400 "_18-1679480919622.png")

8 互连打印服务点击【全部接受】，在选择国家或地区页面找到【中国】，点击【继续】

![_19-1679480919637.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88728iFFFDED7FF1276656/image-size/medium?v=v2&px=400 "_19-1679480919637.png")![_20-1679480919642.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88727i7F3293C0EEFEB0A0/image-size/medium?v=v2&px=400 "_20-1679480919642.png")

9 提示登录页面，点击【暂时跳过】，打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

注意：无需登录也可正常使用HP Smart功能

![_21-1679480919651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88731i1066E618425CEBC5/image-size/medium?v=v2&px=400 "_21-1679480919651.png")![_22-1679480919656.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88729i0AA92092022FC4D1/image-size/medium?v=v2&px=400 "_22-1679480919656.png")

10 设置完成页面可点击【跳过打印页面】，从其他设备打印页面可点击【跳过此步骤】，如您需要使用其他设备打印点击【是】

![_23-1679480919661.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88730i18F721413685B818/image-size/medium?v=v2&px=400 "_23-1679480919661.png")![_24-1679480919667.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88733iBD6008C32817B234/image-size/medium?v=v2&px=400 "_24-1679480919667.png")![_25-1679480919675.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88734iBBA9E57D8616024A/image-size/medium?v=v2&px=400 "_25-1679480919675.png")

11 最后点击【全部完成】跳转App主页面，显示打印机状态为【准备就绪】，至此无线配置完成

![_26-1679480919679.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88732i89628A521A35702F/image-size/medium?v=v2&px=400 "_26-1679480919679.png")![_27-1679480919691.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88735i2B310B6D16335CB0/image-size/medium?v=v2&px=400 "_27-1679480919691.png")

**第二部分： 打印二维码欢迎页**

1 按一下打印机面板上的【信息】键，打印出信息页，查看打印机IP地址

![_28-1679480919705.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88736iB67C5A97F81CB07A/image-size/medium?v=v2&px=400 "_28-1679480919705.png")![_29-1679480919725.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88737i25E7EB62DF75F7AC/image-size/medium?v=v2&px=400 "_29-1679480919725.png")

2 苹果手机中打开任意网页浏览器，网址栏中输入打印机IP地址，进入打印机EWS网页，出现非私人连接提示，点击【显示详细信息】，点击【访问此网站】

![_30-1679480919731.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88738i9CC5070E680119DF/image-size/medium?v=v2&px=400 "_30-1679480919731.png")![_31-1679480919741.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88739iF207459B4CAFB2DB/image-size/medium?v=v2&px=400 "_31-1679480919741.png")![_32-1679480919755.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88740i026D2FB6D436B56C/image-size/medium?v=v2&px=400 "_32-1679480919755.png")

3 点击【访问网站】，点击【Web服务设置】，此时应看到列表内四个选项，如果只有三个，请点击【设置】将Web服务开启，开启后可以点击【汇总】查看Web服务状态，需要三个连接都是已连接状态

![_33-1679480919768.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88743iAFC55D57E03971BC/image-size/medium?v=v2&px=400 "_33-1679480919768.png")![_34-1679480919774.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88741i101E8C0CECA97D57/image-size/medium?v=v2&px=400 "_34-1679480919774.png")![_35-1679480919783.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88742iC47BF3341B2854F8/image-size/medium?v=v2&px=400 "_35-1679480919783.png")

4 在Web服务设置中点击【打印信息页】，提示输入PIN码，可在机器检修门内侧贴纸上查看或点击打印报告查看PIN码并输入，点击【打印信息页】按钮等待打印完成

![_36-1679480919791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88744i0848653DFB5B99CC/image-size/medium?v=v2&px=400 "_36-1679480919791.png")![_37-1679480919797.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88745i0C9D9A30D1070B62/image-size/medium?v=v2&px=400 "_37-1679480919797.png")![_38-1679480919805.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88746i71ACD631EA345733/image-size/medium?v=v2&px=400 "_38-1679480919805.png")

**第三部分： 微信云打印文档和照片**

打印文档

1 打开微信扫一扫，扫描刚刚打印出来带有二维码的纸张，扫描二维码后按提示【绑定打印机】，点击【开始打印】

![_39-1679480919823.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88749i1FE29EF573221166/image-size/medium?v=v2&px=400 "_39-1679480919823.png")![_40-1679480919829.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88748iE0DDDD9814EBD0D2/image-size/medium?v=v2&px=400 "_40-1679480919829.png")![_41-1679480919833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88747iAD8D67055588D23B/image-size/medium?v=v2&px=400 "_41-1679480919833.png")

2 点击【文档打印】，可按需求选择，以【从聊天记录中选择】打印为例，勾选需要打印的文件点击右下方【确定】

![_42-1679480919848.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88752i14BEA8FD3A99E20F/image-size/medium?v=v2&px=400 "_42-1679480919848.png")![_43-1679480919863.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88751iFF038B0A875A9CEF/image-size/medium?v=v2&px=400 "_43-1679480919863.png")![_44-1679480919867.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88750i039661A451247340/image-size/medium?v=v2&px=400 "_44-1679480919867.png")

3 页面下方选项可以调整打印设置，调整完成后点击【打印】，此时请耐心等待打印文件出来

![_45-1679480919873.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88753i977F6A9BBD26F271/image-size/medium?v=v2&px=400 "_45-1679480919873.png")![_46-1679480919881.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88754i578D62223F809545/image-size/medium?v=v2&px=400 "_46-1679480919881.png")

打印照片

点击【照片打印】，可按需求选择，以【从聊天记录中选择】打印为例，找到需要打印的照片，页面下方选项可以调整打印设置，调整完成后点击【打印】，此时请耐心等待打印照片出来

![_47-1679480919916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88755iEDA3F2E26117F422/image-size/medium?v=v2&px=400 "_47-1679480919916.png")![_48-1679480919932.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88757iE4F1E397D21CDC64/image-size/medium?v=v2&px=400 "_48-1679480919932.png")![_49-1679480919943.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88756iF50435469ED61C4C/image-size/medium?v=v2&px=400 "_49-1679480919943.png")

# ✅【使用指南】惠普LaserJet Tank 2606sdw 打印机如何使用苹果手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Tank-2606sdw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1222603](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Tank-2606sdw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1222603)*

LaserJet Tank 2606sdw 如何使用苹果手机打印

本文讲述内容为苹果手机设置无线并打印PDF、WORD、EXCEL和照片方法。

**操作方法：**

步骤一：苹果手机设置无线方法

1 苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

2 进入HP Smart App后点击**全部接受**，点击**继续**，点击**允许**

3 点击**设置新打印机**，“HP Smart”想要查找并连接到本地网络上的设备点击**好**，点击**开始**，显示正在搜索打印机…

4 选择**Wi-Fi**，点击**继续**，准备好打印机以通过Wi-Fi进行连接，点击**继续**，询问“HP Smart”想要使用蓝牙，点击**好**

4 搜索到**2606 LaserJet Tank** **点击以设置此打印机**，输入**Wi-Fi密码**并点击**继续**

5 此时正在将打印机连接到Wi-Fi，提示**按打印机上闪烁的“信息”按钮**，需到打印机上按一下**信息**按钮，以此来完成打印机的无线连接，打印机已连接到Wi-Fi，点击**继续**

6 互连打印服务点击**继续**，选择**中国**，点击**继续**

7 创建或登录HP帐号需要使用邮箱地址选择**暂时跳过**，打印机更新里有**自动更新（推荐）**和**通知**两个选项（可按个人习惯选择），选择后点击**应用**，“设置完成-开始打印吧！”界面可点击**跳过打印页面**

8 从其他设备打印界面可选择**跳过此步骤**，您可以从此设备打印，但要从其他设备打印，则必须在每个设备上安装软件点击**是**，设置完成后点击**全部完成**

9 至此设置打印机无线连接步骤已全部完成

步骤二：苹果手机打印文件和照片

**打印PDF文件**

1 比如说PDF文件在微信里，打开微信，找到要打印的PDF文件并打开，点击**右上角三个点**，选择**用其他应用打开**

2 选择**使用HP Smart进行打印**，**上滑打印机名称上的横杠**，会看到调整打印设置的选项，调整设置完成后点击**打印**

3 显示正在打印，此时请耐心等待…

**打印WORD文件**

1 比如说WORD文件在微信里，打开微信，找到要打印的WORD文件并打开，点击**右上角三个点**，选择**用其他应用打开**

2 选择**使用HP Smart进行打印**

3 **向上滑动横杠位置可更改打印设置**，调整打印设置选项后可点击**打印**

4 显示正在打印，此时请耐心等待…

**打印照片**

1 打开HP Smart，点击**打印照片**，选择**要打印的照片**

2 点击**编辑**图标可调整打印设置，调整打印设置后可点击**打印**图标

3 **向上滑动横杠位置**，可调整打印设置选项，调整打印设置后再次点击**打印**

4 显示正在打印，此时请耐心等待…

**打印EXCEL文件**

**注意：**需在手机App Store下载**WPS Office** App

1 首先找到需要打印的Excel文件所在路径，比如微信、QQ、钉钉里

2 打开Excel文件，点击**右上角三个点**，选择**用其他应用打开**

3 选择**保存到WPS Office**，点击**用WPS打开**

4 点击下方**工具**选项，选择**文件**，选择**打印**

5 **打印设置**选项里有**打印范围**、**方向**、**页面缩放**和**更多设置**可以调整

6 打印设置调整后点击右上角**打印**选项，选择**您自己的打印机型号**，再次点击右上角**打印**选项（界面最下方会有打印预览效果图）

# ✅【使用指南】惠普LaserJet Tank 2606sdw打印机如何使用苹果手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Tank-2606sdw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1222665](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Tank-2606sdw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1222665)*

LaserJet Tank 2606sdw 如何使用苹果手机实现微信云打印功能

**操作方法：**

步骤一：苹果手机使用打印机HP Setup信号设置无线

1 苹果手机请在App Store里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_0-1679394368171.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88501iA9406FA5B39B7F8B/image-size/medium?v=v2&px=400 "_0-1679394368171.png")

2 进入HP Smart App后点击**全部接受**，点击**继续**，点击**允许**

![_1-1679394368182.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88502i861731C1D849B520/image-size/medium?v=v2&px=400 "_1-1679394368182.png")![_2-1679394368185.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88500iB8F1EB93C8372037/image-size/medium?v=v2&px=400 "_2-1679394368185.png")![_3-1679394368190.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88503i9FC18DE1B7CDFD3E/image-size/medium?v=v2&px=400 "_3-1679394368190.png")

3 点击**设置新打印机**，“HP Smart”想要查找并连接到本地网络上的设备点击**好**，点击**开始**，显示正在搜索打印机…

![_4-1679394368200.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88505i10117816A3E9DAE9/image-size/medium?v=v2&px=400 "_4-1679394368200.png")![_5-1679394368205.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88504i963296CC2892A6C6/image-size/medium?v=v2&px=400 "_5-1679394368205.png")![_6-1679394368209.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88506i59048EF65EB6A453/image-size/medium?v=v2&px=400 "_6-1679394368209.png")![_7-1679394368211.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88507i8A2C8FA92F87E518/image-size/medium?v=v2&px=400 "_7-1679394368211.png")

4 选择**Wi-Fi**，点击**继续**，准备好打印机以通过Wi-Fi进行连接，点击**继续**，询问“HP Smart”想要使用蓝牙，点击**好**

![_8-1679394368213.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88508i39588AB93DDB0976/image-size/medium?v=v2&px=400 "_8-1679394368213.png")![_9-1679394368218.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88510i4656AFF79ADE695C/image-size/medium?v=v2&px=400 "_9-1679394368218.png")![_10-1679394368224.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88511i62CEBDD12AA80B7B/image-size/medium?v=v2&px=400 "_10-1679394368224.png")

4 搜索到**2606 LaserJet Tank** **点击以设置此打印机**，输入**Wi-Fi密码**并点击**继续**

![_11-1679394368226.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88509iCB4201850EC5F396/image-size/medium?v=v2&px=400 "_11-1679394368226.png")![_12-1679394368228.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88513iF0DAF650F74C6031/image-size/medium?v=v2&px=400 "_12-1679394368228.png")

5 此时正在将打印机连接到Wi-Fi，提示**按打印机上闪烁的“信息”按钮**，需到打印机上按一下**信息**按钮，以此来完成打印机的无线连接，打印机已连接到Wi-Fi，点击**继续**

![_13-1679394368231.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88512iD6D765E61625CDEA/image-size/medium?v=v2&px=400 "_13-1679394368231.png")![_14-1679394368235.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88514i7B9A2964564C7A97/image-size/medium?v=v2&px=400 "_14-1679394368235.png")![_15-1679394368237.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88517iEE9620FFB1357DB0/image-size/medium?v=v2&px=400 "_15-1679394368237.png")

6 互连打印服务点击**继续**，选择**中国**，点击**继续**

![_16-1679394368239.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88516i5DF695CD40512ABB/image-size/medium?v=v2&px=400 "_16-1679394368239.png")![_17-1679394368242.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88515i18D413F9560260A7/image-size/medium?v=v2&px=400 "_17-1679394368242.png")

7 创建或登录HP帐号需要使用邮箱地址选择**暂时跳过**，打印机更新里有**自动更新（推荐）**和**通知**两个选项（可按个人习惯选择），选择后点击**应用**，“设置完成-开始打印吧！”界面可点击**跳过打印页面**

![_18-1679394368259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88520i9EB578D85A670549/image-size/medium?v=v2&px=400 "_18-1679394368259.png")![_19-1679394368274.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88518i053A22C0173333B5/image-size/medium?v=v2&px=400 "_19-1679394368274.png")![_20-1679394368277.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88519i455785304F9B13E9/image-size/medium?v=v2&px=400 "_20-1679394368277.png")

8 从其他设备打印界面可选择**跳过此步骤**，您可以从此设备打印，但要从其他设备打印，则必须在每个设备上安装软件点击**是**，设置完成后点击**全部完成**

![_21-1679394368280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88521i1D909D32D0B0C114/image-size/medium?v=v2&px=400 "_21-1679394368280.png")![_22-1679394368284.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88523i440E3B79B1554813/image-size/medium?v=v2&px=400 "_22-1679394368284.png")![_23-1679394368286.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88522i7F5EB7193FD4EEB4/image-size/medium?v=v2&px=400 "_23-1679394368286.png")

9 至此设置打印机无线连接步骤已全部完成

![_24-1679394368294.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88526iD04D1A4CB535CAF6/image-size/medium?v=v2&px=400 "_24-1679394368294.png")

步骤二：打印带有二维码的信息页

1 打开HP Smart App，点击**HP LaserJet Tank MFP 2606sdw**图标，跳转界面后点击**高级设置**

![_25-1679394368300.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88525i3184A7BE9C7C78A1/image-size/medium?v=v2&px=400 "_25-1679394368300.png")![_26-1679394368304.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88524i2B0804C031A9829E/image-size/medium?v=v2&px=400 "_26-1679394368304.png")

2 进入打印机Web主页，点击**右上角三个横线**，选择**HP Web服务**，选择**Web服务设置**

![_27-1679394368309.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88527i2750B1E17E032E01/image-size/medium?v=v2&px=400 "_27-1679394368309.png")![_28-1679394368313.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88529i6186EA7CFFF4D0A5/image-size/medium?v=v2&px=400 "_28-1679394368313.png")![_29-1679394368317.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88528i2B496A8323D618C2/image-size/medium?v=v2&px=400 "_29-1679394368317.png")

3 提示<重要说明>点击**确定**，若操作过程中提示输入**用户名和密码**，用户名为**admin**，**密码**可以在打印出来的信息报告上查找，**打印机的PIN码就是密码**

![_30-1679394368323.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88531i74DF8A49C25E2C20/image-size/medium?v=v2&px=400 "_30-1679394368323.png")![_31-1679394368326.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88530i9D7BD375305CFFE6/image-size/medium?v=v2&px=400 "_31-1679394368326.png")

4-1 通过打印出来的信息报告上查找**密码**，**打印机的PIN码就是密码**

**注意：**打印报告方法为打印机就绪状态下，按一下**信息**按钮即可打印出来信息报告

![_32-1679394368350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88532i709B8F987B144CF7/image-size/medium?v=v2&px=400 "_32-1679394368350.png")![_33-1679394368370.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88534i6F70881D49B05228/image-size/medium?v=v2&px=400 "_33-1679394368370.png")

4-2 同时也可以打开打印机上盖，在打印机上盖盖板上贴有标签，上面有显示**PIN码**，**这个PIN码就是密码**

![_34-1679394368424.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88535i0F46D69A1FD3FB2F/image-size/medium?v=v2&px=400 "_34-1679394368424.png")

5 进入Web服务设置界面后会看到**Web服务状态**、**Internet连接状态**还有**打印机连接到HP Connected状态**，点击**打印信息表**

![_35-1679394368429.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88533i3A1A1B3702CD174A/image-size/medium?v=v2&px=400 "_35-1679394368429.png")

6 打印出来带有二维码的信息页如下图所示

![_36-1679394368467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88538iEAF0CAEC6F01AE06/image-size/medium?v=v2&px=400 "_36-1679394368467.png")

步骤三：微信打印文档和照片

微信打印文档

1 打开微信**扫一扫**，扫描一下刚刚打印出来带有二维码的信息页

![_37-1679394368471.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88536i346FFBB6E861BB1B/image-size/medium?v=v2&px=400 "_37-1679394368471.png")![_38-1679394368490.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88537iEC8FE7902DA5DBA8/image-size/medium?v=v2&px=400 "_38-1679394368490.png")

2 扫描二维码后提示**绑定打印机**，点击**开始打印**

![_39-1679394368496.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88540i4C13B93E185F7088/image-size/medium?v=v2&px=400 "_39-1679394368496.png")![_40-1679394368499.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88539i6233B2D024074A2F/image-size/medium?v=v2&px=400 "_40-1679394368499.png")

3 选择**文档打印**，选择**从聊天记录中选择**，选择**文件传输助手（找到自己要打印文件位置即可）**

![_41-1679394368509.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88541i08E4A41601D57C42/image-size/medium?v=v2&px=400 "_41-1679394368509.png")![_42-1679394368519.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88544i1477CB4A73C2224A/image-size/medium?v=v2&px=400 "_42-1679394368519.png")![_43-1679394368521.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88542i57776DB98F3194C5/image-size/medium?v=v2&px=400 "_43-1679394368521.png")

4 选择**要打印的文件**，点击右下方**确定**，点击**打印**

![_44-1679394368525.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88543i8834E2F369FF6FAA/image-size/medium?v=v2&px=400 "_44-1679394368525.png")![_45-1679394368528.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88545iCA711CF68C47F40A/image-size/medium?v=v2&px=400 "_45-1679394368528.png")

5 打印结果通知点击**允许**，正在打印，请耐心等待…

![_46-1679394368531.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88546iA1742F1DD3A91496/image-size/medium?v=v2&px=400 "_46-1679394368531.png")![_47-1679394368549.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88547iA74A4B94DE32858D/image-size/medium?v=v2&px=400 "_47-1679394368549.png")

微信打印照片

1 选择**照片打印**，点击**从聊天记录中选择**

![_48-1679394368566.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88549i12C85C3AE7F87775/image-size/medium?v=v2&px=400 "_48-1679394368566.png")![_49-1679394368577.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88550i53A46B5D34618552/image-size/medium?v=v2&px=400 "_49-1679394368577.png")

2 勾选**要打印的图片**，点击下方**原图**，点击右下角**确定**

![_50-1679394368580.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88548iFF040FA81A2D48C6/image-size/medium?v=v2&px=400 "_50-1679394368580.png")![_51-1679394368583.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88552i65DBC9AB04FA18D4/image-size/medium?v=v2&px=400 "_51-1679394368583.png")

3 打印结果通知点击**允许**，正在打印，请耐心等待…

![_52-1679394368587.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88551iC91401F841C0CF42/image-size/medium?v=v2&px=400 "_52-1679394368587.png")![_53-1679394368592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88553iEF749138DFB694B8/image-size/medium?v=v2&px=400 "_53-1679394368592.png")

# ✅【使用指南】惠普Smart Tank 588 打印机如何使用安卓手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puSmart-Tank-588-da-yin-ji-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1222890](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puSmart-Tank-588-da-yin-ji-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1222890)*

Smart Tank 588 如何使用安卓手机打印

本文以Smart Tank 588机型为例，适用于Smart Tank 582/583/585/588/589系列型号

**操作方法：**

**第一部分：安卓手机设置无线方法**

步骤一：将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1679480330809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88588i494D43A87AF5C00B/image-size/medium?v=v2&px=400 "_0-1679480330809.png")![_1-1679480330821.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88589iB6AC5DD3F9CF8018/image-size/medium?v=v2&px=400 "_1-1679480330821.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

![_2-1679480330832.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88587i8DF38E1097D3BB5A/image-size/medium?v=v2&px=400 "_2-1679480330832.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后点击【全部接受】

![_3-1679480330842.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88591i7A25D667F190832A/image-size/medium?v=v2&px=400 "_3-1679480330842.png")

2 提示登录界面可点击【暂时跳过】进入App主界面，这里请选择【设置新打印机】

**注意：**无需登录也可正常使用HP Smart功能

![_4-1679480330855.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88592i3306180AF6ED68B4/image-size/medium?v=v2&px=400 "_4-1679480330855.png")

3 选择【Wi-Fi】点击【继续】，安卓手机请连接到Wi-Fi无线网络，点击【继续】

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_5-1679480330860.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88590iF3FD67725CA38A85/image-size/medium?v=v2&px=400 "_5-1679480330860.png")![_6-1679480330869.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88594i697E780ACBCF3F30/image-size/medium?v=v2&px=400 "_6-1679480330869.png")

4 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_7-1679480330876.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88593iCF45F67F4DCCB063/image-size/medium?v=v2&px=400 "_7-1679480330876.png")![_8-1679480330884.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88595iDE8676F05FD691DC/image-size/medium?v=v2&px=400 "_8-1679480330884.png")

5 点击搜索到的【Smart Tank 580-590 series】打印机信号

![_9-1679480330888.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88596i3416B88E3AD25798/image-size/medium?v=v2&px=400 "_9-1679480330888.png")

6 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1679480330892.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88597i8E6F5ED56FD99B12/image-size/medium?v=v2&px=400 "_10-1679480330892.png")![_11-1679480330896.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88598i63DAED63FFB2290D/image-size/medium?v=v2&px=400 "_11-1679480330896.png")

7 按照提示按下打印机上闪烁的【信息】按钮，等待配置完成，提示打印机已连接到Wi-Fi，点击【继续】

![_12-1679480330902.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88600i7FAF31F975B5529D/image-size/medium?v=v2&px=400 "_12-1679480330902.png")![_13-1679480330906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88601iF5A732C26704D8EE/image-size/medium?v=v2&px=400 "_13-1679480330906.png")![_14-1679480330911.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88599i5C6345A6864FFFFE/image-size/medium?v=v2&px=400 "_14-1679480330911.png")

8 设置完成页面可点击【跳过打印页面】，从其他设备打印页面可点击【不是现在】

![_15-1679480330916.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88602i57D1E3DCE31E35D4/image-size/medium?v=v2&px=400 "_15-1679480330916.png")![_16-1679480330937.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88603iA55D618FBFABE0F7/image-size/medium?v=v2&px=400 "_16-1679480330937.png")

9 进入HP Smart主页面，显示打印机状态为【打印准备就绪】，至此无线配置完成

![_17-1679480330957.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88604iB18D1AC42CEE0F54/image-size/medium?v=v2&px=400 "_17-1679480330957.png")

**第二部分：安卓手机打印方法**

**注意：**安卓手机需要在应用商店或应用宝里下载HP Smart、HP打印服务插件和WPS Office三个App

步骤一：下载安装HP打印服务插件和WPS Office

![_18-1679480330972.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88607i999D81D7C1DB2B8C/image-size/medium?v=v2&px=400 "_18-1679480330972.png")

步骤二：打开HP打印服务插件，勾选说明后点击【开始】，向右滑动四屏即可

![_19-1679480330983.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88606iE786B4D6280779B6/image-size/medium?v=v2&px=400 "_19-1679480330983.png")![_20-1679480330990.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88605i54637C93E0A8BA71/image-size/medium?v=v2&px=400 "_20-1679480330990.png")

步骤三：打印手机中的文件

打印照片

1 打开手机相册，找到需要打印的照片，点击【发送】以后会有很多软件的选择，选择【HP打印服务插件】

![_21-1679480330996.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88609i60E416CB92E0CCAD/image-size/medium?v=v2&px=400 "_21-1679480330996.png")![_22-1679480331003.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88610i15780D3C34C26D4D/image-size/medium?v=v2&px=400 "_22-1679480331003.png")

2 选择需要使用的打印机，出现打印预览界面，点击【打印】图标

![_23-1679480331006.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88608i5CBA892B832BD490/image-size/medium?v=v2&px=400 "_23-1679480331006.png")![_24-1679480331012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88611i62868A8D1A493953/image-size/medium?v=v2&px=400 "_24-1679480331012.png")

打印Word

1 以微信中的文档为例，在微信中点击需要打印的Word文档，点击右上角【…点状】菜单，选择【用其他应用打开】

![_25-1679480331018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88612iBD96750CDED087DA/image-size/medium?v=v2&px=400 "_25-1679480331018.png")![_26-1679480331023.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88613i540EA56FF685E625/image-size/medium?v=v2&px=400 "_26-1679480331023.png")![_27-1679480331028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88614i32EE07E064985989/image-size/medium?v=v2&px=400 "_27-1679480331028.png")

2 安卓手机建议安装WPS Office，通过此软件打开，点击【允许】

![_28-1679480331032.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88615i74A74BB12BEEF08D/image-size/medium?v=v2&px=400 "_28-1679480331032.png")![_29-1679480331038.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88616iB8DFFE6DFE6C229C/image-size/medium?v=v2&px=400 "_29-1679480331038.png")

3 通过WPS打开文件，点击左下角【工具】菜单，点击【文件】，点击【打印】，点击【更多打印方式】

![_30-1679480331043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88617iE862FC1431A309B8/image-size/medium?v=v2&px=400 "_30-1679480331043.png")![_31-1679480331049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88618iEE9C6669775AFF5B/image-size/medium?v=v2&px=400 "_31-1679480331049.png")![_32-1679480331055.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88619iD74A03F13ECD5F11/image-size/medium?v=v2&px=400 "_32-1679480331055.png")

4 进入打印设置界面点击【打印】，点击【系统打印服务】，点击右上角【三角】图标，在打印机列表中选择正确的打印机型号，点击【打印】图标

![_33-1679480331062.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88621i272F9C37878B9C18/image-size/medium?v=v2&px=400 "_33-1679480331062.png")![_34-1679480331068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88622iE97F48063209D25E/image-size/medium?v=v2&px=400 "_34-1679480331068.png")![_35-1679480331073.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88620iF5D59169F553A3D8/image-size/medium?v=v2&px=400 "_35-1679480331073.png")

5 点击【确定】使用HP打印服务插件，提示【打印作业已成功提交到打印机】，此时等待打印作业在打印机中打印出来即可

![_36-1679480331079.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88623iB8D1B51B559DDD62/image-size/medium?v=v2&px=400 "_36-1679480331079.png")![_37-1679480331086.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88624i736C2D18C31A428E/image-size/medium?v=v2&px=400 "_37-1679480331086.png")

# ✅【使用指南】惠普Smart Tank 588 打印机如何使用安卓手机实现微信云打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puSmart-Tank-588-da-yin-ji-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1222929](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puSmart-Tank-588-da-yin-ji-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1222929)*

Smart Tank 588 如何使用安卓手机实现微信云打印

本文以Smart Tank 588机型为例，适用于Smart Tank 582/583/585/588/589系列型号

**操作方法：**

**第一部分：安卓手机设置无线方法**

步骤一：将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1679480484438.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88627i4C4D3D2736B76198/image-size/medium?v=v2&px=400 "_0-1679480484438.png")![_1-1679480484456.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88626i2008D89DA4CC92B0/image-size/medium?v=v2&px=400 "_1-1679480484456.png")

步骤二：下载HP Smart App

安卓手机可在对应的应用商店里搜索HP Smart并下载

![_2-1679480484467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88625i62CCBE7AFE2653F3/image-size/medium?v=v2&px=400 "_2-1679480484467.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后点击【全部接受】

![_3-1679480484479.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88629iE91E4B61FBF2AEEE/image-size/medium?v=v2&px=400 "_3-1679480484479.png")

2 提示登录界面可点击【暂时跳过】进入App主界面，这里请选择【设置新打印机】

**注意：**无需登录也可正常使用HP Smart功能

![_4-1679480484493.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88630i648BE75A7B59C7E6/image-size/medium?v=v2&px=400 "_4-1679480484493.png")

3 选择【Wi-Fi】点击【继续】，安卓手机请连接到Wi-Fi无线网络，点击【继续】

**注意：**该打印机不支持5G无线信号，手机请选择2.4G的无线信号连接

![_5-1679480484498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88628i7B9F90320988620E/image-size/medium?v=v2&px=400 "_5-1679480484498.png")![_6-1679480484507.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88632i16D70352A5891E06/image-size/medium?v=v2&px=400 "_6-1679480484507.png")

4 使用位置数据点击【确定】，出现位置权限要求请点击【仅在使用中允许】

![_7-1679480484516.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88631iFC19C35209D1542B/image-size/medium?v=v2&px=400 "_7-1679480484516.png")![_8-1679480484525.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88633i9EC8421C09307300/image-size/medium?v=v2&px=400 "_8-1679480484525.png")

5 点击搜索到的【Smart Tank 580-590 series】打印机信号

![_9-1679480484529.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88634i1485AB1797037D1B/image-size/medium?v=v2&px=400 "_9-1679480484529.png")

6 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

![_10-1679480484533.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88635i9D3DDC65EECF2F29/image-size/medium?v=v2&px=400 "_10-1679480484533.png")![_11-1679480484538.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88636i580885411F359542/image-size/medium?v=v2&px=400 "_11-1679480484538.png")

7 按照提示按下打印机上闪烁的【信息】按钮，等待配置完成，提示打印机已连接到Wi-Fi，点击【继续】

![_12-1679480484546.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88639i278FA72EE9488A99/image-size/medium?v=v2&px=400 "_12-1679480484546.png")![_13-1679480484551.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88638i1BA8F02D39941A29/image-size/medium?v=v2&px=400 "_13-1679480484551.png")![_14-1679480484556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88637i47760D448506F07D/image-size/medium?v=v2&px=400 "_14-1679480484556.png")

8 设置完成页面可点击【跳过打印页面】，从其他设备打印页面可点击【不是现在】

![_15-1679480484562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88640iA37D238E0631A00E/image-size/medium?v=v2&px=400 "_15-1679480484562.png")![_16-1679480484583.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88641i674D9E263F106FD1/image-size/medium?v=v2&px=400 "_16-1679480484583.png")

9 进入HP Smart主页面，显示打印机状态为【打印准备就绪】，至此无线配置完成

![_17-1679480484605.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88642i00027C455E64857A/image-size/medium?v=v2&px=400 "_17-1679480484605.png")

**第二部分： 打印二维码欢迎页**

1 按一下打印机面板上的【信息】键，打印出信息页，查看打印机IP地址

![_18-1679480484622.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88644i89423D80796BE2C8/image-size/medium?v=v2&px=400 "_18-1679480484622.png")![_19-1679480484644.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88645i580805F5211B853E/image-size/medium?v=v2&px=400 "_19-1679480484644.png")

2 打开手机浏览器，网址栏中输入打印机IP地址，点击【继续访问】，进入后依次点击【Web服务】，点击【Web服务设置】，点击【打印信息页】

![_20-1679480484651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88643i9CEA8108768E63FB/image-size/medium?v=v2&px=400 "_20-1679480484651.png")![_21-1679480484657.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88648iEC6A3E2D2FB1D864/image-size/medium?v=v2&px=400 "_21-1679480484657.png")![_22-1679480484666.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88646i07271A2BC0C67AC9/image-size/medium?v=v2&px=400 "_22-1679480484666.png")

3 提示需要输入打印机的PIN码，可在机器检修门内侧贴纸上查看或点击打印报告查看PIN码并输入，点击【打印信息页】按钮等待打印完成

![_23-1679480484675.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88647i703A3FA6A48C62D2/image-size/medium?v=v2&px=400 "_23-1679480484675.png")![_24-1679480484683.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88650i09243C6BDB6A75C7/image-size/medium?v=v2&px=400 "_24-1679480484683.png")

**第三部分： 微信云打印照片和文档**

**打印照片**

1 打开微信扫一扫，扫描刚刚打印出来带有二维码的纸张，扫描二维码后按提示【绑定打印机】，点击【开始打印】

![_25-1679480484706.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88651iC02410B26F84980B/image-size/medium?v=v2&px=400 "_25-1679480484706.png")![_26-1679480484712.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88649i85B23364F91B5FDF/image-size/medium?v=v2&px=400 "_26-1679480484712.png")![_27-1679480484716.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88652iE29C6941A8A8DB89/image-size/medium?v=v2&px=400 "_27-1679480484716.png")

2 点击【照片打印】，可按需求选择，以【从聊天记录中选择】打印为例，找到需要打印的照片，页面下方选项可以调整打印设置，调整完成后点击【打印】，此时请耐心等待打印照片出来

![_28-1679480484731.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88654i0413BA3502C1E459/image-size/medium?v=v2&px=400 "_28-1679480484731.png")![_29-1679480484751.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88653i393D69C16226704E/image-size/medium?v=v2&px=400 "_29-1679480484751.png")![_30-1679480484758.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88655iB3C529EE5CC2642F/image-size/medium?v=v2&px=400 "_30-1679480484758.png")

打印文档

1 点击【文档打印】，可按需求选择，以【从聊天记录中选择】打印为例，勾选需要打印的文件点击右下方【确定】

![_31-1679480484775.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88657i2786BAF57B7D17C3/image-size/medium?v=v2&px=400 "_31-1679480484775.png")![_32-1679480484799.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88656i67179FC77A4A835D/image-size/medium?v=v2&px=400 "_32-1679480484799.png")![_33-1679480484808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88658i06E9257B99D6BEC5/image-size/medium?v=v2&px=400 "_33-1679480484808.png")

2 页面下方选项可以调整打印设置，调整完成后点击【打印】，此时请耐心等待打印文件出来

![_34-1679480484813.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88659iB7BA1BDE3648B0EA/image-size/medium?v=v2&px=400 "_34-1679480484813.png")![_35-1679480484831.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88660i89201C7191704D81/image-size/medium?v=v2&px=400 "_35-1679480484831.png")

# ✅【使用指南】惠普打印机Smart Tank 588 如何使用苹果手机打印？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiSmart-Tank-588-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1222978](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiSmart-Tank-588-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1222978)*

Smart Tank 588 如何使用苹果手机打印

本文以Smart Tank 588机型为例，适用于Smart Tank 582/583/585/588/589系列型号

**操作方法：**

**第一部分：苹果手机设置无线方法**

步骤一：将打印机网络恢复默认状态

将打印机开机，等待打印机正常待机后，按住信息键5秒，直到控制面板所有按键灯亮起，然后同时按住无线键和取消键，直至控制面板按键灯熄灭后松手，等待打印机网络恢复完成

![_0-1679480675793.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88661iFD123F142EA8A00C/image-size/medium?v=v2&px=400 "_0-1679480675793.png")![_1-1679480675809.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88662i0B4A9BB747353358/image-size/medium?v=v2&px=400 "_1-1679480675809.png")

步骤二：下载HP Smart App

苹果手机App Store，搜索HP Smart并下载

![_2-1679480675829.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88663iA79569BD9C05F509/image-size/medium?v=v2&px=400 "_2-1679480675829.png")

步骤三：将打印机连接到无线网络

1 打开HP Smart App，进入App后点击【全部接受】，点击【继续】，点击【允许】

![_3-1679480675841.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88666iBDD18B9A29861977/image-size/medium?v=v2&px=400 "_3-1679480675841.png")![_4-1679480675846.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88664i75B6243029130D5B/image-size/medium?v=v2&px=400 "_4-1679480675846.png")![_5-1679480675854.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88665i74B0DEDA90DA8288/image-size/medium?v=v2&px=400 "_5-1679480675854.png")

2 提示登录界面可点击【暂时跳过】进入App主界面，这里请选择【设置新打印机】，提示连接本地网络设备点击【好】

**注意：**无需登录也可正常使用HP Smart功能

![_6-1679480675866.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88669iA2D8261D3C2F7EA7/image-size/medium?v=v2&px=400 "_6-1679480675866.png")![_7-1679480675870.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88667iF448526D5CA5C624/image-size/medium?v=v2&px=400 "_7-1679480675870.png")

3 点击【开始】，点击【Wi-Fi】，点击【继续】

![_8-1679480675877.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88668i2692CCCE61817E80/image-size/medium?v=v2&px=400 "_8-1679480675877.png")![_9-1679480675882.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88670i1FD54FEEE064A22C/image-size/medium?v=v2&px=400 "_9-1679480675882.png")

4 点击【继续】，显示“HP Smart”想要使用蓝牙，点击【好】

![_10-1679480675903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88671i0123185A1E653DF5/image-size/medium?v=v2&px=400 "_10-1679480675903.png")![_11-1679480675927.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88672i653773B5A9BC432F/image-size/medium?v=v2&px=400 "_11-1679480675927.png")

5 点击搜索到的【Smart Tank 580-590 series】打印机信号，以设置此打印机

![_12-1679480675931.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88673i2249FA15F2526444/image-size/medium?v=v2&px=400 "_12-1679480675931.png")

6 搜索到Wi-Fi后，如果您需要更换打印机连接的网络，可点击【更改网络】，选择其他Wi-Fi即可，输入密码并点击【继续】，提示正在将打印机连接到Wi-Fi

**注意：**此打印机仅支持单一2.4G网络，如果您的Wi-Fi是5G或双频合一信号，需要更改后再进行连接

![_13-1679480675935.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88674i8DA99B949D39EA41/image-size/medium?v=v2&px=400 "_13-1679480675935.png")![_14-1679480675942.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88675i7FF5CBD8F82D977E/image-size/medium?v=v2&px=400 "_14-1679480675942.png")![_15-1679480675946.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88679iB6ABEA5647D67D66/image-size/medium?v=v2&px=400 "_15-1679480675946.png")

7 按照提示按下打印机上闪烁的【信息】按钮，等待配置完成，提示打印机已连接到Wi-Fi，点击【继续】

![_16-1679480675954.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88676i90A14E02AF823E8C/image-size/medium?v=v2&px=400 "_16-1679480675954.png")![_17-1679480675959.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88678i02897E990BD31553/image-size/medium?v=v2&px=400 "_17-1679480675959.png")![_18-1679480675964.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88680i56C01B8AAABF1CE8/image-size/medium?v=v2&px=400 "_18-1679480675964.png")

8 互连打印服务点击【全部接受】，在选择国家或地区页面找到【中国】，点击【继续】

![_19-1679480675978.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88682i70140B6D6E5690D3/image-size/medium?v=v2&px=400 "_19-1679480675978.png")![_20-1679480675982.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88681i4DAEEC8E3284C664/image-size/medium?v=v2&px=400 "_20-1679480675982.png")

9 提示登录页面，点击【暂时跳过】，打印机更新可根据个人需求进行选择，这里选择的是【自动更新】，点击【应用】

注意：无需登录也可正常使用HP Smart功能

![_21-1679480675991.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88685i82CA57614B6D0E21/image-size/medium?v=v2&px=400 "_21-1679480675991.png")![_22-1679480675996.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88684i6643B78ABEB4FD71/image-size/medium?v=v2&px=400 "_22-1679480675996.png")

10 设置完成页面可点击【跳过打印页面】，从其他设备打印页面可点击【跳过此步骤】，如您需要使用其他设备打印点击【是】

![_23-1679480676001.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88683iEF3B39D2C56733BB/image-size/medium?v=v2&px=400 "_23-1679480676001.png")![_24-1679480676007.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88688i12E01B09AF11183B/image-size/medium?v=v2&px=400 "_24-1679480676007.png")![_25-1679480676014.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88687i33A464A51D341D28/image-size/medium?v=v2&px=400 "_25-1679480676014.png")

11 最后点击【全部完成】跳转App主页面，显示打印机状态为【准备就绪】，至此无线配置完成

![_26-1679480676018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88686i4BD2F6164E36A380/image-size/medium?v=v2&px=400 "_26-1679480676018.png")![_27-1679480676030.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88690iA646D39D664066F8/image-size/medium?v=v2&px=400 "_27-1679480676030.png")

**第二部分：苹果手机打印方法**

打印Word文件

1 以微信中的文件为例，找到要打印的Word文件并打开，点击右上角【三个点】，选择【用其他应用打开】，点击【使用HP Smart进行打印】

![_28-1679480676056.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88691i66FAE44B2A6779D4/image-size/medium?v=v2&px=400 "_28-1679480676056.png")![_29-1679480676063.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88689i8EF560DA7C783819/image-size/medium?v=v2&px=400 "_29-1679480676063.png")![_30-1679480676074.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88694i2CCCE0D8404A21A8/image-size/medium?v=v2&px=400 "_30-1679480676074.png")

2 跳转打印页面，向上滑动横杠位置可更改打印设置，调整打印设置选项后可点击【打印】，提示【正在打印】，最后显示【已发送打印作业】，此时请耐心等待打印作业完成

![_31-1679480676079.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88692i822577D4DBA12DBD/image-size/medium?v=v2&px=400 "_31-1679480676079.png")![_32-1679480676085.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88693iAE7FAD956495B26F/image-size/medium?v=v2&px=400 "_32-1679480676085.png")![_33-1679480676091.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88695iAA90C3D78720372E/image-size/medium?v=v2&px=400 "_33-1679480676091.png")

打印PDF文件

1 以微信中的文件为例，找到要打印的PDF文件并打开，点击右上角【三个点】，选择【用其他应用打开】，点击【使用HP Smart进行打印】

![_34-1679480676117.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88697iC89D3F9C085CEE88/image-size/medium?v=v2&px=400 "_34-1679480676117.png")![_35-1679480676126.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88696i3AE9A0D88C1CB060/image-size/medium?v=v2&px=400 "_35-1679480676126.png")![_36-1679480676138.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88700i36A57BA0D13C6CBE/image-size/medium?v=v2&px=400 "_36-1679480676138.png")

2 跳转打印页面，向上滑动横杠位置可更改打印设置，调整打印设置选项后可点击【打印】，提示【正在打印】，最后显示【已发送打印作业】，此时请耐心等待打印作业完成

![_37-1679480676147.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88698i4E63263CD87F972D/image-size/medium?v=v2&px=400 "_37-1679480676147.png")![_38-1679480676155.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88699i0E47359D35C35DFE/image-size/medium?v=v2&px=400 "_38-1679480676155.png")![_39-1679480676165.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88702iFDD784BC36193708/image-size/medium?v=v2&px=400 "_39-1679480676165.png")

打印图片

1 打开HP Smart App，点击【打印照片】，找到要打印的照片，点击【打印预览】

![_40-1679480676177.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88703iC2B7908211A325AA/image-size/medium?v=v2&px=400 "_40-1679480676177.png")![_41-1679480676182.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88701i37A914C8D7263543/image-size/medium?v=v2&px=400 "_41-1679480676182.png")![_42-1679480676192.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88706iDE08F26E1DA35E95/image-size/medium?v=v2&px=400 "_42-1679480676192.png")

2 点击【打印】，提示【正在打印】，最后显示【已发送打印作业】，此时请耐心等待打印作业完成

![_43-1679480676199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88705iD7835A8DD7805893/image-size/medium?v=v2&px=400 "_43-1679480676199.png")![_44-1679480676206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88704i8FC5400D786D9A3F/image-size/medium?v=v2&px=400 "_44-1679480676206.png")![_45-1679480676214.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88707i380BBC8364ECD4E9/image-size/medium?v=v2&px=400 "_45-1679480676214.png")

# ✅【使用指南】惠普打印机LaserJet Tank 2606sdw 如何使用安卓手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1222087](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1222087)*

LaserJet Tank 2606sdw 如何使用安卓手机打印

本文讲述内容为安卓手机设置无线并打印PDF、WORD、EXCEL和照片方法。

**注意：**需在手机应用商城下载**HP Smart**、**HP打印服务插件**和**WPS Office**三个App

**操作方法：**

步骤一：安卓手机设置无线方法

1 安卓手机请在应用商店或应用宝里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_0-1679301398998.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88103iD0D0ACED9CAF2AF4/image-size/medium?v=v2&px=400 "_0-1679301398998.png")

2 进入HP Smart App后点击**全部接受**，正在连接到HP服务…

![_1-1679301399008.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88104i3F43B038FD2F454A/image-size/medium?v=v2&px=400 "_1-1679301399008.png")

3 点击**设置新打印机**，选择**Wi-Fi**，点击**继续**

![_2-1679301399021.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88105i515311E4125A43AE/image-size/medium?v=v2&px=400 "_2-1679301399021.png")![_3-1679301399024.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88106iE756D78DA2976A72/image-size/medium?v=v2&px=400 "_3-1679301399024.png")![_4-1679301399029.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88108i8DA03AB35518B522/image-size/medium?v=v2&px=400 "_4-1679301399029.png")

4 使用位置数据点击**确定**，是否允许“HP Smart”获取设备的定位信息点击**仅在使用中允许**

![_5-1679301399034.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88107i2CD4D94BC0ABF6A8/image-size/medium?v=v2&px=400 "_5-1679301399034.png")![_6-1679301399039.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88111i91248E1D4F2A6D10/image-size/medium?v=v2&px=400 "_6-1679301399039.png")

5 点击搜索到的**2606 LaserJet Tank** 信号，输入**Wi-Fi密码**并点击**继续**

![_7-1679301399042.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88109i8E6DB7243692D247/image-size/medium?v=v2&px=400 "_7-1679301399042.png")![_8-1679301399046.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88110iEF07B2F981EAFD58/image-size/medium?v=v2&px=400 "_8-1679301399046.png")

6 正在将打印机连接到Wi-Fi，提示**按打印机上闪烁的“信息”按钮**，此时需到打印机上按一下**信息**按钮，以此来完成打印机的无线连接

![_9-1679301399048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88112i4FFB79103D273B1D/image-size/medium?v=v2&px=400 "_9-1679301399048.png")![_10-1679301399052.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88114i9C4EDD3B840CFE76/image-size/medium?v=v2&px=400 "_10-1679301399052.png")![_11-1679301399055.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88113iE7FEC48AB1368A97/image-size/medium?v=v2&px=400 "_11-1679301399055.png")

7 打印机已连接到Wi-Fi点击**继续**，互连打印服务点击**继续**

![_12-1679301399058.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88116iDF06F9A12A3E4A3D/image-size/medium?v=v2&px=400 "_12-1679301399058.png")![_13-1679301399061.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88117i072B5245A71B6DF1/image-size/medium?v=v2&px=400 "_13-1679301399061.png")

8 选择**中国**，点击**继续**，创建或登录HP帐号需要使用邮箱地址选择**暂时跳过**，打印机更新里有**自动更新（推荐）**和**通知**两个选项（可按个人习惯选择），选择后点击**应用**，“设置完成-开始打印吧！”界面可点击**跳过打印页面**

![_14-1679301399065.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88115iCD1C6470DFF30070/image-size/medium?v=v2&px=400 "_14-1679301399065.png")![_15-1679301399073.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88120i36C194C63CC75DEE/image-size/medium?v=v2&px=400 "_15-1679301399073.png")![_16-1679301399076.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88118iAE47594A15A32FF9/image-size/medium?v=v2&px=400 "_16-1679301399076.png")![_17-1679301399080.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88119i8F9BBC439CCE19F6/image-size/medium?v=v2&px=400 "_17-1679301399080.png")

9 显示HP打印服务插件缺失，点击**继续**，跳转**应用商店进行下载安装**

![_18-1679301399084.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88121iFC69565676903CAF/image-size/medium?v=v2&px=400 "_18-1679301399084.png")![_19-1679301399089.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88122iBB410C83A311AACA/image-size/medium?v=v2&px=400 "_19-1679301399089.png")![_20-1679301399126.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88123i3428BB22AC03B85E/image-size/medium?v=v2&px=400 "_20-1679301399126.png")

10 **打开**下载完成的HP打印服务插件，手机向右滑四屏，**勾选**条款和条件，点击**开始**，点击**打开HP Smart**

![_21-1679301399138.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88126i0B04825D259480D2/image-size/medium?v=v2&px=400 "_21-1679301399138.png")![_22-1679301399141.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88125i7DC9FB20DC4683DD/image-size/medium?v=v2&px=400 "_22-1679301399141.png")![_23-1679301399143.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88124i5F162F8DF0E76346/image-size/medium?v=v2&px=400 "_23-1679301399143.png")![_24-1679301399146.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88127iD10194334940A8AF/image-size/medium?v=v2&px=400 "_24-1679301399146.png")![_25-1679301399152.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88129i062A484B50E694E3/image-size/medium?v=v2&px=400 "_25-1679301399152.png")![_26-1679301399157.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88128i1C54CD18C74A2C42/image-size/medium?v=v2&px=400 "_26-1679301399157.png")

11 至此设置打印机无线连接步骤已全部完成

![_27-1679301399166.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88132i96342E23C8CC356B/image-size/medium?v=v2&px=400 "_27-1679301399166.png")

步骤二：安卓手机打印文件和照片

**注意：安卓手机需要在应用商店或应用宝里下载HP Smart、HP打印服务插件和WPS Office三个App**

**打印PDF文件**

1 比如说PDF文件在微信里，打开微信，找到要打印的PDF文件并打开，点击**右上角三个点**，点击**选择其他应用打开**，选择**WPS Office**，点击**仅一次**

![_28-1679301399171.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88131i1C0582E82E543E54/image-size/medium?v=v2&px=400 "_28-1679301399171.png")![_29-1679301399173.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88130i2D5B2937A27A3A37/image-size/medium?v=v2&px=400 "_29-1679301399173.png")![_30-1679301399177.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88135iC8C92FE1F98CC6D9/image-size/medium?v=v2&px=400 "_30-1679301399177.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_31-1679301399180.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88133i0CED56F45CD78A3C/image-size/medium?v=v2&px=400 "_31-1679301399180.png")![_32-1679301399184.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88134i3612C5E65EF68935/image-size/medium?v=v2&px=400 "_32-1679301399184.png")![_33-1679301399188.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88136i4797567CB213D1B5/image-size/medium?v=v2&px=400 "_33-1679301399188.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标，显示**打印作业已成功提交到打印机**，等待打印完成即可

![_34-1679301399192.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88137iEB025B866F76A24B/image-size/medium?v=v2&px=400 "_34-1679301399192.png")![_35-1679301399197.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88138iDE5D3CCB55D20C7D/image-size/medium?v=v2&px=400 "_35-1679301399197.png")![_36-1679301399199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88140iB4A1AB25F06EB108/image-size/medium?v=v2&px=400 "_36-1679301399199.png")![_37-1679301399203.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88141i5F592D82AE656991/image-size/medium?v=v2&px=400 "_37-1679301399203.png")![_38-1679301399205.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88139i804F80786B49A730/image-size/medium?v=v2&px=400 "_38-1679301399205.png")![_39-1679301399211.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88143i71C36EF7ACCBC244/image-size/medium?v=v2&px=400 "_39-1679301399211.png")

**打印WORD文件**

1 比如说WORD文件在微信里，打开微信，找到要打印的WORD文件并打开，点击**右上角三个点**，点击**选择其他应用打开**，选择**WPS Office**，点击**仅一次**

![_40-1679301399215.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88144i4767C10945D63986/image-size/medium?v=v2&px=400 "_40-1679301399215.png")![_41-1679301399218.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88142i7A1260F98DC3BEC7/image-size/medium?v=v2&px=400 "_41-1679301399218.png")![_42-1679301399222.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88147iC55D53764E107BF5/image-size/medium?v=v2&px=400 "_42-1679301399222.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_43-1679301399225.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88145iCE469020C691A0D1/image-size/medium?v=v2&px=400 "_43-1679301399225.png")![_44-1679301399229.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88146i806B1585752590E7/image-size/medium?v=v2&px=400 "_44-1679301399229.png")![_45-1679301399233.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88149i90611D234043F446/image-size/medium?v=v2&px=400 "_45-1679301399233.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标，显示**打印作业已成功提交到打印机**，等待打印完成即可

![_46-1679301399238.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88151iAFE2B8ED67FA958D/image-size/medium?v=v2&px=400 "_46-1679301399238.png")![_47-1679301399243.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88148i233F1A3FDFEACB0B/image-size/medium?v=v2&px=400 "_47-1679301399243.png")![_48-1679301399245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88152i9D52DDFE828461BE/image-size/medium?v=v2&px=400 "_48-1679301399245.png")![_49-1679301399249.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88153i563A23C4FCBCC25B/image-size/medium?v=v2&px=400 "_49-1679301399249.png")![_50-1679301399251.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88154i90EC3AE32E07A561/image-size/medium?v=v2&px=400 "_50-1679301399251.png")![_51-1679301399256.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88155iF6C14B39098C0616/image-size/medium?v=v2&px=400 "_51-1679301399256.png")

**打印照片**

1 打开HP Smart，点击**打印照片**，选择**要打印的照片**

![_52-1679301399266.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88157iDEDF29B151C9B5C7/image-size/medium?v=v2&px=400 "_52-1679301399266.png")![_53-1679301399272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88156iF646693925A9D227/image-size/medium?v=v2&px=400 "_53-1679301399272.png")![_54-1679301399276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88158i62EB280FF989B63C/image-size/medium?v=v2&px=400 "_54-1679301399276.png")

2 点击**打印**，调整打印设置选项，调整打印设置后再次点击**打印**图标

![_55-1679301399280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88161iAA1EDD36504D74DE/image-size/medium?v=v2&px=400 "_55-1679301399280.png")![_56-1679301399283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88159i9C130104C13DE0C8/image-size/medium?v=v2&px=400 "_56-1679301399283.png")

**打印EXCEL文件**

1 首先找到需要打印的Excel文件所在路径，比如微信、QQ、钉钉里

![_57-1679301399288.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88162i4499BBAE07BDFCC4/image-size/medium?v=v2&px=400 "_57-1679301399288.png")

2 打开Excel文件，点击**右上角三个点**，点击**选择其他应用打开**

![_58-1679301399292.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88163i4CDCA9013245B7BC/image-size/medium?v=v2&px=400 "_58-1679301399292.png")

3 选择**WPS Office**，点击**仅一次**

![_59-1679301399298.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88165i92B8E442C590BF11/image-size/medium?v=v2&px=400 "_59-1679301399298.png")

4 点击下方**工具**选项，点击**文件**，选择**打印**

![_60-1679301399302.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88167i499F4C8648A0EED3/image-size/medium?v=v2&px=400 "_60-1679301399302.png")![_61-1679301399306.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88168i4DA0287C5ADCB0C5/image-size/medium?v=v2&px=400 "_61-1679301399306.png")

5 点击**更多打印方式**，在打印设置里调整**打印内容**和**页面设置**，调整后点击**打印**

![_62-1679301399310.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88166i30759F96C10535DB/image-size/medium?v=v2&px=400 "_62-1679301399310.png")![_63-1679301399312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88169iFBC8860840028380/image-size/medium?v=v2&px=400 "_63-1679301399312.png")![_64-1679301399316.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88170i87500D09EAC7A042/image-size/medium?v=v2&px=400 "_64-1679301399316.png")

6 点击**系统打印服务**，选择**您自己的打印机型号**，点击右上角**打印**图标进行打印

![_65-1679301399318.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88171i78F623FE8E87C0CC/image-size/medium?v=v2&px=400 "_65-1679301399318.png")![_66-1679301399322.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88172i024EFB5A2D096F1B/image-size/medium?v=v2&px=400 "_66-1679301399322.png")

# ✅【使用指南】惠普打印机LaserJet Tank 2606sdw 如何使用安卓手机实现微信云打印功能

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1222175](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin-gong-neng/ta-p/1222175)*

LaserJet Tank 2606sdw 如何使用安卓手机实现微信云打印功能

**操作方法：**

步骤一：安卓手机设置无线方法

1 安卓手机请在应用商店或应用宝里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_0-1679302851375.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88192i27E0E352A90AF8CB/image-size/medium?v=v2&px=400 "_0-1679302851375.png")

2 进入HP Smart App后点击**全部接受**，正在连接到HP服务…

![_1-1679302851392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88191i2AA892F33E25A4F9/image-size/medium?v=v2&px=400 "_1-1679302851392.png")

3 点击**设置新打印机**，选择**Wi-Fi**，点击**继续**

![_2-1679302851409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88193i4147220CA9AA884A/image-size/medium?v=v2&px=400 "_2-1679302851409.png")![_3-1679302851412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88194iA76ACD1CE6332D21/image-size/medium?v=v2&px=400 "_3-1679302851412.png")![_4-1679302851418.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88196i91411B68FF38C816/image-size/medium?v=v2&px=400 "_4-1679302851418.png")

4 使用位置数据点击**确定**，是否允许“HP Smart”获取设备的定位信息点击**仅在使用中允许**

![_5-1679302851427.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88195i062243D0E762A976/image-size/medium?v=v2&px=400 "_5-1679302851427.png")![_6-1679302851432.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88199i0028E8515B5BB650/image-size/medium?v=v2&px=400 "_6-1679302851432.png")

5 点击搜索到的**2606 LaserJet Tank** 信号，输入**Wi-Fi密码**并点击**继续**

![_7-1679302851435.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88197i720975822885E66B/image-size/medium?v=v2&px=400 "_7-1679302851435.png")![_8-1679302851439.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88198i696147C0BC9DB878/image-size/medium?v=v2&px=400 "_8-1679302851439.png")

6 正在将打印机连接到Wi-Fi，提示**按打印机上闪烁的“信息”按钮**，此时需到打印机上按一下**信息**按钮，以此来完成打印机的无线连接

![_9-1679302851442.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88201iA0E670EB5A96D7DD/image-size/medium?v=v2&px=400 "_9-1679302851442.png")![_10-1679302851446.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88200i1D5728B1CB506113/image-size/medium?v=v2&px=400 "_10-1679302851446.png")![_11-1679302851450.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88202iCCEBF30A31CC4F3F/image-size/medium?v=v2&px=400 "_11-1679302851450.png")

7 打印机已连接到Wi-Fi点击**继续**，互连打印服务点击**继续**

![_12-1679302851453.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88203i66DF7D4EE0B46092/image-size/medium?v=v2&px=400 "_12-1679302851453.png")![_13-1679302851455.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88205i7119F9498B22A69D/image-size/medium?v=v2&px=400 "_13-1679302851455.png")

8 选择**中国**，点击**继续**，创建或登录HP帐号需要使用邮箱地址选择**暂时跳过**，打印机更新里有**自动更新（推荐）**和**通知**两个选项（可按个人习惯选择），选择后点击**应用**，“设置完成-开始打印吧！”界面可点击**跳过打印页面**

![_14-1679302851459.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88204i96821878458C0074/image-size/medium?v=v2&px=400 "_14-1679302851459.png")![_15-1679302851468.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88208i722389B9E03D20DD/image-size/medium?v=v2&px=400 "_15-1679302851468.png")![_16-1679302851472.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88206i42C4A97D98783468/image-size/medium?v=v2&px=400 "_16-1679302851472.png")![_17-1679302851493.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88207iE95D1C98C094FACF/image-size/medium?v=v2&px=400 "_17-1679302851493.png")

9 显示HP打印服务插件缺失，点击**继续**，跳转**应用商店进行下载安装**

![_18-1679302851498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88209i184441C9B08DA904/image-size/medium?v=v2&px=400 "_18-1679302851498.png")![_19-1679302851519.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88210i32119B19352907ED/image-size/medium?v=v2&px=400 "_19-1679302851519.png")![_20-1679302851533.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88211iF3580245E351E119/image-size/medium?v=v2&px=400 "_20-1679302851533.png")

10 **打开**下载完成的HP打印服务插件，手机向右滑四屏，**勾选**条款和条件，点击**开始**，点击**打开HP Smart**

![_21-1679302851545.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88214i2B7F7541AE0456EF/image-size/medium?v=v2&px=400 "_21-1679302851545.png")![_22-1679302851548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88212i8BD186BB1B437B32/image-size/medium?v=v2&px=400 "_22-1679302851548.png")![_23-1679302851551.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88213iDA2A4FA0C6B30ED8/image-size/medium?v=v2&px=400 "_23-1679302851551.png")![_24-1679302851554.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88215i16515D63E2BF9461/image-size/medium?v=v2&px=400 "_24-1679302851554.png")![_25-1679302851562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88216i7555BF9C3DF4F5D4/image-size/medium?v=v2&px=400 "_25-1679302851562.png")![_26-1679302851568.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88217i862BA81AB7F55448/image-size/medium?v=v2&px=400 "_26-1679302851568.png")

11 至此设置打印机无线连接步骤已全部完成

![_27-1679302851577.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88220iDB7E68CCF67F47D0/image-size/medium?v=v2&px=400 "_27-1679302851577.png")

步骤二：打印带有二维码的信息页

1 打开HP Smart App，点击**HP LaserJet Tank MFP 2606sdw**图标，跳转界面后点击**高级设置**

![_28-1679302851584.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88219iBB0DA043BFB240FC/image-size/medium?v=v2&px=400 "_28-1679302851584.png")![_29-1679302851587.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88218iB0BD724F95E9E61F/image-size/medium?v=v2&px=400 "_29-1679302851587.png")

2 进入打印机Web主页，点击**右上角三个横线**，选择**HP Web服务**，选择**Web服务设置**

![_30-1679302851592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88222i27C91BF37083DCF2/image-size/medium?v=v2&px=400 "_30-1679302851592.png")![_31-1679302851596.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88223i5A4698F0AA610657/image-size/medium?v=v2&px=400 "_31-1679302851596.png")![_32-1679302851600.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88221i8CADCB7E49279A9F/image-size/medium?v=v2&px=400 "_32-1679302851600.png")

3 提示<重要说明>点击**确定**，显示安全警告点击**继续**，若操作过程中提示输入**用户名和密码**，用户名为**admin**，**密码**可以在打印出来的信息报告上查找，**打印机的PIN码就是密码**

![_33-1679302851606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88224i4DE19BF817BD77E3/image-size/medium?v=v2&px=400 "_33-1679302851606.png")![_34-1679302851611.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88227i04CFFDF0553661D6/image-size/medium?v=v2&px=400 "_34-1679302851611.png")![_35-1679302851616.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88226i64655ED0031C0869/image-size/medium?v=v2&px=400 "_35-1679302851616.png")

4-1 通过打印出来的信息报告上查找**密码**，**打印机的PIN码就是密码**

**注意：**打印报告方法为打印机就绪状态下，按一下**信息**按钮即可打印出来信息报告

![_36-1679302851642.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88229i2032727B5BD712E7/image-size/medium?v=v2&px=400 "_36-1679302851642.png")![_37-1679302851663.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88228i93839CBB0033B0D9/image-size/medium?v=v2&px=400 "_37-1679302851663.png")

4-2 同时也可以打开打印机上盖，在打印机上盖盖板上贴有标签，上面有显示**PIN码**，**这个PIN码就是密码**

![_38-1679302851720.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88230iC3845615D4A4C191/image-size/medium?v=v2&px=400 "_38-1679302851720.png")

5 进入Web服务设置界面后会看到**Web服务状态**、**Internet连接状态**还有**打印机连接到HP Connected状态**，点击**打印信息表**

![_39-1679302851725.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88232i6F019978F98FB5EC/image-size/medium?v=v2&px=400 "_39-1679302851725.png")

6 打印出来带有二维码的信息页如下图所示

![_40-1679302851760.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88233i591B996A60B6E783/image-size/medium?v=v2&px=400 "_40-1679302851760.png")

步骤三：微信打印文档和照片

微信打印文档

1 打开微信**扫一扫**，扫描一下刚刚打印出来带有二维码的信息页

![_41-1679302851763.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88231iC81EF6E3DB8741F4/image-size/medium?v=v2&px=400 "_41-1679302851763.png")![_42-1679302851780.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88236i3B30ED8145E2B7D9/image-size/medium?v=v2&px=400 "_42-1679302851780.png")

2 扫描二维码后提示**绑定打印机**，点击**开始打印**

![_43-1679302851786.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88235i08766DF757184CE4/image-size/medium?v=v2&px=400 "_43-1679302851786.png")![_44-1679302851788.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88234i04A041A2FBC1F3CF/image-size/medium?v=v2&px=400 "_44-1679302851788.png")

3 选择**文档打印**，选择**从聊天记录中选择**，选择**文件传输助手（找到自己要打印文件位置即可）**

![_45-1679302851798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88239i0261267335721C35/image-size/medium?v=v2&px=400 "_45-1679302851798.png")![_46-1679302851808.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88238i03EBAC60B884BAED/image-size/medium?v=v2&px=400 "_46-1679302851808.png")![_47-1679302851810.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88237i9F479C7209E55F2C/image-size/medium?v=v2&px=400 "_47-1679302851810.png")

4 选择**要打印的文件**，点击右下方**确定**，点击**打印**

![_48-1679302851814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88241iA55614F48C8B4DB5/image-size/medium?v=v2&px=400 "_48-1679302851814.png")![_49-1679302851818.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88242i9B315A983A110957/image-size/medium?v=v2&px=400 "_49-1679302851818.png")

5 打印结果通知点击**允许**，正在打印，请耐心等待…

![_50-1679302851821.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88240i63C5B180AC810A40/image-size/medium?v=v2&px=400 "_50-1679302851821.png")![_51-1679302851828.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88243i6AEA200BC58B827E/image-size/medium?v=v2&px=400 "_51-1679302851828.png")

微信打印照片

1 选择**照片打印**，点击**从手机相册中选择**

![_52-1679302851839.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88244iB777A41463AE28B3/image-size/medium?v=v2&px=400 "_52-1679302851839.png")![_53-1679302851849.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88245i6A6BD8C13C106335/image-size/medium?v=v2&px=400 "_53-1679302851849.png")

2 勾选**要打印的图片**，点击下方**原图**，点击右上角**完成**

![_54-1679302851852.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88246iB5E67C5338D124DA/image-size/medium?v=v2&px=400 "_54-1679302851852.png")![_55-1679302851856.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88247iD05BA8E7B0A0A72A/image-size/medium?v=v2&px=400 "_55-1679302851856.png")

3 打印结果通知点击**允许**，正在打印，请耐心等待…

![_56-1679302851860.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88248i7920FD6865738778/image-size/medium?v=v2&px=400 "_56-1679302851860.png")![_57-1679302851868.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88249i2EC88E2D2AC024F5/image-size/medium?v=v2&px=400 "_57-1679302851868.png")

# ✅【使用指南】惠普打印机LaserJet Pro MFP 3104fdw 如何在打印机面板上设置无线连...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-zai-da-yin-ji-mian-ban-shang-she-zhi-wu-xian-lian-jie/ta-p/1221313](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-zai-da-yin-ji-mian-ban-shang-she-zhi-wu-xian-lian-jie/ta-p/1221313)*

HP LaserJet Pro MFP 3104fdw 如何在打印机面板上设置无线连接

**操作方法：**

1. 从屏幕顶端，**轻触或向下滑动选项卡**以打开仪表板，然后轻触**设置**。

![_0-1678962115901.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87871i49417D167DB8399F/image-size/medium?v=v2&px=400 "_0-1678962115901.png")![_1-1678962116094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87870i6A889DB604074266/image-size/medium?v=v2&px=400 "_1-1678962116094.png")

1. 轻触**网络设置**。

![_2-1678962116249.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87869iAFA972AC19C5B828/image-size/medium?v=v2&px=400 "_2-1678962116249.png")

1. 依次轻触**无线设置**—**无线设置向导**。

![_3-1678962116437.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87874iFAFFB35FCEA2E62D/image-size/medium?v=v2&px=400 "_3-1678962116437.png")![_4-1678962116608.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87873i8AC03F4C866F1410/image-size/medium?v=v2&px=400 "_4-1678962116608.png")

1. 按照屏幕上的说明，选择**需要加入的网络名称**，输入**Wi-Fi密码**，将您的打印机连接到**Wi-Fi网络**。

![_5-1678962116740.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87872i579E7EA54A4A6C75/image-size/medium?v=v2&px=400 "_5-1678962116740.png")![_6-1678962116833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87875iDCE4637708EEF564/image-size/medium?v=v2&px=400 "_6-1678962116833.png")![_7-1678962116965.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87876i3A319AB13853AE06/image-size/medium?v=v2&px=400 "_7-1678962116965.png")![_8-1678962117112.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87877iAB7F0E5837C108A5/image-size/medium?v=v2&px=400 "_8-1678962117112.png")

1. 控制面板将显示**Wi-Fi图标**的状态。

![_9-1678962117246.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87878i27864E40CD2F6C5A/image-size/medium?v=v2&px=400 "_9-1678962117246.png")![_10-1678962117408.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87879i3FF64F54DB453976/image-size/medium?v=v2&px=400 "_10-1678962117408.png")

# ✅【使用指南】惠普打印机LaserJet Tank 2606sdw 如何使用安卓手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1221394](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Tank-2606sdw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1221394)*

LaserJet Tank 2606sdw 如何使用安卓手机打印

本文讲述内容为安卓手机设置无线并打印PDF、WORD、EXCEL和照片方法。

**注意：**需在手机应用商城下载**HP Smart**、**HP打印服务插件**和**WPS Office**三个App

**操作方法：**

步骤一：安卓手机设置无线方法

1 安卓手机请在应用商店或应用宝里下载**HP Smart**，然后打开下载完成的**HP Smart App**

![_0-1678962342197.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87880i2A4D5786213D972A/image-size/medium?v=v2&px=400 "_0-1678962342197.png")

2 进入HP Smart App后点击**全部接受**，正在连接到HP服务…

![_1-1678962342206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87881i8673CBD87F2CA530/image-size/medium?v=v2&px=400 "_1-1678962342206.png")

3 点击**设置新打印机**，选择**Wi-Fi**，点击**继续**

![_2-1678962342221.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87882iA76CBC94BED64E64/image-size/medium?v=v2&px=400 "_2-1678962342221.png")![_3-1678962342224.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87883i0085E681312AE518/image-size/medium?v=v2&px=400 "_3-1678962342224.png")![_4-1678962342229.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87884i207B2E5623AB87BC/image-size/medium?v=v2&px=400 "_4-1678962342229.png")

4 使用位置数据点击**确定**，是否允许“HP Smart”获取设备的定位信息点击**仅在使用中允许**

![_5-1678962342234.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87885iCDAE6526EFE61DC5/image-size/medium?v=v2&px=400 "_5-1678962342234.png")![_6-1678962342239.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87887i152AA36A2C038D5E/image-size/medium?v=v2&px=400 "_6-1678962342239.png")

5 点击搜索到的**2606 LaserJet Tank** 信号，输入**Wi-Fi密码**并点击**继续**

![_7-1678962342242.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87886i01417D151FB705CB/image-size/medium?v=v2&px=400 "_7-1678962342242.png")![_8-1678962342245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87888iFEF3075FF5C46B0F/image-size/medium?v=v2&px=400 "_8-1678962342245.png")

6 正在将打印机连接到Wi-Fi，提示**按打印机上闪烁的“信息”按钮**，此时需到打印机上按一下**信息**按钮，以此来完成打印机的无线连接

![_9-1678962342248.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87890iE4666C6C056BA176/image-size/medium?v=v2&px=400 "_9-1678962342248.png")![_10-1678962342251.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87891i649C5EF38C82E11D/image-size/medium?v=v2&px=400 "_10-1678962342251.png")![_11-1678962342255.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87889i1ED22FD2490B89B2/image-size/medium?v=v2&px=400 "_11-1678962342255.png")

7 打印机已连接到Wi-Fi点击**继续**，互连打印服务点击**继续**

![_12-1678962342258.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87893i349A09F68104AB72/image-size/medium?v=v2&px=400 "_12-1678962342258.png")![_13-1678962342260.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87892i3F0EB8ED6649A0CE/image-size/medium?v=v2&px=400 "_13-1678962342260.png")

8 选择**中国**，点击**继续**，创建或登录HP帐号需要使用邮箱地址选择**暂时跳过**，打印机更新里有**自动更新（推荐）**和**通知**两个选项（可按个人习惯选择），选择后点击**应用**，“设置完成-开始打印吧！”界面可点击**跳过打印页面**

![_14-1678962342264.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87894iB8CBB3C882D2BF8E/image-size/medium?v=v2&px=400 "_14-1678962342264.png")![_15-1678962342272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87897i996A0A98A97DA757/image-size/medium?v=v2&px=400 "_15-1678962342272.png")![_16-1678962342275.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87895i6455DA952454D181/image-size/medium?v=v2&px=400 "_16-1678962342275.png")![_17-1678962342280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87896iC90830B930F268E6/image-size/medium?v=v2&px=400 "_17-1678962342280.png")

9 显示HP打印服务插件缺失，点击**继续**，跳转**应用商店进行下载安装**

![_18-1678962342283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87898i443BD3DFE83511C6/image-size/medium?v=v2&px=400 "_18-1678962342283.png")![_19-1678962342287.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87899i261FC4BD4B4F0B9B/image-size/medium?v=v2&px=400 "_19-1678962342287.png")![_20-1678962342299.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87900i2721959700A0FE9F/image-size/medium?v=v2&px=400 "_20-1678962342299.png")

10 **打开**下载完成的HP打印服务插件，手机向右滑四屏，**勾选**条款和条件，点击**开始**，点击**打开HP Smart**

![_21-1678962342329.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87903iE6DD5B2169866CC7/image-size/medium?v=v2&px=400 "_21-1678962342329.png")![_22-1678962342332.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87902iC425E53BD8DD960D/image-size/medium?v=v2&px=400 "_22-1678962342332.png")![_23-1678962342334.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87901i4704800ACAC487E9/image-size/medium?v=v2&px=400 "_23-1678962342334.png")![_24-1678962342337.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87904i8C94964BD9946B3E/image-size/medium?v=v2&px=400 "_24-1678962342337.png")![_25-1678962342344.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87905i15020AD699C65A78/image-size/medium?v=v2&px=400 "_25-1678962342344.png")![_26-1678962342349.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87906iEBDE2E205CFB1CEC/image-size/medium?v=v2&px=400 "_26-1678962342349.png")

11 至此设置打印机无线连接步骤已全部完成

![_27-1678962342358.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87909i1DF704E9DA1A0684/image-size/medium?v=v2&px=400 "_27-1678962342358.png")

步骤二：安卓手机打印文件和照片

**注意：安卓手机需要在应用商店或应用宝里下载HP Smart、HP打印服务插件和WPS Office三个App**

**打印PDF文件**

1 比如说PDF文件在微信里，打开微信，找到要打印的PDF文件并打开，点击**右上角三个点**，点击**选择其他应用打开**，选择**WPS Office**，点击**仅一次**

![_28-1678962342364.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87907i56863D1224A3AE35/image-size/medium?v=v2&px=400 "_28-1678962342364.png")![_29-1678962342366.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87908iA42CFDED0A26A372/image-size/medium?v=v2&px=400 "_29-1678962342366.png")![_30-1678962342371.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87912iDC6D6F2A72A432B0/image-size/medium?v=v2&px=400 "_30-1678962342371.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_31-1678962342374.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87910i5DE3AE3E14759D4E/image-size/medium?v=v2&px=400 "_31-1678962342374.png")![_32-1678962342378.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87911i0A49C28DD4AC5328/image-size/medium?v=v2&px=400 "_32-1678962342378.png")![_33-1678962342381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87913i602633E70F3D8FB9/image-size/medium?v=v2&px=400 "_33-1678962342381.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标，显示**打印作业已成功提交到打印机**，等待打印完成即可

![_34-1678962342387.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87915i33F3556AFAAE1787/image-size/medium?v=v2&px=400 "_34-1678962342387.png")![_35-1678962342392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87914i49B2F4A53BF62B5F/image-size/medium?v=v2&px=400 "_35-1678962342392.png")![_36-1678962342394.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87916i59CDF75D4015BDF8/image-size/medium?v=v2&px=400 "_36-1678962342394.png")![_37-1678962342398.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87918iE324434A3D62ACE5/image-size/medium?v=v2&px=400 "_37-1678962342398.png")![_38-1678962342400.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87917i059B3F5FB3D129D4/image-size/medium?v=v2&px=400 "_38-1678962342400.png")![_39-1678962342406.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87921i2ACA3B28CCD0523A/image-size/medium?v=v2&px=400 "_39-1678962342406.png")

**打印WORD文件**

1 比如说WORD文件在微信里，打开微信，找到要打印的WORD文件并打开，点击**右上角三个点**，点击**选择其他应用打开**，选择**WPS Office**，点击**仅一次**

![_40-1678962342411.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87920iACA66EAC7364D60B/image-size/medium?v=v2&px=400 "_40-1678962342411.png")![_41-1678962342413.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87919i7CF659D3A4710CD3/image-size/medium?v=v2&px=400 "_41-1678962342413.png")![_42-1678962342417.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87923iAAAFEB44244CDB70/image-size/medium?v=v2&px=400 "_42-1678962342417.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_43-1678962342420.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87922i5CB66460B72DE998/image-size/medium?v=v2&px=400 "_43-1678962342420.png")![_44-1678962342424.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87924i11D518C6965107BC/image-size/medium?v=v2&px=400 "_44-1678962342424.png")![_45-1678962342427.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87925i15CC89E65D69D521/image-size/medium?v=v2&px=400 "_45-1678962342427.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标，显示**打印作业已成功提交到打印机**，等待打印完成即可

![_46-1678962342432.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87926iC4F37E0C3BBA4223/image-size/medium?v=v2&px=400 "_46-1678962342432.png")![_47-1678962342438.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87927iD703EAB572DC41B9/image-size/medium?v=v2&px=400 "_47-1678962342438.png")![_48-1678962342440.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87930iC71F52A031437168/image-size/medium?v=v2&px=400 "_48-1678962342440.png")![_49-1678962342444.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87928i444D4E33122E9581/image-size/medium?v=v2&px=400 "_49-1678962342444.png")![_50-1678962342446.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87929i773D7BDD6EFEA81E/image-size/medium?v=v2&px=400 "_50-1678962342446.png")![_51-1678962342452.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87931iC04F10B7D2F6E3B7/image-size/medium?v=v2&px=400 "_51-1678962342452.png")

**打印照片**

1 打开HP Smart，点击**打印照片**，选择**要打印的照片**

![_52-1678962342461.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87933i6A15D343DD47D9D5/image-size/medium?v=v2&px=400 "_52-1678962342461.png")![_53-1678962342467.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87932i747499BE438F5A97/image-size/medium?v=v2&px=400 "_53-1678962342467.png")![_54-1678962342472.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87936i52FB4E51154A8F81/image-size/medium?v=v2&px=400 "_54-1678962342472.png")

2 点击**打印**，调整打印设置选项，调整打印设置后再次点击**打印**图标

![_55-1678962342475.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87935iA69C11084E2ED606/image-size/medium?v=v2&px=400 "_55-1678962342475.png")![_56-1678962342478.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87934i792DE263A98249D1/image-size/medium?v=v2&px=400 "_56-1678962342478.png")

**打印EXCEL文件**

1 首先找到需要打印的Excel文件所在路径，比如微信、QQ、钉钉里

![_57-1678962342484.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87937iB7A6025D5633A527/image-size/medium?v=v2&px=400 "_57-1678962342484.png")

2 打开Excel文件，点击**右上角三个点**，点击**选择其他应用打开**

![_58-1678962342488.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87938i957B4F235EC8EF21/image-size/medium?v=v2&px=400 "_58-1678962342488.png")

3 选择**WPS Office**，点击**仅一次**

![_59-1678962342494.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87939i3D88AB0011393449/image-size/medium?v=v2&px=400 "_59-1678962342494.png")

4 点击下方**工具**选项，点击**文件**，选择**打印**

![_60-1678962342498.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87940i176685A4B2C4DFE1/image-size/medium?v=v2&px=400 "_60-1678962342498.png")![_61-1678962342503.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87941i3D5F429A996DE705/image-size/medium?v=v2&px=400 "_61-1678962342503.png")

5 点击**更多打印方式**，在打印设置里调整**打印内容**和**页面设置**，调整后点击**打印**

![_62-1678962342506.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87942iA7E799C3B21371C0/image-size/medium?v=v2&px=400 "_62-1678962342506.png")![_63-1678962342509.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87944iB17D4FEFD7228F30/image-size/medium?v=v2&px=400 "_63-1678962342509.png")![_64-1678962342512.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87943iDCF5BE97754DFAC6/image-size/medium?v=v2&px=400 "_64-1678962342512.png")

6 点击**系统打印服务**，选择**您自己的打印机型号**，点击右上角**打印**图标进行打印

![_65-1678962342515.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87945i3ECB8C22DAFF4408/image-size/medium?v=v2&px=400 "_65-1678962342515.png")![_66-1678962342519.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87947iA3C54910994B007D/image-size/medium?v=v2&px=400 "_66-1678962342519.png")

# ✅【使用指南】惠普打印机LaserJet Pro MFP 3104fdw 如何使用安卓手机实现微信云打...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1221203](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-shi-yong-an-zhuo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1221203)*

HP LaserJet Pro MFP 3104fdw 如何使用安卓手机实现微信云打印

**注意：**将打印机连接至无线网络

**操作方法：**

步骤一：设置微信云打印

1.将打印机连接上网络后，在打印机显示屏的主屏幕上，轻触 Wi-Fi图标，可显示IP地址。

![_0-1678950646553.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87780i410178142F94A864/image-size/medium?v=v2&px=400 "_0-1678950646553.png")![_1-1678950646668.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87779i42DAC9F666FCC8D7/image-size/medium?v=v2&px=400 "_1-1678950646668.png")

2.在手机中打开浏览器，在搜索框**输入IP地址**，访问此网页。点击**确定**继续前往打印机设置。输入打印机的PIN码。（PIN码位于打印机的耗材检修区）

![_2-1678950646672.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87778i7B22BF03E6C72CCC/image-size/large?v=v2&px=999 "_2-1678950646672.jpeg")![_3-1678950646676.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87782iAE4EDF6A5F0C6980/image-size/large?v=v2&px=999 "_3-1678950646676.png")![_4-1678950646680.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87781iAE3822557A2CB4F0/image-size/large?v=v2&px=999 "_4-1678950646680.jpeg")

3.打开EWS页面，点击标签页**Web服务—Web服务设置—打印机配对—开始配对。等待加载。**

![_5-1678950646686.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87783i3CBDDA4508BAA94E/image-size/large?v=v2&px=999 "_5-1678950646686.png")![_6-1678950646694.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87785i1CF2BB40EE86A05B/image-size/large?v=v2&px=999 "_6-1678950646694.png")![_7-1678950646698.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87784i668544B5318F0E6C/image-size/large?v=v2&px=999 "_7-1678950646698.jpeg")

4.打印机屏幕上显示出配对码，点击手机中的网址，开始设置。

![_8-1678950646716.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87786i47959A97A6C402A5/image-size/large?v=v2&px=999 "_8-1678950646716.png")![_9-1678950646724.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87787i237BB022D696C73F/image-size/large?v=v2&px=999 "_9-1678950646724.png")

5.点击继续。

![_10-1678950646731.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87788i8128154189AD3201/image-size/large?v=v2&px=999 "_10-1678950646731.png")

6.如有HP账户请直接登录，未注册过HP账户的请点击注册，按照提示完成注册后登录。

![_11-1678950646740.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87789iF418F48238818AC4/image-size/large?v=v2&px=999 "_11-1678950646740.jpeg")

7.登录后请选择如何设置打印机，点击继续。

![_12-1678950646749.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87790i2627FA8FC3492F75/image-size/large?v=v2&px=999 "_12-1678950646749.png")![_13-1678950646758.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87791i697669E3D6903863/image-size/large?v=v2&px=999 "_13-1678950646758.png")

8.选择全部接受。

![_14-1678950646771.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87792iB784FE521E43429C/image-size/large?v=v2&px=999 "_14-1678950646771.jpeg")![_15-1678950646782.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87796i88FD40CEB14CC79C/image-size/large?v=v2&px=999 "_15-1678950646782.png")

9.选择确认并继续。

![_16-1678950646793.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87795i57B824EB3F486708/image-size/large?v=v2&px=999 "_16-1678950646793.jpeg")![_17-1678950646802.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87793i6EC661DF1F8D9174/image-size/large?v=v2&px=999 "_17-1678950646802.png")

10.输入打印机屏幕上的配对码，点击继续。提示配对成功。

![_18-1678950646808.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87798i5638B8BE58129597/image-size/large?v=v2&px=999 "_18-1678950646808.jpeg")![_19-1678950646812.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87797iA9FE9994D1793884/image-size/large?v=v2&px=999 "_19-1678950646812.jpeg")

11.点击跳过，等待连接，完成打印机设置，此时打印机会自动打印出信息页，可以看到操作说明指南以及二维码。

![_20-1678950646820.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87799iE1FBCE5110AB2D1A/image-size/large?v=v2&px=999 "_20-1678950646820.png")![_21-1678950646824.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87800i0E2E6948BD959CBC/image-size/large?v=v2&px=999 "_21-1678950646824.jpeg")![_22-1678950646829.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87801i2EAB31CE95DFA857/image-size/large?v=v2&px=999 "_22-1678950646829.jpeg")![_23-1678950646886.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87802i12758C671EAA7D3C/image-size/large?v=v2&px=999 "_23-1678950646886.png")

12.打开微信**点击扫一扫**，扫描web信息页上的**二维码**。

![_24-1678950646888.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87803i13AFD6F43B1E6E91/image-size/large?v=v2&px=999 "_24-1678950646888.png")

1. 扫码后会自动打开**微信小程序—惠普云打印**，出现绑定界面，点击**绑定**打印机，绑定成功后点击开始打印。

![_25-1678950646895.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87804iDD38DDA3E37E6F2C/image-size/large?v=v2&px=999 "_25-1678950646895.png")

1. 进入云打印主界面，可以看到**文档打印**、**图片打印**、**百度网盘打印**等打印功能选项。

![_26-1678950646905.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87805i0BF76B2B0D0D10E7/image-size/large?v=v2&px=999 "_26-1678950646905.png")

步骤二：使用微信云打印

**图片打印**

1.点击照片打印，有多个图片来源选项，这里我们以相册中的图片为例。

![_27-1678950646940.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87808i785C5DC2D31A561B/image-size/large?v=v2&px=999 "_27-1678950646940.png")![_28-1678950646951.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87807iFDA195748B4022C3/image-size/large?v=v2&px=999 "_28-1678950646951.png")

2.在相册中选择需要打印的图片，进入打印设置界面，在下方可以设置**打印参数**如纸张尺寸、份数（灰色选项不可选），确认设置无误**点击打印**。

![_29-1678950646957.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87806i414BE45B3365FD0B/image-size/large?v=v2&px=999 "_29-1678950646957.png")![_30-1678950646963.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87809i1BBEBE7C90D16CCE/image-size/large?v=v2&px=999 "_30-1678950646963.png")

3.提交打印任务后等待任务上传，由于云打印功能通过连接远程服务器进行打印，打印需要一段时间，**无需在此页面等待**打印完成。

![_31-1678950646975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87810iAD80F5131E8E7D69/image-size/large?v=v2&px=999 "_31-1678950646975.png")

4.打印完成后微信会自动收到**服务通知**提示。如需查看打印进度或查看打印历史情况，在云打印主页点击**打印任务图标**可以查看打印状态以及最近打印任务记录。

![_32-1678950646989.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87811i9DCC23DB76224A6F/image-size/large?v=v2&px=999 "_32-1678950646989.png")![_33-1678950646998.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87812iA7D345FA468BD7A1/image-size/large?v=v2&px=999 "_33-1678950646998.png")

**文档打印**

1.点击文档打印，一般选择**从聊天记录选择**，如使用百度网盘，也可以选到绑定网盘中的文件进行打印。

![_34-1678950647013.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87814iE37D3E0F520BD609/image-size/large?v=v2&px=999 "_34-1678950647013.png")![_35-1678950647025.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87813iE230B19ACB5FC8DE/image-size/large?v=v2&px=999 "_35-1678950647025.png")

2.点击从聊天记录选择，选择对应联系人，可以看到**自动检索到的文档**，Word、PDF等常见文档格式都可以检索到，请**点选需要打印的文档**点击确定，不要直接点击、打开文档。

进入打印设置界面，在下方可以设置**打印参数**如纸张尺寸、份数（灰色选项不可选），确认设置无误**点击打印**。

![_36-1678950647029.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87815i73B4C1CEE5F47B41/image-size/large?v=v2&px=999 "_36-1678950647029.png")![_37-1678950647035.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87816i8D179A71BE4EBD66/image-size/large?v=v2&px=999 "_37-1678950647035.png")

3.提交打印任务后等待任务上传，**无需在此页面等待**，打印完成后微信会自动收到**服务通知**提示。如需查看打印进度或查看打印历史情况，在云打印主页点击**打印任务图标**可以查看打印状态以及最近打印任务记录。

![_38-1678950647044.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87817i57BAA2869EF49E3B/image-size/large?v=v2&px=999 "_38-1678950647044.png")![_39-1678950647059.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87819i776B6A5C2656A4B2/image-size/large?v=v2&px=999 "_39-1678950647059.png")![_40-1678950647068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87818iC70DA0F3F7261E15/image-size/large?v=v2&px=999 "_40-1678950647068.png")

# ✅【使用指南】惠普打印机LaserJet Pro MFP 3104fdw 如何使用苹果手机实现微信云打...

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1221229](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-MFP-3104fdw-ru-he-shi-yong-ping-guo-shou-ji-shi-xian-wei-xin-yun-da-yin/ta-p/1221229)*

HP LaserJet Pro MFP 3104fdw 如何使用苹果手机实现微信云打印

**注意：**需要将打印机连接至无线网络

**操作方法：**

步骤一：设置微信云打印

1.打印机联网后，在打印机面板上查看打印机的ip地址

![_0-1678951187985.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87822i493C220DE6A8E8BC/image-size/medium?v=v2&px=400 "_0-1678951187985.png")![_1-1678951188098.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87821i385BAA2799E70042/image-size/medium?v=v2&px=400 "_1-1678951188098.png")

2.在手机中打开浏览器，在搜索框输入IP地址，访问此网页。

![_2-1678951188103.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87820iBC18A184EB679B95/image-size/large?v=v2&px=999 "_2-1678951188103.png")

3.点击确定，点击显示详细信息，点击访问此网站。

![_3-1678951188121.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87825i0375FE959A5B40D3/image-size/large?v=v2&px=999 "_3-1678951188121.png")

4.输入打印机的PIN码（PIN码位于打印机的耗材检修区）。

![_4-1678951188126.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87823i714B70A0BD1FB7FF/image-size/large?v=v2&px=999 "_4-1678951188126.png")

5.打开EWS页面，点击标签页Web服务—Web服务设置—打印机配对—开始配对。

![_5-1678951188136.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87824i5F516BD7FE3D1913/image-size/large?v=v2&px=999 "_5-1678951188136.png")

1. 打印机屏幕上显示出配对码，点击手机中的网址，开始设置。

![_6-1678951188154.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87828i822A7AB579F70172/image-size/medium?v=v2&px=400 "_6-1678951188154.png")![_7-1678951188160.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87826iD40DE97E5A38AB89/image-size/large?v=v2&px=999 "_7-1678951188160.png")

7.点击继续。

![_8-1678951188166.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87827i7DA6D53F611C2923/image-size/large?v=v2&px=999 "_8-1678951188166.png")

8.如有HP账户请直接登录，未注册过HP账户的请点击注册，按照提示完成注册后登录。

![_9-1678951188171.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87829iA189E16F6D99B50A/image-size/large?v=v2&px=999 "_9-1678951188171.png")

9.登录后接受协议，选择如何设置打印机，点击继续。

![_10-1678951188182.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87830i224E817F1F7B0A31/image-size/large?v=v2&px=999 "_10-1678951188182.png")

10.选择全部接受。

![_11-1678951188196.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87831iF24B673BA6B5AC0D/image-size/large?v=v2&px=999 "_11-1678951188196.png")

11.选择确认并继续。

![_12-1678951188209.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87834iD95B084D760E1952/image-size/large?v=v2&px=999 "_12-1678951188209.png")

12.输入打印机屏幕上的配对码，点击继续。提示配对成功。

![_13-1678951188215.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87832i4B2B2307931CD379/image-size/large?v=v2&px=999 "_13-1678951188215.png")

13.点击跳过。等待连接，完成打印机设置，此时打印机会自动打印出信息页，可以看到操作说明指南以及二维码。

![_14-1678951188223.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87833iE2FB2DB4C3689A36/image-size/large?v=v2&px=999 "_14-1678951188223.png")![_15-1678951188280.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87837iBC41620B571DEF91/image-size/large?v=v2&px=999 "_15-1678951188280.png")

14.打开微信点击扫一扫，扫描web信息页上的二维码。

![_16-1678951188283.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87835i52672EAC79201657/image-size/large?v=v2&px=999 "_16-1678951188283.png")

15.扫码后会自动打开微信小程序—惠普云打印，绑定打印机成功后点击开始打印。

![_17-1678951188294.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87836iCABEAE406E22499E/image-size/large?v=v2&px=999 "_17-1678951188294.png")

步骤二：使用微信云打印

**图片打印**

1.点击照片打印，有多个图片来源选项，这里我们以相册中的图片为例。

![_18-1678951188312.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87840i1BDD01809AA53A47/image-size/large?v=v2&px=999 "_18-1678951188312.png")

2.在相册中选择需要打印的图片，进入打印设置界面，在下方可以设置**打印参数**如纸张尺寸、份数（灰色选项不可选），确认设置无误**点击打印**。

![_19-1678951188320.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87839iFF8FE6DEDAE010EE/image-size/large?v=v2&px=999 "_19-1678951188320.png")

3.提交打印任务后等待任务上传，由于云打印功能通过连接远程服务器进行打印，打印需要一段时间，**无需在此页面等待**打印完成。

![_20-1678951188336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87838iCEEEC81807161848/image-size/large?v=v2&px=999 "_20-1678951188336.png")

4.打印完成后微信会自动收到**服务通知**提示。如需查看打印进度或查看打印历史情况，在云打印主页点击**打印任务图标**可以查看打印状态以及最近打印任务记录。

![_21-1678951188358.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87842iC9C4D86723C284C5/image-size/large?v=v2&px=999 "_21-1678951188358.png")

**文档打印**

1.点击文档打印，一般选择**从聊天记录选择**。

![_22-1678951188376.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87843iD4F40BFDE154AB9A/image-size/large?v=v2&px=999 "_22-1678951188376.png")

2.点击从聊天记录选择，选择对应联系人，可以看到**自动检索到的文档**，Word、PDF等常见文档格式都可以检索到，请**点选需要打印的文档**点击确定，不要直接点击、打开文档。

进入打印设置界面，在下方可以设置**打印参数**如纸张尺寸、份数（灰色选项不可选），确认设置无误**点击打印**。

![_23-1678951188381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87841iE2D50D6E7CA56160/image-size/large?v=v2&px=999 "_23-1678951188381.png")

3.提交打印任务后等待任务上传，**无需在此页面等待**，打印完成后微信会自动收到**服务通知**提示。如需查看打印进度或查看打印历史情况，在云打印主页点击**打印任务图标**可以查看打印状态以及最近打印任务记录。

![_24-1678951188399.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87844i6C80C3A8DC417775/image-size/large?v=v2&px=999 "_24-1678951188399.png")

# ✅【使用指南】惠普家庭喷墨打印机使用注意事项

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-jia-ting-pen-mo-da-yin-ji-shi-yong-zhu-yi-shi-xiang/ta-p/1220610](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-jia-ting-pen-mo-da-yin-ji-shi-yong-zhu-yi-shi-xiang/ta-p/1220610)*

喷墨打印机的工作原理无论是HP的技术还是其它公司的技术，其主要原理是准确把墨盒里的墨水经过喷头喷在纸张（或其它介质）上，这里很关键的地方就是喷头，也是少不了的一个设备环节。问题来了：喷头的小孔很细小，有句话说，“流水不腐，户枢不蠹”，所以这个喷头也要让他保证经常性有流动的水（墨水），故此，在日常使用喷墨打印机的时候如果长时间不工作，需要定时（最好每星期一次）开机打印一张，让喷头有流动的墨水清洗以防长时间不用而造成堵塞。

![guide_hp-dayinji_003.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87511i47D58791DBE0013F/image-size/large?v=v2&px=999 "guide_hp-dayinji_003.jpg")

![guide_hp-dayinji_001.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87512i197248BA57C98D11/image-size/large?v=v2&px=999 "guide_hp-dayinji_001.jpg")

![guide_hp-dayinji_004.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87513iA59B979EE17ADAC1/image-size/large?v=v2&px=999 "guide_hp-dayinji_004.jpg")

# ✅【技术分享】在碳粉接近用完前怎样提高惠普打印机打印质量

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-zai-tan-fen-jie-jin-yong-wan-qian-zen-yang-ti-gao-hui-pu-da-yin-ji-da-yin-zhi-liang/ta-p/1220603](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-zai-tan-fen-jie-jin-yong-wan-qian-zen-yang-ti-gao-hui-pu-da-yin-ji-da-yin-zhi-liang/ta-p/1220603)*

我们在使用激光打印机（特别是家用打印机系列）是否经常遇到明明耗材还有，但打印质量效果下降，字迹变淡或断断续续看不清楚，其实遇到这种情况一般是因为短时间打印量过多以及硒鼓中碳粉减少而出现的问题并非打印机的故障。

现在我们可以从以下2个方面操作：首先，打印时不要连续打印过多文件；其次，取出硒鼓晃动几次再放回使用（晃动时不要用力过猛，并尽量水平拿着硒鼓上下晃动，见下面图示）。

![c01706308.gif](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87510iF24DDE3A79E2664A/image-size/large?v=v2&px=999 "c01706308.gif")

# ✅【使用指南】惠普打印机Laserjet 4104怎样做开机设置

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserjet-4104zen-yang-zuo-kai-ji-she-zhi/ta-p/1220561](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserjet-4104zen-yang-zuo-kai-ji-she-zhi/ta-p/1220561)*

注意：第一次开机之前不要连接网线，这种方法最简单，如下图所示

![Tsingddi_1-1678789475407.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87490iC9E8CACDA1DE1084/image-dimensions/984x229?v=v2 "Tsingddi_1-1678789475407.png")

然后点击确认按钮，直到打印机回到就绪状态。

如果开机之前连接了网线，或者第三步选择了以太网菜单，请参考下面进行设置

![Tsingddi_2-1678789589672.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87491i2FB8D3BC9F891DB2/image-dimensions/1035x449?v=v2 "Tsingddi_2-1678789589672.png")

如果打印机连接了内部局域网，而此网络又没有连接外网，请断开网络连接，重新启动打印机再进行开机设置。

# ✅【技术分享】如何避免惠普打印机卡纸？

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-bi-mian-hui-pu-da-yin-ji-ka-zhi/ta-p/1220350](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-bi-mian-hui-pu-da-yin-ji-ka-zhi/ta-p/1220350)*

在我们使用打印机期间，可能会遇到一些有点头疼的情况，比如说我们今天介绍的关于打印机卡纸问题，就让我们一起来看看叭~

卡纸通常由多种原因造成，如:

使用环境温湿度、纸张、机器使用方法、打印机硬件等。

其中，由于纸张存放和处理不当造成打印机卡纸的情况最为常见

So！

为了防止频繁卡纸并确保最佳打印质量，我们应恰当保存纸张，防止其由于处理、存放不当曝露在极端温度或湿度的环境下。

纸张由于存放和处理不当引起的问题

因为纸张易于吸收水分， 所以环境湿度和温度变化都会造成纸张和打印机的兼容性下降,供暖系统和空调会减少空气中的湿度，蒸汽式制冷机（如：空调扇）则会增加空气中的湿度;湿度含量过低或过高的纸张在打印时可能会出现成像质量问题。除此之外，湿度含量过高还可能会在打印时出现纸张卷曲并增加卡纸几率。

![Tsingddi_1-1678712762021.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87433i4E4929FDBE784525/image-size/medium?v=v2&px=400 "Tsingddi_1-1678712762021.png")

湿度变化为什么会造成卡纸？

纸张减少或增加湿度后，物理特征可能会发生变化，从而出现卷曲或变皱。将卷曲或变皱的纸张送入打印机就会导致出现卡纸问题。

![Tsingddi_2-1678712825815.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87434i4DAE582638447D29/image-size/medium?v=v2&px=400 "Tsingddi_2-1678712825815.png")

如何正确存放和使用纸张

1，请在平整、干燥且易于触及的封闭空间内存放您的打印机纸张。按照以下提示，确保您的打印机纸张处于最佳状态，防止出现卡纸并保证输出最佳打印质量。如果纸张符合打印机规格，打印机则可打印出高质量的文档：

2，原始包装：在准备使用之前,请将纸张存放在原始包装中,除了可防止纸张因外力撕破、褶皱、折叠或损坏,同时还能确保纸张处于最佳状态，例如：水分含量、重量和其他物理特性。

3，打开后重新包装：若纸张包装被打开后且没有打印需求时，请将纸张从打印机纸盒内取出，并用胶带将纸张包装重新封装。这可以最大程度保护纸张不受环境因素的影响，并且可防止纸张上积聚灰尘。

4，合适的温湿度：请在室温以及湿度 45% 至 55% 的相对湿度下存放纸张。

5，远离门、窗和通风口：避免在空调通风口下方或门窗附近存放纸张和打印介质,因为这些区域附近的温度和湿度的变化可能会对纸张造成影响。

6，仅限平整的平面： 请在平整的平面上存放纸张，最好是柜子或架子,请勿在打印机顶部或桌面边缘存放,因为这可能会对纸张的物理属性产生不利影响，导致出现打印质量差、卡纸或打印机取纸困难。

![Tsingddi_3-1678712952763.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87435iBBA8AB2C54F48919/image-size/medium?v=v2&px=400 "Tsingddi_3-1678712952763.png")

# ✅【技术分享】惠普打印机M479复印有黑色印记该如何处理

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-da-yin-jiM479fu-yin-you-hei-se-yin-ji-gai-ru-he-chu-li/ta-p/1219781](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-da-yin-jiM479fu-yin-you-hei-se-yin-ji-gai-ru-he-chu-li/ta-p/1219781)*

小伙伴们在使用办公设备的时候，经常会遇到复印质量问题，下面就复印黑线问题和大家探讨一下

下面这种情况是最常见，也是最容易处理的一种情况。

1，一体机打印正常。

2，一体机使用平板玻璃进行复印正常。

3，一体机在使用输稿器（ADF）进行复印扫描的时候有黑线。

如下图所示

![Tsingddi_0-1678443987039.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87225iB7A238A6470277D9/image-size/medium?v=v2&px=400 "Tsingddi_0-1678443987039.png")

处理办法，

建议检查输稿器下面的扫描平台是否有异物，可以使用酒精湿巾擦拭玻璃条，查看是否可以解决。

如果有明显异物，例如粘贴纸张，可以使用刮刀去除，如果是胶质异物，可以使用胶布将异物取走。

![Tsingddi_1-1678444179060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87226i85C145E3F78AFA8E/image-size/medium?v=v2&px=400 "Tsingddi_1-1678444179060.png")

# ✅【使用指南】惠普打印机LaserJet Pro 3004dw 如何使用安卓手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-3004dw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1219897](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-da-yin-jiLaserJet-Pro-3004dw-ru-he-shi-yong-an-zhuo-shou-ji-da-yin/ta-p/1219897)*

HP LaserJet Pro 3004dw 如何使用安卓手机打印

**注意：需要打印机已经配置无线完成，且手机和打印机在同一网络下。安卓手机需要在应用商店或应用宝里下载HP Smart、HP打印服务插件和WPS Office三个App。**

**操作方法：**

打印Word文档

1 例如 Word文件在微信里，打开微信，找到要打印的Word文件并打开，点击**右上角三个点**，选择**其他应用打开**，选择**WPS Office**，点击**允许**

![_0-1678519941003.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87263i2494C991F40CADAF/image-size/large?v=v2&px=999 "_0-1678519941003.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_1-1678519941012.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87261iDF311CC3A40F6B3C/image-size/large?v=v2&px=999 "_1-1678519941012.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标

![_2-1678519941024.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87262i48F8D4BB1289E490/image-size/large?v=v2&px=999 "_2-1678519941024.png")![_3-1678519941027.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87265i8D0C0208882C649E/image-size/large?v=v2&px=999 "_3-1678519941027.png")

4 提示是否要使用**HP 打印服务插件**点击**确定**

![_4-1678519941029.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87264i5B9569EFE2278A29/image-size/large?v=v2&px=999 "_4-1678519941029.png")

5 提示**打印作业已成功提交到打印机**等待打印完成即可

![_5-1678519941033.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87267i04CD34627178BD20/image-size/large?v=v2&px=999 "_5-1678519941033.png")

打印PDF文件

1 例如 Word文件在微信里，打开微信，找到要打印的Word文件并打开，点击**右上角三个点**，选择**其他应用打开**，选择**WPS Office**，点击**允许**

![_6-1678519941049.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87269i7F18415F73539E82/image-size/large?v=v2&px=999 "_6-1678519941049.png")

2 点击**工具**，点击**文件**，点击**打印**，点击**更多打印方式**

![_7-1678519941084.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87270i929BC9C05312CBFF/image-size/large?v=v2&px=999 "_7-1678519941084.png")

3 点击**打印**，选择**系统打印服务**，点击**右上角的下三角**，选择**打印机**，点击**打印**图标

![_8-1678519941094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87268i7B01E398AE541A5D/image-size/large?v=v2&px=999 "_8-1678519941094.png")![_9-1678519941104.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87272i044C47EE9B2EC843/image-size/large?v=v2&px=999 "_9-1678519941104.png")

4 提示**打印作业已成功提交到打印机**等待打印完成即可

![_10-1678519941108.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87271i9F593E31B2E86753/image-size/large?v=v2&px=999 "_10-1678519941108.png")

打印照片

1 打开HP Smart并登录账户，点击**打印照片**，选择**要打印的照片**

![_11-1678519941119.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87273i1D4097F073340618/image-size/large?v=v2&px=999 "_11-1678519941119.png")

2 点击**右上角三个点**，选择**编辑**可调整打印设置，调整打印设置后可点击**完成**，然后点击**打印**图标

![_12-1678519941139.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87276i439F32F735BABF4A/image-size/large?v=v2&px=999 "_12-1678519941139.png")

3进入打印界面可调整打印设置选项，也可以点击更多设置调整打印质量和页面缩放

![_13-1678519941145.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87275iCA9E4D8A1C793FD0/image-size/large?v=v2&px=999 "_13-1678519941145.png")

4 返回预览界面 点击打印图标打印即可

![_14-1678519941149.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87274i8C0CB05F61EB136E/image-size/large?v=v2&px=999 "_14-1678519941149.png")

# ✅【使用指南】惠普 LaserJet Pro 3004dw 打印机如何使用苹果手机打印

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-LaserJet-Pro-3004dw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1219914](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-LaserJet-Pro-3004dw-da-yin-ji-ru-he-shi-yong-ping-guo-shou-ji-da-yin/ta-p/1219914)*

HP LaserJet Pro 3004dw 如何使用苹果手机打印

**注意：**需要打印机已经配置无线完成，且手机和打印机在同一网络下。

**操作方法：**

1.下载并安装HP Smart App。

![_0-1678520583181.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87278iCDC2E6082A41AD32/image-size/large?v=v2&px=999 "_0-1678520583181.png")

2.打开HP Smart App，进入主界面，点击**设置或添加打印机**，点击**立即完成**，选择**HP LaserJet Pro 3004dw打印机**完成添加

![_1-1678520583199.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87280i7B8BE5213BB2743C/image-size/large?v=v2&px=999 "_1-1678520583199.png")

打印微信中Word或PDF文件：

3.打开微信，找到要打印的文件并打开，点击**右上角三个点**，选择**用其他应用打开**

![_2-1678520583205.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87279i5D9DB827DAF2602A/image-size/large?v=v2&px=999 "_2-1678520583205.png")

1. 选择**使用HP Smart App进行打印**，点击**打印**

![_3-1678520583215.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87283i50727197F4023867/image-size/large?v=v2&px=999 "_3-1678520583215.png")

5.如需更改打印设置，在预览界面**向上滑动横杠位置**即可更改，然后点击**打印**

![_4-1678520583219.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87282i831340C80A88E531/image-size/large?v=v2&px=999 "_4-1678520583219.png")

1. 显示正在打印，最后提示**已发送打印作业**表示打印完成

![_5-1678520583221.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87281i465745B8E2C5E2DC/image-size/large?v=v2&px=999 "_5-1678520583221.png")

打印照片：

1.打开**HP Smart**，点击**打印照片并登录账户**（没有账户点击创建账户），然后选择**要打印的照片**

![_6-1678520583234.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87286i469B93578E551D2F/image-size/large?v=v2&px=999 "_6-1678520583234.png")

2.互联打印服务选择**全部接受**

![_7-1678520583243.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87285iFD8A0603AF20186D/image-size/large?v=v2&px=999 "_7-1678520583243.png")

3.选择好图片后点击**打印**，如需调整打印设置可以点击**右上角三个点**，点击**编辑**

![_8-1678520583246.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87284i43B8C57C054A6D88/image-size/large?v=v2&px=999 "_8-1678520583246.png")

4.设置完成后点击**右上角完成**，然后点击**打印**

![_9-1678520583252.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87289i9F37229C3E448ACD/image-size/large?v=v2&px=999 "_9-1678520583252.png")

5.如需**更改打印份数、质量**，在预览界面**向上滑动横杠位置**即可更改，然后点击**打印**

![_10-1678520583257.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87287i01B35BD8D0521333/image-size/large?v=v2&px=999 "_10-1678520583257.png")

6.显示正在打印，最后提示**已发送打印作业**表示打印完成

![_11-1678520583259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87288iB721032CFCDAC507/image-size/large?v=v2&px=999 "_11-1678520583259.png")

# ✅【使用指南】惠普LaserJet Pro 3004dw打印机如何通过安卓手机进入EWS设置无线连接

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-3004dw-da-yin-ji-ru-he-tong-guo-an-zhuo-shou-ji-jin-ruEWS-she-zhi-wu-xian-lian-jie/ta-p/1219932](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-puLaserJet-Pro-3004dw-da-yin-ji-ru-he-tong-guo-an-zhuo-shou-ji-jin-ruEWS-she-zhi-wu-xian-lian-jie/ta-p/1219932)*

HP LaserJet Pro 3004dw 通过安卓手机进入EWS设置无线连接

**操作方法：**

1.将打印机开机，等待打印机正常待机后同时按住**信息**按钮和**重新开始/取消**按钮 5 秒钟。此操作会将打印机**无线直连（Wi-Fi Direct）信号**恢复成初始化状态。

![_0-1678520937739.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87291i183508F4699B4C41/image-size/large?v=v2&px=999 "_0-1678520937739.png")

2.手机上打开**设置菜单—无线/WLAN**，在无线信号中找到**HP** **3004dw**的打印机信号，点击**连接**，初始化信号连接**不需要**输入密码。提示当前网络不可上网，点击**继续**使用。

![_1-1678520937750.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87293i7468AE1CB598BDF6/image-size/large?v=v2&px=999 "_1-1678520937750.png")

3.手机中打开网页浏览器后**输入192.168.223.1**并打开，出现关于打印机设置的**安全性提示**，点击**确定**继续访问。

![_2-1678520937755.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87292i7D61A423E584B066/image-size/large?v=v2&px=999 "_2-1678520937755.png")

4进入**打印机EWS设置页面，**点击**右上角登录**，需要**输入PIN码**，PIN码请在**打印机上查看**。

![_3-1678520937759.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87295i66E70CD5660B862D/image-size/large?v=v2&px=999 "_3-1678520937759.png")

5打印机的登录PIN码可以在机器耗材区域查看或点击打印PIN码打印出即可。

![_4-1678520937763.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87294i644A9A938C830038/image-size/large?v=v2&px=999 "_4-1678520937763.png")![_5-1678520937774.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87296i15D5358DE48C0CB2/image-size/large?v=v2&px=999 "_5-1678520937774.png")

6.输入PIN码点击**提交**，选择**网络**标签页，依次**点击+号**找到**网络—无线（802.11）—无线设置向导**。

![_6-1678520937778.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87297i33959FB4E322DD38/image-size/large?v=v2&px=999 "_6-1678520937778.png")

7.点击**下一步**后在无线网络列表中查找**需要连接的无线网络信号**，选中后点击**下一步**。

![_7-1678520937789.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87299iE8D6BB3A5E05D1CD/image-size/large?v=v2&px=999 "_7-1678520937789.png")

8.按提示**输入无线密码**点击**下一步**，等待无线连接完成，显示**网络安全已启用**，点击**确定**、关闭此页面。

此时查看打印机面板上的**蓝色无线指示灯**应该也是**常亮状态**。手机请断开与打印机信号的连接，重新连接回给打印机配置的**无线网络**。

![_8-1678520937797.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87298i7C5A30563EFEB6D7/image-size/large?v=v2&px=999 "_8-1678520937797.png")

9.此时可以按一下打印机面板的信息键，打印出信息报告来查看打印机IP地址。

![_9-1678520937806.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87301i5C9C9B43D199D444/image-size/large?v=v2&px=999 "_9-1678520937806.png")![_10-1678520937821.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87302iD30A756CCA0AE8B2/image-size/large?v=v2&px=999 "_10-1678520937821.png")

10.手机切换回正常的无线网络后，浏览器网址栏输入打印机IP地址，进入打印机EWS后台界面。（同样步骤操作并登录）

![_11-1678520937824.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87300iFAA752777A71AFDF/image-size/large?v=v2&px=999 "_11-1678520937824.png")

11.点击网络—无线—状态/IPv4。

![_12-1678520937828.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87303i39EE6756395E42C8/image-size/large?v=v2&px=999 "_12-1678520937828.png")

1. 即可查看网络连接状态和详细信息。（无线配置完成）

![_13-1678520937834.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87305i114051CF4C2932A9/image-size/large?v=v2&px=999 "_13-1678520937834.png")![_14-1678520937838.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87304iB153FDA0AB6FFEC9/image-size/large?v=v2&px=999 "_14-1678520937838.png")

# ✅【技术分享】惠普打印机M429复印歪斜问题的处理办法

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-da-yin-jiM429fu-yin-wai-xie-wen-ti-de-chu-li-ban-fa/ta-p/1219784](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-da-yin-jiM429fu-yin-wai-xie-wen-ti-de-chu-li-ban-fa/ta-p/1219784)*

小伙伴在使用办公设备进行复印的时候，经常会被复印歪斜，不准确的问题所困扰，下面就这个问题和大家一起探讨一下

下面几种情况，是否您也遇到过

1，使用平板玻璃进行复印，复印件效果很好。

2，使用输稿器（ADF）进行复印，有时候会歪斜很大，有时候又还能接受复印效果。

下面这几个办法，可以试一试，是否可以改善我们的复印效果，让老板满意我们的工作。

1，首先需要确认，打印文件是否也有较大的偏移。

2，再试试使用平板玻璃进行复印，查看是否存在较大的偏移，如果打印偏移量较大，那么可能需要维修打印机，如果平板复印效果也偏移，可以查看是不是扫描头歪斜了。

3，将需要复印/扫描的稿件整理码齐之后放入输稿器，在输稿器上摆正需要扫描的稿件，两侧的挡片尽量压紧，不要留有空隙。

4，放入需要扫描的稿件的时候，建议放置的手法，正面推入纸张，防止需要复印的原稿出现歪斜。

下面是几种扫描方式，中间捏纸的方式是推荐的使用方式

![Tsingddi_0-1678445037872.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87227iD06834D904346CE4/image-size/medium?v=v2&px=400 "Tsingddi_0-1678445037872.png")

然后可以放心的通过一体机的屏幕进行复印或者扫描任务了。

然而有的小伙伴不清楚是不是我们的一体机出现故障了，下面几个参数可以作为一体机复印歪斜是否存在故障的参考。

1，通过打印机的屏幕菜单，打印出机器的演示页。

2，使用以上的方法通过输稿器来扫描演示页。

3，如果演示页中图片的上下边距（1和2的距离）测量结果小于2.5mm，那么一体机可以放心使用，不存在硬件故障。

下图仅是一种测量方式的参考。

![Tsingddi_1-1678445190172.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87228i1F0A359501EE7269/image-size/medium?v=v2&px=400 "Tsingddi_1-1678445190172.png")

# ✅【使用指南】惠普 LaserJet Pro 3004dw打印机如歌通过苹果手机进入EWS设置无线连接

*来源: [https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-LaserJet-Pro-3004dw-da-yin-ji-ru-ge-tong-guo-ping-guo-shou-ji-jin-ruEWS-she-zhi-wu-xian-lian-jie/ta-p/1219944](https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-LaserJet-Pro-3004dw-da-yin-ji-ru-ge-tong-guo-ping-guo-shou-ji-jin-ruEWS-she-zhi-wu-xian-lian-jie/ta-p/1219944)*

HP LaserJet Pro 3004dw 通过苹果手机进入EWS设置无线连接

**操作方法：**

1.将打印机开机，等待打印机正常待机后同时按住**信息**按钮和**重新开始/取消**按钮 **5 秒钟**。此操作会将打印机**无线直连（Wi-Fi Direct）信号**恢复成初始化状态。

![_0-1678521091520.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87308iBF189A0222F1792B/image-size/large?v=v2&px=999 "_0-1678521091520.png")

2.手机上打开**设置—无线局域网**，在无线信号中找到**HP 3004dw**的打印机信号，点击连接，初始化信号连接**不需要**输入密码。如出现提示该网络无法正常联网，是正常现象，请点击**保持连接**/**使用**。

![_1-1678521091524.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87306i0E9283DB54196C88/image-size/large?v=v2&px=999 "_1-1678521091524.png")

3.手机中打开任意网页浏览器后**输入192.168.223.1**进入打印机EWS网页。

![_2-1678521091527.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87307i1F547E92022E21F3/image-size/large?v=v2&px=999 "_2-1678521091527.png")

4.自动打开打印机设置网页，可以看到关于打印机设置的**安全性提示**，点击**确定**继续访问。

![_3-1678521091529.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87309i1041AB4AF2E60CC4/image-size/large?v=v2&px=999 "_3-1678521091529.png")

5.出现非私人连接提示，点击**显示详细信息**—**访问此网站**。

![_4-1678521091541.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87311i93564B792151F4B4/image-size/large?v=v2&px=999 "_4-1678521091541.png")

6.进入**打印机EWS设置页面，**点击**右上角登录**按提示**输入PIN码**（可以在机器耗材区域查看或点击打印PIN码）点击**提交**。

![_5-1678521091548.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87310iE36F8A207D688579/image-size/large?v=v2&px=999 "_5-1678521091548.png")![_6-1678521091562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87314i62611E2501953F93/image-size/large?v=v2&px=999 "_6-1678521091562.png")

7.选择**网络**标签页，依次**点击+号**找到**网络—无线（802.11）—无线设置向导**。

![_7-1678521091571.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87312i159771532166AD6C/image-size/large?v=v2&px=999 "_7-1678521091571.png")

8.点击**无线设置向导**，点击**下一步**后在无线网络列表中查找**需要连接的无线网络信号**，选中后点击**下一步**。

![_8-1678521091582.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87313i2EDD980B1242A809/image-size/large?v=v2&px=999 "_8-1678521091582.png")

9.按提示**输入无线密码**点击**下一步**，等待无线连接完成，显示**网络安全已启用**，点击**确定**，关闭此页面。

此时查看打印机面板上的**蓝色无线指示灯**应该也是**常亮状态**。手机请断开与打印机信号的连接，重新连接回给打印机配置的**无线网络**。

![_9-1678521091590.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87315iFC41D5779F9FCB4C/image-size/large?v=v2&px=999 "_9-1678521091590.png")

# ✅如何设置显卡高性能

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ru-he-she-zhi-xian-ka-gao-xing-neng/ta-p/1350143](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ru-he-she-zhi-xian-ka-gao-xing-neng/ta-p/1350143)*

本文内容为调节NVIDIA 和 AMD 显卡的高性能设置，但每个人实际使用场景不相同，建议再结合自身需求进行额外调整。

遇到游戏卡顿、画面异常、图形崩溃、报错等问题，建议先清洁安装驱动，再来进行设置。

***NVIDIA显卡***

|  |  |  |
| --- | --- | --- |
| **类别** | **选项** | **额外补充** |
| **首选图形处理器** | 高性能NVIDIA处理器 |  |
| **图形增强** | 关闭 |  |
| **CUDA-GPUs** | 全部 |  |
| **CUDA-系统内存回退策略** | 驱动器默认值/偏好无系统内存回退 | 显存不足，可改【偏好系统内存】缓解 |
| **DSR-因数** | OFF |  |
| **OpenGL GDI兼容性** | 优先性能 |  |
| **OpenGL 渲染GPU** | NVIDIA独显 |  |
| **Vulkan/OpenGL现行方法** | 优先本机 |  |
| **三重缓冲** | 关 |  |
| **低延时模式** | 开 / 关 | 只有超高，就选【关】 |
| **各项异性过滤** | 应用程序控制的 | 游戏设置请调为8X或16X，过低易导致倾斜视角下分辨率模糊，例如FPS射击游戏的枪皮模糊，而检视视角下却正常，就是明显设置过低导致 |
| **后台应用程序最大帧速率** | 关 | 限制后台程序帧率，可能会导致部分程序卡顿 |
| **垂直同步** | 关 |  |
| **多帧采样 AA (MFAA)** | 关 |  |
| **平滑处理-FXAA** | 关 |  |
| **平滑处理-模式** | 关 |  |
| **平滑处理-灰度纠正** | 关 |  |
| **平滑处理-设置** | 无 |  |
| **平滑处理-透明度** | 关 |  |
| **最大帧速率** | 关 | 锁帧功能，游戏被锁定60帧，请检查该选项  若需锁帧，建议从游戏设置中锁定，延迟更低 |
| **环境光吸收** | 关 |  |
| **电源管理模式** | 正常/最高性能优先 |  |
| **监视器技术** | G-SYNC / 固定刷新 | FPS玩家，帧数可超过屏幕刷新率，能接受一些画面撕裂可选【固定刷新】  3A玩家，或帧数低于刷新率选【G-SYNC】 |
| **着色器缓存大小** | 10GB |  |
| **纹理过滤-三线性优化** | 开 |  |
| **纹理过滤-各项异性采样优化** | 关 |  |
| **纹理过滤-负LOD偏移** | 锁定 |  |
| **纹理过滤-质量** | 质量/性能 | 不建议选【高性能】，游戏画面会过于模糊 |
| **线程优化** | 自动 |  |
| **虚拟现实-可变速率超级采样** | 关 |  |
| **虚拟显示预渲染帧数** | 1 |  |
| **首选刷新率** | 最高可用 |  |

***AMD显卡***

|  |  |  |
| --- | --- | --- |
| **Radeon™Super Resolution** | 已禁用 | 将游戏以较低的分辨率渲染，提升到更高分辨率输出，一定程度上提升游戏帧率，但相比原生分辨率，画面细节会有一定程度的损失，画面可能会出现模糊、锯齿等情况 |
| **AMD Fluid Motion Frames2.1** | 已禁用 | 在原有游戏帧之间插入新的帧，从而提升游戏画面的流畅度，可能会增加显卡的负载，在部分复杂场景下，插入的帧可能会出现残影、画面撕裂等异常现象 |
| **Radeon™Anti-lag** | 已启用 | 减少输入操作（如按键、鼠标移动等）到游戏画面响应之间的延迟 |
| **Radeon™Boost** | 已禁用 | 根据玩家的鼠标移动速度和游戏场景的复杂程度，自动动态调整游戏的分辨率。当玩家快速移动视角时，降低分辨率以提升帧率，保证画面流畅；当玩家静止观察画面时，恢复到较高分辨率以保证画质，从而在不影响玩家游戏体验的前提下，尽可能提升游戏性能。 |
| **Radeon™Chill** | 已禁用 | 智能节能技术 |
| **Radeon™Image Sharpening** | 已启用/清晰度80％以上 | 图像锐化 |
| **等待垂直刷新** | 关闭，除非应用程序有另外说明 |  |
| **帧数目标控制** | 已禁用 | 锁帧，需锁帧建议用游戏自带锁帧，延迟更低 |
| **抗锯齿** | 使用应用程序设置 |  |
| **抗锯齿方法** | 多重采样 |  |
| **形态抗锯齿** | 已禁用 |  |
| **各向异性过滤** | 16X/8X | 建议游戏中保持16X、8X |
| **纹理过滤质量** | 标准 |  |
| **表面格式优化** | 已禁用 | 部分不兼容游戏可能会遇到画面花屏，纹理错误 |
| **镶嵌模式** | AMD优化 |  |
| **Open GL三重缓冲** | 已禁用 |  |
| **10位像素格式** | 已禁用 |  |
| **重置着色器高速缓存** | 执行重置（请勿点击） | 当游戏着色器缓存加载出现问题时，再点击执行重置 |
| **Amd SmartShift Eco** | 已禁用 |  |
| **显示器设置-AMD FreeSync Premium** | 已启用 |  |
| **Virtual Super Resolution** | 已禁用 |  |
| **GPU缩放** | 已启用 | 方便以特定比例运行游戏如4:3 |
| **缩放模式** | 保持纵横比/整个面板 |  |
| **Vari-Bright** | 已禁用 | 离电状态屏幕色彩泛白可禁用此项 |

# ✅轻松清理显卡驱动：DDU工具使用教程

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/qing-song-qing-li-xian-ka-qu-dong-DDU-gong-ju-shi-yong-jiao-cheng/ta-p/1336216](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/qing-song-qing-li-xian-ka-qu-dong-DDU-gong-ju-shi-yong-jiao-cheng/ta-p/1336216)*

在电脑的使用过程中，显卡驱动可能会出现问题，影响系统性能或导致图形错误。当你需要彻底卸载显卡驱动以重新安装时，DDU（Display Driver Uninstaller）工具是一个非常有效的选择。本文将详细介绍如何使用DDU工具安全地卸载显卡驱动

**什么是DDU？**  
DDU（Display Driver Uninstaller）是一款用于彻底卸载显卡驱动的工具。与常规的卸载方法相比，DDU可以清理掉系统中残留的驱动文件及注册表信息，确保新驱动安装时不会受到旧驱动的影响

|  |
| --- |
| **准备工作** |
| 1：备份电脑的重要数据 |
| 2：提前下载显卡驱动包 |
| 3：[下载DDU](https://download-eu2.guru3d.com/ddu/[Guru3D]-DDU.zip) |
| 4：关闭杀毒软件/安全模式（可选） |

**运行DDU**

将压缩包的DDU.exe程序拖至桌面并运行，选择Extract

![_0-1742788099567.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119165i0BAE8DE3703DE251/image-size/medium?v=v2&px=400 "_0-1742788099567.png")

打开桌面新增的DDU文件夹，运行程序。

![_1-1742788158558.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119166i164C4B68D217E831/image-size/medium?v=v2&px=400 "_1-1742788158558.png")

弹出更新提示忽略即可，将PhysX勾选上（安全模式运行提示也可忽略）

![_2-1742788492539.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119167i85FDA4A9FA740890/image-size/large?v=v2&px=999 "_2-1742788492539.png")

【设备种类】选择【显卡】,【设备供应商】选择要卸载的【显卡】

如NVIDIA的独显，选择【清除并重启】

![_3-1742789010461.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/119174i2123826906583E4C/image-size/medium?v=v2&px=400 "_3-1742789010461.png")

随后将开始自动卸载显卡驱动并清理残留信息

自动重启后，立刻运行显卡驱动包安装即可。

# ✅游戏问题常见解决方法

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/you-xi-wen-ti-chang-jian-jie-jue-fang-fa/ta-p/1332933](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/you-xi-wen-ti-chang-jian-jie-jue-fang-fa/ta-p/1332933)*

在游戏中，玩家常会遇到各种技术问题，为了解决这些困扰，本文收集整理了一些游戏问题解决方案。希望本文能够为广大玩家提供实用的帮助，提升游戏体验。

**Q： CF（穿越火线）出现字体错误、乱码、或显示不完整**

![SongShuo_0-1741159272575.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118036iC4D386C98B9C2067/image-size/large?v=v2&px=999 "SongShuo_0-1741159272575.png")

**A：系统设置中找到【时间和语言】-【语言和区域】-【管理语言设置】-【更改系统区域语言设置】将【Beta版】取消勾选，并重启电脑即可。**

（此选项开启还可能会导致CF闪退，Todesk远程软件安装失败）

![SongShuo_1-1741159411335.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118037i8942EE01638F62C6/image-size/large?v=v2&px=999 "SongShuo_1-1741159411335.png")

-----------------------------------------------------------------------------------------------------------------------------

**Q：启动游戏后屏幕左侧出现固定位置的黑色方块**

![SongShuo_2-1741159528227.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118038i42B519B2CC2F76F5/image-size/large?v=v2&px=999 "SongShuo_2-1741159528227.png")

**A：按ALT+Z键唤出菜单，选择底部的【统计数据】-【Reflex分析仪】关闭该选项**

![SongShuo_3-1741159546230.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118039i5DB407440FC5E936/image-size/large?v=v2&px=999 "SongShuo_3-1741159546230.png")

-----------------------------------------------------------------------------------------------------------------------------

**Q：CS2设置4:3分辨率，游戏画面会缩小到任务栏，点击图标也无法正常显示画面**

**A：Win+R输入msconfig运行，选择【服务】-将列表中的【SynTPEnhService】取消勾选，确定后重启。**

![SongShuo_4-1741159722853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118040iFC8D4C9367BE969D/image-size/large?v=v2&px=999 "SongShuo_4-1741159722853.png")

-----------------------------------------------------------------------------------------------------------------------------

**Q：CS2只要开麦，游戏画面立刻卡顿**

**A：打开游戏设置中的【音频设置】下的【简化按键通话】**

![SongShuo_5-1741159848532.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118041i53F90940FC7EFF84/image-size/large?v=v2&px=999 "SongShuo_5-1741159848532.png")

-----------------------------------------------------------------------------------------------------------------------------

**Q：LOL游戏中鼠标快速点击地板，人物移动会出现回退**

**A：关闭游戏设置中的【移动预测】，若问题依旧存在，将游戏帧数上限锁定【240HZ】**

![SongShuo_6-1741159909514.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/118042i633016A998792E0A/image-size/large?v=v2&px=999 "SongShuo_6-1741159909514.png")

-----------------------------------------------------------------------------------------------------------------------------

**Q：三角洲行动游戏，屏幕边框总有一道蓝线。**

![SongShuo_0-1747117573008.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121826i6CD4C92BC427714B/image-size/large?v=v2&px=999 "SongShuo_0-1747117573008.png")

**A：DLSS的挡位改为【性能】挡位**

![SongShuo_1-1747117732028.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/121827i9564BC9D40F3172B/image-size/large?v=v2&px=999 "SongShuo_1-1747117732028.png")

后期不定时更新游戏解决方案，感兴趣可收藏页面，谢谢。

# ✅OMEN Gaming Hub清理重装教程

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/OMEN-Gaming-Hub-qing-li-zhong-zhuang-jiao-cheng/ta-p/1326823](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/OMEN-Gaming-Hub-qing-li-zhong-zhuang-jiao-cheng/ta-p/1326823)*

**本文介绍如何清洁重装OMEN Gaming Hub软件**

**卸载步骤：**

所需工具：[下载](https://h30471.www3.hp.com/hpcn/attachments/hpcn/Gaming/39668/1/ResetOCC.zip)

下载文件后，解压运行程序

![SongShuo_0-1737261543336.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116047iEA5BDB9B7C2091F4/image-size/medium?v=v2&px=400 "SongShuo_0-1737261543336.png")

点击“是”

![SongShuo_1-1737261557206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116048i91BA00CCFFC4CCB3/image-size/medium?v=v2&px=400 "SongShuo_1-1737261557206.png")

点击”确定”，等待电脑自动重启即可完成卸载。

![SongShuo_3-1737261663869.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116050i099FE029AEF5BE5D/image-size/medium?v=v2&px=400 "SongShuo_3-1737261663869.png")

**软件安装：**

所需OMEN\_SDK驱动：[下载](https://d38m3foex3csxq.cloudfront.net/SDK/OMEN_Gaming_Hub_SDK.exe)

1：到本地路径"C:\Windows\OMENSDK\_Ver.exe"查看文件属性的版本

![SongShuo_4-1737261756207.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116051iA46565B37B067339/image-size/medium?v=v2&px=400 "SongShuo_4-1737261756207.png")

2：运行下载好的驱动，版本若低于下载的版本，则需要更新。

![SongShuo_5-1737261772795.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116052i3B94234F6DCC5FF3/image-size/medium?v=v2&px=400 "SongShuo_5-1737261772795.png")

点击“下一页”

![SongShuo_6-1737261824941.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116053i1CAA37D609C3AD38/image-size/medium?v=v2&px=400 "SongShuo_6-1737261824941.png")

等待进度条完成，电脑自动重启即更新完成

![SongShuo_7-1737261854690.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116054i67A687F556B0E817/image-size/medium?v=v2&px=400 "SongShuo_7-1737261854690.png")

3：在Microsoft Stoe (微软商店)中搜索OMEN Gaming Hub安装即可

![SongShuo_8-1737261876853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116055i06590E0625914CA3/image-size/medium?v=v2&px=400 "SongShuo_8-1737261876853.png")![SongShuo_10-1737261899573.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116057iFFFF4D19638A0C3D/image-size/medium?v=v2&px=400 "SongShuo_10-1737261899573.png")

欢迎使用OMEN Gaming Hub

![SongShuo_11-1737261918358.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116058i178543F80B2DC4DD/image-size/medium?v=v2&px=400 "SongShuo_11-1737261918358.png")

**问题解答**

**Q：键盘上的OMEN按键无法唤醒软件怎么办？**

**A：下载[HP System Event Utility](https://apps.microsoft.com/detail/9P4W8RFN9M2T?hl=neutral&gl=CN&ocid=pdpshare)组件**

**Q：微软商店下载软件失败怎么办？**

**A：[备用下载](https://www.123865.com/s/tTXHjv-EIHLh) （不定时更新，当前版本1101.2508.5.0）**

**Q：如何对该软件进行问题反馈和功能建议**

**A：左下角点击“反馈”即可提交**

**（感谢您对软件改进提交的反馈）**

# ✅【使用指南】黑神话：悟空，你的电脑适合玩么？

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hei-shen-hua-wu-kong-ni-de-dian-nao-shi-he-wan-me/ta-p/1305484](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hei-shen-hua-wu-kong-ni-de-dian-nao-shi-he-wan-me/ta-p/1305484)*

上图![image007.jpg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110695iF106233B139C74B0/image-size/large?v=v2&px=999 "image007.jpg")

技术来自：<https://store.steampowered.com/app/2358720/_/?l=schinese>

# ✅【技术分享】笔记本过热卡顿？点进来看看

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-bi-ji-ben-guo-re-ka-dun-dian-jin-lai-kan-kan/ta-p/1298352](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-bi-ji-ben-guo-re-ka-dun-dian-jin-lai-kan-kan/ta-p/1298352)*

夏日已到，各地温度都在上升

![Snipaste_2025-05-26_12-38-43.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122221iB5251B2B7BB41649/image-size/medium?v=v2&px=400 "Snipaste_2025-05-26_12-38-43.png")  

不少玩家近期遇到玩游戏出现频繁的卡顿和掉帧，多数经过排查后是因过热导致的

其实电脑过热是很容易出现游戏卡顿、帧数不稳、画面撕裂、外设间歇性失灵等诸多问题。

**过热实例：**

**![1.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122223i4F228296D9961A17/image-size/large?v=v2&px=999 "1.png")**

![4.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122224iAABF7000691ACF47/image-size/large?v=v2&px=999 "4.png")  

图中的OMEN Gaming Hub内可以看到温度出现了警示色的标黄，显卡功率释放也比较低

**通常CPU温度在97℃会标黄，GPU在87℃会标黄**

图中的CPU温度其实也高，主界面显示的CPU温度是多核心的平均温度。

实际通过【系统核心】-【高级视图】看大部分CPU核心已经突破了97℃，或者用HWinfo工具来监控在启动游戏后的一段时间内【最大】和【平均】的温度。

![_4-1720101873481.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108618i6DC9D55CA97F19AE/image-size/large?v=v2&px=999 "_4-1720101873481.png")

（游戏状态会有部分核心超过97℃，只要不是多核心都在【当前】状态下**标红，**问题不大，建议参考GPU的温度来辅助参考，烤机状态下温度会偏高，请参考功耗释放来判断性能正常与否）

**过热原因**基本上是长时间使用下灰尘的积攒导致，直接上图！

![5.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/122234iC0F18E3111F4BAE1/image-size/large?v=v2&px=999 "5.png")

笔记本电脑散热靠风冷，而D壳和扇叶上布满了灰尘，散热是肯定会受到影响的。

并且用于作为导热介质的硅脂，也会随着使用逐渐消耗老化 ，影响裸die芯片到散热器之间热量的传递，传递不及时，风扇转再快效果也不好。

所以建议清灰+更换硅脂一起做，这样的清理效果才是最佳。

**灰电平衡**

**网友调侃而已，大部分都是操作不当，比如没有断电和做静电防护等导致故障，建议联系官方售后清理。**

曾经有次吃饭，坐在邻桌两位大学生谈论笔记本散热，其中一位告诉他的同学【千万不要清灰，清灰电脑就变卡】

？？我不是e人，不然真要辩论一下

**清理步骤**

**大致如下：****（非专业人士，个人经验分享）**

**（1）释放静电：**静电手环 、触摸接地金属 、洗手

**（2）拆后盖：**熟悉官方拆机手册、依次拧掉底壳螺丝 、撬片从机身缝隙处插入、沿着四周划开使底壳的卡扣脱离、或者用**吸盘** 、细心耐心操作。

**（3）移除电池排线：**两侧钳住塑料部分向下拔出，不要直接拽线 ！ 移除排线后按几次开机键来释放余电。

![_11-1720102551251.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108627iFFB31821D05E2875/image-size/medium?v=v2&px=400 "_11-1720102551251.png")![_12-1720102563804.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108628i1E26EB84DD68C84A/image-size/medium?v=v2&px=400 "_12-1720102563804.png")

**（4）拆热模具：**不脱落的螺丝只需拧松。

部分机型左侧风扇有颗螺丝和散热器同一颗螺丝孔，装回时要注意顺序 。右侧风扇有一颗螺丝被排线遮挡，别漏掉。

![_13-1720102745119.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108629i2A76B6DF97F79263/image-size/medium?v=v2&px=400 "_13-1720102745119.png")![_14-1720102775180.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108630iDEE123A733432C61/image-size/medium?v=v2&px=400 "_14-1720102775180.png")![_15-1720102788482.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108631i9D05E0A6278E0C3B/image-size/medium?v=v2&px=400 "_15-1720102788482.png")

**（5）清理风扇灰尘：**取下风扇用硬毛刷扫灰、记得戴口罩、手不要用力在风扇细排线上、热熔固定的风扇是拆不掉盖子的、将表面和缝隙的灰尘清理就可以、或者推荐男人的香水=【WD40电子精密清理剂】去最后喷一遍。

![_16-1720102892599.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108632i59BFC06F4DB6D30B/image-size/medium?v=v2&px=400 "_16-1720102892599.png")

**（6）清理导热介质：**用纸巾擦掉散热器和主板上旧硅脂和凝胶、导热凝胶表面擦干净就行，不用管缝隙里面的

白色为导热凝胶、一般不需要频繁更换，摸上去有黏性就不用换，干掉了呈粉状就换。

![_17-1720103090873.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108633i9BFFA0F185415522/image-size/large?v=v2&px=999 "_17-1720103090873.png")

硅脂涂抹要均匀的覆盖芯片表面，厚度保持0.3-0.4mm

**硅脂我只用过以下几款，效果都挺不错，也是大部分网友选择的热门款**

霍尼韦尔7950相变片

信越7921/信越7868

**主要看以下关键指标**

![_19-1720103232228.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108635iA1D04EB19B15AD5E/image-size/medium?v=v2&px=400 "_19-1720103232228.png")

笔记本建议用相变片，因为硅脂涂抹不当也影响最佳效果

**相变片使用方法：**

![_20-1720103310254.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108636iE32EAD670553C2CA/image-size/medium?v=v2&px=400 "_20-1720103310254.png")![_21-1720103323305.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108637i8F15E7D695C4AF52/image-size/medium?v=v2&px=400 "_21-1720103323305.png")

**（7）装散热器：**将风扇和散热器装回，并按散热器上数字的排序对角形式拧紧螺丝

**（8）收尾工作：**插回电池排线、后盖装回并固定螺丝、连接电源线开机、注意第一次开机会很慢

耐心等待出现CMOS提示，回车进入系统、再去观察OGH中的温度，以及实测游戏下的温度和性能表现。

![_22-1720103482476.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108638i3356673E6EFAD855/image-size/large?v=v2&px=999 "_22-1720103482476.png")

我个人使用的暗影精灵8plus，更换后待机温度大概这样

![_23-1720103726311.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108640iB8E37E3C59A951D1/image-size/large?v=v2&px=999 "_23-1720103726311.png")

**笔记本做个清灰更换硅脂，对于温度的改善是很明显的，无论是游戏的高性能稳定释放，还是办公的风扇低噪、键盘舒适度、体验都会更好**

**建议定期清理。**

------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**个人体会**

**摆放位置：**不合理也会使散热不佳，大学生遇到的多，因为宿舍桌子面积小，会让电脑紧贴墙壁或者柜体导致出风不顺畅的，或者下面垫着书本。

**散热器：**网上比较受欢迎的是瓶盖/烧烤架/压风散热器，但不太建议放瓶盖上，瓶盖打滑不安全。

烧烤架可以，底部放个键盘什么的也合适。压风散热器的效果反馈普遍不错，网上款式众多，自行选择吧。

自己用的是普通支架，选择原因：便宜 / 改善进风环境 / 比烧烤架对颈椎更好 / 比瓶盖更稳定 / 做完清理电脑自身散热能力足够

![_32-1720104264165.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108649iBE50F5CB045B9DE7/image-size/medium?v=v2&px=400 "_32-1720104264165.png")

**硅脂的选择：**相变硅脂一直比较火，的确用起来方便、效果不错。

笔记本是裸die芯片，不像台式机CPU一样上面有个均热板盖，所以中间热量更高，容易出现热膨胀/翘曲等情况，相变化材料看来更适合笔记本使用

这里参考了某站UP主对于硅脂和相变化材料的解析对比，可以去观看，Up主也做过多款硅脂的老化对比

![_33-1720104337403.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108650iC7E5022230E773FD/image-size/large?v=v2&px=999 "_33-1720104337403.png")

联想拯救者这几年的产品，出厂就是相变硅脂，型号应该是霍尼韦尔管装7958SP，一些其他品牌也开始以相变化硅脂为宣传买点，比如机械革命，不知道惠普的硅脂后续会不会有什么变化？

最新情况：暗影精灵11已经开始采用相变硅脂了![:睁大眼睛咧嘴笑:](/html/@A626DD68C4494D976D35D7DB1E983928/emoticons/1f603.png ":睁大眼睛咧嘴笑:")

**其他：**电脑是早期CPU，且不支持OGH降压，玩的游戏不吃性能，办公需要更安静，可以去电源计划里降低【处理器电源】的【最大性能】百分比，以此来关闭CPU睿频、牺牲最大性能发挥、换取更安静的使用体验。

# ✅【技术分享】如何删除GeForce Experience更新驱动后的缓存

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-ru-he-shan-chuGeForce-Experience-geng-xin-qu-dong-hou-de-huan-cun/ta-p/1291991](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-ru-he-shan-chuGeForce-Experience-geng-xin-qu-dong-hou-de-huan-cun/ta-p/1291991)*

## 问题

GeForce Experience软件提供了驱动下载更新的服务，但伴随更新下载的缓存会占用磁盘空间

## 答案

可以进入C:\ProgramData\NVIDIA Corporation\Downloader文件夹

将缓存文件夹删除即可（图片示例是缓存文件夹样式）

![_0-1716530193139.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106865iDDCD0D2C42436DD6/image-size/large?v=v2&px=999 "_0-1716530193139.png")

# ✅【解决方案】如何开启BIOS中的安全启动

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-ru-he-kai-qiBIOS-zhong-de-an-quan-qi-dong/ta-p/1290811](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-ru-he-kai-qiBIOS-zhong-de-an-quan-qi-dong/ta-p/1290811)*

## 问题

如何开启BIOS中的安全启动，以及安全启动灰色不可选状态怎么解决

## 答案

开启步骤：按下开机键同时多次点击F10按键，进入BIOS界面后选择左侧【启动选项】，在右侧找到【安全启动模式】打开选项（光标靠右）

然后按F10保存并退出即可。

如果【安全启动模式】为灰色不可选，点击下方的【下次重启时加载HP的预设金钥】即可解决。

![_0-1715854411505.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106532iE19BEA35910E7735/image-size/medium?v=v2&px=400 "_0-1715854411505.png")

# ✅【技术分享】惠普笔记本暗影精灵九代如何拆机加装硬盘和内存

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-an-ying-jing-ling-jiu-dai-ru-he-chai-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1242861](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-bi-ji-ben-an-ying-jing-ling-jiu-dai-ru-he-chai-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1242861)*

该电脑型号为双硬盘，双内存插槽配置  
可根据个人使用需求，替换升级或加装

（图片拍摄样机为工程机，与零售版可能会有差异，仅供参考）

硬盘规格：2个M.2 2280接口

支持M.2 PCIe 4.0x4 NVMe 固态硬盘,单个可选512G或1TB或2TB容量

内存规格：2个内存插槽  
Intel HX core i5/i7: DDR5-4800  
Intel HX core i9: DDR5-5600

注意事项：  
拆机前一定做好静电防护，可穿戴静电防护手套，静电环，或触摸其他金属物品释放身体静电。

后盖拆卸：

依次卸下D壳的八颗螺丝，可放置在螺丝盒中避免丢失。

![SongShuo_0-1689063464117.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93935iADA1446625989116/image-size/large?v=v2&px=999 "SongShuo_0-1689063464117.png")

使用专业翘片沿着机身四周，将卡扣依次脱离

![SongShuo_1-1689063565891.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93936iDA5B54AB3536611C/image-size/large?v=v2&px=999 "SongShuo_1-1689063565891.png")![SongShuo_2-1689063578663.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93937i3971E3EFAB8AD38F/image-size/large?v=v2&px=999 "SongShuo_2-1689063578663.png")

断开电源：  
卡扣脱离后，取下后盖可以看到主板全貌  
此时做任何硬件操作前，一定记住断开主板电源排线！

钳住排线两侧卡扣向下用力，使排线缓慢脱离线槽，请勿直接抓住电源线向下拽！

![SongShuo_3-1689063802370.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93938i2E24DC0118972C28/image-size/large?v=v2&px=999 "SongShuo_3-1689063802370.png")![SongShuo_4-1689063889879.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93939i5703D1E39D18D8E7/image-size/large?v=v2&px=999 "SongShuo_4-1689063889879.png")

 内存拆装：  
内存插槽两侧有卡扣，轻轻将卡扣向外掰，脱离固定后内存会向上翘起，此时就可以将内存拔掉。

![SongShuo_5-1689063985151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93940iC177F742E35DD4B8/image-size/large?v=v2&px=999 "SongShuo_5-1689063985151.png")![SongShuo_6-1689064006565.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93941iE5E3972CCD39B0D3/image-size/large?v=v2&px=999 "SongShuo_6-1689064006565.png")![SongShuo_7-1689064036460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93942iF7CBB21C867E093A/image-size/large?v=v2&px=999 "SongShuo_7-1689064036460.png")

安装内存参考上方图二

将内存金手指（金属部分）倾斜角度插入插槽，轻轻下压，两侧卡扣会固定内存，操作即可完成。

硬盘拆装：

卸下空余硬盘位的固定螺丝

![SongShuo_8-1689064150444.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93943i3B989D518BF87805/image-size/large?v=v2&px=999 "SongShuo_8-1689064150444.png")

将顶部散热片取下，硬盘会翘起，呈现张力状态，此时就可以将硬盘取下

![SongShuo_9-1689064181149.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93944iCF713BC4E6D0006B/image-size/large?v=v2&px=999 "SongShuo_9-1689064181149.png")

顶部散热片黏性较强不好脱离的话，可以将整个散热片取下，再分离开

空余硬盘位升级硬盘时，若顶部硬盘散热片覆有蓝色保护膜请撕掉

![SongShuo_11-1689064233665.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93946iCF241C9E0CB1A7FF/image-size/large?v=v2&px=999 "SongShuo_11-1689064233665.png")

将散热片底部放置主板上，对好螺丝孔，按照上方图片示例，倒序安装硬盘即可。

![SongShuo_10-1689064207383.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93945i6D7CBCEDF53CA9AA/image-size/large?v=v2&px=999 "SongShuo_10-1689064207383.png")

 收尾：

操作完毕后，切记将电池排线恢复，安装D壳后并开机

首次开机所需时间较长，耐心等待10-20分钟，出现CMOS提示后回车，即可进入系统

![SongShuo_12-1689064518753.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93948i220B3A4EAD037B24/image-size/large?v=v2&px=999 "SongShuo_12-1689064518753.png")

# ✅【使用指南】惠普笔记本如何使用OMEN Gaming Hub游戏性能浮窗

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-ru-he-shi-yongOMEN-Gaming-Hub-you-xi-xing-neng-fu-chuang/ta-p/1247270](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-bi-ji-ben-ru-he-shi-yongOMEN-Gaming-Hub-you-xi-xing-neng-fu-chuang/ta-p/1247270)*

很多玩家喜欢在游戏中使用第三方软件，浮窗实时监控游戏帧数，硬件占用率以及温度等，那么其实在OGH软件中就有这个功能，它就是Overlays

首先我们可以从软件顶部点击打开它

![SongShuo_0-1691547578449.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95002iE2A4823FD3515D81/image-size/medium?v=v2&px=400 "SongShuo_0-1691547578449.png")

弹出的界面勾选【系统核心】，性能悬浮窗就会出现，页面中可以看到CPU、GPU的温度，占用率，以及内存占用率，网速等参数

![SongShuo_1-1691547921691.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95003i764FD8C1CF271EEE/image-size/medium?v=v2&px=400 "SongShuo_1-1691547921691.png")

点击【锁】图标，可固定悬浮窗在桌面，还可以自定义开关参数，例如不想看网速点击NET即可关闭

![SongShuo_3-1691548376206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95005i6DBDA7A2AD248861/image-size/medium?v=v2&px=400 "SongShuo_3-1691548376206.png")![SongShuo_2-1691548350657.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95004i26E14B7D7E4B335D/image-size/medium?v=v2&px=400 "SongShuo_2-1691548350657.png")

另外还支持自定义界面，如字体颜色，唤醒热键，透明度。这里我们可以将透明度降低，避免浮窗遮盖游戏画面

![SongShuo_4-1691548586121.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95006i4B2F1439D33DD560/image-size/medium?v=v2&px=400 "SongShuo_4-1691548586121.png")

此时我们可以就可以在游戏过程中，实时监控性能参数了，快来试试看。

![SongShuo_5-1691548708018.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/95007i63627A4A18C7AB89/image-size/large?v=v2&px=999 "SongShuo_5-1691548708018.png")

# ✅【解决方案】惠普电脑启动游戏时弹出缺少DLL文件或运行库

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-qi-dong-you-xi-shi-dan-chu-que-shaoDLL-wen-jian-huo-yun-xing-ku/ta-p/1255505](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-qi-dong-you-xi-shi-dan-chu-que-shaoDLL-wen-jian-huo-yun-xing-ku/ta-p/1255505)*

**当启动刚下载的游戏弹出窗口提示缺少DLL文件？或者运行库？**  
**别担心，教你一招轻松解决这类问题**

**首先大多数问题都会和运行库未正常加载有关，如果你知道游戏依赖的是哪个运行库，则可以直接到软件的程序列表中找到对应的C++运行库-右键选择【更改】-【修复】**  
**（此处举例C++2015-2022）**

![SongShuo_1-1695692419874.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97060iE4C8EF2E71802308/image-size/large?v=v2&px=999 "SongShuo_1-1695692419874.png")![SongShuo_2-1695692445519.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97061i4DE2BE598D05D6FA/image-size/large?v=v2&px=999 "SongShuo_2-1695692445519.png")

**修复无效或者找不到依赖的运行库，可以到下方链接下载运行库**

[**微软官网**](https://learn.microsoft.com/zh-TW/cpp/windows/latest-supported-vc-redist?view=msvc-170)

**选择X86和X64位的**

![SongShuo_3-1695692543231.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97062i21A1F0327BC8DE3F/image-size/large?v=v2&px=999 "SongShuo_3-1695692543231.png")

**双击运行安装程序，耐心等待安装完毕后重启电脑。**

![SongShuo_4-1695692592296.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97063i412FDC82E81560CA/image-size/medium?v=v2&px=400 "SongShuo_4-1695692592296.png")![SongShuo_5-1695692599813.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97067iA9628EBDBB0EE5B0/image-size/medium?v=v2&px=400 "SongShuo_5-1695692599813.png")![SongShuo_6-1695692611926.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97068i79FAE869949D6F63/image-size/medium?v=v2&px=400 "SongShuo_6-1695692611926.png")

# ✅【使用指南】如何关闭游戏时多次点击shift键弹出的粘滞键弹窗

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-ru-he-guan-bi-you-xi-shi-duo-ci-dian-jishift-jian-dan-chu-de-zhan-zhi-jian-dan-chuang/ta-p/1258764](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-ru-he-guan-bi-you-xi-shi-duo-ci-dian-jishift-jian-dan-chu-de-zhan-zhi-jian-dan-chuang/ta-p/1258764)*

**玩游戏过程中，如果多次使用shift键，那么你可能会遇到这个弹窗**

![SongShuo_0-1697515397562.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97936iED1A6A30F9120FC9/image-size/medium?v=v2&px=400 "SongShuo_0-1697515397562.png")

**竞技类游戏，有可能还会因为它的出现导致游戏对局失败**

**其实这个功能叫【粘滞键】主要是为输入困难的用户设计的**

![SongShuo_1-1697515410237.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97937iA9A7D1C2DB063B60/image-size/medium?v=v2&px=400 "SongShuo_1-1697515410237.png")

**通常我们复制一段文字需要按Crtl+C组合键来完成。**

**开启【粘滞键】，只需要点击一次ctrl，再点击一次C，就可将文字复制**

**如何关闭粘滞键呢？**

**进入【系统设置】，选择左侧【辅助功能】选择【键盘】**

![SongShuo_2-1697515421128.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/97938i7A755DE101C71A7C/image-size/medium?v=v2&px=400 "SongShuo_2-1697515421128.png")

**将粘滞键选择为【关】即可关闭**

# ✅【解决方案】惠普电脑运行英雄联盟人物移动时出现瞬移怎么解决

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-ying-xiong-lian-meng-ren-wu-yi-dong-shi-chu-xian-shun-yi-zen-me-jie-jue/ta-p/1239688](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-ying-xiong-lian-meng-ren-wu-yi-dong-shi-chu-xian-shun-yi-zen-me-jie-jue/ta-p/1239688)*

## 问题

**人物快速点击“地板”移动和释放技能时，出现闪回，瞬移的卡顿**

## 答案

**确保网络ping值正常，可尝试将游戏设置中【移动预测】选项关闭**

![SongShuo_0-1687505189106.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93083iB538592707169A57/image-size/large?v=v2&px=999 "SongShuo_0-1687505189106.png")

若步骤无效，请将帧数上限设置为240hz测试

![SongShuo_1-1687505248135.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93084i1208CC16EBAF0D65/image-size/large?v=v2&px=999 "SongShuo_1-1687505248135.png")

# ✅【解决方案】如何解决惠普电脑游戏画面撕裂

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-pu-dian-nao-you-xi-hua-mian-si-lie/ta-p/1227195](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-ru-he-jie-jue-hui-pu-dian-nao-you-xi-hua-mian-si-lie/ta-p/1227195)*

## 

**画面撕裂一般是游戏渲染帧数和显示器帧数不一致时容易出现的情况**

答案

只有单独游戏出现画面撕裂情况，可先将游戏中的垂直同步选项开启

再去显卡控制面板设置，例如N卡【NVIDIA控制面板】并打开【管理3D设置】找到【程序设置】在列表中找到自己要调节的游戏

（如果没有的话 点击浏览找到游戏路径的启动文件添加下）  
将垂直同步选项选择为【开】并且在游戏的设置中也将垂直同步，或者叫等待垂直刷新开启，画面撕裂问题就可以解决

![SongShuo_0-1681452013632.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89888iFC8E7522BE5BC303/image-size/large?v=v2&px=999 "SongShuo_0-1681452013632.png")

若所有游戏开始出现画面撕裂，屏幕波纹情况，

请优先检查更新历史记录，卸载出现问题前的系统更新，或手动将显卡驱动替换其他版本测试。

# ✅【技术分享】惠普电脑使用HP Cloud Recovery Tool（家用）制作恢复U盘（安装预装系...

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-shi-yongHP-Cloud-Recovery-Tool-jia-yong-zhi-zuo-hui-fuU-pan-an-zhuang-yu-zhuang-xi-tong/ta-p/1226587](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-shi-yongHP-Cloud-Recovery-Tool-jia-yong-zhi-zuo-hui-fuU-pan-an-zhuang-yu-zhuang-xi-tong/ta-p/1226587)*

|  |
| --- |
| HP Cloud Recovery Tool使用提前须知  1.此方法会删除电脑所有的磁盘分区和文件，提前注意备份好数据，同时需要C盘有足够的空间。    2.制作u盘下载缓慢，卡主，初始化失败，建议替换网络，或者替换其他的电脑制作测试，替换多个网络依旧无效请搜索对应的系统版本安装文章，替换纯净版制作方式。    3.电脑需保持原硬件配置，如有升级硬件配置、更换过硬件、机器存在硬件故障、均不支持使用    4.提示u盘报错类问题，建议到磁盘管理界面删除u盘分区，u盘变为未分配的状态进行制作，也可替换u盘测试（建议空的u盘，有数据备份好数据）    5.此软件恢复的是正版授权的操作系统，部分机型预装windows10，恢复完成是Windows11，因微软对系统支持变化，无法回退Windows10，可安装纯净版Windows10使用    6.若HP Cloud Recovery Tool无法在应用商店下载，可使用如下链接下载  下载链接（将链接复制到电脑浏览器地址栏点击回车下载）  <https://hpsupport.cloudrecoverytool.download.s3.amazonaws.com/HPCloudRecoveryTool.exe> |

文章涉及两部分

1.下载HP Cloud Recovery Tool程序并制作恢复U盘

2.使用制作好的U盘安装系统

下面介绍具体的操作方法 ：

 

一、下载【HP Cloud Recovery Tool】程序制作恢复U盘。

1.左下角搜索框里输入【store 】，点击【Microsoft Store】，打开【应用商店】

![Chen_long_19-1681206206207.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89715i20A33BFE767866F3/image-size/medium?v=v2&px=400 "Chen_long_19-1681206206207.png")

 2.在右上角搜索框里输入【HP Cloud Recovery Tool】按回车，点击搜索到的软件，点击【获取】

注：安装的时候需要登录微软账户 

![Chen_long_22-1681206256633.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89716i504AD2F751965975/image-size/medium?v=v2&px=400 "Chen_long_22-1681206256633.png")

3. 下载完成后，把【应用商店】界面【关闭】掉，然后在左下角的【搜索框】里，输入【HP Cloud Recovery Tool】，并在软件上面单击【鼠标右键】，选择【以管理员身份运行】

![Chen_long_23-1681206277724.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89717i2516908D95D1EA07/image-size/medium?v=v2&px=400 "Chen_long_23-1681206277724.png")

4. 需要准备一个【32G】的U盘，点击【下一步】

注：制作中会格式化U盘，若有数据请提前备份

![Chen_long_26-1681206343245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89720iE11CD4501118B1D5/image-size/medium?v=v2&px=400 "Chen_long_26-1681206343245.png")

5. 会提示【正在初始化…】

注意：如果卡在初始化页面不动，可以暂时将网络换成手机热点，初始化结束之后点击下一步切换回正常网络即可。

![Chen_long_25-1681206325622.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89719i88389CB54436809B/image-size/medium?v=v2&px=400 "Chen_long_25-1681206325622.png")

6. 如果在要进行恢复的机器上操作，软件会自动识别机器信息，然后点击【下一步】 ；  
否则，需要勾选【我需要输入HP系统的产品ID】，并输入机器型号，点击【下一步】，以【4LE12PA#AB2】为例：

![Chen_long_27-1681206364351.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89721iF48413DBEC68B5AA/image-size/medium?v=v2&px=400 "Chen_long_27-1681206364351.png")

注：【机器型号】可以查看【保修卡】或者机器背面的【P/N号】

7. 选择用于制作的【U盘】，点击【下一步】

![Chen_long_28-1681206383232.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89723i8F9F1D0A693A822B/image-size/medium?v=v2&px=400 "Chen_long_28-1681206383232.png")

8. 软件对U盘进行分区格式化

![Chen_long_29-1681206400776.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89725iF1BDE473CA817512/image-size/medium?v=v2&px=400 "Chen_long_29-1681206400776.png")

9.自动从惠普服务器上下载系统恢复映像，大约【1.5小时】到更长时间，时间长短取决于网络环境和网络速度

![Chen_long_30-1681206424245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89726i30A8ECB679DD2341/image-size/medium?v=v2&px=400 "Chen_long_30-1681206424245.png")

10. 软件会提示是否【删除】下载的临时文件，选择【确定】

![Chen_long_31-1681206439301.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89727iD3FE4268E1DC6C7C/image-size/medium?v=v2&px=400 "Chen_long_31-1681206439301.png")

11. 点击【完成】

![Chen_long_32-1681206453310.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89728iA8A6F58B6ADE6246/image-size/medium?v=v2&px=400 "Chen_long_32-1681206453310.png")

二、使用制作好的U盘安装系统

1. 将U盘插在USB接口上，开机按【F9】，选择【U盘引导启动】，出现安装界面后选择【简体中文】，点击【确定】

![Chen_long_33-1681206474042.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89729i3E1AF30C39229D74/image-size/medium?v=v2&px=400 "Chen_long_33-1681206474042.png")

2. 选择【出厂重置】，点击【下一步】

注：此操作会将两个硬盘的数据全部清除，如果有重要数据，一定要提前备份

![Chen_long_34-1681206488102.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89730i3AAA3D5C3797CFCA/image-size/medium?v=v2&px=400 "Chen_long_34-1681206488102.png")

3. 若没有数据备份，选择【恢复而不备份您的文件】，点击【下一步】

![Chen_long_35-1681206507902.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89731iEF9F59AE8D7315EA/image-size/medium?v=v2&px=400 "Chen_long_35-1681206507902.png")

注：在恢复过程中不要断开外接电源，以免影响恢复。

4. 确认没有需要备份的文件，点击【OK】

![Chen_long_36-1681206524084.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89732i860F31018E0AB402/image-size/medium?v=v2&px=400 "Chen_long_36-1681206524084.png")

5. 开始格式化硬盘安装系统。

![Chen_long_37-1681206539276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89733iAF7454BF4C1135DC/image-size/medium?v=v2&px=400 "Chen_long_37-1681206539276.png")

6.提示【出厂映像恢复准备】，点击【跳过】

![Chen_long_38-1681206554244.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89734i37E64FEFA6FE9514/image-size/medium?v=v2&px=400 "Chen_long_38-1681206554244.png")

7. 提示【恢复准备已完成】，点击【继续】，系统将开始进行恢复

![Chen_long_39-1681206572496.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89735i02338648A6B570E9/image-size/medium?v=v2&px=400 "Chen_long_39-1681206572496.png")

注：恢复过程中系统将重启多次，时间可能持续1小时左右（根据机型不同，时间也不尽相同）

# ✅【使用指南】惠普电脑运行EPIC英文游戏如何设置中文

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-yun-xingEPIC-ying-wen-you-xi-ru-he-she-zhi-zhong-wen/ta-p/1226298](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-yun-xingEPIC-ying-wen-you-xi-ru-he-she-zhi-zhong-wen/ta-p/1226298)*

## 问题

**EPIC游戏平台上很多游戏默认语音为英文，教你如何切换中文**

## 答案

**首先我们打开EPIC游戏平台，点击右上角的【头像】--选择【设置】**

![SongShuo_0-1681106206589.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89656i9D6074928734CFC6/image-size/large?v=v2&px=999 "SongShuo_0-1681106206589.png")

**下拉找到想要修改的游戏例如【BORDERLANDS 3】无主之地3**  
**勾选上【额外命令行参数】-输入-epiclocale=zh-Hans**

![SongShuo_1-1681106278683.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89657i55540808249EC122/image-size/large?v=v2&px=999 "SongShuo_1-1681106278683.png")

**重新启动游戏即可**

# ✅【解决方案】惠普电脑运行APEX游戏启动时提示着色器缓存编译

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xingAPEX-you-xi-qi-dong-shi-ti-shi-zhe-se-qi-huan-cun-bian-yi/ta-p/1225001](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xingAPEX-you-xi-qi-dong-shi-ti-shi-zhe-se-qi-huan-cun-bian-yi/ta-p/1225001)*

## 问题

每次启动Apex时，总是提示着色器编译中

![SongShuo_0-1680511305302.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89266i9824C5CB66591D91/image-size/large?v=v2&px=999 "SongShuo_0-1680511305302.png")

## 答案

NVIDIA控制面板-管理3D设置-将着色器缓存改为【无限制】即可

![SongShuo_1-1680511427959.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89267iBAA2C8E78AB64C8D/image-size/medium?v=v2&px=400 "SongShuo_1-1680511427959.png")

若仅有【开】和【关】，可以先将选项改为【关】，保存后改为【开】再重启电脑，第一次进入游戏会提示编译，之后提示将消失

测试过的驱动版本为：466.77驱动：<https://cn.download.nvidia.com/Windows/466.77/466.77-notebook-win10-64bit-international-dch-whql.exe>

# ✅【技术分享】惠普电脑运行APEX游戏如何解锁最大144hz帧数限制

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-yun-xingAPEX-you-xi-ru-he-jie-suo-zui-da144hz-zheng-shu-xian-zhi/ta-p/1225351](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-yun-xingAPEX-you-xi-ru-he-jie-suo-zui-da144hz-zheng-shu-xian-zhi/ta-p/1225351)*

## 问题

**APEX游戏默认最大帧数为144HZ，可通过启动项命令解除限制。**

## 

## 答案

**Steam库中找到【APEX】并右键选择【属性】，【启动选项】中输入+fps\_max unlimited即可**

![SongShuo_0-1680745523478.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89385iA06DDD4BF3408F9A/image-size/large?v=v2&px=999 "SongShuo_0-1680745523478.png")

# ✅【解决方案】惠普电脑运行游戏永劫无间客户端启动报错

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-yong-jie-wu-jian-ke-hu-duan-qi-dong-bao-cuo/ta-p/1225604](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-yong-jie-wu-jian-ke-hu-duan-qi-dong-bao-cuo/ta-p/1225604)*

![SongShuo_0-1680833872452.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89489iB56A3B45E3025600/image-size/medium?v=v2&px=400 "SongShuo_0-1680833872452.png")

**答案：请关闭第三方防护软件的拦截功能，或将游戏客户端文件设置到防护软件的白名单中**

![SongShuo_1-1680833948757.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89490i3766EE8E91F0972A/image-size/medium?v=v2&px=400 "SongShuo_1-1680833948757.png")

**答案：关闭windows安全中心-设备安全性-内核隔离选项即可**

##

# ✅【解决方案】惠普电脑运行战地系列游戏启动提示”获取打开此Link2ea链接的应用“

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-zhan-de-xi-lie-you-xi-qi-dong-ti-shi-huo-qu-da-kai-ciLink2ea-lian-jie-de-ying-yong/ta-p/1223929](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-zhan-de-xi-lie-you-xi-qi-dong-ti-shi-huo-qu-da-kai-ciLink2ea-lian-jie-de-ying-yong/ta-p/1223929)*

## 问题

**战地系列游戏启动提示”获取打开此Link2ea链接的应用“无法进入游戏**

![SongShuo_0-1679984477525.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88968i1988E1CC99433D23/image-size/large?v=v2&px=999 "SongShuo_0-1679984477525.jpeg")

答案

**这个主要是EA平台的问题，可以到D:\steam\steamapps\common\Battlefield V\Installer\Origin\redist\internal  
（路径以实际游戏安装路径为准，举例D盘中的战地五）  
路径中双击EA程序 -选择【修复】即可，或者将软件卸载后，清除掉注册表等信息，双击EA程序安装即可。**

# ✅【解决方案】惠普电脑运行游戏瓦罗兰特报错VAN9001

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-wa-luo-lan-te-bao-cuoVAN9001-VAN9003/ta-p/1223315](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-wa-luo-lan-te-bao-cuoVAN9001-VAN9003/ta-p/1223315)*

## 问题

**瓦洛兰特游戏报错VAN9001-VAN9003**

![SongShuo_1-1679633073672.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88832iD95886050F1AC1AC/image-size/large?v=v2&px=999 "SongShuo_1-1679633073672.png")

## 答案

**开机多次点击F10，进入电脑BIOS界面，将其中的【安全启动】开启**

**（不同机型，BIOS界面会有不同，以实际显示为准）**

![SongShuo_0-1679632747579.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88831i80164028809C5080/image-size/medium?v=v2&px=400 "SongShuo_0-1679632747579.png")

# ✅【解决方案】瓦罗兰特报错提示试图分配材质时视讯记忆体不足

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-wa-luo-lan-te-bao-cuo-ti-shi-shi-tu-fen-pei-cai-zhi-shi-shi-xun-ji-yi-ti-bu-zu/ta-p/1223311](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-wa-luo-lan-te-bao-cuo-ti-shi-shi-tu-fen-pei-cai-zhi-shi-shi-xun-ji-yi-ti-bu-zu/ta-p/1223311)*

## 

## 问题

**游戏报错显卡记忆体不足**

![SongShuo_0-1679632230556.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/88830i9AEC5AF2956FF1CB/image-size/medium?v=v2&px=400 "SongShuo_0-1679632230556.png")

答案

**服务中找到VGC，将服务启用，将服务状态从手动改为自动解决**

# ✅【技术分享】惠普电脑如何更新机器的BIOS系统

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-geng-xin-ji-qi-deBIOS-xi-tong/ta-p/1220795](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-geng-xin-ji-qi-deBIOS-xi-tong/ta-p/1220795)*

**BIOS作为电脑的核心底层系统，直接影响着硬件运行和系统稳定性。保持BIOS版本更新，不仅能提升电脑整体性能，还能有效解决外接设备不兼容、性能调度异常等常见故障**

**以下情况，建议您考虑更新BIOS：**

|  |
| --- |
| 外接设备无法识别或运行不稳定 |
| 系统频繁出现蓝屏、死机等异常情况 |
| CPU、内存等硬件性能未达到预期 |
| 官方发布的安全补丁或功能更新 |

**更新BIOS前，请务必仔细阅读以下注意事项：**

备份重要数据： 更新BIOS存在一定风险，建议提前备份重要数据。

选择正确版本： 请务必从官方网站下载与您电脑型号完全匹配的BIOS版本。

确保供电稳定： 更新过程中切勿断电，以免造成BIOS损坏。

更新中请勿关机：更新过程中风扇会加速转动，并可能伴随多次重启，请勿关机。

**更新步骤**

1：下载BIOS

按下Win+Q组合键，输入【系统信息】并打开，【BIOS 版本/日期】一栏，可看到当前 BIOS 版本。

![SongShuo_0-1678859865168.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87586i0A89079B5B5BA4B3/image-size/medium?v=v2&px=400 "SongShuo_0-1678859865168.png")

打开【[驱动下载](https://support.hp.com/cn-zh/drivers)】页面，选择机型

![SongShuo_2-1678859955853.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87588iD06E48610A621380/image-size/medium?v=v2&px=400 "SongShuo_2-1678859955853.png")

输入序列号点击提交

![SongShuo_3-1678859972259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87589i2944EAD3D1E6EC06/image-size/medium?v=v2&px=400 "SongShuo_3-1678859972259.png")

列表中展开BIOS，点击最新版本的链接即可下载。

![SongShuo_4-1678859991252.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87590i4EC59E9D827D79F5/image-size/medium?v=v2&px=400 "SongShuo_4-1678859991252.jpeg")

**2：开始更新**

运行驱动包

![SongShuo_5-1678860070130.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87591iE7A75C70B8B2844B/image-size/medium?v=v2&px=400 "SongShuo_5-1678860070130.jpeg")

选择I accept the terms in the license agreement (我接受许可协议中的条款)

![SongShuo_6-1678860083867.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87592i2CFFA8F5E52D43FD/image-size/medium?v=v2&px=400 "SongShuo_6-1678860083867.jpeg")

路径默认，点击下一步

![SongShuo_7-1678860104955.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87593iCF94CAE06AA7630A/image-size/medium?v=v2&px=400 "SongShuo_7-1678860104955.jpeg")

进度条完成后，稍等会弹出下方窗口-点击next

![SongShuo_8-1678860122550.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87594i0295B555F34B0D43/image-size/medium?v=v2&px=400 "SongShuo_8-1678860122550.jpeg")

选择update更新，点击next

![SongShuo_9-1678860152631.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87595iFA2C90662B5A19AB/image-size/medium?v=v2&px=400 "SongShuo_9-1678860152631.jpeg")

开启了BItlocker磁盘加密的电脑，会提示暂时关闭加密，点击OK确定即可。

点击Restart NOW，会自动重启并继续完成更新

![SongShuo_10-1678860176856.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87596i5042B286D048E445/image-size/medium?v=v2&px=400 "SongShuo_10-1678860176856.jpeg")

倒计时结束后会开始更新，风扇会加速转动，请不用担心。

![SongShuo_11-1678860253483.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87597i1115980BE0A9D576/image-size/medium?v=v2&px=400 "SongShuo_11-1678860253483.png")

耐心等待进度条完成，电脑自动重启进入系统

![SongShuo_12-1678860275189.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87598iDFF5497EA4DDC4E4/image-size/medium?v=v2&px=400 "SongShuo_12-1678860275189.png")

进入系统桌面后，再次进入【系统信息】页面，查看版本是否更新完成。

**特殊情况：**

出厂搭载Win10系统，且支持升级Win11的机型，在更新完毕后出现下图提示

选择F1会自动开启TPM，即可升级win11系统

选择F2不会开启TPM, 无法升级Win11系统

但后续想要升级，可以主动进入BIOS去开启TPM。

![SongShuo_13-1678860307153.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87599i6689C0D331F90FD8/image-size/medium?v=v2&px=400 "SongShuo_13-1678860307153.png")

# ✅【技术分享】惠普电脑网络常见故障及解决方法

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-wang-luo-chang-jian-gu-zhang-ji-jie-jue-fang-fa/ta-p/1220828](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-wang-luo-chang-jian-gu-zhang-ji-jie-jue-fang-fa/ta-p/1220828)*

**本文给大家讲解一些常见的网络问题，希望能够帮助大家解决网络使用异常问题**。

**1：桌面右下角网络图标变成小地球，点击后并不会出现wifi列表（图片以无线网卡故障为例）**

![SongShuo_0-1678864436669.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87609i1CD9E0D38ADFB264/image-size/large?v=v2&px=999 "SongShuo_0-1678864436669.png")

**一般此类问题和驱动异常，静电干扰等有关，首先可以先按win+x键，出现的列表中选择【设备管理器】--展开【网络适配器】选项，看下无线网卡是否还在，一般缩写为WIFI/AC/AX，例如wifi AX 201 这个就是无线网卡。**

![SongShuo_1-1678864523042.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87610i90A6ECC22DB5B1DB/image-size/large?v=v2&px=999 "SongShuo_1-1678864523042.png")

**（不同机器配备网卡型号不同，以实际情况为准）**

**网卡出现感叹号提醒，我们可以双击网卡，在【常规】栏目下看到更多的报错故障信息，如代码10，代码43 代码56等。**

**其中代码10，43，45类的会和网卡驱动 以及设备未加载好有关，我们可以尝试以下的通用步骤先尝试解决。**

**（1）首先可以用其他正常的网络，或者正常联网的其他电脑，下载本机最新的网卡驱动。**

![SongShuo_2-1678864573060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87611iA575F7E66A062C47/image-size/large?v=v2&px=999 "SongShuo_2-1678864573060.png")

**（2）按win+q输入CMD，选择以管理员身份运行，输入**

**DISM.exe /Online /Cleanup-image /Restorehealth回车，进度条满或者进度条自动中止后输入sfc /scannow回车。**

![SongShuo_3-1678864629851.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87612iBAF67EF5AD869393/image-size/large?v=v2&px=999 "SongShuo_3-1678864629851.png")

**扫描完毕提示修复了损坏文件后 重启电脑，再去安装下载好的网卡驱动，安装完毕后重启电脑看下是否可以恢复。（如果提示无损坏文件，直接安装驱动重启电脑即可）**

**（3）如果安装驱动中出现异常报错，或者一开始网卡设备就是消失的，那么可以再加上一个静电释放的方法，释放后 再去重新安装驱动看下。**

**静电释放步骤：将电脑关机后，拔掉所有的外接设备包括电源线，然后长按开机键30秒，按够时间后插电开机。**

**2：代码56，有线和wifi同时故障报错**

**代码56 会提示windows 仍在设置此设备的类配置，这种方法替换驱动以及做网络重置命令是无效的。**

![SongShuo_5-1678864744083.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87614i753087560090782C/image-size/large?v=v2&px=999 "SongShuo_5-1678864744083.png")![SongShuo_4-1678864724859.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87613iED48265B3EA34577/image-size/large?v=v2&px=999 "SongShuo_4-1678864724859.png")

**一般是虚拟机或VPN的网络配置影响，导致网络异常，可以将机器的虚拟机 VPN 加速器类软件卸载，并且清理下残留注册表（重要）**

**可以用第三方清理工具 例如CCleaner或者电脑管家类的软件 清理完后重启下电脑正常就恢复了。**

**3：网卡设备存在，无感叹号 但是网络无法使用怎么办？**

**（1）首先我们可以先打开浏览器，地址栏输入[www.baidu.com](http://www.baidu.com/)回车，看下网页会报出什么报错代码**

**例如DNS报错比较常见。**

![SongShuo_6-1678864801073.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87615i78E24EC86BCB9621/image-size/medium?v=v2&px=400 "SongShuo_6-1678864801073.png")

**出现这种报错的情况 我们也可以先试试QQ软件是否可以登录，如果可以登录 就确定是DNS配置问题，有以下几个方法可以尝试。**

**（1）首先我们可以按win+q输入控制面板，进入控制面板界面，右上角查看方式改为【大图标】选择【网络和共享中心】--【更改适配器设置】--右键你正在使用的网络设备例如wifi就是【WLAN适配器】选择属性，找到【IPV4协议】-选择【属性】**

![SongShuo_7-1678864815592.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87616iEBA877B890A96DA8/image-size/medium?v=v2&px=400 "SongShuo_7-1678864815592.png")

**看一下IP和DNS是否是自动获取的**

![SongShuo_8-1678864829831.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87617iF63066A9B59F2256/image-size/medium?v=v2&px=400 "SongShuo_8-1678864829831.png")

**部分单位 学校会有指定的IP ，也会存在自己修改了特定DNS忘记改回来等情况**

**如果这里是自动的，并且之前网络也一直正常使用，那么我们可以继续往下操作**

**如果是有固定地址的，可以先拍照保存数值，再尝试修改。**

**（1）网络重置和DNS清理**

**按win+q输入CMD选择以管理员身份运行，输入netsh winsock reset回车**

![SongShuo_9-1678864888845.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87618iDE829F0EF36CEA74/image-size/medium?v=v2&px=400 "SongShuo_9-1678864888845.png")

**提示重置后 重启电脑看下是否可以恢复。**

**无效可以再打开CMD 管理员身份窗口输入ipconfig /flushdns回车，提示刷新DNS解析缓存 然后再重启电脑测试看下。**

![SongShuo_10-1678864901387.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87619iB36B22F33D2726C8/image-size/medium?v=v2&px=400 "SongShuo_10-1678864901387.png")

**以上操作无效 可以手动再更改下DNS地址看下，将DNS首选改为公共DNS 例如首选223.5.5.5，备用改为223.6.6.6**

**或者当地运营商的DNS地址，大家可以根据需要百度查询。**

**一般更改后就可以解决该类问题的出现，但是软件使用是非常复杂的，各种各样的特殊情况也都会有出现**

**如果更改了DNS无效，那么可以再将网卡驱动卸载，重启电脑后看下是否可以生效。**

**还可以尝试将家里的路由器 ，光猫断电一分钟，重新插电恢复工作后，手机链接wifi有网正常，再使用电脑测试下，如果可以解决一般是由于路由器本身的问题 例如长时间未重启，DNS解析功能异常等引起的 ，重启下设备即可解决**。

**4：网页提示报错 请检查你的代理设置**

**可以按win+i进入【设置】-【网络和Internet】-找到【代理】，看下手动设置代理的地方是否有开启，如果是开启状态 关闭代理设置即可**

**一般是软件影响了设置，如加速器 和一些网银客户端。**

**5：**

**同时可能还会有小伙伴遇到网络使用没有任何问题，网卡驱动也正常，但是就是右下角是小地球图标，点击后出现的网络显示无internet**

**这种情况主要是因为 电脑联网后，微软操作系统会向指定的服务器发送验证，电脑收到验证后 判断机器是有网络的，但是该服务器也会有网络波动的情况，会无法反馈网络链接的信息，导致电脑显示无internet ，但是实际上我们使用是没有问题的，这个情况其实可以正常放心使用，等待网络服务器稳定后 就可以恢复。**

![SongShuo_11-1678865004441.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87620i62C4DD11387FD537/image-size/large?v=v2&px=999 "SongShuo_11-1678865004441.png")

**可以多次尝试该文章上我们提供的网络重置CMD命令**

**也可以尝试以下注册表方法（修改网络注册表方法有风险，建议重要文件个人提前备份，注册表也备份下）**

**按组合键【Windows+R】-打开【运行】窗口，输入【regedit】，按回车**

**找到路径【HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\services\NlaSvc\Parameters\Internet】**

**将红框圈中的所有选项的值，都改成如下图所示的内容**

![SongShuo_12-1678865024898.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87621i25C604310E70A83F/image-size/medium?v=v2&px=400 "SongShuo_12-1678865024898.png")

**6：网络图标消失，使用过校园网客户端软件后出现的**

**如果网络图标消失，并且之前刚刚使用过 或者电脑存在过校园网客户端 ，如天翼，翼讯 netkeeper等**

**可以尝试以下方法解决**

**（1）鼠标右键桌面新建一个文本文档**

**输入以下内容**

Windows Registry Editor Version 5.00

[HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\EventLog]

"ServiceDLL"=hex(2):25,00,53,00,79,00,73,00,74,00,65,00,6d,00,52,00,6f,00,6f,\

  00,74,00,25,00,5c,00,53,00,79,00,73,00,74,00,65,00,6d,00,33,00,32,00,5c,00,\

  77,00,65,00,76,00,74,00,73,00,76,00,63,00,2e,00,64,00,6c,00,6c,00,00,00

"ServiceDllUnloadOnStop"=dword:00000001

"ServiceMain"="ServiceMain"

**（2）保存文件后，将文件后缀由.txt改为.reg就会变成一个注册表文件，双击导入后重启电脑即可恢复**

**（更改注册表属于风险操作，建议操作前电脑有重要数据 个人备份下。）**

**通过以上解决方法 可以大部分解决很多人的问题，但是网络问题复杂情况比较多，还会有其他的特殊情况，如果大家遇到网络无法使用的问题，以上方法操作无法解决 可以再尝试下将系统重置后看下。**

**[如何重置系统](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-shi-yong-zhong-zhi-gong-neng-hui-fu-dian-nao-xi-tong/ta-p/1219476)**

# ✅【使用指南】惠普电脑如何更换NVIDIA显卡公版驱动

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-geng-huanNVIDIA-xian-ka-gong-ban-qu-dong/ta-p/1220856](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-geng-huanNVIDIA-xian-ka-gong-ban-qu-dong/ta-p/1220856)*

**1：核实当前版本**

按下Win+x组合键，点击【设备管理器】-展开【显示适配器】—双击【NVIDIA独立显卡】-【驱动程序】标签页查看当前版本。

![微信图片_20250210123801.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116901i1A3E6170E3C4E798/image-size/large?v=v2&px=999 "微信图片_20250210123801.png")

  

**2：下载驱动**

打开[NVIDIA驱动下载](https://www.nvidia.cn/geforce/drivers/)

![微信图片_20250210125325.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116902i0AED447ABBEF1702/image-size/large?v=v2&px=999 "微信图片_20250210125325.png")  

**产品类型：**Geforce

**产品系列：**笔记本选标识Notebooks的

**产品：**选当前显卡型号

**操作系统：**选当前系统版本

**语言：**选择Chinese(Simplified) 中文简体

**下载类型：**选择Game Ready版本（游戏优化版本）

**选择最新版本下载**

![微信图片_20250210125927.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116927i52F1039C09D3D69D/image-size/large?v=v2&px=999 "微信图片_20250210125927.png")

点击获取下载，跳转后点击立即下载。

![微信图片_20250210130155.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116928i660458F37F82DDFF/image-size/large?v=v2&px=999 "微信图片_20250210130155.png")  

**3：驱动安装**

根据个人需要选择，两者皆可。

1：NVIDIA显卡驱动程序+NVIDIA 应用程序

（应用程序可自动更新驱动，优化游戏设置，监控游戏性能，若游戏存在卡顿，建议先不安装它做排除测试）

2：NVIDIA图形驱动程序

点击同意并继续

![微信图片_20250210131409.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/116954i5B97BA6A34F28B60/image-size/large?v=v2&px=999 "微信图片_20250210131409.png")  

选择【自定义】后，下个界面勾选【清洁安装】

（清洁安装会在安装中对原驱动做清理，相对比直接覆盖升级稳定性会更高）

![微信图片_20250210132022.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117007iD3760F72655A6A77/image-size/large?v=v2&px=999 "微信图片_20250210132022.png")

等待安装进度完成即可

![微信图片_20250210133048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117008i18D5E9A56AFEB3D5/image-size/large?v=v2&px=999 "微信图片_20250210133048.png")

![微信图片_20250210133052.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117009i99F6245BF71CBE81/image-size/large?v=v2&px=999 "微信图片_20250210133052.png")

**常见问题**

Q：不想装NVIDIA应用程序，清洁安装后软件依旧存在

A：这说明原本就有该程序，可手动卸载软件，再次驱动安装时不装NVIDIA应用程序即可。

Q：安装NVIDIA应用程序后，游戏的画面不是很流畅

A：可能会和NVIDIA的信息浮窗功能有关，在软件设置中将【NVIDIA信息浮窗】关闭

Q：更换驱动后感觉游戏画面不如之前鲜艳

A：可能是之前使用了RTX动态亮丽功能，在NVIDIA应用程序软件中，选择左侧【图形】中找到全局设置，将【RTX动态亮丽】功能开启

Q：拔掉电源后所有游戏锁定30帧

A：在NVIDIA应用程序软件左侧【图形】中找到全局设置，将【Battery Boost】关闭

# ✅【使用指南】惠普电脑如何设置显卡高性能参数

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-she-zhi-xian-ka-gao-xing-neng-can-shu/ta-p/1220873](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-nao-ru-he-she-zhi-xian-ka-gao-xing-neng-can-shu/ta-p/1220873)*

**1：英特尔集显**

**我们首先按win+q输入英特尔，打开搜索到的英特尔显卡控制中心**

**（如无该款软件，可到microsoft store下载）**

![SongShuo_0-1678866954460.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87644i353B0ECCE25DFAD3/image-size/large?v=v2&px=999 "SongShuo_0-1678866954460.png")

**我们找到【系统】--【功率】-将【使用电池】和【使用外接电源】下的选项都改为最高性能**

**修改此选项能够解决电脑不插电状态时亮度自动降低，以及色彩异常的情况。**

![SongShuo_1-1678866979054.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87645i6D2B614CB3870DBA/image-size/large?v=v2&px=999 "SongShuo_1-1678866979054.png")

**2：AMD显卡**

**按win+q输入Redeon，进****入AMD显卡控制台，选择设置全局图形**

![SongShuo_2-1678867006183.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87646i4B76BCAA265278CF/image-size/large?v=v2&px=999 "SongShuo_2-1678867006183.png")

**选择电子竞技，关闭[Redeon Chill]**

![SongShuo_3-1678867103482.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87647iCDB5A96AE085D0F0/image-size/large?v=v2&px=999 "SongShuo_3-1678867103482.png")

**展开高级，选择OpenGL三重缓冲【开启】**

![SongShuo_4-1678867310465.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87648iA67C7D2BBAA76C53/image-size/large?v=v2&px=999 "SongShuo_4-1678867310465.png")

**选择【显示器】GPU缩放开启，【Vari-Bright】选择禁用**

**（Vari-Bright开启 在使用电池的情况下 会出现亮度自动降低，画面色彩异常等情况）**

**3：NVIDIA显卡**

**鼠标右键桌面-出现的菜单选择NVIDIA控制面板（win11系统需要点击展开更多选项才可以看到）**

**进入显卡控制面板后-在通过预览调整图像设置这里 可以单独对性能做一个初步调节**

**进度条靠右 画面效果最佳，但是性能占用会较高**

**进度条靠左，画面效果最低，会将性能更多保证用于游戏的帧数和流畅度**

**也可以选择中间的平衡，在两者之间均衡效果。**

**如果当前游戏画面无卡顿 可以保持默认的质量显示，如果当前显卡性能无法满足游戏的需求，可以将效果调低****。**

![SongShuo_5-1678867334557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87649i5FD54D297D635A8A/image-size/medium?v=v2&px=400 "SongShuo_5-1678867334557.png")

**管理3D设置：**

**首选图形处理器【高性能NVIDIA处理器】，OpenGl渲染GPU【选择独立显卡如图3070】**

**三重缓冲【开启】（降低垂直同步的延迟感觉）**

**低延时模式【超高】**

**垂直同步【关闭】（默认保持关闭，若游戏遇到画面撕裂可以设置单独的应用程序开启）**

**监视器技术【Gsync】（需要屏幕支持，如遇到游戏画面闪烁，可以关闭该技术排除测试）**

**电源管理模式【最高性能优先】**

**纹理过滤质量【高性能】**

**首选刷新率【最高可用】**

**（不同机型 选项会有不同，以实际情况为准）**

![SongShuo_6-1678867385606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87650i4353147F56BBC315/image-size/large?v=v2&px=999 "SongShuo_6-1678867385606.png")![SongShuo_7-1678867397906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87651iEABF7DCD458BD5A9/image-size/large?v=v2&px=999 "SongShuo_7-1678867397906.png")

**配置Surround PhysX—PhysX设置处理器选择独立显卡**

**应用保存，关闭控制面板**

![SongShuo_8-1678867416193.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87652i208AD29F9BE3CC04/image-size/large?v=v2&px=999 "SongShuo_8-1678867416193.png")

**按****win+q搜索****GEFORCE EXPERIENCE**

**（如无软件 无需下载设置）**

**进入软件后，登录账户，选择右上角齿轮图标，进入常规设置。**

**WHUSPER MODE****关闭**

**BATTERY BOOST****关闭**

**（如果游戏遇到锁帧情况，并且没有开启垂直同步功能，可以来检查是否关闭这些选项）**

![SongShuo_9-1678867434789.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87653iD0B7E67EE448EB91/image-size/large?v=v2&px=999 "SongShuo_9-1678867434789.png")

**另外此软件还有一个功能，可以根据支持的游戏，通过软件智能计算配置方案 来一键调节画面设置**

![SongShuo_10-1678867449206.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87654iE7E5909401049256/image-size/large?v=v2&px=999 "SongShuo_10-1678867449206.png")

**例如我们选择【永劫无间】，选择右侧齿轮图标 可以通过进度条拖动来选择想要的游戏配置选择，这样就能够确保即使对游戏设置不了解，也能够正确的设置画面。**

![SongShuo_11-1678867468355.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87655i62D780D1EB27C57E/image-size/large?v=v2&px=999 "SongShuo_11-1678867468355.png")

**4：系统设置**

**按win+i选择系统-屏幕-显示卡，可以通过浏览文件添加游戏程序，将游戏程序设置为高性能运行状态。**

![SongShuo_12-1678867484528.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87656iE47349118662DC7A/image-size/large?v=v2&px=999 "SongShuo_12-1678867484528.png")![SongShuo_13-1678867494598.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87657iDBF13B8E84A4D0B9/image-size/large?v=v2&px=999 "SongShuo_13-1678867494598.png")

**以上就是显卡常规的高性能设置方案了。**

# ✅【解决方案】惠普暗影精灵Omen Gaming Hub软件使用介绍及常见问题解决方案

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-an-ying-jing-lingOmen-Gaming-Hub-ruan-jian-shi-yong-jie-shao-ji-chang-jian-wen-ti-jie-jue-fang-an/ta-p/1220920](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-an-ying-jing-lingOmen-Gaming-Hub-ruan-jian-shi-yong-jie-shao-ji-chang-jian-wen-ti-jie-jue-fang-an/ta-p/1220920)*

**本文分两部分**

**1：软件功能介绍**

**2：常见故障解决**

**1.软件功能介绍：**

**主页：****囊括了所有的功能选项，所有功能排列在一起更为集中，滚动的公告栏更是拥有游戏资讯，优惠活动，以及软件使用建议。**

![SongShuo_0-1678868685291.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87671iEFCBB121D0BAC6BC/image-size/large?v=v2&px=999 "SongShuo_0-1678868685291.png")

 

**我的游戏：**

 

**将电脑内所有游戏集成在OMEN软件中，拥有完整游戏库,配置游戏加速器来进一步的优化启动游戏时机器性能,未自动扫描的游戏还可以通过手动查找 添加在游戏库中。**

![SongShuo_1-1678868786773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87672i1CA07D3E3A091FDB/image-size/large?v=v2&px=999 "SongShuo_1-1678868786773.png")

 

**通过OMEN软件启动游戏后，软件自动记录游戏时间。**

![SongShuo_2-1678868861284.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87673iE6F576CCF9B6F4C5/image-size/large?v=v2&px=999 "SongShuo_2-1678868861284.png")

 

**OMEN LIGHT STUDIO：**

**强大的OMEN家族灯光调节组件，可以通过简单的设置 将你所有的OMEN RGB灯光产品联动起来**

![SongShuo_3-1678868923293.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87674i23270C58F4866705/image-size/medium?v=v2&px=400 "SongShuo_3-1678868923293.png")

 

拥有众多的预设动态效果

![SongShuo_5-1678868950781.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87676i8AF01AB3B036A3D5/image-size/medium?v=v2&px=400 "SongShuo_5-1678868950781.png")

 

**未来会支持更多的第三方品牌灯效产品**

![SongShuo_6-1678868975885.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87677i7000FEBA49BA58ED/image-size/medium?v=v2&px=400 "SongShuo_6-1678868975885.png")

 

**图库：**

**拥有高清图片的图库，可设置为壁纸，可单独下载文件。**

![SongShuo_7-1678869051557.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87678i1356C0DCF2EAA629/image-size/large?v=v2&px=999 "SongShuo_7-1678869051557.png")

 

**优化器-游戏增强：**

**通过简单的选择勾选，帮助优化游戏状态时系统的进程，服务，进一步提高游戏的速度**

**不同游戏搭配效果不同，比如老款游戏在较新硬件配置的电脑上可以开启内核分配提高兼容性**

**若游戏开启增强出现异常，请关闭加速项目。**

![SongShuo_8-1678869130190.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87679i0CF22CC5F4E5AF5F/image-size/large?v=v2&px=999 "SongShuo_8-1678869130190.png")![SongShuo_9-1678869321500.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87680iFB3552B8F4895A7E/image-size/large?v=v2&px=999 "SongShuo_9-1678869321500.png")

**优化器-系统清理：**

**点击扫描即可对系统的缓存，回收站文件，临时文件，系统日志，磁盘碎片整理做扫描优化。**

![SongShuo_10-1678869359106.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87681iA36AFD2D1F2709BB/image-size/large?v=v2&px=999 "SongShuo_10-1678869359106.png")![SongShuo_11-1678869379344.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87682iF08DDBF2DA6B9E04/image-size/large?v=v2&px=999 "SongShuo_11-1678869379344.png")![SongShuo_12-1678869406773.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87683i9181CBD74325059C/image-size/large?v=v2&px=999 "SongShuo_12-1678869406773.png")

**还可通过【计划程序】功能来设置特定时间自动清理优化**

![SongShuo_13-1678869424341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87684i1DF44BDE3A779157/image-size/large?v=v2&px=999 "SongShuo_13-1678869424341.png")

**OMEN-16：**

**（****设备名称会有不同，例如17寸机器会显示OMEN-17）**

**系统核心：基本视图状态下可在界面查看到机器的CPU GPU温度占用，内存以及硬盘的使用情况，和其他功能状态的简要显示。**

![SongShuo_14-1678869499272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87685iAFEFE56FD8DFD150/image-size/large?v=v2&px=999 "SongShuo_14-1678869499272.png")

**高级视图页面可查看到CPU和GPU的时钟频率，温度，使用率等更详细的信息。**

![SongShuo_15-1678869564816.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87686i5AAC3E4B2489382A/image-size/large?v=v2&px=999 "SongShuo_15-1678869564816.png")

**系统信息页面可查看到系统的版本，CPU GPU型号，电脑序列号，内存信息，音频设备等**

![SongShuo_16-1678869607830.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87687iB2BA997D75AF0272/image-size/large?v=v2&px=999 "SongShuo_16-1678869607830.png")

**降电压：**

**通过降电压，您将能够降低CPU功耗和减少发热量的情况下保持甚至提高性能。使用智能方法可以让惠普游戏控制中心自动为系统调整最佳降压。使用自定义模式可以手动调整核心电压偏移（不同的机器配置，支持的功能数量会有区别，以软件实际显示为准）**

![SongShuo_17-1678869651800.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87688i60222B4622883AB4/image-size/large?v=v2&px=999 "SongShuo_17-1678869651800.png")

**网络助推器：**

**通过自动或者自定义计划来轻松管理程序网络使用，设置游戏进程优先级为高，避免游戏卡顿**

**（若设置为自动，游戏延迟反而增高，可以使用手动计划调高游戏优先级，或者关闭网络助推器）**

![SongShuo_18-1678869716702.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87689i846FFA992304961C/image-size/large?v=v2&px=999 "SongShuo_18-1678869716702.png")

**性能控制；**

**支持多种模式，自由控制电脑性能。有用于降低噪音和温度的节能ECO模式、用于日常任务的平衡模式、用于游戏的狂暴模式。**

**风扇可以自由切换运行状态，【最大化运行】，【自动】以及【手动调节】**

**（不同配置机器 界面功能不同，以机器实际显示为准）**

![SongShuo_19-1678869843936.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87690i08127868AC151BFB/image-size/large?v=v2&px=999 "SongShuo_19-1678869843936.png")

灯光：

用来调节本机键盘，外设灯光

（不同机器配置，功能以实际显示为准，例如该选项只在4区RGB键盘的产品上可见）

![SongShuo_20-1678869953791.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87691i01EA911D69690297/image-size/large?v=v2&px=999 "SongShuo_20-1678869953791.png")

**显卡切换器：**

**点击Advanced optimus 右下角弹出的窗口选择仅限NVIDIA GPU即可开启显卡直连功能**

![SongShuo_21-1678869984300.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87692i94C869760745620E/image-size/large?v=v2&px=999 "SongShuo_21-1678869984300.png")

**大家注意的是不同配置电脑所支持的功能也不同的**

**例如单色键盘是不会有【灯光】选项，**

**例如50系显卡不支持显卡直连（暗影8pro笔记本除外）**

**12代CPU机器无降电压选项等**

**所以大家以电脑OMEN Gaming hub软件中实际显示的情况为准。**

**2.常见问题解决：**

**（1）性能调节选项提示VBS对话框导致性能控制失败，风扇转速手动调整失效**

![SongShuo_22-1678870134086.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87693i020A6A002253B5F3/image-size/large?v=v2&px=999 "SongShuo_22-1678870134086.png")

**解决方法：进入windows设置-选择【隐私和安全性】，进入【设备安全性】，选择【内核隔离】选项，将内存完整性设为【关闭】状态。**

![SongShuo_23-1678870167480.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87694i47C3E403655737F3/image-size/large?v=v2&px=999 "SongShuo_23-1678870167480.png")

**进入【控制面板】--【程序和功能】--选择【启动或关闭windows功能】将【虚拟机平台】【windows虚拟机监控平台】和【Hyper-v】关闭。**  
**（若使用系统为家庭版系统，则无Hyper-V,未打勾则是关闭状态）**

![SongShuo_24-1678870211921.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87695i28F83FAAFE189F16/image-size/large?v=v2&px=999 "SongShuo_24-1678870211921.png")

**点击确定后，重启电脑，然后****按win+R输入msinfo32点击确定，页面找到【设备安全性】确定是未启用状态即可。**

![SongShuo_25-1678870242818.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87696iDD3D33EE22187650/image-size/large?v=v2&px=999 "SongShuo_25-1678870242818.png")

**（2）进入游戏后windows热键，切屏快捷键等失灵**

**进入OMEN Gaming Hub软件-选择左侧【优化器】选项，将禁用windows热键功能取消勾选**。

**单游戏异常情况，可以在OGH左侧【我的游戏】中找到对应游戏，右侧关闭加速器即可。**

![SongShuo_26-1678870291290.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87697iF3580426421CF349/image-size/large?v=v2&px=999 "SongShuo_26-1678870291290.png")![SongShuo_27-1678870314291.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87698iE1635EC3FD2AF882/image-size/large?v=v2&px=999 "SongShuo_27-1678870314291.png")

**（3）软件无法打开，无法更新，功能缺失等**

**首先确保系统和BIOS为最新版本，将OGH软件卸载，然后****下载链接中的清理工具。**

**<https://h30471.www3.hp.com/hpcn/attachments/hpcn/Gaming/39668/1/ResetOCC.zip>**

**解压文件后双击resetOCC.exe程序运行清理文件，电脑会自动重启。**

**在惠普官网-支持-软件与驱动程序-笔记本/台式机-输入序列号-选择正确的系统，在驱动列表中找到OMEN SDK驱动包，下载并安装。**

![SongShuo_28-1678870447329.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87700i23AAEBE246FB02CE/image-size/large?v=v2&px=999 "SongShuo_28-1678870447329.png")

**然后打开微软商店-搜索OMEN gaming HUB安装**

**安装完毕后依次打开软件内的功能，若提示更新请再次点击更新并耐心等待，更新完毕即可。**

**（4）OMEN键无法唤醒软件**

**方法1：**

**<https://www.microsoft.com/zh-cn/p/hp-system-event-utility/9p4w8rfn9m2t?activetab=pivot:overviewtab>**

**复制连接到浏览器地址栏，跳转微软商店安装，重启电脑即可。**

**方法2：在惠普官网-支持-软件与驱动程序-笔记本/台式机-输入序列号-选择正确的系统，在驱动列表中找到快捷键驱动安装后重启即可。**

# ✅【技术分享】光影精灵八代笔记本如何拆机以及加装硬盘和内存

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-guang-ying-jing-ling-ba-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1219539](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-guang-ying-jing-ling-ba-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1219539)*

**光影精灵8（16英寸）版本为双硬盘双内存插槽配置，出厂搭载单根内存或单块硬盘配置的电脑，可根据需求升级加装。**

**15英寸版本为单M.2硬盘位，只能替换硬盘，无法加装额外硬盘。**

**硬盘规格：一个pcie 4.0x4和一个一个pcie 3.0x4**

**M.2接口，2280尺寸，单个可选512G或1TB容量，超过该容量的硬盘需个人测试。**

**内存规格：DDR5  4800mhz频率**

**支持的容量搭配：**

**16GB (8GB x2或16GB x 1)**

**24GB(8GB+16GB)**

**32GB(16GB x2)**

**拆机注意事项：**

**拆机前一定做好静电防护，可穿戴静电防护手套，静电环，或触摸其他金属物品释放身体静电。**

**后盖拆卸：**

**整机一共有八颗螺丝，均是可拆卸螺丝，依次卸下后建议用收纳盒暂放，避免螺丝丢失。**

![SongShuo_0-1678351311532.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87148i314C630AE242446F/image-size/large?v=v2&px=999 "SongShuo_0-1678351311532.png")

**螺丝依次取下后，使用拆机翘片，撬棒等从电脑出风口处缝隙较大些的地方，将翘片插入，进一步扩大缝隙，使底壳四周的卡扣脱离。**

![SongShuo_1-1678351379742.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87149i8A8A5F275C63BC38/image-size/large?v=v2&px=999 "SongShuo_1-1678351379742.png")

**底壳四周卡扣全部脱离后，就可取下后盖，看到主板**

**做更换升级硬件前，一定要断开主板电源！**

**（如图所示，将电源排线与插槽分离。抓住排线两侧的塑料卡扣向下拔出电源排线，请不要抓住电源线向下拽！）**

![SongShuo_2-1678351458036.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87150iB6EC3F3F17E27E5D/image-size/large?v=v2&px=999 "SongShuo_2-1678351458036.png")

**内存拆装：**

**内存条两侧会有固定卡扣，只需轻轻的将两侧卡扣外掰，内存条就会向上翘起，此时就可以将内存取下。**

![SongShuo_3-1678351531375.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87151i0B09B20F9CB42F25/image-size/large?v=v2&px=999 "SongShuo_3-1678351531375.png")![SongShuo_4-1678351583667.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87152i108A12753204AB7C/image-size/large?v=v2&px=999 "SongShuo_4-1678351583667.png")

**添加内存，接口有防呆设计保护，对准插槽即可区分正反面。**

![SongShuo_5-1678351686272.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87153iB6E334F9E28118E3/image-size/large?v=v2&px=999 "SongShuo_5-1678351686272.png")

**内存侧插将金手指部分（黄色金属部分）部分插入插槽，向下轻压，两侧卡扣会自动固定内存。**

![SongShuo_6-1678351737845.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87154i9B4D9C4CD2E12605/image-size/large?v=v2&px=999 "SongShuo_6-1678351737845.png")

**硬盘拆装：**

**将空余硬盘位的固定螺丝拆除，并撕开散热片导热硅胶垫上的薄膜**

![SongShuo_7-1678351878361.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87155iFC6E87877EDF7E35/image-size/large?v=v2&px=999 "SongShuo_7-1678351878361.png")

**硬盘加装时将金手指部分（黄色金属部位）插入硬盘插槽，向下轻压硬盘。**

![SongShuo_8-1678351923463.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87156i5718ED250F7A92F1/image-size/large?v=v2&px=999 "SongShuo_8-1678351923463.png")

**将散热片盖在硬盘上，通过螺丝固定硬盘和散热片。**

![SongShuo_9-1678351976065.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87157iFD26FC8E1AD9E287/image-size/large?v=v2&px=999 "SongShuo_9-1678351976065.png")

**收尾步骤：**

**1：将电源排线恢复**

**2：先将电脑底壳扣上，按下开机键后耐心等待1-2分钟，画面出现CMOS 502提示后回车进入系统**

**3：检查硬盘及内存是否有升级后的容量变化**

**4：电脑关机，将剩余螺丝固定上**

# ✅【解决方案】惠普电脑运行CS GO使用完美平台频繁出现蓝屏

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xingCS-GO-shi-yong-wan-mei-ping-tai-pin-fan-chu-xian-lan-ping/ta-p/1219563](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xingCS-GO-shi-yong-wan-mei-ping-tai-pin-fan-chu-xian-lan-ping/ta-p/1219563)*

## 问题

**CS GO使用完美平台游戏时频繁出现蓝屏，其他平台或官匹正常。**

![_0-1678354324304.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87169i1E40B9CE1BC2D024/image-size/medium?v=v2&px=400 "_0-1678354324304.png")

（不同机型，蓝屏报错会不一致）

## 答案

**平台兼容性问题，网络上很多玩家反馈，可以尝试以下两个解决方案。**

**方法1：进入windows安全中心，【设备安全性】中【关闭内核隔离】**

![_1-1678354465306.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87171iCD1ABBC274A9EAC3/image-size/medium?v=v2&px=400 "_1-1678354465306.png")

（该方法解决率较高，若无效再操作方法2）

**方法2：完美竞技平台图标右键，选择【属性】-【兼容性】-勾选【以兼容模式运行这个程序】选择【windows Vita】点击确定。**

![_2-1678354610369.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87172i1AADBED70A121310/image-size/medium?v=v2&px=400 "_2-1678354610369.png")

# ✅【技术分享】暗影精灵八代笔记本如何拆机以及加装硬盘和内存

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-an-ying-jing-ling-ba-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1219499](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/ji-shu-fen-xiang-an-ying-jing-ling-ba-dai-bi-ji-ben-ru-he-chai-ji-yi-ji-jia-zhuang-ying-pan-he-nei-cun/ta-p/1219499)*

**该电脑型号为双硬盘，双内存插槽配置**  
**出厂搭载单根内存或单块硬盘配置的电脑，可根据需求升级加装**

**硬盘规格：pcie 4.0硬盘 M.2接口，2280尺寸，单个可选512G或1TB容量，超过该容量的硬盘需个人测试。**

**内存规格：DDR5  4800mhz频率**

**支持的容量搭配  
16GB (8GB x2或16GB x 1)  
24GB(8GB+16GB)**  
**32GB(16GB x2)**

**拆机注意事项：**

**拆机前一定做好静电防护，可穿戴静电防护手套，静电环，或触摸其他金属物品释放身体静电。**

**后盖拆卸：  
整机一共有八颗螺丝，机器顶部出风口区域四颗长螺丝，底部四颗短螺丝，均为可拆卸螺丝。依次卸下后建议用收纳盒暂放，避免螺丝丢失。**

![SongShuo_0-1678344434331.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87124iBF626905840E6B09/image-size/large?v=v2&px=999 "SongShuo_0-1678344434331.png")![SongShuo_1-1678344487392.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87125i4D60A52905467370/image-size/medium?v=v2&px=400 "SongShuo_1-1678344487392.png")

**螺丝依次取下后，使用拆机翘片，撬棒等从电脑出风口处缝隙较大些的地方，将翘片插入，进一步扩大缝隙，使底壳四周的卡扣脱离。**

![SongShuo_2-1678344666606.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87126i5A4E7351C8FE4B37/image-size/large?v=v2&px=999 "SongShuo_2-1678344666606.png")

**主板电源：**

**底壳四周卡扣全部脱离后，就可取下后盖，看到主板全貌。**

**做更换升级硬件前，一定要断开主板电源！**

**（如图所示，将电源排线与插槽分离。抓住排线两侧的塑料卡扣向下拔出电源排线，请不要抓住电源线向下拽！）**

![SongShuo_3-1678344927197.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87127i1E05FCE84D6C11CD/image-size/large?v=v2&px=999 "SongShuo_3-1678344927197.png")

**内存拆装：**

**内存条两侧会有固定卡扣，只需轻轻的将两侧卡扣外掰，内存条就会向上翘起，此时就可以将内存取下。**

![SongShuo_4-1678345247078.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87128i0834E46893821D43/image-size/large?v=v2&px=999 "SongShuo_4-1678345247078.png")![SongShuo_5-1678345269851.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87129i8C2683F4D0EF9324/image-size/large?v=v2&px=999 "SongShuo_5-1678345269851.png")

**添加内存，接口有防呆设计保护。**

![SongShuo_6-1678345840889.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87130i167589643CAA384A/image-size/large?v=v2&px=999 "SongShuo_6-1678345840889.png")

**内存侧插将金手指部分（黄色金属部分）部分插入插槽，向下轻压，两侧卡扣会自动固定内存。**

![SongShuo_7-1678345858401.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87131iA8D83986DE406337/image-size/large?v=v2&px=999 "SongShuo_7-1678345858401.png")

**硬盘拆装：**

**硬盘加装时将金手指部分（黄色金属部位）插入硬盘插槽，向下轻压硬盘。**

![SongShuo_8-1678346035941.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87132iA9B64A9B49C700A2/image-size/large?v=v2&px=999 "SongShuo_8-1678346035941.png")

**螺丝固定即可。**

![SongShuo_9-1678346082410.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87133iC704C5C17392AD99/image-size/large?v=v2&px=999 "SongShuo_9-1678346082410.png")

**收尾步骤：**

**1：将电源排线恢复**

**2：先将电脑底壳扣上，按下开机键后耐心等待1-2分钟，画面出现CMOS 502提示后回车进入系统**

**3：检查硬盘及内存是否有升级后的容量变化**

**4：电脑关机，将剩余螺丝固定上**

# ✅【解决方案】惠普电脑运行游戏方舟生存进化ARK: Survival Evolved游戏画面撕裂

*来源: [https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-fang-zhou-sheng-cun-jin-huaARK-Survival-Evolved-you-xi-hua-mian-si-lie/ta-p/1219505](https://h30471.www3.hp.com/t5/you-xi-chan-pin-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-you-xi-fang-zhou-sheng-cun-jin-huaARK-Survival-Evolved-you-xi-hua-mian-si-lie/ta-p/1219505)*

## 问题

**方舟生存游戏画面撕裂**

## 答案

**游戏画面撕裂问题，通常可以通过开启N卡控制面板和游戏设置内的【垂直同步功能】解决**

**但是该游戏较为特殊，游戏设置中并无【垂直同步功能】，但可以通过修改游戏文件信息，开启隐藏垂直同步功能。**

**解决方法步骤：**

**1：N卡控制面板，管理3D设置，找到程序设置，将【方舟生存进化】游戏的垂直同步选项开启**

**2：进入游戏的安装路径ARK/ShooterGame/saved/config/WindowsNoEditor找到GameUserSetting.ini文件，并鼠标右键【打开方式】选择【记事本】打开文件。**

**3：打开文件后可以按ctrl+f搜索sync回车，找到bUseVSync=False将其中的False改为True保存文件后再进游戏即可。**

![_0-1678347485760.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87135iC8C673A9163CFF15/image-size/large?v=v2&px=999 "_0-1678347485760.png")

# ✅使用Rufus工具制作系统安装U盘

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yongRufus-gong-ju-zhi-zuo-xi-tong-an-zhuangU-pan/ta-p/1341007](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yongRufus-gong-ju-zhi-zuo-xi-tong-an-zhuangU-pan/ta-p/1341007)*

**准备工作：**1个8G的空U盘，制作工具：**[Rufus 4.7](https://www.123865.com/s/tTXHjv-GdhLh)**

**下载系统：**Win11 24H2消费版（家庭版/专业版/教育版…）迅雷复制链接下载

ed2k://|file|zh-cn\_windows\_11\_consumer\_editions\_version\_24h2\_updated\_may\_2025\_x64\_dvd\_9c776dbb.iso|6710560768|00C6FDFC835A4138D25E9E7240301106|/

 

**制作U盘：**

U盘插入电脑，运行Rufus后选择U盘设备，再加载已下载的镜像文件，并点击下方的【开始】

![_0-1745255420882.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120887i7B14CF8F28B6932A/image-size/large?v=v2&px=999 "_0-1745255420882.png")

取消默认勾选的两项，点击OK

![_1-1745255443930.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120888iEEFE9CBAF2C3F5BF/image-size/large?v=v2&px=999 "_1-1745255443930.png")

点击确定

![_2-1745255466245.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120889i4BB002739EFADDDA/image-size/large?v=v2&px=999 "_2-1745255466245.png")

耐心等待进度满

![_3-1745255480298.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120890iA0A13D57DE333BA2/image-size/large?v=v2&px=999 "_3-1745255480298.png")

提示准备就绪，代表制作完成。

![_4-1745255511133.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120891i235B5F5C032EF613/image-size/large?v=v2&px=999 "_4-1745255511133.png")

退出软件并关机，开机瞬间多次点击F9，在引导菜单中选择U盘引导。

![_5-1745255558792.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120892iD28035D41269F0A2/image-size/large?v=v2&px=999 "_5-1745255558792.jpeg")

一直点击下一步

![_6-1745255597381.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120893i4589ED0E27E39FE6/image-size/large?v=v2&px=999 "_6-1745255597381.png")![_7-1745255605945.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120894i211853EE047C7980/image-size/large?v=v2&px=999 "_7-1745255605945.png")

勾选同意删除所有内容

![_8-1745255646677.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120895iC0D2800E2734BE46/image-size/large?v=v2&px=999 "_8-1745255646677.png")

选择我没有产品密钥（后续系统联网会自动激活）

![_9-1745255667997.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120896iF9134FC9A66F6312/image-size/large?v=v2&px=999 "_9-1745255667997.png")

选择家庭版

![_10-1745255691975.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120897i8B5164CC88C22E77/image-size/large?v=v2&px=999 "_10-1745255691975.png")

没有重要数据，就依次删除所有分区，最终会合并成1个【未分配空间】（双硬盘就是两个未分配，选主硬盘的未分配）

点击下一步（装完后进桌面再分区就行）

![_11-1745255772178.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120898iD1695C1265843A06/image-size/large?v=v2&px=999 "_11-1745255772178.png")

点击安装

![_12-1745255802894.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120899i75D7351E667EC00D/image-size/large?v=v2&px=999 "_12-1745255802894.png")

耐心等待进度完成

![_14-1745255892689.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120901iFAD101128C8E4E6C/image-size/large?v=v2&px=999 "_14-1745255892689.png")

期间可能会有多次重启

![_15-1745255913657.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120902i03ED63D72A68F761/image-size/large?v=v2&px=999 "_15-1745255913657.png")

安装完成！

![_16-1745255960572.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120903i933BC5B0E4FFF173/image-size/large?v=v2&px=999 "_16-1745255960572.png")

工具来源：<https://rufus.ie/zh/>

系统来源: <https://next.itellyou.cn/>

# ✅开机在锁屏界面提示Pin不可用

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/kai-ji-zai-suo-ping-jie-mian-ti-shiPin-bu-ke-yong/ta-p/1339350](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/kai-ji-zai-suo-ping-jie-mian-ti-shiPin-bu-ke-yong/ta-p/1339350)*

**锁屏界面提示PIN不可用，设置pin出现窗口闪退或无反应，可使用以下两种解决方法**

![SongShuo_3-1744293697527.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120348i44AE2280DBDAF41E/image-size/large?v=v2&px=999 "SongShuo_3-1744293697527.png")

**解决方法一：**

按住shift键，鼠标点击右下角的【重启】

![SongShuo_1-1744293261227.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120346i818342A9F757F635/image-size/large?v=v2&px=999 "SongShuo_1-1744293261227.png")

进入恢复界面选择【疑难解答】-【高级选项】-【命令提示符】输入以下两行命令

命令1：move空格c:\windows\system32\utilman.exe空格c:\回车

命令2：copy空格c:\windows\system32\cmd.exe空格c:\windows\system32\utilman.exe回车

![SongShuo_2-1744293535445.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120347iC72327DBA79DD5C2/image-size/large?v=v2&px=999 "SongShuo_2-1744293535445.png")

关闭窗口-点击【继续】，来到锁屏界面后点击右下角【辅助功能】，弹出的窗口输入msconfig并回车

![SongShuo_4-1744293910729.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120349i359569B8A9A600B2/image-size/large?v=v2&px=999 "SongShuo_4-1744293910729.png")

将【启动类型】改为【正常启动】即可解决。

![SongShuo_5-1744294012151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120350i1CF3B6157D0AD896/image-size/large?v=v2&px=999 "SongShuo_5-1744294012151.png")

**解决方法二：**

还是这个界面输入regedit并回车，找到路径\HKEY LOCAL MACHINE\SOFTWARE\Microsoft Windows NTCurrentVersionPasswordLess\Device将DevicePasswordLessBuildVersion数值改为0

![SongShuo_6-1744294101928.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120351i44EB2AE10E7180FB/image-size/large?v=v2&px=999 "SongShuo_6-1744294101928.png")

重启电脑后就可以使用微软账户密码进行登录，进入桌面后再去将PIN删除掉及更改新pin即可

**收尾：**

1：进入注册表将刚修改的注册表选项恢复默认的数值2

2：进入C盘根目录将Utilman.exe文件剪切替换至C\windows\system32目录下即可

![SongShuo_7-1744294480577.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/120352iF7D6635A55DED616/image-size/large?v=v2&px=999 "SongShuo_7-1744294480577.png")

# ✅工作站使用SATA硬盘配置RAID5和 RAID10

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/gong-zuo-zhan-shi-yongSATA-ying-pan-pei-zhiRAID5he-RAID10/ta-p/1329697](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/gong-zuo-zhan-shi-yongSATA-ying-pan-pei-zhiRAID5he-RAID10/ta-p/1329697)*

工作站使用SATA硬盘配置RAID5和 RAID10

* **RAID 5****相关**

***一、Raid 5的基本概念及容量计算：***

RAID 5是一种使用奇偶校验的RAID级别，它可以提供数据冗余，允许在一块硬盘发生故障时仍然保持数据的完整性。RAID 5的容量计算方法如下：

1. **确定硬盘数量和容量**：假设您有n块硬盘，每块硬盘的容量为C GB。
2. **计算总容量**：RAID 5的总容量是所有硬盘容量的总和减去一块硬盘的容量，因为一块硬盘用于存储奇偶校验信息。因此，RAID 5的总容量为：

Total Capacity=(n−1)×CTotal Capacity=(*n*−1)×*C*

其中n是硬盘的数量，C是每块硬盘的容量。

1. **示例**：如果您的RAID 5阵列有5块硬盘，每块硬盘的容量为1TB，那么总容量为：

Total Capacity=(5−1)×1TB=4TBTotal Capacity=(5−1)×1TB=4TB

请注意，RAID 5的容量计算方法假设所有硬盘的容量相同。如果硬盘容量不同，总容量将由最小容量的硬盘决定。此外，实际可用容量可能因文件系统、硬盘格式化和RAID控制器的开销而略有不同。

***二、Raid5 需要的最小硬盘数量：***

RAID 5是一种使用奇偶校验的RAID级别，它至少需要3块硬盘来构建。这是因为RAID 5将数据和奇偶校验信息分布存储在所有硬盘上，当一块硬盘发生故障时，可以使用剩余的硬盘和奇偶校验信息来重建丢失的数据。因此，RAID 5的最小硬盘数为3。

***三、图解***

![Dannywu_0-1739416181651.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117119iD6BE23A0D03F7725/image-size/medium?v=v2&px=400 "Dannywu_0-1739416181651.jpeg")

***四、UEFI Raid 5创建方法（以Z8G5为例）：***

1、简单了解一下4个硬盘安装过程

![Dannywu_1-1739416181656.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117120iE6349AAAA6431223/image-size/medium?v=v2&px=400 "Dannywu_1-1739416181656.jpeg")![Dannywu_2-1739416181667.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117121iECAA729365283EB4/image-size/medium?v=v2&px=400 "Dannywu_2-1739416181667.jpeg")![Dannywu_3-1739416181680.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117123iEB943D7AED2F014D/image-size/medium?v=v2&px=400 "Dannywu_3-1739416181680.jpeg")![Dannywu_4-1739416181709.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117122i78685DD9F97D0E1D/image-size/medium?v=v2&px=400 "Dannywu_4-1739416181709.jpeg")![Dannywu_5-1739416181715.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117124iEB494AA004A5285A/image-size/medium?v=v2&px=400 "Dannywu_5-1739416181715.jpeg")

2、创建UEFI Raid5

* 首先查看BIOS设置：

1. 点击F10进入BIOS 界面，点击“security（安全）”选项卡，点击“secure boot configuration（安全引导配置）”选项，

![Dannywu_6-1739416181721.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117126i1AA5DAA34338B975/image-size/medium?v=v2&px=400 "Dannywu_6-1739416181721.png")

1. 查看“secure boot”是否勾选，若无勾选，请勾选此项

注：此选项，主要确认是否已UEFI方式引导

1. 再点击“advance（先进）”选项卡，选择“system option（系统选项）”

![Dannywu_7-1739416181726.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117125iC35753237631FD52/image-size/medium?v=v2&px=400 "Dannywu_7-1739416181726.png")

1. 勾选“sata controller raid mode（sata raid 控制器）”

![Dannywu_8-1739416181734.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117127i73B6708AC75ED339/image-size/medium?v=v2&px=400 "Dannywu_8-1739416181734.png")

* 创建Raid 5，

1. 点击UEFI Drivers，选择“Intel Vroc SATA Controller”

![Dannywu_9-1739416181737.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117128i3254DE4CB9045B18/image-size/medium?v=v2&px=400 "Dannywu_9-1739416181737.png")

注意：如果在上一个页面中，未勾选 “SATA controller raid mode”，此界面将不会出现第二个“Intel Vroc SATA Controller”选项。

1. 在UEFI Drivers 选项中创建Raid 5，再Raid level 选项，选中 raid 5，即可，本次测试硬盘数量为3，单个硬盘容量为2TB，将所有硬盘选中。

注：X 代表选中。

![Dannywu_10-1739416181755.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117130i07132CADA336FA54/image-size/medium?v=v2&px=400 "Dannywu_10-1739416181755.jpeg")![Dannywu_11-1739416181762.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117129i337FECF2E44303B7/image-size/medium?v=v2&px=400 "Dannywu_11-1739416181762.jpeg")

* 点击“Create volume”，再点击提示页面中“Yes”

![Dannywu_12-1739416181777.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117132i8056B52A68795DAF/image-size/medium?v=v2&px=400 "Dannywu_12-1739416181777.jpeg")

1. 创建成功的状态页面。

![Dannywu_13-1739416181789.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117131i28AD1B37482E0FFF/image-size/medium?v=v2&px=400 "Dannywu_13-1739416181789.jpeg")

3、此界面表示raid5 已经创建成功，保存bios修改界面后退出。

准备安装win11系统。本次测试机器带有一个ssd硬盘，考虑实验测试便捷性，将系统安装在ssd中。点击F9，选择U盘引导之后，由于开启了raid以及安全引导，安装过程无法识别到其他机械硬盘，可考虑安装硬盘驱动方法，本实验中不再赘述。

![Dannywu_14-1739416181809.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117133i48CA1697C875526B/image-size/medium?v=v2&px=400 "Dannywu_14-1739416181809.jpeg")

4、进入系统之后，查看磁盘管理，有未分配的磁盘分区，新建分区后显示3.45T。根据raid5 硬盘容量计算方式，（3-1）\*2=4TB，显示正常。随便copy一个照片，以便重建时测试。

![Dannywu_15-1739416181827.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117135i284165667713422B/image-size/medium?v=v2&px=400 "Dannywu_15-1739416181827.jpeg")

5、测试硬盘重建（rebuild）

1. 关机后取下其中一个硬盘，更换成另一个2TB硬盘，再次开机先进入系统查看，分区仍在，文件可打开。

![Dannywu_16-1739416181847.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117136iCC57C015C8996206/image-size/medium?v=v2&px=400 "Dannywu_16-1739416181847.jpeg")

1. 重启点击F10进入bios，出现如下界面，其中后加入硬盘，显示“Non-raid”状态。![Dannywu_17-1739416181853.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117134i3F665449544E4E87/image-size/medium?v=v2&px=400 "Dannywu_17-1739416181853.jpeg")
2. 点击“Non-raid physical disks”，提示Mask as normal，细节图如下，点击“non-raid”硬盘选项之后选项有变化：

![Dannywu_18-1739416181877.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117137iCB77CC3B0AC6EA63/image-size/medium?v=v2&px=400 "Dannywu_18-1739416181877.jpeg")![Dannywu_19-1739416181903.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117139iB17EA77B1096D675/image-size/medium?v=v2&px=400 "Dannywu_19-1739416181903.jpeg")![Dannywu_20-1739416181927.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117138i9131A8EC3262BA08/image-size/medium?v=v2&px=400 "Dannywu_20-1739416181927.jpeg")

1. 点击“Raid volume”-“volume 0，raid5，degraded”提示“rebuild volume”，状态如下：

![Dannywu_21-1739416181954.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117142iB4D1F17651706FF0/image-size/medium?v=v2&px=400 "Dannywu_21-1739416181954.jpeg")![Dannywu_22-1739416181976.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117141i461CFDBF46C21488/image-size/medium?v=v2&px=400 "Dannywu_22-1739416181976.jpeg")![Dannywu_23-1739416181996.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117140i40822FBE4B540C69/image-size/medium?v=v2&px=400 "Dannywu_23-1739416181996.jpeg")

* 至此创建raid 5，以及模拟硬盘损坏，更换其中一个硬盘之后的“rebuild”状态完成，至于“rebuild”时间，将z8g5机器放置一个晚上，测试rebuild时间，未完成。

***另附“Strip size”做简单描述：***

"Strip size"（条带大小）是RAID技术中的一个术语，它指的是在RAID阵列中，特别是RAID 0、RAID 5、RAID 6等条带化RAID级别中，数据被分割成的块（或条带）的大小。这些数据块在多个硬盘上分布存储，以提高读写性能。

具体来说，"strip size"定义了在条带化RAID级别中，单个硬盘上连续数据块的大小，以及这些数据块在不同硬盘间分布的间隔。例如，如果"strip size"设置为64KB，那么在RAID 5阵列中，每64KB的数据会被写入一个硬盘，接下来的64KB数据会被写入下一个硬盘，以此类推。

"Strip size"的选择对性能有重要影响：

1. **较小的条带大小**：可以提高多个硬盘并行读写的能力，从而提高性能，但可能会增加CPU的负载，因为需要处理更多的数据块。
2. **较大的条带大小**：可能会减少CPU负载，但可能会降低多个硬盘并行读写的效果，特别是在写入操作时。
3. **最佳条带大小**：取决于具体的应用场景和工作负载。对于随机读写密集型应用，较小的条带大小可能更有效；而对于顺序读写密集型应用，较大的条带大小可能更合适。

在配置RAID阵列时，通常需要根据具体的存储需求和性能要求来确定最佳的"strip size"。不同的RAID控制器和操作系统可能提供不同的默认"strip size"选项，也可以根据需要进行调整。

* **RAID 10****相关：**

***一、Raid 10 的基本概念及容量计算方法：***

RAID 10，也称为RAID 1+0或RAID 0+1，是一种结合了RAID 1（镜像）和RAID 0（条带化）的存储配置。这种配置旨在提供高性能和数据冗余。以下是RAID 10的一些关键特点：

1. **性能**：RAID 10通过RAID 0的条带化提高了读写性能，特别是写入性能。
2. **数据冗余**：RAID 10通过RAID 1的镜像提供了数据冗余，这意味着即使一块硬盘发生故障，数据也不会丢失。
3. **最少硬盘数量**：RAID 10至少需要4块硬盘，因为需要至少两组硬盘来进行镜像，每组至少需要两块硬盘。
4. **容量计算**：RAID 10的总容量是所有硬盘容量总和的一半，因为每块硬盘的数据都被镜像到另一块硬盘上。
5. **重建时间**：RAID 10的数据重建时间比RAID 1快，因为数据分布在多个硬盘上。
6. **成本**：由于需要更多的硬盘来实现镜像和条带化，RAID 10的成本相对较高。
7. **适用场景**：RAID 10适用于需要高性能和高数据冗余的场景，如数据库服务器、虚拟化环境和高端企业存储系统。
8. **管理复杂性**：RAID 10的配置和管理比单一的RAID 0或RAID 1更复杂。
9. **热备硬盘**：在某些配置中，可能会添加热备硬盘以进一步提高数据的可靠性和容错能力。

RAID 10提供了一个很好的性能和数据保护的平衡，但也需要更多的硬盘和更高的管理成本。在实施RAID 10时，应确保所有硬盘的容量相同，以避免存储空间的浪费。

复制再试一次分享

***二、RAID 10的容量计算方法。***

RAID 10是RAID 1和RAID 0的组合，它将数据首先进行镜像，然后对镜像的数据进行条带化，因此具备了RAID 0的性能优势和RAID 1的数据冗余能力。对于RAID 10，总容量的计算公式是：总容量 = (硬盘数量 / 2) × 最小硬盘容量。这意味着RAID 10的实际可用存储容量是所有硬盘容量总和的一半。例如，如果您有4块1TB的硬盘，RAID 10的总容量将是2TB。

***三、图解***

![Dannywu_24-1739416181997.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117143i6208B86FF733A038/image-size/medium?v=v2&px=400 "Dannywu_24-1739416181997.jpeg")

***四、创建Raid 10方法***

1. BIOS 设置方法以及注意事项与Raid 5设置相同，可详情参考。
2. 创建Raid 10

* 点击F10进入BIOS，选择UEFI Driver（Uefi 驱动器），raid level 选项，选择“raid 10”，在选中所有硬盘，本次实验硬盘数量为4。

![Dannywu_25-1739416182018.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117144i4EB9A08C0239BEF7/image-size/medium?v=v2&px=400 "Dannywu_25-1739416182018.jpeg")![Dannywu_26-1739416182040.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117145i88DA87AD67CC9CEF/image-size/medium?v=v2&px=400 "Dannywu_26-1739416182040.jpeg")

* 点击“Creat volume”，再点击Yes，创建成功

![Dannywu_27-1739416182069.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117146i5B68FB8D2FA8B678/image-size/medium?v=v2&px=400 "Dannywu_27-1739416182069.jpeg")

* 创建成功后，显示状态：

![Dannywu_28-1739416182096.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117147iBA4D1AC9505FF70E/image-size/medium?v=v2&px=400 "Dannywu_28-1739416182096.jpeg")

* F10保存，退出后，查看系统下磁盘管理状态如下，新创建的raid 分区，显示为未分配，并且未格式化状态，有提示选择分区格式，本次选择GPT 格式后，显示未分配分区。

![Dannywu_29-1739416182122.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117148i94960980F0EF188D/image-size/medium?v=v2&px=400 "Dannywu_29-1739416182122.jpeg")![Dannywu_30-1739416182145.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117151i1B2999171F46F3D4/image-size/medium?v=v2&px=400 "Dannywu_30-1739416182145.jpeg")

* 对未分配分区进行格式化分区并分配盘符，本次为了方便分成一个分区。Copy一个文件，用户重建时测试。

![Dannywu_31-1739416182188.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117149i942023F8F6A774CE/image-size/medium?v=v2&px=400 "Dannywu_31-1739416182188.jpeg")![Dannywu_32-1739416182204.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117150i52B91E088FF893D1/image-size/medium?v=v2&px=400 "Dannywu_32-1739416182204.jpeg")

* 测试丢失一个硬盘，重建raid ，取下一个硬盘后，系统下分区显示正常，并且文件可以打开。

![Dannywu_33-1739416182221.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117153iAB9EFA1F555372C3/image-size/medium?v=v2&px=400 "Dannywu_33-1739416182221.jpeg")![Dannywu_34-1739416182239.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117152iB2E6E2A86F972BE4/image-size/medium?v=v2&px=400 "Dannywu_34-1739416182239.jpeg")

* 查看BIOS状态，会显示，raid 10 normal状态，

![Dannywu_35-1739416182257.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117154iE9DCE17D3BAB994F/image-size/medium?v=v2&px=400 "Dannywu_35-1739416182257.jpeg")

* 取下三个硬盘，后bios显示 raid10 failed

![Dannywu_36-1739416182275.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117155i408151CF77C46E86/image-size/medium?v=v2&px=400 "Dannywu_36-1739416182275.jpeg")![Dannywu_37-1739416182291.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117156i3505800542017D87/image-size/medium?v=v2&px=400 "Dannywu_37-1739416182291.jpeg")

* 将三个硬盘分别安装后，首次进入bios界面，多出两个选项“reset to normal”和“reset to degraded”

![Dannywu_38-1739416182308.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117158iF2A299251FC40364/image-size/medium?v=v2&px=400 "Dannywu_38-1739416182308.jpeg")

* 点击“reset to degraded”，提示警告，点击YES，开始重建。

![Dannywu_39-1739416182327.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117159i0B6D318B2A97D54D/image-size/medium?v=v2&px=400 "Dannywu_39-1739416182327.jpeg")![Dannywu_40-1739416182343.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117160i2FB7AC8294A6A5BD/image-size/medium?v=v2&px=400 "Dannywu_40-1739416182343.jpeg")![Dannywu_41-1739416182360.jpeg](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117161i0D9DD6D3A8CB8D5F/image-size/medium?v=v2&px=400 "Dannywu_41-1739416182360.jpeg")

注：测试rebuild时间一个晚上大概24小时，未完成，可能需要更长时间，拒绝硬盘容量。

# ✅【使用指南】关于z2 g9 metal holder （固定支架）

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-guan-yuz2-g9-metal-holder-gu-ding-zhi-jia/ta-p/1310576](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-guan-yuz2-g9-metal-holder-gu-ding-zhi-jia/ta-p/1310576)*

对于z2 g9的机型，会遇到询问为什么有的机器带有固定支架，而有的没有呢？所谓固定支架，如下图

![Dannywu_2-1727171234230.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111983iF5000F2485B817B6/image-size/medium?v=v2&px=400 "Dannywu_2-1727171234230.png")![Dannywu_3-1727171241798.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111984i9F4FEB38C587F32F/image-size/medium?v=v2&px=400 "Dannywu_3-1727171241798.png")

一般来说，对于700w电源的机型会配有此固定支架（具体情况请已机器实际情况为准）只是列举出支架类型便于了解。

而对于配置了显卡的机型 很有可能会同时配有风扇，具体配置状态可参考下图

![Dannywu_4-1727171951422.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111985iE437289A15628748/image-size/medium?v=v2&px=400 "Dannywu_4-1727171951422.png")

综上，不是所有机器都会配有固定支架。

# ✅【技术分享】Win11系统中，笔记本外接显示器，扩展模式下如何让两个屏幕显示不同桌面壁纸

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-Win11xi-tong-zhong-bi-ji-ben-wai-jie-xian-shi-qi-kuo-zhan-mo-shi-xia-ru-he-rang-liang-ge-ping-mu-xian-shi-bu-tong-zhuo-mian-bi-zhi/ta-p/1309307](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-Win11xi-tong-zhong-bi-ji-ben-wai-jie-xian-shi-qi-kuo-zhan-mo-shi-xia-ru-he-rang-liang-ge-ping-mu-xian-shi-bu-tong-zhuo-mian-bi-zhi/ta-p/1309307)*

解决方案：

右击桌面空白处--个性化---背景，

在要设置为桌面背景的图片上点击鼠标右键，

可以选择把图片设置为哪个显示器的桌面背景。

![Dannywu_2-1726308617085.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111684i8CF3763BE9279492/image-size/medium?v=v2&px=400 "Dannywu_2-1726308617085.png")

# ✅【技术分享】如何创建UEFI RAID

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-chuang-jianUEFI-RAID/ta-p/1309316](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-chuang-jianUEFI-RAID/ta-p/1309316)*

1.开机连续点击 F10 进入 BIOS，选择【UEFI Drivers】。如果硬盘连接的是 SATA

接口，选择【intel(R)RSTe SATA Controller】选项。如果连接的是 Ssata 接口选择

【inter(R)RSTe Ssata Controller】选项

![Dannywu_10-1726308795194.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111685iFD2E89322F5A9816/image-size/medium?v=v2&px=400 "Dannywu_10-1726308795194.png")

2.进入后选择【Create RAID Volume】，可以创建新的 RAID。

![Dannywu_11-1726308814088.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111686iFB2C58E82B05B149/image-size/medium?v=v2&px=400 "Dannywu_11-1726308814088.png")

3.【RAID Level】处选择需要设置的 RAID 级别

![Dannywu_12-1726308831820.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111687iCAFF177FB6367FD6/image-size/medium?v=v2&px=400 "Dannywu_12-1726308831820.png")

4.在硬盘信息下方，可选择想要创建新 RAID 的硬盘。

![Dannywu_13-1726308843597.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111688iE38F1004FC5DB7DF/image-size/medium?v=v2&px=400 "Dannywu_13-1726308843597.png")

5.如果需要使用哪块硬盘，就将哪块硬盘下方选框中改成【X】。

![Dannywu_14-1726308855664.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111689i647C3EB69FD9756D/image-size/medium?v=v2&px=400 "Dannywu_14-1726308855664.png")

6. 点击硬盘信息后面的【问号】，可以查看对应硬盘的详细信息

![Dannywu_15-1726308870800.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111690i649BF5DC7FA111F0/image-size/medium?v=v2&px=400 "Dannywu_15-1726308870800.png")

7.选择完需要组成 RAID 的硬盘后，点击下方【Create Volume】创建 RAID

![Dannywu_16-1726308880679.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111691iBA3B61C2E45AAA09/image-size/medium?v=v2&px=400 "Dannywu_16-1726308880679.png")

8.创建完成后会自动返回到上一级界面，在创建 RAID 下面会多出来一行刚刚创建的 RAID 信息

![Dannywu_17-1726308891173.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111692i5544F4338570EFE1/image-size/medium?v=v2&px=400 "Dannywu_17-1726308891173.png")

# ✅【技术分享】HP Z800 等系列老款工作站如何创建Intel RAID

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-HP-Z800-deng-xi-lie-lao-kuan-gong-zuo-zhan-ru-he-chuang-jianIntel-RAID/ta-p/1309332](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-HP-Z800-deng-xi-lie-lao-kuan-gong-zuo-zhan-ru-he-chuang-jianIntel-RAID/ta-p/1309332)*

1、 开机看到屏幕提示按 Ctrl+I 组合键进入 Intel SATA RAID 控制器界面 , 看到所有的硬盘状态是 Non-RAID DISK 状态，点击“ 1.Creat RAID Volume ”进入 RAID 创建界面。

![Dannywu_5-1726312676079.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111698iD7FD5D829878C442/image-size/medium?v=v2&px=400 "Dannywu_5-1726312676079.png")

2、 创建 RAID 界面介绍：

Name ：自定义当前 RAID 的名字。

RAID Level ：选择要创建的 RAID 级别，此处硬盘数量不同选项也会不同（ RAID0 ：至少要 2 块硬盘； RAID1 ：必须 2 块硬盘； RAID5 ：至少要 3 块硬盘； RAID10 ：需要 4 块硬盘。）

Disks ：选择要加入 RAID 的硬盘。

Capacity ：组建 RAID 后 RAID 卷的容量。

Greate Volume ：创建 RAID 按钮，确认好以上的 4 项信息后点击此选项创建 RAID 。

![Dannywu_6-1726312695656.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111699iB656752D4D4FB99B/image-size/medium?v=v2&px=400 "Dannywu_6-1726312695656.png")

3 、此时会出现警告提示，作为 RAID 成员的硬盘上的数据全部会丢失，点击键盘上的“ Y ”键继续。

![Dannywu_7-1726312709717.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111700i2EF92F0ED32E78B4/image-size/medium?v=v2&px=400 "Dannywu_7-1726312709717.png")

4 、创建好 RAID 后可以看到当前的 RAID Level ，之前硬盘的“ Non-RAID DISK ”状态已经变成“ Member Disk ”状态，表明 RAID 创建成功。

![Dannywu_8-1726312723475.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111701iFA0669117E71D89B/image-size/medium?v=v2&px=400 "Dannywu_8-1726312723475.png")

5 、回到主界面，选择“ 5. Exit ”选项退出 RAID 控制器，会出现警告，按键盘上的“ Y 键”即可。

![Dannywu_9-1726312736134.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/111702i382B843605B3CB11/image-size/medium?v=v2&px=400 "Dannywu_9-1726312736134.png")

# ✅【使用指南】HP 2系列台式机如何修改开机Logo

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-2xi-lie-tai-shi-ji-ru-he-xiu-gai-kai-jiLogo/ta-p/1299541](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-HP-2xi-lie-tai-shi-ji-ru-he-xiu-gai-kai-jiLogo/ta-p/1299541)*

HP Pro 200 系列机器修改开机Logo，需要下载Logo修改工具

1.下载【 ACLWIN\_2.02\_Correct 】，将文件夹放置【C盘根目录】下

![Dannywu_21-1720691686688.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108982i85DD9F9085C81170/image-size/medium?v=v2&px=400 "Dannywu_21-1720691686688.png")

2.将新的logo图片命名为【Customimage】，放置在【ACLWIN\_2.02\_Correct】文件夹中的【x64】文件夹内，路径如下图所示

![Dannywu_22-1720691695480.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108983i4867374865EF59AD/image-size/medium?v=v2&px=400 "Dannywu_22-1720691695480.png")

图片格式：小于32KB ，1024X768 分辨率以下，jpg格式

3.在任务栏的【搜索】对话框（放大镜图标）中输入【CMD】，检索到【命令提示符】，选择【以管理员身份运行】

![Dannywu_23-1720691705261.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108984i651AA12F99CF1907/image-size/medium?v=v2&px=400 "Dannywu_23-1720691705261.png")

4.在打开的【管理员：命令提示符】窗口中依次输入如下方括号中的命令

首先输入【CD C:\ACLWIN\_2.02\_Correct】，按【回车键】

然后输入【CD x64】，按【回车键】

最后输入【ACLWINx64.exe Customimage.jpg /IL】，按【回车键】

![Dannywu_24-1720691718146.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108985iE7B2919E9F45E293/image-size/medium?v=v2&px=400 "Dannywu_24-1720691718146.png")

5.待命令运行完毕后，关闭命令提示符窗口，重启电脑，logo更换完毕

![Dannywu_25-1720691728726.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108986iBBDC4C90060C753E/image-size/medium?v=v2&px=400 "Dannywu_25-1720691728726.png")

6.如果想恢复出厂logo或者更换新的logo图片，首先需要删除当前logo图片，还是在【管理员：命令提示符】中依次输入如下方括号中的命令

首先输入【CD C:\ACLWIN\_2.02\_Correct】，按【回车键】

然后输入【CD x64】，按【回车键】

最后输入【ACLWINx64.exe /DL】，按【回车键】

![Dannywu_26-1720691740541.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108987i4C928BE1EB7CDA02/image-size/medium?v=v2&px=400 "Dannywu_26-1720691740541.png")

7.待命令运行完毕后，关闭命令提示符窗口，重启电脑，logo恢复出厂图片，如下图所示

![Dannywu_27-1720691749629.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/108988i173A107DD457D6D1/image-size/medium?v=v2&px=400 "Dannywu_27-1720691749629.png")

8.添加新的logo照片，重复步骤【2至5】即可

注：如果操作系统位数是32位，将图片放置在x32文件夹下，命令中的【CD x64】替换为【CD x32】、【ACLWINx64.exe】替换为【ACLWIN.exe】即可

# ✅【技术分享】瘦客户机普通用户级别如何取消修改时间权限？

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-pu-tong-yong-hu-ji-bie-ru-he-qu-xiao-xiu-gai-shi-jian-quan-xian/ta-p/1304700](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-pu-tong-yong-hu-ji-bie-ru-he-qu-xiao-xiu-gai-shi-jian-quan-xian/ta-p/1304700)*

对于瘦客户机会有管理员模式以及用户模式两种，为了方便管理，会在普通用户界面做更进一步限制，限制修改系统时间，那么如何实现呢？可参考如下信息：系统为 thinPro 8版本

打开“控制面板-外观rhinpro配置 -应用程序中 取消日期和时间”

![Dannywu_0-1723796109897.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110436iA5BF9DC41982D2F0/image-size/medium?v=v2&px=400 "Dannywu_0-1723796109897.png")

取消后修改系统时间页面将无法打开。

# ✅【技术分享】确认vroc 的使用情况

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-que-renvroc-de-shi-yong-qing-kuang/ta-p/1304709](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-que-renvroc-de-shi-yong-qing-kuang/ta-p/1304709)*

众所周知，Z 系列工作站，Z4 Z6 Z8 在ssd做raid的时候，都需要添加Intel vroc 模块，才能支持设置raid。那么如何查看是否有vroc模块，或者是否配置呢？建议参考bios信息。

1、有vroc模块的情况下   bios-advanced-slot-m.2 ssd选项下 将raid功能设置为enable后 uefi选项下会有intel virtual raid on cpu选项，      如果没有vroc   ，m.2 raid下enable raid是灰色的不可选   无法配置raid

![Dannywu_0-1723798854296.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110439i68DDE1871BE65B51/image-size/medium?v=v2&px=400 "Dannywu_0-1723798854296.png")![Dannywu_1-1723798861780.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110440iF1BE701224753D48/image-size/medium?v=v2&px=400 "Dannywu_1-1723798861780.png")

2、如果有vroc模块 的情况下，bios下的系统信息 ，高级选项下有模块会显示，  标准的 还是性能级的  下图是g4机器截图，可以作为参考

![Dannywu_2-1723798979812.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110441iBBCA9BBFAFF754AC/image-size/medium?v=v2&px=400 "Dannywu_2-1723798979812.png")

# ✅【使用指南】Z2 SFF G5 如何清CMOS

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-SFF-G5-ru-he-qingCMOS/ta-p/1304675](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-SFF-G5-ru-he-qingCMOS/ta-p/1304675)*

关机断电，取下机箱侧盖板，长按【CMOS 按钮】不松手，持续30秒钟后松手，完成清CMOS。

![_0-1723793424010.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110420i204A6703FF13B318/image-size/medium?v=v2&px=400 "_0-1723793424010.png")

# ✅【使用指南】Z2 TWR G5 如何清CMOS

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-TWR-G5-ru-he-qingCMOS/ta-p/1304678](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-TWR-G5-ru-he-qingCMOS/ta-p/1304678)*

关机断电，取下机箱侧盖板，长按【CMOS 按钮】不松手，持续30秒钟后松手，完成清CMOS。

![_0-1723793574785.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110422iED1881633BD4976C/image-size/medium?v=v2&px=400 "_0-1723793574785.png")

# ✅【使用指南】Z2 Mini G5 如何清CMOS

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-Mini-G5-ru-he-qingCMOS/ta-p/1304684](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-Z2-Mini-G5-ru-he-qingCMOS/ta-p/1304684)*

1. 打开机箱上盖板，滑动释放闩锁 (1)，然后将顶盖提离计算机 (2)

![_0-1723793660096.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110424i52C90FB651D71AC5/image-size/medium?v=v2&px=400 "_0-1723793660096.png")

2. 向下触动机箱底盖板开启按钮，取下机箱底盖板。

![_1-1723793660098.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110425i881CB116883481A0/image-size/medium?v=v2&px=400 "_1-1723793660098.png")![_2-1723793660101.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110426i09B3A4820D767C50/image-size/medium?v=v2&px=400 "_2-1723793660101.png")

3. 翻转机箱，取下机箱底盖板，找到如图标注的【CMOS 按钮】，长按【CMOS 按钮】不松手，持续30秒钟后松手，完成清CMOS。

![_3-1723793660106.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/110427iB8A086E4E812B267/image-size/medium?v=v2&px=400 "_3-1723793660106.png")

# ✅【技术分享】瘦客户机如何通过thinupdate安装windows补丁

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-ru-he-tong-guothinupdate-an-zhuangwindows-bu-ding/ta-p/1290979](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-shou-ke-hu-ji-ru-he-tong-guothinupdate-an-zhuangwindows-bu-ding/ta-p/1290979)*

以T638为例进行操作

1.如何下载

1.1系统下打开thinupdate软件,选择第五项查看windows操作系统的可用更新

![Dannywu_0-1715943873903.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106577iCB12A9C680C27575/image-size/medium?v=v2&px=400 "Dannywu_0-1715943873903.png")

1.2列出可用补丁

![Dannywu_1-1715943889994.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106578i42DE11C4E53A6375/image-size/medium?v=v2&px=400 "Dannywu_1-1715943889994.png")

1.3查看瘦客户机系统版本以便查找对应的补丁

![Dannywu_2-1715943910050.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106579i0F718BA834087A56/image-size/medium?v=v2&px=400 "Dannywu_2-1715943910050.png")![Dannywu_3-1715943919465.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106580iF53EF4830582E026/image-size/medium?v=v2&px=400 "Dannywu_3-1715943919465.png")

1.4选中所需补丁,选择下载路径,即可下载

![Dannywu_5-1715943982301.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106582iF8E1A8C54DDA2D26/image-size/medium?v=v2&px=400 "Dannywu_5-1715943982301.png")\*\*可以直接下载至瘦客户机上,或者在其他电脑安装thinupdate软件,下载后拷贝到需要安装补丁的瘦客户机上安装.  

2.如何安装

2.1打开补丁所在文件夹,查看文件为.cab格式

![Dannywu_6-1715943997068.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106583i57E5AE86DDD6C989/image-size/medium?v=v2&px=400 "Dannywu_6-1715943997068.png")

2.2在搜索框中输入“命令提示符”或cmd,然后单击“以管理员身份运行”,打开DOS窗口,运行以下命令: dism.exe /online /add-package /packagepath:

![Dannywu_7-1715944013814.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106584iBF5C85872EE92EE8/image-size/medium?v=v2&px=400 "Dannywu_7-1715944013814.png")

稍等片刻,等待补丁包运行完成,如果文件较大,需要时间较长

![Dannywu_8-1715944029978.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106585i2F17B12AB511CACC/image-size/medium?v=v2&px=400 "Dannywu_8-1715944029978.png")

3.验证安装完成

3.1打开控制面板中程序和功能,选择已安装的更新查看,补丁已经安装完成.

![Dannywu_9-1715944048514.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106586iCE87D52A6856F67D/image-size/medium?v=v2&px=400 "Dannywu_9-1715944048514.png")

# ✅【技术分享】如何设置网络唤醒

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-she-zhi-wang-luo-huan-xing/ta-p/1290717](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-ru-he-she-zhi-wang-luo-huan-xing/ta-p/1290717)*

网络唤醒功能设置，最近比较频繁遇见，如下较为详细的设置方式，可作为参考，举例为UEFI bios，通常 Z6 Z8 Z4 工作站所用bios界面

1、启动选项中开启网络引导关闭fast boot(去掉fast boot的对号，保修Network（PXE）的对号)

![Dannywu_1-1715835828043.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106490i4D70CAAE120020DE/image-size/medium?v=v2&px=400 "Dannywu_1-1715835828043.png")

2、内置设备选项中首先确认AMT端口开启；wake on lan选项有三个选项，第一个关闭，不多描述；第二个引导至本地硬盘和第三个引导至网络，取决于唤醒后是要通过网络启动系统还是本地硬盘启动系统，大多数应该选引导至本地硬盘。

![Dannywu_2-1715835875052.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106491iA3C2BFF2259EEC10/image-size/medium?v=v2&px=400 "Dannywu_2-1715835875052.png")

3、 AMT选项是默认的不开启的。当bios和系统下网卡都设置完，如果用户的网卡灯还是不亮的情况下可以尝试带用户查看该选项，不排除有些用户会开启该选项。

![Dannywu_3-1715835896161.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106492i50BE3437DEA374E5/image-size/medium?v=v2&px=400 "Dannywu_3-1715835896161.png")

以上就是BIOS中需要注意和设置的选项，1和2是必改项，3是选项性修改。

接下来确认系统下的设置。先与用户确认好操作系统版本和网卡驱动版本（优先建议使用HPIA更新所有驱动到最新）

1 、需要确认网卡驱动是否是官网最新版本（根据经验，此项非常重要，很多设置不成功的案例，均是网卡非最新版本，因此一定保证网卡为最新官网驱动版本。）

![Dannywu_4-1715835950540.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106493iA792187569A5E194/image-size/medium?v=v2&px=400 "Dannywu_4-1715835950540.png")

2、 确认网卡属性里面电源管理里面允许网卡唤醒功能开启。

![Dannywu_5-1715836157176.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106494iC2EF4CFB1C63F6CD/image-size/medium?v=v2&px=400 "Dannywu_5-1715836157176.png")

3、确认网卡属性里面高级选项里面唤醒魔包选选项是否开启。

![Dannywu_6-1715836175962.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106495i4D023061602D7070/image-size/medium?v=v2&px=400 "Dannywu_6-1715836175962.png")

4、 确认网卡属性中高级选项里面PME选项是否启用，该选项是新的网卡驱动更新后多出的选项，如果该选项关闭也会导致网口关机后插上网线灯不亮，从而引起无法唤醒情况。（另有些设置中无此选项，那么请保证网卡驱动为最新版本）

![Dannywu_7-1715836207906.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106496i77A8E5E853089FC6/image-size/medium?v=v2&px=400 "Dannywu_7-1715836207906.png")

5、设备管理器中系统设备里面的intel management engine interface选项关闭节能，运行次设备唤醒计算机开启。

![Dannywu_8-1715836250067.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106497i3CC7B4E8EA37DEAD/image-size/medium?v=v2&px=400 "Dannywu_8-1715836250067.png")

6 、电源选项中关闭“启用快速启动”

![Dannywu_9-1715836268572.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/106498i49BD8D5EBD59B194/image-size/medium?v=v2&px=400 "Dannywu_9-1715836268572.png")

以上操作和设置可以解决大部分无法唤醒情况，大多数网卡插上网线灯亮的情况下都可以唤醒。

如果还是不能唤醒，就需要单独确认用户网络唤醒，再确认网卡灯插上网线是否可以正常亮。

# ✅惠普电脑如何进行硬件检测

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/hui-pu-dian-nao-ru-he-jin-xing-ying-jian-jian-ce/ta-p/1240472](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/hui-pu-dian-nao-ru-he-jin-xing-ying-jian-jian-ce/ta-p/1240472)*

**当电脑出现蓝屏/卡顿/死机/或硬件功能不可用的情况，可通过UEFI诊断工具进行检测**

**更新检测工具：**

进入[此处网页](https://support.hp.com/cn-zh/help/hp-pc-hardware-diagnostics) ，展开【诊断操作系统之外的电脑硬件问题】点击【下载】

![SongShuo_0-1740208761203.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/117593i7C548C9485F26470/image-size/medium?v=v2&px=400 "SongShuo_0-1740208761203.png")

**2：**

**运行文件，按照以下图片示例操作**

![SongShuo_1-1687846926060.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93307i6315D85E528E5C4A/image-size/medium?v=v2&px=400 "SongShuo_1-1687846926060.png")![SongShuo_2-1687846952362.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93308i974A2A5BAFAA5A35/image-size/medium?v=v2&px=400 "SongShuo_2-1687846952362.png")![SongShuo_3-1687846966690.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93309i3316CC6C60878B04/image-size/medium?v=v2&px=400 "SongShuo_3-1687846966690.png")![SongShuo_4-1687846986576.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93310i40DC684C080E50D7/image-size/medium?v=v2&px=400 "SongShuo_4-1687846986576.png")![SongShuo_5-1687847031720.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93312iF4C4A87FE6CAE2C0/image-size/medium?v=v2&px=400 "SongShuo_5-1687847031720.png")

若想制作U盘诊断工具，更改安装位置为【USB闪存驱动器】即可。

![SongShuo_6-1687847074184.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93313i3C25D9EABBD7E185/image-size/medium?v=v2&px=400 "SongShuo_6-1687847074184.png")

（制作U盘会弹出此界面，请点击是）

![SongShuo_10-1687847346362.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93318i7FD5F06548C77020/image-size/medium?v=v2&px=400 "SongShuo_10-1687847346362.png")![SongShuo_7-1687847146472.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93315i21B481E1224A7244/image-size/medium?v=v2&px=400 "SongShuo_7-1687847146472.png")

**进度条完毕后，点击【完成】后关机电脑。**

![SongShuo_8-1687847174604.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93316iE3C6EF49AD3C4501/image-size/medium?v=v2&px=400 "SongShuo_8-1687847174604.png")

**关机状态按下开机键，瞬间多次点击【F2】按键即可进入UEFI诊断工具**

**可以对系统做症状测试，组件测试等。**

![SongShuo_9-1687847297934.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93317iD7FD39D33034C3F2/image-size/medium?v=v2&px=400 "SongShuo_9-1687847297934.png")

# ✅【使用指南】惠普电脑Windows 11 如何创建系统还原

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naoWindows-11-ru-he-chuang-jian-xi-tong-hai-yuan/ta-p/1242613](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-dian-naoWindows-11-ru-he-chuang-jian-xi-tong-hai-yuan/ta-p/1242613)*

系统还原功能，可以帮助我们遇到系统问题时，快速的还原到记录时间点的系统状态，用来解决系统类故障非常好用

本期指引大家如何开启系统还原

1.点击【开始】--【设置】--【系统】--【系统信息】

![SongShuo_0-1688957236547.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93883i053E51BAB8D401B3/image-size/large?v=v2&px=999 "SongShuo_0-1688957236547.png")

2.点击【系统保护】

![SongShuo_1-1688957285462.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93884i037AC81469AFB8C5/image-size/large?v=v2&px=999 "SongShuo_1-1688957285462.png")

3.点击【配置】，在页面中选【启用系统保护】

并且可以手动设置还原点能够占用的最大磁盘量

![SongShuo_2-1688957352620.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93885iBF20CAD675AD5DDF/image-size/large?v=v2&px=999 "SongShuo_2-1688957352620.png")

 4.使用还原功能请点击【系统还原】，还原列表中选择故障出现前的时间点，点击【扫描受影响的程序】可以查看还原后系统那些软件或驱动会出现版本变化或删除等

![SongShuo_3-1688957612833.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93887i8FF6AF368C45B362/image-size/large?v=v2&px=999 "SongShuo_3-1688957612833.png")![SongShuo_4-1688957711719.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93888i3CEFA5BB7C7B9BC8/image-size/large?v=v2&px=999 "SongShuo_4-1688957711719.png")

点击【完成】后自动执行还原，期间电脑会重启，请耐心等待

![SongShuo_5-1688957838574.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/93889iC0A3F5AF46D5D1E8/image-size/large?v=v2&px=999 "SongShuo_5-1688957838574.png")

# ✅【解决方案】神州网信系统无法使用麦克风，相机解决方法

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-shen-zhou-wang-xin-xi-tong-wu-fa-shi-yong-mai-ke-feng-xiang-ji-jie-jue-fang-fa/ta-p/1226307](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-shen-zhou-wang-xin-xi-tong-wu-fa-shi-yong-mai-ke-feng-xiang-ji-jie-jue-fang-fa/ta-p/1226307)*

## 问题

**预装神州网信系统电脑，麦克风及相机不可用，主要为系统安全性限制，经过单位IT授权可自助通过神州网信工具解锁功能**

## 答案

**打开神州网信[工具网址](https://support.cmgos.com/cmgetools/cmge_mic_camera_tool)**

![SongShuo_0-1681107066635.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89658iB6B46F4D339B3E5F/image-size/large?v=v2&px=999 "SongShuo_0-1681107066635.png")

**下载后以管理员身份运行程序，根据个人需求选择开启想要使用的功能即可**

![SongShuo_1-1681107118295.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89659i2E2C35257CA9C984/image-size/large?v=v2&px=999 "SongShuo_1-1681107118295.png")

# ✅【解决方案】根目录创建文件夹，提示《意外错误使你无法创建该文件

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-gen-mu-lu-chuang-jian-wen-jian-jia-ti-shi-yi-wai-cuo-wu-shi-ni-wu-fa-chuang-jian-gai-wen-jian-bao-cuo-dai-ma0x80070522-ke-hu-duan-mei-you-suo-xu-de-te-quan/ta-p/1226312](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-gen-mu-lu-chuang-jian-wen-jian-jia-ti-shi-yi-wai-cuo-wu-shi-ni-wu-fa-chuang-jian-gai-wen-jian-bao-cuo-dai-ma0x80070522-ke-hu-duan-mei-you-suo-xu-de-te-quan/ta-p/1226312)*

## 问题

**根目录创建文件报错【意外错误使你无法创建该文件-报错代码0x80070522：客户端没有所需的特权】**

![SongShuo_0-1681107479157.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89660iCC4CDF360EDC086E/image-size/large?v=v2&px=999 "SongShuo_0-1681107479157.png")

**答案**

**win+r输入regedit打开注册表，找到路径： \HKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System路径，双击EnableLUA 把数值改为0**

**（操作涉及注册表修改，请提前备份好注册表和电脑重要文件）**

![SongShuo_1-1681107660723.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89662i61E5CBE0FB37B9C0/image-size/large?v=v2&px=999 "SongShuo_1-1681107660723.png")

# ✅惠普电脑如何查找Bitlocker密钥

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/hui-pu-dian-nao-ru-he-cha-zhaoBitlocker-mi-yao/ta-p/1225357](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/hui-pu-dian-nao-ru-he-cha-zhaoBitlocker-mi-yao/ta-p/1225357)*

BitLocker是Microsoft的加密技术，用于保护硬盘中的数据

若需执行系统恢复，BIOS更新，TPM更改状态等，需解锁可按照以下步骤查找密钥

![SongShuo_0-1680746391802.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89386i8B432F947E079B04/image-size/large?v=v2&px=999 "SongShuo_0-1680746391802.png")

1：首先使用手机或另外的电脑打开网址：aka.ms/myrecoverykey  登录你的微软账户

![SongShuo_1-1680746488007.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89387i3AD3DFA76A3388ED/image-size/large?v=v2&px=999 "SongShuo_1-1680746488007.png")

2：登录账户后就可看到密钥

![SongShuo_2-1680746682345.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89388i446EC949C30D2216/image-size/large?v=v2&px=999 "SongShuo_2-1680746682345.png")

**如果记录了多组密钥，可根据左图【恢复密钥ID 】后的第一组数据，找到网页上对应的【密钥ID】，将其后边的密钥，输入到电脑上即可**

![SongShuo_3-1680746777744.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89389iF28F45545102B293/image-size/large?v=v2&px=999 "SongShuo_3-1680746777744.png")

# ✅【技术分享】惠普电脑如何手动下载windows系统更新

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-shou-dong-xia-zaiwindows-xi-tong-geng-xin/ta-p/1225368](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-dian-nao-ru-he-shou-dong-xia-zaiwindows-xi-tong-geng-xin/ta-p/1225368)*

**windows自动更新下载失败，可尝试到微软网站下载更新补丁手动安装**

**1：打开网址<http://catalog.update.microsoft.com/v7/site/home.aspx>**

![SongShuo_0-1680748280259.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89390iCCC31AA1E6B0948F/image-size/large?v=v2&px=999 "SongShuo_0-1680748280259.png")

**2：输入需要下载的补丁号，例如【KB5022728】点击右上角的Search**

![SongShuo_1-1680748468755.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89391iE95BE3FB88180FBC/image-size/large?v=v2&px=999 "SongShuo_1-1680748468755.png")

**3：找到对应的系统版本补丁，点击右侧的Download，下载后双击安装即可**

# ✅【解决方案】惠普电脑运行芒果TV播放视频屏幕绿屏

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-mang-guoTV-bo-fang-shi-pin-ping-mu-lu-ping/ta-p/1224111](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-yun-xing-mang-guoTV-bo-fang-shi-pin-ping-mu-lu-ping/ta-p/1224111)*

## 问题

使用芒果TV客户端播放视频时，画面出现颜色偏绿的情况

## 答案

大多数客户端以及浏览器播放视频出现故障时，优先关闭设置中的【硬件加速】选项

![SongShuo_0-1680079118328.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89021i4B8D6B92A427A9BC/image-size/large?v=v2&px=999 "SongShuo_0-1680079118328.png")

# ✅【解决方案】惠普电脑开机出现Pin不可用怎么办

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-kai-ji-chu-xianPin-bu-ke-yong-zen-me-ban/ta-p/1224119](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-kai-ji-chu-xianPin-bu-ke-yong-zen-me-ban/ta-p/1224119)*

![SongShuo_1-1680080400561.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89023i80F0FFD5E3348434/image-size/large?v=v2&px=999 "SongShuo_1-1680080400561.png")

**锁屏界面按住【shift】键，鼠标点击屏幕右小角【电源】选项，选择【重启】**

**（或者开机多次点击F11，进入恢复界面）**

**选择【疑难解答】-【高级选项】-【命令提示符】-选择【账户】并输入密码打**

**开CMD窗口输入以下两行命令**

**move空格c:\windows\system32\utilman.exe空格c:\回车  
copy空格c:\windows\system32\cmd.exe空格c:\windows\system32\utilman.exe回车**

**![SongShuo_2-1680080576005.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89024i93D4A46963AC769E/image-size/large?v=v2&px=999 "SongShuo_2-1680080576005.png")**

**命令输入后，关闭窗口，点击【继续】进入系统，锁屏界面点击右小角的【轻松使用】图标**

![SongShuo_3-1680080827146.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89025i828FAB8A76F10113/image-size/large?v=v2&px=999 "SongShuo_3-1680080827146.png")

**弹出的CMD窗口，输入msconfig回车，启动选择【正常启动】并重启 即可恢复正常。**  
**（输入命令要快，避免CMD窗口关闭）**

![SongShuo_4-1680080911339.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89026iC071801241522415/image-size/large?v=v2&px=999 "SongShuo_4-1680080911339.png")

**恢复正常启动后，C盘根目录找到utilman文件，复制它并替换到C:\ Windows\ System32文件夹中，重启电脑 正常使用即可**

**（此项若不操作，不影响开机登录，只是轻松使用图标点击，就只会弹出CMD窗口，无其他功能）**

![SongShuo_5-1680080972635.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/89027iC9F440277569481B/image-size/medium?v=v2&px=400 "SongShuo_5-1680080972635.png")

# ✅【解决方案】惠普电脑如何设置通电自动开机

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhi-tong-dian-zi-dong-kai-ji/ta-p/1221447](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhi-tong-dian-zi-dong-kai-ji/ta-p/1221447)*

## 问题

很多小伙伴儿需要设置通电自动开机的功能，那么如何设置呢？

## 答案

已600系列机器uefiBIOS为例，点击F10进入BIOS，修改方式如图

![Dannywu_1-1678976396209.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87971i4EF6CB13F636075C/image-size/medium?v=v2&px=400 "Dannywu_1-1678976396209.png")![Dannywu_2-1678976404413.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87972i1BAC5F9B4CA46C1C/image-size/medium?v=v2&px=400 "Dannywu_2-1678976404413.png")

对于非UEFI BIOS，同样修改此选项，中文译为：掉电之后，开启即可，另一项s5节能，选择关闭，F10保存，重启即可

选择“Advanced”->“Power-On Options”，按回车

![Dannywu_4-1678976945795.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87974i10377C84C08704DB/image-size/medium?v=v2&px=400 "Dannywu_4-1678976945795.png")

更改“After Power loss”为“On”，点F10保存

![Dannywu_5-1678976979183.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87975iD77D12A7C33BA455/image-size/medium?v=v2&px=400 "Dannywu_5-1678976979183.png")

确认“Power”->“Hardware Power Management”->“S5 Maximum Power Saving”为“Disabled”。

![Dannywu_6-1678977002553.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87976iB409D36551AAE551/image-size/medium?v=v2&px=400 "Dannywu_6-1678977002553.png")

设置“Power”->“Hardware Power Management”->“S5 Wake on LAN”为“Enable”。

![Dannywu_7-1678977026522.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87977i98A29E2B1CF09729/image-size/medium?v=v2&px=400 "Dannywu_7-1678977026522.png")

# ✅【解决方案】惠普电脑设置增霸卡功能的BIOS设置（仅限特定机型）

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-she-zhi-zeng-ba-ka-gong-neng-deBIOS-she-zhi-jin-xian-te-ding-ji-xing/ta-p/1221429](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-she-zhi-zeng-ba-ka-gong-neng-deBIOS-she-zhi-jin-xian-te-ding-ji-xing/ta-p/1221429)*

具有netclone（增霸卡）功能的机型，如何启用增霸卡功能呢？如下不同机型的BIOS设置，可参考。

1、HP288G6、ProG2及部分相同界面Bios增霸卡相关选项设置

![Dannywu_0-1678972180986.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87953i6C656A165C95AA6E/image-size/medium?v=v2&px=400 "Dannywu_0-1678972180986.png")![Dannywu_3-1678972222799.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87956i5A3BD87B035D09E7/image-size/medium?v=v2&px=400 "Dannywu_3-1678972222799.png")![Dannywu_4-1678972233039.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87957i70B462E9A73B3CEC/image-size/medium?v=v2&px=400 "Dannywu_4-1678972233039.png")

2、HP\_G3、G4、G5及部分相同界面Bios增霸卡相关选项设置

![Dannywu_5-1678972262756.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87958i3B8C6599E3D86737/image-size/medium?v=v2&px=400 "Dannywu_5-1678972262756.png")![Dannywu_6-1678972284535.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87959i4E7526B5CE14931E/image-size/medium?v=v2&px=400 "Dannywu_6-1678972284535.png")![Dannywu_7-1678972295753.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87960i37681D07C1AB9DA3/image-size/medium?v=v2&px=400 "Dannywu_7-1678972295753.png")![Dannywu_8-1678972306695.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87961iCBC7A2812FD78E24/image-size/medium?v=v2&px=400 "Dannywu_8-1678972306695.png")

3、HP\_G6、G7及部分相同界面Bios增霸卡相关选项设置

![Dannywu_9-1678972325470.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87962i74673B6A6EDAEFC7/image-size/medium?v=v2&px=400 "Dannywu_9-1678972325470.png")![Dannywu_10-1678972335331.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87963iB50E14DC5AEA923B/image-size/medium?v=v2&px=400 "Dannywu_10-1678972335331.png")![Dannywu_11-1678972345412.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87964i2A572738034C9F70/image-size/medium?v=v2&px=400 "Dannywu_11-1678972345412.png")

 4、HP280、288及部分相同界面Bios增霸卡相关选项设

![Dannywu_12-1678972366603.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87965i101869E71C57B626/image-size/medium?v=v2&px=400 "Dannywu_12-1678972366603.png")![Dannywu_13-1678972374341.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87966i278856F043BB2F74/image-size/medium?v=v2&px=400 "Dannywu_13-1678972374341.png")![Dannywu_14-1678972386635.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87967iA909CAE0191A64F1/image-size/medium?v=v2&px=400 "Dannywu_14-1678972386635.png") ![Dannywu_15-1678972399515.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87968i4F80D5E42EF22EF0/image-size/medium?v=v2&px=400 "Dannywu_15-1678972399515.png")

# ✅【解决方案】惠普电脑分区后可用容量与实际容量不一致

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-fen-qu-hou-ke-yong-rong-liang-yu-shi-ji-rong-liang-bu-yi-zhi/ta-p/1220658](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-fen-qu-hou-ke-yong-rong-liang-yu-shi-ji-rong-liang-bu-yi-zhi/ta-p/1220658)*

**使用第三方软件分区，或磁盘管理页面分区后，发现操作后的分区容量和【此电脑】页面中看到的可用容量不一致，可以尝试此方法解决。**

![SongShuo_0-1678844330191.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87520iB9FF259858EA1CD8/image-size/large?v=v2&px=999 "SongShuo_0-1678844330191.png")

**1：首先按键盘win+Q组合键，搜索框内输入CMD，出现【命令提示符】以管理员身份运行。**

**或按win+X键，出现的菜单选择windows 终端（管理员）**

![SongShuo_1-1678844456689.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87521iD5598FE476FB2B92/image-size/large?v=v2&px=999 "SongShuo_1-1678844456689.png")

**2：输入【diskpart】敲【回车】**

![SongShuo_5-1678844958760.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87527i5E39E74DD26516FE/image-size/medium?v=v2&px=400 "SongShuo_5-1678844958760.png")

**3：输入list disk回车，然后输入select disk 0（单硬盘配置可略过此步骤）**

![SongShuo_7-1678845052186.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87530iA28DC0A85362D49C/image-size/medium?v=v2&px=400 "SongShuo_7-1678845052186.png")

**4：输入list volume 回车，输入select volume 卷标号，比如C盘有问题，卷标号为1，则输入select volume 1回车**![SongShuo_4-1678844940233.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87525i6ADD22C40CE2630C/image-size/medium?v=v2&px=400 "SongShuo_4-1678844940233.png")

**5：接着输****入extend filesystem回车，关闭命令窗口重启电脑查看是否恢复正常**

![SongShuo_8-1678845266350.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87532i23552563AEBD4AA5/image-size/medium?v=v2&px=400 "SongShuo_8-1678845266350.png")

# ✅【解决方案】惠普电脑卸载专业增强版Office后，激活信息无法恢复

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-xie-zai-zhuan-ye-zeng-qiang-banOffice-hou-ji-huo-xin-xi-wu-fa-hui-fu/ta-p/1220719](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-xie-zai-zhuan-ye-zeng-qiang-banOffice-hou-ji-huo-xin-xi-wu-fa-hui-fu/ta-p/1220719)*

**误装专业增强版office，或使用激活工具导致正版office激活信息异常可以尝试以下方法解决**

**1：按【WIN+Q】组合键打开搜索框，输入【CMD】，鼠标【右键】点击【命令提示符】，选择【以管理员身份运行】**

![SongShuo_0-1678851832161.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87557iDA7FF0D26A4DC530/image-size/large?v=v2&px=999 "SongShuo_0-1678851832161.png")

**2：输入【cd C:\Program Files (x86)\Microsoft Office\Office16】或 【cd C:\Program Files\Microsoft Office\Office16】按回车**

**注：此路径与实际安装的office情况有关**

![SongShuo_1-1678851865672.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87558iDB2E7237B3F457AB/image-size/medium?v=v2&px=400 "SongShuo_1-1678851865672.png")

**3：输入【cscript ospp.vbs /dstatus】按回车，就可以看到当前office激活的密钥（5位）**

![SongShuo_2-1678851892819.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87559i853E379F3E2102B4/image-size/medium?v=v2&px=400 "SongShuo_2-1678851892819.png")

**4：输入【cscript ospp.vbs /unpkey:xxxxx】按回车，即可清除。**  
**举例：cscript ospp.vbs /unpkey:2PK8R**

![SongShuo_3-1678851985917.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87560i5DD94ED7559DDB69/image-size/medium?v=v2&px=400 "SongShuo_3-1678851985917.png")

**提示清除后，重启电脑，重新打开office登录账户激活即可。**  
**注：如清理后无效可以优先联系微软售后客服解决，或删除C盘重装系统。**

# ✅【解决方案】惠普电脑C盘分区无法完全压缩可用容量解决方法

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-naoC-pan-fen-qu-wu-fa-wan-quan-ya-suo-ke-yong-rong-liang-jie-jue-fang-fa/ta-p/1220839](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-naoC-pan-fen-qu-wu-fa-wan-quan-ya-suo-ke-yong-rong-liang-jie-jue-fang-fa/ta-p/1220839)*

**压缩C盘容量时，发现可压缩的容量和实际剩余相差较多**

**1：关闭虚拟内存**

系统下按win+q组合键，搜索框内输入【查看高级系统设置】点击打开

![SongShuo_0-1678865455405.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87622iE6BD65C5DB1B7F72/image-size/large?v=v2&px=999 "SongShuo_0-1678865455405.png")

点击【性能】类别下的【设置】

![SongShuo_1-1678865472000.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87623i4D70E2CC080A27D8/image-size/large?v=v2&px=999 "SongShuo_1-1678865472000.png")

选择【高级】--【虚拟内存】类别下--点击【更改】

![SongShuo_2-1678865499941.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87624i1381DAAB39D8B369/image-size/large?v=v2&px=999 "SongShuo_2-1678865499941.png")

取消【自动管理所有驱动器的分页大小】然后选择【无分页文件】--点击【设置】

![SongShuo_3-1678865518162.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87625iD1ACF202C81706A6/image-size/large?v=v2&px=999 "SongShuo_3-1678865518162.png")

设置完毕后重启电脑

（虚拟内存对于电脑的使用来说非常重要，后续将容量压缩完毕后，请恢复虚拟内存设置）

**2：关闭系统保护**

依旧是系统下按win+q组合键，搜索框内输入【查看高级系统设置】点击打开，选择【系统保护】

查看C盘是【启用】状态，点击【配置】

![SongShuo_4-1678865548282.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87626iB5DC6728D3D5D13E/image-size/medium?v=v2&px=400 "SongShuo_4-1678865548282.png")

将设置改为【禁用系统保护】

![SongShuo_5-1678865558949.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87627i126731602C4BDC1C/image-size/medium?v=v2&px=400 "SongShuo_5-1678865558949.png")

出现弹窗点击【是】

![SongShuo_6-1678865570151.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87628i2BB022C0F6245CD5/image-size/medium?v=v2&px=400 "SongShuo_6-1678865570151.png")

**3：关闭休眠**

在系统左下角的【开始按钮】上单击【鼠标右键】，选择【Windows Powershell(管理员)】

（win11下叫windows终端，选择管理员后缀的打开）

![SongShuo_7-1678865600478.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87629i6A9F4A90EA594E55/image-size/large?v=v2&px=999 "SongShuo_7-1678865600478.png")

输入【powercfg -h off】，按回车，重启机器

![SongShuo_8-1678865615905.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87630iB8ED504AB06D0118/image-size/large?v=v2&px=999 "SongShuo_8-1678865615905.png")

操作完毕后重启，即可最大化的压缩C盘可用容量了

**Tips:**

1：虚拟内存重新恢复设置

2：系统保护用于还原恢复系统，建议开启，当系统出现问题 ，可使用此功能恢复到进行系统回溯

3：休眠模式若需要开启的话 ，将命令最后的OFF改为ON即可

# ✅【解决方案】惠普电脑如何设置拦截第三方软件广告弹窗

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhi-lan-jie-di-san-fang-ruan-jian-guang-gao-dan-chuang/ta-p/1220925](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhi-lan-jie-di-san-fang-ruan-jian-guang-gao-dan-chuang/ta-p/1220925)*

**电脑系统随着软件越来越多，难免会出现各种各样的弹窗广告，本文章帮助大家学习如何关闭弹窗广告。**

**1：禁用第三方软件启动**

**按win+x键打开【任务管理器】-选择【启动】标签。**

**（若无启动，请点击页面的详细信息）**

**列表中为开机时会自启的软件，可以将非微软和HP的第三方启动项关闭。**

**禁用不会影响软件本身的使用，只是禁止它开机自启动，拖慢开机速度和弹出开机广告窗口。**

![SongShuo_0-1678870783839.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87701iBBAF2C3A4B871625/image-size/large?v=v2&px=999 "SongShuo_0-1678870783839.png")

**2：关闭任务计划程序库计划**

**鼠标右键桌面的【此电脑】图标，选择管理-展开【任务计划程序】-【任务计划程序库】**

**列表中项目大多为程序设置的启动计划，通常用于在特定时间段来启动某些服务，比如完成软件的更新检查，很多广告程序会将自己添加在程序库中，所以可以选择禁用。**

![SongShuo_1-1678870804651.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87702iE5FBAA9085F851C4/image-size/large?v=v2&px=999 "SongShuo_1-1678870804651.png")

**3：IE开启弹出窗口拦截**

**按win+q输入internet选项-在【隐私】中勾选【启用弹出窗口阻止程序】**

![SongShuo_2-1678870823354.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87703i4E31D0CCE48EF320/image-size/large?v=v2&px=999 "SongShuo_2-1678870823354.png")

**4：合理运用第三方防护程序**

**当以上的常规操作无法解决机器的广告 以及自动下载恶意软件这类问题时，我们可以尝试使用第三方防护软件来解决问题**

**（1）：先将非个人下载的恶意软件卸载，如某某压缩，某某看图类**

**（2）：使用第三方防护软件进行【垃圾清理】将扫描到的软件卸载残留，以及无效，残留注册表项目全部清理掉**

**（3）：将个人重要文件提前备份，再用防护软件进行全盘病毒查杀，将扫描到的病毒威胁处理**

**（4）：做完清理后重启电脑，可以查看第三方防护软件【工具箱】中是否有弹窗拦截功能**

**例如火绒的【弹窗拦截】电脑管家的【权限雷达】【广告拦截】**

![SongShuo_3-1678870841160.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87704iBB12DEDBBDEBE8AA/image-size/large?v=v2&px=999 "SongShuo_3-1678870841160.png")

**以上操作基本就可以解决弹窗广告，以及恶意软件自动下载的问题，若的确问题还是存在，可以尝试重置功能恢复系统**

**[如何重置系统](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-shi-yong-zhong-zhi-gong-neng-hui-fu-dian-nao-xi-tong/ta-p/1219476)**

# ✅【解决方案】惠普电脑如何激活office

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-ji-huooffice/ta-p/1220951](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-ji-huooffice/ta-p/1220951)*

**本文章适用于购机时附赠有office 2021家庭学生版机型，是否预装office可通过查看机身掌托，笔记本底部，台式机机表面 产品包装箱上是否有office贴纸判断。**

**首先我们我们需要确认下电脑系统是否为激活状态，鼠标右键点击任务栏的【开始】键，菜单栏选择【系统】**

![SongShuo_0-1678871783144.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87715i4BAFB9C34F515DEB/image-size/large?v=v2&px=999 "SongShuo_0-1678871783144.png")

**下拉菜单，选择【产品密钥和激活】**

![SongShuo_1-1678871803219.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87716i1CE858C63DA44439/image-size/large?v=v2&px=999 "SongShuo_1-1678871803219.png")

**在【激活】页面查看机器是否处于激活状态**

![SongShuo_2-1678871822871.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87717i5D5B25367C997A6C/image-size/large?v=v2&px=999 "SongShuo_2-1678871822871.png")

**注意：如果您的机器不是预装windows 11家庭中文版，且没有预装office 2021家庭学生版，那么机器无法按照以下步骤激活Office,请联系微软安装激活。**

**之后我们再次点击任务栏的【开始】键，打开【word】程序**

![SongShuo_3-1678871847864.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87718i40234DA131FF0C5C/image-size/large?v=v2&px=999 "SongShuo_3-1678871847864.png")

**此时会弹出【Microsoft Word 不是用于查看和编辑文档的默认程序，是否要选择Word应打开的文件类型】我们选择【是】**

![SongShuo_4-1678871870410.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87719iF0EA130FE388CF2D/image-size/large?v=v2&px=999 "SongShuo_4-1678871870410.png")

**在【若要更改默认应用，请转到“设置”>”应用”>”默认应用”】处选择【确定】**

![SongShuo_5-1678871947670.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87720iF73FF15C7F580C17/image-size/large?v=v2&px=999 "SongShuo_5-1678871947670.png")

**在继续之前页面点击【确认】**

![SongShuo_6-1678871970993.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87721i0D500FD37983A2DA/image-size/large?v=v2&px=999 "SongShuo_6-1678871970993.png")

**然后就会弹出激活成功提示，我们点击【开始使用】。**

![SongShuo_7-1678872030684.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87722i8224CA8FFEC890CF/image-size/large?v=v2&px=999 "SongShuo_7-1678872030684.png")

**随后会弹出【接受许可协议】页面，我们点击【接受】**

![SongShuo_8-1678872046913.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87723i8BCE9A7438C24FD7/image-size/large?v=v2&px=999 "SongShuo_8-1678872046913.png")

**若我们要再确认下激活状态，可以点击Word左侧的【账户】界面，在这里看到【Microsoft Office 家庭学生版2021】所包含的Word, Excel, Power point及One note组件，代表机器的office已经激活了。**

![SongShuo_9-1678872093377.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87724i9F99BDD78C668FD1/image-size/large?v=v2&px=999 "SongShuo_9-1678872093377.png")

**若使用中，遇到微软账户无法登录等情况，可以尝试替换不同的网络环境，例如使用手机热点，再次尝试**

**重装Office:**

**若机器未激活office的情况下，将软件卸载，可以通过以下链接重新获取安装镜像**

[**http://officecdn.microsoft.com/pr/492350f6-3a01-4f97-b9c0-c7c6ddf67d60/media/zh-cn/HomeStudent2021Re...**](http://officecdn.microsoft.com/pr/492350f6-3a01-4f97-b9c0-c7c6ddf67d60/media/zh-cn/HomeStudent2021Retail.img)

**通过链接下载到镜像文件后双击打开，选择setup 软件会自动安装，安装完毕后点击【关闭】**

![SongShuo_10-1678872127797.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87725i84A361F9C683F37C/image-size/large?v=v2&px=999 "SongShuo_10-1678872127797.png")

**再下载补丁，下载完毕运行补丁 按照提示一直点击下一步**

<https://aka.ms/diag_97275>

**运行至最后一步提示已修复，重启电脑后再去按照最开始的激活步骤 操作即可。**

**如提示找不到问题，可直接按照激活步骤开始操作。**

![SongShuo_11-1678872150564.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87726iA77766C3577C3D07/image-size/large?v=v2&px=999 "SongShuo_11-1678872150564.png")

# ✅【解决方案】惠普电脑如何设置Nvidia显卡桥接器

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhiNvidia-xian-ka-qiao-jie-qi/ta-p/1221020](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-ru-he-she-zhiNvidia-xian-ka-qiao-jie-qi/ta-p/1221020)*

很多小伙伴，在Z8 G4 工作站中添加双显卡，同时想使用交火功能，此时便需要用到桥接器了，那么对于桥接器而言，是否任何桥接器都是可以的呢？答案是否定的。今天遇到一个案例，用户使用的桥接器为nvlink 2，双显卡搭配的是NVIDIA RTX3090，桥接器图片如下：

![Dannywu_0-1678890310750.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87749i66C6FF1A38304894/image-size/medium?v=v2&px=400 "Dannywu_0-1678890310750.png")

但是该桥接器连接后并未识别，显卡控制面板中无显示（无SLI显示）

![Dannywu_1-1678890365560.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87750iDAA77DA535195ED4/image-size/medium?v=v2&px=400 "Dannywu_1-1678890365560.png")

那么此问题的原因便是该桥接器无法匹配RTX3090显卡，nvidia 各种不同版本的nvlink 连接器是不通用, Geforce 游戏卡和专业卡的nvlink也是不通用的，针对RTX3090显卡匹配的nvlink桥接器为nvlink ，如图：

![Dannywu_2-1678890495276.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87751iD601EF403A3754E2/image-size/medium?v=v2&px=400 "Dannywu_2-1678890495276.png")

而 NVlink 2代 适用于专业卡的 RTX A5000 A6000等，可以根据此情况京东搜索一下相关产品。

# ✅【使用指南】惠普战 86 PRO G2后面板载HDMI接口失灵

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-zhan-86-PRO-G2hou-mian-ban-zaiHDMI-jie-kou-shi-ling/ta-p/1220573](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/shi-yong-zhi-nan-hui-pu-zhan-86-PRO-G2hou-mian-ban-zaiHDMI-jie-kou-shi-ling/ta-p/1220573)*

有些小伙伴碰到问题说为什么我的电脑机箱后面那个板载HDMI接口（平时盖着塑料盖）连接上显示器或电视机不能正常输出信号，这是因为你的机子安装着独立显卡，所以系统自动屏蔽了板载的HDMI 输出，如果你一定要使用这个接口，只要拆除独立显卡即可。

# ✅【解决方案】惠普电脑开机出现3F0报错

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-kai-ji-chu-xian3F0bao-cuo/ta-p/1220312](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-kai-ji-chu-xian3F0bao-cuo/ta-p/1220312)*

**无法进入系统，开机报错Hard Disk (3F0)，大多数是系统引导文件异常导致无法进入系统了，也会因为BIOS引导模式选择错，或者硬盘的损坏而出现。**

![SongShuo_0-1678697233884.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87412i0B4758A8C9DE94C2/image-size/medium?v=v2&px=400 "SongShuo_0-1678697233884.png")![SongShuo_1-1678697238478.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87413iDF999A90B94067F7/image-size/large?v=v2&px=999 "SongShuo_1-1678697238478.png")

**出现此类报错，首先可以用电脑自带的检测功能做硬件方面的排除，报错页面按F2即可进入检测工具。**

**1：硬盘诊断**

**进入诊断工具界面，选择组件测试-存储-硬盘驱动器测试-快速测试-运行一次**

注：检测工具会出现两种版本的界面，但都具备硬盘检测功能。

![SongShuo_2-1678697402921.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87414iDFDFC008F8E27178/image-size/large?v=v2&px=999 "SongShuo_2-1678697402921.png")![SongShuo_3-1678697414083.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87415i5993DE822BC9D107/image-size/large?v=v2&px=999 "SongShuo_3-1678697414083.png")![SongShuo_4-1678697434320.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87416i7FA870798DF27E8F/image-size/medium?v=v2&px=400 "SongShuo_4-1678697434320.png")

**双硬盘电脑，检测时会提示是否测试多个硬盘，请选择测试所有磁盘**

**检测结果出现通过代表硬件无问题  
检测结果出现红色故障ID，则代表硬件问题较大，需要到维修站进一步处理**

![SongShuo_5-1678697580815.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87417iCB68E0AF59D5EB6C/image-size/large?v=v2&px=999 "SongShuo_5-1678697580815.png")

**硬盘可以通过测试，则代表硬件无问题，问题锁定在引导模式和系统文件**

**2：引导模式修改**

**注意：此选项并不是所有电脑会有，一般配置于早期型号 ，BIOS无此选项的电脑不会受到影响。**

**电脑关机状态下单点电源键，并瞬间多次点击F10按键，进入机器的BIOS界面**

**BIOS页面找到【启动选项】-将【传统模式】开启后按F10键保存设置，**

![SongShuo_6-1678697997048.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87418i9DAB1D8735F15151/image-size/medium?v=v2&px=400 "SongShuo_6-1678697997048.png")

**不同机型界面会有不同**

![SongShuo_7-1678698047253.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87419iD9F9A41C82475255/image-size/medium?v=v2&px=400 "SongShuo_7-1678698047253.png")![SongShuo_9-1678698098436.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87421iAF6236D22A2C6960/image-size/large?v=v2&px=999 "SongShuo_9-1678698098436.png")

**根据画面提示敲击键盘上的数字然后按回车键完成更改，看下是否可以进入系统，若此项无效请将选项恢复。**

**3：F11恢复**

**按下开机键瞬间多次点击F11 进入恢复界面，尝试以下3个方法**

**（1）：选择疑难解答-高级选项-卸载更新-卸载质量更新/功能更新  
（2）：选择疑难解答-高级选项-系统还原-还原到出现问题前的时间点  
（3）：选择疑难解答-重置此电脑-保留文件重置系统（此操作不会删除个人文件，但是会将C盘程序删除，其他磁盘程序文件保留，但是需要注册表写入的软件将无法打开需要重新安装）**

**4：重装系统**

**若以上方法无效，可尝试用U盘制作全新系统安装到电脑中来恢复使用**

[如何重装系统](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao-zhi-shi-ku/ru-he-zhong-zhuang-dian-nao-xi-tong/ta-p/1220292)

# ✅【技术分享】惠普显示器的usb接口作用

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-xian-shi-qi-deusb-jie-kou-zuo-yong/ta-p/1219369](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/ji-shu-fen-xiang-hui-pu-xian-shi-qi-deusb-jie-kou-zuo-yong/ta-p/1219369)*

经常会有小伙伴儿们，对显示器所带有usb接口的使用产生疑问，举例 Z24N G2, 如下图：

![Dannywu_0-1678291579818.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87074i86275D1048C4C6FD/image-size/medium?v=v2&px=400 "Dannywu_0-1678291579818.png")

一般此类型显示器，包装中会带有一根 type-c 转usb的连接线（有些显示器带有type-c类型连接线），如下图示：

![Dannywu_1-1678291809094.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87075i909746033159E2E9/image-size/medium?v=v2&px=400 "Dannywu_1-1678291809094.png")

如果需要显示器usb接口起作用，具体操作方式为：显示器背面有一个 USB Type-C 上行链路端口。显示器背面有两个 USB Type-A 下行链路端口，显示器侧  
面有一个 USB Type-A 下行链路端口。显示器侧面还有一个 USB-Type-C 下行链路端口。  
注：您必须使用 USB Type-C 上行链路电缆将源设备与显示器背面连接，这样才能启用显示器上的 USB下行链路端口。

综上，其他显示器可参考此机型的具体使用方式，显示器的usb接口，都是分为上行与下行的功能，使用时留意即可~

# ✅【解决方案】惠普电脑添加显卡后开机报错 “DMA protection”

*来源: [https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-tian-jia-xian-ka-hou-kai-ji-bao-cuo-DMA-protection/ta-p/1219302](https://h30471.www3.hp.com/t5/tai-shi-ji-zhi-shi-ku/jie-jue-fang-an-hui-pu-dian-nao-tian-jia-xian-ka-hou-kai-ji-bao-cuo-DMA-protection/ta-p/1219302)*

## 问题

480g9添加显卡之后开机报错 “DMA protection”，添加了NVIDIA 730显卡之后，开机报错 DMA protection错误，插拔内存替换内存无效。

![Dannywu_0-1678262362659.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87060i6835228CBE12F031/image-size/medium?v=v2&px=400 "Dannywu_0-1678262362659.png")

## 答案

开机点击F10进入BIOS之后，选择advance--system options--取消 DMA protection 的勾选，F10保存，问题解决。

![Dannywu_1-1678262409708.png](https://h30471.www3.hp.com/t5/image/serverpage/image-id/87061iCBEC8B9E2FE12CF3/image-size/medium?v=v2&px=400 "Dannywu_1-1678262409708.png")