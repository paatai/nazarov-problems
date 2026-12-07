**Status: FINAL (2026-12-07, started 14:25 UTC, finished 15:04 UTC). Verdict: PASS WITH MINOR REVISIONS (required changes
R1–R3, optional O1–O5). Audited version: main.tex md5 15089015a82c6b89efa5f02d0744bd23, main.pdf md5
9e7a60430b19309e4f2dc08c666b14aa (unchanged during the audit). Own check code: `code_audit2/` (16 KB).
Re-review round 1 (2026-12-07, 15:07–15:17 UTC) of main.tex md5 d464b230f47a65187f6424ba10cedcc8 and main.pdf md5
63a98649e7447f90a0d3a5a531172aae: PASS, the paper may be marked final (see the last section).**

# Paper audit 2 — paper/weak-boundedness

Auditor: paper auditor 2 (independent of paper auditor 1). Duties as in the task: blind checks of items 2, 7, 8, 9, 10 of
"Statements beyond the verified list" in `STATUS.md`; the verified core as written; wording versus status; citations; build and
writing rules.

## Duty 1 — blind checks (items 2, 7, 8, 9, 10)

Procedure. For each mathematical item I read §1.2 (definitions), §5 (the calculus, a verified item on which my items depend), the
constructions of §§6, 7, 9, 10 and only the *statements* of the items, and derived them before reading the proofs. Disclosure: when
reading the statement of Lemma 9.1 my read window also contained its proof (it sits between two statements), so the node bound 6.7
(first sub-item of item 8) was re-derived after I had seen the proof; every other sub-item below was derived before reading the
corresponding proof. Also, the first lines of the proof of Lemma 3.1 (the area bound) were on screen when I read the statement.

### Blind derivations (written before reading the proofs)

**Item 7, Lemma 3.1.** Area bound: split ∂B(c,u) into the 2N pieces {±v_m = max_k |v_k|}; on each piece |v_m| ≥ N^{-1/2}, the
piece is a graph over {x_m = 0} with area element 1/|v_m| ≤ √N, and the projection of the piece ∩ B(y,r) lies in an (N−1)-cube of
side 2r. Hence H^{N−1} ≤ 2N·√N(2r)^{N−1}; hyperplanes: ≤ v_{N−1}r^{N−1} ≤ (2r)^{N−1}; N = 1: two points ≤ 2. Covering bound: a
maximal s-separated set in Σ_s ∩ B(y,R) has disjoint balls B(z_i,s/2) ⊂ Σ_{3s/2} ∩ B(y,2R) (s ≤ R), and by the coarea/polar formula
|Σ_{3s/2} ∩ B(y,2R)| ≤ 3s·2N√N(4R)^{N−1}; dividing by v_N(s/2)^N gives #points ≤ 6N√N·2^{3N−2}v_N^{−1}(R/s)^{N−1} = C₂(N)(R/s)^{N−1}.
C₀: for x with σ(x) = t > 0, the y with σ(y) ≤ t satisfy |x−y| ≥ t, and dyadic shells 2^k t ≤ |x−y| < 2^{k+1}t give
Σ_k (2^k t)^{−d} C₂ 2^{(k+1)(N−1)} t^d = 2^{N−1}C₂/(1 − 2^{−(d−N+1)}) = C₀; the symmetric half gives C₀μ(F); σ = 0 is μ-null for
d > N−1. **My result agrees with the stated constants.** (Remark: the reduction in Theorem 1.2 can even be done with 2NC_KC₀ for
cubes and C_KC₀ for balls, since μ(S) + μ(aS∖S) = μ(aS); the paper's 4NC_KC₀, 2C_KC₀ are valid upper bounds.)

**Item 7, Lemma 4.1.** At most three j are active (1/2 ≤ 2^j|x−y| ≤ 2). Size: |K| ≤ 2‖Ψ‖_∞ Σ_{2^j ≤ 2/|x−y|} 2^j ≤ 8‖Ψ‖_∞/|x−y|.
Gradient: each active term has |∇_x| ≤ 4^j(β‖Ψ‖_∞ + 2‖∇Ψ‖_∞), and Σ_{2^j ≤ 2/|x−y|} 4^j ≤ (16/3)|x−y|^{−2}; with ∇_y (antisymmetry)
the gradient sum is ≤ (32/3)(β‖Ψ‖_∞ + 2‖∇Ψ‖_∞)|x−y|^{−2}. **The stated C = 16(β‖Ψ‖_∞ + 2‖∇Ψ‖_∞) + 8‖Ψ‖_∞ is valid (with room).**

**Item 2, Lemma 6.4.** B ∋ x₀ on a layer, R ≥ η^{1/2}/4; 3B ⊃ B̄(x₀,2R) contains both layers over |t − t₀| ≤ 2(R² − η²)^{1/2}, so
μ₀(3B ∩ U_k) ≥ min(2(R² − η²)^{1/2}, 1/2) (w⁻ + w⁺ = 1), and |O_k| ≤ min(1, 4(η(R+η))^{1/2}) (Lemma 6.3). Three regimes:
(i) 2(R²−η²)^{1/2} ≤ 1/2: k·4(η(R+η))^{1/2} ≤ 2(R²−η²)^{1/2} ⟺ R ≥ (4k²+1)η, true since R ≥ η^{1/2}/4 and η^{1/2} = 2^{−M_k k} ≤ (1200k)^{−k};
(ii) R ≤ (k+1.04)/2 otherwise: k|O_k| ≤ 4k(η(k+1))^{1/2} ≤ 6k^{3/2}2^{−12k} < 1/2 ≤ μ₀(3B ∩ U_k); (iii) R ≥ (k+1.04)/2: the spine
lies in B̄(x₀,2R) ⊂ 3B, so μ₀(3B ∩ U_k) ≥ k ≥ k|O_k|. **Lemma 6.4 holds.**

**Item 2, Proposition 6.5.** Per block met by B: f_B = 1_D + f_O with D = D_k(B), O = O_k(B) (T^± are *nested* concentric
intervals). (W3): |Γ^ε(f_B,f_B)| ≤ 28.1|D| + 8k|O| + 4k|O| (Lemma 5.4(a),(b)) ≤ 40.1μ₀(3B ∩ U_k) by Lemma 6.4 and (5.6); if
R < η^{1/2}/4 all scales vanish by Lemma 5.4(b) (support length ≤ 2R). With err ≤ 2^{−28}μ_k(B): **40.2μ₀(3B)**, A = 3.
(W4)_a: Γ^ε(f_{aB},f_B) = Γ^ε(1_D,1_D) + Γ^ε(1_{D'∖D} + f_{O'},1_D) + Γ^ε(f_{aB},f_O) ≤ 28.1|D| + 12.2(|D'| + |O'|) + 4k|O|,
with k|O'| ≤ μ₀(3aB ∩ U_k) (Lemma 6.4 for aB): ≤ (28.1 + 12.2 + 12.2/3 + 4)μ₀(3aB ∩ U_k) = 48.37μ₀(3aB ∩ U_k) for R ≥ η^{1/2}/4;
for R < η^{1/2}/4 ≤ aR the term 4k|O| ≤ 8.01kη^{3/4} is negligible against μ₀(3aB ∩ U_k) ≥ 0.49η^{1/2}; for aR < η^{1/2}/4 all
scales vanish. So I get **48.4μ₀(3aB) for every a > 1** (the paper's max(48.4, 4.01 + (1+a)/750) is then a valid, weaker form,
provided its proof is right — compared below). Failures: the unit square with top edge at Y_k − η gives f_Q = 1_G, f_{aQ} = 1_I
(once 4η_k < a − 1), so Φ_ε ≥ (√2/π)√k − 0.075 − 2^{−28} ≥ (√2/π)√k − 0.08 and P_ε(aQ,Q) ≥ (√2/π)√k − 0.044 − 2^{−28} ≥
(√2/π)√k − 0.06, while μ₀(AQ_k) ≤ 1 + A for large k. **Agrees.**

**Item 2, Lemma 7.1.** In block coordinates C^σ = [max(α₁ + ση, α₂ − ση), min(β₁ + ση, β₂ − ση)] (α_m, β_m = √2·(face − p)_m);
both endpoints are 1-Lipschitz in ση, so |C⁺ △ C⁻| ≤ 2η + 2η = 4η (also when one of them is empty). **Agrees.**

**Item 2, Proposition 7.2.** (W1): |Γ^ε(1_D,1_D)| ≤ 28.1|D|, the O-terms ≤ 3·4k·4η = 48kη; if (8/5)√2ℓ < 2^{−Mk} = η^{1/2} all
scales vanish, otherwise ℓ ≥ (5/(8√2))η^{1/2} = 0.442η^{1/2} and μ₀(3Q ∩ U′_k) ≥ min(2(ℓ² − 4η²)^{1/2}, 1/2) ≫ 48kη (3Q ⊃ B̄(x₀,ℓ)).
Total **28.1 + tiny ≤ 28.2**, A = 3. (W2)_a: 28.1|D| + 12.2|D'| + 4k|O'| + 4k|O| ≤ (40.3 + tiny)μ₀(3aQ ∩ U′_k) ≤ **40.4**, A = 3a.
Failure of (W3), (W4)_a: the disc of radius R ≥ 1/(8η_k) + η_k/2 tangent to the centre line contains L⁻ (density 1_G) and misses L⁺;
aB contains L⁺ for large k; A·B_k and A·aB_k meet only β′_k for large k because of the spacing k/η_{k+2}. **Agrees.**

**Item 8, Lemma 9.1, node bound 6.7** (not blind, see above): untruncated scales give (4/π)|J|(R_l(J) − E_J[R_m]) with |·| ≤ (8/π)|J|
by Lemma 8.1(a), errors ≤ n2^{10−M}|J| ≤ |J|/16, the partial scale ≤ 4|J| (Lemma 5.4(b)): 8/π + 1/16 + 4 = 6.609 ≤ 6.7. **Agrees.**

**Item 8, Lemma 9.2(iii).** Bilinearity: (iii) ≤ (i) + (ii) = 31.8ℓ + 18.7ℓ = 50.5ℓ. **Agrees.**

**Item 8, Proposition 9.3.** For horizontal layers and an axis-parallel square, T⁺(Q), T⁻(Q) ∈ {∅, J} with the *same* J, so
f_Q ∈ {0, θ1_J, (1−θ)1_J, 1_J} and likewise for aQ with J' ⊃ J. Cases: both layers in Q: 31.8|J| + 12.2|J'| ≤ **44**μ₀(aQ);
lower layer in Q, both in aQ: 18.7 + 12.2 = **30.9**; upper layer in Q, both in aQ: 50.5 + 12.2 = **62.7**; one layer in both Q and
aQ: then ℓ < 4η/(a−1), the supports have length < 4aη/(a−1), and all scales vanish iff η^{1/2} ≥ 6.4aη/(a−1), i.e. 2^{M_n n} ≥
6.4a/(a−1) (**n₀(a)**); for n < n₀(a), Lemma 5.4(b) gives ≤ 4n₀(a)μ₀(aQ) and err = 0 (one layer). With err ≤ 2^{−28}μ₀(aQ):
**C_a = max(62.7, 4n₀(a)) + 1, A = a.** Failure: Q_n containing L⁻ only: Φ_ε(Q_n) = Γ(θ1_I,θ1_I) ≥ (8/π)·7.7·10⁻⁴n^{1/4} − 1/16 ≥
**1.9·10⁻³n^{1/4} − 1/16** ((8/π)·7.7·10⁻⁴ = 1.961·10⁻³). **Agrees.**

**Item 8, Proposition 10.1.** For a disc and diagonal layers T^± are nested concentric chords; the longer one belongs to the layer
nearer to the centre (s = +η if z_s > 0, s = −η if z_s ≤ 0), with density w ∈ {θ, 1−θ}; so f_B = w1_{T_B} + (1−w)1_D. If
(a−1)R ≥ 2η, every point of T_B has both layer points in aB, so f_{aB} = 1_{T_B} + g with g supported in T_{aB}∖T_B, and
|Γ^ε(f_{aB},f_B)| ≤ Γ(1_{T_B}, w1_{T_B}) + Γ(1_{T_B}, (1−w)1_D) + Γ(g, f_B) ≤ (18.7 + 50.5)|T_B| + 12.2|T_B| + 12.2|T_{aB}|, with
|T_B| ≤ μ_{β}(aB) and |T_{aB}| ≤ μ_β(aB) + |O_a| ≤ 3μ₀(3aB ∩ U′) (chord bound and 3aB ⊃ B̄(x₀,2aR)): about **118μ₀(3aB)**. If
(a−1)R < 2η the supports have length < 4aη/(a−1) and all scales vanish for n ≥ n₀(a); for n < n₀(a), ≤ 4n₀(a)μ₀(3aB). So (W4)_a
holds with A = 3a and a constant ≤ max(118.1, 4n₀(a)) + 2^{−28}; the paper's max(123.8, 15n₀′(a)) is consistent (larger).
Failure of (W3): the tangent huge disc with f_B = θ1_I, as in S′; 1.9·10⁻³n^{1/4} − 1/16. **Agrees in substance; the paper's
case analysis is compared below.**

### Comparison with the paper's proofs

- **Lemma 6.4** (lines 545–549). Same mechanism as mine, different radius split (R ≥ k, 2 ≤ R < k, R < 2). Checked every step:
  μ₀(3B ∩ U_k) ≥ min(R, ½) (since η^{1/2}/4 ≥ 2η), ≥ min(k, R) for R ≥ 2 (spine points within v + 2 of q);
  4k(2kη)^{1/2} = 4√2 k^{3/2}η^{1/2} ≤ 6k^{3/2}2^{−12k} < 1 (η^{1/2} ≤ 2^{−12k} as M_k ≥ 12); for R < 2,
  (η(R+η))^{1/2} ≤ 2η^{1/4}R + η^{1/4}R, so k|O| ≤ 12kη^{1/4}R ≤ 12k2^{−6k}R ≤ R/4. **VALID.**
- **Proposition 6.5** (lines 557–582). Failure part: Q_k = [−½,½] × [Y_k − 1, Y_k] (meets the spine in one point, AQ_k
  avoids the other U_j, f_{aQ_k} = 1_I once η_k ≤ (a−1)/2) — correct. (W3): 28.1|D| + 12k|O|, then 40.2 — identical to my
  derivation. (W4)_a, R ≥ η^{1/2}/4: the paper uses 4k|O_a| for Γ(f_{O_a},1_D) (I used 12.2(|D_a| + |O_a|)); both give
  ≤ 48.4. R < η^{1/2}/4: the paper does not use Lemma 6.4 for aB but kills all scales i < k when 2^{M_k} ≥ (2/5)(1+a)
  ((1+a)2^{−M_k k}/4 ≤ (5/8)2^{−M_k(k−1)} ⟺ 2^{M_k} ≥ (2/5)(1+a)) and otherwise uses k < (1+a)/3000; this yields
  4.01 + (1+a)/750. Every step is correct. The resulting constant is valid; it is weaker than necessary for a > 3.3·10⁴
  (my derivation gives 48.4 uniformly), which is immaterial. **VALID.**
- **Lemma 7.1** (lines 599–605). Identical to my derivation (explicit u_σ, v_σ; empty case handled). **VALID.**
- **Proposition 7.2** (lines 613–629). (W1): threshold √2ℓ ≤ (5/8)2^{−M_k k}, else ℓ > 0.4419η^{1/2} > 0.44η^{1/2};
  B̄(q,ℓ) ⊂ 3Q; μ₀(3Q ∩ U′_k) ≥ min(ℓ − 2η, ½) ≥ 0.43η^{1/2}; 48kη ≤ 48k2^{−M_k k}η^{1/2} ≤ 0.01μ₀(3Q ∩ U′_k); 28.2.
  (W2)_a: (1+a)ℓ/√2 threshold, aℓ > (5√2/8)(a/(1+a))η^{1/2} ≥ 0.4419η^{1/2}; 28.1 + 12.2 + 0.01 + 2^{−28} ≤ 40.4. Failure:
  R_k = 1/(4η_k) gives 2R_kη_k = ½ > ¼ + η_k², (a² − 1)R_k² ≥ ¾ + η_k² for aB_k ⊃ L⁺, and the separation condition
  (k−2)/(√2η_k) − 1 > (1 + Aa)R_k also covers the blocks j > k (since η_{k+2} < η_k). All correct. **One wording slip**
  (line 616): "|p_k+te∓η_ke^⊥−c_k|² = t²+(R_k∓η_k)², which is at most R_k² for the lower sign … larger than R_k² for the
  upper sign". With ∓ the lower sign is +, which gives the upper layer, so the sentence states the opposite of what is
  meant. Fix: write ± in both places (then "lower sign" = − = lower layer). See R1. **VALID WITH FIXES (wording).**
- **Lemma 9.1, node bound 6.7** — identical to my (non-blind) re-derivation. **VALID.**
- **Lemma 9.2(iii)** (line 766) — bilinearity, as in my derivation. **VALID.** (I also checked (i) and (ii), verified items:
  (12/π + 16)·1.6/(1 − 2^{−24}) + (16/π)2^{−14} = 31.712 ≤ 31.8;   8 + 8/π + 8/(1 − 2^{−24}) + (2^8 + 3·2^9 + 4π)2^{−14} =
  18.657 ≤ 18.7; the localisation count (ℓ/|N_{i−1}| + 3)2^{2−Mi} ≤ 2^{6−M}ℓ, the Λ-replacement cost 3·2^{9−M}ℓ and the
  regrouping over maximal nodes are correct.)
- **Proposition 9.3** (lines 774–791). Same case analysis as mine ((A), (B1), (B2), (C1), (C2), (D)), same totals 44, 30.9,
  62.7, same n₀(a) (defined as the least n₀ ≥ 2^{10} with 2^{M_n n} ≥ 6.4a/(a−1) for all n ≥ n₀; n ↦ M_n n is
  non-decreasing), same C_a. In (B2) the paper bounds by 4n₀(a)μ_{β_n}(Q) ≤ 4n₀(a)μ_{β_n}(aQ). Failure bound
  (8/π)·7.7·10⁻⁴ = 1.961·10⁻³ ≥ 1.9·10⁻³; n ≥ A + 1 keeps AQ_n inside U_n. **VALID.**
- **Proposition 10.1** (lines 808–835). Different case split from mine: tiny discs r < r_*(a)η with r_*(a) = max(1, 2/(a−1)),
  where for n ≥ n₀′(a) (2^{M_n n} ≥ 3.2a·r_*(a), equivalent to diam(aB) ≤ (5/8)2^{−M_n n}) P_n = 0, and for n < n₀′(a) the
  direct kernel bound ∫|K(x,y)|dμ_{β′_n}(y) ≤ Σ_i 2·2^{M_n i}·4·(15/8)2^{−M_n i} = 15n gives 15n₀′(a); main case r ≥ r_*(a)η
  with the inclusions (1) J⁻(r) ⊂ J⁺(ar) (positive root 2η/(a−1) of (a²−1)x² − 4ηx − 4η², checked) and (2) J⁻(ar) ⊂
  J⁺(3ar) (4η(r+η) ≤ 8r² ≤ 8a²r² for r ≥ η), which give μ₀(3aB ∩ U′_n) ≥ |J⁺(3ar)| ≥ |Ĵ|. The five-term decomposition of
  Γ(f_{aB},f_B) and the bounds 31.8|F| + 12.2|F_a|, 18.7|D_X| + 12.2|F_a|, 12.2|Ĵ| (three times) are correct (D_X ⊂ F_a by (1),
  D_a ∩ F_a = ∅, all sets in the interval Ĵ), giving 31.8 + 3·12.2 + 3·12.2 = 105.0 and, for z_s > 0 with Lemma 9.2(iii),
  50.5 + 73.2 = 123.7; with err ≤ 2^{−28}, C′_a = max(123.8, 15n₀′(a)). This is cleaner than my |O_a|-based bound (≈118) and
  equally valid. Failure: as in S′, with the separation (n−1)/(√2η_n) − 1 > (1 + A)R_n. **VALID.**
- **Lemma 3.1 and Lemma 4.1** — the paper's proof of Lemma 3.1 (lines 194–208) and the constant of Lemma 4.1 are compared in
  Duty 2 below.

### Item 10 — Questions 11.2–11.4

- **Q 11.2** (cubes vs balls, N ≥ 2, N−1 < d ≤ N). The logical remark ("a positive answer would make all four conditions
  equivalent in this range") follows from Theorem 1.2. I tried the obvious route — split a ball into an inscribed cube and
  2N convex caps, use the convex-body version of Lemma 3.1 for the hyperplane-separated interactions — and it reduces Φ(B)
  to Φ of non-cubical convex pieces; iterating (Whitney cubes) leaves the interactions of non-adjacent Whitney cubes, which
  are only bounded by ∫_{|x−y|>ρ}|x−y|^{−d}dμ ≲ log(R/ρ) for non-doubling μ. So the question is not trivially settled by the
  paper's tools; stating it as open is honest. **VALID as formulated.**
- **Q 11.3.** Consistent with Proposition 11.1 and the remark after it (exactly the three implications from (W4)_a are
  missing for N ≥ 3, d = 1). For d < 1 the dimension-1 kernels violate |K| ≤ C|x−y|^{−d} at small scales, so the examples
  do not transfer; the listed open cases are genuinely not covered. **VALID as formulated.**
- **Q 11.4.** Order n^{1/4} of Φ_ε(Q_n)/μ(AQ_n) and Φ_ε(B_n)/μ(AB_n): lower bound from Lemma 8.1(b) and Lemma 9.1; upper
  bound from Lemma 9.1 and Proposition 8.2 (θ₀ = ½, θ_n ∈ (0,1), constraint (a)), giving Φ ≤ (8/π)(1 + ½n^{1/4}) + 1/16;
  μ₀(AQ_n) ∈ [½, 1] for large n (μ₀(Q_n) = ∫θ = θ₀ = ½). S, S′: (2/π)E|S_k| ≤ (2/π)√k gives the matching upper bound.
  "By Proposition 8.2, such an example would need a mechanism different from that of §8": correct if "the mechanism of §8"
  means a violation given by E[Σλ_iθ_{i−1}d_i] under constraint (a), which is how §8 and Remark 8.3 use it; I also checked
  that within "examples of this type" (W2)_a forces (a) up to constants (squares containing the lower layer over a node J
  and aQ containing both layers give |Γ(1_J,θ1_J)| ≲ a|J|, i.e. |R_l(J)| ≲ a), so the remark is sensible. Optional
  sharpening O3. **VALID as formulated.**

### Item 9 — literature statements in §1.1

Statements checked: (i) NTV's T1 theorem [NTV, Theorem 0.3] and the p. 155 phrase; (ii) the §0.3.3 quotation and its location;
(iii) "We have not found a comparison of the four definitions in the literature: later works … use one fixed variant, for
instance cubes in Tolsa's T(1) theorem [To01] and balls in … [HM]"; (iv) "The examples below are new as far as we can tell."

- (i), (ii): checked against the journal scan (`data/pdf/P030.pdf`, PDF pages 5, 16, 17 = journal pp. 155, 166, 167, rendered
  at 300 dpi in /tmp) and the OCR (`data/pdf/P030.txt`, lines 205–220 and 687–709). Theorem 0.3 and the phrase "alternative
  definitions (not equivalent) that would also work" are on p. 155 as stated. §0.3.3 is titled "A priori boundedness", and the
  quoted passage is its last two paragraphs, running from p. 166 to p. 167. The wording, the paragraph break and the displays
  agree **except for one symbol**: NTV call the enlargement constant Λ (capital lambda): "there exist Λ ≥ 1, C < ∞ such that
  |⟨Tχ_Q, χ_Q⟩| ≤ Cμ(ΛQ)" and "|⟨Tχ_{Q′}, χ_Q⟩| ≤ Cμ(ΛQ), |⟨Tχ_Q, χ_{Q′}⟩| ≤ Cμ(ΛQ′)". The OCR renders Λ as "A", and the
  paper's quotation (main.tex lines 55–67) prints A four times (lines 56, 58 and 62). `STATUS.md` (line 7) lists "A ≥ 1" among the corrected OCR
  artefacts, but it is actually the misreading. A text presented as a verbatim quotation must keep Λ. See R3.
- (iii): Tolsa 2001 (arXiv math/0006039, the version of [To01]), Definition 1.2: "We say that T is weakly bounded (or
  ρ-weakly bounded) if |⟨T_εχ_Q, χ_Q⟩| ≤ Cμ(ρQ) for any cube Q, uniformly on ε > 0" (closed axis-parallel cubes centred on
  supp μ). He adds "For this definition we have followed [NTV3] … For a discussion regarding this question, see Section 1 of
  [NTV3]". Lemma 7.1 there shows that WB together with T_ε1 ∈ BMO_ρ is equivalent to an L^p testing condition on cubes; that is
  a statement about WB combined with BMO, not a comparison of WB variants. So the description "cubes" is correct. Hytönen and
  Martikainen (arXiv 0911.4387, the version of [HM]), §2.7: "|⟨Tχ_B, χ_B⟩| ≤ Aμ(ΛB) for all balls B", with Λ > 1 fixed. Their
  Remark 2.11(iii) says only that the ball condition might not transfer between quasimetrics. So "balls" is correct.
  Martikainen (Rev. Mat. Iberoam. 2012) and his thesis use regularised ball variants ("Many variants of the weak boundedness
  property exist"), with no comparison.
- Own search (independent of the constructor's search and of hostile audit 1, which used OpenAlex): web searches combining
  "weak boundedness"/"weak boundedness property" with non-doubling/non-homogeneous, cubes/balls, "not equivalent",
  counterexample; arXiv API queries abs:"weak boundedness property" (5 hits), abs:"weak boundedness" AND (balls OR cubes) (1),
  abs:"weak boundedness" AND abs:"T1 theorem" (4), abs:"weakly bounded" AND (nonhomogeneous OR non-doubling) (5, all
  unrelated). The only hits that mention cubes and balls (Sawyer, Uriarte-Tuero et al., arXiv 1906.05602, 2111.06277,
  1609.08125) concern two-weight testing conditions for **doubling** weights, or removing weak boundedness altogether; none
  compares the four NTV conditions. Not accessible here: Tolsa's 2014 book (the publisher's chapter pages sit behind a
  browser challenge, and a book full-text search service refused with a quota error; I read the table of contents, and the
  chapters that could contain a T1-type statement are 2 (basic CZ theory), 3 (Cauchy transform), 5 (the NTV Tb theorem)
  and 9 (RBMO)) and Volberg's CBMS monograph (only the table of contents is open: the Tb part is "nonhomogeneous nonaccretive
  Tb theorem", Chapters 7–14). The residual risk is therefore the same as in hostile audit 1. The paper's phrasing ("We have
  not found …", "new as far as we can tell") is appropriately hedged for that risk.
- Verdict: the literature statements are **VALID**. The quotation needs the Λ fix: **item 9 VALID WITH FIXES (R3)**.

## Duty 2 — the verified core as written

I read Theorems 1.1–1.2 and every proof in §§2–11 line by line, as written. I did not rely on the earlier verifications; I
compared with `constructor_A.md` (post-audit fixes), `AUDIT.md`, the two hostile audits and the blind reconstructions only
after my own check. Findings, section by section:

- **§1.2 (setting).** The definitions agree with `NOTE.md` §2 and with NTV, apart from the notation issue R3 and the precision
  O4. P_ε converges absolutely (the integrand is ≤ C_Kε^{−d}). Growth for closed balls follows by continuity from above. Correct.
- **Lemma 2.1.** (a) P^{r,ε} = P_ε − P_r gives the factor 2; conversely P^{r,ε}(E,F) = P_ε(E,F) for r > diam(E ∪ F). (b) A′ = Aa,
  using A·aQ = (Aa)Q. (c) Fubini applies because the integrand is bounded and μ⊗μ(E×E) < ∞. (d) Scaling. **Correct.**
- **(2.1) ⇒ (1.2), line 176.** The size bound gives C_K ≥ C. For the smoothness part, the mean value theorem along [x,x′] gives
  |K(x,y) − K(x′,y)| ≤ sup_{z∈[x,x′]}|∇_xK(z,y)|·|x−x′| ≤ 4C|x−x′|/|x−y|². The same holds for |K(y,x) − K(y,x′)|, so the
  argument as written proves the **sum** in (1.2) only with 8C. The claim C_K = 4C is nevertheless true: integrating the
  gradient bound along the segment gives each difference ≤ C|x−x′|/(|x−y|(|x−y| − |x−x′|)) ≤ 2C|x−x′|/|x−y|². Nothing
  downstream uses the value 4C (Theorem 1.1 only needs some constant). **Minor slip in a stated constant. See R2.**
- **Remark 2.2.** Correct. The robustness argument (the holding proofs apply to any set with the listed properties; the failing
  examples have room to spare) is sound. Optional precision O5.
- **Lemma 3.1.** Re-checked: (i) the area bound through the 2N graph pieces (area element ≤ √N); (ii) the packing count
  3s·2N√N(4R)^{N−1}/(v_N(s/2)^N) = C₂(N)(R/s)^{N−1}, the covering by closed balls B̄(z_i,s), and the closed-ball growth
  bound; (iii) μ(Σ) = 0 for d > N−1; (iv) the dyadic shells about y, giving 2^{N−1}C₂Σ_k 2^{−k(d−N+1)} = C₀. The two
  geometric cases of the hypothesis are also right. **Correct.** (This matches my blind derivation, item 7.)
- **Theorem 1.2.** The sets F_{m,±} (least violating coordinate) partition aQ∖Q, each in the closed half-space complementary
  to the one containing Q. The bound 2C_KC₀Σ_{m,±}(μ(Q) + μ(F_{m,±})) ≤ 4NC_KC₀μ(aQ) holds. The passage between (W1) and
  (W2)_a with A′ = max(A,a) uses AQ, aQ ⊂ A′aQ. For balls, aB∖B ⊂ ℝ^N∖B(c,r) with the open ball. For N = 1, intervals are both
  cubes and balls. **Correct.** The constants are valid but not optimal (O2).
- **§4, Example E1.** Lemma 4.1: at most two active j, because supp h ⊂ (1/2,2) is open. The size and gradient bounds give the
  stated C. Lemma 4.2: the substitution u = t − 2^{−j}s, the parity argument, γ(ρ) = 0 for ρ ≥ 2, |γ| ≤ 4‖h‖, γ(0) > 0 (βs ≤
  π/2), and 4/0.96 ≤ 4.2. Lemma 4.3: 12k² − 6k pairings, 24(k−2)₊ non-pairing solutions each with sign product −1, and Hölder
  with exponents 3/2 and 3. My script confirms the closed form for k = 1, …, 7. Lemma 4.4: the gaps Y_{k+1} − Y_k ≥ 2^8.
  Proposition 4.5: the four ranges of j (ρ_j ≥ 2; three terms ≤ 4‖h‖; Σ_{i≥3}4^{−i} = 1/48; j < j₀ with at most N_a terms),
  so 𝓔* is independent of k and t. F_k is odd and 1-periodic, so ∫F_k⁺ = ½∫|F_k|. The discs R_k = 1/(4η_k) contain L_k⁻
  (t² ≤ ½ − η_k²) and miss L_k⁺, aB_k ⊃ L_k⁺ for large k, and the separation from the other blocks holds. **Correct.**
- **§5 (digit kernel and calculus).** Lemma 5.1 (periodisation), Lemma 5.2 (|E_N[c_iΨ] − (2/π)E_N[s_iΨ]| ≤ 2π2^{−M}‖ψ‖),
  Lemma 5.3 (localisation), Lemma 5.4 ((a) 28.1|J|; (b) 4·min‖·‖₁ per scale, with scales vanishing when (5/8)2^{−Mi} ≥ the
  support length; (c) 12.2ℓ for [0,1]-weights), Definition 5.5, Lemma 5.6 (disjoint supports; |K| ≤ 2·2^{Mi} < (15/4)|x−y|^{−1};
  gradient (15/8)²·2(…) ≤ 8(…)), Lemma 5.7 (δ_β = (16‖g′‖ + 1)2^{−Mn} ≤ 129·2^{−Mn}) and Lemma 5.8 (localisation with
  |err_β| ≤ δ_β min(μ_β(E), μ_β(F)); growth ≤ 4r). Re-read with the constants checked. **Correct.**
- **§6, Example S.** Lemma 6.1 (spine pairs vanish; growth ≤ 6r, hence μ = μ₀/6). Lemma 6.2: e₁ ≤ k(40 + 4π)2^{−M} ≤ 0.0438 and
  e₂ ≤ k(64 + 8π)2^{−M} ≤ 0.0743 since 2^M ≥ 1200k; E|S| ≥ (k/2)^{1/2}. Lemma 6.3 (|T⁺ △ T⁻| ≤ 4(η(R+η))^{1/2}). Lemma 6.4 and
  Proposition 6.5: see item 2. **Correct.**
- **§7, Example S′.** Lemma 7.1: the script finds max |C⁺△C⁻|/η = 4.000 over 2·10⁵ random squares, so the bound is sharp and
  never exceeded. Proposition 7.2: correct except the sign wording at line 616 (R1). The rest (thresholds 0.4419η^{1/2},
  B̄(q,ℓ) ⊂ 3Q, 48kη_k ≤ 0.01μ₀(3Q ∩ U′_k), 28.2 and 40.4, failure via R_k = 1/(4η_k)) is right.
- **§8.** Lemma 8.1: θ_m ∈ (0,1) via |W_{m∧τ}| < 4√n + 1. For (a), at most r indices remain and rd ≤ 1. For (b),
  E[λ′X] ≥ 1 − (3 − 2/r)/4 ≥ ¼; Doob's inequality applies (Ee^{γW_n} = (cosh γ)^n), so p^{1/2} ≤ 0.026. Then
  (1/512)·0.099·3.99 = 7.715·10⁻⁴ ≥ 7.7·10⁻⁴. Proposition 8.2: the summation by parts, Cauchy–Schwarz, E Σ d_m² ≤ ¼, and
  E Σ(ΔR_m)² ≤ 2E Σ|d_m| ≤ √n, giving 1 + ½n^{1/4}. The sentence "The order n^{1/4} cannot be improved under the constraints of
  Lemma 8.1" is justified, since Proposition 8.2's hypotheses are implied by those of Lemma 8.1. **Correct.**
- **§9, Example R.** The amplitudes Λ_i = λ_i * ρ_{w_i} and the TV bound (9.1) are right. Lemma 9.1: main terms, errors
  ≤ n2^{10−M}|J| ≤ |J|/16 (2^M ≥ 2^{14}n), node bound 6.7. Lemma 9.2: 31.712 ≤ 31.8, 18.657 ≤ 18.7, (iii) = 50.5.
  Proposition 9.3: see item 8. **Correct.**
- **§10, Example R′.** Proposition 10.1: see item 8 (case split r_*(a), inclusions (1) and (2), 105.0 and 123.7, C′_a, the 15n
  direct bound). The closing remark ("We have not examined whether (W4)_a holds with A = a") is accurate. **Correct.**
- **§11.** Proposition 11.1: the cube traces are exact (ι^{−1}(λQ̃) = λQ, or Q̃ is μ̃-null with all its pairings 0); the ball
  traces satisfy ι^{−1}(λB̃) ⊃ λD, so (W3) passes upward and failures of (W3) and (W4)_a pass via centred balls. I enumerated
  the nine non-implications from E1, S′, R and S and they match the list. The following remark (the validity of (W4)_a does not
  transfer, since the trace pair has a ratio depending on h) is correct. **Correct.**
- **Match with `constructor_A.md` and the audits.** The paper's statements and constants agree with the post-audit version
  (fixes (a), (b), R-1 to R-3 incorporated: Lemma 5.4(b) with the vanishing rule; Lemma 9.2 for intervals; failure bound
  1.9·10⁻³n^{1/4} − 1/16). The C_K = 4C claim (line 176) and the sign wording at line 616 are the paper's own text; neither
  appears in the constructor files.
- **Check script.** I copied `code/check_constants.py` to `/tmp/wb_audit2` and ran it with all thread-count environment variables set
  to 1 under `taskset -c 0`: exit 0 in 3.7 s, output byte-identical to `code/check_constants.txt` (`diff` empty).
- **Own numerics (evidence only).** `code_audit2/audit2_checks.py` (standard library, single-threaded, 0.3 s; output in
  `code_audit2/audit2_checks.txt`; 16 KB in total) checks: the closed form of Lemma 4.3 against exact solution counting and exact
  equispaced sampling (k ≤ 7); the crossing bound of Lemma 7.1 on random squares (max ratio 4.000); the geometry behind line
  616 (the lower layer lies inside B_k, the upper one outside); the 2C-per-difference integral bound behind line 176; and the
  arithmetic of the constants in §§4 and 6–10. Everything agrees.

## Duty 3 — wording versus status

- **Title.** NTV's remark concerns their general framework (any N, d, μ, K). "Mutually independent" in that sense (no
  implication holds in general) is exactly what Theorem 1.1 proves. The first lines of the abstract restrict the examples to
  ℝ², d = 1 and state the positive result for d > N−1, so the title does not overclaim. No change needed.
- **Abstract**, sentence by sentence. The description of the four definitions is a paraphrase in the paper's notation, which
  is fine. NTV's remark is rendered faithfully. "For every a > 1, each of the twelve implications … fails for suitable measures
  μ on ℝ² with μ(B(x,r)) ≤ r and smooth kernels of dimension 1" is Theorem 1.1. "Five examples suffice" is Table 2. The
  descriptions of E1 and of the other examples match §§4–10. "The violation grows like the fourth root of the number of scales,
  and we show that the martingale quantity producing it cannot grow faster": the lower bound is Lemma 8.1(b) with Lemma 9.1,
  the upper bound is Proposition 8.2, and the sentence is correctly scoped to the martingale quantity, not to all examples. The
  last sentence is Theorem 1.2, including the line. **Accurate.**
- **§1.1.** The novelty wording is "We have not found a comparison …" and "new as far as we can tell", which is the allowed
  form. The citations are accurate (item 9), except the notation of the quotation (R3).
- **§1.2.** "Here a is the fixed dilation … A is a free enlargement …" is accurate. After R3 it should say that A is NTV's Λ
  (part of R3). "As in [NTV], the constants must not depend on ε" is acceptable (Duty 4).
- **§1.3.** Theorem 1.1 is supported by Propositions 4.5, 6.5, 7.2, 9.3 and 10.1. **Table 1:** every "holds" entry carries the
  A of the corresponding proposition (E1 with C = 0; S: 3 and 3a; S′: 3 and 3a; R: a; R′: 3a), and the violation sizes
  (√n for E1, S and S′; n^{1/4} for R and R′) match the failure bounds. **Table 2:** I re-derived all twelve entries from
  Table 1; they are correct and complete. The paragraph after the tables is correct: E1 depends on a and S, S′, R, R′ do not;
  the failures hold for every (A, C); uniform L²-boundedness would give all four conditions with A = a, by Cauchy–Schwarz and
  μ(Q) ≤ μ(aQ). Theorem 1.2 and the constants paragraph are correct (O2). The scope paragraph is correct: N ≥ 2 and d ≤ N−1 are
  needed; d = 1 = N−1 is the boundary case; nine of the twelve non-implications hold in ℝ^N, N ≥ 3.
- **§1.4.** The heuristic descriptions are consistent with the constructions. "By Proposition 8.2, this martingale quantity is
  at most 1 + ½n^{1/4} under the constraint that keeps the pairs (aQ,Q) bounded" is exactly Proposition 8.2.
- **Remarks.** Remark 2.2 is accurate (O5). Remark 8.3 is titled "Optimality, heuristic"; it says "within this mechanism" and
  explicitly flags the general expectation as a heuristic that is "not formulated or proved in general". The remark after
  Proposition 10.1 and the one after Proposition 11.1 state honestly what was not examined. The questions are formulated
  correctly (item 10).
- **Status consistency.** The paper claims nothing beyond what `STATUS.md` lists as verified or as "beyond" (items 2, 7, 8, 9
  and 10 of which I have now checked). It makes no claim of computer verification ("Verification" is a subsection title for
  proofs), and its constants are those verified. The one inconsistency is in `STATUS.md` itself: lines 6–7 call the quotation
  verbatim and list "A ≥ 1" as a corrected OCR artefact. After R3 the paper owner should update that sentence (I do not edit
  `STATUS.md`).
- **No overclaiming found.**

## Duty 4 — citations and quotations

- **Quotation** (§1.1, lines 55–67): verbatim apart from Λ → A, see item 9 and R3. Location "§0.3.3 ('A priori boundedness',
  last paragraphs, pp. 166–167 of the journal)" is correct; "on p. 155" is correct.
- **[NTV, Theorem 0.3]** (line 54): "Let 1 < p < ∞. A Calderón–Zygmund operator T extends to a bounded operator on L^p(μ) if
  and only if it is weakly bounded and T1, T*1 belong to BMO = BMO(μ)" (p. 155). The paper's paraphrase is accurate.
- **[NTV, §0]** (line 79, "This is the definition of [NTV, §0]"). NTV (§0, p. 153): (i) |K(s,t)| ≤ C|s−t|^{−d}; (ii) there
  exists α > 0 such that |K(s,t) − K(s₀,t)|, |K(t,s) − K(t,s₀)| ≤ C|s−s₀|^α/|t−s₀|^{d+α} whenever |t−s₀| ≥ 2|s−s₀|. That is,
  NTV bound each difference separately and allow any α > 0, whereas (1.2) bounds the sum and takes α ∈ (0,1]. The two are
  equivalent up to a factor 2 in the constant and replacing α by min(α,1), so the attribution is fair. Optional precision O4.
- **Cubes and balls in [NTV]** (lines 94, 179): "A cube in ℝ^N is an object obtained from the standard cube [0,1)^N by dilations
  and shifts" and "B(x₀,r) the open ball" (notation list, pp. 152–153); λQ is the dilation about the centre. Correct.
- **"As in [NTV], the constants must not depend on ε"** (line 92): NTV formulate weak boundedness "for the regularized operators
  T_ε (or T_{r,ε})" within a theory of uniform bounds in ε. The interpretation is the natural one and is the one fixed in
  `NOTE.md`. Acceptable.
- **Two-sided truncations.** NTV (p. 166) define T_{r,ε} with ε < |x−y| < r; the paper (Lemma 2.1) uses ε < |x−y| ≤ r. The
  paper states its own definition. With NTV's strict inequality the equivalence in Lemma 2.1 holds as well (P_ε minus the
  monotone limit of P_{r′}, r′ ↑ r, by dominated convergence). No change needed.
- **[Zy, Chapter V]** (line 262): Chapter V ("Special trigonometric series") contains the sections on lacunary series and
  Rademacher series. It is cited only as background ("a variant of the classical estimates"), so no hypotheses are involved.
- **[Du, §4.4]** (line 663): in the 5th edition, §4.4 is "Doob's inequality, convergence in L^p, p > 1" (Theorem 4.4.2: for a
  submartingale X_m and λ > 0, λP(max_{m≤n} X_m⁺ ≥ λ) ≤ EX_n⁺). It is applied to the non-negative submartingale e^{γW_m}, where
  W_m is a sum of independent fair signs, so Ee^{γW_n} = (cosh γ)^n exactly. The hypotheses are met.
- **Bibliographic data** (Crossref API, zbMATH API, publisher pages, all checked 2026-12-07):
  NTV03: Acta Math. 190 (2003), no. 2, 151–239, doi:10.1007/BF02392690. Correct.
  NTV97: Crossref has no title and gives first page 703 only; zbMATH (Zbl 0889.42013) gives "Cauchy integral and Calderón-Zygmund
  operators on nonhomogeneous spaces", Int. Math. Res. Not. 1997, no. 15, 703–726. Correct.
  To01: Adv. Math. 164 (2001), no. 1, 57–116, doi:10.1006/aima.2001.2011. Correct.
  HM: J. Geom. Anal. 22 (2012), no. 4, 1071–1107 (online 2011), doi:10.1007/s12220-011-9230-z. Correct.
  To14: Progress in Mathematics 307, Birkhäuser Cham, 2014 (hardcover 7 January 2014, eBook December 2013),
  doi:10.1007/978-3-319-00596-6. Correct.
  Du: R. Durrett, Probability: Theory and Examples, 5th ed., CUP 2019 (Crossref doi:10.1017/9781108591034, edition 5); the
  series number 49 is standard. Correct.
  Zy: Trigonometric Series, 3rd ed., CUP (Crossref doi:10.1017/CBO9781316036587, edition 3; Crossref gives the online date
  2003, while the printed Cambridge Mathematical Library edition is dated 2002). Acceptable.
- Every bibliography item is cited; every citation resolves.

## Duty 5 — build and writing rules

- Build: I copied `main.tex` (the only source file) to `/tmp/wb_audit2/build` and ran `pdflatex -interaction=nonstopmode` three
  times. Every pass exited 0. The final log has no LaTeX or package warnings, no undefined references or citations, no "Rerun"
  request, and no overfull or underfull boxes. Output: 21 pages, letter size, all fonts embedded (`pdffonts`).
- Committed PDF matches the source: the text extracted with `pdftotext -layout` from the committed `main.pdf` and from the
  rebuilt PDF is identical. The md5 sums differ only because of timestamps. `main.tex` still has md5
  15089015a82c6b89efa5f02d0744bd23 at the end of the audit.
- Metadata (committed and rebuilt): Title = paper title, Author = "Curated by Paata Ivanisvili", Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; it renders exactly as "Curated by Paata Ivanisvili" on
  p. 1 and in the even-page running heads. No affiliation, address or e-mail.
- Last line before the bibliography: line 875, the prescribed acknowledgment sentence, verbatim, directly under
  `\subsection*{Acknowledgments}`. It is followed only by a blank line and `\begin{thebibliography}`.
- Names: a case-insensitive search of `main.tex` and of the PDF text for company, AI-lab, product and agent names (and "agent",
  "LLM", ".com", etc.) finds them only in the acknowledgment line. The other hits are publisher names in bibliographic data
  (Cambridge University Press, Birkhäuser/Springer) and a false positive ("Cambridge Mathematical Library"). This complies
  with the rule.

## Verdict

**PASS WITH MINOR REVISIONS.**

The mathematics is correct. Theorems 1.1 and 1.2 and every proof in §§2–11 check out as written. The blind items come out as
follows: item 2 VALID WITH FIXES (wording, R1); item 7 VALID; item 8 VALID; item 9 VALID WITH FIXES (quotation notation,
R3); item 10 VALID as formulated. The build, metadata, author line, acknowledgment line and names all comply. Three local
corrections are required. None of them affects a result.

### Required changes

- **R1** (main.tex line 616, proof of Proposition 7.2, "Failure of (W3) and (W4)_a"). Replace
  `$|p_k+te\mp\eta_ke^\perp-c_k|^2=t^2+(R_k\mp\eta_k)^2$`
  by
  `$|p_k+te\pm\eta_ke^\perp-c_k|^2=t^2+(R_k\pm\eta_k)^2$`
  and leave the rest of the sentence unchanged. With `\mp`, "the lower sign" is +, the upper layer, which lies outside B_k, so
  the sentence currently asserts the opposite of what is meant. With `\pm`, "lower sign" means −, the lower layer, which lies
  inside B_k.
- **R2** (main.tex line 176). The value C_K = 4C is true, but the given argument proves only 8C for the sum in (1.2). Replace
  the sentence
  `Then \eqref{eq:CZ} holds with $d=1$, $\alpha=1$ and $C_K=4C$: if $|x-y|\ge2|x-x'|$, every point $z$ of the segment $[x,x']$ satisfies $|z-y|\ge|x-y|-|x-x'|\ge|x-y|/2$, and the mean value theorem gives $|K(x,y)-K(x',y)|\le4C|x-x'|/|x-y|^2$, and in the same way $|K(y,x)-K(y,x')|\le4C|x-x'|/|x-y|^2$.`
  by
  `Then \eqref{eq:CZ} holds with $d=1$, $\alpha=1$ and $C_K=4C$: if $|x-y|\ge2|x-x'|$, the point $z_s:=x+s(x'-x)/|x'-x|$, $0\le s\le|x-x'|$, satisfies $|z_s-y|\ge|x-y|-s$, so integrating the gradient bound along $[x,x']$ gives $|K(x,y)-K(x',y)|\le C\int_0^{|x-x'|}(|x-y|-s)^{-2}\dd s=\frac{C|x-x'|}{|x-y|(|x-y|-|x-x'|)}\le\frac{2C|x-x'|}{|x-y|^2}$, and in the same way $|K(y,x)-K(y,x')|\le2C|x-x'|/|x-y|^2$.`
  A minimal alternative: replace `$C_K=4C$` by `$C_K=8C$` and keep the rest. No other line uses the value.
- **R3** (main.tex lines 56, 58, 62, the NTV quotation, and line 92). NTV write Λ, not A. In the quotation replace
  `there exist $A\ge1$, $C<\infty$` by `there exist $\Lambda\ge1$, $C<\infty$` (line 56),
  `|\langle T\chi_Q,\chi_Q\rangle|\le C\mu(AQ)` by `|\langle T\chi_Q,\chi_Q\rangle|\le C\mu(\Lambda Q)` (line 58), and
  `|\langle T\chi_{Q'},\chi_Q\rangle|\le C\mu(AQ),\qquad|\langle T\chi_Q,\chi_{Q'}\rangle|\le C\mu(AQ').` by
  `|\langle T\chi_{Q'},\chi_Q\rangle|\le C\mu(\Lambda Q),\qquad|\langle T\chi_Q,\chi_{Q'}\rangle|\le C\mu(\Lambda Q').` (line 62).
  In line 92 replace `while $A$ is a free enlargement of the right-hand sides,` by
  `while $A$ (denoted $\Lambda$ in \cite{NTV}) is a free enlargement of the right-hand sides,`.
  (Then update the sentence in `STATUS.md`, lines 6–7, that lists "A ≥ 1" as an OCR correction; that file is the paper
  owner's.)

### Optional changes

- **O1** (Proposition 6.5, (W4)_a). Applying Lemma 6.4 to aB when R < η^{1/2}/4 ≤ aR gives the constant 48.4 for every a > 1
  in place of max(48.4, 4.01 + (1+a)/750). This is cosmetic.
- **O2** (§1.3 constants paragraph and the proof of Theorem 1.2). Each of the two pairings is at most C_KC₀(2Nμ(Q) +
  μ(aQ∖Q)) ≤ 2NC_KC₀μ(aQ) (for balls C_KC₀μ(aB)), so C + 2NC_KC₀ and C + C_KC₀ suffice. The stated constants are valid.
- **O3** (Question 11.4, last sentence). Sharper wording: "By Proposition 8.2, the martingale quantity of §8 is O(n^{1/4})
  under constraint (a), so such an example would need a different mechanism."
- **O4** (line 79). "This is the definition of \cite[\S0]{NTV}, where the two differences are bounded separately and any
  $\alpha>0$ is allowed; the two versions agree up to the constant."
- **O5** (Remark 2.2). In the list of facts used in the proofs of the conditions that hold, also mention the chord-length
  estimates (Lemmas 6.3 and 6.4 and the inclusions in the proof of Proposition 10.1), which hold equally for open balls.

## Re-review (round 1)

2026-12-07, 15:07–15:17 UTC. Reviewed version: `main.tex` md5 d464b230f47a65187f6424ba10cedcc8 (891 lines), `main.pdf` md5
63a98649e7447f90a0d3a5a531172aae (21 pages). It is compared with the audited source, saved as `/tmp/wb_main_before_rev.tex`
(md5 15089015…). `diff` gives 14 hunks. Each is listed in `REVISIONS.md`, and there is no unlisted change. Line numbers
below refer to the revised `main.tex`. I edited nothing except this report.

### My requests

- **R1** (l. 620): applied as requested (`\pm` twice, rest of the sentence unchanged). The sentence is now correct. For the
  lower sign, t² + (R_k − η_k)² ≤ R_k², because t² ≤ ¼ < 2R_kη_k − η_k² = ½ − η_k²; so the lower layer lies in B_k. For the
  upper sign the value exceeds R_k². My script (rerun, see below) confirms: lower layer inside, upper layer outside.
- **R2** (l. 180): my text, verbatim. Rechecked:
  - the segment [x, x′] stays at distance at least |x−y|/2 from y, where K is smooth;
  - ∫₀^h (r−s)⁻² ds = h/(r(r−h)) ≤ 2h/r² for h ≤ r/2, so each difference is at most 2C|x−x′|/|x−y|²;
  - the sum is at most 4C|x−x′|/|x−y|², and the size bound C/|x−y| ≤ 4C/|x−y| holds.

  So C_K = 4C is now proved.
- **R3** (l. 56, 58, 62 and 96). The quotation now has Λ ≥ 1, μ(ΛQ), μ(ΛQ) and μ(ΛQ′). These are exactly the replacement
  texts I gave, which follow NTV's printed page. Line 96 reads "while A (denoted Λ in [NTV]) is a free enlargement …".
  `STATUS.md` (l. 6–8) now lists "Λ ≥ 1" among the OCR corrections, and adds that the quotation keeps NTV's Λ while the
  paper writes A.
- **O3** (Question 11.4, l. 875): applied in a slightly different form, "the martingale quantity of §8 is at most
  1+½n^{1/4} under the constraints used there". This is exactly the conclusion of Proposition 8.2 under its hypotheses
  (θ₀ constant, θ_n ∈ [0,1], condition (a)). Correct.
- **O4** (l. 79): my text, verbatim. Correct: a kernel that satisfies NTV's condition with exponent α > 1 also satisfies it
  with α = 1, because |x−x′| ≤ |x−y|/2. So both definitions give the same class of kernels, with constants within a factor
  of 2. The formula for T_ε is now the display at l. 80–82; its content is unchanged.
- **O5** (Remark 2.2, l. 183): applied together with audit 1's O6; checked below.
- O1 and O2 were not applied. They were optional, and the stated constants are valid.

### Audit 1's changes

- **Line 79**: identical to my O4 (above).
- **Proof of Lemma 5.7 (l. 453)**: the kernel now reads K_β(x,y) = Σ_i 2^{Mi}[Λ_i(t)c_i(t) + Λ_i(u)c_i(u)]g(2^{Mi}r).
  Correct: on the layers ζ(±η) = 1, so φ_i = Λ_i c_i in Definition 5.5. The old text omitted the arguments of Λ_i.
- **Proposition 6.5 (l. 564)**: the choices are now "η_k < (a−1)/2" and "Y_k + η_k < Y_k − ½ + a/2". Correct.
  - Since aQ_k = [−a/2, a/2] × [Y_k − ½ − a/2, Y_k − ½ + a/2], the two strict inequalities are equivalent.
  - They can be met because η_k → 0. Horizontally, the layers lie in [−½, ½] ⊂ (−a/2, a/2).
  - With strict inequalities, the upper layer also lies in the open and half-open versions of aQ_k. So Remark 2.2's "room
    to spare" now holds literally for this square. (E1's corresponding choice at l. 306 was already strict.)
  - Nothing else in the proof depends on the change.
- **Example R (l. 720)**: "If E ∪ F meets only one layer of β_n, then err_n = 0". Correct: every pair (x, y) then lies on
  one layer, where K = K₁ and |x−y| = |t−u| (Lemma 5.6(c)). So the cross-layer terms vanish, and they are the only source
  of err_n. The old wording could be read as allowing E and F to meet different layers, where err_n need not vanish.
- **Proof of Lemma 7.1 (l. 604–606)**: the square is now [ξ, ξ+ℓ] × [Y_k′+υ, Y_k′+υ+ℓ], and no α or β is left in the
  proof. I rederived the formulas:
  - the point p_k + te + σηe⊥ = ((t−ση)/√2, Y_k′ + (t+ση)/√2) lies in Q if and only if √2ξ + ση ≤ t ≤ √2(ξ+ℓ) + ση and
    √2υ − ση ≤ t ≤ √2(υ+ℓ) − ση, which gives u_σ and v_σ as printed;
  - the rest is unchanged: each endpoint is a maximum or minimum of terms that move by 2η when σ changes sign, and the empty
    case gives |C^{−σ}| ≤ 4η;
  - my random test (200 000 squares, maximum ratio 4.000000) uses the same formulas.
- **Remark 2.2 (l. 183), first new clause**: "besides elementary inclusions such as B̄(q,ℓ) ⊂ 3Q for q ∈ Q and chord-length
  estimates (Lemmas 6.3 and 6.4 and the inclusions in the proof of Proposition 10.1), which hold verbatim for the open and
  half-open versions". Correct, and the three references resolve to these results.
  - If q lies in an open cube, or in a half-open cube c + [−ℓ/2, ℓ/2)^N, then B̄(q,ℓ) lies in the open, respectively
    half-open, 3Q. This is the inclusion used at l. 622.
  - For an open disc, the sets T^± of Lemma 6.3 are open intervals with the same endpoints, so the bound is unchanged.
  - In Lemma 6.4, q ∈ B(z,R) gives B̄(q,2R) ⊂ B(z,3R); the rest is measure counting.
  - Inclusions (1) and (2) in the proof of Proposition 10.1 come from the inequalities h₋(r)² ≤ h₊(ar)² and
    h₋(ar)² ≤ h₊(3ar)². These give the same inclusions for open chords, and the mass formula for μ₀(3aB ∩ U′_n) is unchanged.
- **Remark 2.2, new last sentence**: "If cubes of all orientations are admitted, Examples E1, S and R′ remain valid without
  change …". Correct. Admitting more cubes only strengthens (W1) and (W2)_a.
  - The positive conditions of E1 hold for every bounded Borel set (Φ_ε ≡ 0 by antisymmetry). Its failing (W2)_a is
    witnessed by the axis-parallel squares Q_k = [−½, ½] × [Y_k − 1, Y_k] (l. 306).
  - The positive conditions of S are ball conditions, and its (W1) and (W2)_a fail on squares of the same kind (l. 564).
  - R′ makes claims only about balls.
  - S′ and R are rightly not listed: S′ fails for a 45° square, as the remark says, and R's proof of (W2)_a uses squares
    whose faces are parallel to the layers.
  - The sentence is compatible with `STATUS.md`, which claims nothing "about rotated cubes beyond Remark 2.2".
- **Question 11.3 (l. 871)**: "Open cases include all d ∈ (0, N−1] ∖ {1} (for instance 0 < d < 1 in ℝ²), …". Correct.
  Theorem 1.1 settles N = 2, d = 1; Proposition 11.1 treats N ≥ 3, d = 1; and Theorem 1.2 needs d > N−1. The new set equals
  the old list (0 < d < 1 in ℝ², non-integer d, integers 2 ≤ d ≤ N−1).
- **Zygmund locator (l. 266)**: `\cite[Chapter~V, \S6]{Zy}`.
  - Volume I, Chapter V, §6 is "Lacunary series" (pp. 202–208 in the 1959 edition and its reprints; the 2002 edition keeps
    the numbering). So the locator is not wrong.
  - The classical statement closest to Lemma 4.1, however, is Theorem (8.20) of Chapter V. It compares the L^p norms of a
    Hadamard-lacunary sum with its L² norm, and it lies in §8, "Rademacher series and their applications". It is cited
    this way, for example, in D. Girela and J. Á. Peláez, Ann. Acad. Sci. Fenn. Math. 29 (2004), 459–469, proof of
    Proposition 1.
  - See O7 below. Nothing depends on this citation, since Lemma 4.1 is proved in full.
- **`STATUS.md`, "concentric" note (l. 62)**: "concentric pairs of discs with radius ratio larger than a". Correct. A ball
  of radius r whose centre is at distance h from the plane meets the plane in a disc of radius (r² − h²)^{1/2}. The ball aB
  meets it in the concentric disc of radius (a²r² − h²)^{1/2}. The ratio is at least a, with equality only for h = 0.

### Build, PDF and metadata

- **Build.** Three pdflatex passes on a copy in `/tmp/wb_rr1/build` each exit with 0. The log has no warning, no undefined
  reference or citation, no rerun request, and no overfull or underfull box. The only matches for these words are the
  package names infwarerr and rerunfilecheck. The output has 21 pages.
- **Committed PDF.** It matches the source.
  - The `pdftotext -layout` texts are identical, and all 21 pages render pixel-identically at 50 dpi.
  - Both files have 491 536 bytes. They differ in 68 bytes, all at the end of the file: the creation and modification
    dates and the trailer /ID.
- **Metadata.** Identical to the fresh build apart from the dates: Title = paper title, Author = "Curated by Paata
  Ivanisvili", Creator and Producer empty. Lines 1–40 are unchanged, including `\hypersetup` and
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- **Acknowledgment.** The prescribed sentence is unchanged and is still the last line before the bibliography (now l. 879).
  The bibliography is unchanged, and the changed lines contain no names covered by the writing rule.
- **Other files.**
  - `code/` is unchanged (git).
  - `STATUS.md`'s quotation note says Λ (see above).
  - My `code_audit2/audit2_checks.py`, rerun on one core (0.32 s), reproduces `audit2_checks.txt` exactly.

### Verdict (round 1)

**PASS. The paper may be marked final.** The required changes are applied correctly: R1–R3 of this audit, and R1 of audit
1 (which is my R2). My O3–O5 and audit 1's O1–O9 are also applied correctly and introduce no error. The build is clean, and
the committed PDF matches the source.

Remaining optional suggestions (no required change):

- **O6** (Remark 2.2, last sentence). The phrase "the conditions claimed to hold concern all sets (E1)" is loose: for E1
  these conditions concern cubes and balls, but they are proved for all sets. "are proved for all sets (E1) or concern
  only balls (S, R′)" would be more exact.
- **O7** (l. 266). `\cite[Chapter~V, \S6 and Theorem~(8.20)]{Zy}` would also point to the L^p–L² comparison for lacunary
  sums.
- **O8** (l. 604–606). The letter υ (`\upsilon`) is easy to misread as the v of v_σ in the same display. One alternative is
  [x₀, x₀+ℓ] × [Y_k′+y₀, Y_k′+y₀+ℓ]; x₀ and y₀ are not used elsewhere in the paper.
- O1 and O2 of the first round remain optional.
