Curated by Paata Ivanisvili

# Hostile audit D — N187: Theorem U of `blind_reconstruction_C.md` (bounded orthonormal bases for the inner product of $L^2(J)$ itself)

Audited file: `blind_reconstruction_C.md`. I read the version with md5 `f9e110afd3efc6a7c6aafea7c29f0fae` (Sections 1 and 2) at 01:52 PT and then all later versions; the last one has md5 `5ed653da3763e427bae674c02eedbfe9` (02:18 PT). The changes after the first version do not touch the proofs of Sections 1.0–1.4. I did not read `blind_reconstruction_D.md`, `blind_hints_D.md`, `blind_statements_D.md` or `code_blind_D/`. Work: 22 December 2026, 01:52–02:18 PT.

## 0. Verdicts

| Item | Verdict |
|---|---|
| Lemma 1.1 (Carleson–Hunt theorem for integrals) | **VALID** |
| Lemma 1.2 (identity for the reproducing kernel) | **VALID** |
| Lemma 1.3 (averaging over the parameter) | **VALID** (known formula of Birman and Solomyak, F1) |
| (1.1)–(1.6), end of the proof | **VALID** |
| **Theorem U**: for every multiset $Z$ of $N$ complex numbers and every bounded interval $J$, $H(Z)$ has a basis, orthonormal in $L^2(J)$, with $\lvert u_j\rvert\le Cd^{-1/2}$ on $J$, $C$ absolute | **VALID** |
| **Corollary**: for every finite set of real frequencies there is a basis, orthonormal in $L^2(3I)$, bounded by $C$ on $I$ | **VALID** |
| Proposition 1.4 (weight $e^{-2\kappa\lvert x\rvert}$ on $\mathbb R$, elementary) | **VALID** |
| Section 2 (the special weight $w_N$ of Theorem 9, exponent $\frac12$) | **VALID** |
| Section 3, Example 3.1 (an inner product between the two norms that does not work) | **VALID** |
| Novelty | Theorem U and Lemma 1.2(b): new as far as I can tell |

I tried to break every step and found no error. The proof is complete. It is short, and its only deep ingredient is the Carleson–Hunt theorem for $p=2$.

## 1. Fixes (credits only)

**F1 (Lemma 1.3).** The formula $\int_0^1\operatorname{tr}\bigl(B\,F(A_0+sB)\bigr)ds=\int F\,\xi\,d\lambda$, with the spectral shift function $0\le\xi\le\operatorname{rank}B$ for $B\ge0$, is due to M. Sh. Birman and M. Z. Solomyak, *Remarks on the spectral shift function*, J. Soviet Math. 3 (1975), 408–419; a short proof is in B. Simon, *Spectral averaging and the Krein spectral shift*, Proc. Amer. Math. Soc. 126 (1998), 1409–1413. Lemma 1.3 is this formula with $B=Q_a+Q_b$. Cite both instead of "known from the theory of rank one perturbations".

**F2 (wording, optional).** The theorem gives more than existence. By Markov's inequality the average in (1.6) is at most $2(4+40C_H)$ for a set of $s\in[0,1]$ of measure at least $\frac12$. So the basis is obtained by diagonalizing one Hermitian $N\times N$ matrix $A_s$ with such an $s$, and by one application of a Haar matrix. This should be said, because the source writes "we do not know a construction for such a basis in general".

## 2. Line by line

**Lemma 1.1.** *Scaling:* both sides are multiplied by $|S|$, since $|S|^2\cdot|S|^{-1}=|S|$; the factor $e^{-i\lambda\sigma}$ has modulus one because $\lambda$ is real. ✓. *Discretization:* $\int_{k/M}^{(k+1)/M}e^{-i\lambda t}dt=e^{ik\theta}\int_0^{1/M}e^{-i\lambda t}dt$ with $\theta=-\lambda/M$, and the last incomplete step contributes at most $\|f\|_\infty/M$. ✓. *Reduction to partial sums:* the frequencies of $g$ are $M,\dots,2M-1$, so $S_{M+m-1}g=e^{iM\theta}P_m$ for $1\le m\le M$. ✓. *Constant:* $\int_{-\pi}^\pi\max_m|P_m|^2d\theta\le2\pi C_0^2\sum|c_k|^2$, and $d\lambda=M\,d\theta$. ✓. *Limit:* for fixed $\lambda$ the supremum for $f_M$ converges, because $\|f_M-f\|_\infty\to0$; the domain $|\lambda|\le\pi M$ exhausts $\mathbb R$; Fatou's lemma. ✓. Only continuous (complex valued) $f$ are needed, and $k_a,k_b$ are entire. *Source:* L. Grafakos, *Classical Fourier Analysis*, 3rd ed., Theorem 4.3.14 (all $1<p<\infty$, $C^\infty(\mathbb T)$, supremum over $N\in\mathbb Z_+$). I read it there. ✓.

**Lemma 1.2.** (a) uses only that $H$ is invariant under $d/dx$, so that $e_j'=\sum_k\langle e_j',e_k\rangle e_k$ holds on all of $\mathbb R$, and $\langle e_j',e_k\rangle+\langle e_j,e_k'\rangle=[e_j\bar e_k]_a^b$. ✓. (b) Integration by parts with the primitive $x-c$, $K(p,p)=\int_J|k_p|^2$, $b=c+\frac\ell2$, $a=c-\frac\ell2$. ✓. Test: for $H=\operatorname{span}\{e^{\kappa x}\}$ both parts can be checked by hand. ✓. This identity is the heart of the matter: $\|k_a\|^2=K(a,a)$ can be of order $N^2/\ell$, but the weight $x-a$ brings it down to $N$.

**1.2.** $\langle Q_pf,g\rangle=f(p)\overline{g(p)}$, so $Q_p\ge0$. $D-D^*=-i(Q_b-Q_a)$ is exactly the boundary term of one integration by parts. It holds for complex $\zeta$ as well: reality of $Z$ is used nowhere, because $D$ itself need not be close to a self-adjoint operator. $A_s$ is self-adjoint for real $s$, so all $\lambda_j(s)$ are real. ✓. *Branches:* $s\mapsto A_s$ is a real-affine family of Hermitian matrices, so by Rellich's theorem (Kato, Chapter II, Theorem 6.1 and §6.2) there are real-analytic $\lambda_j$ and *orthonormal* bases $v_j(s)$ on the whole line, through all crossings; for every $s$ the $\lambda_j(s)$ are all eigenvalues with multiplicity. ✓. $\lambda_j'=\langle(Q_a+Q_b)v_j,v_j\rangle=m_j$. ✓.

**Lemma 1.3.** Substitution in each branch; $n(\lambda)=n_0(\lambda)-n_1(\lambda)$ because $\lambda_j(0)\le\lambda_j(1)$; $n(\lambda)\le2$ by Weyl's inequality for a non-negative perturbation of rank at most two. Multiple eigenvalues are counted with multiplicity on both sides. ✓.

**1.3.** $A_sv=\lambda v$ means $v'=i\lambda v-iR$; (1.2) follows. ✓. The functions $k_a,k_b$, the shells, the points $y_S$ and $F$ depend neither on $s$ nor on $j$. This is what makes the averaging possible. ✓. *Shells:* $|S|\le d\le2|S|$ on $S$; the two families meet at the midpoint. ✓. *Continuity of $F$:* $F_S\le|S|(K(a,a)+K(b,b))$ and $\sum|S|^2<\infty$, so the series converges uniformly in $\lambda$. This bound depends on $Z$, but it is used only for continuity. ✓. *(1.4):* on $S$ we have $|S|\le d(x)\le\min(x-a,b-x)$; so the *same* bound serves for $k_a$ near $b$ and for $k_b$ near $a$; sum over $S$ and Lemma 1.2(b). ✓. *$y_S$:* exists by the mean value theorem for the continuous function $K(x,x)$. ✓. *(1.5):* $|\int_{y_S}^x|\le2\sup_{x\in S}|\int_\sigma^x|$, $|s\pm\frac i2|\le\frac{\sqrt5}2$, Cauchy–Schwarz over $\{a,b\}$; then $(p+q)^2\le2p^2+2q^2$ and $d\le2|S|$. ✓.

**1.4.** $\sum_j|v_j(s)(y_S)|^2=K(y_S,y_S)$ for every $s$; $\sum_S|S|K(y_S,y_S)\le N$. ✓. Sums over $S$ and $j$ may be exchanged (non-negative terms). The integrand is continuous in $s$, because $f\mapsto\sup_Jd^{1/2}|f|$ is a norm on the finite-dimensional space $H$ and $v_j(s)$ is continuous; so there is no measurability problem. ✓. *(Abs)* is applied to the functions $d^{1/2}f$ on $X=J$: they are bounded, $f\mapsto d^{1/2}f$ is injective, and the inner product is transported from $H$; Theorem 2 of part A does not require that it comes from a measure on $X$. The matrix is real orthogonal, so complex scalars make no difference. ✓.

**Corollary.** $J=(-1,2)$, $d\ge1$ on $I$. ✓.

**Remarks 1.5.** 1: with $\kappa\ge1/\ell$ the point $b-\frac1{2\kappa}$ is at distance $\frac1{2\kappa}$ from $b$ and at least as far from $a$; $|u|^2\ge\frac1{ed}$ there. ✓. 2: $K(0,0)=N^2$ for polynomials of degree less than $N$ in $L^2(0,1)$. ✓. 3–5 ✓.

**Proposition 1.4.** $D-D^*=-2i\kappa T$ from $w'=-2\kappa\operatorname{sgn}(x)w$; the boundary terms at $\pm\infty$ vanish, since the elements of $H(\Xi)$ grow polynomially for real $\Xi$. $v'=i\lambda v+\kappa Tv$; $w(x)\le e^2w(t)$ for $|x-t|\le\frac1\kappa$; the constant is $2e$. ✓. A remarkable shortcut, but this weight is not admissible for the source, which needs functions supported in $3I$.

**Section 2.** Same scheme as part A3, with a rectangle instead of a shifted line. Growth lemma: $K'n/2=5T/2$, nodes in $[\frac14,\frac34]$, $2T^{1/2}e^{30T}\le e^{32T}$. ✓. Rectangle: $|z-\frac12|\le(\frac94+y_0^2)^{1/2}\le2$; upper side $e^{-(c_i-c_l)y_0}$ with $y_0=\frac\pi{8A}$; vertical sides $\exp(-C_0N/\sqrt2)$. ✓. (2.3)–(2.5), Löwdin step, absorption. ✓. After Theorem U this section has no importance for the question.

**Section 3.** $K(a,a)=N^2/\ell$; equality of the two terms in Lemma 1.2(b) for real $Z$ by the antiunitary map $f\mapsto\overline{f(a+b-\cdot)}$. ✓. *Example 3.1:* lacunary frequencies, $\sup_I|f|\ge\frac12\sum|f_k|$; $P=\frac12(1+N^{-1/2}\mathcal H)$ is a projection, since $\mathcal H$ is symmetric and $\mathcal H^2=N$; $UU^*=(1+P)^{-1}=1-\frac12P$; $\frac14(N-1)N^{1/2}\le4\sum_j\sup_I|u_j|^2$. So some $\sup_I|u_j|\ge cN^{1/4}$. ✓. The example shows that the theorem depends on the special structure of $L^2(J)$.

## 3. The attack points of the task

| Attack point | Result |
|---|---|
| Lemma 1.1, sums to integrals; complex frequencies | correct; $\lambda$ is real for every $Z$ |
| Rellich branches, multiple eigenvalues | correct, see 1.2 |
| $n(\lambda)\le2$ | correct (Weyl) |
| continuity and measurability in $s$ | continuous |
| choice of $y_S$ | independent of $s$ and $j$; correct |
| shells near the end points | the sum converges by Lemma 1.2(b), uniformly in $Z$ |
| (Abs) for functions with the weight $d^{1/2}$ | correct |
| complex $Z$, multiplicities | correct, nothing changes |
| does a constant depend on $N$, $Z$ or $J$? | no; the statement is invariant under affine changes of the variable |

## 4. Numerics (evidence only)

`theorem_u_check.py`: an orthonormal basis of $H(Z)$ in $L^2(-1,2)$ is computed with ball arithmetic, then $D$, $Q_a$, $Q_b$ and $A_s$ as matrices in this basis. The table contains the mean over $j$ of $\sup_Jd|v_j(s)|^2$, averaged over 41 values of $s$ (the quantity bounded in 1.4 by $4+40C_H$); the maximum over these $s$; the same mean for a random orthonormal basis; and $K(a,a)+K(b,b)$.

| $Z$ | $N$ | average over $s$ | maximum over $s$ | random basis | $K(a,a)+K(b,b)$ |
|---|---|---|---|---|---|
| one real point | 1 | 0.50 | 0.50 | 0.50 | 0.667 |
| the point $3i$ | 1 | 0.37 | 0.37 | 0.37 | 6 |
| the point $40i$ | 1 | 0.37 | 0.37 | 0.37 | 80 |
| one point, multiplicity 6 | 6 | 0.34 | 0.35 | 0.56 | 24 |
| one point, multiplicity 24 | 24 | 0.41 | 0.41 | 0.86 | 384 |
| one point, multiplicity 48 | 48 | 0.45 | 0.45 | 1.08 | 1540 |
| two clusters $8+8$, distance 64 | 16 | 0.37 | 0.38 | 0.99 | 86.1 |
| two clusters $16+16$, distance 128 | 32 | 0.40 | 0.40 | 1.03 | 343 |
| $0$, $2^i$ with multiplicity $2^i/4$, $i\le6$ | 32 | 0.46 | 0.48 | 1.17 | 235 |
| $0$, $\pm2^i$ with multiplicity $2^i/8$, $i\le6$ | 31 | 0.40 | 0.41 | 1.27 | 115 |
| self-similar, $2^5$ points, ratio $2.2$ | 32 | 0.52 | 0.55 | 2.26 | 22 |
| random real points, mean gap 6 | 16 | 0.51 | 0.56 | 1.51 | 20.7 |
| random real points, mean gap 6 | 40 | 0.52 | 0.58 | 1.89 | 43.2 |
| $2\pi k$ with noise $0.01$ | 24 | 0.50 | 0.52 | 1.85 | 16 |
| $2\pi k$ with multiplicity 4 | 32 | 0.44 | 0.45 | 1.22 | 342 |
| random complex, $\lvert\mathrm{Re}\rvert<40$, $\lvert\mathrm{Im}\rvert<10$ | 16 | 0.69 | 0.71 | 0.71 | 188 |
| random complex, $\lvert\mathrm{Re}\rvert<60$, $\lvert\mathrm{Im}\rvert<30$ | 32 | 0.76 | 0.78 | 0.77 | 927 |
| $it$, $t=-30,-26,\dots,30$ (real exponentials) | 16 | 0.32 | 0.33 | 0.45 | 514 |
| 6 points on $\lvert\zeta\rvert=20$, multiplicity 4 | 24 | 0.37 | 0.37 | 0.64 | 585 |

In all cases $A_s$ is self-adjoint and Lemma 1.2(a) holds up to $10^{-15}$, Lemma 1.2(b) up to the error of the trapezoidal rule ($10^{-4}$ or less), and $n(\lambda)\le2$. For 8 of the sets I also computed $F$: $\int F\,d\lambda/N$ lies between 2.4 and 5.3, and $\int_0^1\sum_jm_jF(\lambda_j)ds$ is at most 0.36 times $2\int F\,d\lambda$.

*Growth in $N$.* One point of multiplicity $N$ (`legendre_large.py`, exact matrices): the average over $s$ is $0.347,0.425,0.486,0.523,0.535$ for $N=8,32,128,512,1024$, while $K(a,a)+K(b,b)=N^2$. Arithmetic progressions with steps $2.2$, $3.0$, $3.8$, $5.0$ (`progressions_large.py`), $N=50,100,200,400,800$: step 2.2: $0.524, 0.525, 0.525, 0.525, 0.525$; step 3.0: $0.718, 0.719, 0.719, 0.719, 0.719$; step 3.8: $0.920, 0.926, 0.922, 0.922, 0.921$; step 5.0: $0.501, 0.509, 0.514, 0.517, 0.520$. Subsets and perturbations: step 2.6, random half of 2N, $N=100$: $0.601$; step 3.4 with noise 0.3, $N=100$: $0.796$; step 2.6, random half of 2N, $N=400$: $0.611$; step 3.4 with noise 0.3, $N=400$: $0.805$. (Step $3.8$ is the worst case found in the search for bad sets in the audited file.) Nothing grows with $N$.

## 5. Literature and novelty

Searches (22 December 2026, 01:55–02:15 PT): arXiv (translation invariant spaces and orthonormal bases; uniformly bounded orthonormal bases, 17 hits; bases of exponential sums; spectral averaging together with the Carleson–Hunt theorem), general web searches on the same topics, and the earlier searches for parts A–A3 (41 citing entries of the source).

- Nothing on Theorem U or on the question of the source was found.
- The finite-dimensional translation invariant spaces are the spaces $H(Z)$: P. M. Anselone, J. Korevaar, Proc. Amer. Math. Soc. 15 (1964), 747–752. ✓.
- Lemma 1.2(a) is the diagonal case of $(\partial_x+\partial_y)K(x,y)=K(x,b)K(b,y)-K(x,a)K(a,y)$, an identity of Krein–Sobolev and Christoffel–Darboux type (D. Alpay et al., *Krein systems*, arXiv:0903.4778, (2.1)). I did not find (b).
- Lemma 1.3 is known (F1). Absorption is known (Olevskii).
- For ordinary differential operators the boundedness of eigenfunctions is classical (V. A. Il'in, I. Joó; V. Komornik), but the bounds there depend on the operator, and the operators are local.

**Verdict: Theorem U is new as far as I can tell.** It is the strongest form of the answer that one can expect: a fixed inner product, all frequency sets, an absolute constant.

## 6. Match with the question, and accepted wording

The published version of the source asks first for "an (almost) orthonormal basis of the Hilbert space", where the Hilbert space is $H\subset L^2(3I)$, "or an appropriate perturbation of the Hilbert space", "which consists of functions with universally bounded $L^\infty$ norm, independent of $N$". The Corollary gives an orthonormal basis of the Hilbert space $H\subset L^2(3I)$ *itself*, bounded on $I$, which is the interval that carries the function $f_I$ in the source. No perturbation is needed. On all of $3I$ a uniform bound is impossible: for frequencies close to one point $\max_j\sup_{3I}|u_j|^2\ge K(a,a)/N\approx N/3$ for every orthonormal basis. So N187 is **solved** in its strongest form, and the weighted form, which the sheet lists as open, is solved too, with $w=\mathbf 1_{3I}$. Theorem A of the present sheet (a general inner product), Theorem C (the inner product of $L^2(3I)$ with constants depending on $k$ and $K$) and Theorem 9 of part A3 are superseded.

Accepted header line: "verified (passed hostile audit and blind reconstruction); solved --- yes, in the strongest form: for every finite set of real frequencies the space $H$ with the inner product of $L^2(3I)$ itself has an orthonormal basis that is bounded on $I$ by an absolute constant. No perturbation of the inner product is needed, and the basis is explicit up to the choice of one real parameter." (To be used only if the blind reconstruction confirms Theorem U.)

Accepted statement and complete proof for the sheet (test-compiled in a copy of the sheet, no overfull boxes, no undefined references):

```latex
\smallskip\noindent\textbf{Theorem A.} \emph{There is an absolute constant $C$ with the following property. Let $Z$ be a finite multiset of $N\ge1$ complex
numbers, let $J=(a,b)$ be a bounded interval and $d(x)=\min(x-a,b-x)$. Then $H(Z)=\operatorname{span}\{x^re^{i\zeta x}:\zeta\in Z,\ 0\le r<m(\zeta)\}$ has
a basis $u_1,\dots,u_N$ that is orthonormal in $L^2(J)$ and satisfies}
\[
|u_j(x)|\le C\,d(x)^{-1/2}\qquad(x\in J,\ 1\le j\le N).
\]

\noindent\textbf{Corollary.} \emph{For every $N$ and all real $\xi_1<\dots<\xi_N$ the space $H=\operatorname{span}\{e^{i\xi_jx}\}$ has a basis
$u_1,\dots,u_N$ that is orthonormal in $L^2(3I)$ and satisfies $\sup_I|u_j|\le C$ for all $j$, with an absolute constant $C$.} (Take $J=3I=(-1,2)$; then
$d\ge1$ on $I=[0,1]$.)

\smallskip\noindent\emph{Proof of Theorem~A.} Let $H=H(Z)$, $\langle f,g\rangle=\int_Jf\overline g\,dx$, $\|f\|^2=\langle f,f\rangle$, $\ell=b-a$ and
$D=-i\,d/dx$. The space $H$ is invariant under $D$. Let $K(x,y)=\sum_je_j(x)\overline{e_j(y)}$ be its reproducing kernel, where $(e_j)$ is any orthonormal
basis of $H$, and $k_a=K(\cdot,a)$, $k_b=K(\cdot,b)$. So $f(p)=\langle f,k_p\rangle$ and $\|k_p\|^2=K(p,p)$ for $p\in\{a,b\}$, and $\int_JK(x,x)dx=N$.

\emph{Step 1 (an identity).} We claim that
\begin{equation}\label{eq:id}
\int_J(x-a)|k_a(x)|^2dx+\int_J(b-x)|k_b(x)|^2dx=N .
\end{equation}
Expand $e_j'\in H$ in the basis. This gives
\[
\frac d{dx}K(x,x)=\sum_{j,k}\bigl(\langle e_j',e_k\rangle+\langle e_j,e_k'\rangle\bigr)e_k(x)\overline{e_j(x)}=|k_b(x)|^2-|k_a(x)|^2,
\]
because the bracket is $\int_J(e_j\overline{e_k})'dx=e_j(b)\overline{e_k(b)}-e_j(a)\overline{e_k(a)}$. Integrate by parts in $N=\int_JK(x,x)dx$ with the
primitive $x-\frac{a+b}2$ of $1$ and insert $K(p,p)=\int_J|k_p|^2dx$. The result is \eqref{eq:id}.

\emph{Step 2 (self-adjoint operators).} Let $Q_pf=f(p)k_p$ for $p\in\{a,b\}$. Then $\langle Q_pf,g\rangle=f(p)\overline{g(p)}$, so $Q_p\ge0$ has rank at most
$1$, and integration by parts gives $D-D^*=-i(Q_b-Q_a)$. Hence for $0\le s\le1$ the operator
\[
A_s=\tfrac12(D+D^*)+s(Q_a+Q_b)=D+(s+\tfrac i2)Q_b+(s-\tfrac i2)Q_a
\]
is self-adjoint. By Rellich's theorem \cite[Ch.~II, \S6]{Ka} it has eigenvalues $\lambda_j(s)$ and an orthonormal basis of eigenvectors $v_j(s)$,
$1\le j\le N$, that are real-analytic functions of $s$. Let $m_j=|v_j(a)|^2+|v_j(b)|^2=\langle(Q_a+Q_b)v_j,v_j\rangle$. Then $\lambda_j'(s)=m_j(s)\ge0$, so for
every continuous $F\ge0$ on $\R$
\begin{equation}\label{eq:av}
\int_0^1\sum_jm_j(s)F(\lambda_j(s))\,ds=\sum_j\int_{\lambda_j(0)}^{\lambda_j(1)}F\,d\lambda\le2\int_\R F\,d\lambda .
\end{equation}
Indeed, $A_1-A_0=Q_a+Q_b\ge0$ has rank at most $2$; so by the min--max principle at most two of the intervals $[\lambda_j(0),\lambda_j(1))$ contain a given
$\lambda$.

\emph{Step 3 (eigenfunctions).} Let $A_sv=\lambda v$, $\|v\|=1$ and $m=|v(a)|^2+|v(b)|^2$. The equation says that $v'=i\lambda v-iR$ with
$R=(s+\frac i2)v(b)k_b+(s-\frac i2)v(a)k_a$. So
\begin{equation}\label{eq:pw}
e^{-i\lambda x}v(x)-e^{-i\lambda y}v(y)=-i\int_y^xe^{-i\lambda t}R(t)\,dt\qquad(x,y\in J).
\end{equation}
Divide $J$ into the intervals $S=[a+2^{-k-1}\ell,a+2^{-k}\ell]$ and $S=[b-2^{-k}\ell,b-2^{-k-1}\ell]$, $k\ge1$. Then $|S|\le d\le2|S|$ on $S$. Let $\sigma_S$ be
the left end point of $S$, choose $y_S\in S$ with $|S|K(y_S,y_S)\le\int_SK(x,x)dx$, and put
\[
F_S(\lambda)=\sum_{p\in\{a,b\}}\sup_{x\in S}\Bigl|\int_{\sigma_S}^xe^{-i\lambda t}k_p(t)\,dt\Bigr|^2,\qquad F=\sum_S|S|F_S .
\]
None of these objects depends on $s$. By \eqref{eq:pw} with $y=y_S$ and $|s\pm\frac i2|\le\frac{\sqrt5}2$ we have $|v|\le|v(y_S)|+(5mF_S(\lambda))^{1/2}$ on
$S$. Hence
\begin{equation}\label{eq:sup}
\sup_Jd\,|v|^2\le4\sum_S|S||v(y_S)|^2+20\,m\,F(\lambda).
\end{equation}

\emph{Step 4 (the Carleson--Hunt theorem).} There is an absolute constant $C_H$ such that for every compact interval $S$ with left end point $\sigma$ and
every continuous $f$ on $S$
\begin{equation}\label{eq:CH}
\int_\R\sup_{x\in S}\Bigl|\int_\sigma^xf(t)e^{-i\lambda t}dt\Bigr|^2d\lambda\le C_H\int_S|f|^2dt .
\end{equation}
This is the Carleson--Hunt theorem for $p=2$. (By scaling let $S=[0,1]$. Replace $f$ by the step function with the values $c_k=f(k/M)$ on $[\frac kM,\frac{k+1}M)$.
With $\theta=-\lambda/M$ the supremum is at most $M^{-1}(\max_m|\sum_{k<m}c_ke^{ik\theta}|+\|f\|_\infty)$. After multiplication by
$e^{iM\theta}$ these sums are symmetric partial sums of a trigonometric polynomial, so the maximal theorem \cite{Car66,Hu68}, \cite[Theorem~4.3.14]{Gr} applies. Let $M\to\infty$ and use Fatou's lemma.) On $S$ we have
$|S|\le d(x)\le\min(x-a,b-x)$. So \eqref{eq:CH} and \eqref{eq:id} give
\begin{equation}\label{eq:F}
\int_\R F\,d\lambda\le C_H\sum_S|S|\int_S(|k_a|^2+|k_b|^2)dx\le C_HN .
\end{equation}
$F$ is continuous, since $F_S\le|S|(K(a,a)+K(b,b))$ and the series for $F$ converges uniformly.

\emph{Step 5 (average over $s$).} Take $v=v_j(s)$ in \eqref{eq:sup}, sum over $j$ and integrate over $s$. For every $s$ we have
$\sum_j|v_j(s)(y_S)|^2=K(y_S,y_S)$, and $\sum_S|S|K(y_S,y_S)\le N$. With \eqref{eq:av} and \eqref{eq:F}
\[
\int_0^1\sum_j\sup_Jd\,|v_j(s)|^2ds\le4N+40\int_\R F\,d\lambda\le(4+40C_H)N .
\]
The integrand is continuous in $s$. So for some $s$ the orthonormal basis $f_j=v_j(s)$ satisfies $\frac1N\sum_jM_j^2\le M^2$, where
$M_j=\sup_Jd^{1/2}|f_j|$ and $M^2=4+40C_H$.

\emph{Step 6 (from the average to every function; Olevskii).} Call $j$ bad if $M_j>2M$, and good otherwise. For a bad $j$ let $n_j\ge1$ be the power of $2$ with
$M_j^2/(8M^2)\le n_j<M_j^2/(4M^2)$. Then $\sum_{j\text{ bad}}n_j\le N/4$. So there are at least $3N/4$ good indices, and we can choose disjoint sets $G_j$ of
$n_j-1$ good indices, one for every bad $j$. To the functions $f_i$, $i\in\{j\}\cup G_j$, apply the orthogonal Haar matrix of order $n_j$, with its constant
column at $f_j$. In every row the entry at $f_j$ is $n_j^{-1/2}$, and the other entries have absolute sum less than $\sum_{r\ge1}2^{-r/2}=1+\sqrt2$. So for each of the
new functions $\sup_Jd^{1/2}|\cdot|\le n_j^{-1/2}M_j+(1+\sqrt2)2M\le8M$. The good functions that were not used stay unchanged. The result is an orthonormal basis of $H$
with $|u_j|\le8M\,d^{-1/2}$. $\square$
```

## 7. Files

`code_audit_D/`: `theorem_u_check.py/.txt`, `legendre_large.py/.txt`, `progressions_large.py/.txt`.
