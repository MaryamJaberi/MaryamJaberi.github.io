/* The living layer: relative times, Rotterdam's sky behind the product dock, filters, copy-email, and the loom. */
(() => {
  const lang = document.documentElement.lang || "en";
  const DAY = 864e5;

  // "2 hours ago" for every <time data-rel>
  const rtf = window.Intl && Intl.RelativeTimeFormat ? new Intl.RelativeTimeFormat(lang, { numeric: "auto" }) : null;
  if (rtf) document.querySelectorAll("time[data-rel]").forEach(el => {
    const t = Date.parse(el.getAttribute("datetime"));
    if (isNaN(t)) return;
    const min = Math.round((t - Date.now()) / 6e4);
    if (min > 5) return;
    const [v, u] = Math.abs(min) < 60 ? [min, "minute"] : Math.abs(min) < 1440 ? [Math.round(min / 60), "hour"]
      : Math.abs(min) < 43200 ? [Math.round(min / 1440), "day"] : [null];
    if (v !== null) el.textContent = rtf.format(v, u);
  });

  // Sun altitude over Rotterdam, in degrees
  function sunAltitude(date, lat = 51.92, lon = 4.48) {
    const r = Math.PI / 180, d = date / DAY + 2440587.5 - 2451545;
    const g = (357.529 + 0.98560028 * d) * r, q = 280.459 + 0.98564736 * d;
    const L = (q + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * r, e = (23.439 - 3.6e-7 * d) * r;
    const ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), dec = Math.asin(Math.sin(e) * Math.sin(L));
    const gmst = ((18.697374558 + 24.06570982441908 * d) % 24) * 15;
    const H = (gmst + lon) * r - ra;
    return Math.asin(Math.sin(lat * r) * Math.sin(dec) + Math.cos(lat * r) * Math.cos(dec) * Math.cos(H)) / r;
  }

  const dock = document.querySelector("[data-sky]");
  if (dock) {
    const a = sunAltitude(Date.now());
    const sky = a < -12 ? ["#121530", "#241E4E", 1] : a < -4 ? ["#1A204C", "#523B78", 1]
      : a < 4 ? ["#2B3368", "#7A4C6E", 1] : a < 18 ? ["#DCE5F8", "#F4E4DC", 0] : ["#D8E4FA", "#EFE8F6", 0];
    dock.style.setProperty("--sky1", sky[0]);
    dock.style.setProperty("--sky2", sky[1]);
    if (!sky[2]) dock.classList.add("day");
    if (sky[2]) {
      const ns = "http://www.w3.org/2000/svg";
      const svg = document.createElementNS(ns, "svg");
      svg.setAttribute("class", "dock-stars");
      svg.setAttribute("viewBox", "0 0 400 260");
      svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
      svg.setAttribute("aria-hidden", "true");
      let s = 11;
      const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
      for (let i = 0; i < 36; i++) {
        const c = document.createElementNS(ns, "circle");
        c.setAttribute("cx", (rnd() * 400).toFixed(1));
        c.setAttribute("cy", (rnd() * 260).toFixed(1));
        c.setAttribute("r", (0.5 + rnd() * 1.1).toFixed(2));
        c.setAttribute("opacity", (0.25 + rnd() * 0.55).toFixed(2));
        svg.appendChild(c);
      }
      dock.prepend(svg);
    }
    const cap = dock.querySelector(".sky-cap");
    if (cap) cap.hidden = false;
  }

  // Interactive 4-era mini-timeline inside Chrono Atlas spotlight
  const eraPanel = document.querySelector(".era-panel");
  if (eraPanel) {
    const ebtns = [...eraPanel.querySelectorAll(".era-btn")];
    const slots = [...eraPanel.querySelectorAll(".era-layer p")];
    ebtns.forEach(btn => btn.addEventListener("click", () => {
      ebtns.forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      const vals = [btn.dataset.earth, btn.dataset.life, btn.dataset.humans, btn.dataset.science];
      slots.forEach((p, idx) => { if (vals[idx] !== undefined) p.textContent = vals[idx]; });
    }));
  }

  // Interactive Visitor Lens switcher (All / PM / Design & Data)
  const lensWrap = document.querySelector(".lens-wrap");
  if (lensWrap) {
    const lbtns = [...lensWrap.querySelectorAll(".lbtn")];
    const note = lensWrap.querySelector(".lens-note");
    const cards = [...document.querySelectorAll(".features .feature[data-lens]")];
    lbtns.forEach(btn => btn.addEventListener("click", () => {
      const l = btn.dataset.lens;
      lbtns.forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      if (note && btn.dataset.note) note.textContent = btn.dataset.note;
      cards.forEach(c => {
        if (l === "all") { c.classList.remove("lens-hit", "lens-dim"); return; }
        const hit = (c.dataset.lens || "").split(" ").includes(l);
        c.classList.toggle("lens-hit", hit);
        c.classList.toggle("lens-dim", !hit);
      });
    }));
  }

  // Interactive filter bar for More Projects
  const fbar = document.querySelector(".filter-bar");
  if (fbar) {
    const btns = [...fbar.querySelectorAll(".fbtn")];
    const cards = [...document.querySelectorAll(".mlist li[data-kind]")];
    btns.forEach(btn => btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      btns.forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      cards.forEach(c => c.classList.toggle("filtered-hide", f !== "all" && c.dataset.kind !== f));
    }));
  }

  // One-click Copy email
  const copyBtn = document.querySelector(".copy-btn");
  if (copyBtn && navigator.clipboard) {
    copyBtn.addEventListener("click", () => {
      navigator.clipboard.writeText(copyBtn.dataset.copy).then(() => {
        const orig = copyBtn.textContent;
        copyBtn.textContent = copyBtn.dataset.done;
        setTimeout(() => { copyBtn.textContent = orig; }, 1800);
      }).catch(() => {});
    });
  }

  // The loom: move the shuttle to this week, and weave once when it comes into view
  const fig = document.querySelector(".loom-fig");
  if (!fig) return;
  const sh = fig.querySelector(".shuttle");
  if (sh) {
    const start = Date.parse(sh.dataset.start + "T00:00:00");
    const i = Math.floor((Date.now() - start) / (7 * DAY)) - +sh.dataset.w0;
    if (i >= 0 && i < 52) {
      const x0 = +sh.dataset.x0, cw = +sh.dataset.cw, w = +sh.dataset.w;
      const cx = sh.dataset.rtl === "1" ? w - x0 - i * cw - cw / 2 : x0 + i * cw + cw / 2;
      sh.firstElementChild.setAttribute("transform", `translate(${cx} 0)`);
    }
  }
  // A label that follows the cursor (or the finger) over the knots
  const tip = document.createElement("div");
  tip.className = "knot-tip"; tip.setAttribute("aria-hidden", "true");
  fig.appendChild(tip);
  fig.querySelectorAll(".knot").forEach(k => {
    const ttl = k.querySelector("title");
    if (ttl) { k.dataset.tip = ttl.textContent; k.setAttribute("role", "img"); k.setAttribute("aria-label", ttl.textContent); ttl.remove(); }
  });
  const place = e => {
    const r = fig.getBoundingClientRect();
    tip.style.left = Math.min(Math.max(e.clientX - r.left, 90), r.width - 90) + "px";
    tip.style.top = (e.clientY - r.top) + "px";
  };
  fig.addEventListener("pointerover", e => {
    const k = e.target.closest(".knot");
    if (!k) return;
    tip.textContent = k.dataset.tip; place(e); tip.classList.add("on");
  });
  fig.addEventListener("pointermove", e => { if (tip.classList.contains("on")) place(e); });
  fig.addEventListener("pointerout", e => { if (e.target.closest(".knot")) tip.classList.remove("on"); });

  if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  fig.classList.add("js");
  const io = new IntersectionObserver(es => {
    if (es.some(e => e.isIntersecting)) { fig.classList.add("in"); io.disconnect(); }
  }, { threshold: 0.3 });
  io.observe(fig);
})();
