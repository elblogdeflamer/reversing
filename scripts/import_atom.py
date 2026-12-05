#!/usr/bin/env python3
"""Convert Blogger's feed.atom export into Jekyll posts."""
from datetime import datetime, timezone
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FEED = ROOT / "feed.atom"
POSTS = ROOT / "_posts"

ATOM = "{http://www.w3.org/2005/Atom}"
BLOGGER = "{http://schemas.google.com/blogger/2018}"

def yaml_string(value):
    # JSON quoted strings are valid YAML strings.
    return json.dumps(value or "", ensure_ascii=False)

def safe_slug(value):
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip().lower())
    return value.strip("-") or "entrada"

def parse_date(value):
    if not value:
        return datetime.now(timezone.utc)
    value = value.replace("Z", "+00:00")
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        result = result.replace(tzinfo=timezone.utc)
    return result

def main():
    if not FEED.exists():
        raise SystemExit("No se encontró feed.atom en la raíz del repositorio.")

    tree = ET.parse(FEED)
    feed = tree.getroot()
    POSTS.mkdir(exist_ok=True)

    # Avoid leaving stale generated posts from a previous feed conversion.
    for old in POSTS.glob("blogger-*.markdown"):
        old.unlink()

    count = 0
    skipped = 0

    for entry in feed.findall(ATOM + "entry"):
        entry_type = (entry.findtext(BLOGGER + "type") or "").upper()
        status = (entry.findtext(BLOGGER + "status") or "").upper()
        trashed = (entry.findtext(BLOGGER + "trashed") or "").strip()

        # Only public Blogger posts belong in Jekyll's post archive.
        if entry_type != "POST" or status != "LIVE" or trashed:
            skipped += 1
            continue

        title = entry.findtext(ATOM + "title") or "Sin título"
        published = entry.findtext(ATOM + "published") or entry.findtext(BLOGGER + "created")
        date = parse_date(published)
        date_prefix = date.strftime("%Y-%m-%d")

        original_path = entry.findtext(BLOGGER + "filename") or ""
        match = re.search(r"/\d{4}/\d{2}/([^/?#]+)", original_path)
        slug = safe_slug(Path(match.group(1)).stem if match else title)
        # Prefix filenames so generated files can be safely replaced on each run.
        filename = f"blogger-{date_prefix}-{slug}.markdown"
        destination = POSTS / filename

        content_node = entry.find(ATOM + "content")
        content = content_node.text if content_node is not None and content_node.text else ""

        description = entry.findtext(BLOGGER + "metaDescription") or ""
        author = entry.findtext(ATOM + "author/" + ATOM + "name") or "Flamer"
        categories = []
        for category in entry.findall(ATOM + "category"):
            term = category.attrib.get("term", "").strip()
            if term and term not in categories:
                categories.append(term)

        # Preserve the original Blogger URL where available.
        permalink = original_path if original_path.startswith("/") else f"/{date:%Y/%m}/{slug}.html"

        front_matter = [
            "---",
            f"title: {yaml_string(title)}",
            f"date: {date.isoformat()}",
            f"author: {yaml_string(author)}",
            f"permalink: {yaml_string(permalink)}",
            "layout: post",
            f"description: {yaml_string(description)}",
            "categories:",
        ]
        if categories:
            front_matter.extend([f"  - {yaml_string(item)}" for item in categories])
        else:
            front_matter.append("  []")
        front_matter.extend(["---", ""])

        destination.write_text("\n".join(front_matter) + content + "\n", encoding="utf-8")
        count += 1

    print(f"Publicaciones Blogger convertidas: {count}")
    print(f"Entradas omitidas (páginas, borradores o eliminadas): {skipped}")
    if count == 0:
        raise SystemExit("No se generaron publicaciones. Revisa el formato de feed.atom.")

if __name__ == "__main__":
    main()
