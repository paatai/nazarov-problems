# Paper audit 1 — version 2 of `paper/reflectionless-growth/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2_v2.md` and `code_audit2_v2/` not read). Scratch: `code_audit1_v2/`.
Date: 2026-12-08.

Audited files: `main.tex` md5 197bbc325e48643e7dba015c0ccb0772 (1145 lines), `main.pdf` md5
e88870248c097b67c08643f2d0941833 (25 pp.), "Power growth of reflectionless measures for Riesz transforms". Version 1 for
comparison: `main.tex` at commit d63dcc8, md5 00953388ee6fb597b30dcfd38bf2bc40 (extracted with `git show` into /tmp).

Verification sources, md5 checked against the "# Version 2" section of `STATUS.md` (all equal):
`targets/reflectionless-growth/AUDIT.md` a98524957c2f35d62fecb91813b525d5, `constructor_B.md` 2762f20b12b4c7e837be518addc80bcc,
`audit_hostile_B.md` ddd70f60923e41a35f544d06f9ffbe6a, `blind_reconstruction_B1.md` 146c0b6ba1c629674f2dd79e31ec53d1,
`blind_reconstruction_B2.md` c031fabe952226998bc800d057817b0d, `NOTE.md` 783bd574e529e9ccff13fe6dae70b5dd.

## Verdict

**PASS WITH FIXES** — one required fix (R1, a wording ambiguity in the numerical section §13.2(d)); no mathematical error.

Every new statement and proof in §§1.4 and 9–13 was checked line by line, and every constant was recomputed (by hand and with
`code_audit1_v2/check_constants_v2.py`). Theorem 1 (all three parts and the explicit bound for 1 < s < 2), Theorem 2 (including
8 ≤ λ < 16), the cut lemmas (Lemmas 9.2, 9.4, 9.8, 9.9, Corollary 9.12), the radial virial identity (Lemma 10.1), Propositions
10.7, 10.8 and 12.1, the stall lemma (Lemma 11.1), Corollary 11.2, the dichotomy (Theorem 12.5) and the passage to all large R
are correct as stated, with complete proofs. Proposition 10.8 (hostile audit only) was re-derived completely and is not used in
the proofs of Theorems 1 and 2. The fixes B1–B4 of hostile audit B are applied. §§2–8 are unchanged from version 1 except for
the three passages listed in `STATUS.md`. Scope, credits, bibliography, author line, metadata and acknowledgment are as required.
The PDF compiles from `main.tex` in /tmp without warnings and, with the original timestamp, reproduces `main.pdf` byte for byte.

Required fix: **R1** (§6 below). Optional suggestions: O1–O3 (§7). Non-blocking remarks on `STATUS.md`: §8.

## 1. New statements and proofs, line by line

### §9 Cut lemmas
- **Lemma 9.4 (dyadic decomposition), (9.3), (9.5), (9.6).** Pairs with |x−y| ≥ L give ≤ ‖ν‖²L^{−s}. For the others there is exactly
  one k with δ_{k+1} ≤ |x−y| < δ_k, and 0 ≤ t − r_x < δ_k, 0 < r_y − t < δ_k, so both points lie in the shell counted by n_k(t);
  the kernel is ≤ 2^sδ_k^{−s}, which gives (9.5); under the density bound the inner integral is ≤ ν(B(x,δ_k)) ≤ Λδ_k^s, which
  gives (9.6). (9.3) is Tonelli; lower semicontinuity of n_k is Fatou. Correct for every t, as stated.
- **Lemma 9.2.** With c_k = (1−2^{−γ})2^{−γk} (sum 1) some k has n_k > α_k; Chebyshev and (9.3) give
  |E_k| ≤ 2^{1+s/2}2^{−γk/2}(A_s−1)^{−1/2}(1−2^{−γ})^{−1/2}L (I re-derived δ_k^{1−s/2} = 2^{−γk}L^γ and γ + s/2 = 1); summing,
  the stated A_s = 1 + 2^{4+s}/((1−2^{−γ})(1−2^{−γ/2})²) makes the total exactly L/2. Correct. A_{1.5} = 4.129·10⁴ (paper
  ≈ 4.1·10⁴); A_s(2−s)³ → 6.15·10³ as s → 2 (paper: A_s ≍ (2−s)^{−3}).
- **Remark 9.7(a).** n_k ≤ 2δ_kσ*(t) and Σδ_k^{2−s} = L^{2−s}/(1−2^{s−2}) give the displayed pointwise bound; {σ* > α} is open and
  the finite Vitali lemma gives |{σ* > α}| ≤ 3‖ν‖/α; the threshold 1 + 9·2^{s+4}/(1−2^{s−2}) corresponds exactly to σ* > 6‖ν‖/L,
  a set of measure ≤ L/2. Correct. Segment example: the double integral equals (v₁^{2−s}+v₂^{2−s}−L^{2−s})/((s−1)(2−s)) (re-derived),
  each v_i^{2−s} ≥ (L/8)^{2−s}, and 2·8^{s−2} − 1 ≥ ½ iff s ≥ 1.8617, so 15/8 works; the t form an interval of length 3L/4 > L/2;
  hence the constant is ≥ 1/(2(2−s)). Correct; "this order is optimal" is justified.
- **Remark 9.7(b).** Consecutive atoms give N^{s−2}‖ν‖²L^{−s} on a set of measure (N−1)L/N > L/2 (N ≥ 3). For s = 2: for
  N/8 ≤ j₀ ≤ 7N/8 − 1 and h ≤ N/8 the h pairs (i, i+h), j₀−h+1 ≤ i ≤ j₀, are all inside the chain; Σ_{h≤N/8}1/h ≥ log(N/8); the
  admissible t have measure ≥ (3/4 − 7/(4N))L > L/2 for N ≥ 8 (checked also for N = 8, …, 17 by counting). Correct.
- **Lemma 9.8 (s = 2).** ∫H′ = 16Λ‖ν‖δ_{k_*} ≤ 16‖ν‖²/L since 2^{k_*} ≥ ΛL²/‖ν‖ (also when k_* = 1); |{H′ > Y₀/4}| ≤ L/4;
  on E, H > ¾Y₀ − ‖ν‖²L^{−2} ≥ ½Y₀, so some k < k_* has n_k > ((256+12800k_*)/(8k_*))^{1/2}(‖ν‖/L)δ_k ≥ 40(‖ν‖/L)δ_k;
  Vitali 5r with disjoint radial shells gives |E| ≤ 10Σδ < L/4. Correct.
- **Lemma 9.9 (s > 2).** δ_* ≤ L, the identities for Y₀ and ‖ν‖²L^{−s} ≤ Y₀/A′_s, ∫H′ ≤ 2^{s+2}LY₀/A′_s, H > Y₀/2, Σc_k ≤ 1 and
  ‖ν‖Y₀^{−1/2}δ_*^{−γ} = (A′_s)^{−1/2}L all re-derived. The per-k bound with 2^{s+1/2} is valid (the exact power is
  2^{3s/4+1} ≤ 2^{s+1/2} for s ≥ 2; the paper drops 2^{−γ/2} ≤ 1, as it says); the second branch of A′_s gives exactly L/4. Correct.
- **Remark 9.10(a) (sector, s = 2).** Density bound, ‖ν‖ = (3/(2π))ΛLw ≤ ΛL², |x−y|² ≤ (r₂−r₁)² + 4w², the interval of r₁ of
  length u for u ∈ [2w, L/8] and t ∈ [9L/8, 15L/8], and the constant (Λ²w²/π²)·½log(L/(16w)) = (2/9)log(L/(16w))‖ν‖²/L² all
  re-derived; L/(16w) = 3ΛL²/(32π‖ν‖). Correct; the logarithm of Lemma 9.8 cannot be removed.
- **Remark 9.10(b) (chain of k-discs, s > 2; the paper's example, flagged).** Each Δ_j carries (Λ/2)w^s; distinct discs are ≥ 2w
  apart; r ≤ w: ≤ (Λ/2)w^{s−k}r^k ≤ Λr^s since k ≥ s; r > w: at most (r+w)/(2w)+1 < 2r/w discs (centres on a line, spacing 4w,
  within r+w of x), mass < Λrw^{s−1} ≤ Λr^s; N ≤ 5L/(16w) gives ‖ν‖ ≤ (5/32)ΛLw^{s−1}; Δ_j^± ⊂ Δ_j have mass 4^{−k}(Λ/2)w^s and
  radii as stated; R_{N−1} > 2L − 4w ≥ 7L/4; the two cases t < R_j + w/4 and t ≥ R_j + w/4 (then j ≤ N−2) are exhaustive; the
  pair distances are ≤ 3w/2 and ≤ 11w/2; with w^s ≥ (‖ν‖/(ΛL))^{s/(s−1)} the final bound has exactly the exponents of Lemma 9.9,
  and ΛL^s/‖ν‖ ≥ (32/5)(L/w)^{s−1}. Correct; it proves that the power of ΛL^s/‖ν‖ in Lemma 9.9 cannot be decreased.
- **(9.11) and Corollary 9.12 (packaging flagged).** k_* ≤ 1 + log₂(ΛL²/‖ν‖) when ‖ν‖ ≤ ΛL² gives 256 + 12800k_* ≤
  13056 + 12800log₂(ΛL²/‖ν‖); the derivative m(26112 + 25600log₂(X/m) − 12800/ln2) is positive (26112 − 12800/ln 2 = 7645.5).
  For s ≠ 2 monotonicity is clear, and the hypotheses of Lemmas 9.2 and 9.9 are met. Correct.

### §10 The light annulus lemma
- **Lemma 10.1.** The hypotheses of Lemma 3.1 hold (θ = 1 on the open ball B(p,R_Ω), which contains the compact set supp F_k;
  {θ = 1} = Ω). The algebraic identity (a−b)·(ψ(x)a − ψ(y)b) = ½|a−b|²(ψ(x)+ψ(y)) + ½(|a|²−|b|²)(ψ(x)−ψ(y)) and the sign of
  K(x−y)·(F(y)−F(x)) re-derived, so the first term is −Main − Cross; absolute convergence by (M1); (10.3) from
  ||a|²−|b|²| ≤ |x−y|(|x−y| + 2min{|a|,|b|}). Correct. Remark 10.4: Proposition 7.1's ψ has support B̄(p,2ρ) ⊂ B(p,3ρ) and the
  same Ω, so (10.2) is (7.2). Correct.
- **(10.5), (10.6).** Correct, including |ψ_𝒢(x)−ψ_𝒢(y)| ≤ min{1, |x−y|/|𝒢|} and supp ψ_𝒢 ⊂ B̄(p, sup 𝒢).
- **Proposition 10.7.** |m−p| ≤ (1+4η)ρ ≤ 2ρ; (i) Main ≥ ½(2ρ)^{1−s}M²; (ii) mixed pairs: ψ(y) ≠ 1 forces r_y > 2ρ, |x−y| > ρ,
  |x−m| ≤ 3ρ, so |c| ≤ (7/4)ρ^{1−s}; 𝒜² pairs: min{|x−m|,|y−m|} ≤ 6ρ and the Tonelli step gives 6ρY*; the first term is
  ≤ ¼|𝒢|^{1−s}μ(𝒜)² for 1 ≤ s ≤ 2 and ≤ ρY* + 2^{−1−s}η²ρ^{1−s}M² for all s; (iii) (M3) with r = 4ρ and the minimality of m.
  Correct, both forms of (ii).
- **Theorem 2.** λ ≥ 16: 𝒢 from Lemma 9.2 with L = 2ρ (also when μ(𝒜) = 0), (7/2)η ≤ 2^{−2−s} and (¼ + 6·2^{−s}A_s)η² ≤ 2^{−2−s}
  by the two branches of η_*, then Main − |Cross| ≥ 2^{−1−s}ρ^{1−s}M², |Far| ≤ s2^{s+2}ρ²MI_>, so I_> ≥ c₁D/ρ, and (M2) gives
  D ≤ (C_*/λ)S. **8 ≤ λ < 16 (flagged):** D(p,ρ) ≤ (λ/2)^sS(p,λρ/2) ≤ 8^sS ≤ (2^{3s+4}/λ)S, and 2^{3s+4} ≤ C_* because
  s(s+1) − 2^s ≥ 0 on [1,2] (zero at s = 1, increasing). Correct; this case does not even use the light-annulus hypothesis.
  η_*(1.5) = 1.0045·10⁻³ (paper ≈ 1.0·10⁻³); η_*(s)(2−s)^{−3/2} → 2.6·10⁻³ (paper: η_* ≍ (2−s)^{3/2}).
- **Proposition 10.8 (flagged: hostile audit only).** Re-derived completely. s = 2: 4Λρ²/μ(𝒜) = 4Λ/(ηD) ≥ 4, so
  k_* ≤ 3 + ℓ + log₂(1/η); η ↦ η²(α + βlog₂(1/η)) is increasing on (0, 0.6) since 2log₂(1/0.6) = 1.474 > 1/ln 2 = 1.443;
  log₂(10⁴) = 13.29 ≤ 13.3 and log₂(1+ℓ) ≤ 1+ℓ give 3 + ℓ + log₂(1/η₂) ≤ 16.8(1+ℓ); 12800·16.8 = 215040; the bracket is
  ≤ 3.3·10⁻³ + 4·10⁻⁴ ≤ 1/8 (numerically its maximum over ℓ is 3.48·10⁻³). s > 2: the exponent of ρ in 7ρY* is
  1 − s/(s−1) − s(s−2)/(s−1) = 1 − s, and the two branches of c₂ make each of the three terms ≤ 2^{1−s}/12 (numerically the
  third term attains exactly 2^{1−s}/12 when the second branch is active). c₁ = 1/256, C_* = 1536 at s = 2. Correct.
  It is cited only in §1.4, §1.6 (credits), §1.7 (scope), Remark 8.1(d), Problem 1 and the paragraph after it — never in §§11–12,
  so the proofs of Theorems 1 and 2 do not depend on it.
- **Remark 10.10.** (a) is an accurate reading of the proof. (b) λ₀ = s(s+2)2^{2s+5} > C_* (ratio 2(s+2)/(s+1)); Theorem 2 gives
  (LAL) for every λ ≥ 8 as Theorem E requires; a₀(1.5) = 1.54·10⁻⁴ (paper ≈ 1.5·10⁻⁴). Correct.

### §11 Growth for all large radii (1 < s < 2)
- **Lemma 11.1.** Tail beyond NR by (M2) with S ≤ Λ: ≤ (s+1)D/(2R); layer cake on (R, NR] with μ(B̄(p,u)) ≤ Du^s:
  ≤ D/(NR) + (s+1)D/R, and D/(NR) ≤ D/(2R); total (3s+4)D/(2R). Correct.
- **Corollary 11.2.** First alternative: (λ₀/2)^{a₀} = 1+η_*. Second: Theorem 2 with λ₀ ≥ 16 and Lemma 11.1 with R = λ₀ρ/2 would
  force λ₀ ≤ (3s+4)s2^{2s+3}, false since λ₀ = (4s+8)s2^{2s+3}; a₀ < 1 < s. Iteration: t_{i+1} ≥ λ₀t_i/2, the bound
  t_{i+1} ≤ (λ₀Λρ₀^{a₀}/M₀)t_i^{1+s−a₀}, and the final exponent bookkeeping (b₀(1+s−a₀) = a₀, −a₀ + b₀(s−a₀) = −b₀) re-derived.
  Correct. Remark 11.3: λ₀(1.5) = 1344, a₀ = 1.542·10⁻⁴, b₀ = 6.17·10⁻⁵ (paper 6.2·10⁻⁵). Correct.

### §12 The far cut and Theorem 1
- **Proposition 12.1.** (12.3): the four ranges of r, including ρ < r < 2ρ via 2^a − 1 ≤ 1 ≤ (r/ρ)^a. (12.4): Tonelli and
  (s−1)/(s−1−a) ≤ 2 ⟺ 2a ≤ s−1. (3τ)^aM ≤ 3^aτ^{a−s}ΛT^s ≤ ΛT^s. 𝒢 from Corollary 9.12 with L = T and monotonicity of Υ_s
  (‖ν′‖ = h(3T) ≤ (3τ)^aM ≤ ΛT^s). Lemma 10.1 applies (supp ψ ⊂ B̄(p,2T) ⊂ B(p,3T), 3T < 4T ≤ λρ/2). (ii): mixed pairs
  |x−y| ≥ r_y/2, |x−m| ≤ ρ + 2T < 3r_y, |c| ≤ (13/4)2^{s−1}r_y^{1−s}, total 13·2^{s−1}τ^aT^{1−s}M²; 𝒜² pairs with r_x < r_y:
  r_x < 2T, r_y > T, |x−m| < 4T; |x−y| < T gives r_y < 3T and the bound (9/4)TΥ; |x−y| ≥ T gives |c| ≤ (9/4)|x−y|^{1−s} and
  (9/4)2^a(4^a + 2^{2a+2−s}) ≤ 13 (numerical maximum over the admissible (s,a): 12.73). (iii): (M3) with r = 2T and
  4·2^a ≤ 6. Correct.
- **Theorem 12.5.** λ ≥ 8τ; under (12.2) and (12.6), |Cross| ≤ 2^{−1−s}ρ^{1−s}M², I_> ≥ 2(3s+4)D/(λρ), contradiction with Lemma 11.1
  at R = λρ/2 (strict, D > 0). The admissible τ: (a) (9/2)·3^{2a}A_sτ^{2a}T^{1−s}M² and τ^{s−1−2a} ≥ 27·2^{s+1}A_s;
  (b) log₂(ΛT²/((3τ)^aM)) ≤ ℓ + 2log₂τ, the condition τ^{1−2a} ≥ 216(13056 + 12800ℓ + 25600log₂τ), and the comparison with
  (1+ℓ)(ξ₀ − Z₂ + ξ₁log₂C_a) term by term (25856 = 13056 + 12800); (c) M^{s/(s−1)} = M²(Dρ^s)^{−(s−2)/(s−1)}, the exponents
  −(1−as)/(s−1) of τ and 1 − s of ρ, 3^{as/(s−1)} ≤ 3. All correct. log₁₀τ = 68.0 and log₁₀λ = 153.3 for (s,a) = (1.5, 0.2)
  (paper: about 10⁶⁸ and 10¹⁵³).
- **Proof of Theorem 1.** (12.7), (12.8) and the bound between consecutive t_i are correct. (i): (2t_i)^{−a}μ(B(0,2t_i)) ≥
  (2ρ₀)^{−a}M₀. 1 < s < 2: a = b(1+s)/(1+b) gives a/(1+s−a) = b and a < (s−1)/2 ⟺ b < (s−1)/(s+3); λ(s,b) depends only on
  (s,b); the explicit bound is correct for every p, ρ₀ and R ≥ ρ₀ (trivial when M₀ = 0). s = 2: λ_i = 2560(1+6τ_i^{2+a}),
  C₀t^{2−a} ≥ Λ/D₀ ≥ 1, C_ε finite, and a ∈ (3b/(1+b), ½), ε = a/b − 3 + a give the exponent b (b < 1/5 makes the interval
  nonempty). s > 2: τ_i ≤ τ̄(Λ/D_i)^ϑ, t_{i+1} ≤ C′t_i^{1+(s−a)(1+(2+a)ϑ)}, and the maximizing a gives b′ = b_*(s) > b.
  (ii): μ(B(0,R)) ≥ sup_{ρ₀≤R′<R}μ(B̄(0,R′)) for R > max{ρ₀,1}. (iii): with ρ₀ = 1, M₀ = D₀ ≥ 1 and C₀ ≤ Λ; the bounds are
  non-decreasing in M₀, D₀ and non-increasing in C₀ (C_ε and C′ increase with C₀), and setting M₀ = D₀ = 1, C₀ = Λ is consistent;
  min{c′,1} handles R = 1. Correct, with c depending only on (s, b, Λ) and not on d.
- **b_*(s).** For 1 < s ≤ 2 the definitions are consistent with the proof (b_*(2) = 1/5 is the s = 2 case; b_*(s) → 1/5 as s → 2⁺).
  For s > 2 the formula is the one of blind B2 (κ = (2+a)ϑ). Fine maximization (bounded scalar search, and a grid of 2·10⁶ points):
  b_*(2.5) = 0.025036, b_*(3) = 0.010490, b_*(4) = 0.003316 — the quoted 0.025, 0.0105 and 0.0033 are correct to the digits shown
  (flagged item 8). 0 < b_*(s) < a_*(s) < s/2 holds.
- **Remark 12.9** is labelled heuristic and not used; it contains no cone remark (fix B3).

### §13 Open problems
- Problems 1 and 2 and the comments are accurate: a/(1+s−a) > s/2 ⟺ a > s(s+1)/(s+2); the iteration remark after Problem 2 is
  correct (any finite λ suffices for growth along a sequence).
- **§13.1(d) (flagged).** ∫Y_ν dt = ∬(r_y − r_x)_+|x−y|^{−s} by Tonelli; for a uniform ball B(c,ε) with |c−p| ≥ 2ε the integral is
  ≤ ∬|x−y|^{1−s} ≍ ‖ν‖²ε^{1−s}, and ≳ ‖ν‖²ε^{1−s} because ∇r_z makes an angle ≤ 30° with (c−p)/|c−p| on the ball, so r_y − r_x ≥
  |x−y|cos 45° for a positive proportion of pairs; Y_ν vanishes off an interval of length 2ε; the loss factor (L/ε)^{s−1} follows.
  Correct as an order-of-magnitude illustration; stated as not used.
- **§13.2(d)–(h)**: the quoted numbers agree with the output files in `code/`: (d) maximum median ratio 6.88 (Cantor ratio
  0.45, s = 1.95), 19.342 for the length measure (my own evaluation of the formula), pointwise bound ratio ≤ 0.0475; (e) largest
  contribution-to-bound ratio 0.400 (44 ratios) < 0.41; (f) Main = 721.4826, Cross → −654.1287 after Richardson extrapolation,
  right side 67.3537, difference 1.26·10⁻⁴; (g) normalized cut energies between 1.089 and 3.093; (h) as recomputed in §12 above.
  See R1 for one wording problem in (d).

## 2. Is every result stated as proved verified or fully proved in the paper?
Yes. Theorem 1, Theorem 2 (λ ≥ 16), Lemmas 9.2, 9.8, 9.9, 10.1, 11.1, Propositions 10.7, 12.1, Corollary 11.2 and Theorem 12.5 are
in the coordinator's verified list of the second pass (hostile B + blind B1/B2, `AUDIT.md` 08:33 PT), and each is also proved in
full in the paper. The paper's own additions — Theorem 2 for 8 ≤ λ < 16, Lemma 9.4, Corollary 9.12, Remark 9.7(a) (constant with
Vitali constant 3 and the lower bound 1/(2(2−s))), Remark 9.7(b) for s = 2, Remark 9.10(b), Theorem 1(iii) at R = 1 — are fully
proved in the paper and I re-derived each of them. Proposition 10.8 is verified by hostile B only, is fully proved in the paper,
was re-derived completely here, and is not used for Theorems 1 and 2. Remark 12.9 and §13.1(d) are heuristic or illustrative and
say so. The statement of Theorem 1(ii) for s > 2 is in fact proved with b = b_*(s) itself (the maximum is attained); the paper
claims less, which is fine.

## 3. Fixes of hostile audit B
- B1: no reference to a non-existent lemma (no "Lemma 2.3" anywhere); sharpness is cited as Remark 9.7(b) and Remark 9.10.
- B2: ℓ = log₂(Λ/D) in both Proposition 10.8 and Theorem 12.5; no κ in §§9–13; the tail term is H′ and T is only the radius τρ;
  the annulus is 𝒜 and the constants are A_s, A′_s.
- B3: the cone remark is omitted; Remark 12.9 is heuristic and ends with "We do not claim that other test functions cannot give
  larger exponents."
- B4: c₂(s) = min{2^{1−s}/42, (2^{1−s+s/(s−1)}/(84A′_s))^{(s−1)/s}}, as in B4; part (b) checks the three terms.
- O1 (optional) is recorded in Remark 9.7(a) with Vitali constant 3 (valid, verified above); O2 (optional) is implemented
  (C_ε defined as an explicit supremum).

## 4. Version-1 content
A `diff` of the source of §§2–8 (version 1 lines 210–554 against version 2 lines 273–619) shows exactly three changes: the variable
τ → u in the proof of (M2), Remark 8.1(d) added, and one sentence added at the end of Remark 8.2(c). Both additions are correct
(Remark 8.1(d): η₂ and η_s are larger than η₀ ≍ D/Λ for small D/Λ; Remark 8.2(c): Corollary 11.2). The statements of Proposition A,
Theorems B, C, Corollary D, (LAL) and Theorem E in §1.5 are unchanged; a word diff of §1 shows only the intended rewrites. The
acknowledgment and the bibliography are byte-identical to version 1; the preamble differs only in `pdftitle`, `\title` and five
notation macros. Version-1 content is unchanged in substance.

## 5. Scope, credits, bibliography, author line, build
- **Scope.** Question 10.4 (exponent s/2 + ε) is stated as open in the abstract, §1.1 (last paragraph), §1.4 (after Theorem 1),
  §1.7 and §13 (first sentence); (Q_s) is stated as open in the abstract, §1.3, §1.7. Since a_*(s) ≤ ½ < s/2, no overclaim. The
  constants are called "astronomically large but finite" in the abstract, §1.4 and §1.7, with the example 10⁶⁸, 10¹⁵³.
- **Credits** (§1.6) match `AUDIT.md` and hostile B §6: the power lower bound and the LAL for 1 < s < 2 new as far as we can tell;
  the cut lemmas presented as routine maximal-function estimates whose use is new; Lemma 11.1 elementary; Lemma 10.1 a
  localization of [JN2, Proposition 10.2]; the sentence "Apart from μ(ℝ^d) = ∞, we found no lower bound …" rests on hostile §N
  and hostile B §6. (Hostile B §6 names the use of the cut lemma in constructor Proposition 3.1 = Proposition 10.7 as the novelty,
  but does not name constructor Theorems 7.2 and 7.5 = Proposition 10.8 separately; listing Proposition 10.8 as new as far as we can
  tell is consistent with its searches, which found no light-annulus or growth results.) Version-1 credits unchanged.
- **Bibliography.** Three items, byte-identical to version 1 (checked by both version-1 audits); all three are cited; the new
  material needs no further reference (Vitali covering, weak (1,1) maximal inequality, Chebyshev, Tonelli are standard).
- **Author line and metadata.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`;
  PDF Author "Curated by Paata Ivanisvili", Title = paper title, Creator and Producer empty; the running head shows the same line.
- **Acknowledgment.** The unnumbered Acknowledgments subsection contains exactly the prescribed sentence (byte comparison; md5 of
  the line 0084edea2352a0044a70c8f461a3b4b6 equals that of the prescribed sentence). A case-insensitive search of `main.tex` and of
  the PDF text for company, product and lab names and for "agent"/"bot"/"AI" finds only that line.
- **Build.** In /tmp (`/tmp/a1v2_build`), pdflatex (TeX Live 2023), five passes, all exit code 0; the final log has no warnings,
  no undefined references or citations, no over- or underfull boxes; 25 pages, 551212 bytes. A rebuild with
  SOURCE_DATE_EPOCH = 2026-12-08T17:28:52Z (the CreationDate of the committed PDF) and FORCE_SOURCE_DATE=1, four passes, gives
  md5 **e88870248c097b67c08643f2d0941833**, identical to `main.pdf` and to `STATUS.md`. The compiled numbering (Lemma 9.2 …
  Remark 12.9, (9.1) … (12.8)) matches the numbering map in `STATUS.md`.

## 6. Required fix

**R1 (§13.2(d), `main.tex` line 1122; wording).** The list of tested measures says "uniform, …", and the next sentence says that
the ratio was at most 6.9 "for all these measures"; the sentence after that says that "the uniform measure on the interval" has
ratio 19.3 at s = 1.95. Read literally, this is a contradiction. The tested "uniform" measures are 1500 equally spaced atoms
(`code/cut_lemma_tests.py`, rows "uniform [T1,T2] n=1500"; median ratio 5.87 at s = 1.95), whereas 19.3 is the exact value for the
length measure (19.342; the atomic approximation converges very slowly as s → 2). Replace

`for which $Y_\nu$ is piecewise constant and is computed exactly: uniform, power-law, Cantor-type and clustered measures, $300$ random measures, and a local search over measures with $20$ atoms.`

by

`for which $Y_\nu$ is piecewise constant and is computed exactly: $1500$ equally spaced atoms, power-law, Cantor-type and clustered measures, $300$ random measures, and a local search over measures with $20$ atoms.`

and replace

`For the uniform measure on the interval the ratio equals $((1/4)^{2-s}+(3/4)^{2-s}-1)/((s-1)(2-s))$, which is $19.3$ for $s=1.95$`

by

`For the normalized length measure on the interval, the limit of equally spaced atoms, the ratio equals $((1/4)^{2-s}+(3/4)^{2-s}-1)/((s-1)(2-s))$, which is $19.3$ for $s=1.95$ (for $1500$ equally spaced atoms it is $5.9$, because the limit is approached slowly when $s$ is close to $2$)`

(the rest of the sentence, "and grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a)).", unchanged). No other text changes.
Tested on a copy in /tmp (`/tmp/a1v2_fixtest`): both strings occur exactly once; after the replacement, four pdflatex passes give
no warnings and no over- or underfull boxes, and the paper still has 25 pages.

## 7. Optional suggestions (not required)
- **O1 (Theorem 12.5, `main.tex` line 1007).** "here $(3\tau)^aM\le\Lambda(\tau\rho)^s$ by Proposition~\ref{prop:farcut}" cites a
  proposition whose hypotheses include (12.2), while (12.6) must make sense whether or not (12.2) holds. The inequality's proof
  uses only M ≤ Λρ^s, τ ≥ 2 and a < ½. Possible text: "here $(3\tau)^aM\le\Lambda(\tau\rho)^s$, as shown at the beginning of the
  proof of Proposition~\ref{prop:farcut} (only $M\le\Lambda\rho^s$, $\tau\ge2$ and $a<\frac12$ are used there)".
- **O2 (§1.5, `main.tex` line 258).** "with an exponent $a_0\le\frac12<\frac s2$" is correct because (P′) is defined only for s > 1,
  but §1.5 allows s = 1, and the version-1 fix R4 changed the same inequality in Remark 8.2(a) to "which is less than $\frac s2$ for
  $s>1$". For consistency: "with an exponent $a_0\le\frac12$, which is less than $\frac s2$ for $s>1$."
- **O3 (Lemma 9.9).** The factor 2^{s+1/2} could be 2^{3s/4+1}; harmless, and A′_s would only become smaller. No change needed.

## 8. Remarks on `STATUS.md` (records only; no effect on the verdict)
- Flagged item 9 lists the changed text of §§1–8 but omits two places that a word diff shows: §1.2 (S(p,t) written with the
  variable u, and the new definition of I_>(p,t)) and, in §1.5, besides the last paragraph, the first paragraph ("This was the
  starting point of this work, …"), the first sentence of "Light annuli" ("For the fixed linear cut-off of Proposition 7.1, the most
  useful consequence …"), the sentence introducing (LAL) ("The light annulus lemma asks for a constant instead") and the paragraph
  after (LAL) ("For 1 < s < 2, (LAL) holds …; for s ≥ 2 it is open"). All of these are correct.
- The statement "§§2–8: … three changes and nothing else" is exact.

## 9. Flagged items of `STATUS.md` (version 2), item by item
1. Proposition 10.8 — verified completely (§1 above); not used for Theorems 1–2. Correct.
2. Remark 9.10(b) — verified completely; Remark 9.10(a) — verified, constant 2/9 exact. Correct.
3. Remark 9.7(a) constant 1 + 9·2^{s+4}/(1−2^{s−2}) and lower bound 1/(2(2−s)); Remark 9.7(b) for s = 2 — verified. Correct.
4. Theorem 2 for 8 ≤ λ < 16 — verified. Correct.
5. Lemma 9.4 and Corollary 9.12 — statements and proofs verified. Correct.
6. §13.1(d) — correct as an illustration (§1 above).
7. Remark 12.9 — heuristic, labelled, not used.
8. b_*(2.5), b_*(3), b_*(4) — recomputed by a fine maximization; correct to the digits shown, and the grid values are lower bounds.
9. Changed text in §§1–8 — read in full; correct (see §8 for the incomplete list in `STATUS.md`).
10. Version-1 flagged items — unchanged (diff).

## 10. Reproducibility (`code_audit1_v2/`)
- `check_constants_v2.py` (output `check_constants_v2_output.txt`, < 1 s, numpy and scipy): A_s, η_*, C_*, λ₀, a₀, b₀ at s = 1.5;
  the asymptotics of A_s and η_* as s → 2; the threshold s ≥ 1.8617 of Remark 9.7(a); 2^{3s/4+1} ≤ 2^{s+1/2}; the derivative in
  Corollary 9.12; s(s+1) ≥ 2^s on [1,2]; the numbers of Proposition 10.8 (s = 2 bracket over ℓ, s > 2 terms of c₂); τ and λ for
  (s,a) = (1.5, 0.2); the constant 13 of Proposition 12.1(ii); b_*(s) for s = 2.01, 2.1, 2.5, 3, 4, 6; the choices of a and ε in the
  proof of Theorem 1. Evidence only.
- The build and the byte-for-byte rebuild were done in `/tmp/a1v2_build` (not in the repository).

**Status of this file: complete.**

## Re-review of version 2, revision 1

**PASS.**

Revision checked: `main.tex` md5 def5dd6777232e9309c7583c82ec1763, `main.pdf` md5 0fea57a789323a170ba1bced23183cf2, 25 pp.,
against the audited draft in commit ce28f89 (`main.tex` md5 197bbc325e48643e7dba015c0ccb0772). I read `REVISIONS.md`
("Version 2, revision 1") and the matching section of `STATUS.md`; I did not read `AUDIT_paper_2_v2.md`.

1. **Only §13.2(d) and Proposition 12.1 changed.** `git diff ce28f89 -- paper/reflectionless-growth/main.tex` has two changed
   lines, 962 (statement of Proposition 12.1) and 1122 (§13.2(d)). Nothing else changed in the source, so no other statement,
   proof or constant changed, and the author line, the acknowledgment line and the bibliography are untouched. The `.aux` file of
   the revision is byte-identical to that of version 2, so every label has the same number and page. A word diff of the text of
   the two PDFs shows only the two edited passages; "Cantortype" in the extracted text and one moved "of Remark 9.7(a)." come from
   hyphenation and reflow, and the source there is unchanged. Since ce28f89, `code/` is unchanged.
2. **R1 is applied correctly, and the combined text is more precise than mine.**
   - The list of tested measures is my first replacement, verbatim: "$1500$ equally spaced atoms, power-law, …".
   - The sentence on the length measure begins with my text: "For the normalized length measure on the interval, the limit of
     equally spaced atoms, the ratio equals …, which is $19.3$ for $s=1.95$ and grows like $(2-s)^{-1}$
     (Remark~\ref{rem:cut}(a))". Then, instead of my parenthesis, it continues: "; its approximation by $1500$ equally spaced
     atoms, one of the measures above, gives only $5.9$ for $s=1.95$, because for $s$ close to $2$ most of this value comes from
     pairs at distance less than the spacing of the atoms."
   - This clause contains everything in my parenthesis (the value 5.9 and the reason), and adds two things: s = 1.95 explicitly,
     and the fact that these atoms are an item of the list. It also replaces my qualitative reason with the actual mechanism.
   - I checked the mechanism independently (`code_audit1_v2/check_r1_revision.py`, output `check_r1_revision_output.txt`).
     - At the median cut t = L/4, the pairs of the length measure at distance less than δ = L/1500 contribute
       (δ/L)^{2−s}/(2−s) = 13.8748 to the ratio (formula and quadrature agree). That is 71.7 % of 19.3421, so "most" is correct.
     - The atomic measure has no such pairs. My own computation of its Lebesgue median ratio gives 5.8653, the value in
       `code/cut_lemma_tests_output.txt`.
     - The fraction from close pairs tends to 1 as s → 2 (0.936 at s = 1.99) but is only 0.035 at s = 1.5, so the qualifier "for
       s close to 2" is needed, and it is there.
3. **The other change is correct.** The proof of Proposition 12.1 (l. 980) derives (3τ)^aM ≤ ΛT^s from:
   - M ≤ Λρ^s, which holds because μ is Λ-nice for every ball and M is the mass of a closed ball;
   - τ ≥ 2;
   - the standing assumption 0 < a < a_*(s) of §12, which gives s − a > 1 and a < 1/2, hence τ^{s−a} ≥ 2 > 3^a.

   None of this uses (12.2). So the parenthesis "(this inequality holds without (12.2))" is true, and it compiles with the correct
   equation number. It also makes the citation in the proof of Theorem 12.5 (l. 1007) fully accurate, which settles my optional O1.
4. **Build.** A clean copy of `main.tex` in `/tmp/a1v2r1_build` was built with SOURCE_DATE_EPOCH set to the CreationDate of
   `main.pdf` (2026-12-08 17:59:56 UTC) and FORCE_SOURCE_DATE=1.
   - Five pdflatex passes all exit with code 0, and the `.aux` file is stable from pass 4 to pass 5.
   - The final log has no warnings, no undefined references or citations, and no over- or underfull boxes.
   - The PDF has 25 pages and Author "Curated by Paata Ivanisvili", with empty Creator and Producer.
   - The PDF is byte-identical to `main.pdf` (md5 0fea57a789323a170ba1bced23183cf2).
5. **md5 values.** `STATUS.md` (lines 246 and 501) and `REVISIONS.md` give `main.tex` def5dd67… and `main.pdf` 0fea57a7…, which
   match the files and the rebuild. The version-2 values 197bbc32… and e8887024…, and the md5 7bb1a1ea… of this report before this
   section, are also recorded correctly. My `STATUS.md` remark (§8) is addressed there.

No further fixes are required.
