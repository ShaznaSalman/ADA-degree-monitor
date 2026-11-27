"""Recall papers (definitions, formulas, 'what is this used for', models) for DA1011, DA1013, DA1014.
Questions paper + answers paper per subject. Black and white, two columns, compact."""
import pathlib, subprocess

# ============================================================== DA1011
D11 = [
("Lesson 1 · Random variables, pmf and CDF", [
 ("What is a discrete random variable? Give an example.", "A variable whose value is decided by chance and that takes countable values (0, 1, 2, …) – it counts things, e.g. the number of heads in 3 tosses."),
 ("Define the probability mass function (pmf) f(x).", "f(x) = P(X = x): the probability attached to each value of X."),
 ("State the two conditions for f(x) to be a valid pmf.", "(1) f(x) ≥ 0 for every x; (2) Σ f(x) = 1 over all values."),
 ("How do you find an unknown constant k in a pmf?", "Add all the probabilities, set the total equal to 1 and solve for k; then check no probability is negative."),
 ("P(X = x) = kx for x = 1, 2, 3. Find k.", "k + 2k + 3k = 6k = 1 → k = 1/6."),
 ("Define the cumulative distribution function F(t).", "F(t) = P(X ≤ t) = Σ f(x) for all x ≤ t. A non-decreasing step function from 0 to 1."),
 ("For a whole-number X, what does F(1.6) equal?", "P(X ≤ 1.6) = P(X ≤ 1) = F(1)."),
 ("How do you get P(X = x) back from the CDF?", "P(X = x) = F(x) − F(x − 1) (the size of the jump at x)."),
]),
("Lesson 1 · Mean, variance and MGF", [
 ("Write the formula for E(X). What does it mean?", "E(X) = Σ x f(x) – each value weighted by its probability; the long-run average (balance point)."),
 ("Write the formula for E(X²).", "E(X²) = Σ x² f(x)."),
 ("Write the shortcut formula for Var(X).", "Var(X) = E(X²) − [E(X)]² – the average squared distance from the mean."),
 ("What are E(aX + b) and Var(aX + b)?", "E(aX + b) = aE(X) + b; Var(aX + b) = a² Var(X) – adding b shifts values but does not change the spread."),
 ("If Var(X) = 4, find Var(3X − 2).", "3² × 4 = 36 (the −2 disappears)."),
 ("Define the moment generating function (MGF).", "M(t) = E(e^{tX}) = Σ e^{tx} f(x)."),
 ("How do you get E(X), E(X²) and Var(X) from the MGF?", "E(X) = M′(0); E(X²) = M″(0); Var(X) = M″(0) − [M′(0)]²."),
 ("What is M(0) for any MGF? Why?", "M(0) = E(e⁰) = E(1) = 1."),
 ("M(t) = 0.2eᵗ + 0.5e²ᵗ + 0.3e³ᵗ. What is P(X = 2)?", "0.5 – the number in front of e^{xt} is P(X = x)."),
 ("Give two uses of the MGF.", "It generates all the moments (mean, E(X²), …) and it identifies a distribution (each distribution has a unique MGF)."),
]),
("Lesson 1 · Discrete uniform (1 to N)", [
 ("What situation does the discrete uniform model? Give an example.", "N values 1, 2, …, N that are all equally likely – a fair die, a numbered wheel, raffle tickets."),
 ("Write its pmf, mean and variance.", "f(x) = 1/N; E(X) = (N + 1)/2; Var(X) = (N² − 1)/12."),
 ("A wheel is numbered 1 to 50. Find P(X > 48) and E(X).", "Values 49, 50 → 2/50 = 0.04; E(X) = 51/2 = 25.5."),
 ("How do you find a probability such as '10 or more but less than 15'?", "Count the values (10, 11, 12, 13, 14 = 5) and divide by N."),
]),
("Lesson 2 · Bernoulli and Binomial", [
 ("What is a Bernoulli trial? Write its pmf.", "One trial with two outcomes: success (1) with probability p, failure (0) with q = 1 − p. f(x) = pˣ q^{1−x}, x = 0, 1."),
 ("State the mean, variance and MGF of a Bernoulli variable.", "E = p; Var = pq; M(t) = q + peᵗ."),
 ("State the four conditions for a binomial distribution (BINS).", "Binary outcome each trial; Independent trials; fixed Number of trials n; Same probability p every trial."),
 ("Write the binomial pmf and say what ⁿCₓ counts.", "P(X = x) = ⁿCₓ pˣ q^{n−x}, x = 0, …, n. ⁿCₓ = the number of ways to place the x successes among the n trials."),
 ("State the mean, variance and MGF of Bin(n, p).", "E = np; Var = npq; M(t) = (q + peᵗ)ⁿ."),
 ("M(t) = (0.8 + 0.2eᵗ)¹⁰. Identify the distribution and its mean.", "Bin(10, 0.2); mean = 10 × 0.2 = 2."),
 ("What is the quickest way to find P(at least one success)?", "1 − P(X = 0) = 1 − qⁿ."),
 ("When is a situation NOT binomial?", "When p changes between trials, the trials are not independent, there is no fixed n, or you sample without replacement from a small group (→ hypergeometric)."),
]),
("Lesson 3 · Poisson", [
 ("What does the Poisson distribution model? Give examples.", "The number of events in a fixed time, length or area when events happen independently at a steady average rate – calls per minute, flaws per metre."),
 ("Write the Poisson pmf.", "P(X = x) = e^{−λ} λˣ / x!, x = 0, 1, 2, …"),
 ("State the mean, variance and MGF of Po(λ).", "E = Var = λ; M(t) = e^{λ(eᵗ − 1)}."),
 ("Calls arrive at 3 per minute. What is λ for a 3-minute period?", "λ = rate × amount = 3 × 3 = 9."),
 ("What is the distribution of the sum of independent Po(λ₁) and Po(λ₂)?", "Po(λ₁ + λ₂) – counts add and so do their means."),
 ("When can Bin(n, p) be approximated by a Poisson? With what λ?", "n large (n ≥ 20) and p small (p ≤ 0.05); λ = np."),
 ("Where does the Poisson formula come from?", "It is the limit of a binomial with very many trials and a tiny chance of success in each."),
 ("Describe the two-stage method used in past papers.", "Stage A: find the chance that ONE batch/unit is 'bad'. Stage B: the number of bad batches out of m is Bin(m, that chance)."),
]),
("Lesson 4 · Hypergeometric", [
 ("When do you use the hypergeometric distribution?", "Choosing n items WITHOUT replacement from N items of which K are 'successes' (committees, cards, lottery numbers)."),
 ("Write the hypergeometric pmf and explain it.", "P(X = x) = ᴷCₓ × ᴺ⁻ᴷC_{n−x} / ᴺCₙ – favourable choices divided by all possible choices."),
 ("State the mean (and variance) of the hypergeometric.", "E(X) = nK/N. Var = n(K/N)(1 − K/N)(N − n)/(N − 1) – smaller than the binomial by the factor (N − n)/(N − 1)."),
 ("When can the hypergeometric be approximated by a binomial?", "When the sample is a small part of a large lot (n/N ≤ 0.05): use Bin(n, K/N)."),
]),
("Lesson 4 · Geometric", [
 ("In this course, what does a geometric X count?", "The number of FAILURES before the first success."),
 ("Write the geometric pmf.", "P(X = x) = p qˣ, x = 0, 1, 2, … (x failures, then one success)."),
 ("State the mean, variance and MGF of the geometric.", "E = q/p; Var = q/p²; M(t) = p / (1 − qeᵗ)."),
 ("'First success on the k-th trial' – which x and which probability?", "x = k − 1 failures, so P = p q^{k−1}."),
 ("p = 0.1. Find P(the first defective is found on the 5th test).", "x = 4 → 0.1 × 0.9⁴ = 0.0656."),
 ("Which special property does the geometric have?", "It is memoryless: past failures do not change the chance of future failures."),
]),
("Lesson 5 · Negative binomial", [
 ("What does the negative binomial X count (course definition)?", "The number of FAILURES before the r-th success."),
 ("Write the negative binomial pmf and explain the combination.", "P(X = x) = ^{x+r−1}Cₓ p^r qˣ. The last trial must be the r-th success, so only the x failures are arranged among the first x + r − 1 trials."),
 ("State the mean and variance of the negative binomial.", "E = rq/p; Var = rq/p²."),
 ("'r-th success on the n-th trial' – what is x?", "x = n − r failures. E.g. 2nd defective on the 5th test → x = 3, P = ⁴C₃ p² q³."),
 ("How are the geometric and negative binomial related?", "The geometric is the negative binomial with r = 1; the negative binomial is r geometric waits added together."),
]),
("Lesson 6 · Multinomial", [
 ("When do you use the multinomial distribution?", "n independent trials with MORE than two possible categories (Yes/No/Maybe, machines A/B/C)."),
 ("Write the multinomial probability formula.", "P = n!/(x₁! x₂! … x_k!) × p₁^{x₁} p₂^{x₂} … p_k^{x_k}."),
 ("Which two conditions must hold?", "Σ pᵢ = 1 and Σ xᵢ = n."),
 ("What is the distribution of a single category count Xᵢ?", "Bin(n, pᵢ) – that category versus 'all the others'."),
 ("How do you combine ('fuse') two categories?", "Add their probabilities, e.g. No 0.3 + Maybe 0.2 → 'not Yes' = 0.5."),
 ("Write the without-replacement version for several groups.", "ᴷ¹C_{x₁} ᴷ²C_{x₂} ᴷ³C_{x₃} / ᴺCₙ (hypergeometric idea with several groups)."),
]),
("Lessons 6–7 · Joint distributions, covariance, correlation", [
 ("Define a joint pmf and state its condition.", "f(x, y) = P(X = x and Y = y); every f(x, y) ≥ 0 and ΣΣ f(x, y) = 1."),
 ("How do you find the marginal distribution of X?", "f_X(x) = Σ_y f(x, y) – add across each row (or column) of the table."),
 ("Write the formula for E(XY).", "E(XY) = ΣΣ x y f(x, y) over every cell."),
 ("Write the formula for Cov(X, Y) and say what it measures.", "Cov = E(XY) − E(X)E(Y); whether X and Y move together (positive) or in opposite directions (negative)."),
 ("Write the correlation formula and its range.", "ρ = Cov(X, Y)/(σ_X σ_Y); −1 ≤ ρ ≤ 1; it measures the strength and direction of the LINEAR relationship and has no units."),
 ("State the condition for X and Y to be independent.", "f(x, y) = f_X(x) f_Y(y) for EVERY pair (x, y)."),
 ("If X and Y are independent, what is Cov? Does Cov = 0 prove independence?", "Cov = 0; but Cov = 0 does NOT prove independence."),
 ("Write Var(X + Y) for variables that may be related.", "Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y)."),
 ("What is the 'table method' tip?", "Write every cell over one common denominator (e.g. /50), then add rows and columns."),
]),
("Choosing the distribution", [
 ("Name the distribution: (a) one yes/no trial; (b) fixed n trials, count successes; (c) events per time/length/area; (d) choose from a small group without replacement.", "(a) Bernoulli; (b) Binomial; (c) Poisson; (d) Hypergeometric."),
 ("Name the distribution: (e) wait for the first success; (f) wait for the r-th success; (g) more than two categories; (h) all values equally likely.", "(e) Geometric; (f) Negative binomial; (g) Multinomial; (h) Discrete uniform."),
 ("What should you always write at the start of an answer for method marks?", "The distribution with its numbers, e.g. Y ~ Bin(12, 0.1)."),
]),
]

# ============================================================== DA1013
D13 = [
("Lesson 1 · Continuous random variables", [
 ("What is a continuous random variable? Give an example.", "A variable that can take any value in an interval (it is measured) – height of a mango tree, waiting time."),
 ("What does the pdf f(x) represent, and where is probability found?", "f(x) is the density (height of the curve); probability is the AREA under the curve."),
 ("State the three conditions/properties of a pdf.", "(1) f(x) ≥ 0; (2) ∫ f(x) dx = 1 over the whole range; (3) P(a < X < b) = ∫ₐᵇ f(x) dx."),
 ("What is P(X = a) for a continuous variable? What follows?", "0 – a single point has no width, so < and ≤ give the same probability."),
 ("Can f(x) be bigger than 1? Explain.", "Yes – only the total AREA must be 1 (e.g. U(0, 0.5) has f = 2)."),
 ("Describe how to find the constant k in a pdf.", "Integrate the pdf over its whole range, set the result equal to 1 and solve for k."),
 ("f(x) = kx² on [0, 3]. Find k.", "k[x³/3]₀³ = 9k = 1 → k = 1/9."),
 ("Write the formulas for E(X), E(X²) and Var(X).", "E(X) = ∫ x f(x) dx; E(X²) = ∫ x² f(x) dx; Var(X) = E(X²) − [E(X)]²."),
 ("Write the MGF of a continuous X and how to get moments from it.", "M(t) = ∫ e^{tx} f(x) dx; E(X) = M′(0), E(X²) = M″(0), in general E(Xⁿ) = M⁽ⁿ⁾(0)."),
 ("What are 'moments about the origin'?", "E(X), E(X²), E(X³), … – the 1st, 2nd, 3rd, … moments."),
]),
("Lesson 1 · CDF and median", [
 ("Define the CDF of a continuous variable.", "F(x) = P(X ≤ x) = ∫_{start}^{x} f(u) du – the area to the left of x."),
 ("How do you get the pdf from the CDF?", "f(x) = F′(x)."),
 ("Write P(a < X < b) using the CDF.", "F(b) − F(a)."),
 ("How do you find the median?", "Solve F(m) = 0.5."),
 ("f(x) = x/8 on [0, 4]. Find F(x) and the median.", "F(x) = x²/16; x²/16 = 0.5 → median = √8 = 2.828."),
 ("How is F written in three pieces?", "0 before the range, the formula inside the range, 1 after the range."),
]),
("Lesson 2 · Uniform U(a, b)", [
 ("What does the uniform distribution describe?", "A flat pdf – every interval of equal length between a and b is equally likely."),
 ("Write the pdf and CDF of U(a, b).", "f(x) = 1/(b − a), a ≤ x ≤ b; F(x) = (x − a)/(b − a)."),
 ("Write the mean and variance of U(a, b).", "E = (a + b)/2; Var = (b − a)²/12."),
 ("Write P(c < X < d) for a uniform variable.", "(d − c)/(b − a) – the area of the rectangle."),
 ("Which algebra step is needed to prove E(X) = (a + b)/2, and what is E(X²)?", "b² − a² = (b − a)(b + a); E(X²) = (a² + ab + b²)/3, then Var = (b − a)²/12."),
]),
("Lesson 3 · Normal distribution and the empirical rule", [
 ("Write the normal pdf and name its parameters.", "f(x) = (1/(σ√(2π))) e^{−(x−μ)²/(2σ²)}; mean μ, variance σ²."),
 ("List the properties of the normal curve.", "Bell-shaped, symmetric about μ, mean = median = mode, total area 1, defined for all real x."),
 ("Write the standardising formula and say why it is used.", "Z = (X − μ)/σ ~ N(0, 1) – it turns any normal into the standard normal so one table works."),
 ("In N(300, 25), what is σ?", "σ = 5 – the second number is the VARIANCE."),
 ("Write P(X < x), P(X > x) and P(a < X < b) using Φ.", "Φ(z); 1 − Φ(z); Φ(z_b) − Φ(z_a)."),
 ("What is Φ(−z)?", "1 − Φ(z) (symmetry)."),
 ("How do you go from a probability back to a value of X?", "Read z from the table backwards, then x = μ + zσ."),
 ("How do you find μ and σ when both are unknown?", "Use two given probabilities to get two z-values and solve z = (x − μ)/σ twice (two equations)."),
 ("How do you compare two people from different normal distributions?", "Work out each z-score; the bigger z did relatively better."),
 ("State the empirical rule.", "About 68% within μ ± σ, 95% within μ ± 2σ, 99.7% within μ ± 3σ."),
 ("What % lies (a) between μ and μ + σ; (b) between μ + σ and μ + 2σ; (c) above μ + 2σ; (d) below μ − σ?", "(a) 34%; (b) 13.5%; (c) 2.5%; (d) 16%."),
]),
("Lessons 4–5 · Normal approximations", [
 ("State the normal approximation to the binomial and its condition.", "Bin(n, p) ≈ N(np, npq) when np ≥ 5 and n(1 − p) ≥ 5."),
 ("State the normal approximation to the Poisson.", "Po(λ) ≈ N(λ, λ) for large λ."),
 ("What is the continuity correction and why is it needed?", "Each whole number k is treated as the interval (k − 0.5, k + 0.5), because a discrete variable is being approximated by a continuous one."),
 ("Apply the continuity correction: P(X = k), P(X ≤ k), P(X < k), P(X ≥ k), P(X > k).", "k − 0.5 < Y < k + 0.5; Y < k + 0.5; Y < k − 0.5; Y > k − 0.5; Y > k + 0.5."),
 ("P(4 ≤ X ≤ 7) becomes what?", "P(3.5 < Y < 7.5) – stretch outwards at every included end."),
 ("What happens if you skip the continuity correction?", "The answer is noticeably less accurate (lecture: 0.311 instead of 0.383)."),
]),
("Lesson 6 · Sums of normals, sample mean, CLT", [
 ("Write the distributions of X + Y and X − Y for independent normals.", "X + Y ~ N(μ₁ + μ₂, σ₁² + σ₂²); X − Y ~ N(μ₁ − μ₂, σ₁² + σ₂²)."),
 ("Why do the variances ADD even for X − Y?", "Var(−Y) = Var(Y): subtracting still adds uncertainty."),
 ("Write the distribution of aX and of aX + bY.", "aX ~ N(aμ, a²σ²); aX + bY ~ N(aμ₁ + bμ₂, a²σ₁² + b²σ₂²)."),
 ("X ~ N(50, 25). Compare Var(3X) with Var(X₁ + X₂ + X₃).", "Var(3X) = 9 × 25 = 225; Var(X₁ + X₂ + X₃) = 3 × 25 = 75 – independent values partly cancel."),
 ("State the distribution of the sample mean from a normal population.", "X̄ ~ N(μ, σ²/n) exactly."),
 ("Define the standard error and write the sample-size formula.", "SE = σ/√n; n = (σ/SE)²."),
 ("State the Central Limit Theorem.", "For a large sample (n ≈ 30+) from ANY population with mean μ and variance σ², X̄ is approximately N(μ, σ²/n)."),
 ("If both the population σ and a sample s are given, which do you use for X̄?", "The population σ."),
]),
("Lesson 7 · Exponential", [
 ("What does the exponential distribution model?", "The waiting time until the first event (or between events) in a Poisson process with rate λ; also lifetimes."),
 ("Write the pdf, CDF and survival function of Exp(λ).", "f(t) = λe^{−λt}; F(t) = 1 − e^{−λt}; P(T > t) = e^{−λt}, t ≥ 0."),
 ("Write P(a < T < b) for the exponential.", "e^{−λa} − e^{−λb}."),
 ("State the mean and variance of Exp(λ).", "E = 1/λ; Var = 1/λ²."),
 ("Prove that the waiting time is exponential (4 lines).", "1. T > t means no events in [0, t]. 2. P(T > t) = e^{−λt}(λt)⁰/0! = e^{−λt}. 3. F(t) = 1 − e^{−λt}. 4. f(t) = F′(t) = λe^{−λt}."),
 ("State the memoryless property and what it means.", "P(T > a + b | T > a) = P(T > b) – the time already waited does not change the future chance."),
 ("What is the units trap with the exponential?", "λ and t must use the same unit – if λ is per minute, change seconds to minutes first."),
 ("Write the MGF of Exp(λ).", "M(t) = λ/(λ − t), t < λ."),
]),
("Lesson 7 · Gamma and chi-square", [
 ("Define the gamma function and state its key properties.", "Γ(α) = ∫₀^∞ t^{α−1} e^{−t} dt; Γ(1) = 1; Γ(α) = (α − 1)Γ(α − 1); Γ(n) = (n − 1)!; Γ(½) = √π."),
 ("What does a Gamma(α, λ) variable represent? Write its mean and variance.", "The waiting time until the α-th event in a Poisson process; E = α/λ, Var = α/λ²."),
 ("Write the Gamma(α, λ) pdf.", "f(x) = λ^α x^{α−1} e^{−λx} / Γ(α), x > 0."),
 ("How are the exponential and gamma related?", "Gamma(1, λ) = Exp(λ); the sum of α independent Exp(λ) is Gamma(α, λ)."),
 ("Write P(T ≤ t) for Gamma(2, λ).", "1 − e^{−λt}(1 + λt)."),
 ("Chi-square with ν df is which gamma? State its mean and variance.", "Gamma(ν/2, ½); mean ν, variance 2ν."),
 ("State the two links between the chi-square and the normal.", "Z ~ N(0, 1) → Z² ~ χ²₁; the sum of n independent Z² ~ χ²ₙ."),
 ("What distribution does (n − 1)S²/σ² follow, and why n − 1?", "χ²_{n−1}; one degree of freedom is lost because μ is estimated by x̄."),
 ("What does the chi-square table value χ²_α(ν) mean?", "The value with upper-tail area α: P(χ² > χ²_α(ν)) = α."),
]),
("Lesson 8 · Beta, t and F", [
 ("What does the Beta distribution model, and on what range?", "Proportions, on 0 < x < 1."),
 ("Write the Beta pdf and the beta function.", "f(x) = x^{α−1}(1 − x)^{β−1}/B(α, β); B(α, β) = Γ(α)Γ(β)/Γ(α + β)."),
 ("Write the mean and variance of Beta(α, β).", "E = α/(α + β); Var = αβ / [(α + β)²(α + β + 1)]."),
 ("Beta(1, 1) is which distribution? Describe the shapes when α = β, α < β, α > β.", "U(0, 1). α = β symmetric about 0.5; α < β skewed right (mass near 0); α > β skewed left (mass near 1)."),
 ("Define the t distribution.", "T = Z/√(U/ν) with Z ~ N(0, 1) and U ~ χ²_ν independent."),
 ("Write the t statistic for a sample mean and its distribution.", "T = (X̄ − μ)/(S/√n) ~ t_{n−1} – replacing σ by S turns Z into t."),
 ("How does t compare with Z? State its mean and variance.", "Symmetric, heavier tails; approaches N(0, 1) as ν grows; mean 0, Var = ν/(ν − 2)."),
 ("Define the F distribution.", "F = (U/ν₁)/(V/ν₂) with U ~ χ²_{ν₁}, V ~ χ²_{ν₂} independent."),
 ("What distribution does S₁²/S₂² follow (equal population variances)?", "F(n₁ − 1, n₂ − 1)."),
 ("State the reciprocal rule for lower-tail F values and the t–F link.", "F_{1−α}(ν₁, ν₂) = 1/F_α(ν₂, ν₁); T² ~ F(1, ν)."),
]),
]

# ============================================================== DA1014
D14 = [
("Lecture 01 · Communication basics and the model", [
 ("Define communication.", "Transferring information from one place, person or group to another."),
 ("List the six dimensions of communication (as pairs).", "Internal/external; formal/informal; vertical/horizontal; official/unofficial; written/oral; verbal/non-verbal."),
 ("Name as many of the 11 communication skills as you can.", "Active listening; questioning and probing; educating; fact-finding; setting and managing expectations; persuading; motivating; coaching; negotiating; resolving conflict; summarising and next steps. (NOT a skill: self-promotion.)"),
 ("List the steps of the Basic Communication Model in order.", "Sender → Encode → Transmit (through a medium, affected by noise) → Decode → Receiver → Acknowledge → Feedback/Response."),
 ("Define encode, transmit and decode.", "Encode: the sender turns thoughts into language. Transmit: the message is sent through a channel. Decode: the receiver turns it back into meaning."),
 ("What is noise? Give examples.", "Anything that distorts the message – jargon, distance, poor technology, bad timing, distractions, emotions."),
 ("Does 'acknowledge' mean the receiver agrees?", "No – it only signals the message was received; not agreement or understanding."),
 ("Define feedback/response.", "Once the message is decoded and understood, the receiver encodes a reply and sends it back to the sender."),
 ("Quote Drucker on communication.", "“The most important thing in communication is hearing what isn't said.”"),
 ("What six questions does a communication plan answer?", "Who needs what (and who is authorised); when; where it is stored; in what format; how it is retrieved; whether time zones, language and culture matter."),
 ("Write the channels formula. How many channels do 12 people have?", "n(n − 1)/2; 12 × 11/2 = 66."),
 ("List the factors that affect the choice of communication technology.", "Urgency; availability; ease of use; project environment (face-to-face/virtual, time zones, languages, culture); sensitivity and confidentiality."),
 ("Define interactive, push and pull communication with examples.", "Interactive: multi-directional, real time (meetings, calls) – most efficient. Push: sent to specific people (email, memos, reports) – sent ≠ understood. Pull: large volume/audience, people access it themselves (intranet, e-learning, knowledge repositories)."),
 ("Define synchronous and asynchronous communication and give the benefits of each.", "Sync: everyone at the same time, immediate reply (phone, video) – quick decisions, collaboration, urgent/complex issues. Async: reply when convenient (email, forums) – thoughtful replies, less pressure, no interruptions, non-urgent work."),
 ("When should you choose synchronous vs asynchronous?", "Sync: urgent, complex, emotional, needs consensus. Async: routine, one-way, many people, many time zones, needs a written record."),
 ("What do 'QB this project' and 'in your wheelhouse' mean?", "QB (quarterback) = lead, coordinate and make key decisions. In your wheelhouse = within your area of expertise."),
 ("State the benefits and risks of idioms and the guidance for using them.", "Benefits: colour, convey culture, connection. Risks: misunderstanding, cultural insensitivity, lost in translation. Guidance: know the audience, use sparingly, paraphrase, be respectful."),
 ("Define effective communication.", "Understanding the emotion and intention behind information, conveying a clear message, and listening so the other person feels heard and understood."),
 ("Define ethical communication.", "Giving honest, fact-based information in a way and context that is not misleading, with sensitivity, curiosity, openness and responsibility; it values free expression, diversity and dissent and never offends."),
 ("List the principles of ethical communication.", "Truthful and honest; active listening; non-judgmental; speak from your own experience; use the receiver's preferred channel (language, jargon, fluency, technology); avoid a negative tone; don't interrupt; respect privacy and confidentiality; accept responsibility."),
 ("What does the 'Chinese virus' / 'mpox' slide teach?", "Labels that link a disease to a group stigmatise people; use neutral terms (WHO renamed monkeypox to mpox)."),
 ("Explain the misleading-graph tricks: truncated axis, too-wide axis, aspect ratio.", "Truncated y-axis (tax 35% vs 39.6% from 34) exaggerates differences; a too-wide axis (temperature −10 to 110 °F) hides real change; stretching or squeezing the chart flattens or steepens a trend."),
 ("Explain the misleading-graph tricks: uneven time gaps, cherry-picking, pies, mixed units.", "Unequal time intervals drawn equally spaced (job loss, gas price); choosing only a convenient time window (1997–2011 temperature); pie slices that add to 193%; mixing weekly totals with daily counts (COVID chart)."),
 ("State the factors of professional communication.", "Plan and prepare (objectivity, formality); reveal the topic early; choose the best way to express it; understand the mindset of others."),
 ("What is needed in the beginning, middle and end phases of professional communication?", "Beginning: strong, concise, relevant message; know the audience; adapt and argue. Middle: confident delivery and body language; facts and well-founded opinion; concise, solution-focused. End: strong message and discussion; understanding; vision for future solutions."),
 ("List the six professional communication barriers.", "Non-attentive listening; interrupting; inappropriate reactions; jumping to conclusions; failing to notice body-language synchronicity; gender differences (use gender-neutral language)."),
]),
("Lecture 02 · Ethics in practice, EQ, listening, storytelling", [
 ("Name the five practical applications of ethical communication.", "Honesty and accuracy in reporting (Y-axis from 0); confidentiality and access; openness and responsibility; cross-cultural sensitivity; genuine mutual understanding (active listening)."),
 ("Define emotional intelligence (EQ).", "The ability to observe, perceive, distinguish, reason about and recognise emotions, and use them to guide action, solve problems and grow."),
 ("List and explain the five EQ components.", "Self-awareness (know your emotions); self-regulation (control impulses and reactions); motivation (drive beyond money or status); empathy (understand others' emotions); social skill (manage relationships, build networks)."),
 ("Which EQ component(s) for: scoping a new task; judging early facts; receiving critical feedback?", "Empathy + social skill; self-awareness; self-regulation."),
 ("Which is NOT an EQ component?", "Rational thinking / logic."),
 ("Name the four listener types.", "People-oriented (the speaker), action-oriented (what they want done), content-oriented (is the message accurate?), time-oriented (get to the point)."),
 ("Name and describe the four types of listening.", "Active (undivided attention, neutral, paraphrase and acknowledge); reflective (content AND feelings); critical (analyse and judge); ethical (caring, respects perspectives)."),
 ("List the non-verbal cues.", "Facial expressions, eye contact, body movement and posture, gestures, touch, personal space, voice."),
 ("Define data visualisation and storytelling with data.", "Visualisation: putting information into a visual context to see patterns, trends and outliers. Storytelling: building a compelling narrative from data to inform and influence a specific audience."),
 ("What are the stages of the LEGO picture?", "Data → sorted → arranged → presented visually → explained with a story."),
 ("List Harford's 10 Data Detective rules.", "Search your feelings; ponder your personal experience; avoid premature enumeration; step back and enjoy the view; get the back story; ask who is missing; demand transparency when the computer says no; don't take statistical bedrock for granted; misinformation can be beautiful; keep an open mind."),
 ("Give an example for 'Ask who is missing' and 'Demand transparency'.", "A survey sent only to 5-star reviewers; a black-box loan algorithm rejecting one area."),
 ("Which rule goes with Keynes' 'When my information changes, I alter my conclusions'?", "Rule 10: keep an open mind."),
 ("Why does storytelling work?", "Stories create an emotional connection, so information becomes understandable and memorable."),
 ("Describe the LKR example step by step.", "Table of rates → line chart 2012–2024 → message '168% depreciation since 2012' → emotional version 'toothpaste Rs 100 → Rs 268'."),
 ("Give the turnover story numbers and the three-part plan.", "500 staff, 75 left = 15%; pay 45%, growth 30%, work-life 25%; Sales 25%, Support 20%. Plan: salary benchmarking, leadership training tracks, clear promotion paths."),
]),
("Lecture 03 · Data visualisation and storytelling", [
 ("State the benefits of data storytelling and the elements of an effective visual.", "Benefits: communication, engagement, data-driven decisions, impact. Elements: clear and concise, relevant, visually appealing, interactive, accessible."),
 ("List the six steps of data storytelling.", "Understand the context; choose an appropriate visual; eliminate clutter; focus attention; think like a designer; tell a consistent story."),
 ("Distinguish exploratory and explanatory analysis. Which is storytelling?", "Exploratory = discover patterns (open-ended); explanatory = explain causes and relationships (structured). Storytelling is EXPLANATORY."),
 ("What should you do about the audience?", "Be specific; target the decision maker; understand their background, needs and pain points; use resonant language and values; balance their needs and yours."),
 ("How does your relationship with the audience change the presentation?", "First meeting vs established relationship; build trust and credibility (evidence, testimonials); adjust order, flow, detail and tone."),
 ("What does 'communicating with purpose' require?", "State what they should know or do; take a confident stance; suggest next steps; give explicit recommendations instead of staying neutral."),
 ("Compare a live presentation with a written document.", "Live: high control, less detail, adapt to the audience, Q&A. Written: low control, high detail, must be self-sufficient, reader's own pace."),
 ("Define a slideument.", "A slide deck that also works as a stand-alone document."),
 ("List the charts the lecture recommends.", "Simple text (one big number), table, heatmap, scatterplot, line, slopegraph, vertical/horizontal bar, stacked bars, waterfall, square area."),
 ("Why avoid pie charts, 3D charts and secondary y-axes? What instead?", "Pie: close values are hard to compare → sorted horizontal bars. 3D: distorts (B looked bigger than A) → flat 2D. Secondary axis: confusing → label directly or pull the graphs apart vertically sharing the x-axis."),
 ("Define clutter, cognitive load and perceived cognitive load.", "Clutter: elements that take space without adding understanding. Cognitive load: mental effort to learn. Perceived load: how hard the audience THINKS it will be – minimise it."),
 ("List the six Gestalt principles.", "Similarity, proximity, closure, continuity, figure-ground, symmetry."),
 ("Define pre-attentive attributes and name as many as you can.", "Visual features processed automatically before conscious thought. Orientation, shape, line length, line width, size, curvature, added marks, enclosure, hue, intensity, spatial position, motion."),
 ("What does the 'count the 3s' demonstration show?", "Counting grey digits is slow; when the 3s are dark you see them instantly – intensity/colour guides attention."),
 ("List the design principles ('think like a designer').", "Form follows function; affordances (highlight, de-clutter, hierarchy); accessibility; aesthetics; audience acceptance; trust your eye."),
 ("Why tell a consistent story?", "Clarity and coherence, credibility, engagement, easier decisions."),
]),
("Lecture 04 · Tips, persuasion, cross-cultural communication", [
 ("List the seven data storytelling tips.", "Most important information only (one point per slide); titles tell the story; 15-second rule; colour for contrast; consistent formatting; don't break conventions; use comparisons."),
 ("What is the 15-second rule?", "A visual should be understood within 15 seconds."),
 ("Define persuasion. Is it an art or a science?", "Convincing someone to believe or do something using arguments, evidence and language. An art, not a science."),
 ("Why are persuasion skills important in storytelling?", "Engage the audience, convey meaning, build trust, influence decisions, overcome objections."),
 ("List the four steps to be more persuasive.", "Know your audience; understand the occasion; define your call to action (the ask); choose your persuasion tools."),
 ("Name the five decision-making styles and how to persuade each.", "Charismatic: bottom line, results, visuals. Thinker: lots of data and method, time. Skeptic: build credibility fast, concrete examples. Follower: case studies and testimonials. Controller: structured logic, let them own the idea."),
 ("Define ethos, logos and pathos with examples.", "Ethos: credibility (a doctor's expertise). Logos: logic and data (effectiveness chart). Pathos: emotion (charity images)."),
 ("Name the other six persuasion tools.", "Social proof, scarcity, reciprocity, commitment and consistency, authority, liking."),
 ("Define cross-cultural communication and say why it matters.", "Effective interaction across cultures – understanding differences, adapting style, building relationships. Global business, diversity and inclusion, relationships, conflict resolution, cultural exchange."),
 ("List the eight Culture Map scales.", "Communicating, evaluating, persuading, leading, deciding, trusting, disagreeing, scheduling."),
 ("Give Edward Hall's analogy for high and low context.", "Long-married couple (high context – subtle cues) vs newlyweds (low context – explicit, repeated)."),
 ("Compare low-context and high-context communication, with countries.", "Low: explicit, direct, verbal, business separate from relationships (USA, Germany, Australia, Canada). High: meaning in context, tone and body language, relationships and harmony (Japan, China, India, Saudi Arabia)."),
 ("What does 'It will be very difficult, but I'll do my best' usually mean in a high-context culture?", "A polite 'no'."),
 ("Give strategies for working with high-context and with low-context people.", "High: listen for what isn't said, read the air, ask clarifying questions, be patient, acknowledge differences. Low: be clear and direct, purpose up front, all details, summarise and follow up, avoid excessive politeness."),
 ("Where is misunderstanding greatest (A, B or C) and what is the fix?", "C – two different high-context cultures. Use low-context processes: oral recap, each person states next steps, written recap (explain why first)."),
 ("Define cognitive and affective trust.", "Cognitive: from competence and reliability. Affective: from emotional closeness and friendship."),
 ("Compare task-based and relationship-based trust.", "Task-based: practical relationships, quick to build, easy to move on after firing. Relationship-based: deep and slow, loyalty to the person – team and clients may leave with them."),
 ("Explain peach and coconut cultures.", "Peach (USA, Brazil): friendly with strangers, but not true friendship. Coconut (Germany, Russia): reserved at first, then deep and loyal."),
 ("Compare principles-first and applications-first reasoning, with countries.", "Principles-first (deductive, 'why' first): France, Italy, Spain, Germany. Applications-first (inductive, 'how' first): USA, UK. The UK is applications-first compared with Europe but principles-first compared with the USA."),
 ("Explain holistic vs specific thinking and 'macro to micro'.", "Holistic (Asian): big picture and connections; specific (Western): parts. Macro → micro: address from province down, surname first, year first."),
 ("Give five strategies for managing multicultural teams.", "Act as a cultural bridge; mix team members across sites; cultural liaisons and clear roles; simple language, no idioms, video when possible; rotate meeting times; psychological safety; see individuals, not stereotypes. (Diverse teams are over 30% more likely to outperform.)"),
]),
("Lecture 05 · Information retrieval", [
 ("Define information retrieval and a corpus.", "IR: obtaining relevant information from a large collection in response to a user query. Corpus: a large, structured set of texts used for IR and NLP."),
 ("Describe the IR system flow.", "Information need → query formulation → IR engine (text processing, storage, matching, evaluation) over the document collection → relevance ranking → results → feedback and refinement loop."),
 ("List the five core components of an IR system. What is BM25?", "Document collection, indexing component, query processor, ranking algorithm, user interface. BM25 = the most common ranking algorithm; it stops repeated keywords over-inflating a score."),
 ("Define token, type and term.", "Token: each occurrence of a word. Type: each distinct form, counted once. Term: the normalised index unit (lowercase + stemming)."),
 ("Count tokens, types and terms in 'The dog barked at the dog.'", "6 tokens; 4 types (The = the); 4 terms (the, dog, bark, at)."),
 ("Describe a term-document incidence matrix.", "Rows = terms, columns = documents, cell = 1 if the term is in the document, else 0."),
 ("D1 Silva lives in Galle; D2 Smith lives in New York; D3 Silva and Smith met in London. Answer Silva AND Smith, Silva OR Smith, Silva AND NOT Smith.", "101 AND 011 = 001 → D3; 101 OR 011 = 111 → D1, D2, D3; 101 AND 100 = 100 → D1."),
 ("List the six challenges of the incidence matrix.", "High storage (sparse); slow processing; poor scalability and updates; no term frequency (no ranking); no advanced/semantic models; heavy Boolean computation."),
 ("Define indexing and give six reasons it matters.", "Organising data so queries are answered fast (a term → document map). Speed, resource efficiency, optimised queries, ranking (TF, DF), advanced features, scalability."),
 ("Describe an inverted index and the four steps to build it.", "Dictionary of terms + a postings list of documents for each term. Steps: list (term, docID) pairs → sort by term → merge duplicates with document frequency → answer queries from the postings."),
 ("Give the advantages, applications and limitations of an inverted index.", "Advantages: fast, compact, Boolean and ranked retrieval. Applications: search engines, text mining/spam filtering, document filtering. Limitations: positional data grows, costly updates, literal (no synonyms)."),
 ("Write precision and recall. When is each crucial?", "Precision = relevant retrieved/retrieved (web search). Recall = relevant retrieved/all relevant (legal and medical search)."),
 ("Write the F1-score and say why a harmonic mean is used.", "F1 = 2PR/(P + R); it stays low if EITHER precision or recall is low."),
 ("Define P@k and R@k. What is the weakness of P@k?", "P@k = relevant in top k / k; R@k = relevant in top k / all relevant. P@k is not rank-aware, and k changes the result."),
 ("Write AP and MAP and give the range of MAP.", "AP = (1/N) Σ P(k) × rel(k) (precision at each relevant rank, averaged); MAP = mean of AP over queries; 0 to 1."),
 ("Write the NDCG and MRR formulas.", "DCG = Σ relᵢ/log₂(i + 1), NDCG = DCG/IDCG (0 to 1). MRR = (1/Q) Σ 1/rank of the first relevant result."),
 ("First relevant results at ranks 1, 3, 6, 2. Find MRR.", "(1 + 0.33 + 0.17 + 0.5)/4 = 0.5."),
 ("Name the two non-formula evaluation measures.", "Response (execution) time and user satisfaction."),
 ("List the five challenges in IR evaluation.", "Subjective relevance; ambiguous queries; precision–recall trade-off; different user needs; system performance ≠ user satisfaction."),
 ("Define multimedia IR and 'semantic'.", "Storing, managing and retrieving text, images, audio and video by content features. Semantic = meaning, concepts, context."),
 ("Give the five MIR application areas with an example each.", "Image search (Google Images); video (YouTube); music (Shazam); medical images (PACS); digital libraries (Google Books)."),
 ("List the five key components of MIR.", "Data types; feature extraction (low-level and high-level); query mechanisms (text, content-based, multimodal); search techniques (keyword, similarity, relevance feedback); filtering and ranking."),
 ("What is the semantic gap?", "The gap between low-level features (pixels, pitch) and the high-level meaning users think in."),
 ("Describe GEMINI and its workflow.", "GEneric Multimedia INdexIng: feature vectors, similarity search, metric-space indexing, generic across media, dimensionality reduction. Workflow: extract features → index → query vector and distances → rank by similarity."),
 ("What does YouTube add beyond GEMINI?", "Deep learning, hybrid retrieval (metadata + content), massive scalability, real-time processing."),
]),
]

# ---- worked examples for the maths subjects (every calculation type) ----
from ex_math import EX11, EX13
from recall_extra import X11, X13, X14
for _data, _ex, _x in ((D11, EX11, X11), (D13, EX13, X13), (D14, {}, X14)):
    _titles = [t for t, _ in _data]
    assert set(_ex) <= set(_titles) and set(_x) <= set(_titles), (set(_ex) | set(_x)) - set(_titles)
    for _t, _items in _data:
        _xs = _x.get(_t, [])
        _items.extend([i for i in _xs if not i[0].startswith("<b>Example.")])          # remaining slide concepts
        _items.extend(_ex.get(_t, []))                                                    # worked examples
        _items.extend([i for i in _xs if i[0].startswith("<b>Example.")])              # lecture examples / exercises

CSS = """
@page { size:A4; margin:10mm 10mm 11mm; }
* { box-sizing:border-box; }
body { margin:0; font-family:"Segoe UI",Arial,sans-serif; color:#000; font-size:9.6pt; line-height:1.36; }
.top { border-bottom:2px solid #000; margin-bottom:6px; padding-bottom:3px; } .top h1 { font-size:14.5pt; margin:0; } .top p { margin:1px 0 0; font-size:8.6pt; }
.cols { columns:2; column-gap:7mm; column-rule:1px solid #999; }
h2 { font-size:10.4pt; margin:6px 0 3px; padding:1px 0; border-bottom:1.3px solid #000; break-after:avoid; }
.q { display:flex; gap:5px; margin:0 0 4px; break-inside:avoid; } .q b { min-width:22px; }
.a { margin:0 0 5px; break-inside:avoid; } .a .qq { font-weight:600; } .a .aa { margin-left:22px; }
.a .n { display:inline-block; min-width:22px; font-weight:700; }
"""

import re as _re
def mt(t):
    t = _re.sub(r"\^\{([^{}]*)\}", lambda m: "<sup>" + m.group(1) + "</sup>", t)
    t = _re.sub(r"_\{([^{}]*)\}", lambda m: "<sub>" + m.group(1) + "</sub>", t)
    t = _re.sub(r"_([A-Za-zα-ω])", lambda m: "<sub>" + m.group(1) + "</sub>", t)
    t = _re.sub(r"\^([^\s{(<])", lambda m: "<sup>" + m.group(1) + "</sup>", t)
    return t
def render(code, title, data):
    base = pathlib.Path(rf"d:\Degrees\Colombo uni - Data analatyics\1st year\Semester 2\Part 2")
    subj = next(p for p in base.iterdir() if p.name.startswith(code))
    n = 0; qh = []; ah = []
    for sec, items in data:
        qh.append(f"<h2>{sec}</h2>"); ah.append(f"<h2>{sec}</h2>")
        for q, a in items:
            n += 1; q, a = mt(q), mt(a)
            plain = _re.sub(r"<[^>]+>", "", a)
            k = max(4, min(10, round(len(plain) / 46) + 2)) if q.startswith("<b>Example.") else max(2, min(7, round(len(plain) / 52) + 1))   # lines sized to the answer
            qh.append(f"<div class='qb'><div class='q'><b>{n}.</b><span>{q}</span></div>" + "<div class='ln'></div>" * k + "</div>")
            ah.append(f"<div class='a'><div class='qq'><span class='n'>{n}.</span>{q}</div><div class='aa'>{a}</div></div>")
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    import pymupdf
    for kind, body, sub in [("Questions", qh, f"{n} recall questions covering every definition, formula, model and rule in the short notes and slides" + (" – plus a worked example of every calculation type and every lecture example, exercise and revision exercise (marked Example)." if code != "DA1014" else ", including small details from picture slides and activities.") + " Write your answer on the lines, then check with the Answers sheet."),
                            ("Answers", ah, f"Answers to all {n} recall questions, in the same order.")]:
        out = subj / "09 Exam Practice" / kind / "8 Recall Questions"; out.mkdir(parents=True, exist_ok=True)
        html = pathlib.Path(__file__).parent / f"recall_{code}_{kind}.html"
        extra = "body{font-size:10pt;line-height:1.38} .qb{break-inside:avoid;margin:0 0 7px} .q{margin:0 0 1px} .ln{height:7.2mm;border-bottom:1px solid #9a9a9a;margin-left:22px}" if kind == "Questions" else "body{font-size:9pt;line-height:1.3} .a{margin:0 0 3.5px}"
        html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body><div class='top'><h1>{code} · {title} – Recall {kind}</h1><p>{sub}</p></div><div class='cols'>{''.join(body)}</div></body></html>", encoding="utf-8")
        pdf = out / f"{code} Recall Questions - {kind}.pdf"
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()], check=False, capture_output=True, timeout=120)
        d = pymupdf.open(pdf)
        print(code, kind, n, "questions,", d.page_count, "pages", [round(max(x[3] for x in p.get_text('blocks')) / p.rect.height, 2) for p in d])
        d[0].get_pixmap(dpi=60).save(pathlib.Path(__file__).parent / f"rc_{code}_{kind}.png")

render("DA1011", "Discrete Probability Distributions", D11)
render("DA1013", "Continuous Probability Distributions", D13)
render("DA1014", "IR and Communication Skills", D14)
