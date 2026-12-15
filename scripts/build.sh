#!/usr/bin/env bash
# Full build: pages + translations, Tailwind CSS, then copy shared files into company sites.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build-pages.py
python3 scripts/build-si.py
npx --yes tailwindcss@3.4.17 -c tailwind.config.js -o css/tailwind.css --minify
bash scripts/sync-shared.sh
python3 scripts/cache-bust.py
