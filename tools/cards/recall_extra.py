"""Slide-by-slide gap fill for the recall papers: every remaining slide item (definitions, lists, lecture examples,
exercises, revision exercises, picture slides). All numbers computed."""
import math
from fractions import Fraction as Fr

C = math.comb
def f4(x): return f"{x:.4f}"
def Phi(z): return round(0.5 * (1 + math.erf(round(z, 2) / math.sqrt(2))), 4)
def PhiR(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
def iPhi(p):
    lo, hi = -6, 6
    for _ in range(100):
        m = (lo + hi) / 2; lo, hi = (m, hi) if PhiR(m) < p else (lo, m)
    return (lo + hi) / 2
def bp(n, p, k): return C(n, k) * p**k * (1 - p)**(n - k)
def pp(l, k): return math.exp(-l) * l**k / math.factorial(k)
def pcdf(l, k): return sum(pp(l, i) for i in range(k + 1))
E = "<b>Example.</b> "

# ===================================================================== DA1011
X11 = {}
X11["Lesson 1 · Random variables, pmf and CDF"] = [
 ("What is the support (space) of a random variable X?", "The set S of all possible values of X."),
 ("A random variable is discrete if it has … (two cases). Give two examples from the lecture.", "A finite number OR a countably infinite number of possible outcomes. E.g. heads in 10 tosses, users logged into an app, passengers on a train, the top face of a die."),
 ("In which three forms can a pmf be given?", "A table, a graph, or a formula (function)."),
 (E + "A fair coin is tossed 3 times; X = number of heads. Write the pmf and the CDF.", "Outcomes HHH…TTT → P(X = 0, 1, 2, 3) = 1/8, 3/8, 3/8, 1/8. CDF: F(0) = 1/8, F(1) = 4/8, F(2) = 7/8, F(3) = 1."),
]
X11["Lesson 1 · Mean, variance and MGF"] = [
 ("When does the MGF of X exist?", "When Σ e^{tx} f(x) is finite for all t in some interval around 0."),
 ("Why are the moments E(X), E(X²), E(X³), … important?", "They describe properties such as the mean, variance and skewness, and help identify which distribution X follows."),
 ("What can you conclude if two random variables have the same MGF?", "They have the same probability distribution (the MGF identifies the distribution)."),
 (E + "Find the MGF of X = number of heads in 3 tosses, and E(X) from it.", "M(t) = 1/8 + (3/8)eᵗ + (3/8)e²ᵗ + (1/8)e³ᵗ = (1/8)(1 + eᵗ)³. M′(t) = 3/8 eᵗ + 3/4 e²ᵗ + 3/8 e³ᵗ → M′(0) = 3/8 + 3/4 + 3/8 = 3/2."),
 (E + "M(t) = eᵗ/10 + 2e²ᵗ/10 + 3e³ᵗ/10 + 4e⁴ᵗ/10. Find the pmf of X.", "The coefficient of e^{xt} is P(X = x): P(X = x) = x/10 for x = 1, 2, 3, 4."),
 (E + "P(X = 3) = 1/4, P(X = 5) = 1/2, P(X = 7) = 1/4. Find E(X) and V(X).", "E = 3/4 + 5/2 + 7/4 = 5. E(X²) = 9/4 + 25/2 + 49/4 = 27. V = 27 − 25 = 2."),
]
X11["Lesson 1 · Discrete uniform (1 to N)"] = [
 ("Write the three 'useful mathematical results' used in this course.", "Σᵢ₌₁ⁿ i = n(n + 1)/2; Σᵢ₌₁ⁿ i² = n(n + 1)(2n + 1)/6; Σₖ₌₀^{n−1} a r^k = a(1 − rⁿ)/(1 − r)."),
 ("Prove E(X) = (N + 1)/2 and V(X) = (N² − 1)/12 for the discrete uniform.", "E = (1/N)(1 + … + N) = (1/N) N(N + 1)/2 = (N + 1)/2. E(X²) = (1/N) N(N + 1)(2N + 1)/6 = (N + 1)(2N + 1)/6. V = (N + 1)(2N + 1)/6 − (N + 1)²/4 = (N² − 1)/12."),
 ("Write the MGF of the discrete uniform on 1, …, N.", "M(t) = (1/N) Σ e^{xt} = eᵗ(1 − e^{Nt}) / (N(1 − eᵗ)) (geometric series)."),
 (E + "A fair die: find P(odd number), P(X > 2) and the MGF.", "P(odd) = 3/6 = 1/2. P(X > 2) = 4/6 = 2/3. M(t) = eᵗ(1 − e^{6t})/(6(1 − eᵗ))."),
 (E + "100 balls numbered 1 to 100; X = number on a random ball. Find E(X) and V(X).", "E = 101/2 = 50.5; V = (10000 − 1)/12 = 833.25."),
 ("List the seven univariate discrete distributions studied in the course.", "Discrete uniform, Bernoulli, Binomial, Poisson, Hypergeometric, Geometric, Negative binomial (then multinomial and joint distributions)."),
]
mc = [bp(6, .2, k) for k in range(7)]
pd = .36; nd = 16
X11["Lesson 2 · Bernoulli and Binomial"] = [
 ("What is a Bernoulli process? List its four properties.", "A sequence of Bernoulli trials: (1) a fixed number n of repeated trials; (2) each trial has two outcomes (success/failure); (3) p stays the same from trial to trial; (4) the trials are independent."),
 ("Define a binomial random variable, its notation and support.", "The number of successes in n Bernoulli trials; X ~ Bin(n, p); support 0, 1, …, n."),
 ("Is it binomial? (1) heads in 10 tosses; (2) tosses until 10 heads; (3) defectives in a sample of 20 bulbs; (4) votes for A among 100 students; (5) aces in 4 cards drawn without replacement.", "(1) Yes, Bin(10, 0.5). (2) No – the number of trials is not fixed (negative binomial). (3) Yes, Bin(20, p). (4) Yes, Bin(100, p). (5) No – without replacement from a small deck (hypergeometric)."),
 ("For which kind of sampling is the binomial used?", "Sampling WITH replacement; approximately also without replacement from a LARGE population."),
 (E + "A 6-question test, 5 options each (one correct). X = correct answers by guessing. Find P(X = 0), …, P(X = 6).", "X ~ Bin(6, 0.2): " + ", ".join(f"P({k}) = {f4(v)}" for k, v in enumerate(mc)) + "."),
 (E + "1 in 5 people visited a doctor last month; 10 are chosen. P(exactly 3)? P(more than 8)? P(at most 3)?", f"Bin(10, 0.2): {f4(bp(10,.2,3))}; P(9) + P(10) = {bp(10,.2,9)+bp(10,.2,10):.7f}; {f4(sum(bp(10,.2,k) for k in range(4)))}."),
 (E + "A fair coin is flipped 8 times. P(fewer than 2 heads)? Mean and variance of the number of heads?", f"Bin(8, 0.5): P(0) + P(1) = 9/256 = {f4(9/256)}. E = 4, V = 2."),
 (E + "X is binomial with mean 5.76 and standard deviation 1.92. Find n, p and P(X = 6).", f"npq = 1.92² = 3.6864 → q = 3.6864/5.76 = 0.64 → p = 0.36, n = 5.76/0.36 = 16. P(X = 6) = ¹⁶C₆ 0.36⁶ 0.64¹⁰ = {f4(bp(nd,pd,6))}."),
 (E + "Revision 1: 1% of items are defective; 10 are inspected. P(more than one defective)?", f"Bin(10, 0.01): 1 − 0.99¹⁰ − 10(0.01)(0.99⁹) = {f4(1-bp(10,.01,0)-bp(10,.01,1))}."),
 (E + "Revision 4: a die is thrown 7 times. P(exactly three sixes)?", f"Bin(7, 1/6): ⁷C₃ (1/6)³ (5/6)⁴ = {f4(bp(7,1/6,3))}."),
]
pa = 1 - math.exp(-.8); pb = sum(bp(10, pa, k) for k in range(7, 11))
X11["Lesson 3 · Poisson"] = [
 ("List the three properties of a Poisson process.", "(1) Counts in disjoint intervals are independent ('no memory'); (2) the chance of one event in a very short interval is proportional to its length and does not depend on events outside it; (3) the chance of more than one event in such a short interval is negligible."),
 ("Give four lecture examples of Poisson experiments.", "Misprints on a page; errors in an hour; cars entering a garage in an hour; insects per square foot."),
 ("What does λ represent, and what do you use for an interval of length t?", "The average number of events per unit (time, distance, area, volume); for an interval t use λt: P(X = x) = e^{−λt}(λt)ˣ/x!."),
 ("How does the shape of the Poisson change as λ increases (λ = ½, 1, 4)?", "Small λ: most probability at 0 and 1, strongly right-skewed (λ = ½: P(0) = 0.607). Larger λ: the peak moves right and the shape becomes more spread out and symmetric (λ = 4: peak 0.195 at 3 and 4)."),
 ("State the exact limits behind the Poisson approximation to the binomial.", "n → ∞, p → 0 with np = λ kept constant; good when n ≥ 20 and p ≤ 0.05."),
 (E + "On average 4 radioactive particles per millisecond. P(6 in one millisecond)? P(10 in two milliseconds)?", f"Po(4): e⁻⁴4⁶/6! = {f4(pp(4,6))}. Two ms → λt = 8 (the slide's 't = 3' is a typo): e⁻⁸8¹⁰/10! = {f4(pp(8,10))}."),
 (E + "On average 10 tankers arrive per day; the port handles at most 15. P(tankers are turned away)?", f"P(X > 15) = 1 − P(X ≤ 15) = 1 − {f4(pcdf(10,15))} = {f4(1-pcdf(10,15))}."),
 (E + "Braking-fault catastrophes ~ Po(5) per year. P(at most 3)? P(more than 1)?", f"P(X ≤ 3) = e⁻⁵(1 + 5 + 12.5 + 20.833) = {f4(pcdf(5,3))}. P(X > 1) = 1 − e⁻⁵(1 + 5) = {f4(1-pcdf(5,1))}."),
 (E + "Revision 6: air pockets per loaf ~ Po(0.8). (a) P(at least one)? (b) 10 loaves per batch; a batch is discarded if more than 6 have an air pocket. P(exactly 4 of 20 batches discarded)?", f"(a) 1 − e^{{−0.8}} = {f4(pa)}. (b) P(batch discarded) = P(Bin(10, {f4(pa)}) ≥ 7) = {f4(pb)}; then Bin(20, {f4(pb)}): P(4) = {f4(bp(20,pb,4))}."),
]
acc = sum(C(6, k) * C(24, 5 - k) for k in range(3)) / C(30, 5)
mich = sum(bp(18, .7, k) for k in range(10, 14))
X11["Lesson 4 · Hypergeometric"] = [
 ("List the two properties of a hypergeometric process and its notation.", "A random sample of n is taken WITHOUT replacement from N items; K of the N are successes and N − K failures. X ~ Hyp(N, n, K)."),
 ("What does each combination in the hypergeometric pmf count?", "ᴺCₙ: ways to choose the n items; ᴷCₓ: ways to choose x successes from K; ᴺ⁻ᴷC_{n−x}: ways to choose n − x failures from N − K."),
 (E + "20 cards: 6 red, 14 black. 5 drawn without replacement. P(exactly 4 red)?", f"⁶C₄ ¹⁴C₁ / ²⁰C₅ = 15 × 14 / 15504 = {f4(15*14/15504)}."),
 (E + "Shipments of 30 items, 20% defective. A sample of 5 is taken; the shipment passes if at most 2 are defective. P(accept)?", f"K = 6: [⁶C₀²⁴C₅ + ⁶C₁²⁴C₄ + ⁶C₂²⁴C₃] / ³⁰C₅ = {f4(acc)}."),
 (E + "70% of 17,000 seniors disapprove; 18 are chosen. P(more than 9 but fewer than 14 disapprove)?", f"n/N ≤ 0.05 → Bin(18, 0.7): P(10) + … + P(13) = {f4(mich)}."),
]
X11["Lesson 4 · Geometric"] = [
 ("How does the geometric experiment differ from the binomial?", "Same two-outcome, independent, constant-p trials, but the number of trials is NOT fixed – trials continue until the first success."),
 ("Give three lecture examples of geometric variables.", "Coin tosses until the first head; items made until the first defective; people screened until the first CKDu patient."),
 (E + "A salesman sells at each house with p = 0.3. P(he visits 6 houses before the first sale)? Average number of houses before the first sale?", f"0.7⁶ × 0.3 = {f4(.7**6*.3)} (the slide's 0.35 is a typo). E = q/p = 0.7/0.3 = {f4(.7/.3)}."),
 (E + "Boy and girl equally likely. P(the family's 4th child is their first son)?", "3 failures then a success: (½)³ × ½ = 1/16 = 0.0625."),
 (E + "Revision 2: 3% defective rate. P(the first defective is the 5th item inspected)?", f"0.03 × 0.97⁴ = {f4(.03*.97**4)} (the slide's 0.072 is a typo)."),
]
X11["Lesson 5 · Negative binomial"] = [
 ("Why is the negative binomial called an extended geometric? Give the lecture example.", "It waits for the r-th success instead of the first; e.g. people interviewed until 4 prefer strawberry ice cream."),
 ("Write the MGF of the negative binomial.", "M(t) = [p / (1 − qeᵗ)]^r."),
 (E + "Items are defective with p = 0.1; the inspector stops at the 5th defective. P(exactly 10 items are inspected)? Expected number inspected?", f"x = 10 − 5 = 5 good items: ⁹C₅ 0.1⁵ 0.9⁵ = {bp(9,.1,4)*.1:.6f}. E(failures) = rq/p = 45, so 50 items on average. (The slide used p = 0.3: {f4(C(9,5)*.3**5*.7**5)} and {f4(5*.7/.3)} failures.)"),
 (E + "Revision 3: Pat sells at each house with p = 0.4 and needs 5 sales. P(the last sale is at the 11th house)?", f"x = 6 failures: ¹⁰C₆ 0.4⁵ 0.6⁶ = {f4(C(10,6)*.4**5*.6**6)}."),
]
die = math.factorial(10) / (2 * 6 * 1 * 2 * 1 * 1) / 6**10
X11["Lesson 6 · Multinomial"] = [
 ("List the four properties of a multinomial experiment and its notation.", "(1) Fixed n trials; (2) independent trials; (3) each trial has mutually exclusive and exhaustive outcomes E₁, …, E_k; (4) each Eᵢ has the same probability pᵢ on every trial. X ~ Mult(n, p)."),
 (E + "A fair die is rolled 10 times. P(2 ones, 3 twos, 1 three, 2 fours, 1 five, 1 six)?", f"10!/(2! 3! 1! 2! 1! 1!) × (1/6)¹⁰ = 151200/60466176 = {f4(die)}."),
 ("What is the mean of a marginal count Xᵢ?", "E(Xᵢ) = n pᵢ (because Xᵢ ~ Bin(n, pᵢ))."),
 ("What is partitioning cells? What is a product-multinomial?", "Fixing the totals of subsets of cells; the sub-vectors are then conditionally independent multinomials. A product-multinomial is the joint distribution of two or more independent multinomials."),
]
jt = {(1, 1): .2, (1, 2): .2, (1, 3): .1, (2, 1): 0, (2, 2): .1, (2, 3): .2, (3, 1): 0, (3, 2): 0, (3, 3): .2}
ex2 = sum(x * p for (x, y), p in jt.items()); ey2 = sum(y * p for (x, y), p in jt.items()); exy2 = sum(x * y * p for (x, y), p in jt.items())
J3 = {(x, y): Fr(x + 2 * y, 18) for x in (1, 2) for y in (1, 2)}
fx3 = {x: J3[(x, 1)] + J3[(x, 2)] for x in (1, 2)}; fy3 = {y: J3[(1, y)] + J3[(2, y)] for y in (1, 2)}
ex3 = sum(x * p for x, p in fx3.items()); ey3 = sum(y * p for y, p in fy3.items()); exy3 = sum(x * y * p for (x, y), p in J3.items())
X11["Lessons 6–7 · Joint distributions, covariance, correlation"] = [
 ("State the three conditions on a joint pmf f(x, y) with support S.", "f(x, y) > 0 for (x, y) in S; f(x, y) = 0 outside S; ΣΣ f(x, y) = 1."),
 (E + "Two fair dice; X = first, Y = second. Joint pmf, marginals, and are they independent?", "f(x, y) = 1/36 for each of the 36 pairs; f_X = f_Y = 1/6 (row and column totals); 1/36 = 1/6 × 1/6 in every cell → independent."),
 (E + "A ball is drawn from an urn with balls 1–4 and a die is rolled. Joint distribution of X (ball) and Y (die)?", "A 4 × 6 table with every cell 1/4 × 1/6 = 1/24."),
 (E + "f(x, y) = 1/3 on S = {(1, 1), (1, 2), (2, 2)}. Are X and Y independent?", "f_X(1) = 2/3, f_X(2) = 1/3; f_Y(1) = 1/3, f_Y(2) = 2/3. f(2, 1) = 0 but f_X(2) f_Y(1) = 1/9 → NOT independent."),
 ("Define E[g(X, Y)] and write Cov(X, Y) in its definition form.", "E[g(X, Y)] = ΣΣ g(x, y) f(x, y). Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)] = E(XY) − μ_X μ_Y."),
 (E + "P(0, 0) = 1/4, P(0, 1) = 1/6, P(1, 0) = 1/4, P(1, 1) = 1/3. Find E(X), E(X + Y) and E(XY).", "E(X) = 1/4 + 1/3 = 7/12. E(Y) = 1/6 + 1/3 = 1/2 → E(X + Y) = 13/12. E(XY) = P(1, 1) = 1/3."),
 (E + "Joint table (rows x = 1, 2, 3; columns y = 1, 2, 3): 0.2 0.2 0.1 / 0 0.1 0.2 / 0 0 0.2. Find E(X), E(X + Y) and Cov(X, Y).", f"E(X) = {ex2:.1f}; E(Y) = {ey2:.1f} → E(X + Y) = {ex2+ey2:.1f}; E(XY) = {exy2:.1f}; Cov = {exy2:.1f} − {ex2:.1f} × {ey2:.1f} = {exy2-ex2*ey2:.2f}."),
 (E + "f(x, y) = (x + 2y)/18 for x, y ∈ {1, 2}. Find the marginals and Cov(X, Y).", f"f_X(1) = {fx3[1]}, f_X(2) = {fx3[2]}; f_Y(1) = {fy3[1]}, f_Y(2) = {fy3[2]}. E(X) = {ex3}, E(Y) = {ey3}, E(XY) = {exy3}; Cov = {exy3 - ex3*ey3} = {f4(float(exy3-ex3*ey3))}."),
]

# ===================================================================== DA1013
X13 = {}
X13["Lesson 1 · Continuous random variables"] = [
 ("Random variable or not? (a) number on a die; (b) waiting time for a bus; (c) π; (d) bones in a healthy hand; (e) population mean; (f) sample mean.", "(a) yes; (b) yes; (c) no – a constant; (d) no – fixed (27); (e) no – a fixed parameter; (f) yes – it changes from sample to sample."),
 (E + "Measurement error f(x) = x²/3 on −1 < x < 2. Verify it is a pdf; find P(0 < X < 1), E(X) and V(X).", "∫ x²/3 = [x³/9]₋₁² = 9/9 = 1 ✓. P = 1/9. E = [x⁴/12]₋₁² = 15/12 = 1.25. E(X²) = [x⁵/15]₋₁² = 33/15 = 2.2 → V = 2.2 − 1.5625 = 0.6375."),
 (E + "Buses come every 10 min; waiting time f(x) = 1/10, 0 < x < 10. Find E(X) and V(X).", "E = 5 min; E(X²) = 100/3 → V = 100/3 − 25 = 25/3 = 8.3333."),
]
X13["Lesson 2 · Uniform U(a, b)"] = [
 (E + "X ~ U(0, 10). Find P(2 < X < 9), P(1 < X < 4) and P(X < 5).", "7/10 = 0.7; 3/10 = 0.3; 5/10 = 0.5."),
 (E + "Derive the CDF of U(α, β).", "F(x) = ∫_α^x 1/(β − α) dt = (x − α)/(β − α) for α ≤ x ≤ β; 0 below α and 1 above β."),
]
X13["Lesson 3 · Normal distribution and the empirical rule"] = [
 ("Name quantities in nature that are often normal.", "Heights, masses, ages, examination results."),
 ("Your table gives the area between 0 and z. How do you get Φ(z)?", "For z ≥ 0: Φ(z) = 0.5 + table value. For negative z: Φ(−z) = 1 − Φ(z) = 0.5 − table value."),
 ("Using the slide diagram, what % lies between μ + 2σ and μ + 3σ, and beyond μ + 3σ?", "2.35% and 0.15%."),
 (E + "Z ~ N(0, 1). Find P(Z < 1.377), P(Z > −1.377), P(0.345 < Z < 1.751) and P(−1.4 < Z < −0.6).", f"{f4(PhiR(1.377))}; {f4(PhiR(1.377))}; {f4(PhiR(1.751)-PhiR(.345))}; {f4(PhiR(-.6)-PhiR(-1.4))}."),
 (E + "Delivery time ~ N(12, 2²), every day for a year. Estimate the number of days over 17 min, under 10 min, and between 9 and 13 min.", f"P(Z > 2.5) = {f4(1-Phi(2.5))} → ≈ {365*(1-Phi(2.5)):.0f} days; P(Z < −1) = 0.1587 → ≈ 58 days; P(−1.5 < Z < 0.5) = {f4(Phi(.5)-Phi(-1.5))} → ≈ {365*(Phi(.5)-Phi(-1.5)):.0f} days."),
 (E + "Box weight ~ N(500, 10²); 2000 boxes a day. Estimate how many exceed 525 g.", f"P(Z > 2.5) = {f4(1-Phi(2.5))} → 2000 × {f4(1-Phi(2.5))} ≈ {2000*(1-Phi(2.5)):.0f} boxes."),
 (E + "Bolt diameter ~ N(10, 0.05²); acceptable 9.90–10.10 mm. P(acceptable)? Rejects per 5000? σ needed so only 1% are rejected?", f"P(−2 < Z < 2) = {f4(Phi(2)-Phi(-2))}; rejects ≈ 5000 × {f4(1-(Phi(2)-Phi(-2)))} ≈ {5000*(1-(Phi(2)-Phi(-2))):.0f}. 0.5% each tail → z = {iPhi(.995):.3f} → σ = 0.10/{iPhi(.995):.3f} = {0.1/iPhi(.995):.4f} mm."),
 (E + "Packets labelled 400 g ~ N(μ, 8²). With μ = 410, what % are underweight? Smallest μ so that at most 2% are underweight?", f"P(Z < −1.25) = {f4(Phi(-1.25))} → {100*Phi(-1.25):.2f}%. Φ(z) = 0.02 → z = {iPhi(.02):.3f} → μ = 400 + {-iPhi(.02):.3f} × 8 = {400-iPhi(.02)*8:.2f} g."),
 (E + "Marks ~ N(62, 12²). Lowest mark for the top 10% (scholarship)?", f"z = {iPhi(.9):.4f} → 62 + {iPhi(.9):.4f} × 12 = {62+iPhi(.9)*12:.2f}."),
]
s91 = math.sqrt(91); m_air, s_air = 120, math.sqrt(24)
X13["Lessons 4–5 · Normal approximations"] = [
 (E + "35% of seeds are ryegrass; 400 seeds. Approximate P(fewer than 120), P(120 ≤ X ≤ 150), P(more than 160).", f"N(140, 91), σ = {s91:.3f}. P(Y < 119.5) = {f4(Phi((119.5-140)/s91))}; P(119.5 < Y < 150.5) = {f4(Phi((150.5-140)/s91)-Phi((119.5-140)/s91))}; P(Y > 160.5) = {f4(1-Phi((160.5-140)/s91))}."),
 (E + "150 tickets are sold for 125 seats; each holder turns up with p = 0.8. P(more than 125 turn up)?", f"N(120, 24): P(Y > 125.5) → z = 5.5/{s_air:.3f} = {5.5/s_air:.2f} → {f4(1-Phi(5.5/s_air))}."),
 ("n = 50, p = 0.02. Why does the normal approximation fail for P(X = 0), and what should you use?", f"np = 1 < 5, so the binomial is very skewed. Use Po(1): P(0) ≈ e⁻¹ = {f4(math.exp(-1))} (exact 0.98⁵⁰ = {f4(.98**50)})."),
 ("A student says 'under the normal approximation P(X = 25) = 0, so P(X < 25) = P(X ≤ 25)'. What is wrong?", "With the continuity correction X = 25 becomes 24.5 < Y < 25.5, which has positive probability; P(X < 25) uses Y < 24.5 and P(X ≤ 25) uses Y < 25.5, so they differ by P(X = 25)."),
 (E + "Help-desk calls ~ Po(36). Approximate P(fewer than 30), P(30 ≤ X ≤ 40), P(more than 45).", f"N(36, 36): P(Y < 29.5) = {f4(Phi(-6.5/6))}; P(29.5 < Y < 40.5) = {f4(Phi(.75)-Phi(-6.5/6))}; P(Y > 45.5) = {f4(1-Phi(9.5/6))}."),
]
sd_die = math.sqrt(35 / 12 / 35)
X13["Lesson 6 · Sums of normals, sample mean, CLT"] = [
 ("Use MGFs to show that the sum of independent normals is normal.", "M_{X+Y}(t) = M_X(t)M_Y(t) = e^{μ₁t + σ₁²t²/2} e^{μ₂t + σ₂²t²/2} = e^{(μ₁+μ₂)t + (σ₁²+σ₂²)t²/2}, the MGF of N(μ₁ + μ₂, σ₁² + σ₂²)."),
 (E + "Walk ~ N(15, 2²), library time with mean 25 and variance 12. P(away > 45 min)? P(more time travelling than in the library)?", f"X + Y ~ N(40, 16): P(Z > 1.25) = {f4(1-Phi(1.25))}. X − Y ~ N(−10, 16): P(Z > 2.5) = {f4(1-Phi(2.5))}."),
 (E + "A die is rolled 35 times. Use the CLT to find P(mean score > 3.8).", f"μ = 3.5, σ² = 35/12 → X̄ ≈ N(3.5, 1/12), SE = {sd_die:.4f}; z = 0.3/{sd_die:.4f} = {0.3/sd_die:.2f} → {f4(1-Phi(0.3/sd_die))}."),
 (E + "Battery life is right-skewed with mean 40 h and SD 12 h; n = 36. SE? P(X̄ < 37)? P(38 < X̄ < 43)?", f"CLT: X̄ ≈ N(40, 4), SE = 2. z = −1.5 → {f4(Phi(-1.5))}. z = −1 to 1.5 → {f4(Phi(1.5)-Phi(-1))}."),
 (E + "n = 30 from Bin(9, 0.5). Find P(X̄ > 5).", f"μ = 4.5, σ² = 2.25 → X̄ ≈ N(4.5, 0.075); z = 0.5/{math.sqrt(.075):.4f} = {0.5/math.sqrt(.075):.2f} → {f4(1-Phi(0.5/math.sqrt(.075)))}."),
]
X13["Lesson 7 · Exponential"] = [
 ("Describe the graph of the exponential pdf and the effect of a larger λ.", "It starts at f(0) = λ and decreases smoothly (short waits are most likely); a larger λ decays faster, giving shorter waits (mean 1/λ)."),
 (E + "Insurance claim calls arrive at 3 per hour. P(the next call arrives after 30 minutes)?", f"T ~ Exp(3), t = 0.5 h: e^{{−1.5}} = {f4(math.exp(-1.5))}."),
 (E + "Speeding cars ~ Poisson with mean 8.4 per half hour. P(the gap between them is under 5 minutes)?", f"λ = 8.4 per half hour, 5 min = 1/6 unit: 1 − e^{{−1.4}} = {f4(1-math.exp(-1.4))}."),
]
X13["Lesson 7 · Gamma and chi-square"] = [
 ("Describe how α and λ change the shape of the Gamma pdf.", "α = 1 gives the exponential; α > 1 rises from 0, peaks and falls (right-skewed); a larger α moves it right and makes it more symmetric; a larger λ squeezes it towards 0."),
 ("Describe the chi-square shape for different ν.", "For ν = 1, 2 it decreases; for ν ≥ 3 it rises to a peak at x = ν − 2 and then falls; as ν increases it moves right, spreads out and becomes more symmetric."),
 ("Which integral fact is used to prove the Gamma mean?", "∫₀^∞ x^{s−1} e^{−λx} dx = Γ(s)/λˢ; then E(X) = λ^α Γ(α + 1)/(Γ(α) λ^{α+1}) = α/λ."),
 ("Write the integer-α shortcut for gamma probabilities.", "P(X ≤ x) = 1 − Σₖ₌₀^{α−1} e^{−λx}(λx)ᵏ/k! (X > x ⇔ fewer than α events by time x)."),
]
X13["Lesson 8 · Beta, t and F"] = [
 ("Prove that the mean of Beta(α, β) is α/(α + β).", "E(X) = B(α + 1, β)/B(α, β) = [Γ(α + 1)Γ(β)/Γ(α + β + 1)] × [Γ(α + β)/(Γ(α)Γ(β))] = α/(α + β)."),
 ("What does the bottom (∞) row of the t table show, and how do t values compare?", "The standard normal values 1.282, 1.645, 1.960, 2.326, 2.576; every t value is larger, and the gap shrinks as ν grows."),
 ("What did the t simulation (1000 values of Z/√(U/3)) show?", "The histogram matched the t₃ curve: more peaked in the middle and with more extreme values than N(0, 1)."),
 ("What does the F distribution look like?", "It takes only positive values, is right-skewed, and becomes more symmetric as the degrees of freedom increase."),
]

# ===================================================================== DA1014
X14 = {}
X14["Lecture 01 · Communication basics and the model"] = [
 ("List the class ground rules.", "Be interactive; ask questions; give feedback; share your knowledge; switch on cameras when possible; be open and transparent; no copying or cheating."),
 ("List the course assessment components.", "Group presentation, on-site assignment, in-class participation and contributions, final exam."),
 ("Name the two halves of the course and their topics.", "Communication: professional communication, the basic model, effective, ethical, EQ, storytelling with data, persuasion, virtual and cross-cultural teams. IR: the general IR model, evaluation of IR systems, multimedia IR."),
 ("Explain the two picture examples of the model (text message; restaurant).", "Text: 'Movie starts at 9. Can you drive us?' → reply 'Be there by 8:30' shows sender, medium, receiver, message, feedback. Restaurant: 'Your food smells delicious' is interpreted as 'she wants a bite' – decoding adds meaning the words don't state."),
 ("Give the three situations in Activity 02 Group 2 and the right channel for each.", "A security breach in 30 min → synchronous; B API change for another time zone → asynchronous; C heated Slack argument → synchronous meeting, then a written record."),
]
X14["Lecture 02 · Ethics in practice, EQ, listening, storytelling"] = [
 ("Give the quotes of Goldberg, Brendel and Wittgenstein.", "Goldberg: emotional awareness lets you convey your thoughts and feelings properly. Brendel: 'listen' has the same letters as 'silent'. Wittgenstein: 'The human body is the best picture of the human soul.'"),
 ("What is paraphrasing for in active listening?", "Sending back your understanding to confirm it is accurate or to show what needs explaining."),
 ("What is the Data Detective book's exercise for spotting poor journalism?", "Try to explain a striking finding to a friend – if you can't say what the researchers did, why, and whether it was surprising, it may be poor journalism."),
 ("Give the example for Rules 2, 3, 4 and 8.", "Rule 2: national youth employment rising while your area stays high. Rule 3: which kind of 'inequality'? Rule 4: a 10% jump in a stock that swings ±50%. Rule 8: a pre-election budget surplus – check with independent economists."),
]
X14["Lecture 03 · Data visualisation and storytelling"] = [
 ("How do you apply Gestalt principles, and what are the benefits?", "Consistent formatting, clear hierarchy (size, colour, placement), white space, alignment → clearer visuals, lower cognitive load, more appealing and engaging."),
 ("Give a practical example of using pre-attentive attributes.", "A bright colour to highlight the key number, or a call to action placed in a prominent position."),
 ("Why avoid an audience description like 'internal and external stakeholders'?", "It is too broad; narrow to a specific group with shared needs so the message can be tailored – and make separate communications for different audiences."),
 ("What are the three activity scenarios used in Activities 04 and 05?", "Supply-chain delay (CEO, Charismatic); hospital software (Director of Nursing, Skeptic); wasted cloud servers (Director of Finance, Thinker)."),
]
X14["Lecture 04 · Tips, persuasion, cross-cultural communication"] = [
 ("What is Erin Meyer's 'walking a minefield' point and the lecture disclaimer?", "Culture is sensitive – people defend their own culture like their mother – so the content is for awareness, not stereotyping; respect all cultures."),
 ("Explain the 'No, thank you' example.", "In high-context cultures a polite guest refuses food the first times; the host offers three times before accepting 'no' as real."),
 ("How do low- and high-context people tend to see each other?", "Low sees high as secretive, unclear or not transparent; high sees low as stating the obvious or being patronising."),
 ("Give four trust-building strategies across cultures.", "The relationship is the contract (invest time); meals – business first vs personal time; introductions through a mutual contact; social talk and 'just to say hello' meetings; show your real self; choose the medium (calls/meetings first in relationship cultures)."),
 ("Give the maths and language-learning examples of principles-first vs applications-first.", "Maths: prove the concept then the formula (principles) vs use the formula then the theory (applications). Language: grammar first vs speaking first."),
 ("How should you persuade applications-first, principles-first and mixed audiences?", "Applications-first: practical examples first, the 'how'. Principles-first: theory and background first, the 'why'. Mixed: cycle between principles and examples."),
 ("Give three tips for communicating effectively with Asian colleagues.", "Explain the big picture; build relationships before sensitive topics; be patient with indirect, longer communication."),
 ("How do you manage specific vs holistic teams?", "Specific: detailed, segmented tasks and individual goals. Holistic: show how tasks connect and stress teamwork."),
 ("How should diversity be matched to a project?", "Strict deadlines → people with linear-time cultures; flexible, evolving projects → flexible-time cultures."),
 ("List the multicultural teamwork checklist.", "Cultural intelligence training; open regular feedback; multilingual collaboration tools; transparency; recognise cultural holidays; reassess and adapt."),
]
X14["Lecture 05 · Information retrieval"] = [
 ("Why is IR important?", "It handles the huge volume of digital data – organising, searching and retrieving effectively (e.g. Google indexing billions of pages)."),
 ("Define the Boolean operators AND, OR and NOT.", "AND: documents containing ALL the terms. OR: documents containing AT LEAST ONE term. NOT: excludes documents containing the term."),
 ("Give the storage example comparing documents and the incidence matrix.", "10⁶ pages × 250 words × 6 bytes = 1.5 × 10⁹ bytes = 1.5 GB of text, but the matrix has 3 × 10⁵ terms × 10⁶ documents = 3 × 10¹¹ cells – about 30 GB on the slide – and is mostly zeros."),
 ("List the three steps for computing average precision.", "1. Count the relevant items in the top K (N). 2. Compute precision at each relevant position only. 3. Add those precisions and divide by N."),
 ("Who makes relevance judgments?", "Human assessors, who label documents as relevant or not relevant to a query."),
 ("List MIR query types, filtering criteria and ranking mechanisms.", "Queries: text-based, content-based (by example), multimodal. Filtering: size, colour, date, genre. Ranking: similarity, relevance, popularity, machine learning."),
 ("What are low-level features and high-level semantics in MIR?", "Low-level: physical attributes (colour, texture, shape, pitch, tempo, motion). High-level: meaning (objects in an image, spoken words)."),
]
