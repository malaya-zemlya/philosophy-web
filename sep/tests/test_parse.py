import os
import sys
from typing import Any

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import parse  # noqa: E402

FIXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")


def _read(name: str) -> str:
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as f:
        return f.read()


@pytest.fixture(scope="module")
def entry() -> dict[str, Any]:
    return parse.parse_entry(_read("entry.html"), "zombies")


@pytest.fixture(scope="module")
def contents() -> list[dict[str, str]]:
    return parse.parse_contents(_read("contents.html"))


def test_metadata(entry: dict[str, Any]) -> None:
    assert entry["title"] == "Zombies"
    assert entry["authors"] == ["Doe, Jane", "Roe, Richard"]
    assert entry["first_published"] == "2003-09-08"
    assert entry["last_modified"] == "2023-03-01"
    assert entry["url"] == "https://plato.stanford.edu/entries/zombies/"


def test_preamble_links_are_absolute(entry: dict[str, Any]) -> None:
    assert "*exactly*" in entry["preamble"]
    assert "(https://plato.stanford.edu/entries/qualia/)" in entry["preamble"]


def test_sections_split_and_numbered(entry: dict[str, Any]) -> None:
    titles = [(s["number"], s["title"], s["level"], s["anchor"]) for s in entry["sections"]]
    assert titles == [
        ("", "", 1, ""),
        ("1", "The idea of zombies", 1, "Ide"),
        ("1.1", "Conceivability", 2, "Con"),
        ("", "Conclusion", 1, "Con2"),
    ]
    assert entry["sections"][0]["markdown"] == "Orphan lead text."
    assert "Inside a wrapper div." in entry["sections"][2]["markdown"]


def test_latex_not_escaped(entry: dict[str, Any]) -> None:
    assert r"\( x_i * y \)" in entry["sections"][1]["markdown"]


def test_bibliography_whitespace_collapsed(entry: dict[str, Any]) -> None:
    assert entry["bibliography"] == [
        "Chalmers, D., 1996, *The Conscious Mind*, Oxford.",
        "Kirk, R., 1974, “Zombies v. materialists”.",
    ]


def test_related_deduplicated(entry: dict[str, Any]) -> None:
    assert entry["related"] == ["qualia", "dualism"]


def test_supplements_and_external_links(entry: dict[str, Any]) -> None:
    assert entry["supplements"] == ["notes.html"]
    assert entry["other_internet_resources"] == [{"text": "Zombie page", "href": "http://example.org/z"}]


def test_contents_prefers_main_listing_over_stub(contents: list[dict[str, str]]) -> None:
    by_slug = {e["slug"]: e for e in contents}
    assert set(by_slug) == {"abduction", "essential-accidental"}
    assert by_slug["essential-accidental"]["title"] == "essential vs. accidental properties"
    assert by_slug["essential-accidental"]["authors"] == "Teresa Robertson and Philip Atkins"


@pytest.mark.parametrize("url,slug", [
    ("https://plato.stanford.edu/entries/zombies/#Foo", "zombies"),
    ("https://plato.stanford.edu/contents.html", None),
    ("https://example.org/entries/zombies/", None),
])
def test_slug_from_url(url: str, slug: str | None) -> None:
    assert parse.slug_from_url(url) == slug


def test_markdown_rendering(entry: dict[str, Any]) -> None:
    md = parse.entry_to_markdown(entry)
    assert md.startswith("---\nslug: zombies\n")
    assert "## 1. The idea of zombies" in md
    assert "### 1.1 Conceivability" in md
    assert "## Bibliography" in md
