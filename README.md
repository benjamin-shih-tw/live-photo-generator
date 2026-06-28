# iOS 17 Live Photo Wallpaper Generator

這是一個本機端的 Python 網頁工具，可以將任何影片完美轉換為 **100% 支援 iOS 17 鎖定畫面動態桌布**的 Apple 原況照片封包 (`.pvt`)。

## 為什麼需要這個工具？
因為 iOS 17 對於動態桌布的審查極度嚴格！市面上許多純網頁端轉換工具（或是捷徑腳本）所產出的原況照片，雖然在相簿裡可以長按播放，但一設定為鎖定畫面桌布時，就會因為缺少 Apple 專屬的底層 Metadata（如 `still-image-time` 與 `mebx` 時間軌道）而無法動彈。

本工具在底層呼叫了 **macOS 內建的 AVFoundation 與 Quartz 引擎**（透過 `makelive` 套件），可以精準注入 iOS 17 所需的神聖 Metadata，並打包成最高相容性的 `.pvt` 檔案，確保您的動態桌布絕不失敗！

## ⚠️ 系統需求 (非常重要)
- **macOS**：本程式**只能在 Mac 電腦上執行**。因為它必須呼叫 Mac 專屬的底層 API。不支援 Windows 或 Linux。
- **Python 3.9+**
- **FFmpeg**：您的 Mac 必須安裝 FFmpeg 核心套件。
  ```bash
  # 建議使用 Homebrew 安裝 FFmpeg
  brew install ffmpeg
  ```

## 🛠️ 安裝與執行步驟

1. **Clone 這個專案**到您的 Mac 上：
   ```bash
   git clone <YOUR_GITHUB_REPO_URL>
   cd live-photo-generator
   ```

2. **建立虛擬環境並安裝依賴套件**：
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **啟動伺服器**：
   ```bash
   python app.py
   ```

4. **開始使用**：
   - 程式啟動後，瀏覽器會自動開啟 `http://127.0.0.1:7860`。
   - 將影片（建議 3~5 秒）拖曳進去並點擊轉換。
   - 下載 `.pvt.zip` 檔案，解壓縮後會得到一個 `LivePhoto.pvt`。
   - 直接對這個 `.pvt` 檔案點右鍵 -> **AirDrop 到您的 iPhone**，iPhone 相簿就會自動將其收錄為完美的原況照片！

## 技術堆疊
- [Gradio](https://gradio.app/) - 快速建立極簡美觀的網頁 UI
- [makelive](https://github.com/RhetTbull/makelive) - Apple Live Photo 逆向工程與 Metadata 注入神器
- [ffmpeg-python](https://github.com/kkroening/ffmpeg-python) - 影片轉檔與第一幀截圖
