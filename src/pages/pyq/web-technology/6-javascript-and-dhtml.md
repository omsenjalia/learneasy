---
title: "PYQ: JavaScript and DHTML"
---

[All PYQ subjects](/pyq)

# Web Technology: 6. JavaScript and DHTML

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## Forms, validation and programs

**Asked 6 times, in 2 of 2 papers. Topic score: 9.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 10/10 | 7/10 | 10/10 (39 marks) |

### Summer 2025, Q2(c) (7 marks)

![Summer 2025 question 2(c)](pathname:///pyq/web-technology/S25-2c.png)

<details>
<summary>Show solution</summary>

```html
<!DOCTYPE html>
<html><head><style>
  body { border: 2px solid; width: 420px; }
  header { text-align: center; border-bottom: 2px solid; padding: 8px; }
  .wrap { display: flex; min-height: 180px; }
  .left { width: 100px; border-right: 2px solid; padding: 10px; }
  #area { flex: 1; padding: 10px; }
</style></head>
<body>
<header>Sports Activity</header>
<div class="wrap">
  <div class="left"><button onclick="show()">Join</button></div>
  <div id="area">Add Form Here</div>
</div>
<script>
function show() {
  document.getElementById('area').innerHTML =
    '<form>Name: <input required><br>Email: <input type="email" required><br>' +
    'Sport: <select><option>Cricket</option><option>Chess</option></select><br>' +
    '<button>Register</button></form>';
}
</script>
</body></html>
```

</details>

### Summer 2025, Q3(c) (7 marks)

![Summer 2025 question 3(c)](pathname:///pyq/web-technology/S25-3c.png)

<details>
<summary>Show solution</summary>

**index.html**
```html
<label>Name</label> <input id="n"><br>
<label>Roll No</label> <input id="r"><br>
<button onclick="location.href='calculator.html'">Register</button>
```
**calculator.html**
```html
<input id="a" type="number"> <input id="b" type="number"><br>
<button onclick="calc('+')">+</button> <button onclick="calc('-')">-</button>
<button onclick="calc('*')">*</button> <button onclick="calc('/')">/</button>
<script>
function calc(op) {
  var a = Number(document.getElementById('a').value);
  var b = Number(document.getElementById('b').value);
  var r = op === '+' ? a + b : op === '-' ? a - b : op === '*' ? a * b : a / b;
  alert(a + ' ' + op + ' ' + b + ' = ' + r);
}
</script>
```

</details>

### Summer 2025, Q4(a) (4 marks)

![Summer 2025 question 4(a)](pathname:///pyq/web-technology/S25-4a.png)

<details>
<summary>Show solution</summary>

```html
<form onsubmit="return check()">
  Name: <input id="n"><br>
  Email: <input id="e"><br>
  Password: <input id="p" type="password"><br>
  <button>Register</button>
</form>
<script>
function check() {
  var n = document.getElementById('n').value.trim();
  var e = document.getElementById('e').value;
  var p = document.getElementById('p').value;
  if (n === '') { alert('Enter your name'); return false; }
  if (!/^[^@ ]+@[^@ ]+[.][a-z]+$/i.test(e)) { alert('Invalid email'); return false; }
  if (p.length < 8) { alert('Password needs 8 characters'); return false; }
  alert('Registered');
  return true;
}
</script>
```

</details>

### Summer 2025, Q4(c) (7 marks)

![Summer 2025 question 4(c)](pathname:///pyq/web-technology/S25-4c.png)

<details>
<summary>Show solution</summary>

The number of arrangements of $n$ books is $n!$.

```html
<input id="n" type="number"> <button onclick="run()">Calculate</button>
<p id="out"></p>
<script>
function run() {
  var n = Number(document.getElementById('n').value);
  if (!Number.isInteger(n) || n < 0) { alert('Enter a whole number'); return; }
  var f = 1;
  for (var i = 2; i <= n; i++) f *= i;
  document.getElementById('out').textContent = 'Arrangements: ' + f;
}
</script>
```

</details>

### Summer 2026, Q3(c) (7 marks)

![Summer 2026 question 3(c)](pathname:///pyq/web-technology/S26-3c.png)

<details>
<summary>Show solution</summary>

**index.html**
```html
<label>Username</label> <input id="u"><br>
<label>Password</label> <input id="p" type="password"><br>
<button onclick="location.href='converter.html'">Login</button>
```
**converter.html**
```html
<input id="t" type="number">
<button onclick="cf()">Celsius to Fahrenheit</button>
<button onclick="fc()">Fahrenheit to Celsius</button>
<script>
function val() { return Number(document.getElementById('t').value); }
function cf() { var c = val(); alert(c + '°C = ' + (c * 9 / 5 + 32) + '°F'); }
function fc() { var f = val(); alert(f + '°F = ' + ((f - 32) * 5 / 9).toFixed(2) + '°C'); }
</script>
```

</details>

### Summer 2026, Q4(c) (7 marks)

![Summer 2026 question 4(c)](pathname:///pyq/web-technology/S26-4c.png)

<details>
<summary>Show solution</summary>

```html
<form id="f">
  Name: <input id="n" required><br>
  Enrollment: <input id="e" required><br>
  Marks: <input id="a" type="number"> <input id="b" type="number"> <input id="c" type="number"><br>
  <button type="button" onclick="calc()">Calculate</button>
  <button type="reset" onclick="document.getElementById('out').innerHTML=''">Reset</button>
</form>
<div id="out"></div>
<script>
function v(id) { return document.getElementById(id).value; }
function calc() {
  var m = ['a','b','c'].map(function (i) { return v(i) === '' ? -1 : Number(v(i)); });
  if (!v('n') || !v('e') || m.some(function (x) { return x < 0 || x > 100; })) {
    alert('Fill every field; marks must be 0 to 100'); return;
  }
  var total = m[0] + m[1] + m[2], per = total / 3;
  var g = per >= 75 ? 'A' : per >= 60 ? 'B' : per >= 40 ? 'C' : 'F';
  var t = document.createElement('table'); t.border = 1;
  [['Name', v('n')], ['Enrollment', v('e')], ['Total', total],
   ['Percentage', per.toFixed(2)], ['Grade', g]].forEach(function (row) {
    var tr = t.insertRow();
    row.forEach(function (x) { tr.insertCell().textContent = x; });
  });
  document.getElementById('out').replaceChildren(t);
}
</script>
```

</details>

## Events and DHTML

**Asked 4 times, in 2 of 2 papers. Topic score: 6.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 5/10 | 6/10 (22 marks) |

### Summer 2025, Q3(b) (4 marks)

![Summer 2025 question 3(b)](pathname:///pyq/web-technology/S25-3b.png)

<details>
<summary>Show solution</summary>

`onmouseover` fires when the pointer enters an element and `onmouseout` when it leaves. JavaScript changes `element.style` inside the handler.

```html
<p id="t" onmouseover="this.style.color='red'; this.style.fontSize='24px';"
          onmouseout="this.style.color='black'; this.style.fontSize='16px';">Hover me</p>
```

</details>

### Summer 2025, Q4(c) OR (7 marks)

![Summer 2025 question 4(c) OR](pathname:///pyq/web-technology/S25-4cOR.png)

<details>
<summary>Show solution</summary>

**DHTML** is HTML, CSS, JavaScript and the DOM used together to change a page **after** it loads. Plain HTML is static. HTML gives structure, CSS gives style, JavaScript reacts to events and changes both through the DOM.

```html
<p id="m">Hello</p>
<button onclick="var p=document.getElementById('m');
  p.innerHTML='Changed!'; p.style.color='blue';">Change</button>
```

</details>

### Summer 2026, Q4(a) (4 marks)

![Summer 2026 question 4(a)](pathname:///pyq/web-technology/S26-4a.png)

<details>
<summary>Show solution</summary>

**onclick** (mouse click) and **onkeyup** (key released):

```html
<button onclick="alert('Clicked')">Click</button>
<input onkeyup="document.getElementById('o').innerHTML=this.value">
<p id="o"></p>
```
Others: `onload`, `onchange`, `onsubmit`, `onmouseover`.

</details>

### Summer 2026, Q4(c) OR (7 marks)

![Summer 2026 question 4(c) OR](pathname:///pyq/web-technology/S26-4cOR.png)

<details>
<summary>Show solution</summary>

**DHTML** changes a page without reloading, using HTML, CSS, JavaScript and the DOM. Features: dynamic content, dynamic styles, positioning and event handling.

```html
<!DOCTYPE html>
<html><body>
<h1 onmouseover="this.style.color='red'" onmouseout="this.style.color='black'">Heading</h1>
<p id="p">Old text</p>
<button onclick="change()">Change</button>
<script>
function change() {
  var p = document.getElementById('p');
  p.style.backgroundColor = 'yellow';
  p.style.fontStyle = 'italic';
  p.textContent = 'New text';
}
</script>
</body></html>
```

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="5. Style sheets (CSS)" permalink="/pyq/web-technology/5-style-sheets-css" isNext={false} />
<PaginatorNavLink subLabel="Next" title="7. XML" permalink="/pyq/web-technology/7-xml" isNext={true} />
</nav>
