Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` and `constructor_A2.md` (variance of the number of nodal components on closed manifolds; N094)

**Status: first version, 22 December 2026 (started 04:03 PT).**

**Objects.** `constructor_A.md`, md5 52a9d079d018774a4cc1a99767909545 (Theorems 1–3, Corollaries 4, 5; below [I]); `constructor_A2.md`, md5 fe1c64361d80aaa74cf0ff0f7eb666f9 (Theorems 6–8, Corollaries 9–11; below [II]); `blind_statements_A.md`, md5 b1dde57b9ccfb38f8c81db445f549156. No `blind_reconstruction_*` file was opened. A stronger second version of [I] is announced in the folder since 04:05 PT; it is not the object of this report (Section 13).

## 0. Verdicts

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
