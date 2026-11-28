"""
parse.py — turn Stanford Encyclopedia of Philosophy HTML into structured records.

Pure functions, no network: the scraper (scrape.py) fetches and caches raw HTML, and this
module parses it, so the parsed output can be regenerated from the cache at any time
(`scrape.py parse`) without touching plato.stanford.edu again.

SEP entry pages are hand-maintained but highly regular:

    <meta name="citation_title|citation_author|DCTERMS.issued|DCTERMS.modified" ...>
    <div id="aueditable">
      <h1>Title</h1><div id="pubinfo">First published ...; substantive revision ...</div>
      <div id="preamble"> ... </div>
      <div id="toc"> ... </div>
      <div id="main-text"> <h2><a id="Anchor">1. Heading</a></h2> ... <h3> ... </div>
      <div id="bibliography"> <ul class="hanging"><li>...</li></ul> </div>
      <div id="academic-tools"> ... </div>
      <div id="other-internet-resources"> ... </div>
      <div id="related-entries"> <a href="../slug/">...</a> | ... </div>
    </div>
"""
import re
from typing import Any
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter

BASE_URL = "https://plato.stanford.edu/"
HEADINGS = ("h2", "h3", "h4", "h5")
_SECTION_NUM_RE = re.compile(r"^\s*((?:\d+|[A-Z])(?:\.\d+)*\.?)\s+(.*)$", re.S)
_ENTRY_HREF_RE = re.compile(r"^entries/([^/]+)/?$")
_WS_RE = re.compile(r"[ \t]*\n[ \t]*")
_BLANKS_RE = re.compile(r"\n{3,}")


def entry_url(slug: str) -> str:
    return f"{BASE_URL}entries/{slug}/"


def slug_from_url(url: str) -> str | None:
    """'https://plato.stanford.edu/entries/zombies/#Foo' -> 'zombies' (None if not an entry)."""
    parsed = urlparse(url)
    if parsed.netloc and parsed.netloc != urlparse(BASE_URL).netloc:
        return None
    m = re.match(r"^/?entries/([^/]+)/?", parsed.path)
    return m.group(1) if m else None


# --------------------------------------------------------------------------- markdown


class _SepConverter(MarkdownConverter):
    """markdownify, with SEP links made absolute and LaTeX left un-escaped."""

    def __init__(self, page_url: str, **options: Any) -> None:
        self.page_url = page_url
        super().__init__(
            heading_style="ATX",
            bullets="-",
            # SEP carries MathJax source (\( x_i \)) in its text; escaping _ and * would corrupt it.
            escape_underscores=False,
            escape_asterisks=False,
            escape_misc=False,
            **options,
        )

    def convert_a(self, el: Tag, text: str, **kwargs: Any) -> str:
        href = el.get("href")
        if href and not href.startswith("#"):
            el["href"] = urljoin(self.page_url, href)
        elif href and href.startswith("#"):
            el["href"] = f"{self.page_url}{href}"
        if not href:  # bare anchors (<a id="Foo">) carry no link
            return text
        return super().convert_a(el, text, **kwargs)


def to_markdown(node: Tag | str, page_url: str) -> str:
    html = str(node)
    md = _SepConverter(page_url).convert(html)
    return _tidy(md)


def _tidy(text: str) -> str:
    text = _WS_RE.sub("\n", text)
    text = _BLANKS_RE.sub("\n\n", text)
    return text.strip()


def _text(el: Tag | None) -> str:
    return " ".join(el.get_text(" ").split()) if el else ""


# --------------------------------------------------------------------------- contents page


def parse_contents(html: str) -> list[dict[str, str]]:
    """Parse https://plato.stanford.edu/contents.html into [{slug, title, authors, url}].

    The table of contents also lists cross-reference stubs ("actualism — see ...") that point
    at the same entry; those are deduplicated by slug, preferring the bold main listing.
    """
    soup = BeautifulSoup(html, "html.parser")
    seen: dict[str, dict[str, str]] = {}
    for a in soup.find_all("a", href=_ENTRY_HREF_RE):
        slug = _ENTRY_HREF_RE.match(a["href"]).group(1)
        strong = a.find("strong")
        # Main listings are bold; "x — see <a>y</a>" cross-reference stubs are not.
        if slug in seen and (seen[slug]["authors"] or not strong):
            continue
        title = _text(strong) if strong else _text(a)
        authors = ""
        tail = a.next_sibling
        if isinstance(tail, NavigableString):
            m = re.match(r"\s*\((.*?)\)", str(tail), re.S)
            if m:
                authors = " ".join(m.group(1).split())
        seen[slug] = {"slug": slug, "title": title, "authors": authors, "url": entry_url(slug)}
    return sorted(seen.values(), key=lambda e: e["slug"])


# --------------------------------------------------------------------------- entry page


def _meta(soup: BeautifulSoup, name: str) -> list[str]:
    return [m.get("content", "").strip() for m in soup.find_all("meta", attrs={"name": name})]


def _flatten(container: Tag) -> list[Tag | NavigableString]:
    """Children of `container`, descending into wrapper divs that themselves hold headings."""
    out: list[Tag | NavigableString] = []
    for child in container.children:
        if isinstance(child, Tag) and child.name == "div" and child.find(HEADINGS):
            out.extend(_flatten(child))
        else:
            out.append(child)
    return out


def _split_heading(heading: Tag) -> tuple[str, str, str]:
    """<h2><a id="HisIss">1. History of the issue</a></h2> -> ('HisIss', '1', 'History ...')."""
    anchor = ""
    a = heading.find("a", id=True)
    if a:
        anchor = a["id"]
    elif heading.get("id"):
        anchor = heading["id"]
    full = _text(heading)
    m = _SECTION_NUM_RE.match(full)
    if m:
        return anchor, m.group(1).rstrip("."), m.group(2).strip()
    return anchor, "", full


def parse_sections(main: Tag | None, page_url: str) -> list[dict[str, Any]]:
    """Split #main-text into sections at every h2–h5. Text before the first heading (rare) is
    kept as an untitled section so nothing is silently dropped."""
    if main is None:
        return []
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] = {"anchor": "", "number": "", "title": "", "level": 1, "parts": []}

    def flush() -> None:
        body = _tidy("\n\n".join(p for p in current["parts"] if p.strip()))
        if body or current["title"]:
            sections.append({k: current[k] for k in ("anchor", "number", "title", "level")}
                            | {"markdown": body})

    for node in _flatten(main):
        if isinstance(node, Tag) and node.name in HEADINGS:
            flush()
            anchor, number, title = _split_heading(node)
            current = {"anchor": anchor, "number": number, "title": title,
                       "level": int(node.name[1]) - 1, "parts": []}
        elif isinstance(node, Tag):
            current["parts"].append(to_markdown(node, page_url))
        elif str(node).strip():
            current["parts"].append(str(node).strip())
    flush()
    return sections


def _links(container: Tag | None, page_url: str) -> list[dict[str, str]]:
    if container is None:
        return []
    out = []
    for a in container.find_all("a", href=True):
        out.append({"text": _text(a), "href": urljoin(page_url, a["href"])})
    return out


def parse_entry(html: str, slug: str) -> dict[str, Any]:
    """Parse one SEP entry page into a JSON-serialisable record."""
    page_url = entry_url(slug)
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find(id="aueditable") or soup

    h1 = root.find("h1")
    title = _text(h1) or (_meta(soup, "citation_title") or [""])[0]
    pubinfo = _text(root.find(id="pubinfo"))

    preamble = root.find(id="preamble")
    main = root.find(id="main-text")
    bib = root.find(id="bibliography")
    related = root.find(id="related-entries")
    oir = root.find(id="other-internet-resources")

    bibliography = []
    if bib is not None:
        for li in bib.find_all("li"):
            if li.find("li"):  # skip wrapper items of nested lists; their children are visited
                continue
            text = " ".join(to_markdown(li.decode_contents(), page_url).split())
            if text:
                bibliography.append(text)

    related_slugs: list[str] = []
    for link in _links(related, page_url):
        s = slug_from_url(link["href"])
        if s and s != slug and s not in related_slugs:
            related_slugs.append(s)

    # Same-directory pages (notes.html, supplement pages) referenced from the entry body.
    supplements: list[str] = []
    for a in root.find_all("a", href=True):
        href = a["href"].split("#")[0]
        if href and "/" not in href and href.endswith(".html") and href not in supplements:
            supplements.append(href)

    return {
        "slug": slug,
        "url": page_url,
        "title": title,
        "authors": _meta(soup, "citation_author") or _meta(soup, "DC.creator"),
        "first_published": (_meta(soup, "DCTERMS.issued") or [""])[0],
        "last_modified": (_meta(soup, "DCTERMS.modified") or [""])[0],
        "pubinfo": pubinfo,
        "preamble": to_markdown(preamble.decode_contents(), page_url) if preamble else "",
        "sections": parse_sections(main, page_url),
        "bibliography": bibliography,
        "related": related_slugs,
        "other_internet_resources": _links(oir, page_url),
        "supplements": supplements,
    }


def parse_supplement(html: str, slug: str, filename: str) -> dict[str, Any]:
    """Parse a same-directory supplementary page (e.g. notes.html) into {file, title, markdown}."""
    page_url = f"{entry_url(slug)}{filename}"
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find(id="aueditable") or soup.find(id="article-content") or soup.body or soup
    h = root.find(["h1", "h2"])
    return {"file": filename, "url": page_url, "title": _text(h),
            "markdown": to_markdown(root.decode_contents(), page_url)}


def entry_to_markdown(rec: dict[str, Any]) -> str:
    """Render a parsed record as one readable Markdown file (handy for grep and reading)."""
    lines = [
        "---",
        f"slug: {rec['slug']}",
        f"title: {_yaml_str(rec['title'])}",
        f"authors: [{', '.join(_yaml_str(a) for a in rec['authors'])}]",
        f"url: {rec['url']}",
        f"first_published: {rec['first_published']}",
        f"last_modified: {rec['last_modified']}",
        f"related: [{', '.join(rec['related'])}]",
        "source: Stanford Encyclopedia of Philosophy (local research copy; do not redistribute)",
        "---",
        "",
        f"# {rec['title']}",
        "",
    ]
    if rec["pubinfo"]:
        lines += [f"*{rec['pubinfo']}*", ""]
    if rec["preamble"]:
        lines += [rec["preamble"], ""]
    for s in rec["sections"]:
        if s["title"]:
            hashes = "#" * min(s["level"] + 1, 6)
            # SEP style: "1. Top level", "1.1 Subsection"
            num = s["number"] + ("" if "." in s["number"] else ".")
            label = f"{num} {s['title']}" if s["number"] else s["title"]
            lines += [f"{hashes} {label}", ""]
        if s["markdown"]:
            lines += [s["markdown"], ""]
    if rec["bibliography"]:
        lines += ["## Bibliography", ""] + [f"- {b}" for b in rec["bibliography"]] + [""]
    return "\n".join(lines).rstrip() + "\n"


def _yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
