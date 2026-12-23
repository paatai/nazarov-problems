Curated by Paata Ivanisvili

# Hostile audit of `constructor_A3.md` (N225, Question 2: stationary fields with a bounded spectral density, all levels)

Tuesday 22 December 2026. Early version 04:57 PT; this version 05:27 PT (two complete readings).

**Audited file:** `constructor_A3.md`, md5 8b9fb5b21f0bfe981418fbf254b2911a (04:56 PT, the version named in `MAIN_READY_A3.txt`). My two readings were of the version of 04:46 PT, md5 f063636eb2ce2803e9f22a1bc3f596b5; I then checked all differences: a more precise sentence on critical points on the faces in Lemma 4, a sentence on $\zeta_\infty^x$ in Proposition 3, and a remark that is not used. All three are correct. Quoted there: [I] = `constructor_A_v2.md`, md5 0201ecd6298b003a51612aaa080c7412; [II] = `constructor_A2_v2.md`, md5 43bff689fae940f7de32876adf176a1f (both are checked separately; I read the parts that are used); [BMM25] = D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and applications*, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025), read in the LaTeX source of arXiv:2303.07823 (complete); [NL6] = `targets/nodal-variance-lower/constructor_A6.md`, md5 9c156b87093b5e411728e4cdbdb99a17 (Theorem B of the sheet N225, verified). I opened no `blind_*` file of this target and not `audit_hostile_A.md`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (Bessel constant and spectral density) | **VALID** |
| Lemma 2 (local jumps), Proposition 3 (locality) | **VALID**; Proposition 3 given Section 11 of [I]. It is not needed for Theorem 13(a)–(c), see S1 |
| Lemmas 4, 5, 6 (derivative of the smoothed count, replacement) | **VALID** |
| Theorem 13(a) (variance formula, exact order $R^m$) | **VALID**; the lower bound is Theorem B of the sheet |
| Theorem 13(b) (central limit theorem) | **VALID** |
| Theorem 13(c) (convergence of the normalized variance) | **VALID** |
| Theorem 13(d), Corollary 14 (constant of [I]) | **VALID**, given Theorems 2, 3 and Lemma 9.2 of [I] |
| Novelty | new as far as I can tell (Section 7) |

No gap was found. The corrections in Section 5 are editorial. Two remarks matter for the sheet: Question 2 is about *balls*, the theorem about *cubes*; I give a proof for balls in Section 6 (E1). And the hypothesis (O) and Theorem 3 of [I] are superfluous for (a)–(c) (S1, S2).

## 2. What depends on what

| Step | Depends on |
|---|---|
| Lemma 1(a), first case | computation in [II, Section 10(b)] (checked here line by line; elementary) |
| Lemma 4 | [BMM25, Lemmas 1, 2 and (3)]; Kac–Rice formula with marks; Cameron–Martin formula |
| Lemma 5 | [BMM25, Theorem 2, Propositions 2 and 3] through [II, Section 10(a)] (checked here). Theorem 12 of [II] itself is used only for boundedness of $R^{-m}\operatorname{Var}N_R$, which also follows from Lemma 5 |
| Lemma 6, definition of $\mathsf j_\infty$ | Proposition 3, hence Section 11 of [I]; or, instead, only [BMM25, Lemma 3] (S1) |
| Section 4.1 | [I, Lemma 8.3], case of two functions, for mean $0$ (checked) |
| positivity in (a), normalization in (b), $\sigma^2>0$ in (c) | Theorem B(a) of the sheet N225: every level, both counts, cubes and balls, $C^3$ paths, non-singular spectral measure. This is exactly what is needed |
| Section 4.2 | [I, Lemma 8.3] and the estimate of matchings and stars in [I, Section 10, Step 1] (both checked); ergodicity (no atoms) |
| (d), Corollary 14 | [I], Theorems 2 and 3, Lemma 9.2 |

*Hypotheses of [BMM25].* Their Assumption 1: $C^3$ paths; derivatives of $K$ of order $\le2$ tend to $0$; the support of the spectral measure contains an open set or a sphere about $0$. All three follow from (B), (O) and Lemma 1(b). Their boxes include $\Lambda_R$, both counts and every level are allowed, and the constants in Propositions 2 and 3 depend only on the field and the level. I read their proofs of the bounds near the diagonal (Lemmas on the determinant and on the conditional mean at a level $\ell\ne0$) and found them correct.

## 3. The points of attack

**(1) Positivity at every level.** If $c^2V_R=o(R^m)$ and $\sigma_o^2=0$, then $\operatorname{Var}N_R=o(R^m)$, which Theorem B excludes. So the two parts cannot degenerate together. The theorem does not say which part is positive, and it should not: at the nodal level $c=0$, and for $\rho$ vanishing near $0$ one has $V_R=o(R^m)$, so $\sigma_o^2>0$ in these cases.

**(2) Continuity of the density at $0$.** Needed only in (c) and only if $c\ne0$. It cannot be dropped: $V_R=\int|\widehat{\mathbf 1_\Lambda}|^2\rho$, and for $\rho$ that takes two values on alternating annuli $\{2^{-2^{k+1}}\le|\xi|<2^{-2^k}\}$ the quotient $R^{-m}V_R$ oscillates. So $R^{-m}\operatorname{Var}N_R$ converges if and only if $c=0$ or $R^{-m}V_R$ converges.

**(3) Boundary.** Faces of dimension $\ge1$ are in the measure $v$ and contribute $O(R^{m-1})$ in Lemmas 5 and 6. Vertices: when the value at a vertex passes $\ell$, only components that touch $\partial\Lambda_R$ change ([BMM25], remark after the special case of the formula for topological events). Interior critical points within distance $\varrho$ of the boundary contribute $C_s\varrho R^{m-1}$.

**(4) The central limit theorem.** There is no fourth-moment or martingale argument; it is Stein's method: $\mathbb E[(S-\mathbb ES)\phi(S)]=\mathbb E[\phi'(S)\Gamma]$, $\Gamma=\langle DS,-DL^{-1}S\rangle$, and $\mathbb E|\Gamma-\mathbb E\Gamma|=o(R^m)$. I checked the three parts of $\Gamma$. The mixed term is the delicate one at levels $\ell\ne0$: $\int|K|=\infty$, so $g_R=K*\mathbf 1_\Lambda$ may be unbounded, but $\|g_R\|_{L^2(\Lambda)}^2\le CR^m$ because $\rho$ is bounded, and Young's inequality with the exponents $\frac43,2,\frac43$ gives $C_\varepsilon R^{3m/2}=o(R^{2m})$. In the far part of the quadratic term the matching $\{pp'\},\{qq'\}$ gives $C_\varepsilon\eta(b)R^{2m}$ and the star $C_\varepsilon\eta(b)^{3/2}R^{3m/2}$; both use $K\in L^2$ and nothing else. The near part converges by the ergodic theorem.

**(5) Integrability of the critical point intensities.** $\int_0^1\int_{|u|\le1}\hat I_t(0,u)\,du\,dt<\infty$ in every dimension $m\ge2$: the density is at most $C(1-t)^{-1/2}(1-t+|u|^2)^{-m/2}$, so the inner integral is at most $C(1-t)^{-1/2}\log\frac e{1-t}$. At $\ell\ne0$ one needs in addition that the conditional mean of the Hessian stays bounded as $u\to0$, $t\to1$; this is the lemma of [BMM25] on $\operatorname{Var}[f(0)\,|\,f^t(x)-f(0),\nabla f(0),\nabla f^t(x)]$. I repeated its proof.

**(6) All $m\ge2$.** Nothing in the proof depends on $m$ except the Morse theory in Lemma 2: for $\{F\ge\ell\}$ a critical point with $n_+\ge2$ does not change the number of components, $n_+=0$ is a birth, $n_+=1$ joins at most two components. For $\{F=\ell\}$ I checked $m=2$ (two arcs are replaced by two arcs) and $m\ge3$ separately.

## 4. Line-by-line checks

*Lemma 1.* (a) duality and Schur's test in both cases; the points $q_p$ need not be separated, but every unit ball contains at most $C$ of them. (b) (1.1) with $\phi(x)=r^m\theta(rx)e^{i\xi_0\cdot x}$ gives $\mu(B(\xi_0,r))\le CB_Fr^m$ for all $r$; so $\mu$ has a bounded density.

*Lemma 2.* $\mathsf G_\varrho\subset\mathsf{Good}_\varrho$ by the proof of [I, Lemma 11.1]. In (b), case $n_+=1$: since $g\notin\mathsf T_\varrho$, one of the two components in $\bar B_\varrho$ does not reach $\partial B_\varrho$, so it is a counted component, and the number drops by exactly $1$, whether or not the other component is counted.

*Proposition 3.* (The remark after it is correct too: $\mathsf{Good}_\varrho=\mathsf G_\varrho$ by the separation argument, and for almost every $\ell$ the claim follows from the statement of Theorem 3 of [I] by adding a random constant.) I went through [I, Sections 11.2 and 11.3] with the level $\ell$: (11.3) becomes $p_U(\ell,0)\,\mathbb E\psi(G^\ell)$; the conditional means that appear are bounded; the martingale argument uses only the law of the resampled variables $\zeta_i$. The symmetry of the law is used only in Lemma 11.1, and there the constructor uses that $-G^\ell$ has the law of $G^{-\ell}$.

*Lemma 4.* $(u,x)\mapsto(A_u(x)-\ell,\nabla_xA_u(x))$ has at a zero the Jacobian $\pm s\,h(x)\det\nabla_x^2A_u(x)$. Two events at the same time, points of a face that are critical along a face of higher dimension, and degenerate events have too many conditions. The mark is $\sigma_x(A_u)\operatorname{sgn}h(x)$, so the factor $|s\,h(x)|$ of the Kac–Rice formula becomes $s\,h(x)$. The two expressions for $S(F+\varepsilon h)-S(F)$ agree for every $\varepsilon$; division by $\varepsilon$ and continuity of translations in $L^1$ give the claim.

*Lemma 5.* $\mathbb E[N_RS]=\Phi(s)$, $\mathbb ES^2=\Phi(s^2)\le\Phi(s)$. The bound for $\Phi'$ on cubes $Q_a\times Q_a$; interior pairs by Proposition 3, the others by Proposition 2 of [BMM25].

*Lemma 6.* (3.1) with $q=2$; $|\sigma_x-\mathsf j_\infty|\le2$; first $R\to\infty$, then $\varrho\to\infty$.

*Section 4.1.* $\operatorname{Var}S=\int_0^1\mathbb E\langle DS(F),DS(F^r)\rangle dr$ (chaos expansion). The mixed terms vanish because $\mathbb E\Theta^o=0$. The convergence of $\tau_s$ and of $R^{-m}(\operatorname{Var}N_R-c^2V_R)$: the upper and the lower limit differ by at most $C(\delta(s)^{1/2}+1-s^2)$. $\tau_s\ge0$ because the first chaos of $S$ alone has the variance $s^2c^2V_R+o(R^m)$.

*Section 4.2.* See (4) above. The passage from $S$ to $N_R$: $L^2$ distance of the normalized variables $\le C\delta(s)^{1/2}$.

*Corollary 14.* The norm of the Gram matrix $(K_L(q_z,q_{z'}))$ is at most $B_L$; pass to the limit for finite sets.

*Attempts to break the statement.* (i) $\rho=\mathbf 1_{\{\alpha\le|\xi|\le1\}}$: $K$ of order $|x|^{-(m+1)/2}$, consistent with $\sigma^2>0$ and no logarithm, because the parts of order $1$ (at $\ell=0$) and all square integrable kernels are harmless. (ii) The random plane wave ($m=2$, $B_F=\infty$): $V_R=O(R)$, but at the levels $\ell\ne0$ with $\nu_\star'(\ell)\ne0$ the variance has the order $R^3$ (Theorem A of the sheet), because the second chaos is large. So a condition like (B) is essential; the proof uses it in (3.2). (iii) $\rho$ unbounded at $0$: $V_R\gg R^m$, in agreement with item (9) of the sheet. (iv) Atoms or a singular part of $\mu$ are excluded by Lemma 1(b).

*Numerical test* (`code_audit_A3/variance_windows.py`; $m=2$, $\rho=$ const on $\{\alpha\le|\xi|\le1\}$, $\alpha=0$ and $0.8$; squares and discs of side, respectively diameter, $25$ to $201$, 600 independent fields, disjoint windows, statistical error about 3 %): for $\alpha=0$ and the nodal set $\operatorname{Var}N/\text{area}=0.0013,\,0.0017,\,0.0021,\,0.0023$ for the sides $25,50,101,201$, and the same for discs within the errors; the increments decrease like $1/R$, as a boundary term does. For $\{F\ge\ell\}$, $\ell=0.5$: $0.0030,\,0.0041,\,0.0046,\,0.0050$; the regression coefficient of $N$ on $\int F$ at the side $201$ is $-0.0102$, against $-\nu_\star'(\ell)=-0.0097$ from windows of the same size (R1), and $c^2\operatorname{Var}\int F$ is about a quarter of the variance. For $\alpha=0.8$, where $\rho=0$ near $0$, $\operatorname{Var}\int F/\text{area}$ decreases like $1/R$ from $0.54$ to $0.05$, while $\operatorname{Var}N/\text{area}$ converges: $0.0013,\,0.0020,\,0.0023,\,0.0024$ at $\ell=0$ and $0.0040,\,0.0049,\,0.0053,\,0.0054$ at $\ell=0.5$. Skewness and excess kurtosis decrease in all cases, to at most $0.26$ and $0.31$ in modulus at the side $201$.

## 5. Corrections (editorial)

- **F1** (Lemma 2(b)). Assume also that $A\ne\ell$ at the vertices of $\Lambda_R$. (This holds almost surely.)
- **F2** (heading, Sections 5 and 8). Question 2 is about the number of components in *balls*. As it stands, Theorem 13 answers it for cubes. For balls see E1.
- **F3** (Section 6). The number "Theorem 2.3" of [McA26] refers to version 2 (February 2026); in version 1 it is Theorem 2.5. It assumes $C^4$ paths and that $\sup_{|y-x|\le1}|K(y)|$ is integrable.
- **F4** (Section 2). The sentence "one of the two components in $\bar B_\varrho$, say $\mathcal C_1$, does not meet $\partial B_\varrho$, since $g\notin\mathsf T_\varrho$" is right, but only for $\mathsf D_1,\mathsf D_2$ in different components of the set in $\bar B_\varrho$, which is the case considered there.

## 6. Simplifications and an extension (mine)

**S1. Theorem 3 of [I] is not needed for (a)–(c).** [BMM25, Lemma 3]: *if $g\in C^2(\mathbb R^m)$ has a non-degenerate critical point at $0$ with the value $0$, there are $r(g)<\infty$ and $\mathsf j_\infty(g)\in\{-1,0,1\}$ such that the critical point changes the count in every box $\supset\bar B_{r(g)}$ by $\mathsf j_\infty(g)$.* The reason is simple and works for every bounded open set $\mathcal D\supset\bar B_{r(g)}$: outside a small ball $W$ about $0$ the sets $\{g\pm\varepsilon p=0\}$ have finitely many pieces that start on $\partial W$ ("arms"); choose $r(g)$ such that the bounded arms lie in $B_{r(g)}$; a component that meets $W$ is contained in $\mathcal D$ if and only if all its arms are bounded, and this does not depend on $\mathcal D$. (The same for $\{g\pm\varepsilon p\ge0\}$.) As $G^\ell$ has almost surely a non-degenerate critical point at $0$, $\mathbb P(r(G^\ell)>\varrho)\to0$ as $\varrho\to\infty$. So in the proof of Lemma 6 replace $\{G^\ell\notin\mathsf G_\varrho\}$ by $\{r(G^\ell)>\varrho\}$. Two unbounded components that join do no harm in $\mathbb R^m$, since both leave every box. (On closed manifolds they do, and there [I] needs its Theorem 3.)

**S2. Hypothesis (O) can be dropped in (a)–(c).** Under (B), $\mu$ has a density $\rho\ne0$. A finite sum $\sum P_j(\xi)e^{ix_j\cdot\xi}$ that vanishes on $\{\rho>0\}$, a set of positive measure, vanishes identically. So all non-degeneracy statements hold; [BMM25] use their condition on the support only through three of them (remark in their appendix). Theorem B needs only a non-singular $\mu$. With S1 nothing else uses (O).

**R1. The constant $c$.** *$c_\star(\ell)=-\nu_\star'(\ell)$ for almost every $\ell$, where $\nu_\star(\ell)$ is the mean number of components per unit volume; with Proposition 3, $\nu_\star\in C^1(\mathbb R)$ and this holds for every $\ell$.* Proof: let the level run from $\ell$ to $\ell'$. By the Kac–Rice formula $\mathbb EN_R(\ell')-\mathbb EN_R(\ell)=-\int_\ell^{\ell'}\int\mathsf p_x(u)\,\mathbb E[\sigma_x(F)|\det\nabla_x^2F(x)|\,|\,F(x)=u,\nabla_xF(x)=0]\,dv(x)du$. Divide by $R^m$; as in Lemma 6 the inner integral converges to $c_\star(u)$, boundedly for $u$ in compact sets. So $\nu_\star(\ell')-\nu_\star(\ell)=-\int_\ell^{\ell'}c_\star$. If $\mathbb P(G^\ell\in\mathsf G_\varrho)\to1$, then $\mathsf j_\infty(G^u)\to\mathsf j_\infty(G^\ell)$ almost surely as $u\to\ell$ ($G^u-G^\ell$ is a small deterministic function), so $c_\star$ is continuous. $\square$ Hence $\operatorname{Var}N_R=\nu_\star'(\ell)^2\operatorname{Var}\int_{\Lambda_R}F+\sigma_o^2R^m+o(R^m)$.

**E1. Balls.** *Let $F$ have $C^3$ paths, $K(0)>0$ and $B_F<\infty$. Let $D_R$ be the open ball of radius $R$, $N_R^\circ$ the number of the components of $\{F=\ell\}$ (of $\{F\ge\ell\}$) contained in $D_R$, and $V_R^\circ=\operatorname{Var}\int_{D_R}F$. Then Theorem 13(a)–(c) holds with $N_R^\circ$, $V_R^\circ$, $|D_R|$ in place of $N_R$, $V_R$, $R^m$ and with the same constants $c$, $\sigma_o^2$. In particular $\operatorname{Var}N(R;F)\sim\sigma^2\operatorname{vol}B(R)$ with $\sigma^2>0$, and the central limit theorem, for the nodal count of Question 2.*

*Proof.* Let $\mathcal S_R=\partial D_R$, $R\ge1$, $v$ = Lebesgue measure on $D_R$ + surface measure on $\mathcal S_R$. For $x\in\mathcal S_R$ let $\nabla_x$, $\nabla_x^2$ be the gradient and the Hessian of the restriction to $\mathcal S_R$; $\nabla_x^2A$ is the restriction of $D^2A(x)$ to the tangent space minus $\frac1R\partial_nA(x)I$. (3.1), (3.2) hold with constants independent of $R\ge1$. $N_R^\circ\in L^2$, because it is at most the number of critical points in a cube.

*Step 1 (Lemma 4 for balls).* Along $A_u=A+ush$ the count changes only at events, each time by a number in $\{-1,0,1\}$; this is [NL6, Lemma 4.1], which covers the ball. For given $A$ with one event at $x$ the number $\sigma_x(A)=N_R^\circ(A+\varepsilon p)-N_R^\circ(A-\varepsilon p)$ does not depend on $p$, $p(x)>0$, and on small $\varepsilon$ (join two choices $p_0,p_1$ by $p_\theta$ and use the isotopy principle). The rest of the proof of Lemma 4 is unchanged. So $DS=s\,\mathcal I[\theta_s]$, $\theta_s(x)=\langle\sigma_x(A)|\det\nabla_x^2A(x)|\rangle_x$, $\mathcal I[\varphi]=\int\varphi(x)K(x-\cdot)dv(x)$.

*Step 2 (Lemma 5 for balls; [BMM25, Theorem 2] is not needed).* Let $\Phi(t)=\mathbb E[N_R^\circ(F)N_R^\circ(F^t)]=\sum_qt^q\,\mathbb E|J_qN_R^\circ|^2$, $J_q$ the projection to the chaos of order $q$. $\Phi$ is continuous on $[0,1]$. By Step 1 with $s=\sqrt t$, $\sum_qq\,t^q\mathbb E|J_qN_R^\circ|^2=\mathbb E\|DS\|^2=t\,\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2$. Hence for $0<t<1$
$$\Phi'(t)=\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2\le CB_F\sum_a\mathbb E\Big(\int_{Q_a}|\theta_{\sqrt t}|\,dv\Big)^2\le CB_F\sum_a\iint_{Q_a\times Q_a}I_t(x,y)\,dv(x)dv(y),$$
$Q_a$ cubes of diameter $\frac12$ that cover $\mathbb R^m$, and $I_t(x,y)$ the density at $(\ell,0,\ell,0)$ of $(Y_1,Y_2^t)=(F(x),\nabla_xF(x),F^t(y),\nabla_yF^t(y))$ times the conditional mean of $|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|$; for given $F$ two independent copies of $\sqrt tF+\sqrt{1-t}F'$ have the joint law of $(F,F^t)$. *Claim: for $0<|x-y|\le\frac12$*
$$I_t(x,y)\le C(1-t)^{-1/2}\big(1-t+|x-y|^2\big)^{-k/2},\qquad k=m\text{ if }x,y\in D_R,\quad k=m-1\text{ otherwise,}$$
*with $C$ independent of $R\ge1$.* The claim gives $\Phi'(t)\le CR^m(1-t)^{-1/2}\log\frac e{1-t}$: the integral over $y$ is at most $C\log\frac e{1-t}$ if $x,y$ are both in $D_R$ or both on $\mathcal S_R$, and at most $C$ if $x\in\mathcal S_R$, $y\in D_R$. So $\mathbb E|N_R^\circ-S|^2\le\Phi(1)-\Phi(s)\le\delta(s)R^m$ with $\delta(s)\to0$ as $s\to1$, for all $R\ge1$.
*Proof of the claim.* (i) Let $\rho_1\ge\rho_2\ge\dots$ be the canonical correlations of $Y_1$ and $Y_2=(F(y),\nabla_yF(y))$; there are $k+1$ of them. $\det\operatorname{Cov}(Y_1,Y_2^t)=\det\operatorname{Cov}Y_1\det\operatorname{Cov}Y_2\prod_i(1-t^2\rho_i^2)$, and $\det\operatorname{Cov}Y_i\ge c$. By Courant and Fischer $1-\rho_2^2$ is at least the minimum of $\operatorname{Var}(Z|Y_1)/\operatorname{Var}Z$ over the functionals $Z=w\cdot\nabla F(y)$, and $\operatorname{Var}(Z|Y_1)\ge\operatorname{Var}(Z|F(x),\nabla F(x))\ge c|w|^2|x-y|^2$: for small $|x-y|$ by Taylor's formula ($C^3$ paths) and the non-degeneracy of $(F(0),\nabla F(0),D^2F(0))$, for the other $x,y$ by the non-degeneracy of $(F(x),\nabla F(x),F(y),\nabla F(y))$ and compactness. So $\prod_i(1-t^2\rho_i^2)\ge(1-t^2)(1-t^2+ct^2|x-y|^2)^k\ge c(1-t)(1-t+|x-y|^2)^k$. (ii) The entries of the Hessians have bounded variances. For the conditional means: $|\mathbb E[Z|Y=y_0]|\le(\operatorname{Var}Z)^{1/2}(y_0^T\operatorname{Cov}(Y)^{-1}y_0)^{1/2}$, and the quadratic form is the smallest variance of an element $Z'$ of the Gaussian space with $\mathbb E[Z'Y]=y_0$. It does not decrease if the tangential gradients are replaced by the full ones, with the value $0$; then for $y_0=(\ell,0,\ell,0)$ it equals $\ell^2/\operatorname{Var}[F(x)\,|\,F^t(y)-F(x),\nabla F(x),\nabla F^t(y)]$, which is bounded by [BMM25, proof of the lemma on the conditional mean]. $\square$

*Step 3 (Lemma 6 for balls).* By S1, for $x\in D_R$ with distance $>\varrho$ from $\mathcal S_R$, $\sigma_x(A)=\mathsf j_\infty(A(x+\cdot)-\ell)$ except on an event of conditional probability $\le\mathbb P(r(G^\ell)>\varrho)$. The sphere contributes $\le C_sR^{m-1}$ to $\mathbb E\int|\theta|^2dv$. So $DS=s\,\mathcal I[\Theta\mathbf 1_{D_R}]+E_R$, $\mathbb E\|E_R\|^2=o(R^m)$, with the same $\Theta$ as for cubes.

*Step 4.* Section 4 of the file uses about $\Lambda_R$ only that $|\Lambda_R\triangle(\Lambda_R+u)|=o(R^m)$ for fixed $u$, the operator norms of the kernels, the mean ergodic theorem, and the lower bound for the variance. All this is true for $D_R$ (Theorem B(a) includes balls). In (c), $|D_R|^{-1}|\widehat{\mathbf 1_{D_R}}|^2$ has the integral $(2\pi)^m$ and concentrates at $0$. $\square$

*Remark.* The same steps with faces in place of the sphere prove Lemma 5 for cubes without [BMM25, Theorem 2]; and Lemma 4 contains the variance formula of [BMM25]: $\Phi'(t)=\iint K(x-y)\,\mathbb E[\theta_{\sqrt t}(x)\theta_{\sqrt t}(y)]\,dv\,dv$.

E1, S1, S2 and R1 were checked by me only. E1 should be read by a second person before it goes on the sheet, because it changes the answer from "in cubes" to "as asked".

## 7. Literature and novelty

- [BMM25], Theorem 3: $\operatorname{Var}N_R=\sigma^2R^d+o(R^d)$ for $K\in L^1$ (boxes); Theorem 4: upper bound with $\int\tilde K$. No central limit theorem. For oscillating long-range correlations "it is unclear whether a CLT holds".
- M. McAuley, arXiv:2601.04002v2 (25 February 2026), Theorem 2.3: variance asymptotics and central limit theorem for $\tilde K\in L^1$ and $C^4$ paths. "For fields with slower covariance decay (i.e., long-range dependence), precise asymptotics have not been established."
- D. Beliaev, M. McAuley, S. Muirhead, Ann. Probab. 52 (2024): $F=q*W$, $|\partial^\alpha q|\le c|x|^{-\beta}$, $\beta>9d$. C. Hirsch, R. Lachièze-Rey, Ann. Appl. Probab. 36 (2026): Betti numbers, $\eta>255d^2$, levels away from the critical ones.
- Local functionals (nodal volume, critical points) with $K\in L^2$: e.g. L. Gass, arXiv:2501.07356, Theorem 1.7. For $d=1$ the count is local, and conditions of the type $K,K''\in L^2$ are classical (Malevich 1969, Cuzick 1976, Slud 1994). T. L. Malevich's work in dimension $2$ concerns the mean number of contours (1972) and the central limit theorem for their length (Theory Probab. Appl. 19 (1974)), according to the abstract and to later descriptions, not the variance of the number. (I did not open these four older papers; of Hirsch–Lachièze-Rey and Gass I read the statements only.)
- *Searches (04:53–05:02 PT):* five web searches (component counts with non-integrable covariance; band-limited waves and Stein's method; Malevich; Hirsch and Lachièze-Rey; Muirhead 2023–2024) and two arXiv listings (components of level or excursion sets with variance; nodal components with central limit theorem). No theorem for the component count without integrable covariance was found, except the lattice Gaussian free field (McAuley–Muirhead, arXiv:2501.14707), which is another regime.
- *Novelty verdict:* Theorem 13 is new as far as I can tell. The method (derivative of the smoothed count by the Kac–Rice formula, approximation by functions of finitely many values, Stein's bound) is a combination of known tools; what makes the step from $K\in L^1$ to a bounded density possible is the $L^2$ boundedness of the convolution with $K$.

## 8. What may be claimed

Accepted wording for the sheet N225:

> **Theorem C (Q2, bounded spectral densities: asymptotic formula and central limit theorem at every level).** Let $d\ge2$, and let $F$ be a stationary centred Gaussian field on $\mathbb R^d$ with $C^3$ paths whose spectral measure has a density $\rho$ such that $\sum_{z\in\mathbb Z^d}\sup_{z+[0,1]^d}\rho<\infty$ and $\rho\ge\varepsilon>0$ on some open set. Let $D_R$ be the open cube of side $R$, and let $N_\star(R)$ be the number of the components of $\{F=\ell\}$ ($\star=\mathrm{LS}$) or of $\{F\ge\ell\}$ ($\star=\mathrm{ES}$) contained in $D_R$. For every $\ell$ there are $c_\star(\ell)\in\mathbb R$ and $\sigma_o^2\ge0$ with
> $$\operatorname{Var}N_\star(R)=c_\star(\ell)^2\operatorname{Var}\int_{D_R}F\,dx+\sigma_o^2|D_R|+o(R^d),$$
> this variance has exactly the order $R^d$, and $(N_\star(R)-\mathbb EN_\star(R))/(\operatorname{Var}N_\star(R))^{1/2}$ converges in law to $\mathcal N(0,1)$. For the nodal set $c_{\mathrm{LS}}(0)=0$, so $\operatorname{Var}N(R)/|D_R|\to\sigma^2>0$; the same holds at every level if $\rho$ is continuous at $0$. The covariance need not be integrable; an example is $\rho=\mathbf 1_{\{\alpha\le|\xi|\le1\}}$, $0\le\alpha<1$, where it is of the order $|x|^{-(d+1)/2}$.

After a second reading of E1, S1, S2 and R1 the following may be added: "$D_R$ may also be the open ball of radius $R$, as in Question 2"; the condition "$\rho\ge\varepsilon>0$ on some open set" may be dropped; and "$c_\star(\ell)=-\nu_\star'(\ell)$ for almost every $\ell$, where $\nu_\star(\ell)$ is the mean number of components per unit volume".

*Does this answer Question 2?* The question asks for the asymptotics of $\operatorname{Var}N(R;F)$, and expects the volume order "under some assumptions, similar to those of Theorem 1". For the class above this is now a theorem (cubes; with E1 also balls), and some condition of this kind is necessary: for unbounded densities and for singular measures the variance can be larger (items (9), (10), (13) of the sheet). For the random plane wave at the nodal level the order remains unknown, and Question 5 is open. So N225 stays **partial**.

*Not to be claimed:* rates; the sign or a formula for $\sigma_o^2$ beyond the limit in Section 4.1; which of the two parts is positive at $\ell\ne0$; anything for unbounded densities.

*Sentences that become outdated on the sheet:* in Theorem B, "For balls, which [BMM25, Theorem 3] does not treat, we have the lower bound (a)" (after E1); in "What remains": "For the fields in Theorem B(b), the asymptotics of the variance in balls" (after E1), and "For the fields of Theorem B whose covariance is not integrable, the order of the variance; in general we only have the lower bound" (settled for bounded densities).

## 9. Files

`code_audit_A3/`: `variance_windows.py` (simulation), `variance_alpha0.txt`, `variance_alpha08.txt`. Evidence only; no step of the proof uses it.
