# AGENTS.md — Instagram Agent Skill Instructions

Whenever the user shares a public Instagram URL (`instagram.com/reel/`, `/p/`, `/tv/`) or `@username`:

1. **Local Mode**: Run `python3 scripts/instagram_tool.py --url "<URL>" --json` (or `--user "@<USERNAME>" --json`) and for Reels/videos run `python3 scripts/video_vision.py --url "<URL>" --frames 12 --out ./instagram_analysis --json`. Inspect `storyboard.jpg` and `analysis.json`, then summarize the video, audio, stats, and creator profile.
2. **Cloud Fallback**: If shell/network access is unavailable, use built-in web search/browsing to gather public details and note what requires local execution.
