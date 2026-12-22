---
title: "Can an AI agent use FreeCAD without opening the window?"
description: "Yes. FreeCAD ships a command-line program, and an MCP server can drive it on a laptop, a Linux server, a container or CI with no display."
answer: "Yes. <a href='https://www.freecad.org/'>FreeCAD</a> comes with a command-line program, <code>freecadcmd</code>, that runs the same modeling, drawing and FEM code with no window. AnkusDrive starts it in the background and gives an agent typed tools on top, so it works on a laptop, a Linux server, in a container or in CI."
order: 4
version: "0.6.0"
checked: 2026-12-21
credits:
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community and is under the LGPL. <code>freecadcmd</code> is part of it."
  - "[freecad-mcp](https://github.com/neka-nat/freecad-mcp) is by [neka-nat](https://github.com/neka-nat) and its contributors, under the MIT license."
  - "The [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) is by [Sean P. Kane](https://github.com/spkane) and its contributors, under the Apache-2.0 and MIT licenses."
---

## On your own computer

Nothing special is needed. [Install FreeCAD and AnkusDrive](/#install), and the agent's work happens in the background.

## On a Linux server or in a container

Ubuntu 24.04 and later have no FreeCAD package, and the snap and flatpak versions don't work in most containers. The official AppImage does, once it's unpacked. AnkusDrive has a script that downloads it, checks its checksum, unpacks it and runs a real solve to prove it works:

```sh
git clone https://github.com/gchen19/AnkusDrive.git && cd AnkusDrive
git checkout v0.6.0
python3 -m venv .venv && .venv/bin/pip install ankusdrive
scripts/install-freecad-appimage.sh
```

It doesn't need FUSE, a display or root. The download is about 800 MB. It installs FreeCAD 1.1.3, the version AnkusDrive is tested on. [FreeCAD 1.1.4](https://github.com/FreeCAD/FreeCAD/releases/tag/1.1.4) fixed two security holes in opening `.FCStd` files, so don't open files from people you don't trust with 1.1.3.

Then check the setup. `doctor` exits with an error if FreeCAD can't be found or the MCP server can't start, so it also works as a first step in CI. The second line adds it to Claude Code:

```sh
.venv/bin/ankusdrive doctor
claude mcp add ankusdrive -- "$PWD/.venv/bin/ankusdrive" mcp
```

## Without an AI at all

The same install runs from a shell script or a build job:

```sh
ankusdrive box --w 60 --d 40 --h 10 -o plate.FCStd
ankusdrive export plate.FCStd -o plate.step
ankusdrive run my_script.py      # your own FreeCAD Python
```

## How do you see what it made?

- Ask for a picture. `render_view` and `render_views` return PNGs that the agent can see too, and they don't need a display.
- Open the saved `.FCStd` file in FreeCAD afterwards.
- Ask for the session as a script. `session_transcript` returns Python that rebuilds the part and stops if a step comes out differently.

## What you give up

You can't watch the model change in an open FreeCAD window, or click a face to point at it. If you want that, use a server that runs inside the window: [Which FreeCAD MCP server should I use?](/answers/which-freecad-mcp-server/) compares three.

AnkusDrive isn't the only way to do this. Sean P. Kane's [Robust MCP Server](https://github.com/spkane/freecad-addon-robust-mcp-server) has a headless mode without screenshots, and neka-nat's [freecad-mcp](https://github.com/neka-nat/freecad-mcp) can run a Python script in a separate `freecadcmd` process.
