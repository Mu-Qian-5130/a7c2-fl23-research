# <img src="docs/assets/sony-cloud-logo.png" width="38" alt=""> 索尼云创 · A7C II Tools

为 **Sony A7C II（ILCE-7CM2）** 提供**写入授信、写入滤镜与写入快门声音**的电脑端工具（已移除生成固件功能）。

[English](README.md) · [下载](#下载) · [核心功能](#核心功能) · [常见问题](#常见问题) · [更新日志](docs/zh-CN/changelog.md) · [索尼云创网站](https://sony.leonardsaikou.top/) · [索尼云创仓库](https://github.com/QAQLeonard/sony-imaging-cloud)

> [!WARNING]
>
> ### 使用前必读 · 免责声明
>
> **本工具属于非官方独立研究，仅供学习与技术交流，与索尼无隶属、授权或背书关系。**
>
> ### 重要：可能变砖，且不保证救回
>
> **修改相机可能导致无法开机、反复重启、拍摄或回放时崩溃、功能异常或数据丢失，也可能影响官方更新、保修或维修，甚至需要付费维修或更换主板。**
>
> **写入成功、完整读回及离线测试通过，都不代表启动安全或所有模式稳定。名称、图标等显示资源修改同样存在风险；部分功能组合尚未全部完成实机验收。**
>
> **一键恢复不是完整系统重装，不保证能救回相机；备份、相机初始化或官方升级也不保证能够恢复。出现错误、断连或结果不明时，请停止写入、保留诊断，不要反复点击安装或恢复。**
>
> ### 禁止一切商用牟利行为
>
> **禁止一切商用牟利行为。本人明确反对收费代刷、远程收费安装、倒卖或打包售卖工具、付费解锁、制作或售卖激活码／加密狗，以及捆绑硬件牟利等行为。本项目免费提供，作者不提供有偿代刷，也未授权任何人以作者名义开展上述收费业务。**
>
> ### 严禁冒充官方或作者授权
>
> **作者从未授权任何人以作者或索尼官方名义开展收费服务、宣传或承诺保修。严禁冒充索尼官方、作者本人或授权服务商；第三方收费不代表作者参与、认可、背书或担保。**
>
> **仅操作本人合法持有或已获机主明确授权的设备；请妥善备份重要数据。如无法承担设备损坏与维修风险，请退出。**
>
> **本发行版的项目原创代码采用 [PolyForm Noncommercial License 1.0.0](LICENSE)。具体适用范围及第三方权利见[来源与许可](docs/zh-CN/notices.md)；本声明不排除法律禁止免除的责任。**
>
> **[点击阅读完整《风险告知与使用声明》](docs/zh-CN/notices.md#风险告知与使用声明)**

## 下载

| 电脑 | 下载 | 打开方式 |
| --- | --- | --- |
| Windows 10 / 11 x64 | [下载 ZIP](https://github.com/QAQLeonard/a7c2-tools/releases/download/v3.20/A7C2Tools-Windows-x64.zip) | 解压整个文件夹，运行 `A7C2Tools.exe`。保留同目录的 `_internal` 和 `Profiles`。 |
| macOS 14+（Apple 芯片） | [下载 DMG](https://github.com/QAQLeonard/a7c2-tools/releases/download/v3.20/A7C2Tools-macOS-arm64.dmg) | 拖入“应用程序”。首次打开可能需要在“隐私与安全性”中允许。 |

[3.20 发布说明与文件校验](https://github.com/QAQLeonard/a7c2-tools/releases/tag/v3.20) · [历史版本](https://github.com/QAQLeonard/a7c2-tools/releases)

## 核心功能

本分支（`dev`）精简为专注机内写入的桌面客户端，**不再提供本地固件生成或原厂恢复包构建**：

| 功能 | 说明 |
| --- | --- |
| **写入授信** | 通过 USB 为机身安装本工具公钥（自动保留原厂备份），支持恢复原厂公钥，并可在卡刷外部自签固件前写入可选刷前配置。 |
| **写入滤镜** | 通过 USB 或 Wi-Fi SSH 批量写入／恢复 `.a7look` 创意外观（支持 1–18 槽、自定义名称与菜单图标），并保留离线 DCP／CUBE 转 `.a7look`＋`.dcp` 与 LrC 插件安装。 |
| **快门音效** | 在电脑端导入音频／视频片段、调节音量并试听，通过 USB 或 Wi-Fi SSH 分别写入并开关电子／机械快门扬声器音效，支持恢复原厂快门声。 |
| **安装驱动 & 高级设置** | Windows 两阶段 USB 驱动准备（含 Zadig 指引）、只读 USB 稳定性检测、SSH 连接设置以及 USB 版本号修改。 |

先备份照片并确保电池电量至少 50%。在相机上将 USB 连接设为「海量存储」，Windows 用户首次使用先在「安装驱动」页完成驱动准备。

安装包内置六款外观，更多素材可从[索尼云创网站](https://sony.leonardsaikou.top/)下载。装好配套固件后，可以用 [Android / iOS 客户端](https://github.com/QAQLeonard/sony-imaging-cloud/releases/latest) 批量分配槽位、编辑 1–4 字符的菜单图标。改图标不会改变照片 ID。

<details>
<summary>在哪里看样片？如何用自己的 DCP 或 CUBE？</summary>

默认六款按槽位排列为 Classic Negative（NC）、Classic Chrome（CC）、Nostalgic Negative（NN）、Astia（AS）、Ricoh Positive Film（RP）和 Ricoh Negative Film（RN）。

用“外观转换”离线生成机内用的 `.a7look` 和 Lightroom 用的 `.dcp`。机内颜色是拟合结果，可能与 RAW 显影有差异。Lightroom 插件按照片 ID 匹配已登记的 DCP，无 ID 的旧照片沿用日期和槽位记录。[查看格式与色彩空间](docs/zh-CN/lut-formats.md)

以下是历史版本的直出 JPG，拍摄参数有差异。当前外观已重新拟合，样片仅供参考。点击场景对应的链接查看四宫格。

| 场景 | ST / FL / FL2 / FL3 | ST / NC / CC / NN | ST / Eterna / GR 正片 / GR 负片 |
| --- | --- | --- | --- |
| 饮料柜 | [查看](docs/images/film-comparison/01_饮料柜/01-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/01_饮料柜/01-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/01_饮料柜/01-3_ST_E_GR正片_GR负片.jpg) |
| 绿植 | [查看](docs/images/film-comparison/02_绿植/02-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/02_绿植/02-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/02_绿植/02-3_ST_E_GR正片_GR负片.jpg) |
| 柜台 | [查看](docs/images/film-comparison/03_柜台/03-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/03_柜台/03-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/03_柜台/03-3_ST_E_GR正片_GR负片.jpg) |
| 旋转楼梯 | [查看](docs/images/film-comparison/04_旋转楼梯/04-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/04_旋转楼梯/04-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/04_旋转楼梯/04-3_ST_E_GR正片_GR负片.jpg) |
| 书架 | [查看](docs/images/film-comparison/05_书架/05-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/05_书架/05-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/05_书架/05-3_ST_E_GR正片_GR负片.jpg) |
| 海报 | [查看](docs/images/film-comparison/06_海报/06-1_ST_FL_FL2_FL3.jpg) | [查看](docs/images/film-comparison/06_海报/06-2_ST_NC_CC_NN.jpg) | [查看](docs/images/film-comparison/06_海报/06-3_ST_E_GR正片_GR负片.jpg) |

</details>

<details>
<summary>如何截取一段声音作为快门音效？</summary>

选择音频或视频，设置起点和长度（0.01–2 秒），点“转换所选片段”。转换和调音量都在电脑上完成。选择机械、电子或两者，点“保存到所选快门”。未选的一侧保持原样。听不到时，检查相机的“音频信号”设置。

</details>

## 常见问题

**写入中断、断连或提示“结果未知”时，停止操作，不要重复安装或恢复。** 等任务停止后点“导出诊断包”。分享前先检查包里的设备信息和电脑路径。

<details>
<summary>电脑找不到相机，或相机显示“请检查所连接的设备”</summary>

切换连接时可能暂时看不到盘符。先看工具日志，任务还在运行时不要拔线、关机或退出程序。

- Windows 请先核对数据线和“海量存储”模式。打开“高级设置 → 检测相机与驱动”。如果自动安装失败，等任务停止后点“用 Zadig 手动安装驱动（自动失败时）”，按软件里的步骤操作。
- Mac 请先关闭“照片”和“图像捕捉”等占用存储卡的程序。发起 USB 操作后，系统可能要求管理员授权。

</details>

<details>
<summary>相机拒绝更新怎么办？</summary>

核对机型、固件来源、卡根目录中的文件和机身授信状态。只更新电脑软件不会改变相机或先前生成的固件。

</details>

<details>
<summary>更换外观或快门音效后，为什么没变化？</summary>

写入成功且软件提示断电重开时，先拔掉 USB 和其他外部供电。等存取灯停止闪烁后关机，屏幕和存取灯全灭后取下电池，至少等 1 分钟再装回开机。**首次安装写完刷前配置时请保持开机，直接卡刷。**

</details>

<details>
<summary>怎样恢复原厂功能？</summary>

在“一键恢复”里用官方 2.01 文件生成恢复包。按向导把更新器识别版本设为 2.00 后，仍需手动卡刷恢复包。屏幕显示 2.00 只能说明版本资料已变更。要直接使用索尼原签名固件，还需恢复本机原厂公钥。

如果机身已经无法启动或反复重启，请停止尝试，保留诊断记录并联系维修人员。

</details>

## 交流

[Telegram 交流群](https://t.me/sonyfwlab) · [小红书 QAQLeonard](https://www.xiaohongshu.com/user/profile/660501f7000000000600d03c) · 抖音 LeonardZ（`90860261487`）

## 致谢

**特别感谢 [Michael（Hearts-Ace）](https://github.com/Hearts-Ace/sony-a7r5-custom-firmware)。** 本项目的色彩拟合算法、响应建模和相关算子实现，主要基于他的研究与代码，并针对 A7C II 进行适配和后续优化。他分享的训练工具、外观资源与研究资料，以及对相关成果使用的授权，为本项目的色彩工作提供了重要支持。

这是我的第一个开源项目，没想到能收到这么多关注和支持，真心谢谢大家。

- **合作者**：感谢 [@UzLung1435](https://github.com/UzLung1435) 贡献的 FL23 重构、USB 兼容性修复和照片／视频曲线分流（[#5](https://github.com/QAQLeonard/a7c2-tools/pull/5)、[#6](https://github.com/QAQLeonard/a7c2-tools/pull/6)），也感谢每一位提交 Issue、PR 和建议的朋友。
- **色彩**：感谢小红书 **门萨特里顿** 和 **爸总林先森** 提供 DCP，也感谢帮我拟合、比对色彩标准的网友。没有你们，就没有现在的内置外观。
- **参考与引用的项目**：本项目站在这些工作的肩膀上——
  - [Erlla/sony-a7m4-custom-firmware](https://github.com/Erlla/sony-a7m4-custom-firmware)：A7 IV 固件定制、卡刷与功能设置流程，为本项目的安装和资源适配提供参考。
  - [happyfrog2026/a7m4-color-research](https://github.com/happyfrog2026/a7m4-color-research) 及 [a74-recovery-tools](https://github.com/happyfrog2026/a74-recovery-tools)：色彩管线、创意外观名称／图标、回放标记及备份恢复研究与工具。
  - [Itinerary200/a7m4-lut](https://github.com/Itinerary200/a7m4-lut)：LUT 色彩空间转换与兼容传递曲线的参考。
  - [SONY-FW/a7c2-re](https://github.com/SONY-FW/a7c2-re) 及 [chocotan/a7c2-qemu](https://github.com/chocotan/a7c2-qemu)：A7C II 启动链、更新器、AP／CP 和虚拟机研究，支持本项目的底层分析与离线验证。
  - [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE)：索尼相机启动、存储及 Fastboot 逆向研究。
  - [lzh2016zzz/a7cr-fl23-research](https://github.com/lzh2016zzz/a7cr-fl23-research)：A7CR 上的 FL2／FL3 移植研究，本项目参数、标签和 WBI 方法的起点。
  - [MDHan/a7c2-fl23-macos](https://github.com/MDHan/a7c2-fl23-macos)：A7C II 的 macOS 版本，Mac 上识别相机存储、接管 USB 的流程参考。
  - [ma1co/Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE)、[ma1co/fwtool.py](https://github.com/ma1co/fwtool.py) 和 [YuuLuo/a7c2-service-preload](https://github.com/YuuLuo/a7c2-service-preload)：服务模式通信、固件解析和 A7C II 服务模式研究。
  - 也感谢所有引用、转载和二次开发本项目的开发者。
- **测试**：感谢愿意用自己的相机实机测试、耐心回传日志的各位。每一次反馈都让工具更安全。
- **大家**：感谢每一位点 Star、转发和在群里交流的朋友，是你们让这个项目走到了 3.0。

## 赞助

如果这个项目帮到了你，欢迎请我喝杯咖啡 ☕。赞助完全自愿，不影响任何功能，项目会一直免费开源。

<table>
  <tr>
    <td align="center"><img src="docs/images/sponsor/wechat.png" alt="微信支付收款码" width="200"><br>微信支付</td>
    <td align="center"><img src="docs/images/sponsor/alipay.png" alt="支付宝收款码" width="200"><br>支付宝</td>
    <td align="center"><img src="docs/images/sponsor/usdt-bep20.png" alt="USDT（BEP20）收款码" width="200"><br>USDT（BEP20）</td>
  </tr>
</table>

**USDT 地址**（仅限 **BNB Smart Chain／BEP20** 网络的 USDT）：

```text
0xbf0b2900f7a45a029a42013b90911f796735a753
```

> [!WARNING]
> 请只用 BEP20 网络转 USDT。其他网络或其他币种可能无法到账，也请不要向这个地址转 NFT。
