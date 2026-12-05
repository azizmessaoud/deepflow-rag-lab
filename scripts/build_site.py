"""Build the static workshop site into _site/.

Pages (live order: slides, visual diagrams, video, Colab, Kahoot; the rest under resources/):
  index.html               Start: the five steps, in order
  resources/index.html     after-the-session material and the facilitator's pages (facilitator/ redirects here)
  visual/, simulator/      copied from docs/, with the site's step bar added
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

# The live session, in order, then everything else under Resources.
NAV = [("", "Start"), ("slides/", "1 Slides"), ("visual/", "2 Diagrams"), ("video/", "3 Video"), ("notebooks/", "4 Colab"),
       ("kahoot/", "5 Kahoot"), ("resources/", "Resources")]


def page(title, body, depth, active):
    up = "../" * depth
    if active and active not in {href for href, _ in NAV}:
        active = "resources/"  # plan, teach, guide, FAQ and the Practice Lab are listed on the Resources page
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


def step_bar(active):
    """A slim bar with the site's navigation, for the standalone pages copied from docs/ (one folder down)."""
    links = "".join(f'<a href="../{href}"{" class=on" if href == active else ""}>{label}</a>' for href, label in NAV)
    return ('<style>.dfbar{position:relative;z-index:50;display:flex;gap:4px;flex-wrap:wrap;align-items:center;padding:8px 16px;'
            'background:#0B183B;border-bottom:1px solid #24407F;font:14px/1.4 Inter,system-ui,sans-serif}'
            '.dfbar a{color:#9DB0D6;text-decoration:none;padding:4px 10px;border-radius:7px}'
            '.dfbar a:hover,.dfbar a.on{background:#FF9F40;color:#0B183B}</style>'
            f'<nav class="dfbar" aria-label="Workshop steps">{links}</nav>')


NEXT = {  # where each live step sends you next
    "visual": ('Your turn: <a href="../simulator/">guess what search finds in the simulator</a>. '
               'Then step 3: <a href="../video/">the video</a>.'),
    "simulator": 'Next, step 3: <a href="../video/">the video, RAG in 5 minutes</a>.',
    "video": 'Next, step 4: <a href="../notebooks/">build your RAG chatbot in Colab</a>.',
}


def add_step_bar(path, active, nxt=""):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + step_bar(active), text, count=1)
    if nxt:
        box = ('<div style="max-width:1100px;margin:32px auto 40px;padding:16px 20px;border:1px solid #FF9F40;border-radius:12px;'
               f'background:#12275A;color:#F4F7FD;font:16px/1.6 Inter,system-ui,sans-serif" class="dfnext">{nxt}</div>'
               '<style>.dfnext a{color:#FF9F40}</style>')
        text = text.replace("</body>", box + "</body>", 1)
    path.write_text(text, encoding="utf-8")


def redirect(folder, target):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
        f'<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head>'
        f'<body><p>This page moved: <a href="{target}">{target}</a></p></body></html>\n', encoding="utf-8")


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
            .replace("](RAG_WORKSHOP_GUIDE.md)", f"]({up}guide/)").replace("](facilitator/)", f"]({up}resources/)").replace("](SESSION_PLAN.md)", f"]({up}plan/)"))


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
            f'and diagnoses retrieval vs generation failures. 8 checks with hints.</span><p>{buttons(main[0], main[2])}</p></div>') if main else ""
    items = "".join(
        f'<div class="card"><b>{html.escape(title)}</b><span>{"With outputs from the latest automatic run" if ran else "Without outputs (not executed in this build)"}</span>'
        f'<p>{buttons(nb, ran)}</p></div>' for nb, title, ran in rows if nb.stem != MAIN)
    body = f"""<h1>4. Colab: build your RAG chatbot</h1>
{lead}
<details class="more" id="extras"><summary>Other notebooks (optional, after the session)</summary>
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
Saturday 5 December, 14:00–16:00. Five steps, in this order.</p>
<div class="cards">
<a class="card" href="slides/"><i>14:05</i><b>1. Slides</b><span>The story of one question: “When is the retake session?”</span></a>
<a class="card" href="visual/"><i>14:30</i><b>2. Diagrams</b><span>Click through the pipeline together, then the <u>simulator</u></span></a>
<a class="card" href="video/"><i>14:50</i><b>3. Video</b><span>RAG explained in 5 minutes</span></a>
<a class="card" href="notebooks/"><i>15:00</i><b>4. Colab</b><span>Build your own RAG chatbot. No key, no cost</span></a>
<a class="card" href="kahoot/"><i>15:40</i><b>5. Kahoot</b><span>12 questions on your phone</span></a>
</div>
<p>Step 2 ends in the <a href="simulator/">simulator</a>: guess what search finds, then reveal it.</p>
<p style="color:var(--muted)">After the session: the <a href="lab/">Practice Lab</a>, the FAQ and more on the <a href="resources/">Resources</a> page.</p>"""
    (SITE / "index.html").write_text(page("Start", cards, 0, ""), encoding="utf-8")

    # standalone pages: give them the site's step bar
    for name, active in (("visual", "visual/"), ("simulator", "visual/"), ("video", "video/"),
                         ("deep", "resources/"), ("explain", "resources/")):
        add_step_bar(SITE / name / "index.html", active, NEXT.get(name, ""))

    # relative README links point at the repo root; the resources page is one folder down
    readme_html = re.sub(r'(href|src)="(?!https?:|#|\.\./|mailto:)', r'\1="../', md(readme))
    res = f"""<h1>Resources</h1>
<p>Not part of the live sequence. The five steps are in the menu above.</p>
<h2>After the session</h2>
<div class="cards">
<a class="card" href="../lab/"><b>Practice Lab</b><span>Five stations: name the failure, compute Hit@3 and Recall@3, tune under a budget, hunt a hallucination, spot drift. Plus a warm-up quest and a cheat sheet.</span></a>
<a class="card" href="../simulator/"><b>Simulator</b><span>The search engine in your browser. Change one setting and watch the results change.</span></a>
<a class="card" href="../deep/"><b>RAG in depth</b><span>One question through all 8 steps, computed live</span></a>
<a class="card" href="../explain/"><b>Chunking, embeddings, cosine</b><span>Explained with sliders</span></a>
<a class="card" href="../faq/"><b>FAQ</b><span>Questions students ask, and fixes</span></a>
<a class="card" href="../notebooks/#extras"><b>Other notebooks</b><span>5-step demo, Python practice, Team and Production notebooks</span></a>
</div>
<h2>For the facilitator</h2>
<div class="cards">
<a class="card" href="../plan/"><b>Session plan</b><span>Minute by minute, and what to cut if you run late</span></a>
<a class="card" href="../slides/"><b>Slides with speaker notes</b><span>Press N to show what to say on each slide</span></a>
<a class="card" href="../teach/"><b>Teach the notebook</b><span>Cell by cell: what it does, what to say, the answer key</span></a>
<a class="card" href="../notebooks/RAG_Workshop_Notebook.html"><b>Notebook with outputs</b><span>Read every result before you run it live</span></a>
<a class="card" href="../kahoot/"><b>Kahoot file and answers</b><span>Import the spreadsheet into Kahoot</span></a>
<a class="card" href="../guide/"><b>Workshop guide</b><span>When to use RAG, design trade-offs</span></a>
</div>
<details class="more"><summary>Communities, links and sources (the repository README)</summary>
{readme_html}
</details>"""
    (SITE / "resources").mkdir()
    (SITE / "resources" / "index.html").write_text(page("Resources", res, 1, "resources/"), encoding="utf-8")
    redirect(SITE / "facilitator", "../resources/")  # old links keep working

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
