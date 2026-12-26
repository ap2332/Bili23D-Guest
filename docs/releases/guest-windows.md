## 2332's Bili23D Guest — Windows test release

This is an independent fork of Bili23-Downloader. It retains GPL-3.0 and the original authorship notices.

- Request ordinary video quality up to 1080p in guest mode when the platform allows it.
- Switch to server-provided backup media URLs during temporary transfer errors.
- Preserve resumable downloads and integrity checks. Do not switch media URLs to bypass access refusals.
- Move Account and Favorites into Settings.
- Remove the startup and pre-download guest login reminders.
- Add two independent guest settings for HD requests and media CDN fallback.
- Add fork copyright, PiliPlus credit and a link to sponsor the upstream author.

### Download

- **Portable ZIP:** Extract the entire archive to a folder. Open `Bili23D-Guest/Bili23.exe`. Keep the runtime, site-packages and bundle folders with the executable.
- **Setup EXE (if listed):** Optional installation package for Windows x64. The installer uses a separate application directory.
- **SHA256SUMS.txt:** Verify the ZIP and any installer against these SHA-256 hashes.

The extracted portable application must pass the Windows package self-check before publication. This is a test release, not an upstream signed build. The launcher and installer do not have an Authenticode publisher signature. Windows may show a publisher warning. Only use the assets from this release and review their checksums.

Guest quality depends on the service. Actual 1080p availability and download compatibility on your computer are not guaranteed.

### 繁體中文（台灣）

下載 Windows x64 免安裝 ZIP，完整解壓縮後執行 `Bili23D-Guest/Bili23.exe`。請保留全部隨檔內容，不要只移動主程式。若有列出安裝程式，也可使用安裝版。這是獨立 fork 的未簽章測試版，並非原作者簽章的正式版。請核對 SHA-256。
