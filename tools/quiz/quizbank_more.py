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

    # ---- more DA1004 questions (from the lecture notes) so daily papers repeat less ----
    L1 = [
        ("x01", "Managerial EFFICIENCY means:", "doing things right with minimum resources", ["doing the right things", "reaching the right goals", "inspiring followers"], "Efficient = doing things right; effective = doing the right things."),
        ("x02", "Managerial EFFECTIVENESS means:", "doing the right things – reaching the right goals", ["using minimum resources", "cutting costs", "following procedures"], "Effective = right goals; efficient = right use of resources."),
        ("x03", "Recruitment, job descriptions, training and liaison with trade unions belong to which business function?", "Human resources", ["Sales & marketing", "Finance & accounts", "Production"], "HR covers recruitment and retention, job descriptions, training, health and safety and union liaison."),
        ("x04", "Cash flow, preparing accounts and raising equity or loans belong to:", "Finance & accounts", ["Customer service", "Human resources", "Research & development"], "Finance monitors income and spending and raises finance."),
        ("x05", "New products, product testing and competitive advantage are the work of:", "Research & development", ["Customer service", "Administration", "Finance & accounts"], "R&D: new and improved products, testing, value added."),
        ("x06", "After-sales service, enquiries and complaints are handled by:", "Customer service", ["Production", "Finance & accounts", "Research & development"], "Customer service monitors distribution, after-sales, complaints and PR."),
        ("x07", "In SMART, 'How much? How many? How will I know it is done?' checks that a goal is:", "Measurable", ["Specific", "Attainable", "Timely"], "M = measurable."),
        ("x08", "Goals should be written as:", "outcomes (ends), not actions (means)", ["actions to take each day", "the mission statement", "job descriptions"], "Lecture: write goals as outcomes, and communicate them to everyone."),
        ("x09", "'Why the organisation exists now – what it does, for whom and how' is its:", "mission", ["vision", "goal", "strategy"], "Mission = present purpose; vision = long-term future."),
        ("x10", "'Where the organisation wants to be in the long-term future' is its:", "vision", ["mission", "SMART goal", "budget"], "Vision is aspirational and long term."),
        ("x11", "Strategy (Johnson & Scholes) is mainly about:", "long-term direction and scope, gaining advantage by configuring resources", ["daily operating procedures", "short-term cost cutting", "the organisation chart"], "Direction, scope, advantage, resources, environment, stakeholders."),
        ("x12", "'Which external factors affect its ability to compete?' is the strategy element:", "Environment", ["Scope", "Resources", "Stakeholders"], "The six elements: direction, scope/markets, advantage, resources, environment, stakeholders."),
        ("x13", "Interest rates, inflation and exchange rates are which PEST factor?", "Economic", ["Political", "Social", "Technological"], "Economic: growth, interest rates, inflation, exchange rates, taxes, unemployment."),
        ("x14", "Health consciousness and age distribution are which PEST factor?", "Social", ["Economic", "Political", "Technological"], "Social: income and age distribution, attitudes, fashion, health consciousness."),
        ("x15", "Speed of obsolescence and the rate of technology transfer are which PEST factor?", "Technological", ["Social", "Economic", "Political"], "Technological factors."),
        ("x16", "A competitor opening a store nearby is, in SWOT terms, a:", "Threat (external)", ["Weakness (internal)", "Strength (internal)", "Opportunity (internal)"], "Competitors and their actions are external threats."),
        ("x17", "In Porter's Five Forces, the threat of new entrants is HIGH when:", "entry barriers are low", ["there are few substitutes", "suppliers are many", "brand loyalty is strong"], "Low barriers (capital, brand, regulation, scale) let new firms in."),
        ("x18", "Buyers' bargaining power is high when buyers:", "are few and large, or can switch easily", ["have no alternatives", "are many and small", "face high switching costs"], "Few, large or mobile buyers can push prices down."),
        ("x19", "Which force sits at the centre of Porter's model?", "Rivalry among existing competitors", ["Threat of substitutes", "Power of suppliers", "Threat of new entrants"], "Rivalry is intensified by the other four forces."),
        ("x20", "Selling existing products to a new region or foreign market is:", "market development", ["market penetration", "product development", "diversification"], "Existing products → new markets."),
        ("x21", "Price cuts and promotions to raise market share with current products is:", "market penetration", ["market development", "diversification", "product development"], "Existing products, existing markets – the lowest-risk option."),
        ("x22", "A move into a supplier's business to secure supply is:", "vertical (related) diversification", ["unrelated diversification", "market penetration", "market development"], "Vertical: into the supplier's or the customer's business."),
        ("x23", "Diversification into completely unrelated products and markets is called:", "conglomerate (unrelated) diversification", ["concentric diversification", "vertical integration", "market penetration"], "No commonality – considerable risk."),
        ("x24", "The correct order of the four management functions is:", "Planning → Organising → Leading → Controlling", ["Organising → Planning → Controlling → Leading", "Leading → Planning → Organising → Controlling", "Planning → Controlling → Organising → Leading"], "P-O-L-C, supported by decision making and motivating."),
    ]
    L2 = [
        ("x01", "The formal system of task and reporting relationships is the:", "organisational structure", ["organisational culture", "strategy", "mission"], "Lesson 2 definition."),
        ("x02", "Tall vs flat is which kind of differentiation?", "vertical", ["horizontal", "divisional", "functional"], "Vertical = number of levels; horizontal = functional, divisional, matrix."),
        ("x03", "A FLAT structure typically has:", "few levels and wide spans of control", ["many levels and narrow spans", "two bosses per employee", "many promotion steps"], "Flat = few levels, wide spans."),
        ("x04", "A disadvantage of a FLAT structure is:", "managers can be overloaded and there are fewer promotion steps", ["slow decisions", "high management cost", "messages distorted through many levels"], "Flat: overload, less supervision, fewer promotions, role confusion."),
        ("x05", "An advantage of a TALL structure is:", "close supervision and many promotion opportunities", ["fast communication", "low management cost", "more autonomy"], "Tall: control, clear authority, promotion ladder."),
        ("x06", "Grouping by product, customer group or region is a:", "divisional structure", ["functional structure", "matrix structure", "flat structure"], "Divisional = by product, service, customer or region."),
        ("x07", "An advantage of a divisional structure is:", "fast response and focus on customer needs", ["no duplicated resources", "easy coordination between divisions", "one boss per function"], "Divisions are close to their customers."),
        ("x08", "A disadvantage of a matrix structure is:", "dual reporting causes conflict and confusion", ["experts cannot be shared", "it is inflexible", "it suits only simple work"], "Two bosses → conflict and more meetings."),
        ("x09", "Which structure is best for complex projects needing shared experts?", "matrix", ["functional", "tall", "divisional"], "Matrix shares specialists across projects."),
        ("x10", "Creating the structure and culture so the company runs efficiently and effectively is:", "organisational design", ["controlling", "strategic analysis", "recruitment"], "Design depends on each organisation's circumstances."),
    ]
    L3 = [
        ("x01", "Leadership as a PROCESS is:", "using non-coercive influence to direct a group towards a goal", ["holding a senior position", "punishing poor performance", "writing budgets"], "Process definition; as a property it is the traits attributed to successful influencers."),
        ("x02", "Which describes MANAGEMENT rather than leadership?", "plans and budgets, producing order and stability", ["sets a vision and inspires", "produces change", "imaginative ideas"], "Management: processes, systems, order; leadership: vision and change."),
        ("x03", "A problem with the trait approach is that:", "there are no universal traits that work in all situations", ["leaders can be trained too easily", "it ignores born qualities", "it is too democratic"], "Trait theory predicts who emerges better than who is effective."),
        ("x04", "Why is the behavioural approach called more 'democratic'?", "anyone can become a leader with the right training and environment", ["leaders are elected", "it needs innate qualities", "it ignores behaviour"], "Behaviourism: leaders are made, not born."),
        ("x05", "Subordinates help decide while the leader keeps final responsibility. This is:", "democratic leadership", ["autocratic leadership", "laissez-faire leadership", "transactional leadership"], "Communication flows up and down; authority is delegated."),
        ("x06", "Autocratic leadership is most suitable for:", "urgent decisions and emergencies", ["complex problems needing many ideas", "highly skilled creative teams", "building commitment slowly"], "Fast, top-down decisions; can lower morale."),
        ("x07", "The style that focuses on group process – light touch with high-functioning groups – is:", "facilitative", ["autocratic", "charismatic", "transactional"], "Facilitative leaders monitor group dynamics."),
        ("x08", "The style that teaches, supervises and improves followers' skills is:", "coaching", ["laissez-faire", "autocratic", "strategic"], "Coaching motivates, inspires and develops skills."),
        ("x09", "Which leader transforms followers' values and beliefs, not just attitudes?", "charismatic", ["transactional", "laissez-faire", "facilitative"], "Unlike a merely populist leader."),
        ("x10", "Which leadership style keeps the status quo?", "transactional", ["transformational", "visionary", "strategic"], "Transactional = exchange: rewards for meeting objectives."),
        ("x11", "On the Managerial Grid, high concern for people AND production is:", "team leader", ["country club", "middle-of-the-road", "authority-compliance"], "The ideal: teamwork and commitment."),
        ("x12", "On the Managerial Grid, pay in exchange for performance with pressure through rules is:", "authority-compliance", ["impoverished", "team leader", "country club"], "Low people, high task – used in crises."),
        ("x13", "Medium concern for both people and task is the:", "middle-of-the-road style", ["team leader style", "impoverished style", "country club style"], "Balances task and people; adequate performance."),
        ("x14", "The two axes of the Managerial Grid are:", "concern for people and concern for production", ["authority and responsibility", "efficiency and effectiveness", "planning and controlling"], "Blake & Mouton."),
    ]
    L4 = [
        ("x01", "Controlling means:", "making sure actual activities match planned activities", ["setting the mission", "choosing leaders", "grouping people into departments"], "Lesson 4 definition."),
        ("x02", "The correct order of the control process is:", "set standards → measure → compare → take action", ["measure → set standards → act → compare", "act → measure → compare → set standards", "compare → measure → set standards → act"], "Four steps."),
        ("x03", "Screening job applicants before hiring is:", "feedforward control", ["concurrent control", "feedback control", "strategic analysis"], "Feedforward prevents problems before they occur."),
        ("x04", "A final quality inspection of finished goods is:", "feedback control", ["feedforward control", "concurrent control", "planning"], "Feedback reviews results after the activity."),
        ("x05", "Which is a reason controlling matters?", "it detects deviations early, before they grow", ["it replaces planning", "it removes the need for standards", "it makes delegation impossible"], "Also: quality, less waste, accountability, better future plans."),
        ("x06", "How does controlling link to planning?", "planning sets the standards that controlling measures against", ["controlling happens before planning", "they are unrelated", "controlling sets the mission"], "It closes the loop of the management process."),
        ("x07", "On-time delivery, defect % and cycle time belong to which BSC perspective?", "Internal process", ["Customer", "Financial", "Learning and growth"], "Which processes must we excel at?"),
        ("x08", "Return on investment and profit per employee belong to which BSC perspective?", "Financial", ["Customer", "Internal process", "Learning and growth"], "How do we look to shareholders?"),
        ("x09", "The BSC question 'How should we appear to customers?' is the:", "Customer perspective", ["Financial perspective", "Internal process perspective", "Learning and growth perspective"], "Measures: satisfaction, loyalty, retention, market share."),
        ("x10", "The four BSC perspectives are arranged around:", "vision and strategy", ["the organisation chart", "the budget", "the mission statement only"], "Kaplan and Norton's scorecard links measures to strategy."),
    ]
    L5 = [
        ("x01", "Motivation is defined as:", "the set of forces that make people behave in certain ways", ["the pay system", "a leadership style", "a control process"], "Lesson 5 definition."),
        ("x02", "Paying workers per item produced ('piece rate') reflects:", "Taylor's view that people work for money", ["Maslow's hierarchy", "equity theory", "Herzberg's motivators"], "Taylor (1911), early assembly lines."),
        ("x03", "Which motivation theory is a PROCESS theory?", "equity theory", ["Maslow's hierarchy", "Herzberg's two-factor theory", "Taylor's scientific management"], "Process theories explain why and how; content theories explain what."),
        ("x04", "Reinforcement theory is about:", "how outcomes shape behaviour", ["what people need", "comparing fairness", "levels of needs"], "Rewards and consequences shape future behaviour."),
        ("x05", "Friends, acceptance and group membership are which Maslow level?", "Love and belonging", ["Esteem", "Safety", "Self-actualisation"], "Third level."),
        ("x06", "Challenging work, creativity and reaching full potential are which Maslow level?", "Self-actualisation", ["Esteem", "Love and belonging", "Physiological"], "Becoming 'all you can be'."),
        ("x07", "Status, recognition and self-confidence belong to which Maslow level?", "Esteem", ["Safety", "Self-actualisation", "Love and belonging"], "Lower esteem: respect from others; higher: confidence, mastery."),
        ("x08", "Physical and economic security is which Maslow level?", "Safety", ["Physiological", "Esteem", "Love and belonging"], "Second level."),
        ("x09", "Which is a Herzberg HYGIENE factor?", "job security", ["achievement", "recognition", "personal growth"], "Hygiene: policies, supervision, relations, pay, security, conditions."),
        ("x10", "When Herzberg's motivators are ABSENT, workers are:", "not dissatisfied, just not motivated", ["dissatisfied", "highly motivated", "self-actualised"], "Satisfaction and dissatisfaction have separate causes."),
        ("x11", "Herzberg's motivators map to which Maslow levels?", "esteem and self-actualisation", ["physiological and safety", "safety and belonging", "physiological only"], "Hygiene ≈ physiological, safety, belonging."),
        ("x12", "In equity theory, a worker who feels under-rewarded is likely to:", "reduce effort, ask for more or leave", ["work harder for free", "feel motivated", "ignore the comparison"], "Unequal outcome/input ratios → demotivation."),
        ("x13", "In equity theory, which is an OUTCOME?", "recognition and advancement", ["experience", "effort", "skill"], "Outcomes: salary, recognition, responsibility, advancement, security."),
        ("x14", "The motivation framework starts with:", "a need (deficiency)", ["choosing a behaviour", "evaluating satisfaction", "a reward"], "Need → search → choose → evaluate → decide future needs."),
    ]
    for sec, items in ((1, L1), (2, L2), (3, L3), (4, L4), (5, L5)):
        for g, q, a, w, e in items:
            add(f"{S}-{sec}", f"04-{sec}{g}", q, a, w, e)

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
