#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
==============================================================================
Instagram All-in-One Analyzer & Downloader (Agent CLI + Termux Edition)
------------------------------------------------------------------------------
Analyzes public Instagram Reels, posts, carousels, and public profiles:
  - Primary engine: yt-dlp (metadata, caption, likes/comments, duration, media)
  - Fallback engine: public OpenGraph HTML meta tags

Requirements:
    pip install requests yt-dlp

Usage:
    python3 scripts/instagram_tool.py --url "https://www.instagram.com/reel/..." --json
    python3 scripts/instagram_tool.py --user "@instagram" --json
    python3 scripts/instagram_tool.py --url "https://..." --download-video --out ./out --json
    python3 scripts/instagram_tool.py   # interactive Termux menu
==============================================================================
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Tuple
from urllib.parse import urlparse

try:
    import requests
except ImportError:
    print("[!] The 'requests' library is not installed. Run: pip install requests", file=sys.stderr)
    sys.exit(1)


DEFAULT_TIMEOUT = 25
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ar,en-US;q=0.9,en;q=0.8",
}


@dataclass
class InstagramInfo:
    shortcode: str = ""
    original_url: str = ""
    resolved_url: str = ""
    kind: str = "post"  # "reel", "post", "tv", or "profile"
    title: str = ""
    caption: str = ""
    username: str = ""
    full_name: str = ""
    profile_url: str = ""
    duration_seconds: int = 0
    upload_date: str = ""
    view_count: int = 0
    like_count: int = 0
    comment_count: int = 0
    thumbnail_url: str = ""
    source: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def safe_int(value: Any, default: int = 0) -> int:
    try:
        if value is None or value == "":
            return default
        return int(float(value))
    except (ValueError, TypeError):
        return default


def format_number(n: Any) -> str:
    num = safe_int(n, 0)
    if num >= 1_000_000:
        return f"{num / 1_000_000:.2f}M ({num:,})"
    if num >= 1_000:
        return f"{num / 1_000:.1f}K ({num:,})"
    return f"{num:,}"


def format_duration(seconds: int) -> str:
    seconds = max(0, safe_int(seconds, 0))
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"


def sanitize_filename(name: str, max_len: int = 80) -> str:
    cleaned = re.sub(r'[\\/*?:"<>|\r\n\t]+', "_", name).strip(" ._")
    cleaned = re.sub(r"_+", "_", cleaned)
    return (cleaned or "instagram_media")[:max_len]


def is_instagram_url(url: str) -> bool:
    host = urlparse(url.strip()).netloc.lower()
    return "instagram.com" in host or "instagr.am" in host


def detect_input_type(raw: str) -> Tuple[str, str]:
    text = raw.strip()
    if not text:
        return ("unknown", "")
    url_match = re.search(r"https?://[^\s\"'<>]+", text)
    if url_match:
        url = url_match.group(0).rstrip(".,;)!؟،]")
        if is_instagram_url(url):
            path = urlparse(url).path.lower()
            if "/reel/" in path or "/reels/" in path:
                return ("reel_url", url)
            if "/p/" in path or "/tv/" in path:
                return ("post_url", url)
            return ("profile_url", url)
    candidate = text.lstrip("@").strip().strip("/")
    if re.match(r"^[A-Za-z0-9._]{1,30}$", candidate):
        return ("username", f"https://www.instagram.com/{candidate}/")
    return ("unknown", text)


def extract_shortcode(url: str) -> str:
    m = re.search(r"/(?:reel|reels|p|tv)/([A-Za-z0-9_-]+)", url)
    return m.group(1) if m else ""


def get_default_output_dir() -> Path:
    termux_dl = Path("/sdcard/Download/InstagramTool")
    if Path("/sdcard/Download").exists() and os.access("/sdcard/Download", os.W_OK):
        termux_dl.mkdir(parents=True, exist_ok=True)
        return termux_dl
    local_dir = Path.cwd() / "instagram_downloads"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir


class InstagramClient:
    def __init__(self, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.timeout = timeout
        self.session = requests.Session()
        self.has_ytdlp = shutil.which("yt-dlp") is not None

    def _get_via_ytdlp(self, url: str, kind: str) -> Optional[InstagramInfo]:
        if not self.has_ytdlp:
            return None
        cmd = ["yt-dlp", "--dump-single-json", "--no-warnings", "--skip-download", url]
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=False)
            if res.returncode != 0 or not res.stdout.strip():
                return None
            raw = json.loads(res.stdout)
        except (subprocess.SubprocessError, ValueError, OSError):
            return None

        ud = str(raw.get("upload_date") or "")
        if len(ud) == 8 and ud.isdigit():
            ud = f"{ud[:4]}-{ud[4:6]}-{ud[6:8]}"
        uploader = str(raw.get("uploader_id") or raw.get("channel") or "").lstrip("@")
        return InstagramInfo(
            shortcode=str(raw.get("id") or extract_shortcode(url)),
            original_url=url,
            resolved_url=str(raw.get("webpage_url") or url),
            kind="reel" if kind == "reel_url" else "post",
            title=str(raw.get("title") or ""),
            caption=str(raw.get("description") or ""),
            username=uploader,
            full_name=str(raw.get("uploader") or ""),
            profile_url=f"https://www.instagram.com/{uploader}/" if uploader else "",
            duration_seconds=safe_int(raw.get("duration")),
            upload_date=ud,
            view_count=safe_int(raw.get("view_count")),
            like_count=safe_int(raw.get("like_count")),
            comment_count=safe_int(raw.get("comment_count")),
            thumbnail_url=str(raw.get("thumbnail") or ""),
            source="yt-dlp",
        )

    def _get_via_opengraph(self, url: str, kind: str) -> Optional[InstagramInfo]:
        try:
            resp = self.session.get(url, headers=DEFAULT_HEADERS, timeout=self.timeout, allow_redirects=True)
            if resp.status_code != 200:
                return None
            page = resp.text
            resolved = resp.url or url
        except requests.RequestException:
            return None

        def og(prop: str) -> str:
            m = re.search(
                rf'<meta[^>]+(?:property|name)=["\']{re.escape(prop)}["\'][^>]+content=["\'](.*?)["\']',
                page,
                re.IGNORECASE | re.DOTALL,
            )
            return html_lib.unescape(m.group(1)).strip() if m else ""

        title = og("og:title")
        desc = og("og:description") or og("description")
        img = og("og:image")
        if not (title or desc):
            return None
        return InstagramInfo(
            shortcode=extract_shortcode(resolved),
            original_url=url,
            resolved_url=resolved,
            kind="profile" if kind in ("profile_url", "username") else ("reel" if kind == "reel_url" else "post"),
            title=title,
            caption=desc,
            thumbnail_url=img,
            source="opengraph_html",
        )

    def get_info(self, raw_input: str) -> Tuple[Optional[InstagramInfo], str]:
        kind, value = detect_input_type(raw_input)
        if kind == "unknown":
            return None, f"Unrecognized Instagram URL or @username: {raw_input}"
        if kind in ("reel_url", "post_url"):
            info = self._get_via_ytdlp(value, kind)
            if info:
                return info, "OK"
        info = self._get_via_opengraph(value, kind)
        if info:
            return info, "OK (public OpenGraph metadata — install yt-dlp for full Reel/post stats)"
        return None, "Could not fetch Instagram content. It may be private, login-walled, or yt-dlp may be missing."

    def download_media(self, url: str, out_dir: Path, audio_only: bool = False, quiet: bool = False) -> Tuple[bool, str]:
        if not self.has_ytdlp:
            return False, "yt-dlp is not installed. Run: pip install yt-dlp"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_tpl = str(out_dir / "ig_%(id)s.%(ext)s")
        cmd = ["yt-dlp", "-x", "--audio-format", "mp3", "-o", out_tpl, url] if audio_only else ["yt-dlp", "-f", "best[ext=mp4]/best", "-o", out_tpl, url]
        try:
            res = subprocess.run(
                cmd,
                check=False,
                stdout=subprocess.DEVNULL if quiet else None,
                stderr=subprocess.DEVNULL if quiet else None,
            )
            if res.returncode == 0:
                files = sorted(out_dir.glob("ig_*.*"), key=lambda p: p.stat().st_mtime, reverse=True)
                return True, str(files[0]) if files else str(out_dir)
            return False, f"yt-dlp exited with code {res.returncode}"
        except OSError as exc:
            return False, str(exc)


def print_info(info: InstagramInfo) -> None:
    print("\n┌─── معلومات إنستغرام " + "─" * 32)
    print(f"│ النوع         : {info.kind}")
    print(f"│ العنوان       : {info.title or 'غير متوفر'}")
    if info.username:
        print(f"│ الحساب        : @{info.username} ({info.full_name})".strip())
    if info.duration_seconds:
        print(f"│ المدة         : {format_duration(info.duration_seconds)}")
    if info.upload_date:
        print(f"│ تاريخ النشر   : {info.upload_date}")
    if info.view_count:
        print(f"│ المشاهدات     : {format_number(info.view_count)}")
    if info.like_count:
        print(f"│ الإعجابات     : {format_number(info.like_count)}")
    if info.comment_count:
        print(f"│ التعليقات     : {format_number(info.comment_count)}")
    if info.caption:
        print(f"│ الوصف         : {info.caption.replace(chr(10), ' ')[:200]}")
    print(f"│ الرابط        : {info.resolved_url}")
    print(f"│ المصدر        : {info.source}")
    print("└" + "─" * 54)


def run_interactive() -> None:
    client = InstagramClient()
    out_dir = get_default_output_dir()
    print("=" * 60)
    print("   Instagram Analyzer & Downloader - Agent & Termux Edition")
    print("=" * 60)
    print(f" مجلد الحفظ: {out_dir}")
    while True:
        print("\nالقائمة الرئيسية:")
        print("  [1] تحليل Reel أو منشور أو حساب عام (@username)")
        print("  [2] تحميل Reel / فيديو (MP4)")
        print("  [3] تحميل الصوت فقط (MP3)")
        print("  [0] خروج")
        choice = input("\nاختر رقماً (أو الصق رابط/يوزر إنستغرام مباشرة): ").strip()
        if choice == "0":
            break
        elif choice in ("2", "3"):
            raw = input("أدخل رابط Reel أو منشور الفيديو: ").strip()
            ok, msg = client.download_media(raw, out_dir, audio_only=(choice == "3"))
            print(f"[{'+' if ok else '!'}] {msg}")
        else:
            raw = input("الصق الرابط أو @username: ").strip() if choice == "1" else choice
            info, status = client.get_info(raw)
            if info:
                print_info(info)
            else:
                print(f"[!] {status}")


def run_cli(args: argparse.Namespace) -> int:
    client = InstagramClient()
    out_dir = Path(args.out).expanduser().resolve() if args.out else get_default_output_dir()
    target = args.url or args.user or ""
    result: Dict[str, Any] = {"ok": False, "output_dir": str(out_dir)}

    info, status = client.get_info(target)
    if not info:
        result["error"] = status
        print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else f"[!] {status}")
        return 1

    downloads: Dict[str, Any] = {}
    if args.download_video:
        ok, msg = client.download_media(info.resolved_url or target, out_dir, audio_only=False, quiet=args.json)
        downloads["video_path"] = msg if ok else None
        downloads["video_error"] = None if ok else msg
    if args.download_audio:
        ok, msg = client.download_media(info.resolved_url or target, out_dir, audio_only=True, quiet=args.json)
        downloads["audio_path"] = msg if ok else None
        downloads["audio_error"] = None if ok else msg

    result.update({"ok": True, "media": info.to_dict(), "status_note": status})
    if downloads:
        result["downloads"] = downloads
    if args.save_json:
        out_dir.mkdir(parents=True, exist_ok=True)
        jpath = out_dir / f"ig_{sanitize_filename(info.shortcode or 'item')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        jpath.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        result["json_path"] = str(jpath)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_info(info)
    return 0


def main() -> None:
    p = argparse.ArgumentParser(description="Instagram Analyzer & Downloader (CLI + Termux UI).")
    p.add_argument("--url", help="Instagram Reel, post, or profile URL.")
    p.add_argument("--user", help="Instagram @username.")
    p.add_argument("--download-video", action="store_true", help="Download Reel/video (MP4).")
    p.add_argument("--download-audio", action="store_true", help="Download audio only (MP3).")
    p.add_argument("--out", help="Output directory.")
    p.add_argument("--json", action="store_true", help="Emit clean JSON output.")
    p.add_argument("--save-json", action="store_true", help="Save JSON report to disk.")
    args = p.parse_args()
    if args.url or args.user:
        sys.exit(run_cli(args))
    try:
        run_interactive()
    except KeyboardInterrupt:
        print("\n[!] تم الإيقاف.")


if __name__ == "__main__":
    main()
