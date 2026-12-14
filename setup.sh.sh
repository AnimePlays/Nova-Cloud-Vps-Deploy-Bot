#!/usr/bin/env bash
set -e

REPO_RAW="https://raw.githubusercontent.com/YOUR_USER/pve-vps-bot/main"
DIR="pve-vps-bot"

echo "=== Downloading pve-vps-bot ==="
mkdir -p "$DIR" && cd "$DIR"

for f in bot.js pve_create.py package.json .env.example .gitignore README.md install.sh; do
  echo "Downloading $f ..."
  curl -fsSL "$REPO_RAW/$f" -o "$f"
done

chmod +x install.sh
echo "=== Files downloaded. Running install ==="
bash install.sh

echo "=== Done. Edit .env then run: npm start ==="