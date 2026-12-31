# LearnEasy — Handoff Notes

## 31 December eigenvalue notes (merged to main at the owner's request)

- Added Examples 25-28 and pages for finding eigenvalues, multiplicity and diagonalisable matrices. English only.
- AI-written: the multiplicity and diagonalisation "Try it" questions, the homework answer, and the multiplicity counts for Examples 26 and 28. Videos were picked from search results, not watched.
- To confirm: the homework is read as "eigenvalues and eigenvectors of A and A^3". A^2027 is left for the next class.

## Tutorials 0-3 (31 December 2026, pushed to main at the owner's request)

- Pages renamed Tutorial 0-3, with solutions (AI-written), videos (from search results, not watched) and original PDF links. Tutorials 1-3 are English only.
- To confirm with the teacher: the sheets print det(A - I) = 0 without lambda (Tutorial 1 Q10(d), Tutorial 2 Q10(a)).

## 31 December class notes (merged to main at the owner's request)

- Added maths Examples 23-24 (values of a, and of lambda and mu) and an eigenvalue/eigenvector definition page. English only. The definition page's "Try it" question is AI-written; its video was picked from search results, not watched.

## 29 December class notes

- Added BE load voltage and max power pages, maths inverse/rank pages (Examples 17-22), English synonyms and antonyms. English only; hi/gu not generated. Videos added to the new pages (picked from search results, not watched).
- EGD: orthographic projection already covered in Unit 4; unchanged.
- To confirm: Example 21 last entry (7 or -7); Example 22 row 5 third entry (18 or 17).

## Deployment is automatic (owner confirmed, 26 December 2026)

- A push to `main` deploys the site. Older notes below about manual `npm run deploy` are out of date.

## 26 December class notes and exam papers (merged to main at the owner's request)

- Examples 15 and 16 (Gauss-Jordan with free variables) added to the Gauss elimination page (English only).
- `/exam-practice` now links all 14 papers in `static/papers/`. Older sittings show "Not added yet".

## "Topics live" label removed (26 December 2026, branch `remove-topics-live`)

- Home subject cards no longer show it; "Coming soon" stays for empty subjects.

## PYQ Previous/Next buttons (26 December 2026, merged to main at the owner's request)

- `scripts/make_pyq.py` adds them to each chapter page, within one subject only.

## EGD solution drawings (26 December 2026, merged to main at the owner's request)

- `scripts/pyq_data/egd_drawings.py` draws 8 curve answers (needs matplotlib). Subjects with 2 papers show a "rough guide" note.
- Still no drawings: projections, orthographic and isometric questions.

## PYQ check (26 December 2026, merged to main at the owner's request)

- Image fixes applied; all 247 question parts from the 14 papers are on the PYQ pages.
- Owner said old-code papers can be ignored.
- Next: owner to proofread solutions.

## PYQ audit and image fixes (26 December 2026, pushed to main at the owner's request)

- Checked all 14 papers against the pages: 247 question parts, none missing.
- Fixed wrong, blank and clipped question images (worst: Web Technology and EGD). Boxes live in `scripts/`.
- Not built: dependencies could not be installed; Markdown pages are unchanged. No 360px check.
- Older codes (e.g. HS101, BS105, ES101) are listed in `ref/exam-papers/index/` (2018-2024). Subjects unconfirmed; papers not downloaded (site blocked here).

## PYQ for all five theory subjects (26 December 2026, pushed to main at the owner's request)

- `scripts/make_pyq.py` plus `scripts/pyq_data/` cover all 14 papers. Solutions are AI-written; the owner should proofread.
- Next: fix bad image crops (mainly Web Technology and EGD), check at 360px.

## PYQ chapter pages (26 December 2026)

- `scripts/make_pyq.py` generates `src/pages/pyq/` and `static/pyq/` (needs pypdf, Pillow, sympy, matplotlib, poppler). Edit the script, not the pages.
- Maths-II: question crops and scores for all chapters; solutions for chapters 1 and 2 only.
- Next: solutions for chapters 3 and 4, then BE, EGD, Web Technology, English.

## PYQ page at /pyq (26 December 2026, pushed to main at the owner's request)

- Maths-II questions grouped by chapter and topic from Summer 2025 and 2026 scans. Other subjects only link the PDFs in `static/papers/`.
- Next: transcribe BE, EGD, Web Technology, English; find older-code papers. `/tests` left the menu but the page remains for certificates.

## EGD Practicals subject (26 December 2026, pushed to main at the owner's request)

- 13 practicals moved to their own subject, one chapter each, with lab manual questions and page images added (credit: Prof. P. B. Machhi).
- Practical URLs changed. Owner to check the professor is happy for figures to be public. Worked solutions are not written for every question.

## BE videos (26 December 2026, pushed to main at the owner's request)

- Videos on 7 of 8 BE subtopic pages; none yet for series/parallel sources. Nobody has watched them.
- Next: English and Seminar. hi/gu subtopic drafts still needed.

## EGD videos (26 December 2026, pushed to main at the owner's request)

- Videos added to all 16 EGD subtopic pages. IDs came from search results; nobody has watched them yet.
- Next: BE videos, then English and Seminar. hi/gu subtopic drafts still needed.

## Web Technology in Maths-II format (25 December 2026, pushed to main at the owner's request)

- HTML unit split into 4 subtopic pages (English); the full chapter stays below them, so hi/gu still have it.
- Videos added to the subtopic pages. IDs came from search results; nobody has watched them yet.
- No video yet: 2-2 browser/bandwidth, 2-4 sitemap, 4-1 HTML5 features, 4-3 audio/video, 8-1 editors.
- Still needed: hi/gu drafts for subtopic pages. Next subject: EGD (videos), then BE, English, Seminar.

## Formula sheets and BE quiz (25 December 2026, pushed to main at the owner's request)

- New `/formulas` page (data in `src/data/formulas.ts`), linked from Revision sheets. 8 new BE quiz questions; Maths matrices sheet.
- Still needed: more subjects' sheets, BE videos and hi/gu pages; check BE pages against sir's original notes.

## Basic Electronics class notes (25 December 2026, pushed to main at the owner's request)

- Sir's notes for Units 1 and 2 added as 8 subtopic pages (English). Full chapter pages kept below them.
- Owner to confirm with sir: meaning of the I/P and O/P table; (Example 2.3 confirmed as 1.5 mA).
- Still needed: videos and hi/gu drafts for these pages.

## EGD in Maths-II format (25 December 2026, pushed to main at the owner's request)

- Six EGD chapters split into 16 subtopic pages (English). Lesson text moved by script, not rewritten.
- Figure bug fixed (circles and points were invisible; edges cropped); four figures redrawn.
- Still needed: videos, hi/gu drafts for the new pages, photos. Old hi/gu chapter files are unused but kept.
- Basic Electronics is waiting for sir's notes.

Read this file first. It tells you exactly where the work stands so any agent can continue.

## Web Technology Unit 1 written (25 December 2026)

- Placeholder replaced by 3 subtopic pages, English only, from the syllabus and standard HTTP knowledge (no class notes). Owner to proofread.
- Still needed: videos for these pages, hi/gu drafts, splitting long Unit 3 (Units 1, 2 and 4-8 written; Unit 2 written as 4 subtopic pages, same day, English only). BE notes were not received.

## Maths formatting and videos (25 December 2026, pushed to main at the owner's request)

- Smaller page and section titles (site-wide), accent bar on example headings, narrower video box.
- One video on each of the 10 Matrices subtopics; two on the Matrices tutorial (en/hi/gu).
- Video IDs came from search results; nobody has watched them yet. The owner should tap through them.
- Next, in order: Basic Electronics (owner to share sir's notes), Web Technology, EGD.

## Subject card link fix (25 December 2026)

- Mathematics-II and its Tutorials share code 105BS, so the home card opened a tutorial and the roadmap
  mixed their pages. Both pages now match topics by folder name (subject slug).

## Matrices restructure (25 December 2026, branch `restructure`)

- Matrices is now 4 topics and 10 subtopic pages, with blue LearnEasy boxes. See `AGENTS.md`.
- Examples 1-14 moved unchanged. KaTeX pinned to match the renderer.
- Old hi/gu Matrices chapter pages removed; those languages need regenerating for the new pages.
- Not deployed.
- Blue LearnEasy boxes added to 31 finished lessons in the other subjects (English only). Full plain-words rewrite of those lessons is still to do.

## Latest update — 25 December 2026 (second session — Mathematics-II matrices topic extended, deployed)

- The owner updated `ref/maths/matrix/note-day1.txt` with new Lecture 1 pages (ex 05 RREF conversion,
  ex. 2 REF conversion, the homework RREF with printed solution, the linear-system theory pages and
  worked system 0.8) and said to add it to the existing content with nothing replaced. The file now
  holds only these new pages; the earlier definition/types/Exercise-1 pages remain in git history and
  are fully covered by the live topic already.
- `docs/mathematics-ii/01-matrices/01-matrices-and-row-operations.mdx` was extended strictly additively
  (269 insertions; the only changed line is the `last_checked` metadata): new Step-by-step section 6
  (augmented matrix $[A:B]$, $AX=B$, consistent vs inconsistent, Gauss elimination vs Gauss-Jordan),
  Examples 11-14 with full step-by-step working (all arithmetic re-verified against the notes), a second
  See-it Mermaid diagram, one extra common-mistake and one extra exam-alert block, recap bullets,
  practice questions 5-7, a source line. Examples 1-10 and every existing section are untouched.
- The build caught two KaTeX problems in the new formulas that the content checker's regex misses:
  a closing `$$` on the same line as a matrix, and a row separator `\\` at the end of a line inside a
  multi-line display (the math parser splits the formula there). Both fixed; see the updated gotcha below.
- `scripts/generate-translations.py` improved again: the word "Example" in headings is now translated
  (site-wide convention), old-style step labels keep their marker while the description inside the bold
  label translates, and the opening marker protection was folded into `protected()`. Hindi and Gujarati
  drafts were regenerated for the maths topic and refreshed for the Web Technology HTML topic (content
  unchanged there, convention fix only).
- Both topics' translations passed structural audits (formulas verbatim including the fixed displays,
  examples numbered 1-14 with translated heading word, step labels well-formed, tables intact). Known
  ai-draft prose artifacts for the teacher's proofreading pass: three lines across the four files have a
  misplaced closing `**` in translated prose (cosmetic bold-scrambling from the batch translator).
- `npm run check:content` (122 files, 96 live topics), `npm run typecheck` and the three-locale build
  pass. Deployed as version `8f2f0791-2301-43d5-ab83-3056ad98dca0`. Live checks returned 200 with the
  new content for the maths topic in en/hi/gu and the refreshed HTML topic in en/hi/gu.
- **Still pending (unchanged):** Web Technology practice questions (owner decision); the other seven
  Web Technology units; teacher proofreading of all ai-draft translations; the owner's phone check;
  Cloudflare automatic deploys on push.

## Latest update — 25 December 2026 (Web Technology HTML translations finished, deployed)

- The interrupted Gujarati translation of the Web Technology HTML topic is done, and the topic is now
  **live in all three languages** and deployed.
- The first Gujarati run exposed a real bug in `scripts/generate-translations.py`: the batched Google
  translation endpoint had translated multi-line `<LiveCode>` component blocks (tag name, the
  `css`/`js`/`height` props and the code inside them), contaminated headings with neighbouring
  sentences, dropped a table row and truncated source URLs. The committed Hindi draft had the same
  problems in milder form (broken props, the `### 6.` heading buried mid-sentence, an empty Example 3
  title). An audit of every other hi/gu file found their components intact; only this topic used
  camelCase component names and short prop names that the service translated.
- The generator is now hardened: multi-line MDX components are stashed and copied verbatim; table rows
  are translated cell by cell so the pipe structure cannot break; the Sources citation bullets are
  copied verbatim; the title and every heading use a dedicated single translation request; batches are
  smaller; empty batch results are retried. Both Hindi and Gujarati drafts were regenerated with the
  fixed script.
- Both translated files passed a 53-point structural audit against the English source (component blocks
  byte-identical, heading numbering intact, tables well-formed, code fences and Mermaid verbatim,
  citations exact, all source URLs present). They remain `translation_status: ai-draft` for the owner
  to proofread.
- `npm run check:content` (122 files, 96 live topics), `npm run typecheck` and the full three-locale
  `npm run build` pass. Deployed to Cloudflare as version `7acb8024-fef4-4504-b041-95e3c54107d1`.
  Live checks: `/docs/web-technology/html/topic/`, `/hi/docs/web-technology/html/topic/` and
  `/gu/docs/web-technology/html/topic/` all returned HTTP 200 with correctly translated headings.
- Committed and pushed: generator hardening plus the regenerated Hindi and Gujarati drafts, then the
  tracker updates.
- **Still pending (unchanged):** no Web Technology questions in the practice bank yet (owner decision);
  the other seven Web Technology units are still drafted placeholders; every translated page still needs
  the owner's proofreading; the owner's phone check of the live site; Cloudflare automatic deploys on
  push.

## Latest update — 24 December 2026 (Web Technology HTML, session interrupted)

- The owner said “go” for the next phase: write Web Technology Unit 3 from W3Schools, starting
  with HTML.
- The placeholder at `docs/web-technology/03-html/01-topic.mdx` was replaced with a **checked**
  topic, `HTML: page structure, links, tables and forms`. It follows the 112SB Unit 3 syllabus and
  uses W3Schools as the reference. Explanations are original, not copied.
- The topic covers document structure, tags/elements/attributes, headings, formatting, comments,
  colour through CSS, links, lists, images, tables, forms, head/meta tags, character entities,
  XHTML, iframes/old framesets, browser flow and site folder structure. It has four worked
  examples, three editable `<LiveCode>` boxes, a do/don't table, exam alert, recap and five practice
  questions. Sources list the W3Schools pages used.
- `npm run check:content`, `npm run typecheck` and the full three-locale `npm run build` passed
  after the English topic was written (94 live topics).
- A Hindi `ai-draft` translation was generated at
  `i18n/hi/docusaurus-plugin-content-docs/current/web-technology/03-html/01-topic.mdx`.
- **Gujarati translation — RESOLVED 25 December:** generated, and the Hindi draft regenerated too,
  after the translation script was hardened; see the latest update above.
- **Deploy — RESOLVED 25 December:** deployed as version `7acb8024-fef4-4504-b041-95e3c54107d1`.
  No Web Technology questions were added to the practice question bank yet (owner decision pending).
- This work is being committed and pushed at the owner's request. Do not continue building in this
  session; the owner left.

## Latest update — 24 December 2026

**New material found in `ref/`**
- `ref/english/new topic.txt` — class notes for the business-letter body (correct date,
  three-paragraph plan, phone/email placement, enclosures) and **E-P-1 Autobiography**
  (definition and four-paragraph blueprint).
- `ref/B.E/N.N. Bhargava- Basic Electronics and linear circuits - For Theory.pdf` replaced the old
  single Bhargava PDF.
- `ref/B.E/Electronics-VK-Mehta - For Numericals.pdf` added. It is a large scanned book with no
  text layer, so extracting examples needs OCR; no numerical was changed in this session.
- `ref/Exam Papers.pdf` is only an **index** of BVM exam papers from 2015-16 to 2025-26. It does
  **not** contain the question papers themselves. Ask the owner for the actual paper PDFs before
  building paper-based practice.

**Source rules given by the owner (recorded in `prompt.md` and `CONTENT_STATUS.md`)**
- Web Technology: follow the 112SB syllabus for the topics and use **W3Schools** as the content
  reference. Write original explanations; do not copy W3Schools word for word. Every topic keeps
  `<LiveCode>`. No Web Technology placeholder was rewritten yet — wait for the owner's go-ahead.
- Basic Electronics: **Bhargava for theory, V.K. Mehta for numericals**. Existing examples must be
  audited against V.K. Mehta when B.E is revised; no example wording was changed in this session.

**Work completed this session**
- Business-letter topic updated with the class notes: full date example, the three-paragraph body
  table, an `Enclosures:` subsection, a fourth worked example and extra practice/recap lines.
- New checked practical page: `Practical 1: Autobiography`, built from the E-P-1 blueprint with
  aim, four steps, worked examples, do/don't table, viva alert and answers. No real personal data
  was invented; placeholders such as `[Your Name]` are used.
- Hindi and Gujarati `ai-draft` versions regenerated for both changed English pages.
- Five `_category_.json` files got unique sidebar `key` values. The English practical made two
  categories both labelled "Practicals"; without unique keys the hi/gu build failed. This is fixed.
- Trackers updated. `npm run check:content`, `npm run typecheck` and the full three-locale
  `npm run build` pass. All four new/changed URLs returned HTTP 200 on a local preview at
  `http://localhost:3003/` and on the live site after deploy. Deployed to Cloudflare as version
  `83d3f214-a5b1-49ee-a5cf-0fc9675a09e3`.

**Website suggestions — owner said “all”**
All six were added to `prompt.md` as approved Phases 5–7 and built in this session:
- `/tests`: subject and unit selection, ten-question tests, answer review flow, score, summary,
  weak-topic insights with revision links, badge status and certificate link.
- `/certificates`: practice-only subject certificates, proficiency badges and a printable test
  remark sheet. Student name stays in localStorage; no data is sent anywhere.
- `/exam-practice`: the 22 papers named in `ref/Exam Papers.pdf`, each marked “PDF coming soon”.
  No paper content was invented.
- Question bank: 40 pre-generated questions in `src/data/questions/` across 105BS, 113ES,
  102ES, 101HS and 116ES. No live AI call and no backend.
- The previously untracked `src/lib/progress.ts` is now used and tracked.
- Navbar links and English/Hindi/Gujarati UI strings added for all three new pages.
- `npm run check:content`, `npm run typecheck` and the three-locale `npm run build` pass. The new
  English, Hindi and Gujarati URLs returned 200 on the local preview and on the live site after
  deploy. A screenshot tool was not available in this session, so no visual phone screenshot was
  captured. Deployed as version `7d3d9fd2-6390-4aaf-b8ba-fd375acc7e58`.

**Next decisions needed from the owner**
1. Should the eight Web Technology placeholders now be written from W3Schools, and should the
   Basic Electronics examples now be reworked from V.K. Mehta?
2. Actual end-semester paper PDFs are needed for paper-based practice; the supplied PDF is only a
   list of exam names.
3. More questions should be added as new checked topics arrive, especially Web Technology and
   the remaining Maths units.

## Latest update — 23 December 2026

- **Final quick pass (same day).** The seven temporary demo pages are now `draft: true`, so
  they are gone from the built site and from the roadmap. `scripts/generate-translations.py`
  now protects Q labels and step markers, and the Hindi drafts of 15 topics were regenerated to
  fix scrambled step markers and maths order. The Gujarati regeneration was cut short by time:
  **11 Gujarati files still have minor maths-order or step-marker differences** (run the audit
  and regenerate those files when there is time). All translations remain `ai-draft`. Content
  checker, typecheck and the three-locale build pass.
- **Lecture 1 example gap closed.** The checked topic
  `docs/mathematics-ii/01-matrices/01-matrices-and-row-operations.mdx` now has ten numbered,
  step-by-step examples. Examples 4–10 are the seven Exercise 1 matrices A–G from
  `ref/maths/matrix/note-day1.txt`, each classified against the REF and RREF rules with the
  full working. No existing English maths wording was changed. The locked Maths checker, the
  typecheck and the three-locale build pass. Hindi and Gujarati drafts for this one topic were
  regenerated with `scripts/generate-translations.py` and remain `ai-draft`. `CONTENT_STATUS.md`
  was updated. Deployed to Cloudflare as version
  `7342554e-cda6-400e-ac8e-1807d2e2d7e2`; the English, Hindi and Gujarati topic URLs all
  returned 200. Mobile-width DOM check at 390 px found no page-level horizontal scroll in any
  of the three languages. Pending: owner proofreading of all translated pages, the owner's
  phone check, and Cloudflare automatic deploys.
- **Tutorial numbering changed to match the PDF exactly.** In
  `docs/mathematics-ii-tutorials/01-matrices-tutorial/01-matrix-operations-determinants-and-inverse.mdx`
  the five theory examples stay as Example 1–5, and the nine Tutorial 0 questions now use the
  printed labels `Q1(a)`–`Q1(g)`, `Q2`, `Q3` instead of Example 6–14. Hindi and Gujarati drafts
  were updated the same way without retranslating the rest of those files. The content checker
  now also enforces Q-number and Q-part order (tested by deliberately breaking Q1(b) to Q1(c),
  which failed the build). `scripts/generate-translations.py` now protects Q labels from being
  translated. Checker, typecheck and three-locale build pass. Deployed as version
  `8646b067-6a2a-4465-a936-87102fda7439`; the English, Hindi and Gujarati tutorial URLs all
  returned 200.

## Latest update — 22 December 2026 (second session)

- **Maths:** `ref/maths/tutorial/Basic of Module 1 & Tutorial 0.pdf` was converted into a topic
  under its **own subject**, `docs/mathematics-ii-tutorials/01-matrices-tutorial/`
  (`subjects.ts` entry slug `mathematics-ii-tutorials`). All 14 worked examples from that PDF
  are solved step by step, including every part of Tutorial 0. The numbering of the Tutorial 0
  questions was changed on 23 December — see above. The locked Maths checker passes.
- **EGD:** added `scripts/generate-egd-figures.py`. It now generates 32 SVG figures from
  explicit millimetre dimensions into `static/img/engineering-graphics-and-design/`. All six
  theory units embed several figures with alt text and captions. The thirteen practical pages
  were replaced with complete checked pages by `scripts/write-egd-practicals.py` (aim, theory,
  steps with figures, worked example, output, mistakes, three viva answers each).
- **Translations:** the owner approved translating all live topics. `scripts/generate-translations.py`
  produces Hindi and Gujarati drafts for all checked English pages. Formulae, code, Mermaid,
  components and image paths are protected from translation. Every translated file is marked
  `translation_status: ai-draft` and needs proofreading before it becomes `checked`.
- Mobile-first check: Playwright at 360 px confirmed no page-level horizontal scroll on the new
  maths topic, EGD curves and an EGD practical. `.katex-display` and `.markdown table` already
  scroll inside their own boxes, so long formulae never widen the page. Keep new maths this way.
- **Placeholders:** the owner approved placeholders where no material exists. Hidden draft pages
  were added for remaining Unit 1 matrix topics, Maths Units 2–4, English Units 1–5 and the
  remaining language-skills topics. Web Technology already had eight draft placeholders. They
  show as "coming soon" on the roadmap. Replace them when real notes arrive; do not invent
  content.
- The temporary demo topic and six component demos are still present; remove them only on the
  owner's instruction. Cloudflare automatic deploys and the owner's phone check are still open.
- **Known gap for next session — Lecture 1 topic 1:** RESOLVED on 23 December 2026 (see the
  latest update above). This note is kept only as history; do not act on it again.
- **Session close:** `npm run check:content`, `npm run typecheck` and the full three-locale
  `npm run build` all pass (117 files, 99 live topic versions). Committed as `7f2c519` and pushed
  to `main`. Deployed to Cloudflare as version `b3a0b634`; new English, Hindi and Gujarati URLs
  returned 200. A local preview was left running at `http://localhost:3002/` for the owner.
  Translation proofreading is still pending; all translated pages are `ai-draft`.


**Repo:** https://github.com/omsenjalia/learneasy (private)
**Local path:** `C:\Users\Om Senjalia\Desktop\learneasy`
**Branch:** `main` — working copy clean, all work pushed
**Live site:** https://learneasy.omsenjalia.workers.dev
**Owner is not a programmer.** Plain English, no code dumps unless asked.
**Shell used here:** Git Bash (POSIX paths like `/c/Users/...`). PowerShell is available but was
not used for this work.

**Latest work:** Mathematics-II matrices topic extended with the 24 December lecture-notes update
(augmented matrices, Gauss elimination and Gauss-Jordan, Examples 11-14) — strictly additive, nothing
replaced. Deployed as version `8f2f0791-2301-43d5-ab83-3056ad98dca0`. Earlier the same day: Web
Technology Unit 3 (HTML) went live in all three languages after the translation generator was hardened.

---

## Status snapshot — 22 December 2026 (read first tomorrow)

**Done today**
- Basic Electronics Units 5–7 (BJT, op-amps, electronic communication) drafted, checked,
  committed (`682b7c8`) and deployed. All 113ES units now have a checked topic.
- Locked the owner's Maths rule into `scripts/check-content.mjs`: every 105BS numerical must be
  its own numbered `### Example N — ...` heading, in order, with full step-by-step working.
  A broken test file proved the build fails on a missing example, a numbering gap and a
  summary-only solution. The test file was deleted.
- Content checker (46 files, 25 live including demos), typecheck, three-locale build and
  mobile-width browser checks all passed. New live URLs returned 200 after propagation.
- `CONTENT_STATUS.md`, `README.md` and this handoff were updated. Working copy clean.

**Left for tomorrow (in this order unless the owner says otherwise)**
1. Maths: rest of Unit 1 (rank, inverse, determinants, eigenvalues, orthogonal matrices,
   diagonalisation, Cayley-Hamilton), then Units 2–4. Needs the owner's notes; do not guess.
   Apply the locked example rule to every numerical.
2. English Units 1–5.
3. Web Technology: write the eight drafted placeholder units when lectures arrive; use
   `<LiveCode>` in each topic.
4. EGD practicals: generate exact SVG step figures by script from real dimensions, check them
   against N.D. Bhatt, then write original explanations and viva answers.
5. Hindi/Gujarati translations for all new English topics (wait for the owner's go-ahead).
6. Remove the temporary demo topic and six component demo pages only when the owner says so.
7. Still open: Cloudflare automatic deploys on push (dashboard Workers Builds) and the owner's
   phone test of the live site.

**Live site:** https://learneasy.omsenjalia.workers.dev — manual deploy is `npm run build`
then `npm run deploy`. Do not touch Cloudflare settings unless asked.

---

## Ground rules (from prompt.md — do not re-litigate)

- Audience: one class. BVM Engineering College, B.Tech IT, Sem 2, Div 10.
- Static site, no accounts, no backend, no tracking, no database.
- Mobile first: design at 360 px, then scale up.
- **Agent builds and maintains the site. Agent does NOT write or rewrite learning content.**
  Finished topic files arrive from the owner.
- Never add features not in prompt.md.
- Never commit secrets, tokens, or personal data.
- Do not add a license until the owner decides.
- Work phase by phase. Stop and report after each phase. Wait for "go" before the next phase.
- **Maths rule (locked by the owner, 22 December 2026):** for Mathematics-II (105BS),
  every example or numerical the owner supplies must appear as its own properly numbered
  `### Example N — ...` heading, in order. No example may be skipped, merged or summarised.
  Every example must be solved step by step with clear explanations. This is enforced in
  `scripts/check-content.mjs`; the build fails on a gap or a summary-only example.

---

## Current status

| Item | State |
|---|---|
| Repo created (private), initial commit | DONE |
| Phase 1: Foundation | DONE and deployed (owner phone check still pending) |
| Phase 2: Components | DONE and deployed (6 of 6; owner phone check pending) |
| Phase 3: Content intake | IN PROGRESS — 16 checked topics live; 21 drafted placeholders hidden |
| Phase 4: Offline / installable | DONE and deployed (owner phone check pending) |
| Cloudflare hosting | LIVE at https://learneasy.omsenjalia.workers.dev |
| Automatic deploy on git push | Connected (owner confirmed 26 December 2026) |

Commits on `main`: `5860256` (start), `eabd293` (Phase 1), `95ce5b8` (Phase 2),
`3d9b042` (Phase 4), `2ba510c` (Cloudflare deploy + Phase 3 runbook), `9d7c013` (Phase 3
content batch 1), `682b7c8` (Phase 3 batch 2 + locked Maths example rule).

---

## Live site and deployment

- Cloudflare **Workers with static assets**, no server code. Worker name: `learneasy`.
- `wrangler.jsonc`: serves `./build`, `not_found_handling: 404-page`.
- `docusaurus.config.ts` `url` is set to the live `workers.dev` address, so canonical links and
  sitemap are correct.
- Wrangler is logged in on this machine (OAuth token in Wrangler's own config). Never ask for
  or print tokens in chat.
- To publish a change:
  ```bash
  npm run check:content
  npm run typecheck
  npm run build
  npm run deploy
  ```
- `npm run build` builds all three locales. `npm run deploy` = `wrangler deploy`.
- GitHub Actions (`.github/workflows/ci.yml`) runs content check + typecheck + build on every
  push and PR. It does **not** deploy.
- Automatic deploys: connect `omsenjalia/learneasy` in the Cloudflare dashboard under Workers
  Builds. Production branch `main`, build command `npm run build`, deploy command
  `npm run deploy`. Cloudflare then uploads preview versions for other branches. No GitHub
  secret is needed. A manual deploy works fine until the owner does this.
- No custom domain yet. Use the free `*.workers.dev` link.

---

## Decisions locked so far

- English is the default locale; Hindi and Gujarati are added topic by topic.
- Search: `@easyops-cn/docusaurus-search-local` 0.55.3, `language: ['en']` (lunr has no
  Gujarati). Do not change without permission.
- Fonts self-hosted via Fontsource: Google Sans Flex, JetBrains Mono, plus Noto Sans
  Devanagari / Gujarati loaded only on `hi`/`gu` pages. KaTeX fonts self-hosted.
- Docusaurus 3.10.2, React 19, TypeScript, Node 20+ (this machine: Node v26.12.1).
- Theme: light by default, respects the phone's dark setting.
- License: not decided. Do not add one.
- Demo topic and six component demo pages are temporary. Keep them until the owner says to
  remove them; do not delete approved content without telling the owner first.

---

## File map (important files)

| Path | Purpose |
|---|---|
| `ref/` | Owner's source materials: syllabus PDFs, lecture note, textbooks, lab manual (not for the live site) |
| `docs/<subject>/<NN-chapter>/<NN-topic>.mdx` | Finished English topic files go here |
| `i18n/hi\|gu/docusaurus-plugin-content-docs/current/<same-path>` | Matching translations |
| `static/img/<subject-slug>/<topic-slug>/` | Images and SVG figures for a topic, with alt text |
| `docs/demo/01-demo-topic.mdx` | TEMPORARY demo topic using every writing feature |
| `docs/components/01-graph.mdx` … `06-circuit.mdx` | TEMPORARY component demo pages |
| `sidebars.ts`, `_category_.json` | Sidebar order and chapter names; empty folders stay hidden |
| `plugins/topics/index.js` | Build-time scan of topics + translations for home/roadmap |
| `src/data/subjects.ts` | Subject skeleton: codes, units, EGD practicals |
| `src/types/topics.ts` | `Topic` type + `useTopics()` hook |
| `src/theme/DocItem/Content/index.tsx` | TranslationNotice above, LanguageLinks below each doc |
| `src/theme/MDXComponents.tsx` | Global MDX components: Tabs, TabItem, YouTube, DemoBanner, Graph, Projections, CurveAnim, LiveCode, Model3D, Circuit |
| `src/pages/index.tsx`, `src/pages/roadmap.tsx` | Home and roadmap; both read topic front matter automatically |
| `src/css/custom.css` | Theme tokens, callouts, mobile tap targets |
| `scripts/check-content.mjs` | Content checker: front matter, sections, KaTeX, alt text, translation_status |
| `CONTENT_STATUS.md` | Topic-by-topic status list — **update this when content lands** |
| `scripts/generate-pwa-icons.py` | Regenerates home-screen icons if the logo changes |
| `src/sw-custom.js`, `src/theme/PwaReloadPopup/` | Offline reading and safe update banner |
| `docusaurus.config.ts`, `wrangler.jsonc` | Site settings and Cloudflare settings |
| `prompt.md` | Master plan — the single source of truth |

---

## What has been built

### Phase 1 — Foundation (DONE)
- Docusaurus 3.10.2 site, en/hi/gu, language switcher, translated UI strings.
- KaTeX with `throwOnError` (broken formula fails the build), Mermaid, code blocks with copy
  button, Tabs, lazy privacy-friendly YouTube, local search, dark mode.
- Mobile layout checked at 360/390/412/768/1280 px; no sideways page scroll.
- Lighthouse on the early build: home desktop 100/100/100/100; home mobile Performance 96,
  Accessibility 100; demo topic mobile Performance 92, Accessibility 100. Targets met.
- Content checker, CI, README, CONTENT_STATUS, subject skeleton, home and roadmap.

### Phase 2 — Components (DONE)
- Six components: `Graph`, `Projections`, `CurveAnim`, `LiveCode`, `Model3D`, `Circuit`.
- Each has a temporary demo page under `docs/components/`, listed as "Demo (temporary)" on
  the roadmap. All load only when scrolled into view if heavy.
- Labels are translated in en/hi/gu. Missing `.glb` falls back to an example shape; circuit
  SVGs work in dark mode; all six animated curves fit inside their boxes.
- Verified with headless Chrome: zoom, drag, angle toggle, play/step, code Run, 3D rotation,
  dark-mode circuit all work; no console errors or horizontal overflow.
- Intentional 404: `/models/example.glb` does not exist (used to demonstrate the fallback).

### Phase 4 — Offline and installable (DONE)
- Official `@docusaurus/plugin-pwa` 3.10.2. Manifest + app icons; browser "Add to Home screen".
- Installed app / `?offlineMode=true`: whole site precached (all three languages).
- Normal browser: `src/sw-custom.js` saves only pages actually visited, network-first so
  fresh content always wins online.
- `src/theme/PwaReloadPopup/` is a no-close update banner, translated in all three languages,
  and applies the update when tapped or when the student navigates. It renders outside the
  Docusaurus React tree, so it must not use `useLocation` / `useDocusaurusContext` hooks.
- Verified: offline opening of visited English and Hindi pages; full precache of 253 files
  with a never-visited page working offline; forced update showed the banner and reloaded
  cleanly with no JavaScript errors.
- `npm start` does not build PWA files. Use `npm run build` + `npm run serve`.

### Deployment (DONE)
- Deployed with Wrangler, live URL verified by HTTP 200 checks and headless Chrome at five
  widths, on home / component demos / Hindi pages. No console errors or overflow.
- Service worker confirmed working on the live HTTPS address; a visited page opened offline.
- Sitemap and canonical links point at the live worker address.

---

### Phase 3 progress (this session)

The owner supplied materials in `ref/` and asked for topics to be drafted. For this batch only,
the agent wrote original learning content from those sources. The Easy Check still applies.

Sources used:
- `ref/syllabus/*.PDF` — all six BVM syllabuses (read with `pdftotext -layout`).
- `ref/maths/matrix/note-day1.txt` — Lecture 1 matrix notes.
- `ref/EGD/ENGINEERING DRAWING BY N.D BHATT.pdf` — construction rules checked against the
  extracted text; not copied word for word.
- `ref/EGD/practical/102ES_Laboratory Manual.pdf` — index/structure only, not copied.
- `ref/B.E/N.N. Bhargava- Basic Electronics and linear circuits - For Theory.pdf` — theory source.
- `ref/B.E/Electronics-VK-Mehta - For Numericals.pdf` — numerical source (scanned; OCR needed).
- `ref/Exam Papers.pdf` — index of BVM exam papers only, not the papers themselves.
- `ref/english/…Indeed.com Canada.pdf` was damaged; the Indeed article was read from the URL
  the owner supplied (updated 19 November 2025).

16 checked topics are live in the build: Maths matrices (Lecture 1 only); English business
letters; six EGD theory units; all seven Basic Electronics units; Seminar guide.
21 drafted placeholders are hidden: eight Web Technology units and thirteen EGD practicals.
They list syllabus subtopics and mark where figures, screenshots and viva answers must go.

Checks run: content checker (46 files, 25 live), typecheck, three-locale build, and headless
Chrome at 360/390/412/768/1280 on new topics and the roadmap — no overflow or console errors.
The Maths example rule was tested with a deliberately broken temporary topic; the checker
reported the missing example, the numbering gap and the summary-only solution as required.

**Still to do:**
- Maths: rest of Unit 1 (rank, inverse, determinants, eigenvalues, orthogonal matrices,
  diagonalisation, Cayley-Hamilton) and Units 2–4, when notes arrive. Do not guess.
- English Units 1–5.
- Web Technology: write all eight units when lectures arrive; use `<LiveCode>` in each.
- EGD practicals: generate geometrically exact SVG step figures by script from real dimensions,
  check them against N.D. Bhatt, then write original explanations and viva answers.
- Hindi/Gujarati translations are not done for new topics; language links say "coming soon".
  Do not machine-translate without the owner's go-ahead.
- Remove the temporary demo topic and six component demo pages only when the owner says so.

## Phase 3: Content intake — what the next agent does

For future files the owner hands over as finished content, **do not write or rewrite learning
content**. Only place files, validate, deploy, and report. The batch drafted from `ref/` in this
session was an explicit exception granted by the owner.

For each file received:

1. **Place it**
   - English: `docs/<subject-slug>/<NN-chapter-slug>/<NN-topic-slug>.mdx`
   - Hindi: `i18n/hi/docusaurus-plugin-content-docs/current/<same-relative-path>`
   - Gujarati: `i18n/gu/docusaurus-plugin-content-docs/current/<same-relative-path>`
   - Figures: `static/img/<subject-slug>/<topic-slug>/` (keep the paths written in the file).
   - Use the subject slugs and unit folder names already in `docs/` (see `src/data/subjects.ts`).
     Do not invent new syllabus units.

2. **Check the contract before publishing**
   - Front matter: `title`, `subject_code`, `unit`, `status`, `last_checked`, `sources`.
   - Translated files also need `translation_status: ai-draft | checked`.
   - `status: published` makes it live; `status: draft` or `draft: true` keeps it hidden.
   - Required sections in order: What you'll learn, Why it matters, Before you start,
     The core idea, Step by step, Worked examples, See it, Common mistakes, Exam alert,
     Quick recap, Practice questions, Sources. The checker has the exact translated headings.
   - Every image needs alt text. KaTeX must parse. Mermaid blocks should be checked too.
   - Components are used by name (`<Graph ... />` etc.). If a component is missing, leave a
     clearly marked placeholder and tell the owner.

3. **Run the checks**
   ```bash
   npm run check:content
   npm run typecheck
   npm run build
   ```
   Fix only technical/formatting problems (broken syntax, wrong path, missing image).
   **Never change wording, maths or explanations.** If something looks wrong, report it back.

4. **Update the trackers**
   - `CONTENT_STATUS.md`: change that row from `not started` → `drafted` → `checked` →
     `published`, and update the "Last updated" date.
   - Home page topic counts, "Recently added" and the roadmap are generated from front matter;
     no manual edit needed.

5. **Deploy and report**
   ```bash
   npm run deploy
   ```
   Then open the live topic on the phone-sized browser check, and tell the owner in plain
   English what went live, what was checked, and anything that needs their decision.

6. **Commit**
   Small, clearly named commits. Push to `main`. No secrets, no license.

---

## Known gotchas

- Display maths must put `$$` alone on its own line before and after the formula. A closing
  `$$` on the same line as the formula breaks the strict KaTeX build plugin. A row separator `\\`
  at the end of a line inside a multi-line display also breaks it (the math parser splits the formula
  there) — keep long matrices on a single content line. The content checker's regex catches neither
  case; only the build does.
- `plugins/topics/index.js` reproduces Docusaurus's number-prefix parser, including the
  exception for names like `05-3d-geometric-modelling` (kept as-is). Change both together or
  home/roadmap links break.
- Checker treats `status: checked` as live and `status: draft` as hidden.
- `useDocusaurusContext` is a **default** import from `@docusaurus/useDocusaurusContext`.
- `topic.permalink` is locale-neutral (`/docs/...`). On pages use `useBaseUrl()`; for
  cross-locale links build `baseUrl + /hi|/gu + /docs/...` manually (do not use `useBaseUrl`
  with a locale prefix — it double-prefixes on hi/gu).
- Demo topic and component pages have `demo: true`; they are excluded from real subject counts
  but appear in "Recently added" and the roadmap demo section.
- The checker expects exact translated headings in hi/gu (see `REQUIRED_SECTIONS`).
- `npm install` warns about blocked install scripts (core-js, @swc/core, esbuild, workerd).
  Builds still work. Do not approve them just to silence warnings.
- An old preview server may still be running on port 3000 from an earlier build. Use a fresh
  port or restart `npm run serve` when testing locally.
- GitHub reports dependency advisories in build-time packages. `npm audit fix --force` would
  downgrade Docusaurus, so no action was taken. Nothing vulnerable ships to students.
- PWA update banner runs in its own React root: no Docusaurus context hooks there.
- After any deploy, students with an installed app see the update banner; normal browsers get
  the newest page on their next visit automatically.
- Machine translations must keep multi-line MDX components (`<LiveCode>`, `<Graph>`, `<Circuit>` and so
  on) byte-identical to English. `scripts/generate-translations.py` now stashes whole component blocks,
  translates table rows cell by cell, copies Sources citations verbatim and fetches the title and
  headings one request at a time. If a translated file is ever hand-edited, never translate component
  tags, prop names or the code inside the components.
nts.
