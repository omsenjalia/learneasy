# LearnEasy — Content Status

Status values: **not started** → **drafted** → **checked** → **published**

**23 December update:** the 7 temporary demo pages are hidden (`draft: true`) and no longer build. All 60 real translated files are still `ai-draft`. A structural audit found and repaired Hindi step markers and maths order in 15 topics; 11 Gujarati files still have minor maths-order/step-marker differences to finish. All 30 real live topics have both language drafts. Content checker, typecheck and the three-locale build pass.

- **not started**: no file yet.
- **drafted**: file exists, `status: draft` (not shown on the live site).
- **checked**: content checked against the Easy Check, `status: checked` (live on the site).
- **published**: live on the site, `status: published`.

This file lists syllabus units. Individual topic rows are added as topic files arrive.

Last updated: 2026-12-22 (new maths tutorial topic, EGD figure library and practical pages, and machine-translated Hindi/Gujarati drafts)

---

## Temporary demo

| Item | Status | Notes |
| --- | --- | --- |
| Demo topic (English, Hindi, Gujarati) | published | Temporary test page. Not syllabus content. Remove before launch. |
| Component demo 1: Graph | published | Phase 2 component test page. Not syllabus content. |
| Component demo 2: Projections | published | Phase 2 component test page. Not syllabus content. |
| Component demo 3: Curve animation | published | Phase 2 component test page. Not syllabus content. |
| Component demo 4: Live code | published | Phase 2 component test page. Not syllabus content. |
| Component demo 5: Model 3D | published | Phase 2 component test page. Not syllabus content. |
| Component demo 6: Circuit | published | Phase 2 component test page. Not syllabus content. |

---

## Mathematics-II (105BS)

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Matrices: definitions, types and row operations | checked |
| 1 | Matrices: operations, transpose, determinant and inverse — now in the separate **Mathematics-II Tutorials** subject | checked |
| 1 | Matrices: rank, eigenvalues, diagonalisation, Cayley-Hamilton | drafted (placeholder) |
| 2 | Ordinary differential equations of higher order | drafted (placeholder) |
| 3 | Complex variable: differentiation | drafted (placeholder) |
| 4 | Complex variable: integration | drafted (placeholder) |

The first checked matrix topic covers **Lecture 1 only** (definitions, types,
symmetric/skew-symmetric, row operations, REF/RREF). The new topic covers the supplied Module 1
notes and Tutorial No. 0: matrix operations, transpose identities, symmetric/skew split,
orthogonality, determinants and the adjugate inverse. The five worked theory examples are
numbered Example 1–5; the Tutorial 0 questions keep the PDF's own labels Q1(a)–Q1(g), Q2 and
Q3. Every part is solved step by step. Rank, eigenvalues, diagonalisation and Cayley-Hamilton
still need notes.

**Lecture 1 examples complete:** the original Lecture 1 topic now contains all eight numericals
from `ref/maths/matrix/note-day1.txt` — the row-operations example and all seven Exercise 1
REF/RREF matrices (A–G) — each as its own numbered, step-by-step example. The Hindi and
Gujarati drafts for this topic were regenerated to match and are still `ai-draft`.

## Basic Electronics (113ES)

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Electronics and passive components | checked |
| 2 | Current and voltage sources, internal impedance and AC circuits | checked |
| 3 | P-N junction and diode types | checked |
| 4 | Rectifiers, filters and voltage regulation | checked |
| 5 | BJT: operation, configurations and biasing | checked |
| 6 | Operational amplifiers: blocks, pinout and circuits | checked |
| 7 | Modulation, radio receivers and modern links | checked |

Units 1–4 cover the midsemester portion from the Bhargava textbook and the 113ES syllabus.
Units 5–7 use Bhargava for BJT; op-amp and communication facts were checked against the
datasheets and formula references listed in each topic.

## Engineering Graphics and Design (102ES)

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Drawing tools, lettering and basic construction | checked |
| 2 | Conics, cycloids, involutes and spirals | checked |
| 3 | Projections of points, lines and planes | checked |
| 4 | First angle, third angle and sections | checked |
| 5 | 3D geometric modelling: from sketch to solid | checked |
| 6 | Assembly modelling and simple animation | checked |

### EGD Practicals

All thirteen practical pages are now **checked** and live. Each has an aim, short theory,
numbered steps with figures, one worked example, expected output, common mistakes and three
likely viva questions with answers. The lab manual was used for exercise order only; its text
and figures were not copied. Every figure is generated from explicit millimetre dimensions by
`scripts/generate-egd-figures.py` and the construction rules were checked against N.D. Bhatt.
All six theory units also carry multiple dimension-derived figures with alt text.

| Part | Item | Status |
| --- | --- | --- |
| Part A: Sketchbook | 1. Introduction: geometric constructions, dimensioning, projections | checked |
| Part A: Sketchbook | 2. Orthographic views | checked |
| Part A: Sketchbook | 3. Engineering curves | checked |
| Part A: Sketchbook | 4. Projections of points and lines | checked |
| Part A: Sketchbook | 5. Projections of planes | checked |
| Part A: Sketchbook | 6. Isometric views and projections | checked |
| Part B: Fusion 360 | 1. Sketch module | checked |
| Part B: Fusion 360 | 2. 2D sections with constraints | checked |
| Part B: Fusion 360 | 3. Extrude | checked |
| Part B: Fusion 360 | 4. Revolve | checked |
| Part B: Fusion 360 | 5. Holes, ribs, draft, shell | checked |
| Part B: Fusion 360 | 6. Pattern and mirror | checked |
| Part B: Fusion 360 | 7. Assembly modelling (bottom-up) | checked |

## Web Technology (112SB)

All eight units are **drafted** placeholders (hidden). No lecture material has arrived yet.
Each placeholder lists the syllabus subtopics for that unit.

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Web server and HTTP | drafted |
| 2 | Web design | drafted |
| 3 | HTML | drafted |
| 4 | HTML5 | drafted |
| 5 | Style sheets (CSS, Bootstrap) | drafted |
| 6 | JavaScript and DHTML | drafted |
| 7 | XML | drafted |
| 8 | HTML/CSS editors | drafted |

## English for Technical Communication (101HS)

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Vocabulary building | drafted (placeholder) |
| 2 | Basic writing skills | drafted (placeholder) |
| 3 | Identifying common errors | drafted (placeholder) |
| 4 | Nature and style of sensible writing | drafted (placeholder) |
| 5 | Writing practices | drafted (placeholder) |
| 6 | Language skills — business letter formats | checked |
| 6 | Language skills — other letter types, listening and speaking labs | drafted (placeholder) |

## Seminar (116ES)

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | How to run your seminar (topic, weekly report, presentation, submission) | checked |

---

## Translations (Hindi and Gujarati)

Machine-drafted translations are generated for **every checked English topic** with
`python scripts/generate-translations.py`. Each translated file carries
`translation_status: ai-draft`, so students see the "AI-translated, not yet proofread" label.
Formulae, code, Mermaid diagrams, MDX components and image paths are left untouched; prose,
headings, captions and image alt text are translated. A teacher must proofread and change the
status to `checked` before a page is considered final.

| Language | Live topic translations | State |
| --- | --- | --- |
| Hindi | All checked topics (plus the temporary demo) | ai-draft |
| Gujarati | All checked topics (plus the temporary demo) | ai-draft |
