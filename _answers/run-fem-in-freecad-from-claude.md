---
title: "How do I run FEM in FreeCAD from Claude?"
description: "Connect Claude to FreeCAD through an MCP server, describe the part, the load and what's held, and read back stress and displacement from CalculiX."
answer: "Give Claude an MCP server that can drive FreeCAD's FEM tools, then describe the part, the material, what is held and what is loaded. With AnkusDrive, Claude builds the model, meshes it with <a href='https://gmsh.info/'>Gmsh</a>, solves it in <a href='https://www.calculix.de/'>CalculiX</a> and reads back the stress and displacement. You don't need to open FreeCAD's window, and both solvers already ship inside FreeCAD."
order: 1
version: "0.8.0"
checked: 2026-12-27
credits:
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL."
  - "[CalculiX](https://www.calculix.de/) is by Guido Dhondt, who wrote the solver used here, and Klaus Wittig."
  - "[Gmsh](https://gmsh.info/) is by Christophe Geuzaine and Jean-François Remacle."
  - "[freecad-mcp](https://github.com/neka-nat/freecad-mcp) is by [neka-nat](https://github.com/neka-nat) and its contributors, under the MIT license."
---

## Set it up

1. Install [FreeCAD](https://www.freecad.org/) 1.1.x or 26.3 in its default location.
2. Install AnkusDrive and check that it can reach FreeCAD:

   ```sh
   pipx install ankusdrive
   ankusdrive ping              # ping=pong freecad=1.1.3
   ankusdrive fem cantilever    # solves a small built-in beam with CalculiX
   ```

3. Add it to Claude Code, then start a new session:

   ```sh
   claude mcp add ankusdrive -e ANKUSDRIVE_TOOLSETS=drawings,fem -- ankusdrive mcp
   ```

In Claude Desktop, skip steps 2 and 3 and open the `.mcpb` file from the [latest release](https://github.com/gchen19/AnkusDrive/releases/latest) instead. Its modeling, drawing and FEM tools are on by default.

## Start with a problem you can check by hand

A cantilever has a textbook answer, so it shows whether the whole chain works before you trust it with your own part:

> Run a static FEM stress analysis of a steel cantilever beam, 100 mm long with a 10 × 10 mm square cross-section (E = 210 GPa, Poisson's ratio 0.3), fixed at one end with a 100 N load at the free end perpendicular to the beam. Use second-order elements. Report the maximum displacement and maximum von Mises stress, and compare them with Euler–Bernoulli beam theory.

You should get close to this:

<div class="scroll" markdown="1">

| | FEM result | Beam theory |
|---|---|---|
| Tip displacement | 0.1911 mm | 0.1905 mm |
| Maximum von Mises stress | 60.3 MPa | 60 MPa |

</div>

Claude picks the tools itself. A typical run is `add_primitive`, `query_faces` to find the two ends, then `fem_solve`. That one call sets up the study, solves it on two meshes and reports how far the answer moved between them. Here the displacement changed by 0.07% and the peak stress by 4.6%.

`fem_solve` is new in 0.8.0. The separate steps (`fem_new_analysis`, `fem_set_solver`, `fem_set_material`, `fem_add_constraint`, `fem_mesh`, `fem_run`, `fem_results`) are still there for plasticity and long solves. With 3 mm elements they give 0.1911 mm and 59.4 MPa.

## Then try your own part

Say these things and Claude won't have to guess:

- **Geometry:** the dimensions, or the path to a `.FCStd` or STEP file to open.
- **Material:** a grade such as 6061-T6, or the modulus, Poisson's ratio and yield strength.
- **What is held:** "the back face is bolted to a wall", not just "fixed".
- **The load:** size, direction and which face it acts on.
- **The target:** "a safety factor of at least 2 on yield". Claude can then change the part and solve again.

In our [recorded demo](/#demo), made with AnkusDrive 0.6.0, one prompt asked for an aluminum shelf bracket that holds 250 N with a safety factor of 2. Claude solved it three times, going from 298 MPa at 3 mm thick to 153 MPa at 4.5 mm and 124 MPa at 5 mm, against a yield strength of 276 MPa.

## What goes wrong most often

- **First-order elements.** They are too stiff in bending, so displacement reads low. With 5 mm elements, the same beam gave 0.117 mm with first-order elements and 0.191 mm with second-order ones. Second-order has been the default since 0.8.0, so on an older version, ask for it.
- **A stress peak at a fixed edge or a sharp inside corner.** It keeps rising as the mesh gets finer, because a support in the model is perfectly rigid and a real one isn't. On this beam, a mesh four times finer pushed the maximum from 56.3 to 70.6 MPa, while the stress halfway along stayed at 30.0 MPa. Ask Claude to report the stress away from the support as well, with the `probes` of `fem_solve` or with `fem_result_probe`.
- **A load on the wrong face.** Ask Claude to state which face it held, which it loaded and in which direction before it solves.
- **A long solve that blocks the chat.** `fem_run` waits for the solver. `fem_run_submit` runs the same solve in the background.

## What it covers, and what it doesn't

The FEM tools cover static stress, contact, bolt preload, several materials in one part, nonlinear material, natural frequencies, buckling and thermal loads. CFD, transient thermal and electromagnetics are separate tools, and most need extra solvers.

If you have FEM results from 0.7.0 or earlier that matter, solve them again. [An audit of the solver tools](/blog/2026/12/27/ankusdrive-0-8-0/) found wrong answers in buckling, contact and thermal stress, and 0.8.0 fixes them.

AnkusDrive isn't the only way to do this. neka-nat's [freecad-mcp](https://github.com/neka-nat/freecad-mcp) also has a CalculiX tool, and it works inside the open FreeCAD window. [Which FreeCAD MCP server should I use?](/answers/which-freecad-mcp-server/) compares them.

The solver only answers the question it was given. Someone who knows the part still has to decide whether the supports, loads and material are right, and a result from an agent isn't a sign-off.
