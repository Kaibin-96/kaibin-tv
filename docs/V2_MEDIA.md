# V2.0 media architecture

```
UI → curated catalog + Commons search adapter → source selection
   → verified-source WebM/MP4 (HTML video) / Mux HLS demo / official YouTube iframe
   → browser playback controls → local native-video position
   → source credits + license links + error/fallback state
TVmaze / optional TMDB → metadata and schedule only (separate from playability)
```

- `assets/open-media.js` contains 14 curated Blender open films and a Commons Action API adapter. Titles were checked against https://commons.wikimedia.org/wiki/Category:Blender_movies and https://studio.blender.org/films/. Actual license metadata, media URLs and thumbnails are fetched on load. The Commons filter admits CC BY, CC BY-SA and CC0 labels; this is not a legal guarantee and source credits/terms still apply. Search may return clips, not full movies.
- https://www.mediawiki.org/wiki/API:Imageinfo and https://www.mediawiki.org/wiki/API:Cross-site_requests document metadata and anonymous CORS access. No API key required.
- Official public episode uploads: YOUKU (Irreplaceable EP01, https://www.youtube.com/watch?v=I8XOZqplonI) and 8TV (My Star Family EP1, https://www.youtube.com/watch?v=36n-nT-NCcM). Only selected episodes, not complete series; playback/embedding is at publisher discretion. These are not claimed as Creative Commons works.
- Official public YouTube live references: CNA https://www.youtube.com/watch?v=-PWMxjBgr0k and France 24 https://www.youtube.com/watch?v=HvZt-nh9sGg. IDs can expire. No real-time live check is claimed.
- HLS: Big Buck Bunny uses the public Mux player-test stream documented in https://github.com/video-dev/streams and https://github.com/pbs/test-streams. Native HLS when available, otherwise pinned hls.js 1.6.19 (https://github.com/video-dev/hls.js/releases/tag/v1.6.19). Direct Commons file is the fallback. The HLS test source is not a commercial IPTV service. On failure the UI shows a retry/source option or uses a curated backup; no stream extraction or geo/DRM bypass. Native player positions are stored locally; official iframes do not expose progress here. Some videos are high-resolution originals, so slower connections may struggle.
- Video media is delivered directly by the original host; no video is hosted on GitHub. No proxy, scraping of commercial players, paid channel bypass, or unlicensed catalog. Rights holders can change availability at any time.
- Privacy: Commons receives search terms and media requests. Mux and jsDelivr receive requests only when their HLS playback is selected. Official YouTube embeds may have ads, cookies and restrictions; only loaded after user requests playback.
