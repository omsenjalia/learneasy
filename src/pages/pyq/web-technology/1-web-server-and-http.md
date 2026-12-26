---
title: "PYQ: Web server and HTTP"
---

[All PYQ subjects](/pyq)

# Web Technology: 1. Web server and HTTP

Scores use these papers: Summer 2025, Summer 2026. Hardness is an AI estimate. Marks include both sides of an OR choice.

:::caution
Only 2 papers so far, so treat the scores as a rough guide.
:::

## HTTP protocol, requests and responses

**Asked 1 time, in 1 of 2 papers. Topic score: 2.7/10**

| Repeats | Hardness | Marks |
|---|---|---|
| 3/10 | 4/10 | 1/10 (4 marks) |

### Summer 2026, Q1(b) (4 marks)

![Summer 2026 question 1(b)](pathname:///pyq/web-technology/S26-1b.png)

<details>
<summary>Show solution</summary>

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
```

</details>

import PaginatorNavLink from '@theme/PaginatorNavLink';

<nav className="pagination-nav" aria-label="Web Technology chapters">
<PaginatorNavLink subLabel="Next" title="2. Web design" permalink="/pyq/web-technology/2-web-design" isNext={true} />
</nav>
