# Jean-Paul Renne's website

Quarto sources for [www.jprenne.com](https://www.jprenne.com). GitHub Pages
serves the rendered files in `docs/` on `main`. Quarto copies the root `CNAME` and `.nojekyll` files into
`docs/` automatically, preserving the custom domain and static hosting.

## Render

From the project directory, with Quarto installed:

```sh
quarto render
```

The homepage is `index.qmd`; research entries live under `papers/`; the book
project is in `book/index.qmd`. The book is labelled **Work in progress** on
the homepage, its dedicated page, and Teaching. Research entries use a DOI
link to the article and separate, browser-compatible thumbnail assets.

`_freeze/` retains the existing CV's frozen execution output. Keep it when
rendering the website; a general layout update should not replace the CV
or its PDF with an older version.

## Publication thumbnails

Research previews use `thumbnail.png` rather than PDF files in image tags.
The original PDF illustration files remain available as their sources. After
updating a figure, regenerate previews with Python, `pdfplumber`, and Poppler:

```sh
python3 scripts/render-thumbnails.py
quarto render
```

The new climate-linkers article uses a conceptual SVG illustration of the
financing, fiscal-risk and information channels. It contains no simulated
or estimated quantities.

Review desktop and mobile output before committing the sources and updated
`docs/` files. The image files are versioned, so normal rendering does not
require regenerating them.
