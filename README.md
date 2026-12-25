# LearnEasy

LearnEasy is a free study website for one class: BVM Engineering College (Birla Vishvakarma
Mahavidyalaya), B.Tech IT, Semester 2, Division 10..

It works like a textbook that lives on a phone. No sign-up, no login, no tracking, no ads, no
database. It is a static site, built with Docusaurus 3, and hosted for free on Cloudflare.

- **English** is the main version. **Hindi** and **Gujarati** versions are added topic by topic.
- The site starts almost empty. Topics appear only when they are ready.
- Empty pages are never shown. Unfinished topics use `draft: true` and stay out of the live site.

---

## What is in this repository

| Path | What it is |
| --- | --- |
| `docs/` | All study topics, one `.mdx` file per topic. Folders become the sidebar. |
| `i18n/hi/`, `i18n/gu/` | Hindi and Gujarati translations, plus translated menu/button text. |
| `src/` | Site code: home page, roadmap page, tests, certificates, theme, reusable components, CSS. |
| `src/data/questions/` | AI-prepared practice questions from checked topics, grouped by subject. |
| `src/lib/progress.ts` | Browser-only progress store for attempts, badges and certificate eligibility. |
| `plugins/topics/` | Reads topic front matter at build time for the home page and roadmap. |
| `scripts/check-content.mjs` | Content checker. Fails if a published topic is incomplete. |
| `scripts/generate-egd-figures.py` | Regenerates all Engineering Graphics SVG figures from explicit millimetre dimensions. |
| `scripts/write-egd-practicals.py` | Regenerates the thirteen EGD practical pages from reviewed source text. |
| `scripts/generate-translations.py` | Generates Hindi and Gujarati drafts from checked English topics. |
| `static/` | Images, logo, favicon. |
| `docusaurus.config.ts` | Main site settings. |
| `sidebars.ts` | Sidebar is generated from the `docs/` folders. |
| `CONTENT_STATUS.md` | List of every syllabus topic and its status. |
| `prompt.md` | The master plan for the project. |
| `handoff.md` | Notes for the next AI agent continuing the work. |

---

## How to run the site locally

You need Node.js 20 or newer.

```bash
npm install
npm start
```

Then open the local address shown in the terminal (usually `http://localhost:3000`).

To check exactly what production will look like:

```bash
npm run check:content
npm run build
npm run serve
```

`npm run check:content` runs the content checker. `npm run build` builds all three languages
(English, Hindi, Gujarati).

---

## How to add a topic

A topic arrives as a finished `.mdx` file. The site maintainer places and validates it; the
wording, maths and explanations are never rewritten.

### 1. Put the file in the right folder

```
docs/<subject-slug>/<NN-chapter-slug>/<NN-topic-slug>.mdx
```

For example:

```
docs/mathematics-ii/01-matrices/01-types-of-matrices.mdx
```

- The number prefix (`01-`, `02-`) sets the order in the sidebar.
- Docusaurus builds the public URL from the folder and file names; the roadmap shows the
  live link for each topic.
- Each folder has a `_category_.json` that sets the chapter name.
- Practicals go in `docs/<subject-slug>/practicals/...`.
- Hindi and Gujarati versions go in `i18n/hi/docusaurus-plugin-content-docs/current/...` and
  `i18n/gu/docusaurus-plugin-content-docs/current/...` with the same relative path and file name.

### 2. Front matter (the block at the top of the file)

```yaml
---
title: "Types of matrices"
subject_code: 105BS
unit: 1
status: published        # draft | checked | published
last_checked: "2026-12-22"
sources:
  - "Syllabus Unit 1"
  - "Reference book name, chapter 1"
---
```

Translated files also need:

```yaml
translation_status: ai-draft   # ai-draft | checked
```

- `status: draft` or `draft: true` keeps the topic out of the live site.
- `status: published` makes it live.
- `translation_status: ai-draft` shows the label "AI-translated, not yet proofread".

### 3. Required sections, in this order

1. `## What you'll learn` (2-3 bullets) + syllabus reference
2. `## Why it matters`
3. `## Before you start` (links to prerequisite topics)
4. `## The core idea`
5. `## Step by step`
6. `## Worked examples` (at least 3, every step shown)
7. `## See it` (diagram, graph, animation)
8. `## Common mistakes`
9. `## Exam alert`
10. `## Quick recap`
11. `## Practice questions` (answers inside `<details>` blocks)
12. `## Video` (optional)
13. `## Sources`

The content checker fails the build if a published topic misses any required section or front
matter field, has a formula that does not parse, or has an image without alt text. For
Mathematics-II, every example must have its own numbered heading (`### Example N — ...`) in
order and be solved step by step; skipped or summary-only examples also fail the build.

### 4. Writing features available in every `.mdx` file

**Callout boxes** — use the bracket-title syntax. One meaning per colour:

| Type | Colour | Title | Meaning |
| --- | --- | --- | --- |
| `:::info[Definition]` | blue | Definition | A term or rule to remember |
| `:::tip[Shortcut]` | green | Shortcut | A trick or easier method |
| `:::warning[Common mistake]` | yellow | Common mistake | Where students lose marks |
| `:::danger[Exam alert]` | red | Exam alert | What the exam asks |
| `:::note[Extra]` | grey | Extra | Optional extra reading |

**Maths** — write inline maths as `$...$`. For display maths, put `$$` alone on its own line,
then the formula, then `$$` alone on the next line:

```mdx
$$
x = \frac{8}{2} = 4
$$
```

A broken formula fails the build. KaTeX fonts are self-hosted.

**Diagrams** — use a fenced block with `mermaid`.

**Code blocks** — use fenced blocks with a language name, for example ```` ```js ````. They get
syntax highlighting and a copy button.

**Tabs** — `<Tabs>` and `<TabItem>` work without an import:

```mdx
<Tabs>
  <TabItem value="one" label="Method 1" default>
    First method.
  </TabItem>
  <TabItem value="two" label="Method 2">
    Second method.
  </TabItem>
</Tabs>
```

**Video** — `<YouTube id="VIDEO_ID" title="What the video shows" />` works without an import.
The video loads only after the student taps Play, from `youtube-nocookie.com`.

**Practice answers** — wrap the answer in a native `<details>` block:

```mdx
<details>
<summary>Question 1: Solve 2x + 3 = 11.</summary>

Subtract 3, then divide by 2. Answer: x = 4.

</details>
```

**Images** — put files in `static/img/<subject-slug>/<topic-slug>/` and always write alt text:
`![What the picture shows](/img/.../figure.svg)`. Engineering Graphics figures are generated,
not hand-drawn: run `python scripts/generate-egd-figures.py` after changing a dimension in that
script. The EGD practical pages come from `python scripts/write-egd-practicals.py`.

### 5. Run the checker and build

```bash
npm run check:content
npm run build
```

Then update `CONTENT_STATUS.md` and commit.

---

## Languages

- English is the default locale. The site builds `/` (English), `/hi/` (Hindi) and `/gu/` (Gujarati).
- The language switcher is in the top menu and in the phone menu.
- At the bottom of every topic there is a "Read this topic in:" link. A language without a
  translation is greyed out with "coming soon".
- If a Hindi or Gujarati page is not translated yet, the English content is shown with a small
  banner. Students never see a 404.
- Maths, formulas, code and diagrams stay the same in every language. Technical terms stay in
  English.
- Menus and buttons are translated in `i18n/<locale>/code.json`,
  `i18n/<locale>/docusaurus-theme-classic/` and
  `i18n/<locale>/docusaurus-plugin-content-docs/current.json`.
- Topic translations are drafts. Run `python scripts/generate-translations.py` after English
  topics change. Every generated page has `translation_status: ai-draft` and must be proofread
  before its status is changed to `checked`.

---

## Offline reading and Add to Home Screen

The site is installable on a phone. Open the browser menu and choose "Add to Home screen".
The icon and colours come from `static/manifest.json`; the icon files are generated from the
logo by `python scripts/generate-pwa-icons.py`.

- **On an installed app:** the official Docusaurus PWA plugin saves the pages so they open
  without the internet. All three languages are included.
- **In a normal browser:** pages the student has actually visited are saved as they load.
  The browser always tries the internet first, so a saved old page can never quietly hide a
  newer one.
- **When a new build is ready:** a banner says "New pages are ready". There is no close
  button; it installs the update when tapped, or automatically when the student opens another
  topic. A student is never stuck on an old cached copy.

To try the full precache on a normal browser, open any page with `?offlineMode=true` at the end
of the address (for example `/?offlineMode=true`). Turn off the internet afterwards and the
whole site still opens. The app icons and banner are generated only in production builds, so
test with `npm run build` then `npm run serve`, not `npm start`.

---

## Practice tests, badges and certificates

The **Tests** page gives short multiple-choice tests from a question bank prepared in advance
from checked notes. There is no live AI call, account, server or database. Results, badges and
practice certificates are generated in the student's own browser and stay on that device.
Questions stay in English because the exams are in English; the buttons and instructions are
available in English, Hindi and Gujarati.

The **Exam papers** page lists the BVM papers named in `ref/Exam Papers.pdf`. The actual paper
PDFs have not been supplied, so each row says the PDF is still coming. No paper content is
invented.

Certificates and remarks are clearly marked **practice only**, not official college documents.
To add more questions, edit the files in `src/data/questions/` and rebuild. Badges unlock when
every unit with questions has been attempted; a certificate needs an average of at least 70%.

---

## Deployment

The live site is **https://learneasy.omsenjalia.workers.dev** — Cloudflare Workers with static
assets. No server code runs.

- `wrangler.jsonc` sets the Worker name (`learneasy`) and serves the `build` folder.
- `docusaurus.config.ts` uses the live address above, so sitemap and share links are correct.
- To update the site by hand: run `npm run build`, then `npm run deploy` (after
  `npx wrangler login`).
- Automatic deploys are **not connected yet**. To turn them on, connect this GitHub repository
  in the Cloudflare dashboard under Workers Builds: production branch `main`, build command
  `npm run build`, deploy command `npm run deploy`. Cloudflare then uploads preview versions
  for other branches. No API token needs to be stored in GitHub.

GitHub Actions runs the content checker, the TypeScript check and the production build on every
push and pull request, so a failing build is caught before anyone deploys it.

No custom domain is connected yet. The free `*.workers.dev` address is used.

---

## For AI agents

Read `prompt.md` first. It is the master plan and the single source of truth.
Read `handoff.md` next. It records the current state and the next step.
