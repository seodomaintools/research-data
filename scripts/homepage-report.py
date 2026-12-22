#!/usr/bin/env python3
"""Turns the homepage-scan output into home-pages.json. Usage: homepage-report.py in.jsonl YYYY-MM-DD"""
import json, sys, statistics as S, collections, re
R = [json.loads(l) for l in open(sys.argv[1])]; R = list({r['d']: r for r in R}.values())
ans = [r for r in R if r.get('st') == 200 and 'html' in r.get('ct', '')]
P = [r for r in ans if not r.get('closed') and 'title' in r]
# A parked, blocked or empty page isn't a home page: needs a title or at least 20 words, and no bot-check title.
skip = re.compile(r'just a moment|attention required|access denied|are you a (human|robot)|captcha|verify you|security check|403|404|not found|forbidden|error|under construction|coming soon|welcome to nginx|apache2? .*default|it works|site can.t|suspended|domain (is )?for sale|index of /', re.I)
H = [r for r in P if not skip.search(r['title']) and (r['title'] or r['words'] >= 20) and r['words'] >= 20]
seen = set(); H = [r for r in H if not (r['fin'] in seen or seen.add(r['fin']))]   # several domains can lead to one page; count it once
rank = {r: i for i, r in enumerate(l.strip().split(',')[-1] for l in open('domains.csv'))}
p = lambda n, of: {'n': n, 'of': of, 'pct': round(100 * n / of, 1) if of else 0}
q = lambda f, L=H: p(sum(1 for r in L if f(r)), len(L))
T = [len(r['title']) for r in H if r['title']]; ty = collections.Counter(t for r in H for t in r['ldt'])
A = [r for r in H if 'alt' in r]; IM = [r for r in H if r['img']]
dup = collections.Counter(r['fin'] for r in H)
out = {'source': 'SEODomainTools Home Page Report, December 2026', 'url': 'https://seodomaintools.com/research/home-pages/', 'license': '', 'date': sys.argv[2],
 'asked': len(R), 'answered': sum(1 for r in R if r.get('st')), 'pages': len(H), 'closed': sum(1 for r in R if r.get('closed')),
 'title_missing': q(lambda r: not r['title']), 'title_under15': q(lambda r: 0 < len(r['title']) < 15), 'title_over60': q(lambda r: len(r['title']) > 60), 'title_median': S.median(T),
 'desc_missing': q(lambda r: r['desc'] == 0), 'desc_short': q(lambda r: 0 < r['desc'] < 50), 'desc_over160': q(lambda r: r['desc'] > 160),
 'h1_none': q(lambda r: r['h1'] == 0), 'h1_one': q(lambda r: r['h1'] == 1), 'h1_many': q(lambda r: r['h1'] > 1),
 'canon_none': q(lambda r: r['canon'] == 0), 'canon_self': q(lambda r: r['canon'] == 1), 'canon_other': q(lambda r: r['canon'] == 2),
 'noindex': q(lambda r: re.search(r'noindex|\bnone\b', r['rm'] + ' ' + r['xr'].lower())), 'viewport_missing': q(lambda r: not r['vp']), 'lang_missing': q(lambda r: not r['lang']),
 'og_title': q(lambda r: r['og']), 'og_image': q(lambda r: r['ogi']), 'twitter': q(lambda r: r['tw']), 'keywords': q(lambda r: r['kw']), 'hreflang': q(lambda r: r['hl']),
 'ld_any': q(lambda r: r['ld'] > 0), 'ld_broken': p(sum(1 for r in H if r['ldbad']), sum(1 for r in H if r['ld'])), 'ld_types': [[t, *p(n, len(H)).values()] for t, n in ty.most_common(14)],
 'robots_txt': q(lambda r: r.get('robots')), 'sitemap_in_robots': p(sum(1 for r in H if r.get('smap')), sum(1 for r in H if r.get('robots'))),
 'hops0': q(lambda r: r['hops'] == 0), 'hops1': q(lambda r: r['hops'] == 1), 'hops2': q(lambda r: r['hops'] == 2), 'hops3': q(lambda r: r['hops'] >= 3),
 'temp_redirect': p(sum(1 for r in H if any(c in (302, 303, 307) for c in r['codes'])), sum(1 for r in H if r['codes'])),
 'www': q(lambda r: '//www.' in r['fin']), 'other_ok': p(sum(1 for r in A if r['alt'][1]), len(A)), 'other_dead': p(sum(1 for r in A if r['alt'][0] == 0 or r['alt'][0] >= 400), len(A)),
 'images_noalt_any': p(sum(1 for r in IM if r['noalt']), len(IM)), 'images_noalt_share': p(sum(r['noalt'] for r in IM), sum(r['img'] for r in IM)),
 'compressed': q(lambda r: r['enc']), 'kb_median': S.median(r['kb'] for r in H), 'words_under50': q(lambda r: r['words'] < 50),
 'all_basics': q(lambda r: r['title'] and len(r['title']) <= 60 and r['desc'] >= 50 and r['h1'] == 1 and r['canon'] == 1 and r['vp'] and r['lang'])}
B = lambda a, b: [r for r in H if a <= rank.get(r['d'], 1e9) < b]
out['by_band'] = [{'band': n, 'pages': len(B(a, b)), **{k: q(f, B(a, b)) for k, f in (('desc_missing', lambda r: r['desc'] == 0), ('h1_one', lambda r: r['h1'] == 1), ('canon_self', lambda r: r['canon'] == 1), ('ld_any', lambda r: r['ld'] > 0), ('all_basics', lambda r: r['title'] and len(r['title']) <= 60 and r['desc'] >= 50 and r['h1'] == 1 and r['canon'] == 1 and r['vp'] and r['lang']))}} for n, a, b in (('1 to 1,000', 0, 1000), ('1,001 to 5,000', 1000, 5000), ('5,001 to 10,000', 5000, 10000))]
json.dump(out, open('home-pages.json', 'w'), indent=1)
for k, v in out.items():
    if isinstance(v, dict): print(f"{k} {v['pct']}% ({v['n']}/{v['of']})", end='; ')
    elif k not in ('source', 'url', 'license'): print(k, json.dumps(v)[:600], end='; ')
print('\nsame final page more than once:', sum(n for n in dup.values() if n > 1), 'skipped titles:', len(P) - len(H), collections.Counter(r.get('err') for r in R).most_common(4))
