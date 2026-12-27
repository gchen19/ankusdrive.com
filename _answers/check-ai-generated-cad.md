---
title: "How do I check that a CAD model made by AI is right?"
description: "Don't judge it by the picture. Six checks that catch wrong AI-made parts, from volume by hand to interference and drawings, with prompts to use."
answer: "Don't judge it by the picture. Ask for numbers that only come out right when the geometry is right: one closed solid, a volume you can work out by hand, the hole sizes and positions, clearances to the parts around it, and stress against a limit. Have a tool measure them on the model instead of asking the AI whether it's happy with its work."
order: 5
version: "0.8.0"
checked: 2026-12-27
credits:
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL. It does the measuring behind these checks."
  - "[CalculiX](https://www.calculix.de/) is by Guido Dhondt, who wrote the solver used here, and Klaus Wittig."
---

A wrong part often looks fine in a render: a hole that stops short, a cut that missed, a wall 1 mm too thin. These checks work with any CAD program. The tool names are AnkusDrive's, and you can simply ask Claude for the check in plain words.

## Six checks, cheapest first

1. **Is it one closed solid?** `check_shape` should report `watertight_solid: true` and `solids: 1`. Two solids usually means that something isn't touching.
2. **Is the volume what you'd expect?** Work it out by hand for the simple version of the part and compare it with `mass_properties`. A 60 × 40 × 10 mm plate with four 5.5 mm holes is 24,000 − 950.3 = 23,049.7 mm³. If the holes only go halfway through, it's 23,524.8 mm³ instead, a mistake that a picture from above can hide.
3. **Did each cut do something?** `verify_feature` compares the volume a feature removed with what it should have removed. It catches pockets that missed the part.
4. **Are the important dimensions right?** Ask for each hole's diameter and position, measured from the model with `list_edges` or `measure_distance`, next to the numbers you gave.
5. **Does it fit the parts around it?** In an assembly, `interference_check` lists every pair of parts that overlap and by how much. `min_clearance` gives the smallest gap between two parts, and `access_check` says whether a hex key or socket can reach each screw and turn it.
6. **Does it hold the load?** Solve a case with a known answer first, then the part. See [How do I run FEM in FreeCAD from Claude?](/answers/run-fem-in-freecad-from-claude/)

## A prompt that asks for proof

> Before you tell me it's done, check the part and show me a table: whether it is one watertight solid, its volume next to the volume you calculate by hand, and the diameter and center position of every hole measured from the model next to what I asked for. If anything differs, fix it and check again.

If you set `ANKUSDRIVE_TOOLSETS` to save context, include `assembly`, `manufacturing` and `intent` for the checks on fit, on screw access and on later edits. A plain install has them all on.

## Keep the checks when the part changes

A later edit can quietly break something that was right. `declare_intent` stores what must stay true with the part, such as staying watertight or keeping a flow path open, and `verify_intent` tests it again after each change.

`session_transcript` gives you the whole session as a script. Running it rebuilds the part and stops at the first step that comes out differently, so a colleague can check the work without the AI.

## What these checks can't tell you

They show that the model matches the request. They don't show that the request was right. If you gave the wrong bolt size, left out a load or forgot a cable, every check still passes. For anything that could hurt someone or cost real money, a qualified person should review the part, as they would for one drawn by hand.
