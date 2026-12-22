Curated by Paata Ivanisvili

# Second check, N157 (d >= 3), annulus manuscript, checker B

**Status of this file: THIRD VERSION, Monday 21 December 2026, 22:36 PT. Sections 1-9 were written before any other check of this manuscript (or the block N157 of `sweep2_F.md`) was read; Section 10 (comparison) is still to come.** One exception, for the record: while I was looking for the correct source I ran a search for the author's name in `sweep2_F.md` and saw single truncated lines of that file (server, title, date, and the remark that the general case would follow from Theorem 3.1).

## 1. Verdict

* **The text: COMPLETE AND CORRECT AS FAR AS I CAN SEE, but only as a conditional theorem: (LS) + (RS) ==> Theorem A.** I found no gap and no counterexample inside the manuscript.
* **The two inputs are not established results.** (LS) is the local smoothing conjecture for the wave equation at the critical exponent q = 2d/(d-1) with a logarithmic loss (it contains Sogge's conjecture, problem N158, hence Bochner-Riesz, restriction and Kakeya in R^d). (RS) is the reverse square function estimate for the cone in R^{d+1} at the same exponent. Both are quoted from unrefereed preprints of October/November 2026; the source of (RS) is itself stated under the assumption of the first preprint. The manuscript calls them "known estimates".
* **N157, d >= 3: CLAIMED, NOT CONFIRMED (conditional on N158 and on (RS)).** The condition cannot be avoided by a small change: Theorem A implies the Bochner-Riesz conjecture in R^d.
* **Unconditional part (my observation, not in the manuscript, Section 8):** if (LS) and (RS) are replaced by the l^2 decoupling theorem of Bourgain-Demeter, the same proof gives Theorem A for d >= 3 and 1 < p < 2(d+1)/(d+3) (for d = 3: p < 4/3). This would be new for every d >= 3; it needs its own audit.

## 2. Source and provenance

* Xudong Lai, *Radial Fourier multipliers on a fixed annulus*, 37 pp., manuscript dated 17 December 2026.
* **The number in my task is not an arXiv number.** arXiv:2612.04130 is an unrelated paper on fluid droplets. The manuscript is on the preprint server Hexagon: hexagonmath.org/2612.04130v2. Versions v1 and v2, both of 19 December 2026; the TeX sources are identical (same md5), only the version label on the PDF differs.
* Unrefereed. Automated assistance disclosed by the author. The server record says: text "a mix of human-written and AI-generated", human understanding "some parts".
* No withdrawal, objection or later citation found (three days after posting).

## 3. The exact theorem, and the match with the sheet

> **Theorem A.** Let d >= 3 and 1 < p < 2d/(d+1). Then ||P_chi(H*f)||_p <= C(p,d,chi) ||H||_p ||f||_p for every radial H in L_p(R^d) and every f in L_p(R^d). Consequently, for radial multipliers supported in A = {a <= |xi| <= b}, ||T_m||_{L_p -> L_p} is comparable to ||F^{-1}m||_p.

(P_chi = Fourier multiplier with a smooth cutoff chi supported in a compact annulus.) Theorem 3.1 is the version with a measure mu instead of f and the norm (sum over unit cells of |mu|(cell)^p)^{1/p}.

| Point | Question on the sheet | Manuscript |
|---|---|---|
| dimension | every d >= 2 | every d >= 3; d = 2 is excluded (last remark of Section 9) |
| p | 1 < p < 2d/(d+1) | the same, open interval; nothing at p = 2d/(d+1) |
| multipliers | (i) all bounded radial m; (ii) in particular m supported in an annulus | only (ii) |
| condition | \hat m in L^p, necessary and sufficient | the same, with comparable norms; necessity is the trivial test with a Schwartz function |
| type of estimate | strong type (p,p) | strong type (p,p) |
| conditional? | - | yes, on (LS) and (RS); this is not said in the statement |

So the statement answers the second ("in particular") half of the question for d >= 3. The first half (all radial m) is not claimed, but follows from the proof (Section 7).

## 4. Idea of the proof, and where the range of p is used

1. Discretize: sums of c(y,r) F_{(y,r)}, |c(y,r)| <= |g(y)h(r)|, where F_{(y,r)} is a smoothed sphere (3.2). For each height 2^j and each density u (number of parameters in a ball of radius D <= L is at most 2uD) one gets the set S_L of parameters with radius about L.
2. Level sets (9.2), with p_0 = 2d/(d+1), Lambda = (2u)^{1/p_0}: for lambda < Lambda the support is small (Heo-Nazarov-Seeger covering). For lambda >= Lambda put U ~ lambda^{p_0} >= 2u and E = lambda^{2-p_0}.
3. Radii below a fixed power of U: (LS), with a loss of a power of log U only.
4. Radii above it: near a fixed parameter the spheres are translates phi(t - r - <y,omega>). Proposition 5.1 splits the sum by smooth angular masks into a part with L_1 norm <= U^delta E^{-s} N, and parts with local L_2 norm^2 <= U^delta E N, s = (d-1)/2. The masks depend on (y,r) only at low frequency in parabolic coordinates; this is why (RS) keeps the L_{p_0} bound, and why the L_2 parts keep their orthogonality for distant parameters.
5. Distant pairs: for d >= 4 the decay |P-P'|^{-s}, s > 1, and the density suffice. For d = 3, s = 1, a logarithm would be lost; Sections 6-7 gain a power from the product structure of g(y)h(r) (incidences of shells) and from an induction over groups of radius scales.
6. Sum over the level, then over j (the largest j dominates at each point), then over u.

**Where p < 2d/(d+1) is used.** (a) In the last summation: the factor for density u is u^{1/p_0 - (1-delta)/p}; it is summable iff p < p_0(1-delta). The sum over levels above Lambda needs the same, the sum below Lambda needs p > 1. (b) The number p_0 itself comes from the exponent q = 2d/(d-1) in (LS), (RS): the recursion m -> (m^2/E)^{1/q} has the fixed point E^{-1/(q-2)} = E^{-s}, and lambda^{-1}E^{-s} = lambda^{-2}E = lambda^{-p_0} exactly for this q. For p > p_0 the statement is false (focusing example, Section 6), and the proof fails at (a). (c) d >= 3 is used in (5.12)-(5.15): the row sum of H^{1-s} is bounded only for s >= 1.

**Is an open conjecture assumed?** Yes, openly, but not flagged as such: (LS) with any loss R^eps is equivalent to Sogge's conjecture in R^d (interpolate with p = 2 and p = infinity). A loss R^eps instead of the logarithm would also be enough for the whole proof (choose eps after the number k of iterations), so the manuscript needs exactly N158 at the critical exponent, plus (RS).

## 5. Table of the proof

s = (d-1)/2, p_0 = 2d/(d+1), q = 2d/(d-1). "Re-derived" means that I did the computation again on paper.

| Item | Verdict | What I checked |
|---|---|---|
| (LS), Section 2.1 | INPUT, NOT PROVED (claimed in an unrefereed preprint, its Theorem 1.2) | Statement compared with the source and with an expository note (arXiv:2611.30274v2, Thm 1.2): same exponent, loss [log(2+N)]^{2/q}. Rescaling from [1,2] at frequency R to [R,2R] at frequency 1: factor R^{(d+1)/q - d/q} = R^{1/q}. Correct. |
| (RS), Section 2.2 | INPUT, NOT PROVED (claimed in arXiv:2611.07085, Theorem 1, which begins "Assume the October local-smoothing and auxiliary-energy inputs") | Match with n = d, R = D^2: sectors of width 1/D, thickness 1/D^2, loss log^{5/q}, arbitrary functions with these supports, fixed enlargements allowed. The focusing example shows that the exponent is critical and consistent. |
| Lemma 2.1 (sphere transform) | VALID | Re-derived; for d = 3 the amplitudes are constants (-i and i), no error term. |
| Lemma 2.2 (one dyadic shell) | VALID given (LS) | Duality, Hoelder in r; s + 1/q = (d-1)/p_0, so the powers of R cancel. |
| Sections 3.1-3.2 (Theorem 3.1 => Theorem A; discretization) | VALID | Random centers in cells, 3^d colors, r = l + w; Hoelder in w. The estimate is needed and proved for all coefficients with modulus <= abs(g(y)h(r)). |
| Section 3.3, (3.3)-(3.6) | VALID | (3.5): sum over j <= i+3 of 2^{j(p-1/10)} converges; covering by triples of disjoint balls: sum of radii <= 2 #E~_L / u. |
| Lemma 4.1 (flat extension) | VALID given (LS) | Transplantation to a sphere of radius R = (100Z)^{4d+10}: phase error Z^2/R; exponent -s + 1/q + (d-1)/q = 0; log R ~ log Z. |
| (4.3)-(4.4) (parabolic coordinates) | VALID | Re-derived; also tested on 20000 random data in d = 3..6 (relative error 8e-16). |
| Lemma 4.2 (angular masks) | VALID given (LS), (RS) | Fourier support after removing the masks 1..i-1: the masks l >= i shift the frequency by O(1/D_i) transversally and O(1/D_i^2) normally, because the caps of l and i meet; the shift of the weight is c/Z <= c/D_i^2. Order of steps is right: (RS) at D_1, drop b_1 in the square function, vector valued (RS) at D_2, and so on. Random signs for 2 <= q <= 4. |
| Prop. 5.1, scales (5.4), (5.5) for i = 1 | VALID | Z_0 = 1 is the triangle inequality. All scales are fixed powers of U. |
| Prop. 5.1, masses (5.6)-(5.8) | VALID | omega-derivatives of phases and of old masks cost Z/D; the additional mass (Z/D)L_{C,n} has total <= U^{-4s}N <= mN. |
| Prop. 5.1, new mask (5.9)-(5.10) | VALID | Dense points lie at distance >= 2H_j - 4 from the complement of 5B_j; tails O(U^{-K}) because H_j >= 100U^eps. |
| Prop. 5.1, retained part (5.2), (5.11) | VALID | The preimage of 7B_j has diameter O(D^2 T) <= Z_i; the measure of the exceptional sets is <= (m/A)N; Hoelder with (4.6) gives (m/A)^{1/q}N = (m^2/E)^{1/q}N. |
| (5.12) (oscillatory integral) | VALID | Stationary phase with a nondegenerate Hessian (>= identity, uniformly in D). Numerically for d = 3: sup of R times the integral = 0.53 for R = 5, 10, 20, 40, 80; rapid decay if the coefficient of the curvature is small. |
| Prop. 5.1, removed part (5.3), (5.13)-(5.15) | VALID | The Taylor expansion to a fixed high order keeps the cancellation in a_P; (5.15) is an identity because the profile phi_{i-1} has transform 1 near the needed frequencies; row sums at a non-dense point: A(H_0 + sum of H^{1-s}) <= A U^eps log U for s >= 1; A m = E. **This is the place where d >= 3 is needed.** |
| Lemma 6.1 (groups) | VALID | At most two groups for each center index; many groups force a pair (y,r) of very large height, whose weight 2^{(i-j)/10} pays for m_0^2 P_0. |
| Lemma 6.2 (three shells, d = 3) | VALID | Re-derived; numerical maximization of the volume for D = 10^2..10^5: the quotient by D^{7/2} l^{-3} stays bounded. |
| Lemma 6.3 (incidences) | VALID | Triple counting + coloring. Tested on structured sets (axis x circle, two lines, planar patch x sphere, random), D up to 3200: always true with a margin >= 11. |
| Lemma 6.4 (gain D^{-1/40}) | VALID | Two bounds for a pair of groups: factor D^{-1/20}N_* (incidences) and N_*^{-1} (sum over radii first); geometric mean. Needs that a completed product stays in the set counted by (3.3): this is where g(y)h(r) is essential. Exponents 7/6 - 19/20 = 13/60, 13/60 + 2/3 < 19/20. |
| (7.1)-(7.5) (groups of scales) | VALID | All numerical inequalities between alpha = 10^{-4}, beta_0, c_*, B_*, omega_0 recomputed. |
| Prop. 7.1, dense part (7.7)-(7.8) | VALID | Area of bad directions by Chebyshev; triple counting with t^alpha neighbours against t^{alpha/2} admissible points. |
| Lemma 7.2 | VALID | Near pairs t^{alpha}/w; far pairs by (6.5); later groups by the induction hypothesis at the smaller scale v, and the sum of v^{-c_*} over v >= t^{10^4} converges, so the bound does not depend on the number of scales. No circularity: only groups after that of t are used. |
| Prop. 7.1, end of induction (7.12)-(7.15) | VALID | (7.15) re-derived and checked by direct quadrature in R^3 (six random cases, six digits, sign included). Constant: C(1 + sqrt(1+A_0)) <= A_0. |
| (7.16) | VALID | Contacts by (7.6), other pairs by (7.11) with w = 1. |
| (8.1), (8.2) (return to spheres) | VALID | Checked numerically for d = 3, 4, 5; error O(1/r). Flat approximation error Z^2/L. |
| Lemma 8.1 (scalar products) | VALID | Jacobian in the coordinates (abs(x-y), abs(x-z)); derivatives cost 1/delta; phi has vanishing moments. Numerically (d = 3, with angular amplitudes): size r rho/D at tangency, 1e-7 at gap 20. |
| Lemma 8.2 (all distant pairs) | VALID | D^{2J_1} u X^{-1/40} <= 1 by the choice X = (UD)^B; scales t < L: u t^{1-s} (d >= 4), (6.6) and (7.16) (d = 3). |
| Lemma 9.1 | VALID given (LS) | As Lemma 2.2, with sampling. |
| (9.2)-(9.6) (level sets) | VALID | E <= U^{1/d}; losses are powers of log U and U^delta, i.e. lambda^{O(delta)}; no dependence on the largest radius or on u for lambda >= Lambda. |
| Section 9.3 (summation) | VALID | Exponent of u: 1/p_0 - (1-delta)/p < 0. |
| Theorem 10.1, Lemmas 10.2, 10.3 (shell condition, d >= 2) | VALID given (LS) | Lemma 10.2: reduction to the flat model for radii > (100D)^{4d+10}, random rotations, n^eps by pigeonholing; Lemma 10.3: stopping argument with p < r. Here too a loss R^eps in (LS) suffices, so for d = 2 this theorem is unconditional (Guth-Wang-Zhang). Not needed for Theorem A. |

**Small remarks (no effect on correctness).** (1) The abstract and Theorem A should say that the result depends on two unrefereed preprints. (2) In Lemma 6.4 the density is used on balls of radius l = D^{19/20} with D up to 20L; for small L cover them by O(1) balls of radius L. (3) In Section 3.3 "the supremum is at least one" uses the ball of radius 1 at P.

## 6. Attempts to refute; numerical tests (d = 3 unless stated)

* **Focusing** (K = e^{2 pi i r} on R <= r < 2R, f = e^{-2 pi i |y|}): the quotient behaves like R^{2-3/p}. Computed for R = 8..128: local exponents -0.309 (p = 1.3), -0.144 (1.4), 0.000 (1.5), +0.125 (1.6), +0.235 (1.7). So the theorem is false for p > 3/2 and this example is exactly critical at p = 3/2.
* **Knapp**: the same exponent R^{1+s-d/p}, critical at p_0. **Random signs**: R^{3/2-3/p}, not critical. **One ball / one sphere**: quotient of order 1.
* **Level set estimate (9.2)** for the full family of parameters in a ball of radius L with a focusing choice of signs: equality (up to constants) at lambda ~ Lambda, no contradiction for other levels.
* **Operator norms** (nonlinear power method on 3-dimensional grids, one shell, R = 4 and 8, three starting functions): norm / ||K||_p = 0.433 -> 0.436 for p = 1.35 (0.453 -> 0.464 for random radial signs), and 0.424 -> 0.464 for p = 1.60. Consistent with boundedness below 3/2; the small radii prove nothing by themselves.
* **Contacts between scales**: a simple Cauchy-Schwarz argument gives the gain t^{-1/2} in (7.6) up to a factor (log L)^{1/2}; so (7.6) is what one expects, and the point of Section 7 is only to remove log L. Dupin-type families of mutually tangent spheres are far from violating (7.6).

## 7. What the proof gives beyond the stated theorem (conditional on (LS), (RS); not claimed in the manuscript)

1. **N157 for all bounded radial m, d >= 3.** In Heo-Nazarov-Seeger I (HNS I) the step from one annulus to all m (Sections 6-8 there) uses only their Proposition 6.1, a gain 2^{-eps l} for radii >= 2^l, besides facts valid for all p < 2d/(d+1). That gain follows from Section 9 of the manuscript: take the dominating function G(y) = sup of |g| over the dyadic cube W of side 2^l containing y, and Y = w + Z^d. Then with (y,r) the set of the same height contains (Y cap W) x {r}, so only densities u >= c 2^{l(d-1)} occur, and the factor u^{1/p_0-(1-delta)/p} is the gain. (The compactly supported psi of HNS is handled by a dyadic decomposition in frequency.)
2. **d >= 4: no product structure is used.** Sections 6 and 7 are only for d = 3. For d >= 4 the proof works for arbitrary coefficients c(y,r), i.e. it gives Hypothesis Sph(p,d) for 1 <= p < 2d/(d+1) (N160), with the gain 2^{-eps l} of HNS I, Lemma 6.2. By HNS II, Cor. 1.3, this gives N159(b) for d >= 4 and 1 < p < 2d/(d+1); by HNS I, Section 10, it gives the endpoint local smoothing estimate N219 for d >= 4 and q > 2d/(d-1).
3. **d = 3:** Sph(p,3) for general h(y,r), N219 and N159(b) do **not** follow: the product structure is essential in Sections 6-7.
4. N159(a) for all d >= 2 follows from (LS) alone (write each dyadic piece of the cone multiplier as an average of half-wave operators and use the dual of (LS) for each fixed t).

## 8. Unconditional part: decoupling instead of (LS) and (RS) (my observation, to be audited)

Let q_1 = 2(d+1)/(d-1), p_1 = q_1' = 2(d+1)/(d+3), kappa = (d-1)(1/2 - 1/q_1) = (d-1)/(d+1).

**Claim.** For d >= 3 and 1 < p < p_1 the discrete inequality (3.2), hence Theorem 3.1 and Theorem A, hold unconditionally; for d >= 4 with arbitrary coefficients c(y,r).

*Proof.* (LS) and (RS) enter only through Lemma 4.2 and Lemma 9.1.

(a) *One cap.* For Z >= 2, 1 <= D <= Z^{1/2} and a cap theta of width 1/D: ||w_Z E_phi(g 1_theta)||_{q_1} <= C_eps Z^eps D^{-kappa} ||g 1_theta||_{q_1}. Indeed, decouple into caps tau of width Z^{-1/2} (l^2 decoupling for the cone in R^{d+1} at its critical exponent q_1, then Hoelder): cost Z^eps (Z^{1/2}/D)^{kappa}. For one tau: L_2 norm <= C Z^{1/2}||g 1_tau||_2 (Plancherel in y for each r), L_infty norm <= C Z^{-s}||g 1_tau||_infty; interpolation gives Z^{d/q_1 - s} = Z^{-kappa/2}. The powers of Z cancel.

(b) *Masks.* In the proof of Lemma 4.2 replace each use of (RS) by decoupling from the D_{i-1}-caps to the D_i-caps (inside one D_{i-1}-cap, after a Lorentz rescaling), D_0 = 1. The Fourier supports are the ones verified there; |b_{i,theta}| <= 1 is dropped after each step. The cost is C_eps (D_i/D_{i-1})^{kappa+eps}, in total D_j^{kappa+eps}, which (a) with D = D_j compensates. So (4.6) holds with p_0, q replaced by p_1, q_1 and with C_eps Z^eps instead of the power of the logarithm.

(c) *Recursion.* m_i = (m_{i-1}^2/E)^{1/q_1} tends to E^{-1/(q_1-2)} = E^{-s/2}. With E = lambda^{2-p_1}, Lambda = (2u)^{1/p_1}, U ~ lambda^{p_1}: lambda^{-1}E^{-s/2} = lambda^{-2}E = lambda^{-p_1}. The scales are fixed powers of U, so Z^eps <= U^delta if eps is chosen after k. (5.3) and all of Sections 6, 7, 8 do not involve p_0.

(d) Lemma 9.1 holds with p_1 and L^eps (local smoothing at q_1 from decoupling; s + 1/q_1 + s - d/q_1 = (d-1)/p_1), used only for L < L_0 = U^{C(k)}.

(e) Then (9.2) holds with p_1 instead of p_0, and Section 9.3 gives the claim. (All exponents re-computed with exact fractions for d = 3..11.) QED

| d | known before | (8): p < 2(d+1)/(d+3) | conjecture |
|---|---|---|---|
| 3 | 13/12 (Cladek, restricted strong type) | 4/3 | 3/2 |
| 4 | 36/29 (Cladek), 6/5 (HNS, all m) | 10/7 | 8/5 |
| d >= 5 | (2d-2)/(d+1) (HNS) | 2(d+1)/(d+3) | 2d/(d+1) |

With Section 7 (same argument, p_0 replaced by p_1) this would also give, unconditionally: N157 for all bounded radial m, d >= 3, p < p_1; and for d >= 4 Sph(p,d) for p < p_1 (N160), endpoint local smoothing for q > 2(d+1)/(d-1) (N219) and the weak type endpoint for cone multipliers for p < p_1 (N159(b)). In words: for d >= 4 the eps-loss of the decoupling range is removed.

## 9. Weakest points

1. (LS): the whole weight of N157 rests on the October 2026 preprint (N158). 2. (RS): only a deduction from the internal estimates of the same preprint, one author, no second source. 3. Inside the manuscript, the parts that deserve a further reader are Proposition 5.1 (removed part, (5.13)-(5.15)) and the induction of Section 7; I checked both twice and found them correct. 4. The text was partly produced with automated assistance, and the server record says that only some parts were checked by a human.

## 10. Comparison with the first reading

(to be written)

## 11. Proposed text for the sheet

(to be written)
