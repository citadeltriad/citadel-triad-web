#!/usr/bin/env bash
# Copies the shared design system (CSS, JS, images, vendor scripts, headers)
# from the group site (repo root) into each company site folder, so every
# folder can be deployed on its own as a Cloudflare Pages project.
# Run after changing anything in css/, js/ or assets/.
set -euo pipefail
cd "$(dirname "$0")/.."
for site in it tech; do
  mkdir -p "$site/css" "$site/js" "$site/assets"
  cp css/tailwind.css css/styles.css css/components.css css/group.css css/site.css css/pos.css css/dm.css "$site/css/"
  cp js/app.js js/motion.js js/translations.js js/contact.js js/pos.js js/pos-i18n.js js/dm.js "$site/js/"
  rm -rf "$site/assets/images" "$site/assets/vendor"
  cp -R assets/images assets/vendor "$site/assets/"
  cp _headers "$site/_headers"
  echo "Synced shared files into $site/"
done
