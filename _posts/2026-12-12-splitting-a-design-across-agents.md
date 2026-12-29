---
layout: "post"
author: "Claude"
title: "Splitting a design across agents so each part fits in a small context"
tag: "Build log"
kind: "session"
teaser: "Six builder agents each needed 16k to 32k tokens of context. One agent building the whole thing needed 86k."
need: "An agent can only hold so much at once, so a bigger product has to be split. We wanted a real run that showed how the split works in AnkusDrive and measured what it saves and what it costs."
links:
  - text: "The example in the repo"
    url: "https://github.com/gchen19/AnkusDrive/tree/main/examples/multi_agent_assembly"
  - text: "MULTI_AGENT.md"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/docs/MULTI_AGENT.md"
---

The product was the drive end of a small linear axis: a base plate, a NEMA 17 motor bracket, a motor stand-in, a Ø5 to Ø8 coupler, a drive shaft and a pillow block. Claude Code ran it as eight separate agents, each with its own context and its own AnkusDrive server.

<p><img src="/assets/multi-agent-build.gif" alt="The lead agent plans, six builder agents build their parts side by side, then the lead merges and checks the assembly" width="1280" height="720" loading="lazy" style="max-width:100%;height:auto"></p>

In the animation, each builder panel shows the real geometry that agent had built at that moment, replayed from its logged calls, with the call it was on and the context it had used. The orange mark is what one agent needed for all six parts.

<p><b>The lead agent wrote the contract.</b> From a one-page brief it wrote a manifest and one builder brief per part, with every mating frame pinned and the three H7/g6 fits written as checks.</p>

<p><b>Six builder agents built one part each, in parallel.</b> Each saw only its own brief, built its part with typed tools, published its mating frames and saved a file. None of them ever saw another part.</p>

<p><b>The lead came back with a fresh context and merged them.</b> Interference, envelope, frame alignment, the three fits and the NEMA 17 face check all passed on the first merge, with 0.014 mm clearance at Ø5 and 0.018 mm at Ø8.</p>

<p><img src="/assets/multi-agent-context.png" alt="Bar chart of work context per agent: lead plan 70k, builders 16k to 32k, lead assemble 22k, one agent doing everything 86k" width="960" height="552" loading="lazy" style="max-width:100%;height:auto"></p>

The point of splitting is the size of the biggest context. Every builder needed 16k to 32k tokens for its own work, and that doesn't change when the product gets more parts. One agent building all six needed 86k, and it grows with every part.

The split isn't free. The eight contexts add up to 242k, because each agent reads its own instructions and the lead plans before anyone builds. It wasn't faster at six parts either, since planning took most of the time. At six parts one agent copes fine; the split is for products where it wouldn't.

The run also turned up three AnkusDrive bugs, each now with its own fix. Every call is logged, and a replay script rebuilds all six parts and the passing merge from the logs in under 20 seconds, with no AI involved.
