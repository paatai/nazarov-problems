# Curated by Paata Ivanisvili
# Replacements proposed by auditor 1; every old text must occur exactly once.
import glob, sys
R = '/agent/repos/nazarov-problems/'
OUT = '/tmp/w142/new/'
F = {}
P = R+'paper/coefficient-problem-finite-subsystems/main.tex'
S142 = glob.glob(R+'problems/N142-*/problem.tex')[0]
S141 = glob.glob(R+'problems/N141-*/problem.tex')[0]
L = []

def rep(key, f, old, new):
    L.append((key, f, old, new))

rep('1a', P, r"In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.",
r"""For real scalars part (a) is not new: it is in \cite[Section~1.3]{CPB}, after Theorem~8 there, even under the dual condition with every constant smaller than $1$, and it follows from \cite[Theorem~5.3]{LS}, because the solutions $v$ in the proof below vanish outside of the support of $b$. Part (b) was known with $2M_1C$ in place of $M_1C$ if the projections map $\cK$ into $M_1\cK$ for all $q$ \cite[Corollary~5.4]{LS}.

In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.""")
rep('1b', P, r"As far as we know, the theorems of this paper are new; the fact that",
r"As far as we know, the theorems of this paper are new (on Corollary~\ref{c:sections} see the remark after it); the fact that")
rep('2a', P, r"So it would be enough to answer the following question on the union of two large systems: \emph{let",
r"So a positive answer to the following question on the union of two large systems would be enough: \emph{let")
rep('2b', P, r"\begin{theorem}\label{t:stable}",
r"""In (b) the uniform bound is automatic. If (U) is false for some $C$, then for every $n$ there is a body $K_n\subset B^{m_n}$ that is $C$-large on $A_n$ and on $B_n$, $A_n\cup B_n=\{1,\dots,m_n\}$, but not $n$-large on $\{1,\dots,m_n\}$. The $\ell^2$-sum of the spaces with the unit balls $K_n$, with all coordinates as functionals, satisfies \eqref{eq:B}. It is $C$-large for the union of the sets $A_n$ and for the union of the sets $B_n$, but it is not large. So (U) is true if and only if the question at the end of Section~\ref{ssec:split} has a positive answer for every $C$. In the same way one sees that a positive answer to the question of Section~\ref{ssec:question} would give a bound for the constant of largeness that depends only on $C$.

\begin{theorem}\label{t:stable}""")
rep('3a', P, r"In the main example $X$ is a space of functions in $L^2$ of a probability space with $\|f\|_{L^2}\le\|f\|$, and $x_j(f)=(f,\psi_j)$ for an orthonormal system $\{\psi_j\}$. We write",
r"In the main example, the setting of \cite{Na}, $X$ is a space of functions in $L^2$ of a probability space with $\|f\|_{L^2}\le\|f\|$, and $x_j(f)=(f,\psi_j)$ for an orthonormal system $\{\psi_j\}$. The general case is not more general: if $(e_j)$ is an orthonormal sequence in $L^2[0,1]$, then the functions $\sum_jx_j(f)e_j$, $f\in X$, with the quotient norm of $X/\bigcap_j\ker x_j$, form such a space, and it has the same constants of largeness (defined below) as $X$, up to an arbitrarily small increase. We write")
rep('3b', P, r"The question is open, and we do not answer it. The difficulty is a lack of compactness.",
r"(He does not say that the space of functions is complete. We assume this; without completeness the answer is no \cite[Proposition~3.7]{LS}.) The question is open, and we do not answer it: Theorems~\ref{t:union} and~\ref{t:stable} reduce it to finite-dimensional statements that are open, too, and Theorems~\ref{t:sections} and~\ref{t:spill} give a positive answer under additional hypotheses. The difficulty is a lack of compactness.")
rep('5', P, r"if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM} or a UMD space \cite{MM},",
r"if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM}, for $X=C(T;Y)$ with a UMD space $Y$ \cite{MM},")
rep('4a', P, r"Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space. Then",
r"Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space, with $\|x_j\|\ge c>0$ for all $j$. Then")
rep('4b', P, r"For $B=\emptyset$, a linear symmetric positive $V$ and $\eps\to0$ this is Bang's argument.",
r"For a linear symmetric $V$ and $\eps\to0$ this is Bang's argument; there \eqref{eq:V4} is needed only for the unit vectors $y$, because the signs can be changed one after another.")
rep('6', P, r"We deduce that a positive answer would follow from a statement on convex bodies in $\R^m$ with constants that do not depend on $m$:",
r"We deduce that a positive answer would follow from a statement on convex bodies in $\R^m$ (in $\C^m$ for complex scalars) with constants that do not depend on $m$:")
rep('7', P, r"and the other terms are at most $\frac18R_k$ if $q_{k-1}$ is large enough",
r"and the sum of the other terms is at most $\frac18R_k$ if $q_{k-1}$ is large enough")
# optional: the example of Kalton and Peck
rep('O1a', P, r"see also Kalton and Peck \cite{KP}. We have not checked whether the finite-dimensional parts of their spaces satisfy (T1)--(T3).)",
r"see also Kalton and Peck \cite{KP}. The finite-dimensional parts of the space of Kalton and Peck satisfy (T1)--(T3) in suitable coordinates, see Remark~\ref{r:KP}.)")
rep('O1b', P, r"By Theorem~\ref{t:bang} $K$ is $C'$-large with $C'=72C_1/c_0=72\cdot72\cdot8\,C^8$. \qed",
r"""By Theorem~\ref{t:bang} $K$ is $C'$-large with $C'=72C_1/c_0=72\cdot72\cdot8\,C^8$. \qed

\begin{remark}\label{r:KP}
Let $A$ and $B$ be two copies of $\{1,\dots,n\}$, let $\kappa(\beta)_j=\beta_j\ln(|\beta|/|\beta_j|)$ for $\beta\in\R^n$ (and $\kappa(\beta)_j=0$ if $\beta_j=0$), $0<\eps\le(1+\ln n)^{-1}$, and let $K$ be the convex hull of all vectors $\frac13(\beta+\eps\kappa(\beta),\beta)$ with $|\beta|\le1$ and $\frac13(\alpha,0)$ with $|\alpha|\le\eps$. Then (T1)--(T3) hold with $C=3$. Indeed, $|\kappa(\beta)|\le(1+\ln n)|\beta|$, so $K\subset B^{2n}$. For $|\beta|=|y|=1$ we have
\[
|\ip{\kappa(\beta)}y-\ip\beta{\kappa(y)}|=\Bigl|\sum_j\beta_jy_j\ln\frac{|y_j|}{|\beta_j|}\Bigr|\le\frac1e\sum_j\max(\beta_j^2,y_j^2)\le\frac2e,
\]
because $\ln t\le t/e$ for $t\ge1$. As in the proof of \eqref{eq:zadd} this implies $|\kappa(\sum_i\beta_i)-\sum_i\kappa(\beta_i)|\le\frac4e\sum_i|\beta_i|$, and the first part of (T2) follows. The second part and (T1) are clear, and for (T3) one takes $\beta=y/|y|$, because $\ip{\kappa(\beta)}\beta\ge0$. In the coordinates $((v_A-v_B)/\eps,v_B)$ the norm with the unit ball $K$ is equivalent, with constants that do not depend on $n$ and $\eps$, to $|w-\kappa(\beta)|+|\beta|$ for $(w,\beta)\in\R^n\times\R^n$. This is the quasi-norm of the $n$-dimensional part of the space of Kalton and Peck \cite{KP}, which is not isomorphic to a Hilbert space. So these norms are not uniformly equivalent to Hilbert norms.
\end{remark}""")
# sheets
rep('S1', S142, r"Consequences: if $X$ is finitely $C$-large for every $C>1$, then it is $C$-large for every $C>1$. If",
r"Consequences: if $X$ is finitely $C$-large for every $C>1$, then it is $C$-large for every $C>1$ (for real scalars this is already in the paper \texttt{coefficient-problem-banach}, Section~1.3, of 29~December 2026). If")
rep('S2', S142, r"(Before, this was known to us only if the sections on \emph{all} intervals",
r"(Before, (a) was known to us only if the sections on \emph{all} intervals")
rep('S3', S142, r"under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(128C^2)/C$. Moreover (FD-U) is equivalent to its infinite form: if $X$ is $C$-large for $A$ and for $B$, then it is $C'(C)$-large for $A\cup B$.",
r"under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(12C^2)/C$. Moreover (FD-U) is equivalent to its infinite form: if $X$ is $C$-large for $A$ and for $B$, then it is $C'(C)$-large for $A\cup B$. (It is enough that such an $X$ is always large for $A\cup B$; with $\ell^2$-sums one sees that the bound is then automatic.)")
rep('S4', S142, r"is mapped back to the space by $S^{**}$.",
r"is mapped back to the space by $S^{**}$. (The paper named below has a shorter proof with averages in $X$ itself, without $\ell^1$ and without the bidual.)")

txt = {}
for key, f, old, new in L:
    t = txt.setdefault(f, open(f).read())
    n = t.count(old)
    if n != 1:
        print('PROBLEM', key, n); sys.exit(1)
    if '--no-optional' in sys.argv and key.startswith('O'):
        continue
    txt[f] = t.replace(old, new)
import os
os.makedirs(OUT, exist_ok=True)
for f, name in ((P, 'main'), (S142, 'N142'), (S141, 'N141')):
    if f in txt:
        open(OUT+name+'.tex', 'w').write(txt[f])
print('all old texts occur once:', len(L))
