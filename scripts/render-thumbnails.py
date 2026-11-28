#!/usr/bin/env python3
"""Regenerate publication previews using individually reviewed chart selections.

Requires Python 3 and Poppler (pdftoppm). Crop coordinates are PDF points
measured from the top-left corner of the first page. Add an explicit selection
in thumbnail-selections.json for each new paper; previews are never auto-cropped.
The generated PNG files are versioned, so ordinary Quarto builds need no extra step.
"""
from pathlib import Path
import json, subprocess

root = Path(__file__).resolve().parents[1]
selections = json.loads((root / 'scripts/thumbnail-selections.json').read_text())
for name, selection in selections.items():
    folder = root / 'papers' / name
    source = folder / selection['source']
    x0, y0, x1, y1 = selection['crop']
    if not source.is_file() or not (0 <= x0 < x1 and 0 <= y0 < y1):
        raise ValueError(f'Invalid thumbnail selection: {name}')
    scale = 2
    subprocess.run([
        'pdftoppm', '-f', '1', '-l', '1', '-r', '144',
        '-x', str(round(x0 * scale)), '-y', str(round(y0 * scale)),
        '-W', str(round((x1 - x0) * scale)),
        '-H', str(round((y1 - y0) * scale)),
        '-png', '-singlefile', str(source), str(folder / 'thumbnail')
    ], check=True)
    print('Rendered', name, flush=True)
print('Refreshed', len(selections), 'publication thumbnails.')
