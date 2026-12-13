/* ==========================================================================
   CITADEL POS PAGE — TRANSLATIONS (js/pos-i18n.js)
   Must load AFTER js/translations.js and BEFORE js/app.js.
   Defines posx.* copy for English (en) and Sinhala (si).
   ========================================================================== */
(function () {
  'use strict';

  var root = window.EXACT_SITE_TRANSLATIONS = window.EXACT_SITE_TRANSLATIONS || { en: {}, si: {} };

  root.en = root.en || {};
  root.si = root.si || {};

  root.en.pageTitles = root.en.pageTitles || {};
  if (!root.en.pageTitles.pos) {
    root.en.pageTitles.pos = 'Citadel POS | Point of Sale by Citadel IT Solutions';
  }

  root.si.pageTitles = root.si.pageTitles || {};
  if (!root.si.pageTitles.pos) {
    root.si.pageTitles.pos = 'Citadel POS | Citadel IT Solutions විසින් විකුණුම් පද්ධතිය';
  }

  root.en.posx = {
    hero: {
      l1: 'Faster checkout.',
      l2: 'Smarter stock.',
      l3: 'One cloud POS.',
      lead: 'Citadel POS pairs smart terminals with a cloud back-office, so every sale, stock count and branch report stays in sync.',
      cta1: 'Book a free demo',
      cta2: 'See how it works',
      seePlans: 'See plans',
      builtFor: 'Built for',
      ind: [
        'Retail',
        'Restaurants',
        'Pharmacies',
        'Fashion',
        'Supermarkets'
      ],
      sceneLabel: 'Interactive 3D POS terminal',
      demoBtn: 'Run a demo order',
      hint: 'Drag to rotate · tap the screen to ring up a sale'
    },
    chips: {
      offline: 'Offline-ready',
      tap: 'Tap to pay',
      sync: 'Cloud sync',
      print: 'Instant receipts'
    },
    why: {
      title: 'Built for the counter. Ready to scale.',
      f1t: 'Fast checkout',
      f1d: 'Scan, tap, done. A clean screen your team learns quickly.',
      f2t: 'Live stock',
      f2d: 'See stock across every branch, with low-stock alerts.',
      f3t: 'Clear reports',
      f3d: 'Sales, margins and staff performance in one dashboard, on any device.',
      f4t: 'Keeps selling offline',
      f4d: 'If the internet drops, sales continue and sync when it returns.'
    },
    how: {
      title: 'Live in three steps',
      s1t: 'Tell us about your shop',
      s1d: 'Branches, products and payment types.',
      s2t: 'We set everything up',
      s2d: 'Terminals, products and staff accounts, ready to use.',
      s3t: 'Start selling',
      s3d: 'Staff training and support from day one.'
    },
    inc: {
      title: 'Everything you need at the counter',
      lead: 'One package. One team to call.',
      list: [
        'Smart POS terminal',
        'Receipt printer & cash drawer',
        'Barcode scanner',
        'Cloud back-office',
        'Setup & staff training',
        'Local support'
      ]
    },
    plans: {
      title: 'Choose the Right POS System for Your Business',
      lead: 'From offline reliability to cloud-powered scalability — the perfect solution for every business size.',
      viewMore: 'View More',
      helpTitle: 'Not sure which plan fits your business?',
      helpText: "Talk to us and we'll recommend one.",
      whatsapp: 'Chat on WhatsApp',
      desktop: {
        title: 'Desktop POS',
        sub: 'Simple. Powerful. Offline Ready.',
        f0: '100% offline operation',
        f1: 'Built-in AI Chatbot support',
        f2: 'Perfect for retail & groceries',
        f3: 'Lifetime software warranty',
        srSuffix: ' - Desktop POS'
      },
      cloud: {
        badge: 'HIGHEST SELLING',
        title: 'Cloud-Based POS',
        sub: 'Smart. Scalable. Supercharged.',
        f0: '100% cloud-powered',
        f1: 'Multi-branch management',
        f2: 'Super Power AI Agent',
        f3: 'Free lifetime updates',
        srSuffix: ' - Cloud-Based POS'
      },
      hybrid: {
        title: 'Desktop + Cloud POS',
        sub: 'The Best of Both Worlds.',
        f0: 'Local + Cloud operation',
        f1: 'Mobile access anywhere',
        f2: 'AI Chatbot & Smart Agent',
        f3: 'Free service & support',
        srSuffix: ' - Desktop + Cloud POS'
      }
    },
    pricing: {
      title: 'Payment plans',
      lead: 'Simple monthly billing for Citadel POS. Switch to yearly and get two months free.',
      switchLabel: 'Billing period',
      monthly: 'Monthly',
      yearly: 'Yearly',
      yearlyHint: '2 months free',
      perMonth: '/ month',
      perYear: '/ year',
      cta: 'Get started',
      note: 'Prices are indicative. Hardware and one-time setup are quoted separately.',
      starter: {
        title: 'Starter',
        sub: 'For one shop with one till.',
        f0: '1 outlet',
        f1: '1 till',
        f2: 'Offline billing',
        f3: 'Stock control',
        f4: 'Daily reports',
        f5: 'Phone and WhatsApp support',
        srSuffix: ' - Starter plan'
      },
      business: {
        badge: 'Most popular',
        title: 'Business',
        sub: 'For a growing shop.',
        f0: '1 outlet',
        f1: 'Up to 3 tills',
        f2: 'Everything in Starter',
        f3: 'Cloud backup',
        f4: 'Owner dashboard on phone',
        f5: 'Customers and credit',
        srSuffix: ' - Business plan'
      },
      enterprise: {
        title: 'Enterprise',
        sub: 'For several branches.',
        f0: 'Up to 5 outlets',
        f1: 'Unlimited tills',
        f2: 'Everything in Business',
        f3: 'Multi-branch reports',
        f4: 'Industry module setup',
        f5: 'Priority support',
        srSuffix: ' - Enterprise plan'
      }
    }
  };

  root.si.posx = {
    hero: {
      l1: 'වේගවත් බිල්පත්.',
      l2: 'ස්මාර්ට් තොග පාලනය.',
      l3: 'එක් Cloud POS පද්ධතියකින්.',
      lead: 'Citadel POS ස්මාර්ට් ටර්මිනල් සහ Cloud පසු-කාර්යාලය එක් කරමින් සෑම විකුණුමක්ම, තොග ගණනක්ම සහ ශාඛා වාර්තාවක්ම සජීවීව සමමුහුර්ත කරයි.',
      cta1: 'නොමිලේ Demo එකක් වෙන්කරන්න',
      cta2: 'ක්‍රියාත්මක වන ආකාරය බලන්න',
      seePlans: 'සැලසුම් බලන්න',
      builtFor: 'විශේෂයෙන් නිමවා ඇත්තේ',
      ind: [
        'සිල්ලර වෙළඳසැල්',
        'ආපනශාලා',
        'ඖෂධසැල්',
        'විලාසිතා වෙළඳසැල්',
        'සුපිරි වෙළඳසැල්'
      ],
      sceneLabel: 'අන්තර්ක්‍රියාකාරී 3D POS ටර්මිනලය',
      demoBtn: 'ආදර්ශ ඇණවුමක් ක්‍රියාත්මක කරන්න',
      hint: 'කරකවා බැලීමට අදින්න · විකුණුමක් එක් කිරීමට තිරය මත ස්පර්ශ කරන්න'
    },
    chips: {
      offline: 'Offline ක්‍රියාකාරී',
      tap: 'Tap කර ගෙවන්න',
      sync: 'Cloud සමමුහුර්තකරණය',
      print: 'ක්ෂණික රිසිට්පත්'
    },
    why: {
      title: 'කවුන්ටරයට ගැලපේ. ව්‍යාපාරය සමඟ වර්ධනය වේ.',
      f1t: 'වේගවත් බිල්පත් නිකුතුව',
      f1d: 'ස්කෑන් කරන්න, ටැප් කරන්න, අවසන්. ඔබේ කණ්ඩායමට ඉක්මනින් හුරුවිය හැකි සරල තිරය.',
      f2t: 'සජීවී තොග පාලනය',
      f2d: 'සෑම ශාඛාවකම තොග ප්‍රමාණයන් සහ අඩු තොග ඇඟවීම් එසැණින් බලන්න.',
      f3t: 'පැහැදිලි වාර්තා',
      f3d: 'විකුණුම්, ලාභ ආන්තික සහ කාර්ය මණ්ඩල කාර්යසාධනය ඕනෑම උපාංගයකින් එකම පුවරුවක.',
      f4t: 'අන්තර්ජාලය නැතිවත් විකුණුම්',
      f4d: 'අන්තර්ජාල සබඳතාව බිඳ වැටුණත් විකුණුම් අඛණ්ඩව සිදුවන අතර සබඳතාව ආ විගස සමමුහුර්ත වේ.'
    },
    how: {
      title: 'පියවර තුනකින් සජීවී වන්න',
      s1t: 'ඔබේ වෙළඳසැල ගැන අපට කියන්න',
      s1d: 'ශාඛා, නිෂ්පාදන සහ ගෙවීම් ක්‍රම.',
      s2t: 'අපි සියල්ල සූදානම් කරමු',
      s2d: 'ටර්මිනල්, නිෂ්පාදන නාමාවලිය සහ කාර්ය මණ්ඩල ගිණුම් භාවිතයට සූදානම්.',
      s3t: 'විකුණුම් අරඹන්න',
      s3d: 'පළමු දිනයේ සිටම කාර්ය මණ්ඩල පුහුණුව සහ සහාය.'
    },
    inc: {
      title: 'කවුන්ටරයට අවශ්‍ය සියල්ල එකම තැනින්',
      lead: 'එක් පැකේජයක්. සියලු සහාය එකම කණ්ඩායමකින්.',
      list: [
        'ස්මාර්ට් POS ටර්මිනලය',
        'රිසිට්පත් ප්‍රින්ටරය සහ මුදල් ලාච්චුව',
        'බාර්කෝඩ් ස්කෑනරය',
        'Cloud පසු-කාර්යාල පද්ධතිය',
        'ස්ථාපනය සහ කාර්ය මණ්ඩල පුහුණුව',
        'දේශීය තාක්ෂණික සහාය'
      ]
    },
    /* Sinhala draft for native review */
    plans: {
      title: 'ඔබේ ව්‍යාපාරයට ගැලපෙන POS පද්ධතිය තෝරන්න',
      lead: 'අන්තර්ජාලය නොමැතිව ක්‍රියාත්මක වීමේ සිට Cloud පරිමාණය දක්වා — සෑම ව්‍යාපාර ප්‍රමාණයකටම සුදුසු විසඳුම.',
      viewMore: 'වැඩි විස්තර',
      helpTitle: 'ඔබේ ව්‍යාපාරයට ගැලපෙන සැලැස්ම කුමක්දැයි විශ්වාස නැද්ද?',
      helpText: 'අප සමඟ කතා කරන්න; අපි ඔබට සුදුසුම සැලැස්ම නිර්දේශ කරන්නෙමු.',
      whatsapp: 'WhatsApp හරහා කතා කරන්න',
      desktop: {
        title: 'Desktop POS',
        sub: 'සරලයි. බලවත්. Offline සූදානම්.',
        f0: '100% අන්තර්ජාලය නොමැතිව ක්‍රියාකාරී',
        f1: 'බිල්ට්-ඉන් AI Chatbot සහාය',
        f2: 'සිල්ලර වෙළඳසැල් සහ ග්‍රොසරි සඳහා පරිපූර්ණයි',
        f3: 'ජීවිත කාලය පුරා මෘදුකාංග වගකීම',
        srSuffix: ' - Desktop POS'
      },
      cloud: {
        badge: 'වැඩිම අලෙවිය',
        title: 'Cloud-Based POS',
        sub: 'ස්මාර්ට්. පරිමාණ කළ හැකි. අධිබලැති.',
        f0: '100% Cloud බලගැන්වූ පද්ධතිය',
        f1: 'බහු-ශාඛා කළමනාකරණය',
        f2: 'Super Power AI නියෝජිතයා',
        f3: 'නොමිලේ ජීවිත කාලීන යාවත්කාලීන කිරීම්',
        srSuffix: ' - Cloud-Based POS'
      },
      hybrid: {
        title: 'Desktop + Cloud POS',
        sub: 'දෙඅංශයේම හොඳම විශේෂාංග එකට.',
        f0: 'Local + Cloud ක්‍රියාකාරිත්වය',
        f1: 'ඕනෑම තැනක සිට ජංගම ප්‍රවේශය',
        f2: 'AI Chatbot සහ Smart Agent',
        f3: 'නොමිලේ සේවා සහ තාක්ෂණික සහාය',
        srSuffix: ' - Desktop + Cloud POS'
      }
    },
    /* Sinhala draft for native review */
    pricing: {
      title: 'ගෙවීම් සැලසුම්',
      lead: 'Citadel POS සඳහා සරල මාසික ගෙවීම්. වාර්ෂික ගෙවීමට මාරු වන්න, මාස දෙකක් නොමිලේ.',
      switchLabel: 'ගෙවීම් කාලය',
      monthly: 'මාසික',
      yearly: 'වාර්ෂික',
      yearlyHint: 'මාස 2ක් නොමිලේ',
      perMonth: '/ මාසයකට',
      perYear: '/ වසරකට',
      cta: 'ආරම්භ කරන්න',
      note: 'මිල ගණන් ඇස්තමේන්තුගත ය. උපකරණ සහ එක්වරක් සිදුකරන ස්ථාපනය වෙන වෙනම උපුටා දක්වනු ලැබේ.',
      starter: {
        title: 'Starter',
        sub: 'එක් වෙළඳසැලක් සහ එක් ටිල් එකක් සඳහා.',
        f0: 'වෙළඳසැල් 1ක්',
        f1: 'ටිල් 1ක්',
        f2: 'අන්තර්ජාලය නොමැතිව බිල්පත් කිරීම',
        f3: 'තොග පාලනය',
        f4: 'දෛනික වාර්තා',
        f5: 'දුරකථන සහ WhatsApp සහාය',
        srSuffix: ' - Starter සැලැස්ම'
      },
      business: {
        badge: 'වඩාත් ජනප්‍රිය',
        title: 'Business',
        sub: 'වර්ධනය වන වෙළඳසැලක් සඳහා.',
        f0: 'වෙළඳසැල් 1ක්',
        f1: 'ටිල් 3ක් දක්වා',
        f2: 'Starter හි සියල්ල',
        f3: 'Cloud උපස්ථ',
        f4: 'දුරකථනයෙන් අයිතිකරු උපකරණ පුවරුව',
        f5: 'ගනුදෙනුකරුවන් සහ ණය',
        srSuffix: ' - Business සැලැස්ම'
      },
      enterprise: {
        title: 'Enterprise',
        sub: 'ශාඛා කිහිපයක් සහිත ව්‍යාපාර සඳහා.',
        f0: 'වෙළඳසැල් 5ක් දක්වා',
        f1: 'සීමා රහිත ටිල්',
        f2: 'Business හි සියල්ල',
        f3: 'බහු-ශාඛා වාර්තා',
        f4: 'කර්මාන්ත මොඩියුල ස්ථාපනය',
        f5: 'ප්‍රමුඛතා සහාය',
        srSuffix: ' - Enterprise සැලැස්ම'
      }
    }
  };
})();
