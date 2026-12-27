# Visuals for the Citadel POS industry pages: the sample slip in the hero, the modules strip and the hub groups.
# exec'd by scripts/industry_pages.py. A slip shows what the till prints or shows for that trade. Every
# shop, item, name and price on it is an example, and the caption says so.

ICONS.update({
 'cake': ic('<path d="M4 21h16M5 21v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7"/><path d="M5 16c1.2 1 2.3 1 3.5 0s2.3-1 3.5 0 2.3 1 3.5 0 2.3-1 3.5 0"/><path d="M12 12V8M12 5.5c.8-.6.8-1.5 0-2.5-.8 1-.8 1.9 0 2.5z"/>'),
 'phone': ic('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>'),
 'plug': ic('<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/>'),
 'scissors': ic('<circle cx="6" cy="6" r="2.6"/><circle cx="6" cy="18" r="2.6"/><path d="M8.2 7.6 20 18M8.2 16.4 20 6"/>'),
 'truck': ic('<path d="M2 6h12v10H2zM14 9h4l3 3.5V16h-7"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>'),
 'book': ic('<path d="M4 4.5A1.5 1.5 0 0 1 5.5 3H20v15H5.5A1.5 1.5 0 0 0 4 19.5z"/><path d="M4 19.5A1.5 1.5 0 0 0 5.5 21H20v-3M8 7h8"/>'),
 'scale': ic('<path d="M12 3v3M5 6h14M7 6l-3 7a3 3 0 0 0 6 0zM17 6l-3 7a3 3 0 0 0 6 0zM12 6v14M8 21h8"/>'),
 'calendar': ic('<rect x="3" y="4.5" width="18" height="16" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4M9 14l6 4M15 14l-6 4"/>'),
})

# ---- modules: one name for each, used in the strip under the hero
MOD = {
 'weight': ('Sell by weight', 'බරින් විකිණීම'), 'scale': ('Scale labels', 'තරාදි ලේබල්'),
 'packs': ('Packs and units', 'ඇසුරුම් සහ ඒකක'), 'offers': ('Offers', 'දීමනා'), 'loyalty': ('Loyalty points', 'ලෝයල්ටි ලකුණු'),
 'tills': ('Several tills', 'ටිල් කිහිපයක්'), 'po': ('Supplier orders', 'සැපයුම්කරු ඇණවුම්'), 'count': ('Stock counts by phone', 'දුරකථනයෙන් තොග ගණන් කිරීම'),
 'credit': ('Credit accounts', 'ණය ගිණුම්'), 'sms': ('SMS receipts', 'SMS රිසිට්පත්'), 'reorder': ('Reorder list', 'නැවත ඇණවුම් ලැයිස්තුව'),
 'lankaqr': ('LankaQR and cards', 'LankaQR සහ කාඩ්පත්'), 'grid': ('Size and colour grid', 'ප්‍රමාණ සහ වර්ණ ජාලකය'),
 'labels': ('Barcode labels', 'බාර්කෝඩ් ලේබල්'), 'refunds': ('Refunds', 'ආපසු ගෙවීම්'), 'laybys': ('Laybys', 'ලේබයි'),
 'vouchers': ('Gift vouchers', 'තෑගි වවුචර'), 'transfers': ('Branch transfers', 'ශාඛා මාරු කිරීම්'), 'tables': ('Tables', 'මේස'),
 'kot': ('Kitchen tickets', 'මුළුතැන්ගෙයි ටිකට්'), 'recipes': ('Recipes', 'වට්ටෝරු'), 'split': ('Split bills', 'බිල්පත් බෙදීම'),
 'happy': ('Happy hour', 'සතුටු පැය'), 'service': ('Service charge', 'සේවා ගාස්තුව'), 'batch': ('Batch and expiry', 'කාණ්ඩය සහ කල් ඉකුත්වීම'),
 'rx': ('Prescription register', 'බෙහෙත් වට්ටෝරු ලේඛනය'), 'recall': ('Batch recall', 'කාණ්ඩ ආපසු කැඳවීම'),
 'returns': ('Supplier returns', 'සැපයුම්කරු ආපසු යැවීම්'), 'levels': ('Price levels', 'මිල මට්ටම්'), 'cheques': ('Cheques', 'චෙක්පත්'),
 'quotes': ('Quotations', 'මිල ගණන්'), 'orders': ('Customer orders', 'ගනුදෙනුකරු ඇණවුම්'), 'serials': ('Serials and IMEI', 'අනුක්‍රමික අංක සහ IMEI'),
 'warranty': ('Warranty check', 'වගකීම් පරීක්ෂාව'), 'jobs': ('Repair job cards', 'අලුත්වැඩියා රැකියා කාඩ්පත්'),
 'appts': ('Appointment book', 'වෙන්කිරීම් පොත'), 'commission': ('Staff commission', 'කාර්ය මණ්ඩල කොමිස්'),
 'reminders': ('SMS reminders', 'SMS සිහිකැඳවීම්'), 'branches': ('Branches', 'ශාඛා'), 'coupons': ('Coupons', 'කූපන්'),
 'csv': ('Import from Excel', 'Excel වෙතින් ආයාත කිරීම'), 'prices': ('Planned price changes', 'සැලසුම් කළ මිල වෙනස් කිරීම්'),
 'dry': ('Dry days', 'වියළි දින'), 'hotel': ('Hotel licence days', 'හෝටල් බලපත්‍ර දින'), 'perms': ('Staff permissions', 'කාර්ය මණ්ඩල අවසර'),
}

MODS = {
 'pos-supermarket': ['weight', 'scale', 'packs', 'offers', 'loyalty', 'tills', 'po', 'count'],
 'pos-grocery-shop': ['credit', 'weight', 'sms', 'reorder', 'lankaqr', 'count'],
 'pos-clothing-store': ['grid', 'labels', 'refunds', 'laybys', 'vouchers', 'transfers'],
 'pos-shoe-shop': ['grid', 'labels', 'refunds', 'laybys', 'offers', 'reorder'],
 'pos-cafe': ['tables', 'kot', 'recipes', 'split', 'happy', 'loyalty'],
 'pos-restaurant': ['tables', 'kot', 'service', 'recipes', 'split'],
 'pos-pharmacy': ['batch', 'rx', 'packs', 'recall', 'returns'],
 'pos-hardware-shop': ['packs', 'levels', 'credit', 'cheques', 'quotes', 'labels'],
 'pos-bakery': ['orders', 'recipes', 'weight', 'happy', 'loyalty'],
 'pos-mobile-phone-shop': ['serials', 'warranty', 'jobs', 'sms', 'labels'],
 'pos-electronics-shop': ['serials', 'warranty', 'laybys', 'quotes', 'credit', 'jobs'],
 'pos-salon': ['appts', 'commission', 'reminders', 'vouchers', 'loyalty'],
 'pos-wholesale': ['levels', 'packs', 'credit', 'cheques', 'po', 'branches', 'csv'],
 'pos-bookshop': ['labels', 'packs', 'quotes', 'coupons', 'credit', 'csv'],
 'pos-fresh-food': ['weight', 'scale', 'prices', 'labels'],
 'pos-liquor-store': ['dry', 'hotel', 'perms', 'count', 'po'],
}

# ---- hub groups, in the order they show on /industries
GROUPS = [
 (('Shops and retail', 'වෙළඳසැල් සහ සිල්ලර'), ['pos-supermarket', 'pos-grocery-shop', 'pos-fresh-food', 'pos-hardware-shop', 'pos-bookshop', 'pos-wholesale']),
 (('Fashion and footwear', 'විලාසිතා සහ පාවහන්'), ['pos-clothing-store', 'pos-shoe-shop']),
 (('Food and drink', 'ආහාර සහ පාන'), ['pos-cafe', 'pos-restaurant', 'pos-bakery', 'pos-liquor-store']),
 (('Health and beauty', 'සෞඛ්‍ය සහ රූපලාවණ්‍ය'), ['pos-pharmacy', 'pos-salon']),
 (('Phones and electronics', 'දුරකථන සහ ඉලෙක්ට්‍රොනික'), ['pos-mobile-phone-shop', 'pos-electronics-shop']),
]

# ---- slips. receipt: meta line, lines of (name, detail or None, amount), payment. book: an appointment day. notice: a till notice.
def L(en, si=None):
    return (en, si if si is not None else en)

SLIPS = {
 'pos-supermarket': dict(kind='receipt', meta=L('Till 2 · Cashier: Saman', 'ටිල් 2 · මුදල් අයකැමි: සමන්'), lines=[
   (L('Carrots', 'කැරට්'), L('0.750 kg × Rs. 400.00/kg'), 300.00),
   (L('Soap, pack of 4', 'සබන්, 4 ඇසුරුම'), None, 480.00),
   (L('Milk powder 400 g', 'කිරිපිටි 400 g'), L('Offer: Rs. 50.00 off', 'දීමනාව: Rs. 50.00 අඩු'), 1050.00)],
   pay=L('LankaQR')),
 'pos-grocery-shop': dict(kind='receipt', meta=L('Customer: Kamala', 'ගනුදෙනුකරු: කමලා'), lines=[
   (L('Sugar', 'සීනි'), L('1.500 kg × Rs. 300.00/kg'), 450.00),
   (L('Red dhal', 'රතු පරිප්පු'), L('0.500 kg × Rs. 380.00/kg'), 190.00),
   (L('Bread', 'පාන්'), None, 160.00)],
   pay=L('On account', 'ගිණුමට')),
 'pos-clothing-store': dict(kind='receipt', meta=L('Till 1 · Cashier: Dilani', 'ටිල් 1 · මුදල් අයකැමි: දිලානි'), lines=[
   (L('Linen shirt - M Navy', 'ලිනන් කමිසය - M නාවික නිල්'), None, 3450.00),
   (L('Linen shirt - L White', 'ලිනන් කමිසය - L සුදු'), None, 3650.00),
   (L('Denim jeans - 32 Blue', 'ඩෙනිම් කලිසම - 32 නිල්'), None, 4900.00)],
   pay=L('Card', 'කාඩ්පත')),
 'pos-shoe-shop': dict(kind='receipt', meta=L('Till 1 · Cashier: Ruwan', 'ටිල් 1 · මුදල් අයකැමි: රුවන්'), lines=[
   (L('Leather sandal - 8 Brown', 'සම් සෙරෙප්පු - 8 දුඹුරු'), None, 4200.00),
   (L('School shoe - 2 Black', 'පාසල් සපත්තු - 2 කළු'), None, 2800.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-cafe': dict(kind='receipt', meta=L('Table 4 · 2 guests', 'මේසය 4 · අමුත්තන් 2'), lines=[
   (L('Cappuccino', 'කැපුචිනෝ'), L('2 × Rs. 650.00 · no sugar', '2 × Rs. 650.00 · සීනි නැතුව'), 1300.00),
   (L('Chicken sandwich', 'චිකන් සැන්ඩ්විච්'), None, 950.00),
   (L('Service charge 10%', 'සේවා ගාස්තුව 10%'), None, 225.00)],
   pay=L('Card', 'කාඩ්පත')),
 'pos-restaurant': dict(kind='receipt', meta=L('Table 6 · 3 guests', 'මේසය 6 · අමුත්තන් 3'), lines=[
   (L('Chicken fried rice', 'චිකන් ෆ්‍රයිඩ් රයිස්'), L('2 × Rs. 1,200.00'), 2400.00),
   (L('Devilled fish', 'ඩෙවල්ඩ් මාළු'), None, 1650.00),
   (L('Service charge 10%', 'සේවා ගාස්තුව 10%'), None, 405.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-pharmacy': dict(kind='receipt', meta=L('Prescription · Dr. A. Perera', 'බෙහෙත් වට්ටෝරුව · වෛද්‍ය ඒ. පෙරේරා'), lines=[
   (L('Paracetamol 500 mg, strip of 10', 'පැරසිටමෝල් 500 mg, 10 තීරුව'), L('Batch PC2311 · Exp 03/2027', 'කාණ්ඩය PC2311 · කල් ඉකුත් 03/2027'), 30.00),
   (L('Amoxicillin 250 mg', 'ඇමොක්සිසිලින් 250 mg'), L('21 × Rs. 30.00 · Batch AX0925 · Exp 11/2027', '21 × Rs. 30.00 · කාණ්ඩය AX0925 · කල් ඉකුත් 11/2027'), 630.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-hardware-shop': dict(kind='receipt', meta=L('Customer: K. Jayasinghe · Dealer price', 'ගනුදෙනුකරු: කේ. ජයසිංහ · අලෙවි නියෝජිත මිල'), lines=[
   (L('Electrical wire 1.5 mm', 'විදුලි වයර් 1.5 mm'), L('25 m × Rs. 85.00/m'), 2125.00),
   (L('Nails 2 inch', 'ඇණ අඟල් 2'), L('1.250 kg × Rs. 640.00/kg'), 800.00),
   (L('Wall paint 4 l', 'බිත්ති තීන්ත 4 l'), None, 6900.00)],
   pay=L('Cheque', 'චෙක්පත')),
 'pos-bakery': dict(kind='receipt', meta=L('Till 1 · Cashier: Chamari', 'ටිල් 1 · මුදල් අයකැමි: චාමරී'), lines=[
   (L('Fish bun', 'මාළු පාන්'), L('4 × Rs. 120.00'), 480.00),
   (L('Butter cake', 'බටර් කේක්'), L('0.500 kg × Rs. 2,400.00/kg'), 1200.00),
   (L('Kimbula bun', 'කිඹුලා බනිස්'), L('2 × Rs. 90.00'), 180.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-mobile-phone-shop': dict(kind='receipt', meta=L('Till 1 · Cashier: Kasun', 'ටිල් 1 · මුදල් අයකැමි: කසුන්'), lines=[
   (L('Smartphone 128 GB', 'ස්මාර්ට්ෆෝන් 128 GB'), L('IMEI 356122084471905 · Warranty to 15 Dec 2027', 'IMEI 356122084471905 · වගකීම 15 Dec 2027 දක්වා'), 64900.00),
   (L('Phone cover', 'දුරකථන කවරය'), None, 1500.00),
   (L('Screen guard', 'තිර ආරක්ෂකය'), None, 800.00)],
   pay=L('Card', 'කාඩ්පත')),
 'pos-electronics-shop': dict(kind='receipt', meta=L('Customer: Fernando', 'ගනුදෙනුකරු: ප්‍රනාන්දු'), lines=[
   (L('LED TV 43 inch', 'LED රූපවාහිනිය අඟල් 43'), L('S/N 43LX2201K889 · Warranty to 15 Dec 2028', 'S/N 43LX2201K889 · වගකීම 15 Dec 2028 දක්වා'), 129000.00),
   (L('Wall bracket', 'බිත්ති රඳවනය'), None, 4500.00)],
   pay=L('Card', 'කාඩ්පත')),
 'pos-wholesale': dict(kind='receipt', meta=L('Customer: R. Wijesinghe · Dealer price', 'ගනුදෙනුකරු: ආර්. විජේසිංහ · අලෙවි නියෝජිත මිල'), lines=[
   (L('Biscuits, case of 24', 'බිස්කට්, 24 කේස් එක'), L('10 × Rs. 2,880.00'), 28800.00),
   (L('Tea 400 g', 'තේ 400 g'), L('48 × Rs. 520.00'), 24960.00)],
   pay=L('Half on account, half by cheque', 'අඩක් ගිණුමට, අඩක් චෙක්පතෙන්')),
 'pos-bookshop': dict(kind='receipt', meta=L('Till 1 · Cashier: Nadeesha', 'ටිල් 1 · මුදල් අයකැමි: නදීෂා'), lines=[
   (L('Exercise book 80 pages', 'අභ්‍යාස පොත පිටු 80'), L('10 × Rs. 95.00'), 950.00),
   (L('Blue pens, box of 50', 'නිල් පෑන්, 50 පෙට්ටිය'), None, 1750.00),
   (L('English dictionary', 'ඉංග්‍රීසි ශබ්දකෝෂය'), None, 2400.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-fresh-food': dict(kind='receipt', meta=L('Till 1 · Cashier: Sunil', 'ටිල් 1 · මුදල් අයකැමි: සුනිල්'), lines=[
   (L('Beans', 'බෝංචි'), L('0.750 kg × Rs. 400.00/kg'), 300.00),
   (L('Chicken', 'කුකුළු මස්'), L('1.250 kg × Rs. 1,280.00/kg'), 1600.00),
   (L('Tuna', 'කෙලවල්ලා'), L('0.600 kg × Rs. 2,200.00/kg'), 1320.00)],
   pay=L('Cash', 'මුදල්')),
 'pos-salon': dict(kind='book', meta=L('Appointments · Saturday', 'වෙන්කිරීම් · සෙනසුරාදා'), cols=[
   (L('Nimali', 'නිමාලි'), [('9:00', L('Haircut', 'කොණ්ඩය කැපීම'), L('Billed', 'බිල් කළා')),
                            ('10:00', L('Hair colour', 'කෙස් වර්ණ ගැන්වීම'), L('Arrived', 'පැමිණියා')),
                            ('12:30', L('Blow dry', 'බ්ලෝ ඩ්‍රයි'), L('Booked', 'වෙන් කළා'))]),
   (L('Tharindu', 'තරිඳු'), [('9:30', L('Beard trim', 'රැවුල කැපීම'), L('Billed', 'බිල් කළා')),
                             ('11:00', L('Haircut', 'කොණ්ඩය කැපීම'), L('Booked', 'වෙන් කළා')),
                             ('2:00', L('Facial', 'මුහුණු සත්කාරය'), L('Booked', 'වෙන් කළා'))])]),
 'pos-liquor-store': dict(kind='notice', meta=L('Sale screen', 'Sale තිරය'),
   head=L('Dry day: Vesak Full Moon Poya Day', 'වියළි දිනය: වෙසක් පුර පසළොස්වක පෝය දිනය'),
   body=L('Alcohol cannot be sold today.', 'අද මත්පැන් විකිණිය නොහැක.'),
   rows=[(L('Items marked as alcohol', 'මත්පැන් ලෙස සලකුණු කළ භාණ්ඩ'), L('Stopped', 'නවත්වා ඇත'), 'stop'),
         (L('Soft drinks and snacks', 'මෘදු පාන සහ කෙටි කෑම'), L('On sale', 'විකිණේ'), 'ok'),
         (L('Next dry days', 'ඊළඟ වියළි දින'), L('From Citadel\'s list', 'Citadel ලැයිස්තුවෙන්'), '')]),
}

SLIP_CAPTION = ('Sample. The shop, names, items and prices are examples.', 'නියැදියකි. වෙළඳසැල, නම්, භාණ්ඩ සහ මිල උදාහරණ වේ.')

def rs(v):
    return f'{v:,.2f}'

def slip_html(k, slug):
    s = SLIPS[slug]
    h = '<figure class="ind-slip-fig">'
    if s['kind'] == 'receipt':
        rows = ''
        for i, (name, sub, amt) in enumerate(s['lines']):
            rows += ('<li class="ind-slip-line"><div class="ind-slip-row">' + tx('span', f'{k}.slip.{i}.n', *name)
                     + f'<span class="ind-slip-amt">{rs(amt)}</span></div>'
                     + (tx('span', f'{k}.slip.{i}.s', *sub, cls='ind-slip-sub') if sub else '') + '</li>')
        total = sum(a for _, _, a in s['lines'])
        body = ('<div class="ind-slip ind-slip-receipt">'
                + '<div class="ind-slip-head">' + tx('span', k + '.slip.shop', 'Your shop name', 'ඔබේ වෙළඳසැලේ නම', cls='ind-slip-shop')
                + tx('span', k + '.slip.meta', *s['meta'], cls='ind-slip-meta') + '</div>'
                + f'<ul class="ind-slip-lines">{rows}</ul>'
                + '<div class="ind-slip-total">' + tx('span', k + '.slip.total', 'TOTAL', 'එකතුව') + f'<span>Rs. {rs(total)}</span></div>'
                + '<div class="ind-slip-pay">' + tx('span', k + '.slip.paidby', 'Paid by', 'ගෙවූ ආකාරය') + tx('span', k + '.slip.pay', *s['pay']) + '</div>'
                + '<div class="ind-slip-foot" aria-hidden="true"></div></div>')
    elif s['kind'] == 'book':
        cols = ''
        for c, (who, slots) in enumerate(s['cols']):
            cols += ('<div class="ind-book-col">' + tx('span', f'{k}.slip.w{c}', *who, cls='ind-book-who')
                     + ''.join(f'<div class="ind-book-slot is-{st[0].lower()}"><span class="ind-book-time">{t}</span>'
                               + tx('span', f'{k}.slip.c{c}.{j}.s', *svc, cls='ind-book-svc')
                               + tx('span', f'{k}.slip.c{c}.{j}.t', *st, cls='ind-book-st') + '</div>'
                               for j, (t, svc, st) in enumerate(slots)) + '</div>')
        body = ('<div class="ind-slip ind-slip-book"><div class="ind-slip-head">'
                + tx('span', k + '.slip.meta', *s['meta'], cls='ind-slip-shop') + '</div>'
                + f'<div class="ind-book">{cols}</div></div>')
    else:
        rows = ''.join('<li class="ind-note-row">' + tx('span', f'{k}.slip.r{i}.a', *a)
                       + tx('span', f'{k}.slip.r{i}.b', *b, cls=f'ind-note-val {cls}'.strip()) + '</li>'
                       for i, (a, b, cls) in enumerate(s['rows']))
        body = ('<div class="ind-slip ind-slip-notice"><div class="ind-slip-head">'
                + tx('span', k + '.slip.meta', *s['meta'], cls='ind-slip-shop') + '</div>'
                + '<div class="ind-note-box" role="note">' + tx('strong', k + '.slip.head', *s['head'])
                + tx('span', k + '.slip.body', *s['body']) + '</div>'
                + f'<ul class="ind-note-rows">{rows}</ul></div>')
    return h + body + tx('figcaption', k + '.slip.cap', *SLIP_CAPTION, cls='ind-slip-cap font-sinhala-body') + '</figure>'

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'

def mods_html(k, slug, name):
    return ('<section class="ind-mods" aria-labelledby="indModsHeading">'
            + tx('h2', k + '.mods.title', 'Switched on for ' + name[0].lower(), name[1] + ' සඳහා සක්‍රිය කර ඇත',
                 cls='ind-mods-title font-sinhala-heading', extra='id="indModsHeading"')
            + '<ul class="ind-mods-list">' + ''.join(
                f'<li class="ind-mod">{CHECK}' + tx('span', f'it.mod.{m}', *MOD[m], cls='font-sinhala-body') + '</li>' for m in MODS[slug])
            + '</ul></section>')

def ind_hero(k, kicker, title, lead, actions, slug):
    return ('<section class="grp-hero ind-hero" aria-labelledby="pageHeading"><div class="grp-hero-media" aria-hidden="true">'
            '<img class="grp-hero-img-light" loading="lazy" src="assets/images/599396.webp" srcset="assets/images/599396-960.webp 960w, assets/images/599396.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" decoding="async" fetchpriority="high">'
            '<img class="grp-hero-img-dark" loading="lazy" src="assets/images/590915.webp" srcset="assets/images/590915-960.webp 960w, assets/images/590915.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" decoding="async"></div>'
            '<div class="ind-hero-grid"><div class="grp-hero-inner">'
            + tx('span', k + '.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h1', k + '.title', *title, cls='font-sinhala-heading', extra='id="pageHeading" data-split data-split-scroll')
            + tx('p', k + '.lead', *lead, cls='font-sinhala-body')
            + f'<div class="grp-hero-actions">{actions}</div></div>'
            + f'<div class="ind-hero-visual">{slip_html(k, slug)}</div></div></section>')
