# LearnEasy: Master Build Prompt

> Paste this whole file to your AI coding agent (Claude Code, Jules, Gemini CLI).
> Work in the phases at the bottom. Finish one phase, report, and wait for my "go" before the next.

---

## 0. How to work with me

- I am NOT a programmer. I direct AI agents to write all code. I cannot read or debug code.
- Explain everything in plain English. Do not paste code at me unless I ask.
- Work in small steps. After each step, tell me: what you did, what I should test on my phone, and what comes next.
- **If you have ANY doubt, ask me. Do not guess.** One short question is better than a wrong build.
- Never delete or overwrite content I have approved without telling me first.
- Never add features that are not in this file.
- You build and maintain the website. You do NOT write or rewrite the learning content. Content arrives as finished files (see the Content handoff section).

---

## 1. The one rule that beats every other rule: LEARN EASY

The name of the site is the mission. Judge every decision with this question:

> Does this help the weakest, most confused first-year student understand faster, on a phone, the night before an exam?

If the answer is no, do not build it.

- No slop. No filler. No fancy features. No motivational talk.
- Every sentence on every page must teach something.
- Simple English. Short sentences. Define every term the first time it appears.
- Show every step in every worked example. Never skip a line of working.

---

## 2. What we are building

LearnEasy is a free study website, like a textbook that lives on a phone. It replaces my old class site (ClassmateHub).

- **Audience:** one class only: BVM Engineering College (Birla Vishvakarma Mahavidyalaya), B.Tech IT, Semester 2, Division 10.
- **No** accounts, login, tracking, analytics, comments, chat, polls, or database. Nothing to sign up for. Ever.
- **Static site.** No backend. Free hosting.
- **Languages:** English first. Hindi and Gujarati versions are added topic by topic (see the Languages section).
- **Private GitHub repository** for now. It may be part of my portfolio and resume later, so keep it clean and professional, and never commit secrets, tokens or personal data.
- **It starts almost empty.** We will add content slowly, topic by topic. The site must look good and feel finished even with only a few topics.

---

## 3. Mobile first (mobile users are the first users)

Design for a 360-400 px wide phone first. Then scale up to tablet and laptop, never the other way round.

- Base font 16-18 px, line height about 1.6-1.7, comfortable line length on big screens (max about 70 characters wide).
- Tap targets at least 44 px. Nothing that only works on hover.
- The page itself never scrolls sideways. Wide things (tables, equations, code, diagrams) scroll inside their own box.
- On phones the sidebar becomes a clean slide-out menu. The "on this page" contents list is collapsible.
- Big **Previous / Next topic** buttons at the bottom of every page.
- Respect notched phones (safe areas), the system dark/light setting, and "reduce motion".
- Fast on weak phones and mobile data: pages load quickly on 4G. Heavy components (graphs, 3D) load **only on pages that use them**, and only when they scroll into view. Optimise images, use modern formats, give images fixed sizes so nothing jumps.
- Targets (check with Lighthouse, mobile mode): Performance 90+, Accessibility 95+.
- Test at widths 360, 390, 412, 768 and 1280. Tell me exactly what you tested, and give me a preview link so I can test on my real phone.

---

## 4. Tech stack

- **Docusaurus 3.x** (latest stable), MDX content, React components, TypeScript is fine.
- Math: KaTeX (remark-math + rehype-katex). Configure it so a **broken formula fails the build**. Self-host the KaTeX CSS and fonts, no external CDN if possible.
- Diagrams: Mermaid (the official Docusaurus Mermaid theme).
- Code blocks: syntax highlighting + a copy button.
- Tabs component, YouTube embed component (lazy-loaded, privacy-friendly youtube-nocookie).
- Search: an offline/local search plugin (for example `@easyops-cn/docusaurus-search-local`). Check it supports the current Docusaurus version before installing. No Algolia, no accounts.
- Dark mode, on by default for system dark setting.
- Hosting: **Cloudflare** (Pages or Workers). This is a static site, so no server code is needed. Check Cloudflare's current documentation for deploying a static Docusaurus site, tell me in plain English whether Pages or Workers (static assets) is the better choice today, and set it up. Every push should produce a **preview link** I can open on my phone. Add a CI check that runs the build on every push. A failing build never goes live.

---

## 5. Fonts

- Body and headings: **Google Sans** (or **Google Sans Flex**), both open source under the SIL Open Font License.
- **Self-host** the font files (for example through Fontsource). Do not load them from Google's servers. Limit to the weights we use and subset to Latin to keep pages light. Use `font-display: swap`.
- Code blocks: a monospace font such as JetBrains Mono.
- KaTeX keeps its own math fonts.
- Hindi and Gujarati: use Noto Sans Devanagari and Noto Sans Gujarati (open source), self-hosted and subset, loaded only on pages in those languages. First check whether Google Sans already covers these scripts. If it does not, these are the fallbacks.

---

## 6. Callout boxes (one meaning per colour, always)

Use Docusaurus admonitions with the bracket-title syntax, for example `:::info[Definition]`.

| Type | Colour | Title to use | Meaning |
|---|---|---|---|
| `info` | blue | Definition | A term or rule to remember |
| `tip` | green | Shortcut | A trick or easier method |
| `warning` | yellow | Common mistake | Where students lose marks |
| `danger` | red | Exam alert | What the exam asks / must-know |
| `note` | grey | Extra | Optional extra reading |

- Never rely on colour alone: every callout also has an icon and a text label.
- Check contrast in light AND dark mode.

---

## 7. Languages: English first, Hindi and Gujarati available

- English is the main version of every topic. Hindi and Gujarati versions are added later, topic by topic, as they become ready.
- Use Docusaurus's built-in i18n with three locales: `en` (default), `hi`, `gu`. Check the current docs and pick the simplest setup. Before building, tell me the trade-offs in plain English (build time, folder layout).
- **Language switcher** in the top menu, and also inside the phone menu.
- **Also at the bottom of every topic:** a clear "Read this topic in: हिन्दी | ગુજરાતી" link. If that translation does not exist yet, show it greyed out with "coming soon". Never a broken link or an empty page.
- If someone opens a Hindi or Gujarati page that is not translated yet, show the English content with a small banner saying the translation is coming. Never a 404.
- Maths, formulas, code and diagrams stay the same in every language. Technical terms stay in English, with the Hindi or Gujarati explanation around them (for example "eigenvalue" is written in English and explained in the local language). Exams are in English, so students must learn the English terms.
- Menu and button text (Next, Previous, Search and so on) is translated too. Search works per language.
- Translations are made with AI help. Add `translation_status: ai-draft | checked` to the front matter. Pages marked `ai-draft` show a small label: "AI-translated, not yet proofread".

---

## 8. Site structure

Home > Subject > Chapter > Topic. The sidebar is generated from folders. Use number prefixes for order and `_category_.json` for chapter names.

**Start from the BVM syllabus.** Use syllabus units as chapter names. They can be renamed later.

- **Mathematics-II (105BS):** 1 Matrices / 2 Ordinary differential equations of higher order / 3 Complex variable: differentiation / 4 Complex variable: integration
- **Basic Electronics (113ES):** 1 Introduction to electronics / 2 Current and voltage sources / 3 Semiconductor diodes / 4 Regulated power supply / 5 BJT / 6 Operational amplifiers / 7 Electronic communication
- **Engineering Graphics and Design (102ES):** 1 Introduction / 2 Engineering curves / 3 Projections of points, lines and planes / 4 Orthographic projections / 5 3D geometric modelling / 6 Assembly and animation
- **Web Technology (112SB):** 1 Web server and HTTP / 2 Web design / 3 HTML / 4 HTML5 / 5 Style sheets (CSS, Bootstrap) / 6 JavaScript and DHTML / 7 XML / 8 HTML/CSS editors
- **English for Technical Communication (101HS):** 1 Vocabulary building / 2 Basic writing skills / 3 Identifying common errors / 4 Nature and style of sensible writing / 5 Writing practices / 6 Language skills
- Seminar (116ES): skip for now.

Each subject has two parts: **Theory** and **Practicals**.

**Empty is invisible.** Unfinished topics use `draft: true` and are not built into the live site. A student never lands on an empty page. Chapters and subjects with nothing published do not appear in the sidebar.

**Home page:** keep it plain. The name, one sentence of promise, and big tappable subject cards. Each card shows how many topics are live so far. Add a short "Recently added" list (the last 5 topics). No banners, no marketing text.

**Roadmap page:** one simple page listing which topics are live and which are coming, so students know what to expect. Generate it from the topic front matter.

---

## 9. The topic page template (every theory page follows this exactly)

Reader: a first-year student who finds this subject hard and may have missed lectures. Assume nothing.

Front matter on every topic:

```yaml
title:
subject_code:        # e.g. 105BS
unit:                # syllabus unit number
status:              # draft | checked | published
last_checked:        # date
sources:             # syllabus unit + reference books used
```

Sections, in this order:

1. **Title + "What you'll learn"** (2-3 bullets) + syllabus reference
2. **Why it matters:** real-life or later-subject use (2-3 lines)
3. **Before you start:** linked prerequisite topics
4. **The core idea:** plain language, with an everyday analogy
5. **Step by step:** the full explanation in small chunks. Use the callouts from section 6.
6. **Worked examples:** at least 3, easy to exam level. Show EVERY step.
7. **See it:** a diagram, graph, 3D model or animation (the site components) wherever it makes the idea clearer
8. **Common mistakes** (yellow callout)
9. **Exam alert** (red callout): what is usually asked, how marks are lost
10. **Quick recap:** 4-6 bullets
11. **Practice questions:** 3-5, answers hidden in a native collapsible `<details>` block
12. **Video** (optional): one YouTube lecture, only if it truly helps
13. **Sources:** syllabus unit + reference books

**The Easy Check (run before marking any topic "checked"):**

- Could a weak student follow this with no teacher?
- Is every term defined before it is used?
- Is every step of every example shown?
- Is every number and formula verified a second time?
- Does every sentence teach something? If not, delete it.

**Subject-specific extras**

- Maths-II: numbered steps for each method; check the final answer by substituting back.
- Basic Electronics: always include the circuit diagram, key formulas in a table, and a waveform graph where relevant. **Source rule (24 December 2026): use N.N. Bhargava for theory and V.K. Mehta for numericals.**
- EGD: drawing procedures as numbered steps with one figure per step.
- Web Technology: every topic has an editable live example. **Source rule (24 December 2026): follow the 112SB syllabus for the topic list and use W3Schools as the content reference. Write original explanations; do not copy W3Schools pages word for word.**
- English: do/don't tables and example sentences.

---

## 10. Practicals section

Each practical page follows this template: **Aim, short theory, step-by-step procedure (with figures), expected output, common mistakes, likely viva questions with answers.**

**EGD practicals (from the department lab manual)**

- *Part A, sketchbook:* 1 Introduction: geometric constructions, dimensioning, projections / 2 Orthographic views / 3 Engineering curves / 4 Projections of points and lines / 5 Projections of planes / 6 Isometric views and projections
- *Part B, Fusion 360:* 1 Sketch module / 2 2D sections with constraints / 3 Extrude / 4 Revolve / 5 Holes, ribs, draft, shell / 6 Pattern and mirror / 7 Assembly modelling (bottom-up)

Rules for practicals:

- The lab manual is Prof. Priyank Machhi's work. Use it only as a **structure guide**. Do NOT copy its text or figures. Write original explanations and draw original figures.
- Sketchbook construction steps must be geometrically exact. Generate step figures as SVG from the real numbers (by script, not by eye) and tell me which ones need checking against N.D. Bhatt.
- Fusion 360 pages: do NOT invent click-by-click instructions you cannot verify. Leave clearly marked placeholders for screenshots or videos that I will supply.
- Practical lists for the other subjects will come later. Do not invent them.

---

## 11. Reusable components (built in Phase 2, one at a time)

All components must work with touch, fit a 360 px screen, load lazily, and have a plain-text or image fallback.

1. **Graph:** interactive function and complex-plane plots. Pinch to zoom, drag to pan, fixed phone-friendly height.
2. **Projections:** a simple 3D object next to its front, top and side views, with a first-angle / third-angle toggle. Drag to rotate.
3. **CurveAnim:** animated construction of cycloid, involute, spiral and the conics. Play / pause / step buttons, with the step text shown beside it.
4. **LiveCode:** editable HTML/CSS/JS with a live preview **below** the editor on phones (not side by side), plus a Reset button.
5. **Model3D:** rotatable glTF viewer, with a still image shown until it loads.
6. **Circuit diagrams:** static SVG in one consistent style. Uses `currentColor` so it works in dark mode.

Build each one only when I say go, and give me a demo page to test on my phone.

---

## 12. Quality rules (AI writes everything, so these protect students)

- Follow the BVM syllabus topic list exactly. Do not add topics that are not in it. Do not skip any that are.
- Every maths or numerical answer is verified a second time before status becomes "checked". If unsure, leave a `TODO` instead of guessing.
- Never invent formulas, standards or facts. Cite sources.
- Write original explanations. Do not copy textbook or faculty notes word for word.
- Add a small **content checker** script to CI. It fails the build if a published topic is missing front matter or required sections, or has a broken formula. Check Mermaid blocks too if it can be done reliably.
- Keep a `CONTENT_STATUS.md` listing every topic as: not started / drafted / checked / published.
- Alt text on every image and diagram.

---

## 13. Content handoff (you do not write content)

How content reaches the site:

1. I send my raw material (Maths, some EGD, English Unit 1, and more later) to Claude in a chat.
2. Together we extract the information and shape it into finished topic files.
3. I give those finished files to you. **Your job is to place them on the site and make them work, not to rewrite them.**

Contract for every topic file you receive:

- One `.mdx` file per topic, already following the topic template, with complete front matter.
- Path: `docs/<subject-slug>/<NN-chapter-slug>/<NN-topic-slug>.mdx`
- Hindi and Gujarati versions of the same topic go in the matching i18n folders, with the same file name.
- Images and SVG figures arrive in `static/img/<subject-slug>/<topic-slug>/`, with alt text.
- Components are used by name, for example `<Graph ... />`. If a component does not exist yet, leave a clearly marked placeholder and tell me.

What you do with a file:

- Place it in the right folder, then run the content checker and the build.
- Fix only technical or formatting problems (broken syntax, wrong path, missing image).
- **Do not change the wording, the maths, or the explanations.** If something looks wrong or unclear, report it back to me instead of editing it.
- Update `CONTENT_STATUS.md` and the roadmap, and tell me what went live.

---

## 14. Repo and docs

- Clean repo name: `learneasy`. Do not choose a license yet. Ask me.
- A plain-English `README.md`: what the site is, how to add a topic using the template, how to run it, how to deploy.
- Small, clearly named commits.

---

## 15. Decisions already made (do not ask again)

- **Language:** English first. Hindi and Gujarati are available per topic.
- **Mistake-report link:** not wanted. Do not add it.
- **Offline and install on phone:** yes (Phase 4).
- **Hosting:** Cloudflare (Pages or Workers). Custom domain is not decided yet. Ask me when you get to deploying.
- **Content:** arrives as finished files. You do not write it.
- **License:** not decided. Ask me when the README is written.

---

## 16. Phases

**Phase 1: Foundation (no real content yet)**
Docusaurus setup, Cloudflare deploy with preview links, fonts, theme, mobile layout, English/Hindi/Gujarati support with a working language switcher, callouts, math, Mermaid, code blocks, tabs, YouTube, search, dark mode, subject skeleton (hidden until published), home page, roadmap page, content checker, CI, README. Add ONE clearly marked **demo topic** that uses every writing feature so I can test it on my phone. Remove it later.
Report with a phone test checklist. Stop.

**Phase 2: Components**
Build the six components one at a time in the order I request, each with a demo page.

**Phase 3: Content intake**
I will hand you finished topic files (see the Content handoff section). You place and validate them. This starts when I say go, and it never really ends.

**Phase 4: Offline and installable (approved)**
Add to Home Screen, plus offline reading of pages already visited. Check the current Docusaurus support for this, make sure it works with the Hindi and Gujarati versions, and make sure an old cached copy can never trap students on outdated content (they must get updates). Starts when I say go.

**Phase 5: Practice tests and insights (approved 24 December 2026)**
AI-generated tests from checked topic material, stored in the site as a question bank. No live AI call, account or server. Show the score, a short summary, per-topic insight and the exact topics to revise. Save attempts only in the student's own browser.

**Phase 6: End-semester paper practice (approved 24 December 2026)**
A place for real BVM end-semester papers once the owner supplies the PDFs. Never invent papers. Until then the page shows which papers are expected and that the files are still coming.

**Phase 7: Certificates, badges and remarks (approved 24 December 2026)**
Practice-only subject certificates, proficiency badges and a printable test remark certificate, all generated in the student's own browser from local test attempts. Clearly label them as practice records, not official college documents. No account, no database, no personal data sent anywhere.
