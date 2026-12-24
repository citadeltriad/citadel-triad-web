# POS hardware shop: it/pos-machine-prices.html, and the hardware strips on the home and POS pages.
# Run by scripts/build-pages.py (exec'd into its globals, so T, tx, hero, section, page ... are in scope).
# To change a price, edit the number in HW below and run: bash scripts/build.sh
# Photos: assets/images/hardware/<id>.webp (square, white background, see scripts/prepare-hardware-images.py).
# A product without a photo file shows its line icon instead.

HW_URL = IT + '/pos-machine-prices'
HW_CATS = [
  ('terminals', ('Terminals and PCs', 'ටර්මිනල් සහ පරිගණක')),
  ('printers', ('Bill printers', 'බිල් මුද්‍රණ යන්ත්‍ර')),
  ('scanners', ('Barcode scanners', 'බාර්කෝඩ් ස්කෑනර්')),
  ('labels', ('Label printers', 'ලේබල් මුද්‍රණ යන්ත්‍ර')),
  ('drawers', ('Cash drawers', 'මුදල් ලාච්චු')),
  ('extras', ('Scales, paper and labels', 'තරාදි, කඩදාසි සහ ලේබල්')),
]
HW_ICONS = {
  'terminals': ic('<rect x="3" y="3" width="18" height="12" rx="2"/><path d="M12 15v4M7 21h10l-1-2H8z"/>'),
  'printers': ic('<path d="M5 11h14a2 2 0 0 1 2 2v7H3v-7a2 2 0 0 1 2-2zM7 11V3h10v8M10 6h4M7 16h10"/>'),
  'scanners': ic('<path d="M4 7V4h3M17 4h3v3M20 17v3h-3M7 20H4v-3M8 8v8M11 8v8M14 8v8M16.5 8v8"/>'),
  'labels': ic('<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>'),
  'drawers': ic('<rect x="2" y="8" width="20" height="10" rx="2"/><path d="M2 13h20M10 15.5h4M5 8l1.5-3h11L19 8"/>'),
  'extras': ic('<path d="M4 20h16l-1.5-8h-13zM6 8h12M12 8v4M10 16h4"/>'),
}
# id, category, name, LKR, (en, si) what it is for, [(en, si) specs]
HW = [
  ('beldon-posm900', 'terminals', ('Beldon POSM900 touch terminal', 'Beldon POSM900 ස්පර්ශ ටර්මිනලය'), 208900,
   ('An all-in-one touch PC for the counter, with room to run Citadel POS all day.', 'දවස පුරා Citadel POS ක්‍රියා කරවීමට කවුළුව සඳහා සියල්ල-එකක ස්පර්ශ පරිගණකයකි.'),
   [('15.6-inch touch screen', 'අඟල් 15.6 ස්පර්ශ තිරය'), ('Intel Core i5, 8 GB RAM', 'Intel Core i5, 8 GB RAM'), ('256 GB SSD', '256 GB SSD')]),
  ('dbl-i3-dual', 'terminals', ('DBL i3 touch terminal, two screens', 'DBL i3 ස්පර්ශ ටර්මිනලය, තිර දෙකක්'), 178900,
   ('The cashier works on one screen while the customer follows the bill on the other.', 'අයකැමි එක් තිරයක වැඩ කරන අතර ගනුදෙනුකරු අනෙක් තිරයෙන් බිල්පත බලයි.'),
   [('15.6-inch touch screen, 11.3-inch customer screen', 'අඟල් 15.6 ස්පර්ශ තිරය, අඟල් 11.3 ගනුදෙනුකරු තිරය'), ('Intel Core i3 (10th gen), 8 GB RAM', 'Intel Core i3 (10 වන පරම්පරාව), 8 GB RAM'), ('256 GB SSD', '256 GB SSD')]),
  ('dbl-i3', 'terminals', ('DBL i3 touch terminal', 'DBL i3 ස්පර්ශ ටර්මිනලය'), 167900,
   ('One tidy touch till for a shop, cafe or pharmacy.', 'වෙළඳසැලක්, කැෆේ එකක් හෝ ඔසුසලක් සඳහා පිළිවෙළ ස්පර්ශ ටිල් එකක්.'),
   [('15.6-inch touch screen', 'අඟල් 15.6 ස්පර්ශ තිරය'), ('Intel Core i3 (10th gen), 8 GB RAM', 'Intel Core i3 (10 වන පරම්පරාව), 8 GB RAM'), ('256 GB SSD', '256 GB SSD')]),
  ('dbl-i5-dual', 'terminals', ('DBL i5 touch terminal, two screens', 'DBL i5 ස්පර්ශ ටර්මිනලය, තිර දෙකක්'), 161900,
   ('A customer screen for less, on an older i5 processor.', 'පැරණි i5 සකසනයක් සමඟ, අඩු මිලකට ගනුදෙනුකරු තිරයක්.'),
   [('15.6-inch touch screen, 11.3-inch customer screen', 'අඟල් 15.6 ස්පර්ශ තිරය, අඟල් 11.3 ගනුදෙනුකරු තිරය'), ('Intel Core i5 (5th gen), 8 GB RAM', 'Intel Core i5 (5 වන පරම්පරාව), 8 GB RAM'), ('256 GB SSD', '256 GB SSD')]),
  ('beldon-sp999', 'terminals', ('Beldon SP999 touch terminal', 'Beldon SP999 ස්පර්ශ ටර්මිනලය'), 145900,
   ('A lower-cost touch till with a small price display facing the customer.', 'ගනුදෙනුකරු දෙසට මිල පෙන්වන කුඩා තිරයක් සහිත අඩු මිලැති ස්පර්ශ ටිල් එකක්.'),
   [('15.6-inch touch screen', 'අඟල් 15.6 ස්පර්ශ තිරය'), ('Intel Core i7 (4th gen), 8 GB RAM', 'Intel Core i7 (4 වන පරම්පරාව), 8 GB RAM'), ('256 GB SSD, Wi-Fi', '256 GB SSD, Wi-Fi')]),
  ('pc-i3-set', 'terminals', ('Used i3 PC, full set', 'භාවිත කළ i3 පරිගණකය, සම්පූර්ණ කට්ටලය'), 48900,
   ('A low-cost computer for a first till, with everything to plug in and start.', 'පළමු ටිල් එක සඳහා අඩු මිලැති පරිගණකයක්, සම්බන්ධ කර ආරම්භ කිරීමට අවශ්‍ය සියල්ල සමඟ.'),
   [('Intel Core i3 (3rd gen), 8 GB RAM', 'Intel Core i3 (3 වන පරම්පරාව), 8 GB RAM'), ('128 GB SSD and 500 GB hard disk', '128 GB SSD සහ 500 GB දෘඪ තැටිය'), ('22-inch monitor, keyboard and mouse', 'අඟල් 22 මොනිටරය, යතුරු පුවරුව සහ මූසිකය')]),
  ('xp-q80b', 'printers', ('Xprinter XP-Q80B', 'Xprinter XP-Q80B'), 15290,
   ('The everyday 80 mm bill printer for most shops.', 'බොහෝ වෙළඳසැල් සඳහා දිනපතා භාවිත වන 80 mm බිල් මුද්‍රණ යන්ත්‍රය.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB and network', 'USB සහ ජාල'), ('Opens the cash drawer', 'මුදල් ලාච්චුව විවෘත කරයි')]),
  ('xp-t80q', 'printers', ('Xprinter XP-T80Q', 'Xprinter XP-T80Q'), 18900,
   ('A small square printer for a counter with little space.', 'ඉඩ අඩු කවුළුවකට කුඩා හතරැස් මුද්‍රණ යන්ත්‍රයක්.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB', 'USB'), ('Compact body', 'කුඩා බඳ')]),
  ('xp-q838l', 'printers', ('Xprinter XP-Q838L', 'Xprinter XP-Q838L'), 19990,
   ('A bill printer with a lift-up lid, so changing the roll is quick.', 'ඉහළට ඔසවන පියනක් ඇති බැවින් රෝලය ඉක්මනින් මාරු කළ හැකි බිල් මුද්‍රණ යන්ත්‍රයක්.'),
   [('80 mm thermal', '80 mm තාප'), ('USB', 'USB'), ('Paper loads from the top', 'කඩදාසි ඉහළින් දමයි')]),
  ('beldon-pp991-usb', 'printers', ('Beldon BNPP991 USB', 'Beldon BNPP991 USB'), 20990,
   ('A fast bill printer for one till.', 'එක් ටිල් එකක් සඳහා වේගවත් බිල් මුද්‍රණ යන්ත්‍රයක්.'),
   [('80 mm thermal', '80 mm තාප'), ('USB', 'USB'), ('Up to 230 mm a second', 'තත්පරයට 230 mm දක්වා')]),
  ('beldon-pp991-net', 'printers', ('Beldon BNPP991 network', 'Beldon BNPP991 ජාල'), 32490,
   ('Sits away from the till, so it also works as a kitchen printer.', 'ටිල් එකෙන් ඈත තැබිය හැකි නිසා මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයක් ලෙසද ක්‍රියා කරයි.'),
   [('80 mm thermal', '80 mm තාප'), ('Network cable', 'ජාල කේබලය'), ('Up to 230 mm a second', 'තත්පරයට 230 mm දක්වා')]),
  ('beldon-bs1908', 'scanners', ('Beldon BS1908 with stand', 'Beldon BS1908 ආධාරකය සමඟ'), 8090,
   ('Use it in the hand, or leave it on the stand and pass items under it.', 'අතින් භාවිත කරන්න, නැතහොත් ආධාරකයේ තබා භාණ්ඩ ඒ යටින් යවන්න.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Reads codes on phone screens', 'දුරකථන තිරවල කේත කියවයි'), ('Stand included', 'ආධාරකය ඇතුළත්')]),
  ('aoqi-a8', 'scanners', ('AOQI A8 wireless', 'AOQI A8 රැහැන් රහිත'), 9690,
   ('A low-cost cordless scanner with a small USB receiver for the till.', 'ටිල් එකට කුඩා USB ග්‍රාහකයක් සහිත අඩු මිලැති රැහැන් රහිත ස්කෑනරයක්.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('2.4 GHz wireless', '2.4 GHz රැහැන් රහිත'), ('USB receiver', 'USB ග්‍රාහකය')]),
  ('scanner-wired-1d', 'scanners', ('Wired laser scanner', 'රැහැන් සහිත ලේසර් ස්කෑනරය'), 11390,
   ('A simple hand scanner for ordinary product barcodes.', 'සාමාන්‍ය භාණ්ඩ බාර්කෝඩ් සඳහා සරල අත් ස්කෑනරයක්.'),
   [('1D barcodes only', '1D බාර්කෝඩ් පමණි'), ('USB cable, nothing to charge', 'USB කේබලය, ආරෝපණය අවශ්‍ය නැත'), ('Trigger grip', 'ට්‍රිගර් අල්ලුව')]),
  ('aoqi-aq6180', 'scanners', ('AOQI AQ6180 desktop', 'AOQI AQ6180 මේස මත'), 13290,
   ('Stands on the counter, so the cashier keeps both hands free.', 'කවුළුව මත තබන බැවින් අයකැමිගේ දෑතම නිදහස්ය.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Reads from any angle', 'ඕනෑම කෝණයකින් කියවයි'), ('USB', 'USB')]),
  ('beldon-bsd201', 'scanners', ('Beldon BSD201 desktop', 'Beldon BSD201 මේස මත'), 14690,
   ('A small desktop scanner for shops with a steady queue.', 'නිරන්තර පෝලිමක් ඇති වෙළඳසැල් සඳහා කුඩා මේස ස්කෑනරයක්.'),
   [('Common 1D and 2D codes', 'පොදු 1D සහ 2D කේත'), ('Stands on the counter', 'කවුළුව මත සිටියි'), ('60 scans a second', 'තත්පරයට ස්කෑන් 60')]),
  ('luckydoor-l600e', 'scanners', ('Luckydoor L600E desktop', 'Luckydoor L600E මේස මත'), 14890,
   ('Pass the item in front of it and the code is read.', 'භාණ්ඩය ඉදිරියෙන් යවන විට කේතය කියවයි.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Hands-free', 'අත් නොයොදා'), ('USB', 'USB')]),
  ('beldon-bs1900d', 'scanners', ('Beldon BS1900D desktop', 'Beldon BS1900D මේස මත'), 19790,
   ('Reads items from any angle, for busy supermarket tills.', 'කාර්යබහුල සුපිරි වෙළඳසැල් කවුළු සඳහා ඕනෑම කෝණයකින් කියවයි.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Hands-free', 'අත් නොයොදා'), ('100 scans a second', 'තත්පරයට ස්කෑන් 100')]),
  ('beldon-bs2062r', 'scanners', ('Beldon BS2062R wireless', 'Beldon BS2062R රැහැන් රහිත'), 31890,
   ('Carry it to heavy items or around the shelves.', 'බර භාණ්ඩ වෙත හෝ රාක්ක අතරට රැගෙන යන්න.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('2.4 GHz and Bluetooth', '2.4 GHz සහ Bluetooth'), ('Rechargeable battery', 'නැවත ආරෝපණය කළ හැකි බැටරිය')]),
  ('xp-t361u', 'labels', ('Xprinter XP-T361U, labels and bills', 'Xprinter XP-T361U, ලේබල් සහ බිල්'), 20990,
   ('A lower-cost way to print shelf labels and receipts on one machine.', 'රාක්ක ලේබල් සහ රිසිට්පත් එකම යන්ත්‍රයකින් අඩු වියදමකින් මුද්‍රණය කරන්න.'),
   [('Rolls 20 to 80 mm wide', 'පළල 20 සිට 80 mm දක්වා රෝල්'), ('203 dpi thermal', '203 dpi තාප'), ('USB', 'USB')]),
  ('xp-365b', 'labels', ('Xprinter XP-365B, labels and bills', 'Xprinter XP-365B, ලේබල් සහ බිල්'), 26990,
   ('One small printer that does both labels and receipts.', 'ලේබල් සහ රිසිට්පත් දෙකම කරන එක් කුඩා මුද්‍රණ යන්ත්‍රයක්.'),
   [('Labels and receipts', 'ලේබල් සහ රිසිට්පත්'), ('203 dpi thermal', '203 dpi තාප'), ('USB', 'USB')]),
  ('drawer-5n8c', 'drawers', ('Standard cash drawer', 'සම්මත මුදල් ලාච්චුව'), 13290,
   ('A plain metal drawer for a single till.', 'එක් ටිල් එකක් සඳහා සරල ලෝහ ලාච්චුවක්.'),
   [('5 note and 8 coin trays', 'නෝට්ටු කොටු 5 සහ කාසි කොටු 8'), ('Key lock', 'යතුරු අගුල'), ('Connects to the bill printer', 'බිල් මුද්‍රණ යන්ත්‍රයට සම්බන්ධ වේ')]),
  ('beldon-cd333i', 'drawers', ('Beldon CD333I cash drawer', 'Beldon CD333I මුදල් ලාච්චුව'), 18900,
   ('A heavy-duty drawer that opens by itself when a cash bill is printed.', 'මුදල් බිල්පතක් මුද්‍රණය වන විට ඉබේම විවෘත වන ශක්තිමත් ලාච්චුවක්.'),
   [('Metal body with a key lock', 'යතුරු අගුලක් සහිත ලෝහ බඳ'), ('5 note and 8 coin trays', 'නෝට්ටු කොටු 5 සහ කාසි කොටු 8'), ('Connects to the bill printer', 'බිල් මුද්‍රණ යන්ත්‍රයට සම්බන්ධ වේ')]),
  ('budry-wp15t', 'extras', ('Budry BES-WP15T scale', 'Budry BES-WP15T තරාදිය'), 42990,
   ('A price-computing scale for rice, vegetables and fresh food.', 'සහල්, එළවළු සහ නැවුම් ආහාර සඳහා මිල ගණනය කරන තරාදියක්.'),
   [('Weighs up to 15 kg', '15 kg දක්වා කිරයි'), ('Display on a pole for customers', 'ගනුදෙනුකරුවන් සඳහා කණුවක තිරය'), ('Runs on mains or battery', 'විදුලියෙන් හෝ බැටරියෙන් ක්‍රියා කරයි')]),
  ('budry-label', 'extras', ('Budry barcode label scale', 'Budry බාර්කෝඩ් ලේබල් තරාදිය'), 243900,
   ('Weighs, then prints a barcode label that the till scans.', 'කිරා, ටිල් එක ස්කෑන් කරන බාර්කෝඩ් ලේබලයක් මුද්‍රණය කරයි.'),
   [('Weighs up to 15 kg', '15 kg දක්වා කිරයි'), ('Prints the item name, weight and barcode', 'භාණ්ඩයේ නම, බර සහ බාර්කෝඩ් මුද්‍රණය කරයි'), ('Works with Sinhala item names', 'සිංහල භාණ්ඩ නම් සමඟ ක්‍රියා කරයි')]),
  ('paper-80', 'extras', ('Bill paper roll, 80 x 80 mm', 'බිල් කඩදාසි රෝලය, 80 x 80 mm'), 330,
   ('Thermal paper for 80 mm bill printers.', '80 mm බිල් මුද්‍රණ යන්ත්‍ර සඳහා තාප කඩදාසි.'),
   [('80 mm wide', 'පළල 80 mm'), ('80 mm across', 'විෂ්කම්භය 80 mm'), ('Price for one roll', 'එක් රෝලයක මිල')]),
  ('label-38x25', 'extras', ('Barcode label roll, 38 x 25 mm', 'බාර්කෝඩ් ලේබල් රෝලය, 38 x 25 mm'), 920,
   ('Sticky labels for price tags and product barcodes.', 'මිල ටැග් සහ භාණ්ඩ බාර්කෝඩ් සඳහා ඇලෙන ලේබල්.'),
   [('1,000 labels on a roll', 'රෝලයක ලේබල් 1,000'), ('Direct thermal, no ink or ribbon', 'සෘජු තාප, තීන්ත හෝ රිබන් අවශ්‍ය නැත'), ('Price for one roll', 'එක් රෝලයක මිල')]),
]
HW_BY = {h[0]: h for h in HW}
HW_SETS = [  # key, name, who it is for, product ids
  ('starter', ('Starter counter', 'ආරම්භක කවුළුව'), ('For a shop that already has a Windows PC.', 'දැනටමත් Windows පරිගණකයක් ඇති වෙළඳසැලකට.'), ['xp-q80b', 'beldon-bs1908', 'beldon-cd333i']),
  ('full', ('Complete shop counter', 'සම්පූර්ණ වෙළඳසැල් කවුළුව'), ('Everything for a new till in a shop or mini market.', 'වෙළඳසැලක හෝ කුඩා සුපිරි වෙළඳසැලක නව ටිල් එකකට අවශ්‍ය සියල්ල.'), ['beldon-posm900', 'xp-q80b', 'beldon-bs1900d', 'beldon-cd333i']),
  ('food', ('Restaurant counter', 'අවන්හල් කවුළුව'), ('A touch till at the counter, and a second printer in the kitchen.', 'කවුළුවේ ස්පර්ශ ටිල් එකක් සහ මුළුතැන්ගෙයි දෙවන මුද්‍රණ යන්ත්‍රයක්.'), ['beldon-posm900', 'xp-q80b', 'beldon-pp991-net', 'beldon-cd333i']),
]
HW_NOTE = ('Prices are in Sri Lankan rupees and can change with stock and the exchange rate. We confirm the final price, stock and warranty in writing before you pay.',
           'මිල ගණන් ශ්‍රී ලංකා රුපියල් වලිනි. තොග සහ විනිමය අනුපාතය අනුව වෙනස් විය හැක. ඔබ ගෙවීමට පෙර අවසාන මිල, තොග සහ වගකීම අපි ලිඛිතව තහවුරු කරන්නෙමු.')
HW_FAQ = [
  (('How much does a POS machine cost in Sri Lanka?', 'ශ්‍රී ලංකාවේ POS යන්ත්‍රයක මිල කීයද?'),
   (f'At Citadel, touch POS terminals start at LKR {HW_BY["beldon-sp999"][3]:,}. If you already have a Windows PC, a bill printer, barcode scanner and cash drawer together come to LKR {sum(HW_BY[i][3] for i in HW_SETS[0][3]):,}. The Citadel POS software is a separate monthly plan.',
    f'Citadel හි ස්පර්ශ POS ටර්මිනල් LKR {HW_BY["beldon-sp999"][3]:,} සිට ආරම්භ වේ. ඔබට දැනටමත් Windows පරිගණකයක් තිබේ නම්, බිල් මුද්‍රණ යන්ත්‍රයක්, බාර්කෝඩ් ස්කෑනරයක් සහ මුදල් ලාච්චුවක් එකතුව LKR {sum(HW_BY[i][3] for i in HW_SETS[0][3]):,} කි. Citadel POS මෘදුකාංගය වෙනම මාසික සැලැස්මකි.')),
  (('Can I use the printer or scanner I already have?', 'මා සතු මුද්‍රණ යන්ත්‍රය හෝ ස්කෑනරය භාවිත කළ හැකිද?'),
   ('Usually, yes. Citadel POS prints to any 80 mm or 58 mm printer Windows can see, and most USB barcode scanners work as they are. Tell us the models and we will check.',
    'බොහෝ විට ඔව්. Windows හඳුනාගන්නා ඕනෑම 80 mm හෝ 58 mm මුද්‍රණ යන්ත්‍රයකට Citadel POS මුද්‍රණය කරන අතර බොහෝ USB බාර්කෝඩ් ස්කෑනර් එලෙසම ක්‍රියා කරයි. මාදිලි අපට කියන්න, අපි පරීක්ෂා කරන්නෙමු.')),
  (('Do you set the machines up?', 'ඔබ යන්ත්‍ර සකසා දෙනවාද?'),
   ('Yes. Our team connects the hardware, installs Citadel POS and tests a bill with you. Setup is quoted with your order.',
    'ඔව්. අපගේ කණ්ඩායම දෘඩාංග සම්බන්ධ කර, Citadel POS ස්ථාපනය කර, ඔබ සමඟ බිල්පතක් පරීක්ෂා කරයි. සැකසීමේ ගාස්තුව ඔබේ ඇණවුම සමඟ දෙනු ලැබේ.')),
  (('How do I order?', 'ඇණවුම් කරන්නේ කෙසේද?'),
   ('Add what you need to your list on this page and send it on WhatsApp. We reply with a written quotation. Nothing is charged on this website.',
    'මෙම පිටුවේ ඔබට අවශ්‍ය දේ ඔබේ ලැයිස්තුවට එක් කර WhatsApp හරහා යවන්න. අපි ලිඛිත මිල ගණනක් සමඟ පිළිතුරු දෙන්නෙමු. මෙම වෙබ් අඩවියේ කිසිවක් අය නොකෙරේ.')),
]

def hw_lkr(n): return f'LKR {n:,}'

def hw_img(h, ns, sizes='(max-width: 600px) 90vw, 300px'):
    hid, cat, name = h[0], h[1], h[2]
    src = f'assets/images/hardware/{hid}.webp'
    if not os.path.exists(src):
        return f'<div class="hw-photo is-icon" >{HW_ICONS[cat]}' + tx('span', 'it.hw.nophoto', 'Photo on request', 'ඡායාරූපය ඉල්ලීම මත', cls='hw-nophoto font-sinhala-body') + '</div>'
    return f'<div class="hw-photo"><img src="{src}" alt="{html.escape(name[0])}" width="600" height="600" loading="lazy" decoding="async"></div>'

def hw_card(h):
    hid, cat, name, price, what, specs = h
    k = 'it.hw.p.' + hid
    return (f'<li class="hw-card" id="{hid}" data-hw-cat="{cat}" data-hw-id="{hid}" data-hw-name="{html.escape(name[0])}" data-hw-price="{price}">'
            + hw_img(h, k)
            + '<div class="hw-body">' + tx('h3', k + '.n', *name, cls='hw-name font-sinhala-heading')
            + tx('p', k + '.w', *what, cls='hw-what font-sinhala-body')
            + '<ul class="hw-specs font-sinhala-body">' + ''.join(tx('li', f'{k}.s{i}', *s) for i, s in enumerate(specs)) + '</ul>'
            + f'<div class="hw-buy"><strong class="hw-price">{hw_lkr(price)}</strong>'
            + f'<button type="button" class="hw-add" data-hw-add="{hid}"><span {T("it.hw.add", "Add to list", "ලැයිස්තුවට එක් කරන්න")}>Add to list</span>'
            + f'<span class="sr-only"> {html.escape(name[0])}</span></button></div></div></li>')

def hw_mini(ids, ns):
    """Small product tiles that link to the shop page (home and POS pages)."""
    return '<ul class="hw-mini">' + ''.join(
        f'<li><a class="hw-mini-card" href="pos-machine-prices.html#{h[0]}">' + hw_img(h, ns)
        + tx('span', f'{ns}.{h[0]}', *h[2], cls='hw-mini-name font-sinhala-heading')
        + f'<span class="hw-mini-price">{hw_lkr(h[3])}</span></a></li>' for h in (HW_BY[i] for i in ids)) + '</ul>'

def hw_strip(ns, cls='grp-section'):
    return section(head_block(ns, ('POS HARDWARE', 'POS දෘඩාංග'), ('Machines for your counter, with prices', 'ඔබේ කවුළුවට යන්ත්‍ර, මිල ගණන් සමඟ'),
                   ('Touch terminals, bill printers, scanners, scales and cash drawers that work with Citadel POS, set up by our team.',
                    'Citadel POS සමඟ ක්‍රියා කරන ස්පර්ශ ටර්මිනල්, බිල් මුද්‍රණ යන්ත්‍ර, ස්කෑනර්, තරාදි සහ මුදල් ලාච්චු, අපගේ කණ්ඩායම විසින් සකසා දෙනු ලැබේ.'),
                   row_btn=btn('pos-machine-prices.html', ns + '.all', 'See all hardware', 'සියලු දෘඩාංග බලන්න', kind='outline'))
                   + hw_mini(['beldon-posm900', 'xp-q80b', 'beldon-bs1900d', 'budry-wp15t'], ns + '.m'), cls=cls, sid='pos-hardware')

def build_hardware():
    chips = (f'<button type="button" class="hw-chip is-on" data-hw-filter="all" aria-pressed="true"><span {T("it.hw.all", "All", "සියල්ල")}>All</span></button>'
             + ''.join(f'<button type="button" class="hw-chip" data-hw-filter="{c}" aria-pressed="false"><span {T("it.hw.c." + c, *n)}>{e(n[0])}</span></button>' for c, n in HW_CATS))
    sets = '<ul class="hw-sets">' + ''.join(
        f'<li class="hw-set">' + tx('h3', f'it.hw.set.{k}.n', *n, cls='hw-name font-sinhala-heading') + tx('p', f'it.hw.set.{k}.d', *d, cls='hw-what font-sinhala-body')
        + '<ul class="hw-set-items">' + ''.join(f'<li>{tx("span", f"it.hw.p.{i}.n", *HW_BY[i][2])}<span>{hw_lkr(HW_BY[i][3])}</span></li>' for i in ids) + '</ul>'
        + f'<div class="hw-buy"><strong class="hw-price">{hw_lkr(sum(HW_BY[i][3] for i in ids))}</strong>'
        + f'<button type="button" class="hw-add" data-hw-add="{",".join(ids)}"><span {T("it.hw.addSet", "Add this set", "මෙම කට්ටලය එක් කරන්න")}>Add this set</span></button></div></li>'
        for k, n, d, ids in HW_SETS) + '</ul>'
    listbox = ('<section id="hwList" class="hw-list" aria-labelledby="hwListTitle" hidden>'
               '<details class="hw-list-box"><summary class="hw-list-bar">'
               + tx('span', 'it.hw.list.t', 'Your list', 'ඔබේ ලැයිස්තුව', cls='hw-list-title font-sinhala-heading', extra='id="hwListTitle"')
               + '<span class="hw-list-count" id="hwCount">0</span><strong class="hw-list-total" id="hwTotal" aria-live="polite">LKR 0</strong></summary>'
               '<ul class="hw-list-items" id="hwItems"></ul>'
               + f'<button type="button" class="hw-clear" id="hwClear"><span {T("it.hw.list.clear", "Clear the list", "ලැයිස්තුව හිස් කරන්න")}>Clear the list</span></button></details>'
               + f'<a id="hwSend" class="grp-btn grp-btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer"><span {T("it.hw.list.send", "Send on WhatsApp", "WhatsApp හරහා යවන්න")}>Send on WhatsApp</span>{ARROW}</a></section>')
    main = (hero('it.hw.hero', ('POS HARDWARE', 'POS දෘඩාංග'), ('POS machines and prices in Sri Lanka', 'ශ්‍රී ලංකාවේ POS යන්ත්‍ර සහ මිල ගණන්'),
                 ('Touch terminals, bill printers, barcode scanners, label printers, scales and cash drawers. Pick what your counter needs and send us the list for a written quotation.',
                  'ස්පර්ශ ටර්මිනල්, බිල් මුද්‍රණ යන්ත්‍ර, බාර්කෝඩ් ස්කෑනර්, ලේබල් මුද්‍රණ යන්ත්‍ර, තරාදි සහ මුදල් ලාච්චු. ඔබේ කවුළුවට අවශ්‍ය දේ තෝරා ලිඛිත මිල ගණනක් සඳහා ලැයිස්තුව අපට එවන්න.'),
                 btn('#products', 'it.hw.hero.cta', 'See the products', 'නිෂ්පාදන බලන්න') + btn('#sets', 'it.hw.hero.cta2', 'Ready-made sets', 'සූදානම් කට්ටල', kind='ghost'))
        + section(head_block('it.hw.items', ('PRODUCTS', 'නිෂ්පාදන'), ('Hardware for your counter', 'ඔබේ කවුළුව සඳහා දෘඩාංග'), None)
                  + f'<div class="hw-chips" role="group" {aria("it.hw.filter", "Filter by type", "වර්ගය අනුව තෝරන්න")}>{chips}</div>'
                  + '<ul class="hw-grid">' + ''.join(hw_card(h) for h in HW) + '</ul>' + tx('p', 'it.hw.note', *HW_NOTE, cls='hw-note font-sinhala-body'), sid='products', reveal=False)
        + section(head_block('it.hw.sets', ('READY-MADE SETS', 'සූදානම් කට්ටල'), ('A whole counter in one go', 'එකවර සම්පූර්ණ කවුළුවක්'),
                             ('Each set is made of the products above. The software plan and setup are quoted separately.', 'සෑම කට්ටලයක්ම ඉහත නිෂ්පාදන වලින් සැදී ඇත. මෘදුකාංග සැලැස්ම සහ සැකසීම වෙනම මිල කරනු ලැබේ.'),
                             row_btn=btn('pos.html#pos-pricing', 'it.hw.plans', 'See software plans', 'මෘදුකාංග සැලසුම් බලන්න', kind='outline')) + sets, sid='sets')
        + faq_block('it.hw.faq', HW_FAQ, 'hwFaqHeading') + IT_CTA() + listbox)
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": "POS hardware", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Product", "name": h[2][0], "description": h[4][0], "url": f'{HW_URL}#{h[0]}',
         **({"image": f'{IT}/assets/images/hardware/{h[0]}.webp'} if os.path.exists(f'assets/images/hardware/{h[0]}.webp') else {}),
         "offers": {"@type": "Offer", "price": str(h[3]), "priceCurrency": "LKR", "url": f'{HW_URL}#{h[0]}', "seller": {"@type": "Organization", "name": "Citadel IT Solutions"}}}}
        for i, h in enumerate(HW)]}
    page('it/pos-machine-prices.html', 'it', 'pos-hardware',
         ('POS Machine, Bill Printer and Scanner Prices in Sri Lanka | Citadel', 'ශ්‍රී ලංකාවේ POS යන්ත්‍ර, බිල් මුද්‍රණ යන්ත්‍ර සහ ස්කෑනර් මිල | Citadel'),
         'POS machine prices in Sri Lanka from Citadel IT Solutions: touch terminals, 80 mm bill printers, barcode scanners, label printers, cash drawers, scales and bill rolls, in rupees.',
         main, ld=[IT_ORG, items, faq_ld(HW_FAQ), crumbs_ld([('Home', IT + '/'), ('Citadel POS', IT + '/pos'), ('POS hardware and prices', HW_URL)])],
         extra_css='\n  <link rel="stylesheet" href="css/industry.css" />\n  <link rel="stylesheet" href="css/shop.css" />', extra_js='\n  <script src="js/shop.js" defer></script>')
