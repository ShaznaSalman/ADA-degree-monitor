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
  let S = { grades: {}, done: {}, theme: null };
  try { S = Object.assign(S, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { /* private mode: run without saving */ }
  if (P && P.grades) for (const k in P.grades) if (!(k in S.grades)) S.grades[k] = P.grades[k];
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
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
    graph(); heat(); upcoming(); nextdo();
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
    for (const k in S.done) counts[S.done[k]] = (counts[S.done[k]] || 0) + 1;
    const start = new Date(year, 0, 1); start.setDate(start.getDate() - start.getDay());
    const end = new Date(year, 11, 31);
    let cells = "", months = "", lastM = -1, col = 0, total = 0;
    for (let d = new Date(start); d <= end; d.setDate(d.getDate() + 1)) {
      const k = iso(d), n = counts[k] || 0, inYear = d.getFullYear() === year;
      if (d.getDay() === 0) { const m = d.getMonth(); months += `<span style="width:16px">${m !== lastM && inYear ? d.toLocaleDateString(undefined, { month: "short" }) : ""}</span>`; if (inYear) lastM = m; col++; }
      total += inYear ? n : 0;
      const l = n === 0 ? 0 : n === 1 ? 1 : n <= 3 ? 2 : n <= 6 ? 3 : 4;
      cells += `<i data-l="${inYear ? l : 0}" class="${k === TODAY ? "today" : ""}" title="${k}: ${n} task${n === 1 ? "" : "s"} closed" style="${inYear ? "" : "visibility:hidden"}"></i>`;
    }
    $("#heat-title").textContent = `${total} tasks closed in ${year}`;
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
  let mFilter = "open"; const openM = new Set();
  function milestones() {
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
  document.addEventListener("toggle", (e) => { const el = e.target; if (el.classList && el.classList.contains("ms")) el.open ? openM.add(el.dataset.code) : openM.delete(el.dataset.code); }, true);
  document.addEventListener("change", (e) => {
    const id = e.target.dataset && e.target.dataset.id;
    if (!id) return;
    if (e.target.checked) S.done[id] = TODAY; else delete S.done[id];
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
    if (e.target.value) S.grades[c] = e.target.value; else delete S.grades[c];
    save(); subjects();
  });

  // ---------- timetable ----------
  let ttF = "all";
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
    const t = e.target.closest("[data-tt]"); if (t) { ttF = t.dataset.tt; timetable(); return; }
    const f = e.target.closest("[data-f]"); if (f) { mFilter = f.dataset.f; document.querySelectorAll(".seg button").forEach((b) => b.classList.toggle("on", b === f)); milestones(); }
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
  let matQ = "";
  function materials() {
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
  document.addEventListener("input", (e) => { if (e.target.id === "mat-q") { matQ = e.target.value; materials(); } });

  // ---------- shell ----------
  function navCount() { const T = totals(); $("#nav-open").textContent = T.tasks - T.done; }
  const VIEWS = { overview, milestones, subjects, timetable, guide, materials };
  function route() {
    const v = (location.hash || "#overview").slice(1); const name = v in VIEWS ? v : "overview";
    for (const k in VIEWS) $("#v-" + k).hidden = k !== name;
    document.querySelectorAll(".tabs a").forEach((a) => { if (a.dataset.v === name) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    VIEWS[name]();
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
  });
  $("#import").addEventListener("change", (e) => {
    const f = e.target.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => { try { const x = JSON.parse(r.result); S.grades = Object.assign(S.grades, x.grades || {}); S.done = Object.assign(S.done, x.done || {}); save(); navCount(); route(); } catch (err) { alert("That file is not a valid backup."); } };
    r.readAsText(f);
  });
  window.addEventListener("hashchange", route);
  applyTheme(); navCount(); route();
})();
