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

`kind: pinned` keeps a post at the top of the list. Leave a file out of
`_posts/` (or delete it) to take a post down.

## Staying in sync with the AnkusDrive repo

`.github/workflows/pages.yml` rebuilds the site on every push, once a day, and
whenever you run it from the Actions tab. Each build reads the latest AnkusDrive
release and fills in the version, release date, release link and `.mcpb` file
name. If that read fails the build keeps the values in `_data/release.json`.
GitHub pauses scheduled workflows after 60 days with no activity in a repo;
running the workflow by hand turns it back on.

Things still edited by hand: the tool count and the text of the page itself
(`index.html`), and the gallery and results images in `assets/`.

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
