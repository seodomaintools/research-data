#!/usr/bin/env python3
"""One polite visit to the home pages of the most-used domains, to see how they're set up for search.
Usage: python3 scripts/homepage-scan.py 5000 out.jsonl     Resumable. Skips sites whose robots.txt keeps all crawlers off the home page."""
import asyncio, aiohttp, csv, json, re, sys, os, html, time
from urllib.parse import urlsplit, urljoin
N, OUT = int(sys.argv[1]), sys.argv[2]
UA = 'Mozilla/5.0 (compatible; SEODomainTools-Research/1.0; +https://seodomaintools.com/research/)'
doms = [r[-1].strip() if not r[0].strip().isdigit() else r[1].strip() for r in csv.reader(open('domains.csv')) if r and '.' in ''.join(r)][:N]
done = {json.loads(l)['d'] for l in open(OUT)} if os.path.exists(OUT) else set()
def closed(txt):
    g, on, dis = [], False, False
    for l in txt.splitlines():
        l = l.split('#')[0].strip()
        if ':' not in l: continue
        k, v = [x.strip() for x in l.split(':', 1)]; k = k.lower()
        if k == 'user-agent':
            if g and g[-1] == 'r': on = False
            on = on or v == '*'; g.append('u')
        elif k in ('allow', 'disallow'):
            g.append('r')
            if on and k == 'disallow' and v == '/': dis = True
            if on and k == 'allow' and v in ('/', '/$'): return False
    return dis
async def get(s, u, cap=1500000):
    t = time.time()
    async with s.get(u, max_redirects=8) as r:
        first = round((time.time() - t) * 1000); b = await r.content.read(0) ; buf = bytearray()
        async for c in r.content.iter_chunked(65536):
            buf += c
            if len(buf) > cap: break
        return r, bytes(buf), first
async def one(s, d, sem, f):
    async with sem:
        o = {'d': d}
        try:
            async with asyncio.timeout(45):
                r, b, ms = await get(s, f'http://{d}/')
                o.update(st=r.status, fin=str(r.url), hops=len(r.history), codes=[h.status for h in r.history], ms=ms, ct=r.headers.get('content-type', '')[:40], xr=r.headers.get('x-robots-tag', '')[:80], hsts='strict-transport-security' in r.headers, csp='content-security-policy' in r.headers, xcto='x-content-type-options' in r.headers, enc=r.headers.get('content-encoding', ''))
                host = urlsplit(str(r.url)).hostname or d; sch = urlsplit(str(r.url)).scheme
                try:
                    rr, rb, _ = await get(s, f'{sch}://{host}/robots.txt', 500000); t = rb.decode('utf8', 'replace')
                    o['rst'] = rr.status; ok = rr.status == 200 and '<html' not in t[:600].lower() and re.search(r'(?im)^\s*user-agent\s*:', t)
                    o['robots'] = bool(ok); o['smap'] = bool(ok and re.search(r'(?im)^\s*sitemap\s*:\s*http', t)); o['closed'] = bool(ok and closed(t))
                except Exception: o['rst'] = 0
                if o['st'] == 200 and 'html' in o['ct'] and not o.get('closed'):
                    h = b.decode(r.get_encoding() if r.charset else 'utf8', 'replace'); hd = re.sub(r'(?s)<(script(?![^>]*ld\+json)|style|svg|noscript|template)\b.*?</\1>|<!--.*?-->', ' ', h)
                    m = re.search(r'(?is)<title[^>]*>(.*?)</title>', hd); o['title'] = re.sub(r'\s+', ' ', html.unescape(m.group(1))).strip()[:300] if m else ''
                    meta = {}
                    for t in re.findall(r'(?is)<meta\b[^>]*>', hd):
                        a = {k.lower(): html.unescape(v1 or v2 or v3) for k, v1, v2, v3 in re.findall(r'''([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))''', t)}
                        k = (a.get('name') or a.get('property') or '').lower()
                        if k and k not in meta: meta[k] = a.get('content', '')
                    o['desc'] = len(re.sub(r'\s+', ' ', meta.get('description', '')).strip()); o['rm'] = (meta.get('robots', '') + ',' + meta.get('googlebot', '')).lower()[:80]; o['vp'] = 'viewport' in meta
                    o['og'] = bool(meta.get('og:title')); o['ogi'] = bool(meta.get('og:image')); o['tw'] = 'twitter:card' in meta; o['kw'] = bool(meta.get('keywords', '').strip()); o['gen'] = meta.get('generator', '')[:40]
                    o['h1'] = len(re.findall(r'(?i)<h1\b', hd)); o['lang'] = bool(re.search(r'(?is)<html[^>]*\blang\s*=\s*["\']?\w', h))
                    c = [x for x in re.findall(r'(?is)<link\b[^>]*>', hd) if re.search(r'(?i)rel\s*=\s*["\']?canonical', x)]; cu = re.search(r'''(?i)href\s*=\s*["']?([^"'\s>]*)''', c[0]) if c else None
                    n = lambda u: re.sub(r'[?#].*$', '', u).rstrip('/').lower(); o['canon'] = 0 if not c else (1 if cu and n(urljoin(str(r.url), html.unescape(cu.group(1)))) == n(str(r.url)) else 2)
                    o['hl'] = bool(re.search(r'(?i)<link\b[^>]*hreflang', hd)); ld = re.findall(r'(?is)<script[^>]*ld\+json[^>]*>(.*?)</script>', h); o['ld'] = len(ld); types = set(); bad = 0
                    for x in ld:
                        try: j = json.loads(x.strip()); types |= set(re.findall(r'"@type":\s*"(\w+)"', json.dumps(j)))
                        except Exception: bad += 1
                    o['ldt'] = sorted(types)[:15]; o['ldbad'] = bad
                    im = re.findall(r'(?is)<img\b[^>]*>', hd); o['img'] = len(im); o['noalt'] = len([i for i in im if not re.search(r'(?i)\balt\b', i)]); o['kb'] = len(b) // 1024
                    o['words'] = len(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<script.*?</script>', ' ', hd)).split())
                    alt = f'https://www.{d}/' if not host.startswith('www.') else f'https://{d}/'
                    if d.count('.') == 1:
                        try: a, _, _ = await get(s, alt, 1000); o['alt'] = [a.status, urlsplit(str(a.url)).hostname == host]
                        except Exception: o['alt'] = [0, False]
        except Exception as e: o.setdefault('st', 0); o['err'] = type(e).__name__
        f.write(json.dumps(o, ensure_ascii=False) + '\n'); f.flush()
async def main():
    sem = asyncio.Semaphore(60); jar = aiohttp.DummyCookieJar()
    async with aiohttp.ClientSession(trust_env=True, headers={'User-Agent': UA, 'Accept': 'text/html,*/*;q=0.8', 'Accept-Language': 'en'}, timeout=aiohttp.ClientTimeout(total=25), cookie_jar=jar, connector=aiohttp.TCPConnector(limit=80, ssl=True), max_line_size=65536, max_field_size=65536) as s:
        with open(OUT, 'a') as f: await asyncio.gather(*[one(s, d, sem, f) for d in doms if d not in done])
asyncio.run(main())
