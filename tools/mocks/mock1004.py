"""DA1004 Principles of Management – 5 mock papers in the 2024 paper's format:
Part One 10 MCQs (20) · Part Two structure (6) + compare two styles (16) · Part Three explain (20) · Part Four case study (38).
Model answers follow the lecture notes (Lessons 1–5 and the leadership readings)."""
import random
from common import *

CODE, TITLE = "DA1004", "Principles of Management"
BASE = ROOT / "1st year/Semester 1/Part 2/DA1004 - Principles of Management/09 Exam Practice"
QDIR, ADIR = BASE / "Questions/2 Mock Papers", BASE / "Answers/2 Mock Papers"


def ul(*items):
    return "<ul style='margin:2px 0 2px 16px;padding:0'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def tbl(head, rows):
    return ("<table class='t'><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" +
            "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


STRUCT = {
    "Flat": ("few levels, wide span of control",
             ["fast communication and decision making (few levels to pass through)", "lower management (salary) costs", "more autonomy, empowerment and job satisfaction for staff"],
             ["managers have many subordinates and can be overloaded", "less close supervision and control", "fewer promotion steps, which can demotivate; possible role confusion"]),
    "Matrix": ("functional and project/product reporting lines at the same time (two bosses)",
               ["flexible – teams form and re-form around projects", "experts are shared across projects (efficient use of specialists)", "good for complex projects needing several functions"],
               ["dual reporting (two bosses) causes conflict and confusion", "more meetings and slower agreement", "power struggles between functional and project managers"]),
    "Functional": ("staff grouped by activity, e.g. HR, sales, finance",
                   ["efficient use of specialist resources and skills", "easy supervision – managers are experts in the same field", "clear career paths within each specialism"],
                   ["slow decisions when several functions are involved", "hard coordination across functions (silo thinking)", "staff may put their function before company goals"]),
    "Divisional": ("grouped by product, service, customer group or region",
                   ["fast response to local or customer needs", "coordination across functions inside each division", "healthy competition between divisions; clear accountability for results"],
                   ["duplicated resources (each division has its own HR, finance …)", "poor coordination between divisions", "divisional interests may come before company goals"]),
    "Tall": ("many levels, narrow span of control",
             ["close supervision and control", "clear lines of authority and specialised roles", "many promotion opportunities, which motivate staff"],
             ["slow decisions and communication; messages can be distorted", "high management cost", "less autonomy and flexibility; bureaucracy"]),
}

COMPARE = {
    ("Transactional", "Transformational"): (
        ["both are leadership styles that give direction and aim at the organisation's goals", "both use rewards/recognition to motivate in some form", "in both, the leader keeps final responsibility"],
        [("Aim", "keeps the status quo; gets the agreed work done", "drives change; moves people beyond what they thought possible"),
         ("Motivation", "exchange: clear expectations → rewards (or penalties) for meeting objectives", "inspiration, high expectations and a shared vision"),
         ("Focus", "short-term targets, tasks, procedures", "long-term vision, people's growth and commitment"),
         ("Followers", "comply to get the reward", "committed, satisfied and empowered"),
         ("Best for", "stable, routine work with clear targets (e.g. sales quotas)", "times of change, innovation, turnaround")]),
    ("Laissez-faire", "Democratic"): (
        ["both give subordinates a voice and freedom", "both can work well with skilled, experienced staff", "both delegate authority to some degree"],
        [("Leader's role", "hands authority to staff with little or no interference", "involves staff in decisions but keeps final responsibility"),
         ("Decision making", "group decides alone; leader is passive", "participative; leader guides and decides"),
         ("Communication", "little from the leader", "flows up and down"),
         ("Effectiveness", "found to be the least satisfying and least effective style", "among the most preferred; raises commitment and creativity"),
         ("Risk", "lack of direction, missed deadlines, role confusion", "slower decisions; needs time for consultation")]),
    ("Autocratic", "Laissez-faire"): (
        ["both are among the three classic styles in the lecture", "both describe how much authority the leader keeps", "each can work in a narrow set of situations"],
        [("Authority", "leader holds all authority (boss-centred)", "authority handed to employees"),
         ("Decisions", "made alone and expected to be carried out quickly", "made by the group with little leader input"),
         ("Control", "many rules, procedures, close supervision", "little or no interference or supervision"),
         ("Concern", "high for task, low for people", "low for both task and people"),
         ("Suits", "crises, emergencies, inexperienced staff", "highly skilled, self-motivated experts; otherwise least effective")]),
}

CASES = [
    dict(name="Green Leaf Tea Café", text=(
        "‘Green Leaf Tea Café’ is a small café in Kandy run by Ruwan. It serves high-quality Ceylon tea and home-made cakes, and its staff are "
        "well trained and friendly. It is located next to a busy bus stand, but the café has only eight tables and no parking, and Ruwan does "
        "all the accounts himself. Tourist numbers to Kandy are rising, and many visitors ask whether they can buy packets of the café’s tea to "
        "take home. Recently two international coffee chains have opened outlets on the same street, offering free Wi-Fi and lower prices, and "
        "customers can easily walk to them. Tea suppliers in the area are many, but milk prices have risen sharply after a new import tax. Ruwan "
        "wants to grow the business but has limited capital."),
        a=("Identify the Strengths, Weaknesses, Opportunities and Threats faced by Green Leaf Tea Café. (State at least three points for each.)", 12,
           tbl(["Strengths (internal)", "Weaknesses (internal)", "Opportunities (external)", "Threats (external)"],
               [["high-quality Ceylon tea and home-made cakes", "only eight tables – small capacity", "rising tourist numbers in Kandy", "two international coffee chains on the same street"],
                ["well-trained, friendly staff", "no parking", "tourists want packets of tea to take home (new product)", "competitors offer free Wi-Fi and lower prices"],
                ["location next to a busy bus stand", "owner does all accounts himself (overloaded); limited capital", "many local tea suppliers – easy supply", "milk price rise after the new import tax"]])),
        b=("Use Porter’s Five Forces to analyse the competition faced by Green Leaf Tea Café.", 16,
           ul("<b>Rivalry among existing competitors – high:</b> two international chains on the same street with lower prices and Wi-Fi.",
              "<b>Threat of new entrants – high:</b> a café needs little capital and no licence barrier; rising tourism attracts newcomers.",
              "<b>Bargaining power of buyers – high:</b> customers can easily walk to rivals (low switching cost) and are price-sensitive.",
              "<b>Bargaining power of suppliers – low for tea</b> (many local suppliers) but <b>higher for milk</b> (price set by the market/tax).",
              "<b>Threat of substitutes – medium/high:</b> coffee, fruit juice, bottled drinks, take-away tea from shops.",
              "Conclusion: the industry is very competitive, so Green Leaf must differentiate on quality and experience rather than price.")),
        c=("Recommend ONE strategy from Ansoff’s matrix for Ruwan and justify your answer.", 10,
           "<p><b>Product development</b> (new product, existing market): sell packets of the café’s own tea and cakes to existing customers and tourists who already visit.</p>"
           + ul("customers are already asking for it – demand is proven", "uses existing strengths (quality tea, brand, suppliers) with little capital – suits limited funds",
                "differentiates from the coffee chains, which cannot offer ‘authentic’ Kandy tea", "lower risk than diversification; more growth than penetration, which would mean a price war with richer chains")
           + "<p>(Other strategies can earn marks if well justified with case facts.)</p>")),
    dict(name="Lanka Fit Gym", text=(
        "‘Lanka Fit Gym’ in Nugegoda has modern equipment and qualified trainers, and offers memberships only to adults. Its owner, Dilini, notices that "
        "people are becoming more health-conscious and that the government has announced tax relief on sports equipment imports. Interest rates "
        "have fallen, making loans cheaper, but inflation means members complain about the monthly fee. Many young people now follow free fitness "
        "videos on their phones, and fitness-tracking apps are popular. Dilini is thinking about how to grow: she could attract more members in "
        "Nugegoda, open a branch in Kurunegala, start online classes, or open a healthy-food café."),
        a=("Carry out a PEST analysis of the external environment of Lanka Fit Gym, using points from the case.", 12,
           tbl(["Factor", "Points from the case"],
               [["Political", "government tax relief on sports-equipment imports (cheaper equipment); health policies promoting exercise"],
                ["Economic", "falling interest rates – cheaper loans for expansion; inflation – members find fees expensive, lower disposable income"],
                ["Social", "people becoming more health-conscious (opportunity); young people prefer free videos at home"],
                ["Technological", "free fitness videos on phones (substitute); fitness-tracking apps – chance to offer online classes/app tracking"]])),
        b=("Explain the four options available to Dilini based on Ansoff’s matrix, with reference to the case.", 16,
           tbl(["Strategy", "Meaning", "Option for Lanka Fit Gym"],
               [["Market penetration (existing product, existing market)", "sell more of the current service to the current market – lowest risk", "attract more adult members in Nugegoda through promotions, referral discounts, family packages"],
                ["Market development (existing product, new market)", "take the current service to new customers or places", "open a branch in Kurunegala, or offer memberships to teenagers/students"],
                ["Product development (new product, existing market)", "new products for existing customers", "start online/live-streamed classes or an app-based tracking plan for current members"],
                ["Diversification (new product, new market)", "new products in new markets – highest risk", "open a healthy-food café for the general public"]])),
        c=("Which ONE strategy would you recommend? Justify your answer.", 10,
           "<p><b>Product development – online classes</b> for current members (and their families).</p>"
           + ul("responds to the main threat: free fitness videos and apps", "builds on strengths: qualified trainers and existing members",
                "low cost – no new building; cheaper loans can fund cameras/software", "keeps members who find travel or fees hard during inflation (can offer cheaper online plans)",
                "less risky than a new branch or a café (diversification)")
           + "<p>(Market penetration is also acceptable if justified, e.g. growing health-consciousness in Nugegoda.)</p>")),
    dict(name="Ceylon Threads (Pvt) Ltd", text=(
        "‘Ceylon Threads’ is a garment factory in Katunayake with 400 machine operators. It has long-term contracts with two European buyers and is "
        "known for on-time delivery. However, staff turnover is high: operators say their pay barely covers food and boarding, the canteen is crowded "
        "and the factory has had several minor accidents. The managing director only looks at monthly profit figures when judging performance. "
        "Recently, defect rates have risen and one buyer complained about late shipments. A new manager, Kasun, has been asked to design a better "
        "performance-measurement system and to improve staff motivation."),
        a=("Identify the Strengths, Weaknesses, Opportunities and Threats of Ceylon Threads. (At least three points for each.)", 12,
           tbl(["Strengths", "Weaknesses", "Opportunities", "Threats"],
               [["long-term contracts with two European buyers", "high staff turnover", "European demand for garments (contracts can grow)", "buyer complaints – risk of losing a contract"],
                ["reputation for on-time delivery", "low pay; crowded canteen; accidents (poor working conditions)", "new manager can introduce better systems", "dependence on only two buyers"],
                ["large, experienced workforce (400 operators)", "rising defect rates; management looks only at profit", "training/technology to raise quality", "competition from other free-trade-zone factories for workers and buyers"]])),
        b=("Recommend how Kasun can use the Balanced Scorecard. Explain each of the four perspectives and suggest TWO measures for each, relevant to Ceylon Threads.", 16,
           "<p>The BSC adds non-financial, leading measures to the backward-looking profit figure the MD uses now.</p>"
           + tbl(["Perspective", "Question", "Measures for Ceylon Threads"],
                 [["Financial", "How do we look to shareholders?", "monthly profit margin; cost per garment / revenue per buyer"],
                  ["Customer", "How do buyers see us?", "% shipments delivered on time; number of buyer complaints / repeat orders"],
                  ["Internal process", "Which processes must we excel at?", "defect % per line; cycle time per order"],
                  ["Learning & growth", "How do we keep improving?", "staff turnover %; training hours per operator; accidents per month"]])),
        c=("Using Maslow’s hierarchy of needs, explain why operators are leaving and what Kasun should do.", 10,
           ul("Maslow: needs from bottom to top – physiological, safety, belonging, esteem, self-actualisation; a lower need must be largely met before the next motivates.",
              "<b>Physiological</b> not met: pay barely covers food and boarding → raise basic pay/meal allowance, improve canteen.",
              "<b>Safety</b> not met: accidents → safety training, machine guards, protective equipment.",
              "Only then will <b>belonging</b> (teams, events) and <b>esteem</b> (recognition, ‘best line’ awards, promotion to supervisor) motivate.",
              "Meeting lower needs should cut turnover and defects, improving the BSC measures above.")),
    ),
    dict(name="QuickBite", text=(
        "‘QuickBite’ is a food-delivery app operating in Colombo. It has a popular, easy-to-use app and partnerships with 300 restaurants. Restaurants "
        "can easily join other delivery apps, and two large competitors charge restaurants lower commissions. Delivery riders are in short supply and "
        "often switch to the app paying the highest rate. Customers compare prices across apps before ordering, and some prefer to phone restaurants "
        "directly or buy ready meals from supermarkets. Starting a new app requires heavy investment in technology and marketing. The operations "
        "manager, Nimal, makes all decisions himself, sets strict targets and punishes riders who are late, but shows little concern for their welfare."),
        a=("Use Porter’s Five Forces to analyse the industry QuickBite operates in.", 12,
           ul("<b>Rivalry – high:</b> two large competitors with lower commissions.",
              "<b>Threat of new entrants – low/medium:</b> heavy investment in technology and marketing is a barrier.",
              "<b>Bargaining power of buyers (customers and restaurants) – high:</b> customers compare prices; restaurants can easily join other apps.",
              "<b>Bargaining power of suppliers (riders) – high:</b> riders are scarce and switch to the best-paying app.",
              "<b>Threat of substitutes – medium:</b> phoning restaurants directly, supermarket ready meals, cooking at home.")),
        b=("Explain the four growth options available to QuickBite according to Ansoff’s matrix, using the case.", 16,
           tbl(["Strategy", "Option for QuickBite"],
               [["Market penetration – existing service, existing market (lowest risk)", "win more Colombo customers: loyalty points, lower delivery fees, more partner restaurants"],
                ["Market development – existing service, new market", "launch the same app in Kandy, Galle or Negombo; target offices/universities"],
                ["Product development – new service, existing market", "grocery/pharmacy delivery or a subscription plan for current users"],
                ["Diversification – new service, new market (highest risk)", "e.g. open its own ‘cloud kitchen’ brand or a ride-hailing service"]])),
        c=("Using the Managerial Grid, identify Nimal’s leadership style and recommend a better one.", 10,
           ul("Managerial Grid (Blake & Mouton): concern for <b>production</b> vs concern for <b>people</b>.",
              "Nimal: high concern for task (strict targets), low concern for people (punishes, ignores welfare), decides alone → <b>Authority-compliance</b> style.",
              "Problem: riders are scarce and leave for other apps – fear-based management increases turnover.",
              "Recommend <b>Team leader</b> (high task, high people): involve riders in setting routes/targets, reward on-time delivery, look after welfare, build commitment.")),
    ),
    dict(name="Island Books", text=(
        "‘Island Books’ is a family-owned bookshop in Galle with a loyal customer base and a wide range of Sinhala and English books. Its staff know "
        "their customers by name. However, the shop has no website, its stock system is manual, and prices are higher than online sellers. Schools "
        "in the area are expanding, and there is growing demand for exam-revision books and stationery. Meanwhile, more people read e-books, and an "
        "online store now delivers books island-wide within two days. Two long-serving assistants recently found out that a newly hired assistant, "
        "with less experience, is paid the same salary, and they have become less helpful to customers."),
        a=("Identify the Strengths, Weaknesses, Opportunities and Threats faced by Island Books. (At least three points for each.)", 12,
           tbl(["Strengths", "Weaknesses", "Opportunities", "Threats"],
               [["loyal customer base", "no website / no online sales", "schools in the area are expanding", "growing use of e-books"],
                ["wide range of Sinhala and English books", "manual stock system", "demand for exam-revision books and stationery", "online store with 2-day island-wide delivery"],
                ["staff know customers personally (service)", "prices higher than online sellers; staff morale falling", "could sell online / to schools in bulk", "price competition from online sellers"]])),
        b=("Explain the four options available based on Ansoff’s matrix, with reference to Island Books.", 16,
           tbl(["Strategy", "Option for Island Books"],
               [["Market penetration (existing products, existing market)", "loyalty card, discounts and events to sell more books to current Galle customers"],
                ["Market development (existing products, new market)", "sell online island-wide; supply books to schools in bulk"],
                ["Product development (new products, existing market)", "add exam-revision books, stationery, e-book vouchers for current customers"],
                ["Diversification (new products, new market)", "e.g. open a reading café or tuition rooms – highest risk"]])),
        c=("Use Equity theory to explain the behaviour of the two long-serving assistants and suggest what the owner should do.", 10,
           ul("Equity theory (a process theory): people compare their own outcomes ÷ inputs with someone else’s.",
              "Long-serving assistants’ inputs (experience, loyalty, skill) are higher, but outcomes (salary) are the same as the new assistant’s → ratio lower → they feel <b>under-rewarded</b>.",
              "To restore equity they reduce inputs (less helpful) – they may also ask for more pay or leave.",
              "Owner should restore fairness: pay or allowance for experience/seniority, recognition, extra responsibility (e.g. senior assistant), explain the pay structure openly.")),
    ),
]

PLAN = [  # (structure, compare pair, Part Three question, answer, case index)
    ("Flat", ("Transactional", "Transformational"),
     "Explain the importance of ‘Planning’ in management, and describe the characteristics of a well-defined (SMART) goal.",
     ul("Planning = defining goals, setting an overall strategy and developing plans that coordinate work; the most fundamental function.",
        "<b>Importance:</b> gives direction; reduces uncertainty; minimises waste and duplication; sets the standards used in controlling; coordinates departments; helps anticipate change.",
        "<b>SMART goals:</b> Specific (who, what, where, why) · Measurable (how much/how many) · Attainable (challenging but realistic) · Relevant (fits the mission) · Timely (realistic deadline).",
        "Also communicated to everyone and written as outcomes (ends), not actions; e.g. ‘increase online sales by 10% within 6 months’.")),
    ("Matrix", ("Laissez-faire", "Democratic"),
     "Explain Herzberg’s two-factor theory and how a manager could use it to motivate employees.",
     ul("Herzberg: factors causing satisfaction are separate from those causing dissatisfaction.",
        "<b>Hygiene factors</b> (company policy, supervision, relations, pay, job security, working conditions): absent → dissatisfaction; present → only ‘not dissatisfied’.",
        "<b>Motivators</b> (achievement, recognition, the work itself, responsibility, advancement, growth): present → motivation.",
        "Link to Maslow: hygiene ≈ physiological, safety, belonging; motivators ≈ esteem, self-actualisation.",
        "Use: first remove dissatisfaction (fair pay, safe conditions, good supervision), then motivate with recognition, responsibility, interesting work, promotion and training.")),
    ("Functional", None,
     "Explain the control process and the three types of control (feedforward, concurrent and feedback), giving an example of each.",
     ul("Controlling = making sure actual activities match planned activities.",
        "<b>Process:</b> (1) set standards → (2) measure actual performance → (3) compare with the standard → (4) take corrective action.",
        "<b>Feedforward (before):</b> prevents problems – inspecting raw materials, screening job applicants.",
        "<b>Concurrent (during):</b> corrects as work happens – supervisors monitoring staff, real-time quality checks.",
        "<b>Feedback (after):</b> reviews results – final inspection, customer satisfaction surveys, monthly reports.",
        "Importance: detects deviations early, ensures quality, uses resources efficiently, improves future planning.")),
    ("Divisional", ("Autocratic", "Laissez-faire"),
     "Explain the strategic management process and the role of strategic analysis tools in it.",
     ul("Strategy (Johnson & Scholes): long-term direction and scope of an organisation, gaining advantage by configuring resources to meet market needs and stakeholder expectations.",
        "<b>1. Formulation:</b> strategic analysis + choosing the strategy (direction, scope, advantage, resources, environment, stakeholders).",
        "<b>2. Implementation:</b> putting the strategy into action – structure, resources, people.",
        "<b>3. Evaluation:</b> checking that the strategy and its implementation meet objectives; correcting.",
        "Analysis tools: PEST (external macro factors), SWOT (internal S/W + external O/T), Porter’s Five Forces (industry competition), Ansoff (growth options).")),
    ("Tall", None,
     "Explain Maslow’s hierarchy of needs and show how a manager can apply it in the workplace.",
     ul("Motivation = the forces that make people behave in certain ways; Maslow is a content theory.",
        "Order (bottom → top): <b>physiological</b> (pay for food, rest) → <b>safety</b> (job security, safe conditions) → <b>belonging</b> (teams, friendly colleagues) → <b>esteem</b> (recognition, status, achievement) → <b>self-actualisation</b> (challenging work, creativity, growth).",
        "A lower need must be largely satisfied before the next one motivates; a satisfied need no longer motivates.",
        "Workplace use: fair wages and breaks; safety and contracts; team activities; awards and promotions; challenging projects, training and autonomy.")),
]

EXTRA_B = {  # mocks without a style pair get a theory comparison
    2: ("Compare and contrast the <b>Trait</b> and <b>Behavioural</b> theories of leadership.",
        "<p><b>Similarities:</b> both try to explain what makes an effective leader; both say there are identifiable things leaders must be able to do.</p>"
        + tbl(["Point", "Trait approach", "Behavioural approach"],
              [["Assumption", "leaders are born with inborn qualities", "leaders can be trained (made)"],
               ["Goal", "select leaders – spot ‘leadership potential’, then promote", "develop leaders – teach the right behaviours"],
               ["Focus", "who the leader is (personality, intelligence)", "what the leader does (task- and people-oriented behaviour)"],
               ["Openness", "only people with the traits can lead", "more ‘democratic’ – anyone can lead with training"],
               ["Problems", "no universal traits; predicts who emerges, not who is effective", "effective behaviours do not generalise across situations"]])),
    4: ("Compare and contrast <b>Leadership</b> and <b>Management</b>.",
        "<p><b>Similarities:</b> both direct people towards organisational goals; both involve influence and decision making; one person often does both.</p>"
        + tbl(["Point", "Leadership", "Management"],
              [["Core idea", "doing the right thing (effective)", "doing things right (efficient)"],
               ["Focus", "vision, people, inspiration", "plans, budgets, processes and systems"],
               ["Produces", "change and movement", "order, consistency and stability"],
               ["Source", "non-coercive influence; can come from anyone", "formal position and authority"],
               ["Activities", "sets direction, aligns and motivates people", "plans, organises, staffs, controls"]])),
}


def compare_ans(a, b):
    sim, diff = COMPARE[(a, b)]
    return "<p><b>Similarities:</b></p>" + ul(*sim) + "<p><b>Differences:</b></p>" + tbl(["Point", a, b], diff) + \
           "<p>Marks: similarities and differences, each explained; examples of when each style suits.</p>"


def paper(no):
    rng = random.Random(f"DA1004-mock-{no}")
    bank = load_bank(CODE)
    struct, pair, p3q, p3a, = PLAN[no - 1][:4]
    case = CASES[no - 1]
    adv, dis = STRUCT[struct][1], STRUCT[struct][2]
    if pair:
        bq, ba = f"Compare and contrast <b>{pair[0]}</b> and <b>{pair[1]}</b> styles of leadership.", compare_ans(*pair)
    else:
        bq, ba = EXTRA_B[no - 1]
    p1 = dict(title="PART ONE – Multiple choice", marks=20, intro="Circle the correct answer. Each question carries 2 marks.",
              parts=mcq_parts(bank, pick_bank(bank, no, 10, CODE), rng, 2))
    p2 = dict(title="PART TWO", marks=22, parts=[
        dict(label="a)", text=f"Write three (3) advantages and three (3) disadvantages of a <b>{struct}</b> organisational structure.", marks=6, lines=8,
             ans=f"<p>{struct} structure: {STRUCT[struct][0]}.</p><p><b>Advantages:</b></p>" + ul(*adv) + "<p><b>Disadvantages:</b></p>" + ul(*dis)),
        dict(label="b)", text=bq, marks=16, lines=18, ans=ba)])
    p3 = dict(title="PART THREE", marks=20, parts=[dict(label="a)", text=p3q, marks=20, lines=20, ans=p3a)])
    p4 = dict(title="PART FOUR", marks=38, intro=f"<div class='case'>{case['text']}</div>", parts=[
        dict(label=k + ")", text=case[k][0], marks=case[k][1], lines={"a": 14, "b": 18, "c": 12}[k], ans=case[k][2]) for k in "abc"])
    return dict(code=CODE, title=TITLE, no=no, style="2024-style: 4 parts, answer all", hours="Two (02) hours",
                instructions=["Answer ALL questions. Total 100 marks.", "There is only ONE answer for each multiple-choice question.",
                              "Refer to the case study for Part Four; use facts from the case in every answer."],
                questions=[p1, p2, p3, p4])


if __name__ == "__main__":
    for no in range(1, 6):
        print(build(paper(no), QDIR, ADIR))
