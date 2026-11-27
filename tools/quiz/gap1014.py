"""DA1014 gap fillers: extra MCQs added to the bank, a new Q3 style and a new Q4 style."""
import math, random
from fractions import Fraction as Fr
from common import *
import da1014 as D

AA, NA = D.AA, D.NA
D.MCQ.extend([
 (2, "Which type of listening focuses on the speaker's feelings and reflects them back (e.g., 'You sound frustrated about the deadline')?", ["Reflective listening", "Critical listening", "Passive listening", "Selective listening", "Ethical listening"], 0, "Reflective listening mirrors the speaker's emotions back to show understanding.", False),
 (2, "Which type of listening analyses and evaluates the message, for example checking whether a sales claim is supported by data?", ["Critical listening", "Reflective listening", "Empathic listening", "Appreciative listening", "Passive listening"], 0, "Critical listening = judge the logic and evidence.", False),
 (2, "A listener mainly interested in what the speaker wants them to DO next is a(n):", ["Action-oriented listener", "People-oriented listener", "Content-oriented listener", "Time-oriented listener", "Reflective listener"], 0, "Action-oriented listeners want the 'so what do I do?'", False),
 (2, "A listener who carefully evaluates facts and details before accepting a message is a:", ["Content-oriented listener", "People-oriented listener", "Time-oriented listener", "Action-oriented listener", "Passive listener"], 0, "Content-oriented listeners focus on the information itself.", False),
 (2, "Which of the following is NOT a form of non-verbal communication?", ["The words written in an email", "Facial expressions", "Eye contact", "Posture and gestures", "Personal space"], 0, "Written words are verbal (language). The others are non-verbal cues.", False),
 (2, "In an online presentation, which action best uses non-verbal communication to build trust?", ["Looking into the camera and keeping an open, upright posture", "Reading slides with your eyes down", "Turning the camera off", "Speaking in a flat monotone", "Crossing your arms throughout"], 0, "Eye contact (camera) and open posture signal confidence and honesty.", False),
 (3, "In Tim Harford's 'The Data Detective', the rule 'avoid premature enumeration' means:", ["Understand what is being counted (the definitions) before trusting the numbers", "Never count anything", "Always count as quickly as possible", "Only use large datasets", "Avoid using numbers in reports"], 0, "Ask 'what exactly does this statistic measure?' before analysing it.", False),
 (3, "The Data Detective rule 'Ask who is missing' warns that:", ["The data may leave out some groups, biasing the conclusions", "Some analysts are absent from meetings", "Missing values should always be deleted", "Only experts should be asked", "Surveys are always complete"], 0, "If whole groups are absent from the data, results can mislead.", False),
 (3, "'Remember that misinformation can be beautiful' (The Data Detective) means:", ["Attractive charts can still be wrong or misleading", "Ugly charts are always wrong", "Beautiful charts are always correct", "Only use black-and-white charts", "Avoid visualisations"], 0, "Good design does not guarantee true data.", False),
 (3, "Which is one of Tim Harford's ten rules in 'The Data Detective'?", ["Don't take official statistics for granted", "Always trust algorithms", "Ignore your feelings", "Never look at the back story", "Avoid context"], 0, "The ten rules include: search your feelings, ponder personal experience, avoid premature enumeration, step back for context, get the back story, ask who is missing, demand transparency from algorithms, don't take official statistics for granted, misinformation can be beautiful, keep an open mind.", False),
 (4, "'90% of companies in your industry already use this tool.' Which persuasion tool is this?", ["Social proof", "Scarcity", "Reciprocity", "Authority", "Commitment"], 0, "Social proof = people follow what others do.", False),
 (4, "'Only three training places are left this month.' Which persuasion tool is this?", ["Scarcity", "Social proof", "Reciprocity", "Liking", "Logos"], 0, "Scarcity = limited availability makes things more wanted.", False),
 (4, "A consultant gives a free data audit, then later asks the client to sign a contract. Which persuasion tool is this?", ["Reciprocity", "Scarcity", "Authority", "Social proof", "Pathos"], 0, "Reciprocity = people feel they should return a favour.", False),
 (4, "On the Culture Map 'Evaluating' scale, cultures differ in:", ["How directly or indirectly negative feedback is given", "How meetings are scheduled", "Who makes the final decision", "How trust is built", "How long presentations last"], 0, "Evaluating = direct vs indirect negative feedback.", False),
 (4, "On the Culture Map 'Leading' scale, cultures range from:", ["Egalitarian to hierarchical", "Linear-time to flexible-time", "Task-based to relationship-based", "Low-context to high-context", "Confrontational to avoiding"], 0, "Leading = how much status and hierarchy matter.", False),
 (4, "On the Culture Map 'Deciding' scale, cultures range from:", ["Consensual to top-down", "Egalitarian to hierarchical", "Principles-first to applications-first", "Direct to indirect feedback", "Linear to flexible time"], 0, "Deciding = everyone agrees vs the boss decides.", False),
 (4, "A culture where deadlines are strict and meetings start exactly on time sits at which end of the 'Scheduling' scale?", ["Linear-time", "Flexible-time", "Hierarchical", "Consensual", "High-context"], 0, "Scheduling: linear-time (structured, on time) vs flexible-time (adaptable).", False),
 (5, "Which of the following is NOT a benefit of indexing data in an IR system?", ["It guarantees every document is relevant", "Improved search speed", "Efficient resource use", "Optimised query processing", "Supports ranking and relevance"], 0, "Indexing makes search fast and supports ranking; it cannot make every document relevant.", False),
 (5, "Mean Average Precision (MAP) is calculated by:", ["Averaging the Average Precision (AP) values over many queries", "Multiplying precision and recall", "Taking the highest precision value", "Dividing recall by precision", "Counting relevant documents only"], 0, "MAP = (AP₁ + AP₂ + … + AP<sub>Q</sub>)/Q.", False),
 (5, "In NDCG, a relevant document at rank 1 counts MORE than one at rank 5 because:", ["Gains are discounted by position (divided by log₂(rank + 1))", "Rank 5 documents are always irrelevant", "NDCG ignores position", "Documents at rank 1 are longer", "It is random"], 0, "NDCG rewards putting relevant results near the top.", False),
])

LISTEN_CASE = ("During a project review meeting: Amal keeps checking the clock and asks everyone to 'get to the point'; Bhagya watches how the speaker feels and asks if the team is coping; "
               "Chathura asks for the data source behind every number; Dinesh only wants to know what tasks he must do next.")
def q3_v5(r):
    a = dict(intro=LISTEN_CASE, parts=[dict(text="Identify the type of listener shown by each person (Amal, Bhagya, Chathura, Dinesh).", marks="2 × 4 = 8", lines=4, ans=
        know("Listener types: people-oriented (feelings), action-oriented (what to do), content-oriented (facts and details), time-oriented (efficiency).") +
        "<ul class='kn'><li>Amal: <b>time-oriented</b></li><li>Bhagya: <b>people-oriented</b></li><li>Chathura: <b>content-oriented</b></li><li>Dinesh: <b>action-oriented</b></li></ul>")])
    b = dict(intro="Listening is a key communication skill for data analysts.", parts=[dict(text="Explain active, reflective and critical listening, giving an example of each in a data analytics workplace.", marks="3 × 3 = 9", lines=9, ans=
        "<ul class='kn'><li><b>Active listening</b>: full attention, no interrupting, paraphrase to confirm. e.g., 'So you need the sales split by region, by Friday?'</li>"
        "<li><b>Reflective listening</b>: notice and reflect the speaker's feelings. e.g., 'You seem worried the dashboard numbers look wrong.'</li>"
        "<li><b>Critical listening</b>: analyse and evaluate the message and its evidence. e.g., checking whether a vendor's '30% faster' claim is backed by data.</li></ul>")])
    c = dict(intro="You will present your analysis to a client over a video call.", parts=[dict(text="Name three non-verbal cues and explain how you would use each to communicate effectively online.", marks="3 × 3 = 9", lines=8, ans=
        "<ul class='kn'><li><b>Eye contact</b>: look into the camera, not at notes, so the audience feels you are speaking to them.</li>"
        "<li><b>Posture and gestures</b>: sit upright, open hands, nod when listening, which shows confidence and attention.</li>"
        "<li><b>Facial expression and voice</b>: smile, vary tone and pace, which keeps people engaged and shows enthusiasm.</li>"
        "<li>(Also acceptable: personal space/framing in the camera, appearance, pauses.)</li></ul>")])
    return [("a)", a), ("b)", b), ("c)", c)]

def q3_v6(r):
    a = dict(intro="Your team will work with partners from several countries.", parts=[dict(text="Using Erin Meyer's Culture Map, explain FOUR of the eight scales, giving the two ends of each.", marks="4 × 4 = 16", lines=12, ans=
        idea("Any four of the eight scales, each with both ends and what it means:") + "<ul class='kn'>"
        "<li><b>Communicating</b>: low-context (explicit) ↔ high-context (implicit)</li><li><b>Evaluating</b>: direct negative feedback ↔ indirect negative feedback</li>"
        "<li><b>Persuading</b>: principles-first ↔ applications-first</li><li><b>Leading</b>: egalitarian ↔ hierarchical</li>"
        "<li><b>Deciding</b>: consensual ↔ top-down</li><li><b>Trusting</b>: task-based ↔ relationship-based</li>"
        "<li><b>Disagreeing</b>: confrontational ↔ avoids confrontation</li><li><b>Scheduling</b>: linear-time ↔ flexible-time</li></ul>")])
    b = dict(intro="A news article claims: 'Crime rose 50% this year!' based on official statistics.", parts=[dict(text="Using rules from Tim Harford's 'The Data Detective', explain how you would check this claim (any two rules).", marks="5 × 2 = 10", lines=7, ans=
        "<ul class='kn'><li><b>Avoid premature enumeration</b>: check what counts as 'crime' and whether the definition changed this year.</li>"
        "<li><b>Step back for context</b>: 50% of what? A rise from 2 to 3 cases is 50% but tiny; compare with long-term trends.</li>"
        "<li><b>Ask who is missing</b>: unreported crimes or areas not included may bias the figure.</li>"
        "<li><b>Don't take official statistics for granted</b>: check how they were collected and whether methods changed.</li>"
        "<li><b>Search your feelings</b>: notice if fear or anger makes you accept the headline too quickly.</li></ul>")])
    return [("a)", a), ("b)", b)]

def ap_of(rel):
    pos = [i + 1 for i, x in enumerate(rel) if x]
    vals = [Fr(j + 1, p) for j, p in enumerate(pos)]
    return pos, vals, (sum(vals) / len(vals) if vals else Fr(0))

def q4_v5(r):
    lists = []
    for _ in range(2):
        while True:
            rel = [r.random() < 0.5 for _ in range(5)]
            if 1 <= sum(rel) <= 4: break
        lists.append(rel)
    show = lambda rel: ", ".join("R" if x else "N" for x in rel)
    lines_ = []; aps = []
    for qi, rel in enumerate(lists, 1):
        pos, vals, ap = ap_of(rel); aps.append(ap)
        lines_.append(f"Query {qi} ({show(rel)}): precision at relevant ranks " + ", ".join(f"rank {p}: {j+1}/{p}" for j, p in enumerate(pos)) +
                      f" → AP = ({' + '.join(fnum(float(v), 3) for v in vals)}) ÷ {len(vals)} = {fnum(float(ap), 4)}")
    mapv = sum(aps) / 2
    rel = lists[0]
    dcg = sum((1 if x else 0) / math.log2(i + 2) for i, x in enumerate(rel))
    ideal = sorted(rel, reverse=True); idcg = sum((1 if x else 0) / math.log2(i + 2) for i, x in enumerate(ideal))
    nd = dcg / idcg
    terms = " + ".join(f"{1 if x else 0}/log₂({i+2})" for i, x in enumerate(rel))
    a = dict(intro=f"An IR system returns 5 ranked documents for each of two queries (R = relevant, N = not relevant).<br>Query 1: {show(lists[0])}<br>Query 2: {show(lists[1])}", parts=[
        dict(text="Compute the Average Precision (AP) for each query and the Mean Average Precision (MAP).", marks="8", lines=7, ans=
             idea("AP = average of the precision values at the ranks where relevant documents appear (lecture method). MAP = average of the APs over all queries.") +
             steps(*lines_, f"MAP = ({fnum(float(aps[0]), 4)} + {fnum(float(aps[1]), 4)}) ÷ 2 = {fnum(float(mapv), 4)}") + box(f"MAP ≈ {fnum(float(mapv), 3)}")),
        dict(text="Using binary relevance (R = 1, N = 0), compute NDCG@5 for Query 1.", marks="9", lines=7, ans=
             know("DCG = Σ rel<sub>i</sub> / log₂(i + 1); IDCG = DCG of the best possible order (all R first); NDCG = DCG ÷ IDCG (between 0 and 1).") +
             steps(f"DCG = {terms} = {fnum(dcg, 4)}", f"Ideal order: {show(ideal)} → IDCG = {fnum(idcg, 4)}", f"NDCG = {fnum(dcg, 4)} ÷ {fnum(idcg, 4)} = {fnum(nd, 4)}") +
             box(f"NDCG@5 ≈ {fnum(nd, 3)}"))])
    b = dict(intro="Indexing is central to IR systems.", parts=[dict(text="Explain THREE reasons why indexing data is important in IR.", marks="3 × 3 = 9", lines=7, ans=
        idea("Any three of the six lecture points:") + "<ul class='kn'>"
        "<li><b>Improved search speed</b>: no need to scan every document; the index points straight to matches.</li>"
        "<li><b>Efficient resource use</b>: less computation, so very large collections can be handled.</li>"
        "<li><b>Optimised query processing</b>: Boolean and phrase queries run quickly using the index.</li>"
        "<li><b>Ranking and relevance</b>: storing term and document frequency allows scores like TF-IDF.</li>"
        "<li><b>Advanced features</b>: metadata, positions and synonyms allow fuzzy and context-aware search.</li>"
        "<li><b>Scalability</b>: inverted indexes let systems grow to web scale.</li></ul>")])
    return [("a)", a), ("b)", b)]
