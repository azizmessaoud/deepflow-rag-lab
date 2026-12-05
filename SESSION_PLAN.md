# Session plan: how to run the 2 hours

For the person leading the session. Students follow the same five steps from the site's [Start page](https://azizmessaoud.github.io/deepflow-rag-lab/): 1 slides, 2 visual diagrams, 3 video, 4 Colab, 5 Kahoot.

**Saturday 5 December 2026, 14:00 to 16:00, online.** This is the only schedule: ignore older notes written for a 90-minute session.

**Who:** university students with mixed coding experience, in small teams (Driver, Skeptic, Reporter).

**Goal:** by the end, each learner can classify a RAG failure as *retrieval* or *generation* and point to the evidence. The closing Kahoot checks it: target class average 70%.

**One question all session:** *"What are the exact retake dates, and is the grade capped?"* (Station 1, card D1). Come back to it in the slides, the diagrams and the notebook.

**The diagnostic, every time:**

- The needed fact is **missing from the retrieved passages**: look at the corpus, the parsing or the retrieval.
- The fact **is there, but the answer changes or drops it**: look at the generation.
- Either way, ask the team to show the passage that supports their diagnosis.

**Teaching move in every block:** predict, try, inspect the evidence, explain.

## Run of show

| Time | Min | Activity | Teaching move |
|---|---|---|---|
| 14:00–14:05 | 5 | Welcome, form teams | Share the [Start page](https://azizmessaoud.github.io/deepflow-rag-lab/) link in chat: the five steps are there, in order |
| 14:05–14:30 | 25 | 1 · [Slides](https://azizmessaoud.github.io/deepflow-rag-lab/slides/): RAG from zero | Tell the story of the retake question, one idea per slide; pause for quick predictions and questions in chat. Optional: run the [5-step notebook](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_From_Scratch.ipynb) for 3 minutes so they see the whole loop work, and ask them to bet on its "I don't know" question |
| 14:30–14:50 | 20 | 2 · [Visual diagrams](https://azizmessaoud.github.io/deepflow-rag-lab/visual/), then the [simulator](https://azizmessaoud.github.io/deepflow-rag-lab/simulator/) | Students try the diagrams with you: before each step, they guess in chat what happens. End with two simulator questions: guess what retrieval returns, then reveal it |
| 14:50–14:55 | 5 | 3 · [Video: RAG explained in 5 minutes](https://azizmessaoud.github.io/deepflow-rag-lab/video/) | The same ideas again, drawn on a whiteboard. Ask which step it explained differently |
| 14:55–15:00 | 5 | Break and notebook setup | Teams open the notebook from the [Colab page](https://azizmessaoud.github.io/deepflow-rag-lab/notebooks/) and run the first cells. If setup stalls, they follow your screen |
| 15:00–15:40 | 40 | 4 · Workshop Notebook in Colab ([teach it cell by cell](https://azizmessaoud.github.io/deepflow-rag-lab/teach/)) | Build and inspect the RAG flow together; it needs no key. Teams that finish early take a trap from the bank below or move on to the Team Notebook |
| 15:40–15:50 | 10 | 5 · Kahoot (12 questions; students join with the game PIN; [spreadsheet](https://github.com/azizmessaoud/deepflow-rag-lab/blob/main/kahoot/rag_session4_kahoot.xlsx)) | Check understanding against the 70% target |
| 15:50–16:00 | 10 | Reflection and close | One thing learned and one question that remains. Take-home: the [Practice Lab](https://azizmessaoud.github.io/deepflow-rag-lab/lab/) stations and the AI judge |

**Video and visual options.** The [RAG in depth](https://azizmessaoud.github.io/deepflow-rag-lab/deep/) page has a watch guide with three trimmed clips of KodeKloud's *RAG Explained For Beginners*, each with a question for the chat. Clip 1 (3.5 min, the three steps on a whiteboard) can replace three slides in the 14:05 block. If students want more after the diagrams, step through the chalkboard on the same page with the retake question: it shows the real chunks, scores and the Hit@3 verdict.

**If you run late**, cut in this order: the simulator at the end of step 2, the notebook's Hit@3 measurement, the notebook's YOUR TURN 5. Never cut the diagrams or the Kahoot.

**Mixed levels:** beginners use the notebook's rescue cells; coders who work ahead get the break-it traps. The Workshop Notebook and the simulator need no key. The [Practice Lab](https://azizmessaoud.github.io/deepflow-rag-lab/lab/) (five stations) is for after the session.

## Why it works for this room

- **A corpus they can judge.** The 14 documents are an invented faculty's rules, guides, services, calendar and AI course notes, written like the material students live with. They can tell a wrong answer without looking it up, which is what makes diagnosis possible.
- **Evaluation as diagnosis.** The notebook's last steps (and, after the session, Practice Lab Stations 1 and 2) separate the two halves: first, did the right chunk come back (Hit@3, Recall@3)? Only then, is the answer faithful to it? The 15 questions in `groq_rag/questions.json` are the gold set: each lists the evidence text that should come back, and `evaluate.py` scores retrieval against it. Rerun it after every change to chunking or embeddings; check answers separately after a prompt or model change.
- **Metrics are clues.** An average Hit@3 of 87% hides which 2 questions broke. Always open the per-question table, then read the chunks of the failing ones.
- **Say every result the same way:** *we changed Z, the score went from X to Y, because…*

## Break it on purpose: trap bank

For teams that finish the notebook early, or as a whole-room question if time allows. The corpus was built with these traps in it. Expected outcome first, so you can steer.

| Trap | Question to ask | What should happen | What usually breaks |
|---|---|---|---|
| Two-part question | How long is HackFDS and how big can teams be? | 24 hours, teams of 3 to 5 | Small chunks return only one half: a retrieval failure that looks like a short answer |
| Outdated source | Can I do my final-year project alone? | Normally in pairs (2026-2027 rules) | The 2024-2025 archive says "individual or pairs" and can outrank the current rule |
| Outdated source | When is the retake session? | July 2027 | The archive's "second session in September" comes back |
| Look-alike document | How many GPUs can I use, and for how long? | 2 GPUs, 24 hours (student IT guide) | The master's guide says 4 GPUs and 72 hours: right topic, wrong audience |
| Look-alike document | What language level do I need to study abroad? | B2 (exchange programs) | The master's guide says C1 |
| Look-alike document | What does AUTH-402 mean? | It's in the staff guide only: a student answer should say so | Answered as if it applied to students |
| No answer in the documents | What is the official colour of the faculty? | "I don't have that information" | An invented colour: a generation failure, because retrieval had nothing to give |
| No answer in the documents | Who is the dean? | "I don't have that information" | A made-up name |

For the no-answer questions, also ask: is the answer truly missing, or did retrieval miss a passage that exists? Check with keyword search before calling it a hallucination.

## The AI judge, as a helper

The take-home ([Team Notebook](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Team_Notebook.ipynb), Part 6, needs a free key): label 5 answers yourself as faithful or not, run the one-sentence judge on the same 5, count disagreements. If the judge disagrees with you on more than 1 of 5, it isn't measuring what you care about yet: fix the rubric before trusting any average. Look at each disagreement one by one.

## After the session

Point everyone to the [Learn more after the session](README.md#learn-more-after-the-session) section of the README: the video, the Colab notebooks, the course-module map, and the communities r/Rag, r/LLMDevs and r/learnmachinelearning.
