# Paper audit 2 — version 2 of `paper/reflectionless-growth/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v2.md` not read).
Audited version: "Power growth of reflectionless measures for Riesz transforms", 25 pp.,
`main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833 (both checked at the start).
Scratch scripts: `paper/reflectionless-growth/code_audit2_v2/`.

Status of this file: COMPLETE (verdict in §6).

## 1. Build, metadata, author line, acknowledgment

- Rebuilt from a copy of `main.tex` in `/tmp/audit2v2`, four pdflatex passes, each exit code 0. The final log contains no
  warning, no undefined reference or citation, no over- or underfull box (the only match of "warning" in the log is the
  package banner of `infwarerr`). 25 pages, 551212 bytes, the same size as the committed `main.pdf`.
- Byte comparison with the committed `main.pdf`: 62 differing bytes, all inside `/CreationDate`, `/ModDate` and the
  document `/ID`; `pdftotext -layout` of the two files is identical. So the committed PDF is the output of the committed
  `main.tex`, as `STATUS.md` says.
- PDF metadata (`pdfinfo`): Title "Power growth of reflectionless measures for Riesz transforms", Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. `main.tex` l. 5 sets `pdfauthor={Curated by Paata Ivanisvili}`; l. 59 is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the PDF title page shows "Curated by Paata Ivanisvili" in mixed
  case, with no affiliation, address or e-mail.
- Acknowledgment: `main.tex` l. 1129–1130, unnumbered subsection "Acknowledgments" whose only sentence is the required line,
  verbatim (checked character by character in the tex and in the PDF text). A case-insensitive search of `main.tex`, the PDF
  text, `STATUS.md`, `REVISIONS.md` and `code/` for company, product and lab names (and for generic terms for such systems)
  finds only that line. (This report deliberately does not reproduce the line.)
- Version-1 material: `git show 69e1c47f:paper/reflectionless-growth/main.tex` is the version-1 file (md5 00953388…, as
  recorded in `STATUS.md`). A line diff of §§2–8 (from `\section{Preliminaries}` to the start of §9) against version 2
  shows exactly the three changes `STATUS.md` lists: the integration variable of (M2) renamed from τ to u, Remark 8.1(d)
  added, and one sentence added at the end of Remark 8.2(c). Every sentence of the version-1 credits paragraph of §1.6 is
  kept verbatim except the last literature sentence, which became "Apart from µ(ℝ^d) = ∞, we found no lower bound for the
  growth of reflectionless measures in the literature, and no work on Question 10.4 itself." (correct, and consistent with
  the new result). The version-1 results (Proposition A, Theorems B, C, Corollary D, Theorem E, §7) and their credits are
  intact.

## 2. Independent re-derivation of the analytic core (§§9–12)

I re-derived every step below from the hypotheses, before comparing with the written proofs. "Agrees" means my derivation
gives the printed inequality with the printed constant (or a better one, as indicated).

### 2.1 Cut lemmas (§9)
- **Lemma 9.4 (dyadic decomposition).** Pairs with |x−y| ≥ L give ≤ ‖ν‖²L^{−s}. If δ_{k+1} ≤ |x−y| < δ_k, then
  0 ≤ t − r_x < r_y − r_x ≤ |x−y| < δ_k and 0 < r_y − t ≤ r_y − r_x < δ_k, so both points lie in the open shell
  {|r_z − t| < δ_k}, and |x−y|^{−s} ≤ 2^sδ_k^{−s}: this gives (9.5). Under ν(B(x,r)) ≤ Λr^s, integrating
  ν(B(x,δ_k)) ≤ Λδ_k^s over x in the shell gives the term 2^sΛn_k(t), hence (9.6). (9.3) is Tonelli. Agrees.
- **Lemma 9.2 (s < 2).** With c_k = (1−2^{−γ})2^{−γk}, if Y_ν(t) > A_s‖ν‖²L^{−s} then some k has
  2^sδ_k^{−s}n_k(t)² > c_k(A_s−1)‖ν‖²L^{−s}, i.e. n_k(t) > α_k. Chebyshev and (9.3) give
  |E_k| ≤ 2δ_k‖ν‖/α_k = 2^{1+s/2}2^{−γk/2}L/((A_s−1)(1−2^{−γ}))^{1/2} (using δ_k^{1−s/2} = 2^{−γk}L^γ, γ + s/2 = 1), and
  summing the geometric series gives exactly L/2 for the printed A_s = 1 + 2^{4+s}/((1−2^{−γ})(1−2^{−γ/2})²). Agrees. No
  density bound and no lower bound on s are used; atoms are harmless because r_x ≤ t < r_y forces x ≠ y. Borel
  measurability of Y_ν: Tonelli. Numerically A_{1.5} = 4.129·10⁴ and (2−s)³A_s → ≈ 6·10³, so A_s ≍ (2−s)^{−3} (§1.4,
  Remark 9.7(a)): correct.
- **Remark 9.7(a).** n_k(t) ≤ 2δ_kσ^*(t) and Σ_k δ_k^{2−s} = L^{2−s}/(1−2^{s−2}) give the pointwise bound; with
  A − 1 = 9·2^{s+4}/(1−2^{s−2}) the level is α = 6‖ν‖/L and the weak (1,1) bound with constant 3 (Vitali for finite
  subcovers of compact subsets of the open set {σ^* > α}) gives L/2. Correct (constant 2 would also be valid). The segment
  example: Y = (‖ν‖/L)²(v₁^{2−s} + v₂^{2−s} − L^{2−s})/((s−1)(2−s)) is right; v_i ≥ L/8 gives the factor 2·8^{s−2} − 1,
  which is ≥ ½ iff s ≥ 1.8617, so the threshold 15/8 is right, and since these t form an interval of length 3L/4 > L/2 the
  constant must be ≥ (2·8^{s−2}−1)/((s−1)(2−s)) ≥ 1/(2(2−s)). Correct.
- **Remark 9.7(b) (failure for s ≥ 2).** N equally spaced atoms: adjacent pair gives N^{s−2}‖ν‖²L^{−s} on a set of measure
  (N−1)L/N > L/2. For s = 2 and N/8 ≤ j₀ ≤ 7N/8 − 1, each h ≤ N/8 gives h counted pairs at distance hL/N, all inside the
  chain (i ≥ j₀−h+1 > 0, i+h ≤ N−1), so Y ≥ ‖ν‖²L^{−2}Σ_{h≤N/8}h^{−1} ≥ log(N/8)‖ν‖²L^{−2}; the number of admissible j₀
  exceeds 3N/4 − 2, so these t have measure > (3/4 − 2/N)L ≥ L/2 for N ≥ 8. Correct.
- **Lemma 9.8 (s = 2).** ∫H′ = 16Λ‖ν‖δ_{k_*} ≤ 16‖ν‖²/L since 2^{k_*} ≥ ΛL²/‖ν‖; Chebyshev at level Y₀/4 gives ≤ L/4. On
  E = {Y_ν > Y₀, H′ ≤ Y₀/4}, H > ¾Y₀ − ‖ν‖²L^{−2} ≥ ½Y₀, so some k(t) < k_* has 4δ_k^{−2}n_k² > Y₀/(2k_*), i.e.
  n_k > ((256+12800k_*)/(8k_*))^{1/2}‖ν‖δ_k/L ≥ 40‖ν‖δ_k/L. The Vitali 5r-covering (radii ≤ L) and disjointness of the
  shells {r_z ∈ J_{t_j}} give outer measure of E ≤ 10Σδ_{k(t_j)} < L/4. Agrees.
- **Lemma 9.9 (s > 2).** δ_* ≤ L because ‖ν‖ ≤ ΛL^s; the identities Y₀ = A′_s‖ν‖²δ_*^{2−s}L^{−2} = A′_sΛδ_*‖ν‖/L and
  ‖ν‖²L^{−s} ≤ Y₀/A′_s check; ∫H′ ≤ 2^{s+2}LY₀/A′_s gives ≤ L/4 because A′_s ≥ 2^{s+6}; H > Y₀/2 forces k_* ≥ 1; with the
  weights c_k (sum ≤ 1), Chebyshev gives, for each k < k_*, measure ≤ 2^{(s+3)/2}‖ν‖/(c_k^{1/2}Y₀^{1/2}δ_k^γ). My own
  evaluation gives the factor 2^{(3s+4)/4}2^{−γ(k_*−k)/2}; the paper drops the factor 2^{−γ/2} ≤ 1 and gets 2^{s+1/2}, which
  is larger for s ≥ 2, so its bound is valid. Summing and the second entry of A′_s give ≤ L/4. Agrees.
- **Remark 9.10 (sharpness).** (a) Sector: ‖ν‖ = (3/(2π))ΛLw; |x−y|² ≤ (r₂−r₁)² + r₁r₂Δφ² ≤ (r₂−r₁)² + 4w²; for
  t ∈ [9L/8, 15L/8] and u ∈ [2w, L/8] the admissible r₁ form an interval of length u; dH² ≥ L dr dφ; the value
  (Λ²w²/(2π²))log(L/(16w)) = (2/9)log(3ΛL²/(32π‖ν‖))‖ν‖²/L² is right. (b) Chain of k-discs: the density bound for r ≤ w
  (one disc, w^{s−k}r^k ≤ r^s) and for r > w (at most (r+w)/(2w)+1 < 2r/w discs) is right; ‖ν‖ ≤ (5/32)ΛLw^{s−1};
  Δ_j^± ⊂ Δ_j, radii ≤ R_j − w/4 and ≥ R_j + w/4; R_{N−1} > 2L − 4w ≥ 7L/4; in both cases the counted pairs have
  |x−y| ≤ 11w/2, and Y ≥ (2/11)^s4^{−2k−1}Λ²w^s ≥ (2/11)^s4^{−2k−1}Λ^{(s−2)/(s−1)}‖ν‖^{s/(s−1)}L^{−s/(s−1)} on an
  interval of length 3L/4. Both sharpness claims are correct.
- **Corollary 9.12.** k_* ≤ 1 + log₂(ΛL²/‖ν‖) gives 256 + 12800k_* ≤ 13056 + 12800log₂(ΛL²/‖ν‖); the derivative
  m(26112 + 25600log₂(X/m) − 12800/ln 2) is positive (26112 − 18466 > 0). Correct.

Numerical checks (`code_audit2_v2/cut_lemma_global.py`, output next to it). I computed, for atomic measures on a ray (the
worst case), the exact optimal constant of Lemma 9.2 over **all** t ∈ ℝ and optimized over L, C_sup(ν) =
sup_L L^s Y^*(L/2)/‖ν‖² (Y^* the decreasing rearrangement); this is stronger than the median over one interval used in the
paper's §13.2(d), which only gives a lower bound for the needed constant. For s = 0.5, 1.2, 1.5, 1.8, 1.95: 400 random
measures, a 16-atom hill climb, Cantor sets (ratios 1/3, 0.45, 2^11 atoms), geometric clusters, and equally spaced atoms up
to N = 3000: the largest value is 16.0 (3000 equally spaced atoms, s = 1.95; it increases with N, being 4.4, 8.6, 13.6 for
N = 10, 100, 1000, towards the value 62.1 of the continuous measure); apart from equally spaced atoms the largest value is
7.8 (Cantor ratio 0.45, s = 1.95). The continuous uniform measure gives 19.34 at L = its length (the value
printed in §13.2(d)) and 62.1 when L is also optimized (s = 1.95); all far below A_s (4.8·10⁷ at s = 1.95) and below the
constant 1.6·10⁴ of Remark 9.7(a). For s = 2, 2.5, 3, equally spaced atoms give constants 7.5, 115, 3367 at N = 2048,
above log(N/8) and N^{s−2} as Remark 9.7(b) says. The pointwise bound (9.5) held for random atomic measures in ℝ³
(with dense clusters), s ∈ {0.5, 1.5, 1.9, 2.5, 3.5}, with ratio ≤ 0.10.

### 2.2 Radial virial identity, selected transition set, light annulus lemma (§10)
- **Lemma 10.1.** θ = min{1, max{0, 2 − |x−p|/R_Ω}} has {θ = 1} = Ω and θ = 1 on the open ball B(p,R_Ω) ⊃ supp F_k, so
  Lemma 3.1 applies to f = F_k; summing the k-th components gives
  0 = ½∬_{Ω×Ω}K(x−y)·(F(y)−F(x)) + ∫_{Ω^c}∫K(x−y)·F(y). I re-expanded
  (a−b)·(ψ(x)a − ψ(y)b) = ½|a−b|²(ψ(x)+ψ(y)) + ½(|a|²−|b|²)(ψ(x)−ψ(y)) (both sides equal
  |a|²ψ(x) − a·b(ψ(x)+ψ(y)) + |b|²ψ(y)), and K(x−y)·(F(y)−F(x)) = −|x−y|^{−s−1}(a−b)·(ψ(x)a−ψ(y)b); so the first term
  is −Main − Cross. Integrability: both integrands are O(|x−y|^{1−s}) on Ω×Ω (ψ Lipschitz, m bounded), and (M1).
  (10.3): ||a|²−|b|²| ≤ |a−b|(|a|+|b|) and |a|+|b| ≤ 2min{|a|,|b|} + |x−y|. Agrees. Numerically (10.3) is attained in the
  limit and never exceeded (`cross_bounds_check.py`, 2·10⁵ random configurations per s, max ratio 1.000000).
- **(10.5)–(10.6).** |𝒢 ∩ [r_x,∞)| − |𝒢 ∩ [r_y,∞)| = |𝒢 ∩ [r_x,r_y)| for r_x ≤ r_y; Lipschitz constant 1/|𝒢|. Correct.
- **Proposition 10.7.** |m−p| ≤ (∫r_yψ)/(∫ψ) ≤ (ρM + 4ρµ(𝒜))/M = (1+4η)ρ ≤ 2ρ (numerator bound over denominator lower
  bound). (i) ½(2ρ)^{1−s}M² = 2^{−s}ρ^{1−s}M². (ii) Mixed pairs: ψ(y) ≠ 1 forces r_y > inf 𝒢 ≥ 2ρ, hence |x−y| > ρ, and
  |x−m| ≤ 3ρ, so |c| ≤ (¼ + 3/2)ρ^{1−s}; both orders give (7/2)ηρ^{1−s}M². Pairs in 𝒜²: the second term of (10.3) with
  min{|x−m|,|y−m|} ≤ t + 2ρ ≤ 6ρ for each t ∈ 𝒢 with min{r_x,r_y} ≤ t, and Tonelli, give 6ρY^*; the first term gives
  ¼|𝒢|^{1−s}µ(𝒜)² ≤ ¼η²ρ^{1−s}M² for 1 ≤ s ≤ 2 (|x−y|^{1−s}min{1,|x−y|/|𝒢|} ≤ |𝒢|^{1−s}), and for all s the split at
  |x−y| = 2ρ gives ρY^* + 2^{−1−s}η²ρ^{1−s}M². (iii) (M3) with r = 4ρ (|x−p| ≥ 8ρ) and ∫|y−m|²ψ ≤ ∫|y−p|²ψ ≤
  (1+16η)ρ²M. Agrees.
- **Theorem 2.** η_* ≤ 2^{−s}/14 < 1/16; with L = 2ρ, Lemma 9.2 gives 𝒢 with |𝒢| ≥ ρ and Y^* ≤ 2^{−s}A_sη²ρ^{−s}M²; the
  two entries of η_* make (7/2)η ≤ 2^{−2−s} and (¼ + 6·2^{−s}A_s)η² ≤ 2^{−2−s}; then Main − |Cross| ≥ 2^{−1−s}ρ^{1−s}M²
  ≤ |Far| ≤ s2^{s+2}ρ²M I_>, so I_> ≥ c₁D/ρ with c₁ = 1/(s2^{2s+3}); (M2) gives D ≤ 2(s+1)S/(c₁λ) = (C_*/λ)S. The case
  8 ≤ λ < 16 (flagged item 4): S(p,λρ/2) ≥ (2/λ)^sD(p,ρ), so D ≤ 8^sS ≤ (2^{3s+4}/λ)S, and 2^{3s+4} ≤ C_* because
  s(s+1) − 2^s is increasing from 0 on [1,2] (derivative 2s+1−2^s ln 2 > 0 there). Agrees. Constants recomputed
  (`constants_check.py`): η_*(1.5) = 1.0045·10⁻³, η_*(s)/(2−s)^{3/2} → ≈ 2.6·10⁻³, C_*(1.5) = 480.
- **Proposition 10.8 (flagged item 1; hostile-audit only before this audit).** I re-derived it in full; it is correct.
  (a) s = 2: k_* ≤ 1 + log₂(4Λ/(ηD)) = 3 + ℓ + log₂(1/η) (since 4Λ/(ηD) ≥ 4); the s ≤ 2 bound of Proposition 10.7(ii)
  gives the displayed bound; η ↦ η²(α + βlog₂(1/η)) is increasing on (0, 0.6) because 2log₂(1/0.6) = 1.474 > 1/ln 2 = 1.443;
  log₂(10⁴) = 13.29 ≤ 13.3 and log₂(1+ℓ) ≤ 1+ℓ give 3 + ℓ + log₂(1/η₂) ≤ 16.8(1+ℓ); 12800·16.8 = 215040 and
  1.5·10⁻⁸(256 + 215040) = 3.23·10⁻³ ≤ 3.3·10⁻³; total ≤ 3.7·10⁻³ ≤ ⅛ = 2^{−1−s}. (b) s > 2: µ(𝒜) ≤ M ≤ Λρ^s ≤ Λ(2ρ)^s,
  so Lemma 9.9 applies with L = 2ρ; M^{s/(s−1)}Λ^{(s−2)/(s−1)} = M²(Λ/D)^{(s−2)/(s−1)}ρ^{−s(s−2)/(s−1)} and the exponent of
  ρ is 1 − s/(s−1) − s(s−2)/(s−1) = 1 − s; the hypothesis gives η^{s/(s−1)}(Λ/D)^{(s−2)/(s−1)} ≤ c₂^{s/(s−1)}; by the
  second entry of c₂ the term 7ρY^* is ≤ (1/12)2^{1−s}ρ^{1−s}M² (equality in the worst case, confirmed numerically for
  s = 2.1, 2.5, 3, 4, 6), by the first entry (7/2)η ≤ (1/12)2^{1−s}, and 2^{−1−s}η² is far smaller; the sum is
  ≤ ¼·2^{1−s} = 2^{−1−s}. The rest is the proof of Theorem 2 (1+16η ≤ 2). The values c₁ = 1/256 and C_* = 1536 for s = 2
  are right. Its uses (Remark 8.1(d), §1.7, Problem 1) are consistent with it; "larger than η₀ when D/Λ is small" is
  right since η₀ ≍ D/Λ while η₂ ≍ (log(Λ/D))^{−1/2} and η_s ≍ (D/Λ)^{(s−2)/s}. It is not used for Theorems 1 and 2.

### 2.3 Stall control and all large radii for 1 < s < 2 (§11)
- **Lemma 11.1.** With N = 2Λ/D: the tail beyond NR is ≤ (s+1)Λ/(NR) = (s+1)D/(2R) by (M2); on (R, NR],
  r^{−s−1} = (NR)^{−s−1} + (s+1)∫_r^{NR}u^{−s−2}du and Tonelli give ≤ D/(NR) + (s+1)D/R; D/(NR) ≤ D/(2R); total
  (3s+4)D/(2R). Agrees.
- **Corollary 11.2.** Heavy case: t = λ₀ρ/2 ≤ λ₀ρΛ/D. Light case: Theorem 2 with λ₀ ≥ 384 gives I_> ≥ c₁D/ρ; if the density
  stayed ≤ D on [λ₀ρ/2, λ₀ρΛ/D], Lemma 11.1 with R = λ₀ρ/2 (so 2ΛR/D = λ₀ρΛ/D) gives I_> ≤ (3s+4)D/(λ₀ρ), forcing
  λ₀ ≤ (3s+4)s2^{2s+3} < (4s+8)s2^{2s+3} = λ₀. Iteration: t_{i+1} ≤ λ₀Λρ₀^{a₀}t_i^{1+s−a₀}/M₀; for t_i ≤ R < t_{i+1}, the
  exponent bookkeeping −a₀ + b₀(s−a₀) = −b₀ (from b₀(1+s−a₀) = a₀) gives the printed bound. Agrees. Remark 11.3:
  λ₀(1.5) = 1344, a₀ = 1.542·10⁻⁴, b₀ = 6.17·10⁻⁵. Correct.

### 2.4 Far cut, dichotomy, proof of Theorem 1 (§12)
- **Proposition 12.1.** (12.3): on (ρ,2ρ), h ≤ h(2ρ) < (2^a−1)M ≤ (r/ρ)^aM; on [2ρ, λρ/2] directly from (12.2) (note
  2ρ ≤ λρ/2 since λ ≥ 8τ ≥ 16); constant beyond. (12.4): Tonelli with r^{1−s} = (s−1)∫_r^∞v^{−s}dv; (s−1)/(s−1−a) ≤ 2 iff
  2a ≤ s−1. (3τ)^aM ≤ 3^aτ^{a−s}ΛT^s ≤ ΛT^s since τ^{s−a} ≥ 2 > 3^a (this part does not use (12.2)). ‖ν′‖ = h(3T) ≤
  (3τ)^aM; Corollary 9.12 with L = T and monotonicity give 𝒢 ⊂ [T,2T], |𝒢| ≥ T/2, Y_{ν′} ≤ Υ on 𝒢. Lemma 10.1 applies with
  R₀ = 3T < 4T ≤ λρ/2. (ii) Mixed pairs: r_y > T ≥ 2ρ, |x−y| ≥ r_y/2, |x−m| ≤ ρ + 2T < 3r_y, so
  |c| ≤ ¼(r_y/2)^{1−s} + (3/2)r_y(r_y/2)^{−s} = (13/4)2^{s−1}r_y^{1−s}; with (12.4) at u = T, both orders give
  13·2^{s−1}τ^aT^{1−s}M². Pairs in 𝒜² with r_x < r_y and c ≠ 0: r_x < 2T, r_y > T, |x−m| < 4T. If |x−y| < T, then
  r_y < 3T, both points are in 𝒜 ∩ B̄(p,3T), |c| ≤ (9/4)T|x−y|^{−s}|Δψ|, and Tonelli gives (9/4)TΥ. If |x−y| ≥ T:
  |c| ≤ (9/4)|x−y|^{1−s}, ≤ (9/4)T^{1−s} for r_y ≤ 4T and ≤ (9/4)2^{s−1}r_y^{1−s} for r_y > 4T; with h(2T) ≤ (2τ)^aM,
  h(4T) ≤ (4τ)^aM and (12.4) at u = 4T this is (9/4)(2τ)^aM·τ^aT^{1−s}M(4^a + 2^{2a+2−s}) ≤ 13τ^{2a}T^{1−s}M² (4^a ≤ 2,
  2^{2a+2−s} ≤ 2 iff 2a ≤ s−1, 9·2^a ≤ 9√2 < 13). Doubling and τ^a ≤ τ^{2a} give (ii). (iii) (M3) with r = 2T and
  ∫|y−p|²ψ ≤ ρ²M + 4T²h(2T) ≤ (1 + 4·2^aτ^{2+a})ρ²M ≤ (1+6τ^{2+a})ρ²M. Agrees; all elementary inequalities verified on a
  grid of 0 < a < a_*(s) for several s (`constants_check.py`).
- **Theorem 12.5.** λ ≥ 8τ holds by a wide margin. If (12.2) holds: |Cross| ≤ 2^{−2−s}ρ^{1−s}M² + (13·2^{s−1}+26)τ^{2a+1−s}
  ρ^{1−s}M² ≤ 2^{−1−s}ρ^{1−s}M² (first condition of (12.6), Z_s = 2^{2+s}(13·2^{s−1}+26)); then
  I_> ≥ D/(s2^{2s+2}(1+6τ^{2+a})ρ) = 2(3s+4)D/(λρ), and Lemma 11.1 at R = λρ/2 gives the contradiction. The admissible τ:
  (a) (9/2)·3^{2a}A_sτ^{2a}T^{1−s}M² ≤ (27/2)A_sτ^{2a+1−s}ρ^{1−s}M², and τ^{s−1−2a} ≥ 27·2^{s+1}A_s suffices.
  (b) log₂(ΛT²/((3τ)^aM)) ≤ ℓ + 2log₂τ, so 216(13056 + 12800ℓ + 25600log₂τ) ≤ τ^{1−2a} suffices; with
  log₂τ ≤ log₂C_a + (1+ℓ)/(1−2a), the left side is ≤ 216(1+ℓ)(25856 + 25600/(1−2a) + 25600log₂C_a) ≤ (1+ℓ)C_a^{1−2a} (uses
  13056 + 12800ℓ ≤ 25856(1+ℓ) and log₂C_a ≥ 1); C_a exists since C^{1−2a} beats a logarithm. (c) The exponents of τ and
  ρ are −(1−as)/(s−1) and 1−s, and 3^{as/(s−1)} ≤ 3. Agrees. Recomputed for s = 1.5, a = 0.2: log₁₀τ = 68.0,
  log₁₀λ = 153.3 (§1.4 says "about 10⁶⁸ and 10¹⁵³").
- **Proof of Theorem 1.** (12.8) Λ/D(p,t_i) ≤ C₀t_i^{s−a} with C₀ = Λρ₀^a/M₀. (i): µ(B(0,2t_i)) ≥ M_i gives
  liminf ≥ (2ρ₀)^{−a}M₀ along R = 2t_i. 1 < s < 2: a = b(1+s)/(1+b) gives a/(1+s−a) = b, and a < (s−1)/2 iff
  b(s+3) < s−1; λ(s,b) = λ(s,a) depends only on (s,b). s = 2: λ_i = 2560(1+6τ_i^{2+a}) ≤ 7·2560τ_i^{2+a}; C₀t^{2−a} ≥ Λ/D₀ ≥ 1
  for t ≥ ρ₀; C_ε < ∞; for b < 1/5, a ∈ (3b/(1+b), ½) and ε = a/b − 3 + a > 0 give a/(3−a+ε) = b. s > 2: τ_i ≤ τ̄(Λ/D_i)^ϑ,
  t_{i+1} ≤ C′t_i^{1+(s−a)(1+(2+a)ϑ)}, and at the maximizing a the exponent is b_*(s) itself (so the proof gives slightly
  more than stated for s > 2). (ii)/(iii): the bounds are monotone in M₀, D₀ (non-decreasing) and C₀ (non-increasing),
  which I checked in each of the three cases (for s = 2 through C_ε, which is increasing in C₀ because C₀t^{2−a} ≥ 1), so
  ρ₀ = 1, M₀ = D₀ ≥ 1, C₀ ≤ Λ give c = c(s,b,Λ); R = 1 by µ(B(0,1)) ≥ 1. Agrees.
- **b_*(s).** Bounded scalar optimization of the printed quotient (`constants_check.py`): b_*(2.5) = 0.025036,
  b_*(3) = 0.010490, b_*(4) = 0.0033157 (argmax a = 0.2427, 0.1863, 0.1318); the printed values 0.025, 0.0105, 0.0033 are
  correct roundings and, as §13.2(h) says, lower bounds for the maxima. b_*(1.5) = 1/9, b_*(2) = 1/5. The quotient tends
  to 0 at both ends of (0, 1/s) (ϑ_{s,a} → ∞ as a → 1/s), so the maximum exists; 0 < b_* < a_* < s/2 holds (b_* < a
  < 1/s for s > 2; (s−1)/(s+3) < (s−1)/2; 1/s < s/2 for s > √2). As s ↓ 2 the s > 2 formula tends to 1/5 (slowly:
  b_*(2.01) = 0.152), consistent with b_*(2) = 1/5.

Numerical check of the Cross bounds (`code_audit2_v2/cross_bounds_check.py`): exact double sums for atomic measures in ℝ³
with adversarial annuli (dense blobs, radial filaments, radial chains, thin shells, uniform), 𝒢 chosen as the half of the
window with the smallest exact cut energy, and sup_𝒢 Y in place of Υ (atomic measures are not nice). Proposition 10.7(ii)
(s = 1.2, …, 2.5): max |Cross|/bound = 0.11. Proposition 12.1(ii) with masses placed to satisfy (12.3) (asserted in the
script), (s,a) = (1.5,0.2), (1.8,0.35), (2,0.45), (2.5,0.3), (3,0.25), τ = 2, 6: max ratio 0.0037.

**Conclusion of §2: no mathematical error found in §§9–12.** Every statement is proved as written, with the printed
constants.

## 3. Scope and credit

- **New result, modestly claimed.** Abstract ("a power lower bound, the first one as far as we know"), §1.3 ("As far as we
  know, before this paper none of the statements (P′), (P), (U), (Q_JN), (Q_s) had been proved … what was known is that
  µ(ℝ^d) = ∞"), §1.6 credits (Theorems 1, 2, Corollary 11.2, Propositions 10.7, 10.8, 12.1, Theorem 12.5 "new as far as we
  can tell"; Lemma 10.1 a localization of [JN2, Prop. 10.2]; the cut lemmas "routine estimates of maximal function type",
  novelty only in their use; Lemma 11.1 "an elementary layer cake estimate"). This matches hostile audit B §6 and the
  coordinator's verdict in `AUDIT.md`. A fresh arXiv API search (2026-12-08; abstracts with "reflectionless" and "Riesz" or
  "Calderón", and "reflectionless" with "growth", newest first) finds no new relevant work; the only recent related paper
  is [CLL], which assumes a lower bound.
- **Question 10.4 and (Q_s) open.** Stated in the abstract, §1.1 (last paragraph), §1.3 (last sentence), §1.4 (after
  Theorem 1), §1.7 and §13 (first sentence). The exponents b_*(s) < a_*(s) ≤ ½ < s/2 make this correct for every s > 1.
- **Limit of the method.** §1.7 points to Remark 12.9, which is labelled heuristic and not used, explains 2a < s−1 (cut and
  far terms of order τ^{2a+1−s}), as < 1 for s > 2 (sharpness of Lemma 9.9, Remark 9.10(b)), and the loss
  b = a/(1+s−a) from Lemma 11.1, and ends with "We do not claim that other test functions cannot give larger exponents."
  The paragraph after Problem 2 adds that a/(1+s−a) > s/2 needs a > s(s+1)/(s+2) (checked). Adequate.
- **Constants.** "astronomically large but finite and explicit" in the abstract, §1.4 (with τ ≈ 10⁶⁸, λ ≈ 10¹⁵³ for s = 1.5,
  a = 0.2, recomputed) and §1.7. Correct.
- **Version-1 credits** intact (see §1 above); [CLL] described neutrally, its extra L²-boundedness condition stated.
- **Bibliography.** [JN1] and [JN2] checked against Crossref (titles, authors, J. Anal. Math. 135 (2018), no. 2, 599–638;
  J. Eur. Math. Soc. 21, no. 2, 549–583, issue date 2018-11-02 in Crossref, volume 21 = 2019 as printed). [CLL] checked on
  the arXiv abstract page and API: title as printed, authors Lu Chen, Haolin Liu, Hongyu Liu, v1 of 2026-09-26; its
  abstract confirms the assumed "lower mass bound at large scales about one point". Every reference to Jaye–Nazarov's
  Lemma 10.1, Proposition 10.2 and (10.1) carries an explicit [JN2, …] citation, so there is no clash with the paper's own
  Lemma 10.1 in §10.
- **Numbering** of the compiled paper agrees with the label map of `STATUS.md` (§§9–12 and the lettered results).

## 4. Items flagged in `STATUS.md` (version 2)

1. **Proposition 10.8** (hostile-audit only): re-derived in full (§2.2 above); correct, with the printed η₂, c₂(s), c₁, C_*.
   Not used for Theorems 1, 2; its uses are consistent.
2. **Remark 9.10(a), (b)**: both computations re-derived (§2.1); correct.
3. **Remark 9.7(a)** (constant 1 + 9·2^{s+4}/(1−2^{s−2}) with Vitali constant 3; lower bound 1/(2(2−s)) for 15/8 ≤ s < 2) and
   **Remark 9.7(b)** for s = 2 (harmonic sum): correct (§2.1).
4. **Theorem 2 for 8 ≤ λ < 16**: correct (§2.2).
5. **Lemma 9.4, Corollary 9.12**: correct (§2.1).
6. **§13.1(d)**: ∫Y_ν dt = ∬(r_y−r_x)_+|x−y|^{−s} (Tonelli); for a uniform ball of radius ε at distance ≥ 2ε from p the
   integral is ≍ ‖ν‖²ε^{1−s} (upper bound by |r_y−r_x| ≤ |x−y|, lower bound from the positive proportion of nearly radial
   pairs), Y_ν vanishes off an interval of length 2ε, so the loss factor is of order (L/ε)^{s−1}. Correct; not used.
7. **Remark 12.9**: heuristic, labelled, not used; content checked (§3).
8. **b_*(2.5), b_*(3), b_*(4)**: recomputed by optimization, 0.025036, 0.010490, 0.0033157; printed roundings correct.
9. **Changed text in §§1–8**: read in full; the abstract, §1.1, §1.3 ((U) and the last paragraph), §1.5 (last paragraph),
   §1.6, §1.7, §1.8, (M2), Remark 8.1(d), Remark 8.2(c) are accurate. The dependency claim of §1.8 ("apart from remarks,
   they depend on the earlier sections only through Section 2 and Lemma 3.1") is right: §§9–12 use (M1)–(M3), Lemma 3.1,
   and only Remarks 10.4 and 10.10(b) refer to §§7–8.
10. Version-1 flagged items: unchanged text (diff in §1 above).

Also checked: the `STATUS.md` md5 values of `main.tex`, `main.pdf` and of the six source files; 25 pp.; PDF metadata; the
claim that the build is clean; and `code/`: all nine scripts rerun in a /tmp copy reproduce their stored outputs byte for
byte, and the numbers quoted in §13.2(a)–(h) are those outputs (e.g. (e) largest ratio 0.400 < 0.41; (f) 67.35, 1.26·10⁻⁴,
721.48, −654.13; (g) 1.089 to 3.093; (h) as in `constants_output.txt` and `farcut_constants_output.txt`). With
`SOURCE_DATE_EPOCH` set to the recorded build time (2026-12-08 17:28:52 UTC) and `FORCE_SOURCE_DATE=1`, the rebuild
reproduces `main.pdf` byte for byte (md5 e88870248c097b67c08643f2d0941833).

## 5. Issues and fixes

No mathematical error. Two required fixes, both local wording; neither changes a statement's content, a constant or a proof.

**Fix 1 (required; §13.2(d), `main.tex` l. 1122).** As printed, §13.2(d) says that the median ratio "was at most 6.9 for
all these measures", where "these measures" include the uniform ones, and then that "for the uniform measure on the
interval" the ratio is 19.3 at s = 1.95. Read literally this is a contradiction. The two sentences in fact refer to
different measures: the tests use 1500 equally spaced atoms, which give 5.8653 at s = 1.95 (`cut_lemma_tests_output.txt`),
while 19.3 is the exact value for the continuous length measure. For s close to 2, most of that value comes from pairs closer
than the spacing of the atoms: with spacing L/1500, the pairs at distance < L/1500 contribute about 13.9 of the 19.34. Replace

> For the uniform measure on the interval the ratio equals $((1/4)^{2-s}+(3/4)^{2-s}-1)/((s-1)(2-s))$, which is $19.3$ for
> $s=1.95$ and grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a)).

by

> For the uniform (length) measure on the interval itself the ratio equals $((1/4)^{2-s}+(3/4)^{2-s}-1)/((s-1)(2-s))$,
> which is $19.3$ for $s=1.95$ and grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a)); its approximation by $1500$ equally
> spaced atoms, one of the measures above, gives only $5.9$ for $s=1.95$, because for $s$ close to $2$ most of this value
> comes from pairs at distance less than the spacing of the atoms.

**Fix 2 (required; Proposition 12.1, `main.tex` l. 962).** Theorem 12.5 needs (3τ)^aM ≤ Λ(τρ)^s already in its hypothesis
(12.6), where Υ_s((3τ)^aM, τρ) is defined only for (3τ)^aM ≤ Λ(τρ)^s, and it cites Proposition 12.1 for this before (12.2)
is assumed. But Proposition 12.1 asserts the inequality only under its hypothesis (12.2). Its proof ("Since M ≤ Λρ^s, s−a > 1
and a < ½ …") does not use (12.2), so the statement should say so. Replace

> Then $(3\tau)^aM\le\Lambda T^s$, and there is a Borel set

by

> Then $(3\tau)^aM\le\Lambda T^s$ (this inequality holds without \eqref{eq:Ha}), and there is a Borel set

Optional suggestions (not required):
- O1 (§1.6, l. 263). "For $s\ge2$ the latter bounds are sharp, and for Theorem~\ref{thm:1} the cut is therefore placed far
  out." could suggest that the far cut is used only for s ≥ 2; it is used for every s > 1, and for 1 < s < 2 it gives much
  larger exponents than Theorem 2 with Corollary 11.2. Possible text: "For $s\ge2$ the latter bounds are sharp, and for
  Theorem~\ref{thm:1} the cut is therefore placed far out; for $1<s<2$ this also gives much larger exponents than
  Theorem~\ref{thm:2}."
- O2 (§13.2(d)). The median over one interval of length L gives only a lower bound for the constant of Lemma 9.2, which
  concerns all t ∈ ℝ. The exact global constant sup_L L^sY^*(L/2)/‖ν‖² can be computed just as easily (this audit's
  `cut_lemma_global.py`; largest atomic value 16.0 for 3000 equally spaced atoms, continuous uniform measure 62.1, at
  s = 1.95, all far below A_s).
- O3 (proof of Theorem 1, s > 2). At the maximizing a the proof gives the exponent b_*(s) itself, not only every b < b_*(s);
  a parenthesis could record this.

## 6. Verdict

**PASS WITH FIXES.** The analytic core is correct as written, and I re-derived each part independently: the cut lemma for
s < 2 and its failure for s ≥ 2, the Λ-nice cut lemmas (the logarithm at s = 2, the exponent s/(s−1) for s > 2) and their
sharpness, the radial virial identity and the virial inequality with a selected transition set, the light annulus lemma for
1 < s < 2 (Theorem 2), Proposition 10.8, the stall lemma and Corollary 11.2, the far-cut inequality under a slow profile, the
dichotomy with its three choices of τ, and the proof of Theorem 1, including (iii) and the formula and values of b_*(s).
Numerical tests (exact global cut-lemma constants on random and adversarial measures, exact Cross sums on adversarial
annuli, the recomputed constants) agree. Scope and credit are accurate: the power lower bound is presented as new as far as
we can tell; Question 10.4 and (Q_s) are declared open; the limit min{(s−1)/2, 1/s} is explained heuristically; the constants
are called astronomical; the version-1 material and credits are intact. The bibliography, the author line (tex and PDF
metadata), the single acknowledgment line and the clean, byte-reproducible build all check out. The two required fixes are
Fix 1 (§13.2(d) wording, l. 1122) and Fix 2 (Proposition 12.1, l. 962), with the exact texts in §5.

Status of this file: COMPLETE.

## Re-review of version 2, revision 1

Reviewed: revision 1, `main.tex` md5 def5dd6777232e9309c7583c82ec1763, `main.pdf` md5 0fea57a789323a170ba1bced23183cf2,
25 pp., against the audited version 2 in commit ce28f89 (`main.tex` md5 197bbc325e48643e7dba015c0ccb0772, recomputed).
I read `REVISIONS.md` ("Version 2, revision 1") and the version-2 part of `STATUS.md`. I did not read `AUDIT_paper_1_v2.md`.

- **Diff.** `git diff ce28f89 -- paper/reflectionless-growth/main.tex` changes exactly two source lines, 962 and 1122.
  Nothing else in `main.tex` changed, including the author line, the PDF metadata and the acknowledgment.
- **Fix 2 (Proposition 12.1, l. 962)** is applied verbatim: "Then $(3\tau)^aM\le\Lambda T^s$ (this inequality holds without
  \eqref{eq:Ha}), and there is a Borel set". Correct.
- **Fix 1 (§13.2(d), l. 1122)** is applied as a text combined with the other audit's fix for the same passage.
  - My clause from the semicolon on is verbatim ("its approximation by $1500$ equally spaced atoms, one of the measures
    above, gives only $5.9$ for $s=1.95$, because …").
  - My opening "For the uniform (length) measure on the interval itself" became "For the normalized length measure on the
    interval, the limit of equally spaced atoms,".
  - In the list of tested measures, "uniform," became "$1500$ equally spaced atoms,".
  - I checked the combined text against `code/cut_lemma_tests.py` and its output:
    - the "uniform" family is `uniform(a, b, 1500)`: 1500 atoms of mass 1/1500 at the midpoints of 1500 equal subintervals,
      i.e. equally spaced;
    - the one on the interval itself gives the median ratio 5.8653 at s = 1.95, hence "5.9";
    - the normalized length measure is the weak limit of these atomic measures, and for s < 2 the discrete cut energies
      converge to its value;
    - the formula, "19.3" and "grows like $(2-s)^{-1}$" are unchanged;
    - "6.9 for all these measures" remains true;
    - the contradiction that Fix 1 addressed is gone.
  - Correct.
- **Build.** A /tmp copy of `main.tex` builds with four pdflatex passes, each with exit code 0. The final log has no warnings,
  no over- or underfull boxes and no undefined references, the `.aux` file is unchanged by a fifth pass, and the PDF has
  25 pp. With `SOURCE_DATE_EPOCH` set to the recorded build time (2026-12-08 17:59:56 UTC) and `FORCE_SOURCE_DATE=1`, the
  rebuild reproduces `main.pdf` byte for byte (md5 0fea57a789323a170ba1bced23183cf2). The extracted text differs from that of
  the version-2 PDF only in the two edited passages, and the first line of every page is the same as in version 2.
- **Records.** The md5 values in `STATUS.md` (current version and "Version 2, revision 1") and in `REVISIONS.md` match the
  files. The md5 recorded for this report (fe52879b…) was that of this file before this section was appended.

**Re-review verdict: PASS.**

