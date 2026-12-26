# ![2332's Bili23D Guest](docs/assets/2332s-bili23d-guest.svg)

[简体中文（中国）](README.md) · **繁體中文（台灣）** · [English](README_en.md)

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue)](LICENSE.md)
[![Fork releases](https://img.shields.io/github/v/release/ap2332/Bili23D-Guest)](https://github.com/ap2332/Bili23D-Guest/releases)

Bili23D Guest 是 [Bili23-Downloader](https://github.com/ScottSloan/Bili23-Downloader) 的獨立分支。這是一款免費、開源的 Bilibili 桌面下載工具。本分支著重改善訪客可用畫質及媒體傳輸穩定性，不保證可以存取受限內容。

## 本分支的改進

- **訪客 1080p：** 未登入時，為一般影片請求最高 1080p 畫質。僅使用 Bilibili 開放給訪客的串流，實際畫質可能較低。
- **傳輸期間的 CDN 備援切換：** 保留播放回應中的備援媒體網址。遇到暫時性伺服器或網路故障時，切換至下一個可用備援網址。
- **下載完整性：** 從最後確認的檔案位移量繼續下載。驗證回應區間及檔案大小，保留既有檔案校驗機制。
- **存取錯誤：** 遇到明確的存取拒絕或風控攔截時停止請求。備援機制不會繞過帳號要求、付費限制或 DRM。

在設定的 Bili23 Downloader Guest 區塊中，可獨立開啟或關閉訪客高清請求與媒體 CDN 自動備援切換。兩項預設開啟。帳號與收藏區塊包含選用的登入與收藏入口。訪客下載不再顯示原本的登入提醒。

## 下載與執行

在 [本分支版本發布頁面](https://github.com/ap2332/Bili23D-Guest/releases) 查詢可用安裝套件。若尚未提供執行檔，請按照下述步驟從原始碼執行目前版本。

也可查看上游的 [GitHub Releases](https://github.com/ScottSloan/Bili23-Downloader/releases/latest) 與 [官方下載頁面](https://bili23.scott-sloan.cn/doc/releases.html)。上游安裝套件不一定包含本分支的改進。

安裝 Python 3.11 或更新版本及所需桌面系統相依套件。在儲存庫根目錄開啟終端機，建立並啟用虛擬環境，執行下列指令。

```sh
python -m pip install -r requirements.txt
python src/main.py
```

下載前設定輸出資料夾。將有權下載的影片連結貼入解析欄位，選擇影片與可用畫質，再開始下載。

## 主要功能

| 類別 | 功能 |
| --- | --- |
| 桌面 | 支援 Windows、Linux 和 macOS；淺色及深色主題、高 DPI 縮放、視窗位置與大小記憶。 |
| 下載 | 平行分片、暫停、續傳、可設定的網路重試與全域限速。 |
| 內容 | 一般影片、互動影片、番劇、電影、課程、使用者空間、收藏夾、訂閱合集、歷史紀錄、稍後再看及其他支援媒體。 |
| 搜尋 | 批次解析、關鍵字篩選、自動選擇下載項目、解析紀錄。 |
| 音視訊 | 選擇可用畫質及 AVC、HEVC 或 AV1 編碼，顯示實際選項與編碼備援提示。 |
| 附加檔案 | 彈幕（XML、ASS、JSON）、字幕（SRT、LRC、TXT、ASS、JSON）、封面、章節及 NFO 中繼資料。 |
| 輸出 | MP4 或 MKV 封裝、命名範本、資料夾分類、內嵌 ASS 字幕、封面與章節。 |
| 任務管理 | 進度、剩餘時間、篩選、搜尋及重複偵測。 |
| 網路 | 直接連線、系統代理或手動代理；CDN 偏好與備援網址。 |
| 其他 | 剪貼簿監控、簡體中文、繁體中文及英文介面；選用 MCP 伺服器（HTTP 或 stdio）。 |
| 帳號 | 保留 QR Code、簡訊與 Cookie 登入；平台開放給訪客的內容不必登入。 |

![上游應用程式介面](https://bili23.scott-sloan.cn/main_interface_cn.png)

## 疑難排解

訪客畫質由影片及平台目前的策略決定。請求 1080p 不代表伺服器一定回傳 1080p；部分內容仍須符合帳號或會員權限。

若遇到 HTTP 412 或其他存取拒絕，請停止重複請求，並在官方網站確認存取情形，稍後再試。媒體 CDN 備援切換無法解決影片資訊 API 的拒絕。

## 使用與授權

本工具供個人學習與研究使用。下載內容僅限個人非商業使用。僅下載有權下載的內容。不得繞過付費牆、DRM 或存取限制。遵守平台服務條款及相關著作權規定。不得未經授權散布下載內容。本軟體依授權條款提供，不作擔保。

本專案採用 [GNU 通用公共授權條款第 3 版（GPL-3.0）](LICENSE.md)。原作者為 [Scott Sloan](https://github.com/ScottSloan)。上游專案的 API 與簽章參考 [SocialSisterYi/bilibili-API-collect](https://github.com/SocialSisterYi/bilibili-API-collect)。Windows 啟動器基於 [PyStand](https://github.com/skywind3000/PyStand)（MIT），授權及變更詳見 [launcher/README.md](launcher/README.md)。

Copyright © 2026 2332 (ap2332)，適用於本分支的修改。感謝 PiliPlus 的免登入高清試看技術實作，為本分支提供參考。本分支不接受贊助，建議贊助原作者 Scott Sloan。

本分支的改進與文件有 AI 協助。

## 上游資源與支援

- [原始專案](https://github.com/ScottSloan/Bili23-Downloader)
- [專案官網](https://bili23.scott-sloan.cn/) 與 [說明文件](https://bili23.scott-sloan.cn/doc/intro.html)
- [原始專案貢獻者](https://github.com/ScottSloan/Bili23-Downloader/graphs/contributors)
- 上游社群：[QQ 群組](https://qm.qq.com/q/KX3uJIFIYK)、[QQ 頻道](https://pd.qq.com/s/8941to1p0)
- 若要貢獻本分支的程式碼改進，請提交 [Pull Request](https://github.com/ap2332/Bili23D-Guest/pulls)。
- 若要支持原作者，請參閱 [上游 README](https://github.com/ScottSloan/Bili23-Downloader#readme)。
