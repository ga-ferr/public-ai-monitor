/* Public AI Monitor (v0.1-alpha) — Interactive 162-Record UK ATRS Explorer
   Reads frozen data/explorer-records.json (source_basis: published_atrs_2026-12-13;
   review_status: pre_right_of_reply). Zero external dependencies. */

(function () {
  "use strict";

  const STRATUM_LABELS = {
    core_executive: "Core executive",
    exec_ndpb_clean: "Executive NDPB / ALB",
    principal_council: "Principal council",
    out_of_scope: "Out of Edition 1 scope",
    not_on_register: "Not on body register",
  };

  const FAMILY_LABELS = {
    generative_ai: "Generative AI",
    other_ml: "Other machine learning",
    predictive_statistics: "Predictive statistics",
    rules_or_other: "Rules or other",
    not_stated: "Technique not stated",
  };

  const CHECK_LABELS = {
    match: "Same organisation",
    related_org: "Related org (parent/child)",
    related_via_successor: "Related via successor",
    outside_govuk_match: "Matched outside GOV.UK",
    differs: "Different organisation",
    near_match: "Spelling variant",
    outside_govuk_unverified: "Outside GOV.UK (unverified)",
  };

  const CODING_LABELS = {
    dual_coded_settled: "Dual-coded, settled",
    single_coded: "Single-coded",
  };

  const CLASS_ORDER = { C1: 1, C2a: 2, C2b: 3, C3a: 4, C3b: 5, C4: 6 };

  const FACT_LABELS = {
    technique_family: "Technique family",
    body_ai_claim: "Body describes tool as AI",
    party: "Case of a known party (individuals, households, orgs, premises, places)",
    public: "Public-facing / released to public",
    internal: "Used internally by staff",
    aggregate: "Aggregate totals only",
  };

  const CODER_LABELS = {
    anthropic_claude: "Anthropic Claude (Opus 5.6)",
    google_gemini_4_neon: "Google Gemini 4 Neon",
  };

  let ALL_RECORDS = [];
  let FILTERED = [];
  let SORT_COL = "class";
  let SORT_ASC = true;
  let ACTIVE_ID = null;

  const els = {
    search: document.getElementById("f-search"),
    owner: document.getElementById("f-owner"),
    stratum: document.getElementById("f-stratum"),
    result: document.getElementById("f-result"),
    t1: document.getElementById("f-t1"),
    family: document.getElementById("f-family"),
    eclass: document.getElementById("f-class"),
    supplier: document.getElementById("f-supplier"),
    coding: document.getElementById("f-coding"),
    use: document.getElementById("f-use"),
    ownerCheck: document.getElementById("f-owner-check"),
    evalOnly: document.getElementById("f-eval"),
    resetBtn: document.getElementById("btn-reset"),
    exportBtn: document.getElementById("btn-export"),
    summary: document.getElementById("summary-stats"),
    tbody: document.getElementById("explorer-tbody"),
    presets: document.querySelectorAll("[data-preset]"),
    backdrop: document.getElementById("drawer-backdrop"),
    drawer: document.getElementById("detail-drawer"),
    drawerClose: document.getElementById("drawer-close"),
    drawerPrev: document.getElementById("drawer-prev"),
    drawerNext: document.getElementById("drawer-next"),
    drawerLink: document.getElementById("drawer-copy-link"),
    drawerTitle: document.getElementById("drawer-title"),
    drawerSub: document.getElementById("drawer-sub"),
    drawerBody: document.getElementById("drawer-body"),
  };

  function esc(v) {
    return String(v == null ? "" : v)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function ownerDisplay(r) {
    return r.owner.name || r.owner.in_record || r.owner.metadata_org || "(unrecorded)";
  }

  function classBadge(cls) {
    if (cls === "C1") return `<span class="pill pill--navy">C1</span>`;
    if (cls === "C2a") return `<span class="pill pill--blue">C2a</span>`;
    if (cls === "C2b") return `<span class="pill pill--teal">C2b</span>`;
    if (cls === "C3a") return `<span class="pill pill--blue">C3a</span>`;
    if (cls === "C3b") return `<span class="pill pill--grey">C3b</span>`;
    return `<span class="pill pill--orange">C4</span>`;
  }

  function resultBadge(r) {
    const res = r.core_facts.result;
    if (res === "in") return `<span class="pill pill--blue">In (${esc(r.core_facts.clause)})</span>`;
    if (res === "thin") return `<span class="pill pill--teal">Thin (${esc(r.core_facts.clause)})</span>`;
    return `<span class="pill pill--grey">Out (${esc(r.core_facts.clause)})</span>`;
  }

  function directionBadges(dirs) {
    if (!dirs || !dirs.length) return "";
    return dirs.map(function (d) {
      let cls = "pill--grey";
      if (d.includes("unfavourable")) cls = "pill--red";
      else if (d.includes("mixed")) cls = "pill--orange";
      else if (d.includes("favourable")) cls = "pill--teal";
      return `<span class="pill ${cls}">${esc(d)}</span>`;
    }).join(" ");
  }

  function buildSearchHaystack(r) {
    const quotes = [];
    if (r.core_facts && r.core_facts.quotes) {
      Object.values(r.core_facts.quotes).forEach(function (q) {
        if (q && q.quote) quotes.push(q.quote);
      });
    }
    if (r.evidence && r.evidence.items) {
      r.evidence.items.forEach(function (it) {
        if (it.quote) quotes.push(it.quote);
        if (it.note) quotes.push(it.note);
      });
    }
    return [
      r.record_id,
      r.title,
      ownerDisplay(r),
      r.owner.in_record,
      r.owner.metadata_org,
      r.owner.paim_id,
      r.core_facts.technique_family,
      FAMILY_LABELS[r.core_facts.technique_family] || "",
      r.evidence.class,
      r.evidence.class_label,
      (r.supplier.suppliers || []).join(" "),
      (r.supplier.procurement || []).join(" "),
      quotes.join(" "),
    ].join(" ").toLowerCase();
  }

  function populateOwnerDropdown(records) {
    const counts = new Map();
    records.forEach(function (r) {
      const name = ownerDisplay(r);
      counts.set(name, (counts.get(name) || 0) + 1);
    });
    const sorted = Array.from(counts.entries()).sort(function (a, b) {
      return a[0].localeCompare(b[0]);
    });
    const opts = ['<option value="">All owners (' + sorted.length + ')</option>'];
    sorted.forEach(function (entry) {
      opts.push(`<option value="${esc(entry[0])}">${esc(entry[0])} (${entry[1]})</option>`);
    });
    els.owner.innerHTML = opts.join("");
  }

  function clearAllFilters() {
    els.search.value = "";
    els.owner.value = "";
    els.stratum.value = "";
    els.result.value = "";
    els.t1.value = "";
    els.family.value = "";
    els.eclass.value = "";
    els.supplier.value = "";
    els.coding.value = "";
    els.use.value = "";
    els.ownerCheck.value = "";
    els.evalOnly.value = "";
  }

  function syncPresetHighlight(presetName) {
    els.presets.forEach(function (btn) {
      btn.classList.toggle("active", btn.getAttribute("data-preset") === presetName);
    });
  }

  function applyPreset(name) {
    clearAllFilters();
    if (name === "in") els.result.value = "in";
    else if (name === "t1") els.t1.value = "yes";
    else if (name === "genai") els.family.value = "generative_ai";
    else if (name === "eval") els.evalOnly.value = "yes";
    else if (name === "party_in") { els.result.value = "in"; els.use.value = "party"; }
    else if (name === "c4") els.eclass.value = "C4";
    else if (name === "thin") els.result.value = "thin";
    else if (name === "tp_in") { els.result.value = "in"; els.supplier.value = "third party"; }
    syncPresetHighlight(name);
    render();
  }

  function applyQueryParams() {
    const params = new URLSearchParams(window.location.search);
    const filterKeys = ["q", "owner", "stratum", "result", "t1", "family", "class", "supplier", "coding", "use", "owner_check", "eval"];
    const hasFilter = filterKeys.some(function (k) { return params.has(k); });
    if (params.get("q")) els.search.value = params.get("q");
    if (params.get("owner")) els.owner.value = params.get("owner");
    if (params.get("stratum")) els.stratum.value = params.get("stratum");
    if (params.get("result")) els.result.value = params.get("result");
    if (params.get("t1")) els.t1.value = params.get("t1");
    if (params.get("family")) els.family.value = params.get("family");
    if (params.get("class")) els.eclass.value = params.get("class");
    if (params.get("supplier")) els.supplier.value = params.get("supplier");
    if (params.get("coding")) els.coding.value = params.get("coding");
    if (params.get("use")) els.use.value = params.get("use");
    if (params.get("owner_check")) els.ownerCheck.value = params.get("owner_check");
    if (params.get("eval")) els.evalOnly.value = params.get("eval");
    if (params.get("preset")) {
      applyPreset(params.get("preset"));
    } else if (hasFilter) {
      if (params.get("eval") === "yes" && filterKeys.filter(function (k) { return params.has(k); }).length === 1) syncPresetHighlight("eval");
      else if (params.get("family") === "generative_ai" && filterKeys.filter(function (k) { return params.has(k); }).length === 1) syncPresetHighlight("genai");
      else if (params.get("result") === "in" && params.get("supplier") === "third party" && filterKeys.filter(function (k) { return params.has(k); }).length === 2) syncPresetHighlight("tp_in");
      else syncPresetHighlight("");
    }
    const rec = params.get("record");
    if (rec) {
      render();
      openDrawer(rec);
    }
    return hasFilter || params.has("preset");
  }

  function filterRecords() {
    const q = els.search.value.trim().toLowerCase();
    const owner = els.owner.value;
    const stratum = els.stratum.value;
    const result = els.result.value;
    const t1 = els.t1.value;
    const family = els.family.value;
    const eclass = els.eclass.value;
    const supplier = els.supplier.value;
    const coding = els.coding.value;
    const use = els.use.value;
    const ownerCheck = els.ownerCheck.value;
    const evalOnly = els.evalOnly.value;

    return ALL_RECORDS.filter(function (r) {
      if (q && !r._haystack.includes(q)) return false;
      if (owner && ownerDisplay(r) !== owner) return false;
      if (stratum && r.owner.stratum !== stratum) return false;
      if (result && r.core_facts.result !== result) return false;
      if (t1 && r.core_facts.counted_t1 !== t1) return false;
      if (family && r.core_facts.technique_family !== family) return false;
      if (eclass && r.evidence.class !== eclass) return false;
      if (supplier && r.supplier.reading !== supplier) return false;
      if (coding && r.core_facts.coding !== coding) return false;
      if (use && r.core_facts[use] !== "yes") return false;
      if (ownerCheck && r.owner.check !== ownerCheck) return false;
      if (evalOnly === "yes" && !["C1", "C2a", "C2b"].includes(r.evidence.class)) return false;
      if (evalOnly === "named" && r.evidence.study_named !== "yes") return false;
      return true;
    });
  }

  function sortRecords(list) {
    const dir = SORT_ASC ? 1 : -1;
    return list.slice().sort(function (a, b) {
      let va, vb;
      if (SORT_COL === "title") { va = a.title; vb = b.title; return va.localeCompare(vb) * dir; }
      if (SORT_COL === "owner") { va = ownerDisplay(a); vb = ownerDisplay(b); return va.localeCompare(vb) * dir; }
      if (SORT_COL === "family") { va = a.core_facts.technique_family; vb = b.core_facts.technique_family; return va.localeCompare(vb) * dir; }
      if (SORT_COL === "supplier") { va = a.supplier.reading; vb = b.supplier.reading; return va.localeCompare(vb) * dir; }
      if (SORT_COL === "coding") { va = a.core_facts.coding; vb = b.core_facts.coding; return va.localeCompare(vb) * dir; }
      // Default: evidence class (C1..C4), then study named, then title
      va = CLASS_ORDER[a.evidence.class] || 99;
      vb = CLASS_ORDER[b.evidence.class] || 99;
      if (va !== vb) return (va - vb) * dir;
      if (a.evidence.study_named !== b.evidence.study_named) {
        return (a.evidence.study_named === "yes" ? -1 : 1);
      }
      return a.title.localeCompare(b.title);
    });
  }

  function renderSummary(rows) {
    const n = rows.length;
    const tools = rows.reduce(function (s, r) { return s + (r.tools || 1); }, 0);
    const inN = rows.filter(function (r) { return r.core_facts.result === "in"; }).length;
    const t1N = rows.filter(function (r) { return r.core_facts.counted_t1 === "yes"; }).length;
    const evals = rows.filter(function (r) { return ["C1", "C2a", "C2b"].includes(r.evidence.class); });
    const namedEvals = evals.filter(function (r) { return r.evidence.study_named === "yes"; }).length;
    const dualN = rows.filter(function (r) { return r.core_facts.coding === "dual_coded_settled"; }).length;
    const singleN = n - dualN;

    els.summary.innerHTML =
      `<span>Showing <strong>${n}</strong> of 162 records (${tools} tools)</span>` +
      `<span>AI in scope: <strong>${inN}</strong> (active 13 Dec: <strong>${t1N}</strong>)</span>` +
      `<span>Evaluations: <strong>${evals.length}</strong> (of which <strong>${namedEvals}</strong> name study; 0 above Level 1)</span>` +
      `<span>Core-facts coding: <strong>${dualN}</strong> dual-coded settled · <strong>${singleN}</strong> single-coded</span>`;
  }

  function render() {
    FILTERED = sortRecords(filterRecords());
    renderSummary(FILTERED);

    if (!FILTERED.length) {
      els.tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:28px;color:#5d6a7a;">No ATRS records match the current filters. Try clearing one or more facets.</td></tr>';
      return;
    }

    const html = FILTERED.map(function (r) {
      const owner = ownerDisplay(r);
      const mismatch = r.owner.check !== "match"
        ? `<div class="cell-sub">Metadata check: ${esc(CHECK_LABELS[r.owner.check] || r.owner.check)}</div>`
        : "";
      const stageTag = r.core_facts.counted_t1 === "yes"
        ? `<span class="pill pill--teal">Active 13 Dec</span>`
        : `<span class="pill pill--grey">${esc(r.core_facts.stage_mark === "stage_unverified" ? "Term unverified" : r.core_facts.stage)}</span>`;
      const toolsNote = r.tools > 1 ? ` <span class="pill pill--orange">${r.tools} tools</span>` : "";

      const evalSub = ["C1", "C2a", "C2b"].includes(r.evidence.class)
        ? `<div class="cell-sub">${r.evidence.level ? "SMS Level " + r.evidence.level + " (no causal support)" : "SMS not scoreable"} · Study named: <strong>${r.evidence.study_named === "yes" ? "Yes" : "No"}</strong></div><div style="margin-top:4px;">${directionBadges(r.evidence.direction_of_effect)}</div>`
        : `<div class="cell-sub">${esc(r.evidence.class_label)}</div>`;

      const supList = (r.supplier.suppliers || []).slice(0, 2).join(", ") + ((r.supplier.suppliers || []).length > 2 ? ` +${r.supplier.suppliers.length - 2}` : "");
      const supPill = r.supplier.reading === "third party"
        ? `<span class="pill pill--blue">Third party</span>`
        : r.supplier.reading === "conflicting"
          ? `<span class="pill pill--orange">Conflicting</span>`
          : `<span class="pill pill--grey">In house</span>`;

      const codingPill = r.core_facts.coding === "dual_coded_settled"
        ? `<span class="pill pill--teal">Dual-coded settled</span>`
        : `<span class="pill pill--grey">Single-coded${r.core_facts.worked_test === "yes" ? " (WT)" : ""}</span>`;

      return `<tr class="clickable" data-record-id="${esc(r.record_id)}" tabindex="0" role="button" aria-label="Inspect ${esc(r.title)}">
        <td>
          <div class="cell-title">${esc(r.title)}${toolsNote}</div>
          <div class="cell-sub">Template v${esc(r.template_version)} · Stage: ${esc(r.core_facts.stage)}</div>
        </td>
        <td>
          <div><strong>${esc(owner)}</strong></div>
          <div class="cell-sub">${esc(STRATUM_LABELS[r.owner.stratum] || r.owner.stratum)}${r.owner.paim_id ? " · " + esc(r.owner.paim_id) : ""}</div>
          ${mismatch}
        </td>
        <td>
          <div style="display:flex;flex-wrap:wrap;gap:4px;">${resultBadge(r)} ${stageTag}</div>
          <div class="cell-sub">${esc(FAMILY_LABELS[r.core_facts.technique_family] || r.core_facts.technique_family)}</div>
        </td>
        <td>
          <div>${classBadge(r.evidence.class)}</div>
          ${evalSub}
        </td>
        <td>
          <div>${supPill}</div>
          ${supList ? `<div class="cell-sub">${esc(supList)}</div>` : ""}
        </td>
        <td>${codingPill}</td>
        <td class="num"><span style="color:var(--blue-dark);font-weight:600;white-space:nowrap;">Inspect &rarr;</span></td>
      </tr>`;
    }).join("");

    els.tbody.innerHTML = html;
  }

  function renderDrawer(r) {
    const ev = r.evidence;
    const cf = r.core_facts;
    const sp = r.supplier;
    const ow = r.owner;

    els.drawerTitle.textContent = r.title;
    els.drawerSub.innerHTML =
      `<span class="pill pill--orange">Pre-Right-of-Reply</span> ` +
      `<span class="pill pill--grey">ATRS Snapshot 13 Dec 2026</span> ` +
      `<span class="pill pill--grey">Template v${esc(r.template_version)} (label: ${esc(r.version_label)})</span> ` +
      `<a href="${esc(r.url)}" target="_blank" rel="noopener" style="margin-left:6px;font-weight:600;font-size:13px;">Open GOV.UK record &nearr;</a>`;

    // 1. Evidence grade summary
    const isEval = ["C1", "C2a", "C2b"].includes(ev.class);
    const gradeHeadline = isEval
      ? `${ev.class} (${ev.class_label}) · ${ev.level ? "Maryland SMS Level " + ev.level : "SMS Not Scoreable"} · Study named: ${ev.study_named === "yes" ? "Yes" : "No"}`
      : `${ev.class} — ${ev.class_label}`;
    const levelCaveat = ev.level === 1
      ? "Maryland SMS Level 1 does not support a causal conclusion (minimum threshold: Level 3). "
      : "";
    const blindNote = ev.blind_codings
      ? `Blind dual coding (v1): Anthropic Claude (Opus 5.6) = <strong>${esc(ev.blind_codings.anthropic_claude)}</strong>; Google Gemini 4 Neon = <strong>${esc(ev.blind_codings.google_gemini_4_neon)}</strong>.`
      : "";

    let itemsHtml = "";
    if (!ev.items || !ev.items.length) {
      itemsHtml = `<p class="cell-sub" style="margin:6px 0 0;">No completed test, user-feedback result, or comparative evaluation is disclosed in the archived 13 December 2026 ATRS record (C4).</p>`;
    } else {
      itemsHtml = ev.items.map(function (it) {
        const metaParts = [
          `Kind: <strong>${esc(it.kind)}</strong>`,
          `Design: ${esc(it.design)}`,
          `Outcome: ${esc(it.outcome)}`,
          it.kind === "evaluation" ? `Direction: <strong>${esc(it.direction_of_effect)}</strong>` : "",
          it.kind === "evaluation" ? `Study named: <strong>${esc(it.study_named)}</strong>` : "",
          it.sms ? `Maryland SMS: <strong>Level ${esc(it.sms)}</strong>` : "",
          it.measurement && it.measurement !== "na" ? `Measurement: ${esc(it.measurement)}` : "",
          it.setting && it.setting !== "na" ? `Setting: ${esc(it.setting)}` : "",
          it.figure && it.figure !== "na" ? `Figure: ${esc(it.figure)}` : "",
          `Tester: ${esc(it.tester)}`,
          `Publication: ${esc(it.publication)}`,
        ].filter(Boolean).join(" · ");

        return `<div class="quote-card">
          <div class="quote-card__head">
            <span><strong>${esc(it.item_id)}</strong> (${esc(it.coding)})</span>
            <span><code>${esc(it.line)}</code></span>
          </div>
          <p class="quote-card__text">&ldquo;${esc(it.quote)}&rdquo;</p>
          <div class="quote-card__meta">${metaParts}${it.note ? `<br>Note: ${esc(it.note)}` : ""}</div>
        </div>`;
      }).join("");
    }

    // 2. Core facts & quotes
    const useChips = ["party", "public", "internal", "aggregate"].map(function (u) {
      const yes = cf[u] === "yes";
      const tip = u === "party" ? ' title="Used in handling the case of an identified party known to the body: individuals, households, organisations, premises, or places"' : "";
      return `<span class="pill ${yes ? "pill--blue" : "pill--grey"}"${tip}>${u}: ${esc(cf[u])}</span>`;
    }).join(" ");

    const codingProvenance = cf.coding === "dual_coded_settled"
      ? "Dual-coded blind (Anthropic Claude Opus 5.6 + Google Gemini 4 Neon), disagreements settled against the primary record by the first-pass model family."
      : cf.worked_test === "yes"
        ? "Single-coded for descriptive facts (Anthropic Claude Opus 5.6); AI inclusion and census-date status were settled in an earlier blind worked test."
        : "Single-coded (Anthropic Claude Opus 5.6); excluded from the blind inter-family comparison because design work used this record.";

    const quoteKeys = ["technique_family", "body_ai_claim", "party", "public", "internal", "aggregate"];
    const coreQuotesHtml = quoteKeys.map(function (k) {
      const q = cf.quotes && cf.quotes[k];
      if (!q) return "";
      const coder = q.quoted_by ? (CODER_LABELS[q.quoted_by] || q.quoted_by) : "";
      if (!q.quote) {
        return `<div class="quote-card" style="border-left-color:#94a3b8;">
          <div class="quote-card__head"><strong>${esc(FACT_LABELS[k] || k)}: ${esc(q.value)}</strong></div>
          <div class="quote-card__meta">No single-coder quote retained: ${esc(q.settled_because || "rule-settled")}.</div>
        </div>`;
      }
      return `<div class="quote-card">
        <div class="quote-card__head">
          <span><strong>${esc(FACT_LABELS[k] || k)}:</strong> ${esc(q.value)}</span>
          <span><code>${esc(q.lines)}</code> · basis: ${esc(q.basis)}</span>
        </div>
        <p class="quote-card__text">&ldquo;${esc(q.quote)}&rdquo;</p>
        <div class="quote-card__meta">${coder ? "Quoted in " + esc(coder) + " pass" : ""}${q.settled_because ? " · Settlement: " + esc(q.settled_because) : ""}</div>
      </div>`;
    }).join("");

    // 3. Suppliers
    const supQuotes = [];
    if (sp.involvement_quote) {
      supQuotes.push(`<div class="quote-card"><div class="quote-card__head"><strong>Third-party involvement (${esc(sp.involvement)})</strong><code>${esc(sp.involvement_lines)}</code></div><p class="quote-card__text">&ldquo;${esc(sp.involvement_quote)}&rdquo;</p></div>`);
    }
    if (sp.supplier_quote) {
      supQuotes.push(`<div class="quote-card"><div class="quote-card__head"><strong>Named supplier field</strong><code>${esc(sp.supplier_lines)}</code></div><p class="quote-card__text">&ldquo;${esc(sp.supplier_quote)}&rdquo;</p></div>`);
    }
    if (sp.procurement_quote) {
      supQuotes.push(`<div class="quote-card"><div class="quote-card__head"><strong>Procurement route</strong><code>${esc(sp.procurement_lines)}</code></div><p class="quote-card__text">&ldquo;${esc(sp.procurement_quote)}&rdquo;</p></div>`);
    }

    els.drawerBody.innerHTML = `
      <div class="drawer__section">
        <h4>1. Evidence Grade (Evidence Scale v2 · Exploratory)</h4>
        <div class="grade-hero">
          <div class="grade-hero__line">${esc(gradeHeadline)}</div>
          ${ev.direction_of_effect && ev.direction_of_effect.length ? `<div style="margin:6px 0;">${directionBadges(ev.direction_of_effect)}</div>` : ""}
          <div class="grade-hero__sub">${levelCaveat}${blindNote} Grades assess public evidence disclosed in the 13 December 2026 ATRS record, never the owning body.</div>
        </div>
        ${itemsHtml}
      </div>

      <div class="drawer__section">
        <h4>2. Owner Reconciliation (Deterministic Crosswalk)</h4>
        <div class="kv-grid">
          <div><div class="kv-item__k">Reconciled owning body</div><div class="kv-item__v"><strong>${esc(ownerDisplay(r))}</strong> ${ow.paim_id ? "(" + esc(ow.paim_id) + ")" : ""}</div></div>
          <div><div class="kv-item__k">PAIM stratum &amp; nation</div><div class="kv-item__v">${esc(STRATUM_LABELS[ow.stratum] || ow.stratum)}${ow.nation ? " · " + esc(ow.nation) : ""}</div></div>
          <div><div class="kv-item__k">Owner named in field 1.1 (<code>${esc(ow.line)}</code>)</div><div class="kv-item__v">${esc(ow.in_record)}</div></div>
          <div><div class="kv-item__k">GOV.UK metadata organisation</div><div class="kv-item__v"><code>${esc(ow.metadata_org)}</code> · ${esc(CHECK_LABELS[ow.check] || ow.check)}</div></div>
        </div>
        ${ow.note ? `<p class="cell-sub" style="margin-top:8px;">Crosswalk note: ${esc(ow.note)}</p>` : ""}
      </div>

      <div class="drawer__section">
        <h4>3. AI Definition, Stage &amp; Core Facts (Exploratory)</h4>
        <div class="kv-grid" style="margin-bottom:10px;">
          <div><div class="kv-item__k">AI inclusion &amp; clause</div><div class="kv-item__v">${resultBadge(r)}${cf.thin_kind ? " · " + esc(cf.thin_kind) : ""}</div></div>
          <div><div class="kv-item__k">Census date (13 Dec 2026)</div><div class="kv-item__v"><strong>${cf.counted_t1 === "yes" ? "Counted (active)" : "Not counted"}</strong> · Stage: ${esc(cf.stage)} (updated ${esc(cf.stage_updated || "n/a")})${cf.stage_mark ? " · " + esc(cf.stage_mark) : ""}</div></div>
          <div><div class="kv-item__k">Technique family</div><div class="kv-item__v"><strong>${esc(FAMILY_LABELS[cf.technique_family] || cf.technique_family)}</strong> · Tools in record: ${r.tools}</div></div>
          <div><div class="kv-item__k">Product &amp; embedded status</div><div class="kv-item__v">${esc(cf.product)} (embedded: ${esc(cf.embedded)}; own setup: ${esc(cf.own_setup)})</div></div>
        </div>
        <div style="margin-bottom:10px;display:flex;flex-wrap:wrap;gap:6px;">${useChips}</div>
        <p class="cell-sub" style="margin:0 0 10px;"><strong>Coding provenance:</strong> ${esc(codingProvenance)} Note: <code>party</code> covers individuals, households, organisations, premises, and places.</p>
        ${coreQuotesHtml}
      </div>

      <div class="drawer__section">
        <h4>4. Third-Party Involvement &amp; Procurement (Deterministic Parse)</h4>
        <div class="kv-grid" style="margin-bottom:10px;">
          <div><div class="kv-item__k">Deterministic reading</div><div class="kv-item__v"><strong>${esc(sp.reading)}</strong> (field 1.4: ${esc(sp.involvement)})</div></div>
          <div><div class="kv-item__k">Named suppliers (${(sp.suppliers || []).length})</div><div class="kv-item__v">${(sp.suppliers && sp.suppliers.length) ? esc(sp.suppliers.join("; ")) : "None named"}</div></div>
          <div><div class="kv-item__k">Procurement route(s)</div><div class="kv-item__v">${(sp.procurement && sp.procurement.length) ? esc(sp.procurement.join("; ")) : "Not stated"}</div></div>
          <div><div class="kv-item__k">Archived source SHA-256</div><div class="kv-item__v"><code title="${esc(r.archive.sha256)}">${esc(r.archive.sha256.slice(0, 20))}&hellip;</code></div></div>
        </div>
        ${supQuotes.join("")}
      </div>
    `;
  }

  function openDrawer(recordId) {
    const rec = ALL_RECORDS.find(function (r) { return r.record_id === recordId; });
    if (!rec) return;
    ACTIVE_ID = recordId;
    renderDrawer(rec);
    els.backdrop.classList.add("open");
    els.drawer.classList.add("open");
    els.drawer.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    const url = new URL(window.location.href);
    url.searchParams.set("record", recordId);
    window.history.replaceState({}, "", url.toString());
    updateDrawerNav();
  }

  function closeDrawer() {
    ACTIVE_ID = null;
    els.backdrop.classList.remove("open");
    els.drawer.classList.remove("open");
    els.drawer.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    const url = new URL(window.location.href);
    url.searchParams.delete("record");
    window.history.replaceState({}, "", url.toString());
  }

  function updateDrawerNav() {
    const idx = FILTERED.findIndex(function (r) { return r.record_id === ACTIVE_ID; });
    els.drawerPrev.disabled = idx <= 0;
    els.drawerNext.disabled = idx < 0 || idx >= FILTERED.length - 1;
  }

  function stepDrawer(delta) {
    const idx = FILTERED.findIndex(function (r) { return r.record_id === ACTIVE_ID; });
    const next = FILTERED[idx + delta];
    if (next) openDrawer(next.record_id);
  }

  function exportFilteredCsv() {
    const headers = [
      "record_id", "title", "owner_name", "owner_stratum", "owner_check",
      "coding", "result", "clause", "counted_t1", "technique_family",
      "party", "public", "internal", "aggregate",
      "evidence_class", "sms_level", "study_named", "direction_of_effect",
      "supplier_reading", "suppliers", "review_status", "source_basis", "url",
    ];
    const csvEsc = function (v) {
      const s = String(v == null ? "" : v);
      return /[",\r\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
    };
    const lines = [headers.join(",")];
    FILTERED.forEach(function (r) {
      lines.push([
        r.record_id, r.title, ownerDisplay(r), r.owner.stratum, r.owner.check,
        r.core_facts.coding, r.core_facts.result, r.core_facts.clause, r.core_facts.counted_t1, r.core_facts.technique_family,
        r.core_facts.party, r.core_facts.public, r.core_facts.internal, r.core_facts.aggregate,
        r.evidence.class, r.evidence.level || "", r.evidence.study_named, (r.evidence.direction_of_effect || []).join("; "),
        r.supplier.reading, (r.supplier.suppliers || []).join("; "), r.review_status, r.source_basis, r.url,
      ].map(csvEsc).join(","));
    });
    const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "paim-v0.1-alpha-atrs-filtered.csv";
    a.click();
    URL.revokeObjectURL(a.href);
  }

  function bindEvents() {
    let searchTimer = null;
    els.search.addEventListener("input", function () {
      clearTimeout(searchTimer);
      syncPresetHighlight("");
      searchTimer = setTimeout(render, 120);
    });

    [els.owner, els.stratum, els.result, els.t1, els.family, els.eclass, els.supplier, els.coding, els.use, els.ownerCheck, els.evalOnly].forEach(function (sel) {
      sel.addEventListener("change", function () {
        syncPresetHighlight("");
        render();
      });
    });

    els.presets.forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyPreset(btn.getAttribute("data-preset"));
      });
    });

    els.resetBtn.addEventListener("click", function () {
      clearAllFilters();
      syncPresetHighlight("all");
      render();
    });

    els.exportBtn.addEventListener("click", exportFilteredCsv);

    document.querySelectorAll("[data-sort]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const col = btn.getAttribute("data-sort");
        if (SORT_COL === col) SORT_ASC = !SORT_ASC;
        else { SORT_COL = col; SORT_ASC = true; }
        render();
      });
    });

    els.tbody.addEventListener("click", function (ev) {
      const tr = ev.target.closest("tr[data-record-id]");
      if (tr) openDrawer(tr.getAttribute("data-record-id"));
    });
    els.tbody.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter" || ev.key === " ") {
        const tr = ev.target.closest("tr[data-record-id]");
        if (tr) { ev.preventDefault(); openDrawer(tr.getAttribute("data-record-id")); }
      }
    });

    els.drawerClose.addEventListener("click", closeDrawer);
    els.backdrop.addEventListener("click", closeDrawer);
    els.drawerPrev.addEventListener("click", function () { stepDrawer(-1); });
    els.drawerNext.addEventListener("click", function () { stepDrawer(1); });
    els.drawerLink.addEventListener("click", function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(window.location.href).then(function () {
        const prev = els.drawerLink.textContent;
        els.drawerLink.textContent = "Link copied";
        setTimeout(function () { els.drawerLink.textContent = prev; }, 1600);
      });
    });

    document.addEventListener("keydown", function (ev) {
      if (!ACTIVE_ID) return;
      if (ev.key === "Escape") closeDrawer();
      else if (ev.key === "ArrowLeft") stepDrawer(-1);
      else if (ev.key === "ArrowRight") stepDrawer(1);
    });
  }

  function init() {
    fetch("data/explorer-records.json")
      .then(function (resp) {
        if (!resp.ok) throw new Error("HTTP " + resp.status);
        return resp.json();
      })
      .then(function (records) {
        ALL_RECORDS = records.map(function (r) {
          r._haystack = buildSearchHaystack(r);
          return r;
        });
        populateOwnerDropdown(ALL_RECORDS);
        bindEvents();
        if (!applyQueryParams()) {
          syncPresetHighlight("all");
        }
        render();
      })
      .catch(function (err) {
        els.tbody.innerHTML = '<tr><td colspan="7" style="padding:24px;color:#b42318;">Could not load <code>data/explorer-records.json</code> (' + esc(err.message) + '). Serve this folder over HTTP (e.g. GitHub Pages or a local static server).</td></tr>';
      });
  }

  init();
})();
