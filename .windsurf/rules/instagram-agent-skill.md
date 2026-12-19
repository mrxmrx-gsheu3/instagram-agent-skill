# Instagram Agent Skill (Windsurf Rule)

When the user shares a public Instagram URL or `@username`:
1. Run `python3 scripts/instagram_tool.py --url "<URL>" --json`.
2. For Reels/videos, run `python3 scripts/video_vision.py --url "<URL>" --frames 12 --out ./instagram_analysis --json`.
3. Inspect `storyboard.jpg` and `analysis.json`, then summarize the content, audio, stats, and creator profile.
