# POS hardware shop: it/pos-machine-prices.html, and the hardware strips on the home and POS pages.
# Run by scripts/build-pages.py (exec'd into its globals, so T, tx, hero, section, page ... are in scope).
# To change a price, edit the number in HW below and run: bash scripts/build.sh
# Photos: assets/images/hardware/<id>.webp (square, white background, see scripts/prepare-hardware-images.py).
# A product without a photo file shows its line icon instead.

HW_URL = IT + '/pos-machine-prices'
HW_CATS = [
  ('terminals', ('Touch terminals', 'ස්පර්ශ ටර්මිනල්')),
  ('printers', ('Bill printers', 'බිල් මුද්‍රණ යන්ත්‍ර')),
  ('scanners', ('Barcode scanners', 'බාර්කෝඩ් ස්කෑනර්')),
  ('labels', ('Label printers', 'ලේබල් මුද්‍රණ යන්ත්‍ර')),
  ('drawers', ('Cash drawers', 'මුදල් ලාච්චු')),
  ('extras', ('Scales and paper', 'තරාදි සහ කඩදාසි')),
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
  ('touch-i5', 'terminals', ('Touch POS terminal, i5', 'ස්පර්ශ POS ටර්මිනලය, i5'), 145900,
   ('An all-in-one counter PC with a touch screen. Citadel POS comes installed.', 'ස්පර්ශ තිරයක් සහිත සියල්ල-එකක කවුළු පරිගණකයකි. Citadel POS ස්ථාපනය කර ලැබේ.'),
   [('15-inch class touch screen', 'අඟල් 15 පන්තියේ ස්පර්ශ තිරය'), ('Intel Core i5, 8 GB RAM', 'Intel Core i5, 8 GB RAM'), ('256 GB SSD, Windows', '256 GB SSD, Windows')]),
  ('touch-i5-dual', 'terminals', ('Touch POS terminal, i5, two screens', 'ස්පර්ශ POS ටර්මිනලය, i5, තිර දෙකක්'), 169900,
   ('The second screen shows customers their items and total as you bill.', 'ඔබ බිල් කරන විට දෙවන තිරය ගනුදෙනුකරුවන්ට භාණ්ඩ සහ එකතුව පෙන්වයි.'),
   [('Touch screen and customer screen', 'ස්පර්ශ තිරය සහ ගනුදෙනුකරු තිරය'), ('Intel Core i5, 8 GB RAM', 'Intel Core i5, 8 GB RAM'), ('256 GB SSD, Windows', '256 GB SSD, Windows')]),
  ('xp-q80b', 'printers', ('Xprinter XP-Q80B', 'Xprinter XP-Q80B'), 15290,
   ('The everyday 80 mm bill printer for most shops.', 'බොහෝ වෙළඳසැල් සඳහා දිනපතා භාවිත වන 80 mm බිල් මුද්‍රණ යන්ත්‍රය.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB and network', 'USB සහ ජාල'), ('Opens the cash drawer', 'මුදල් ලාච්චුව විවෘත කරයි')]),
  ('xp-e200l-wifi', 'printers', ('Xprinter XP-E200L Wi-Fi', 'Xprinter XP-E200L Wi-Fi'), 29690,
   ('For counters where a network cable is hard to run.', 'ජාල කේබලයක් ඇදීමට අපහසු කවුළු සඳහා.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB and Wi-Fi', 'USB සහ Wi-Fi'), ('Up to 230 mm a second', 'තත්පරයට 230 mm දක්වා')]),
  ('xp-a260m', 'printers', ('Xprinter XP-A260M kitchen printer', 'Xprinter XP-A260M මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රය'), 29690,
   ('Prints kitchen tickets and sounds an alarm when an order comes in.', 'මුළුතැන්ගෙයි ටිකට් මුද්‍රණය කර ඇණවුමක් පැමිණි විට නාදයක් නිකුත් කරයි.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB, network and serial', 'USB, ජාල සහ serial'), ('Order alarm', 'ඇණවුම් නාදය')]),
  ('bixolon-e302k', 'printers', ('Bixolon SRP-E302K', 'Bixolon SRP-E302K'), 38890,
   ('A stronger printer for counters that bill all day.', 'දවස පුරා බිල් කරන කවුළු සඳහා ශක්තිමත් මුද්‍රණ යන්ත්‍රයක්.'),
   [('80 mm thermal, auto cutter', '80 mm තාප, ස්වයංක්‍රීය කපනය'), ('USB', 'USB'), ('Up to 220 mm a second', 'තත්පරයට 220 mm දක්වා')]),
  ('xoa-6221', 'scanners', ('XOA XB-6221 handheld', 'XOA XB-6221 අතින් ගෙන යන'), 9690,
   ('A wired scanner that reads barcodes and QR codes.', 'බාර්කෝඩ් සහ QR කේත කියවන රැහැන් සහිත ස්කෑනරයක්.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('USB cable', 'USB කේබලය'), ('Handheld', 'අතින් ගෙන යන')]),
  ('xoa-6221bt', 'scanners', ('XOA XB-6221BT wireless', 'XOA XB-6221BT රැහැන් රහිත'), 14990,
   ('Carry it to heavy items or around the shelves.', 'බර භාණ්ඩ වෙත හෝ රාක්ක අතරට රැගෙන යන්න.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Wireless', 'රැහැන් රහිත'), ('Charging base', 'ආරෝපණ පාදම')]),
  ('xoa-8505', 'scanners', ('XOA XB-8505 desktop', 'XOA XB-8505 මේස මත'), 14990,
   ('Stands on the counter, so both hands stay free.', 'කවුළුව මත සිටින නිසා දෑත් දෙකම නිදහස්ය.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Reads from any side', 'ඕනෑම පැත්තකින් කියවයි'), ('Hands-free', 'අත් නොයොදා')]),
  ('zebra-ds9308', 'scanners', ('Zebra DS9308', 'Zebra DS9308'), 42990,
   ('A compact presentation scanner for busy supermarket tills.', 'කාර්යබහුල සුපිරි වෙළඳසැල් කවුළු සඳහා කුඩා මේස ස්කෑනරයක්.'),
   [('1D and 2D codes', '1D සහ 2D කේත'), ('Hands-free', 'අත් නොයොදා'), ('Zebra brand', 'Zebra වෙළඳ නාමය')]),
  ('xp-t361', 'labels', ('Xprinter T361', 'Xprinter T361'), 24890,
   ('Prints price and barcode labels, with or without a ribbon.', 'රිබනයක් සමඟ හෝ රහිතව මිල සහ බාර්කෝඩ් ලේබල් මුද්‍රණය කරයි.'),
   [('Labels up to about 104 mm wide', 'පළල 104 mm පමණ දක්වා ලේබල්'), ('Thermal transfer and direct thermal', 'තාප හුවමාරු සහ සෘජු තාප'), ('USB', 'USB')]),
  ('xp-365b', 'labels', ('Xprinter XP-365B, labels and bills', 'Xprinter XP-365B, ලේබල් සහ බිල්'), 28590,
   ('One small printer that does both labels and receipts.', 'ලේබල් සහ රිසිට්පත් දෙකම කරන එක් කුඩා මුද්‍රණ යන්ත්‍රයක්.'),
   [('Labels and receipts', 'ලේබල් සහ රිසිට්පත්'), ('203 dpi thermal', '203 dpi තාප'), ('USB', 'USB')]),
  ('xp-420b', 'labels', ('Xprinter XP-420B', 'Xprinter XP-420B'), 34990,
   ('For wider labels, such as delivery and carton labels.', 'බෙදාහැරීමේ සහ පෙට්ටි ලේබල් වැනි පළල් ලේබල් සඳහා.'),
   [('4-inch class labels', 'අඟල් 4 පන්තියේ ලේබල්'), ('Direct thermal, no ribbon', 'සෘජු තාප, රිබනයක් නැත'), ('USB', 'USB')]),
  ('drawer-5-8', 'drawers', ('Cash drawer, 5 notes and 8 coins', 'මුදල් ලාච්චුව, නෝට්ටු 5 සහ කාසි 8'), 14890,
   ('Opens by itself when a cash bill is printed.', 'මුදල් බිල්පතක් මුද්‍රණය වන විට ඉබේම විවෘත වේ.'),
   [('Steel body with a key lock', 'යතුරු අගුලක් සහිත වානේ බඳ'), ('5 note and 8 coin trays', 'නෝට්ටු කොටු 5 සහ කාසි කොටු 8'), ('Connects to the bill printer', 'බිල් මුද්‍රණ යන්ත්‍රයට සම්බන්ධ වේ')]),
  ('budry-wp15t', 'extras', ('Budry BES-WP15T scale', 'Budry BES-WP15T තරාදිය'), 42990,
   ('A price-computing scale for rice, vegetables and fresh food.', 'සහල්, එළවළු සහ නැවුම් ආහාර සඳහා මිල ගණනය කරන තරාදියක්.'),
   [('Weighs up to 15 kg', '15 kg දක්වා කිරයි'), ('Display on a pole for customers', 'ගනුදෙනුකරුවන් සඳහා කණුවක තිරය'), ('Runs on mains or battery', 'විදුලියෙන් හෝ බැටරියෙන් ක්‍රියා කරයි')]),
  ('paper-80', 'extras', ('Bill paper roll, 80 x 80 mm', 'බිල් කඩදාසි රෝලය, 80 x 80 mm'), 330,
   ('Thermal paper that fits every 80 mm printer on this page.', 'මෙම පිටුවේ සෑම 80 mm මුද්‍රණ යන්ත්‍රයකටම ගැළපෙන තාප කඩදාසි.'),
   [('80 mm wide', 'පළල 80 mm'), ('80 mm across', 'විෂ්කම්භය 80 mm'), ('Price for one roll', 'එක් රෝලයක මිල')]),
]
HW_BY = {h[0]: h for h in HW}
HW_SETS = [  # key, name, who it is for, product ids
  ('starter', ('Starter counter', 'ආරම්භක කවුළුව'), ('For a shop that already has a Windows PC.', 'දැනටමත් Windows පරිගණකයක් ඇති වෙළඳසැලකට.'), ['xp-q80b', 'xoa-6221', 'drawer-5-8']),
  ('full', ('Complete shop counter', 'සම්පූර්ණ වෙළඳසැල් කවුළුව'), ('Everything for a new till in a shop or mini market.', 'වෙළඳසැලක හෝ කුඩා සුපිරි වෙළඳසැලක නව ටිල් එකකට අවශ්‍ය සියල්ල.'), ['touch-i5', 'xp-q80b', 'xoa-8505', 'drawer-5-8']),
  ('food', ('Restaurant counter', 'අවන්හල් කවුළුව'), ('A counter with a customer screen, and a printer in the kitchen.', 'ගනුදෙනුකරු තිරයක් සහිත කවුළුවක් සහ මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයක්.'), ['touch-i5-dual', 'xp-q80b', 'xp-a260m', 'drawer-5-8']),
]
HW_NOTE = ('Prices are in Sri Lankan rupees and can change with stock and the exchange rate. We confirm the final price, stock and warranty in writing before you pay.',
           'මිල ගණන් ශ්‍රී ලංකා රුපියල් වලිනි. තොග සහ විනිමය අනුපාතය අනුව වෙනස් විය හැක. ඔබ ගෙවීමට පෙර අවසාන මිල, තොග සහ වගකීම අපි ලිඛිතව තහවුරු කරන්නෙමු.')
HW_FAQ = [
  (('How much does a POS machine cost in Sri Lanka?', 'ශ්‍රී ලංකාවේ POS යන්ත්‍රයක මිල කීයද?'),
   (f'At Citadel, a touch POS terminal is LKR {HW_BY["touch-i5"][3]:,}. If you already have a Windows PC, a bill printer, barcode scanner and cash drawer together come to LKR {sum(HW_BY[i][3] for i in HW_SETS[0][3]):,}. The Citadel POS software is a separate monthly plan.',
    f'Citadel හි ස්පර්ශ POS ටර්මිනලයක් LKR {HW_BY["touch-i5"][3]:,} කි. ඔබට දැනටමත් Windows පරිගණකයක් තිබේ නම්, බිල් මුද්‍රණ යන්ත්‍රයක්, බාර්කෝඩ් ස්කෑනරයක් සහ මුදල් ලාච්චුවක් එකතුව LKR {sum(HW_BY[i][3] for i in HW_SETS[0][3]):,} කි. Citadel POS මෘදුකාංගය වෙනම මාසික සැලැස්මකි.')),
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
        return f'<div class="hw-photo is-icon" aria-hidden="true">{HW_ICONS[cat]}</div>'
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
                   ('Touch terminals, bill printers, scanners and cash drawers that work with Citadel POS, set up by our team.',
                    'Citadel POS සමඟ ක්‍රියා කරන ස්පර්ශ ටර්මිනල්, බිල් මුද්‍රණ යන්ත්‍ර, ස්කෑනර් සහ මුදල් ලාච්චු, අපගේ කණ්ඩායම විසින් සකසා දෙනු ලැබේ.'),
                   row_btn=btn('pos-machine-prices.html', ns + '.all', 'See all hardware', 'සියලු දෘඩාංග බලන්න', kind='outline'))
                   + hw_mini(['touch-i5', 'xp-q80b', 'xoa-8505', 'drawer-5-8'], ns + '.m'), cls=cls, sid='pos-hardware')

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
                 ('Touch terminals, bill printers, barcode scanners, label printers and cash drawers. Pick what your counter needs and send us the list for a written quotation.',
                  'ස්පර්ශ ටර්මිනල්, බිල් මුද්‍රණ යන්ත්‍ර, බාර්කෝඩ් ස්කෑනර්, ලේබල් මුද්‍රණ යන්ත්‍ර සහ මුදල් ලාච්චු. ඔබේ කවුළුවට අවශ්‍ය දේ තෝරා ලිඛිත මිල ගණනක් සඳහා ලැයිස්තුව අපට එවන්න.'),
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
