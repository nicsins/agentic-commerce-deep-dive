#!/usr/bin/env python3
"""Build the static site into docs/. Requires Python 3, beautifulsoup4 and Node.js."""
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag
import collections, html, json, re, shutil, subprocess

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
BASE = "https://nicsins.github.io/agentic-commerce-deep-dive/"
REPO = "https://github.com/nicsins/agentic-commerce-deep-dive"
OUT.mkdir(exist_ok=True)
raw = (ROOT / "content" / "DEEP-DIVE.md").read_bytes()
md = raw.decode("utf-8")
esc = lambda s: html.escape(str(s), quote=True)

def render(doc=None, inline=None):
    payload = {"inline": inline or []}
    if doc is not None:
        payload["doc"] = doc
    p = subprocess.run(["node", str(ROOT / "scripts" / "render.cjs")], input=json.dumps(payload),
                       text=True, capture_output=True, check=True)
    return json.loads(p.stdout)

def slug(h):
    h = re.sub(r"<[^>]+>", "", h).strip().lower()
    h = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"[\x60*]", "", h)
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")

# Source labels include 3-dates, 6b, 10b and 13b, so render that list separately.
source_match = re.search(r"(?ms)^## Sources\n(.*?)(?=^## |\Z)", md)
sources = []
source_doc = md
if source_match:
    kept = []
    for line in source_match.group(1).splitlines(keepends=True):
        m = re.match(r"^(\d+(?:[a-z]|-[a-z]+)?)\. (.*?)(\r?\n)?$", line)
        if m:
            if not sources:
                kept.append("\nACDDSOURCELISTPLACEHOLDER\n\n")
            sources.append((m.group(1), m.group(2)))
        else:
            kept.append(line)
    source_doc = md[:source_match.start(1)] + "".join(kept) + md[source_match.end(1):]

r = render(source_doc, [text for _, text in sources])
soup = BeautifulSoup(r["html"], "html.parser")

# Preserve literal placeholders such as <chainId> that Markdown passes through as HTML.
allowed = set("""a abbr b blockquote br code dd del details div dl dt em h1 h2 h3 h4 h5 h6 hr i img
input kbd li ol p pre s samp small span strong sub summary sup table tbody td tfoot th thead tr u ul""".split())
for tag in list(soup.find_all(True)):
    if tag.name not in allowed:
        print("Unexpected HTML element:", tag.name)
        raise SystemExit("Unsupported HTML element in source")

placeholder = next((p for p in soup.find_all("p") if p.get_text() == "ACDDSOURCELISTPLACEHOLDER"), None)
if sources:
    ul = soup.new_tag("ul", attrs={"class": "sources"})
    for (label, _), body in zip(sources, r["inline"]):
        li = soup.new_tag("li", id="source-" + label)
        item = BeautifulSoup('<span class="source-label">[' + esc(label) + "]</span> " + body, "html.parser")
        for child in list(item.contents):
            li.append(child.extract())
        ul.append(li)
    placeholder.replace_with(ul)
source_ids = {label for label, _ in sources}

HEADINGS = ["h1", "h2", "h3", "h4", "h5", "h6"]
headings = []
seen = collections.Counter()
for h in soup.find_all(HEADINGS):
    base = slug(h.get_text())
    n = seen[base]
    seen[base] += 1
    ident = base if n == 0 else f"{base}-{n}"
    # A standalone legacy anchor immediately before a heading may have the same ID.
    dup = soup.find(id=ident)
    if dup is not None:
        del dup["id"]
        dup.decompose()
    h["id"] = ident
    headings.append({"level": int(h.name[1]), "id": ident, "text": h.get_text()})

# Verify against an independent scan of the Markdown headings.
md_heads = []
fence = None
for line in md.splitlines():
    st = line.lstrip()
    fm = re.match(r"^(\x60{3,}|~{3,})", st)
    if fm:
        if fence is None:
            fence = fm.group(1)
        elif st.startswith(fence):
            fence = None
        continue
    if fence is None:
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            md_heads.append(slug(m.group(2)))
seen = collections.Counter()
expected = []
for s in md_heads:
    n = seen[s]; seen[s] += 1
    expected.append(s if n == 0 else f"{s}-{n}")
actual = [h["id"] for h in headings]
if actual != expected:
    diff = [(a, b) for a, b in zip(actual, expected) if a != b]
    raise SystemExit(f"Heading slug mismatch: {diff[:10]} ({len(actual)} vs {len(expected)})")

# Link numbered citations without touching code, existing links or the source list.
missing_cites = set()
for node in list(soup.find_all(string=True)):
    if not isinstance(node, NavigableString) or node.__class__.__name__ != "NavigableString":
        continue
    if node.find_parent(["a", "code", "pre", "script", "style"]):
        continue
    if node.find_parent("ul", class_="sources"):
        continue
    text = str(node)
    pattern = r"\[(\d+(?:[a-z]|-dates)?)\]"
    if not re.search(pattern, text):
        continue
    def cite(m):
        label = m.group(1)
        if label in source_ids:
            return f'<a class="cite" href="#source-{label}">[{label}]</a>'
        missing_cites.add(label)
        return esc(m.group(0))
    parts = []
    last = 0
    for m in re.finditer(pattern, text):
        parts.append(esc(text[last:m.start()]))
        parts.append(cite(m))
        last = m.end()
    parts.append(esc(text[last:]))
    frag = BeautifulSoup("".join(parts), "html.parser")
    for child in list(frag.contents):
        node.insert_before(child.extract())
    node.extract()

def inline_plain(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[\x60]", "", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"\1", s)
    return html.unescape(s).strip()

glossary = []
examples = {}
section = None
level = None
for line in md.splitlines():
    if line.startswith("## "):
        section = line[3:].strip()
    elif section == "Terminology" and line.startswith("### "):
        level = {"Basics": "basic", "Builder terms": "builder"}.get(line[4:].strip())
    if section == "Terminology":
        m = re.match(r'^- <a id="([^"]+)"></a>\*\*(.+?)\*\* — (.*)$', line)
        if m:
            if level is None:
                raise SystemExit("Glossary entry without a level: " + m.group(1))
            anchor, term, rest = m.groups()
            definition = re.split(r" \*In practice:\*| Related: | \[First use:", rest, maxsplit=1)[0]
            definition = re.sub(r"(?:\s*\[\d+(?:[a-z]|-dates)?\])+\s*$", "", definition).strip()
            glossary.append({"term": inline_plain(term), "definition": inline_plain(definition),
                             "level": level, "anchor": anchor})
            ex = re.search(r"\*In practice:\*\s*(.*?)(?= Related: | \[First use:|$)", rest)
            if ex:
                examples[anchor] = inline_plain(ex.group(1))
            li = soup.find(id=anchor).find_parent("li")
            li["class"] = ["term"]
            li["data-level"] = level
            li["data-letter"] = inline_plain(term)[0].upper()
expected_terms = re.findall(r'<a id="(term-[^"]+)"', md)
if [g["anchor"] for g in glossary] != expected_terms:
    raise SystemExit("Glossary extraction did not match the Terminology anchors")
by_anchor = {g["anchor"]: g for g in glossary}

for a in soup.find_all("a", href=True):
    href = a["href"]
    if href.startswith("#term-") and href[1:] in by_anchor:
        parent_term = a.find_parent("li", class_="term")
        if parent_term is None:
            a["class"] = ["term-tip"]
            a["data-term"] = href[1:]

def add_fragment(target, markup, before=False):
    frag = BeautifulSoup(markup, "html.parser")
    for child in list(frag.contents):
        if before:
            target.insert_before(child.extract())
        else:
            target.insert_after(child.extract())
            target = target.next_sibling
    return target

letters = sorted({g["term"][0].upper() for g in glossary})
glossary_controls = f"""
<div id="glossary-controls" class="panel" hidden>
<form role="search" aria-label="Search terminology" onsubmit="return false">
<div class="filters">
<div><label for="glossary-search">Search terminology</label>
<input id="glossary-search" type="search" placeholder="Search all terms, e.g. wallet" autocomplete="off"></div>
<div><label for="glossary-level">Group</label>
<select id="glossary-level"><option value="">All terms</option><option value="basic">Basics</option><option value="builder">Builder terms</option></select></div>
<div><label for="glossary-letter">First letter</label>
<select id="glossary-letter"><option value="">All letters</option>{''.join(f'<option>{esc(x)}</option>' for x in letters)}</select></div>
</div>
<div class="filter-status"><span id="glossary-count" role="status" aria-live="polite"></span>
<button type="button" id="glossary-clear">Clear filters</button></div>
</form>
</div>"""
basics = soup.find(id="basics")
add_fragment(basics, glossary_controls, before=True)

fields = json.loads((ROOT / "scripts" / "savings-fields.json").read_text())
main_fields = ["watches", "polls", "remaining", "kb", "cost", "bandwidth", "service"]
def field_html(f):
    ident = "calc-" + f["k"]
    return f"""<div class="field"><label for="{ident}">{esc(f['label'])}</label>
<input id="{ident}" name="{esc(f['k'])}" type="number" min="0" step="{'1' if f['k']=='watches' else 'any'}" inputmode="decimal"
value="{esc(f['v'])}" placeholder="{'Not entered' if f.get('optional') else 'Enter a value'}" aria-describedby="{ident}-note">
<small id="{ident}-note">{esc(f['note'])}</small></div>"""

calculator = f"""
<div id="savings-calculator" class="panel" hidden>
<p class="panel-title">Savings calculator</p>
<div class="actions"><button type="button" id="calc-example">Load illustrative scenario</button>
<button type="button" id="calc-reset">Reset</button></div>
<form id="calc-form" novalidate>
<div class="fields">{''.join(field_html(f) for f in fields if f['k'] in main_fields)}</div>
<details><summary>Energy, carbon and other cost inputs</summary>
<div class="fields">{''.join(field_html(f) for f in fields if f['k'] not in main_fields)}</div></details>
</form>
<div id="calc-output" aria-live="polite"></div>
</div>"""
saved = next(p for p in soup.find_all("p") if p.get_text().startswith("The interactive Page provides a calculator"))
add_fragment(saved, calculator)

for table in list(soup.find_all("table")):
    wrapper = soup.new_tag("div", attrs={"class": "table-wrap", "tabindex": "0", "role": "region"})
    prev = table.find_previous(HEADINGS)
    wrapper["aria-label"] = "Table: " + (prev.get_text() if prev else "Agentic Commerce Deep Dive")
    table.wrap(wrapper)

diagrams_path = ROOT / "scripts" / "diagrams.json"
diagrams = json.loads(diagrams_path.read_text()) if diagrams_path.exists() else {}
import hashlib
for code in soup.select("pre > code"):
    pre = code.parent
    classes = code.get("class", [])
    lang = next((c[len("language-"):] for c in classes if c.startswith("language-")), "")
    if lang == "mermaid":
        key = hashlib.sha256(code.get_text().encode()).hexdigest()
        svg = diagrams.get(key)
        if svg:
            fig = BeautifulSoup(
                '<figure class="diagram">' + svg + '<details><summary>Diagram source</summary>' + str(pre) + '</details></figure>',
                "html.parser")
            pre.replace_with(fig)
            continue
    pre["tabindex"] = "0"

toc = ['<ul>']
open_sub = False
first = True
for h in headings:
    if h["level"] == 1:
        continue
    link = f'<a href="#{esc(h["id"])}">{esc(h["text"])}</a>'
    if h["level"] == 2:
        if open_sub:
            toc.append("</ul>"); open_sub = False
        if not first:
            toc.append("</li>")
        cls = ' class="toc-part"' if h["text"].startswith("Part ") else ""
        toc.append(f"<li{cls}>{link}")
        first = False
    else:
        if not open_sub:
            toc.append("<ul>"); open_sub = True
        toc.append(f"<li>{link}</li>")
if open_sub:
    toc.append("</ul>")
if not first:
    toc.append("</li>")
toc.append("</ul>")
toc_html = "".join(toc)

title = headings[0]["text"]
h1 = soup.find("h1")
h1.extract()
summary = "A sourced guide to agentic commerce, covering AI agent payment protocols and the identity, discovery, communication and compliance layers around them."

def json_script(obj):
    return json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")

tips = {g["anchor"]: {"term": g["term"], "definition": g["definition"], "example": examples.get(g["anchor"], "")}
        for g in glossary}
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(summary)}">
<link rel="canonical" href="{BASE}">
<link rel="alternate" type="text/markdown" href="deep-dive.md" title="Full guide in Markdown">
<link rel="license" href="https://creativecommons.org/licenses/by/4.0/">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="assets/style.css">
<script src="assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
<div class="header-inner">
<a class="brand" href="#{esc(headings[0]['id'])}">Agentic Commerce Deep Dive</a>
<nav aria-label="Site resources">
<a href="#contents">Contents</a>
<a href="#terminology">Terminology</a>
<a href="deep-dive.md" type="text/markdown">Markdown</a>
<a href="llms.txt" type="text/plain">llms.txt</a>
<a href="{REPO}/blob/main/CONTRIBUTING.md">Contribute</a>
</nav>
</div>
</header>
<div class="layout">
<aside class="sidebar">
<nav id="contents" aria-label="Table of contents">
<details id="toc-details" open><summary>Contents</summary>{toc_html}</details>
</nav>
</aside>
<main id="content">
<article>
{str(h1)}
{soup.decode_contents()}
</article>
<footer>
<p><a href="{REPO}/issues">Report an error or suggest an addition</a> · <a href="{REPO}/blob/main/CONTRIBUTING.md">Contributing guide</a> · <a href="#top" class="to-top" id="back-to-top">Back to top</a></p>
<p>© 2026 nicsins, kwizzlesurp and Grokzilla (co-owners)</p>
<p>Text is licensed under <a rel="license" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Code snippets and site JavaScript are licensed under <a href="LICENSE-CODE.txt">MIT</a>. Third-party material remains under its original license.</p>
</footer>
</main>
</div>
<div id="term-tooltip" role="tooltip" hidden></div>
<script type="application/json" id="site-data">{json_script({"tips": tips, "fields": fields})}</script>
</body>
</html>
"""
page = page.replace('<body>', '<body id="top">')
(OUT / "index.html").write_text(page, encoding="utf-8")
(OUT / "deep-dive.md").write_bytes(raw)
(OUT / "llms-full.txt").write_bytes(raw)
(OUT / "glossary.json").write_text(json.dumps(glossary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
shutil.copyfile(ROOT / "LICENSE-CODE", OUT / "LICENSE-CODE.txt")
shutil.copyfile(ROOT / "LICENSE", OUT / "LICENSE.txt")

def llms_label(s):
    return s.replace("[", "\\[").replace("]", "\\]")

llms = [f"# Agentic Commerce Deep Dive\n", f"> {summary}\n",
        "This reference compares payment protocols and explains how merchants, developers and readers can use them. "
        "It maintains disclosures about the maintainers' own services and protocol, and cites primary sources. "
        "Text: CC BY 4.0. Code snippets and site JavaScript: MIT. © 2026 nicsins, kwizzlesurp and Grokzilla (co-owners).\n",
        "## Full text and data\n",
        f"- [Full guide (Markdown)]({BASE}deep-dive.md): The complete original Markdown document.",
        f"- [Full guide (plain text)]({BASE}llms-full.txt): The same complete document, served as plain text.",
        f"- [Glossary (JSON)]({BASE}glossary.json): Terminology entries with definitions, levels and page anchors.",
        f"- [Readable web page]({BASE}): The complete guide as a web page.\n",
        "## Sections\n"]
for h in headings[1:]:
    if h["level"] == 2:
        llms.append(f"- [{llms_label(h['text'])}]({BASE}#{h['id']})")
llms += ["", "## Subsections\n"]
for h in headings[1:]:
    if h["level"] > 2:
        llms.append(f"- [{llms_label(h['text'])}]({BASE}#{h['id']})")
llms += ["", "## Optional\n",
         f"- [Contributing guide]({REPO}/blob/main/CONTRIBUTING.md): How to propose corrections or additions.",
         f"- [Text license]({BASE}LICENSE.txt): CC BY 4.0.",
         f"- [Code license]({BASE}LICENSE-CODE.txt): MIT.", ""]
(OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
print(json.dumps({"headings": len(headings), "glossary": len(glossary), "sources": len(sources),
                  "sha256": hashlib.sha256(raw).hexdigest(), "missingCitations": sorted(missing_cites)}))
