# Romantic site dashboard

This Flask app creates a separate static website folder for each recipient. New folders are written beside the existing site folders using this pattern:

```text
lastname-<24-character-hex-key>/
```

Each generated folder contains `index.html`, `style.css`, `script.js`, `config.js`, and `assets/` folders for uploaded photos and music.

## Run locally on Windows

From the repository root, install Flask and start the dashboard:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open `http://127.0.0.1:5000/dashboard` to use the builder. The root URL displays the keepsake directory. The dashboard is intended for local use. Keep the development server on your own machine; Flask's built-in server is not a production deployment server.

New folders are also static GitHub Pages sites when pushed to this repository. The dashboard itself requires Python and Flask and does not run on GitHub Pages.

Photos and music are optional. Supported photos are JPG, JPEG, PNG, GIF, and WebP; supported audio is MP3, OGG, WAV, and M4A. The total upload limit is 64 MB per submission.
