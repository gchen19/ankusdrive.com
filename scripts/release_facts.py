"""Build _data/release.json from the latest AnkusDrive release.

Usage: python3 -I scripts/release_facts.py REL_JSON TAG_DIR OUT_JSON

REL_JSON  the GitHub API's /releases/latest answer for gchen19/AnkusDrive
TAG_DIR   a folder holding pyproject.toml, toolsets.py and README.md, fetched
          from the AnkusDrive repo at that release's tag
OUT_JSON  _data/release.json, rewritten in place. A fact this script cannot
          read (say the upstream file layout changed) is warned about and left
          out, and the page hides it, rather than show a value from an older
          release or fail the build

Every fact on the page that changes with a release comes from here, read from
the release itself or from the repo at its tag, never typed into index.html.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path


def warn(msg: str) -> None:
    print(f"::warning::{msg}")


def summary_from_notes(body: str) -> str:
    """The release notes' first paragraph, joined onto one line."""
    for para in re.split(r"\n\s*\n", body.strip()):
        para = para.strip()
        if para and not para.startswith("#"):
            text = " ".join(line.strip() for line in para.splitlines())
            # "the paragraphs below say which" points into the release page,
            # not the site, so drop sentences that refer to what follows.
            kept = [s for s in re.split(r"(?<=[.!?])\s+", text)
                    if not re.search(r"\bbelow\b", s, re.I)]
            return " ".join(kept)
    return ""


def absolute_links(text: str, tag: str) -> str:
    """Point relative Markdown links at the AnkusDrive repo at this tag.

    The notes are copied from CHANGELOG.md, where docs/X.md works. On the site
    it would be a dead link.
    """
    return re.sub(r"\]\((?!https?://|mailto:|#)(?:\./)?([^)\s]+)\)",
                  rf"](https://github.com/gchen19/AnkusDrive/blob/{tag}/\1)", text)


def python_range(pyproject: str) -> tuple[str, str]:
    found = re.findall(r'"Programming Language :: Python :: (3\.\d+)"', pyproject)
    if not found:
        raise ValueError("no Python 3.x classifiers in pyproject.toml")
    found.sort(key=lambda v: int(v.split(".")[1]))
    return found[0], found[-1]


def tool_counts(toolsets_py: str) -> tuple[int, int]:
    """Total tools and the Claude Desktop extension's default, from toolsets.py.

    FAMILIES maps each family to a whitespace-separated list of tool names and
    BUNDLE_DEFAULT names the families the extension starts with. Both are plain
    literals, so this reads them without importing AnkusDrive.
    """
    families = bundle = None
    for node in ast.parse(toolsets_py).body:
        if isinstance(node, ast.Assign):
            target, value = node.targets[0], node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            target, value = node.target, node.value
        else:
            continue
        name = getattr(target, "id", None)
        try:
            if name == "FAMILIES" and families is None:
                families = ast.literal_eval(value)
            elif name == "BUNDLE_DEFAULT" and bundle is None:
                bundle = ast.literal_eval(value)
        except ValueError:
            continue  # a later, computed reassignment
    if not families or not bundle:
        raise ValueError("FAMILIES or BUNDLE_DEFAULT not found in toolsets.py")
    names = {f: set(v.split()) for f, v in families.items()}
    total = len(set().union(*names.values()))
    in_bundle = len(set().union(*(names[f] for f in bundle)))
    return total, in_bundle


def freecad_supported(readme: str) -> list[str]:
    """Versions whose row in README's "Supported FreeCAD versions" table starts
    with "Supported", in table order (the reference version comes first)."""
    m = re.search(r"^#+\s*Supported FreeCAD versions\s*$(.*?)(?=^#)", readme, re.M | re.S)
    if not m:
        raise ValueError('no "Supported FreeCAD versions" section in README.md')
    out = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[1].lower().startswith("supported"):
            continue
        label = re.search(r"\*\*([^*]+)\*\*", cells[0])
        out.append((label.group(1) if label else cells[0]).strip())
    if not out:
        raise ValueError("no supported rows in README's FreeCAD table")
    return out


def main(rel_path: str, tag_dir: str, out_path: str) -> None:
    out = Path(out_path)
    data = json.loads(out.read_text()) if out.exists() else {}
    rel = json.loads(Path(rel_path).read_text())
    tag = Path(tag_dir)

    version = rel["tag_name"].removeprefix("v")
    if data.get("version") and data["version"] != version:
        # Facts kept from an older release would be wrong, so drop them;
        # the page hides what is missing rather than show it stale.
        stale = ("summary", "python_min", "python_max", "tools_total",
                 "tools_bundle", "freecad_supported")
        data = {k: v for k, v in data.items() if k not in stale}
    mcpbs = [a["name"] for a in rel.get("assets", []) if a["name"].endswith(".mcpb")]
    data.update(
        version=version,
        url=rel["html_url"],
        date=rel.get("published_at") or "",
        mcpb=mcpbs[0] if mcpbs else f"ankusdrive-{version}.mcpb",
    )

    steps = [
        ("summary", lambda: absolute_links(summary_from_notes(rel.get("body") or ""), rel["tag_name"])),
        ("python", lambda: python_range((tag / "pyproject.toml").read_text())),
        ("tools", lambda: tool_counts((tag / "toolsets.py").read_text())),
        ("freecad_supported", lambda: freecad_supported((tag / "README.md").read_text())),
    ]
    for key, read in steps:
        try:
            value = read()
        except (OSError, ValueError, SyntaxError, KeyError) as e:
            warn(f"Could not read {key} from AnkusDrive {rel['tag_name']}: {e}")
            continue
        if key == "python":
            data["python_min"], data["python_max"] = value
        elif key == "tools":
            data["tools_total"], data["tools_bundle"] = value
        elif value:
            data[key] = value

    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
