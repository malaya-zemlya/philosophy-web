#!/usr/bin/env python3
"""
scrape.py — a polite, resumable mirror of the Stanford Encyclopedia of Philosophy
(https://plato.stanford.edu) for local analysis and referencing from the philosophy web.

Politeness (the point of this tool; please keep it this way):
  * robots.txt is fetched and obeyed (only /contents.html and /entries/ are ever requested).
  * One request at a time, never concurrent; at least the site's Crawl-delay (5 s) between
    requests plus random jitter. --delay can only make it slower, never faster.
  * A lock file prevents two crawlers from running at once.
  * Every page is cached on disk and never re-downloaded unless asked (--refresh /
    --older-than), so interrupted runs resume where they stopped.
  * 429/5xx and network errors back off exponentially (honouring Retry-After); repeated
    failures abort the run rather than hammer a struggling server.
  * An honest User-Agent identifies the tool; pass --contact to add a way to reach you.

The SEP's content is copyrighted (© Metaphysics Research Lab, Stanford). The mirror is for
private research: it lives in the gitignored sep/data/ and must not be redistributed. Cite
entries by URL; see https://plato.stanford.edu/cite.html.

Usage (prefer the make targets: make sep-index / sep-fetch / sep-all / sep-parse / sep-status):
  uv run python sep/scrape.py index                     # fetch the table of contents
  uv run python sep/scrape.py fetch zombies qualia      # specific entries (by slug)
  uv run python sep/scrape.py fetch --all               # the whole encyclopedia (~2.7 h)
  uv run python sep/scrape.py fetch --all --older-than 90   # refresh stale copies
  uv run python sep/scrape.py parse                     # re-parse the cache, no network
  uv run python sep/scrape.py status
"""
import argparse
import datetime as dt
import fcntl
import gzip
import json
import os
import random
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
import urllib.robotparser
from typing import Any, Iterator

import parse

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
RAW = os.path.join(DATA, "raw")
ENTRIES = os.path.join(DATA, "entries")
INDEX = os.path.join(DATA, "index.json")
STATE = os.path.join(DATA, "state.json")
CORPUS = os.path.join(DATA, "sep.jsonl")
LOCK = os.path.join(DATA, ".lock")

BASE = parse.BASE_URL
USER_AGENT = "philosophy-web-sep-mirror/0.1 (personal research; single-threaded, honours robots.txt)"
MIN_DELAY = 5.0          # SEP robots.txt: "crawl-delay: 5"
RETRY_STATUSES = {429, 500, 502, 503, 504}
MAX_ATTEMPTS = 5
MAX_CONSECUTIVE_FAILURES = 5
INDEX_MAX_AGE_DAYS = 7


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%H:%M:%S}] {msg}", flush=True)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def write_atomic(path: str, data: str | bytes) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    mode = "wb" if isinstance(data, bytes) else "w"
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp-")
    try:
        with os.fdopen(fd, mode, **({} if isinstance(data, bytes) else {"encoding": "utf-8"})) as f:
            f.write(data)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def read_json(path: str, default: Any) -> Any:
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: str, obj: Any) -> None:
    write_atomic(path, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


# --------------------------------------------------------------------------- polite fetcher


class FetchError(Exception):
    def __init__(self, url: str, status: int | None, reason: str) -> None:
        super().__init__(f"{url}: {status or ''} {reason}".strip())
        self.status = status


class PoliteFetcher:
    """Sequential HTTP GETs with robots.txt, a crawl delay and exponential backoff."""

    def __init__(self, delay: float, contact: str | None) -> None:
        self.user_agent = f"{USER_AGENT} contact: {contact}" if contact else USER_AGENT
        self._last_request = 0.0
        self.requests = 0
        self.delay = max(delay, MIN_DELAY)  # provisional, until robots.txt is read
        self.robots = urllib.robotparser.RobotFileParser()
        robots_txt = self._get_raw(f"{BASE}robots.txt").decode("utf-8", "replace")
        self.robots.parse(robots_txt.splitlines())
        # SEP puts its crawl-delay before any User-agent line, which robotparser ignores.
        m = re.search(r"(?im)^\s*crawl-delay\s*:\s*([\d.]+)", robots_txt)
        site_delay = float(m.group(1)) if m else 0.0
        self.delay = max(delay, site_delay, MIN_DELAY)
        log(f"robots.txt read; delay between requests {self.delay:.1f}s (+ jitter)")

    def _wait_turn(self) -> None:
        wait = self._last_request + self.delay + random.uniform(0, 1.5) - time.monotonic()
        if wait > 0:
            time.sleep(wait)

    def _get_raw(self, url: str) -> bytes:
        req = urllib.request.Request(url, headers={
            "User-Agent": self.user_agent,
            "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.5",
            "Accept-Encoding": "gzip",
        })
        for attempt in range(1, MAX_ATTEMPTS + 1):
            self._wait_turn()
            self._last_request = time.monotonic()
            self.requests += 1
            retry_after: float | None = None
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    body = resp.read()
                    if resp.headers.get("Content-Encoding") == "gzip":
                        body = gzip.decompress(body)
                    return body
            except urllib.error.HTTPError as e:
                if e.code not in RETRY_STATUSES:
                    raise FetchError(url, e.code, e.reason) from e
                status, reason = e.code, str(e.reason)
                ra = e.headers.get("Retry-After") if e.headers else None
                if ra and ra.strip().isdigit():
                    retry_after = float(ra)
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                status, reason = None, str(getattr(e, "reason", e))
            if attempt == MAX_ATTEMPTS:
                raise FetchError(url, status, f"{reason} (gave up after {attempt} attempts)")
            backoff = retry_after if retry_after is not None else 30 * 2 ** (attempt - 1)
            log(f"  {status or 'network error'} {reason} on {url}; backing off {backoff:.0f}s")
            time.sleep(backoff)
        raise AssertionError("unreachable")

    def get(self, url: str) -> str:
        if not self.robots.can_fetch(self.user_agent, url):
            raise FetchError(url, None, "disallowed by robots.txt")
        return self._get_raw(url).decode("utf-8", "replace")


class CrawlLock:
    """Exclusive, non-blocking lock so only one crawler ever talks to the SEP at a time."""

    def __enter__(self) -> "CrawlLock":
        os.makedirs(DATA, exist_ok=True)
        self._f = open(LOCK, "w")
        try:
            fcntl.flock(self._f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("another sep/scrape.py run holds sep/data/.lock; refusing to crawl in parallel")
        return self

    def __exit__(self, *exc: object) -> None:
        fcntl.flock(self._f, fcntl.LOCK_UN)
        self._f.close()


# --------------------------------------------------------------------------- cache paths


def raw_path(slug: str, filename: str = "index.html") -> str:
    return os.path.join(RAW, "entries", slug, filename)


def age_days(iso: str | None) -> float:
    if not iso:
        return float("inf")
    return (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(iso)).total_seconds() / 86400


# --------------------------------------------------------------------------- commands


def cmd_index(args: argparse.Namespace, fetcher: PoliteFetcher | None = None) -> list[dict[str, str]]:
    state = read_json(STATE, {"entries": {}})
    contents = os.path.join(RAW, "contents.html")
    fresh = os.path.exists(contents) and age_days(state.get("contents_fetched_at")) < INDEX_MAX_AGE_DAYS
    if fresh and not getattr(args, "refresh_index", False):
        log("table of contents is fresh; using cached copy (--refresh-index to force)")
        with open(contents, encoding="utf-8") as f:
            html = f.read()
    else:
        fetcher = fetcher or PoliteFetcher(args.delay, args.contact)
        log("fetching table of contents")
        html = fetcher.get(f"{BASE}contents.html")
        write_atomic(contents, html)
        state["contents_fetched_at"] = now_iso()
        write_json(STATE, state)
    index = parse.parse_contents(html)
    write_json(INDEX, index)
    log(f"index: {len(index)} entries -> {os.path.relpath(INDEX)}")
    return index


def _wanted(args: argparse.Namespace, index: list[dict[str, str]], state: dict[str, Any]) -> list[str]:
    slugs = [e["slug"] for e in index] if args.all else list(args.slugs)
    known = {e["slug"] for e in index}
    for s in slugs:
        if s not in known:
            log(f"warning: '{s}' is not in the table of contents; trying anyway")
    todo = []
    for s in slugs:
        st = state["entries"].get(s, {})
        cached = os.path.exists(raw_path(s))
        if args.refresh or not cached or age_days(st.get("fetched_at")) > args.older_than:
            todo.append(s)
    return todo[: args.limit] if args.limit else todo


def cmd_fetch(args: argparse.Namespace) -> None:
    if not args.all and not args.slugs:
        sys.exit("give one or more entry slugs, or --all")
    with CrawlLock():
        fetcher = PoliteFetcher(args.delay, args.contact)
        index = cmd_index(args, fetcher)
        state = read_json(STATE, {"entries": {}})
        todo = _wanted(args, index, state)
        eta = dt.timedelta(seconds=int(len(todo) * (fetcher.delay + 0.75)))
        log(f"{len(todo)} entries to fetch (est. {eta} at the polite rate); Ctrl-C is safe")
        failures = 0
        for i, slug in enumerate(todo, 1):
            try:
                html = fetcher.get(parse.entry_url(slug))
            except FetchError as e:
                state["entries"][slug] = {"status": "error", "error": str(e), "tried_at": now_iso()}
                write_json(STATE, state)
                log(f"[{i}/{len(todo)}] {slug}: FAILED {e}")
                if e.status == 404:
                    continue
                failures += 1
                if failures >= MAX_CONSECUTIVE_FAILURES:
                    sys.exit(f"{failures} consecutive failures; stopping to spare the server. Re-run later.")
                continue
            failures = 0
            write_atomic(raw_path(slug), html)
            rec = parse.parse_entry(html, slug)
            if args.supplements:
                for fname in rec["supplements"]:
                    try:
                        write_atomic(raw_path(slug, fname), fetcher.get(f"{parse.entry_url(slug)}{fname}"))
                    except FetchError as e:
                        log(f"    supplement {slug}/{fname}: {e}")
            save_entry(slug, rec)
            state["entries"][slug] = {"status": "ok", "fetched_at": now_iso(),
                                      "last_modified": rec["last_modified"]}
            write_json(STATE, state)
            log(f"[{i}/{len(todo)}] {slug}: {rec['title']} ({len(rec['sections'])} sections)")
        build_corpus()
        log(f"done; {fetcher.requests} requests this run")


def save_entry(slug: str, rec: dict[str, Any]) -> None:
    supp_dir = os.path.dirname(raw_path(slug))
    rec = dict(rec)
    rec["supplement_pages"] = []
    for fname in rec["supplements"]:
        p = os.path.join(supp_dir, fname)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                rec["supplement_pages"].append(parse.parse_supplement(f.read(), slug, fname))
    write_json(os.path.join(ENTRIES, f"{slug}.json"), rec)
    write_atomic(os.path.join(ENTRIES, f"{slug}.md"), parse.entry_to_markdown(rec))


def iter_cached_slugs() -> Iterator[str]:
    root = os.path.join(RAW, "entries")
    if os.path.isdir(root):
        for slug in sorted(os.listdir(root)):
            if os.path.exists(raw_path(slug)):
                yield slug


def build_corpus() -> None:
    """sep/data/sep.jsonl: one parsed entry per line, for analysis / embedding pipelines."""
    lines = []
    for slug in iter_cached_slugs():
        p = os.path.join(ENTRIES, f"{slug}.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                lines.append(json.dumps(json.load(f), ensure_ascii=False))
    write_atomic(CORPUS, "\n".join(lines) + ("\n" if lines else ""))
    log(f"corpus: {len(lines)} entries -> {os.path.relpath(CORPUS)}")


def cmd_parse(args: argparse.Namespace) -> None:
    n = 0
    for slug in iter_cached_slugs():
        with open(raw_path(slug), encoding="utf-8") as f:
            save_entry(slug, parse.parse_entry(f.read(), slug))
        n += 1
    log(f"re-parsed {n} cached entries (no network)")
    build_corpus()


def cmd_status(args: argparse.Namespace) -> None:
    index = read_json(INDEX, [])
    state = read_json(STATE, {"entries": {}})
    cached = set(iter_cached_slugs())
    errors = {s: v for s, v in state["entries"].items() if v.get("status") == "error" and s not in cached}
    missing = [e["slug"] for e in index if e["slug"] not in cached]
    print(f"table of contents: {len(index)} entries (fetched {state.get('contents_fetched_at', 'never')})")
    print(f"cached entries:    {len(cached)}")
    print(f"not yet fetched:   {len(missing)}")
    print(f"errors:            {len(errors)}")
    for s, v in list(errors.items())[:20]:
        print(f"  {s}: {v['error']}")
    if missing:
        eta = dt.timedelta(seconds=int(len(missing) * (MIN_DELAY + 0.75)))
        print(f"`make sep-all` would take about {eta} for the remainder")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def net(p: argparse.ArgumentParser) -> None:
        p.add_argument("--delay", type=float, default=MIN_DELAY,
                       help=f"seconds between requests (floor: robots.txt crawl-delay, {MIN_DELAY:.0f}s)")
        p.add_argument("--contact", help="contact info (URL or email) appended to the User-Agent")
        p.add_argument("--refresh-index", action="store_true", help="re-download the table of contents")

    p = sub.add_parser("index", help="fetch the table of contents -> data/index.json")
    net(p)
    p.set_defaults(func=cmd_index)

    p = sub.add_parser("fetch", help="download + parse entries (cached ones are skipped)")
    net(p)
    p.add_argument("slugs", nargs="*", help="entry slugs, e.g. zombies (from .../entries/zombies/)")
    p.add_argument("--all", action="store_true", help="every entry in the table of contents")
    p.add_argument("--limit", type=int, default=0, help="fetch at most N entries this run")
    p.add_argument("--refresh", action="store_true", help="re-download even if cached")
    p.add_argument("--older-than", type=float, default=float("inf"), metavar="DAYS",
                   help="re-download cached copies older than DAYS")
    p.add_argument("--supplements", action="store_true",
                   help="also fetch same-directory pages (notes.html, supplements)")
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("parse", help="re-parse every cached page (offline)")
    p.set_defaults(func=cmd_parse)

    p = sub.add_parser("status", help="show crawl progress")
    p.set_defaults(func=cmd_status)

    args = ap.parse_args(argv)
    if args.cmd == "index":
        with CrawlLock():
            args.func(args)
    else:
        args.func(args)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\ninterrupted; progress is saved, re-run the same command to resume")
