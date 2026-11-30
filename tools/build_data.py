"""Build data/degree.js (subjects, milestones, tasks) and data/timetable.js from the local study folder and the
public lecture-schedule sheet. Only titles are written - no study files are copied into the repo.

Usage:  python tools/build_data.py "<path to study folder>"
"""
import csv, io, json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else r"d:\Degrees\Colombo uni - Data analatyics")
OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
SHEET = "https://docs.google.com/spreadsheets/d/1wop7Y31EZVOiSHN5pbWDAuWL_wOlu6Kt/export?format=csv&gid=140277022"

SUBJECTS = [  # code, name, semester, part, group, needs, leads (Level I), leads (Levels II-III)
 ("DA1001", "Mathematics for Statistics I", 1, 1, "Maths", [], ["DA1008"], "DA2010 Regression, DA3012 Multivariate"),
 ("DA1003", "English for Academic Purposes", 1, 1, "Communication", [], ["DA1014"], "DA3002 Seminars, DA3013 Professional Practice"),
 ("DA1006", "Data Collection Methods I", 1, 1, "Data collection", [], ["DA1015"], "DA2009 Data Collection Methods II"),
 ("DA1007", "Exploratory Data Analysis", 1, 1, "Statistics", [], ["DA1013"], "DA2003 Inference, DA3003 Visualization"),
 ("DA1002", "Concepts in Probability", 1, 2, "Probability", [], ["DA1009", "DA1011"], "DA2003 Basic Statistical Inference"),
 ("DA1004", "Principles of Management and Corporate Environment", 1, 2, "Stand-alone", [], [], "DA2005 Project Mgmt, DA2008 ICT in Business"),
 ("DA1005", "Statistical Computing I", 1, 2, "Computing", [], ["DA1012"], "DA2007 Fundamentals of R, DA2013 Data Management"),
 ("DA1008", "Mathematics for Statistics II", 2, 1, "Maths", ["DA1001"], ["DA1009", "DA1013"], "DA2010 Regression, DA2011 Machine Learning I"),
 ("DA1009", "Introduction to Random Variables", 2, 1, "Probability", ["DA1002", "DA1008"], ["DA1011", "DA1013"], "DA2003 Basic Statistical Inference"),
 ("DA1010", "Introduction to Computing", 2, 1, "Computing", [], [], "DA2001 Python, DA2002 Operating Systems, DA3009 AI"),
 ("DA1012", "Statistical Computing II", 2, 1, "Computing", ["DA1005"], [], "DA2013 Data Management, DA2015 Statistics Lab II"),
 ("DA1011", "Discrete Probability Distributions", 2, 2, "Probability", ["DA1002", "DA1009"], ["DA1013"], "DA2003, DA2006 Hypothesis Testing, DA3004 GLM"),
 ("DA1013", "Continuous Probability Distributions", 2, 2, "Probability", ["DA1007", "DA1008", "DA1009", "DA1011"], [], "DA2003, DA2006, DA2010, DA2012 Time Series"),
 ("DA1014", "Information Retrieval and Communication Skills", 2, 2, "Communication", ["DA1003"], [], "DA3003 Data Visualization, DA3011 Text Mining"),
 ("DA1015", "Statistics Laboratory I", 2, 2, "Data collection", ["DA1006"], [], "DA2015 Statistics Lab II, DA3014 Statistics Lab III"),
]
EXAM = {"DA1011": "2026-11-29", "DA1014": "2026-11-29", "DA1013": "2026-12-06", "DA1015": "2026-12-13",
        "DA1008": "2026-09-20", "DA1009": "2026-09-20", "DA1010": "2026-09-20", "DA1012": "2026-09-20",
        "DA1001": "2026-03-29", "DA1003": "2026-03-29", "DA1006": "2026-03-29", "DA1007": "2026-03-29",
        "DA1002": None, "DA1004": None, "DA1005": None}
WINDOW = {**{c: "Exam window 15–29 Mar" for c in ("DA1001", "DA1003", "DA1006", "DA1007")}, **{c: "Exam window 13–20 Sep" for c in ("DA1008", "DA1009", "DA1010", "DA1012")}}
NOTE = {"DA1002": "Absent at first sitting: next sitting counts as the 1st attempt", "DA1004": "Absent at first sitting: next sitting counts as the 1st attempt",
        "DA1005": "Absent at first sitting: next sitting counts as the 1st attempt", "DA1008": "Exams written (Sem 2 Part 1): awaiting results",
        "DA1009": "Exams written (Sem 2 Part 1): awaiting results", "DA1010": "Exams written (Sem 2 Part 1): awaiting results", "DA1012": "Exams written (Sem 2 Part 1): awaiting results",
        "DA1015": "Proposal 4 Oct · Final report due 13 Dec"}

def clean(stem):
    return re.sub(r"\s+", " ", stem.replace("_", " ")).strip()

def tasks_for(folder):
    t = []
    def add(kind, label, title):
        t.append({"id": f"{kind}:{title}"[:120], "kind": kind, "label": label, "title": title})
    if not folder: return t
    for f in sorted((folder / "08 Short Notes").glob("*.pdf")) if (folder / "08 Short Notes").exists() else []:
        add("notes", "short-notes", f"Read: {clean(f.stem)}")
    my = folder / "10 My Lecture Notes"
    for f in sorted(my.glob("*.pdf")) if my.exists() else []:
        add("notes", "my-notes", f"Read: {clean(f.stem)}")
    ln = folder / "02 Lecture Notes"
    if ln.exists():
        for f in sorted(ln.rglob("*")):
            if f.is_file() and "Older versions" not in f.parts and f.suffix.lower() in (".pdf", ".pptx"):
                add("lecture", "lecture", f"Study: {clean(f.stem)}")
    tp = folder / "03 Tutorials and Practice"
    if tp.exists():
        for f in sorted(tp.glob("*.pdf")):
            if "answers" in f.stem.lower(): continue
            add("practice", "lecturer-practice", f"Practice: {clean(f.stem)}")
    pp = folder / "04 Past Papers"
    if pp.exists():
        for f in sorted(pp.glob("*.pdf")):
            add("past", "past-paper", f"Past paper: {clean(f.stem)}")
    ex = folder / "09 Exam Practice" / "Questions"
    if ex.exists():
        for sub, kind, label in [("4 Revision Sheets", "revision", "revision-sheet"), ("7 In-Class Scenarios", "revision", "in-class-scenarios"), ("8 Recall Questions", "revision", "recall-questions"), ("9 Formula Fill-in", "revision", "formula-sheet"), ("../10 Step by Step Guides", "revision", "step-by-step-guide"),
                                 ("3 Tutorials", "tutorial", "tutorial"), ("2 Mock Papers", "mock", "mock-paper")]:
            for f in sorted((ex / sub).glob("*.pdf"), key=lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p.name)]):
                if f.stem.endswith("- Answers"): continue          # answers sit beside questions in the guides folder
                add(kind, label, clean(f.stem.replace(" - Questions", "")))
    return t

def find(code):
    hits = [p for p in ROOT.glob(f"1st year/Semester */Part */{code} - *") if p.is_dir()]
    return hits[0] if hits else None

subjects = []
for code, name, sem, part, group, needs, leads, later in SUBJECTS:
    folder = find(code)
    tasks = tasks_for(folder)
    if code == "DA1015":
        tasks = [{"id": "lab:proposal", "kind": "practice", "label": "deadline", "title": "Submit project proposal (4 Oct)"},
                 {"id": "lab:questionnaire", "kind": "practice", "label": "project", "title": "Finalise questionnaire (from the DA1006 group project)"},
                 {"id": "lab:collect", "kind": "practice", "label": "project", "title": "Collect the survey data"},
                 {"id": "lab:analyse", "kind": "practice", "label": "project", "title": "Analyse the data and write results"},
                 {"id": "lab:report", "kind": "practice", "label": "deadline", "title": "Submit final report (13 Dec)"}]
    subjects.append({"code": code, "name": name, "semester": sem, "part": part, "credits": 2, "group": group,
                     "needs": needs, "leadsTo": leads, "later": later, "exam": EXAM[code], "note": " · ".join(x for x in (WINDOW.get(code, ""), NOTE.get(code, "")) if x),
                     "tasks": tasks})

# ---- timetable (public sheet) ----
events = []
try:
    raw = urllib.request.urlopen(SHEET, timeout=30).read().decode("utf-8")
    rows = list(csv.reader(io.StringIO(raw)))
    MON = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}
    for lo, hi, tcol in [(3, 59, 2), (60, 112, 59)]:
        month = None; colmonth = {}
        for c in range(lo, hi):
            h = rows[3][c].strip() if c < len(rows[3]) else ""
            if h in MON: month = MON[h]
            colmonth[c] = month
        slot = None
        for r in range(5, 14):
            if rows[r][tcol].strip(): slot = " ".join(rows[r][tcol].split())
            for c in range(lo, hi):
                txt = " ".join(rows[r][c].split()) if c < len(rows[r]) else ""
                d = rows[4][c].strip() if c < len(rows[4]) else ""
                m = re.match(r"(\d+)\((\w+)\)", d)
                if txt and m and colmonth.get(c):
                    codes = re.findall(r"DA\s?(\d{4})", txt)
                    kind = "exam" if re.search(r"final exam", txt, re.I) else "deadline" if re.search(r"submission|proposal", txt, re.I) else "class"
                    events.append({"date": f"2026-{colmonth[c]:02d}-{int(m.group(1)):02d}", "slot": slot, "text": txt,
                                   "codes": [f"DA{x}" for x in codes], "kind": kind})
    events.sort(key=lambda e: (e["date"], e["slot"] or ""))
except Exception as e:
    print("timetable download failed:", e)

OUT.mkdir(exist_ok=True)
(OUT / "degree.js").write_text("// generated by tools/build_data.py - do not edit by hand\nwindow.DEGREE = " +
                               json.dumps({"programme": "BSc (External) in Applied Data Analytics", "university": "University of Colombo", "intake": 2026,
                                           "subjects": subjects}, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
(OUT / "timetable.js").write_text("// generated by tools/build_data.py from the public lecture schedule\nwindow.TIMETABLE = " +
                                  json.dumps(events, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
# ---- materials manifest (files copied into ./materials) ----
MAT = OUT.parent / "materials"
files = []
if MAT.exists():
    for p in sorted(MAT.rglob("*")):
        if p.is_file():
            rel = p.relative_to(OUT.parent).as_posix()
            parts = p.relative_to(MAT).parts
            files.append({"path": rel, "size": p.stat().st_size, "top": parts[0],
                          "group": parts[1] if len(parts) > 2 else "", "section": "/".join(parts[2:-1]) if len(parts) > 3 else "", "name": parts[-1]})
(OUT / "materials.js").write_text("// generated by tools/build_data.py\nwindow.MATERIALS = " + json.dumps(files, ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"{len(subjects)} subjects, {sum(len(s['tasks']) for s in subjects)} tasks, {len(events)} timetable entries, {len(files)} material files")
