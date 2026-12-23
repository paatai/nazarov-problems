Curated by Paata Ivanisvili

# Second independent check (B): N157, N160, N219, N159(b) in dimension d = 2

Date of the check: Monday, December 21, 2026 (Pacific time). Checker B. The verdict and Sections 1-11 were written and saved before any other check of this source was opened. After reading the first check I only added to them: the row on definitions, the numerics for all radii, the remark in Section 4.4 that Section 10 of HNS was read line by line, and Section 11a. The comparison is in Section 12.

## 1. Verdict

**Main theorem (Theorem C of the source, d = 2, 1 < p < 4/3): the proof is complete and correct.** I read all 48 pages line by line and recomputed the estimates and exponents (Sections 2-13 completely; Sections 14-15, which the four problems do not need, step by step but with less detail). No gap was found. One harmless sign misprint (Section 8). The proof uses only two deep external theorems, both refereed and quoted with correct hypotheses (Guth-Wang-Zhang, Ann. of Math. 2020, Theorems 1.1 and 1.2; Bourgain-Demeter, Ann. of Math. 2015, Theorem 1.2). It depends on no unrefereed work.

| Problem | Verdict for d = 2 | Verdict for the whole sheet |
|---|---|---|
| N157 (radial L^p multipliers) | SOLVED, all 1 < p < 4/3 (Theorems A, B, formula (1.3)) | PARTIALLY SOLVED (d >= 3 not touched by this source) |
| N160 (Hypothesis Sph(p,d)) | SOLVED: Sph(p,2) holds exactly for 1 <= p < 4/3 ((13.1) and the example in the proof of Theorem A) | PARTIALLY SOLVED |
| N219 (endpoint local smoothing) | SOLVED, all 4 < p < oo. Not stated in the source in Sobolev form; it follows from the proof of Lemma 13.1 and Section 10 of Heo-Nazarov-Seeger (derivation in Section 4.4 below) | PARTIALLY SOLVED |
| N159(b) (weak type endpoint, cone multipliers) | SOLVED, all 1 < p < 4/3, by (13.1) and Corollary 1.3 of Heo-Nazarov-Seeger, J. Geom. Anal. 2011 (stated and proved there for all d >= 2) | PARTIALLY SOLVED |

The source is an unrefereed preprint. The verdict SOLVED rests on this check together with the parallel one.

## 2. Citation

X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint server, hexagon:2612.04146. v1 and v2 both December 19, 2026, 48 pages. The TeX sources of v1 and v2 are identical (byte by byte); the two PDFs differ only in the server stamp and the time stamp; the licence was changed. I compiled the TeX source and compared the extracted text with the served PDF: same content. No DOI. Unrefereed, not (yet) accepted anywhere as far as the server record shows. Numbers below are those of the PDF.

## 3. Notes made before reading the proof

*How I would try to prove Theorem C.* By interpolation it is enough to show, for coefficients |c_P| <= 1 and all levels lambda >= 1, that |{|G| > lambda}| <= C_eps lambda^{-4/3+eps} sum r. So losses lambda^eps are free, but no loss in the size of the radii or in the number of dyadic radii is allowed. Remove dense parts by the support estimate of Heo-Nazarov-Seeger (HNS); then use L^2 for the part of density U.

*Why d = 2 was open for every p in (1,4/3).* In HNS the L^2 bound for density U uses |<F_P,F_P'>| <= sqrt(rr')^{d-1} |P-P'|^{-(d-1)/2} against the count U R of points at distance R. The sum over R converges only for d >= 4. In d = 2 the L^2 bound with a density hypothesis alone is false: R points on one light ray have density 1, but |G|_2^2 ~ L R^{3/2} instead of L R. This failure does not depend on p, so interpolation with p = 1 (where Sph is an equality for one circle, without any gain) does not help, not even for p near 1. One has to delete arcs near tangencies before using L^2, and one has to do it with a summable cost over all scales between a power of lambda and the radius (log-many scales), and over all larger radii. Wolff's tangency bound for N = UR circles in a ball of size R gives R^{1/2+eps} arcs of length R^{-1/2} per circle, that is, no gain at any scale: this is the critical point.

*The obstruction at p = 4/3.* Three examples are critical for lambda^{-4/3}: (a) c_{(y,r)} = r^{-1} e(r + y.e) times r^{-1/2}, y in a huge ball (true only for p < 4/3, logarithmic failure at 4/3); (b) a light plank 1 x D^{1/2} x D with coherent phases, lambda = D^{3/2}, set of measure L D^{-1/2}; (c) a full D-ball carrying free waves, |G| ~ D^{3/2} everywhere, density D^2 = lambda^{4/3}. So the critical side is lambda^{2/3}. A correct proof must be sharp in these examples: the source works with E = lambda^{2/3} and with the threshold lambda >= U^{3/4}, which is exactly (c).

*What could contradict the claim.* Sets of density 1 at all scales in which every circle has tangent partners in a fixed proportion of directions at every dyadic distance would produce a logarithmic counterexample. The best example I know (lattice of spacing H^{2/3} in a ball of side H) has H^{1/3} of H^{1/2} directions, so a power gain at most H^{-1/6} per scale is possible. I expected the crux to be a proof of some power gain; this is Proposition 7.1.

## 4. Match check

### 4.1 Statements of the source, verbatim

> **Theorem A.** Suppose that 0 < a < b < oo, 1 < p < 4/3 and K in L_p(R^2) is radial with supp K^ in {xi : a <= |xi| <= b}. Then (1.1) ||K*f||_{L_p(R^2)} <= C_{p,a,b} ||K||_{L_p(R^2)} ||f||_{L_p(R^2)}. Here f is any function in L_p(R^2). The estimate fails at p = 4/3, even for radial Schwartz kernels with this Fourier support.

> **Theorem B.** Let 1 < p < 4/3 and let m be a bounded measurable radial function on R^2. Then (1.2) ||T_m||_{L_p(R^2)->L_p(R^2)} ~_{p,eta} B_p(m) [= sup_k ||F^{-1}[eta m(2^k .)]||_p]. The same equivalence holds with the supremum taken over all positive dilations. More generally, for any fixed nonzero Schwartz function g on R^2, (1.3) ||T_m||_{L_p->L_p} ~_{p,g} sup_{t>0} t^{2/p} ||T_m[g(t .)]||_p.

> **Theorem C.** Let 1 < p < 4/3. If P in R^2 x [1,oo) is a finite 1-separated set, then for all complex numbers c_P we have (1.6) ||sum_{P} c_P F_P||_p^p <= C_{p,chi} sum_{P} r|c_P|^p. The same estimate holds with F_P replaced by (chi-check * sigma_r)(. - y).

Here P = (y,r), F_P^(rho omega) = (r/rho)^{1/2} chi(rho) e(-rho(r + y.omega)), chi in C_0^oo((0,oo)), sigma_r arc length on the circle of radius r.

> **(13.1)** For every Schwartz function psi on R^2 with d^alpha psi^(0) = 0 for |alpha| < 4 and 1 < p < 4/3: ||T h||_p <=_p C ||h||_{L_p(dy r dr)}, T h = int_0^oo psi * sigma_r * h(.,r) dr.

### 4.2 N157

The sheet asks: does ||T_m|| ~ sup_{t>0} t^{d/p} ||T_m[eta(t.)]||_p hold for every d >= 2, 1 < p < 2d/(d+1), eta a fixed nonzero Schwartz function, m bounded radial; in particular, for radial m supported in {1/2 < |xi| < 2}, is T_m bounded on L^p iff the kernel is in L^p? For d = 2, (1.3) is word by word this equivalence (t^{2/p} = t^{d/p}, range 1 < p < 4/3 = 2d/(d+1), same class of m and eta), and Theorem A is the "in particular". The range is optimal (Theorem A, last sentence). **d = 2 is completely answered.** Open on the sheet: d = 3; d = 4 and d >= 5 in the ranges listed there. (The same author has posted a companion preprint for a fixed annulus and d >= 3, hexagon:2612.04130; it is not part of this check and was not verified.)

### 4.3 N160

Hypothesis Sph(p,2) is the inequality for int_1^oo with psi = psi_o * psi_o, psi_o^ vanishing to order 100d at 0, weight r dr. (13.1) contains it (take h supported in r >= 1; the vanishing condition of (13.1) is weaker). p = 1 is trivial. Conversely Sph(p,2) fails for 4/3 <= p < oo: with h(y,r) = f(y)H_0(r) it would give ||psi*H*f||_p <= C||H||_p||f||_p for radial H supported in |x| >= 1. For H_N(x) = 1_{1<=|x|<=N} |x|^{-3/2} e(-rho_0|x|) with psi^(rho_0) != 0 the left operator norm is at least |psi^ H_N^|(rho_0) >= c log N, while ||H_N||_p <= C (log N)^{3/4} at p = 4/3 and <= C_p for p > 4/3. So **{p : Sph(p,2)} = [1,4/3)**. (13.1) is also the planar case of Problem 10 of Grafakos et al. (there eta^ = 0 near 0, integral over r >= 1). Open on the sheet: d = 3 (p > 1), d >= 4 with 2(d-1)/(d+1) <= p < 2d/(d+1).

### 4.4 N219

The sheet asks for (int_1^2 ||e^{it sqrt(-Delta)}f||_p^p dt)^{1/p} <= C ||f||_{L^p_{sigma_p}}, sigma_p = (d-1)/2 - d/p, p > 2d/(d-1). For d = 2: p > 4, sigma_p = 1/2 - 2/p. The source states by duality only the version at one frequency and all times: int_1^oo int |e(r|D|)P_chi f|^q dy r^{1-q/2} dr <= C||f||_q^q, q > 4 (I checked the exponent: r^{1-q} from the dual norm times r^{q/2} from sqrt r). To sum the dyadic frequencies one needs one more step, which is in the literature. Complete derivation:

1. HNS (Acta Math. 2011), Section 10, prove their Theorem 10.1, which contains Theorem 1.2, from three ingredients: Lemma 10.2 (d >= 2), Peetre's maximal inequality, and Lemma 6.2 (large radii with a gain). Only Lemma 6.2 needs d >= 4.
2. Lemma 6.2 for d = 2 and 1 < p < 4/3: for l >= 0, L = 2^l, W running over the dyadic squares of side L,
   ||int int_{r>L} h(y,r) (psi*sigma_r)(. - y) dr dy||_p <= C 2^{-l delta_p} 2^{2l/p} (int_L^oo sum_W sup_{y in W}|h(y,r)|^p r dr)^{1/p}.
   Indeed the proof of Lemma 13.1 of the source shows ||T h||_p <= C L^{-delta_p}||b||_p for every h supported in r > L, where b(W,r) = (|W|^{-1} int_W |h(y,r)|^2 dy)^{1/2} and the measure is |W| r dr times counting measure in W; and b(W,r) <= sup_W |h(.,r)|, |W| = 2^{2l}.
3. With this, Proposition 10.3 of HNS (rescaling to radii in [2^k,2^{k+1}], 0 <= l <= k; the factor is 2^{-kd/p'}; I recomputed it) and the atomic decomposition for fixed t are dimension free. I read Section 10 of HNS line by line for d = 2 (in Lemma 10.2 the exponent is gamma = (d-3)/2 = -1/2 > -1, which is allowed there; each Whitney cube fixes k once l is fixed; the duality between L^q(l^1) and L^p(l^oo) is used for functions with spectrum in annuli). The result is
   (int_1^2 ||sum_k |P_k e^{it sqrt(-Delta)}f| ||_q^q dt)^{1/q} <= C (sum_k 2^{k alpha q}||P_k f||_q^q)^{1/q}, alpha = 1/2 - 2/q, 4 < q < oo,
   and since q > 2 the right side is at most C||f||_{L^q_alpha}. The scale invariant form over [-L,L] follows as at the beginning of Section 10 of HNS.

So **the conjecture of the sheet holds for d = 2 and all 4 < p < oo**. Open: d = 3; d >= 4 with 2d/(d-1) < p <= 2(d-1)/(d-3).

### 4.5 N159(b)

HNS2, Corollary 1.3, verbatim: "Let d >= 2 and p_1 > 1, and suppose that Hypothesis Sph(p_1,d) holds. Let rho_lambda be as in (1.5). If lambda = d(1/p-1/2)-1/2 and 1 < p < p_1 then ||F^{-1}[rho_lambda f^]||_{L^{p,oo}(R^{d+1})} <= C_p ||f||_{L^p(R^{d+1})}". I read the proof (Proposition 3.1, Theorem 4.1, Sections 5-6 there): it is written for all d >= 2 and uses only Sph(p_1,d), the Bessel bound and atomic decompositions (typographical slip there: "p_1 < d/(d+1)" in Theorem 4.1 should read 2d/(d+1)). For given p < 4/3 take p_1 in (p,4/3). With lambda = 2/p - 3/2 this is exactly (b) of the sheet for d = 2 and all 1 < p < 4/3. Part (a) for d = 2 was known. Open: (b) for d = 3 and for d >= 4 with 2(d-1)/(d+1) <= p < 2d/(d+1); (a) as on the sheet.

## 5. Structure of the proof, read backwards

Theorem B <- (13.1), Lemma 13.1 (gain L^{-delta_p} by interpolation with L^1), atomic decomposition. Theorem A, (13.1) <- Corollary 12.1 <- Theorem C. Theorem C <- Proposition 3.1 (level set estimate |{|G|>lambda}| <= C V^delta M lambda^{-4/3} for density U <= lambda^{4/3}, V ~ max(U,lambda)) and the support estimate. Proposition 3.1 <- (radii < V^{B_0}: Guth-Wang-Zhang with loss V^delta) + (large radii: G = G_1 + G_2, ||G_1||_1 <= V^delta E^{-1/2} M, ||G_2||_2^2 <= V^delta E M, E = lambda^{2/3}). Splitting <- Proposition 5.1 (local, cubes of side <= V^C, loss V^eps) and Proposition 10.1 (passage from the sum of the local L^2 norms to the global one, no loss, cost X^{-c}M in L^1). Proposition 5.1 <- Lemmas 4.1, 4.2 (Guth-Wang-Zhang, Theorems 1.1, 1.2). Proposition 10.1 <- Lemma 9.2 (deletion in phase space), (9.17)-(9.19), Proposition 7.1 (matching estimate; comparable radii) and Proposition 8.2 (contacts with all larger radii at once). Proposition 7.1 <- Lemma 6.2 and Lemma 6.1(ii) <- Bourgain-Demeter. Proposition 8.2 <- Lemma 8.1 <- Lemma 4.1.

The new idea, in one sentence: for each direction theta and each light plank 1 x H^{1/2} x H keep only the subcube ("child") with the largest number of circle parameters and delete the direction theta for the circles of the other children; the remaining sum is orthogonal with constant 1 + H^{-2}, and the number of deleted pairs (circle, direction) is at most twice a matching number, which Proposition 7.1 bounds by N H^{1/2-c}.

## 6. Table of the proof

| Item | Verdict | What was checked |
|---|---|---|
| Definitions: F_P (1.5), density (3.1), sums H_Q (Section 4), scales (5.1)-(5.2), norms B_j, S_j, atoms g_P[h] (9.1) | consistent | F_P = R g_P[chi] with the isometry g = sqrt(rho) f^(rho omega); pi_omega P is r + y.omega throughout; dyadic scales are nested since V is a power of two. |
| (2.1) local smoothing on [-R,R] | VALID | GWZ Thm 1.2 at p = 4, alpha = eps; rescaling gives R^{3/4} R^{eps-1/2} = R^{1/4+eps}; dyadic sum; half-wave data (f, 2 pi i|D|f). |
| (2.3), (2.4) square function and l^2 decoupling for sectors (2.2) | VALID | GWZ Thm 1.1 with footnote 1 (arbitrary f_theta with the given supports, checked in the TeX source of arXiv:1909.10693); BD Thm 1.2, n = 3, exponent 2n/(n-2) = 6. Passage to sectors with constants (two shifted partitions, finitely many classes) is correct. |
| (2.5) stationary phase, (2.6) decay of F_P | VALID | Recomputed: cos a = 1 - u^2/2 with u = 2 sin(a/2); constant e(-1/8); j rho-derivatives cost (1+|zeta|)^{2j+2}/s; off the critical points j+3 integrations by parts. |
| (2.7) common polar coordinates | VALID | Main term sqrt(r/s) b(nu) phi(s + y_0.nu - pi_nu P) recomputed; error (D+Z)^{20}/L. Numerical test: sup error times L stays bounded (9.7, 6.3, 7.9, 6.5 for L = 50, 100, 200, 400). Sign misprint, Section 8. |
| (2.8) short interval at p_0 = 4/3 | VALID | Dual to (2.1) with sampling; L^{1/2} L^{1/4+eps} = L^{3/4+eps}. |
| Reduction of (1.6) to Prop. 3.1 | VALID | Vitali covering, area U^{-1+delta} M_j; layers lambda_n = 2^n U^{3/4}; exponents: n < 0 needs p > 1, n >= 0 needs p < 4/3 - delta, sum over U needs 3/4 < (1-delta)/p. No loss in the number of coefficient heights (geometric sum at each point). |
| Prop. 3.1 | VALID | Proof in Section 11 of the source, see below. |
| Lemma 4.1 (flat model, loss Z^eps) | VALID | Limit L = (100Z)^{40} of (2.8); error L^{-1} Z^{20} Z^{3/4} is small; the factor sqrt(L/r) handled. |
| (4.3) quadratic normal form | VALID | Identity recomputed and tested numerically (error 4e-16). |
| Lemma 4.2 (masks b_{i,theta} of three-dimensional frequency <= c_0 in light coordinates) | VALID | Frequency shift (s theta + v theta^perp/D + a theta/D^2, s) stays within O(D_i^{-2}) of the cone as only finer factors l >= i are present at step i; (2.3) applied successively with random signs; loss Z^{(j+1)eps}. |
| Prop. 5.1 (local decomposition) | VALID | Full re-derivation: total mass (5.7), pointwise bound (5.8) (derivatives in v cost Z/D), heavy cubes, measure of the strips V^eps (m/A) N, Hoelder gives (m^2/E)^{1/4}; L^2 part: exact identity (5.10) uses phi_{i-1}^ = 1 on the 2c_0-neighbourhood; |a'| <= sqrt 2 because the cube has side D^2; rapid decay (5.11); row sum A W. Result E N V^{2 eps}. m_k^* = E^{-1/2 + 2^{-k-1}}. |
| Lemma 6.1 (i) tubes, (ii) planks | VALID | (6.1): h^{-5/2}(Rh)^4(sigma h)^{-1} = R^4 h^{1/2}/sigma; (6.2): h = 1/(sigma sqrt R), h^{-2-eps} sigma^{-5}. Both are sharp up to powers of K for all tubes / planks through one point (R^6, R^3). |
| (6.4), (6.5) localization | VALID | Elementary; checked for box sides (1,1,R) and (R, sqrt R, 1). |
| Lemma 6.2 (projection to planes with density constant) | VALID | b = 2 - eps/2; high-low at K = R^{eps/4}: m <= K^{b-2} + ((D/F) K R^{b-2})^{1/6}; exponents eps^2/8, eps/24, R >= delta^{-eps/4}; c_eps = eps^3/64. Independent of the density constant D. Tested on a light plane (exceptional set delta^{eps/2}). |
| Prop. 7.1 (matching estimate) | VALID | The heart of the paper. All steps re-derived, see Section 7.1. |
| Lemma 8.1 (mean of m_h^{1/3}) | VALID | 2h times the left side <= ||g_h||_{4/3}^{4/3}; Littlewood-Paley in t: 2^{-4l/3} h_l (D h_l)^{1/3} = h (D h)^{1/3}; last term uses N <= C D T. |
| Prop. 8.2 (contacts, linear in the list length B) | VALID | n = T^{1/2}, m = T^{1/10}; bad pairs A N T^{eps - 1/75}; two entries at angles >= 1/A apart are shared by <= C T^{1/20} m^2 good Q (interpolation formula recomputed); Cauchy-Schwarz gives N T^{0.4} + B T^{0.45} against A >= T^{0.49}. |
| Lemma 9.1 | VALID | r(|xi| - xi.theta) = v^2/(sqrt(u^2+v^2/r)+u) recomputed; L^1 cost sqrt r per arc of length r^{-1/2}. |
| (9.3)-(9.6) phase space isometry V, centers beta, phase remainder q | VALID | V*V = I from the sum of squares and the Jacobian; q has derivatives O(H/A^2); identity tested numerically (7e-16). |
| (9.7) parameters | VALID | The set of parameters is nonempty (checked with explicit values). |
| Lemma 9.2 (stability under deletion) | VALID | M_theta commutes with derivatives, norm <= 1; error K^{-1}||v||_{H^{j_0+3}} <= H^{-kappa + lambda/2 + j_0 tau} <= H^{-kappa/2}; tails H^{-2 kappa J + 1/2}; constant multiplier cancels exactly. |
| (9.17) number of lost directions | VALID | n - n_* <= 2 x maximal matching between different children; edges satisfy (7.1) as kappa, 4 gamma < eta_0; bounded degree. |
| (9.18) energy inequality with factor 1 + H^{-2} | VALID | On each square only the chosen child is kept; an unchosen parameter has its center in 100q (then b = O(K^{-M}) on q since 10q is deleted) or at distance > K^2 (tail). No constant is lost. Valid for any additional deletions. |
| (9.19) L^1 price r(H^{-kappa/2} + l_P/A) | VALID | From Lemmas 9.1 and 9.2; monotonicity in A <= sqrt r. |
| Prop. 10.1 (global passage) | VALID | See Section 7.2: groups of radii, ladder of sides, random translation, density (10.6), uniform low-order bounds (no power of log T), further deletions at the top, orthogonality inside a group and between groups; all exponents recomputed. |
| Section 11 (proof of Prop. 3.1) | VALID | Order of choices k, B, B_0, then losses; L < L_0 costs (log V)^{1/3} L_0^{4 eps/3}; (11.4) Plancherel with alpha_P = a_P sqrt(r/2L); b_k part: C L ||H_Q||_1 + (D_k+Z_k)^{20} per parameter; Chebyshev lambda^{-1}E^{-1/2} = lambda^{-2}E = lambda^{-4/3}. |
| Theorem C, second half (circular measures) | VALID | Fourier series of chi(rho) a_±(r,rho), coefficients O(|l|^{-N}); multiplier e(l|xi|/M) costs (1+|l|)^4; complex conjugate atoms for the positive sign (signs recomputed). |
| Cor. 12.1, Theorem A | VALID | Averaging over [0,1)^3; r < 1 by Young; density argument; counterexample at 4/3: log N against (log N)^{3/4}. |
| Cor. 12.2 (measures, graphs) | VALID | Parity classes give 1-separation, Jensen. Not needed for the four problems. |
| (13.1) | VALID | Dilation factor lambda^{-2+2/p}; min(lambda^4, lambda^{-4}) from four vanishing moments; summable at both ends. |
| Lemma 13.1 | VALID | L^1 bound: (rL)^{1/2} r^{1/2} |W|^{1/2} b = L^{-1/2} r|W| b; interpolation exponent delta_p = (1/p-1/p_1)/(2(1-1/p_1)). |
| (13.3), (13.4), Theorem B | VALID | Whitney squares, inner part needs p' > 4 in (13.7); outer part: Jacobians cancel, sum over 2^{-n delta_p}; limits. Agrees with HNS, Sections 6-8, and independently follows from (13.1) and HNS2, Corollary 1.4. |
| (1.3), (1.4) equivalent tests | VALID | u^{-2+2/p}; weight inequalities r^{1/p}(1+r)^{-1/2} <= w(r), r(1+r)^{-1/2} w(r) <= r^{1/p}. |
| Theorem 15.1, Remark 15.2, Cor. 15.3 (Lorentz spaces, logarithmic factor) | VALID | Read and checked; not needed for the four problems. For b = 0, Cor. 15.3 reproduces the known critical weak type bound for Bochner-Riesz means in the plane (Seeger 1996): a consistency test. |

## 7. The two critical steps in my own words

### 7.1 Matching estimate (Prop. 7.1)

*Statement.* X, Y sets of at most H^{1+a} points in a ball of radius C_0 H in R^3, directions H^{-1/2-a}-separated; (P,theta) and (Q,theta) may be joined only if P - Q has length >= H^{1-a} and lies in the light plank H^a x H^{1/2+a} x H of direction theta. Then every matching has at most C(#X+#Y)H^{1/2-a} edges, a = 10^{-20}.

*Proof, checked.* Suppose a matching has >= N H^{1/2-a} edges, N = max(#X,#Y). Pigeonhole so that at each scale s in a fixed finite set (multiples of d = 10^{-4} up to 1/2, and s = 0.55) the cubes of side H^{-s} (normalized) seen by the edges contain ~ m_X(s), m_Y(s) points. Put D(s) = H^{2s} max(m_X,m_Y)/N. Claim: D(s) <= H^{4d} D_{<=0.9s} max(1,H^{s-1/2}). Let R = H^s, m_Y(s) >= m_X(s).
- Each surviving pair (point of X, arc of length R^{-1/2}) carries ~ sqrt(H/R) edges; one Y cube takes at most H^{3a}(1+sqrt H/R) of them (the direction is determined by P - Q up to H^{-1/2} and moves by 1/R inside the cube). So the plank R x sqrt R x 1 at the X cube contains mu ~ min(sqrt R, sqrt(H/R)) distinct occupied Y cubes.
- Let f be the sum of these rich planks. On the X cubes f is ~ sqrt R on average. High frequencies: (6.2) gives R^{-3} avg |(I-P_K)f|^6 <= H^{4a}K^3/mu, a negative power for K = R^{1/10}, both for s <= 1/2 (H^{9a-s/5}) and s = 0.55 (H^{9a-0.06}). So the low frequencies carry f: ||P_K f||_oo >= c sqrt R H^{-3a}.
- Low frequencies: by Lemma 6.2 (applied to the Y cubes, whose density at scales coarser than K/R is controlled by D_{<=0.9s}) for most (cube, arc) the tube of width K contains at most H^{3d} D_{<=0.9s} K^2 L_Y/R^2 cubes. Edges with a bad Y cube are discarded first (cost N H^{1/2-99a}; the averaging over the choice of direction in each arc is needed and is done). Counting planks through a K-ball gives H^{-3a} <= C (sqrt R/mu)(L_Y/R^2) H^{3d} D_{<=0.9s}, and L_Y/R^2 <= 1/D(s). This is the claim.
- Iterating from D(0) <= 1: D_{<=1/2} <= H^{360d}, hence D(0.55) <= H^{0.05+364d} = H^{0.0864}. But one point per cube already forces D(0.55) >= H^{1.1}/N >= H^{0.1-a}. Contradiction.

So full tangency forces the set to look at least two-dimensional down to scale H^{-1/2}, hence more than H^{1+c} points. There is no hidden spacing hypothesis, and the count is per pair (circle, direction), not per pair of circles. The second point is essential: H points in a ball of radius H^{1/2}, joined to H^{1/2} far clusters of H^{1/2} points each, give H^{3/2} tangent pairs but a matching of only H.

### 7.2 No loss over the scales (Prop. 10.1)

- *Ladder.* Sides X = H_0 < ... < H_m = T with H_j^{1-2 gamma} <= H_{j-1} <= H_j^{1-gamma/2}; after discarding parameters near the cube boundaries (probability sum of H_{j-1}^{-gamma}) children are H^{1-4 gamma}-separated. A parent has <= C U H <= H^{1+eta_0} points as H >= X_1 >= U^{1/sigma}.
- *Cost.* At each side the L^1 cost is (H^{-kappa/2} + H^{-c_*}) sum r (at the top T^{-c_*+3 tau/2}); these are summable over the ladder and over the groups. The local L^2 sums are multiplied by prod(1+H_j^{-2}) <= C. The number of steps (log log T) enters only in the high-order norm S_J, which is allowed to grow like (log H)^C <= H^{1/10}; the low-order bounds (10.7) are uniform because at most l factors m_i are differentiated and the angular scales A_i grow at least geometrically.
- *Radii of different groups* (R >= T^8). In a cube of side T every larger circle passing near is recorded once as a tangent line (omega_j,s_j); all circles touching such a line lose the corresponding direction. By Prop. 8.2 the total cost at T is T^{-1/100}(T N_T + sum of R over all later circles), summable in T: the cost of deleting small circles is charged to the large ones. After the deletion the scalar product is <= sqrt t T^{-12} near contact (the amplitude is O(T^{-40}) there; the rest by 16 integrations by parts) and <= sqrt t (1+Delta)^{-240} in general; summing over the group gives R T^{-2}. I recomputed (10.13)-(10.15), including the ranges D < R/2 and D > 2R.
- *Same group, different top cubes:* phase gradient >= D/2, amplitude derivatives T^{l/2}, l = 12.
- *Finitely many classes of groups* (index mod b, (1+tau/2)^{b-1} >= 8): Cauchy-Schwarz with a fixed constant.

The ladder starts at X_1 = V^{2B}, a fixed (enormous) power of lambda, where the loss in Guth-Wang-Zhang is harmless and where all gains X_1^{-c} beat V^{-10}. So there is no circularity: k depends on delta; B, B_0 on k and absolute constants; the small exponents in the wave estimates are chosen last.

## 8. Fixes

Only a misprint: in the text after (2.7) (TeX label e:comparison) the radial argument of the negative term is -s - r + (y-y_0).nu, not -s - r - (y-y_0).nu (evaluate e(-rho(y-y_0).omega) at omega = -nu). Irrelevant, since |y-y_0| <= L/10. In Section 7 of the source 81 steps suffice where "90" is written. No repair is needed.

## 9. Attempts to refute

- *Known critical examples.* Single circle (equality); light ray and light plane (true for p <= 3/2); focusing at a point (p <= 3/2); light plank and full balls with free waves (critical at 4/3, consistent with E = lambda^{2/3}, U = lambda^{4/3}); modulated huge ball (exactly p < 4/3); one small circle touched by circles of all larger radii (weight of the large ones dominates, consistent with the bookkeeping in Prop. 8.2). None contradicts Theorem C or any intermediate statement. Prop. 5.1 was tested on the light ray, the plank and the full ball: sharp or true.
- *Other theorems.* Multiplier chi(|xi|)e(t|xi|): Theorem A gives t^{1/p-1/2} (Miyachi, Peral). Annuli of width delta: delta^{-(2/p-3/2)}, correct without logarithm for p < 4/3 (Seeger 1996). Rough radial multipliers at scale delta: delta^{-2(1/p-1/2)}, consistent with the endpoint Besov bound of Lee-Rogers-Seeger for p < 6/5. No conflict with the lower bounds for circle tangencies (N^{4/3}).
- *Multi-scale tangencies.* Prop. 7.1 excludes sets of bounded density with a fixed proportion of tangent directions at all scales; at H ~ U^2 full tangency is possible (lattice of spacing H^{1/2}), and there the proof uses only estimates with a loss V^eps. Consistent.
- *Numerics* (one process; lower bounds for the best constants by a nonlinear power iteration from several starts; band-limited data). Flat model, dual form, side Z:

| q = p' | Z = 16 | 32 | 64 | 128 |
|---|---|---|---|---|
| 4 | 4.064 | 4.226 | 4.340 | 4.432 |
| 4.5 | 4.181 | 4.282 | 4.340 | - |
| 5 | 4.319 | 4.388 | 4.422 | 4.437 |
| 6 | 4.584 | 4.616 | 4.636 | 4.641 |

  Growth at q = 4 and geometrically decreasing increments for q > 4, as the theorem predicts. All radii 1 <= r <= L at once with the weight r^{1-q/2} (dual form of Theorem C, torus of side 4L): q = 4: 2.29, 2.44, 2.53, 2.53 for L = 16, 32, 64, 128; q = 4.5: 2.32, 2.42, 2.44, 2.45; q = 5: 2.36, 2.43, 2.44, 2.44; q = 6: 2.48, 2.51, 2.51, 2.52 (at L = 128 the iteration had not fully converged, so these are lower bounds). This is only a sanity test; logarithms cannot be excluded by numbers of this size.

## 10. External dependencies

| Source | Use | Refereed | Hypotheses compared |
|---|---|---|---|
| Guth-Wang-Zhang, Ann. of Math. 192 (2020), Thm 1.1, 1.2 | (2.1), (2.3) | yes | yes, in the TeX source of arXiv:1909.10693 |
| Bourgain-Demeter, Ann. of Math. 182 (2015), Thm 1.2 | (2.4) | yes | yes, n = 3, p = 6 |
| Gan-Guo-Guth-Harris-Maldague-Wang, Amer. J. Math. 148 (2026) | method of Lemma 6.2 only; the lemma is proved in the source | yes | not a logical dependency |
| Maldague-Ortiz, arXiv:2504.14118 (unrefereed) | mentioned in the introduction only | no | not a logical dependency |
| HNS (Acta 2011), HNS2 (J. Geom. Anal. 2011) | motivation in the source; used by me for N219 and N159(b) | yes | yes, proofs read for d = 2 |

There is no dependence on the 2026 preprints on Sogge's conjecture in higher dimensions.

## 11. Provenance and reception

Automated assistance is disclosed by the author; the server record labels the text as partly machine-written and says that some parts, but not all, have been checked and understood by a human. The author takes responsibility for the content. For this reason the check above did not rely on any statement of the paper that was not re-derived. As of December 21, 2026: no withdrawal, no later version than v2, no public objection and no citation found (web search and server record). The paper is two days old.

## 11a. Open doubts

No mathematical doubt remains on my side. Cautions: (1) the source is two days old, unrefereed, and by the server record not completely checked by a human, so an expert reading outside this project is still desirable; (2) the proof works only for enormous scales (for example matching exponent 10^{-20}, about 10^{29} derivatives in Lemma 9.2, X_1 a huge power of the level), so its intermediate statements cannot be tested numerically in their real range; (3) everything rests on the square function theorem of Guth-Wang-Zhang in the form for arbitrary pieces f_theta (their footnote 1), which I compared but did not re-prove.

## 12. Comparison with the first check

First check: `catalog/recheck/sweep2_F.md`, blocks N157, N160, N159, N219 (read after Sections 1-11 were saved). I did not open the file of the parallel checker A.

*Agreement.* Same statements, same range, same external inputs (Guth-Wang-Zhang, Bourgain-Demeter), no use of the 2026 preprints on Sogge's conjecture, no error found in one full reading of the proof (Sections 1-13 and 15), same critical places (Propositions 5.1, 7.1, 8.2, 10.1), same consequences for the four sheets.

*Differences.*
1. Status: the first check wrote CLAIMED, because one reading is not an audit. After this second, independent derivation I write SOLVED for d = 2.
2. Statement of Theorem C: the first check writes F_P for the smoothed circular measure. In the source F_P is the half-wave atom (1.5); the circular measures are the second assertion. No consequence.
3. N219: the first check compared only the list of inputs of Section 10 of HNS. I read that section line by line for d = 2 and wrote out the missing Lemma 6.2 (Section 4.4 above).
4. N160: I add that Sph(p,2) fails for all 4/3 <= p < oo, so the set of exponents is known exactly for d = 2.
5. I also checked Section 14, tested the identities and the constants numerically, and found the sign misprint of Section 8.
6. Correction of the N160 sheet proposed by the first check (weakened version with r^{d-1+eps}: for d = 2 known for the full range by Guth-Wang-Zhang, not only for p <= 6/5): I confirm it, for 1 <= p <= 4/3. It follows from (2.8) at p = 4/3, interpolation with p = 1 on each dyadic interval of radii, and summation with the factor r^eps.

## 13. Proposed text for the sheets

Status line of each sheet: PARTIALLY SOLVED (d = 2 solved). The status should be changed only if the parallel check agrees.

**N157** (new item in "Previous results"; delete d = 2 from "What remains")

```latex
\item \emph{$d=2$ (solved; unrefereed preprint, proof checked in this project).} Lai \cite{Lai26}: for every
bounded radial $m$ on $\R^2$, every fixed Schwartz function $\eta\not\equiv0$ and every $1<p<\frac43$,
$\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{2/p}\|T_m[\eta(t\cdot)]\|_p$ (Theorem~B and (1.3)); for $m$ supported in a
fixed annulus, $\|T_m\|_{L^p\to L^p}\asymp\|\widehat m\|_p$ (Theorem~A; false at $p=\frac43$). The proof combines the
square function theorem of Guth--Wang--Zhang on cubes of side a power of the level with a new count of tangent
circles (Proposition~7.1), which gives the passage to large radii without loss.
```

**N160** (replace "The only known range", "Weakened version" for d = 2, and "No paper from 2018--2026")

```latex
\item \emph{$d=2$ (solved; unrefereed preprint, proof checked in this project).} Lai \cite[(13.1)]{Lai26}:
Sph$(p,2)$ holds for all $1\le p<\frac43$. It fails for $\frac43\le p<\infty$ (test $h(y,r)=f(y)r^{-3/2}e^{-2\pi i\rho_0r}$,
$1\le r\le N$), so the set is $[1,\frac43)$. For $d\ge4$ the known range is $1\le p<\frac{2(d-1)}{d+1}$ \cite{HNS}; for
$d=3$ no $p>1$ is known. With an $\varepsilon$-loss the case $d=2$, $1\le p\le\frac43$, follows from Guth--Wang--Zhang (2020).
```

**N219** (replace the entry on d = 2 in "Endpoint, d = 2, 3")

```latex
\item \emph{$d=2$ (solved; unrefereed preprint, proof checked in this project).} The conjecture holds for all
$4<p<\infty$, $\sigma_p=\frac12-\frac2p$: Lai's estimate for circular measures \cite[Theorem~C and Lemma~13.1]{Lai26}
gives Lemma~6.2 of \cite{HNS11} for $d=2$, $1<p'<\frac43$, and the proof in \cite[\S10]{HNS11} is then valid for $d=2$.
Lai states the version for one frequency annulus and all times. No endpoint bound is known for $d=3$, nor for
$d\ge4$ and $\frac{2d}{d-1}<p\le\frac{2(d-1)}{d-3}$.
```

**N159** (replace the item "(b)")

```latex
\item \emph{(b).} Known for $d\ge4$ and $p<\frac{2(d-1)}{d+1}$ \cite{HNS2}, and for $d=2$ in the full range
$1<p<\frac43$, $\lambda=\frac2p-\frac32$: Hypothesis Sph$(p_1,2)$ holds for all $p_1<\frac43$ by Lai
\cite[(13.1)]{Lai26} (unrefereed preprint, proof checked in this project), and \cite[Cor.~1.3]{HNS2} applies for
$d\ge2$. Open for $d=3$ and for $d\ge4$, $\frac{2(d-1)}{d+1}\le p<\frac{2d}{d+1}$.
```

**Bibliography**

```latex
\bibitem{Lai26} X.~Lai, \emph{Radial Fourier multipliers in the plane}, Hexagon preprint 2612.04146v2
(19 December 2026), \url{https://hexagonmath.org/2612.04146v2}.
```

The openness quotations on the sheets (Gan-He-Li-Wu 2025, Roos-Seeger 2026: no endpoint bound in dimensions two and three) are outdated for d = 2 and should get a date.
