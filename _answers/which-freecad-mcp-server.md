---
title: "Which FreeCAD MCP server should I use?"
description: "A dated comparison of three FreeCAD MCP servers, checked in each project's own repo: neka-nat's freecad-mcp, the Robust MCP Server and AnkusDrive."
answer: "Use neka-nat's freecad-mcp if you want to watch Claude work inside the FreeCAD window. Use the Robust MCP Server if you want that plus CNC toolpaths and approval prompts. Use AnkusDrive if you want FEM, drawings and checks, or no FreeCAD window at all. We make AnkusDrive, so check our reading against the linked repos."
order: 2
version: "0.6.0"
checked: 2026-12-21
---

There are dozens of FreeCAD MCP servers. These three are the ones we'd compare first. Every entry comes from the project's own repo on 21 December 2026.

<div class="scroll wide" markdown="1">

| | [freecad-mcp](https://github.com/neka-nat/freecad-mcp) (neka-nat) | [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) (spkane) | [AnkusDrive](https://github.com/gchen19/AnkusDrive) (ours) |
|---|---|---|---|
| **Version** | 0.1.34 | 0.8.1 | 0.6.0 |
| **How it reaches FreeCAD** | Addon inside the open FreeCAD window | Workbench inside FreeCAD, paired with the server | Starts FreeCAD's command-line program itself |
| **Needs the FreeCAD window** | Yes, except for headless scripts | No, but screenshots do | No, and it can't show its work in an open window |
| **Tools** | 22, including ones that run Python | 150+, Python off by default | 287, Python off by default |
| **FEM** | Runs CalculiX on an analysis and returns a summary | No FEM tools listed | 19 FEM tools, with thermal, modal and buckling |
| **Drawings** | Through Python | None listed | Dimensioned TechDraw pages, with a completeness check |
| **CNC toolpaths** | Through Python | 23 CAM tools | Machining time and cost estimates only |
| **FreeCAD versions** | Setup paths for 1.0 and 1.1 | 1.0.2 or newer | 1.1.x and 26.3 |
| **License** | MIT | Apache-2.0 and MIT | Apache-2.0 |

</div>

## Pick freecad-mcp if

- you want to see the model change on screen and work on it by hand between prompts
- you're happy for Claude to write FreeCAD Python for anything the tools don't cover
- you want the one with the most users: it has over 3,000 GitHub stars, far more than the other two

It has a restricted mode that turns Python off. Every tool that changes the model can return a screenshot, and `--only-text-feedback` stops that if it uses too many tokens.

## Pick the Robust MCP Server if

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
