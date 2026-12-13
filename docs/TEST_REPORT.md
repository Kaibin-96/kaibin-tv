# Test report — v1.0.0

Executed in the development environment:
- JavaScript syntax checks (app, data and service worker): passed.
- Node test suite: 4/4 passed — unique channel IDs and HTTPS destinations; eight region groups and Astro subscription labels; embedded video ID format and film metadata; PWA asset presence.

Attempted Chromium browser smoke tests with local and intercepted fixtures: navigation blocked by environment administrator policy (`ERR_BLOCKED_BY_ADMINISTRATOR`), before the application loaded. Browser UI behavior, actual API calls, third-party video embedding, PWA installation and deployed GitHub Pages runtime therefore remain unverified here. The supplied browser smoke test is a runnable starting point for validation on a normal local machine (it uses clearly synthetic sample data rather than claiming real titles or broadcasts). Links were curated against official website/documentation search results where available; per-channel playback and regional entitlement were not tested.
