# Curated by Paata Ivanisvili
# reads the two tables of the proof of Theorem 2 for n = 4 from the LaTeX source of the sheet N113 and writes them as plain decimal numbers for check_sheet.cpp
import re, sys
t = open(sys.argv[1], encoding='utf8').read(); t = t[t.index(r'\emph{Step 6: the computation.}'):]; t = t[:t.index(r'\end{proof}')]
R = [re.sub(r'[\s$]', '', l.rstrip('\\')).split('&') for l in t.split('\n') if re.match(r'0\.\d', l) and '&' in l]
A, B = [r for r in R if len(r) == 15], [r for r in R if len(r) == 11]; assert len(A) == len(B) == 20 and len(R) == 40
for a, b in zip(A, B):
    assert a[:2] == b[:2]; print(' '.join(a + b[2:]))
