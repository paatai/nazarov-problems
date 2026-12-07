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

(in progress)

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
