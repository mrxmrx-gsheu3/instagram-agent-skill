# GitHub Copilot Instructions — Instagram Agent Skill

When the user asks to analyze or download a public Instagram link or `@username`:
1. Run `python3 scripts/instagram_tool.py --url "<URL>" --json`.
2. For Reels/videos, run `python3 scripts/video_vision.py --url "<URL>" --frames 12 --out ./instagram_analysis --json`.
3. Inspect `storyboard.jpg` and `analysis.json` without inventing missing stats or transcript lines.
