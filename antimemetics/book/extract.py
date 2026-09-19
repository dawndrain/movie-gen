#!/usr/bin/env python3
"""Extract clean plain text chapters from fetched SCP wiki HTML."""
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

BOOK = Path(__file__).parent
HTML = BOOK / "html"

CHAPTERS = [
    "scp-055",
    "we-need-to-talk-about-fifty-five",
    "introductory-antimemetics",
    "unforgettable-that-s-what-you-are",
    "case-colourless-green",
    "your-last-first-day",
    "scp-2256",
    "scp-3125",
    "where-have-you-been-all-my-life",
    "fresh-hell",
    "ojai",
    "immemorial",
    "case-hate-red",
    "ara-orun",
    "unthreaded",
    "the-wild-light",
    "blood-brain",
    "tombstone",
    "champions-of-nothing",
]

REMOVE_CLASSES = [
    "page-rate-widget-box",
    "creditRate",
    "rate-box-with-credit-button",
    "licensebox",
    "license-area",
    "footnotes-footer",
    "footer-wikiwalk-nav",
    "info-container",
    "collapsible-block-folded",        # the "+ open" link
    "collapsible-block-unfolded-link", # the "- close" link
]

NAV_RE = re.compile(
    r"^\s*(«|»|⇐|⇒|(Next|Previous|Prev|First|Hub)\s*:|.*«.*»\s*$)", re.I
)


def is_nav_paragraph(tag: Tag) -> bool:
    text = tag.get_text(" ", strip=True)
    if not text:
        return False
    if NAV_RE.match(text):
        return True
    # "Concluded in X" / "Final chapter: X" / "Epilogue: X" chapter links
    if tag.find("a") is not None and re.match(
        r"^(Concluded in|Continued in|Final chapter|Epilogue|Next|Onward)\b",
        text, re.I,
    ):
        return True
    # a paragraph that is only links, one of which points at the hub
    links = tag.find_all("a")
    if links:
        link_text = " ".join(a.get_text(" ", strip=True) for a in links)
        stripped = re.sub(r"[\s|«»«»\-–—]+", "", text)
        stripped_links = re.sub(r"\s+", "", link_text)
        if stripped and stripped == stripped_links and any(
            "antimemetics-division-hub" in (a.get("href") or "") for a in links
        ):
            return True
    return False


BLOCK_TAGS = {
    "p", "div", "blockquote", "li", "ul", "ol", "table", "tr",
    "h1", "h2", "h3", "h4", "h5", "h6", "hr",
}


def render(node, depth=0) -> str:
    """Render a tag's contents to text with paragraph breaks."""
    if isinstance(node, Comment):
        return ""
    if isinstance(node, NavigableString):
        return str(node)
    if not isinstance(node, Tag):
        return ""
    name = node.name
    if name in ("script", "style", "iframe", "noscript", "img"):
        return ""
    if name == "br":
        return "\n"
    if name == "hr":
        return "\n\n* * *\n\n"
    if name == "sup" and "footnoteref" in (node.get("class") or []):
        return ""  # inline footnote marker

    inner = "".join(render(c, depth + 1) for c in node.children)

    if name == "blockquote":
        body = inner.strip("\n")
        lines = []
        for para in body.split("\n"):
            lines.append(("> " + para).rstrip())
        quoted = "\n".join(lines)
        quoted = re.sub(r"(?:^|\n)>(?:\n>)+(?=\n)", "\n>", quoted).strip("\n")
        return "\n\n" + quoted + "\n\n"
    if name == "li":
        return "\n- " + inner.strip() + "\n"
    if name in ("td", "th"):
        return inner.strip() + " | "
    if name == "tr":
        return "\n" + inner.strip().rstrip("|").strip() + "\n"
    if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
        return "\n\n" + inner.strip() + "\n\n"
    if name in BLOCK_TAGS:
        return "\n\n" + inner.strip("\n") + "\n\n"
    return inner


def extract(slug: str) -> str:
    soup = BeautifulSoup((HTML / f"{slug}.html").read_text(), "html.parser")
    pc = soup.find(id="page-content")
    if pc is None:
        raise RuntimeError(f"{slug}: no page-content div")

    for tag in pc.find_all(["script", "style", "iframe", "noscript"]):
        tag.decompose()
    for cls in REMOVE_CLASSES:
        for tag in pc.find_all(class_=cls):
            tag.decompose()
    # footnote footer block (id="footer-...") and the footnotes block itself
    for tag in pc.find_all(class_=re.compile(r"^footnote-footer")):
        tag.decompose()
    for tag in pc.select("div.footnotes-footer, div#footnotes-footer"):
        tag.decompose()
    # nav paragraphs
    for tag in pc.find_all("p"):
        if is_nav_paragraph(tag):
            tag.decompose()

    text = render(pc)
    # unwrap NBSP-only artifacts, collapse whitespace
    text = text.replace(" ", " ").replace("​", "")
    lines = [re.sub(r"[ \t]+", " ", ln).rstrip() for ln in text.split("\n")]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    # drop dangling scene-break separators left at the very end
    text = re.sub(r"(\n\s*[*⁂\s]+)+$", "", text)
    return text + "\n"


# --- SCP-3125: article text lives in an iframe, encrypted behind a keypad ---
ALPHA = "abcdefghijklmnopqrstuvwxyz"
KEY = "owtnsfvlnqyfzbdercgqiuapucjekhamblshwoxpgzyrttxkmi"


def owtns_decrypt(s: str) -> str:
    from urllib.parse import unquote
    out = []
    for i, ch in enumerate(s):
        k = ALPHA.index(KEY[i % len(KEY)])
        if ch in ALPHA:
            out.append(ALPHA[(ALPHA.index(ch) + 26 - k) % 26])
        elif ch.lower() in ALPHA:
            out.append(ALPHA[(ALPHA.index(ch.lower()) + 26 - k) % 26].upper())
        else:
            out.append(ch)
    return unquote("".join(out))


def extract_3125() -> str:
    soup = BeautifulSoup((HTML / "iframe_scp-3125_1.html").read_text(),
                         "html.parser")
    public = soup.find(class_="public-info")
    classified = soup.find(class_="classified-info")
    for tag in public.find_all(["script", "style"]):
        tag.decompose()
    for tag in public.find_all("table", class_="keypad"):
        tag.decompose()
    # decrypt every text node of the classified document, node by node
    # (the page JS restarts the cipher keystream per text node)
    for node in list(classified.find_all(string=True)):
        node.replace_with(owtns_decrypt(str(node)))
    # collapsible addenda: drop the "+ Addendum" opener links, keep content,
    # and turn the "- Addendum:" close-links into plain headings
    for a in classified.find_all("a", attrs={"onclick": True}):
        t = a.get_text(" ", strip=True)
        if t.startswith("+"):
            p = a.find_parent("p")
            (p or a).decompose()
        else:
            a.replace_with(re.sub(r"^\s*-\s*", "", a.get_text()))
    # nav paragraphs inside the decrypted document ("Next: ...")
    for tag in classified.find_all("p"):
        if is_nav_paragraph(tag):
            tag.decompose()
    text = "by qntm\n\n" + render(public) + "\n\n" + render(classified)
    text = text.replace(" ", " ").replace("​", "")
    lines = [re.sub(r"[ \t]+", " ", ln).rstrip() for ln in text.split("\n")]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    # drop dangling scene-break separators left at the very end
    text = re.sub(r"(\n\s*[*⁂\s]+)+$", "", text)
    return text + "\n"


def main():
    for i, slug in enumerate(CHAPTERS, 1):
        out = BOOK / f"{i:02d}_{slug}.txt"
        try:
            text = extract_3125() if slug == "scp-3125" else extract(slug)
        except Exception as e:
            print(f"FAIL {slug}: {e}", file=sys.stderr)
            continue
        out.write_text(text)
        words = len(text.split())
        print(f"{out.name}\t{words} words")


if __name__ == "__main__":
    main()
