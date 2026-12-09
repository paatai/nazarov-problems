"""Hostile audit B, item 8: arXiv API queries (titles/ids/dates only)."""
import re, time, urllib.request, urllib.parse

QUERIES = [
    'abs:"dilation inequality"',
    'abs:"dilation inequalities"',
    'abs:dilation AND abs:needle',
    'abs:dilation AND abs:"optimal transport"',
    'abs:dilation AND abs:Knothe',
    'abs:dilation AND abs:"concave measure"',
    'abs:dilation AND abs:"log-concave" AND abs:sharp',
    'abs:Remez AND abs:"log-concave" AND abs:transport',
    'abs:"Nazarov" AND abs:"Sodin" AND abs:"Volberg"',
    'abs:"transference plan" AND abs:concave',
    'abs:"needle decomposition" AND abs:"one-dimensional"',
    'abs:"Bourgain" AND abs:"polynomials" AND abs:"convex" AND abs:"transport"',
    'abs:"large deviations" AND abs:"polynomials" AND abs:"Knothe"',
]
for q in QUERIES:
    url = 'http://export.arxiv.org/api/query?' + urllib.parse.urlencode(
        {'search_query': q, 'start': 0, 'max_results': 60, 'sortBy': 'submittedDate', 'sortOrder': 'descending'})
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'audit'}), timeout=60) as r:
                txt = r.read().decode()
            break
        except Exception:
            time.sleep(3 * 2 ** k)
    entries = re.findall(r'<entry>(.*?)</entry>', txt, re.S)
    print(f"== {q}: {len(entries)} hits")
    for e in entries:
        aid = re.search(r'<id>http://arxiv.org/abs/(.*?)</id>', e).group(1)
        title = re.sub(r'\s+', ' ', re.search(r'<title>(.*?)</title>', e, re.S).group(1)).strip()
        date = re.search(r'<published>(.*?)</published>', e).group(1)[:10]
        print(f"   {date} {aid:18s} {title[:120]}")
    time.sleep(3.5)
