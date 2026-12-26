---
title: "PYQ: Style sheets (CSS)"
---

[All PYQ subjects](/pyq)

# Web Technology: 5. Style sheets (CSS)

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Inline, internal and external CSS

**Asked 2 times, in 2 of 2 papers. Topic score: 4.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 2/10 (8 marks) |

### Summer 2025, Q1(c) OR (4 marks)

![Summer 2025 question 1(c) OR](pathname:///pyq/web-technology/S25-1cOR.png)

<details>
<summary>Show solution</summary>

```html
<p style="color: red;">Inline</p>
<style> p { color: red; } </style>              <!-- internal -->
<link rel="stylesheet" href="style.css">        <!-- external -->
```
**External CSS is more efficient:** one file styles every page, the browser caches it, pages are smaller and one edit changes the whole site. Inline CSS repeats on each element and is hard to maintain.

</details>

### Summer 2026, Q1(c) OR (4 marks)

![Summer 2026 question 1(c) OR](pathname:///pyq/web-technology/S26-1cOR.png)

<details>
<summary>Show solution</summary>

| | Inline | Internal | External |
|---|---|---|---|
| Where | `style` attribute | `<style>` in head | `.css` file |
| Performance | Repeated code | Reloaded per page | Cached |
| Maintenance | Hard | One page at a time | Easy |
| Reuse | One element | One page | Whole site |
| Scaling | Poor | Limited | Best |

**Best for large responsive sites: external**, with media queries, for example:

```css
@media (max-width: 600px) { .menu { display: none; } }
```

</details>

## Box model

**Asked 2 times, in 2 of 2 papers. Topic score: 4.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 2/10 (8 marks) |

### Summer 2025, Q4(b) (4 marks)

![Summer 2025 question 4(b)](pathname:///pyq/web-technology/S25-4b.png)

<details>
<summary>Show solution</summary>

From inside out: **content, padding, border, margin**. Draw four nested boxes.

```css
div { width: 200px; padding: 10px; border: 2px solid; margin: 20px; }
```
By default the visible width is $200 + 2(10) + 2(2) = 224$ px, plus 20 px margin on each side. With `box-sizing: border-box`, the 200 px includes padding and border. So the box model decides element size and spacing.

</details>

### Summer 2026, Q2(b) (4 marks)

![Summer 2026 question 2(b)](pathname:///pyq/web-technology/S26-2b.png)

<details>
<summary>Show solution</summary>

Every element is a box: **content** (text or image), **padding** (space inside the border), **border**, and **margin** (space outside). Total width = width + left and right padding, border and margin. `box-sizing: border-box` keeps padding and border inside the width.

</details>

## Text alignment and backgrounds

**Asked 1 time, in 1 of 2 papers. Topic score: 2.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 2/10 | 1/10 (4 marks) |

### Summer 2026, Q4(b) (4 marks)

![Summer 2026 question 4(b)](pathname:///pyq/web-technology/S26-4b.png)

<details>
<summary>Show solution</summary>

**Answer:** four main text alignments with `text-align`: **left, right, center, justify**.

Background image repetition is controlled by **`background-repeat`**: `repeat` (default), `repeat-x`, `repeat-y`, `no-repeat`.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="4. HTML5" permalink="/pyq/web-technology/4-html5" isNext={false} />
<PaginatorNavLink subLabel="Next" title="6. JavaScript and DHTML" permalink="/pyq/web-technology/6-javascript-and-dhtml" isNext={true} />
</nav>
