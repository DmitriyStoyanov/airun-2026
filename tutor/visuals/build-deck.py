#!/usr/bin/env python3
"""build-deck.py — turn a slides file into one self-contained HTML deck.

Usage:  python3 tutor/visuals/build-deck.py .tutor/visuals/decks/<name>.slides.html

The slides file holds only <section class="slide …"> elements, written with the layouts
in tutor/visuals/deck-guide.md. This script wraps them in deck-shell.html, adds each
slide's footer (programme mark, deck title, cited source, page number), inlines every
<img> as a data URI so the deck opens anywhere, and writes <name>.html beside the
slides file.

Errors — nothing is written:
  * content outside a <section class="slide">, or <script>/<style>/<link>/<iframe>
  * a slide without data-source, or citing a modules/ path that does not exist
  * an image that is missing, remote, or has no alt text
Warnings — the deck is still written, but fix them:
  * a slide that is likely too long, more than one is-focus, a class the shell doesn't style
"""
import base64
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SHELL = HERE / "deck-shell.html"
LOCKUP = HERE / "assets" / "epam-airun-lockup.svg"
PROGRAMME = "AI-Native SDLC Bootcamp"

MAX_WORDS = 90   # above this a slide rarely fits 1280×720 at readable sizes
MAX_ITEMS = 7    # list items per slide
MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}

ATTR = re.compile(r'([\w:-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')')
SECTION = re.compile(r'<section\b([^>]*)>(.*?)</section\s*>', re.S | re.I)
IMG = re.compile(r'<img\b[^>]*>', re.I)
SRC = re.compile(r'((?<![\w-])src\s*=\s*)(?:"[^"]*"|\'[^\']*\')', re.I)
CLASS = re.compile(r'(?<![\w-])class\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', re.I)
FORBIDDEN = re.compile(r'<\s*(script|style|link|iframe|object|embed|base|meta)\b', re.I)
COMMENT = re.compile(r'<!--.*?-->', re.S)
CITED = re.compile(r'modules/[\w./-]+')


def attrs(tag):
    return {m.group(1).lower(): html.unescape(m.group(2) if m.group(2) is not None else m.group(3))
            for m in ATTR.finditer(tag)}


def plain(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def classes_in(fragment):
    return [c for m in CLASS.finditer(fragment) for c in (m.group(1) or m.group(2) or "").split()]


def deck_title(src, fallback):
    for tag in ("h1", "h2"):
        m = re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}\s*>", src, re.S | re.I)
        if m and plain(m.group(1)):
            return plain(m.group(1))
    return fallback


def inline_images(body, slides_dir, n, errors):
    inlined = 0

    def one(m):
        nonlocal inlined
        tag = m.group(0)
        a = attrs(tag)
        src = a.get("src", "").strip()
        if not a.get("alt", "").strip():
            errors.append(f'slide {n}: <img src="{src}"> needs descriptive alt text')
        if not src or src.startswith("data:"):
            return tag
        if re.match(r"^([a-z][a-z0-9+.-]*:|//)", src, re.I):
            errors.append(f"slide {n}: image {src} is remote — decks work offline; use a file in this repo")
            return tag
        path = next((p for p in (ROOT / src, slides_dir / src) if p.is_file()), None)
        if path is None:
            errors.append(f"slide {n}: image not found: {src} "
                          "(write paths from the repo root, e.g. modules/400-arch/diagrams/x.svg)")
            return tag
        mime = MIME.get(path.suffix.lower())
        if mime is None:
            errors.append(f"slide {n}: {src} is not an image type the deck can embed ({', '.join(MIME)})")
            return tag
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        inlined += 1
        return SRC.sub(lambda s: f'{s.group(1)}"data:{mime};base64,{data}"', tag, count=1)

    return IMG.sub(one, body), inlined


def build(slides_path):
    src = COMMENT.sub("", slides_path.read_text(encoding="utf-8"))
    shell = SHELL.read_text(encoding="utf-8")
    styled = set(re.findall(r"\.([A-Za-z][\w-]*)", re.search(r"<style>(.*?)</style>", shell, re.S).group(1)))
    errors, warnings = [], []

    for m in FORBIDDEN.finditer(src):
        errors.append(f"<{m.group(1)}> is not allowed in slides — the shell owns styling and behaviour")
    outside = plain(SECTION.sub("", src))
    if outside:
        errors.append(f'content outside <section class="slide">: "{outside[:80]}"')

    sections = list(SECTION.finditer(src))
    if not sections:
        errors.append('no <section class="slide"> found')
    elif len(sections) > 20:
        warnings.append(f"{len(sections)} slides — consider splitting into two decks")

    title = deck_title(src, slides_path.name[: -len(".slides.html")])
    esc = html.escape
    out_slides, images = [], 0
    for n, m in enumerate(sections, 1):
        head, body = m.group(1), m.group(2)
        a = attrs(head)
        kinds = a.get("class", "").split()
        if "slide" not in kinds:
            errors.append(f'slide {n}: <section> needs class="slide" (plus an optional slide--title / slide--section / slide--recap)')

        source = " ".join(a.get("data-source", "").split())
        if not source:
            errors.append(f'slide {n}: add data-source="modules/… §Section" — every slide cites where its content comes from')
        else:
            cited = [c.rstrip(".") for c in CITED.findall(source)]
            if not cited:
                errors.append(f'slide {n}: data-source must cite a file under modules/ (got "{source}")')
            for c in cited:
                if not (ROOT / c).exists():
                    errors.append(f"slide {n}: cited file does not exist: {c}")

        body, count = inline_images(body, slides_path.parent, n, errors)
        images += count

        words = len(plain(re.sub(r"<img\b[^>]*>", "", body)).split())
        if words > MAX_WORDS:
            warnings.append(f"slide {n}: {words} words (aim for ≤{MAX_WORDS}) — split it or cut to the essentials")
        items = len(re.findall(r"<li\b", body, re.I))
        if items > MAX_ITEMS:
            warnings.append(f"slide {n}: {items} list items (aim for ≤{MAX_ITEMS})")
        focus = classes_in(body).count("is-focus")
        if focus > 1:
            warnings.append(f"slide {n}: {focus} is-focus elements — keep one orange focal point per slide")
        unknown = sorted(set(classes_in(head + body)) - styled)
        if unknown:
            warnings.append(f"slide {n}: classes the shell doesn't style: {', '.join(unknown)} (see deck-guide.md)")

        cover = ""
        if "slide--title" in kinds:
            cover = (f'<div class="cover-top"><span class="lockup" role="img" aria-label="EPAM AI/RUN"></span>'
                     f"<span>{esc(PROGRAMME)}</span></div>")
        foot = (f'<footer class="foot"><span class="lockup" aria-hidden="true"></span>'
                f'<span class="foot-title">{esc(title)}</span>'
                f'<span class="foot-source">Source: {esc(source)}</span>'
                f'<span class="foot-no">{n} / {len(sections)}</span></footer>')
        out_slides.append(f'<section{head} aria-label="Slide {n} of {len(sections)}">{cover}{body.rstrip()}\n{foot}\n</section>')

    if errors:
        return None, errors, warnings, len(sections), 0

    lockup = base64.b64encode(LOCKUP.read_bytes()).decode("ascii")
    page = (shell.replace("{{LOCKUP}}", lockup)
                 .replace("{{TITLE}}", esc(title))
                 .replace("{{SLIDES}}", "\n\n".join(out_slides)))
    return page, errors, warnings, len(sections), images


def main(argv):
    # Agents capture output through a pipe; on Windows that pipe defaults to a legacy code page.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if len(argv) != 2 or not argv[1].endswith(".slides.html"):
        print("Usage: python3 tutor/visuals/build-deck.py <path>/<name>.slides.html", file=sys.stderr)
        return 2
    slides_path = Path(argv[1]).resolve()
    if not slides_path.is_file():
        print(f"Not found: {argv[1]}", file=sys.stderr)
        return 2

    page, errors, warnings, slides, images = build(slides_path)
    for e in errors:
        print(f"  ERROR: {e}")
    for w in warnings:
        print(f"  WARN:  {w}")
    if page is None:
        print(f"Not built — fix {len(errors)} error(s) above.")
        return 1

    out = slides_path.with_name(slides_path.name[: -len(".slides.html")] + ".html")
    out.write_text(page, encoding="utf-8")
    try:
        shown = out.relative_to(ROOT)
    except ValueError:
        shown = out
    print(f"Built {shown} — {slides} slides, {images} image(s) inlined, "
          f"{out.stat().st_size / 1024:.0f} KB, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
