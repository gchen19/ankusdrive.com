---
title: "Which FreeCAD MCP server should I use?"
description: "A dated comparison of three FreeCAD MCP servers, checked in each project's own repo, with when to pick each one."
answer: "Use neka-nat's <a href='https://github.com/neka-nat/freecad-mcp'>freecad-mcp</a> if you want to watch Claude work inside the FreeCAD window. Use Sean P. Kane's <a href='https://github.com/spkane/freecad-addon-robust-mcp-server'>Robust MCP Server</a> if you want that plus CNC toolpaths and approval prompts. Use AnkusDrive if you want FEM, drawings and checks, or no FreeCAD window at all. We make AnkusDrive, so check our reading against the other two projects' own pages."
order: 2
version: "0.8.0"
checked: 2026-12-27
credits:
  - "[freecad-mcp](https://github.com/neka-nat/freecad-mcp) is by [neka-nat](https://github.com/neka-nat) and its contributors, under the MIT license."
  - "The [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) is by [Sean P. Kane](https://github.com/spkane) and its contributors, under the Apache-2.0 and MIT licenses."
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL."
  - "[CalculiX](https://www.calculix.de/) is by Guido Dhondt, who wrote the solver used here, and Klaus Wittig."
---

[Glama's directory](https://glama.ai/mcp/servers/integrations/freecad) lists dozens of FreeCAD MCP servers. These three are the ones we'd compare first. The AnkusDrive column was checked on 0.8.0 on 27 December 2026. The star counts and the other two columns come from each project's own repo on 21 December 2026. Both other projects have had a small release since (0.1.35 and 0.8.2) that we haven't gone through. We read their docs and code but didn't run them.

neka-nat's [freecad-mcp](https://github.com/neka-nat/freecad-mcp) is the oldest of the three, from March 2025, and Sean P. Kane's project [credits it](https://github.com/spkane/freecad-addon-robust-mcp-server#acknowledgements) for the design of its connection to FreeCAD.

<div class="scroll wide" markdown="1">

| | [freecad-mcp](https://github.com/neka-nat/freecad-mcp) by [neka-nat](https://github.com/neka-nat) | [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) by [Sean P. Kane](https://github.com/spkane) | [AnkusDrive](https://github.com/gchen19/AnkusDrive) (ours) |
|---|---|---|---|
| **Version** | 0.1.34 | 0.8.1 | 0.8.0 |
| **GitHub stars** | About 3,800 | About 300 | 20 |
| **How it reaches FreeCAD** | Addon inside the open FreeCAD window | Workbench inside FreeCAD, paired with the server | Starts FreeCAD's command-line program itself |
| **Needs the FreeCAD window** | Yes, except for headless scripts | No, but screenshots do | No, and it can't show its work in an open window |
| **Tools** | 22, including ones that run Python | 150+, Python off by default | 294, Python off by default |
| **FEM** | Runs CalculiX on an analysis and returns a summary | No FEM tools listed | 19 FEM tools, with thermal, modal, buckling, contact and bolt preload |
| **Drawings** | Through Python | None listed | Dimensioned TechDraw pages, with a completeness check |
| **CNC toolpaths** | Through Python | 23 CAM tools | Machining time and cost estimates only |
| **FreeCAD versions** | Setup paths for 1.0 and 1.1 | 1.0.2 or newer | 1.1.x and 26.3 |
| **License** | MIT | Apache-2.0 and MIT | Apache-2.0 |

</div>

## Pick neka-nat's [freecad-mcp](https://github.com/neka-nat/freecad-mcp) if

- you want to see the model change on screen and work on it by hand between prompts
- you're happy for Claude to write FreeCAD Python for anything the tools don't cover
- you want the one that far more people use, going by its GitHub stars

It has a restricted mode that turns Python off. Every tool that changes the model can return a screenshot, and `--only-text-feedback` stops that if it uses too many tokens.

## Pick Sean P. Kane's [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) if

- you want to work in the FreeCAD window but approve Python and file access in a FreeCAD dialog first
- you need toolpaths and G-code
- you're on FreeCAD 1.0.2 or later in the 1.0 series, which AnkusDrive doesn't support

## Pick AnkusDrive if

- the result has to be checked: stress against a limit, a drawing against what the shop needs, a part against its volume and clearances
- you want it to run with no FreeCAD window, on a server, in CI or with several agents at once
- you want a record of every step that rebuilds the part

Its weak points: it's the newest of the three and has far fewer users. It's still alpha, so a minor release can break things. You can't watch it work in FreeCAD; you get rendered pictures and open the saved file afterwards. Its full tool list is also large, about 114k tokens, so [load only the families you need](/#install).

## Try the same prompt on each

This prompt is small, and the right answer is known: 23,049.7 mm³. AnkusDrive can run next to either of the others. Those two share a command name and a default port, so try them one at a time.

> Create a 60 × 40 × 10 mm plate with four 5.5 mm through-holes, each centered 5 mm in from the nearest two edges. Confirm it is one watertight solid and tell me its volume.

If you use Fusion or Onshape, look at their own tools before any of these: [Autodesk](https://www.autodesk.com/products/fusion-360/blog/how-to-improve-your-fusion-workflow-with-the-claude-desktop-connector/) has a Claude connector for Fusion, and [Onshape](https://www.onshape.com/en/resource-center/tech-tips/connect-featurescript-mcp-server-claude-code) has an MCP server for writing custom features.
