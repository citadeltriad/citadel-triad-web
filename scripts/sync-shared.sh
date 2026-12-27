#!/usr/bin/env bash
# Copies the shared design system (CSS, JS, images, vendor scripts, headers)
# from the group site (repo root) into each company site folder, so every
# folder can be deployed on its own as a Cloudflare Pages project.
# Run after changing anything in css/, js/ or assets/.
set -euo pipefail
cd "$(dirname "$0")/.."
for site in it tech; do
  mkdir -p "$site/css" "$site/js" "$site/assets"
  cp css/tailwind.css css/styles.css css/components.css css/group.css css/site.css css/pos.css "$site/css/"
  cp js/app.js js/motion.js js/translations.js js/translations-si.js js/contact.js js/pos.js js/pos-i18n.js "$site/js/"
  rm -rf "$site/assets/images" "$site/assets/vendor" "$site/assets/fonts"
  cp -R assets/images assets/vendor assets/fonts "$site/assets/"
  # Photos used on one site only (see scripts/site_photos.py)
  rm -rf "$site/assets/images/group"
  if [ "$site" = it ]; then rm -rf "$site/assets/images/iot"; else rm -rf "$site/assets/images/service" "$site/assets/images/trade" "$site/assets/images/dm" "$site/assets/images/hardware" "$site/assets/images/infra"; fi
  cp _headers "$site/_headers"
  echo "Synced shared files into $site/"
done
# dm.css/dm.js (Digital Marketing) and infra.css/infra.js (IT Infrastructure) are used on the IT site only.
mkdir -p it/css it/js
cp css/dm.css it/css/dm.css
cp js/dm.js it/js/dm.js
cp css/infra.css it/css/infra.css
cp js/infra.js it/js/infra.js
rm -f tech/css/dm.css tech/js/dm.js tech/css/infra.css tech/js/infra.js
echo "Synced dm and infra page files into it/"
# auto.css and auto.js are used by the Business Automation page on the IT site only.
cp css/auto.css it/css/auto.css
cp js/auto.js it/js/auto.js
rm -f tech/css/auto.css tech/js/auto.js
echo "Synced auto.css and auto.js into it/"
# industry.css is used by the Citadel POS industry pages and the POS page FAQ on the IT site only.
cp css/industry.css it/css/industry.css
rm -f tech/css/industry.css
echo "Synced industry.css into it/"
# shop.css and shop.js are used by the POS hardware shop and its strips on the IT site only.
cp css/shop.css it/css/shop.css
cp js/shop.js it/js/shop.js
rm -f tech/css/shop.css tech/js/shop.js
echo "Synced shop.css and shop.js into it/"
