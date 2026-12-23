# Curated by Paata Ivanisvili
"""Paper audit 2: applies the fixes of AUDIT_paper_2.md to a copy of main.tex and writes fixes.diff (every old text must occur exactly once)."""
import hashlib, subprocess, os
S = '/agent/repos/nazarov-problems/paper/congruent-convex-pieces/main.tex'; W = '/tmp/pa2_ccp/fix/'; os.makedirs(W+'a', exist_ok=True); os.makedirs(W+'b', exist_ok=True)
t = open(S, encoding='utf8').read(); assert hashlib.md5(t.encode()).hexdigest() == '3594244884de32b9406f15f6fdda5c44'; open(W+'a/main.tex', 'w', encoding='utf8').write(t)
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)
# m1: credit for pieces with five or more sides in a rectangle
rep(r"Theorem~\ref{t:sides}(a) settles this for convex pieces of an equilateral triangle.",
    r"Theorem~\ref{t:sides}(a) settles this for convex pieces of an equilateral triangle. For rectangles in place of triangles, Rao, Ren and Wang \cite[Theorem~1.1]{RRW} proved that congruent convex $k$-gons with $k\ge6$ are impossible, and they announced the same for $k=5$, with the help of a computer.")
# m2: where the companion paper can be found
rep(r"certified impossibility for grid-aligned pieces}, preprint, 2026.", r"certified impossibility for grid-aligned pieces}, companion paper, 2026 (\path{paper/triangle-dissection/main.pdf} in the same repository).")
open(W+'b/main.tex', 'w', encoding='utf8').write(t)
d = subprocess.run(['diff', '-u', '--label', 'a/main.tex', '--label', 'b/main.tex', 'a/main.tex', 'b/main.tex'], cwd=W, capture_output=True, text=True).stdout; open(W+'fixes.diff', 'w', encoding='utf8').write(d)
print(hashlib.md5(t.encode()).hexdigest(), hashlib.md5(d.encode()).hexdigest(), len(d))
# optional: the parity argument for all n = 2 mod 4 (Statement 6(b) of the target; both checks positive)
b = t
rep("\\subsection{The trapezoid \\texorpdfstring{$(60,60,120,120)$}{(60, 60, 120, 120)}}\\label{ss:trap}\n",
    r'''\begin{remark}\label{r:mod4}
The equation $N_1N_{-1}=3n$ holds for every number $n$ of pieces, and $N_1\equiv N_{-1}\equiv n\pmod2$. If $n\equiv2\pmod4$, it has no solutions with this parity, because $4$ does not divide $3n$. So for these $n$ no dissection has pieces with the angles $(60,\theta,120,180-\theta)$, $\theta\notin\{30,60,80,90,100,120,150\}$. By \eqref{e:n1} and the equation $N_1N_{-1}=-3n$ in Section~\ref{s:tri} the same holds for triangular pieces whose angles are not all rational multiples of $180\dg$.
\end{remark}

'''+"\\subsection{The trapezoid \\texorpdfstring{$(60,60,120,120)$}{(60, 60, 120, 120)}}\\label{ss:trap}\n")
os.makedirs(W+'o/a', exist_ok=True); os.makedirs(W+'o/b', exist_ok=True); open(W+'o/a/main.tex', 'w', encoding='utf8').write(b); open(W+'o/b/main.tex', 'w', encoding='utf8').write(t)
d = subprocess.run(['diff', '-u', '--label', 'a/main.tex', '--label', 'b/main.tex', 'a/main.tex', 'b/main.tex'], cwd=W+'o', capture_output=True, text=True).stdout; open(W+'optional.diff', 'w', encoding='utf8').write(d); print('optional', hashlib.md5(d.encode()).hexdigest())
