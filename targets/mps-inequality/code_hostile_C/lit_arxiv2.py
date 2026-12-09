"""Hostile audit C: broader arXiv searches + abstracts of unfamiliar hits. Output: lit_arxiv2.txt"""
import time, re
from lit_arxiv import fetch

Q = [
    'all:Littlewood AND all:frequencies AND all:L1 AND cat:math.CA',
    'all:Nazarov AND all:Ingham AND cat:math.CA',
    'all:"McGehee" AND all:"Smith" AND cat:math.CA',
    'all:Konyagin AND all:Littlewood',
    'all:"inverse Littlewood"',
    'all:"Littlewood" AND all:"L^1 norm" AND all:"exponential"',
    'all:"Hardy" AND all:"inequality" AND all:"exponential sums" AND all:"real"',
    'all:"uncertainty" AND all:"L1" AND all:"trigonometric" AND all:"separated"',
]
IDS = ["2610.14981", "2406.14921"]

if __name__ == "__main__":
    out = open("lit_arxiv2.txt", "w")
    for q in Q:
        x = fetch(q, 100)
        ents = re.findall(r"<entry>(.*?)</entry>", x, re.S)
        out.write("## %s : %d results\n" % (q, len(ents)))
        for e in ents:
            i = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
            ti = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
            pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
            au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:4])
            out.write("   %s | %s | %s | %s\n" % (pub, i, ti[:150], au))
        out.flush()
        time.sleep(3.5)
    for i in IDS:
        import urllib.request
        with urllib.request.urlopen("http://export.arxiv.org/api/query?id_list=" + i, timeout=60) as r:
            x = r.read().decode()
        s = " ".join(re.search(r"<summary>(.*?)</summary>", x, re.S).group(1).split())
        out.write("\n## abstract %s\n%s\n" % (i, s))
        time.sleep(3.5)
    out.close()
