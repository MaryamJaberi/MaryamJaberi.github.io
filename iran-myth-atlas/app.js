// =========================================================================
// اطلس قصه‌های کهن جهان — نسخه ۴ (بازطراحی کامل محصول و تجربه کاربری)
// Product Vision: «شجره‌نامه زنده قصه‌های بشر — از نخستین سرچشمه تا امروز»
// =========================================================================

let DATA = null;
let activeCat = 'all';
let activeStoryId = null;
let activeStoryStage = 'map'; // 'map' | 'funnel'
let activeJourneyStep = 0;
let activeIranEra = 5;
let selectedIranSite = 'SITE-DAMAVAND';
let iranPlayTimer = null;
let storyZoomBehavior = null;

// Editorial metadata for all 88 stories (Familiar Title, "Before" hook, Icon, Category, Featured)
const STORY_META = {
  'MYTH-0001': { title: 'فریدون و ضحاک', hook: 'قبلاً: ایندرا (هند)، تارحونت (هیتی)، مردوک، زئوس', icon: '🐉', cat: 'iran', featured: true, img: 'img/dragon_journey.jpg' },
  'MYTH-0002': { title: 'طوفان نوح و کشتی', hook: 'قبلاً: زیوسودرا (سومر)، گیلگمش، وَرجمکرد جمشید', icon: '🌊', cat: 'abrahamic', featured: true, img: 'img/flood_varjamkard.jpg' },
  'MYTH-0012': { title: 'سیاوش، یوسف و ابراهیم در آتش', hook: 'پاکدامنی (مصر ۱۲۰۰ پ.م.، یوسف، هیپولیتوس) + آزمون آتش (ابراهیم، سیتا)', icon: '🔥', cat: 'iran', featured: true, img: 'img/siavash_underworld.jpg' },
  'MYTH-0006': { title: 'اسفندیار رویین‌تن و آشیل', hook: 'همتاها: آشیل، بالدر (دارواش)، زیگفرید و کریشنا', icon: '🛡️', cat: 'iran', featured: true, img: 'img/invulnerable_hero.jpg' },
  'MYTH-0013': { title: 'موسی در سبد روی نیل', hook: 'قبلاً: سارگون اکدی (۲۳۰۰ پ.م.)، داراب شاهنامه، کارنا', icon: '🧺', cat: 'abrahamic' },
  'MYTH-0014': { title: 'رستم و سهراب', hook: 'همتاها: هیلدبراند ژرمن، کوخولین ایرلندی، ایلیا مورومتس', icon: '⚔️', cat: 'iran' },
  'MYTH-0016': { title: 'ادیپ، خواب فرعون (موسی) و خواب آستیاگ', hook: 'همتاها: خواب فرعون (موسی) و هرود، کوروش، ضحاک/فریدون و کریشنا', icon: '👁️', cat: 'heroes' },
  'MYTH-0017': { title: 'ادیسه هومر، گیلگمش و سندباد', hook: 'سفر آزمون‌ها: غول یک‌چشم و جادوگر در ادیسه، سندباد و هفت‌خوان', icon: '⛵', cat: 'heroes' },
  'MYTH-0030': { title: 'آدم و حوا و میوه ممنوعه', hook: 'قبلاً: باغ دیلمون (جناس دنده/زندگی سومر)، آداپا، مشی و مشیانه', icon: '🍎', cat: 'abrahamic' },
  'MYTH-0018': { title: 'معراج و ارداویراف‌نامه', hook: 'سفر به آسمان‌ها: ارداویراف ساسانی، اخنوخ، معراج و دانته', icon: '✨', cat: 'abrahamic' },
  'MYTH-0019': { title: 'منجی موعود و پایان زمان', hook: 'سوشیانت زرتشتی، ماشیح، بازگشت مسیح، مهدی، کالکی و مایتریا', icon: '🌅', cat: 'abrahamic' },
  'MYTH-0020': { title: 'سلیمان و جمشید', hook: 'فرمانروایی بر دیوان، تخت پرنده در باد، جام و انگشتر', icon: '👑', cat: 'iran' },
  'MYTH-0036': { title: 'هاروت و ماروت در بابل', hook: 'ریشه زبان‌شناختی مستقیم از خرداد و امرداد اوستایی!', icon: '🪽', cat: 'iran' },
  'MYTH-0021': { title: 'خضر و چشمه آب حیات', hook: 'تداوم جستجوی جاودانگی از گیلگمش تا اسکندرنامه و خضر', icon: '💧', cat: 'abrahamic' },
  'MYTH-0022': { title: 'وسوسه زرتشت، بودا و عیسی', hook: 'وعده پادشاهی جهان توسط اهریمن (وندیداد)، مارا و شیطان', icon: '⛰️', cat: 'abrahamic' },
  'MYTH-0023': { title: 'ایوب صبور و ایوب بابلی', hook: 'قبلاً: رنج انسان نیکوکار در الواح سومر و بابل (۱۳۰۰ پ.م.)', icon: '⚖️', cat: 'abrahamic' },
  'MYTH-0024': { title: 'یونس در شکم نهنگ', hook: 'همتا: هراکلس سه روز در شکم هیولای دریایی تروا', icon: '🐋', cat: 'abrahamic' },
  'MYTH-0025': { title: 'اصحاب کهف و خواب ۳۰۰ ساله', hook: 'همتاها: هفت خفته افسوس، اپیمنیدس یونان و اوراشیما تارو ژاپن', icon: '🕳️', cat: 'abrahamic' },
  'MYTH-0026': { title: 'برج بابل و پیدایش زبان‌ها', hook: 'قبلاً: حماسه سومری انمرکار (۲۱۰۰ پ.م.) و زیگورات بابل', icon: '🏛️', cat: 'abrahamic' },
  'MYTH-0027': { title: 'قربانی ابراهیم و فرود قوچ', hook: 'همتا: ایفیگنیا و آهو در یونان — پایان قربانی انسانی', icon: '🐏', cat: 'abrahamic' },
  'MYTH-0031': { title: 'قوم لوط و ستون نمک', hook: 'همتا: باوکیس و فیلمون اووید (آزمون مهمان‌نوازی) و تابوی نگاه', icon: '🧂', cat: 'abrahamic' },
  'MYTH-0032': { title: 'موسی و شکافتن دریای سرخ', hook: 'قبلاً: شکافتن آب دریاچه در پاپیروس وستکار مصر (۱۸۰۰ پ.م.)', icon: '🌊', cat: 'abrahamic' },
  'MYTH-0033': { title: 'سامسون و دلیله', hook: 'همتا: راز قدرت در تار موی ارغوانی شاه نیسوس یونانی', icon: '🦁', cat: 'abrahamic' },
  'MYTH-0034': { title: 'دانیال در چاه شیران و شوش', hook: 'پیوند مستقیم تاریخ ادیان با کاخ شوش ایران هخامنشی', icon: '🏛️', cat: 'iran' },
  'MYTH-0041': { title: 'استر و مردخای در شوش ایران', hook: 'دربار خشایارشا هخامنشی و پیوند ایران و سنت یهودی', icon: '👸', cat: 'iran' },
  'MYTH-0040': { title: 'لقمان حکیم، احیقار و ازوپ', hook: 'قبلاً: پاپیروس آرامی احیقار در عصر هخامنشی تا ازوپ و لقمان', icon: '📜', cat: 'abrahamic' },
  'MYTH-0035': { title: 'عزیر و زنده شدن پس از ۱۰۰ سال', hook: 'همتاها: حونی دایره‌کش (تلمود) و اصحاب کهف', icon: '⏳', cat: 'abrahamic' },
  'MYTH-0037': { title: 'صالح، ناقه و قوم ثمود', hook: 'پیوند باستان‌شناسی با شهر صخره‌ای مدائن صالح (حجر)', icon: '🐪', cat: 'abrahamic' },
  'MYTH-0038': { title: 'میکائیل و اژدهای هفت‌سر', hook: 'تداوم ۱۵۰۰ ساله لوتان هفت‌سر اوگاریت تا مکاشفه یوحنا', icon: '🗡️', cat: 'abrahamic' },
  'MYTH-0039': { title: 'مرگ و رستاخیز سه روزه', hook: 'بررسی علمی و تفکیک تفاوت‌ها با اینانا، یونس و اوزیریس', icon: '☀️', cat: 'abrahamic' },
  'MYTH-0028': { title: 'تولد شگفت‌انگیز پیامبران', hook: 'نور آسمانی در زرتشت، میترا، بودا و عیسی مسیح', icon: '🌟', cat: 'abrahamic' },
  'MYTH-0029': { title: 'داوود و جالوت', hook: 'پیروزی نوجوان هوشمند با فلاخن بر غول زره‌پوش', icon: '🎯', cat: 'abrahamic' },
  'MYTH-0042': { title: 'کشتی شبانه یعقوب با فرشته', hook: 'آزمون گذار کنار رودخانه، تغییر نام و لنگیدن', icon: '🌙', cat: 'abrahamic' },
  'MYTH-0043': { title: 'ایستادن خورشید در آسمان', hook: 'یوشع در شام در برابر به دام انداختن خورشید توسط مائویی (پلینزی)', icon: '🔆', cat: 'creation' },
  'MYTH-0015': { title: 'سد اسکندر و یأجوج و مأجوج', hook: 'همتاها: بند ضحاک در دماوند و زنجیر گرگ فنریر تا پایان زمان', icon: '🧱', cat: 'iran' },
  'MYTH-0004': { title: 'سفر به جهان مردگان و سووشون', hook: 'قبلاً: اینانا؛ همتا: سیاوش، اورفئوس و ایزاناگی ژاپن', icon: '🌿', cat: 'creation' },
  'MYTH-0005': { title: 'درخت زندگی و باغ عدن', hook: 'قبلاً: درخت آشوری، گئوکرنه ایران، ایگدراسیل و مایا', icon: '🌳', cat: 'creation' },
  'MYTH-0008': { title: 'هابیل و قابیل (برادران رقیب)', hook: 'همتاها: اوزیریس و ست، ایرج و سلم و تور، رموس و رومولوس', icon: '👥', cat: 'abrahamic' },
  'MYTH-0007': { title: 'پرومتئوس و دزدیدن آتش', hook: 'همتاها: ماتاریشوان هند، مائویی پلینزی و کایوت آمریکا', icon: '🔥', cat: 'heroes' },
  'MYTH-0003': { title: 'آفرینش جهان از آب و آشوب', hook: 'مصر (۲۴۰۰ پ.م.)، بابل، یونان، یوروبا و مائوری', icon: '🌌', cat: 'creation' },
  'MYTH-0009': { title: 'آفرینش انسان نخستین', hook: 'گِل سومر و مصر، گیاه ریواس ایران (مشی)، درخت نورس و ذرت مایا', icon: '🏺', cat: 'creation' },
  'MYTH-0010': { title: 'آفرینش از پیکر غول نخستین', hook: 'هم‌ریشگی پوروشای هند و یمیر نورس + تیامت و پانگو', icon: '🗿', cat: 'creation' },
  'MYTH-0011': { title: 'آرش کمانگیر و کاوه آهنگر', hook: 'مرزآفرینی از دماوند تا جیحون و قیام درفش کاویانی', icon: '🏹', cat: 'iran' },
  'MYTH-0044': { title: 'سیمرغ، ققنوس و پرنده بنو', hook: 'بنو (مصر ۲۳۰۰ پ.م.)، سئنه/سیمرغ ایران، ققنوس، گارودا و فنگ‌هوانگ', icon: '🦅', cat: 'iran' },
  'MYTH-0045': { title: 'ویس و رامین ↔ تریستان و ایزولد', hook: 'عاشقانه اشکانی ایران و شباهت حیرت‌انگیزش با رمانس اروپایی تریستان', icon: '💌', cat: 'folktales' },
  'MYTH-0046': { title: 'لیلی و مجنون ↔ رومئو و ژولیت', hook: 'قبلاً: پیراموس و تیسبه در بابل باستان تا نظامی گنجوی و شکسپیر', icon: '🌹', cat: 'folktales' },
  'MYTH-0047': { title: 'سیندرلا، ماه‌پیشانی و کفش گمشده', hook: 'قبلاً: رودوپیس (مصر)، یه‌شیان (چین ۸۵۰ م.)، ماه‌پیشانی ایران و گریم', icon: '👠', cat: 'folktales' },
  'MYTH-0048': { title: 'دیو و دلبر و کوپید و پسوخه', hook: 'همسر افسون‌شده: از ریگ‌ودا و روم باستان تا قصه‌های عامیانه ایران و فرانسه', icon: '🥀', cat: 'folktales' },
  'MYTH-0049': { title: 'آتلانتیس و شهرهای غرق‌شده', hook: 'آتلانتیس افلاطون، دوارکای هند و حافظه زیرآب‌رفتن واحه خلیج فارس', icon: '🌊', cat: 'creation' },
  'MYTH-0050': { title: 'پرواز به آسمان: کیکاووس و ایکاروس', hook: 'قبلاً: حماسه اتانا و عقاب در بابل (۲۰۰۰ پ.م.) ← تخت عقاب کیکاووس ← ایکاروس', icon: '🪶', cat: 'iran' },
  'MYTH-0051': { title: 'جعبه پاندورا و صندوق ممنوعه', hook: 'کوزه پاندورا در یونان و صندوقچه پیری اوراشیما تارو در ژاپن', icon: '📦', cat: 'creation' },
  'MYTH-0052': { title: 'نارسیسوس، لاله و پرِ سیاوشان', hook: 'رویش گل از خون و جان: پر سیاوشان ایران، شقایق آدونیس و نرگس یونان', icon: '🌷', cat: 'iran' },
  'MYTH-0053': { title: 'آمازون‌ها و گردآفرید شاهنامه', hook: 'کشف باستان‌شناسی زنان کماندار سکایی-ایرانی در پسِ اسطوره آمازون‌ها!', icon: '🏹', cat: 'iran' },
  'MYTH-0054': { title: 'اسب‌های بالدار: رخش، پگاسوس و براق', hook: 'رخش و شبرنگ ایران، پگاسوس یونان، اسلیپنیر هشت‌پا و براق معراج', icon: '🐎', cat: 'heroes' },
  'MYTH-0055': { title: 'هزارتو، مینوتور و رویین‌دژ', hook: 'تسئوس و نخ آریادنه در کرت در برابر هفت‌خوان و فتح رویین‌دژ اسفندیار', icon: '🏰', cat: 'heroes' },
  'MYTH-0056': { title: 'پادشاه میداس و راز شاخ اسکندر', hook: 'از لمس طلایی و گوش‌های میداس (آناتولی) تا چاه و نیستان اسکندر در ایران', icon: '👑', cat: 'folktales' },
  'MYTH-0057': { title: 'کلیله و دمنه و پنچه‌تنترا', hook: 'بزرگراه مستند قصه‌ها: هند ← برزویه ساسانی (ایران) ← ابن مقفع ← لافونتن', icon: '🦊', cat: 'folktales' },
  'MYTH-0058': { title: 'بیژن و منیژه و چاه زندان', hook: 'عشق در مرز توران، وفاداری منیژه، جام جهان‌نما و رهایی با کمند رستم', icon: '💍', cat: 'iran' },
  'MYTH-0059': { title: 'عروس آسمانی و پریِ بالدار', hook: 'جامه پر پنهان‌شده: هاگوروموی ژاپن، حسن بصری و پری‌دخت ایران و والکیری‌ها', icon: '🦢', cat: 'folktales' },
  'MYTH-0060': { title: 'شهر گمشده: کنگ‌دژ، شامبالا و آوالون', hook: 'آرمان‌شهر جاودانگان: کنگ‌دژ سیاوش (ایران)، شامبالای تبت و جزیره آوالون', icon: '🏔️', cat: 'iran' },
  'MYTH-0061': { title: 'پدر نابینا از گریه: فریدون و ایرج ↔ یعقوب و یوسف', hook: 'حسادت برادران، سپید شدن چشم پدر از گریه و بینایی دوباره (+ کیکاووس و توبیت)', icon: '👁️‍🗨️', cat: 'iran' },
  'MYTH-0062': { title: 'ارّه شدن جمشید ↔ شهادت اشعیا و زکریا', hook: 'فرار از شاه ستمگر، پنهان شدن در درخت و به دو نیم ارّه شدن در ایران و شام', icon: '🌲', cat: 'iran' },
  'MYTH-0063': { title: 'پل صراط ↔ پل چینود ایران باستان', hook: 'قبلاً: پل چینود اوستا (۱۰۰۰ پ.م.) — تیزتر از شمشیر بر فراز دوزخ تا صراط', icon: '🌉', cat: 'abrahamic' },
  'MYTH-0064': { title: 'ترازوی اعمال: آنوبیس، رشن و میزان', hook: 'قبلاً: کتاب مردگان مصر (۱۵۰۰ پ.م.) ← ترازوی زرین رشن ایران ← میزان قیامت', icon: '⚖️', cat: 'abrahamic' },
  'MYTH-0065': { title: 'پردیس (فردوس / Paradise) و برزخ', hook: 'انتقال مستقیم واژه فارسی باستان پردیس به فردوس قرآن و Paradise اروپا!', icon: '🌿', cat: 'iran' },
  'MYTH-0066': { title: 'تولد زال سپیدموی ↔ نوح سپیدموی (اخنوخ)', hook: 'تطابق شگفت‌انگیز هراس سام از نوزاد سپیدموی زال با هراس لمک در تولد نوح!', icon: '🪶', cat: 'iran' },
  'MYTH-0067': { title: 'شش روز آفرینش ↔ شش گاهنبار ایران', hook: 'ترتیب شش‌مرحله‌ای آسمان، آب، زمین، گیاه، جانور و انسان در اوستا و تورات', icon: '🌍', cat: 'abrahamic' },
  'MYTH-0068': { title: 'جام جمشید و کیخسرو ↔ پیاله یوسف و جام مقدس', hook: 'از پیاله نهان‌بینی یوسف و جام جهان‌نمای ایران تا جام مقدس (Holy Grail)', icon: '🏆', cat: 'iran' },
  'MYTH-0069': { title: 'عصای شکوفه‌دار هارون ↔ سرو کاشمر زرتشت', hook: 'معجزه گیاهی به عنوان گواه پیامبری: عصای بادام‌دار هارون و سرو بهشتی کاشمر', icon: '🌱', cat: 'abrahamic' },
  'MYTH-0070': { title: 'فروهر (فَرَوَشی) ↔ فرشته نگهبان و دایمون', hook: 'اندیشه همزاد و نگهبان نورانی هر انسان از فروردین‌یشت اوستا تا سقراط', icon: '🪽', cat: 'iran' },
  'MYTH-0071': { title: 'بت‌شکنی و یکتاپرستی: ابراهیم، آخناتون و زرتشت', hook: 'سه انقلاب بزرگ تاریخ اندیشه از مصر (۱۳۵۰ پ.م.) و ایران (گات‌ها) تا ابراهیم', icon: '☀️', cat: 'abrahamic' },
  'MYTH-0072': { title: 'اسب تروا ↔ صندوق‌های اسفندیار و علی‌بابا', hook: 'قبلاً: ۲۰۰ سبد فتح یافا در مصر (۱۴۵۰ پ.م.) ← اسب تروا ← رویین‌دژ ← علی‌بابا!', icon: '🐴', cat: 'heroes' },
  'MYTH-0073': { title: 'دختر نارنج و ترنج ↔ عشق سه پرتقال', hook: 'قصه محبوب سراسر ایران (مارزلف 408) و همتای دقیقش در پنتامرون ایتالیا', icon: '🍊', cat: 'world_regions' },
  'MYTH-0074': { title: 'مَم و زین (شاهکار عاشقانه کردی)', hook: 'آشنایی در جشن نوروز، فتنه‌انگیزی بکو و پیوند ادبیات کردی با عاشقانه‌های ایران', icon: '💐', cat: 'world_regions' },
  'MYTH-0075': { title: 'چاکر و گوهرام و هانی و شه‌مرید (بلوچستان)', hook: 'حماسه سی‌ساله پیمان مهمان‌نوازی و عاشقانه پهلوانی در مکران و بلوچستان', icon: '🪕', cat: 'world_regions' },
  'MYTH-0076': { title: 'سمک عیار و امیر ارسلان نامدار', hook: 'دنیای عیاران، نقالی قهوه‌خانه‌ای و شیشه عمر فولادزره دیو در ایران', icon: '🗡️', cat: 'world_regions' },
  'MYTH-0077': { title: 'شنگول و منگول ↔ گرگ و هفت بزغاله و ببر', hook: 'پیوند اثبات‌شده فیلوژنتیک (ATU 123): ایران، آلمان (گریم)، چین و شنل‌قرمزی!', icon: '🐐', cat: 'world_regions' },
  'MYTH-0078': { title: 'کچل زیرک و دیو در اقوام ایران', hook: 'لرستان، گیلان، آذربایجان و خراسان: قهرمان حیله‌گر مردمی در برابر دیو و شاه', icon: '🎭', cat: 'world_regions' },
  'MYTH-0079': { title: 'آنان‌سی عنکبوت و صندوق قصه‌های جهان (آفریقا)', hook: 'چگونه عنکبوت باهوش قوم آکان در غنا همه داستان‌های دنیا را از آسمان آورد!', icon: '🕷️', cat: 'world_regions' },
  'MYTH-0080': { title: 'حماسه سوندیاتا کیتا: شیرِ مالی (آفریقا)', hook: 'کودکِ ناتوان در راه رفتن که درخت بائوباب را کند و امپراتوری مالی را ساخت', icon: '🦁', cat: 'world_regions' },
  'MYTH-0081': { title: 'حماسه مواندو (آفریقای مرکزی — کنگو)', hook: 'کودک سخن‌گو در طبل روی رودخانه و سفر به جهان زیرین برای آشتی', icon: '🥁', cat: 'world_regions' },
  'MYTH-0082': { title: 'غواص زمین (بومیان آمریکا ↔ سیبری و هند)', hook: 'سفر ۱۵٬۰۰۰ ساله موتیف برزکین C6 از واراهای هند و سیبری تا جزیره لاک‌پشت!', icon: '🐢', cat: 'world_regions' },
  'MYTH-0083': { title: 'پنج خورشید آزتک و کتسالكواتل (مکزیک)', hook: 'چهار جهان پیشین و فداکاری ایزد فروتن در آتش تئوتیئواکان برای خورشید پنجم', icon: '☀️', cat: 'world_regions' },
  'MYTH-0084': { title: 'ویراکوچا و طلوع اینکا در تیتیکاکا (آند)', hook: 'آفرینش انسان از سنگ و یافتن شهر کوسکو با عصای زرین در آمریکای جنوبی', icon: '🏔️', cat: 'world_regions' },
  'MYTH-0085': { title: 'سون ووکونگ (پادشاه میمون‌ها) ↔ هانومان', hook: 'پیوند جاده ابریشم میان هانومان رامایانای هند و میمون افسانه‌ای چین', icon: '🐒', cat: 'world_regions' },
  'MYTH-0086': { title: 'بانوی ماه (چانگ‌اِ چین) و کاگویا (ژاپن)', hook: 'دو افسانه شاعرانه شرق آسیا درباره ماه، اکسیر جاودانگی و کوه فوجی', icon: '🌕', cat: 'world_regions' },
  'MYTH-0087': { title: 'دانگون و خرسِ صبور در غار (کره باستان)', hook: 'آزمون صدروزه تاریکی با سیر و برنجاسف و بنیان‌گذاری نخستین پادشاهی کره', icon: '🐻', cat: 'world_regions' },
  'MYTH-0088': { title: 'زمان رویا (استرالیا) و ماهی مائویی (پلینزی)', hook: 'آفرینش قاره استرالیا با «خطوط آواز» و بالا کشیدن جزایر نیوزیلند با قلاب!', icon: '🌏', cat: 'world_regions' },
  'MYTH-0089': { title: 'عروج زنده: ادریس و الیاس ↔ کیخسرو شاهنامه', hook: 'ارابه آتشین الیاس، عروج ادریس و ناپدید شدن بی‌مرگ کیخسرو در برف کوهستان', icon: '🌠', cat: 'iran' },
  'MYTH-0090': { title: 'اصحاب فیل و ابابیل ↔ معجزه دلفی هرودوت', hook: 'الگوی «این خانه صاحبی دارد» و دفاع آسمانی با باران سنگ از نیایشگاه مقدس', icon: '🐘', cat: 'abrahamic' },
  'MYTH-0091': { title: 'نمرود، پرواز با کرکس‌ها و پشه', hook: 'پیوند با تخت عقاب کیکاووس و سقوط پادشاه مغرور به دست یک پشه ناچیز', icon: '🦟', cat: 'abrahamic' },
  'MYTH-0092': { title: 'گنج قارون ↔ کرزوس لیدیه و کوروش بزرگ', hook: 'فرو رفتن قارون در زمین و پیوندش با کرزوس ثروتمند لیدیه در دوران هخامنشی', icon: '🪙', cat: 'abrahamic' },
  'MYTH-0093': { title: 'دوازده خوان هرکول ↔ هفت‌خوان رستم و اسفندیار', hook: 'مقایسه شیر، اژدها، جادوگر و دیو در دو چرخه بزرگ آزمون‌های پهلوانی', icon: '🦁', cat: 'heroes' },
  'MYTH-0094': { title: 'شمشیر در سنگ (آرتور) ↔ گرز فریدون و کوساناگی', hook: 'سلاح برگزیده قهرمان: سیگموند (نورس)، اکسکالیبور، گرز گاوسر ایران و ژاپن', icon: '⚔️', cat: 'heroes' },
  'MYTH-0095': { title: 'سفیدبرفی ↔ دخترِ ماه‌رو در تابوت بلورین (ایران)', hook: 'نامادری حسود، آینه/ماه، خانه چهل برادر و تابوت شیشه‌ای در ایران (مارزلف 709) و گریم', icon: '🍎', cat: 'folktales' },
  'MYTH-0096': { title: 'هانسل و گرتل ↔ نخودی و دیو و بابایاگا', hook: 'کودکان هوشمند در خانه جادوگر و کلک تنور در ایران (مارزلف 327)، اسلاو و آلمان', icon: '🏠', cat: 'folktales' },
  'MYTH-0097': { title: 'علاءالدین و چراغ جادو ↔ انگشتر گیگس افلاطون', hook: 'غار گنج زیرزمینی، انگشتر نامرئی‌کننده گیگس (۳۸۰ پ.م.) و غول چراغ جادو', icon: '🪔', cat: 'folktales' },
  'MYTH-0098': { title: 'آل و بختک ایران ↔ لیلیت بابل و خون‌آشام‌ها', hook: 'تداوم ۴۰۰۰ ساله الواح لاماشتو بابل تا آل (و طلسم آهن) در ایران و وامپایر اروپا', icon: '🦇', cat: 'folktales' },
  'MYTH-0099': { title: 'بهرام گور و هفت پیکر نظامی ↔ اپرای توراندخت!', hook: 'اقتباس مستقیم اپرای مشهور توراندخت اروپا از داستان گنبد سرخ نظامی گنجوی!', icon: '🎭', cat: 'iran' },
  'MYTH-0100': { title: 'گربه چکمه‌پوش ↔ روباه زیرک ایران (مارزلف 545B)', hook: 'حیوان باهوش، پیمانه طلا و تصاحب کاخ دیو در فولکلور ایران، هند و شارل پرو', icon: '🦊', cat: 'folktales' },
  'MYTH-0101': { title: 'پیگمالیون و مجسمه زنده ↔ پینوکیو و نجار هند', hook: 'رویای جان گرفتن ساخته دست هنرمند از عاج پیگمالیون تا عروسک چوبی پینوکیو', icon: '🗿', cat: 'folktales' },
  'MYTH-0102': { title: 'مدوسا و سپر آینه‌ای ↔ شهرهای سنگ‌شده', hook: 'نگاه سنگ‌کننده مدوسا در یونان در کنار طلسم شهرهای سنگ‌شده هزار و یک شب', icon: '🐍', cat: 'heroes' },
  'MYTH-0103': { title: 'راز عدد هفت: هفت‌سین، هفت‌خوان و هفت آسمان', hook: 'از ۷ سیاره و ۷ دروازه سومر و بابل تا ۷ امشاسپند، ۷ گنبد و هفت‌سین ایران', icon: '7️⃣', cat: 'creation' },
  'MYTH-0104': { title: 'دوقلوهای کیهانی: اشوین‌ها، جوزا و پوپول ووه مایا', hook: 'میراث مشترک هندواروپایی دوقلوهای سوارکار + دوقلوهای قهرمان مایا در آمریکا', icon: '♊', cat: 'creation' },
  'MYTH-0105': { title: 'فرشگرد ایران ↔ رگناروک نورس و پایان جهان', hook: 'گسستن بند هیولاها، زمستان بزرگ، رود فلز گداخته و طلوع زمین سبز نو!', icon: '🌋', cat: 'creation' },
  'MYTH-0106': { title: 'ملکه سبا (بلقیس)، سلیمان و کبرا نگاست', hook: 'آزمون معما، هدهد، تالار بلورین و حماسه ملی اتیوپی', icon: '👑', cat: 'abrahamic' },
  'MYTH-0107': { title: 'سه جوان در کوره آتش بابل و اصحاب اخدود', hook: 'ایستادگی مؤمنان در برابر آتش ستمگر (دانیال ۳ و سوره بروج)', icon: '🔥', cat: 'abrahamic' },
  'MYTH-0108': { title: 'ارم ذات‌العماد و هود (آتلانتیس شن‌ها!)', hook: 'شهر ستون‌دار قوم عاد مدفون زیر طوفان شن هفت‌شبانه‌روزه در عمان/عربستان', icon: '🏜️', cat: 'abrahamic' },
  'MYTH-0109': { title: 'شعیب و ترازوی دادوستد ↔ کتاب مردگان مصر', hook: 'حرمت کم‌فروشی در قوم مدین در تداوم اخلاق ترازوی درست مصر و بابل', icon: '⚖️', cat: 'abrahamic' },
  'MYTH-0110': { title: 'مریم زیر نخل خرما ↔ لتو زیر نخل دلوس!', hook: 'شباهت شگفت‌انگیز زایمان مادر تنها پای درخت نخل و چشمه در سوره مریم و آپولون', icon: '🌴', cat: 'abrahamic' },
  'MYTH-0111': { title: 'گوساله سامری ↔ گاو مقدس آپیس مصر باستان', hook: 'ریشه تاریخی پرستش گاو زرین در ممفیس مصر و واکنش یکتاپرستانه موسی', icon: '🐂', cat: 'abrahamic' },
  'MYTH-0112': { title: 'غول‌های نفیلیم و فرشتگان سقوط‌کرده ↔ تیتان‌ها', hook: 'نبرد نسل تازه خدایان با غولان سرکش در پیدایش/اخنوخ، یونان و ایران', icon: '⚡', cat: 'creation' },
  'MYTH-0113': { title: 'باربد و نکیسا (موسیقی ساسانی) ↔ اورفئوس', hook: 'پنهان شدن باربد در سرو، ۳۶۰ لحن و خبر مرگ شبدیز با موسیقی در برابر چنگ اورفئوس', icon: '🎵', cat: 'iran' },
  'MYTH-0114': { title: 'مزدک و آرمان‌شهر عدالت ↔ جمهور افلاطون', hook: 'مقایسه جنبش برابری مزدک در ایران ساسانی با آرمان‌شهر افلاطون در آتن', icon: '🏛️', cat: 'iran' },
  'MYTH-0115': { title: 'شهرزاد و هزار افسان ایران ↔ دکامرون اروپا!', hook: 'چگونه «هزار افسان» ساسانی ساختار قصه‌گویی در برابر مرگ را به بوکاچو و چاسر داد', icon: '🌙', cat: 'iran' },
  'MYTH-0116': { title: 'سندبادنامه ایران ↔ هفت حکیم رم در اروپا', hook: 'بزرگراه ادبی ایران به اروپا: هفت وزیر خردمند و نجات شاهزاده خاموش', icon: '📜', cat: 'iran' },
  'MYTH-0117': { title: 'زیبای خفته ↔ برونهیلد در حلقه آتش و ایران', hook: 'خواب صدساله در کاخ طلسم‌شده: نورس (برونهیلد)، ایران (مارزلف 410) و گریم', icon: '🌹', cat: 'folktales' },
  'MYTH-0118': { title: 'جک و لوبیای سحرآمیز ↔ درخت نردبان آسمان', hook: 'بازمانده قصه‌پریانی موتیف کهن برزکین F54 (درختی که تا آسمان می‌روید)', icon: '🌱', cat: 'folktales' },
  'MYTH-0119': { title: 'شنل‌قرمزی (ATU 333) ↔ شاخه شنگول و منگول', hook: 'اثبات فیلوژنتیک انشعاب شنل‌قرمزی اروپا از قصه کهن‌تر شنگول و منگول ایران!', icon: '🐺', cat: 'folktales' },
  'MYTH-0120': { title: 'شاهزاده قورباغه ↔ عروس قورباغه روسیه', hook: 'وفای به عهد و شکستن طلسم پوست حیوانی در آلمان، روسیه و ایران', icon: '🐸', cat: 'folktales' },
  'MYTH-0121': { title: 'نی‌زن هاملین (پیمان‌شکنی و فلوت جادویی)', hook: 'افسانه ۱۲۸۴ آلمان درباره ربودن ۱۳۰ کودک در پی انکار دستمزد نی‌زن', icon: '🪈', cat: 'folktales' },
  'MYTH-0122': { title: 'نژا و شاه اژدها (چین) ↔ کریشنا و کالییا (هند)', hook: 'کودکِ قهرمان اژدهاستیز در آب‌ها و انتقالش از هند به چین در جاده ابریشم', icon: '🐉', cat: 'world_regions' },
  'MYTH-0123': { title: 'آماتراسو در غار (ژاپن) ↔ تله‌پینو (هیتی) و دمتر', hook: 'ناپدید شدن خورشید و باروری، تاریکی زمین و بازگرداندنش با خنده و آینه!', icon: '🪞', cat: 'world_regions' },
  'MYTH-0124': { title: 'موموتارو (پسر هلویی ژاپن) ↔ نوزاد درون میوه', hook: 'تلفیق بن‌مایه رودخانه و زایش از میوه (در کنار دختر نارنج و ترنج ایران)', icon: '🍑', cat: 'world_regions' },
  'MYTH-0125': { title: 'چشم اودین در چشمه میمیر ↔ چشم هوروس مصر', hook: 'فدا کردن یک چشم برای خرد کیهانی در نورس و نماد شفای چشم هوروس در مصر', icon: '👁️', cat: 'creation' },
  'MYTH-0126': { title: 'کالیوالا و آسیاب سامپو ↔ چرا آب دریا شور است؟', hook: 'آسیاب جادویی برکت در فنلاند و نورس که در کف دریا هنوز نمک آسیاب می‌کند!', icon: '⚙️', cat: 'world_regions' },
  'MYTH-0127': { title: 'یاسون، آرگونات‌ها و پشم زرین (قفقاز)', hook: 'نخستین سفر دریایی گروهی قهرمانان به کلخیس در مرز شمالی ایران باستان', icon: '⛵', cat: 'heroes' },
  'MYTH-0128': { title: 'حماسه پادشاه گسر (تبت — بلندترین حماسه جهان!)', hook: 'بیش از یک میلیون بیت حماسه زنده درباره کودک دست‌کم‌گرفته‌شده و اسب جادویی', icon: '🏔️', cat: 'world_regions' },
  'MYTH-0129': { title: 'دده قورقود (تپه‌گوز) و حماسه ماناس', hook: 'غول یک‌چشم رویین‌تن در آذربایجان و آسیای میانه (همتای دقیق پولیفموس و سندباد!)', icon: '🏹', cat: 'world_regions' },
  'MYTH-0130': { title: 'میمون و تمساح: هند ← ایران (کلیله) ← ژاپن ← آفریقا!', hook: 'سفر دریایی قصه «قلبم روی درخت جا مانده!» (ATU 91) در چهار تمدن بزرگ', icon: '🐒', cat: 'folktales' }
};

const CATEGORIES = [
  { id: 'all', label: 'همه قصه‌ها' },
  { id: 'iran', label: 'محور ایران‌زمین' },
  { id: 'abrahamic', label: 'ادیان ابراهیمی' },
  { id: 'world_regions', label: '۵ قاره و اقوام ایران' },
  { id: 'folktales', label: 'افسانه‌ها و عاشقانه‌ها' },
  { id: 'heroes', label: 'قهرمانان و حماسه‌ها' },
  { id: 'creation', label: 'آفرینش، مرگ و کیهان' }
];

const MECH_META = {
  common_origin: { label: 'ریشه مشترک (ارثی)', color: 'var(--origin)', dash: 'none', marker: 'url(#arr-orig)' },
  diffusion:     { label: 'انتقال فرهنگی (تماس)', color: 'var(--diffusion)', dash: '7,5', marker: 'url(#arr-diff)' },
  independent:   { label: 'پیدایش مستقل', color: 'var(--independent)', dash: '2,5', marker: 'none' }
};

const worldProj = d3.geoEquirectangular().rotate([-53, 0]).scale(152).translate([480, 235]);
const worldPath = d3.geoPath(worldProj);
const iranProj = d3.geoMercator().center([53.8, 32.8]).scale(1480).translate([430, 260]);
const iranPath = d3.geoPath(iranProj);

function safePolygon(coords) {
  const feat = { type: 'Feature', geometry: { type: 'Polygon', coordinates: coords } };
  if (d3.geoArea(feat) > 2 * Math.PI) feat.geometry.coordinates = coords.map(r => [...r].reverse());
  return feat;
}

function haversineKm(lat1, lon1, lat2, lon2) {
  if (lat1 == null || lon1 == null || lat2 == null || lon2 == null) return null;
  const R = 6371, toRad = d => d * Math.PI / 180;
  const dLat = toRad(lat2 - lat1), dLon = toRad(lon2 - lon1);
  const a = Math.sin(dLat / 2) ** 2 + Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
  return Math.round(R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a)));
}

function formatYearGap(y1, y2) {
  if (y1 == null || y2 == null) return 'فاصله زمانی نامشخص';
  const diff = Math.abs(y2 - y1);
  if (diff < 30) return 'تقریباً هم‌زمان';
  return `${diff.toLocaleString('fa-IR')} سال بعد`;
}

function fmtYr(y) {
  if (y == null) return 'نامشخص';
  return y < 0 ? `${Math.abs(y).toLocaleString('fa-IR')} پ.م.` : `${y.toLocaleString('fa-IR')} م.`;
}

const IRAN_TERRITORIES = {
  elam_pilot: [[[46,34],[54,33],[56,28],[50,29],[47,31],[46,34]]],
  medes: [[[35,40],[49,40],[62,38],[60,30],[48,30],[41,35],[35,40]]],
  achaemenid_pilot: [[[24,41],[37,42],[48,42],[68,42],[74,34],[70,24],[56,26],[48,30],[36,31],[30,22],[25,31],[27,37],[24,41]]],
  parthian_pilot: [[[39,38],[49,40],[66,40],[68,28],[56,26],[46,30],[39,35],[39,38]]],
  sasanian_pilot: [[[38,38],[48,42],[67,41],[70,25],[57,24],[48,29],[40,32],[38,38]]],
  tahirid_saffarid_samanid: [[[45,39],[68,42],[71,35],[62,27],[50,29],[45,34],[45,39]]],
  seljuk: [[[30,40],[48,41],[69,41],[65,28],[50,29],[36,33],[30,40]]],
  safavid_pilot: [[[44,41],[50,41],[64,37],[63,26],[52,26],[45,32],[44,41]]],
  qajar_pahlavi_modern: [[[44.5,39.5],[49,38.5],[54,37.5],[61,36],[63,27],[56,26],[48,30],[44.5,36],[44.5,39.5]]]
};

const IRAN_LANDMARKS = [
  { id: 'SITE-DAMAVAND', name: 'دماوند و البرز', lat: 35.95, lon: 52.11, kind: 'اسطوره‌ای / طبیعی', eras: ['iran_tethys','medes','tahirid_saffarid_samanid','qajar_pahlavi_modern'], arch: 'بلندترین آتشفشان آسیا؛ کانون دیرینه فرهنگ‌های البرز.', myth: 'بند ضحاک توسط فریدون؛ پرتاب تیر آرش کمانگیر؛ آشیانه سیمرغ و پرورش زال.', stories: ['MYTH-0001','MYTH-0011','MYTH-0044','MYTH-0066'] },
  { id: 'SITE-SUSA', name: 'شوش و چغازنبیل', lat: 32.19, lon: 48.24, kind: 'عیلامی / هخامنشی', eras: ['iran_neolithic','elam_pilot','achaemenid_pilot','parthian_pilot'], arch: 'پایتخت سه‌هزارساله عیلام و کاخ شوش هخامنشی.', myth: 'محل رویدادهای دانیال، استر و مردخای و پل کلیله و دمنه در جندی‌شاپور.', stories: ['MYTH-0034','MYTH-0041','MYTH-0057'] },
  { id: 'SITE-BISOTUN', name: 'بیستون و گنج‌دره', lat: 34.39, lon: 47.44, kind: 'پارینه‌سنگی / هخامنشی', eras: ['iran_paleolithic','iran_neolithic','medes','achaemenid_pilot'], arch: 'غارهای پارینه‌سنگی زاگرس، گنج‌دره (۸۰۰۰ پ.م.) و کتیبه داریوش.', myth: 'کلید رمزگشایی خط میخی و کوه‌کنی فرهاد در خسرو و شیرین.', stories: ['MYTH-0001','MYTH-0046'] },
  { id: 'SITE-PERSEPOLIS', name: 'تخت جمشید و پارس', lat: 29.93, lon: 52.89, kind: 'هخامنشی / ساسانی', eras: ['achaemenid_pilot','sasanian_pilot'], arch: 'پایتخت آیینی هخامنشیان (۵۱۸ پ.م.) و خاستگاه باغ پردیس (فردوس).', myth: 'پیوند با جمشید (وَرجمکرد و سلیمان)، پردیس، جام جم و سیاوش.', stories: ['MYTH-0002','MYTH-0020','MYTH-0065','MYTH-0068'] },
  { id: 'SITE-ISFAHAN', name: 'اصفهان (نقش جهان)', lat: 32.65, lon: 51.67, kind: 'سلجوقی / صفوی', eras: ['seljuk','safavid_pilot','qajar_pahlavi_modern'], arch: 'پایتخت باشکوه صفویه و شاهکار میدان نقش جهان.', myth: 'مرکز نگارگری شاهنامه و سنت نقالی و قصه‌گویی ایران.', stories: ['MYTH-0001','MYTH-0073','MYTH-0076'] },
  { id: 'SITE-SISTN', name: 'سیستان و شهر سوخته', lat: 30.85, lon: 61.33, kind: 'تمدنی / حماسی', eras: ['iran_neolithic','elam_pilot','parthian_pilot','tahirid_saffarid_samanid'], arch: 'شهر سوخته (۳۲۰۰ پ.م.) با کهن‌ترین انیمیشن سفالی جهان.', myth: 'خاستگاه رستم و سهراب، زال، گرشاسپ و دریاچه سوشیانت (هامون).', stories: ['MYTH-0014','MYTH-0006','MYTH-0019','MYTH-0066'] },
  { id: 'SITE-JIROFT', name: 'جیرفت (هلیل‌رود)', lat: 28.67, lon: 57.74, kind: 'عصر مفرغ', eras: ['iran_neolithic','elam_pilot'], arch: 'تمدن هزاره سوم پ.م. با نقوش نبرد انسان با مار روی سنگ صابون.', myth: 'کهن‌ترین شواهد تصویری نبرد با مار و درخت زندگی در ایران.', stories: ['MYTH-0001','MYTH-0005'] },
  { id: 'SITE-TAKHT', name: 'تخت سلیمان (آذربایجان)', lat: 36.60, lon: 47.23, kind: 'آیینی / ساسانی / صفوی', eras: ['medes','sasanian_pilot','safavid_pilot'], arch: 'آتشکده آذرگشنسب ساسانی گرداگرد دریاچه آتشفشانی.', myth: 'کانون زرتشت، تیشتر، سد اسکندر/قفقاز و حماسه مم و زین در غرب ایران.', stories: ['MYTH-0022','MYTH-0015','MYTH-0074'] },
  { id: 'SITE-TUS', name: 'توس و خراسان', lat: 36.48, lon: 59.52, kind: 'سامانی / شاهنامه', eras: ['parthian_pilot','tahirid_saffarid_samanid','seljuk'], arch: 'کانون زبان فارسی دری روی جاده ابریشم.', myth: 'زادگاه شاهنامه فردوسی، سرو کاشمر، ویس و رامین و کنگ‌دژ.', stories: ['MYTH-0012','MYTH-0045','MYTH-0060','MYTH-0069'] }
];

const tipEl = document.getElementById('floating-tip');
function showTip(evt, html) {
  tipEl.innerHTML = html; tipEl.classList.remove('hidden');
  tipEl.style.left = Math.max(10, Math.min(window.innerWidth - 295, evt.clientX + 14)) + 'px';
  tipEl.style.top = Math.max(10, Math.min(window.innerHeight - 130, evt.clientY + 14)) + 'px';
}
function hideTip() { tipEl.classList.add('hidden'); }

// =========================================================================
// LOAD DATA & ROUTING (#home | #story/MYTH-xxxx | #funnel | #iran | #archives)
// =========================================================================
async function loadData() {
  const isStaticHost = location.hostname.endsWith('github.io') || location.protocol === 'file:';
  if (isStaticHost) {
    const r = await fetch('data/unified-data.json');
    DATA = await r.json();
  } else {
    try {
      const r = await fetch('/api/unified');
      if (!r.ok) throw new Error();
      DATA = await r.json();
    } catch (_) {
      const r = await fetch('data/unified-data.json');
      DATA = await r.json();
    }
  }

  document.getElementById('nav-count').textContent = DATA.myth.stories.length.toLocaleString('fa-IR');
  document.getElementById('iran-slider').max = String(DATA.iran.timeline.length - 1);
  document.getElementById('iran-slider').value = String(activeIranEra);

  renderHomeKpis();
  renderCategoryPills();
  renderHomeGrid();
  renderIranInventions();
  handleHash();
}

function renderHomeKpis() {
  const k = DATA.kpis || {};
  const el = document.getElementById('home-kpis');
  if (!el) return;
  el.innerHTML = `
    <div class="kpi-pill gold"><strong>${(k.stories || DATA.myth.stories.length).toLocaleString('fa-IR')}</strong><span>پرونده قصه کهن</span></div>
    <div class="kpi-pill"><strong>${(k.variants || DATA.myth.variants.length).toLocaleString('fa-IR')}</strong><span>روایت مستند</span></div>
    <div class="kpi-pill gold"><strong>${(k.iranVariants || 0).toLocaleString('fa-IR')}</strong><span>روایت ایران‌زمین</span></div>
    <div class="kpi-pill"><strong>${(k.cultures || 26).toLocaleString('fa-IR')}</strong><span>قوم و تمدن در ۵ قاره</span></div>
    <div class="kpi-pill"><strong>${(k.connections || DATA.myth.connections.length).toLocaleString('fa-IR')}</strong><span>پیوند انتقال تاریخی</span></div>
  `;
}

function handleHash() {
  const h = location.hash || '#home';
  if (h.startsWith('#story/')) {
    const sid = h.slice('#story/'.length);
    if (DATA.myth.stories.some(s => s.story_id === sid)) {
      openStory(sid, false);
      return;
    }
  }
  if (h === '#funnel') { showPage('funnel'); renderFunnelPage(); return; }
  if (h === '#iran') { showPage('iran'); renderIranPage(); return; }
  if (h === '#archives') { showPage('archives'); return; }
  showPage('home');
}

function showPage(page) {
  ['home', 'story', 'funnel', 'iran', 'archives'].forEach(p => {
    document.getElementById(`page-${p}`).classList.toggle('hidden', p !== page);
  });
  document.querySelectorAll('.nav-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.page === (page === 'story' ? 'home' : page));
  });
  window.scrollTo({ top: 0, behavior: 'instant' });
}

function goHome() {
  history.pushState(null, '', '#home');
  showPage('home');
}

// =========================================================================
// PAGE 1: EDITORIAL DISCOVERY GALLERY (WITH LIVE ORIGIN & LINEAGE BREADCRUMB)
// =========================================================================
function renderCategoryPills() {
  document.getElementById('cat-pills').innerHTML = CATEGORIES.map(c => `
    <button class="cat-pill ${activeCat === c.id ? 'active' : ''}" onclick="setCategory('${c.id}')">${c.label}</button>
  `).join('');
}

function setCategory(cat) {
  activeCat = cat;
  renderCategoryPills();
  renderHomeGrid();
}

function renderHomeGrid() {
  const q = (document.getElementById('home-search').value || '').trim().toLowerCase();

  const stories = [...DATA.myth.stories].sort((a, b) => {
    const fa = STORY_META[a.story_id]?.featured ? 1 : 0;
    const fb = STORY_META[b.story_id]?.featured ? 1 : 0;
    if (fb !== fa) return fb - fa;
    const ca = DATA.myth.variants.filter(v => v.story_id === a.story_id).length;
    const cb = DATA.myth.variants.filter(v => v.story_id === b.story_id).length;
    return cb - ca;
  });

  const filtered = stories.filter(s => {
    const meta = STORY_META[s.story_id] || { title: s.canonical_title, hook: '', cat: 'creation' };
    const vars = DATA.myth.variants.filter(v => v.story_id === s.story_id);
    if (activeCat !== 'all') {
      if (activeCat === 'iran') {
        if (!vars.some(v => v.is_iran) && meta.cat !== 'iran') return false;
      } else if (meta.cat !== activeCat) {
        return false;
      }
    }
    if (q) {
      const hay = `${meta.title} ${meta.hook} ${s.canonical_title} ${s.short_description} ${s.atu_code || ''} ${s.thompson_motifs || ''} ${s.berezkin_codes || ''} ${s.marzolph_code || ''} ${vars.map(v => v.translated_title + ' ' + v.culture_name).join(' ')}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const grid = document.getElementById('bento-grid');
  if (filtered.length === 0) {
    grid.innerHTML = `<div class="section-card" style="grid-column:1/-1; text-align:center;"><span class="muted">قصه‌ای با این جستجو یافت نشد. واژه دیگری امتحان کن.</span></div>`;
    return;
  }

  grid.innerHTML = filtered.map(s => {
    const meta = STORY_META[s.story_id] || { title: s.canonical_title, hook: s.short_description, icon: '📖' };
    const vars = [...DATA.myth.variants.filter(v => v.story_id === s.story_id)]
      .sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
    const origin = vars[0];
    const uniqueCultures = [];
    vars.forEach(v => { if (!uniqueCultures.includes(v.culture_name)) uniqueCultures.push(v.culture_name); });
    const hasIran = vars.some(v => v.is_iran);

    const lineageHtml = uniqueCultures.length >= 2
      ? `<div class="widget-lineage">
           <span style="color:var(--muted);">مسیر:</span>
           ${uniqueCultures.slice(0, 3).map((c, idx) =>
             `${idx > 0 ? '<span class="arrow">←</span>' : ''}<span style="${c.includes('ایران') ? 'color:var(--iran); font-weight:700;' : ''}">${c.split('(')[0].trim()}</span>`
           ).join('')}
           ${uniqueCultures.length > 3 ? `<span class="muted">+${(uniqueCultures.length - 3).toLocaleString('fa-IR')}</span>` : ''}
         </div>`
      : '';

    if (meta.featured && meta.img && !q && activeCat === 'all') {
      return `
        <article class="widget widget-large" onclick="openStory('${s.story_id}', true)">
          <div class="widget-img-wrap">
            <img src="${meta.img}" alt="${meta.title}" loading="lazy" />
            <div class="widget-img-overlay">
              <div style="display:flex; gap:6px; flex-wrap:wrap;">
                ${hasIran ? `<span class="chip chip-iran">محور ایران‌زمین</span>` : ''}
                ${origin ? `<span class="chip" style="background:rgba(6,10,19,0.78); color:#2dd4bf; border-color:rgba(45,212,191,0.4);">★ آغاز: ${origin.culture_name.split('(')[0].trim()} (${fmtYr(origin.estimated_composition_year)})</span>` : ''}
                <span class="chip" style="background:rgba(6,10,19,0.78); color:#fff;">${vars.length.toLocaleString('fa-IR')} روایت</span>
              </div>
              <h2>${meta.title}</h2>
            </div>
          </div>
          <div class="widget-body">
            <div class="widget-origin">${meta.hook}</div>
            ${lineageHtml}
            <p class="widget-desc">${s.short_description}</p>
            <div class="widget-footer">
              <span>${s.atu_code && !s.atu_code.startsWith('—') ? s.atu_code : (s.earliest_known_attestation || '—')}</span>
              <span style="color:var(--iran); font-weight:800;">ورود به شجره‌نامه ←</span>
            </div>
          </div>
        </article>
      `;
    }

    return `
      <article class="widget" onclick="openStory('${s.story_id}', true)">
        <div class="widget-body">
          <div class="widget-top">
            <div class="widget-icon">${meta.icon || '📖'}</div>
            <div style="display:flex; gap:5px; flex-wrap:wrap; justify-content:flex-end;">
              ${hasIran ? `<span class="chip chip-iran">ایران‌زمین</span>` : ''}
              <span class="chip">${vars.length.toLocaleString('fa-IR')} روایت</span>
            </div>
          </div>
          <h3 class="widget-title">${meta.title}</h3>
          <div class="widget-origin">${meta.hook}</div>
          ${lineageHtml}
          <p class="widget-desc">${s.short_description}</p>
          <div class="widget-footer">
            <span>${origin ? `آغاز: ${fmtYr(origin.estimated_composition_year)}` : '—'}</span>
            <span style="color:var(--iran); font-weight:800;">جزئیات ←</span>
          </div>
        </div>
      </article>
    `;
  }).join('');
}

// =========================================================================
// PAGE 2: 4-ACT DEDICATED STORY EXPERIENCE
// =========================================================================
function openStory(sid, pushHash = true) {
  activeStoryId = sid;
  activeStoryStage = 'map';
  activeJourneyStep = 0;
  if (pushHash) history.pushState(null, '', `#story/${sid}`);
  showPage('story');
  renderStoryPage();
}

function switchStoryStage(stage) {
  activeStoryStage = stage;
  const mapPane = document.getElementById('story-stage-map');
  const funPane = document.getElementById('story-stage-funnel');
  const btnMap = document.getElementById('btn-stage-map');
  const btnFun = document.getElementById('btn-stage-funnel');
  if (!mapPane || !funPane) return;
  mapPane.classList.toggle('hidden', stage !== 'map');
  funPane.classList.toggle('hidden', stage !== 'funnel');
  btnMap.classList.toggle('active', stage === 'map');
  btnFun.classList.toggle('active', stage === 'funnel');
  if (stage === 'funnel') {
    const story = DATA.myth.stories.find(s => s.story_id === activeStoryId);
    const vars = DATA.myth.variants.filter(v => v.story_id === activeStoryId);
    const conns = DATA.myth.connections.filter(c => c.story_id === activeStoryId);
    if (typeof renderStoryFunnelSvg === 'function') {
      renderStoryFunnelSvg('#story-inline-funnel-svg', story, vars, conns, '#story-inline-funnel-detail');
    }
  }
}

function renderStoryPage() {
  const story = DATA.myth.stories.find(s => s.story_id === activeStoryId);
  if (!story) return;
  const meta = STORY_META[activeStoryId] || { title: story.canonical_title, hook: '', icon: '📖' };
  const vars = [...DATA.myth.variants.filter(v => v.story_id === activeStoryId)]
    .sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
  const conns = DATA.myth.connections.filter(c => c.story_id === activeStoryId);
  const hyps = DATA.myth.hypotheses.filter(h => h.story_id === activeStoryId);
  const journey = window.STORY_JOURNEYS?.[activeStoryId];
  const heroImg = journey?.image || meta.img || null;

  const origin = vars[0];
  const latest = vars[vars.length - 1];
  const spanYears = (origin?.estimated_composition_year != null && latest?.estimated_composition_year != null)
    ? Math.abs(latest.estimated_composition_year - origin.estimated_composition_year)
    : null;
  const iranVars = vars.filter(v => v.is_iran);

  const container = document.getElementById('page-story');
  container.innerHTML = `
    <div class="story-topbar">
      <button onclick="goHome()">→ بازگشت به همه ${DATA.myth.stories.length.toLocaleString('fa-IR')} قصه</button>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button onclick="openFunnelForStory('${story.story_id}')">🔻 فانل بزرگ انتقال اقوام ↗</button>
        <button onclick="openRandomStory()">🎲 قصه تصادفی بعدی</button>
      </div>
    </div>

    <!-- STICKY JUMP-TO-ACT SUB-NAV -->
    <nav class="story-jump-bar">
      <a href="#act-overview" onclick="document.getElementById('act-overview').scrollIntoView({behavior:'smooth'}); return false;">۱. داستان و ابیات</a>
      <a href="#act-stage" onclick="document.getElementById('act-stage').scrollIntoView({behavior:'smooth'}); return false;">۲. نقشه و فانل انتقال</a>
      <a href="#act-timeline" onclick="document.getElementById('act-timeline').scrollIntoView({behavior:'smooth'}); return false;">۳. سیر تاریخی و جغرافیایی</a>
      ${vars.length >= 2 ? `<a href="#act-compare" onclick="document.getElementById('act-compare').scrollIntoView({behavior:'smooth'}); return false;">۴. مقایسه روبه‌رو</a>` : ''}
      <a href="#act-science" onclick="document.getElementById('act-science').scrollIntoView({behavior:'smooth'}); return false;">۵. کدهای علمی و شواهد</a>
    </nav>

    <!-- ACT 1: HERO + ORIGIN TELEMETRY STRIP -->
    <div id="act-overview" class="story-hero ${heroImg ? '' : 'no-img'}">
      <div class="story-hero-text">
        <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
          <span style="font-size:26px;">${meta.icon || '📖'}</span>
          <span class="chip">${story.thematic_category}</span>
          ${iranVars.length ? `<span class="chip chip-iran">محور ایران‌زمین (${iranVars.length.toLocaleString('fa-IR')} روایت)</span>` : ''}
        </div>
        <h1>${meta.title}</h1>
        <div style="color:var(--iran); font-weight:700; font-size:14.5px;">${meta.hook}</div>
        <p class="muted" style="margin:0; font-size:14px; line-height:1.85;">${story.short_description}</p>
      </div>
      ${heroImg ? `<img class="story-hero-img" src="${heroImg}" alt="${meta.title}" />` : ''}
    </div>

    <div class="origin-summary-strip">
      <div class="origin-metric highlight">
        <span>★ سرچشمه کهن‌ترین گواه ثبت‌شده</span>
        <strong>${origin ? `${origin.culture_name} · ${fmtYr(origin.estimated_composition_year)}` : '—'}</strong>
        <span style="font-size:11px;">${origin?.place_name ? '📍 ' + origin.place_name : ''}</span>
      </div>
      <div class="origin-metric">
        <span>🌍 گستره تاریخی و تمدنی</span>
        <strong>${vars.length.toLocaleString('fa-IR')} روایت در ${new Set(vars.map(v => v.culture_name)).size.toLocaleString('fa-IR')} تمدن</strong>
        <span style="font-size:11px;">${spanYears && spanYears > 50 ? `تداوم حدود ${spanYears.toLocaleString('fa-IR')} سال در تاریخ` : 'پراکندگی چندقاره‌ای'}</span>
      </div>
      <div class="origin-metric">
        <span>🏛 جایگاه ایران‌زمین در این قصه</span>
        <strong>${iranVars.length ? iranVars[0].translated_title.slice(0, 42) + (iranVars[0].translated_title.length > 42 ? '…' : '') : 'همتای فرامنطقه‌ای / جهانی'}</strong>
        <span style="font-size:11px;">${conns.length.toLocaleString('fa-IR')} پیوند تطبیقی مستند</span>
      </div>
    </div>

    <!-- FULL NARRATIVE ESSAY -->
    ${story.long_summary ? `
      <div class="story-narrative-box">
        <div style="font-weight:900; color:var(--iran); margin-bottom:8px; font-size:15.5px;">📖 داستان از چه قرار است؟ (نمای کامل و ریشه‌یابی)</div>
        <div>${story.long_summary}</div>
      </div>` : ''}

    <!-- AUTHENTIC PERSIAN CLASSICAL VERSES (GANJOOR) -->
    ${(story.verses && story.verses.length) ? `
      <div class="verses-box">
        <div style="font-weight:900; color:var(--iran); font-size:15px;">📜 ابیات مستند در ادب فارسی (گنجور)</div>
        ${story.verses.map(v => `
          <div>
            <div class="verse-row">
              <span>${v.m1}</span>
              <span>${v.m2}</span>
            </div>
            <div class="verse-meta" style="margin-top:6px;">
              <span>${v.poet} — ${v.work}</span>
              ${v.ganjoor_url ? `<a href="${v.ganjoor_url}" target="_blank" rel="noopener">مطالعه متن کامل در گنجور ↗</a>` : ''}
            </div>
          </div>
        `).join('')}
      </div>` : ''}

    <!-- ACT 2: UNIFIED VISUAL STAGE (SEGMENTED SWITCHER: MAP vs FUNNEL) -->
    <div id="act-stage" class="section-card">
      <div class="section-title">
        <span>۲. تجسم مسیر این قصه در فضا و زمان</span>
        <div class="stage-tabs">
          <button id="btn-stage-map" class="active" onclick="switchStoryStage('map')">🗺 نقشه جهان و سفر گام‌به‌گام</button>
          <button id="btn-stage-funnel" onclick="switchStoryStage('funnel')">🔻 فانل انتقال میان اقوام</button>
        </div>
      </div>

      <!-- STAGE A: ZOOMABLE WORLD MAP + JOURNEY -->
      <div id="story-stage-map">
        <div class="text-xs muted" style="display:flex; gap:14px; flex-wrap:wrap; margin-bottom:10px;">
          <span><strong style="color:var(--iran);">●</strong> ایران‌زمین</span>
          <span><strong style="color:var(--origin);">━━</strong> ریشه مشترک</span>
          <span><strong style="color:var(--diffusion);">┅┅</strong> انتقال فرهنگی</span>
          <span><strong style="color:var(--independent);">···</strong> پیدایش مستقل</span>
        </div>
        <div class="map-and-journey ${journey ? '' : 'full'}">
          <div class="map-stage ltr">
            <div class="zoom-controls">
              <button id="s-zoom-in" type="button">+</button>
              <button id="s-zoom-out" type="button">−</button>
              <button id="s-zoom-reset" type="button" style="font-size:11px;">⟲</button>
            </div>
            <svg id="story-map-svg" viewBox="0 0 960 450" style="width:100%; height:auto; display:block; cursor:grab;"></svg>
          </div>
          ${journey ? `<div id="story-journey-box" class="subcard" style="border-color:var(--border-strong); display:flex; flex-direction:column; gap:10px;"></div>` : ''}
        </div>
      </div>

      <!-- STAGE B: HISTORICAL FUNNEL FLOW -->
      <div id="story-stage-funnel" class="hidden">
        <div class="map-stage" style="padding:8px;">
          <svg id="story-inline-funnel-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="story-inline-funnel-detail" class="subcard" style="margin-top:12px; border-color:var(--border-strong);"></div>
      </div>
    </div>

    <!-- ACT 3: CHRONOLOGICAL TIMELINE WITH YEAR & KM CONNECTORS -->
    <div id="act-timeline" class="section-card">
      <div class="section-title">
        <span>۳. سیر تاریخی و جغرافیایی همه نسخه‌ها (از کهن‌ترین تا جدیدترین)</span>
        <span class="text-xs muted" style="font-weight:400;">فاصله زمانی و کیلومتری روی کره زمین به‌صورت خودکار محاسبه شده است</span>
      </div>
      <div class="chrono-list">
        ${vars.map((v, i) => {
          let connectorHtml = '';
          if (i > 0) {
            const prev = vars[i - 1];
            const timeGap = formatYearGap(prev.estimated_composition_year, v.estimated_composition_year);
            const km = haversineKm(prev.latitude, prev.longitude, v.latitude, v.longitude);
            const distText = km != null
              ? (km < 80 ? 'در همان ناحیه جغرافیایی' : `حدود ${km.toLocaleString('fa-IR')} کیلومتر فاصله تا ${v.culture_name}`)
              : '';
            connectorHtml = `
              <div class="chrono-connector">
                <div class="chrono-line"></div>
                <div class="gap-pill">
                  <span>⏱ <strong>${timeGap}</strong></span>
                  ${distText ? `<span class="muted">·</span><span>📍 ${distText}</span>` : ''}
                </div>
              </div>`;
          }
          return connectorHtml + `
            <article class="variant-card ${v.is_iran ? 'is-iran' : ''}">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                  <span class="chip ${v.is_iran ? 'chip-iran' : (i === 0 ? 'chip-origin' : '')}">${(i + 1).toLocaleString('fa-IR')}. ${v.culture_name}</span>
                  ${i === 0 ? `<span class="chip chip-origin">★ کهن‌ترین گواه</span>` : ''}
                  ${v.place_name ? (v.pleiades_uri
                    ? `<a class="chip" href="${v.pleiades_uri}" target="_blank" rel="noopener" style="text-decoration:none;">📍 ${v.place_name} (Pleiades ↗)</a>`
                    : `<span class="chip">📍 ${v.place_name}</span>`) : ''}
                </div>
                <span class="chip" style="font-weight:700;">${v.estimated_composition_date || fmtYr(v.estimated_composition_year)}</span>
              </div>
              <h3 style="margin:2px 0; font-size:16.5px; font-weight:800;">${v.translated_title}</h3>
              ${(v.hero_role || v.antagonist_role) ? `
                <div class="variant-meta-pills">
                  ${v.hero_role ? `<span class="chip">قهرمان: ${v.hero_role}</span>` : ''}
                  ${v.antagonist_role ? `<span class="chip">چالش/رقیب: ${v.antagonist_role}</span>` : ''}
                </div>` : ''}
              <div class="variant-text"><strong>داستان چه می‌گوید؟</strong> ${v.documented_level_1}</div>
              ${v.interpretation_level_2 ? `<div class="variant-link-text"><strong style="color:var(--primary);">چطور به نسخه‌های دیگر وصل می‌شود؟</strong> ${v.interpretation_level_2}</div>` : ''}
              <div class="text-xs muted" style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px; padding-top:4px;">
                <span><strong>منبع کهن:</strong> ${v.source_title || '—'}</span>
                ${v.hypothesis_level_3 ? `<span style="color:var(--iran);">${v.hypothesis_level_3}</span>` : ''}
              </div>
            </article>`;
        }).join('')}
      </div>
    </div>

    <!-- ACT 4: BUILT-IN SIDE-BY-SIDE COMPARISON -->
    ${vars.length >= 2 ? `
      <div id="act-compare" class="section-card">
        <div class="section-title">
          <span>۴. مقایسه روبه‌روی دو نسخه از همین قصه</span>
          <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
            <select id="st-cmp-a">${vars.map(v => `<option value="${v.variant_id}">${v.translated_title} (${v.culture_name})</option>`).join('')}</select>
            <span class="text-xs muted">در برابر</span>
            <select id="st-cmp-b">${vars.map(v => `<option value="${v.variant_id}">${v.translated_title} (${v.culture_name})</option>`).join('')}</select>
          </div>
        </div>
        <div id="st-cmp-body" class="grid-2"></div>
      </div>` : ''}

    <!-- ACT 5: SCIENTIFIC CODES & HYPOTHESES -->
    <div id="act-science" class="section-card" style="display:flex; flex-direction:column; gap:14px;">
      <h2 class="section-title" style="margin:0;">۵. شناسنامه علمی و رده‌بندی بین‌المللی</h2>
      <div class="sci-codes-bar">
        ${story.atu_code && story.atu_code !== '—' ? `<span class="sci-code-pill"><strong>کد ATU:</strong> ${story.atu_code}</span>` : ''}
        ${story.thompson_motifs && story.thompson_motifs !== '—' ? `<span class="sci-code-pill"><strong>موتیف تامپسون:</strong> ${story.thompson_motifs}</span>` : ''}
        ${story.berezkin_codes && story.berezkin_codes !== '—' ? `<span class="sci-code-pill"><strong>کاتالوگ برزکین:</strong> ${story.berezkin_codes}</span>` : ''}
        ${story.marzolph_code && story.marzolph_code !== '—' ? `<span class="sci-code-pill" style="border-color:var(--iran);"><strong>رده‌بندی مارزلف (ایران):</strong> ${story.marzolph_code}</span>` : ''}
        ${story.sefaria_url ? `<a class="sci-code-pill" href="${story.sefaria_url}" target="_blank" rel="noopener" style="border-color:var(--origin); text-decoration:none;"><strong>متن منبع Sefaria:</strong> ${story.sefaria_ref || 'مشاهده'} ↗</a>` : ''}
      </div>
      ${(() => {
        const mg = DATA.myth.motifGraph;
        if (!mg?.bridges?.length) return '';
        const relatedMap = new Map();
        const catMap = new Map((mg.catalog || []).map(m => [m.motif_code, m]));
        mg.bridges.forEach(b => {
          const other = b.story_a === story.story_id ? b.story_b : (b.story_b === story.story_id ? b.story_a : null);
          if (!other) return;
          if (!relatedMap.has(other)) relatedMap.set(other, []);
          relatedMap.get(other).push(catMap.get(b.motif_code) || { motif_code: b.motif_code, title_fa: b.motif_code });
        });
        if (!relatedMap.size) return '';
        return `
          <div class="subcard" style="border-color:var(--border-strong);">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
              <strong style="color:var(--iran); font-size:14px;">🕸 قصه‌های هم‌موتیف (کشف خودکار توسط موتور Motif-Graph)</strong>
              <button onclick="openMotifGraphView('${[...relatedMap.values()][0][0].motif_code}')" style="font-size:11.5px; padding:4px 10px;">باز کردن گراف کامل موتیف‌ها ↗</button>
            </div>
            <div class="grid-3">
              ${[...relatedMap.entries()].map(([osid, mlist]) => {
                const om = STORY_META[osid] || { title: osid, icon: '📖' };
                return `<div style="padding:10px 12px; border-radius:10px; background:var(--surface); border:1px solid var(--border); cursor:pointer; display:flex; flex-direction:column; gap:6px;" onclick="openStory('${osid}', true)">
                  <div style="font-weight:800; font-size:13px;">${om.icon || '📖'} ${om.title}</div>
                  <div style="display:flex; flex-wrap:wrap; gap:4px;">
                    ${mlist.map(m => `<span class="chip chip-origin" style="font-size:10.5px;">${m.motif_code}: ${m.title_fa.slice(0, 26)}${m.title_fa.length > 26 ? '…' : ''}</span>`).join('')}
                  </div>
                </div>`;
              }).join('')}
            </div>
          </div>`;
      })()}
      ${hyps.length ? `
        <div class="grid-2">
          ${hyps.map(h => {
            const sup = (h.evidences || []).filter(e => e.supports_or_challenges === 'supports');
            const opp = (h.evidences || []).filter(e => e.supports_or_challenges === 'challenges');
            return `<div class="subcard text-xs" style="display:flex; flex-direction:column; gap:8px;">
              <div style="display:flex; justify-content:space-between; gap:6px;"><strong>${h.title}</strong><span class="chip">${h.hypothesis_type} · ${h.confidence_level}</span></div>
              <div class="muted">${h.claim}</div>
              <div><strong style="color:var(--origin);">شواهد موافق:</strong> ${sup.map(e => e.observation).join(' | ') || '—'}</div>
              <div><strong style="color:var(--diffusion);">شواهد مخالف و محدودیت‌ها:</strong> ${opp.map(e => e.observation).join(' | ') || '—'}</div>
            </div>`;
          }).join('')}
        </div>` : ''}
    </div>
  `;

  renderStoryMap(vars, conns, journey);
  if (journey) renderStoryJourneyPanel(journey);
  if (vars.length >= 2) {
    const selA = document.getElementById('st-cmp-a');
    const selB = document.getElementById('st-cmp-b');
    const iranV = vars.find(v => v.is_iran) || vars[0];
    const otherV = vars.find(v => v.variant_id !== iranV.variant_id) || vars[1];
    selA.value = iranV.variant_id;
    selB.value = otherV.variant_id;
    selA.addEventListener('change', () => renderStoryCompare(vars, conns));
    selB.addEventListener('change', () => renderStoryCompare(vars, conns));
    renderStoryCompare(vars, conns);
  }
}

function renderStoryMap(vars, conns, journey) {
  const rootSvg = d3.select('#story-map-svg');
  rootSvg.selectAll('*').remove();

  const defs = rootSvg.append('defs');
  [['arr-orig','var(--origin)'],['arr-diff','var(--diffusion)']].forEach(([id, col]) => {
    defs.append('marker').attr('id', id).attr('viewBox','0 0 10 10').attr('refX',8).attr('refY',5)
      .attr('markerWidth',5.5).attr('markerHeight',5.5).attr('orient','auto-start-reverse')
      .append('path').attr('d','M 0 1 L 10 5 L 0 9 z').attr('fill', col);
  });

  const svg = rootSvg.append('g');

  // Semantic Zoom: map scales up while pins/badges counter-scale to stay crisp!
  storyZoomBehavior = d3.zoom().scaleExtent([1, 10]).on('zoom', e => {
    const k = e.transform.k;
    svg.attr('transform', e.transform);
    svg.selectAll('.land-path').attr('stroke-width', 0.7 / k);
    svg.selectAll('.story-arc').attr('stroke-width', 2.2 / Math.pow(k, 0.7));
    svg.selectAll('.pin-group').attr('transform', function () {
      return `translate(${this.dataset.x},${this.dataset.y}) scale(${1 / Math.pow(k, 0.82)})`;
    });
    svg.selectAll('.step-badge').attr('transform', function () {
      return `translate(${this.dataset.x},${this.dataset.y}) scale(${1 / Math.pow(k, 0.82)})`;
    });
  });
  rootSvg.call(storyZoomBehavior);

  document.getElementById('s-zoom-in').onclick = () => rootSvg.transition().duration(200).call(storyZoomBehavior.scaleBy, 1.6);
  document.getElementById('s-zoom-out').onclick = () => rootSvg.transition().duration(200).call(storyZoomBehavior.scaleBy, 0.625);
  document.getElementById('s-zoom-reset').onclick = () => rootSvg.transition().duration(220).call(storyZoomBehavior.transform, d3.zoomIdentity);

  if (window.LAND?.features) {
    svg.append('g').selectAll('path').data(window.LAND.features).join('path')
      .attr('class', 'land-path')
      .attr('d', worldPath).attr('fill','var(--surface)').attr('stroke','var(--border)').attr('stroke-width',0.7);
  }

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));

  conns.forEach(c => {
    const v1 = vMap.get(c.source_variant_id), v2 = vMap.get(c.target_variant_id);
    if (!v1 || !v2 || v1.latitude == null || v2.latitude == null) return;
    const p1 = worldProj([v1.longitude, v1.latitude]), p2 = worldProj([v2.longitude, v2.latitude]);
    if (!p1 || !p2 || Math.abs(p2[0] - p1[0]) > 620) return;
    const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2 - Math.min(72, Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) * 0.22);
    const meta = MECH_META[c.relationship_type];
    svg.append('path')
      .attr('d', `M ${p1[0]} ${p1[1]} Q ${mx} ${Math.max(12, my)} ${p2[0]} ${p2[1]}`)
      .attr('class', 'story-arc arc-flow')
      .attr('fill','none').attr('stroke', meta.color).attr('stroke-width', 2.2)
      .attr('stroke-dasharray', meta.dash === 'none' ? '10,4' : meta.dash)
      .attr('opacity', 0.85).attr('marker-end', meta.marker)
      .style('cursor','pointer')
      .on('mouseenter', evt => showTip(evt, `<strong style="color:${meta.color};">${meta.label} (${c.confidence_level})</strong><br>${c.connection_description}`))
      .on('mouseleave', hideTip);
  });

  const iranPt = worldProj([53, 33]);
  if (iranPt) {
    svg.append('circle').attr('cx', iranPt[0]).attr('cy', iranPt[1]).attr('r', 16)
      .attr('fill','none').attr('stroke','var(--iran)').attr('stroke-dasharray','3,3').attr('opacity',0.4);
  }

  // Greedy 2D label-collision avoidance so Near-East labels never overlap at default zoom!
  const placedLabels = [];
  const labelOffsets = [
    [0, -12], [0, 22], [38, -10], [-38, -10], [0, -26], [42, 16], [-42, 16], [0, 34]
  ];

  vars.forEach(v => {
    if (v.latitude == null) return;
    const pt = worldProj([v.longitude, v.latitude]);
    if (!pt) return;
    const shortName = v.culture_name.split('(')[0].trim();
    const estW = Math.max(46, shortName.length * 5.6);
    const estH = 14;

    let chosen = labelOffsets[0];
    for (const [ox, oy] of labelOffsets) {
      const lx = pt[0] + ox, ly = pt[1] + oy;
      const collides = placedLabels.some(p =>
        Math.abs(lx - p.x) < (estW + p.w) * 0.48 && Math.abs(ly - p.y) < estH
      );
      if (!collides) { chosen = [ox, oy]; break; }
    }
    placedLabels.push({ x: pt[0] + chosen[0], y: pt[1] + chosen[1], w: estW });

    const g = svg.append('g').attr('class', 'map-node pin-group')
      .attr('data-x', pt[0]).attr('data-y', pt[1])
      .attr('transform', `translate(${pt[0]},${pt[1]})`)
      .on('mouseenter', evt => showTip(evt, `<strong>${v.translated_title}</strong><br><span style="color:var(--iran);">${v.culture_name}</span> · ${v.estimated_composition_date || ''}`))
      .on('mouseleave', hideTip);
    if (v.is_iran) g.append('circle').attr('cx', 0).attr('cy', 0).attr('class', 'pulse-ring').attr('fill', 'none').attr('stroke', 'var(--iran)').attr('stroke-width', 2);
    g.append('circle').attr('cx', 0).attr('cy', 0).attr('r', v.is_iran ? 7.5 : 5.5)
      .attr('fill', v.is_iran ? 'var(--iran)' : 'var(--origin)').attr('stroke', 'var(--bg)').attr('stroke-width', 1.8);
    if (Math.hypot(chosen[0], chosen[1]) > 18) {
      g.append('line').attr('x1', 0).attr('y1', 0).attr('x2', chosen[0] * 0.72).attr('y2', chosen[1] * 0.72)
        .attr('stroke', v.is_iran ? 'var(--iran)' : 'rgba(148,163,184,0.55)').attr('stroke-width', 0.9);
    }
    g.append('text').attr('x', chosen[0]).attr('y', chosen[1]).attr('text-anchor', 'middle')
      .attr('fill', v.is_iran ? 'var(--iran)' : 'var(--text)').attr('font-size', 10).attr('font-weight', v.is_iran ? 800 : 600)
      .style('paint-order', 'stroke').style('stroke', 'var(--bg)').style('stroke-width', '3.2px')
      .text(shortName);
  });

  if (journey?.stops) {
    journey.stops.forEach((st, idx) => {
      const pt = worldProj([st.lon, st.lat]);
      if (!pt) return;
      const isAct = idx === activeJourneyStep;
      const g = svg.append('g').attr('class', 'map-node step-badge')
        .attr('data-x', pt[0]).attr('data-y', pt[1] + 15)
        .attr('transform', `translate(${pt[0]},${pt[1] + 15})`)
        .on('click', () => { activeJourneyStep = idx; renderStoryMap(vars, conns, journey); renderStoryJourneyPanel(journey); });
      g.append('circle').attr('cx', 0).attr('cy', 0).attr('r', isAct ? 11 : 8.5)
        .attr('fill', isAct ? 'var(--iran)' : 'var(--bg)').attr('stroke', 'var(--iran)').attr('stroke-width', 2);
      g.append('text').attr('x', 0).attr('y', 3.5).attr('text-anchor', 'middle')
        .attr('fill', isAct ? '#060a13' : 'var(--iran)').attr('font-size', 10).attr('font-weight', 900)
        .text(st.step.toLocaleString('fa-IR'));
    });
  }
}

function renderStoryJourneyPanel(j) {
  const st = j.stops[activeJourneyStep] || j.stops[0];
  const box = document.getElementById('story-journey-box');
  if (!box) return;
  box.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center;">
      <span class="chip chip-iran">ایستگاه ${st.step.toLocaleString('fa-IR')} از ${j.stops.length.toLocaleString('fa-IR')}</span>
      <span class="text-xs muted">${st.period}</span>
    </div>
    <h3 style="margin:0; font-size:15.5px; color:var(--iran);">${st.label}</h3>
    <div class="text-xs"><strong>اقوام و سازندگان:</strong> ${st.people}</div>
    <div class="text-xs muted"><strong>ویژگی محیطی و فرهنگی:</strong> ${st.peopleTraits}</div>
    <div class="text-xs" style="border-top:1px solid var(--border); padding-top:8px;">
      <strong style="color:var(--origin);">دگرگونی قصه در این ایستگاه:</strong> ${st.transformation}
    </div>
    <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; margin-top:auto; padding-top:8px;">
      <button id="j-prev" ${activeJourneyStep === 0 ? 'disabled style="opacity:0.4;"' : ''}>قبلی</button>
      <div style="display:flex; gap:4px; flex-wrap:wrap;">
        ${j.stops.map((s, i) => `<button class="j-dot ${i === activeJourneyStep ? 'active' : ''}" data-idx="${i}" style="padding:3px 8px; font-size:11px;">${s.step.toLocaleString('fa-IR')}</button>`).join('')}
      </div>
      <button id="j-next" ${activeJourneyStep >= j.stops.length - 1 ? 'disabled style="opacity:0.4;"' : ''}>بعدی</button>
    </div>
  `;
  const vars = DATA.myth.variants.filter(v => v.story_id === activeStoryId);
  const conns = DATA.myth.connections.filter(c => c.story_id === activeStoryId);
  box.querySelectorAll('.j-dot').forEach(b => b.onclick = () => {
    activeJourneyStep = Number(b.dataset.idx);
    renderStoryMap(vars, conns, j); renderStoryJourneyPanel(j);
  });
  document.getElementById('j-prev').onclick = () => {
    if (activeJourneyStep > 0) { activeJourneyStep--; renderStoryMap(vars, conns, j); renderStoryJourneyPanel(j); }
  };
  document.getElementById('j-next').onclick = () => {
    if (activeJourneyStep < j.stops.length - 1) { activeJourneyStep++; renderStoryMap(vars, conns, j); renderStoryJourneyPanel(j); }
  };
}

function renderStoryCompare(vars, conns) {
  const vA = vars.find(v => v.variant_id === document.getElementById('st-cmp-a').value);
  const vB = vars.find(v => v.variant_id === document.getElementById('st-cmp-b').value);
  if (!vA || !vB) return;
  const conn = conns.find(c =>
    (c.source_variant_id === vA.variant_id && c.target_variant_id === vB.variant_id) ||
    (c.source_variant_id === vB.variant_id && c.target_variant_id === vA.variant_id)
  );
  const card = v => `<div class="variant-card ${v.is_iran ? 'is-iran' : ''} text-xs">
    <h3 style="margin:0; font-size:15px; ${v.is_iran ? 'color:var(--iran);' : ''}">${v.translated_title} (${v.culture_name})</h3>
    <div class="muted">${v.estimated_composition_date || ''} · ${v.source_title || ''}</div>
    <div><strong>قهرمان:</strong> ${v.hero_role || '—'} | <strong>رقیب:</strong> ${v.antagonist_role || '—'}</div>
    <div><strong>ابزار/روش:</strong> ${v.weapon_or_method || '—'}</div>
    <div class="variant-text">${v.documented_level_1}</div>
  </div>`;
  const banner = conn
    ? `<div class="subcard text-xs" style="grid-column:1/-1;"><strong>رابطه علمی ثبت‌شده:</strong> ${conn.connection_description} <span style="color:${MECH_META[conn.relationship_type].color}; font-weight:700;">(${MECH_META[conn.relationship_type].label} · ${conn.confidence_level})</span></div>`
    : `<div class="subcard text-xs muted" style="grid-column:1/-1;">ارتباط مستقیم ثبت‌شده‌ای میان این دو نسخه وجود ندارد.</div>`;
  document.getElementById('st-cmp-body').innerHTML = banner + card(vA) + card(vB);
}

function openRandomStory() {
  if (!DATA?.myth?.stories?.length) return;
  const list = DATA.myth.stories.filter(s => s.story_id !== activeStoryId);
  const pick = list[Math.floor(Math.random() * list.length)];
  if (pick) openStory(pick.story_id, true);
}

// =========================================================================
// PAGE 4: IRAN-ZAMIN 12-ERA TIMELINE & ZOOM MAP
// =========================================================================
function renderIranPage() {
  const era = DATA.iran.timeline[activeIranEra];
  document.getElementById('iran-era-name').textContent = era.nameFa;
  document.getElementById('iran-era-period').textContent = era.periodDisplay;
  document.getElementById('iran-era-desc').textContent = era.keyAchievementFa || '';
  document.getElementById('iran-world-desc').textContent = era.worldSyncFa || '';

  const svg = d3.select('#iran-map-svg');
  svg.selectAll('*').remove();
  if (window.LAND?.features) {
    svg.append('g').selectAll('path').data(window.LAND.features).join('path')
      .attr('d', iranPath).attr('fill','var(--surface)').attr('stroke','var(--border)').attr('stroke-width',1.1);
  }
  const terr = IRAN_TERRITORIES[era.id] || IRAN_TERRITORIES.qajar_pahlavi_modern;
  svg.append('path').datum(safePolygon(terr)).attr('d', iranPath)
    .attr('fill','var(--iran)').attr('fill-opacity',0.22).attr('stroke','var(--iran)').attr('stroke-width',2).attr('stroke-dasharray','6,3');

  IRAN_LANDMARKS.forEach(site => {
    const [x, y] = iranProj([site.lon, site.lat]);
    const isSel = site.id === selectedIranSite;
    const isAct = (site.eras || []).includes(era.id);
    const g = svg.append('g').attr('class','map-node').attr('opacity', (isSel || isAct) ? 1 : 0.34)
      .on('click', () => { selectedIranSite = site.id; renderIranPage(); });
    if (isSel || isAct) g.append('circle').attr('cx',x).attr('cy',y).attr('class','pulse-ring').attr('fill','none').attr('stroke', isSel ? 'var(--iran)' : 'var(--origin)').attr('stroke-width',2);
    g.append('circle').attr('cx',x).attr('cy',y).attr('r', isSel ? 9 : (isAct ? 7.5 : 5.5))
      .attr('fill', isSel ? 'var(--iran)' : (isAct ? 'var(--origin)' : 'var(--primary)')).attr('stroke','var(--bg)').attr('stroke-width',2);
    g.append('text').attr('x',x).attr('y',y - 12).attr('text-anchor','middle')
      .attr('fill', isSel ? 'var(--iran)' : 'var(--text)').attr('font-size', isSel ? 12 : 10.5).attr('font-weight', (isSel || isAct) ? 800 : 500)
      .style('paint-order','stroke').style('stroke','var(--bg)').style('stroke-width','3px').text(site.name);
  });

  const site = IRAN_LANDMARKS.find(s => s.id === selectedIranSite) || IRAN_LANDMARKS[0];
  document.getElementById('iran-site-panel').innerHTML = `
    <span class="chip chip-iran" style="align-self:start;">${site.kind}</span>
    <h2 style="margin:0;">${site.name}</h2>
    <div class="text-xs"><strong style="color:var(--primary);">باستان‌شناسی و تاریخ:</strong> ${site.arch}</div>
    <div class="text-xs"><strong style="color:var(--iran);">اسطوره و حماسه:</strong> ${site.myth}</div>
    <div style="display:flex; flex-direction:column; gap:6px; margin-top:4px;">
      <strong class="text-xs">قصه‌های مرتبط با این مکان:</strong>
      ${site.stories.map(sid => `<button onclick="openStory('${sid}', true)" style="justify-content:space-between;">
        <span>${STORY_META[sid]?.title || sid}</span><span style="color:var(--iran);">←</span>
      </button>`).join('')}
    </div>
  `;
}

function renderIranInventions() {
  document.getElementById('iran-inventions').innerHTML = DATA.iran.thematicPanels.map(p => `
    <div class="subcard text-xs" style="display:flex; flex-direction:column; gap:7px;">
      <h3 style="margin:0; color:var(--iran);">${p.titleFa || p.titleEn}</h3>
      ${(p.items || []).map(it => `<div><strong>${it.nameFa}:</strong> <span class="muted">${it.detailFa}</span></div>`).join('')}
    </div>
  `).join('');
}

function openArchive(src, title) {
  document.getElementById('archive-title').textContent = title;
  document.getElementById('archive-iframe').src = src;
  document.getElementById('archive-box').classList.remove('hidden');
  document.getElementById('archive-box').scrollIntoView({ behavior: 'smooth' });
}

// =========================================================================
// NAVIGATION & GLOBAL EVENTS
// =========================================================================
document.querySelectorAll('.nav-btn').forEach(b => b.addEventListener('click', () => {
  const p = b.dataset.page;
  history.pushState(null, '', `#${p}`);
  showPage(p);
  if (p === 'funnel') renderFunnelPage();
  if (p === 'iran') renderIranPage();
}));
document.getElementById('home-search').addEventListener('input', renderHomeGrid);
document.getElementById('random-story-btn').addEventListener('click', openRandomStory);
document.getElementById('theme-toggle').addEventListener('click', () => document.body.classList.toggle('light'));
document.getElementById('iran-slider').addEventListener('input', e => { activeIranEra = Number(e.target.value); renderIranPage(); });
document.getElementById('iran-prev').addEventListener('click', () => { activeIranEra = Math.max(0, activeIranEra - 1); document.getElementById('iran-slider').value = String(activeIranEra); renderIranPage(); });
document.getElementById('iran-next').addEventListener('click', () => { activeIranEra = Math.min(DATA.iran.timeline.length - 1, activeIranEra + 1); document.getElementById('iran-slider').value = String(activeIranEra); renderIranPage(); });
document.getElementById('iran-play').addEventListener('click', () => {
  const btn = document.getElementById('iran-play');
  if (iranPlayTimer) { clearInterval(iranPlayTimer); iranPlayTimer = null; btn.textContent = '▶ پخش سفر زمانی'; }
  else { btn.textContent = '⏸ توقف'; iranPlayTimer = setInterval(() => { activeIranEra = (activeIranEra + 1) % DATA.iran.timeline.length; document.getElementById('iran-slider').value = String(activeIranEra); renderIranPage(); }, 2300); }
});
window.addEventListener('popstate', handleHash);

loadData();
