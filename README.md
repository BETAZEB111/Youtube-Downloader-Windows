# Youtube-Downloader-Windows
# 🎵 YouTube Downloader PRO (MP4) 🚀

A simple, fast, and 100% secure desktop application to download YouTube videos directly to your PC in clean **MP4** format! No ads, no malware, and zero web-converter limitations.

---

## ✨ Features:
* 📥 **True MP4 Downloads:** Files work perfectly on any phone, tablet, or TV.
* 🎞️ **Quality Selector:** Choose your preferred resolution (240p, 360p, 480p, 720p, or Best Quality).
* 📂 **Custom Output Folder:** Easily browse and select where you want to save your videos.
* 🔄 **Smart Reset Button:** Clear the current link and reset the progress bar with a single click.
* 📊 **Real-Time Progress:** Displays download percentage, live internet speed, and ETA.
* 🛑 **Playlist Protection:** Automatically isolates and downloads *only* the specific video instead of the whole playlist.

---

## 🛠️ How to Setup and Run (Windows Guide)

To keep this project lightweight, we use a single Windows command to download and extract the video processing tools (FFmpeg) safely.

### Step 1: Download the Project Files
1. Click the green **Code** button at the top of this GitHub page, then select **Download ZIP**.
2. Extract (unzip) the downloaded folder directly to your **Desktop**.

### Step 2: Install FFmpeg via CMD (One-Time Setup)
To merge high-quality video and audio seamlessly, the app needs the official FFmpeg core. Open it automatically in 5 seconds:
1. Open **CMD** (Command Prompt) on your Windows PC.
2. Copy the command below, paste it into your CMD window, and press **Enter**:
   ```bash
   cd Desktop && curl -L -o ffmpeg.zip [https://github.com/yt-dlp/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip](https://github.com/yt-dlp/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip) && tar -xf ffmpeg.zip --strip-components=2 */bin/ffmpeg.exe */bin/ffprobe.exe && del ffmpeg.zip
