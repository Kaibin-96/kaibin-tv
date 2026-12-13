# V2 update

See [V2_MEDIA.md](V2_MEDIA.md) for the additional Commons, HLS, official episode and live sources.

# Data sources and rights

Official source references checked during development (documentation/website discovery, not end-to-end playback verification):

- TVmaze API: https://www.tvmaze.com/api — public schedule/search API, CC BY-SA 4.0. Link to individual TVmaze titles and footer attribution. The API supplies metadata, not video.
- TMDB: https://developer.themoviedb.org/docs/getting-started and https://developer.themoviedb.org/docs/faq — optional personal credential; non-commercial use subject to attribution and terms. This product uses the TMDB API but is not endorsed or certified by TMDB. Watch provider information attributed to JustWatch. Metadata and images are requested from their provider rather than included in the ZIP. Consult current TMDB branding guidelines before public launch; official logo asset not bundled.
- Astro GO: https://www.astro.com.my/product/astrogo and https://www.astro.com.my/support/question/how-do-i-access-astro-go — access depends on active subscription and applicable region.
- RTMKlik: https://rtmklik.rtm.gov.my/ — official RTM broadcaster.
- Tonton: https://browse.tonton.com.my/live — official Media Prima platform.
- Astro AWANI: https://www.astroawani.com/video-terkini — official live TV page.
- sooka: https://sooka.my/ — official platform, mixed access.
- RTHK: https://www.rthk.hk/ — official broadcaster.
- TVB: https://www.mytvsuper.com/en/home/ and https://news.tvb.com/en/ — official TVB services; availability may be limited to Hong Kong/Macau depending on plan.
- ViuTV: https://viu.tv/ — official broadcaster.
- HOY: https://hoy.tv/live?channel_no=77 — official live page.
- CCTV: https://tv.cctv.com/live/ — official channel directory.
- CGTN: https://www.cgtn.com/tv — official live page.
- CNA: https://www.channelnewsasia.com/watch and https://www.youtube.com/watch?v=-PWMxjBgr0k — official live destination; YouTube event ID can change or be blocked for embedding.
- mewatch: https://www.mewatch.sg/list/Live-TV-137962 — official live TV directory.
- KBS: https://kbsworld.kbs.co.kr/ — official KBS World service.
- Blender Studio: https://studio.blender.org/films/ — publicly published open movies. Official YouTube uploads: CHARGE (UXqq0ZvbOnk), Spring (WhWc3b3KhnY), Sprite Fright (_cMxraX_5RE). Spring is CC BY 4.0; consult each film's creator license for reuse. We embed the official player instead of redistributing files.

Additional official provider homepages are maintained in `assets/data.js`. They are links, not a verified direct-stream registry. Access classifications refer to the destination's general service type; specific channels or shows may be unavailable or require authentication. Provider brand names and titles are descriptive references, not ownership claims. No scraped Gimy sources, third-party unauthorized M3U playlists, DRM bypass, or rebroadcasting are included.

## V3 additions (reviewed 2026-12-13)

- Wikidata SPARQL and Action APIs: https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/API — film metadata (CC0 structured data); no playback. Query coverage depends on Wikidata, and no movie popularity score is implied.
- Jikan: https://docs.api.jikan.moe/ — unofficial MyAnimeList metadata API; terms https://jikan.moe/terms; no playback.
- Official YouTube Atom topic described at https://developers.google.com/youtube/data/guides/push_notifications. Daily build only reads public metadata for six named channels. The videos remain at the official YouTube embed.
- iQIYI Movie Theater: https://www.youtube.com/channel/UCZ8ZJNzzIiDQFuGxdGTyWcQ; The Abyss Rescue https://www.youtube.com/watch?v=1qF0uiiuF3k.
- YOUKU SUSPENSE: https://www.youtube.com/channel/UCDyMUzlmyxAYiMravkxdDLQ; The Legend of Heijin Village https://www.youtube.com/watch?v=lWH8PsbC6DM.
- YOUKU English: https://www.youtube.com/channel/UCI70JGG0hJS306Q-hGWfB7Q; Hidden Love EP01/02 https://www.youtube.com/watch?v=guO5E88iiYA and https://www.youtube.com/watch?v=Lfg8OOHbEpk.
- Mosfilm: https://www.youtube.com/channel/UCm5U4zqpahzyNXBv5ZT51Jw; Stalker https://www.youtube.com/watch?v=UPerb922QGM, Solaris https://www.youtube.com/watch?v=Z8ZhQPaw4rE, Ivan Vasilievich https://www.youtube.com/watch?v=l7eIIIPBNUc, The Cranes Are Flying https://www.youtube.com/watch?v=2rINnJat-5k.
- Korean Film Archive: https://eng.koreafilm.or.kr/; official https://www.youtube.com/channel/UCvH6u_Qzn5RQdz9W198umDw.
- 8TV News: https://www.youtube.com/channel/UCJZTvwnKU0PBH4dhDJkFyZw.
- Dated US release schedule snapshot: https://www.moviefone.com/movies/upcoming-movie-releases/2026/december/ — upcoming dates as of 2026-12-13, may change, not Malaysian dates, no playback.

Publisher pages were checked as sources, not tested for embedding or playback from Malaysia. All playback remains governed by the publisher; neither recent upload nor a title containing "full movie" is proof of regional availability.
