# Design: Abdullah Python Curriculum (Visual Notebooks)

**Date:** 2026-08-12  
**Learner:** Abdullah (age 11) — knows Python syntax and basics  
**Language:** Arabic for explanations; English for code, keywords, and method names (with Arabic in parentheses), e.g. `Composition (التركيب الوظيفي)`  
**Goal:** Build an engineering mindset: functional style, algorithms, data structures, visual understanding, and performance awareness — not UI development.

---

## 1. Product decisions (locked)

| Decision | Choice |
|----------|--------|
| Runtime | Dual: Google Colab **and** local Jupyter / VS Code / Cursor |
| Granularity | One focused lesson per notebook (~18 lessons) |
| Homework | Hybrid: short practice inside lesson + separate homework notebook |
| Answers | Separate `solutions/` folder (for parent/teacher only) |
| Teaching mode | Parent/teacher guided lessons; homework done independently |
| Visuals | Matplotlib + ipywidgets + print-traces everywhere; **Manim** only for hard visual topics |
| Functional style | Prefer pure functions, HOF, composition; loops only when the algorithm needs mutation (with explicit why) |

---

## 2. Learning principles

1. **Visual first:** see the problem and how data moves before/while coding.
2. **Measurable goals:** each lesson states المشكلة + الهدف, including numeric targets when useful (steps, time via `%timeit`, input size).
3. **Functional as default:** Higher-Order Functions early; Pure vs Stateful; Composition before algorithms/structures.
4. **Broken code on purpose:** at least one “كود معطوب؟” cell that fails or is inefficient, with why.
5. **Profiling habit:** compare slow vs fast versions with step counts and/or `%timeit`.
6. **Safe sandbox:** small cells, run independently, then grow complexity.
7. **System analogies:** Stack/Queue → CPU scheduling; Trees → file system; Linked List → process/playlist — not “student grades” toys only.

---

## 3. Curriculum order (18 lessons)

| # | File stem | Title | Notes |
|---|-----------|-------|-------|
| 01 | `01_higher_order_map` | Higher-Order Functions + Lambda + `map` (+ short Stateful intro) | Math pattern converter via `map`; HOF explicit |
| 02 | `02_filter_zip` | `filter` + `zip` | Filter divisible values; pair sequences with `zip` |
| 03 | `03_reduce_any_all` | `reduce` + `any` / `all` | Series/accumulator calculator |
| 04 | `04_composition_pure_stateful` | Pure vs Stateful + Composition & Pipelines | Raw data → filter → map → reduce pipeline |
| 05 | `05_generators` | Generators (`yield`) | Infinite Fibonacci-style sequence without storing all |
| 06 | `06_recursion` | Recursion + base case | Linux-style file tree walk (Root → folders → Leaves) + Python Tutor |
| 07 | `07_stack` | Stack (LIFO) | Algebra bracket checker |
| 08 | `08_queue` | Queue (FIFO) | CPU task scheduler simulator |
| 09 | `09_linear_search` | Linear Search | Find value in large sequence; count steps |
| 10 | `10_bubble_sort` | Bubble Sort | Manim **required** + matplotlib fallback |
| 11 | `11_selection_sort` | Selection Sort | Manim **required** + matplotlib fallback |
| 12 | `12_binary_search` | Binary Search | After sorts; Manim **required** + matplotlib fallback |
| 13 | `13_big_o_profiling` | Big O + Profiling | Compare 09–12; ipywidgets n=10…100_000; `%timeit` + step charts |
| 14 | `14_hash_maps` | Hash Maps (dictionaries) | Instant lookup contrast vs linear search |
| 15 | `15_singly_linked_list` | Nodes + Singly Linked List | Process manager (insert at head); Manim **required** + fallback |
| 16 | `16_doubly_linked_list` | Doubly Linked List | Playlist Next/Previous; Manim **required** + fallback |
| 17 | `17_binary_tree` | Binary Tree + Expression Tree | Expression tree + Linux FS analogy; NetworkX/matplotlib; Manim **required** + fallback |
| 18 | `18_bst` | Binary Search Tree (BST) | Animated search (Manim) + fallback; after Binary Search |

**Not included as full lessons (YAGNI for age 11):** list comprehensions, decorators, currying, monads, heavy `itertools`.

**Functional coverage:** HOF, lambda, map, filter, zip, reduce, any/all, pure functions, stateful functions (intro + deep), composition/pipelines, generators, recursion — reinforced in later lessons.

### 3.1 Mandatory applications checklist (from source MD files)

**Rule:** Every named application / demo below **must** appear in the listed lesson (as the main scenario, a major section, or an explicit “تطبيق” cell). Do not substitute with unrelated toy examples (e.g. student grades) when a system/math application is specified.

#### From `docs/gemini-code-1786525502084.md`

| Source application | Lesson | Required deliverable |
|--------------------|--------|----------------------|
| محول الأنماط الرياضية — `map` applies algebraic formula to a number sequence | **01** | Full walkthrough + visual before/after values |
| ثم `filter` للقيم التي تقبل القسمة على رقم محدد | **02** | Continues the pattern theme; filter by divisibility |
| `zip` للربط المتوازي | **02** | Pair two sequences (e.g. x with f(x) or two series) |
| حاسبة السلاسل — `reduce` يجمع متتالية رياضية | **03** | Series/sum (or similar fold) with `reduce` |
| `any` / `all` | **03** | Logical checks on the same series/data |
| خط المعالجة — بيانات خام → `filter` → `map` → `reduce` | **04** | One readable pipeline (composition) |
| Pure Functions | **04** | Explicit examples + contrast |
| مولد المتتاليات اللانهائية (Fibonacci) بدون استهلاك الذاكرة | **05** | `yield` Fibonacci (or same-family) generator |
| متتبع شجرة الملفات — recursion داخل مجلدات فرعية | **06** | Recursive walk (nested dict/list = folders); find a path |
| التحقق من الأقواس الجبرية (Stack) | **07** | Bracket/paren validator for a math expression |
| محاكي جدولة المهام (Queue / CPU) | **08** | Queue of text commands processed FIFO |
| البحث الخطي عن رقم في متتالية ضخمة + عدّ الخطوات | **09** | Linear search + step counter + large-n demo |
| Bubble Sort | **10** | Full algorithm + swap trace |
| Selection Sort | **11** | Full algorithm + swap trace |
| البحث الثنائي + قياس الفرق في عدد الخطوات مقابل الخطي | **12** + **13** | Binary search in 12; head-to-head step/time compare in 13 |
| Big O: $O(n)$ vs $O(\log n)$ vs $O(1)$ | **13** | Simple Arabic explanation + charts |
| Hash Maps للاسترجاع اللحظي | **14** | Dict as hash map; contrast with linear scan |
| مدير العمليات — إدراج مهمة طارئة في بداية القائمة المرتبطة | **15** | Singly linked list insert-at-head (Process Manager) |
| قائمة التشغيل الذكية — Next / Previous | **16** | Doubly linked list playlist |
| شجرة التعبيرات الرياضية — أوراق = أرقام، عُقد = عمليات، حل بالاستدعاء الذاتي | **17** | Expression tree build + evaluate |
| Binary Search Tree | **18** | Insert/search; tie back to binary search idea |

#### From `docs/plus.md` (pedagogy & demos that must be built in)

| Source requirement | Where | Required deliverable |
|--------------------|-------|----------------------|
| Python Tutor لرؤية الذاكرة / Recursion | **06**, also **15** (and other pointer-heavy lessons as useful) | Clickable Python Tutor links with the lesson’s sample code |
| Trace Visualization — طباعة المصفوفة بعد كل Swap | **10**, **11** | Print array after every swap (not only final result) |
| Matplotlib (و NetworkX عند الأشجار) | Trees/nodes lessons **15–18**; charts elsewhere as needed | Draw nodes/edges or hierarchical layout in-notebook |
| ipywidgets slider: حجم المتتالية من ~10 إلى 100_000 ومقارنة Linear vs Binary | **13** (and usable preview in **09**/**12**) | Interactive slider demo of step counts / time |
| Manim — BST nodes/arrows تتحرك أثناء البحث | **18** (plus other Manim-required lessons) | Animated BST search scene + matplotlib fallback |
| Trees ↔ محاكاة نظام ملفات Linux (Root → subdirs → Leaves) | **06** and/or **17** | Explicit filesystem analogy + coding model (nested structure) |
| Stacks & Queues ↔ جدولة مهام المعالج (CPU) | **07** tip + **08** main app | System-level framing, not classroom-grade toys |
| `%timeit` بعد خوارزمية استخراج نمط / مقارنة أداء | **01–04** light use; strong use in **09–14** | At least one `%timeit` (or step+time) where efficiency is the point |
| هيكل الدرس: سيناريو → محاكاة يدوية → لبنة → تتبع → كفاءة → مهمة المهندس | **Every lesson** | Matches §5 template |

**Stateful / HOF (design-session additions, still mandatory):** short Stateful intro in **01**; deep Pure vs Stateful in **04**; Higher-Order Functions named and practiced in **01**.

---

## 4. Repository layout

```text
abdo-py/
  README.md
  requirements.txt
  lessons/
    01_higher_order_map.ipynb
    ...
    18_bst.ipynb
  homework/
    01_homework.ipynb
    ...
    18_homework.ipynb
  solutions/
    01_homework_solutions.ipynb
    ...
    18_homework_solutions.ipynb
  docs/            # source curriculum notes + design/plans
  scripts/         # helper tools (RTL formatting, etc.)
  docs/superpowers/specs/   # this design
```

`solutions/` is for the parent/teacher; Abdullah works in `lessons/` and `homework/` only.

---

## 5. Standard lesson notebook template

Every `lessons/XX_*.ipynb` follows this structure:

1. **Title + what you will learn** (Arabic + English keywords)
2. **Install cell** — only required packages; Colab/local safe (`pip install` guarded)
3. **ملاحظات للمعلّم** — short teaching tip
4. **المشكلة** — concrete scenario
5. **الهدف** — success criteria, including numeric goals when relevant (e.g. “≤ 10 خطوات”, “أسرع من النسخة البطيئة على قائمة طولها 100_000”)
6. **المحاكاة اليدوية** — table, diagram, or image before code
7. **اللبنة الأولى** — smallest working piece
8. **التطوير والتتبع** — grow the solution; print-trace / matplotlib / widgets; Python Tutor link where memory/recursion matters
9. **كود معطوب؟** — broken or naive version + explanation why
10. **Profiling** — step counter and/or `%timeit` when the topic benefits
11. **مهمة المهندس** — guided open challenge (still with teacher)
12. **تدريب سريع** — 1–3 short exercises in-notebook
13. **الواجب** — link/pointer to `homework/XX_homework.ipynb`

### Homework notebook template

1. Title + reminder of lesson concepts (no full solutions)
2. Install if needed
3. **المشكلة / الهدف** (with numeric goals when useful)
4. Empty or stub cells for Abdullah to fill
5. Self-check ideas (expected shape of output, not full answer code)

### Solutions notebook

Mirror of homework with completed cells + brief grading notes for the parent.

---

## 6. Visualization strategy

| Tool | When |
|------|------|
| Markdown diagrams / tables | Every lesson (hand simulation) |
| `print` traces | Loops, swaps, recursion call stack |
| Matplotlib | Arrays, bar charts of steps/time, simple tree sketches |
| ipywidgets | Sliders for n, live re-run of search/sort demos |
| Python Tutor (link) | Recursion, linked list pointer mental model |
| Manim | Lessons **10, 11, 12, 15, 16, 17, 18** only. **Definition of Done:** author a Manim scene **and** a matplotlib (or step-plot) fallback in the same notebook. If Manim is not installed / fails to render, the fallback must still teach the visual idea. Lessons **01–09, 13–14** do **not** require Manim. |

Shared helper pattern: prefer self-contained notebooks; shared tooling lives in `scripts/` only when needed.

---

## 7. Dual environment (Colab + local)

- First code cell: install packages listed for that notebook only.
- Prefer stdlib + `matplotlib`, `ipywidgets`; Manim notebooks document install and provide a non-Manim fallback animation (matplotlib FuncAnimation or step plots) so the lesson still works if Manim fails.
- No hardcoded absolute paths; use relative paths under the repo.
- `%timeit` / `%%timeit` for profiling (works in both Jupyter and Colab).

### Planned packages (`requirements.txt`)

- `matplotlib`
- `ipywidgets`
- `numpy` (lightweight numeric demos / timing arrays)
- `networkx` (tree/graph drawings in lessons 15–18)
- `manim` (Community Edition; optional install for Manim lessons, with fallback always present)

---

## 8. Language & tone conventions

- Explanations in **Arabic** (clear, respectful, age-appropriate).
- Keep English: `map`, `filter`, `reduce`, `Stack`, `Queue`, `Composition`, `Pure Function`, `Stateful Function`, `Higher-Order Function`, Big O symbols, etc., with Arabic gloss in parentheses on first use in each notebook.
- Variable/function names in English (`linear_search`, `is_pure_example`).
- Avoid slang; encourage “engineer” identity (مهمة المهندس).

---

## 9. Implementation plan (high level)

Build **one lesson at a time**, in order 01 → 18:

For each number `XX`:
1. Create `lessons/XX_*.ipynb` fully (template + working code + visuals).
2. Execute/verify critical cells locally (imports, sample runs, timing cells).
3. Create `homework/XX_homework.ipynb`.
4. Create `solutions/XX_homework_solutions.ipynb`.
5. Only then move to `XX+1`.

Also create upfront: `README.md`, `requirements.txt`, folder scaffolding.

**Out of scope for v1:** video hosting, auto-grading platform, web app UI, Arabic RTL notebook theme customization beyond markdown.

---

## 10. Success criteria

- Abdullah can explain each keyword in Arabic and use it in English in code.
- He can state المشكلة/الهدف and check numeric goals (steps/time) himself.
- He prefers composing small pure functions; can spot a stateful function and say what state it holds.
- He sees why linear search loses to binary search / hash maps on large n via profiling.
- Parent can teach from lesson notebooks and grade from `solutions/` without Abdullah needing that folder.

---

## 11. Source requirements

Derived from:

- `docs/gemini-code-1786525502084.md` — 8-phase curriculum content **and all named applications** (see §3.1 checklist)
- `docs/plus.md` — notebook pedagogy, Python Tutor, swap traces, Matplotlib/NetworkX, ipywidgets 10→100_000 demo, Manim BST, Linux FS + CPU analogies, `%timeit` (see §3.1)
- Stakeholder decisions in design session (dual runtime, split search/sort files, composition early, HOF + stateful, hybrid homework, solutions folder)

**Acceptance:** A lesson is incomplete if its §3.1 row(s) are missing from the notebook, even if the abstract topic is taught.
