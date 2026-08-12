# منهج عبد الله — تأسيس خوارزمي وهياكل بيانات (Python)

دفاتر تفاعلية (Jupyter) لتعلّم البرمجة الوظيفية، الخوارزميات، وهياكل البيانات مع تركيز على **التعلّم البصري** وقياس الأداء.

## لمن هذا؟

- **عبد الله:** افتح مجلد `lessons/` ثم `homework/` فقط.
- **الوالد / المعلّم:** الدروس + الإجابات في `solutions/` (لا تُعرض على عبد الله أثناء الحل).

## التشغيل

### محلياً (Cursor / Jupyter)

```bash
cd abdo-py
uv venv .venv          # أو: python3 -m venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt   # أو: pip install -r requirements.txt
jupyter notebook lessons/
```

### Google Colab

1. ارفع الدفتر أو افتحه من Drive.
2. شغّل **خلية التثبيت** في أعلى الدفتر أولاً.
3. ثم شغّل الخلايا بالترتيب.

## هيكل المشروع

| المجلد | المحتوى |
|--------|---------|
| `lessons/` | دروس مع المعلّم |
| `homework/` | واجب مستقل لعبد الله |
| `solutions/` | حلول للوالد/المعلّم فقط |
| `docs/` | ملفات المنهج الأصلية + التصميم والخطط |
| `scripts/` | أدوات مساعدة (مثل تنسيق العربية) |

ملفات البداية التي بني عليها المنهج:
- `docs/gemini-code-1786525502084.md`
- `docs/plus.md`

## فهرس الدروس (18)

| # | الدرس |
|---|--------|
| 01 | Higher-Order Functions + Lambda + `map` (+ مقدمة Stateful) |
| 02 | `filter` + `zip` |
| 03 | `reduce` + `any` / `all` |
| 04 | Pure vs Stateful + Composition & Pipelines |
| 05 | Generators (`yield`) |
| 06 | Recursion + شجرة ملفات |
| 07 | Stack (LIFO) |
| 08 | Queue (FIFO) |
| 09 | Linear Search |
| 10 | Bubble Sort |
| 11 | Selection Sort |
| 12 | Binary Search |
| 13 | Big O + Profiling |
| 14 | Hash Maps |
| 15 | Singly Linked List |
| 16 | Doubly Linked List |
| 17 | Binary Tree + Expression Tree |
| 18 | Binary Search Tree (BST) |

Manim اختياري للدروس 10–12 و 15–18؛ كل درس من هذه فيه بديل matplotlib/NetworkX إن لم يُثبَّت Manim.

## الحالة

الدروس **01–18** جاهزة مع `homework/` و `solutions/` لكل رقم. شغّل خلية التثبيت أولاً في كل دفتر.

## اللغة

الشرح بالعربية. الكلمات المفتاحية وأسماء الدوال بالإنجليزية مع ترجمة بين قوسين، مثل: `map` (التحويل).

كل دفتر يبدأ بخلية **تنسيق عربية (RTL)** تعزل الإنجليزية داخل النص. للدفاتر الجديدة:

```bash
.venv/bin/python scripts/apply_rtl_formatting.py
```
