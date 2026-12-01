"""Build ADA-degree-monitor/data/quiz.js: subject sections (with their material files) + MCQ bank."""
import html, json, pathlib, re, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import quizbank as QB
import da1014 as D14, gap1014  # noqa: F401  (gap1014 extends D14.MCQ)

REPO = pathlib.Path(r"d:\Degrees\Colombo uni - Data analatyics\ADA-degree-monitor")
MAT = REPO / "materials"

# ---------------- DA1014: existing tagged bank + numeric generators ----------------
q14 = []
for i, (lec, text, opts, ci, expl, keep) in enumerate(D14.MCQ):
    q14.append(dict(sec=f"DA1014-{lec}", g=f"14-m{i}", q=text, o=list(opts), a=ci, e=expl, keep=keep, raw=True))
for n in (8, 11, 12, 15, 20):
    a = n * (n - 1) // 2
    q14.append(dict(sec="DA1014-1", g="14-ch", q=f"In a communication network with {n} people, how many potential communication channels are there?",
                    o=[str(a), str(n * n), str(n * (n - 1)), str(n)], a=0, e=f"n(n − 1)/2 = {n} × {n-1} / 2 = {a}.", keep=False, raw=False))
rng = random.Random(7)
for v in range(6):
    K = 6; rel = [rng.random() < 0.5 for _ in range(K)]
    if sum(rel) < 2: rel[0] = rel[2] = True
    R = sum(rel) + rng.choice([1, 2])
    tp = sum(rel); P = tp / K; Rc = tp / R
    seq = " ".join("Y" if x else "N" for x in rel)
    hits = 0; precs = []
    for k, x in enumerate(rel, 1):
        if x: hits += 1; precs.append(hits / k)
    AP = sum(precs) / len(precs)
    f = lambda x: f"{x:.4f}"
    base = f"A query returns 6 ranked documents: {seq} (Y = relevant). There are {R} relevant documents in the whole collection."
    q14.append(dict(sec="DA1014-5", g="14-p", q=base + " Precision =", o=[f(P), f(Rc), f(tp / R / 2), f(1 - P)], a=0, e=f"Relevant retrieved / retrieved = {tp}/6 = {f(P)}.", keep=False, raw=False))
    q14.append(dict(sec="DA1014-5", g="14-r", q=base + " Recall =", o=[f(Rc), f(P), f(tp / 6 / 2), f(min(1, (tp + 1) / R))], a=0, e=f"Relevant retrieved / all relevant = {tp}/{R} = {f(Rc)}.", keep=False, raw=False))
    p3 = sum(rel[:3]) / 3
    q14.append(dict(sec="DA1014-5", g="14-p3", q=base + " Precision at 3 (P@3) =", o=[f(p3), f(sum(rel[:3]) / R), f(P), f(3 / 6)], a=0, e=f"Relevant in the top 3 = {sum(rel[:3])}; P@3 = {sum(rel[:3])}/3 = {f(p3)}.", keep=False, raw=False))
    wrongAP = sum(precs) / R
    q14.append(dict(sec="DA1014-5", g="14-ap", q=base + " Average precision (divide by the relevant items found in the top 6) =", o=[f(AP), f(wrongAP) if abs(wrongAP - AP) > 1e-9 else f(AP / 2), f(P), f(sum(precs))],
                    a=0, e="Precision at each relevant rank: " + ", ".join(f(x) for x in precs) + f"; average = {f(AP)}.", keep=False, raw=False))
    F1 = 2 * P * Rc / (P + Rc)
    q14.append(dict(sec="DA1014-5", g="14-f1", q=base + " F1-score =", o=[f(F1), f((P + Rc) / 2), f(P * Rc), f(max(P, Rc))], a=0, e=f"F1 = 2PR/(P + R) = 2 × {f(P)} × {f(Rc)} / ({f(P)} + {f(Rc)}) = {f(F1)}.", keep=False, raw=False))
for ranks in ((1, 3, 2), (2, 1, 4), (1, 3, 6, 2), (3, 1, 1)):
    mrr = sum(1 / r for r in ranks) / len(ranks)
    q14.append(dict(sec="DA1014-5", g="14-mrr", q=f"The first relevant result appears at ranks {', '.join(map(str, ranks))} for {len(ranks)} queries. MRR =", o=[f"{mrr:.4f}", f"{len(ranks)/sum(ranks):.4f}", f"{1/ (sum(ranks)/len(ranks)):.4f}" if abs(1/(sum(ranks)/len(ranks)) - mrr) > 1e-9 else f"{mrr/2:.4f}", f"{sum(1/r for r in ranks):.4f}"],
                    a=0, e="MRR = average of 1/rank = (" + " + ".join(f"1/{r}" for r in ranks) + f")/{len(ranks)} = {mrr:.4f}.", keep=False, raw=False))
q14.append(dict(sec="DA1014-5", g="14-tt", q="'The dog barked at the dog.' — tokens, types (ignoring capitals) and terms (lowercase + stemming)?", o=["6, 4, 4", "6, 5, 4", "5, 4, 4", "6, 6, 6"], a=0,
                e="Tokens: The, dog, barked, at, the, dog = 6. Types (The = the): the, dog, barked, at = 4. Terms: the, dog, bark, at = 4.", keep=False, raw=False))

# ---------------- sections ----------------
SUBJ = {
 "DA1011": ("S2-P2", "DA1011 - Discrete Probability Distributions", [
   ("1", "Lecture 1 · pmf, CDF, E, Var, MGF, discrete uniform", [r"Lecture 1 -", r"Tutorial 1 -", r"Lesson 1 -", r"DA1011 - Tutorial 1", r"Tutorials and Practice/Tutorial 1"]),
   ("2", "Lecture 2 · Bernoulli and Binomial", [r"Lecture 2 -", r"Tutorial 2 -", r"Lesson 2 -"]),
   ("3", "Lecture 3 · Poisson", [r"Lecture 3 -", r"Tutorial 3 -", r"Lesson 3 -"]),
   ("4", "Lecture 4 · Hypergeometric and Geometric", [r"Lecture 4 -", r"Tutorial 4 -", r"Lesson 4 -"]),
   ("5", "Lecture 5 · Negative Binomial", [r"Lecture 5 -", r"Tutorial 5 -", r"Lesson 5 -"]),
   ("6", "Lecture 6 · Multinomial and joint distributions", [r"Lecture 6 -", r"Tutorial 6 -", r"Lesson 6 -"]),
   ("7", "Lecture 7 · Marginals, independence, covariance", [r"Lecture 7 -", r"Tutorial 7 -", r"Lesson 7 -"])]),
 "DA1013": ("S2-P2", "DA1013 - Continuous Probability Distributions", [
   ("1", "Lesson 01 · pdf, CDF, expectation, MGF", [r"Lesson 01 - ", r"Tutorial 1 -", r"Revision Sheets/Lesson 1 -", r"Lesson 01 Practice"]),
   ("2", "Lesson 01 Part 1 · Exponential, Gamma, Chi-square", [r"Lesson 01 Part 1", r"Tutorial 7 -", r"Revision Sheets/Lesson 7 -"]),
   ("3", "Lesson 02 · Uniform", [r"Lesson 02 -", r"Tutorial 2 -", r"Revision Sheets/Lesson 2 -", r"Week 2 Practice"]),
   ("4", "Lesson 03 · Normal", [r"Lesson 03 -", r"Tutorial 3 -", r"Revision Sheets/Lesson 3 -", r"Week 3 Practice", r"Standard Normal"]),
   ("5", "Lesson 04 · Normal approximation to the Binomial", [r"Lesson 04 -", r"Tutorial 4 -", r"Revision Sheets/Lesson 4 -", r"Week 4 Practice"]),
   ("6", "Lesson 05 · Normal approximation to the Poisson", [r"Lesson 05 -", r"Tutorial 5 -", r"Revision Sheets/Lesson 5 -"]),
   ("7", "Lesson 06 · Sums of normals, sample mean, CLT", [r"Lesson 06 -", r"Tutorial 6 -", r"Revision Sheets/Lesson 6 -", r"Week 5 Practice"]),
   ("8", "Lesson 07 Part 2 · Beta, t and F", [r"Lesson 07 Part 2", r"Tutorial 8 -", r"Revision Sheets/Lesson 8 -"])]),
 "DA1014": ("S2-P2", "DA1014 - Information Retrieval and Communication Skills", [
   ("1", "Lecture 01 · Communication basics, model, channels, ethics", [r"Lecture 0?1 -", r"Tutorial 1 -"]),
   ("2", "Lecture 02 · Ethics in practice, EQ, listening, Data Detective", [r"Lecture 0?2 -", r"Tutorial 2 -"]),
   ("3", "Lecture 03 · Data visualisation and storytelling", [r"Lecture 0?3 -", r"Tutorial 3 -"]),
   ("4", "Lecture 04 · Tips, persuasion, cross-cultural", [r"Lecture 0?4 -", r"Tutorial 4 -"]),
   ("5", "Lecture 05 · Information retrieval and evaluation", [r"Lecture 0?5 -", r"Tutorial 5 -"])]),
 "DA1002": ("S1-P2", "DA1002 - Concepts of Probability", [
   ("1", "Part 1 · Introduction to statistics", [r"Part 1 Introduction"]),
   ("2", "Part 2 · Counting techniques", [r"Part 2 Counting", r"Counting Techniques - Tutorial"]),
   ("3", "Part 3 · Experiments, events and sets", [r"Part 3 Elementary"]),
   ("4", "Probability rules, conditional probability, Bayes (syllabus)", [])]),
 "DA1004": ("S1-P2", "DA1004 - Principles of Management", [
   ("1", "Lesson 1 · Organisations, planning and strategy", [r"Lesson 1 -"]),
   ("2", "Lesson 2 · Organising and structure", [r"Lesson 2 -"]),
   ("3", "Lesson 3 · Leadership", [r"Lesson 3\.", r"Leading Theory", r"Styles of Leadership"]),
   ("4", "Lesson 4 · Controlling and the Balanced Scorecard", [r"Lesson 4\."]),
   ("5", "Lesson 5 · Decision making and motivation", [r"Lesson 5\."])]),
 "DA1005": ("S1-P2", "DA1005 - Statistical Computing", [
   ("1", "Excel basics, formulas and cell references", [r"Worksheet 1", r"Marks\.xlsx"]),
   ("2", "Logical and conditional functions", [r"Worksheet 2", r"DA1005\.xlsx"]),
   ("3", "Text functions", [r"Worksheet 3", r"Worksheet 4"]),
   ("4", "Number and rounding functions", [r"Worksheet 3"]),
   ("5", "Date and time functions", [r"Worksheet 4"]),
   ("6", "Tables, pivot tables and charts (practice challenge)", [r"Practice Challenge"])]),
}
WHOLE = [r"Short Notes", r"My Lecture Notes", r"Past Papers", r"Mock Papers", r"Coverage Map", r"In-Class Scenarios", r"Revision Exercises", r"Course Info", r"Lesson Plan"]

out_subj = {}
for code, (top, folder, secs) in SUBJ.items():
    base = MAT / top / folder
    files = sorted(p.relative_to(REPO).as_posix() for p in base.rglob("*") if p.is_file() and "Older versions" not in p.parts and "6 All Lessons" not in str(p))
    rel = lambda p: p.split(folder + "/", 1)[1]
    used = set(); S = []
    for sid, title, pats in secs:
        fs = [p for p in files if any(re.search(x, rel(p)) for x in pats)]
        used.update(fs); S.append(dict(id=f"{code}-{sid}", title=title, files=fs))
    whole = [p for p in files if p not in used]
    S.insert(0, dict(id=f"{code}-0", title="Whole subject · short notes, my lecture notes, past papers, mocks", files=whole))
    out_subj[code] = dict(sections=S)

# ---------------- questions ----------------
allq = []
for q in QB.QS: q = dict(q); q["raw"] = False; allq.append(q)
allq += q14
qs = []
# stable ids: a question that already exists (same section, group and text) keeps its old id, so saved quiz
# attempts still point at the right question; only brand-new questions get new ids
OLD = {}
_old = REPO / "data" / "quiz.js"
if _old.exists():
    for oq in json.loads(_old.read_text(encoding="utf-8").split("window.QUIZ = ", 1)[1].rstrip().rstrip(";"))["questions"]:
        OLD[(oq["s"], oq["g"], oq["q"])] = oq["id"]
_next = max([int(v[1:]) for v in OLD.values()] + [-1]) + 1
for i, q in enumerate(allq):
    t = q["q"] if q.get("raw") else html.escape(q["q"])
    if not q.get("raw"):
        oo = []
        for j, x in enumerate(q["o"]):
            if x not in oo: oo.append(x)
            elif j == q["a"]: raise SystemExit("correct option duplicated")
        q["a"] = oo.index(q["o"][q["a"]])
        while len(oo) < 3: oo.append("None of the above" if "None of the above" not in oo else "Cannot be determined")
        q["o"] = oo
    o = q["o"] if q.get("raw") else [html.escape(x) for x in q["o"]]
    e = q["e"] if q.get("raw") else html.escape(q["e"])
    assert 0 <= q["a"] < len(o) and len(set(o)) == len(o), (q["q"], o)
    qid = OLD.get((q["sec"], q["g"], t))
    if qid is None: qid = f"q{_next}"; _next += 1
    qs.append(dict(id=qid, s=q["sec"], g=q["g"], q=t, o=o, a=q["a"], e=e, k=1 if q["keep"] else 0))
assert len({q["id"] for q in qs}) == len(qs), "duplicate question ids"
secs_with_q = {q["s"] for q in qs}
for code, v in out_subj.items():
    for s in v["sections"]:
        s["nq"] = sum(1 for q in qs if q["s"] == s["id"])
        if s["id"].endswith("-0"): s["nq"] = sum(1 for q in qs if q["s"].startswith(code + "-"))
(REPO / "data" / "quiz.js").write_text("// generated by the quiz builder\nwindow.QUIZ = " + json.dumps(dict(subjects=out_subj, questions=qs), ensure_ascii=False) + ";\n", encoding="utf-8")
from collections import Counter
c = Counter(q["s"] for q in qs); g = Counter((q["s"], q["g"]) for q in qs)
for code in out_subj:
    print(code, sum(v for k, v in c.items() if k.startswith(code)), "questions;", "  ".join(f"{s['id'].split('-')[1]}:{s['nq']}q/{len(set(gg for (ss, gg) in g if ss == s['id']))}g/{len(s['files'])}f" for s in out_subj[code]["sections"]))
print("total", len(qs))
