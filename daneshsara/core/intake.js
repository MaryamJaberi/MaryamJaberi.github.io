/* دانش‌سرا — فرستندهٔ بی‌نام به صندوق ورودی اتاق فرمان (سرور اتحادیهٔ اروپا، insert-only).
   هیچ ایمیل، حساب کاربری، شناسهٔ دستگاه یا ردیاب ارسال نمی‌شود.
   اگر سرور در دسترس نبود یا کاربر آفلاین بود، بدون خطا در مرورگر خودش ذخیره می‌ماند. */
(() => {
  "use strict";
  if (window.DSIntake) return;

  const SB_URL = "https://wohfdenjiyolfchhnozb.supabase.co";
  const SB_KEY = "sb_publishable_0Orqe8Fw7SS_VCbAZz54ag_qxUZOZAt";
  const ENDPOINT = SB_URL + "/rest/v1/rpc/submit_daneshsara";

  function pageSlug() {
    try {
      const p = (location.pathname || "").replace(/^.*\/daneshsara\//, "");
      return (p || location.pathname || "").slice(0, 160);
    } catch (_) {
      return "";
    }
  }

  function sanitizePayload(obj) {
    if (!obj || typeof obj !== "object") return {};
    const out = {};
    const skip = new Set(["isMine", "ts", "email", "phone", "ip", "userAgent"]);
    Object.keys(obj).forEach(k => {
      if (skip.has(k)) return;
      const v = obj[k];
      if (v === undefined) return;
      if (typeof v === "string") {
        // Keep compact photo data URLs intact; trim normal text fields safely
        out[k] = k === "mediaData" ? v.slice(0, 230000) : v.trim().slice(0, 4000);
      } else {
        out[k] = v;
      }
    });
    return out;
  }

  async function send(kind, payload, opts) {
    const clean = sanitizePayload(payload);
    const body = JSON.stringify({
      p_kind: String(kind || ""),
      p_page: (opts && opts.page) || pageSlug(),
      p_payload: clean
    });
    try {
      const ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
      const timer = ctrl ? setTimeout(() => ctrl.abort(), 12000) : null;
      const res = await fetch(ENDPOINT, {
        method: "POST",
        headers: {
          "apikey": SB_KEY,
          "Content-Type": "application/json"
        },
        body,
        signal: ctrl ? ctrl.signal : undefined
      });
      if (timer) clearTimeout(timer);
      if (!res.ok) {
        let msg = "HTTP " + res.status;
        try {
          const j = await res.json();
          if (j && (j.message || j.error)) msg = j.message || j.error;
        } catch (_) {}
        return { ok: false, status: res.status, error: msg };
      }
      let id = null;
      try { id = await res.json(); } catch (_) {}
      return { ok: true, id };
    } catch (err) {
      return { ok: false, error: (err && err.message) || "network_error" };
    }
  }

  window.DSIntake = {
    send,
    endpoint: ENDPOINT,
    region: "eu-central-1"
  };
})();
