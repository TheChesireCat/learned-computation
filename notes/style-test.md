---
title: Style test
status: not a note
---

This page only tests the layout: text, a list, inline math $\sum_{t} \alpha_t$, display math, a question box,
a responsive SVG, a table and code. It is not part of the notes and is never linked from the syllabus.

$$
S_t = \alpha_t\, S_{t-1}\,(I - \beta_t k_t k_t^\top) + \beta_t\, v_t k_t^\top
$$

::: question
A question box looks like this.
:::

<figure>
<svg viewBox="0 0 400 90" xmlns="http://www.w3.org/2000/svg" font-family="Georgia, serif" font-size="14">
<rect x="10" y="25" width="100" height="40" fill="none" stroke="#000"/><text x="60" y="50" text-anchor="middle">A</text>
<rect x="150" y="25" width="100" height="40" fill="none" stroke="#000"/><text x="200" y="50" text-anchor="middle">B</text>
<rect x="290" y="25" width="100" height="40" fill="none" stroke="#000"/><text x="340" y="50" text-anchor="middle">C</text>
<line x1="110" y1="45" x2="150" y2="45" stroke="#000"/><line x1="250" y1="45" x2="290" y2="45" stroke="#000"/>
</svg>
<figcaption>An inline SVG scales to the page width.</figcaption>
</figure>

| a | b |
|---|---|
| 1 | 2 |

```python
print("code block")
```
