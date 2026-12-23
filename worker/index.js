// Safari only plays video from servers that answer partial ("Range") requests.
// Cloudflare's static files always send the whole file, so this answers them for .mp4 only.
export default {
  async fetch(request, env) {
    const range = request.headers.get('Range');
    if (!range || request.method !== 'GET' || !new URL(request.url).pathname.endsWith('.mp4')) return env.ASSETS.fetch(request);
    const full = await env.ASSETS.fetch(new Request(request.url));
    if (full.status !== 200) return full;
    const buf = await full.arrayBuffer(), size = buf.byteLength;
    const headers = new Headers(full.headers);
    headers.set('Accept-Ranges', 'bytes');
    const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
    if (!m || (!m[1] && !m[2])) { headers.set('Content-Length', size); return new Response(buf, { headers }); }
    let start = m[1] ? Number(m[1]) : Math.max(0, size - Number(m[2]));
    let end = m[1] && m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
    if (start >= size || start > end) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${size}` } });
    headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
    headers.set('Content-Length', end - start + 1);
    return new Response(buf.slice(start, end + 1), { status: 206, headers });
  },
};
