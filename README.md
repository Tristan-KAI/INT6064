# INT6064 Group 20 — Sustainable Fishing of a Fish Pond

A two-lesson teaching module (S4–S5) on sustainable harvesting, built around the discrete logistic map:

```
P(t+1) = r · P(t) · (1 − P(t))
```

The pond is reduced to one number `P` — the fraction of carrying capacity in use. Students change the
growth rate `r` and the harvest `H`, watch the population settle, and work out the largest harvest that
still leaves a living pond.

**Live web demo:** <https://int6064final.vercel.app/>

## Contents

```
scratch/    the Scratch 3 project
web/        offline browser version of the same model
python/     the model in Python
notebook/   the notebook students fill in
docs/       teacher notes, slides, AI record, descriptive paragraph
```

| Folder | File | What it is |
|---|---|---|
| `scratch/` | `logistic-map.sb3` | Scratch 3 project — three screens: the pond, the running model, the result |
| `web/` | `index.html` | Offline browser version (open the file, no internet needed) |
| `python/` | `logistic_map.py` | The model in Python, in four steps (growth → carrying capacity → harvest) |
| `notebook/` | `teaching-notebook.ipynb` | The notebook students fill in (one blank line: the update rule) |
| `docs/` | `teacher-notes.docx` | Two-lesson plan, minute by minute, with expected answers |
| `docs/` | `slides.pdf` / `slides.pptx` | 16-slide presentation (view / edit) |
| `docs/` | `artifact-paragraph.docx` | The descriptive paragraph for submission |
| `docs/` | `ai-use-record.docx` | Written record of how generative AI was used |

## How to run the Scratch project

1. Open <https://scratch.mit.edu/projects/editor/> (no login needed)
2. **File → Load from your computer →** `scratch/logistic-map.sb3`
3. Click the green flag, then **START**, then **RUN**

## What students should see

| Screen | What happens |
|---|---|
| 1 · Your pond | 100 fish in a 1000-fish pond — `P = 100/1000 = 0.1` |
| 2 · Pond simulator | Press RUN: the curve rises, overshoots, and settles at `P* = 0.643` |
| 3 · The ceiling | Raise `H` until the curve collapses; `H_max = (r−1)²/(4r) = 0.289` → **289 fish a year** |

## The answer

With `r = 2.8` and a capacity of 1000 fish, the pond settles at **64% (about 643 fish)**.
The largest harvest that keeps it alive is `(r−1)²/(4r) = 0.289`, i.e. **289 fish a year** —
and at that harvest the pond is held at only about a third full, not 64%.

## Computational thinking

- **Decomposition** — the rule splits into growth `rP` and crowding `(1−P)`
- **Abstraction** — a whole pond becomes one number `P`
- **Algorithms** — one update rule becomes a loop
- **Pattern recognition** — the same equation in three representations: by hand, blocks, code
- **Evaluation** — why 64% and not 100%; why the sustainable harvest is not the annual growth

---

INT6064 Coding and Computational Thinking · Group 20 · LI Zhuguang (11750868)
