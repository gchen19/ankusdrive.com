# AnkusDrive.com

Source for [www.ankusdrive.com](https://www.ankusdrive.com), the website for
[AnkusDrive](https://github.com/gchen19/AnkusDrive). It's a Jekyll site that
GitHub Pages builds and serves.

## Write a blog post

Add a Markdown file to `_posts/` named `YYYY-MM-DD-short-title.md`. Commit it
to `main` (the github.com editor is fine) and the site rebuilds in a minute or
two. The post shows in the blog on the home page and gets its own page.

```markdown
---
layout: post
title: "What the post is about"
tag: "v0.5.8"          # the label on the post: a version, "Eval", "Build log"...
kind: release          # release | eval | pinned | session (Build log)
teaser: "One sentence shown before the post is opened."
need: "Why this work was needed, in a sentence or two."
links:
  - text: "Release notes"
    url: "https://github.com/gchen19/AnkusDrive/releases"
---

The body, in Markdown.
```

`kind: pinned` keeps a post at the top of the list. Set `updated: YYYY-MM-DD` when you
change one, and the page shows that date. Leave a file out of
`_posts/` (or delete it) to take a post down.

## Write a question page

Each file in `_answers/` is one page at `/answers/<file-name>/` that answers one
question people put to a search engine or an AI assistant. The home page and
`/answers/` list them in `order`.

```markdown
---
title: "The question, as people ask it"
description: "One sentence for search results and the lists."
answer: "The direct answer, shown first on the page."
order: 7
version: "0.8.0"       # the AnkusDrive release the page was checked against
checked: 2026-12-27    # when
credits:               # who made what the page uses or quotes, with links
  - "[FreeCAD](https://www.freecad.org/) is written by the FreeCAD community."
---

Working steps, in Markdown.
```

Link someone else's project or test every time the page names it, and list its
authors under `credits`. Run every command against that release before you set `version` and `checked`.
When a newer release is out, the page says so until someone checks it again.

## Staying in sync with the AnkusDrive repo

Every build reads the latest AnkusDrive release, and the AnkusDrive repo at that
release's tag, into `_data/release.json` (`scripts/release_facts.py`):

| On the page | Comes from |
|---|---|
| Version, date, release link, `.mcpb` file name | The GitHub release |
| "New in vX.Y.Z" paragraph | The release notes' first paragraph |
| Supported FreeCAD versions | The "Supported FreeCAD versions" table in AnkusDrive's README, rows marked Supported |
| Python range | The `Programming Language :: Python :: 3.x` classifiers in `pyproject.toml` |
| Tool counts (all, and the Claude Desktop default) | `FAMILIES` and `BUNDLE_DEFAULT` in `ankusdrive/toolsets.py` |

If one of those can't be read, the build warns and the page leaves that fact
out rather than show one from an older release. `/release.json` on the live
site shows what the last build used.

`.github/workflows/pages.yml` rebuilds:

- **When a release is published.** AnkusDrive's `publish.yml` sends a
  `repository_dispatch` (`ankusdrive-release`) once the GitHub release and its
  `.mcpb` are up. That needs a `SITE_DISPATCH_TOKEN` secret in the AnkusDrive
  repo: a fine-grained personal access token with access to only
  `gchen19/ankusdrive.com` and the **Contents: Read and write** permission.
  Without it the release still publishes and the hourly check below catches up.
- **Hourly, if needed.** A small check compares the latest release with the
  live `/release.json` and builds only when they differ.
- **Daily, on every push to `main`, and from the Actions tab.**

Pull requests build the site without deploying it and attach the result as the
`site-preview` artifact. GitHub pauses scheduled workflows after 60 days with
no activity in a repo; running the workflow by hand turns
them back on. Release dispatches keep working either way.

### The release post and the text

`.github/workflows/release-followup.yml` runs on the same release dispatch, and
daily in case that fails. For a release with no post yet it opens one draft pull
request (`scripts/release_followup.py`) with:

- a draft post in `_posts/`, filled with the raw release notes. Rewrite it, then
  delete its `published: false` line. Until then the post stays off the site.
- a to-do list: tools and AnkusDrive files the site names that aren't in the new
  release, and question pages whose `version` is older.

To let it open pull requests, turn on **Allow GitHub Actions to create and approve
pull requests** under repo settings, Actions, General. Without it, the workflow
opens an issue that links to the branch. GitHub doesn't run the build on a pull
request opened this way until someone pushes a commit to it.

Still written by hand: that post, the text of the page (`index.html`), the question
pages, and the gallery and results images in `assets/`.

## Community showcase

People share their work by pull request: see [CONTRIBUTING.md](CONTRIBUTING.md).
The "Built with AnkusDrive" section appears on the home page once the first
entry is merged.

## Preview locally

```sh
gem install jekyll -v 3.10.0 && gem install kramdown-parser-gfm jekyll-feed webrick
jekyll serve
```

## Hosting

- Repo settings, Pages: source **GitHub Actions**, custom domain
  `www.ankusdrive.com`, **Enforce HTTPS**.
- DNS: `www` is a CNAME to `gchen19.github.io`; the bare `ankusdrive.com` has A
  records to 185.199.108.153, 185.199.109.153, 185.199.110.153 and
  185.199.111.153. GitHub Pages then redirects `ankusdrive.com` to
  `www.ankusdrive.com`.

## Search engines

- `jekyll-sitemap` writes `/sitemap.xml` on every build, listing the home page
  and every post. `robots.txt` points crawlers to it. Set `sitemap: false` in a
  page's front matter to leave it out.
- The home page title and description lead with "MCP server for mechanical
  engineering CAD and FEM in FreeCAD". Each post uses its own title and its
  `teaser` as its description.
- `_includes/structured-data.html` adds schema.org data: `SoftwareApplication`
  on the home page (version from `_data/release.json`) and `BlogPosting` on posts.
- One-time setup, done by the site owner: verify the domain in
  [Google Search Console](https://search.google.com/search-console) and
  [Bing Webmaster Tools](https://www.bing.com/webmasters) with a DNS TXT
  record, submit `https://www.ankusdrive.com/sitemap.xml` in both, and request
  indexing of the home page.
