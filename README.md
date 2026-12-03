# INT6064 Group 20 — Sustainable Fishing of a Fish Pond

A two-lesson teaching module (S4–S5) on sustainable harvesting, built around the discrete logistic map:

```
P(t+1) = r · P(t) · (1 − P(t))
```

The pond is reduced to one number `P` — the fraction of carrying capacity in use. Students change the
growth rate `r` and the harvest `H`, watch the population settle, and work out the largest harvest that
still leaves a living pond. The answer for `r = 2.8` and a pond of 1000 fish is **289 fish per year**,
and the pond settles at **64%** full rather than 100%.

## What is in each folder

This repository mirrors the three Moodle submission windows.

| Folder | Moodle window | Contents |
|---|---|---|
| `01-group-submission-ct-stem-30/` | Group Coding / CT / STEM (30%) | the 4-item submission document, the slides (`.pptx` and `.pdf`) |
| `02-group-written-report-10/` | Group Written Report (10%) | the 1,500–2,000 word report (A4, 12 pt) |
| `03-individual-module-50/` | Individual Teaching Module (50%) | reflective paper, teacher notes, `cooling-lab.sb3` |
| `90-source/` | the artefact itself | Scratch project, offline web version, notebook, teacher notes |

## The artefact

Four parts, used together:

1. **`90-source/scratch/logistic-map.sb3`** — three screens (pond → running model → result). Change `r` and `H`, press RUN, watch the curve settle against the carrying-capacity line.
2. **`90-source/web/index.html`** — the same model as one offline HTML file, no server, no libraries.
3. **`90-source/notebook/teaching-notebook.ipynb`** — the same rule in code; the fill-in-the-blank version students complete in lesson 2.
4. **`90-source/teacher-notes.docx`** — two 40-minute lessons, minute by minute, with teacher questions and expected answers.

### Opening the Scratch project

1. Go to <https://scratch.mit.edu/projects/editor/> (no login needed).
2. `File → Load from your computer` → choose `logistic-map.sb3`.
3. Click the green flag, then **START** → **RUN**.

Buttons: `r` / `H` adjust growth and harvest, `RESET` re-runs, `MENU` goes back.

## The computational thinking

| Concept | Where it shows up |
|---|---|
| Decomposition | the rule splits into growth `r·P` and crowding `1 − P` |
| Abstraction | a whole pond becomes one number `P`; fish size, sex, location are dropped |
| Algorithms | one update rule becomes a loop, run generation by generation |
| Pattern recognition | the same equation appears unplugged, in blocks, and in code |
| Evaluation | why the ceiling is 289 and why the pond stops at 64%, not 100% |

## References

Verhulst (1838) · May (1976) · Wing (2006) · Brennan & Resnick (2012) · Grover & Pea (2013) · Weintrop et al. (2016)

## Open it without installing anything

| What | Link |
|---|---|
| The interactive web demo (6 steps, drag r and H) | https://tristan-kai.github.io/INT6064/90-source/web/index.html |
| The teaching notebook, rendered with its real outputs | https://tristan-kai.github.io/INT6064/90-source/notebook/teaching-notebook.html |
| **Run** the teaching notebook (one click, opens in Colab) | https://colab.research.google.com/github/Tristan-KAI/INT6064/blob/main/90-source/notebook/teaching-notebook.ipynb |
| The Scratch project | download `90-source/scratch/logistic-map.sb3` and open it in Scratch |

GitHub shows the *source* of an `.html` file, not the rendered page — use the two links above.
