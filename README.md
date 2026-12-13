# Kaibin TV — v3.1 Automatic Catalog Edition

A bilingual, Netflix-inspired web application for entertainment discovery, open films, official publisher uploads and television destinations. Designed for GitHub Pages without a paid application server. This is an independent, AI-assisted portfolio project, not an affiliated broadcaster or a repository of commercial video files.

## Quick start

Use an existing GitHub Pages repository, or serve the extracted directory locally with `python -m http.server 8000`. Open `http://localhost:8000` in a browser. Internet access is necessary for catalogs and streaming. The header displays **3.1**. The movie page has a curated film shelf even if all APIs fail, and no longer requires a TMDB key for discovery.

## Capabilities

- 14 inherited Blender open-film entries, six additional curated publisher movie entries, four official episode entries (two inherited), including a two-episode selector for Hidden Love. Actual playback is subject to publisher permissions and location. Open-film entries with missing metadata can fail; use the source link.
- Keyless Wikidata film release metadata (up to 45 recent results, not a popularity chart), bilingual entity lookup, Jikan anime metadata and TVmaze schedules. Optional personal TMDB token adds commercial title metadata and official trailers, not full films.
- Six allowlisted publisher channel feeds: iQIYI Movie Theater, YOUKU English, YOUKU SUSPENSE, Mosfilm, Korean Film Archive and 8TV News. GitHub Actions refreshes public upload metadata hourly, once Pages uses the Actions publishing source. These uploads may be clips, news, trailers or full videos. They are never automatically identified as full films. Explicit members-only title markers are excluded but availability is ultimately enforced by YouTube.
- Movie filters, integrated search, native media resume, next-episode button for known adjacent episodes, official iframe playback, bilingual UI, favorites and local history. Inherited HLS demo and native/direct-file fallback for specific open assets remain. Subtitle/audio controls depend on the media and official player; automatic YouTube episode advance is not implemented.
- Official broadcaster directory for Malaysia, Hong Kong, China and more. Some entries support in-page video; most are official destinations. Astro GO requires the appropriate subscription.
- PWA shell, versioned assets and network-first service worker; no cloud account, no synchronized playback history, no video hosting, no source extraction or paywall bypass.

## Architecture

```text
Browser / GitHub Pages
  |-- local curated catalog (open films + official YouTube IDs)
  |-- keyless metadata adapters (Wikidata / Jikan / TVmaze)
  |-- optional TMDB metadata adapter
  |-- licensed Commons video adapter / native video / HLS demo
  |-- official publisher iframe / external broadcaster links
  |-- localStorage: favorites, history, resume and metadata cache
  `-- data/official-uploads.json + data/recent-movies.json (scheduled build)
         `-- GitHub Actions -> approved YouTube Atom feeds -> static Pages artifact
```

## Deployment

Switch Settings → Pages → Source to **GitHub Actions**, then run **Kaibin TV automatic catalog and Pages** once. The workflow is enabled by default unless `KTV_AUTO_FEEDS=false`. It is scheduled at minute 17 of each hour (UTC and Malaysia time). It fetches allowlisted publisher uploads and recent Wikidata film metadata, restores the last available snapshot via Actions cache, and publishes static JSON. Cache eviction and upstream failures may still leave empty snapshots. The browser refreshes catalogs every 30 minutes while visible and not playing a modal; it refreshes publisher uploads again on returning to the tab. New film metadata does not imply full playback rights. GitHub may delay scheduled runs or disable them after 60 days of inactivity in public repositories. See [upgrade guide](docs/UPGRADE_ZH.md). No new paid server is required.

## Tests

```sh
node --test tests/*.test.cjs
python -m unittest discover -s tests -p 'test_*.py'
```

See [test report](docs/TEST_REPORT.md) for the verification boundary. The browser smoke test requires Python Playwright and Chromium, and has not passed in the restricted development environment. No live video availability guarantee is made.

## Source and rights policy

See [sources](docs/DATA_SOURCES.md). No copied commercial movies, unlicensed IPTV playlists, unauthorized TVBox resources, subscription bypasses or stream extraction. This project embeds approved publisher players, not direct extracted commercial stream URLs. Provider rights and regional restrictions apply. Wikimedia license metadata must be checked per file. All provider names and marks belong to their owners. Metadata images and video are not redistributed in this repository. Third-party API terms apply; TMDB is optional and keys must not be committed. Project source-code licensing remains the repository owner's decision.
