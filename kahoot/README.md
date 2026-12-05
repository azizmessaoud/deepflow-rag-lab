# Kahoot: RAG & Evaluation (15:40, 10 minutes)

Import `rag_session4_kahoot.xlsx` in Kahoot: **Create → Import spreadsheet**. 12 questions, 20 to 30 seconds each. Target: 70% class average.

| # | Question | Correct answer | Goal |
|---|---|---|---|
| 1 | RAG in one line: before the AI answers, it… | Looks up the right pages, then answers from them | RAG loop |
| 2 | Why do we cut documents into chunks? | So search can return small, precise passages | chunking |
| 3 | Chunk size 100, overlap 20. Where does the 2nd chunk start? | 80 | chunking |
| 4 | An embedding is… | A list of numbers that stands for meaning | embeddings |
| 5 | "Borrow a book" vs "take items home from the library": embeddings say they are… | Close in meaning | embeddings |
| 6 | Which search finds an exact code like AUTH-401 best? | Keyword search (BM25) | hybrid search |
| 7 | Top-k = 3 means the search… | Keeps the 3 closest chunks | top-k |
| 8 | Hit@3 = 1 for a question when… | At least one of the top 3 chunks has the answer | Hit@3 |
| 9 | 2 chunks hold the answer; 1 is in your top 3. Recall@3 = ? | 0.5 | Recall@3 |
| 10 | The right chunk says 5 books; the bot says 10. Which failure? | Generation failure | diagnosis |
| 11 | The chunks are about clubs, the question is about internships. Which failure? | Retrieval failure | diagnosis |
| 12 | No page says the faculty's colour. The correct answer is… | "I don't know" | I don't know |

After questions 10 to 12, ask the room the one diagnostic question: *was the needed fact in the retrieved chunks?*
