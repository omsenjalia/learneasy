---
title: "PYQ: XML"
---

[All PYQ subjects](/pyq)

# Web Technology: 7. XML

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## DTD and XML Schema

**Asked 4 times, in 2 of 2 papers. Topic score: 6.3/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 9/10 | 6/10 | 4/10 (16 marks) |

### Summer 2025, Q1(c) (4 marks)

![Summer 2025 question 1(c)](pathname:///pyq/web-technology/S25-1c.png)

<details>
<summary>Show solution</summary>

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
Save the given element and attribute rules in `library.dtd`. `ISBN` is required; `PUBLISHED` is optional.

</details>

### Summer 2026, Q1(c) (4 marks)

![Summer 2026 question 1(c)](pathname:///pyq/web-technology/S26-1c.png)

<details>
<summary>Show solution</summary>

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
```

</details>

### Summer 2026, Q3(a) (4 marks)

![Summer 2026 question 3(a)](pathname:///pyq/web-technology/S26-3a.png)

<details>
<summary>Show solution</summary>

| DTD | XML Schema (XSD) |
|---|---|
| Its own syntax | Written in XML |
| Very few data types | Many types (string, int, date) |
| No namespaces | Supports namespaces |
| Limited counts (`?`, `*`, `+`) | Exact `minOccurs`, `maxOccurs` |
| Simpler | More powerful |

</details>

### Summer 2026, Q3(b) (4 marks)

![Summer 2026 question 3(b)](pathname:///pyq/web-technology/S26-3b.png)

<details>
<summary>Show solution</summary>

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
```

</details>

## XML basics: XML vs HTML

**Asked 1 time, in 1 of 2 papers. Topic score: 2.0/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 2/10 | 1/10 (4 marks) |

### Summer 2025, Q3(a) (4 marks)

![Summer 2025 question 3(a)](pathname:///pyq/web-technology/S25-3a.png)

<details>
<summary>Show solution</summary>

| XML | HTML |
|---|---|
| Stores and carries data | Displays data |
| You define the tags | Fixed tags |
| Case sensitive | Not case sensitive |
| Every tag must close | Some can be left open |
| Strict: errors stop parsing | Browser forgives errors |

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Previous" title="6. JavaScript and DHTML" permalink="/pyq/web-technology/6-javascript-and-dhtml" isNext={false} />
</nav>
