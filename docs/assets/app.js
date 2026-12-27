/* Public AI Monitor (v0.1-alpha) — Shared UI helpers (mobile nav, copy buttons) */

(function () {
  "use strict";

  const toggle = document.querySelector("[data-nav-toggle]");
  const nav = document.querySelector("[data-site-nav]");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  document.addEventListener("click", function (ev) {
    const btn = ev.target.closest("[data-copy-target]");
    if (!btn) return;
    const id = btn.getAttribute("data-copy-target");
    const el = document.getElementById(id);
    if (!el) return;
    const text = el.textContent.trim();
    if (!navigator.clipboard) return;
    navigator.clipboard.writeText(text).then(function () {
      const prev = btn.textContent;
      btn.textContent = "Copied";
      setTimeout(function () { btn.textContent = prev; }, 1600);
    });
  });
})();
