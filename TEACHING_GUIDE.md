# Teach the Workshop Notebook: cell by cell

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Workshop_Notebook.ipynb)

This is the **one notebook** for the session (15:00–15:40). It needs no API key and no payment. Read this page once before the session and run the notebook yourself once, top to bottom, so you have seen every output.

**What the students will be able to do at the end**

1. Explain the RAG loop: find the right pages first, then answer only from them.
2. Explain chunks, embeddings, a vector database and top-k search in their own words.
3. Score retrieval with Hit@3 and Recall@3, before looking at the answer.
4. Tell a **retrieval failure** from a **generation failure**.
5. Know that "I don't know" is the right answer when no page has it, and that anything else is a hallucination.

**The one idea to repeat all session:** when an answer is wrong, ask *"was the needed fact in the retrieved chunks?"* No: retrieval failure, fix the search. Yes: generation failure, fix the prompt or the model.

## Before the session (10 minutes)

- Open the notebook with the Colab button above, then **File → Save a copy in Drive**.
- **Runtime → Change runtime type → T4 GPU.** The free GPU makes step 6 much faster.
- Run every cell once. The first run downloads over 1 GB of models, so do it before 14:00, not live.
- Optional: a free Groq key gives better answers. Add it in Colab's 🔑 Secrets panel as `GROQ_API_KEY` and turn on "Notebook access". Without a key the notebook uses a small local model. That works, and its mistakes are useful to teach with.

## How the notebook works

- Grey cells are code. Students run them with **Shift + Enter**, from top to bottom.
- ✏️ **YOUR TURN** cells contain `___`. Students replace it and run the cell, then see ✅, or ❌ with a hint. There are **8 checks**, and the score is at the end.
- If a student is lost, they can skip a YOUR TURN: later cells still run.

## Cell by cell

Times are a guide for the 40-minute block: setup runs in the 14:55 break, then 22 + 15 minutes, with 3 to spare. The cell numbers match the order in the notebook.

### Setup (cells 1–2, done during the 14:55 break)

| Cell | What it does | What to say |
|---|---|---|
| Title | The plan: RAG in one sentence, the two pipelines (prepare once, every question), how to use the notebook. | "Before the AI answers, it looks up the right pages, then answers from those pages." |
| ▶ Run me FIRST | Installs the libraries: Qdrant (vector database), rank_bm25 (keyword search), LangChain, sentence-transformers. | "Yellow or red text about versions is normal. Ignore it." |
| ▶ Loads 14 pages | Downloads 14 invented faculty documents and 15 practice questions from the repo. It also loads the embedding model (all-MiniLM-L6-v2) and defines `check()` and `show()`. | "Our 'company files' are 14 pages of university rules. Some are traps: last year's archive, a master's guide, a staff guide." |

### Part A. Search (22 minutes)

**Step 1 · Chunking (cells 3–6)**

- **What it does:** cuts every page into pieces of about 500 characters, with 80 characters of overlap between neighbours. It prints how many chunks there are and two neighbouring chunks.
- **Say:** "The model can't read 14 pages at once, so we cut them. The overlap keeps a sentence that falls on the border."
- **Ask:** "What goes wrong with tiny chunks? With huge ones?" Tiny chunks cut a fact in two. Huge chunks mix several topics, so the search gets blurry.
- **YOUR TURN 1:** answer `80`, because the next chunk starts at size − overlap = 100 − 20.

**Step 2 · Embeddings (cells 7–10)**

- **What it does:** turns three sentences into 384 numbers each. A: borrow a book. B: taking items home from the library. C: the bus timetable.
- **Say:** "An embedding is meaning written as numbers. Same meaning, close numbers, even with no shared word."
- **Show:** the [Embedding Projector](https://projector.tensorflow.org/) (linked in the step 2 text). Search "exam" and point at its nearest neighbours.
- **YOUR TURN 2:** answer `"B"`. The cell prints the two similarity scores, and A and B should come out higher.

**Step 3 · Vector database (cells 11–14)**

- **What it does:** stores every chunk's numbers in Qdrant, in memory, with a label `archive` (true or false). `semantic_ids()` finds the closest chunks and **filters out the archive** by default.
- **Say:** "This is the vector database. Each chunk also carries labels, which we call metadata. We use them to hide last year's rules."
- **YOUR TURN 3:** answer `False`, written with a capital F. Old rules give old answers.

**Step 4 · Hybrid search (cells 15–19)**

- **What it does:** builds keyword search (BM25) and shows it on two questions. Each question runs through keyword search and meaning search, two results each. An error code (`AUTH-401`) is an exact word, the kind keywords are good at. "My tablet won't connect" uses different words from the Wi-Fi page, the kind meaning search is good at. Ask the room which search found the right page for each. Then it merges both lists with **RRF** (Reciprocal Rank Fusion).
- **Say:** "Keywords find exact codes. Embeddings find meaning. Hybrid search uses both, so each one covers the other's blind spot."
- **YOUR TURN 4:** `return 1 / (60 + rank)`.

**Step 5 · Reranking and measuring (cells 20–28)**

- **What it does:** a cross-encoder reranker rereads the 10 candidates together with the question and keeps the best 3. Then two cells measure the search. A chunk is **right** if it contains the question's evidence words.
  - **Hit@3**: is at least one right chunk in the top 3? (1 or 0 per question)
  - **Hit@1**: is the very first chunk right? (1 or 0)
  - **Recall@3**: of all the right chunks that exist, what fraction made the top 3? (0 to 1)
- **Worked example cell:** the retake question, scored by hand. Two chunks hold the answer (the regulations and the calendar). The cell marks each of the top 3 ✅ or ❌, then prints Hit@1, Hit@3 and Recall@3 with the arithmetic, for example `Recall@3 = 1 / 2 = 0.50`. **Ask before running:** "How many chunks hold the retake dates?" (two).
- **Measure cell:** the same three scores for all 15 questions and four methods. `12/15` under Hit@3 means 12 of the 15 questions had a right chunk in the top 3.
- **Say:** "Hit asks: did we find something? Recall asks: did we find everything? Both score the search only. They don't prove the final answer is correct; that's steps 6 and 8. Search is fast but rough. The reranker is careful but slow, so it only reads the shortlist. And we **measure retrieval before we ever look at an answer**."
- **Expect:** with these clean pages most methods find most answers. Say so honestly: on messy real documents, hybrid search and reranking matter more. Always measure on your own questions.
- **YOUR TURN 5:** answer `"slow"`.

### Part B. Answer and chat (15 minutes, score and close included)

**Step 6 · Generate (cells 29–31)**

- **What it does:** loads the model. That is Groq if a key is set, otherwise Qwen 2.5 running inside Colab, which takes 1 to 3 minutes. The prompt says: answer **only** from the sources, cite them like [1], and say "I don't know" if the answer is missing. Then it asks about `AUTH-401` twice: once with no pages, once with our pages.
- **Say:** "Without our pages it guesses or refuses. With them it answers and cites the source. That is RAG."
- **If it is slow:** keep talking through the prompt while it loads. If it fails, teams continue in the Practice Lab.

**Step 6b · A question with no answer (cells 32–35)**

- **What it does:** asks "What is the official colour of the faculty?". No page says it. Search still returns 3 chunks, because the closest chunks are not necessarily relevant ones. The cell prints the model's answer and flags it if it did not say "I don't know".
- **Say:** "The only correct answer here is 'I don't know'. A confident colour is a hallucination."
- **Ask:** "Is that a retrieval failure or a generation failure?" Retrieval did its job, because nothing relevant exists. If the model invents a colour, generation broke the rule in the prompt.
- **YOUR TURN 6:** any answer that says "I don't know" and names no colour. "I don't know, but it's blue" fails.

**Step 7 · Conversational RAG (cells 36–41)**

- **What it does:** "Can I do it abroad?" means nothing to search on its own. A LangChain chain **rewrites** the follow-up into a full question using the chat history, then searches, answers and saves the turn. The 🔁 line shows the rewrite.
- **Say:** "Search can't know what 'it' means. We rewrite the question first."
- **YOUR TURN 7:** something like `"Can I do the fourth-year internship abroad?"`.
- **Expect:** small models sometimes rewrite badly. The code then prints ⚠️ and searches with the earlier question plus the follow-up. Point at it: this is a retrieval problem caused by the rewrite.

**Step 8 · What broke? (cells 42–45)**

- **What it does:** shows two wrong answers with the chunks the model saw.
  - **Case A:** the chunk says how many books you can borrow, and the model says "ten". The fact was there, so this is a **generation** failure.
  - **Case B:** the question is about the internship, but the chunks are about student clubs. The fact was not there, so this is a **retrieval** failure.
- **Say:** "Look for the fact in the 📄 text first. That one question tells you which half to fix."
- **YOUR TURN 8:** `case_A = "generation"`, `case_B = "retrieval"`.

### Score, present and close (cells 46–50)

- **Your score** prints how many of the 8 checks passed.
- **Present what you found** gives each team three sentences to fill in: its best search score, what the model said to the colour question, and its step 8 diagnosis. Pick two teams at 15:35, two minutes each.
- **Words to know for later** is a short glossary (Naive, Advanced, Corrective, Graph, Agentic RAG). Mention it and move on.
- **Send results** only sends something if you paste a results-sheet URL into `COLLECT_URL` before the session. Otherwise it does nothing.

## Answer key

| Check | Answer |
|---|---|
| 1 sliding window | `80` |
| 2 embeddings | `"B"` |
| 3 metadata filter | `False` |
| 4 RRF | `return 1 / (60 + rank)` |
| 5 reranking | `"slow"` |
| 6 no answer | `"I don't know"` |
| 7 rewriting | `"Can I do the fourth-year internship abroad?"` |
| 8 diagnosis | `case_A = "generation"`, `case_B = "retrieval"` |

## When something goes wrong

| Problem | Fix |
|---|---|
| `NameError` (something "is not defined") | A cell above was skipped. **Runtime → Run before**, then run the cell again. |
| The install cell prints red text | Normal. Go on to the next cell. |
| Step 6 takes more than 3 minutes | No GPU. **Runtime → Change runtime type → T4 GPU**, then **Runtime → Run all**. Meanwhile the team keeps working in the Lab. |
| `HTTPError` or `URLError` on the "Loads 14 pages" cell | `URLError`: the runtime has no connection, so **Runtime → Restart session** and run it again. `HTTPError`: the server refused the download or a file is missing, so wait a minute and run the cell again. If it keeps failing, the team continues in the Practice Lab. |
| ❌ but the answer looks right | Check the quotes and capitals: `"B"`, `False`, `"slow"`. |
| Colab won't open at all | Teams stay in the [Practice Lab](https://azizmessaoud.github.io/deepflow-rag-lab/lab/) and the [Simulator](https://azizmessaoud.github.io/deepflow-rag-lab/simulator/): same ideas, no install. |

## After the notebook: the Kahoot (15:40)

The 12-question Kahoot covers the same five goals. Import `kahoot/rag_session4_kahoot.xlsx` from the repository into Kahoot (**Create → Import spreadsheet**). The target is a 70% class average.
