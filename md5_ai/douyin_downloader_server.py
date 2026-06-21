import json
import mimetypes
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse


HOST = "127.0.0.1"
PORT = int(os.environ.get("DOUYIN_DOWNLOADER_PORT", "8765"))
BASE_DIR = Path(__file__).resolve().parent
DOWNLOAD_DIR = Path(os.environ.get("DOUYIN_DOWNLOAD_DIR", BASE_DIR / "downloads")).resolve()
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
FRONTEND_FILE = BASE_DIR / "code.html"


def json_bytes(payload):
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")


def is_supported_url(url):
    lower = (url or "").lower()
    return any(domain in lower for domain in ("douyin.com", "iesdouyin.com", "douyinvod.com", "v.douyin.com"))


def normalize_douyin_url(url):
    url = (url or "").strip()
    if not url:
        return ""
    parsed = urlparse(url)
    query = parse_qs(parsed.query)
    item_id = ""
    for key in ("modal_id", "aweme_id", "video_id", "item_id"):
        values = query.get(key)
        if values and values[0].isdigit():
            item_id = values[0]
            break
    if item_id and "douyin.com" in parsed.netloc.lower():
        return f"https://www.douyin.com/video/{item_id}"
    return url


def safe_file(path_value):
    target = Path(unquote(path_value)).resolve()
    try:
        target.relative_to(DOWNLOAD_DIR)
    except ValueError:
        raise PermissionError("file is outside download directory")
    if not target.exists() or not target.is_file():
        raise FileNotFoundError("file not found")
    return target


def file_payload(path):
    stat = path.stat()
    return {
        "name": path.name,
        "path": str(path),
        "size": stat.st_size,
        "size_mb": round(stat.st_size / (1024 * 1024), 2),
        "download_url": f"/file?path={quote(str(path))}",
    }


def platform_info(info):
    return {
        "title": info.get("title") or info.get("fulltitle") or "",
        "uploader": info.get("uploader") or info.get("creator") or info.get("channel") or "",
        "duration": info.get("duration") or 0,
        "webpage_url": info.get("webpage_url") or info.get("original_url") or "",
        "thumbnail": info.get("thumbnail") or "",
        "id": info.get("id") or "",
        "extractor": info.get("extractor") or "",
    }


def ytdlp_options(data, download):
    quality = data.get("quality", "best")
    outtmpl = str(DOWNLOAD_DIR / "%(title).80s_%(id)s.%(ext)s")
    opts = {
        "outtmpl": outtmpl,
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "ignoreerrors": False,
        "restrictfilenames": False,
        "windowsfilenames": True,
        "merge_output_format": "mp4",
        "skip_download": not download,
    }
    if quality == "mp4":
        opts["format"] = "best[ext=mp4]/best"
    elif quality == "small":
        opts["format"] = "worst[ext=mp4]/worst"
    else:
        opts["format"] = "bestvideo+bestaudio/best"

    if data.get("cookies_from_browser"):
        opts["cookiesfrombrowser"] = ("chrome",)
    return opts


def is_browser_cookie_error(message):
    lower = (message or "").lower()
    return "cookie" in lower and (
        "could not copy" in lower
        or "cookiesfrombrowser" in lower
        or "chrome cookie" in lower
    )


def run_ytdlp(data, download):
    try:
        import yt_dlp
    except Exception as exc:
        return {
            "success": False,
            "error": f"yt-dlp is not installed: {exc}",
            "install_hint": "Run: python -m pip install -U yt-dlp",
        }

    raw_url = (data.get("url") or "").strip()
    url = normalize_douyin_url(raw_url)
    if not is_supported_url(url):
        return {"success": False, "error": "请输入抖音分享链接或 douyin.com 链接"}

    def extract_with(use_browser_cookies):
        run_data = dict(data)
        run_data["cookies_from_browser"] = bool(use_browser_cookies and data.get("cookies_from_browser"))
        started_at = time.time()
        prepared_name = ""
        with yt_dlp.YoutubeDL(ytdlp_options(run_data, download)) as ydl:
            info_data = ydl.extract_info(url, download=download)
            if download and info_data:
                try:
                    prepared_name = str(Path(ydl.prepare_filename(info_data)).resolve())
                except Exception:
                    prepared_name = ""
        return info_data, started_at, prepared_name

    cookie_warning = ""
    prepared = ""
    try:
        info, started, prepared = extract_with(True)
    except Exception as exc:
        first_error = str(exc)
        if data.get("cookies_from_browser") and is_browser_cookie_error(first_error):
            try:
                info, started, prepared = extract_with(False)
                cookie_warning = "Chrome Cookie 读取失败，已自动改用无 Cookie 模式重试成功。公开视频可继续下载；需要登录的视频请关闭 Chrome 后重试，或取消勾选 Cookie。"
            except Exception as retry_exc:
                return {
                    "success": False,
                    "error": f"Chrome Cookie 读取失败，无 Cookie 重试也失败：{retry_exc}",
                    "hint": "先取消勾选“使用 Chrome Cookie”再试；如果视频必须登录，请完全关闭 Chrome 后重新启动下载服务，或换公开视频链接。",
                    "cookie_error": first_error,
                }
        else:
            return {
                "success": False,
                "error": first_error,
                "hint": "如果链接需要登录，可以勾选“使用 Chrome Cookie”，并确认 Chrome 已登录抖音；如果出现 Cookie 数据库复制失败，请取消勾选后重试。",
            }

    payload = {"success": True, "info": platform_info(info or {})}
    if cookie_warning:
        payload["warning"] = cookie_warning
    if raw_url and raw_url != url:
        payload["normalized_url"] = url
    if download:
        files = [
            p for p in DOWNLOAD_DIR.iterdir()
            if p.is_file() and p.stat().st_mtime >= started - 3
        ]
        files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
        if not files:
            prepared_path = Path(prepared).resolve() if prepared else None
            if prepared_path and prepared_path.exists():
                files = [prepared_path]
        if files:
            payload["file"] = file_payload(files[0])
            payload["files"] = [file_payload(path) for path in files[:5]]
        else:
            payload["success"] = False
            payload["error"] = "下载完成但没有找到输出文件"
    return payload


class Handler(BaseHTTPRequestHandler):
    server_version = "DouyinDownloader/1.0"

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def send_json(self, payload, status=200):
        body = json_bytes(payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_frontend(self):
        if not FRONTEND_FILE.exists():
            self.send_json({"success": False, "error": "code.html not found"}, 404)
            return
        body = FRONTEND_FILE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/code.html", "/index.html"):
            self.send_frontend()
            return

        if parsed.path == "/health":
            try:
                import yt_dlp
                version = yt_dlp.version.__version__
            except Exception:
                version = ""
            self.send_json({
                "success": True,
                "service": "douyin-downloader",
                "yt_dlp": version,
                "download_dir": str(DOWNLOAD_DIR),
            })
            return

        if parsed.path == "/file":
            try:
                params = parse_qs(parsed.query)
                target = safe_file(params.get("path", [""])[0])
                content_type = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
                self.send_response(200)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(target.stat().st_size))
                self.send_header("Content-Disposition", f"attachment; filename*=UTF-8''{quote(target.name)}")
                self.end_headers()
                with target.open("rb") as handle:
                    while True:
                        chunk = handle.read(1024 * 512)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
            except Exception as exc:
                self.send_json({"success": False, "error": str(exc)}, 404)
            return

        self.send_json({"success": False, "error": "not found"}, 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        try:
            data = self.read_json()
        except Exception as exc:
            self.send_json({"success": False, "error": f"invalid json: {exc}"}, 400)
            return

        if parsed.path == "/probe":
            self.send_json(run_ytdlp(data, download=False))
            return
        if parsed.path == "/download":
            self.send_json(run_ytdlp(data, download=True))
            return

        self.send_json({"success": False, "error": "not found"}, 404)

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.log_date_time_string(), fmt % args))


def main():
    print(f"Douyin downloader server: http://{HOST}:{PORT}")
    print(f"Download dir: {DOWNLOAD_DIR}")
    print("Use this service only for videos you own or have permission to download.")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
