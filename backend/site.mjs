import views from './views.mjs';

const holdingPage = `<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SwampWiki · Under construction</title>
<style>
  :root { color-scheme: light dark; }
  body { margin: 0; min-height: 100svh; display: grid; place-items: center; }
  h1 { margin: 1rem; text-align: center; font: 400 clamp(1.5rem, 4vw, 2rem) Georgia, serif; }
</style>
<main><h1>Under construction</h1></main>
</html>`;

export default {
  fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === 'www.swampwiki.com') {
      url.protocol = 'https:';
      url.host = 'swampwiki.com';
      url.port = '';
      return Response.redirect(url.href, 308);
    }
    if (env.UNDER_CONSTRUCTION === 'true') {
      return new Response(request.method === 'HEAD' ? null : holdingPage, {
        status: 503,
        headers: {
          'Content-Type': 'text/html; charset=utf-8',
          'Cache-Control': 'no-store',
          'Retry-After': '3600',
        },
      });
    }
    return views.fetch(request, env);
  },
};
