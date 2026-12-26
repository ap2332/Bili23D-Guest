# ![2332's Bili23D Guest](docs/assets/2332s-bili23d-guest.svg)

**简体中文（中国）** · [繁體中文（台灣）](README.zh-TW.md) · [English](README_en.md)

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue)](LICENSE.md)
[![Fork releases](https://img.shields.io/github/v/release/ap2332/Bili23D-Guest)](https://github.com/ap2332/Bili23D-Guest/releases)

Bili23D Guest 是 [Bili23-Downloader](https://github.com/ScottSloan/Bili23-Downloader) 的独立分支。这是一款免费、开源的哔哩哔哩桌面下载工具。本分支重点改善访客可用画质和媒体传输稳定性，不保证能够访问受限内容。

## 本分支的改进

- **访客 1080p：** 未登录时为普通视频请求最高 1080p 画质。仅使用哔哩哔哩向访客开放的视频流，实际画质可能更低。
- **传输过程中的 CDN 备用切换：** 保留播放响应中的备用媒体地址。遇到临时服务器或网络故障时，切换至下一个可用备用地址。
- **下载完整性：** 从最后确认的文件偏移量继续下载。验证响应区间和文件大小，并保留现有的文件校验机制。
- **访问错误：** 遇到明确的访问拒绝或风控拦截时停止请求，不使用备用机制绕过账号要求、付费限制或 DRM。

在设置的 Bili23 Downloader Guest 分组中，可独立开启或关闭访客高清请求与媒体 CDN 自动备用切换。两项默认开启。账号与收藏分组包含可选的登录与收藏入口。访客下载不再显示原来的登录提醒。

## 下载与运行

在 [本分支发布页面](https://github.com/ap2332/Bili23D-Guest/releases) 检查是否有可用安装包。若未提供构建产物，请按下文从源码运行当前版本。

也可查看上游的 [GitHub Releases](https://github.com/ScottSloan/Bili23-Downloader/releases/latest) 和 [官网下载页面](https://bili23.scott-sloan.cn/doc/releases.html)。上游安装包不一定包含本分支的改进。

安装 Python 3.11 或更新版本及所需桌面系统依赖。在仓库根目录打开终端，创建并启用虚拟环境，执行以下命令。

```sh
python -m pip install -r requirements.txt
python src/main.py
```

下载前设置输出目录。将有权下载的视频链接粘贴到解析输入框，选择视频及可用画质，然后开始下载。

## 主要功能

| 类别 | 功能 |
| --- | --- |
| 桌面 | 支持 Windows、Linux 和 macOS；浅色与深色主题、高分屏适配、窗口位置及大小记忆。 |
| 下载 | 并行分片、暂停及续传、可配置的网络重试和全局限速。 |
| 内容 | 普通视频、互动视频、番剧、电影、课程、用户空间、收藏夹、订阅合集、历史记录、稍后再看及其他支持的媒体。 |
| 搜索 | 批量解析、关键词筛选、自动选择下载项、解析记录。 |
| 音视频 | 选择可用画质及 AVC、HEVC 或 AV1 编码。显示实际选项及编码回退提示。 |
| 附加文件 | 弹幕（XML、ASS、JSON）、字幕（SRT、LRC、TXT、ASS、JSON）、封面、章节、NFO 元数据。 |
| 输出 | MP4 或 MKV 封装、命名模板、目录分类、内嵌 ASS 字幕、封面和章节。 |
| 任务管理 | 进度、剩余时间、筛选、搜索和重复检测。 |
| 网络 | 直接连接、系统代理或手动代理；CDN 偏好及备用地址。 |
| 其他 | 剪贴板监控、简体中文、繁体中文和英语界面；可选 MCP 服务（HTTP 或 stdio）。 |
| 账号 | 保留扫码、短信和 Cookie 登录；平台允许访客访问的内容可以不登录。 |

![上游应用界面](https://bili23.scott-sloan.cn/main_interface_cn.png)

## 常见问题

访客画质取决于视频及平台当前策略。请求 1080p 不代表一定返回 1080p；部分内容仍需要账号或会员权限。

若出现 HTTP 412 或其他访问拒绝，请停止重复请求，在官方网站确认访问情况，稍后再试。媒体 CDN 备用切换无法解决视频信息 API 的拒绝。

## 使用与许可

本工具供个人学习和研究使用。下载内容仅限个人非商业使用。仅下载你有权下载的内容。不得绕过付费墙、DRM 或访问限制。遵守平台服务条款和相关版权要求。不得未经授权传播下载内容。本软件按许可证约定提供，不作担保。

本项目采用 [GNU 通用公共许可证 v3.0（GPL-3.0）](LICENSE.md)。原作者为 [Scott Sloan](https://github.com/ScottSloan)。上游项目的接口及签名参考了 [SocialSisterYi/bilibili-API-collect](https://github.com/SocialSisterYi/bilibili-API-collect)。Windows 启动器基于 [PyStand](https://github.com/skywind3000/PyStand)（MIT），授权和改动见 [launcher/README.md](launcher/README.md)。

Copyright © 2026 2332 (ap2332)，适用于本分支的修改。感谢 PiliPlus 的免登录高清试看技术实现，为本分支提供参考。本分支不接受赞助，建议赞助原作者 Scott Sloan。

本分支的改进及文档有 AI 协助。

## 上游资源与支持

- [原始项目](https://github.com/ScottSloan/Bili23-Downloader)
- [项目官网](https://bili23.scott-sloan.cn/) 和 [说明文档](https://bili23.scott-sloan.cn/doc/intro.html)
- [原始项目贡献者](https://github.com/ScottSloan/Bili23-Downloader/graphs/contributors)
- 上游社区：[QQ 群](https://qm.qq.com/q/KX3uJIFIYK)、[QQ 频道](https://pd.qq.com/s/8941to1p0)
- 如需贡献本分支的代码改进，请提交 [Pull Request](https://github.com/ap2332/Bili23D-Guest/pulls)。
- 如需支持原作者，请参阅 [上游 README](https://github.com/ScottSloan/Bili23-Downloader#readme)。
