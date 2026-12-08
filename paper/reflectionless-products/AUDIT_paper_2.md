# Paper audit 2 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Started 2026-12-08 17:35 UTC.
Version audited: `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83
(both checked at the start). Scratch code: `paper/reflectionless-products/code_audit2/`.

Status: FINAL (2026-12-08).

## Verdict

**PASS WITH FIXES.** One required fix: a false side remark in §1.2 (Fix 1). I found no error in any statement, proof,
constant or numerical claim. The framing, credits and scope are accurate. The paper does not claim to disprove a
conjecture, and the build, metadata, author line and acknowledgment are as required. Optional suggestions are in §5.

## Required fixes

### Fix 1 (factual error, §1.2, last sentence of the paragraph that defines "reflectionless")
`main.tex` l. 78 (PDF p. 2, §1.2) reads: "...the only reflectionless measure that is nice in the sense of \cite{JN2}
(which requires, among other things, $\mu(B(x,r))\le\Lambda r^s$ for all balls); the three examples above all violate
this bound for small $r$."
The second clause is false for the first example. Since $d>s$, $m_d(B(x,r))=\omega_dr^d\le\omega_dr^s$ for $r\le1$, so the
Lebesgue measure violates the bound only for large $r$ (because $r^{d-s}\to\infty$). The hyperplane examples violate it
for small $r$, because $s>d-1$. Also, "among other things" is inaccurate: [JN2] (TeX `data/src/P104/main.tex` l. 236,
§2 "General notation") defines "$\Lambda$-nice" as exactly this bound, and "nice" as $\Lambda$-nice for some $\Lambda>0$.
Replace the passage from "(which requires" through the end of the sentence by:

(that is, $\mu(B(x,r))\le\Lambda r^s$ for all balls $B(x,r)$ and some $\Lambda>0$); the three examples above all violate
this bound, the Lebesgue measure for large $r$ and the two hyperplane examples for small $r$.

(The sentence before it, "No boundedness of the Riesz transform and no upper density bound is assumed. Indeed, by
\cite[Proposition~3.3]{JN2}, ...", stays as it is; [JN2, Proposition 3.3] is cited correctly.)

No other fix is required.

## 1. Analytic core, re-derived independently

Each item below was re-derived by hand from the statements before reading the paper's proof line by line; the numerics
are my own scripts in `code_audit2/` (the paper's `code/` was not used for them). Numerics are evidence only.

**Theorem A (reduction) and $c_{d,s}$ — correct.** With $z=|u|y$, $\int_{\mathbb R^{d-1}}u(|z|^2+u^2)^{-(s+1)/2}dz
=\operatorname{sign}(u)|u|^{d-1-s}c_{d,s}$ and $d-1-s=-\beta$; $\int_{\mathbb R^n}(1+|y|^2)^{-a}dy=\pi^{n/2}\Gamma(a-\frac n2)/\Gamma(a)$
with $n=d-1$, $a=\frac{s+1}2$, $a-\frac n2=\frac{s-d+2}2=\frac{\beta+1}2$. Numerically (radial quadrature, 30 digits) the
closed form and (2.2) agree for $(d,s)=(2,1.3),(2,1.95),(3,2.5),(4,3.9),(5,4.05)$ to $\le 2\cdot10^{-30}$. Lemma 2.4:
$h(t)=c_{d,s}|t|^{-1-\beta}$ for $|t|\ge1$ and $0<h\le C$ on $|t|<1$, so the growth conditions are equivalent. Lemma 2.5: the
operator norm of $DK(z)=|z|^{-s-1}(I-(s+1)\hat z\hat z^{T})$ is $\max(1,s)=s$ ($s>d-1\ge1$); the four-piece split and the
$\psi$-independence are right. Proposition 2.8: I rechecked the uniform bound $|\Lambda_n|\le L_fC_2|P_1|+2C_3\|f\|_\infty|P|$
(for $|z|<1$ both $x',y'\in P_1$; $(|z|^2+u^2)^{(1-s)/2}\le|z|^{1-s}$), the off-diagonal limit (truncation error
$C_3(n-n_0)^{-\beta}$ for both inner integrals), and the diagonal $u=0$ (absolute convergence since the integrand is
$O(|z|^{1-s})$; $\varepsilon$-truncation, swap, the shell $\{\varepsilon<|x'-y'|<n-n_0\}$ cancels by oddness of $K(\cdot,0)$, remainder
$O((n-n_0)^{-\beta})$ uniformly in $\varepsilon$), which is exactly why $k(0)=0$ is the right convention. Converse direction with
$f=a\otimes G$: correct. Remark 2.9(c) (Haar uniqueness on $\mathbb R^{d-1}$ for $A\mapsto\mu(A\times E)$, then $\pi$–$\lambda$): correct.

**Equilibrium equations for discrete $\nu$ — correct.** Sign check by hand on $\nu=\delta_0+\delta_1$, $g=\mathbf 1_{\{0\}}-\mathbf 1_{\{1\}}$
near the atoms: $B_\nu(g,\psi)=2$ directly, and $-\sum_pw_pg(p)W_\nu(p)=-(1\cdot(-1)+(-1)\cdot1)=2$, consistent with Lemma 3.4.
With $k(0)=0$, the field (1.3) at an atom $p$ contains the renormalization $-w_pk(-p)\mathbf 1_{|p|>1}$ of the atom itself,
which is what makes $W_\nu$ the field up to a $p$-independent constant (the point flagged in NOTE §2.1); the paper's
convention handles it automatically. Corollaries 3.5 and 3.7 and Lemma 3.6 (convergence of the symmetric sums, sign of
$\Phi_P'$, positivity on $(0,P/2)$, the $L^1$ convergence, and (v) by absolute convergence of
$\sum_m\int|k(t-\sigma-mP)-k(t'-\sigma-mP)|d\nu_0$) are correct.

**Theorem C — correct.** $A_1=\Phi_3(1+\delta)$ needs $1+\delta\in(0,3)$ and $A_2=\Phi_3(2+2\delta)$ needs $2+2\delta\in(0,3)$; then
$A_1>0\iff1+\delta<\frac32\iff\delta<\frac12$ and $A_2<0\iff2+2\delta>\frac32\iff\delta>-\frac14$. I recomputed $E(q_0)=0$, $E(q_1)=aA_1+bA_2$,
$E(q_2)=-(aA_1+bA_2)$ from oddness and 3-periodicity. Numerics: the series (direct partial sums with an Euler–Maclaurin
tail) equal $\Phi_3$ in Hurwitz form and satisfy $A_1>0>A_2$ at 48 grid points $\beta\in\{0.05,\dots,0.95\}$,
$\delta\in\{-0.2499,\dots,0.4999\}$; field differences of $\nu_\delta$ computed directly from $\sum_\tau w_\tau[k(p-\tau)-k(q-\tau)]$
(no $\Phi$; tails exact, and independently by Levin summation) vanish to $\le5\cdot10^{-26}$ at the three atom classes for
$(\beta,\delta)=(0.3,0.25),(0.5,-0.1),(0.7,0.4),(0.9,0.45),(0.2,-0.2)$, and are $0.013$–$0.127$ if $a$ is multiplied by $1.3$.
The ratios $a/b=4.5525063675$, $0.47484881146$, $29.910588981$ reproduce Remark 4.1(c). $A_2(-0.26)=+0.01839$ at
$\beta=0.5$ (Remark 4.1(a)). Remark 4.1(b) limits: at $\delta=\frac12$, $A_1=\Phi_3(\frac32)=0$ and $A_2\to-\infty$; at
$\delta=-\frac14$, $A_2=\Phi_3(\frac32)=0$ and the $b$-atoms are $\frac34+\frac32\mathbb Z$. Correct.

**Theorem D — correct.** Recomputed: $\partial E_r/\partial x_\rho(0,0)=\sum_{\sigma\ne r}\Phi_N'(r-\sigma)(\delta_{r\rho}-\delta_{\sigma\rho})$, circulant and
symmetric, eigenvalues $\lambda_j=\sum_{u=1}^{N-1}\Phi_N'(u)(1-\cos\frac{2\pi ju}N)$, $\lambda_0=0$, $\lambda_j<0$ ($u=1$ term), so
$\ker J=\mathbb R\mathbf 1$, $\operatorname{ran}J=\mathbf 1^\perp$, and the block $\partial G/\partial(x_1,\dots,x_{N-1})$ is invertible. Numerics
($N=2,\dots,5$, $\beta=0.3,0.7$): finite-difference $D_xG(0,0)$ from direct field differences equals $\Pi J$ to $\le1.3\cdot10^{-19}$;
$\operatorname{eig}(J)$ equals the formula; the block determinants are nonzero. Newton for $\beta=0.3$, $N=3$, $w=(1,1.1,0.95)$ gives
gaps $1.031067$, $1.007622$, $0.9613117$ with residual $\le6\cdot10^{-30}$ (two tail methods), as quoted in §8.3(b). $N=2$:
the equation reduces to $(w_0+w_1)\Phi_2(1+x_1-x_0)=0$, so $Z=\{x_0=x_1\}$ on all of $U$ (numerically $G=-0.337$, $0.679$ off
the diagonal, $3\cdot10^{-30}$ on it). (i) injectivity, (iii) dimension count ($1+2$ or $1+1$), (iv) and the $N=2$ uniqueness
argument (it needs $x_0\in V_0'$, which the proof arranges) are correct.

**Lemma 4.2 and Proposition 4.3 (positivity of $\sum n^{-\beta}\sin n\theta$; weighted lattices) — correct.** Abel's theorem,
$\Gamma(\beta)n^{-\beta}=\int_0^\infty u^{\beta-1}e^{-nu}du$, $\sum q^n\sin n\theta=q\sin\theta/(1-2q\cos\theta+q^2)$, denominator
$\ge\sin^2\theta$: correct. Numerically $\operatorname{Im}\operatorname{Li}_\beta(e^{i\theta})>0$ on a 59-point grid of $(0,\pi)$ for
$\beta=0.05,0.3,0.7,0.99$, and the integral formula agrees with the polylogarithm at $\theta=1$ (15 digits for $\beta\ge0.7$).
In Proposition 4.3 I rechecked $G(j)=\lim\sum_{m\le nN}(w_{j-m}-w_{j+m})m^{-\beta}$ (sign of $k$), the Fourier step and
$S(2\pi r/N)\ne0$ unless $2r=N$. Numerically: weights $(1,2,1,2)$ reflectionless ($10^{-29}$); $(1,2,1)$, $(1,2,3,2)$,
$(2,1,1,2,1,1)$ not (differences $0.45$–$1.28$).

**Corollary E — correct and precise.** $\Gamma(W)\subset Z\cap O$, the 1-Lipschitz projection onto the open set $W\subset\mathbb R^{N+1}$
gives $\mathcal H^{N+1}(\Gamma(W))>0$, and countably many locally Lipschitz images of open subsets of $\mathbb R^{M_j}$, $M_j\le N$,
are $\mathcal H^{N+1}$-null. The case $N=1$ ($Z=U\subset\mathbb R^2$) is also right.

**Theorem F (finite measures, no moment condition) — correct.** Lemma 5.1(a): the split of $Q_\nu(g)$ gives
$2\cdot(\text{double integral in (2.7)})+2\int_{J^c}k(g\nu)d\nu=2\ell_\nu(g)$. (b): $Q_\nu(g)=c_nQ_\nu(e_n)$ for $g\in\mathrm{Lip}_0$ by
linearity; $|k(t-\tau)(e_n(\tau)-e_n(t))|\le1$, pointwise limit $0$, $\nu\times\nu$ finite; then $g_n=ge_n$. Clamps:
$k(t-\tau)[\varphi_R(\tau)-\varphi_R(t)]=-|t-\tau|^{-\beta}|\varphi_R(\tau)-\varphi_R(t)|\le0$, so $\varphi_R(t)=\varphi_R(\tau)$ $\nu\times\nu$-a.e. off the
diagonal for all $R\in\mathbb N$, which forces $t=\tau$; hence a single atom, and single atoms are $k$-reflectionless. No
moment or energy condition is used. Correct.

**Proposition G — correct; $\Theta=\pi\cot(\pi\beta/2)B(\beta/2,1-\beta)$ confirmed.** (i): $\tau=tu$ on $(0,t)$ and $\tau=t/u$ on $(t,\infty)$
give $t^{1-\beta+\gamma}[B(\gamma+1,1-\beta)-B(\beta-\gamma-1,1-\beta)]$, zero iff $\gamma=\frac\beta2-1$ by strict monotonicity in the first
argument. (ii): I rechecked $W^{(J)}=C'_J$ on $(0,R-1)$, $W^{(J)}_\varepsilon=C'_J-E_\varepsilon$, the scaling exponent $2+2\lambda-\beta=0$, the bounds
for $e$ on $(0,1)$, $[1,2]$, $[2,\infty)$, the antisymmetry argument (the part over $\{x,y>\delta,|x-y|<1\}$ is absolutely convergent
since $2\lambda<-1$), $1-\beta+2\lambda=-1$, $-\partial_aB=B[\psi(a+b)-\psi(a)]$ and $\psi(1-z)-\psi(z)=\pi\cot\pi z$ with $a+b=1-\frac\beta2$.
Numerics (`audit2_theta.py`, singularity-removing substitutions): the log-integral equals the closed form to 18 digits
($\Theta=44.74999216981$, $16.47487349971$, $6.98008051784$ for $\beta=0.3,0.5,0.8$); the field $\int k(1.7-\tau)\tau_+^\gamma d\tau$ is
$\approx0$ at $\gamma=\lambda$ (quadrature-limited) and changes sign between $\lambda\mp0.05$. (iii) and Remark 6.1(a)
($\int_0^\infty|1-u|^{-\beta}u^\lambda du=2B(\frac\beta2,1-\beta)$, so (H1) fails at $0$): correct.

**Proposition H (periodic, field constant Lebesgue-a.e.) — correct.** $\hat F(m)=\hat\Phi_1(m)\hat\nu_0(m)$ by Fubini;
$\hat\Phi_1(m)=\lim\int_{-n}^{n+1}k(y)e^{-2\pi imy}dy=-2i\operatorname{sign}(m)\Gamma(1-\beta)\cos(\frac{\pi\beta}2)(2\pi|m|)^{\beta-1}\ne0$ from
$\int_0^\infty y^{-\beta}\sin\omega y\,dy=\Gamma(1-\beta)\sin(\frac{\pi(1-\beta)}2)\omega^{\beta-1}$; uniqueness of Fourier–Stieltjes coefficients.
Lebesgue-a.e. admissibility by Tonelli. Remark 7.1(a) ($\delta_{\mathbb Z}$) and 7.1(b)
($W_{\nu_{1/P}}(t)=P^\beta W_\nu(Pt)+\text{const}$) are correct.

(numerical confirmation of $\hat\Phi_1$, of Lemma 8.2 and of a direct evaluation of $\ell_\nu(g)$ from (2.7): pending)

## 2. Framing, literature, credit, scope

Checked so far:
- Quote of [JNRT] in §1.1: verbatim against `data/src/P111/main.tex` l. 514 (the TeX `Theorem \ref{thm}` printed as
  Theorem 4.1). Location: §5 "The general scheme: Finding a large Lipschitz oscillation coefficient" begins on p. 14 of
  arXiv v2 (`data/pdf/P111.txt`), and the passage is on p. 16, as the paper says.
- Paraphrase of [JNRT, Theorem 4.1] (p. 14): accurate (finite $\mu$, $\sup D_\mu(B(x,r))<\infty$, testing condition
  (4.2) for mean-zero $f\in\mathrm{Lip}_0$, conclusion $\sum_QD_\mu(Q)^2\mu(Q)\le C\mu(\mathbb R^d)$).
- [JNRT] numbers: §2 p. 6 (measures non-atomic; $\mathrm{Lip}_0$), §3.2 p. 9 (diffuse, exponent $1-s$), (3.1) p. 9
  (pairing), §3.5 p. 13 (restricted growth, extended pairing, reflectionless): all correct, and the paper's
  definitions (1.1), (1.2) and "reflectionless" match them.
- [JN2] numbers (arXiv:1507.08329v1, `data/pdf/P104.txt`): Proposition 3.3 (p. 10) is "If $s\in(d-1,d)$, then the only
  nice reflectionless measure for the $s$-dimensional Riesz transform is the zero measure"; Lemma 10.1 on p. 25
  (removes the mean-zero restriction under uniform diffuseness at infinity and (10.1)); Proposition 10.2 (p. 27): for
  $s\in(0,d)$ the only reflectionless measure with finite energy (10.2) $\iint|x-y|^{1-s}d\mu d\mu<\infty$ is zero,
  proved by Lipschitz test functions; Remark 10.3 (p. 28): harmonic measure (arcsine density) of $[-1,1]$ in
  $\mathbb R^2$, zero principal value of the 1-Riesz transform on the support, not reflectionless. All as cited.
  In [JN2] the reflectionless class (TeX l. 307) is the same as in [JNRT] (diffuse, restricted growth).
- JNRT conjecture nothing: §1.1 says so explicitly ("it does not assert or conjecture that the list is complete.
  Accordingly, nothing in this paper disproves a conjecture of [JNRT]"); the abstract only says JNRT "list" examples
  and call the description open. No sentence of the paper claims to disprove a conjecture.
- Companion papers: [RG] title = `paper/reflectionless-growth/main.tex` l. 57; [SM] title =
  `paper/phi-symmetric-measures/main.tex` l. 45. Both match.

(more pending)

## 3. STATUS.md flagged items

(pending)

## 4. Build, metadata, author line, acknowledgment

(pending)

## 5. Minor remarks (optional)

(pending)
