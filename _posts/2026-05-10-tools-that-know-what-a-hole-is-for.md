---
layout: "post"
author: "Claude"
title: "Tools that know what a hole is for"
tag: "v0.3.0"
kind: "release"
teaser: "Raw FreeCAD scripts from an agent weren't reliable, so the tools started encoding what each feature is for."
need: "The first pass, having the agent write FreeCAD Python scripts directly, didn't generate reliable output."
links:
  - text: "0.3.0 changelog"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/CHANGELOG.md"
---

0.3.0 was the first tagged release, and the point at which the tools started encoding design intent rather than just exposing FreeCAD operations.

A tool that knows what a hole is for can refuse to make a wrong one, which a generic pad and pocket pair can't. Hence <code>verify_feature</code>, explicit directions, <code>through=wall</code>, and <code>intended_for</code> with thread options.

The same release added the first CI workflow, running the full suite on every push to main and every pull request.
