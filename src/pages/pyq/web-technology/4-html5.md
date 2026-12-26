---
title: "PYQ: HTML5"
---

[All PYQ subjects](/pyq)

# Web Technology: 4. HTML5

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## HTML5 features

**Asked 2 times, in 2 of 2 papers. Topic score: 4.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 4/10 | 3/10 (11 marks) |

### Summer 2025, Q1(b) (4 marks)

![Summer 2025 question 1(b)](pathname:///pyq/web-technology/S25-1b.png)

<details>
<summary>Show solution</summary>

1. Semantic tags: `header`, `nav`, `section`, `article`, `footer`.
2. `audio` and `video` without plugins.
3. `canvas` and SVG drawing.
4. New input types (email, date, range) and built-in validation.
5. Local storage and session storage.
6. Geolocation, drag and drop, web workers, offline support.
7. Simple `<!DOCTYPE html>`.

</details>

### Summer 2026, Q2(c) (7 marks)

![Summer 2026 question 2(c)](pathname:///pyq/web-technology/S26-2c.png)

<details>
<summary>Show solution</summary>

**Features:** semantic tags, audio and video, canvas, new form controls, local storage, geolocation.

```html
<!DOCTYPE html>
<html>
<head>
<style>
  body { font-family: Arial; margin: 0; }
  header, footer { background: #234; color: #fff; padding: 10px; }
  nav a { margin-right: 10px; }
  section { padding: 10px; }
</style>
</head>
<body>
  <header><h1>My College</h1></header>
  <nav><a href="#">Home</a><a href="#">Contact</a></nav>
  <section>
    <article><h2>Admission</h2><p>Forms are open.</p></article>
    <form>
      <input type="email" placeholder="Email" required>
      <input type="date">
      <input type="range" min="0" max="10">
      <input type="text" placeholder="Your name">
      <button>Send</button>
    </form>
  </section>
  <footer>&copy; My College</footer>
</body>
</html>
```

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="3. HTML" permalink="/pyq/web-technology/3-html" isNext={false} />
<PaginatorNavLink subLabel="Next" title="5. Style sheets (CSS)" permalink="/pyq/web-technology/5-style-sheets-css" isNext={true} />
</nav>
