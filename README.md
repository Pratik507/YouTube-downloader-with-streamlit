📥 Media Downloader

A professional YouTube and Instagram video downloader built with Streamlit, yt-dlp, and Instaloader.
Download videos directly to your system Downloads folder, with support for YouTube quality selection and Instagram video-only downloads.

Features
YouTube Downloader

Download videos from YouTube in Best or Worst quality.

Progress feedback while downloading using Streamlit spinner.

Saves videos directly to the system Downloads folder.

Supports any public YouTube video URL.

Instagram Downloader

Download single Instagram video posts.

Download all videos from a profile (video-only, no captions, thumbnails, or JSON files).

Skips metadata and unnecessary files.

Saves directly to the system Downloads folder.

Spinner feedback for progress and download status.

Professional UI

Streamlit interface with tabs for YouTube and Instagram.

Clean and simple user-friendly design.

Fully cross-platform, works on Windows, macOS, and Linux.

Installation

Clone the repository

git clone https://github.com/yourusername/media-downloader.git
cd media-downloader


Create a virtual environment

# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate


Install dependencies

pip install -r requirements.txt

How to Run

Run the Streamlit app:

streamlit run app.py



Project Structure
media_downloader/
│
├─ downloader.py               # Main Streamlit app
├─ requirements.txt     # Python dependencies
├─ README.md            # Project description
├─ .gitignore           # Ignore venv, downloads, cache