# Instructions for AI agents working on LearnEasy

LearnEasy is a study site for one class of first-year IT students. The owner does not code,
so explain your work to him in plain English. Read `handoff.md` before you start.

## Priority
1. Mathematics-II (105BS) first.
2. Other subjects only after the owner approves the maths pages.

## Structure
Subject > Chapter > Topic > Subtopic. Each level below Subject is a folder or page in `docs/`.
One subtopic page teaches **one idea**. If a page needs a second idea, make a second page.
The pilot to copy is `docs/mathematics-ii/01-matrices/`.

## Subtopic page template
Front matter includes `layout: subtopic`. Sections, in order:
1. `## In plain words`
2. `## How to do it`
3. `## Solved examples` (if there are any)
4. `## Try it` (answers hidden in `<details>`)
5. `## Remember`

Every subtopic page also has one related video: `### Watch it` with `<YouTube id="..." title="..." />`,
after the explanation and before the examples. Use only video IDs you found on a real page.

## The LearnEasy box (required)
Every explanation section (`In plain words` and `How to do it`) starts with a blue box that
explains the idea as if to a five-year-old, using an everyday comparison:

    :::info[LearnEasy:]
    Think of an egg tray...
    :::

Use `info` (blue) for this box only.

## Tutorials
- One page per sheet in `docs/mathematics-ii-tutorials/01-tutorials/`, titled `Tutorial N`, with `layout: tutorial`.
- Keep the sheet's question numbers. Solve every question step by step and add related videos.
- Copy the PDF to `static/tutorials/tutorial-N.pdf` and end the page with a "View original doc" link.

## Writing
- Short sentences and everyday words. Explain a new term the first time you use it.
- Do not invent syllabus content. Use the owner's notes in `ref/`.

## Maths rules
- Every example the owner sends gets its own `### Example N` heading, in order, never merged.
- Solve each one with `**Step 1.**`, `**Step 2.**` and so on. Recheck the arithmetic.
- Put matrices in `$$` blocks on their own lines, not inside sentences or tables, so they fit phones.
- Keep `katex` pinned to the version `rehype-katex` uses.

## Before you finish
- Run `npm run build`. It must pass.
- Check changed pages at a phone width of 360px.
- Never commit secrets or tokens. Work on a branch and let the owner merge.
- Add a short note to the top of `handoff.md`.
