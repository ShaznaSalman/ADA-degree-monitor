"""Extra questions so every section has at least 8 different question types. Numbers computed; Excel outputs were verified in Excel."""
import math

def extend(add):
    C = math.comb
    def Phi(z): return round(0.5 * (1 + math.erf(round(z, 2) / math.sqrt(2))), 4)
    def pp(l, k): return math.exp(-l) * l**k / math.factorial(k)
    f4 = lambda x: f"{x:.4f}"

    S = "DA1011"
    add(f"{S}-3", "11-3h", "On average 10 tankers arrive per day (Poisson); the port can handle 15. P(tankers are turned away)?",
        1 - sum(pp(10, k) for k in range(16)), [sum(pp(10, k) for k in range(16)), pp(10, 15), 1 - sum(pp(10, k) for k in range(15)), 0.15],
        "P(X > 15) = 1 − P(X ≤ 15) = 1 − 0.9513 = 0.0487.")
    add(f"{S}-3", "11-3i", "Radioactive particles average 4 per millisecond. What λ do you use for 2 milliseconds?", 8, [4, 2, 6, 16],
        "λt = 4 × 2 = 8 (the slide's 't = 3' was a typo).")
    add(f"{S}-5", "11-5f", "The MGF of the negative binomial (failures before the r-th success) is:", "[p/(1 − qeᵗ)]^r", ["p/(1 − qeᵗ)", "(q + peᵗ)^r", "e^{r(eᵗ − 1)}", "r p/(1 − qeᵗ)"],
        "It is the geometric MGF raised to the power r – r independent geometric waits.")
    add(f"{S}-5", "11-5g", "The 5th success happens on the 11th trial. How many failures x is that?", 6, [5, 11, 16, 4], "x = n − r = 11 − 5 = 6.")
    add(f"{S}-5", "11-5h", "Pat sells at each house with p = 0.4 and needs 5 sales. P(the last sale is at the 11th house)?", C(10, 6) * .4**5 * .6**6,
        [C(11, 5) * .4**5 * .6**6, .4**5 * .6**6, C(10, 5) * .4**6 * .6**5, 0.4], "x = 6: ¹⁰C₆ 0.4⁵ 0.6⁶ = 210 × 0.01024 × 0.046656 = 0.1003.")
    add(f"{S}-5", "11-5i", "Items are defective with p = 0.1; inspection stops at the 5th defective. Expected number of GOOD items inspected?", 45, [50, 5, 4.5, 11.67],
        "E(X) = rq/p = 5 × 0.9/0.1 = 45 good items (so 50 items in total on average).")
    add(f"{S}-6", "11-6f", "A fair die is rolled 10 times. P(2 ones, 3 twos, 1 three, 2 fours, 1 five, 1 six)?", math.factorial(10) / (2 * 6 * 2) / 6**10,
        [(1 / 6)**10, math.factorial(10) / 6**10, 10 / 6**10], "10!/(2!3!1!2!1!1!) × (1/6)¹⁰ = 151200/60466176 = 0.0025.")
    add(f"{S}-6", "11-6g", "In a multinomial with n trials, the counts x₁, …, x_k must satisfy:", "Σ xᵢ = n", ["Σ xᵢ = 1", "all xᵢ equal", "Σ xᵢ < n"], "Every trial lands in exactly one category.")
    add(f"{S}-6", "11-6h", "Two fair dice are rolled; X = first, Y = second. What is f(x, y)?", "1/36 for every pair", ["1/6 for every pair", "1/12", "x·y/36"], "36 equally likely pairs.")
    add(f"{S}-6", "11-6i", "A ball is drawn from an urn with balls 1–4 and a die is rolled. Each cell of the joint table is:", "1/24", ["1/10", "1/4", "1/6"], "Independent: 1/4 × 1/6 = 1/24.")
    add(f"{S}-6", "11-6j", "The joint distribution of two or more independent multinomials is called:", "a product-multinomial", ["a bivariate binomial", "a hypergeometric", "a marginal count"], "Lecture 6 note on partitioning cells.")

    add(f"{S}-7", "11-7h", "f(x, y) = 1/3 on {(1,1), (1,2), (2,2)}. Are X and Y independent?", "No – f(2, 1) = 0 but f_X(2) f_Y(1) = 1/9",
        ["Yes – every cell is 1/3", "Yes – Cov = 0", "Cannot tell without E(X)"], "Independence needs f(x, y) = f_X(x) f_Y(y) in EVERY cell, including cells outside the support.")
    S = "DA1013"
    add(f"{S}-3", "13-3e", "X ~ U(2, 6). Find F(5).", 0.75, [0.25, 0.8333, 0.5], "F(x) = (x − 2)/4 → (5 − 2)/4 = 0.75.")
    add(f"{S}-3", "13-3f", "X ~ U(40, 60). Find Var(X).", 400 / 12, [10, 20, 100 / 12], "(b − a)²/12 = 20²/12 = 33.3333.")
    add(f"{S}-3", "13-3g", "What is the median of U(a, b)?", "(a + b)/2", ["(b − a)/2", "(b − a)²/12", "b/2"], "The flat pdf is symmetric, so the median equals the mean.")
    add(f"{S}-3", "13-3h", "For U(a, b), E(X²) equals:", "(a² + ab + b²)/3", ["(a + b)²/4", "(b − a)²/12", "(a² + b²)/2"], "∫ x²/(b − a) dx = (b³ − a³)/(3(b − a)) = (a² + ab + b²)/3.")
    s24 = math.sqrt(24)
    add(f"{S}-5", "13-5f", "150 tickets are sold for 125 seats; each holder turns up with p = 0.8. Approximate P(more than 125 turn up).", 1 - Phi(5.5 / s24),
        [1 - Phi(5 / s24), Phi(5.5 / s24), 1 - Phi(4.5 / s24)], f"N(120, 24): P(Y > 125.5) → z = 5.5/{s24:.3f} = 1.12 → {f4(1-Phi(5.5/s24))}.")
    add(f"{S}-5", "13-5g", "n = 50, p = 0.02. Why is the normal approximation poor, and what is better?", "np = 1 < 5 so the binomial is skewed; use Po(1)",
        ["n is too large; use the exact binomial only", "p is too large; use N(np, np)", "the continuity correction cannot be used"], "Rule np ≥ 5 fails; Po(np) suits large n, small p (P(0) ≈ e⁻¹ = 0.3679, exact 0.3642).")
    s91 = math.sqrt(91)
    add(f"{S}-5", "13-5h", "Ryegrass 35% of seeds; 400 seeds. Approximate P(fewer than 120).", Phi((119.5 - 140) / s91), [Phi((120 - 140) / s91), Phi((120.5 - 140) / s91), 0.35],
        f"N(140, 91): P(Y < 119.5), z = −2.15 → {f4(Phi((119.5-140)/s91))}.")
    add(f"{S}-6", "13-6e", "X ~ Po(25). Estimate P(X = 25) with the normal approximation.", Phi(0.1) - Phi(-0.1), [0, Phi(0.1), 1 - Phi(0.2)],
        "P(24.5 < Y < 25.5) = Φ(0.1) − Φ(−0.1) = 0.0796 (exact 0.0795) – not 0.")
    add(f"{S}-6", "13-6f", "Radioactive counts ~ Po(25). With the normal approximation and continuity correction, P(23 ≤ X ≤ 27) ≈", Phi(.5) - Phi(-.5), [Phi(.4) - Phi(-.4), Phi(.5), 0.5],
        "N(25, 25): P(22.5 < Y < 27.5) = Φ(0.5) − Φ(−0.5) = 0.3830 (exact 0.3827).")
    add(f"{S}-6", "13-6g", "For the normal approximation to Po(λ), the standard deviation used is:", "√λ", ["λ", "λ²", "1/λ"], "Variance = λ, so σ = √λ (e.g. Po(36) → σ = 6).")
    add(f"{S}-6", "13-6h", "Help-desk calls ~ Po(36). P(30 ≤ X ≤ 40) by the normal approximation?", Phi(.75) - Phi(-6.5 / 6), [Phi(4 / 6) - Phi(-1), Phi(.75), 0.5],
        "P(29.5 < Y < 40.5) = Φ(0.75) − Φ(−1.08) = 0.7734 − 0.1401 = 0.6333.")
    sd = math.sqrt(35 / 12 / 35)
    add(f"{S}-7", "13-7h", "A fair die is rolled 35 times. By the CLT, P(mean score > 3.8)?", 1 - Phi(0.3 / sd), [1 - Phi(0.3), Phi(0.3 / sd), 0.38],
        f"μ = 3.5, σ² = 35/12 → SE = √(1/12) = {sd:.4f}; z = 1.04 → {f4(1-Phi(0.3/sd))}.")
    add(f"{S}-7", "13-7i", "Battery life is right-skewed, mean 40 h, SD 12 h, n = 36. P(X̄ < 37)?", Phi(-1.5), [Phi(-0.25), 0.5, Phi(-1)],
        "CLT: SE = 12/6 = 2; z = −1.5 → 0.0668.")

    S = "DA1002"
    add(f"{S}-1", "02-1g", "One student's measured height is an example of:", "an observation", ["a parameter", "a population", "a statistic"], "An observation is one value of the variable for one element.")
    add(f"{S}-1", "02-1h", "The full set of 50 heights collected is called:", "the data", ["the population", "the parameter", "the variable"], "Data = the set of observations.")
    add(f"{S}-1", "02-1i", "Comparing a new drug with a standard drug for lowering blood pressure is a real-world use of statistics in:", "medicine", ["agriculture", "marketing", "computer science"], "Lecture examples: paddy yield (agriculture), drug trials (medicine), demand (marketing), algorithm efficiency (computer science).")
    add(f"{S}-1", "02-1j", "A table or equation linking each outcome with its probability is a:", "probability distribution", ["sample space", "census", "parameter"], "It describes the behavioural pattern of data.")

    S = "DA1004"
    add(f"{S}-2", "04-2f", "An advantage of a FLAT structure is:", "faster communication and decisions", ["more promotion levels", "closer supervision", "narrow spans of control"], "Fewer levels → messages travel quickly; wide spans give autonomy.")
    add(f"{S}-2", "04-2g", "The process of establishing working relationships among employees to achieve goals is:", "organising", ["planning", "controlling", "leading"], "Lesson 2 definition.")
    add(f"{S}-2", "04-2h", "An advantage of a functional structure is:", "efficient use of specialised resources", ["fast customer response", "no coordination problems", "positive competition between divisions"], "Specialists grouped together; supervision is easy.")
    add(f"{S}-3", "04-3h", "The leader who inspires followers to exceed expectations and drives change is:", "transformational", ["transactional", "laissez-faire", "autocratic"], "Transformational = change and empowerment.")
    add(f"{S}-3", "04-3i", "The behavioural approach assumes leaders:", "can be trained", ["are born", "are elected", "must be charismatic"], "Goal: develop leaders.")
    add(f"{S}-3", "04-3j", "'Doing the right thing' describes:", "leadership (effectiveness)", ["management (efficiency)", "controlling", "planning"], "Bennis and Drucker.")
    add(f"{S}-4", "04-4f", "Monitoring employees while they work is:", "concurrent control", ["feedforward control", "feedback control", "planning"], "During the activity.")
    add(f"{S}-4", "04-4g", "Customer retention is a measure in which BSC perspective?", "Customer", ["Financial", "Internal process", "Learning and growth"], "Customer measures: satisfaction, loyalty, retention, market share, complaints.")
    add(f"{S}-4", "04-4h", "Training hours and turnover rate belong to which BSC perspective?", "Learning and growth", ["Customer", "Financial", "Internal process"], "Learning and growth measures people and systems: training, turnover, suggestions, motivation.")
    add(f"{S}-5", "04-5h", "The process of identifying and selecting a course of action to solve a problem is:", "decision making", ["motivation", "controlling", "organising"], "Lesson 5 definition.")
    add(f"{S}-5", "04-5i", "In equity theory, which is an INPUT?", "effort and skill", ["salary", "recognition", "job security"], "Inputs: experience, effort, loyalty, skill; outcomes: pay, recognition, security.")

    S = "DA1005"
    add(f"{S}-1", "05-1g", "=$A$1 is copied from B1 to C5. It becomes:", "=$A$1", ["=B5", "=$A$5", "=A$1"], "Absolute references never change when copied.")
    add(f"{S}-1", "05-1h", "With A$1, what stays fixed when the formula is copied?", "the row 1", ["the column A", "both", "neither"], "$ before the row number fixes the row.")
    add(f"{S}-2", "05-2g", "Marks in E2: <30 D, 30–49 C, 50–74 B, ≥75 A. Which nested IF is correct?", '=IF(E2>=75,"A",IF(E2>=50,"B",IF(E2>=30,"C","D")))',
        ['=IF(E2>=30,"C",IF(E2>=50,"B",IF(E2>=75,"A","D")))', '=IF(E2>75,"A",IF(E2>50,"B","C"))', '=IF(E2<30,"D","A")'], "Test from the top grade down so each condition is checked in order.")
    add(f"{S}-2", "05-2h", "=SUMIF(B2:B12,\">80\") with no third argument sums:", "the values in B2:B12 that are above 80", ["the count of values above 80", "nothing – it gives an error", "all values in B2:B12"], "If sum_range is omitted, the tested range is summed.")
    add(f"{S}-4", "05-4g", "=ROUND(1234.5678,2) returns:", 1234.57, [1234.56, 1200, 1234.6], "Two decimal places, normal rounding.", d=2)
    add(f"{S}-4", "05-4h", "=ROUNDUP(-2.3,0) returns:", -3, [-2, 2, 3], "ROUNDUP moves AWAY from zero.")
    add(f"{S}-5", "05-5g", "=WEEKDAY(DATE(2024,3,30)) returns 7. The date is a:", "Saturday", ["Sunday", "Friday", "Monday"], "Default numbering: Sunday = 1 … Saturday = 7.")
    add(f"{S}-5", "05-5h", "=DATE(2024,3,30)-DATE(2024,1,1) returns:", 89, [90, 88, 3], "Dates are serial numbers, so subtracting gives days (2024 is a leap year).")
    add(f"{S}-6", "05-6g", "#NAME? usually means:", "a misspelt function name or text without quotes", ["division by zero", "a deleted reference", "a column too narrow"], "#DIV/0! = divide by zero, #REF! = deleted reference, #### = narrow column.")
    add(f"{S}-6", "05-6h", "Best chart to show a trend over time:", "Line chart", ["Pie chart", "Scatter of two categories", "3D pie"], "Line charts show change over time.")
