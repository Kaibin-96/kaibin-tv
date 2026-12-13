# V2 update

Native playback positions are stored in browser LocalStorage. Wikimedia Commons receives search queries. Mux/jsDelivr requests occur only for HLS playback. See [V2_MEDIA.md](V2_MEDIA.md).

# Privacy notes

Kaibin TV has no account server, payment collection, analytics or advertising scripts of its own. Favorites, recent opens, nickname, theme, language and region are stored in browser localStorage. A personal TMDB API key/token is stored only for the browser session; it is sent directly to TMDB and is not exported. Clear the browser's site storage to remove local data. Use the in-app Disconnect TMDB button to clear that credential. Exported JSON backups include the library and profile data, not the key; treat backups as private. The app imports only validated fields from backup files.

Metadata APIs and external artwork receive ordinary browser requests (IP address, requested query or asset and other browser request information). Opening an embedded YouTube player or provider link sends data to that provider under its own policies; YouTube privacy-enhanced embed domain is used but does not guarantee zero tracking. No Astro credentials are accepted by this app. Offline mode caches the app shell only, not videos. GitHub Pages handles site delivery under GitHub's policies.
