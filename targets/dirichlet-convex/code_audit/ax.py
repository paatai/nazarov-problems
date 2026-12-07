"""arXiv API helper for the literature check: python3 ax.py '<search_query>' [max]"""
import sys, re, urllib.request, urllib.parse

q = sys.argv[1]
mx = sys.argv[2] if len(sys.argv) > 2 else "50"
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": q, "max_results": mx, "sortBy": "submittedDate"})
t = urllib.request.urlopen(url, timeout=60).read().decode()
tot = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", t)
print("total:", tot.group(1) if tot else "?")
for e in re.findall(r"<entry>(.*?)</entry>", t, re.S):
    title = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
    idd = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
    au = ", ".join(re.findall(r"<name>(.*?)</name>", e))
    pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
    print(idd, pub, "|", title[:120], "|", au[:90])
