Curated by Paata Ivanisvili

# Hostile audit of N130, text `n130_5_audit_version.md` (md5 49da902e8e3bb47773749b08714eca10)

Started: 2026-12-30 08:18 PST. Auditor: hostile auditor on an own machine. Only the frozen text, the sheet, `targets/one-sided-distribution-3/constructor_A.md` (Theorem 1) and the briefs were read; no other report on this target.

## 0. Verdicts (filled at the end)

* **Theorem A: VALID.** Every step of Sections 2-7 was recomputed; no gap. The constants are chosen in the order A, delta, (C_3,c_3), C_Q, C_1, M_0; errors of different scales are added.
* **Theorem B: VALID** (it depends on Theorem 1 of `one-sided-distribution-3`, and through it on N134; the application is correct, all hypotheses hold).
* **Lemmas 1, 2, 4, 5, 6, Proposition 3: VALID.**
* Remarks outside the proofs: three inaccurate sentences (I1, I2, I3 in Section 4), fixes written out there; none is used.

## 1. Table: step - what I checked - result (appended step by step)

### 1.1 Section 2 (conventions), Lemma 1, Lemma 2, Proposition 3

| step | what I checked | result |
|---|---|---|
| G^2 windows, (2.1) | theta = theta_0/sqrt(sum theta_0^2) exists; decay e^{-c sqrt u}; for abs(u) >= Q >= 2 abs(v): abs(u-v) >= abs(u)/2, so e^{-c_3 (C_Q/2)^{1/2} M} beats e^{-4M} u^{-2} for C_Q large, M >= M_0; all five functions of X have values in [0,1] and support in [-4,-1/4] | correct |
| order of the constants | A = 100 e^{200}, delta = 1/(1200A) -> the fixed functions (C_3, c_3) -> C_Q -> C_1 (>= C_Q, and for Lemma 6 and Step 3 of Section 7) -> M_0; k = [M/100], k' = [M/400], number of scales K <= e^{M/4}+1 are functions of M | consistent, no circle |
| symmetry f -> f# = conj f^ | (f#)^ = conj f, so H holds with E, Sigma exchanged; B^f_{chi,psi}(r,s) = B^{f#}_{psi,chi}(s,r) recomputed from (3.1) | correct |
| (3.1), (3.2) | inner integral converges absolutely (psi^ in L^2); Parseval; Cauchy-Schwarz | correct |
| Lemma 1, splitting | for x in J_n, y not in J_n: y in A\U (ii), y in A cap J_n' (iv), y not in A (iii); x not in U (i). (i), (ii) are product sets, the operator has norm <= 1; (iii), (iv) are not product sets, there Schur's test for the kernel restricted to {abs(x-y) >= d} is used, sd >= Q. d >= min(16 rho, rho/4 - rho/32) = 7 rho/32, 7/32 > 1/6. (iv) uses s lambda >= R lambda >= Q for *all* pairs at once, so infinitely many pieces cost nothing | correct, sum 2e^{-M} + 4e^{-4M} |
| Lemma 1, growth | pieces that meet [-16 rho, -rho/4] have length <= 4 delta M/rho; abs(psi^v(z)) <= 3.75 e^{8 pi abs(Im z)}; sum over n of abs(J_n) int_{J_n} abs(f)^2 <= 4 delta M/rho; 16 t e^{32 pi t} <= e^{120 t} for all t >= 0 (max of 16 t e^{-19.4 t} is 0.31); 120 A delta M = M/10 | correct |
| Lemma 2 | (i-1)!(k-i)! >= (k-1)! 2^{1-k} >= ((k-1)/2e)^{k-1}; 16e/3 = 14.50, 84*2e/3 = 152.2; k 14.5^{k-1} <= 16^k, k 152.3^{k-1} <= 160^k, k (4e)^{k-1} <= 16^k for all k (maxima 0.26, 0.05, 0.09); contour formula for the remainder | correct |
| Prop. 3, Step 1 | order: r-interpolation of h_s (s real, fixed), then h_s(t_j) -> B(t_j,s) -> g_{t_j}(s), then s-interpolation of g_{t_j}; the chain gives 4e^{-M} + E_1 + 16^k (8e^{-M} + E_1 + 16^k 4e^{-M}); E_1 <= 2 e^{-0.9M} because k >= M/200 | correct |
| Prop. 3, Step 2 | P_i - P_{i+1} is ONE polynomial of degree <= k-1 in each variable, small on [2 rho_i, 4 rho_i]^2; Lemma 2(c) bounds it on the whole square [0,4 rho_i]^2 by 16^{2k}, *independently of rho_0/rho_i*. So the error of scale i arrives at rho_0 with the single factor 16^{2k}; errors are added, never multiplied | correct (this is the decisive point) |
| Prop. 3, Step 3 | (abs(x)/16, 4 abs(x)) contains at most 6 numbers 2^i rho_0; sum N_i <= 6; pigeonhole; exponents 1/4+1/8-0.9 = -0.525 and 1/16-1/4 = -0.1875 are < -1/8 | correct |

### 1.2 Section 6 (Lemmas 4, 5, 6)

| step | what I checked | result |
|---|---|---|
| (6.1) | pieces that meet [-4r,-r/4] have length <= 4 delta M/r; abs(e(zeta(y-x))) <= e^{2 pi abs(Im zeta) abs(J_n)} | correct |
| Lemma 4, s q(s) = g_r(s) | Fubini: int psi(xi/s) e(xi(y-x)) dxi = s psi^v(s(y-x)); psi = theta^2 is in X, hence in W | correct |
| Lemma 4, bounds of q | s in [r,4r]: Prop. 3 with rho_0 = r plus Lemma 1; abs(s) <= Ar: abs(su) <= 2Ar, 8 delta M e^{16 pi A delta M} <= e^{60 A delta M} = e^{M/20}; 160^{k'} <= e^{0.0127M}; (84/(A-4))^{k'} <= e^{-200 k'} <= e^{-M/4} | correct |
| Lemma 4, moments | psi >= 0 with support in [-2,-1/2]: abs(mu_l) >= 2^{-l} mu_0 (u^l has constant sign); Cauchy on abs(s) = 80 r; the series at abs(zeta) <= 20 r is sum 2^l (1/4)^l = 2 | correct; positivity of psi is really used, chi in W may be complex |
| Lemma 5 | the phase e(vy/r) = e(vx/r) e(v(y-x)/r) moves v into the window *and* shifts xi to xi + v/r; abs(v) <= Q/2 keeps chi e(v.) in W and xi + v/r in abs(.) <= 16r + 1/2; for abs(v) > Q/2 only the trivial bound at *real* points is used | correct |
| Lemma 6 | k^v(x) = (kappa * kappa~)(x/lambda) vanishes for abs(x) >= lambda; phi in L^1, u_n in L^1, exact orthogonality for abs(x-y) >= lambda; tail of k: lambda b >= C_1 M^2, so C_1 is chosen after c of kappa; L^2 convergence and phi bounded justify the interchange | correct |

### 1.3 Section 7 (Theorem A)

| step | what I checked | result |
|---|---|---|
| Step 1 | alpha(2^i x/r_i) on x/r_i in [-2,-1/2]: 0 for i <= -1, 1 for i >= 2; a = sum chi_i(./r_i); each J_n with u_n != 0 has a point with abs(x) >= R, so length <= delta M/R; at most 3 terms; sum 3 (2/R) e^{-M/12}; Lemma 6: 2*6R*6/R = 72 | correct |
| Step 1 for beta f | (a f#)^ = conj(beta f) | correct |
| Step 2 | alpha^2 <= sum_{i>=0} theta(./s_i)^2; second term: distance >= s/6 and Rs/6 >= Q; first term: Lemma 6 (L = 4R, b = R), Lemma 5 needs abs(x) <= 5R <= 16 s; sum R/s_i = 2, multiplicity 5 | correct |
| Step 3 | alpha(xi/R) = int (-alpha'(t)) 1_{xi<Rt} dt; kernel off the diagonal -(alpha')^v(Rt)/(2 pi i t); int_{abs(t)>=R/4} <= C e^{-c R} because sqrt(R*R/4) = R/2 | correct |
| Step 4 | z = f - af - chi_* f on (-3R/4,0); this avoids any information about f on x > 0, because beta f itself is small on (-2R,2R) by (7.1). The three regions cover R_- | correct; this is where the non-locality of alpha(D/R) is really handled |
| Step 5, (1.2) | f - F = af + beta f - beta(af); F^ = 0 on (-inf,-2R] | correct |

### 1.4 Section 8 (Theorem B and the quoted Theorem 1 of `one-sided-distribution-3`, md5 71fa77f3...)

The quotation was compared with the source (statement on lines 26-45 there, condition (T1), definition of J_E(a,T) in Section 1): it is exact; (T2) is not used. All hypotheses, one by one, for F = F_j, M' = M_j/40, a = 1+|E_0|, b = |Sigma_0| + log M_j:

| hypothesis of the quoted theorem | where it comes from | result |
|---|---|---|
| M' >= 1, a, b > 0, F in L^2, norm <= 1 | j large; Theorem A | ok |
| E_0, Sigma_0 measurable, in R_-, abs(E_0) <= a, abs(Sigma_0) <= b | definition; both are finite, since they lie in (-2R,0) | ok |
| (1.1) there with e^{-2M'} = e^{-M/20} | (1.1) of Theorem A, exactly the same number | ok |
| J >= J_E(a,infinity) = 1 + #{i >= 0: E_0 charges [-2^{i+1}a,-2^i a)} | such i satisfy 2^i <= 2^i a < 2R <= 2M^kappa, so # <= 2 + kappa log_2 M and J_E <= 3 + 1.45 kappa log M <= 4 + 2 kappa log M | ok |
| J log(2+M') <= c_0 M' | kappa fixed, j large | ok |
| J ab log^2(2+M') <= c_0 M' | abs(Sigma_0)+log M <= (1+abs(Sigma_0))(1+log M); (1.3) gives ab <= 2M/log^4 M; product C kappa M/log M | ok (one logarithm to spare) |
| the limit | b >= log M -> infinity, M'/b -> infinity, R_j >= C_1 M_j^2 -> infinity, so F_j -> f by (1.2), w_j -> 1 pointwise | ok; f = 0 |

Robustness: with the weaker condition J^2 (1+log J)^3 ab <= c_0 M the argument still works (J is of order log M and ab <= 2M/log^4 M). The dependence on N134 is stated correctly.

## 2. Attempts to refute Theorems A and B

* **Infinitely many pieces.** The only sums over n are sum abs(J_n) int_{J_n} abs(f)^2 (Lemma 1, (6.1)), Schur's test for the kernel restricted to {abs(x-y) >= lambda} (one operator, not a sum of pairs), and exact orthogonality (Lemma 6). None of them sees the number of pieces. No way in.
* **Resonance (lattice points).** For a comb B(r,s) is about c r s inside, i.e. a polynomial; this is what the proof predicts. A comb hits the theorem only through the lengths, see the next point.
* **delta cannot be replaced by a number > 1/pi, even for one fixed function and all M (new example, sharper than point 6 of Section 10).** Let H = pi x^2 - (4 pi)^{-1} d^2/dx^2, b > 1/2, and f_b = (1+H)^{-b} sum_n delta_n = Gamma(b)^{-1} int_0^infinity t^{b-1} e^{-t} e^{-tH}(sum_n delta_n) dt. By Mehler's formula e^{-tH} has the kernel (sinh t)^{-1/2} exp(-pi (x-y)^2/sinh t - pi (x^2+y^2) tanh(t/2)); so f_b is in L^2 (the norm of e^{-tH} sum delta_n is of order t^{-1/2}), f_b is not 0, (f_b)^ = f_b, and by the inequality between the arithmetic and geometric mean abs(f_b(-n+tau)) <= C exp(-(2 pi - eps) n abs(tau)), abs(tau) <= 1/2, n >= n(eps). (Numerical check: -log f_1/(2 pi n tau) = 1.17, 1.07, 1.02 for tau = 0.2, n = 10, 40, 160.) So for *every* large M the exceptional sets of f_b and of its transform beyond C M consist of intervals of length <= (1+eps) M/(pi abs(x)) with gaps >= 1/2: this is H(M, 1/2, R) with (1+eps)/pi in place of delta, for all R >= C M. The content at abs(x), abs(xi) of order R is a power of R, so Proposition 3 and (7.1) fail for R = M^3; (1.1) fails for a sequence M -> infinity, because near x = -n, n about R, the function F has the tail K(tau) of the filter alpha(D/R), and (alpha')^v cannot decay exponentially. Hence the value 1/(1200 A) of delta may be far from optimal, but some bound delta <= 1/pi is necessary, and "critical chains" that occupy all scales do exist when the pieces are longer than M/(pi abs(x)). They are not cheap: abs(E) is about M^2/(2 pi b).
* **Gaussians, modulates, translates.** A Gaussian of width w at (-X,-Y) has pieces of lengths about M^{1/2} w, M^{1/2}/w, and H would give XY <= delta^2 M; but X, Y >= R/64 >= M. Excluded by the hypothesis, no contradiction.
* **f = 0 on R_- (spectral gap).** Take f^ outer with modulus 1 on one interval J' of length delta M/X at -X and e^{-M} elsewhere. Then B = 0 and the theorem claims that alpha(D/R) f, i.e. the part of f that comes from J', is small on (-2R,2R). The phase derivative of the outer function on J' is >= 4M/(pi abs(J')), so this part sits at x >= 2X/(pi^2 delta) >> X. Consistent, for every number of intervals.
* **Mass beyond R not small.** Theorem A does not claim that it is small, only that it can be removed; (1.2) shows how much is changed. In the example before, norm(f-F) is not small and all claims hold.
* **lambda very small.** lambda enters only through R lambda >= C_1 M^2. For fixed R the claim is void for small lambda, not false.
* **Theorem B with H for a sequence only.** kappa is fixed, f is fixed, E_j, Sigma_j, lambda_j, R_j may change with j; nothing is compared between different j. Correct.

## 3. The three points that decide the validity (own derivation)

1. *B is analytic in each variable, with the other one real.* B(r,s) = int chi(x/r) f(x) int conj f(y) s psi^v(s(y-x)) dy dx = int psi(xi/s) conj f^(xi) int r chi^(r(xi-eta)) f^(eta) d eta d xi (Parseval, product -> convolution). First form, r fixed: only the diagonal blocks J_n x J_n survive for real s >= R, each block is entire in s with growth exp(2 pi 4 abs(s) abs(J_n)). Second form, s fixed: the same in r. No relation between J_n and J'_n is needed, and chi, psi need not be analytic.
2. *One polynomial for all scales.* On [rho,4 rho]^2, B = P_rho up to 20 e^{M/16-0.9M}, P_rho of degree < k = [M/100] in r and in s. P_rho - P_{2 rho} is small on [2 rho, 4 rho]^2; Lagrange interpolation at nodes in [2 rho,4 rho] costs 16^k per variable on all of [0,4 rho], because abs(z - t_j) <= 4 rho there. So the cost does not grow with the distance to the inner scale, and sum over at most e^{M/4}+1 scales is harmless. As f, f^ are in L^2, one of these scales has norm product <= 6 e^{-M/4}; so P is small there, hence everywhere inside.
3. *From large to small frequencies.* sum_n abs((f 1_{J_n})^(xi))^2 is entire in xi of type <= 8 pi delta M/r; its averages over [-2s,-s/2], s in [r,4r], are small; moments of a positive window are >= 2^{-l} mu_0, so all Taylor coefficients are small and the function is small for abs(xi) <= 20 r, positive frequencies included. The factor 1/r makes the sum over r = 2^i R converge; exact orthogonality (compactly supported k^v) removes the cross terms at low frequencies.

I found no error in these steps.

## 4. Issues

| no. | place | issue | kind |
|---|---|---|---|
| I1 | end of the paragraph after Theorem A: "By dilation the two gaps may be lambda_1 for E and lambda_2 for Sigma" | inaccurate. The dilation g(x) = t^{1/2} f(tx), t^2 = lambda_1/lambda_2, makes both gaps (lambda_1 lambda_2)^{1/2}, but it changes the conditions on the lengths. **Fix:** "The gaps may be lambda_1 (for E) and lambda_2 (for Sigma): Theorem A holds with lambda = min(lambda_1,lambda_2,1). By dilation there is also a version with lambda = (lambda_1 lambda_2)^{1/2} <= 1, if the lengths satisfy abs(J_n) abs(x) <= delta M lambda_1/lambda_2 and abs(J'_n) abs(xi) <= delta M lambda_2/lambda_1, for x < -(lambda_1/lambda_2)^{1/2} R/64 and xi < -(lambda_2/lambda_1)^{1/2} R/64." | to be fixed (remark, not used) |
| I2 | "Pieces that are closer to each other than delta M/abs(x) may be put into one interval" | false for long chains of pieces: the union can become longer than delta M/abs(x). **Fix:** "Clusters whose convex hull is shorter than delta M/abs(x) may be replaced by their hull." | to be fixed (remark) |
| I3 | "at most of the scales", "at almost all scales" (Sections 1 and 9) | not proved. What follows from Theorem B for f not 0 is only: for every large M with (1.3) and every admissible lambda, R there is *at least one* piece (or pair of pieces) of E or Sigma beyond R/64 that violates the hypothesis. (The same proof works for R_j <= exp(M_j^t), 0 < t < 1, if the right side of (1.3) is M^{1-t}/log^5 M; so for f with (1+abs(E))(1+abs(Sigma)) <= M^{1-t}/log^5 M there is a violation beyond exp(M^t).) **Fix:** replace both phrases by "at some scale beyond M^kappa", or mark them [heuristic]. | to be fixed (interpretation) |
| I4 | example in Section 1 | E must be intersected with R_-; lambda = 1/2, R = 2 C_1 M^2, kappa = 3; then abs(E cap (-2R,0)) <= C q log M and (1.3) holds with M/log^6 M | cosmetic |
| I5 | Section 10, point 6 | correct; stronger and simpler with the fixed function f_b of Section 2 above | cosmetic |
| I6 | status of the quoted Theorem 1 | the audit file of `one-sided-distribution-3` is not in that folder of the repository (only in the exchange folder); add the reference | cosmetic |

No fatal issue; no issue inside a proof.

## 5. Final paragraphs

**(1) What the theorems say for the sheet.** For f not 0 let E_M, Sigma_M be exceptional sets at the level e^{-M}. Theorem B: if (for a sequence of M) both sets consist, beyond M^kappa, of intervals of length <= delta M/abs(x) with mutual distances >= M^{-C}, then (1+abs(E_M cap (-2R,0)))(1+abs(Sigma_M cap (-2R,0))) >= M/log^5 M. For such f this is question (a) up to logarithms, and it gives (c) for all p, q with 1/p+1/q < 1. It is a conditional result: the hypothesis is on the *shape* of the sets, and the sheet's questions (a), (b), (c) assume nothing about the shape. (a), (b), (c) stay open; the unconditional bound remains c log^2 M.

**(2) The two remaining cases.** (These are my own remarks, sketches, not audited by anybody.)
* *The gap condition can be weakened to: distance of J_n and J_n' >= C M/abs(x), at all scales, without lambda.* (i) Lemma 1, Proposition 3 and Lemma 4 use real s of order r only, so a gap C_Q M^2/abs(x) is enough there. (ii) At low frequencies one uses Lemma 6 at the scale r_i itself (L = 2r_i, b = r_i), and orthogonality between different scales with b = R; then one needs that the bounds are summable over i. For this replace B by B(r,s)/(rs): g_r(s)/s and h_s(r)/r are entire too, the error at the scale rho_i is eta_i/rho_i^2 with eta_i <= C e^{-0.8M} (local mass of f, f^ at rho_i) + summable terms, and at infinity B/(rs) -> 0 trivially (no pigeonhole). This gives abs(B) at rho_l <= C e^{M/8} sum_{i>=l} 4^{l-i} eta_i, which is summable over l. (iii) M^2 becomes M if the windows depend on M (convolution of about M indicator functions: compact support, transform <= (CN/abs(u))^N, N = C'M). So clusters remain only for gaps between delta M/abs(x) and C M/abs(x), a window of constant ratio. In this window there is no hope for a soft argument, because of f_b above: the constant matters.
* *Wide pieces.* Proposition 3 does not really need that *all* pieces are short. Take windows of a fixed length h (h lambda >= Q) around points x_0, xi_0. If the total length of the intervals in each dyadic block beyond R is <= c delta lambda/M, the windows that meet a piece longer than delta M/rho have density <= 1/10; choose the nodes among the good windows and use Remez' inequality in the telescoping: the content of a box vanishes if x_0 *or* xi_0 is good. In a box with two bad windows only wide x wide cells remain, and there the operator norm of 1_{E*} F^{-1} 1_{Sigma*} is <= (abs(E*) abs(Sigma*))^{1/2} < 1/2. So for r of order s no content survives, whatever the lengths are. What this does not give is Lemma 4 for wide pieces: a piece of length l M/r, l >> 1, may carry frequencies about r/l although it has none about r. So the open point is the region r >> s (and s >> r), and the dyadic blocks with mass >= c, which can separate light ranges; at each of them the present method loses a constant fraction of the level.
* *Counterexamples.* f_b shows that chains over all scales exist as soon as lengths >= M/(pi abs(x)) are allowed, but with abs(E) abs(Sigma) of order M^4 (M^2 for one scale). I found no construction with abs(E) abs(Sigma) << M.

**(3) Novelty, credit.** Short search on 30 December 2026: no quantitative theorem for two half-lines was found (Malman, arXiv:2310.20188, has one decay condition; Kulikov-Nazarov-Sodin, arXiv:2306.14013, quote only the finite-measure theorem). The idea "content form B(r,s), separately analytic, one polynomial for all scales" seems new here; it is a quantitative relative of the rigidity of crystalline measures (Lev-Olevskii 2015, 2017; a preprint of November 2026, hexagonmath.org/2611.00744, treats exact point measures with finite density on half-lines, not checked by me). The question of critical dense chains is due to constructor B of `one-sided-distribution-4B`, as stated. New as far as I can tell.

Report closed: see the time stamp of the file. Not checked: the proof of Theorem 1 of `one-sided-distribution-3` itself and N134 (audited elsewhere).
