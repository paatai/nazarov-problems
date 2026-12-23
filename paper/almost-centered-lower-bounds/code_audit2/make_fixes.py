# Curated by Paata Ivanisvili
"""Paper audit 2: writes fixes.diff (unified, for `patch -p1` inside the paper folder) from the replacements below.
Every old text must occur exactly once in the audited main.tex (draft 1; the final main.tex already contains the fixes,
and REVISIONS.md shows how to restore draft 1)."""
import difflib, hashlib, pathlib
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE.parent/'main.tex').read_text(encoding='utf8')
assert hashlib.md5(src.encode()).hexdigest() == 'f7157c844c52eacd46ab63b4855bbe1e', 'not the audited version'
FIX = [
 # m1: the endpoint results of the sheet, item (xv), are named as not included
 (r"What is the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$? It lies between $\lambda^2$ and $\lambda$.",
  r"What is the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$? It lies between $\lambda^2$ and $\lambda$. The problem sheet \cite[item~(xv)]{N029} contains two partial results for this $p$, which are not included here. If only radial functions that do not increase with $|x|$ are admitted, then the order is $\lambda$. For all $0\le f\in L^p(\R^n)$ there is a quantitative form of Korry's theorem \cite{Ko} that $M_0$ has no fixed point $f\ne0$ in $L^p(\R^n)$. The order is also not known for other bodies with $p_0(K)<\infty$ and $p=p_0(K)$."),
 # m2: what the problem sheet contains; Theorem 5 in the list of new results
 (r"As far as we know, Theorem~\ref{thm:main}, Theorem~\ref{thm:upper} for bodies",
  r"As far as we know, Theorem~\ref{thm:main} and its refinement Theorem~\ref{thm:rho}, Theorem~\ref{thm:upper} for bodies"),
 (r"The problem sheet \cite{N029} contains the first three of them, with short versions or sketches of the proofs.",
  r"The problem sheet \cite{N029} contains Theorems~\ref{thm:main}--\ref{thm:bodies}, with short versions or sketches of the proofs."),
 # m3: credit for p close to 1
 (r"For $n\ge3$ and $1<p<\frac n{n-2}$ this was proved for all $K$ in \cite[Theorem~1]{CLI}, and for Euclidean balls",
  r"For $n\ge3$ and $p$ close to $1$ the same follows from the lower bound for $M_1$, as noted in \cite[Section~1]{IZ} and \cite[Section~1]{Zb}. For all $K$ and the whole range $1<p<\frac n{n-2}$ it was proved in \cite[Theorem~1]{CLI}, and for Euclidean balls"),
 # m4: abstract, dependence of the constants
 (r"If $p>p_0(K)$, then the best $\eps$ is of the order $\lambda^2$ if the boundary",
  r"If $p>p_0(K)$, then, with constants that depend on $K$ and $p$, the best $\eps$ is of the order $\lambda^2$ if the boundary"),
]
new = src
for old, rep in FIX:
    assert src.count(old) == 1, (src.count(old), old[:60])
    new = new.replace(old, rep)
d = difflib.unified_diff(src.splitlines(keepends=True), new.splitlines(keepends=True), 'a/main.tex', 'b/main.tex')
(HERE/'fixes.diff').write_text(''.join(d), encoding='utf8')
print('md5 after the fixes:', hashlib.md5(new.encode()).hexdigest())
