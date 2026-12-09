"""Hostile audit C: arXiv API searches for non-harmonic L^1 / MPS / Nazarov-type results. Output: lit_arxiv.txt"""
import time, urllib.request, urllib.parse, re

Q = [
    'abs:"McGehee" AND abs:"Pigno"',
    'abs:"Littlewood" AND abs:"non-harmonic"',
    'abs:"Littlewood conjecture" AND abs:"real frequencies"',
    'abs:"Nazarov" AND abs:"exponential sums"',
    'abs:"Ingham" AND abs:"L^1"',
    'abs:"Ingham" AND abs:"critical" AND abs:"trigonometric"',
    'abs:"non-harmonic trigonometric polynomials"',
    'abs:"Hardy inequality" AND abs:"non-integer"',
    'abs:"exponential polynomials" AND abs:"L1 norm" AND abs:"lower bound"',
    'abs:"Littlewood problem" AND abs:"Besicovitch"',
    'ti:"Littlewood" AND ti:"exponential sums"',
    'abs:"separated frequencies" AND abs:"L^1"',
]


def fetch(q, n=60):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": n, "sortBy": "submittedDate", "sortOrder": "descending"})
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read().decode()
        except Exception:
            time.sleep(4 * 2 ** k)
    return ""


if __name__ == "__main__":
    out = open("lit_arxiv.txt", "w")
    seen = set()
    for q in Q:
        x = fetch(q)
        ents = re.findall(r"<entry>(.*?)</entry>", x, re.S)
        out.write("## %s : %d results\n" % (q, len(ents)))
        for e in ents:
            i = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
            ti = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
            pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
            au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:4])
            mark = "" if i not in seen else " (dup)"
            seen.add(i)
            out.write("   %s | %s | %s | %s%s\n" % (pub, i, ti[:150], au, mark))
        out.flush()
        time.sleep(3.5)
    out.close()
