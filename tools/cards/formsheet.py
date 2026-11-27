"""Formula fill-in sheets (blank + answer key) for DA1011 and DA1013.
Each row: (item name, equation, definition / what it is used for)."""
import pathlib, subprocess, re

F11 = [
("Random variables and moments", [
 ("Conditions for a valid pmf", "f(x) ≥ 0 for all x;  Σ f(x) = 1", "f(x) = P(X = x) gives the probability of each value; used to check a pmf and find unknown constants (k)."),
 ("CDF of a discrete X", "F(t) = P(X ≤ t) = Σ<sub>x ≤ t</sub> f(x)", "Running total of probabilities up to t; a non-decreasing step function from 0 to 1."),
 ("P(X = x) from the CDF", "P(X = x) = F(x) − F(x − 1)", "The size of the jump of F at x."),
 ("Expected value", "E(X) = Σ x f(x)", "The mean / long-run average (balance point) of X."),
 ("Second moment", "E(X²) = Σ x² f(x)", "Needed to find the variance."),
 ("Variance (shortcut)", "Var(X) = E(X²) − [E(X)]²", "Average squared distance from the mean – measures spread."),
 ("Linear change of variable", "E(aX + b) = aE(X) + b;  Var(aX + b) = a² Var(X)", "Shifting by b moves the mean only; scaling by a multiplies the variance by a²."),
 ("Moment generating function", "M(t) = E(e<sup>tX</sup>) = Σ e<sup>tx</sup> f(x)", "Generates all moments and identifies the distribution; exists if finite for t near 0."),
 ("Moments from the MGF", "E(X) = M′(0);  E(X²) = M″(0);  Var = M″(0) − [M′(0)]²;  M(0) = 1", "Differentiate and put t = 0. The coefficient of e<sup>xt</sup> is P(X = x)."),
 ("Useful sums", "Σ i = n(n + 1)/2;  Σ i² = n(n + 1)(2n + 1)/6;  Σ<sub>k=0</sub><sup>n−1</sup> ar<sup>k</sup> = a(1 − r<sup>n</sup>)/(1 − r)", "Used in uniform proofs and geometric-series MGFs."),
]),
("Discrete uniform, Bernoulli, Binomial", [
 ("Discrete uniform pmf, mean, variance", "f(x) = 1/N, x = 1, …, N;  E = (N + 1)/2;  Var = (N² − 1)/12", "All N values equally likely (die, numbered wheel, raffle)."),
 ("Discrete uniform MGF", "M(t) = e<sup>t</sup>(1 − e<sup>Nt</sup>) / [N(1 − e<sup>t</sup>)]", "From the geometric series."),
 ("Bernoulli pmf", "f(x) = p<sup>x</sup> q<sup>1−x</sup>, x = 0, 1;  q = 1 − p", "One trial with two outcomes: success (1) or failure (0)."),
 ("Bernoulli mean, variance, MGF", "E = p;  Var = pq;  M(t) = q + pe<sup>t</sup>", "Building block of the binomial."),
 ("Binomial pmf", "P(X = x) = <sup>n</sup>C<sub>x</sub> p<sup>x</sup> q<sup>n−x</sup>, x = 0, …, n", "Number of successes in n independent trials with constant p (BINS)."),
 ("Binomial mean, variance, MGF", "E = np;  Var = npq;  M(t) = (q + pe<sup>t</sup>)<sup>n</sup>", "Expected count; find n and p from E and Var; identify from the MGF."),
 ("P(at least one success)", "P(X ≥ 1) = 1 − q<sup>n</sup>", "Complement shortcut."),
]),
("Poisson", [
 ("Poisson pmf", "P(X = x) = e<sup>−λ</sup> λ<sup>x</sup> / x!, x = 0, 1, 2, …", "Number of events in a fixed time/length/area at a constant average rate λ."),
 ("Poisson mean, variance, MGF", "E = Var = λ;  M(t) = e<sup>λ(e<sup>t</sup> − 1)</sup>", "Mean and variance are equal."),
 ("Rate for an interval of length t", "Use λt:  P(X = x) = e<sup>−λt</sup>(λt)<sup>x</sup>/x!", "Scale the rate to the time/length in the question."),
 ("Sum of independent Poissons", "Po(λ₁) + Po(λ₂) = Po(λ₁ + λ₂)", "Combine counts from separate sources."),
 ("Poisson approximation to the binomial", "Bin(n, p) ≈ Po(np) when n ≥ 20 and p ≤ 0.05", "Many trials with a tiny chance (n → ∞, p → 0, np constant)."),
]),
("Hypergeometric, Geometric, Negative binomial", [
 ("Hypergeometric pmf", "P(X = x) = <sup>K</sup>C<sub>x</sub> · <sup>N−K</sup>C<sub>n−x</sub> / <sup>N</sup>C<sub>n</sub>", "Successes in a sample of n drawn WITHOUT replacement from N items with K successes."),
 ("Hypergeometric mean and variance", "E = nK/N;  Var = n(K/N)(1 − K/N)(N − n)/(N − 1)", "(N − n)/(N − 1) is the finite-population correction."),
 ("Binomial approximation to the hypergeometric", "Hyp(N, n, K) ≈ Bin(n, K/N) when n/N ≤ 0.05", "A small sample from a large lot hardly changes the proportion."),
 ("Geometric pmf (X = failures before 1st success)", "P(X = x) = p q<sup>x</sup>, x = 0, 1, 2, …", "Waiting for the first success; first success on trial k → x = k − 1."),
 ("Geometric mean, variance, MGF", "E = q/p;  Var = q/p²;  M(t) = p/(1 − qe<sup>t</sup>)", "Memoryless."),
 ("Negative binomial pmf (X = failures before r-th success)", "P(X = x) = <sup>x+r−1</sup>C<sub>x</sub> p<sup>r</sup> q<sup>x</sup>, x = 0, 1, 2, …", "Waiting for the r-th success; r-th success on trial n → x = n − r."),
 ("Negative binomial mean, variance, MGF", "E = rq/p;  Var = rq/p²;  M(t) = [p/(1 − qe<sup>t</sup>)]<sup>r</sup>", "r geometric waits added; geometric is r = 1."),
]),
("Multinomial and joint distributions", [
 ("Multinomial pmf", "P = n!/(x₁! x₂! … x<sub>k</sub>!) · p₁<sup>x₁</sup> p₂<sup>x₂</sup> … p<sub>k</sub><sup>x<sub>k</sub></sup>", "Counts in k > 2 categories over n independent trials."),
 ("Multinomial conditions", "Σ p<sub>i</sub> = 1;  Σ x<sub>i</sub> = n", "Categories cover every outcome; counts cover every trial."),
 ("Marginal count and fused cells", "X<sub>i</sub> ~ Bin(n, p<sub>i</sub>), E(X<sub>i</sub>) = np<sub>i</sub>;  fused cell probability = p<sub>1</sub> + p<sub>2</sub>", "One category vs the rest; joining categories adds their probabilities."),
 ("Without replacement, several groups", "<sup>K₁</sup>C<sub>x₁</sub> <sup>K₂</sup>C<sub>x₂</sub> <sup>K₃</sup>C<sub>x₃</sub> / <sup>N</sup>C<sub>n</sub>", "Hypergeometric idea with more than two groups."),
 ("Joint pmf conditions", "f(x, y) > 0 on S, 0 outside;  ΣΣ f(x, y) = 1", "f(x, y) = P(X = x and Y = y)."),
 ("Marginal pmfs", "f<sub>X</sub>(x) = Σ<sub>y</sub> f(x, y);  f<sub>Y</sub>(y) = Σ<sub>x</sub> f(x, y)", "Row / column totals of the joint table."),
 ("Expectation of a function", "E[g(X, Y)] = ΣΣ g(x, y) f(x, y);  E(XY) = ΣΣ xy f(x, y)", "Used for E(X + Y), E(XY) and variances from a joint table."),
 ("Covariance", "Cov(X, Y) = E[(X − μ<sub>X</sub>)(Y − μ<sub>Y</sub>)] = E(XY) − E(X)E(Y)", "Whether X and Y move together (+) or oppositely (−)."),
 ("Correlation", "ρ = Cov(X, Y)/(σ<sub>X</sub> σ<sub>Y</sub>),  −1 ≤ ρ ≤ 1", "Unit-free strength and direction of the LINEAR relationship."),
 ("Independence", "f(x, y) = f<sub>X</sub>(x) f<sub>Y</sub>(y) for every (x, y)", "Independent ⇒ Cov = 0 (but Cov = 0 does not prove independence)."),
 ("Variance of a sum", "Var(X ± Y) = Var(X) + Var(Y) ± 2Cov(X, Y)", "Variance of a total or difference of related variables."),
]),
]

F13 = [
("pdf, CDF and moments", [
 ("Conditions for a pdf", "f(x) ≥ 0;  ∫<sub>−∞</sub><sup>∞</sup> f(x) dx = 1", "f is a density; probability is AREA. Used to check a pdf and find k."),
 ("Probability of an interval", "P(a < X < b) = ∫<sub>a</sub><sup>b</sup> f(x) dx = F(b) − F(a);  P(X = a) = 0", "Area between a and b; < and ≤ are the same."),
 ("CDF and pdf", "F(x) = P(X ≤ x) = ∫<sub>−∞</sub><sup>x</sup> f(u) du;  f(x) = F′(x)", "Area to the left of x; differentiate F to get f."),
 ("Median", "F(m) = 0.5", "The value that splits the area in half."),
 ("Mean and variance", "E(X) = ∫ x f(x) dx;  E(X²) = ∫ x² f(x) dx;  Var = E(X²) − [E(X)]²", "Balance point and spread of a continuous X."),
 ("Moment generating function", "M(t) = E(e<sup>tX</sup>) = ∫ e<sup>tx</sup> f(x) dx;  E(X<sup>n</sup>) = M<sup>(n)</sup>(0)", "Generates the moments about the origin."),
]),
("Uniform and normal", [
 ("Uniform pdf and CDF", "f(x) = 1/(b − a), a ≤ x ≤ b;  F(x) = (x − a)/(b − a)", "Every equal-length interval equally likely (flat pdf)."),
 ("Uniform mean, variance, probability", "E = (a + b)/2;  Var = (b − a)²/12;  P(c < X < d) = (d − c)/(b − a)", "Rectangle area = width × height."),
 ("Normal pdf", "f(x) = [1/(σ√(2π))] e<sup>−(x−μ)²/(2σ²)</sup>", "Bell-shaped, symmetric about μ; X ~ N(μ, σ²) – second number is the VARIANCE."),
 ("Standardising", "Z = (X − μ)/σ ~ N(0, 1)", "Turns any normal into the standard normal so one table works; compare z-scores."),
 ("Using Φ", "P(X < x) = Φ(z);  P(X > x) = 1 − Φ(z);  P(a < X < b) = Φ(z<sub>b</sub>) − Φ(z<sub>a</sub>);  Φ(−z) = 1 − Φ(z)", "Φ = area to the left of z (if the table gives 0 to z, add 0.5)."),
 ("Inverse use", "x = μ + zσ", "From a probability back to a value; two equations find μ and σ."),
 ("Empirical rule", "μ ± σ: 68%;  μ ± 2σ: 95%;  μ ± 3σ: 99.7%", "Quick percentages for normal data (34, 13.5, 2.35, 0.15% slices)."),
]),
("Normal approximations", [
 ("Normal approximation to the binomial", "Bin(n, p) ≈ N(np, npq) if np ≥ 5 and nq ≥ 5", "Large binomial counts."),
 ("Normal approximation to the Poisson", "Po(λ) ≈ N(λ, λ) for large λ", "Large Poisson counts."),
 ("Continuity correction", "X = k → k − 0.5 < Y < k + 0.5;  X ≤ k → Y < k + 0.5;  X < k → Y < k − 0.5;  X ≥ k → Y > k − 0.5;  X > k → Y > k + 0.5", "Each integer becomes an interval of width 1 when a discrete variable is approximated by a continuous one."),
]),
("Sums, sample mean, CLT", [
 ("Sum and difference of independent normals", "X ± Y ~ N(μ₁ ± μ₂, σ₁² + σ₂²)", "Variances ALWAYS add."),
 ("Linear combination", "aX + bY ~ N(aμ₁ + bμ₂, a²σ₁² + b²σ₂²);  aX ~ N(aμ, a²σ²)", "Note Var(3X) = 9σ² but Var(X₁ + X₂ + X₃) = 3σ²."),
 ("Sample mean (normal population)", "X̄ ~ N(μ, σ²/n);  Z = (X̄ − μ)/(σ/√n)", "Exact for normal data."),
 ("Standard error and sample size", "SE = σ/√n;  n = (σ/SE)²", "Spread of the sample mean; sample size for a target SE."),
 ("Central Limit Theorem", "X̄ ≈ N(μ, σ²/n) for large n (≈ 30+)", "Holds for ANY population with mean μ and variance σ²."),
]),
("Exponential, Gamma, chi-square", [
 ("Exponential pdf, CDF, survival", "f(t) = λe<sup>−λt</sup>;  F(t) = 1 − e<sup>−λt</sup>;  P(T > t) = e<sup>−λt</sup>, t ≥ 0", "Waiting time until the first event in a Poisson process with rate λ; lifetimes."),
 ("Exponential interval, mean, variance, MGF", "P(a < T < b) = e<sup>−λa</sup> − e<sup>−λb</sup>;  E = 1/λ;  Var = 1/λ²;  M(t) = λ/(λ − t)", "Keep λ and t in the same units."),
 ("Memoryless property", "P(T > a + b | T > a) = P(T > b)", "Time already waited does not change the future chance."),
 ("Gamma function", "Γ(α) = ∫<sub>0</sub><sup>∞</sup> t<sup>α−1</sup>e<sup>−t</sup> dt;  Γ(α) = (α − 1)Γ(α − 1);  Γ(n) = (n − 1)!;  Γ(½) = √π", "Extends factorials; used in Gamma and Beta constants."),
 ("Gamma pdf, mean, variance", "f(x) = λ<sup>α</sup>x<sup>α−1</sup>e<sup>−λx</sup>/Γ(α), x > 0;  E = α/λ;  Var = α/λ²", "Waiting time until the α-th event; Gamma(1, λ) = Exp(λ)."),
 ("Gamma probabilities (integer α)", "P(X ≤ x) = 1 − Σ<sub>k=0</sub><sup>α−1</sup> e<sup>−λx</sup>(λx)<sup>k</sup>/k!;  α = 2: 1 − e<sup>−λx</sup>(1 + λx)", "X > x ⇔ fewer than α events by time x."),
 ("Chi-square", "χ²<sub>ν</sub> = Gamma(ν/2, ½);  E = ν;  Var = 2ν", "Used for sample variances; table value has upper-tail area α."),
 ("Links to the normal", "Z² ~ χ²₁;  Σ Z<sub>i</sub>² ~ χ²<sub>n</sub>;  (n − 1)S²/σ² ~ χ²<sub>n−1</sub>", "One df is lost by estimating μ with x̄."),
]),
("Beta, t and F", [
 ("Beta function", "B(α, β) = ∫<sub>0</sub><sup>1</sup> x<sup>α−1</sup>(1 − x)<sup>β−1</sup> dx = Γ(α)Γ(β)/Γ(α + β)", "Normalising constant of the Beta pdf."),
 ("Beta pdf, mean, variance", "f(x) = x<sup>α−1</sup>(1 − x)<sup>β−1</sup>/B(α, β), 0 < x < 1;  E = α/(α + β);  Var = αβ/[(α + β)²(α + β + 1)]", "Models proportions; Beta(1, 1) = U(0, 1)."),
 ("t distribution", "T = Z/√(U/ν) ~ t<sub>ν</sub>;  E = 0;  Var = ν/(ν − 2)", "Heavier tails than N(0, 1); → N(0, 1) as ν grows."),
 ("t statistic for a sample mean", "T = (X̄ − μ)/(S/√n) ~ t<sub>n−1</sub>", "Used when σ is unknown and replaced by S."),
 ("F distribution", "F = (U/ν₁)/(V/ν₂) ~ F(ν₁, ν₂);  E = ν₂/(ν₂ − 2)", "Ratio of scaled chi-squares; positive and right-skewed."),
 ("Variance ratio and reciprocal rule", "S₁²/S₂² ~ F(n₁ − 1, n₂ − 1) (equal σ²);  F<sub>1−α</sub>(ν₁, ν₂) = 1/F<sub>α</sub>(ν₂, ν₁);  T² ~ F(1, ν)", "Comparing two variances; lower-tail F values from the table."),
]),
]

CSS = """
@page { size:A4; margin:9mm 9mm 10mm; }
* { box-sizing:border-box; }
body { margin:0; font-family:"Segoe UI",Arial,sans-serif; color:#000; font-size:9.4pt; line-height:1.3; }
.top { border-bottom:2px solid #000; margin-bottom:5px; padding-bottom:3px; } .top h1 { font-size:14pt; margin:0; } .top p { margin:1px 0 0; font-size:8.6pt; }
h2 { font-size:10.4pt; margin:7px 0 2px; break-after:avoid; }
table { width:100%; border-collapse:collapse; table-layout:fixed; } tr { break-inside:avoid; }
th, td { border:1px solid #000; padding:3px 5px; vertical-align:top; text-align:left; }
th { font-size:8.8pt; background:#fff; }
td.n { width:7mm; font-weight:700; } td.i { width:47mm; font-weight:600; }
col.c1 { width:7mm; } col.c2 { width:47mm; } col.c3 { width:auto; } col.c4 { width:62mm; }
 .key td { font-size:9pt; }
"""

def render(code, title, data):
    base = pathlib.Path(r"d:\Degrees\Colombo uni - Data analatyics\1st year\Semester 2\Part 2")
    subj = next(p for p in base.iterdir() if p.name.startswith(code))
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    import pymupdf
    total = sum(len(r) for _, r in data)
    for kind in ("Questions", "Answers"):
        n = 0; body = []
        for sec, rows in data:
            body.append(f"<h2>{sec}</h2><table class='{'blank' if kind == 'Questions' else 'key'}'><colgroup><col class='c1'><col class='c2'><col class='c3'><col class='c4'></colgroup>"
                        "<tr><th>#</th><th>Formula / item</th><th>Equation</th><th>Definition · what it is used for</th></tr>")
            for item, eq, de in rows:
                n += 1
                plain = re.sub(r"<[^>]+>", "", eq)
                h = f" style='height:{max(16, min(34, 9 + len(plain) * 0.16)):.0f}mm'" if kind == "Questions" else ""
                body.append(f"<tr{h}><td class='n'>{n}</td><td class='i'>{item}</td><td>{'' if kind == 'Questions' else eq}</td><td>{'' if kind == 'Questions' else de}</td></tr>")
            body.append("</table>")
        sub = (f"Fill in the equation and the definition / use for each of the {total} items. Check with the answer key."
               if kind == "Questions" else f"Answer key: all {total} equations with their definitions and uses.")
        html = pathlib.Path(__file__).parent / f"form_{code}_{kind}.html"
        html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='top'><h1>{code} · {title} – Formula Sheet ({'fill in' if kind == 'Questions' else 'answer key'})</h1><p>{sub}</p></div>{''.join(body)}</body></html>", encoding="utf-8")
        out = subj / "09 Exam Practice" / kind / "9 Formula Fill-in"; out.mkdir(parents=True, exist_ok=True)
        pdf = out / f"{code} Formula Fill-in - {kind}.pdf"
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()], check=False, capture_output=True, timeout=120)
        d = pymupdf.open(pdf)
        print(code, kind, total, "items,", d.page_count, "pages", [round(max(x[3] for x in p.get_text('blocks')) / p.rect.height, 2) for p in d])
        d[0].get_pixmap(dpi=60).save(pathlib.Path(__file__).parent / f"fs_{code}_{kind}.png")

render("DA1011", "Discrete Probability Distributions", F11)
render("DA1013", "Continuous Probability Distributions", F13)
