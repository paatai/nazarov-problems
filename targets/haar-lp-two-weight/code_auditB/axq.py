"""arXiv API title/abstract search helper (literature duty of the hostile audit). Prints id | title | authors."""
import re
import sys
import time
import urllib.parse
import urllib.request

for q in sys.argv[1:]:
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "max_results": 40})
    t = urllib.request.urlopen(url, timeout=40).read().decode()
    ents = re.findall(r"<entry>(.*?)</entry>", t, re.S)
    print(f"=== {q}  ({len(ents)} hits)")
    for e in ents:
        ti = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        au = ", ".join(re.findall(r"<name>(.*?)</name>", e))[:70]
        idd = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        print(f"  {idd} | {ti[:105]} | {au}")
    time.sleep(3)
