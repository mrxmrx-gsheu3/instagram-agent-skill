---
name: instagram-agent-skill
description: Analyze any public Instagram Reel, post, carousel, or profile (@username) end-to-end. Runs instagram_tool.py to fetch metadata, caption, creator info, and stats, then runs video_vision.py to download the Reel/video, extract keyframes + a timestamped storyboard.jpg contact sheet, and transcribe speech with Whisper. Includes an automatic web-search fallback for cloud chat apps without terminal access.
---

# Instagram Agent Skill

Use this skill whenever the user sends a **public Instagram link** (`instagram.com/reel/...`, `/p/...`, `/tv/...`) or **`@username`**.

## Mode 1 — Local Agent / Terminal Environment (Full Power)
1. Run `python3 scripts/instagram_tool.py --url "<INSTAGRAM_URL>" --json` (or `--user "@<USERNAME>" --json`).
2. For Reels/videos, run `python3 scripts/video_vision.py --url "<INSTAGRAM_URL>" --frames 12 --out ./instagram_analysis --json`.
3. Inspect `./instagram_analysis/storyboard.jpg` (and individual images under `frames/` if needed) plus `transcript.text` from `analysis.json`.
4. Return a clean summary covering video content, spoken words, caption, stats, creator profile, and saved paths.

## Mode 2 — Cloud / No-Terminal Fallback (Web Search Mode)
If shell execution, `yt-dlp`, or direct downloads are disabled in your environment:
1. Use built-in web search / browsing tools to search for the public Instagram URL, `@username`, caption keywords, and public mentions.
2. Clearly distinguish verified web findings from details requiring local execution (`instagram_tool.py` + `video_vision.py`). Never fabricate stats, quotes, or unseen frames.
