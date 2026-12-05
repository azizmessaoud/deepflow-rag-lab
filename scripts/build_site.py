"""Build the static workshop site into _site/.

Pages:
  index.html               README, rendered, with cards to everything else
  visual/, simulator/      copied from docs/
  faq/index.html           FAQ.md + RAG_FAQ.md
  notebooks/<name>.html    each notebook, with outputs if the CI run executed it
  notebooks/<name>.ipynb   the notebook itself, for download

Run locally:  python scripts/build_site.py   (needs: pip install markdown nbconvert)
"""
import html
import json
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
EXECUTED = ROOT / "_executed"

CSS = """
:root{--bg:#0B183B;--card:#12275A;--line:#24407F;--ink:#F4F7FD;--muted:#9DB0D6;--orange:#FF9F40;--blue:#7FA6FF}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
header{border-bottom:1px solid var(--line);background:linear-gradient(135deg,#05378E,#0B183B 75%)}
.wrap{max-width:1060px;margin:0 auto;padding:0 24px}
header .wrap{display:flex;align-items:center;gap:18px;padding-top:18px;padding-bottom:18px;flex-wrap:wrap}
header img{width:44px;height:44px;border-radius:10px}
header b{font-family:"Space Grotesk",system-ui,sans-serif;font-size:20px}
nav{display:flex;gap:6px;flex-wrap:wrap;margin-left:auto}
nav a{color:var(--muted);text-decoration:none;padding:6px 12px;border-radius:8px;font-size:14px}
nav a:hover,nav a.on{background:var(--orange);color:#0B183B}
main{padding:28px 0 60px}
h1,h2,h3{font-family:"Space Grotesk",system-ui,sans-serif;line-height:1.2}
h1{font-size:36px}h2{font-size:26px;margin-top:40px;border-top:1px solid var(--line);padding-top:24px}h3{font-size:19px;margin-top:26px}
a{color:var(--blue)}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:14.5px;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--card)}
code{font-family:"JetBrains Mono",ui-monospace,monospace;background:#0A1733;padding:1px 5px;border-radius:5px;font-size:.92em}
pre{background:#0A1733;border:1px solid var(--line);border-radius:10px;padding:14px;overflow-x:auto}
pre code{background:none;padding:0}
blockquote{border-left:4px solid var(--orange);margin:16px 0;padding:6px 16px;background:rgba(255,159,64,.08)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin:18px 0 8px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--orange)}
.card b{color:var(--orange);font-family:"Space Grotesk",system-ui,sans-serif;font-size:17px}
.card span{display:block;color:var(--muted);font-size:14px;margin-top:4px}
.card i{display:table;font-style:normal;font-size:12px;font-weight:600;color:var(--bg,#0B183B);background:var(--orange);border-radius:6px;padding:1px 7px;margin-bottom:6px}
.colab{display:inline-block;background:var(--orange);color:#0B183B;font-weight:700;border-radius:8px;padding:8px 14px;text-decoration:none;margin:6px 8px 6px 0}
.colab.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
details.more{margin:24px 0;border:1px solid var(--line);border-radius:12px;padding:10px 16px}details.more summary{cursor:pointer;font-weight:600}
.toc{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px 18px;margin:16px 0}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:13px;padding:18px 0}
iframe.nb{width:100%;height:85vh;border:1px solid var(--line);border-radius:12px;background:#fff}
"""

NAV = [("", "Start"), ("slides/", "1 Learn"), ("video/", "2 Watch"), ("lab/", "3 Practice"), ("notebooks/", "4 Build"),
       ("kahoot/", "5 Quiz"), ("facilitator/", "Facilitator")]


def page(title, body, depth, active):
    up = "../" * depth
    if active and active not in {href for href, _ in NAV}:
        active = "facilitator/"  # plan, teach, guide and FAQ live under the facilitator page
    nav = "".join(f'<a href="{up}{href}" class="{"on" if href == active else ""}">{label}</a>' for href, label in NAV)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)} · DeepFlow RAG</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="wrap"><img src="{up}assets/deepflow-logo.png" alt="DeepFlow logo"><b>DeepFlow · RAG &amp; Evaluation</b><nav>{nav}</nav></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">DeepFlow AI club · GenAI Session 4 · built automatically from the repository on every push</div></footer>
</body></html>"""


def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])


REPO = "https://github.com/azizmessaoud/deepflow-rag-lab"
COLAB = "https://colab.research.google.com/github/azizmessaoud/deepflow-rag-lab/blob/main/notebooks/"


def site_links(text, depth=0):
    """README links point at github.io paths; inside the site, use relative ones.
    depth is how many folders below the site root the page lives."""
    up = "../" * depth
    text = re.sub(r"https://[\w-]+\.github\.io/deepflow-rag-lab/", up, text)
    text = text.replace("](groq_rag/)", f"]({REPO}/tree/main/groq_rag)")
    text = text.replace("](.github/workflows/site.yml)", f"]({REPO}/blob/main/.github/workflows/site.yml)")
    return (text.replace("](FAQ.md)", f"]({up}faq/)").replace("](RAG_FAQ.md)", f"]({up}faq/#rag-faq-and-troubleshooting)")
            .replace("](RAG_WORKSHOP_GUIDE.md)", f"]({up}guide/)").replace("](SESSION_PLAN.md)", f"]({up}plan/)"))


def build_notebooks():
    out = SITE / "notebooks"
    out.mkdir(parents=True, exist_ok=True)
    try:
        from nbconvert import HTMLExporter
        exporter = HTMLExporter(template_name="lab")
    except Exception as exc:  # nbconvert missing: link the raw notebooks only
        print("nbconvert unavailable:", exc)
        exporter = None
    rows = []
    for nb in sorted((ROOT / "notebooks").glob("*.ipynb")):
        shutil.copy(nb, out / nb.name)
        src = EXECUTED / nb.name if (EXECUTED / nb.name).exists() else nb
        ran = src != nb
        if exporter:
            body, _ = exporter.from_filename(str(src))
            (out / f"{nb.stem}.html").write_text(body, encoding="utf-8")
        cells = json.loads(nb.read_text(encoding="utf-8"))["cells"]
        title = next(("".join(c["source"]).splitlines()[0].lstrip("# ") for c in cells if c["cell_type"] == "markdown"), nb.stem)
        rows.append((nb, title, ran))
    link = (lambda nb: f"{nb.stem}.html") if exporter else (lambda nb: nb.name)
    MAIN = "RAG_Workshop_Notebook"
    def buttons(nb, ran):
        return (f'<a class="colab" href="{COLAB}{nb.name}">Open in Colab</a>'
                f'<a class="colab ghost" href="{link(nb)}">{"Read it with outputs" if ran else "Read it"}</a>'
                f'<a class="colab ghost" href="{nb.name}" download>Download .ipynb</a>')
    main = next((r for r in rows if r[0].stem == MAIN), None)
    lead = (f'<div class="card"><b>The one notebook for the session: {html.escape(main[1])}</b>'
            f'<span>15:00–15:40. No API key, no cost. Builds search, measures Hit@3 and Recall@3, tests a question with no answer, '
            f'and diagnoses retrieval vs generation failures. 8 checks with hints. '
            f'<a href="../teach/">Teach it cell by cell</a>.</span><p>{buttons(main[0], main[2])}</p></div>') if main else ""
    items = "".join(
        f'<div class="card"><b>{html.escape(title)}</b><span>{"With outputs from the latest automatic run" if ran else "Without outputs (not executed in this build)"}</span>'
        f'<p>{buttons(nb, ran)}</p></div>' for nb, title, ran in rows if nb.stem != MAIN)
    body = f"""<h1>4. Build: the notebook</h1>
{lead}
<details class="more" id="extras"><summary>Other notebooks (optional, not used in the session)</summary>
<p>Each notebook runs top to bottom on a CPU machine every time the repository changes, so you can read real outputs here before opening it yourself.
Cells that call Gemini need the repository's <code>GEMINI_API_KEY</code> secret; without it they show an error and every retrieval and metric cell still runs.</p>
<div class="cards">{items}</div>
</details>
<p>In Colab: File → Save a copy in Drive before you start.</p>"""
    groq = EXECUTED / "groq_eval.txt"
    if groq.exists():
        body += ("<h2>groq_rag/evaluate.py, latest automatic run</h2>"
                 "<p>BM25 retrieval on the 15 practice questions at three chunk sizes (no API key needed).</p>"
                 f"<pre><code>{html.escape(groq.read_text(encoding='utf-8'))}</code></pre>")
    (out / "index.html").write_text(page("Notebooks", body, 1, "notebooks/"), encoding="utf-8")


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    for name in ("visual", "simulator", "lab", "explain", "slides", "video", "deep"):
        shutil.copytree(ROOT / "docs" / name, SITE / name)
    shutil.copytree(ROOT / "assets", SITE / "assets")

    readme = site_links((ROOT / "README.md").read_text(encoding="utf-8"), 1)
    readme = re.sub(r"^<p align=\"center\"><img src=\"assets/deepflow-logo.png\"[^\n]*\n", "", readme)
    cards = f"""<h1>RAG from zero</h1>
<p style="font-size:18px">RAG lets a chatbot read your documents before it answers, like an open-book exam.
Saturday 5 December, 14:00–16:00. Follow the five steps in order.</p>
<div class="cards">
<a class="card" href="lab/#learn"><i>14:05</i><b>1. Learn</b><span>The slides, then the visual diagrams</span></a>
<a class="card" href="video/"><i>14:30</i><b>2. Watch</b><span>RAG explained in 5 minutes, then the <u>simulator</u></span></a>
<a class="card" href="lab/"><i>14:40</i><b>3. Practice</b><span>Lab Stations 1 and 2, in teams</span></a>
<a class="card" href="{COLAB}RAG_Workshop_Notebook.ipynb"><i>15:00</i><b>4. Build</b><span>Your own RAG chatbot in Colab. No key, no cost</span></a>
<a class="card" href="kahoot/"><i>15:40</i><b>5. Quiz</b><span>Kahoot, 12 questions</span></a>
</div>
<p>The simulator for step 2: <a href="simulator/">guess what search finds, then reveal it</a>. The <a href="lab/#learn">Lab’s Learn page</a> has steps 1 to 4 in one place.</p>
<p style="color:var(--muted)">Running the session? Everything for the facilitator is on the <a href="facilitator/">Facilitator</a> page.</p>"""
    (SITE / "index.html").write_text(page("Start", cards, 0, ""), encoding="utf-8")

    # relative README links point at the repo root; the facilitator page is one folder down
    readme_html = re.sub(r'(href|src)="(?!https?:|#|\.\./|mailto:)', r'\1="../', md(readme))
    fac = f"""<h1>Facilitator</h1>
<p>What you need to run the session, in the order you need it. Students do not need this page.</p>
<h2>Run the session</h2>
<div class="cards">
<a class="card" href="../plan/"><b>Session plan</b><span>Minute by minute, and what to cut if you run late</span></a>
<a class="card" href="../slides/"><b>1 · Slides with speaker notes</b><span>Press N to show what to say on each slide</span></a>
<a class="card" href="../lab/visual/index.html"><b>1b · Visual diagrams</b><span>Click through the pipeline step by step, right after the slides</span></a>
<a class="card" href="../video/"><b>2 · Video</b><span>5 minutes, at 14:30 before the simulator</span></a>
<a class="card" href="../teach/"><b>3 · Teach the notebook</b><span>Cell by cell: what it does, what to say, the answer key</span></a>
<a class="card" href="../notebooks/RAG_Workshop_Notebook.html"><b>Notebook with outputs</b><span>Read every result before you run it live</span></a>
<a class="card" href="../kahoot/"><b>4 · Kahoot file and answers</b><span>Import the spreadsheet into Kahoot</span></a>
<a class="card" href="../faq/"><b>FAQ</b><span>Questions students ask, and fixes</span></a>
</div>
<h2>Go deeper (optional)</h2>
<div class="cards">
<a class="card" href="../deep/"><b>RAG in depth</b><span>One question through every step, computed live. Use it if students want more.</span></a>
</div>
<details class="more"><summary>Older material, not needed for the session</summary>
<div class="cards">
<a class="card" href="../explain/"><b>Chunking, embeddings, cosine</b><span>Explained with sliders</span></a>
<a class="card" href="../guide/"><b>Workshop guide</b><span>When to use RAG, design trade-offs</span></a>
<a class="card" href="../notebooks/#extras"><b>Other notebooks</b><span>5-step demo, Python practice, Team and Production notebooks</span></a>
</div>
<h2>Resources, communities and sources</h2>
{readme_html}
</details>"""
    (SITE / "facilitator").mkdir()
    (SITE / "facilitator" / "index.html").write_text(page("Facilitator", fac, 1, "facilitator/"), encoding="utf-8")

    for name, src, title in (("teach", "TEACHING_GUIDE.md", "Teach the notebook"), ("kahoot", "kahoot/README.md", "Kahoot")):
        (SITE / name).mkdir(exist_ok=True)
        text = site_links((ROOT / src).read_text(encoding="utf-8"), 1)
        if name == "kahoot":
            shutil.copy(ROOT / "kahoot" / "rag_session4_kahoot.xlsx", SITE / "kahoot" / "rag_session4_kahoot.xlsx")
            text = text.replace("Import `rag_session4_kahoot.xlsx`", "Download [rag_session4_kahoot.xlsx](rag_session4_kahoot.xlsx), then import it")
        else:
            text = text.replace("Import `kahoot/rag_session4_kahoot.xlsx` from the repository", "Download the [Kahoot spreadsheet](../kahoot/rag_session4_kahoot.xlsx) and import it")
        (SITE / name / "index.html").write_text(page(title, md(text), 1, name + "/"), encoding="utf-8")

    guide = (ROOT / "RAG_WORKSHOP_GUIDE.md").read_text(encoding="utf-8")
    guide = site_links(guide, 1)
    for source, target in (
        ("](docs/visual/index.html)", "](../visual/)"),
        ("](docs/lab/index.html)", "](../lab/)"),
    ):
        guide = guide.replace(source, target)
    (SITE / "guide").mkdir()
    (SITE / "guide" / "index.html").write_text(page("Workshop guide", md(guide), 1, "guide/"), encoding="utf-8")

    plan = site_links((ROOT / "SESSION_PLAN.md").read_text(encoding="utf-8"), 1).replace("](README.md#", "](../#")
    (SITE / "plan").mkdir()
    (SITE / "plan" / "index.html").write_text(page("Session plan", md(plan), 1, "plan/"), encoding="utf-8")

    faq = (ROOT / "FAQ.md").read_text(encoding="utf-8") + "\n\n" + (ROOT / "RAG_FAQ.md").read_text(encoding="utf-8")
    (SITE / "faq").mkdir()
    (SITE / "faq" / "index.html").write_text(page("FAQ", md(site_links(faq, 1)), 1, "faq/"), encoding="utf-8")

    build_notebooks()
    (SITE / ".nojekyll").write_text("")
    print("site built:", sorted(str(p.relative_to(SITE)) for p in SITE.rglob("*.html")))


if __name__ == "__main__":
    main()
