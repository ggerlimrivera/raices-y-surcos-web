(function () {
  "use strict";

  /* Reveal animations are JS-only polish: flag it first so content is
     fully visible when JavaScript is off or fails. */
  document.documentElement.classList.add("js");

  var data = window.__BRAND__ || {};
  var WA_NUMBER = (data.contact && data.contact.whatsapp) || "51995783959";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(sel, scope) { return (scope || document).querySelector(sel); }
  function $$(sel, scope) { return Array.prototype.slice.call((scope || document).querySelectorAll(sel)); }
  function safe(fn, name) {
    try { fn(); } catch (e) { if (window.console) console.warn("[" + name + "] failed:", e); }
  }

  function initHeader() {
    var header = $("#site-header");
    if (!header) return;
    function onScroll() { header.classList.toggle("is-scrolled", window.scrollY > 8); }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Scroll reveals: low threshold (<= 0.05) + 6s safety net. */
  function initReveals() {
    var items = $$(".reveal");
    if (!items.length) return;
    function showAll() { items.forEach(function (el) { el.classList.add("is-visible"); }); }
    if (!("IntersectionObserver" in window)) { showAll(); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.05, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
    window.setTimeout(showAll, 6000);
  }

  /* Catalog filter. Cards are hardcoded in the HTML; this only shows/hides them. */
  function applyFilter(filter) {
    var buttons = $$(".filter-btn");
    buttons.forEach(function (btn) {
      var active = btn.getAttribute("data-filter") === filter;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
    var visible = 0;
    /* Solo cuentan los trajes (con data-category). Los .ad-card son publicidad:
       se ven en "Todos" y no suman al contador (ver PUBLICIDAD.md). */
    $$("#catalog-grid .card[data-category]").forEach(function (card) {
      var show = filter === "todos" || card.getAttribute("data-category") === filter;
      card.hidden = !show;
      if (show) visible += 1;
    });
    $$("#catalog-grid .ad-card").forEach(function (ad) {
      ad.hidden = filter !== "todos";
    });
    var count = $("#catalog-count");
    if (count) {
      count.textContent = filter === "todos"
        ? "Mostrando todos los trajes (" + visible + ")"
        : "Mostrando " + visible + (visible === 1 ? " traje" : " trajes");
    }
  }

  function initFilters() {
    $$(".filter-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyFilter(btn.getAttribute("data-filter"));
      });
    });
    $$("[data-goto-filter]").forEach(function (link) {
      link.addEventListener("click", function () {
        applyFilter(link.getAttribute("data-goto-filter"));
      });
    });
  }

  /* Booking form -> WhatsApp message (fields stay visible without JS). */
  function initBookingForm() {
    var form = $("#booking-form");
    if (!form) return;
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var note = $("#form-note");
      function val(id) { var el = $(id); return el && el.value ? el.value.trim() : ""; }
      var nombre = val("#f-nombre");
      var celular = val("#f-celular");
      if (!nombre || !celular) {
        if (note) {
          note.textContent = "Por favor escribe tu nombre y tu celular.";
          note.classList.add("is-error");
        }
        return;
      }
      var fecha = val("#f-fecha");
      var traje = val("#f-traje");
      var mensaje = val("#f-mensaje");
      var lines = [
        "Hola, Raíces y Surcos. Quiero reservar un traje.",
        "Nombre: " + nombre,
        "Celular: " + celular
      ];
      if (traje) lines.push("Traje: " + traje);
      if (fecha) {
        var parts = fecha.split("-");
        lines.push("Fecha del evento: " + (parts.length === 3 ? parts[2] + "/" + parts[1] + "/" + parts[0] : fecha));
      }
      if (mensaje) lines.push("Detalle: " + mensaje);
      var url = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
      if (note) {
        note.textContent = "Se abrió WhatsApp con tu mensaje listo. Solo dale enviar.";
        note.classList.remove("is-error");
      }
    });
  }

  function initYear() {
    var el = $("#year");
    if (el) el.textContent = String(new Date().getFullYear());
  }

  /* Cursor coordinates readout (archetype signature #3):
     mono "[x, y]" following the mouse. Fine pointers only. */
  function initCursorCoords() {
    var box = $("#cursor-coords");
    if (!box) return;
    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    var pending = false;
    var px = 0, py = 0;
    window.addEventListener("mousemove", function (e) {
      px = e.clientX; py = e.clientY;
      if (pending) return;
      pending = true;
      window.requestAnimationFrame(function () {
        pending = false;
        box.textContent = "[" + px + ", " + py + "]";
        box.style.transform = "translate(" + (px + 16) + "px, " + (py + 18) + "px)";
        box.classList.add("is-active");
      });
    }, { passive: true });
    document.documentElement.addEventListener("mouseleave", function () {
      box.classList.remove("is-active");
    });
  }

  /* Number counters (archetype signature #4), animate once when seen.
     Final values are already in the HTML, so no-JS stays correct. */
  function initCounters() {
    var nums = $$(".metric-num");
    if (!nums.length) return;
    function format(el, val) {
      var pad = parseInt(el.getAttribute("data-pad") || "0", 10);
      var s = String(val);
      while (s.length < pad) s = "0" + s;
      return s;
    }
    function animate(el) {
      var target = parseInt(el.getAttribute("data-count") || "0", 10);
      if (!target || reduced) { el.textContent = format(el, target); return; }
      var start = null;
      function step(ts) {
        if (!start) start = ts;
        var k = Math.min((ts - start) / 900, 1);
        var eased = 1 - Math.pow(1 - k, 3);
        el.textContent = format(el, Math.round(target * eased));
        if (k < 1) window.requestAnimationFrame(step);
      }
      window.requestAnimationFrame(step);
    }
    if (!("IntersectionObserver" in window)) { nums.forEach(animate); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animate(entry.target);
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.05 });
    nums.forEach(function (el) { io.observe(el); });
  }

  /* GSAP entrance fade only (brutalist = instant, no travel). */
  function initGsap() {
    if (!window.gsap) return;
    try {
      window.gsap.from(".hero-anim", { autoAlpha: 0, duration: .5, ease: "power1.out", stagger: .06, clearProps: "opacity,visibility" });
    } catch (e) { /* content stays visible */ }
  }

  /* Videos promocionales: autoplay silencioso al entrar en pantalla;
     pausa al salir. El click alterna pausa respetando la bandera. */
  function initVideos() {
    var videos = $$("video[data-autoplay]");
    if (!videos.length) return;
    videos.forEach(function (video) {
      video.addEventListener("click", function () {
        if (video.paused) {
          delete video.dataset.userPaused;
          video.play().catch(function () {});
        } else {
          video.dataset.userPaused = "1";
          video.pause();
        }
      });
    });
    if (reduced || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var video = entry.target;
        if (entry.isIntersecting) {
          if (!video.dataset.userPaused) video.play().catch(function () {});
        } else {
          video.pause();
        }
      });
    }, { threshold: 0.35 });
    videos.forEach(function (video) { io.observe(video); });
  }

  function boot() {
    safe(initHeader, "initHeader");
    safe(initReveals, "initReveals");
    safe(initFilters, "initFilters");
    safe(initBookingForm, "initBookingForm");
    safe(initYear, "initYear");
    safe(initCursorCoords, "initCursorCoords");
    safe(initCounters, "initCounters");
    safe(initGsap, "initGsap");
    safe(initVideos, "initVideos");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
