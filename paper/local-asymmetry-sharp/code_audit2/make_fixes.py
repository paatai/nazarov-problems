"""Builds fixes.diff from the list of replacements of AUDIT_paper_2.md.  Every old text must occur exactly once in main.tex."""
import hashlib, subprocess, pathlib, difflib, shutil, re, sys
src = pathlib.Path(__file__).resolve().parent.parent/'main.tex'
t = src.read_text(); assert hashlib.md5(src.read_bytes()).hexdigest() == '49ae6c610f3512c3ea1f46b71236440a'
F = []                                              # (issue, old, new)
add = lambda i, o, n: F.append((i, o, n))
# ---------------------------------------------------------------- M1: Theorem C with the square of the logarithm
add('M1', r'''$\frac b{\log\lambda}\bigl(1+\log\min(R\sqrt\lambda,\log\lambda)\bigr)$ with''',
          r'''$\frac b{\log\lambda}\bigl(1+(\log\min(R\sqrt\lambda,\log\lambda))^2\bigr)$ with''')
add('M1', r'''\Bigl(1+\log\min\bigl(R\sqrt\lambda,\ \log\lambda\bigr)\Bigr)''',
          r'''\Bigl(1+\bigl(\log\min(R\sqrt\lambda,\ \log\lambda)\bigr)^2\Bigr)''')
add('M1', r'''\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{C/b} .''', r'''\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}} .''')
add('M1', r'''Counting such steps in disjoint discs, on all scales between the wavelength and the smaller of $R$ and $(\log\lambda)^{1/3}\lambda^{-1/2}$, gives the logarithmic gain.''',
          r'''Such a chain starts near every point of the disc. We weight every step by the number of chains that pass through it. The Cauchy--Schwarz inequality and a count of these numbers on all dyadic scales between the wavelength and the smaller of $R$ and $(\log\lambda)^{1/3}\lambda^{-1/2}$ then give the square of the logarithm.''')
add('M1', r'''The continuation of inverse branches along rays goes back to Gross \cite{Gr}, and the length--area method is standard.''',
          r'''The continuation of inverse branches along rays goes back to Gross \cite{Gr}, and the length--area method is standard. The counting step in the proof of Theorem~\ref{thm:C} is known for spanning trees of a square grid, from the theory of optimal channel networks \cite[Theorem~4]{BBB}.''')
add('M1', r'''\ge b_1\frac{\log\kappa}{\log\lambda}R^2 .''', r'''\ge b_1\frac{(\log\kappa)^2}{\log\lambda}R^2 .''')
add('M1', r'''\frac{\sa_*}{32}\cdot\frac{\log\kappa}{\log\lambda}R^2 ,
\]
since $\log\kappa\le\kappa\le(\log\lambda)^{1/3}$.''', r'''\frac{\sa_*}{32}\cdot\frac{(\log\kappa)^2}{\log\lambda}R^2 ,
\]
since $(\log\kappa)^2\le\kappa\le(\log\lambda)^{1/3}$.''')
i = t.index(r'''Suppose now that $\sa_p\le\sa_*$ for every zero $p\in B(x,\frac R2)$. Let $16\le\rho'''); j = t.index(r'''The discs $B(p(Q),\sigma)$, $Q\in\cQ$, are contained in''')
add('M1', t[i:j], r'''Suppose now that $\sa_p\le\sa_*$ for every zero $p\in B(x,\frac R2)$. Let $\cQ$ be the set of all cells $Q$ that contain a zero and have $p(Q)\in B(x,\frac R2)$. Let $y_1,\dots,y_J\in B(x,\frac R4)$ be a maximal set of points with pairwise distances at least $14\lambda^{-1/2}$; by (F3), $J\ge c_g\kappa^2$. Put $N=\lfloor\frac\kappa4\rfloor-7\ge\frac\kappa8$, and for $1\le j\le J$ let $Q_0(j),\dots,Q_N(j)\in\cQ$ be the path of Lemma~\ref{lem:paths} for $y=y_j$. For $Q\in\cQ$ let $A_Q$ be the number of indices $j$ for which $Q$ is one of the cells $Q_0(j),\dots,Q_{N-1}(j)$. The cells of a path are pairwise distinct, so Lemma~\ref{lem:paths}(iii) gives
\[
\sum_{Q\in\cQ}\frac{A_Q}{\sa_Q}=\sum_{j=1}^J\sum_{i=0}^{N-1}\frac1{\sa_{Q_i(j)}}\le\frac{4J\ell_{\max}}{c_0} ,
\]
and by the Cauchy--Schwarz inequality
\begin{equation}\label{eq:weights}
\Bigl(\sum_{Q\in\cQ}A_Q^{1/2}\Bigr)^2\le\sum_{Q\in\cQ}\frac{A_Q}{\sa_Q}\cdot\sum_{Q\in\cQ}\sa_Q\le\frac{4J\ell_{\max}}{c_0}\sum_{Q\in\cQ}\sa_Q .
\end{equation}

We bound the left-hand side from below. For an integer $k\ge0$ with $2^{k+1}\le N$ let $A_{Q,k}$ be the number of indices $j$ such that $Q=Q_i(j)$ for some $i$ with $2^k\le i<2^{k+1}$. Then $\sum_kA_{Q,k}\le A_Q$ and $\sum_{Q\in\cQ}A_{Q,k}=2^kJ$, again because the cells of a path are distinct. If $Q=Q_i(j)$ with $i<2^{k+1}$, then $d(y_j,p(Q))\le(6.5+2^{k+1})\lambda^{-1/2}$ by Lemma~\ref{lem:paths}(i). Since the points $y_j$ have distances at least $14\lambda^{-1/2}$, (F3) gives $A_{Q,k}\le C_g4^k$. Hence, if $A_Q\ge1$,
\[
\sum_k2^{-k}A_{Q,k}\le\sum_{2^k\le A_Q^{1/2}}C_g2^k+A_Q^{-1/2}\sum_kA_{Q,k}\le C_gA_Q^{1/2} .
\]
We sum over $Q\in\cQ$. There are $\lfloor\log_2N\rfloor\ge c\log\kappa$ admissible values of $k$, and each of them contributes $J$ on the left. So $\sum_{Q\in\cQ}A_Q^{1/2}\ge c_gJ\log\kappa$, and by \eqref{eq:weights}
\[
\sum_{Q\in\cQ}\sa_Q\ge c_g\frac{J(\log\kappa)^2}{\ell_{\max}}\ge c_g\frac{\kappa^2(\log\kappa)^2}{\log\lambda} .
\]
''')
add('M1', r'''because $1+\log128<6$.''', r'''because $1+(\log128)^2<25$.''')
add('M1', r'''\Area(\{f>0\}\cap D)\ge c_g\frac{\log\kappa_*}{\log\lambda}R^2 .''', r'''\Area(\{f>0\}\cap D)\ge c_g\frac{(\log\kappa_*)^2}{\log\lambda}R^2 .''')
add('M1', r'''Finally, $\log\kappa_*\ge\frac13\log\min(\kappa,\log\lambda)$ and $\log\kappa_*\ge1$, so $\log\kappa_*\ge\frac16\bigl(1+\log\min(\kappa,\log\lambda)\bigr)$.''',
          r'''Finally, $\log\kappa_*\ge\frac13\log\min(\kappa,\log\lambda)$ and $\log\kappa_*\ge1$, so $(\log\kappa_*)^2\ge\frac1{18}\bigl(1+(\log\min(\kappa,\log\lambda))^2\bigr)$.''')
add('M1', r'''In this case it gives $1+\log\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{C/b}$.''',
          r'''In this case it gives $1+(\log\min(r_i\sqrt{\lambda_i},\log\lambda_i))^2\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}}$.''')
add('M1', r'''\frac{b'(1+\log^+c)}{\log\lambda_n}''', r'''\frac{b'(1+(\log^+c)^2)}{\log\lambda_n}''')
add('M1', r'''lies between $b'(1+\log c)/\log\lambda_n$ and''', r'''lies between $b'(1+(\log c)^2)/\log\lambda_n$ and''')
add('M1', r'''\bibitem[Be]{Be}''', r'''\bibitem[BBB]{BBB}
P.~Balister, J.~Balogh, E.~Bertuzzo, B.~Bollob\'as, G.~Caldarelli, A.~Maritan, R.~Mastrandrea, R.~Morris and A.~Rinaldo, \emph{River landscapes and optimal channel networks}, Proc. Natl. Acad. Sci. USA \textbf{115} (2018), no.~26, 6548--6553, \href{https://doi.org/10.1073/pnas.1804484115}{doi:10.1073/pnas.1804484115}.

\bibitem[Be]{Be}''')
# ---------------------------------------------------------------- minor issues
add('m1', r'''Its order as a function of $c$ is not known.''',
          r'''Its order as a function of $c$ is not known. In particular, we do not answer the question in the title of \cite[\S7.2]{NPS}, at which scale quasi-symmetry breaks, that is, from which radii on the ratio is bounded from below by a positive constant. On the round sphere such a bound fails for certain radii $c_n/n$ with $c_n\to\infty$ \cite[Corollary~D]{Iv}.''')
add('m2', r'''Lecture abstracts of Logunov (for instance, ``Sign of Laplace eigenfunctions'', MIT PDE/Analysis Seminar, 16 April 2024) announce joint work with Nazarov and mention the question of the scale at which quasi-symmetry breaks down. We have not seen the work, and we do not know how it is related to Theorem~\ref{thm:C}.''',
          r'''Lecture abstracts of Logunov since 2022 (``Sign of eigenfunctions'', University of Zurich, 2 December 2022; ``Sign of Laplace eigenfunctions'', MIT PDE/Analysis Seminar, 16 April 2024) announce joint work in progress with Nazarov on the distribution of the sign, and the second one names the question of \cite{NPS} at which scale quasi-symmetry breaks down. We have not seen this work, and we do not know how it is related to Theorems~\ref{thm:A} and~\ref{thm:C}.''')
add('m3', r'''but it is not known whether such a factorization exists.''', r'''but, as far as we know, it is open whether such a factorization exists.''')
add('m3', r'''Our proofs avoid the question, and it remains open; its application''', r'''Our proofs avoid the question. As far as we know, it is open; its application''')
add('m4', r'''the half-plane $\{\Re G>0\}$ has to be replaced by a sector''', r'''the half-plane $\{\Re G>0\}$ is replaced by a sector''')
add('m5', r'''We keep $K$ arbitrary because its value plays no role in the argument.''', r'''An arbitrary $K$ costs nothing and gives Remark~\ref{rem:K}.''')
add('m5', r'''By \eqref{eq:betau} this is \eqref{eq:thmB}.
\end{proof}
''', r'''By \eqref{eq:betau} this is \eqref{eq:thmB}.
\end{proof}

\begin{remark}\label{rem:K}
The last proof uses of $\Psi$ only that it is quasiregular. So for every $K\ge1$ there is $c(K)>0$ such that
\[
\bigl|\{z:|z|<\tfrac14,\ u(z)>0\}\bigr|\ge\frac{c(K)}{\log(3+\beta_u)},\qquad\beta_u=\log\frac{\max_{|z|\le3/4}|u|}{\max_{|z|\le1/8}|u|} ,
\]
for every nonconstant $K$-quasiregular map $\Psi=u+iv$ of $\D$ with $u(0)=0$. The change of variables of \cite{NPS} and the area distortion theorem give only the lower bound $c(K)(\log(3+\beta_u))^{-K}$.
\end{remark}
''')
add('m6', r'''\osc_Eh=\sup_Eh-\inf_Eh$.''', r'''\osc_Eh=\sup_Eh-\inf_Eh$, and $\log^+t=\max\{\log t,0\}$ for $t\ge0$.''')
add('m7', r'''\item[(Q3)] Let $\Sigma\subset\C$ be open,''', r'''\item[(Q3)] \emph{Analytic properties} \cite[Ch.~II]{Ahl}. Let $\Sigma\subset\C$ be open,''')
add('m8', r'''companion paper, 2026, in this repository (\texttt{paper/quasisymmetry-scale}).''', r'''companion paper, 2026.''')
new = t
for iss, o, n in F:
    assert t.count(o) == 1, (iss, t.count(o), o[:80]); assert new.count(o) == 1, (iss, o[:80]); new = new.replace(o, n)
print(len(F), 'replacements,', len({f[0] for f in F}), 'issues; every old text occurs exactly once')
out = pathlib.Path('/tmp/aud2/fix'); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); (out/'main.tex').write_text(new)
d = ''.join(difflib.unified_diff(t.splitlines(True), new.splitlines(True), 'a/main.tex', 'b/main.tex')); (src.parent/'code_audit2'/'fixes.diff').write_text(d)
for _ in range(3): r = subprocess.run(['nice', '-n', '10', 'pdflatex', '-interaction=nonstopmode', 'main.tex'], cwd=out, capture_output=True, text=True, errors='replace')
log = (out/'main.log').read_text(errors='replace')
bad = [l for l in log.splitlines() if re.search(r'Warning|Overfull|Underfull|undefined|^!', l)]
print('pdflatex exit', r.returncode, '| warnings/boxes/errors:', bad, '|', re.findall(r'Output written.*', log))
