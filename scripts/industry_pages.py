# Citadel POS industry pages and the POS page FAQ.
# Run by scripts/build-pages.py (exec'd into its globals, so T, tx, hero, section, page ... are in scope).
# Every claim here comes from what the till does today (pos.citadeltriad/pos-app/README.md).
# Keep each page mostly its own: its modules, its day, its FAQs. Similar pages for similar searches
# count as doorway pages in Google's spam policies.

WA = 'https://wa.me/94762441238?text='
PLAN_FROM = ('Plans start at LKR 2,500 a month for one shop with one till (indicative). Hardware and one-time setup are quoted separately.',
             'සැලසුම් එක් ටිල් එකක් සහිත එක් වෙළඳසැලක් සඳහා මසකට LKR 2,500 සිට ආරම්භ වේ (දළ මිලකි). දෘඩාංග සහ එක් වරක් සැකසීම වෙනම මිල කරනු ලැබේ.')

def wa_link(text):
    from urllib.parse import quote
    return WA + quote(text)

def wa_btn(key, text, label=('Ask for a demo on WhatsApp', 'WhatsApp හරහා ප්‍රදර්ශනයක් ඉල්ලන්න')):
    return (f'<a href="{wa_link(text)}" class="grp-btn grp-btn-primary" target="_blank" rel="noopener noreferrer">'
            f'<span {T(key, *label)}>{e(label[0])}</span>{ARROW}</a>')

def faq_block(key, items, hid):
    return ('<section id="faq" class="grp-section ind-faq" data-reveal="up" aria-labelledby="' + hid + '">'
            + '<div class="grp-head">' + tx('span', key + '.kicker', 'QUESTIONS', 'ප්‍රශ්න', cls='grp-kicker font-sinhala-heading')
            + tx('h2', key + '.title', 'Frequently asked questions', 'නිතර අසන ප්‍රශ්න', cls='grp-title font-sinhala-heading', extra=f'id="{hid}"')
            + '</div><div class="ind-faq-list">'
            + ''.join('<details class="ind-faq-item"><summary class="ind-faq-q font-sinhala-heading">'
                      + f'<span {T(f"{key}.{i}.q", *q)}>{e(q[0])}</span><span class="ind-faq-icon" aria-hidden="true"></span></summary>'
                      + f'<p class="ind-faq-a font-sinhala-body" {T(f"{key}.{i}.a", *a)}>{e(a[0])}</p></details>'
                      for i, (q, a) in enumerate(items))
            + '</div></section>')

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": a[0]}} for q, a in items]}

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)]}

def pos_app_ld(audience=None, url=None):
    d = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Citadel POS",
         "applicationCategory": "BusinessApplication", "operatingSystem": "Windows",
         "url": url or IT + "/pos", "publisher": {"@type": "Organization", "name": "Citadel IT Solutions", "url": IT + "/"},
         "inLanguage": ["en", "si", "ta"],
         "offers": {"@type": "Offer", "price": "2500", "priceCurrency": "LKR", "description": "Starter plan, per month, indicative"}}
    if audience:
        d["audience"] = {"@type": "BusinessAudience", "audienceType": audience}
    return d

# ------------------------------------------------------------------ POS page FAQ
POS_FAQ = [
  (('How much does Citadel POS cost in Sri Lanka?', 'ශ්‍රී ලංකාවේ Citadel POS සඳහා කොපමණ වැය වේද?'),
   ('The Starter plan is LKR 2,500 a month for one shop with one till, Business is LKR 5,500 for up to 3 tills and Enterprise is LKR 12,000 for up to 5 outlets. These prices are indicative. Paying yearly gives two months free. Hardware and setup are quoted separately.',
    'Starter සැලැස්ම එක් ටිල් එකක් සහිත එක් වෙළඳසැලකට මසකට LKR 2,500 කි. Business ටිල් 3ක් දක්වා LKR 5,500 කි. Enterprise ශාඛා 5ක් දක්වා LKR 12,000 කි. මේවා දළ මිල ගණන් වේ. වාර්ෂිකව ගෙවූ විට මාස දෙකක් නොමිලේ. දෘඩාංග සහ සැකසීම වෙනම මිල කරනු ලැබේ.')),
  (('Does Citadel POS work without internet?', 'අන්තර්ජාලය නැතිව Citadel POS ක්‍රියා කරයිද?'),
   ('Yes. The till keeps billing, printing and taking stock off when the internet is down. With the cloud dashboard, it sends the sales to the cloud once the connection is back.',
    'ඔව්. අන්තර්ජාලය නැති විටත් ටිල් එක බිල් කිරීම, මුද්‍රණය සහ තොග අඩු කිරීම දිගටම කරයි. වලාකුළු උපකරණ පුවරුව සමඟ, සම්බන්ධතාවය නැවත ලැබුණු පසු විකුණුම් වලාකුළට යවයි.')),
  (('What hardware do I need?', 'මට අවශ්‍ය දෘඩාංග මොනවාද?'),
   ('A Windows PC, a receipt printer (80 mm or 58 mm, any brand Windows can see) and a barcode scanner. A cash drawer, weighing scale, kitchen printer or label printer can be added for the trades that need them.',
    'Windows පරිගණකයක්, රිසිට්පත් මුද්‍රණ යන්ත්‍රයක් (80 mm හෝ 58 mm, Windows හඳුනාගන්නා ඕනෑම වර්ගයක්) සහ බාර්කෝඩ් ස්කෑනරයක්. අවශ්‍ය ව්‍යාපාර සඳහා මුදල් ලාච්චුවක්, කිරුම් තරාදියක්, මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයක් හෝ ලේබල් මුද්‍රණ යන්ත්‍රයක් එක් කළ හැක.')),
  (('Is the POS in Sinhala and Tamil?', 'POS එක සිංහල සහ දෙමළ භාෂාවෙන් තිබේද?'),
   ('Yes. The till screens work in English, Sinhala and Tamil, and item names can be typed in any of them.',
    'ඔව්. ටිල් තිර ඉංග්‍රීසි, සිංහල සහ දෙමළ භාෂාවලින් ක්‍රියා කරන අතර භාණ්ඩ නම් ඕනෑම භාෂාවකින් ටයිප් කළ හැක.')),
  (('Can I take card and LankaQR payments?', 'කාඩ්පත් සහ LankaQR ගෙවීම් ලබා ගත හැකිද?'),
   ('Yes. A bill can be paid in cash, by card, by LankaQR or bank transfer, or split between them.',
    'ඔව්. බිල්පතක් මුදල්, කාඩ්පත, LankaQR හෝ බැංකු මාරුව මගින් හෝ ඒවා අතර බෙදා ගෙවිය හැක.')),
  (('Can it print tax invoices?', 'බදු ඉන්වොයිස් මුද්‍රණය කළ හැකිද?'),
   ('Yes. The till can give a tax invoice for a bill as an A4 PDF, and lists every tax invoice given for any dates.',
    'ඔව්. ටිල් එකට බිල්පතක් සඳහා A4 PDF ලෙස බදු ඉන්වොයිසියක් ලබා දිය හැකි අතර, ඕනෑම දින පරාසයක දුන් සියලු බදු ඉන්වොයිස් ලැයිස්තුගත කරයි.')),
  (('What happens if the shop PC breaks?', 'වෙළඳසැලේ පරිගණකය කැඩුණොත් කුමක් වේද?'),
   ('With the cloud dashboard, install Citadel POS on the new PC and choose Restore this till. Bills, items with their stock, customers, staff and settings come back from the cloud.',
    'වලාකුළු උපකරණ පුවරුව සමඟ, නව පරිගණකයේ Citadel POS ස්ථාපනය කර Restore this till තෝරන්න. බිල්පත්, තොග සහිත භාණ්ඩ, ගනුදෙනුකරුවන්, කාර්ය මණ්ඩලය සහ සැකසුම් වලාකුළෙන් නැවත ලැබේ.')),
  (('Can I see my sales on my phone?', 'මගේ විකුණුම් දුරකථනයෙන් බැලිය හැකිද?'),
   ('Yes. The owner dashboard at my.citadeltriad.com shows sales, stock and customer balances. You connect your phone by scanning a QR code on the till.',
    'ඔව්. my.citadeltriad.com හි හිමිකරු උපකරණ පුවරුව විකුණුම්, තොග සහ ගනුදෙනුකරු ශේෂ පෙන්වයි. ටිල් එකේ QR කේතයක් ස්කෑන් කර ඔබේ දුරකථනය සම්බන්ධ කරයි.')),
  (('Which businesses is Citadel POS for?', 'Citadel POS කුමන ව්‍යාපාර සඳහාද?'),
   ('Supermarkets, grocery shops, vegetable, meat and fish shops, hardware shops, bookshops, wholesalers, clothing and shoe shops, cafes, restaurants, bakeries, wine stores, pharmacies, salons, and phone and electronics shops. Our team switches on the modules your trade needs.',
    'සුපිරි වෙළඳසැල්, සිල්ලර කඩ, එළවළු, මස් සහ මාළු කඩ, හාඩ්වෙයාර් වෙළඳසැල්, පොත් හල්, තොග වෙළෙන්දන්, ඇඳුම් සහ පාවහන් වෙළඳසැල්, කැෆේ, අවන්හල්, බේකරි, වයින් ස්ටෝර්ස්, ෆාමසි, සැලෝන් සහ දුරකථන සහ ඉලෙක්ට්‍රොනික වෙළඳසැල් සඳහා. ඔබේ ව්‍යාපාරයට අවශ්‍ය මොඩියුල අපගේ කණ්ඩායම සක්‍රිය කරයි.')),
]

def pos_faq_html():
    return faq_block('it.posfaq', POS_FAQ, 'posFaqHeading')

# ------------------------------------------------------------------ industry pages
# slug, icon, audience, name, card line, title, h1, answer, whatsapp text, features, day, hardware, faq, related
IND = [
 dict(slug='pos-supermarket', icon='cart', audience='Supermarkets and mini-marts',
  name=('Supermarkets', 'සුපිරි වෙළඳසැල්'),
  card=('Sell by weight, scale labels, packs, offers and several tills on one item list.', 'බරින් විකිණීම, තරාදි ලේබල්, ඇසුරුම්, දීමනා සහ එකම භාණ්ඩ ලැයිස්තුවක ටිල් කිහිපයක්.'),
  title=('POS System for Supermarkets in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ සුපිරි වෙළඳසැල් සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for supermarkets and mini-marts in Sri Lanka: sell by weight, scale barcode labels, packs, offers, loyalty, several tills and supplier orders.',
  h1=('POS system for supermarkets', 'සුපිරි වෙළඳසැල් සඳහා POS පද්ධතිය'),
  lead=('Citadel POS runs the checkouts of a Sri Lankan supermarket or mini-mart. It sells loose goods by weight, reads scale labels, sells single items and packs, runs offers and loyalty, and keeps several tills on one item list, even when the internet is down.',
        'Citadel POS ශ්‍රී ලාංකේය සුපිරි වෙළඳසැලක හෝ කුඩා වෙළඳසැලක ගෙවීම් කවුළු ක්‍රියාත්මක කරයි. එය ලිහිල් භාණ්ඩ බරින් විකුණයි, තරාදි ලේබල් කියවයි, තනි භාණ්ඩ සහ ඇසුරුම් විකුණයි, දීමනා සහ ලෝයල්ටි ක්‍රියාත්මක කරයි, අන්තර්ජාලය නැති විටත් ටිල් කිහිපයක් එකම භාණ්ඩ ලැයිස්තුවක තබයි.'),
  wa='Hi, I run a supermarket and would like a Citadel POS demo.',
  features=[
   (('Sell by weight', 'බරින් විකිණීම'), ('Vegetables, rice and dhal are priced per kg. Type the weight or tap 250 g, 500 g or 1 kg, and the line reads 0.750 kg × Rs. 400.00/kg.', 'එළවළු, සහල් සහ පරිප්පු කිලෝවකට මිල කෙරේ. බර ටයිප් කරන්න හෝ 250 g, 500 g, 1 kg ඔබන්න. පේළිය 0.750 kg × Rs. 400.00/kg ලෙස පෙන්වයි.')),
   (('Scale barcode labels', 'තරාදි බාර්කෝඩ් ලේබල්'), ('Labels printed by the weighing scale add the item and its weight with one scan.', 'කිරුම් තරාදිය මුද්‍රණය කරන ලේබල් එක් ස්කෑන් කිරීමකින් භාණ්ඩය සහ එහි බර එක් කරයි.')),
   (('Singles and packs', 'තනි භාණ්ඩ සහ ඇසුරුම්'), ('Sell one soap or a pack of four, each with its own price and barcode. Stock is kept in singles.', 'එක් සබන් කැටයක් හෝ හතරේ ඇසුරුමක් විකුණන්න, එක් එක්කට තමන්ගේම මිලක් සහ බාර්කෝඩ් ඇත. තොග තනි ඒකක ලෙස තබයි.')),
   (('Offers and loyalty', 'දීමනා සහ ලෝයල්ටි'), ('Set offers that the till applies by itself, and give regular customers loyalty points.', 'ටිල් එක ස්වයංක්‍රීයව යොදන දීමනා සකසා, නිත්‍ය ගනුදෙනුකරුවන්ට ලෝයල්ටි ලකුණු දෙන්න.')),
   (('Reorders and supplier orders', 'නැවත ඇණවුම් සහ සැපයුම්කරු ඇණවුම්'), ('A reorder list shows what is running low, and purchase orders go to your suppliers.', 'අඩු වන දේ නැවත ඇණවුම් ලැයිස්තුවක් පෙන්වන අතර මිලදී ගැනීමේ ඇණවුම් ඔබේ සැපයුම්කරුවන්ට යයි.')),
  ],
  day=[
   (('Opening', 'විවෘත කිරීම'), ('Each cashier signs in with a PIN and opens the day with the float in the drawer.', 'සෑම මුදල් අයකැමියෙක්ම PIN එකකින් ඇතුළු වී ලාච්චුවේ මුදල් සමඟ දිනය විවෘත කරයි.')),
   (('The evening rush', 'සවස කාර්යබහුල වේලාව'), ('Scanning, weighing and offers on every till at once, with held bills for customers who forgot something.', 'සෑම ටිල් එකකම එකවර ස්කෑන් කිරීම, කිරීම සහ දීමනා. යමක් අමතක වූ ගනුදෙනුකරුවන් සඳහා බිල්පත් රඳවා තැබිය හැක.')),
   (('Stock', 'තොග'), ('Staff count shelves with their phones, and deliveries are received by the pack.', 'කාර්ය මණ්ඩලය තම දුරකථනවලින් රාක්ක ගණන් කරන අතර බෙදාහැරීම් ඇසුරුම් ලෙස භාර ගනී.')),
   (('Closing', 'වසා දැමීම'), ('The Z report shows cash, card and refunds for each till, and the owner sees the day on the phone.', 'Z වාර්තාව එක් එක් ටිල් එකේ මුදල්, කාඩ්පත් සහ ආපසු ගෙවීම් පෙන්වන අතර හිමිකරු දුරකථනයෙන් දිනය බලයි.')),
  ],
  hardware=[
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('Plugs in and works like a keyboard, with no setup.', 'සවි කළ විට යතුරුපුවරුවක් මෙන් ක්‍රියා කරයි, සැකසීමක් අවශ්‍ය නැත.')),
   (('Label-printing weighing scale', 'ලේබල් මුද්‍රණය කරන කිරුම් තරාදිය'), ('For the vegetable and meat counters.', 'එළවළු සහ මස් කවුළු සඳහා.')),
   (('Customer display', 'ගනුදෙනුකරු සංදර්ශකය'), ('A second screen that shows the customer each item and the total.', 'ගනුදෙනුකරුට එක් එක් භාණ්ඩය සහ එකතුව පෙන්වන දෙවන තිරයක්.')),
  ],
  faq=[
   (('Can several tills share one item list?', 'ටිල් කිහිපයකට එකම භාණ්ඩ ලැයිස්තුවක් බෙදා ගත හැකිද?'), ('Yes. Tills in one branch share the item list and one stock count, so a price changed once is right on every till.', 'ඔව්. එක් ශාඛාවක ටිල් එකම භාණ්ඩ ලැයිස්තුව සහ එක් තොග ගණනක් බෙදා ගනී, එබැවින් එක් වරක් වෙනස් කළ මිල සෑම ටිල් එකකම නිවැරදිය.')),
   (('Does it work with my weighing scale?', 'එය මගේ කිරුම් තරාදිය සමඟ ක්‍රියා කරයිද?'), ('It reads the barcode labels a label-printing scale prints. Ask us about your scale model and we will check it before you buy anything.', 'ලේබල් මුද්‍රණය කරන තරාදියක් මුද්‍රණය කරන බාර්කෝඩ් ලේබල් එය කියවයි. ඔබේ තරාදි මාදිලිය ගැන අපෙන් අසන්න, ඔබ කිසිවක් මිලදී ගැනීමට පෙර අපි එය පරීක්ෂා කරමු.')),
   (('Can I run offers like buy two, get one?', 'දෙකක් ගත් විට එකක් වැනි දීමනා ක්‍රියාත්මක කළ හැකිද?'), ('Yes. Offers are set once in the Offers screen and the till applies them on every bill.', 'ඔව්. දීමනා Offers තිරයේ එක් වරක් සකසන අතර ටිල් එක ඒවා සෑම බිල්පතකම යොදයි.')),
   (('How do we count stock in a big shop?', 'විශාල වෙළඳසැලක තොග ගණන් කරන්නේ කෙසේද?'), ('Start a count on the till and staff join with their phones by scanning a QR code. Two people counting one item on different shelves add up.', 'ටිල් එකේ ගණන් කිරීමක් ආරම්භ කරන්න, කාර්ය මණ්ඩලය QR කේතයක් ස්කෑන් කර තම දුරකථන සමඟ එකතු වේ. විවිධ රාක්කවල එකම භාණ්ඩය ගණන් කරන දෙදෙනෙකුගේ ගණන් එකතු වේ.')),
   (('Can it handle more than one branch?', 'ශාඛා එකකට වඩා හැසිරවිය හැකිද?'), ('Yes. Goods can be sent between branches, and the owner dashboard shows sales and stock branch by branch.', 'ඔව්. ශාඛා අතර භාණ්ඩ යැවිය හැකි අතර හිමිකරු උපකරණ පුවරුව ශාඛාවෙන් ශාඛාවට විකුණුම් සහ තොග පෙන්වයි.')),
  ],
  related=['pos-grocery-shop', 'pos-pharmacy', 'pos-hardware-shop']),

 dict(slug='pos-grocery-shop', icon='shop', audience='Grocery and retail shops',
  name=('Grocery shops', 'සිල්ලර කඩ'),
  card=('Customer credit with limits, sell by weight, SMS receipts and a phone as stock scanner.', 'සීමා සහිත ගනුදෙනුකරු ණය, බරින් විකිණීම, SMS රිසිට්පත් සහ තොග ස්කෑනරයක් ලෙස දුරකථනය.'),
  title=('POS System for Grocery Shops in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ සිල්ලර කඩ සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for grocery and retail shops in Sri Lanka: customer credit accounts with limits, sell by weight, LankaQR, SMS receipts and simple stock.',
  h1=('POS system for grocery shops', 'සිල්ලර කඩ සඳහා POS පද්ධතිය'),
  lead=('Citadel POS replaces the credit book and the calculator in a neighbourhood grocery shop. It keeps each customer\'s account with a limit, sells loose goods by weight, takes cash, card and LankaQR, and shows what is running low. One till is enough to start.',
        'Citadel POS ගමේ සිල්ලර කඩයක ණය පොත සහ ගණක යන්ත්‍රය වෙනුවට පැමිණේ. එය සෑම ගනුදෙනුකරුවෙකුගේම ගිණුම සීමාවක් සමඟ තබයි, ලිහිල් භාණ්ඩ බරින් විකුණයි, මුදල්, කාඩ්පත් සහ LankaQR භාර ගනී, අඩු වන දේ පෙන්වයි. ආරම්භ කිරීමට එක් ටිල් එකක් ප්‍රමාණවත්ය.'),
  wa='Hi, I run a grocery shop and would like a Citadel POS demo.',
  features=[
   (('Credit accounts', 'ණය ගිණුම්'), ('Put part of a bill on a customer\'s account, with a limit for each customer. Going over it needs the owner\'s PIN.', 'බිල්පතක කොටසක් ගනුදෙනුකරුගේ ගිණුමට දමන්න, එක් එක් ගනුදෙනුකරුට සීමාවක් සමඟ. එය ඉක්මවීමට හිමිකරුගේ PIN අවශ්‍යය.')),
   (('Who owes what', 'කවුද කීයක් ණයද'), ('One list shows every balance and each customer\'s statement. Payments print a slip.', 'එක් ලැයිස්තුවක් සියලු ශේෂ සහ එක් එක් ගනුදෙනුකරුගේ ප්‍රකාශය පෙන්වයි. ගෙවීම් සඳහා ස්ලිප් එකක් මුද්‍රණය වේ.')),
   (('Sell by weight', 'බරින් විකිණීම'), ('Sugar, rice and onions sold by the kg, with quick buttons for common weights.', 'සීනි, සහල් සහ ලූනු කිලෝ අනුව විකුණයි, සුලභ බර සඳහා ඉක්මන් බොත්තම් සමඟ.')),
   (('SMS receipts', 'SMS රිසිට්පත්'), ('Send the bill to the customer by SMS when the paper roll runs out or they ask for it.', 'කඩදාසි රෝලය අවසන් වූ විට හෝ ගනුදෙනුකරු ඉල්ලූ විට බිල්පත SMS මගින් යවන්න.')),
  ],
  day=[
   (('Morning', 'උදෑසන'), ('Bread and milk deliveries go in with Receive stock, with the price paid.', 'පාන් සහ කිරි බෙදාහැරීම් ගෙවූ මිල සමඟ Receive stock හරහා ඇතුළත් වේ.')),
   (('Through the day', 'දවස පුරා'), ('Regular customers buy on account. The till stops at their limit unless you approve.', 'නිත්‍ය ගනුදෙනුකරුවන් ගිණුමට මිලදී ගනී. ඔබ අනුමත නොකළහොත් ටිල් එක ඔවුන්ගේ සීමාවේ නවතී.')),
   (('Payday', 'වැටුප් දිනය'), ('Customers settle their accounts and get a printed slip with the new balance.', 'ගනුදෙනුකරුවන් ගිණුම් පියවා නව ශේෂය සහිත මුද්‍රිත ස්ලිප් එකක් ලබා ගනී.')),
   (('Closing', 'වසා දැමීම'), ('The day close counts cash, card and money put on account, so the drawer adds up.', 'දිනය වසා දැමීම මුදල්, කාඩ්පත් සහ ගිණුමට දැමූ මුදල් ගණන් කරයි, එබැවින් ලාච්චුව ගැළපේ.')),
  ],
  hardware=[
   (('One PC and a receipt printer', 'එක් පරිගණකයක් සහ රිසිට්පත් මුද්‍රණ යන්ත්‍රයක්'), ('An 80 mm or 58 mm printer of any brand that Windows can see.', 'Windows හඳුනාගන්නා ඕනෑම වර්ගයක 80 mm හෝ 58 mm මුද්‍රණ යන්ත්‍රයක්.')),
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('For packed goods. Loose goods are tapped or searched by name.', 'ඇසුරුම් කළ භාණ්ඩ සඳහා. ලිහිල් භාණ්ඩ නමින් සොයා හෝ ඔබා ගනී.')),
   (('Your phone', 'ඔබේ දුරකථනය'), ('To count stock and to see the day\'s sales from home.', 'තොග ගණන් කිරීමට සහ නිවසේ සිට දිනයේ විකුණුම් බැලීමට.')),
  ],
  faq=[
   (('Can I give credit to regular customers?', 'නිත්‍ය ගනුදෙනුකරුවන්ට ණය දිය හැකිද?'), ('Yes. Each customer has an account and a credit limit. A cashier can add customers but cannot raise a limit.', 'ඔව්. සෑම ගනුදෙනුකරුවෙකුටම ගිණුමක් සහ ණය සීමාවක් ඇත. මුදල් අයකැමියෙකුට ගනුදෙනුකරුවන් එක් කළ හැකි නමුත් සීමාවක් වැඩි කළ නොහැක.')),
   (('Do I need internet?', 'මට අන්තර්ජාලය අවශ්‍යද?'), ('No. Billing works offline. Internet is only needed for SMS receipts and to see sales on your phone.', 'නැත. බිල් කිරීම නොබැඳිව ක්‍රියා කරයි. SMS රිසිට්පත් සහ දුරකථනයෙන් විකුණුම් බැලීමට පමණක් අන්තර්ජාලය අවශ්‍යය.')),
   (('Can customers pay with LankaQR?', 'ගනුදෙනුකරුවන්ට LankaQR මගින් ගෙවිය හැකිද?'), ('Yes. LankaQR and bank transfers are a payment type on the till, next to cash and card.', 'ඔව්. LankaQR සහ බැංකු මාරු මුදල් සහ කාඩ්පත් අසල ටිල් එකේ ගෙවීම් වර්ගයකි.')),
   (('Is it hard for my staff to learn?', 'මගේ කාර්ය මණ්ඩලයට ඉගෙන ගැනීම අපහසුද?'), ('The screens are in Sinhala, Tamil or English, and we train your staff before you start.', 'තිර සිංහල, දෙමළ හෝ ඉංග්‍රීසියෙන් ඇති අතර ඔබ ආරම්භ කිරීමට පෙර අපි ඔබේ කාර්ය මණ්ඩලය පුහුණු කරමු.')),
   (('How much does it cost for a small shop?', 'කුඩා කඩයකට කොපමණ වැය වේද?'), ('The Starter plan for one shop with one till is LKR 2,500 a month (indicative). Hardware is quoted separately.', 'එක් ටිල් එකක් සහිත එක් කඩයක් සඳහා Starter සැලැස්ම මසකට LKR 2,500 කි (දළ මිලකි). දෘඩාංග වෙනම මිල කෙරේ.')),
  ],
  related=['pos-supermarket', 'pos-hardware-shop', 'pos-pharmacy']),

 dict(slug='pos-clothing-store', icon='shop', audience='Clothing stores and boutiques',
  name=('Clothing stores', 'ඇඳුම් වෙළඳසැල්'),
  card=('Size and colour grid, barcode labels, laybys, gift vouchers and exchanges.', 'ප්‍රමාණ සහ වර්ණ ජාලකය, බාර්කෝඩ් ලේබල්, ලේබයි, තෑගි වවුචර් සහ හුවමාරු.'),
  title=('POS System for Clothing Stores in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ ඇඳුම් වෙළඳසැල් සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for clothing stores and boutiques in Sri Lanka: size and colour grid, barcode labels, laybys, gift vouchers, exchanges to store credit and branch transfers.',
  h1=('POS system for clothing stores', 'ඇඳුම් වෙළඳසැල් සඳහා POS පද්ධතිය'),
  lead=('Citadel POS keeps every size in every colour of a Sri Lankan clothing store or boutique as its own stock line. It prints barcode labels, takes laybys and gift vouchers, turns exchanges into store credit and moves stock between branches.',
        'Citadel POS ශ්‍රී ලාංකේය ඇඳුම් වෙළඳසැලක හෝ බුටීක් එකක සෑම වර්ණයකම සෑම ප්‍රමාණයක්ම වෙනම තොග පේළියක් ලෙස තබයි. එය බාර්කෝඩ් ලේබල් මුද්‍රණය කරයි, ලේබයි සහ තෑගි වවුචර් භාර ගනී, හුවමාරු වෙළඳසැල් ණයට හරවයි, ශාඛා අතර තොග ගෙන යයි.'),
  wa='Hi, I run a clothing store and would like a Citadel POS demo.',
  features=[
   (('Size and colour grid', 'ප්‍රමාණ සහ වර්ණ ජාලකය'), ('Type the sizes and colours once and every combination becomes its own item, like Linen shirt - M Navy, with its own stock.', 'ප්‍රමාණ සහ වර්ණ එක් වරක් ටයිප් කරන්න, සෑම සංයෝජනයක්ම Linen shirt - M Navy වැනි, තමන්ගේම තොග සහිත වෙනම භාණ්ඩයක් වේ.')),
   (('Price by size', 'ප්‍රමාණය අනුව මිල'), ('Larger sizes can sell for more. Change a size\'s price for all colours at once.', 'විශාල ප්‍රමාණ වැඩි මිලකට විකිණිය හැක. ප්‍රමාණයක මිල සියලු වර්ණ සඳහා එකවර වෙනස් කරන්න.')),
   (('Barcode labels', 'බාර්කෝඩ් ලේබල්'), ('Print labels for new stock so every piece scans at the counter.', 'සෑම කෑල්ලක්ම කවුළුවේදී ස්කෑන් වන සේ නව තොග සඳහා ලේබල් මුද්‍රණය කරන්න.')),
   (('Laybys and gift vouchers', 'ලේබයි සහ තෑගි වවුචර්'), ('Hold an outfit against a deposit until it is paid off, and sell vouchers for gifts.', 'ගෙවා අවසන් වන තෙක් තැන්පතුවක් මත ඇඳුමක් රඳවා තබන්න, තෑගි සඳහා වවුචර් විකුණන්න.')),
   (('Exchanges to store credit', 'වෙළඳසැල් ණයට හුවමාරු'), ('A return can go back as store credit the customer spends later.', 'ආපසු දීමක් ගනුදෙනුකරු පසුව වියදම් කරන වෙළඳසැල් ණය ලෙස ආපසු යා හැක.')),
  ],
  day=[
   (('New stock arrives', 'නව තොග පැමිණේ'), ('Enter the grid of sizes and colours with how many came, then print the labels.', 'පැමිණි ප්‍රමාණය සමඟ ප්‍රමාණ සහ වර්ණ ජාලකය ඇතුළත් කර ලේබල් මුද්‍රණය කරන්න.')),
   (('A busy Saturday', 'කාර්යබහුල සෙනසුරාදාවක්'), ('Tap a shirt and the till shows the grid with how many are left in each size.', 'කමිසයක් ඔබන්න, ටිල් එක එක් එක් ප්‍රමාණයේ ඉතිරි ප්‍රමාණය සමඟ ජාලකය පෙන්වයි.')),
   (('Season sale', 'සෘතු විකිණීම'), ('Run offers on a range without changing each price by hand.', 'එක් එක් මිල අතින් වෙනස් නොකර පරාසයක් මත දීමනා ක්‍රියාත්මක කරන්න.')),
   (('End of month', 'මාසය අවසානය'), ('See which sizes and colours sold, and send slow stock to the branch that sells it.', 'විකිණුණු ප්‍රමාණ සහ වර්ණ බලා, සෙමින් යන තොග එය විකුණන ශාඛාවට යවන්න.')),
  ],
  hardware=[
   (('Barcode label printer', 'බාර්කෝඩ් ලේබල් මුද්‍රණ යන්ත්‍රය'), ('For swing tags and price labels.', 'මිල ලේබල් සහ ටැග් සඳහා.')),
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('Reads the labels at the counter.', 'කවුළුවේදී ලේබල් කියවයි.')),
   (('Receipt printer and cash drawer', 'රිසිට්පත් මුද්‍රණ යන්ත්‍රය සහ මුදල් ලාච්චුව'), ('The drawer opens by itself for cash payments.', 'මුදල් ගෙවීම් සඳහා ලාච්චුව ස්වයංක්‍රීයව විවෘත වේ.')),
  ],
  faq=[
   (('How does the size and colour grid work?', 'ප්‍රමාණ සහ වර්ණ ජාලකය ක්‍රියා කරන්නේ කෙසේද?'), ('You type sizes (S, M, L or 28, 30, 32) and colours. Each pair becomes a variant with its own stock and barcode, shown as a grid with totals.', 'ඔබ ප්‍රමාණ (S, M, L හෝ 28, 30, 32) සහ වර්ණ ටයිප් කරයි. එක් එක් යුගලය තමන්ගේම තොග සහ බාර්කෝඩ් සහිත ප්‍රභේදයක් වන අතර, එකතු සහිත ජාලකයක් ලෙස පෙන්වයි.')),
   (('Can customers exchange clothes?', 'ගනුදෙනුකරුවන්ට ඇඳුම් හුවමාරු කළ හැකිද?'), ('Yes. Find the bill, take the item back and give cash, card or store credit for a later visit.', 'ඔව්. බිල්පත සොයා, භාණ්ඩය ආපසු ගෙන, මුදල්, කාඩ්පත හෝ පසු පැමිණීමක් සඳහා වෙළඳසැල් ණය දෙන්න.')),
   (('Can I take a deposit and hold an item?', 'තැන්පතුවක් ගෙන භාණ්ඩයක් රඳවා තැබිය හැකිද?'), ('Yes, with a layby. The customer pays in parts and takes the item when it is paid off.', 'ඔව්, ලේබයි එකක් සමඟ. ගනුදෙනුකරු කොටස් වශයෙන් ගෙවා, ගෙවා අවසන් වූ විට භාණ්ඩය රැගෙන යයි.')),
   (('Can I move stock between my shops?', 'මගේ වෙළඳසැල් අතර තොග ගෙන යා හැකිද?'), ('Yes. Send goods to another branch from the till, and that branch receives them into its stock.', 'ඔව්. ටිල් එකෙන් වෙනත් ශාඛාවකට භාණ්ඩ යවන්න, එම ශාඛාව ඒවා තම තොගයට භාර ගනී.')),
   (('Can I sell gift vouchers?', 'තෑගි වවුචර් විකිණිය හැකිද?'), ('Yes. Vouchers are sold at the till and spent later as payment on a bill.', 'ඔව්. වවුචර් ටිල් එකේ විකුණා පසුව බිල්පතක ගෙවීමක් ලෙස වියදම් කරයි.')),
  ],
  related=['pos-shoe-shop', 'pos-supermarket', 'pos-grocery-shop']),

 dict(slug='pos-shoe-shop', icon='shop', audience='Shoe and footwear shops',
  name=('Shoe shops', 'පාවහන් වෙළඳසැල්'),
  card=('Size grid in shoe-size order, labels, laybys, offers and exchanges.', 'පාවහන් ප්‍රමාණ පිළිවෙළින් ප්‍රමාණ ජාලකය, ලේබල්, ලේබයි, දීමනා සහ හුවමාරු.'),
  title=('POS System for Shoe Shops in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ පාවහන් වෙළඳසැල් සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for shoe and footwear shops in Sri Lanka: a size grid in shoe-size order, barcode labels, laybys, offers and exchanges.',
  h1=('POS system for shoe shops', 'පාවහන් වෙළඳසැල් සඳහා POS පද්ධතිය'),
  lead=('Citadel POS tracks every shoe by size and colour in size order, so a Sri Lankan footwear shop knows at a glance whether a size 8 in black is in the back. It prints box labels, holds pairs on layby, runs offers and handles size exchanges.',
        'Citadel POS සෑම පාවහනක්ම ප්‍රමාණ පිළිවෙළින් ප්‍රමාණය සහ වර්ණය අනුව නිරීක්ෂණය කරයි, එබැවින් කළු පැහැති 8 ප්‍රමාණය ඇතුළේ තිබේදැයි ශ්‍රී ලාංකේය පාවහන් වෙළඳසැලකට එක බැල්මකින් දැනගත හැක. එය පෙට්ටි ලේබල් මුද්‍රණය කරයි, ලේබයි මත යුගල රඳවා තබයි, දීමනා ක්‍රියාත්මක කරයි, ප්‍රමාණ හුවමාරු හසුරුවයි.'),
  wa='Hi, I run a shoe shop and would like a Citadel POS demo.',
  features=[
   (('Sizes in order', 'පිළිවෙළට ප්‍රමාණ'), ('Number sizes go smallest first (5, 6, 7, 8), across the grid, with colours down the side.', 'අංක ප්‍රමාණ කුඩාම එකේ සිට (5, 6, 7, 8) ජාලකය හරහා, වර්ණ පැත්තෙන් පහළට.')),
   (('Stock per pair', 'යුගලයකට තොග'), ('Each size in each colour has its own count, with out of stock and running low in colour.', 'එක් එක් වර්ණයේ එක් එක් ප්‍රමාණයට තමන්ගේම ගණනක් ඇත, තොග අවසන් සහ අඩු වීම වර්ණයෙන් පෙන්වයි.')),
   (('Box labels', 'පෙට්ටි ලේබල්'), ('Print a barcode for each box so the right size scans at the counter.', 'නිවැරදි ප්‍රමාණය කවුළුවේදී ස්කෑන් වන සේ එක් එක් පෙට්ටියට බාර්කෝඩ් මුද්‍රණය කරන්න.')),
   (('Size exchanges', 'ප්‍රමාණ හුවමාරු'), ('Swap a pair for another size, or give store credit if the size is not in.', 'යුගලයක් වෙනත් ප්‍රමාණයකට මාරු කරන්න, නැතහොත් ප්‍රමාණය නැත්නම් වෙළඳසැල් ණය දෙන්න.')),
  ],
  day=[
   (('Delivery', 'බෙදාහැරීම'), ('Enter how many of each size came in each colour, then print the box labels.', 'එක් එක් වර්ණයෙන් එක් එක් ප්‍රමාණය කීයක් පැමිණියාද ඇතුළත් කර පෙට්ටි ලේබල් මුද්‍රණය කරන්න.')),
   (('A customer asks for size 9', 'ගනුදෙනුකරුවෙක් 9 ප්‍රමාණය ඉල්ලයි'), ('Tap the style and the grid shows which colours have a 9 left.', 'මෝස්තරය ඔබන්න, 9 ප්‍රමාණය ඉතිරි වර්ණ ජාලකය පෙන්වයි.')),
   (('School season', 'පාසල් සමය'), ('Hold pairs on layby for parents who pay in parts.', 'කොටස් වශයෙන් ගෙවන දෙමාපියන් සඳහා ලේබයි මත යුගල රඳවා තබන්න.')),
   (('Closing', 'වසා දැමීම'), ('See the day\'s pairs sold by style and size on the Z report and the owner dashboard.', 'Z වාර්තාවේ සහ හිමිකරු උපකරණ පුවරුවේ මෝස්තරය සහ ප්‍රමාණය අනුව දිනයේ විකිණුණු යුගල බලන්න.')),
  ],
  hardware=[
   (('Label printer', 'ලේබල් මුද්‍රණ යන්ත්‍රය'), ('For box and price labels.', 'පෙට්ටි සහ මිල ලේබල් සඳහා.')),
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('Scanning a box adds that size and colour straight away.', 'පෙට්ටියක් ස්කෑන් කිරීමෙන් එම ප්‍රමාණය සහ වර්ණය වහාම එක් කරයි.')),
   (('Receipt printer', 'රිසිට්පත් මුද්‍රණ යන්ත්‍රය'), ('80 mm or 58 mm, any brand Windows can see.', '80 mm හෝ 58 mm, Windows හඳුනාගන්නා ඕනෑම වර්ගයක්.')),
  ],
  faq=[
   (('Can I see stock by size and colour?', 'ප්‍රමාණය සහ වර්ණය අනුව තොග බැලිය හැකිද?'), ('Yes. Each style shows a grid with sizes across and colours down, the count in each, and totals.', 'ඔව්. සෑම මෝස්තරයක්ම හරහා ප්‍රමාණ සහ පහළට වර්ණ, එක් එක් ගණන සහ එකතු සමඟ ජාලකයක් පෙන්වයි.')),
   (('Can a customer swap for another size?', 'ගනුදෙනුකරුවෙකුට වෙනත් ප්‍රමාණයකට මාරු විය හැකිද?'), ('Yes. Return the pair from its bill and sell the new size, or give store credit if it is not in stock.', 'ඔව්. බිල්පතෙන් යුගලය ආපසු ගෙන නව ප්‍රමාණය විකුණන්න, නැතහොත් තොගයේ නැත්නම් වෙළඳසැල් ණය දෙන්න.')),
   (('Can bigger sizes have a higher price?', 'විශාල ප්‍රමාණවලට වැඩි මිලක් තිබිය හැකිද?'), ('Yes. Each size can have its own price, and the till shows it under the size.', 'ඔව්. එක් එක් ප්‍රමාණයට තමන්ගේම මිලක් තිබිය හැකි අතර ටිල් එක එය ප්‍රමාණය යටින් පෙන්වයි.')),
   (('Does it work for a shop with two branches?', 'ශාඛා දෙකක් ඇති වෙළඳසැලකට එය ක්‍රියා කරයිද?'), ('Yes. Send pairs between branches, and see each branch\'s stock on the owner dashboard.', 'ඔව්. ශාඛා අතර යුගල යවා, හිමිකරු උපකරණ පුවරුවේ එක් එක් ශාඛාවේ තොග බලන්න.')),
  ],
  related=['pos-clothing-store', 'pos-grocery-shop', 'pos-supermarket']),

 dict(slug='pos-cafe', icon='food', audience='Cafes and coffee shops',
  name=('Cafes', 'කැෆේ'),
  card=('Tables, kitchen tickets, recipes that take ingredients off stock, offers and loyalty.', 'මේස, මුළුතැන්ගෙයි ටිකට්, අමුද්‍රව්‍ය තොගයෙන් අඩු කරන වට්ටෝරු, දීමනා සහ ලෝයල්ටි.'),
  title=('POS System for Cafes in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ කැෆේ සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for cafes and coffee shops in Sri Lanka: tables, kitchen tickets with notes, recipes that take milk and coffee off stock, split bills, offers and loyalty.',
  h1=('POS system for cafes', 'කැෆේ සඳහා POS පද්ධතිය'),
  lead=('Citadel POS takes a Sri Lankan cafe\'s orders at the counter or the table, sends them to the kitchen or barista with notes like no sugar, and takes the milk, coffee and flour each item uses off stock. It splits bills, runs offers and gives regulars loyalty points.',
        'Citadel POS ශ්‍රී ලාංකේය කැෆේ එකක ඇණවුම් කවුළුවේදී හෝ මේසයේදී ගෙන, සීනි නැතුව වැනි සටහන් සමඟ මුළුතැන්ගෙයට හෝ බැරිස්ටාට යවයි, එක් එක් භාණ්ඩය භාවිත කරන කිරි, කෝපි සහ පිටි තොගයෙන් අඩු කරයි. එය බිල්පත් බෙදයි, දීමනා ක්‍රියාත්මක කරයි, නිත්‍ය ගනුදෙනුකරුවන්ට ලෝයල්ටි ලකුණු දෙයි.'),
  wa='Hi, I run a cafe and would like a Citadel POS demo.',
  features=[
   (('Counter and table orders', 'කවුළු සහ මේස ඇණවුම්'), ('Sell to go at the counter, or seat guests at a table and add to their bill.', 'කවුළුවේදී රැගෙන යාමට විකුණන්න, නැතහොත් අමුත්තන් මේසයක හිඳුවා ඔවුන්ගේ බිල්පතට එක් කරන්න.')),
   (('Kitchen tickets with notes', 'සටහන් සහිත මුළුතැන්ගෙයි ටිකට්'), ('Each order prints only what is new, with notes like no sugar or extra hot under the item.', 'සෑම ඇණවුමක්ම අලුත් දේ පමණක් මුද්‍රණය කරයි, භාණ්ඩය යටින් සීනි නැතුව හෝ වැඩිපුර උණුසුම් වැනි සටහන් සමඟ.')),
   (('Recipes', 'වට්ටෝරු'), ('A cappuccino takes its coffee and milk off stock, and its cost shows your profit.', 'කැපුචිනෝ එකක් තම කෝපි සහ කිරි තොගයෙන් අඩු කරන අතර එහි පිරිවැය ඔබේ ලාභය පෙන්වයි.')),
   (('Offers and loyalty', 'දීමනා සහ ලෝයල්ටි'), ('Happy-hour offers and points for regulars, applied by the till.', 'ටිල් එක මගින් යොදන සතුටු පැය දීමනා සහ නිත්‍ය ගනුදෙනුකරුවන් සඳහා ලකුණු.')),
  ],
  day=[
   (('Opening', 'විවෘත කිරීම'), ('Milk and bread go in with Receive stock as they arrive.', 'කිරි සහ පාන් පැමිණෙන විට Receive stock සමඟ ඇතුළත් වේ.')),
   (('Morning rush', 'උදෑසන කාර්යබහුලත්වය'), ('Counter orders print straight to the barista while table guests keep their bill open.', 'මේස අමුත්තන් තම බිල්පත විවෘතව තබන අතරතුර කවුළු ඇණවුම් කෙලින්ම බැරිස්ටාට මුද්‍රණය වේ.')),
   (('Friends paying apart', 'මිතුරන් වෙන වෙනම ගෙවීම'), ('Split the bill: each guest pays for what they had and the rest stays at the table.', 'බිල්පත බෙදන්න: සෑම අමුත්තෙක්ම තමන් ගත් දේ සඳහා ගෙවන අතර ඉතිරිය මේසයේ රැඳේ.')),
   (('Closing', 'වසා දැමීම'), ('The day cannot close while a table is open, and you see what each item cost to make.', 'මේසයක් විවෘතව ඇති විට දිනය වසා දැමිය නොහැකි අතර එක් එක් භාණ්ඩය සෑදීමට වැය වූ දේ ඔබට පෙනේ.')),
  ],
  hardware=[
   (('Kitchen or bar printer', 'මුළුතැන්ගෙයි හෝ බාර් මුද්‍රණ යන්ත්‍රය'), ('A network printer by the coffee machine, or the receipt printer if you are small.', 'කෝපි යන්ත්‍රය අසල ජාල මුද්‍රණ යන්ත්‍රයක්, නැතහොත් කුඩා නම් රිසිට්පත් මුද්‍රණ යන්ත්‍රය.')),
   (('Touch screen PC', 'ස්පර්ශ තිර පරිගණකය'), ('Items and categories are tapped, so a touch screen is fastest.', 'භාණ්ඩ සහ කාණ්ඩ ඔබා ගන්නා නිසා ස්පර්ශ තිරයක් වේගවත්ම වේ.')),
   (('Receipt printer and drawer', 'රිසිට්පත් මුද්‍රණ යන්ත්‍රය සහ ලාච්චුව'), ('Prints the guest bill and receipts.', 'අමුත්තන්ගේ බිල්පත සහ රිසිට්පත් මුද්‍රණය කරයි.')),
  ],
  faq=[
   (('Does it print orders for the barista?', 'එය බැරිස්ටා සඳහා ඇණවුම් මුද්‍රණය කරයිද?'), ('Yes. Send to kitchen prints a ticket on a kitchen or bar printer with only the new items and their notes.', 'ඔව්. Send to kitchen අලුත් භාණ්ඩ සහ ඒවායේ සටහන් පමණක් සහිත ටිකට් එකක් මුළුතැන්ගෙයි හෝ බාර් මුද්‍රණ යන්ත්‍රයක මුද්‍රණය කරයි.')),
   (('Can it track milk and coffee stock?', 'කිරි සහ කෝපි තොග නිරීක්ෂණය කළ හැකිද?'), ('Yes. Give each drink a recipe, for example 0.2 l milk, and each sale takes it off stock.', 'ඔව්. සෑම බීමකටම වට්ටෝරුවක් දෙන්න, උදාහරණයක් ලෙස කිරි 0.2 l, සෑම විකිණීමක්ම එය තොගයෙන් අඩු කරයි.')),
   (('Can guests split the bill?', 'අමුත්තන්ට බිල්පත බෙදිය හැකිද?'), ('Yes. Choose what one guest pays for, take their payment, and the rest stays open at the table.', 'ඔව්. එක් අමුත්තෙක් ගෙවන දේ තෝරා, ඔවුන්ගේ ගෙවීම ගන්න, ඉතිරිය මේසයේ විවෘතව රැඳේ.')),
   (('Can I give loyalty points?', 'ලෝයල්ටි ලකුණු දිය හැකිද?'), ('Yes. Regular customers collect points on their bills and spend them later.', 'ඔව්. නිත්‍ය ගනුදෙනුකරුවන් තම බිල්පත් මත ලකුණු එකතු කර පසුව ඒවා වියදම් කරයි.')),
  ],
  related=['pos-restaurant', 'pos-supermarket', 'pos-grocery-shop']),

 dict(slug='pos-restaurant', icon='food', audience='Restaurants and takeaways',
  name=('Restaurants', 'අවන්හල්'),
  card=('Tables, kitchen printer tickets (KOT), service charge and recipes.', 'මේස, මුළුතැන්ගෙයි මුද්‍රණ ටිකට් (KOT), සේවා ගාස්තුව සහ වට්ටෝරු.'),
  title=('Restaurant POS System in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ අවන්හල් POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for restaurants and takeaways in Sri Lanka: table plan, KOT to the kitchen printer, service charge, guest bills, split bills and recipe costing.',
  h1=('Restaurant POS system', 'අවන්හල් POS පද්ධතිය'),
  lead=('Citadel POS runs a Sri Lankan restaurant from the table to the kitchen. Waiters open a bill at each table, kitchen order tickets (KOT) print on the kitchen printer, the service charge is added at payment, and recipes take ingredients off stock so you know what each dish costs.',
        'Citadel POS ශ්‍රී ලාංකේය අවන්හලක් මේසයේ සිට මුළුතැන්ගෙය දක්වා ක්‍රියාත්මක කරයි. වේටර්වරු එක් එක් මේසයේ බිල්පතක් විවෘත කරයි, මුළුතැන්ගෙයි ඇණවුම් ටිකට් (KOT) මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයේ මුද්‍රණය වේ, ගෙවීමේදී සේවා ගාස්තුව එක් වේ, වට්ටෝරු අමුද්‍රව්‍ය තොගයෙන් අඩු කරන නිසා එක් එක් කෑම වර්ගයේ පිරිවැය ඔබ දනී.'),
  wa='Hi, I run a restaurant and would like a Citadel POS demo.',
  features=[
   (('Table plan', 'මේස සැලැස්ම'), ('Every table shows free or busy, how much is on it and how long the guests have been there.', 'සෑම මේසයක්ම නිදහස් හෝ කාර්යබහුල බව, එහි ඇති මුදල සහ අමුත්තන් කොපමණ කාලයක් සිටියාද පෙන්වයි.')),
   (('KOT to the kitchen printer', 'මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයට KOT'), ('Only new items print, and anything taken off prints as CANCEL. If the printer fails, the items go on the next ticket.', 'අලුත් භාණ්ඩ පමණක් මුද්‍රණය වන අතර ඉවත් කළ ඕනෑම දෙයක් CANCEL ලෙස මුද්‍රණය වේ. මුද්‍රණ යන්ත්‍රය අසාර්ථක වුවහොත් භාණ්ඩ ඊළඟ ටිකට් එකට යයි.')),
   (('Service charge', 'සේවා ගාස්තුව'), ('Added to table bills at payment, worked out after discounts, with or without tax on it.', 'ගෙවීමේදී මේස බිල්පත්වලට එක් කරයි, වට්ටම්වලින් පසු ගණනය කරයි, එයට බදු සමඟ හෝ නැතිව.')),
   (('Recipe costing', 'වට්ටෝරු පිරිවැය'), ('A dish\'s ingredients add up to what it costs to make, and selling it takes them off stock.', 'කෑම වර්ගයක අමුද්‍රව්‍ය එය සෑදීමට වැය වන මුදලට එකතු වන අතර එය විකිණීමෙන් ඒවා තොගයෙන් අඩු වේ.')),
   (('Move and split tables', 'මේස මාරු කිරීම සහ බෙදීම'), ('Move a bill to another table, or let each guest pay their part.', 'බිල්පතක් වෙනත් මේසයකට ගෙන යන්න, නැතහොත් සෑම අමුත්තෙකුටම තම කොටස ගෙවීමට ඉඩ දෙන්න.')),
  ],
  day=[
   (('Before service', 'සේවයට පෙර'), ('Vegetables, meat and rice go into stock as deliveries come in.', 'බෙදාහැරීම් පැමිණෙන විට එළවළු, මස් සහ සහල් තොගයට ඇතුළත් වේ.')),
   (('Lunch service', 'දිවා ආහාර සේවය'), ('Waiters seat guests, send orders to the kitchen and add more as the table orders.', 'වේටර්වරු අමුත්තන් හිඳුවා, මුළුතැන්ගෙයට ඇණවුම් යවා, මේසය ඇණවුම් කරන විට තවත් එක් කරයි.')),
   (('The bill', 'බිල්පත'), ('Print the guest bill to check, then take payment with the service charge added.', 'පරීක්ෂා කිරීමට අමුත්තන්ගේ බිල්පත මුද්‍රණය කර, සේවා ගාස්තුව එක් කර ගෙවීම ගන්න.')),
   (('Closing', 'වසා දැමීම'), ('The day closes only when every table is paid, and the report shows sales and service charge.', 'සෑම මේසයක්ම ගෙවූ විට පමණක් දිනය වැසෙන අතර වාර්තාව විකුණුම් සහ සේවා ගාස්තුව පෙන්වයි.')),
  ],
  hardware=[
   (('Kitchen printer', 'මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රය'), ('A network printer in the kitchen, set by its IP address.', 'මුළුතැන්ගෙයි ජාල මුද්‍රණ යන්ත්‍රයක්, එහි IP ලිපිනයෙන් සකසයි.')),
   (('Touch screen PC', 'ස්පර්ශ තිර පරිගණකය'), ('For waiters tapping tables and dishes.', 'මේස සහ කෑම වර්ග ඔබන වේටර්වරුන් සඳහා.')),
   (('Receipt printer and drawer', 'රිසිට්පත් මුද්‍රණ යන්ත්‍රය සහ ලාච්චුව'), ('For guest bills, receipts and cash.', 'අමුත්තන්ගේ බිල්පත්, රිසිට්පත් සහ මුදල් සඳහා.')),
  ],
  faq=[
   (('Does it print KOT to the kitchen?', 'එය මුළුතැන්ගෙයට KOT මුද්‍රණය කරයිද?'), ('Yes. Kitchen order tickets print on a kitchen printer on the network or one connected to the PC.', 'ඔව්. මුළුතැන්ගෙයි ඇණවුම් ටිකට් ජාලයේ හෝ පරිගණකයට සම්බන්ධ මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රයක මුද්‍රණය වේ.')),
   (('Can it add a service charge?', 'එයට සේවා ගාස්තුවක් එක් කළ හැකිද?'), ('Yes. Set the service charge percentage once, and choose whether tax applies to it.', 'ඔව්. සේවා ගාස්තු ප්‍රතිශතය එක් වරක් සකසා, එයට බදු අදාළ වේද යන්න තෝරන්න.')),
   (('What if the kitchen printer stops?', 'මුළුතැන්ගෙයි මුද්‍රණ යන්ත්‍රය නැවතුණොත් කුමක් වේද?'), ('The bill is still saved, and the same items go on the next ticket once it prints.', 'බිල්පත තවමත් සුරැකෙන අතර එය මුද්‍රණය වූ පසු එම භාණ්ඩ ඊළඟ ටිකට් එකට යයි.')),
   (('Can I see what each dish costs?', 'එක් එක් කෑම වර්ගයේ පිරිවැය බැලිය හැකිද?'), ('Yes. With recipes, the ingredients\' cost prices add up to the dish\'s cost, and reports use it for profit.', 'ඔව්. වට්ටෝරු සමඟ, අමුද්‍රව්‍යවල පිරිවැය මිල කෑම වර්ගයේ පිරිවැයට එකතු වන අතර වාර්තා ලාභය සඳහා එය භාවිත කරයි.')),
   (('Does it work for takeaway too?', 'එය රැගෙන යාම සඳහාද ක්‍රියා කරයිද?'), ('Yes. Takeaway orders are sold at the counter like any sale, with or without a kitchen ticket.', 'ඔව්. රැගෙන යාමේ ඇණවුම් මුළුතැන්ගෙයි ටිකට් එකක් සමඟ හෝ නැතිව ඕනෑම විකිණීමක් මෙන් කවුළුවේදී විකුණයි.')),
  ],
  related=['pos-cafe', 'pos-supermarket', 'pos-grocery-shop']),

 dict(slug='pos-pharmacy', icon='pharma', audience='Pharmacies',
  name=('Pharmacies', 'ෆාමසි'),
  card=('Batches and expiry, soonest to expire sold first, prescription register, strips and boxes.', 'කාණ්ඩ සහ කල් ඉකුත්වීම, ඉක්මනින් කල් ඉකුත් වන දේ පළමුව විකිණීම, බෙහෙත් වට්ටෝරු ලේඛනය, තීරු සහ පෙට්ටි.'),
  title=('Pharmacy POS System in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ ෆාමසි POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for pharmacies in Sri Lanka: batches and expiry dates, soonest to expire sold first, prescription and controlled drug register with SLMC numbers, and strips and boxes.',
  h1=('Pharmacy POS system', 'ෆාමසි POS පද්ධතිය'),
  lead=('Citadel POS keeps a Sri Lankan pharmacy\'s medicines by batch and expiry date, sells the soonest to expire first and stops expired batches at the till. It records prescriptions and controlled drugs with the doctor\'s SLMC number, and sells by the tablet, strip or box.',
        'Citadel POS ශ්‍රී ලාංකේය ෆාමසියක ඖෂධ කාණ්ඩය සහ කල් ඉකුත් වන දිනය අනුව තබයි, ඉක්මනින් කල් ඉකුත් වන දේ පළමුව විකුණයි, කල් ඉකුත් වූ කාණ්ඩ ටිල් එකේදී නවත්වයි. එය වෛද්‍යවරයාගේ SLMC අංකය සමඟ බෙහෙත් වට්ටෝරු සහ පාලිත ඖෂධ වාර්තා කරයි, පෙත්ත, තීරුව හෝ පෙට්ටිය අනුව විකුණයි.'),
  wa='Hi, I run a pharmacy and would like a Citadel POS demo.',
  features=[
   (('Batch and expiry', 'කාණ්ඩය සහ කල් ඉකුත්වීම'), ('Each delivery is received with its batch number and expiry date, and the receipt prints them under the item.', 'සෑම බෙදාහැරීමක්ම එහි කාණ්ඩ අංකය සහ කල් ඉකුත් වන දිනය සමඟ භාර ගන්නා අතර රිසිට්පත ඒවා භාණ්ඩය යටින් මුද්‍රණය කරයි.')),
   (('Expired stock stopped', 'කල් ඉකුත් තොග නවත්වයි'), ('A red tag shows an expired batch and the bill cannot be paid. A yellow tag warns 30 days ahead.', 'රතු ටැගයක් කල් ඉකුත් වූ කාණ්ඩයක් පෙන්වන අතර බිල්පත ගෙවිය නොහැක. කහ ටැගයක් දින 30කට පෙර අනතුරු අඟවයි.')),
   (('Prescription register', 'බෙහෙත් වට්ටෝරු ලේඛනය'), ('Prescription medicines ask for the patient, doctor and date. Controlled drugs also need the SLMC number. Print the register as a PDF.', 'බෙහෙත් වට්ටෝරු ඖෂධ රෝගියා, වෛද්‍යවරයා සහ දිනය ඉල්ලයි. පාලිත ඖෂධ සඳහා SLMC අංකයද අවශ්‍යය. ලේඛනය PDF ලෙස මුද්‍රණය කරන්න.')),
   (('Tablets, strips and boxes', 'පෙති, තීරු සහ පෙට්ටි'), ('Stock is kept in tablets. A strip of 10 or a box of 100 has its own price and barcode.', 'තොග පෙති ලෙස තබයි. 10 තීරුවකට හෝ 100 පෙට්ටියකට තමන්ගේම මිලක් සහ බාර්කෝඩ් ඇත.')),
   (('Batch recall', 'කාණ්ඩ ආපසු කැඳවීම'), ('Find every bill that sold a batch, with the customer\'s phone, for a recall notice.', 'ආපසු කැඳවීමේ දැන්වීමක් සඳහා, ගනුදෙනුකරුගේ දුරකථන අංකය සමඟ කාණ්ඩයක් විකුණූ සෑම බිල්පතක්ම සොයන්න.')),
  ],
  day=[
   (('Delivery', 'බෙදාහැරීම'), ('Receive 3 boxes of 100 and they go in as 300 tablets, each with the batch and expiry.', 'පෙට්ටි 100 බැගින් 3ක් භාර ගන්න, ඒවා කාණ්ඩය සහ කල් ඉකුත්වීම සමඟ පෙති 300ක් ලෙස ඇතුළත් වේ.')),
   (('A prescription', 'බෙහෙත් වට්ටෝරුවක්'), ('The till asks for the prescription details before payment and prints them on the receipt.', 'ගෙවීමට පෙර ටිල් එක බෙහෙත් වට්ටෝරු විස්තර ඉල්ලා ඒවා රිසිට්පතේ මුද්‍රණය කරයි.')),
   (('Expiry check', 'කල් ඉකුත්වීම පරීක්ෂාව'), ('The Expiry dates page lists every batch on the shelf by date, so short-dated stock is moved first.', 'Expiry dates පිටුව රාක්කයේ ඇති සෑම කාණ්ඩයක්ම දිනය අනුව ලැයිස්තුගත කරයි, එබැවින් කෙටි කාලීන තොග පළමුව ගෙන යයි.')),
   (('Inspection', 'පරීක්ෂාව'), ('Save the prescription and controlled drug register for any days as an A4 PDF.', 'ඕනෑම දිනයක බෙහෙත් වට්ටෝරු සහ පාලිත ඖෂධ ලේඛනය A4 PDF ලෙස සුරකින්න.')),
  ],
  hardware=[
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('Reads the pack barcode, so a strip or a box goes on the bill straight away.', 'ඇසුරුම් බාර්කෝඩ් කියවයි, එබැවින් තීරුවක් හෝ පෙට්ටියක් වහාම බිල්පතට යයි.')),
   (('Receipt printer', 'රිසිට්පත් මුද්‍රණ යන්ත්‍රය'), ('Prints the batch, expiry and prescription under each item.', 'එක් එක් භාණ්ඩය යටින් කාණ්ඩය, කල් ඉකුත්වීම සහ බෙහෙත් වට්ටෝරුව මුද්‍රණය කරයි.')),
   (('A4 printer', 'A4 මුද්‍රණ යන්ත්‍රය'), ('For the prescription register and tax invoices.', 'බෙහෙත් වට්ටෝරු ලේඛනය සහ බදු ඉන්වොයිස් සඳහා.')),
  ],
  faq=[
   (('Does it sell the oldest stock first?', 'එය පැරණිම තොග පළමුව විකුණයිද?'), ('Yes. The till takes stock from the batch that expires soonest first.', 'ඔව්. ටිල් එක ඉක්මනින්ම කල් ඉකුත් වන කාණ්ඩයෙන් පළමුව තොග ගනී.')),
   (('Can it stop expired medicine being sold?', 'කල් ඉකුත් වූ ඖෂධ විකිණීම නැවැත්විය හැකිද?'), ('Yes. By default a bill with an expired batch cannot be paid until the batch is written off. A manager can change this to a warning.', 'ඔව්. පෙරනිමියෙන් කල් ඉකුත් වූ කාණ්ඩයක් සහිත බිල්පතක් එම කාණ්ඩය කපා හරින තුරු ගෙවිය නොහැක. කළමනාකරුවෙකුට මෙය අනතුරු ඇඟවීමක් ලෙස වෙනස් කළ හැක.')),
   (('Does it keep a prescription register?', 'එය බෙහෙත් වට්ටෝරු ලේඛනයක් තබයිද?'), ('Yes. Every bill that filled a prescription is listed with the patient, doctor and medicines, searchable by SLMC number, with a controlled drugs filter.', 'ඔව්. බෙහෙත් වට්ටෝරුවක් පිරවූ සෑම බිල්පතක්ම රෝගියා, වෛද්‍යවරයා සහ ඖෂධ සමඟ ලැයිස්තුගත වන අතර, SLMC අංකයෙන් සෙවිය හැකි අතර පාලිත ඖෂධ පෙරහනක් ඇත.')),
   (('Can I sell single tablets and full boxes?', 'තනි පෙති සහ සම්පූර්ණ පෙට්ටි විකිණිය හැකිද?'), ('Yes. Tapping the item asks one tablet, strip of 10 or box of 100, with how many of each are left.', 'ඔව්. භාණ්ඩය ඔබන විට එක් පෙත්තක්, 10 තීරුවක් හෝ 100 පෙට්ටියක් ලෙස අසයි, එක් එක් ඉතිරි ප්‍රමාණය සමඟ.')),
   (('Can I find who bought a recalled batch?', 'ආපසු කැඳවූ කාණ්ඩයක් මිලදී ගත්තේ කවුදැයි සොයා ගත හැකිද?'), ('Yes. Batch recall finds every bill that sold it, with the date, customer, phone and quantity.', 'ඔව්. Batch recall එය විකුණූ සෑම බිල්පතක්ම, දිනය, ගනුදෙනුකරු, දුරකථන අංකය සහ ප්‍රමාණය සමඟ සොයයි.')),
  ],
  related=['pos-supermarket', 'pos-grocery-shop', 'pos-hardware-shop']),

 dict(slug='pos-hardware-shop', icon='shop', audience='Hardware, paint and electrical shops',
  name=('Hardware shops', 'හාඩ්වෙයාර් වෙළඳසැල්'),
  card=('Units and packs, dealer prices, credit accounts, cheques and quotations.', 'ඒකක සහ ඇසුරුම්, අලෙවි නියෝජිත මිල, ණය ගිණුම්, චෙක්පත් සහ මිල ගණන්.'),
  title=('POS System for Hardware Shops in Sri Lanka | Citadel POS', 'ශ්‍රී ලංකාවේ හාඩ්වෙයාර් වෙළඳසැල් සඳහා POS පද්ධතිය | Citadel POS'),
  desc='Citadel POS for hardware, paint and electrical shops in Sri Lanka: sell by the metre, kg or box, retail, wholesale and dealer prices, credit accounts, cheques and quotations.',
  h1=('POS system for hardware shops', 'හාඩ්වෙයාර් වෙළඳසැල් සඳහා POS පද්ධතිය'),
  lead=('Citadel POS sells a Sri Lankan hardware, paint or electrical shop\'s stock by the metre, kg, piece or box. It gives contractors and dealers their own price level, keeps credit accounts and post-dated cheques, and turns quotations into bills.',
        'Citadel POS ශ්‍රී ලාංකේය හාඩ්වෙයාර්, තීන්ත හෝ විදුලි උපකරණ වෙළඳසැලක තොග මීටරය, කිලෝව, කෑල්ල හෝ පෙට්ටිය අනුව විකුණයි. එය කොන්ත්‍රාත්කරුවන්ට සහ අලෙවි නියෝජිතයින්ට තමන්ගේම මිල මට්ටමක් දෙයි, ණය ගිණුම් සහ පසු දින දැමූ චෙක්පත් තබයි, මිල ගණන් බිල්පත් බවට පත් කරයි.'),
  wa='Hi, I run a hardware shop and would like a Citadel POS demo.',
  features=[
   (('Metres, kg and boxes', 'මීටර, කිලෝ සහ පෙට්ටි'), ('Wire sells by the metre and nails by the kg or the box. Each pack has its own price and barcode.', 'වයර් මීටරයෙන් ද ඇණ කිලෝවෙන් හෝ පෙට්ටියෙන් ද විකුණයි. සෑම ඇසුරුමකටම තමන්ගේම මිලක් සහ බාර්කෝඩ් ඇත.')),
   (('Retail, wholesale and dealer prices', 'සිල්ලර, තොග සහ අලෙවි නියෝජිත මිල'), ('Set a customer to dealer prices and every line changes as soon as they are on the bill.', 'ගනුදෙනුකරුවෙකු අලෙවි නියෝජිත මිලට සකසන්න, ඔවුන් බිල්පතට එක් වූ විගස සෑම පේළියක්ම වෙනස් වේ.')),
   (('Credit and cheques', 'ණය සහ චෙක්පත්'), ('Contractors buy on account within a limit, and cheques are kept with their dates until they clear.', 'කොන්ත්‍රාත්කරුවන් සීමාවක් තුළ ගිණුමට මිලදී ගන්නා අතර චෙක්පත් නිෂ්කාශනය වන තුරු ඒවායේ දින සමඟ තබයි.')),
   (('Quotations and orders', 'මිල ගණන් සහ ඇණවුම්'), ('Give a quotation for a job, and turn it into an order or a bill when the customer agrees.', 'රැකියාවක් සඳහා මිල ගණනක් දී, ගනුදෙනුකරු එකඟ වූ විට එය ඇණවුමක් හෝ බිල්පතක් බවට පත් කරන්න.')),
  ],
  day=[
   (('Morning', 'උදෑසන'), ('A contractor calls for a quotation. Print it and keep it on the till.', 'කොන්ත්‍රාත්කරුවෙක් මිල ගණනක් සඳහා අමතයි. එය මුද්‍රණය කර ටිල් එකේ තබා ගන්න.')),
   (('Midday', 'දහවල'), ('The quotation becomes a bill at dealer prices, half on account and half by cheque.', 'මිල ගණන අලෙවි නියෝජිත මිලට බිල්පතක් වේ, අඩක් ගිණුමට සහ අඩක් චෙක්පතෙන්.')),
   (('Delivery from the supplier', 'සැපයුම්කරුගෙන් බෙදාහැරීම'), ('Receive cable by the roll and it goes into stock in metres.', 'කේබල් රෝලය අනුව භාර ගන්න, එය මීටර ලෙස තොගයට යයි.')),
   (('Closing', 'වසා දැමීම'), ('See cheques due to clear, money on account and the day\'s sales.', 'නිෂ්කාශනය වීමට නියමිත චෙක්පත්, ගිණුමේ මුදල් සහ දිනයේ විකුණුම් බලන්න.')),
  ],
  hardware=[
   (('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('For boxed goods and pack barcodes.', 'පෙට්ටි කළ භාණ්ඩ සහ ඇසුරුම් බාර්කෝඩ් සඳහා.')),
   (('Label printer', 'ලේබල් මුද්‍රණ යන්ත්‍රය'), ('Shelf and bin labels for loose items.', 'ලිහිල් භාණ්ඩ සඳහා රාක්ක සහ බඳුන් ලේබල්.')),
   (('A4 printer', 'A4 මුද්‍රණ යන්ත්‍රය'), ('For quotations and tax invoices.', 'මිල ගණන් සහ බදු ඉන්වොයිස් සඳහා.')),
  ],
  faq=[
   (('Can I sell by the metre or kg?', 'මීටරයෙන් හෝ කිලෝවෙන් විකිණිය හැකිද?'), ('Yes. Each item has a unit (metre, kg, piece) and can also come in packs like a roll or a box.', 'ඔව්. සෑම භාණ්ඩයකටම ඒකකයක් (මීටරය, කිලෝව, කෑල්ල) ඇති අතර රෝලයක් හෝ පෙට්ටියක් වැනි ඇසුරුම්වලද පැමිණිය හැක.')),
   (('Can contractors get a different price?', 'කොන්ත්‍රාත්කරුවන්ට වෙනස් මිලක් ලබා ගත හැකිද?'), ('Yes. Set a customer to wholesale or dealer prices. Items with no price at that level sell at retail.', 'ඔව්. ගනුදෙනුකරුවෙකු තොග හෝ අලෙවි නියෝජිත මිලට සකසන්න. එම මට්ටමේ මිලක් නැති භාණ්ඩ සිල්ලර මිලට විකුණයි.')),
   (('Can it keep track of cheques?', 'එයට චෙක්පත් නිරීක්ෂණය කළ හැකිද?'), ('Yes. Cheques taken as payment are kept with their dates so you see which are due.', 'ඔව්. ගෙවීමක් ලෙස ගත් චෙක්පත් ඒවායේ දින සමඟ තබන නිසා නියමිත ඒවා ඔබට පෙනේ.')),
   (('Can I give a quotation first?', 'පළමුව මිල ගණනක් දිය හැකිද?'), ('Yes. A quotation keeps its prices for the customer and becomes a bill when they buy.', 'ඔව්. මිල ගණනක් ගනුදෙනුකරු සඳහා එහි මිල තබා ගන්නා අතර ඔවුන් මිලදී ගන්නා විට බිල්පතක් වේ.')),
  ],
  related=['pos-grocery-shop', 'pos-supermarket', 'pos-clothing-store']),
]

exec(open('scripts/industry_wave2.py', encoding='utf-8').read())
IND.extend(IND_WAVE2)
exec(open('scripts/industry_visuals.py', encoding='utf-8').read())

IND_BY_SLUG = {d['slug']: d for d in IND}
IND_SLUGS = [d['slug'] + '.html' for d in IND]

def trade_photo(slug):
    return 'trade/' + slug.replace('pos-', '', 1)

# The machine we show for each counter item: a product photo from the hardware shop, or an icon where we have none.
IND_HW_PICS = {
  'Barcode scanner': 'beldon-bs1908', 'Label-printing weighing scale': 'budry-label', 'Weighing scale': 'budry-wp15t',
  'Customer display': 'dbl-i3-dual', 'One PC and a receipt printer': 'xp-q80b', 'Receipt printer and cash drawer': 'beldon-cd333i',
  'Receipt printer and drawer': 'beldon-cd333i', 'Cash drawer': 'beldon-cd333i', 'Receipt printer': 'xp-q80b',
  'Barcode label printer': 'xp-t361u', 'Label printer': 'xp-t361u', 'Kitchen or bar printer': 'beldon-pp991-net',
  'Kitchen printer': 'beldon-pp991-net', 'Touch screen PC': 'beldon-posm900',
}
IND_HW_ICONS = {
  'Your phone': ic('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>'),
  'A4 printer': ic('<path d="M7 8V3h10v5M7 17H4v-7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v7h-3"/><path d="M7 14h10v7H7z"/>'),
  'Internet connection': ic('<path d="M4 9.5a12 12 0 0 1 16 0M7 13a7.5 7.5 0 0 1 10 0M10 16.4a3 3 0 0 1 4 0M12 19.5h.01"/>'),
}

def hw_media(name):
    if name in IND_HW_PICS:
        return (f'<div class="grp-feature-media" aria-hidden="true"><img src="assets/images/hardware/{IND_HW_PICS[name]}.webp" alt="" '
                'width="600" height="600" loading="lazy" decoding="async"></div>')
    return f'<div class="grp-feature-media is-icon" aria-hidden="true">{IND_HW_ICONS[name]}</div>'

def industry_hub_cards(ns):
    out = ''
    for g, (gname, slugs) in enumerate(GROUPS):
        cols = {2: ' ind-hub-2', 6: '', 4: ' grp-companies-4'}[len(slugs)]
        out += ('<div class="ind-hub-group">' + tx('h3', f'{ns}.g{g}', *gname, cls='ind-hub-title font-sinhala-heading')
                + f'<div class="grp-companies{cols}">' + ''.join(
                    card(f'{ns}.{IND_BY_SLUG[s]["slug"]}', s + '.html', IND_BY_SLUG[s]['icon'], ('Citadel POS', 'Citadel POS'), 'is-live',
                         IND_BY_SLUG[s]['name'], IND_BY_SLUG[s]['card'], link=('See how it works', 'එය ක්‍රියා කරන ආකාරය බලන්න'), pic=trade_photo(s))
                    for s in slugs) + '</div></div>')
    assert sorted(s for _, sl in GROUPS for s in sl) == sorted(IND_BY_SLUG), 'every industry page belongs to one hub group'
    return out

def build_industry_page(d):
    k = 'it.ind2.' + d['slug'].replace('pos-', '').replace('-', '')
    name_en = d['name'][0]
    actions = wa_btn(k + '.wa', d['wa']) + btn('pos.html#pos-pricing', k + '.plans', 'See plans and prices', 'සැලසුම් සහ මිල බලන්න', kind='ghost')
    related = '<div class="grp-companies">' + ''.join(
        card(f'{k}.rel.{i}', s + '.html', IND_BY_SLUG[s]['icon'], ('Citadel POS', 'Citadel POS'), 'is-live',
             IND_BY_SLUG[s]['name'], IND_BY_SLUG[s]['card'], link=('See how it works', 'එය ක්‍රියා කරන ආකාරය බලන්න'), pic=trade_photo(s))
        for i, s in enumerate(d['related'])) + '</div>'
    main = (
        ind_hero(k + '.hero', ('CITADEL POS FOR ' + name_en.upper(), 'Citadel POS - ' + d['name'][1]), d['h1'], d['lead'], actions, d['slug'])
        + mods_html(k, d['slug'], d['name'])
        + section(head_block(k + '.feat', ('WHAT IT DOES', 'එය කරන දේ'),
                             ('What Citadel POS does for ' + name_en.lower(), d['name'][1] + ' සඳහා Citadel POS කරන දේ'), None)
                  + features(k + '.f', d['features'], fill=trade_photo(d['slug'])))
        + section(head_block(k + '.day', ('A DAY WITH CITADEL POS', 'Citadel POS සමඟ දිනයක්'),
                             d.get('day_title') or (('A day in the shop', 'වෙළඳසැලේ දිනයක්') if 'shop' in d['slug'] or 'store' in d['slug'] or 'super' in d['slug']
                                                    else ('A day in the business', 'ව්‍යාපාරයේ දිනයක්')), None)
                  + steps(k + '.d', d['day']))
        + section(head_block(k + '.hw', ('HARDWARE', 'දෘඩාංග'), ('What you need at the counter', 'කවුළුවේදී ඔබට අවශ්‍ය දේ'),
                             ('Citadel POS runs on a Windows PC. We tell you what to buy, or supply and install it for you.',
                              'Citadel POS Windows පරිගණකයක ක්‍රියා කරයි. මිලදී ගත යුතු දේ අපි ඔබට කියන්නෙමු, නැතහොත් එය සපයා ස්ථාපනය කරන්නෙමු.'))
                  + features(k + '.h', d['hardware'], media=[hw_media(t[0]) for t, _ in d['hardware']])
                  + '<div class="grp-hero-actions">' + btn('pos-machine-prices.html', k + '.hw.cta', 'See hardware and prices', 'දෘඩාංග සහ මිල බලන්න', kind='outline') + '</div>')
        + cta(k + '.price', ('How much it costs', 'එය කොපමණ වැය වේද'), PLAN_FROM, 'pos.html#pos-pricing', ('See all plans', 'සියලු සැලසුම් බලන්න'), pic='service/counter')
        + faq_block(k + '.faq', d['faq'], 'indFaqHeading')
        + section(head_block(k + '.rel', ('NEARBY TRADES', 'ආසන්න ව්‍යාපාර'), ('Citadel POS for other businesses', 'වෙනත් ව්‍යාපාර සඳහා Citadel POS'), None,
                             row_btn=btn('industries.html', k + '.rel.all', 'All industries', 'සියලු කර්මාන්ත', kind='outline')) + related)
        + IT_CTA())
    url = IT + '/' + d['slug']
    ld = [IT_ORG, pos_app_ld(d['audience'], url), faq_ld(d['faq']),
          crumbs_ld([('Home', IT + '/'), ('Industries', IT + '/industries'), (name_en, url)])]
    page(f'it/{d["slug"]}.html', 'it', d['slug'], d['title'], d['desc'], main, ld=ld,
         extra_css='\n  <link rel="stylesheet" href="css/industry.css" />')

def build_industry_pages():
    for d in IND:
        build_industry_page(d)
