(() => {
  "use strict";
  const data = JSON.parse(document.getElementById("site-data").textContent);
  const $ = (id) => document.getElementById(id);

  const toc = $("toc-details");
  const mobile = window.matchMedia("(max-width: 900px)");
  const syncToc = () => { toc.open = !mobile.matches; };
  syncToc();
  mobile.addEventListener("change", syncToc);
  document.querySelector('header a[href="#contents"]').addEventListener("click", () => { toc.open = true; });
  toc.addEventListener("click", (e) => {
    if (mobile.matches && e.target.closest("a")) toc.open = false;
  });

  // Reveal content and terms when a reader follows an anchor.
  const terms = Array.from(document.querySelectorAll("li.term"));
  const search = $("glossary-search");
  const level = $("glossary-level");
  const letter = $("glossary-letter");
  const count = $("glossary-count");
  const termText = new Map(terms.map((li) => [li, li.textContent.toLowerCase()]));

  function filterTerms() {
    const words = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const li of terms) {
      const text = termText.get(li);
      const show = (!level.value || li.dataset.level === level.value) &&
        (!letter.value || li.dataset.letter === letter.value) &&
        words.every((w) => text.includes(w));
      li.hidden = !show;
      if (show) visible++;
    }
    count.textContent = visible === 0
      ? "No terms match. Try another word or clear the filters."
      : visible + " of " + terms.length + " terms";
  }
  function resetTerms() {
    search.value = "";
    level.value = "";
    letter.value = "";
    filterTerms();
  }
  search.addEventListener("input", () => {
    // A new search covers both groups unless the reader later narrows it.
    if (search.value.trim() && level.value) level.value = "";
    filterTerms();
  });
  level.addEventListener("change", filterTerms);
  letter.addEventListener("change", filterTerms);
  $("glossary-clear").addEventListener("click", () => { resetTerms(); search.focus(); });
  $("glossary-controls").hidden = false;
  filterTerms();

  function reveal(hash) {
    if (!hash || hash === "#") return;
    let id;
    try { id = decodeURIComponent(hash.slice(1)); } catch (_) { id = hash.slice(1); }
    const target = document.getElementById(id);
    if (!target) return;
    let changed = false;
    if (target.closest("li.term") && target.closest("li.term").hidden) {
      resetTerms();
      changed = true;
    }
    let parent = target.parentElement;
    while (parent) {
      if (parent.tagName === "DETAILS" && !parent.open) {
        parent.open = true;
        changed = true;
      }
      parent = parent.parentElement;
    }
    if (changed) target.scrollIntoView();
  }
  window.addEventListener("hashchange", () => reveal(location.hash));
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (a) reveal(a.getAttribute("href"));
  }, true);
  reveal(location.hash);
  if (location.hash) {
    const id = (() => { try { return decodeURIComponent(location.hash.slice(1)); } catch (_) { return ""; } })();
    const target = id && document.getElementById(id);
    if (target) requestAnimationFrame(() => target.scrollIntoView());
  }

  // Tooltips supplement the original links, which still lead to the full definition.
  const tip = $("term-tooltip");
  let active = null;
  let hideTimer = null;
  function hideTip() {
    clearTimeout(hideTimer);
    if (active) active.removeAttribute("aria-describedby");
    active = null;
    tip.hidden = true;
  }
  function showTip(a) {
    const entry = data.tips[a.dataset.term];
    if (!entry) return;
    clearTimeout(hideTimer);
    if (active && active !== a) active.removeAttribute("aria-describedby");
    active = a;
    tip.replaceChildren();
    const strong = document.createElement("strong");
    strong.textContent = entry.term + ": ";
    tip.append(strong, document.createTextNode(entry.definition));
    if (entry.example) {
      const ex = document.createElement("span");
      ex.className = "tip-example";
      ex.textContent = "In practice: " + entry.example;
      tip.append(ex);
    }
    tip.hidden = false;
    a.setAttribute("aria-describedby", "term-tooltip");
    const rect = a.getBoundingClientRect();
    const width = tip.offsetWidth;
    const height = tip.offsetHeight;
    const left = Math.max(12, Math.min(rect.left, window.innerWidth - width - 12));
    let top = rect.bottom + 8;
    if (top + height > window.innerHeight - 12 && rect.top - height - 8 >= 12) top = rect.top - height - 8;
    tip.style.left = left + "px";
    tip.style.top = Math.max(12, top) + "px";
  }
  function delayedHide() {
    clearTimeout(hideTimer);
    hideTimer = setTimeout(hideTip, 180);
  }
  document.addEventListener("pointerover", (e) => {
    if (e.pointerType === "touch") return;
    const a = e.target.closest("a.term-tip");
    if (a && a !== active) showTip(a);
    else if (a) clearTimeout(hideTimer);
  });
  document.addEventListener("pointerout", (e) => {
    if (e.pointerType === "touch") return;
    const a = e.target.closest("a.term-tip");
    if (a && !a.contains(e.relatedTarget)) delayedHide();
  });
  tip.addEventListener("pointerenter", () => clearTimeout(hideTimer));
  tip.addEventListener("pointerleave", delayedHide);
  document.addEventListener("focusin", (e) => {
    const a = e.target.closest("a.term-tip");
    if (a) showTip(a); else hideTip();
  });
  document.addEventListener("focusout", (e) => {
    if (e.target === active) hideTip();
  });
  document.addEventListener("pointerdown", (e) => {
    if (e.pointerType !== "touch") return;
    const a = e.target.closest("a.term-tip");
    if (a) a.dataset.touch = active === a ? "second" : "first";
  });
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a.term-tip");
    if (a && a.dataset.touch === "first") {
      e.preventDefault();
      delete a.dataset.touch;
      showTip(a);
      return;
    }
    if (a) delete a.dataset.touch;
    if (!tip.contains(e.target)) hideTip();
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") hideTip(); });
  window.addEventListener("scroll", () => { if (active && document.activeElement !== active) hideTip(); }, { passive: true });
  window.addEventListener("resize", hideTip);

  // Savings calculator, using the same formulas as the original interactive guide.
  const form = $("calc-form");
  const output = $("calc-output");
  const inputs = Array.from(form.querySelectorAll("input"));
  function format(x) {
    if (x === 0) return "0";
    const a = Math.abs(x);
    if (a >= 1000) return x.toLocaleString("en-US", { maximumFractionDigits: 2 });
    if (a >= 0.01) return String(Number(x.toFixed(4)));
    return String(Number(x.toPrecision(4)));
  }
  function message(text, error = false) {
    const p = document.createElement("p");
    p.textContent = text;
    if (error) p.className = "error";
    output.append(p);
  }
  function calculate() {
    const errors = [], missing = [], n = {}, vals = {};
    for (const f of data.fields) {
      const input = form.elements[f.k];
      const raw = input.value.trim();
      vals[f.k] = raw;
      let invalid = false;
      if (input.validity.badInput) {
        errors.push(f.label + " must be zero or a positive number.");
        invalid = true;
        n[f.k] = 0;
      } else if (raw === "") {
        n[f.k] = 0;
        if (!f.optional) missing.push(f.label);
      } else {
        const x = Number(raw);
        if (!Number.isFinite(x) || x < 0) {
          errors.push(f.label + " must be zero or a positive number.");
          invalid = true;
        }
        n[f.k] = x;
      }
      input.setAttribute("aria-invalid", invalid ? "true" : "false");
    }
    if (!missing.includes("W: number of watches") && !Number.isInteger(n.watches)) {
      errors.push("Number of watches must be a whole number.");
      form.elements.watches.setAttribute("aria-invalid", "true");
    }
    if (!(n.eLow <= n.eMid && n.eMid <= n.eHigh)) errors.push("Energy intensity must go from low to default to high.");
    if (!(n.gLow <= n.gHigh)) errors.push("Low grid carbon intensity must not exceed the high value.");

    output.replaceChildren();
    if (errors.length) { message(errors.join(" "), true); return; }
    if (missing.length) { message("Enter your own values or load the illustrative scenario to see estimated savings."); return; }

    const net = n.watches * (n.polls - n.remaining);
    const gross = n.watches * n.polls;
    const override = vals.override !== "";
    const per = ["eLow", "eMid", "eHigh"].map((k) => override ? n.override : n.kb / 1000000 * n[k]);
    const energy = per.map((e) => net * e - n.extra);
    const carbon = energy.flatMap((e) => [e * n.gLow, e * n.gHigh]);
    const dataGB = net * n.kb / 1000000;
    const fixed = net * n.cost + dataGB * n.bandwidth - n.watches * n.service;
    const money = energy.map((e) => fixed + e * n.electricity);
    const baseline = [0, 1, 2].flatMap((i) => [gross * per[i] * n.gLow, gross * per[i] * n.gHigh]);
    if (![net, gross, dataGB, ...energy, ...carbon, ...money, ...baseline].every(Number.isFinite)) {
      message("These inputs are too large to calculate. Enter smaller values.", true);
      return;
    }
    const range = (xs, unit) => {
      const lo = Math.min(...xs), hi = Math.max(...xs);
      return (lo === hi ? format(lo) : format(lo) + " to " + format(hi)) + " " + unit;
    };
    const rows = [
      ["Net requests avoided", format(net)],
      ["Data avoided", format(dataGB) + " GB"],
      ["Energy saved", range(energy, "kWh")],
      ["Carbon saved", range(carbon, "g CO2 / CO2e")],
      ["Gross carbon of baseline polling", range(baseline, "g CO2 / CO2e")],
      ["API and compute cost saved", vals.cost === "" ? "Enter a cost per request" : (net * n.cost < 0 ? "-$" + format(-net * n.cost) : "$" + format(net * n.cost))],
      ["Net money saved (entered costs only)", range(money, "USD")]
    ];
    const wrap = document.createElement("div");
    wrap.className = "table-wrap";
    const table = document.createElement("table");
    const body = table.createTBody();
    for (const [label, value] of rows) {
      const tr = body.insertRow();
      const th = document.createElement("th");
      th.scope = "row";
      th.textContent = label;
      const td = tr.insertCell();
      td.textContent = value;
      tr.prepend(th);
    }
    wrap.append(table);
    output.append(wrap);
    const omitted = data.fields.filter((f) => f.optional && f.k !== "override" && vals[f.k] === "").map((f) => f.label);
    message("All results are estimates. Negative values mean the alternative uses or costs more." +
      (omitted.length ? " Not entered, and therefore excluded from these results: " + omitted.join("; ") + "." : ""));
  }
  function setValues(example) {
    for (const f of data.fields) {
      form.elements[f.k].value = example && f.ex !== undefined ? f.ex : f.v;
    }
    calculate();
  }
  $("calc-example").addEventListener("click", () => setValues(true));
  $("calc-reset").addEventListener("click", () => setValues(false));
  form.addEventListener("input", calculate);
  form.addEventListener("submit", (e) => e.preventDefault());
  if (inputs.length) {
    $("savings-calculator").hidden = false;
    calculate();
  }

  const tocLinks = new Map(Array.from(toc.querySelectorAll("a")).map((a) => [decodeURIComponent(a.hash.slice(1)), a]));
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        for (const a of toc.querySelectorAll('[aria-current="location"]')) a.removeAttribute("aria-current");
        const a = tocLinks.get(entry.target.id);
        if (a) a.setAttribute("aria-current", "location");
      }
    }, { rootMargin: "0px 0px -75% 0px" });
    for (const id of tocLinks.keys()) {
      const h = document.getElementById(id);
      if (h) observer.observe(h);
    }
  }
})();
