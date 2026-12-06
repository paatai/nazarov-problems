# Paper audit 1 — `paper/nodal-concentration/main.tex` / `main.pdf` (independent referee report)

Status: FINAL. Auditor: paper auditor 1 (independent; no other paper audit read). Version audited: `main.tex` of 2026-12-06 23:07 (77 419 bytes),
`main.pdf` (18 pp.). Verification record consulted: `targets/nodal-concentration/AUDIT.md`.

## Summary

The paper claims: (Theorem 1.1) for every integer m >= 3,
P{|N(f_n)/n^2 - a_n| > eps} <= C'_m exp(-c_m eps^{3+6/m} n / log^5(e/eps)) for all n >= 1, 0 < eps < 1, a_n any median; hence
Nazarov–Sodin's Theorem 1.1 holds with c(eps) = c_gamma eps^{3+gamma} for every gamma > 0 (power 15 reduced to 3 + gamma);
(Theorem 1.2) the absolute-constant version with rate eps^9/log^2(e/eps) and prefactor 16; (Corollary 1.3) Var N(f_n) <= C_gamma n^{10/3+gamma}.

I checked every lemma, proposition and proof line by line, recomputed all numerical constants by hand, compared the quotations with
the arXiv sources of NS09 (`data/src/P040/main.tex`) and NS10 (`data/src/P067/ICM2010-final.tex`), compiled the source in /tmp and
checked the metadata and the writing rule. **I found no mathematical error.** All issues below are wording, notation or citation
precision. The barrier at exponent 3 is correctly labelled heuristic, and no 'eps^{3+o(1)}' claim is made (Remark 1.3(b) explicitly
disclaims it).

## FINAL VERDICT: **PASS WITH MINOR REVISIONS**

## 1. Mathematical correctness (line by line)

- **Sec. 2.** Cap area sigma(D(x,r)) = sin^2(r/2) and (r/pi)^2 <= sigma <= r^2/4 (Jordan's inequality); #I <= 4 pi^2 n^2;
  M(r) = floor(pi^2 (r+1/2)^2) with M(1)=22, M(2)=61, M(4)=199, M(9)=890 (recomputed); (Hmink), (Hshift), (Hnorm) (Fubini),
  (sumH), (sumHdisjoint); (Ind) incl. E|grad f|^2 = n(n+1) via (1/2)Delta of sum Y_k^2; (smallvalues): P{|f(x)|<=A} <= sqrt(2/pi) A,
  P{|grad f| <= Bn} = 1 - e^{-B^2 n/(n+1)} (|grad f|^2 is exponential with mean n(n+1)); (Iso) with c_L = 1/2 incl. the three-case
  numerical verification of 1 - Phi(t - q_0) <= 2 e^{-t^2/4} (thresholds 2.303 < 2.31, 2e^{-0.980} = 0.7506 >= 3/4,
  1 - Phi(1.3) < 0.1, 2e^{-1.334} = 0.527); the 'distance not attained' remark; (GC). **Correct.**
- **Lemma 2.1** (submersion argument, dim Sigma = 2n; Jordan curves; N+1 <= n^2/c_FK). **Correct.**
- **Lemma 3.1 (local stability).** Flow of X = grad F/|grad F|^2 in V = W_Gamma ∩ {|F| < mu}; s_+ >= mu by the finite-length
  argument (q in V); Psi injective local diffeomorphism; image relatively closed in {|F|<mu}, hence equal to A_Gamma; disjointness;
  Step 3 (sign change, K_Gamma compact, clopen argument). **Correct.** Corollary 3.2 (local constancy of N, both directions). **Correct.**
- **Lemma 4.1** (injectivity of Gamma -> Omega(Gamma) via the O/I sides; uses r < pi so that S^2 \ D is connected). **Correct.**
- **Counting Lemma 4.2** (theta n^2 bad cells destroy <= C_N theta^{1/3} n^2 components): k >= n^2 case (1/c_FK <= C_N); long
  components <= C_1 n^2/(2s) (closed curve of diameter d has length >= 2d); short components in D(z,(s+2)/n), <= (s+2)^2/(4c_FK)
  each (also when (s+2)/n >= pi since pi^2 > 4); (s+2)^2 <= 9s^2; ks^2 = n^2/s = k^{1/3} n^{4/3}. **Correct.**
- **Bad-cells Lemma 4.3** ((MV) + (Hshift) with H^{(2)}, (sumH) with M(2)). **Correct.**
- **Proposition 5.1 (exceptional set; Lipschitz–Gauss concentration of the local amplitude replacing the delta^{-1/2} Hessian loss).**
  Re-derived: K_2^2 <= 64 log(e/delta'); tau^2 = c_2 c_3^2 delta^3/(432^2 C_0^2 K^4); Psi(u) = ||(H^{(2)}_u - K_2/2)_+|| is
  1-Lipschitz; Psi >= sqrt(delta') K_2/(2 pi) on E_A; H = ||T zeta|| with ||T||_op <= ||T||_HS <= 1;
  E(H-b)_+^2 <= 2 e^{-(b-1)^2/2} (via (a+t)^2 >= a^2 + t^2); E Psi <= sqrt2 e^{-5/4} delta' = 0.405 delta' <= sqrt(delta') K_2/(4 pi);
  exponent (2n+1) delta' K_2^2/(32 pi^2) >= c_2 delta n/(4 pi^2). Step 2: greedy selection, 9/n-separated centres, 7/n-separated
  critical points, maximizers 5/n-separated, |J_1| <= k_0 - 1 < delta' n^2. Step 3: |J_2| <= c_2 delta n^2/4; |J_3| >= c_2 delta n^2/2.
  Step 4: Taylor along the geodesic. Step 5: 2 eta <= lambda, B <= 2 lambda, A <= 3 eta + lambda^2/(2K) = lambda^2/K,
  AB^2 <= (2/9) c_3 delta s_0^2, so P(U) <= 2/9 < 3/4. **Correct.**
- **Lemma 6.1** (concentration from one-sided stability; both tails; the 4P(E) covers the case P(E) >= 1/4). **Correct.**
  **Lemma 6.2** (B = B_u ∪ B_g, |B| < theta n^2; W_Gamma ⊂ union of good cells; finiteness of I gives sup|g| < alpha). **Correct.**
- **Theorem 1.2** (theta = (eps/C_N)^3, C_N >= 9/2 so theta <= 1, delta <= 1/2; log(e/delta) <= (4 + 3 log C_N) L;
  rho^2 >= c eps^9/L^2; prefactor 4 + 4·3 = 16). **Correct.**
- **Lemma 6.3** (median -> a = lim E N/n^2; a_n in [0, 1/c_FK]; small n absorbed into C(eps)). **Correct**, see required change R1.
- **Lemma 7.1 (two constants / harmonic measure in a strip).** Poisson kernel of the strip {0 < Im < beta} (mass 1 - y/beta);
  boundary behaviour of h; Phragmen–Lindelof with w = Re cosh(pi(zeta - i beta/2)/(2 beta)) >= cosh(pi Re zeta/(2beta))/sqrt2;
  reflection to S_-; half-circle sub-mean value at phi_0 (phi_0 not in J since mu_J < mu); W >= 2 l s e^{-pi(D+l+s)/beta}/(pi beta^2);
  L_1 <= K L_2. **Correct.**
- **Zeros-on-a-circle Lemma 7.2 (Jensen + harmonic measure).** Cover by 2p+1 intervals; log(M/mu_j) <= (1+K_j) log(M/mu); Jensen on
  D(a_j, beta) ⊂ S_beta, each zero in D(a_j, 2l) contributes >= log(beta/(2l)) > 0. **Correct.**
- **Lemma 7.3** (|d_e P(x)| <= (3/(2t)) max |P|; integral of |e·nu| over the sphere = 2 pi t^2; iterated with radius t/k). **Correct.**
- **Constants (7.x).** Recomputed: q = 9e sinh(1.5)/57 = 0.91389; R_* = 100 arcsin(0.285) + 3 cosh 1.5 = 28.901 + 7.057 = 35.958;
  log C_M = 28.704 + 2.452 = 31.156; K_0..K_4 = 8.93, 38.5, 166.3, 717.2, 3095; C_J = 8051.7/0.76481 = 1.0528e4;
  C_J log C_M = 3.28e5. **All agree with the paper.**
- **Local Bezout Lemma 7.4.** Type (a)/(b) split ('meets the circle', so tangential lines are counted); X, Y decomposition and
  |X|^2 = 1 + sin^2 r sinh^2 y; angle(X, z) = arctan(cosh y tan r) <= r cosh y (concavity, slope sin r cos r <= r); exact Taylor
  expansion of the polynomial w -> P(X + wY) at w = i; Cauchy estimate with t = kappa/n and k^k/k! <= e^k; 3e|Y|n/(2 kappa) <= q < 1;
  homogeneity P(p') = |p'|^n u(p'/|p'|) with |p'| >= 1 - kappa/n > 0; (1 + kappa/n + 9 sinh^2 beta/(2n^2))^n <= exp(kappa + 9 sinh^2 beta/200);
  angle(p', X) <= arcsin(kappa/n); n arcsin(kappa/n) <= 100 arcsin(kappa/100) for n >= 100; radius R_* < 36; s_A > 0 by analyticity.
  **Correct.** Remark 7.5 values (beta = 0.02, kappa = 1: q = 0.245, R_* = 4.0023) **consistent**.
- **Small-ball Lemma 7.6 (annulus).** sin(d/2) = sin(5/(2n)) |sin((psi_j - psi_k)/2)|, n d -> |w_j - w_k|; Mehler–Heine
  (Szegő Thm 8.1.1) + continuity of J_0; positive definiteness via J_0(|w|) = (1/2pi) ∫ e^{i<w,omega>}, Jacobi–Anger (DLMF 10.12.1 with
  t = i e^{i theta} gives e^{iz cos theta} = sum i^l J_l(z) e^{il theta}), Parseval, 0 < J_l(5/2) <= (5/4)^l/l! (alternating series,
  ratio <= 25/32), Vandermonde on l = 1..m; det Sigma_n >= det Sigma_inf/2 for n >= n_m (non-effective); density bound. **Correct.**
  Remark 7.7 (circulant eigenvalues lambda_s = m sum_{l = s mod m} J_l^2; tail bound with constant 4; log C_m >= (1/4 - o(1)) m^2 log m). **Correct.**
- **Lévy/Gaussian-concentration Lemmas 7.8, 7.9.** E_small: Markov gives P(U) <= 1/2; perturbation count theta' n^2/2 via M(4) and
  H^{(4)}; s_A(v) < 2 eta on >= theta' n^2/2 cells. E_big: R = 38 = 36 + 1 + 1; Psi is R/2-Lipschitz; Psi >= K sqrt(theta')/(10 pi)
  (22 = M(1), 2 pi sqrt22 = 29.47 < 10 pi); E(H - K/2)_+^2 <= (R^2/2)(theta'/45)^2; 63.6 > 20 pi; exponent >= theta' n/(100 pi^2). **Correct.**
- **Multiplicity Proposition 7.10.** (i): tau_s^2 = theta^{3+6/m}(16 pi^2 C_m)^{-2/m}/(32 M_4 C_0^2). (ii): log(45/theta^3) <= 3.81 log(e/theta)
  (log 45 = 3.8067), K_3(theta^3) <= 38(1 + 2 sqrt 3.81) sqrt(log(e/theta)) = 186.4 sqrt(..) <= 187 sqrt(..); k_* <= C''_m log(e/theta);
  bad cells handled by Lemma 4.2 with k < 2 theta^3 n^2. **Correct.**
- **Theorem 1.1** (theta = eps/(AL), C^ML (2 + log A)/A <= 1; log(e/theta) <= (2 + log A) L; log(e/delta) <= (3 + log A) L;
  rho^2 >= c eps^3/L^5; delta^3/log^2(e/delta) >= eps^3/(8A^3(3 + log A)^2 L^5); theta^{3+6/m} >= eps^{3+6/m}/(AL)^5 since 3 + 6/m <= 5;
  prefactor 4 + 12 + 12 = 28; n < n_* absorbed in C'_m = max(28, e^{c_m n_*}), independent of eps since eps^{3+6/m}/L^5 <= 1;
  passage to gamma and, via Lemma 6.3, to a with c(eps) = c_m c'_gamma 2^{-3-gamma} eps^{3+gamma}). **Correct.**
- **Corollary 1.3** (q = 3 + 6/m + 9 gamma/4; log^5(e/eps) <= C eps^{-9 gamma/4}; tail for 1 <= eps <= 1/c_FK via the eps = 1/2 bound;
  Var N <= E(N - a_n n^2)^2; substitution eps = t n^{-1/q}; 4 - 2/q = 10/3 + 2(q-3)/(3q) <= 10/3 + gamma). **Correct.**
- **Median and passage to a:** handled correctly (Lemma 6.3); see R1 for the wording of Remark 1.3(c).

## 2. Quotations, locations, bibliography

- NS09 Theorem 1.1 and Remark 1.2 (Sharpness): **verbatim** against `data/src/P040/main.tex` lines 138–157 (incl. 'in Section 6',
  'c(eps) ≳ eps^{15}'). Numbering: NS09 numbers claims with the shared equation counter per section; Claim 2.2 (mean value),
  2.3 (length), 2.4 (area), 2.7 (reproducing kernel), 2.9 (Hilb), 2.11 (Lévy), 2.12 (independence), Claim 4.2 (annulus claim in a
  disk, `claim13a`), §§4.1–4.4 and §6 all **match**. Description of the three losses (R ≃ 1/eps, delta ≃ eps^3, rho^2 ≪ eps alpha^2 R^{-2},
  alpha ≪ delta^2, c ≃ eps^{15}) **matches** NS09 §§4.2–4.4. The page number 'p. 2 of the arXiv version' was not checked against the PDF.
- NS10: quote **verbatim** (ICM2010-final.tex lines 1510–1513); Theorem 5.7 = 7th theorem of Section 5 'Nodal portrait', §5.4
  'Rigorous results': **match**. Page 25 not checked.
- The formula c(eps) ≃ min(rho^2, tau^2) is in NS09 §4.4 (Tuning the parameters), not §4.1 (see R5).
- Iva26 is cited in the required form ('Curated by Paata Ivanisvili, ...'); its title matches `paper/nodal-variance/main.tex`.
- Standard references (Borell 1975, Sudakov–Tsirel'son 1974/1978, TIS 1976, Szegő Thm 8.1.1, DLMF 10.2.2/10.12.1, Bogomolny–Schmit 2002,
  NS10 ICM pages 1450–1484, NS20 J. Math. Phys. 61 (2020) 123302): consistent with my knowledge.
- NS20 §1 (`data/src/P127/variance-final-June2020.tex`, lines 170–175): 'n^sigma ≲ Var ≲ n^{4-sigma} ... The upper bound with
  sigma = 2/15 follows from the exponential concentration' — **matches** the paper's attribution.
- LP26: arXiv:2012.10302 §1.4.2 ('Random spherical harmonics on geodesic balls', Theorem 1.9 with eps^{16}; 'a simple union bound recovers
  Result 1.1 (with eps^{16} in the exponent instead of eps^{15})') — **matches**. Journal: Ann. Inst. Henri Poincaré Probab. Stat.,
  DOI 10.1214/25-AIHP1574 — consistent; volume/issue/pages not independently verified (O6).
- BMM25 and Roz17 journal data not independently verified (O6); Roz17 = IMRN 22 (2017) 6990–7027 is confirmed by the LP26 abstract.

## 3. Novelty
- Web search (2026-12-06: 'Nazarov Sodin nodal domains spherical harmonics exponential concentration improve power epsilon^15') returned
  NS10, LP26 (eps^{16}), Sodin's 2020 slides (eps^{15}, Var ≲ n^{4-2/15}) and surveys; **no improvement of the power 15 found**.
  Together with the project's literature record (`targets/nodal-concentration/audit_hostile.md` §6: NEW AS FAR AS WE CAN TELL), I rate
  Theorems 1.1, 1.2 and Corollary 1.3 **NEW AS FAR AS WE CAN TELL**. The paper's novelty paragraph (§1.4) is appropriately hedged.

## 4. Heuristic statements
- The barrier at 3 is labelled heuristic in the abstract, §1.5 and Remark 9.1 ('Heuristic; not a proof'). **OK.**
- No 'eps^{3+o(1)}' claim; Remark 1.3(b) and open question (2) explicitly disclaim it. The only 'o(1)' occurrences concern
  log C_m as m -> infinity. **OK.**
- The cap-construction heuristic in §9 ('that is, p_* >= 1/2') reads as an assertion; see R6.

## 5. Exposition, compilation, metadata, writing rule
- Compiled in /tmp/audit1 with pdflatex (3 passes): clean log (no warnings, no overfull boxes, no undefined references), **18 pages**.
- PDF metadata: Author 'Curated by Paata Ivanisvili'; Creator/Producer empty; title set. The shipped `main.pdf` has the same metadata and 18 pages.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation/e-mail. **OK.**
- Company/product names: only in the single final acknowledgment line (main.tex line 733). None in `code/` or elsewhere in `main.tex`. **OK.**

## Required changes (all minor)

- **R1 (Remark 1.3(c)).** Replace 'Passing to the limit a=lim_n E N(f_n)/n^2 of [NS09] costs only a factor 2 in eps (Lemma 6.3).' by
  'Passing to the limit a=lim_n E N(f_n)/n^2 of [NS09] costs a factor 2 in eps, and the prefactor then depends on eps (non-effectively,
  through the unknown rate of convergence of a_n to a), as is allowed in [NS09, Theorem 1.1] (Lemma 6.3).'
  Reason: as written, (a) and (c) together suggest an eps-independent prefactor also for a.
- **R2 (§1.3, item (b')).** The symbols C_m and c_m there clash with the small-ball constant C_m of Lemma 7.6 and with c_m of
  Theorem 1.1. Write 'Outside an event of probability at most 3e^{-c^{ML}_m theta^{3+6/m} n} this improves to
  C^{ML}_m theta log(e/theta) n^2 (Proposition 7.10).' (Same in the first sentence of Section 7 if desired: 'by C^{ML}_m theta log(e/theta) n^2'.)
- **R3 (proof of Corollary 1.3).** Rename the exponent q (it clashes with q = 9e sinh beta/(2 kappa) of (L7params)), e.g. to p_gamma.
- **R4 (proof of Lemma 7.1).** 'On the half-strip S_+={0<Im zeta<beta}' -> 'On the strip S_+={0<Im zeta<beta}'.
- **R5 (§1.3 (ii)).** '[NS09, §4.1]' -> '[NS09, §§4.1 and 4.4]' (the relation c(eps) ≃ min(rho^2, tau^2) is stated in §4.4).
- **R6 (§9, paragraph after Remark 9.1).** 'This suggests that c(eps) ≲ eps^{1/2}, that is, p_* >= 1/2. We have not verified this
  heuristic.' -> 'If this heuristic is correct, then c(eps) ≲ eps^{1/2}, which would give p_* >= 1/2; we have not verified it.'

## Optional suggestions

- O1. Notation overload: P (Legendre P_n, harmonic polynomial P_u, Poisson kernel P_y, point set P in Lemma 4.2), K (K = C_0 K_2,
  exponent K in Lemma 7.1, K = K_3 in Lemma 7.9, K_j, K_0(u;z)), eta (alpha_* in §5 and small-ball level in §7), L (Lipschitz constant in
  (GC) and log(e/eps)), A (constant A(m), the level A in Prop. 5.1, A_Gamma), c and D in Lemma 7.1 (interval centre/distance vs. constants/disks).
  Consider renaming a few (e.g. the point set in Lemma 4.2 to Q, the interval centre in Lemma 7.1 to b).
- O2. Lemma 7.1: on the vertical sides use cosh(pi X/(2 beta)) directly (the 'X-1' is unexplained slack).
- O3. Remark 1.3 / §9: one may add the rigorous lower bound p_* >= 0, which follows from NS09 Remark 1.2: P{N < kappa n^2} >= e^{-C(kappa) n}
  forces c(eps) <= C(kappa) for eps < a - kappa, so c(eps) cannot grow like eps^p with p < 0.
- O4. §1.3: after 'Hence rho^2 ≃ eps^3 alpha^2 ≃ eps^{15}' one may add that this is NS09's own optimisation in §4.4 (alpha ≃ eps^6, tau^2 ≃ eps^{15}).
- O5. Lemma 7.6: state explicitly that n_m is not effective in the lemma itself (it is said in Remark 1.3(a)).
- O6. Spot-check the volume/issue/pages of LP26 (AIHP 62 (2026) no. 3, 1926–1968; DOI 10.1214/25-AIHP1574 could be added) and BMM25
  (AIHP 61 (2025) no. 1, 713–745), and the page numbers 'p. 2' (NS09) and 'p. 25' (NS10) against the arXiv PDFs.

## Bottom line
No mathematical error found; Theorems 1.1, 1.2, Corollary 1.3 and all lemmas verified line by line, constants recomputed. Quotations
verbatim and correctly located; heuristics labelled; writing rule and metadata respected; clean 18-page compile.
**PASS WITH MINOR REVISIONS** (R1–R6, wording/notation/citation only).

## Re-review

Version re-reviewed: `main.tex` of 2026-12-06 23:24 (79 016 bytes), `main.pdf` (19 pp.), with `REVISIONS.md`. Method: word-level diff
against the exact copy audited above (77 419 bytes, kept in /tmp); every changed passage re-checked; fresh build in /tmp. (Numbering
correction to the report above: the remark on constants is **Remark 1.4** in the paper, not 1.3; R1 was applied to the right remark.)

### Required items R1–R6
- **R1** Remark 1.4(c): now says that the prefactor depends on eps (non-effectively, through the rate of convergence of a_n to a), as
  allowed in NS09 Theorem 1.1. Consistent with Lemma 6.3. **Done.**
- **R2** §1.3 (b′) and the opening of §7: now C^{ML}_m theta log(e/theta) n^2 and 3e^{-c^{ML}_m theta^{3+6/m} n}, with a pointer to
  Proposition 7.10. No leftover C_m/c_m in this role. **Done.**
- **R3** Proof of Corollary 1.3: q renamed p_gamma throughout (definition, both tail bounds, the substitution, the final display); the algebra
  4 - 2/p_gamma = 10/3 + 2(p_gamma - 3)/(3 p_gamma) <= 10/3 + gamma is unchanged and correct. **Done.**
- **R4** Lemma 7.1: 'strip'. **Done.**  **R5** '[NS09, §§4.1 and 4.4]'. **Done.**
- **R6** §9: 'If this heuristic is correct, then c(eps) ≲ eps^{1/2}, which would give p_* >= 1/2; we have not verified it.' **Done.**

### Other changed passages (all checked; no new error)
- **Rigorous p_* >= 0 (§9).** For ε < a − κ, {N < κn^2} ⊂ {|N/n^2 − a| > ε}, so e^{−C(κ)n} <= C(ε)e^{−c(ε)n} for all large n, hence
  c(ε) <= C(κ). A bound c(ε) >= c_0 ε^p with p < 0 would make c unbounded as ε → 0. So p_* >= 0. **Correct** (κ < a is implicit in
  'fixed small κ'). 'Rigorously we only know' is accurate as far as I know: with an arbitrary prefactor C(ε), the variance bounds of NS20
  give no lower bound on p_*.
- **Power log^{3+6/m} (end of the first paragraph of the proof of Theorem 1.1, and new Remark 1.4(d)).** The multiplicity exponent is
  already theta^{3+6/m} = eps^{3+6/m}/(AL)^{3+6/m}. For the other two exponents, eps^3/L^5 >= c'_m eps^{3+6/m}/L^{3+6/m} holds because
  eps^{6/m} L^{2-6/m} is bounded on (0,1) (2 − 6/m >= 0 for m >= 3). Small n are absorbed in the same way, since
  eps^{3+6/m}/L^{3+6/m} <= 1. **Correct.** Theorem 1.1, the abstract and Table 1 still state log^5, which is consistent with (d).
- **cosh(πX/(2β)) in Lemma 7.1.** The points of the open vertical sides are interior points of S_+. There v <= log M (v is upper
  semicontinuous), h >= log mu_J and w >= cosh(πX/(2β))/sqrt2, so limsup(v − h − tw) < 0 for large X. The corners (±X, 0) and (±X, β) lie
  on the boundary lines, where the stated boundary behaviour gives upper limits <= 0, so '(corners included)' is right. (For large X,
  (±X, 0) is not in J.) **Correct**, and cleaner than before.
- **Table 2 caption.** 'All 26 disks with s_A <= 0.4 at n = 40 come from a single sample.' Checked against `code/multiplicity_n40.txt`:
  P(s_A <= 0.4) = 6.466e-05 corresponds to 26 disks. The per-sample minima of s_A are >= 0.4307 except for one sample, whose minimum is
  0.2500. **Correct.**
- **Remark 1.4(a).** c_m is explicit and only C'_m depends on n_m. I re-traced the proof: c^{ML}_m, A(m), C''_m, C_N, c_4, c_5 involve only
  C_m, C_0, C_1, c_FK, C_B, C_J and absolute numbers, while n_* enters only C'_m = max(28, e^{c_m n_*}). **Correct.**
- **§1.2 on n^{4−2/15}.** Now 'recorded in [NS20, §1]; that bound follows from the proof of [NS09], which gives c(ε) ≳ ε^{15} with a
  prefactor independent of ε for the concentration around the median.' This agrees with NS20 lines 170–175. In NS09 the exceptional set has
  probability <= 2e^{−cτ^2 n} + e^{−cn}, and the only ε-dependent prefactor comes from the 'for large n' step in §4.1, which can be removed
  trivially (as in Lemma 6.1: if P(E) >= 1/4, the bound is trivial). **Accurate.** (Optional: add 'after the trivial modification for
  small n, cf. Lemma 6.1'.)
- **§1.3:** 'this is the outcome of the optimisation in [NS09, §4.4]'. Matches NS09 §4.4 (tau^2 = m ≃ eps^{15}, alpha ≃ eps^6). **Correct.**
- **Notation (O1).** The point set of Lemma 4.2 is now Q (also in the proof of Theorem 1.2; no stale P left). In Lemma 7.1 the interval is
  J = [b − l, b + l] and the distance is d_0. Lemma 7.2 now uses b = φ_0 + 2jl and d_0 = 2|j|l, which gives K = K_j exactly. The
  dummy inequality is now cosh(πx/β) − cos(πy/β) <= 2e^{π|x|/β}. All consistent, with no stale D/c. (Optional, cosmetic: in that
  inequality the letter x is then applied at x − Re ζ; 'for real t' would avoid reusing x.)
- **Lemma 7.6:** the sentence that n_m is not explicit is correct.

### Build, metadata, writing rule
- Fresh pdflatex build in /tmp (3 passes): **clean log** (no errors, warnings, overfull/underfull boxes or undefined references),
  **19 pages**. Page 19 holds the last two references. The shipped `main.pdf` is text-identical to the fresh build (pdftotext diff empty).
- PDF metadata: Author 'Curated by Paata Ivanisvili'; Creator and Producer empty; title set. `\author` unchanged and correct.
- Company/product names: only in the single final acknowledgment line (main.tex line 735); none elsewhere in `main.tex`, `code/`,
  `REVISIONS.md` or `STATUS.md`.

### Final verdict (re-review): **PASS**
All six required changes were made as specified. The optional additions are mathematically correct, and the revision introduces no new
error. The two remaining remarks (the §1.2 parenthetical and the dummy variable in Lemma 7.1) are optional and cosmetic.
