Curated by Paata Ivanisvili

# Second check (checker A): X. Lai, *Radial Fourier multipliers in the plane* (N157, N160, N219, N159(b); all for d = 2)

Date of the check: Monday, December 21, 2026 (Pacific time). Sections 1-9 and 11 were written before any other check of this paper was opened; the comparison is in Section 10.

## 1. Verdict

**Main theorem (Theorem C, and Theorems A and B): the proof is complete. I found no gap.** I re-derived every statement of Sections 2-15 of the paper. The only corrections are cosmetic (Section 7). The proof uses two external theorems, both refereed (Guth-Wang-Zhang 2020, Bourgain-Demeter 2015). **No unrefereed result is used.**

| Problem | What the paper gives | Verdict |
|---|---|---|
| N157 (radial L^p multipliers) | full characterization for d = 2 and all 1 < p < 4/3 = 2d/(d+1), fixed annulus and general bounded radial m; false at p = 4/3 | **PARTIALLY SOLVED: d = 2 completely solved.** d >= 3 not touched |
| N160 (Hypothesis Sph(p,d)) | Sph(p,2) for 1 <= p < 4/3 (inequality (13.1)); it fails for p >= 4/3 | **PARTIALLY SOLVED: d = 2 completely solved**, Sph(p,2) holds if and only if 1 <= p < 4/3 |
| N219 (endpoint local smoothing) | the paper states only the one-frequency endpoint inequality. The full endpoint inequality for all f in L^q_{1/2-2/q}(R^2), 4 < q < infinity, follows by Section 10 of Heo-Nazarov-Seeger (Acta) with the paper's Lemma 13.1; complete argument in Section 6.5 | **PARTIALLY SOLVED: d = 2 completely solved** |
| N159(b) (weak-type endpoint, cone multiplier) | Sph(p_1,2) for all p_1 < 4/3 is the hypothesis of Corollary 1.3 of Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011), which is stated and proved for d >= 2 | **PARTIALLY SOLVED: (b) solved for d = 2**, 1 < p < 4/3. With (a) (known for d = 2) the case d = 2 of N159 is closed |

Condition of all four entries: the source is an unrefereed preprint, two days old at the time of this check. By the rules of the project the sheets should be changed only if the parallel check agrees.

## 2. Source, provenance, reception

* X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint server, hexagon:2612.04146. Version 1 and version 2 are both of 19 December 2026 (manuscript dated 17 December 2026), 48 pages, no DOI. <https://hexagonmath.org/2612.04146v2>. **Not refereed.** The TeX files of the two versions are identical (one file, `planar-radial.tex`); the PDF files differ only in the identifier line, and the license changed. I read the TeX file completely and compiled it for the numbering used below.
* Automated assistance is disclosed by the author, who takes responsibility for the arguments. The record of the server adds: a mix of human-written and automatically generated text; some parts, but not all, have been checked and understood by a human. For this reason I did not rely on the presentation anywhere.
* Reception (searched December 21, 2026: the server, arXiv, general web): no withdrawal, objection, comment, or later citation found. A companion preprint of the same author, *Radial Fourier multipliers on a fixed annulus* (hexagon:2612.04130, d >= 3, fixed annulus only), cites unrefereed work on Sogge's conjecture. It is not used in the planar paper and I did not check it.
* An unrefereed October 2026 preprint on Sogge's conjecture contains the critical estimate at q = 2d/(d-1) with a logarithmic loss. **The planar paper does not use it**: its only critical input is (2.1)/(2.8), with an epsilon loss, from Guth-Wang-Zhang. That preprint does not claim the endpoint inequality of N219.

## 3. Match with the sheets

### 3.1 N157

*Verbatim.* "**Theorem A.** Suppose that 0 < a < b < infinity, 1 < p < 4/3 and K in L_p(R^2) is radial with supp K^ in {xi : a <= |xi| <= b}. Then (1.1) ||K*f||_{L_p(R^2)} <= C_{p,a,b} ||K||_{L_p(R^2)} ||f||_{L_p(R^2)}. Here f is any function in L_p(R^2). The estimate fails at p = 4/3, even for radial Schwartz kernels with this Fourier support." "**Theorem B.** Let 1 < p < 4/3 and let m be a bounded measurable radial function on R^2. Then (1.2) ||T_m||_{L_p->L_p} ~_{p,eta} B_p(m)", B_p(m) = sup_{k in Z} ||F^{-1}[eta m(2^k .)]||_p. "More generally, for any fixed nonzero Schwartz function g on R^2, (1.3) ||T_m||_{L_p->L_p} ~_{p,g} sup_{t>0} t^{2/p} ||T_m[g(t .)]||_p."

*Comparison with the question of the sheet* ("Does the same characterization hold for every d >= 2 and every 1 < p < 2d/(d+1)? In particular, for radial m supported in {1/2<|xi|<2}, is T_m bounded iff m^ in L^p?").

| Item | Sheet | Paper | Agreement |
|---|---|---|---|
| dimension | all d >= 2 | d = 2 | part |
| range | 1 < p < 2d/(d+1) | 1 < p < 4/3 | full range for d = 2 |
| class of m | bounded radial | bounded measurable radial | same |
| test functions | one fixed Schwartz eta, not identically 0 | one fixed nonzero Schwartz g | same |
| norm | sup_t t^{d/p} \|\|T_m[eta(t.)]\|\|_p | sup_t t^{2/p} \|\|T_m[g(t.)]\|\|_p | same |
| constants | depend on p, d, eta | depend on p, g | same |
| compact support | iff kernel in L^p | Theorem A and the trivial converse | same |

(1.3) is Theorem 1.1 of Heo-Nazarov-Seeger (Acta) with d = 2 and the full range; together with Theorem A it is Conjectures III and IV of Seeger's lecture notes for d = 2. The assumption that m is bounded costs nothing: for p < 4/3 a finite right side forces a radial m to be bounded, by the decay of sigma_r^ and Hoelder.

*Second route.* Corollary 1.4 of Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011) (refereed, d >= 2, bounded radial m, any Schwartz eta, 1 < p < p_1) derives the same characterization from Sph(p_1,d). So for N157, d = 2, only (13.1) is needed from the new paper; Sections 13.2-14 are an independent confirmation.

*Open:* d = 3 (1 < p < 3/2); d = 4 (36/29 <= p < 8/5 for compact support, 6/5 <= p < 8/5 in general); d >= 5 ((2d-2)/(d+1) <= p < 2d/(d+1)).

### 3.2 N160

*Verbatim.* "Suppose first that psi is any Schwartz function on R^2 with d^alpha psi^(0) = 0 for |alpha| < 4. We claim that for 1 < p < 4/3, (13.1) ||T h||_p <=_p ||h||_{L_p(dy r dr)}, T h = int_0^infty psi*sigma_r*h(.,r) dr. [...] The vanishing condition just used also covers the cutoffs in Hypothesis Sph(p,2) of [8]."

The sheet has psi = psi_o * psi_o, psi_o radial and smooth, supported in |x| <= 1/200, with psi_o^ vanishing of order 200 at 0. This psi is Schwartz and satisfies the condition. Taking h supported in r >= 1 gives exactly the displayed inequality of Sph(p,2), with the same measure dy r dr (d - 1 = 1) and arbitrary h in L^p. p = 1 is the triangle inequality. For p >= 4/3 the hypothesis fails (Section 6.6). So for d = 2 the set asked for is exactly {1 <= p < 4/3}, as conjectured. *Correction for the sheet (refereed input only):* the bullet "Weakened version" gives p in [1,6/5] for d = 2. By (2.8), that is by Guth-Wang-Zhang, the version with weight r^{1+eps} holds for all 1 <= p <= 4/3: each dyadic interval of radii loses L^{eps}, and the extra weight sums the intervals. *Open:* d = 3 (1 < p < 3/2) and d >= 4 with 2(d-1)/(d+1) <= p < 2d/(d+1).

### 3.3 N219

The sheet asks for (int_1^2 ||e^{it sqrt(-Delta)} f||_p^p dt)^{1/p} <= C ||f||_{L^p_{sigma_p}} for all f, for d >= 2 and p > 2d/(d-1). For d = 2: p > 4, sigma_p = 1/2 - 2/p.

The paper contains (display after Theorem C): "for q > 4, int_1^infty int_{R^2} |e(r|D|)P_chi f(y)|^q dy r^{1-q/2} dr <=_{q,chi} ||f||_q^q". Here e(r|D|) = e^{ir sqrt(-Delta)} in its normalization. By scaling this is the endpoint inequality for one dyadic frequency, uniformly in the frequency: 2^{k(q/2-1)} 2^{-k} = 2^{kq(1/2-2/q)}. **The sum over all frequencies is not carried out in the paper.** Problem 10 of the 2017 problem collection says that the spherical inequality "is also known to imply" the endpoint smoothing. The proof in Section 10 of the Acta paper is written for d >= 4, but d >= 4 enters only through Lemma 6.2 there, and for d = 2 that lemma is the first half of the proof of Lemma 13.1 of the paper. I checked the whole chain for d = 2 (Section 6.5). *Open:* d = 3 (p > 3) and d >= 4 with 2d/(d-1) < p <= 2(d-1)/(d-3).

### 3.4 N159(b)

*Verbatim* (Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011), Corollary 1.3): "Let d >= 2 and p_1 > 1, and suppose that Hypothesis Sph(p_1,d) holds. Let rho_lambda be as in (1.5). If lambda = d(1/p-1/2)-1/2 and 1 < p < p_1 then ||F^{-1}[rho_lambda f^]||_{L^{p,infty}(R^{d+1})} <= C_p ||f||_{L^p(R^{d+1})} for all f in L^p(R^{d+1})."

With d = 2 and p_1 arbitrarily close to 4/3 this is statement (b) of the sheet for d = 2 and all 1 < p < 4/3, lambda = 2/p - 3/2, on R^3; same multiplier, same normalization. The corollary is refereed; I also re-derived its proof for d = 2 (Section 6.7), because its authors could apply it only for d >= 4. *Open in (b):* d = 3, and d >= 4 with 2(d-1)/(d+1) <= p < 2d/(d+1).

## 4. Dependencies

| Used result | Where | Refereed | Hypotheses compared |
|---|---|---|---|
| Guth-Wang-Zhang, Ann. of Math. 192 (2020), Theorem 1.2: \|\|u\|\|_{L^p(R^2 x [1,2])} <= C(\|\|u_0\|\|_{p,a}+\|\|u_1\|\|_{p,a-1}), p >= 4, a > 1/2-2/p | (2.1), (2.8) at p = 4 | yes | yes; p = 4, a = eps |
| Guth-Wang-Zhang, Theorem 1.1 (square function), with footnote 1: any f_theta with supp f_theta^ in theta and sum f_theta = f | (2.3), Lemma 4.2 | yes | yes; the footnote is needed, because in Lemma 4.2 the pieces are products of wave packets and cutoffs |
| Bourgain-Demeter, Ann. of Math. 182 (2015), Theorem 1.2, n = 3, exponent 2n/(n-2) = 6 | (2.4), Lemma 6.1 | yes | yes |
| Heo-Nazarov-Seeger, J. Geom. Anal. 21 (2011), Cor. 1.3 | only for N159(b) | yes | yes, d >= 2 |
| Heo-Nazarov-Seeger, Acta Math. 206 (2011), Section 10 | only for N219 | yes | re-derived for d = 2 |

Quoted for motivation or comparison only (the text gives its own proofs): Gan-Guo-Guth-Harris-Maldague-Wang (Amer. J. Math. 2026) for Lemma 6.2; Maldague-Ortiz (arXiv:2504.14118, the only unrefereed preprint related to the method in the reference list); Garrigos-Seeger; Seeger 1996; Cladek.

## 5. Table of the proof

Notation of the paper: P = (y,r), pi_w P = r + y.w, e(t) = exp(2 pi i t), p_0 = 4/3, M = sum L #S_L.

| Item | Verdict | What I checked |
|---|---|---|
| Theorem A | VALID | From (12.2) with h(y,r) = f(y)h_0(r); limits by Young. Failure at 4/3: H_N = r^{-3/2}e(-rho_0 r) on [1,N], norm (log N)^{3/4}, multiplier at \|xi\| = rho_0 equal to rho_0^{-1/2}c_+ log N + O(1). |
| Theorem B, (1.3), (1.4) | VALID | See Sections 13, 14 below. |
| Theorem C | VALID | See Sections 3-12 below. Dual display after it: weights r^{1-q} r^{q/2} = r^{1-q/2}, correct. |
| (2.1) | VALID | Dilation by R: R^{eps-1/2} from the data and R^{3/4} from the variables give R^{1/4+eps}; dyadic times; \|t\| <= 1 trivial. |
| (2.2)-(2.4) | VALID | Overlapping sectors reduced to the published form by enlarging and a bounded number of classes; cutoff in rho by Minkowski. |
| (2.5) | VALID | u = 2 sin(alpha/2) gives an exact Gaussian phase; c_+- = e(-+1/8); numerically the error times s^{3/2} is constant (0.1274, 0.1253, 0.1248, 0.1247 for s = 10,...,640). |
| (2.6) | VALID | \|F_P\| <= C(1+\| \|x-y\|-r \|)^{-N}, L^1 norm ~ r. |
| (2.7) | VALID WITH FIXES | Amplitude depends on rho; product rule for 4 derivatives costs (D+Z)^{14} at most. Sign slip in the negative term (F1). Numerically error times L is constant (0.916-0.925 for L = 50-400). |
| (2.8) | VALID | Dual: r^{1/2}u(y,r), reproducing kernel, (2.1): L^{1/2}L^{1/4+eps} = L^{3/4+eps}. |
| Prop. 3.1 => (1.6) | VALID | Vitali balls: area U^{-1+del}M_j. For lam_n = 2^n U^{3/4}: b_n = 2^{-n} (n<0), 2^{-n(4/3-del)} (n>=0). Series 2^n b_n^{1/p} and U^{3/4-(1-del)/p} converge for 1 < p < 4/3 with del < min(4/3-p, 1-3p/4). |
| Lemma 4.1 | VALID | Radii (100Z)^{40}: circles become t = pi_w P with error L^{-1}Z^{20}; loss exponent eps/40. Packing sum \|a\| <= Z^{3/4}\|\|a\|\|_{4/3}. |
| (4.2), (4.3) | VALID | Exact identity; numerical defect 1e-14. |
| Lemma 4.2 | VALID | Frequency shifts of the cutoffs at step i: transverse O(1/D_i), longitudinal minus time O(1/D_i^2), using \|th_i-th_l\| <= 4/D_i and Z >= D_j^2. So every step is in a sector (2.2) with h = 1/D_i and \|b\| <= 1 is removed inside the square function. Vector-valued extension by random signs is correct. |
| Prop. 5.1: masses (5.6)-(5.8) | VALID | On an arc 1/D a cube of side Z moves by Z/D <= 1/V <= m; w-derivatives of b_{i-1} cost D_{i-1}/D <= Z/D. Total mass D^{-1}sum\|\|mu\|\| <= V^eps mN. |
| Prop. 5.1: L^1 part (5.9), (5.3) | VALID | Number of heavy cubes <= mass/(AW), strip W/D: measure V^eps(m/A)N. Hoelder with Lemma 4.2: (m/A)^{1/4} = (m^2/E)^{1/4} = m_i^*. No accumulation of losses. |
| Prop. 5.1: identity (5.10) | VALID | phi kills the difference because the b factor moves frequencies by <= c_0. Numerical defect 1e-14. |
| Prop. 5.1: L^2 part (5.11), (5.4) | VALID | \|a'\| <= sqrt 2 on cubes of side D^2, so the quadratic phase is bounded; six integrations by parts; light cubes have mass <= AW: total AW mN = EWN. |
| Lemma 6.1 | VALID | (i) C h^{-5/2}(Rh)^4(sig h)^{-1} = C R^4 h^{1/2}/sig; (ii) h = 1/(sig sqrt R): R^{1+eps}sig^{-3}. Both are sharp (K = 1) for all tubes or planks through a point. |
| (6.4), (6.5) | VALID | Direct. |
| Lemma 6.2 | VALID | Maximal scale 1/R; tubes per direction R^b/F and B^b in a disk; m <= C(R^{-eps^2/8} + R^{-eps/24}), R >= c del^{-eps/4}. Constant independent of D because D/F is bounded. |
| Prop. 7.1, selections | VALID | <= (C log 2H)^{2#R} classes; each selection counted; 100a < 0.9 d^4/64. |
| Prop. 7.1, bootstrap (7.5) | VALID | Rich planks R x sqrt R x 1 contain mu >= cH^{-5a}min(sqrt R, sqrt(H/R)) cubes of Y; high part H^{9a-s/5} (s <= 1/2), H^{9a-0.06} (s = 0.55); low part by (7.7). I checked all exponents for all 5001 scales in exact arithmetic. |
| Prop. 7.1, conclusion | VALID | D(0.55) <= H^{0.0864} against D(0.55) >= H^{0.1-a}. The same argument works up to N = H^{1.0136}, so N <= H^{1+a} has room. |
| Lemma 8.1 | VALID | Dyadic frequency pieces with 2^{-l}phi_l, colouring with CDh_l colours: every piece gives exactly hN(Dh)^{1/3}. |
| Prop. 8.2 | VALID | Two entries with directions >= 1/A apart fix pi at a third direction within m^2; exponents 0.40, 0.45 against 0.49 - 0.01. |
| Lemma 9.1 | VALID | Arcs r^{-1/2}: kernel L^1 norm sqrt r; sqrt r/A arcs. |
| (9.3)-(9.6) | VALID | Jacobian, V*V = I, adjoint, exact phase identity re-derived; numerical defects 1e-12 (phase) and 2e-4 (quadrature, V*V). |
| Lemma 9.2 | VALID | M_th commutes with derivatives; (9.11): K^{-1}H^{lam/2+j_0 tau} with lam/2+j_0 tau < kappa/2. Numerically \|h'-m_P h\| decreases faster than 1/K. |
| (9.17) | VALID | Maximal matching has >= (n-n_*)/2 edges; bounded degree; (7.1) holds because 2 kappa, 4 gamma < eta_0. |
| (9.18) | VALID | On each square only one child survives, so the main part has norm^2 <= sum\|\|g_C\|\|^2 with constant 1; tails H^{-40}. |
| (9.19) | VALID | r/A per lost direction. |
| Prop. 10.1: ladder, grid, (10.6) | VALID | tau < gamma/100 gives H <= L below the top, so a parent has <= CUH points; at the top UT^tau log T. |
| Prop. 10.1: (10.7) | VALID | Products of m_i cost at most l derivatives; A_i geometric; sum H_i^{-kappa/2}. Constants independent of T. |
| Prop. 10.1: (10.2) | VALID | Costs H^{-kappa/2}+H^{-c_*}, at the top T^{-c_*+3tau/2} and T^{-1/100+tau} (each later circle is in <= CR/T lists). |
| Prop. 10.1: (10.11)-(10.15) | VALID | (10.13): 242 radial or 484 angular integrations; (10.14): either Delta > T^{1/20} or the arc \|alpha\| <= 2T is deleted, the rest is T^{-15}. Sums R T^{-2}. |
| Section 11 | VALID | Order of choices del -> k -> B -> B_0 -> small losses is consistent; Chebyshev: lam^{-1}E^{-1/2} = lam^{-2}E = lam^{-4/3}. |
| Section 12, Cor. 12.1, 12.2 | VALID | Fourier series in rho for symbols a_+-(r,rho); complex conjugates for the positive sign; four parity classes for measures. |
| (13.1) | VALID | Constant lam^{-2+2/p} re-derived; symbol gain min(lam^4,lam^{-4}). |
| Lemma 13.1 | VALID | L^1 bound L^{-1/2} from an annulus of area rL and \|\|psi^ sig_r^\|\|_inf <= C sqrt r; interpolation; del_p = (1/p-1/p_1)/(2(1-1/p_1)). Holds for general h(y,r), which is what N219 needs. |
| (13.3), (13.4), proof of Theorem B | VALID | Whitney squares, inner part by L^2 and support (p' > 4 used in (13.7)), outer part by (13.2); the rescaling powers of 2^k cancel. |
| Section 14 | VALID | Partition argument; (14.1) by two-sided pointwise bounds with weight (1+\|s\|)^{1/p-1/2}. |
| Theorem 15.1, Remark 15.2, Cor. 15.3 | VALID | Minkowski in L_{q/p}, q >= p; real interpolation; Schur bounds for the kernel P(r,s); (15.7) with alpha = 2/p-3/2. For b = 0 it agrees with Seeger 1996. |
| Second route to N157: (13.1) and Cor. 1.4 of the J. Geom. Anal. paper | VALID | Hypotheses compared (d >= 2, 1 < p < p_1 < 2d/(d+1), bounded radial m, any Schwartz function not identically 0). |
| Transfer to N219 | VALID (added here) | Section 6.5. |
| Transfer to N159(b) | VALID | Section 6.7. |

## 6. Re-derivation of the critical steps

### 6.1 Structure
Fix the height of the coefficients and sort by density U as in Heo-Nazarov-Seeger. Below the level lam = U^{3/4} the support bound U^{-1+del}M suffices. Above it one needs |{|G|>lam}| <= C V^del M lam^{-4/3}, V = max(U,lam). The loss is a power of V, not of the radius. This is the whole gain over Guth-Wang-Zhang, and it is obtained in two steps: a local splitting on cubes whose side is a power of V (6.2), and a passage to the full sum without loss (6.3, 6.4).

### 6.2 Local splitting
On a cube, H = sum a_P phi(t-pi_w P) could be split at height lam trivially. The point of Prop. 5.1 is that the splitting is made by factors b(P,w), smooth in w at scale 1/D and band-limited in P. Then it survives the change from the flat model to circles, and Lemma 4.2 keeps the L^{4/3} bound for the retained part. The retained L^1 mass improves as m -> (m^2/E)^{1/4}, with fixed point E^{-1/2}.

### 6.3 Matching estimate
Claim: N <= H^{1+} points in a ball of radius H cannot have, for most pairs (P,theta), a partner at distance ~H in the plank of direction theta. This is an improvement of the trivial (and of Wolff's N^{3/2}) count by a power. Independent plausibility check: a random or lattice set needs N ~ H^{3/2} points for full matching (one point per plank of volume H^{3/2}), and the best known examples (integer lattice, N^{4/3} tangencies) give the fraction H^{-1/6} at N = H. So the claim is far from the threshold. The proof is the high-low argument: at scale H^s, s < 1, a rich plank contains a power mu of cubes, so the high frequencies are negligible, and richness must come from concentration at coarser scales; iterating gives D(1/2) = H^{small}. One more step at s = 0.55 contradicts N <= H^{1+a}. The stop at s = 1/2 would give nothing, as the author says.

### 6.4 Passage to the full sum
In the coordinates u = (pi_theta(P-P_*), (y-y_*).theta^perp/A) all children of a cube are seen in the same plane, for each direction. On each small square only the most frequent child is kept. By 6.3 the L^1 cost is H^{-c}M, and the L^2 norms of the children add with constant 1+H^{-2}. Hence there is no loss over arbitrarily many scales. For radii R >= T^8 the large circles are lines in a T-square; the arcs of the small circles that touch them are deleted at cost T^{-1/100+tau}M (Prop. 8.2). After that the scalar products are O(sqrt t T^{-12}).

### 6.5 N219 for d = 2: complete argument
Let 4 < q < infinity, p = q' in (1,4/3), psi as in Section 13 or as in Sph(p,2).

1. *(first half of the proof of Lemma 13.1)* For L = 2^l >= 1 and every h on R^2 x (L,infinity):
   ||int_L^infty psi*sigma_r*h(.,r) dr||_p <= C 2^{-l del_p} ( sum_{W in D_L} |W| int_L^infty sup_W |h(.,r)|^p r dr )^{1/p}. This is Lemma 6.2 of the Acta paper for d = 2.
2. *Scaling.* With psi_k = 2^{2k}psi(2^k.), int_1^2 psi_k*sigma_t*g(.,t)dt is the dilate by 2^k of int_{2^k}^{2^{k+1}} psi*sigma_r*G(.,r)dr, G(y,r) = 2^{-2k}g(2^{-k}y,2^{-k}r). By step 1, for 0 <= l <= k, its L^p norm is at most C 2^{-2k/q}2^{-l del_p} ( sum_{l(W)=2^{l-k}} |W| int_1^2 sup_W|g(.,t)|^p dt )^{1/p}: the powers are 2^{-2k/p}2^{4k/p-2k} = 2^{-2k/q}. The same holds for sigma_{rho t}, 1/2 <= rho <= 2.
3. *Spherical representation* (Lemma 10.2 of the Acta paper, stated for d >= 2): the kernel of e^{i|xi|}theta(2^{-k}|xi|) is 2^{k/2} int_{1/2}^2 w_k(rho) sigma_rho d rho + E_k, with sup_k||w_k||_1 < infinity and ||E_k||_1 = O(2^{-kM}). For d = 2 the weight (1-tau^2)^{-1/2} has exponent -1/2 > -1, which is what the proof needs. Numerically ||w_k||_1 = 17.7, 19.6, ..., 22.87, 22.89 for k = 1,...,10: bounded.
4. *Duality.* It suffices that, for g_k(.,t) with spectrum in 2^{k-1}<|xi|<2^{k+1},
   ( sum_k 2^{2kp/q} ||int_1^2 mu_{k,t}*psi_k*g_k dt||_p^p )^{1/p} <= C ( int_1^2 ||sup_k|g_k(.,t)| ||_p^p dt )^{1/p}, mu_{k,t} = int w_k(rho)sigma_{rho t}d rho.
5. *Decomposition for fixed t.* Let N(x,t) = sup_k sup_{|y|<=20 2^{-k}}|g_k(x+y,t)|, Omega_j(t) = {N > 2^j}. Assign a dyadic square Q of side 2^{-k} to the j with Q in Omega_j, Q not in Omega_{j+1}; let W(Q) be the maximal dyadic square with Q in W in Omega_j, of side at most 1; its side is 2^{l-k}, 0 <= l <= k. On Q, |g_k| <= 2^{j+1}. Apply step 2 to the part of g_k with given l. For fixed l and j every W occurs for one k only, so the right side is at most C 2^{-l del_p}( int_1^2 sum_j 2^{jp}|Omega_j(t)| dt )^{1/p}. Sum in l and use Peetre's inequality ||N(.,t)||_p <= C||sup_k|g_k(.,t)| ||_p.

Result: ( int_1^2 || sum_k |P_k e^{it sqrt(-Delta)}f| ||_q^q dt )^{1/q} <= C ( sum_k 2^{kq(1/2-2/q)}||P_k f||_q^q )^{1/q} <= C||f||_{L^q_{1/2-2/q}(R^2)}; the last step is l^2 in l^q and Littlewood-Paley. Low frequencies are trivial (integrable kernels). This is the inequality of the sheet for d = 2, in a stronger form (Theorem 10.1 of the Acta paper for d = 2, q > 4), and it also gives the scale-invariant form on [-L,L].

### 6.6 Sph(p,2) fails for p >= 4/3
Apply it to h(y,r) = g(y)kappa(r). It gives ||psi*K*g||_p <= C||K||_p||g||_p for all radial K supported in |x| >= 1. Take K = H_N = 1_{1<=|x|<=N}|x|^{-3/2}e(-rho_0|x|) with psi^ not zero on |xi| = rho_0. The multiplier has modulus >= c log N there, while ||H_N||_p <= C(log N)^{3/4} for p = 4/3 and <= C for p > 4/3. Let N tend to infinity.

### 6.7 N159(b) for d = 2
In the proof of Theorem 4.1 of the J. Geom. Anal. paper I checked for d = 2: (i) Prop. 3.1: Sph(p_1,2) for fixed t and Hoelder on cubes of side 2^l in R^3 give 2^{3l(1/p_1-1/2)}; for p = 1 an annulus of area 2^l r and ||psi^ sigma_r^||_inf <= C sqrt r give 2^l; interpolation gives the gain 2^{-l alpha(p)}, alpha(p) = (1/2)(1/p-1/p_1)/(1-1/p_1) > 0. (ii) sup_k int|Gamma_k^| is finite because (1+|s|)^{-1/2} is in L^{p',1}((1+|s|)ds) exactly for p' > 4. (iii) The short range uses only L^2 and supports. (iv) In Section 6 the cone multiplier reduces to |gamma^(s)| <= C(1+|s|)^{-lam-1}, and (1+|s|)^{-lam-3/2} is in L^{p,infty}((1+|s|)ds) if and only if lam >= 2/p-3/2. No step needs d >= 4. (Two misprints there: "p_1 < d/(d+1)" in Theorem 4.1 should be 2d/(d+1), and the support of b in Section 6 should be (-1/4,1/4).)

## 7. Fixes (all cosmetic)

* **F1.** After (2.7): the negative term has radial argument -s-r+(y-y_0).nu, not -s-r-(y-y_0).nu. Harmless, since |y-y_0| <= L/10.
* **F2.** Lemma 8.1: for h_l close to T the rescaled cube can have side < 2; use side 2 in Lemma 4.1.
* **F3.** Prop. 5.1: the constants depend also on eps (this is how it is used).
* **F4.** Section 7: 81 steps suffice instead of 90.
* **F5.** For N219 the sum over frequencies must be added (Section 6.5). This is not an error of the paper, which does not claim it.

## 8. Attempts to refute

### 8.1 Standard examples (ratio = ||sum a_P F_P||_p^p / sum r|a_P|^p, which Theorem C bounds for p < 4/3)

| Example | Ratio | Conclusion |
|---|---|---|
| one circle; concentric circles, any coefficients | ~ 1 | fine |
| Knapp: P in a plank R_0 x sqrt(R_0) x 1, coherent | R_0^{(3p-4)/2} | critical exactly at 4/3 |
| N circles tangent at one point (light ray) | <= C(1+N^{p-3/2}) | fine for p <= 3/2 |
| focusing: L K circles of radius ~ L through a K-ball, K <= L | <= C(1+(K^{1/2}/L)^{2-p}) | fine |
| all circles of a lattice, phases of a plane wave | L^{(3p-4)/2} | critical exactly at 4/3 |
| random signs | <= C for p <= 2 | fine |
| L circles of density one with thin union (centres on a 4-corner Cantor set) | <= C, by orthogonality | fine; the version without cancellation is unbounded |
| necessary condition \|\|m\|\|_inf <= C\|\|K\|\|_p | holds iff p' > 4 | consistent, logarithm at 4/3 |
| endpoint smoothing, focusing solution | L^{q/2} int \|t\|^{1-q/2}dt | finite iff q > 4 |

### 8.2 Numerical tests (one process, low priority; scripts outside the repository)
* True circles, p = 1.2 / 1.3 / 1.333 / 1.4 / 1.5. Knapp planks R_0 = 16: 1.280 / 1.442 / 1.505 / 1.644 / 1.892; R_0 = 64: 0.917 / 1.281 / 1.436 / 1.810 / 2.578. Lattice with plane-wave phases, L = 32: 0.946 / 1.590 / 1.894 / 2.696 / 4.601; L = 64: 0.789 / 1.491 / 1.846 / 2.836 / 5.421. Constant at 4/3, decreasing below, increasing above, as predicted.
* Cantor centres, L = 16, 64, 256, 1024: ratio for F_P at p = 1.2: 1.67, 1.35, 1.17, 1.03; for nonnegative annuli at p = 1.5 (L <= 256): 8.02, 8.63, 9.08, increasing.
* Flat limit of Theorem C (norm of a -> sum a_P phi(t-pi_w P) from l^p to L^p, P in a cube of Z^3 of side Z; nonlinear power iteration from 3 to 8 starting vectors). Best p-th powers for Z = 8, 16, 32, 64, 128: p = 1.2: 5.69, 6.07, 6.26, 6.34, 6.36; p = 1.3: 5.72, 6.42, 6.85, 7.10, 7.26; p = 4/3: 5.81, 6.69, 7.28, 7.67, 7.97; p = 1.4: 6.16, 7.55, 8.70, 9.58, 10.33. This is consistent with a bounded norm for p < 4/3 and growth from 4/3 on. (Lower bounds only; no proof.)

### 8.3 Does the proof prove too much?
* At p = 4/3 the series in U and n in Section 3 diverge, as they must.
* If chi were allowed near frequency 0 the theorem would be false (thin unions of circles). The proof respects this: each dyadic frequency piece gives the same bound (visible in Lemma 8.1), so the sum over pieces diverges logarithmically.
* The bootstrap (7.5) does not use N <= H^{1+a}. For the lattice with N = H^{3/2}, where full matching occurs, it is satisfied (D(s) <= 1 for s <= 3/4), so there is no contradiction with that example.

## 9. Open doubts

* I know of no mathematical doubt that I could not settle. The steps that deserve the attention of a further expert are Prop. 7.1 and Sections 9-10; the exponents there are very small (10^{-20}) but consistent.
* Guth-Wang-Zhang and Bourgain-Demeter were used as stated; I did not re-check their proofs.
* No public confirmation by other specialists exists yet, and the paper has not been refereed.

## 10. Comparison with the first check

The first check is the block of batch F of the second literature sweep (`catalog/recheck/sweep2_F.md`, entries N157, N159, N160, N219). I opened it only after Sections 1-9 and 11 were written. The report of the parallel checker (`second_check_N157_plane_B.md`) was not opened.

*Agreement.* Same source and versions; same match for d = 2 in all four problems; same list of external inputs (Guth-Wang-Zhang and Bourgain-Demeter only; the October 2026 preprint is not used); no error and no gap found in the proof; the numbers recomputed there (H^{0.0864} against H^{0.1-a}, the exponent eps^3/64, A <= sqrt T in Prop. 8.2) are the same as mine.

*Differences.*
1. *Depth.* The first check calls itself one reading and not an audit (Sections 1-13 and 15). Here every statement of Sections 2-15 was re-derived, the cited theorems were compared in their sources, all exponents were recomputed in exact arithmetic, and the identities and examples were tested numerically.
2. *N219.* The first check verified the list of inputs of Section 10 of the Acta paper, not every line. Section 6.5 above writes the argument out for d = 2.
3. *N160.* The first check records the positive range only. Section 6.6 adds the failure for p >= 4/3, so the answer for d = 2 is "if and only if".
4. *Weakened version of N160.* The first check noticed that the sheet is out of date for d = 2 (full range p < 4/3 by Guth-Wang-Zhang). I confirm this, with p = 4/3 included (Section 3.2).
5. *Second route to N157* through Cor. 1.4 of the J. Geom. Anal. paper: noted in the first check, confirmed here (Section 3.1).
6. *Status.* The first check recommends UNCLEAR (claimed, unrefereed). My recommendation is PARTIALLY SOLVED with "d = 2 solved (unrefereed preprint, proof checked in this project)", provided the parallel check agrees. This is a difference of policy, not of mathematics.

## 11. Proposed text for the sheets

(To be used only if the parallel check agrees. Status labels: N157, N160, N219, N159 PARTIALLY SOLVED.)

**N157.** `\item \emph{$d=2$ (solved).} Lai \cite{Lai} (unrefereed preprint, December 2026; proof checked in this project) proves the characterization in the full range $1<p<\frac43$: $\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{2/p}\|T_m[\eta(t\cdot)]\|_p$ for all bounded radial $m$ on $\R^2$, and $\|K*f\|_p\lesssim\|K\|_p\|f\|_p$ for radial $K$ with $\widehat K$ supported in a fixed annulus; this fails at $p=\frac43$. The proof uses the square function theorem of Guth--Wang--Zhang \cite{GWZ} and the cone decoupling theorem of Bourgain--Demeter \cite{BD}.` `\item \emph{What remains.} $d=3$ (only Cladek's restricted strong type for $p<\frac{13}{12}$); $d=4$, $\frac{36}{29}\le p<\frac85$ for compactly supported $m$ and $\frac65\le p<\frac85$ in general; $d\ge5$, $\frac{2d-2}{d+1}\le p<\frac{2d}{d+1}$.`

**N160.** `\item \emph{$d=2$ (solved).} Lai \cite[(13.1)]{Lai} (unrefereed preprint, December 2026; proof checked in this project) proves $\mathrm{Sph}(p,2)$ for $1<p<\frac43$; $p=1$ is trivial and $\mathrm{Sph}(p,2)$ fails for $p\ge\frac43$. So $\mathrm{Sph}(p,2)$ holds if and only if $1\le p<\frac43$.` `\item \emph{What remains.} $d=3$, $1<p<\frac32$; $d\ge4$, $\frac{2(d-1)}{d+1}\le p<\frac{2d}{d+1}$.`

**N219.** `\item \emph{Endpoint, $d=2$ (solved).} For $4<p<\infty$ the estimate holds with $\sigma_p=\frac12-\frac2p$. It follows from the spherical inequality of Lai \cite[(13.1), Lemma~13.1]{Lai} (unrefereed preprint, December 2026; proof checked in this project) by the argument of \cite[\S10]{HNS11}, where $d\ge4$ is used only for that inequality.` `\item \emph{What remains.} $d=3$, $p>3$; $d\ge4$, $\frac{2d}{d-1}<p\le\frac{2(d-1)}{d-3}$.`

**N159.** `\item \emph{(b) for $d=2$ (solved).} $\mathrm{Sph}(p_1,2)$ holds for all $p_1<\frac43$ by Lai \cite[(13.1)]{Lai} (unrefereed preprint, December 2026; proof checked in this project); hence (b) holds for $d=2$, $1<p<\frac43$, by \cite[Cor.~1.3]{HNS2}. With (a), known for $d=2$ \cite{GWZ,Mo}, the case $d=2$ is complete.` `\item \emph{What remains in (b).} $d=3$; $d\ge4$ with $\frac{2(d-1)}{d+1}\le p<\frac{2d}{d+1}$.`

**Bibliography.**
`\bibitem{Lai} X.~Lai, \emph{Radial Fourier multipliers in the plane}, Hexagon preprint hexagon:2612.04146v2 (19 December 2026), 48 pp.`
`\bibitem{GWZ} L.~Guth, H.~Wang, R.~Zhang, \emph{A sharp square function estimate for the cone in $\R^3$}, Ann.\ of Math.\ (2) \textbf{192} (2020), no.~2, 551--581; arXiv:1909.10693.`
`\bibitem{BD} J.~Bourgain, C.~Demeter, \emph{The proof of the $\ell^2$ decoupling conjecture}, Ann.\ of Math.\ (2) \textbf{182} (2015), no.~1, 351--389; arXiv:1403.5335.`
