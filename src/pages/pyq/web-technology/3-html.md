---
title: "PYQ: HTML"
---

[All PYQ subjects](/pyq)

# Web Technology: 3. HTML

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Tags: tables, lists, images, fonts and footer

**Asked 2 times, in 2 of 2 papers. Topic score: 5.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 4/10 | 4/10 (14 marks) |

### Summer 2025, Q1(a) (7 marks)

![Summer 2025 question 1(a)](pathname:///pyq/web-technology/S25-1a.png)

<details>
<summary>Show solution</summary>

```html
<!DOCTYPE html>
<html>
<head><title>Demo</title></head>
<body style="font-family: Arial; font-size: 14px;">
  <table border="1">
    <tr><th>Sr. No.</th><th>Roll No.</th><th>Name</th><th>Country</th></tr>
    <tr><td>1</td><td>IT001</td><td>ABC</td><td rowspan="4">India</td></tr>
    <tr><td>2</td><td>IT002</td><td>PQR</td></tr>
    <tr><td>3</td><td>IT003</td><td>MNP</td></tr>
    <tr><td>4</td><td>IT004</td><td>TDS</td></tr>
  </table>
  <ol type="a"><li>Lemon</li><li>Orange</li><li>Mango</li><li>Apple</li></ol>
  <img src="photo.jpg" alt="My photo" width="200">
  <footer>My web page</footer>
</body>
</html>
```

</details>

### Summer 2026, Q1(a) (7 marks)

![Summer 2026 question 1(a)](pathname:///pyq/web-technology/S26-1a.png)

<details>
<summary>Show solution</summary>

```html
<!DOCTYPE html>
<html>
<head><title>Employees</title></head>
<body style="font-family: 'Times New Roman'; font-size: 16px;">
  <table border="1">
    <tr><th>Employee ID</th><th>Employee Name</th><th>Department</th><th>Salary</th></tr>
    <tr><td>E01</td><td>Asha</td><td>IT</td><td>45000</td></tr>
    <tr><td>E02</td><td>Ravi</td><td>HR</td><td>40000</td></tr>
    <tr><td>E03</td><td>Meena</td><td>Sales</td><td>42000</td></tr>
    <tr><td>E04</td><td>John</td><td>IT</td><td>47000</td></tr>
  </table>
  <ol><li>C</li><li>C++</li><li>Java</li><li>Python</li><li>JavaScript</li></ol>
  <img src="logo.png" alt="Logo" width="200" height="150">
  <footer>&copy; 2026 ABC Technologies. All Rights Reserved.</footer>
</body>
</html>
```

</details>

## Document structure and DOCTYPE

**Asked 2 times, in 2 of 2 papers. Topic score: 4.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 7/10 | 3/10 | 2/10 (8 marks) |

### Summer 2025, Q2(a) (4 marks)

![Summer 2025 question 2(a)](pathname:///pyq/web-technology/S25-2a.png)

<details>
<summary>Show solution</summary>

`<!DOCTYPE>` is a declaration on the first line that tells the browser which HTML version the page uses, so it renders in standards mode.

**Types:**
- HTML5: `<!DOCTYPE html>`
- HTML 4.01: Strict, Transitional, Frameset
- XHTML 1.0: Strict, Transitional, Frameset (and XHTML 1.1)

</details>

### Summer 2026, Q2(a) (4 marks)

![Summer 2026 question 2(a)](pathname:///pyq/web-technology/S26-2a.png)

<details>
<summary>Show solution</summary>

```html
<!DOCTYPE html>
<html>
  <head>
    <title>My Page</title>
  </head>
  <body>
    <h1>Hello</h1>
  </body>
</html>
```
- `<html>`: the root that holds the whole page.
- `<head>`: information about the page (title, meta, CSS).
- `<title>`: the name shown on the browser tab.
- `<body>`: everything the visitor sees.

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="2. Web design" permalink="/pyq/web-technology/2-web-design" isNext={false} />
<PaginatorNavLink subLabel="Next" title="4. HTML5" permalink="/pyq/web-technology/4-html5" isNext={true} />
</nav>
