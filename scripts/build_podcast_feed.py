#!/usr/bin/env python3
"""Build the public RSS feed from the website's show notes and measured audio metadata."""

import argparse
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import urlsplit


DOCS = Path(__file__).resolve().parents[1] / "docs"
SITE = "https://grill.fcp.cafe/"
CDN = "https://cdn.fcp.cafe/grill/"
ITUNES = "http://www.itunes.com/dtds/podcast-1.0.dtd"
ATOM = "http://www.w3.org/2005/Atom"
MEDIA_TYPES = {".m4a": "audio/mp4", ".mp3": "audio/mpeg"}
EPISODE_TYPES = {
    "D5rKEubfyLs": "trailer",  # First public tease of the returning show
    "QZ9xCgDJI30": "bonus",    # Companion tutorials share the main episode number
    "i5slV2X6emQ": "bonus",
}


def page_url(path):
    slug = path.relative_to(DOCS).with_suffix("").as_posix().replace(" ", "-")
    return SITE + slug + "/"


def catalog_notes():
    notes = {}
    for path in (DOCS / "episodes").glob("*/episode-*.md"):
        number = int(path.stem.removeprefix("episode-"))
        with path.open(encoding="utf-8") as stream:
            intro = []
            for line in stream:
                if line.startswith("## "):
                    break
                intro.append(line)
        match = re.search(r"^\*\*FCG\d+ - (.+?)\*\*\s*\n(.*?)^---",
                          "".join(intro), re.MULTILINE | re.DOTALL)
        if not match:
            raise ValueError(f"Missing archive title or show notes in {path}")
        title, description = match.groups()
        description = re.sub(r"\[([^\]]+)\]\(https?://[^)]+\)", r"\1", description)
        notes[number] = dict(title=title, description=description.strip() or title,
                             episode=number, link=page_url(path))

    for path in (DOCS / "new-episodes").glob("*/*.md"):
        if path.stem.lower() in {"readme", "index"}:
            continue
        body = path.read_text(encoding="utf-8").partition("\n## Transcription")[0]
        heading = re.search(r"^# (.+)$", body, re.MULTILINE)
        summary = re.search(r"^## Description\n(.*?)(?=^## |\Z)", body, re.MULTILINE | re.DOTALL)
        video = re.search(r"^## Watch\s+https://www\.youtube\.com/watch\?v=([\w-]{11})$",
                          body, re.MULTILINE)
        if not heading or not summary or not video:
            raise ValueError(f"Missing title, description or watch URL in {path}")
        title = heading[1]
        description = summary[1].strip().removesuffix("---").rstrip()
        if not description:
            raise ValueError(f"Empty episode description in {path}")
        identifier = video[1]
        if identifier in notes:
            raise ValueError(f"Duplicate video in show notes: {identifier}")
        number = re.match(r"^FCG-(\d+):\s*", title)
        notes[identifier] = dict(title=title[number.end():] if number else title,
                                 description=description, link=page_url(path),
                                 episode=int(number[1]) if number else None)
    return notes


def public_url(value):
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.hostname or any(c.isspace() for c in value):
        raise ValueError(f"Expected an absolute HTTPS URL: {value}")
    return value


def feed_xml(records, base_url, feed_url, artwork_url):
    if not records:
        raise ValueError("No audio episodes in manifest")
    ET.register_namespace("itunes", ITUNES)
    ET.register_namespace("atom", ATOM)
    rss = ET.Element("rss", version="2.0", attrib={"xmlns:content": "http://purl.org/rss/1.0/modules/content/"})
    channel = ET.SubElement(rss, "channel")
    name = "Final Cut Grill"
    ET.SubElement(channel, "title").text = name
    ET.SubElement(channel, "link").text = SITE
    ET.SubElement(channel, "description").text = (
        "Chris Fenwick talks with film and video editors about the work they make in Final Cut Pro "
        "and how they make it."
    )
    ET.SubElement(channel, "language").text = "en-US"
    ET.SubElement(channel, f"{{{ATOM}}}link", href=public_url(feed_url), rel="self", type="application/rss+xml")
    ET.SubElement(channel, f"{{{ITUNES}}}author").text = "Chris Fenwick"
    ET.SubElement(channel, f"{{{ITUNES}}}type").text = "episodic"
    arts = ET.SubElement(channel, f"{{{ITUNES}}}category", text="Arts")
    ET.SubElement(arts, f"{{{ITUNES}}}category", text="Visual Arts")
    ET.SubElement(channel, f"{{{ITUNES}}}category", text="TV & Film")
    ET.SubElement(channel, f"{{{ITUNES}}}explicit").text = "true"
    ET.SubElement(channel, f"{{{ITUNES}}}image", href=public_url(artwork_url))
    image = ET.SubElement(channel, "image")
    for tag, value in (("url", artwork_url), ("title", name), ("link", SITE)):
        ET.SubElement(image, tag).text = value

    notes = catalog_notes()
    items = []
    guids = set()
    urls = set()
    for record in records:
        video = record.get("video_id")
        source = video or record["episode"]
        metadata = {**notes.get(source, {}), **record}
        number = metadata.get("episode")
        identifier = f"youtube/{video}" if video else f"archive/{number}"
        guid = record.get("guid") or SITE + "podcast/" + identifier
        url = record.get("url") or base_url + "/" + record["filename"]
        public_url(url)
        if guid in guids or url in urls:
            raise ValueError(f"Duplicate GUID or enclosure URL for {source}")
        guids.add(guid)
        urls.add(url)
        media_type = MEDIA_TYPES[Path(urlsplit(url).path).suffix.lower()]
        length = record["length"]
        if type(length) is not int or length < 1:
            raise ValueError(f"Missing or invalid byte length for {source}")

        item = ET.Element("item")
        ET.SubElement(item, "title").text = metadata["title"]
        ET.SubElement(item, "description").text = metadata["description"]
        if metadata.get("link"):
            ET.SubElement(item, "link").text = metadata["link"]
        ET.SubElement(item, "guid", isPermaLink="false").text = guid
        ET.SubElement(item, "enclosure", url=url, length=str(length), type=media_type)
        when = datetime.fromisoformat(record["published"].replace("Z", "+00:00"))
        if when.utcoffset() is None:
            raise ValueError(f"Missing time zone in publication date for {source}")
        ET.SubElement(item, "pubDate").text = format_datetime(when.astimezone(timezone.utc))
        if number is not None:
            ET.SubElement(item, f"{{{ITUNES}}}episode").text = str(number)
        ET.SubElement(item, f"{{{ITUNES}}}episodeType").text = EPISODE_TYPES.get(video, "full")
        if record.get("duration") is not None:
            duration = record["duration"]
            if type(duration) is not int or duration < 1:
                raise ValueError(f"Invalid audio duration for {source}")
            ET.SubElement(item, f"{{{ITUNES}}}duration").text = str(duration)
        if "explicit" in record:
            if type(record["explicit"]) is not bool:
                raise ValueError(f"Invalid explicit rating for {source}")
            ET.SubElement(item, f"{{{ITUNES}}}explicit").text = str(record["explicit"]).lower()
        items.append((when, number or 0, guid, item))

    for *_, item in sorted(items, reverse=True):
        channel.append(item)
    ET.indent(rss)
    return ET.tostring(rss, xml_declaration=True, encoding="UTF-8") + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSON array of verified audio records")
    parser.add_argument("output", type=Path)
    parser.add_argument("--base-url", default=CDN, help="public directory for new audio files")
    parser.add_argument("--feed-url", help="defaults to feed.xml in the public directory")
    parser.add_argument("--artwork-url", help="defaults to cover.jpg in the public directory")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    try:
        records = json.loads(args.manifest.read_text(encoding="utf-8"))
        data = feed_xml(records, base, args.feed_url or base + "/feed.xml",
                        args.artwork_url or base + "/cover.jpg")
        # Validate serialized text too, including possible control characters in show notes.
        ET.fromstring(data)
        args.output.write_bytes(data)
    except (KeyError, ValueError, OSError, ET.ParseError) as exc:
        parser.exit(1, f"Cannot build podcast feed: {exc}\n")
    print(f"Wrote {len(records)} episodes to {args.output}")


if __name__ == "__main__":
    main()
