# Hostile audit — reflectionless-products (P111-Q2 / N060)

Author line: Curated by Paata Ivanisvili. Role: hostile auditor (first audit), 2026-12-08.
Version audited: `constructor_A.md` and `NOTE.md` as of 2026-12-08 15:29 (file timestamps), code in `code_A/`.
Scratch code: `code_hostile/`. The blind reconstruction file was not read. The coordinator's record `AUDIT.md`
summarises the blind reconstruction's verdicts in a few lines. I opened it only after §0–§6 were written, to check the
framing wording quoted in the task, and no verdict below was changed because of it. One item there bears on §4: it
reports that the moment hypothesis of Prop. 4.1 can be dropped. I checked that argument afterwards, and it is correct:
for clamped test functions $h_M=\max(-M,\min(M,t))$ the integrand $k(t-\tau)[h_M(\tau)-h_M(t)]$ is $\le0$, and
$\tilde\ell(h_M)=0$ by Steps 0–2 and an approximation in $\operatorname{Lip}_0$. This is not my finding.

Verdict scale: VALID / VALID WITH FIXES (minor, fully specified) / INVALID (gap stated precisely).

**Summary.** Every proved claim is correct; no item is INVALID. Overall: **VALID WITH FIXES** (framing, attribution,
citation precision, cosmetic; §7). Prop. 6.2 is NUMERICAL ONLY. Framing: accurate if worded as in §10. Novelty: §11.

## 0. Definitions (NOTE §2 against the TeX `data/src/P111/main.tex`)

Checked verbatim:
* l. 197: "By a measure, we shall always mean a non-atomic non-negative locally finite Borel measure." — matches.
* l. 212: $\operatorname{Lip}_0(U)$ = Lipschitz, compactly supported in the interior of $U$ — matches.
* l. 295–299: diffuse in $U$ iff $\chi_U(x)\chi_U(y)|x-y|^{1-s}\in L^1_{\rm loc}(U\times U,\mu\times\mu)$ — matches (exponent
  $1-s$, local integrability only).
* l. 300–305: pairing $\iint k(x,y)H_{f,\psi}\,d\mu\,d\mu$, $H_{f,\psi}=\frac12[f(y)\psi(x)-\psi(y)f(x)]$ — matches. (The
  integral is over all of $\mathbb R^d\times\mathbb R^d$; the diagonal is $\mu\times\mu$-null because measures are
  non-atomic. The 1D analogue in NOTE §2.1 correctly excludes the diagonal, which is charged when $\nu$ has atoms.)
* l. 420: restricted growth $\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty$; extended pairing with $\psi\equiv1$ near
  $\operatorname{supp}f$ — matches.
* l. 424–427: reflectionless in $U$ — matches.
* l. 514: the question, quoted verbatim in NOTE §1 — matches. JNRT give examples ("include"), no proof, call a full
  description "an interesting open problem". No completeness conjecture is made in the TeX (I also grepped
  `conjecture` in the TeX: the only conjectures mentioned concern the Mateu–Prat–Verdera extension, l. 159).

Verdict on the definitions in NOTE §2 / §2.1: **VALID** (faithful).

## 1. The reduction (constructor_A §1)

### Lemma 1.0 — VALID
(i) $\mu(\{x\})=0$, local finiteness, and diffuseness via $(|z|^2+u^2)^{(1-s)/2}\le|z|^{1-s}$ ($1-s<0$) and
$\iint_{B'_R\times B'_R}|x'-y'|^{1-s}<\infty$ ($s-1<d-1$). The bound holds on the charged diagonal $t=\tau$ too, so atoms of $\nu$
are harmless. (ii) $h(t)=c_{d,s}|t|^{-1-\beta}$ for $|t|\ge1$ (exponent $d-1-(s+1)=-(1+\beta)$ checked); for $|t|<1$ the bounds
$c_1\le h\le C_1$ are correct (the domain $\{|x'|^2\ge1-t^2\}$ contains $\{|x'|\ge1\}$; on it $|x'|^2+t^2\ge\max(1,|x'|^2)$).

### Lemma 1.1 / Lemma 1.1′ — VALID
Checked the four-piece split: on $U\times U$, $H=\frac12[f(y)-f(x)]$; $H=0$ on $U^c\times U^c$; on the mixed pieces $|x-y|\ge\eta$
where $H\ne0$, and the swap $(x,y)\to(y,x)$ with $K$ odd gives $\int_{U^c}\psi\,\mathcal R(f\mu)d\mu$. The far-field bound
uses $|\nabla K(z)|\le(s+2)|z|^{-s-1}$ (the true operator norm is $s|z|^{-s-1}$; the stated bound is valid). Independence of
$\psi$: for any admissible $\psi$ pick a bounded open $U$ inside the neighbourhood where $\psi\equiv1$, and the same proof
applies. Two different $U_1\subset U_2$ give the same right-hand side (the difference is
$\int_{U_2\setminus U_1}\mathcal R(f\mu)\,d\mu-\int_{U_2\setminus U_1}\mathcal R(f\mu)\,d\mu=0$, checked). In 1D the diagonal
is excluded on $J\times J$ and never met on $J\times J^c$ and $J^c\times J$. Correct.

### Proposition 1.2 — VALID
Line-by-line:
* $F\in\operatorname{Lip}_0$, $\int F\,d\nu=\int f\,d\mu=0$ (Fubini, $f$ bounded with compact support). $\operatorname{dist}(\operatorname{supp}f,U_n^c)\ge1$ for $n\ge n_0+2$. Correct.
* Tail: $T_n\to\int_{\mathbb R^{d-1}\times J^c}\mathcal R(f\mu)d\mu$ by dominated convergence (majorant $|\mathcal R(f\mu)|\chi_{U^c_{n_0+2}}\in L^1(\mu)$).
  Then Fubini for $\int\mathcal R(f\mu)(x',t)dx'$ with the majorant $C'_{d,s}|t-\tau|^{-\beta}\le C'_{d,s}$, and Fubini in $(x',t)$.
  Correct.
* Uniform bound $|\Phi_n|\le C_f$: the integrand vanishes off $\{x'\in P\}\cup\{y'\in P\}$. With $L$ the Euclidean Lipschitz
  constant, $|f(y)-f(x)|\le L(|z|^2+u^2)^{1/2}$, so the near part is even $\le L|z|^{1-s}$ (the stated $\sqrt2L|z|^{1-s}$ is
  valid). The far part is $\le2\|f\|_\infty|P|C_3$. Correct, uniformly in $n,t,\tau$.
* Off-diagonal limit: $K(\cdot,u)\in L^1(\mathbb R^{d-1})$ for $u\ne0$ exactly because $s>d-1$. The truncation error
  $C_3(n-n_0)^{-\beta}$ is correct for both inner integrals (the second after $z=x'-y'$).
* Diagonal ($t=\tau$, charged when $\nu$ has atoms): $\Phi_n(t,t)$ is absolutely convergent, $\varepsilon$-truncation by
  dominated convergence, swap, the shell $\{\varepsilon<|x'-y'|<n-n_0\}\subset B'_n$ cancels by oddness, and the remainder is
  $O((n-n_0)^{-\beta})$ uniformly in $\varepsilon$. Correct. This is the step where a careless argument could go wrong. It is
  right: horizontal self-interaction of a plane vanishes in the limit and the vertical component is identically $0$.
* Dominated convergence on $J\times J$, then Lemma 1.1′. Correct.
* Constant: $c_{d,s}=\int_{\mathbb R^{d-1}}(1+|y|^2)^{-(s+1)/2}dy=\pi^{(d-1)/2}\Gamma(\frac{\beta+1}2)/\Gamma(\frac{s+1}2)$. Checked
  symbolically ($a-\frac n2=\frac{s+1}2-\frac{d-1}2=\frac{\beta+1}2$) and numerically (§8, `code_hostile/check_misc.py`).

### Theorem R — VALID
(⇐) Proposition 1.2. (⇒) $f=a\otimes G$ with $\int a=1$ gives $F=G$ and $\int f\,d\mu=0$; $c_{d,s}>0$. Restricted growth of
$\mu$ is equivalent to 1D restricted growth of $\nu$ (Lemma 1.0(ii)): $\int(1+|t|)^{-1-\beta}d\nu<\infty$ — correct. If $\nu$
fails it, $\mu$ is not reflectionless by definition, consistent with the statement. Reflectionlessness is invariant
under rigid motions ($K(Ox)=OK(x)$), which is used implicitly when passing from $\mathbb R^{d-1}\times\mathbb R$ to a general
hyperplane $L$. Remark (2) (translation invariance gives a product, by uniqueness of Haar measure and π–λ) is correct.

## 2. One-dimensional toolbox (constructor_A §2)

### Lemma 2.0 — VALID
Absolute convergence of $W_\nu$ is checked: near $t$ by admissibility; for $|\tau|\ge2|t|+2$ the mean value bound
$\beta|t|(|\tau|/2)^{-1-\beta}$. The bookkeeping of the atom term is correct: $-\int_{J\setminus\{t\}}k(-\tau)\chi_{|\tau|>1}d\nu-\nu(\{t\})k(-t)\chi_{|t|>1}=-C_J$.
The formula for $\Delta(p,q)$ is correct (equivalently: $\Delta(p,q)=\sum_r w_r[k(p-r)-k(q-r)]$ with the convention
$k(0):=0$, which is how I implemented it independently).

### Lemma 2.1 — VALID
Dominated convergence ($\varepsilon\to0$) on $J\times J$; for fixed $\varepsilon$ both halves are absolutely convergent and the
swap is legitimate. The $J^c$ part uses Fubini with $|k(t-\tau)-k(-\tau)|\le C_R|\tau|^{-1-\beta}$ ($|t|\le R-1$, $|\tau|\ge R$)
and $\int g\,d\nu=0$; the sign $-\int_{J^c}\int g(t)k(t-\tau)=\int_{J^c}k(g\nu)$ is checked.

### Lemma 2.2 (pointwise criterion, hypothesis (H1)) — VALID
(H1) gives $\nu$-a.e. admissibility (Tonelli). The majorant
$|g(t)|(\int_{J\setminus\{t\}}|k(t-\tau)|d\nu(\tau)+C)$ is $\nu$-integrable exactly by (H1), which is what dominated
convergence needs. The converse ($(W_\nu-c)\nu$ is a signed Radon measure annihilating $\operatorname{Lip}_0$, hence $0$) is
correct. Note that (H1) is genuinely needed: Proposition 5.1 is a counterexample without it (checked in §5 below).

### Corollary 2.3 — VALID
(H1) is a finite sum on bounded sets. Every atom is admissible, and positivity of the weights converts "$\nu$-a.e." into
"at every atom".

### Lemma 2.4 — VALID
Regrouping is legitimate by absolute convergence. The symmetric difference $[p-R,p+R]\triangle[q-R,q+R]$ consists of two
intervals of length $|p-q|$ at distance $\ge R-|p-q|$ from $q$, which gives the error bound $2(|p-q|+1)M_1(R-|p-q|)^{-\beta}$.

### Lemma 2.5 — VALID (not used by the main results)
(a) $\Phi_n$ is continuous, vanishes on the diagonal, and has fixed compact support. Vague convergence of
$\nu_n\times\nu_n$ handles a charged diagonal because $\Phi$ vanishes there. (b) Equicontinuity in $t$ gives local
uniform convergence; the uniform tail is controlled by the hypothesis. Restricted growth of the limit follows by lower
semicontinuity.

## 3. Examples (constructor_A §3)

### Proposition 3.1 — VALID
(a) $\int_{t-R}^{t+R}k$ leaves only $\int_{R-|t|}^{R+|t|}u^{-\beta}du\to0$; Lemma 2.2 applies since (H1) holds for $m_1$.
(b) void. (c′) symmetry gives $S_R(q)\equiv0$; bounded local mass gives restricted growth, so Lemma 2.4 applies. (c) the atom
$p+mh$ sees $w_{m\mp n}$ at distance $nh$, equal because $w$ is 2-periodic; zero weights are allowed (the support is then a
sublattice).

### Corollary 3.2 (two-weight lattices) — VALID
The argument that $\mu_{a,b}\notin$ (L_cat) for $a\ne b$, $a,b>0$ is correct: the support forces the form
$c\sum_j\mathcal H^{d-1}|_{L+jhv}$, which has equal weights. Framing caveat (not an error): $\mu_{a,b}$ is reflectionless
for a symmetry reason, since it is symmetric about each point of its support ("symmetric measure" in Mattila's sense). It
is the sum of two nested listed lattices. Reflectionlessness is *not* additive in $\mu$ (the pairing is quadratic in
$\mu$, e.g. $\delta_0+\delta_1$ is not reflectionless), so the example is genuinely outside JNRT's list, but it is the
mildest possible extension. The substantive new examples are Theorems 3.3–3.4.

### Theorem 3.3 (explicit non-equally-spaced 3-periodic family) — VALID
* Signs: every term of $A_1$ is $>0$ iff $1+\delta<2-\delta$ ($\delta<\frac12$, and $1+\delta>0$); every term of $A_2$ is
  $<0$ iff $2+2\delta>1-2\delta$ ($\delta>-\frac14$, and $1-2\delta>0$). Correct; the range is sharp for the termwise
  argument (numerically $A_2>0$ at $\delta=-0.26,\beta=0.5$).
* Reduction to one equation: symmetric about $0$ and every $3m$ gives $S_R(3m)\equiv0$. Symmetric about $\frac32$ ($t\mapsto3-t$
  maps the $a$-class to itself and swaps the two $b$-classes) gives $S_R(3-q)=-S_R(q)$. Periodicity gives
  $S_R(q+3)=S_R(q)$. Since $S_R(0)\equiv0$, $\lim_RS_R(q)=\Delta(q,0)$ exists for every atom (Lemma 2.4), and the equations
  reduce to $\lim_RS_R(1+\delta)=0$. Correct.
* Pairing seen from $q=1+\delta$: the $a$-atoms are at distances $3n+1+\delta$ on the left and $3n+2-\delta$ on the right; the
  $b$-atoms $3m-1-\delta$ are at $3n+2+2\delta$ on the left and $3n+1-2\delta$ on the right (with $m\le0$ on the left
  because $2+2\delta<3$). The class $3m+1+\delta$ cancels. The window leaves at most one unpaired term per class, of size
  $O(R^{-\beta})$, because the offsets differ by less than one period. So $\lim S_R(1+\delta)=aA_1+bA_2=0$. Correct.
* Numerics (independent; `code_hostile/check_thm33.py`): (i) $A_1,A_2$ by direct partial sums with a midpoint-rule tail
  agree with the Hurwitz-zeta values to $5\cdot10^{-11}$. $A_1>0>A_2$ holds at 35 sampled $(\beta,\delta)$,
  $\beta\in\{0.05,\dots,0.95\}$, $\delta\in\{-0.249,\dots,0.499\}$. (ii) All three field differences $\Delta(1+\delta,0)$,
  $\Delta(2-\delta,0)$, $\Delta(3,0)$ were computed by the absolutely convergent formula of Lemma 2.0 (no windows, no zeta;
  $|n|\le2\cdot10^4$ periods plus an $O(M^{-3-\beta})$ tail). They are $\le6\cdot10^{-12}$ for five $(\beta,\delta)$ pairs,
  including $(0.9,0.45)$ and $(0.2,-0.2)$, and the Hurwitz periodic-kernel field agrees ($\le10^{-12}$). (iii) Control:
  $1.3\times$ the ratio gives $\Delta\approx0.013$–$0.13$. The ratios $a/b$ reproduce the constructor's to 10 digits.

### Theorem 3.4 (N-periodic families, dimension N+1) — VALID
* Reduction to $G_j=\Delta(p_j,p_0)$, $1\le j\le N-1$: $S_R(p_i+N)=S_R(p_i)$, so $\Delta(p_i+N,p_i)=0$. Correct.
* Real analyticity: on $|\operatorname{Re}x_l|<\frac14$, $|\operatorname{Im}x_l|<\epsilon$ we have $|\operatorname{Re}(p_j-p_i)|>\frac12$ for $i\ne j$. The sign
  branch of $k$ is therefore fixed, each term is holomorphic, and the tail is $O(|i|^{-1-\beta})$ uniformly. $G$ is affine in
  $y$. Correct.
* Derivative: recomputed term by term. $\partial_{x_l}G_j=T_{jl}-T_{0l}$ with
  $T_{jl}=\sum_{i\ne j}k'(j-i)(\delta_{jl}-\delta_{[i]l})$; the two atom terms of $\Delta$ are exactly the missing $i=0$ and $i=j$
  terms. $T$ is a symmetric circulant with eigenvalues $-A(\theta_m)$; $A(\theta_m)>0$ for $m\ne0$ (the $n=1$ term), so
  $\ker T=\mathbb R\mathbf 1$ and $\operatorname{ran}T=\mathbf 1^\perp$. The surjectivity construction ($\zeta_0=c$, $\zeta_j=\eta_j+c$) is
  correct. Real-analytic implicit function theorem: dimension $2N-(N-1)=N+1$. $N=1$: trivially $2$.
* Lattice-type subspace: with weights $>\frac12$ the support is $\{p_i\}$ in increasing order ($p_{i+1}-p_i>\frac12$). An
  arithmetic progression forces equal cyclic gaps, hence $x$ constant. The Fourier computation
  $\lim S_R(j)=-2i\sum_m\hat w(m)e^{ij\theta_m}S(\theta_m)$ is correct, and the series converges because
  $\sum_{n=1}^N(w_{j-n}-w_{j+n})=0$. Lemma 3.5 then forces $w\in\operatorname{span}(1,(-1)^j)$, so the dimension is $\le3$
  ($2$ for $N$ odd), and this subspace lies in $Z$ (Prop. 3.1(c)). For $N\ge3$, $N+1\ge4>3$. For $N=2$ the coincidence near
  $0$ follows from invariance of domain (both are 3-manifolds, one contained in the other). Correct.
* Injectivity of $(x,y)\mapsto\nu_{x,y}$ (needed to call it a family of *distinct* measures): $p_0$ is the unique atom in
  $(-\frac14,\frac14)$, and the labelling follows. Not stated by the constructor, but true. Fix F3 (wording) below.
* Numerics (independent; `code_hostile/check_thm34.py`). (i) The finite-difference Jacobian $D_xG(0,0)$ agrees with
  $T_{j\cdot}-T_{0\cdot}$ to $\le7\cdot10^{-8}$ ($N=2..5$, $\beta=0.3,0.7$); it has $N-1$ nonzero singular values, and the
  eigenvalues of $T$ equal $-A(\theta_m)$ to 6 digits. (ii) Newton with generic $y$ gives non-equally-spaced
  reflectionless configurations for $N=3,4,5$, $|G|\le3\cdot10^{-14}$, with the Hurwitz-kernel field constant to
  $10^{-11}$. Example: $\beta=0.3$, $N=3$, $w=(1,1.1,0.95)$, gaps $(1.0311,1.0076,0.9613)$. This configuration is not
  symmetric, so it is not in the Theorem 3.3 curve, which confirms that the $N=3$ manifold is genuinely 4-dimensional and
  not only that curve plus trivial motions. (iii) $N=2$: $G_1\equiv0$ on $\{x_0=x_1\}$ for every $y$, and the transversal
  derivative is $\ne0$.

### Lemma 3.5 — VALID
Abel summation, Fubini for $\varepsilon>0$, and the formula $\operatorname{Im}\frac{qe^{i\theta}}{1-qe^{i\theta}}=\frac{q\sin\theta}{1-2q\cos\theta+q^2}$
are correct. Dominating function: the sharp one is $u^{\beta-1}e^{-u}/\sin\theta$; the stated $u^{\beta-1}e^{-u}/\sin^2\theta$ is also
valid (cosmetic). Numerically $S(\theta)=\operatorname{Im}\operatorname{Li}_\beta(e^{i\theta})>0$ on a 200-point grid of $(0,\pi)$ for
$\beta\in\{0.05,0.3,0.5,0.8,0.99\}$, and the integral formula agrees with the polylog to 30 digits (after $u=v^{1/\beta}$ for small $\beta$).

### Corollary 3.6 — VALID WITH FIXES (wording, F3)
"No finite list of families" is true in the intended sense. The reflectionless product measures contain injectively and
real-analytically parametrised families of every finite dimension $N+1$. So they are not a finite union of images of
finite-dimensional parameter spaces under smooth (or locally Lipschitz) maps, by a Hausdorff-dimension count in a
metric for the vague topology on the locally finite atomic configurations. With merely *continuous* parametrisations,
"dimension" is not invariant (space-filling maps). Fix: state "contains real-analytic families of every finite
dimension (so no finite list of finitely-parametrised smooth families exhausts it)".

### Auditor's observation: Theorem 3.4 holds globally, by convexity (suggested strengthening; not an error)
Write $a=1-\beta\in(0,1)$ and $g(r)=-|r|^a$. Then $k=-(1-\beta)^{-1}g'$, and the 1D problem is force balance for a weighted
periodic **negative-Riesz gas** ("Riesz $s=-a\in(-1,0)$", the regime studied in the 1D Riesz-gas literature, §9).
Periodise: $g_N(x)=g(x)+\sum_{m\ge1}[g(x+mN)+g(x-mN)-2g(mN)]$. It is even, continuous on $\mathbb R$, and
$g_N''(x)=\sum_ng''(x+nN)=a(1-a)\sum_n|x+nN|^{a-2}>0$ on $(0,N)$, with $g_N'(0+)=-\infty$. For $N$-periodic weights $w_i>0$ and
positions in the chamber $\mathcal C=\{p_0<\dots<p_{N-1}<p_0+N\}$ put $E(p)=\sum_{0\le j<i\le N-1}w_iw_jg_N(p_i-p_j)$. Then:
1. $g_N'=-(1-\beta)\Phi^{[N]}$ with $\Phi^{[N]}(x)=\sum_nk(x+nN)$ (symmetric summation)
   $=N^{-\beta}[\zeta(\beta,\frac xN)-\zeta(\beta,1-\frac xN)]$ on $(0,N)$. Hence $\partial_{p_i}E=-(1-\beta)w_iF(p_i)$, where
   $F(p_i)=\sum_{j\ne i}w_j\Phi^{[N]}(p_i-p_j)=\lim_RS_R(p_i)$ is the symmetric periodic field; the self-images contribute
   $\sum_{n\ne0}k(nN)=0$. Since $\sum_iw_iF(p_i)=0$ ($\Phi^{[N]}$ odd), "$F(p_i)$ independent of $i$" is equivalent to "$F\equiv0$". So
   reflectionless $\iff\nabla E=0$ (Corollary 2.3 and Lemma 2.4).
2. $E$ is strictly convex on $\mathcal C$ modulo translations: the Hessian is $\sum_{i>j}w_iw_jg_N''(p_i-p_j)(e_i-e_j)(e_i-e_j)^{T}$, a
   weighted Laplacian of the complete graph with kernel $\mathbb R\mathbf 1$.
3. $E$ extends continuously to $\overline{\mathcal C}$ (since $g(0)=0$), and $g_N'(0+)=-\infty$ makes every boundary
   point non-minimal. So the minimum is interior.

Hence **for every $N$ and every positive $N$-periodic weight sequence there is, up to translation, exactly one
reflectionless $N$-periodic configuration**. It depends real-analytically on $w$ (the Hessian is nondegenerate on
$\{p_0=0\}$). The set $Z$ of Theorem 3.4 is therefore globally a graph over the weights, of dimension $N+1$, and not
only near $(0,0)$. Theorem 3.3 is the case $w=(a,b,b)$: uniqueness forces the symmetric configuration, and $a/b$ sweeps
$(0,\infty)$ as $\delta$ runs over $(-\frac14,\frac12)$. (At $\delta=-\frac14$ the $b$-atoms form the lattice $\frac34+\frac32\mathbb Z$, so
$A_2=0$; as $\delta\to\frac12$, $A_1\to0^+$ and $A_2\to-\infty$.) The reflection $t\mapsto-t$ maps a $(a,b,b)$ configuration to
another one, and uniqueness gives the symmetry that the constructor imposes. Numerical check
(`code_hostile/check_global_convexity.py`): weights $(1,10,0.1)$, $(1,5,0.2,2)$ and $(3,0.05,1,7,0.5,1)$ at $\beta=0.3,0.8$.
Newton from 4 random chambers converges to the same configuration (spread $\le7\cdot10^{-13}$), the residual is
$\le3.2\cdot10^{-12}$, the Hurwitz-kernel field is $\le2.5\cdot10^{-10}$ at every atom (so the common value is $0$, as item 1
predicts), and the gaps range from $0.20$ to $1.86$, i.e. far from the lattice. The equal-weight case of this convexity
argument is classical (§9): Ventevogel 1978, and Sandier–Serfaty 2015, Prop. 2.3.
Recommendation: replace or supplement the local proof of Theorem 3.4 by this global statement. It is shorter,
global, and makes the "no finite list" statement concrete: the $N$-periodic reflectionless configurations are in
bijection with (positive $N$-periodic weights)×(translations).

## 4. Rigidity for finite measures (constructor_A §4)

### Proposition 4.1 — VALID (novelty: essentially known, see §9)
* Step 0: $|k(t-\tau)[h(\tau)-h(t)]|\le\max(\operatorname{Lip}h,2\|h\|_\infty)$, and $\nu$ is finite. The split
  of $\mathbb R^2$ reproduces Lemma 1.1′, and the mixed pieces add up to $\int_{J^c}k(g\nu)d\nu$. Correct.
* Step 1: a linear functional vanishing on $\{\int g\,d\nu=0\}$ is a multiple of $h\mapsto\int h\,d\nu$. Correct.
* Step 2: the integrand of $\tilde\ell(\varphi_R)$ is bounded by $2$ and tends to $0$ pointwise; dominated convergence
  ($\nu\times\nu$ finite) gives $\gamma\nu(\mathbb R)=0$. Correct. (Cosmetic: it is even uniformly $\le R^{-\beta}$, since
  $|\varphi_R(\tau)-\varphi_R(t)|\le\min(|t-\tau|/R,1)$.)
* Step 3: $\operatorname{Lip}(t\varphi_R)\le3$. Majorant $3(|t|^{1-\beta}+|\tau|^{1-\beta})$, integrable exactly by the hypothesis
  $\int|t|^{1-\beta}d\nu<\infty$ and finiteness ($|a+b|^{1-\beta}\le|a|^{1-\beta}+|b|^{1-\beta}$). Pointwise limit
  $k(t-\tau)(\tau-t)=-|t-\tau|^{1-\beta}$. Dominated convergence gives $\iint_{t\ne\tau}|t-\tau|^{1-\beta}d\nu\,d\nu=0$, so $\nu\times\nu$
  is carried by the diagonal and $\nu(\mathbb R)^2=\sum_p\nu(\{p\})^2$ gives a single atom. Correct (if $\nu$ has no atoms
  the same line gives $\nu=0$).
* The hypothesis is natural: for finite $\nu\ne0$, $\int|t|^{1-\beta}d\nu<\infty\iff\iint|t-\tau|^{1-\beta}d\nu\,d\nu<\infty$
  (finite "energy" in the sense of JN II (10.x)).
* Corollary 4.2 — VALID (a slab gives compact support in $t$, hence finiteness and the moment).
* **Attribution fix (F4).** This is the virial argument of Jaye–Nazarov II, Prop. 10.2 (P104 TeX l. 1125–1150: "Let
  $s\in(0,d)$. The only reflectionless measure $\mu$ for the $s$-Riesz transform satisfying (finite energy) is the zero
  measure"; proof with $\varphi(x)=x_j$ after Lemma 10.1, which removes the mean-zero restriction). Specialised to $d=1$,
  $s=\beta$, the 1D $s$-Riesz kernel is exactly $k$. Prop. 4.1 is that result for $d=1$ with atoms allowed (self-interaction
  excluded), conclusion "single atom" instead of "zero". Step 2 replaces JN II Lemma 10.1 by a simpler argument valid for
  finite $\nu$. The $\mathbb R^d$ statement (Cor. 4.2) is *not* a direct corollary of JN II Prop. 10.2, because
  $m_{d-1}\otimes\nu$ is infinite with infinite energy; it needs Theorem R. The constructor must cite JN II Prop. 10.2. NOTE K6
  already lists it, but `constructor_A.md` §4 calls it a "virial identity in the sense of `targets/reflectionless-growth/`"
  without citing JN II.

## 5. Warning example (constructor_A §5)

### Proposition 5.1 — VALID (novelty: phenomenon known, see §9)
* (a) $V(t)=t^{1-\beta+\lambda}[B(\lambda+1,1-\beta)-B(\beta-\lambda-1,1-\beta)]$. The substitutions $\tau=tu$ on $(0,t)$ and $\tau=t/u$ on
  $(t,\infty)$ are checked; the second needs $\lambda<\beta-1$. Strict monotonicity of $a\mapsto B(a,1-\beta)$ gives uniqueness.
  Numerically $V(1.7)=10^{-4}$–$10^{-10}$ (quadrature-limited) at $\lambda=\frac\beta2-1$, and of opposite signs, size
  $O(1)$, at $\lambda\pm0.05$, for $\beta=0.3,0.5,0.8$.
* (b) Checked: $W^{(J)}=V-\int_{J^c}k(-\tau)d\nu=C'_J$ on $(0,R)$ (absolutely convergent since $\lambda<\beta-1$), and
  $W^{(J)}_\varepsilon=C'_J-E_\varepsilon$ on $\operatorname{supp}g\cap(0,\infty)$; scaling exponent $2+2\lambda-\beta=0$; the bounds on $e(x)$ on $(0,1)$,
  $[1,2]$ and $[2,\infty)$; integrability of $e(x)x^\lambda$ (near $0$, $\lambda>-1$; at $\infty$, $x^{2\lambda-1}$ with $2\lambda-1=\beta-3$).
  Closed form: the antisymmetric part over $\{x,y>\delta\}$ is absolutely convergent and vanishes; $1-\beta+2\lambda=-1$;
  $-\partial_aB=B[\psi(a+b)-\psi(a)]$; $\psi(1-z)-\psi(z)=\pi\cot\pi z$. Correct.
* **Independent brute-force check from the definition** (`code_hostile/check_misc.py`). I evaluated $\ell_\nu(g)$ for
  $g=\mathrm{tent}_0-c\,\mathrm{tent}_3$ ($\int g\,d\nu=0$, $g(0)=1$) directly from Lemma 1.1′ with $J=(-2,5)$, by nested adaptive
  quadrature with the algebraic weight $t^\lambda$, without Lemma 2.1 or the scaling argument. Results:
  $\ell_\nu(g)=16.474873$ against $\Theta=16.474873$ ($\beta=0.5$), and $6.980081$ against $6.980081$ ($\beta=0.8$). The closed form
  for $\Theta$ also agrees with the log-integral to 12 digits after removing the endpoint singularity
  ($\beta=0.1$: $400.112823504851$; $\beta=0.3$: $44.749992169813$).
* (c) In $\mathbb R^d$: $(s-d-1)/2=\lambda$; Tonelli and Fubini give a field $\equiv0$ for $x_d>0$; the pairing follows from Prop.
  1.2. Correct.

## 6. Structure beyond the examples (constructor_A §6)

### Lemma 6.1 (gap monotonicity) — VALID
Differentiation under the integral is justified by the majorant $C_j\min(\eta^{-\beta-j},(|\tau|/2)^{-\beta-j})$, which is
$\nu$-integrable for $j\ge1$ by restricted growth. A strictly decreasing function on an open interval has one-sided limits
with $W(a+)>W(b-)$. The comment after the lemma (a gap with two "regular" endpoints is excluded *if* the field is
continuous there) is correctly hedged.

### Proposition 6.2 (mixed slab + hyperplane examples) — NUMERICAL ONLY (not audited as a theorem)
The existence of exact solutions is not proved, and the tag [numerical] is correct. The "proved implication" (if $F\equiv0$
on the slabs then the measure is reflectionless) is VALID: (H1) holds (bounded density, atoms at positive distance), $F$
vanishes at the atoms by the symmetry about $\frac12$ (self-term excluded), and Lemma 2.2 applies. Nothing in the overall
verdict depends on Prop. 6.2. Consistency check: at the atom $W(\frac12-)=-\infty$, and at the slab face $W(l+)=c$ if
the field is continuous there, as Lemma 6.1 requires.

**(P) is in the literature (upgrade, F7).** The constructor's statement (P) ("for $j\ge0$,
$\int_{-1}^1k(x-v)(1-v^2)^{\beta/2}v^{2j}dv$ is an odd polynomial of degree $2j+1$ on $(-1,1)$"; flagged "[literature] still to
be checked") follows from Dyda 2012. In Theorem 1 and the paragraph after it (p. 537), Dyda states that for $d=1$ and any
polynomial $P$ of degree $n$, $(-\Delta)^{\alpha/2}(P(x)(1-x^2)_+^{\alpha/2})$ is a polynomial of degree $n$ on $(-1,1)$. Proof of (P): the
integration by parts in Lemma 6.4 applies verbatim to $\rho_j=(1-v^2)_+^{\beta/2}v^{2j}$ ($\rho_j$ is continuous with
$\rho_j'\in L^1$). It gives $F_j'=\beta\int(\rho_j(y)-\rho_j(v))|y-v|^{-1-\beta}dv=(\beta/C_{1,\beta/2})(-\Delta)^{\beta/2}\rho_j$, an even
polynomial on $(-1,1)$, and $F_j$ is odd. The degree is exact: $v^{2j}=(1-(1-v^2))^j$, and the top term $(-1)^j(1-v^2)^{j+\beta/2}$
maps to a terminating ${}_2F_1$ of exact degree $j$ in $y^2$. The prefactor $B(-\frac\beta2,j+1+\frac\beta2)$ is finite and nonzero.
Numerically (`code_hostile/check_P.py`, 30 digits): for $\beta=0.3,0.7$ and $j=0,\dots,3$, $F_j$ coincides with an odd polynomial of
degree $2j+1$ to $\le1.2\cdot10^{-30}$ at off-node points, with nonzero leading coefficient ($j=0$ reproduces $C_{0.3}=2.075986$).
The small-$l$ programme for Prop. 6.2 therefore needs only the perturbation (Neumann-series) estimate.

### Lemma 6.4 (Getoor's formula) — VALID WITH FIXES (citation precision, F5)
* Proof: $F(x)-F(0)=\int_0^xG$ is fine. Fubini holds since $\int_0^x|k|*|\rho'|<\infty$ for $|x|<1$; note that $|k|*|\rho'|=\infty$ at
  $y=\pm1$, which is harmless. Integration by parts against $\rho(v)-\rho(y)$: boundary terms $O(\varepsilon^{1-\beta})$ and $\to0$ at
  $\pm\infty$; $\partial_vk(y-v)=\beta|y-v|^{-1-\beta}$. Correct.
* Constants: $C_{1,\sigma}=4^\sigma\Gamma(\frac12+\sigma)/(\sqrt\pi|\Gamma(-\sigma)|)$ and
  $(-\Delta)^\sigma(1-y^2)_+^\sigma=4^\sigma\Gamma(1+\sigma)\Gamma(\frac12+\sigma)/\sqrt\pi$ (the $n=1$ case of
  $2^{2\sigma}\Gamma(1+\sigma)\Gamma(\frac n2+\sigma)/\Gamma(\frac n2)$) are correct. The ratio
  $\Gamma(1+\sigma)|\Gamma(-\sigma)|=\Gamma(1+\sigma)\Gamma(1-\sigma)/\sigma=\pi/\sin\pi\sigma$ is correct.
* Numerics (`code_hostile/check_lemma64_precise.py`, singularity-removing substitution): $\max|F(x)-C_\beta x|\le3\cdot10^{-30}$
  for $\beta\in\{0.2,0.5,0.8,0.95\}$ and $10^{-24}$ for $\beta=0.99$, at five points of $(-1,1)$. The Getoor constant
  $\int(\rho(y)-\rho(v))|y-v|^{-1-\beta}dv=\pi/\sin(\pi\beta/2)$ holds at $y=0.3,-0.7$ to $3\cdot10^{-17}$ ($\beta=0.5$), $10^{-9}$ ($\beta=0.8$)
  and $1.4\cdot10^{-6}$ ($\beta=0.2$), and to $10^{-4}$–$10^{-3}$ for $\beta\ge0.95$. These errors are quadrature-limited, because
  the second-difference integrand is singular at $v=\pm1$; the direct check of $F$ is the sharp one.
* Citation check (text of the paper consulted through its DOI landing page; pages from an open bibliographic index).
  R. K. Getoor, *First passage times for symmetric stable processes in space*, Trans. Amer. Math. Soc. 101 (1961),
  no. 1, 75–90, DOI 10.1090/S0002-9947-1961-0137148-5. Formula (A), $E_x\tau(r)=K(\alpha,N)(r^2-|x|^2)^{\alpha/2}$ for $0<\alpha<2$
  with $K(\alpha,N)=\Gamma(\frac N2)/(2^\alpha\Gamma(1+\frac\alpha2)\Gamma(\frac{N+\alpha}2))$, is proved in §5 as (5.5) (Thm. 5.2 with Cor. 5.1 and
  Thm. 3.1). Getoor credits $N=1$, $\alpha=1$ to Kac–Pollard and $N=1$, $0<\alpha<1$ to Elliott. Getoor's process has transition
  density with Fourier transform $e^{-t|\xi|^\alpha}$, so its generator is $-(-\Delta)^{\alpha/2}$ with symbol $|\xi|^\alpha$. Then
  $1/K(2\sigma,1)=4^\sigma\Gamma(1+\sigma)\Gamma(\frac12+\sigma)/\sqrt\pi$, exactly the constructor's constant. Dyda 2012 (below) uses the same
  $C_{1,\sigma}$ ($A_{1,-2\sigma}$ in his notation) and attributes the computation of $(-\Delta)^{\alpha/2}(1-|x|^2)_+^{\alpha/2}$ to Getoor.
  The citation is **correct**. Fix F5 (precision only): (i) give the full reference with "(5.5), §5"; (ii) Getoor
  states an expected exit time. Add B. Dyda, *Fractional calculus for power functions and eigenvalues of the fractional
  Laplacian*, Fract. Calc. Appl. Anal. 15 (2012), no. 4, 536–555, DOI 10.2478/s13540-012-0038-8, Theorem 1, eq. (1.5)
  with $d=1$, $p=\sigma$, as the source of the pointwise identity in the singular-integral normalisation.

### Proposition 6.3 — VALID WITH FIXES (one remark, F6)
* $\Phi_N\to\Phi$ uniformly on $(0,1)$ at rate $N^{-\beta}$: pairing $\pm n$ leaves the tail $\sum_{n>N}O(n^{-1-\beta})$. Here $\Phi_N$ is
  the constructor's partial sum $\sum_{|n|\le N}k(x+n)$, not the $N$-periodic kernel $\Phi^{[N]}$ of §3. $\Phi\in L^1(\mathbb T)$.
  Fubini at admissible non-atoms. $F=\Phi*\nu_0$ is Lebesgue-a.e. constant, so $\hat\Phi(m)\hat\nu_0(m)=0$. Correct.
* $\hat\Phi(m)=-2i\operatorname{sign}(m)\Gamma(1-\beta)\cos(\pi\beta/2)(2\pi|m|)^{\beta-1}$ is checked numerically to 10 digits ($\beta=0.3,0.7$,
  $m=1,2,5$). The improper integral converges as $A,B\to\infty$ independently, so the limit along $[-N,N+1]$ is legitimate.
* (H1) is redundant in the main statement (only Lebesgue-a.e. admissibility is used). Harmless.
* F6: the sentence "Proposition 6.2 shows that 'a.e. with respect to $m_1$' cannot be replaced by '$\nu$-a.e.' here" relies
  on a numerical object. The lattice $\delta_{\mathbb Z}$ already shows it rigorously: it is 1-periodic, satisfies (H1), is
  reflectionless (Prop. 3.1(c)), and is not $c\,m_1$. Replace the reference.

## 7. Fixes (all minor and fully specified; none affects a proof)

* **F1 (framing wording).** The NOTE status line says 'the "conjectural list" is FALSE'. NOTE table row E2 says "hence
  (L_cat) is false", and `constructor_A.md` says "(L_cat) is false" (Summary l. 24, §6.4 l. 509). Replace all of these by:
  "the list inferred in the catalogue, (L_cat), is incomplete. JNRT give examples and call the full description open;
  they do not conjecture completeness." NOTE §1 already states this correctly, and the status line should match it.
* **F2 (context for Corollary 3.2).** Say that $\mu_{a,b}$ is a symmetric measure in Mattila's sense and cite Mattila,
  *Geometry of Sets and Measures in Euclidean Spaces* (1995), §20.5, p. 283. That section lists the planar analogue
  $\sum_m(a\mathcal H^1|_{L+2mv}+b\mathcal H^1|_{L+(2m+1)v})$ among the "obvious examples" of symmetric measures. The two-weight
  lattices are folklore in substance; the new content of §3 is Theorems 3.3–3.4.
* **F3 ("no finite list", Corollary 3.6 and Theorem 3.4).** Use the precise wording given in §3. Add that the statement
  holds modulo the obvious symmetries: scalar multiples, rigid motions and dilations. Modulo translations and scalar
  multiples, the $N$-periodic families still have $N-1$ essential parameters (the weight ratios), and $N$ is arbitrary.
  State the injectivity of the parametrisation.
* **F4 (attribution for Prop. 4.1).** Cite JN II, Prop. 10.2 with Lemma 10.1 (P104 TeX l. 1061–1150) as the source of the
  virial argument. State that Prop. 4.1 is the case $d=1$, $s=\beta$, with atoms allowed. The reference to
  `targets/reflectionless-growth/` is not a substitute.
* **F5 (precision of the Lemma 6.4 citation).** Give the full Getoor reference with "(5.5), §5", and add Dyda 2012,
  Thm. 1, (1.5), for the pointwise identity (§6).
* **F6 (remark after Prop. 6.3).** Replace "Proposition 6.2 shows ..." by the rigorous example $\delta_{\mathbb Z}$.
* **F7 (statement (P), upgrade).** Replace "[literature] still to be checked" by the citation of Dyda 2012 (Thm. 1 and
  the remark on p. 537) and the short derivation in §6. (P) is then proved.
* **F8 (attribution for Prop. 5.1, and the two-sided density).**
  (i) Cite the remark after JN II Prop. 10.2 (P104 TeX l. 1150). There, the arcsine density
  $\frac1\pi(1-x_1^2)^{-1/2}$ on a segment in $\mathbb R^2$ has vanishing principal-value 1-Riesz transform on its support
  (citing Melnikov–Poltoratski–Volberg) but is not reflectionless. This is the same phenomenon at $s=1$, $d=2$.
  (ii) Part (a) is consistent with the classical fact that $t_+^{\beta/2-1}$ is $\beta$-harmonic on $(0,\infty)$, i.e.
  $(-\Delta)^{\beta/2}t_+^{\beta/2-1}=0$ there; it is the singular endpoint solution of the half-line. It is also the blow-up at an
  endpoint of the interval density in (iii). With $k=(1-\beta)^{-1}\frac{d}{dt}|t|^{1-\beta}$ this is the Riesz order $\alpha=2-\beta$ and the
  density $t_+^{-\alpha/2}$. The constructor's "Meaning" paragraph says as much without a reference.
  (iii) The sentence in §6.2, "the singular density $(1-u^2)^{\beta/2-1}$ is expected to have zero free field on $(-1,1)$ …
  it is not proved here", can be upgraded. This density is M. Riesz's equilibrium density of an interval for the kernel
  $|t|^{\alpha-1}$, $\alpha=2-\beta$, so its potential $U(x)=\int|x-v|^{1-\beta}(1-v^2)^{\beta/2-1}dv$ is constant on $(-1,1)$. For fixed
  $x$, $U(x)-U(0)$ is real-analytic in the exponent, so the identity holds for every $\beta\in(0,1)$ by analytic
  continuation from any range where it is classical. Fubini gives $U'=(1-\beta)F$, hence $F\equiv0$. Consistently,
  $(1-x^2)_+^{\beta/2-1}$ is $\beta$-harmonic in $(-1,1)$: Dyda 2012, Thm. 1 with $p=\frac\beta2-1$, where the prefactor
  $B(-\frac\beta2,\frac\beta2)=0$. Numerically
  (`code_hostile/check_interval_equilibrium.py`), $U$ is constant to $10^{-25}$ at five points for $\beta=0.3,0.6,0.9$, and the
  field vanishes to $10^{-17}$ ($\beta=0.3$) and $7\cdot10^{-10}$ ($\beta=0.6$); the field check is quadrature-limited at $\beta=0.9$. At $\beta=1$
  this density is the arcsine law of (i).
* **F9 (cosmetic).** In Lemma 3.5 the dominating function $u^{\beta-1}e^{-u}/\sin\theta$ suffices. In Lemma 1.1 the sharp
  bound is $|\nabla K(z)|=s|z|^{-s-1}$ (for $s>1$). In Prop. 4.1 Step 2 the integrand is uniformly $\le R^{-\beta}$. In Prop. 6.3, (H1)
  is not needed in the main statement.
* **F10 (optional strengthening).** Replace or supplement the local Theorem 3.4 by the global convexity statement in §3:
  one reflectionless configuration, up to translation, for every positive $N$-periodic weight sequence.

## 8. Numerics index (independent code in `code_hostile/`, written without running `code_A/`)

| script | checks | result |
|---|---|---|
| `periodic_tools.py` | kernel; absolutely convergent field differences (Lemma 2.0 formula plus tails); Hurwitz periodic kernel | self-test against brute force: $4\cdot10^{-7}$ at $M=50$ |
| `check_thm33.py` | $A_1$, $A_2$ (direct sums against zeta values), signs on a grid; all $\Delta$ by two methods; wrong-ratio control | $5\cdot10^{-11}$; $\Delta\le6\cdot10^{-12}$; control $0.013$–$0.13$ |
| `check_thm34.py` | Jacobian against the circulant; non-lattice Newton solutions ($N=3,4,5$); $N=2$; Lemma 3.5 | $7\cdot10^{-8}$; $3\cdot10^{-14}$; 30 digits |
| `check_global_convexity.py` | uniqueness for weights far from equal ($N=3,4,6$) | spread $\le7\cdot10^{-13}$, residual $\le3.2\cdot10^{-12}$ |
| `check_misc.py` | $c_{d,s}$; $\hat\Phi(m)$; Prop. 5.1 $V$ and $\Theta$; $\ell_\nu(g)$ by brute force from Lemma 1.1′ | 12 digits; 10 digits; $16.474873$ and $6.980081$ (= $\Theta$) |
| `check_lemma64_precise.py` | Lemma 6.4; Getoor constant; $\Theta$ log-integral | $3\cdot10^{-30}$ ($10^{-24}$ at $\beta=0.99$); $3\cdot10^{-17}$ at $\beta=0.5$; 12 digits |
| `check_P.py` | statement (P), $j\le3$ | $1.2\cdot10^{-30}$, nonzero leading coefficients |
| `check_interval_equilibrium.py` | $(1-v^2)^{\beta/2-1}$: constant potential, zero field | $10^{-25}$; $10^{-17}$ |

## 9. Literature and searches (2026-12-08)

Sources in the repository:
* JNRT TeX (`data/src/P111/main.tex`): l. 514 has the question and the examples ("include", "remains an interesting open
  problem"). A grep for "conjectur" finds only the Mateu–Prat–Verdera context (l. 159), so there is no completeness
  conjecture. The definitions are at l. 197, 212, 295–305 and 420–427 (§0).
* JN II TeX (`data/src/P104/main.tex`): Lemma 10.1 and Prop. 10.2 (the virial argument, finite energy implies zero) at
  l. 1061–1150, and the arcsine remark at l. 1150 (F4, F8).

Web and bibliographic searches (web search, an open bibliographic index with citation links, arXiv pages):
1. *Works citing JNRT* (citation index: 14 citing works). These are the memoir on measures with
   $L^2$-bounded Riesz transform and the Painlevé problem (Mem. AMS 1634, 2026; arXiv:2106.00680); JN I (J. Anal. Math.
   2018); square-function and maximum-principle papers; Dąbrowski–Tolsa (arXiv:2106.00303; the full text has no
   occurrence of "reflectionless" and cites JNRT for technique only); papers on parabolic and Heisenberg singular
   integrals and on non-homogeneous Calderón–Zygmund operators; and others. Judged by title and abstract, and by full
   text for Dąbrowski–Tolsa, none gives reflectionless examples in JNRT's diffuse class.
2. *JN I* (arXiv:1309.6661): Question 1.2, and Prop. 1.3 ("no non-trivial reflectionless measures if $s\in(d-1,d)$").
   Their reflectionless notion requires $L^2(\mu)$-boundedness and niceness, which hyperplane measures violate
   ($\mu(B(x,r))\sim r^{d-1}\gg r^s$). So there is no conflict with JNRT's examples or with the new ones.
3. *ENV* (Eiderman–Nazarov–Volberg, J. Anal. Math. 122 (2014) 1–23) and *Prat–Tolsa* (Ann. Acad. Sci. Fenn. Math. 40
   (2015) 957–968): non-existence results for measures with $s$-density bounds or $L^2$-bounded Riesz transform. Not
   applicable here, for the same reason.
4. *Reguera–Tolsa* (Trans. AMS 368 (2016); arXiv:1402.3104): $L^2$ estimates on Cantor sets for $s\in(d-1,d)$. The full
   text has no occurrence of "reflectionless".
5. *Tolsa, ICM 2026 survey* (arXiv:2607.16457, Question 4.10) and *Chen–Liu–Liu* (arXiv:2609.32179): both concern integer
   $n$ and flatness under growth assumptions. Neither discusses the non-integer diffuse class.
6. *Symmetric measures*: Mattila, Adv. Math. 115 (1995) 1–34, and the 1995 book, §20.5. In $\mathbb R^2$ the continuous
   symmetric measures are exactly $c\,m_2$, $c\mathcal H^1|_L$ and the two-weight line lattices. Consequence for $d=2$: the
   Theorem 3.3–3.4 measures with unequal gaps are **not** symmetric measures, so their reflectionlessness is not a
   symmetry effect.
7. *Reflectionless measures for the Cauchy/Hilbert transform* (Nazarov–Volberg–Yuditskii, arXiv:0711.0948;
   Poltoratski–Simon–Zinchenko, arXiv:0811.0791; Melnikov–Poltoratski–Volberg): a different notion (boundary values on
   a compact set), with no periodic hyperplane-type examples.
8. *1D Riesz gases and crystallization*: Ventevogel (Physica A 92 (1978)); Sandier–Serfaty 2015 ([SS15a] in Serfaty's
   lectures), Prop. 2.3; Serfaty, *Lectures on Coulomb and Riesz gases* (AMS Colloq. Publ. 70); Leblé 2015. These prove
   by convexity that the equally spaced configuration minimises the energy of identical particles.
   Bétermin–Knüpfer–Nolte (J. Stat. Phys. 181 (2020); arXiv:1804.05743) treat two alternating species, proving
   optimality of the equidistant configuration for inverse-power-law and related interactions. Also checked:
   De Luca–Goldman–Ponsiglione (arXiv:2505.21768) on dynamics towards equally spaced ground states; Pei
   (arXiv:2609.28503), periodic 1D Riesz gases with potential $-|x|^a$, $0<a<1$, i.e. exactly $a=1-\beta$; and
   arXiv:2309.08951 (numerics for $s\in(-1,0)$). None states the weighted $N$-periodic result of §3: a unique balanced
   configuration for arbitrary positive weights, which here is equivalent to reflectionlessness. It is, however, the
   same convexity argument.

## 10. Framing verdict — ACCURATE, with wording conditions

"Much richer than JNRT's examples (no finite list even among product measures)" is **accurate**, under four conditions:
1. Do not present it as refuting a JNRT conjecture. JNRT list examples and call the description open (TeX l. 514).
   The refuted completeness statement (L_cat) is the catalogue's inference (F1).
2. State "no finite list" precisely (F3). Modulo scalar multiples, rigid motions and dilations, the product class
   still contains real-analytic families of every finite dimension. Globally (auditor's observation, proof sketch in
   §3), for each $N$ the $N$-periodic examples are in bijection with (positive $N$-periodic weight sequences)×(translations).
3. Name the class. These are diffuse measures with restricted growth in JNRT's sense: the class in which JNRT
   themselves list hyperplane examples, and which is not "nice". There is no tension with the non-existence theorems
   (JN I Prop. 1.3, ENV, Prat–Tolsa), which assume $s$-growth or $L^2$-boundedness.
4. Be clear about where the richness lies. Two-weight lattices are symmetric-measure folklore (F2). The richness comes
   from Theorems 3.3–3.4: unequal gaps, not symmetric measures. The full description is still open, even for product
   measures ((M1′)–(M3) open; mixed slab examples numerical only), and non-product measures are untouched.

## 11. Novelty verdict — NEW BUT ELEMENTARY (main examples); several items KNOWN

* **New, as far as the searches in §9 show:** reflectionless measures for $R^s$, $s\in(d-1,d)$, made of parallel
  hyperplanes with **unequal gaps** (Theorem 3.3), and the $(N+1)$-parameter $N$-periodic families (Theorem 3.4; globally,
  one configuration per positive periodic weight sequence). Also new, but routine: the explicit 1D reduction (Theorem R,
  including the constant $c_{d,s}$ and the treatment of atoms of $\nu$), and Prop. 6.3. None of these appears in JNRT, JN I/II, ENV,
  Prat–Tolsa, Reguera–Tolsa, the 14 citing works, Tolsa's 2026 survey or the symmetric-measure literature.
* **Depth:** modest. Once Theorem R is in place, the 1D equations are force balance for a weighted periodic Riesz gas
  with exponent $s\in(-1,0)$ (potential $-|r|^{1-\beta}$). The classical convexity argument (Ventevogel; Sandier–Serfaty)
  then gives existence and uniqueness for all positive weights (§3). The contribution is the observation that
  reflectionless product measures are exactly these equilibria, not a hard new estimate.
* **Known or folklore, needing attribution:** two-weight lattices (Mattila's symmetric measures, F2); Prop. 4.1 (the JN II
  Prop. 10.2 virial method, F4); the Prop. 5.1 phenomenon (JN II remark, arcsine case) and its density (classical Riesz
  equilibrium, F8); Lemma 6.4 (Getoor 1961, Dyda 2012, F5); statement (P) (Dyda 2012, F7); the interval density in §6.2
  (M. Riesz, F8).

## 12. Overall verdict — VALID WITH FIXES

| item | verdict | fixes |
|---|---|---|
| Definitions (NOTE §2) | VALID | — |
| Lemma 1.0; Lemmas 1.1/1.1′; Prop. 1.2; Theorem R ($c_{d,s}$, interchanges, growth $\iff\int(1+|t|)^{-1-\beta}d\nu<\infty$) | VALID | F9 (cosmetic) |
| Lemmas 2.0, 2.1, 2.2 (with (H1)); Cor. 2.3; Lemmas 2.4, 2.5 | VALID | — |
| Prop. 3.1 | VALID | — |
| Cor. 3.2 | VALID | F2 (context) |
| Theorem 3.3 (signs of $A_1,A_2$, reduction, pairing; numerics) | VALID | — |
| Theorem 3.4 (circulant derivative, lattice subspace) and Lemma 3.5 | VALID | F3, F9, F10 (optional) |
| Cor. 3.6 | VALID WITH FIXES | F3 |
| Prop. 4.1 (Steps 0–3, dominated convergence); Cor. 4.2 | VALID | F4 (attribution), F9 |
| Prop. 5.1 ($\Theta=\pi\cot(\pi\beta/2)B(\beta/2,1-\beta)$; checked by brute force) | VALID | F8 (attribution) |
| Lemma 6.1 | VALID | — |
| Prop. 6.2 | NUMERICAL ONLY (the implication is VALID; (P) is now proved) | F7 |
| Lemma 6.4 (Getoor citation correct) | VALID WITH FIXES | F5 |
| Prop. 6.3 | VALID WITH FIXES | F6, F9 |

No step needs a new argument. The fixes concern wording (F1, F3), attribution or citation (F2, F4, F5, F7, F8), one
remark (F6) and cosmetic points (F9). F10 is an optional strengthening.
