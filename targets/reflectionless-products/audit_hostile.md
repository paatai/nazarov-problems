# Hostile audit — reflectionless-products (P111-Q2 / N060)

Author line: Curated by Paata Ivanisvili. Role: hostile auditor (first audit), 2026-12-08.
Version audited: `constructor_A.md` and `NOTE.md` as of 2026-12-08 15:29 (file timestamps), code in `code_A/`.
Scratch code: `code_hostile/`. The blind reconstruction file was not read.

Verdict scale: VALID / VALID WITH FIXES (minor, fully specified) / INVALID (gap stated precisely).

(work in progress — saved incrementally)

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
