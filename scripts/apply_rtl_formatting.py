"""Apply RTL Arabic + LTR English formatting to curriculum notebooks.

Usage:
  .venv/bin/python scripts/apply_rtl_formatting.py
"""
from __future__ import annotations

import re
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell

ROOT = Path(__file__).resolve().parents[1]

STYLE_SRC = r'''# تنسيق عربي RTL مع عزل الكلمات الإنجليزية (يعمل في Jupyter و Colab)
from IPython.display import display, HTML
display(HTML("""
<style>
.jp-RenderedHTMLCommon, .rendered_html, .markdown-body {
  direction: rtl !important;
  text-align: right !important;
  line-height: 1.9 !important;
  font-size: 16px !important;
  font-family: "Segoe UI", Tahoma, "Noto Naskh Arabic", "DejaVu Sans", Arial, sans-serif !important;
}
.jp-RenderedHTMLCommon code, .rendered_html code,
.jp-RenderedHTMLCommon pre, .rendered_html pre,
.jp-RenderedHTMLCommon tt, .rendered_html tt {
  direction: ltr !important;
  unicode-bidi: isolate !important;
  text-align: left !important;
  display: inline-block;
  font-family: "JetBrains Mono", "Fira Code", Consolas, "Courier New", monospace !important;
}
.jp-RenderedHTMLCommon span[dir="ltr"], .rendered_html span[dir="ltr"],
.jp-RenderedHTMLCommon b[dir="ltr"], .rendered_html b[dir="ltr"],
.jp-RenderedHTMLCommon strong[dir="ltr"], .rendered_html strong[dir="ltr"] {
  direction: ltr !important;
  unicode-bidi: isolate !important;
  display: inline-block;
}
.jp-RenderedHTMLCommon table, .rendered_html table {
  direction: rtl;
  margin-right: 0;
  margin-left: auto;
}
.jp-RenderedHTMLCommon th, .jp-RenderedHTMLCommon td,
.rendered_html th, .rendered_html td {
  text-align: right !important;
}
.markdown-cell .rendered, div.output_markdown {
  direction: rtl;
  text-align: right;
  line-height: 1.9;
}
</style>
"""))
print("تم تفعيل تنسيق العربية ✓")
'''

KEYWORDS = sorted(
    [
        "Higher-Order Functions",
        "Higher-Order Function",
        "Stateful Function",
        "Pure Function",
        "Lambda Function",
        "Singly Linked List",
        "Doubly Linked List",
        "Binary Search Tree",
        "Expression Tree",
        "Binary Tree",
        "Linear Search",
        "Binary Search",
        "Bubble Sort",
        "Selection Sort",
        "Hash Maps",
        "Hash Map",
        "Big O Notation",
        "Big O",
        "Call Stack",
        "Base Case",
        "Python Tutor",
        "Composition",
        "Pipeline",
        "Pipelines",
        "Generator",
        "Generators",
        "Recursion",
        "Accumulator",
        "Install",
        "Stack",
        "Queue",
        "LIFO",
        "FIFO",
        "Node",
        "Nodes",
        "Root",
        "Branches",
        "Leaves",
        "BST",
        "CPU",
        "Linux",
        "Manim",
        "push",
        "pop",
        "enqueue",
        "dequeue",
        "Swap",
        "swap",
        "map",
        "filter",
        "reduce",
        "zip",
        "lambda",
        "yield",
        "any",
        "all",
    ],
    key=len,
    reverse=True,
)

KEYWORD_RE = re.compile(
    r"(?<![\w`<>/])(" + "|".join(re.escape(k) for k in KEYWORDS) + r")(?![\w`])"
)
STYLE_MARKER = "تم تفعيل تنسيق العربية"


def protect_segments(text: str):
    vault: list[str] = []

    def stash(m):
        vault.append(m.group(0))
        return f"@@V{len(vault)-1}@@"

    text = re.sub(r"```[\s\S]*?```", stash, text)
    text = re.sub(r"`[^`]+`", stash, text)
    text = re.sub(r"\$\$[\s\S]*?\$\$", stash, text)
    text = re.sub(r"\$[^$]+\$", stash, text)
    text = re.sub(r"<[^>]+>", stash, text)
    return text, vault


def restore_segments(text: str, vault: list[str]) -> str:
    for i, val in enumerate(vault):
        text = text.replace(f"@@V{i}@@", val)
    return text


def wrap_keywords(text: str) -> str:
    text, vault = protect_segments(text)

    def repl(m):
        return f'<span dir="ltr"><b>{m.group(1)}</b></span>'

    text = KEYWORD_RE.sub(repl, text)
    return restore_segments(text, vault)


def wrap_rtl(source: str) -> str:
    s = source.strip()
    if 'dir="rtl"' in s or "dir='rtl'" in s:
        return source
    return (
        '<div dir="rtl" style="text-align:right; line-height:1.85; font-size:16px;">\n\n'
        + wrap_keywords(s)
        + "\n\n</div>"
    )


def process_notebook(path: Path) -> str:
    nb = nbformat.read(path, as_version=4)
    changed = False
    has_style = any(c.cell_type == "code" and STYLE_MARKER in c.source for c in nb.cells)
    if not has_style:
        nb.cells.insert(0, new_code_cell(STYLE_SRC))
        changed = True
    else:
        for c in nb.cells:
            if c.cell_type == "code" and STYLE_MARKER in c.source:
                if c.source != STYLE_SRC:
                    c.source = STYLE_SRC
                    changed = True
                break
    for c in nb.cells:
        if c.cell_type == "markdown":
            new_src = wrap_rtl(c.source)
            if new_src != c.source:
                c.source = new_src
                changed = True
    if changed:
        nbformat.write(nb, path)
        return "updated"
    return "unchanged"


def main() -> None:
    paths = (
        list((ROOT / "lessons").glob("*.ipynb"))
        + list((ROOT / "homework").glob("*.ipynb"))
        + list((ROOT / "solutions").glob("*.ipynb"))
    )
    counts = {"updated": 0, "unchanged": 0}
    for p in sorted(paths):
        r = process_notebook(p)
        counts[r] += 1
        print(f"{r:10} {p.relative_to(ROOT)}")
    print(counts)


if __name__ == "__main__":
    main()
