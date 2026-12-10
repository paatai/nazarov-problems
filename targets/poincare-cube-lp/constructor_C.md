# Constructor C (third pass) — poincare-cube-lp (N205): the cube problem uniformly in the dimension

Version 2 (2026-12-10, written incrementally; final save 15:38 UTC). Tags: **[proved]** = complete proof written here (unaudited),
**[conditional on X]**, **[numerical]** (evidence only), **[failed]**. Code: `code_C/`. Numerics are never used in a proof.

## Notation and the one external input
$\Omega_n=\{-1,1\}^n$ with uniform measure, $D_jf=\frac{f-f\circ S_j}2$, $|\nabla f|^2=\sum_jD_jf^2$, $\mathrm{Var}_p(f)=\mathbb E|f|^p-|\mathbb Ef|^p$,
$\Phi_p(f)=\mathbb E|\nabla f|^p-\mathrm{Var}_p(f)$, $\delta=2-p$. Fourier: $f=\sum_S\hat f(S)x^S$; every $f$ is a multilinear polynomial;
$\deg f=\max\{|S|:\hat f(S)\ne0\}$; $\mathrm{Var}f=\sum_{S\ne\emptyset}\hat f(S)^2$; $\mathrm{Inf}_i(f)=\mathbb E(D_if)^2=\sum_{S\ni i}\hat f(S)^2$.
Multilinear derivative: $\partial_if=\sum_{S\ni i}\hat f(S)x^{S\setminus\{i\}}$ (does not depend on $x_i$); then $D_if=x_i\,\partial_if$, so
$$|\nabla f|(x)=\|\nabla^{\rm ml}f(x)\|_{\ell^2},\qquad \nabla^{\rm ml}f:=(\partial_1f,\dots,\partial_nf).\tag{0.1}$$
Gaussian side: $\tilde f(g)=\sum_S\hat f(S)g^S$ on $(\mathbb R^n,\gamma_n)$; its Euclidean gradient is $\nabla\tilde f=\nabla^{\rm ml}f$ evaluated at $g$.
$\Phi^G_p(\varphi)=\int|\nabla\varphi|^pd\gamma_n-\int|\varphi|^pd\gamma_n+|\int\varphi\,d\gamma_n|^p$.

**Input (verified, `AUDIT.md` second pass; paper v2, Corollary H).** There are $p_0<2$ and $c>0$ such that for all $n$, all
$\varphi\in W^{1,p}(\gamma_n)$ and all $p\in[p_0,2)$: $\Phi^G_p(\varphi)\ge c\,\delta\int|\nabla\varphi|^pd\gamma_n$. (The paper gives $c=0.011$; $p_0$
is not explicit.) Without loss of generality $p_0\ge\frac32$. Polynomials belong to $W^{1,p}(\gamma_n)$.

## 0. Summary
- **C1 [proved] (δ-uniform invariance principle).** Let $f$ on $\Omega_n$ have degree $\le d$, $\mathrm{Var}f=1$ and
  $\max_i\mathrm{Inf}_i(f)\le\tau$. Then for every $p\in[\frac32,2)$, every $n$ and every value of $\mathbb Ef$,
  $$|\Phi_p(f)-\Phi^G_p(\tilde f)|\le7.54\,\delta\,\varepsilon^{1/2},\qquad\varepsilon=0.6\cdot3^{3(d-1)/2}d^{5/2}\tau^{1/2},\ \text{assuming }\varepsilon\le1.$$
  The point is the factor $\delta$: at $p=2$ the two sides coincide exactly (second moments of $f$ and of $\nabla^{\rm ml}f$ agree),
  and the error stays proportional to $\delta$, uniformly in $p$, so it can be absorbed by the Gaussian gain $c\delta$. Tools: the
  representation $\|v\|^p=c_p\int_0^\infty(1-e^{-s^2\|v\|^2/2})s^{-1-p}ds$ with $c_p\le2.26\,\delta$, a Lindeberg replacement for
  Hilbert-space-valued multilinear polynomials (applied to the gradient vector), and the Bonami $L^4$ bound. No anticoncentration
  (Carbery–Wright) is needed.
- **Theorem C2 [proved, using the verified Corollary H] (low-degree, low-influence functions, uniformly in $n$).** For $d\ge1$ put
  $\tau_d=c^4/(2\cdot10^4\cdot3^{5(d-1)}d^5)$. For every $n$, every $f:\Omega_n\to\mathbb R$ of degree $\le d$ with
  $\max_i\mathrm{Inf}_i(f)\le\tau_d\,\mathrm{Var}f$, and every $p\in[p_0,2)$:
  $$\Phi_p(f)\ \ge\ \tfrac c2\,3^{-(d-1)/2}\,\delta\,(\mathrm{Var}f)^{p/2}\ >0\qquad(f\text{ non-constant}).$$
  So the cube inequality with constant $1$ (with a gain of order $\delta$) holds for low-degree low-influence functions in every
  dimension, on the same $p$-range $[p_0,2)$ as in Gauss space. This is case (i) of the dichotomy for bounded degree.
- **Corollary 2.3 [proved, using Corollary H and the paper's Theorem B = K2b].** For every $d$ there is $p_0(d)<2$ such that the
  inequality $\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$ holds for all $n$, all $p\in[p_0(d),2)$ and all $f$ of degree $\le d$ invariant under a
  transitive group of coordinate permutations (in particular all symmetric $f$ of degree $\le d$). ($p_0(d)$ is not explicit.)
- **C3 [proved] (partial invariance).** The same bound holds when only the coordinates outside a set $J$ are replaced by Gaussians
  (mixed space $\Omega_J\times\mathbb R^{J^c}$), with $\tau$ the largest influence outside $J$ (§3).
- **C4 [proved] (Ehrhard for separable mixed functions).** For $f(x,y)=g(x)+a(y)$ on $\Omega_k\times(\mathbb R^m,\gamma_m)$, replacing $a$ by
  its one-dimensional monotone rearrangement does not increase $\mathbb E|\nabla f|^p$ and preserves $\mathrm{Var}_p f$; so on separable
  mixed functions the problem reduces to $\Omega_k\times\mathbb R$ (§4).
- **C5 [proved] ($\ell^p$-gradient inequality, constant 1).** $\mathrm{Var}_p(f)\le\sum_j\mathbb E|D_jf|^p$ for all $n$, all $f$, $1\le p\le2$
  (martingale + two-point inequality). Hence $\Phi_p(f)\ge-\mathbb E\big[\|\nabla f\|_{\ell^p}^p-\|\nabla f\|_{\ell^2}^p\big]$: the whole
  difficulty is the gap between the $\ell^p$ and $\ell^2$ norms of the gradient vector, which vanishes for dictators and is large for
  spread (Gaussian-like) gradients — exactly where C2 applies (§5).
- **[failed] / obstructions (proved by examples, §6):** $\mathrm{Var}_p$ is not subadditive for signed functions ($f=x_1+x_2$), so the
  two-point inequality does not tensorize; smoothing by $P_t$ cannot remove the degree bound ($f=x_1x_2$); the heat-flow route
  $\mathcal E(|g|^{p-2}g,g)\le\mathbb E|\nabla g|^p$ fails for point masses; ordering a martingale to combine C5 with C2 fails for
  $x_n+\epsilon h$.
- **Smallest missing lemma (§7): the one-dimensional mixed inequality (7.1)** — $\int[(1+a'^2)^{p/2}-\frac12(|1+a|^p+|1-a|^p)]d\gamma_1+|\int a\,d\gamma_1|^p\ge0$
  for all $a$ and $p$ near $2$, i.e. the target for "dictator + independent Gaussian function". It is **necessary** [proved, CLT], holds for
  affine $a$ at every $p\in[1,2]$ [proved], contains one-dimensional Theorem G as its large-scale limit, and is open. It is not sufficient:
  the dichotomy also needs (L1) the general mixed lemma on $\Omega_k\times\mathbb R^m$ (non-separable), (L2) spike control replacing the degree
  bound, (L3) a near-dictator version of C3 whose error scales like the perturbation squared.
- **[numerical] (§8).** For (7.1) at $p=1.6,1.9,1.99$ and scales $0.1,1,10$: minimal ratio $>1$, minimiser numerically affine, margin
  $\approx\frac p2r^2\delta$ at small scale and $\approx0.36\delta$ at large scale. Constants of §1 checked numerically. C1 checked on
  $\alpha+e_2/\binom n2^{1/2}$: $(\Phi_p-\Phi^G_p)/\delta$ is flat in $p\to2$ and $O(1/n)$.
- **Not reached:** the target K5 (all $f$, all $n$). No counterexample found or expected.

## 1. Three lemmas [proved]

**Lemma 1.1 (Gaussian-kernel representation of $|t|^p$).** For $0<p<2$ and $t\ge0$,
$$t^p=c_p\int_0^\infty\big(1-e^{-s^2t^2/2}\big)s^{-1-p}\,ds,\qquad c_p=\frac{p\,2^{p/2}}{\Gamma(1-p/2)},\qquad c_p\le2.26\,\delta\ \text{ for }1\le p<2 .$$
Consequently, for random vectors $V,W$ in $\mathbb R^N$ with $\mathbb E\|V\|^p,\mathbb E\|W\|^p<\infty$ and $\Psi_s(v):=e^{-s^2\|v\|^2/2}$,
$$\mathbb E\|V\|^p-\mathbb E\|W\|^p=c_p\int_0^\infty\big(\mathbb E\Psi_s(W)-\mathbb E\Psi_s(V)\big)s^{-1-p}\,ds .\tag{1.1}$$
*Proof.* For $t>0$ substitute $u=st$, then $v=u^2/2$ (so $u^{-1-p}du=(2v)^{-1-p/2}dv$):
$\int_0^\infty(1-e^{-s^2t^2/2})s^{-1-p}ds=t^p\,2^{-1-p/2}\int_0^\infty(1-e^{-v})v^{-1-\beta}dv$ with $\beta=p/2\in(0,1)$. Integrating by parts
(the boundary terms vanish: $(1-e^{-v})v^{-\beta}\le v^{1-\beta}\to0$ at $0$, and $\to0$ at $\infty$),
$\int_0^\infty(1-e^{-v})v^{-1-\beta}dv=\beta^{-1}\int_0^\infty e^{-v}v^{-\beta}dv=\Gamma(1-\beta)/\beta$. Hence the integral equals
$t^p2^{-p/2}\Gamma(1-p/2)/p=t^p/c_p$. For $t=0$ both sides vanish. Bound: $\Gamma(\delta/2)=\frac2\delta\Gamma(1+\frac\delta2)\ge\frac2\delta\cdot0.8856$
(the minimum of $\Gamma$ on $(0,\infty)$ is $0.88560\ldots$), and $p\,2^{p/2}\le4$, so $c_p\le4\delta/1.7712\le2.26\,\delta$. For (1.1) apply the
representation to $\|V\|$, take expectations (Tonelli; the integrand $1-\Psi_s\ge0$), do the same for $W$, and subtract the two finite
quantities. $\square$
[numerical check: `code_C/rep_check.py` (the Gamma identity to 20 digits), `code_C/constants_check.py` ($\max c_p/\delta=1.9997$ on $[1.5,2)$).]

**Lemma 1.2 (Bonami's $L^4$ bound, mixed and vector-valued).** Let $Y_1,\dots,Y_m$ be independent, each a uniform random sign or a
standard Gaussian. Let $Q=\sum_{T}\hat Q(T)Y^T$ be a multilinear polynomial of degree $\le k$ with coefficients $\hat Q(T)\in\mathbb R^N$. Then
$\mathbb E\|Q(Y)\|^2=\sum_T\|\hat Q(T)\|^2$ and $\mathbb E\|Q(Y)\|^4\le9^k(\mathbb E\|Q(Y)\|^2)^2$.
*Proof.* The monomials $Y^T$ are orthonormal (independence, mean $0$, variance $1$), which gives the first claim. *Scalar case*, by
induction on $m$ ($m=0$: $Q$ constant). Write $Q=Q_0+Y_mQ_1$ with $Q_0,Q_1$ multilinear in $Y_1,\dots,Y_{m-1}$, $\deg Q_0\le k$, $\deg Q_1\le k-1$
($Q_1=0$ if $k=0$). Since $\mathbb EY_m=\mathbb EY_m^3=0$, $\mathbb EY_m^2=1$, $\mathbb EY_m^4\le3$, and by Cauchy–Schwarz and the induction hypothesis,
$\mathbb EQ^4\le\mathbb EQ_0^4+6\|Q_0\|_4^2\|Q_1\|_4^2+3\,\mathbb EQ_1^4\le9^k\|Q_0\|_2^4+6\cdot3^k3^{k-1}\|Q_0\|_2^2\|Q_1\|_2^2+3\cdot9^{k-1}\|Q_1\|_2^4
\le9^k(\|Q_0\|_2^2+\|Q_1\|_2^2)^2=9^k\|Q\|_2^4$. *Vector case.* With $Q=(Q_j)_j$:
$\mathbb E\|Q\|^4=\sum_{j,l}\mathbb E[Q_j^2Q_l^2]\le\big(\sum_j\|Q_j\|_4^2\big)^2\le\big(3^k\sum_j\|Q_j\|_2^2\big)^2=9^k(\mathbb E\|Q\|^2)^2$. $\square$
(This is the standard Bonami lemma, cf. O'Donnell, *Analysis of Boolean Functions*, Cambridge 2014, Ch. 9; written out because the
mixed sign/Gaussian and vector-valued form is used.)

**Lemma 1.3 (Lindeberg replacement for vector-valued multilinear polynomials).** Let $F$ be a multilinear polynomial in $n$ variables,
of degree $\le k$ ($k\ge1$), with coefficients in $\mathbb R^N$; let $X$ be uniform on $\Omega_n$ and $G\sim\gamma_n$. For every $s>0$,
$$\big|\mathbb E\Psi_s(F(X))-\mathbb E\Psi_s(F(G))\big|\le0.6\,s^3\,3^{3(k-1)/2}\sum_{i=1}^n\big(\mathbb E\|\partial_iF\|^2\big)^{3/2},$$
where $\partial_iF$ is the multilinear derivative (degree $\le k-1$) and $\mathbb E\|\partial_iF\|^2=\sum_T\|\widehat{\partial_iF}(T)\|^2$.
*Proof.* Take $X,G$ independent and put $Z^{(i)}=(G_1,\dots,G_i,X_{i+1},\dots,X_n)$, so $Z^{(0)}=X$, $Z^{(n)}=G$. $Z^{(i-1)}$ and $Z^{(i)}$ differ
only in the $i$-th coordinate ($X_i$ versus $G_i$); the common coordinates $W_i$ are independent of $(X_i,G_i)$. Write $F(z)=A_i(z)+z_iB_i(z)$
with $A_i,B_i$ not depending on $z_i$, $B_i=\partial_iF$, and let $h(y)=\Psi_s(A+yB)$, $A=A_i(W_i)$, $B=B_i(W_i)$. If $B\ne0$, put $e=B/\|B\|$,
$\alpha=\langle A,e\rangle$, $A_\perp=A-\alpha e$; then $h(y)=e^{-s^2\|A_\perp\|^2/2}\phi_0\big(s(\alpha+y\|B\|)\big)$ with $\phi_0(r)=e^{-r^2/2}$,
$\phi_0'''(r)=(3r-r^3)e^{-r^2/2}$, so $|h'''|\le C_3s^3\|B\|^3$, $C_3:=\max_r|3r-r^3|e^{-r^2/2}=1.38012\ldots$ (attained at $r^2=3-\sqrt6$; the
critical points solve $r^4-6r^2+3=0$); if $B=0$, $h$ is constant. Taylor's formula $h(y)=h(0)+yh'(0)+\frac{y^2}2h''(0)+R$,
$|R|\le\frac{|y|^3}6C_3s^3\|B\|^3$, where $h(0),h'(0),h''(0)$ are functions of $W_i$ bounded by polynomials in $W_i$ (integrable). As
$\mathbb EX_i=\mathbb EG_i=0$, $\mathbb EX_i^2=\mathbb EG_i^2=1$ and $(X_i,G_i)$ is independent of $W_i$,
$$|\mathbb E\Psi_s(F(Z^{(i-1)}))-\mathbb E\Psi_s(F(Z^{(i)}))|\le\tfrac{C_3}6s^3\big(\mathbb E|X_i|^3+\mathbb E|G_i|^3\big)\mathbb E\|B_i(W_i)\|^3\le0.6\,s^3\,\mathbb E\|B_i(W_i)\|^3,$$
since $C_3(1+2\sqrt{2/\pi})/6=0.59708\ldots$. The coordinates of $W_i$ are signs or Gaussians, so by Lemma 1.2
$\mathbb E\|B_i(W_i)\|^3\le(\mathbb E\|B_i\|^4)^{3/4}\le3^{3(k-1)/2}(\mathbb E\|B_i\|^2)^{3/2}$. Sum over $i$ (telescoping). $\square$

## 2. δ-uniform invariance and low-degree low-influence functions

**Theorem 2.1 (= C1) [proved].** Let $d\ge1$, let $f:\Omega_n\to\mathbb R$ have degree $\le d$, $\mathrm{Var}f=1$ and $\max_i\mathrm{Inf}_i(f)\le\tau$, and
put $\varepsilon=0.6\cdot3^{3(d-1)/2}d^{5/2}\tau^{1/2}$. Then for all $p\in[\frac32,2)$ and $S\ge1$,
$$|\Phi_p(f)-\Phi^G_p(\tilde f)|\le4.52\,\delta\,\big(\varepsilon S^{3/2}+\tfrac23S^{-3/2}\big);\qquad\text{if }\varepsilon\le1:\quad|\Phi_p(f)-\Phi^G_p(\tilde f)|\le7.54\,\delta\,\varepsilon^{1/2}.$$
The bound does not depend on $n$ or on $\mathbb Ef$.

*Proof.* $\mathbb Ef=\hat f(\emptyset)=\int\tilde f\,d\gamma_n$, so the terms $|{\rm mean}|^p$ cancel, and by (0.1) and $\nabla\tilde f=\nabla^{\rm ml}f(G)$,
$$\Phi_p(f)-\Phi^G_p(\tilde f)=\big[\mathbb E\|F(X)\|^p-\mathbb E\|F(G)\|^p\big]-\big[\mathbb E|f(X)|^p-\mathbb E|f(G)|^p\big],\qquad F:=\nabla^{\rm ml}f .$$
*Scalar bracket.* $\partial_if$ has degree $\le d-1$, $\mathbb E(\partial_if)^2=\mathrm{Inf}_i(f)\le\tau$, and $\sum_i\mathrm{Inf}_i(f)=\sum_S|S|\hat f(S)^2\le d$. Lemma 1.3
($N=1$, $k=d$) gives $|\mathbb E\Psi_s(f(X))-\mathbb E\Psi_s(f(G))|\le0.6s^33^{3(d-1)/2}\tau^{1/2}d\le\varepsilon s^3$.
*Vector bracket.* If $d=1$, $F$ is constant and the bracket is $0$. If $d\ge2$, $F$ has degree $\le d-1$ and $\partial_iF=(\partial_i\partial_jf)_j$, with
$\mathbb E\|\partial_iF\|^2=\sum_{j\ne i}\sum_{S\supseteq\{i,j\}}\hat f(S)^2=\sum_{S\ni i}(|S|-1)\hat f(S)^2\le(d-1)\tau$ and
$\sum_i\mathbb E\|\partial_iF\|^2=\sum_S|S|(|S|-1)\hat f(S)^2\le d(d-1)$. Lemma 1.3 ($k=d-1$) gives the bound
$0.6s^33^{3(d-2)/2}((d-1)\tau)^{1/2}d(d-1)\le\varepsilon s^3$.
*Integration in $s$.* By (1.1), for each bracket, using the bound $\varepsilon s^3$ for $s\le S$ and $0\le\Psi_s\le1$ for $s>S$,
$$|\text{bracket}|\le c_p\Big[\varepsilon\int_0^Ss^{2-p}ds+\int_S^\infty s^{-1-p}ds\Big]=c_p\Big[\varepsilon\frac{S^{3-p}}{3-p}+\frac{S^{-p}}p\Big]\le2.26\,\delta\big(\varepsilon S^{3/2}+\tfrac23S^{-3/2}\big)$$
for $S\ge1$ and $p\in[\frac32,2)$. Add the two brackets. With $S=\varepsilon^{-1/3}$ the bound is $4.52\cdot\frac53\delta\varepsilon^{1/2}\le7.54\,\delta\varepsilon^{1/2}$. $\square$

*Why the factor $\delta$.* Near $s=0$ the weight $s^{-1-p}=s^{-3+\delta}$ has mass $\sim1/\delta$, which is cancelled by $c_p\sim2\delta$ in the
representation of $|t|^p$ itself; for the *difference* of the two sides the small-$s$ region is harmless because the first two moments
match (Lindeberg bound $\varepsilon s^3$), and $c_p\le2.26\delta$ survives as an overall factor. This is the cube–Gauss counterpart of the
exact identity $\Phi_2(f)=\Phi_2^G(\tilde f)=\sum_S(|S|-1)\hat f(S)^2$ at $p=2$. No anticoncentration is needed because $|t|^p$ is continuous.

**Theorem 2.2 (= C2) [proved, using the verified Corollary H].** Let $p_0\ge\frac32$ and $c>0$ be as in Corollary H. For $d\ge1$ put
$\tau_d=c^4/(2\cdot10^4\cdot3^{5(d-1)}d^5)$. For every $n$, every non-constant $f:\Omega_n\to\mathbb R$ of degree $\le d$ with
$\max_i\mathrm{Inf}_i(f)\le\tau_d\,\mathrm{Var}f$, and every $p\in[p_0,2)$,
$$\Phi_p(f)\ \ge\ \tfrac c2\,3^{-(d-1)/2}\,(2-p)\,(\mathrm{Var}f)^{p/2}\ >\ 0,\qquad\text{i.e.}\qquad \mathbb E|f|^p-|\mathbb Ef|^p<\mathbb E|\nabla f|^p .$$
*Proof.* Both sides of the claim are $p$-homogeneous and influences scale like $\mathrm{Var}f$, so assume $\mathrm{Var}f=1$.
*Gaussian side.* By Corollary H, $\Phi^G_p(\tilde f)\ge c\delta\int\|F(G)\|^pd\gamma_n$. Let $Y=\|F(G)\|$. By Lemma 1.2, $\|Y\|_4\le3^{(d-1)/2}\|Y\|_2$, and
by Hölder (log-convexity of $L^q$ norms) $\|Y\|_2\le\|Y\|_p^{1-\lambda}\|Y\|_4^\lambda$ with $\frac12=\frac{1-\lambda}p+\frac\lambda4$, i.e. $\lambda=\frac{2\delta}{4-p}$,
$\frac\lambda{1-\lambda}=\frac{2\delta}p$. Hence $\|Y\|_p\ge3^{-\delta(d-1)/p}\|Y\|_2$ and $\int\|F\|^pd\gamma_n\ge3^{-\delta(d-1)}\|Y\|_2^p\ge3^{-(d-1)/2}$, because
$\|Y\|_2^2=\sum_S|S|\hat f(S)^2\ge\mathrm{Var}f=1$ and $\delta\le\frac12$.
*Error.* With $\tau\le\tau_d$: $\varepsilon^{1/2}=(0.6)^{1/2}3^{3(d-1)/4}d^{5/4}\tau^{1/4}\le\frac{0.7746}{(2\cdot10^4)^{1/4}}\,c\,3^{-(d-1)/2}\le0.0652\,c\,3^{-(d-1)/2}$; in
particular $\varepsilon\le1$. Theorem 2.1 gives $|\Phi_p(f)-\Phi^G_p(\tilde f)|\le7.54\cdot0.0652\,c\,3^{-(d-1)/2}\delta\le0.4917\,c\,3^{-(d-1)/2}\delta$.
Therefore $\Phi_p(f)\ge(1-0.4917)c\,3^{-(d-1)/2}\delta\ge\frac c2 3^{-(d-1)/2}\delta$. $\square$

**Corollary 2.3 (bounded-degree symmetric functions, uniformly in $n$) [proved, using Corollary H and the paper's Theorem B (= K2b)].**
For every $d\ge1$ there is $p_0(d)<2$ such that for all $n$, all $p\in[p_0(d),2)$ and every $f:\Omega_n\to\mathbb R$ of degree $\le d$ that is invariant
under a transitive group of coordinate permutations (e.g. symmetric $f$): $\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$.
*Proof.* Transitivity makes all influences equal, so $\mathrm{Inf}_i(f)=\frac1n\sum_S|S|\hat f(S)^2\le\frac dn\mathrm{Var}f$. If $n\ge d/\tau_d$, Theorem 2.2 applies.
For each of the finitely many $n<d/\tau_d$, Theorem B gives $p_n<2$ such that the inequality holds for all $f$ on $\Omega_n$ and $p\in[p_n,2)$.
Take $p_0(d)=\max\{p_0,\max_{n<d/\tau_d}p_n\}$. $\square$
($p_0(d)$ is not explicit, since the $p_n$ of Theorem B come from a compactness argument; the same proof covers all $f$ of degree $\le d$
with $\max_i\mathrm{Inf}_i(f)\le\tau_d\mathrm{Var}f$, together with all $f$ depending on fewer than $d/\tau_d$ coordinates.)

Remarks. (1) $\tau_d$ is explicit given $c$ ($c=0.011$ in the paper); $p_0$ is the (non-explicit) exponent of Corollary H (taken $\ge\frac32$), so
the cube inequality holds on this class on the same range as in Gauss space. (2) The class excludes dictators (influence $1$),
as it must: dictators have no gain, while C2 gives a gain of order $\delta$. It contains, e.g., every symmetric $f$ of degree $\le d$ on $\Omega_n$ with
$n\ge d/\tau_d$ (see Corollary 2.3), such as $e_k/\binom nk^{1/2}$ ($k\le d$; influences $k/n$) and the multilinear reductions of $\varphi(n^{-1/2}\sum_ix_i)$,
$\deg\varphi\le d$; and non-symmetric examples such as low-degree polynomials of several normalized block sums with many coordinates per block.
(3) The proof of C1 never uses the multilinear structure of the *Gaussian* side beyond orthonormality; the same argument compares any
two product spaces whose coordinates are signs or Gaussians (used in §3).

## 3. Partial invariance (mixed spaces) [proved]
For $J\subseteq[n]$ let $\Omega_J\times\mathbb R^{J^c}$ carry (uniform)$\otimes\gamma_{J^c}$ and give a multilinear $f$ the mixed gradient
$|\nabla_{(J)}f|^2=\sum_{j\in J}D_jf^2+\sum_{j\notin J}(\partial_{y_j}f)^2=\|\nabla^{\rm ml}f\|^2$ (for $j\in J$, $D_jf=x_j\partial_jf$). Let
$\Phi^{(J)}_p$ be $\Phi_p$ on this space.

**Proposition 3.1 (= C3).** Under the hypotheses of Theorem 2.1 with $\tau$ replaced by $\tau_J:=\max_{i\notin J}\mathrm{Inf}_i(f)$ in $\varepsilon$,
$|\Phi_p(f)-\Phi^{(J)}_p(f)|\le7.54\,\delta\,\varepsilon^{1/2}$ (if $\varepsilon\le1$).
*Proof.* Run the hybrid argument of Lemma 1.3 only over $i\notin J$ (the coordinates in $J$ stay signs); the sums over $i\notin J$ are bounded by
the full sums used in Theorem 2.1, and the mean is unchanged. $\square$

Limitation: the bound is relative to $\mathrm{Var}f$. Near a dictator, $f=x_1+h$ with $h$ small, the error term $\frac23S^{-3/2}$ (from
$s>S$) does not scale with $h$, while the gain near the dictator is quadratic in $h$; a usable mixed reduction near dictators needs a
refined tail estimate exploiting $|x_1+h|\approx1$ (not done).

## 4. Ehrhard rearrangement for separable mixed functions [proved]
**Proposition 4.1 (= C4).** Let $1<p<2$, $g:\Omega_k\to\mathbb R$, $a\in W^{1,p}(\gamma_m)$, and $f(x,y)=g(x)+a(y)$ on $\Omega_k\times\mathbb R^m$ with
(uniform)$\otimes\gamma_m$ and the mixed gradient $|\nabla f|^2(x,y)=|\nabla g|^2(x)+|\nabla a|^2(y)$. Let $a^\sharp$ be the nondecreasing Gaussian
rearrangement of $a$ (paper, §"Reduction to dimension one", `sec:ehrhard`). Then $\mathrm{Var}_p(g+a^\sharp)=\mathrm{Var}_p(g+a)$ and $\mathbb E|\nabla(g+a^\sharp)|^p\le\mathbb E|\nabla(g+a)|^p$. Hence
$\Phi_p(g+a^\sharp)\le\Phi_p(g+a)$: for separable functions on $\Omega_k\times\mathbb R^m$ the inequality reduces to $m=1$ and nondecreasing $a$.
*Proof.* (i) For each $x$, $g(x)+a(Y)$ and $g(x)+a^\sharp(Y_1)$ have the same law (equimeasurability), so $\int|g(x)+a|^p$ and the mean are
preserved; average over $x$. (ii) For each $x$, with $\beta=|\nabla g(x)|$, the function $\vartheta_\beta(r)=(\beta^2+r^2)^{p/2}-\beta^p$ is convex and
nondecreasing on $[0,\infty)$ ($\vartheta_\beta''(r)=p(\beta^2+r^2)^{p/2-2}(\beta^2+(p-1)r^2)\ge0$), $\vartheta_\beta(0)=0$ and $\vartheta_\beta(r)\le r^p$. It suffices to
show $\int\vartheta(|(a^\sharp)'|)d\gamma_1\le\int\vartheta(|\nabla a|)d\gamma_m$ for such $\vartheta$; then add $\beta^p$ and average over $x$. This is the
Gaussian Pólya–Szegő principle for convex nondecreasing integrands (Ehrhard; the form usually stated, see the paper's comment after its
Theorem `thm:ehrhard`). For completeness: in step (a) of the paper's sketch (smooth $v$ without critical points, law with continuous positive
density $\varrho$, $m(t)=\varrho(t)$ a.e., $P(t)\ge I(\mu(t))$ by Bobkov's inequality), replace Hölder by Jensen for the probability measure
$\rho_N|\nabla v|^{-1}d\mathcal H^{N-1}/m(t)$ on $\{v=t\}$: $\int_{\{v=t\}}\vartheta(|\nabla v|)\rho_N|\nabla v|^{-1}d\mathcal H^{N-1}\ge m\,\vartheta(P/m)\ge\varrho\,\vartheta(I(\mu)/\varrho)$,
and the substitution $s=T(t)$ gives $\int\vartheta(|(v^\sharp)'|)d\gamma_1=\int_{\mathbb R}\varrho\,\vartheta(I(\mu)/\varrho)\,dt$; integrate in $t$ (coarea).
Step (b) (approximation by $u(x)+\epsilon y$ and by $C_c^\infty$ functions) goes through verbatim: $\vartheta(r)\le r^p$ gives the convergence of
$\int\vartheta(|\nabla v_\epsilon|)$ by dominated convergence, and $\psi\mapsto\int\vartheta(|\psi'|)d\gamma_1$ is convex and continuous on $W^{1,p}(\gamma_1)$, hence weakly
lower semicontinuous, which is what the liminf step uses. $\square$

Consequence: by C3 and C4, cube functions $f=g(x_J)+h(x_{J^c})$ with $h$ of degree $\le d$ and small influences are reduced, up to the
error $7.54\delta\varepsilon^{1/2}$, to separable functions on $\Omega_{|J|}\times\mathbb R$ with $a$ nondecreasing. This isolates the one-dimensional
mixed problem (7.1) below. For non-separable mixed functions no rearrangement is known (the mixed Pólya–Szegő question in the paper's
Remarks to the Gaussian section, `sec:gauss`, remains open).

## 5. The $\ell^p$-gradient inequality with constant 1 [proved]
**Proposition 5.1 (= C5).** For $1\le p\le2$, all $n$ and all $f:\Omega_n\to\mathbb R$: $\ \mathrm{Var}_p(f)\le\sum_{j=1}^n\mathbb E|D_jf|^p$, with equality for $f=x_1$.
*Proof.* Let $X_k=\mathbb E[f\mid x_1,\dots,x_k]$, $X_0=\mathbb Ef$, $X_n=f$. Averaging over $x_k$ is $I-D_k$ and commutes with averaging over other coordinates, so
$X_k-X_{k-1}=D_kX_k=\mathbb E[D_kf\mid x_1,\dots,x_k]$, which is odd in $x_k$: $X_k-X_{k-1}=x_ke_k$ with $e_k$ a function of $x_1,\dots,x_{k-1}$, and
$|e_k|^p=|X_k-X_{k-1}|^p\le\mathbb E[|D_kf|^p\mid x_1,\dots,x_k]$ (Jensen). By the two-point inequality (paper, lemma `lem:twopoint`),
$\mathbb E|X_k|^p=\mathbb E\frac12(|X_{k-1}+e_k|^p+|X_{k-1}-e_k|^p)\le\mathbb E|X_{k-1}|^p+\mathbb E|e_k|^p\le\mathbb E|X_{k-1}|^p+\mathbb E|D_kf|^p$. Sum over $k$. $\square$

So $\Phi_p(f)\ge-\mathbb E\,\Delta_p(\nabla f)$ with $\Delta_p(v)=\|v\|_p^p-\|v\|_2^p\ge0$. $\Delta_p$ vanishes when the gradient vector has one nonzero entry
(dictators) and is large for spread gradients: $\Delta_p(n^{-1/2}(1,\dots,1))=n^{\delta/2}-1$. The two regimes are complementary: C5 is sharp
for "dictator-like" gradients, C2 handles spread gradients of low-degree functions. Combining them pointwise fails, however: ordering
the coordinates so that an influential coordinate comes last (or first) in the martingale, the inequality one needs is
$(1-c'\delta)\mathbb EA^p+\mathbb EB^p\le\mathbb E(A^2+B^2)^{p/2}$ ($A$ = gradient in the low-influence block, $B$ = the influential derivative), which fails for
$f=x_n+\epsilon h(x_{<n})$ and small $\epsilon$ ($\epsilon^p\gg\epsilon^2$) [failed]. Novelty: Proposition 5.1 is probably folklore (Rademacher martingale
form of the two-point inequality); we did not search.

## 6. Obstructions and failed routes
- **6.1 [proved] $\mathrm{Var}_p$ does not tensorize for signed functions.** For $f=x_1+x_2$ on $\Omega_2$: $\mathrm{Var}_pf=2^{p-1}$ while
  $\mathbb E[\mathrm{Var}^{(1)}_pf+\mathrm{Var}^{(2)}_pf]=2(2^{p-1}-1)$, and $2^{p-1}>2^p-2$ for $p<2$. (For nonnegative $f$ subadditivity holds by the
  $\Phi$-entropy criterion, $1/\Phi''$ concave on $[0,\infty)$ for $\Phi(t)=t^p$ (Latała–Oleszkiewicz, *Between Sobolev and Poincaré*, GAFA
  Seminar, LNM 1745 (2000); Chafaï, J. Math. Kyoto Univ. 44 (2004)); signed $f$ are essential here, since the dictator is signed.)
  So the usual tensorization argument (subadditivity, then the one-dimensional inequality in each coordinate) is not available for
  signed functions; C5 obtains its conclusion, the $\ell^p$-gradient bound, by a martingale argument instead.
- **6.2 [proved] Smoothing cannot remove the degree bound in C2.** On the cube $\nabla^{\rm ml}P_tf=e^{-t}P_t\nabla^{\rm ml}f$, so
  $|\nabla P_tf|\le e^{-t}P_t|\nabla f|$ and $\mathbb E|\nabla f|^p\ge e^{pt}\mathbb E|\nabla P_tf|^p$. To deduce $\Phi_p(f)\ge0$ from $\Phi_p(P_tf)\ge0$ one would
  also need $\mathrm{Var}_p(f)\le e^{pt}\mathrm{Var}_p(P_tf)$, false already for $f=x_1x_2$ ($\mathrm{Var}_p(P_tf)=e^{-2pt}$). The high-degree part must be paid
  by its own gradient energy, which the commutation bound discards.
- **6.3 [failed]** combining C5 and C2 by ordering the martingale (see §5).
- **6.4 [proved] The heat-flow route with constant 1 fails.** With $F(t)=|t|^{p-2}t$ and $\mathcal E(g,f)=\mathbb E\sum_jD_jgD_jf$,
  $-\frac{d}{dt}\mathbb E|P_tf|^p=p\,\mathcal E(F(P_tf),P_tf)$ and $\mathrm{Var}_p(f)=p\int_0^\infty\mathcal E(F(P_tf),P_tf)\,dt$. Together with
  $\mathbb E|\nabla P_tf|^p\le e^{-pt}\mathbb E|\nabla f|^p$ (6.2), the bound $\mathcal E(F(g),g)\le\mathbb E|\nabla g|^p$ for all $g$ would give the theorem for all $n$
  and all $p\in[1,2]$, which is false (K3). Explicitly it fails for $g=\mathbf 1_{\{x_0\}}$: $F(g)=g$, $\mathcal E(g,g)=\mathbb E|\nabla g|^2=2^{-n}\frac n2$,
  while $\mathbb E|\nabla g|^p=2^{-n}\big((n/4)^{p/2}+n2^{-p}\big)<2^{-n}\frac n2$ for $p<2$ and $n$ large (e.g. $p=1.9$, $n\ge20$).

## 7. What is missing

**7.1 The mixed one-dimensional inequality (necessary).** For $a\in W^{1,p}(\gamma_1)$ put $\varphi_p(t)=\frac12(|1+t|^p+|1-t|^p)$ and
$$\Psi_p(a):=\int\Big[(1+a'^2)^{p/2}-\varphi_p(a)\Big]d\gamma_1+\Big|\int a\,d\gamma_1\Big|^p=\Phi_p\big(x_1+a(y)\big)\ \text{ on }\Omega_1\times\mathbb R .$$
**Lemma (7.1) [open].** There is $p_1<2$ such that $\Psi_p(a)\ge0$ for all $a$ and $p\in[p_1,2)$.
- *Necessity* [proved]: if $\Psi_p(a)<0$ for some $a$ (by density in $W^{1,p}(\gamma_1)$ and continuity of $\Psi_p$ there, some $a\in C^2$ with $a,a',a''$
  bounded), then the cube functions $f_n=x_1+a\big((n-1)^{-1/2}(x_2+\dots+x_n)\big)$
  have $\Phi_p(f_n)\to\Psi_p(a)<0$ by the central limit theorem (as in the paper's Remarks to the Gaussian section). So (7.1) on $[p_0,2)$ is
  necessary for a positive answer to the target.
- *Reductions* [proved]: by C4, (7.1) is equivalent to the same inequality for $x_1+a(y)$, $a\in W^{1,p}(\gamma_m)$, any $m$; and one may assume
  $a$ nondecreasing. By scaling, $\lambda^{-p}\Psi_p(\lambda a)\to\Phi^G_p(a)$ as $\lambda\to\infty$, so (7.1) contains Theorem G (one-dimensional).
- *Evidence for*: (i) at small scale, $\Psi_p(\epsilon a)=\frac p2\epsilon^2\big[\int a'^2-(p-1)\int(a-\bar a)^2\big]+|\epsilon\bar a|^p-\frac{p(p-1)}2\epsilon^2\bar a^2+o(\epsilon^2)$, which is
  $\ge\frac p2\delta\epsilon^2\int(a-\bar a)^2+o(\epsilon^2)$ by the Gaussian Poincaré inequality (formal expansion; the dictator is a nondegenerate local
  minimiser in non-affine directions and degenerate of order $\delta$ in the affine direction $a=y$); (ii) [proved] for affine $a=\alpha+\beta y$, $\Psi_p(a)\ge0$
  for every $p\in[1,2]$, with equality only for $a=0$: $|\nabla f|^2=1+\beta^2$ is constant and
  $\mathbb E|f|^p\le(\mathbb Ef^2)^{p/2}=(1+\beta^2+\alpha^2)^{p/2}\le(1+\beta^2)^{p/2}+|\alpha|^p$ (Hölder, then subadditivity of $t\mapsto t^{p/2}$), and Hölder is strict
  since $|f|$ is not constant; the gain (the Hölder gap) is of order $\delta$, cf. the paper's first-order test (lemma `lem:jensen`). The same
  two lines show $\Phi_p\ge0$ for every affine function on any mixed space; (iii) at large scale, Theorem G; (iv) [numerical] §8: at $p=1.6,1.9,1.99$
  and scales $\|a-\bar a\|_{L^2(\gamma)}=0.1,1,10$, the minimal ratio $R_p=\int(1+a'^2)^{p/2}/(\int\varphi_p(a)-|\int a|^p)$ is $>1$, attained at
  essentially affine $a$, with margin $\approx\frac p2r^2\delta$ (small $r$) and $\approx0.36\delta$ (large $r$; the Gaussian value is
  $\frac12\mathbb E[Z^2\log Z^2]\,\delta=0.365\,\delta$).
- *Evidence against / difficulty*: Proposition E of the paper says that no function $M(x,u)$ of the two variables $(f,|\nabla f|)$ satisfying the
  two-point and obstacle conditions proves a constant better than $1/s_p<1$; (7.1) mixes a sign coordinate with a Gaussian one, and the Gaussian proof of Theorem G
  (perturbation around affine extremals + global compactness) does not obviously survive the term $\varphi_p(a)$, whose two shifted branches
  $|1\pm a|^p$ are singular at $a=\mp1$. No counterexample is known; for $p\le1.1122$ the corresponding cube inequality is false (K3), so
  any proof must use $p$ close to $2$.

**7.2 The general mixed lemma (L1).** For all $k,m$, functions $f$ on $\Omega_k\times\mathbb R^m$ with the mixed gradient, and $p\in[p_1,2)$:
$\Phi_p(f)\ge0$, with a gain $\ge c\,\delta\,\mathbb E|\nabla f|^p$ unless $f$ is within a small distance of $\alpha\pm\beta x_i$, $i\le k$. (7.1) is the case
$k=1$, $f=x_1+a(y)$. For separable $f$, C4 reduces (L1) to $m=1$; for non-separable $f$ no reduction is known (mixed Pólya–Szegő).

**7.3 Spikes / unbounded degree (L2).** C2 needs a degree bound only through Bonami (Lemma 1.2) and the Lindeberg error. A dimension-free
statement replacing it would be the cube analogue of the paper's global compactness (`prop:G-global`): *for every $\eta>0$ there is
$\delta_2>0$ such that $\mathbb E|\nabla f|^p=1$, $\mathrm{Var}_pf\ge1-\delta_2$, $p\in[2-\delta_2,2)$ imply $\|f-\mathbb Ef-f^{=1}\|_{L^p}\le\eta$*, uniformly in $n$.
At $p=2$ this follows from the stability identity $\Phi_2(f)=\sum_S(|S|-1)\hat f(S)^2$; in Gauss space the one-dimensional analogue is the paper's
global compactness proposition, used after Ehrhard's reduction to dimension one (no such reduction exists on the cube). The difficulty is
the cube spike: for $f=\lambda\mathbf 1_{\{x_0\}}$, $\mathbb E|\nabla f|^2/(\mathbb E|\nabla f|^p)^{2/p}\to\infty$ with $n$, and the Hardy-inequality argument used on the line
has no direct analogue on $\Omega_n$. 6.2 shows smoothing alone does not help.

**7.4 Influential coordinates (L3).** For bounded degree, C3 reduces the cube to the mixed space $\Omega_J\times\mathbb R^{J^c}$ with $|J|\le d/\tau$,
up to $7.54\delta\varepsilon_J^{1/2}(\mathrm{Var}f)^{p/2}$. To close the bounded-degree case one needs (L1) with a gain that dominates this error. Away from
dictators this follows from a quantitative (L1); near dictators ($f=x_i+h$, $h$ small) the gain is only of order $\delta\|h\|^2$ while the C3
error is of order $\delta\|h\|\tau^{1/4}$ (the tail term in §3), so a refined comparison whose error scales like $\|h\|^2$ is also needed. The
paper's Theorem A (dictator a strict local minimiser uniformly in $n$) does not cover this regime: its neighbourhood is in $L^\infty$, and
$x_1+\epsilon n^{-1/2}(x_2+\dots+x_n)$ has $\|\epsilon n^{-1/2}(x_2+\dots+x_n)\|_\infty\approx\epsilon\sqrt n$.

**Smallest concrete missing lemma.** (7.1). It is necessary, one-dimensional, and the simplest object not covered by any
available tool. It is not sufficient: a proof of the target along the dichotomy needs (L1) in general (non-separable, $k\ge1$) together
with (L2) and the refined error of (L3).

## 8. Numerics (evidence only; `code_C/`)
- `constants_check.py` → `constants_check_output.txt`: $\max_{p\in[1.5,2)}c_p/\delta=1.9997$ (proof uses $2.26$); $\min\Gamma=0.885603$;
  $C_3=1.380119$; $C_3(1+\mathbb E|G|^3)/6=0.597078$ (proof uses $0.6$).
- `rep_check.py` → `rep_check_output.txt`: $\int_0^\infty(1-e^{-v})v^{-1-b}dv=\Gamma(1-b)/b$ for $b=0.75,0.9,0.975,0.9995$ to $20$ digits (series on
  $[0,1]$, quadrature on $[1,\infty)$).
- `mixed1d.py` → `mixed1d_output.txt` (single thread, 25 s): minimisation of $R_p(a)$ for (7.1) over piecewise-linear $a$ on $[-6,6]$
  ($121$ nodes, constant outside), at fixed scale $r=\|a-\bar a\|_{L^2(\gamma)}$, mean free, $4$ starts (affine, shifted affine, random).

| $p$ | $r=0.1$: $(R-1)/\delta$ | $r=1$: $(R-1)/\delta$ | $r=10$: $(R-1)/\delta$ |
|---|---|---|---|
| 1.60 | 0.0079 | 0.280 | 0.281 |
| 1.90 | 0.0094 | 0.302 | 0.350 |
| 1.99 | 0.0098 | 0.307 | 0.363 |

  In every case the minimiser is (numerically) affine, $a\approx ry$ with mean $0$; the small-$r$ values match $\frac p2r^2$ and the large-$r$
  values approach $0.365$. Limitations: few starts, coarse grid, non-smooth integrand at $a=\pm1$ (6-point Gauss–Legendre per cell);
  this is evidence for (7.1) near $p=2$ only, not a certificate.
- `invariance_check.py` → `invariance_check_output.txt` (3 s): consistency check of C1 on $f=\alpha+e_2/\binom n2^{1/2}$ (exact on the cube, as $f$ is
  symmetric; the Gaussian side reduces to two independent variables $Z\sim N(0,1)$, $R^2\sim\chi^2_{n-1}$, by rotation invariance). The ratio
  $D/\delta$, $D=\Phi_p(f)-\Phi^G_p(\tilde f)$, is essentially constant in $p\in\{1.5,1.9,1.99,1.999\}$ and decays like $1/n$: for $\alpha=0.5$ it is
  $7.7$–$9.9\cdot10^{-3}$ at $n=100$ and $7.5$–$9.9\cdot10^{-4}$ at $n=1000$; for $\alpha=0$, $|D/\delta|\le8\cdot10^{-4}$ ($n=100$) and $\le6\cdot10^{-5}$ ($n=1000$).
  C1 predicts $|D|/\delta\le7.54\varepsilon^{1/2}\approx6.7$ at $n=1000$ ($\tau=2/n$, $d=2$), so the factor $\delta$ is confirmed while the constants
  of C1 are far from sharp. (Here $\Phi_p(f)\to\Phi_2(f)=1$ as $p\to2$, since $f-\alpha$ has degree exactly $2$.)

## 9. Novelty
- C1: invariance principles with smooth test functions are standard (Rotar'; Mossel–O'Donnell–Oleszkiewicz, Ann. of Math. 171 (2010);
  O'Donnell, *Analysis of Boolean Functions*, Cambridge 2014, Ch. 11), and the representation of $|t|^p$, $0<p<2$, as a mixture of
  Gaussian kernels is classical. Applying it to the gradient *vector* with a Hilbert-valued Lindeberg step, so that the error is
  proportional to $2-p$ uniformly in $p$, is new as far as we know (no literature search in this pass).
- C2 and Corollary 2.3: new as far as we know; they are a direct combination of C1 with the paper's Corollary H (and Theorem B).
- C3: routine extension of C1. C4: direct consequence of Ehrhard's principle (convex nondecreasing integrands). C5: probably folklore.
- §6: elementary examples; 6.1 is the reason the paper's two-point method cannot be tensorized for signed functions.
- (7.1) as the smallest necessary open statement, with the numerical evidence of §8, appears to be new as a formulation.

## 10. Ledger
| Item | Statement | Status | Depends on |
|---|---|---|---|
| Lemma 1.1 | $t^p=c_p\int_0^\infty(1-e^{-s^2t^2/2})s^{-1-p}ds$, $c_p\le2.26\delta$ | [proved] | Gamma function |
| Lemma 1.2 | mixed, vector-valued Bonami: $\mathbb E\lVert Q\rVert^4\le9^k(\mathbb E\lVert Q\rVert^2)^2$ | [proved] | — |
| Lemma 1.3 | Lindeberg for $\Psi_s\circ F$, $F$ vector-valued multilinear | [proved] | 1.2 |
| C1 = Thm 2.1 | $\lvert\Phi_p(f)-\Phi^G_p(\tilde f)\rvert\le7.54\delta\varepsilon^{1/2}$, $p\in[\frac32,2)$, all $n$ | [proved] | 1.1–1.3 |
| C2 = Thm 2.2 | degree $\le d$, $\max\mathrm{Inf}_i\le\tau_d\mathrm{Var}f$ ⇒ $\Phi_p(f)\ge\frac c23^{-(d-1)/2}\delta(\mathrm{Var}f)^{p/2}$, $p\in[p_0,2)$ | [proved, using Cor. H] | C1, Cor. H (verified) |
| Cor 2.3 | transitive-symmetric $f$ of degree $\le d$: inequality for $p\in[p_0(d),2)$, all $n$ | [proved, using Cor. H, Thm B] | C2, Thm B (verified) |
| C3 = Prop 3.1 | partial invariance to $\Omega_J\times\mathbb R^{J^c}$ | [proved] | 1.1–1.3 |
| C4 = Prop 4.1 | separable mixed $f=g+a$: Ehrhard rearrangement in $a$ | [proved] | Ehrhard/Bobkov (paper's sketch, Jensen for Hölder) |
| C5 = Prop 5.1 | $\mathrm{Var}_pf\le\sum_j\mathbb E\lvert D_jf\rvert^p$, $1\le p\le2$ | [proved] | two-point inequality |
| 6.1, 6.2, 6.4 | non-tensorization; smoothing loss; heat-flow route fails | [proved] (examples) | — |
| 5 / 6.3 | ordering the martingale to combine C5 and C2 | [failed] | — |
| (7.1) | $\Psi_p(a)\ge0$ near $p=2$ (dictator + Gaussian, 1D) | open; necessary [proved]; [numerical] support | — |
| L1, L2, L3 | general mixed lemma; spike control; refined near-dictator comparison | open | — |
| Target K5 | inequality for $p\in[p_0,2)$, all $n$, all $f$ | **not reached** | (7.1), L1–L3 |
