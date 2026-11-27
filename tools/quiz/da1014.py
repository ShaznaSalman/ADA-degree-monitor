"""DA1014 Information Retrieval and Communication Skills: MCQ bank, scenario banks, IR calculation generators."""
import random
from fractions import Fraction as Fr
from common import *

# (lecture, text, options, correct_index, explanation, keep_order)
NA = "None of the above"; AA = "All of the above"
MCQ = [
 # ---------------- Lecture 1: communication basics ----------------
 (1, "Which of the following is NOT generally regarded as a core communication skill?", ["Questioning and probing ideas or situations to ensure better understanding", "Motivating others to provide encouragement or reassurance", "Setting and managing expectations", "Showcasing language skills for self-promotion", "Actively listening to others during discussions"], 3, "The lecture's core skills include questioning, educating, fact-finding, setting expectations, persuading, motivating, coaching, negotiating, resolving conflict and summarising. Showing off language for self-promotion is not one of them.", False),
 (1, "The Shannon-Weaver model of communication includes which of the following fundamental components?", ["Sender, message, channel, noise, receiver, feedback", "Encoder, decoder, transmitter, receiver, password", "Source, channel, receiver, destination, reader", "Speaker, listener, message, context", "Author, publisher, medium, subscriber, response"], 0, "The model: a sender sends a message through a channel; noise can distort it; the receiver decodes it and gives feedback.", False),
 (1, "Understanding the Basic Communication Model helps to improve communication. What is a FALSE statement on this model?", ["It helps to identify potential barriers, such as noise, so they can be addressed proactively", "It assists in tailoring messages to the receiver's needs and understanding level", "It guides in choosing appropriate channels for a message", AA, NA], 4, "Statements 1–3 are all TRUE uses of the model, so there is no false statement: 'None of the above'.", True),
 (1, "Which of the following is best described as a potential barrier in the Basic Communication Model?", ["The sender encodes the message using familiar language", "The message is transmitted through a noise-free channel", "The receiver decodes the message accurately and responds with feedback", "The chosen communication channel contains external noise and distractions", "The sender receives immediate feedback from the receiver"], 3, "A barrier is anything that disrupts the message: noise and distractions in the channel.", False),
 (1, "In the Basic Communication Model, what is the correct order of the steps?", ["Encode → Transmit → Decode → Acknowledge → Feedback", "Transmit → Encode → Decode → Feedback → Acknowledge", "Decode → Encode → Transmit → Acknowledge → Feedback", "Encode → Decode → Transmit → Feedback → Acknowledge", "Acknowledge → Encode → Transmit → Decode → Feedback"], 0, "The sender encodes the idea, transmits it, the receiver decodes it, acknowledges receipt, then gives feedback.", False),
 (1, "In the Basic Communication Model, 'acknowledge' means that the receiver:", ["signals that the message was received, which is not necessarily agreement", "fully agrees with the message", "rejects the message", "forwards the message to others", "changes the message"], 0, "Acknowledging = 'I got it'. It does not mean 'I agree'.", False),
 (1, "In the context of communication, 'noise' refers to:", ["anything that interferes with or distorts the message", "only loud sounds in the environment", "the feedback from the receiver", "the medium used to send a message", "the encoding of a message"], 0, "Noise is not only sound: jargon, a wrong channel, bad timing or distance can all distort a message.", False),
 (1, "A manager sends the weekly progress report by email to all stakeholders. This is an example of:", ["Push communication", "Pull communication", "Interactive communication", "Synchronous communication", "Horizontal communication"], 0, "Push = information is SENT to specific people (email, memos, reports).", False),
 (1, "A project manager uploads non-essential training videos to a SharePoint folder for stakeholders to view on their own time if needed. This best represents:", ["Synchronous communication", "Pull communication", "Push communication", "Interactive communication", "Low-context communication"], 1, "Pull = information is placed somewhere and people fetch it themselves when they need it.", False),
 (1, "Which method is the most efficient way to ensure a common understanding among participants?", ["Interactive communication (e.g., meetings, video calls)", "Push communication (e.g., memos)", "Pull communication (e.g., intranet sites)", "Printed newsletters", "Annual reports"], 0, "Interactive communication is two-way and real-time, so misunderstandings are cleared immediately.", False),
 (1, "Which strategy would NOT effectively reduce the number of communication channels and improve communication flow in a large team?", ["Establish a clear communication hierarchy", "Limit communication to essential channels", "Use communication hubs or centralised platforms", "Provide extensive information to senior members while restricting communication with selected junior members", "Implement scheduled communication check-ins"], 3, "Cutting off junior members creates information gaps and unfairness; it does not improve flow.", False),
 (1, "Communication that flows up and down the organisation (between managers and staff) is called:", ["Vertical communication", "Horizontal communication", "External communication", "Unofficial communication", "Nonverbal communication"], 0, "Vertical = up and down the hierarchy. Horizontal = with peers.", False),
 (1, "Newsletters and annual reports are examples of:", ["Official communication", "Unofficial communication", "Interactive communication", "Horizontal communication", "Informal communication"], 0, "Official communication is formal and published by the organisation.", False),
 (1, "Which of the following is NOT a question asked when planning communications?", ["Who needs what information, and who is authorised to access it?", "When will they need the information?", "Where should the information be stored and in what format?", "How can the information be retrieved?", "Which font colour does the sender personally prefer?"], 4, "Planning asks who, what, when, where, which format and how to retrieve. Personal font preference is irrelevant.", False),
 (1, "Which of the following is an example of asynchronous communication?", ["Email", "Video call", "Phone call", "Face-to-face meeting", "Live chat during a meeting"], 0, "Asynchronous = people reply at different times (email, forums).", False),
 (1, "Which is an INCORRECT assumption about using asynchronous communication as the primary strategy for a global, cross-cultural team?", ["It helps with time zone issues", "Written messages force high-context communicators to be more explicit", "It provides a searchable written audit trail", "It is the best tool for replacing real-time, complex debates that need immediate consensus and non-verbal cues", "It is effective for distributing large amounts of routine information"], 3, "Complex debates needing instant consensus and body language need SYNCHRONOUS communication.", False),
 (1, "When managing a globally dispersed, cross-cultural team, which is an INCORRECT guideline?", ["Use low-context channels (like detailed email) for complex decisions to ensure clarity and traceability", "Always schedule important meetings at a time convenient for the team leader, regardless of other time zones", "Invest time in building personal relationships early", "Standardise the team's approach to feedback", "Be flexible about cultures that prioritise relationships"], 1, "Meetings should be fair to all time zones (e.g., rotate times), not only convenient for the leader.", False),
 # ---------------- Lecture 2: ethics, EQ, listening ----------------
 (2, "Which of the following is NOT considered a core component of emotional intelligence (EQ) in communication?", ["Self-awareness", "Empathy", "Social skills", "Rational thinking and logical analysis", "Self-regulation"], 3, "The 5 EQ components are self-awareness, self-regulation, motivation, empathy and social skills. Logic is not an EQ component.", False),
 (2, "A manager is skilled at reading the non-verbal cues of team members, understanding their moods and anticipating their reactions. What is the main EQ component?", ["Self-regulation", "Empathy", "Self-awareness", "Motivation", "Social skills"], 1, "Understanding OTHER people's feelings = empathy.", False),
 (2, "A team leader is very good at resolving conflicts, building consensus and inspiring a shared vision. What is the main EQ component?", ["Self-regulation", "Motivation", "Empathy", "Self-awareness", "Social skills"], 4, "Managing relationships (conflict, consensus, inspiring) = social skills.", False),
 (2, "After receiving harsh feedback in a meeting, an analyst stays calm and responds professionally instead of reacting angrily. This shows:", ["Self-regulation", "Empathy", "Social skills", "Motivation", "Self-awareness"], 0, "Controlling your own reactions = self-regulation.", False),
 (2, "Recognising your own emotions and how they could affect your analysis or judgement is called:", ["Self-awareness", "Empathy", "Social skills", "Self-regulation", "Persuasion"], 0, "Knowing your own feelings = self-awareness.", False),
 (2, "Choose the FALSE statement about ethical communication.", ["It involves being mindful of the impact of one's words on others", "It involves treating everyone with respect and avoiding stereotypes", "It involves respecting the privacy of others, even when it conflicts with legal obligations", "It involves using inclusive, non-discriminatory language", "It involves sharing accurate information and avoiding misinformation"], 2, "Privacy must be respected, but NOT above the law. Legal obligations come first.", False),
 (2, "A chart's y-axis is started at 95 instead of 0 to make a 2% change look huge. This is an example of:", ["Unethical communication (misleading the audience)", "Good data storytelling", "Push communication", "Active listening", "Low-context communication"], 0, "Ethical communication must not mislead. A truncated axis exaggerates the change.", False),
 (2, "Active listening mainly involves:", ["Giving full attention and paraphrasing to confirm understanding", "Preparing your reply while the other person talks", "Interrupting to save time", "Judging the speaker quickly", "Only listening to facts, not feelings"], 0, "Active listening = full attention, stay neutral, paraphrase back to confirm.", False),
 (2, "A listener who wants the speaker to 'get to the point' quickly is a:", ["Time-oriented listener", "People-oriented listener", "Content-oriented listener", "Action-oriented listener", "Reflective listener"], 0, "Time-oriented listeners care about efficiency and time.", False),
 (2, "Which of the following is a barrier to effective listening?", ["Jumping to conclusions", "Paraphrasing", "Maintaining eye contact", "Asking clarifying questions", "Remaining neutral"], 0, "Jumping to conclusions (and interrupting) are listed barriers.", False),
 (2, "Which action best shows the ethical principle of 'openness and responsibility'?", ["Accepting responsibility instead of deflecting blame", "Using jargon to sound expert", "Hiding errors from the client", "Speaking only to senior staff", "Changing data to match expectations"], 0, "Ethical communicators own their mistakes.", False),
 # ---------------- Lecture 3: data visualisation and storytelling ----------------
 (3, "Which of the following statements about data storytelling is FALSE?", ["It uses data to create a compelling narrative that engages the audience", "It requires understanding of both data analysis and storytelling", "It is primarily focused on the visual presentation of data, with limited emphasis on narrative or context", "It can influence decisions and inspire action", "It makes findings more accessible and persuasive"], 2, "Data storytelling = data + visuals + NARRATIVE. Visuals alone are not the main focus.", False),
 (3, "Data storytelling is more about:", ["Explanatory analysis", "Exploratory analysis", "Random sampling", "Data cleaning", "Database design"], 0, "Exploratory finds patterns; explanatory explains an insight to an audience. Storytelling is explanatory.", False),
 (3, "The main purpose of exploratory analysis is to:", ["Discover patterns, trends and insights within the data", "Explain causes to a decision maker", "Design slides", "Persuade an audience", "Store data efficiently"], 0, "Exploratory = looking around the data to find what is interesting.", False),
 (3, "What is the FIRST step of the six-step data storytelling process taught in this course?", ["Understand the context", "Choose an appropriate visual display", "Eliminate clutter", "Focus attention", "Tell a consistent story"], 0, "Steps: understand context → choose visual → eliminate clutter → focus attention → think like a designer → tell a consistent story.", False),
 (3, "Which statement is LEAST related to the advantages of presenting a consistent narrative in data storytelling?", ["It captures attention and makes complex data memorable", "It is mainly useful for maximising the volume of data displayed in a shorter time", "It provides clarity and logical flow", "It improves credibility and trust", "It makes insights resonate with the audience's values"], 1, "A consistent story is about clarity, not about cramming in more data.", False),
 (3, "How can preattentive attributes be used to improve communication?", ["By minimising visual cues so attention stays on text", "By using complex, highly detailed visuals", "By giving all data points equal emphasis", "By creating dense visuals that invite many interpretations", "By using contrasting colours, larger fonts and prominent placement to highlight key information"], 4, "Preattentive attributes (colour, size, position) direct the eye to what matters.", False),
 (3, "Which strategy is most effective in reducing perceived cognitive load when presenting information?", ["Including many visual elements even if the visuals become dense", "Intentionally adding layers of intricate detail", "Designing presentations with high cognitive demand", AA, NA], 4, "All three options INCREASE cognitive load, so none of them reduces it.", True),
 (3, "Which statement correctly compares a live presentation with a written document or email?", ["Written documents allow real-time adaptation", "Live presentations ensure all details are explicitly covered", "A live presentation offers more detail; a written document offers more control", "Live presentations give high control and adaptation to audience cues but less explicit detail; written documents give more detail and let the audience go at their own pace", NA], 3, "Live = control and adaptation, less detail. Written = more detail, audience controls the pace.", True),
 (3, "Why is it essential to identify a specific audience when crafting a story?", ["Broad audiences make tailoring unnecessary", "Only the decision maker's needs matter", "Tailoring to a specific audience with shared needs lets the message resonate and address the decision maker's priorities", "A general message reaches more people and is therefore more effective", AA], 2, "Specific audiences let you tailor language, priorities and the ask.", True),
 (3, "Which statement about communicating with purpose through data storytelling is INCORRECT?", ["Adopt a confident, assertive approach and use your expertise", "It is beneficial to stay neutral and passive, leaving the data open to interpretation without suggestions", "Providing clear recommendations encourages action", "Clearly defining desired outcomes guides the audience", "Connecting data points to audience concerns strengthens impact"], 1, "The lecture says: overcome discomfort, take a confident stance and give explicit recommendations.", False),
 (3, "Which statement about a 'slidument' is INCORRECT?", ["It combines a slide presentation and a detailed document", "It is exclusively distributed as printed material, never shared digitally or on screen", "It can serve as both a live aid and a takeaway document", "It lets the audience understand the content without a presenter", NA], 1, "A slidument can be printed OR digital; 'exclusively printed' is wrong.", True),
 (3, "What is the primary reason a storyteller must first analyse the audience's background, values and knowledge?", ["To use the most expensive tools", "To keep the story exactly 15 minutes", "To limit non-verbal communication", "To follow a push model", "To select appropriate language, analogies and key messages that resonate with the listeners"], 4, "Audience analysis decides your language, examples and message.", False),
 (3, "Which is TRUE about data storytelling?", ["Establishing credibility is not essential", "Storytelling lets people share information in a way that creates an emotional connection", "Data visualisation is solely for aesthetics", "It is more about discovering patterns than explaining relationships", "Familiarity with the audience does not affect structure or tone"], 1, "Stories create emotional connection; that is why they are memorable.", False),
 (3, "Which is TRUE about data analysis and interpretation?", ["Advanced algorithms are always more accurate than traditional statistics", "Big data is always unbiased", "Statistical analysis is unnecessary in storytelling", "Emotions can distort perception of data, so we should acknowledge their influence to avoid bias", "Data storytelling is mainly exploratory analysis"], 3, "'Search your feelings' (The Data Detective): acknowledge emotions to stay objective.", False),
 (3, "The 'data storytelling' formula taught in the course is:", ["Data + Visuals + Narrative", "Data + Charts only", "Narrative + Emotion only", "Visuals + Colours", "Statistics + Algorithms"], 0, "Storytelling combines all three: data, visuals and narrative.", False),
 (3, "Which visual is generally recommended INSTEAD of a pie chart?", ["A sorted horizontal bar chart", "A 3D pie chart", "A chart with two y-axes", "A word cloud", "A table with 20 colours"], 0, "Bars are easier to compare than pie slices; avoid 3D and second axes.", False),
 (3, "The Gestalt principle that objects placed close together are seen as a group is:", ["Proximity", "Similarity", "Closure", "Continuity", "Symmetry"], 0, "Proximity = closeness creates grouping.", False),
 (3, "The Gestalt principle that the mind completes an incomplete shape is:", ["Closure", "Proximity", "Similarity", "Figure-ground", "Continuity"], 0, "Closure = we 'close' gaps to see a whole shape.", False),
 (3, "According to the storytelling tips, an audience should understand a visual within about:", ["15 seconds", "2 minutes", "5 minutes", "1 second", "30 minutes"], 0, "The 15-second rule: process and understand the image in under 15 seconds.", False),
 (3, "In a bar chart showing Profit, Breakeven and Loss, which colour choice follows convention ('don't fight conventions')?", ["Green, Yellow, Red", "Red, Yellow, Green", "Maroon, Red, Pink", "Yellow, Yellow, Green", "Random bright colours"], 0, "Green = good (profit), red = bad (loss).", False),
 (3, "A slide title in data storytelling should:", ["State the main message or call to action", "Be the name of the chart type", "Be left blank", "List all variables", "Contain only the date"], 0, "The title should tell the story, e.g. 'Sales fell 12% after the price rise'.", False),
 # ---------------- Lecture 4: persuasion and cross-cultural ----------------
 (4, "Which scenario best illustrates a speaker persuading by appealing to Ethos?", ["A salesperson showing a fuel-efficiency chart", "A charity showing moving photographs of children", "A CEO sharing a personal anecdote to inspire", "A dermatologist showing their medical licence, citing journal articles and 20 years of practice", "A candidate listing an opponent's logical errors"], 3, "Ethos = credibility and expertise.", False),
 (4, "A salesperson shows a chart of fuel efficiency and five-year cost savings. Which persuasion appeal is this?", ["Logos", "Ethos", "Pathos", "Scarcity", "Reciprocity"], 0, "Logos = logic, facts and data.", False),
 (4, "A charity displays photographs and personal stories of children who will benefit. Which appeal is this?", ["Pathos", "Logos", "Ethos", "Authority", "Commitment"], 0, "Pathos = emotion.", False),
 (4, "What is the correct order of the four steps of persuasion taught in the course?", ["Know your audience → Understand the occasion → Define your ask → Choose your tools", "Choose tools → Define ask → Know audience → Occasion", "Define ask → Choose tools → Know audience → Occasion", "Understand occasion → Choose tools → Know audience → Define ask", "Know audience → Choose tools → Define ask → Occasion"], 0, "Audience → occasion → ask → tools.", False),
 (4, "A decision maker who wants a lot of data, detailed analysis and time to think belongs to which persuasion style?", ["Thinker", "Charismatic", "Follower", "Skeptic", "Controller"], 0, "Thinkers want thorough data and methodology.", False),
 (4, "A decision maker who distrusts new information and needs credibility established quickly with real examples is a:", ["Skeptic", "Thinker", "Charismatic", "Follower", "Controller"], 0, "Skeptics need credibility fast.", False),
 (4, "A decision maker who relies on what worked before and wants case studies is a:", ["Follower", "Controller", "Thinker", "Charismatic", "Skeptic"], 0, "Followers decide based on past decisions and proven cases.", False),
 (4, "A decision maker who is enthusiastic, wants the bottom line and responds to visuals is a:", ["Charismatic", "Thinker", "Skeptic", "Follower", "Controller"], 0, "Charismatics want energy, visuals and the bottom line.", False),
 (4, "Which statement is NOT an accurate reflection of low-context vs high-context communication?", ["Low-context is explicit; high-context relies on non-verbal cues and shared experience", "In low-context cultures such as Japan and India communication depends on context, while high-context cultures like the US and Germany are direct", "High-context values relationships and harmony; low-context separates relationships from business", "Low-context: 'tell them what you're going to tell them, tell them, then tell them what you told them'", "All statements are accurate"], 1, "The countries are swapped: Japan and India are HIGH-context; the US and Germany are LOW-context.", True),
 (4, "Where is the greatest likelihood of misunderstanding? (A) low-context with low-context; (B) high-context with low-context; (C) high-context with a different high-context culture", ["(A)", "(B)", "(C)", "(A) and (C)", "Cannot determine without knowing the countries"], 2, "Erin Meyer: two high-context cultures with different roots (e.g., Brazil and China) misread each other's hidden cues most.", True),
 (4, "What is the FALSE statement about task-based vs relationship-based cultures?", ["In task-based cultures an introductory email is often enough; relationship-based cultures prefer a personal introduction", "Social talk plays a minimal role in relationship-based cultures, while task-based cultures emphasise long social conversations", "Task-based cultures accept email, phone and meetings equally; relationship-based cultures build relationships before business", AA, NA], 1, "It is the other way round: relationship-based cultures value social talk; task-based cultures get to business.", True),
 (4, "Which of the following best describes the two primary styles of reasoning (Culture Map 'Persuading' scale)?", ["Deductive and Inductive", "Abstract and Concrete", "Logical and Creative", "Principles-first and Applications-first", "Divergent and Convergent"], 3, "The Persuading scale contrasts principles-first (why first) and applications-first (how first).", False),
 (4, "Edward Hall compared high-context communication to:", ["Long-married couples who understand each other without many words", "Newlyweds who must explain everything", "Strangers on a train", "Teachers and students", "Robots"], 0, "Long-married couples = high context; newlyweds = low context.", False),
 (4, "Which of the following is NOT one of Erin Meyer's eight Culture Map scales?", ["Budgeting", "Communicating", "Evaluating", "Trusting", "Scheduling"], 0, "The eight are Communicating, Evaluating, Persuading, Leading, Deciding, Trusting, Disagreeing and Scheduling.", False),
 (4, "'Coconut' cultures are best described as:", ["Reserved with strangers at first, but deeply loyal once a relationship is built", "Friendly very quickly but keep a hard private centre", "Always low-context", "Always task-based", "Unwilling to communicate"], 0, "Peach = friendly fast, hard centre. Coconut = hard outside, soft inside once you get in.", False),
 (4, "Jane's virtual meeting with three countries had little feedback and one participant was confused about next steps. What should she do?", ["Avoid structured agendas", "Ask only for written feedback", "Summarise key points and next steps at the end, then send a clear written recap", "Limit meetings to five minutes", "Use more technical jargon"], 2, "Oral summary + written recap is a low-context process that works for every culture.", False),
 (4, "When using idioms in cross-cultural communication you should:", ["Use them sparingly and explain or paraphrase them when unsure", "Use as many as possible to sound fluent", "Never explain them", "Use them only in written reports", "Translate them word for word"], 0, "Idioms add colour but can confuse or offend; use carefully.", False),
 # ---------------- Lecture 5: information retrieval ----------------
 (5, "Which statement about Information Retrieval (IR) is INCORRECT?", ["IR organises, searches and retrieves relevant information from large datasets", "IR is solely focused on structured data, such as database tables, and cannot handle text or images", "The goal of IR is to deliver the most relevant documents for a query", "Search engines like Google use IR techniques", "Precision and recall evaluate IR systems"], 1, "IR mainly deals with UNSTRUCTURED data like text, images and video.", False),
 (5, "What is the primary objective of evaluating IR systems?", ["To analyse the size of the database", "To determine the effectiveness of retrieval capabilities", "To compare user interfaces", "To improve physical storage", "To measure internet bandwidth"], 1, "Evaluation checks how well the system retrieves relevant information.", False),
 (5, "Which best describes Multimedia Information Retrieval (MIR)?", ["Text-only keyword matching", "Structured metadata and keywords only", "Accessing relevant multimedia efficiently by analysing and matching content features and ranking results using semantic information", "Retrieving images using text queries only", "Exact matching of keywords across multimedia"], 2, "MIR analyses the CONTENT (features + meaning) of images, audio and video.", False),
 (5, "Which of the following is NOT a factor used in evaluating IR systems?", ["Usefulness of retrieved documents to the user's need", "Proportion of retrieved documents that are relevant", "Proportion of relevant documents that were retrieved", "Usefulness of a document based on its rank position", "The speed at which the system downloads documents"], 4, "Options 1–4 are relevance, precision, recall and NDCG. Download speed is not an IR evaluation metric.", False),
 (5, "Which of the following is a challenge in evaluating IR systems?", ["Relevance judgements are subjective", "Queries can be ambiguous or incomplete", "Precision and recall trade off against each other", "Different users have different needs", AA], 4, "All four are challenges listed in the lecture.", True),
 (5, "Precision is defined as:", ["Relevant documents retrieved ÷ total documents retrieved", "Relevant documents retrieved ÷ total relevant documents", "Total retrieved ÷ total in collection", "Irrelevant retrieved ÷ total retrieved", "Rank of the first relevant document"], 0, "Precision = how many of what you RETRIEVED are relevant.", False),
 (5, "Recall is defined as:", ["Relevant documents retrieved ÷ total relevant documents in the collection", "Relevant retrieved ÷ total retrieved", "Retrieved ÷ collection size", "Relevant ÷ irrelevant", "1 ÷ rank of first relevant"], 0, "Recall = how many of ALL the relevant documents you found.", False),
 (5, "For which application is high RECALL most crucial?", ["Legal or medical searches, where missing one relevant case could be serious", "Web search, where users read only the first few results", "Spam filtering only", "Music streaming", "Online shopping recommendations"], 0, "You must not miss relevant cases → recall.", False),
 (5, "The F1-score is:", ["The harmonic mean of precision and recall", "The arithmetic mean of precision and recall", "Precision × recall", "Precision − recall", "Recall ÷ precision"], 0, "F1 = 2PR/(P + R), which punishes a low value in either.", False),
 (5, "An inverted index consists of:", ["A dictionary of terms, each pointing to a posting list of documents", "A table of documents and their authors", "A binary matrix of all terms and documents", "A list of users and their queries", "Ranked search results"], 0, "Dictionary (unique terms) + posting lists (documents containing each term).", False),
 (5, "A major problem of a term-document incidence matrix for a large collection is that it is:", ["Very large and sparse (mostly zeros)", "Too small to be useful", "Unable to store binary values", "Only usable for images", "Always ranked by relevance"], 0, "Millions of terms × documents, mostly 0 → huge storage and slow processing.", False),
 (5, "In Boolean retrieval, which operator retrieves documents that contain ALL the specified terms?", ["AND", "OR", "NOT", "XOR", "NEAR"], 0, "AND = all terms; OR = at least one; NOT = exclude.", False),
 (5, "Which ranking algorithm is mentioned as the most common, using a modified approach to term frequency?", ["BM25", "PageSort", "QuickRank", "K-means", "Linear regression"], 0, "BM25 (Best Match 25).", False),
 (5, "In IR, a corpus is:", ["A large, structured set of texts used as the data foundation", "A single search query", "The user interface", "A ranking score", "A type of index"], 0, "Corpus = the document collection.", False),
 (5, "Mean Reciprocal Rank (MRR) measures:", ["How quickly the first relevant result appears, averaged over queries", "The total number of relevant documents", "Storage used by the index", "The number of users", "The size of the vocabulary"], 0, "Reciprocal rank = 1/(rank of first relevant). MRR averages it.", False),
 (5, "NDCG measures:", ["The usefulness of documents based on their position in the ranked list", "Download speed", "The number of terms", "Storage cost", "Query length"], 0, "Relevant documents higher up the list are worth more.", False),
 (5, "The purpose of stemming in IR is to:", ["Reduce words to a root form so variants map to the same term", "Remove all nouns", "Translate documents", "Encrypt documents", "Count documents"], 0, "e.g., retrieve, retrieval, retrieving → 'retriev'.", False),
 (5, "In Multimedia IR, the 'semantic gap' refers to:", ["The gap between low-level features (colour, pitch) and high-level meaning", "Missing documents", "Slow internet", "The gap between two queries", "Errors in spelling"], 0, "Computers see pixels and frequencies; users think in objects and meaning.", False),
 (5, "A user hums part of a song to find its name. This is an example of a:", ["Content-based query", "Text-based query", "Boolean query", "Push communication", "Metadata query"], 0, "Content-based = providing an example (image, audio snippet).", False),
 (5, "The GEMINI approach in MIR is based on:", ["Representing items as feature vectors and searching by similarity", "Exact keyword matching only", "Manual tagging only", "Random ranking", "Boolean AND only"], 0, "GEMINI = feature vectors + metric-space indexing + similarity search.", False),
 (5, "Which app identifies songs from audio snippets using acoustic fingerprinting?", ["Shazam", "Pinterest", "Google Books", "PACS", "Excel"], 0, "Shazam is the lecture's music information retrieval example.", False),
]

def mcq_set(r, lectures, n):
    pool = [m for m in MCQ if m[0] in lectures]
    pick = r.sample(pool, n)
    out = []
    for lec, text, opts, ci, expl, keep in pick:
        o = list(opts); correct = o[ci]
        if not keep:
            r.shuffle(o)
        out.append(dict(text=text, options=o, correct=o.index(correct), expl=expl))
    return out

def channels_mcq(r):
    n = r.choice([8, 9, 10, 11, 12, 13, 14, 15, 20])
    ans = n * (n - 1) // 2
    opts = [str(ans), str(n * n), str(n * (n - 1)), str(n), str(ans + n)]
    seen = []
    for o in opts:
        if o not in seen: seen.append(o)
    r.shuffle(seen)
    return dict(text=f"In a communication network with {n} distinct parties, what is the total number of potential communication channels?", options=seen,
                correct=seen.index(str(ans)), expl=f"Channels = n(n − 1)/2 = {n} × {n-1} / 2 = {ans}.")

# ---------------- Q3 scenario banks ----------------
COMM_MODEL = [
 ("You work remotely for an IT company and receive a WhatsApp message from your manager: \"We need to discuss some changes needed for the design. Please call me in Microsoft Teams when you are free.\" When you open it, WhatsApp marks it as read. You then call your manager on Teams.",
  ["<b>Sender</b>: the manager, who encodes the idea 'we need to discuss design changes' into words.", "<b>Message</b>: \"We need to discuss some changes… call me in Teams\".",
   "<b>Medium / channel</b>: WhatsApp text (and then the Microsoft Teams call).", "<b>Receiver</b>: you, who read and decode the message.",
   "<b>Feedback</b>: the automatic 'read' tick (acknowledgement) and your Teams call (the response)."]),
 ("A lecturer posts a notice on the LMS: \"The assignment deadline has moved to Friday 5 pm.\" A student reads it and replies on the forum: \"Does this apply to both groups?\"",
  ["<b>Sender</b>: the lecturer, who encodes the deadline change.", "<b>Message</b>: the new deadline, Friday 5 pm.", "<b>Medium / channel</b>: the LMS notice board.",
   "<b>Receiver</b>: the student, who decodes the notice.", "<b>Feedback</b>: the student's forum reply asking for clarification."]),
 ("A sales manager emails the monthly sales report to the team leader. The team leader replies: \"Received. I'll discuss it with the team on Monday.\"",
  ["<b>Sender</b>: the sales manager.", "<b>Message</b>: the monthly sales report.", "<b>Medium / channel</b>: email.", "<b>Receiver</b>: the team leader.",
   "<b>Feedback</b>: 'Received' (acknowledgement) plus the plan to discuss on Monday (response)."]),
 ("A doctor phones the hospital laboratory for urgent blood test results. The lab technician reads the values aloud, and the doctor repeats the numbers back to confirm them.",
  ["<b>Sender</b>: the lab technician (for the results message).", "<b>Message</b>: the blood test values.", "<b>Medium / channel</b>: telephone call.",
   "<b>Receiver</b>: the doctor, who decodes the numbers.", "<b>Feedback</b>: the doctor repeating the numbers back to confirm (closing the loop)."]),
 ("A data analyst presents a sales dashboard on Zoom to the finance team. The CFO interrupts to ask why one region's bar is red.",
  ["<b>Sender</b>: the data analyst, encoding insights into charts and words.", "<b>Message</b>: the dashboard findings.", "<b>Medium / channel</b>: Zoom video call with screen sharing.",
   "<b>Receiver</b>: the finance team, including the CFO.", "<b>Feedback</b>: the CFO's question about the red bar."]),
]
STRATEGY_CTX = [
 "You have joined a multinational company as a Project Manager. Your six-month project for a global client has team members from many countries, with different communication styles, work approaches and cultural expectations. Some work remotely in different time zones.",
 "You lead a data analytics team with members in Sri Lanka, Germany, Japan and the United States. Meetings are hard to schedule, some members rarely speak up, and misunderstandings about deadlines have occurred.",
 "A university research project brings together analysts from Brazil, China, the Netherlands and India. They work mostly online across four time zones and have started to disagree about how feedback should be given.",
]
STRATEGIES = [
 "<b>Agree a team communication charter (low-context ground rules).</b> Write down which channel to use for what, expected reply times and how decisions are recorded. This removes guesswork between direct and indirect communicators.",
 "<b>Build trust and relationships early.</b> Hold introductions, virtual coffee chats and one-to-ones. Relationship-based cultures need trust before they will raise problems openly.",
 "<b>Mix synchronous and asynchronous communication and rotate meeting times.</b> Use short live meetings for complex decisions, and shared written tools (Teams/SharePoint) for updates. Rotating times shares the inconvenience fairly across time zones.",
 "<b>Summarise and send written recaps.</b> End every meeting with an oral summary of decisions and next steps, then email it. Quiet members and non-native speakers can check their understanding.",
 "<b>Build cultural awareness and standardise feedback.</b> Use Erin Meyer's Culture Map to discuss differences, treat people as individuals (not stereotypes), and agree how critique is given so nobody is offended or misses it.",
]
SYNC_PAIRS = [
 ("The team must finalise the pricing strategy for a new product, a high-stakes decision needing input and consensus from the Finance Director (Asia), the Marketing Lead (Europe) and the Development Manager (North America).",
  "A documentation specialist must tell 30 developers about a low-priority bug in the documentation portal, explain the simple fix and confirm who will do it over the next two days."),
 ("A security breach has just been detected and must be contained within 30 minutes by the network, database and management teams.",
  "The HR team must share the updated leave policy document with all 200 staff across three countries."),
 ("Two departments disagree about how a key KPI should be calculated, and an argument has been running on Slack for two days.",
  "The analytics team publishes its monthly dashboard and wants managers to review it before the end of the month."),
]
HL_CASES = [
 ("A project manager from Canada (low-context) emailed a Japanese supplier (high-context) asking for a definite 'Yes' or 'No': \"Can you confirm delivery by Friday, May 15th?\" The supplier replied: \"That date will be very difficult to meet, but we will do our absolute best.\" The manager assumed only minor issues and told the team delivery would be on time.",
  "The Canadian took the words literally: 'we will do our best' sounded like a yes. To the high-context Japanese supplier, 'very difficult' was a polite way of saying NO, chosen to keep harmony and save face. The real message was in the context, not the words, so the manager gave the team false assurance."),
 ("A German team leader (low-context) asked an Indian analyst (high-context): \"Can you finish the full report by tomorrow?\" The analyst said: \"Yes, I will try, sir.\" The report was only half done the next day.",
  "The German leader heard 'Yes' as a firm commitment. In a high-context, hierarchical setting, 'Yes, I will try' can mean 'I heard you and I respect you', not 'I can definitely do it'. Disagreeing openly with a senior person felt impolite, so the real concern (the deadline was too short) stayed hidden."),
 ("An American client (low-context) sent a detailed proposal to a Chinese partner (high-context). The partner replied: \"This is very interesting. We will study it carefully.\" The client started planning the launch.",
  "The American read 'very interesting' as approval. In high-context Chinese business culture this is often a polite, indirect way of showing hesitation or a soft no. The meaning sits in the relationship and tone, so the client misread the signal and moved too fast."),
]
HL_STRATEGIES = [
 "<b>Ask open questions instead of yes/no questions.</b> e.g., \"What delivery date can you realistically guarantee?\" This makes it easy to share bad news without losing face.",
 "<b>Learn and listen for high-context signals.</b> Phrases like 'very difficult', 'we will try' or 'we will study it' often mean a risk or a polite no. Follow up by phone or video to read tone and body language.",
 "<b>Confirm in writing and paraphrase back.</b> Summarise: \"So delivery will be after the 15th — is that right?\" and send a written recap so both sides share one clear understanding.",
 "<b>Build the relationship and offer face-saving options.</b> Invest in trust, and offer alternatives (a partial delivery, a new date) so the other side can say no politely. A trusted local liaison can also help.",
]
NOISE_CASES = [
 ("An analyst emails a non-technical Vice President at 4:55 pm on a Friday. The subject line is \"Update\" and the email is long and full of statistical jargon. It is ignored, and a decision is missed.",
  ["<b>Where it broke down:</b> encoding (too technical, vague subject) and channel/timing (a long asynchronous email for an urgent decision, sent when the reader is leaving).",
   "<b>Noise 1 – semantic noise:</b> jargon the VP does not understand.", "<b>Noise 2 – timing/channel noise:</b> Friday 4:55 pm email, unclear subject line.",
   "<b>Fix:</b> a short plain-language message stating the impact and the action needed ('Approve X by Monday to save Rs. 2M'), followed by a quick call or meeting."]),
 ("A supervisor gives safety instructions to factory workers by shouting across the machine floor while the machines are running. Several workers later follow the wrong procedure.",
  ["<b>Where it broke down:</b> transmission and decoding: the message did not reach the receivers clearly.", "<b>Noise 1 – physical noise:</b> machine sounds drown out the voice.",
   "<b>Noise 2 – no feedback loop:</b> nobody acknowledged or repeated the instructions.", "<b>Fix:</b> stop the machines or use a quiet room, give written/visual instructions, and ask workers to repeat the key steps back."]),
 ("An IT team writes to a hospital client: \"The ETL job failed due to a schema mismatch in the staging DB; we will hotfix the DAG.\" The client is confused and escalates the issue.",
  ["<b>Where it broke down:</b> encoding: the message was written for IT experts, not for the receiver.", "<b>Noise 1 – semantic noise:</b> acronyms and jargon (ETL, schema, DAG).",
   "<b>Noise 2 – psychological noise:</b> the client feels worried and ignored.", "<b>Fix:</b> explain in plain words: what went wrong, how it affects the client, what is being done and when it will be fixed; invite questions."]),
]
PERSUADE_CASES = [
 ("You must convince a strict, skeptical Finance Director to fund a new reporting tool that saves the company Rs. 1.5 million a year. The Director only approves spending with guaranteed returns.",
  "Skeptic (with Thinker traits)", ["<b>Logos</b>: show the cost, the annual saving and the payback period with clear numbers.", "<b>Ethos</b>: show your credibility, e.g. the audit you did and evidence from a similar company."],
  "Approve a low-risk 3-month pilot with a guaranteed review point."),
 ("You must persuade an energetic, big-picture CEO to approve a new customer dashboard. The CEO dislikes long reports and decides quickly.",
  "Charismatic", ["<b>Pathos</b>: tell a short customer story showing the problem the dashboard solves.", "<b>Logos (visual)</b>: one striking chart of the expected improvement — the bottom line first."],
  "A quick 'yes' to start the project this quarter."),
 ("You must persuade a careful Head of Operations who only adopts ideas that have already worked elsewhere.",
  "Follower", ["<b>Social proof</b>: case studies of similar companies that succeeded.", "<b>Ethos</b>: endorsements from trusted experts or managers they respect."],
  "Approval to copy a proven approach in one branch first."),
]
EQ_CASES = [
 ("Before reviewing a colleague's analysis, Nimal notices he is irritated with that colleague and decides to check the numbers extra carefully so his mood does not bias him.", "Self-awareness"),
 ("When a client shouts during a call, Sara stays calm, pauses and answers politely.", "Self-regulation"),
 ("Kamal keeps improving his Python skills after work because he enjoys mastering difficult problems, not for a pay rise.", "Motivation"),
 ("A team leader notices a quiet member looks worried and privately asks if everything is okay.", "Empathy"),
 ("A manager settles an argument between two analysts and gets both to agree on a shared plan.", "Social skills"),
 ("During a presentation, Dilani senses the audience is confused by their faces and switches to a simpler example.", "Empathy"),
]
ETHICS_CASES = [
 ("A project sponsor asks you to show only the average improvement across five clinics, hiding the fact that clinic 5 became 35% worse.",
  ["It breaks <b>honesty and accuracy</b>: hiding a critical fact misleads the audience.", "Ethical alternative: show results per clinic including clinic 5, explain the issue and propose a fix.",
   "Risk of hiding it: patient safety, loss of trust and credibility if discovered."]),
 ("Your manager asks you to start the y-axis of a revenue chart at Rs. 95 million so a 2% rise looks dramatic in the board presentation.",
  ["It breaks <b>truthful, non-misleading communication</b>: the visual exaggerates the change.", "Ethical alternative: start the axis at zero, or show the % change clearly labelled.",
   "Risk: the board makes decisions on a false impression; your credibility is damaged."]),
]

# ---------------- Q4 IR banks and generators ----------------
TTT = [
 ("Data analysis improves data driven decisions. Improved analysis helps organizations make better decisions.",
  "Data, analysis, improves, data, driven, decisions, Improved, analysis, helps, organizations, make, better, decisions",
  ["Data", "analysis", "improves", "data", "driven", "decisions", "Improved", "helps", "organizations", "make", "better"],
  ["data", "analysis", "improve", "drive", "decision", "help", "organization", "make", "better"]),
 ("The students study statistics. A student studied the statistical results.",
  "The, students, study, statistics, A, student, studied, the, statistical, results",
  ["The", "students", "study", "statistics", "A", "student", "studied", "the", "statistical", "results"],
  ["the", "student", "study", "statistic", "a", "result"]),
 ("Search engines index pages. Indexing helps engines search faster.",
  "Search, engines, index, pages, Indexing, helps, engines, search, faster",
  ["Search", "engines", "index", "pages", "Indexing", "helps", "search", "faster"],
  ["search", "engine", "index", "page", "help", "fast"]),
 ("Analysts visualize data. Good visualizations help analysts explain data.",
  "Analysts, visualize, data, Good, visualizations, help, analysts, explain, data",
  ["Analysts", "visualize", "data", "Good", "visualizations", "help", "analysts", "explain"],
  ["analyst", "visual", "data", "good", "help", "explain"]),
]
TTT_DEF = ("<b>Token</b>: every occurrence of a word (or number/symbol) in the text after splitting it up (tokenisation). Repeats are counted every time.",
           "<b>Type</b>: a distinct, unique token form. Repeated tokens count as ONE type. The set of types is the vocabulary.",
           "<b>Term</b>: the standardised form used in the index, after normalisation (e.g., lowercasing) and stemming/lemmatisation (e.g., 'retrieval', 'retrieving' → 'retrieve').",
           "<b>Difference</b>: tokens count everything; types remove duplicates; terms also merge different spellings/forms of the same word, so usually #tokens ≥ #types ≥ #terms.")

DOCSETS = [
 [("Silva lives in Galle"), ("Smith lives in New York"), ("Silva and Smith met in London")],
 [("Nimal likes cricket and tea"), ("Kamal likes football"), ("Nimal and Kamal play cricket")],
 [("data science uses statistics"), ("statistics needs data"), ("science uses experiments")],
 [("Colombo has a busy port"), ("Kandy has a lake"), ("Colombo and Kandy have trains")],
]

def ranked_list(r):
    while True:
        K = r.choice([6, 8, 10])
        rel = [r.random() < 0.5 for _ in range(K)]
        if 2 <= sum(rel) <= K - 2 and rel[0] in (True, False):
            R = sum(rel) + r.choice([0, 1, 2])
            return K, rel, R

def ir_metrics_parts(r, K=None, rel=None, R=None, k1=3, k2=None):
    if K is None: K, rel, R = ranked_list(r)
    k2 = k2 or K
    rr = sum(rel)
    tbl = "<table><tr><th>Rank</th>" + "".join(f"<td>{i+1}</td>" for i in range(K)) + "</tr><tr><th>Relevant?</th>" + "".join(f"<td>{'Yes' if x else 'No'}</td>" for x in rel) + "</tr></table>"
    pos = [i + 1 for i, x in enumerate(rel) if x]
    precs = [Fr(j + 1, p) for j, p in enumerate(pos)]
    AP = sum(precs) / rr
    P = Fr(rr, K); Rc = Fr(rr, R); Pk = Fr(sum(rel[:k1]), k1); Rk = Fr(sum(rel[:k2]), R)
    intro = f"A user issues a query and the IR system returns the ranked list of {K} documents below. There are {R} relevant documents in the entire collection.{tbl}"
    base = know(f"Retrieved = {K}. Relevant among them = {rr} (ranks {', '.join(map(str, pos))}). Relevant in the whole collection = {R}.")
    parts = [
     dict(text="Precision", marks=3, lines=3, ans=base + know("Precision = relevant retrieved ÷ total retrieved") + steps(f"P = {rr}/{K} = {fnum(float(P))}") + box(f"{fnum(float(P), 3)}")),
     dict(text="Recall", marks=3, lines=3, ans=know("Recall = relevant retrieved ÷ total relevant in the collection") + steps(f"R = {rr}/{R} = {fnum(float(Rc))}") + box(f"{fnum(float(Rc), 3)}")),
     dict(text=f"Precision at {k1} (P@{k1})", marks=3, lines=3, ans=know(f"P@k = relevant in the top k ÷ k") + steps(f"Top {k1}: " + ", ".join('Yes' if x else 'No' for x in rel[:k1]) + f" → {sum(rel[:k1])} relevant", f"P@{k1} = {sum(rel[:k1])}/{k1} = {fnum(float(Pk))}") + box(f"{fnum(float(Pk), 3)}")),
     dict(text=f"Recall at {k2} (R@{k2})", marks=3, lines=3, ans=know("R@k = relevant in the top k ÷ total relevant in the collection") + steps(f"Relevant in top {k2} = {sum(rel[:k2])}", f"R@{k2} = {sum(rel[:k2])}/{R} = {fnum(float(Rk))}") + box(f"{fnum(float(Rk), 3)}")),
     dict(text="Average Precision (AP)", marks=4, lines=5, ans=
          idea("AP = average of the precision values taken ONLY at the ranks where a relevant document appears (lecture method: divide by the number of relevant documents in the top K).") +
          steps(*[f"Rank {p}: relevant so far = {j+1}, so precision = {j+1}/{p} = {fnum(float(Fr(j+1, p)), 3)}" for j, p in enumerate(pos)],
                f"Add them: {' + '.join(fnum(float(x), 3) for x in precs)} = {fnum(float(sum(precs)), 3)}",
                f"AP = {fnum(float(sum(precs)), 3)} ÷ {rr} = {fnum(float(AP), 3)}") +
          (f"<p class='tip'>Some books divide by ALL {R} relevant documents instead: {fnum(float(sum(precs)), 3)} ÷ {R} = {fnum(float(sum(precs)/R), 3)}. Write the formula you use.</p>" if R != rr else "") +
          box(f"AP = {fnum(float(AP), 3)}")),
    ]
    return intro, parts, (P, Rc)

def boolean_parts(r, docs=None):
    docs = docs or r.choice(DOCSETS)
    toks = [d.split() for d in docs]
    vocab = []
    for t in toks:
        for w in t:
            if w not in vocab: vocab.append(w)
    # two names that appear in some but not all docs
    vec = lambda w: [1 if w in t else 0 for t in toks]
    cands = [w for w in vocab if 2 <= sum(w in t for t in toks) < len(docs)]
    cands.sort(key=lambda w: (not w[0].isupper(), vocab.index(w)))
    a = cands[0]; b = [w for w in cands[1:] if vec(w) != vec(a)][0]
    va, vb = vec(a), vec(b)
    doclist = "<table><tr><th>Doc ID</th><th>Document</th></tr>" + "".join(f"<tr><td>{i+1}</td><td style='text-align:left'>{d}</td></tr>" for i, d in enumerate(docs)) + "</table>"
    matrix = "<table><tr><th>Term</th>" + "".join(f"<th>D{i+1}</th>" for i in range(len(docs))) + "</tr>" + "".join(
        f"<tr><td>{w}</td>" + "".join(f"<td>{x}</td>" for x in vec(w)) + "</tr>" for w in vocab) + "</table>"
    AND = [x & y for x, y in zip(va, vb)]; OR = [x | y for x, y in zip(va, vb)]; NOTb = [1 - y for y in vb]; ANDNOT = [x & y for x, y in zip(va, NOTb)]
    s = lambda v: "".join(map(str, v))
    res = lambda v: ", ".join(f"Doc {i+1}" for i, x in enumerate(v) if x) or "no documents"
    intro = "Consider the following document collection." + doclist
    inv = "<table><tr><th>Term (dictionary)</th><th>Posting list</th></tr>" + "".join(
        f"<tr><td>{w}</td><td style='text-align:left'>{' → '.join(str(i+1) for i, t in enumerate(toks) if w in t)}</td></tr>" for w in sorted(vocab, key=str.lower)) + "</table>"
    parts = [
     dict(text="Construct the term-document incidence matrix for this collection.", marks=4, lines=7, ans=
          idea("Rows = unique terms, columns = documents. Put 1 if the term appears in the document, 0 if not.") + matrix),
     dict(text=f"Using Boolean retrieval, find the document(s) that match: (a) {a} AND {b}; (b) {a} OR {b}; (c) {a} AND NOT {b}.", marks=6, lines=6, ans=
          know(f"Row for '{a}' = {s(va)}; row for '{b}' = {s(vb)} (one digit per document, D1 D2 D3…)") +
          steps(f"(a) AND (both must be 1): {s(va)} AND {s(vb)} = {s(AND)} → {res(AND)}",
                f"(b) OR (at least one is 1): {s(va)} OR {s(vb)} = {s(OR)} → {res(OR)}",
                f"(c) NOT {b} flips its row: {s(vb)} → {s(NOTb)}. Then {s(va)} AND {s(NOTb)} = {s(ANDNOT)} → {res(ANDNOT)}") +
          box(f"(a) {res(AND)}; (b) {res(OR)}; (c) {res(ANDNOT)}")),
     dict(text="Construct an inverted index for this collection.", marks=4, lines=7, ans=
          idea("Inverted index = a dictionary of every unique term, each pointing to the list (posting list) of document IDs that contain it.") + inv),
    ]
    return intro, parts
