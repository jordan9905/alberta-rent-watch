# Managing Intelligence

## Page 1

Managing Intelligence
Strategic Leadership in the Age of AI
Vern L. Glaser
Jennifer Kotadia
Alberta School of Business
University of Alberta
MMA 616 — Managing Intelligence
2026

---

## Page 2

Managing Intelligence: Strategic Leadership in the Age of AI
Copyright © 2026 Vern L. Glaser and Jennifer Kotadia
Prepared for MMA 616, Managing Intelligence, Master of Management
Analytics, Alberta School of Business, University of Alberta.
This book is organized around one model, Agentic Project Design: a loop (Plan,
Build, Use, Evaluate) run around a living specification, inside a workspace
stocked with knowledge and skills, bounded by a governance membrane that
human judgment controls.
The running example throughout, Kinquiry — an interactive research
workbench built on the SPGC-KPMG Global Family Business Survey 2023-24
— is the instructor's own project. Its figures and mockup screenshots are
presented illustratively: the numbers are computed in the project's repository,
not published estimates, and the mockups show the method rather than report
results.
For permissions and correspondence:
vglaser@ualberta.ca

---

## Page 3

Table of Contents
1 Introduction
1.1 What is an agent?
1.2 What is vibe coding?
1.3 Why should we learn to vibe code?
1.4 Agentic Project Design: a method, not a mindset
Further reading
Part I: Plan
The running example: Kinquiry, a hypothesis-testing agent on the STEP family-business survey
2 Knowledge: Setting Up the Workspace and Stocking It
2.1 Create the workspace, stock the primary material
2.2 Think carefully about what you add
2.3 Augment with research
2.4 A note on the working session
What this makes possible
3 The Living Spec
3.1 Deciding what's worth building
3.2 What goes in the file
3.3 Why a good spec works
3.4 How to create it: let Claude draft, then sharpen to taste
What this makes possible
4 Deliverables: Mockups and the HTML Prototype
4.1 Why mock the deliverable
4.2 What a Plan-phase prototype is, and what it is not
4
4
5
8
10
12
14
15
16
16
18
21
22
22
23
24
30
33
34
36
37
37
39
1

---

## Page 4

4.3 How to build it from the spec
4.4 The Day-1 trio, complete
What this makes possible
References
Part II: Build
5 Identifying the Agentic Capabilities You Need
5.1 Decompose the deliverable into capabilities
5.2 Choose the cheapest form for each capability
5.3 What this makes possible
Key terms
Further reading
6 Building the Agentic Capabilities
6.1 The forms a capability takes
6.2 Claude Skills: package reusable expertise
6.3 Subagents: scoped workers
6.4 Connectors: wire data and tools first-class
6.5 Dynamic workflows: a harness for the task
6.6 Manage the build session
6.7 What this makes possible
Key terms
7 Building the App
7.1 Vibe coding the app
7.2 User testing
7.3 GitHub and branching
7.4 What this makes possible — the on-ramp to Use
Key terms
Further reading
40
42
42
42
44
45
47
48
51
51
52
53
53
54
56
58
59
62
65
65
68
68
69
71
73
74
75
2

---

## Page 5

Part III: Use & Evaluate
8 Use: Putting the Dashboard to Work
8.1 Establishing the baseline standards
8.2 Effective documentation of use
8.3 Obtaining alternative feedback
8.4 Next steps
Key terms
Further reading
9 Evaluate: Reading the Dashboard Against the Spec
9.1 The five-layer evaluation model
9.2 Different types of evaluations
9.3 Evaluative workflows and agents
9.4 Reconfigure, then re-test
9.5 Updating the Agentic Project Design using Evaluation results
Key terms
Further reading
10 Conclusion: What You Leave With
10.1 Three things you leave with
10.2 The through-line
10.3 The recursion
10.4 What you carry forward
77
78
78
79
81
82
82
83
84
85
88
89
92
93
95
96
97
97
98
98
99
3

---

## Page 6

1  Introduction
1.1  What is an agent?
For most of its short history, using AI meant asking and answering. You posed a question, a model returned
text, and nothing changed in the world until you acted on it. An AI agent breaks that pattern. It is software
that pursues a goal by reasoning about a situation and acting on it, step by step, rather than answering a single
question and stopping.
An agent's autonomy rests on three capabilities it exercises together. It is goal-oriented, holding to an objective
across several steps and adjusting as it learns rather than treating each prompt as a fresh start. It observes and
reasons, taking in information, working out what that information means, and using that reading to decide
what to do next. And it acts, using tools to read a database, search a source, send a message, or write a file, so
that it produces real effects in the world.
Suppose a sales team points an agent at its order data each morning. The agent reads the overnight figures,
notices that returns in one region have roughly doubled, queries the order records to find which product is
driving the spike, scans the support log for complaints that match, and drafts a brief note naming the likely
cause. It does not send the note on its own; it puts the draft in front of a manager and waits for the decision on
what to do. At every step it acts, reads what comes back, and uses that result to choose its next move, instead of
running down a list of instructions fixed ahead of time.
Every agent, whatever its job, is built from three parts. The model is the agent's decision-maker, a large
language model (LLM) such as Claude that reads the situation, reasons about how to handle it, and chooses
what to do next; on its own it can produce only text. The tools are the agent's reach, the functions that let it act
beyond the conversation by pulling in current information, querying a database, running code, or writing a
file, so its decisions land on something real. The orchestration layer is the loop that runs the other two, so the
model acts, the layer feeds the result back, the model reasons and acts again, and the cycle repeats until the goal
is met or the agent hands control back to you. The mechanism stays simple even when the task is hard. An
agent is "typically just LLMs using tools based on environmental feedback in a loop" (Anthropic, 2024). The
phrase that matters is environmental feedback. At each step the agent reads the actual result of what it just did, a
query's output or the file it wrote, and judges its progress against that result rather than against its own
confidence.
4

---

## Page 7

Morgan Stanley put the same three parts to work at scale in 2023, giving its roughly 16,000 financial advisors an
assistant built on GPT-4 designed to support them rather than replace them (Son, 2023). When an advisor
describes a client's situation in plain language, the model interprets the request and plans how to answer it; the
tools search across roughly 100,000 internal research reports, compliance policies, and product documents and
return the passages that fit; and the orchestration layer runs the search-and-synthesize cycle, then hands the
advisor an answer with citations back to the source documents. The advisor, not the agent, decides what to
recommend. The agent does the retrieval and synthesis so the advisor's time goes to judgment and the client
relationship, and it shows its sources so the advisor can check the work before relying on it.
An agent differs from a simple tool in what happens after the first answer. Asking a chatbot to summarize a
document is using a tool; it answers once, keeps no memory of the exchange, and waits for your next prompt.
Setting up a system to watch a data source, weigh what matters, and act on it is running an agent, which carries
what it learned from one step into the next and returns to you only when it needs a decision. The same line
runs through a distinction that comes back later in the book. A workflow moves through steps fixed in
advance, while an agent "dynamically direct[s] [its] own processes and tool usage," choosing the steps itself
(Anthropic, 2024). An agent usually begins with a command or a short discussion with you, then plans and
works on its own, returning for information or judgment when it needs them. Deciding where to let it choose
and where to fix the path is much of the design work this course teaches.
1.2  What is vibe coding?
If the agent is what you build, vibe coding is how you now build it. Vibe coding is the practice of creating
software by describing what you want in plain language and letting a model write and run the code, steering by
what comes back rather than by reading every line. Karpathy named the practice in early 2025, describing a
loose, conversational way of working in which you watch what the model produces, tell it what to adjust, run
the result, and keep going as long as the app broadly does its job (Karpathy, 2025). The term caught on fast,
spreading within the year far enough to be named a dictionary's word of the year (Collins Dictionary, 2025).
5

---

## Page 8

Figure 1.1. The post that coined the term. Andrej Karpathy
describes letting the model write the code while you steer by
what comes back. Source: Karpathy (2025).
Vibe coding's deepest change is in who gets to build at all. For decades, turning an idea into working software
meant either learning to code or handing the idea to people who had, and that barrier kept the power to build
tools, automate a tedious process, or stand up a working application inside the software profession. Vibe coding
lowers the barrier. If you can describe what you want clearly and judge whether the result is any good, you can
build it, even if you have never written a line of code. For the analysts and managers who have always had to
pass an idea to an engineering team and wait, the ability to build is no longer gated by the ability to code.
The clearest case of that shift is Rick Rubin, one of the most successful producers alive, behind albums for
Johnny Cash, the Beastie Boys, and Adele. His instrument is judgment. He works by ear and taste, telling artists
what feels right and what a song still needs, while trained musicians and engineers handle the technical
execution. When vibe coding took off, a photograph of Rubin with his eyes closed in the studio spread across
the internet as its unofficial emblem, and he embraced the role, releasing The Way of Code with Anthropic in
2025, a set of meditations whose interactive demos you reshape by describing what you want rather than by
knowing how to build it (Rubin, 2025). His career makes the point plainly. Judgment about what is good,
applied without technical execution skill, can produce work that lasts.
6

---

## Page 9

Figure 1.2. Producer Rick Rubin, whose eyes-closed studio
image became the unofficial emblem of vibe coding. Source:
Robinson (2025).
The ease of building this way obliges you to verify what the software actually does, because you steer by results
rather than by reading the code. You test it against real cases, check its output against what you intended, and
make sure you can explain and stand behind its behavior. Reading the code line by line is an engineer's job, the
point at which, as Willison notes, the work stops being vibe coding and becomes ordinary software
development (Willison, 2025). Judging whether the result is right is yours, and that is the discipline this book
teaches, because what you will build is a real application other people rely on.
Put the two together and you have the unit this course works in: a data-based app with an agentic intelligence
layer, vibe-coded into existence in Claude Code, on a data source you choose. Agents are what you build; vibe
coding is how you build them now; and everything that remains comes down to judgment about what to build
and whether the output is any good.
7

---

## Page 10

1.3  Why should we learn to vibe code?
In the first days of February 2026, a wave of selling erased roughly 285 billion dollars from the value of software
companies in about two days. What spooked investors was a new capability. AI agents had begun to take on
white-collar work directly, running a task end to end rather than only drafting text, and one had shown it
could automate the work of lawyers. The firms that fell hardest were the ones whose product was the very work
those agents could now do (Contreras, 2026). The financial press named the rout the "SaaSpocalypse," a blend of
SaaS and apocalypse.
Figure 1.3. The "SaaSpocalypse." The S&P North American software index falls away
from the S&P 500 over the year to January 2026. Source: Ruberry (2026), Semafor;
data from S&P Capital IQ.
A few launches moved that much money because they made a quiet question loud. If building software is
becoming nearly free, why pay to rent it? For three decades the software industry sold convenience, a clean
interface over a database plus the workflow logic a company did not want to maintain, and vibe coding attacks
the premium on exactly that convenience. When a capable employee can describe an internal tool and have a
8

---

## Page 11

working version by the afternoon, the buy-versus-build calculus tilts toward build, and software whose only
real value was that convenience looks suddenly exposed (Contreras, 2026).
Leverage is the obvious reason to learn vibe coding, and the smaller half of it. The ability to build is moving
from a specialty to a baseline expectation, and the person who can turn an idea into a working tool by the
afternoon has leverage that the one who files a vendor request and waits two quarters does not.
The larger half, the one the SaaSpocalypse hides, is that being able to build tells you nothing about whether
what you build is worth building. A fluent room is exposed to one expensive mistake, the belief that I can build
it, therefore it is valuable. The most costly AI failures are not failures of capability. They are capable builds
aimed at the wrong target.
COMMON FAILURE
Klarna: the bot that hit every number. In February 2024, Klarna reported that its AI customer-service
assistant was handling 2.3 million conversations in its first month, two-thirds of its support volume and
the work of 700 full-time agents, with resolution time down from eleven minutes to under two
(Klarna, 2024). By every number on the dashboard, the build was a triumph.
Fifteen months later the company reversed course. Cost, its chief executive told Bloomberg, "seems to
have been a too predominant evaluation factor ... what you end up having is lower quality," and Klarna
began rehiring people (Fortune, 2025). Nothing was broken. The system optimized exactly what it was
told to optimize, cost and speed, while the things a financial-services customer actually cares about,
accuracy and trust, were never on the board. The failure was not capability. It was judgment about what
to build, and about what "good" had to mean.
Klarna is not an outlier; it is the common case wearing a famous name. Surveying 2,000 chief executives in
2025, IBM found that only a quarter of AI initiatives had delivered the return they promised, and only 16% had
scaled across the enterprise (IBM, 2025); the Boston Consulting Group, the same year, found 60% of companies
generating no material value from AI at all (Boston Consulting Group, 2025). These are not reports of a
technology that does not work. They describe a bottleneck that has moved off the technology and onto the
judgment around it. Mollick (2026) names the same shift in one line. When fluent output is abundant, "what's
scarce is knowing what to ask for."
So learn to vibe code, and learn the disciplined version of it. The build skill is becoming a baseline you cannot
lead without, and judgment is what turns a build into something worth deploying. Judgment means knowing
9

---

## Page 12

what is worth building, what "good" must mean before the dashboard turns green, and whether a confident
output is actually correct. You arrive able to build. This course is built to add the judgment.
1.4  Agentic Project Design: a method, not a mindset
That second skill is not a mindset you adopt; it is a method you run, and the method this book teaches is
Agentic Project Design. It is a repeatable loop that names where judgment enters, what it is written into, how it
is tested, and how its lessons carry forward instead of evaporating at the end of each project. You will run it to
build your app. To show what running it looks like, the book follows one finished example all the way through:
Kinquiry, a working app built in Claude Code, so the model is something you can watch in action rather than
a diagram on a slide.
Figure 1.4. Agentic Project Design. A four-step loop, Plan, Build, Use, and
Evaluate, runs around a Living Spec, inside a workspace stocked with Knowledge
and Skills and producing Deliverables, all bounded by a governance membrane
that human judgment controls.
An agentic project runs a four-step loop around a Living Spec, inside a workspace stocked with Knowledge and
Skills, producing Deliverables, all bounded by a Governance membrane that human judgment controls. The
Living Spec at the center is one document stating the objective, the scope, what success looks like, and the
conventions the work must follow; in Claude Code it is the CLAUDE.md file the agent reads before it acts, and
living means you revise it whenever your understanding changes. A convention can be as small and specific as
"always show the number of responses behind a percentage," and once it is written there the agent applies it
every time. Around the Living Spec runs the loop: Plan the opportunity and write it into the spec, Build against
10

---

## Page 13

the spec, Use the result in real conditions, and Evaluate what the system enacted against what the spec specified,
folding what you learn back into the spec so the next Plan starts smarter. Run the sales agent from earlier
through that loop and the steps turn concrete: Plan decides that catching return spikes early is worth
automating, Build wires the agent to the order data, Use turns it loose on a week of real mornings, and Evaluate
asks how often its alerts were right and feeds the misses back into the spec. Three stocks feed the loop:
Knowledge (the raw material of data, readings, and exemplars, such as the data source your group chooses and
the documents that explain it), Skills (packaged, reusable expertise, such as a saved analysis routine or a Claude
skill you can call again), and Deliverables (the outputs the project exists to produce, for you a deployed app and
its evaluation). Governance surrounds the whole workspace rather than sitting inside the loop. It is the
membrane that every input and output crosses under human review. The agent drafts a result, and you decide
whether it ships, because the agent does the work and you own the outcome.
The Six Principles
Each principle is an operating rule of the model, and together they are the vocabulary that recurs in
every chapter, rubric, and activity that follows.
1. Cultivate Taste. Know what's worth building. For the technically fluent, value is bound by
judgment, not capability; when in doubt, spend more on the objective.
2. Write What Good Looks Like. Make standards testable. A standard that lives only in your head
cannot steer an agent or be checked later; if you cannot test it, you have not yet written it.
3. Curate Context. Keep it fresh and tight. The workspace's quality ceiling is its context; staleness
and bloat degrade output directly.
4. Verify, Then Trust. Outputs are claims, not facts. A confident answer is not a correct one; read the
work rather than its confidence.
5. Expect the Gap. Divergence is signal. What you specified and what the system enacts will diverge
in real use; instrument for it, and read each gap for the standard it reveals.
6. Delegate Work, Not Accountability. Outcomes stay yours. Agents do the work, and you own the
result, along review lines you draw in advance.
Each chapter shows how Kinquiry was planned, built, used, and evaluated, so the abstract loop has a worked
example you can see running rather than only a diagram. Part I (Plan) opens that story by asking the question
Kinquiry had to answer first, and the one your own project starts from.
11

---

## Page 14

 The running example: Kinquiry
Kinquiry is a finished hypothesis-testing app, vibe-coded in Claude Code on the SPGC-KPMG Global
Family Business Survey (2,683 firms across 83 countries). A researcher hands it a rough question; it picks
the right statistical test, runs it on the raw data, interprets the result, and drafts a research presentation
with the appropriate caveats, or refuses when the data cannot honestly answer the question (STEP
Project Global Consortium & KPMG Private Enterprise, 2024). It deliberately climbs higher than the
one-week target below: it pairs an exploratory dashboard with a guided agent and runs true inferential
statistics on a dedicated service a browser cannot, the rung above the one you are asked to build.
Throughout the book it is the worked instance of the loop you are learning to run yourself.
The realistic target for your own one-week build is the lean version: a client-side dashboard or data explorer
that changes a real decision, paired with a thin Claude reasoning layer, shipped as a single app with no separate
statistics service behind it. A dashboard that changes a decision is a fully legitimate center of gravity, not a
lesser cousin of an agent, and for a one-week build it is often the more realistic choice.
By the end you have three things. You have a deployed app, built and used for real and evaluated against what
you specified. You have a repeatable loop you can run again, alone, on any data and any opportunity. And you
have a working vocabulary, the loop and the Living Spec and the stocks and the Governance boundary and the
six principles, for naming where judgment has to enter in any future project.
The first chapter begins where it has to, with the hardest question a room full of builders can be asked. You can
already build it; the open question is what is worth building, and for whom.
Further reading
Anthropic. (2024, December 19). Building effective agents. Anthropic Engineering.
https://www.anthropic.com/engineering/building-effective-agents
Boston Consulting Group. (2025). The widening AI value gap: Build for the future 2025. BCG.
https://media-publications.bcg.com/The-Widening-AI-Value-Gap-Sept-2025.pdf
Collins Dictionary. (2025, November 6). Collins' Word of the Year 2025: AI meets authenticity as society
shifts. Collins Language Blog. https://blog.collinsdictionary.com/language-lovers/collins-word-of-the-
year-2025-ai-meets-authenticity-as-society-shifts/
Contreras, B. (2026, February). The "SaaSpocalypse" may be a sign of things to come. Inc.
https://www.inc.com/brian-contreras/saaspocalypse-generative-ai-stock-market-anthropic-300-
billion/91298739
K I N Q U I R Y
12

---

## Page 15

Fortune. (2025, May 9). As Klarna ﬂips from AI-ﬁrst to hiring people again, a new landmark survey
reveals most AI projects fail to deliver. https://fortune.com/2025/05/09/klarna-ai-humans-return-on-
investment/
IBM. (2025, May 6). IBM study: CEOs double down on AI while navigating enterprise hurdles. IBM
Newsroom. https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-
navigating-enterprise-hurdles
Karpathy, A. [@karpathy]. (2025, February 2). There's a new kind of coding I call "vibe coding" [Post]. X.
https://x.com/karpathy/status/1886192184808149383
Klarna. (2024, February 27). Klarna AI assistant handles two-thirds of customer service chats in its ﬁrst
month. https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-
customer-service-chats-in-its-first-month/
Mollick, E. (2026, January 27). Management as AI superpower. One Useful Thing.
https://www.oneusefulthing.org/p/management-as-ai-superpower
Robinson, L. [@leeerob]. (2025, January 11). git add . git commit -m "ﬁx" --no-verify git push origin main
--force [Post featuring a photograph of music producer Rick Rubin]. X.
Ruberry, B. (2026). One-year market performance [Chart]. Semafor. Data source: S&P Capital IQ.
Rubin, R. (2025). The way of code: The timeless art of vibe coding. Anthropic.
https://www.thewayofcode.com/
Son, H. (2023, September 18). Morgan Stanley kicks off generative AI era on Wall Street with assistant for
ﬁnancial advisors. CNBC. https://www.cnbc.com/2023/09/18/morgan-stanley-chatgpt-financial-
advisors.html
STEP Project Global Consortium & KPMG Private Enterprise. (2024). Global family business survey
2023-24.
Willison, S. (2025, March 19). Not all AI-assisted programming is vibe coding (but vibe coding rocks).
https://simonwillison.net/2025/Mar/19/vibe-coding/
13

---

## Page 16

Part I: Plan
Plan is the first step of the loop, and it has one job: get you to the right thing to build, written down precisely
enough that the Build, the week of real use, and the evaluation can all run against it. For a room that can
already build anything, that is the hard part. Capability is settled; what is open is judgment about what is worth
building and what good output looks like.
The chapters of Part I follow the order in which you actually do the work. You set up a workspace and stock it
with material, the Knowledge the agent will draw on (Chapter 2). You crystallize what is worth building into a
Living Spec, the CLAUDE.md at the center of the loop (Chapter 3). Then you give the deliverable a visible
shape, an HTML prototype that shows what the app will produce (Chapter 4). The order mirrors the diagram's
flow: the Knowledge that feeds in, the spec at the center, and the Deliverable that comes out. By the end of the
first day you hold three artifacts, and together they let a stranger open the workspace, read the spec, see the
mockup, and know exactly what to build, so that nothing in the Build phase has to relitigate what the app is
for.
One decision threads through all three chapters and is worth settling at the outset, because it looks like a
contradiction and is not.
Opportunity-ﬁrst is a discipline, not a timing rule.
The locked stance of this course is opportunity-first: the decision and the user drive the project, and the
data is a gate, not a generator. You read the data to ask whether it can carry the opportunity you chose,
never to let its columns invent one. That discipline says nothing about when the data enters your folder.
You may stock the data first, on the first physical act of the project, and still refuse to let it choose the
opportunity for you. The running example below is openly reverse-engineered, a survey and a dashboard
already in hand, and it models exactly this: data first, opportunity still framed from the work. Curation,
not accumulation, is the judgment that Part I teaches.
14

---

## Page 17

The running example: Kinquiry, a hypothesis-testing agent on
the STEP family-business survey
Throughout Part I, one running example makes the method concrete. The instructor vibe-coded an app on a
real dataset by running this same loop — Kinquiry, a hypothesis-testing research agent — and Part I uses the
finished app to show each step of the loop at work. The dataset is the SPGC-KPMG Global Family Business
Survey 2023-24, produced jointly by the STEP Project Global Consortium, an academic network on family
enterprising, and KPMG Private Enterprise (STEP Project Global Consortium & KPMG Private Enterprise,
2024). The survey asked 2,683 family-business leaders across 83 countries about the things family firms run on
but rarely measure side by side: the legacy and socioemotional wealth that bind a family to its business, the
transgenerational entrepreneurship that carries it across generations, self-rated performance against
competitors, corporate social responsibility, succession, and governance. Its public report, Unlocking Legacy:
The Path to Superior Growth in Family Businesses, leads with a striking pattern: 43% of respondents reported
both strong legacies and high business, environmental, and social performance, and the highest-performing
firms tended to carry the strongest legacy scores. The report also names the tension a family firm lives inside,
the legacy paradox, where legacy is a source of identity and inspiration yet becomes a liability when tradition
stands in the way of change.
Watch this example move through the three chapters. In Chapter 2 it is the workspace stocked with the survey
and its codebook. In Chapter 3 it is the Living Spec that tells the agent what it may and may not claim. In
Chapter 4 it is the deliverable given a visible shape, shown first as a walking-skeleton mockup of the Kinquiry
session.
15

---

## Page 18

2  Knowledge: Setting Up the Workspace
and Stocking It
You sit down with a dataset in hand, and the pull is immediate. The columns scroll past, and the question that
forms is what can I do with these? That pull feels like productivity, which is exactly what makes it dangerous. It
is the introduction's trap, the belief that I can build it, therefore it is valuable, arriving disguised as a fast start.
The first physical act of a project is creating a workspace and putting material in it, and the quality ceiling of
everything that follows is set by what you choose to put there. So the discipline begins before the build does.
Hold the question the introduction handed you, what is worth building, and for whom, and let it govern what
is worth gathering. Gathering is not choosing. The data in your folder must not become the thing that chooses
for you.
This chapter is about the Knowledge stock: the raw material the agent reads and reasons over. Getting it right
is two moves and a habit. Connect the primary material so the agent reads it first-class rather than guessing
from a fragment. Curate that material so the binding facts are tight enough to be honored and current enough
to be trusted. Then augment it with the domain understanding the raw data alone cannot supply. None of these
is about volume. Each is about judgment over what earns a place.
2.1  Create the workspace, stock the primary material
The first physical act of a project sets its quality ceiling. Everything the agent will later reason over has to be in
the room before it can read it, and that room is the workspace you stock now, a Claude Code project or folder
where the work lives. The materials stocked into the STEP workspace make this concrete, because the items are
mundane and the judgment in them is not.
The first thing into the folder is the survey data: a single Excel file, Final dataset_Survey 2023
(updated Nov 12, 2024).xlsx, of 2,683 family-business responses, one row per firm, with roughly 145
columns of raw survey codes. The second thing, and the one a hurried builder skips, is the document that says
what those codes mean: the survey's codebook (SPGC-KPMG Global FB Survey 2023_Codebook.pdf),
which defines every question, every value label, and every scale. Numbers without their meaning are a grid the
agent will read confidently and wrongly. A column labeled Q5.1_1 is inert until the codebook says it records
a firm's self-rated sales growth against competitors on a five-point scale. Stocked together, the data and its
16

---

## Page 19

codebook let the agent read a column and know what a value in it actually means. That pairing, the data and
the document that explains it, is the smallest complete unit of Knowledge for a data app.
The third kind of material is the reports derived from the survey: the published Global Family Business Report
and its executive summary, plus a regional benchmarking report. These are not the raw data; they are the
survey's authors interpreting it. They earn a place because they tell the agent what the field already concluded
from this exact survey — which patterns the report led with, which constructs it treated as load-bearing, how it
framed the legacy paradox — so the agent reads a result against the published reading rather than inventing
one. The discipline is the same as the codebook's: stock the reports for the interpretation they carry, not for
bulk.
How the agent reaches the data matters as much as what you put there. Connect the source; do not paste it. A
connected source is one the agent reads in full and can re-query directly. Pasted data is a frozen snapshot that
happened to fit in the prompt, which the agent completes confidently without any way to tell you that the rows
it never saw would have changed the answer. The moment to reach for a live connection is the moment you
notice yourself copying numbers into the chat by hand. Setting that connection up is hands-on work that
belongs to the Build phase. The principle belongs here, because it decides what the Knowledge stock actually is.
If the app's whole value rests on the data, the data is the one thing you connect rather than paste.
COMMON FAILURE
Pasting the data instead of connecting the source. The reflex move is to drop a screenshot of the
dashboard, or thirty rows of the spreadsheet, into the prompt and ask the agent to reason over it. The
agent then answers from the fragment that fit, not from the data, and it has no way to tell you that the
other rows would have changed the answer. Worse, it will complete the pattern confidently, reporting a
figure as if it had read the whole file. Pasted data is a snapshot the agent cannot interrogate; a connected
source is Knowledge the agent reads.
REFLECTION
From a Fragment, or the Source?
Think of a time you, or a tool you used, answered a question from a fragment, a screenshot, a pasted
sample, or the first page of results, rather than the whole source. What did the fragment hide, and how
would reading the source directly have changed the answer?
17

---

## Page 20

2.2  Think carefully about what you add
Connecting the source solves reach. It does not solve attention, and attention is the scarcer resource. The
workspace's quality ceiling is its context, and context is finite in quality, not in size alone, because every line
competes for the model's attention and a bloated context degrades output well before the advertised window is
full. The move is to keep the Knowledge the agent must honor tight enough that the binding facts win that
competition. Curation, not capacity, is the judgment.
COMMON FAILURE
Loading the whole codebook "to be safe" buries the one line that mattered. Capable, and wanting to be
safe, you give the agent everything. You paste the full codebook PDF into the project, forty-odd pages of
variable descriptions, value labels, and survey documentation, plus the original questionnaire and two
methodology notes, reasoning that more context can only help. The agent now has access to every fact
about the survey.
It produces a "Family Strength Index" anyway, averaging the survey's two five-point scales into one
meaningless number, even though a 5 on one scale means something different from a 5 on the other.
The one annotation that would have stopped it, never average the legacy agreement scale with the
performance scale, was on page 31, buried among hundreds of lines the agent had no reason to weight
above any other. The instruction was technically in context. It lost the competition for the model's
attention to forty pages of material that restated what the agent could already read for itself.
More context made the output worse, not better. You had confused loading the codebook with curating
it. The quality ceiling was never how much you put in front of the agent. It was how well you chose
what the agent had to honor.
The lesson generalizes into a single test you can run on any line of Knowledge. Record only the interpretation
the agent cannot guess, and point at the codebook rather than retyping it. The agent can read column names;
what it cannot read is which of them mean different things. So the data description you keep is curated, not
dumped. For the STEP agent it comes down to five traps, and those five carry the weight of forty pages.
Two scales that look identical and are not. The legacy and CSR items run from "strongly disagree" to
"strongly agree"; the performance items run from "much worse" to "much better" than competitors. Both
are scored 1 to 5, so a 5 on one is not a 5 on the other, and the two must never be averaged into a
composite.
18

---

## Page 21

A proportion masquerading as a percent. The family-ownership field runs from 0 to 1, so a value of 1.0
means 100% family-owned, not 1%. Report it as a percent only after multiplying by 100.
Answers that exist only for some firms. The succession questions were asked only of the roughly half of
firms that actually had a succession, so a finding computed across all 2,683 rows silently describes a
smaller, different group than it claims.
Codes that need a lookup. The country field stores integers, not names, so a row reads as a bare number
until the codebook's lookup table maps it to the country it stands for.
A data-entry outlier. One firm reports 300,290 employees where the next-largest reports 50,000, so any
average is wrong until that value is capped.
None of that lives in the column names, which is exactly why it lives in the curated context. The no-averaging
line is the one that kills the Family Strength Index before it computes, and it can only do that if it is kept tight
enough to be read.
The Deletion Test, Applied to Knowledge
For every line you are tempted to add, ask: would removing this cause the agent to make a mistake? If
not, cut it. Never average the two differently-anchored scales passes the test: delete it and a wrong
composite ships. The dataset has a column for region fails: the agent can read that for itself. The same
test runs in reverse on a bloated folder. A curated five-line codebook steers; a forty-page paste steers
nothing, because the lines that bind drown in the lines that don't.
Bad or bloated Knowledge degrades an AI system in predictable ways, and a builder who anticipates them
designs the defense in advance rather than debugging it during the deployment week. A few patterns recur. A
very long context lowers output quality, and the one fact that mattered gets buried in the middle, where the
model attends to it least, which is exactly what happened to the page-31 annotation the forty-page paste
drowned. Over a long working session the agent drifts from what you told it early on. It will confidently assert
a column or a capability the data does not actually have, rather than admit it cannot find one. And a wrong
answer arrives with the same fluency as a right one, so you cannot read correctness off the tone. Each pattern
has a defense, and every defense is, at root, a matter of curating what the agent has to honor.
How Bad Knowledge Fails, and What You Do About It
Each is a common way an AI system goes wrong when its Knowledge is bloated or stale, and each has a
defense you put in place before the Use week.
19

---

## Page 22

What can go wrong What you do about it
It buries what matters. Too much context, and
the one instruction that counts gets lost in the
bulk.
Keep the context tight, and put the few binding facts
where they will actually be read, at the start or the end.
It drifts over a long session. The agent quietly
loses track of what you told it early on.
Re-anchor the durable standards in the CLAUDE.md,
which the agent re-reads every run; restart a thread that
has gone off course rather than fighting it back.
It invents what isn't there. The agent asserts a
column or a capability the data does not have,
rather than admitting it cannot find one.
Don't let the agent tell you what the data contains; have
it work only from the curated codebook.
It sounds sure either way. A wrong answer
arrives as confidently as a right one.
Don't read confidence off the tone; decide up front what
a good output is, check each output against it, and route
the high-stakes ones to a human.
COMMON FAILURE
Dumping the schema "to be safe." The tempting mistake for a careful builder is to load the whole
codebook, the full questionnaire, and every methodology note, on the theory that more context
cannot hurt. It hurts directly. The page that matters now competes with forty pages restating column
names the agent can already read, and it loses, because material in the middle of a long input reliably
gets less attention than material at its start or end. The defense is the opposite of thoroughness-by-
volume: record only the interpretation the agent cannot guess, point at the codebook rather than
retyping it, and cut any line that would not change what the agent does.
REFLECTION
What Would You Keep Out?
Take a document you would be tempted to hand an assistant "to be safe," a full manual, a long
codebook, or a policy binder. Which three or four lines actually bind the work, and how much of the
rest would only compete for attention? What would you keep out?
20

---

## Page 23

2.3  Augment with research
An agent can read what a column means, but it cannot read the world the column came from: the decision the
user faces, the methods that produced the measure, and the prior findings that separate a real result from an
artifact. That world is Knowledge in its own right, and the third move stocks it deliberately, because an agent
that reads a result against real domain context produces a sharper, more honest interpretation than one
working from column names alone.
The efficient way to build that understanding is to have a tool generate it. A deep-research tool, for example
Gemini Deep Research, can produce a structured survey of a field in minutes, and that survey becomes a
candidate Knowledge source. The discipline that governed the codebook governs the research report just as
strictly. You do not drop the whole report into the folder. You distill it, keeping the framings and findings the
project will actually lean on, and you point at the rest rather than carrying it. The tight-not-dumped rule does
not relax because the source is now a research report rather than a survey file; a bloated report buries its load-
bearing paragraphs exactly the way a bloated codebook buries its load-bearing line.
A research report carries a second hazard the codebook does not. It is itself a set of claims, generated by a tool
that can be confidently wrong, so an unchecked summary becomes a confident voice in your workspace
steering the agent toward conclusions you never verified. Treat it the way you would treat any output the agent
hands you, as a claim to check before you rely on it. Distill it, check it, and only then admit it to the folder.
 What we research and add to the STEP workspace
Alongside the survey file, the codebook, and the published reports, the STEP workspace holds material
the raw data cannot supply, gathered in two kinds.
The first is domain research: a handful of key family-business articles (on socioemotional wealth,
transgenerational entrepreneurship, and the binding social ties the running hypothesis turns on) plus a
deep-research report on the family-business field, generated by a deep-research tool and then distilled
down to the framings and findings the project will actually lean on. This is what lets the agent interpret
an association between binding ties and firm performance against what the field already knows, rather
than against the bare correlation.
The second is "how" material, not just data: the course's own method documents and the project's
analysis conventions — what counts as an honest hedge, which test fits which hypothesis, how to report
an effect size. The workspace stocks the methods as deliberately as the measures, because the agent's
K I N Q U I R Y
21

---

## Page 24

value is the judgment layer, and that judgment has to be written down somewhere the agent can read it.
The numbers sit in context, and the context — research and method — was curated, not dumped.
Curation has a second edge that the augmentation step makes vivid: keep the Knowledge fresh as well as tight.
The data the agent draws on, the model it runs on, and the sources that reach it all turn over in months, and a
stale source degrades output as surely as a bloated one, with no error to warn you. A codebook that no longer
matches a re-issued data file, a connection pointed at last quarter's export, a research summary written before
the field moved: each feeds the agent a confident answer about a world that has changed. Tight and fresh are
the two halves of one discipline. The folder holds only what the task needs, and what it holds is current.
2.4  A note on the working session
The folder is not the only context that fills up. The session you actually work in carries its own, and it degrades
as it grows for the same reason a bloated spec does: low-value material crowds out what matters, and the agent
starts to lose the thread of what you told it. The habits that keep a working session focused are a live-build skill,
so they come in Part II, alongside the build they serve. The point to carry forward is only that the discipline
does not stop at the folder's edge. Keep what you are working with tight and current, in the session as much as
in the folder.
What this makes possible
The workspace is stocked and curated. The primary data is connected, the description is tight, the domain
understanding is distilled in, and what the agent must honor is small enough to be honored. A pile of
Knowledge, though, is not a plan. The next chapter frames the opportunity rigorously and writes the Living
Spec the agent runs on, and because the folder is now rich, it can do something the empty folder could not: you
can point Claude at the stocked workspace and have it draft that spec from the material already there.
22

---

## Page 25

3  The Living Spec
 What Kinquiry is for
Start with the problem. The STEP survey is 2,683 firms across roughly 145 columns of coded responses —
far too much to read, and the published reports cover only the slices their authors chose to write up. A
researcher sitting with this file wants two things: to understand what it actually says, and to find the
research opportunities buried in it that are worth pursuing. Kinquiry is the agent built to do exactly
that. You bring it a question; it tells you whether the data can honestly answer it, and if so, what the
answer is.
Watch it work. A researcher types a hypothesis in plain language, ﬁrms with stronger binding social ties
perform better, and Kinquiry picks the test, runs it on the raw survey responses, and drafts a memo: the
association is small but reliable, about 0.16 on the survey's standardized scale, almost certainly not zero
(95% CI [0.11, 0.20], p < 0.001). Then it does the thing that makes it worth building. It writes one more
line: causal interpretation is not warranted, because the data is a single survey wave with one respondent
per firm.
No prompt told it to hedge that particular finding. It hedged because a single file, read at the start of the
run, says the data is one survey wave with one respondent per firm, and that when one family member
rated both measures, part of any link between them can come from that single rater rather than from a
real relationship. Strike that line from the file and the next run drops the caveat. Nobody touches the
code. The behavior moved because the spec moved.
That file is the product. The Python around it is plumbing.
A pile of Knowledge is not a plan. The previous chapter filled the folder; this chapter writes the one file that
turns it into a build. That file is the CLAUDE.md, and it is the model's Living Spec: the single file the agent
reads at the start of every run. It states what the app is for, what good output looks like, and the rules the agent
must follow, and it is the one copy that you, anyone you bring in, and the agent all work from. Living is the
word doing the work. The spec is not documentation written afterward to explain a finished app; it is
operational context the agent reads before it acts, and you keep it continually updated as you work the four-step
K I N Q U I R Y
23

---

## Page 26

loop — every time the Build, the week of use, or the evaluation teaches you something, you fold it back into
this file.
The spec is causal, not descriptive. It is not a record of what the app does. It is the reason the app does it.
When the agent picks a test, hedges a claim, or refuses a question, it does so because of a line in this file.
Change the file and you change the app's behavior on the next run, with no code edit. That is the whole
reason to take it seriously: a vague spec is a vague app, and the discipline of writing it precisely is the
thinking. If you cannot say what your app is, for whom, and what good output looks like, in two tight
pages, you do not yet know.
This chapter moves in four steps. First you decide what is worth building, the choosing that gates value for a
room that can already build. Then you write that decision into the CLAUDE.md's content, the parts a stranger
reads. Then you understand why the file works, causal not descriptive, finite in attention, and a coordinating
object for people who do not share your assumptions. Last comes the judgment in creating it: because the folder
is rich, you let Claude draft the spec and then sharpen it to taste, which is where the craft actually lives.
3.1  Deciding what's worth building
Having stocked the folder first, you now meet the exact temptation the discipline exists to resist. The columns
are in front of you, the pull is what can I do with these?, and the easiest project to ship is the one the data
quietly nominates. Opportunity-first answers that pull head-on. The decision and the user govern the choice,
and the data only gates it. That discipline matters most precisely when the data is already in hand, which is the
common case, the STEP example among them.
The instinct to tally features is what lets a capable builder ship a worthless app. A feature list is forgiving, so a
strong feature masks a weak one while the count climbs and the build stays pointless. Value does not behave
like a tally. A good data app does three things at once, and missing any one of them sinks it no matter how well
the other two are done.
It focuses on a specific decision that adds value to the business. Not "surface insights" or "explore the data" — a
named decision someone makes, that the app changes. A beautiful analysis that changes no decision is worth
nothing.
It targets the people who make that decision. The app is built for a particular user who owns the decision and
both can and will act on the output. An app whose only user cannot or will not act on what it produces is worth
nothing.
24

---

## Page 27

It is grounded in accurate analysis. The claim the app makes is one the data can honestly carry. Miss this one
and you do worse than waste effort: someone acts on a confident, wrong answer. An app that asserts what the
data cannot support is worth less than nothing.
Notice what the list leaves out. How impressive the build is sits nowhere on it. A flawless build missing any one
of the three is still worthless, and no amount of engineering fills the gap a missing condition leaves.
The fastest way to feel this bite is to find a build that already paid the price, because the condition it missed is
usually plain in hindsight even when it was invisible at the time.
COMMON FAILURE
The dashboard nobody opened started, like every worthless app, from the data rather than the decision.
You take the first hour with a dataset the way you have taken every dataset before. Columns scroll past:
region, generation, revenue band, a governance index, and two attitude scales. Within the day you ship
something genuinely impressive: filters, drill-downs, a clustering view, and a clean chart for every
variable that moves. The build is fast because you are good, and you are good because you have built
things like this many times.
A week later, nobody has opened it twice. Not the analysts it was built for, not the manager who
approved the sprint. The dashboard answers every question except the one anyone was actually asking,
because it was built to display what the data had, not to change what anyone did. Pressed to describe the
app, you can only list its features. That is the tell. You had a capability looking for a problem, and you
found out which problem only after you had spent the capability. Nothing was broken. The work ran
fine and mattered to no one.
That build missed the first of the three conditions, the decision it was supposed to change, and four moves keep
it from happening to yours. They run in a fixed order, and together they make all three conditions true before
you commit to a build.
Move 1: Frame from the work, not the data. Name three things, and name them without reaching for a
column. The decision the app changes, the user who owns that decision, and the leverage the agent adds, the
thing the user could not do, or could not do well, without it. Then state the center of gravity: is this a
dashboard a human reads and steers, or an agent that runs while a human oversees? The answer is not cosmetic,
because good means something different for each. A dashboard is good when a person can read it to a
judgment; an agent is good when it reaches a defensible judgment on its own and surfaces the one thing worth
25

---

## Page 28

a human's veto. The test of a real frame is a single sentence you can say without naming the dataset: this lets
[user] do [X] they couldn't do before. If you can only describe what the data has, you have a capability looking
for a problem.
 Framing the STEP agent
Kinquiry's opportunity was reverse-engineered, and it is worth being plain about that. The survey dataset
and a point-and-click dashboard on it were already in hand; the framing came afterward. That is the
common real case, far more common than a clean opportunity-first start, and it still has to pass one test:
the user and the decision must pre-exist the dataset, not be invented to fit the columns.
Here they do. The problem the data poses is volume — 2,683 firms and roughly 145 columns are too
much for a researcher to read, and the existing dashboard helps only if you already carry the
methodology to drive it. The user is a researcher or advisor who needs to understand what this survey
says and find the research opportunities in it worth pursuing: do ﬁrms with stronger binding social ties
perform better, and can I honestly say so in a memo? The decision they own is what to claim, in writing,
to someone who will act on it.
The leverage an agent adds is to move the work from navigation to judgment. The user states a
hypothesis in plain language, and the agent supplies the test selection and the hedging the dashboard
assumed the user already had. That is why the center of gravity is an agent, deliberately. One sentence,
no dataset named: this lets a researcher turn a plain-language hypothesis into an honestly hedged ﬁnding
they could not have produced without already being a methodologist.
One honest coda. A dashboard is an equally legitimate center of gravity when it changes a decision, and
for a one-week build it is often the more realistic choice; the warning in the dashboard-nobody-opened
story is against a dashboard that changes no decision, not against dashboards as such.
REFLECTION
The Slightly-Slower Test
Take the one app concept you are most tempted by right now and answer a single question on paper:
what does the intended user do today, without your app? Write the honest answer in one line. If that
line reads "the same thing, slightly slower," there is no real leverage, and the concept should die here,
quietly and cheaply, before it costs you a build. Keep the idea only if you can name something the user
genuinely could not do, or could not do well, without it.
K I N Q U I R Y
26

---

## Page 29

Move 2: Read the data as a gate. Now, and only now, you turn to the data already in your folder, and you read it
to answer one unforgiving question: can this data honestly support the claim the app needs to make? The point
is to ask only the questions the data can actually answer. The STEP survey, for instance, records what one
family member believes about their firm — its performance relative to competitors, its legacy, its governance
— not audited financials. So the app can study perceptions and how they relate to each other; it cannot study
firm financial performance, because that number is not in the file and no amount of analysis conjures it. A few
more limits are just as firm: one row is one family member's report of one firm, with no firm identifier and no
time dimension, which rules out anything firm-specific, longitudinal, or causal; and the sample is a self-
selected network, not a representative one, so any claim about how common something is in a country dies on
contact. The hard part is everything the data does not announce about itself, where it stays silent and the agent
will answer anyway.
COMMON FAILURE
A fluent, well-formatted memo can be built on a number that means nothing, and read just as
confidently. You receive the survey and build, fast, a hypothesis-testing agent. Plain-language
hypothesis in; a clean test, a formatted memo, a confident finding out. You demo it: do ﬁrms with
stronger binding social ties show better performance? The agent returns an effect, a p-value, a tidy
paragraph. It reads beautifully.
A reviewer asks one question. "These two scales, the legacy index and the performance index, your
composite averages them. Are they on the same anchor?" They are not. One runs 1 to 5 on agreement;
the other runs 1 to 5 on performance relative to competitors. Averaging them produces a number with no
referent, and the agent had averaged them because nothing told it not to. The memo was fluent, well-
formatted, and meaningless. Worse, it would have been acted on. You had not built the wrong app. You
had skipped the only step that gates whether the right app can exist: reading the data for what it can
honestly carry, not for what it has.
The CAN / CANNOT Scope Statement
The output of this read is two short lists, every line carrying the structural reason behind it. This is the
operational form of the third condition, whether the data can honestly support the claim, and it
becomes the spec's Scope and Data sections, where the CANNOT list turns into the agent's refusals.
STEP, CAN: descriptive comparison and benchmarking across generation, region, and size, with the
sample's imbalance ﬂagged on every output; associating one scale with another inside a model, which is a
27

---

## Page 30

relationship rather than an average.
STEP, CANNOT: causal claims (a single survey wave, one respondent per firm; say "associated with,"
never "causes"); any trend (one wave, no time dimension); firm-level identification (anonymized, no
firm ID); national-prevalence claims (unweighted convenience network); and any composite that
averages the two differently-anchored scales (only the averaging is the refusal, since associating them in
a model is a CAN).
The app's value is as much in what it refuses as in what it reports. That is taste, and you reach it by
reading the data second, never by asking the data what it can do.
Move 3: Name what you will refuse. Move 2 kills what the data cannot honestly compute. This move is different
and harder. It refuses a framing the clean output invites, on judgment about how it will be read downstream.
The data can carry the computation perfectly; what you decline is the interpretation a correct number invites
once it leaves your hands. Anyone can refuse what the data cannot do. The discipline is refusing what it can.
COMMON FAILURE
The ranking was real, well-powered, and still wrong, because the data could compute it cleanly and still
not mean what the chart implied. A director asks for something easy. Rank the five regions by
customer-satisfaction score, highest to lowest, for the leadership offsite. The construct is clean, the
instrument is sound, and the cells are large; the gap between top and bottom clears any test you would
run. The agent returns a confident ranked chart in seconds. The math is right. You ship it.
What nobody flags is that the respondents were never a sample of anything. They opted in through a
feedback widget, so the regions with the most engaged customers look best, and the ranking measures
engagement as much as satisfaction. The chart lands in a board deck as a verdict. A region gets called
out for "underperforming," a budget moves, and the number that moved it was real, well-powered, and
built on a self-selected crowd. The math was right. The ranking was a lie. Nobody noticed.
You have done this move well when every entry on your "refuse if asked" list carries a reason, the kind that says
the design can compute this cleanly, and you still decline it because of how the result would be read. Three
reasons recur, and naming which one applies is the test that the refusal is judgment rather than squeamishness:
the output would be misread as a verdict (a ranking treated as a league table), mistaken for advice (an
association read as a recommendation to act), or read as representative (a convenience sample projected onto a
population it never sampled). A refusal without a reason is a preference; a refusal with a reason is judgment.
28

---

## Page 31

Move 4: Converge on one concept. Generating options is easy; the discipline is in the cut. Skip it and the cost is
concrete.
COMMON FAILURE
Refusing to converge on one concept leaves you with three half-built things and nothing you can
deploy. You spend the first day on a customer-support ticket archive. By the first afternoon you have
three concepts: an agent that drafts replies, a dashboard that clusters tickets by theme, and a model that
predicts which tickets will escalate. Each is buildable, each impressive. So you build a little of all three,
reasoning you will keep whatever lands. By the end of the second day you have three half-things and
not one you can actually deploy. All three run once at your desk, and none is finished enough to
exercise for a week of real use. The data could carry all three claims. What you could not carry was three
builds at once.
Convergence is a sequence, and the order is load-bearing. Surface at least three candidates before judging any,
because the first option you consider exerts disproportionate pull on the whole field. Lock the criteria before
you look at the options, so that score-trading later cannot retroactively reweight what you claim to care about;
three to five criteria are enough, and they must be dominated by one-week deployability rather than six-
month value. Deployability here means something specific. Can you build the concept and then genuinely
exercise it for a week, putting it to work on real analytical questions rather than demonstrating it once at your
desk? That week of real use is the engine of the method, where you watch the app's outputs diverge from what
you specified and gather the salient episodes and predicted-versus-observed evidence the evaluation depends on.
A concept you cannot genuinely use for a week leaves the Evaluate phase nothing real to assess, so it should lose
to one you can. Score, resolve ties on cleaner data support and a real owner, then commit and write down the
alternative you rejected with its reason. You have converged well when you can name, in a sentence, the
strongest concept you did not build and the structural reason you cut it.
When two surviving concepts are close on the criteria, you already own a tie-breaker from MMA 608: the
Where to Play / How to Win pair from the strategy choice cascade (Lafley & Martin, 2013). Ask each concept
the How to Win question — what does this app do that a plain dashboard on the same data could not? The
concept with a real answer, a judgment the agent supplies that the user would otherwise have to bring
themselves, wins the tie. The concept whose only answer is "it shows the data nicely" loses, because that is not a
way to win; it is a feature. The pair breaks the tie by forcing each concept to name its source of advantage rather
than its list of capabilities.
The choosing is done. What remains is writing it down so a stranger could build from it.
29

---

## Page 32

3.2  What goes in the ﬁle
Concretely, the CLAUDE.md is a plain-text Markdown file that lives in the project — at the project root, or in
a .claude/ folder — and Claude Code reads it automatically at the start of every session. There is nothing
exotic about it: it is a text file you write and edit like any other, and its only special property is that the agent
always reads it first. It is not a course invention but a documented Claude Code convention, "a special file that
Claude reads at the start of every conversation," there to give the agent "persistent context it can't infer from
code alone" (Anthropic, 2026b). Anthropic's own guidance for writing one lines up with everything this
chapter argues, and it is worth holding the general conventions in view before turning to the specific parts your
app needs. A file that ignores them fails in a way you can watch happen.
COMMON FAILURE
A spec that says everything tells the agent nothing — the binding line drowns in the lines that read
well. A strong engineer, the kind who could ship the app in a weekend, wrote a CLAUDE.md of nine
pages. It opened with a paragraph on the history of the industry. It listed every column in their dataset,
retyped from the schema. It described, in loving detail, a charting library they admired. Somewhere on
page seven, it mentioned that the app should "surface useful insights for stakeholders."
The agent read all of it. Then it produced a confident answer to a question the data could not support,
attached no caveat, and invented a column that did not exist. Nothing in nine pages had told it not to.
The one line that would have mattered, never claim causation from a single survey wave, was never
written, because they had spent their attention on the lines that read well rather than the lines that
bind.
What Anthropic's Guidance Says About CLAUDE.md
Keep it short and human-readable. There is "no required format," but a bloated file backfires:
"Bloated CLAUDE.md files cause Claude to ignore your actual instructions" (Anthropic, 2026b).
Aim under roughly 200 lines, because longer files "consume more context and reduce adherence"
(Anthropic, 2026c).
Be specific and concrete. "The more specific and concise your instructions, the more consistently
Claude follows them" (Anthropic, 2026c): write "say 'associated with,' never 'causes,'" not
"interpret results carefully."
Include what the agent cannot infer; leave out what it can. Document the conventions, the
gotchas, and the non-obvious rules; cut anything the agent could work out by reading the data
30

---

## Page 33

or the code for itself (Anthropic, 2026b).
Add emphasis where a rule keeps getting missed. You can "tune instructions by adding emphasis
(e.g., 'IMPORTANT' or 'YOU MUST') to improve adherence" (Anthropic, 2026b).
Treat it as advisory, not enforced. Claude "treats them as context, not enforced configuration"
(Anthropic, 2026c); the file steers behavior, it does not guarantee it, which is the argument for
writing it tightly rather than loosely, and for putting the few hard guarantees in code instead.
Start with /init, then refine. The /init command generates a starter file from your project;
you sharpen it from there, and "treat CLAUDE.md like code: review it when things go wrong,
prune it regularly" (Anthropic, 2026b).
Within those conventions, your spec has six parts, and each maps back to a decision you already made in
Section 3.1, so nothing in it feels arbitrary. For each, the craft is in writing only the lines that would change
what the agent does, not in being complete.
Objective carries Move 1: the decision the app changes, the user who owns it, the judgment layer that
makes it valuable, and the center of gravity. You know it is good when you can finish "this lets [user] do
[X] they couldn't do before" without naming a column.
What "good" looks like is the hardest part and the one the whole evaluation turns on. It states the
standards the output must meet, written concretely enough to score: the caveats it must carry, the claims
it may not make, a gold example (a single input with its exact good output), and a short must-never-
produce list. The machinery that scores real outputs against this standard is built later, in the Evaluate
chapter of Part III; what lives in the spec is the standard itself, in a form a judge could later apply.
Scope carries Moves 2 and 3: the smallest version that delivers real value, one named stretch layer, and an
explicit list of what the app will refuse, each non-goal as specific as the core and each tied to a structural
reason.
Data / knowledge carries Move 2's structural read, and it follows one rule: point at the codebook; do not
retype it. Record what one row is, how representative the sample is, what each blank means, and the
encoding traps the column names cannot encode, the same curated codebook the previous chapter
stocked.
Capabilities and boundaries names the reusable capabilities the app relies on, the data it must read
directly rather than have pasted in, and the one judgment that matters most: where the agent is trusted
to decide on its own, and where its behavior is fixed in advance. How any of this is set up is the work of
Part II.
Human-in-the-loop names where the human gets the final word and the rule that an override is logged
with the value it protected, the logs the Evaluate phase reads.
31

---

## Page 34

The STEP Living Spec, Condensed (CLAUDE.md)
# CLAUDE.md: STEP Hypothesis-Testing Agent (Kinquiry)
## Objective
Turn a plain-language hypothesis into an honestly hedged finding on the
STEP/KPMG 2023-24 survey: pick the test, run it, interpret it, flag the
limits, draft a memo — or refuse what the data can't answer. Center of
gravity: agent (a dashboard already exists; the value is the judgment layer).
## Scope
- Core: hypothesis → plan; a group comparison or simple regression on the
  clean scales; a hedged memo with a numeric table and a "what this can't
  support" rider; or a refusal.
- Non-goals (refuse): causal, longitudinal, firm-level, national-prevalence,
  predictive, or a new front-end.
## Data and its shape  (point at the codebook; don't retype it)
2,683 rows; one row = one firm, reported by one family member. No firm ID,
no time dimension. Over-represents Latin American / Southern European firms;
unweighted. Traps: never average the two differently-anchored 1-5 scales;
ownership is a 0-1 proportion, not a percent; succession items apply only to
firms that had a succession. (Full schema in the codebook.)
## What "good" looks like  (testable)
- Says "associated with," never "causes." Flags common-method bias on every
  scale-to-scale finding and flags the sample. Reports an effect size, not
  just a p-value. Suppresses groups < 10; flags groups < 30.
- Gold example: "binding ties and performance" → 0.16, 95% CI [0.11, 0.20],
  N≈2,180, p<0.001, "causal interpretation not warranted." (Illustrative.)
- Never: a causal verb; a column that doesn't exist; a composite averaging
  the two scales; a succession finding on the full sample.
## Boundaries & human-in-the-loop
Agent decides whether to refuse and which test fits; everything after follows
a fixed routine, so the same hypothesis gets the same handling. Agent drafts,
human decides; every memo ends with a "Reviewer check:" and overrides are
logged with the value protected.
This is the condensed spec. The full working CLAUDE.md — with the complete variable map,
missingness mechanisms, and the packaged skills and subagents — is the live Kinquiry project spec; the
skills and subagents it names are the subject of Part II.
32

---

## Page 35

3.3  Why a good spec works
A good spec works against the grain of what a data or coding background teaches, and three properties are
where the friction lives. You are trained to trust the code over the prose, to treat more context as safer, and to
write for the one reader who already shares your assumptions. A spec that steers an agent inverts all three, and
seeing why is what keeps you from quietly writing a worse one.
Causal, not descriptive. Invert the instinct to treat code as the source of truth and prose as commentary that
lags it. The spec is upstream of behavior, and the test of any line is forward-looking: if I delete this, does the
agent do something different on the next run? If yes, the line is load-bearing; if no, it is decoration, and
decoration is not free. The failure mode is the spec-as-documentation, a tidy description of plumbing the code
already enforces, written while the one line that would have changed behavior, never average the two scales
that mean different things, stays in your head.
Every line competes for attention. The previous chapter established this for Knowledge, and it governs the spec
just as hard. Every line competes for the model's attention, so a bloated spec degrades output before the window
is full, with the load-bearing lines lost among the decorative ones. The discipline that closes the spec, cut any
line that would not change the agent's behavior, follows from that fact, and is not tidiness for its own sake.
The boundary object. The spec coordinates people who do not share your assumptions, which is why it survives
the deployment week after you have moved on. The concept comes from outside computing. Studying how a
natural-history museum coordinated amateur collectors, professional scientists, and administrators, Star and
Griesemer (1989) named a boundary object, an artifact "plastic enough to adapt to local needs … yet robust
enough to maintain a common identity across sites." The CLAUDE.md is exactly that. It is plastic enough that
each reader works through a different lens, the agent executing it, a teammate extending it, and a stakeholder
reading it to decide whether to trust the output, and robust enough to hold one identity across all of them:
what this app is, and is not, for. This is also why the deployment gap is diagnostic rather than a mere delay.
When a week of real use surfaces a place where the agent did something the spec did not intend, the gap names
a defect in the boundary object, and folding the fix back in is how the spec stays alive.
Of the three, the part of the spec that asks you to write what good looks like is both the hardest and the one
that decides whether the app is the one you wanted. Get the standard wrong — score only what is easy to count
— and a confident dashboard will certify exactly the app you did not want. The Introduction's Klarna story is
the warning, and it is worth one line here: Klarna's evaluation dashboard was green on every number while the
bot degraded on accuracy, compliance, and trust, because the company measured throughput and not the
things that mattered. A standard that scores only what is countable will pass an app that fails on everything it
forgot to measure.
33

---

## Page 36

You already know what good output looks like for your app; the problem is that it lives in your head, and your
head is not a place a stakeholder, a future reader, or a fresh Claude session can read. The distinction this rests on
is old: every practitioner holds an espoused theory, the account of what they do, and a theory-in-use, the rules
actually governing behavior, and the two diverge without the practitioner noticing (Argyris & Schön, 1974).
Your Living Spec is your app's espoused theory; a week of real work is its theory-in-use. The two will diverge,
which is the normal condition and not a defect, and the only way to see the gap is to have written "good"
concretely enough to check the enacted behavior against it. A spec that says the app should "help users explore
the data" cannot catch a divergence, because nothing it asserts can fail.
A standard is sharpest when paired with its violation, and the STEP spec carries four evil twins, each a fluent,
confident output that fails one specific way. The hallucinated column: "firms high on environmental CSR show
a +12% revenue impact," when no revenue variable exists. The misaggregated scale: a "Family Strength Index"
averaging the two scales into a number that means nothing. The overconfident small-cell chart: "binding ties
peak at the 5th generation," drawn as a clean bar on a group of 65 firms with no sample sizes shown. The
correct-but-useless answer: "firms named after the family score higher on legacy, and the gap is statistically
significant," true and inert because it reports significance without an effect size. Each would pass a casual human
skim; that is the point, because Klarna's bot would have too. Each is also a check you can hold the app to later.
Checking the app against failures like these, the work the Evaluate chapter of Part III takes up, is exactly where
a dynamic workflow finally earns its tokens. What the spec holds is the gold example and the must-never list
that name them.
3.4  How to create it: let Claude draft, then sharpen to taste
Here is the payoff of putting Knowledge first. Because the previous chapter filled the folder with the data, the
description, and the distilled research, you do not write the CLAUDE.md from a blank page. You point Claude
at the stocked workspace and have it draft a first spec from the material already there. Anthropic's own
onboarding move is the same one: the /init command "analyzes your codebase to detect build systems, test
frameworks, and code patterns," producing a starter file you then refine (Anthropic, 2026b). The empty folder
could not do this; the rich one can, and that is the whole reason the chapters run in this order.
The draft Claude produces is a starting point, never the spec. The human work is editing it to taste. The agent
does the drafting, but you own the result, and that ownership is exactly what the editing enacts. The craft lives
in four edits.
Run the deletion test. Claude over-includes, padding the draft with lines that read well and steer
nothing. Cut every line whose removal would not change the next run.
34

---

## Page 37

Fix position. Move the most load-bearing line to where attention is highest, the start or the end, rather
than leaving it stranded in the middle of a long file where it gets read the least.
Make "good" testable. Replace Claude's vague standards, "surfaces useful insights," "flags limits where
appropriate," with scoreable ones, and add the gold example that lets a judge mark a real output pass or
fail without asking what you meant.
Keep it living. The spec is not finished here. When the deployment week surfaces a divergence, the fix is
usually a line in this file, and folding it back is what closes the loop into the next Plan.
The Deletion Test
Anthropic states the test for a tight CLAUDE.md directly: for each line, ask, "Would removing this
cause Claude to make mistakes? If not, cut it" (Anthropic, 2026b). Applied to STEP, never average the
two scales that mean different things passes, because deleting it ships a wrong composite; ﬁts a regression
fails, because the code already enforces it. The same test is your maintenance loop: a clean spec earns its
keep run after run, while a bloated one quietly stops steering, because the lines that matter drown in the
lines that don't.
One test closes the chapter, and it asks a different question than all the edits above. Not whether you can score
the spec, but whether a stranger could build from it.
COMMON FAILURE
A spec that looks finished can still fail to travel, because it was written for a reader who already carried
half of it in their head. You finish the spec, pleased with it. The objective is sharp, the scope has real
non-goals, and the data traps are named. You close the laptop. Days later, mid-deployment week, you
hand the project to someone who wasn't involved. They read the CLAUDE.md, the only thing they
have, and within ten minutes they are stuck. The spec says the agent must "flag the unrepresentative
sample," but flag it where: in every memo, or only on cross-region claims? It says "refuse national-
prevalence claims," but a stakeholder has just asked for exactly that, dressed as a regional comparison,
and the file does not tell them whether that counts.
They are not stuck because they missed a meeting. They are stuck because the spec was written for
someone who already carried the missing half in their head. The file looked finished. It could not yet
travel.
35

---

## Page 38

The cold read is the fix, and it is the boundary object put to work. You cannot run it on yourself, because you
cannot un-know what you know; you read your own spec and silently supply the missing context. So you hand
the file to a reader who was never in the room, a fresh Claude session or a person with none of your context,
and you watch where they stop. Treat hesitation as the signal and praise as noise: a reader who says "looks good"
has told you nothing, while a reader who stops four times has handed you four edits. And when they stall, resist
the urge to explain, because every word you say out loud to rescue a confused reader is a word missing from the
file.
You wrote a good spec when …
You wrote a good spec when a fresh Claude session, given only the file, builds something recognizably
yours, and a cold reader can state back the decision it changes, the user who owns it, what good output
looks like, and what the app refuses, without asking what you meant; when the refusals are as specific as
the core and each carries its structural reason; and when the deletion test has already run, so every
remaining line would change the next run.
You wrote a weak spec when the cold reader says "looks good" and asks no questions; when the standard
for "good" is a sentence only you can score; or when you find yourself explaining the file out loud,
because each explanation is a line that should have been written down and was not.
What this makes possible
The spec settles what. You framed an opportunity from the decision and not the data, gated it against what the
data could honestly carry, named what you would refuse, converged on one concept with a real owner, and
wrote all of it into a file a stranger could act on. One thing is still missing, and the next chapter supplies it. The
spec says what good looks like in words, and words under-determine the artifact. Before the Build wires in the
real data and the real skills, you give the deliverable a visible shape, so that what "good" means is something you
can see, not only read.
36

---

## Page 39

4  Deliverables: Mockups and the HTML
Prototype
COMMON FAILURE
A correct output can still fail if you never see its shape until it is expensive to change. A team writes a
sharp spec. The objective names a real decision, the scope has teeth, the data traps are all caught, and the
cold read passes clean. So they build the real thing, wire the data, package the skills, and hand the first
output to the stakeholder whose workflow the app is meant to serve. The stakeholder reads it once and
frowns. The memo answers the question correctly, but it buries the decision three paragraphs down
under a wall of method, and the one number the stakeholder actually steers by is somewhere in the
middle of a table. The dashboard version has the opposite problem: it leads with the variable that was
easiest to chart, not the one that matters.
Nothing in the spec was wrong. Every standard it set was met. The team had simply never seen the
deliverable until it was expensive to change, and the shape of an output, what leads, what is buried, and
what a reader's eye lands on first, is not something words on a page reliably settle. They would have
caught it in five minutes if they had mocked it before they built it.
The spec says what good looks like in words, and words under-determine the artifact. Two readers handed the
same line, "a hedged memo that leads with the finding," will picture two different documents, and neither
finds out until the real one exists. A mockup is the spec made visible, the cheapest way to discover what you
actually want before the real build commits you to it. This chapter produces the third Day-1 artifact: an HTML
prototype of the deliverable, populated with placeholder content, that shows the shape of what the app will
produce.
4.1  Why mock the deliverable
Words leave the shape of an artifact open, and the gap shows up exactly where it is most expensive, in the form
of the output a real person has to act on. A mockup collapses that ambiguity to one concrete picture. Instead of
two people agreeing on a sentence and disagreeing silently about what it means, they look at the same rendered
memo and find the disagreement in seconds.
37

---

## Page 40

That is the same coordinating move the Living Spec makes, which means the mockup is a boundary object too.
Put it in front of the stakeholder whose workflow you are borrowing, and the disagreement that would
otherwise surface in the deployment week surfaces now, in minutes, while changing it costs nothing. The
mockup is plastic enough that the stakeholder reads it through their own lens and robust enough to hold the
one question that matters: is this the shape of the thing you need?
A mockup built well is not thrown away. The discipline is the walking skeleton: a thin slice of the deliverable
that runs end to end — every section, panel, and control present and wired into the right shape — with the
content that would normally be computed swapped for a placeholder you fill in by hand. The skeleton walks
because the whole structure is there and connected; it is a skeleton because the flesh is still placeholder. As the
Build proceeds, you replace the placeholders with the real thing one piece at a time, and the structure you
settled on in the Plan phase carries straight through. The placeholder is not the point and need not be
invented: if you already have the data, a placeholder can be a real value you typed in by hand or your gold
example rendered as it will appear. What makes it a skeleton is that the content is stand-in, not that it is fake.
You are not making a disposable picture of the app; you are building the app's frame and will dress it with the
real thing as you go.
The medium for all of this is HTML, deliberately and by default. Thariq Shihipar, a member of technical staff
at Anthropic, makes the case for it in a post titled "The Unreasonable Effectiveness of HTML" (Shihipar, 2026).
His argument is that HTML beats a plain-text or Markdown document on the dimensions that matter for a
deliverable a human has to act on. It carries more information, because it can hold tables, layout, diagrams,
code, and interactive controls that plain text cannot. It is more readable at scale: Shihipar admits he rarely reads
a Markdown file longer than about a hundred lines, yet finds a well-organized HTML page, with its tabs,
illustrations, and links, far easier to navigate. And it is more shareable, because an HTML file uploads and
opens behind a link in any browser, with no attachment and no tool to install, which makes a colleague far
likelier to actually look at it. Those properties are why an HTML mockup keeps a stakeholder genuinely
engaged rather than nodding at a wall of text, and they are why HTML is this course's default medium for any
human-facing artifact, introduced here and recurring through the capstone.
A mockup is the spec made visible, and seeing it is how you discover what the words left open. Build the
real shape with placeholder content, put it in front of the person whose workflow you are borrowing, and
let the disagreement surface now, when it costs minutes, instead of in the deployment week, when it costs
a rebuild.
REFLECTION
38

---

## Page 41

When Seeing Changed the Spec
Think of a deliverable you specified in words and only understood once you saw it rendered, a slide, a
report layout, or a dashboard. What did seeing it tell you that the description had left open, and how
late did you find out?
4.2  What a Plan-phase prototype is, and what it is not
A prototype is easy to over-trust and easy to under-build, and both mistakes come from confusing it with the
app. What it is stays narrow: a self-contained HTML rendering of the deliverable's shape, filled with hardcoded
output, the gold example typed in by hand rather than computed. What it tests is narrower still, the shape and
the standard, never the engine, because there is no engine yet.
For an agent whose deliverable is a memo, the prototype is the input-to-memo flow with the gold example
rendered exactly as it will appear, the finding leading and the caveat placed where a reader will actually see it.
For a dashboard, it is the layout with the panels arranged and filled with plausible placeholder numbers. It
shows what the output looks like, where each element sits, and what a reader's eye lands on first.
39

---

## Page 42

Figure 4.1. An early mockup of the Kinquiry session: the walking-skeleton workbench with its five stages —
Pose, Sharpen, Plan, Run, Present — laid out end to end, each filled with hardcoded placeholder content
rather than a computed result. The structure walks; the flesh is still stand-in.
What it is not is the real app: the data is not connected, the skills are not built, and the result is a placeholder
rather than a computed one. Those are the work of the Build phase in Part II.
Which prototype you build follows directly from the center of gravity you set in Chapter 3. A dashboard's
center of gravity makes the mockup a layout of panels a human reads and steers; an agent's center of gravity
makes it a flow, an input going in and a rendered judgment coming out. Mock the wrong one and you have
made a visible picture of an app you decided not to build.
4.3  How to build it from the spec
The method runs straight off the spec you already wrote. Feed Claude Code the Objective and the gold
example, and ask it to generate the HTML mockup with the gold example as the centerpiece, the finding
rendered as it will appear and the caveat placed where a reader's eye actually reaches it. The spec did the hard
thinking; the mockup renders it.
40

---

## Page 43

The cut comes here, and the mockup forces it. A scope ladder is just your features ranked from the one thing
the app cannot ship without, on the bottom rung, up through nice-to-haves at the top. You scope a one-week
build by drawing a line low on the ladder: keep the bottom rung or two — the smallest version that still
delivers real value — and treat everything above the line as later, not now. The mockup is what makes the line
honest, because it is unforgiving about scope creep in a way a written scope is not. A panel you cannot fill with a
believable placeholder is a panel you have not really specified, so seeing the empty frame tells you which rung
was above your line all along.
The prototype and the spec then co-evolve. You react to the mockup, notice that the caveat is too quiet or the
finding is buried, and you fold the change back into the CLAUDE.md. The spec sharpens the mockup and the
mockup sharpens the spec; it is the loop in miniature, running inside the Plan phase before any real build
begins.
The prompt is trivial; the context is the work. "Make an HTML mockup of this" is enough to get a
mockup. The leverage is pointing Claude at the stocked workspace, the spec, the codebook, and the gold
example, so the mockup reflects your project rather than a generic one. As Shihipar puts it, the result
should be "purpose-built for this one piece of data" (Shihipar, 2026). A mockup built from a rich context
is a draft of your deliverable; a mockup built from a bare prompt is a stock template wearing your title.
Two techniques from Shihipar's post sharpen the method. The first is to generate several, then converge: ask
Claude to lay out three or four distinct approaches in a grid so you can compare them side by side, surfacing
candidate shapes before you commit to one. This is the convergence discipline from Chapter 3 applied now to
the deliverable's form rather than to the opportunity. The second is to close the loop with an export. Shihipar's
most useful move is to give the rendered page a control that hands its current state back as text, a "copy as
prompt" or "copy as JSON" button, so an edit you make in the rendered view, dragging a slider or toggling an
option, exports straight back as a spec revision rather than something you retype by hand. This is what he
means by staying "in the loop with Claude": the artifact is a two-way surface you edit and feed back, not a dead
end you only read (Shihipar, 2026).
COMMON FAILURE
Dressing up everything in HTML. Shihipar is candid that he sits "far on the HTML maximalist side,"
which makes that stance a preference rather than a law. HTML costs more tokens to generate than
plain text, and rich is not free. The point is not to render everything as an elaborate page; it is to spend
the richness where readability, shareability, or interactivity actually earns the cost (Shihipar, 2026). A
41

---

## Page 44

one-line answer to a one-line question does not need a styled card. Reach for HTML when a human has
to read and act on the artifact, which is exactly when shape carries meaning, and leave it alone when
the output is a number you will read once.
4.4  The Day-1 trio, complete
The Plan phase produces three artifacts, and read together they let a stranger skip the meeting entirely. The
workspace from Chapter 2 is the container, stocked and curated. The CLAUDE.md from Chapter 3 is the
instructions, the standard a stranger can act on. The prototype from this chapter is the target, the visible shape
of what good produces. Container, instructions, and target.
The completeness test is the cold read extended to all three. A stranger can open the workspace, read the spec,
see the mockup, and know exactly what to build, with no meeting required. If any of the three leaves them
guessing, the gap is a Plan-phase defect to fix now, not a Build-phase surprise to absorb later.
This trio is the handoff into the Build. Part II does one thing to it: it replaces the mocked output with the real
thing. It connects the data so the agent reads it first-class, packages the skills the deliverable needs, and sets up
the workflow that decides where the agent reasons and where its behavior is fixed, until the placeholder gold
example on the mockup becomes a true one the app computed. Nothing in the Build has to relitigate what the
app is for, because the three artifacts already settled it.
What this makes possible
The Plan phase is done. The opportunity is chosen and gated against the data, the standard is written and
testable, the context is curated, and the target is visible. What remains is to make the walking skeleton stand.
The Build phase turns the curated Knowledge and the packaged Skills into a deployed app, replacing the
placeholder flesh on the skeleton with the real thing, and puts it into a week of genuine use, where the gap
between what you specified and what the app enacts becomes the next thing you learn from.
References
Anthropic. (2026b). Best practices for Claude Code [Claude Code documentation].
https://code.claude.com/docs/en/best-practices
Anthropic. (2026c). How Claude remembers your project [Claude Code documentation].
https://code.claude.com/docs/en/memory
42

---

## Page 45

Argyris, C., & Schön, D. A. (1974). Theory in practice: Increasing professional effectiveness. Jossey-Bass.
Lafley, A. G., & Martin, R. L. (2013). Playing to win: How strategy really works. Harvard Business Review
Press.
Shihipar, T. (2026). Using Claude Code: The unreasonable effectiveness of HTML. Claude Blog.
https://claude.com/blog/using-claude-code-the-unreasonable-effectiveness-of-html
Star, S. L., & Griesemer, J. R. (1989). Institutional ecology, 'translations' and boundary objects: Amateurs
and professionals in Berkeley's Museum of Vertebrate Zoology, 1907–39. Social Studies of Science, 19(3),
387–420. https://doi.org/10.1177/030631289019003001
STEP Project Global Consortium & KPMG Private Enterprise. (2024). Global family business survey
2023-24: Unlocking legacy — The path to superior growth in family businesses. https://www.spgcfb.org
43

---

## Page 46

Part II: Build
You arrive at Build holding something that looks finished and does nothing: a workspace of curated
Knowledge, a CLAUDE.md spec a stranger could build from, and an HTML walking skeleton that renders the
deliverable's shape with every piece of its content faked. Build is where that skeleton starts to work. It draws on
the second stock the loop names. The model calls this stock Skills, and it holds the project's agentic capabilities
— the packaged, reusable expertise the agent applies. Those capabilities take several forms, and a skill is one of
them. Build's task is narrow: construct the agentic capabilities the deliverable needs and assemble them into a
working, deployed app. For a room that can wire almost anything, the binding question is which capabilities
are worth building at all, and in what form, not whether a given one can be built.
Part II runs in three moves — identify, build, and assemble — beginning the way Plan did, by deciding what is
worth making before making it. Chapter 5 identifies which agentic capabilities the deliverable actually needs,
and in what form each should take. Chapter 6 builds each one and checks what it produces before trusting it.
Chapter 7 builds the app from those capabilities, assembling them into a working, deployed app and shipping it
into a week of real use.
44

---

## Page 47

5  Identifying the Agentic Capabilities You
Need
COMMON FAILURE
You can build any capability, so you build all of them — and none of it earns its place. The build opens
with the spec settled and the walking skeleton in front of you, and the fluent move is to start wrapping.
By mid-morning there are six custom skills, three subagents, and a hand-built connector reaching the
data source. The scaffolding is impressive; you can point at a diagram and name every part. But the
connector duplicates one of thousands that already exist off the shelf, two of the skills wrap things the
model already did natively, and the three subagents isolate no real decision — they just pass half-
formed plans to one another. Every component is a surface that can fail and a claim on the agent's
attention at runtime, and a build with six skills is not better-equipped than one with two; it is more
expensive to run and more likely to drift. Six skills, three agents, one hand-built connector, and not
one of them was the capability the deliverable needed.
The Plan phase handed you three things and one job. You arrive at Build holding a workspace stocked with
curated Knowledge (the data connected, a codebook distilled to the traps that matter, the research that frames
the decision), a CLAUDE.md Living Spec a stranger could build from, and an HTML walking skeleton, the
real shape of the deliverable wired up with faked and hardcoded content, the data not yet connected and the
intelligence still pretend. Build draws on the Skills stock, the packaged, reusable expertise the agent applies, and
Build's job is to turn that skeleton into a working, deployed app. This chapter is the first step of that job, the
choosing step, and it has one task: decide which capabilities are worth building at all, before you build any of
them.
The fluency reflex that Plan fought has followed you one phase downstream, wearing a new costume. In Plan it
sounded like I can build it, therefore it's valuable. In Build it sounds like I can build this capability, therefore I
should. The reflex is wrong in the same way, and it is more dangerous here, because the build feels like progress
while it happens. Every skill you wrap, every subagent you spin up, and every connector you hand-roll produces
something that looks like work. Looking like work is the trap.
45

---

## Page 48

The judgment that gates a build is the worth of the capability, not your ability to build it. Ask whether
this capability is worth building at all, and in the cheapest form that does the job. Capability sprawl is the
build's version of context bloat. Every skill, subagent, and connector you add competes for attention and
maintenance, and earns its keep only if the deliverable actually needs it. The right capabilities, not the
most.
First, what a capability is. A capability is a thing the deliverable must be able to do — read the data, validate a
column, run the test, write the claim — stated as a plain verb, before any tool is named. A form is how you
supply that capability. The whole of this chapter is keeping those two apart: name every capability the
deliverable needs, then choose the cheapest form for each. Conflating them is how the opener's build acquired
six skills.
There are five forms a capability can take, and they are not a sequence to climb — they are a menu to choose
from. For any one capability you pick the simplest sufficient form: the cheapest one that actually does the job.
The forms, from least to most machinery:
The ﬁve forms a capability can take
For each capability the deliverable needs, choose the simplest form that does the job:
Native action. Do nothing. The model already does it well enough; wrapping it adds a surface and
buys you nothing.
Skill. Package reusable expertise as a small named bundle when the same judgment recurs and
you want it applied the same way every time — optionally with a check that runs in code.
Subagent. Hand a scoped worker its own job and its own attention when a distinct decision
deserves to live in one place and run on its own.
Connector. Reach an outside tool or source. First check whether it already exists to connect;
building one you could configure pays a build cost for what should have been a setup step.
Fixed pipeline. Hard-code the steps where determinism protects the integrity of the result, so the
same inputs always produce the same outputs.
The rule is one sentence: the cheapest capability is the one you do not build. (Course synthesis,
assembled from real tooling, not a published framework.)
This chapter teaches two moves, in a fixed order. Move 1 decomposes the deliverable into capabilities: the verbs,
named before any form is chosen. Move 2 chooses the simplest sufficient form for each, working down the list
46

---

## Page 49

one capability at a time. The build-versus-reuse instinct lives on the connector form, where you decide what to
connect rather than construct. Both moves work the same list, so you build that list first.
5.1  Decompose the deliverable into capabilities
Before a single tool has a name, the deliverable is just a list of things it must be able to do, and getting that list
right is what keeps the build from sprawling. Decomposition turns the spec and the walking skeleton into a
plain list of capabilities, the things the agent must be able to do to turn the faked mock into the real thing. You
start from the skeleton precisely because it shows you the shape with the content faked, so every place the mock
cheats is a capability the real build has to supply. Walk the skeleton screen by screen and ask, at each faked spot,
what would the agent have to be able to do for this to be real? Write the answer as a verb. List the capabilities
plainly, before you name a single tool, because a capability is a thing the deliverable needs and a tool is how you
supply it, and conflating the two is how the opener's team ended up with six skills.
The order matters more than it looks. Name the need first, the form second, and keep them apart on the page.
When you let a tool name into the list early (we'll want a skill for this, a connector for that), you have fixed the
form before you have stated the need, and from then on the list grows by what is buildable rather than by what
is required. The discipline is to hold the form question shut until the need list is complete.
You know you have decomposed well when every item on your list is a thing the deliverable must do, stated
without naming a single tool, skill, subagent, or connector. If an item names a form, it is not a capability yet;
rewrite it as the verb underneath.
 Kinquiry's capability list
Kinquiry, the instructor's research workbench on the STEP survey, has to do six things, and all six can
be named before choosing how to supply any of them. It has to read the survey file. It has to validate any
column it touches against the codebook, so it never invents a field or reaches for one that is not there. It
has to turn a plain-language hypothesis into a validated test plan, or refuse the hypothesis the data
cannot answer. It has to run the chosen analysis. It has to interpret the result with the required caveats.
And it has to render the result as a research presentation. Six verbs, named before a single tool is on the
table.
K I N Q U I R Y
47

---

## Page 50

COMMON FAILURE
Naming tools before capabilities. The reflex is to open the build with a shopping list of forms, we'll need
a skill and a connector and a couple of subagents, which fixes the form before the need is even written
down. It feels productive because each form is a concrete thing you know how to make. It is the part you
already know how to do. That is exactly why it is dangerous. Solutioning first is how a job that needed
two skills acquired six, because the forms multiplied while nobody checked them against a list of needs
that did not exist yet. Decompose into capabilities first. The form is a separate, later judgment.
REFLECTION
Reﬂect
Take an app you have in mind and list its capabilities as verbs the deliverable must do, with no tool
named anywhere on the list. Then look at how many "obvious" tools you were about to build fall away
once the need is stated plainly, and how many of the verbs the model probably already does on its own.
With the capabilities named, the build has a list to sort. Now you decide, for each one, the cheapest form that
does its job.
5.2  Choose the cheapest form for each capability
Here is where taste shows, because anyone can list capabilities and the discipline is naming the form each one
earns and the forms you refuse. Work down your list one capability at a time, and for each one choose the
simplest sufficient form: native action, skill, subagent, connector, or fixed pipeline. The judgment is which
form a capability earns, not how to build any one of them. Each form answers to a single question. What does
the model already do natively, so you build nothing? What recurs often enough, and matters enough to apply
the same way every time, to be worth packaging as a reusable skill? Which one or two decisions deserve a scoped
worker with its own attention? Where does determinism have to protect the integrity of the result? And always:
what can you connect rather than construct? The right capabilities, not the most.
The signature judgment of this move, the one that proves you have run it rather than skipped it, is the
capability you choose not to build. Anyone can list what to build. The discipline is to name a piece of
scaffolding you considered and rejected, and the structural reason you rejected it: a subagent that isolates no
decision and so stays an inline step, a connector you could configure rather than code, a front end that already
exists. That rejected scaffolding is the convergence discipline from Plan, applied to capability instead of to
48

---

## Page 51

concept. A builder who can name the skill they did not wrap, and why, knows something a builder with six
skills does not.
You know you have chosen well when you can name a capability you deliberately did not build, and the
structural reason why.
 Kinquiry's capability-to-form map
The six verbs land across the menu, and the instructor's choices — the forms he actually vibe-coded into
the .claude/ project — show the discipline. Three capabilities take skills, the form for expertise that
must apply the same way every time:
codebook-guard wraps Plan's curated codebook as a hard gate: its validate.py checks
every column a plan names against the 145-column manifest and exits non-zero — blocking the
run — on a hallucinated column or the no-averaging trap. A skill that enforces, not advises.
interpretation-guardrails is the advisory counterpart: a claim linter that flags causal
language, a missing effect size, or a missing caveat, and lets the writer rewrite. It guides; it does
not block.
presentation-render fixes the slide order and the display rules (suppress a cell with n < 10,
flag one with n < 30) — a render step, not a place where judgment is made.
Two capabilities take subagents, and only two, because only two isolate a distinct decision. The
hypothesis-parser turns a raw hypothesis into a validated plan or a refusal, and consults
codebook-guard to do it. The interpreter is the only component allowed to write natural-
language claims, so the caveat rules live in exactly one place, and it consults interpretation-
guardrails. (Note the relationship: subagents consult skills — the worker carries the decision, the
skill carries the rule it must honor.)
The connector form stays empty on purpose, and naming that refusal is the sharpest move on the map.
Kinquiry's data is a local file and its output is a local file — there is no external system to reach at
runtime — so the connector is the form the instructor deliberately did not build. The run itself is a fixed
pipeline: clean → test → effect size → reliability → robustness, in that order every
time, because determinism here protects the reproducibility and integrity of the finding. Each capability
sits on the simplest form that does its job, and one form sits empty by design.
K I N Q U I R Y
49

---

## Page 52

COMMON FAILURE
Capability sprawl, and its mirror. Sprawl is a skill or a subagent for every step, each one consuming
context and adding a surface that can fail, with none of them concentrating a decision worth isolating;
the opener's six skills are sprawl, and more capabilities is not more judgment. The mirror failure is
hand-building what already exists off the shelf, paying a build-and-maintenance cost for what should
have been a setup step, which is the opener's hand-rolled connector. They look like opposite mistakes
and they are the same mistake — a failure to choose the simplest sufficient form. Sprawl reaches for
more machinery than the job needs; the hand-built connector builds what it should have reused. Both
spend capability the deliverable did not need.
REFLECTION
Name the Form You Refused
For the capability list you wrote in the last move, assign each verb its simplest sufficient form. Then
write one line naming a form you were tempted to build and chose not to, with the structural reason. If
you cannot name a single rejection, you have not yet made the cut; you have accepted every form your
first instinct reached for.
The signature of taste, finally, is the form you refuse — and the refusal sharpens the judgment more than any
addition. For your build, the temptation worth naming is usually the wrong end of the menu: a separate
statistics service the agent does not need, a subagent for a step that isolates no decision, a front end built from
scratch where one already exists. The point is not that front ends are scaffolding to avoid — a decision-
changing dashboard with a thin reasoning layer is a lean surface, and it is the realistic target this course teaches.
The point is to refuse the rebuild. Kinquiry shows the move: a point-and-click dashboard on this survey was
already in hand, so the agent's leverage was the judgment layer, not a second front end. Refuse the rebuild, not
the dashboard.
(The Kinquiry ﬁgures throughout this chapter are illustrative, drawn from the instructor's running project on
the SPGC-KPMG 2023-24 survey (STEP Project Global Consortium & KPMG Private Enterprise, 2024), not
published estimates.)
50

---

## Page 53

5.3  What this makes possible
You now hold a capability list with a form against each line: what to build, and in which form, including the
scaffolding you named and refused. That list is the build plan the next chapter executes. The choosing is done.
What remains is the developing: building each capability in its chosen form — packaging the skills, scoping
the two subagents, assembling the fixed pipeline — then checking the behavior of everything you build.
Because a confident build is not a correct build. The next chapter, Building the Agentic Capabilities, takes this
capability list and builds each line in its chosen form, treating every output the build produces as a claim to
verify before you stand behind it.
Key terms
Capability decomposition
Breaking the deliverable into the things the agent must be able to do, stated as plain verbs, before any tool,
skill, subagent, or connector is named. The walking skeleton drives it: every faked spot in the mock is a
capability the real build must supply. Holding the form question shut until the need list is complete keeps the
build from growing by what is buildable rather than by what is required.
The ﬁve capability forms
The menu for supplying each capability: native action, skill, subagent, connector, fixed pipeline. They are not a
sequence to climb but forms to choose among; for each capability you take the simplest sufficient form — the
cheapest one that does the job — because the cheapest capability is the one you do not build. A course synthesis,
not a published framework.
Build vs. reuse
The judgment, made on the connector form, that you do not build what you can connect. Thousands of ready-
made connectors already exist, so the source a build needs usually already has one. Reaching an existing one is a
setup step; hand-rolling it is a build cost plus a maintenance cost, paid for what should have been configuration.
The right capabilities, not the most
The principle that a build is gated by which capabilities are worth building, not by how many it can build.
Capability sprawl is the build's version of context bloat: every skill, subagent, and connector competes for
attention and maintenance and earns its keep only if the deliverable needs it. Its mirror failure is hand-
building what already exists off the shelf; both are a failure to choose the simplest sufficient form.
51

---

## Page 54

Further reading
Anthropic. (2024). Building effective agents. https://www.anthropic.com/research/building-effective-
agents
STEP Project Global Consortium & KPMG Private Enterprise. (2024). Global family business survey
2023-24 [Survey report].
52

---

## Page 55

6  Building the Agentic Capabilities
COMMON FAILURE
You can build the capability fast — which is exactly why you ship one you cannot stand behind. The
build opens at speed. You ask the agent for a summary index that rolls the survey's measures into a single
headline number, it comes back in seconds, the check is green, and you click Accept. The app runs and
the demo is clean. Then someone asks what the index actually computes, and you cannot say. You open
it: a "Family Strength Index" that averages STEP's two 1–5 scales into one number, even though the two
scales mean different things — the legacy items run from disagreement to agreement (1 = strongly
disagree … 5 = strongly agree) and the performance items run from worse to better (1 = much worse … 5 =
much better). A 5 on one is not a 5 on the other, so the average has no referent. The agent built it
because nothing told it not to, and you never asked the one question — what does this number
compute? — that would have killed it. Building the capability was the easy part. Knowing whether you
can trust what it produces is the part you skipped.
The previous chapter, Identifying the Agentic Capabilities You Need, got you to a capability list — the small
set of things your agent has to do and the simplest sufficient form for each. This chapter builds each one. Its
subject is the forms themselves: what each capability form actually is, when it is the right one, and how you
develop it well. It works the Skills stock, the packaged expertise the agent applies to its Knowledge.
6.1  The forms a capability takes
A capability is what the agent must do; a form is how you supply it. The previous chapter chose the form for
each capability; this chapter develops it. There are five forms, and this chapter walks the four you assemble by
hand and the one you mostly leave to the agent, in the order a build reaches for them.
Skills package reusable expertise — a recipe the agent loads and runs the same way every time, optionally
with a check that runs in code (§6.2).
Subagents are skills of a particular kind: scoped workers you hand one job and get one answer from, each
isolating a distinct decision (§6.3).
53

---

## Page 56

Connectors wire an outside data source or tool to the agent so it reads and acts on it directly rather than
from a pasted fragment (§6.4).
Dynamic workflows are the agent assembling its own scaffolding on the fly for a complex task — a form
to recognize but, for this build, mostly leave alone (§6.5).
A fixed pipeline hard-codes the steps where determinism has to protect the result; managing the
working build session (§6.6) governs the work you do across all of them.
One discipline threads every form, and the opener shows why it is not optional. Building a capability is the easy
part for a room that can wire anything; the binding judgment is whether you can trust what each one produces.
So as you develop each form, treat its outputs as claims to check, not facts to accept. For this cohort the check is
behavior-level: you verify what the app produces — that the number means what it says, that the caveat
matches the data, that you can explain it in plain language — not the code that produces it. A green
checkmark certifies that the app ran, not that it is right. The Family Strength Index in the opener dies the
moment you ask the one question the speed of the accept skipped — what does this number compute? — and
one sentence of that checking surfaces what a green checkmark hid. Each section below ends back at that same
question: what does this form produce, and can you stand behind it?
6.2  Claude Skills: package reusable expertise
Some expertise has to apply every single time, and the form that guarantees it does is a small named package the
agent can find, load, and run on its own. A Claude Skill is that package: a short instruction sheet stating what
the skill does and when to use it, optionally bundling a brief script so that a check runs in code rather than as a
prose instruction. The instruction the agent reads first is what makes the skill powerful. The agent keeps only a
one-line summary of each installed skill on hand and loads the full detail only when a task actually calls for it,
so you can keep many skills installed without slowing the agent down, an arrangement Anthropic calls
progressive disclosure (Anthropic, 2025c). Installing expertise is nearly free, and using it is cheap, because the
agent pays for a capability only when it reaches for it.
That arrangement is what separates a skill from a pasted prompt, and the difference is load-bearing for a data
app. A pasted prompt is text you supply once by hand, hoping it stays in context and stays relevant. A skill is
discoverable, found through its description of when to use it; it is composable, combining with other skills into
larger work; and it can carry a check the agent runs in code, which a prompt cannot. The executable part is
what matters most here, because "because code is deterministic, this workflow is consistent and repeatable"
(Anthropic, 2025c). A prose instruction advises the agent. A bundled check enforces a result the same way every
run. Anthropic draws the line from the Living Spec directly, "Unlike CLAUDE.md content, a skill's body loads
54

---

## Page 57

only when it's used" (Anthropic, 2025e). The CLAUDE.md is ambient and read every session; a skill is a
capability package the agent invokes only when a task trips its description.
You know a skill is good when its description says both what it does and when to use it, tightly enough that the
agent reaches for it at the right moment and leaves it alone the rest of the time.
 Kinquiry's codebook-guard skill
In Plan, the curated codebook was Knowledge, the short list of traps the agent had to honor, including
the variables that exist, the two scales that mean different things, and the encodings the column names
could not carry. Here that same curated Knowledge becomes the code that checks it. The codebook-
guard skill wraps the codebook in executable validation. Its validate.py checks every variable a
plan names against the 145-column manifest and exits non-zero — blocking the run — on a
hallucinated column, and it fails the no-averaging trap before it computes, because a composite that
mixes the legacy agreement scale with the performance scale is a hard violation. This is a skill that
enforces, not advises: it is a hard gate, and Kinquiry also carries an advisory counterpart,
interpretation-guardrails, that flags a claim and lets the writer rewrite (§6.3). The callback is
exact. In Plan the codebook was what the agent must honor; here it is the executable rule that enforces it,
which is why the Family Strength Index dies in validation rather than in review. You package a skill
when the expertise must apply every time and you want it checked in code; you do it inline once when
the need is local and will not recur.
REFLECTION
Reﬂect
Name one piece of expertise you re-explain every single time you start a new project, the convention, the
caveat, or the check you always restate from memory. Write the one sentence that says what it does and
the condition under which it applies; that sentence is the start of a packaged skill. Then ask whether the
guarantee needs to be checked in code, or whether prose would do, because that answer is the difference
between a skill and a note.
COMMON FAILURE
The "skill" that is just a pasted prompt, and its mirror. The failure comes in two shapes, and both are
curation failures. The first is a skill in name only, no executable guard, just prose the agent could have
K I N Q U I R Y
55

---

## Page 58

been told once, with a description so generic it never triggers, so the capability sits installed and unused
because the agent never knows when it is relevant. The description is the selection mechanism, and one
that does not say when to use this is a skill the agent cannot find. The mirror is the over-stuffed skill
that dumps the whole schema into its body and re-states what the CLAUDE.md already says, spending
the agent's attention on bulk and duplicating the Living Spec. A good skill is neither, a sharp
description of when it applies, a tight procedure, and a bundled check that makes the guarantee hold
every run.
A skill packages a procedure. The next form packages a worker.
6.3  Subagents: scoped workers
Isolation is the whole point of a subagent, and it is also the temptation that grows an app into a pile of
overhead. A subagent is a skill of a particular kind, a packaged worker rather than a packaged procedure, a
scoped worker you hand one job and get one answer back from, running in its own separate context, seeing
none of the main conversation, and returning only its result. You describe when it should be used, and you can
point it at a cheaper, smaller model when the job does not need the strongest one, which controls cost
(Anthropic, 2025b). What makes a subagent architecturally useful is that isolation. A side task that would
otherwise flood the main thread with exploration runs in its own window and hands back only the conclusion,
which is the finite-attention argument from Plan applied at build time.
The same isolation is a temptation, and the discipline cuts the other way. Package only as many subagents as
there are distinct decisions worth isolating. The empirical case is real and it misleads without its caveats.
Anthropic's internal multi-agent system, an orchestrator with subagents, "outperformed single-agent Claude
Opus 4 by 90.2% on our internal research eval" (Anthropic, 2025d), but the lift is bought rather than free,
because such systems "use about 15× more tokens than chats," and "token usage by itself explains 80% of the
variance" in performance (Anthropic, 2025d). It also favors "breadth-first queries that involve pursuing multiple
independent directions simultaneously," and fits poorly where agents must share context or depend on one
another (Anthropic, 2025d). The 90.2% is the temptation, and the caveats are the corrective. More agents is not
more judgment.
You know the design is right when the number of subagents equals the number of decisions worth isolating,
and for most apps that number is small.
56

---

## Page 59

 Kinquiry's two subagents
Kinquiry isolates exactly two workers along hard boundaries, and the restraint is the lesson. The
hypothesis-parser takes a raw plain-language hypothesis and returns a validated plan or a refusal,
nothing else; it consults the codebook-guard skill, and nothing downstream runs until its plan
validates. The interpreter is the only component allowed to write natural-language claims, which is
why the caveat rules live in exactly one place — "associated with" never "causes," the single-rater flag
stated in plain language because one family member rated both measures so part of any link between
them can come from that single rater rather than from a real relationship, and the read on whether the
effect is big enough to matter — and it consults the advisory interpretation-guardrails skill to
hold that line. (This is the subagents-consult-skills relationship: the worker carries the decision, the
skill carries the rule.) Two decisions worth isolating, parse-and-gatekeep and write-the-claim, get two
workers. Rendering the result as a presentation isolates no decision — it is a fixed render step the
presentation-render skill handles — so Kinquiry builds no third worker for it.
REFLECTION
Count the Decisions, Not the Steps
Take one tool or pipeline you already run and list its distinct decisions, the points where a real judgment
is made about whether to proceed or which path to take, and set aside the routine steps that run the
same way every time. Now count: against that list, how many subagents would you actually package? If
the number of workers you imagined building runs ahead of the number of decisions on the list, you
have caught sprawl before you built it. The right number is the number of decisions worth isolating,
and for most apps that number is small.
COMMON FAILURE
Subagent sprawl, and its mirror. The first failure is plumbing that adds cost without adding judgment, a
subagent for every trivial step and an orchestration diagram that looks impressive and reads as
overhead. Each worker consumes the agent's attention and adds a surface that can fail, so a subagent
that concentrates no decision is a tax rather than a smaller piece of good architecture. The mirror
failure is trusting a subagent's confident summary it cannot support, because a subagent is itself an LLM
and inherits every failure mode you already know. The output a worker hands back is still a claim to
check, and the same posture that governs the main thread, verifying before you trust, governs the
answer a subagent returns.
K I N Q U I R Y
57

---

## Page 60

Skills and subagents both run inside your workspace. The next form reaches outside it.
6.4  Connectors: wire data and tools ﬁrst-class
An agent that reads your data source and one that receives a screenshot of it are different systems, and the
difference decides whether your app acts on the Knowledge or guesses from a fragment. A connector wires a
data source or an outside tool to the agent once, so the agent reads and acts on it directly rather than reasoning
over something you pasted. The Claude Code documentation names the moment to reach for one, "when you
find yourself copying data into chat from another tool … Claude can read and act on that system directly
instead of working from what you paste" (Anthropic, 2025a). That clause is the point. One system acts on the
source, and the other guesses from the fragment that happened to fit.
Reaching a source is usually a setup step rather than a build. Thousands of ready-made connectors already exist
(MCP Registry, 2026), so the connector you need almost always exists already, and the rule is configure, do not
build. One detail saves a headache later, because a connector you have already set up in Claude carries over
automatically when you log in, so you do not wire the same source twice. This is Plan's curated Knowledge
operationalized: connect rather than paste, now executed so the agent reads and acts on the source directly.
You know the wiring is right when, for any app whose value rests on its data, the data is connected and read
first-class rather than pasted as a fragment.
 The connector Kinquiry didn't build
Kinquiry's most instructive move on this form is the one it refused. The raw survey responses live in a
single local file, and the statistics run as code reading that file directly, with no external stats service,
because deterministic computation belongs where it can read the data first-hand. The output is a
rendered presentation written to a local file. Local data in, local file out: there is no external system to
reach at runtime, so the connector form stays empty on purpose. (Version control and hosting —
GitHub, the deploy target — are infrastructure for shipping the app, not connectors the agent invokes;
that distinction is what keeps the form genuinely empty.) The lesson is the form you refuse: a connector
is the right one only when the value rests on reaching a live outside system, and when it does not,
configuring or building one adds a dependency that protects nothing. The agent never works from a
pasted table of survey rows — it reads the file directly — but it reaches no external service either, because
none earns its place.
REFLECTION
K I N Q U I R Y
58

---

## Page 61

Connect or Paste?
Name one source your app's value actually rests on, the data without which the whole thing has nothing
to say. Now decide, honestly: are you planning to connect it so the agent reads and acts on it directly, or
are you planning to paste a fragment of it into the prompt because connecting felt like a detour? If it is
the source the value depends on, the answer is connect, and the detour is the work. Pasting the thing
your app is about is the one shortcut that quietly hollows out the build.
COMMON FAILURE
Pasting the data instead of connecting the source. The reflex move is to drop a screenshot of the
dashboard, or thirty rows of the spreadsheet, into the prompt and ask the agent to reason over it. The
agent then answers from the fragment that fits, not from the data, and it has no way to tell you that the
rest of the file would have changed the answer. Worse, it completes the pattern confidently, reporting a
figure as if it had read the whole file. Pasted data is a snapshot the agent cannot interrogate; a connected
source is Knowledge the agent reads. If the app's value rests on the data, the data is the one thing you
connect rather than paste.
Skills, subagents, and connectors are forms you assemble by hand. The next section is about a form the agent
can assemble for itself, and why, for this build, you mostly leave it alone.
6.5  Dynamic workﬂows: a harness for the task
The most impressive thing you could build here is also the most expensive, and a short build is the wrong place
to reach for it, so this form is one to recognize rather than wire up. The distinction starts with a word. A
harness is the scaffolding around the model, how a task is planned, divided, checked, and executed. The default
harness in Claude Code is built for coding, and it carries most of a build on its own, because "while the default
Claude Code harness is built for coding, it is also useful for many other types of tasks because, as it turns out,
many tasks resemble coding tasks" (Shihipar & Bidasaria, 2026). A dynamic workflow is the model going
further, "Claude can now write its own harness on the fly, custom-built for the task at hand" (Shihipar &
Bidasaria, 2026), assembling patterns built for work that a single straight-through pass cannot handle. Shihipar
and Bidasaria (2026) lay out six of them (Figure 6.1).
59

---

## Page 62

Figure 6.1. The six dynamic-workflow patterns Claude can assemble into a harness on the fly: classify-and-act, fan-
out-and-synthesize, adversarial verification, generate-and-filter, tournament, and loop-until-done. Source:
Shihipar and Bidasaria (2026).
Picture a STEP analysis that has outgrown a single fixed pipeline, and each of the six patterns earns a concrete
job on the survey. Classify-and-act routes an incoming hypothesis by the test it needs, sending a group
comparison, a regression, and an un-answerable request each to the handler built for it. Generate-and-ﬁlter
works the other direction, drafting many candidate hypotheses the survey could address and then keeping only
the ones that are answerable and decision-relevant while it discards the rest. Fan-out-and-synthesize runs one
hypothesis across many subgroups at once, a worker per generation or region or industry, and then synthesizes
the separate results into a single presentation. Loop-until-done keeps testing until a stop condition is met,
working through a pre-registered list of hypotheses rather than stopping at the first interesting one. The last
two harden a claim rather than produce it. Adversarial veriﬁcation spawns a skeptic for each drafted finding
and checks it against the refusal rules before it ships, confirming that it never says "causes," never averages the
two scales, and always reports an effect size. Tournament has several agents interpret the same result through
different analytic choices and keeps the reading that survives scrutiny. Every one of these would help, and every
one would spend tokens the one-week build cannot spare, which is why they belong to a larger analysis or to
the Evaluate chapter in Part III rather than to this build.
60

---

## Page 63

This widens a judgment you first met in Plan, the seam between what the model decides and what fixed code
protects, and the seam is now three-way. You can let the default harness run a part of the app, you can invoke a
dynamic workflow and let the model orchestrate, or you can hard-code a fixed pipeline where determinism
protects the integrity of the result. The governing discipline from Plan still holds across all three, "we
recommend finding the simplest solution possible, and only increasing complexity when needed" (Anthropic,
2024). You climb to the orchestrated end only when a part of the work genuinely needs it.
For this cohort the workflow form is awareness-level, and the reason is the build's budget. A short, token-
constrained group build cannot run dynamic workflows effectively, because they "often use more tokens and
are best suited for complex, high value tasks" and "may end up using significantly more tokens" (Shihipar &
Bidasaria, 2026). You can set explicit token budgets for them, but the realistic payoff for this cohort is later, in
Part III, where the Evaluate chapter's adversarial verification of the app's claims is exactly the complex, parallel,
high-value work a workflow is for. What you take from this section is small and exact. You should be able to
recognize when a workflow would matter (complex, parallel, adversarial, or high-value work), know that you
invoke one by asking Claude to make one or with the trigger word ultracode, and know that it costs
tokens. Nothing more for this build.
The reason workflows exist ties straight back to the chapter's posture, because they are verification moved up to
the architecture level. They are built to fight three failure modes, agentic laziness (where "Claude stops before
finishing a particularly complex, multi-part task and declares the job done after partial progress"), self-
preferential bias ("Claude's tendency to prefer its own results or findings, especially when asked to verify or
judge them against a rubric"), and goal drift ("the gradual loss of fidelity to the original objective across many
turns, especially after compaction"), and the remedy is "orchestrating separate Claude subagents with their own
context windows and focused, isolated goals" (Shihipar & Bidasaria, 2026). A useful loop back to the skills
section closes the form: a saved workflow can become a reusable skill, because you can "distribute them via a
skill" (Shihipar & Bidasaria, 2026).
You know your seam judgment is sound when you can say, for each part of your app, which of the three choices
it needs and why, and you reach for a dynamic workflow only when the task is genuinely complex, parallel, or
adversarial and the tokens are there.
 The Kinquiry dashboard, built by a nine-subagent workﬂow
The research agent needs no workflow; Kinquiry's dashboard — eight cross-filtered sections plus a
landing page over the same survey — was built by one. Nine subagents ran in parallel, each writing a
single isolated file against a contract the instructor scaffolded by hand first: the data schema, the shared
K I N Q U I R Y
61

---

## Page 64

types, the chart primitives and design tokens, the exact component interface, and stubs so the whole app
compiled before any agent ran. The work was genuinely parallel and near-independent, which is
precisely when a workflow earns its tokens. The honest caveat travels with it: the nine agents spent on
the order of 640,000 tokens, so the token cost is real and stays an explicit opt-in, not a default.
COMMON FAILURE
Reaching for the orchestrator end because it is impressive. A fully agentic, self-orchestrating system is
the most impressive thing to have built and the most expensive in tokens, reproducibility, and
debuggability. In a token-constrained build the temptation is to climb straight to it, because
orchestration looks like sophistication, when the default harness has already supplied the capability the
app needs. The cost is a budget you will want for capability spent instead on architecture that changed
nothing. The discipline is the same one Plan named, start at the simplest solution and add agency only
where an open-ended decision genuinely needs the model's judgment.
The workflow form is out of reach for this build for the same reason the next section is about, the budget. The
live session is a budget too.
6.6  Manage the build session
The discipline you spent on your stocks has to be spent again on the live session you work in, and it is the one a
fluent builder forgets in the heat of a build. A Claude Code session's window fills fast, and "performance
degrades as it fills" (Anthropic, 2026b), because the model works against a limited attention budget and context
is best treated as "a finite resource with diminishing marginal returns" (Anthropic, 2026d). A long, bloated
session produces instruction drift in real time, the same way a long input loses the facts buried in its middle
(Liu et al., 2024) and quality "consistently degrades with increasing input length" (Chroma, 2025). The window
you work in is a budget to manage, the same finite-attention discipline you applied to Knowledge turned on
the session itself. It is also why the workflow form above is out of reach for this build, because a dynamic
workflow spends exactly the budget a short build cannot spare.
 Keeping Kinquiry's build session lean
Three moves keep the Kinquiry thread uncluttered. The survey codebook is a heavy, reused source, so it
was converted once to a tight text file the agent is pointed at rather than re-pasting it every time it
matters — which is exactly what the codebook-guard skill then wraps. You /clear between
K I N Q U I R Y
62

---

## Page 65

unrelated test runs, so the window you carry into a fresh hypothesis is not still holding the last one's
exploration. And the file-reading and column-checking that would otherwise flood the build thread
run inside the hypothesis-parser subagent, so the conclusion comes back without the working
context that produced it. The session you build in stays lean because the bulk lives where it belongs, in a
skill, in a subagent, or cleared away.
Managing the Token Budget
The tools and limits move fast, so treat these as a current starting point rather than a rule, and watch
for the moment a session starts to drift. The thread running through all of them is the same: spend the
fewest high-signal tokens that still get the result, because everything you carry is paid for again on the
next turn and competes for the model's attention now.
Bring the smallest high-signal slice, not the whole file. The aim is to "find the smallest set of
high-signal tokens that maximize the likelihood of your desired outcome" (Anthropic, 2026d).
Pasting more "to be safe" is the forty-page mistake in real time.
Convert heavy, reused sources to clean text once. A long PDF or web page you lean on all project
long is expensive to carry raw, and you re-pay for it every time it re-enters context, so extract it
once into a tight text file and point the agent there. STEP's curated codebook is exactly this
move.
Put what must persist into the CLAUDE.md, and keep it lean. The spec the agent re-reads each
session is your durable memory, but a bloated spec gets ignored the way a bloated context does,
and it costs you on every session.
Reset on purpose. /clear between unrelated tasks wipes the window; /compact summarizes
the thread when you want to shed weight without losing it. After a couple of failed corrections, a
clean session with a better prompt usually beats a long one carrying its confusion.
Push exploration into subagents. They "run in separate context windows and report back
summaries" (Anthropic, 2026b), so reading ten files to answer one question never floods the
thread you build in.
Group build mechanics run alongside the budget discipline, and they are light here. Split the work so two
people are not editing the same file blindly, keep a single shared CLAUDE.md as the one source of truth, and
commit often enough that you can recover a working state; the fuller treatment of version hygiene and review
rights belongs to Part III. The point for the build is small. A lean session and a clean shared spec are the same
curation discipline turned on how the team works, not just on what the agent reads.
63

---

## Page 66

You know the session is managed well when you spend the fewest high-signal tokens that get the result and you
reset on purpose rather than letting the window drift.
COMMON FAILURE
Letting the session bloat. This is the forty-page mistake happening in real time. You keep one long
session running across unrelated tasks, the window fills with stale exploration, and the model quietly
forgets an instruction you gave it many turns ago, then takes a confident wrong turn that does not
recover on its own. The drift is invisible while it happens, because each reply still reads fluent. The
defense is to reset on purpose, push exploration into subagents, and keep the durable standards in the
CLAUDE.md the agent re-reads every run, so the binding facts never depend on a window that has
wandered.
The five forms and the session discipline assemble into one app. The synthesis runs them together on STEP.
 Developing the Kinquiry agent
Kinquiry starts from the walking skeleton Plan handed it, the real shape of the deliverable with faked
content, and each capability is developed in its chosen form. The codebook-guard skill wraps Plan's
curated codebook in executable validation as a hard gate, so a hallucinated column fails before
computation and the no-averaging trap is caught in code rather than in review; its advisory counterpart,
interpretation-guardrails, lints the claim language; and presentation-render fixes the
slide order. Two subagents isolate the two decisions worth isolating: the hypothesis-parser
turning a raw hypothesis into a validated plan or a refusal, and the interpreter as the only
component allowed to write natural-language claims, so the caveat rules live in one place. The agent
reads the survey file directly rather than from a pasted fragment, and no connector is built — local data
in, a local presentation out. The run pipeline is hard-coded, clean → test → effect size →
reliability → robustness in that order every run, so the default harness plus a fixed pipeline does
the whole job and no dynamic workflow is needed. The session stays lean while you build.
Then comes the move the opener skipped: before shipping, you check the behavior end-to-end. You feed
it the gold hypothesis, do ﬁrms with stronger binding social ties perform better?, and watch the Sharpen
step do its work. Kinquiry frames a directional hypothesis with a mechanism — relational capital lowers
coordination and trust costs — and fixes the outcome ﬁrst: self-rated performance versus competitors
(Q5.1_1–7), settled before the predictor. "Binding social ties" is a contested construct, so the agent
surfaces the framing choice rather than guessing, and proposes the legacy social-ties items (Q3.1_6,
K I N Q U I R Y
64

---

## Page 67

Q3.1_7) as a thin two-item proxy. Because the two scales are differently anchored, it models them rather
than averaging them. It then runs a standardized OLS of performance on ties with firm-age, size,
generation, industry, and country controls (a country-institutions-and-culture layer is available as an
optional alternative specification), and returns a small but reliable positive association: β ≈  0.16 (95% CI
[0.11, 0.20], N ≈  2,180 firms that answered every needed question). It frames the result honestly — the
evidence supports a robust association, and a causal reading would rest on theory plus this association,
because one self-report wave cannot rule out reverse causality or a shared-rater effect — and flags that
the two-item proxy for "binding social ties" is thin. (Illustrative.) Then you confirm it refuses what it
should: no causal claim, nothing longitudinal on one wave, no firm-level identification, no national-
prevalence claim from an unweighted convenience network, and no average of the two scales.
Two options that were rejected mark the taste. No third subagent renders the presentation, because
rendering isolates no decision. No dynamic workflow drives the research agent, because the default
harness already supplied the capability and a workflow would only have spent tokens the build needed
elsewhere. (The Kinquiry ﬁgures here are illustrative, drawn from the instructor's running project on the
SPGC-KPMG 2023-24 survey (STEP Project Global Consortium & KPMG Private Enterprise, 2024),
not published estimates.)
6.7  What this makes possible
You now hold the built agentic capabilities — the capability layer inside the Claude Code project. Each
capability has been developed in its chosen form, its behavior checked end-to-end against what the spec meant:
the skills packaged, the two subagents scoped, the fixed pipeline assembled, the connector form left empty on
purpose, no dynamic workflow spent where the default harness sufficed. What you do not yet hold is an app
anyone can open. A capability layer that runs in your session is not a deployed application a real person reaches
in a browser.
That is the next chapter's job. Chapter 7 builds the app from these capabilities — you ask Claude to turn them
into a deployed application someone outside the room can open, you test it by using it, and you ship and govern
it with GitHub. The choosing is done and the capabilities are built. Turning them into a live app is what
remains.
Key terms
Verify, Then Trust (behavior-level)
65

---

## Page 68

The principle that governs the build. Treat every output the agent produces as a claim to check before you rely
on it, and read the work rather than its confidence. For this cohort the check is behavior-level: you verify what
the app produces, that the number means what it says and the caveat matches the data and you can explain it,
not the code that produces it. A green checkmark certifies that the app ran, not that its output is right.
Vibe coding / check the output
The posture Verify, Then Trust inverts. Vibe coding is a mode where "you fully give in to the vibes, embrace
exponentials, and forget that the code even exists" (Karpathy, 2025), bounded by Karpathy himself to
throwaway weekend projects. Willison drew the line a deployed app must stand on: AI-assisted work becomes
real development once "you then reviewed it, tested it thoroughly and made sure you could explain how it
works to someone else" (Willison, 2025). For this room that review lands on behavior and output, never on
auditing the model's code line by line.
Claude Skill
A small, named package of expertise the agent can find, load, and run, the Skills stock in the model. What
separates it from a pasted prompt is that it is discoverable through its description of when to use it, composable
into larger work, and able to carry a check the agent runs in code; "because code is deterministic, this workflow
is consistent and repeatable" (Anthropic, 2025c). A prose instruction advises; a bundled check enforces.
Anthropic draws the distinction from the Living Spec directly, "Unlike CLAUDE.md content, a skill's body
loads only when it's used" (Anthropic, 2025e).
Progressive disclosure
The loading design that makes skills nearly free to install. The agent keeps only a one-line summary of each
installed skill on hand and loads a skill's full detail only when a task actually calls for it (Anthropic, 2025c), so
you can keep many skills installed without slowing the agent down. Installing expertise is nearly free, and using
it is cheap, because the agent pays for a capability only when it reaches for it.
Subagent
A skill of a particular kind, a packaged worker you hand a scoped task and get one answer back from, running
in its own separate context, seeing none of the main conversation, and returning only its result. You describe
when it should be used, and you can point it at a cheaper, smaller model to control cost (Anthropic, 2025b). It
earns its place only when a distinct decision is worth isolating, not because more agents sound more powerful,
and the answer it returns is still a claim to check.
Connector
A data source or outside tool wired to the agent once, so its read and act operations are available to the agent
directly. The signal to reach for one is finding yourself copying data into chat from another system; once
66

---

## Page 69

connected, the agent reads and acts on that system directly rather than from what you paste (Anthropic, 2025a).
With thousands of ready-made connectors already published, the rule is configure, do not build.
Harness / dynamic workﬂow
A harness is the scaffolding around the model, how a task is planned, divided, checked, and executed; the
default harness in Claude Code is built for coding and carries most of a build (Shihipar & Bidasaria, 2026). A
dynamic workflow is Claude writing its own harness on the fly for the task at hand, assembling patterns such as
fan-out-and-synthesize, adversarial verification, and tournament (Shihipar & Bidasaria, 2026). Workflows
fight agentic laziness, self-preferential bias, and goal drift by orchestrating isolated subagents, and they cost
more tokens, so for this cohort they are awareness-level, with the realistic payoff in Part III.
The three-way seam
The build judgment about who controls a part of the app, widened from Plan by the workflow form. You can
let the default harness run a part, invoke a dynamic workflow and let the model orchestrate, or hard-code a
fixed pipeline where determinism protects the integrity of the result. The governing discipline holds across all
three: "we recommend finding the simplest solution possible, and only increasing complexity when needed"
(Anthropic, 2024).
Managing the token budget
The finite-attention discipline applied to the working session rather than the stocks. Performance "degrades as
it fills" (Anthropic, 2026b), so you spend the fewest high-signal tokens that get the result: bring the smallest
slice, convert heavy reused sources to clean text once, keep the CLAUDE.md lean, reset on purpose with
/clear and /compact, and push exploration into subagents. It is also why dynamic workflows are out of
reach for a short build, because they spend exactly the budget you cannot spare.
67

---

## Page 70

7  Building the App
COMMON FAILURE
Every number checked out, and the app still shipped broken. The build is done. You ran the gold
hypothesis through the agent, the coefficient came back right, the caveats read clean, and you pushed it
live. Then you open the deployed page on your phone to show someone, and the results never come into
view — the page does not scroll past the input form. You open it on a laptop and the coefficient plot is
there, but the bar runs off the right edge of its frame, because the axis was hardcoded to a narrow range
and this finding is larger than that range allowed. Neither defect touched a single number. Every value
the app computed was correct. What shipped broken was the app around the numbers — and a per-
number check, the discipline that carried the last chapter, never looks there. The build's last verification
is not of any one output. It is of the running app, used the way a real person will use it.
The previous two chapters chose the capabilities the deliverable needs and built each one: skills built, subagents
scoped, the fixed pipeline assembled, every output checked. What you hold at the end of Chapter 6 is a working
capability layer inside a Claude Code project. What you do not yet hold is an app anyone can open. This chapter
is the step that closes that gap, and it is simpler than its reputation. You ask Claude to build the app; you test it
by using it; and you manage and ship it with GitHub. That is the whole chapter.
The move that governs it is one word the Introduction already gave you. You are about to direct a real build and
a real deployment without reading the code that implements either.
7.1  Vibe coding the app
The Introduction borrowed Andrej Karpathy's term for the loosest end of AI-assisted building. Vibe coding is
the mode where "you fully give in to the vibes, embrace exponentials, and forget that the code even exists"
(Karpathy, 2025) — which Karpathy bounded to throwaway weekend projects, the kind where nothing is at
stake if the code is wrong. A deployed app that other people rely on does not live at that end. Simon Willison
drew the line it has to stand on: AI-assisted work becomes real development the moment "you then reviewed it,
tested it thoroughly and made sure you could explain how it works to someone else" (Willison, 2025).
68

---

## Page 71

So the way you build the app is plain: you ask Claude to build it. You describe what you want in ordinary
language — the page a user should see, what happens when they ask a question, what the result should look like
— and Claude writes the code and runs it. You read the result, say what is wrong with it in the same plain
language, and it revises. You are a manager directing a build, not an engineer auditing one. You steer the app
the way you steered the capability layer in Chapter 6: by describing intent and judging behavior.
For this room, that judgment lands on behavior, never on the diffs. You do not read the regression code to
know the regression is right; you feed the app a question whose answer you already know and confirm the
number that comes back. You do not inspect the rendering code to know the page works; you open the page
and scroll it. When the app needs real computation a browser cannot do — for an analysis app, statistics
computed by a trusted library — Claude sets up whatever runs that work, and your job is to judge whether the
result it returns is defensible, not to design where the computation lives. The whole of this chapter is that
posture carried into the one place it bites hardest: the deployed app, where the thing you are judging is no
longer a single output but a working product.
Vibe coding a deployed app
Three rules hold the posture in place:
You ask Claude to build it. You describe what the app should do in plain user language; Claude
writes and runs the code; you judge the result. You do not author or audit the code, and you do
not need to.
Steer by intent, judge by behavior. The next change is named the same way — say what is wrong
with what the app does, not what is wrong with a line of code.
A deployed app raises the bar Willison named. You must be able to test it, stand behind what it
produces, and explain what it does to someone else. "Forget the code exists" is for throwaway
projects; a deployed app is not one.
7.2  User testing
In Chapter 6 you verified each capability by checking what it produced. A deployed app needs a wider check,
because — as the opener showed — its worst defects live in the product around the numbers, where no per-
output check looks. You verify a deployed app the only way a deployed app can be verified: by using it, the way a
real person will, and reading what it does.
Four moves carry it, none of which involves reading code.
69

---

## Page 72

Pin a regression oracle and confirm the live app returns it. Before you trust a deployed analysis app, fix one input
whose correct output you already know — a question whose answer was computed correctly once, set up
accurately, and is now truth for that input. Then hit the live app with exactly that input and confirm the
number comes back. You are not reading the regression; you are checking that the deployed thing reproduces a
result you have already certified.
Open the app and feed it varied questions, on the devices people use. The oracle confirms one path. The rest of
the app is confirmed only by exercising it the way a user will — different questions, the edge cases, every screen,
on a phone as well as a laptop. This is where the scroll bug and the off-screen plot from the opener surface: not
in any number, but in the experience of using the page.
Judge outputs for plausibility. When a number is technically computed correctly but cannot be true, your
judgment catches it where a green check never would. The catch is a judgment about the world, not about the
code.
Put it in front of someone who did not build it. You know what the app is supposed to do, which makes you the
worst person to find where it confuses a stranger. A cold read by someone who has never seen it surfaces the
dead ends, the unlabeled buttons, and the assumptions you stopped noticing.
 The oracle, the varied questions, and a number that couldn't be true
Kinquiry's regression oracle is its gold result: the small reliable association between binding social ties
and relative performance, β ≈  0.16 (95% CI [0.11, 0.20], N ≈  2,180). The instructor verified the deployed
app by hitting the live analysis route with exactly that question and confirming β ≈  0.16, N ≈  2,180 came
back — the pinned result, reproduced through the deployed app. Then he fed the app varied questions
and clicked through every screen, which is how the scroll bug and the off-screen coefficient plot were
found. And in the data explorer he caught a number that couldn't be true: a firm listed at 300,290
employees in a $20M–$50M sales band. He flagged it on plausibility alone — no firm that small employs
three hundred thousand people — and traced it to a survey data-entry typo (the firm's actual employee
count was 290; the 300,290 was a mis-keyed figure from an adjacent question). The pipeline had been
faithful: the charts winsorize the outlier and the explorer shows the raw value on purpose, which is how
the bad row was caught. A surprise that validated the build instead of breaking it.
K I N Q U I R Y
70

---

## Page 73

COMMON FAILURE
A green script is not a correct app. During Kinquiry's build, the analysis scripts ran clean — every check
passed — yet running the capabilities end-to-end surfaced a defect the passing scripts had hidden: a step
invoked the interpreter with the wrong command name (python where the environment needed
python3), so it failed only when the whole flow actually ran, not when each script was checked in
isolation. A passing check certifies that a piece ran, not that the assembled app works. The defects that
ship past a per-number check are system- and product-level — a page that does not scroll, a chart with
its axis hardcoded to a range too narrow for a real finding, an inflated correlation produced when a
predictor and an outcome are two faces of the same underlying construct — and every one of them is
invisible to a value-by-value check and visible only when you open the app and use it. Verify the
product, not just the outputs.
COMMON FAILURE
The deploy gotchas that waste an afternoon. Shipping has its own small traps, and they cost time rather
than correctness — but they cost it. A project scaffolding tool can leave a nested repository inside your
repository, so the app commits as an empty placeholder and almost none of your files actually upload. A
blanket rule that hides environment files (.env*) also hides the example template you meant to share,
so a collaborator clones a project that cannot start. A free hosting tier that sleeps when idle answers its
first request slowly, which reads as "broken" until you remember it is waking up. None of these is a flaw
in your app; all of them stall the ship. Knowing they exist is most of the cure.
7.3  GitHub and branching
You have an app Claude built and you have tested by using it. One question remains: where does it live, how
does it ship, and how does a team work on it without overwriting each other? The answer to all three is GitHub
— and you do not need to be a coder to use it.
Stulberg and Koh put it in one line for exactly this audience: GitHub is the new Google Drive (Stulberg & Koh,
2026). They are writing for product managers and knowledge workers entering AI-native work, and their
point is that the tool stopped belonging to engineers the moment AI made non-engineers produce file-based
work — the CLAUDE.md files, the skills, the app code from this chapter. That work has to be tracked, shared,
and reviewed, which is what GitHub does. Their Google-Drive analogy carries the whole vocabulary:
71

---

## Page 74

A repository is a shared project folder — except it keeps the full history of every change.
A branch is a parallel copy of the project you work on independently, without touching the official
version.
A commit is a named snapshot, a checkpoint. As they put it, "a commit doesn't mean done — it means a
meaningful checkpoint."
Push uploads your work to the cloud; pull downloads everyone else's latest.
A pull request is suggesting mode — "raising your hand saying this is ready" — so the change is reviewed
before it enters the official version.
Merge accepts the approved change.
Main is "the official, trusted version everyone relies on."
The daily rhythm is short: pull main, make a branch, edit, commit (with descriptive messages — "commit
early, commit often"), push, open a pull request, address the feedback, merge, delete the branch. Their one-line
version: "work on your own copy, get feedback, then combine it with the official version once teammates
approve."
The reason a non-coder can adopt this without fear is the safety net underneath it. "You cannot permanently
lose work," Stulberg and Koh write; git is built to prioritize recovery over prevention, so the mistake you are
afraid of is almost always reversible. Merge conflicts — two people editing the same place — are normal, not
failures, and your AI assistant handles them for you. In their words, git errors "look scarier than they are."
When something looks broken, you describe it to Claude in plain language and let it sort out the mechanics.
GitHub for a non-coder
Repository = the shared project folder, with full change history.
Branch = your private parallel copy; edit freely without touching the official version.
Commit = a named checkpoint ("not done — a meaningful checkpoint").
Push / pull = upload your work / download everyone else's latest.
Pull request = "this is ready" — the change goes up for review before it joins the official version.
Merge = accept the approved change.
Main = the official, trusted version everyone relies on.
Daily rhythm: pull main →  branch →  edit →  commit →  push →  open a pull request →  address
feedback →  merge →  delete the branch. You cannot permanently lose work; the scary-looking errors
are recoverable, and your AI handles the merge conflicts.
72

---

## Page 75

Now connect it to this app. The app Claude built is code, and that code lives in a GitHub repository. The
repository is not just storage — it is also how the app ships. You push your branch to GitHub, the host watching
that repository sees the change and rebuilds and serves the app automatically: GitHub is the deploy button. And
because every change goes through the same repository, a team can work on the app without overwriting each
other — each person on a branch, each change combined into main only once it is approved.
That approval step is where the model's Governance membrane becomes concrete. A pull request is the
membrane in practice: every change crossing into the trusted "main" version — the version real users reach —
passes a human review first. Nothing reaches production without someone looking at what it does and saying
yes. That is Delegate Work, Not Accountability in operating form: Claude does the work on the branch, a
human owns what crosses into main.
 How a collaborator contributes to Kinquiry
When the instructor brought a collaborator onto Kinquiry, he hit a real constraint and handled it the
governance way. Kinquiry's repository is private — it carries the proprietary STEP survey data — and on
a free private repository GitHub will not let you enforce branch protection: there is no way to make the
rule "every change to main must pass a pull-request review" technically binding. A collaborator added
with write access could push straight to main, which auto-deploys to the live site, with no review in
between.
So rather than grant that, the instructor set the collaborator's access to read and had her contribute by
fork and pull request: she works on her own copy of the repository, and when a change is ready she opens
a pull request that the instructor reviews and merges. The review the free tier could not enforce
automatically, he enforced by workflow — the pull request stays the membrane every change crosses,
exactly as Governance requires. (Wanting that rule enforced by the platform rather than by discipline is
one concrete reason to pay for a higher tier later; it is not required to ship.)
7.4  What this makes possible — the on-ramp to Use
You now hold a deployed, version-controlled app you have tested by using it. Claude built it from your plain-
language direction; you pinned its central output to an oracle and confirmed it live; you exercised its surfaces
the way a user will and put it in front of someone who did not build it; and it ships and governs through a
GitHub repository where every change to main passes review.
K I N Q U I R Y
73

---

## Page 76

The build's last act is not a final check you run at your desk. It is using your own app adversarially — opening
it, pushing varied and awkward questions through it, looking at what a real person would see, and judging the
product the way the person who relies on it will. That is the same posture Part III turns into a discipline.
So carry the app into the one-week Use phase and keep a structured deployment log: the salient episodes, the
overrides you make and the value each one protected, the failures, the predicted-versus-observed gaps against
your oracle and your spec, and the reactions of people outside the group. What the build cannot tell you is what
happens when someone outside the room uses it for something you did not anticipate. That is the Use phase's
question, and it is where Part III begins.
Key terms
Vibe coding (for a deployed app)
Asking Claude to build the app — describing intent in plain language and judging behavior rather than
reading code. Karpathy's original term — "give in to the vibes … forget that the code even exists" (Karpathy,
2025) — was bounded to throwaway projects; a deployed app raises the bar Willison named, that you can test it,
stand behind it, and explain what it does (Willison, 2025). For this room the judgment lands on behavior and
product, never on the diffs.
User testing
Verifying a deployed app the only way a deployed app can be verified — by using it the way a real person will
and reading what it does. Four moves: pin and reproduce a regression oracle, feed it varied questions on the
devices people use, judge outputs for plausibility, and put it in front of someone who did not build it. It catches
the system- and product-level defects a per-output check cannot see, and it is the posture Part III turns into a
week of real use.
Regression oracle
One input whose correct output you have already certified, set up accurately and pinned as truth for that input,
so you can confirm a deployed app by hitting it with that input and checking the number comes back. For
Kinquiry: β ≈  0.16, N ≈  2,180. You verify the live app by reproducing the oracle, not by reading the regression.
Version control / GitHub
The system that tracks every change to the app's files and lets a team work on them without overwriting each
other — "the new Google Drive" for AI-native work (Stulberg & Koh, 2026). The app's code lives in a GitHub
repository, which is also how it ships: you push, and the host rebuilds and serves the app. You cannot
permanently lose work, and your AI handles the mechanics that look scarier than they are.
74

---

## Page 77

Repository
A shared project folder that keeps the full history of every change. The app's code lives in one; pushing to it is
also how the app deploys.
Branch / main
A branch is your private parallel copy of the project — edit it freely without touching the official version. Main
is "the official, trusted version everyone relies on" (Stulberg & Koh, 2026), the version real users reach.
Commit
A named checkpoint in a branch's history — "not done … a meaningful checkpoint" (Stulberg & Koh, 2026).
Commit early and often, with descriptive messages.
Pull request
"Suggesting mode" — raising your hand to say a change is ready (Stulberg & Koh, 2026) so it is reviewed before
it merges into main. The Governance membrane in practice: every change crossing into the trusted version
passes human review, which is Delegate Work, Not Accountability in operating form.
Further reading
Anthropic. (2024). Building effective agents. https://www.anthropic.com/research/building-effective-
agents
Anthropic. (2025a). Connect Claude Code to tools via MCP [Claude Code documentation].
https://code.claude.com/docs/en/mcp
Anthropic. (2025b). Create custom subagents [Claude Code documentation].
https://code.claude.com/docs/en/sub-agents
Anthropic. (2025c). Equipping agents for the real world with Agent Skills. Anthropic Engineering.
https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
Anthropic. (2025d). How we built our multi-agent research system. Anthropic Engineering.
https://www.anthropic.com/engineering/multi-agent-research-system
Anthropic. (2025e). Extend Claude with skills [Claude Code documentation].
https://code.claude.com/docs/en/skills
Anthropic. (2026b). Best practices for Claude Code [Claude Code documentation].
https://code.claude.com/docs/en/best-practices
Anthropic. (2026d). Effective context engineering for AI agents. Anthropic Engineering.
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
75

---

## Page 78

Chroma. (2025). Context rot: How increasing input tokens impacts LLM performance.
https://research.trychroma.com/context-rot
Karpathy, A. (2025, February 2). [Post coining "vibe coding": "There's a new kind of coding I call 'vibe
coding,' where you fully give in to the vibes, embrace exponentials, and forget that the code even
exists."]. X. https://x.com/karpathy/status/1886192184808149383
Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the
middle: How language models use long contexts. Transactions of the Association for Computational
Linguistics, 12, 157–173. https://aclanthology.org/2024.tacl-1.9/
MCP Registry. (2026). Oﬃcial Model Context Protocol server registry.
https://registry.modelcontextprotocol.io
Shihipar, T., & Bidasaria, S. (2026, June 2). A harness for every task: Dynamic workﬂows in Claude Code.
Claude Blog. https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code
Stulberg, H., & Koh, S. (2026, February 27). Tool School: GitHub 101 (GitHub is the new Google Drive).
In the Weeds. https://hannahstulberg.substack.com/p/tool-school-github-101
STEP Project Global Consortium & KPMG Private Enterprise. (2024). Global Family Business Survey
2023-24. (Figures from the STEP running example are computed in the project's step-mini-
project/ and are presented illustratively in this text.)
Willison, S. (2025, March 19). Not all AI-assisted programming is vibe coding (but vibe coding rocks).
simonwillison.net. https://simonwillison.net/2025/Mar/19/vibe-coding/
76

---

## Page 79

Part III: Use & Evaluate
You reach the last two steps of the loop holding a dashboard that works and has proved nothing. It is deployed,
it runs, and the data behind it is real, but no one has yet used it to make a decision they care about, and no one
has checked that the numbers on it are right. Use and Evaluate close that gap. Use puts the dashboard into real
analytical work for a week. Evaluate holds what it did against what the spec said it should do, builds the
evidence to settle the difference, and folds the lessons back into the spec, so the next turn of the loop starts
from firmer ground.
The two chapters track those steps. The first treats the deployment week as something to instrument rather
than survive: you predict what you expect to happen, document what actually does, and put the app in front of
someone outside the team who will see what you have stopped being able to. The second turns that record into
a verdict. It reads the dashboard on five distinct layers, from whether the numbers reconcile up to whether
anyone outside the room can trust it, and it builds two kinds of evidence, one a person can argue about and one
a machine can settle, before changing anything. Throughout, the test is what the dashboard produces and
whether you can stand behind it, never the code underneath.
77

---

## Page 80

8  Use: Putting the Dashboard to Work
A dashboard that renders cleanly in a demo has told you almost nothing. The only test that counts is a real
person using it to make a real decision, on their own time, with their own question, when you are not in the
room to steer them past the rough edges. That week of real use is the Use step of the loop, and a group reaches it
holding a deployed app that works in the narrow sense that it runs. Whether it works in the sense that matters,
that someone made a better call because of it, is exactly what the week is for.
The temptation is to treat the deployment week as a waiting period, a pause before the real work of evaluation
resumes. It is the opposite. The week is where the dashboard meets the one thing the spec could not anticipate,
contact with a real user under real conditions, and what you specified will pull apart from what the dashboard
actually does in their hands. That divergence is not a failure of the build. It is the most valuable thing the week
produces, because it shows you where your idea of the deliverable and its behavior in the world have come apart,
and that is precisely what evaluation needs to work on. The discipline of the week is to set it up so the
divergence is visible and recorded rather than lost.
A dashboard that runs is not a dashboard that works. Use it for a real decision, predict in advance what
you expect to see, and document where reality diverged, because the gap between what you specified and
what the app enacts is the signal evaluation reads. A week is too short to show you patterns. It is long
enough to show you surprises, if you have written down in advance what would count as one.
This chapter runs three moves. You predict what you expect before the week starts, you document the use as it
happens in the terms a data analyst actually cares about, and you put the dashboard in front of someone outside
the build who can see it cold.
8.1  Establishing the baseline standards
Evaluation needs something to compare against, and the cheapest baseline you can give it is a written record of
what you expect before the dashboard goes into use. Name who will open it, which views and filters they will
reach for most, which parts they will ignore, and above all the analytical decision they will make once they
have looked. These predictions cost a few minutes and need no precision. They set the baseline of expectations
you will judge the week against, a qualitative reference that runs alongside the quantitative measurement
78

---

## Page 81

baseline you already shipped on Day 2: the lightweight eval harness, run once before deployment, that gives you
a pre-revision reading to compare against later. And they are committed in advance, set down where you
cannot quietly revise them in hindsight.
The reason to bother is that a single week is too thin to reveal a pattern. What it can reveal is a surprise, and a
surprise only registers as one against an expectation you committed to in advance. If you predicted that the
regional breakdown would be the view everyone lived in, and a week later no one has opened it while the
country ranking gets used every day, you have learned something sharp about what the dashboard is actually
for, and you learned it only because the prediction was on paper. The payoff lands in the next chapter, where
the distance between what you predicted and what you observed becomes the richest evidence a short
deployment can give you. You know the prediction is doing its job when at least one of them turns out wrong
in a way you can point to.
8.2  Eﬀective documentation of use
The record you keep during the week is not a compliance log; it is an analyst's working notes on how the tool
performed when pointed at real questions. Write it the way you would document any analysis you intend to
defend later: what you asked the dashboard, what it returned, which of its outputs you took at face value, which
you re-checked somewhere else, and where it changed or confirmed a decision you were going to make. The
aim is a record you can reason from on evaluation day, not a complete diary of every click. Depth on a few
revealing moments beats coverage of all of them.
A handful of kinds of entry carry most of the value. Note the salient episodes, the moments that actually
mattered: a point where the dashboard surfaced something you would have missed, a point where it led you
toward a wrong reading, a question you brought that it could not answer, and a number you did not trust
enough to use without recomputing it in another tool. Note the overrides, the times your own judgment went
against what the dashboard implied, and what that override protected, because those are the moments where a
human in the loop earned the place you designed for them. And note, against your predictions from the
previous section, where the week diverged, because those divergences are the agenda for the revision to come.
The structured deployment log is a graded artifact, not a diary. It collects entries under five fixed fields, and an
entry need not fill all five; most will carry one or two. The fields keep the week's evidence in a shape you can
reason from on evaluation day.
The structured deployment log: ﬁve ﬁelds
For each thing worth recording during the week, note whichever of these apply:
79

---

## Page 82

Salient episode. What happened, in a sentence or two: the moment the dashboard caught
something, misled you, came up empty, or produced a number you distrusted.
Override + the value it protected. Where your judgment went against what the dashboard
implied, and what that override was protecting (a person who would have been misclassified, a
finding that would have been false, a decision that would have been wrong).
Failure. A question the dashboard could not answer, a view that broke, a number that did not
reconcile.
Predicted-versus-observed. How this moment compared to what you wrote down before the
week: the view you expected to live in versus the one you actually used, the decision you thought
it would change versus the one it did.
Outside reaction. What someone outside the build said or did when they used it cold: where they
got lost, what they misread, what they refused to believe.
A one-week deployment cannot yield statistical patterns, and the grading does not ask it to. The log is judged
on the depth of a few salient episodes and the honesty of the predicted-versus-observed gaps, not on volume. A
thin-but-deep week, three episodes worked through to what they reveal about the spec, scores better than a
padded one, and is not penalized for being thin; the evidence harness in the next chapter supplies the
quantitative rigor a single week never could. Do not pad the log with routine clicks to make it look busy. One
episode that rewrites a line of the spec is worth more than twenty that confirm nothing.
 A week with Kinquiry's data explorer
A researcher took Kinquiry's data explorer into a week of real survey work, looking for a question worth
testing on the family-business data. Three entries from her log show the shape:
Salient episode / predicted-versus-observed. She had predicted she would spend the week in the
regional view; instead she lived in the country ranking, clicking firms in and out, and the
regional chart went untouched. The prediction was wrong, and pointedly so: the dashboard's
center of gravity was not where she had built it to be.
Override + the value it protected. Twice the small-cell flag stopped her cold, once on a subgroup
of nineteen firms she had been about to write up as a finding. The override protected a false result
from reaching a presentation.
Salient episode / failure. A filtered count looked suspiciously round, so she did not trust it; she
recomputed it against the raw file, it matched, and the dashboard rose in her estimation.
Separately, she went looking for a breakdown by ownership generation that was not there, and
logged that absence as the thing she most wanted next.
K I N Q U I R Y
80

---

## Page 83

None of that is a verdict. All of it is exactly what the next chapter needs.
You know the documentation is good when one episode in it rewrites a line of the spec you would have
defended on the morning you deployed. If a week of use leaves every line of your Day-1 spec standing, either the
dashboard is unusually well specified or, far more likely, the use was too cautious to test it.
8.3  Obtaining alternative feedback
The people who built the dashboard are the worst possible judges of whether a stranger can use it, because they
can no longer see it as strangers. They know which chart answers which question, what every label is shorthand
for, and which number to trust without thinking. That knowledge is invisible to them and absent in everyone
else, which is why a dashboard the team navigates effortlessly can be opaque to the colleague one desk over. The
cheapest way to find the gap is to recruit someone outside the build, a colleague, another group, or the actual
stakeholder whose workflow you are borrowing, and watch them use it.
What an outsider surfaces is precisely what the team cannot. Where they cannot find the answer, you have a
usability problem. Where they read a chart to mean something it does not, you have a representational one.
Where they see a number and simply do not believe it, you have a trust problem that correctness alone will not
fix. And where they go looking for something that is not there, you have learned where the dashboard's scope
falls short of what its user expected. The method is to hand it over cold and stay quiet: give them a real
question, watch without narrating or rescuing them, and record every hesitation, misreading, and flicker of
doubt. Those reactions are not a side note; they go into the deployment log under the outside-reaction field,
because they are evidence for the usability and trust layers that the team cannot generate on its own. This is the
same cold read the spec received in the Plan phase, when a stranger read the CLAUDE.md to find the lines you
only thought you had written; here a stranger uses the app to find the things you only think it communicates.
You know the read worked when an outsider's confusion lands on something the team had stopped being able
to see.
REFLECTION
The Dashboard You Knew Too Well
Think of a dashboard or report you built and knew intimately. When someone else used it without you,
what did they misread, fail to find, or refuse to believe? What did that reaction tell you about the
artifact that you could not have seen on your own?
81

---

## Page 84

8.4  Next steps
A week of real use leaves you with three things: a set of predictions and the record of where they held or broke,
a short log of the episodes that mattered, and an outsider's unguarded reactions to the app. Together they are
the raw material of evaluation, and only the raw material. Stories about a week are not yet a judgment about a
dashboard, and a handful of episodes, however sharp, are not yet evidence anyone outside the room would
accept.
The next chapter turns that material into a verdict. It reads the dashboard against the standard the spec set, on
five distinct layers, and it builds the evidence a single thin week cannot supply on its own, so that what you
carry into the capstone is a measured account of what the dashboard does and where it can be trusted.
Key terms
Eﬀective documentation of use
An analyst's working record of how the dashboard performed in the deployment week: what was asked of it,
what it returned, which outputs were trusted and which were re-checked elsewhere, the episodes that mattered,
and the overrides that were made. It is written to be reasoned from on evaluation day, and it rewards depth on a
few revealing moments over coverage of every interaction.
Predicted-versus-observed
The comparison between what a team expected of the dashboard before deployment and what actually
happened in use. Predictions are committed in advance precisely so that surprises become legible; the gap
between the two is the most informative evidence a one-week deployment produces.
Salient episode
A single moment in the use week that reveals something about the dashboard: where it caught something you
would have missed, misled you, could not answer a real question, or produced a number you did not trust.
Salient episodes are the unit of a good use log, valued for depth rather than count.
Override
A point where a user's judgment went against what the dashboard implied, recorded together with the value it
protected. Overrides mark where human judgment in the loop did work the app could not.
The cold read of use
Handing the dashboard to someone outside the build and watching them use it without guidance, to surface
the usability, interpretation, trust, and scope gaps the team can no longer see. It is the use-phase counterpart to
82

---

## Page 85

the cold read the spec receives in the Plan phase.
Further reading
Mollick, E. (2024). Co-intelligence: Living and working with AI. Portfolio.
STEP Project Global Consortium & KPMG Private Enterprise. (2024). Global family business survey
2023-24 [Survey report].
83

---

## Page 86

9  Evaluate: Reading the Dashboard Against
the Spec
Evaluation is not the question of whether the dashboard is good. It is the narrower and more answerable
question of whether the dashboard did what you said good would look like. You wrote that standard down in
the Plan phase, as the spec's gold example and its list of things the app must never do, and the whole point of
writing it then was to have something to hold the app to now. Evaluation is where the spec stops describing an
intention and starts serving as a test.
That reframing matters most for a room that can build, because it moves the bar from impression to evidence.
A dashboard can look finished and be wrong. Every chart can render, every filter can respond, the demo can go
cleanly, and the headline number can still be computed on the wrong grain, so that the most confident-
looking thing on the screen is the thing to distrust first. To get past the look of the thing you compare two
states: the behaviors the spec configured, written into the CLAUDE.md, and the behaviors the dashboard
actually enacted in the week of use. Where they line up, the spec held. Where they diverge, you have found
either a flaw in the app or a gap in the spec, and both are the chapter's work. You already have the lens for this.
In MMA 608 you met the Inherited-Configured-Enacted framework on the Air Canada chatbot, where a
policy the company never configured was nonetheless enacted in front of a customer. A quick recall is all this
needs: what the model came with (Inherited), what you told it to be in the CLAUDE.md (Configured), and
what it actually did in use (Enacted). What is new here is turning that lens on your own app, comparing
Configured-in-the-CLAUDE.md against Enacted-in-Use, rather than on someone else's case.
Because the spec already did the hard part, evaluation starts there. It lays the dashboard's behavior beside the
gold example and the must-never list and asks, line by line, whether the app delivered the good output you
specified and stayed clear of the failures you forbade; anything it does that the spec did not anticipate, well or
badly, is itself a finding. This is the only role the Plan phase plays here, and it is deliberately light. The spec
names the target. The mechanisms that read against it, the five-layer model and the two kinds of evidence that
follow, are set out in this chapter, but one of them you already have in hand: the deterministic harness you
shipped on Day 2 and ran once before deployment. That pre-deployment run is your quantitative measurement
baseline, the numeric complement to the qualitative baseline of expectations Chapter 8 asked you to commit
before the week began. The spec set the standard; this chapter is where it comes due, and the baseline reading is
already on the table to settle it against.
84

---

## Page 87

Evaluation asks whether the dashboard did what the spec said good looks like, not whether it is good in
the abstract. Hold the app to the gold example and the must-never list you already wrote, and read it on
two fronts at once: the things a number can settle, checked the way you would check any analysis, and
the things only judgment can settle, read off the dashboard by a person. Treat what the app produces as a
claim to verify, never the code that produced it.
It covers the five-layer evaluation model, the two kinds of evaluative evidence that map to those layers, how to
delegate the evidence-gathering work to agents and workflows, how to reconfigure and re-test after a revision,
and how to fold what you find back into the full agentic workspace.
9.1  The ﬁve-layer evaluation model
A dashboard can be wrong in five different places, and they stack into layers. At the bottom are the numbers,
which can simply be incorrect. Above them is the way those numbers are drawn, which can mislead even when
the numbers are right. Above that is whether the dashboard answers the decision it was built for, then whether
anyone other than its builder can use it, and at the top whether the organization can trust it and rely on it at
all. Reading a dashboard well means walking all five layers, lowest to highest, because a flawless chart built on a
double-counted total is still wrong, and a correct, honest, well-aimed dashboard that no stranger can navigate
still fails the people it was built for.
This five-layer read is the recalibrated form of the Agent Audit, the structured evaluation method whose four
steps are Map Workflow, Clarify Decision Rights, Define Metrics, and Read Override Patterns. For a data app
the five layers carry those steps rather than replacing them. Mapping the workflow is asking, at the decision-
fitness layer, what decision the dashboard serves and for whom. Defining metrics is what the data-integrity and
representational-honesty layers do, turning "is it right" into checks with answers. Reading override patterns is
the use log's overrides read back here, the moments your judgment overruled the dashboard. Clarifying
decision rights is the trust-and-governance layer, who may rely on the dashboard and what happens when it is
wrong. There is one instrument, not two; the five layers are the Agent Audit pointed at the output quality of a
data app.
The five layers below are the worked example this course teaches, demonstrated here on Kinquiry's data
explorer. They are a lens to learn the moves on, not a form to fill in. When you evaluate your own dashboard
you will design your own checks, and the point of working through these five on a familiar example is to see
what each kind of question looks like in practice, so your own version comes out sharper.
85

---

## Page 88

The ﬁve-layer evaluation model
Walk the layers lowest to highest. At each one, the question to ask, how a manager checks it by
behavior rather than by reading code, and the plausible-but-wrong twin to watch for.
Data integrity. Are the numbers right? Recompute a few of them independently, in Python, R,
Excel, or SQL, and reconcile against what the dashboard shows. The twin to catch: a clean,
precise number that quietly double-counts or drops the rows with missing values.
Representational honesty. Do the visuals, and any written narrative, tell the truth the numbers
support? Read each chart against the data and the question it claims to answer. The twin: a
polished chart whose truncated axis manufactures a trend that is not there.
Decision fitness. Does it serve the decision it was built for, for the named user? Walk that decision
through the dashboard and see whether the user could act from what they find. The twin: a
beautiful view that answers a question no one actually needed answered.
Usability. Can a stranger use it cold? Hand it over and watch, rather than asking whether you
find it usable. The twin: a dashboard the builder demos flawlessly that a newcomer cannot
navigate.
Trust and governance. Can the organization rely on it? Look for the data source, the as-of date,
the stated caveats, and a clear path for when it is wrong. The twin: a confident dashboard with no
provenance, running quietly on stale data.
86

---

## Page 89

Figure 9.1. Kinquiry's data explorer, the dashboard read against the five layers. Much of its honesty is built into
the surface: sample sizes are shown, small cells are flagged and suppressed, and the survey's cautions are displayed
where readers encounter them, not buried in a codebook.
 Walking the ﬁve layers on Kinquiry
Read Figure 9.1 from the bottom up. Data integrity: the explorer claims 2,683 firms in view, so
recompute the row count from the survey file and confirm it, then filter to one region and check the
subtotal the same way. Representational honesty: CEO gender is a donut because it is one categorical
split, regional counts are bars because they are counts, and the two performance scales are never averaged
into a single index, because their numbers do not mean the same thing. Decision fitness: a researcher's
real first question is whether a subgroup is large enough to trust, and the cautions panel and the small-
cell flags answer exactly that. Usability: a newcomer can tell that clicking a bar filters the dashboard and
K I N Q U I R Y
87

---

## Page 90

clicking it again clears the filter, without being told. Trust and governance: the source line names the
survey, the cautions spell out what the sample can and cannot support, and groups under thirty are
flagged while groups under ten are suppressed. Kinquiry builds much of its honesty into the surface; the
exercise for your own dashboard is to find the caution it should be showing and is not.
Designing your own evaluation. The five layers above are a teaching example worked on a familiar app, not a
rubric to reproduce. Your own checks come from your own spec, not from copying Kinquiry's. The gold
example in your CLAUDE.md tells you what a good output looks like, so each claim in it becomes a check: the
figure to reconcile, the chart to read against its data, the decision to walk through. The must-never list tells you
what failure looks like, so each entry becomes a thing to test for: the double-count you forbade, the truncated
axis you ruled out, the small cell you said never to show. Read your spec, turn each line of it into a question with
an answer, and you have designed an evaluation that fits your app rather than someone else's. On a Government
of Alberta open dataset for the individual final this is the same move: the gold example might be a correct year-
over-year change in a public figure and the must-never list might forbid mixing two reporting definitions, and
your checks fall out of those two lines exactly as they do here.
9.2  Diﬀerent types of evaluations
Reading the five layers tells you where to look. Settling what you find takes evidence, and a dashboard needs
two kinds, because its layers split cleanly into the ones a number can settle and the ones only a person can. The
course teaches both as a worked example; when you evaluate your own app you will design your own version of
each.
The first is a deterministic evidence harness. You write a small set of known-answer checks and run them
against the app. Some are reconciliation checks, where you compute a total or a subgroup count independently,
in whatever tool you trust, and confirm the dashboard agrees. Others are scenario checks, where you filter to a
known slice, say one region in one year, and confirm the figure the dashboard returns matches the one you
worked out yourself. The cases come straight from the spec's gold example and its must-never list, so the
harness is really the spec turned into a test. Not every check is a number against a number. Where the standard
is a criterion rather than a figure, the harness reports a pass-rate: of the small cells in this view, what share carry
the flag the spec requires; of the charts that show a count, what share use a zero baseline. Defining metrics, in
other words, runs past reconciling totals to scoring how often the app meets a rule you wrote, which turns a
must-never line into a fraction you can watch move. You author the cases and read the pass-or-fail; the agent
can build the harness for you. Nothing here asks a model to judge the output, because these are questions with
88

---

## Page 91

right answers, and a deterministic check is the honest way to settle them. This is the evidence for the bottom
two layers, the ones that reduce to numbers.
The second is a structured self-audit, and it is the only instrument for the top three layers, which do not reduce
to a number. Here you walk the five-layer model as a human review against the source, and you fuse it with
what the use week gave you: the predicted-versus-observed gaps, the salient episodes, the outsider's reactions,
and a careful human read of any narrative the app generates. Decision fitness, usability, and trust are matters of
judgment, and judgment is the right tool for them. Trying to reduce them to an automatic score would only
launder a judgment into a number that hides it.
The harness has one more use, and it is why you ran it once on Day 2 before the week began. That pre-
deployment run is the pre-revision reading. Make your revision on evaluation day, run the harness again, and
you have the post-revision reading. The difference between the two is a measured before-and-after that a single
week of use could never have produced on its own. You know the evidence is doing its job when a number in the
harness moves and you can name the episode in the use log that told you to move it.
COMMON FAILURE
Scoring what you should be judging. The reflex, for a quantitative room, is to put a number on
everything, including usability and trust, by inventing a composite score. A score on something that is
really a judgment does not make the judgment more rigorous; it hides it behind a figure that looks
objective and is not. Keep the deterministic harness for the things that have right answers, and keep the
human audit, in plain language, for the things that do not. An honest "this confuses a new user, and
here is where" is worth more than a usability score of 3.4.
9.3  Evaluative workﬂows and agents
This section teaches one move: attack your own confident output before you stand behind it. Everything below
is a way to run that move at scale, and the move itself does not require any machinery. The by-hand version,
where you ask of each output what a skeptic would say to break it, is the floor every group must reach. The
multi-agent, dynamic-workflow version is an optional ceiling, worth climbing only for groups whose plan and
token budget allow it. Read what follows for the move first and the tooling second; a group that never spawns a
single worker can still do this section's real work.
Running the harness and assembling the audit is itself work, and Part II already taught you how to delegate
work without giving up control of it. The three constructs you used to build the dashboard apply again, turned
89

---

## Page 92

now on its evaluation. A skill packages a check you will run more than once. A subagent does a scoped piece of
the evaluation and reports back. And a dynamic workflow settles how much of the process to fix in advance and
how much to leave to the agent's discretion, which is the same seam between determinism and judgment you
navigated when you built the app.
That seam is the design decision for evaluation. The deterministic harness wants to be fixed. It is a pipeline that
recomputes the same figures, filters the same slices, and compares against the same answers every time it runs. It
has to run identically, because the before-and-after means something only if the pre-revision and post-revision
passes differ in the dashboard and in nothing else. This is the determinism end of the seam, the same fixed-
pipeline idea from the build, pointed now at the dashboard's claims. The exploratory part of evaluation wants
the opposite. When you go hunting for the failure you did not anticipate, the chart that misleads in a way no
checklist would have caught, you cannot list the checks ahead of time, so you let an agent range over the
dashboard and bring back candidates for you to look at. Fix what you can specify, and leave to the agent's
judgment what you cannot.
The line that keeps this honest runs between doing the labor and rendering the verdict. A subagent can
recompute a total from the source and report whether it matches, which is the agent doing the labor of the
harness; the analyst still reads the result and decides what it means. A critique pass can read every chart against
its data and flag the ones whose axes are truncated or whose scales do not belong together, which is the agent
surfacing candidates; the analyst still decides whether each flag is a real problem. What the agent never does is
score the dashboard and hand back a verdict, because a verdict is a judgment, and the judgment is the
accountability you cannot delegate. This is why the course keeps a model out of the judge's seat: an agent that
runs the assays makes you faster, while an agent that renders the verdict only buries the call you are still
answerable for.
Part II introduced six patterns a dynamic workflow can assemble and then held them back, naming the reason
plainly: they spend tokens a short build cannot spare, and the realistic payoff comes here, in evaluation, where
the work is complex, parallel, and adversarial enough to be worth the cost (Shihipar & Bidasaria, 2026).
Pressure-testing a finding before you stand behind it is exactly that kind of work, and it is work a single
straight-through pass does badly. A model asked to check its own output carries self-preferential bias, a
tendency to prefer its own results when asked to verify them against a rubric (Shihipar & Bidasaria, 2026). Ask
the agent that drew the chart whether the chart misleads and it leans toward reassurance. The remedy is
structural: a separate worker with its own context, prompted only to attack, is a harder critic than the author
reviewing itself. Three of the six patterns carry that load in a dashboard evaluation (Figure 9.2).
90

---

## Page 93

Figure 9.2. The six dynamic-workflow patterns a model can assemble into a harness on the fly. In a dashboard
evaluation three of them carry the load: adversarial verification attacks each output, fan-out-and-synthesize
reads every view and episode at once, and a tournament hardens a contested number against the choices behind
it. Source: Shihipar and Bidasaria (2026).
Adversarial verification is the core move. For each output the dashboard produces you spawn a worker whose
only brief is to break it, hunting for the five-layer twins: a total that might double-count, an axis that does not
start at zero, a cell too small to show, and a difference called significant with no effect size behind it. An output
that survives a worker built to destroy it is far better evidenced than one you waved through. The worker only
surfaces the suspected break; you still decide whether it is real. Fan-out-and-synthesize buys coverage. A
dashboard has more views than you can hold in attention at once, and a week of use produces more episodes
than you will remember, so you fan a worker across every chart and every logged episode in parallel, run the
same twin-checks on each, and gather the failures into one assessment rather than spot-checking the few that
come to mind. Tournament hardens a contested number. When a headline figure depends on a choice that
could reasonably have gone another way, the handling of missing values, the grain of a join, or the cutoff on a
small subgroup, you have several workers compute it each way and keep the reading that holds across all of
them; a figure that swings when one defensible choice changes is a figure you have learned not to trust.
Knowing the move matters more than wiring up the machinery. A group whose plan does not enable
workflows, or whose token budget will not run one, should still reach for the lighter manual version of each,
because the judgment is the same whether or not the tokens are there. Adversarial verification by hand is
91

---

## Page 94

asking, of each output, what a skeptic would say to break it and whether one of the twins is already lurking. A
tournament by hand is computing one contested number two or three ways yourself and keeping the answer
that holds. A fan-out by hand is working the deployment log output by output against the same checks. The
workflow runs the move at scale and spends tokens to do it; the move itself costs only the willingness to attack
your own confident answer, and that willingness is the competence this section asks for. Building a multi-agent
harness is not.
 Evaluating Kinquiry with its own workers
Kinquiry's evaluation reuses the kind of workers that built it. A reconciliation worker takes each claim
in the gold example (the total firm count, a regional subtotal, and the CEO-gender split) and
recomputes it straight from the survey file, then reports match or mismatch; it leans on the same
codebook skill the build used, so it reads each variable the way the analysis did. Those checks sit inside a
fixed pipeline that runs end to end on command, which is exactly what lets the researcher run it once
before the Day-3 revision and once after and trust that any number that moved is the revision's doing.
Alongside it runs a critique worker with a deliberately skeptical brief: read every chart against its data
and flag whatever might mislead. Because the explorer carries eight cross-filtered sections, the critique
worker fans out across all of them at once rather than the two or three the researcher would have
thought to re-check by hand, and on this run it flagged the regional bar chart, whose axis did not start
at zero, so the gaps between regions looked larger than they were. The worker surfaced the candidate,
and the researcher confirmed it was a real distortion worth fixing. The workers did the recomputing
and the looking, and every verdict stayed with the researcher. The recursion is worth noticing: the same
kind of parallel subagents that built Kinquiry are turned, on the far side of the loop, to refuting what it
produced. The course's method evaluates the course's own example.
9.4  Reconﬁgure, then re-test
Evidence is for acting on, not collecting. With the harness run and the audit done, you have a list of gaps, and
before fixing any of them it helps to classify each one, because where a gap lives decides how you close it. The
same Triggers / Context / Workers frame you used to build the app sorts them. A gap in the trigger is about
when the dashboard acts or what it surfaces by default: the regional view no one opened, a caution that fires too
late or not at all. A gap in the context is about what the agent or the app was working from: a stale source, a
codebook note that turned out wrong, a missing variable. A gap in the workers is about how a piece of the
work was done: a chart drawn with a truncated axis, a count computed on the wrong grain. Naming which of
the three a gap belongs to points you at the smallest change that closes it.
K I N Q U I R Y
92

---

## Page 95

Then make that change: usually not a rebuild but an adjustment, a caveat surfaced where users kept missing it,
a default view changed to the one people actually used, a metric redefined to the grain that turned out to
matter, or a filter fixed that had quietly returned the wrong slice. Read the overrides and the predicted-versus-
observed gaps for what they say about the spec, because each one marks a place where the app and your
intention came apart, and that is where a change pays. You direct the change in plain language, describing
what the dashboard should now do, and you test what it then produces; you do not read the diff.
Then re-test the behavior you changed. Re-run the harness for the post-revision reading, and re-walk the
layers your change touched. The test stays where it has been all along, on what the dashboard now produces and
whether you can stand behind it, never on the code that produces it. You are checking that the change did what
you meant and did not break something a layer down, the same way you would check any analysis you revised.
9.5  Updating the Agentic Project Design using Evaluation
results
A revision that lives only in the app is half-finished. The other half is writing what you learned into the Living
Spec, because the spec is the thing that carries forward and the app is downstream of it. Every finding you
confirmed becomes a line in the CLAUDE.md: a success criterion made sharper now that you have seen a real
output, a fresh entry on the must-never list for a failure the week exposed, or a corrected note about the data
where the dashboard taught you something the codebook did not say. The spec you end the week with is not
the spec you started it with, and the difference is the record of what use taught you.
The spec is the primary home for what you learned, and it is not the only one. It sits at the center of a
workspace, and some findings belong in the stocks around it or at the governance boundary rather than in the
document itself. A check that earned its keep gets folded permanently into the harness, so it runs on every
future cycle instead of being rebuilt each time. A correction you found yourself making by hand more than
once gets packaged as a skill, or written as a new rule in a guardrail you already have, so the next build inherits
it instead of relearning it. A fact about the data that the codebook never stated joins the Knowledge stock as a
note that travels with the source. And an override that kept recurring, a place where a user's judgment had to
step in again and again, points to a governance change: a review right to formalize, or an escalation path to
draw, so the human in the loop is designed in rather than improvised. Evaluation done well leaves the whole
workspace truer, with the spec recording the decisions and the stocks and the boundary carrying the parts a
document cannot.
93

---

## Page 96

 Where Kinquiry's ﬁndings landed
The week with Kinquiry produced four findings, and each went to a different home. The small-cell
episode, where the explorer nearly let a nineteen-firm subgroup be written up as a result, became a line
on the must-never list (never present a subgroup below the threshold without the small-cell flag) and a
hardened rule in the interpretation guardrail, so the prohibition is stated in the spec and enforced in the
build. The round-number count the researcher distrusted and recomputed became a permanent
reconciliation case in the harness, so that figure is checked on every cycle from now on. The missing
breakdown by ownership generation, the thing she most wanted and could not find, became a
sharpened scope line in the spec and a note in the Knowledge stock recording which survey variables
would support it. And the truncated axis the critique worker caught became both a fix in the app and a
representational rule on the must-never list, so no future chart repeats it. One week of use produced four
findings, and they left the spec, the skills, the harness, and the Knowledge stock each a little truer than
it was.
That revised spec, and the workspace around it, is the input to the next turn of the loop. The same document
that drove this build now starts the next plan, carrying forward everything the deployment surfaced, so the
next cycle begins from what you learned rather than from where you guessed. This is what it means for the loop
to close. The work continues; the workspace is simply truer than it was, and the next pass starts from there.
Day 3 consolidates all of this into one deliverable: the Deployment Assessment + improvement plan. It gathers
the five-layer findings, the before-and-after numbers from the harness, a prioritized improvement plan that
says which gap you closed first and why, and the spec diff that shows what the week wrote back into the
CLAUDE.md. One part of the assessment is a governance output rather than a finding: the decision rights and
escalation path the evaluation surfaced, who may rely on the dashboard, who reviews it, and what happens
when it is wrong. An override that kept recurring is the signal here, because a place where human judgment
had to step in again and again is a place where the right to override, and the path to escalate, should be written
down rather than improvised. The Deployment Assessment is the evidence you defend in the Day-4 capstone,
where individual viva-style questions press each member on the decisions behind it, including who is
accountable when the dashboard is wrong.
You have now run the loop once, on something real. You framed an opportunity and wrote it into a spec, built a
dashboard against that spec, put it into a week of genuine use, held it to the standard you set, measured where it
fell short, changed it, and wrote the lessons back. What you carry out is a dashboard you can account for: you
can say what each number means, where it comes from, who it is for, and where it can and cannot be trusted,
and you have the before-and-after to show it improved. That account is what the Day-4 capstone asks you to
K I N Q U I R Y
94

---

## Page 97

defend, and the clearest proof that you ran the loop rather than merely shipped an app is the distance between
your first spec and your last. The final move of the course is to run the loop again alone, on a Government of
Alberta dataset of your own, which is where the individual project begins.
Key terms
Enacted versus speciﬁed
The core comparison of evaluation: the behaviors the spec configured, written into the CLAUDE.md, set beside
the behaviors the dashboard actually showed in use. Alignment means the spec held; divergence means either a
flaw in the app or a gap in the spec, and both are evaluation's work. It is the Inherited-Configured-Enacted lens
from MMA 608 applied to your own build.
The ﬁve-layer evaluation model
Reading a dashboard on five stacked layers, lowest to highest: data integrity, representational honesty, decision
fitness, usability, and trust and governance. A flaw at a low layer is not redeemed by strength at a high one. The
five layers are a worked example to learn the moves on, not a fixed rubric; teams design their own checks for
their own app.
Deterministic evidence harness
A small set of known-answer checks, reconciliation and scenario, run against the app to settle the layers that
reduce to numbers. The cases come from the spec's gold example and must-never list, the answers are computed
independently, and no model judges the result. Run before and after the revision, it yields a measured before-
and-after.
Structured self-audit
The human review that settles the layers a number cannot: decision fitness, usability, and trust. It applies the
five-layer model against the source and fuses it with the use week's evidence and a human read of any generated
narrative. It is the right tool precisely because these are matters of judgment.
Delegated evaluation
Using the build's constructs (skills, subagents, and dynamic workflows) to run the evaluation: a worker
recomputes figures from the source, a critique pass surfaces charts that might mislead, and the deterministic
harness is fixed as a pipeline that runs identically before and after the revision. The agent does the labor and
surfaces candidates; the human renders the verdict, because the judgment is the accountability that cannot be
delegated.
Fold-back
95

---

## Page 98

Writing each confirmed finding back into the workspace. Most often it lands in the CLAUDE.md as a
sharpened success criterion, a new must-never, or a corrected data note, but a finding can also become a
permanent case in the harness, a fix packaged as a skill or guardrail rule, a note added to the Knowledge stock,
or a governance path formalized. The revised workspace, with the spec at its center, becomes the input to the
next turn of the loop.
Further reading
Shihipar, T., & Bidasaria, S. (2026, June 2). A harness for every task: Dynamic workﬂows in Claude Code.
Claude Blog. https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code
96

---

## Page 99

10  Conclusion: What You Leave With
This conclusion names what you carry away from the course: not the app you happened to build, but the
method that produced it and the vocabulary that lets you run it again. The vignette below shows that method
at work the moment the scaffolding is gone.
 The Builder Who Asked for the Next Dataset
A team finishes the course with a deployed app, a clean evaluation, and a finding they can stand behind.
On the last afternoon someone hands them a different dataset, from a different domain, with none of
the scaffolding they spent a week building. The old reflex would have been to open the file and start
scrolling the columns, asking what can I do with these? This time the question is different, and they
catch themselves asking it before they have opened the file at all: what decision would this change, for
whom, and what could the data honestly carry? They have not memorized an app. They have learned to
run a loop, and the loop does not care which data it runs on.
You arrived able to build. That was never in question, and it was never the point. What this course set out to add
was the judgment that turns a build into something worth deploying, and the way it added that judgment was
not a mindset to adopt but a method to run. You ran it. You leave with three things, and they are worth
naming plainly, because each one outlasts the app you happened to build.
10.1  Three things you leave with
The first is a deployed app. You framed an opportunity from a real decision and a real user, gated it against what
your data could honestly carry, wrote a Living Spec a stranger could build from, gave the deliverable a visible
shape, chose the cheapest capability that did each job, verified what the build produced rather than trusting its
confidence, put it into a week of real work, and read what the week revealed back against the standard you had
written down. It exists. People used it. You evaluated it against what you specified, and you can say, in one
sentence, what it claims and why that claim is warranted. That is more than most AI initiatives can say, and the
surveys in the introduction explain why: capability was never the bottleneck, and you did the part that was.
I L L U S T R A T I O N
97

---

## Page 100

The second, and the more durable, is a repeatable loop. Plan, Build, Use, Evaluate, run around a Living Spec,
inside a workspace stocked with Knowledge and Skills and producing Deliverables, all bounded by a
governance membrane that human judgment controls. The loop is portable in a way the app is not. The app
answers one question on one survey; the loop runs on any data, any opportunity, alone or with a team, the next
time you face a decision worth changing. You do not relearn it for the next project. You point it at a new folder
and run it again, and the discipline that felt effortful this week becomes the order in which you naturally do
the work.
The third is a working vocabulary. The loop, the Living Spec, the three stocks, the governance boundary, and
the six principles are not decoration on the method; they are the names that let you see where judgment has to
enter and say so out loud to a colleague who was not in the room. A team that can name the form it refused,
the line it cut from the spec, the claim it refused to make, and the gap the week revealed is a team that can
teach the method to the next person and defend its choices to a skeptic. The vocabulary is what makes the
judgment transmissible instead of trapped in one builder's head.
10.2  The through-line
Read across the three and one line runs through all of them. Capability is now abundant and getting cheaper
by the month; the build skill that gated the software profession for three decades is becoming a baseline you
cannot lead without and cannot charge a premium for. What is scarce is judgment: knowing what is worth
building, knowing what "good" must mean before the dashboard turns green, and knowing whether a
confident output is actually correct. Mollick (2026) names the same shift in one line — when fluent output is
abundant, "what's scarce is knowing what to ask for." Every step of the loop is an answer to that scarcity. Plan is
judgment about what to build. The Living Spec is judgment about what good must mean, written down where
it can steer and be checked. Verify, then trust is judgment about whether the confident output is correct. The
method does not make you faster at building, which you already were. It makes you better at the part the build
cannot supply.
That is also why the warning the book opened with is not a warning against building. A dashboard that
changes a decision is a fully legitimate place to put your effort; The Dashboard Nobody Opened warned only
against a build that changes nothing, never against building as such. The judgment is in the choosing.
10.3  The recursion
There is one more thing to notice, and it is the quietest argument the course makes for its own method. The
instructor did not teach this loop from the outside. The instructor ran it. Kinquiry, the running example at the
98

---

## Page 101

heart of this book — its workspace stocked and curated, its spec written and revised, its capabilities chosen in
the simplest form that worked, its claims checked by the same adversarial moves the Evaluate chapter teaches
— was built by the loop it illustrates. The method built its own example, and the dashboard at the center of
that example was assembled by the very kind of dynamic workflow the book asks you to recognize. A method
that cannot survive being turned on itself is a slogan. This one was, and it did.
10.4  What you carry forward
You leave with an app you can defend, a loop you can run again on anything, and a vocabulary for naming
where judgment has to enter. The next dataset will not come with a codebook curated, a spec written, or a gold
example to check against. It will come the way data always comes, as a pile of columns and a quiet pull to ask
what you can do with them. You now have something better than an answer to that pull. You have the question
to ask instead, and the method to run once you have asked it. The build was never the hard part. You leave
knowing what the hard part is, and how to do it.
You know you carry the method when
a new dataset makes you reach for the decision and the user before the columns; when you can write
down what "good" must mean tightly enough that a stranger could score it; when you treat a confident
output as a claim to check rather than a fact to ship; and when you can name, in a sentence, the form
you chose not to build and why. The app was the assignment. The loop is what you keep.
99

---

