# Curated by Paata Ivanisvili
"""Applies the blocks of code_audit_A/n149_text.tex to a copy of the N149 sheet under /tmp (the sheet itself is not touched)."""
import re, glob, os
R = '/agent/repos/nazarov-problems/'
src = open(glob.glob(R + 'problems/N149-*/problem.tex')[0]).read()
txt = open(R + 'targets/jacobi-simon-counterpart/code_audit_A/n149_text.tex').read()
parts = re.split(r'(?m)^% -{20,} \((A|B|C1|C2|C3|C4|C5|D|E)\)[^\n]*\n', txt)
B = {parts[i]: parts[i + 1].strip('\n') for i in range(1, len(parts), 2)}
def sub(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (src.count(old), old[:80]); src = src.replace(old, new)
def between(a, b, new, keep_b=True):
    global src
    i = src.index(a); j = src.index(b, i + len(a)); src = src[:i] + new + '\n' + (src[j:] if keep_b else src[j + len(b):])
between(r'\textbf{Literature status:}', '\n\n\\section{Statement}', B['A'])
between(r'\begin{problem*}', r'\end{problem*}', B['B'], keep_b=False)
sub(r'($U_l$ the Chebyshev polynomial of the second kind)', B['C1'])
i = src.index(r'\item \emph{Progress on Lukic'); j = src.index('\n\\item', i + 5); src = src[:j] + ' ' + B['C2'] + src[j:]
between(r'\item \emph{Jacobi side.}', r'\item \emph{Why UNCLEAR.}', B['C3'])
between(r'\item \emph{Why UNCLEAR.}', r'\item \emph{Most recent', B['C4'])
i = src.index(r'\item \emph{Most recent'); head, tail = src[:i], src[i:]
old = r'apart from \cite[Theorem~6.4]{NPVY} for $A=U_l^2$'; assert tail.count(old) == 1; src = head + tail.replace(old, B['C5'])
between(r'\section{Our progress}', '\n\\small\n', B['D'])
sub(r'\end{thebibliography}', B['E'] + '\n\\end{thebibliography}')
os.makedirs('/tmp/aud149/n149sheet', exist_ok=True); open('/tmp/aud149/n149sheet/problem.tex', 'w').write(src)
print('ok', len(src))
