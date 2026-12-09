"""Hostile audit B, item 8: OpenAlex citing-work screens (titles + abstracts) for terms relevant to a
transport / needle proof of the sharp dilation inequality.  Output: text only (h4_openalex_output.txt)."""
import json, re, sys, time, urllib.request, urllib.parse

UA = {'User-Agent': 'mailto:audit@example.org'}

def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            time.sleep(2 ** k)
    raise RuntimeError(url)

def work_by_doi(doi):
    return get('https://api.openalex.org/works/doi:' + doi)

def abstract(w):
    inv = w.get('abstract_inverted_index') or {}
    pos = {}
    for word, ps in inv.items():
        for p in ps:
            pos[p] = word
    return ' '.join(pos[i] for i in sorted(pos))

def citing(wid):
    out, page = [], '*'
    while page:
        q = urllib.parse.urlencode({'filter': f'cites:{wid}', 'per-page': 200, 'cursor': page,
                                    'select': 'id,display_name,publication_year,abstract_inverted_index,doi'})
        d = get('https://api.openalex.org/works?' + q)
        out += d['results']
        page = d['meta'].get('next_cursor')
        if not d['results']:
            break
    return out

PAT = re.compile(r'dilation|Remez|Nazarov|Bobkov|transference|Knothe|needle|localization|localisation|s-concave|'
                 r'kappa-concave|convex measure', re.I)
targets = {
    'Klartag, Needle decompositions (Mem. AMS 2017)': '10.1090/memo/1180',
    'Tsuji, AGMS 2021 (dilation, weighted manifolds)': '10.1515/agms-2020-0128',
    'Bobkov-Nazarov 2008 (J. Math. Sci.)': '10.1007/s10958-008-9100-9',
    'Fradelizi 2009 (EJP)': '10.1214/EJP.v14-695',
}
for name, doi in targets.items():
    try:
        w = work_by_doi(doi)
    except Exception as e:
        print(f"== {name}: lookup failed ({e})"); continue
    wid = w['id'].split('/')[-1]
    cs = citing(wid)
    print(f"== {name}  [{wid}]  cited_by_count={w.get('cited_by_count')}  citing works fetched={len(cs)}")
    for c in sorted(cs, key=lambda c: c.get('publication_year') or 0):
        t = c.get('display_name') or ''
        a = abstract(c)
        hit_t = bool(re.search(r'dilation|Remez|transference|Knothe', t, re.I))
        hit_a = bool(re.search(r'dilation|Remez|transference plan|Knothe', a, re.I))
        if hit_t or hit_a or (name.startswith('Tsuji') or name.startswith('Bobkov')):
            flag = ('T' if hit_t else '-') + ('A' if hit_a else '-')
            print(f"  [{flag}] {c.get('publication_year')}  {t[:150]}  ({c.get('doi') or c['id']})")
    sys.stdout.flush()
