/**
 * Offline reading for the normal browser (not an installed app).
 *
 * The official Docusaurus PWA plugin precaches the whole site only when the
 * site is installed or started with ?offlineMode=true. This extra code covers
 * the other case: pages the student has actually visited are saved as they are
 * loaded, so they open again without a connection.
 *
 * Network first is deliberate: while online the student always gets the newest
 * page. The cached copy is used only when the network fails. That way an old
 * saved page can never quietly replace a newer one.
 *
 * The installed-app case is handled by the plugin itself; we do nothing there
 * because two handlers answering the same request would conflict.
 */
const CACHE_NAME = 'learneasy-visited-v1';
const OLD_CACHES = 'learneasy-visited-';

async function networkFirst(request) {
  const cache = await caches.open(CACHE_NAME);
  try {
    const response = await fetch(request);
    if (response && response.ok && response.type === 'basic') {
      // Clone before returning: the original body is streamed to the browser.
      await cache.put(request, response.clone());
    }
    return response;
  } catch (error) {
    const saved = await cache.match(request);
    if (saved) return saved;
    throw error;
  }
}

export default function registerVisitedPages({offlineMode}) {
  if (offlineMode) return;

  self.addEventListener('activate', (event) => {
    event.waitUntil(
      caches.keys().then((names) =>
        Promise.all(
          names
            .filter((name) => name.startsWith(OLD_CACHES) && name !== CACHE_NAME)
            .map((name) => caches.delete(name)),
        ),
      ),
    );
  });

  self.addEventListener('fetch', (event) => {
    const request = event.request;
    if (request.method !== 'GET') return;
    const url = new URL(request.url);
    if (url.origin !== self.location.origin) return;
    // Never cache the service worker itself or update checks.
    if (url.pathname === '/sw.js' || url.searchParams.has('offlineMode')) return;
    event.respondWith(networkFirst(request));
  });
}
