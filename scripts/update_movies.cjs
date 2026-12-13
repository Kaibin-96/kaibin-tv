/* Same keyless metadata adapter as the browser; no video source extraction. */
const fs = require('node:fs');
const path = require('node:path');
const V = require('../assets/catalog-v3.js');
const target = path.join(__dirname, '../data/recent-movies.json');
function makeSnapshot(data, now = new Date()) {
  const items = [...new Map((data?.results?.bindings || []).map(V.fromBinding).filter(Boolean).map(x => [x.id, x])).values()];
  if (!items.length) throw Error('Empty or invalid movie response');
  return { updated: now.toISOString(), items };
}
async function main() {
  try {
    const response = await fetch(V.latestUrl(), { headers: {Accept:'application/sparql-results+json', 'User-Agent':'KaibinTV/3.1 (public film metadata)'}, signal: AbortSignal.timeout(45000) });
    if (!response.ok) throw Error('HTTP '+response.status);
    const snapshot = makeSnapshot(await response.json());
    fs.writeFileSync(target+'.tmp', JSON.stringify(snapshot, null, 2)+'\n');
    fs.renameSync(target+'.tmp', target);
    console.log('Updated movie metadata:', snapshot.items.length);
  } catch (e) { console.warn('Movie data unavailable; keeping previous snapshot:', e.message); }
}
if (require.main === module) main();
module.exports = {makeSnapshot};
