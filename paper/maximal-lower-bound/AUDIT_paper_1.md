# Referee audit #1: `paper/maximal-lower-bound/main.tex` (and `main.pdf`)

**Paper:** Paata Ivanisvili, *Sharpness of Lerner's lower bound for uncentered maximal functions in all dimensions*, 12 pages.
**Audited version:** `main.tex` sha256 `e116f81a32be709589ea39bb6b5b009128d6fcf597b3dd2551fd94345dae86f6` (600 lines; last commit touching it: `fbc10e2`). The repository `main.pdf` has the same text as a fresh compile.
**Auditor:** paper auditor #1, 2026-12-06. This audit was done independently; `AUDIT_paper_2.md` was not read.

## Verdict: PASS WITH MINOR REVISIONS

The proof of the main theorem, c_n(p) = p/(p−1) for every n ≥ 1 and 1 < p < ∞, is correct and complete. I found no mathematical gap.

- **Mathematics.** I checked every lemma, proposition and theorem line by line and recomputed every constant (§3). I also tested the key statements numerically, as evidence only (§4).
- **Verified record.** The paper stays within `targets/maximal-lower-bound/AUDIT.md` (claims M1, M2 and C). The few statements that go beyond it are elementary and were verified here (§5). Non-attainment appears only as an open problem.
- **Quotations and attributions.** Both quotations and all attributions match the primary sources word for word. The question is stated correctly (§6).
- **Novelty.** The literature search up to December 2026 found no earlier answer in any dimension, including n = 1. All bibliographic data are correct (§7).
- **Writing rules and compilation.** The writing rules are met (§8). The paper compiles with no errors or warnings, and the PDF renders correctly (§9).

The six required revisions below are precision and wording fixes. None of them affects a theorem.

### Required revisions (minor)

1. **Abstract, l. 45: "The near-extremizers are indicator functions of multiscale ``Swiss cheeses''".**
   - **Problem.** This reads as a characterization of all near-extremizers. The paper proves no such thing, and it exhibits other near-extremal families itself: the sets E_{m,K} of Section 3, the other hole patterns of Section 5.2, and the diagonal slabs of Section 5.3.
   - **Fix.** "Our near-extremizers are indicator functions of multiscale ``Swiss cheeses''".

2. **Introduction, l. 61: "Answering a question of Lerner, Ivanisvili, Jaye and Nazarov \cite{IJN} proved …".**
   - **Problem.** The sentence parses as "a question of Lerner, Ivanisvili, Jaye and Nazarov".
   - **Fix.** "Ivanisvili, Jaye and Nazarov \cite{IJN}, answering a question of Lerner, proved …".

3. **Section 1.3, l. 106: "$M_Sf$ dominates the one-dimensional maximal function of $f$ along every coordinate line, so a near-extremizer must be near-extremal along almost every line in each coordinate direction".**
   - **Problem.** Two imprecisions.
     - Lemma 2.5 holds only for almost every line, so "every coordinate line" is too strong.
     - What follows from Lemma 2.5 and (1.2) is the averaged statement ∫ (‖M f(·,x′)‖_p^p − (p/(p−1))‖f(·,x′)‖_p^p) dx′ ≤ ε‖f‖_p^p for a function with ratio p/(p−1)+ε. It does not give near-extremality on almost every line.
   - **Fix.** "By slicing (Lemma~\ref{lem:slice}), $M_Sf$ dominates the one-dimensional maximal function of $f$ along almost every coordinate line, so a near-extremizer must be near-extremal, in an averaged sense, along the lines in each coordinate direction".

4. **Remark 3.8, l. 314: "Given $K$ with $(p-1)K>\log K$, the choice $m=\frac{(p-1)K}{2\log K}-\frac12$ …".**
   - **Problem.** For K = 1 the hypothesis holds for every p, but log K = 0, so m is undefined.
   - **Fix.** "Given an integer $K\ge2$ with $(p-1)K>\log K$, …".

5. **Remark 3.8, l. 318, and Problem 6.3, l. 572: the rate O(log log N/((p−1) log N)).**
   - **Problem.**
     - The displayed bound is ε ≤ (1/K)(1 + 2 log K/(p−1)), with K = log₂N.
     - When p − 1 is large compared with log K, the term 1/K dominates. So ε = O(log log N/((p−1) log N)) is not uniform in p, although the explicit factor (p−1) suggests that it is.
     - The bound also needs N ≥ 4 and (p−1)log₂N > log log₂N.
   - **Fix.**
     - Line 318: "Since $E_{m,K}$ consists of $N=2^K$ intervals, unions of $N$ intervals achieve $\eps\le\frac{\log2}{\log N}\big(1+\frac{2\log\log_2N}{p-1}\big)$ whenever $N\ge4$ and $(p-1)\log_2N>\log\log_2N$; for fixed $p$ this is $O\big(\frac{\log\log N}{\log N}\big)$."
     - Line 572: "Remark~\ref{rem:rate1} gives $\eps_p(N)=O_p\big(\frac{\log\log N}{\log N}\big)$" (or add "for each fixed $p$").

6. **Problem 6.1, l. 563: "so it suffices to treat the real line" and "an extremizer would have to satisfy $Mf=M_Rf=M_Lf$".**
   - **Problem.**
     - The reduction works in one direction only. An extremizer on ℝⁿ yields one on ℝ (almost every non-zero slice is one). An extremizer on ℝ does not yield one on ℝⁿ, since products have ratio at least (p/(p−1))ⁿ. So "it suffices" is correct only for proving non-attainment.
     - The identity Mf = M_R f = M_L f is an almost-everywhere statement.
   - **Fix.** "… then almost every slice $f(\cdot,x')$ is an extremizer for $n=1$ (or vanishes); hence, if the infimum is not attained for $n=1$, it is not attained for any $n$. For $n=1$, by Lemmas~\ref{lem:maxLR} and~\ref{lem:lerner}, an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ almost everywhere and …".

### Optional suggestions (not required)

- **S1 (l. 545).** Section 5.3 uses λ₁,…,λₙ for side lengths. In Section 4, λ_i are the error terms, which appear in Theorem 4.7 and in Remark 5.2 just before. Rename the side lengths, e.g. h₁,…,hₙ.
- **S2 (other notation overloads).**
  - K is the number of levels in Section 3, part of K_{n,p} in Theorem 4.7, and the convex body in Problem 6.2 (l. 567).
  - N is the number of intervals in Remark 3.8 and Problem 6.3, and the scale parameter in Section 4.
  - M_R is the right maximal function, while R denotes boxes.
  - Renaming the convex body would remove the worst clash.
- **S3 (l. 545).** The sentence "Since the density of μ is at most 1/max_iλ_i and its support has length at most n max_iλ_i, one has Mg ≤ T_n g ≤ nMg" justifies only T_n g ≤ nMg. Add that Mg ≤ T_n g follows by letting all side lengths but one tend to 0.
- **S4 (ll. 61, 66, 567).** "Corollary 1", "§1.2, p. 3" and "Theorem 1" of [IJN] were checked against the arXiv version, and l. 66 says so. The bibliography lists the journal version first, so consider saying once that the numbering is that of the arXiv version.
- **S5.** Page 12 contains only the reference [Ri]. A small layout adjustment would avoid the nearly empty last page.
- **S6 (title).** For n ≥ 2 the bound (1.3) is known only for parallelepipeds. A title such as "… for maximal operators over parallelepipeds in all dimensions" would be more precise. The current title follows the terminology of [IJN] and of the poster, so this is optional.

## 1. Scope

The table lists what was checked and with what result.

| Check | Result |
|---|---|
| Mathematics, line by line, constants recomputed | correct (§3) |
| Numerical tests (evidence only) | no violation of any stated inequality (§4) |
| Consistency with `targets/maximal-lower-bound/AUDIT.md` | consistent; elementary additions verified here (§5) |
| Question: quotation, attribution, statement | exact (§6); wording fix R2 |
| Novelty and bibliography | new as far as we can tell; references correct (§7) |
| Writing rules | met (§8); wording fix R1 |
| Compilation and rendering | clean (§9) |

## 2. Summary of the paper

- **Main theorem (Theorem 1.1).** For the uncentered maximal operator M_S over axis-parallel boxes in ℝⁿ, inf ‖M_S f‖_p^p/‖f‖_p^p = p/(p−1). The near-extremizers constructed are indicator functions of finite unions of cubes.
  - By Lemma 2.1 the same holds for parallelepipeds with sides parallel to n fixed independent vectors.
  - This answers the question of Ivanisvili–Jaye–Nazarov [IJN, §1.2] and of their 2013 poster.
- **Proof of the upper bound (Section 4).** The construction is the "Swiss cheese".
  - At each of k scales, every cell loses the subcubes whose index sum is divisible by m.
  - A counting lemma on axis-parallel lines (Lemma 4.2), integrated along the longest side of a box (Lemma 4.3), bounds the density that any box sees.
  - Explicit constants are in Theorem 4.7. Proposition 4.8 gives one sequence that works for all p simultaneously.
- **Dimension one (Section 3).** A second construction, the sets E_{m,K}, comes with two-sided error bounds (Theorem 1.2), proved by the rising sun lemma and inclusion–exclusion.
- **Section 5.** A density lower bound (Proposition 5.1), remarks on the parameters and on other hole patterns, and a sketch of a second route via diagonal slabs.
- **Section 6.** Open problems: attainment, cubes and balls, rates.

## 3. Mathematics (line by line)

### 3.1 Section 2: preliminaries and the lower bound

- **Lemma 2.1 (parallelepipeds to boxes).**
  - For B invertible, the parallelepipeds of 𝒬 are the sets B(R), with R ranging over the boxes. The average of |f| over B(R) equals the average of |f∘B| over R.
  - Hence M_𝒬 f = (M_S(f∘B))∘B⁻¹.
  - The maps f ↦ f∘B and M_𝒬 f ↦ (M_𝒬 f)∘B = M_S(f∘B) multiply both L^p norms by |det B|^{−1/p}, so the ratio is unchanged. ✓
- **Lemma 2.2 (rising sun, under (2.1)).**
  - G(x) = ∫_0^x (g − s) is continuous, and U = {M_R g > s} = {x: G(y) > G(x) for some y > x} is open. Under (2.1), G → −∞ at +∞ and G → +∞ at −∞.
  - For a component (a,b) and x ∈ (a,b), the maximum of G over [x,∞) is attained outside U. Hence b < ∞, max_{[x,∞)} G = G(b) and G(x) < G(b).
  - a = −∞ is impossible because G → +∞ at −∞. Then a ∉ U and x ↓ a give G(a) = G(b).
  - The identity ∫_U g = s|U|, in [0,∞], follows by summing over the components, and M_L is handled by reflection. ✓
- **Corollary 2.3.** For 0 < s < 1, almost every point of E lies in {M_R 1_E > s} (Lebesgue density). Hence |{M_R 1_E > s}| = |E|/s. ✓
- **Lemma 2.4 (Lerner's identity).** Layer cake, Lemma 2.2 and Tonelli give ‖M_R f‖_p^p = (p/(p−1))∫ f (M_R f)^{p−1}, as an identity in [0,∞]. With M_R f ≥ f almost everywhere this gives the lower bound. ✓
- **Lemma 2.5 (slicing).**
  - Measurability: the supremum can be taken over boxes with rational vertices, by continuity of averages in the endpoints (l. 116).
  - The proof uses F_I(y′) = ∫_I f(s,y′) ds ∈ L¹_loc(ℝ^{n−1}) for the countably many rational intervals I. It takes x′ to be a common Lebesgue point and approximates a given interval J ∋ x₁ by rational I_k ⊃ J. This gives M_S f(x₁,x′) ≥ M[f(·,x′)](x₁) for almost every x′ and all x₁. ✓
  - With (1.2) and Tonelli this gives c_n(p) ≥ p/(p−1).

### 3.2 Section 3: dimension one

- **Lemma 3.1.** M = max(M_L, M_R): split an interval at x; the average over the whole interval is a convex combination of the two one-sided averages. ✓
- **Lemma 3.2 (structure of E_{m,K}).** Parts (a)–(e) were checked by induction.
  - L_{i+1} = (2 + 1/m)L_i and d_i = (1 + 1/(2m))^{−i}.
  - The clusters of order i have disjoint hulls, and |J_i| = 2^{K−i}L_i = |E|/d_i.
  - Part (e): conv C \ C is the union of the gaps of order < i in conv C. A gap of order j < i lies in the hull of a cluster of order j+1, hence in the hull of one of the two halves. ✓
- **Lemma 3.3.**
  - Part (i): for x in a gap (β, β+L_j/m) of order j, the interval from x to the far end of the adjacent hull of order j has length h ∈ (L_j, (1+1/m)L_j). It contains d_jL_j of E, so the one-sided average exceeds d_jL_j/((1+1/m)L_j) = ρ d_j. The same holds on the other side.
  - Part (ii): for s < t_i = ρ d_{i−1}, J_i \ Ω_s ⊂ ∂E. ✓
- **Proposition 3.4.** By inclusion–exclusion and Corollary 2.3 for M_L and M_R, |{M1_E > s}| = 2|E|/s − |Ω_s|. Recall 1 = t_0 > t_1 > … > t_{K+1}. For t_{i+1} ≤ s < t_i, Lemma 3.3(ii) gives |Ω_s| ≥ |J_i| = |E|/d_i ≥ ρ|E|/s, since t_{i+1} = ρd_i. This yields (2−ρ)|E|/s on [t_{K+1}, 1) and 2|E|/s below t_{K+1}. ✓
- **Theorem 3.5 (constants recomputed).**
  - (2−ρ)∫_t^1 + 2∫_0^t = (2−ρ)∫_0^1 + ρ∫_0^t, with 2 − ρ = 1 + 1/(m+1).
  - ρ t_{K+1}^{p−1} ≤ d_K^{p−1}.
  - log(1+x) ≥ x/(1+x) with x = 1/(2m) gives d_K^{p−1} ≤ e^{−(p−1)K/(2m+1)}. ✓
- **Corollary 3.6.** m²/(2m+1) ≥ m/3 for m ≥ 1. ✓
- **Proposition 3.7 (hull density bound).** Since M_R 1_E = 0 on (β,∞), Lemma 2.4 and M ≥ M_R give ∫_{(−∞,β]}(M1_E)^p ≥ (p/(p−1))|E|. On (β,∞), M1_E(x) ≥ |E|/(x−α), which contributes |E|^p(β−α)^{1−p}/(p−1) = |E| d^{p−1}/(p−1). ✓
- **Theorem 1.2 lower bound.** Apply Proposition 3.7 with d = d_K ≥ e^{−K/(2m)}, using log(1+x) ≤ x. ✓
- **Remark 3.8.**
  - The two-sided bound for ε is correct, as is the necessity of (p−1)K/m → ∞ for fixed p.
  - The choice m = (p−1)K/(2 log K) − 1/2 gives 2m+1 = (p−1)K/log K and ε ≤ (1/K)(1 + 2 log K/(p−1)). ✓
  - For the K ≥ 2 caveat and the uniformity in p, see R4 and R5.

### 3.3 Section 4: the Swiss cheese

- **Lemma 4.1.**
  - Holes: the pattern {a ∈ {0,…,m−1}ⁿ : a₁+…+aₙ ≡ 0 (mod m)} meets every axis-parallel row of m subcubes exactly once, since a_j ↦ a_j + c (mod m) is a bijection. This is part (b).
  - Because the cells and subcubes are half-open, the line property holds for every axis-parallel line that meets the cell, with no exceptional null set.
  - |E| = (1 − 1/m)^k (part (c)). Q₀ is the disjoint union of E and the active holes (part (d)). ✓
- **Lemma 4.2 (counting on lines).**
  - The proof is by downward induction from i = k (l. 376). The base case is |I \ G| ≤ |I \ G|, since D_k = 1 and λ_k = 0.
  - For the step, an interval meets at most two partial level-i cells. This gives (4.1): |I \ (G ∪ P_i)| ≤ (1 − 1/m)|I \ G| + 2ℓ_i/m.
  - The step then uses D_i(1 − 1/m) = D_{i−1}, D_i ≤ 1 and λ_i + 2ℓ_i/m = λ_{i−1}. ✓
- **Lemma 4.3 (boxes).** For any coordinate direction q, Fubini along that direction, with the line bound applied to each fibre, gives |R ∩ A^{(i)}_G| ≤ D_i|(R ∩ Q₀) \ G| + λ_i Π_{l≠q}|I_l|. Corollary 4.4(a) then takes q to be the longest side, and uses A^{(0)}_∅ = E and D₀ = |E|. ✓
- **Corollary 4.4.** In part (b), a box through x ∈ V that is not contained in V has w_max ≥ d_V(x). A box contained in V does not meet E, since V ⊂ P_i. ✓
- **Proposition 4.5.**
  - (B0) is trivial. (B1) follows from Corollary 4.4(b).
  - (B2): w_j ≥ |I_j| + X_j, and 1/X_q ≤ (1 + 1/r)/(1 + X_q) for X_q ≥ r. ✓
- **Proposition 4.6.**
  - **(C1), on a level-i hole V of side g with u = λ_i.**
    - min{1, D_i + u/d} − D_i ≤ min{1, u/d}, and (a+b)^p − a^p ≤ pb when a+b ≤ 1.
    - The layer estimate is |{d_V < t}| ≤ 2n t g^{n−1}.
    - Case u ≥ g/2: φ(1/2) = (1 + log 2)/2 ≈ 0.847 ≥ 1/2.
    - Case u < g/2: 2u g^{n−1}(1 + n log(g/2u)) ≤ 4nφ(u/g)gⁿ, with a factor 2 to spare.
    - For i = k the bound reduces to (B0), as θ_k = 0. ✓
  - **(C2).**
    - With a = 1 − 1/m: Σ_{i=1}^k D_i^p |A_i| = (1−a)a^{k−1}(1 − a^{(p−1)k})/(1 − a^{p−1}) ≤ (1−a)a^{k−1}/(1 − a^{p−1}).
    - By the mean value theorem, 1 − a^{p−1} = (p−1)ξ^{p−2}(1−a) with ξ^{p−2} ≥ a^{p−1}, whether p ≥ 2 or p < 2.
    - This gives the factor (1 − 1/m)^{−p}/(p−1) relative to |E| = a^k. ✓
  - **(C3).**
    - Shell: (1 + 2r₀)ⁿ − 1 ≤ 2n·3^{n−1} r₀.
    - Far field: (B2) and ∫_ℝ (1 + dist(t,[0,1]))^{−p} dt = (p+1)/(p−1), so the bound is ((p+1)/(p−1))ⁿ − 1 = K_{n,p} times (δ + λ₀(1 + 1/r₀))^p. ✓
- **Theorem 4.7.** It is the sum of (C1)–(C3). ✓
- **Proof of Theorem 1.1.**
  - ℓ_{j+1} = ℓ_j/(mN) with mN ≥ 2 gives Σ_{j>i}ℓ_j ≤ 2ℓ_{i+1}. Hence λ₀ ≤ 4/(mN), and λ_i/g_i ≤ 4/(mN) < 4/N.
  - θ̄ ≤ 4npδ^{−p}φ(4/N) ≤ η, and the total is at most p/(p−1) + 3ε/4. ✓
- **Proposition 4.8** (m = j, k = j², N_j = ⌈e^{j³}⌉, r₀ = δ_j/j).
  - e^{−2j} ≤ δ_j ≤ e^{−j}, from −x − x² ≤ log(1−x) ≤ −x on [0, 1/2].
  - 8e^{2j−j³} ≤ e^{−2j} for j ≥ 3.
  - λ_i/g_i ≤ 2e^{−j³} and θ̄ ≤ 8np(1 + j³)e^{2pj−j³}.
  - The convergence is uniform for p in compact subsets of (1,∞). ✓ (also tested numerically, §4)

### 3.4 Section 5

- **Proposition 5.1.** By Lemma 2.5, Proposition 3.7 on the slices, and Hölder, ∫_{Q′}|E_{x′}|^p dx′ ≥ |Q′|^{1−p}|E|^p. ✓
- **Remark 5.2.**
  - With r₀ = δ_j/j², the second term of Theorem 4.7 is (1+θ̄)(1 − 1/j)^{−p}/(p−1) = 1/(p−1) + p/((p−1)j) + O(j^{−2}).
  - The third term is 2n·3^{n−1}/j², and the fourth is O(2^p e^{−(p−1)j} K_{n,p}).
  - The expansion p/(p−1) + p/((p−1)j) + O_{n,p}(j^{−2}) is therefore correct. The j^{−2} coefficient is p(p+1)/(2(p−1)) + 2n·3^{n−1}, up to exponentially small terms, and this matches the numerics in §4.
  - "Unavoidable … (1 − 1/m)^{(p−1)k}" follows from Proposition 5.1 with Q = [0,1]ⁿ. ✓
- **Section 5.2 (other hole patterns).**
  - The proof of Section 4 uses the pattern only through two properties: holes are whole subcubes, and every axis-parallel row contains exactly one hole (Lemma 4.1(b)).
  - The diagonal {a₁ = a₂} for n = 2 and the leftmost subinterval for n = 1 qualify.
  - The product pattern {min_j a_j = 0} gives rows with one or m holes. ✓
- **Section 5.3 (diagonal slabs, sketch).**
  - The box-average formula for g(x₁+…+xₙ), the existence condition σ ≤ x₁+…+xₙ ≤ σ + Σλ_i, and Mg ≤ T_n g ≤ nMg are correct (see S3).
  - Steps (i) and (ii) are the localization lemma and the hull comparison of the verified route (ii). The constant (1 + 2/m)(1 + 1/(2m))^{2+log₂(mn)} matches the verified lemma.
  - Step (iii), recomputed: Ω_s ⊂ [0, L_K] and Ω_s ⊂ {M1_E > s}. So |{M1_E > s} \ [0,L_K]| ≤ 2|E|/s − 2|Ω_s| ≤ 2(1−ρ)|E|/s for t_{K+1} ≤ s < 1. Integrating with T_n ≤ nM gives (2pn^p/(p−1))(1/(m+1) + d_K^{p−1})|E|.
  - The final display is correct. The section is labelled a sketch. ✓

### 3.5 Section 6

- **Problem 6.1.**
  - The slicing statement follows from Lemma 2.5, (1.2) and Tonelli.
  - For n = 1, ‖Mf‖_p^p = (p/(p−1))‖f‖_p^p ≤ ‖M_R f‖_p^p ≤ ‖Mf‖_p^p together with Mf ≥ M_R f forces Mf = M_R f almost everywhere, and likewise for M_L.
  - Lemma 2.4 with M_R f ≥ f forces M_R f = f almost everywhere on {f > 0}. ✓ (wording: R6)
  - Non-attainment is not claimed: "We do not address this question here."
- **Problem 6.2.** M_K ≤ M_S for axis-parallel cubes, and c_K(p) > 1 by [IJN, Theorem 1] (uncentered case λ = 1). ✓
- **Problem 6.3.** Correct for fixed p (R5).

## 4. Numerical evidence (evidence only)

The scripts are in `/tmp/audit1_mlb/code/` (scratch, not committed). They use exact rational arithmetic where possible and 60-digit floating point for the constants.

- **One-dimensional sets (exact maximal functions off int E; exact tails).**
  - Theorem 1.2 and the middle expression of Theorem 3.5 hold in all 35 cases: (m,K) ∈ {(1,6), (2,8), (2,10), (4,9), (0.5,7), (8,10), (3.5,9)} × p ∈ {1.25, 1.5, 2, 3, 6}.
  - Example, m = 2, K = 10, p = 2: lower bound 2.082085 ≤ ratio 2.404692 ≤ Theorem 3.5 bound 2.762110 ≤ upper bound 2.937337.
  - Lemma 3.3(i) holds, with minimum ratio 1.0066.
- **Exact level sets (via monotonicity of M_R and M_L on gaps).**
  - Corollary 2.3 holds to relative error 4·10^{−13}.
  - Proposition 3.4 and Lemma 3.3(ii) show no violation for (m,K) ∈ {(2,7), (1,9), (4,8), (0.7,8), (8,9)}, at 197 levels plus levels just above and below each t_i.
- **Swiss cheese, exact rational pixel model.**
  - Lemma 4.1(c),(d) hold exactly.
  - Lemma 4.2 was tested exhaustively on all axis-parallel lines and all intervals with pixel-boundary endpoints. This covered 8 configurations (n = 2, 3), all levels i, and G ∈ {∅, active holes, random unions of level-(i+1) cells}. There was no violation. The largest excess over D_i|I \ G| was (m−1)/(2m)·λ_i.
  - (B2) holds, with maximum ratio of M_S 1_E to the bound 0.386.
- **Exact two-dimensional strong maximal function.** The brute-force version and a fast version agree to 1.6·10^{−11}.
  - (B1) holds with M_S 1_E/bound ≤ 0.9987 for (m; N₁,…,N_k) ∈ {(2;1,16), (2;1,32), (3;1,12), (4;1,8), (2;1,8,4)}.
  - At the 100 sampled points where the bound is below 1, M_S 1_E < D_i, for example 0.3945 against 0.5, and 0.7060 against 0.75.
- **Proposition 4.8 and Remark 5.2 at 60 digits.** The test grid was n ∈ {1,2,3}, p ∈ {1.25, 2, 4}, j ∈ {3,4,6,10,20,40}.
  - All intermediate inequalities of the proof hold: the bounds on δ_j, on λ₀(1 + 1/r₀), on λ_i/g_i and on θ̄.
  - The right-hand side of Theorem 4.7 minus p/(p−1) decreases to 0. For n = 2, p = 2 it goes from 5.458 at j = 3 to 0.352 at j = 40.
  - With r₀ = δ_j/j², the quantity j²·(RHS − p/(p−1) − p/((p−1)j)) stabilizes at 5.10, 15.1 and 57.1 for p = 2 and n = 1, 2, 3. The predicted limit p(p+1)/(2(p−1)) + 2n·3^{n−1} is 5, 15 and 57.
  - For p = 1.25 the far-field term e^{−(p−1)j} is still visible at j = 40. This is consistent with O(j^{−2}) holding only asymptotically.

## 5. Consistency with the verified record (`targets/maximal-lower-bound/AUDIT.md`)

- **Theorem 1.1** is claim C, verified 2026-12-06 04:50 PT: hostile audit VALID and blind reconstruction VALID, for both routes.
- **Section 4** (Lemmas 4.1–4.3, Corollary 4.4, Propositions 4.5–4.6, Theorem 4.7, Proposition 4.8) is route (i) of `constructor_C.md`: Lemma 3.1, Lemma 4.1, Corollary 4.2, Propositions 5.1 and 6.1, Theorems 7.1–7.2, and Remark 7.3 (Proposition 4.8). Constants and statements agree.
- **Section 3** (Theorems 1.2 and 3.5, Corollary 3.6, Proposition 3.7) is M1 (`constructor_A.md`: Proposition I.7, Theorem I.8, Proposition I.9, Remark I.10). These were marked correct in the M1 hostile audit, which was VALID.
- **Section 5.3** is route (ii) of claim C (`constructor_C.md`, Lemmas 9.1–9.4 and Theorem 9.5), verified. It is presented as a sketch.
- **Not in the record but verified in this audit** (all elementary):
  - Proposition 5.1 for n ≥ 2: three lines from Lemma 2.5, Proposition 3.7 and Hölder.
  - The last two sentences of Remark 3.8 (with R4 and R5).
  - The expansion in Remark 5.2.
  - The statement on the product pattern in Section 5.2.
  - I suggest that the coordinator note these additions in the record.
- **Non-attainment (C10, not verified)** appears only as Problem 6.1, with "We do not address this question here." No claim beyond the record and these elementary additions is made.

## 6. The question: quotation, attribution, statement

- **[IJN] quotation (l. 66–68).**
  - Checked against the arXiv PDF (`data/pdf/P107_arxiv.txt`) and the TeX source (`data/src/P107/main.tex`).
  - "We wonder if the constant (p/(p−1))^{1/p} is the best possible in Corollary 1." is word for word. It is the sentence directly after Corollary 1, in §1.2 "Other maximal functions", p. 3 of the arXiv version, exactly as the paper says.
- **Statement of Corollary 1.**
  - The class is "for all f ≥ 0, f ∈ L^p(ℝⁿ)", and the family is parallelepipeds with sides parallel to n fixed linearly independent vectors. This matches (1.3).
  - The paper averages |f| where [IJN] assumes f ≥ 0. The two are equivalent.
  - c_n(p) (l. 74) is the infimum over 0 ≤ f ∈ L^p, f ≠ 0, of the ratio of p-th powers. By Lemma 2.1 the best constant in (1.3) is c_n(p)^{1/p} for every such family. The problem is stated correctly.
- **Poster quotation (l. 69).** Checked against `data/pdf/P089.txt`. In the panel "Conclusions and Questions": "Is the constant (p/(p−1))^{1/p} the best possible? The same question in the case of parallelepipeds." This is word for word, and it is asked first for the real line, as the paper says.
- **"Answering a question of Lerner" (l. 61).** [IJN] say that the question was raised to them by A. Lerner. ✓ (Only the sentence structure needs fixing: R2.)
- **Lerner [Le, §4] (l. 58–61).** Checked against the author's preprint of [Le].
  - Section 4, "On the lower operator norm of M", defines ‖M‖^l_X = inf_{‖f‖_X=1}‖Mf‖_X.
  - It derives ‖Mf‖_{L^p(ℝ)} ≥ (p/(p−1))^{1/p}‖f‖_{L^p(ℝ)} from Riesz's sunrise lemma, and hence ‖M‖^l_{L^p(ℝ)} > 1.
  - The paper's description, including "in his terminology, the lower operator norm", is accurate. Lerner does not ask about sharpness, and the paper does not say he does.
- **[GMS] (l. 106).** The norm of the maximal operator over rectangles on L^p(ℝⁿ) is computed in [GMS] (abstract). It is the n-th power of the one-dimensional norm. ✓
- **[MNS] (l. 61).** The Bellman function in [IJN] goes back to the sharp local lower bounds for dyadic-like maximal operators of [MNS], as [IJN] state. ✓

## 7. Novelty and literature; bibliography

Searches were run on 2026-12-06, covering everything up to December 2026. The sources were OpenAlex citing-work filters, the arXiv API, zbMATH Open, Crossref, and general web search.

- **Works citing [IJN]** (OpenAlex `cites:W2277224243`): 5.
  - Ostrovsky–Sirota 2017 (arXiv:1706.07539).
  - Ivanisvili–Zbarsky (C. R. Math. 2019) and Zbarsky (J. Geom. Anal. 2021): centered operator.
  - Pérez Lázaro (J. Math. Anal. Appl. 2020): centered operator.
  - Lerner 2026 (Bull. LMS): restricted reverse weak type, a different quantity that cannot give upper bounds for c_n(p).
  - None addresses the sharpness of (1.2) or (1.3).
- **Works citing [Le]** (`cites:W1970506216`): 35, all screened. The 2026 items (Lerner; Kovač; Seppecher; Sawano et al.; Lerner–Ombrosi; Diening et al.) concern other questions.
- **Poster** (`W2552723761`): 0 citing works. **[MNS]** (`W2045065289`): 9 citing works, all on dyadic or Bellman-function topics.
- **Second generation.** I checked the works citing Zbarsky and Ivanisvili–Zbarsky, including two 2022 preprints on centered lower bounds (arXiv:2211.03121 and arXiv:2211.15147). None is relevant.
- **arXiv API, 13 queries.** These combined uncentered or strong maximal, lower bound or lower operator norm, Lerner, best constant, and rising sun. The nearest hits concern upper operator norms or other operators (arXiv:2104.03497, 2601.19272, 2607.10753, 2610.10247, 2611.15377, 2611.39524, 2612.04645). None treats the lower constant.
- **Web search, 3 queries.** Nothing relevant. One automated search-result summary asserted that the constant is "sharp", citing [GMS] and a weak-type paper. Neither says so, and the summary was disregarded.
- **Conclusion: NEW AS FAR AS WE CAN TELL, including n = 1.**
  - This agrees with `targets/maximal-lower-bound/literature.md` and with the openness block P089-Q2/P107-Q2 in `catalog/openness/A2_weights.md`.
  - The paper's "As far as we know, the question has been open also for n = 1" (l. 69) is suitably hedged.
  - There is no overlap with `paper/mini-observations`, which treats the centered operator at p = n/(n−2) and does not contain the uncentered sharpness result.

**Bibliography (checked against Crossref and zbMATH):**

| Key | As printed | Check |
|---|---|---|
| [GMS] | Bull. London Math. Soc. 29 (1997), no. 1, 60–64; "uncentred" as in the journal title | ✓ |
| [IJN] | Int. Math. Res. Not. IMRN 2017, no. 8, 2464–2479; arXiv:1602.05895 | ✓ (DOI 10.1093/imrn/rnw106; zbMATH 1405.42033) |
| [IJN13] | poster, 2013, URL | ✓ (as in catalogue entry P089) |
| [Le] | J. Anal. Math. 112 (2010), 329–349 | ✓ (DOI 10.1007/s11854-010-0032-1) |
| [MNS] | Proc. Amer. Math. Soc. 141 (2013), no. 9, 3171–3181 | ✓ |
| [Ri] | J. London Math. Soc. 7 (1932), 10–13 | ✓ (first series, vol. 7, no. 1) |

## 8. Writing rules

- **Sole author.** `\author{Paata Ivanisvili}`. In the PDF metadata the Author field is "Paata Ivanisvili", and the Creator and Producer fields are empty. ✓
- **Companies, AI and tools.** The only mention is the prescribed one-line acknowledgment at l. 576, under `\subsection*{Acknowledgments}` before the bibliography, as in the other papers of this project. The TeX file has no comments, and no other occurrence appears in the PDF text or metadata. ✓
- **No overclaiming.**
  - The theorems claim exactly what is proved. The novelty claim is hedged ("As far as we know").
  - Section 5.3 is labelled a sketch, and non-attainment is only a problem.
  - Remark 5.2 says what is not known ("We do not know whether the conditions … are necessary").
  - The only wording that could be read as an overclaim is "The near-extremizers" in the abstract (R1).
- **Exposition.**
  - The exposition is clear and well organized: an Ideas section, self-contained preliminaries, and explicit constants throughout.
  - The clarity items are R2, R3 and S1–S3.

## 9. Compilation and rendering

- **Compile.** A fresh compile in `/tmp` with latexmk/pdflatex exited with code 0 and produced 12 pages. There were no errors, no warnings, no undefined references or citations, and no overfull or underfull boxes.
- **Fonts.** All fonts are embedded.
- **Rendering.** All 12 pages were rendered to images and inspected. Formulas, the quotation, the enumerations and the bibliography render correctly. Page 12 contains only [Ri] (S5).
- **Repository PDF.** The repository `main.pdf` has the same text as the fresh compile.

## Re-review of the revision

**Revised version:**
- `main.tex`: md5 `ee169f38b284288149d48d83800caa73`, 606 lines.
- `main.pdf`: md5 `bb61321bf93a58477c934b37f03bbed5`, 12 pages.
- The revision was diffed against the audited version (md5 `13cedeff8f7dd2a630d0661287ac03f6`, the same file as sha256 `e116f81a…` above).

**Re-reviewed** 2026-12-06 by paper auditor #1. I read `REVISIONS.md`. I did not read `AUDIT_paper_2.md`.

### Final verdict: PASS

- All six required revisions are made correctly.
- The optional changes are accurate and introduce no new error.
- The new bibliographic data are correct.
- The new sentence on later work is accurate and leaves the novelty claim intact.
- A fresh compile is clean.

### 1. The six required revisions (new text)

- **R1, l. 45.** "Our near-extremizers are indicator functions of multiscale ``Swiss cheeses''". ✓
- **R2, l. 61.** "Ivanisvili, Jaye and Nazarov \cite{IJN}, answering a question of Lerner, proved that …". ✓
- **R3, l. 106.** "By slicing (Lemma~\ref{lem:slice}), $M_Sf$ dominates the one-dimensional maximal function of $f$ along almost every coordinate line, so a near-extremizer must be near-extremal, in an averaged sense, along the lines in each coordinate direction;". ✓
- **R4, l. 314.** "Given an integer $K\ge2$ with $(p-1)K>\log K$, the choice …". ✓
- **R5, l. 318 and l. 572.** ✓
  - Line 318 now reads: "… unions of $N$ intervals achieve $\eps\le\frac{\log2}{\log N}\big(1+\frac{2\log\log_2N}{p-1}\big)$ whenever $N\ge4$ and $(p-1)\log_2N>\log\log_2N$; for fixed $p$ this is $O\big(\frac{\log\log N}{\log N}\big)$."
  - Line 572 now reads: "… $\eps_p(N)=O\big(\frac{\log\log N}{\log N}\big)$ for each fixed $p$."
  - Rechecked: 1/(m+1) < 2/(2m+1) = 2 log K/((p−1)K), e^{−(p−1)K/(2m+1)} = 1/K, and K = log₂N.
- **R6, l. 564.** "… (or vanishes); hence, if the infimum is not attained for $n=1$, it is not attained for any $n$. For $n=1$, by Lemmas~\ref{lem:maxLR} and~\ref{lem:lerner}, an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ almost everywhere and …". ✓
  - My first report gave l. 563 for this item and l. 567 for Problem 6.2. Those are the `\begin{problem}` lines; the texts are on l. 564 and l. 568.

### 2. Other changed passages

- **§5.3 (l. 545).**
  - "We sketch a second route … The details of steps (i) and (ii) below are omitted." This is accurate: (i) and (ii) are stated with one-line justifications, and (iii) is computed.
  - The side lengths are now h₁,…,hₙ throughout the paragraph, with no λ left.
  - "one has $T_ng\le n\,Mg$; letting all side lengths but one tend to $0$ gives $Mg\le T_ng$" is correct. For an interval J ∋ u, take h₁ = |J| and let the other h_i tend to 0. The support of μ contains J, and ∫ g dμ tends to the average of g over J for g ∈ L¹_loc.
- **E_j → E^{(j)} (l. 506, 508, 514, 538) and K → 𝒦 in Problem 6.2 (l. 568).** Both renamings are complete; no E_j, M_K or c_K is left. Both render correctly on pp. 10–12.
- **DOIs (l. 581, 584, 590, 596, 602, and [Le2]).** All six resolve in Crossref to the cited works, with matching data:
  - [GMS]: Bull. LMS 29(1), 60–64.
  - [IJN]: IMRN; zbMATH gives 2017, no. 8, 2464–2479.
  - [Le1]: J. Anal. Math. 112(1), 329–349.
  - [Le2]: Bull. LMS 58(6), e70419 (2026); author and title as printed.
  - [MNS]: PAMS 141(9), 3171–3181.
  - [Ri]: J. London Math. Soc. s1-7(1), 10–13.
- **arXiv-numbering note (l. 584).** It is consistent with the citations [IJN, Corollary 1], [IJN, Theorem 1] and [IJN, §1.2].
- **Poster [IJNP] (l. 69, l. 586–587).**
  - **The archived copy.** The cited URL returns HTTP 200, application/pdf, 115756 bytes, with Memento-Datetime 2015-08-11 00:56:26 GMT and no redirect. The file is byte-identical to `data/pdf/P089.pdf` (md5 `d32262aa…`).
  - **The original URL is dead.** The archive index lists the 2015 capture (status 200), a 2020 revisit with the same digest, and a 2026-04-05 capture of the original URL with status 404.
  - **Dating.** The PDF's CreationDate and ModDate are 2015-04-14. The only year printed on the poster is 2013, in its reference to [MNS]. So "undated poster (PDF dated April 2015)" is accurate, and so is "preceded [IJN]", since arXiv:1602.05895 dates from February 2016.
  - **Quotation.** The quoted question is in the panel "Conclusions and Questions".
  - **Correction to my first report.** §7 marked this entry correct after checking the URL only against the catalogue. In fact the original URL was dead and the year 2013 was unsupported. The revision fixes both.
- **New sentence on later work (end of l. 69).**
  - **[PD], arXiv:2210.00526 (Wu-yi Pan and Xin-han Dong, 2 Oct 2022).**
    - The title and initials are as printed. There is no journal version: OpenAlex has only the arXiv record, a Crossref title search finds none, and arXiv lists no journal reference.
    - The abstract gives uniform lower L^p bounds strictly greater than 1, independent of μ, for uncentered maximal operators associated with Radon measures on ℝ^d. The measures must satisfy a mild continuity assumption and μ(ℝ^d) = ∞, and the result extends to metric measure spaces with the Besicovitch covering property. The paper's description is accurate.
    - Its one-dimensional Theorem 1.4 is the lower bound (p/(p−1))^{1/p} for continuous Radon measures of infinite mass, proved by Lerner's approach. I searched the source for "sharp", "best" and "optimal": nowhere does it say that this constant is best possible.
  - **[Le2], arXiv:2601.19272.**
    - Theorem 1.1 is C_n(λ) ≥ 1 + (1−λ)/(B_nλ) for the maximal operator over cubes R ⊂ Q, localized to a cube Q.
    - The text says "The proof of this result follows a method from the paper by Ivanishvili–Jaye–Nazarov" and "We use the same method as in [IJN17]", so "proved with the method of [IJN]" is accurate.
    - It contains no statement on the sharpness of an L^p constant.
  - **"neither addresses the sharpness of the constant" is therefore accurate.**
  - **Novelty.**
    - The sentence is consistent with the novelty claim and does not weaken it. Both works were already known to this project's literature search: [PD] from the openness check, and [Le2] as one of the 5 works citing [IJN].
    - Rechecked today: [IJN] still has 5 citing works in OpenAlex.
    - [PD] has 2 citing works, both 2022 preprints by Pan that were screened in the first audit. [Le2] has 1, on variable Lebesgue spaces. None concerns the lower constant.
  - **Optional nit, not required.** "the maximal operator over cubes" could read "over cubes contained in a fixed cube", to match [Le2] exactly.
- **Optional items not applied.** The title and the overloaded N were left unchanged. Both are acceptable.

### 3. Compilation

- **Build.** A fresh copy compiled in `/tmp/audit1_rr/build`. latexmk exited with code 0. There were no errors, warnings, undefined references or citations, and no overfull or underfull boxes.
- **Output.** 12 pages, all fonts embedded. The Author field is "Paata Ivanisvili"; Creator and Producer are empty.
- **Rendering.** Pages 1, 2, 6, 10, 11 and 12, which contain all the changes, were rendered and inspected.
  - The archived URL fits on one line.
  - Page 12 now holds Problems 6.2–6.3, the acknowledgment and the bibliography.
- **Repository PDF.** The repository `main.pdf` has the same text as the fresh compile.
- **Writing rule.** The only company mention is still the prescribed acknowledgment (l. 576), and the TeX file has no comments.
