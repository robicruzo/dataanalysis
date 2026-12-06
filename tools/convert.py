#!/usr/bin/env python3
"""Convert the Pressbooks JSON dump of 'A Portable Introduction to Data Analysis'
into an mdbook source tree.

usage: convert.py RAW_DIR OUT_DIR
  RAW_DIR contains json/{fm,bm,ch}-<id>.json and toc.json
  OUT_DIR is the mdbook root (src/ is written inside it)
"""
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse

from bs4 import BeautifulSoup, NavigableString, Tag

RAW, OUT = sys.argv[1], sys.argv[2]
SRC = os.path.join(OUT, "src")
BASE = "https://uq.pressbooks.pub/portable-introduction-data-analysis/"

toc = json.load(open(os.path.join(RAW, "toc.json")))

# ---------------------------------------------------------------- page plan
# Each page: key, kind, source json, output filename, title
pages = []
fm_names = {"title-page": "title-page.md",
            "acknowledgement-of-country": "acknowledgement-of-country.md",
            "introduction": "introduction.md"}
for c in toc["front-matter"]:
    pages.append(dict(slug=c["slug"], kind="front-matter", json=f"fm-{c['id']}.json",
                      file=fm_names[c["slug"]], title=html.unescape(c["title"])))
num = 0
parts = []
for p in toc["parts"]:
    part = dict(title=html.unescape(p["title"]), chapters=[])
    for c in p["chapters"]:
        num += 1
        pg = dict(slug=c["slug"], kind="chapter", json=f"ch-{c['id']}.json",
                  file=f"ch{num:02d}-{c['slug'] if c['slug'] != 'chapter-1' else 'logistic-regression'}.md",
                  title=html.unescape(c["title"]), num=num)
        pages.append(pg)
        part["chapters"].append(pg)
    parts.append(part)
bm_order = ["notation", "mathematical-miscellany", "historical-data-sets", "references", "solutions"]
bm = {c["slug"]: c for c in toc["back-matter"]}
for i, slug in enumerate(bm_order, 1):
    c = bm[slug]
    pages.append(dict(slug=slug, kind="back-matter", json=f"bm-{c['id']}.json",
                      file=f"appendix-{i:02d}-{slug}.md", title=html.unescape(c["title"]),
                      letter="ABCDE"[i - 1]))
chap_by_num = {p["num"]: p for p in pages if p["kind"] == "chapter"}
slug_file = {(p["kind"], p["slug"]): p["file"] for p in pages}

for p in pages:
    p["html"] = json.load(open(os.path.join(RAW, "json", p["json"])))["content"]["rendered"]

# ---------------------------------------------------------- global scans
# fragments referenced anywhere -> only those ids get explicit anchors
referenced = set()
for p in pages:
    for href in re.findall(r'href="([^"]+)"', p["html"]):
        href = html.unescape(href)
        if "#" in href:
            referenced.add(href.split("#", 1)[1])

# custom LaTeX macros (\newcommand blocks) are pulled out and re-added per page
macro_defs = []


def take_macros(m):
    body = html.unescape(m.group(1))
    for d in re.findall(r"\\newcommand\{\\\w+\}(?:\[\d\])?\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}", body):
        if d not in macro_defs:
            macro_defs.append(d)
    return ""


for p in pages:
    p["html"] = re.sub(r"\[latex\]\s*(\\newcommand.*?)\[/latex\]", take_macros, p["html"], flags=re.S)

# ---------------------------------------------------------------- tokens
maths = []      # (latex, display)
anchors = []    # ids
images = {}     # remote url -> local name


def math_tok(tex, display):
    tex = html.unescape(tex)
    tex = re.sub(r"<br\s*/?>", " ", tex)
    tex = re.sub(r"\s+", " ", tex).strip()
    maths.append((tex, display))
    return f"XMATH{len(maths) - 1}X"


def anchor_tok(i):
    anchors.append(i)
    return f"XANCH{len(anchors) - 1}X"


def preprocess(raw):
    s = raw.replace("\u00a0", " ")
    # math shortcodes / delimiters -> tokens (before HTML parsing so nothing is mangled)
    s = re.sub(r"\[(?:latex|asciimath)\](.*?)\[/(?:latex|asciimath)\]",
               lambda m: math_tok(m.group(1), False), s, flags=re.S)
    s = re.sub(r"\\\[(.*?)\\\]", lambda m: math_tok(m.group(1), True), s, flags=re.S)
    s = re.sub(r"\\\((.*?)\\\)", lambda m: math_tok(m.group(1), False), s, flags=re.S)
    # wpautop <br /> inside paragraphs are really paragraph breaks
    s = re.sub(r"<p([^>]*)>(.*?)</p>",
               lambda m: "<p>" + re.sub(r"\s*<br\s*/?>\s*", "</p>\n<p>", m.group(2)) + "</p>",
               s, flags=re.S)
    return BeautifulSoup(s, "lxml")


def new(soup, name, text=None, **attrs):
    t = soup.new_tag(name, attrs=attrs)
    if text is not None:
        t.string = text
    return t


def place_anchor(soup, el, ident):
    """Make `ident` resolvable at element `el`."""
    if el.name in ("h1", "h2", "h3", "h4"):
        el.append(" " + anchor_tok(ident))
    elif el.name == "a" and not el.get_text(strip=True):
        el.replace_with(anchor_tok(ident))
        return
    elif el.name in ("span", "strong", "em", "a"):
        el.insert_before(anchor_tok(ident))
    else:
        p = new(soup, "p", anchor_tok(ident))
        el.insert_before(p)
    if el.has_attr("id"):
        del el["id"]


def convert_page(p, body_html, extra_title_anchor=None):
    soup = preprocess(body_html)
    body = soup.body or soup

    # textbox title placeholders etc. need ids handled first
    for el in list(body.find_all(id=True)):
        if el.parent is None:
            continue
        ident = el["id"]
        if ident in referenced:
            place_anchor(soup, el, ident)
        else:
            del el["id"]

    # TablePress table titles -> bold paragraph (keep them out of the TOC)
    for h in body.find_all(class_="tablepress-table-name"):
        b = new(soup, "p")
        strong = new(soup, "strong")
        for c in list(h.contents):
            strong.append(c.extract())
        b.append(strong)
        h.replace_with(b)
    for cap in body.find_all("caption"):
        cap.decompose()

    # figures -> image paragraph + caption span
    for fig in body.find_all("figure"):
        img = fig.find("img")
        cap = fig.find("figcaption")
        frag = []
        if img:
            frag.append(new(soup, "p"))
            frag[-1].append(img.extract())
        if img and not img.get("alt") and cap:
            alt = re.sub(r"\s*X(?:MATH|ANCH)\d+X", "", cap.get_text(" ", strip=True)).strip()
            img["alt"] = alt
        if cap and cap.get_text(strip=True):
            cp = new(soup, "p")
            cp.append("XCAPSX")
            for c in list(cap.contents):
                cp.append(c.extract())
            cp.append("XCAPEX")
            frag.append(cp)
        for f in frag:
            fig.insert_before(f)
        fig.decompose()

    # images: download list + clean attributes
    for img in body.find_all("img"):
        src = img.get("src", "")
        if src.startswith("http"):
            name = os.path.basename(urllib.parse.urlparse(src).path)
            if src not in images:
                if name in images.values():
                    root, ext = os.path.splitext(name)
                    name = f"{root}-{len(images)}{ext}"
                images[src] = name
            img.attrs = {"src": "img/" + images[src], "alt": img.get("alt", "")}

    # textboxes
    for tb in body.find_all("div", class_="textbox"):
        cls = " ".join(tb.get("class", []))
        hdr = tb.find(class_="textbox__header")
        title = hdr.get_text(" ", strip=True) if hdr else ""
        title_anchor = ""
        if hdr:
            title_anchor = " ".join(re.findall(r"XANCH\d+X", title))
            title = re.sub(r"\s*XANCH\d+X", "", title).strip()
            hdr.decompose()
        content = tb.find(class_="textbox__content") or tb
        if "exercises" in cls:
            m = re.search(r"Exercise\s+(\d+)", title)
            n = m.group(1) if m else None
            h = new(soup, "h2", title)
            if n:
                h.append(f" XEXID{n}X")
            if title_anchor:
                h.append(" " + title_anchor)
            tb.insert_before(h)
            for c in list(content.contents):
                tb.insert_before(c.extract())
            if n and p["kind"] == "chapter":
                sp = new(soup, "p")
                sp.append(f"XSOLLINK{p['num']}_{n}X")
                tb.insert_before(sp)
            tb.decompose()
        else:
            bq = new(soup, "blockquote")
            if "key-takeaways" in cls:
                bq.append(new(soup, "p", "XADMONIMPORTANTX"))
                if title and title.lower() not in ("key takeaways",):
                    tp = new(soup, "p")
                    st = new(soup, "strong", title)
                    tp.append(st)
                    bq.append(tp)
            else:
                label = "Example" if "examples" in cls else ""
                tp = new(soup, "p")
                st = new(soup, "strong", (f"{label}: {title}" if label and title else (title or label)))
                tp.append(st)
                if title_anchor:
                    tp.insert(0, title_anchor + " ")
                bq.append(tp)
            for c in list(content.contents):
                bq.append(c.extract())
            tb.replace_with(bq)

    # links
    for a in body.find_all("a", href=True):
        a["href"] = rewrite_href(html.unescape(a["href"]), p)
        for k in list(a.attrs):
            if k != "href":
                del a[k]

    # heading levels: page h1 sections become ##
    for h in body.find_all(["h1", "h2", "h3", "h4", "h5"]):
        lvl = int(h.name[1])
        if not h.get("data-keep"):
            h.name = f"h{min(lvl + 1, 6)}"

    # strip presentational attributes
    for el in body.find_all(True):
        keep = {"href", "src", "alt", "colspan", "rowspan"}
        el.attrs = {k: v for k, v in el.attrs.items() if k in keep}
    for sp in body.find_all("span"):
        sp.unwrap()
    for d in body.find_all("div"):
        d.unwrap()

    return subprocess.run(["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
                          input=str(body), capture_output=True, text=True, check=True).stdout


links = []


def link_tok(target, frag):
    links.append((target, frag))
    return f"XLINK{len(links) - 1}X"


def rewrite_href(href, page):
    if href.startswith(BASE):
        rest = href[len(BASE):]
        path, _, frag = rest.partition("#")
        segs = [s for s in path.split("/") if s]
        target = None
        if len(segs) >= 2:
            target = slug_file.get((segs[0], segs[1]))
        if target is None and not segs:
            target = "title-page.md"
        if target is None:
            print("WARN unresolved link", href, file=sys.stderr)
            return href
        return link_tok(target, frag)
    if href.startswith("#"):
        return link_tok(page["file"], href[1:])
    return href


# ------------------------------------------------------------ build pages
outputs = []  # (file, title, markdown, kind, extra)

for p in pages:
    if p["slug"] == "solutions":
        # split by <h1>N. Title</h1>
        chunks = re.split(r"(<h1[^>]*>.*?</h1>)", p["html"], flags=re.S)
        intro = chunks[0]
        p["subpages"] = []
        outputs.append(dict(page=p, file=p["file"], title=p["title"], md=convert_page(p, intro)))
        for i in range(1, len(chunks), 2):
            htxt = BeautifulSoup(chunks[i], "lxml").get_text(" ", strip=True)
            m = re.match(r"(\d+)\.\s*(.*)", htxt)
            n = int(m.group(1))
            sub = dict(p, file=f"solutions-{n:02d}.md", title=f"{n}. {m.group(2)}",
                       solnum=n, kind="solutions")
            body_html = re.sub(r"<h2[^>]*>\s*Exercise\s+(\d+)\s*</h2>", r"<h1>Exercise \1 XEXID\1X</h1>", chunks[i + 1])
            md = convert_page(sub, body_html.replace("<h2", "<h1").replace("</h2>", "</h1>"))
            p["subpages"].append(sub)
            outputs.append(dict(page=sub, file=sub["file"], title=sub["title"], md=md))
    else:
        outputs.append(dict(page=p, file=p["file"], title=p["title"], md=convert_page(p, p["html"])))

# ------------------------------------------------ token resolution pass
HTML_BLOCK6 = set("""address article aside base basefont blockquote body caption center col colgroup dd
details dialog dir div dl dt fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head
header hr html iframe legend li link main menu menuitem nav noframes ol optgroup option p param search
section summary table tbody td tfoot th thead title tr track ul""".split())


def is_html_block_start(line):
    m = re.match(r"\s{0,3}</?([A-Za-z][A-Za-z0-9-]*)", line)
    if not m:
        return False
    if m.group(1).lower() in HTML_BLOCK6:
        return True
    return bool(re.match(r"\s{0,3}</?[A-Za-z][^>]*>\s*$", line))


def md_escape_math(tex, display):
    s = (r"\[" + tex + r"\]") if display else (r"\(" + tex + r"\)")
    chars = r"\\_*<>`|~&"
    if re.search(r"\]\s*[(\[:]", s):
        chars += r"\[\]"
    return re.sub("([" + chars + "])", r"\\\1", s)


def html_math(tex, display):
    s = (r"\[" + tex + r"\]") if display else (r"\(" + tex + r"\)")
    return html.escape(s, quote=False)


# where does every anchor id end up?
id_file = {}
for o in outputs:
    for t in re.findall(r"XANCH(\d+)X", o["md"]):
        id_file.setdefault(anchors[int(t)], o["file"])
    for n in re.findall(r"XEXID(\d+)X", o["md"]):
        pass

sol_files = {o["page"]["solnum"]: o["file"] for o in outputs if o["page"].get("kind") == "solutions"}
sol_ex = {}
for o in outputs:
    if o["page"].get("kind") == "solutions":
        sol_ex[o["page"]["solnum"]] = set(re.findall(r"^#+ Exercise (\d+)", o["md"], flags=re.M))

unresolved = set()


def resolve_link(m, cur):
    target, frag = links[int(m.group(1))]
    if frag:
        if frag in id_file:
            target = id_file[frag]
        else:
            unresolved.add((cur, target, frag))
            frag = ""
    if target == cur:
        return f"#{frag}" if frag else "#"
    return f"{target}#{frag}" if frag else target


def finish(o):
    md = o["md"]
    has_math = "XMATH" in md
    cur = o["file"]
    page = o["page"]
    md = re.sub(r"XLINK(\d+)X", lambda m: resolve_link(m, cur), md)
    md = md.replace("XCAPSX", '<span class="caption">').replace("XCAPEX", "</span>")
    md = re.sub(r"(?m)^(\s*(?:> )*)XADMONIMPORTANTX\s*$", r"\1[!IMPORTANT]", md)

    def sol_link(m):
        ch, n = int(m.group(1)), m.group(2)
        if ch in sol_files and n in sol_ex.get(ch, ()):
            return f"[Solution →]({sol_files[ch]}#exercise-{n})"
        return ""
    md = re.sub(r"XSOLLINK(\d+)_(\d+)X", sol_link, md)
    md = re.sub(r"\n\n\n+", "\n\n", md)

    lines = md.split("\n")
    out = []
    in_html = False
    for line in lines:
        bare = re.sub(r"^(?:\s*>)+\s?", "", line)
        if not bare.strip():
            in_html = False
        elif not in_html and is_html_block_start(bare):
            in_html = True
        heading = re.match(r"^(#{1,6}) ", line) and not in_html

        # heading ids
        if heading:
            ids = [anchors[int(t)] for t in re.findall(r"XANCH(\d+)X", line)]
            ex = re.findall(r"XEXID(\d+)X", line)
            line = re.sub(r"X(?:ANCH|EXID)\d+X\s*", "", line).rstrip()
            if ex:
                ids = [f"exercise-{ex[0]}"] + ids
            if ids:
                extra = "".join(f'<a id="{i}"></a>' for i in ids[1:])
                line = f"{line}{extra} {{#{ids[0]}}}"
        line = re.sub(r"XANCH(\d+)X", lambda m: f'<a id="{anchors[int(m.group(1))]}"></a>', line)
        if in_html:
            line = re.sub(r"XMATH(\d+)X", lambda m: html_math(*maths[int(m.group(1))]), line)
        else:
            line = re.sub(r"XMATH(\d+)X", lambda m: md_escape_math(*maths[int(m.group(1))]), line)
        out.append(line)
    md = "\n".join(out).strip() + "\n"

    # page header
    if page["kind"] == "solutions":
        n = page["solnum"]
        title = f"# Solutions: {chap_by_num[n]['title']}"
        back = f"*Exercises for [Chapter {n}: {chap_by_num[n]['title']}]({chap_by_num[n]['file']}).*\n"
        # link each solution back to its exercise
        md = re.sub(r"(?m)^## Exercise (\d+) \{#exercise-\1\}$",
                    lambda m: f"{m.group(0)}\n\n<small>[← Back to exercise]({chap_by_num[n]['file']}#exercise-{m.group(1)})</small>",
                    md)
        md = back + "\n" + md
    elif page["kind"] == "back-matter":
        title = f"# Appendix {page['letter']}: {page['title']}"
    else:
        title = f"# {page['title']}"
    if page["slug"] == "solutions" and page["kind"] == "back-matter":
        md = ("Worked solutions to the exercises at the end of each chapter.\n\n"
              + "".join(f"- [Chapter {sp['solnum']}: {chap_by_num[sp['solnum']]['title']}]({sp['file']})\n"
                        for sp in page["subpages"]))
    if page["slug"] == "title-page":
        md += ("\n---\n\n## About This Edition\n\n"
               "This is an unofficial adaptation of *A Portable Introduction to Data Analysis* by Michael Bulmer "
               "(The University of Queensland, 2024), reformatted from the "
               f"[original Pressbooks edition]({BASE}) into an [mdBook](https://rust-lang.github.io/mdBook/). "
               "The text, figures and data are unchanged apart from layout: chapters are numbered in the sidebar, "
               "the solutions are split by chapter, and each exercise links to its solution. "
               "It is shared under the same [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) licence "
               "and is not endorsed by the author or The University of Queensland.\n")
    if page["kind"] == "chapter" and "\n### Exercise 1 " in md and "\n## Exercises" not in md:
        md = md.replace("\n### Exercise 1 ", "\n## Exercises\n\n### Exercise 1 ", 1)
    return title + "\n\n" + md


os.makedirs(os.path.join(SRC, "img"), exist_ok=True)
for o in outputs:
    o["final"] = finish(o)
    with open(os.path.join(SRC, o["file"]), "w") as f:
        f.write(o["final"])

json.dump(images, open(os.path.join(OUT, "tools", "images.json"), "w"), indent=1)

# ---------------------------------------------------------------- SUMMARY
S = ["# Summary", ""]
for p in pages:
    if p["kind"] == "front-matter":
        S.append(f"[{p['title']}]({p['file']})")
S.append("")
for part in parts:
    S.append(f"# {part['title']}")
    S.append("")
    for c in part["chapters"]:
        S.append(f"- [{c['title']}]({c['file']})")
    S.append("")
S.append("# Appendices")
S.append("")
for p in pages:
    if p["kind"] == "back-matter":
        S.append(f"- [{p['letter']}. {p['title']}]({p['file']})")
        for sub in p.get("subpages", []):
            S.append(f"    - [{chap_by_num[sub['solnum']]['title']}]({sub['file']})")
open(os.path.join(SRC, "SUMMARY.md"), "w").write("\n".join(S) + "\n")

print("pages", len(outputs), "math", len(maths), "anchors", len(anchors), "images", len(images))
print("macros", macro_defs)
for u in sorted(unresolved):
    print("UNRESOLVED", u, file=sys.stderr)


# ------------------------------------------------ MathJax macros (theme/head.hbs)
def macro_to_js(d):
    m = re.match(r"\\newcommand\{\\(\w+)\}(?:\[(\d)\])?\{(.*)\}$", d)
    name, nargs, body = m.group(1), m.group(2), m.group(3)
    fixes = {"pv": "P", "degc": r"{}^{\circ}\mathrm{C}"}
    body = fixes.get(name, body)
    return name, ([body, int(nargs)] if nargs else body)


macros = dict(macro_to_js(d) for d in macro_defs)
os.makedirs(os.path.join(OUT, "theme"), exist_ok=True)
with open(os.path.join(OUT, "theme", "head.hbs"), "w") as f:
    f.write("<!-- LaTeX macros used throughout the book (from the original Pressbooks source). -->\n")
    f.write('<script type="text/x-mathjax-config">\n')
    body = ",\n".join(f"      {k}: {json.dumps(v)}" for k, v in macros.items())
    f.write("MathJax.Hub.Config({\n  TeX: {\n    Macros: {\n" + body + "\n    }\n  }\n});\n")
    f.write("</script>\n")
