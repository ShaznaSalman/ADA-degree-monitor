"""DA1002 Concepts in Probability – 5 mock papers. Every answer is computed here (exact fractions)."""
import random
from fractions import Fraction as F
from math import comb, factorial, perm, gcd
from collections import Counter
from common import *

CODE, TITLE = "DA1002", "Concepts in Probability"
BASE = ROOT / "1st year/Semester 1/Part 2/DA1002 - Concepts of Probability/09 Exam Practice"
QDIR, ADIR = BASE / "Questions/2 Mock Papers", BASE / "Answers/2 Mock Papers"


def fr(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator} = {float(x):.4f}" if x.denominator != 1 else f"{x.numerator}"


def fq(a, b):
    """a/b shown raw, then reduced (if different), then 4 d.p."""
    x = F(a, b)
    red = f" = {x.numerator}/{x.denominator}" if (x.numerator, x.denominator) != (a, b) else ""
    return f"{a}/{b}{red} = <b>{float(x):.4f}</b>"


def fs(x):  # fraction only
    x = F(x)
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


REPEAT = ["STATISTICS", "PROBABILITY", "COLOMBO", "ASSESSMENT", "MISSISSIPPI", "EXCELLENCE", "COMMITTEE", "SUCCESS", "REFERENCE", "BANANAS"]
DISTINCT = ["LEADING", "ORANGE", "PLANET", "FRIDAY", "MOBILE", "COUNTRY", "DESKTOP", "MONDAY", "CAPTURE", "HOSPITAL"]
VENN = [("students", "take Python", "take R", "Python", "R"),
        ("customers", "use the mobile app", "use the website", "app", "web"),
        ("employees", "speak Sinhala at work", "speak Tamil at work", "Sinhala", "Tamil"),
        ("households", "own a car", "own a motorbike", "car", "bike"),
        ("readers", "read newspaper A", "read newspaper B", "A", "B")]
TWOWAY = [("gender", ["Male", "Female"], "preferred study mode", ["Online", "Classroom", "Blended"]),
          ("year", ["Year 1", "Year 2"], "transport", ["Bus", "Train", "Three-wheeler"]),
          ("shift", ["Day", "Night"], "result", ["Pass", "Rework", "Reject"]),
          ("district", ["Colombo", "Gampaha"], "plan", ["Basic", "Standard", "Premium"]),
          ("age group", ["Under 30", "30 and over"], "payment method", ["Cash", "Card", "QR"])]
BAYES = [("factory has three machines", "Machine", "produce", "defective", "item"),
         ("company buys bulbs from three suppliers", "Supplier", "supply", "faulty", "bulb"),
         ("call centre has three shifts", "Shift", "handle", "complaints about", "call"),
         ("bakery has three ovens", "Oven", "bake", "burnt", "loaf"),
         ("courier uses three routes", "Route", "carry", "delayed", "parcel")]


def letters_arr(w):
    c = Counter(w)
    den = 1
    for v in c.values():
        den *= factorial(v)
    rep = ", ".join(f"{k} ×{v}" for k, v in sorted(c.items()) if v > 1)
    dexp = " × ".join(f"{v}!" for k, v in sorted(c.items()) if v > 1)
    return factorial(len(w)) // den, rep, dexp


def q_counting(rng, no, avoid=""):
    ws = [x for x in REPEAT if x not in avoid.upper()]
    w = ws[(no * 2) % len(ws)]
    n1, rep, dexp = letters_arr(w)
    v = DISTINCT[(no * 3) % len(DISTINCT)]
    vow = [ch for ch in v if ch in "AEIOU"]
    con = [ch for ch in v if ch not in "AEIOU"]
    assert len(set(v)) == len(v)
    n2 = factorial(len(con) + 1) * factorial(len(vow))
    n = rng.randint(6, 9)
    tog = 2 * factorial(n - 2)
    nt = factorial(n - 1) - tog
    m, wmn, r = rng.randint(5, 8), rng.randint(3, 5), rng.choice([3, 4])
    tot, nowo, ex2 = comb(m + wmn, r), comb(m, r), comb(wmn, 2) * comb(m, r - 2)
    return dict(title="Question 2 – Counting techniques", marks=20, parts=[
        dict(label="a)", text=f"In how many different ways can the letters of the word <b>{w}</b> be arranged?", marks=4, lines=4,
             ans=f"{len(w)} letters; repeated letters: {rep}. Identical letters can swap without making a new word, so divide by their factorials.<br>Arrangements = {len(w)}! ÷ ({dexp}) = {factorial(len(w)):,} ÷ {factorial(len(w))//n1:,} = <b>{n1:,}</b>"),
        dict(label="b)", text=f"In how many ways can the letters of the word <b>{v}</b> be arranged so that the vowels always come together?", marks=5, lines=5,
             ans=f"Vowels {', '.join(vow)} ({len(vow)}) are glued into one block. Units = {len(con)} consonants + 1 block = {len(con)+1}.<br>"
                 f"Arrange the units: {len(con)+1}! = {factorial(len(con)+1):,}; arrange inside the block: {len(vow)}! = {factorial(len(vow))}.<br>"
                 f"Total = {factorial(len(con)+1):,} × {factorial(len(vow))} = <b>{n2:,}</b>"),
        dict(label="c)", text=f"{n} people, including A and B, are to be seated at a round table. Find the number of seating arrangements in which<br>(i) A and B sit together; (ii) A and B do not sit together.", marks=5, lines=6,
             ans=f"Round table: (n − 1)! arrangements. Total = ({n}−1)! = {factorial(n-1):,}.<br>"
                 f"(i) Treat A,B as one unit → {n-1} units round the table: ({n-1}−1)! = {factorial(n-2):,}, × 2! for AB/BA = <b>{tog:,}</b>.<br>"
                 f"(ii) Total − together = {factorial(n-1):,} − {tog:,} = <b>{nt:,}</b>"),
        dict(label="d)", text=f"A committee of {r} is to be chosen from {m} men and {wmn} women. In how many ways can it be chosen if<br>(i) there is no restriction; (ii) it must contain at least one woman; (iii) it must contain exactly 2 women?", marks=6, lines=7,
             ans=f"(i) C({m+wmn},{r}) = <b>{tot:,}</b><br>(ii) Complement: total − all-men = C({m+wmn},{r}) − C({m},{r}) = {tot:,} − {nowo:,} = <b>{tot-nowo:,}</b><br>"
                 f"(iii) C({wmn},2) × C({m},{r-2}) = {comb(wmn,2)} × {comb(m,r-2)} = <b>{ex2:,}</b>"),
    ])


def q_venn(rng, no):
    who, a_txt, b_txt, A, B = VENN[(no - 1) % len(VENN)]
    if no % 2 == 0:  # independent case: N=100k, P(A)=a/10 etc
        N = rng.choice([100, 200, 400])
        pa, pb = rng.choice([F(2, 5), F(3, 5), F(1, 2), F(3, 10)]), rng.choice([F(1, 4), F(1, 2), F(3, 4), F(2, 5)])
        a, b, ab = int(N * pa), int(N * pb), int(N * pa * pb)
    else:
        N = rng.choice([120, 150, 200, 250])
        a, b = rng.randint(N // 4, N // 2), rng.randint(N // 5, N // 2)
        ab = rng.randint(N // 20, min(a, b) // 2)
        if F(a, N) * F(b, N) == F(ab, N):
            ab += 1
    oa, ob, both = a - ab, b - ab, ab
    nei = N - (a + b - ab)
    assert nei >= 0
    PA, PB, PAB = F(a, N), F(b, N), F(ab, N)
    indep = PA * PB == PAB
    return dict(title="Question 3 – Sample spaces, events and probability rules", marks=20,
                intro=f"In a survey of {N} {who}, {a} {a_txt}, {b} {b_txt} and {ab} do both. One of the {who} is selected at random. Let {A} and {B} denote the two events.",
                parts=[
        dict(label="a)", text="Draw a Venn diagram and find the number who (i) only " + a_txt + ", (ii) only " + b_txt + ", (iii) neither.", marks=6, lines=6,
             ans=f"Only {A} = {a} − {ab} = <b>{oa}</b>; only {B} = {b} − {ab} = <b>{ob}</b>; both = {both}; neither = {N} − ({oa}+{ob}+{both}) = <b>{nei}</b>."),
        dict(label="b)", text=f"Find P({A} ∪ {B}) using the addition rule.", marks=4, lines=4,
             ans=f"P({A}∪{B}) = P({A}) + P({B}) − P({A}∩{B}) = {a}/{N} + {b}/{N} − {ab}/{N} = {fs(F(a+b-ab,N))} = <b>{float(F(a+b-ab,N)):.4f}</b>"),
        dict(label="c)", text="Find the probability that the person does exactly one of the two.", marks=4, lines=4,
             ans=f"P(exactly one) = ({oa} + {ob})/{N} = {fs(F(oa+ob,N))} = <b>{float(F(oa+ob,N)):.4f}</b>"),
        dict(label="d)", text=f"Are the events {A} and {B} (i) mutually exclusive, (ii) independent? Justify each answer.", marks=6, lines=6,
             ans=f"(i) <b>No</b> – P({A}∩{B}) = {fs(PAB)} ≠ 0 (they can happen together).<br>"
                 f"(ii) P({A})·P({B}) = {fs(PA)} × {fs(PB)} = {fs(PA*PB)} = {float(PA*PB):.4f}; P({A}∩{B}) = {fs(PAB)} = {float(PAB):.4f}. "
                 f"{'Equal, so <b>independent</b>.' if indep else 'Not equal, so <b>not independent</b>.'}"),
    ])


def q_cond(rng, no):
    rv, rows, cv, cols = TWOWAY[(no - 1) % len(TWOWAY)]
    T = [[rng.randint(8, 40) for _ in cols] for _ in rows]
    N = sum(map(sum, T))
    r0, r1 = sum(T[0]), sum(T[1])
    c1 = T[0][1] + T[1][1]
    tab = "<table class='t'><tr><th></th>" + "".join(f"<th>{c}</th>" for c in cols) + "<th>Total</th></tr>" + \
          "".join(f"<tr><th>{rows[i]}</th>" + "".join(f"<td>{x}</td>" for x in T[i]) + f"<td></td></tr>" for i in range(2)) + \
          "<tr><th>Total</th>" + "".join("<td></td>" for _ in cols) + "<td></td></tr></table>"
    pr0, pc1, p01 = F(r0, N), F(c1, N), F(T[0][1], N)
    ind = pr0 * pc1 == p01
    R, G, B = rng.randint(3, 6), rng.randint(2, 5), rng.randint(2, 4)
    n = R + G + B
    p_rr = F(R, n) * F(R - 1, n - 1)
    p_same = F(R * (R - 1) + G * (G - 1) + B * (B - 1), n * (n - 1))
    p_nog = F(n - G, n) * F(n - G - 1, n - 1)
    return dict(title="Question 4 – Conditional probability and independence", marks=20, parts=[
        dict(label="a)", text=f"The table classifies {N} people by {rv} and {cv}. Complete the totals, then one person is chosen at random.{tab}"
             f"Find (i) P({rows[0]}); (ii) P({cols[1]} | {rows[0]}); (iii) P({rows[1]} and {cols[2]}); (iv) are “{rows[0]}” and “{cols[1]}” independent? Justify.", marks=10, lines=8,
             ans=f"Row totals {r0}, {r1}; column totals {', '.join(str(T[0][j]+T[1][j]) for j in range(3))}; N = {N}.<br>"
                 f"(i) {fq(r0, N)}<br>(ii) P({cols[1]}|{rows[0]}) = P(both)/P({rows[0]}) = {fq(T[0][1], r0)}<br>"
                 f"(iii) {fq(T[1][2], N)}<br>"
                 f"(iv) P({rows[0]})·P({cols[1]}) = {fs(pr0)} × {fs(pc1)} = {float(pr0*pc1):.4f} vs P(both) = {float(p01):.4f} → "
                 f"<b>{'independent' if ind else 'not independent'}</b> (equivalently, P({cols[1]}|{rows[0]}) = {float(F(T[0][1], r0)):.4f} {'=' if ind else '≠'} P({cols[1]}) = {float(pc1):.4f})."),
        dict(label="b)", text=f"A bag contains {R} red, {G} green and {B} blue balls. Two balls are drawn one after the other <b>without replacement</b>. Find the probability that (i) both are red; (ii) both are the same colour; (iii) at least one is green.", marks=10, lines=8,
             ans=f"Multiplication rule: P(A∩B) = P(A)·P(B|A).<br>(i) {R}/{n} × {R-1}/{n-1} = {fr(p_rr)}<br>"
                 f"(ii) P(RR)+P(GG)+P(BB) = [{R}·{R-1} + {G}·{G-1} + {B}·{B-1}] / ({n}·{n-1}) = {fr(p_same)}<br>"
                 f"(iii) 1 − P(no green) = 1 − {n-G}/{n} × {n-G-1}/{n-1} = {fr(1-p_nog)}"),
    ])


def q_bayes(rng, no):
    ctx, M, verb, bad, item = BAYES[(no - 1) % len(BAYES)]
    sh = rng.choice([(50, 30, 20), (45, 35, 20), (40, 35, 25), (60, 25, 15), (30, 45, 25)])
    d = [rng.choice([1, 2, 3, 4, 5]) for _ in range(3)]
    while len(set(d)) < 3:
        d = [rng.choice([1, 2, 3, 4, 5, 6]) for _ in range(3)]
    P = [F(s, 100) for s in sh]
    D = [F(x, 100) for x in d]
    pd = sum(p * q for p, q in zip(P, D))
    post = [p * q / pd for p, q in zip(P, D)]
    k = max(range(3), key=lambda i: post[i])
    tail = f"{M}s A, B and C {verb} {sh[0]}%, {sh[1]}% and {sh[2]}% of all {item}s, and {d[0]}%, {d[1]}% and {d[2]}% of their {item}s respectively are {bad}."
    return dict(title="Question 5 – Total probability and Bayes’ theorem", marks=20,
                intro=f"A {ctx}. {tail} An {item} is selected at random." if item[0] in "aeiou" else f"A {ctx}. {tail} A {item} is selected at random.",
                parts=[
        dict(label="a)", text="Draw a tree diagram showing all the probabilities.", marks=4, lines=6,
             ans=f"First branches: A {fs(P[0])}, B {fs(P[1])}, C {fs(P[2])}. Second branches: {bad} {d[0]}%, {d[1]}%, {d[2]}% (and not {bad} {100-d[0]}%, {100-d[1]}%, {100-d[2]}%)."),
        dict(label="b)", text=f"Find the probability that the {item} is {bad}.", marks=6, lines=5,
             ans="Total probability: P(D) = Σ P(" + M + ")·P(D|" + M + ") = " + " + ".join(f"{float(p):.2f}×{float(q):.2f}" for p, q in zip(P, D)) +
                 f" = <b>{float(pd):.4f}</b>"),
        dict(label="c)", text=f"Given that the {item} is {bad}, find the probability that it came from {M} A.", marks=5, lines=5,
             ans=f"Bayes: P(A|D) = P(A)P(D|A)/P(D) = {float(P[0]*D[0]):.4f}/{float(pd):.4f} = <b>{float(post[0]):.4f}</b>"),
        dict(label="d)", text=f"Given that the {item} is {bad}, which {M.lower()} is it most likely to have come from? Show your working.", marks=5, lines=5,
             ans=f"P(A|D) = {float(post[0]):.4f}, P(B|D) = {float(post[1]):.4f}, P(C|D) = {float(post[2]):.4f} (they sum to 1). Most likely <b>{M} {'ABC'[k]}</b>."),
    ])


def paper(no):
    rng = random.Random(f"DA1002-mock-{no}")
    bank = load_bank(CODE)
    picks = pick_bank(bank, no, 10, CODE)
    avoid = " ".join(q["q"] for q in picks)
    q1 = dict(title="Question 1 – Multiple choice", marks=20,
              intro="Circle the correct answer. Each question carries 2 marks.",
              parts=mcq_parts(bank, picks, rng, 2))
    return dict(code=CODE, title=TITLE, no=no, style="5 questions, answer all", hours="Two (02) hours",
                instructions=["Answer ALL questions. Total 100 marks.", "Show all your working; give probabilities as fractions or to 4 decimal places.",
                              "Non-programmable calculators are allowed.",
                              "Covers the whole course: counting rules, probability rules, conditional probability, independence and Bayes’ theorem."],
                questions=[q1, q_counting(rng, no, avoid), q_venn(rng, no), q_cond(rng, no), q_bayes(rng, no)])


if __name__ == "__main__":
    import sys
    for no in range(1, 6):
        print(build(paper(no), QDIR, ADIR))
