Curated by Paata Ivanisvili

# Hostile audit A for N094 (variance of the number of nodal components on closed manifolds)

**Status: FINAL, 22 December 2026, 04:57 PT (version 1: 04:03–04:47 PT; version 2: from 04:35 PT)**

**Objects.**
- **Version 2, main object: `constructor_A_v2.md`** ([I], Theorems 1–3, Corollaries 4–6), md5 c9cd59019449adf068093af74401e22b as assigned; the present file has md5 0201ecd6298b003a51612aaa080c7412. I compared the two: only three remarks differ (end of Theorem 2, remark (2) after Section 11.3, list of searches); no statement and no proof. The verdicts below hold for both. Part A of this report.
- Version 1: `constructor_A.md`, md5 52a9d079d018774a4cc1a99767909545, and `constructor_A2.md`, md5 fe1c64361d80aaa74cf0ff0f7eb666f9 (Theorems 6–8, Corollaries 9–11). Part B.
- Used from version 2 of the second part ([II] = `constructor_A2_v2.md`, md5 43bff689fae940f7de32876adf176a1f; audited in `audit_hostile_B.md`): only Theorem 8(c), for the positivity of $\sigma^2$ (see A.3.7).
- No `blind_reconstruction_*` file was opened before this report was saved.

---

# Part A. Version 2 of [I]

## A.0 Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: $\operatorname{Var}N(f_L)\le C\,B_L\,L^m$, hypotheses at one point only | **VALID** |
| Theorem 2: $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ and central limit theorem for bounded $B_L$ and uniformly square integrable correlations | **VALID** ($\sigma^2>0$ by Theorem 8(c) of [II]; my own check of that proof is positive, A.3.7) |
| Theorem 3: at the level 0 no saddle joins two unbounded components, all $m\ge2$ | **VALID** |
| Corollary 4: Kostlan on $\mathbb S^m$ and $\mathbb{RP}^m$, real algebraic hypersurfaces | **VALID** |
| Corollary 5: band-limited ensembles with sharp cut-off, all multipliers of bounded variation, on every closed manifold | **VALID** |
| Corollary 6: trigonometric polynomials with frequencies in a cube, a ball, any symmetric Jordan measurable set | **VALID** |
| Remark after Corollary 6: (S3)(ii) cannot be dropped | **VALID** |

No error was found in the theorems. Two corrections in the *proposed sheet text* are required (G1, G2 in A.8).

**Is N094 solved?** Yes, in the sense of the source and of the restatement on the sheet, provided the sheet states the scope in its first lines (A.6). Novelty: A.7.

---

## A.1 Theorem 1 (new proof)

*Representation.* Let $\mathsf X^t$ be the Ornstein–Uhlenbeck copy with correlation $t$ and $\Phi_K(t)=\mathbb E[N_K(\mathsf X)N_K(\mathsf X^t)]$. Independent derivation of Lemma 4.1: if $P_r$ is the Ornstein–Uhlenbeck semigroup in the parametrisation $P_r\phi(x)=\mathbb E\phi(rx+\sqrt{1-r^2}\,\mathsf X')$, then $\Phi_K(t)=\mathbb E|P_{\sqrt t}N_K|^2$ and $\Phi_K'(t)=\frac1t\mathbb E|\nabla P_{\sqrt t}N_K|^2$ (chaos expansion), and $\nabla P_{\sqrt t}N_K(z)=\sqrt t\,\mathcal V(z)$ with
$$\mathcal V(z)=\int_{\Delta_{reg}}J_K(\xi)\,\mathbf v(\xi)\,g_{1-t}(\xi-\sqrt tz)\,d\mathcal H^{D-1}(\xi).$$
So $\Phi_K'(t)=\mathbb E|\mathcal V(\mathsf Z)|^2$. This agrees with the text.

*Duality step.* $\langle h,\mathbf v(\xi)\rangle=f_h(p(\xi))/|Y(p(\xi))|$ with $\|f_h\|_{\mathcal H_L}\le|h|$. So $|\langle h,\mathcal V(\mathsf Z)\rangle|\le2n_0\sum_a\sup_{Q_a}|f_h|\,\mathsf m_{Q_a}(\mathsf Z)$, where $\mathsf m_Q(\mathsf Z)$ is the conditional density of singular zeros in $Q$ given $\mathsf Z$. Cauchy–Schwarz over the cells and the Bessel inequality give $|\mathcal V|^2\le CB_L\sum_a\mathsf m_{Q_a}^2$. The second moment of $\mathsf m_Q$ is exactly the integral of the two-point density of singular zeros of the pair $(\mathsf X,\mathsf X^t)$ over $Q\times Q$: I checked the factor, $|Y(p)|^{-1}(K_L(p,p)/\det A(p))^{1/2}=(\det A(p))^{-1/2}$. *Only pairs of points in the same small cell remain.* Everything else (distant pairs, their correlations, signs) is contained in $B_L$. Correct.

*Diagonal bound.* Lemma 4.2 needs a lower bound of $1-\rho_2^2$ only ($\rho_1$ may be 1). By Courant–Fischer it is at least the smallest ratio of conditional and unconditional variance on the $m$-dimensional space $\{v\cdot\nabla F(w)\}$, and this ratio is $\ge c|w|^2$ by the Taylor formula with (S1)$_3$ and the Hessian condition in (S2). So the hypotheses are indeed at one point. $\int_0^1(1-t)^{-1/2}\log\frac e{1-t}dt<\infty$. The number of cells is $\le CL^m$, and the centres of the cells can be split into boundedly many separated sets. Correct.

*Passage to general $f_L$.* Lemma 2.1 keeps the Bessel constant ($\le3B_L+1$; and $B_L\ge a^2$): an element of the reproducing kernel space of $f^{(n)}$ is an element of $\mathcal H_L$ plus a uniformly small function, and for fixed $L$ a separated set has boundedly many points. Lemma 2.2 (median and Chebyshev) needs no a priori moments. Correct.

*Attempts to break it.* (i) One coefficient with a macroscopic plane wave of variance $s$: $B_L\asymp sL^m$, and the true variance is $\ge c(s)L^{2m}$ (Theorem 6(b)); consistent. (ii) Spherical harmonics: $B_n\asymp n$, bound $n^{m+1}$; on $\mathbb S^2$ this is $n^3$, weaker than the known $n^{5/2}$ at the level 0; but the same proof applies to all levels, and for the random plane wave $R^{3}$ is the exact order at most levels $\ell\ne0$ (sheet N225); consistent. (iii) Fields with many exact copies (functions invariant under a finite group): $B_L$ is multiplied by the number of copies, as the variance; consistent. (iv) Infinite variance under $C^{2,2}$ (Theorem 6(c)): excluded here by (S1)$_3$.

---

## A.2 Theorem 3

*Splitting.* $F=q*W+F_2$ with $\hat q\in C_c^\infty(O\cup-O)$ and an independent stationary $F_2$ with the remaining spectral measure. $F_2$ has $C^3$ paths, because on a dense countable set it is the difference of a field with a $C^3$ extension and a smooth field. $(W,F_2)$ is stationary. No ergodicity, no decay and no regularity of the spectrum of $F_2$ is used: $F_2$ is revealed completely at the beginning of the exploration, and given $F_2$ the blocks of $W$ are independent. Correct. This is the reason why sharp cut-offs, whose correlations are not integrable, are admitted.

*Steps 1–3.* Checked again with $F_2$: the covariance matrices of 1-jets are at least those of the component $q*W^\perp$, for which (11.1) follows from "smooth is not proportional to discontinuous"; $q$ is now band-limited, hence real analytic, and does not vanish identically on the boundary of all cubes. The truncation error $(q_s-q)*W$ does not involve $F_2$. In Step 2 the path $g_\theta$ stays $2n$-regular with probability $\to1$: near 0 by the smallest singular value of the Hessian ($\geq n^{-1}$) against $\|\mathcal D\|_{C^3}\le n^{-4}$, elsewhere by the Kac–Rice bound with the factor $\mathbb E|\mathcal D|=O(n^{-k})$ against polynomial densities. Correct.

*Step 4 (exploration).* Checked line by line:
- $g_i$ depends on $F_2$ and $W|_{\mathbb B_i}$ only ($M=4(s+s'+m)$, so the cube that carries $h^{(i)}$, enlarged by $s$, lies in $\mathbb B_i$), is bounded because $z_i$ is at a distance $\ge\eta/2$ from the ends of the window, and has conditional mean 0 given $F_2$ and $\hat F^{(i)}$.
- The order of exploration is predictable. The blocks that are revealed after the first step are exactly those with $i\in\mathcal R(\mathcal C)$: if a unit cube $Q$ meets $\partial B_n$ and $i\in\mathcal R(Q)$, then $i\in\mathcal R_\partial$.
- $\sum_c\#\mathcal R(\mathcal C_c)^{1/2}\le\nu^{1/2}(\sum_ik_i)^{1/2}$ with $\mathbb E\nu\le Cn^{m-1}$, $\mathbb E\sum k_i\le Cn^m$.
- Lower bound: when $\zeta_i$ passes $z_i$, $F_s$ increases at $x_i$, the two positive cones are joined and nothing is separated, because $D^2$ has exactly one positive eigenvalue; so $k_i^+-k_i^-\in\{-1,0\}$, and it is $-1$ exactly if two different clusters are joined. If only one of the two components reaches $\partial B_n$, $k_i$ does not change. Correct.
- Result $\mathbb P(\mathcal E_n)\le C_\eta M^m(\log n)^{1/2}n^{-1/2}$; valid in every dimension $m\ge2$.

*Lemma 11.1.* For $m\ge3$ and one positive eigenvalue the set $\{g-\varepsilon p=0\}$ near 0 is a two-sheeted hyperboloid; a compact connected hypersurface that is properly embedded in a ball separates it into two sides (parity of crossings). So two different components of the nodal set that both reach $\partial B_R$ separate the two cones. The case $b_R^+\ge2$ follows by $g\mapsto-g$. Correct. For $m=2$ this is the four-arm event.

*Attempts to break it.* A plane wave with random amplitude as $F_2$ (atoms, not ergodic): the positive set of $F$ has many unbounded stripes at moderate scales; the number of clusters in $B_n$ is then of the maximal order $n^{m-1}$, and the argument still gives density $\lesssim n^{-1/2+}$ of joining saddles. No contradiction. Numerical test: A.5.2.

---

## A.3 Theorem 2

*A.3.1 Operators (Lemmas 4.3(a), 8.1).* $\langle\varphi,\mathcal K\varphi\rangle=|\int\varphi Y|^2\le CB_L\|\varphi\|^2$ by the same duality. The far part $\mathcal K^{>b}$ has a norm bounded uniformly in $b$, because the cut-off is a Schur multiplier $\int\check\chi(\zeta)M_\zeta\cdot M_\zeta^*d\zeta$ with unitary $M_\zeta$. This replaces the $L^1$ norm of the kernel. Correct (the embedding of $X$ into $\mathbb R^M$ is used only for this).

*A.3.2 Approximation (Lemma 8.2).* One finite family of odd functions of finitely many values approximates $\Theta(p;\cdot)$ in $L^2$ outside a set of $p$ of small measure, uniformly in the sense of $\limsup_L$. Checked: a countable family is dense for all laws at once; the odd part of an approximation of an odd functional is at least as good; the choice $i(p)$ is measurable. The family depends on the sequence $L_n\to\infty$; this is harmless, since the limits do not. Correct.

*A.3.3 Odd functions (Lemma 8.3).* Independent derivation for two functions: $\mathbb EA_1(G_1)A_2(G_2)=\iint_{[0,1]^2}\partial_1\partial_2\Phi$, since $\Phi$ vanishes if one $\theta_i$ is 0; so the correlation is at most linear in the cross-covariance. For four functions the pairs that occur cover $\{1,2,3,4\}$, and a cover of four points by pairs contains two disjoint pairs or a star. The stars do occur (term $\mathbb E[A_1''']\mathbb E[A_2']\mathbb E[A_3']\mathbb E[A_4']\rho_{12}\rho_{13}\rho_{14}$), so they cannot be omitted. Correct. *Remark:* oddness is essential. For even functionals (levels $\ne0$, or local functionals such as the volume) the correlation has a constant term, and a first chaos appears.

*A.3.4 Variance.* Far part $\le C_s\varepsilon^{1/2}+C_\varepsilon\eta_L((b-C_\varepsilon)_+)$ after division by $L^m$; near part by local convergence. Order of the limits: $\varepsilon$ fixed, $L\to\infty$, $b\to\infty$, $\varepsilon\to0$, and at the end $s\to1$, for which the error is uniform in $L$ by Theorem 1. Correct.

*A.3.5 The constant (Lemma 9.2).* $\sigma_s^2(F)$ is a conditionally convergent integral; the monotonicity in $s$ is proved by averages over balls and positivity of $k$. Correct. Lemma 9.3 quotes [McA26, Theorem 2.3(1)] correctly (numbering of version 2 on arXiv).

*A.3.6 Central limit theorem (Section 10).* $\Gamma=\Gamma^{\le b}+\Gamma^{>b}$. I recomputed the four-fold integrals. Matching $\{pq\}\{p'q'\}$: $(C\eta L^m)^2$. Matchings $\{pp'\}\{qq'\}$, $\{pq'\}\{qp'\}$: $\|K^{>b}\|_{HS}^2\cdot\iint\rho_L^2\le C\eta L^{2m}$. Stars: $L^m\cdot C\eta\cdot C(\eta L^m)^{1/2}$. So $\mathbb E|\tilde\Gamma^{>b}|^2\le C_\varepsilon(\eta^2+\eta+\eta^{3/2}L^{-m/2})L^{2m}$. The near part is asymptotically uncorrelated at almost every pair of points. $\mathbb E|\Gamma-\mathbb E\Gamma|=o(L^m)$ is enough for Stein's equation. Correct.

*A.3.7 Positivity.* $\sigma^2>0$ comes from Theorem 8(c) of [II]. I checked version 1 of its proof completely (Part B, Section 7) and compared Sections 6 and 7 of version 2 with it: the only change is in the proof of (c), where the integrability of $J_L$ is replaced by [I, Lemma 4.3(b)]: $\sup_{d_L\ge b}|J_L|\to0$ (needed for the two-point condition) and $\iint K_L^2dVdV\le CL^{-m}$. Correct. No circularity.

*A.3.8 Necessity of (S3)(ii).* The example in the remark (frequencies with even first coordinate for odd $L$) is correct: $f_L$ is a pull-back under a double covering of the torus, the local fields are the same, $B_L$ is bounded, and the variance doubles. Confirmed numerically (A.5.3). It shows that local limits and boundedness of $B_L$ do not determine the asymptotics.

---

## A.4 The corollaries

*A.4.1 Corollary 4.* On $\mathbb S^m$ the hypothesis (S3)(ii) fails (antipodal points); the proof works on $\mathbb{RP}^m$ with the line bundle of the parity of $n$ and with the covering count. $|K_L|=\cos^n\theta\le e^{-n\theta^2/2}$ on $\mathbb{RP}^m$. Constants $2|\mathbb S^m|\sigma_{BF}^2$ and $\frac12|\mathbb S^m|\sigma^2_{BF}$ agree with the variance limits on the sheet. Part (b): exponential off-diagonal decay of the Bergman kernel on one component, and $Ce^{-c\sqrt d}$ between different components. Correct.

*A.4.2 Corollary 5: is the correlation condition really satisfied uniformly, also near conjugate points?* Yes. The pointwise off-diagonal behaviour of the spectral projector is *not* used. The proof of (S3)(ii) uses three facts, all uniform in $p\in X$:
1. $\sum_{k\le\tau_j<k+1}\varphi_j(p)^2\le C(1+k)^{m-1}$ (local Weyl law with sharp remainder, Avakumović, Levitan, Hörmander); this holds on every closed manifold at every point, whatever the geodesic flow does.
2. Finite propagation speed: the projector $\chi_\lambda$ differs from a kernel supported in $d(p,y)\le r/2$ by a multiplier that is $O((1+r|\tau-\lambda|)^{-N})$.
3. Orthogonality. So $\int_{d(p,y)>r/2}|\chi_\lambda(p,y)|^2dV(y)\le\sum_k(1+r|k-\lambda|)^{-2N}C(1+k)^{m-1}\le C\lambda^{m-1}/r$ (verified file [BL], Proposition 3.4; re-derived).

In scaled variables this is $\int_{d_T(p,y)\ge b}|K_T|^2dV_T\le C/b$, uniformly in $p$ and $T$. Focusing at conjugate points can make $K_T$ large at single points (on $\mathbb S^2$: $K_T(p,-p)\asymp T^{-1}$ instead of $T^{-3/2}$), but the integral of the square does not see it. The local suprema in (S3)(ii) follow by elliptic regularity, since $(T^{-2}P)^iK_T$ are kernels of the same type. For multipliers of bounded variation one integrates over $\lambda$ (Minkowski). I checked the range of $r$ and the small $\lambda$ ($\lambda\le1/b$: trivial bound). On $\mathbb S^2$, where every point has a conjugate point of maximal order, I computed $b\int_{d_T\ge b}K_T^2dV_T$ numerically: between $0.040$ and $0.054$ for $4\le b\le64$ and all $T$ from $21$ to $641$; the hemisphere of the antipode contributes $0.0254/T$ (`tail_sphere.py`).

*Pointwise Weyl law on the diagonal scale:* (S1), (S2), (S4) need $K_T(E_pu,E_pv)\to k_\chi(u-v)$ in $C^k$ on compact sets, uniformly in $p$; this is [BV, Lemma 2.4] (heat kernel, Stone–Weierstrass, window bound), again without any condition on the geodesic flow; moving edges $\lambda_T\to\lambda$ are covered, and $\lambda\to0$ by the window bound. Correct.

*(S3)(i):* Lemma 12.1, elliptic regularity and Plancherel; correct. *(S5):* a function of bounded variation that is not 0 almost everywhere is $\ge\varepsilon$ in modulus on an interval; correct.

*A.4.3 Corollary 6.* (S3)(ii) by Parseval's formula and continuity of translations in $L^2$; the function $w=\chi^2$ must be Riemann integrable, which is assumed. The mean of $|e^{ijx_i}-1|^2$ over $1\le j\le H$, $H|x_i|\ge4\pi$, is $\ge\frac32$. Correct. The cube gives the first example of [NS16, Section 2], Kostlan's ensemble is the second one.

---

## A.5 Numerical tests (evidence only)

*A.5.1 Gradient formula, variance identity:* Section 9.1 of Part B; agreement within $1$–$2$ standard errors for $D=9$ and $D=21$.

*A.5.2 Theorem 3* (`lu_test.py`): plane, field conditioned to have a singular zero at 0; probability that the two positive cones lie in different components of the positive set in $B_R$ that both reach $\partial B_R$.

| $R$ (unit: wave length$/2\pi$) | 6 | 12 | 24 | 48 | 96 |
|---|---|---|---|---|---|
| spectral density on $0.6\le\lvert\xi\rvert\le1$ | 0.874(15) | 0.571(12) | 0.299(9) | 0.126(6) | 0.056(4) |
| spectral density on $\lvert\xi\rvert\le1$ | 0.553(17) | 0.351(13) | 0.178(9) | 0.093(7) | 0.045(5) |
| 90% of the variance on a thin ring $\lvert\xi\rvert\approx1$, 10% on $0.6\le\lvert\xi\rvert\le1$ | 0.785(20) | 0.467(15) | 0.232(11) | 0.104(7) | 0.044(5) |

The decay from $R=24$ to $96$ is like $R^{-1.0}$ to $R^{-1.2}$ in all three cases (four-arm exponent of critical planar percolation: $5/4$). The third row is the situation that is new in version 2: a weak component with a density and a dominating component $F_2$ with slowly decaying correlations.

*A.5.3 Sharp cut-offs* (`sharp_cutoff.py`): number of nodal domains; $T^2$ normalised by the number of eigenfunctions. If Corollary 5 is right, the variance per unit volume must be the same for the sphere $\mathbb S^2$ (all degrees $\le L$) and for the torus with the ball cut-off.

| $10^3\operatorname{Var}/(\operatorname{vol}\cdot T^2)$ | $L=10$ | $L=20$ | $L=40$ |
|---|---|---|---|
| sphere $\mathbb S^2$, degrees $\le L$ | 2.42(4) | 2.52(5) | 2.40(7) |
| torus, $\lvert k\rvert\le L$ | 2.45(4) | 2.47(4) | 2.30(7) |
| torus, $\lvert k\rvert_\infty\le L$ | 3.63(6) | 3.43(6) | — |
| the same with even $k_1$ | 7.47(12) | 6.88(13) | — |

Ratio sphere : ball $=0.99(2), 1.02(3), 1.05(4)$ (expected 1). Ratio (even $k_1$) : cube $=2.06(5), 2.00(5)$ (expected 2, remark after Corollary 6). There is no growth with $L$. Skewness $\le0.26$, excess kurtosis $\le0.09$ in modulus. Sample sizes: ball 10: 8000, ball 20: 6000, ball 40: 2000, cube 10: 8000, cube 20: 6000, cube2 10: 8000, cube2 20: 6000, sphere 10: 8000, sphere 20: 6000, sphere 40: 2500. All geodesics of $\mathbb S^2$ focus at the antipode; the constant is nevertheless that of the flat torus.

---

## A.6 Is N094 solved?

*Source, word by word* ([NS16, §1.5.2]): "If the manifold $X$ is compact, we can apply the conclusion of Theorem 3 to $\varphi\equiv1$ and to obtain the asymptotics $(n_\infty(X)+o(1))L^m$ for the typical (and the mean) total number of nodal components of $f_L$ on $X$ as $L\to\infty$. Of course, this asymptotic law is really useful only when $n_\infty(X)>0$. Finding an asymptotic formula (or even a decent estimate) for the variance of the total number of nodal components in such regimes remains an open problem." "Such regimes" are: tame parametric Gaussian ensembles on a compact manifold with $n_\infty(X)>0$. The restatement on the sheet asks for "an asymptotic formula for $\operatorname{Var}N(f_L)$ as $L\to\infty$, or at least nontrivial upper and lower bounds".

| Part of the question | Answer | Where |
|---|---|---|
| asymptotic formula for the two example ensembles of [NS16, Section 2] | yes, $\sigma^2L^m$ with $\sigma^2>0$, and the central limit theorem | Corollaries 6 (cube) and 4(a) |
| asymptotic formula for a general class | yes: bounded $B_L$, uniformly square integrable correlations, a spectral density bounded below somewhere; includes all short-range ensembles, band-limited ensembles on every closed manifold, real algebraic hypersurfaces | Theorem 2, Corollaries 4–6 |
| asymptotic formula for *every* tame ensemble | impossible in terms of the data that enter the definition: the same local limits are compatible with $\varepsilon(L)L^{2m}$ for every $\varepsilon\to0$, and even for bounded $B_L$ with two different constants | Theorem 6(b); remark after Corollary 6 |
| "a decent estimate", from above | $CB_LL^m$; for tame ensembles with a little more smoothness it is $o(L^{2m})$, and nothing better is true for the whole class; under $C^{2,2}$ only the variance can be infinite ($m\ge4$) | Theorems 1, 6 |
| "a decent estimate", from below | $c/\iint K_L^2$ under a two-point non-degeneracy | Theorem 8 |
| tame ensembles with concentrated spectrum (spherical harmonics, monochromatic windows, arithmetic waves) | two-sided bounds $c\,T^{m-1}\le\operatorname{Var}\le C\,T^{m+1}$ (upper bound only for arithmetic waves: $CT^{m+2}$); the exact order is open | Corollaries 9–11 of [II]; N096 |

*Decision.* The question is open-ended, and it asks for "an asymptotic formula (or even a decent estimate)". The formula is found for both ensembles that the source gives as examples and for a class that contains the usual ensembles with a bounded spectral density; for the remaining tame ensembles there are two-sided power estimates, and it is proved that the class as a whole admits nothing better than $o(L^{2m})$. In this sense **N094 is solved**. I accept the label "solved" under two conditions:
1. The first lines of the sheet say *in the sense of the source* and name the scope (wording in A.8); never "completely solved".
2. "What remains open" names: the exact order for ensembles with unbounded $B_L$, first of all random spherical harmonics (N096) and monochromatic windows; rates in Theorem 2; a lower bound without the two-point condition; whether the additional smoothness in Theorem 6(a) is needed for $m=2,3$.

A stricter reader could ask for the exact order for *every natural* tame ensemble, spherical harmonics included. Under that reading the answer would be "partial". I think that this reading is not that of the source: spherical harmonics are not among its examples in Section 2, they are a separate problem of the collection (N096), and the parenthesis "or even a decent estimate" is satisfied for them.

---

## A.7 Novelty

*Searches* 04:15–04:47 PT, arXiv (21 queries, titles, abstracts, full-text fields), citing works of [BMM24], [BMM25], [McA26], [Sev] (Semantic Scholar), Crossref. New items looked at: arXiv:2512.17076 (vanishing of the second chaos of the number of components for random spherical harmonics with normalised coefficients; no variance bound for the number of components), arXiv:2610.37240 (volume, area, Euler characteristic of the unbounded component), arXiv:2607.09946 (nodal volume on manifolds). No competing result.

- **Theorem 1: new as far as I can tell**, also in $\mathbb R^m$: for the number of components [BMM25, Theorem 4] has $R^m\int_{\Lambda_{2R}}\sup|K|$, i.e. $R^{(3m-1)/2}$ for a sharp spectral cut-off, and its authors point out that the bound should not be optimal for oscillating correlations. The use of the reproducing kernel space removes this loss.
- **Theorem 2: new as far as I can tell.** Known in $\mathbb R^m$ for integrable covariances ([BMM24], [BMM25], [McA26]). Neither the manifold case nor non-integrable correlations were known.
- **Theorem 3: new as far as I can tell**; method of Aizenman, Kesten and Newman. Known (Severo) if the density is positive near 0.
- **Corollaries 4–6: new as far as I can tell**, except the variance limits in Corollary 4, which are items (6), (8) of the sheet. Lower bounds of the order $T^m$, $L^m$ were on the sheet; the upper bounds there had the factor $(\log L)^m$ (cube) and the exponent $\frac{3m-1}2$ (ball, band-limited).

---

## A.8 Required corrections and accepted wording

*Proofs and theorems of [I], version 2:* none.

*Proposed sheet text ([I, Section 16]):*
- **G1.** Item (13), last sentence: "for every function $\chi\not\equiv0$ of bounded variation with compact support" must read "for every function $\chi$ of bounded variation with compact support that is not zero almost everywhere". (For $\chi=\mathbf 1_{\{1\}}$ the statement is false: the ensemble is then a single eigenspace or 0.) The statement of Corollary 5 is correct.
- **G2.** Item (11): "uniformly square integrable at large distances (in the scale $1/L$)" must be made precise: $\lim_{b\to\infty}\limsup_{L\to\infty}\sup_{p,\mathcal P}\sum_{q\in\mathcal P,\,d(p,q)\ge b/L}\ \sup_{d(q,q')\le1/L}|K_L(p,q')|^2=0$, $\mathcal P$ running through the sets of points with mutual distances $\ge1/L$. One sentence with the counterexample of A.3.8 is worth its place on the sheet.
- G3 (optional). The line "$B_L$ is bounded if and only if, roughly, the spectral density is bounded" is a heuristic; keep the word "roughly".

*Accepted:* items (11) (with G2), (12), (13) (with G1), (14), and the paragraph "Proof in brief".

*Accepted head of the sheet:*

> **solved** in the sense of the source, which asks for "an asymptotic formula (or even a decent estimate)": for all ensembles with a bounded spectral density and uniformly square integrable correlations, $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ with $\sigma^2>0$, and $N(f_L)$ satisfies the central limit theorem. This includes both examples of Nazarov and Sodin, Kostlan's ensemble and trigonometric polynomials with frequencies in a cube, and also random real algebraic hypersurfaces and band-limited functions on every closed manifold. In general $\operatorname{Var}N(f_L)\le C\,B_L\,L^m$ with the Bessel constant $B_L$ of the ensemble, and for the class of all tame ensembles nothing better than $o(L^{2m})$ is true. The exact order for ensembles with a concentrated spectrum (random spherical harmonics, problem N096; monochromatic waves), where we have $c\,T^{m-1}\le\operatorname{Var}\le C\,T^{m+1}$, remains open.

(The last two sentences depend on [II] and on `audit_hostile_B.md`. The supplement `constructor_A3.md` of 04:46 PT, on stationary fields on $\mathbb R^m$, is not covered by this report.)

*Index entry:* `result: solved`, `progress: full`; the literature status stays as it is.

---

# Part B. Version 1

*This part was finished before version 2 was assigned. The verdicts on `constructor_A2.md` remain useful for [II], whose Sections 3, 4, 6 and 7 are unchanged. The decision "partial" in Sections 0 and 1 below refers to version 1 only and is replaced by A.6.*

## B.0 Verdicts for version 1

| Claim | Verdict |
|---|---|
| Theorem 1 (general upper bound) | **VALID** |
| Theorem 2 (asymptotic formula, central limit theorem, coverings, nodal domains) | **VALID** |
| Theorem 3(a), (b) (property (LU)) | **VALID** |
| Corollaries 4, 5 | **VALID** |
| Theorem 6(a), (b) | **VALID** |
| Theorem 6(c) (infinite variance under $C^{2,2}$, $m\ge4$) | **VALID WITH FIXES** (F3, one word on the index set) |
| Theorem 7 | **VALID** |
| Theorem 8(a), (c) | **VALID** |
| Theorem 8(b) | **VALID WITH FIXES** (F1: the statement must say that the spectral measure of the limit field has no atoms) |
| Corollaries 9–11 | **VALID** |

No fatal error was found. I re-derived every step on paper before I compared it with the text. The fixes F1–F6 (Section 11) are changes of wording and of references. **N094 is not solved by this in the sense of the source; it is a strong partial solution** (Section 1). Novelty: Section 10.

---

## 1. What the source asks, and what is answered

*Source.* [NS16] = arXiv:1507.02017, §1.5.2: for $X$ compact and $n_\infty(X)>0$, "Finding an asymptotic formula (or even a decent estimate) for the variance of the total number of nodal components in such regimes remains an open problem". "Such regimes" are the parametric tame ensembles on a compact manifold.

*"Tame" word by word* ([NS16, Definitions 1–6]). A parametric ensemble is a family $f_L$ of Gaussian functions, $L$ in a countable set of numbers $\geq1$ with $+\infty$ as the only limit point, always normalised ($\mathbb Ef_L^2=1$). *Controllable*: in every chart and on every compact set $\liminf_L\inf\det C_{x,L}>0$ for the covariance matrix of the scaled gradient, and $\limsup_L\|K_L\|_{L,Q,2}<\infty$, i.e. scaled bounds in $C^{2,2}$. *Tame*: controllable, and for almost every $x$ the scaled kernels converge to a translation invariant kernel whose spectral measure has no atoms. The paraphrase in [II, §0] agrees with this. On a closed manifold finitely many charts suffice, so the constants are uniform.
- Theorem 6(a) assumes more smoothness, $C^{2m+3,2m+3}$ (or $C^{3,3}$ and the condition on the Hessian). Theorem 6(c) shows that some additional smoothness is necessary for $m\ge4$.
- The ensembles of Theorem 6(b) and (c) are tame in *every* point of the definition (checked one by one, Sections 6.2, 6.3): normalisation, countable set of $L$, lower bound for the gradient, $C^{2,2}$ bounds, limits at almost every point, no atoms.
- Remark: [NS16, remark after Theorem 2] says that under $C^{2,2}$ the convergence holds in $L^q$ for some $q(m)>1$ with $q(m)\to1$. The example of Theorem 6(c) has infinite moments of all orders $q>\frac{m+1}{m-1}$, which is consistent with this.

*Decision.* What is proved:
1. an asymptotic formula and a central limit theorem for all ensembles with integrable correlations whose limit fields satisfy (LU); Kostlan's ensemble, one of the two examples that [NS16, Section 2] gives for the setting of §1.5.2, is included;
2. for the class of all tame ensembles the bound $o(L^{2m})$, and a proof that no better bound holds for this class. So a formula or an estimate in terms of the local limits alone does not exist, and the question must be restricted to classes with quantitative decorrelation;
3. two-sided estimates in terms of the Hilbert–Schmidt norm $\kappa_L$ of the correlations.

What is not covered: the order of the variance for long-range ensembles. Among them is the other example of [NS16, Section 2], trigonometric polynomials with the frequencies in a cube (limit covariance: a product of sinc functions, not integrable), for which the sheet has $L^m\lesssim\operatorname{Var}\lesssim L^m(1+\log L)^m$, and the spherical harmonics (N096). So the literature status of N094 stays **open/partially solved**, and "our progress" is **partial**, with a large part of the question settled. The sheet must say this in plain words.

---

## 2. Theorem 1

*2.1 Reduction (Lemmas 2.1, 2.2).* Checked: the partial sums $\sum_{i\le n}|\partial^\alpha h_i|^2$ increase to the continuous function $\mathbb E|\partial^\alpha f_L|^2$, so Dini's theorem gives uniform convergence; the series converges in $C^{k-1}$ by Itô–Nisio; polynomials of degree $\le3$ in an embedding interpolate two 1-jets at distinct points (Hermite); an independent summand can only increase the covariance of $(U(p),U(q))$, so (FR) holds. $f\in C^2$ is needed for the absence of singular zeros (Bulinskaya), hence $k\ge3$. Lemma 2.2: a median bound and Chebyshev's inequality for the truncated counts give uniform bounds of the second moments without any a priori moment bound. This is important because *no* moment of order 2 is known in advance under $C^{3,3}$; correct.

*2.2 Variance identity (Section 3).* (3.1) re-derived by the coarea formula for $\{(p,\xi):\mathcal M(p)\xi=0\}$: the normal of $\Delta_{reg}$ at $\xi$ is $Y(p)/|Y(p)|$ because the derivative of $\langle\xi,Y(p)\rangle$ in $p$ vanishes at a singular zero; the factor $(K_L(p,p)/\det A(p))^{1/2}$ is right. The one-sided values differ by at most 1 per Morse ball and by at most $n_0$ for a covering ($\le 2n_0$ for the difference count). Proposition 3.2 also follows from $\operatorname{Var}$ of the Ornstein–Uhlenbeck image, $\Phi_K(s^2)-\Phi_K(0)$.

*2.3 The positive form (Lemma 4.1).* $(\mathsf X,\mathsf X^t)$ has the density $\mathbb E_Z[g_{1-t}(\cdot-\sqrt tZ)g_{1-t}(\cdot-\sqrt tZ)]$; so $B_t$ is a Gram form in $L^2(Z;\mathbb R^D)$ and $|B_t(Q,Q')|\le\frac12(B_t(Q,Q)+B_t(Q',Q'))$. Absolute convergence for $t<1$ follows from the growth $r^{D-1}$ of the discriminant. Correct, and this is the point that removes all hypotheses on distant pairs.

*2.4 Two-point density near the diagonal (Lemma 4.2).* With canonical correlations $\rho_1\ge\rho_2\ge\dots$ of the two 1-jets, $\det\Sigma_t=\det A(p)\det A(q)\prod(1-t^2\rho_i^2)$. By Courant–Fischer $1-\rho_2^2$ is bounded below by the minimal conditional variance on an $m$-dimensional space of functionals; for $v\cdot\nabla F(w)$ given $U(0)$ one gets $\ge\frac14a^2|w|^2$, for which only the second derivatives $\partial_v\partial_w$ with unit vectors (rank-one directions) are needed, exactly as in (S2). So the density is $\le C(1-t^2)^{-1/2}(1-t^2+ct^2d^2)^{-m/2}$; the integral over a small ball is $\le C(1-t)^{-1/2}\log\frac e{1-t}$, and this is integrable in $t$. Correct. (S2) holds for plane-wave limits, because $(v\cdot\xi)(w\cdot\xi)$ is not affine on a sphere.

*2.5 Summation.* The number of bad pairs of cells is $\le C\iint|J_L|^2$ by the Lipschitz bound of $|J_L|$; each contributes at most $\omega(t)$; the good pairs contribute $C\iint|K_L|$. The constants depend on $X,A,a$ only. The second inequality is Cauchy–Schwarz. Correct.

*2.6 Independent consistency test.* I looked for a counterexample with bumps of amplitude $\delta^k$ and wave length $\delta$ that are active when the field is flat. They give $\mathbb EN^2\gtrsim\delta^{(k-1)(m+1)-2(m-1)}$ up to factors from the location. For $k=3$ the exponent is $4>0$ in every dimension, so there is no contradiction to Theorem 1; for $k=2$ it is $3-m$, which is the example of Theorem 6(c). So the smoothness $C^{3,3}$ in Theorem 1 is what this mechanism allows.

---

## 3. Theorem 2

*3.1 Local jumps (Section 5).* Checked with own proofs: near a non-degenerate singular zero $Z(g)\setminus\{0\}$ is transversal to small spheres; the numbers $a_R^\pm,b_R^\pm$ do not depend on the bump; the "arms" (parts of the zero set that join $\partial B_r$ to $\partial B_R$) are the same for both signs. If at most one component on each side reaches $\partial B_R$, then the global jump is $a_R^+-a_R^-$, for every topology of $X$; for a covering it is $n_0$ times this number, because the relation "two lifts of the exterior component are connected" is generated by connections outside the small balls. Correct. For $m=2$ a node is the case to test: four arms, on the event $b_R^\pm\le1$ all four are joined outside, and the jump is $\pm1$ or $0$ as it should be.

*3.2 The gradient formula (Lemma 7.1(c)).* $DS(\mathsf X)=s\int\Theta(p;\mathsf X)Y(p)dV_L(p)$. The factor $(\det A)^{-1/2}$ of (3.1) (after $|Y(p)|^{-1}K_L(p,p)^{1/2}=1$) cancels against the Gaussian disintegration on $L_p$; the result is the conditional density $\psi_p$ of the 1-jet at $0$ times the conditional mean of the jump. Only one conditioned point enters. This is the central point of the proof, and it is correct. Numerical test: Section 9.1.

*3.3 Uniform smoothing error (Lemma 7.1(a)).* $\mathbb E|N-S|^2=\Phi(1)-2\Phi(s)+\Phi(s^2)\le\Phi(1)-\Phi(s)\le L^m\delta(s)$ with $\delta$ independent of $L$, from (4.2) and (S3). Correct.

*3.4 Order of limits (Section 8.2).* For fixed $s<1$: first $L\to\infty$ with $R,b$ fixed, then $R\to\infty$ (by (LU)), then $b\to\infty$ (by (S3)); at the end $s\to1$, uniformly in $L$. The replacement of $\Theta$ by $\Theta^R$ costs $\mathbb P(G_{L,p}\notin\mathsf{Good}_R)^{1/8}$, and $\limsup_L$ of this probability is at most $\mathbb P(G_p\notin\mathsf{Good}_R)$, because $\mathsf{Good}_R$ is open (portmanteau). Dominated convergence in $p$: the inner integrals are bounded by $C_s$. Correct. No condition of mixing is used.

*3.5 The constant (Lemma 8.1).* The formula agrees with McAuley's covariance formula ([McA26, (2.2), (3.5)]); the difference operator there is "count of $g+\varepsilon\rho$ minus count of $g-\varepsilon\rho$" in a large cube, which is $\mathsf j_\infty$ on $\mathsf{Good}_R$. The hypotheses of [McA26, Theorem 2.3(1)] in version 2 (in version 1 the numbering is different) are those quoted in Lemma 8.1(c). Theorem 2 itself does not depend on this theorem; it is used only to identify the constant.

*3.6 Positivity.* $\sigma^2>0$ follows from Theorem 8(c) of [II], whose proof does not use Theorem 2; no circle. For the ensembles of the corollaries it follows also from the verified Theorem H of `nodal-variance-lower`.

*3.7 Central limit theorem (Section 9).* $\Gamma=\int_0^1\langle DS,P_rDS\rangle dr=\int Q_L(p)dV_L(p)$. The covariance of $Q_L(p)$ and $Q_L(p')$ tends to 0 for almost every pair, because each $Q_L(p)$ is, up to $\epsilon$ in $L^2$ and uniformly in $L$, a continuous function of finitely many values of the local field, and the values near $p$ and near $p'$ are asymptotically independent. Then Stein's equation for every subsequential limit. Correct. The approximation is legitimate because the local field converges in law and the functional of the *limit* field is square integrable; I checked that the quality of the approximation is uniform in $L$ only in the sense of the upper limit, which is enough.

*3.8 Passage to general $f_L$, nodal domains.* Section 8.1 (approximation depending on $L$, Fatou for the lower limit) and 8.4 (the exact sequence of the pair $(X,Z)$ with $\mathbb Z/2$ coefficients; the number of nodal domains differs from $N$ by at most $b_0(X)+\dim H_{m-1}(X;\mathbb Z/2)$) are correct, also for sections of non-trivial line bundles and for disconnected $X$.

---

## 4. Theorem 3

*4.1 Case (a).* Source read: Severo, version 2 (28 August 2023) of arXiv:2208.04340, published in Int. Math. Res. Not. 2024, no. 11, 9002–9009: stationary, ergodic, covariance in $C^8$, $(f,\nabla f)(0)$ non-degenerate, spectral density uniformly positive near 0 (Remark 1.3: satisfied if the covariance is integrable with positive integral). The first arXiv version had stronger hypotheses (non-negative covariance), so the reference must be to the published version (F4). Under (S1)$_4$ the limit covariance is $C^8$ by Fatou's lemma. The transfer to the conditioned field: $F=G+c\cdot U$ with $G,U$ independent; Fubini; along $\theta c\cdot v$, $\theta\in[2^{-j-1},2^{-j}]$, the expected number of singular zeros outside $B_1$ and on all chosen spheres is $\le C2^{-j}(\int|c|+\sum_l\int_{\partial B_{R_l}}|c|)$, summable in $j$; so one value of $\theta$ serves for all radii. Correct.

*4.2 Case (b).* The argument of Aizenman, Kesten and Newman was checked step by step.
- Lemma 10.1: if two components of $\{g-\varepsilon p=0\}$ near a saddle both reach $\partial B_R$, then the two positive cones lie in different components of the positive set, both reaching $\partial B_R$ (parity of crossings with a properly embedded hypersurface). Correct for all $m\ge2$, and the case of the other sign follows from $G\overset d=-G$.
- Family $\hat F_s+zh_s$ with $z$ in the direction of one white-noise functional: the non-degeneracy (10.2) uses that $e$ is discontinuous while $\varphi$ is smooth. Correct.
- Step 2 (truncation at the distance $n^{1/(8m)}$): the error of the truncation is $O(n^{-k})$ for all $k$ in $C^3$ on $B_{3n}$, against polynomial losses of the densities. Correct.
- Step 3 (at most one event in a short window) uses that no two singular zeros occur at the same $z$. Correct.
- Step 4: the blocks are revealed by a predictable rule; each cluster gives a martingale with bounded increments; Azuma with a union bound over the length; $\sum_c\#\mathcal R(\mathcal C_c)^{1/2}\le\nu^{1/2}(\sum_ik_i)^{1/2}$; $\mathbb E\nu\le Cn^{m-1}$. In the lower bound $k_i$ changes by $-1$ exactly when two clusters are joined, and otherwise not, since the sets outside $\operatorname{supp}h^{(i)}$ do not depend on $\zeta_i$. The sign is therefore definite, and $\mathbb P(\mathcal E_n)\le C_\eta M^m(\log n)^{1/2}n^{-1/2}$. Correct.

I tested the statement numerically for a field to which Severo's theorem does not apply (Section 9.2).

---

## 5. Corollaries 4 and 5

- *Kostlan.* The restriction to the sphere has strong correlations at antipodal points; the proof works on $\mathbb{RP}^m$ with the line bundle of the parity of $n$ and uses the covering count for $\mathbb S^m$. So both parities of $n$ are covered. Constants: $\operatorname{vol}(\mathbb{RP}^m)=\frac12|\mathbb S^m|$ and $n_0^2\cdot\frac12|\mathbb S^m|=2|\mathbb S^m|$. This agrees with item (6) of the sheet. $|J_L|\le C(1+n\theta^2)\cos^{n-2}\theta$, so (S3) holds.
- *Real algebraic manifolds.* The off-diagonal estimate of the Bergman kernel in $C^k$ gives (S3) on each component and exponentially small correlations between different components. Correct.
- *Smooth multipliers.* The limit field is $q*W$ with $\hat q=c\,\chi(|\xi|)$, a real Schwartz function since $\chi$ is even and smooth. (S3) by finite propagation speed. $\chi$ may vanish near 0, and then only Theorem 3(b) applies. Correct. The sharp cut-off is not covered by this version, as the text says.

---

## 6. Theorem 6

*6.1 Part (a).* Lemma 2.1: the number of the components that meet a unit ball is $\le C(1+M/\beta)^{m/(k-1)}$ by comparison with Taylor polynomials on cubes of side $\sim(\beta/M)^{1/(k-1)}$ and Milnor's bound. The flow argument is correct and needs no transversality at the faces. $\mathbb P(\beta\le b)\le C_\epsilon b^{1-\epsilon m}$. So moments of order $<\frac{k-1}m$ are bounded in the scale $L^m$; with $k=2m+2$ this exceeds 2, and the $L^1$ convergence of [NS16, Theorem 3] becomes $L^2$ convergence. Lemma 2.3 ($\kappa_L\to0$ for tame ensembles): correct, by Cauchy–Schwarz for the blocks of a positive operator and Wiener's theorem.

*6.2 Part (b), the counterexample.* $f_{L,s}=\sqrt{1-s}\,g_L+\sqrt s(\xi\cos Lx_1+\eta\sin Lx_1)$, with $s=s_L\to0$ slowly. Mean count given the amplitude $T$: of order $L^m$ for small $T$. For large $T$: components inside a cube need a point with $f=0$ and $\partial_jf=0$, $j\ne2$, which has density $\le Ce^{-cT^2}$, and components that meet the boundaries of the cubes are at most $CL^m/\varrho_1$ in the mean, uniformly in $T$ (I checked the one-dimensional integral $\int(1+T|\cos\theta|)e^{-cT^2\sin^2\theta}$ over a unit length, which is bounded). So $\operatorname{Var}\ge c(s)L^{2m}$. The diagonal choice of $s_L$ gives any $\varepsilon(L)$. *Tame in every point:* the kernel is $(1-s_L)K_L^g+s_L\cos L(x_1-y_1)$; normalised; $C^{k,k}$ bounds for all $k$; gradient covariance $\ge\frac12c$; the limit at every point is $k_G$ because $s_L\to0$; its spectral measure has a density. Index set $\mathbb N$. Correct. Numerical test: Section 9.3.

*6.3 Part (c).* $\mathbb P(A_j)\ge c(\sigma\delta)^{m+1}r$, $N\ge c(r/\delta)^{m-1}$ on $A_j$, so $\mathbb EN^2\ge c\sigma^{m+1}r^{2m-1}\delta^{3-m}$, unbounded for $m\ge4$. The kernel is $C^{2,2}$ because $\sigma_j\to0$ and the supports are disjoint. Normalisation does not change the zero set. Tame: at every $x\ne x_0$ the limits are those of $g_L$. Correct, with F3.

---

## 7. Theorems 7 and 8

*7.1 Theorem 7.* (a) integration in polar coordinates; (b) $\kappa_T=D_T^{-2}(\operatorname{tr}1+2\operatorname{tr}\mathcal A+\operatorname{tr}\mathcal A^2)\le C/D_T$. Correct.

*7.2 Theorem 8(a).* I re-derived the scheme: marked points are saddles of $f_1$ with a value of size $\delta$ and a prescribed local picture; the second field is pushed by $1+t\tau G$, with $G$ of Hilbert–Schmidt norm $\le(3k)^{1/2}$; the change of law is controlled by Chapman–Robbins; the drift changes the count near each marked point in one direction. Constants: $\epsilon_0,c_3,r_2$ (pattern), then $\epsilon_1,r_1$, then $\delta$, then $c_4,c_5,C_6,K_0$, all independent of $c_1$; $c_1$ is fixed last. Both error terms are $\le C\delta(L^m\mathcal Q)^{1/2}=C(c_1c_0)^{1/2}(\delta L^m)^{1/2}$, a small multiple of the main term. (M2) is used only for pairs with one point in $X_L$; so antipodal symmetry must be removed by passing to the quotient, which the covering version of the theorem allows. The quoted lemmas ([NL5, Lemmas 6.1, 6.2], [NL7, Lemma 3.2]) are statements on finitely many unit vectors of a Hilbert space; re-derived. Correct.

*7.3 Theorem 8(b), Lemma 6.2.* Idea: if no saddle of the limit field changed the count locally, then adding a large multiple of a plane wave would not change the mean count, but it removes almost all components. Checked: $tAh_x$ lies in the Cameron–Martin space of the conditioned field, so the law of the field at an event is equivalent to that of $G$; interior events with two exits on one side do not change the count (Case 2; for $m=2$ all four arms reach the boundary); boundary events are $O(R^{m-1})$. Correct. *The meaning of $\nu(F_p)$ requires that the spectral measure has no atoms* ([NS16, Theorem 1]), and Lemma 6.2 assumes this, but the statement of Theorem 8(b) and the statements file do not. $\kappa_L^0\to0$ does not imply it (a patchwork of independent plane waves on patches of slowly growing scaled size has $\kappa_L^0\to0$ and local limits with atoms). Fix F1.

*7.4 Theorem 8(c).* (S3) and the local limits give (M2) at distances $\ge r$; normalisation by the standard deviation does not change the zero set; $\nu(F_p)>0$ since the spectral support has interior points. Correct.

---

## 8. Corollaries 9–11

- *Corollary 9.* Input: the local Weyl law with remainder $O(\lambda^{m-1})$ for $d(x,y)<\epsilon_X$; source checked: Hörmander 1968, Theorem 4.4, in the form of [CH18, (4), (5)] (arXiv:1602.00730). Lemma 8.1(a): elliptic regularity for linear combinations with normalised coefficients gives the derivative bounds with constants independent of $w$; (b), (c) by interpolation of derivatives; at distances $\ge\epsilon_X/2$ the smoothed kernel vanishes and the error is controlled by unit windows, so $|K|\le C/w$. On the sphere the antipodal correlation is therefore small for $w\ge w_*$. Correct. The restriction $w\ge w_*$ is necessary for the method on general manifolds and is stated.
- *Corollary 10.* $\mathbb S^m\to\mathbb{RP}^m$ removes the antipodal symmetry. $D_n\asymp n^{m-1}$, $\kappa_n\le C/D_n$. Correct. For $m=2$ the sheet N096 has a better upper bound; the text says so.
- *Corollary 11.* $r_m(n)\asymp n^{(m-2)/2}$ for $m\ge5$ and equidistribution of the lattice points on the sphere (Pommerenke 1959) for all $n\to\infty$. (S2) by weak convergence. Correct. The page numbers of the reference are wrong (F6).

---

## 9. Numerical tests (evidence only)

*9.1 Gradient formula and variance identity* (`code_audit_A/identity.c`, output `identity.out`): random trigonometric polynomials on $\mathbb T^2$ with $D=9$ and $D=21$ coefficients; $\operatorname{Cov}(N(\mathsf X),N(\mathsf X^{t_0}))$, $t_0=0.9$, computed directly and by $\int_0^{t_0}dt\iint K(p-q)\,\mathbb E[j_pj_q|\det H||\det H'||\dots]\,p$, with the jumps measured topologically.

| $D$ | direct | by the formula | trivial bound with $\lvert K\rvert$, $\lvert j\rvert\le1$ |
|---|---|---|---|
| 9 | $0.0586\pm0.0005$ | $0.0561\pm0.0023$ | $0.945$ |
| 21 | $0.1376\pm0.0017$ | $0.1344\pm0.0075$ | $3.04$ |

The jump weights reduce the integral by factors of 17 and 23; so the test checks the signs and the normalisation of the formula, not only its size.

*9.2 Property (LU) without $\int k>0$* (`lu_test.py`, output `lu_test.out`): isotropic field in the plane with smooth spectral density supported in $0.6\le|\xi|\le1$, conditioned to have a singular zero at 0. Probability that the two positive cones at 0 lie in different components of the positive set in $B_R$ that both reach $\partial B_R$ (Lemma 10.1: $\mathbb P(G\notin\mathsf{Good}_R)$ is at most twice this).

| $R$ (in units of the wave length$/2\pi$) | 6 | 12 | 24 | 48 | 96 |
|---|---|---|---|---|---|
| band $[0.6,1]$, 4000 fields | $0.874(15)$ | $0.571(12)$ | $0.299(9)$ | $0.126(6)$ | $0.056(4)$ |
| $[0,1]$, $\int k>0$, 2000 fields | $0.553(17)$ | $0.351(13)$ | $0.178(9)$ | $0.093(7)$ | $0.045(5)$ |

In both cases the probability decays like $R^{-1}$; there is no difference between $\int k=0$ and $\int k>0$.

*9.3 Mechanism of Theorem 6(b)* (`plane_wave_mix.py`, output `plane_wave_mix.out`): $s=\frac12$; mean number of nodal domains divided by $L^2$ given the amplitude $T$. For $T=0$: $0.061$ ($L=16$), $0.058$ ($L=32$). For $T=6$: $0.1250$ and $0.0625$, i.e. exactly the $2L$ stripes of the plane wave, which is $o(L^2)$. So the mean count depends on $T$ in the order $L^2$, as Proposition 3.1 says.

---

## 10. Literature and novelty

*Searched* (arXiv by title, abstract and full-text search engines, 04:15–04:30 PT; citations of the sources through Crossref): number of nodal components or domains with "variance", "central limit theorem", "manifold", "Kostlan", "real algebraic", "band-limited", "monochromatic", "arithmetic random waves". *Read or looked at:* [NS16], [NS20], [BMM24], [BMM25], [McA26], [Sev]; McAuley–Muirhead arXiv:2501.14707; Ancona–Gass–Letendre–Stecconi arXiv:2501.10226 and Gass arXiv:2501.07356 (local functionals only); Stecconi–Todino arXiv:2607.09946 (nodal volume); Priya arXiv:2012.10302 (concentration in dimension 2); arXiv:2205.01065 (laws of large numbers for zero sets on manifolds); Muirhead–Wigman arXiv:2406.09659; Kişisel–Bayraktar arXiv:2604.18350. No result on the variance or a limit law of the *number* of nodal components on a closed manifold was found.

| Claim | Novelty |
|---|---|
| Theorem 1 | New as far as I can tell. Known: the identity and the near-diagonal bound ([BMM25] for $\mathbb R^m$, verified files on manifolds), and the bound by $\int\lvert K\rvert$ under a two-point condition in $\mathbb R^m$. New: the positive form removes every condition at a positive distance. |
| Theorem 2 | New on manifolds. In $\mathbb R^m$: variance [BMM24], [BMM25]; CLT [BMM24], [McA26]. McAuley mentions manifolds as a possible extension. The variance limits of items (6), (8) of the sheet are recovered, not new. |
| Theorem 3(a) | Transfer of Severo's theorem; small novelty. |
| Theorem 3(b) | New as far as I can tell; the method is that of Aizenman–Kesten–Newman. |
| Corollary 4 | The central limit theorems are new; the variance limits are known (sheet). |
| Corollary 5 | New. |
| Theorem 6 | (a) and (b) new as statements; the mechanism of (b) is that of [NS16] (atoms give a random limit); (c) new, and it completes the remark on $L^q$ in [NS16]. |
| Theorem 7 | Direct consequence of Theorem 1; new. |
| Theorem 8 | New in this generality; the method comes from [NS20] and the files on the variance lower bound. |
| Corollaries 9–11 | New for manifolds; Euclidean analogue of the exponent $\frac{3m+1}2$: [BMM25, Corollary 2]. |

---

## 11. Required fixes (all minor)

- **F1.** Theorem 8(b) in [II] and in the statements file: add "whose spectral measure has no atoms" to the condition on $F_p$ (needed for $\nu(F_p)$ and for Lemma 6.2). The same words in item (16) of the sheet text.
- **F2.** [II, §10, item 1]: "under a slightly stronger smoothness condition" is an overstatement. Write "under the smoothness $C^{2m+3,2m+3}$, or under $C^{3,3}$ and the condition (S2) on the Hessian".
- **F3.** Theorem 6(c): "for all $L$" means: for $L$ in a countable set of numbers $\ge4/\operatorname{inj}(X)$ (so that the chart ball $B_2$ is embedded) with the limit point $+\infty$.
- **F4.** References: Severo must be cited in the published version (IMRN 2024, no. 11, 9002–9009; arXiv version 2), since version 1 has stronger hypotheses; McAuley: the numbering (Theorem 2.3) is that of arXiv version 2.
- **F5.** The remark after Corollary 9 (every fixed $w>0$ on manifolds without conjugate points) has no proof or reference in the text; keep it off the sheet.
- **F6.** [Pom] is Acta Arith. 5 (1959), 227–257 (not 115–125).

---

## 12. Accepted wording for the sheet (for the versions audited here)

The proposed items (11)–(14) of [I, §15] are accepted as they stand. (15): accepted. (16): accepted with F1 ("… suppose that at the points of a set of positive measure local limits exist whose spectral measures have no atoms and whose density of nodal components is positive …", and "two points at any distance $\ge r/L$, for every $r>0$"). (17): accepted. In front of them one sentence that states the scope:

> *These results answer the question for ensembles with integrable correlations and show that for the class of all tame ensembles nothing better than $o(L^{2m})$ is true. The order of the variance for ensembles with slowly decaying correlations (trigonometric polynomials with frequencies in a cube, sharp spectral cut-offs, spherical harmonics) is not determined by them.*

"What remains" must no longer list the central limit theorems for Kostlan's ensemble and for real algebraic manifolds, nor "no estimate for monochromatic windows".

---

## 13. Remark on the announced second version

Since 04:05 PT the folder contains a note of the constructor that a stronger version of [I] is in preparation (`constructor_A_v2.md`: order $L^m$ whenever the spectral density is bounded, hence for sharp cut-offs and for cube and ball frequencies; no hypothesis (LU)). If it is verified, item 1 of the decision in Section 1, the scope sentence of Section 12 and items (11), (13), (14), (17) must be replaced. This report does not cover it.
