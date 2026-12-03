# Final Cut Grill

Website for Chris Fenwick's Podcast.

## Audio podcast

The public feed is [Final Cut Grill RSS](https://cdn.fcp.cafe/grill/feed.xml). The media, cover and feed live under `grill/` in the `fcp-cafe` Cloudflare R2 bucket. The cover uses the existing `docs/static/fcp-grill.jpg`.

The [missing recordings checklist](podcast/missing-recordings.md) lists the 55 original episodes still missing audio (23, 25 and 126–178). Episode 179 uses the guest’s live video edition. Its show notes identify the difference from the original podcast edit.

To add a YouTube episode, copy the structure of a recent page in `docs/new-episodes/` into the appropriate ten-episode folder. Use a distinct filename for companion episodes that share a number. The feed uses the page heading as its title, the text under `## Description` as its summary, and the video ID under `## Watch` to match it to the audio. Include the episode’s download link, credits, and transcript on the page.

Set `video_id` to the 11-character YouTube ID. The downloader requires yt-dlp with EJS, Node.js, FFmpeg and ffprobe on your PATH.

```sh
python3 scripts/download_youtube_audio.py "$video_id" /tmp/grill-audio
cf r2 buckets objects upload "grill/youtube-${video_id}.m4a" \
  --bucket-name fcp-cafe --content-type audio/mp4 --file "/tmp/grill-audio/youtube-${video_id}.m4a"
```

Add the JSON record printed by the downloader to `podcast/episodes.json`. It contains the video ID, filename, measured byte length, duration in seconds, and original publication timestamp. Archive records use their existing enclosure URLs and original GUIDs where available. Keep these identifiers stable so subscribers retain their listening history.

Build the feed with Python 3.9 or newer. After verifying that the new audio plays at its public URL, publish the XML to the same bucket.

```sh
python3 scripts/build_podcast_feed.py podcast/episodes.json /tmp/final-cut-grill-feed.xml
cf r2 buckets objects upload grill/feed.xml \
  --bucket-name fcp-cafe --content-type application/rss+xml --file /tmp/final-cut-grill-feed.xml
```

Pushing the show notes to `main` runs the existing GitHub Actions workflow to publish the Retype website.
