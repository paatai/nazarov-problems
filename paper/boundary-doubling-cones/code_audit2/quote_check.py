"""Compare the quotation in main.tex (Section 1.1) with the LMNN arXiv v1 TeX source."""
import re

src = open('/workspace/data/src/P132/DnodalArxiv.tex').read()
pap = open('/workspace/paper/boundary-doubling-cones/main.tex').read()

s0 = src.index('We remark that a stronger result holds')
s1 = src.index('which is sufficient for our purposes.') + len('which is sufficient for our purposes.')
orig = src[s0:s1]
p0 = pap.index('\\begin{quote}') + len('\\begin{quote}')
p1 = pap.index('\\end{quote}')
quote = pap[p0:p1]

def norm(t):
    t = re.sub(r'\\footnote\{[^{}]*(\{[^{}]*\}[^{}]*)*\}', '', t)
    t = t.replace('\\eqref{eq:monLip}', '(8)')
    t = re.sub(r'\s+', ' ', t)
    return t.strip()

a, b = norm(orig), norm(quote)
print('source :', a)
print('paper  :', b)
print('identical after removing the footnote, eqref->(8), whitespace:', a == b)
fn = re.search(r'\\footnote\{(.*?)\}\.', orig)
print('footnote in source:', fn.group(1) if fn else None)
