"""Apply robust RTL Arabic + LTR English formatting to curriculum notebooks.

Usage:
  .venv/bin/python scripts/apply_rtl_formatting.py
"""
from __future__ import annotations

import re
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell

ROOT = Path(__file__).resolve().parents[1]
RLM = "\u200f"
STYLE_MARKER = "تم تفعيل تنسيق العربية"

STYLE_SRC = r'''# تنسيق عربي RTL قوي + عزل الإنجليزية (Jupyter / Colab / VS Code)
from IPython.display import display, HTML
display(HTML(r"""
<style>
.abdo-rtl {
  direction: rtl !important;
  text-align: right !important;
  unicode-bidi: isolate;
  line-height: 1.95 !important;
  font-size: 16.5px !important;
  font-family: "Segoe UI", Tahoma, "Noto Naskh Arabic", "DejaVu Sans", Arial, sans-serif !important;
}
.abdo-rtl p,
.abdo-rtl li,
.abdo-rtl h1,
.abdo-rtl h2,
.abdo-rtl h3,
.abdo-rtl h4,
.abdo-rtl blockquote {
  direction: rtl !important;
  text-align: right !important;
  unicode-bidi: plaintext;
}
.abdo-rtl ul, .abdo-rtl ol {
  direction: rtl !important;
  padding-right: 1.4em !important;
  padding-left: 0 !important;
}
.abdo-rtl table {
  direction: rtl !important;
  margin-right: 0 !important;
  margin-left: auto !important;
  border-collapse: collapse;
}
.abdo-rtl th, .abdo-rtl td {
  text-align: right !important;
  unicode-bidi: plaintext;
  padding: 0.35em 0.6em;
}
/* لا تستخدم inline-block — تسبب انقلاب آخر سطر */
.abdo-rtl code,
.abdo-rtl .abdo-eng,
.abdo-eng {
  direction: ltr !important;
  unicode-bidi: isolate !important;
  font-family: "JetBrains Mono", "Fira Code", Consolas, "Courier New", monospace !important;
  font-weight: 600;
}
.abdo-rtl pre, .abdo-rtl pre code {
  direction: ltr !important;
  unicode-bidi: isolate !important;
  text-align: left !important;
  display: block;
}
.jp-RenderedHTMLCommon, .rendered_html, .markdown-body {
  font-family: "Segoe UI", Tahoma, "Noto Naskh Arabic", "DejaVu Sans", Arial, sans-serif;
}
</style>
"""))
print("تم تفعيل تنسيق العربية ✓")
'''

# Avoid ultra-short tokens that create noisy wraps inside Arabic prose unless in backticks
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
        "Lazy Evaluation",
        "Composition",
        "Pipelines",
        "Pipeline",
        "Profiling",
        "Generators",
        "Generator",
        "Recursion",
        "Accumulator",
        "initializer",
        "functools",
        "Install",
        "Problem",
        "Goal",
        "Stateful",
        "Lambda",
        "Manim",
        "Linux",
        "Leaves",
        "Branches",
        "Nodes",
        "Node",
        "Stack",
        "Queue",
        "LIFO",
        "FIFO",
        "Root",
        "Pure",
        "BST",
        "CPU",
        "True",
        "False",
        "None",
        "enqueue",
        "dequeue",
        "push",
        "pop",
        "Swap",
        "swap",
        "%timeit",
        "timeit",
        "yield",
        "lambda",
        "filter",
        "reduce",
        "map",
        "zip",
        "any",
        "all",
    ],
    key=len,
    reverse=True,
)

KEYWORD_RE = re.compile(
    r"(?<![\w./])(" + "|".join(re.escape(k) for k in KEYWORDS) + r")(?![\w./])"
)

OUTER_DIV_RE = re.compile(
    r'^\s*<div\b[^>]*(?:abdo-rtl|dir=["\']rtl["\'])[^>]*>\s*',
    re.IGNORECASE | re.DOTALL,
)
CLOSE_DIV_RE = re.compile(r"\s*</div>\s*$", re.IGNORECASE)
# unwrap previous eng markup back to readable markdown/text
ENG_SPAN_RE = re.compile(
    r'<span\b[^>]*class=["\'][^"\']*abdo-eng[^"\']*["\'][^>]*>\s*(?:<b>|<strong>)?(.*?)(?:</b>|</strong>)?\s*</span>\u200f?',
    re.IGNORECASE | re.DOTALL,
)
ENG_SPAN_DIR_RE = re.compile(
    r'<span\s+dir=["\']ltr["\']\s*>\s*(?:<b>|<strong>)?(.*?)(?:</b>|</strong>)?\s*</span>\u200f?',
    re.IGNORECASE | re.DOTALL,
)
CODE_HTML_RE = re.compile(
    r'<code\b[^>]*>(.*?)</code>\u200f?',
    re.IGNORECASE | re.DOTALL,
)


def unwrap_rtl(source: str) -> str:
    s = source.strip()
    # peel nested outer wrappers
    for _ in range(3):
        ns = OUTER_DIV_RE.sub("", s)
        ns = CLOSE_DIV_RE.sub("", ns).strip()
        if ns == s:
            break
        s = ns

    # repeatedly unwrap eng spans / code html
    for _ in range(5):
        prev = s
        s = ENG_SPAN_RE.sub(r"\1", s)
        s = ENG_SPAN_DIR_RE.sub(r"\1", s)

        def code_to_ticks(m):
            inner = re.sub(r"<[^>]+>", "", m.group(1))
            inner = inner.replace(RLM, "").strip()
            if "`" in inner or "\n" in inner:
                return inner
            return f"`{inner}`"

        s = CODE_HTML_RE.sub(code_to_ticks, s)
        s = s.replace(RLM, "")
        if s == prev:
            break
    return s.strip()


class Protector:
    def __init__(self):
        self.vault: list[str] = []

    def stash(self, m: re.Match) -> str:
        self.vault.append(m.group(0))
        return f"@@V{len(self.vault)-1}@@"

    def protect(self, text: str) -> str:
        # protect whole elements first (content included)
        text = re.sub(r"```[\s\S]*?```", self.stash, text)
        text = re.sub(r"<pre\b[^>]*>[\s\S]*?</pre>", self.stash, text, flags=re.I)
        text = re.sub(r"<code\b[^>]*>[\s\S]*?</code>", self.stash, text, flags=re.I)
        # nested spans: innermost first by repeating
        for _ in range(4):
            text2 = re.sub(
                r"<span\b[^>]*>[\s\S]*?</span>", self.stash, text, flags=re.I
            )
            if text2 == text:
                break
            text = text2
        text = re.sub(r"`[^`\n]+`", self.stash, text)
        text = re.sub(r"\$\$[\s\S]*?\$\$", self.stash, text)
        text = re.sub(r"\\\([\s\S]*?\\\)", self.stash, text)
        text = re.sub(r"(?<!\$)\$[^$\n]+\$", self.stash, text)
        text = re.sub(r"<[^>]+>", self.stash, text)
        return text

    def restore(self, text: str) -> str:
        for i in range(len(self.vault) - 1, -1, -1):
            text = text.replace(f"@@V{i}@@", self.vault[i])
        return text


def eng(text: str, bold: bool = False) -> str:
    inner = f"<b>{text}</b>" if bold else text
    return f'<span class="abdo-eng" dir="ltr">{inner}</span>{RLM}'


def code_eng(text: str) -> str:
    return f'<code class="abdo-eng" dir="ltr">{text}</code>{RLM}'


def wrap_inline_code(text: str) -> str:
    parts = re.split(r"(```[\s\S]*?```)", text)
    out = []
    for part in parts:
        if part.startswith("```"):
            out.append(part)
        else:
            out.append(re.sub(r"`([^`\n]+)`", lambda m: code_eng(m.group(1)), part))
    return "".join(out)


def wrap_math(text: str) -> str:
    def repl(m):
        return eng(m.group(0), bold=False)

    text = re.sub(r"\\\([\s\S]*?\\\)", repl, text)
    text = re.sub(r"(?<!\$)\$([^$\n]+)\$(?!\$)", repl, text)
    return text


def wrap_keywords(text: str) -> str:
    p = Protector()
    protected = p.protect(text)

    def repl(m):
        return eng(m.group(1), bold=True)

    protected = KEYWORD_RE.sub(repl, protected)
    return p.restore(protected)


def fix_section_headings(text: str) -> str:
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if re.match(r"^##\s*المشكلة(?:\s*\(\s*Problem\s*\))?\s*$", stripped, re.I):
            lines.append(f"## المشكلة {eng('(Problem)')}")
            continue
        if re.match(r"^##\s*الهدف(?:\s*\(\s*Goal\s*\))?\s*$", stripped, re.I):
            lines.append(f"## الهدف {eng('(Goal)')}")
            continue

        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            hashes, title = hm.group(1), hm.group(2)
            plain = re.sub(r"<[^>]+>", "", title).replace(RLM, "").strip()
            # Arabic-led mixed headings: leave for keyword/code wrappers
            if re.search(r"[\u0600-\u06FF]", plain):
                lines.append(line)
                continue
            # English-only heading
            if re.match(r"^[A-Za-z0-9_%(`]", plain):
                if "abdo-eng" not in title:
                    lines.append(f"{hashes} {eng(title)}")
                    continue
        lines.append(line)
    return "\n".join(lines)


def ensure_paragraph_rlm(text: str) -> str:
    out = []
    for line in text.splitlines():
        raw = line.rstrip()
        if not raw or raw.strip().startswith("```") or raw.strip().startswith("|"):
            out.append(line)
            continue
        if raw.endswith(RLM):
            out.append(raw)
            continue
        core = re.sub(r"<[^>]+>", "", raw).replace(RLM, "").rstrip()
        if (
            core
            and re.search(r"[\u0600-\u06FF]", core)
            and re.search(r"[A-Za-z0-9_`\)\]\.]$", core)
        ):
            raw = raw + RLM
        out.append(raw)
    return "\n".join(out)


def wrap_rtl(source: str) -> str:
    s = unwrap_rtl(source)
    # 1) headings first (already emits eng spans)
    s = fix_section_headings(s)
    # 2) math then code — full elements
    s = wrap_math(s)
    s = wrap_inline_code(s)
    # 3) keywords only on unprotected text
    s = wrap_keywords(s)
    s = ensure_paragraph_rlm(s)
    return f'<div class="abdo-rtl" dir="rtl" style="text-align:right;">\n\n{s}\n\n</div>'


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
        if c.cell_type != "markdown":
            continue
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
