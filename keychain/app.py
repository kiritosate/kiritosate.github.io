from __future__ import annotations

import json
import re
import secrets
import shutil
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, send_from_directory, url_for
from werkzeug.utils import secure_filename


ROOT = Path(__file__).resolve().parent
TEMPLATE_DIR = ROOT / "00"
OUTPUT_DIR = ROOT
ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
ALLOWED_AUDIO_EXTENSIONS = {".mp3", ".ogg", ".wav", ".m4a"}

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024 * 1024


def clean_name(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return value or "love"


def lines(value: str) -> list[str]:
    return [line.strip() for line in value.splitlines() if line.strip()]


def save_upload(file, folder: Path, allowed: set[str]) -> str | None:
    if not file or not file.filename:
        return None
    filename = secure_filename(file.filename)
    suffix = Path(filename).suffix.lower()
    if suffix not in allowed:
        raise ValueError(f"Unsupported file type: {filename}")
    # Keep names unique while retaining the original file extension.
    stored_name = f"{secrets.token_hex(4)}-{filename}"
    folder.mkdir(parents=True, exist_ok=True)
    file.save(folder / stored_name)
    return stored_name


def register_page_in_index(slug: str) -> None:
    index_path = ROOT / "index.html"
    content = index_path.read_text(encoding="utf-8")
    match = re.search(r"(const pageFolders\s*=\s*\[)(.*?)(\];)", content, flags=re.DOTALL)
    if not match:
        return
    folders = re.findall(r"['\"]([^'\"]+)['\"]", match.group(2))
    if slug in folders:
        return
    folders.append(slug)
    entries = ",\n      ".join(json.dumps(folder, ensure_ascii=False) for folder in folders)
    replacement = f"{match.group(1)}\n      {entries}\n    {match.group(3)}"
    index_path.write_text(content[:match.start()] + replacement + content[match.end():], encoding="utf-8")


@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")


@app.get("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.post("/create")
def create_site():
    data = request.form
    lastname = clean_name(data.get("lastname", ""))
    slug = f"{lastname}-{secrets.token_hex(12)}"
    destination = OUTPUT_DIR / slug

    try:
        destination.mkdir()
        shutil.copy2(TEMPLATE_DIR / "index.html", destination / "index.html")
        shutil.copy2(TEMPLATE_DIR / "style.css", destination / "style.css")
        shutil.copy2(TEMPLATE_DIR / "script.js", destination / "script.js")
        (destination / "assets" / "images").mkdir(parents=True, exist_ok=True)
        (destination / "assets" / "music").mkdir(parents=True, exist_ok=True)

        photos = []
        photo_files = request.files.getlist("photos")
        captions = data.getlist("photo_captions")
        alts = data.getlist("photo_alts")
        for index, upload in enumerate(photo_files):
            filename = save_upload(upload, destination / "assets" / "images", ALLOWED_IMAGE_EXTENSIONS)
            if filename:
                photos.append({
                    "image": f"assets/images/{filename}",
                    "caption": captions[index].strip() if index < len(captions) else "",
                    "alt": alts[index].strip() if index < len(alts) else "",
                })

        music_file = request.files.get("music")
        music_name = save_upload(music_file, destination / "assets" / "music", ALLOWED_AUDIO_EXTENSIONS)

        reasons = []
        for item in data.get("reasons", "").splitlines():
            parts = [part.strip() for part in item.split("|", 2)]
            if len(parts) == 3 and any(parts):
                reasons.append({"icon": parts[0] or "fa-heart", "title": parts[1], "description": parts[2]})

        config = {
            "general": {
                "pageTitle": data.get("page_title", "").strip(),
                "subtitle": data.get("subtitle", "").strip(),
                "footerText": data.get("footer", "").strip(),
            },
            "anniversary": {
                "enabled": "anniversary_enabled" in data,
                "label": data.get("counter_label", "Days of Love & Togetherness").strip(),
                "startDate": data.get("start_date", ""),
                "showDays": True, "showHours": True, "showMinutes": True, "showSeconds": True,
            },
            "letter": {
                "enabled": "letter_enabled" in data,
                "greeting": data.get("greeting", "").strip(),
                "paragraphs": lines(data.get("letter_paragraphs", "")),
                "closing": data.get("closing", "").strip(),
                "sender": data.get("sender", "").strip(),
            },
            "gallery": {
                "enabled": "gallery_enabled" in data,
                "title": data.get("gallery_title", "Captured Moments").strip(),
                "subtitle": data.get("gallery_subtitle", "").strip(),
                "photos": photos,
            },
            "secretNote": {
                "enabled": "secret_enabled" in data,
                "title": data.get("secret_title", "A Little Secret Note").strip(),
                "message": data.get("secret_message", "").strip(),
                "signature": data.get("secret_signature", "").strip(),
                "closedText": data.get("closed_text", "Click to Open").strip(),
            },
            "reasons": {
                "enabled": "reasons_enabled" in data,
                "title": data.get("reasons_title", "Reasons Why I Love You").strip(),
                "items": reasons,
            },
            "music": {
                "enabled": "music_enabled" in data,
                "autoplay": "music_enabled" in data and "music_autoplay" in data,
                "title": data.get("music_title", "Our Song").strip(),
                "artist": data.get("music_artist", "").strip(),
                "source": f"assets/music/{music_name}" if music_name else "",
                "loop": "music_loop" in data,
            },
            "effects": {"floatingHearts": True, "heartCount": 35, "heartBurst": True, "envelopeAnimation": True},
        }
        config_js = "// Generated with the Romantic Site Dashboard.\nwindow.SITE_CONFIG = " + json.dumps(config, ensure_ascii=False, indent=2) + ";\n"
        (destination / "config.js").write_text(config_js, encoding="utf-8")
        (destination / "README.txt").write_text(
            "Generated romantic website. Open index.html or publish this folder as a static site.\n",
            encoding="utf-8",
        )
        (destination / "website-link.txt").write_text(f"/{slug}/\n", encoding="utf-8")
    except (OSError, ValueError) as error:
        if destination.exists():
            shutil.rmtree(destination, ignore_errors=True)
        flash(str(error), "error")
        return redirect(url_for("dashboard"))

    register_page_in_index(slug)
    return render_template("dashboard.html", created_slug=slug)


@app.get("/<slug>/")
def generated_site(slug: str):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", slug) or not (OUTPUT_DIR / slug / "index.html").is_file():
        return "Not found", 404
    return send_from_directory(OUTPUT_DIR / slug, "index.html")


@app.get("/<slug>/<path:filename>")
def generated_assets(slug: str, filename: str):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", slug) or not (OUTPUT_DIR / slug / "index.html").is_file():
        return "Not found", 404
    return send_from_directory(OUTPUT_DIR / slug, filename)


if __name__ == "__main__":
    app.run(debug=True)
