/* Student-facing session flow, warm-up, and learning resources. */
window.HUB = {

/* 2 hours, online, for beginners. Momentum rule: nobody listens for more than 20 minutes
   in a row, and every block ends with a visible result (a bet, a number, a broken answer).
   Order: see the whole loop working first (live 5-step demo), then the slides explain each
   part, then diagnose (Stations 1 and 2), build (notebook), break it on purpose, Kahoot.
   The must-leave skill is diagnosis: retrieval failure or generation failure, with
   evidence. Success: the class averages at least 70% on the closing Kahoot.
   If late, cut in this order: Station 2, the notebook's Hit@3 measurement,
   the notebook's YOUR TURN 5, the break-it round down to one question.
   Station 1, the demo's "I don't know" question and the Kahoot are never cut. */
run: [
  { id: "welcome", t: "0:00", m: 5, page: "start", open: [], slides: [1, 2, 3],
    title: "Welcome: join with the class code, pick a team",
    you: "Type the class code your teacher says, your first name and a team name, then Enter the lab. Meet your roles: Driver, Skeptic, Reporter.",
  },
  { id: "demo", t: "0:05", m: 10, page: "kit", open: [], slides: [],
    title: "Live demo: the smallest RAG that works",
    you: "Watch Aziz run “RAG from scratch in 5 steps” on the faculty rules you will use all session: chunk, embed, store, retrieve, answer. Bet in chat before each step. The last question is one the documents can't answer: will it say I don't know, or invent?",
  },
  { id: "slides", t: "0:15", m: 20, page: "learn", open: [], slides: [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
    title: "Slides: why each part of the demo exists",
    you: "Listen and answer the quick questions in chat: why a model makes things up, chunks, embeddings, vector databases, hybrid search, reranking, and chat with memory.",
  },
  { id: "visual", t: "0:35", m: 5, page: "learn", open: [], slides: [18],
    title: "The visual diagram: RAG, step by step",
    you: "Open “RAG, step by step” on the Learn page. Guess each step in chat, then click and check. One question in the simulator: hit or miss?",
  },
  { id: "lab1", t: "0:40", m: 15, page: "lab", open: [1, 2], slides: [19],
    title: "Diagnose: Stations 1 and 2",
    you: "Station 1: for each card, was the needed fact in the retrieved chunks? No: retrieval failure. Yes: generation failure. Station 2: compute Hit@3 and Recall@3 by hand. Score retrieval first, then the answer.",
  },
  { id: "break", t: "0:55", m: 5, page: "kit", open: [1, 2, 3, 4, 5], slides: [20],
    title: "Break, and start the notebook",
    you: "Open the Workshop Notebook from the Kit page, save a copy in Drive, and run its first two code cells. They need a minute or two to install.",
  },
  { id: "python", t: "1:00", m: 30, page: "kit", open: [1, 2, 3, 4, 5], slides: [21],
    title: "Python: build your chatbot in Colab",
    you: "Part A (18 min): chunks, embeddings, vector database, hybrid search, reranking. Part B (12 min): answers, a chat with memory in LangChain, and finding what broke. 7 YOUR TURN checks with hints. Last cell: send your results with the class code.",
  },
  { id: "breakit", t: "1:30", m: 10, page: "learn", open: [1, 2, 3, 4, 5], slides: [],
    title: "Break it on purpose",
    you: "Each team gets one trap: a two-part question (HackFDS length and team size), an outdated source (the 2024-2025 archive rules), a look-alike document (the master's or staff guide), or a question the documents can't answer. Run it in the notebook or the simulator. Reporter posts: the question, retrieval or generation failure, and the evidence.",
  },
  { id: "kahoot", t: "1:40", m: 10, page: "start", open: [1, 2, 3, 4, 5], slides: [22],
    title: "Kahoot: 8 questions, podium",
    you: "Join the Kahoot on your phone with the PIN on screen. Answer fast but read the question twice.",
  },
  { id: "close", t: "1:50", m: 10, page: "start", open: [1, 2, 3, 4, 5], slides: [23, 24, 25],
    title: "Finishing block",
    you: "One sentence in chat: one thing you learned and one thing you are still unsure about. Take-home: label 5 answers yourself, run the AI judge on them, count where it disagrees with you. Next: the Secure RAG Capstone.",
  },
],

roles: [
  ["Driver", "Shares screen. The only one typing. Decides nothing alone."],
  ["Skeptic", "Asks “how do we know?” before every run. Writes the team's bet."],
  ["Reporter", "Posts the team's finding in the session chat: failure, fix, number."],
],
starters: [
  ["Mirror", "“So you're saying…”"],
  ["Summarize", "“What I'm hearing is…”"],
  ["Ask why", "“What made you expect that?”"],
  ["Disagree well", "“Can we test both?”"],
  ["Notice yourself", "“Wait, let me hear the rest.”"],
],
rules: ["Test before you argue.", "Everyone once before anyone twice.", "“I don't know” is a good answer, followed by a test."],

/* Same five questions at the start and the end. Not graded: it measures the session. */
check: [
  { q: "In RAG, what happens before the model writes its answer?",
    o: ["It retrieves the most relevant pieces of your documents", "It is fine-tuned on your documents", "It always searches the whole web", "Nothing: RAG is a longer prompt"] },
  { q: "The answer is wrong, and the chunk holding the right fact never came back. What failed?",
    o: ["Generation", "Retrieval", "The temperature setting", "The chatbot's memory"] },
  { q: "The only relevant chunk comes back at rank 2 of 3. What is Hit@3 for this question?",
    o: ["0.5", "0.33", "1", "2"] },
  { q: "The retrieved source says “24 hours”, the answer says “72 hours”. Which check catches it?",
    o: ["Context recall", "Context precision", "Hit@3", "Faithfulness"] },
  { q: "Why add keyword search (BM25) next to embeddings?",
    o: ["It makes training faster", "It finds exact codes and names like NET-503", "It replaces chunking", "It stops hallucinations by itself"] },
],

/* Pre-work warm-up, RAG QUEST round 1. Same pairs as the pre-work doc. */
quest: {
  concepts: ["Document", "Chunking", "Chunk", "Embedding", "Vector database", "Retrieval", "Generation", "Top-k", "Hallucination", "Hit@3"],
  defs: {
    A: "Cutting text into small pieces",
    B: "Finding the pieces closest to the question",
    C: "The text we trust, like a rules file",
    D: "The LLM writes the answer from the pieces it got",
    E: "A list of numbers that captures what a text means",
    F: "The answer contains something that is not in the sources",
    G: "A store that finds the nearest vectors fast",
    H: "One small piece of a document",
    I: "Did at least one relevant piece appear in the top 3? Yes = 1, no = 0",
    J: "How many pieces we keep, like the best 3",
  },
  forbidden: [
    ["RAG", "retrieval, generation, documents"],
    ["Embedding", "vector, numbers, meaning"],
    ["Chunking", "split, piece, cut"],
    ["Hallucination", "invent, wrong, lie"],
    ["Retrieval failure", "wrong, search, find"],
  ],
},

videos: [
  ["RAG from zero", "DeepFlow, 3 min, start here", "../video/", "The whole pipeline in 3 minutes: chunks, embeddings, hybrid search, reranking, chat, and how to find what broke."],
  ["What is Retrieval-Augmented Generation (RAG)?", "IBM, about 6 min", "https://www.ibm.com/think/videos/rag", "Two problems with an LLM alone (old facts, no source), and how RAG fixes both."],
  ["Vector Databases Simply Explained", "AssemblyAI, about 5 min", "https://www.youtube.com/watch?v=dN0lsF2cvm4", "Text becomes numbers, and similar meanings land close together."],
],

resources: [
  ["Video: RAG from zero (3 minutes)", "../video/", "Watch before the session: the whole pipeline, conversational RAG, and how to find what broke."],
  ["Session slides", "../slides/", "The 25 slides from the session, with a PDF download."],
  ["Lewis et al. (2020): the paper that introduced RAG", "https://www.arxivisual.org/abs/2005.11401", "Visual summary. Model memory plus a searchable document index."],
  ["Gao et al. (2023): RAG survey", "https://www.arxivisual.org/abs/2312.10997", "Visual summary. Naive, Advanced and Modular RAG."],
  ["DeepLearning.AI RAG lecture notes", "https://community.deeplearning.ai/t/rag-lecture-notes/852809", "Slides of the 5-module RAG course."],
  ["AI Architecture Design, Eng Sameh (video playlist)", "https://www.youtube.com/playlist?list=PLfBN40jBVI-U", "5 sessions from MLOps MENA. Session 4 covers RAG: ingestion, chunking, vector DB and guardrails. Session 5 covers deploying it."],
  ["Learn RAG From Scratch (freeCodeCamp, 2.5 h)", "https://www.youtube.com/watch?v=sVcwVQRHIc8", "Lance Martin, LangChain. After today: multi-query, RAG Fusion, HyDE, routing, RAPTOR, ColBERT, CRAG, adaptive RAG."],
  ["Workshop Notebook in Colab", "https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_Workshop_Notebook.ipynb", "The notebook from the session. File, then Save a copy in Drive, to keep your changes."],
  ["RAG from scratch in 5 steps (Colab)", "https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/RAG_From_Scratch.ipynb", "The live demo, no key: chunk, embed, store, retrieve, answer."],
  ["RAG Playground", "https://ragplay.vercel.app/", "Watch splitting, embedding, semantic search and generation step by step, with your own text."],
  ["Renumics RAG (GitHub)", "https://github.com/Renumics/renumics-rag", "Open source. Plots questions and chunks on one embedding map, so you can see why a retrieval missed."],
  ["RAG Visualized (Zack Proser)", "https://zackproser.com/demos/rag-visualized", "Press Play and watch one question travel through the pipeline. Switch semantic, keyword and hybrid search."],
  ["All notebooks with their outputs", "../notebooks/", "Read the results before you run anything."],
  ["r/Rag", "https://www.reddit.com/r/Rag/", "Community for RAG design, chunking, retrieval and evaluation questions."],
  ["r/LLMDevs", "https://www.reddit.com/r/LLMDevs/", "Building with LLMs: evals, gold sets and LLM judges."],
  ["r/learnmachinelearning", "https://www.reddit.com/r/learnmachinelearning/", "Beginner-friendly ML questions."],
  ["Ragas metrics documentation", "https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/", "Exact definitions of faithfulness, response relevancy, context precision and recall."],
  ["LangChain: RAG From Scratch", "https://github.com/langchain-ai/rag-from-scratch", "Notebooks that build RAG step by step."],
  ["MLOps MENA Community", "https://mlopsmena.com/", "Free MLOps and AI learning in Arabic and English, including RAG evaluation and drift."],
  ["Google AI Studio", "https://aistudio.google.com/", "Free Gemini API key. One project per team: the limits are per project, not per key."],
  ["Gemini model deprecations", "https://ai.google.dev/gemini-api/docs/deprecations", "Check which model names still answer before the session."],
],

/* Questions students ask. Short, honest answers. */
faq: [
  ["Why not fine-tune the model instead?", "Fine-tuning changes how a model writes or behaves. RAG changes what it knows right now, and shows sources. Faculty rules change every semester, so RAG fits. Session 5 compares the two."],
  ["Models accept huge inputs now. Why not paste every PDF?", "For a few pages, do it. For a whole faculty: every question pays for every token, it gets slower, the key sentence is buried among the rest, and you get no sources. Retrieval still decides what the model reads."],
  ["How do I choose the chunk size?", "There is no universal number. Start near 300 words with a little overlap, write 20 real questions with the chunk that answers each, change one knob at a time, keep what raises recall. Station 3 is exactly this."],
  ["Does RAG stop hallucinations?", "It reduces them, it doesn't remove them. The model can still ignore, mix or misread a source. That is why faithfulness is measured, and why answers show their sources."],
  ["Why did more overlap make Recall@k go down in the simulator?", "Overlap creates near-duplicate chunks. Recall@k divides by all relevant chunks in the corpus, so the denominator can grow while the top k stays the same size. Hit@k answers a different yes/no question: did at least one relevant chunk appear in the top k?"],
  ["Cosine similarity or dot product?", "With normalised vectors they rank the same way. Use what your embedding model's documentation recommends; most models are meant for cosine."],
  ["Why keep BM25 when embeddings understand meaning?", "Embeddings blur exact strings they rarely saw: codes like NET-503, article numbers, names. BM25 matches them exactly. Hybrid search with RRF keeps both strengths."],
  ["Recall versus precision: which matters more?", "Recall first: a chunk that never comes back can't be used. Raising k raises recall and lowers precision. A reranker then restores precision by sorting the bigger list."],
  ["What is MRR, and why not just accuracy?", "MRR rewards finding the right chunk early: rank 1 scores 1, rank 2 scores 0.5, rank 4 scores 0.25. Position matters because the model reads only the top few."],
  ["Who checks faithfulness on thousands of answers?", "An LLM judge splits the answer into claims and checks each against the retrieved chunks (Ragas works this way). The judge can be wrong too, so compare it with human labels on a sample: that is the take-home."],
  ["Where do golden questions come from?", "Real questions people ask, each paired with the chunk that answers it. 20 to 50 to start. Ask classmates to write them, so they don't copy the document's wording."],
  ["Does it work in Arabic or Derja?", "Use a multilingual embedding model and test with real Derja questions. Expect more tokens per word, and keyword search missing spelling variants like waqtech and wa9tech."],
  ["Do I need a vector database?", "Not for a class project: a few thousand chunks fit in a NumPy array or FAISS in memory. You need one for persistence, metadata filters (year, faculty) and millions of chunks: Chroma, Qdrant or pgvector."],
  ["What about tables, scans and images in PDFs?", "Plain text extraction loses them. Use OCR for scans and a layout-aware parser for tables (Docling, Unstructured), then read a few pages by eye: bad parsing means silent bad retrieval."],
  ["Are my documents safe with an API?", "Your documents and questions are sent to the provider. Read its terms. For private data, run an open model locally or use a provider with a data agreement. Never put an API key in a notebook you share."],
  ["Can I use my Groq key from last session?", "Yes. In Colab add it as a secret named GROQ_API_KEY: the notebook uses Gemini if you have a key, Groq otherwise. On your laptop, groq_rag/ in the repo is last session's main.py plus retrieval, with the same .env and the same two packages."],
  ["What comes after basic RAG?", "Query rewriting, hybrid search and reranking first. Then corrective RAG (check retrieval quality, search again if poor), GraphRAG for multi-hop questions, and agentic RAG where a model decides when and where to search."],
],

transitions: [],
backups: [],
checklist: [],
};
