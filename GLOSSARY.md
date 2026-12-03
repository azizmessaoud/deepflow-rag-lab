# DeepFlow RAG Workshop

The words we use for GenAI Session 4: a 2-hour online workshop where student teams build, test and break a RAG assistant, and learn to tell where a bad answer went wrong.

## Where students work

**Practice Lab**:
The site students use during and after the session: the join form, **Stations**, simulator and visual. Progress is kept only in the student's own browser.
_Avoid_: the lab, docs lab, practice page

**Station**:
One of the five numbered exercises in the **Practice Lab**, each practising one skill.
_Avoid_: exercise, game, level

**Team Notebook**:
The beginner Colab notebook a team's Driver may run after the Python Practice. It is optional.
_Avoid_: the notebook, Colab

**Production Notebook**:
The engineers-only notebook that rebuilds the pipeline with production tools and metrics.
_Avoid_: Production lab, advanced lab

## Diagnosing a bad answer

**Retrieval failure**:
A bad answer where the passage holding the needed fact never reached the model.
_Avoid_: search bug, missing context

**Generation failure**:
A bad answer where the needed passage was retrieved, but the model ignored, mixed up or overstated it.
_Avoid_: model bug, hallucination (too broad)

## Retrieval metrics

**Hit@k**:
Per question, 1 if at least one relevant passage appears in the top k, otherwise 0.
_Avoid_: Recall@k (for this yes/no measure), hit rate

**Recall@k**:
Relevant passages found in the top k divided by all relevant passages labelled in the corpus.
_Avoid_: hit rate, coverage
