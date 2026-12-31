# <img src="docs/assets/sony-cloud-logo.png" width="38" alt=""> Sony Imaging Cloud · A7C II Tools

Desktop companion tool for the **Sony A7C II (ILCE-7CM2)** focused on **writing camera trust keys, writing Creative Looks (filters), and writing custom shutter sounds** (firmware generation removed).

[简体中文](README.zh-CN.md) · [Download](#download) · [Core features](#core-features) · [FAQ](#faq) · [Changelog](docs/en/changelog.md) · [Sony Imaging Cloud](https://sony.leonardsaikou.top/) · [Mobile app repository](https://github.com/QAQLeonard/sony-imaging-cloud)

> [!WARNING]
>
> ### Read before use · Disclaimer
>
> **This is an unofficial, independent research tool for learning and technical discussion. It is not affiliated with, authorized or endorsed by Sony.**
>
> ### Important: the camera may be bricked, and recovery is not guaranteed
>
> **Modifications can cause boot failure, repeated restarts, crashes during capture or playback, malfunctions or data loss. They may affect official updates, warranty or repairs, and may require paid repair or mainboard replacement.**
>
> **Successful writes, complete readback and passing offline tests do not establish boot safety or stability in every mode. Name, icon and other display-resource changes also carry risks. Not every feature combination has completed physical camera acceptance.**
>
> **One-click recovery is not a complete system reinstallation and may not recover the camera. Backups, camera initialization and official updates do not guarantee recovery either. On an error, disconnect or unknown result, stop writing, preserve diagnostics and do not repeatedly start installation or recovery.**
>
> ### No commercial use or profit-making
>
> **All commercial use and profit-making are prohibited. The author explicitly opposes paid flashing, paid remote installation, resale or paid bundles of the tool, paid unlocking, selling activation keys/dongles, and hardware bundles for profit. This project is provided free of charge. The author offers no paid flashing service and has not authorized anyone to offer these paid services in the author's name.**
>
> ### Do not impersonate Sony or claim author authorization
>
> **The author has never authorized anyone to offer paid services, advertise or promise warranty coverage in the author's or Sony's official name. Do not impersonate Sony, the author or an authorized service provider. Third-party fees imply no author involvement, approval, endorsement or guarantee.**
>
> **Only operate a device you lawfully own or for which the owner has given explicit permission. Back up important data. Do not proceed if you cannot accept device damage and repair costs.**
>
> **Original project code in this distribution uses [PolyForm Noncommercial License 1.0.0](LICENSE). See [Sources and licenses](docs/en/notices.md) for scope and third-party rights. This statement does not exclude liability that cannot lawfully be excluded.**
>
> **[Read the full risk notice and use statement](docs/en/notices.md#risk-notice-and-use-statement)**

## Download

| Platform | Package | How to open it |
| --- | --- | --- |
| Windows 10 or 11, x64 | [Download ZIP](https://github.com/QAQLeonard/a7c2-tools/releases/download/v3.20/A7C2Tools-Windows-x64.zip) | Extract the entire ZIP and run `A7C2Tools.exe`. Keep the `_internal` and `Profiles` folders beside it. |
| macOS 14 or later, Apple silicon | [Download DMG](https://github.com/QAQLeonard/a7c2-tools/releases/download/v3.20/A7C2Tools-macOS-arm64.dmg) | Drag the app into Applications. The first time you open it, you may need to allow it in **Privacy & Security**. |

[3.20 release notes and checksums](https://github.com/QAQLeonard/a7c2-tools/releases/tag/v3.20) · [All releases](https://github.com/QAQLeonard/a7c2-tools/releases)

## Core features

The `dev` branch focuses strictly on camera writing workflows and **no longer generates firmware packages or factory recovery images**:

| Feature | What it does |
| --- | --- |
| **Write Trust** | Install the owner public key via USB (preserving the original backup), restore the stock Sony key, or write optional pre-flash settings before flashing an external self-signed firmware. |
| **Write Filters (Looks)** | Batch write or restore `.a7look` Creative Looks over USB or Wi-Fi SSH (slots 1–18, custom names & menu icons), plus offline DCP/CUBE → `.a7look` + `.dcp` conversion and Lightroom plugin setup. |
| **Shutter Sounds** | Import audio/video clips, trim, adjust gain, preview on PC, and write or toggle electronic/mechanical speaker shutter sounds over USB or Wi-Fi SSH (with stock sound restore). |
| **USB Drivers & Advanced** | Two-stage Windows USB driver setup (with Zadig guide), read-only USB stability check, SSH connection settings, and USB version metadata editor. |

Back up your photos and charge the battery to at least 50% before any camera write. Set camera USB mode to **Mass Storage**; on Windows, complete USB driver setup first.

Six looks are included. Find more on [Sony Imaging Cloud](https://sony.leonardsaikou.top/). With compatible firmware installed, the [Android and iOS apps](https://github.com/QAQLeonard/sony-imaging-cloud/releases/latest) let you assign several looks at once and edit menu icons using one to four characters. Editing an icon leaves the photo ID unchanged.

<details>
<summary>Sample photos and converting your own DCP or CUBE files</summary>

The six bundled looks, in slot order, are Classic Negative (NC), Classic Chrome (CC), Nostalgic Negative (NN), Astia (AS), Ricoh Positive Film (RP) and Ricoh Negative Film (RN).

The offline converter creates an `.a7look` file for the camera and a `.dcp` profile for Lightroom. In-camera colors approximate the profile and may differ from the RAW rendering. The Lightroom plugin matches registered DCPs by photo ID. For older photos without an ID, it uses the capture date and slot history. [File formats and color spaces](docs/en/lut-formats.md)

These JPEGs were shot with earlier versions and different camera settings. The looks have since been refitted. Each link opens a 2×2 comparison grid.

| Scene | ST / FL / FL2 / FL3 | ST / NC / CC / NN | ST / Eterna / GR Positive / GR Negative |
| --- | --- | --- | --- |
| Drinks cabinet | [View](docs/images/film-comparison/01_饮料柜/01-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/01_饮料柜/01-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/01_饮料柜/01-3_ST_E_GR正片_GR负片.jpg) |
| Plants | [View](docs/images/film-comparison/02_绿植/02-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/02_绿植/02-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/02_绿植/02-3_ST_E_GR正片_GR负片.jpg) |
| Counter | [View](docs/images/film-comparison/03_柜台/03-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/03_柜台/03-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/03_柜台/03-3_ST_E_GR正片_GR负片.jpg) |
| Spiral staircase | [View](docs/images/film-comparison/04_旋转楼梯/04-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/04_旋转楼梯/04-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/04_旋转楼梯/04-3_ST_E_GR正片_GR负片.jpg) |
| Bookshelves | [View](docs/images/film-comparison/05_书架/05-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/05_书架/05-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/05_书架/05-3_ST_E_GR正片_GR负片.jpg) |
| Posters | [View](docs/images/film-comparison/06_海报/06-1_ST_FL_FL2_FL3.jpg) | [View](docs/images/film-comparison/06_海报/06-2_ST_NC_CC_NN.jpg) | [View](docs/images/film-comparison/06_海报/06-3_ST_E_GR正片_GR负片.jpg) |

</details>

<details>
<summary>How do I turn a short clip into a shutter sound?</summary>

Choose an audio or video file, set the start time and duration (0.01–2 seconds), then select **Convert selected clip** (转换所选片段). You can adjust the volume on your computer. Choose mechanical, electronic or both, then select **Save** (保存到所选快门). Any shutter you leave unselected keeps its settings. If you hear nothing, check **Audio Signals** on the camera.

</details>

## FAQ

**If a write is interrupted or the result is unknown, do not retry installation or recovery.** Wait for the task to stop, then select **Export diagnostics** (导出诊断包). Check the archive for device details and local file paths before sharing it.

<details>
<summary>The camera is missing or says “Check the connected device”</summary>

The camera drive may briefly disappear while switching connections. Check the app log. Keep the cable connected, the camera on and the app open while a task is running.

- **Windows** — Check the data cable and Mass Storage mode. Open **Advanced settings → Detect camera and drivers** (高级设置 → 检测相机与驱动). If automatic setup fails, wait for it to stop, then select **用 Zadig 手动安装驱动（自动失败时）** and follow the instructions in the app.
- **Mac** — Close Photos, Image Capture and any other app using the card. macOS may ask for administrator approval when you start a USB operation.

</details>

<details>
<summary>Why did the camera reject the update?</summary>

Check the camera model, the source firmware, the file at the root of the SD card and the camera's trust settings. Updating the desktop app alone leaves the camera and previously generated files unchanged.

</details>

<details>
<summary>Why hasn't my new look or shutter sound taken effect?</summary>

After a successful save, follow these steps only if the app asks for a full power cycle. Disconnect USB and any other external power. Wait for the access lamp to stop flashing, switch the camera off and wait for the screen and lamp to go dark. Remove the battery for at least one minute, then reinstall it and turn the camera on.

**During first installation, keep the camera on after writing the settings and proceed directly to the SD card update.**

</details>

<details>
<summary>How do I restore the factory features?</summary>

In **One-click recovery** (一键恢复), use Sony's 2.01 file to generate a recovery package. Follow the guide to set the updater version to 2.00. That changes the version record only. You still need to install the recovery package from the SD card. To use Sony's original signed firmware directly, first restore the camera's original public key.

If the camera won't start or keeps restarting, stop, save the diagnostic records and contact a repair professional.

</details>

## Community

[Telegram group](https://t.me/sonyfwlab) · [QAQLeonard on Xiaohongshu](https://www.xiaohongshu.com/user/profile/660501f7000000000600d03c) · Douyin **LeonardZ** (`90860261487`)

## Acknowledgements

**Special thanks to [Michael (Hearts-Ace)](https://github.com/Hearts-Ace/sony-a7r5-custom-firmware).** Our color-fitting algorithms, response-modeling methods and related operator implementations are largely based on his research and code, adapted and further refined for the A7C II. His shared training tools, look resources and research materials, together with permission to use the relevant work, have provided a key foundation for this project’s color work.

This is my first open-source project, and I never expected this much attention and support. Thank you, everyone.

- **Collaborators:** thanks to [@UzLung1435](https://github.com/UzLung1435) for the FL23 refactor, the USB compatibility fixes and the photo/movie curve routing ([#5](https://github.com/QAQLeonard/a7c2-tools/pull/5), [#6](https://github.com/QAQLeonard/a7c2-tools/pull/6)), and to everyone who opened issues, sent pull requests or shared ideas.
- **Color:** thanks to **门萨特里顿** and **爸总林先森** on Xiaohongshu for the DCPs, and to the community members who helped fit and compare the color standards. The built-in looks wouldn't exist without you.
- **Projects this work builds on and cites:**
  - [Erlla/sony-a7m4-custom-firmware](https://github.com/Erlla/sony-a7m4-custom-firmware): A7 IV firmware customization, card updates and feature settings; a reference for this project's installation and resource adaptation.
  - [happyfrog2026/a7m4-color-research](https://github.com/happyfrog2026/a7m4-color-research) and [a74-recovery-tools](https://github.com/happyfrog2026/a74-recovery-tools): color pipelines, custom look names/icons, playback markers, and backup/recovery research and tools.
  - [Itinerary200/a7m4-lut](https://github.com/Itinerary200/a7m4-lut): a reference for LUT color-space conversion and compatible transfer curves.
  - [SONY-FW/a7c2-re](https://github.com/SONY-FW/a7c2-re) and [chocotan/a7c2-qemu](https://github.com/chocotan/a7c2-qemu): A7C II boot-chain, updater, AP/CP and emulator research supporting low-level analysis and offline validation.
  - [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE): Sony camera boot, storage and Fastboot reverse engineering.
  - [lzh2016zzz/a7cr-fl23-research](https://github.com/lzh2016zzz/a7cr-fl23-research): FL2/FL3 porting research on the A7CR, the starting point for this project's parameter, label and WBI methods.
  - [MDHan/a7c2-fl23-macos](https://github.com/MDHan/a7c2-fl23-macos): the macOS take on the A7C II, the reference for identifying camera storage and claiming USB on a Mac.
  - [ma1co/Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE), [ma1co/fwtool.py](https://github.com/ma1co/fwtool.py) and [YuuLuo/a7c2-service-preload](https://github.com/YuuLuo/a7c2-service-preload): service-mode communication, firmware parsing and A7C II service-mode research.
  - And thanks to every developer who cites, shares or builds on this project.
- **Testers:** thanks to everyone who tested on their own cameras and patiently sent back logs. Every report made the tool safer.
- **Everyone:** thanks to all who starred, shared and joined the community chats. You brought this project to 3.0.

## Sponsor

If this project helped you, you're welcome to buy me a coffee ☕. Sponsoring is entirely optional, unlocks nothing, and the project will stay free and open source.

<table>
  <tr>
    <td align="center"><img src="docs/images/sponsor/wechat.png" alt="WeChat Pay QR code" width="200"><br>WeChat Pay</td>
    <td align="center"><img src="docs/images/sponsor/alipay.png" alt="Alipay QR code" width="200"><br>Alipay</td>
    <td align="center"><img src="docs/images/sponsor/usdt-bep20.png" alt="USDT (BEP20) QR code" width="200"><br>USDT (BEP20)</td>
  </tr>
</table>

**USDT address** (USDT on **BNB Smart Chain / BEP20** only):

```text
0xbf0b2900f7a45a029a42013b90911f796735a753
```

> [!WARNING]
> Send USDT over BEP20 only. Other networks or tokens may be lost, and please don't send NFTs to this address.
