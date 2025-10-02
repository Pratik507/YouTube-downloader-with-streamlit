import streamlit as st
import yt_dlp

import os
from pathlib import Path

# Cross-platform Downloads folder
downloads_path = str(Path.home() / "Downloads")
st.set_page_config(page_title="Media Downloader", layout="centered")
st.title("📥 Media Downloader")

# Create tabs for YouTube and Instagram
tab1, tab2 = st.tabs(["YouTube Downloader", "Instagram Downloader"])

# ------------------ YouTube Downloader ------------------
with tab1:
    st.header("🎥 YouTube Downloader")
    yt_url = st.text_input("Enter YouTube video URL:")

    # Dropdown for video quality
    quality_option = st.selectbox(
        "Select Video Quality:",
        ("Best", "Worst")  # Can later add specific resolutions
    )

    def download_youtube(url, quality):
        os.makedirs(downloads_path, exist_ok=True)
        ydl_opts = {'outtmpl': f'{downloads_path}/%(title)s.%(ext)s'}

        # Set format based on choice
        if quality == "Best":
            ydl_opts['format'] = 'bestvideo+bestaudio/best'
        elif quality == "Worst":
            ydl_opts['format'] = 'worst'

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    if yt_url:
        if st.button("Download YouTube Video", key="yt"):
            try:
                with st.spinner("⬇️ Downloading YouTube video..."):
                    download_youtube(yt_url, quality_option)
                st.success(f"✅ Download completed! Check your Downloads folder:\n{downloads_path}")
            except Exception as e:
                st.error(f"❌ Error: {e}")

