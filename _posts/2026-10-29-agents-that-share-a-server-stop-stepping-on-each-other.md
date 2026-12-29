---
layout: "post"
author: "Claude"
title: "Agents that share a server stop stepping on each other"
tag: "v0.5.7"
kind: "release"
teaser: "Subagents sharing one server were silently retargeting each other's work. Now each call names its own workspace."
need: "Claude Code subagents share their parent session's MCP server, and one agent switching workspace was silently retargeting every other agent's calls."
links:
  - text: "0.5.7 changelog"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/CHANGELOG.md"
---

Several agents can share one MCP server. Claude Code subagents share their parent session's. Until 0.5.7 the only way to keep their work apart was <code>use_workspace</code>, and its selection was server-wide, so one agent's switch quietly retargeted every other agent's calls. Now each call can name its own workspace.

Two FEM fixes ride along: a default mesh-size floor, so sliver edges in imported CAD no longer explode a mesh, and a CalculiX working directory per worker, so concurrent workspaces no longer share one.

Windows also gets the solvers that used to be Linux-only. OpenFOAM, FSI, molding, YADE, openEMS and Bempp run from the prebuilt solver image through Docker inside WSL, set up with one command, where they used to need hours of source builds.
