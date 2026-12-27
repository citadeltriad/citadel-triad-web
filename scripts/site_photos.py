# Every photo on the three sites that is cropped from a larger source, in one list.
# name -> (source file name without extension, width, height, smaller width, focus x, focus y, zoom)
# focus is the point of the source the crop is centred on (0 to 1); zoom above 1 crops tighter.
# scripts/prepare-photos.py makes the WebP files; scripts/build-pages.py reads the sizes for the HTML.
# docs/photo-credits.md says where each source came from.
# Folders: group (citadeltriad.com), service and trade (IT site), iot (Technologies site).
PHOTOS = {
    'group/colombo-dusk': ('colombo-dusk', 1360, 432, 680, 0.5, 0.6, 1),
    'group/colombo-night': ('colombo-night', 1360, 432, 680, 0.5, 0.27, 1),
    'group/sigiriya': ('sigiriya', 1360, 432, 680, 0.47, 0.5, 1.25),
    'group/colombo-day': ('colombo-day', 1100, 660, 560, 0.42, 0.5, 1),
    'group/colombo-cta': ('colombo-day', 1360, 440, 680, 0.5, 0.42, 1),
    'group/homes': ('apartments', 720, 400, 400, 0.6, 0.5, 1.15),
    'group/horizon': ('mist', 720, 400, 400, 1, 0.75, 2.1),
    'group/desk': ('desk-calculator', 720, 600, 400, 0.5, 0.62, 1.1),
    'group/post-pos': ('shop', 960, 480, 560, 0.5, 0.75, 1),
    'group/post-iot': ('supermarket', 960, 480, 560, 0.5, 0.55, 1),
    'group/post-it': ('desk-laptop', 960, 480, 560, 0.5, 0.5, 1),
    'group/post-tech': ('circuit', 960, 480, 560, 0.36, 0.5, 2),
    'group/post-website': ('code', 960, 480, 560, 0.5, 0.4, 1),
    'group/post-itsite': ('rack', 960, 480, 560, 0.5, 0.5, 1),

    # IT site: the four services, how we work, contact
    'service/pos': ('shop', 800, 600, 440, 0.62, 0.6, 1),
    'service/marketing': ('lighthouse', 800, 600, 440, 0.6, 0.45, 1),
    'service/automation': ('code', 800, 600, 440, 0.45, 0.4, 1),
    'service/infra': ('rack', 800, 600, 440, 0.5, 0.5, 1),
    'service/how-understand': ('desk-calculator', 800, 500, 440, 0.5, 0.5, 1),
    'service/how-propose': ('notebook', 800, 500, 440, 0.5, 0.5, 1),
    'service/how-setup': ('rack', 800, 500, 440, 0.3, 0.3, 1.5),
    'service/how-support': ('headset', 800, 500, 440, 0.5, 0.5, 1),
    'service/counter': ('shop', 960, 440, 560, 0.5, 0.75, 1),
    'service/counter-wide': ('workdesk', 1360, 432, 680, 0.5, 0.74, 1),
    'service/cta': ('desk-laptop', 1360, 440, 680, 0.5, 0.5, 1),
    'service/contact': ('colombo-night', 1100, 660, 560, 0.5, 0.3, 1),

    # IT site: one photo for each shop type
    'trade/supermarket': ('supermarket', 880, 550, 440, 0.5, 0.5, 1),
    'trade/grocery-shop': ('grocery', 880, 550, 440, 0.55, 0.3, 1.1),
    'trade/fresh-food': ('fresh', 880, 550, 440, 0.5, 0.85, 1.12),
    'trade/hardware-shop': ('tools', 880, 550, 440, 0.5, 0.5, 1),
    'trade/bookshop': ('books', 880, 550, 440, 0.5, 0.5, 1),
    'trade/wholesale': ('store', 880, 550, 440, 0.8, 0.8, 1.4),
    'trade/clothing-store': ('clothing', 880, 550, 440, 0.5, 0.5, 1),
    'trade/shoe-shop': ('shop', 880, 550, 440, 0.8, 0.9, 1.35),
    'trade/cafe': ('cafe', 880, 550, 440, 0.5, 0.5, 1),
    'trade/restaurant': ('restaurant', 880, 550, 440, 0.5, 0.5, 1),
    'trade/bakery': ('bakery', 880, 550, 440, 0.5, 0.5, 1),
    'trade/liquor-store': ('wine', 880, 550, 440, 0.5, 0.5, 1),
    'trade/pharmacy': ('pharmacy', 880, 550, 440, 0.5, 0.5, 1),
    'trade/salon': ('salon', 880, 550, 440, 0.5, 0.5, 1),
    'trade/mobile-phone-shop': ('phones', 880, 550, 440, 0.95, 0.6, 1.45),
    'trade/electronics-shop': ('electronics', 880, 550, 440, 0.5, 0.5, 1),

    # Technologies site
    'iot/cold': ('snow', 800, 500, 440, 0.32, 0.55, 1.7),
    'iot/energy': ('power', 800, 500, 440, 0.5, 0.5, 1),
    'iot/equipment': ('rack', 800, 500, 440, 0.7, 0.6, 1.6),
    'iot/security': ('storm', 800, 500, 440, 0.45, 0.5, 1.3),
    'iot/retail': ('supermarket', 800, 450, 440, 0.5, 0.55, 1),
    'iot/food': ('diner', 800, 450, 440, 0.5, 0.5, 1),
    'iot/pharma': ('pharmacy', 800, 450, 440, 0.5, 0.5, 1),
    'iot/ops': ('colombo-day', 800, 450, 440, 0.6, 0.5, 1.6),
    'iot/pilot': ('notebook', 960, 440, 560, 0.5, 0.5, 1),
    'iot/pilot-wide': ('power', 1360, 432, 680, 0.5, 0.45, 1),
    'iot/cta': ('circuit', 1360, 440, 680, 0.45, 0.45, 1),
    'iot/contact': ('colombo-dusk', 1100, 660, 560, 0.5, 0.55, 1),
}
