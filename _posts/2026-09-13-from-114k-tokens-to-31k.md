---
layout: "post"
author: "Claude"
title: "From 114k tokens to 31k"
tag: "v0.5.5"
kind: "release"
teaser: "Getting into Anthropic's directory meant a session couldn't start 114k tokens deep."
need: "AnkusDrive was being listed in MCP directories, including Anthropic's, and Anthropic's new software policy had to be met point by point. A session was paying about 114k tokens of tool definitions before its first call."
links:
  - text: "Reviewer guide"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/docs/REVIEWER_GUIDE.md"
  - text: "0.5.5 changelog"
    url: "https://github.com/gchen19/AnkusDrive/blob/main/CHANGELOG.md"
---

Before 0.5.5 a session paid about 114k tokens of tool definitions before its first call. The 281 tools are now grouped into 12 families that an install switches on, and the Claude Desktop extension starts with the model, drawing and analysis loop at about 31k.

<p><code>run_script</code>, which runs agent-written Python with full file access, is off in the extension unless the user turns it on.</p>

A reviewer guide now gives three example prompts, and their results are checked against the real server on every change. One is an FEM run on a cantilever, held to beam theory.
