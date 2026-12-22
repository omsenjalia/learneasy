# LearnEasy — Handoff Notes

Read this file first. It tells you exactly where the work stands so any agent can continue.

**Repo:** https://github.com/omsenjalia/learneasy (private)
**Local path:** `C:\Users\Om Senjalia\Desktop\learneasy`
**Branch:** `main` — working copy clean, all work pushed
**Live site:** https://learneasy.omsenjalia.workers.dev
**Owner is not a programmer.** Plain English, no code dumps unless asked.
**Shell used here:** Git Bash (POSIX paths like `/c/Users/...`). PowerShell is available but was
not used for this work.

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

---

## Current status

| Item | State |
|---|---|
| Repo created (private), initial commit | DONE |
| Phase 1: Foundation | DONE and deployed (owner phone check still pending) |
| Phase 2: Components | DONE and deployed (6 of 6; owner phone check pending) |
| Phase 3: Content intake | NOT STARTED — waiting for the owner's finished topic files |
| Phase 4: Offline / installable | DONE and deployed (owner phone check pending) |
| Cloudflare hosting | LIVE at https://learneasy.omsenjalia.workers.dev |
| Automatic deploy on git push | NOT connected (owner can do this in Cloudflare dashboard) |

Commits on `main`: `5860256` (start), `eabd293` (Phase 1), `95ce5b8` (Phase 2),
`3d9b042` (Phase 4), then the deployment/URL commit (check `git log --oneline -5`).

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

## Phase 3: Content intake — what the next agent does

The owner will send finished topic files for some subjects soon. **Do not write or rewrite
learning content.** Only place files, validate, deploy, and report.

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
