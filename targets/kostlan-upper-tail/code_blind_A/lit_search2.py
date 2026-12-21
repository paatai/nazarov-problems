"""Second literature pass for U5: targeted arXiv queries and abstracts of candidate papers.
Raw output goes to /tmp/lit_search_out2.txt only.

Usage: OMP_NUM_THREADS=1 nice -n 10 python3 lit_search2.py
"""
import re
import time
import urllib.parse
import urllib.request

QUERIES = [
    'all:"real algebraic" AND all:"components" AND all:"tail"',
    'all:"random real algebraic" AND all:"Betti numbers"',
    'all:"random polynomials" AND all:"nodal" AND all:"concentration"',
    'all:"Kostlan" AND all:"exponential"',
    'all:"Kostlan" AND all:"fluctuations"',
    'all:"Kostlan" AND all:"variance" AND all:"components"',
    'all:"nodal components" AND all:"deviation"',
    'all:"nodal components" AND all:"upper"',
    'all:"connected components" AND all:"Gaussian" AND all:"exponential concentration"',
    'all:"number of components" AND all:"excursion" AND all:"concentration"',
    'all:"Gayet" AND all:"Welschinger"',
    'all:"Nazarov" AND all:"Sodin" AND all:"concentration"',
    'all:"spherical" AND all:"random polynomials" AND all:"components" AND all:"probability"',
    'all:"real algebraic curves" AND all:"random" AND all:"probability"',
    'all:"Bargmann-Fock" AND all:"nodal" AND all:"tail"',
    'all:"quasi-association"',
    'all:"Lakshmi Priya"',
    'all:"elliptic" AND all:"random polynomials" AND all:"Betti"',
]

IDS = ['2604.18350', '2601.04002', '2606.17665', '2501.10226', '2012.10302', '1812.10137',
       '2009.11951', '1005.3228', '2212.02343', '2406.09659', '2402.08773']


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')


def parse(txt, with_abs=False):
    out = []
    for e in txt.split('<entry>')[1:]:
        t = ' '.join(re.search(r'<title>(.*?)</title>', e, re.S).group(1).split())
        i = re.search(r'<id>(.*?)</id>', e, re.S).group(1).split('/abs/')[-1]
        d = re.search(r'<published>(.*?)</published>', e, re.S).group(1)[:10]
        a = ', '.join(re.findall(r'<name>(.*?)</name>', e)[:4])
        s = ' '.join(re.search(r'<summary>(.*?)</summary>', e, re.S).group(1).split()) if with_abs else ''
        out.append((d, i, t, a, s))
    return out


if __name__ == '__main__':
    with open('/tmp/lit_search_out2.txt', 'w') as f:
        for q in QUERIES:
            url = ('https://export.arxiv.org/api/query?search_query=' + urllib.parse.quote(q)
                   + '&start=0&max_results=40&sortBy=submittedDate&sortOrder=descending')
            try:
                res = parse(fetch(url))
            except Exception as exc:
                f.write(f'### {q}\nERROR {exc}\n\n')
                continue
            f.write(f'### {q}  ({len(res)} hits)\n')
            for d, i, t, a, _ in res:
                f.write(f'{d} {i} | {t} | {a}\n')
            f.write('\n')
            f.flush()
            time.sleep(3)
        url = 'https://export.arxiv.org/api/query?id_list=' + ','.join(IDS) + '&max_results=50'
        try:
            for d, i, t, a, s in parse(fetch(url), with_abs=True):
                f.write(f'=== {d} {i} | {t} | {a}\n{s}\n\n')
        except Exception as exc:
            f.write(f'ERROR abstracts {exc}\n')
