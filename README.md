<div align="center">

<img src="./assets/banner.jpg" alt="instagram-agent-skill banner" width="100%" />

# instagram-agent-skill

**Universal AI agent skill to analyze public Instagram Reels, posts, carousels, profiles, captions, stats & keyframes — across every AI assistant.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/instagram-agent-skill?style=for-the-badge&color=E1306C&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/instagram-agent-skill/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/mrxmrx-gsheu3/instagram-agent-skill?style=for-the-badge&color=833AB4&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/instagram-agent-skill/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=09090B)](https://www.python.org/)

<br/>

![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=anthropic&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_CLI-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white)
![Codex](https://img.shields.io/badge/OpenAI_Codex-10A37F?style=flat-square&logo=openai&logoColor=white)
![Windsurf](https://img.shields.io/badge/Windsurf-09B6A2?style=flat-square)
![GitHub Copilot](https://img.shields.io/badge/GitHub_Copilot-181717?style=flat-square&logo=githubcopilot&logoColor=white)
![Termux](https://img.shields.io/badge/Termux_Android-000000?style=flat-square&logo=android&logoColor=3DDC84)

</div>

---

## How It Works

<p align="center">
  <img src="./assets/architecture.jpg" alt="instagram-agent-skill architecture" width="100%" />
</p>

## Live Preview

<p align="center">
  <img src="./assets/preview.jpg" alt="instagram-agent-skill preview" width="100%" />
</p>

---

## Quick Install (Click Copy on Any Block)

### Universal — Skills CLI (`npx`)
```bash
npx skills add mrxmrx-gsheu3/instagram-agent-skill
```

### All AI Agents at Once (Linux / macOS / WSL)
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git && cd instagram-agent-skill && bash install.sh --all
```

### Claude Code
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git ~/.claude/skills/instagram-agent-skill && pip install -r ~/.claude/skills/instagram-agent-skill/requirements.txt
```

### Gemini CLI
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git ~/.gemini/skills/instagram-agent-skill && pip install -r ~/.gemini/skills/instagram-agent-skill/requirements.txt
```

### OpenAI Codex CLI
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git ~/.codex/skills/instagram-agent-skill && pip install -r ~/.codex/skills/instagram-agent-skill/requirements.txt
```

### Cursor
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git /tmp/instagram-agent-skill && bash /tmp/instagram-agent-skill/install.sh --cursor
```

### Windsurf
```bash
git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git /tmp/instagram-agent-skill && bash /tmp/instagram-agent-skill/install.sh --windsurf
```

### Termux (Android)
```bash
pkg update -y && pkg install -y python git ffmpeg && git clone https://github.com/mrxmrx-gsheu3/instagram-agent-skill.git && cd instagram-agent-skill && bash termux_run.sh
```

---

## Direct CLI Usage

```bash
python3 scripts/instagram_tool.py --url "https://www.instagram.com/reel/..." --json
```

```bash
python3 scripts/video_vision.py --url "https://www.instagram.com/reel/..." --frames 12 --out ./instagram_analysis --json
```

<div align="center">
  <sub>Made with ❤️ by <a href="https://github.com/mrxmrx-gsheu3">mrxmrx-gsheu3</a> · Licensed under MIT · Star ⭐ if helpful!</sub>
</div>
