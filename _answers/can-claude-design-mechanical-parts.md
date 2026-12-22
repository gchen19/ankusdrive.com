---
title: "Can Claude design mechanical parts in CAD?"
description: "Yes, for parts you can describe with dimensions, once Claude is connected to a CAD program. What works, what doesn't, and a prompt to try."
answer: "Yes, if you can describe the part with dimensions and Claude is connected to a CAD program. Through an MCP server such as AnkusDrive, it builds real solids in <a href='https://www.freecad.org/'>FreeCAD</a>, measures them, and saves files you can open, edit or send to a shop. It's much weaker on styled shapes and vague requests, and you still have to check the result."
order: 3
version: "0.6.0"
checked: 2026-12-21
credits:
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL."
  - "[CalculiX](https://www.calculix.de/) is by Guido Dhondt, who wrote the solver used here, and Klaus Wittig."
  - "Blender is by the [Blender Foundation](https://www.blender.org/about/) and its community."
  - "What ChatGPT and Codex can connect to comes from [OpenAI's documentation](https://learn.chatgpt.com/docs/extend/mcp.md)."
---

## What it does well

Brackets, plates, flanges, enclosures, shafts and spacers: parts where every feature has a size and a place.

We test this ourselves. AnkusDrive's test suite has six prompts of that kind, written the way a person would ask, and grades the finished geometry rather than the steps taken. On 7 December 2026, two days before 0.6.0 came out, Claude Haiku 5.5, the smallest current Claude model, passed 29 of 30 runs. The [prompts and the checks](https://github.com/gchen19/AnkusDrive/blob/v0.6.0/tests/reliability_scenarios.py) are public.

## Where it struggles

- **Loose descriptions.** "A sturdy phone stand" leaves dozens of choices to the model. Give sizes, or ask it to list its assumptions before it builds.
- **Styled and organic shapes.** FreeCAD builds solids from sketches and features, so a sculpted surface is slow work. [Blender](https://www.blender.org/) suits that better.
- **Spatial mix-ups.** Language models can put a feature on the wrong side. Name faces by what they touch ("the face against the wall"), and ask for a measurement of anything that matters.
- **Knowing what you need.** It builds what you asked for. It can't tell you that the bracket has to clear a cable you never mentioned.

## Try it

[Install AnkusDrive](/#install), then paste this into Claude:

> Create a 60 × 40 × 10 mm mounting plate with four 5.5 mm diameter through-holes (M5 clearance), each hole centered 5 mm in from the nearest two edges. Confirm the result is a single watertight solid, then tell me its volume and its mass in aluminum (density 2.70 g/cm³). Save it as a FreeCAD file and a STEP file in my Documents folder.

The right answer is 23,049.7 mm³ and 62.2 g. If you get those numbers, the holes are the right size and go all the way through.

## What you get out

- **A FreeCAD file** (`.FCStd`), with its features, that you can keep editing by hand.
- **STEP** for another CAD program or a machine shop, and **STL** for 3D printing.
- **Drawings** as DXF, and as PDF or SVG with one extra install. See [Can Claude make engineering drawings from a CAD model?](/answers/can-claude-make-engineering-drawings/)
- **Stress results** from [CalculiX](https://www.calculix.de/). See [How do I run FEM in FreeCAD from Claude?](/answers/run-fem-in-freecad-from-claude/)

## Does it work with ChatGPT, Cursor or other AI tools?

It works with any client that can start a local MCP server. That includes Claude Desktop, Claude Code, Cursor, and OpenAI's Codex CLI and ChatGPT desktop app:

```sh
codex mcp add ankusdrive --env ANKUSDRIVE_TOOLSETS=drawings,fem -- ankusdrive mcp
```

ChatGPT in the browser can't use it, because [it only connects to remote servers](https://learn.chatgpt.com/docs/extend/mcp.md) and AnkusDrive runs on your own computer.
