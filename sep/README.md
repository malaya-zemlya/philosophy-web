# sep/ — local mirror of the Stanford Encyclopedia of Philosophy

A polite, resumable scraper for the whole [SEP](https://plato.stanford.edu) (about 1,870
entries). It turns each entry into structured JSON and readable Markdown so the philosophy
web can analyse it and cite it.

**Copyright.** SEP content is © the Metaphysics Research Lab, Stanford University. The mirror
is for private research only. It lives in the gitignored `sep/data/` and must never be
committed or redistributed. Web nodes should cite SEP entries by URL (and section anchor), with
a proper `source` node per [`schemas/source.md`](../schemas/source.md). They should never paste SEP text.

## Usage

```sh
make sep-all                                   # whole encyclopedia, ~3 h first time; resumable
make sep-fetch SLUGS="zombies qualia"          # specific entries (slug = .../entries/<slug>/)
make sep-all SEP_ARGS="--older-than 90"        # refresh copies older than 90 days
make sep-all SEP_ARGS="--supplements"          # also fetch notes.html and supplement pages
make sep-parse                                 # re-parse the cache after changing parse.py (offline)
make sep-status                                # progress, errors, time remaining
make sep-test                                  # parser tests (synthetic fixtures, no network)
```

Ctrl-C is always safe. Re-run the same command to resume where it stopped. Pass
`SEP_ARGS="--contact you@example.org"` to add a contact address to the User-Agent. Doing so is
a courtesy for long crawls.

## Politeness

- Obeys `robots.txt`. Only `/contents.html`, `/entries/…` and `/robots.txt` are requested.
- Sends one request at a time, with at least the site's `crawl-delay: 5` seconds between
  requests plus jitter. `--delay` can slow it down but never speed it up.
- A lock file (`sep/data/.lock`) stops two crawlers from running at once.
- Every page is cached and never re-downloaded unless you pass `--refresh` or `--older-than`.
- Retries 429 and 5xx errors with exponential backoff and honours `Retry-After`. It stops the
  run after 5 consecutive failures.

## Output (`sep/data/`)

| path | contents |
|------|----------|
| `index.json` | table of contents: `[{slug, title, authors, url}]` |
| `raw/entries/<slug>/index.html` | the cached page, as downloaded (plus `notes.html` etc. with `--supplements`) |
| `entries/<slug>.json` | parsed record (below) |
| `entries/<slug>.md` | the same entry as one Markdown file, with frontmatter, for reading and `grep` |
| `sep.jsonl` | every parsed record, one per line, for analysis and embedding pipelines |
| `state.json` | per-entry fetch time, status and errors |

Record fields: `slug, url, title, authors[], first_published, last_modified, pubinfo,
preamble, sections[{anchor, number, title, level, markdown}], bibliography[], related[]`
(slugs of SEP's "Related Entries"), `other_internet_resources[{text, href}], supplements[],
supplement_pages[{file, url, title, markdown}]`.

Links in the Markdown are absolute, so they stay clickable. MathJax source (`\( … \)`) is
kept verbatim. A section can be cited precisely as `<url>#<anchor>`.

## Files

- `scrape.py` — the CLI: polite fetcher, cache and commands.
- `parse.py` — pure HTML-to-record functions with no network. Re-run `make sep-parse` after
  editing it.
- `tests/` — pytest suite over small synthetic fixtures. No SEP text is committed.
