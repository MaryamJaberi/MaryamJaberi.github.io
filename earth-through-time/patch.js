(function () {
  const eras = window.EARTH_ERAS || [];
  const slider = document.getElementById("time-slider");
  if (!slider || !window.I18N) return;
  let lang = window.EarthLang ? window.EarthLang.get() : "fa";
  const photoBlock = document.getElementById("photo-block");
  const photosEl = document.getElementById("photos");
  const photoHead = document.getElementById("photo-heading");
  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightbox-img");
  const lightboxCap = document.getElementById("lightbox-cap");
  const liteBtn = document.getElementById("ett-lite-btn");

  function t(k) { return (window.I18N[lang] && window.I18N[lang][k]) || k; }
  function field(era, name) {
    if (lang === "fa" && era[name + "Fa"]) return era[name + "Fa"];
    return era[name] || "";
  }
  function isLite() {
    return document.documentElement.classList.contains("obs-lite");
  }
  function setLite(on) {
    document.documentElement.classList.toggle("obs-lite", on);
    if (liteBtn) {
      liteBtn.setAttribute("aria-pressed", String(on));
      liteBtn.textContent = on ? (lang === "en" ? "Lite: ON" : "سبک: روشن") : (lang === "en" ? "Lite Mode" : "حالت سبک");
    }
    try { localStorage.setItem("obs-lite", on ? "1" : "0"); } catch (_) {}
    paint();
  }
  if (liteBtn) {
    liteBtn.addEventListener("click", function () { setLite(!isLite()); });
    try { if (localStorage.getItem("obs-lite") === "1") setLite(true); } catch (_) {}
  }

  function applyChrome() {
    document.documentElement.lang = lang === "fa" ? "fa" : "en";
    document.documentElement.dir = lang === "fa" ? "rtl" : "ltr";
    document.querySelectorAll("[data-i]").forEach(function (el) {
      el.textContent = t(el.getAttribute("data-i"));
    });
    var fa = document.getElementById("lang-fa");
    var en = document.getElementById("lang-en");
    if (fa) fa.classList.toggle("on", lang === "fa");
    if (en) en.classList.toggle("on", lang === "en");
    if (liteBtn) {
      var on = isLite();
      liteBtn.textContent = on ? (lang === "en" ? "Lite: ON" : "سبک: روشن") : (lang === "en" ? "Lite Mode" : "حالت سبک");
    }
    document.title = lang === "fa" ? (t("title") + " — خانهٔ ۱ اطلس همه‌چیز") : t("title");
  }
  function currentEra() {
    var i = Number(slider.value) || 0;
    return eras[i] || eras[0];
  }
  function paint() {
    if (window.__atlasRefresh) window.__atlasRefresh();
    var era = currentEra();
    if (!era) return;
    var whenEl = document.getElementById("era-when");
    var nameEl = document.getElementById("era-name");
    var badgeEl = document.getElementById("era-badge");
    var titleEl = document.getElementById("card-title");
    var bodyEl = document.getElementById("card-body");
    var noteEl = document.getElementById("card-note");
    if (whenEl) whenEl.textContent = field(era, "yearLabel");
    if (nameEl) nameEl.textContent = field(era, "title");
    if (badgeEl) badgeEl.textContent = field(era, "epoch");
    var selected = document.querySelector('.tabs button[aria-selected="true"]');
    var tab = (selected && selected.dataset.tab) || "earth";
    if (titleEl) {
      titleEl.textContent = ({ earth: t("earthHead"), life: t("lifeHead"), humans: t("humansHead"), science: t("scienceHead") })[tab];
    }
    if (bodyEl) {
      if (tab === "earth") bodyEl.textContent = field(era, "geology") + " " + field(era, "climate");
      else if (tab === "life") bodyEl.textContent = t("plantsLabel") + field(era, "plants") + "\n\n" + t("animalsLabel") + field(era, "animals");
      else if (tab === "humans") bodyEl.textContent = field(era, "humans");
      else bodyEl.textContent = field(era, "scienceThen");
    }
    if (noteEl) {
      var future = era.category === "future";
      noteEl.className = "note" + (future ? " future-warn" : "");
      noteEl.textContent = (future ? t("projection") : t("uncertainty")) + field(era, "uncertainty") + t("sources") + field(era, "sources");
    }
    if (photoHead) photoHead.textContent = t("photos");
    var imgs = era.images || [];
    if (photoBlock) {
      photoBlock.hidden = isLite() || !imgs.length;
    }
    if (photosEl) {
      if (isLite() || !imgs.length) {
        photosEl.innerHTML = "";
      } else {
        photosEl.innerHTML = imgs.map(function (img) {
          var cap = (lang === "fa" ? (img.capFa || img.cap) : img.cap) || "";
          var safeCap = String(cap).replace(/"/g, "&quot;");
          return "<figure><img src=\"" + img.src + "\" alt=\"" + safeCap + "\" loading=\"lazy\" referrerpolicy=\"no-referrer\" onerror=\"this.parentNode.style.display='none'\"><figcaption>" + cap + "</figcaption></figure>";
        }).join("");
        photosEl.querySelectorAll("figure").forEach(function (fig) {
          fig.addEventListener("click", function () {
            var img = fig.querySelector("img");
            var cap = fig.querySelector("figcaption");
            if (!img || !lightbox) return;
            lightboxImg.src = img.src;
            lightboxImg.alt = cap ? cap.textContent : "";
            lightboxCap.textContent = (cap ? cap.textContent : "") + " — " + t("credit");
            if (lightbox.showModal) lightbox.showModal();
          });
        });
      }
    }
  }
  ["input", "change"].forEach(function (ev) { slider.addEventListener(ev, function () { setTimeout(paint, 0); }); });
  document.querySelectorAll(".tabs button").forEach(function (btn) { btn.addEventListener("click", function () { setTimeout(paint, 0); }); });
  ["prev", "next", "play"].forEach(function (id) {
    var b = document.getElementById(id);
    if (b) b.addEventListener("click", function () { setTimeout(paint, 80); });
  });
  var faBtn = document.getElementById("lang-fa");
  var enBtn = document.getElementById("lang-en");
  if (faBtn) faBtn.addEventListener("click", function () {
    lang = "fa";
    try { localStorage.setItem("earth-time-lang", "fa"); } catch (_) {}
    if (location.search.indexOf("lang=en") !== -1) history.replaceState(null, "", location.pathname + "?lang=fa" + location.hash);
    applyChrome(); paint();
  });
  if (enBtn) enBtn.addEventListener("click", function () {
    lang = "en";
    try { localStorage.setItem("earth-time-lang", "en"); } catch (_) {}
    if (location.search.indexOf("lang=fa") !== -1) history.replaceState(null, "", location.pathname + "?lang=en" + location.hash);
    applyChrome(); paint();
  });
  if (lightbox) {
    var closeLb = document.getElementById("lightbox-close");
    if (closeLb) closeLb.addEventListener("click", function () { lightbox.close(); });
    lightbox.addEventListener("click", function (ev) { if (ev.target === lightbox) lightbox.close(); });
  }
  applyChrome();
  setTimeout(paint, 0);
  setTimeout(paint, 200);
})();
