# LearnEasy — Content Status

Status values: **not started** → **drafted** → **checked** → **published**

**24 December update:** the new English class notes were added to the business-letter topic (three-paragraph body, correct date and enclosures) and a new checked practical page, `Practical 1: Autobiography`, was created. Hindi and Gujarati drafts were regenerated for both. Source rules were recorded: W3Schools for Web Technology content, Bhargava for Basic Electronics theory and V.K. Mehta for its numericals. The owner approved all six website suggestions, so practice tests, results and insights, badges, certificates, printable remarks and an exam-paper scaffold were added. The 7 temporary demo pages remain hidden. All real translated files are still `ai-draft`. Content checker, typecheck and the three-locale build pass.

**25 December update:** Web Technology Unit 3 (HTML) is now live in all three languages. The Gujarati
translation was generated and the Hindi translation was regenerated after hardening
`scripts/generate-translations.py`: multi-line components such as `<LiveCode>` are copied verbatim,
table rows are translated cell by cell, the Sources citations are copied verbatim, and headings and the
title use one translation request each. The earlier machine drafts had translated component tags, props
and the code inside the LiveCode boxes, which would have broken the Gujarati page build. Content checker
(122 files, 96 live topics), typecheck and the three-locale build pass. Deployed to Cloudflare as version
`7acb8024-fef4-4504-b041-95e3c54107d1`; the English, Hindi and Gujarati topic URLs returned 200.

**25 December update (second):** the Mathematics-II matrices topic was extended with the owner's 24 December
lecture-notes update — strictly additive, nothing existing was replaced. Added: Step-by-step section 6
(augmented matrices, AX=B, consistent vs inconsistent, Gauss elimination and Gauss-Jordan), Examples 11-14
(the printed ex 05, ex. 2, homework and system 0.8, each solved step by step and re-verified), a second
See-it diagram, extra common-mistake and exam-alert blocks, recap lines, practice questions 5-7 and a source
line. The translation generator was improved again (it translates the word "Example", translates old-style
step-label descriptions and keeps the markers intact); Hindi and Gujarati drafts were regenerated for both
this topic and the Web Technology HTML topic. Content checker (122 files, 96 live topics), typecheck and the
three-locale build pass. Deployed as version `8f2f0791-2301-43d5-ab83-3056ad98dca0`; the English, Hindi and
Gujarati URLs of both topics returned 200.

**Practice feature status:** the question bank starts with 40 questions across Mathematics-II, Basic Electronics, EGD, English and Seminar. It grows as more topics are checked. The exam-paper page only lists the papers named in `ref/Exam Papers.pdf`; the real paper PDFs are still needed.

- **not started**: no file yet.
- **drafted**: file exists, `status: draft` (not shown on the live site).
- **checked**: content checked against the Easy Check, `status: checked` (live on the site).
- **published**: live on the site, `status: published`.

This file lists syllabus units. Individual topic rows are added as topic files arrive.

Last updated: 2026-12-25 (Web Technology HTML topic live in English, Hindi and Gujarati)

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
| 1 | Matrices: definitions, types, row operations and solving linear systems | checked (extended 25 Dec with the 24 Dec lecture-notes update: augmented matrices, Gauss elimination, Gauss-Jordan, Examples 11-14; 26 Dec notes: Examples 15-16) |
| 1 | Matrices: operations, transpose, determinant and inverse — now in the separate **Mathematics-II Tutorials** subject | checked |
| 1 | Matrices: eigenvalues, eigenvectors, multiplicity, diagonalisable definition | checked (31 Dec notes: Examples 25-28) |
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

From 24 December, the owner's source rule is: **Bhargava for theory, V.K. Mehta for numericals**.
The single Bhargava PDF was replaced in `ref/B.E/` by a theory-only file and a separate V.K. Mehta
numericals file. Existing examples must be audited against that rule when the B.E topics are next
revised; no numerical wording was changed in this session.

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

Unit 3 (HTML) is a **checked** topic written from the W3Schools reference on 24 December 2026 —
`HTML: page structure, links, tables and forms`, with four worked examples and three editable
`<LiveCode>` boxes. Its Hindi and Gujarati `ai-draft` translations went live on 25 December. The other
seven units are **drafted** placeholders (hidden); each lists the syllabus subtopics for that unit.
Content rule for this subject: follow the 112SB syllabus for the topic list, use **W3Schools** as the
reference, keep explanations original and keep `<LiveCode>` in every topic.

| Unit | Topic | Status |
| --- | --- | --- |
| 1 | Web server and HTTP | drafted |
| 2 | Web design | drafted |
| 3 | HTML | checked |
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
| 6 | Language skills — business letter formats | checked (updated 24 Dec with class notes) |
| 6 | Language skills — other letter types, listening and speaking labs | drafted (placeholder) |
| Practical | E-P-1: Autobiography | checked |

The business-letter page now includes the class note's three-paragraph body plan, correct date
and `Enclosures:` line. The new Autobiography practical uses the E-P-1 blueprint from
`ref/english/new topic.txt`.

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
