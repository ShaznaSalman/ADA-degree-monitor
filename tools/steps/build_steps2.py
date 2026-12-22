"""Build data/steps2.js: step-by-step do-along guides for the re-sit subjects DA1002 (counting and probability)
and DA1005 (Excel functions). Same format as data/steps.js (DA1013): [[answer]] marks a blank.
Every number is computed here; Excel results follow Excel's own rules. Usage: python tools/steps/build_steps2.py"""
import json, math, hashlib, pathlib, datetime as dt
from fractions import Fraction as F

P, C, fact = math.perm, math.comb, math.factorial
f4 = lambda x: f"{x:.4f}"
def T(subj, title, when, rule, why, wq, ws, yq, ys):
    return {"id": "st" + hashlib.sha1(f"{subj}|{title}".encode()).hexdigest()[:8], "title": title, "when": when, "rule": rule, "why": why,
            "worked": {"q": wq, "steps": ws}, "turn": {"q": yq, "steps": ys}}

# ============================== DA1002 ==============================
S = "DA1002"
def arr(word):
    cnt = {c: word.count(c) for c in dict.fromkeys(word)}; reps = {c: n for c, n in cnt.items() if n > 1}
    den = math.prod(fact(n) for n in reps.values())
    return [f"Count the letters: n = [[{len(word)}]].", f"Repeated letters: {', '.join(f'{c} × {n}' for c, n in reps.items())}.",
            f"n!/({' '.join(f'{n}!' for n in reps.values())}) = {fact(len(word)):,}/{den} = [[{fact(len(word)) // den:,}]]"]
D02 = [("Counting", [
  T(S, "Arrangements with repeated letters", "“how many ways can the letters of … be arranged”.",
    "n objects with p, q, r … alike: n!/(p! q! r! …).",
    "Swapping two identical letters gives the same word, so n! counts each word p! q! … times – dividing removes those repeats.",
    "Arrange the letters of STATISTICS.", arr("STATISTICS"), "Arrange the letters of COMMITTEE.", arr("COMMITTEE")),
  T(S, "Circular arrangements", "“round table”, “in a ring”, “bracelet / key ring”.",
    "Ring: (n − 1)!.  Ring that can be turned over (bracelet): (n − 1)!/2.",
    "In a ring only the positions relative to each other matter, so fix one person and arrange the other n − 1. A bracelet looks the same flipped, so each order equals its mirror image – divide by 2.",
    "6 people sit at a round table.", ["Ring of n = 6: fix one person.", f"(n − 1)! = 5! = [[{fact(5)}]]"],
    "7 different beads on a bracelet.", ["Ring of n = 7 that can be flipped.", f"(n − 1)!/2 = 6!/2 = [[{fact(6)//2}]]"]),
  T(S, "Permutation or combination?", "choosing r from n – ask: does the ORDER (or the post) matter?",
    "Order matters: ⁿPᵣ = n!/(n − r)!.  Order does not matter: ⁿCᵣ = n!/(r!(n − r)!).",
    "Every group of r appears r! times among the ordered lists (AB and BA), so ⁿCᵣ = ⁿPᵣ/r!.",
    "A president, vice president and secretary from 10 members.",
    ["Different posts → order matters → [[permutation]].", f"¹⁰P₃ = 10 × 9 × 8 = [[{P(10, 3)}]]"],
    "A committee of 3 from 10 members.", ["Same role for all → order does not matter → [[combination]].", f"¹⁰C₃ = ¹⁰P₃/3! = 720/6 = [[{C(10, 3)}]]"]),
  T(S, "Choosing from two groups", "“a team of x men and y women”, “2 red and 3 blue”.",
    "Choose from each group separately, then MULTIPLY: ᵃCₓ × ᵇCᵧ.",
    "Multiplication rule: every choice from the first group can be paired with every choice from the second.",
    "5 men and 4 women: choose 2 men and 2 women.", [f"Men: ⁵C₂ = [[{C(5, 2)}]]; women: ⁴C₂ = [[{C(4, 2)}]].", f"Total = 10 × 6 = [[{C(5,2)*C(4,2)}]]"],
    "6 men and 5 women: choose 3 men and 2 women.", [f"Men: ⁶C₃ = [[{C(6, 3)}]]; women: ⁵C₂ = [[{C(5, 2)}]].", f"Total = [[{C(6,3)*C(5,2)}]]"]),
  T(S, "“At least one” – use the complement", "“at least one woman / one defective”.",
    "At least one = total − none.",
    "Counting 1, 2, 3 … separately is long; “none” is a single easy count, and total − none leaves exactly the groups with at least one.",
    "A committee of 3 from 5 men and 4 women with at least one woman.",
    [f"Total: ⁹C₃ = [[{C(9, 3)}]].", f"No women (all men): ⁵C₃ = [[{C(5, 3)}]].", f"At least one woman = 84 − 10 = [[{C(9,3)-C(5,3)}]]"],
    "Choose 4 from 6 boys and 5 girls with at least one girl.",
    [f"Total: ¹¹C₄ = [[{C(11, 4)}]].", f"No girls: ⁶C₄ = [[{C(6, 4)}]].", f"At least one girl = [[{C(11,4)-C(6,4)}]]"]),
]), ("Sets and events", [
  T(S, "Venn diagram counts", "two overlapping groups: “both”, “either”, “neither”, “only”.",
    "n(A ∪ B) = n(A) + n(B) − n(A ∩ B);  neither = total − n(A ∪ B);  A only = n(A) − n(A ∩ B).",
    "People in both groups are counted once in A and again in B, so the overlap is subtracted once.",
    "60 students: 25 French, 30 German, 10 both.",
    ["Union = 25 + 30 − 10 = [[45]].", "Neither = 60 − 45 = [[15]]; P(neither) = 15/60 = [[0.25]].", "French only = 25 − 10 = [[15]]."],
    "80 students: 35 French, 30 German, 12 both.",
    ["Union = 35 + 30 − 12 = [[53]].", f"Neither = 80 − 53 = [[27]]; P(neither) = [[{f4(27/80)}]].", "German only = 30 − 12 = [[18]]."]),
  T(S, "Addition rule and mutually exclusive events", "“A or B”, P(A ∪ B).",
    "P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Mutually exclusive ⇔ P(A ∩ B) = 0 (then just add).",
    "Same idea as the Venn diagram: the overlap would otherwise be counted twice.",
    "P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.2.", ["Mutually exclusive? P(A ∩ B) ≠ 0, so [[no]].", "P(A ∪ B) = 0.5 + 0.4 − 0.2 = [[0.7]]", "P(neither) = 1 − 0.7 = [[0.3]]"],
    "P(A) = 0.45, P(B) = 0.35, P(A ∩ B) = 0.15.", ["Mutually exclusive? [[no]].", "P(A ∪ B) = [[0.65]]", "P(neither) = [[0.35]]"]),
]), ("Probability rules", [
  T(S, "Conditional probability and independence", "“given that”, “if it is known that”; “are A and B independent?”.",
    "P(A | B) = P(A ∩ B)/P(B).  Independent ⇔ P(A | B) = P(A) ⇔ P(A ∩ B) = P(A)P(B).",
    "Knowing B happened shrinks the sample space to B; the chance of A is the part of B that is also A.",
    "P(A ∩ B) = 0.2, P(B) = 0.5, P(A) = 0.3.", ["P(A | B) = 0.2/0.5 = [[0.4]].", "Compare with P(A) = 0.3: they differ, so A and B are [[not independent]]."],
    "P(A ∩ B) = 0.12, P(B) = 0.4, P(A) = 0.3.", ["P(A | B) = 0.12/0.4 = [[0.3]].", "Equal to P(A), so A and B are [[independent]]."]),
  T(S, "Drawing without replacement", "“two are drawn without replacement”, “one after the other”.",
    "P(A ∩ B) = P(A) × P(B | A): the second fraction has one fewer item in the top and bottom.",
    "After the first draw the bag has changed, so the second probability is conditional on the first.",
    "Two cards from a pack of 52. P(both aces)?", ["1st ace: [[4/52]]; 2nd ace given the first: [[3/51]].", f"P = 4/52 × 3/51 = [[{f4(4/52*3/51)}]]"],
    "5 red and 3 blue balls; two drawn without replacement. P(both red)?", ["1st red: [[5/8]]; 2nd red: [[4/7]].", f"P = [[{f4(5/8*4/7)}]]"]),
  T(S, "Total probability and Bayes' theorem", "several sources (machines, groups) + “given that it was defective / tested positive, find the chance it came from …”.",
    "P(D) = Σ P(Bᵢ)P(D | Bᵢ);  P(Bⱼ | D) = P(Bⱼ)P(D | Bⱼ)/P(D).",
    "Total probability adds every branch of the tree that ends in D; Bayes asks what share of that total came through branch j.",
    "Machines A, B, C make 50%, 30%, 20% with defect rates 2%, 3%, 5%. Given a defective item, P(from A)?",
    ["Branches: 0.5×0.02 = [[0.010]], 0.3×0.03 = [[0.009]], 0.2×0.05 = [[0.010]].", "P(D) = [[0.029]].", f"P(A | D) = 0.010/0.029 = [[{f4(0.010/0.029)}]]"],
    "1% have a disease; the test detects 95% and gives 10% false positives. P(disease | positive)?",
    ["Branches: 0.01×0.95 = [[0.0095]], 0.99×0.10 = [[0.099]].", f"P(+) = [[{f4(0.0095+0.099)}]].", f"P(D | +) = 0.0095/0.1085 = [[{f4(0.0095/0.1085)}]]"]),
])]

# ============================== DA1005 ==============================
S = "DA1005"
def days(a, b): return (dt.date(*b) - dt.date(*a)).days
def eom(y, m, n):
    m2 = m + n; y2 = y + (m2 - 1) // 12; m2 = (m2 - 1) % 12 + 1
    nxt = dt.date(y2 + (m2 == 12), m2 % 12 + 1, 1); return (nxt - dt.timedelta(days=1)).strftime("%Y/%m/%d")
def datedif_y(a, b): y = b[0] - a[0]; return y - ((b[1], b[2]) < (a[1], a[2]))
wd = lambda y, m, d: dt.date(y, m, d).isoweekday() % 7 + 1
data = "A2:A7 = M, F, F, M, F, M and B2:B7 = 70, 85, 60, 90, 75, 55"
D05 = [("Formulas and references", [
  T(S, "Copying formulas: relative and absolute ($) references", "“the formula in C1 is copied to …”, “what does the cell contain?”.",
    "A $ freezes the part right after it. A1 both move · $A$1 nothing moves · A$1 row fixed · $A1 column fixed. Count how many columns right and rows down you copy.",
    "Excel stores a relative reference as “so many cells away”, so it shifts with the copy; $ turns that part into a fixed address (F4 cycles the four forms).",
    "C1 contains =A1*$B$1. It is copied to C4.", ["Move: 0 columns, [[3]] rows down.", "A1 is relative → [[A4]]; $B$1 is absolute → stays.", "C4 contains [[=A4*$B$1]]"],
    "D2 contains =$A2*B$1. It is copied to F5.", ["Move: [[2]] columns right, [[3]] rows down.", "$A2: column fixed, row moves → [[$A5]]. B$1: column moves, row fixed → [[D$1]].", "F5 contains [[=$A5*D$1]]"]),
]), ("Logical and conditional functions", [
  T(S, "IF and nested IF", "=IF(test, if_true, if_false), grades from marks.",
    "Nested IF tests from one end (highest mark first); the FIRST true test wins and the rest are skipped.",
    "Each IF only runs its inner IF when its own test is FALSE, so the order of the tests matters.",
    'E2 = 62. =IF(E2>=75,"A",IF(E2>=50,"B",IF(E2>=30,"C","D")))', ["62>=75 is [[FALSE]] → go inside.", "62>=50 is [[TRUE]] → stop.", "Result: [[B]]"],
    'E2 = 28, same formula.', ["28>=75 is [[FALSE]], then 28>=50 is [[FALSE]].", "28>=30 is [[FALSE]].", "Result: [[D]]"]),
  T(S, "AND, OR inside IF", "two conditions: “both” → AND, “either” → OR.",
    "AND is TRUE only if every test is TRUE; OR is TRUE if any test is TRUE; NOT flips TRUE/FALSE.",
    "AND/OR return one TRUE/FALSE, which IF then uses as its test.",
    'B2 = 20, C2 = "N". =IF(AND(B2>=18,C2="Y"),"OK","No")', ["B2>=18 is [[TRUE]]; C2=\"Y\" is [[FALSE]].", "AND(TRUE, FALSE) = [[FALSE]].", "Result: [[No]]"],
    'B2 = 16, C2 = "Y". =IF(OR(B2>=18,C2="Y"),"OK","No")', ["B2>=18 is [[FALSE]]; C2=\"Y\" is [[TRUE]].", "OR(FALSE, TRUE) = [[TRUE]].", "Result: [[OK]]"]),
  T(S, "COUNTIF, SUMIF, AVERAGEIF, COUNTIFS", "count / add / average only the rows that meet a condition.",
    "=COUNTIF(range, crit) · =SUMIF(range, crit, sum_range) · =AVERAGEIF(range, crit, avg_range) · =COUNTIFS(r1, c1, r2, c2) – conditions in quotes: \">70\", \"F\".",
    "The criteria range picks the rows; the sum/average range says which numbers to use from those rows. In the IFS versions every condition must hold.",
    f"{data}. Find =COUNTIF(B2:B7,\">70\") and =SUMIF(A2:A7,\"F\",B2:B7).", ["Scores above 70: 85, 90, 75 → COUNTIF = [[3]].", "F rows: 85, 60, 75 → SUMIF = [[220]]."],
    f"Same data. Find =AVERAGEIF(A2:A7,\"M\",B2:B7) and =COUNTIFS(A2:A7,\"F\",B2:B7,\">=70\").",
    ["M scores: 70, 90, 55 → sum [[215]].", f"AVERAGEIF = 215/3 = [[{215/3:.2f}]].", "F and ≥ 70: 85, 75 → COUNTIFS = [[2]]."]),
]), ("Text functions", [
  T(S, "LEN, LEFT, RIGHT, MID", "take part of a text, or count its characters.",
    "LEN(t) counts every character (spaces too) · LEFT(t, n) / RIGHT(t, n) take n from the start / end · MID(t, start, n) starts AT position start.",
    "Number the characters 1, 2, 3 … first; then every answer is just reading positions.",
    'Text "Statistics".', ["=LEN(\"Statistics\") = [[10]].", "=LEFT(\"Statistics\",4) = [[Stat]].", "S1 t2 a3 t4 i5 s6 → =MID(\"Statistics\",5,3) = [[ist]]."],
    'Text "Analytics".', ["=LEN(\"Analytics\") = [[9]].", "=RIGHT(\"Analytics\",3) = [[ics]].", "=MID(\"Analytics\",3,4) = [[alyt]]."]),
  T(S, "FIND vs SEARCH", "position of a letter or word inside a text.",
    "FIND is case-sensitive; SEARCH ignores case. Both give the position of the FIRST match (spaces count), or #VALUE! if none.",
    "“a” and “A” are different characters to FIND but the same to SEARCH.",
    'Text "Data Analytics".', ["=FIND(\"A\",\"Data Analytics\"): \"Data \" is 5 characters → [[6]].", "=SEARCH(\"A\",\"Data Analytics\"): the lower-case a at position 2 counts → [[2]]."],
    'Text "Marco Alan Jones".', ["=FIND(\"a\",…) = [[2]].", "=FIND(\"A\",…) = [[7]].", "=SEARCH(\"j\",…) = [[12]]."]),
  T(S, "SUBSTITUTE vs REPLACE", "swap text by what it IS (SUBSTITUTE) or by WHERE it is (REPLACE).",
    "SUBSTITUTE(t, old, new, [n]) – every match, or only the n-th (case-sensitive). REPLACE(t, start, num, new) – remove num characters from start and put new there.",
    "SUBSTITUTE searches for text; REPLACE just counts positions.",
    'Text "Statistics" and "ABCDEFGH".', ["=SUBSTITUTE(\"Statistics\",\"t\",\"#\") = [[S#a#is#ics]].", "=SUBSTITUTE(\"Statistics\",\"t\",\"#\",2) = [[Sta#istics]].", "=REPLACE(\"ABCDEFGH\",3,2,\"xy\") = [[ABxyEFGH]]."],
    'Text "Committee" and "2026-DA-1005".', ["=SUBSTITUTE(\"Committee\",\"e\",\"#\") = [[Committ##]].", "=SUBSTITUTE(\"Committee\",\"m\",\"#\",2) = [[Com#ittee]].", "=REPLACE(\"2026-DA-1005\",6,2,\"ST\") = [[2026-ST-1005]]."]),
]), ("Number and rounding functions", [
  T(S, "ROUND, ROUNDUP, ROUNDDOWN, INT", "round to d decimal places (negative d: tens, hundreds).",
    "ROUND: normal · ROUNDUP: always AWAY from zero · ROUNDDOWN: always TOWARDS zero · INT: down to the integer below (−2.3 → −3).",
    "For negatives, “up” in ROUNDUP means away from zero (−2.31 → −2.4), while INT always goes down the number line.",
    "x = 1234.5678.", ["=ROUND(x,2) = [[1234.57]].", "=ROUNDUP(x,1) = [[1234.6]].", "=ROUNDDOWN(x,0) = [[1234]].", "=ROUND(x,-2) = [[1200]]."],
    "Four formulas.", ["=ROUND(867.456,1) = [[867.5]].", "=ROUNDUP(−2.31,1) = [[−2.4]].", "=ROUNDDOWN(−2.39,1) = [[−2.3]].", "=INT(−2.3) = [[−3]]."]),
  T(S, "CEILING and FLOOR", "round to a MULTIPLE (5, 10, 100 …).",
    "CEILING(x, m): up to the next multiple of m · FLOOR(x, m): down to a multiple of m.",
    "Useful for prices and packs: CEILING(334.4, 100) is 400, while ROUND(334.4, −2) is 300.",
    "Three formulas.", ["=CEILING(23,5) = [[25]].", "=FLOOR(47,5) = [[45]].", "=CEILING(334.4,100) = [[400]]."],
    "Three formulas.", ["=CEILING(151.7,100) = [[200]].", "=FLOOR(89,10) = [[80]].", "=CEILING(40,30) = [[60]]."]),
]), ("Date functions", [
  T(S, "Dates: subtract, DATEDIF, EOMONTH, WEEKDAY", "days between dates, age in years, month ends, day of the week.",
    "A date is a serial number of days, so end − start = days. DATEDIF(start, end, \"y\") = complete years · EOMONTH(start, n) = last day of the month n months away · WEEKDAY(date): Sunday = 1 … Saturday = 7.",
    "Because dates are just day counts, subtraction works; DATEDIF only counts a year once the birthday has passed.",
    "Four formulas.", [f"=DATE(2024,3,30)−DATE(2024,1,1) = [[{days((2024,1,1),(2024,3,30))}]] days.",
                       f"=DATEDIF(DATE(1996,6,7),DATE(2024,3,30),\"y\") = [[{datedif_y((1996,6,7),(2024,3,30))}]] (birthday not reached yet).",
                       f"=EOMONTH(\"2024/01/05\",1) = [[{eom(2024,1,1)}]] (leap year).", f"=WEEKDAY(\"2024/03/30\") = [[{wd(2024,3,30)}]] (a Saturday)."],
    "Four formulas.", [f"=DATE(2026,12,22)−DATE(2026,9,1) = [[{days((2026,9,1),(2026,12,22))}]] days.",
                       f"=DATEDIF(DATE(2000,9,20),DATE(2026,12,22),\"y\") = [[{datedif_y((2000,9,20),(2026,12,22))}]].",
                       f"=EOMONTH(\"2026/03/10\",0) = [[{eom(2026,3,0)}]].", f"=WEEKDAY(\"2026/12/22\") = [[{wd(2026,12,22)}]] (a Tuesday)."]),
])]

out = [{"subject": "DA1002", "lessons": [{"title": t, "types": ty} for t, ty in D02]},
       {"subject": "DA1005", "lessons": [{"title": t, "types": ty} for t, ty in D05]}]
ids = [t["id"] for s in out for l in s["lessons"] for t in l["types"]]; assert len(ids) == len(set(ids))
for s in out:
    for l in s["lessons"]:
        for t in l["types"]:
            for part in ("worked", "turn"): assert any("[[" in x for x in t[part]["steps"]), t["title"]
p = pathlib.Path(__file__).resolve().parents[2] / "data" / "steps2.js"
p.write_text("// generated by tools/steps/build_steps2.py\nwindow.STEPS_MORE = " + json.dumps(out, ensure_ascii=False) + ";\n", encoding="utf-8")
print(p.name, {s["subject"]: sum(len(l["types"]) for l in s["lessons"]) for s in out})
