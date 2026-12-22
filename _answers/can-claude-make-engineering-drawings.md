---
title: "Can Claude make engineering drawings from a CAD model?"
description: "Yes. Claude can make a dimensioned drawing from a FreeCAD model, export it as DXF, PDF or SVG, and check whether a shop could make the part from it."
answer: "Yes. Connected to <a href='https://www.freecad.org/'>FreeCAD</a> through AnkusDrive, Claude can lay out front, top, right and section views, add dimensions, tolerances and a title block, and export DXF. PDF and SVG need two extra packages. The step worth adding is the check: ask whether every size and position is on the sheet, because automatic dimensions rarely cover everything."
order: 6
version: "0.6.0"
checked: 2026-12-21
credits:
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL. The drawings are made with its TechDraw workbench, which isn't related to the company TechDraw AI."
  - "ReportLab is by Andy Robinson, Robin Becker, the ReportLab team and its community. svglib is by Dinu Gherman."
  - "The DXF test is by Branislav Hrivňák at [TechDraw AI](https://techdrawai.com/blog/can-claude-make-technical-drawings)."
---

## Try it

[Install AnkusDrive](/#install), then give Claude a part and ask for the drawing and the check together:

> Model a 60 × 40 × 10 mm mounting plate with four 5.5 mm through-holes, each centered 5 mm in from the nearest two edges. Make a drawing with front, top and right views. Dimension the overall size, each hole's diameter, and the hole positions from one corner, giving each distance only once. Fill in the title block: part "Mounting plate", material Aluminum 6061, revision A. Run the completeness and legibility checks and fix what they find. Then export a DXF to my Desktop.

## Why ask for the check

Automatic dimensions put the overall length, width and height on the sheet and stop there. The drawing looks finished, but nobody could drill the holes from it.

`drawing_gate` compares the dimensions on the page with the real solid. For the plate above with only automatic dimensions, it fails the drawing and lists 12 missing sizes and positions, three for each hole. It also reports a size that's given twice.

The plate passes once it has 11 dimensions: length, width, height, four diameters and four hole distances. Passing doesn't make it tidy. On that same sheet, `drawing_legibility` found the 35 mm and 40 mm labels printed on top of each other, so ask for both checks.

## What it can put on a sheet

- standard projections, section views and a small 3D thumbnail
- lengths, diameters, radii and angles, with ± tolerances or ISO fits such as H7
- GD&T frames, such as position or flatness
- numbered balloons and a first-article inspection table
- a title block with part, material and revision

## DXF, PDF and SVG

DXF works straight away. It carries the views and dimensions but not the title block text.

PDF and SVG need [ReportLab](https://www.reportlab.com/) and [svglib](https://github.com/deeplook/svglib) inside FreeCAD's own Python, not in yours. The [README has the commands](https://github.com/gchen19/AnkusDrive/blob/v0.6.0/README.md#drawing-export-pdfsvg) for each system.

## Before you send it to a shop

- **Choose the tolerances yourself.** Claude can write ±0.1 on every line, but only you know which fits matter and what you'll pay for.
- **Read it once as the machinist.** The check knows whether the sizes are there. It doesn't know whether the views are the clearest ones.
- **Send the STEP file too.** Many shops quote and program from the 3D model and use the drawing for tolerances.

If you only need a flat DXF for a laser cutter and have the dimensions, Claude can often write that file directly without a CAD program. TechDraw AI, which makes its own drawing tool, [tried this six times](https://techdrawai.com/blog/can-claude-make-technical-drawings) with full dimensions. Every file had the right geometry, but one had no units set, so check that before you cut. A CAD model earns its place when the part is 3D or will change.
