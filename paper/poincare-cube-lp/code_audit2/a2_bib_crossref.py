"""Paper audit 2: bibliographic data of main.tex against Crossref (and the arXiv API for the preprints).
Prints title, authors, container, volume, issue, pages / article number, year for each reference."""
import json
import sys
import urllib.parse
import urllib.request

DOIS = {
    'DIR26': '10.1016/j.aim.2026.111264',
    'INV17': '10.1016/j.crma.2017.09.013',
    'INV18': '10.19086/da.3113',
}
QUERIES = {
    'BELP08': 'Ben-Efraim Lust-Piquard Poincare type inequalities on the discrete cube and in the CAR algebra',
    'BG99': 'Bobkov Gotze Discrete isoperimetric and Poincare-type inequalities',
    'Dav76': 'Davis On the Lp norms of stochastic integrals and other martingales',
    'KP20': 'Kahn Park An isoperimetric inequality for the Hamming cube and some consequences',
    'Led96': 'Ledoux Isoperimetry and Gaussian analysis',
    'Tal93': 'Talagrand Isoperimetry, logarithmic Sobolev inequalities on the discrete cube, and Margulis graph connectivity theorem',
}
ARXIV = ['2407.12674', '2602.20462', '1909.04274', '1706.01930']


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'paper-audit/1.0 (mailto:none@example.org)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def show(tag, m):
    authors = ', '.join(f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get('author', []))
    year = (m.get('issued', {}).get('date-parts') or [[None]])[0][0]
    print(f"{tag}: {m.get('title', [''])[0]!r}")
    print(f"   authors: {authors}")
    print(f"   in: {m.get('container-title', [''])[0] if m.get('container-title') else ''} | vol {m.get('volume')} | "
          f"issue {m.get('issue')} | pages {m.get('page')} | article-number {m.get('article-number')} | year {year} | "
          f"DOI {m.get('DOI')}")


if __name__ == '__main__':
    for tag, doi in DOIS.items():
        try:
            show(tag, json.loads(get('https://api.crossref.org/works/' + doi))['message'])
        except Exception as e:
            print(tag, 'ERROR', e)
    for tag, q in QUERIES.items():
        try:
            url = 'https://api.crossref.org/works?rows=2&query.bibliographic=' + urllib.parse.quote(q)
            items = json.loads(get(url))['message']['items']
            for it in items[:1]:
                show(tag, it)
        except Exception as e:
            print(tag, 'ERROR', e)
    for a in ARXIV:
        try:
            x = get('https://export.arxiv.org/api/query?id_list=' + a)
            t = x.split('<entry>')[1]
            title = t.split('<title>')[1].split('</title>')[0].replace('\n', ' ')
            jref = t.split('<arxiv:journal_ref')[1].split('>')[1].split('<')[0] if '<arxiv:journal_ref' in t else None
            doi = t.split('<arxiv:doi')[1].split('>')[1].split('<')[0] if '<arxiv:doi' in t else None
            print(f'arXiv:{a}: {" ".join(title.split())!r} | journal_ref {jref} | doi {doi}')
        except Exception as e:
            print('arXiv', a, 'ERROR', e)
