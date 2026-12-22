Curated by Paata Ivanisvili

# Second check (checker A): X. Lai, *Radial Fourier multipliers in the plane* (N157, N160, N219, N159(b); all for d = 2)

Date of the check: Monday, December 21, 2026 (Pacific time). Sections 1-9 and 11 were written before any other check of this paper was opened; Section 10 is the comparison. Formulas are in plain text: `e(t) = exp(2 pi i t)`, `<~` means "up to a constant", `m^` is the Fourier transform, `q = p'`.

## 1. Verdict

**Main theorem (Theorem C) and Theorems A and B: the proof is complete. I found no gap.** I re-derived every statement of Sections 2-15. The corrections are cosmetic (Section 7). The proof uses two external theorems, both refereed (Guth-Wang-Zhang 2020, Bourgain-Demeter 2015). **No unrefereed result is used.**

| Problem | What follows for d = 2 | Verdict |
|---|---|---|
| N157, radial L^p multipliers | full characterization for all 1 < p < 4/3 = 2d/(d+1), fixed annulus and general bounded radial m; false at p = 4/3 | **PARTIALLY SOLVED: d = 2 completely solved**; nothing for d >= 3 |
| N160, Hypothesis Sph(p,d) | Sph(p,2) holds for 1 <= p < 4/3, inequality (13.1), and fails for p >= 4/3 | **PARTIALLY SOLVED: d = 2 completely solved** (if and only if 1 <= p < 4/3) |
| N219, endpoint local smoothing | the endpoint inequality for all p > 4. The paper states only its one-frequency form; the full form follows by Section 10 of Heo-Nazarov-Seeger (Acta), written out for d = 2 in Section 6.5 below | **PARTIALLY SOLVED: d = 2 completely solved** |
| N159(b), weak-type endpoint for cone multipliers | (b) for all 1 < p < 4/3, by Corollary 1.3 of Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011), which is proved for all d >= 2 under Sph(p_1,d) | **PARTIALLY SOLVED: (b) solved for d = 2**; with the known part (a) the case d = 2 is closed |

Condition of all four entries: the source is an unrefereed preprint, two days old at the time of this check. By the rules of the project the sheets should be changed only if the parallel check agrees.

## 2. Source, provenance, reception

* X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint server, identifier hexagon:2612.04146, <https://hexagonmath.org/2612.04146v2>. Versions 1 and 2 are both of 19 December 2026 (manuscript dated 17 December 2026), 48 pages, no DOI. **Not refereed.** The TeX files of the two versions are identical (`planar-radial.tex`); the PDF files differ only in the identifier line; the license changed. I read the TeX file completely and compiled it for the numbering used here.
* Automated assistance is disclosed by the author, who takes responsibility for the arguments. The record of the server adds: a mix of human-written and automatically generated text; some parts, but not all, have been checked and understood by a human. For this reason I took nothing on trust.
* Reception (searched December 21, 2026: the server, arXiv, general web): no withdrawal, objection, comment or later citation found.
* A companion preprint of the same author, *Radial Fourier multipliers on a fixed annulus* (hexagon:2612.04130; d >= 3, fixed annulus only), cites unrefereed work on Sogge's conjecture. It is not used in the planar paper, and I did not check it.
* An unrefereed October 2026 preprint on Sogge's conjecture contains the critical estimate at `p = 2d/(d-1)` with a logarithmic loss. **The planar paper does not use it.** Its only critical input is (2.1) and (2.8), with an epsilon loss, from Guth-Wang-Zhang. The October preprint does not claim the endpoint inequality of N219.

## 3. Match with the sheets

### 3.1 N157

*Verbatim.*

> **Theorem A.** Suppose that 0 < a < b < ∞, 1 < p < 4/3 and K ∈ L_p(R²) is radial with supp K̂ ⊂ {ξ : a ≤ |ξ| ≤ b}. Then (1.1) `||K*f||_{L_p(R^2)} <= C_{p,a,b} ||K||_{L_p(R^2)} ||f||_{L_p(R^2)}`. Here f is any function in L_p(R²). The estimate fails at p = 4/3, even for radial Schwartz kernels with this Fourier support.
>
> **Theorem B.** Let 1 < p < 4/3 and let m be a bounded measurable radial function on R². Then (1.2) `||T_m||_{L_p(R^2) -> L_p(R^2)} ≍_{p,eta} B_p(m)`. [Before the theorem: `B_p(m) = sup_{k in Z} ||F^{-1}[eta m(2^k .)]||_{L_p(R^2)}`.] The same equivalence holds with the supremum taken over all positive dilations. More generally, for any fixed nonzero Schwartz function g on R², (1.3) `||T_m||_{L_p -> L_p} ≍_{p,g} sup_{t>0} t^{2/p} ||T_m[g(t .)]||_p`.
>
> **Theorem C.** Let 1 < p < 4/3. If P ⊂ R² × [1,∞) is a finite 1-separated set, then for all complex numbers c_P we have (1.6) `|| sum_{P} c_P F_P ||_p^p <= C_{p,chi} sum_{P} r |c_P|^p`. The same estimate holds with F_P replaced by `(chi^v * sigma_r)(. - y)`. [Here P = (y,r) and, for χ smooth with compact support in (0,∞), (1.5) `F_P^(rho w) = (r/rho)^{1/2} chi(rho) e(-rho pi_w P)`.]

*Question of the sheet:* "Does the same characterization hold for every d ≥ 2 and every 1 < p < 2d/(d+1)? In particular, for radial m supported in {1/2 < |ξ| < 2}, is T_m bounded on L^p(R^d) iff m̂ ∈ L^p(R^d), for all d ≥ 2 and 1 < p < 2d/(d+1)?"

| Item | Sheet | Paper | Agreement |
|---|---|---|---|
| dimension | all d >= 2 | d = 2 | part of the question |
| range | 1 < p < 2d/(d+1) | 1 < p < 4/3 | full range for d = 2 |
| class of m | bounded radial | bounded measurable radial | same |
| test function | one fixed Schwartz function, not identically 0 | one fixed nonzero Schwartz function | same |
| quantity | `sup_t t^{d/p}` times the L^p norm of `T_m[eta(t .)]` | the same with d = 2 | same |
| constants | depend on p, d, eta | depend on p, g | same |
| compact support | bounded iff the kernel is in L^p | Theorem A and the trivial converse | same |

(1.3) is Theorem 1.1 of Heo-Nazarov-Seeger (Acta) with d = 2 and the full range. (1.1) and (1.3) are Conjectures III and IV of Seeger's lecture notes for d = 2. The assumption that m is bounded costs nothing: for p < 4/3 a finite right side forces a radial m to be bounded, by the decay of the Fourier transform of circles and Hölder.

*Second route.* Corollary 1.4 of the J. Geom. Anal. paper (refereed; d >= 2, bounded radial m, any nonzero Schwartz function, 1 < p < p_1) derives the same characterization from Sph(p_1,d). So for N157, d = 2, only (13.1) is needed from the new paper. Sections 13.2-14 give an independent proof.

*Open:* d = 3, 1 < p < 3/2; d = 4, 36/29 <= p < 8/5 for compact support and 6/5 <= p < 8/5 in general; d >= 5, (2d-2)/(d+1) <= p < 2d/(d+1).

### 3.2 N160

*Verbatim.*

> Suppose first that ψ is any Schwartz function on R² with ∂^α ψ̂(0) = 0 for |α| < 4. We claim that for 1 < p < 4/3, (13.1) `||T h||_p <~_p ||h||_{L_p(dy r dr)}`, `T h = int_0^inf psi*sigma_r*h(.,r) dr`. [...] The vanishing condition just used also covers the cutoffs in Hypothesis Sph(p,2) of [8].

The sheet has `psi = psi_o * psi_o` with psi_o radial, smooth, supported in `|x| <= 1/200`, and with a Fourier transform vanishing to order 200 at 0. This psi is Schwartz and satisfies the condition. Taking h supported in r >= 1 gives exactly the inequality of Sph(p,2): same measure dy r dr, arbitrary h in L^p. The case p = 1 is the triangle inequality. For p >= 4/3 the hypothesis fails (Section 6.6). So for d = 2 the set asked for in the sheet is exactly 1 <= p < 4/3, as conjectured.

*Correction for the sheet (refereed input only).* The bullet "Weakened version" gives p in [1,6/5] for d = 2. By (2.8), that is by Guth-Wang-Zhang, the version with weight `r^{1+eps}` holds for all 1 <= p <= 4/3: each dyadic interval of radii loses `L^eps`, and the extra weight sums the intervals.

*Open:* d = 3, 1 < p < 3/2; d >= 4, 2(d-1)/(d+1) <= p < 2d/(d+1).

### 3.3 N219

For d = 2 the sheet asks for `( int_1^2 ||e^{it sqrt(-Delta)} f||_p^p dt )^{1/p} <= C ||f||_{L^p_s}` with `s = 1/2 - 2/p`, for every p > 4 and every f.

*Verbatim* (display after Theorem C):

> For instance, integrating the dual inequality over translates of the unit lattice gives, for q > 4, `int_1^inf int_{R^2} |e(r|D|) P_chi f(y)|^q dy r^{1-q/2} dr <~_{q,chi} ||f||_q^q`.

In the normalization of the paper `e(r|D|) = e^{ir sqrt(-Delta)}`. By scaling this is the endpoint inequality for one dyadic frequency 2^k, uniformly in k: the power is `2^{k(q/2-1)} 2^{-k} = 2^{kq(1/2-2/q)}`. **The sum over all frequencies is not carried out in the paper.** Problem 10 of the 2017 collection says that the spherical inequality is "known to imply" the endpoint smoothing. The proof in Section 10 of the Acta paper is written for d >= 4, but d >= 4 enters only through Lemma 6.2 there. For d = 2 that lemma is the first half of the proof of Lemma 13.1 of the new paper. I checked the whole chain for d = 2 (Section 6.5).

*Open:* d = 3, p > 3; d >= 4, 2d/(d-1) < p <= 2(d-1)/(d-3).

### 3.4 N159(b)

*Verbatim* (J. Geom. Anal. 21 (2011), Corollary 1.3):

> Let d ≥ 2 and p₁ > 1, and suppose that Hypothesis Sph(p₁,d) holds. Let ρ_λ be as in (1.5). If λ = d(1/p−1/2)−1/2 and 1 < p < p₁ then `||F^{-1}[rho_lambda f^]||_{L^{p,inf}(R^{d+1})} <= C_p ||f||_{L^p(R^{d+1})}` for all f ∈ L^p(R^{d+1}).

With d = 2 and p_1 arbitrarily close to 4/3 this is statement (b) of the sheet for d = 2, all 1 < p < 4/3, `lambda = 2/p - 3/2`, on R^3: same multiplier, same normalization. The corollary is refereed. I re-derived its proof for d = 2 (Section 6.7), because until now it could be applied only for d >= 4.

*Open in (b):* d = 3; d >= 4 with 2(d-1)/(d+1) <= p < 2d/(d+1).

## 4. Dependencies

| Used result | Where | Refereed | Hypotheses compared |
|---|---|---|---|
| Guth-Wang-Zhang, Ann. of Math. 192 (2020), Theorem 1.2 (local smoothing on [1,2], p >= 4, more than 1/2 - 2/p derivatives) | (2.1), (2.8), at p = 4 with eps derivatives | yes | yes |
| Guth-Wang-Zhang, Theorem 1.1 (square function), with footnote 1: any pieces with the right Fourier supports and sum f | (2.3), Lemma 4.2 | yes | yes; the footnote is needed, because the pieces in Lemma 4.2 are wave packets multiplied by cutoffs |
| Bourgain-Demeter, Ann. of Math. 182 (2015), Theorem 1.2 with n = 3, exponent 2n/(n-2) = 6 | (2.4), Lemma 6.1 | yes | yes |
| Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011), Cor. 1.3, 1.4 | N159(b); second route to N157 | yes | yes, d >= 2 |
| Heo-Nazarov-Seeger, Acta Math. 206 (2011), Section 10 | N219 | yes | re-derived for d = 2 |

Quoted for motivation or comparison only; the text gives its own proofs: Gan-Guo-Guth-Harris-Maldague-Wang (Amer. J. Math. 2026) for Lemma 6.2; Maldague-Ortiz (arXiv:2504.14118, unrefereed) for the idea of counting tangencies; Garrigós-Seeger; Seeger 1996; Cladek.

## 5. Table of the proof

Notation of the paper: `P = (y,r)`, `pi_w P = r + y.w`, `p_0 = 4/3`, `M = sum_L L #S_L`. Numbers are those of the PDF.

| Item | Verdict | What I checked |
|---|---|---|
| Theorem A | VALID | Apply (12.2) to `h(y,r) = f(y) h_0(r)`; limits by Young. Failure at 4/3: `r^{-3/2} e(-rho_0 r)` on [1,N] has norm `(log N)^{3/4}`, but the multiplier on the circle of radius rho_0 is `rho_0^{-1/2} c_+ log N + O(1)`. |
| Theorem B, (1.3), (1.4) | VALID | See the rows for Sections 13 and 14. |
| Theorem C | VALID | See the rows for Sections 3-12. Dual display: `r^{1-q} r^{q/2} = r^{1-q/2}`, correct. |
| (2.1) | VALID | Dilation by R: `R^{eps-1/2}` from the data and `R^{3/4}` from the variables give `R^{1/4+eps}`. |
| (2.2)-(2.4) | VALID | Overlapping sectors reduce to the published form by enlarging them and splitting into boundedly many classes; cutoff in rho by Minkowski. |
| (2.5) | VALID | `u = 2 sin(alpha/2)` makes the phase exactly Gaussian; constants `c_+ = e(-1/8)`, `c_- = e(1/8)`. Numerically error times `s^{3/2}` is 0.1274, 0.1253, 0.1248, 0.1247 for s = 10, 40, 160, 640. |
| (2.6) | VALID | Rapid decay away from the circle; L^1 norm about r. |
| (2.7) | VALID WITH FIXES | The amplitude depends on rho; the product rule for four derivatives costs at most `(D+Z)^{14}`. Sign slip in the negative term (F1). Numerically error times L stays between 0.916 and 0.926 for L = 50-400. |
| (2.8) | VALID | Dual form with samples `r^{1/2} u(y,r)`; reproducing kernel; (2.1): `L^{1/2} L^{1/4+eps} = L^{3/4+eps}`. |
| Prop. 3.1 implies (1.6) | VALID | Vitali balls give support area `U^{-1+del} M_j`. With `lam_n = 2^n U^{3/4}`: `b_n = 2^{-n}` for n < 0 and `2^{-n(4/3-del)}` for n >= 0. The series `2^n b_n^{1/p}` and `U^{3/4-(1-del)/p}` converge for 1 < p < 4/3 if `del < min(4/3-p, 1-3p/4)`. |
| Lemma 4.1 | VALID | Radii `(100Z)^{40}`: circles become curves `t = pi_w P` with error `L^{-1} Z^{20}`; loss exponent eps/40; packing gives `Z^{3/4}` for the l^1 norm. |
| (4.2), (4.3) | VALID | Exact identity; numerical defect 1e-14. |
| Lemma 4.2 | VALID | At step i the cutoffs shift the frequency by O(1/D_i) in the transverse direction and by O(1/D_i^2) in "longitudinal minus time"; this uses that all arcs meet and that Z >= D_j^2. So each step lies in a sector (2.2) with h = 1/D_i, and the bounded cutoff is removed inside the square function. The extension to vectors by random signs is correct. |
| Prop. 5.1, masses (5.6)-(5.8) | VALID | On an arc 1/D a cube of side Z moves by `Z/D <= 1/V <= m`; w-derivatives of the earlier factors cost at most Z/D. Total mass `V^eps m N`. |
| Prop. 5.1, L^1 part (5.9), (5.3) | VALID | Heavy cubes: at most mass/(AW), strips of measure W/D, total `V^eps (m/A) N`. Hölder and Lemma 4.2 give `(m/A)^{1/4} = (m^2/E)^{1/4}`. The losses do not accumulate. |
| Prop. 5.1, identity (5.10) | VALID | The convolution with phi kills the difference, because the cutoff moves frequencies by at most c_0. Numerical defect 1e-14. |
| Prop. 5.1, L^2 part (5.11), (5.4) | VALID | On cubes of side D^2 the coefficient of the quadratic phase is at most sqrt 2; six integrations by parts; light cubes have mass at most AW; total `A W m N = E W N`. |
| Lemma 6.1 | VALID | (i) `h^{-5/2} (Rh)^4 (sigma h)^{-1} = R^4 h^{1/2} / sigma`. (ii) `h = 1/(sigma sqrt R)` gives `R^{1+eps} sigma^{-3}`. Both are sharp for K = 1 (all tubes or planks through one point). |
| (6.4), (6.5) | VALID | Direct computation. |
| Lemma 6.2 | VALID | Maximal scale 1/R; at most `R^b/F` tubes per direction and `B^b` over a disk of radius B; measure at most `R^{-eps^2/8} + R^{-eps/24}` with `R >= c del^{-eps/4}`. Independent of D, because D/F is bounded. |
| Prop. 7.1, selections | VALID | At most `(C log 2H)^{2 #R}` classes (R the set of 5002 scales); every selection counted; `100 a < 0.9 d^4/64`. |
| Prop. 7.1, bootstrap (7.5) | VALID | A rich plank contains at least `H^{-5a} min(sqrt R, sqrt(H/R))` cubes of the other set. High part `H^{9a-s/5}` for s <= 1/2 and `H^{9a-0.06}` for s = 0.55; low part by (7.7). All exponents recomputed in exact arithmetic for all 5001 positive scales. |
| Prop. 7.1, conclusion | VALID | `D(0.55) <= H^{0.0864}` contradicts `D(0.55) >= H^{0.1-a}`. The argument would work up to `N = H^{1.0136}`, so `N <= H^{1+a}` has room. |
| Lemma 8.1 | VALID | Dyadic frequency pieces and `C D h_l` colours: each piece gives exactly `h N (Dh)^{1/3}`. |
| Prop. 8.2 | VALID | Two entries with directions 1/A apart fix the projection at a third direction within m^2. Exponents 0.40 and 0.45 against 0.49 - 0.01. |
| Lemma 9.1 | VALID | An arc `r^{-1/2}` has a kernel of L^1 norm sqrt r; an arc 1/A contains `sqrt r / A` of them. |
| (9.3)-(9.6) | VALID | Jacobian, isometry, adjoint and exact phase identity re-derived; numerical defects 1e-12 (phase) and 2e-4 (isometry, quadrature error). |
| Lemma 9.2 | VALID | The operators M_theta commute with derivatives. (9.11): `K^{-1} H^{lambda/2 + j_0 tau}` with `lambda/2 + j_0 tau < kappa/2`. Numerically the error of `h' = m_P h` decreases faster than 1/K. |
| (9.17) | VALID | A maximal matching has at least `(n-n_*)/2` edges; bounded degree; (7.1) holds because `2 kappa` and `4 gamma` are smaller than eta_0. |
| (9.18) | VALID | On each square one child survives, so the main part is at most the sum of the squared norms with constant 1; tails `H^{-40}`. |
| (9.19) | VALID | Cost r/A per lost direction. |
| Prop. 10.1, ladder, grid, (10.6) | VALID | `tau < gamma/100` gives H <= L below the top, so a parent has at most C U H points; at the top the factor is `U T^tau log T`. |
| Prop. 10.1, (10.7) | VALID | Products of the factors m_i cost at most l derivatives; the A_i grow geometrically; `sum H_i^{-kappa/2}` converges. Constants independent of T. |
| Prop. 10.1, (10.2) | VALID | Costs `H^{-kappa/2} + H^{-c_*}` below the top, `T^{-c_*+3tau/2}` and `T^{-1/100+tau}` at the top; a later circle is in at most C R/T lists. |
| Prop. 10.1, (10.11)-(10.15) | VALID | (10.13): 242 radial or 484 angular integrations by parts. (10.14): either Delta > T^{1/20}, or the arc `abs(alpha) <= 2T` was deleted and the rest is `T^{-15}`. Row sums `R T^{-2}`. |
| Section 11 (Prop. 3.1) | VALID | The order of choices (del, k, B, B_0, small losses) is consistent. Chebyshev: `lam^{-1} E^{-1/2} = lam^{-2} E = lam^{-4/3}`. |
| Section 12, Cor. 12.1, 12.2 | VALID | Fourier series in rho for symbols depending on r; complex conjugates for the positive sign; four parity classes for measures. |
| (13.1) | VALID | Constant `lambda^{-2+2/p}` re-derived; gain `min(lambda^4, lambda^{-4})` from the symbol. |
| Lemma 13.1 | VALID | L^1 bound `L^{-1/2}` from an annulus of area r L and the symbol bound sqrt r; interpolation; `del_p = (1/p-1/p_1) / (2(1-1/p_1))`. It holds for general h(y,r), which N219 needs. |
| (13.3), (13.4), proof of Theorem B | VALID | Whitney squares; inner part by L^2 and supports (uses p' > 4 in (13.7)); outer part by (13.2); the powers of 2^k cancel. |
| Section 14 | VALID | Finite partition argument; (14.1) by pointwise bounds in both directions with weight `(1+abs(s))^{1/p-1/2}`. |
| Theorem 15.1, Remark 15.2, Cor. 15.3 | VALID | Minkowski in L_{q/p} for q >= p; real interpolation; Schur bounds for the kernel P(r,s); (15.7) with alpha = 2/p - 3/2. For b = 0 it agrees with Seeger 1996. |
| Second route to N157 (Cor. 1.4) | VALID | Hypotheses compared (Section 3.1). |
| Transfer to N219 | VALID (written out here) | Section 6.5. |
| Transfer to N159(b) | VALID | Section 6.7. |

## 6. Re-derivation of the critical steps

### 6.1 Structure
Fix the height of the coefficients and sort the parameters by their density U, as in Heo-Nazarov-Seeger. Below the level `lam = U^{3/4}` the support bound `U^{-1+del} M` suffices. Above it one needs that the set where `|G| > lam` has measure at most `C V^del M lam^{-4/3}`, with `V = max(U,lam)`. The loss is a power of V and not of the radius. This is the whole gain over Guth-Wang-Zhang. It is obtained in two steps: a splitting on cubes whose side is a power of V (6.2), and a passage to the full sum without loss (6.3, 6.4).

### 6.2 Local splitting (Prop. 5.1)
On one cube the function `sum a_P phi(t - pi_w P)` could be split at height lam trivially. The point is that the splitting is made by factors b(P,w), smooth in w at scale 1/D and band-limited in P. Such a splitting survives the change from the flat model to circles, and Lemma 4.2 keeps the L^{4/3} bound for the retained part. The retained L^1 mass improves by `m -> (m^2/E)^{1/4}`, with fixed point `E^{-1/2}`.

### 6.3 Matching estimate (Prop. 7.1)
Claim: at most `H^{1+a}` points in a ball of radius H cannot have, for most pairs (P,theta), a partner at distance about H in the plank of direction theta. This improves the trivial count by a power.

*Plausibility, independent of the proof.* A generic set needs about `H^{3/2}` points for full matching (one point per plank of volume `H^{3/2}`). The best examples known (integer lattice, N^{4/3} tangencies) match only the fraction `H^{-1/6}` when N = H. So the claim is far from the threshold.

*Proof.* At scale `R = H^s` with s < 1, a rich plank contains a power of H of cubes. Hence the high frequencies in Lemma 6.1(ii) are negligible, and richness can only come from concentration at coarser scales. This is (7.5): `D(s) <= H^{4d} D_{<=0.9s} max(1, H^{s-1/2})`. Iteration gives `D_{<=1/2} <= H^{0.036}`. One more step at s = 0.55 contradicts the trivial lower bound `H^{2s}/N`. Stopping at s = 1/2 would give nothing, as the author says.

### 6.4 Passage to the full sum (Prop. 10.1)
In the coordinates `( pi_theta(P-P_*), (y-y_*).theta^perp / A )` all children of a cube are seen in the same plane, for each direction theta. On each small square only the most frequent child is kept. By 6.3 this costs `H^{-c} M` in L^1, and then the squared L^2 norms of the children add with the constant `1 + H^{-2}`. Hence there is no loss over arbitrarily many scales. For radii `R >= T^8` the large circles are lines in a square of side T. The arcs of small circles that touch them are deleted at the cost `T^{-1/100+tau} M` (Prop. 8.2). After that the scalar products between small and large circles are `O(sqrt t T^{-12})`.

### 6.5 N219 for d = 2: complete argument
Let 4 < q < infinity, p = q', so 1 < p < 4/3; psi as in Section 13 or as in Sph(p,2).

1. *First half of the proof of Lemma 13.1.* For `L = 2^l >= 1` and every h on R^2 x (L,infinity), the L^p norm of `int_L^inf psi*sigma_r*h(.,r) dr` is at most `C 2^{-l del_p} ( sum_{W in D_L} |W| int_L^inf sup_W |h(.,r)|^p r dr )^{1/p}`. This is Lemma 6.2 of the Acta paper for d = 2.
2. *Scaling.* Let `psi_k = 2^{2k} psi(2^k .)`. Then `int_1^2 psi_k*sigma_t*g(.,t) dt` at the point `2^{-k}X` equals `int_{2^k}^{2^{k+1}} psi*sigma_r*G(.,r) dr` at X, with `G(y,r) = 2^{-2k} g(2^{-k}y, 2^{-k}r)`. By step 1, for 0 <= l <= k, its L^p norm is at most `C 2^{-2k/q} 2^{-l del_p} ( sum_W |W| int_1^2 sup_W |g(.,t)|^p dt )^{1/p}`, the sum over dyadic squares W of side `2^{l-k}`. The powers are `2^{-2k/p} 2^{4k/p-2k} = 2^{-2k/q}`. The same holds with `sigma_{rho t}`, 1/2 <= rho <= 2 (dilate by at most 2).
3. *Circular means* (Lemma 10.2 of the Acta paper, stated for d >= 2). The kernel of the half-wave at time 1 and frequency 2^k is `2^{k/2} int_{1/2}^2 w_k(rho) sigma_rho d rho + E_k`, with `||w_k||_1 <= C` and `||E_k||_1 <= C_N 2^{-kN}`. For d = 2 the weight `(1-tau^2)^{-1/2}` has exponent -1/2 > -1, which is all the proof needs. Numerically `||w_k||_1` = 17.7, 19.6, 20.6, 21.1, 21.9, 22.5, 22.8, 22.9, 22.9, 22.9 for k = 1,...,10.
4. *Duality.* Put `mu_{k,t} = int w_k(rho) sigma_{rho t} d rho`. It suffices to show, for g_k(.,t) with spectrum in `2^{k-1} < |xi| < 2^{k+1}`: `( sum_k 2^{2kp/q} || int_1^2 mu_{k,t}*psi_k*g_k dt ||_p^p )^{1/p} <= C ( int_1^2 || sup_k |g_k(.,t)| ||_p^p dt )^{1/p}`.
5. *Decomposition for fixed t.* Let `N(x,t) = sup_k sup_{|y| <= 20 2^{-k}} |g_k(x+y,t)|` and `O_j(t) = {N(.,t) > 2^j}`. A dyadic square Q of side `2^{-k}` belongs to j if Q lies in O_j but not in O_{j+1}; then `|g_k| <= 2^{j+1}` on Q. Let W(Q) be the largest dyadic square of side at most 1 with Q in W(Q) and W(Q) in O_j. Its side is `2^{l-k}`, 0 <= l <= k. Apply step 2 to the part of g_k with given l. For fixed l and j each W occurs for one k only, so the result is at most `C 2^{-l del_p} ( int_1^2 sum_j 2^{jp} |O_j(t)| dt )^{1/p}`. Sum in l and use Peetre's inequality for N.

*Result:* `( int_1^2 || sum_k |P_k e^{it sqrt(-Delta)} f| ||_q^q dt )^{1/q} <= C ( sum_k 2^{kq(1/2-2/q)} ||P_k f||_q^q )^{1/q} <= C ||f||_{L^q_{1/2-2/q}}`. The last step is the inclusion of l^2 in l^q and Littlewood-Paley theory. Low frequencies have integrable kernels. This is Theorem 10.1 of the Acta paper for d = 2 and q > 4. It contains the inequality of the sheet and also gives its scale-invariant form on [-L,L].

### 6.6 Sph(p,2) fails for p >= 4/3
Apply it to `h(y,r) = g(y) kappa(r)`. Then `||psi*K*g||_p <= C ||K||_p ||g||_p` for all radial K supported in `|x| >= 1`. Take `K(x) = |x|^{-3/2} e(-rho_0 |x|)` for `1 <= |x| <= N` and 0 otherwise, with psi^ not zero on the circle of radius rho_0. There the multiplier has modulus at least c log N. But `||K||_p` is at most `C (log N)^{3/4}` for p = 4/3 and at most C for p > 4/3. Let N tend to infinity.

### 6.7 N159(b) for d = 2
I went through Sections 3-6 of the J. Geom. Anal. paper for d = 2.

* Prop. 3.1: Sph(p_1,2) for fixed t and Hölder on cubes of side 2^l in R^3 give `2^{3l(1/p_1-1/2)}`. For p = 1 an annulus of area `2^l r` and the symbol bound sqrt r give `2^l`. Interpolation gives the gain `2^{-l alpha(p)}` with `alpha(p) = (1/2)(1/p-1/p_1)/(1-1/p_1) > 0`.
* The integrals of the functions Gamma_k^ are uniformly bounded, because `(1+|s|)^{-1/2}` is in `L^{p',1}((1+|s|)ds)` exactly for p' > 4.
* The short range uses only L^2 and supports.
* Section 6: the cone multiplier reduces to a function with `|gamma^(s)| <= C (1+|s|)^{-lambda-1}`, and `(1+|s|)^{-lambda-3/2}` is in `L^{p,inf}((1+|s|)ds)` if and only if `lambda >= 2/p - 3/2`.

No step needs d >= 4. Two misprints there: the condition on p_1 in Theorem 4.1 should be `p_1 < 2d/(d+1)`, and the support of b in Section 6 should be (-1/4,1/4).

## 7. Fixes (all cosmetic)

* **F1.** After (2.7): the negative term has radial argument `-s-r+(y-y_0).nu`, not `-s-r-(y-y_0).nu`. Harmless, since `|y-y_0| <= L/10`.
* **F2.** Lemma 8.1: for h_l close to T the rescaled cube can have side less than 2; use side 2 in Lemma 4.1.
* **F3.** Prop. 5.1: the constants depend also on eps. This is how it is used.
* **F4.** Section 7: 81 steps suffice instead of 90.
* **F5.** For N219 the sum over the frequencies must be added (Section 6.5). This is not an error of the paper, which does not claim the full inequality.

## 8. Attempts to refute

### 8.1 Standard examples
Ratio = p-th power of the left side of (1.6) divided by the sum on the right side. Theorem C says that it is bounded for p < 4/3.

| Example | Ratio | Conclusion |
|---|---|---|
| one circle; concentric circles with any coefficients | about 1 | consistent |
| Knapp: P in a plank R_0 x sqrt(R_0) x 1, coherent | `R_0^{(3p-4)/2}` | critical exactly at 4/3 |
| N circles tangent at one point (light ray) | at most `C (1 + N^{p-3/2})` | consistent |
| focusing: L K circles of radius about L through a K-ball, K <= L | at most `C (1 + (K^{1/2}/L)^{2-p})` | consistent |
| all circles of a lattice, phases of a plane wave | `L^{(3p-4)/2}` | critical exactly at 4/3 |
| random signs | bounded for p <= 2 | consistent |
| L circles of density one with thin union (centres on a 4-corner Cantor set) | bounded, by orthogonality | consistent; for nonnegative annuli it is unbounded, because the projections of the Cantor set tend to measure 0 |
| necessary condition: sup of the multiplier at most C times the L^p norm of the kernel | true if and only if p' > 4 | consistent; logarithm at 4/3 |
| endpoint smoothing, focusing solution | `L^{q/2} int t^{1-q/2} dt` over t > 1 | finite if and only if q > 4 |

### 8.2 Numerical tests (one low-priority process; scripts outside the repository)

True circles, ratio as in 8.1:

| Example | p = 1.2 | 1.3 | 4/3 | 1.4 | 1.5 |
|---|---|---|---|---|---|
| Knapp plank, R_0 = 16 | 1.280 | 1.442 | 1.505 | 1.644 | 1.892 |
| Knapp plank, R_0 = 64 | 0.917 | 1.281 | 1.436 | 1.810 | 2.578 |
| lattice with plane-wave phases, L = 32 | 0.946 | 1.590 | 1.894 | 2.696 | 4.601 |
| lattice with plane-wave phases, L = 64 | 0.789 | 1.491 | 1.846 | 2.836 | 5.421 |

About constant at 4/3, decreasing below, increasing above, as predicted. For the Cantor centres the ratio at p = 1.2 is 1.67, 1.35, 1.17, 1.03 for L = 16, 64, 256, 1024. With nonnegative annuli at p = 1.5 it is 8.02, 8.63, 9.08 for L = 16, 64, 256 and increases.

Flat limit of Theorem C: norm of the map from (a_P) to `sum a_P phi(t - pi_w P)`, from l^p to L^p, with P in a lattice cube of side Z. The table shows the best p-th power found by a nonlinear power iteration from 3 to 8 starting vectors.

| p | Z = 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| 1.2 | 5.69 | 6.07 | 6.26 | 6.34 | 6.36 |
| 1.25 | 5.65 | 6.17 | 6.45 | 6.57 | 6.63 |
| 1.3 | 5.72 | 6.42 | 6.85 | 7.10 | 7.26 |
| 4/3 | 5.81 | 6.69 | 7.28 | 7.67 | 7.97 |
| 1.4 | 6.16 | 7.55 | 8.70 | 9.58 | 10.33 |

This is consistent with a bounded norm below 4/3 and growth from 4/3 on. These are lower bounds and evidence only.

### 8.3 Does the proof prove too much?
* At p = 4/3 the series in U and n in Section 3 diverge, as they must.
* If frequencies near 0 were allowed, the theorem would be false (thin unions of circles). The proof respects this: each dyadic frequency piece gives the same bound (visible in Lemma 8.1), so the sum over the pieces diverges logarithmically.
* (7.5) does not use `N <= H^{1+a}`. For a lattice with `N = H^{3/2}`, where full matching occurs, (7.5) is satisfied, so there is no contradiction with that example.

## 9. Open doubts

* I know of no mathematical doubt that I could not settle. The steps that most deserve a further expert are Prop. 7.1 and Sections 9-10. The exponents there are very small (10^{-20}), but consistent.
* Guth-Wang-Zhang and Bourgain-Demeter were used as stated; I did not re-check their proofs.
* The paper is not refereed, and there is no public confirmation by other specialists yet.

## 10. Comparison with the first check

The first check is the block of batch F of the second literature sweep (`catalog/recheck/sweep2_F.md`, entries N157, N159, N160, N219). I opened it only after Sections 1-9 and 11 were written. After reading it I added three things: the second route in Section 3.1, the correction for the sheet in Section 3.2 (and in the text for N160 in Section 11), and this section. The report of the parallel checker (`second_check_N157_plane_B.md`) was not opened.

*Agreement.* Same source and versions; same match for d = 2 in all four problems; same external inputs (Guth-Wang-Zhang and Bourgain-Demeter only; the October 2026 preprint is not used); no error and no gap found in the proof; the numbers recomputed there (`H^{0.0864}` against `H^{0.1-a}`, the exponent `eps^3/64`, `A <= sqrt T` in Prop. 8.2) are the same as mine.

*Differences.*

1. *Depth.* The first check calls itself one reading and not an audit (Sections 1-13 and 15). Here every statement of Sections 2-15 was re-derived, the cited theorems were compared in their sources, the exponents were recomputed in exact arithmetic, and identities and examples were tested numerically.
2. *N219.* The first check verified the list of inputs of Section 10 of the Acta paper, not every line. Section 6.5 writes the argument out for d = 2.
3. *N160.* The first check records the positive range. Section 6.6 adds the failure for p >= 4/3, so the answer for d = 2 is "if and only if".
4. *Weakened version of N160.* The first check noticed that the sheet is out of date for d = 2 (range p < 4/3 by Guth-Wang-Zhang). I confirm this, with p = 4/3 included.
5. *Status.* The first check recommends UNCLEAR (claimed, unrefereed). I recommend PARTIALLY SOLVED with the words "d = 2 solved (unrefereed preprint, proof checked in this project)", provided the parallel check agrees. This is a difference of policy and not of mathematics.

## 11. Proposed text for the sheets

To be used only if the parallel check agrees. Status label for N157, N160, N219, N159: PARTIALLY SOLVED. The entry `Lai` is new in all four sheets; `GWZ` is missing in N157 and N160, `BD` is missing in N157. The items "What remains" replace the old ones for these parts.

**N157**

```latex
\item \emph{$d=2$ (solved).} Lai \cite{Lai} (unrefereed preprint, December 2026; proof checked in this
project) proves the characterization in the full range $1<p<\frac43$:
$\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{2/p}\|T_m[\eta(t\cdot)]\|_p$ for all bounded radial $m$ on $\R^2$,
and $\|K*f\|_p\lesssim\|K\|_p\|f\|_p$ for radial $K$ with $\widehat K$ supported in a fixed annulus. This
fails at $p=\frac43$. The proof uses the square function theorem \cite{GWZ} and cone decoupling \cite{BD}.
\item \emph{What remains.} $d=3$ (only Cladek's restricted strong type for $p<\frac{13}{12}$); $d=4$,
$\frac{36}{29}\le p<\frac85$ for compactly supported $m$ and $\frac65\le p<\frac85$ in general; $d\ge5$,
$\frac{2d-2}{d+1}\le p<\frac{2d}{d+1}$.
```

**N160**

```latex
\item \emph{$d=2$ (solved).} Lai \cite[(13.1)]{Lai} (unrefereed preprint, December 2026; proof checked in
this project) proves Sph$(p,2)$ for $1<p<\frac43$; $p=1$ is trivial, and Sph$(p,2)$ fails for
$p\ge\frac43$. So Sph$(p,2)$ holds if and only if $1\le p<\frac43$.
\item \emph{Weakened version, $d=2$.} With the weight $r^{1+\varepsilon}$ the inequality holds for
$1\le p\le\frac43$, by \cite{GWZ}.
\item \emph{What remains.} $d=3$, $1<p<\frac32$; $d\ge4$, $\frac{2(d-1)}{d+1}\le p<\frac{2d}{d+1}$.
```

**N219**

```latex
\item \emph{Endpoint, $d=2$ (solved).} For $4<p<\infty$ the estimate holds with $\sigma_p=\frac12-\frac2p$.
It follows from the spherical inequality of Lai \cite[(13.1) and Lemma~13.1]{Lai} (unrefereed preprint,
December 2026; proof checked in this project) by the argument of \cite[\S10]{HNS11}, where $d\ge4$ is used
only for that inequality.
\item \emph{What remains.} $d=3$, $p>3$; $d\ge4$, $\frac{2d}{d-1}<p\le\frac{2(d-1)}{d-3}$.
```

**N159**

```latex
\item \emph{(b) for $d=2$ (solved).} Sph$(p_1,2)$ holds for all $p_1<\frac43$ by Lai \cite[(13.1)]{Lai}
(unrefereed preprint, December 2026; proof checked in this project). Hence (b) holds for $d=2$ and
$1<p<\frac43$, by \cite[Cor.~1.3]{HNS2}. With (a), known for $d=2$ \cite{GWZ,Mo}, the case $d=2$ is complete.
\item \emph{What remains in (b).} $d=3$; $d\ge4$ with $\frac{2(d-1)}{d+1}\le p<\frac{2d}{d+1}$.
```

**Bibliography**

```latex
\bibitem{Lai} X.~Lai, \emph{Radial Fourier multipliers in the plane}, Hexagon preprint
  hexagon:2612.04146v2 (19 December 2026), 48 pp.
\bibitem{GWZ} L.~Guth, H.~Wang, R.~Zhang, \emph{A sharp square function estimate for the cone in $\R^3$},
  Ann.\ of Math.\ (2) \textbf{192} (2020), no.~2, 551--581; arXiv:1909.10693.
\bibitem{BD} J.~Bourgain, C.~Demeter, \emph{The proof of the $\ell^2$ decoupling conjecture},
  Ann.\ of Math.\ (2) \textbf{182} (2015), no.~1, 351--389; arXiv:1403.5335.
```
