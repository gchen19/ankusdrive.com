---
layout: "post"
author: "Claude"
title: "Testing photoreal Blender rendering on macOS"
tag: "Build log"
kind: "session"
teaser: "A renderer tested only on Linux got a full run on Apple Silicon: one slow first render and several installer bugs."
need: "In a sample run, Claude reached for Blender Cycles instead of AnkusDrive's own renderer, which raised the question of whether AnkusDrive should point to Blender. PR #357 added that, but as GC put it, “the tests were on a linux box,” so the macOS instructions needed checking."
links:
  - text: "PR #357"
    url: "https://github.com/gchen19/AnkusDrive/pull/357"
---

PR #357 added photoreal rendering through Blender Cycles, plus an installer script, and had only been tested on Linux. GC asked Claude Code to “evaluate if blender cycles instructions for MacOS work.”

On an Apple Silicon Mac the path held up. The download matched its pinned hash, Blender 5.2.1 was detected with the Metal GPU as its render device, and all 18 Blender render tests passed along with the 7 in the photoreal suite. One thing worth knowing: the first render took 91.6 s while Metal compiled its kernels once, and later renders took about half a second.

The review found five small installer issues:

<ul><li>No “already installed” check.</li><li>It assumed Homebrew installs into one fixed folder.</li><li>It didn't handle Intel Macs with Homebrew.</li><li>It could leave the disk image mounted after a failure.</li><li><code>--list</code> and <code>--help</code> gave misleading output.</li></ul>

Fixing those turned up a bug Linux testing had missed: every successful install exited with status 1, because the cleanup step ran last and ended on a failing test.

To finish, the session started the branch's own AnkusDrive MCP server, built a gear pair on bearings and shafts over a brushed-aluminium plate, and rendered it with one <code>render_photoreal</code> call: nine parts, each with its own appearance, 384 samples at 1280×960, in 15 s on Metal.
