# Curated by Paata Ivanisvili
"""Paper audit 2: writes fixes.diff (unified, for `patch -p1` inside the paper folder) for draft 1 (md5 below).
Every old text must occur exactly once; m9 (V -> U) is a renaming inside Section 6."""
import difflib, hashlib, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent/'main.tex').read_text(encoding='utf8')
assert hashlib.md5(src.encode()).hexdigest() == '62d63a03b7229bed42e7a0de28627910', 'not the audited version'
FIX = [
 # M1: credit for Theorem 4, k = 1, and for bodies near ellipsoids
 (r"The exponent $2$ is optimal \cite[Theorem~4(a)]{Ivk2}.",
  r"If $d(K)$ is smaller than a constant that depends only on $n$ and $k$, this is \cite[Theorem~4(a)]{Ivk2}; the exponent $2$ is optimal, as shown there. For $k=1$, $n\ge3$ and all $K$ the theorem is known, too: a central projection transforms it into an inequality for the Radon transform on $\R^{n-1}$ with a quadratic remainder, which is due to Drouot \cite[Theorem~2]{Dro15}; see \cite[Remark~7.5]{Ivk2}."),
 (r"\bibitem[Gar06]{Gar06}",
  r"\bibitem[Dro15]{Dro15} A.~Drouot, \emph{Quantitative form of certain $k$-plane transform inequalities}, J. Funct. Anal. \textbf{268} (2015), no.~5, 1241--1276, \href{https://doi.org/10.1016/j.jfa.2014.11.014}{doi:10.1016/j.jfa.2014.11.014}; arXiv:1205.3251 (theorem number of the arXiv version)." "\n\n" r"\bibitem[Gar06]{Gar06}"),
 # m1: Busemann's inequality needs n >= 3
 (r"Busemann's intersection inequality \cite{Bus53}, \cite[Corollary~9.4.5]{Gar06} says that $|I_1K|\le|I_1B_K|$, with equality",
  r"For $n\ge3$ Busemann's intersection inequality \cite{Bus53}, \cite[Corollary~9.4.5]{Gar06} says that $|I_1K|\le|I_1B_K|$, with equality"),
 # m2: (8.1) is a lemma of Haddad and Ludwig for all sets of finite measure
 (r"For convex bodies the following inequality is due to Haddad and Ludwig, see \cite{HL25} and \cite[Section~1.4]{LMZ26}. We include the proof, because we need it for all measurable sets:",
  r"The following inequality is a case of \cite[Lemma~10]{HL25}; for convex bodies see also \cite[Section~1.4]{LMZ26}. We include the proof, because we need the equality cases for all measurable sets:"),
 (r"arXiv:2212.12194 (theorem number of the arXiv version).", r"arXiv:2212.12194 (numbers of the arXiv version)."),
 # m3: known cases with integer n/k
 (r"integers $n/k\ge3$ if $\widehat{F_K}\ge0$ \cite{Ivk1}, where a multilinear formula and rearrangement inequalities are used;",
  r"integers $n/k\ge3$, if $n/k$ is even or $\widehat{F_K}\ge0$ (\cite[Theorem~3.1]{Ivk1}, \cite[Section~1.3]{Ivk2}; the proof uses a multilinear formula and rearrangement inequalities);"),
 # m4: the remark of Adamczak et al. on the condition n/|p| integer
 (r"Langharst, Manui and Zvavitch \cite[Section~1.4]{LMZ26} ask whether",
  r"About the condition that $n/|p|$ is an integer the authors of \cite{APPS24} write on p.~9 of the published version: ``we make no claim that it is a necessary condition and hope our work attracts interest in resolving the non-integer values.'' Theorem~\ref{thm:centroid} shows that it is not necessary for this inequality. Langharst, Manui and Zvavitch \cite[Section~1.4]{LMZ26} ask whether"),
 # m5 (fix R2 of the hostile audit): identities at the origin in Lemma 5.1
 (r"We show that $\widehat\Phi$ is continuous on $\R^n\setminus\{0\}$ and that for every $k$-dimensional subspace $H$",
  r"We show that the distribution $\widehat\Phi$ is a locally integrable function, which is continuous on $\R^n\setminus\{0\}$, and that for every $k$-dimensional subspace $H$"),
 (r"By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$. If $\eta$ runs",
  r"By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$ on $\R^n\setminus\{0\}$, and hence as distributions on $\R^n$, because by (a) both sides are locally integrable functions. If $\eta$ runs"),
 # m6 (fix R3 of the hostile audit): Remark 5.2
 (r"So Theorem~\ref{thm:main} says that $\mathcal S_k$ is a contraction from $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}.",
  r"So Theorem~\ref{thm:main} says that $\mathcal S_k$ extends to a contraction from the space of even functions in $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}. For a function $f$ in this space the relation between the mean values holds for almost every $H$."),
 # m7 (R1 of the hostile audit): "derivative" of J
 (r"two properties: its derivative at $G$ is this linear functional, and its integral over all rays",
  r"two properties: its formal derivative at $G$ is this linear functional (what we need is the tangent inequality \eqref{eq:tangent}), and its integral over all rays"),
 # m8: the companion papers call the question open
 (r"together with Theorem~\ref{thm:centroid} it contains Theorem~1 of \cite{Ivk2}. The following results",
  r"together with Theorem~\ref{thm:centroid} it contains Theorem~1 of \cite{Ivk2}. (Both papers were written before the present one; there the inequality of Corollary~\ref{cor:kpz} is still called open for the integers $k<n/2$ that do not divide $n$.) The following results"),
]
new = src
for old, rep in FIX:
    assert src.count(old) == 1, (src.count(old), old[:70])
    new = new.replace(old, rep)
# m9: the sets V_i, V of Section 6 become U_i, U (V_k(K) is the functional)
i, j = new.index(r'\section{Stability}'), new.index(r'\section{Polar centroid bodies}')
sec = new[i:j]
sec = sec.replace(r'\texorpdfstring{$V_i$}{V}', r'\texorpdfstring{$U_i$}{U}')
sec = re.sub(r'(?<![A-Za-z\\])(t|D|D_i|D\(t)?V(?=_i|\b(?!_))', lambda m: (m.group(1) or '')+'U', sec)
assert 'V_i' not in sec and 'tV' not in sec and 'DV' not in sec and sec.count('V_k') == new[i:j].count('V_k')
new = new[:i]+sec+new[j:]
d = difflib.unified_diff(src.splitlines(keepends=True), new.splitlines(keepends=True), 'a/main.tex', 'b/main.tex')
(HERE/'fixes.diff').write_text(''.join(d), encoding='utf8')
print('md5 after the fixes:', hashlib.md5(new.encode()).hexdigest())
