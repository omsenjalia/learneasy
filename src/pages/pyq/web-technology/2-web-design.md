---
title: "PYQ: Web design"
---

[All PYQ subjects](/pyq)

# Web Technology: 2. Web design

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Web design issues

**Asked 2 times, in 2 of 2 papers. Topic score: 4.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 2/10 (8 marks) |

### Summer 2025, Q2(a) OR (4 marks)

![Summer 2025 question 2(a) OR](pathname:///pyq/web-technology/S25-2aOR.png)

<details>
<summary>Show solution</summary>

- **Page layout:** arrange header, navigation, content and footer consistently; keep enough white space; work on small screens.
- **Linking:** use clear link text, consistent menus, a way back home and no broken links. Links can be internal, external or anchors.
- **Sitemap:** a plan or page listing all pages and how they connect. It helps visitors find pages and helps search engines index them.

</details>

### Summer 2026, Q2(a) OR (4 marks)

![Summer 2026 question 2(a) OR](pathname:///pyq/web-technology/S26-2aOR.png)

<details>
<summary>Show solution</summary>

**Web design** is planning the look, layout, content and navigation of a website.

**Main issues:**
1. Browser and operating system compatibility.
2. Screen size (responsive layout).
3. Bandwidth and loading speed.
4. Page layout, colour and fonts.
5. Navigation, linking and sitemap.
6. Readable content and accessibility.

</details>

## Web browser architecture

**Asked 1 time, in 1 of 2 papers. Topic score: 2.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 4/10 | 1/10 (4 marks) |

### Summer 2025, Q2(b) (4 marks)

![Summer 2025 question 2(b)](pathname:///pyq/web-technology/S25-2b.png)

<details>
<summary>Show solution</summary>

| Part | Job |
|---|---|
| User interface | Address bar, buttons, tabs |
| Browser engine | Passes actions between interface and renderer |
| Rendering engine | Parses HTML and CSS and draws the page |
| Networking | Sends HTTP requests |
| JavaScript engine | Runs scripts |
| UI backend | Draws basic widgets |
| Data storage | Cookies, cache, local storage |

**Flow:** URL, request, HTML to DOM, CSS to CSSOM, render tree, layout, paint. **Draw** these as connected boxes.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="1. Web server and HTTP" permalink="/pyq/web-technology/1-web-server-and-http" isNext={false} />
<PaginatorNavLink subLabel="Next" title="3. HTML" permalink="/pyq/web-technology/3-html" isNext={true} />
</nav>
