# Curated by Paata Ivanisvili
# usage: apply_texts.py <repository root> <output directory> [fallback]
# Inserts the texts into copies of the sheets N141 and N142 and writes N141.tex, N142.tex to the output directory.
import glob, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root, out = sys.argv[1], sys.argv[2]; fb = len(sys.argv) > 3
def parts(name):
    s = open(os.path.join(here, name), encoding='utf8').read()
    p = re.split(r'^%%% PART (\w+)\n', s, flags=re.M)
    return {k: v.strip('\n') for k, v in zip(p[1::2], p[2::2])}
def ins(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:90])
    return s.replace(old, new)
A, B = parts('N141_text.tex'), parts('N142_text.tex')
if fb:
    F = parts('N141_text_fallback.tex'); i = A['items'].index('\\item[(xi)]')
    A['items'] = F['items_x'] + '\n' + A['items'][i:]
    for k in ('heading', 'proof', 'open'): A[k] = F[k]
    A['credit'] = 'Items (x) and (xi) are new as far as we can tell.'
s = open(glob.glob(root + '/problems/N141-*/problem.tex')[0], encoding='utf8').read()
t = 'that depends only on $c$ and $\\gamma$ (22 December 2026).'
s = ins(s, t, t + ' ' + A['heading'])
s = ins(s, 'The Theorem below, on all Banach spaces, is the latest result (22 December 2026).', 'The Theorem below, on all Banach spaces, and items (x) and (xi) are the latest results (22 December 2026).')
t = 'and (viii) does not apply to general $C^*$-algebras.\n\\end{itemize}'
s = ins(s, t, t.replace('\\end{itemize}', A['items'] + '\n\\end{itemize}'))
t = 'The Theorem is new in this generality as far as we can tell.'
s = ins(s, t, A['credit'] + '\n\n' + t)
t = 'For real scalars the dual of the space of self-adjoint compact operators on $\\ell^2$ is of this type.'
s = ins(s, t, t + ' ' + A['open'])
t = '\\emph{Ideas for (v) and (vi).}'
s = ins(s, t, A['proof'] + '\n\n' + t)
t = '\\texttt{targets/large-spaces-3/AUDIT.md} for the Theorem,\\\\\n'
s = ins(s, t, t + A['record'] + '\n')
s = ins(s, '\\end{thebibliography}', A['bib'] + '\n\\end{thebibliography}')
open(os.path.join(out, 'N141.tex'), 'w', encoding='utf8').write(s)
if not fb:
    s = open(glob.glob(root + '/problems/N142-*/problem.tex')[0], encoding='utf8').read()
    t = '$\\sum_ja_j^2(\\ln\\frac e{a_j})^\\gamma<\\infty$ (22 December 2026).'
    s = ins(s, t, t + ' ' + B['heading'])
    s = ins(s, 'and items (viii) and (ix) are the latest results', 'and items (viii)--(x) are the latest results')
    t = 'the inequality is needed in the Theorem, too.\n\\end{itemize}'
    s = ins(s, t, t.replace('\\end{itemize}', B['items'] + '\n\\end{itemize}'))
    t = 'and a closed span of the $\\psi_j$ in $X^*$ that is not as in (vii).'
    s = ins(s, t, t + ' ' + B['open'])
    t = '\\texttt{targets/large-spaces-3/AUDIT.md} for the Theorem, (viii) and (ix),\\\\\n'
    s = ins(s, t, t + B['record'] + '\n')
    s = ins(s, '(ix) is elementary.', '(ix) is elementary; (x) is new as far as we can tell, in the limiting case only the constant.')
    open(os.path.join(out, 'N142.tex'), 'w', encoding='utf8').write(s)
