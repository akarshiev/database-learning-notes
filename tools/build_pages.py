"""Build docs/index.html and docs/en.html from README.md (requires markdown-it-py)."""
import re
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt("commonmark", {"html": True}).enable("table")
CHAPTER = re.compile(r'<p><a id="([a-z-]+)"></a></p>\s*<h2>(.*?)</h2>')
LINK = re.compile(r'\[([^\]]+)\]\(')


def translated(label, lang):
    english, sep, uzbek = label.partition(" / ")
    return uzbek if sep and lang == "uz" else english


def localize(source, lang):
    """Keep shared examples intact and select the matching prose and table labels."""
    result = []
    fenced = parallel = False
    for line in source.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            if line.startswith("[O'zbekcha o'qish]"):
                continue  # The site header already links both editions.
            if line.startswith(("**UZ** ", "**EN** ")):
                marker, line = line.split(" ", 1)
                if marker != f"**{lang.upper()}**":
                    continue
            elif line.startswith("#"):
                prefix, title = re.fullmatch(r"(#+ (?:\d+\. )?)(.*)", line).groups()
                line = prefix + translated(title, lang)
            elif line.startswith("|"):
                cells = [c.strip() for c in line.strip("|").split("|")]
                if cells[1:] in (["Task", "Vazifa"], ["Question", "Savol"]):
                    parallel = True
                if parallel:
                    cells = [cells[0], cells[2 if lang == "uz" else 1]]
                cells = [LINK.sub(lambda m: "[" + translated(m[1], lang) + "](", c) for c in cells]
                line = "| " + " | ".join(translated(c, lang) for c in cells) + " |"
            elif line.startswith("!["):
                line = LINK.sub(lambda m: "[" + translated(m[1], lang) + "](", line)
                line = line.replace("](docs/assets/", "](assets/")
            elif line.startswith("<summary>"):
                label = line.removeprefix("<summary>").removesuffix("</summary>")
                line = f"<summary>{translated(label, lang)}</summary>"
            if not line.startswith("|"):
                parallel = False
        result.append(line)
    return "\n".join(result)


def build(source, lang):
    body = MD.render(localize(source, lang))
    chapters = CHAPTER.findall(body)
    if len(chapters) != len(re.findall(r'^## \d+\.', source, re.M)):
        raise ValueError("Each numbered chapter needs an anchor.")
    body = CHAPTER.sub(r'<h2 id="\1">\2</h2>', body)
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    nav = "".join(f'<a href="#{slug}">{title}</a>' for slug, title in chapters)
    uz = lang == "uz"
    title = "PostgreSQL qo'llanmasi" if uz else "PostgreSQL Handbook"
    contents = "Mundarija" if uz else "Contents"
    switches = "".join(
        f'<a href="{file}" hreflang="{code}" lang="{code}" aria-label="{label}"'
        + (' aria-current="page"' if lang == code else "")
        + f'>{code.upper()}</a>'
        for code, file, label in (("uz", "index.html", "O'zbekcha"), ("en", "en.html", "English"))
    )
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="reader.css"><script defer src="reader.js"></script></head>
<body><a class="skip" href="#book">{"Matnga o'tish" if uz else "Skip to content"}</a>
<header><a href="#book">{title}</a><div class="controls"><nav class="languages" aria-label="{'Til' if uz else 'Language'}">{switches}</nav>
<a href="https://github.com/akarshiev/database-learning-notes">GitHub</a></div></header>
<div class="layout"><aside><nav aria-label="{contents}"><b>{contents}</b>{nav}</nav></aside>
<main id="book">{body}</main></div></body></html>
"""


if __name__ == "__main__":
    source = (ROOT / "README.md").read_text()
    for edition, file in (("uz", "index.html"), ("en", "en.html")):
        (ROOT / "docs" / file).write_text(build(source, edition))
