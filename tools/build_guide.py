"""
Builds a guide from Markdown into a designed PDF.

Usage:  python3 tools/build_guide.py products/<product-folder>

Each product folder holds:
  product.json      title, subtitle, colours, output file name
  content/*.md      one chapter per file, in file-name order. Each starts with "# Title".
                    Files starting with a digit pair (01-, 02- ...) are numbered chapters,
                    "00-" files are unnumbered front matter, "a" files are appendices.

What it does:
  1. Turns each Markdown file into a chapter of one HTML document.
  2. Renders it to PDF once to find out which page each chapter starts on.
  3. Renders it again with those page numbers in the contents page.
  4. Renders the cover separately (full bleed) and joins the two.
  5. Runs checks and prints PASS/FAIL lines. Exits with an error if any check fails.

Output goes to dist/<slug>/.
"""

import json
import re
import subprocess
import sys
from html import escape
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"


def md_to_html(text: str) -> str:
    """Markdown to HTML, with tables, callouts and tick-box lists."""
    html = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "admonition", "attr_list", "sane_lists", "md_in_html"],
    )
    # "- [ ] item" lists become tick-box lists
    def checks(match):
        block = match.group(0)
        if "<li>[ ]" not in block:
            return block
        return block.replace("<ul>", '<ul class="checks">', 1).replace("<li>[ ] ", "<li>")
    return re.sub(r"<ul>.*?</ul>", checks, html, flags=re.S)


def load_chapters(content_dir: Path):
    chapters = []
    number = 0
    for path in sorted(content_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        first, _, rest = text.partition("\n")
        if not first.startswith("# "):
            sys.exit(f"{path.name}: first line must be '# Chapter title'")
        title = first[2:].strip()
        name = path.name
        if name.startswith("00"):
            kicker, num = "", ""
        elif name[0].isdigit():
            number += 1
            kicker, num = f"Chapter {number}", str(number)
        else:
            kicker, num = "Appendix", name[:2].upper().rstrip("-")
        chapters.append({"title": title, "kicker": kicker, "num": num,
                         "html": md_to_html(rest), "file": name})
    return chapters


def page_shell(meta, body, body_class=""):
    css = (TOOLS / "guide.css").read_text(encoding="utf-8")
    colours = f":root{{--ink:{meta.get('ink', '#16202e')};--accent:{meta.get('accent', '#1f5fd1')};}}"
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f"<title>{escape(meta['title'])}</title><style>{css}\n{colours}</style></head>"
            f'<body class="{body_class}">{body}</body></html>')


def body_html(meta, chapters, pages=None):
    toc_items = []
    for i, ch in enumerate(chapters):
        page = pages[i] if pages else ""
        toc_items.append(
            f'<li><a href="#ch{i}"><span class="num">{escape(ch["num"])}</span>'
            f'<span class="title">{escape(ch["title"])}</span>'
            f'<span class="page">{page}</span></a></li>')
    parts = [f'<section class="toc"><h1>Contents</h1><ol>{"".join(toc_items)}</ol></section>']
    for i, ch in enumerate(chapters):
        kicker = f'<p class="kicker">{escape(ch["kicker"])}</p>' if ch["kicker"] else ""
        parts.append(f'<section class="chapter" id="ch{i}">{kicker}'
                     f'<h1>{escape(ch["title"])}</h1>{ch["html"]}</section>')
    return page_shell(meta, "".join(parts))


def cover_html(meta):
    body = (f'<div class="brand">{escape(meta.get("brand", ""))}</div>'
            f'<div class="bar"></div><h1>{escape(meta["title"])}</h1>'
            f'<div class="sub">{escape(meta.get("subtitle", ""))}</div>'
            f'<div class="spacer"></div>'
            f'<div class="meta"><span>{escape(meta.get("edition", ""))}</span>'
            f'<span>{escape(meta.get("cover_note", ""))}</span></div>')
    return page_shell(meta, body, "cover")


def render(html_path: Path, pdf_path: Path, *extra):
    result = subprocess.run(
        ["node", str(TOOLS / "render_pdf.js"), str(html_path), str(pdf_path), *extra],
        capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(result.stderr)
    return [line for line in result.stdout.splitlines() if line.startswith("OVERFLOW")]


def chapter_pages(pdf_path: Path, chapters):
    """Reads the PDF bookmarks to find the page each chapter starts on."""
    reader = PdfReader(str(pdf_path))
    # Top-level bookmarks are the big headings, in order: "Contents", then one per chapter.
    top = [item for item in reader.outline if not isinstance(item, list)]
    starts = [reader.get_destination_page_number(item) + 1 for item in top[1:]]
    if len(starts) != len(chapters):
        sys.exit(f"Expected {len(chapters)} chapter bookmarks, found {len(starts)}")
    return starts


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    product = (ROOT / sys.argv[1]).resolve()
    meta = json.loads((product / "product.json").read_text(encoding="utf-8"))
    chapters = load_chapters(product / "content")

    out = ROOT / "dist" / meta["slug"]
    work = out / "_build"
    work.mkdir(parents=True, exist_ok=True)
    footer = meta.get("footer", meta["title"])

    # Pass 1: find page numbers. Pass 2: render with them in the contents page.
    html_path = work / "body.html"
    body_pdf = work / "body.pdf"
    html_path.write_text(body_html(meta, chapters), encoding="utf-8")
    render(html_path, body_pdf, "--footer", footer)
    pages = chapter_pages(body_pdf, chapters)
    html_path.write_text(body_html(meta, chapters, pages), encoding="utf-8")
    overflow = render(html_path, body_pdf, "--footer", footer)
    pages_after = chapter_pages(body_pdf, chapters)

    cover_path = work / "cover.html"
    cover_pdf = work / "cover.pdf"
    cover_path.write_text(cover_html(meta), encoding="utf-8")
    render(cover_path, cover_pdf, "--cover")

    # Join cover + body, keeping the bookmarks
    writer = PdfWriter()
    writer.append(str(cover_pdf), import_outline=False)
    writer.append(str(body_pdf))
    writer.add_metadata({"/Title": meta["title"], "/Author": meta.get("brand", ""),
                         "/Subject": meta.get("subtitle", "")})
    final = out / meta["file"]
    with open(final, "wb") as fh:
        writer.write(fh)

    # ---------- Checks ----------
    reader = PdfReader(str(final))
    total = len(reader.pages)
    text_by_page = [(p.extract_text() or "") for p in reader.pages]
    words = sum(len(t.split()) for t in text_by_page)
    failures = []

    def check(ok, label):
        print(("PASS  " if ok else "FAIL  ") + label)
        if not ok:
            failures.append(label)

    check(len(PdfReader(str(cover_pdf)).pages) == 1, "cover is exactly one page")
    check(pages == pages_after, "contents page numbers match the real chapter pages")
    check(not overflow, "nothing runs off the edge of a page"
          + ("" if not overflow else " -> " + "; ".join(overflow)))
    thin = [i + 1 for i, t in enumerate(text_by_page[1:], start=1) if len(t.split()) < 40]
    check(not thin, "no near-empty pages" + ("" if not thin else f" -> PDF pages {thin}"))
    leftovers = [m for m in ("TODO", "TBD", "lorem", "XXX", "[[", "{{") if any(m in t for t in text_by_page)]
    check(not leftovers, "no placeholder text left in" + ("" if not leftovers else f" -> {leftovers}"))
    raw_md = [i + 1 for i, t in enumerate(text_by_page) if re.search(r"(\*\*\w|^#{1,4} |!!! )", t, re.M)]
    check(not raw_md, "no unconverted Markdown showing" + ("" if not raw_md else f" -> PDF pages {raw_md}"))

    print(f"\n{final.relative_to(ROOT)}: {total} pages, about {words:,} words, {len(chapters)} chapters")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
