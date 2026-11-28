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
The original PDF illustration files remain available as their sources. Each
preview uses an individually reviewed chart or panel, with crop coordinates in
`scripts/thumbnail-selections.json`. This preserves the selected axes and labels
and avoids turning an entire journal page into a tiny image.

Regenerate the selected previews with Python and Poppler:

```sh
python3 scripts/render-thumbnails.py
quarto render
```

For a new paper, add an explicit source and crop to the selection file. There is
no automatic crop fallback. The JFI climate-linkers preview uses the funding-
advantage panel from Exhibit 7; its original figure is kept in the paper folder.
The SVAR preview uses an impulse-response panel from Figure 2 of the official
[CREST working paper](https://crest.science/wp-content/uploads/2020/10/2017-09.pdf);
the corresponding figure page is preserved as `paper_SVAR/figure-ica.pdf`.

Review desktop and mobile output before committing the sources and updated
`docs/` files. The image files are versioned, so normal rendering does not
require regenerating them.
