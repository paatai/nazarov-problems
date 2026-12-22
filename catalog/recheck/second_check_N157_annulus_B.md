Curated by Paata Ivanisvili

# Second check, N157 (d >= 3), annulus manuscript, checker B

Monday 21 December 2026, Pacific time. Order of work: the manuscript was read completely, and the verdict on its text, the table of Section 5 and Sections 8-9 were written down (22:36 PT) before I opened the first reading (`sweep2_F.md`) or the check of N158. (While looking for the source I had seen single truncated lines of `sweep2_F.md`: server, title, date, and the remark that the case of general m should follow.) The files `second_check_N157_annulus_A.md` and `second_check_N157_plane_*.md` were not opened.

## 1. Verdict

* **The text: COMPLETE AND CORRECT AS FAR AS I CAN SEE.** What it proves is an implication, (LS) + (RS) ==> Theorem A. No gap and no counterexample found.
* **It is not self-contained, and it does not say so clearly.** The two "known estimates" are recent and unrefereed:
  * (LS) critical local smoothing for the wave equation at q = 2d/(d-1), loss a power of log R. This is (slightly more than) Sogge's conjecture in R^d, i.e. N158; it contains Bochner-Riesz, restriction and Kakeya. Status in this project: `second_check_N158.md` found the proof of the manuscript of 25 October 2026 complete.
  * (RS) the reverse square function estimate for the cone in R^{d+1} at the same q (F. Temur, arXiv:2611.07085). It is stated there under the assumption of the October manuscript, and I know of no other check of it. **I checked the endpoint case, which is all that is used (Section 6): VALID, on the basis of the N158 proof.**
* **N157, d >= 3, m supported in an annulus. My verdict as one checker: SOLVED (unrefereed)** - a chain of three unrefereed manuscripts, in which I see no gap. By the rule of two checks this cannot be recorded yet: (RS) has been checked only once in this project as far as I know (by me), and check A has to agree. Until then: CLAIMED.
* **More than is claimed (Section 8, my arguments, short, not audited):** the same proof gives N157 for all bounded radial m (d >= 3), and for d >= 4 also N160, N219 and N159(b) in the full range. For d = 3 these three stay open.
* **Independent of all 2026 estimates (Section 9, my observation, not audited):** with l^2 decoupling (Bourgain-Demeter, refereed) in place of (LS) and (RS) the argument of the manuscript still gives everything above for 1 < p < 2(d+1)/(d+3); for d = 3 this is p < 4/3 (known before: 13/12, restricted strong type).

## 2. Source and provenance

* Xudong Lai, *Radial Fourier multipliers on a fixed annulus*, 37 pp., manuscript dated 17 December 2026.
* **The number given in the task is not an arXiv number.** arXiv:2612.04130 is an unrelated paper on fluid droplets. The manuscript is on the preprint server Hexagon, hexagonmath.org/2612.04130v2. Versions v1 and v2, both of 19 December 2026, with identical TeX source (md5 of the archive 6bc3c9a5...); only the version label on the PDF differs.
* Unrefereed. Automated assistance disclosed by the author. The server record says: text "a mix of human-written and AI-generated", human understanding "some parts". The source of (LS) is automatically generated (disclosed), with a formal proof (see the N158 check).
* No withdrawal, objection or citation found.

## 3. The exact theorem, and the match with the sheet

> **Theorem A.** Let d >= 3 and 1 < p < 2d/(d+1). Then ||P_chi(H*f)||_p <= C(p,d,chi) ||H||_p ||f||_p for every radial H in L_p(R^d) and every f in L_p(R^d). Consequently, for radial multipliers supported in A, ||T_m||_{L_p -> L_p} is comparable to ||F^{-1}m||_p.

Here A = {a <= |xi| <= b}, and P_chi is the Fourier multiplier with a smooth cutoff chi supported in a compact annulus. Theorem 3.1: the same with a measure mu instead of f and the norm (sum over unit cells of |mu|(cell)^p)^{1/p}.

| Point | Question on the sheet | Manuscript |
|---|---|---|
| dimension | every d >= 2 | every d >= 3; d = 2 excluded (end of Section 9) |
| p | 1 < p < 2d/(d+1) | the same open interval. It is optimal: for 2d/(d+1) <= p <= 2 the statement is false (kernel of size r^{-(d+1)/2} with phase e^{2 pi i r} on 1 <= r <= R: norm at most C(log R)^{1/p}, multiplier of size log R) |
| multipliers | all bounded radial m; "in particular" m supported in an annulus | only m supported in an annulus |
| condition | F^{-1}m in L^p, necessary and sufficient | the same, with comparable norms; necessity is the test with one Schwartz function |
| type | strong type (p,p) | strong type (p,p) |

So the stated theorem answers the "in particular" half for d >= 3. For the other half see Section 8, (C1).

## 4. How the proof works; where the range of p is used

1. Discretization: sums of c(y,r)F_{(y,r)}, |c(y,r)| <= |g(y)h(r)|, F_{(y,r)} = smoothed sphere (3.2). For a height 2^j and a density u (at most 2uD parameters in a ball of radius D <= L) let S_L be the parameters with radius about L.
2. Level sets (9.2), p_0 = 2d/(d+1), Lambda = (2u)^{1/p_0}. For lambda < Lambda the support is small (Heo-Nazarov-Seeger covering). For lambda >= Lambda put U ~ lambda^{p_0} >= 2u, E = lambda^{2-p_0}.
3. Radii below a fixed power of U: (LS), loss a power of log U.
4. Larger radii: near a fixed parameter the spheres are translates phi(t - r - <y,omega>). Proposition 5.1 splits the sum by smooth angular masks into a part with L_1 norm <= U^delta E^{-s}N and parts with local L_2 norm^2 <= U^delta E N, s = (d-1)/2. In parabolic coordinates the masks have low frequency; so (RS) keeps the L_{p_0} bound, and the L_2 parts stay almost orthogonal for distant parameters. This replaces truncation at a height, and is the new idea.
5. Distant pairs: for d >= 4 the decay |P-P'|^{-s}, s > 1, and the density suffice. For d = 3 (s = 1) one would lose log L; Sections 6-7 gain a power from the product g(y)h(r) (incidences of shells) and an induction over groups of radius scales.
6. Summation over levels, over j (the largest j dominates at each point) and over u.

**Exact places where p < 2d/(d+1) is used.** (a) Section 9.3: the density u contributes u^{1/p_0-(1-delta)/p}, summable iff p < p_0(1-delta); the levels above Lambda need the same condition, those below need p > 1. (b) p_0 itself comes from q = 2d/(d-1) in (LS), (RS): the recursion m -> (m^2/E)^{1/q} has the fixed point E^{-1/(q-2)} = E^{-s}, and lambda^{-1}E^{-s} = lambda^{-2}E = lambda^{-p_0} only for this q. (c) d >= 3 is used in the row sum of H^{1-s} after (5.15): bounded (up to a logarithm) only for s >= 1.

**Is an open conjecture assumed?** Yes: (LS), even with a loss R^eps, is equivalent to Sogge's conjecture in R^d (interpolate with p = 2 and p = infinity). This cannot be avoided for the full range, since Theorem A implies the Bochner-Riesz conjecture in R^d. A loss R^eps in (LS) and (RS) would suffice (choose eps after the number k of steps).

## 5. Table of the proof

s = (d-1)/2, p_0 = 2d/(d+1), q = 2d/(d-1). Every computation listed was done again by me.

| Item | Verdict | What I checked |
|---|---|---|
| (LS), Section 2.1 | INPUT; see Section 6 | Same exponent and loss as Theorem 1.2 of the source and of arXiv:2611.30274v2. Rescaling to [R,2R] at frequency 1: factor R^{(d+1)/q-d/q} = R^{1/q}. |
| (RS), Section 2.2 | INPUT; see Section 6 | Same as Theorem 1, (1.2), of the source with n = d, R = D^2: width 1/D, thickness 1/D^2, log^{5/q}, arbitrary functions with these supports, fixed enlargements allowed. |
| Lemma 2.1 | VALID | Endpoint contributions; for d = 3 the amplitudes are constants. |
| Lemma 2.2 (one shell) | VALID given (LS) | Duality, Hoelder in r; s + 1/q = (d-1)/p_0. |
| Sections 3.1-3.2 | VALID | Random centers, 3^d colors, r = l + w. All coefficients with modulus at most abs(g(y)h(r)) are needed and allowed. |
| Section 3.3, (3.3)-(3.6) | VALID | Weights 2^{(i-j)/10}: the sum over j converges as 1/10 < p; disjoint balls: sum of radii <= 2#E~_L/u. |
| Lemma 4.1 | VALID given (LS) | Transplantation to radius R = (100Z)^{4d+10}: phase error Z^2/R; exponent -s+1/q+(d-1)/q = 0; log R ~ log Z. |
| (4.3), (4.4) | VALID | Also 20000 random tests, relative error 8e-16. |
| Lemma 4.2 (masks) | VALID given (LS), (RS) | The masks l >= i shift frequencies by O(1/D_i) transversally and O(1/D_i^2) normally, because the caps meet; weight: 1/Z <= 1/D_i^2. Order: (RS) at D_1, drop b_1, vector valued (RS) at D_2, and so on. Random signs for 2 <= q <= 4. |
| Prop. 5.1: masses (5.6)-(5.8) | VALID | omega-derivatives cost Z/D; the extra mass (Z/D)L_{C,n} has total <= U^{-4s}N <= mN. |
| Prop. 5.1: new mask (5.9), (5.10) | VALID | Tails O(U^{-K}), since all selected radii are >= 100U^eps. |
| Prop. 5.1: retained part (5.2), (5.11) | VALID | Preimages of 7B_j have diameter O(D^2T) <= Z_i; exceptional measure <= (m/A)N; Hoelder with (4.6): (m/A)^{1/q}N = (m^2/E)^{1/q}N. |
| (5.12) | VALID | Hessian >= identity uniformly in D. Numerically (d = 3): R times the supremum = 0.53 for R = 5,...,80; rapid decay for small curvature coefficient. |
| Prop. 5.1: removed part (5.3), (5.13)-(5.15) | VALID | Taylor expansion of high order keeps the cancellation in a_P; (5.15) is exact by the choice of phi_{i-1}; row sum at a non-dense point <= A U^eps log U for s >= 1; A m = E. |
| Lemma 6.1 | VALID | Many groups force a pair (y,r) of very large height, which pays for m_0^2 P_0. |
| Lemma 6.2 | VALID | Numerical maximization, D = 10^2,...,10^5: quotient by D^{7/2}l^{-3} bounded. |
| Lemma 6.3 | VALID | Triple counting. Tests (axis x circle, lines, patch x sphere, random; D <= 3200): margin >= 11. |
| Lemma 6.4 | VALID | min(D^{-1/20}N_*, 1/N_*) <= D^{-1/40}. Uses that completed products stay in the set counted in (3.3): here g(y)h(r) is essential. |
| (7.3)-(7.5), Prop. 7.1, Lemma 7.2 | VALID | All numerical inequalities recomputed. Induction only over groups after that of t: not circular; the sum of v^{-c_*} over v >= t^{10^4} converges, so no dependence on the number of scales. C(1+sqrt(1+A_0)) <= A_0. |
| (7.15) | VALID | Direct quadrature in R^3, six random cases, six digits, sign included. |
| (8.1), (8.2) | VALID | (8.1) tested for d = 3, 4, 5. |
| Lemma 8.1 | VALID | Bipolar coordinates, h^2 <= C(vw/D)delta; tested with angular amplitudes (size r rho/D at tangency, 1e-7 at gap 20). |
| Lemma 8.2 | VALID | D^{2J_1}uX^{-1/40} <= 1 by the choice of X; other scales: u t^{1-s} (d >= 4), (6.6) and (7.16) (d = 3). |
| Lemma 9.1, (9.2)-(9.6), Section 9.3 | VALID (9.1 given (LS)) | E <= U^{1/d}; losses lambda^{O(delta)}; no dependence on the largest radius. |
| Theorem 10.1, Lemmas 10.2, 10.3 (d >= 2) | VALID given (LS) | Not needed for Theorem A. A loss R^eps suffices, so for d = 2 it is unconditional by Guth-Wang-Zhang. |

Small remarks, no effect: the abstract and Theorem A should name the inputs; in Lemma 6.4 the density is used for l = D^{19/20} with D up to 20L (for small L cover by O(1) balls of radius L).

## 6. The two inputs

**(LS).** This is N158. I read `second_check_N158_proof.md` and tested its Lemma 2 (conservation law) independently: relative divergence 1e-8 for n = 2, 3, 4, against 0.1-0.2 with a wrong power of y. For the rest I rely on that check.

**(RS), endpoint. Verdict: VALID given the N158 proof.** Notation of the N158 proof file (n = dimension, p_c = 2n/(n-1), F = energy, a = Kh, b = 2a). Steps of arXiv:2611.07085, re-derived in that framework:

* R1. For a finite family of waves g_theta put A_diag = cutoff(Q) K_h * (sum over theta of chi_theta chi_theta^*) + eps C(H(r)). (6.1) is linear in A^0, and Prop. 5 uses only A >= 0 and (6.1): both hold. Prop. 6 holds with |g_T| replaced by S = (sum |g_theta|^2)^{1/2}: the multiplier bounds are Cauchy-Schwarz for l^2-valued functions, (7.3) needs only S^2 >= 0, the recovery multiplier of Step 6 acts on each component.
* R2. For fixed fibre and lambda, F is the maximum of J(v) = -int v mu + (1/lambda) int v int_0^1 det H(B_0+tv) dt over v = 0 on the boundary, H(B_0+v) > 0: J is concave (second variation -(1/lambda) int G(w)^* C G(w)) and u is critical. Such v are <= 0 (B_0 has rank one, n >= 2). So F is monotone in mu; and d log F(t mu)/d log t <= (n+1)/(n-1) by Prop. 5(a), so F(L mu) <= L^{(n+1)/(n-1)}F(mu) for L >= 1.
* R3. Take wavelength h/S, S = A log(1/h), caps of width h^{1/2}. At |tau| = 1 the Gaussian resolves directions at scale (h/S)^{1/2}: only O(1) caps are near, the others contribute O(h^{cA}), which is below the regularizer eps det H(r), eps = (h/S)^{50n}. Hence mu_coh <= C mu_diag and F_coh <= C F_diag at |tau| = 1.
* R4. M(s) = int_0^3 sin(pi T/3) (circular mean of F) dT satisfies M''+M'/s <= (V+pi^2/9)M. This gives M_coh(b) <= C log(1/b) M_coh(1) and, with the Wronskian of the solution w(b) = 0, w'(b) = 1/b, M_diag(1) <= C log(1/b) M_diag(2b) (numerically: constant about 1.8, stable for h = 1e-2,...,1e-5). With (7.1): the free-wave estimate on the torus, loss log^{2/p_c}.
* R5. Torus to R^n at scale L = S: the cutoffs are transported along the cap directions, relative error h^{1/2}; the trivial maximal bound over all caps costs h^{-(n-1)/(2n)} in the square, total h^{(n+1)/(2n)}; the tails are O(h^M); one good time removes the factor L.
* R6. General functions: g_theta(t) = int eta(t-s)U(t-s)g_theta(s)ds, free waves on unit output slabs, and (LS) with random signs on time intervals of length L: factor L^{1/p_c} log^{2/p_c}. Total log^{5/p_c}.

I did not check the part of that paper for p < p_c or for quadrics (not used).

## 7. Attempts to refute; numerical tests (d = 3)

* **Focusing** (K = e^{2 pi i r} on [R,2R), f = e^{-2 pi i|y|}): quotient R^{2-3/p}. Computed local exponents for R up to 128: -0.309 (p = 1.3), -0.144 (1.4), 0.000 (1.5), 0.125 (1.6), 0.235 (1.7). Exactly critical at p = 3/2.
* **Knapp:** the same exponent. **Random signs:** R^{3/2-3/p}, not critical. **One ball, one sphere:** bounded.
* **Operator norms** by a nonlinear power method on 3-dimensional grids, one shell, R = 4 -> 8: norm/||K||_p = 0.433 -> 0.436 for p = 1.35 (random radial signs 0.453 -> 0.464), 0.424 -> 0.464 for p = 1.60. Consistent, but such small radii prove nothing.
* **(9.2)** for all parameters in a ball of radius L with focusing signs: equality up to constants at lambda ~ Lambda, no contradiction elsewhere. **Prop. 5.1** for a full plank dual to a cap of width 1/W: both alternatives meet exactly at E = W^2.
* **(7.6):** plain Cauchy-Schwarz gives t^{-1/2}(log L)^{1/2}; so (7.6) is plausible with a large margin, and Section 7 only removes log L. Dupin families of tangent spheres are far from violating it.
* **Consistency:** Theorem A implies Bochner-Riesz in R^d; the inputs contain it. No contradiction with known results.

## 8. What the proof gives beyond the statement (my arguments; not claimed by the author)

Let p_* = 2d/(d+1) (or p_* = 2(d+1)/(d+3) under Section 9). HNS I, II = Heo-Nazarov-Seeger, Acta Math. 2011 and J. Geom. Anal. 2011.

**(C1) N157 for all bounded radial m, d >= 3, 1 < p < p_*.** HNS I, Sections 7-8, reduce this to their Prop. 6.1 (a gain 2^{-eps l} for kernels in |x| > 2^l, with sup norms of g over dyadic cubes W of side 2^l) and to facts valid for p < 2d/(d+1). Proof of 6.1: discretize with Y = w + Z^d and use the dominating function G(y) = sup of |g| over the cube W containing y in Section 3.3 of the manuscript. If (y,r) has height 2^j, so has every point of (Y cap W) x {r}; hence only densities u >= c2^{l(d-1)} occur, and the factor u^{1/p_*-(1-delta)/p} of Section 9.3 is the gain. (HNS use a compactly supported psi; decompose it dyadically in frequency: polynomial losses against the vanishing of its transform at 0 and its decay.)

**(C2) N160, d >= 4: Sph(p,d) for 1 <= p < p_*.** Sections 6-7 are only for d = 3. For d >= 4 the density of S_L is all that is used in Lemma 8.2, so (3.2) holds for arbitrary coefficients c(y,r) on a separated set (define heights by |c(y,r)|); then average as in HNS I, Cor. 3.2.

**(C3) N159(b), d >= 4, 1 < p < p_*:** (C2) and HNS II, Cor. 1.3. **N159(a), all d >= 2,** follows from (LS) alone: write each dyadic piece as an average of half-wave operators and apply the dual of (LS) for each fixed t.

**(C4) N219, d >= 4, q > p_*':** HNS I, Section 10, needs only their Lemma 6.2, i.e. (C2) with the gain of (C1); the same argument, with the supremum over W taken for each r.

**d = 3:** (C2), (C3)(b), (C4) do not follow; the product structure is essential in Sections 6-7.

## 9. The range that needs only refereed inputs (my observation, to be audited)

Let q_1 = 2(d+1)/(d-1), p_1 = 2(d+1)/(d+3), kappa = (d-1)/(d+1). **Claim:** for d >= 3 and 1 < p < p_1, (3.2) and Theorem A hold with (LS), (RS) replaced by the l^2 decoupling theorem for the cone (Bourgain-Demeter 2015).

(LS), (RS) enter only through Lemmas 4.2 and 9.1 (Lemma 4.1 is used only for Lemma 4.2, Lemma 2.2 only in Section 10).
* (a) One cap theta of width 1/D <= 1, ball of radius Z >= D^2: ||w_Z E_phi(g1_theta)||_{q_1} <= C Z^eps D^{-kappa}||g1_theta||_{q_1}. Decouple into caps of width Z^{-1/2}: cost Z^eps(Z^{1/2}/D)^kappa. For one such cap interpolate L_2 (factor Z^{1/2}, Plancherel in y) with L_infty (factor Z^{-s}): Z^{d/q_1-s} = Z^{-kappa/2}. The powers of Z cancel.
* (b) In Lemma 4.2 replace (RS) at step i by decoupling from D_{i-1}-caps to D_i-caps (Lorentz rescaling; the supports are those verified there), and drop b_i. Total cost D_j^{kappa+eps}, compensated by (a). So (4.6) holds with p_1, q_1 and C Z^eps.
* (c) The recursion with q_1 tends to E^{-1/(q_1-2)} = E^{-s/2}; with E = lambda^{2-p_1}: lambda^{-1}E^{-s/2} = lambda^{-2}E = lambda^{-p_1}. All scales are fixed powers of U, so Z^eps <= U^delta. The L_2 estimates (Sections 5.5, 6, 7, 8) do not involve p_0.
* (d) Lemma 9.1 with p_1 and a loss L^eps (decoupling), used only for L <= U^C. Then (9.2) and Section 9.3 with p_1.

Exponents recomputed with exact fractions for d = 3,...,11. Estimate (a) tested numerically for d = 3 (q_1 = 4) in parabolic coordinates, scales 2 to 14, four kinds of data (one packet, focusing, random, one-dimensional): from scale 2 to scale 14 the quotient grows only from 1.37-1.41 to 1.47-1.48 (random data: from 0.19 to 0.25). This is consistent with (a), no more. One step of the iteration already gives p < 4d/(3d+1) (d = 3: 6/5). I found no such statement in the literature (quick search). The claim depends on the internal part of the manuscript (Section 5 above), not on (LS) or (RS).

| d | known before | Section 9 | full range |
|---|---|---|---|
| 3 | 13/12 (Cladek, annulus, restricted strong type) | 4/3 | 3/2 |
| 4 | 36/29 (Cladek, annulus), 6/5 (HNS I, all m) | 10/7 | 8/5 |
| >= 5 | (2d-2)/(d+1) (HNS I) | 2(d+1)/(d+3) | 2d/(d+1) |

With Section 8 this covers, without any 2026 estimate as input: N157 for all radial m (d >= 3, p < p_1), and for d >= 4 N160 (p < p_1), N159(b) (p < p_1), N219 (q > 2(d+1)/(d-1)).

## 10. Weakest points

1. (LS): not refereed; everything above p_1 rests on N158.
2. (RS): one source, checked only by me.
3. In the manuscript: Prop. 5.1, removed part, and the induction of Section 7 are the places where a further reader should look first; I went through both twice.
4. Sections 8 and 9 are short arguments of mine and have not been audited.
5. The server record says that only some parts of the text were checked by a human.

## 11. Comparison with the first reading (`sweep2_F.md`)

* Agreement: source, theorem, only the "in particular" half for d >= 3, dependence on the October manuscript and on (RS). The first reader had read only the planar paper, not this proof.
* Differences: (i) the first reading says that this paper gives nothing for N160 with d >= 3, and that N219 and N159(b) are unchanged for d >= 4. This is right for the statement, but not for the proof: for d >= 4 the product structure is not used (C2). (ii) Its lead L6 (general m) agrees with (C1); my route needs no bilinear interpolation. (iii) New here: the check of (RS), and Section 9.

## 12. Proposed text for the sheet N157 (after a second check of (RS))

> *d >= 3 (2026, unrefereed, proof checked in this project).* X. Lai [La] proves that ||T_m||_{p->p} is comparable to ||F^{-1}m||_p for radial m supported in an annulus, all d >= 3 and 1 < p < 2d/(d+1). The proof iterates the density decomposition of [HNS] with smooth angular masks; for d = 3 it uses the product structure and incidences of shells. Inputs: the critical local smoothing estimate of [LS26] (problem N158) and the reverse square function estimate for the cone [Te], both unrefereed. With [HNS, Sections 7-8] the proof extends to all bounded radial m (argument of this project). If the two inputs are replaced by l^2 decoupling [BD], the argument still gives the range 1 < p < 2(d+1)/(d+3) (observation of this project, to be audited). *Not covered:* d = 2 (see the separate planar manuscript).

Bibliography entries:
[La] X. Lai, *Radial Fourier multipliers on a fixed annulus*, preprint, hexagonmath.org/2612.04130v2 (19 December 2026).
[Te] F. Temur, *The square function estimates for cones in arbitrary dimensions and elliptic quadrics*, arXiv:2611.07085 (4 November 2026).
[LS26] *Local smoothing for the Euclidean wave equation*, manuscript, 25 October 2026 (see N158).
[BD] J. Bourgain, C. Demeter, *The proof of the l^2 decoupling conjecture*, Ann. of Math. 182 (2015), 351-389.
