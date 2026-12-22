"""DA1005 Statistical Computing I (Excel) – 5 mock papers in the 2024 paper's format:
Q1 10 function MCQs · Q2 table/slicer/filter/pivot tasks · Q3 functions on a product table · Q4 text & date functions on a student table.
Every result is computed here following Excel's own rules."""
import random, datetime as dt
from decimal import Decimal, ROUND_HALF_UP, ROUND_UP, ROUND_DOWN, ROUND_CEILING, ROUND_FLOOR
from collections import defaultdict
from common import *

CODE, TITLE = "DA1005", "Statistical Computing I"
BASE = ROOT / "1st year/Semester 1/Part 2/DA1005 - Statistical Computing/09 Exam Practice"
QDIR, ADIR = BASE / "Questions/2 Mock Papers", BASE / "Answers/2 Mock Papers"
f = lambda s: f"<span class='f'>{esc(s)}</span>"


# ---------- Excel semantics ----------
def _rnd(x, d, mode):
    q = Decimal(1).scaleb(-d)
    v = (Decimal(str(x)) / q).quantize(Decimal(1), rounding=mode) * q
    return float(v)
ROUND = lambda x, d: _rnd(x, d, ROUND_HALF_UP)      # half away from zero
ROUNDUP = lambda x, d: _rnd(x, d, ROUND_UP)          # away from zero
ROUNDDOWN = lambda x, d: _rnd(x, d, ROUND_DOWN)      # towards zero
def CEILING(x, s): return float((Decimal(str(x)) / Decimal(str(s))).to_integral_value(ROUND_CEILING) * Decimal(str(s)))
def FLOOR(x, s): return float((Decimal(str(x)) / Decimal(str(s))).to_integral_value(ROUND_FLOOR) * Decimal(str(s)))
def INT(x): return float(Decimal(str(x)).to_integral_value(ROUND_FLOOR))
def FIND(t, s, start=1):
    i = s.find(t, start - 1); return i + 1 if i >= 0 else "#VALUE!"
def SEARCH(t, s, start=1):
    i = s.lower().find(t.lower(), start - 1); return i + 1 if i >= 0 else "#VALUE!"
def SUBSTITUTE(s, old, new, n=None):
    if n is None: return s.replace(old, new)
    i = -1
    for _ in range(n):
        i = s.find(old, i + 1)
        if i < 0: return s
    return s[:i] + new + s[i + len(old):]
def REPLACE(s, start, n, new): return s[:start - 1] + new + s[start - 1 + n:]
def PROPER(s):
    out, prev = [], False
    for ch in s:
        out.append(ch.upper() if not prev else ch.lower()); prev = ch.isalpha()
    return "".join(out)
def EDATE(d, m):
    y, mo = divmod(d.month - 1 + m, 12); y += d.year; mo += 1
    import calendar
    return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
def EOMONTH(d, m):
    import calendar
    e = EDATE(d.replace(day=1), m); return e.replace(day=calendar.monthrange(e.year, e.month)[1])
def WEEKDAY(d): return d.isoweekday() % 7 + 1
def DATEDIF_Y(a, b): return b.year - a.year - ((b.month, b.day) < (a.month, a.day))
def num(x):
    if isinstance(x, float) and x.is_integer(): return str(int(x))
    return f"{x:g}" if isinstance(x, float) else str(x)
D = lambda d: d.strftime("%Y/%m/%d")


# ---------- Q1: generated MCQs ----------
WORDS = ["Statistics", "Colombo Data", "Applied Analytics", "Kandy Lake", "Data Science", "Excel Formulas", "Sri Lanka", "Probability"]
NAMES = ["Nimal Perera", "Kasuni Silva", "Ruwan Jayasinghe", "Dilini Fernando", "Amal De Mel", "Sachini Weerasekara", "Tharindu Bandara", "Ishara Gunawardena"]


def mcq_pool(rng):
    out = []
    w = rng.choice(WORDS)
    out.append((f"What is the output of {f(f'=LEN(\"{w}\")')}?", str(len(w)), [str(len(w) - 1), str(len(w) + 1), str(len(w.replace(' ', ''))), str(len(w) + 2)],
                "LEN counts every character, including spaces."))
    while True:
        x = rng.choice([334.4, 1268.35, 2421.3, 787.2, 1542.9, 653.1, 912.45])
        s = rng.choice([10, 100])
        c = CEILING(x, s)
        others = [ROUND(x, -(len(str(s)) - 1)), ROUNDUP(x, 0), FLOOR(x, s), ROUNDDOWN(x, -(len(str(s)) - 1))]
        if c not in others:
            break
    out.append((f"Which function returns {num(c)}, the value {x} rounded <b>up</b> to the nearest multiple of {s}?",
                f"=CEILING({x}, {s})", [f"=ROUND({x}, -{len(str(s))-1})", f"=ROUNDUP({x}, 0)", f"=FLOOR({x}, {s})", f"=ROUNDDOWN({x}, -{len(str(s))-1})"],
                f"CEILING rounds up to a multiple of the significance: {num(c)}. ROUND({x},-{len(str(s))-1}) = {num(ROUND(x, -(len(str(s))-1)))}."))
    w2, ch = rng.choice([("Statistics", "t"), ("Probability", "b"), ("Mississippi", "s"), ("Assessment", "s"), ("Analytics", "a")])
    k = 2
    r = SUBSTITUTE(w2, ch, "##", k)
    wrong = list({SUBSTITUTE(w2, ch, "##"), SUBSTITUTE(w2, ch, "##", 1), SUBSTITUTE(w2, ch, "#", k), REPLACE(w2, k, 1, "##")} - {r})
    out.append((f"What is the output of {f(f'=SUBSTITUTE(\"{w2}\", \"{ch}\", \"##\", {k})')}?", r, wrong[:4],
                f"The 4th argument replaces only occurrence number {k} of “{ch}” (case-sensitive)."))
    nm = rng.choice(NAMES)
    first, last = nm.split(" ", 1)
    ltr = rng.choice([c for c in set(nm) if c.isalpha() and c.isupper()])
    st = rng.randint(2, 4)
    res = FIND(ltr, nm, st)
    lw = ltr.lower()
    sres = SEARCH(lw, nm, st)
    alts = [str(FIND(ltr, nm)), str(sres) if str(sres) != str(res) else str(len(nm)), "#VALUE!", "#N/A", str(st)]
    alts = [a for a in dict.fromkeys(alts) if a != str(res)]
    out.append((f"{f(f'=FIND(\"{ltr}\", \"{nm}\", {st})')} returns:", str(res), alts[:4],
                f"FIND is case-sensitive and starts looking at position {st}."))
    v = rng.choice([37.841, 52.369, 148.276, 263.718])
    r1 = ROUNDUP(v, 1)
    r2 = ROUNDDOWN(r1, -1)
    out.append((f"{f(f'=ROUNDDOWN(ROUNDUP({v}, 1), -1)')} returns:", num(r2),
                [num(ROUNDUP(r1, -1)), num(r1), num(ROUND(v, -1)), num(ROUNDDOWN(v, 0))],
                f"Inside first: ROUNDUP({v},1) = {num(r1)}; then ROUNDDOWN to tens (−1) = {num(r2)}."))
    d0 = dt.date(2023 + rng.randint(0, 2), rng.randint(1, 12), rng.randint(1, 28))
    m = rng.choice([-4, -3, 3, 5])
    out.append((f"Which function returns the date {abs(m)} months {'before' if m < 0 else 'after'} {D(d0)}?",
                f'=EDATE("{D(d0)}", {m})', [f"=EDATE({D(d0)}, {m})", f'=EOMONTH("{D(d0)}", {m})', f'=EDATE("{D(d0)}", {-m})', f"=EOMONTH({D(d0)}, {m})"],
                "EDATE moves by whole months; a typed date must be in quotes (or use DATE()); EOMONTH gives the month's last day."))
    nm2 = rng.choice(NAMES)
    out.append((f"Which formula extracts the last name of “{nm2}”, which is “{nm2.split(' ', 1)[1]}”?",
                f'=RIGHT("{nm2}", LEN("{nm2}") - FIND(" ", "{nm2}"))',
                [f'=LEFT("{nm2}", FIND(" ", "{nm2}") - 1)', f'=RIGHT("{nm2}", FIND(" ", "{nm2}"))', f'=LEFT("{nm2}", FIND(" ", "{nm2}"))', f'=MID("{nm2}", 1, FIND(" ", "{nm2}"))'],
                "Characters after the space = total length − position of the space."))
    out.append(("Which formula joins the names in A1 and B1 with a space between them?", '=A1 & " " & B1',
                ["=A1 & B1", '=CONCATENATE(A1, B1)', '=COMBINE(A1, " ", B1)', '=A1 & "" & B1'], "& joins text; \" \" adds the space (CONCATENATE(A1,\" \",B1) also works)."))
    neg = rng.choice([-2.3, -5.7, -0.4, -8.5])
    out.append((f"{f(f'=INT({neg})')} returns:", num(INT(neg)), [num(ROUNDDOWN(neg, 0)), num(ROUND(neg, 0)) if num(ROUND(neg, 0)) != num(INT(neg)) else "0", num(-neg), "#NUM!"],
                "INT always rounds DOWN to the lower integer, so negatives move away from zero (ROUNDDOWN moves towards zero)."))
    wd = dt.date(2026, rng.randint(1, 12), rng.randint(1, 28))
    out.append((f"{f(f'=WEEKDAY(DATE({wd.year},{wd.month},{wd.day}))')} returns (default type; the date is a {wd.strftime('%A')}):", str(WEEKDAY(wd)),
                [str(wd.isoweekday()) if wd.isoweekday() != WEEKDAY(wd) else "0", str((WEEKDAY(wd) % 7) + 1), wd.strftime("%A"), "8"],
                "Default WEEKDAY: Sunday = 1 … Saturday = 7."))
    pr = rng.choice(["data ANALYTICS", "sri lanka", "UNIVERSITY of colombo"])
    out.append((f"{f(f'=PROPER(\"{pr}\")')} returns:", PROPER(pr), [pr.upper(), pr.lower(), pr.capitalize(), PROPER(pr).replace(' ', '')],
                "PROPER capitalises the first letter of each word and lowers the rest."))
    return out


def mcq_q1(rng):
    pool = mcq_pool(rng)
    rng.shuffle(pool)
    parts = []
    for n, (q, right, wrong, why) in enumerate(pool[:10], 1):
        opts = [right] + [w for w in dict.fromkeys(wrong) if w != right][:4]
        assert len(opts) >= 4 and len(set(opts)) == len(opts), (q, opts)
        rng.shuffle(opts)
        a = opts.index(right)
        show = lambda o: f(o) if o.startswith("=") else esc(o)
        parts.append(dict(label=f"{n}.", text=q, marks=2, mcq=[show(o) for o in opts],
                          ans=f"<b>({LET[a]})</b> {show(right)} — {esc(why)}"))
    return dict(title="Question 1 – Multiple choice", marks=20, intro="Underline the correct answer. Each question carries 2 marks.", parts=parts)


# ---------- Q2: table tasks ----------
FN = ["Emily", "Jordan", "Zack", "James", "Matt", "John", "Max", "Bill", "Sara", "Nadia", "Kevin", "Priya", "Omar", "Lucy"]
DEPTS = ["Sales", "HR", "Finance", "IT"]


def table_html(head, rows, cols="ABCDEFGHIJ"):
    h = "<table class='t'><tr><th></th>" + "".join(f"<th>{cols[i]}</th>" for i in range(len(head))) + "</tr>"
    h += "<tr><th>1</th>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    for r, row in enumerate(rows, 2):
        h += f"<tr><th>{r}</th>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>"
    return h + "</table>"


def q2(rng, no):
    deps = rng.sample(DEPTS, 3)
    names = rng.sample(FN, 8)
    rows = []
    for i, n in enumerate(names):
        lvl = "Senior" if i % 2 else "Junior"
        sal = rng.randrange(25, 50) * 1000 + (5000 if lvl == "Senior" else 0)
        rows.append([rng.randint(10, 99), n, rng.randint(22, 35), deps[i % 3], sal, lvl])
    rng.shuffle(rows)
    T = rng.choice([35000, 40000, 45000])
    tname = rng.choice(["Employee_Information", "Staff_Details", "Emp_Data"])
    filt = [r for r in rows if r[5] == "Senior" and r[4] > T]
    avg_age = {d: sum(r[2] for r in rows if r[3] == d) / sum(1 for r in rows if r[3] == d) for d in deps}
    two = {(d, l): [r[4] for r in rows if r[3] == d and r[5] == l] for d in deps for l in ("Junior", "Senior")}
    cell = lambda v: f"{sum(v)/len(v):,.2f}" if v else "(blank)"
    return dict(title="Question 2 – Tables, slicers, filters and pivot tables", marks=20,
                intro="Enter the dataset into Excel with the same cell references.<br>" + table_html(["ID Number", "Name", "Age", "Department", "Salary", "Level"], rows),
                parts=[
        dict(label="i.", text=f"Convert the data into a table and rename the table as “{tname}”.", marks=2, lines=3,
             ans=f"Click any cell in A1:F9 → <b>Insert ▸ Table</b> (Ctrl+T), tick ‘My table has headers’ → OK. <b>Table Design ▸ Table Name</b>: type {tname}."),
        dict(label="ii.", text="Insert a slicer for “Department” to filter the table.", marks=3, lines=3,
             ans="Click in the table → <b>Table Design ▸ Insert Slicer</b> → tick Department → OK. Clicking a department button filters the table."),
        dict(label="iii.", text=f"Filter the rows where Level is Senior and Salary is greater than {T:,}. Write down the names of the rows shown.", marks=5, lines=4,
             ans=f"Level filter: tick only Senior. Salary filter: <b>Number Filters ▸ Greater Than</b> {T}. Rows shown: <b>{', '.join(r[1] for r in filt) or 'none'}</b>."),
        dict(label="iv.", text="Create a pivot table to calculate the average Age for each Department. Write down the values.", marks=5, lines=5,
             ans="<b>Insert ▸ PivotTable</b> → Rows: Department; Values: Age → Value Field Settings ▸ <b>Average</b>.<br>" +
                 ", ".join(f"{d}: <b>{avg_age[d]:.2f}</b>" for d in sorted(deps))),
        dict(label="v.", text="Create a two-way table of the average Salary for each combination of Department and Level.", marks=5, lines=7,
             ans="PivotTable: Rows Department, Columns Level, Values Salary (Average)." +
                 "<table class='t'><tr><th>Department</th><th>Junior</th><th>Senior</th></tr>" +
                 "".join(f"<tr><td>{d}</td><td>{cell(two[(d,'Junior')])}</td><td>{cell(two[(d,'Senior')])}</td></tr>" for d in sorted(deps)) + "</table>"),
    ])


# ---------- Q3: product table ----------
def q3(rng, no):
    for _ in range(200):
        r = _q3(rng, no)
        if r: return r
    raise RuntimeError("q3")


def _q3(rng, no):
    prods, brands = ["Bulb", "Neon", "Spot"], rng.sample(["Horizon", "Saturn", "Sunbeam", "Orion", "Lumo"], 3)
    rows = []
    for i in range(10):
        p = prods[i % 3] if i < 9 else rng.choice(prods)
        cost = rng.choice([0.2, 0.5, 0.8, 1.25, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0, 4.5, 5.0])
        box, stock = rng.choice([3, 4, 10, 15, 20, 25, 40]), rng.randint(0, 6)
        rows.append([p, rng.choice([25, 50, 60, 80, 100, 200]), rng.choice([900, 1000, 2000, 3000, 5000]), brands[rng.randrange(3)], cost, box, stock, cost * box * stock])
    rng.shuffle(rows)
    show = [[r[0], r[1], r[2], r[3], f"{r[4]:.2f}", r[5], r[6], f"{r[7]:.2f}"] for r in rows]
    P = rng.choice(prods); B = rng.choice(brands); P2 = rng.choice([p for p in prods if p != P]); L = rng.choice([1000, 2000])
    aw = [r[1] for r in rows if r[0] == P]
    cb = sum(1 for r in rows if r[3] == B)
    sb = sum(r[6] for r in rows if r[0] == P2 and r[2] >= L)
    if not aw or cb == 0 or sb == 0 or len({r[3] for r in rows}) < 3:
        return None
    lo, hi = rng.choice([(2, 4), (1.5, 3)])
    d1, d2 = rng.choice([(5, 10), (10, 15), (5, 8)])
    c2 = rows[0][4]
    disc = 0 if c2 < lo else (d1 if c2 <= hi else d2)
    nc = c2 * (1 - disc / 100)
    freq = {b: sum(1 for r in rows if r[3] == b) for b in brands}
    return dict(title="Question 3 – Functions on a product table", marks=30,
                intro="Enter the Product Details into Excel (Stock Value = Unit Cost × Box Quantity × Boxes In Stock). Write the function you use <b>and</b> its result. Use correct cell references.<br>" +
                      table_html(["Product", "Wattage", "Life Hours", "Brand", "Unit Cost $", "Box Quantity", "Boxes In Stock", "Stock Value $"], show),
                parts=[
        dict(label="i.", text=f"Calculate the average Wattage of the product “{P}”.", marks=5, lines=3,
             ans=f"{f(f'=AVERAGEIF(A2:A11,\"{P}\",B2:B11)')} = <b>{sum(aw)/len(aw):.2f}</b> (values {', '.join(map(str, aw))})"),
        dict(label="ii.", text=f"Calculate the total number of {B} brand products.", marks=5, lines=3,
             ans=f"{f(f'=COUNTIF(D2:D11,\"{B}\")')} = <b>{cb}</b>"),
        dict(label="iii.", text=f"Calculate the total Boxes In Stock for product “{P2}” with Life Hours greater than or equal to {L}.", marks=6, lines=3,
             ans=f"{f(f'=SUMIFS(G2:G11,A2:A11,\"{P2}\",C2:C11,\">={L}\")')} = <b>{sb}</b>"),
        dict(label="iv.", text=f"Create a new column “New Unit Cost” (column I) giving the unit cost after this discount. Write the function and answer for the first data row only.<br>"
             f"<table class='t'><tr><th>Unit Cost $</th><th>Discount</th></tr><tr><td>&lt; {lo}</td><td>0% (no discount)</td></tr><tr><td>[{lo}, {hi}]</td><td>{d1}%</td></tr><tr><td>&gt; {hi}</td><td>{d2}%</td></tr></table>",
             marks=6, lines=5,
             ans=f"{f(f'=IF(E2<{lo},E2,IF(E2<={hi},E2*(1-{d1}%),E2*(1-{d2}%)))')}<br>Row 2: unit cost {c2:.2f} → discount {disc}% → <b>{nc:.4g}</b>"),
        dict(label="v.", text="Create a frequency distribution table for Brand (write the function used for each frequency), then sketch a pie chart showing percentages and comment on it.", marks=8, lines=10,
             ans="<table class='t'><tr><th>Brand</th><th>Function</th><th>Frequency</th><th>%</th></tr>" +
                 "".join(f"<tr><td>{b}</td><td>{f(f'=COUNTIF($D$2:$D$11,\"{b}\")')}</td><td>{freq[b]}</td><td>{freq[b]*10}%</td></tr>" for b in brands) +
                 f"<tr><td>Total</td><td>{f('=SUM(...)')}</td><td>10</td><td>100%</td></tr></table>"
                 f"Pie: Insert ▸ Pie, Data Labels ▸ Percentage. Insight: {' and '.join(k for k in brands if freq[k] == max(freq.values()))} has the largest share ({max(freq.values())*10}%); "
                 f"{' and '.join(k for k in brands if freq[k] == min(freq.values()))} the smallest ({min(freq.values())*10}%)."),
    ])


# ---------- Q4: student table ----------
FIRST_F = ["Kate", "Meg", "Selena", "Elizabeth", "Anne", "Nethmi", "Hiruni", "Rose"]
FIRST_M = ["Jeff", "Jon", "Shane", "Adam", "Mason", "Dinesh", "Ravi", "Leo"]
LAST = ["Garden", "Bezos", "James", "Perth", "Thomas", "Williams", "Seekar", "Jones", "Omega", "Penny", "Silva", "Mendis"]


def q4(rng, no):
    rows = []
    for i in range(10):
        g = "F" if i % 2 == 0 else "M"
        fn = rng.choice(FIRST_F if g == "F" else FIRST_M)
        while any(r[0] == fn for r in rows):
            fn = rng.choice(FIRST_F if g == "F" else FIRST_M)
        bd = dt.date(rng.randint(1990, 2006), rng.randint(1, 12), rng.randint(1, 28))
        rows.append([fn, rng.choice(LAST), g, round(rng.uniform(43, 75), 1), bd])
    rng.shuffle(rows)
    ref = dt.date(2024 + no % 3, rng.choice([3, 6, 9, 12]), rng.choice([1, 15, 30]))
    ages = [DATEDIF_Y(r[4], ref) for r in rows]
    ok = [A for A in range(20, 31) if any(r[2] == "M" and a > A for r, a in zip(rows, ages)) and any(r[2] == "F" and a > A for r, a in zip(rows, ages))
          and any(r[2] == "M" and a <= A for r, a in zip(rows, ages))]
    A = rng.choice(ok)
    male_old = sum(1 for r, a in zip(rows, ages) if r[2] == "M" and a > A)
    wm = sum(r[3] for r, a in zip(rows, ages) if r[2] == "M" and a > A)
    wf = sum(r[3] for r, a in zip(rows, ages) if r[2] == "F" and a > A)
    r0 = rows[0]
    title = "Mr. " if r0[2] == "M" else "Miss. "
    show = [[r[0], r[1], r[2], r[3], D(r[4])] for r in rows]
    return dict(title="Question 4 – Text and date functions", marks=30,
                intro="Enter the Student Details (Birth date in YYYY/MM/DD) into Excel. Write the function you use <b>and</b> its result.<br>" +
                      table_html(["First Name", "Last Name", "Gender", "Weight (kg)", "Birth date"], show),
                parts=[
        dict(label="i.", text="Obtain the full name with the title: “Mr.” for males and “Miss.” for females (function for the first data row is enough).", marks=6, lines=4,
             ans=f"{f('=IF(C2=\"M\",\"Mr. \",\"Miss. \")&A2&\" \"&B2')} → <b>{title}{r0[0]} {r0[1]}</b>"),
        dict(label="ii.", text=f"Obtain the last name with the initial, e.g. “{r0[0][0]}. {r0[1]}” for the first student.", marks=6, lines=4,
             ans=f"{f('=LEFT(A2,1)&\". \"&B2')} → <b>{r0[0][0]}. {r0[1]}</b>"),
        dict(label="iii.", text=f"Calculate each student’s age in complete years on {D(ref)} (new column F, “Age”).", marks=6, lines=5,
             ans=f"{f(f'=DATEDIF(E2,DATE({ref.year},{ref.month},{ref.day}),\"y\")')} and fill down. Ages: <b>{', '.join(f'{r[0]} {a}' for r, a in zip(rows, ages))}</b>.<br>"
                 "DATEDIF counts a year only once the birthday has been reached."),
        dict(label="iv.", text=f"Calculate the number of male students older than {A} years (use the Age column).", marks=5, lines=3,
             ans=f"{f(f'=COUNTIFS(C2:C11,\"M\",F2:F11,\">{A}\")')} = <b>{male_old}</b>"),
        dict(label="v.", text=f"Calculate the total weight of male students and of female students who are older than {A} years.", marks=7, lines=5,
             ans=f"Males: {f(f'=SUMIFS(D2:D11,C2:C11,\"M\",F2:F11,\">{A}\")')} = <b>{wm:.1f}</b><br>"
                 f"Females: {f(f'=SUMIFS(D2:D11,C2:C11,\"F\",F2:F11,\">{A}\")')} = <b>{wf:.1f}</b>"),
    ])


def paper(no):
    rng = random.Random(f"DA1005-mock-{no}")
    return dict(code=CODE, title=TITLE, no=no, style="2024-style: 4 questions, answer all", hours="Two (02) hours",
                instructions=["Answer ALL questions. Total 100 marks.", "Enter each dataset into Excel with exactly the cell references given.",
                              "Write both the function and its result in the space provided; functions need correct cell references for full marks.",
                              "Save your workbook as “Mock_Index_Number” (practice the real exam's saving instructions)."],
                questions=[mcq_q1(rng), q2(rng, no), q3(rng, no), q4(rng, no)])


if __name__ == "__main__":
    for no in range(1, 6):
        print(build(paper(no), QDIR, ADIR))
