/* دادهٔ یکپارچهٔ نقشهٔ استدلال سیمرغ (۱۵ گره، ۱۸ یال، ۳ حدّ استعاره و ۲۳ کارت قدم امن) */
(function () {
  "use strict";

  var STAGES = [
    { k: "estare",   t: "چارچوب", d: "میز بازی و قواعد هماهنگی — زبانی برای فهم مکانیزم‌ها", href: "../sim.html" },
    { k: "edea",     t: "ادعا",   d: "پنج گزاره‌ای که تحلیل روی آن‌ها ایستاده", href: "../index.html" },
    { k: "shahed",   t: "شواهد",  d: "۸۴ ادعا، با منبع، ردهٔ اعتبار و شرط ابطال", href: "data.html#tab-claims" },
    { k: "momayezi", t: "ممیزی",  d: "کجا سست هستیم، کجا مناقشه هست و از کی عقب مانده‌ایم", href: "data.html#tab-audit" },
    { k: "konesh",   t: "کنش",    d: "برای ۲۳ قشر و تخصص، کوچک‌ترین قدم امن و ممکن", href: "gam.html" }
  ];

  var LAYERS = [
    { n: 0, t: "چارچوب و ادعای مرکزی" },
    { n: 1, t: "پنج گزارهٔ اصلی" },
    { n: 2, t: "زیرساختِ روش‌شناختی" },
    { n: 3, t: "کنش و سناریو" },
    { n: 4, t: "وضعیتِ به‌روزرسانی" }
  ];

  var NODES = [
    { id: "M", L: 3, st: "estare", x: 540, y: 52,  t: "زبانِ مشترکِ غیرحزبی", s: "نماد همبستگی بدون فردمحوری",
      d: "واژگان و نمادهای مدنی که از هیچ حزب یا جناحی وام گرفته نشده‌اند. کارش ایجاد نقطهٔ کانونی و به‌یادماندن است، نه اثبات علمی.",
      href: "../birds.html", claims: ["secularism-survey"] },
    { id: "A", L: 0, st: "estare", x: 540, y: 142, t: "مدلِ میزِ مافیا", s: "بازیِ هماهنگی",
      d: "ایرانِ امروز به‌مثابهٔ یک بازی هماهنگی: اقلیتی شب بیدارند و همدیگر را می‌شناسند؛ اکثریت روز بیدارند اما به‌خاطر سانسور نمی‌دانند چند نفر مثل خودشان فکر می‌کنند.",
      href: "../sim.html", claims: ["preference-falsification", "coordination-game"] },
    { id: "B", L: 0, st: "edea", x: 540, y: 236, t: "ادعای مرکزی", s: "مسئله نبودِ گزینهٔ مشترک است",
      d: "سمتِ تقاضا تا حد زیادی روشن است؛ آنچه قفل ایجاد کرده نبودِ نهادها و میثاقِ ایجابیِ قابل اعتماد برای روز بعد است.",
      href: "../index.html", claims: ["secularism-survey", "coordination-game"] },
    { id: "C", L: 1, st: "shahed", x: 190, y: 352, t: "تقاضای تغییر", s: "۷۲٫۹٪ جدایی دین از حکومت",
      d: "از پیمایش رسمی که در هشت سال از ۳۰٫۷٪ به این عدد رسیده. پشتیبانِ «تقاضا» است، نه به‌تنهایی «آمادگی برای عمل پرخطر».",
      href: "data.html#c-secularism-survey", claims: ["secularism-survey", "preference-falsification"] },
    { id: "D", L: 1, st: "edea", x: 540, y: 352, t: "بازیِ هماهنگی", s: "نه بازیِ مجموع‌صفر",
      d: "هر کس وقتی حرکت می‌کند که ببیند بقیه هم همراهند و هزینهٔ فردی نابودکننده نیست. پس اولویت، شفافیت و نهادسازیِ مشترک است.",
      href: "data.html#c-coordination-game", claims: ["coordination-game", "preference-falsification", "coalition-size"] },
    { id: "G", L: 1, st: "momayezi", x: 890, y: 352, t: "آنچه نمی‌دانیم", s: "۳۷٪ برآورد + پساجنگ ۱۴۰۴", est: true,
      d: "بیش از یک‌سوم سطرها برآورد یا مدل تحلیلی‌اند و بخشی از فرض‌ها با جنگ ۱۴۰۴–۱۴۰۵ نیاز به بازبینی دارند. این شکاف صریح اعلام می‌شود.",
      href: "data.html#tab-audit", claims: ["tier:3"] },
    { id: "F", L: 1, st: "shahed", x: 420, y: 474, t: "خشونت‌پرهیزی", s: "۵۳٪ در برابر ۲۶٪",
      d: "در ۳۲۳ خیزشِ ۱۹۰۰–۲۰۰۶ (چنووث): ورود آسان‌تر یعنی جمعیت بیشتر و احتمال بالاترِ ریزش بدنه — هرچند در دههٔ اخیر زیر سرکوب دیجیتال نرخ موفقیت افت کرده.",
      href: "data.html#c-navco-success", claims: ["navco-success", "rule-35", "rule-35-inverse", "defection", "success-declining"] },
    { id: "E", L: 1, st: "edea", x: 660, y: 474, t: "هزینهٔ ماندن", s: "فرسایشِ خاموش", est: true,
      d: "تداوم وضع موجود بی‌هزینه نیست: تورم مزمن، افت جمعیت دانشجویی، پیری جمعیت و فرسایش آبخوان‌ها هر سال هزینه می‌سازند.",
      href: "data.html#c-cost-status-quo", claims: ["cost-status-quo", "braindrain", "gdp-capita", "inflation", "population"] },
    { id: "O", L: 4, st: "momayezi", x: 975, y: 474, t: "وضعیتِ به‌روزرسانی", s: "پایشِ شکاف‌ها",
      d: "سند تا کجا را پوشش داده، چه رویدادهایی تازه اضافه شده (مانند جنگ ۱۴۰۴ و آبان ۹۸) و کجاها در نوبت تکمیل‌اند.",
      href: "data.html#tab-audit", claims: ["war-1404"] },
    { id: "L", L: 3, st: "konesh", x: 190, y: 600, t: "۲۳ کارتِ قدمِ امن", s: "۲۳ قشر و تخصص",
      d: "برای هر قشر و تخصص، کوچک‌ترین قدم امن و ممکن — متصل به ۱۵ صندلی لایهٔ ۴ و همیاری محلی.",
      href: "gam.html#who", claims: ["page:gam.html"] },
    { id: "N", L: 3, st: "edea", x: 655, y: 596, t: "۵ مسیر و مدل هزینه", s: "میثاقی · گسست · خشونت · ماندن · جنگ", est: true,
      d: "مقایسهٔ مرتبهٔ بزرگیِ هزینهٔ انسانی و اقتصادی در مسیرهای مختلف، همراه با نقد ۹ جناح رقیب.",
      href: "../transitions.html#tab-paths", claims: ["cost-covenant", "cost-rupture", "cost-violence", "cost-status-quo", "deaths", "transition-models", "plan-90-9-600"] },
    { id: "I", L: 2, st: "momayezi", x: 880, y: 612, t: "دفترِ ممیزی", s: "اعتراف به نقاط ضعف",
      d: "فهرستِ ۸ یافتهٔ سستِ خودِ پروژه به ترتیب شدت — تا خواننده دقیقاً بداند کجا باید شکاک‌تر باشد.",
      href: "data.html#tab-audit", claims: ["contested"] },
    { id: "H", L: 2, st: "shahed", x: 500, y: 722, t: "دیتاستِ باز", s: "۸۴ ادعا + شرط ابطال",
      d: "هر عدد یک ردیفِ مستند در JSON باز است با منبع، ردهٔ اعتبار (۱ تا ۳) و شرط ابطالِ صریح.",
      href: "data.html#tab-claims", claims: ["all"] },
    { id: "K", L: 2, st: "momayezi", x: 905, y: 742, t: "بازرس شهروندی", s: "بازرسی‌پذیر، نه ادعای بی‌طرفی",
      d: "به‌جای ادعای بی‌طرفی مطلق، هر خواننده می‌تواند هر ادعا را در ۴ گام بازرسی و رد یا اصلاح کند.",
      href: "data.html#tab-inspect", claims: [] },
    { id: "J", L: 2, st: "shahed", x: 215, y: 800, t: "مدل ≠ پیش‌بینی", s: "تفکیکِ ردهٔ شاهد",
      d: "تفکیک روشن میان 🟢 اندازه‌گیری و سند اولیه، 🟡 پژوهش و گزارش ثانویه، و 🔵 مدل تحلیلی.",
      href: "data.html#tab-claims", claims: ["topic:model"] }
  ];

  var EDGE_TYPES = { nar: "روایت", inf: "استنتاج", ev: "شاهد", aud: "ممیزی", act: "کنش" };
  var EDGES = [
    ["M", "A", "nar", "نماد مدنی → چارچوب بازی"],
    ["A", "B", "nar", "چارچوب → ادعای مرکزی"],
    ["B", "C", "ev",  "ادعا → شاهد تقاضا"],
    ["B", "D", "inf", "ادعا → نظریهٔ هماهنگی"],
    ["B", "G", "aud", "ادعا → آنچه نمی‌دانیم"],
    ["C", "H", "ev",  "شاهد → دیتاست باز"],
    ["D", "F", "inf", "نظریهٔ بازی → شاهد تجربی"],
    ["D", "E", "inf", "نظریهٔ بازی → هزینهٔ ماندن"],
    ["E", "N", "inf", "هزینه → ۵ مسیر گذار"],
    ["F", "L", "act", "شاهد → کارت قدم امن"],
    ["C", "L", "act", "شاهد → کنش عمومی"],
    ["G", "I", "aud", "شکاف → دفتر ممیزی"],
    ["G", "O", "aud", "شکاف → وضعیت به‌روزرسانی"],
    ["H", "I", "aud", "دیتاست → ممیزی"],
    ["J", "H", "ev",  "تفکیک رده → دیتاست"],
    ["H", "K", "aud", "دیتاست → بازرس شهروندی"],
    ["N", "H", "ev",  "سناریوها → ردیف‌های مدل"],
    ["L", "H", "ev",  "۲۳ کارت → شواهد پشتیبان"]
  ];

  var LIMITS = [
    { t: "مدلِ میزِ مافیا",
      breaks: "در مافیا دو جناحِ یکدست با شب و روزِ کوتاه وجود دارد؛ در واقعیت کارتل‌ها منافع متعارض دارند، سانسور ۲۴ساعته است و یک انسان هم‌زمان چند نقش دارد.",
      holds: "فقط برای فهمِ عدم‌تقارن اطلاعات (اقلیتِ هماهنگ در برابر اکثریتِ پراکنده)." },
    { t: "همبستگیِ سی مرغ",
      breaks: "استعارهٔ همبستگیِ افقی به‌تنهایی تعارضِ منافع طبقاتی، قومی یا حزبی را حل نمی‌کند.",
      holds: "برای رد کردنِ منجی‌گرایی و یادآوری اینکه امنیتِ شبکه در افقی‌بودن آن است." },
    { t: "بازیِ هماهنگی",
      breaks: "فرض می‌کند همهٔ ناراضیان یک هدف مشترک دارند؛ در حالی که بدون میثاقِ حداقلی و قانون اساسی ساده، ترس از فردا خودِ قفل است.",
      holds: "برای توضیح اینکه چرا سانسور و قطع اینترنت هدف اول هر نظام اقتدارگراست." }
  ];

  /* ALL 23 ACTION CARDS (synced with gam.html) */
  var GAM_CARDS = [
    "kasb", "kargar", "moallem", "darman", "daneshjoo", "ranande",
    "karmand", "niroo", "pooldar", "faghir", "bisavad", "khanedar",
    "rohani", "vakil", "honar", "mohajer", "motekhases",
    "eqtesad", "mohandes", "bohran", "fanavar", "maddkar", "natars"
  ];

  function resolve(node, claims) {
    var out = [], seen = {};
    (node.claims || []).forEach(function (spec) {
      var list = [];
      if (spec === "all") list = claims;
      else if (spec === "contested") list = claims.filter(function (c) { return c.contested; });
      else if (spec.indexOf("tier:") === 0) {
        var tr = Number(spec.slice(5));
        list = claims.filter(function (c) { return c.tier === tr; });
      } else if (spec.indexOf("topic:") === 0) {
        var tp = spec.slice(6);
        list = claims.filter(function (c) { return c.topic === tp; });
      } else if (spec.indexOf("page:") === 0) {
        var pg = spec.slice(5);
        list = claims.filter(function (c) { return (c.where || []).some(function (w) { return w.indexOf(pg) === 0; }); });
      } else {
        list = claims.filter(function (c) { return c.id === spec; });
      }
      list.forEach(function (c) { if (!seen[c.id]) { seen[c.id] = true; out.push(c); } });
    });
    return out;
  }

  function nodesFor(claim) {
    return NODES.filter(function (n) {
      return (n.claims || []).some(function (spec) {
        if (spec === "all") return false;
        if (spec === "contested") return Boolean(claim.contested);
        if (spec.indexOf("tier:") === 0) return claim.tier === Number(spec.slice(5));
        if (spec.indexOf("topic:") === 0) return claim.topic === spec.slice(6);
        if (spec.indexOf("page:") === 0) return (claim.where || []).some(function (w) { return w.indexOf(spec.slice(5)) === 0; });
        return spec === claim.id;
      });
    });
  }

  var _cache = null;
  function load() {
    if (_cache) return _cache;
    _cache = fetch("files/claims-dataset.json").then(function (r) { return r.json(); });
    return _cache;
  }

  window.SimorghArg = {
    STAGES: STAGES, LAYERS: LAYERS, NODES: NODES, EDGES: EDGES,
    EDGE_TYPES: EDGE_TYPES, LIMITS: LIMITS, GAM_CARDS: GAM_CARDS,
    resolve: resolve, nodesFor: nodesFor, load: load
  };
})();
