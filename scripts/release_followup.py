"""Prepare the hand-written part of a release: a draft post and a to-do list.

Usage: python3 -I scripts/release_followup.py REL_JSON REPO_DIR POST_DIR TODO_MD

REL_JSON  the GitHub API's /releases/latest answer for gchen19/AnkusDrive
REPO_DIR  a checkout of AnkusDrive at that release's tag
POST_DIR  where to write the draft post (_posts)
TODO_MD   where to write the to-do list, used as the pull request's text

The build already updates version, tool counts and the like from the release
(scripts/release_facts.py). This covers what it can't: prose that names tools
that no longer exist, links to files that moved, question pages nobody has
checked on this release, and the release post. It prints "post=PATH" when it
wrote a post, and nothing when a post for the release is already there.

Run it from the site's root. It only reads the release as data.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

SITE = Path(".")
BLOB = r"https://github\.com/gchen19/AnkusDrive/(?:blob|tree)/([^/\s\"')]+)/([^\s\"')#]+)"
# Only words in this shape are taken for tool names, and only when a family of
# tools shares their first word, so shell commands and result fields pass.
WORD = re.compile(r"\b[a-z]+(?:_[a-z0-9]+)+\b")
# Result fields and options the pages quote that look like tools.
NOT_TOOLS = {"watertight_solid", "my_script"}


def tools(repo: Path) -> set[str]:
    for node in ast.parse((repo / "ankusdrive/toolsets.py").read_text()).body:
        target = getattr(node, "target", None) or (getattr(node, "targets", None) or [None])[0]
        if getattr(target, "id", None) == "FAMILIES":
            return {t for v in ast.literal_eval(node.value).values() for t in v.split()}
    raise SystemExit("::error::FAMILIES not found in ankusdrive/toolsets.py")


def code_spans(text: str) -> str:
    """The parts of a page that can name a tool: backticks, <code>, tool lists."""
    return " ".join(
        "".join(m) for m in re.findall(
            r"`([^`]+)`|<code[^>]*>(.*?)</code>|<p class=\"tools mono\">(.*?)</p>", text, re.S))


def pages() -> list[Path]:
    """Pages that describe the current release. Posts are history, so not those."""
    return [SITE / "index.html", *sorted((SITE / "_answers").glob("*.md"))]


def gone_tools(known: set[str]) -> list[str]:
    prefixes = {t.split("_")[0] for t in known}
    out = []
    for page in pages():
        named = set(WORD.findall(code_spans(page.read_text()))) - NOT_TOOLS
        for name in sorted(named - known):
            # pad_1 is a handle, not a tool
            if name.split("_")[0] in prefixes and not re.search(r"_\d+$", name):
                out.append(f"`{page}` names `{name}`, which isn't a tool in this release")
    return out


def dead_links(repo: Path) -> list[str]:
    out = []
    for page in pages():
        for ref, path in sorted(set(re.findall(BLOB, page.read_text()))):
            if "{{" not in path and not (repo / path).exists():
                out.append(f"`{page}` links to `{path}` ({ref}), which isn't in this release")
    return out


def stale_answers(version: str) -> list[str]:
    out = []
    for page in sorted((SITE / "_answers").glob("*.md")):
        text = page.read_text()
        m = re.search(r'^version: "?([^"\n]+)"?$', text, re.M)
        if not m or m.group(1) != version:
            pinned = sorted(set(re.findall(r"\bv\d+\.\d+\.\d+\b", text)) - {f"v{version}"})
            also = f"; it also names {', '.join(pinned)}" if pinned else ""
            out.append(f"`{page}` was checked on {m.group(1) if m else 'no release'}{also}")
    return out


def has_post(version: str) -> bool:
    tag = re.compile(rf'^tag: "?v{re.escape(version)}"?\s*$', re.M)
    return any(tag.search(p.read_text()) for p in (SITE / "_posts").glob("*.md"))


def absolute(text: str, tag: str) -> str:
    # Same rule as absolute_links in release_facts.py; python3 -I can't import it.
    return re.sub(r"\]\((?!https?://|mailto:|#)(?:\./)?([^)\s]+)\)",
                  rf"](https://github.com/gchen19/AnkusDrive/blob/{tag}/\1)", text)


def draft(version: str, tag: str, notes: str) -> str:
    gh = "https://github.com/gchen19/AnkusDrive"
    # Jekyll runs Liquid over posts, and the notes are not ours to run.
    body = absolute(notes.strip(), tag).replace("{%", "{ %").replace("{{", "{ {")
    return f"""---
layout: post
title: "AnkusDrive {version}: what it is for"
tag: "v{version}"
kind: release
published: false          # delete this line when the post is ready
teaser: "One sentence shown before the post is opened."
need: "Why this work was needed, in a sentence or two."
links:
  - text: "Release notes"
    url: "{gh}/releases/tag/{tag}"
  - text: "Full changelog"
    url: "{gh}/blob/{tag}/CHANGELOG.md"
---

{body}
"""


def main(rel_path: str, repo_dir: str, post_dir: str, todo_path: str) -> None:
    rel = json.loads(Path(rel_path).read_text())
    repo = Path(repo_dir)
    tag = rel["tag_name"]
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise SystemExit(f"::error::Unexpected release tag {tag!r}")
    version = tag[1:]

    problems = gone_tools(tools(repo)) + dead_links(repo)
    stale = stale_answers(version)
    wrote = None
    if not has_post(version):
        wrote = Path(post_dir) / f"{rel['published_at'][:10]}-ankusdrive-{version.replace('.', '-')}.md"
        wrote.write_text(draft(version, tag, rel.get("body") or ""))

    lines = [f"AnkusDrive [{version}]({rel['html_url']}) is out. The site already shows its version, "
             "tool counts and summary. These parts need a person.", ""]
    if wrote:
        lines += ["## Release post", "",
                  f"- [ ] Rewrite `{wrote}`. It holds the raw release notes and stays off the site "
                  "until its `published: false` line is deleted.", ""]
    if problems:
        lines += ["## Wrong on the site now", "", *(f"- [ ] {p}" for p in problems), ""]
    if stale:
        lines += ["## Question pages to run again", "",
                  "Run the page's commands on this release, then set its `version` and `checked`.", "",
                  *(f"- [ ] {s}" for s in stale), ""]
    lines += ["## Home page", "",
              "- [ ] Does `index.html` need a new capability, install step or solver row?"]
    Path(todo_path).write_text("\n".join(lines) + "\n")
    if wrote:
        print(f"post={wrote}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
