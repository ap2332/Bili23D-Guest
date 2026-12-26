# ![2332's Bili23D Guest](docs/assets/2332s-bili23d-guest.svg)

[简体中文（中国）](README.md) · [繁體中文（台灣）](README.zh-TW.md) · **English**

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue)](LICENSE.md)
[![Fork releases](https://img.shields.io/github/v/release/ap2332/Bili23D-Guest)](https://github.com/ap2332/Bili23D-Guest/releases)

Bili23D Guest is an independent fork of [Bili23-Downloader](https://github.com/ScottSloan/Bili23-Downloader). It is a free, open-source desktop application for Bilibili. This fork focuses on guest playback quality and reliable media transfers. The application does not guarantee access to restricted content.

## Changes in this fork

- **Guest 1080p:** Request up to 1080p for ordinary videos without an account. Only use streams that Bilibili makes available to guests. The actual quality can be lower.
- **CDN fallback during transfer:** Retain the backup media URLs from the playback response. If a transfer fails because of a temporary server or network error, use the next available backup.
- **Download integrity:** Continue from the last confirmed file offset. Verify the response range and file size. Retain the existing file checksum checks.
- **Access errors:** Stop the request on explicit access or risk-control refusals. Do not use the backup mechanism to circumvent account requirements, paid content or DRM.

Open Settings → Bili23 Downloader Guest to enable or disable guest HD requests and automatic media CDN fallback separately. Both options are on by default. The Account and Favorites group contains the optional sign-in and favorites controls. Guest downloads no longer display the old sign-in reminder.

## Download and run

Check the [fork releases page](https://github.com/ap2332/Bili23D-Guest/releases) for packages. If a package is not available, run the current source code as described below.

The upstream [release packages](https://github.com/ScottSloan/Bili23-Downloader/releases/latest) and [official download page](https://bili23.scott-sloan.cn/doc/releases.html) are also available. Upstream packages do not necessarily contain the changes in this fork.

Install Python 3.11 or later and the required desktop system libraries. Open a terminal in the repository root. Create and activate a virtual environment. Run these commands.

```sh
python -m pip install -r requirements.txt
python src/main.py
```

For downloads, set the output folder. Paste an eligible video link in the parse field. Select a video and the available quality. Start the download.

## Features

| Area | Function |
| --- | --- |
| Desktop | Windows, Linux and macOS. Light and dark themes. High-DPI scaling and saved window geometry. |
| Downloads | Parallel segments, pause, resume, configurable network retry and global speed limit. |
| Content | Ordinary and interactive videos, series, movies, courses, user spaces, collections, favorites, subscriptions, history, watch later and other supported media. |
| Search | Batch parse, keyword filters, automatic item selection and parse history. |
| Video and audio | Select quality and AVC, HEVC or AV1 codec. The application shows the available options and any codec fallback. |
| Extra files | Danmaku (XML, ASS, JSON), subtitles (SRT, LRC, TXT, ASS, JSON), covers, chapters and NFO metadata. |
| Output | MP4 or MKV muxing. Naming templates, folders, embedded ASS subtitles, cover art and chapters. |
| Task management | Progress, remaining time, filters, searches and duplicate detection. |
| Network | Direct connection, system proxy or manual proxy. CDN preferences and backup URLs. |
| Other | Clipboard monitoring, Simplified Chinese, Traditional Chinese and English. Optional MCP server (HTTP or stdio). |
| Accounts | QR code, SMS and cookie login remain available. Login is optional for content the platform permits guests to access. |

![Upstream application interface](https://bili23.scott-sloan.cn/main_interface_en.png)

## Troubleshooting

Guest quality depends on the video and the current platform policy. A 1080p request does not guarantee that the server will return 1080p. The platform can require an account or membership for particular content.

If Bilibili returns HTTP 412 or rejects access, stop repeated requests. Check access on the official website. Wait before you try again. A media CDN fallback cannot correct a rejection from the video information API.

## Use and license

Use the application for personal learning and research. Use downloaded content for personal, non-commercial purposes only. Only download content you have permission to download. Do not bypass paywalls, DRM or access restrictions. Follow the platform terms and applicable copyright requirements. Do not distribute downloaded content without permission. The software is provided without warranty as described in the license.

The project uses the [GNU General Public License v3.0](LICENSE.md). The original developer is [Scott Sloan](https://github.com/ScottSloan). The upstream project credits [SocialSisterYi/bilibili-API-collect](https://github.com/SocialSisterYi/bilibili-API-collect) for API and signing references. The Windows launcher is based on [PyStand](https://github.com/skywind3000/PyStand) (MIT). See [launcher/README.md](launcher/README.md) for its license and modifications.

Copyright © 2026 2332 (ap2332), for modifications in this fork. Thanks to PiliPlus for its technical implementation of high-definition guest playback previews, which served as a reference. This fork does not accept donations. Please consider supporting the original author, Scott Sloan.

AI assisted the development and documentation of these fork changes.

## Upstream resources and support

- [Original project](https://github.com/ScottSloan/Bili23-Downloader)
- [Official website](https://bili23.scott-sloan.cn/) and [documentation](https://bili23.scott-sloan.cn/doc/intro.html)
- [Original contributors](https://github.com/ScottSloan/Bili23-Downloader/graphs/contributors)
- Original community: [QQ group](https://qm.qq.com/q/KX3uJIFIYK) and [QQ channel](https://pd.qq.com/s/8941to1p0)
- For code contributions specific to this fork, use [pull requests](https://github.com/ap2332/Bili23D-Guest/pulls).
- To support the original developer, see the [upstream README](https://github.com/ScottSloan/Bili23-Downloader#readme).
