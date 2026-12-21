# Literature search for Z4 (evidence of novelty only). Queries the arXiv API and prints titles/ids.
import urllib.request, urllib.parse, time, re, sys
Q = [
 'all:"nodal components" AND all:trigonometric',
 'all:"nodal components" AND all:concentration',
 'all:"nodal domains" AND all:"exponential concentration"',
 'all:"number of nodal" AND all:"upper tail"',
 'all:"nodal set" AND all:"random trigonometric polynomials" AND all:torus',
 'all:"connected components" AND all:"zero set" AND all:"trigonometric polynomials"',
 'all:"Nazarov-Sodin" AND all:concentration',
 'all:"Nazarov" AND all:"Sodin" AND all:"large deviations"',
 'all:"nodal" AND all:"band-limited" AND all:concentration',
 'all:"random band-limited functions" AND all:"nodal"',
 'all:"exponential concentration" AND all:"zero set" AND all:"Gaussian"',
 'all:"concentration" AND all:"number of nodal domains" AND all:"random"',
 'all:"upper tail" AND all:"nodal domains"',
 'all:"deviation" AND all:"nodal components" AND all:"Gaussian fields"',
 'all:"stretched exponential" AND all:"nodal"',
]
out = []
for q in Q:
    url = 'http://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'start': 0, 'max_results': 40})
    try:
        data = urllib.request.urlopen(url, timeout=60).read().decode('utf8')
    except Exception as e:
        out.append('QUERY %s FAILED %s' % (q, e)); continue
    entries = data.split('<entry>')[1:]
    out.append('QUERY %s : %d results' % (q, len(entries)))
    for e in entries:
        t = re.search(r'<title>(.*?)</title>', e, re.S).group(1).replace('\n', ' ')
        i = re.search(r'<id>(.*?)</id>', e).group(1)
        y = re.search(r'<published>(\d{4})', e).group(1)
        out.append('   %s %s %s' % (i.split('/abs/')[-1], y, ' '.join(t.split())))
    time.sleep(3.5)
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
