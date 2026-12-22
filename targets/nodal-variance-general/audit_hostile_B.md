Curated by Paata Ivanisvili

# Hostile audit B of `constructor_A2_v2.md` (part [II], N094): tame ensembles, spectral windows, lower bounds, Euclidean version

**Audited file:** `constructor_A2_v2.md`, md5 `43bff689fae940f7de32876adf176a1f`, read completely (Theorems 6–8, 12, Corollaries 9–11, proposed sheet texts).
**Used as input, not judged here:** Theorem 1 of [I] = `constructor_A_v2.md`. I read its Sections 0–7, 9.4, 12, 14 in the version with md5 `c9cd59019449adf068093af74401e22b`. During the audit it was replaced by md5 `0201ecd6298b003a51612aaa080c7412`. I compared the two versions: three remarks differ (end of Theorem 2, remark (2) at the end of the section on (LU), list of searches); nothing that [II] uses has changed. The proof of Theorem 1 looked correct to me, but its verdict belongs to the other audit.
**Time:** 22 December 2026, started 04:35 PT, first version saved 04:52 PT, final version 04:56 PT; all times are Pacific.
**Independence:** no `blind_*` file of this target was opened. The supplement `constructor_A3.md` (Theorem 13), which appeared during the audit, was not read; [II] does not use it. Third-party papers were read in `/tmp` only.

---

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 6(a): $\operatorname{Var}N=o(L^{2m})$ | **VALID** (the second statement given Theorem 1 of [I]) |
| Theorem 6(b): no better rate, $C^\infty$ examples on $\mathbb T^m$ | **VALID** |
| Theorem 6(c): infinite variance for $m\ge4$ | **VALID** |
| Theorem 7(a), (b) | **VALID**, given Theorem 1 of [I] |
| Theorem 8(a), (c) | **VALID** |
| Theorem 8(b) | **VALID WITH FIXES** (F1: one hypothesis has to be written out) |
| Corollary 9 (windows on closed manifolds) | **VALID**; the upper bound given Theorem 1 of [I] |
| Corollary 10 (spherical harmonics, $m\ge2$) | **VALID**; the upper bound given Theorem 1 of [I] |
| Corollary 11 (arithmetic random waves, $m\ge5$) | **VALID**, given Theorem 1 of [I] |
| Theorem 12(a), (b), (c) | **VALID** |
| "Exact order $R^3$ for the waves $F_a$ of N225 (13)" (Remark (2) in Section 10, Section 11 item 4, sheet text N225 (17)) | **VALID WITH FIXES** (F2: say "in squares" and why) |

No gap was found that needs a new argument. The lower bounds (Theorem 8, lower halves of Corollaries 9, 10), Theorem 6(a) first statement, 6(b), 6(c) and Theorem 12 do **not** depend on Theorem 1 of [I].

### Required fixes

- **F1 (Theorem 8(b), Lemma 6.2 as it is used there, sheet text N094 (16)).** The number $\nu(F_p)$ is quoted from [NS16, Theorem 1], which assumes that the spectral measure of the field has no atoms, and Lemma 6.2 lists "without atoms" among its hypotheses. Theorem 8(b) does not state this for $F_p$, and it does not follow from the other hypotheses. *Example:* on $\mathbb T^m$, $L=2^n$, let $f_L=2^{-1/2}g_L+2^{-1/2}\sum_i\chi_iw_i$, where $g_L$ is the smooth cut-off ensemble of Section 3 of [II], $\sum_i\chi_i^2=1$ is subordinate to cubes of side about $L^{-1/2}$ with transition layers of width $L^{-3/4}$, and the $w_i$ are independent copies of $\xi\cos(Lx_1)+\eta\sin(Lx_1)$. The field is normalised, all scaled derivatives of the kernel are bounded, the 1-jets at one and at two points are non-degenerate because of $g_L$, $\kappa_L^0=O(L^{-m/2})$, and at almost every point (Borel–Cantelli for the layers) the local limit is $2^{-1/2}(G+\text{plane wave})$, whose spectral measure has two atoms; its density of nodal components is random, so $\nu(F_p)$ is not defined by [NS16, Theorem 1]. *Fix:* add "the spectral measure of $F_p$ has no atoms" to the hypotheses on the set of positive measure. *Alternative (mine):* replace $\nu(F_p)>0$ by $\liminf_{R\to\infty}R^{-m}\mathbb EN_R(F_p)>0$. The proof of Lemma 6.2 uses only this lower bound for the mean and the non-degeneracy of the 1-jets, so then no condition on atoms is needed, and the conclusion holds for the example too. In (c) there are no atoms, because $(\mathrm S3)$(ii) gives $k_p\in L^2(\mathbb R^m)$; in the corollaries the limit fields have the uniform measure on a sphere or on an annulus.
- **F2 (exact order for $F_a$).** Theorem 12 is about cubes; item (13) of the sheet N225 is about discs. The lower bound is true for squares: the proof of (13) changes the spectral density by a relative amount $R^{-1/2}$ at bounded cost for the law of the field in a disc; a square of side $R$ lies in a disc of radius $R$, and $\mathbb EN=\nu(a)R^2+O(R)$ holds for squares (only components that meet the boundary cause an error, and their mean number is $O(R)$; Kurlberg–Wigman 2018, Proposition 1.1, is quoted for squares in `nodal-count-variance-lower`). *Fix:* say "for squares" and give this reason in one sentence. For discs the upper bound $CR^3$ for $F_a$ is not proved in [II], because the covariance formula of [BMM25] is for boxes.

### Remarks that need no action, or only a word

1. Theorem 8(a): $L_0$ depends also on $L_1$ and on the rate of $\kappa_L^0\to0$ (it is needed that $\tau\to0$). In Corollary 9 this is uniform, since $\kappa_T^0\le C/(w_*T^{m-1})$.
2. Theorem 6(c): the index set should be $L\ge L_0(X)$, so that $E_{x_0}(B_2)$ lies in a chart. "For all $L$" then means all $L$ of the index set.
3. Section 7.2, Step 5: in the bound for $\mathcal I_2$ the factor $(1+|a'|)^2$ is not needed (the Hessian is bounded at marked points); any power is harmless.
4. Section 7.3(b): $X_L$ has to be a Borel set; take a Borel subset with almost the same measure.
5. The remark after Corollary 9 on windows of a fixed length (manifolds without conjugate points) is plausible but was not audited. It is not in the sheet text and should stay out of it.
6. Corollary 10 gives nothing new for $m=2$; there the upper bound $Cn^{5/2}$ of N096 is better.
7. Theorem 6(c) says nothing on $m=2,3$: in this example the exponent of $\delta_j$ is $3-m\ge0$. Whether the bare $C^{2,2}$ definition gives a finite variance for $m=2,3$ is not decided in [II], and [II] does not claim it.
8. *Suggestion (optional, mine).* Apply the Bessel inequality to $h=K_L(p,\cdot)$, $\|h\|=1$: $\int K_L(p,q)^2dV_L(q)\le CB_L$, hence $\kappa_L^0\le CB_LL^{-m}$. So under the hypotheses of Theorem 1 of [I] and of Theorem 8 one has $cL^m/B_L\le\operatorname{Var}N(f_L)\le CB_LL^m$. This shows at a glance how far apart the two bounds can be (a factor $B_L^2$ at most), and that they agree for bounded $B_L$. With $B_T\le CT/w$ it gives both halves of Corollaries 9 and 10 ($w=1$ in 10).
9. In Theorem 12 the identity "the derivative of $t\mapsto\mathbb EN(F)N(F^t)$ is the mean square of the norm of a conditional gradient" is the standard semigroup identity for Gaussian variances; the new point is its use with [BMM25] and the reproducing kernel space. The text claims no more than that.

---

## 2. What was checked, step by step

### 2.1 The definition in the source
[NS16, Definitions 2–6] was compared word by word with Section 0 of [II]. A parametric Gaussian ensemble $(f_L)$ has a countable index set in $[1,\infty)$ that accumulates only at $\infty$, and is normalised. It is *tame* if (i) it is locally uniformly controllable: in each chart, locally uniformly in $x$, $\limsup_L$ of the $C^{2,2}$ norms of the kernels in the scale $1/L$ is finite and $\liminf_L$ of the determinants of the covariance matrices of $L^{-1}\nabla f_L(x)$ is positive; (ii) for almost every $x$ the scaled kernels converge pointwise to a translation invariant kernel; (iii) the limiting spectral measures have no atoms. [II] uses exactly this.

### 2.2 Theorem 6(a)
- *Lemma 2.1.* With $\eta=(c_1\beta/M)^{1/(k-1)}$ one has $|P-g|\le\eta\beta/200$ and $|\nabla g_\theta|\ge\beta/2$ on $\{g_\theta=0\}$ in $3Q$, so the flow moves points by at most $\eta/100$ and stays in $3Q$. Two points of $Z(g)\cap Q$ in different global components cannot reach the same component of $Z(P)\cap2Q$. So transversality on $\partial Q$ is not needed. The number of components of $Z(P)\cap2Q$ is bounded by Milnor–Thom.
- *Lemma 2.2.* Grid argument: $\mathbb P(\beta_p\le b)\le C_\epsilon b^{1-\epsilon m}$ is right (mesh $b^{1+\epsilon}$ in dimension $m$, density bounded in $\mathbb R^{m+1}$). So $\mathbb E(M_p/\beta_p)^\tau<\infty$ for $\tau<1$, and moments of order $q<\frac{k-1}m$ exist. For $k=2m+2$ this is $2+\frac1m>2$, with $(\mathrm S1)_{2m+3}$, as claimed.
- Convergence in $L^1$ ([NS16, Theorem 3]) and the bound in $L^{2+\eta}$ give convergence in $L^2$, hence $o(L^{2m})$.
- *Lemma 2.3.* $B_L\le CL^m\kappa_L^{1/2}$: Sobolev's inequality needs $k_0>\frac m2$; the norm of the operator is at most the Hilbert–Schmidt norm. $\kappa_L\to0$: the inequality for the blocks of a positive operator is right ($\operatorname{tr}S_aS_a^*S_bS_b^*\le\|S_aS_a^*\|_{HS}\|S_bS_b^*\|_{HS}$); the limit $L\to\infty$ with fixed $R$ and Wiener's theorem (no atoms) finish the proof. $k=k_0+1=\lfloor\frac m2\rfloor+2\ge3$, so Theorem 1 of [I] applies.

### 2.3 Theorem 6(b)
- *Membership in the class.* $f_L$ is stationary on $\mathbb T^m$ with the covariance $(1-s_L)K_L^g+s_L\cos(Lx_1)$, $L\in\mathbb N$. It is normalised; all scaled derivatives of the kernel are bounded; the covariance of $L^{-1}\nabla f_L$ is at least $(1-s_L)$ times that of $g_L$, hence bounded below; since $s_L\to0$ the scaled kernels converge at **every** point to $k_G$, whose spectral measure has a density. So every condition of the definition holds, not only the ones that are named in the sheet text.
- *Mean count for small amplitude:* $\ge c_1L^m$ by disjoint balls; all right.
- *Mean count for large amplitude, components that meet the boundary of a cube.* Alexander duality on $\partial Q$ (for $m\ge3$) or the count of zeros on a closed curve ($m=2$); each component of $\{f\ne0\}\cap\partial Q$ has a critical point of $f|_S$ on some open face $S$, or a vertex. For faces that contain the direction $x_1$ the mean number is $\le C\int(1+T|\cos\theta|)e^{-cT^2\sin^2\theta}du$, and each period contributes $O(1)$ uniformly in $T$. (For a stationary field the gradient is independent of the Hessian at the same point, so there are no cross terms.) The total is $C_sL^m/\varrho_1$ with $C_s$ independent of $T$ and $\varrho_1$. This is the critical point of the proof, and it is right.
- *Components inside a cube:* at the maximum of $x_2$ on the component $f=0$ and $\partial_jf=0$, $j\ne2$; the density is $\le C_s\exp(-c_sT^2(\cos^2\theta+\sin^2\theta))$. Right for every $m\ge2$.
- $\operatorname{Var}N\ge\operatorname{Var}\mathbb E(N|T)\ge c(s)L^{2m}$, and the choice of $s_L$ by diagonalisation gives $\varepsilon(L)L^{2m}$ for all large $L$.
- $c(s)$ is of the size $e^{-C/s}$, which is consistent with the convergence in $L^1$.

### 2.4 Theorem 6(c)
- The $j$-th term has derivatives of order $\le2$ of size $\sigma_j|\zeta_j|$, $\sigma_j\to0$, with disjoint supports; so the kernel is $C^{2,2}$ also at $(0,0)$, and the paths are $C^2$.
- Normalisation, non-degeneracy of the gradient ($\sum(\partial_e\chi_i)^2\ge0$ is an additional positive term; first fundamental form of $v\mapsto(1,v)/\sqrt{1+|v|^2}$), and the limits at all $x\ne x_0$ are right; $x_0$ is one point, and the definition asks for limits only almost everywhere.
- Exponents: $\mathbb P(A_j)\ge c(\sigma\delta)^{m}\cdot\sigma\delta r$, number of components $\ge c(r/\delta)^{m-1}$, so $\mathbb EN^2\ge c\,\sigma^{m+1}r^{2m-1}\delta^{3-m}$. For $m\ge4$ this is unbounded as $\delta\to0$. Right. (On $A_j$ the slab meets $B(x_j,r/4)$ if $\delta_j\ll c_1r_j$, which the choice of $\delta_j$ allows.)
- It is consistent with [NS16]: their remark gives moments only up to some $q(m)>1$ with $q(m)\to1$.

### 2.5 Theorem 7
(a) The Schur test in the proof of [I, Lemma 4.3(c)] gives $B_L\le C\int_0^{CL}(1+\varrho)^{-\beta}\varrho^{m-1}d\varrho$, i.e. $L^{m-\beta}$, $\log L$, $1$; times $L^m$: exponents $2m-\beta$, $m$ (with a logarithm), $m$. There is no interpolation in this proof; the passage from long range to short range is only the size of $B_L$. (b) [I, Lemma 12.1] with $V_0=0$ gives $B\le CT^m/D_T$ by orthogonality and elliptic regularity. For the monochromatic decay $\beta=\frac{m-1}2$, (a) gives $T^{(3m+1)/2}$ and (b) gives $T^{m+1}$; both are correct, (b) is better.

### 2.6 Theorem 8
*What is resampled.* $f_L=\alpha f_1+\delta f_2$ in law with $\delta=c_1c_0/(L^m\kappa_L^0)$. Given $f_1$, the law of $f_2$ is compared with that of $(1+\tau G)f_2$, where $G$ is a finite-rank operator that depends on $f_1$ only and raises or lowers the variance of $f_2$ at the marked critical points of $f_1$ (critical value of the order $\delta$, prescribed local pattern), always in the direction that increases the mean count.

*Why the variance is bounded below by $1/\kappa_L^0$.* With $k\approx\delta L^m$ marked points and $\tau=(\delta L^m)^{-1/2}$:

| quantity | size | checked |
|---|---|---|
| $\chi^2$ distance of the two laws | $\le e^{5\tau^2\Vert G\Vert_{HS}^2}\le e^{15K_0}$, as $\Vert G\Vert_{HS}^2\le3k$ | yes |
| gain in the mean count per marked point | $\ge c_5\tau$ | yes |
| total gain | $c_4c_5\,\tau\,\delta L^m=c_4c_5(\delta L^m)^{1/2}$ | yes |
| interaction of marked points (Step 4) | $C\tau(\delta L^m)^{1/2}(\delta^2L^m\mathcal Q)^{1/2}=C\delta(L^m\mathcal Q)^{1/2}$ | yes |
| events away from marked points (Step 5) | $C\tau(\delta L^m)^{1/2}(\delta^2L^m\mathcal Q)^{1/2}$, the same | yes |
| ratio of the errors to the gain | $C(\delta\mathcal Q)^{1/2}=C(c_1c_0)^{1/2}$ | yes |

So the choice of $\delta$ is dictated by $\delta\mathcal Q\le$ small, and the result is $\operatorname{Var}N\ge c\,(\delta L^m)=c'/\kappa_L^0$. The constants $c_4,c_5,C_6,K_0$ do not depend on $c_1$: in Lemma 7.1 the bounds are for the ratios to $\delta L^m$; in (7.4) $\epsilon_1,r_1$ are fixed before $\delta$. The order of the constants is right.

- [NL5, Lemmas 6.1, 6.2] and [NL7, Lemma 3.2] were derived again; they are statements on finitely many unit vectors in a Hilbert space and hold in the generality in which they are used (sections of a line bundle and every $m$ included). $\sum_p\omega_p\le36\mathcal E$ is right (I get $24\mathcal E$).
- Lemma 7.1: upper bounds by the two-point Kac–Rice formula, with (M2) for $p\in X_L$ and $d_L(p,q)\ge\frac12$; lower bound by (M1) and the density of the 1-jet at $(s,0)$. $\mathbb E[k\mathbf 1_{\mathcal A}]\ge c_4\delta L^m$ follows from $\mathbb Ek^2\le C(\delta L^m)^2$.
- Lemma 7.2: one non-degenerate critical point changes the number of components by at most one, also with $n_0$ lifts by at most $n_0$; at a pattern the change is $n_0j_0$ with the sign of $\partial_tU_t$. The balls are simply connected, so the lifts are disjoint copies. This uses the proof of [I, Lemma 5.4] (read; right).
- (7.4): the sign $\beta_pd_p=\operatorname{sgn}\theta_p$, the regression $\langle f_2,k_p\rangle=\theta_p+\zeta$, the lower bound for the determinant and the cut-off of bad events by the Borell–TIS inequality are right.
- Step 5: (M2) is used for $q\in X_L$ and all $x$ with $d_L(q,x)\ge r_1$; this is why (M2) must hold for *all* second points.
- *Lemma 6.2 (existence of patterns).* The path $F+tAh$ with $h$ close to $\cos(\lambda_0\cdot y)$ kills the components in the interior. The conditioned field at an event is $G+tAh_x$ with $h_x$ in the Cameron–Martin space of $G$; so its law is equivalent to that of $G$, and null events of $G$ are null along the path. Case 2 ($\beta^\pm=2$) was checked for $m=2$ (four ends) and $m\ge3$ (one side of the Morse ball is connected). Boundary events are $O(R^{m-1})$. The contradiction is right. F1 concerns only the hypothesis.
- (b): separability gives countably many patterns, hence one pattern on a set of positive measure; (M1) by convergence in law, (M2) by the assumption on two points. (c): (S3) gives $\kappa_L^0\le CL^{-m}$ and $k_p\in L^2$. Right.
- Nodal domains: $|\Omega-N|\le C(X)$, harmless since $1/\kappa_L^0\to\infty$.

### 2.7 Corollary 9 and conjugate points
- (8.1) agrees with Hörmander's theorem as quoted by Canzani–Hanin: it is claimed only for $d(x,y)<\epsilon_X$, where the remainder $O(\lambda^{m-1})$ is uniform.
- *Points at distance $\ge\epsilon_X/2$, conjugate or not.* The smoothed multiplier $\chi(\sqrt{-\Delta})$ has a kernel that vanishes there (finite propagation speed), and the difference to the sharp window is bounded by $CT^{m-1}$ with the Cauchy–Schwarz inequality and the bound $\sum_{\lambda\le\lambda_j\le\lambda+1}\varphi_j(x)^2\le C\lambda^{m-1}$. So $|K|\le C/w$ at **all** such pairs. Correlations at conjugate points may be of this size (antipodal points on the sphere), and they need not tend to $0$ as $T\to\infty$; they are only small for large $w$. This is exactly why $w\ge w_*$ is assumed; the claim is not more than what is proved. The upper bound does not need decay at all, only the Bessel constant.
- Derivatives of $K$: interpolation between $|K|\le C/w+o(1)$ and the bounds for all scaled derivatives. The constants do not depend on $w$.
- $\theta=w/T$ runs through the compact set $[0,\frac12]$; finitely many patterns suffice, and $r_1$, $b$, $c_M$ are uniform. $\kappa_T^0\asymp D_T/\mathsf d^2\asymp1/(wT^{m-1})$; $B\le CT^m/\mathsf d\asymp CT/w$. So $c\,wT^{m-1}\le\operatorname{Var}N\le CT^{m+1}/w$. For $w\asymp T$ both sides are $T^m$, as they should be.

### 2.8 Corollaries 10 and 11
10: the passage to $\mathbb{RP}^m$ removes the antipodal degeneracy; $\mathcal G_n(\cos\theta)=O((1+n\theta)^{-(m-1)/2})$ for $\theta\le\frac\pi2$; $D_n\asymp n^{m-1}$. Right. 11: $D\asymp n^{(m-2)/2}$ and equidistribution for $m\ge5$; $(\mathrm S2)$ by the second moments of $\mu_n$. Right. A lower bound is not claimed there, correctly: $|K(x)|=1$ at $x=(\pi,\dots,\pi)$, so (M2) fails without passing to a quotient.

### 2.9 Theorem 12
- The formula with signs is [BMM25, Theorem 2] with Definition 1 and Lemma 2; (10.1) is [BMM25, Proposition 2]. The numbering agrees with arXiv:2303.07823; the bound $R^{(3d+1)/2}$ is Corollary 2 there.
- The fields $F$, $F^t$ are independent given $G$ ($\sqrt tG+\sqrt{1-t}G_i$); so the joint density times the conditional mean factorises, and $\Psi(t)$ is a mean square of a norm in $\mathcal H$. The counting measure $v$ on faces is treated in the same way. Duality with cubes of side $\ge c$ and [BMM25, Proposition 2] give $CB(R)R^m$.
- (b): large sieve type bound with a Schwartz majorant; the multiplicity of the points $q_p$ is bounded. (c): $\int_{|x|\le r}|h|^2\le Cr\|a\|_\infty\|h\|^2$ and Sobolev's inequality. Right.

---

## 3. Answers to the points that I was asked to attack

1. *Do the examples in Theorem 6 satisfy every condition of the source?* Yes, see 2.1, 2.3, 2.4. In (b) even all $C^{k,k}$ bounds and convergence at every point; in (c) the only exceptional point is $x_0$.
2. *Interpolation in Theorem 7:* there is none; the Bessel constant contains the range of the correlations. The exponents are right.
3. *Theorem 8:* see the table in 2.6. The functional that is resampled is $N(\alpha f_1+\delta\,\cdot)$ given $f_1$; the inverse of $\iint K_L^2$ enters through the largest admissible $\delta$.
4. *Conjugate points:* no uniform decay is claimed or needed; $|K|\le C/w$ is uniform, and $w_*$ takes care of it.
5. *Overlap:* Section 5.

---

## 4. Numerical checks (`code_audit_B/`)

- `plane_wave_amplitude.py`: $\mathbb T^2$, $s=\frac14$, mean number $e_L(T)$ of components of $\sqrt{1-s}\,g_L+\sqrt s\,T\cos(Lx_1)$, divided by $L^2$. The limit for $T\to\infty$ is $2/L$ (the strips, i.e. the components that cross the cubes).

| $L$ | $T=0$ | 1 | 2 | 3 | 4 | 6 | 8 | variance of the conditional mean, divided by $L^4$ |
|---|---|---|---|---|---|---|---|---|
| 16 | .122 | .143 | .129 | .083 | .082 | .119 | .121 | $1.2\cdot10^{-4}$ |
| 32 | .121 | .138 | .122 | .067 | .040 | .060 | .061 | $1.8\cdot10^{-4}$ |
| 64 | .122 | .140 | .123 | .065 | .025 | .030 | .031 | $2.1\cdot10^{-4}$ |
| 128 | .120 | .139 | .121 | .065 | .022 | .014 | .016 | $2.1\cdot10^{-4}$ |

  So the mean changes by a fixed proportion with $T$, uniformly in $L$, and the variance is of the order $L^4=L^{2m}$, as in Proposition 3.1.
- `slab_count.py`: number of the points $v_k$ in the slab of Theorem 6(c), divided by $(r/\delta)^{m-1}$: between $.029$ and $.036$ at least ($m=3$), $.005$ and $.007$ at least ($m=4$), for $r/\delta$ up to $240$, respectively $130$, over random $\ell$; $\ell+h<0$ on the boundaries of the cubes in all cases.
- `bessel_constant.py`: largest eigenvalue of $(K(q_p-q_{p'}))$ for the unit lattice in a square of side $R=10,\dots,40$: constant $12.57$ for the uniform density on the disc; $1.27R$–$1.30R$ for the plane wave; $2.0R$–$2.3R$ for the density $1+\cos2\theta$ on the circle. So $B(R)\asymp1$, respectively $B(R)\asymp R$, as in Theorem 12.
- `hilbert_space_lemmas.py`: 400 random configurations with weak and strong correlations; the six inequalities of [NL5, Lemmas 6.1, 6.2] and [NL7, Lemma 3.2] hold, the largest ratios of the two sides are $.87,.36,.44,.45,.27,.47$.

---

## 5. Overlap with recorded results, novelty

**Recorded before (sheets, and the two papers that are final since this morning).**
- N094 (3), (4), (7), (9): trigonometric and band-limited ensembles, $cT^m\le\operatorname{Var}\le CT^{(3m-1)/2}$. (10): $\operatorname{Var}\ge cL^2/(1+Q_L)$ for regular isotropic ensembles on $\mathbb S^2$. Monochromatic windows are listed there under "What remains".
- N096: $c\,n\le\operatorname{Var}N(f_n)\le Cn^{5/2}$ on $\mathbb S^2$.
- N225: Theorem A (plane wave: order $R^3$ at levels with $\nu'(\ell)\ne0$, bound $CR^3$ at every level), Theorem B ($cR^d$ in balls and cubes for spectral measures that are not singular), (13) ($cR^3$ for $F_a$ in discs), (16) ($CR^{5/2}$ at the nodal level).
- `nodal-count-variance-lower`: the lower bounds above, among them the case $m=2$, isotropic, of Theorem 8. Its question (3) in the section on open questions asks for the order of the variance for $F_a$, "at least $R^3$ in discs and at most $R^{7/2}$ in squares".
- `nodal-count-variance-upper`: $n^{5/2}$, $R^{5/2}$, exact asymptotics at levels $\ell\ne0$.

**New in [II], relative to all this and to the literature that I could search.**

| Result | New | Known part |
|---|---|---|
| Theorem 6(a), (b), (c) | everything | the mechanism of (b), a random amplitude of an atom, is the non-ergodic case of [NS16, Theorem 1] |
| Theorem 7 | yes, as corollaries of Theorem 1 of [I] | – |
| Theorem 8 | general closed manifolds, every $m\ge2$, sections and coverings, no symmetry, existence of patterns (Lemma 6.2) | method, and the isotropic case on $\mathbb S^2$: N094 (10), N096 |
| Corollary 9 | everything for $w=o(T)$, monochromatic windows included | $w\asymp T$, lower bound: N094 (7) (upper bound there: [I]) |
| Corollary 10 | $m\ge3$ | $m=2$: N096, better |
| Corollary 11 | yes; better than what follows from Rozenshein's concentration theorem | – |
| Theorem 12(a), (b) | yes; with Theorem B the exact order $R^d$ without integrable covariance | integrable covariance: [BMM25] |
| Theorem 12(c) | $d\ge3$; $d=2$ for waves that are not isotropic; answers the open question on $F_a$ for squares | $d=2$, isotropic: N225 Theorem A |

*Searches (22 December 2026):* the works citing [NS16] from 2023 to 2026, and arXiv queries by combinations of "nodal components", "nodal domains", "variance", "fluctuations", "monochromatic", "band-limited", "arithmetic random waves", "manifold", "Gaussian ensemble", "excursion sets". No result on the variance of the number of nodal components on general closed manifolds, and no upper bound of the kind of Theorem 12, was found. **Novelty verdict: new as far as we can tell**, with the known parts above.

*Bearing on the question.* Nazarov and Sodin ask for an asymptotic formula, or a decent estimate. For the whole class of tame ensembles Theorem 6 settles what can be said: $o(L^{2m})$ under mild conditions, no rate, and for $m\ge4$ possibly an infinite variance under the bare definition. For ensembles with finite-range or long-range correlations $c/\kappa_L^0\le\operatorname{Var}N\le CB_LL^m$. The true order for long-range ensembles (between $T^{m-1}$ and $T^{m+1}$ for monochromatic windows) stays open, and the sheet must say so.

---

## 6. Wording that I accept for the sheets

**N094**, after the items (11)–(14) of [I]:

```latex
\item[(15)] \emph{Tame ensembles in general.} For every tame ensemble whose kernels are bounded in $C^{2m+3,2m+3}$ in the scale $1/L$,
$\operatorname{Var}N(f_L)=o(L^{2m})$. Nothing better holds in this generality: for every function $\varepsilon(L)\to0$ there is a tame
ensemble on $\mathbb T^m$ with $C^\infty$ kernels (bounded in every $C^{k,k}$ in the scale $1/L$) and $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all
large $L$. With the $C^{2,2}$ bounds of the definition in \cite{NS16} only, the variance can be infinite if $m\ge4$.
\item[(16)] \emph{Lower bound.} Let $f_L$ be normalised, with kernels bounded in $C^{4,4}$ in the scale $1/L$, and let $(f_L,L^{-1}\nabla f_L)$ be uniformly
non-degenerate at one point and, for every $r>0$, at two points at any distance at least $r/L$. Suppose that on a set of points of positive measure the local limits
exist, have spectral measures without atoms, and have a positive density of nodal components. If $\kappa_L=\iint K_L^2\,dV\,dV\to0$, then
$\operatorname{Var}N(f_L)\ge c/\kappa_L$ for large $L$. For random combinations of $D_T$ eigenfunctions of frequency at most $AT$ with independent coefficients of equal
variance this and (11) give, under the hypotheses of both, $c\,D_T\le\operatorname{Var}N(f_T)\le C\,T^{2m}/D_T$.
\item[(17)] \emph{Spectral windows, monochromatic windows included.} On every closed Riemannian manifold there is $w_*$ such that for
$f_T=\sum_{T-w_T\le\sqrt{\mu_j}\le T}\xi_j\varphi_j$ (eigenfunctions of $-\Delta_g$), $w_*\le w_T\le T/2$, and $T\ge T_0$:
$c\,w_TT^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}/w_T$. For bounded $w_T$ this is $c\,T^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}$. The last two bounds hold also for
random spherical harmonics of degree $T=n$ on $\mathbb S^m$, $m\ge2$ (for $m=2$ problem N096 has the same lower and a better upper bound, $Cn^{5/2}$). For arithmetic random
waves on $\mathbb T^m$, $m\ge5$, $\operatorname{Var}N\le C\,T^{m+2}$, $T$ the frequency. The true order for windows with $w_T=o(T)$ is open.
```

**N225:**

```latex
\item[(17)] \emph{Upper bounds of the right order.} Let $F$ be a stationary Gaussian field on $\R^d$, $d\ge2$, that satisfies the assumptions of
\cite{BMM25} ($C^3$ paths, covariance and derivatives of order at most $2$ tending to $0$, spectral support containing an open set or a sphere about $0$), and
let $N(R)$ be the number of components of $\{F=\ell\}$ or of $\{F\ge\ell\}$ inside a cube of side $R$. (a) If the spectral measure has a density
$\rho$ with $\sum_{z\in\mathbb Z^d}\sup_{z+[0,1]^d}\rho<\infty$, then $\operatorname{Var}N(R)\le CR^d$ at every level. With Theorem~B the order is exactly $R^d$, although the
covariance need not be integrable. (b) If the spectral measure is $a(\omega)\,d\omega$ on the unit sphere with bounded $a$, then
$\operatorname{Var}N(R)\le CR^{d+1}$ at every level (before: $R^{(3d+1)/2}$ \cite[Corollary~2]{BMM25} for the isotropic wave; for $d=2$ and the isotropic wave the
bound $CR^3$ is contained in Theorem~A). For the plane waves $F_a$ in (13) this is the exact order at the nodal level in squares: the proof of (13) gives the lower bound
$cR^3$ in squares as well. \emph{Method:} in the covariance formula of \cite{BMM25} the two fields are independent given a third one; so the derivative of
$t\mapsto\E N N^t$ is the mean square norm of a gradient, which is estimated by duality with the reproducing kernel space. New as far as we can tell.
```

**Other lines that become outdated when this is recorded:** N094: the sentences on the missing upper bound $T^m$ for band-limited ensembles (by [I]); "What remains": the sentence on monochromatic windows (now: order between $T^{m-1}$ and $T^{m+1}$), and "Lower bounds for long-range ensembles" (now (16) on general manifolds). N225, "What remains", second item (order for $F_a$: for squares it is $R^3$; the leading constant and discs from above remain), and the sentence after (15) with $CR^{7/2}$ for $F_a$ in squares. The open question (3) in `nodal-count-variance-lower` on the order for $F_a$ is answered for squares.

**Credits to keep:** Nazarov and Sodin (class, law of large numbers, resampling at critical points with small values), Beliaev, McAuley and Muirhead (covariance formula; comparison of the mean count under two laws), Hörmander (local Weyl law), Kurlberg and Wigman (mean count of $F_a$).
