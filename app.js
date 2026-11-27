/* ADA Degree Monitor — all logic. Data: window.DEGREE, window.TIMETABLE, optional window.PERSONAL.
   Progress (grades, closed tasks, theme) lives in localStorage under KEY. */
(function () {
  "use strict";
  const KEY = "ada-monitor-v1";
  const D = window.DEGREE || { subjects: [] };
  const TT = window.TIMETABLE || [];
  const MATS = window.MATERIALS || [];
  const P = window.PERSONAL || null;
  const GP = { "A+": 4, "A": 4, "A-": 3.7, "B+": 3.3, "B": 3, "B-": 2.7, "C+": 2.3, "C": 2, "C-": 1.7, "D+": 1.3, "D": 1, "E": 0 };
  const GRADES = ["", "A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "E", "AB"];
  const KIND = { notes: "Short notes", past: "Past papers", revision: "Revision sheets", tutorial: "Tutorials", mock: "Mock papers", lecture: "Lectures", practice: "Lecturer practice & tasks" };
  const ORDER = ["notes", "past", "revision", "tutorial", "mock", "lecture", "practice"];
  const PART = { "1-1": "Semester 1 · Part 1", "1-2": "Semester 1 · Part 2", "2-1": "Semester 2 · Part 1", "2-2": "Semester 2 · Part 2" };
  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const TODAY = iso(new Date());
  const fmt = (s) => { const d = new Date(s + "T00:00:00"); return d.toLocaleDateString(undefined, { day: "numeric", month: "short" }); };
  const daysTo = (s) => Math.round((new Date(s + "T00:00:00") - new Date(TODAY + "T00:00:00")) / 864e5);

  // ---------- state ----------
  // Everything the user does is kept in S and written to localStorage after every change, so the next visit
  // (same device + browser) starts exactly where they left off. Backup/Restore moves S between devices.
  const UI_DEFAULT = { mFilter: "open", openM: [], ttF: "all", matQ: "", learnOpen: [], qsub: "ALL", qsec: "ALL", qn: 20 };
  function loadState() {
    let x = {};
    try { x = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { x = {}; }
    const s = Object.assign({ v: 3, grades: {}, done: {}, theme: null, mat: {}, quiz: [], sec: {}, run: null, runU: 0, ts: {}, saved: null, lastBackup: null }, x);
    s.ui = Object.assign({}, UI_DEFAULT, x.ui || {});
    if (P && P.grades) for (const k in P.grades) if (!(k in s.grades)) s.grades[k] = P.grades[k];
    return s;
  }
  let S = loadState();
  let saveOk = true;
  function save() {
    try { S.saved = Date.now(); localStorage.setItem(KEY, JSON.stringify(S)); saveOk = true; } catch (e) { saveOk = false; }
    showSaved(); if (typeof schedulePush === "function") schedulePush();
  }
  // every change to synced progress records WHEN it happened (also for un-ticks), so devices can be merged item by item
  const MAPS = ["grades", "done", "mat", "sec"];
  function setK(map, k, v) { if (v == null || v === "") delete S[map][k]; else S[map][k] = v; S.ts[map + "|" + k] = Date.now(); }
  function setRun(r) { S.run = r; S.runU = Date.now(); }
  // ask the browser not to evict our data (honoured on installed apps / https)
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist(); } catch (e) {}
  const tid = (s, t) => `${s.code}|${t.id}`;

  // ---------- calculations ----------
  function status(s) {
    const g = S.grades[s.code] || "";
    if (g === "AB") return { c: "bad", t: "Absent · sit next exam" };
    if (g in GP) return GP[g] >= 2 ? { c: "pass", t: "Passed" } : { c: "bad", t: "Below C · resit" };
    if (s.exam && s.exam < TODAY) return { c: "wait", t: "Awaiting result" };
    return { c: "up", t: s.exam ? "Upcoming" : "To be scheduled" };
  }
  function totals() {
    let cr = 0, qp = 0, pass = 0, used = 0;
    for (const s of D.subjects) {
      const g = S.grades[s.code];
      if (g in GP) { cr += s.credits; qp += s.credits * GP[g]; if (GP[g] >= 2) pass += s.credits; used += s.credits * (4 - GP[g]); }
    }
    const gpa = cr ? qp / cr : null;
    const tasks = D.subjects.reduce((n, s) => n + s.tasks.length, 0);
    const done = D.subjects.reduce((n, s) => n + s.tasks.filter((t) => S.done[tid(s, t)]).length, 0);
    return { cr, pass, gpa, used, tasks, done, total: D.subjects.reduce((n, s) => n + s.credits, 0) };
  }
  const klass = (g) => g == null ? "No grades yet" : g >= 3.7 ? "First Class range" : g >= 3.3 ? "Second Upper range" : g >= 3 ? "Second Lower range" : g >= 2 ? "Pass range" : "Below pass";
  function nextExam() {
    const ex = TT.filter((e) => e.kind === "exam" && e.date >= TODAY).map((e) => e.date);
    const subj = D.subjects.filter((s) => s.exam && s.exam >= TODAY).sort((a, b) => a.exam.localeCompare(b.exam));
    const date = subj.length ? subj[0].exam : ex[0];
    return date ? { date, subs: subj.filter((s) => s.exam === date) } : null;
  }

  // ---------- overview ----------
  function kpis(el, T) {
    const nx = nextExam();
    const items = [
      ["GPA", T.gpa == null ? "–" : T.gpa.toFixed(2), `${T.cr} graded credits`],
      ["Credits passed", `${T.pass}/${T.total}`, "Level I needs 30"],
      ["Next exam", nx ? `${daysTo(nx.date)}d` : "–", nx ? `${fmt(nx.date)} · ${nx.subs.map((s) => s.code).join(", ") || "Final exam"}` : "no exam scheduled", nx && daysTo(nx.date) <= 3],
      ["Issues closed", `${T.done}/${T.tasks}`, `${T.tasks ? Math.round((100 * T.done) / T.tasks) : 0}% of all study tasks`],
    ];
    el.innerHTML = items.map(([l, v, s, a]) => `<div class="kpi${a ? " alert" : ""}"><span class="l">${l}</span><span class="v">${esc(v)}</span><span class="s">${esc(s)}</span></div>`).join("");
  }
  function overview() {
    const T = totals();
    $("#p-index").textContent = P && P.index ? `index ${P.index}` : "index not set";
    $("#p-prog").textContent = `${D.programme} · ${D.university} · Level I, intake ${D.intake}`;
    const pct = T.tasks ? Math.round((100 * T.done) / T.tasks) : 0;
    const av = $("#avatar"); av.style.setProperty("--p", pct + "%"); av.innerHTML = `<span>${P && P.index ? esc(P.index.slice(-3)) : "ADA"}</span>`;
    av.title = `${pct}% of study tasks closed`;
    $("#k-gpa").textContent = T.gpa == null ? "–" : T.gpa.toFixed(2);
    $("#k-cred").textContent = `${T.pass}/${T.total}`;
    $("#k-done").textContent = T.done;
    const kc = $("#k-class"); kc.textContent = klass(T.gpa); kc.className = "class-pill" + (T.gpa >= 3.7 ? " first" : "");
    kpis($("#kpis"), T);
    graph(); heat(); upcoming(); nextdo(); weak();
  }
  // sections whose quiz is not yet passed (80%), for subjects with a question bank – nearest exam first
  function weak() {
    const out = [];
    for (const s of D.subjects) {
      if (!QZ.subjects[s.code]) continue;
      const soon = s.exam && s.exam >= TODAY ? s.exam : "9999";
      for (const sec of QZ.subjects[s.code].sections) {
        if (sec.id.endsWith("-0") || !sec.nq) continue;
        const b = best(sec.id);
        if (b == null || b < PASS) out.push({ s, sec, b, soon });
      }
    }
    out.sort((x, y) => x.soon.localeCompare(y.soon) || (x.b ?? -1) - (y.b ?? -1));
    $("#weak").innerHTML = out.length ? out.slice(0, 8).map(({ s, sec, b }) =>
      `<li><span class="d">${s.code}</span><span>${esc(sec.title)}<br><span class="small dim">${b == null ? "not tried yet" : `best ${pct(b)} – need ${PASS * 100}%`}${s.exam && s.exam >= TODAY ? ` · exam in ${daysTo(s.exam)}d` : ""}</span></span><button class="btn sm" data-start="${sec.id}">Quiz</button></li>`).join("")
      : `<li><span></span><span class="dim">Every section quiz passed at ${PASS * 100}%+. 🎉</span><span></span></li>`;
  }
  function graph() {
    const parts = ["1-1", "1-2", "2-1", "2-2"];
    const colW = 270, x0 = 24, railY = 44;
    const maxN = Math.max(...parts.map((p) => D.subjects.filter((s) => `${s.semester}-${s.part}` === p).length));
    const H = 92 + maxN * 52, W = x0 + parts.length * colW + 190;
    let svg = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Degree progress graph">`;
    svg += `<path class="rail on" d="M4 ${railY} H ${x0 + parts.length * colW - 30}"/><path class="rail" d="M ${x0 + parts.length * colW - 30} ${railY} H ${W - 6}" stroke-dasharray="4 5"/>`;
    parts.forEach((p, i) => {
      const x = x0 + i * colW, subs = D.subjects.filter((s) => `${s.semester}-${s.part}` === p);
      const allPass = subs.every((s) => status(s).c === "pass");
      svg += `<circle cx="${x}" cy="${railY}" r="7" fill="${allPass ? "var(--accent)" : "var(--surface)"}" stroke="var(--accent)" stroke-width="2.5"/>`;
      svg += `<text class="hd" x="${x - 4}" y="${railY - 14}">${PART[p]}</text>`;
      svg += `<path class="rail${allPass ? " on" : ""}" d="M ${x} ${railY + 7} V ${88 + (subs.length - 1) * 52}"/>`;
      subs.forEach((s, j) => {
        const st = status(s), y = 88 + j * 52, col = { pass: "var(--pass)", wait: "var(--wait)", bad: "var(--bad)", up: "var(--up)" }[st.c];
        const g = S.grades[s.code] || "";
        svg += `<circle cx="${x}" cy="${y}" r="9" fill="${st.c === "pass" ? col : "var(--surface)"}" stroke="${col}" stroke-width="2.5"><title>${esc(s.code + " " + s.name + " — " + st.t)}</title></circle>`;
        svg += `<text x="${x + 18}" y="${y - 2}">${s.code}${g ? " · " + esc(g) : ""}</text><text class="lab" x="${x + 18}" y="${y + 16}">${esc(st.t)}</text>`;
      });
    });
    ["Level II", "Level III"].forEach((l, i) => {
      const x = x0 + parts.length * colW + i * 95 + 10;
      svg += `<circle cx="${x}" cy="${railY}" r="7" fill="var(--surface)" stroke="var(--line)" stroke-width="2.5"/><text class="lab" x="${x - 30}" y="${railY + 28}">${l}</text>`;
    });
    $("#graph").innerHTML = svg + "</svg>";
  }
  function heat() {
    const year = Number(TODAY.slice(0, 4)), counts = {};
    const bump = (d) => { if (d) counts[d] = (counts[d] || 0) + 1; };
    for (const k in S.done) bump(S.done[k]);                 // milestone issues closed
    for (const k in S.mat) bump(S.mat[k]);                   // files ticked in Learn
    for (const a of S.quiz) bump(iso(new Date(a.id)));       // quiz attempts
    const start = new Date(year, 0, 1); start.setDate(start.getDate() - start.getDay());
    const end = new Date(year, 11, 31);
    let cells = "", months = "", lastM = -1, col = 0, total = 0;
    for (let d = new Date(start); d <= end; d.setDate(d.getDate() + 1)) {
      const k = iso(d), n = counts[k] || 0, inYear = d.getFullYear() === year;
      if (d.getDay() === 0) { const m = d.getMonth(); months += `<span style="width:16px">${m !== lastM && inYear ? d.toLocaleDateString(undefined, { month: "short" }) : ""}</span>`; if (inYear) lastM = m; col++; }
      total += inYear ? n : 0;
      const l = n === 0 ? 0 : n === 1 ? 1 : n <= 3 ? 2 : n <= 6 ? 3 : 4;
      cells += `<i data-l="${inYear ? l : 0}" class="${k === TODAY ? "today" : ""}" title="${k}: ${n} study action${n === 1 ? "" : "s"}" style="${inYear ? "" : "visibility:hidden"}"></i>`;
    }
    $("#heat-title").textContent = `${total} study actions in ${year}`;
    $("#heat").innerHTML = `<div class="heat-months">${months}</div><div class="heat">${cells}</div>
      <div class="heat-legend">Less <i style="background:var(--h0)"></i><i style="background:var(--h1)"></i><i style="background:var(--h2)"></i><i style="background:var(--h3)"></i><i style="background:var(--h4)"></i> More</div>`;
  }
  function upcoming() {
    const seen = {}; const ev = [];
    for (const e of TT.filter((x) => x.date >= TODAY)) { const k = e.date + "|" + e.text; if (seen[k]) { seen[k].slots.push(e.slot); continue; } seen[k] = Object.assign({}, e, { slots: [e.slot] }); ev.push(seen[k]); }
    ev.splice(8);
    $("#upcoming").innerHTML = ev.length ? ev.map((e) => `<li><span class="d">${fmt(e.date)} · ${daysTo(e.date)}d</span><span>${esc(e.text)}${e.kind === "exam" ? examWho(e) : ""}<br><span class="small dim">${esc(e.slots.filter(Boolean).join(" · "))}</span></span><span class="tag ${e.kind}">${e.kind}</span></li>`).join("")
      : `<li><span></span><span class="dim">Nothing left on the 2026 schedule.</span><span></span></li>`;
  }
  const examWho = (e) => { const s = D.subjects.filter((x) => x.exam === e.date).map((x) => x.code); return s.length ? ` <span class="dim">(${s.join(", ")})</span>` : ""; };
  function nextdo() {
    const subs = D.subjects.filter((s) => s.exam && s.exam >= TODAY).sort((a, b) => a.exam.localeCompare(b.exam));
    const out = [];
    for (const s of subs) {
      const open = s.tasks.filter((t) => !S.done[tid(s, t)]).sort((a, b) => ORDER.indexOf(a.kind) - ORDER.indexOf(b.kind));
      open.slice(0, 3).forEach((t) => out.push([s, t]));
      if (out.length >= 7) break;
    }
    $("#nextdo").innerHTML = out.length ? out.map(([s, t]) => `<li><span class="d">${s.code}</span><span>${esc(t.title)}</span><span class="lbl">${esc(t.label)}</span></li>`).join("")
      : `<li><span></span><span class="dim">All open study tasks are done. 🎉</span><span></span></li>`;
  }

  // ---------- milestones ----------
  let mFilter = S.ui.mFilter; const openM = new Set(S.ui.openM);
  function milestones() {
    document.querySelectorAll(".seg button").forEach((b) => b.classList.toggle("on", b.dataset.f === mFilter));
    const rows = D.subjects.map((s) => {
      const done = s.tasks.filter((t) => S.done[tid(s, t)]).length;
      return { s, done, total: s.tasks.length, closed: s.tasks.length > 0 && done === s.tasks.length };
    }).filter((m) => m.total > 0 && (mFilter === "all" || (mFilter === "open" ? !m.closed : m.closed)))
      .sort((a, b) => (a.closed - b.closed) || ((a.s.exam || "9999") >= TODAY ? 0 : 1) - ((b.s.exam || "9999") >= TODAY ? 0 : 1) || (a.s.exam || "9999").localeCompare(b.s.exam || "9999"));
    if (!rows.length) { $("#mlist").innerHTML = `<div class="card empty">No ${mFilter} milestones.</div>`; return; }
    $("#mlist").innerHTML = rows.map(({ s, done, total }) => {
      const pct = Math.round((100 * done) / total), dl = s.exam ? daysTo(s.exam) : null;
      const due = s.exam ? (dl < 0 ? `<span>exam was ${fmt(s.exam)}</span>` : `<span class="${dl <= 3 ? "late" : ""}">due ${fmt(s.exam)} · ${dl} day${dl === 1 ? "" : "s"} left</span>`) : `<span>no exam date yet</span>`;
      const groups = ORDER.filter((k) => s.tasks.some((t) => t.kind === k)).map((k) => {
        const items = s.tasks.filter((t) => t.kind === k).map((t) => {
          const id = tid(s, t), d = S.done[id];
          return `<div class="issue${d ? " done" : ""}"><input type="checkbox" id="c-${esc(id)}" data-id="${esc(id)}" ${d ? "checked" : ""}>
            <label for="c-${esc(id)}">${esc(t.title)}<span class="lbl">${esc(t.label)}</span></label><span class="when">${d ? "closed " + fmt(d) : ""}</span></div>`;
        }).join("");
        return `<div class="grp">${KIND[k]}</div>${items}`;
      }).join("");
      return `<details class="ms" data-code="${s.code}" ${openM.has(s.code) ? "open" : ""}><summary>
        <div><div class="t"><b>${esc(s.name)}</b><span class="code">${s.code} · ${PART[s.semester + "-" + s.part]}</span></div>
        <div class="meta">${due}<span>${s.credits} credits</span><span class="st ${status(s).c}">${esc(status(s).t)}</span></div></div>
        <div class="prog"><div class="track"><div class="fill" style="width:${pct}%"></div></div><div class="n"><span>${pct}% complete</span><span>${total - done} open · ${done} closed</span></div></div>
        </summary><div class="issues">${groups}</div></details>`;
    }).join("");
  }
  document.addEventListener("toggle", (e) => {
    const el = e.target; if (!el.classList) return;
    if (el.classList.contains("ms")) { el.open ? openM.add(el.dataset.code) : openM.delete(el.dataset.code); S.ui.openM = [...openM]; save(); }
    else if (el.dataset && el.dataset.keep) {           // Learn subjects and sections remember open/closed
      const set = new Set(S.ui.learnOpen), had = set.has(el.dataset.keep);
      el.open ? set.add(el.dataset.keep) : set.delete(el.dataset.keep);
      if (had !== el.open) { S.ui.learnOpen = [...set]; save(); }
    }
  }, true);
  document.addEventListener("change", (e) => {
    const id = e.target.dataset && e.target.dataset.id;
    if (!id) return;
    setK("done", id, e.target.checked ? TODAY : null);
    save(); navCount(); milestones();
  });

  // ---------- subjects ----------
  function subjects() {
    const T = totals(); kpis2(T);
    let h = `<thead><tr><th>Code</th><th>Subject</th><th>Credits</th><th>Exam</th><th>Grade</th><th>Points</th><th>Status</th><th>Needs first</th><th>Leads to</th></tr></thead><tbody>`;
    for (const p of ["1-1", "1-2", "2-1", "2-2"]) {
      h += `<tr class="sep"><td colspan="9">${PART[p]}</td></tr>`;
      for (const s of D.subjects.filter((x) => `${x.semester}-${x.part}` === p)) {
        const g = S.grades[s.code] || "", st = status(s);
        h += `<tr><td class="num">${s.code}</td><td title="${esc(s.note)}">${esc(s.name)}</td><td class="num">${s.credits}</td><td class="num">${s.exam ? fmt(s.exam) : "–"}</td>
          <td><select data-g="${s.code}" aria-label="Grade for ${s.code}">${GRADES.map((x) => `<option ${x === g ? "selected" : ""} value="${x}">${x || "—"}</option>`).join("")}</select></td>
          <td class="num">${g in GP ? GP[g].toFixed(2) : "–"}</td><td><span class="st ${st.c}">${esc(st.t)}</span></td>
          <td class="num">${s.needs.join(", ") || "–"}</td><td class="num">${s.leadsTo.join(", ") || "–"}</td></tr>`;
      }
    }
    $("#subj-table").innerHTML = h + "</tbody>";
    const checks = [["Level I credits completed", T.cr, 30], ["Credits at C or above", T.pass, 20], ["Level I GPA", T.gpa == null ? 0 : +T.gpa.toFixed(2), 2]];
    $("#cert").innerHTML = checks.map(([l, v, n]) => `<li><span>${l}</span><span class="mono">${v} / ${n} <span class="st ${v >= n ? "pass" : "wait"}">${v >= n ? "met" : "not yet"}</span></span></li>`).join("");
    const left = 27 - T.used;
    $("#budget").innerHTML = `<p class="small dim">Every grade below A uses points: A- 0.6 · B+ 1.4 · B 2 · B- 2.6 · C+ 3.4 · C 4. Stay within 27 for First Class (if the degree is finished in 3 years).</p>
      <div class="bigbar"><div style="width:${Math.min(100, (100 * T.used) / 27)}%"></div></div>
      <p><b class="mono">${T.used.toFixed(1)}</b> of 27 points used · <b class="mono">${left.toFixed(1)}</b> left → room for about <b>${Math.floor(left / 4)} Cs</b> or <b>${Math.floor(left / 2)} Bs</b>.</p>`;
  }
  function kpis2(T) {
    $("#kpis2").innerHTML = [["GPA", T.gpa == null ? "–" : T.gpa.toFixed(2), klass(T.gpa)], ["Graded credits", T.cr, "out of 30 in Level I"], ["Passed credits", T.pass, "grade C or better"],
      ["Absent / to sit", D.subjects.filter((s) => S.grades[s.code] === "AB").length, "next sitting = 1st attempt"]]
      .map(([l, v, s]) => `<div class="kpi"><span class="l">${l}</span><span class="v">${esc(v)}</span><span class="s">${esc(s)}</span></div>`).join("");
  }
  document.addEventListener("input", (e) => {
    const c = e.target.dataset && e.target.dataset.g; if (!c) return;
    setK("grades", c, e.target.value || null);
    save(); subjects();
  });

  // ---------- timetable ----------
  let ttF = S.ui.ttF;
  function timetable() {
    const codes = [...new Set(TT.flatMap((e) => e.codes))].sort();
    $("#tt-filter").innerHTML = ["all", "exams", ...codes].map((c) => `<button class="chip${c === ttF ? " on" : ""}" data-tt="${c}">${c === "all" ? "All" : c === "exams" ? "Exams & deadlines" : c}</button>`).join("");
    const ev = TT.filter((e) => ttF === "all" || (ttF === "exams" ? e.kind !== "class" : e.codes.includes(ttF)));
    const byDay = {}; ev.forEach((e) => (byDay[e.date] = byDay[e.date] || []).push(e));
    let html = "", month = "";
    for (const d of Object.keys(byDay).sort()) {
      const m = new Date(d + "T00:00:00").toLocaleDateString(undefined, { month: "long", year: "numeric" });
      if (m !== month) { html += (month ? "</div>" : "") + `<div class="month"><h2>${m}</h2>`; month = m; }
      const dt = new Date(d + "T00:00:00");
      html += `<div class="day${d < TODAY ? " past" : ""}${d === TODAY ? " today" : ""}" id="d-${d}"><div class="dd"><b>${dt.getDate()}</b>${dt.toLocaleDateString(undefined, { weekday: "short" })}</div><div class="slots">` +
        byDay[d].map((e) => `<div class="slot"><span class="tm">${esc(e.slot || "")}</span><span>${esc(e.text)}${e.kind === "exam" ? examWho(e) : ""}</span>${e.kind !== "class" ? `<span class="tag ${e.kind}">${e.kind}</span>` : ""}</div>`).join("") + `</div></div>`;
    }
    $("#tt").innerHTML = html ? html + "</div>" : `<div class="card empty">Nothing to show.</div>`;
  }
  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-tt]"); if (t) { ttF = S.ui.ttF = t.dataset.tt; save(); timetable(); return; }
    const f = e.target.closest("[data-f]"); if (f) { mFilter = S.ui.mFilter = f.dataset.f; save(); milestones(); }
  });

  // ---------- guide ----------
  function guide() {
    const ok = (c) => status(D.subjects.find((s) => s.code === c) || {}).c === "pass";
    const chain = (cs) => `<div class="chain">${cs.map((c) => `<span class="n${ok(c) ? " ok" : ""}">${c}</span>`).join("<span>→</span>")}</div>`;
    const nx = D.subjects.filter((s) => s.exam && s.exam >= TODAY).sort((a, b) => a.exam.localeCompare(b.exam));
    $("#guide").innerHTML = `<div class="guide-grid">
      <div class="card"><div class="card-h"><h2>Right now</h2></div>${nx.length ? nx.map((s) => `<div class="rule"><b>${s.code} · ${esc(s.name)}</b><span class="dim small">exam ${fmt(s.exam)} · ${daysTo(s.exam)} days</span></div>`).join("") : "<p class='dim'>No exams scheduled.</p>"}
        <p class="small">Order: the nearest exam first. For each subject, close its milestone issues in this order: short notes → past papers → revision sheets → tutorials → mocks.</p></div>
      <div class="card"><div class="card-h"><h2>How to study one subject</h2></div><ol class="steps">
        <li>Read the short notes; close them and write the formulas from memory.</li><li>Do the 2024 and 2025 past papers, question by question, checking each answer.</li>
        <li>Work the revision sheet and tutorial for every lesson you got wrong.</li><li>Sit one mock paper timed (2 hours) and mark it.</li>
        <li>Write down every mistake; redo those questions the next day.</li><li>Night before: formula sheet from memory, then sleep.</li></ol></div>
      <div class="card"><div class="card-h"><h2>How the subjects connect</h2><span class="small dim">green = passed</span></div>
        ${chain(["DA1001", "DA1008"])}${chain(["DA1002", "DA1009", "DA1011", "DA1013"])}${chain(["DA1007", "DA1013"])}${chain(["DA1005", "DA1012"])}${chain(["DA1006", "DA1015"])}${chain(["DA1003", "DA1014"])}
        <p class="small dim">DA1004 and DA1010 stand mostly on their own. DA1002 and DA1009 are official prerequisites for DA1011; DA1005 for DA1012.</p></div>
      <div class="card"><div class="card-h"><h2>Rules that matter</h2><span class="small dim">Handbook 2026</span></div>
        <div class="rule"><b>Pass = C (40 marks)</b><span class="small">Every Level I subject is 2 credits; 15 subjects = 30 credits.</span></div>
        <div class="rule"><b>Absent (AB) is not a fail</b><span class="small">The next sitting counts as your first attempt, so the grade is not capped.</span></div>
        <div class="rule"><b>Re-sits after a fail count as C for your class</b><span class="small">Two attempts maximum. Highest grade is used for GPA.</span></div>
        <div class="rule"><b>Classes need 3 consecutive years</b><span class="small">First ≥ 3.70 · Second Upper ≥ 3.30 · Second Lower ≥ 3.00.</span></div>
        <div class="rule"><b>Level I Certificate</b><span class="small">30 credits, ≥ C in 20 credits, GPA ≥ 2.0.</span></div></div>
      <div class="card"><div class="card-h"><h2>In the exam</h2></div><ol class="steps">
        <li>2 hours for 100 marks: about 1.2 minutes per mark.</li><li>Always write the distribution and its numbers, e.g. X ~ Bin(12, 0.1), for method marks.</li>
        <li>Formula → numbers → answer to 4 decimal places.</li><li>DA1014: answer the exact command word (identify, explain, propose).</li></ol></div>
      <div class="card"><div class="card-h"><h2>Where your files are</h2></div>
        <div class="rule"><b>Short notes</b><span class="small mono">1st year/Semester 2/Part 2/&lt;subject&gt;/08 Short Notes</span></div>
        <div class="rule"><b>My own full lecture notes</b><span class="small mono">…/&lt;subject&gt;/10 My Lecture Notes</span></div>
        <div class="rule"><b>Past papers, mocks, tutorials, revision</b><span class="small mono">…/&lt;subject&gt;/09 Exam Practice/Questions and /Answers</span></div>
        <div class="rule"><b>DA1014 in-class scenarios</b><span class="small mono">…/09 Exam Practice/Questions (and Answers)/7 In-Class Scenarios</span></div>
        <div class="rule"><b>Which topic is in which question</b><span class="small mono">…/09 Exam Practice/0 &lt;code&gt; Coverage Map.pdf</span></div></div>
    </div>`;
  }


  // ---------- materials ----------
  const TOPN = { "Admin": "Admin & handbook", "Year 1": "Year 1 overview (roadmap, tracker, important info)", "S1-P1": "Semester 1 · Part 1", "S1-P2": "Semester 1 · Part 2", "S2-P1": "Semester 2 · Part 1", "S2-P2": "Semester 2 · Part 2" };
  const mb = (n) => n > 1e6 ? (n / 1e6).toFixed(1) + " MB" : Math.max(1, Math.round(n / 1e3)) + " KB";
  const href = (p) => p.split("/").map(encodeURIComponent).join("/");
  let matQ = S.ui.matQ;
  function materials() {
    if ($("#mat-q").value !== matQ) $("#mat-q").value = matQ;
    const q = matQ.toLowerCase().split(/\s+/).filter(Boolean);
    const list = MATS.filter((f) => q.every((w) => (f.path).toLowerCase().includes(w)));
    $("#mat-sum").textContent = `${MATS.length} files · ${mb(MATS.reduce((n, f) => n + f.size, 0))}` + (q.length ? ` · ${list.length} match` : "");
    const tops = ["S2-P2", "S2-P1", "S1-P2", "S1-P1", "Year 1", "Admin"].filter((t) => list.some((f) => f.top === t));
    $("#mat").innerHTML = tops.map((t) => {
      const inTop = list.filter((f) => f.top === t);
      const groups = [...new Set(inTop.map((f) => f.group || "(general)"))];
      return `<details class="mtop" ${q.length || t === "S2-P2" ? "open" : ""}><summary>${esc(TOPN[t] || t)}</summary>` + groups.map((g) => {
        const fs = inTop.filter((f) => (f.group || "(general)") === g);
        const secs = [...new Set(fs.map((f) => f.section))];
        return `<details class="msub" ${q.length ? "open" : ""}><summary>${esc(g)}<span>${fs.length} files · ${mb(fs.reduce((n, f) => n + f.size, 0))}</span></summary>` +
          secs.map((s) => (s ? `<div class="msec">${esc(s)}</div>` : "") + fs.filter((f) => f.section === s).map((f) =>
            `<div class="mfile"><a href="${href(f.path)}" target="_blank" rel="noopener">${esc(f.name.replace(/\.[^.]+$/, ""))}</a><span class="ext">${esc((f.name.split(".").pop() || "").toUpperCase())}</span><a class="sz" href="${href(f.path)}" download>${mb(f.size)} ↓</a></div>`).join("")).join("") + `</details>`;
      }).join("") + `</details>`;
    }).join("") || `<div class="card empty">No files match.</div>`;
  }
  document.addEventListener("input", (e) => { if (e.target.id === "mat-q") { matQ = S.ui.matQ = e.target.value; save(); materials(); } });

  // ---------- learn (sections), quiz, handbook ----------
  const QZ = window.QUIZ || { subjects: {}, questions: [] };
  const QBY = Object.fromEntries(QZ.questions.map((q) => [q.id, q]));
  const PASS = 0.8;
  const fname = (p) => p.split("/").pop().replace(/\.[^.]+$/, "");
  const fext = (p) => (p.split(".").pop() || "").toUpperCase();
  const pct = (x) => x == null ? "–" : Math.round(x * 100) + "%";
  const when = (t) => new Date(t).toLocaleString(undefined, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  // sections for every subject: from the quiz data, or (no question bank yet) one section with all its files
  function sectionsOf(code) {
    if (QZ.subjects[code]) return QZ.subjects[code].sections;
    const s = D.subjects.find((x) => x.code === code);
    const files = MATS.filter((f) => f.group.startsWith(code + " ")).map((f) => f.path);
    return [{ id: code + "-0", title: "All materials (quiz bank coming soon)", files, nq: 0 }];
  }
  const secById = (id) => { const code = id.split("-")[0]; return sectionsOf(code).find((s) => s.id === id); };
  function scopeTitle(scope) {
    if (scope === "ALL") return "All subjects (mixed)";
    if (scope === "MISTAKES") return "My mistakes";
    const s = secById(scope); return s ? `${scope.split("-")[0]} · ${s.id.endsWith("-0") ? "whole subject" : s.title}` : scope;
  }
  function best(scope) { let b = null; for (const a of S.quiz) if (a.scope === scope) { const p = a.score / a.n; if (b == null || p > b) b = p; } return b; }
  function secState(sec) {
    const ticked = sec.files.filter((f) => S.mat[f]).length, b = best(sec.id), needQuiz = sec.nq > 0;
    const quizOk = !needQuiz || (b != null && b >= PASS), filesOk = ticked === sec.files.length;
    return { ticked, total: sec.files.length, b, needQuiz, quizOk, filesOk, done: quizOk && filesOk && (sec.files.length > 0 || needQuiz) };
  }
  function syncSec(id) { const st = secState(secById(id)); if (st.done) { if (!S.sec[id]) setK("sec", id, TODAY); } else if (S.sec[id]) setK("sec", id, null); }

  function learn() {
    // subjects with a quiz bank first (soonest exam first), then the rest in course order
    const key = (s) => [QZ.subjects[s.code] ? 0 : 1, s.exam && s.exam >= TODAY ? s.exam : "9999"];
    const order = D.subjects.slice().sort((a, b) => { const x = key(a), y = key(b); return x[0] - y[0] || x[1].localeCompare(y[1]); });
    $("#learn").innerHTML = order.map((s) => {
      const secs = sectionsOf(s.code); const sts = secs.map(secState); const done = sts.filter((x) => x.done).length;
      const files = secs.reduce((n, x) => n + x.files.length, 0), ticked = sts.reduce((n, x) => n + x.ticked, 0);
      const lo = new Set(S.ui.learnOpen), open = lo.has("L-" + s.code);
      return `<details class="card lsubj" id="L-${s.code}" data-keep="L-${s.code}" ${open ? "open" : ""}><summary><span class="code">${s.code}</span><span class="nm">${esc(s.name)}</span>
        <span class="lmeta">${done}/${secs.length} sections complete · ${ticked}/${files} files</span><span class="pbar"><i style="width:${secs.length ? done / secs.length * 100 : 0}%"></i></span></summary>
        ${secs.map((sec, i) => { const st = sts[i]; return `<details class="lsec ${st.done ? "ok" : ""}" data-keep="${sec.id}" ${lo.has(sec.id) ? "open" : ""}><summary><span class="tick">${st.done ? "✓" : ""}</span><span>${esc(sec.title)}</span>
          <span class="lmeta">${st.ticked}/${st.total} files${st.needQuiz ? ` · best quiz ${pct(st.b)}` : ""}</span></summary>
          <div class="lfiles">${sec.files.map((p) => `<label class="lfile"><input type="checkbox" data-mat="${esc(p)}" data-sec="${sec.id}" ${S.mat[p] ? "checked" : ""}>
            <a href="${href(p)}" target="_blank" rel="noopener">${esc(fname(p))}</a><span class="ext">${fext(p)}</span></label>`).join("") || `<p class="dim small">No files for this section – use your own lecture notes (Whole subject).</p>`}</div>
          <div class="lfoot">${st.needQuiz ? `<button class="btn primary" data-start="${sec.id}">${sec.id.endsWith("-0") ? "Full subject quiz" : "Section quiz"} (${Math.min(sec.id.endsWith("-0") ? 30 : 10, sec.nq)} questions)</button>` : `<span class="dim small">Quiz for this subject is not added yet – ticking all files completes the section.</span>`}
            <span class="small ${st.done ? "okc" : "dim"}">${st.done ? `Complete${S.sec[sec.id] ? " · " + fmt(S.sec[sec.id]) : ""}` : `To complete: ${!st.filesOk ? `tick ${st.total - st.ticked} more file${st.total - st.ticked === 1 ? "" : "s"}` : ""}${!st.filesOk && !st.quizOk ? " and " : ""}${!st.quizOk ? `score ${PASS * 100}%+ on the quiz` : ""}`}</span></div>
          </details>`; }).join("")}</details>`;
    }).join("");
  }
  document.addEventListener("change", (e) => {
    const m = e.target.dataset && e.target.dataset.mat;
    if (m) { setK("mat", m, e.target.checked ? TODAY : null); syncSec(e.target.dataset.sec); save(); const y = window.scrollY; learn(); window.scrollTo(0, y); }
  });

  // ----- quiz -----
  let run = null, shown = null, onlyWrong = false;            // run = quiz on screen; S.run = saved unfinished quiz
  const answered = (r) => r ? r.items.filter((x) => x.c >= 0).length : 0;
  const dur = (sec) => sec == null ? "–" : sec >= 3600 ? "> 1 h" : `${Math.floor(sec / 60)}:${String(sec % 60).padStart(2, "0")}`;
  function pool(scope) {
    if (scope === "ALL") return QZ.questions;
    if (scope === "MISTAKES") {
      const last = {}; for (const a of S.quiz) for (const it of a.items) last[it.q] = it.c === QBY[it.q]?.a;
      return QZ.questions.filter((q) => last[q.id] === false);
    }
    if (scope.endsWith("-0")) return QZ.questions.filter((q) => q.s.startsWith(scope.split("-")[0] + "-"));
    return QZ.questions.filter((q) => q.s === scope);
  }
  function startQuiz(scope, n) {
    const P = pool(scope); if (!P.length) { alert(scope === "MISTAKES" ? "No mistakes to practise – well done!" : "No questions here yet."); return; }
    if (S.run && answered(S.run) && !confirm(`Start a new quiz? Your unfinished quiz (${answered(S.run)}/${S.run.items.length} answered) will be discarded.`)) return;
    const groups = {}; for (const q of P) (groups[q.g] = groups[q.g] || []).push(q);
    const pick = shuffle(Object.values(groups)).slice(0, n).map((g) => g[Math.floor(Math.random() * g.length)]);
    run = { scope, t0: Date.now(), items: pick.map((q) => ({ q: q.id, ord: q.k ? q.o.map((_, i) => i) : shuffle(q.o.map((_, i) => i)), c: -1 })) };
    setRun(run); save(); shown = null; location.hash = "#quiz"; quiz(); window.scrollTo(0, 0);
  }
  function qBlock(it, i, review) {
    const q = QBY[it.q]; if (!q) return "";
    const right = it.c === q.a;
    return `<div class="qq ${review ? (right ? "r" : "w") : ""}" data-q="${it.q}"><div class="qh"><span class="qn">${i + 1}</span><span>${q.q}</span>${review ? `<span class="qmark">${right ? "✓" : "✗"}</span>` : ""}</div>
      <div class="opts">${it.ord.map((oi) => { const cls = review ? (oi === q.a ? "good" : oi === it.c ? "bad" : "") : "";
        return `<label class="opt ${cls}"><input type="radio" name="q${i}" value="${oi}" ${it.c === oi ? "checked" : ""} ${review ? "disabled" : ""}><span>${q.o[oi]}</span>${review && oi === q.a ? `<em>correct</em>` : review && oi === it.c ? `<em>your answer</em>` : ""}</label>`; }).join("")}</div>
      ${review ? `<div class="expl">${it.c < 0 ? "<b>Not answered.</b> " : ""}<b>Why:</b> ${q.e || "–"}<span class="dim small"> · ${esc(scopeTitle(q.s))}</span></div>` : ""}</div>`;
  }
  function quiz() {
    const subjOpts = Object.keys(QZ.subjects).map((c) => `<option value="${c}">${c} · ${esc((D.subjects.find((s) => s.code === c) || {}).name || "")}</option>`).join("");
    $("#q-setup").innerHTML = `<div class="card"><div class="card-h"><h2>Start a quiz</h2><span class="small dim">${QZ.questions.length} questions in the bank · pass mark ${PASS * 100}%</span></div>
      <div class="qform"><label>Subject<select id="qs-sub"><option value="ALL">All subjects (mixed)</option>${subjOpts}</select></label>
      <label>Section<select id="qs-sec"></select></label>
      <label>Questions<select id="qs-n"><option>10</option><option selected>20</option><option>30</option><option>50</option></select></label>
      <button class="btn primary" id="qs-go">Start</button><button class="btn" data-start="MISTAKES">Practise my mistakes</button></div>
      ${!run && S.run ? `<div class="resume"><span>Unfinished quiz: <b>${esc(scopeTitle(S.run.scope))}</b> · ${answered(S.run)}/${S.run.items.length} answered</span><button class="btn primary sm" id="q-resume">Resume</button><button class="btn sm" id="q-discard">Discard</button></div>` : ""}</div>`;
    if ($("#q-resume")) { $("#q-resume").onclick = () => { run = S.run; shown = null; quiz(); }; $("#q-discard").onclick = () => { if (confirm("Discard the unfinished quiz?")) { setRun(null); save(); quiz(); } }; }
    const fillSec = () => { const c = $("#qs-sub").value; $("#qs-sec").innerHTML = c === "ALL" ? `<option value="ALL">All</option>` :
      QZ.subjects[c].sections.map((s) => `<option value="${s.id}">${s.id.endsWith("-0") ? "Whole subject" : esc(s.title)} (${s.nq})</option>`).join(""); };
    if ([...$("#qs-sub").options].some((o) => o.value === S.ui.qsub)) $("#qs-sub").value = S.ui.qsub;
    fillSec();
    if ([...$("#qs-sec").options].some((o) => o.value === S.ui.qsec)) $("#qs-sec").value = S.ui.qsec;
    $("#qs-n").value = String(S.ui.qn);
    const keep = () => { S.ui.qsub = $("#qs-sub").value; S.ui.qsec = $("#qs-sec").value; S.ui.qn = +$("#qs-n").value; save(); };
    $("#qs-sub").onchange = () => { fillSec(); keep(); }; $("#qs-sec").onchange = keep; $("#qs-n").onchange = keep;
    $("#qs-go").onclick = () => { keep(); startQuiz($("#qs-sec").value, +$("#qs-n").value); };

    const box = $("#q-run");
    if (run) {
      box.innerHTML = `<div class="card"><div class="card-h"><h2>${esc(scopeTitle(run.scope))}</h2><span class="small dim">${run.items.length} questions · choose one answer each</span></div>
        <form id="qform">${run.items.map((it, i) => qBlock(it, i, false)).join("")}
        <div class="qbar"><div class="qprog"><i id="q-fill"></i></div><span class="small" id="q-left"></span><button class="btn primary" type="submit">Submit answers</button><button class="btn" type="button" id="q-cancel">Cancel</button></div></form></div>`;
      const left = () => { const a = answered(run), n = run.items.length; $("#q-left").textContent = `${a}/${n} answered · saved`; $("#q-fill").style.width = (100 * a / n) + "%"; };
      $("#qform").addEventListener("change", (e) => { const i = +e.target.name.slice(1); run.items[i].c = +e.target.value; setRun(run); save(); left(); }); left();
      $("#q-cancel").onclick = () => { if (answered(run) && !confirm("Cancel this quiz? Your answers so far will be discarded.")) return; run = null; setRun(null); save(); quiz(); };
      $("#qform").onsubmit = (e) => {
        e.preventDefault(); const un = run.items.filter((x) => x.c < 0).length;
        if (un && !confirm(`${un} question${un > 1 ? "s are" : " is"} unanswered and will be marked wrong. Submit anyway?`)) return;
        const score = run.items.filter((it) => it.c === QBY[it.q].a).length;
        const a = { id: Date.now(), scope: run.scope, n: run.items.length, score, items: run.items, secs: run.t0 ? Math.round((Date.now() - run.t0) / 1000) : null, from: run.t0 }; S.quiz.push(a);
        if (/^DA\d{4}-\d+$/.test(run.scope)) syncSec(run.scope); run = null; setRun(null); save(); shown = a.id; onlyWrong = false; quiz(); window.scrollTo(0, 0);
      };
    } else if (shown) {
      const a = S.quiz.find((x) => x.id === shown);
      if (a) {
        const p = a.score / a.n, secQuiz = /^DA\d{4}-\d+$/.test(a.scope);
        const items = a.items.map((it, i) => [it, i]).filter(([it]) => !onlyWrong || it.c !== QBY[it.q]?.a);
        box.innerHTML = `<div class="card"><div class="card-h"><h2>Result · ${esc(scopeTitle(a.scope))}</h2><span class="small dim">${when(a.id)} · time ${dur(a.secs)}</span></div>
          <div class="qres ${p >= PASS ? "pass" : "fail"}"><b>${a.score}/${a.n}</b><span>${pct(p)}</span><em>${p >= PASS ? "Passed" : `Below ${PASS * 100}%`}${secQuiz ? (S.sec[a.scope] ? " · section complete ✓" : p >= PASS ? " · tick all the section's files to complete it" : " · section not complete yet") : ""}</em></div>
          <div class="lfoot"><button class="btn primary" data-start="${a.scope}" data-n="${a.n}">Try again (new questions)</button><button class="btn" id="q-wrong">${onlyWrong ? "Show all questions" : "Show only wrong answers"}</button>${secQuiz ? `<a class="btn" href="#learn">Back to sections</a>` : ""}</div>
          ${items.map(([it, i]) => qBlock(it, i, true)).join("") || `<p class="dim">No wrong answers. 🎉</p>`}</div>`;
        $("#q-wrong").onclick = () => { onlyWrong = !onlyWrong; quiz(); };
      }
    } else box.innerHTML = "";

    // leaderboard + history
    const ranked = S.quiz.slice().sort((x, y) => y.score / y.n - x.score / x.n || y.n - x.n || x.id - y.id);
    const per = {}; for (const a of S.quiz) { const k = a.scope.split("-")[0]; (per[k] = per[k] || []).push(a.score / a.n); }
    $("#q-board").innerHTML = `<div class="card"><div class="card-h"><h2>Leaderboard</h2><span class="small dim">${S.quiz.length} attempt${S.quiz.length === 1 ? "" : "s"} · best first</span></div>
      ${Object.keys(per).length ? `<div class="chips qchips">${Object.entries(per).map(([k, v]) => `<span class="chip">${esc(k === "ALL" ? "Mixed" : k === "MISTAKES" ? "Mistakes" : k)} · best ${pct(Math.max(...v))} · avg ${pct(v.reduce((x, y) => x + y, 0) / v.length)} · ${v.length}×</span>`).join("")}</div>` : ""}
      ${ranked.length ? `<div class="scroll"><table class="lb"><thead><tr><th>#</th><th>Quiz</th><th>Score</th><th>%</th><th>Time</th><th>When</th><th></th></tr></thead><tbody>${ranked.map((a, i) =>
        `<tr class="${a.score / a.n >= PASS ? "pass" : ""}"><td class="mono">${i + 1}</td><td>${esc(scopeTitle(a.scope))}</td><td class="mono">${a.score}/${a.n}</td><td class="mono">${pct(a.score / a.n)}</td><td class="mono small">${dur(a.secs)}</td><td class="small">${when(a.id)}</td><td><button class="btn sm" data-review="${a.id}">Review</button></td></tr>`).join("")}</tbody></table></div>` : `<p class="dim">No attempts yet – start a quiz above. Every attempt is saved here.</p>`}</div>`;
  }
  document.addEventListener("click", (e) => {
    const st = e.target.closest("[data-start]"); if (st) { e.preventDefault(); const sc = st.dataset.start; startQuiz(sc, +(st.dataset.n || (sc.endsWith("-0") ? 30 : sc === "MISTAKES" ? 20 : 10))); return; }
    const rv = e.target.closest("[data-review]"); if (rv) { run = null; shown = +rv.dataset.review; onlyWrong = false; quiz(); window.scrollTo(0, 0); }
  });

  function handbook() {
    const hb = MATS.find((f) => /handbook/i.test(f.name)), or = MATS.find((f) => /orientation/i.test(f.name));
    $("#hb-links").innerHTML = hb ? `<a class="btn primary" href="${href(hb.path)}" target="_blank" rel="noopener">Open full screen</a><a class="btn" href="${href(hb.path)}" download>Download (${mb(hb.size)})</a>${or ? `<a class="btn" href="${href(or.path)}" target="_blank" rel="noopener">Orientation programme</a>` : ""}` : "";
    const fr = $("#hb-frame"); if (hb && !fr.src) fr.src = href(hb.path);
  }

  // ---------- shell ----------
  function navCount() { const T = totals(); $("#nav-open").textContent = T.tasks - T.done; }
  const VIEWS = { overview, milestones, subjects, timetable, guide, materials, learn, quiz, handbook };
  function route() {
    const v = (location.hash || "#overview").slice(1); const name = v in VIEWS ? v : "overview";
    for (const k in VIEWS) $("#v-" + k).hidden = k !== name;
    document.querySelectorAll(".tabs a").forEach((a) => { if (a.dataset.v === name) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    VIEWS[name]();
    const cur = document.querySelector('.tabs a[aria-current="page"]'); if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: "nearest", inline: "center" });
    if (name === "timetable") { const f = [...document.querySelectorAll(".day")].find((d) => d.id.slice(2) >= TODAY); if (f) f.scrollIntoView({ block: "center" }); }
  }
  function applyTheme() { if (S.theme) document.documentElement.setAttribute("data-theme", S.theme); else document.documentElement.removeAttribute("data-theme"); }
  $("#theme").addEventListener("click", () => {
    const dark = S.theme ? S.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    S.theme = dark ? "light" : "dark"; save(); applyTheme(); if (!$("#v-overview").hidden) graph();
  });
  $("#export").addEventListener("click", () => {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: "application/json" }));
    a.download = `ada-monitor-backup-${TODAY}.json`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    S.lastBackup = Date.now(); save();
  });
  $("#import").addEventListener("change", (e) => {
    const f = e.target.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => { try { const x = JSON.parse(r.result); if (!x || typeof x !== "object" || !x.done) throw 0;
        mergeInto(S, x); if (x.theme && !S.theme) S.theme = x.theme;
        save(); applyTheme(); navCount(); route();
        notice(`Restored: ${Object.keys(x.done || {}).length} milestone ticks, ${Object.keys(x.mat || {}).length} file ticks, ${(x.quiz || []).length} quiz attempts.`, "ok");
      } catch (err) { alert("That file is not a valid backup."); } e.target.value = ""; };
    r.readAsText(f);
  });
  window.addEventListener("hashchange", route);

  // ---------- merging two copies of the progress (Restore + cross-device sync) ----------
  // grades/done/mat/sec: every key has a time stamp in ts – the newer change wins (un-ticks too).
  // Equal stamps (older data without stamps): keep the item if either side has it. Quiz attempts are unioned.
  function mergeInto(a, b) {
    a.ts = a.ts || {}; const bts = b.ts || {};
    for (const m of MAPS) {
      a[m] = a[m] || {}; const bm = b[m] || {};
      const keys = new Set([...Object.keys(a[m]), ...Object.keys(bm)]);
      for (const k in a.ts) if (k.startsWith(m + "|")) keys.add(k.slice(m.length + 1));
      for (const k in bts) if (k.startsWith(m + "|")) keys.add(k.slice(m.length + 1));
      for (const k of keys) {
        const tk = m + "|" + k, ta = a.ts[tk] || 0, tb = bts[tk] || 0;
        if (tb > ta) { if (k in bm) a[m][k] = bm[k]; else delete a[m][k]; a.ts[tk] = tb; }
        else if (tb === ta && !(k in a[m]) && (k in bm)) a[m][k] = bm[k];
      }
    }
    const have = new Map((a.quiz || []).map((q) => [q.id, q]));
    for (const q of b.quiz || []) if (!have.has(q.id)) have.set(q.id, q);
    a.quiz = [...have.values()].sort((x, y) => x.id - y.id);
    if ((b.runU || 0) > (a.runU || 0)) { a.run = b.run || null; a.runU = b.runU; }
    if (a.run && a.quiz.some((q) => q.from && q.from === a.run.t0)) a.run = null;   // finished on another device
    return a;
  }
  const syncPart = (x) => ({ v: 3, grades: x.grades, done: x.done, mat: x.mat, sec: x.sec, ts: x.ts, quiz: x.quiz, run: x.run, runU: x.runU });
  window.ADA_MERGE = mergeInto;   // exposed for testing

  // ---------- cross-device sync through a PRIVATE GitHub repository ----------
  // The access key is stored only on this device, is sent only to api.github.com, and is NOT put in Backup files.
  const SKEY = "ada-monitor-sync";
  let SY = {}; try { SY = JSON.parse(localStorage.getItem(SKEY) || "{}") || {}; } catch (e) { SY = {}; }
  const syncOn = () => !!(SY.owner && SY.repo && SY.token);
  const syncState = { busy: false, last: SY.last || null, err: "", dirty: false, timer: null, sha: null, lastBody: null };
  const b64e = (str) => { const by = new TextEncoder().encode(str); let bin = ""; for (let i = 0; i < by.length; i += 0x8000) bin += String.fromCharCode.apply(null, by.subarray(i, i + 0x8000)); return btoa(bin); };
  const b64d = (b) => new TextDecoder().decode(Uint8Array.from(atob(b.replace(/\s/g, "")), (c) => c.charCodeAt(0)));
  function gh(method, body) {
    const url = `https://api.github.com/repos/${encodeURIComponent(SY.owner)}/${encodeURIComponent(SY.repo)}/contents/progress.json`;
    return fetch(url + (method === "GET" ? `?t=${Date.now()}` : ""), { method, cache: "no-store",
      headers: Object.assign({ Authorization: "Bearer " + SY.token, Accept: "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" }, body ? { "Content-Type": "application/json" } : {}),
      body: body ? JSON.stringify(body) : undefined });
  }
  const ghErr = (st) => st === 401 ? "the access key was rejected (expired or mistyped)" :
    st === 403 || st === 404 ? "the key cannot use this repository – check the owner/repository names and that the key has Contents: Read and write" : `GitHub error ${st}`;
  async function pull() {                     // fetch the shared copy and merge it into this device; true if anything changed here
    const r = await gh("GET");
    if (r.status === 404) {                   // file not created yet – but make sure the repository itself is reachable
      const rr = await fetch(`https://api.github.com/repos/${encodeURIComponent(SY.owner)}/${encodeURIComponent(SY.repo)}`, { cache: "no-store", headers: { Authorization: "Bearer " + SY.token, Accept: "application/vnd.github+json" } });
      if (!rr.ok) throw new Error(ghErr(rr.status));
      syncState.sha = null; syncState.lastBody = null; return false;
    }
    if (!r.ok) throw new Error(ghErr(r.status));
    const j = await r.json(); syncState.sha = j.sha;
    const remote = JSON.parse(b64d(j.content || "") || "{}");
    const before = JSON.stringify(syncPart(S));
    mergeInto(S, remote);
    syncState.lastBody = JSON.stringify(syncPart(remote));
    return JSON.stringify(syncPart(S)) !== before;
  }
  async function push() {                     // write this device's merged copy (only if different)
    const body = JSON.stringify(syncPart(S));
    if (body === syncState.lastBody) return;
    const r = await gh("PUT", Object.assign({ message: `progress ${new Date().toISOString()}`, content: b64e(body) }, syncState.sha ? { sha: syncState.sha } : {}));
    if (r.status === 409 || r.status === 422) throw Object.assign(new Error("conflict"), { conflict: true });
    if (!r.ok) throw new Error(ghErr(r.status));
    const j = await r.json(); syncState.sha = j.content && j.content.sha; syncState.lastBody = body;
  }
  async function syncNow(reason) {
    if (!syncOn()) return;
    if (syncState.busy) { syncState.dirty = true; return; }
    if (!navigator.onLine) { syncState.err = "offline – changes are kept and will sync when you are back online"; syncBadge(); return; }
    syncState.busy = true; syncState.err = ""; syncBadge();
    try {
      for (let attempt = 0; attempt < 3; attempt++) {
        const changed = await pull();
        if (changed) { localWrite(); refreshView(); }
        try { await push(); break; } catch (e) { if (!e.conflict || attempt === 2) throw e; }   // another device wrote first → pull, merge, retry
      }
      syncState.last = SY.last = Date.now(); localStorage.setItem(SKEY, JSON.stringify(SY));
    } catch (e) { syncState.err = (e && e.message) || "could not reach GitHub"; }
    syncState.busy = false; syncBadge();
    if (syncState.dirty) { syncState.dirty = false; schedulePush(); }
  }
  function schedulePush() { if (!syncOn()) return; clearTimeout(syncState.timer); syncState.timer = setTimeout(() => syncNow("change"), 2500); }
  function localWrite() { try { S.saved = Date.now(); localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function refreshView() {
    if (run && !S.run) { run = null; notice("Your unfinished quiz was finished or discarded on another device.", "ok"); }
    else if (run && S.run && S.run.t0 === run.t0) run = S.run;
    const typing = document.activeElement && /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName);
    if (!typing) { const y = window.scrollY; navCount(); route(); window.scrollTo(0, y); }
    showSaved();
  }
  function syncBadge() {
    const b = $("#sync-btn"); if (!b) return;
    let cls = "off", txt = "Sync";
    if (syncOn()) { if (syncState.busy) { cls = "busy"; txt = "Syncing…"; } else if (syncState.err) { cls = "err"; txt = "Sync ⚠"; } else { cls = "ok"; txt = "Synced"; } }
    b.className = "btn ghost sync " + cls; b.textContent = txt;
    b.title = !syncOn() ? "Set up sync so every device shows the same progress" : syncState.err ? "Sync problem: " + syncState.err : syncState.last ? "Last synced " + new Date(syncState.last).toLocaleString() : "Sync is on";
    const st = $("#sync-status");
    if (st) st.innerHTML = !syncOn() ? "Sync is <b>off</b> – progress is only on this device." :
      syncState.err ? `<b class="warn">Problem:</b> ${esc(syncState.err)}` : `Sync is <b>on</b> · ${esc(SY.owner)}/${esc(SY.repo)}${syncState.last ? " · last synced " + new Date(syncState.last).toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit" }) : ""}.`;
  }
  function syncDialog() {
    $("#sy-owner").value = SY.owner || ""; $("#sy-repo").value = SY.repo || "ADA-progress"; $("#sy-token").value = SY.token ? "••••••••" : "";
    $("#sy-off").hidden = $("#sy-now").hidden = !syncOn(); $("#sy-msg").textContent = ""; syncBadge();
    const d = $("#sync-dlg"); if (d.showModal) d.showModal(); else d.setAttribute("open", "");
  }
  async function syncConnect() {
    const owner = $("#sy-owner").value.trim().replace(/^@/, ""), repo = $("#sy-repo").value.trim(), tokIn = $("#sy-token").value.trim();
    const token = tokIn === "••••••••" ? SY.token : tokIn;
    if (!owner || !repo || !token) { $("#sy-msg").textContent = "Fill in all three boxes."; return; }
    const prev = SY; SY = { owner, repo, token }; syncState.sha = null; syncState.lastBody = null;
    $("#sy-msg").textContent = "Connecting…";
    await syncNow("connect");
    if (syncState.err) { $("#sy-msg").innerHTML = `<b class="warn">Could not connect:</b> ${esc(syncState.err)}`; SY = prev; syncState.err = ""; syncBadge(); return; }
    localStorage.setItem(SKEY, JSON.stringify(SY));
    $("#sy-msg").innerHTML = `<b class="okc">Connected.</b> This device now shares its progress with every device connected to ${esc(owner)}/${esc(repo)}.`;
    $("#sy-off").hidden = $("#sy-now").hidden = false; syncBadge();
  }
  function syncDisconnect() {
    if (!confirm("Turn sync off on this device? Your progress stays here and on GitHub.")) return;
    SY = {}; localStorage.removeItem(SKEY); syncState.sha = null; syncState.lastBody = null; syncState.err = ""; syncBadge();
    $("#sy-off").hidden = $("#sy-now").hidden = true; $("#sy-msg").textContent = "Sync turned off on this device.";
  }
  document.addEventListener("click", (e) => {
    if (e.target.closest("#sync-btn")) { syncDialog(); return; }
    if (e.target.closest("#sy-connect")) { syncConnect(); return; }
    if (e.target.closest("#sy-off")) { syncDisconnect(); return; }
    if (e.target.closest("#sy-now")) { syncNow("manual").then(() => { $("#sy-msg").innerHTML = syncState.err ? `<b class="warn">${esc(syncState.err)}</b>` : "Synced just now."; }); return; }
    if (e.target.closest("#sy-close")) { const d = $("#sync-dlg"); d.close ? d.close() : d.removeAttribute("open"); }
  });
  // when to sync: on open, whenever the app comes back on screen, when back online, every minute while visible, 2.5 s after any change
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") syncNow("visible"); });
  window.addEventListener("online", () => syncNow("online"));
  setInterval(() => { if (document.visibilityState === "visible") syncNow("interval"); }, 60000);

  // ---------- saving status, backup reminder, notices ----------
  function notice(html, kind) {
    const n = $("#notice"); if (!html) { n.hidden = true; return; }
    n.className = "notice " + (kind || ""); n.innerHTML = `<span>${html}</span><button class="icon-btn" aria-label="Dismiss" data-dismiss>×</button>`; n.hidden = false;
  }
  document.addEventListener("click", (e) => { if (e.target.closest("[data-dismiss]")) notice(""); });
  function showSaved() {
    const el = $("#saved"); if (!el) return;
    if (!saveOk) {
      el.innerHTML = `<b class="warn">Not saving</b> – this browser blocked storage (private window or storage full).`;
      notice(`Your progress is <b>not being saved</b> in this browser (private/incognito window or full storage). Use a normal window, and press <b>Backup</b> now to keep what you have.`, "bad");
      return;
    }
    el.textContent = S.saved ? `Saved on this device · ${new Date(S.saved).toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit" })}.` : "Progress is saved on this device.";
    const has = Object.keys(S.done).length + Object.keys(S.mat).length + S.quiz.length;
    const age = S.lastBackup ? Math.floor((Date.now() - S.lastBackup) / 864e5) : null;
    const bi = $("#backup-info");
    bi.innerHTML = has ? (S.lastBackup ? `Last backup: ${fmt(iso(new Date(S.lastBackup)))}${age >= 7 ? ` <b class="warn">(${age} days ago – press Backup)</b>` : ""}.` : `<b class="warn">No backup yet – press Backup to keep a copy.</b>`) : "";
  }
  // another tab changed the data → reload it so tabs never overwrite each other
  window.addEventListener("storage", (e) => {
    if (e.key !== KEY) return;
    S = loadState(); mFilter = S.ui.mFilter; ttF = S.ui.ttF; matQ = S.ui.matQ; openM.clear(); S.ui.openM.forEach((c) => openM.add(c));
    if (run && !S.run) run = null; else if (run && S.run) run = S.run;
    applyTheme(); navCount(); route(); showSaved();
  });
  // works offline and installs as an app when served over https (e.g. GitHub Pages)
  if ("serviceWorker" in navigator && /^https?:$/.test(location.protocol)) navigator.serviceWorker.register("sw.js").catch(() => {});

  applyTheme(); navCount(); route(); showSaved(); syncBadge(); syncNow("open");
  if (S.run && answered(S.run)) notice(`You have an unfinished quiz (${answered(S.run)}/${S.run.items.length} answered). <a href="#quiz">Resume it in the Quiz tab →</a>`);
  try { localStorage.setItem(KEY + "-probe", "1"); localStorage.removeItem(KEY + "-probe"); } catch (e) { saveOk = false; showSaved(); }
})();
