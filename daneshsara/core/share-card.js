/* دانش‌سرا — موتورِ آفلاینِ ساخت کارت تصویری برای تلگرام، اینستاگرام، واتس‌اپ و کاور ویدیو.
   کاملاً روی دستگاه کاربر (HTML5 Canvas)، بدون سرور و بدون ردیابی. */
(() => {
  "use strict";
  if (window.DS_SHARE_CARD) return;

  function wrapLines(ctx, text, maxW) {
    const words = String(text || "").replace(/\s+/g, " ").trim().split(" ");
    const lines = [];
    let cur = "";
    for (const w of words) {
      const test = cur ? cur + " " + w : w;
      if (ctx.measureText(test).width > maxW && cur) {
        lines.push(cur);
        cur = w;
      } else {
        cur = test;
      }
    }
    if (cur) lines.push(cur);
    return lines;
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + w - r, y);
    ctx.quadraticCurveTo(x + w, y, x + w, y + r);
    ctx.lineTo(x + w, y + h - r);
    ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    ctx.lineTo(x + r, y + h);
    ctx.quadraticCurveTo(x, y + h, x, y + h - r);
    ctx.lineTo(x, y + r);
    ctx.quadraticCurveTo(x, y, x + r, y);
    ctx.closePath();
  }

  function renderCard(opts) {
    const format = opts.format === "story" ? "story" : "square";
    const W = 1080;
    const H = format === "story" ? 1920 : 1080;
    const cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    const ctx = cv.getContext("2d");

    const accent = opts.accent || "#0A6B60";
    const dark = !!opts.dark;
    const bg = dark ? "#141210" : "#F7F4EF";
    const card = dark ? "#1C1915" : "#FFFFFF";
    const ink = dark ? "#F7F4EF" : "#1C1915";
    const ink2 = dark ? "#C9C3B8" : "#5C574F";
    const line = dark ? "#2E2A24" : "#E8E4DC";

    ctx.direction = "rtl";
    ctx.textAlign = "right";
    ctx.textBaseline = "top";

    // Background + subtle accent glow
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);
    const g = ctx.createRadialGradient(W * 0.85, H * 0.1, 40, W * 0.85, H * 0.1, W * 0.85);
    g.addColorStop(0, accent + "28");
    g.addColorStop(1, "transparent");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    // Outer frame card
    const pad = 64;
    const topY = format === "story" ? 160 : 72;
    const cardH = H - topY - (format === "story" ? 190 : 88);
    ctx.fillStyle = card;
    roundRect(ctx, pad, topY, W - pad * 2, cardH, 34);
    ctx.fill();
    ctx.strokeStyle = line;
    ctx.lineWidth = 3;
    ctx.stroke();

    // Accent top bar
    ctx.fillStyle = accent;
    roundRect(ctx, pad, topY, W - pad * 2, 16, 12);
    ctx.fill();

    const innerR = W - pad - 56;
    const maxW = W - pad * 2 - 112;
    let y = topY + 56;

    // Kicker pill
    const kicker = opts.kicker || "دانش‌سرا · علم ساده، آمار واقعی ایران و ساختن فردا";
    ctx.font = '700 28px "Vazirmatn", Tahoma, sans-serif';
    const kw = Math.min(maxW, ctx.measureText(kicker).width + 48);
    ctx.fillStyle = accent + "20";
    roundRect(ctx, innerR - kw, y, kw, 52, 26);
    ctx.fill();
    ctx.fillStyle = accent;
    ctx.fillText(kicker, innerR - 24, y + 10);
    y += 82;

    // Headline
    ctx.fillStyle = ink;
    ctx.font = '800 54px "Vazirmatn", Tahoma, sans-serif';
    const hLines = wrapLines(ctx, opts.title || document.title.split("|")[0].trim(), maxW).slice(0, 3);
    for (const ln of hLines) {
      ctx.fillText(ln, innerR, y);
      y += 74;
    }
    y += 18;

    // Body summary
    ctx.fillStyle = ink2;
    ctx.font = '400 34px "Vazirmatn", Tahoma, sans-serif';
    const bLines = wrapLines(ctx, opts.body || "", maxW).slice(0, format === "story" ? 10 : 5);
    for (const ln of bLines) {
      ctx.fillText(ln, innerR, y);
      y += 56;
    }

    // Optional highlight bullets
    if (opts.points && opts.points.length) {
      y += 26;
      const pts = opts.points.slice(0, format === "story" ? 5 : 3);
      for (const pt of pts) {
        const pLines = wrapLines(ctx, pt, maxW - 54).slice(0, 2);
        const bh = pLines.length * 46 + 34;
        if (y + bh > topY + cardH - 120) break;
        ctx.fillStyle = bg;
        roundRect(ctx, pad + 56, y, maxW, bh, 18);
        ctx.fill();
        ctx.fillStyle = accent;
        roundRect(ctx, innerR - 8, y + 14, 8, bh - 28, 4);
        ctx.fill();
        ctx.fillStyle = ink;
        ctx.font = '600 29px "Vazirmatn", Tahoma, sans-serif';
        pLines.forEach((pl, i) => ctx.fillText(pl, innerR - 28, y + 16 + i * 46));
        y += bh + 16;
      }
    }

    // Footer strip inside card
    const footY = topY + cardH - 96;
    ctx.strokeStyle = line;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(pad + 56, footY);
    ctx.lineTo(innerR, footY);
    ctx.stroke();

    ctx.fillStyle = accent;
    ctx.font = '800 30px "Vazirmatn", Tahoma, sans-serif';
    ctx.fillText("دانش‌سرا · بی‌نام، علمی و آزاد", innerR, footY + 26);

    ctx.textAlign = "left";
    ctx.fillStyle = ink2;
    ctx.font = '600 24px ui-monospace, Menlo, Consolas, monospace';
    ctx.fillText("maryamjaberi.github.io/daneshsara", pad + 56, footY + 32);

    return cv;
  }

  async function downloadCard(opts) {
    if (document.fonts && document.fonts.ready) {
      try { await document.fonts.ready; } catch (_) {}
    }
    const cv = renderCard(opts);
    const a = document.createElement("a");
    a.download = (opts.filename || "daneshsara-card") + "-" + (opts.format || "square") + ".png";
    a.href = cv.toDataURL("image/png");
    a.click();
  }

  function extractPageDefaults() {
    const h1 = document.querySelector("h1");
    const lead = document.querySelector(".lead, .ds-act-lead, .cw-lead, p");
    const kicker = document.querySelector(".ds-act-kicker, .kicker, .ds-layer");
    const items = [...document.querySelectorAll(".dstep b, .art-title, .ds-fcard li, .card h3")]
      .map(el => el.textContent.trim().replace(/←/g, "").trim())
      .filter(t => t.length > 12 && t.length < 110)
      .slice(0, 3);
    const dark = document.documentElement.getAttribute("data-theme") === "dark";
    return {
      kicker: kicker ? kicker.textContent.trim().slice(0, 60) : "دانش‌سرا · علم ساده و ساختن فردا",
      title: h1 ? h1.textContent.trim().slice(0, 110) : document.title.split("|")[0].trim(),
      body: lead ? lead.textContent.trim().slice(0, 260) : "",
      points: items,
      dark
    };
  }

  function openModal(customOpts) {
    const opts = Object.assign(extractPageDefaults(), customOpts || {});
    let modal = document.getElementById("ds-share-modal");
    if (!modal) {
      const st = document.createElement("style");
      st.textContent = `
        #ds-share-modal{position:fixed;inset:0;z-index:96;background:rgba(0,0,0,.55);display:grid;place-items:center;padding:14px;overflow:auto}
        #ds-share-modal[hidden]{display:none}
        #ds-share-modal .box{width:min(100%,560px);background:var(--surface,#fff);color:var(--ink,#1c1915);border:1px solid var(--line-strong,#d4cfc5);border-radius:18px;padding:18px 20px;display:grid;gap:12px;direction:rtl}
        #ds-share-modal .top{display:flex;justify-content:space-between;align-items:center;gap:8px}
        #ds-share-modal h3{margin:0;font-size:1.05rem}
        #ds-share-modal .x{font:inherit;min-height:34px;padding:3px 12px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:transparent;color:inherit;cursor:pointer}
        #ds-share-modal .pv{background:var(--paper,#f7f4ef);border:1px solid var(--line,#e8e4dc);border-radius:12px;padding:10px;display:grid;place-items:center}
        #ds-share-modal canvas{max-width:100%;max-height:360px;width:auto;height:auto;border-radius:10px;box-shadow:0 4px 16px rgba(0,0,0,.12)}
        #ds-share-modal .row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
        #ds-share-modal .btn{font:inherit;font-size:.82rem;font-weight:700;min-height:38px;padding:6px 14px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer}
        #ds-share-modal .btn.pri{background:#0A6B60;border-color:#0A6B60;color:#fff}
        #ds-share-modal .btn[aria-pressed=true]{background:var(--ink,#1c1915);color:var(--paper,#f7f4ef);border-color:var(--ink,#1c1915)}
      `;
      document.head.appendChild(st);
      modal = document.createElement("div");
      modal.id = "ds-share-modal";
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-label", "ساخت کارت تصویری برای اشتراک‌گذاری");
      document.body.appendChild(modal);
    }

    let fmt = "square";
    let isDark = !!opts.dark;

    const draw = async () => {
      if (document.fonts && document.fonts.ready) { try { await document.fonts.ready; } catch (_) {} }
      const cv = renderCard({ ...opts, format: fmt, dark: isDark });
      const pv = modal.querySelector(".pv");
      pv.innerHTML = "";
      pv.appendChild(cv);
    };

    modal.innerHTML = `
      <div class="box">
        <div class="top">
          <h3>📤 ساخت کارت تصویری (تلگرام، اینستاگرام، یوتیوب)</h3>
          <button type="button" class="x" data-close="1">بستن</button>
        </div>
        <div class="row">
          <button type="button" class="btn" data-fmt="square" aria-pressed="true">مربع ۱:۱ (پست / تلگرام)</button>
          <button type="button" class="btn" data-fmt="story" aria-pressed="false">عمودی ۹:۱۶ (استوری / شورتس)</button>
          <button type="button" class="btn" data-dk="1" aria-pressed="${isDark}">پس‌زمینهٔ تاریک</button>
        </div>
        <div class="pv"></div>
        <div class="row">
          <button type="button" class="btn pri" data-dl="1">⬇ دانلود تصویر PNG با کیفیت بالا</button>
          <span style="font-size:.77rem;color:var(--ink-3)">کاملاً آفلاین روی دستگاه خودت ساخته می‌شود.</span>
        </div>
      </div>`;
    modal.hidden = false;
    draw();

    modal.onclick = e => {
      if (e.target === modal || e.target.closest("[data-close]")) { modal.hidden = true; return; }
      const fb = e.target.closest("[data-fmt]");
      if (fb) {
        fmt = fb.dataset.fmt;
        modal.querySelectorAll("[data-fmt]").forEach(b => b.setAttribute("aria-pressed", String(b === fb)));
        draw();
        return;
      }
      const db = e.target.closest("[data-dk]");
      if (db) {
        isDark = !isDark;
        db.setAttribute("aria-pressed", String(isDark));
        draw();
        return;
      }
      if (e.target.closest("[data-dl]")) {
        downloadCard({ ...opts, format: fmt, dark: isDark });
      }
    };
  }

  window.DS_SHARE_CARD = { renderCard, downloadCard, openModal };
})();
