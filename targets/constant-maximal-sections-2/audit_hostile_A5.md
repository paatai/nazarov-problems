Curated by Paata Ivanisvili

# N110: hostile audit of targets/constant-maximal-sections-2/constructor_A5.md

Start: 29 December 2026, 23:56 PT. End: 30 December 2026, 00:46 PT.

Audited: md5 108543b58c1775d563179cbbc36bc70c, repository at 9d196bcca. [C1], [C3], [C5] = constructor_A.md, constructor_A3.md, constructor_A5.md of targets/maximal-sections-cartan. Programs and outputs: folder n110_A5_audit_code/. I did not read any blind reconstruction.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 24 (pointwise inequality (I)) | **VALID WITH FIXES** (issues 1, 2). Confirmed by my own programs for all 0 < Psi < pi and all admissible T: quotient <= 0.834 (author: <= 0.885; true maximum about 0.702). |
| Theorem 19 (SO(3), dim E = 5) | **VALID** (given Proposition 24) |
| Theorem 20 (polar groups with -x in Gx) | **VALID** |
| Theorem 21 (SU(3), dim E = 8) | **VALID** ([C3, Theorem 12] derived again) |
| Corollary 28 (a), (b) | **VALID**, given [C5, Corollary 27] for d = 14, 26 and the other d (verified folder; not derived again) |
| Proposed text for the sheet (Section 10) | **VALID WITH FIXES** (issue 3) |

No fatal issue. The only serious defect of the text is that the result of the main computer run is missing (issue 1).

## 2. Steps

| Step | What I checked | Result |
|---|---|---|
| A. Section 1 | (1.1)-(1.4), c^_0 = 3/8, c^_6 = 3/1280, omega, sign of the sin 6psi term; (1.4) numerically for a body: 0.04777 / 0.04779 | correct |
| B. Lemma 22 | limit rho -> 1 without smoothness, [C1, Lemma 2] (proof read; exact for i <= 60, 60 digits for i <= 40), H^{5/2} regularity | correct |
| C. Lemma 23 | own derivation; numerically at 6 points (s,t), three with r < abs(t) on a part of the chamber: agreement 4*10^-5 | correct |
| D. Calibration, Theorem 19 | null Lagrangian, boundary terms, kink at abs(sigma) = 1, one t for all slices, symmetry delta -> -delta, conclusion | correct |
| E. Section 4 | Lemmas 25, 26, (4.1)-(4.7); kernel against the series at 14 points: 10^-8 | correct |
| F. Section 5 | (B1)-(B7), program read and run, own program | correct, issues 1, 2 |
| G. Section 6 | every estimate recomputed, wall modes read and run, own program | correct, issue 5 |
| H. Theorem 20 | facts on polar actions, regularization, conclusion | correct |
| I. Theorem 21 | [C3, (2.2), (3.1), (4.1)], integration over y | correct |
| J. Corollary 28 | list of cases, connectedness of level sets, d = 5 | correct |

## 3. Issues

**Fatal:** none.

**To be fixed**

**1. Section 5, the result is missing.** The section ends with the placeholder RESULTMAIN, and `code_A/cert5iv_out.txt` does not exist. Replace the line "**Result** of `cert5iv main ...` ...: RESULTMAIN" by:
> **Result** of `cert5iv main 0.02 3.1216 0.01 0.01 0.02 60 1` (output `code_A/cert5iv_out.txt`): for all $\Psi\in[0.02,3.1216]$ and all $0<T\le\tan\frac{\pi-\Psi}3$ the quotient of the left and the right side of (I) is at most $0.885$ ($326\,818$ boxes in $(\Psi,a)$). A second program, written independently (other bounds for the remainder, other treatment of the maximum over $\sigma$ and of small $T$), gives $0.834$ for $0.002\le\min(\Psi,\pi-\Psi)$ and $0.619$ for $0<\min(\Psi,\pi-\Psi)\le0.002$.

The complete output of the three runs (main, wall, wall2) is in n110_A5_audit_code/cert5iv_out.txt; copy it to `code_A/cert5iv_out.txt`.

**2. (B5), the number 1.33.** "$\sum_j|v_j|N^{-2}\le1.33$ ($|v_1|\le\frac32$, $|v_2|\le0.963$, $|v_j|\le2$)": these three bounds give only 1.48. The number is right. Replace the bracket by:
> ($|v_1|\le\frac32$, $|v_2|\le0.963$, and $|v_j|\le1.34$ for $j\ge3$: with $\Psi'=\min(\Psi,\pi-\Psi)$ we have $1-|X|=2\sin^2\frac{\Psi'}2$ and $\sin\Psi\ge\sqrt2\sin\frac{\Psi'}2$, so (4.6) gives $|v_j|^5\le(2j+1)(1-|X|)\big(\frac2{\pi\sin\Psi}\big)^2c_j^4\le\frac4{\pi^2}(2j+1)c_j^4$, $c_j=(j-\frac12)^{-1/2}+(j+\frac32)^{-1/2}$; this decreases in $j$ and is less than $1.34^5$ for $j=3$. So the sum is at most $0.667+0.155+1.34\cdot0.331<1.27$)

**3. Section 10 (sheet).** (a) The words "except possibly in $\mathbb R^5$ and far from a ball" are not in Part A but in item (2) of "Our progress" on page 1. (b) In (v') case (3) "$\dim E\ge2$" is missing; for $E=\{0\}$ the condition is empty and the statement is the open question. Replace "(3) $G$ is connected, acts on $E$ polarly" by "(3) $\dim E\ge2$, and $G$ is connected, acts on $E$ polarly". (c) These sentences of the sheet become wrong and must be replaced as well:
- (v): "If $d\ne5$, then $K$ is a ball. If $d=5$, then $K$ is a ball provided that ... does not depend on $K$. No smoothness of $K$ is assumed." by "Then $K$ is a ball. No smoothness of $K$ and no closeness to a ball is assumed; for $d=5$ see (v$'$)."
- (v): "Closeness to the ball is needed only for $SO(3)$ in $\R^5$; for the other three groups see (vi)." by "For $SO(3)$ in $\R^5$ and bodies that are not close to a ball see (v$'$), for the other three groups see (vi)."
- (v): "$SO(3)$-invariant bodies in $\R^5$ that are far from the ball are not excluded." by "For bodies that are far from the ball see (v$'$)."
- What remains open: delete "For $SO(3)$-invariant bodies in $\R^5$, see (v), it is open far from the ball."; replace "Near the ball it is settled for bodies with a symmetry group as in (v), and for real-analytic bodies" by "It is settled for bodies with symmetries as in (v), (v$'$), and near the ball for real-analytic bodies".

**Cosmetic**

**4. Lemma 22.** After "for $\psi,\psi+\delta\in[0,\frac\pi3]$" add: "(the points of $\partial K$ whose $E$-component has a double eigenvalue lie in a set of dimension $d-2$ and do not matter)".

**5. Section 6.** With $|h|\le0.15\psi$ one gets $\beta+2hT-b\ge0.13566$, not $0.1357$. Replace "$|h|\le0.15\psi$" by "$|h|\le0.1433\,\psi$" (true for $\psi\le0.007$: $|h|\le\frac3{4\pi}(\psi-\frac{\sin6\psi}{15})\le\frac3{4\pi}(0.6\psi+2.4\psi^3)$); then the number is $0.1358$.

**6. End of Section 5.** "With smaller boxes the quotient tends to about 0.77" describes the program, not the inequality. Replace it by: "The quotient itself, computed from the series (2.1) without boxes, is at most $0.702$ (near $\Psi=0.70$, $T=0.53$)."

**7. Theorem 20.** Only three facts on polar actions are used, not a classification. Replace "Facts [Dadok 1985; Palais–Terng]:" by "We use the following facts on polar actions of connected groups, not the classification [Dadok 1985; Palais–Terng] (the last one holds because every wall has a multiplicity $\ge1$):".

## 4. The points that decide the validity

**(i) The null Lagrangian for all $\sigma$.** With $r'=-rT$, $\sigma=t/r$ we have $\sigma'=\sigma T$, so for Lipschitz $\eta$: $\frac d{d\psi}[r^4\eta(\sigma)h]=r^4[\eta h'-Th(4\eta-\sigma\eta')]$ a.e. $r$ is Lipschitz and bounded below for each $y$ in the interior of the projection, so the integral over the chamber is $[r^4\eta h]_0^{\pi/3}=0$, because $h(0)=0$ and $h(\frac\pi3)=\int_0^{\pi/3}(2b-\beta)d\psi=\frac14-\frac14=0$. For $|\sigma|<1$, $\eta=\sigma^2$, the sum with $TD_s-2b(\sigma^2-\frac{\sigma^4}2)$ is $T(D_s-2h\sigma^2)-\beta\sigma^2+b\sigma^4$, since $h'-2b=-\beta$. For $|\sigma|\ge1$, $\eta=1$, it is $T(D_s(\psi,1)-4h)-(\beta-b)$; here $D_s(\psi,1)=D_s(\psi,-1)$, because $\int_0^{\pm1}P_n$ is $0$ for even $n\ge2$ and the same for both signs if $n$ is odd. So one $t$ for all slices is allowed, and small slices ($r<|t|$ on a part or on all of the chamber) are covered. Lemma 23 was confirmed numerically also for $|\sigma|>1$.

**(ii) The linear relation (Lemma 22) and what is compared.** $\ell(P_K-A_K)=0$ needs $A_K|_{S(E)}\in H^t$, $t>\frac32$; the slices give a Lipschitz density $\int\rho_y^4dy$, the Radon transform gains $\frac32$ derivatives, so $t=\frac52$. No smoothness of $K$ enters. Together with (1.3) for $\chi=1$ and $\chi=P_2(\mathsf F)$ all terms with $c_2-c_1$ cancel, and only $N_s\ge0$ with the weight $\omega\ge0$ is left; so an upper bound for $N_s$ is enough. This is the reason why the method works for all bodies.

**(iii) The inequality (I).** It is strict with a margin of 30 % (true quotient $\le0.702$). My two programs use own bounds in place of (4.3)-(4.6), (B1)-(B7) and Section 6; 1400 random points (also corners of the boxes) confirmed the enclosures of $\pm\hat\Phi$. Rounding: double precision, each quantity is inflated by an explicit bound of its error (tables $10^{-12}$, sums $10^{-9}$ in $\hat\Phi$, relative $10^{-11}$ in the end), which is far below the margin.

## 5. Details of the steps

**Step A. Section 1** (own derivation).
- e_psi, chamber 0 <= psi <= pi/3, -e_psi ~ e_{pi/3-psi}, F(e_psi) = cos 3psi, orbit density sin 3psi, P_j(F) harmonic of degree 3j (the invariant Laplacian is 9 d/dz (1-z^2) d/dz, eigenvalue 9j(j+1) = 3j(3j+3)): correct.
- (1.1): <x,nu> = max_g <gxg^T,nu> gives commuting matrices with eigenvalues in the same (weak) order; r' cos(delta) + r sin(delta) = 0; |S^4| (3/2) sin 3psi = 4 pi^2 sin 3psi and arc length r sec(delta) dpsi: correct. |T| <= sqrt 3.
- (1.2): the Jacobian of the projection of the hyperplane N^perp to F is |N_E|: correct. (1.3): divergence theorem in both halves; for invariant chi the gradient of f~ lies in the section: correct, no smoothness of K needed (normals exist a.e.).
- c^_0 = 3/8; c^_6 = (3/56)(1/16)(3003/40 - 3465/24 + 945/12 - 35/4) = (3/56)(0.04375) = 3/1280. Correct.
- (1.4): Lemma 22 + (1.3)[1] - 2(1.3)[P_2]: weight s^{-2} + 1 - 2P_2 = 2 + s^{-2} - 3s^2 = omega; right side (1 - 1/320)(1 - cos d) - (3/320) W with c^_6/c^_0 = 1/160: correct; W has the sign + 6 sin 6psi sin d because f' = -6(3/4) c^_6 sin 6psi. Correct.

**Step B. Lemma 22** (own derivation). f_1 = support function of the orbit of q, linear on the chamber, so the bracket in (1.3) vanishes at almost every point of the boundary; no smoothness of K is used, only that almost every point of dK has its E-component in the interior of a chamber (the singular set is a cone of codimension 2 in E, invariant under dilations about (0,y_0), so it meets dK in a null set: one sentence should say this, issue 4). Limit rho -> 1: f_rho -> f_1 uniformly, gradients bounded by the Lipschitz constant and convergent at regular points; dominated convergence. [C1, Lemma 2] for m = 1: the ratio of (E2) and (E3) is (-1)^i i!/(1/2)_i = l(P_2i), which is (E1); (E1) tested exactly for i <= 60, (E2)/(E3) with 60 digits for i <= 40 (`lemma2.py`); proof by Saalschütz's sum read. Regularity: rho_y^4 is Lipschitz with constant 4 sqrt3 rho_y^4, bounded, so its integral over F_K is Lipschitz, in H^1; the Radon transform on S^4 gains 3/2; so A_K is in H^{5/2}(S^4) and l is continuous there (needs t > 3/2). l(1) = 1, N_0 = 0 because A_{K_y}(q,.) is even and log-concave. Sign: 0 = l(c_2-c_1+N) = c_2 - c_1 - int N s^{-2}. **Correct.**

**Step C. Lemma 23** (own derivation). Disintegration (3/4)(1-sigma^2); coefficient of P_j in 1_{F>X}: (1/2) v_j(X); zonal function of degree k on S^4: P'_{k+1}/P'_{k+1}(1), so J_s = sum v_j P_j(s)(1-sigma^2)P_n'(sigma)/(2n(n+1)), n = 3j+1, and d/dsigma gives -(1/2) sum v_j P_j(s) P_n(sigma) = -Phi/2. Orbits over {r > R}: right end points have r' < 0, contribution + (3/2)J_s; area formula; -r^3 r' = r^4 T. The first term gives (3 pi^2/4)[(r^2-t^2)_+^2 - r^4] sin 3psi = -4 pi^2 r^4 2 b m(sigma). For |sigma| >= 1 J_s = 0 and D_s = -J_s(psi,0) = D_s(psi,1). **Correct**, also for slices with r(psi) < |t| on a part or on all of the chamber. Numerical test (`identities.py`): body with r = 1 + 0.06F + 0.012(2F^2-1), sections by quasi-random points on S^3, (s,t) = (0.3,-0.1), (0.6,0.25), (0.9,-0.4), (0.9,0.97), (0.9,1.0), (0.99,1.03): differences <= 4*10^-5 (values -0.07 to -4.84).

**Step D. Calibration, Theorem 19 from Proposition 24** (own derivation). h(0) = h(pi/3) = 0 (both integrals are 1/4), so the boundary terms of the null Lagrangian vanish; r is Lipschitz and bounded below for y in the interior of F_K; d/dpsi [r^4 eta(t/r) h] = r^4 [eta h' - T h (4 eta - sigma eta')]. The sum with Lemma 23 is as claimed for |sigma| < 1 and > 1. One t for all slices is allowed, because the bound E is a maximum over sigma for each (psi,y). Finiteness: int r^4 b sec(d) Q < infinity, so the difference may be formed. sup over t: A(u,.) is upper semicontinuous with compact support, the maximum is attained. Symmetry (psi,delta,sigma) -> (pi/3-psi,-delta,-sigma): Phi(-X,s,-sigma) = Phi(X,s,sigma), T D_s, T h, beta, b, Q invariant: correct, so delta > 0 is enough, 0 < delta <= (pi-Psi)/3. From delta = 0 a.e.: all slices are balls, K is O(E)-invariant, midpoints of chords parallel to u lie in u^perp, P_K = A_K = M_K on S(E). **Correct.**

**Step E. Lemmas 25, 26, (4.1)-(4.7)** (own derivation). Fourier coefficients with Mehler-Dirichlet: correct, also j = 0; on [pi,2pi] both sides are invariant under zeta -> 2pi - zeta. The range |a +- 3 eta| <= 2pi is covered. Lemma 26: ODE, variation of constants, (n+2)^2(n+1/2) >= (n+1.4)^3 for n >= 2 (difference 0.3n^2+0.12n-0.744), convexity bound of the sum: correct. (4.3), (4.4): expansion of AB - mu mu' with |A|, |B| <= 1: correct. (4.6): v_j' = -(2j+1)P_j: correct. (4.7): signs correct.

**Step F. Section 5 and the interval part** (0.02 <= Psi <= 3.1216).
*F1. The text (B1)-(B7).*
- (B1): with S = sin(zeta/2), p^2 = (1-X)/2, G = 2[(1-p^2)S] for S <= p and 2p^2[1/(S+sqrt(S^2-p^2)) - S] for S >= p; decreasing in S for S >= p; convex in X on p <= S, zero at p = 0, value 2(S-S^3) at p = S. This gives the three cases of the supremum; critical point p^2 = S^2 - 1/(4S^2), value 2S - 2S^3 - 1/(2S). Correct.
- (B2), (B3): correct. (B4): sin(phi)/phi decreasing, so sigma^2 (B - b_1 sigma^2) >= C_m phi^2 on the interval; correct; |sigma| >= 1 correct.
- (B5), part a <= a_0: derived again; the constants 1.6 and k_X are correct if sum |v_j| N^{-2} <= 1.33, but **the reason given for 1.33 is not sufficient** (issue 2; the number itself is right, numerically the sum is <= 0.859). Contribution 1.626 T^2 K_0^2 a_0 is below the number that is added. Part a >= 1.53: correct.
- (B6): correct. (B7): |W_dd| <= 43, |d_psi W_dd| <= 258, |W_ddd| <= 223: correct; d_delta Q > 0: correct (also: 17.5 sin d > sqrt((cos d - cos 6d)^2 + sin^2 6d) for 0 < d <= pi/3).
*F2. The program of the author.* `cert5iv.cpp` read completely: it does what (B1)-(B7) say; directed inflation 2.3e-16 per operation, 1e-15 for library functions; no error found. Compiled and run by me (1 core, 2.5 minutes): **main: worst ratio 0.88469 (326818 boxes); wall 0.6132; wall2 0.6300.** So the missing number of Section 5 is 0.885 (issue 1).
*F3. Direct floating-point check* (series (2.1), 2000 terms, no closed formula; `direct.py`): the quotient LHS/RHS of (I) is between 0.40 and 0.702; largest value 0.7015 near Psi = 0.70, T = 0.53. The closed kernel (4.2), (4.7) agrees with the series to 1e-8 at 14 random points (`kernelcheck.py`), max |e_j| / bound (4.5) = 0.47.
*F4. Own interval program, `own_main.cpp`* (written before looking for agreement; differences to the author's program: Legendre values by the positive sum P_n(cos t) = sum g_k g_{n-k} cos((n-2k)t), 60 terms of the series with v_j e_j at the box centre, own remainder bounds, maximum over sigma cell by cell, LHS at T_{i+1} against RHS at T_i, own treatment of small T and of a <= a_0). Bounds used, all derived by me: with u_j = sqrt(cos a) P_j(sin a), w_j = sqrt(cos eta) P_{3j+1}(sin eta),
 |theta_n| <= 0.094/N^2 for n >= 1 (because x + 1/4 < (Gamma(x+1)/Gamma(x+1/2))^2 < x + 1/4 + 1/(32x); proof by the quotient at x+1 and x),
 |e_j| <= (K_0/N)(r_j+t_j), |d_a e_j| <= K_0(r_j+t_j), |d_eta e_j| <= 3K_0(r_j(1+t_j)+t_j), r_j = 0.094/N^2 + tan a/(4N), t_j = 0.0105/N^2 + tan|eta|/(12N) (all j >= 1),
 |v_j| <= (2N/(N^2-1/4)) (2 sin Psi/(pi N))^{1/2} (N + 0.225/N + |cot Psi|) (energy of sqrt(sin) P_j; for N Psi >> 1 it is better than (4.6) by the factor sin Psi).
 a <= a_0 = 0.02 dist: +-Phi^ <= c_1 a + c_2 phi, e(a) <= T^2c_1^2a^2/(16B); all other sigma are excluded by cells. a >= 1.53: |Phi^| <= K_0 sum |v_j|/N.
 T <= T_0: +-Phi^ <= kappa on [0,phi_1] gives T^2 kappa^2/(16 B cos a cos phi_1), phi_1 is found by iteration from the bound |Phi^| <= K_0 sum|v_j|/N.
 **Result: for all Psi with 0.002 <= min(Psi, pi-Psi) (both sides) and all 0 < T <= tan((pi-Psi)/3): quotient <= 0.8333** (at Psi = 0.69, T = 0.52); 632500 boxes (Psi,a), 1 minute. File own_main_out.txt.
*F5. Own program for the walls, `own_wall.cpp`*: one computation for all lambda in (0,0.002], lambda = distance of Psi to the wall, in the variables a = 2p alpha, 3 phi = 2p kappa, p = sin(lambda/2). G_X = +-2p[g(z) - p^2 z], z = sin(zeta/2)/p, |G_{-X}| <= 2p^2 sin (away from pi), |E| <= K_0 min{X a + 3(X+Y)phi, 0.1045 S_3 + (tan a/4 + tan phi/12) S_2} with S_1 <= 5.4 lambda, S_2 <= lambda^2(ln(1/lambda)+1.8), S_3 <= 0.96 lambda^2 (S_i = sum |v_j|/N^i). alpha <= 50 by boxes; a >= 50 lambda by hand (only phi <= a/6 matter; contribution <= 0.0005 of the right side). **Result: quotient <= 0.619 (Psi = lambda, all 0 < T <= sqrt 3) and <= 0.578 (Psi = pi - lambda, all 0 < T <= tan(lambda/3)).** File own_wall_out.txt.
 Outer part a >= 50 lambda, by hand (B: lower bound of beta+2hT-b): (1) a <= 1.4, phi <= a/6: +-Phi^ <= K_0 U, U = lambda^2(2.05/a + 0.61) + 0.265 tan(a) S_2, so E <= T^2K_0^2U^2/(16 B cos a cos(a/6)), and the integral is <= {4 lambda [1.4/50^3 + 13 lambda^2/50 + 1.6 lambda^3] + 0.46 S_2^2} T^2K_0^2/(15.5 B). (2) a <= 1.4, phi >= a/6: int_0^phi (+-Phi^) sqrt(cos) <= K_0{(lambda^2/3)(0.543 + ln(a/lambda)) + (1.11 lambda^2 + 1.45 S_2) phi + 0.0684 S_2 phi^2}; times sqrt3/(2 sqrt(cos 1.4)) this is less than 0.405 B phi^2 <= B sin^2(phi) (0.02 against 0.057 at a = 50 lambda, and the quotient decreases in a/lambda). For Psi = pi - lambda use |Phi^| <= K_0 S_1 and T <= tan(lambda/3). (3) a >= 1.4: |Phi^| <= K_0 S_1, contribution <= 0.482 lambda^2 T^2K_0^2/(16 B).
**So (I) is confirmed for all 0 < Psi < pi and all admissible T by own programs, independently of Section 6 and of `cert5iv.cpp`. Proposition 24 holds, with the constant 0.834 instead of 0.89.** With half the step sizes the first program gives 0.764 for 0.5 <= dist <= 0.9; it also confirms 0.629 for 0.00003 <= dist <= 0.002 (check of `own_wall.cpp`). 1400 random points in random boxes: the bounds of +-Phi^ hold, smallest gap 5*10^-9, median 10^-3 (`smpcheck.py`). The sums S_1, S_2, S_3 were compared with their true values (3.4, ln(1/lambda)+0.7, 0.94).

**Step G. Section 6** (every line derived again; the numbers recomputed; Lemma 27 tested at 4*10^5 random points).
- Lemma 27 (i)-(iv): correct (2S_0 g(S/S_0) - 2S_0^2 S; |G_{X'}| <= lambda; Sigma(0.021) = 0.00262; Sigma/lambda and Sigma^2/lambda increase term by term).
- Part a <= 20 lambda: bounds of h, beta, b, omega: correct, one rounding: with |h| <= 0.15 psi one gets beta+2hT-b >= 0.13566, not 0.1357 (issue 5, cosmetic; |h| <= 0.1433 psi gives 0.1358). Bound of Phi^ for sigma = -sin(phi), case 2 with alpha+kappa, sigma = +sin(phi) (needed 1.02 lambda^2 and 0.70 Sigma instead of 3 lambda^2, 1.5 Sigma): correct.
- "The other sigma give nothing": a^2/6 + (0.85 lambda^2 + 0.80 Sigma) phi^2: correct; 0.1227 phi^2 < 0.1302 phi^2 for phi <= 0.35 is the tightest comparison (margin 6 %), correct; phi >= 0.35: 0.01243 < 0.01596; |sigma| >= 1: correct.
- Part a >= 20 lambda: (a) first term <= lambda^2(0.179+0.334 ln(a/lambda)), <= 0.0032 a^2; total 0.654 B_1 sin^2(phi): correct. (b) U, the integral 0.0016+0.0001+9.4 Sigma^2/lambda = 0.0048: correct. a >= 1.3: 0.0005 (case 1), 0.0080 (case 2): correct. Total <= 0.0134 <= 0.014.
- Right side: correct. The wall modes of `cert5iv.cpp` read line by line: they do what the text says; sum of the contributions (small alpha, sigma >= 0, outer part 0.02) correct.
- My own wall program does not use any of these estimates.

**Step H. Theorem 20** (own derivation). max_g <gx,z> = max_w <wx,z>: for regular z in t a maximum point gx is orthogonal to T_z(Gz), so gx lies in t, and Gx meets t in Wx; density. A singular orbit has codimension >= 2 for connected G (the multiplicities are >= 1, Dadok), so {(x,y): x singular} has dimension <= d-2 and is a null set of the boundary. f = max_g <gx,z> is even, f >= f(0) = 0, f(z) = 1. For x in the interior of t+: N_E is normal to Gx, so N_E in t, and N_E in the closed chamber by the reflections; grad f(x) = z. So the bracket of (1.3) vanishes a.e. Regularization: rotational derivatives commute with the Poisson integral, so the gradients of f_rho are bounded by Lip(f) and converge on the regular set; all multipliers c^_k, k even, are different from 0 (also for dim E = 2). K_y = -K_y, so M_K = A_K on S(E), and (c_2-c_1) c^_0^{-1} int f = 0. **Correct.** No smoothness of K, only finitely many facts on polar actions (section, finite reflection group W, multiplicities >= 1) are used; the classification of Dadok is not used.

**Step I. Theorem 21.** I derived [C3, (2.2), (3.1), (4.1), Theorem 12] again: f_* = (7 xi + 3 eta^2/xi)/24, second derivative 9 f_* - (8/3) xi, a_tt = -C int z^2, a_{t eps} = -2C int z^2 eta, int z^2(z'/2+4 eta) = 4 int z^2 eta: correct. Integration over y: a_L is C^2 for |eps| < pi/6 with second derivatives bounded for L in a fixed ball (the second derivatives of (.)_+^2 are bounded and continuous off a line, integrated over a plane domain), so a = int a_{K_y} dy is C^2; the second difference quotients of P_{K_y} are bounded by Lemma 14 times the area. a(eps,t) = a(-eps,-t), because -u_{-eps} is in the orbit of u_eps; so a_eps(0,0) = 0. Cauchy-Schwarz in y: |a_{t eps}| <= int 2(|a_tt| g_y)^{1/2} <= 2(|a_tt| g)^{1/2}. 0 = 9g - a_{t eps}^2/|a_tt| >= 5g. **Correct** (small slices K_y are harmless, all quantities are integrated and bounded).

**Step J. Corollary 28.** (a) d != 5: [C5, Corollary 27]. d = 5: g in {1,2,3,4,6} with g=4: 2(m_1+m_2) = 3, g=6: 6m = 3 impossible in S^4; g=3: Cartan, m=1, same orbits as SO(3), so K is SO(3)-invariant: Theorem 19 with F = 0. (b) Gamma_0 has orbits of the same dimension. Transitive, axis (dim of the rotated subspace dim E - 1 >= 2), product of spheres S^p x S^q with p+q = dim E - 2 >= 1, one of them >= 1: K is invariant under the orthogonal group of a subspace of dimension >= 2, so it has a mirror hyperplane orthogonal to some u in S(E). g = 4, 6: F is even and its level sets, also the focal sets, are connected, so they are the orbits and -x is in Gamma_0 x: Theorem 20 (cohomogeneity two is polar). g = 3: dimensions 5, 8, 14, 26. **Correct.**

## 6. What was not checked

- [C5, Corollary 27] (dimensions 14 and 26, exact computer algebra) was used as a verified result; I read only its statement and the reduction. The proof of [C1, Lemma 2] was read and its formulas were tested for i <= 40; I did not write a second proof for all i.
- The literature (Dadok, Palais-Terng, Münzner, Cartan, Antonov-Kholshevnikov, "equal constants imply a ball") was used from memory and from the sheet; the originals were not opened.
- My programs were not read by a second person; the correctness of the library functions sin, cos, tan, sqrt (error of a few units in the last place) is assumed, as in the author's program.
- The floating-point programs of Section 8 of the text (not used in the proof) were not run; I made own tests instead (`identities.py`, `identities2.py`, `direct.py`, `kernelcheck.py`, `smpcheck.py`).

## 7. The question of the source; novelty

**Does this answer the question?** No. The source (Bonnesen; Nazarov, Ryabogin, Zvavitch 2013, Section 1; Alfonseca, Nazarov, Ryabogin, Yaskin 2023, Problem 1) asks whether a convex body in R^3 (or in R^d, d >= 3) that is not a ball can have constant M_K and constant P_K. The theorems exclude counterexamples with a large connected symmetry group on a subspace. For d = 3 they give nothing beyond bodies of revolution, which were excluded before. New in content: d = 5 for all SO(3)-invariant bodies (the case left open on the sheet), and for d >= 6 infinite-dimensional classes with a partial symmetry. So the status PARTIAL is correct, and the sentence "no counterexample in any dimension whose symmetry group has an orbit of codimension at most one in the sphere" is now justified. Open: the question itself, for d = 3 and for bodies without such a symmetry, also near the ball in the smooth category; dim E = 14, 26 with E different from R^d.

**Novelty and credit.** Three searches on 30 December 2026 (constant maximal sections and projections with symmetry groups, polar or isoparametric actions; new papers on Bonnesen's question; SO(3)-invariant bodies of traceless symmetric matrices) gave no paper with these statements; the recent paper arXiv:2612.37613 (Ryabogin, Tatarko, Yaskin, Zvavitch, 22 December 2026) treats another question (surface areas of central sections of origin-symmetric bodies). NEW AS FAR AS I CAN TELL. The credit to Cartan, Münzner, Dadok, Palais-Terng (geometry of the orbits), Harish-Chandra (via [C3]), and Bonnesen / Nazarov (equal constants) is given in the text or on the sheet; nothing is missing.
