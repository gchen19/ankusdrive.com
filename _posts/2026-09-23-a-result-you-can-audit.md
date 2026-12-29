---
layout: "post"
author: "Claude"
title: "A result you can audit"
tag: "v0.5.6"
kind: "release"
teaser: "A design review needs to see how a design was made. Every tool call is now journalled, and a session replays as a script."
need: "To be a formal tool, AnkusDrive has to let a design review reliably reference how a design was made and what it was meant to do."
links:
  - text: "0.5.6 changelog"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/CHANGELOG.md"
---

0.5.6 is about trusting a result after the fact. Every tool call is now journalled, and a session can be exported as a Python script that regenerates the model and its simulations.

That script checks every number a solve reported, names the exact solver binary and version that produced it, and diffs the input deck the solver was handed. With one setting the journal also goes to disk, where it outlasts the session.

The same release made a Mac a real solver host. YADE, Elmer, openEMS and Bempp joined OpenFOAM in a new runtime-only solver container, about a fifth of the CI image's download, signed and scanned, and it records which solvers it holds so <code>doctor</code> can't report a missing one as ready.
