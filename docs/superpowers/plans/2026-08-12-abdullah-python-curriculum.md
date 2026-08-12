# Abdullah Python Curriculum — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build 18 Arabic-first visual Jupyter lessons (plus matching homework + solutions) that teach Abdullah functional programming, algorithms, and data structures per the approved design spec.

**Architecture:** Self-contained notebooks under `lessons/`, `homework/`, and `solutions/`. Dual Colab/local via a first-cell install guard. Shared pedagogy template in every lesson. Manim only for lessons 10–12 and 15–18, always with matplotlib fallback. Build **one lesson number at a time** (lesson → verify → homework → solutions → next).

**Tech Stack:** Python 3.10+, Jupyter, matplotlib, ipywidgets, numpy, networkx, optional manim (Community Edition), stdlib `functools`.

**Spec:** `docs/superpowers/specs/2026-08-12-abdullah-python-curriculum-design.md` (especially §3, §3.1, §5, §6).

**Commits:** Do **not** auto-commit unless the user explicitly asks.

---

## File structure

| Path | Responsibility |
|------|----------------|
| `README.md` | Arabic setup for parent + Abdullah (Colab vs local) |
| `requirements.txt` | Pinned baseline packages |
| `lessons/XX_*.ipynb` | Teacher-guided lesson |
| `homework/XX_homework.ipynb` | Independent practice |
| `solutions/XX_homework_solutions.ipynb` | Parent answer key |
| `docs/` | Source curriculum notes + design/plans |
| `scripts/` | Helper tools (RTL formatting) |
| `docs/superpowers/specs/...` | Design (already written) |
| `docs/superpowers/plans/...` | This plan |

---

## Shared conventions (every notebook)

**Language:** Arabic prose; English keywords with Arabic gloss on first use; English identifiers.

**Lesson cell order (§5):** Title → Install → معلم tip → المشكلة → الهدف (numeric when useful) → محاكاة يدوية → لبنة أولى → تطوير+تتبع → كود معطوب؟ → Profiling → مهمة المهندس → تدريب سريع → link to homework.

**Install cell pattern:**

```python
# %% packages
import sys
import subprocess

def ensure(pkgs):
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *pkgs])

ensure(["matplotlib", "ipywidgets"])  # add others per lesson
```

**Verification for each lesson:** execute key code cells with `jupyter nbconvert --to notebook --execute` **or** extract/run the pure Python functions in a small smoke script if Manim/widgets block headless execute. Minimum: all non-interactive logic runs without error.

**§3.1 gate:** Before marking a lesson done, check every checklist row for that lesson ID is present in the notebook.

---

### Task 0: Project scaffolding

**Files:**
- Create: `README.md`
- Create: `requirements.txt`
- Create: `lessons/.gitkeep`, `homework/.gitkeep`, `solutions/.gitkeep`, `assets/.gitkeep`

- [x] **Step 1: Write `requirements.txt`**
- [x] **Step 2: Write `README.md`**
- [x] **Step 3: Ensure folders exist**
- [x] **Step 4: Install local deps for authoring** (via `uv venv` + `uv pip`)

### Task 1–4 status: DONE (notebooks executed OK)

---

### Task 1: Lesson 01 — Higher-Order Functions + Lambda + `map` (+ Stateful intro)

**Files:**
- Create: `lessons/01_higher_order_map.ipynb`
- Create: `homework/01_homework.ipynb`
- Create: `solutions/01_homework_solutions.ipynb`

**§3.1 required content:**
- Higher-Order Function explained + practiced
- Lambda + `map`
- محول الأنماط الرياضية: apply algebraic formula to a number sequence via `map`
- Short Stateful Function intro (counter/closure) — deep dive reserved for 04
- Light `%timeit` OK (map vs manual loop)

**Numeric goals example:** transform a list of length 20 correctly; show map version is comparable/faster than a verbose loop on length ≥ 10_000 via `%timeit`.

- [ ] **Step 1: Create lesson notebook** following full §5 template, Arabic text, English keywords. Include:
  - Visual: before/after bar or stem plot of values under formula (e.g. `f(x) = 2*x + 1`)
  - Hand simulation table for `x = [1,2,3,4,5]`
  - Broken code: forgetting `list(map(...))` or mutating while mapping
  - Stateful intro: tiny counter closure vs pure `double`
  - Python Tutor link optional for lambda/`map` mental model

- [ ] **Step 2: Smoke-test lesson logic**

```bash
python3 - <<'PY'
nums = [1,2,3,4,5]
assert list(map(lambda x: 2*x+1, nums)) == [3,5,7,9,11]
print("01 core OK")
PY
```

Expected: `01 core OK`

- [ ] **Step 3: Create `homework/01_homework.ipynb`** — new formula + stub cells; numeric goal stated; no solutions.

- [ ] **Step 4: Create `solutions/01_homework_solutions.ipynb`** — filled answers + short grading notes.

- [ ] **Step 5: Mark §3.1 rows for lesson 01 done**

---

### Task 2: Lesson 02 — `filter` + `zip`

**Files:** `lessons/02_filter_zip.ipynb`, `homework/02_homework.ipynb`, `solutions/02_homework_solutions.ipynb`

**§3.1:** Continue math-pattern theme; `filter` by divisibility; `zip` pairing sequences; visuals of kept vs dropped values.

- [ ] **Step 1:** Build lesson (full template)
- [ ] **Step 2:** Smoke-test filter/zip assertions
- [ ] **Step 3:** Homework + solutions
- [ ] **Step 4:** §3.1 check for 02

---

### Task 3: Lesson 03 — `reduce` + `any` / `all`

**Files:** `lessons/03_reduce_any_all.ipynb`, `homework/03_homework.ipynb`, `solutions/03_homework_solutions.ipynb`

**§3.1:** حاسبة السلاسل with `functools.reduce`; `any`/`all` on same data; print-trace of accumulator.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 4: Lesson 04 — Pure vs Stateful + Composition & Pipelines

**Files:** `lessons/04_composition_pure_stateful.ipynb`, `homework/04_homework.ipynb`, `solutions/04_homework_solutions.ipynb`

**§3.1:** Deep Pure vs Stateful; pipeline raw → `filter` → `map` → `reduce` in one readable composition; `%timeit` light compare.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 5: Lesson 05 — Generators (`yield`)

**Files:** `lessons/05_generators.ipynb`, …

**§3.1:** Infinite Fibonacci-style generator without storing all terms; memory contrast vs list.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 6: Lesson 06 — Recursion

**Files:** `lessons/06_recursion.ipynb`, …

**§3.1:** Linux-style file tree (Root → subdirs → Leaves) as nested dict/list; recursive path find; **Python Tutor** link; base case emphasis; broken infinite recursion example (guarded / explained, do not hang kernel — use depth limit demo).

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 7: Lesson 07 — Stack (LIFO)

**Files:** `lessons/07_stack.ipynb`, …

**§3.1:** Algebra bracket checker; CPU/stack framing tip; visual stack trace with prints/matplotlib.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 8: Lesson 08 — Queue (FIFO)

**Files:** `lessons/08_queue.ipynb`, …

**§3.1:** CPU task scheduler simulator (queue of text commands); system analogy.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 9: Lesson 09 — Linear Search

**Files:** `lessons/09_linear_search.ipynb`, …

**§3.1:** Search in large sequence; step counter; numeric goals; preview widget OK; `%timeit`.

- [ ] Build lesson → smoke-test → homework → solutions → §3.1

---

### Task 10: Lesson 10 — Bubble Sort (Manim + fallback)

**Files:** `lessons/10_bubble_sort.ipynb`, …

**§3.1:** Full Bubble Sort; **print array after every Swap**; Manim scene **required** + matplotlib fallback; profiling.

- [ ] Build lesson → verify fallback always; try Manim if available → homework → solutions → §3.1

---

### Task 11: Lesson 11 — Selection Sort (Manim + fallback)

**Files:** `lessons/11_selection_sort.ipynb`, …

**§3.1:** Selection Sort + swap/selection traces; Manim + fallback.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 12: Lesson 12 — Binary Search (Manim + fallback)

**Files:** `lessons/12_binary_search.ipynb`, …

**§3.1:** Binary search on sorted data; step counts; Manim + fallback; note “needs sorted input”.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 13: Lesson 13 — Big O + Profiling

**Files:** `lessons/13_big_o_profiling.ipynb`, …

**§3.1:** Compare linear vs binary (and sorts as relevant); $O(n)$ / $O(\log n)$ / $O(1)$; **ipywidgets slider n from ~10 to 100_000**; step charts + `%timeit`.

- [ ] Build lesson → verify core compare functions → homework → solutions → §3.1

---

### Task 14: Lesson 14 — Hash Maps

**Files:** `lessons/14_hash_maps.ipynb`, …

**§3.1:** Dict as Hash Map; instant lookup vs linear scan; profiling contrast.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 15: Lesson 15 — Nodes + Singly Linked List (Manim + fallback)

**Files:** `lessons/15_singly_linked_list.ipynb`, …

**§3.1:** Process Manager insert-at-head; Node concept; matplotlib/NetworkX draw; Manim + fallback; Python Tutor link.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 16: Lesson 16 — Doubly Linked List (Manim + fallback)

**Files:** `lessons/16_doubly_linked_list.ipynb`, …

**§3.1:** Smart playlist Next/Previous; Manim + fallback; NetworkX/matplotlib.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 17: Lesson 17 — Binary Tree + Expression Tree (Manim + fallback)

**Files:** `lessons/17_binary_tree.ipynb`, …

**§3.1:** Expression tree (numbers = leaves, ops = nodes) + recursive evaluate; Linux FS analogy; NetworkX/matplotlib; Manim + fallback.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 18: Lesson 18 — BST (Manim + fallback)

**Files:** `lessons/18_bst.ipynb`, …

**§3.1:** BST insert/search; **Manim animated search** (nodes/arrows) + matplotlib fallback; tie to Binary Search lesson.

- [ ] Build lesson → verify → homework → solutions → §3.1

---

### Task 19: Final polish

- [ ] Update `README.md` lesson table with checkmarks / one-line description each
- [ ] Confirm every §3.1 row maps to an existing notebook section
- [ ] Confirm `solutions/` not linked from kid-facing homework as clickable “open answers”
- [ ] Optional: add `.gitignore` with `.superpowers/`, `__pycache__/`, `.ipynb_checkpoints/`

---

## Execution order (strict)

`Task 0 → Task 1 → Task 2 → … → Task 18 → Task 19`

Never start Task N+1 until Task N’s lesson smoke-test and homework/solutions exist.

**Preferred execution mode for this project:** Inline, one notebook at a time (per stakeholder request), with a short status update after each lesson number.
