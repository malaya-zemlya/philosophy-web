# Philosophy Web — project rules

This repo is a **semantic web of philosophical objects** (concepts, claims, arguments,
questions, positions, sources) plus AI **characters** who debate into it. The web is the
durable substrate; treatises are later written *from* it.

## Two artifacts, never confused
- `transcripts/` — the **dialogue**: append-only, linear, full of rhetoric. Raw record of debates.
- `web/` — the **distilled graph**: atomic, deduplicated nodes that cross-reference each other.

Dialogue does **not** get dumped into `web/` verbatim. During a debate, a speaker emits
prose into the transcript AND creates/cites a small number of clean nodes in `web/`.
One utterance is not one node.

## Cardinal rules for writing nodes
1. **Read the schema, then search, before you create.** Before creating OR editing a node of
   type `T`, read `schemas/T.md` (legal edges, required fields, invariants). Then search
   `web/` for an existing equivalent — lexically (`grep -ri "<key phrase>" web/`) **and**
   semantically (`make similar Q="<the idea in a sentence>"`), since grep misses paraphrases
   ("dispositionalism" vs "meaning is a pattern of use"). If one exists, **cite
   it by id**; do not
   make a near-duplicate. If you create a new node, the body must state *why* it is distinct
   from the closest existing one. Character agents have no shell: the orchestrator runs
   `make similar` for the turn and passes the shortlist in the dispatch prompt.
2. **Edges are one-directional and reference nodes by `id`.** The *attacking/supporting/
   citing* node owns the edge. Never store the reverse ("supported-by", "attacked-by") —
   backlinks are **computed** by `scripts/lint.py`, never hand-maintained. The same goes for
   **prose**: cite another node with the `[[id]]` shorthand in bodies and transcripts; lint
   renders it into a clickable `[slug](relpath)` link (derived data — never hand-write the link).
   Only frontmatter edges carry bare ids.
3. **Provenance is mandatory.** Every node has an `author`. For content nodes (claim,
   concept, argument, question, position) the author is **never a character** — it is a real
   philosopher/scientist with an established association (e.g. `block`), `generic` for a
   well-known idea with no clear source, or `mishka` for ideas introduced while building this
   web. Only a `character` portfolio node is authored by its character id. This is what lets a
   treatise attribute ideas later.
4. **Atomic claims.** A claim is one truth-apt proposition. "Thought requires biology" and
   "consciousness requires carbon chemistry" are **different claims** — never collapse them.
5. **Never silently merge or reword another author's node.** Suspected duplicates go to
   `proposals/` for human review (`/reconcile`). Precision beats tidiness.
6. A body of a claim, argument, concept, position or question should be written from a neutral perspective, without mentioning a specific character. References to works of a real philosopher or scientist are ok. "Alvin claims X" is bad. Instead just use "X". What each character claims or thinks is a function of that character only and should be stored there.
7. Nodes authored by the user, but that really are from a well-known person (a philsopher, scientist, writer etc) should be attributed to that person. 
8. **Encyclopedia style** (full standard + worked example: `schemas/_style.md`). Concept,
   position, argument and question nodes are written as entries in a good general encyclopedia
   (Encyclopedia Britannica is the model) — the long-term goal is to collect them into a PDF, a
   personal encyclopedia of philosophy, so each entry must stand alone on a printed page. Lead
   with a plain-language definition, then expand into the fine points and nuances; be
   self-contained (links via `[[id]]` enrich, never required reading); stay approachable to an
   interested amateur without sacrificing precision; include a concrete example or canonical
   case wherever the subject allows; and write real prose with clean formatting (`###`
   subheadings for longer entries) — never `label: fragment` notes. The style never costs the
   web its cross-links: weave `[[id]]` links into the prose where they arise naturally, and
   close the entry with a `### See also` section (the very last section, after any
   `### In plain terms`) mapping the entry's related nodes — required for every related node
   the prose didn't absorb, allowed for the body's most important links, each with a clause
   saying how it relates. Claims stay atomic and short, but still read as prose. 

   **New nodes are born encyclopedia-style.** Create every new content node (concept, position,
   argument, question — and claims, as short prose) with `style: encyclopedia` and a body that meets
   this standard from the start. The `style: legacy` tag is *only* a backlog marker for old
   un-converted nodes; never copy it onto something you are writing fresh just because a neighbouring
   file still carries it.

   **Headwords** (the `headword:` display name that heads an entry and labels its cross-references):
   a **noun phrase**, never a sentence; **no leading article** (*The/A/An*) unless intrinsic to a
   proper name; **sentence case** (capitalize only the first word + proper nouns/eponyms); short and
   scannable, a parenthetical gloss only where it disambiguates. The full proposition stays in
   `title:` (the subtitle); the body opens in its own voice, not "A claim that…". Give every new
   node a headword — claims included. Full standard + worked rules: `schemas/_style.md`
   ("What makes a good headword").
   
   Use em-dash constructions sparingly in prose (bad: "The four varieties are mutually compatible — a single case may exhibit several at
  once — but they spring from different sources and call for different remedies", better: "These four varieties can overlap in a single case, yet each has a distinct source and calls for a distinct remedy.")

   **Mathematics:** write formulas in LaTeX — inline between single dollars (`$x_i^2$`), display by
   fencing with `$$` on their own lines; content between the delimiters renders verbatim. A single
   symbol in prose can just be the Unicode glyph (`∴ ∧ Φ Σ`). Details + a worked fixture
   (`web/test/rendering-test.md`): `schemas/_style.md` ("Mathematics").
9. **Optional `### In plain terms` section.** When a content node (claim, concept, argument,
   question, position) is technical or jargon-heavy, end its body with a `### In plain terms`
   section: a short, self-contained explanation aimed at a casual visitor to the repo who has
   **no** philosophy training and **has not read the rest of the web**. It is strictly
   *additive* — it never overrides, softens, or replaces the precise prose above it, and it must
   not dilute the node's nuances. Write it to stand alone: avoid jargon, or unpack in a phrase any
   term you genuinely cannot avoid, and never lean on reading order — a casual reader may land here
   first. When the section refers to **another move in the web** (a reply it answers, an objection
   it rebuts, a case it sharpens), don't write "the previous reply": name that move in a few plain
   words *and* link it with `[[id]]`, so the gloss carries the gist and the link carries the full
   story. Keep such links to the genuinely-referenced moves; don't gratuitously link every concept.
   Add it only where it earns its keep — a node already
   readable by a layperson does not need one. Some nodes unavoidably require a specialized term or
   two; simplify as far as you can there without flattening the distinctions, rather than skipping
   the section. The heading is exactly `### In plain terms`; it follows the main prose, and only
   a `### See also` section (rule 8) may come after it. When in doubt about a node, ask.
10. **Cite your sources (like any good encyclopedia).** Whenever a node you create or edit names a
    real philosopher, scientist, or writer, or attributes a specific idea, argument, position, or
    result to one (e.g. "Lewis's ability hypothesis", "Block's Chinese Nation", "Nagel's bat"),
    back the attribution with a `source` node. First `grep web/sources/` for an existing source for
    that **work**; if none exists, **research the exact citation** (author, title, venue, year,
    pages) — use web search rather than guessing, and never fabricate a reference — then create the
    source node (frontmatter `title` is the short `<Author — Work (year)>` handle; its body carries
    the full reference in **APA 7th-edition** style, per `schemas/source.md`; `author:` is whoever
    added it, normally `mishka`, **never** the cited author). Cite it in the body with `[[source-id]]`
    at the point of attribution. Prefer a source for the **specific work** over a bare "Person" node, and split a
    person's distinct works into distinct sources when they ground different ideas (e.g.
    `source-block-1978` for *Troubles with Functionalism* vs `source-block` for *Psychologism and
    Behaviorism*). **Consult the local SEP mirror first:** `sep/data/entries/<slug>.md` holds a
    current copy of the whole Stanford Encyclopedia of Philosophy (~1,870 entries), and its
    bibliographies are the fastest reliable way to pin down a citation or check an attribution,
    survey a topic's standard positions and objections, or confirm terminology before writing.
    Find the relevant entries lexically (`grep -ril "<phrase>" sep/data/entries/`) or semantically:
    `make similar` also returns the nearest SEP sections, with `url#anchor` links (`SEP=only` for
    just those). Use it as a reference only: never paste SEP text into the web, and cite an entry
    you relied on by URL via a `source` node. If you genuinely cannot pin down the source, flag it for the user rather than
    invent one. This applies to encyclopedify conversions too: surfacing a named attribution that
    lacks a source is part of bringing an entry up to standard.

    **Local copies and the needed-literature list.** For every source you cite, try to save a local
    copy in `external/` (topic folder, `Title -- Author -- Year.ext`, with a `.txt` conversion beside
    it). If you cannot obtain one (paywall, print-only book, failed download), add the work to
    `needed-literature.md` as an unticked `- [ ]` item. The list is the user's personal task tracker: it is gitignored and must never be committed. Whenever you *do* obtain a work that is on the
    list (whether you fetched it or the user dropped it into `external/`), tick it `- [x]` and note its
    local path, so nobody goes looking for it twice. Never delete entries; tick them.
11. New nodes should be created in enencyclopedia form.

## Where things live
- Per-type schemas (read before create/edit): `schemas/<type>.md`
- Body style standard (encyclopedia entries) + worked example: `schemas/_style.md`
- Argument patterns + their critical questions (optional `pattern:` on an argument): `patterns/`
  — a reference library, not web nodes. Citing a pattern names the move's standard attack surface;
  raise its critical questions when objecting. See `patterns/_README.md`.
- Node schema + write protocol: `.claude/skills/web-protocol/SKILL.md` (preloaded into debaters)
- Character personas (stable): `.claude/agents/<id>.md`
- Character positions (evolving): `web/characters/<id>.md` — a character reads this at the
  start of each turn; it is the character's memory between turns.
- Integrity check / backlink + index generation: `scripts/lint.py` (see below)
- Visual graph of the web (claims/arguments/concepts + relations): `scripts/graph.py` →
  `graph/web.svg`. Manual, on demand; needs the Graphviz `dot` binary (`brew install graphviz`).
  Not in the pre-commit hook. Regenerate after sizable web changes; see README "Building the graph".
- Printable encyclopedia (selected nodes → LaTeX → PDF): `scripts/book.py` (launcher) over the
  `scripts/bookgen/` package → `book/encyclopedia.{tex,pdf}`. Manual, on demand; the PDF step needs
  a LaTeX engine but degrades to `.tex` without one. See `scripts/bookgen/README.md`. This is the
  delivery vehicle for the encyclopedia style of rule 8 / `schemas/_style.md`.
- Book chapters (the encyclopedia's thematic structure): `book/chapters/<NN>-<slug>.md`, one file per
  chapter with a hand-ordered `entries:` list (basic → advanced; a claim may nest under its argument
  or position) and an introduction as its body. Editorial, not web nodes. Every encyclopedia node
  needs exactly one home there; lint validates this. **When you create a node, place it** (see the
  web-protocol skill, "Placing a new node in a book chapter"; `make chapter-suggest ID=<id>`).
  Validation and suggestions: `scripts/chapters.py`.
- Semantic search (OpenAI embeddings over content + source nodes, plus the SEP mirror):
  `scripts/similar.py` → committed cache `embeddings/web.jsonl`. `make similar Q=<text>` /
  `ID=<node>` (nearest web nodes, then a separate block of nearest SEP sections; `SEP=only|none`),
  `make sep-embed` (refresh the SEP vectors in gitignored `sep/data/embeddings/`; resumable),
  `make dupes` (near-duplicate pairs for `/reconcile`), `make embed` (refresh after node edits;
  needs `OPENAI_API_KEY` from env or the gitignored `.env`). Queries by ID and `dupes` work
  keyless from the cache; lint prints a warn-only advisory when the cache is stale.

- Local mirror of the Stanford Encyclopedia of Philosophy (whole SEP, current copy, parsed to
  JSON/Markdown): `sep/` (see `sep/README.md`). **Consult it as a reference** when researching,
  citing, or writing nodes (see rule 10). `make sep-all` (polite resumable crawl), `make sep-fetch
  SLUGS=…`, `make sep-status`. Data in gitignored `sep/data/` (`entries/<slug>.md`, `sep.jsonl`)
  — copyrighted, research use only: cite SEP entries by URL via a `source` node, never paste text.

## Make targets (use these for routine ops)
Recurring non-AI operations are captured in the `Makefile` — **prefer them over re-typing the
commands**: `make lint`, `make book` (build the encyclopedia; `STYLE=any` for everything),
`make entry ID=<node>` (typeset + render one node to `build/preview/`), `make preview`,
`make progress` (encyclopedia vs legacy counts), `make find Q=<text>`,
`make chapters` / `make chapters-unplaced` / `make chapter-suggest ID=<node>` (book chapters),
`make similar Q=<text>|ID=<node>` (semantic nearest-nodes + SEP sections), `make embed` (refresh the embedding
cache), `make dupes` (near-duplicate report), `make clean`. `make help`
lists them. They wrap the scripts below; the Python still runs through uv.

## Running Python (uv only)
**Always run the project's Python through `uv`** — never a system `python`, and never call
`.venv/bin/python` directly. Dependencies are declared in `pyproject.toml` (PyYAML, openai,
numpy) and synced automatically on every run — no manual install step:

```sh
uv run python scripts/lint.py        # integrity check + regenerate web/INDEX.md
uv run python scripts/book.py        # build the encyclopedia PDF (see below)
uv run python scripts/similar.py …   # semantic search (prefer the make targets)
```

Two scripts also shell out to system binaries no Python package provides: `book.py` to a LaTeX
engine and `graph.py` to Graphviz `dot` — both optional, both degrading gracefully when absent.
`similar.py embed` (and free-text queries) need `OPENAI_API_KEY`, read from the environment or
from the gitignored `.env` at the repo root.

The linter rewrites `web/INDEX.md` (computed backlinks + answer lists), **renders the `[[id]]`
prose shorthand in node bodies and transcripts into clickable `[slug](relpath)` links** (and
refreshes existing ones), and prints any integrity issues; run it after every debate turn and
before committing. Because it rewrites bodies, treat the rendered links as generated output — edit
the `[[id]]` shorthand, not the link. `scripts/lint.py --check` reports pending changes without
writing (for CI / pre-commit dry runs). The id↔link machinery lives in `scripts/weblinks.py`.

## A character's turn (summary)
Read your persona → read `web/characters/<you>.md` → read the relevant slice of `web/` and
recent `transcripts/` → argue (prose to transcript) → cite/create nodes per the protocol →
update your own positions portfolio → return a short summary.
