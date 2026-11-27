"""Shared helpers: number formatting, maths, HTML layout for question papers and answer sheets, PDF rendering."""
import math, subprocess, pathlib, html as _html
from fractions import Fraction as Fr

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SCRATCH = pathlib.Path(__file__).resolve().parent / "_work"   # scratch folder for paper rendering (not used by the quiz build)
SCRATCH.mkdir(parents=True, exist_ok=True)

# ---------------- maths ----------------
def C(n, r):
    return math.comb(n, r)

def phi(z):
    """Standard normal CDF, as read from a 4-decimal z-table at z rounded to 2 d.p."""
    z = round(z, 2)
    return round(0.5 * (1 + math.erf(z / math.sqrt(2))), 4)

def z_for(p):
    """Smallest z (2 d.p.) whose table value is >= p, i.e. reading the table backwards."""
    lo, hi = -4.0, 4.0
    best = None
    z = -3.99
    while z <= 3.99:
        if phi(z) >= p:
            return round(z, 2)
        z = round(z + 0.01, 2)
    return 3.99

def f4(x):
    """Probability to 4 decimal places."""
    s = f"{x:.4f}"
    return "0.0000" if s == "-0.0000" else s

def fnum(x, d=4):
    """Number without useless trailing zeros (max d decimals)."""
    if isinstance(x, Fr):
        x = float(x)
    if abs(x - round(x)) < 1e-12:
        return str(int(round(x)))
    s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return s

def sci(x, d=4):
    """Scientific notation written for people: 2.4883 × 10^-9."""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    return f"{m:.{d}f} × 10<sup>{'−' if e < 0 else ''}{abs(e)}</sup>"

PLURALS = {"box": "boxes", "batch": "batches", "bag": "bags", "pack": "packs", "carton": "cartons", "packet": "packets", "crate": "crates", "lot": "lots"}
def plural(w):
    return PLURALS.get(w, w + "s")

def frac(x):
    """Fraction as a/b text (or integer)."""
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

# ---------------- HTML bits ----------------
def fr(n, d):
    return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'

def comb(n, r):
    return f'<sup>{n}</sup>C<sub>{r}</sub>'

def esc(s):
    return _html.escape(s)

def box(s):
    return f'<div class="ansbox">Answer: {s}</div>'

def steps(*items):
    return "<ol class='st'>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def know(*items):
    return "<div class='lab'>What we know</div><ul class='kn'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def idea(s):
    return f"<div class='lab'>Which idea, and why</div><p class='idea'>{s}</p>"

def why(s):
    return f"<p class='why'>Why? {s}</p>"

# ---------------- CSS ----------------
BASE_CSS = """
@page { size: A4; margin: 9mm 10mm 10mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin:0; color:#111; background:#fff; font-family:"Segoe UI","Segoe UI Symbol","Cambria Math",Arial,sans-serif; font-size:9.8pt; line-height:1.35; }
.fr { display:inline-flex; flex-direction:column; vertical-align:middle; text-align:center; font-size:.92em; line-height:1.1; margin:0 2px; }
.fr > span:first-child { border-bottom:1px solid #111; padding:0 2px; }
.fr > span:last-child { padding:0 2px; }
sup, sub { font-size:.72em; }
table { border-collapse:collapse; margin:4px 0; }
th, td { border:1px solid #999; padding:3px 7px; text-align:center; font-size:9.6pt; }
th { background:#eee; }
.m { font-family:"Cambria Math","Segoe UI",serif; }
"""

PAPER_CSS = BASE_CSS + """
.cl { font-size:9pt; border-bottom:1.5px solid #111; padding-bottom:2px; margin-bottom:3px; }
.cover { text-align:center; border-bottom:2px solid #111; padding-bottom:4px; margin-bottom:4px; }
.cover .u { font-weight:700; font-size:11pt; letter-spacing:.04em; }
.cover .t { font-size:13.5pt; font-weight:700; margin:2px 0; }
.cover .s { font-size:10pt; }
.mockflag { display:inline-block; border:1.5px solid #111; padding:1px 8px; font-size:8.5pt; font-weight:700; letter-spacing:.08em; margin-top:4px; }
.instr { border:1px solid #999; padding:3px 8px; margin:3px 0 6px; font-size:8.8pt; }
.instr ul { margin:2px 0; padding-left:18px; }
.idx { text-align:right; font-size:9.5pt; margin:4px 0; }
.q { margin-top:7px; }
.qh { font-weight:700; font-size:11pt; border-bottom:1px solid #111; margin-bottom:4px; display:flex; justify-content:space-between; break-after:avoid; page-break-after:avoid; }
.intro { break-after:avoid; page-break-after:avoid; }
.part { page-break-after:avoid; }
.intro { margin:4px 0; }
.part { margin:3px 0 1px; display:grid; grid-template-columns:62px 1fr 64px; gap:4px; break-inside:avoid; }
.part .pn { font-weight:600; }
.part .mk { text-align:right; font-size:9pt; color:#333; }
.space {  border:1px solid #bbb; margin:1px 0 4px 66px;
  background-image:repeating-linear-gradient(to bottom, transparent 0, transparent 19px, #e2e2e2 19px, #e2e2e2 20px); break-inside:avoid; }
.mcq { margin:3px 0 1px; break-inside:avoid; display:grid; grid-template-columns:34px 1fr; }
.opts { display:grid; grid-template-columns:1fr; gap:1px; margin:2px 0 0 0; }
.opts span { padding-left:4px; }
.opts.two { grid-template-columns:1fr 1fr; }
.grid5 td { width:60px; height:22px; }
.end { text-align:center; margin-top:8px; font-weight:700; letter-spacing:.1em; }
.formulas { border:1px solid #999; padding:6px 10px; margin-top:14px; font-size:9.2pt; break-inside:avoid; }
"""

ANS_CSS = BASE_CSS + """
@page { size: A4; margin: 8mm 8mm 9mm; }
body { font-size:9pt; line-height:1.32; }
.hd { border-bottom:2px solid #111; padding-bottom:4px; margin-bottom:6px; display:flex; justify-content:space-between; align-items:flex-end; }
.hd .t { font-size:13pt; font-weight:700; }
.hd .s { font-size:8.5pt; color:#333; text-align:right; }
.how { border:1px solid #999; padding:2px 6px; font-size:8pt; margin-bottom:4px; }
.cols { column-count:2; column-gap:16px; column-rule:1.2px solid #444; }
.aq { break-inside:auto; margin-bottom:6px; }
.aqh { font-weight:700; font-size:10pt; background:#111; color:#fff; padding:2px 6px; margin:4px 0 3px; break-after:avoid; }
.ap { border-left:2px solid #999; padding-left:6px; margin:4px 0 7px; }
.aph { font-weight:700; break-after:avoid; }
.lab { font-weight:700; font-size:8.2pt; text-transform:uppercase; letter-spacing:.05em; color:#444; margin-top:3px; break-after:avoid; }
ul.kn, ol.st { margin:1px 0 2px; padding-left:16px; }
ol.st li, ul.kn li { margin:1px 0; }
p { margin:2px 0; }
.idea { margin:1px 0; }
.why { font-style:italic; color:#333; margin:1px 0; }
.ansbox { border:1.5px solid #111; padding:2px 6px; margin:3px 0 2px; font-weight:700; display:inline-block; break-inside:avoid; }
.mcqrow { margin:3px 0; break-inside:avoid; }
.mcqrow b { display:inline-block; min-width:44px; }
table { font-size:8.6pt; }
th, td { padding:2px 5px; }
.tip { border:1px dashed #666; padding:3px 6px; margin:4px 0; font-size:8.6pt; break-inside:avoid; }
"""

# ---------------- page builders ----------------
def paper_html(code, course, title, paper_label, instructions, questions, formulas_html="", hours="Two (02) hours"):
    """questions: list of dicts {title, marks_text, intro, parts:[{label, text, marks, lines}] or mcqs:[{text, options}] }"""
    out = [f"<!doctype html><html><head><meta charset='utf-8'><title>{esc(paper_label)}</title><style>{PAPER_CSS} :root {{ --ss: __SS__; }}</style></head><body>"]
    out.append(f"<div class='cl'><b>{esc(code)} – {esc(course)}</b> · {esc(paper_label)} · {esc(title)} · {hours}</div>")
    for q in questions:
        out.append(f"<div class='q'><div class='qh'><span>{q['title']}</span><span>{q.get('marks_text','')}</span></div>")
        if q.get("intro"):
            out.append(f"<div class='intro'>{q['intro']}</div>")
        if q.get("answer_grid"):
            out.append(q["answer_grid"])
        if q.get("mcqs"): out.append("<div class='mcqs'>")
        for m in q.get("mcqs", []):
            opts = "".join(f"<span>{chr(97+i)}) {o}</span>" for i, o in enumerate(m["options"]))
            two = ' two' if max(len(str(o)) for o in m['options']) < 48 else ''
            out.append(f"<div class='mcq'><span class='pn'>({m['label']})</span><div>{m['text']}<div class='opts{two}'>{opts}</div></div></div>")
        if q.get("mcqs"): out.append("</div>")
        for p in q.get("parts", []):
            if p.get("subintro"):
                out.append(f"<div class='intro'>{p['subintro']}</div>")
            out.append(f"<div class='part'><span class='pn'>{p['label']}</span><span>{p['text']}</span><span class='mk'>{p.get('marks','')}</span></div>")
            lines = p.get("lines", 5)
            if lines:
                out.append(f"<div class='space' style='height:calc(var(--ss) * {max(1, round(lines*0.72))*20}px)'></div>")
        out.append("</div>")
    if formulas_html:
        out.append(f"<div class='formulas'><b>Some useful formulas (usual notation)</b>{formulas_html}</div>")
    out.append("</body></html>")
    return "".join(out)

def answer_html(code, title, blocks, note=""):
    """blocks: list of {title, parts:[{label, html}]} or {title, mcq_rows:[html]}"""
    out = [f"<!doctype html><html><head><meta charset='utf-8'><title>{esc(title)}</title><style>{ANS_CSS}</style></head><body>"]
    out.append(f"<div class='hd'><div><div class='t'>{esc(code)} · {esc(title)}</div></div><div class='s'>Step-by-step answers<br>Read left column, then right column</div></div>")
    out.append("<div class='how'><b>How to read these answers:</b> each part shows <b>What we know</b> (copied from the question), <b>Which idea, and why</b> (how to recognise the method), the <b>steps</b>, and the final <b>Answer</b> in a box. Probabilities are rounded to 4 decimal places at the end only." + (" " + note if note else "") + "</div>")
    out.append("<div class='cols'>")
    for b in blocks:
        out.append(f"<div class='aq'><div class='aqh'>{b['title']}</div>")
        for r in b.get("mcq_rows", []):
            out.append(f"<div class='mcqrow'>{r}</div>")
        for p in b.get("parts", []):
            out.append(f"<div class='ap'><div class='aph'>{p['label']}</div>{p['html']}</div>")
        out.append("</div>")
    out.append("</div></body></html>")
    return "".join(out)

BLANKS_REMOVED = []

SUBMAP = {"1 Past Paper Answers (step by step)": "1 Past Papers", "4 Mock Papers": "2 Mock Papers", "5 Tutorials (lesson-wise)": "3 Tutorials",
          "3 Lesson-wise Revision": "4 Revision Sheets", "2 Lecturer Revision and Tutorial Answers": "5 Lecturer Sheets"}
def remap(p):
    s = str(p)
    for code in ("DA1011", "DA1013", "DA1014"):
        s = s.replace(f"\Semester 2\{code}", f"\Semester 2\Part 2\{code}")
    s = s.replace("09 Exam Practice (made for you)", "09 Exam Practice")
    p = pathlib.Path(s)
    parts = p.parts
    if "09 Exam Practice" in parts:
        i = parts.index("09 Exam Practice")
        if len(parts) > i + 2 and parts[i + 1] in SUBMAP:
            side = "Questions" if p.stem.endswith("- Questions") else "Answers"
            p = pathlib.Path(*parts[:i + 1], side, SUBMAP[parts[i + 1]], p.name)
    return p

FIT_LOG = []
def render(html_text, pdf_path):
    pdf_path = remap(pdf_path)
    if "__SS__" in html_text:
        import pymupdf
        tried = []
        for ss in (1, 0.75, 0.5, 0.35, 0.2, 0.1, 0):
            h = html_text.replace("__SS__", str(ss)) + ("<style>.space{display:none}</style>" if ss == 0 else "")
            _render_one(h, pdf_path)
            n = len(pymupdf.open(pdf_path)); tried.append((ss, n))
            if n <= 2: break
        TWO = "<style>.mcqs{column-count:2;column-gap:16px;column-rule:1px solid #999}.mcq{break-inside:avoid}.opts.two{grid-template-columns:1fr}</style>"
        if tried[-1][1] > 2 and "class='mcqs'" in html_text:
            for ss in (1, 0.75, 0.5, 0.35, 0.2, 0.1, 0):
                h = html_text.replace("__SS__", str(ss)) + TWO + ("<style>.space{display:none}</style>" if ss == 0 else "")
                _render_one(h, pdf_path)
                n = len(pymupdf.open(pdf_path)); tried.append((ss, n, "two"))
                if n <= 2: break
        def score(t): return (0 if t[1] <= 2 else 1 if t[1] <= 3 else 2, -t[0] if t[1] <= 3 else t[1], len(t))
        best = min(tried, key=score)
        if best != tried[-1]:
            h = html_text.replace("__SS__", str(best[0])) + (TWO if len(best) == 3 else "") + ("<style>.space{display:none}</style>" if best[0] == 0 else "")
            _render_one(h, pdf_path)
        FIT_LOG.append((pdf_path.name, best[0], best[1], 'MCQs in 2 columns' if len(best) == 3 else ''))
        return pdf_path
    return _render_one(html_text, pdf_path)

def _render_one(html_text, pdf_path):
    pdf_path = pathlib.Path(pdf_path)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    h = SCRATCH / (pdf_path.stem.replace(" ", "_") + ".html")
    h.write_text(html_text, encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={SCRATCH / 'edgeprofile'}", f"--print-to-pdf={pdf_path}", h.resolve().as_uri()],
                   check=True, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not pdf_path.exists() or pdf_path.stat().st_size < 2000:
        raise RuntimeError(f'PDF not written (path too long?): {pdf_path} [{len(str(pdf_path))} chars]')
    import pymupdf
    doc = pymupdf.open(pdf_path)
    blank = [i for i in range(len(doc)) if not doc[i].get_text().strip()]
    if blank and len(blank) < len(doc):
        doc.delete_pages(blank); tmp = pdf_path.with_suffix('.tmp.pdf'); doc.save(tmp); doc.close(); tmp.replace(pdf_path)
        BLANKS_REMOVED.append((pdf_path.name, len(blank)))
    else:
        doc.close()
    return pdf_path
