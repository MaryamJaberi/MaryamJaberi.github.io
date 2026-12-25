# گنجور نو

خوانش‌خانهٔ شعر فارسی: شعر را بخوان، بشنو و ببین کجای تاریخ، وزن و آرایه‌ها نشسته است. متن، فهرست و صوت از رابط عمومی گنجور می‌آید. در پورتفولیو با نام Slow Verse / «شعرِ آهسته» آمده. طراحی و ساخت: مریم جابری.

این سایت رسمی گنجور نیست.

https://maryamjaberi.github.io/ganjoor-no/

## ابزارها (`#/discover`)

- زمان و مکان: هم‌عصران (با دو نما: خط زمان و نقشهٔ زادگاه)، جای‌ها در شعر
- پیوندها: پل‌های تضمین، مردمان شعر (خاندان، پیوند و بیت گواه)
- زبان و صناعت: وزن‌ها، آرایه‌ها
- خواندن: جستجو (با واژه‌سنج درونش)، کتابخانه من؛ داده‌ها در صفحهٔ «درباره»

دسته‌بندی همه داده‌ها و اینکه هر ابزار از کدام می‌خواند: [DATA.md](DATA.md)

## اجرا روی کامپیوتر خودت

مرحلهٔ ساخت ندارد. در پوشهٔ مخزن `python3 -m http.server 8000` را بزن و `http://localhost:8000` را باز کن. باز کردن مستقیم `index.html` کافی نیست، چون `data.json` با آن خوانده نمی‌شود.

سایت زنده هر شش ساعت خودکار از `main` همین مخزن کپی می‌شود. بعد از هر تغییر `app.js` یا `styles.css` عدد `?v=` را در `index.html` یکی بالا ببر.

## تست‌ها

تست خودکار در این مخزن نیست؛ خزنده و مسیر کاربر در مخزن سایت اصلی، پوشهٔ `tests/`، است. آخرین بررسی دستی با مرورگر: ۲۴ دسامبر ۲۰۲۶، جزئیات در [STATUS.md](STATUS.md).

## Project docs

- [PARTNERS.md](PARTNERS.md) — partner card: none needed now (Persian)
- [STATUS.md](STATUS.md) — what works, what is half-done, known bugs (English)
- [GOALS.md](GOALS.md) — goals (approved 2026-12-04)
- [ROADMAP.md](ROADMAP.md) — milestones and issues with effort estimates
- [DATA.md](DATA.md) — data sources and which tool reads which data (Persian)
- [docs/project-brief.fa.md](docs/project-brief.fa.md) — goal, final decisions (Persian)
- [docs/viz-rules.fa.md](docs/viz-rules.fa.md) — visualization rules, the single source (Persian)
- [docs/claude-code-prompt.md](docs/claude-code-prompt.md) — starter prompt for Claude Code in this repo (Persian)
- [SECURITY.md](SECURITY.md) — reporting a vulnerability, no-secrets rule, privacy (Persian)
