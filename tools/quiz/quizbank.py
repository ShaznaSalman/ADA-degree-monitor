"""Question bank for the app quiz. Every question: dict(sec, g, q, o, a, e, keep).
sec = section id, g = group id (variants of one template share g, so a quiz never shows two of them),
o = options, a = index of the correct option, e = explanation, keep = keep option order (for 'All/None of the above').
All numbers are computed here."""
import math, random
from fractions import Fraction as Fr

QS = []
NA, AA = "None of the above", "All of the above"

def fmt(x, d=4):
    if isinstance(x, str): return x
    if abs(x - round(x)) < 1e-9: return str(int(round(x)))
    return f"{x:.{d}f}"

def add(sec, g, q, correct, wrongs, e, keep=False, d=4):
    c = fmt(correct, d); opts = [c]
    for w in wrongs:
        w = fmt(w, d)
        if w not in opts and len(opts) < 5: opts.append(w)
    for f in (NA, "Cannot be determined"):
        if len(opts) < 4 and f not in opts: opts.append(f)
    QS.append(dict(sec=sec, g=g, q=q, o=opts, a=0, e=e, keep=keep))

def addk(sec, g, q, opts, a, e):   # fixed-order options (for All/None of the above)
    QS.append(dict(sec=sec, g=g, q=q, o=list(opts), a=a, e=e, keep=True))

C = math.comb
def bpmf(n, p, k): return C(n, k) * p**k * (1 - p)**(n - k)
def ppmf(l, k): return math.exp(-l) * l**k / math.factorial(k)
def Phi(z): return round(0.5 * (1 + math.erf(round(z, 2) / math.sqrt(2))), 4)   # table style
def iPhi(p):
    lo, hi = -6, 6
    for _ in range(100):
        m = (lo + hi) / 2; lo, hi = (m, hi) if 0.5 * (1 + math.erf(m / math.sqrt(2))) < p else (lo, m)
    return (lo + hi) / 2

# =====================================================================  DA1011
S = "DA1011"
# L1 pmf, cdf, E, Var, MGF, discrete uniform
add(f"{S}-1", "11-1a", "A function p(x) is a valid probability mass function if:", "p(x) ≥ 0 for every x and Σ p(x) = 1",
    ["p(x) can be negative as long as Σ p(x) = 1", "Σ p(x) = 0", "p(x) ≤ 1 only", "∫ p(x) dx = 1 for a discrete variable"], "Two rules: no negative probabilities, and the probabilities add up to 1.")
for i, (vals, k) in enumerate([((1, 2, 3, 4), "k x"), ((1, 2, 3), "k x²"), ((0, 1, 2, 3), "k (x + 1)")]):
    if k == "k x": tot = sum(vals)
    elif k == "k x²": tot = sum(v * v for v in vals)
    else: tot = sum(v + 1 for v in vals)
    add(f"{S}-1", "11-1b", f"p(x) = {k} for x = {', '.join(map(str, vals))}. Find k.", f"1/{tot}", [f"1/{tot-1}", f"1/{len(vals)}", f"{tot}", f"1/{tot+1}"],
        f"Sum of p(x) must be 1: k × {tot} = 1, so k = 1/{tot}.")
for i, (xs, ps) in enumerate([((0, 1, 2), (0.2, 0.5, 0.3)), ((1, 2, 3), (0.3, 0.4, 0.3)), ((0, 2, 4), (0.5, 0.3, 0.2))]):
    ex = sum(x * p for x, p in zip(xs, ps)); ex2 = sum(x * x * p for x, p in zip(xs, ps)); v = ex2 - ex * ex
    tab = ", ".join(f"P(X={x}) = {p}" for x, p in zip(xs, ps))
    add(f"{S}-1", "11-1c", f"{tab}. Find E(X).", ex, [ex2, sum(xs) / 3, v, ex + 0.5], f"E(X) = Σ x p(x) = {' + '.join(f'{x}×{p}' for x, p in zip(xs, ps))} = {fmt(ex)}.")
    add(f"{S}-1", "11-1d", f"{tab}. Find Var(X).", v, [ex2, ex, v + ex, ex2 + ex * ex], f"E(X) = {fmt(ex)}, E(X²) = {fmt(ex2)}; Var = E(X²) − [E(X)]² = {fmt(ex2)} − {fmt(ex)}² = {fmt(v)}.")
add(f"{S}-1", "11-1e", "The moment generating function of X is defined as:", "M(t) = E(e^{tX})", ["M(t) = E(tX)", "M(t) = E(X^t)", "M(t) = e^{E(X)}", "M(t) = E(X) + t"], "Definition: M_X(t) = E(e^{tX}) = Σ e^{tx} p(x).")
add(f"{S}-1", "11-1f", "If M(t) is the MGF of X, then E(X) equals:", "M′(0)", ["M(0)", "M″(0)", "M′(1)", "M″(0) − [M′(0)]²"], "First derivative at t = 0 gives the first moment. (M(0) is always 1.)")
add(f"{S}-1", "11-1g", "Using the MGF, Var(X) equals:", "M″(0) − [M′(0)]²", ["M″(0)", "M′(0)", "M″(0) + M′(0)", "[M″(0)]²"], "Var = E(X²) − [E(X)]² = M″(0) − [M′(0)]².")
add(f"{S}-1", "11-1h", "For any MGF, M(0) equals:", 1, [0, "E(X)", "Var(X)", "e"], "M(0) = E(e⁰) = E(1) = 1.")
for n in (6, 10, 20):
    add(f"{S}-1", "11-1i", f"X is discrete uniform on 1, 2, …, {n}. Find E(X).", (n + 1) / 2, [n / 2, (n * n - 1) / 12, n, (n - 1) / 2], f"E(X) = (n + 1)/2 = {fmt((n+1)/2)}.")
    add(f"{S}-1", "11-1j", f"X is discrete uniform on 1, 2, …, {n}. Find Var(X).", (n * n - 1) / 12, [(n + 1) / 2, n * n / 12, (n - 1) / 12, (n * n + 1) / 12], f"Var(X) = (n² − 1)/12 = ({n}² − 1)/12 = {fmt((n*n-1)/12)}.")
for a_, b_, vx in ((3, 2, 4), (2, 5, 3), (4, -1, 2)):
    add(f"{S}-1", "11-1k", f"Var(X) = {vx}. Find Var({a_}X {'+' if b_ > 0 else '−'} {abs(b_)}).", a_ * a_ * vx, [a_ * vx, a_ * a_ * vx + b_, a_ * vx + b_, vx], f"Var(aX + b) = a² Var(X) = {a_}² × {vx} = {a_*a_*vx}. Adding a constant does not change the spread.")
add(f"{S}-1", "11-1l", "The CDF F(x) = P(X ≤ x) of a discrete random variable is:", "a non-decreasing step function from 0 to 1", ["always decreasing", "a smooth curve", "able to exceed 1", "equal to the pmf"], "F jumps at each value of X and never decreases; it starts at 0 and ends at 1.")

# L2 Bernoulli, Binomial
add(f"{S}-2", "11-2a", "A Bernoulli trial has:", "exactly two outcomes, success (1) with probability p and failure (0)", ["three outcomes", "an unlimited number of outcomes", "success probability that changes each time", "only continuous outcomes"], "Bernoulli = one trial, two outcomes; E = p, Var = p(1 − p).")
add(f"{S}-2", "11-2b", "For X ~ Bernoulli(p), Var(X) is:", "p(1 − p)", ["p", "p²", "np", "1 − p"], "E(X²) = p, so Var = p − p² = p(1 − p).")
add(f"{S}-2", "11-2c", "Which is NOT a condition of the binomial distribution?", "The probability of success changes from trial to trial", ["A fixed number of trials n", "Trials are independent", "Each trial has two outcomes", "Probability of success p is constant"], "p must stay constant; if it changes (e.g. sampling without replacement) it is not binomial.")
for n, p, k in ((10, 0.2, 2), (8, 0.5, 3), (12, 0.25, 3), (6, 0.4, 2)):
    v = bpmf(n, p, k)
    add(f"{S}-2", "11-2d", f"X ~ Bin({n}, {p}). Find P(X = {k}).", v, [bpmf(n, p, k + 1), p**k, bpmf(n, p, k - 1), C(n, k) * p**k],
        f"P(X = {k}) = C({n},{k}) × {p}^{k} × {fmt(1-p)}^{n-k} = {C(n,k)} × {fmt(p**k,6)} × {fmt((1-p)**(n-k),6)} = {fmt(v)}.")
for n, p in ((20, 0.3), (50, 0.1), (16, 0.25)):
    add(f"{S}-2", "11-2e", f"X ~ Bin({n}, {p}). Find the mean and variance.", f"mean {fmt(n*p)}, variance {fmt(n*p*(1-p))}",
        [f"mean {fmt(n*p)}, variance {fmt(n*p)}", f"mean {fmt(n*p*(1-p))}, variance {fmt(n*p)}", f"mean {fmt(p)}, variance {fmt(p*(1-p))}", f"mean {fmt(n*p)}, variance {fmt(n*p*p)}"],
        f"E = np = {fmt(n*p)}; Var = np(1 − p) = {fmt(n*p*(1-p))}.")
for m in (12, 18, 24):
    add(f"{S}-2", "11-2f", f"X ~ Bin(n, p) with E(X) = {m}. Which (n, p) is possible?", f"({m*4}, 0.25)", [f"({m}, 1.5)", f"({m//2}, 2)", f"({m}, 0.5)", f"(0.25, {m*4})"],
        f"np must equal {m} with 0 ≤ p ≤ 1: {m*4} × 0.25 = {m} ✓. ({m}, 0.5) gives {m/2}.")
for n, p in ((5, 0.3), (4, 0.2), (6, 0.1)):
    v = 1 - (1 - p)**n
    add(f"{S}-2", "11-2g", f"X ~ Bin({n}, {p}). Find P(X ≥ 1).", v, [(1 - p)**n, n * p, p**n, 1 - p**n], f"P(X ≥ 1) = 1 − P(X = 0) = 1 − {fmt(1-p)}^{n} = {fmt(v)}.")
add(f"{S}-2", "11-2h", "The MGF of Bin(n, p) is:", "(1 − p + pe^t)^n", ["(pe^t)^n", "e^{np(e^t − 1)}", "pe^t/(1 − (1−p)e^t)", "(1 + pe^t)^n"], "Product of n Bernoulli MGFs (q + pe^t).")

# L3 Poisson
add(f"{S}-3", "11-3a", "The Poisson distribution models:", "the number of events in a fixed interval when events occur independently at a constant average rate",
    ["the number of trials until the first success", "successes when sampling without replacement", "a continuous waiting time", "counts in several categories"], "Poisson = counts in a fixed time/space interval at a constant rate λ.")
add(f"{S}-3", "11-3b", "For X ~ Po(λ):", "E(X) = Var(X) = λ", ["E(X) = λ, Var(X) = λ²", "E(X) = 1/λ", "Var(X) = √λ", "E(X) = λ, Var(X) = 2λ"], "Mean and variance are both λ.")
for lam, x in ((4, 2), (3, 1), (2, 3), (5, 2), (2.5, 0)):
    v = ppmf(lam, x)
    add(f"{S}-3", "11-3c", f"X ~ Po({lam}). Find P(X = {x}).", v, [ppmf(lam, x + 1), ppmf(lam, x - 1) if x else math.exp(-lam) * lam, math.exp(-lam), lam**x / math.factorial(x) / 10],
        f"P(X = {x}) = e^(−{lam}) {lam}^{x} / {x}! = {fmt(v)}.")
for rate, t, x in ((4, 0.5, 1), (3, 2, 4), (6, 0.5, 2)):
    lam = rate * t; v = ppmf(lam, x)
    add(f"{S}-3", "11-3d", f"Calls arrive at {rate} per hour (Poisson). Find P(exactly {x} calls in {fmt(t)} hours).", v, [ppmf(rate, x), ppmf(lam, x + 1), math.exp(-lam), ppmf(rate * t * 2, x)],
        f"Scale the rate: λ = {rate} × {fmt(t)} = {fmt(lam)}. P(X = {x}) = e^(−{fmt(lam)}) {fmt(lam)}^{x}/{x}! = {fmt(v)}.")
for lam in (2, 3, 1.5):
    v = 1 - math.exp(-lam)
    add(f"{S}-3", "11-3e", f"X ~ Po({lam}). Find P(X ≥ 1).", v, [math.exp(-lam), ppmf(lam, 1), 1 - ppmf(lam, 1), lam / 10], f"1 − P(X = 0) = 1 − e^(−{lam}) = {fmt(v)}.")
add(f"{S}-3", "11-3f", "The Poisson approximation to Bin(n, p) is appropriate when:", "n is large and p is small; use λ = np", ["n is small and p is close to 0.5", "p is large; use λ = n/p", "n is large and p is close to 1", "always, with λ = p"], "Rule of thumb: n ≥ 20 (large) and p ≤ 0.05 (small), λ = np.")
for n, p, k in ((100, 0.02, 3), (200, 0.01, 2), (500, 0.004, 1)):
    lam = n * p; v = ppmf(lam, k)
    add(f"{S}-3", "11-3g", f"X ~ Bin({n}, {p}). Using the Poisson approximation, P(X = {k}) ≈", v, [ppmf(lam, k + 1), bpmf(n, p, k) + 0.05, math.exp(-lam), ppmf(n * (1 - p) / 100, k)],
        f"λ = np = {fmt(lam)}; P ≈ e^(−{fmt(lam)}) {fmt(lam)}^{k}/{k}! = {fmt(v)} (exact binomial {fmt(bpmf(n,p,k))}).")

# L4 Hypergeometric, Geometric
add(f"{S}-4", "11-4a", "The hypergeometric distribution is used when:", "sampling WITHOUT replacement from a finite population with two types", ["sampling with replacement", "counting events in time", "waiting for the first success", "there are more than two categories with replacement"], "Without replacement → probabilities change → hypergeometric.")
for N, K, n, k in ((10, 4, 3, 2), (20, 5, 4, 1), (12, 5, 4, 2)):
    v = C(K, k) * C(N - K, n - k) / C(N, n)
    add(f"{S}-4", "11-4b", f"A box has {N} items, {K} defective. {n} are drawn without replacement. P(exactly {k} defective)?", v,
        [bpmf(n, K / N, k), C(K, k) / C(N, n), C(K, k) * C(N - K, n - k) / C(N, k), v / 2],
        f"C({K},{k}) × C({N-K},{n-k}) / C({N},{n}) = {C(K,k)} × {C(N-K,n-k)} / {C(N,n)} = {fmt(v)}.")
for N, K, n in ((20, 8, 5), (50, 10, 10), (30, 12, 6)):
    add(f"{S}-4", "11-4c", f"Hypergeometric: N = {N}, K = {K} successes, n = {n} drawn. E(X) =", n * K / N, [K / N, n * K, n * (N - K) / N, N * K / n], f"E(X) = nK/N = {n} × {K}/{N} = {fmt(n*K/N)}.")
add(f"{S}-4", "11-4d", "Compared with the binomial with the same n and p = K/N, the hypergeometric variance is:", "smaller, by the factor (N − n)/(N − 1)", ["larger", "exactly the same", "always zero", "n times larger"], "Finite-population correction (N − n)/(N − 1) < 1.")
for p, k in ((0.3, 7), (0.2, 4), (0.5, 3), (0.1, 5)):
    v = (1 - p)**(k - 1) * p
    add(f"{S}-4", "11-4e", f"Each test is a success with probability p = {p}. Find the probability that the FIRST success happens on test {k}.", v, [(1 - p)**k * p, p**k, (1 - p)**(k - 1), C(k, 1) * p * (1 - p)**(k - 1)],
        f"Geometric (X = failures before the first success): first success on test {k} means x = {k-1} failures, P = p q^x = {p} × {fmt(1-p)}^{k-1} = {fmt(v)}.")
for p in (0.2, 0.25, 0.4):
    add(f"{S}-4", "11-4f", f"Geometric, X = number of FAILURES before the first success (course definition), p = {p}. E(X) =", (1 - p) / p, [1 / p, p, (1 - p) / p**2, 1 / (1 - p)], f"E(X) = q/p = {fmt(1-p)}/{p} = {fmt((1-p)/p)}. (Var = q/p² = {fmt((1-p)/p**2)}.)")
add(f"{S}-4", "11-4g", "Which distribution has the memoryless property (discrete case)?", "Geometric", ["Binomial", "Hypergeometric", "Multinomial", "Discrete uniform"], "Past failures do not change the chance of future failures: P(X ≥ s + t | X ≥ s) = P(X ≥ t).")
for p, k in ((0.3, 3), (0.2, 5)):
    v = (1 - p)**k
    add(f"{S}-4", "11-4h", f"Each trial succeeds with probability {p}. What is the probability that the first {k} trials are ALL failures (i.e. at least {k} failures before the first success)?", v, [1 - (1 - p)**k, (1 - p)**(k - 1) * p, p**k, (1 - p)**(k + 1)], f"X > {k} means the first {k} trials all fail: {fmt(1-p)}^{k} = {fmt(v)}.")

# L5 Negative binomial
add(f"{S}-5", "11-5a", "The negative binomial distribution gives the probability that:", "there are x failures before the r-th success", ["there are r successes in n fixed trials", "the first success is after x failures", "x events occur in an interval", "r items are drawn without replacement"], "Course definition: X = failures before the r-th success; P(X = x) = C(x + r − 1, x) p^r q^x, x = 0, 1, 2, …")
for r_, p, x in ((3, 0.4, 5), (2, 0.5, 4), (4, 0.3, 6), (3, 0.2, 7)):
    v = C(x - 1, r_ - 1) * p**r_ * (1 - p)**(x - r_)
    add(f"{S}-5", "11-5b", f"Probability of success {p}. Find the probability that the {r_}rd/th success happens on trial {x}.", v,
        [C(x, r_) * p**r_ * (1 - p)**(x - r_), bpmf(x, p, r_ - 1), p**r_ * (1 - p)**(x - r_), C(x - 1, r_) * p**r_ * (1 - p)**(x - r_)],
        f"C({x-1},{r_-1}) × {p}^{r_} × {fmt(1-p)}^{x-r_} = {C(x-1,r_-1)} × {fmt(p**r_,6)} × {fmt((1-p)**(x-r_),6)} = {fmt(v)}. The last trial must be a success, so only the first {x-1} are arranged.")
for r_, p in ((3, 0.25), (4, 0.5), (2, 0.2)):
    add(f"{S}-5", "11-5c", f"Negative binomial, X = FAILURES before the {r_}th success (course definition), p = {p}. E(X) =", r_ * (1 - p) / p, [r_ / p, r_ * p, r_ * (1 - p) / p**2, r_ / (1 - p)], f"E(X) = rq/p = {r_} × {fmt(1-p)}/{p} = {fmt(r_*(1-p)/p)}; Var = rq/p² = {fmt(r_*(1-p)/p**2)}.")
    add(f"{S}-5", "11-5d", f"Negative binomial, X = failures before the {r_}th success, p = {p}. Var(X) =", r_ * (1 - p) / p**2, [r_ / p, r_ * p * (1 - p), (1 - p) / p**2, r_ / p**2], f"Var = rq/p² = {r_} × {fmt(1-p)}/{p}² = {fmt(r_*(1-p)/p**2)} (the same whether you count failures or trials).")
add(f"{S}-5", "11-5e", "The geometric distribution is the negative binomial with:", "r = 1", ["r = 0", "r = n", "p = 1", "r = 2"], "Waiting for the first success = waiting for success number 1.")

# L6 Multinomial and joint
add(f"{S}-6", "11-6a", "The multinomial distribution generalises the binomial to:", "more than two outcome categories in n independent trials", ["sampling without replacement", "continuous outcomes", "a single trial only", "waiting times"], "k categories with probabilities p1 … pk that add to 1.")
for n, cnt, ps in (((5, (2, 2, 1), (0.5, 0.3, 0.2))), ((6, (3, 2, 1), (0.5, 0.3, 0.2))), ((4, (1, 2, 1), (0.2, 0.5, 0.3)))):
    coef = math.factorial(n) // math.prod(math.factorial(c) for c in cnt)
    v = coef * math.prod(p**c for p, c in zip(ps, cnt))
    add(f"{S}-6", "11-6b", f"n = {n} trials, categories with probabilities {ps}. P(counts = {cnt})?", v, [math.prod(p**c for p, c in zip(ps, cnt)), v * 2, coef * sum(p * c for p, c in zip(ps, cnt)) / 10, C(n, cnt[0]) * ps[0]**cnt[0]],
        f"{n}!/({'!'.join(map(str, cnt))}!) = {coef}; × {' × '.join(f'{p}^{c}' for p, c in zip(ps, cnt))} = {fmt(v)}.")
add(f"{S}-6", "11-6c", "For a joint pmf p(x, y), which must be true?", "all p(x, y) ≥ 0 and Σ Σ p(x, y) = 1", ["Σ p(x, y) = 1 for each x", "p(x, y) = p(x) + p(y)", "p(x, y) can exceed 1", "rows must be equal"], "The whole table adds to 1.")
for tab in (((0.1, 0.2), (0.3, 0.4)), ((0.2, 0.1), (0.25, 0.45)), ((0.15, 0.25), (0.35, 0.25))):
    px1 = tab[1][0] + tab[1][1]
    add(f"{S}-6", "11-6d", f"Joint table (X rows 0, 1; Y columns 0, 1): P(0,0) = {tab[0][0]}, P(0,1) = {tab[0][1]}, P(1,0) = {tab[1][0]}, P(1,1) = {tab[1][1]}. Find P(X = 1).", px1,
        [tab[1][1], tab[0][1] + tab[1][1], tab[1][0], 1 - tab[1][1]], f"Marginal: add row X = 1: {tab[1][0]} + {tab[1][1]} = {fmt(px1)}.")
for n, p1 in ((10, 0.3), (8, 0.25)):
    add(f"{S}-6", "11-6e", f"Multinomial, n = {n}, P(category 1) = {p1}. The count X₁ follows:", f"Bin({n}, {p1})", [f"Po({p1})", f"Bin({n}, {fmt(1-p1)})", f"Geometric({p1})", "Uniform"], "Each category count on its own is binomial: success = that category.")

# L7 marginals, independence, covariance
add(f"{S}-7", "11-7a", "X and Y are independent if and only if:", "p(x, y) = pX(x) pY(y) for EVERY pair (x, y)", ["Cov(X, Y) = 0", "p(x, y) = pX(x) pY(y) for at least one pair", "E(X) = E(Y)", "the table is symmetric"], "Check every cell. Cov = 0 does NOT prove independence.")
add(f"{S}-7", "11-7b", "Cov(X, Y) equals:", "E(XY) − E(X)E(Y)", ["E(X)E(Y)", "E(XY) + E(X)E(Y)", "Var(X) + Var(Y)", "E(X − Y)"], "Shortcut formula for covariance.")
add(f"{S}-7", "11-7c", "If X and Y are independent, then Cov(X, Y) =", 0, [1, "E(X)E(Y)", "Var(X)Var(Y)", "−1"], "E(XY) = E(X)E(Y) → Cov = 0.")
add(f"{S}-7", "11-7d", "Which statement about the correlation ρ is TRUE?", "−1 ≤ ρ ≤ 1 and it has no units", ["ρ can be any real number", "ρ = 0 means X and Y are independent", "ρ has the units of X × Y", "ρ = Cov(X, Y) × σX σY"], "ρ = Cov/(σX σY) is unit-free and between −1 and 1; ρ = 0 only means no LINEAR relation.")
for tab in (((0.1, 0.2), (0.3, 0.4)), ((0.2, 0.2), (0.2, 0.4)), ((0.25, 0.25), (0.25, 0.25))):
    ex = tab[1][0] + tab[1][1]; ey = tab[0][1] + tab[1][1]; exy = tab[1][1]; cov = exy - ex * ey
    add(f"{S}-7", "11-7e", f"X, Y take values 0/1 with P(0,0) = {tab[0][0]}, P(0,1) = {tab[0][1]}, P(1,0) = {tab[1][0]}, P(1,1) = {tab[1][1]}. Find Cov(X, Y).", round(cov, 4),
        [round(exy, 4), round(ex * ey, 4), round(cov + 0.1, 4), round(-cov - 0.05, 4)],
        f"E(X) = {fmt(ex)}, E(Y) = {fmt(ey)}, E(XY) = P(1,1) = {fmt(exy)}. Cov = {fmt(exy)} − {fmt(ex)} × {fmt(ey)} = {fmt(round(cov,4))}.")
for vx, vy, cv in ((4, 9, 2), (1, 4, -1), (2, 3, 0.5)):
    add(f"{S}-7", "11-7f", f"Var(X) = {vx}, Var(Y) = {vy}, Cov(X, Y) = {cv}. Find Var(X + Y).", vx + vy + 2 * cv, [vx + vy, vx + vy + cv, vx + vy - 2 * cv, vx * vy], f"Var(X + Y) = Var X + Var Y + 2Cov = {vx} + {vy} + 2({cv}) = {fmt(vx+vy+2*cv)}.")
    rho = cv / math.sqrt(vx * vy)
    add(f"{S}-7", "11-7g", f"Var(X) = {vx}, Var(Y) = {vy}, Cov(X, Y) = {cv}. Find the correlation ρ.", rho, [cv / (vx * vy), cv, cv * math.sqrt(vx * vy), rho * 2 if abs(rho) < 0.5 else rho / 2], f"ρ = Cov/(σX σY) = {cv}/√({vx}×{vy}) = {fmt(rho)}.")

# =====================================================================  DA1013
S = "DA1013"
# L1 pdf, cdf, expectation
add(f"{S}-1", "13-1a", "For a continuous random variable X, P(X = a) equals:", 0, [1, "f(a)", "F(a)", 0.5], "A single point has no width, so no area.")
add(f"{S}-1", "13-1b", "Which is NOT required for f(x) to be a pdf?", "f(x) ≤ 1 for all x", ["f(x) ≥ 0 for all x", "∫ f(x) dx = 1 over all x", "P(a < X < b) = ∫ₐᵇ f(x) dx", NA], "A pdf CAN exceed 1 (e.g. U(0, 0.5) has f = 2); only the area must be 1.", keep=True)
for b_, form, kv, tot in ((2, "kx", "1/2", Fr(2)), (3, "kx²", "1/9", Fr(9)), (1, "k(1 − x²)", "3/2", Fr(2, 3))):
    add(f"{S}-1", "13-1c", f"f(x) = {form} for 0 < x < {b_}. Find k.", kv, ["1", "2", str(Fr(1, tot * 2)), str(tot)], f"∫ f = k × {tot} = 1 ⇒ k = {kv}.")
add(f"{S}-1", "13-1d", "If F(x) is the cdf of a continuous X, the pdf is:", "f(x) = F′(x)", ["f(x) = ∫ F(x) dx", "f(x) = 1 − F(x)", "f(x) = F(x)²", "f(x) = F(−x)"], "Differentiate the cdf to get the pdf.")
add(f"{S}-1", "13-1e", "P(a < X < b) in terms of the cdf is:", "F(b) − F(a)", ["F(a) − F(b)", "F(b) + F(a)", "f(b) − f(a)", "1 − F(b)"], "Area to the left of b minus area to the left of a.")
add(f"{S}-1", "13-1f", "f(x) = x²/3 on −1 < x < 2. Find P(0 < X < 1).", "1/9", ["1/3", "2/9", "8/9", "1"], "∫₀¹ x²/3 dx = [x³/9]₀¹ = 1/9.")
add(f"{S}-1", "13-1g", "f(x) = (3/2)x² on −1 ≤ x ≤ 1. Find E(X).", 0, ["3/5", "1/2", "3/4", 1], "x × x² is an odd function on a symmetric interval, so E(X) = 0. (Var = E(X²) = 3/5.)")
add(f"{S}-1", "13-1h", "f(x) = 2x on 0 < x < 1. Find E(X).", "2/3", ["1/2", "1/3", "1", "3/4"], "E(X) = ∫₀¹ x · 2x dx = 2/3.")
add(f"{S}-1", "13-1i", "f(x) = 2x on 0 < x < 1. Find Var(X).", "1/18", ["1/2", "2/3", "1/9", "1/12"], "E(X²) = ∫ 2x³ = 1/2; Var = 1/2 − (2/3)² = 1/18.")
add(f"{S}-1", "13-1j", "E(Xⁿ) for n = 1, 2, 3, … are called:", "moments about the origin", ["central moments", "cumulants", "quantiles", "percentiles"], "E(X), E(X²), … are the 1st, 2nd, … moments about the origin.")
add(f"{S}-1", "13-1k", "The MGF of X ~ Exp(λ) is:", "λ/(λ − t), for t < λ", ["e^{λ(e^t − 1)}", "λ/(λ + t)", "e^{λt}", "(1 − t)^{−λ}"], "∫₀^∞ e^{tx} λe^{−λx} dx = λ/(λ − t).")

# L1b exponential, gamma, chi-square
add(f"{S}-2", "13-2a", "If X ~ Exp(λ), then E(X) and Var(X) are:", "1/λ and 1/λ²", ["λ and λ²", "1/λ and 1/λ", "λ and λ", "1/λ² and 1/λ"], "Exponential: mean 1/λ, variance 1/λ².")
for rate, t in ((3, 0.5), (2, 1), (4, 0.25)):
    v = math.exp(-rate * t)
    add(f"{S}-2", "13-2b", f"Calls arrive as a Poisson process at {rate} per hour. P(the next call takes longer than {fmt(t)} hours)?", v, [1 - v, math.exp(-t / rate), rate * math.exp(-rate * t), math.exp(-rate)],
        f"T ~ Exp({rate}): P(T > {fmt(t)}) = e^(−{rate}×{fmt(t)}) = {fmt(v)}.")
for mean, a, b in ((10, 5, 5), (20, 10, 10), (5, 3, 2)):
    v = math.exp(-b / mean)
    add(f"{S}-2", "13-2c", f"Waiting time ~ exponential, mean {mean} min. You have already waited {a} min. P(wait at least {b} more)?", v, [math.exp(-(a + b) / mean), 1 - v, math.exp(-a / mean) * 0.5, b / mean],
        f"Memoryless: P(X > {a+b} | X > {a}) = P(X > {b}) = e^(−{b}/{mean}) = {fmt(v)}.")
add(f"{S}-2", "13-2d", "Γ(5) equals:", 24, [120, 5, 4, 20], "Γ(n) = (n − 1)! = 4! = 24.")
add(f"{S}-2", "13-2e", "Γ(1/2) equals:", "√π", ["1", "π", "1/2", "2"], "A standard result: Γ(1/2) = √π ≈ 1.7725.")
for a, l in ((3, 2), (4, 0.5), (2, 0.01)):
    add(f"{S}-2", "13-2f", f"X ~ Gamma(α = {a}, λ = {l}) (rate form). E(X) and Var(X)?", f"{fmt(a/l)} and {fmt(a/l**2)}", [f"{fmt(a*l)} and {fmt(a*l*l)}", f"{fmt(a/l)} and {fmt(a/l)}", f"{fmt(l/a)} and {fmt(l/a**2)}", f"{fmt(a)} and {fmt(a)}"], f"μ = α/λ = {fmt(a/l)}; σ² = α/λ² = {fmt(a/l**2)}.")
add(f"{S}-2", "13-2g", "The sum of α independent Exp(λ) variables has which distribution?", "Gamma(α, λ)", ["Exp(αλ)", "Normal", "Poisson(αλ)", "Chi-square(α)"], "Gamma = waiting time until the α-th event.")
add(f"{S}-2", "13-2h", "Customers arrive at 2 per minute. P(the 3rd customer arrives after 2 minutes)?", 13 * math.exp(-4), [1 - 13 * math.exp(-4), math.exp(-4), 5 * math.exp(-4), 0.5],
    "X > 2 ⇔ at most 2 arrivals in 2 min, N ~ Po(4): e^(−4)(1 + 4 + 8) = 13e^(−4) = 0.2381.")
add(f"{S}-2", "13-2i", "χ²ν is the Gamma distribution with:", "α = ν/2 and λ = 1/2", ["α = ν and λ = 1", "α = 1/2 and λ = ν/2", "α = 2 and λ = ν", "α = ν and λ = 2"], "So its mean is ν and its variance 2ν.")
for nu in (5, 10, 20):
    add(f"{S}-2", "13-2j", f"X ~ χ² with {nu} degrees of freedom. E(X) and Var(X)?", f"{nu} and {2*nu}", [f"{2*nu} and {nu}", f"{nu} and {nu}", f"{nu/2} and {nu}", f"{nu-1} and {2*(nu-1)}"], f"Mean ν = {nu}; variance 2ν = {2*nu}.")
add(f"{S}-2", "13-2k", "For a sample of n from N(μ, σ²) with μ unknown, (n − 1)S²/σ² follows:", "χ² with n − 1 degrees of freedom", ["χ² with n degrees of freedom", "N(0, 1)", "t with n degrees of freedom", "F(n, n − 1)"], "One degree of freedom is lost by estimating μ with x̄.")
add(f"{S}-2", "13-2l", "If Z ~ N(0, 1), then Z² follows:", "χ² with 1 degree of freedom", ["N(0, 1)", "χ² with 2 df", "Exp(1)", "t with 1 df"], "Key link between the normal and chi-square.")

# L2 uniform
for a, b in ((0, 10), (2, 6), (2500, 4500)):
    add(f"{S}-3", "13-3a", f"X ~ U({a}, {b}). E(X) and Var(X)?", f"{fmt((a+b)/2)} and {fmt((b-a)**2/12)}", [f"{fmt((a+b)/2)} and {fmt((b-a)/12)}", f"{fmt((b-a)/2)} and {fmt((b-a)**2/12)}", f"{fmt((a+b)/2)} and {fmt((b-a)**2/4)}", f"{fmt(b/2)} and {fmt(b*b/12)}"],
        f"μ = (α + β)/2 = {fmt((a+b)/2)}; σ² = (β − α)²/12 = {fmt((b-a)**2/12)}.")
for a, b, lo, hi in ((0, 10, 2, 9), (2500, 4500, 3000, 3800), (0, 20, 5, 8)):
    add(f"{S}-3", "13-3b", f"X ~ U({a}, {b}). P({lo} < X < {hi})?", (hi - lo) / (b - a), [hi / b, (hi - lo) / b if a else (hi - lo) / (b - a) + 0.1, lo / (b - a), 0.5], f"(b − a)/(β − α) = ({hi} − {lo})/({b} − {a}) = {fmt((hi-lo)/(b-a))}.")
add(f"{S}-3", "13-3c", "The cdf of U(α, β) for α ≤ x ≤ β is:", "(x − α)/(β − α)", ["x/(β − α)", "(β − x)/(β − α)", "1/(β − α)", "(x + α)/(α + β)"], "Area of a rectangle of height 1/(β − α) from α to x.")
add(f"{S}-3", "13-3d", "In a uniform distribution, intervals of equal length within the range have:", "equal probability", ["probability proportional to their midpoint", "probability that increases to the right", "zero probability", "probability 1"], "Flat density → equal widths give equal areas.")

# L3 normal
add(f"{S}-4", "13-4a", "Which is NOT true of every normal distribution?", "Its standard deviation is 1", ["It is symmetric about μ", "Mean = median = mode", "Total area is 1", "It is bell-shaped"], "Only the STANDARD normal has σ = 1.")
add(f"{S}-4", "13-4b", "The empirical rule says about what % lies within μ ± 3σ?", "99.7%", ["99.8%", "95%", "68%", "100%"], "68 – 95 – 99.7. (The slide's 99.8% is a typo.)")
add(f"{S}-4", "13-4c", "A larger σ makes the normal curve:", "wider and flatter", ["narrower and taller", "shift right", "skewed", "unchanged"], "More spread; the area must stay 1, so it gets lower.")
for mu, sd, x in ((300, 5, 305), (300, 5, 291), (12, 2, 17), (500, 10, 480), (62, 12, 40)):
    z = (x - mu) / sd
    if x > mu:
        v = 1 - Phi(z); q = f"X ~ N({mu}, {sd}²). Find P(X > {x})."; e = f"z = ({x} − {mu})/{sd} = {fmt(z,2)}; P = 1 − Φ({fmt(z,2)}) = 1 − {fmt(Phi(z))} = {fmt(v)}."
        wr = [Phi(z), 1 - Phi(z / 2), Phi(-z / 2), 0.5 - v]
    else:
        v = Phi(z); q = f"X ~ N({mu}, {sd}²). Find P(X < {x})."; e = f"z = ({x} − {mu})/{sd} = {fmt(z,2)}; P = Φ({fmt(z,2)}) = 1 − Φ({fmt(-z,2)}) = {fmt(v)}."
        wr = [1 - v, Phi(z / 2), Phi(-z) - 0.5, 0.5 - v]
    add(f"{S}-4", "13-4d", q, v, wr, e)
for mu, sd, p in ((62, 12, 0.10), (14, 1.5, 0.05), (160, 6, 0.05)):
    zz = iPhi(1 - p); x = mu + round(zz, 3) * sd
    add(f"{S}-4", "13-4e", f"X ~ N({mu}, {sd}²). Find the value exceeded by only the top {int(p*100)}%.", round(x, 2), [round(mu + 1.96 * sd, 2) if p == 0.05 else round(mu + 1.645 * sd, 2), round(mu - zz * sd, 2), round(mu + sd, 2), round(mu + p * sd, 2)],
        f"Φ(z) = {1-p} ⇒ z = {round(zz,3)}; x = μ + zσ = {mu} + {round(zz,3)} × {sd} = {round(x,2)}.")
add(f"{S}-4", "13-4f", "X ~ N(100, 36) and P(X > a) = 0.1093. Find a.", 107.38, [106.0, 113.38, 101.23, 92.62], "Φ((a − 100)/6) = 0.8907 ⇒ z = 1.23 ⇒ a = 100 + 6 × 1.23 = 107.38.")
add(f"{S}-4", "13-4g", "Lengths ~ N(μ, 6²) and 4.78% exceed 82 cm. Find μ.", 72, [76, 82, 70, 74], "Φ((82 − μ)/6) = 0.9522 ⇒ z = 1.667 ⇒ μ = 82 − 10 = 72.")
add(f"{S}-4", "13-4h", "For Z ~ N(0, 1), Φ(−z) equals:", "1 − Φ(z)", ["Φ(z)", "−Φ(z)", "Φ(z) − 1", "1/Φ(z)"], "Symmetry about 0.")

# L4 normal approx to binomial
add(f"{S}-5", "13-5a", "The normal approximation to Bin(n, p) is appropriate when:", "np ≥ 5 and n(1 − p) ≥ 5", ["n < 10", "p < 0.01", "np < 5", "only when p = 0.5"], "Rule of thumb from the lecture.")
add(f"{S}-5", "13-5b", "With the continuity correction, P(X ≤ 10) for a binomial becomes:", "P(Y < 10.5)", ["P(Y < 9.5)", "P(Y < 10)", "P(Y > 10.5)", "P(Y < 11)"], "≤ k includes k, so go up to k + 0.5.")
add(f"{S}-5", "13-5c", "With the continuity correction, P(X > 160) becomes:", "P(Y > 160.5)", ["P(Y > 159.5)", "P(Y > 160)", "P(Y < 160.5)", "P(Y > 161)"], "> k excludes k, so start at k + 0.5.")
add(f"{S}-5", "13-5d", "With the continuity correction, P(4 ≤ X ≤ 7) becomes:", "P(3.5 < Y < 7.5)", ["P(4.5 < Y < 6.5)", "P(4 < Y < 7)", "P(3.5 < Y < 6.5)", "P(4.5 < Y < 7.5)"], "Extend 0.5 below the lowest and 0.5 above the highest value.")
for n, p, lo, hi in ((400, 0.35, 120, 150), (200, 0.3, 50, 70), (16, 0.5, 6, 10)):
    m = n * p; s = math.sqrt(n * p * (1 - p)); z1 = (lo - 0.5 - m) / s; z2 = (hi + 0.5 - m) / s; v = Phi(z2) - Phi(z1)
    add(f"{S}-5", "13-5e", f"X ~ Bin({n}, {p}). Using the normal approximation, P({lo} ≤ X ≤ {hi}) ≈", v,
        [Phi((hi - m) / s) - Phi((lo - m) / s), Phi(z2), 1 - Phi(z1), v / 2],
        f"μ = {fmt(m)}, σ = √{fmt(n*p*(1-p))} = {fmt(s,3)}. P({lo-0.5} < Y < {hi+0.5}) = Φ({fmt(z2,2)}) − Φ({fmt(z1,2)}) = {fmt(v)}.")

# L5 normal approx to Poisson
add(f"{S}-6", "13-6a", "For large λ, Po(λ) is approximated by:", "N(λ, λ)", ["N(λ, λ²)", "N(0, 1)", "N(λ, √λ)", "Exp(λ)"], "Mean = variance = λ, so N(λ, λ).")
for lam, lo, hi in ((25, 23, 27), (36, 30, 40), (49, 45, 55)):
    s = math.sqrt(lam); v = Phi((hi + 0.5 - lam) / s) - Phi((lo - 0.5 - lam) / s)
    add(f"{S}-6", "13-6b", f"X ~ Po({lam}). Using the normal approximation, P({lo} ≤ X ≤ {hi}) ≈", v, [Phi((hi - lam) / s) - Phi((lo - lam) / s), Phi((hi + 0.5 - lam) / s), v / 2, 1 - v],
        f"N({lam}, {lam}), σ = {fmt(s,3)}. P({lo-0.5} < Y < {hi+0.5}) = Φ({fmt((hi+0.5-lam)/s,2)}) − Φ({fmt((lo-0.5-lam)/s,2)}) = {fmt(v)}.")
for lam, x in ((36, 45), (25, 30), (49, 60)):
    s = math.sqrt(lam); v = 1 - Phi((x + 0.5 - lam) / s)
    add(f"{S}-6", "13-6c", f"X ~ Po({lam}). Using the normal approximation, P(X > {x}) ≈", v, [1 - Phi((x - 0.5 - lam) / s), 1 - Phi((x - lam) / s), Phi((x + 0.5 - lam) / s), v * 2],
        f"P(X > {x}) = P(Y > {x+0.5}) = 1 − Φ({fmt((x+0.5-lam)/s,2)}) = {fmt(v)}.")
add(f"{S}-6", "13-6d", "Leaving out the continuity correction usually makes the normal approximation:", "less accurate", ["more accurate", "exactly equal to the Poisson", "impossible to calculate", "always larger"], "Lecture: 0.383 with the correction vs 0.311 without (exact 0.3827).")

# L6 sums, sample mean, CLT
add(f"{S}-7", "13-7a", "X ~ N(μ₁, σ₁²), Y ~ N(μ₂, σ₂²) independent. X − Y ~", "N(μ₁ − μ₂, σ₁² + σ₂²)", ["N(μ₁ − μ₂, σ₁² − σ₂²)", "N(μ₁ + μ₂, σ₁² + σ₂²)", "N(μ₁ − μ₂, (σ₁ − σ₂)²)", "N(0, 1)"], "Variances always ADD.")
for (m1, v1), (m2, v2), c in (((60, 16), (70, 9), 140), ((15, 4), (25, 12), 45), ((20, 9), (12, 16), 40)):
    s = math.sqrt(v1 + v2); v = 1 - Phi((c - m1 - m2) / s) if c > m1 + m2 else Phi((c - m1 - m2) / s)
    word = ">" if c > m1 + m2 else "<"
    v = 1 - Phi((c - m1 - m2) / s)
    add(f"{S}-7", "13-7b", f"X ~ N({m1}, {v1}), Y ~ N({m2}, {v2}) independent. P(X + Y > {c})?", v, [Phi((c - m1 - m2) / s), 1 - Phi((c - m1 - m2) / (v1 + v2)), 1 - Phi((c - m1 - m2) / math.sqrt(abs(v1 - v2))), v / 2],
        f"X + Y ~ N({m1+m2}, {v1+v2}); z = ({c} − {m1+m2})/{fmt(s,3)} = {fmt((c-m1-m2)/s,2)}; P = {fmt(v)}.")
add(f"{S}-7", "13-7c", "X ~ N(50, 25). Var(3X) and Var(X₁ + X₂ + X₃) (independent copies) are:", "225 and 75", ["75 and 225", "75 and 75", "225 and 225", "15 and 25"], "Var(3X) = 9 × 25 = 225; sum of three = 25 × 3 = 75.")
for mu, sd, n in ((60, 4, 15), (150, 12, 16), (40, 12, 36)):
    add(f"{S}-7", "13-7d", f"A sample of {n} from a population with σ = {sd}. Standard error of x̄?", sd / math.sqrt(n), [sd / n, sd, sd * sd / n, sd * math.sqrt(n)], f"σ/√n = {sd}/√{n} = {fmt(sd/math.sqrt(n))}.")
for mu, sd, n, c in ((150, 12, 16, 156), (60, 4, 15, 58), (40, 12, 36, 37)):
    se = sd / math.sqrt(n); z = (c - mu) / se; v = 1 - Phi(z) if c > mu else Phi(z)
    add(f"{S}-7", "13-7e", f"X ~ N({mu}, {sd}²), n = {n}. P(x̄ {'>' if c > mu else '<'} {c})?", v, [1 - Phi((c - mu) / sd) if c > mu else Phi((c - mu) / sd), 1 - v, v / 2, Phi(abs(z)) - 0.5],
        f"SE = {sd}/√{n} = {fmt(se,4)}; z = ({c} − {mu})/{fmt(se,4)} = {fmt(z,2)}; P = {fmt(v)}.")
add(f"{S}-7", "13-7f", "The Central Limit Theorem says that for large n the sample mean is approximately normal:", "whatever the shape of the population (finite mean and variance)", ["only if the population is normal", "only for symmetric populations", "only when n < 30", "only for discrete populations"], "That is what makes the CLT so useful.")
add(f"{S}-7", "13-7g", "n = 48 from U(0, 10). By the CLT, x̄ ≈", "N(5, 25/144)", ["N(5, 25/3)", "N(5, 10/48)", "N(0, 1)", "U(0, 10)"], "μ = 5, σ² = 100/12 = 25/3; σ²/n = (25/3)/48 = 25/144.")

# L7 beta, t, F
add(f"{S}-8", "13-8a", "The Beta distribution is used to model:", "proportions between 0 and 1", ["waiting times", "counts of events", "any real number", "ratios of variances"], "X lives on (0, 1).")
for a, b in ((4, 3), (2, 8), (2, 5)):
    add(f"{S}-8", "13-8b", f"X ~ Beta({a}, {b}). E(X)?", a / (a + b), [b / (a + b), a / b, a * b / (a + b)**2, 0.5], f"μ = α/(α + β) = {a}/{a+b} = {fmt(a/(a+b))}.")
add(f"{S}-8", "13-8c", "f(x) = kx³(1 − x)² on (0, 1). Find k.", 60, [12, 30, 20, 120], "Beta(4, 3): k = Γ(7)/(Γ(4)Γ(3)) = 720/(6 × 2) = 60.")
add(f"{S}-8", "13-8d", "Beta(1, 1) is the same as:", "U(0, 1)", ["N(0, 1)", "Exp(1)", "χ²₁", "t₁"], "f(x) = 1 on (0, 1).")
add(f"{S}-8", "13-8e", "Compared with N(0, 1), the t distribution:", "has heavier tails and approaches N(0, 1) as df increase", ["has lighter tails", "is skewed", "is always narrower", "has mean ν"], "More extreme values; t → Z for large ν.")
add(f"{S}-8", "13-8f", "For a sample of n from N(μ, σ²) with σ unknown, (x̄ − μ)/(S/√n) follows:", "t with n − 1 df", ["N(0, 1)", "t with n df", "χ² with n − 1 df", "F(1, n)"], "Replacing σ by S changes Z into t.")
add(f"{S}-8", "13-8g", "Var(T) for T ~ t with ν = 6 degrees of freedom is:", 1.5, [1, 6, 0.75, 3], "ν/(ν − 2) = 6/4 = 1.5.")
add(f"{S}-8", "13-8h", "Find c such that 1% of the t₁₁ distribution lies outside (−c, c).", 3.106, [2.718, 2.201, 3.355, 2.576], "Each tail 0.005: t₀.₀₀₅(11) = 3.106.")
add(f"{S}-8", "13-8i", "F = (U/ν₁)/(V/ν₂) with U, V independent chi-square. Which is TRUE?", "1/F ~ F(ν₂, ν₁)", ["1/F ~ F(ν₁, ν₂)", "F can be negative", "the order of df does not matter", "F is symmetric"], "Swapping numerator and denominator swaps the df.")
add(f"{S}-8", "13-8j", "Lower 5% point of F(8, 12), given F₀.₀₅(12, 8) = 3.28:", 0.305, [3.28, 2.85, 0.351, 0.05], "F₁₋α(ν₁, ν₂) = 1/F_α(ν₂, ν₁) = 1/3.28 = 0.305.")
add(f"{S}-8", "13-8k", "Independent samples n₁, n₂ from normals with equal variances: S₁²/S₂² follows:", "F(n₁ − 1, n₂ − 1)", ["F(n₁, n₂)", "t(n₁ + n₂ − 2)", "χ²(n₁ − 1)", "N(0, 1)"], "Each (n − 1)S²/σ² is chi-square; the σ²'s cancel.")
add(f"{S}-8", "13-8l", "If T ~ t_ν, then T² follows:", "F(1, ν)", ["F(ν, 1)", "χ²_ν", "t_{2ν}", "N(0, 1)"], "T² = (Z²/1)/(U/ν).")

# =====================================================================  DA1002
S = "DA1002"
add(f"{S}-1", "02-1a", "A numerical summary of a POPULATION is called a:", "parameter", ["statistic", "variable", "observation", "sample"], "Parameter ↔ population; statistic ↔ sample.")
add(f"{S}-1", "02-1b", "The average height of 50 randomly chosen students is a:", "statistic", ["parameter", "population", "variable", "census"], "It describes a sample.")
add(f"{S}-1", "02-1c", "Summarising data without drawing conclusions beyond it is:", "descriptive statistics", ["inferential statistics", "probability theory", "sampling", "hypothesis testing"], "Inference generalises from a sample to a population.")
add(f"{S}-1", "02-1d", "Concluding 'student B is better than A' from their assignment averages is an example of:", "statistical inference", ["descriptive statistics", "data collection", "a parameter", "a census"], "It generalises beyond the data.")
add(f"{S}-1", "02-1e", "A probability always lies:", "between 0 and 1 inclusive", ["between −1 and 1", "above 0 only", "between 0 and 100", "below 1 only"], "0 = impossible, 1 = certain.")
add(f"{S}-1", "02-1f", "A characteristic measured on each element (e.g. height) is a:", "variable", ["parameter", "observation", "population", "datum"], "An observation is one value of that variable.")
# counting
add(f"{S}-2", "02-2a", "Piyal has 4 T-shirts and 2 shirts and wears ONE top. Number of choices:", 6, [8, 2, 24], "Either/or → add: 4 + 2.")
add(f"{S}-2", "02-2b", "6 tops, 3 bottoms, 2 pairs of shoes. Number of outfits:", 36, [11, 18, 72], "And-then → multiply: 6 × 3 × 2.")
add(f"{S}-2", "02-2c", "Arrangements of the letters of STATISTICS:", "50,400", ["3,628,800", "604,800", "100,800"], "10!/(3! 3! 2!) = 50,400.")
add(f"{S}-2", "02-2d", "Arrangements of MISSISSIPPI:", "34,650", ["39,916,800", "69,300", "415,800"], "11!/(4! 4! 2!) = 34,650.")
add(f"{S}-2", "02-2e", "5 people around a round table (clockwise ≠ anticlockwise):", 24, [120, 12, 60], "(n − 1)! = 4! = 24.")
add(f"{S}-2", "02-2f", "Different bracelets from 5 different beads (can be flipped):", 12, [24, 120, 60], "(n − 1)!/2 = 24/2 = 12.")
add(f"{S}-2", "02-2g", "Ways to choose a president, VP, treasurer and secretary from 24 members:", "255,024", ["10,626", "331,776", "24"], "Order matters: ²⁴P₄ = 24 × 23 × 22 × 21.")
add(f"{S}-2", "02-2h", "Number of 4-card hands from 52 cards:", "270,725", ["6,497,400", "52", "2,598,960"], "Order doesn't matter: ⁵²C₄.")
add(f"{S}-2", "02-2i", "Committee of 5 from 7 men and 6 women with at least 3 men:", 756, [525, 1287, 231], "⁷C₃⁶C₂ + ⁷C₄⁶C₁ + ⁷C₅ = 525 + 210 + 21.")
add(f"{S}-2", "02-2j", "Arrangements of LEADING with the vowels E, A, I together:", 720, [5040, 120, 144], "Glue the vowels: 5! × 3! = 720.")
add(f"{S}-2", "02-2k", "10 books on a shelf, a particular pair NEVER together:", "2,903,040", ["725,760", "3,628,800", "362,880"], "10! − 9! × 2! = 3,628,800 − 725,760.")
add(f"{S}-2", "02-2l", "Stop at 4 of 12 stations, no two consecutive:", 126, [495, 70, 210], "ⁿ⁻ᵏ⁺¹Cₖ = ⁹C₄ = 126.")
add(f"{S}-2", "02-2m", "Sum of the numbers in row 8 of Pascal's triangle (top row = 0):", 256, [128, 64, 512], "ΣⁿCᵣ = 2ⁿ = 2⁸.")
add(f"{S}-2", "02-2n", "Ranil can invite any number (1 to 7) of his 7 friends. Possible lists:", 127, [128, 7, 5040], "2⁷ − 1 (exclude inviting nobody).")
add(f"{S}-2", "02-2o", "Which situation is a PERMUTATION (order matters)?", "Electing a president and a secretary", ["Choosing 3 people for a committee", "Dealing a hand of cards", "Selecting 4 letters from RANDOMLY", "Choosing 2 juniors and 2 seniors to attend"], "Different posts → swapping people changes the result.")
add(f"{S}-2", "02-2p", "ⁿCᵣ is related to ⁿPᵣ by:", "ⁿCᵣ = ⁿPᵣ / r!", ["ⁿCᵣ = ⁿPᵣ × r!", "ⁿCᵣ = ⁿPᵣ / (n − r)!", "ⁿCᵣ = ⁿPᵣ", "ⁿCᵣ = r! / ⁿPᵣ"], "Each group of r appears r! times among the ordered lists.")
# sets / events
add(f"{S}-3", "02-3a", "Rolling a die: A = even, B = odd. A and B are:", "mutually exclusive AND exhaustive", ["mutually exclusive only", "exhaustive only", "neither", "independent"], "No overlap, and together they give S.")
add(f"{S}-3", "02-3b", "Rolling a die: prime {2, 3, 5} and composite {4, 6} are:", "mutually exclusive but NOT exhaustive", ["exhaustive but not exclusive", "both", "neither", "equally likely"], "1 is missing, so not exhaustive.")
add(f"{S}-3", "02-3c", "Two coins: 'at least one head' and 'at least one tail' are:", "exhaustive but NOT mutually exclusive", ["mutually exclusive", "both", "neither", "impossible events"], "HT and TH are in both.")
add(f"{S}-3", "02-3d", "Tossing a coin until the first tail gives a sample space that is:", "discrete and infinite", ["discrete and finite", "continuous", "empty", "has exactly 2 points"], "{T, HT, HHT, …} is countably infinite.")
add(f"{S}-3", "02-3e", "C = {1,2,3,4}, D = {3,4,5}. C ∩ D =", "{3, 4}", ["{1,2,3,4,5}", "{1, 2}", "{5}"], "Elements in both.")
add(f"{S}-3", "02-3f", "De Morgan's law: (A ∪ B)ᶜ =", "Aᶜ ∩ Bᶜ", ["Aᶜ ∪ Bᶜ", "A ∩ B", "A ∪ Bᶜ"], "Not (A or B) = not A and not B.")
add(f"{S}-3", "02-3g", "'Only A occurs' (of events A, B, C) is:", "A ∩ Bᶜ ∩ Cᶜ", ["A ∪ B ∪ C", "A ∩ B ∩ C", "Aᶜ ∩ Bᶜ ∩ Cᶜ"], "A happens, B and C do not.")
add(f"{S}-3", "02-3h", "'None of A, B, C occurs' is:", "(A ∪ B ∪ C)ᶜ", ["A ∩ B ∩ C", "(A ∩ B ∩ C)ᶜ", "Aᶜ ∪ Bᶜ ∪ Cᶜ"], "= Aᶜ ∩ Bᶜ ∩ Cᶜ.")
add(f"{S}-3", "02-3i", "A ∪ Aᶜ equals:", "S", ["∅", "A", "Aᶜ"], "An event and its complement cover the sample space.")
# probability rules
add(f"{S}-4", "02-4a", "P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.2. P(A ∪ B) =", 0.7, [0.9, 0.2, 0.5], "0.5 + 0.4 − 0.2.")
add(f"{S}-4", "02-4b", "P(A ∩ B) = 0.12, P(B) = 0.4. P(A | B) =", 0.3, [0.048, 0.12, 0.52], "P(A ∩ B)/P(B).")
add(f"{S}-4", "02-4c", "A and B are independent with P(A) = 0.3, P(B) = 0.5. P(A ∩ B) =", 0.15, [0.8, 0.65, 0.2], "Independent → multiply.")
add(f"{S}-4", "02-4d", "Mutually exclusive events with P(A), P(B) > 0 are:", "never independent", ["always independent", "independent only if P(A) = P(B)", "complements"], "P(A ∩ B) = 0 ≠ P(A)P(B).")
add(f"{S}-4", "02-4e", "Two cards without replacement. P(both aces) =", "1/221", ["1/169", "1/13", "4/52"], "4/52 × 3/51 = 1/221.")
add(f"{S}-4", "02-4f", "Two dice. P(at least one six) =", "11/36", ["1/36", "1/3", "1/6"], "1 − (5/6)² = 11/36.")
add(f"{S}-4", "02-4g", "Machines make 50%, 30%, 20% with defect rates 2%, 3%, 5%. P(defective) =", 0.029, [0.033, 0.1, 0.02], "Total probability: 0.010 + 0.009 + 0.010.")
add(f"{S}-4", "02-4h", "Same machines: given a defective item, P(it came from the 20% machine) =", round(0.010 / 0.029, 4), [0.2, 0.05, round(0.009 / 0.029, 4)], "Bayes: 0.010/0.029.")
add(f"{S}-4", "02-4i", "Which is an axiom of probability?", "P(S) = 1", ["P(A ∪ B) = P(A) + P(B) always", "P(A) > 0", "P(A | B) = P(A)"], "Axioms: P(A) ≥ 0, P(S) = 1, additivity for disjoint events.")
add(f"{S}-4", "02-4j", "P(Aᶜ) =", "1 − P(A)", ["P(A)", "1 + P(A)", "P(A)/2"], "Complement rule.")

# =====================================================================  DA1004
S = "DA1004"
add(f"{S}-1", "04-1a", "Which is NOT a basic managerial function?", "Working", ["Planning", "Organising", "Leading", "Controlling"], "P-O-L-C.")
add(f"{S}-1", "04-1b", "Which is NOT a SMART characteristic?", "Technical", ["Specific", "Measurable", "Attainable", "Relevant"], "SMART = Specific, Measurable, Attainable, Relevant, Timely.")
add(f"{S}-1", "04-1c", "Correct order of the strategic management process:", "Formulation, Implementation, Evaluation", ["Implementation, Formulation, Evaluation", "Evaluation, Formulation, Implementation", "Formulation, Evaluation, Implementation"], "Plan it, do it, check it.")
add(f"{S}-1", "04-1d", "'Trade restrictions such as tariffs' belong to which PEST factor?", "Political", ["Economic", "Social", "Technological"], "Government policy → political.")
add(f"{S}-1", "04-1e", "In SWOT, which factors are INTERNAL?", "Strengths and Weaknesses", ["Opportunities and Threats", "Strengths and Opportunities", "Weaknesses and Threats"], "S/W internal; O/T external.")
add(f"{S}-1", "04-1f", "Which is NOT one of Porter's Five Forces?", "Government subsidies", ["Threat of new entrants", "Bargaining power of suppliers", "Threat of substitutes", "Rivalry among competitors"], "Five: entrants, suppliers, buyers, substitutes, rivalry.")
add(f"{S}-1", "04-1g", "Which is NOT part of Ansoff's matrix?", "Product orientation", ["Market penetration", "Product development", "Market development", "Diversification"], "Ansoff has four growth strategies.")
add(f"{S}-1", "04-1h", "The riskiest Ansoff strategy is:", "Diversification", ["Market penetration", "Product development", "Market development"], "New products in new markets.")
add(f"{S}-1", "04-1i", "A bank starting to sell insurance is an example of:", "related diversification", ["unrelated diversification", "market penetration", "vertical integration only"], "Same broad industry, shared assets.")
add(f"{S}-1", "04-1j", "A main purpose of planning is to:", "provide direction and reduce uncertainty", ["eliminate control", "increase waste", "replace leadership"], "Also minimise waste and set standards for control.")
add(f"{S}-1", "04-1k", "'Management is doing things right; leadership is doing the right thing' links management with:", "efficiency", ["effectiveness", "motivation", "vision"], "Leadership ↔ effectiveness.")
add(f"{S}-2", "04-2a", "A TALL structure has:", "many levels and narrow spans of control", ["few levels and wide spans", "no hierarchy", "only one manager"], "Flat = few levels, wide spans.")
add(f"{S}-2", "04-2b", "A disadvantage of a tall structure is:", "slow decision making and communication", ["too few promotion opportunities", "weak supervision", "managers overloaded with subordinates"], "Messages pass through many levels.")
add(f"{S}-2", "04-2c", "Grouping people by HR, Sales, Finance is a:", "functional structure", ["divisional structure", "matrix structure", "flat structure"], "By activity.")
add(f"{S}-2", "04-2d", "A disadvantage of a divisional structure is:", "duplication of resources across divisions", ["slow response to customers", "no focus on products", "hard supervision of specialists"], "Each division has its own functions.")
add(f"{S}-2", "04-2e", "An employee reporting to both a project manager and a functional manager works in a:", "matrix structure", ["tall structure", "functional structure", "divisional structure"], "Two bosses.")
add(f"{S}-3", "04-3a", "Which is NOT a style of leadership?", "Military", ["Laissez-faire", "Autocratic", "Democratic", "Team leadership"], "2024 MCQ.")
add(f"{S}-3", "04-3b", "Managers who avoid trouble to protect their job and seniority are, on the Managerial Grid:", "Impoverished", ["Country club", "Team leader", "Authority compliance", "Middle-of-the-road"], "Low people, low task.")
add(f"{S}-3", "04-3c", "High concern for people, low concern for production is:", "Country club", ["Impoverished", "Team leader", "Authority compliance"], "Friendly but not very productive.")
add(f"{S}-3", "04-3d", "Trait theory assumes leaders are:", "born", ["trained", "elected", "replaceable by rules"], "Behavioural theory: leaders can be trained.")
add(f"{S}-3", "04-3e", "The leader decides alone and expects quick implementation:", "Autocratic", ["Democratic", "Laissez-faire", "Transformational"], "Boss-centred.")
add(f"{S}-3", "04-3f", "Found to be the least satisfying and least effective style:", "Laissez-faire", ["Democratic", "Transformational", "Coaching"], "Hands-off with no direction.")
add(f"{S}-3", "04-3g", "Rewards in exchange for meeting objectives describes:", "Transactional leadership", ["Charismatic", "Transformational", "Visionary"], "An exchange process; keeps the status quo.")
add(f"{S}-4", "04-4a", "Which is NOT a Balanced Scorecard perspective?", "Motivation", ["Financial", "Customer", "Internal process", "Learning and growth"], "Four perspectives.")
add(f"{S}-4", "04-4b", "Inspecting raw materials before production is:", "feedforward control", ["concurrent control", "feedback control", "no control"], "Before = feedforward.")
add(f"{S}-4", "04-4c", "A customer survey after the service is:", "feedback control", ["feedforward control", "concurrent control", "planning"], "After = feedback.")
add(f"{S}-4", "04-4d", "The first step of the control process is:", "setting standards", ["taking corrective action", "measuring performance", "comparing performance"], "Set → measure → compare → act.")
add(f"{S}-4", "04-4e", "The BSC adds non-financial measures because financial metrics are:", "backward-looking", ["always wrong", "too forward-looking", "not measurable"], "BSC uses leading indicators.")
add(f"{S}-5", "04-5a", "Correct order of Maslow's needs (bottom to top):", "Physiological, safety, belonging, esteem, self-actualisation", ["Physiological, belonging, safety, esteem, self-actualisation", "Safety, physiological, esteem, belonging, self-actualisation", "Physiological, esteem, belonging, safety, self-actualisation"], "2024 MCQ.")
add(f"{S}-5", "04-5b", "Which Maslow level CANNOT be mapped to Herzberg's hygiene factors?", "Esteem", ["Belongingness", "Safety", "Physiological"], "Esteem and self-actualisation ↔ motivators.")
add(f"{S}-5", "04-5c", "Which is a Herzberg MOTIVATOR?", "Recognition", ["Rate of pay", "Job security", "Working conditions", "Company policies"], "The others are hygiene factors.")
add(f"{S}-5", "04-5d", "The absence of hygiene factors leads to:", "dissatisfaction", ["motivation", "self-actualisation", "no effect at all"], "Their presence only prevents dissatisfaction.")
add(f"{S}-5", "04-5e", "Equity theory says motivation depends on:", "fairness of one's outcome/input ratio compared with others", ["pay only", "the hierarchy of needs", "the number of hygiene factors"], "A process theory.")
add(f"{S}-5", "04-5f", "Taylor's early theory (1911) held that people work mainly for:", "money", ["recognition", "self-actualisation", "belonging"], "Piece-rate pay.")
add(f"{S}-5", "04-5g", "Maslow and Herzberg are examples of:", "content theories", ["process theories", "reinforcement theories", "control systems"], "WHAT motivates.")

# =====================================================================  DA1005 (outputs verified in Excel)
S = "DA1005"
add(f"{S}-1", "05-1a", "Every Excel formula must start with:", "=", ["#", "@", "$"], "Without = Excel treats the entry as text or a number, not a calculation.")
add(f"{S}-1", "05-1b", "=7+8*3/2-4 returns:", 15, [18.5, 3.5, 11], "Multiply/divide first: 7 + 12 − 4.")
add(f"{S}-1", "05-1c", "In $A2, which part stays fixed when copied?", "the column A", ["the row 2", "both", "neither"], "$ before the column letter fixes the column.")
add(f"{S}-1", "05-1d", "=A1+B1 copied from row 1 to row 2 becomes:", "=A2+B2", ["=A1+B1", "=B1+C1", "=A2+B1"], "Relative references move.")
add(f"{S}-1", "05-1e", "Which counts cells that contain NUMBERS only?", "COUNT", ["COUNTA", "COUNTBLANK", "SUM"], "COUNTA counts any non-empty cell.")
add(f"{S}-1", "05-1f", "Which key cycles a reference through $A$1, A$1, $A1, A1?", "F4", ["F2", "F9", "Ctrl+Z"], "Click inside the reference in the formula bar and press F4 to step through absolute, mixed and relative forms. (F2 edits a cell, F9 recalculates.)")
add(f"{S}-2", "05-2a", "Which formula gives 'Pass' when E2 ≥ 50, otherwise 'Fail'?", '=IF(E2>=50,"Pass","Fail")', ['=IF(E2>50,"Fail","Pass")', '=IF("Pass",E2>=50,"Fail")', '=IF(E2>=50;Pass;Fail)'], "IF(condition, value if true, value if false).")
add(f"{S}-2", "05-2b", '=IF(AND(1=1,2>3),"Y","N") returns:', "N", ["Y", "TRUE", "#VALUE!"], "AND needs ALL tests true; 2 > 3 is false.")
add(f"{S}-2", "05-2c", '=IF(OR(1=1,2>3),"Y","N") returns:', "Y", ["N", "FALSE", "#VALUE!"], "OR needs ANY test true.")
add(f"{S}-2", "05-2d", "Average score of females (gender in A2:A12, score in B2:B12):", '=AVERAGEIF(A2:A12,"F",B2:B12)', ['=AVERAGEIF(B2:B12,"F",A2:A12)', '=AVERAGE(A2:A12,"F")', '=AVERAGEIFS(A2:A12,"F",B2:B12)'], "AVERAGEIF(range to test, criteria, range to average).")
add(f"{S}-2", "05-2e", "Total of G2:G11 where A is 'Spot' AND C ≥ 1000:", '=SUMIFS(G2:G11,A2:A11,"Spot",C2:C11,">=1000")', ['=SUMIF(A2:A11,"Spot",G2:G11,">=1000")', '=SUMIFS(A2:A11,"Spot",G2:G11,C2:C11,">=1000")', '=SUM(G2:G11,"Spot",">=1000")'], "In the IFS versions the sum range comes FIRST.")
add(f"{S}-2", "05-2f", "Number of 'Horizon' entries in D2:D11:", '=COUNTIF(D2:D11,"Horizon")', ['=COUNT(D2:D11,"Horizon")', '=SUMIF(D2:D11,"Horizon")', '=COUNTA("Horizon")'], "COUNTIF(range, criteria) counts the cells in the range that match the criteria. COUNT only counts numbers and has no criteria.")
add(f"{S}-3", "05-3a", '=LEN("Bill James") returns:', 10, [9, 11, 12], "The space counts.")
add(f"{S}-3", "05-3b", '=SUBSTITUTE("Statistics","i","##",2) returns:', "Statist##cs", ["Statis##ics", "Sta##istics", "S#a#is#ics"], "Only the 2nd 'i' is replaced.")
add(f"{S}-3", "05-3c", '=FIND("A","Marco Alan Jones",6) returns:', 7, [6, 13, "#VALUE!"], "Case-sensitive; start at position 6 (the space); 'A' is at 7.")
add(f"{S}-3", "05-3d", "Best formula to extract 'Johnson' from 'Mark Johnson' (in A1):", '=RIGHT(A1,LEN(A1)-FIND(" ",A1))', ['=LEFT(A1,FIND(" ",A1)-1)', '=RIGHT(A1,FIND(" ",A1))', '=MID(A1,1,7)'], "Characters after the space = length − position of space.")
add(f"{S}-3", "05-3e", "Combine A1 and B1 with a space between:", '=CONCATENATE(A1," ",B1)', ["=A1&B1", '=COMBINE(A1," ",B1)', '=A1&""&B1'], "Or =A1&\" \"&B1.")
add(f"{S}-3", "05-3f", '=MID("Statistics",5,3) returns:', "ist", ["sti", "tis", "ics"], "Start at character 5, take 3.")
add(f"{S}-3", "05-3g", '=REPLACE("ABCDEFGH",2,4,"hello") returns:', "AhelloFGH", ["AhelloCDEFGH", "ABCDhello", "helloEFGH"], "Removes 4 characters from position 2 (BCDE), inserts 'hello'.")
add(f"{S}-3", "05-3h", "Which search function is NOT case-sensitive?", "SEARCH", ["FIND", "SUBSTITUTE", "EXACT"], "SEARCH(\"a\", \"DATA\") finds the A; FIND is case-sensitive and would not.")
add(f"{S}-4", "05-4a", "Round 334.4 UP to the nearest multiple of 100:", "=CEILING(334.4,100)", ["=ROUND(334.4,-2)", "=ROUNDUP(334.4,0)", "=ROUNDDOWN(334.4,-1)"], "ROUND gives 300; CEILING gives 400.")
add(f"{S}-4", "05-4b", "=ROUNDDOWN(ROUNDUP(37.841,1),-1) returns:", 30, [40, 34, 37.9], "37.841 → 37.9 → down to tens = 30.")
add(f"{S}-4", "05-4c", '=NOT(DELTA("12",15)) returns:', "TRUE", ["FALSE", 1, "#VALUE!"], "DELTA(12, 15) = 0 (numeric text is converted); NOT(0) = TRUE.")
add(f"{S}-4", "05-4d", "=ROUND(1234.5678,-2) returns:", 1200, [1234.57, 1230, 1300], "−2 rounds to hundreds.")
add(f"{S}-4", "05-4e", "=CEILING(40,30) returns:", 60, [30, 40, 90], "Next multiple of 30 at or above 40.")
add(f"{S}-4", "05-4f", "=INT(-2.3) returns:", -3, [-2, 2, -2.3], "INT goes DOWN to the integer below.")
add(f"{S}-5", "05-5a", "Excel's default (US) date format is:", "MM/DD/YYYY", ["DD/MM/YYYY", "YYYY/MM/DD", "YYYY/DD/MM"], "With US regional settings Excel reads 1/15/2004 as 15 January 2004 – month first (2024 paper MCQ).")
add(f"{S}-5", "05-5b", "A date 4 months before 2023/01/08:", '=EDATE("2023/01/08",-4)', ["=EDATE(2023/01/08,-4)", '=EOMONTH("2023/01/08",-4)', "=EDATE('2023/01/08',4)"], "Quotes needed; EOMONTH returns a month end.")
add(f"{S}-5", "05-5c", '=EOMONTH("1998/01/05",2) shows as 35885 because:', "dates are stored as serial numbers until formatted", ["it is an error", "EOMONTH returns days", "the year is wrong"], "Format the cell as a date → 31-Mar-98.")
add(f"{S}-5", "05-5d", "Age in whole years at 2024/03/30 for a birth date in E2:", '=DATEDIF(E2,DATE(2024,3,30),"y")', ['=DATEDIF(DATE(2024,3,30),E2,"y")', "=YEAR(E2)-2024", '=DATEDIF(E2,DATE(2024,3,30),"d")'], "Start date first; 'y' = whole years.")
add(f"{S}-5", "05-5e", "=WEEKDAY(DATE(2024,3,30)) returns 7 because:", "Saturday is day 7 (Sunday = 1)", ["March has 7 weeks", "it is an error", "Monday = 1"], "Default numbering starts at Sunday.")
add(f"{S}-5", "05-5f", "Hours worked from 8:30 to 17:00:", "=(TIME(17,0,0)-TIME(8,30,0))*24", ["=TIME(17,0,0)-TIME(8,30,0)", "=17-8.30", "=HOUR(17-8)"], "A time difference is a fraction of a day; ×24 for hours (8.5).")
add(f"{S}-6", "05-6a", "To filter an Excel table with clickable buttons for each Department, insert a:", "slicer", ["sparkline", "pivot chart", "data validation list"], "Table Design (or Insert) → Insert Slicer → tick Department; each button filters the table to that value.")
add(f"{S}-6", "05-6b", "Average salary for each Department × Level combination is best built with a:", "pivot table (Rows Department, Columns Level, Values Salary as Average)", ["COUNTIF", "pie chart", "sort"], "A two-way pivot table.")
add(f"{S}-6", "05-6c", "Shortcut to convert a range into an Excel Table:", "Ctrl+T", ["Ctrl+P", "Ctrl+Shift+L", "F4"], "Ctrl+T = Insert → Table. (Ctrl+Shift+L only turns filters on; Ctrl+P prints.)")
add(f"{S}-6", "05-6d", "Pivot table values for a numeric field default to:", "Sum", ["Average", "Count", "Max"], "Text fields default to Count.")
add(f"{S}-6", "05-6e", "Best chart to show parts of a whole with few categories:", "Pie chart", ["Line chart", "Scatter plot", "Histogram"], "Add data labels as percentages.")
add(f"{S}-6", "05-6f", "#DIV/0! usually appears when:", "a formula divides by zero or an empty cell (often a missing $)", ["a column is too narrow", "a function name is misspelt", "a reference was deleted"], "#### = narrow column, #NAME? = misspelt, #REF! = deleted reference.")

# ---- extra questions (thin sections) ----
from quizbank_more import extend as _extend
_extend(add)
