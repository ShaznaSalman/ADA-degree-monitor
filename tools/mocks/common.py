"""Shared rendering for the re-sit mock papers (DA1002, DA1004, DA1005).

A paper is a dict:
  code, title, no (int), style (one-line description), hours, instructions (list of str),
  questions: [ {title, marks, intro (html), parts: [ {label, text, marks, lines, ans, mcq} ]} ]
Questions PDF: question text + ruled answer lines (9 mm). Answers PDF: same text + worked answers.
Printed to A4 with Edge headless (fresh profile per print).
"""
import html, os, re, pathlib, shutil, subprocess, tempfile, time, random

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ROOT = pathlib.Path(r"d:\Degrees\Colombo uni - Data analatyics")
APP = ROOT / "ADA-degree-monitor"

CSS = """
@page { size: A4; margin: 13mm 13mm 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.3pt; color: #000; margin: 0; line-height: 1.38; }
.hdr { border-bottom: 1.4px solid #000; padding-bottom: 3px; margin-bottom: 6px; font-size: 9.6pt; }
.hdr b { font-size: 10.3pt; }
.inst { border: 1px solid #000; padding: 5px 9px; margin: 6px 0 10px; font-size: 9.4pt; }
.inst ul { margin: 2px 0 0 16px; padding: 0; }
.idx { text-align: right; font-size: 9.4pt; margin: 2px 0 6px; }
.qh { display: flex; justify-content: space-between; font-weight: 700; font-size: 11pt;
      border-bottom: 1px solid #000; margin: 12px 0 5px; break-after: avoid; }
.intro { margin: 4px 0 6px; break-after: avoid; break-inside: avoid; }
.part { break-inside: avoid; margin: 0 0 8px; }
.pt { display: grid; grid-template-columns: 42px 1fr auto; gap: 6px; }
.pt .lab { font-weight: 700; }
.pt .mk { font-size: 8.8pt; white-space: nowrap; }
.ln { height: 9mm; border-bottom: 0.7px solid #888; margin-left: 48px; }
.opts { margin: 2px 0 0 48px; display: grid; grid-template-columns: 1fr; gap: 0; }
.opts div { padding: 0 0 0 4px; }
.opts.two { grid-template-columns: 1fr 1fr; }
.ans { margin: 3px 0 0 48px; border: 1px solid #000; border-left: 4px solid #000; padding: 4px 8px; background: #f2f2f2; }
.ans p { margin: 2px 0; }
table.t { break-inside: avoid; border-collapse: collapse; margin: 4px 0 6px; font-size: 9.4pt; }
table.t td, table.t th { border: 1px solid #000; padding: 1.5px 6px; text-align: left; }
table.t th { background: #e6e6e6; }
.case { break-inside: avoid; border: 1px solid #000; padding: 6px 9px; margin: 4px 0 8px; text-align: justify; }
.end { text-align: center; margin-top: 12px; font-size: 9pt; }
code, .f { font-family: Consolas, 'Courier New', monospace; font-size: 9.6pt; }
"""

esc = html.escape
LET = "abcde"


def _part(p, answers):
    mk = f"[{p['marks']} mark{'s' if p['marks'] != 1 else ''}]" if p.get("marks") else ""
    out = [f"<div class='part'><div class='pt'><span class='lab'>{p.get('label','')}</span>"
           f"<span>{p['text']}</span><span class='mk'>{mk}</span></div>"]
    if p.get("mcq"):
        short = max(len(re.sub("<[^>]+>", "", o)) for o in p["mcq"]) < 42
        out.append(f"<div class='opts{' two' if short else ''}'>" + "".join(f"<div>({LET[i]}) {o}</div>" for i, o in enumerate(p["mcq"])) + "</div>")
    if answers:
        out.append(f"<div class='ans'>{p['ans']}</div>")
    elif not p.get("mcq"):
        out.append("".join("<div class='ln'></div>" for _ in range(p.get("lines", 4))))
    out.append("</div>")
    return "".join(out)


def render(paper, answers):
    kind = "ANSWERS" if answers else "QUESTIONS"
    h = [f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>",
         f"<div class='hdr'><b>{paper['code']} – {paper['title']}</b> · MOCK PAPER {paper['no']:02d} – {kind} "
         f"(practice, not an official paper) · {paper['style']} · {paper['hours']}</div>"]
    if not answers:
        h.append("<div class='idx'>Index No: ………………………</div>")
        h.append("<div class='inst'><b>Instructions</b><ul>" + "".join(f"<li>{i}</li>" for i in paper["instructions"]) + "</ul></div>")
    for q in paper["questions"]:
        h.append(f"<div class='qh'><span>{q['title']}</span><span>({q['marks']} marks)</span></div>")
        if q.get("intro"):
            h.append(f"<div class='intro'>{q['intro']}</div>")
        h.extend(_part(p, answers) for p in q["parts"])
    h.append("<div class='end'>*************** End of the paper ***************</div></body></html>")
    return "".join(h)


def check_marks(paper, total=100):
    s = 0
    for q in paper["questions"]:
        qs = sum(p.get("marks") or 0 for p in q["parts"])
        assert qs == q["marks"], (paper["code"], paper["no"], q["title"], qs, q["marks"])
        s += qs
    assert s == total, (paper["code"], paper["no"], s)


def print_pdf(html_text, out):
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="mockpr_"))
    src = tmp / "p.html"
    src.write_text(html_text, encoding="utf-8")
    if out.exists():
        out.unlink()
    prof = tmp / "prof"
    for attempt in range(3):
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={prof}", "--no-pdf-header-footer",
                        "--no-first-run", f"--print-to-pdf={out}", src.as_uri()],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        for _ in range(40):
            if out.exists() and out.stat().st_size > 1000:
                break
            time.sleep(0.25)
        if out.exists() and out.stat().st_size > 1000:
            break
    shutil.rmtree(tmp, ignore_errors=True)
    if not out.exists():
        raise RuntimeError(f"print failed: {out}")


def shuffle_mcq(q, rng):
    """Bank question {q,o,a,e} -> (options, correct index). Keeps order if an option refers to others."""
    opts = list(q["o"])
    if any(k in o.lower() for o in opts for k in ("above", "both", "all of", "none of")):
        return opts, q["a"]
    idx = list(range(len(opts)))
    rng.shuffle(idx)
    return [opts[i] for i in idx], idx.index(q["a"])


def load_bank(code):
    import json, re
    s = (APP / "data" / "quiz.js").read_text(encoding="utf-8")
    j = json.loads(s[s.index("{"): s.rindex("}") + 1])
    return [q for q in j["questions"] if q["s"].startswith(code + "-")]


def mcq_parts(bank, picks, rng, marks):
    parts = []
    for n, q in enumerate(picks, 1):
        opts, a = shuffle_mcq(q, rng)
        u = lambda x: esc(html.unescape(x))
        parts.append(dict(label=f"{n}.", text=u(q["q"]), marks=marks, mcq=[u(o) for o in opts],
                          ans=f"<b>({LET[a]})</b> {u(opts[a])}" + (f" — {u(q['e'])}" if q.get("e") else "")))
    return parts


def pick_bank(bank, no, n, key=None):
    """Deterministic, spread picks: mock `no` (1-based) takes every k-th question, rotating so mocks differ."""
    order = sorted(bank, key=lambda q: (q["s"], q["id"]))
    rng = random.Random(f"bank-{key}")
    rng.shuffle(order)
    start = ((no - 1) * n) % len(order)
    return [order[(start + i) % len(order)] for i in range(n)]


def build(paper, qdir, adir):
    check_marks(paper)
    name = f"{paper['code']} Mock Paper {paper['no']:02d}"
    print_pdf(render(paper, False), pathlib.Path(qdir) / f"{name} - Questions.pdf")
    print_pdf(render(paper, True), pathlib.Path(adir) / f"{name} - Answers.pdf")
    return name
