# Citadel POS packages, modules and hardware section for it/pos.html.
# Edit the data here, then run scripts/build.sh.
#
# PRICES: monthly and yearly price per package, in rupees, as whole numbers. None = not set yet.
# While a paid package has no price, its card says "Price on request" and the monthly/yearly
# switch is hidden. Fill both numbers to show them.
PRICES = {
    'free':       {'m': 0,    'y': 0},
    'pro':        {'m': None, 'y': None},
    'plus':       {'m': None, 'y': None},
    'enterprise': {'m': None, 'y': None},   # Enterprise is always "Custom"
}

TIERS = ['free', 'pro', 'plus', 'enterprise']
TIER_NAMES = {'free': ('Free', 'නොමිලේ'), 'pro': ('Pro', 'Pro'), 'plus': ('Plus', 'Plus'), 'enterprise': ('Enterprise', 'Enterprise')}

PACKAGES = {
    'free': dict(
        tag=('Start selling on one till.', 'එක් ටිල් එකකින් විකිණීම අරඹන්න.'),
        limits=('1 outlet · 1 till', 'ශාඛා 1 · ටිල් 1'),
        intro=('Includes:', 'ඇතුළත්:'),
        feats=[('Sales and billing: cash, card and split payments', 'බිල්පත්: මුදල්, කාඩ්පත් සහ බෙදූ ගෙවීම්'),
               ('Products, prices and categories', 'භාණ්ඩ, මිල ගණන් සහ කාණ්ඩ'),
               ('Daily, cashier and tax reports, Z report', 'දෛනික, කැෂියර් සහ බදු වාර්තා, Z වාර්තාව'),
               ('Keeps working through power and internet cuts', 'විදුලිය හෝ අන්තර්ජාලය නැති වුවද ක්‍රියා කරයි'),
               ('Any receipt printer and barcode scanner', 'ඕනෑම රිසිට් මුද්‍රණ යන්ත්‍රයක් සහ බාර්කෝඩ් ස්කෑනරයක්'),
               ('Setup guide and email support', 'සැකසුම් මාර්ගෝපදේශය සහ ඊමේල් සහාය')],
        cta=('Start free', 'නොමිලේ අරඹන්න')),
    'pro': dict(
        tag=('For a growing shop.', 'වර්ධනය වන කඩයකට.'),
        limits=('1 outlet · up to 2 tills', 'ශාඛා 1 · ටිල් 2 දක්වා'),
        intro=('Everything in Free, plus:', 'Free හි සියල්ල, සමඟ:'),
        feats=[('Stock control and low-stock list', 'තොග පාලනය සහ අඩු තොග ලැයිස්තුව'),
               ('Barcode price labels', 'බාර්කෝඩ් මිල ලේබල'),
               ('Customers and credit sales', 'ගනුදෙනුකරුවන් සහ ණය විකුණුම්'),
               ('Loyalty points', 'ලෝයල්ටි ලකුණු'),
               ('Owner dashboard on your phone', 'ඔබේ දුරකථනයේ හිමිකරු පුවරුව'),
               ('Cloud backup, restore onto a new PC', 'Cloud උපස්ථය, නව පරිගණකයකට ප්‍රතිස්ථාපනය'),
               ('Set up by our team, WhatsApp and phone support', 'අපේ කණ්ඩායම විසින් සකසයි, WhatsApp සහ දුරකථන සහාය')],
        cta=('Choose Pro', 'Pro තෝරන්න')),
    'plus': dict(
        tag=('Your industry, fully set up.', 'ඔබේ ක්ෂේත්‍රයට සම්පූර්ණයෙන් සකසා.'),
        badge=('Recommended', 'නිර්දේශිතයි'),
        limits=('1 outlet · up to 5 tills', 'ශාඛා 1 · ටිල් 5 දක්වා'),
        intro=('Everything in Pro, plus:', 'Pro හි සියල්ල, සමඟ:'),
        feats=[('Your industry pack: supermarket, restaurant, pharmacy or retail', 'ඔබේ ක්ෂේත්‍ර පැකේජය: සුපිරි වෙළඳසැල, අවන්හල, ෆාමසිය හෝ සිල්ලර'),
               ('Weighing scale, tables and kitchen orders, or batch and expiry', 'තරාදි, මේස සහ කුස්සියට ඇණවුම්, හෝ බැච් සහ කල් ඉකුත්වීම'),
               ('Suppliers and purchasing: purchase orders and GRN', 'සැපයුම්කරුවන් සහ මිලදී ගැනීම්: ඇණවුම් සහ GRN'),
               ('On-site installation and staff training', 'ස්ථානයේම ස්ථාපනය සහ කාර්ය මණ්ඩල පුහුණුව'),
               ('Priority support', 'ප්‍රමුඛතා සහාය')],
        cta=('Choose Plus', 'Plus තෝරන්න')),
    'enterprise': dict(
        tag=('For chains and groups.', 'ශාඛා ජාල සහ සමූහ සඳහා.'),
        limits=('Multiple outlets · tills as you need', 'ශාඛා කිහිපයක් · අවශ්‍ය තරම් ටිල්'),
        intro=('Everything in Plus, plus:', 'Plus හි සියල්ල, සමඟ:'),
        feats=[('Several outlets under one business', 'එක් ව්‍යාපාරයක් යටතේ ශාඛා කිහිපයක්'),
               ('Every module, for every industry', 'සෑම ක්ෂේත්‍රයකටම සෑම මොඩියුලයක්ම'),
               ('Setup planned with you, outlet by outlet', 'ශාඛාවෙන් ශාඛාව ඔබ සමඟ සැලසුම් කළ සැකසුම'),
               ('A named contact at Citadel', 'Citadel හි නම් කළ සම්බන්ධීකරුවෙක්')],
        cta=('Talk to us', 'අප අමතන්න')),
}

# Comparison table: (en, si, [free, pro, plus, enterprise]); True = included, False = not, str pair = text.
COMPARE = [
    (('Outlets and tills', 'ශාඛා සහ ටිල්'), None),
    (('Outlets', 'ශාඛා'), [('1', '1'), ('1', '1'), ('1', '1'), ('Several', 'කිහිපයක්')]),
    (('Tills', 'ටිල්'), [('1', '1'), ('Up to 2', '2 දක්වා'), ('Up to 5', '5 දක්වා'), ('As you need', 'අවශ්‍ය තරම්')]),
    (('At the counter', 'කවුන්ටරයේ'), None),
    (('Sales and billing', 'බිල්පත්'), [True, True, True, True]),
    (('Returns and voids with manager PIN', 'කළමනාකරු PIN සමඟ ආපසු ගැනීම් සහ අවලංගු කිරීම්'), [True, True, True, True]),
    (('Products and prices', 'භාණ්ඩ සහ මිල'), [True, True, True, True]),
    (('Reports and Z report, export to Excel', 'වාර්තා සහ Z වාර්තාව, Excel වෙත'), [True, True, True, True]),
    (('Staff roles and PIN sign-in', 'කාර්ය මණ්ඩල භූමිකා සහ PIN පිවිසුම'), [True, True, True, True]),
    (('Works offline', 'අන්තර්ජාලය නැතිවද ක්‍රියා කරයි'), [True, True, True, True]),
    (('Stock control', 'තොග පාලනය'), [False, True, True, True]),
    (('Barcode price labels', 'බාර්කෝඩ් මිල ලේබල'), [False, True, True, True]),
    (('Customers and credit sales', 'ගනුදෙනුකරුවන් සහ ණය විකුණුම්'), [False, True, True, True]),
    (('Loyalty points', 'ලෝයල්ටි ලකුණු'), [False, True, True, True]),
    (('Industry pack', 'ක්ෂේත්‍ර පැකේජය'), [False, False, True, True]),
    (('Suppliers and purchasing', 'සැපයුම්කරුවන් සහ මිලදී ගැනීම්'), [False, False, True, True]),
    (('Several outlets under one business', 'එක් ව්‍යාපාරයක් යටතේ ශාඛා කිහිපයක්'), [False, False, False, True]),
    (('Cloud', 'Cloud'), None),
    (('Owner dashboard on your phone', 'දුරකථනයේ හිමිකරු පුවරුව'), [False, True, True, True]),
    (('Cloud backup and restore onto a new PC', 'Cloud උපස්ථය සහ නව පරිගණකයකට ප්‍රතිස්ථාපනය'), [False, True, True, True]),
    (('Setup and support', 'සැකසුම සහ සහාය'), None),
    (('Setup', 'සැකසුම'), [('You, with our guide', 'ඔබ, අපේ මාර්ගෝපදේශය සමඟ'), ('Our team, remotely', 'අපේ කණ්ඩායම, දුරස්ථව'), ('Our team, on site', 'අපේ කණ්ඩායම, ස්ථානයේම'), ('Planned with you', 'ඔබ සමඟ සැලසුම් කර')]),
    (('Staff training', 'කාර්ය මණ්ඩල පුහුණුව'), [False, False, True, True]),
    (('Support', 'සහාය'), [('Email', 'ඊමේල්'), ('WhatsApp and phone', 'WhatsApp සහ දුරකථන'), ('Priority', 'ප්‍රමුඛතා'), ('Named contact', 'නම් කළ සම්බන්ධීකරු')]),
]

# Modules, from the POS control panel catalogue (POS.CITADELTRIAD migrations/0002_seed_catalog.sql).
MODULES = [
    ('core', [
        ('sales', 'free', ('Sales and billing', 'බිල්පත්'), ('Checkout, receipts, returns, cash, card and split payments.', 'ගෙවීම, රිසිට්, ආපසු ගැනීම්, මුදල්, කාඩ් සහ බෙදූ ගෙවීම්.')),
        ('products', 'free', ('Products', 'භාණ්ඩ'), ('Product list, prices and categories.', 'භාණ්ඩ ලැයිස්තුව, මිල සහ කාණ්ඩ.')),
        ('reports', 'free', ('Reports', 'වාර්තා'), ('Daily sales, cashier, tax and stock reports.', 'දෛනික විකුණුම්, කැෂියර්, බදු සහ තොග වාර්තා.')),
    ]),
    ('business', [
        ('inventory', 'pro', ('Inventory', 'තොග'), ('Stock levels, adjustments and low-stock alerts.', 'තොග මට්ටම්, ගැලපීම් සහ අඩු තොග දැනුම්දීම්.')),
        ('barcode', 'pro', ('Barcode and labels', 'බාර්කෝඩ් සහ ලේබල'), ('Scan barcodes and print price labels.', 'බාර්කෝඩ් ස්කෑන් කර මිල ලේබල මුද්‍රණය කරන්න.')),
        ('customers', 'pro', ('Customers', 'ගනුදෙනුකරුවන්'), ('Customer list, credit sales and history.', 'ගනුදෙනුකරු ලැයිස්තුව, ණය විකුණුම් සහ ඉතිහාසය.')),
        ('loyalty', 'pro', ('Loyalty points', 'ලෝයල්ටි ලකුණු'), ('Customers earn and redeem points.', 'ගනුදෙනුකරුවන් ලකුණු උපයා භාවිත කරයි.')),
        ('cloud', 'pro', ('Owner dashboard and cloud backup', 'හිමිකරු පුවරුව සහ cloud උපස්ථය'), ('Your sales on your phone, and a copy in the cloud to restore onto a new PC.', 'ඔබේ විකුණුම් දුරකථනයේ, සහ නව පරිගණකයකට ප්‍රතිස්ථාපනයට cloud පිටපතක්.')),
        ('purchasing', 'plus', ('Suppliers and purchasing', 'සැපයුම්කරුවන් සහ මිලදී ගැනීම්'), ('Purchase orders, GRN and supplier payments.', 'මිලදී ගැනීමේ ඇණවුම්, GRN සහ සැපයුම්කරු ගෙවීම්.')),
        ('multi_outlet', 'enterprise', ('Multiple outlets', 'ශාඛා කිහිපයක්'), ('Several branches under one business.', 'එක් ව්‍යාපාරයක් යටතේ ශාඛා කිහිපයක්.')),
    ]),
    ('industry', [
        ('weighing', 'plus', ('Weighing scale', 'තරාදිය'), ('Sell loose goods by weight from the scale.', 'තරාදියෙන් බර අනුව බඩු විකුණන්න.')),
        ('tables', 'plus', ('Tables', 'මේස'), ('Floor plan, dine-in orders and split bills.', 'මේස සැලැස්ම, ඇතුළත ඇණවුම් සහ බෙදූ බිල්.')),
        ('kitchen', 'plus', ('Kitchen orders (KOT)', 'කුස්සියට ඇණවුම් (KOT)'), ('Send orders to kitchen printers or screens.', 'ඇණවුම් කුස්සියේ මුද්‍රණ යන්ත්‍ර හෝ තිර වෙත යවන්න.')),
        ('recipes', 'plus', ('Recipes', 'වට්ටෝරු'), ('Menu items use up ingredient stock.', 'මෙනු අයිතම අමුද්‍රව්‍ය තොගයෙන් අඩු කරයි.')),
        ('batch_expiry', 'plus', ('Batch and expiry', 'බැච් සහ කල් ඉකුත්වීම'), ('Track batches and expiry dates, with alerts.', 'බැච් සහ කල් ඉකුත් දින, දැනුම්දීම් සමඟ.')),
        ('prescriptions', 'plus', ('Prescriptions', 'බෙහෙත් වට්ටෝරු'), ('Record prescriptions and controlled drugs.', 'බෙහෙත් වට්ටෝරු සහ පාලිත ඖෂධ සටහන් කරන්න.')),
    ]),
]
GROUPS = {'core': ('In every package', 'සෑම පැකේජයකම'), 'business': ('Business modules', 'ව්‍යාපාර මොඩියුල'), 'industry': ('Industry modules', 'ක්ෂේත්‍ර මොඩියුල')}

INDUSTRIES = [
    ('supermarket', ('Supermarket', 'සුපිරි වෙළඳසැල'), ['inventory', 'barcode', 'customers', 'loyalty', 'purchasing', 'weighing']),
    ('restaurant', ('Restaurant and cafe', 'අවන්හල සහ කැෆේ'), ['tables', 'kitchen', 'recipes', 'inventory']),
    ('pharmacy', ('Pharmacy', 'ෆාමසිය'), ['inventory', 'barcode', 'batch_expiry', 'prescriptions', 'purchasing', 'customers']),
    ('retail', ('Retail shop', 'සිල්ලර කඩය'), ['inventory', 'barcode', 'customers', 'loyalty']),
]

# Hardware that works with Citadel POS (pos-app/README.md: printers and scanners).
HARDWARE = [
    ('pc', ('Counter PC or touch PC', 'කවුන්ටර පරිගණකය හෝ ස්පර්ශ පරිගණකය'), ('A Windows PC or all-in-one touch screen. Citadel POS runs on it and keeps your data on it.', 'Windows පරිගණකයක් හෝ all-in-one ස්පර්ශ තිරයක්. Citadel POS එහි ක්‍රියා කරන අතර දත්ත එහි තබා ගනී.'),
     '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'),
    ('printer', ('Receipt printer', 'රිසිට් මුද්‍රණ යන්ත්‍රය'), ('80 mm or 58 mm thermal printer, on USB or network. Cuts the paper and opens the drawer.', '80 mm හෝ 58 mm තාප මුද්‍රණ යන්ත්‍රය, USB හෝ ජාලය හරහා. කඩදාසිය කපා ලාච්චුව විවෘත කරයි.'),
     '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>'),
    ('scanner', ('Barcode scanner', 'බාර්කෝඩ් ස්කෑනරය'), ('USB scanner, works with no setup. Scan to add items to the bill.', 'USB ස්කෑනරය, සැකසුමකින් තොරව ක්‍රියා කරයි. බිලට අයිතම එක් කිරීමට ස්කෑන් කරන්න.'),
     '<path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 8v8M10 8v8M13 8v8M17 8v8"/>'),
    ('drawer', ('Cash drawer', 'මුදල් ලාච්චුව'), ('Connects to the receipt printer and opens for cash sales and refunds.', 'රිසිට් මුද්‍රණ යන්ත්‍රයට සම්බන්ධ වී මුදල් විකුණුම් සහ ආපසු ගෙවීම් සඳහා විවෘත වේ.'),
     '<rect x="2" y="9" width="20" height="10" rx="2"/><path d="M6 9V6h12v3M10 14h4"/>'),
    ('scale', ('Weighing scale', 'තරාදිය'), ('For loose goods in supermarkets and groceries, with the Weighing scale module.', 'සුපිරි වෙළඳසැල් සහ සිල්ලර කඩවල ලිහිල් බඩු සඳහා, තරාදි මොඩියුලය සමඟ.'),
     '<path d="M4 20h16M6 20l2-9h8l2 9M12 11V5M8 5h8"/>'),
    ('labels', ('Label printer', 'ලේබල් මුද්‍රණ යන්ත්‍රය'), ('Prints barcode price labels for your shelves and products.', 'රාක්ක සහ භාණ්ඩ සඳහා බාර්කෝඩ් මිල ලේබල මුද්‍රණය කරයි.'),
     '<path d="M20 12l-8 8-9-9V3h8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'),
    ('kitchen', ('Kitchen printer', 'කුස්සියේ මුද්‍රණ යන්ත්‍රය'), ('Prints kitchen orders (KOT) for restaurants and cafes.', 'අවන්හල් සහ කැෆේ සඳහා කුස්සියේ ඇණවුම් (KOT) මුද්‍රණය කරයි.'),
     '<path d="M6 13.87A4 4 0 0 1 7.41 6a5.11 5.11 0 0 1 9.18 0A4 4 0 0 1 18 13.87V21H6z"/><path d="M6 17h12"/>'),
]

CHECK = '<svg class="pos-plan-check" aria-hidden="true" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="10"/><path d="m7 11 3 3 5-5"/></svg>'
YES = '<svg class="pkg-yes" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 10 3.5 3.5L15 7"/></svg>'
NO = '<span class="pkg-no" aria-hidden="true">–</span>'
ARROW = '<svg class="roll-btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def fmt(n):
    return f'{n:,}'


def build(T, e):
    def t(tag, key, en, si, cls='', extra=''):
        c = f' class="{cls}"' if cls else ''
        x = f' {extra}' if extra else ''
        return f'<{tag}{c}{x} {T(key, en, si)}>{e(en)}</{tag}>'

    def btn(href, key, en, si, kind='outline', extra=''):
        lab = f'<span class="roll-btn-label" {T(key, en, si)}>{e(en)}</span><span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="{key}">{e(en)}</span>'
        return f'<a class="roll-btn roll-btn-{kind} roll-btn-lg pos-plan-btn" href="{href}" {extra}><span class="roll-btn-inner">{lab}</span>{ARROW}</a>'

    has_prices = all(PRICES[k]['m'] is not None and PRICES[k]['y'] is not None for k in ('pro', 'plus'))
    T('posp.tier.yes', 'Included', 'ඇතුළත්'); T('posp.tier.no', 'Not included', 'ඇතුළත් නැත')

    # ---------------- packages
    out = ['<section id="pos-plans" class="section pos-plans pos-pkgs" aria-labelledby="posPlansHeading"><div class="pos-plans-shell">',
           '<header class="pos-plans-head">',
           t('p', 'posp.kicker', 'Packages', 'පැකේජ', cls='pos-kicker'),
           t('h2', 'posp.title', 'Pick the package that fits your shop', 'ඔබේ කඩයට ගැළපෙන පැකේජය තෝරන්න', cls='section-title', extra='id="posPlansHeading" data-split data-split-scroll'),
           t('p', 'posp.lead', 'Start free on one till. Move up when you add tills, stock, customers or your industry modules. Your data stays with you when you change package.',
             'එක් ටිල් එකකින් නොමිලේ අරඹන්න. ටිල්, තොග, ගනුදෙනුකරුවන් හෝ ඔබේ ක්ෂේත්‍ර මොඩියුල එක් කරන විට ඉහළ පැකේජයකට යන්න. පැකේජය වෙනස් කළත් ඔබේ දත්ත ඔබ සමඟ රැඳේ.', cls='pos-plans-lead')]
    if has_prices:
        out.append('<div class="pkg-billing" role="group" aria-label="Billing period">'
                   f'<button type="button" class="pkg-billing-btn is-active" data-billing="m" aria-pressed="true" {T("posp.billing.m", "Monthly", "මාසිකව")}>Monthly</button>'
                   f'<button type="button" class="pkg-billing-btn" data-billing="y" aria-pressed="false"><span {T("posp.billing.y", "Yearly", "වාර්ෂිකව")}>Yearly</span></button></div>')
    out.append('</header><ul class="pos-plan-grid pkg-grid" role="list">')
    for i, k in enumerate(TIERS):
        p = PACKAGES[k]
        feat = ' is-featured' if 'badge' in p else ''
        badge = t('span', f'posp.{k}.badge', *p['badge'], cls='pos-plan-badge') if 'badge' in p else ''
        pr = PRICES[k]
        if k == 'enterprise':
            price = f'<p class="pkg-price"><strong {T("posp.price.custom", "Custom", "අභිරුචි")}>Custom</strong></p>'
        elif pr['m'] is None:
            price = f'<p class="pkg-price"><strong class="pkg-price-tbd" {T("posp.price.request", "Price on request", "මිල ඉල්ලීමෙන්")}>Price on request</strong></p>'
        elif pr['m'] == 0:
            price = f'<p class="pkg-price"><strong>Rs 0</strong> <span {T("posp.price.forever", "free, no time limit", "නොමිලේ, කාල සීමාවක් නැත")}>free, no time limit</span></p>'
        else:
            price = (f'<p class="pkg-price"><strong><span data-price-m="Rs {fmt(pr["m"])}" data-price-y="Rs {fmt(pr["y"])}">Rs {fmt(pr["m"])}</span></strong> '
                     f'<span class="pkg-per" data-per-m="/ month" data-per-y="/ year" {T("posp.price.perM", "/ month", "/ මසකට")}>/ month</span></p>')
        cta_kind = 'primary' if feat else 'outline'
        out.append(f'<li data-reveal data-reveal-delay="{i*80}"><article class="pos-plan pkg{feat}" data-plan="{k}" aria-labelledby="pkg-{k}-title">{badge}'
                   + t('h3', f'posp.{k}.name', *TIER_NAMES[k], cls='pos-plan-title', extra=f'id="pkg-{k}-title"')
                   + t('p', f'posp.{k}.tag', *p['tag'], cls='pos-plan-sub')
                   + price
                   + t('p', f'posp.{k}.limits', *p['limits'], cls='pkg-limits')
                   + t('p', f'posp.{k}.intro', *p['intro'], cls='pkg-intro')
                   + '<ul class="pos-plan-list" role="list">'
                   + ''.join(f'<li>{CHECK}<span {T(f"posp.{k}.f{j}", en, si)}>{e(en)}</span></li>' for j, (en, si) in enumerate(p['feats']))
                   + '</ul><div class="pos-plan-cta">'
                   + btn('#pos-hardware', f'posp.{k}.cta', *p['cta'], kind=cta_kind, extra=f'data-pick-plan="{k}"')
                   + '</div></article></li>')
    out.append('</ul>')

    # comparison table
    head = '<tr><th scope="col"><span class="sr-only" ' + T('posp.cmp.feature', 'Feature', 'විශේෂාංගය') + '>Feature</span></th>' + ''.join(
        f'<th scope="col" {T(f"posp.{k}.name", *TIER_NAMES[k])}>{e(TIER_NAMES[k][0])}</th>' for k in TIERS) + '</tr>'
    rows, sec = [], 0
    for idx, (label, vals) in enumerate(COMPARE):
        if vals is None:
            sec += 1
            rows.append(f'<tr class="pkg-cmp-group"><th scope="rowgroup" colspan="5" {T(f"posp.cmp.g{sec}", *label)}>{e(label[0])}</th></tr>')
            continue
        cells = []
        for ti, v in enumerate(vals):
            if v is True:
                cells.append(f'<td>{YES}<span class="sr-only" data-i18n="posp.tier.yes">Included</span></td>')
            elif v is False:
                cells.append(f'<td>{NO}<span class="sr-only" data-i18n="posp.tier.no">Not included</span></td>')
            else:
                cells.append(f'<td {T(f"posp.cmp.r{idx}.v{ti}", *v)}>{e(v[0])}</td>')
        rows.append(f'<tr><th scope="row" {T(f"posp.cmp.r{idx}.t", *label)}>{e(label[0])}</th>' + ''.join(cells) + '</tr>')
    out.append('<details class="pkg-compare" data-reveal><summary><span ' + T('posp.cmp.open', 'Compare all features', 'සියලු විශේෂාංග සසඳන්න') + '>Compare all features</span>'
               '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>'
               f'<div class="pkg-cmp-scroll"><table class="pkg-cmp"><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div></details>')
    out.append('</div></section>')

    # ---------------- modules
    tier_label = {k: TIER_NAMES[k] for k in TIERS}
    out.append('<section id="pos-modules" class="pos-section pkg-modules" aria-labelledby="posModulesTitle"><div class="pos-section-head pos-section-head-left" data-reveal>'
               + t('p', 'posp.mod.kicker', 'Modules', 'මොඩියුල', cls='pos-kicker')
               + t('h2', 'posp.mod.title', 'Switch on only what your business uses', 'ඔබේ ව්‍යාපාරය භාවිත කරන දේ පමණක් සක්‍රිය කරන්න', cls='pos-h2', extra='id="posModulesTitle" data-split data-split-scroll')
               + t('p', 'posp.mod.lead', 'Every till has the same core. Our team switches modules on for your shop from our control panel, so your staff only see what they need.',
                   'සෑම ටිල් එකකටම එකම මූලික කොටස ඇත. අපේ කණ්ඩායම අපේ පාලක පුවරුවෙන් ඔබේ කඩයට මොඩියුල සක්‍රිය කරයි, එබැවින් ඔබේ කාර්ය මණ්ඩලයට පෙනෙන්නේ අවශ්‍ය දේ පමණි.', cls='pos-section-lead')
               + '</div>')
    for g, mods in MODULES:
        out.append('<div class="pkg-mod-group" data-reveal>' + t('h3', f'posp.mod.g.{g}', *GROUPS[g], cls='pkg-mod-group-title') + '<ul class="pkg-mod-grid" role="list">')
        for code, tier, name, desc in mods:
            out.append(f'<li class="pkg-mod" data-module="{code}">' + t('h4', f'posp.mod.{code}.t', *name) + t('p', f'posp.mod.{code}.d', *desc)
                       + f'<span class="pkg-mod-tier is-{tier}"><span {T("posp.mod.from", "From", "සිට")}>From</span> <span data-i18n="posp.{tier}.name">{e(tier_label[tier][0])}</span></span></li>')
        out.append('</ul></div>')
    name_of = {code: name for _, mods in MODULES for code, _, name, _ in mods}
    out.append('<div class="pkg-industries" data-reveal>' + t('h3', 'posp.mod.packs', 'Industry packs in Plus', 'Plus හි ක්ෂේත්‍ර පැකේජ', cls='pkg-mod-group-title') + '<ul class="pkg-pack-grid" role="list">')
    for code, name, mods in INDUSTRIES:
        out.append(f'<li class="pkg-pack">' + t('h4', f'posp.pack.{code}', *name) + '<ul role="list">'
                   + ''.join(f'<li data-i18n="posp.mod.{m}.t">{e(name_of[m][0])}</li>' for m in mods) + '</ul></li>')
    out.append('</ul></div></section>')

    # ---------------- hardware + builder
    out.append('<section id="pos-hardware" class="pos-section pkg-hw" aria-labelledby="posHwTitle"><div class="pos-section-head pos-section-head-left" data-reveal>'
               + t('p', 'posp.hw.kicker', 'Hardware', 'දෘඩාංග', cls='pos-kicker')
               + t('h2', 'posp.hw.title', 'Counter hardware that works with Citadel POS', 'Citadel POS සමඟ ක්‍රියා කරන කවුන්ටර දෘඩාංග', cls='pos-h2', extra='id="posHwTitle" data-split data-split-scroll')
               + t('p', 'posp.hw.lead', 'Use what you already have, or add items to your list and we will quote a full kit with your package.',
                   'ඔබ සතු දේ භාවිත කරන්න, නැතහොත් අයිතම ඔබේ ලැයිස්තුවට එක් කරන්න, අපි ඔබේ පැකේජය සමඟ සම්පූර්ණ කට්ටලයක් සඳහා මිල ගණනක් දෙන්නෙමු.', cls='pos-section-lead')
               + '</div><ul class="pkg-hw-grid" role="list">')
    for i, (code, name, desc, icon) in enumerate(HARDWARE):
        out.append(f'<li class="pkg-hw-item" data-reveal data-reveal-delay="{(i % 4) * 60}"><span class="pkg-hw-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg></span>'
                   + t('h3', f'posp.hw.{code}.t', *name) + t('p', f'posp.hw.{code}.d', *desc)
                   + f'<button type="button" class="pkg-hw-add" data-hw="{code}" aria-pressed="false"><span class="pkg-hw-add-off" {T("posp.hw.add", "Add to my list", "මගේ ලැයිස්තුවට එක් කරන්න")}>Add to my list</span>'
                   f'<span class="pkg-hw-add-on" {T("posp.hw.added", "Added", "එක් කළා")}>Added</span></button></li>')
    out.append('</ul>')
    out.append('<div class="pkg-builder" data-reveal><div class="pkg-builder-text">'
               + t('strong', 'posp.b.title', 'Your list', 'ඔබේ ලැයිස්තුව')
               + f'<p class="pkg-builder-sum"><span {T("posp.b.package", "Package:", "පැකේජය:")}>Package:</span> <span class="pkg-builder-plan" data-i18n="posp.b.none">Not chosen yet</span>'
               + f' · <span {T("posp.b.hardware", "Hardware:", "දෘඩාංග:")}>Hardware:</span> <span class="pkg-builder-hw" {T("posp.b.none", "Not chosen yet", "තවම තෝරා නැත")}>Not chosen yet</span></p></div>'
               + '<div class="pkg-builder-actions">'
               + f'<a class="roll-btn roll-btn-primary pkg-builder-send" href="https://wa.me/94762441238" target="_blank" rel="noopener noreferrer"><span class="roll-btn-inner"><span class="roll-btn-label" {T("posp.b.send", "Send my list on WhatsApp", "මගේ ලැයිස්තුව WhatsApp හි යවන්න")}>Send my list on WhatsApp</span><span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="posp.b.send">Send my list on WhatsApp</span></span>{ARROW}</a>'
               + f'<a class="roll-btn roll-btn-outline" href="contact.html?service=pos"><span class="roll-btn-inner"><span class="roll-btn-label" {T("posp.b.contact", "Contact us", "අප අමතන්න")}>Contact us</span><span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="posp.b.contact">Contact us</span></span>{ARROW}</a>'
               + '</div></div></section>')
    # strings used by js/pos-packages.js
    T('posp.b.msgHello', 'Hello Citadel IT Solutions, I would like a quote for Citadel POS.', 'ආයුබෝවන් Citadel IT Solutions, මට Citadel POS සඳහා මිල ගණනක් අවශ්‍යයි.')
    T('posp.b.msgPackage', 'Package', 'පැකේජය'); T('posp.b.msgHardware', 'Hardware', 'දෘඩාංග')
    T('posp.price.perY', '/ year', '/ වසරකට')
    return ''.join(out)
