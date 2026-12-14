#!/usr/bin/env bash
set -e

echo "=== Installing pve-vps-bot ==="

if ! command -v python3 >/dev/null 2>&1; then
  sudo apt-get update -y && sudo apt-get install -y python3 python3-pip
fi

if ! command -v node >/dev/null 2>&1; then
  curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
  sudo apt-get install -y nodejs
fi

python3 -m pip install --break-system-packages requests urllib3 || python3 -m pip install requests urllib3

npm install

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env — edit it before starting the bot."
fi

echo "=== Done. Edit .env, then run: npm start ==="