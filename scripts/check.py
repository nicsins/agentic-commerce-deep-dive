#!/usr/bin/env python3
"""Check the built site using only the Python standard library."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import collections, json, re, sys

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
BASE = "https://nicsins.github.io/agentic-commerce-deep-dive/"

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.headings = {}
        self.viewport = False
        self.header_links = []
        self.in_header = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
            if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
                self.headings[a["id"]] = tag
        if tag == "header":
            self.in_header = True
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = "width=device-width" in a.get("content", "")
        for key in ("href", "src"):
            if key in a and a[key] is not None:
                self.links.append(a[key])
                if self.in_header:
                    self.header_links.append(a[key])

    def handle_endtag(self, tag):
        if tag == "header":
            self.in_header = False

errors = []
pages = {}
for path in OUT.rglob("*.html"):
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    pages[path.resolve()] = p
    for ident, n in collections.Counter(p.ids).items():
        if n > 1:
            errors.append(f"{path.relative_to(OUT)}: duplicate id {ident}")

count = 0
def check_link(link, origin):
    global count
    if link.startswith(BASE):
        link = "/" + link[len(BASE):]
        absolute_site = True
    else:
        absolute_site = False
    u = urlsplit(link)
    if u.scheme or u.netloc:
        if u.scheme not in ("http", "https", "mailto", "data"):
            errors.append(f"Unexpected link scheme: {link}")
        return
    count += 1
    if absolute_site:
        target = OUT / unquote(u.path.lstrip("/"))
    elif u.path.startswith("/"):
        errors.append(f"Root-relative link breaks project Pages path: {link}")
        return
    elif u.path:
        target = origin.parent / unquote(u.path)
    else:
        target = origin
    if target.is_dir():
        target = target / "index.html"
    target = target.resolve()
    if not target.is_file():
        errors.append(f"{origin.name}: missing target {link}")
        return
    if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
        errors.append(f"{origin.name}: missing anchor {link}")

main = pages[(OUT / "index.html").resolve()]
if not main.viewport:
    errors.append("Missing mobile viewport meta")
for path, p in pages.items():
    for link in p.links:
        check_link(link, path)

source = (ROOT / "content" / "DEEP-DIVE.md").read_bytes()
for name in ("deep-dive.md", "llms-full.txt"):
    if (OUT / name).read_bytes() != source:
        errors.append(f"{name} differs from content/DEEP-DIVE.md")
for ident in re.findall(r'<a\s+id="([^"]+)"', source.decode("utf-8")):
    if ident not in main.ids:
        errors.append(f"Source anchor missing: {ident}")

seen = collections.Counter()
fence = None
heading_count = 0
for line in source.decode("utf-8").splitlines():
    st = line.lstrip()
    fm = re.match(r"^(\x60{3,}|~{3,})", st)
    if fm:
        if fence is None:
            fence = fm.group(1)
        elif st.startswith(fence):
            fence = None
        continue
    if fence:
        continue
    m = re.match(r"^#{1,6}\s+(.*)", line)
    if m:
        h = re.sub(r"<[^>]+>", "", m.group(1)).strip().lower()
        h = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", h)
        h = re.sub(r"[\x60*]", "", h)
        h = re.sub(r"[^\w\- ]", "", h).replace(" ", "-")
        n = seen[h]; seen[h] += 1
        ident = h if n == 0 else f"{h}-{n}"
        heading_count += 1
        if ident not in main.headings:
            errors.append(f"Heading anchor missing: {ident}")

llms = (OUT / "llms.txt").read_text(encoding="utf-8")
if not llms.startswith("# ") or not re.search(r"(?m)^> .+", llms):
    errors.append("llms.txt needs an H1 and summary")
llms_links = re.findall(r"\]\(([^)]+)\)", llms)
for link in llms_links:
    check_link(link, OUT / "index.html")
for name in ("deep-dive.md", "llms-full.txt", "glossary.json"):
    if BASE + name not in llms_links:
        errors.append(f"llms.txt missing {name}")

glossary = json.loads((OUT / "glossary.json").read_text(encoding="utf-8"))
if not isinstance(glossary, list) or not glossary:
    errors.append("glossary.json must be a nonempty array")
for g in glossary:
    if set(g) != {"term", "definition", "level", "anchor"}:
        errors.append(f"Unexpected glossary fields: {g}")
    if g.get("level") not in ("basic", "builder") or not g.get("term") or not g.get("definition"):
        errors.append(f"Invalid glossary entry: {g}")
    if g.get("anchor") not in main.ids:
        errors.append(f"Glossary anchor missing: {g.get('anchor')}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for name in ("deep-dive.md", "llms.txt"):
    if name not in main.header_links:
        errors.append(f"Header missing link to {name}")
    if name not in readme:
        errors.append(f"README missing link to {name}")
if not (OUT / ".nojekyll").is_file():
    errors.append("Missing .nojekyll")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"OK: {heading_count} headings, {len(main.ids)} unique IDs, {count} internal links, "
      f"{len(llms_links)} llms.txt links included, {len(glossary)} glossary entries; mobile viewport present.")
