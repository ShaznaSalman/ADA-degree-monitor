"""Worked-example questions (every calculation type) for the DA1011 and DA1013 recall papers. All numbers computed."""
import math
from fractions import Fraction as Fr

C = math.comb
def f4(x): return f"{x:.4f}"
def Phi(z): return round(0.5 * (1 + math.erf(round(z, 2) / math.sqrt(2))), 4)
def iPhi(p):
    lo, hi = -6, 6
    for _ in range(100):
        m = (lo + hi) / 2; lo, hi = (m, hi) if 0.5 * (1 + math.erf(m / math.sqrt(2))) < p else (lo, m)
    return (lo + hi) / 2
def bp(n, p, k): return C(n, k) * p**k * (1 - p)**(n - k)
def pp(l, k): return math.exp(-l) * l**k / math.factorial(k)
E = "<b>Example.</b> "

# ------------------------------------------------------------------ DA1011
EX11 = {}
EX11["Lesson 1 · Random variables, pmf and CDF"] = [
 (E + "P(X = 0) = 0.1, P(X = 1) = k, P(X = 2) = 0.3, P(X = 3) = 2k. Find k, P(X ≥ 2) and F(1.5).",
  "Total = 1: 0.1 + k + 0.3 + 2k = 1 → 3k = 0.6 → k = 0.2. P(X ≥ 2) = 0.3 + 0.4 = 0.7. F(1.5) = P(X ≤ 1) = 0.1 + 0.2 = 0.3."),
 (E + "Show that f(x) = x/10, x = 1, 2, 3, 4 is a valid pmf and write its CDF at each value.",
  "All values positive; Σ = (1 + 2 + 3 + 4)/10 = 1 ✓. F(1) = 0.1, F(2) = 0.3, F(3) = 0.6, F(4) = 1."),
]
fx = {x: Fr(x, 10) for x in (1, 2, 3, 4)}; ex = sum(x * p for x, p in fx.items()); ex2 = sum(x * x * p for x, p in fx.items()); vx = ex2 - ex * ex
EX11["Lesson 1 · Mean, variance and MGF"] = [
 (E + "For f(x) = x/10, x = 1, 2, 3, 4, find E(X), E(X²) and Var(X), then E(2X + 3) and Var(2X + 3).",
  f"E(X) = Σ x²/10 = 30/10 = {ex}. E(X²) = Σ x³/10 = 100/10 = {ex2}. Var = {ex2} − {ex}² = {vx}. E(2X + 3) = 2({ex}) + 3 = {2*ex+3}; Var(2X + 3) = 4 × {vx} = {4*vx}."),
 (E + "P(X = 0) = 0.5, P(X = 1) = 0.3, P(X = 2) = 0.2. Write M(t) and use it to find E(X) and Var(X).",
  "M(t) = 0.5 + 0.3eᵗ + 0.2e²ᵗ. M′(t) = 0.3eᵗ + 0.4e²ᵗ → M′(0) = 0.7. M″(t) = 0.3eᵗ + 0.8e²ᵗ → M″(0) = 1.1. Var = 1.1 − 0.7² = 0.61."),
 (E + "M(t) = ½(1 + eᵗ). Identify the distribution and find E(X) and Var(X).",
  "Coefficients: P(X = 0) = ½, P(X = 1) = ½ → Bernoulli(½). M′(0) = ½ = E(X); M″(0) = ½ → Var = ½ − ¼ = ¼."),
]
EX11["Lesson 1 · Discrete uniform (1 to N)"] = [
 (E + "A fair die is rolled. Find E(X), Var(X) and P(X ≥ 5).",
  f"N = 6: E = 7/2 = 3.5; Var = (36 − 1)/12 = 35/12 = {f4(35/12)}; P(X ≥ 5) = 2/6 = 1/3."),
 (E + "A discrete uniform variable on 1…N has variance 10. Find N.", "(N² − 1)/12 = 10 → N² = 121 → N = 11."),
]
EX11["Lesson 2 · Bernoulli and Binomial"] = [
 (E + "X ~ Bin(4, 0.2). Find P(X = 1), P(X ≥ 1) and P(X ≤ 1).",
  f"P(X = 1) = 4 × 0.2 × 0.8³ = {f4(bp(4,.2,1))}. P(X ≥ 1) = 1 − 0.8⁴ = {f4(1-.8**4)}. P(X ≤ 1) = 0.8⁴ + 0.4096 = {f4(.8**4+bp(4,.2,1))}."),
 (E + "A binomial has mean 6 and variance 4.2. Find n and p.", "npq/np = q = 4.2/6 = 0.7 → p = 0.3 → n = 6/0.3 = 20."),
 (E + "A student guesses all 5 questions; each has 4 options. P(exactly 2 correct)? Expected number correct?",
  f"X ~ Bin(5, 0.25): ⁵C₂ (0.25)² (0.75)³ = 10 × 0.0625 × 0.421875 = {f4(bp(5,.25,2))}. E(X) = 5 × 0.25 = 1.25."),
 (E + "Derive the MGF of a Bernoulli(p) variable and hence of Bin(n, p); use it to show E(X) = np.",
  "Bernoulli: E(e^{tX}) = q·e⁰ + p·eᵗ = q + peᵗ. Binomial = n independent Bernoullis → M(t) = (q + peᵗ)ⁿ. M′(t) = n(q + peᵗ)^{n−1} peᵗ → M′(0) = n(1)p = np."),
 (E + "12 apples, each rotten with probability 0.1. Justify a binomial and find P(more than 1 rotten).",
  f"Binary (rotten or not), independent apples, n = 12 fixed, same p = 0.1 → Bin(12, 0.1). P(X > 1) = 1 − P(0) − P(1) = 1 − {f4(bp(12,.1,0))} − {f4(bp(12,.1,1))} = {f4(1-bp(12,.1,0)-bp(12,.1,1))}."),
]
pbad = 1 - math.exp(-2)
EX11["Lesson 3 · Poisson"] = [
 (E + "Calls arrive at 4 per hour (Poisson). Find P(exactly 2 calls in an hour) and P(at least 2).",
  f"P(X = 2) = e⁻⁴ 4²/2! = {f4(pp(4,2))}. P(X ≥ 2) = 1 − e⁻⁴(1 + 4) = 1 − {f4(5*math.exp(-4))} = {f4(1-5*math.exp(-4))}."),
 (E + "3 calls per minute. Find P(no calls in a 3-minute period).", f"λ = 3 × 3 = 9 → P(X = 0) = e⁻⁹ = {math.exp(-9):.6f}."),
 (E + "Wire from company X has 0.4 flaws/m, from Y 0.3 flaws/m. 5 m of X and 4 m of Y are joined. P(no flaws)?",
  f"λ = 0.4 × 5 + 0.3 × 4 = 2 + 1.2 = 3.2 (Poissons add). P(0) = e^{{−3.2}} = {f4(math.exp(-3.2))}."),
 (E + "400 books, each misprinted with probability 0.02. Approximate P(exactly 5 misprinted).",
  f"n large, p small → Po(np = 8): e⁻⁸ 8⁵/5! = {f4(pp(8,5))} (exact binomial {f4(bp(400,.02,5))})."),
 (E + "Flaws occur at 0.4 per metre. A 5 m roll is 'bad' if it has at least one flaw. Of 4 rolls, find P(exactly 3 bad).",
  f"Stage A: λ = 2 → P(bad) = 1 − e⁻² = {f4(pbad)}. Stage B: Y ~ Bin(4, {f4(pbad)}): ⁴C₃ p³ q = {f4(bp(4,pbad,3))}."),
 (E + "Derive the MGF of Po(λ).", "M(t) = Σ eᵗˣ e^{−λ} λˣ/x! = e^{−λ} Σ (λeᵗ)ˣ/x! = e^{−λ} e^{λeᵗ} = e^{λ(eᵗ − 1)} (using Σ aˣ/x! = eᵃ)."),
]
EX11["Lesson 4 · Hypergeometric"] = [
 (E + "A committee of 6 is chosen from 6 women and 8 men. Find P(exactly 4 women) and the expected number of women.",
  f"⁶C₄ × ⁸C₂ / ¹⁴C₆ = 15 × 28 / 3003 = {f4(15*28/3003)}. E = nK/N = 6 × 6/14 = {f4(36/14)}."),
 (E + "A lot of 1000 has 50 defectives; 10 are sampled. Approximate P(exactly 1 defective).",
  f"n/N = 0.01 ≤ 0.05 → Bin(10, 0.05): 10 × 0.05 × 0.95⁹ = {f4(bp(10,.05,1))}."),
 (E + "5 cards are dealt from 52. P(exactly 2 aces)?", f"⁴C₂ × ⁴⁸C₃ / ⁵²C₅ = 6 × 17296 / 2598960 = {f4(6*C(48,3)/C(52,5))}."),
]
EX11["Lesson 4 · Geometric"] = [
 (E + "Bulbs are defective with p = 0.1. Find P(the first defective is the 5th bulb tested), the mean and the variance of the number of good bulbs before it.",
  f"x = 4 failures: 0.1 × 0.9⁴ = {f4(.1*.9**4)}. E = q/p = 9; Var = q/p² = 90."),
 (E + "p = 0.3. Find P(at least 3 failures before the first success).", f"First 3 trials all fail: 0.7³ = {f4(.7**3)}."),
 (E + "Derive the MGF of the geometric distribution.", "M(t) = Σ eᵗˣ p qˣ = p Σ (qeᵗ)ˣ = p/(1 − qeᵗ) for qeᵗ < 1 (geometric series)."),
]
EX11["Lesson 5 · Negative binomial"] = [
 (E + "A player scores with p = 0.7. Find P(the 3rd goal comes on the 5th shot).", f"x = 5 − 3 = 2 failures: ⁴C₂ × 0.7³ × 0.3² = 6 × 0.343 × 0.09 = {f4(6*.343*.09)}."),
 (E + "Defective rate 0.1. P(the 2nd defective is found on the 5th test)?", f"x = 3: ⁴C₃ × 0.1² × 0.9³ = 4 × 0.01 × 0.729 = {f4(4*.01*.729)}."),
 (E + "r = 5, p = 0.3. Find the mean and variance of the number of failures.", f"E = rq/p = 5 × 0.7/0.3 = {f4(3.5/.3)}; Var = rq/p² = 3.5/0.09 = {f4(3.5/.09)}."),
]
EX11["Lesson 6 · Multinomial"] = [
 (E + "Machines A, B, C make 50%, 30%, 20% of items. 4 items are picked. P(2 from A, 1 from B, 1 from C)?", "4!/(2!1!1!) = 12; 12 × 0.5² × 0.3 × 0.2 = 0.18."),
 (E + "A box has 10 items from A, 5 from B, 5 from C. 6 are drawn without replacement. P(2 of each)?", f"¹⁰C₂ ⁵C₂ ⁵C₂ / ²⁰C₆ = 45 × 10 × 10 / 38760 = {f4(4500/38760)}."),
 (E + "10 people answer Yes/No/Maybe with probabilities 0.5/0.3/0.2. Distribution and mean of the number of Yes answers? P('not Yes')?", "Yes ~ Bin(10, 0.5), mean 5. 'Not Yes' = 0.3 + 0.2 = 0.5."),
]
J = {(x, y): Fr(x * x + y, 27) for x in (1, 2) for y in (1, 2, 3)}
fX = {x: sum(J[(x, y)] for y in (1, 2, 3)) for x in (1, 2)}; fY = {y: sum(J[(x, y)] for x in (1, 2)) for y in (1, 2, 3)}
EX_ = sum(x * p for x, p in fX.items()); EY = sum(y * p for y, p in fY.items()); EXY = sum(x * y * p for (x, y), p in J.items()); cov = EXY - EX_ * EY
EX11["Lessons 6–7 · Joint distributions, covariance, correlation"] = [
 (E + "f(x, y) = (x² + y)/27 for x = 1, 2 and y = 1, 2, 3. Show it is a joint pmf and find the marginals of X and Y.",
  f"Values 2, 3, 4, 5, 6, 7 (/27) sum to 27/27 = 1 ✓. f_X(1) = {fX[1]}, f_X(2) = {fX[2]}. f_Y(1) = {fY[1]}, f_Y(2) = {fY[2]}, f_Y(3) = {fY[3]}."),
 (E + "For the same f(x, y), find E(X), E(Y), E(XY) and Cov(X, Y). Are X and Y independent?",
  f"E(X) = {EX_}; E(Y) = {EY}; E(XY) = {EXY}; Cov = {EXY} − {EX_} × {EY} = {cov} = {f4(float(cov))}. Not independent: f(1, 1) = 2/27 = {f4(2/27)} but f_X(1) f_Y(1) = {fX[1]*fY[1]} = {f4(float(fX[1]*fY[1]))}."),
 (E + "Two balls are drawn WITHOUT replacement from {1, 2, 3}; X = first, Y = second. Find Cov(X, Y) and ρ.",
  "Each ordered pair has probability 1/6. E(X) = E(Y) = 2; E(XY) = (2 + 3 + 2 + 6 + 3 + 6)/6 = 22/6 = 11/3; Cov = 11/3 − 4 = −1/3. Var(X) = 14/3 − 4 = 2/3 → ρ = (−1/3)/(2/3) = −0.5."),
 (E + "Var(X) = 4, Var(Y) = 9, Cov(X, Y) = 2. Find Var(X + Y), Var(X − Y) and ρ.", "Var(X + Y) = 4 + 9 + 4 = 17; Var(X − Y) = 4 + 9 − 4 = 9; ρ = 2/(2 × 3) = 0.3333."),
]

# ------------------------------------------------------------------ DA1013
EX13 = {}
EX13["Lesson 1 · Continuous random variables"] = [
 (E + "f(x) = k(1 − x²) on −1 ≤ x ≤ 1. Find k.", "∫₋₁¹ (1 − x²) dx = [x − x³/3]₋₁¹ = 4/3 → k × 4/3 = 1 → k = 3/4."),
 (E + "f(x) = x/8 on [0, 4]. Find P(1 < X < 3), E(X) and Var(X).", "P = [x²/16]₁³ = 9/16 − 1/16 = 1/2. E = ∫ x²/8 = [x³/24]₀⁴ = 8/3. E(X²) = [x⁴/32]₀⁴ = 8 → Var = 8 − 64/9 = 8/9 = 0.8889."),
 (E + "f(x) = (3/2)x² on −1 ≤ x ≤ 1. Find P(X ≥ ½), E(X) and Var(X).", "P = (3/2)[x³/3]_{½}^{1} = ½(1 − ⅛) = 7/16. E(X) = 0 (odd function). Var = E(X²) = (3/2)(2/5) = 3/5."),
 (E + "Find the MGF of Exp(2) and use it to find E(X).", "M(t) = ∫₀^∞ eᵗˣ 2e^{−2x} dx = 2/(2 − t), t < 2. M′(t) = 2/(2 − t)² → M′(0) = ½."),
]
EX13["Lesson 1 · CDF and median"] = [
 (E + "f(x) = x/8 on [0, 4]. Write F(x) in three pieces and find the median and P(X > 2).", "F = 0 (x < 0); x²/16 (0 ≤ x ≤ 4); 1 (x > 4). Median: x²/16 = ½ → x = √8 = 2.8284. P(X > 2) = 1 − 4/16 = 0.75."),
 (E + "F(x) = 1 − e^{−2x}, x ≥ 0. Find f(x) and the median.", f"f(x) = F′(x) = 2e^{{−2x}}. 1 − e^{{−2m}} = ½ → m = ln 2 / 2 = {f4(math.log(2)/2)}."),
]
EX13["Lesson 2 · Uniform U(a, b)"] = [
 (E + "Rod lengths are U(40, 60) cm. Write the pdf and find P(50 < X < 60), the mean, the variance and F(45).", f"f = 1/20 on [40, 60]. P = 10/20 = 0.5. E = 50; Var = 20²/12 = {f4(400/12)}. F(45) = 5/20 = 0.25."),
 (E + "Car weight ~ U(2500, 4500). P(weight < 3000)? P(3000 < X < 3800)?", "500/2000 = 0.25; 800/2000 = 0.4."),
 (E + "Prove that E(X) = (a + b)/2 for U(a, b).", "E = ∫ₐᵇ x/(b − a) dx = (b² − a²)/(2(b − a)) = (b − a)(b + a)/(2(b − a)) = (a + b)/2."),
]
z1, z2 = iPhi(0.15), iPhi(0.90); sig = 30 / (z2 - z1); mu = 80 - z2 * sig
EX13["Lesson 3 · Normal distribution and the empirical rule"] = [
 (E + "X ~ N(120, 10²). Find P(X > 126) and P(110 < X < 126).", f"z = 0.6: 1 − Φ(0.6) = 1 − {f4(Phi(.6))} = {f4(1-Phi(.6))}. z = −1 and 0.6: {f4(Phi(.6))} − {f4(Phi(-1))} = {f4(Phi(.6)-Phi(-1))}."),
 (E + "X ~ N(120, 10²). 9% of rods are rejected for being too short. Find the cut-off k.", "Φ(z) = 0.09 → z = −1.34 → k = 120 − 1.34 × 10 = 106.6."),
 (E + "X ~ N(100, 36) and P(X > a) = 0.1093. Find a.", "Φ(z) = 0.8907 → z = 1.23 → a = 100 + 1.23 × 6 = 107.38."),
 (E + "σ = 6 and 4.78% of lengths exceed 82. Find μ.", "Φ(z) = 0.9522 → z = 1.667 → μ = 82 − 1.667 × 6 = 72."),
 (E + "15% of runners finish under 50 min and 10% take over 80 min (normal). Find μ and σ.", f"z₁ = {z1:.3f}, z₂ = {z2:.3f}: μ {z1:+.3f}σ = 50 and μ + {z2:.3f}σ = 80 → subtract: {z2-z1:.3f}σ = 30 → σ = {sig:.2f}; μ = {mu:.2f}."),
 (E + "μ = 250, σ = 50. Using the empirical rule, what % lies between 200 and 350? Above 350?", "200 = μ − σ, 350 = μ + 2σ: 34 + 34 + 13.5 = 81.5%. Above μ + 2σ: 2.5%."),
 (E + "A scored 75 in N(60, 10²); B scored 80 in N(70, 5²). Who did relatively better?", "z_A = 1.5, z_B = 2 → B."),
]
s5 = math.sqrt(105)
EX13["Lessons 4–5 · Normal approximations"] = [
 (E + "Bin(500, 0.3). Find P(X > 180) approximately.", f"N(150, 105), σ = {s5:.3f}. P(Y > 180.5): z = 30.5/{s5:.3f} = {30.5/s5:.2f} → 1 − {f4(Phi(30.5/s5))} = {f4(1-Phi(30.5/s5))}."),
 (E + "12 fair coin tosses: P(4 ≤ heads ≤ 7) by the normal approximation.", f"N(6, 3): P(3.5 < Y < 7.5) = Φ({1.5/math.sqrt(3):.2f}) − Φ({-2.5/math.sqrt(3):.2f}) = {f4(Phi(1.5/math.sqrt(3))-Phi(-2.5/math.sqrt(3)))} (exact 0.7332)."),
 (E + "Po(36). Find P(X > 40) approximately.", f"N(36, 36), σ = 6: P(Y > 40.5) → z = 0.75 → 1 − 0.7734 = {f4(1-Phi(.75))}."),
 (E + "Po(25). Estimate P(X = 25) with the normal approximation.", f"P(24.5 < Y < 25.5) = Φ(0.1) − Φ(−0.1) = {f4(Phi(.1))} − {f4(Phi(-.1))} = {f4(Phi(.1)-Phi(-.1))} (exact 0.0795)."),
]
s13 = math.sqrt(13)
EX13["Lesson 6 · Sums of normals, sample mean, CLT"] = [
 (E + "Queue time W ~ N(20, 9), ride time R ~ N(10, 4), independent. Find P(W + R > 40) and P(W − R < 8).",
  f"W + R ~ N(30, 13): z = 10/{s13:.3f} = {10/s13:.2f} → {f4(1-Phi(10/s13))}. W − R ~ N(10, 13): z = −2/{s13:.3f} = {-2/s13:.2f} → {f4(Phi(-2/s13))}."),
 (E + "Apples ~ N(150, 12²). A sample of 16. Find P(X̄ > 156) and P(147 < X̄ < 153).", "X̄ ~ N(150, 9), SE = 3. z = 2 → 0.0228. z = ±1 → 0.6826."),
 (E + "σ = 4. How large a sample makes the standard error 0.1?", "n = (σ/SE)² = (4/0.1)² = 1600."),
 (E + "σ = 3.5, n = 49. Find P(|X̄ − μ| < 1.5).", "SE = 0.5 → P(|Z| < 3) = 0.9987 − 0.0013 = 0.9974."),
 (E + "48 observations from U(0, 10). Use the CLT to find P(X̄ > 5.5).", f"μ = 5, σ² = 25/3 → X̄ ≈ N(5, 25/144), SE = 5/12. z = 1.2 → {f4(1-Phi(1.2))}."),
]
EX13["Lesson 7 · Exponential"] = [
 (E + "Events at 2 per minute. P(the first event within 30 seconds)?", f"t = 0.5 min: 1 − e^{{−1}} = {f4(1-math.exp(-1))}."),
 (E + "Customers at 4 per minute. P(the first arrives more than 50 s after opening)? P(between 15 and 45 s)?", f"e^{{−4×5/6}} = {f4(math.exp(-10/3))}. e^{{−1}} − e^{{−3}} = {f4(math.exp(-1)-math.exp(-3))}."),
 (E + "Bus wait ~ exponential with mean 10 min. You have waited 5 min. P(waiting at least 5 more)?", f"Memoryless: P(X > 5) = e^{{−0.5}} = {f4(math.exp(-.5))}."),
 (E + "The mean time between arrivals is 15 min. Find λ and Var(T).", "λ = 1/15 per minute; Var = 1/λ² = 225 min²."),
]
EX13["Lesson 7 · Gamma and chi-square"] = [
 (E + "Customers arrive at 2 per minute. X = time to the 3rd customer. Mean, variance and P(X > 2)?", f"Gamma(3, 2): E = 1.5, Var = 0.75. X > 2 ⇔ ≤ 2 arrivals in 2 min (Po(4)): e⁻⁴(1 + 4 + 8) = {f4(13*math.exp(-4))}."),
 (E + "Two fuel pumps (one spare); failures every 100 h on average. P(system fails before 50 h)?", f"Gamma(2, 0.01): 1 − e^{{−0.5}}(1 + 0.5) = {f4(1-1.5*math.exp(-.5))}."),
 (E + "Mean gap 15 min. P(two customers arrive within 20 min)?", f"λt = 20/15 = 4/3: 1 − e^{{−4/3}}(1 + 4/3) = {f4(1-math.exp(-4/3)*(7/3))}."),
 (E + "Find Γ(5) and Γ(5/2).", f"Γ(5) = 4! = 24. Γ(5/2) = (3/2)(1/2)√π = {f4(.75*math.sqrt(math.pi))}."),
 (E + "n = 21 from a normal population with σ² = 10. Find c with P(S² > c) = 0.05, and E(S²).", "20S²/10 = 2S² ~ χ²₂₀ → 2c = 31.410 → c = 15.705. E(S²) = σ² = 10."),
 (E + "X ~ χ²₅. Use the table to find P(X > 12.8).", "Row 5: 12.833 is in the 0.025 column → P ≈ 0.025."),
]
EX13["Lesson 8 · Beta, t and F"] = [
 (E + "f(x) = kx³(1 − x)² on (0, 1). Find k, the mean, the variance and P(X < 0.5).", f"Beta(4, 3): k = 6!/(3! 2!) = 60. E = 4/7 = {f4(4/7)}; Var = 12/(49 × 8) = {f4(12/392)}. P = 60[x⁴/4 − 2x⁵/5 + x⁶/6]₀^{{0.5}} = 0.34375."),
 (E + "The defective proportion ~ Beta(2, 8). Find the mean, SD and P(X > 0.3).", f"E = 0.2; Var = 16/1100 = {16/1100:.5f}, SD = {math.sqrt(16/1100):.4f}. f = 72x(1 − x)⁷; P = 72[u⁸/8 − u⁹/9]₀^{{0.7}} = {f4(72*(.7**8/8-.7**9/9))}."),
 (E + "n = 9, μ = 50, x̄ = 53, s = 6. Find t and bound P(T > t).", "t = 3/(6/3) = 1.5 with 8 df; 1.397 < 1.5 < 1.860 → 0.05 < P < 0.10."),
 (E + "Find the values outside which 1% of the t₁₁ distribution lies.", "Each tail 0.005: ±3.106."),
 (E + "n₁ = 9, n₂ = 13, equal variances. Find P(S₁²/S₂² > 2.85) and c with P(S₁²/S₂² < c) = 0.05.", "F(8, 12): F₀.₀₅ = 2.85 → P = 0.05. c = 1/F₀.₀₅(12, 8) = 1/3.28 = 0.305."),
]
