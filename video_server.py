"""
Simple LAN video browser for phone transfer.

Usage:
    pip install fastapi uvicorn python-multipart
    cd /path/to/your/base/folder
    python video_server.py              # serves current directory on port 8000
    python video_server.py home         # serves your user folder (Desktop, Downloads, ...)
    python video_server.py D:\\Videos 9000   # or pass a folder and port

Then open the printed http://<your-ip>:<port> on your phone (same Wi-Fi).
"""

import os
import sys
import html
import socket
import mimetypes
from pathlib import Path
from urllib.parse import quote

import uvicorn
from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from fastapi.responses import HTMLResponse, StreamingResponse, Response

_ARG = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
HOME_MODE = _ARG.lower() == "home"          # python video_server.py home
BASE_DIR = (Path.home() if HOME_MODE else Path(_ARG)).resolve()

# shown first, in this order, when they exist
PINNED = ["Desktop", "Downloads", "Documents", "Videos", "Pictures", "Music"]
# junk / system folders hidden from the grid
SKIP_DIRS = {"AppData", "Application Data", "Local Settings", "Cookies",
             "NetHood", "PrintHood", "Recent", "SendTo", "Templates",
             "Start Menu", "My Documents", "__pycache__", "node_modules"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".bmp"}
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8000

VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".webm", ".mkv", ".avi", ".3gp"}
# iPhone Safari can preview these; others still download fine
PREVIEWABLE = {".mp4", ".mov", ".m4v", ".3gp"}

CHUNK = 1024 * 1024  # 1 MB

app = FastAPI()


# ---------------------------------------------------------------- helpers

def safe_path(rel: str) -> Path:
    """Resolve a relative path inside BASE_DIR, blocking ../ escapes."""
    p = (BASE_DIR / rel).resolve()
    if p != BASE_DIR and BASE_DIR not in p.parents:
        raise HTTPException(status_code=403, detail="Forbidden")
    if not p.exists():
        raise HTTPException(status_code=404, detail="Not found")
    return p


def human_size(n: int) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n:.1f} TB"


def local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


FOLDER_SVG = """
<svg viewBox="0 0 64 52" class="ficon" xmlns="http://www.w3.org/2000/svg">
  <path d="M4 6a4 4 0 0 1 4-4h16l6 6h26a4 4 0 0 1 4 4v4H4z" fill="#e0a526"/>
  <rect x="2" y="14" width="60" height="36" rx="4" fill="#f5be3a"/>
</svg>
"""

PAGE = """<!DOCTYPE html>
<html><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family:-apple-system,Segoe UI,Roboto,sans-serif;
         background:#111; color:#eee; }}
  header {{ padding:14px 16px; background:#1b1b1b; position:sticky; top:0;
           display:flex; gap:12px; align-items:center; z-index:5; }}
  header a {{ color:#f5be3a; text-decoration:none; font-size:15px; }}
  header h1 {{ font-size:17px; margin:0; overflow:hidden;
              text-overflow:ellipsis; white-space:nowrap; }}
  .grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px;
          padding:14px; }}
  .folder {{ text-align:center; text-decoration:none; color:#eee;
            padding:10px 4px; border-radius:12px; background:#1b1b1b; }}
  .folder:active {{ background:#2a2a2a; }}
  .ficon {{ width:100%; max-width:110px; height:auto; }}
  .fname {{ font-size:13px; margin-top:6px; word-break:break-word; }}
  .fcount {{ font-size:11px; color:#888; }}
  .videos {{ display:grid; grid-template-columns:1fr; gap:16px; padding:14px; }}
  @media (min-width:700px) {{ .videos {{ grid-template-columns:repeat(3,1fr); }} }}
  .card {{ background:#1b1b1b; border-radius:12px; overflow:hidden; }}
  video {{ width:100%; display:block; background:#000; max-height:60vh; }}
  .noprev {{ padding:40px 10px; text-align:center; color:#888; background:#000; }}
  .meta {{ padding:10px 12px; }}
  .vname {{ font-size:14px; word-break:break-word; }}
  .vsize {{ font-size:12px; color:#888; margin:4px 0 10px; }}
  .btn {{ display:block; text-align:center; padding:12px; border-radius:8px;
         background:#f5be3a; color:#111; font-weight:600; text-decoration:none; }}
  .empty {{ padding:30px; text-align:center; color:#888; }}
</style>
</head><body>
<header>{back}<h1>{title}</h1></header>
{body}
</body></html>"""


def folder_tiles(dir_path: Path) -> str:
    tiles = []
    def order(x):
        return (PINNED.index(x.name) if x.name in PINNED else len(PINNED),
                x.name.lower())

    for d in sorted(dir_path.iterdir(), key=order):
        if not d.is_dir() or d.name.startswith(".") or d.name in SKIP_DIRS:
            continue
        try:
            count = sum(1 for f in d.iterdir()
                        if f.is_file() and not f.name.startswith("."))
        except (PermissionError, OSError):
            continue
        rel = d.relative_to(BASE_DIR).as_posix()
        tiles.append(
            f'<a class="folder" href="/folder/{quote(rel)}">{FOLDER_SVG}'
            f'<div class="fname">{html.escape(d.name)}</div>'
            f'<div class="fcount">{count} file{"s" if count != 1 else ""}</div></a>'
        )
    return f'<div class="grid">{"".join(tiles)}</div>' if tiles else ""


# ---------------------------------------------------------------- extra: all files + upload

EXTRA_CSS = """
<style>
  .imgs { display:grid; grid-template-columns:repeat(3,1fr); gap:6px; padding:0 14px 14px; }
  .imgs a { display:block; aspect-ratio:1; overflow:hidden; border-radius:8px; background:#1b1b1b; }
  .imgs img { width:100%; height:100%; object-fit:cover; }
  .flist { padding:0 14px 14px; }
  .frow { display:flex; align-items:center; gap:10px; background:#1b1b1b;
          border-radius:10px; padding:10px 12px; margin-bottom:8px; }
  .frow .info { flex:1; min-width:0; }
  .frow .n { font-size:14px; word-break:break-word; }
  .frow .s { font-size:12px; color:#888; }
  .frow .btn { padding:8px 12px; font-size:13px; }
  .sec { padding:4px 16px; font-size:13px; color:#888; text-transform:uppercase; }
  .upl { margin:14px; padding:14px; border:2px dashed #444; border-radius:12px; text-align:center; }
  .upl label { display:inline-block; padding:12px 18px; border-radius:8px;
               background:#2d7ff9; color:#fff; font-weight:600; }
  .upl input { display:none; }
  .bar { height:8px; background:#333; border-radius:4px; margin-top:10px; overflow:hidden; display:none; }
  .bar div { height:100%; width:0; background:#2d7ff9; }
  .ust { font-size:13px; color:#aaa; margin-top:8px; }
</style>
"""

UPLOAD_HTML = """
<div class="upl">
  <label>Upload to this folder<input type="file" multiple onchange="doUpload(this)"></label>
  <div class="bar"><div></div></div>
  <div class="ust"></div>
</div>
<script>
function doUpload(inp) {
  if (!inp.files.length) return;
  var box = inp.closest('.upl'), bar = box.querySelector('.bar'),
      fill = bar.firstElementChild, st = box.querySelector('.ust');
  var fd = new FormData();
  for (var i = 0; i < inp.files.length; i++) fd.append('files', inp.files[i]);
  var x = new XMLHttpRequest();
  x.open('POST', '/upload/__TARGET__');
  bar.style.display = 'block';
  x.upload.onprogress = function (e) {
    if (e.lengthComputable) {
      var p = Math.round(e.loaded * 100 / e.total);
      fill.style.width = p + '%';
      st.textContent = 'Uploading... ' + p + '%';
    }
  };
  x.onload = function () {
    if (x.status == 200) { st.textContent = 'Done!'; setTimeout(function(){ location.reload(); }, 600); }
    else st.textContent = 'Upload failed (' + x.status + ')';
  };
  x.onerror = function () { st.textContent = 'Upload failed (connection)'; };
  x.send(fd);
}
</script>
"""


def upload_box(rel: str) -> str:
    return EXTRA_CSS + UPLOAD_HTML.replace("__TARGET__", quote(rel))


def other_files(d: Path) -> str:
    """Images as a 3-column thumbnail grid, everything else as a download list."""
    imgs, rows = [], []
    for f in sorted(d.iterdir(), key=lambda x: x.name.lower()):
        if not f.is_file() or f.name.startswith("."):
            continue
        ext = f.suffix.lower()
        if ext in VIDEO_EXTS:
            continue                      # already shown as video cards
        frel = quote(f.relative_to(BASE_DIR).as_posix())
        if ext in IMAGE_EXTS and ext != ".heic":
            imgs.append(f'<a href="/stream/{frel}"><img loading="lazy" src="/stream/{frel}"></a>')
        try:
            size = human_size(f.stat().st_size)
        except OSError:
            continue
        rows.append(
            f'<div class="frow"><div class="info"><div class="n">{html.escape(f.name)}</div>'
            f'<div class="s">{size}</div></div>'
            f'<a class="btn" href="/download/{frel}">Download</a></div>'
        )
    out = ""
    if imgs:
        out += '<div class="sec">Pictures</div><div class="imgs">' + "".join(imgs) + "</div>"
    if rows:
        out += '<div class="sec">Files</div><div class="flist">' + "".join(rows) + "</div>"
    return out


@app.post("/upload/{rel:path}")
async def upload(rel: str, files: list[UploadFile] = File(...)):
    d = safe_path(rel)
    if not d.is_dir():
        raise HTTPException(status_code=400, detail="Not a folder")
    saved = []
    for up in files:
        name = Path(up.filename or "file").name     # strip any path parts
        target = d / name
        n = 1
        while target.exists():                       # never overwrite
            target = d / f"{Path(name).stem} ({n}){Path(name).suffix}"
            n += 1
        with open(target, "wb") as out:
            while True:
                chunk = await up.read(CHUNK)
                if not chunk:
                    break
                out.write(chunk)
        saved.append(target.name)
    return {"saved": saved}


# ---------------------------------------------------------------- routes

@app.get("/", response_class=HTMLResponse)
def home():
    body = folder_tiles(BASE_DIR) or '<div class="empty">No folders found.</div>'
    body = upload_box("") + body
    return PAGE.format(title=html.escape(BASE_DIR.name or str(BASE_DIR)),
                       back="", body=body)


@app.get("/folder/{rel:path}", response_class=HTMLResponse)
def folder(rel: str):
    d = safe_path(rel)
    if not d.is_dir():
        raise HTTPException(status_code=404)

    # subfolders (if any) shown as folder tiles above the videos
    sub = folder_tiles(d)

    cards = []
    for f in sorted(d.iterdir(), key=lambda x: x.name.lower()):
        if not f.is_file() or f.suffix.lower() not in VIDEO_EXTS:
            continue
        frel = quote(f.relative_to(BASE_DIR).as_posix())
        name = html.escape(f.name)
        if f.suffix.lower() in PREVIEWABLE:
            player = (f'<video controls playsinline preload="metadata" '
                      f'src="/stream/{frel}#t=0.1"></video>')
        else:
            player = '<div class="noprev">Preview not supported on iPhone<br>(download instead)</div>'
        cards.append(
            f'<div class="card">{player}<div class="meta">'
            f'<div class="vname">{name}</div>'
            f'<div class="vsize">{human_size(f.stat().st_size)}</div>'
            f'<a class="btn" href="/download/{frel}">Download</a>'
            f'</div></div>'
        )

    videos = f'<div class="videos">{"".join(cards)}</div>' if cards else ""
    videos += other_files(d)
    if not sub and not videos:
        videos = '<div class="empty">This folder is empty.</div>'
    videos = upload_box(rel) + videos

    parent = d.parent.relative_to(BASE_DIR).as_posix() if d.parent != BASE_DIR else ""
    back_href = f"/folder/{quote(parent)}" if parent and parent != "." else "/"
    back = f'<a href="{back_href}">&lt; Back</a>'
    return PAGE.format(title=html.escape(d.name), back=back, body=sub + videos)


def ranged_file(path: Path, request: Request, download: bool) -> Response:
    """Serve a file with HTTP Range support (iPhone Safari needs this for video)."""
    size = path.stat().st_size
    ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if path.suffix.lower() == ".mov":
        ctype = "video/quicktime"

    headers = {"Accept-Ranges": "bytes"}
    if download:
        headers["Content-Disposition"] = f"attachment; filename*=UTF-8''{quote(path.name)}"

    range_header = request.headers.get("range")
    start, end = 0, size - 1
    status = 200

    if range_header and range_header.startswith("bytes="):
        try:
            s, e = range_header[6:].split(",")[0].strip().split("-")
            if s == "":                       # bytes=-500 (last 500 bytes)
                start = max(size - int(e), 0)
            else:
                start = int(s)
                if e:
                    end = min(int(e), size - 1)
        except ValueError:
            pass
        if start >= size:
            return Response(status_code=416,
                            headers={"Content-Range": f"bytes */{size}"})
        status = 206
        headers["Content-Range"] = f"bytes {start}-{end}/{size}"

    length = end - start + 1
    headers["Content-Length"] = str(length)

    def iterfile():
        with open(path, "rb") as fh:
            fh.seek(start)
            remaining = length
            while remaining > 0:
                data = fh.read(min(CHUNK, remaining))
                if not data:
                    break
                remaining -= len(data)
                yield data

    return StreamingResponse(iterfile(), status_code=status,
                             media_type=ctype, headers=headers)


@app.get("/stream/{rel:path}")
def stream(rel: str, request: Request):
    p = safe_path(rel)
    if not p.is_file():
        raise HTTPException(status_code=404)
    return ranged_file(p, request, download=False)


@app.get("/download/{rel:path}")
def download(rel: str, request: Request):
    p = safe_path(rel)
    if not p.is_file():
        raise HTTPException(status_code=404)
    return ranged_file(p, request, download=True)


# ---------------------------------------------------------------- main

if __name__ == "__main__":
    print(f"\nServing: {BASE_DIR}")
    print(f"On your phone open:  http://{local_ip()}:{PORT}\n")
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")