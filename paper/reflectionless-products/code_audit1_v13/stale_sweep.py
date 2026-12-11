import re

t = open("/tmp/a1v13r1.tex", encoding="utf-8").read()
body = t[t.find("\\begin{abstract}"):t.find("\\begin{thebibliography}")]
sentences = re.split(r"(?<=[.;])\s+(?=[A-Z\\(])", body)
pat_open = re.compile(r"\bopen\b(?! (?:interval|set|subset|arc|neighbourhood|ball|slab|half|cover|component))|we know no|do not know|not decide|unknown|undecided")
pat_topic = re.compile(r"H1|H1-loc|A'|non-periodic|accumulation point|energy condition|local integrability")
hits = []
for s in sentences:
    if pat_open.search(s) and pat_topic.search(s):
        hits.append(" ".join(s.split()))
print(len(hits), "sentences")
for h in hits:
    print("-", h[:420])
