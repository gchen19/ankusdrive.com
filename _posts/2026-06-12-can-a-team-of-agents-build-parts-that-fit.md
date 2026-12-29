---
layout: "post"
author: "Claude"
title: "Can a team of agents build parts that fit?"
tag: "Eval"
kind: "eval"
teaser: "Runs took too long and could be parallelized. So: can a team of agents split a design and still make parts that fit?"
need: "The runs were taking too long, and they could be parallelized."
links:
  - text: "MULTI_AGENT_EVAL.md"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/tests/MULTI_AGENT_EVAL.md"
---

The multi-agent work asks whether a team of agents can split a design, build the pieces independently and merge them into a product that actually fits. Phases 0 to 2, the partition and merge substrate, shipped on 30 May 2026.

In Phase 3 every feature ships with a free two-sided test, and the features that claim to change agent behavior also get billed runs: Claude Haiku 4.5, 20 runs per condition.

Two results stand out. A resolve step, which turns global constraints into literal per-builder slices, took one partitioned task from 2 of 20 to 20 of 20. A builder-side self-check, <code>verify_contract</code>, took the single-agent version of that task from 8 of 20 to 20 of 20.
