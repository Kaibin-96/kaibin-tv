# Kaibin TV

**Discover. Watch officially. Stay up to date.**

A responsive, Malaysia-first entertainment discovery and official live television directory, built as a static Progressive Web App. Kaibin TV brings TV schedules, movie discovery, publicly published films and broadcaster destinations together in a Netflix-inspired, bilingual interface. This is an independent personal software engineering project with AI-assisted development; it is not affiliated with any broadcaster or streaming service.

![Version](https://img.shields.io/badge/version-1.0.0-e52543) ![Platform](https://img.shields.io/badge/platform-Web%20%7C%20PWA-34343f) ![Hosting](https://img.shields.io/badge/hosting-GitHub%20Pages-34343f)

## Try it

After the repository is published and Pages is enabled, the intended URL is `https://kaibin-96.github.io/kaibin-tv/`. This is a proposed URL, not a claim that it is deployed. See [deployment guide](docs/DEPLOY_ZH.md).

## What is included

| Area | Implementation |
| --- | --- |
| Interface | Responsive dark/light theme, Chinese/English navigation, featured hero, poster rows, title detail dialogs |
| TV catalog | TVmaze public API, daily web and selected country schedules, title search and episode metadata |
| Movies | Optional user-provided TMDB API credential; new releases, weekly trending movies and series, multilingual search and watch-provider lookup |
| Live TV | 61 curated official channel or package destinations across eight region groups; region, genre and access filters |
| Embedded playback | Three full Blender Studio shorts and the identified official CNA YouTube livestream, subject to publisher embedding/availability |
| Sports | Official RTM, Astro, sooka, CCTV and other broadcaster destinations; subscriptions and geography apply |
| Personal library | Favorites, recently opened titles, local recommendations, profile nickname, backup export/import |
| Programme guide | TVmaze episodes by date and country with Malaysia-time display, plus official broadcaster guide links |
| PWA | Installable manifest and offline app shell; remote videos and data require network |
| Engineering | Static hosting, unit checks, browser smoke test script, documentation and GitHub Actions |

## Quick start

No Node dependencies or build step are required. Open a terminal in the repository root and run:

```sh
python -m http.server 8000
```

Open `http://localhost:8000`. Opening index.html directly can work for some features but the local HTTP server is recommended for browser API and service-worker behavior.

### Optional movie catalog

1. Apply for a personal TMDB API credential in your TMDB account. See [official API docs](https://developer.themoviedb.org/docs/getting-started).
2. Open the K avatar in Kaibin TV and enter your own API key (v3) or read-access token; select your viewing region.
3. Save. Kaibin TV requests metadata directly from TMDB. The credential is held in browser session storage, not committed to this repository. Client-side storage is not a secret vault; use a server-side credential proxy if a shared catalog is needed in a future deployment. Do not enter an account password or an Astro login here.

TVmaze schedules and official links do not need a key. Current commercial movies are metadata-only: Kaibin TV does not provide unauthorized full movies. The public static site does not provide a shared TMDB credential or proxy.

## Architecture

```mermaid
flowchart TD
  A[Browser / PWA] --> B[Hash router + UI]
  B --> C[Catalog adapter]
  C --> D[TVmaze public API]
  C --> E[Optional TMDB API]
  B --> F[Curated official directory]
  F --> G[Provider website]
  B --> H[Official YouTube embed]
  B --> I[LocalStorage library]
  I --> J[JSON backup]
  A --> K[Service worker / app shell]
```

The browser calls metadata providers directly, never proxies commercial video, and never stores payment credentials. Providers handle authentication, playback, entitlements, advertising and geography. The TVmaze catalog is cached locally with a timestamp for fallback. The service worker caches only same-origin app assets; no streaming media is downloaded or cached by this project.

## Directory structure

```text
kaibin-tv/
├── index.html
├── assets/
│   ├── app.js          # Router, metadata adapters, library, UI
│   ├── data.js         # Official channel / provider directory
│   ├── style.css       # Responsive visual system
│   └── icon*           # Original Kaibin TV PWA icon
├── manifest.webmanifest
├── sw.js
├── .github/workflows/ci.yml
├── tests/
│   ├── data.test.cjs
│   └── browser_smoke.py
├── docs/
│   ├── DEPLOY_ZH.md
│   ├── DATA_SOURCES.md
│   ├── PRIVACY.md
│   └── TEST_REPORT.md
└── README.md
```

## Testing

```sh
node --check assets/app.js
node --check assets/data.js
node --check sw.js
node --test tests/data.test.cjs
```

Optional browser smoke test (synthetic fixtures, not real listings): `pip install playwright`, `python -m playwright install chromium`, `python tests/browser_smoke.py`. See [test report](docs/TEST_REPORT.md) for verified results and limitations.

## Known limitations / roadmap

- Content is not hosted by Kaibin TV. The project is not a replacement for an Astro subscription or commercial streaming accounts.
- Most live-TV entries navigate to a broadcaster's official site or channel directory; not all offer a direct playable stream or operate continuously. Some entries are service/package groupings. No universal channel status monitor is claimed, because browser CORS and provider restrictions prevent reliable validation. The app displays metadata API connection status only.
- TVmaze coverage varies across countries, notably some Asian markets. Optional TMDB improves discovery but does not supply video rights or guaranteed availability. API outages and rate limits can affect freshness. Catalog updates on open, refresh, and every 30 minutes in a visible tab.
- Local history tracks user-initiated playback or outgoing official links, not actual remote playhead position. Recommendations use a simple local genre preference heuristic, not a machine-learning model. Account login and automatic cloud synchronization are not implemented; backups are manual.
- Future: independently licensed streaming agreements, expanded regional metadata adapters, permissioned EPG feed, more detailed watch progress with authorized player SDKs, backend-based authentication and synced libraries, and browser regression CI.

## Sources, legal and privacy

See [data sources and attribution](docs/DATA_SOURCES.md) and [privacy](docs/PRIVACY.md). TVmaze data is licensed CC BY-SA 4.0. This product uses the TMDB API but is not endorsed or certified by TMDB. Watch provider data in TMDB comes from JustWatch. Blender Studio films remain licensed by their creators, and YouTube playback uses the official player. Channel/provider names are used descriptively; no affiliation is implied. No commercial content is redistributed. Source-code license choice remains with the repository owner; third-party data and media retain their own terms.
