# Boxes: (page, left, top, right, bottom) on a 1308x924 two-page view.
from .basic_electronics import q
NAME, SLUG, CODE = "Web Technology", "web-technology", "112SB"

def L(p, t, b): return (p, 80, t, 620, b)

CHAPTERS = [
("1. Web server and HTTP", [("HTTP protocol, requests and responses", 4, [
q("S26","1(b)",4,(1,725,590,1262,656), """
**HTTP** is the request-response protocol between a client (browser) and a server. The client connects, sends a request, the server sends a response. It is **stateless**.

| GET | POST |
|---|---|
| Data in the URL | Data in the body |
| Can be bookmarked and cached | Not bookmarked or cached |
| Limited length | Large data and files |
| `search?q=web` | a login form |

**Request:** request line (method, path, version), headers, blank line, body.
**Response:** status line (`HTTP/1.1 200 OK`), headers, blank line, body.

```http
GET /index.html HTTP/1.1
Host: example.com
```""")])]),

("2. Web design", [
("Web design issues", 3, [
q("S25","2(a) OR",4,(2,65,149,620,200), """
- **Page layout:** arrange header, navigation, content and footer consistently; keep enough white space; work on small screens.
- **Linking:** use clear link text, consistent menus, a way back home and no broken links. Links can be internal, external or anchors.
- **Sitemap:** a plan or page listing all pages and how they connect. It helps visitors find pages and helps search engines index them."""),
q("S26","2(a) OR",4,(2,65,121,620,156), """
**Web design** is planning the look, layout, content and navigation of a website.

**Main issues:**
1. Browser and operating system compatibility.
2. Screen size (responsive layout).
3. Bandwidth and loading speed.
4. Page layout, colour and fonts.
5. Navigation, linking and sitemap.
6. Readable content and accessibility.""")]),
("Web browser architecture", 4, [
q("S25","2(b)",4,(2,65,199,620,227), """
| Part | Job |
|---|---|
| User interface | Address bar, buttons, tabs |
| Browser engine | Passes actions between interface and renderer |
| Rendering engine | Parses HTML and CSS and draws the page |
| Networking | Sends HTTP requests |
| JavaScript engine | Runs scripts |
| UI backend | Draws basic widgets |
| Data storage | Cookies, cache, local storage |

**Flow:** URL, request, HTML to DOM, CSS to CSSOM, render tree, layout, paint. **Draw** these as connected boxes.""")])]),

("3. HTML", [
("Tags: tables, lists, images, fonts and footer", 4, [
q("S25","1(a)",7,(1,725,370,1262,619), """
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
```"""),
q("S26","1(a)",7,(1,725,362,1262,582), """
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
```""")]),
("Document structure and DOCTYPE", 3, [
q("S25","2(a)",4,(2,65,105,620,139), """
`<!DOCTYPE>` is a declaration on the first line that tells the browser which HTML version the page uses, so it renders in standards mode.

**Types:**
- HTML5: `<!DOCTYPE html>`
- HTML 4.01: Strict, Transitional, Frameset
- XHTML 1.0: Strict, Transitional, Frameset (and XHTML 1.1)"""),
q("S26","2(a)",4,(2,65,61,620,113), """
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
- `<body>`: everything the visitor sees.""")])]),

("4. HTML5", [("HTML5 features", 4, [
q("S25","1(b)",4,(1,725,618,1262,652), """
1. Semantic tags: `header`, `nav`, `section`, `article`, `footer`.
2. `audio` and `video` without plugins.
3. `canvas` and SVG drawing.
4. New input types (email, date, range) and built-in validation.
5. Local storage and session storage.
6. Geolocation, drag and drop, web workers, offline support.
7. Simple `<!DOCTYPE html>`."""),
q("S26","2(c)",7,(2,65,197,620,279), """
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
```""")])]),

("5. Style sheets (CSS)", [
("Inline, internal and external CSS", 3, [
q("S25","1(c) OR",4,(2,65,59,620,111), """
```html
<p style="color: red;">Inline</p>
<style> p { color: red; } </style>              <!-- internal -->
<link rel="stylesheet" href="style.css">        <!-- external -->
```
**External CSS is more efficient:** one file styles every page, the browser caches it, pages are smaller and one edit changes the whole site. Inline CSS repeats on each element and is hard to maintain."""),
q("S26","1(c) OR",4,(1,725,727,1262,810), """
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
```""")]),
("Box model", 3, [
q("S25","4(b)",4,(2,65,799,620,836), """
From inside out: **content, padding, border, margin**. Draw four nested boxes.

```css
div { width: 200px; padding: 10px; border: 2px solid; margin: 20px; }
```
By default the visible width is $200 + 2(10) + 2(2) = 224$ px, plus 20 px margin on each side. With `box-sizing: border-box`, the 200 px includes padding and border. So the box model decides element size and spacing."""),
q("S26","2(b)",4,(2,65,168,620,190), """
Every element is a box: **content** (text or image), **padding** (space inside the border), **border**, and **margin** (space outside). Total width = width + left and right padding, border and margin. `box-sizing: border-box` keeps padding and border inside the width.""")]),
("Text alignment and backgrounds", 2, [
q("S26","4(b)",4,(2,65,764,620,815), """
**Answer:** four main text alignments with `text-align`: **left, right, center, justify**.

Background image repetition is controlled by **`background-repeat`**: `repeat` (default), `repeat-x`, `repeat-y`, `no-repeat`.""")])]),

("6. JavaScript and DHTML", [
("Events and DHTML", 5, [
q("S25","3(b)",4,(2,65,537,620,572), """
`onmouseover` fires when the pointer enters an element and `onmouseout` when it leaves. JavaScript changes `element.style` inside the handler.

```html
<p id="t" onmouseover="this.style.color='red'; this.style.fontSize='24px';"
          onmouseout="this.style.color='black'; this.style.fontSize='16px';">Hover me</p>
```"""),
q("S25","4(c) OR",7,(2,760,163,1262,206), """
**DHTML** is HTML, CSS, JavaScript and the DOM used together to change a page **after** it loads. Plain HTML is static. HTML gives structure, CSS gives style, JavaScript reacts to events and changes both through the DOM.

```html
<p id="m">Hello</p>
<button onclick="var p=document.getElementById('m');
  p.innerHTML='Changed!'; p.style.color='blue';">Change</button>
```"""),
q("S26","4(a)",4,(2,65,732,620,764), """
**onclick** (mouse click) and **onkeyup** (key released):

```html
<button onclick="alert('Clicked')">Click</button>
<input onkeyup="document.getElementById('o').innerHTML=this.value">
<p id="o"></p>
```
Others: `onload`, `onchange`, `onsubmit`, `onmouseover`."""),
q("S26","4(c) OR",7,(2,775,182,1262,277), """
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
```""")]),
("Forms, validation and programs", 7, [
q("S25","2(c)",7,(2,65,227,620,436), """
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
```"""),
q("S25","3(c)",7,(2,65,572,620,773), """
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
```"""),
q("S25","4(a)",4,(2,65,766,620,803), """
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
```"""),
q("S25","4(c)",7,(2,760,59,1262,130), """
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
```"""),
q("S26","3(c)",7,(2,65,443,620,708), """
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
```"""),
q("S26","4(c)",7,(2,775,62,1262,169), """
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
```""")])]),

("7. XML", [
("XML basics: XML vs HTML", 2, [
q("S25","3(a)",4,(2,65,503,620,536), """
| XML | HTML |
|---|---|
| Stores and carries data | Displays data |
| You define the tags | Fixed tags |
| Case sensitive | Not case sensitive |
| Every tag must close | Some can be left open |
| Strict: errors stop parsing | Browser forgives errors |""")]),
("DTD and XML Schema", 6, [
q("S25","1(c)",4,(1,725,652,1262,848), """
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE LIBRARY SYSTEM "library.dtd">
<LIBRARY>
  <BOOK ISBN="978-0131103627" PUBLISHED="1988">
    <TITLE>The C Programming Language</TITLE>
    <AUTHOR>Kernighan and Ritchie</AUTHOR>
    <SUMMARY>A classic introduction to C.</SUMMARY>
  </BOOK>
</LIBRARY>
```
Save the given element and attribute rules in `library.dtd`. `ISBN` is required; `PUBLISHED` is optional."""),
q("S26","1(c)",4,(1,725,667,1262,716), """
**employee.xsd**
```xml
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="Employee">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="Name" type="xs:string"/>
        <xs:element name="Department" type="xs:string"/>
        <xs:element name="Designation" type="xs:string"/>
        <xs:element name="Salary" type="xs:decimal"/>
        <xs:element name="Email" type="xs:string"/>
      </xs:sequence>
      <xs:attribute name="ID" type="xs:string" use="required"/>
    </xs:complexType>
  </xs:element>
</xs:schema>
```
**employee.xml**
```xml
<Employee ID="E01"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:noNamespaceSchemaLocation="employee.xsd">
  <Name>Asha Patel</Name>
  <Department>IT</Department>
  <Designation>Developer</Designation>
  <Salary>45000</Salary>
  <Email>asha@example.com</Email>
</Employee>
```"""),
q("S26","3(a)",4,(2,65,364,620,397), """
| DTD | XML Schema (XSD) |
|---|---|
| Its own syntax | Written in XML |
| Very few data types | Many types (string, int, date) |
| No namespaces | Supports namespaces |
| Limited counts (`?`, `*`, `+`) | Exact `minOccurs`, `maxOccurs` |
| Simpler | More powerful |"""),
q("S26","3(b)",4,(2,65,398,620,448), """
```xml
<?xml version="1.0"?>
<!DOCTYPE student [
  <!ELEMENT student (name, rollno, course)>
  <!ELEMENT name (#PCDATA)>
  <!ELEMENT rollno (#PCDATA)>
  <!ELEMENT course (#PCDATA)>
]>
<student>
  <name>Ravi</name>
  <rollno>IT001</rollno>
  <course>B.Tech IT</course>
</student>
```""")])])]
