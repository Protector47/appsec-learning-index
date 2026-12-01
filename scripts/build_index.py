#!/usr/bin/env python3
"""Validate catalog/*.yml and generate the Markdown pages in docs/.

Usage:
  python3 scripts/build_index.py          # validate and write docs/
  python3 scripts/build_index.py --check  # validate and fail if docs/ is stale
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
DOCS = ROOT / "docs"
README = ROOT / "README.md"

# kind id -> section heading used on the class pages
KINDS = {
    "incident": "Incident write ups",
    "research": "Research write ups",
    "talk": "Talks",
    "advisory": "Advisories and official reports",
    "guide": "Guides and cheat sheets",
    "standard": "Standards and specifications",
}
REQUIRED = ["id", "class", "kind", "title", "source", "year", "url",
            "summary", "root_cause", "takeaway"]
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DASHES = re.compile("[\u2013\u2014]")
START = "<!-- index:start -->"
END = "<!-- index:end -->"


def fail(errors):
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    sys.exit(1)


def load():
    classes = yaml.safe_load((CATALOG / "classes.yml").read_text(encoding="utf-8"))
    entries = yaml.safe_load((CATALOG / "entries.yml").read_text(encoding="utf-8"))
    return classes, entries


def validate(classes, entries):
    errors = []
    class_ids = []
    for c in classes:
        for key in ("id", "title", "intro"):
            if not isinstance(c.get(key), str) or not c[key].strip():
                errors.append(f"class {c!r}: missing {key}")
        class_ids.append(c.get("id"))
    if len(set(class_ids)) != len(class_ids):
        errors.append("duplicate class ids")

    seen_ids, seen_urls = set(), set()
    for i, e in enumerate(entries):
        where = f"entry {i} ({e.get('id', '?')})"
        extra = set(e) - set(REQUIRED)
        if extra:
            errors.append(f"{where}: unknown fields {sorted(extra)}")
        for key in REQUIRED:
            if key not in e or e[key] in (None, ""):
                errors.append(f"{where}: missing {key}")
        if errors and errors[-1].startswith(where + ": missing"):
            continue
        if not ID_RE.match(e["id"]):
            errors.append(f"{where}: id must be lowercase kebab case")
        if e["id"] in seen_ids:
            errors.append(f"{where}: duplicate id")
        seen_ids.add(e["id"])
        if e["class"] not in class_ids:
            errors.append(f"{where}: unknown class {e['class']}")
        if e["kind"] not in KINDS:
            errors.append(f"{where}: unknown kind {e['kind']}")
        if not isinstance(e["year"], int) or not 1995 <= e["year"] <= 2100:
            errors.append(f"{where}: year must be an integer")
        if not str(e["url"]).startswith("https://"):
            errors.append(f"{where}: url must use https")
        if e["url"] in seen_urls:
            errors.append(f"{where}: duplicate url")
        seen_urls.add(e["url"])
        for key in ("title", "source", "summary", "root_cause", "takeaway"):
            val = e[key]
            if not isinstance(val, str):
                errors.append(f"{where}: {key} must be a string")
            elif DASHES.search(val):
                errors.append(f"{where}: {key} contains an em or en dash")
            elif "|" in val:
                errors.append(f"{where}: {key} must not contain a pipe character")
        if isinstance(e.get("summary"), str) and len(e["summary"]) > 600:
            errors.append(f"{where}: summary longer than 600 characters")
    for cid in class_ids:
        if not any(e.get("class") == cid for e in entries):
            errors.append(f"class {cid} has no entries")
    if errors:
        fail(errors)


def page_name(n, cid):
    return f"{n:02d}-{cid}.md"


def render_class(c, items):
    lines = [f"# {c['title']}", "", c["intro"].strip(), "",
             "[Back to the index](../README.md)", ""]
    kinds_in_order = [k for k in KINDS if any(i["kind"] == k for i in items)]
    for k in kinds_in_order:
        lines += [f"## {KINDS[k]}", ""]
        group = sorted((i for i in items if i["kind"] == k),
                       key=lambda i: (-i["year"], i["title"].lower()))
        for i in group:
            lines += [
                f"### {i['title']}",
                "",
                f"{i['source']}, {i['year']}. <{i['url']}>",
                "",
                f"- **Summary:** {i['summary'].strip()}",
                f"- **Root cause:** {i['root_cause'].strip()}",
                f"- **Defensive takeaway:** {i['takeaway'].strip()}",
                "",
            ]
    lines += ["---", "",
              "Generated from `catalog/entries.yml` by `scripts/build_index.py`. "
              "Edit the catalog, not this file.", ""]
    return "\n".join(lines)


def render_readme_table(classes, entries):
    rows = ["| Class | Entries | Case studies | Page |",
            "| --- | --- | --- | --- |"]
    for n, c in enumerate(classes, 1):
        items = [e for e in entries if e["class"] == c["id"]]
        cases = sum(1 for e in items if e["kind"] in ("incident", "research", "talk", "advisory"))
        name = page_name(n, c["id"])
        rows.append(f"| {c['title']} | {len(items)} | {cases} | [docs/{name}](docs/{name}) |")
    total_cases = sum(1 for e in entries if e["kind"] in ("incident", "research", "talk", "advisory"))
    rows.append(f"| **Total** | **{len(entries)}** | **{total_cases}** | |")
    return "\n".join(rows)


def build(classes, entries):
    out = {}
    for n, c in enumerate(classes, 1):
        items = [e for e in entries if e["class"] == c["id"]]
        out[DOCS / page_name(n, c["id"])] = render_class(c, items)
    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        fail(["README.md is missing the index markers"])
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    out[README] = f"{head}{START}\n{render_readme_table(classes, entries)}\n{END}{tail}"
    return out


def main():
    check = "--check" in sys.argv
    classes, entries = load()
    validate(classes, entries)
    out = build(classes, entries)
    expected_docs = {p for p in out if p.parent == DOCS}
    stale = []
    for path, text in out.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != text:
            if check:
                stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    extra = [p for p in DOCS.glob("*.md") if p not in expected_docs]
    if check and extra:
        stale += [f"{p.relative_to(ROOT)} (not generated)" for p in extra]
    if stale:
        fail([f"{s} is out of date, run python3 scripts/build_index.py" for s in stale])
    print(f"Catalog OK: {len(entries)} entries in {len(classes)} classes.")


if __name__ == "__main__":
    main()
