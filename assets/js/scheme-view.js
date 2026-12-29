// Scheme view for the Ringing DP website.
//
// - The banner selector picks a ringing scheme; the choice is kept in localStorage
//   and in the URL (?scheme=euring), so a link opens the site for that scheme.
// - Table and vocabulary pages then show the scheme's own field names and codes next
//   to the Ringing DP fields and values (from _data/schemes.yml and translations/).
// - <div class="scheme-overview" data-scheme="euring"> renders a scheme's overview:
//   coverage strip and record translator.
// - <div class="age-figure" data-codes="1,2,3,4" data-systems="..."> renders the
//   "same digit, different meaning" figure.
(function () {
  "use strict";
  const D = window.RINGING_DP;
  if (!D) return;
  const STORE = "ringing-dp-scheme";
  const schemes = D.schemes || [];
  const byId = Object.fromEntries(schemes.map((s) => [s.id, s]));
  const systemLabel = Object.fromEntries((D.codeSystems || []).map((c) => [c.value, c.label]));

  const CONCEPTS = [
    ["Ring and bird", ["ring_scheme", "ring_number", "bird_id", "ring_action", "previous_ring_scheme", "previous_ring_number"]],
    ["Encounter", ["encounter_type", "vitality", "released", "circumstances", "catching_method"]],
    ["Treatment", ["manipulation"]],
    ["Species", ["avibase_id"]],
    ["Date and time", ["datetime", "start_datetime", "end_datetime"]],
    ["Place", ["latitude", "longitude", "coordinate_uncertainty", "geometry", "locality", "site_id"]],
    ["Age", ["life_stage", "calendar_year", "calendar_year_exact", "age_years_min", "age_years_max", "moult_cycle", "age_method"]],
    ["Sex", ["sex", "sex_certainty", "sex_method"]],
    ["Measurements", ["wing", "wing_method", "tarsus", "tarsus_method", "bill", "bill_method", "head", "tail", "mass", "p8"]],
    ["Scores", ["fat_score", "fat_scale", "muscle_score", "muscle_scale", "brood_patch", "brood_patch_scale"]],
    ["Moult", ["primary_moult", "secondary_moult", "tertial_moult", "tail_moult", "body_moult", "body_moult_scale"]],
    ["Marks", ["marks", "colour_marks", "tag_id"]],
    ["Ringer", ["ringer_id"]],
  ];
  const MATCH_TEXT = {
    exact: "same meaning",
    close: "nearly the same",
    broad: "broader in Ringing DP",
    related: "related",
    none: "no Ringing DP value; the code is kept verbatim",
  };
  const RANK = { exact: 0, close: 1, broad: 2, related: 3, none: 4 };

  // ---------------------------------------------------------------- helpers

  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const url = (path) => D.baseurl + path;
  const bare = (f) => f.split(".").pop();
  const tables = (cs) => (D.translations && D.translations[cs]) || {};
  const META = new Set(["code", "match", "note"]);
  // A translated field belongs to captures, or only to reports (e.g. circumstances).
  const qualify = (k) => (D.captureFields.includes(k) || !(D.reportFields || []).includes(k) ? "captures." : "reports.") + k;

  function lookup(cs, table, code) {
    const rows = tables(cs)[table] || [];
    return rows.find((r) => String(r.code) === String(code)) || null;
  }

  function rowValues(row) {
    return Object.keys(row)
      .filter((k) => !META.has(k) && row[k] !== "" && row[k] != null)
      .map((k) => ({ field: qualify(k), value: String(row[k]) }));
  }

  // Ringing DP values for one field of a scheme's example record.
  function translate(scheme, f) {
    if (f.table) {
      const code = f.code != null ? f.code : f.example;
      const row = lookup(scheme.code_system, f.table, code);
      const out = row ? rowValues(row) : [];
      (f.extra_to || []).forEach((t, i) => out.unshift({ field: t, value: String((f.extra_value || [])[i]) }));
      return {
        out,
        match: row ? row.match : "none",
        note: row ? row.note : "Code not in the translation table.",
        source: `${D.repository}/blob/main/translations/${scheme.code_system}/${f.table}.csv`,
        table: f.table,
      };
    }
    const out = (f.to || []).map((t, i) => ({ field: t, value: (f.value || [])[i] == null ? "" : String(f.value[i]) }));
    return { out, match: f.match || "exact", note: f.how || "" };
  }

  // Which Ringing DP fields a scheme fills, with the scheme field names and codes.
  function index(scheme) {
    const fields = {}; // "captures.life_stage" -> Set of scheme field names
    const codes = {}; // "life_stage" -> value -> [codes]
    const add = (field, name) => (fields[field] = fields[field] || new Set()).add(name);
    (scheme.fields || []).forEach((f) => {
      (f.to || []).forEach((t) => add(t, f.name));
      (f.extra_to || []).forEach((t) => add(t, f.name));
      if (f.table) {
        (tables(scheme.code_system)[f.table] || []).slice(0, 1).forEach((row) =>
          Object.keys(row).filter((k) => !META.has(k)).forEach((k) => add(qualify(k), f.name)));
      }
    });
    Object.entries(tables(scheme.code_system)).forEach(([table, rows]) => {
      rows.forEach((row) => {
        Object.keys(row).filter((k) => !META.has(k)).forEach((k) => {
          if (!fields[qualify(k)]) add(qualify(k), `(${table} codes)`);
          String(row[k] || "").split(",").filter(Boolean).forEach((v) => {
            codes[k] = codes[k] || {};
            (codes[k][v] = codes[k][v] || []).push(row.code === "" ? "(blank)" : row.code);
          });
        });
      });
    });
    return { fields, codes };
  }

  // Match levels per concept, from the example record and all translation tables.
  function coverage(scheme) {
    const levels = {};
    const push = (field, m) => {
      const c = CONCEPTS.find(([, fs]) => fs.includes(bare(field)));
      if (c) (levels[c[0]] = levels[c[0]] || []).push(m || "exact");
    };
    (scheme.fields || []).forEach((f) => {
      if (!f.table) (f.to || []).forEach((t) => push(t, f.match));
      (f.extra_to || []).forEach((t) => push(t, "exact"));
    });
    // Each code counts once per concept, however many columns of its row fall in it.
    Object.values(tables(scheme.code_system)).forEach((rows) =>
      rows.forEach((row) => {
        const concepts = new Set(Object.keys(row).filter((k) => !META.has(k))
          .map((k) => (CONCEPTS.find(([, fs]) => fs.includes(k)) || [])[0]).filter(Boolean));
        concepts.forEach((c) => (levels[c] = levels[c] || []).push(row.match || "exact"));
      }));
    return CONCEPTS.map(([name]) => {
      const ms = levels[name] || [];
      const n = (m) => ms.filter((x) => x === m).length;
      let status = "absent";
      if (ms.length) status = n("none") ? "partly" : ms.every((m) => m === "exact") ? "exact" : "close";
      const detail = ms.length
        ? ["exact", "close", "broad", "related", "none"].filter(n).map((m) => `${n(m)} ${m}`).join(", ") + " (codes and fields)"
        : "not in this scheme's format (or not yet mapped)";
      const short = status === "exact" ? "all exact" : status === "close" ? "all translated"
        : status === "partly" ? `${ms.length - n("none")} of ${ms.length} codes` : "–";
      return { name, status, detail, short };
    });
  }

  // ---------------------------------------------------------------- scheme choice

  function current() {
    const p = new URLSearchParams(location.search).get("scheme");
    if (p !== null) return byId[p] ? p : "";
    try { return localStorage.getItem(STORE) || ""; } catch (e) { return ""; }
  }

  function choose(id) {
    try { id ? localStorage.setItem(STORE, id) : localStorage.removeItem(STORE); } catch (e) { /* private mode */ }
    const u = new URL(location.href);
    id ? u.searchParams.set("scheme", id) : u.searchParams.delete("scheme");
    history.replaceState(null, "", u);
    render(id);
  }

  // ---------------------------------------------------------------- page annotations

  function clear() {
    document.querySelectorAll(".scheme-annot").forEach((e) => e.remove());
    document.querySelectorAll(".scheme-hit").forEach((e) => e.classList.remove("scheme-hit"));
  }

  function annotateTables(scheme) {
    const idx = index(scheme);
    document.querySelectorAll("tr[data-field]").forEach((tr) => {
      const key = `${tr.dataset.table}.${tr.dataset.field}`;
      const names = idx.fields[key];
      const cell = tr.children[1];
      if (!cell) return;
      if (names) {
        tr.classList.add("scheme-hit");
        const note = document.createElement("p");
        note.className = "scheme-annot scheme-note small";
        note.innerHTML = `<strong>${esc(scheme.name)}</strong>: ${[...names].map((n) => `<span class="scheme-field">${esc(n)}</span>`).join(", ")}`;
        cell.insertBefore(note, cell.firstChild);
      }
      const codes = idx.codes[tr.dataset.field] || {};
      tr.querySelectorAll("li[data-value]").forEach((li) => {
        const c = codes[li.dataset.value];
        if (!c) return;
        const span = document.createElement("span");
        span.className = "scheme-annot scheme-code";
        span.textContent = `${scheme.name} ${c.join(", ")}`;
        li.querySelector("code").after(span);
      });
    });
    document.querySelectorAll("tr[data-vocabulary]").forEach((tr) => {
      const fields = Object.keys(D.vocabularyOf).filter((f) => D.vocabularyOf[f] === tr.dataset.vocabulary);
      const c = [...new Set(fields.flatMap((f) => (idx.codes[f] || {})[tr.dataset.value] || []))];
      if (!c.length) return;
      const span = document.createElement("span");
      span.className = "scheme-annot scheme-code";
      span.textContent = `${scheme.name} ${c.join(", ")}`;
      tr.children[0].appendChild(span);
    });
  }

  // ---------------------------------------------------------------- scheme overview

  function chips(out, match) {
    if (!out.length) return `<span class="text-muted small">no value (kept verbatim)</span>`;
    return out.map((o) => {
      const [table, field] = o.field.includes(".") ? o.field.split(".") : ["captures", o.field];
      const href = url(`/tables/${table}/#${field}`);
      const label = (D.labels[D.vocabularyOf[field]] || {})[o.value];
      return `<span class="dp-chip match-${esc(match)}"><a href="${href}"><code>${esc(table)}.${esc(field)}</code></a> = <code>${esc(o.value)}</code>${label && label !== o.value ? ` <span class="small text-muted">${esc(label)}</span>` : ""}</span>`;
    }).join(" ");
  }

  function renderOverview(el) {
    const s = byId[el.dataset.scheme];
    if (!s) return;
    const cov = coverage(s);
    const rows = (s.fields || []).map((f, i) => {
      const t = translate(s, f);
      const source = t.source ? ` <a class="small" href="${t.source}">${esc(t.table)}.csv</a>` : "";
      return `<tr class="match-row-${esc(t.match)}">
        <td><strong>${esc(f.name)}</strong></td>
        <td><code class="scheme-value">${esc(f.example)}</code></td>
        <td class="arrow" aria-hidden="true">→</td>
        <td>${chips(t.out, t.match)}
          <div class="small text-muted translator-note"><span class="match-badge match-${esc(t.match)}" title="${esc(MATCH_TEXT[t.match] || "")}">${esc(t.match)}</span> ${esc(t.note || "")}${source}</div></td>
      </tr>`;
    }).join("");
    const others = schemes.filter((o) => o.id !== s.id)
      .map((o) => `<a class="btn btn-sm btn-outline-secondary" href="${url(o.page)}?scheme=${o.id}#scheme-${o.id}">${esc(o.name)}</a>`).join(" ");
    el.innerHTML = `
      <div class="scheme-intro">
        <p><strong>${esc(s.title)}</strong> · ${esc(s.region)}</p>
        <p class="small">${esc(s.members || "")}</p>
        <p class="small"><strong>Record format</strong>: ${esc(s.record || "")}</p>
      </div>
      <h4>What ${esc(s.name)} data become in Ringing DP</h4>
      <div class="coverage" role="list">
        ${cov.map((c) => `<div class="coverage-cell cov-${c.status}" role="listitem" title="${esc(c.detail)}"><span>${esc(c.name)}</span><small>${esc(c.short)}</small></div>`).join("")}
      </div>
      <p class="small text-muted">Each concept is coloured by how well the scheme's codes translate (hover for counts): <span class="match-badge match-exact">all exact</span> same meaning, <span class="match-badge match-close">all translated</span> every code has a Ringing DP value, some only nearly the same, <span class="match-badge match-partly">n of m codes</span> some codes have no Ringing DP value yet and stay in the verbatim columns, <span class="match-badge match-absent">–</span> not in the format. Original codes are always kept, so nothing is lost.</p>
      <h4>One record, field by field</h4>
      <p class="small">${esc(s.example_title)} (an illustrative record, not a real bird). Coded values are looked up in the published <a href="${url("/crosswalk/#" + s.code_system)}">translation tables</a>.</p>
      <div class="table-responsive"><table class="table translator">
        <thead><tr><th>${esc(s.name)} field</th><th>Value</th><th></th><th>Ringing DP</th></tr></thead>
        <tbody>${rows}</tbody>
      </table></div>
      <p class="small">The same view exists for ${others}</p>`;
  }

  // ---------------------------------------------------------------- age figure

  function ageText(row) {
    if (!row) return null;
    const parts = [];
    const stage = (D.labels.life_stage || {})[row.life_stage] || row.life_stage;
    if (stage) parts.push(stage);
    if (row.calendar_year) parts.push(`calendar year ${row.calendar_year}${row.calendar_year_exact === "false" ? " or later" : ""}`);
    if (row.age_years_min || row.age_years_max) parts.push(`${row.age_years_min || "?"}–${row.age_years_max || "…"} years old`);
    return parts.join(", ");
  }

  function renderAgeFigure(el, selected) {
    const codes = (el.dataset.codes || "").split(",");
    const systems = (el.dataset.systems || "").split(",").filter((cs) => tables(cs).age);
    const head = systems.map((cs) => {
      const on = schemes.some((s) => s.code_system === cs && s.id === selected);
      return `<th class="${on ? "selected" : ""}">${esc(systemLabel[cs] || cs)}</th>`;
    }).join("");
    const body = codes.map((code) => `<tr><th scope="row"><span class="age-code">${esc(code)}</span></th>${systems.map((cs) => {
      const row = lookup(cs, "age", code);
      const on = schemes.some((s) => s.code_system === cs && s.id === selected);
      const cls = `${row ? "stage-" + esc(row.life_stage) : "unused"} ${on ? "selected" : ""}`;
      return `<td class="${cls}">${row ? esc(ageText(row)) : '<span class="text-muted">not used</span>'}</td>`;
    }).join("")}</tr>`).join("");
    el.innerHTML = `<div class="table-responsive"><table class="table age-table"><thead><tr><th>Age code</th>${head}</tr></thead><tbody>${body}</tbody></table></div>`;
  }

  // ---------------------------------------------------------------- render

  function render(id) {
    const s = byId[id];
    document.body.classList.toggle("scheme-on", !!s);
    const select = document.getElementById("scheme-select");
    if (select) select.value = s ? id : "";
    const link = document.getElementById("scheme-link");
    if (link) {
      link.hidden = !s;
      if (s) {
        link.href = `${url(s.page)}?scheme=${s.id}#scheme-${s.id}`;
        link.textContent = `${s.name} overview →`;
      }
    }
    clear();
    if (s) annotateTables(s);
    document.querySelectorAll(".age-figure").forEach((el) => renderAgeFigure(el, id));
  }

  function init() {
    const banner = document.querySelector(".draft-banner");
    new ResizeObserver(() => {
      document.documentElement.style.setProperty("--banner-height", `${banner.offsetHeight + 8}px`);
    }).observe(banner);
    document.querySelectorAll(".scheme-overview").forEach(renderOverview);
    const select = document.getElementById("scheme-select");
    if (select) select.addEventListener("change", (e) => choose(e.target.value));
    // Opening a scheme's own overview selects that scheme.
    const here = document.querySelector(".scheme-overview[data-scheme]");
    const param = new URLSearchParams(location.search).get("scheme");
    if (here && param === null && !current()) choose(here.dataset.scheme);
    else if (param !== null) choose(current());
    else render(current());
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
