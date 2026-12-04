# Session plan: how to run the 2 hours

For the person leading the session. Students follow the same timeline on the [Practice Lab](https://azizmessaoud.github.io/deepflow-rag-lab/lab/) start page.

**Goal:** everyone leaves able to look at a wrong answer and say *retrieval failure* or *generation failure*, with the evidence.

**Momentum rules**

1. Nobody listens for more than 20 minutes in a row.
2. Every block ends with something visible: a bet in chat, a number, or a broken answer.
3. Show the whole loop working before explaining any part of it.
4. Each failure on screen is a lesson. Stop, ask the room "retrieval or generation?", then check the chunks.
5. Say every result the same way: *we changed Z, the score went from X to Y, because…*

## Timeline

| Time | Min | Block | What you do | What they do |
|---|---|---|---|---|
| 0:00 | 5 | Welcome | Class code on screen, roles: Driver, Skeptic, Reporter | Join the lab, pick a team |
| 0:05 | 10 | Live demo: the smallest RAG that works | Run [RAG from scratch in 5 steps](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_From_Scratch.ipynb) on the faculty rules. No framework, no key. Ask for a bet before each step | Bet in chat: will the last question be refused or invented? |
| 0:15 | 20 | Slides 4 to 17 | Explain each part they just saw run: chunks, embeddings, vector DB, hybrid search, reranking, chat memory | Quick questions in chat |
| 0:35 | 5 | RAG, step by step (slide 18) | Click through the visual, one simulator question | Guess each step, hit or miss? |
| 0:40 | 15 | Diagnose: Stations 1 and 2 | "Score retrieval first, then the answer" | Label 4 cards, compute Hit@3 and Recall@3 by hand |
| 0:55 | 5 | Break | Workshop Notebook link on screen | Save a copy, run the first two cells |
| 1:00 | 30 | Build: Workshop Notebook | Part A 18 min, Part B 12 min. Walk the rooms | 7 YOUR TURN checks |
| 1:30 | 10 | Break it on purpose | Give each team one trap from the bank below | Reporter posts: question, failure type, evidence |
| 1:40 | 10 | Kahoot | 8 questions | Phones |
| 1:50 | 10 | Close | Take-home: AI judge vs your own labels | One thing learned, one thing unclear |

**If you run late**, cut in this order: Station 2, the notebook's Hit@3 measurement, YOUR TURN 5, then the break-it round down to one question for the whole room. Never cut Station 1, the demo's "I don't know" question or the Kahoot.

## Why this order

- **Demo first.** The 5-step notebook is the whole idea in one screen. After that, every slide answers "why is that step there?" instead of asking students to imagine a system they haven't seen.
- **A corpus they can judge.** All 14 documents are rules of an invented faculty, written like the ones students live with. They can tell a wrong answer without looking it up, which is what makes diagnosis possible.
- **Evaluation as diagnosis.** Stations 1 and 2 separate the two halves: first, did the right chunk come back (Hit@3, Recall@3)? Only then, is the answer faithful to it? The 15 questions in `groq_rag/questions.json` are the gold set: each has the passage that should come back. Rerun them after every change to chunking, embeddings, prompt or model.
- **Metrics are clues.** An average Hit@3 of 87% hides which 2 questions broke. Always open the per-question table, then read the chunks of the failing ones.

## Break it on purpose: trap bank

The corpus was built with these traps in it. Hand one per team. Expected outcome first, so you can steer.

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
