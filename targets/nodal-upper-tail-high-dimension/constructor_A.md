Curated by Paata Ivanisvili

# The upper tail of the number of nodal components at the speed of the volume, in every dimension (N095)

Constructor A, target `nodal-upper-tail-high-dimension`. Tuesday 22 December 2026, started 02:54 PT.

**STATUS: PROVED (claimed; audit and blind reconstruction pending).**

**Answer in terms of the printed question.** For $m\ge3$ the open point was the upper tail for analytic fields: the known speed was $R^2$ ($n$, $L^2$, $T^2$), the natural one is $R^m$ ($n^{m/2}$, $L^m$, $T^m$). **The natural speed holds, in every dimension $m\ge2$ and at every level**, for the Bargmann–Fock field and all spectral densities between two Gaussians, for Kostlan's ensemble on $\mathbb S^m$, for random trigonometric polynomials on $\mathbb T^m$, for the band-limited ensembles on $\mathbb S^m$, and (at level $0$) for stationary fields with a bounded, compactly supported spectral density that is bounded below on some ball. With the known lower tails this is exponential concentration at the natural speed, in both directions, for the examples named in the question.

**Mechanism in one paragraph.** $\kappa$ components in a ball of radius $1$ cost about $\kappa^{1+1/m}$, not $\kappa^{2/m}$. Every component has a peak, a point where $|F|$ is maximal in the nodal domain inside. If there are many peaks, most of them have a tiny height $|F|=e^{-h}$. The question is how many independent conditions are imposed on $F$ by the smallness at $\kappa$ peaks. In exact algebra the answer is: a positive proportion of $\kappa$, even if only polynomials of small degree are used, because the standard monomials of a finite set form a lower set in $\mathbb N^m$. The new Lemma 2.1 is a robust version of this fact for singular values; its proof is half a page (Hilbert–Schmidt norm of a Hankel form and Bessel's inequality). The peaks are sorted by their height, and for the height $e^{-h}$ everything is done in balls of radius $\asymp\sqrt h$ (or $\asymp h$ for functions of exponential type).

---

## 0. Statements

$N(u;U)$ is the number of connected components of $\{u=0\}$ contained in $U$, and $N(u)=N(u;X)$ on a compact manifold $X$. $\mathbb P^*$ is outer probability.

> **Theorem 1 (Bargmann–Fock and spectral densities between two Gaussians).** Let $m\ge2$ and let $F$ be the centred stationary Gaussian field on $\mathbb R^m$ with an even spectral density $\varrho$, $c_\varrho e^{-a|\xi|^2}\le\varrho(\xi)\le C_\varrho e^{-b|\xi|^2}$ a.e. ($0<b\le a$, $0<c_\varrho\le C_\varrho$); the Bargmann–Fock field, with covariance $e^{-|x-y|^2/2}$, is the case $\varrho=(2\pi)^{-m/2}e^{-|\xi|^2/2}$. Let $\ell\in\mathbb R$, let $S\ni0$ be a bounded open convex set and $\nu(\ell)=\lim_{t\to\infty}t^{-m}\mathbb EN(F-\ell;(0,t)^m)$. For every $\varepsilon>0$ there are $c,C>0$ and $R_0$ with
> $$\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}\qquad(R\ge R_0).$$

> **Theorem 2 (the ensembles).** Let $m\ge2$, $\ell\in\mathbb R$, and let $f$ be one of the ensembles (K), (T), (S) of `paper/nodal-upper-tail-ensembles` (recalled in Section 7): Kostlan's ensemble of degree $n=L^2$ on $\mathbb S^m$, a trigonometric ensemble of degree $T=L$ on $\mathbb T^m$, a band-limited ensemble of degree $T=L$ on $\mathbb S^m$. For every $\varepsilon>0$ there are $c,C>0$, depending only on $\varepsilon,\ell,m$ and the constants of the ensemble, with
> $$\mathbb P\{N(f-\ell)\ge\mathbb EN(f-\ell)+\varepsilon L^m\}\le Ce^{-cL^m}\qquad(L\ge1).$$

> **Theorem 3 (stationary band-limited fields).** Let $F$ be a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, whose spectral density is bounded, compactly supported and bounded below by a positive constant on some ball, and let $\nu$ be its Nazarov–Sodin constant. For every $\varepsilon>0$ there are $c,C>0$ with $\mathbb P\{N(F;[0,R]^m)>(\nu+\varepsilon)R^m\}\le Ce^{-cR^m}$, $R\ge1$.

> **Corollary 4 (two-sided concentration at the natural speed).** (a) For $F$, $\ell$, $S$ as in Theorem 1: $\mathbb P\{|N(F-\ell;RS)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$; for the upper and for the lower tail the order $R^m$ is exact. (b) For the ensembles of Theorem 2: $\mathbb P\{|N(f-\ell)-\mathbb EN(f-\ell)|>\varepsilon L^m\}\le Ce^{-cL^m}$. In particular, for Kostlan's ensemble, with $\nu_{BF}(\ell)$ the constant $\nu(\ell)$ of the Bargmann–Fock field, $\mathbb P\{|n^{-m/2}N(f_n-\ell)-\nu_{BF}(\ell)\operatorname{vol}(\mathbb S^m)|>\varepsilon\}\le Ce^{-cn^{m/2}}$, and for random trigonometric polynomials with flat coefficients on a cube, ball or annulus of size $T$, $\mathbb P\{|T^{-m}N(f_T)-\nu(2\pi)^m|>\varepsilon\}\le Ce^{-cT^m}$.

> **Theorem 5 (the cost of $\kappa$ components in a ball of radius 1).** Let $F$ be the Bargmann–Fock field on $\mathbb R^m$, $m\ge2$, and $B=B(0,1)$. There are $C,c,p>0$ such that for all integers $\kappa\ge2$
> $$\exp(-C\kappa^{1+1/m}\log\kappa)\ \le\ \mathbb P\{N(F;B)\ge\kappa\}\ \le\ C\exp\Big(-c\,\frac{\kappa^{1+1/m}}{(\log\kappa)^p}\Big).$$

> **Theorem 6 (core estimate).** Let $(X,f,\ell)$ be as in Theorem 1, 2 or 3 and let $\kappa_a$ be the number of peaks of $f-\ell$ in the ball of radius $1$ (in natural units) about $a$. For every $\eta>0$ there are $C_0,c,C$ such that, for every finite set $\mathcal C\subset X$ with at most $k_0$ points in each ball of radius $1$ (Theorems 1, 3; the constants depend on $k_0$), $\mathbb P^*\{\sum_{a\in\mathcal C:\kappa_a\ge C_0}\kappa_a\ge\eta|\mathcal C|\}\le Ce^{-c|\mathcal C|}$; in the case of Theorem 2 this holds for large $L$ if $\mathcal C$ is a maximal set of points with mutual distances $\ge1$.

**What is new and what is used.** The passage from Theorem 6 to Theorems 1–3 is already in the repository, with the weaker input; it runs at the speed of the volume in every dimension:
- [E] = `paper/nodal-upper-tail-ensembles/main.tex` (final, passed two independent paper audits): properties (P1)–(P5) of the ensembles (K), (T), (S), and the proof of its Theorem 1.1 from its Proposition 5.2 (core estimate).
- [BF] = `targets/natural-upper-tail-bf/constructor_A.md` (audited): §11.5 (proof of the upper tail from its Theorem 2(i)), §12 (changes for general $\varrho$ and $\ell$).
- [BL] = `targets/natural-upper-tail-bandlimited/constructor_A.md` (audited): §8.7 and §10, case (R).

So the new content is Sections 2–6, 8, 9: the core estimate at the speed of the volume.

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemmas 2.1–2.6 (robust count of conditions) | [proved] |
| Lemmas 3.1–3.3, Proposition 3.4 (from peaks to interpolation points) | [proved] |
| Proposition 4.2 (one height class, separated balls) | [proved] |
| Proposition 5.1, Proposition 5.2 (low peaks; Theorem 6 for heights above $e^{-\kappa_1L^q}$) | [proved] |
| Proposition 6.1 (very low peaks, compact cases) | [proved] |
| Theorems 1, 2, 3, 6, Corollary 4 | [proved], given the audited files [E], [BF], [BL] |
| Theorem 5 | [proved] |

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

*$S_2$, $S_3$.* Put $\eta'=\sqrt2(t+1)^{M/2}\eta^2$ and let $\Phi\subset\mathbb C^Y$ be a subspace of dimension $\kappa'=N_Y(\frac32t,\eta')$ with $\sum_{|\alpha|_\infty\le3t/2}|\hat\phi_c(\alpha)|^2\ge\eta'^2|c|^2$ for $c\in\Phi$ (left singular vectors; the left side is the square of the norm of $\phi_c$ on $\mathcal L_{3t/2}$). Then $\|c\|_w\ge\eta'|c|$ on $\Phi$. Let $c^{(1)},\dots,c^{(\kappa')}$ be an orthonormal basis of $\Phi$ for the norm $\|\cdot\|_w$. For $g\in\mathcal L_{3t/2}$, the sum $\sum_j|\phi_{c^{(j)}}(g)|^2$ is the square of the norm of the functional $c\mapsto\phi_c(g)$ on $(\Phi,\|\cdot\|_w)$; as $\phi_c(g)=\sum_\alpha\hat g(\alpha)\hat\phi_c(\alpha)$, the Cauchy–Schwarz inequality gives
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
