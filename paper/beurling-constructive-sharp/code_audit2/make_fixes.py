# Curated by Paata Ivanisvili
# Applies the replacements of AUDIT_paper_2.md to main.tex (each old text must occur exactly once) and writes fixes.diff.
import sys, difflib, hashlib
src = sys.argv[1]; out = sys.argv[2]; diff = sys.argv[3]
t0 = open(src, encoding='utf8').read(); t = t0
F = []
# M1 novelty: comparison with the estimate from Beurling's proof; source not seen
F.append(('M1', r"The truncated sequence $\min(\lambda_n,n)$ occurs there.",
 r"The truncated sequence $\min(\lambda_n,n)$ occurs there. We have not seen the lectures \cite{Beu}, which we cite after \cite{BNS}. The proof in \cite{Koo} is qualitative. The harmonic measure of the set $E$ enters its estimates as a factor in the exponent, so that a direct quantitative version gives, as far as we see, at best a bound of $S(\Lambda)$ by a power of $1/|E|$. This is much weaker than \eqref{eq:main}."))
# m1 quantifiers in Theorem 1
F.append(('m1', r"There is an absolute constant $C$ such that the following holds for all $n_0$, $\lambda$ and $\Lambda\in[5,\infty]$.",
 r"There is an absolute constant $C$ with the following properties. In \textup{(a)} and \textup{(b)} the number $n_0$, the sequence $\lambda$ and $\Lambda\in[5,\infty]$ are arbitrary."))
# m2 pointer to the remark
F.append(('m2', r"The first bound in \eqref{eq:main} is equivalent, up to the values of the constants, to",
 r"The first bound in \eqref{eq:main} is equivalent, up to the values of the constants (see Remark~\ref{rem:double}), to"))
# m3 Corollary 7 also uses Theorem 1(a)
F.append(('m3', r"Theorem~\ref{thm:two} implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees}), and",
 r"Theorem~\ref{thm:two}, together with Theorem~\ref{thm:all}(a), implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees} and Corollary~\ref{cor:thmA}), and"))
# m4 credit
F.append(('m4', r"where $tp'(t)$ increases to $\infty$ and $\int^\infty t^{-2}p(t)\,dt=\infty$.",
 r"where $tp'(t)$ increases to $\infty$ and $\int^\infty t^{-2}p(t)\,dt=\infty$; for cosine series and under stronger conditions on $p$ this is due to de la Vall\'ee Poussin, see \cite{Man}."))
# m5 missing literature
F.append(('m5a', r"so these theorems contain the ``if'' part for such sequences.",
 r"so these theorems contain the ``if'' part for such sequences. Quasianalytic functions in the sense of Bernstein on compact sets in $\C^n$ are the subject of Ple\'sniak's memoir \cite{Ple}. Brudnyi \cite{Bru} studies the classes of Bernstein and Beurling for maps with values in Banach spaces; his results on level sets concern the Hausdorff measure of $f^{-1}(c)$ for almost every $c$."))
F.append(('m5b', "\\bibitem{Hoe}\n",
 "\\bibitem{Bru}\nA.~Brudnyi, \\emph{On Bernstein classes of well approximable maps}, J. Approx. Theory \\textbf{200} (2015), 259--293; arXiv:1505.03322.\n\n\\bibitem{Hoe}\n"))
F.append(('m5c', "\\bibitem{Rai1}\n",
 "\\bibitem{Ple}\nW.~Ple\\'sniak, \\emph{Quasianalytic functions in the sense of Bernstein}, Dissertationes Math. (Rozprawy Mat.) \\textbf{147} (1977), 66~pp.\n\n\\bibitem{Rai1}\n"))
# m6 bibliographic data of Beurling's lectures
F.append(('m6', r"A.~Beurling, \emph{Quasianalyticity}, Mittag-Leffler Lectures on Complex Analysis (1977--1978), in: Collected Works, Vol.~I, Birkh\"auser, Boston, 1989.",
 r"A.~Beurling, \emph{Quasi-analyticity}, Chapter~III of the Mittag-Leffler Lectures on Complex Analysis (1977--1978), in: The Collected Works of Arne Beurling, Vol.~1: Complex Analysis, Birkh\"auser, Boston, 1989, pp.~396--431."))
# m7 Theorem B of part I is for real functions
F.append(('m7', r"Indeed, let \Ro\ hold, let $f$ be admissible, and let $b=4\log A$.",
 r"Indeed, let \Ro\ hold, let $f$ be admissible, and let $b=4\log A$. We may assume that $f$ is real-valued; otherwise we replace $f$ by $\mathrm{Re}(e^{-i\alpha}f)$, where $\alpha$ is the argument of $f$ at a point with $|f|=1$. This does not increase $|f|$ and $E_n(f)$."))
only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
for k, a, b in F:
    if only and k not in only: continue
    n = t0.count(a)
    print(k, 'occurrences of the old text:', n)
    assert n == 1 and t.count(a) == 1, k
    t = t.replace(a, b)
open(out, 'w', encoding='utf8').write(t)
d = ''.join(difflib.unified_diff(t0.splitlines(True), t.splitlines(True), 'a/main.tex', 'b/main.tex'))
open(diff, 'w', encoding='utf8').write(d)
print('md5 old', hashlib.md5(t0.encode()).hexdigest(), 'new', hashlib.md5(t.encode()).hexdigest())
