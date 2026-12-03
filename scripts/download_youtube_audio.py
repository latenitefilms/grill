#!/usr/bin/env python3
"""Download one Final Cut Grill YouTube episode and print its podcast manifest record."""

import argparse
import json
import os
import re
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def video_id(url):
    parsed = urlsplit(url)
    if parsed.hostname == "youtu.be":
        identifier = parsed.path.lstrip("/")
    elif parsed.hostname in {"youtube.com", "www.youtube.com", "m.youtube.com"} and parsed.path == "/watch":
        identifier = parse_qs(parsed.query).get("v", [""])[0]
    else:
        identifier = url
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", identifier):
        raise argparse.ArgumentTypeError("expected a YouTube watch URL, short URL, or video ID")
    return identifier


def duration_for(path, expected):
    output = subprocess.check_output([
        "ffprobe", "-v", "error", "-count_packets", "-show_entries",
        "stream=codec_name,nb_frames,nb_read_packets:format=duration",
        "-of", "json", str(path),
    ])
    probe = json.loads(output)
    if [stream["codec_name"] for stream in probe["streams"]] != ["aac"]:
        raise ValueError(f"{path.name} must contain one AAC audio track")
    track = probe["streams"][0]
    if int(track["nb_read_packets"]) != int(track["nb_frames"]):
        raise ValueError(f"{path.name} is missing audio packets")
    seconds = round(float(probe["format"]["duration"]))
    if seconds < 1 or abs(seconds - expected) > 5:
        raise ValueError(f"{path.name} runs for {seconds}s, YouTube reports {expected}s")
    return seconds


def download(identifier, directory):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"youtube-{identifier}.m4a"
    with tempfile.TemporaryDirectory(dir=directory) as staging:
        command = [
            "yt-dlp", "--ignore-config", "--no-playlist", "--js-runtimes", "node",
            "--print", "%(.{id,duration,timestamp})j",
        ]
        if target.exists():
            command.append("--skip-download")
        else:
            command.extend([
                "--no-simulate", "-f", "bestaudio[ext=m4a]/bestaudio",
                "-x", "--audio-format", "m4a", "-P", staging, "-o", "youtube-%(id)s.%(ext)s",
            ])
        command.append(f"https://www.youtube.com/watch?v={identifier}")
        info = json.loads(subprocess.check_output(command))
        if info["id"] != identifier:
            raise ValueError("YouTube returned a different video ID")
        staged = Path(staging) / target.name
        if staged.exists():
            duration = duration_for(staged, info["duration"])
            try:
                os.link(staged, target)
            except FileExistsError:
                duration = duration_for(target, info["duration"])
        else:
            duration = duration_for(target, info["duration"])
        return {
            "video_id": identifier,
            "filename": target.name,
            "length": target.stat().st_size,
            "duration": duration,
            "published": datetime.fromtimestamp(info["timestamp"], timezone.utc).isoformat(),
        }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Requires yt-dlp with EJS, Node.js, ffmpeg and ffprobe on PATH.",
    )
    parser.add_argument("video", type=video_id, help="YouTube watch URL or ID")
    parser.add_argument("directory", type=Path, help="local directory for the M4A")
    args = parser.parse_args()
    try:
        record = download(args.video, args.directory)
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Cannot import episode audio: {exc}\n")
    print(json.dumps(record))


if __name__ == "__main__":
    main()
