import os
import tkinter as tk
from tkinter import messagebox, ttk, filedialog
from yt_dlp import YoutubeDL
import threading
import re

class YoutubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader PRO - MP4")
        self.root.geometry("500x420")
        self.root.resizable(False, False)
        
        self.download_folder = os.path.join(os.path.expanduser("~"), "Desktop")

        # --- URL INPUT ---
        tk.Label(root, text="Paste YouTube URL here:", font=("Arial", 11, "bold")).pack(pady=(15, 2))
        self.url_entry = tk.Entry(root, width=55, font=("Arial", 10))
        self.url_entry.pack(pady=5)

        # --- VIDEO TITLE ---
        self.lbl_title = tk.Label(root, text="Enter a link and click Download", font=("Arial", 10, "italic"), fg="#333", wraplength=450, justify="center")
        self.lbl_title.pack(pady=10)

        # --- FOLDER SELECTION ---
        frame_folder = tk.Frame(root)
        frame_folder.pack(pady=5)
        tk.Label(frame_folder, text="Location: ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        self.lbl_folder = tk.Label(frame_folder, text="Desktop", font=("Arial", 10), fg="blue", width=35, anchor="w")
        self.lbl_folder.pack(side=tk.LEFT, padx=5)
        self.btn_browse = tk.Button(frame_folder, text="Browse...", command=self.izaberi_folder, font=("Arial", 9))
        self.btn_browse.pack(side=tk.LEFT)

        # --- RESOLUTION ---
        tk.Label(root, text="Select Video Quality:", font=("Arial", 11, "bold")).pack(pady=(15, 2))
        self.rezolucija_var = tk.StringVar(value="480p")
        self.dropdown = ttk.Combobox(root, textvariable=self.rezolucija_var, state="readonly", width=20, font=("Arial", 10))
        self.dropdown['values'] = ('240p', '360p', '480p', '720p', 'Best Quality')
        self.dropdown.pack(pady=5)

        # --- PROGRESS ZONE ---
        self.lbl_progress = tk.Label(root, text="Status: Waiting for command...", font=("Arial", 10))
        self.lbl_progress.pack(pady=(15, 2))
        self.progress_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.progress_bar.pack(pady=5)

        # --- BUTTONS ---
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(pady=20)

        # Download button
        self.btn_download = tk.Button(frame_buttons, text="DOWNLOAD", bg="#28a745", fg="white", font=("Arial", 12, "bold"), width=15, command=self.pokreni_skidanje_thread)
        self.btn_download.pack(side=tk.LEFT, padx=10)

        # Restart button
        self.btn_restart = tk.Button(frame_buttons, text="RESET / NEW LINK", bg="#007bff", fg="white", font=("Arial", 10, "bold"), width=18, command=self.restartuj_program)
        self.btn_restart.pack(side=tk.LEFT, padx=10)

    def izaberi_folder(self):
        folder = filedialog.askdirectory(initialdir=self.download_folder, title="Select where to save the video")
        if folder:
            self.download_folder = folder
            prikaz = os.path.basename(folder) if os.path.basename(folder) else folder
            self.lbl_folder.config(text=prikaz)

    def restartuj_program(self):
        self.url_entry.delete(0, tk.END)
        self.lbl_title.config(text="Enter a link and click Download")
        self.lbl_progress.config(text="Status: Waiting for command...")
        self.progress_bar['value'] = 0
        self.rezolucija_var.set("480p")
        self.btn_download.config(text="DOWNLOAD", state="normal", bg="#28a745")
        self.btn_browse.config(state="normal")
        messagebox.showinfo("Reset", "The app is ready for a new link!")

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            brzina = d.get('_speed_str', 'Unknown')
            preostalo = d.get('_eta_str', 'Unknown')
            brzina = re.sub(r'\x1b\[[0-9;]*m', '', brzina)
            preostalo = re.sub(r'\x1b\[[0-9;]*m', '', preostalo)

            ukupno = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            skinuto = d.get('downloaded_bytes', 0)
            
            if ukupno > 0:
                procenat = (skinuto / ukupno) * 100
                self.progress_bar['value'] = procenat
                self.lbl_progress.config(text=f"Downloading: {procenat:.1f}% | Speed: {brzina} | ETA: {preostalo}")
            else:
                self.lbl_progress.config(text=f"Downloading... Speed: {brzina}")
            self.root.update_idletasks()
            
        elif d['status'] == 'finished':
            self.lbl_progress.config(text="Processing MP4 format via FFmpeg... Please wait.")
            self.progress_bar['value'] = 100
            self.root.update_idletasks()

    def skini_video(self, url):
        izbor = self.rezolucija_var.get()
        visina = izbor.split('p')[0] if 'p' in izbor else 'best'

        if visina != 'best':
            format_opt = f'bestvideo[height<={visina}][ext=mp4]+bestaudio[ext=m4a]/best[height<={visina}]'
        else:
            format_opt = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best'

        ydl_opts = {
            'format': format_opt,
            'outtmpl': os.path.join(self.download_folder, '%(title)s.%(ext)s'),
            'progress_hooks': [self.progress_hook],
            'noplaylist': True,
            'quiet': True,
            'no_warnings': True,
            'merge_output_format': 'mp4'
        }

        self.btn_download.config(text="DOWNLOADING...", state="disabled", bg="#ffc107")
        self.btn_browse.config(state="disabled")
        self.lbl_title.config(text="Initializing download and fetching video title...")
        
        try:
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                naslov = info.get('title', 'Video')
                self.lbl_title.config(text=f"🎵 {naslov}")
            
            messagebox.showinfo("Success", "Video downloaded successfully in MP4 format!")
            self.lbl_progress.config(text="Status: Finished!")
        except Exception as e:
            messagebox.showerror("Error", "Download failed. Check the link or your connection.")
            self.lbl_progress.config(text="Status: Error.")
            self.lbl_title.config(text="Enter a link and click Download")
        finally:
            self.btn_download.config(text="DOWNLOAD", state="normal", bg="#28a745")
            self.btn_browse.config(state="normal")

    def pokreni_skidanje_thread(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL!")
            return
        threading.Thread(target=self.skini_video, args=(url,), daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = YoutubeDownloader(root)
    root.mainloop()