#!/usr/bin/env python3
"""Dependency-free checks for the static speaking portfolio."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class DocumentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.references: list[str] = []
        self.has_title = False
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.errors.append(f"duplicate id #{element_id}")
            self.ids.add(element_id)

        if tag == "title":
            self.has_title = True

        attribute = "src" if tag in {"script", "img"} else "href"
        if tag in {"a", "link", "script", "img"} and values.get(attribute):
            self.references.append(values[attribute] or "")


def resolve_reference(document: Path, reference: str) -> Path | None:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("mailto:", "tel:")):
        return None

    raw_path = unquote(parsed.path)
    if not raw_path:
        return None

    candidate = SITE / raw_path.lstrip("/") if raw_path.startswith("/") else document.parent / raw_path
    candidate = candidate.resolve()

    try:
        candidate.relative_to(SITE.resolve())
    except ValueError:
        raise ValueError(f"reference escapes site root: {reference}")

    if candidate.is_dir() or raw_path.endswith("/"):
        candidate /= "index.html"
    return candidate


def main() -> int:
    failures: list[str] = []
    documents = sorted(SITE.rglob("*.html"))

    if not documents:
        failures.append("no HTML documents found")

    for document in documents:
        parser = DocumentParser()
        parser.feed(document.read_text(encoding="utf-8"))
        relative = document.relative_to(ROOT)

        if not parser.has_title:
            failures.append(f"{relative}: missing <title>")

        failures.extend(f"{relative}: {error}" for error in parser.errors)

        for reference in parser.references:
            try:
                target = resolve_reference(document, reference)
            except ValueError as error:
                failures.append(f"{relative}: {error}")
                continue

            if target is not None and not target.exists():
                failures.append(f"{relative}: missing target for {reference!r}")

    if failures:
        print("Site validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    asset_count = sum(1 for path in SITE.rglob("*") if path.is_file())
    print(f"Validated {len(documents)} HTML documents and {asset_count} published files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

