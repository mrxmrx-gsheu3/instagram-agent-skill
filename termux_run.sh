#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "   Instagram Easy Engine (Termux Edition)"
echo "=========================================="

if ! command -v python3 >/dev/null 2>&1; then
  pkg install -y python 2>/dev/null || true
fi

if ! python3 -c "import requests" >/dev/null 2>&1; then
  python3 -m pip install -r "$DIR/requirements.txt"
fi

echo ""
echo "اختر العملية:"
echo "  [1] تحليل/تحميل Reel أو منشور أو حساب (واجهة تفاعلية)"
echo "  [2] تحليل Reel كامل + إطارات وصوت وstoryboard.jpg"
echo "  [3] تحليل حساب بالـ @username (JSON)"
echo "  [0] خروج"
echo ""
read -rp "اختيارك: " CHOICE

case "$CHOICE" in
  1) python3 "$DIR/scripts/instagram_tool.py" ;;
  2)
    read -rp "الصق رابط Reel أو فيديو إنستغرام: " URL
    python3 "$DIR/scripts/instagram_tool.py" --url "$URL" --save-json
    python3 "$DIR/scripts/video_vision.py" --url "$URL" --frames 12 --out "$DIR/instagram_analysis"
    ;;
  3)
    read -rp "اكتب اليوزر (مثال @instagram): " USER
    python3 "$DIR/scripts/instagram_tool.py" --user "$USER" --json
    ;;
  0) echo "مع السلامة!" ;;
  *) echo "[!] خيار غير صحيح." ;;
esac
