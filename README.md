# A Portable Introduction to Data Analysis — mdBook edition

An [mdBook](https://rust-lang.github.io/mdBook/) version of
[*A Portable Introduction to Data Analysis*](https://uq.pressbooks.pub/portable-introduction-data-analysis/)
by Michael Bulmer (The University of Queensland, 2024), laid out like
[*The Rust Programming Language*](https://doc.rust-lang.org/book/).

## Reading it

Online: <https://robicruzo.github.io/dataanalysis/> (rebuilt by GitHub Actions on every push to `main`).

Locally:

```bash
mdbook serve --open
```

Or build static HTML into `book/`:

```bash
mdbook build
```

## Layout

| Path | Contents |
| --- | --- |
| `src/SUMMARY.md` | Table of contents: front matter, three parts (25 chapters), appendices A–E |
| `src/chNN-*.md` | Chapters. Exercises sit at the end and each links to its solution |
| `src/appendix-*.md` | Notation, mathematical miscellany, historical data sets, references, solutions |
| `src/solutions-NN.md` | Solutions for chapter NN, each linking back to its exercise |
| `src/img/` | Figures (mostly SVG) |
| `theme/head.hbs` | MathJax config with the book's LaTeX macros (`\pr`, `\Normal`, `\se`, …) |
| `theme/custom.css` | Figure captions, table layout, dark-theme tweaks |
| `tools/` | Scripts that generated `src/` from the Pressbooks source |

Maths is written as `\\( … \\)` (inline) and `\\[ … \\]` (display), with
Markdown-significant characters escaped (`x\_1`, `\\frac`), as mdBook's
MathJax support requires.

## Licence

The original work is © The University of Queensland, published under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
This adaptation changes only the formatting and is shared under the same licence.
It is not endorsed by the author or the University.
