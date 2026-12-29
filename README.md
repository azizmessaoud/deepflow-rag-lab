<p align="center"><img src="assets/deepflow-logo.png" width="90" alt="DeepFlow logo"></p>

# DeepFlow RAG Workshop · GenAI Session 4

**An interactive course that teaches students how to build a RAG assistant, test it, and find out why it fails.**

[Open the course site](https://azizmessaoud.github.io/deepflow-rag-lab/) · [Read the notebooks with results](https://azizmessaoud.github.io/deepflow-rag-lab/notebooks/) · [Try the simulator](https://azizmessaoud.github.io/deepflow-rag-lab/simulator/)

Prepared by [Aziz Messaoud](https://github.com/azizmessaoud) for the DeepFlow AI club x Pie & AI workshop of 5 December 2026. It follows Session 3, [Understanding LLMs](https://github.com/Hamzazighni25/groq_llm_demo) by Hamza Zighni.

| Part | What it does |
|---|---|
| Notebooks | Build a chatbot over faculty rules, then score retrieval and answers separately |
| Simulator | Change chunk size or search type and see the result change |
| Practice Lab | Five stations on retrieval, evaluation and failure |
| Automation | GitHub Actions runs the session notebooks and publishes the site on each push to `main` |

## New here? Start with this

**RAG in one sentence:** before the AI answers, it looks up the right pages in your documents, then answers from those pages.

**What you will learn:** when an AI answer is wrong, find out which part failed.

- **Retrieval failure:** the right page was never found.
- **Generation failure:** the right page was found, but the AI ignored it or changed it.

<p align="center"><img src="assets/rag-step-by-step.gif" width="760" alt="The RAG pipeline building itself step by step"></p>

## The 2-hour session: follow these steps

You need a laptop, a Google account and your phone. Nothing to install, no API key, no cost.

**During the session, in this order** (the site's [Start page](https://azizmessaoud.github.io/deepflow-rag-lab/) has all five): 1 the slides, 2 the visual diagrams, 3 the video, 4 the Workshop Notebook in Colab, 5 the Kahoot.

| Step | What you do | Open |
|---|---|---|
| 1 | Follow the story in the slides | [Slides](https://azizmessaoud.github.io/deepflow-rag-lab/slides/) ([PDF](https://azizmessaoud.github.io/deepflow-rag-lab/slides/RAG_from_zero_slides.pdf)) |
| 2 | Click through the visual diagrams with Aziz, then guess in the simulator | [Diagrams](https://azizmessaoud.github.io/deepflow-rag-lab/visual/), then the [simulator](https://azizmessaoud.github.io/deepflow-rag-lab/simulator/) |
| 3 | Watch the 5-minute video | [RAG explained, in 5 minutes](https://azizmessaoud.github.io/deepflow-rag-lab/video/) (by KodeKloud) |
| 4 | Build your chatbot in Python. Finished early? Break it on purpose: a two-part question, an outdated rule, a look-alike document, a question with no answer | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Workshop_Notebook.ipynb) |
| 5 | Play the Kahoot | PIN shown live |
| 6 | Say one thing you learned and one thing still unclear | session chat |

**Lost?** Ask in the session chat, or read the [FAQ](FAQ.md). **After the session:** practise in the [Practice Lab](https://azizmessaoud.github.io/deepflow-rag-lab/lab/) (five stations) and see the [Resources](https://azizmessaoud.github.io/deepflow-rag-lab/resources/) page.

## Learn more after the session

| Resource | Good for |
|---|---|
| [Video: RAG explained, 5 min](https://azizmessaoud.github.io/deepflow-rag-lab/video/) and [slides](https://azizmessaoud.github.io/deepflow-rag-lab/slides/) | Today's session, to review |
| Lewis et al. (2020), [the paper that introduced RAG](https://arxiv.org/abs/2005.11401) ([visual summary](https://www.arxivisual.org/abs/2005.11401)) | Where RAG comes from |
| Gao et al. (2023), [RAG survey](https://arxiv.org/abs/2312.10997) ([visual summary](https://www.arxivisual.org/abs/2312.10997)) | Naive, Advanced and Modular RAG |
| [DeepLearning.AI RAG course lecture notes](https://community.deeplearning.ai/t/rag-lecture-notes/852809) | 5 modules, from search to production |
| [AI Architecture Design, Eng Sameh (MLOps MENA)](https://www.youtube.com/playlist?list=PLfBN40jBVI-U) | Video playlist, 5 sessions. Session 4 covers RAG: ingestion, chunking, vector DB and guardrails. Session 5 covers deploying it. |
| [Workshop guide](RAG_WORKSHOP_GUIDE.md) | The full explanation in text |
| [Session plan](SESSION_PLAN.md) | The 14:00–16:00 run of show, the late-running plan, and the break-it-on-purpose trap bank |
| [RAG in depth, on the chalkboard](https://azizmessaoud.github.io/deepflow-rag-lab/deep/) | One question followed through all 8 steps, every number computed live, with a watch guide for the best 6 minutes of KodeKloud's *RAG Explained For Beginners* |
| [Simulator](https://azizmessaoud.github.io/deepflow-rag-lab/simulator/) | Change one setting and watch the search change |
| [RAG Playground](https://ragplay.vercel.app/) | Watch splitting, embedding, semantic search and generation step by step, with your own text |
| [Renumics RAG](https://github.com/Renumics/renumics-rag) | Open-source RAG assistant that plots your questions and chunks on one embedding map, so you can see why a retrieval missed |
| [RAG Visualized, Zack Proser](https://zackproser.com/demos/rag-visualized) | Press Play and watch one question travel through the pipeline; switch semantic, keyword and hybrid search and change top-k |
| [RAG FAQ](RAG_FAQ.md) | Longer answers and troubleshooting |
| [LangChain: RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) | Building RAG in code |
| [Ragas metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) | How answers are scored |
| [Learn RAG From Scratch, Lance Martin (freeCodeCamp, 2.5 h)](https://www.youtube.com/watch?v=sVcwVQRHIc8) | The next step after today: indexing, retrieval and generation, then multi-query, RAG Fusion, HyDE, routing, RAPTOR, ColBERT, CRAG and adaptive RAG. Its code is the LangChain repo above |

### Go deeper, module by module

Today's session follows the same path as the DeepLearning.AI RAG course (Zain Hasan). Its [lecture notes](https://community.deeplearning.ai/t/rag-lecture-notes/852809) pick up where each part of the session stops:

| Course module | What it adds | Where we met it today |
|---|---|---|
| 1. Introduction to RAG | The architecture and real uses | The slides and the 5-step notebook |
| 2. Information retrieval | Keyword (BM25), semantic and hybrid search, and how to evaluate a retriever | the simulator, Practice Lab Stations 1 and 2 |
| 3. Retrieval in production | Vector databases, approximate nearest neighbours, chunking, query parsing, reranking | Notebook Part A |
| 4. LLMs and text generation | Transformers, grounding the prompt, iterative workflows | Notebook Part B |
| 5. Monitoring and evaluation | Metrics and tracing for a system in use | Stations 1 and 2, the AI-judge take-home |

### The notebooks from the session, in Colab

Open one, then **File → Save a copy in Drive** so your changes stay yours.

| Notebook | What it is | Open |
|---|---|---|
| Workshop Notebook | The one we built together: chatbot over the faculty rules, 8 checks | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Workshop_Notebook.ipynb) |
| RAG from scratch in 5 steps | The whole loop in one screen: chunk, embed, store, retrieve, answer, no key | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_From_Scratch.ipynb) |
| Python Practice | Build a tiny search and score it, no key | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Python_Practice.ipynb) |

Want to see the results before running anything? [Read every notebook with its outputs](https://azizmessaoud.github.io/deepflow-rag-lab/notebooks/).

### What practitioners say

The ideas behind the session, in the words of people who build RAG systems:

- **Build the smallest version first.** ["Take 20 documents, chunk them, embed them … and retrieve the top matches for a question before you touch a framework."](https://www.reddit.com/r/Rag/comments/1vthej9/comment/p52n8o6/)
- **Use documents you can judge.** ["If you can't judge whether an answer is right, you can't tell if your RAG works."](https://www.reddit.com/r/Rag/comments/1x2euh0/comment/pf5pjco/)
- **Score the two halves separately.** ["Score retrieval and answers separately, or you can't tell which half broke."](https://www.reddit.com/r/LLMDevs/comments/1xnvdqw/comment/19s559azl6ww1/)
- **Keep a fixed gold set.** ["Start with a fixed set of questions where you already know which passage should come back."](https://www.reddit.com/r/LLMDevs/comments/1xnvdqw/comment/19s5onk4ms4qt/) Rerun it after every change to chunking, embeddings, prompt or model.
- **Ask what the documents can't answer.** ["A good pipeline should say 'I don't know' there and those cases expose hallucinations."](https://www.reddit.com/r/LLMDevs/comments/1xnvdqw/comment/19s54jdwu4wsk/)
- **Break it on purpose.** ["Spend some time understanding why retrieval fails, not just how to get it working."](https://www.reddit.com/r/Rag/comments/1x2euh0/comment/19sizpwwuhfk2/)
- **Metrics are clues, not a grade.** ["Keep a list of real questions, each tagged with the doc or chunk ids that should come back."](https://www.reddit.com/r/LLMDevs/comments/1xnvdqw/comment/19s559azl6ww1/) One average can hide the one question that broke.
- **Check the judge against people.** ["If agreement is low, the judge isn't measuring what you care about yet."](https://www.reddit.com/r/LLMDevs/comments/1ych4fi/comment/19tlt0s7dt3c2/) That is the take-home: label 5 answers yourself, then compare.

### Keep the conversation going

- [r/Rag](https://www.reddit.com/r/Rag/): RAG design, chunking, retrieval and evaluation questions
- [r/LLMDevs](https://www.reddit.com/r/LLMDevs/): building with LLMs, including evals and LLM judges
- [r/learnmachinelearning](https://www.reddit.com/r/learnmachinelearning/): beginner-friendly ML questions

## Extra notebooks (optional)

| Notebook | For | Open |
|---|---|---|
| Python Practice | More practice at home, no key | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Python_Practice.ipynb) |
| RAG from scratch in 5 steps | Watching the live build, no key | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_From_Scratch.ipynb) |
| Team Notebook | Fast finishers with a free key | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Team_Notebook.ipynb) |
| Production Notebook | Engineers | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Production_Lab.ipynb) |
| RAG on your laptop with Groq | Anyone who did Session 3 | [groq_rag/](groq_rag/) |

You can also [read the notebooks with their results](https://azizmessaoud.github.io/deepflow-rag-lab/notebooks/).

## Try every concept yourself

| Concept | In one line | In real life | Try it |
|---|---|---|---|
| Token | The piece of text a model reads and you pay for | An SMS fits 160 Latin characters but 70 Arabic ones | [OpenAI Tokenizer](https://platform.openai.com/tokenizer): paste the same question in English, French, Derja and Arabic. Which costs most? |
| Context window | How many tokens fit in one request | The exam desk: only a few pages fit | Count the tokens of one page of your course notes in the tokenizer |
| Temperature | How adventurous the next-word pick is | Your phone keyboard's suggestions | [Google AI Studio](https://aistudio.google.com/): same question twice at temperature 0, twice at the maximum |
| Hallucination | Fluent text the sources don't support | The friend who is always sure | Station 4: find the sentence that lies |
| Embedding | Numbers that place text on a map of meaning | GPS coordinates | [Embedding Projector](https://projector.tensorflow.org/): search `football`, read its neighbours, switch PCA to UMAP |
| Cosine similarity | How close two meanings point | "Because you liked…" on YouTube | Projector: compare the neighbours of `doctor` and `nurse` |
| Vector DB + BM25 | Search by meaning, and by exact words | Asking a friend vs WhatsApp search | Simulator: compare keyword, meaning and hybrid on the same question |
| Chunking | Cutting documents into pieces to search | Fiches de révision | Simulator: move chunk size from 15 to 60 words |
| Reranking | A second, careful sort of the shortlist | HR screens 200 CVs, interviews 3 | Production Notebook: rerank on vs off |
| Hit@k, Recall@k, precision, faithfulness, relevancy | Right page found? Near the top? Answer backed by it? Every part answered? | Is the règlement in your bag, and did you cite it? | Stations 1 and 2 |
| Drift | Quietly wrong over time | Last year's timetable still pinned in the group | Station 5 |

## Run the Team Notebook (optional)

Only needed if your team chose the notebook. Everyone else stays in the simulator and the Stations, which need no key.

1. Click **Open in Colab** above, then **File → Save a copy in Drive**.
2. Keep the default CPU runtime. This workshop needs no GPU.
3. Use the Groq key from Session 3 (secret name `GROQ_API_KEY`), or get a free Gemini API key in [Google AI Studio](https://aistudio.google.com/) (secret name `GEMINI_API_KEY`). **One key per team, each from its own project:** free-tier limits count per project, so twenty people on one key hit error 429 in minutes.
4. Key icon on the left → **Add new secret** → name it `GEMINI_API_KEY` or `GROQ_API_KEY` → paste the key → turn on **Notebook access**.
5. Run the cells in order. The model cell tries Gemini models first, then Groq's, and prints `model in use`. Google retires model names over time, so check the [deprecations page](https://ai.google.dev/gemini-api/docs/deprecations) if none answers.

Only the generation steps call the API. Chunking, retrieval, Hit@k and Recall@k run without it, so a quota error never blocks the lab.

## Questions

See [FAQ.md](FAQ.md) for workshop questions and [RAG_FAQ.md](RAG_FAQ.md) for a full RAG FAQ (concepts, chunking, embeddings, vector search, retrieval, reranking, generation, evaluation, hallucinations, security) with a troubleshooting guide. Topics include fine-tuning vs RAG, long context, chunk size, why overlap lowers recall, BM25, MRR, LLM judges, Arabic and Derja, privacy.

## The rule of the workshop

> Measure retrieval before you blame the model. One change per run, and say every result the same way: *we changed Z, the score went from X to Y, because…*

## How the site updates itself

Every push to `main` runs [.github/workflows/site.yml](.github/workflows/site.yml): it runs both notebooks top to bottom on a CPU machine, renders them with their outputs, builds the home page, the FAQ, the visual and the simulator, and publishes everything to GitHub Pages. You can also start it by hand: Actions tab → *Build and publish the workshop site* → Run workflow.

- Gemini cells use the repository secret `GEMINI_API_KEY` (Settings → Secrets and variables → Actions). Without it they print an error and everything else still runs.
- First time only: Settings → Pages → Source: **GitHub Actions**. The push scripts do this for you.

### First push, one command

Needs [Git](https://git-scm.com/) and the [GitHub CLI](https://cli.github.com/) (`gh auth login` once).

- Windows (PowerShell): `powershell -ExecutionPolicy Bypass -File scripts\push.ps1`
- macOS or Linux: `bash scripts/push.sh`

Run it signed in to GitHub as `azizmessaoud`: the links already point at `azizmessaoud/deepflow-rag-lab`. The script creates that repository as a **public** repository, commits everything in this folder that `.gitignore` does not exclude, pushes, switches Pages to GitHub Actions, asks for an optional Gemini key to store as a secret, and starts the first build. The site appears at `https://azizmessaoud.github.io/deepflow-rag-lab/` a few minutes later.

### Repository layout

```
notebooks/            Team Notebook and Production Notebook (no outputs, no keys)
groq_rag/             RAG on your laptop with Groq (Session 3's setup)
docs/lab/             Practice Lab, for after the session (five stations, warm-up quest, cheat sheet)
docs/explain/         Chunking, embeddings and cosine similarity, explained
docs/visual/          RAG, step by step (static page)
docs/simulator/       RAG under the microscope (static page)
docs/deep/            RAG in depth: chalkboard build-up over the real corpus, video watch guide
docs/video/           RAG from zero: the 3-minute video (MP4 and WebM, voice inside)
SESSION_PLAN.md       timeline, momentum rules, break-it trap bank
scripts/build_site.py builds _site/ from the files above
scripts/push.*        first-time setup and push
.github/workflows/    the automatic build and publish
```

**Next:** the Secure RAG Capstone, where you build an assistant that cites its sources and refuses to guess.
