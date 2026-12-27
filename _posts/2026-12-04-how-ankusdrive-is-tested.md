---
layout: "post"
title: "How AnkusDrive is tested"
tag: "How it's tested"
kind: "pinned"
updated: 2026-12-27
teaser: "Going public made our own build machines unsafe for fork PRs, and agent pass rates could slip unnoticed. Seven CI lanes now cover both."
need: "Taking the repo public (#303) meant pull requests from forks would run on our own build machines, so every lane had to move to GitHub-hosted runners that hold no keys. And a change to the renderer or to a tool's description could quietly lower how often agents succeed with no lane noticing (#517), so the paid evals had to run on a schedule."
links:
  - text: "Workflows"
    url: "https://github.com/gchen19/AnkusDrive/tree/main/.github/workflows"
  - text: "RELIABILITY.md"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/tests/RELIABILITY.md"
---

An agent that drives CAD can fail in ways a unit test never sees, so AnkusDrive is tested in layers, and every layer runs on GitHub-hosted runners in the public repo.

<p><b>Fast checks</b> run on every push and pull request without installing FreeCAD. They catch the codebase's most common slip, a worker command and its MCP tool drifting apart, and give a pull request a signal in about a minute.</p>

<p><b>The full suite</b> then runs on Linux and on Windows for every push to main and every pull request, fork pull requests included. Windows is provisioned the way a user installs it: the portable FreeCAD, then the project's own solver installer. A separate lane installs FreeCAD 1.1 from conda-forge daily to catch upstream build drift.</p>

<p><b>Heavy solves</b>, the live OpenFOAM, Elmer, openEMS, Bempp, YADE, preCICE and SU2 cases, take minutes each, so they run daily and whenever solver code changes. Their cheap analytic-oracle halves still run on every push. Since 0.8.0 the same lane also asks the solver tools <a href="https://github.com/gchen19/AnkusDrive/tree/main/tests/solver_bench">off-textbook questions</a> with independent references, because the textbook cases had missed <a href="/blog/2026/12/27/ankusdrive-0-8-0/">a lot of wrong answers</a>.</p>

<p><b>Paid evals</b> run every Monday against the Anthropic API. They ask the questions pixel tests can't: when a render goes back to the model, can it say what it is looking at, and does each tool's description make Claude pick it?</p>

<p><b>An agent review</b> comments on every pull request. It's advisory only: it can't approve or merge, and merging stays a maintainer's call.</p>
