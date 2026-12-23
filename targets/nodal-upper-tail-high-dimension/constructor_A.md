Curated by Paata Ivanisvili

# The upper tail of the number of nodal components at the speed of the volume, in every dimension (N095)

Constructor A, target `nodal-upper-tail-high-dimension`. Tuesday 22 December 2026, started 02:54 PT, this version 04:21 PT.

**STATUS: PROVED (claimed; audit and blind reconstruction pending).**

**Answer in terms of the printed question.** For $m\ge3$ the open point was the upper tail for analytic fields: the known speed was $R^2$ ($n$, $L^2$, $T^2$), the natural one is $R^m$ ($n^{m/2}$, $L^m$, $T^m$). **The natural speed holds, in every dimension $m\ge2$ and at every level**, for the Bargmann–Fock field and all spectral densities between two Gaussians, for Kostlan's ensemble on $\mathbb S^m$, for random trigonometric polynomials on $\mathbb T^m$, for the band-limited ensembles on $\mathbb S^m$, for the fields of item (25) of the sheet that are holomorphic in a strip, and (at level $0$) for stationary fields with a bounded, compactly supported spectral density that is bounded below on some ball. With the known lower tails this is exponential concentration at the natural speed, in both directions, for the examples named in the question.

**Mechanism in one paragraph.** $\kappa$ components in a ball of radius $1$ cost about $\kappa^{1+1/m}$, not $\kappa^{2/m}$. Every component has a peak, a point where $|F|$ is maximal in the nodal domain inside. If there are many peaks, most of them have a tiny height $|F|=e^{-h}$. The question is how many independent conditions are imposed on $F$ by the smallness at $\kappa$ peaks. In exact algebra the answer is: a positive proportion of $\kappa$, even if only polynomials of small degree are used, because the standard monomials of a finite set form a lower set in $\mathbb N^m$. The new Lemma 2.1 is a robust version of this fact for singular values; its proof is half a page (Hilbert–Schmidt norm of a Hankel form and Bessel's inequality). The peaks are sorted by their height, and for the height $e^{-h}$ everything is done in balls of radius $\asymp\sqrt h$ (or $\asymp h$ for functions of exponential type).

---

## 0. Statements

$N(u;U)$ is the number of connected components of $\{u=0\}$ contained in $U$, and $N(u)=N(u;X)$ on a compact manifold $X$. $\mathbb P^*$ is outer probability.

> **Theorem 1 (Bargmann–Fock and spectral densities between two Gaussians).** Let $m\ge2$ and let $F$ be the centred stationary Gaussian field on $\mathbb R^m$ with an even spectral density $\varrho$, $c_\varrho e^{-\alpha|\xi|^2}\le\varrho(\xi)\le C_\varrho e^{-\beta|\xi|^2}$ a.e. ($0<\beta\le\alpha$, $0<c_\varrho\le C_\varrho$); the Bargmann–Fock field, with covariance $e^{-|x-y|^2/2}$, is the case $\varrho=(2\pi)^{-m/2}e^{-|\xi|^2/2}$. Let $\ell\in\mathbb R$, let $S\ni0$ be a bounded open convex set and $\nu(\ell)=\lim_{t\to\infty}t^{-m}\mathbb EN(F-\ell;(0,t)^m)$. For every $\varepsilon>0$ there are $c,C>0$ and $R_0$ with
> $$\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}\qquad(R\ge R_0).$$

> **Theorem 2 (the ensembles).** Let $m\ge2$, $\ell\in\mathbb R$, and let $f$ be one of the ensembles (K), (T), (S) of `paper/nodal-upper-tail-ensembles` (recalled in Section 7): Kostlan's ensemble of degree $n=L^2$ on $\mathbb S^m$, a trigonometric ensemble of degree $T=L$ on $\mathbb T^m$, a band-limited ensemble of degree $T=L$ on $\mathbb S^m$. For every $\varepsilon>0$ there are $c,C>0$, depending only on $\varepsilon,\ell,m$ and the constants of the ensemble, with
> $$\mathbb P\{N(f-\ell)\ge\mathbb EN(f-\ell)+\varepsilon L^m\}\le Ce^{-cL^m}\qquad(L\ge1).$$

> **Theorem 3 (stationary band-limited fields).** Let $F$ be a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, whose spectral density is bounded, compactly supported and bounded below by a positive constant on some ball, and let $\nu$ be its Nazarov–Sodin constant. For every $\varepsilon>0$ there are $c,C>0$ with $\mathbb P\{N(F;[0,R]^m)>(\nu+\varepsilon)R^m\}\le Ce^{-cR^m}$, $R\ge1$.

> **Corollary 4 (two-sided concentration at the natural speed).** (a) For $F$, $\ell$, $S$ as in Theorem 1: $\mathbb P\{|N(F-\ell;RS)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$; for the upper tail the order $R^m$ is exact, and for the Bargmann–Fock field also for the lower tail. (b) For the ensembles of Theorem 2: $\mathbb P\{|N(f-\ell)-\mathbb EN(f-\ell)|>\varepsilon L^m\}\le Ce^{-cL^m}$. In particular, for Kostlan's ensemble, with $\nu_{BF}(\ell)$ the constant $\nu(\ell)$ of the Bargmann–Fock field, $\mathbb P\{|n^{-m/2}N(f_n-\ell)-\nu_{BF}(\ell)\operatorname{vol}(\mathbb S^m)|>\varepsilon\}\le Ce^{-cn^{m/2}}$, and for random trigonometric polynomials with flat coefficients on a cube, ball or annulus of size $T$, $\mathbb P\{|T^{-m}N(f_T)-\nu(2\pi)^m|>\varepsilon\}\le Ce^{-cT^m}$ (for all $T\ge1$ for which the set of frequencies is not empty). (c) For the fields of Theorem 3: $\mathbb P\{|N(F;[0,R]^m)-\nu R^m|>\varepsilon R^m\}\le Ce^{-cR^m}$, $R\ge1$.

> **Theorem 5 (the cost of $\kappa$ components in a bounded set).** Let $F$ be as in Theorem 1 (for example the Bargmann–Fock field) or as in Theorem 7 below, $\ell\in\mathbb R$, and let $U\subset\mathbb R^m$ be bounded, open and non-empty (for example a ball of radius $1$). There are $C,c,p>0$ such that for all integers $\kappa\ge2$
> $$\exp(-C\kappa^{1+1/m}\log\kappa)\ \le\ \mathbb P\{N(F-\ell;U)\ge\kappa\}\ \le\ C\exp\Big(-c\,\frac{\kappa^{1+1/m}}{(\log\kappa)^p}\Big).$$

> **Theorem 6 (core estimate).** Let $(X,f,\ell)$ be as in Theorem 1, 2, 3 or 7 and let $\kappa_a$ be the number of peaks of $f-\ell$ in the ball of radius $1$ (in natural units) about $a$. For every $\eta>0$ there are $C_0,c,C$ such that, for every finite set $\mathcal C\subset X$ with at most $k_0$ points in each ball of radius $1$ (Theorems 1, 3, 7; the constants depend on $k_0$), $\mathbb P^*\{\sum_{a\in\mathcal C:\kappa_a\ge C_0}\kappa_a\ge\eta|\mathcal C|\}\le Ce^{-c|\mathcal C|}$; in the case of Theorem 2 this holds for large $L$ if $\mathcal C$ is a maximal set of points with mutual distances $\ge1$.

> **Theorem 7 (fields holomorphic in a strip)** is stated in Section 10: the bound of Theorem 1 for $F=q*W$ as in item (25) of the sheet, for example $q=(1+|x|^2)^{-\gamma}$, $\gamma>\frac m2$.

**What is new and what is used.** The passage from Theorem 6 to Theorems 1–3 is already in the repository, with the weaker input; it runs at the speed of the volume in every dimension:
- [E] = `paper/nodal-upper-tail-ensembles/main.tex` (final, passed two independent paper audits): properties (P1)–(P5) of the ensembles (K), (T), (S), and Section 7.4, the proof of its Theorem 1.1 from its Proposition 6.2 (core estimate).
- [BF] = `targets/natural-upper-tail-bf/constructor_A.md` (audited): §11.5 (proof of the upper tail from its Theorem 2(i)), §12 (changes for general $\varrho$ and $\ell$).
- [BL] = `targets/natural-upper-tail-bandlimited/constructor_A.md` (audited): §8.7 and §10, case (R).
- [TU] = `targets/natural-upper-tail-tube/constructor_A.md` (audited): the tools for the bulk of the fields of Section 10.

So the new content is Sections 2–6 and 9, and the verifications in Sections 8 and 10: the core estimate at the speed of the volume.

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemmas 2.1–2.6 (robust count of conditions) | [proved] |
| Lemmas 3.1–3.3, Proposition 3.4 (from peaks to interpolation points) | [proved] |
| Proposition 4.2 (one height class, separated balls) | [proved] |
| Proposition 5.1, Proposition 5.2 (low peaks; Theorem 6 for heights above $e^{-\kappa_1L^q}$) | [proved] |
| Proposition 6.1 (very low peaks, compact cases) | [proved] |
| Theorems 1, 2, 3, 6, Corollary 4 | [proved], given the audited files [E], [BF], [BL] |
| Theorem 5 | [proved] (for the fields of Theorem 7 with the changes (C1)–(C5) of Section 10) |
| Theorem 7 | [proved], given [BF], [TU] |

---

## 1. Conventions

$|\cdot|$ is the Euclidean or Hermitian norm, $|\cdot|_\infty$ the maximum norm; $z\cdot w=\sum z_iw_i$ without conjugation; $B(\rho)$, $\bar B(\rho)$ are the open and closed balls about $0$ in $\mathbb R^m$, $B_{\mathbb C}(\rho)$ the open ball in $\mathbb C^m$. For a linear map $E$ between finite-dimensional Hilbert spaces, $s_1(E)\ge s_2(E)\ge\dots$ are the singular values. $\log$ is the natural logarithm.

A *lattice of constants*: "absolute" constants depend on $m,\ell$ and the constants of the field or ensemble only. The order of the choices is given at the end of Section 5.

---

## 2. How many conditions are imposed at low degree

### 2.1 Trigonometric polynomials

$\mathbb T^M=\mathbb R^M/2\pi\mathbb Z^M$ with normalized Lebesgue measure, $e_\beta(\theta)=e^{i\beta\cdot\theta}$ for $\beta\in\mathbb Z^M$, $\mathcal L_t=\operatorname{span}\{e_\beta:|\beta|_\infty\le t\}$ with the norm $\|\cdot\|$ of $L^2(\mathbb T^M)$. For a finite set $Y\subset\mathbb T^M$ let $N_Y(t,\eta)$ be the number of singular values $\ge\eta$ of the evaluation $\mathcal L_t\to\mathbb C^Y$, $g\mapsto(g(y))_{y\in Y}$ ($\mathbb C^Y$ with the norm $|c|=(\sum|c_y|^2)^{1/2}$). $N_Y$ is non-increasing in $\eta$.

**Lemma 2.1.** Let $t\ge2$ be even and $\eta>0$. Then
$$N_Y\big(\tfrac32t,\ \sqrt2\,(t+1)^{M/2}\eta^2\big)\le4\,(3+2\log t)^M\,N_Y(t,\eta).$$

*Proof.* Let $k=N_Y(t,\eta)$. There is a subspace $I\subset\mathcal L_t$ of codimension at most $k$ with $\sum_Y|g(y)|^2\le\eta^2\|g\|^2$ for $g\in I$ (spanned by the right singular vectors with singular values $<\eta$ and the kernel). Let $I'=I\cap\mathcal L_{t/2}$, $R=\mathcal L_t\ominus I$, $R'=\mathcal L_{t/2}\ominus I'$; $\dim R,\dim R'\le k$.

For $c\in\mathbb C^Y$ let $\phi_c(g)=\sum_yc_yg(y)$ and $\hat\phi_c(\alpha)=\phi_c(e_\alpha)$. Consider the bilinear form $(g,g')\mapsto\phi_c(gg')$ on $\mathcal L_{t/2}\times\mathcal L_t$. The sum of the squares of its matrix elements does not depend on the choice of the two orthonormal bases. In the bases $e_\beta,e_{\beta'}$ it is
$$\sum_{|\beta|_\infty\le t/2,\,|\beta'|_\infty\le t}|\hat\phi_c(\beta+\beta')|^2=\|c\|_w^2:=\sum_{|\alpha|_\infty\le3t/2}w(\alpha)|\hat\phi_c(\alpha)|^2,\qquad w(\alpha)=\prod_{i=1}^M\min\big(t+1,\tfrac32t+1-|\alpha_i|\big),$$
since $w(\alpha)$ is the number of representations $\alpha=\beta+\beta'$. Note $w\ge1$. In orthonormal bases adapted to $\mathcal L_{t/2}=I'\oplus R'$ and $\mathcal L_t=I\oplus R$ we get
$$\|c\|_w^2\le S_1(c)+S_2(c)+S_3(c),\tag{2.1}$$
where $S_1$ is the sum over pairs from $I'\times I$, $S_2$ that over an orthonormal basis of $R'$ and the basis $(e_{\beta'})$ of $\mathcal L_t$, and $S_3$ that over the basis $(e_\beta)$ of $\mathcal L_{t/2}$ and an orthonormal basis of $R$.

*$S_1$.* For $g\in I'$, $g'\in I$: $|\phi_c(gg')|\le|c|\,(\sum_Y|g|^2)^{1/2}(\sum_Y|g'|^2)^{1/2}\le\eta^2|c|\|g\|\|g'\|$. So $S_1(c)\le\dim I'\cdot\eta^4|c|^2\le(t+1)^M\eta^4|c|^2$.

*$S_2$, $S_3$.* Put $\eta'=\sqrt2(t+1)^{M/2}\eta^2$ and let $\Phi\subset\mathbb C^Y$ be a subspace of dimension $\kappa'=N_Y(\frac32t,\eta')$ with $\sum_{|\alpha|_\infty\le3t/2}|\hat\phi_c(\alpha)|^2\ge\eta'^2|c|^2$ for $c\in\Phi$ (the complex conjugates of left singular vectors; the left side is the square of the norm of the functional $\phi_c$ on $\mathcal L_{3t/2}$). Then $\|c\|_w\ge\eta'|c|$ on $\Phi$. Let $c^{(1)},\dots,c^{(\kappa')}$ be an orthonormal basis of $\Phi$ for the norm $\|\cdot\|_w$. For $g\in\mathcal L_{3t/2}$, the sum $\sum_j|\phi_{c^{(j)}}(g)|^2$ is the square of the norm of the functional $c\mapsto\phi_c(g)$ on $(\Phi,\|\cdot\|_w)$; as $\phi_c(g)=\sum_\alpha\hat g(\alpha)\hat\phi_c(\alpha)$, the Cauchy–Schwarz inequality gives
$$\sum_j|\phi_{c^{(j)}}(g)|^2\le\sum_\alpha\frac{|\hat g(\alpha)|^2}{w(\alpha)}.\tag{2.2}$$
Let $g_0\in R'$, $\|g_0\|=1$. Apply (2.2) to $g=g_0e_{\beta'}\in\mathcal L_{3t/2}$ and sum over $|\beta'|_\infty\le t$:
$$\sum_{\beta'}\sum_j|\phi_{c^{(j)}}(g_0e_{\beta'})|^2\le\sum_{|\beta|_\infty\le t/2}|\hat g_0(\beta)|^2\sum_{|\beta'|_\infty\le t}\frac1{w(\beta+\beta')}\le(3+2\log t)^M,$$
because the inner sum is a product over the coordinates, the $i$-th coordinate of $\beta+\beta'$ runs through distinct integers of $[-\frac32t,\frac32t]$, and
$$\sum_{|a|\le3t/2}\frac1{\min(t+1,\frac32t+1-|a|)}\le1+2\sum_{i=1}^t\frac1i\le3+2\log t .$$
Summing over an orthonormal basis of $R'$ we get $\sum_jS_2(c^{(j)})\le k(3+2\log t)^M$. In the same way, with $g_0\in R$, $\beta'\in[-t,t]^M$ in the place of $\beta$ and $|\beta|_\infty\le t/2$ in the place of $\beta'$, $\sum_jS_3(c^{(j)})\le k(3+2\log t)^M$.

Finally $|c^{(j)}|\le1/\eta'$, so $\sum_jS_1(c^{(j)})\le\kappa'(t+1)^M\eta^4/\eta'^2=\kappa'/2$. Summing (2.1) over $j$: $\kappa'\le\frac{\kappa'}2+2k(3+2\log t)^M$. $\square$

*Remark.* For the exact ranks ($\eta\to0$) the lemma says $\operatorname{rank}_{3t/2}\le4(3+2\log t)^M\operatorname{rank}_t$. The exact bound by monomials is $2^M$. What matters is that the lemma needs no lower bound for the non-zero singular values and no general position.

### 2.2 Algebraic polynomials

$\mathcal P_t=\mathcal P_t(\mathbb R^M)$ is the space of complex polynomials on $\mathbb R^M$ of degree at most $t$ in each variable, with the norm $\|p\|=\|p(\cos\theta_1,\dots,\cos\theta_M)\|_{L^2(\mathbb T^M)}$. For a finite $X\subset(-1,1)^M$ let $N_X(t,\eta)$ be the number of singular values $\ge\eta$ of $\mathcal P_t\to\mathbb C^X$, $p\mapsto p|_X$.

**Lemma 2.2.** For even $t\ge2$ and $\eta>0$: $\ N_X\big(\frac32t,\,2^{2M+1}t^{5M/2}\eta^2\big)\le2^{M+2}(3+2\log t)^MN_X(t,\eta)$.

*Proof.* Let $\Theta=\{\theta\in\mathbb T^M:\cos\theta:=(\cos\theta_i)_i\in X\}$; $|\Theta|=2^M|X|$. The sign changes $\theta_i\mapsto-\theta_i$ act on $\mathbb C^\Theta$ and on $\mathcal L_t$. For $A\subset\{1,\dots,M\}$ let $\mathcal L_t^A$ be the space of the $g\in\mathcal L_t$ that are odd in $\theta_i$, $i\in A$, and even in the other variables. $\mathcal L_t$ is the orthogonal sum of these spaces, $\mathbb C^\Theta$ is the orthogonal sum of the corresponding spaces, and the evaluation respects the decomposition. So $N_\Theta(t,\eta)=\sum_AN^A(t,\eta)$, where $N^A$ counts the singular values of $\mathcal L_t^A\to\mathbb C^\Theta$.

$\mathcal L_t^\varnothing=\{p(\cos\theta):p\in\mathcal P_t\}$, and $\sum_\Theta|p(\cos\theta)|^2=2^M\sum_X|p|^2$; so $N^\varnothing(t,2^{M/2}\eta)=N_X(t,\eta)$. An element of $\mathcal L_t^A$ is $g=\prod_{i\in A}\sin\theta_i\cdot p(\cos\theta)$ with $p\in\mathcal P_t$ of degree at most $t-1$ in the variables $i\in A$. In one variable, for $g=\sum_{b=1}^ta_b\sin b\theta$ we have $g/\sin\theta=\sum a_bU_{b-1}(\cos\theta)$ and $\|U_{b-1}(\cos\theta)\|=\sqrt b$, so $\|g/\sin\theta\|\le(\sum|a_b|^2)^{1/2}(\sum_{b\le t}b)^{1/2}\le\sqrt2\,t\|g\|$. Taking tensor products, $\|p(\cos\theta)\|\le(\sqrt2t)^{|A|}\|g\|$. If $\sum_\Theta|g|^2\ge\eta^2\|g\|^2$, then $\sum_\Theta|p(\cos\theta)|^2\ge\sum_\Theta|g|^2\ge\eta^2(\sqrt2t)^{-2M}\|p(\cos\theta)\|^2$. Hence $N^A(t,\eta)\le N^\varnothing(t,(\sqrt2t)^{-M}\eta)$ and
$$N^\varnothing(t,\eta)\le N_\Theta(t,\eta)\le2^MN^\varnothing(t,(\sqrt2t)^{-M}\eta).$$
Put $\eta_1=(2t)^M\eta$, so $(\sqrt2t)^{-M}\eta_1=2^{M/2}\eta$. By Lemma 2.1, $N_\Theta(\frac32t,\sqrt2(t+1)^{M/2}\eta_1^2)\le4(3+2\log t)^MN_\Theta(t,\eta_1)\le2^{M+2}(3+2\log t)^MN_X(t,\eta)$. The left side is at least $N_X(\frac32t,2^{-M/2}\sqrt2(t+1)^{M/2}(2t)^{2M}\eta^2)$, and $2^{-M/2}\sqrt2(t+1)^{M/2}(2t)^{2M}\le2^{2M+1}t^{5M/2}$. $\square$

**Corollary 2.3 (iteration).** Let $l,s\ge1$ be integers, $t=2^ls$, $T=3^ls$, $A\ge0$. If the evaluation $\mathcal P_T\to\mathbb C^X$ has $|X|$ singular values $\ge e^{-A}$, then
$$N_X(t,e^{-A_0})\ge\frac{|X|}{\big[2^{M+2}(3+2\log T)^M\big]^l},\qquad A_0:=2^{-l}A+\tfrac{5M}2\log T+2M+1 .$$

*Proof.* Let $K=\frac{5M}2\log T+2M+1$, $t_i=(\frac32)^it$ (even integers for $i<l$), and $A_{i+1}=2A_i-K$. By Lemma 2.2, $N_X(t_{i+1},e^{-A_{i+1}})\le2^{M+2}(3+2\log T)^MN_X(t_i,e^{-A_i})$, since $2^{2M+1}t_i^{5M/2}\le e^K$. Now $A_l=2^l(A_0-K)+K\ge A$, so $N_X(T,e^{-A_l})=|X|$. $\square$

*The point of the corollary:* passing from the degree $T$ to $(\frac23)^lT$ one keeps a fixed proportion of the conditions (up to powers of $\log T$), and the loss per condition is divided by $2^l$.

**Lemma 2.4 (approximate Lagrange functions).** Let $X\subset(-1,1)^M$ be finite and $L_x\in\mathcal P_T$ ($x\in X$) with $\|L_x\|\le\mathcal M$ and $|L_x(x')-\delta_{xx'}|\le\frac1{2|X|}$ for $x,x'\in X$. Then all $|X|$ singular values of $\mathcal P_T\to\mathbb C^X$ are at least $1/(2|X|^{1/2}\mathcal M)$.

*Proof.* For $c\in\mathbb C^X$ let $p=\sum c_xL_x$. Then $p|_X=c+e$ with $|e|_\infty\le\frac1{2|X|}\sum|c_x|\le\frac{|c|}{2|X|^{1/2}}$, so $|e|\le\frac12|c|$, and $\|p\|\le\mathcal M|X|^{1/2}|c|$. So $|\langle c,p|_X\rangle|\ge\frac12|c|^2\ge\frac{|c|\,\|p\|}{2|X|^{1/2}\mathcal M}$: the adjoint of the evaluation is bounded below by this constant. $\square$

**Lemma 2.5 (selection of points).** Let $\mathcal P'\subset\mathcal P_t$ be a subspace such that $\mathcal P'\to\mathbb C^X$ has at least $k\ge1$ singular values $\ge\eta$. There are $X'\subset X$ with $|X'|=k$ and $\ell_x\in\mathcal P'$ ($x\in X'$) with $\ell_x(x')=\delta_{xx'}$ for $x,x'\in X'$ and $\|\ell_x\|\le|X|^{1/2}/\eta$.

*Proof.* Let $\mathcal S\subset\mathcal P'$ be spanned by right singular vectors of $k$ singular values $\ge\eta$; so $\sum_X|p|^2\ge\eta^2\|p\|^2$ on $\mathcal S$. Let $p_1,\dots,p_k$ be a basis of $\mathcal S$, and choose $X'\subset X$, $|X'|=k$, such that $|\det(p_i(x))_{i\le k,x\in X'}|$ is maximal; it is not $0$, because $\mathcal S\to\mathbb C^X$ is injective. Let $\ell_x\in\mathcal S$ be the Lagrange functions of $X'$. For $y\in X$, $\ell_x(y)$ is the quotient of two such determinants (replace $x$ by $y$), so $|\ell_x(y)|\le1$. Hence $\eta^2\|\ell_x\|^2\le\sum_X|\ell_x|^2\le|X|$. $\square$

**Lemma 2.6 (size of polynomials).** Let $p\in\mathcal P_t(\mathbb R^M)$. (i) $|p(x)|\le(2t+2)^{M/2}\|p\|$ on $[-1,1]^M$, and $|\partial_ip(x)|\le2t(2t+2)^{M/2}\|p\|$ if $|x|_\infty\le\frac12$. (ii) $|p(z)|\le(2t+2)^{M/2}\|p\|\prod_i(1+2|z_i|)^t$ for $z\in\mathbb C^M$.

*Proof.* The functions $\prod_i\sqrt2^{\,\mathbf 1\{\beta_i>0\}}T_{\beta_i}(x_i)$, $0\le\beta_i\le t$, form an orthonormal basis ($T_b$ the Chebyshev polynomials). Use the Cauchy–Schwarz inequality and $|T_b|\le1$ on $[-1,1]$, $|T_b'(x)|=b|U_{b-1}(x)|\le b(1-x^2)^{-1/2}\le2b$ for $|x|\le\frac12$, and $|T_b(\zeta)|\le(|\zeta|+\sqrt{1+|\zeta|^2})^b\le(1+2|\zeta|)^b$. $\square$

---

## 3. From peaks to interpolation points

This section is deterministic. $\rho\ge1$, $\chi(x)=4\rho^2-x\cdot x$.

**Lemma 3.1 (high peaks are few).** Let $u$ be a real $C^1$ function on $B(2\rho)$, $P$ a real polynomial of degree at most $D$, $\tau>0$, $|u-P|\le\tau$ on $B(2\rho)$. Let $y_1,\dots,y_N\in B(2\rho)$ lie in different components of $\{x\in B(2\rho):u(x)\ne0\}$ and $|u(y_i)|>2\tau$. Then $N\le2(D+1)^m$.

*Proof.* If $u(y_i)>2\tau$ then $P(y_i)>\tau$, and the component of $\{P>\tau\}\cap B(2\rho)$ that contains $y_i$ lies in $\{u>0\}$. So these components are different for different $i$; there are at most $(D+1)^m$ of them ([E] Lemma 4.1(i); [BF] Lemma 3.1). The same for $-u$. $\square$

**Lemma 3.2 (points with a prescribed gradient).** Let $u$ be a real $C^\infty$ function on a neighbourhood of $\bar B(2\rho)$, $h\ge0$, and let $y_1,\dots,y_N\in\bar B(\rho)$ be such that the components $W_i\ni y_i$ of $\{x\in B(2\rho):u(x)\ne0\}$ are pairwise disjoint, $|u|\le|u(y_i)|$ on $W_i$ and $|u(y_i)|\ge e^{-2h}$. Put $\varphi=\chi u$, $\delta=\frac38\rho e^{-2h}$, $J_0=\frac14(\delta/2\rho)^m$. There is a Borel set $\Xi\subset\bar B(\delta)$ with $|\Xi|\ge\frac12|\bar B(\delta)|$ such that for every $\xi\in\Xi$ at least $N/2$ of the sets $W_i$ contain a point $x_i$ with
$$\nabla\varphi(x_i)=\xi,\qquad|\det D^2\varphi(x_i)|\ge J_0,\qquad\chi(x_i)\ge\tfrac32\rho^2,\qquad0<|u(x_i)|\le|u(y_i)|.$$

*Proof.* Let $W=W_i$, $y=y_i$, $\sigma=\operatorname{sgn}u(y)$. On $\partial W$ either $|x|=2\rho$ or $u(x)=0$, so $\varphi=0$ on $\partial W$, and $\sigma\varphi>0$ in $W$. Let $|\xi|\le\delta$ and $g(x)=\sigma\varphi(x)-\sigma\xi\cdot(x-y)$ on $\bar W$. As $\chi(y)\ge3\rho^2$, $g(y)\ge3\rho^2|u(y)|\ge3\rho^2e^{-2h}$, and on $\partial W$ $g\le4\rho|\xi|\le\frac32\rho^2e^{-2h}$. So $g$ has its maximum at a point $x\in W$, where $\nabla\varphi(x)=\xi$. Moreover $\chi(x)|u(x)|=\sigma\varphi(x)\ge g(x)-4\rho|\xi|\ge g(y)-\frac32\rho^2e^{-2h}\ge\frac32\rho^2|u(y)|\ge\frac32\rho^2|u(x)|$, and $u(x)\ne0$; so $\chi(x)\ge\frac32\rho^2$.

Let $\Xi_i$ be the set of the $\xi\in\bar B(\delta)$ for which every such $x\in W_i$ has $|\det D^2\varphi(x)|<J_0$. It is contained in the image of $\{x\in W_i:|\det D^2\varphi(x)|<J_0\}$ under $\nabla\varphi$, whose measure is at most $J_0|W_i|\le J_0(2\rho)^m|B(1)|=\frac14|B(\delta)|$ by the area formula; let $\Xi_i'$ be this image intersected with $\bar B(\delta)$ (a Borel set, as an image of an $F_\sigma$ set in $\mathbb R^m$ under a continuous map). For $\Xi=\{\xi\in\bar B(\delta):\#\{i:\xi\in\Xi_i'\}\le N/2\}$ Chebyshev's inequality gives $|\Xi|\ge\frac12|\bar B(\delta)|$. $\square$

*Why the gradient is not taken to be zero:* the peaks themselves may have nearly degenerate Hessians. The random choice of $\xi$ removes this problem at no cost.

**Lemma 3.3 (Lagrange functions).** Let $u$ be holomorphic in a neighbourhood of $\Delta=\{z\in\mathbb C^m:|z|_\infty\le4\rho+1\}$ and real on real points, $|u|\le\mathcal M_u$ on $\Delta$, $\varphi=\chi u$, $\xi\in\mathbb R^m$, and let $X_0\subset B(2\rho)$ be a finite set with $\nabla\varphi=\xi$ and $|\det D^2\varphi|\ge J_0>0$ on $X_0$. For $x\in X_0$ and $|z|_\infty\le4\rho$ put
$$L_x(z)=\frac{\det\mathsf A(z,x)}{\det D^2\varphi(x)},\qquad\mathsf A(z,x)=\int_0^1D^2\varphi(x+s(z-x))\,ds .$$
Then $L_x$ is holomorphic for $|z|_\infty<4\rho$, $L_x(x')=\delta_{xx'}$ for $x,x'\in X_0$, and $|L_x|\le(C\rho^2\mathcal M_u)^m/J_0$ with $C=C(m)$.

*Proof.* $\mathsf A(x,x)=D^2\varphi(x)$. If $x'\in X_0\setminus\{x\}$, then $\mathsf A(x',x)(x'-x)=\nabla\varphi(x')-\nabla\varphi(x)=0$ and $x'\ne x$, so $\det\mathsf A(x',x)=0$. By Cauchy's estimates on polydiscs of radius $1$, $\|D^2\varphi\|\le C\sup_\Delta|\varphi|\le C\rho^2\mathcal M_u$ for $|z|_\infty\le4\rho$. $\square$

**Proposition 3.4 (selection).** Let $C_g\ge1$. There is $C_*=C_*(m,C_g)$, and for every $l\in\mathbb N$ there are $h_*,c_*>0$ depending on $m,C_g,l$, such that the following holds for $h\ge h_*$. Let $1\le\rho\le h$, let $u$ be holomorphic in a neighbourhood of $\Delta$ (as in Lemma 3.3), real on real points, $|u|\le e^{C_gh}$ on $\Delta$. Let $1\le\mathcal K\le h^{C_g}$ and let $y_1,\dots,y_{\mathcal K}\in\bar B(\rho)$ be as in Lemma 3.2, with $e^{-2h}\le|u(y_i)|\le e^{-h}$. Let $\varphi,\delta$ be as there and $k=\lceil c_*\mathcal K(1+\log h)^{-ml}\rceil$. Then for all $\xi$ in a Borel set $\Xi\subset\bar B(\delta)$ with $|\Xi|\ge\frac12|\bar B(\delta)|$ there are distinct $x_1,\dots,x_k\in B(2\rho)$ and $\ell_1,\dots,\ell_k\in\mathcal P_t(\mathbb R^m)$ with
- (i) $\nabla\varphi(x_b)=\xi$, $\det D^2\varphi(x_b)\ne0$, $\chi(x_b)\ge\frac32\rho^2$, $0<|u(x_b)|\le e^{-h}$;
- (ii) $\ell_a(x_b/4\rho)=\delta_{ab}$, $\|\ell_a\|\le e^\Lambda$, where $1\le t\le C_*(\frac23)^lh$ and $\Lambda\le C_*2^{-l}h+C_*\log h$.

*Proof.* Take $\Xi$ from Lemma 3.2 and let $X_0$ be the set of the points obtained there, one for each of at least $\mathcal K/2$ of the disjoint sets $W_i$. By the definition of $J_0$ and $\delta$, $\log\frac1{J_0}=2mh+C(m)$. By Lemma 3.3 $|L_x|\le e^{C_3h}$ for $|z|_\infty<4\rho$, with $C_3=C_3(m,C_g)$. In the variable $\zeta=z/4\rho$, $|\zeta|_\infty<1$, let $L_x=\sum_\alpha b_\alpha\zeta^\alpha$; so $|b_\alpha|\le e^{C_3h}$. Let $T\ge1$ be an integer and $L_x^T=\sum_{|\alpha|_\infty\le T}b_\alpha\zeta^\alpha\in\mathcal P_T$. Then $\|L_x^T\|\le(T+1)^me^{C_3h}$, and at the points $\zeta=x'/4\rho$, $x'\in X_0$, where $|\zeta|_\infty<\frac12$,
$$|L_x^T-L_x|\le e^{C_3h}\sum_{|\alpha|_\infty>T}2^{-|\alpha|}\le m2^{m-1}2^{-T}e^{C_3h}.$$
This is at most $\frac1{2|X_0|}$ if $T\ge C_4h$, $C_4=C_4(m,C_g)$. Let $s=\lceil C_4h/3^l\rceil$, $T=3^ls$, $t=2^ls$; for $h\ge3^l$, $T\le2C_4h$ (we may assume $C_4\ge1$). By Lemma 2.4 all singular values of $\mathcal P_T\to\mathbb C^{X_0/4\rho}$ are at least $e^{-C_6h}$. Corollary 2.3 (with $M=m$) gives $N(t,e^{-A_0})\ge c_*\mathcal K(1+\log h)^{-ml}$ with $A_0\le2^{-l}C_6h+C\log h$; this number is an integer, so it is at least $k$. Apply Lemma 2.5 with $\mathcal P'=\mathcal P_t$. $\square$

---

## 4. One height class in separated balls

### 4.1 The setting

We use the framework of [E] Section 2, for $L\in[1,\infty]$. For $L<\infty$ it describes the ensembles (K), (T), (S) on $X=\mathbb S^m$ or $\mathbb T^m$; for $L=\infty$ we put $X=\mathbb R^m$, $X_{\mathbb C}=\mathbb C^m$, and all restrictions of the type "$\le cL$" are void. $q=2$ (Gaussian type; (K)) or $q=1$ (exponential type; (T), (S)). $d$ is the distance in natural units (for (K): $\sqrt n$ times the geodesic distance in $\mathbb S^m/\{\pm1\}$), $\mathbb B(x,r)=\{y:d(x,y)\le r\}$. $H$ is the Cameron–Martin space of $f$, $H_{\mathbb C}$ its complexification with the norm $\|\cdot\|$. What we use is the following; for large $L$ (if $L<\infty$), with absolute constants $c_1,c_0,A,C_1,C_2$, $\varrho=c_1L$:

- **(P1)** charts $\chi_c:B_{\mathbb C}(\varrho)\to X_{\mathbb C}$ ($c\in X$), holomorphic, injective, real on real points, $\chi_c(0)=c$, $\frac12|s-s'|\le d(\chi_c(s),\chi_c(s'))\le2|s-s'|$ for real $s,s'$; $\mathbb B(c,r)\subset\chi_c(\bar B(2r))$ for $2r<\varrho$, and in the case (K) $\mathbb B(c,r)\subset\chi_c(\bar B(2r))\cup\chi_{-c}(\bar B(2r))$. A set of points with mutual distances $\ge2\tau$ has at most $C(t/\tau)^m$ points in a ball of radius $t\ge\tau$.
- **(P2)** non-negative Hermitian forms $\mathfrak e_c$ with (a) $|g(\chi_c(s))|\le(1+|s|)^me^{A|\operatorname{Im}s|^q}\mathfrak e_c(g)^{1/2}$ for $|s|\le\varrho-1$, for $g\in H_{\mathbb C}$ and almost surely for $g=f$; (b) $\sum_a\mathfrak e_a(g)\le C_1k_0\|g\|^2$ on $H_{\mathbb C}$ for families with at most $k_0$ points in every ball of radius $1$; (c) $\mathbb E\,\mathfrak e_c(f)\le C_1$. In the case (K), $\mathfrak e_{-c}=\mathfrak e_c$.
- **(P3)** for $1\le r\le c_0L$ a holomorphic $w=w_{c,r}$ on $B_{\mathbb C}(\varrho)$ and a linear map $Q\mapsto\mathcal W_{c,r}[Q]\in H_{\mathbb C}$ on the polynomials of degree at most $3r^q$, with $\mathcal W_{c,r}[Q]\circ\chi_c=wQ$, $|w|\ge e^{-C_2r^q}$ on $B_{\mathbb C}(12r)$, $\|\mathcal W_{c,r}[Q]\|\le e^{C_2r^q}|Q|_r$ where $|Q|_r=\sup_{B_{\mathbb C}(r)}|Q|$, and: for every $\vartheta\ge1$ there is $\gamma(\vartheta)<\infty$ with $|\mathcal W_{c,r}[Q](\chi_{c'}(s))|\le e^{(C_2-\vartheta)r^q}D^{-2m}|Q|_r$ for $|s|<12r$ whenever $D=d(c,c')\ge\gamma(\vartheta)\,2r$.
- **(P0)** almost surely $\ell$ is a regular value of $f$, and there is a set $\mathcal P$ of *peaks* $p$: critical points of $f$ with $f(p)\ne\ell$, different peaks lie in different components of $\{f\ne\ell\}$, and $|f-\ell|\le|f(p)-\ell|$ on the component that contains $p$. $\mathcal P$ is locally finite.

For (K), (T), (S) this is [E] Sections 2, 3 and 4 (first paragraph); the peaks are chosen one in every nodal domain. For $L=\infty$ see Section 8. We always exclude the null sets in (P0), (P2). The *height* of a peak is $\log(1/|f(p)-\ell|)$.

**Lemma 4.1.** (i) There is an absolute $\theta_0>0$ with $\mathbb E\exp\big(\frac{\theta_0}{k_0}\sum_{a\in\mathcal C}\mathfrak e_a(f)\big)\le e^{C|\mathcal C|}$ for every finite $\mathcal C\subset X$ with at most $k_0$ points in every ball of radius $1$. (ii) Let $c\in X$, $h\ge1$, $\rho\ge1$, $\rho^q\le9h$, $4\rho\le\varrho-1$. The number of the peaks of height at most $2h$ in $\chi_c(\bar B(\rho))$ is at most $C(h+\log^+\mathfrak e_c(f))^m$.

*Proof.* (i) The quadratic form $\sum_{\mathcal C}\mathfrak e_a$ on $H$ has eigenvalues $\beta_i\in[0,C_1k_0]$ with $\sum\beta_i=\mathbb E\sum\mathfrak e_a(f)\le C_1|\mathcal C|$, and $\mathbb Ee^{\theta\sum\beta_i\xi_i^2}=\prod(1-2\theta\beta_i)^{-1/2}\le e^{2\theta\sum\beta_i}$ if $\theta\le1/(4C_1k_0)$ ([E] Lemma 2.1). (ii) Let $u=f\circ\chi_c-\ell$. By (P2)(a), $|u|\le e^{Ch}(1+\mathfrak e_c(f)^{1/2})$ for $|s|\le4\rho$. So the Taylor polynomial of $u$ at $0$ of degree $D$ differs from $u$ on $B(2\rho)$ by at most $2^{-D}e^{Ch}(1+\mathfrak e_c(f)^{1/2})$ (Cauchy's estimates on complex lines), which is $<\frac12e^{-2h}$ for $D=\lceil C(h+\log^+\mathfrak e_c(f))\rceil$. Lemma 3.1. $\square$

### 4.2 The estimate

For $h\ge1$ let $r_h=(ah)^{1/q}$ with an absolute $a\in(0,1]$ fixed below, and let $h_{\max}=\kappa_1L^q$ with an absolute $\kappa_1>0$ such that, for large $L$, $h\le h_{\max}$ implies $r_h\le c_0L$ and $\sqrt m(12r_h+1)\le\varrho-1$ ($h_{\max}=\infty$ if $L=\infty$). Let $\kappa_0=1/(8m)$.

**Proposition 4.2.** There are absolute constants $a\in(0,1]$, $L_1,h_1,p<\infty$, $c_2>0$ such that the following holds for $h_1\le h\le h_{\max}$, and large $L$ if $L<\infty$. Let $c_i\in X$ ($i\in I$, $I$ finite) with $d(c_i,c_j)\ge L_1r_h$ for $i\ne j$, and let $\mathcal K_i\ge1$ be integers. Let $\mathcal E$ be the event that for every $i\in I$: $\mathfrak e_{c_i}(f)\le e^{2\kappa_0h}$, and $\mathbb B(c_i,r_h+1)$ contains at least $\mathcal K_i$ peaks $p$ with $e^{-2h}\le|f(p)-\ell|\le e^{-h}$. Then
$$\mathbb P^*(\mathcal E)\le\prod_{i\in I}\exp\Big(-\frac{c_2h}{(1+\log h)^p}\,\mathcal K_i\Big).$$

*Proof.* Write $r=r_h$, $\rho=3r$; let $h_1$ be so large that $r\ge2$.

**Step 1 (constants).** Let $\varepsilon_1=\frac1{64(m+1)}$. On $\{|s|_\infty\le4\rho+1\}$ we have $|s|\le\sqrt m(12r+1)$, so by (P2)(a), if $\mathfrak e_c(f)\le e^{2\kappa_0h}$,
$$|f\circ\chi_c-\ell|\le e^{C_gh}\ \text{ on }\{|s|_\infty\le4\rho+1\},\qquad|f\circ\chi_c-\ell|\le h^Ce^{\kappa_0h}\ \text{ on }\{|s|\le6r+1,|\operatorname{Im}s|\le1\},\tag{4.1}$$
where $C_g$ is absolute and does not depend on $a\in(0,1]$, because $r^q=ah\le h$. We take $C_g\ge m+1$. Let $C_*=C_*(m,C_g)$ be the constant of Proposition 3.4. The numbers $a$, then $l\in\mathbb N$ and $\vartheta$ are chosen in Step 3; $L_1=2\gamma(\vartheta)$; $p=ml$.

**Step 2 (points).** In the case (K) at least half of the peaks in $\mathbb B(c_i,r+1)$ lie in one of the two sets $\chi_{\pm c_i}(\bar B(2r+2))$. So $\mathcal E$ is contained in the union of at most $2^{|I|}$ events $\mathcal E_\varsigma$, in which signs are fixed; replacing $c_i$ by $-c_i$ if necessary we may assume that on $\mathcal E_\varsigma$ the set $\chi_{c_i}(\bar B(\rho))$ contains at least $\mathcal K_i'=\lceil\mathcal K_i/2\rceil$ of these peaks for every $i$ ($2r+2\le3r$). In the other cases the same holds without signs. By Lemma 4.1(ii) $\mathcal E_\varsigma$ is empty if some $\mathcal K_i'>h^{m+1}$ ($h\ge h_1$); so let $\mathcal K_i'\le h^{m+1}$. Put
$$u_i=f\circ\chi_{c_i}-\ell,\quad\chi(s)=4\rho^2-s\cdot s,\quad\varphi_i=\chi u_i,\quad k_i=\lceil c_*\mathcal K_i'(1+\log h)^{-ml}\rceil,\quad\delta=\tfrac38\rho e^{-2h}.$$
On $\mathcal E_\varsigma$, Proposition 3.4 applies to $u_i$ and to $\mathcal K_i'$ of the peaks, by (P0) and (4.1) (note $1\le\rho=3(ah)^{1/q}\le h$, as $a\le\frac13$). So there are Borel sets $\Xi_i\subset\bar B(\delta)$ (depending on $f$) of at least half of the measure, such that for $\xi=(\xi_i)\in\prod\Xi_i$ there are points $x_{i,1},\dots,x_{i,k_i}\in B(6r)$ and polynomials $\ell_{i,b}\in\mathcal P_t$ with the properties (i), (ii) of the proposition, for $u=u_i$ and the gradient $\xi_i$.

**Step 3 (joint density).** *Claim: for suitable $a,l,\vartheta$ and $h\ge h_1$, if for every $i$ the distinct points $x_{i,1},\dots,x_{i,k_i}\in B(6r)$ have property (ii) of Proposition 3.4, then the Gaussian vector $(u_i(x_{i,b}),\nabla u_i(x_{i,b}))_{i,b}$ has a density that is everywhere at most $\prod_ie^{k_ih/32}$.*

Let $x=x_{i,b}$, $\lambda(s)=\ell_{i,b}(s/4\rho)=\ell_{i,b}(s/12r)$, $w=w_{c_i,r}$, and
$$Q_0(s)=\frac{\lambda(s)^2}{w(x)}\big(1-v\cdot(s-x)\big),\quad v=\frac{\nabla w(x)}{w(x)}+2\nabla\lambda(x),\qquad Q_\nu(s)=\frac{\lambda(s)^2}{w(x)}(s-x)_\nu\ (1\le\nu\le m).$$
Their degree is at most $2mt+1$, and we require $2mC_*(\frac23)^l\le a$, so that $2mt+1\le3ah=3r^q$ for $h\ge h_1$. Let $G_{i,b,\nu}=\mathcal W_{c_i,r}[Q_\nu]\in H_{\mathbb C}$. Since $G_{i,b,\nu}\circ\chi_{c_i}=wQ_\nu$ and $\lambda$ vanishes at the points $x_{i,b'}$, $b'\ne b$, and $\lambda(x)=1$, the values and gradients of $G_{i,b,\nu}\circ\chi_{c_i}$ at $x_{i,1},\dots,x_{i,k_i}$ are zero, except that at $x$ the value is $1$ and the gradient $0$ for $\nu=0$, and the value is $0$ and the gradient $e_\nu$ for $\nu\ge1$.

*Norms.* $|w(x)|\ge e^{-C_2ah}$. By (P3) for $Q=1$ and (P2)(a), (b), $|w|\le h^Ce^{Cah}$ on $B_{\mathbb C}(12r)$, so $|\nabla w(x)|\le h^Ce^{Cah}$. By Lemma 2.6, $|\lambda|\le(2t+2)^{m/2}e^{\Lambda+mt}$ on $B_{\mathbb C}(r)$ and $|\nabla\lambda(x)|\le Ct^{m/2+1}e^\Lambda$. So $|Q_\nu|_r\le\exp(Cah+3\Lambda+2mt+C\log h)$ and
$$\|G_{i,b,\nu}\|,\ |Q_\nu|_r\ \le\exp(C_7ah+3\Lambda+2mt+C\log h),$$
where $C_7$ is absolute and does not depend on $a$ and $l$. We choose first $a\le\frac13$ with $C_7a\le\frac{\varepsilon_1}2$, then $l$ with $3C_*2^{-l}+2mC_*(\frac23)^l\le\frac{\varepsilon_1}4$ and $2mC_*(\frac23)^l\le a$. Then both numbers are at most $e^{\varepsilon_1h}$ for $h\ge h_1$.

*Other balls.* Let $j\ne i$, $D=d(c_i,c_j)\ge L_1r=2\gamma(\vartheta)r$. By (P3), $|G_{i,b,\nu}\circ\chi_{c_j}|\le e^{(C_2-\vartheta)ah+\varepsilon_1h}D^{-2m}$ on $B_{\mathbb C}(12r)$. We choose $\vartheta=C_2+3/a$. By Cauchy's estimates the values and gradients at the points $x_{j,b'}\in B(6r)$ are at most $Ce^{-2h}D^{-2m}$.

*Determinant.* Let $\mathsf u_\beta$, $\beta=(j,b',\nu')$, be the functionals $g\mapsto g\circ\chi_{c_j}(x_{j,b'})$ and $g\mapsto\partial_{\nu'}(g\circ\chi_{c_j})(x_{j,b'})$ on $H$; there are $\mathsf n=(m+1)\sum k_i$ of them. The matrix $(\mathsf u_\beta(G_{\beta'}))$ is $I+E$, where $E$ has zero blocks on the diagonal $i=j$, and by the last paragraph, $k_i\le h^{m+1}$ and $\sum_{j\ne i}d(c_i,c_j)^{-2m}\le C$ (packing), all row and column sums of $|E|$ are at most $Ch^{m+1}e^{-2h}\le\frac12$. So $|\det(I+E)|\ge2^{-\mathsf n}$. With the Riesz representers $v_\beta\in H$ of $\mathsf u_\beta$, the covariance matrix of $(\mathsf u_\beta(f))$ is the Gram matrix of the $v_\beta$, and by the Cauchy–Schwarz inequality in the exterior power and Hadamard's inequality
$$4^{-\mathsf n}\le|\det(\langle G_{\beta'},v_\beta\rangle)|^2\le\det(\langle v_\beta,v_{\beta'}\rangle)\prod\|G_\beta\|^2\le\det\operatorname{Cov}\cdot e^{2\varepsilon_1h\mathsf n}.$$
So the density is at most $(2\pi)^{-\mathsf n/2}(\det\operatorname{Cov})^{-1/2}\le2^{\mathsf n}e^{\varepsilon_1h\mathsf n}\le\prod e^{k_ih/32}$ for $h\ge h_1$, as $(m+1)\varepsilon_1=\frac1{64}$.

**Step 4 (Kac–Rice).** Let $K=\sum k_i$. For $x=(x_{i,b})\in\prod_iB(6r)^{k_i}$ with $x_{i,b}\ne x_{i,b'}$ for $b\neq b'$ let $\mathcal D(x)\in(0,\infty]$ be the maximum of the density of $(u_i(x_{i,b}),\nabla u_i(x_{i,b}))_{i,b}$; it is a continuous function of $x$, being a power of a Gram determinant. Let $\mathcal U$ be the open set of these $x$ with $\chi(x_{i,b})>\rho^2$ for all $i,b$ and $\mathcal D(x)<2\prod e^{k_ih/32}$. For fixed $\xi=(\xi_i)$ let $\Psi_\xi(x)=(\nabla\varphi_i(x_{i,b})-\xi_i)_{i,b}$, and let $\mathcal N_\xi$ be the number of $x\in\mathcal U$ with
$$\Psi_\xi(x)=0,\qquad0<|u_i(x_{i,b})|<2e^{-h},\qquad0<|\det D\Psi_\xi(x)|<J:=2(h^{C_8}e^{m\kappa_0h})^K .$$
By (4.1) and Cauchy's estimates $|\det D^2\varphi_i|\le h^{C_8}e^{m\kappa_0h}$ on $B(6r)$ on the event $\mathcal E_\varsigma$, and $\det D\Psi_\xi=\prod\det D^2\varphi_i(x_{i,b})$. So by Steps 2 and 3, on $\mathcal E_\varsigma$ we have $\mathcal N_\xi\ge1$ for all $\xi\in\prod\Xi_i$.

Around every zero counted by $\mathcal N_\xi$, $\Psi_\xi$ is a local diffeomorphism; so by the area formula, with $|\mathsf B_\epsilon|$ the volume of the ball of radius $\epsilon$ in $\mathbb R^{mK}$,
$$\mathcal N_\xi\le\liminf_{\epsilon=1/i\to0}\mathcal R_\epsilon(f,\xi),\qquad\mathcal R_\epsilon(f,\xi)=\frac J{|\mathsf B_\epsilon|}\int_{\mathcal U}\mathbf 1\{|\Psi_\xi(x)|<\epsilon,\ |u_i(x_{i,b})|<2e^{-h}\ \forall i,b\}\,dx .$$
$\mathcal R_\epsilon$ is measurable in $(f,\xi)$. Since $\nabla\varphi_i=\chi\nabla u_i+u_i\nabla\chi$ and $\chi>\rho^2\ge1$ on $\mathcal U$, the density of $(\nabla\varphi_i(x_{i,b}),u_i(x_{i,b}))_{i,b}$ is at most $\mathcal D(x)$. Hence for every $\xi$
$$\mathbb E\,\mathcal R_\epsilon(f,\xi)\le J\,|B(6r)|^K\,(4e^{-h})^K\cdot2\prod e^{k_ih/32}\le4\prod_i\exp\big(-k_i(h-\tfrac h{32}-m\kappa_0h-C\log h)\big)\le4\prod_ie^{-k_ih/2},$$
as $m\kappa_0=\frac18$. Now let $\xi_i$ be uniformly distributed in $\bar B(\delta)$ and independent of each other and of $f$. On $\mathcal E_\varsigma$ the conditional mean over $\xi$ of $\liminf\mathcal R_\epsilon(f,\xi)$ is at least the probability of $\prod\Xi_i$, which is at least $2^{-|I|}$. So by Markov's inequality and Fatou's lemma $\mathbb P^*(\mathcal E_\varsigma)\le2^{|I|}\cdot4\prod e^{-k_ih/2}$, and
$$\mathbb P^*(\mathcal E)\le4\cdot4^{|I|}\prod_ie^{-k_ih/2}\le\prod_ie^{-k_ih/4}\qquad(h\ge h_1).$$
Finally $k_i\ge\frac{c_*}2\mathcal K_i(1+\log h)^{-ml}$. $\square$

---

## 5. All height classes

### 5.1 Low peaks

**Proposition 5.1.** Let $k_0\in\mathbb N$, $\eta\in(0,1]$. There are $h_0,C$, depending on $k_0,\eta$ and absolute constants, such that for every finite non-empty $\mathcal C\subset X$ with at most $k_0$ points in every ball of radius $1$ (and for $L\ge L_0(\eta)$, if $L<\infty$)
$$\mathbb P^*\Big\{\#\Big(\mathcal P\cap\bigcup_{a\in\mathcal C}\mathbb B(a,1)\cap\{e^{-h_{\max}}\le|f-\ell|\le e^{-h_0}\}\Big)>\eta|\mathcal C|\Big\}\le Ce^{-|\mathcal C|}.$$

*Proof.* Let $h_j=2^jh_0$, for the $j\ge0$ with $h_j\le h_{\max}$. Every peak in question has $e^{-2h_j}\le|f(p)-\ell|\le e^{-h_j}$ for one of these $j$ ("class $h_j$"). Let $\eta_h=\eta h^{-1/2}$; for $h_0\ge49$, $2\sum_j\eta_{h_j}\le2\eta h_0^{-1/2}/(1-2^{-1/2})\le\eta$. We show that for $h_0=h_0(\eta)$ large and every $h=h_j$ the number of the peaks of class $h$ is at most $2\eta_h|\mathcal C|$ outside an event of outer probability at most $P_1e^{-h^{1/4}|\mathcal C|}+e^{-h|\mathcal C|}$, with an absolute $P_1$. Summing over $j$ gives the claim.

Let $r=r_h>2$, and let $\mathcal C_h\subset\mathcal C$ be maximal with mutual distances at least $r$. For $a\in\mathcal C$ there is $c\in\mathcal C_h$ with $d(a,c)<r$, so $\mathbb B(a,1)\subset\mathbb B(c,r+1)$. Assign every peak of class $h$ in $\bigcup\mathbb B(a,1)$ to one $c\in\mathcal C_h$ with $p\in\mathbb B(c,r+1)$, and let $\mathsf X_c$ be the number of the peaks assigned to $c$.

*Large energies.* By Lemma 4.1(ii) (with $\rho=3r$, for the charts at $c$ and, in the case (K), at $-c$), $\mathsf X_c\le C(h+\log^+\mathfrak e_c(f))^m$. If $\mathfrak e_c(f)>e^{2\kappa_0h}$, this is at most $\mathfrak e_c(f)^{1/2}\le e^{-\kappa_0h}\mathfrak e_c(f)$ for $h\ge h_0$. By Lemma 4.1(i) for $\mathcal C_h$ (one point in each ball of radius $1$, since $r>2$)
$$\mathbb P^*\Big\{\sum_{c:\,\mathfrak e_c(f)>e^{2\kappa_0h}}\mathsf X_c\ge\eta_h|\mathcal C|\Big\}\le\mathbb P\Big\{\sum_{\mathcal C_h}\mathfrak e_c(f)\ge e^{\kappa_0h}\eta_h|\mathcal C|\Big\}\le\exp\big(-\theta_0e^{\kappa_0h}\eta_h|\mathcal C|+C|\mathcal C|\big)\le e^{-h|\mathcal C|}$$
for $h\ge h_0(\eta)$.

*Moderate energies.* Let $\mathsf X_c'=\mathsf X_c$ if $\mathfrak e_c(f)\le e^{2\kappa_0h}$ and $\mathsf X_c'=0$ otherwise. By packing, every ball of radius $L_1r$ contains at most $P_1$ points of $\mathcal C_h$, $P_1$ absolute. So $\mathcal C_h$ is the union of $P_1$ sets $\mathcal C_h^{(\iota)}$ in each of which the mutual distances are at least $L_1r$. Let $\theta=\frac{c_2h}{2(1+\log h)^p}$, which is $\ge1$ for $h\ge h_0$. Proposition 4.2, applied to subsets of $\mathcal C_h^{(\iota)}$, gives $\mathbb P^*\{\mathsf X'_c\ge\mathcal K_c\ \forall c\in\mathcal B\}\le\prod_{\mathcal B}e^{-2\theta\mathcal K_c}$ for $\mathcal B\subset\mathcal C_h^{(\iota)}$ and integers $\mathcal K_c\ge1$. As $e^{\theta\mathsf X}\le1+\sum_{\mathcal K\ge1}\mathbf 1\{\mathsf X\ge\mathcal K\}e^{\theta\mathcal K}$ for an integer $\mathsf X\ge0$, expanding the product and using the subadditivity of the outer expectation,
$$\mathbb E^*\exp\Big(\theta\sum_{\mathcal C_h^{(\iota)}}\mathsf X_c'\Big)\le\sum_{\mathcal B\subset\mathcal C_h^{(\iota)}}\ \sum_{(\mathcal K_c)}\ \prod_{c\in\mathcal B}e^{\theta\mathcal K_c-2\theta\mathcal K_c}=\Big(1+\sum_{\mathcal K\ge1}e^{-\theta\mathcal K}\Big)^{|\mathcal C_h^{(\iota)}|}\le e^{2e^{-\theta}|\mathcal C|}.$$
So $\mathbb P^*\{\sum_{\mathcal C_h^{(\iota)}}\mathsf X_c'\ge\eta_h|\mathcal C|/P_1\}\le\exp\big(-(\theta\eta_h/P_1-2e^{-\theta})|\mathcal C|\big)$. Here $\theta\eta_h=\frac{c_2\eta}2h^{1/2}(1+\log h)^{-p}$, so the exponent is at most $-h^{1/4}|\mathcal C|$ for $h\ge h_0(\eta)$. Sum over $\iota$. $\square$

*This is the place where the exponent $1+\frac1m$ is used.* The cost of one peak of class $h$ is $h$ up to logarithms, so the density of these peaks may be as small as $h^{-1/2}$ and the cost of an excess is still much larger than the volume. No greedy selection of overloaded balls is needed.

### 5.2 From low peaks to the core estimate

Let $\kappa_a=\#(\mathcal P\cap\mathbb B(a,1))$.

**Proposition 5.2.** Let $k_0\in\mathbb N$, $\eta\in(0,1]$. There are $C_0,C$, depending on $k_0,\eta$ and absolute constants, such that for every $\mathcal C$ as in Proposition 5.1 (and $L\ge L_0(\eta)$, if $L<\infty$)
$$\sum_{a\in\mathcal C:\ \kappa_a\ge C_0}\kappa_a\ \le\ \eta|\mathcal C|+2k_0\,\#\{p\in\mathcal P:|f(p)-\ell|<e^{-h_{\max}}\}$$
outside an event of outer probability at most $Ce^{-|\mathcal C|}$. (For $L=\infty$ the last term is $0$.)

*Proof.* A point lies in at most $k_0$ of the balls $\mathbb B(a,1)$, $a\in\mathcal C$. Let $h_0$ be the constant of Proposition 5.1 for $\eta/(4k_0)$, enlarged if necessary. Let $\kappa_a^{\rm hi}$ and $\kappa_a^{\rm lo}$ be the numbers of the peaks in $\mathbb B(a,1)$ with $|f(p)-\ell|>e^{-h_0}$ and $\le e^{-h_0}$. By Lemma 4.1(ii) with $\rho=2$, $\kappa_a^{\rm hi}\le C_{10}(h_0+\log^+\mathfrak e_a(f))^m$, $C_{10}$ absolute. Let $C_0=2C_{10}(3h_0)^m$ and $\kappa_a\ge C_0$. Either $\kappa_a\le2\kappa_a^{\rm lo}$, or $\kappa_a<2\kappa_a^{\rm hi}$. In the second case $C_{10}(h_0+\log^+\mathfrak e_a(f))^m>\frac12C_0$ gives $\log\mathfrak e_a(f)>2h_0$, and then $\kappa_a\le2C_{10}(2\log\mathfrak e_a(f))^m\le\mathfrak e_a(f)^{1/2}\le e^{-h_0}\mathfrak e_a(f)$ if $h_0$ is large. So
$$\sum_{\kappa_a\ge C_0}\kappa_a\le2\sum_{\mathcal C}\kappa_a^{\rm lo}+e^{-h_0}\sum_{\mathcal C}\mathfrak e_a(f).$$
The first sum is at most $k_0$ times the number of the peaks in $\bigcup\mathbb B(a,1)$ with $|f(p)-\ell|\le e^{-h_0}$; use Proposition 5.1. By Lemma 4.1(i) the second term exceeds $\frac\eta2|\mathcal C|$ with probability at most $\exp(-\frac{\theta_0}{2k_0}e^{h_0}\eta|\mathcal C|+C|\mathcal C|)\le e^{-|\mathcal C|}$ for $h_0=h_0(\eta,k_0)$ large. $\square$

For $L=\infty$ this is Theorem 6.

**Order of the choices.** $\varepsilon_1,\kappa_0$; the constants of (P1)–(P3); $C_g$; $C_*$; $C_7$; $a$; $l$; $\vartheta$, $L_1$, $p$, $\kappa_1$; $c_*,h_1,c_2,P_1$ — all absolute. Then $\eta,k_0$; $h_0$; $C_0$; $L_0$.

---

## 6. Very low peaks on compact manifolds

For $L<\infty$ the windows of (P3) exist only for $r\le c_0L$, so Proposition 4.2 covers heights up to $h_{\max}=\kappa_1L^q$. Peaks of larger height are treated with exact algebra: the functions of the ensembles are polynomials of degree $O(L^q)$.

**Proposition 6.1.** Let $f$ be one of the ensembles (K), (T), (S), $\ell\in\mathbb R$, $V=v(X)$ ($\asymp L^m$). For every $\eta\in(0,1]$ and $L\ge L_0(\eta)$: $\ \mathbb P^*\{\#\{p\in\mathcal P:|f(p)-\ell|<e^{-\kappa_1L^q}\}>\eta V\}\le Ce^{-V}$.

*Proof.* **6.1 Algebraic coordinates.** In the cases (K), (S) let $M=m+1$ and $X=\mathbb S^m\subset\mathbb R^M$. For $c\in X$ choose orthonormal coordinates $(x_0,x_1,\dots,x_m)$ of $\mathbb R^{m+1}$ with $c=(1,0,\dots,0)$, and put
$$v=(x_1,\dots,x_m),\qquad\mathsf D_a=x_0\partial_{x_a}-x_a\partial_{x_0}\ (1\le a\le m),\qquad\mathsf E(x)=|x|^2-1 .$$
In the case (T) let $M=2m$, $X=\{(x_a,y_a)_{a\le m}\in\mathbb R^{2m}:x_a^2+y_a^2=1\}$, $x_a=\cos(\theta_a-c_a)$, $y_a=\sin(\theta_a-c_a)$, and $v=(y_1,\dots,y_m)$, $\mathsf D_a=x_a\partial_{y_a}-y_a\partial_{x_a}$, $\mathsf E_a=x_a^2+y_a^2-1$. In all cases $v$ is a coordinate system on the neighbourhood $X^+(c)$ of $c$ where $x_0>0$ (all $x_a>0$), with $|v|<1$ resp. $|v|_\infty<1$; the $\mathsf D_a$ are vector fields with polynomial coefficients tangent to $X$; and for functions on $X^+(c)$
$$\mathsf D_a=\mathsf x_a\frac{\partial}{\partial v_a},\qquad\mathsf x_a=x_0\ \text{((K), (S))},\quad\mathsf x_a=x_a\ \text{((T))},\tag{6.1}$$
because $\mathsf D_av_b=\mathsf x_a\delta_{ab}$. Fix $\rho_1=\frac1{10}$, and let $X_1(c)=\{x\in X^+(c):|v|\le\rho_1\}$, $X_2(c)=\{x\in X^+(c):|v|<2\rho_1\}$; on $X_2(c)$, $\mathsf x_a\ge\frac45$. Finitely many of the sets $X_1(c)$ cover $X$; let their number be $P_2$.

$f$ is the restriction to $X$ of a real polynomial $P$ on $\mathbb R^M$ of degree at most $n$, $n\le C_{11}L^q$: for (K) $P=f$ and $n=L^2$; for (S) $P=\sum_jP_j$ with the homogeneous harmonic polynomials $P_j$ that extend the components of $f$ in $\mathcal H_j$; for (T) replace $e^{\pm i(\theta_a-c_a)}$ by $x_a\pm iy_a$, so the degree is at most $\sqrt m\Lambda_0T$. We have
$$|P(z)|\le e^{CL^q}\sup_X|f|\qquad(z\in\mathbb C^M,\ |z|\le4\sqrt M+4).\tag{6.2}$$
For (T): the Fourier coefficients are at most $\sup_X|f|$. For (K), (S): $\sup_X|P_j|\le(\dim\mathcal H_j/\operatorname{vol}\mathbb S^m)^{1/2}\|f\|_{L^2(\mathrm{vol})}$; and if a homogeneous polynomial of degree $j$ is bounded by $1$ on $\mathbb S^m$ and $|x|,|y|\le R'$, then $s\mapsto P_j(x+sy)$ is bounded by $(2R')^j$ on $[-1,1]$, hence by $(2R')^j(1+\sqrt2)^j$ at $s=i$.

**6.2 One class, one region.** Let $h\ge\kappa_1L^q$, $1\le\mathcal K\le C_3L^{qm}$, $c\in X$, and let $\mathcal E'$ be the event that $\mathfrak e_a(f)\le e^{2\kappa_0h}$ for all $a$ in a fixed maximal set of points of $X$ with mutual distances $\ge1$, and that $X_1(c)$ contains at least $\mathcal K$ peaks with $e^{-2h}\le|f(p)-\ell|\le e^{-h}$. *Claim: there are absolute $c_3,p'>0$ with $\mathbb P^*(\mathcal E')\le\exp(-c_3\mathcal Kh(1+\log h)^{-p'})$ for large $L$.*

On $\mathcal E'$, $\sup_X|f|\le Ce^{\kappa_0h}$, and the derivatives of $f$ of order at most $2$ in the coordinates $v$ on $X_2(c)$ are at most $L^Ce^{\kappa_0h}$, by (P2)(a) and Cauchy's estimates. Let $\hat u(v)=f-\ell$ in the coordinates $v$, $|v|<2\rho_1$, and $\chi(v)=4\rho_1^2-|v|^2$, $\hat\varphi=\chi\hat u$. Lemma 3.2 and its proof hold for $\rho=\rho_1$ (the assumption $\rho\ge1$ was not used there). So with $\delta=\frac38\rho_1e^{-2h}$, for $\xi$ in a set of at least half of the measure of $\bar B(\delta)$, there is a set $X_0\subset X_2(c)$ of at least $\mathcal K/2$ points at which
$$\nabla_v\hat\varphi=\xi,\quad|\det D_v^2\hat\varphi|\ge J_0=\tfrac14(\tfrac3{16}e^{-2h})^m,\quad\chi\ge\tfrac32\rho_1^2,\quad0<|\hat u|\le e^{-h}.\tag{6.3}$$

*Exact Lagrange functions.* $\chi$ is the restriction of the polynomial $4\rho_1^2-|v|^2$. By (6.1) the points of $X_0$ are zeros of the polynomials
$$\mathsf g_a=\mathsf D_a\big[(4\rho_1^2-|v|^2)(P-\ell)\big]-\xi_a\mathsf x_a\qquad(1\le a\le m)$$
on $\mathbb R^M$, and of the polynomials $\mathsf E$ (resp. $\mathsf E_1,\dots,\mathsf E_m$) that define $X$. Let $\mathsf G:\mathbb R^M\to\mathbb R^M$ be the map with these $M$ components, of degree at most $n+2$. We compute $\det D\mathsf G$ at $x\in X_0$. Along $X$, $\mathsf g_a=\mathsf x_a(\partial_{v_a}\hat\varphi-\xi_a)$, so at $x$, by (6.1), $\mathsf D_b\mathsf g_a=\mathsf x_a\mathsf x_b\,\partial^2_{v_av_b}\hat\varphi$. In the cases (K), (S) let $\mathsf N=x$ (the position vector); $D\mathsf E(\mathsf N)=2$, $D\mathsf E(\mathsf D_b)=0$, and $|\det(\mathsf N,\mathsf D_1,\dots,\mathsf D_m)|=x_0^{m-1}$. In the case (T) let $\mathsf N_a=x_a\partial_{x_a}+y_a\partial_{y_a}$; $D\mathsf E_a(\mathsf N_b)=2\delta_{ab}$, $D\mathsf E_a(\mathsf D_b)=0$, and $|\det(\mathsf N,\mathsf D)|=1$. Therefore
$$|\det D\mathsf G(x)|=2x_0^{m+1}|\det D_v^2\hat\varphi(x)|\quad\text{resp.}\quad2^m\prod_ax_a^2\,|\det D_v^2\hat\varphi(x)|,\qquad\text{so}\quad|\det D\mathsf G(x)|\ge c\,J_0.\tag{6.4}$$
As in Lemma 3.3, for $x\in X_0$ the polynomial
$$L_x(z)=\frac{\det\int_0^1D\mathsf G(x+s(z-x))ds}{\det D\mathsf G(x)},\qquad z\in\mathbb R^M,$$
satisfies $L_x(x')=\delta_{xx'}$ on $X_0$, because $\mathsf G=0$ on $X_0$. Its degree is at most $M(n+2)$. By (6.2), $|L_x|\le e^{C_{12}h}$ for $|z|_\infty\le2$, with an absolute $C_{12}$, since $L^q\le h/\kappa_1$.

*Few degrees.* In the variable $\zeta=z/2$ the points of $X_0$ lie in $[-\frac12,\frac12]^M$, and $L_x\in\mathcal P_{T'}(\mathbb R^M)$ with $T'=M(n+2)$, $\|L_x\|\le e^{C_{12}h}$. Let $l'\in\mathbb N$ (absolute, chosen below), $s=\lceil T'/3^{l'}\rceil$, $T=3^{l'}s\le CL^q$, $t=2^{l'}s\le C(\frac23)^{l'}L^q$ for large $L$. Lemma 2.4 and Corollary 2.3 (in dimension $M$) give $N_{X_0/2}(t,e^{-A_0})\ge c\mathcal K(1+\log L)^{-Ml'}$ with $A_0\le C2^{-l'}h+C\log L$. Let $k=\lceil c\mathcal K(1+\log h)^{-Ml'}\rceil$ with a smaller $c>0$.

In the cases (T), (S), Lemma 2.5 gives $k$ points $x_1,\dots,x_k\in X_0$ and $\ell_b\in\mathcal P_t(\mathbb R^M)$ with $\ell_b(x_{b'}/2)=\delta_{bb'}$, $\|\ell_b\|\le e^\Lambda$, $\Lambda\le C2^{-l'}h+C\log h$. In the case (K) let $\mathcal P_t^\pm$ be the spaces of the even and the odd polynomials in $\mathcal P_t$. They are orthogonal, so for the evaluation operator $\mathsf{Ev}$ on $\mathcal P_t$ and its restrictions $\mathsf{Ev}^\pm$ to $\mathcal P_t^\pm$ we have $\mathsf{Ev}\,\mathsf{Ev}^*=\mathsf{Ev}^+(\mathsf{Ev}^+)^*+\mathsf{Ev}^-(\mathsf{Ev}^-)^*$, and by Weyl's inequality $N(t,\eta)\le N^+(t,\eta/\sqrt2)+N^-(t,\eta/\sqrt2)$. So for one of the two signs $N^\pm(t,e^{-A_0}/\sqrt2)\ge\frac12N(t,e^{-A_0})$, and Lemma 2.5 with $\mathcal P'=\mathcal P_t^\pm$ gives points and $\ell_b$ as before which in addition are all even or all odd.

*Test functions.* Let $x=x_b$, $\lambda(z)=\ell_b(z/2)$; $\lambda$ vanishes at the other points $x_{b'}$, and $\lambda(x)=1$.
(S): let $x^\sharp\perp x$ be a real unit vector, $j_0=\lfloor\frac{\alpha_1+\alpha_2}2T\rfloor$ ($T$ the degree of the ensemble) and $\mathsf w(z)=(x\cdot z+ix^\sharp\cdot z)^{j_0}$. (T): $\mathsf w=e^{ik_T\cdot(\theta-\theta(x))}$ with $k_T\in\mathbb Z^m$ near the centre of the ball of frequencies on which $\sigma_k^2\ge g_-T^{-m}$. In both cases $\mathsf w(x)=1$, $|\mathsf w|\le1$ on $X$, and with $\tau=\nabla_v(\mathsf w\lambda^2)(x)$ let
$$\mathsf Q_0=\mathsf w\lambda^2(1-\tau\cdot(v-v(x))),\qquad\mathsf Q_\nu=\mathsf w\lambda^2(v_\nu-v_\nu(x))\quad(1\le\nu\le m).$$
$\lambda^2(1-\tau\cdot(v-v(x)))$ and $\lambda^2(v_\nu-v_\nu(x))$ are polynomials of degree at most $2Mt+1$ on $\mathbb R^M$. If $l'$ is large, this is at most $\frac18(\alpha_2-\alpha_1)T$ resp. (as trigonometric polynomials) their frequencies are at most $\frac12\delta_0T$; so $\mathsf Q_\nu\in H_{\mathbb C}$ and $\|\mathsf Q_\nu\|^2\le C\int_X|\mathsf Q_\nu|^2dv\le CV\sup_X|\mathsf Q_\nu|^2$, by [E] (2.3) and the argument for windows in [E] Section 3 (a product of $Y\in\mathcal H_{j_0}$ and a polynomial of degree $g'$ has components only in the degrees $[j_0-g',j_0+g']$). By Lemma 2.6(i), $|\mathsf Q_\nu|\le L^Ce^{3\Lambda}$ on $X$.
(K): $\lambda^2$ is even of degree at most $2Mt=:2g$; let $\lambda^2=\sum_{i\le g}[\lambda^2]_{2i}$ be the decomposition into homogeneous polynomials and $(\lambda^2)^\natural(z)=\sum_i(z\cdot z)^{g-i}[\lambda^2]_{2i}(z)$, a homogeneous polynomial of degree $2g$ that equals $\lambda^2$ on $\mathbb S^m$. Let $\mathsf y_\nu(z)=v_\nu(z)-v_\nu(x)\,x\cdot z$, a linear form with $\mathsf y_\nu(x)=0$, and
$$\mathsf Q_0=(x\cdot z)^{n-2g-1}(\lambda^2)^\natural\big(x\cdot z-\textstyle\sum_\nu\tau_\nu\mathsf y_\nu\big),\qquad\mathsf Q_\nu=(x\cdot z)^{n-2g-1}(\lambda^2)^\natural\,\mathsf y_\nu,\qquad\tau=\nabla_v\lambda^2(x).$$
These are homogeneous polynomials of degree $n$, so they belong to $H_{\mathbb C}$ (for $l'$ large, $2g+1\le n$). The function $x\cdot z$ on $\mathbb S^m$ has the critical value $1$ at $z=x$. The norm of $H_{\mathbb C}$ is $\|\mathsf Q\|^2=\frac1{n!}\int_{\mathbb C^{m+1}}|\mathsf Q(z)|^2\pi^{-m-1}e^{-|z|^2}dz\le Cn^m\sup_{|z|=1}|\mathsf Q|^2$. For $|z|=1$, $z\in\mathbb C^{m+1}$, $|[\lambda^2]_{2i}(z)|\le\sup_{|\zeta|=1}|\lambda(\zeta z)|^2\le(2t+2)^Me^{2\Lambda}2^{2Mt}$ by Lemma 2.6(ii). So $\|\mathsf Q_\nu\|\le L^Ce^{3\Lambda+CL^q(2/3)^{l'}}$.

In all cases the values and the $v$-gradients of $\mathsf Q_\nu$ at $x_1,\dots,x_k$ vanish, except that at $x$ they are $(1,0)$ for $\nu=0$ and $(0,e_\nu)$ for $\nu\ge1$. As $L^q\le h/\kappa_1$, we can fix $l'$ so large that all these norms are at most $e^{\varepsilon_1h}$ for large $L$. As in Step 3 of the proof of Proposition 4.2 (now with $E=0$), the density of $(\hat u(x_b),\nabla_v\hat u(x_b))_{b\le k}$ is at most $e^{kh/32}$.

*Kac–Rice.* Step 4 of the proof of Proposition 4.2 applies with one region, $|v|<2\rho_1$, and $\chi>\rho_1^2$; all factors $h^C$ and $\chi^{-m}$ are replaced by $L^C\le e^{h/100}$. It gives $\mathbb P^*(\mathcal E')\le8e^{-kh/2}$, which proves the claim.

**6.3 Conclusion.** Let $h_j=2^j\kappa_1L^q$, $\eta_j=\frac\eta2(1+j)^{-2}$, $j\ge0$; $\sum\eta_j\le\eta$. If more than $\eta V$ peaks have $|f(p)-\ell|<e^{-\kappa_1L^q}$, then for some $j$ more than $\eta_jV$ peaks belong to the class $h_j$, and some region $X_1(c)$ of the finite covering contains at least $\mathcal K_j=\lceil\eta_jV/P_2\rceil$ of them. By 6.2 and Lemma 4.1(i) (for one point at a time) the probability is at most
$$\sum_{j\ge0}\Big[P_2\exp\Big(-\frac{c_3\eta_jVh_j}{P_2(1+\log h_j)^{p'}}\Big)+CV\exp\big(C-\theta_0e^{2\kappa_0h_j}\big)\Big].$$
Since $h_j\ge\kappa_12^jL^q$, for $L\ge L_0(\eta)$ the $j$-th bracket is at most $e^{-(j+1)V}$. $\square$

---

## 7. The ensembles on compact manifolds: Theorem 2

**The ensembles** ([E] Section 1.2). (K): $f_n$ is the Gaussian homogeneous polynomial of degree $n$ on $\mathbb S^m$ with covariance $(x\cdot y)^n$, $L=\sqrt n$. (T): $f_T=\sum_kc_ke^{ik\cdot x}$ on $\mathbb T^m$ with independent circular $c_k$ ($c_{-k}=\bar c_k$), $\mathbb E|c_k|^2\le g_+T^{-m}$, $c_k=0$ for $|k|>\Lambda_0T$, $\mathbb E|c_k|^2\ge g_-T^{-m}$ on a ball of frequencies of radius $\delta_0T$; $L=T$. (S): $f_T=\sum_{j\le T}\sum_kc_{j,k}Y_{j,k}$ on $\mathbb S^m$ with variances depending on $j$ only, at most $g_+T^{-m}$, and at least $g_-T^{-m}$ for all $j\in[\alpha_1T,\alpha_2T]$; $L=T$.

**Theorem 6 for the ensembles.** Let $\mathcal C$ be a maximal set of points of $X$ with mutual distances $\ge1$; so $cV\le|\mathcal C|\le CV$, and $k_0$ is absolute. Propositions 5.2 (with $\eta/2$) and 6.1 (with $\eta'=c\eta$) give, for large $L$,
$$\mathbb P^*\Big\{\sum_{a\in\mathcal C:\kappa_a\ge C_0}\kappa_a\ge\eta V\Big\}\le Ce^{-cV}.\tag{7.1}$$

**Proof of Theorem 2.** The proof of Theorem 1.1 in [E], Section 7.4, uses its Proposition 6.2 — the estimate (7.1) with $Ce^{-cL^2}$ on the right — exactly once, in the last step, to bound $\sum_j(\mathsf n_j-M)_+$. All other exceptional events there have probability at most $e^{-\epsilon_1^2V/8}$ (Gaussian isoperimetry). With (7.1) in the place of that proposition the total probability is $Ce^{-cV}$, and $V=\operatorname{vol}(X)L^m$. The constants $C_0$, $M$, $\beta$, $\mu$, $\epsilon_1$ are chosen in the same order. $\square$

**Corollary 4(b)** follows from Theorem 2, the lower tail at the speed $L^m$ ([E] Theorem 1.2), and the convergence of the means ([E] Corollary 1.3 and its proof). For Kostlan's ensemble the order $n^{m/2}$ is exact: for the upper tail at every level by [E] Proposition 1.5 ($\mathbb P\{N(f_n-\ell)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for every $\Lambda$ and large $n$), and for the lower tail at the level $\ell=0$ by item (8) of the N095 sheet. (For the lower tail at the levels $\ell\ne0$ no lower bound is recorded there, and none is claimed here.)

---

## 8. Fields on $\mathbb R^m$: Theorems 1 and 3

$L=\infty$, $X=\mathbb R^m$, $X_{\mathbb C}=\mathbb C^m$, $d(x,y)=|x-y|$, $\chi_c(s)=c+s$. (P1) is clear.

### 8.1 Spectral densities between two Gaussians ($q=2$)

Let $F$ be as in Theorem 1 and $f=F$. The Cameron–Martin space is $H=\{g=\int e^{i\xi\cdot x}\hat g(\xi)d\xi\}$ with $\|g\|^2=\int|\hat g|^2/\varrho$.

**(P0).** [BF] Lemma 1.1, Definition 2.2, (P1)–(P3) there, and §12 (M1): almost surely $\ell$ is a regular value, and every bounded component $\Gamma$ of $\{F=\ell\}$ has a peak in the nodal domain adjacent to $\Gamma$ from inside.

**(P2).** $F$ extends to an entire function ([BF] §12 (M2)), and for $z=x+iy$
$$\mathbb E|F(z)|^2=\int e^{-2\xi\cdot y}\varrho(\xi)d\xi\le Ce^{|y|^2/\beta},\qquad\int_{\mathbb C^m}|g(z)|^2e^{-\frac2\beta|y|^2}dx\,dy=C\int|\hat g(\xi)|^2e^{\beta|\xi|^2/2}d\xi\le C\|g\|^2 .$$
(The second formula: Plancherel in $x$, then integrate $e^{-2\xi\cdot y-\frac2\beta|y|^2}$ over $y$.) These are the hypotheses (3.2), (3.3) of [E] Lemma 3.1 with $L=1$, $q=2$, $A_1=2/\beta>A_0=1/\beta$, $x(z)=\operatorname{Re}z$, $d\mu=dx\,dy$; its proof gives (P2) with $\mathfrak e_c(g)=C_A\int|g(z)|^2e^{-A_1|\operatorname{Im}z|^2}(1+|\operatorname{Re}z-c|)^{-m-1}dz$, also for $g=F$, for which this integral is almost surely finite.

**(P3).** For $\deg Q\le3r^2$ let $\mathcal W_{c,r}[Q](z)=e^{-(z-c)\cdot(z-c)/(4\alpha)}Q(z-c)$, $w(s)=e^{-s\cdot s/(4\alpha)}$. The Fourier transform of $\mathcal W_{c,r}[Q]$ is a polynomial times $e^{-\alpha|\xi|^2}e^{-ic\cdot\xi}$, so $\mathcal W_{c,r}[Q]\in H_{\mathbb C}$, and since $\varrho\ge c_\varrho e^{-\alpha|\xi|^2}$ its norm is at most $C$ times the norm in the Cameron–Martin space of the field with the spectral density $(\alpha/\pi)^{m/2}e^{-\alpha|\xi|^2}$. This field is $F_{BF}(x/\sqrt{2\alpha})$, $F_{BF}$ the Bargmann–Fock field; in the Cameron–Martin space of $F_{BF}$ the functions $e^{-z\cdot z/2}z^\gamma/\sqrt{\gamma!}$ are orthonormal. With $Q(\sqrt{2\alpha}z)=\sum\tilde Q_\gamma z^\gamma$ and Cauchy's estimates on the polydisc of radius $r/\sqrt m$
$$\|\mathcal W_{c,r}[Q]\|^2\le C\sum_\gamma|\tilde Q_\gamma|^2\gamma!\le C|Q|_r^2\sum_{|\gamma|\le3r^2}\Big(\frac{2\alpha m}{r^2}\Big)^{|\gamma|}(3r^2)^{|\gamma|}\le e^{Cr^2}|Q|_r^2 .$$
$|w|\ge e^{-36r^2/\alpha}$ on $B_{\mathbb C}(12r)$. For $D=|c-c'|\ge2\gamma r$, $\gamma\ge12$, and $|s|<12r$, the point $z=c'+s$ has $|\operatorname{Re}(z-c)|\ge D/2$, $|\operatorname{Im}z|\le12r$, $|z-c|\le2D$, and $|Q(z-c)|\le|Q|_r(2D/r)^{3r^2}$ (maximum principle). So $|\mathcal W_{c,r}[Q](z)|\le|Q|_r\exp\big(-\frac{D^2}{16\alpha}+\frac{36r^2}\alpha+3r^2\log\frac{2D}r\big)$, which is at most $e^{-\vartheta r^2}D^{-2m}|Q|_r$ if $\gamma=\gamma(\vartheta)$ is large.

So Proposition 5.2 holds with $h_{\max}=\infty$; this is Theorem 6 for $F$.

**Proof of Theorem 1.** In [BF] §11.5 the upper tail is derived from [BF] Theorem 2(i): for every $\eta>0$ there is $M_\eta$ with
$$\sum_{a\in\mathcal C_0}\big(N^*(Q_a)-M_\eta\big)_+\le\eta|\mathcal C_0|\tag{8.1}$$
outside an event of outer probability $\exp(-c|\mathcal C_0|^{2/m})$, for finite $\mathcal C_0\subset\mathbb Z^m$; $N^*(Q_a)$ is the number of peaks in $Q_a=a+[0,1)^m$. This input is used exactly once, in the paragraph "Tails" of §11.5, for the cells in the tiles that meet $RS$, whose number is of order $R^m$; every other exceptional event has probability at most $e^{-cR^m}$, and the truncated face counts need only the means §11.4(b). For general $\varrho$ and $\ell$ see [BF] §12, (M6), (M7).

(8.1) holds with probability at least $1-Ce^{-c|\mathcal C_0|}$: let $\mathsf F\subset[0,1]^m$ be a finite set with $[0,1]^m\subset\bigcup_{b\in\mathsf F}\bar B(b,1)$ and $\mathcal C=\mathcal C_0+\mathsf F$. Every ball of radius $1$ contains at most $k_0(m)$ points of $\mathcal C$, every point of $\mathcal C$ has at most $|\mathsf F|$ representations $a+b$, and $|\mathcal C|\le|\mathsf F||\mathcal C_0|$. As $N^*(Q_a)\le\sum_{b\in\mathsf F}\kappa_{a+b}\le|\mathsf F|C_0+\sum_{b:\kappa_{a+b}\ge C_0}\kappa_{a+b}$, (8.1) with $M_\eta=|\mathsf F|C_0$ follows from Theorem 6 for $\mathcal C$ and $\eta/|\mathsf F|^2$ (note $|\mathcal C|\ge|\mathcal C_0|/|\mathsf F|$ for the probability).

With this the last line of [BF] §11.5 reads: the exceptional probability is at most $e^{-c'R^m}+Ce^{-c'R^m}$. $\square$

**Corollary 4(a).** The lower tail at the speed $R^m$ at every level is item (16) of the N095 sheet, with $\kappa=\nu(\ell)-\varepsilon$. Its hypotheses hold for every $m\ge2$: all moments of $\varrho$ are finite, $\varrho>0$ almost everywhere, the Cameron–Martin condition is [BF] Lemma 11.2 with §12 (M6), and $\nu(\ell)$ is the supremum over $t$ by §12 (M7). ([BF] Corollary 8 states the result for $m=2$ only, because of the upper tail.) The upper tail is at least $\frac14e^{-CR^m}$ by item (26) of the sheet ([BF] Theorem 6), and for the Bargmann–Fock field the lower tail is at least $e^{-CR^m}$ by item (11). So for this field the order $R^m$ is exact on both sides; for the upper tail it is exact for all $\varrho$ as in Theorem 1. $\square$ (Part (b) was proved in Section 7; for part (c) see the end of 8.2.)

### 8.2 Stationary band-limited fields ($q=1$)

Let $F$ have the spectral density $\varrho\le g_+$, $\varrho=0$ off $\bar B(0,\Lambda_0)$, $\varrho\ge g_->0$ on $B(\xi_0,\delta_0)$; $\ell=0$. (P0): [BL] Lemma 5.5(iv); the peaks are chosen in the nodal domains contained in $[0,R]^m$. (P2): $\mathbb E|F(x+iy)|^2\le Ce^{2\Lambda_0|y|}$ and $\int|g(x+iy)|^2dx\le Ce^{2\Lambda_0|y|}\|g\|^2$, so [E] Lemma 3.1 applies as in 8.1 with $q=1$, $A_0=2\Lambda_0$, $A_1=2\Lambda_0+1$. (P3): [BL] §10, (G3) for $\mathbb R^m$:
$$\mathcal W_{c,r}[Q](x)=e^{i\xi_0\cdot(x-c)}\prod_{j=1}^m\operatorname{sinc}\Big(\frac{c_*(x_j-c_j)}{2N}\Big)^{2N}Q(x-c),\qquad N=\lceil C_9r\rceil,\ C_9\ge4m+6 .$$
Its properties (a)–(d) there are: $\mathcal W_{c,r}[Q]\in H_{\mathbb C}$ with $\|\cdot\|\le C\|\cdot\|_{L^2}$ for $\deg Q\le3r$; $|w|\ge e^{-Cr}$ on $B_{\mathbb C}(12r)$; and for $Q=1$, $|w(x-c)|\le\min(1,Cr/|x-c|)^{2N}$ on $\mathbb R^m$ and $|w(c'+s-c)|\le e^{C|s|}(Cr/D)^{2N}$ for $|s|\le D/8$, $D=|c-c'|$. With $|Q(z)|\le|Q|_r\max(1,|z|/r)^{3r}$ and $2N-3r\ge r+2m$ the bounds of (P3) follow as in [E] Section 3.2.

So Proposition 5.2 holds with $h_{\max}=\infty$. In [BL] §8.7, case (R), the input is its Theorem 4(i), $\mathbb P^*\{\sum_a(\kappa_a-M_0)_+\ge\eta V\}\le Ce^{-cV^{2/m}}$, $V=R^m$; it is used once, and all other exceptional events have probability at most $e^{-\epsilon_1^2V/8}$. Proposition 5.2, with $\mathcal C$ the set of the points $x_l$ there, gives this estimate with $Ce^{-cV}$. So [BL] (8.7) holds with $e^{-c'V}$, and with the convergence of the means ([BL] §11, proof of Corollary 1) this is Theorem 3. $\square$

**Corollary 4(c).** The lower tail is item (16) of the sheet for the convex set $S=(-\frac12,\frac12)^m$ and $\kappa=\nu-\varepsilon$: the spectral density is bounded with compact support, which implies the Cameron–Martin condition there, the moments are finite, and the spectral measure is not supported on a hyperplane. By stationarity $N(F;[0,R]^m)\ge N(F;(0,R)^m)$, which has the law of $N(F;RS)$. For $R\le R_0$ enlarge $C$. $\square$

---

## 9. The cost of $\kappa$ components in a bounded set: Theorem 5

Let $F,\ell,U$ be as in the theorem; constants may depend on them. For the fields of Theorem 7 we use the notation and the changes (C1)–(C5) of Section 10.

**Upper bound.** Let $U\subset B(0,R_1)$, $R_1\ge1$, and let $\kappa$ be large (for bounded $\kappa$ enlarge $C$). The peak of a component $\Gamma\subset U$ of $\{F=\ell\}$ lies in the bounded component of $\mathbb R^m\setminus\Gamma$, hence in the convex set $B(0,R_1)$, and different $\Gamma$ have different peaks. By Lemma 4.1(ii) with $\rho=R_1$ (resp. by (C1)) there is $c_8>0$ such that for $h=c_8\kappa^{1/m}$ at most $\kappa/2$ peaks in $B(0,R_1)$ have a height $\le2h$, unless $\mathfrak e_0(F)>e^h$. So on $\{N(F-\ell;U)\ge\kappa,\ \mathfrak e_0(F)\le e^h\}$ at least $\kappa/2$ peaks in $B(0,R_1)$ have heights $>2h$, and since $\sum_{j\ge0}2^{-j/2}<4$, for some $j\ge0$ at least $\frac18 2^{-j/2}\kappa$ of them have heights in $[h_j,2h_j]$, $h_j=2^{j+1}h$. Proposition 4.2 with one ball about $0$, which contains $B(0,R_1)$, gives
$$\mathbb P\{N(F-\ell;U)\ge\kappa\}\le\mathbb P\{\mathfrak e_0(F)>e^h\}+\sum_{j\ge0}\Big[\mathbb P\{\mathfrak e_0(F)>e^{2\kappa_0h_j}\}+\exp\Big(-\frac{c_2h_j2^{-j/2}\kappa}{8(1+\log h_j)^p}\Big)\Big].$$
$h_j2^{-j/2}\kappa=2c_8\,2^{j/2}\kappa^{1+1/m}$, so the sum of the exponentials is at most $C\exp(-c\kappa^{1+1/m}(\log\kappa)^{-p})$. By Lemma 4.1(i) the other terms are at most $C\exp(-\theta_0e^{c\kappa^{1/m}})$ in total.

**Lower bound: reduction.** By stationarity we may assume that $B_0:=B(0,r_0)\subset U$ for some $r_0\in(0,1]$. We show that for every large integer $d$ (even, for the fields of Theorem 1) there are $\epsilon\in(0,1)$, a continuous function $P$ on $\bar B_0$ and a real function $h$ in the Cameron–Martin space $H$ with
- (a) $|h-\ell-\epsilon P|\le\epsilon/8$ on $B_0$; and $N(G;B_0)\ge c_9d^m$ for every $G\in C^1(B_0)$ which has $0$ as a regular value and satisfies $|G-P|<\frac12$;
- (b) $\|h\|^2\le Cd^m$;
- (c) $\mathbb P\{\sup_{B_0}|F|\le\epsilon/8\}\ge\exp(-Cd^{m+1}\log d)$.

The set $\{\sup_{B_0}|\cdot|\le\epsilon/8\}$ is symmetric. So the Cameron–Martin formula gives $\mathbb P\{\sup_{B_0}|F-h|\le\epsilon/8\}\ge e^{-\|h\|^2/2}\,\mathbb P\{\sup_{B_0}|F|\le\epsilon/8\}$ (the mean of $e^{-\hat h}$ over a symmetric event is the mean of $\cosh\hat h\ge1$, $\hat h$ the linear functional of $h$). On this event $|\epsilon^{-1}(F-\ell)-P|\le\frac14$ on $B_0$, and almost surely $\ell$ is a regular value of $F$. Hence $\mathbb P\{N(F-\ell;U)\ge c_9d^m\}\ge\exp(-C'd^{m+1}\log d)$. For given $\kappa$ take the smallest admissible $d$ with $c_9d^m\ge\kappa$; $d\le C\kappa^{1/m}$.

*Topology.* Suppose that disjoint open boxes $\mathsf B\subset B_0$ are given with $P=\frac12$ at the centre and $P\le-\frac12$ on $\partial\mathsf B$. If $|G-P|<\frac12$, then $G>0$ at the centre and $G<0$ on $\partial\mathsf B$, so the component of $\{G>0\}$ that contains the centre has its closure in $\mathsf B$, and its boundary contains a component of $\{G=0\}$. So $N(G;B_0)$ is at least the number of the boxes.

**Lower bound: the fields of Theorem 1.** Let $T_d$ be the Chebyshev polynomial of even degree $d\ge4$, $P(x)=\sum_{i=1}^mT_d(\sqrt m\,x_i/r_0)-(m-\frac12)$, and $\epsilon=C_5^{-d}(d!)^{-1/2}$.

(a) $T_d=1$ at the points $\cos(2\pi j/d)$, and $T_d$ vanishes at the end points of the interval between the two neighbouring zeros; for $1\le j\le\frac d2-1$ these intervals $J_j$ lie in $(-1,1)$ and are disjoint. The boxes $\frac{r_0}{\sqrt m}\prod_iJ_{j_i}$ lie in $B_0$, $P=\frac12$ at the points where all $T_d=1$, and on the boundary $P\le(m-1)-(m-\frac12)=-\frac12$. So $N(G;B_0)\ge(\frac d2-1)^m\ge(\frac d4)^m$. Let $\Phi(z)=e^{z\cdot z/(4\alpha)}(\ell+\epsilon P(z))$, let $Q$ be its Taylor polynomial at $0$ of degree $4d$, and $h(z)=e^{-z\cdot z/(4\alpha)}Q(z)$. As $|T_d(\zeta)|\le(1+2|\zeta|)^d$, we have $|P(z)|\le C^dd^{d/2}$ for $|z|\le2\sqrt d$, and by Cauchy's estimates on complex lines, on $B_0$
$$|h-\ell-\epsilon P|\le|Q-\Phi|\le(2\sqrt d)^{-4d}\sup_{|z|\le2\sqrt d}|\Phi|\le(4d)^{-2d}e^{d/\alpha}\big(|\ell|+C^dd^{d/2}\big),$$
which is at most $\epsilon/8$ for $d\ge d_0(C_5)$.

(b) By (P3) in Section 8.1, $\|h\|\le C(\sum_\gamma|\tilde Q_\gamma|^2\gamma!)^{1/2}$, where $\sum\tilde Q_\gamma z^\gamma$ is the part of degree at most $4d$ of $e^{z\cdot z/2}(\ell+\epsilon P(\sqrt{2\alpha}z))$. For the part of degree at most $4d$ of $z^\mu e^{z\cdot z/2}=\sum_kz^{\mu+2k}/(2^{|k|}k!)$, $|\mu|\le d$, the square of this norm is
$$\sum_{|\mu|+2|k|\le4d}\frac{(\mu+2k)!}{4^{|k|}(k!)^2}\le2^{4d}\mu!\sum_{|k|\le2d}\prod_i\binom{2k_i}{k_i}4^{-k_i}\le2^{4d}(2d+1)^m\mu!,$$
because $(a+b)!\le2^{a+b}a!\,b!$; for $\mu=0$ it is at most $(2d+1)^m$. The coefficients of $P(\sqrt{2\alpha}z)$ are at most $C^d$. So $\|h\|\le C|\ell|(2d+1)^{m/2}+\epsilon C^d(d!)^{1/2}\le Cd^{m/2}$ if $C_5$ is large.

(c) Let $G_0$ be the stationary Gaussian field with the spectral density $C_\varrho e^{-\beta|\xi|^2}\ge\varrho$. It has the law of $F+F''$ with a Gaussian field $F''$ that is independent of $F$. By Anderson's inequality, applied conditionally on $F''$, $\mathbb P\{\sup_{B_0}|F|\le\epsilon/8\}\ge\mathbb P\{\sup_{B_0}|G_0|\le\epsilon/8\}$. In law $G_0(x)=\sigma e^{-|x|^2/(4\beta)}\sum_\gamma\xi_\gamma(2\beta)^{-|\gamma|/2}x^\gamma/\sqrt{\gamma!}$ with independent $\xi_\gamma\sim N(0,1)$ and a constant $\sigma$. Consider the event
$$|\xi_\gamma|\le c_{10}\epsilon\ \ (|\gamma|\le2d),\qquad\sum_{|\gamma|>2d}|\xi_\gamma|(2\beta)^{-|\gamma|/2}(\gamma!)^{-1/2}\le\frac\epsilon{16\sigma} .$$
If $c_{10}$ is small, it implies $\sup_{B_0}|G_0|\le\epsilon/8$. As $\gamma!\ge|\gamma|!\,m^{-|\gamma|}$, the mean of the last sum is at most $\sum_{j>2d}(j+1)^m(m/2\beta)^{j/2}(j!)^{-1/2}\le C^dd^{-d}\le\epsilon/(32\sigma)$ for $d\ge d_0(C_5)$. So the second condition has probability at least $\frac12$; it is independent of the first one, whose probability is at least $(c\epsilon)^{(2d+1)^m}\ge\exp(-Cd^m\cdot d\log d)$.

**Lower bound: the fields of Theorem 7.** Let $P(x)=\sum_{i=1}^m\cos(dx_i)-(m-\frac12)$ and $\epsilon=e^{-C_5d}$.

(a) $P=\frac12$ at the points $\frac{2\pi}dn$, $n\in\mathbb Z^m$, and $P\le-\frac12$ on the boundary of the cube of side $\pi/d$ about such a point; for large $d$ at least $c_9d^m$ of these disjoint cubes lie in $B_0$. Let $\psi(z)=e^{-z\cdot z}\sum_{k\le d}(z\cdot z)^k/k!$ and $h=\psi\cdot(\ell+\epsilon P)$. On $B_0$ we have $0\le1-\psi\le1/(d+1)!$, so $|h-\ell-\epsilon P|\le(|\ell|+2m)/(d+1)!\le\epsilon/8$ for $d\ge d_0(C_5)$.

(b) Let $z=x+iy$, $|y|\le b_*/2$, and $s=|x|^2+|y|^2\ge|z\cdot z|$. Then $|\psi(z)|\le e^{2|y|^2-s}\sum_{k\le d}s^k/k!$. This is at most $e^{2|y|^2}$, and for $s\ge8d$ at most $e^{2|y|^2}(d+1)e^{-s}(es/d)^d\le e^{2|y|^2}(d+1)e^{-s/2}$. So the $L^1$ norms of $\psi$ on the planes $\operatorname{Im}z=y$ are at most $Cd^{m/2}$, and those of $h$ are at most $Cd^{m/2}(|\ell|+2m\epsilon e^{db_*/2})\le Cd^{m/2}$ if $C_5\ge b_*$. Now use $\|h\|\le C\sup_{|y|\le b_*/2}\|h(\cdot+iy)\|_{L^1}$, see (C4).

(c) We may assume $\tau_*\le1$. Let $b_1,\dots,b_{n_0}\in B_0$ be such that the balls $B(b_i,\tau_*/32)$ cover $B_0$, let $\mathsf M$ be the supremum of $|F|$ on the union of the complex balls of radius $\tau_*/8$ about the $b_i$, and $\mathbb P\{\mathsf M\le C_M\}\ge\frac12$. Let $F(b_i+s)=\sum_\gamma X_{i,\gamma}s^\gamma$. If $\mathsf M\le C_M$, then for $|s|\le\tau_*/32$ the terms with $|\gamma|>D_2:=\lceil C_{13}d\rceil$ add up to at most $4^{-D_2}C_M\le\epsilon/16$. If moreover $|X_{i,\gamma}|\le\epsilon/(16(D_2+1)^m)$ for all $i$ and all $|\gamma|\le D_2$, then $\sup_{B_0}|F|\le\epsilon/8$. By Cauchy's estimates the standard deviations of these $X_{i,\gamma}$ are at most $e^{Cd}$, so each of the conditions has probability at least $e^{-C'd}$. They describe symmetric slabs, and $\{\mathsf M\le C_M\}$ is symmetric and convex. By Šidák's inequality ($\mathbb P(A\cap S)\ge\mathbb P(A)\mathbb P(S)$ for a symmetric convex set $A$ and a symmetric slab $S$) all conditions hold together with probability at least $\frac12\exp(-C'd\,n_0(D_2+1)^m)\ge\exp(-Cd^{m+1})$. In this case the lower bound in Theorem 5 holds without the factor $\log\kappa$. $\square$

*Remark.* This answers the question about the "heavy tail exponent" of one cell: $\log\mathbb P\{N(F-\ell;U)\ge\kappa\}=-\kappa^{1+1/m+o(1)}$. The exponent is larger than $1$ in every dimension. A strategy with a cost $\kappa^{\mathsf a}$, $\mathsf a<1$, which would have made the upper tail slower than $R^m$, does not exist. The bounds $e^{-c\kappa^{2/m}}$ and $e^{-c\kappa^{2/m}\log\kappa}$ on the sheet (items (25) and (26)) are not sharp for $m\ge3$, and also not for $m=2$. For the fields of Theorem 3 the upper bound holds as well, at the level $0$, with the same proof.

---

## 10. Fields that are holomorphic only in a strip

[TU] = `targets/natural-upper-tail-tube/constructor_A.md` (audited; item (25) of the sheet). There $F=q*W$, $W$ white noise on $\mathbb R^m$, under
- (H) $q\not\equiv0$ is real and extends holomorphically to $\{|\operatorname{Im}z|<\tau_*\}$ with $|q(z)|\le A_*(1+|\operatorname{Re}z|)^{-\beta_*}$ there, $\beta_*>m$;
- (L) $\int_{\mathbb R^m}e^{-b_*|\xi|}|\hat q(\xi)|^{-2}d\xi<\infty$ for some $b_*<\infty$;

for example $q=(1+|x|^2)^{-\gamma}$, $\gamma>\frac m2$, and $q=\prod_j\operatorname{sech}x_j$.

> **Theorem 7.** Let $m\ge2$, let $F=q*W$ satisfy (H) and (L), $\ell\in\mathbb R$, $S\ni0$ bounded, open and convex, $\varepsilon>0$. There are $c,C>0$, $R_0$ with $\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$. Theorem 6 holds for $F$.

The proof is that of Sections 3–5 and 8 with trigonometric in the place of algebraic polynomials. We list the changes. Constants depend on $m,q,\ell$. For $h\ge1$ let $\rho_h=A_4\sqrt h$ with a constant $A_4\ge1$ fixed below; $\rho_h$ plays the role of $\rho=3r_h$, and $h_{\max}=\infty$.

**(C1) Energies.** $F$ extends to $\{|\operatorname{Im}z|<\tau_*/2\}$ ([TU] (F2)). Let $\mathfrak e_c(g)=C\int_{|\operatorname{Im}z|<\tau_*/2}|g(z)|^2(1+|\operatorname{Re}z-c|)^{-m-1}dz$. Then (a) $|g(c+s)|\le(1+|s|)^m\mathfrak e_c(g)^{1/2}$ for $|\operatorname{Im}s|\le\tau_*/4$ (mean value inequality), (b) $\sum_a\mathfrak e_a(g)\le C_1k_0\|g\|^2$, because for $g=q*\phi$, $\|g\|=\|\phi\|_{L^2}$, Young's inequality gives $\int|g(x+iy)|^2dx\le\|q(\cdot+iy)\|_{L^1}^2\|\phi\|^2_{L^2}$, and (c) $\mathbb E\,\mathfrak e_c(F)\le C_1$, because $\mathbb E|F(z)|^2=\int|q(z-y)|^2dy$. Lemma 4.1(i) holds. In the place of Lemma 4.1(ii): the number of the peaks of height at most $2h$ in $\bar B(c,\rho)$, $\rho\ge1$, is at most $C\rho^m(h+\log^+\mathfrak e_c(F)+\log\rho)^m$ (cover the ball by $C\rho^m$ balls of a fixed radius $\le\tau_*/32$ and use Taylor polynomials in each of them as in 4.1). For $\rho=\rho_h$ this is a power of $h$ as long as $\mathfrak e_c(F)\le e^{Ch}$, and it is at most $\mathfrak e_c(F)^{1/2}$ if $\mathfrak e_c(F)>e^{2\kappa_0h}$, $h\ge h_0$. That is all that was used (with $C_g\ge\frac32m+1$ in Proposition 3.4, since the bound is now $h^{3m/2}$ up to a constant). (P0) is [TU] Lemma 2.1.

**(C2) Polynomials.** Lemma 2.4 and Lemma 2.5 and their proofs hold verbatim for $X\subset\mathbb T^m$, $\mathcal L_T$, $\mathcal L_t$ in the place of $\mathcal P_T$, $\mathcal P_t$. Corollary 2.3 holds with $4(3+2\log T)^m$ in the place of $2^{m+2}(3+2\log T)^m$ and $A_0=2^{-l}A+\frac m2\log(T+1)+1$, by Lemma 2.1 and the same recursion.

**(C3) Selection.** *In the situation of Proposition 3.4 let $\rho=\rho_h$, and let $u$ be holomorphic for $|\operatorname{Im}z|\le\tau_*/4$, real on real points, with $|u(z)|\le e^h(1+|z|)^{C_g}$ there. Then the conclusion holds with $\ell_a\in\mathcal L_t$ in (ii), where the condition is $\ell_a(x_b/4\rho)=\delta_{ab}$ (points of $\mathbb T^m$), $t\le C_*(\frac23)^l\rho h$ and $\Lambda\le C_*2^{-l}h+C_*\log h$.*
*Proof.* Let $X_0\subset B(2\rho)$ be as in the proof of Proposition 3.4, and let $L_x$ be defined as in Lemma 3.3, now for $|\operatorname{Im}z|<\tau_*/8$. There $|L_x(z)|\le e^{C_3h}(1+|z|)^C$, and $L_x(x')=\delta_{xx'}$. Let $g_x(z)=L_x(z)e^{-(z-x)\cdot(z-x)}$ and
$$\mathsf g_x(\theta)=\sum_{k\in\mathbb Z^m}g_x(4\rho\theta+8\pi\rho k),$$
a $2\pi$-periodic function, holomorphic for $|\operatorname{Im}\theta|<\tau_*/(32\rho)$ and bounded there by $e^{C_3h}h^C$. So its Fourier coefficients are at most $h^Ce^{C_3h-c|\beta|_\infty/\rho}$, and its partial sum $L_x^T=\sum_{|\beta|_\infty\le T}\hat{\mathsf g}_x(\beta)e_\beta\in\mathcal L_T$ satisfies $\|L_x^T\|\le h^Ce^{C_3h}$ and $|L_x^T-\mathsf g_x|\le e^{-h}$ on $\mathbb T^m$, if $T\ge C_4\rho h$ and $h\ge h_*$. For $x'\in X_0$, $\mathsf g_x(x'/4\rho)=\delta_{xx'}+\sum_{k\ne0}g_x(x'+8\pi\rho k)$, and for $k\ne0$, $|x'+8\pi\rho k-x|\ge20\rho|k|$, so the sum is at most $e^{C_3h}h^Ce^{-300\rho^2}\le e^{-h}$, since $\rho^2=A_4^2h$ and we take $A_4^2\ge C_3+2$ ($C_3$ depends on $m$ only). So Lemma 2.4 applies; continue as in the proof of Proposition 3.4 with $T=3^ls$, $s=\lceil C_4\rho h/3^l\rceil$. $\square$

**(C4) Joint density.** In Proposition 4.2 the balls are $\bar B(c_i,\rho_h)$ and the centres have distances $\ge L_1\rho_h$. For $x=x_{i,b}\in B(c_i,2\rho)$ let $\lambda(z)=\ell_{i,b}((z-c_i)/4\rho)$ and
$$G_0(z)=e^{-(z-x)\cdot(z-x)}\lambda(z)^2\big(1-2\nabla\lambda(x)\cdot(z-x)\big),\qquad G_\nu(z)=e^{-(z-x)\cdot(z-x)}\lambda(z)^2(z-x)_\nu .$$
At the points $x_{i,b'}$ they have the values and gradients required in Step 3. *Norms.* For $|\operatorname{Im}z|\le b_*/2$, $|\lambda(z)|\le(2t+1)^{m/2}e^{\Lambda+mtb_*/(8\rho)}$, and $t/\rho\le C_*(\frac23)^lh$. So the $L^1$ norms of $G_\nu$ on the planes $\operatorname{Im}z=y$, $|y|\le b_*/2$, are at most $h^C\exp(3\Lambda+C(\frac23)^lh)$. Shifting the contour, $|\hat G_\nu(\xi)|\le Ce^{-b_*|\xi|/2}\sup_{|y|\le b_*/2}\|G_\nu(\cdot+iy)\|_{L^1}$, and by (L) $\|G_\nu\|^2=C\int|\hat G_\nu|^2|\hat q|^{-2}d\xi\le C\sup_y\|G_\nu(\cdot+iy)\|^2_{L^1}$. So $\|G_\nu\|\le e^{\varepsilon_1h}$ if $l$ is large and $h\ge h_1$. *Other balls.* On $\mathbb R^m$ $|\lambda|\le(2t+1)^{m/2}e^\Lambda$, so at the points $x_{j,b'}$, $j\ne i$, whose distance $D'$ from $x$ is at least $\frac12|c_i-c_j|\ge\frac12L_1A_4\sqrt h$ (for $L_1\ge8$), the values and gradients of $G_\nu$ are at most $h^Ce^{3\Lambda-D'^2/2}\le e^{-2h}|c_i-c_j|^{-2m}$. The rest of the proof of Proposition 4.2 does not change.

**(C5)** Sections 5.1 and 5.2 hold with $\rho_h$ in the place of $r_h$ (balls $\bar B(c,\rho_h)$ about the points of a maximal set $\mathcal C_h\subset\mathcal C$ with mutual distances $\ge\rho_h-1$). This is Theorem 6 for $F$.

**(C6) The bulk.** The proof of Theorem 1 in Section 8, that is [BF] §§11.3–11.5 with (8.1), uses of the field: stationarity and regularity on coordinate planes ([TU] Lemma 2.1), the existence of $\nu(\ell)$ with $\mathbb EN(F-\ell;(0,t)^m)\le\nu(\ell)t^m$ ([TU] Lemma 8.1), the bound $Cs^{m-1}$ for the mean of the face counts of a tile ([TU] Theorem 1 for one cell of dimension $\le m-1$), the weak law for truncated counts ([TU] Lemma 8.2), the inequality $\sum_j\sup_{Q_j}(|g|+|\nabla g|)^2\le C\|g\|^2$ on the Cameron–Martin space ([TU] (9.5)) and Gaussian isoperimetry ([TU] Lemma 8.4). So Theorem 7 follows. $\square$

With the lower tail (item (11) of the sheet, speed $R^m$) and the lower bound for the upper tail ([TU] Proposition 6, if $\hat q$ has no zeros) this is exponential concentration at the exact speed $R^m$, in every dimension, at every level.

---

## 11. Sanity checks

1. *Dimension one.* For $m=1$ the method gives the cost $\kappa^{2}$ up to logarithms for $\kappa$ zeros of the Bargmann–Fock process in an interval of length $1$; the order $\kappa^2\log\kappa$ is well known for Gaussian analytic functions. (For $m=1$ the upper tail at the natural speed is known, and is not claimed here.)
2. *All peaks near a line.* This was the worst case for the old bound: $k$ points on a line have a covariance determinant $e^{-ck^2\log k}$, so only $k\asymp\kappa^{1/m}$ points could be used. If all $\kappa$ peaks lie near a line, then $F$ oscillates $\kappa$ times on it, so the heights are at least $c\kappa\log\kappa$, not only $\kappa^{1/m}\log\kappa$. In Section 5 these peaks belong to the class $h\asymp\kappa\log\kappa$ and are treated in a ball of radius $\asymp\sqrt h$ with polynomials of degree $\asymp h$, and all of them can be used up to a factor $(\log h)^p$. The sorting by heights takes care of all intermediate geometries.
3. *Functions with few conditions.* $F=x_1b_1+x_2b_2$ in dimension $4$ has $(D-1)^2$ critical points with the value $0$ on the plane $x_1=x_2=0$, and vanishing on this plane is only $\asymp D^2/2$ conditions on polynomials of degree $D$. So critical points with the value $0$ need not impose independent conditions; but the ratio is bounded, as Lemma 2.2 and Corollary 2.3 say. An exponent $\mathsf a<1$ for the cost would need an unbounded ratio of the order $\kappa^{1/m}$.
4. *The exponent $1+\frac1m$ is exact* up to logarithms (Theorem 5), so the reason for the natural speed is not an accident of the proof: the natural speed of the upper tail needs exactly that one cell has an at least exponential tail, and this holds with room to spare.
5. *Numerical checks* (`code_A/lemmaD.py`, `code_A/lemmaP.py`, `code_A/lagrange.py`, outputs in the `.txt` files there; evidence only). Lemma 2.1 ($M=2$; grids, random sets, points within $10^{-4}$ of a line or $10^{-6}$ of a parabola, clusters) and Lemma 2.2 ($M=1,2,3$): both inequalities hold for all thresholds tried. The largest quotients $N(\frac32t,\cdot)/N(t,\eta)$ were $2.6$ for Lemma 2.1 (at the thresholds of the lemma), and $3.8$ for Lemma 2.2 (with the threshold $\eta^2$, that is, without the polynomial factor), close to the exact algebraic value $(\frac32)^M$ to $2^M$ and far below the bounds. The norm of $g\mapsto g/\sin\theta$ is below $\sqrt2t$. Lemma 3.3 ($m=2$, $\rho=3$, $u$ a random sum of $40$ plane waves, which is not a polynomial): for the $18$ solutions of $\nabla\varphi=\xi$ that were found, $|L_x(x')-\delta_{xx'}|\le4\cdot10^{-12}$.
6. *Consistency with item (29).* For fields of finite smoothness the one-cell tail is only exponential. This is no contradiction: there the field is not analytic, and small components of size $r$ cost a fixed factor for each scale.

## 12. What stays open

- *Constants and the rate function.* Nothing is said about the dependence of $c$ on $\varepsilon$, nor about the exact power of $\log\kappa$ in Theorem 5.
- *The last part of item (25)*, where $|\hat q|^{-2}$ is replaced by $|Q|^2|\hat q|^{-2}$ with a polynomial $Q$ (derivatives of the fields of Theorem 7). It is not claimed here.
- *Fields in item (12) of the sheet without the condition (L)*: kernels that are only holomorphic in a tube, with no lower bound for $\hat q$. There the upper tail remains at the speed $R$.
- *Finite-range fields with a $C^\infty$ kernel* and Gevrey kernels.
- *Random real sections of $L^d$ over real projective manifolds* (item (22), speed $\sqrt d$). The method should apply (properties (P1)–(P3) with approximate windows from peak sections), but this has not been checked.
- *Optimality of the upper tail for the trigonometric and band-limited ensembles.* A lower bound $e^{-CL^m}$ for the upper tail is known for Kostlan's ensemble and for the fields of Theorem 1; for (T) and (S) it is not proved here.
- *Theorem 3 at levels $\ell\ne0$*, and convex sets in place of cubes there. Only the bulk would have to be written down: the proof of the core estimate works at every level (for (P0) use Bulinskaya's lemma).

## 13. Novelty and credit

*Known.* The scheme for the bulk (Gaussian isoperimetry): Nazarov–Sodin 2009. Peaks, the Kac–Rice inequality for selected peaks, the core estimate at the speed $R^2$ and the reduction of the upper tail to it: earlier files of this project ([BF], [BL], [E], [TU]). The speed $R^2$ was the best known for $m\ge3$; in the literature there is for these fields only a super-polynomial two-sided bound (McAuley, arXiv:2601.04002, Corollary 2.5: $O(R^{-N})$ for every $N$, for covariances with super-polynomial decay), and exponential concentration only for ensembles of Laplace eigenfunctions (Nazarov–Sodin 2009, Rozenshein 2017, Lakshmi Priya 2020). In exact algebra the bound $\operatorname{rank}_t\ge(t/T)^M\operatorname{rank}_T$ for evaluation maps follows from the description of the standard monomials (Macaulay). The Jacobian formula for Lagrange functions on the zeros of a system (Lemma 3.3) is classical (Jacobi, Kronecker).

*New as far as I can tell.* Lemma 2.1 (a lower bound for the *number* of large singular values of evaluation maps at a lower degree, without any separation of the nodes); the passage from peaks to well-conditioned points (Proposition 3.4), in particular the use of the field itself to build Lagrange functions; the sorting by heights; Theorems 1–3, 5–7 and Corollary 4 for $m\ge3$, and Theorem 5 also for $m=2$.

*Searches (22 December 2026, 04:00–04:06 PT; partly repeated from the N095 sheet).* arXiv (nodal and concentration, Bargmann–Fock, Kostlan, components of random polynomials, multivariate Vandermonde matrices and singular values, Hilbert functions), two general web searches. No result on the upper tail of component counts for non-eigenfunction ensembles was found. The December 2026 sweeps of the project (`catalog/recheck/sweep2_C2.md`, `sweep3_E.md`, `sweep3_G_he.md`; arXiv listings up to 21 December 2026) have no hit on this question either. The literature on multivariate Vandermonde matrices (Kunis, Nagel, Möller, Peter, von der Ohe 2017–2021; arXiv:2601.13915) bounds the smallest singular value under separation or cluster conditions, and arXiv:2610.24670 (October 2026) finds the asymptotic size of all singular values for well separated clusters of small diameter. I found no statement like Lemma 2.1, which compares two degrees and has no condition on the nodes. (An automatic summary of one search attributed a volume-speed upper tail to McAuley and a theorem on Kostlan's ensemble to Rozenshein. Both are wrong: the sources were checked. Three of the arXiv queries — nodal and exponential concentration, Bargmann–Fock and concentration, large deviations of components — returned no answer from the server, also when they were repeated.)

## 14. Steps an auditor should attack hardest

1. **Lemma 2.1**: the identity for the Hilbert–Schmidt norm, inequality (2.2), and the role of the weight $w$ (the products $g_0e_{\beta'}$ lie in $\mathcal L_{3t/2}$, where $w\ge1$). Everything rests on it.
2. **Corollary 2.3 in Proposition 3.4**: that $l$ is a constant ($C_*$ must not depend on $l$), and that the loss $\Lambda$ is a small multiple of $h$, while $k$ loses only a power of $\log h$.
3. **Lemma 3.2**: the point $x$ is not the peak; $|u(x)|\le|u(y)|$ uses that the peak is the maximum over its component. The random $\xi$ is the same for all peaks of one ball and independent for different balls.
4. **Lemma 3.3**: $L_x(x')=0$ for *all* other selected points, for a function $u$ that is not a polynomial.
5. **Proposition 4.2, Step 3**: the choice of $a$, then $l$, then $\vartheta$, $L_1$; (P3) is used with $r'=r$; no decay of correlations is used, only the decay of the test functions.
6. **Proposition 4.2, Step 4**: the density of $(\nabla\varphi_i,u_i)$, the factor $2^{|I|}$ for the random $\xi$, measurability.
7. **Proposition 5.1**: the number of balls is at most $|\mathcal C|$ for every class; the sum over $j$; the energies.
8. **Proposition 6.1**: the determinant (6.4), the degree $M(n+2)$, the parity argument for Kostlan's ensemble, and that $h\ge\kappa_1L^q$ makes all factors $e^{CL^q(2/3)^{l'}}$ harmless.
9. **Section 9**: the norm of the shift $h$ (it must be at most a power of $d$ although $h\approx\ell$ with an error $e^{-cd\log d}$), and the small ball probabilities (Anderson's and Šidák's inequalities).
10. **Sections 7, 8, 10**: that the cited proofs use the weaker core estimate exactly once, and that all other exceptional events there have the speed of the volume. ([BF] §11.5 needs the faces of the tiles only through means. This is why no core estimate on faces is needed.)

## 15. Proposed text for the N095 sheet (LaTeX)

*New item (30):*

```latex
\item[(30)] \emph{The upper tail at the natural speed in every dimension.} Let $m\ge2$ and $\ell\in\R$.
(a) Let $F$ be a field as in (26) (spectral density between two Gaussians, for instance the Bargmann--Fock field) or a field $q*W$ as in the first part of (25) ($q$ analytic in a strip and $\int e^{-b|\xi|}|\hat q(\xi)|^{-2}d\xi<\infty$ for some $b$), and let
$S\ni0$ be a bounded open convex set. For every $\varepsilon>0$ there are $c,C>0$ and $R_0<\infty$ with
\[
\P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}\qquad(R\ge R_0).
\]
With the lower tail of (11) and (16) this gives $\P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$, the bound asked for
in part (a) of the Problem; for the Bargmann--Fock field the order $R^m$ is exact in both directions. The same upper tail, and with (16) the same two-sided bound, holds at the level $0$ and for cubes for the
stationary fields of (28) with a bounded, compactly supported spectral density that is bounded below on some ball.
(b) For Kostlan's ensemble, with $V_n=\operatorname{vol}(\mathbb S^m)n^{m/2}$, $\P\{|N(f_n-\ell)-\nu_{BF}(\ell)V_n|>\varepsilon V_n\}\le Ce^{-cn^{m/2}}$ for all $n\ge1$; the
order $n^{m/2}$ is exact, at the level $0$ in both directions by (8) and (27). For all ensembles of (28) on $\mathbb T^m$ and $\mathbb S^m$, $\P\{|N(f_T-\ell)-\E N(f_T-\ell)|>\varepsilon T^m\}\le Ce^{-cT^m}$ for all $T\ge1$; for random trigonometric polynomials
with flat coefficients on a cube, a ball or an annulus, and for the band-limited ensembles of (19) with $V=0$ on $\mathbb S^m$, the mean is $(\nu\operatorname{vol}(M)+o(1))T^m$ at the level $0$. So part (b) of the
Problem holds for these ensembles in every dimension.
As $N^{\ge\delta}\le N$, all these upper tails hold also for the components of diameter at least $\delta$ (in natural units), with the same constants $\nu$.
(c) \emph{The cost of many components in one cell.} For the fields of (26) and of the first part of (25), every $\ell\in\R$ and every bounded, open, non-empty $U\subset\R^m$ there are $c,C,p>0$ with
\[
\exp(-C\kappa^{1+1/m}\log\kappa)\le\P\{N(F-\ell;U)\ge\kappa\}\le C\exp\bigl(-c\,\kappa^{1+1/m}(\log\kappa)^{-p}\bigr)\qquad(\kappa\ge2).
\]
```

*Proof in brief:*

```latex
(30): choose for every component a peak as in (26), and sort the peaks by their height $h=\log(1/|F-\ell|)$. Fix a class of heights $[h,2h]$ and a ball of radius of order $\sqrt h$
(of order $h$ for functions of exponential type) with $\mathcal K$ such peaks. In the nodal domain of each peak there is a point $x$ at which the gradient of $\varphi=\chi(F-\ell)$, $\chi$ a cut-off
polynomial, has a prescribed tiny value $\xi$; for a random $\xi$ the Hessian at most of these points is not too small. For two such points $x\ne x'$ the averaged Hessian
$\int_0^1D^2\varphi(x+s(x'-x))\,ds$ annihilates $x'-x$. So $z\mapsto\det\int_0^1D^2\varphi(x+s(z-x))\,ds$, divided by $\det D^2\varphi(x)$, is a Lagrange function: it is $1$ at $x$ and $0$ at all the
other points. It is analytic with the bound $e^{Ch}$, so it is close to a polynomial of degree $Ch$. Hence the evaluations at the $\mathcal K$ points are independent on the
polynomials of degree $Ch$, with singular values at least $e^{-Ch}$. The main lemma passes to a small degree: if at most $k$ singular values of the evaluation on polynomials of degree $t$
are $\ge\eta$, then at most $C(\log t)^mk$ singular values on the polynomials of degree $\frac32t$ are $\ge Ct^C\eta^2$. (Consider the bilinear form $(p,p')\mapsto\sum_xc_xp(x)p'(x)$ on polynomials of
degree $t/2$ and $t$; on the product of two spaces of codimension $k$ it is at most $\eta^2$, and Bessel's inequality bounds the Hilbert--Schmidt norm of the rest.) Iterating it a bounded number of
times one finds $k\ge c\mathcal K(\log h)^{-p}$ of the points and Lagrange functions for them of degree at most $\epsilon h$ and size at most $e^{\epsilon h}$. Their squares, multiplied by a window,
bound the joint density of the values and gradients of $F$ at these points by $e^{\epsilon hk}$, jointly for separated balls, and by the Kac--Rice inequality the probability of $\mathcal K$ such peaks in the ball is at most $e^{-ckh}$.
So outside an event of probability $e^{-cR^m}$ the peaks of height at least $h_0$ are at most $\varepsilon R^m$, and the peaks of smaller height are bounded in number in every unit cell. On compact manifolds the heights
above $cn$ (or $cT$) are treated with exact algebra, since there the functions are polynomials. The rest of the proof is that of (26)--(28). For the upper bound in (c) note that at most $\kappa/2$ of $\kappa$ peaks in $U$ have a height below $c\kappa^{1/m}$. For the lower bound shift the field by a function
that is close to $\ell+\epsilon T$ on $U$, where $T$ is a sum of Chebyshev polynomials (or cosines) in the single variables of degree $d\asymp\kappa^{1/m}$, and bound the probability of $\sup_U|F|\le\epsilon/8$ from below.
```

*Novelty and credit:*

```latex
(30) is new as far as we can tell. The speed $R^2$ of (25)--(28) was the best known in dimension $m\ge3$; for fields that are not eigenfunctions the only bounds for the upper tail of the
component count that we found in the literature are super-polynomial \cite{McA26}. The reduction to the count of peaks and the treatment of the bulk by Gaussian isoperimetry are those of (25)--(28) and go back to \cite{NS09}. The Jacobian formula for the
Lagrange functions is classical (Jacobi, Kronecker). New are the comparison of the singular values of an evaluation map at two degrees, without any separation of the nodes, the passage from peaks to
well-conditioned points, and the sorting by heights.
```

No new entry of the bibliography is needed.

*Changes elsewhere on the sheet.*
- *Head ("Our progress") and "Answer".* The upper tail holds at the natural speeds $R^m$, $n^{m/2}$, $L^m$, $T^m$ in every dimension for these classes. Delete "for these fields and ensembles the natural speed of the upper tail remains open when $m\ge3$", and in the head the first item after "*Open:*" ("the upper tail at the natural speed in dimensions $m\ge3$ for analytic fields, for instance the Bargmann–Fock field, and for the ensembles of part (b)").
- *"Still open".* (i) The passage "*in dimensions $m\ge3$*, the upper tail at the natural speeds: …, where we have the speeds $R^2$ ($R$ in (12)), $n$ and $T^2$" becomes "*in dimensions $m\ge3$*, the upper tail at the natural speed $R^m$ for the fields of (12) that are not covered by (30), where we have the speed $R$ (and $R^2$ for the last class in (25))". (ii) Delete the sentence "In (25)–(28) the natural speed would follow, by the proofs, from joint exponential tails … of great $k$-spheres, $2\le k\le m-1$, for Kostlan's ensemble"; it is settled by (30), also for the components of diameter at least $\delta$. (iii) In "for one cube $Q$, the order of $-\log\mathbb P\{N(F-\ell;Q)\ge k\}$" keep only (29), and add that in (25) (first part) and (26) this order is $k^{1+1/m}$ up to powers of $\log k$, by (30)(c). (iv) What stays open in part (b): the real algebraic ensembles of (15) at the speed $d^{m/2}$, and the ensembles of (19) on other manifolds, for $V\ne0$ and for windows.

---

## Errata after the audit (22 December 2026, 07:09 PT)

Hostile audit A (`audit_hostile_A.md`) and blind reconstruction A (`blind_reconstruction_A.md`) found no gap; no proof is changed. Read the text above with these corrections.

- **F1 (Sections 13 and 15, credit).** McAuley's Corollary 2.5 is for covariances that decay faster than every power, and for $m\ge3$ it has a hypothesis on the decay of arm events that fails at the level $0$ of the Bargmann–Fock field. So for $m\ge3$ and $\ell=0$ no super-polynomial bound for the upper tail was known for this field.
- **F2 (Theorem 5, credit).** The rarefaction results of Gayet–Welschinger, Diatta–Lerario and Ancona bound the probability of a number of components of the maximal order $n^m$ by $e^{-cn}$. For $m=1$ and spectral measures that are compactly supported or Gaussian, Lakshmi Priya (IMRN 2023, Theorem 1.1 of arXiv:2012.10857) proved that at least $k$ zeros in an interval have the probability $e^{-k^2\log k}$, up to constants in the exponent; Theorem 5 is the analogue for $m\ge2$ up to a power of the logarithm.
- **F3 (Theorem 6).** For the fields of Theorem 3 the peaks are taken in the bounded nodal domains, one in each (it is enough to take those contained in $[0,R]^m$).
- **F4 (Theorem 3, Section 15).** For the stationary fields with compact spectrum this file proves only the level $0$ and cubes. Every level and all bounded open convex sets: supplement S3 of the hostile audit (see `AUDIT.md`).
- **E1 (derivation of (7.1)).** Use $\eta/(2C)$ in the place of $\eta/2$, where $|\mathcal C|\le CV$.
