Curated by Paata Ivanisvili

# N133 (quantitative Zygmund theorem, β* = 1): hostile audit of Theorem B, constructor A

- Target: `targets/zygmund-exponent-7/constructor_A.md`, md5 4e0b47828af73574977476dee73b75b1; Part III (III.0–III.8) and Section 4 (necessity of nρ).
- Started: Tue Dec 29 20:13 PST 2026.
- Status: FINAL (Tue Dec 29 08:37:48 PM PST 2026). Three passes; reports of other auditors, theorem_LF1_B.md and blind files were not opened.

## 1. Verdict table

| Claim | Verdict |
|---|---|
| **Theorem B, upper bound** (= Theorem L1, III.0–III.7): sup_W\|p\| ≤ exp{C(nρ+1)log^{17}(en)} sup_{5W∖H}\|p\|, C absolute | **VALID** |
| Lemma 2 (two-sided extension), Lemma 3 (linear Remez lemma for a solid exceptional set) | **VALID** |
| Lemma 6 (few clusters, small density) | **VALID** (uses Nazarov's uncertainty principle on ℝ, quoted correctly) |
| Lemma 7 (typical point), Lemma 8 (growth function) | **VALID** |
| Proposition 9 (steep steps), Lemma 10 (small to large), Lemma 11 and the count of flat steps | **VALID** |
| **Theorem B, the term nρ is necessary** (Section 4) | **VALID** |
| Theorem L1 gives an admissible F in the sense of (LF') (what Part I needs) | **VALID** |
| Part I (reduction), Theorem A, Corollary D | not my task (separate auditor). I read them once completely after finishing my part and re-derived every estimate: no error found, see Section 7. The computation "Theorem R + L1 ⟹ exponent 1, power 20" is correct |

Issues: six, all cosmetic or credit (Section 3). The constant C is absolute; it is effective (no compactness argument is used), but not computed.

## 2. Table: step – what I checked – result
(by hand, line by line; confirmed in the second and third pass)

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | dim A ≥ P+1−q, at most 2q indices with small diagonal entry, b_k: Σ\|b_k\|² = (1−t)/t ≤ 1, density of x_k−x_0 ≤ 1/l | correct |
| Lemma 2 | \|c\| ≥ 2^{-m}; v = Q_+(S)u from the left end, kernel of 1/Q_- = complete symmetric polynomials of the small zeros; then u from the right end with 1/Q_+; index ranges [0,D−m+b], [0,D] | correct |
| Lemma 3 | choice of (a,b), trace bound, m = m_1+1, step s = w/(4m), the m points on each side, integration of G over y, final Nikolskii step | correct |
| Lemma 4 | (PL) with type 2πΔ, \|t−ξ\| ≥ \|t−y_0\|/2, integral ≤ C/rr | correct |
| Lemma 5 | symbol 1 on γ, 0 at distance > ξ_i; tail against (4); Gevrey cut-off with compact support exists (Ingham) | correct |
| Lemma 6 | η_m, η', spectrum ≤ 11N_0m/w, three regions, (UP), Nikolskii at the scale w/4 | correct |
| Lemma 7 | (T1) maximal function; (T2) at most nJ(J+2) triples (k,j,γ), n²+1 values of D, measure ≤ Cn^{-6} each; (T3) laminar family, ≤ 2n sets | correct |
| Growth function, Lemma 8 | R by doubling, rising sun, sum over k | correct |
| Prop. 9, Step 1 | u_k > 0, so sup_{I^{(0)}}\|p\| = e^{u}; ratios of M_0 ≤ … ≤ M_{J−1} ≤ n, J−1 ≥ log n; τ' ≤ X/3 | correct |
| Prop. 9, Step 2 | (T3) excludes γ ∈ P_{k−2}; D ≤ n²; (8): exponent ≤ u−3X; 6Dℓ ≤ X/12+μℓ; 5/84 > 1/17 | correct |
| Prop. 9, Step 3 | all hypotheses of Lemma 6 (R_1, κ', length of the finer classes ≤ ne^{−h/2}/w, (i) off H, (ii) also at points of H, (iii)); k = 0 near R^+ | correct |
| Prop. 9, Step 4 | components of G ≥ w/8, Bad by Fubini and (T1), Cases A, B, order c_2 before K_1 irrelevant (C independent of both) | correct |
| Lemma 10 | doubling along k ≡ const mod J+2 | correct |
| Lemma 11, III.7 | few active classes ⇒ large step; termination; gaps counted ≤ 4 times; absorption of 20K_1L/ℓ | correct |
| Section 4, necessity of nρ | Chebyshev polynomial of 2y²−a²−b² | correct |

## 3. Issues
- **I1 (cosmetic).** Lemma 5 uses θ with support in [−½,½] and |θ̂(t)| ≤ Ce^{−3|t|^{1/2}} "(Gevrey class)". Add the construction: θ = infinite convolution of (2a_j)^{-1}χ_{[−a_j,a_j]}, a_j = 2(j+4)^{−2}, Σ_{j≥1}a_j ≤ ½. Then |θ̂(t)| ≤ Π_j min(1,1/(2πa_j|t|)) ≤ C|t|^{C}e^{−2(4π|t|)^{1/2}} ≤ C'e^{−3|t|^{1/2}} (since 2(4π)^{1/2} > 7).
- **I2 (cosmetic).** Lemma 7, (T2): the bound |Z| ≤ 1580n^{−6}w_k is for one interval I; say that the sum over the ≤ 2+1/w_k intervals of G_k gives ≤ 5000n^{−6} for each (k,j,γ,D).
- **I3 (cosmetic).** III.2: say that p may have fewer than n different frequencies (all counts only use "≤ n"), and that for ρ = 0 one may take ρ' = 1/n.
- **I4 (credit).** Section 6 should cite P. Borwein, T. Erdélyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. 316 (2000), 39–60: for real exponents (e^{λt}, λ ∈ ℝ, real coefficients) exp(c₁ns) ≤ sup|f(0)| ≤ exp(c₂ns) if |f| ≤ 1 on [−1,1] off a set of measure s; sharper form exp(c min{ns,(ns)²}) in T. Erdélyi, *Inequalities for exponential sums* (arXiv:1602.02315). This is Theorem B for the other half of the exponential systems, without logarithms. It does not contain Theorem B.
- **I5 (cosmetic).** Section 4: for nρ ≤ 1 the lower bound ½e^{cnρ} is trivial (the Chebyshev example gives 1+c(nρ)²); "the term nρ is necessary" is meant for nρ → ∞. One may take c = 0.3.
- **I6 (cosmetic).** Give the theorem number of (UP) in [N93]. (The statement is quoted correctly: compare the review of [N93], where it is stated for arbitrary E, Σ with exp(A m(E)m(Σ)).)

No fatal issue; nothing that touches the logic.

## 4. Decisive points, own derivations

**4.1 Lemma 3 is linear in q (trace bound, relation, grid).** I = [0,1], V the solid set, V' its w/2-neighbourhood. On the window (a,b) the space V_q has the reproducing kernel 𝒦(y,y) ≤ Cq/min(y−a,b−y) (Lemma 1). a, b are chosen so that ∫_{V'}(|y−a|^{-1}+|y−b|^{-1})dy ≤ CvΛ/κ (mean value over sets of measure ≥ κ/4, using dist(a,V') ≥ w/2). So tr(Πχ_{V'}Π) = ∫_{V'}𝒦(y,y)dy ≤ CqvΛ/κ, and at most m_1 ≤ 4·trace directions have more than ¼ of their mass on V'. The translates P(·+ks), 0 ≤ k ≤ m_1+1, all lie in V_q (translation invariance), so ONE unit vector (a_k), independent of the point y, makes g = Σa_kP(·+ks) orthogonal to these directions. Off V' all arguments y+ks are outside V (ks ≤ w/4), so |g| ≤ (m+1)^{1/2} there and ∫_a^b|g|² ≤ (4/3)(m+1).
 *Grid:* for y ∈ V the progression y+is, i ∈ ℤ, has exactly m points in (α−ms,α] and in [ω,ω+ms), and there |P| ≤ 1, because the components of I∖V are ≥ w long and ms = w/4. Lemma 2 needs only these 2m values and the values of g on the progression; no condition on the relation (zeros on the unit circle are allowed). The progression depends on y; this is harmless, since the bound is integrated: ∫_V Σ_i|g(y+is)|dy ≤ (2/s+1)∫_a^b|g|. Loss per direction: (C/w)^2, i.e. 2Λ. Result: log|P| ≤ C(m+1)Λ+C log(eq), m ≤ 1+CqvΛ/κ. **Correct.** I checked Lemma 2 again with zeros on the circle: kernel of 1/Q_- is the complete symmetric polynomial of the zeros with |z| ≤ 1, that of 1/Q_+ of the inverse zeros; both are ≤ binom(D+m,m).

**4.2 The typical point.** (T1)–(T3) do not contain R, θ_k, U; so x is chosen first, then R = R(x), then U and θ_k: no circle. Number of conditions: (T3) for ≤ 2n different classes (laminar family; for a class only its first level i matters, since w_{i+2} decreases); (T2) for ≤ nJ(J+2)+2nJ triples and ≤ n²+1 degrees D, because a class γ ∈ P_{k+j}∖P_{k−2} contains a gap with index in [k−1,k+j] and is determined by (k,j) and that gap. So only finitely many conditions occur for infinitely many k, with total exceptional measure ≤ ¼+1/n+C/n²+1/20 < 1. For D > 0 the function q contains the Taylor polynomial at the centre y_I of a grid interval, not at x; so it is a fixed function when (TN) is applied. **Correct.**

**4.3 The steep step (Prop. 9), derived again.** Let X = u_k−u_{k+1}, u = u_k, del = X/4J. Every class γ of P_{k+j}, j ≥ 2, has gaps > ξ_{k+j} ≥ n⁴/r_{k+1} around it, so it can be cut out of p on [x±r_{k+1}]: |P_γ(x)| ≤ C ℓ e^{u−X}. A class is *relevant* at (position i, level τ_i) if sup_{I^{(i)}}|P_γ| ≥ e^{u−τ_i}.
 (a) *Pigeonhole.* A relevant class of level i contains a relevant class of level i+1 (P_{k+J−i} is a union of ≤ n classes of P_{k+J−i−1}; loss log n ≤ del; I^{(i)} ⊂ I^{(i+1)}), different classes contain different ones; the numbers M_0 ≤ … ≤ M_{J−1} ≤ n give one i with M' ≤ eM. The levels stay ≤ X/3. **ok**
 (b) *Rank.* A relevant γ is large somewhere on 5I and ≤ Cℓe^{u−X} at x. By (T3) γ ∉ P_{k−2}. Replace its largest part β_0 ∈ P_{k−2} by e(λ_{β_0}y)·T_D: on 5I the error is ≤ Cℓ e^{u+3hΓ}(3ne^{−h})^D (P_{β_0} is cut out of p on [x±w_{k−2}], growth (5) over ≤ 9h/4 units). D of (7) makes it smaller than e^{u−X}n^{−6(μ+D)}. (T2) for the space of rank μ+D: X−τ ≤ 6(μ+D)ℓ+Cℓ. As Γ ≤ X/(K_1ℓ²) and h = ℓ⁴, 6Dℓ ≤ X/12+μℓ, so μ ≥ X/(17ℓ). For k ≤ 1 no replacement is made (D = 0, μ = #γ). **ok**
 (c) *Good windows.* z is good if H has density ≤ d_0 = del/(4C_5M'm) in [z±w], w = w_{k+j}, m = C_8X. The M' finer classes have length ≤ ne^{−h/2}/w < 1/w, the sum Q of them satisfies |Q| ≤ 1+ne^{u−τ'} off H, and |Q(y)| ≤ n²e^{U(θ')} everywhere in [x±R_1] (also at points of H, because U is a supremum over full intervals), which is ≤ e^{a+m/2}(|y−z|/w)^m since U grows at most by Γ ≤ 3X per unit of log-scale. So (UP) can be used with |S| ≤ 2d_0w, |Σ| ≤ 11M'm/w: exponent C d_0M'm = del/4. Off [x±R_1] the factor η' (order C n) beats (4); here R^+ and L^+ ≤ 2L are needed only for k = 0. So |p| ≤ e^{u−τ−del/2} on [z±w/4], and every coarser class γ ∈ P_{k+j} can be cut out there (w ξ_{k+j} = e^{h/2}). **ok**
 (d) *One class.* The bad z have measure ≤ C_7ρ·1.2r_k/d_0, relative measure v ≤ CℓρM+e^{−h} by (T1). Take γ_0 relevant with the smallest μ; Mμ ≤ Σ_k because the relevant γ are different members of P_{k+j}. If v ≥ c_2ℓ^{−13}, then 1/M ≤ Cℓ^{14}ρ' and (b) gives X ≤ 17ℓμ ≤ Cℓ^{15}ρ'Σ_k. If v is smaller, Lemma 3 (rank μ+D, Λ ≤ 3ℓ⁵, κ = c/ℓ²) gives del/4 ≤ Cℓ⁵+Cℓ^{12}(μ+D)v, i.e. X ≤ Cℓ^{13}(2μ+X)v after X ≥ K_1²ℓ⁶ and D ≤ μ+X; c_2 absorbs X; so X ≤ Cℓ^{13}μ·Cℓρ'M ≤ Cℓ^{14}ρ'Σ_k. The constants C do not depend on K_1, c_2, c_3. **ok**

**4.4 Flat steps and the count.** If fewer than N_1 = c_3/(ρ'h) classes of P_{k−2} reach e^{u_k−2D_k} on [x±r_k], Lemma 6 with z = x, w = r_k (density ≤ C_7ρ/2 by (T1), growth exponent m = 8hD_k because classes of P_{k−2} are visible only on windows r = n⁴/ξ_{k−2} ≤ e^{2h}r_k) gives exponent Cρ·N_1·hD_k ≤ D_k/4, so u drops by 1.5D_k, a contradiction. By (T3) these ≥ N_1 classes are large at x itself; as long as fewer than N_1/8 gaps have been used, ¾N_1 of them are still classes, and one of them keeps u_{k'} ≥ u_k−3D_k. So a loss of 3D_k costs N_1/8 gaps, each gap is used ≤ 4 times: ≤ C(ρ'hn+1) flat states. ΣD_k ≤ #S_2(K_1²ℓ⁶+3K_1ℓ²)+20K_1ℓ³L/h; the last term is 20K_1L/ℓ ≤ L/32. **ok**

**4.5 Lemma 10 and end effects.** λ is counted at k only if its class in P_{k−2} is not the largest part of γ ∋ λ, γ ∈ P_{k+j(k)}; then #γ ≥ 2#β(λ). Along k ≡ const mod (J+2) the class of λ doubles each time: ≤ log₂n times. For k = 0, 1 the price is n each, once. *Last scales:* if all frequencies are in one class of P_{k−2}, (T3) gives u_k ≤ log 2, and the procedure stops. *Gaps ≤ ξ_0 or 0 (confluent):* such frequencies are always in one class; they enter only through #γ and through T_D; nothing divides by a gap. *n < n_0:* T ≤ 6n_0. *ρn < 1:* ρ' = 1/n, N = 1; the bound is exp(C log^{17}(en)); (T1) with ρ ≤ ρ' is enough. **ok**

## 5. Numerical attempts to break the theorem
- *Lemma 2* (`check2_lemma2_lemma3.py`): exact maximum of |u(i)| by linear programming, m ≤ 6, D ≤ 60m, zeros of the relation inside, outside, on and near the unit circle (also clustered at 1): always ≤ (0.47 D/m)^{2m}·D, and the exponent 2m is not reached (m would do in the tests). No counterexample.
- *Lemma 3* (same file): polynomials, arithmetic progressions, clustered spectra, q ≤ 32; V = one interval, periodic holes, two scales, Cantor dust, |V| = 0.02 and 0.08: log of the best L² constant ≤ 1.1·q|V|, at most 1.4 % of the bound of the lemma. No counterexample.
- *Parameters* (`check3_parameters.py`): 4 million random tests of all comparisons in Prop. 9, Lemma 11 and III.7 in logarithmic scale (all C_i = 50, K_1 = 10⁴, X, Γ, μ, D, s, k, j over their whole ranges): no failure.
- *Theorem B, structured data* (`attack1_structured.py`, `results_attack.txt`): spectra: arithmetic progressions, confluent (polynomials), two and three scales, unions of clusters at 3–4 scales, geometric; start sets H: interval, periodic holes, holes at four scales, Cantor dust, random; H improved by alternating maximisation. n = 9…64, ρ = 0.01…0.1: log K₂ ≤ 1.2·nρ+0.1 in all cases (L² constants); log K_sup ≤ 1.02·nρ for nρ ≥ 1 and ≤ 0.5 for nρ < 1. The multi-scale spectra are always worse than one arithmetic progression.
- *Spectrum optimised too* (`attack2_optimise_spectrum.py`, about 5000 steps per run, n = 12, 16, 20): log K₂ ≤ 1.54·nρ, log K_sup ≤ 1.12·nρ; the best spectra are perturbed arithmetic progressions with step ≈ 0.3, started also from multi-scale spectra.
- *Products over scales* (by hand): p = Πq(N_ix), s factors with m terms each, removed density ρ/s per factor: log(loss) ≤ C·s·min(mρ/s,(mρ/s)²) ≤ Cmρ, but n = m^s; so products are far from extremal. *Cantor dust with polynomials:* loss ≤ e^{Cnρ} by Remez.
So nothing suggests even a logarithmic loss; the bound of Theorem B is not contradicted anywhere.

## 6. Does Theorem B do what is needed? Novelty and credit
(1) *Bearing on the sheet.* The printed question asks for β*, in particular whether β* = 1. Theorem B gives F(n,ρ) = C(nρ+1)log^{17}(en), nondecreasing in n and ρ, with sup_W in place of the mean over W, for all bounded W, all measurable H ⊂ 5W, |H| ≤ ρ|5W|, ρ ≤ 1/100: exactly the hypothesis of Theorem R. With n = R/μ(E), 1/ρ ≤ 2K₂n: F([32n],3ρ)/ρ ≤ Cn log^{17}(2en), so log C(E,Λ) ≤ Cn log^{20}(2en). So, if Part I is right, the printed question is answered completely: β* = 1 (the lower bound is Mandelbrojt's theorem, as quoted in the source). Open: the logarithms (my experiments suggest that Theorem B holds without them), the end point s = 1 in Corollary D.

(2) *Novelty.* Search of 29 December 2026 (web, arXiv; four queries: Turán–Nazarov inequality with a small removed set, real frequencies, Remez-type inequalities for exponential sums, quantitative Zygmund theorem): no result that contains Theorem B or Theorem A. Nearest: Nazarov 2000 (whole circle, integer frequencies, no logarithm); Borwein–Erdélyi 2000 (real exponents, no logarithm; to be added, I4); arXiv:2606.24823 (new proof of the measurable Turán–Nazarov inequality, loss (C|I|/|E|)^{n−1}); Saucedo–Tikhonov arXiv:2603.21950 (Logvinenko–Sereda for lacunary spectra, no dependence on the measure). (TN) and (UP) are quoted correctly from Nazarov 1993.

## 7. Extra: one complete reading of Part I and Corollary D (not a replacement for the separate audit)
| Step | What I re-derived | Result |
|---|---|---|
| (E), Prop. S ⟹ Theorem R | Hilbert–Schmidt norm ≤ (R\|E'\|)^{1/2}; n_j ≤ 2n; Σc_j ≤ 2 log(2/μ); C(E,Λ) ≤ (4/μ)e^{2Σg_j} | correct |
| Terminal case, r(z), σ | \|H\| + (R\|H\|)^{1/2} ≤ 2^{−15}+2^{−7.5} | correct |
| Lemma A | 2Mε ≤ 1/16, 4Mε ≤ 1/8; codimension ≤ 16n, at most 32n ≤ M/16 unselected indices; exchangeability; 4M+16M | correct |
| Lemma B | \|E''\| ≥ (15/16)\|N\|; dim V ≤ [16n]; D_{m+1} ≤ (m+1)κ₁² max D_m; Cauchy–Binet and Andréief with the factors 1/l! and l!; choice of the m frequencies by averaging with positive weights; Parseval in x_0 | correct |
| Lemma C, Vitali | doubling D(t_{j+1}) > 2^jε, ≤ M_0 steps, r+2wM_0+3w ≤ 2r; \|5W_i\| ≤ σ_1/2 | correct |
| I.6 | mean over x_0 with c_i−x_0 ∈ [0,σ_1/2]; bad windows ≤ S/2; case (α): \|H∪X_i\| ≤ 3ρ_W\|5W_i\|, 3ρ_W < 1/100, (LF') for p_i/B; case (β) with (TN); M_0+1 classes | correct |
| Corollary D | (i) E_t = {\|f\| ≤ e^{−t}}; (ii) Chebyshev on E, exponent 1/s < 1 | correct |
