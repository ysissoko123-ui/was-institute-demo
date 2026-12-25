/* ==========================================================================
   WAS Institute of Languages — script commun
   Bannière pivotante · menu mobile · calculatrice de budget · formulaire
   Aucune dépendance externe. Compatible CSP stricte (script-src 'self').
   ========================================================================== */
(function () {
  "use strict";

  /* ---------------- Utilitaires ---------------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  var REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- Bannière pivotante ---------------- */
  (function billboard() {
    var view = document.getElementById("bb-view");
    if (!view) return;
    var dotsBox = document.getElementById("bb-dots");
    var slides = $$(".bb-slide", view);
    if (slides.length < 2) { if (dotsBox) dotsBox.hidden = true; return; }
    var DELAY = 6000, idx = 0, timer = null, paused = false;

    function show(i) {
      idx = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle("on", k === idx); });
      if (dotsBox) {
        $$(".bb-dot", dotsBox).forEach(function (d, k) {
          d.classList.toggle("on", k === idx);
          d.setAttribute("aria-current", k === idx ? "true" : "false");
        });
      }
      var c = document.getElementById("bb-count");
      if (c) c.textContent = (idx + 1) + " / " + slides.length;
    }
    function next() { show(idx + 1); }
    function prev() { show(idx - 1); }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function play() { stop(); if (REDUCED || paused) return; timer = setInterval(next, DELAY); }

    if (dotsBox) {
      slides.forEach(function (_, i) {
        var d = document.createElement("button");
        d.type = "button";
        d.className = "bb-dot" + (i === 0 ? " on" : "");
        d.setAttribute("aria-label", (document.documentElement.lang === "en" ? "Slide " : "Annonce ") + (i + 1));
        d.addEventListener("click", function () { show(i); play(); });
        dotsBox.appendChild(d);
      });
    }
    var counter = document.createElement("span");
    counter.id = "bb-count"; counter.className = "bb-count";
    counter.textContent = "1 / " + slides.length;
    view.appendChild(counter);

    var bPrev = document.createElement("button");
    bPrev.type = "button"; bPrev.className = "bb-nav bb-prev"; bPrev.textContent = "\u2039";
    bPrev.setAttribute("aria-label", document.documentElement.lang === "en" ? "Previous slide" : "Annonce précédente");
    bPrev.addEventListener("click", function () { prev(); play(); });
    var bNext = document.createElement("button");
    bNext.type = "button"; bNext.className = "bb-nav bb-next"; bNext.textContent = "\u203A";
    bNext.setAttribute("aria-label", document.documentElement.lang === "en" ? "Next slide" : "Annonce suivante");
    bNext.addEventListener("click", function () { next(); play(); });
    view.appendChild(bPrev); view.appendChild(bNext);

    view.addEventListener("mouseenter", function () { paused = true; stop(); });
    view.addEventListener("mouseleave", function () { paused = false; play(); });
    view.addEventListener("focusin", function () { paused = true; stop(); });
    view.addEventListener("focusout", function () { paused = false; play(); });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else play(); });
    var x0 = null, y0 = null;
    view.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    view.addEventListener("touchend", function (e) {
      if (x0 == null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = y0 = null;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) { if (dx < 0) next(); else prev(); play(); }
    }, { passive: true });
    view.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { prev(); play(); } else if (e.key === "ArrowRight") { next(); play(); }
    });
    play();
  })();

  /* ---------------- Menu mobile ---------------- */
  (function menu() {
    var sheet = document.getElementById("sheet");
    var burger = document.getElementById("burger");
    if (!sheet || !burger) return;
    function open() { sheet.classList.add("open"); requestAnimationFrame(function () { sheet.classList.add("show"); }); burger.setAttribute("aria-expanded", "true"); sheet.setAttribute("aria-hidden", "false"); }
    function close() { sheet.classList.remove("show"); burger.setAttribute("aria-expanded", "false"); sheet.setAttribute("aria-hidden", "true"); setTimeout(function () { sheet.classList.remove("open"); }, 260); }
    burger.addEventListener("click", open);
    sheet.addEventListener("click", function (e) { if (e.target.hasAttribute("data-close")) close(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  })();

  /* ---------------- Calculatrice de budget ---------------- */
  (function calculator() {
    var box = document.getElementById("calc-app");
    if (!box) return;
    var EN = document.documentElement.lang === "en";
    var LOCALE = EN ? "en-GB" : "fr-FR";
    var NONE = EN ? "none" : "aucun";
    var WA_NUMBER = "233266589034";
    // Logement = prix réels du site WAS (CFA / mois). Formation = sur demande (non publiée).
    var PRICES = {
      housing: { none: 0, gh: 85000, wk: 100000, ho2: 65000, r3: 55000 }
    };
    var prog = "general", house = "none", addon = false;

    function fmt(n) { return n.toLocaleString(LOCALE) + " CFA"; }
    function set(id, txt) { var el = document.getElementById(id); if (el) el.textContent = txt; }
    function segLabel(segId, val) {
      var seg = document.getElementById(segId);
      var b = seg ? seg.querySelector('button[data-val="' + val + '"]') : null;
      return b ? b.textContent : val;
    }
    function bindSeg(id, cb) {
      var seg = document.getElementById(id);
      if (!seg) return;
      seg.addEventListener("click", function (e) {
        var b = e.target.closest("button[data-val]"); if (!b) return;
        var val = b.dataset.val;
        $$("button", seg).forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.val === val ? "true" : "false"); });
        cb(val);
      });
    }
    // Le cours d'informatique n'a de sens « en plus » que si le programme choisi n'est pas déjà l'informatique.
    function syncAddon() {
      var field = document.getElementById("field-addon");
      var chk = document.getElementById("s-addon");
      if (!field || !chk) return;
      var onlyComputer = prog === "computer";
      field.hidden = onlyComputer;
      if (onlyComputer && chk.checked) { chk.checked = false; addon = false; }
    }
    function updateWa(total, months) {
      var a = document.getElementById("calc-wa");
      if (!a) return;
      var onReq = EN ? "On request (to confirm)" : "Sur demande (\u00e0 valider)";
      var lines = EN
        ? ["Hello WAS Institute of Languages,",
           "I would like to enrol. Here is my estimate:",
           "Course: " + segLabel("seg-prog", prog),
           addon ? "Computer course as an add-on: yes" : null,
           "Length: " + months + " month(s)",
           "Accommodation: " + (house === "none" ? "none" : segLabel("seg-house", house)),
           "Housing total: " + fmt(total),
           "Tuition: " + onReq,
           "Could you confirm the course and housing details?"]
        : ["Bonjour WAS Institute of Languages,",
           "Je souhaite m'inscrire. Voici mon estimation :",
           "Cours : " + segLabel("seg-prog", prog),
           addon ? "Cours d'informatique en plus : oui" : null,
           "Dur\u00e9e : " + months + " mois",
           "Logement : " + (house === "none" ? "sans logement" : segLabel("seg-house", house)),
           "Total logement : " + fmt(total),
           "Formation : " + onReq,
           "Pouvez-vous me confirmer les cours et le logement ?"];
      lines = lines.filter(function (x) { return x; });
      a.href = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));
    }
    function calc() {
      var monthsEl = document.getElementById("months");
      var months = monthsEl ? (parseInt(monthsEl.value, 10) || 1) : 1;
      var onReq = EN ? "On request (to confirm)" : "Sur demande (\u00e0 valider)";
      set("r-form", onReq);
      set("r-addon", onReq);
      var rowAdd = document.getElementById("row-addon");
      if (rowAdd) rowAdd.hidden = !(addon && prog !== "computer");
      var h = PRICES.housing[house] * months;
      set("r-house", h ? fmt(h) : NONE);
      set("r-total", fmt(h));
      updateWa(h, months);
    }
    bindSeg("seg-prog", function (v) { prog = v; syncAddon(); calc(); });
    bindSeg("seg-house", function (v) { house = v; calc(); });
    var m = document.getElementById("months");
    if (m) m.addEventListener("change", calc);
    var chk = document.getElementById("s-addon");
    if (chk) chk.addEventListener("change", function () { addon = chk.checked; calc(); });
    syncAddon();
    calc();
  })();

  /* ---------------- Formulaire d'inscription ---------------- */
  (function applyForm() {
    var form = document.getElementById("apply-form");
    if (!form) return;
    var steps = $$(".fs", form);
    var bars = $$(".progress .p", form);
    var step = 0;
    var EN = document.documentElement.lang === "en";

    function paint() {
      steps.forEach(function (s, i) { s.classList.toggle("on", i === step); });
      bars.forEach(function (b, i) { b.classList.toggle("on", i <= step); });
      var back = $("#btn-back", form), next = $("#btn-next", form);
      if (back) back.hidden = step === 0;
      if (next) next.textContent = step === steps.length - 1 ? (EN ? "Send my application" : "Envoyer ma demande") : (EN ? "Continue" : "Continuer");
      var box = form.closest(".form-card") || form;
      var top = box.getBoundingClientRect().top + window.pageYOffset - 90;
      window.scrollTo({ top: top, behavior: REDUCED ? "auto" : "smooth" });
    }
    function validStep() {
      var ok = true;
      $$("[data-required]", steps[step]).forEach(function (el) {
        var field = el.closest(".field") || el.parentElement;
        var err = field ? $(".err", field) : null;
        var val = (el.value || "").trim();
        var bad = !val;
        if (!bad && el.type === "email") bad = !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val);
        if (!bad && el.type === "checkbox") bad = !el.checked;
        if (field) field.classList.toggle("bad", bad);
        if (err) err.classList.toggle("on", bad);
        if (bad) ok = false;
      });
      if (!ok) {
        var firstBad = $(".field.bad", steps[step]);
        if (firstBad) { var f = firstBad.querySelector("input,select,textarea"); if (f) f.focus(); }
      }
      return ok;
    }
    $$("input,select,textarea", form).forEach(function (el) {
      el.addEventListener("input", function () {
        var field = el.closest(".field");
        if (field && field.classList.contains("bad") && (el.value || "").trim()) {
          field.classList.remove("bad");
          var err = $(".err", field); if (err) err.classList.remove("on");
        }
      });
    });

    var next = $("#btn-next", form), back = $("#btn-back", form);
    if (next) next.addEventListener("click", function () {
      if (step < steps.length - 1) {
        if (!validStep()) return;
        if (steps[step].dataset.fill) fillSummary();
        step++; paint();
      } else {
        submit();
      }
    });
    if (back) back.addEventListener("click", function () { if (step > 0) { step--; paint(); } });
    form.addEventListener("submit", function (e) { e.preventDefault(); if (validStep()) submit(); });

    function fillSummary() {
      var map = [
        ["s-first", "sum-name"], ["s-last", "sum-name"],
        ["s-email", "sum-email"], ["s-whatsapp", "sum-whatsapp"],
        ["s-course", "sum-course"], ["s-months", "sum-months"],
        ["s-level", "sum-level"], ["s-house", "sum-house"]
      ];
      var first = ($("#s-first", form) || {}).value || "", last = ($("#s-last", form) || {}).value || "";
      var set = {};
      set["sum-name"] = (first + " " + last).trim();
      set["sum-email"] = ($("#s-email", form) || {}).value || "";
      set["sum-whatsapp"] = ($("#s-whatsapp", form) || {}).value || "";
      var courseSel = $("#s-course", form), monthsSel = $("#s-months", form), levelSel = $("#s-level", form), houseSel = $("#s-house", form);
      function label(sel) { return sel && sel.options[sel.selectedIndex] ? sel.options[sel.selectedIndex].text : "—"; }
      set["sum-course"] = label(courseSel);
      set["sum-months"] = label(monthsSel);
      set["sum-level"] = label(levelSel);
      set["sum-house"] = label(houseSel);
      Object.keys(set).forEach(function (id) { var el = document.getElementById(id); if (el) el.textContent = set[id] || "—"; });
    }

    function payload() {
      function v(id) { var el = document.getElementById(id); return el ? (el.value || "").trim() : ""; }
      function txt(id) { var el = document.getElementById(id); return el && el.options[el.selectedIndex] ? el.options[el.selectedIndex].text : ""; }
      return {
        first_name: v("s-first"), last_name: v("s-last"), birth_date: v("s-dob"),
        nationality: v("s-nationality"), city: v("s-city"),
        email: v("s-email"), whatsapp: v("s-whatsapp"),
        parent_name: v("s-parent-name"), parent_relation: v("s-parent-relation"),
        parent_email: v("s-parent-email"), parent_phone: v("s-parent-phone"),
        course: txt("s-course"), course_code: v("s-course"),
        months: v("s-months"), level: txt("s-level"), level_code: v("s-level"),
        housing: txt("s-house"), housing_code: v("s-house"),
        arrival: v("s-arrival"), source: txt("s-source"), message: v("s-message"),
        lang: document.documentElement.lang,
        page: location.pathname
      };
    }

    function submit() {
      if (!validStep()) return;
      var hp = document.getElementById("s-website");
      if (hp && hp.value) { // piège anti-robot : on fait comme si tout allait bien, sans rien enregistrer
        form.hidden = true; var okBox = document.getElementById("apply-done"); if (okBox) okBox.hidden = false; return;
      }
      var btn = next; var old = btn ? btn.textContent : "";
      if (btn) { btn.disabled = true; btn.textContent = EN ? "Sending…" : "Envoi…"; }
      var data = payload();
      var cfg = window.WAS_CONFIG || {};
      var url = (cfg.supabaseUrl || "").replace(/\/$/, "");
      var key = cfg.supabaseAnonKey || "";
      var table = cfg.table || "was_applications";
      var request;
      if (url && key) {
        request = fetch(url + "/rest/v1/" + table, {
          method: "POST",
          headers: { "Content-Type": "application/json", "apikey": key, "Authorization": "Bearer " + key, "Prefer": "return=minimal" },
          body: JSON.stringify(data)
        });
      } else if (cfg.endpoint) {
        request = fetch(cfg.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) });
      } else {
        request = Promise.resolve({ ok: true, demo: true });
      }
      request.then(function (res) {
        if (!res.ok) throw new Error("HTTP " + (res.status || "?"));
        return res.demo ? null : (res.text ? res.text() : null);
      }).then(function () {
        form.hidden = true;
        var done = document.getElementById("apply-done");
        if (done) {
          done.hidden = false;
          var ref = document.getElementById("apply-ref");
          if (ref) ref.textContent = "WAS-" + new Date().getFullYear() + "-" + Math.random().toString(36).slice(2, 7).toUpperCase();
          done.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "center" });
        }
      }).catch(function (err) {
        if (btn) { btn.disabled = false; btn.textContent = old; }
        var box = document.getElementById("apply-error");
        if (box) { box.hidden = false; box.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "center" }); }
        if (window.console) console.warn("Envoi impossible :", err && err.message);
      });
    }

    paint();
  })();

  /* ---------------- Année du pied de page ---------------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
