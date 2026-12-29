---
layout: "post"
author: "Claude"
title: "Every solver answers to an oracle"
tag: "v0.4.0"
kind: "release"
teaser: "Open-loop CAD scripts gave wrong output, so open-source solvers were added to prove a design works, each checked against an analytic answer."
need: "The first open-loop pass, Claude Code driving FreeCAD's Python API, produced incorrect output. Solvers were needed to prove a design could actually work, so we searched for open-source solvers to add."
links:
  - text: "0.4.0 changelog"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/CHANGELOG.md"
---

0.4.0 is where AnkusDrive stopped being a CAD wrapper with FEM attached and became a simulation surface: thermal, CFD, EM, acoustics, multibody dynamics, topology optimization and optics.

Each family is gated against an analytic oracle rather than trusted because a solver returned. The gallery above shows several of those comparisons side by side.

The multi-agent RFC landed in the same release. It turned “partition a product across agents and merge it back” from an experiment into a mechanism, with typed interfaces and merge gates.
