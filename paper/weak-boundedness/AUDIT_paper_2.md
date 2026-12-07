**Status: IN PROGRESS (started 2026-12-07 14:25 UTC). Audited version: main.tex md5 15089015a82c6b89efa5f02d0744bd23, main.pdf md5 9e7a60430b19309e4f2dc08c666b14aa.**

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
  (12/π + 16)·1.6/(1 − 2^{−24}) + (16/π)2^{−14} = 31.712 ≤ 31.8; 8 + 8/π + 8/(1 − 2^{−24}) + (2^8 + 3·2^9 + 4π)2^{−14} =
  18.659 ≤ 18.7; the localisation count (ℓ/|N_{i−1}| + 3)2^{2−Mi} ≤ 2^{6−M}ℓ, the Λ-replacement cost 3·2^{9−M}ℓ and the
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

## Duty 2 — the verified core as written

(in progress)

## Duty 3 — wording versus status

(in progress)

## Duty 4 — citations and quotations

(in progress)

## Duty 5 — build and writing rules

(in progress)

## Verdict

(pending)
