# Constructor C (third pass) — N105 / P051-Q2: Problem prob:K2 (Proposition K2 without hypothesis (b))

Author: Curated by Paata Ivanisvili. Third pass, 2026-12-10. Statement, notation and sources: `NOTE.md`,
`paper/dilation-transport/main.tex` (version 2: Proposition K2 at lines 750–761, Problem prob:K2 at lines 883–885,
Lemma transfer, Proposition boundary), `constructor_A.md` ([A]), `constructor_B.md` ([B]), `AUDIT.md`. Code: `code_C/`.

**Status: complete for this pass (§0–§8).**

## 0. Results (tags)

| # | Statement | Tag |
|---|-----------|-----|
| C1 | Under (a), det DΦ(x_1,λ) is affine in λ, and every boundary-ray density ρ_{x_1} is a one-dimensional κ-concave density on (0,1) (ρ^{κ/(1−κ)} concave / log-concave / convex) | [proved] §2 |
| C2 | **Share-transfer theorem.** K2 with (b) replaced by the per-ray share condition (S): λ ↦ s·w(x_1)/(1−s) + ∫_0^λ ρ_{x_1} is κ-concave on [0,1] (w = ∫_0^1 ρ_{x_1}). Uses (I2) at the boundary points (all initial pieces of the boundary rays). Proof: Lemma transfer along each ray in the coordinate of the concave map from ν_κ built from the ray's own tail, bathtub for ν_κ, perspective monotonicity, Fubini. Sharp constant | [proved] §3 |
| C4 | Closed form: for C² rays, (S) ⟺ s·w·ρ′(0) ≤ (1−κ)(1−s)ρ(0)² (a condition at the boundary point of each ray) | [proved] §3 |
| C2′ | (S) holds on every ray with nonincreasing ρ_{x_1} (any κ); for κ = ½ and affine ρ (uniform measures) (S) ⟺ ρ(1) ≤ s^{−1/2}ρ(0) | [proved] §3 |
| C2″ | Uniform measure on (0,1)², h nondecreasing Lipschitz with 1 − h(0+) ≤ s^{1/2}: (a) holds, (b) fails whenever h is not constant, and (I2) at the boundary points gives μ(A) ≥ (δ√s + 1 − δ)² | [proved] §4 |
| C3 | K2 with (b) replaced by (b1): ρ_{x_1} ≤ ρ_{x_1}(1−δ) on (0,1−δ) and ≥ on (1−δ,1); strictly weaker than (b), uses only (H_T); elementary | [proved] §5 |
| C6 | Uniform square, C¹ core boundary with h + Dh′ > 0: the supremum of μ(B) under (I2) along all boundary rays equals δ(1−s) + ½δ(1−δ)∫(r_1−r_0)_+; so boundary rays suffice iff ∫(r_1−r_0)_+ ≤ 2(1−√s)² (δ-free). Always true if s ≤ 1/9. In this class (b) holds only for constant h | [proved] §6 |
| C7 | **Counterexample: (b) cannot simply be dropped.** Uniform square, h = (1/200)(1 − ½cos πx + (2/5)sin 50πx): (a) holds, and for every δ there is B with (I2) along every boundary ray (all initial pieces) and μ(K∖B) < φ_{1/2,δ}(μ(C)) | [proved] §6; [numerical] confirmation |
| N1 | (S) and (b) are incomparable: (S) fails on 23–58% of the rays of K2's own Unif⊗Exp examples; (S) holds on all rays of uniform-square examples where (b) fails on more than half of the rays | [numerical] §8 |
| N2 | Per-ray share transfer with the largest admissible virtual cores does not suffice in general: for the log-concave configuration e^{−x_2−V(x_1)}, V = 3.38x_1 + 1.90(x_1−0.297)², h = 2.02 + 1.64cos πx_1 + 0.74cos 2πx_1 − 0.05cos 3πx_1, δ = 0.2: ∫(per-ray C2.1 bound) = 1.0036(1−φ(s)), while the true boundary-ray supremum is 0.840(1−φ(s)). Near the product extremal the summed per-ray bound is 1 − cε² (c > 0) for all perturbations tested | [numerical] §8 |
| N3 | In the configuration of C7 the extremal comb sets also satisfy (I_T) along all sampled interior Knothe segments (16,000+ segments, no violation; a deliberately bad comb is flagged 220/600 times): evidence that Problem prob:K2 has a negative answer for Knothe rays | [numerical] §8 |
| — | Main remaining gap: Proposition K2 without (b) under (I_T) along **all** Knothe rays. By C7 the interior rays must be used; N3 suggests that even they do not suffice. The missing statement is the "interior combs" lemma of §8 (negative answer); its failure would make the interior-ray lemma of §8 the missing 2D transfer | [open] |

## 1. Setting

Notation of Proposition K2 (paper lines 750–761): I ⊂ R an open interval, b convex, t concave, b < t,
K = {(x_1,x_2): x_1 ∈ I, b(x_1) < x_2 < t(x_1)}; μ a κ-concave probability on R², −∞ < κ ≤ ½, with continuous density
p > 0 on K, p = 0 off K; h locally Lipschitz, b < h < t; C = {x ∈ K: x_2 ≥ h(x_1)}, s = μ(C) ∈ (0,1), U = K∖C;
T = (T_1(x_1), T_2(x_1,x_2)) the Knothe map μ_C → μ, so T_2(x_1,h(x_1)) = b(T_1(x_1)); D := T_1 − id, β := b∘T_1;
Φ(x_1,λ) = (1−λ)(x_1,h(x_1)) + λT(x_1,h(x_1)) = (x_1 + λD(x_1), h(x_1) + λ(β(x_1) − h(x_1))), λ ∈ (0,1);
ρ_{x_1}(λ) = p(Φ(x_1,λ))|det DΦ(x_1,λ)|, w(x_1) := ∫_0^1 ρ_{x_1}; φ = φ_{κ,δ}, χ(u) = 1 − φ(1−u), ω(u) = χ(u)/u.
Hypothesis (a) of K2: Φ locally Lipschitz and injective on I × (0,1), image ⊂ U of full measure in U, λ∘Φ^{−1} decreasing in x_2
on vertical lines. Hypothesis (b): ρ_{x_1} nondecreasing on (0,1) for a.e. x_1.

**(I2) at the boundary points, in ray coordinates.** For x = (x_1,h(x_1)) and y = Φ(x_1,λ′), the segment [x,y] is
Φ(x_1,[0,λ′]), traversed at the constant speed |T(x) − x| > 0 (T(x) ∈ ∂K lies strictly below x since b(T_1(x_1)) < h, or, if
T_1(x_1) ≠ x_1, at a different abscissa). So, with E_{x_1} := {λ ∈ (0,1): Φ(x_1,λ) ∈ B},
  (P) |E_{x_1} ∩ (0,λ′)| ≤ δλ′ for every λ′ ∈ (0,1]   ("prefix sparsity", anchored at the core end λ = 0),
which is the condition mes(B ∩ [x,y]) ≤ δ|x−y| for all y on the boundary ray. (H_T) at x is the case λ′ = 1 only.
E_{x_1} is a Borel section of the Borel set Φ^{−1}(B).

## 2. The boundary rays carry κ-concave measures (C1) [proved]

**Lemma C1.** (i) det DΦ(x_1,λ) = a_0(x_1) + a_1(x_1)λ with a_0 = (β − h) − Dh′, a_1 = D′(β − h) − D(β′ − h′), at every x_1
where h, T_1 and β are differentiable. (ii) If moreover det DΦ(x_1,·) does not vanish on (0,1), then ρ_{x_1} is
κ/(1−κ)-concave on (0,1): for λ, λ′ ∈ (0,1), t ∈ (0,1), ρ(tλ + (1−t)λ′) ≥ M_{κ/(1−κ)}(ρ(λ),ρ(λ′);t). Equivalently
(Borell, n = 1) the measure ρ_{x_1}(λ)dλ on (0,1) is κ-concave; in particular ρ_{x_1} is unimodal.

*Proof.* (i) ∂_{x_1}Φ = (1 + λD′, h′ + λ(β′ − h′)), ∂_λΦ = (D, β − h), so
det DΦ = (1 + λD′)(β − h) − D(h′ + λ(β′ − h′)), which is affine in λ.
(ii) λ ↦ Φ(x_1,λ) is affine, so λ ↦ p(Φ(x_1,λ)) is γ-concave on (0,1) with γ = κ/(1−2κ) ∈ (−½, ∞] (Borell's
characterization of κ-concave measures on R² with a density, as used in Step 3 of K2; γ = ∞ means p constant for κ = ½).
ℓ(λ) := |det DΦ(x_1,λ)| is affine and positive on (0,1), i.e. 1-concave. Hölder's inequality for power means,
M_γ(a_1,a_2;t)·M_1(c_1,c_2;t) ≥ M_{γ′}(a_1c_1,a_2c_2;t) with 1/γ′ = 1/γ + 1 (valid because γ + 1 > 0; this is the
inequality used in K2 Step 3 with exponent 1 in place of ½; for γ = ∞, a_1 = a_2 is constant and γ′ = 1), gives that
ρ = (p∘Φ)·ℓ is γ′-concave with γ′ = γ/(1+γ) = κ/(1−κ). ∎

So the Knothe boundary rays are "κ-concave needles" for U. What they lack, compared with Klartag's needles, is an attached
piece of the core with the right share; Theorem C2 supplies it by hypothesis. (Remark: the image of Φ need not extend to a
foliation of C; the backward extensions of the rays may cross inside C.)

## 3. The share-transfer theorem (C2) [proved]

Throughout, φ = φ_{κ,δ}(u) = M_κ(u,1;δ) (concave on [0,1] for κ ≤ 1), χ(u) = 1 − φ(1−u) (convex, χ(0) = 0), so
ω(u) = χ(u)/u is nondecreasing on (0,1]. ν_κ is the model of the paper (density p_κ nonincreasing on (0,c_κ), tail
S(ξ) = (1−κξ)^{1/κ}, resp. e^{−ξ}), and S(δξ) = φ(S(ξ)) (Lemma model(c)); S^κ (resp. log S) is affine, so
  (3.1) M_κ(S(ξ),S(η);t) = S(tξ + (1−t)η) for ξ, η ∈ [0,c_κ), t ∈ [0,1].

**Lemma C2.1 (one ray; mirror image of Proposition boundary).** Let ρ ≥ 0 be continuous on [0,1) with
w := ∫_0^1 ρ ∈ (0,∞), let m_0 > 0, F(λ) := m_0 + ∫_0^λ ρ on [0,1], W := F(1) = m_0 + w, and assume F is κ-concave on
[0,1], i.e. F(tλ + (1−t)λ′) ≥ M_κ(F(λ),F(λ′);t). If E ⊂ (0,1) is Borel and |E ∩ (0,λ′)| ≤ δλ′ for all λ′ ∈ (0,1], then
  ∫_E ρ ≤ W χ(w/W) = W(1 − φ(m_0/W)).
For the model ray (F/W = S∘Λ^{−1} with Λ affine, see below) and E = Λ((0,δξ_0)) this is an equality.

*Proof.* (0) Reduction to ρ > 0 on [0,1). Put ψ = F^κ/κ (ψ = log F if κ = 0); ψ is C¹ on [0,1) and concave, so
ψ′ = ρF^{κ−1} ≥ 0 is nonincreasing. If ρ(λ_1) = 0 for some λ_1 ∈ [0,1), then 0 ≤ ψ′ ≤ ψ′(λ_1) = 0 on [λ_1,1), so the zero set
of ρ in [0,1) is an interval [λ_1,1). λ_1 = 0 would give w = 0; so λ_1 > 0, ρ > 0 on [0,λ_1). Then ∫_E ρ = ∫_{E∩(0,λ_1)} ρ, and the
rescaled data E_1 = λ_1^{−1}(E ∩ (0,λ_1)), ρ_1(u) = λ_1ρ(λ_1u), F_1(u) = F(λ_1u) satisfy the hypotheses with the same m_0, w,
W and ρ_1 > 0 on [0,1) (|E_1 ∩ (0,u′)| = λ_1^{−1}|E ∩ (0,λ_1u′)| ≤ δu′). So assume ρ > 0 on [0,1). (For the boundary rays of §1,
ρ = p∘Φ·|det DΦ| with det DΦ affine and not identically 0, so a zero set [λ_1,1) is impossible and ρ > 0 on [0,1) under (S).)
(1) Coordinates. q := m_0/W ∈ (0,1). Ḡ := F/W is a C¹ increasing homeomorphism [0,1] → [q,1] with Ḡ′ = ρ/W > 0 on [0,1).
Let ξ_0 := S^{−1}(q) ∈ (0,c_κ) and Λ := Ḡ^{−1}∘S : [0,ξ_0] → [0,1], a decreasing homeomorphism with Λ(0) = 1,
Λ(ξ_0) = 0, C¹ on (0,ξ_0] with Λ′(ξ) = −W p_κ(ξ)/ρ(Λ(ξ)) < 0.
(2) Λ is convex. For ξ, η ∈ [0,ξ_0], t ∈ [0,1], κ-concavity of Ḡ and (3.1) give
Ḡ(tΛ(ξ) + (1−t)Λ(η)) ≥ M_κ(S(ξ),S(η);t) = S(tξ + (1−t)η) = Ḡ(Λ(tξ + (1−t)η)); Ḡ is increasing, so
tΛ(ξ) + (1−t)Λ(η) ≥ Λ(tξ + (1−t)η). Hence ϖ := |Λ′| = −Λ′ is positive, continuous and nonincreasing on (0,ξ_0].
(3) Change of variables. E′ := {ξ ∈ (0,ξ_0): Λ(ξ) ∈ E} is Borel; for Borel X ⊂ (0,1),
  ∫_X ρ = W ν_κ(Λ^{−1}X)   (because ρ(Λ(ξ))|Λ′(ξ)| = W p_κ(ξ)),   |X| = ∫_{Λ^{−1}X} ϖ dξ.
(4) Transfer. Λ maps (η,ξ_0) onto (0,Λ(η)), so for η ∈ (0,ξ_0), with W_ϖ(dξ) = ϖ dξ:
W_ϖ(E′ ∩ (η,ξ_0)) = |E ∩ (0,Λ(η))| ≤ δΛ(η) = δ W_ϖ((η,ξ_0)). This is (eq:Wsparse) of Lemma transfer with weight ϖ
(positive, nonincreasing, continuous on (0,ξ_0]); the lemma gives |E′| ≤ δξ_0.
(5) Bathtub (Lemma bathtub, p_κ nonincreasing, ℓ = δξ_0 < c_κ) and Lemma model(c):
∫_E ρ = W ν_κ(E′) ≤ W ∫_0^{δξ_0} p_κ = W(1 − S(δξ_0)) = W(1 − φ(S(ξ_0))) = W(1 − φ(q)) = W χ(1 − q) = W χ(w/W).
Equality: if Λ is affine, Λ(ξ) = 1 − ξ/ξ_0, then E = Λ((0,δξ_0)) = (1−δ,1) is prefix-sparse
(|E ∩ (0,λ′)| = (λ′ − 1 + δ)_+ ≤ δλ′) and every inequality above is an equality. ∎

**Theorem C2 (share transfer).** Assume the setting of Proposition K2 with hypothesis (a), but not (b). Assume
(S) for a.e. x_1 ∈ I there is m_0(x_1) ≥ s·w(x_1)/(1−s) such that λ ↦ m_0(x_1) + ∫_0^λ ρ_{x_1} is κ-concave on [0,1].
Let B ⊂ U be Borel with mes(B ∩ [x,y]) ≤ δ|x−y| for every boundary point x = (x_1,h(x_1)) and every y ∈ [x,T(x)]
((I2) at the boundary points along their Knothe rays). Then μ(B) ≤ 1 − φ_{κ,δ}(s), i.e. μ(A) ≥ φ_{κ,δ}(μ(C)) for A = K∖B.

*Proof.* By (a) and the area formula, μ(B) = ∫_I ∫_{E_{x_1}} ρ_{x_1} dλ dx_1 and ∫_I w dx_1 = μ(Φ(I×(0,1))) = μ(U) = 1 − s.
For a.e. x_1: h, T_1 and b∘T_1 are differentiable at x_1 (h locally Lipschitz, T_1 locally absolutely continuous, b convex),
so ρ_{x_1} is continuous on [0,1) (p continuous on K, Φ(x_1,[0,1)) ⊂ K, det DΦ(x_1,·) affine by Lemma C1); E_{x_1} is prefix-sparse
(§1); and (S) holds. Lemma C2.1 with m_0 = m_0(x_1), W = m_0 + w ≥ w/(1−s), and the monotonicity of ω give
∫_{E_{x_1}} ρ_{x_1} ≤ W χ(w/W) = w ω(w/W) ≤ w ω(1−s). Integrating, μ(B) ≤ ω(1−s)(1−s) = χ(1−s) = 1 − φ(s). ∎

Constants: none are lost; the bound is the sharp one, and C2 is an equality for the model configurations of Lemma C2.1
(e.g. the product of a uniform factor with ν_κ-type rays, where all inequalities are equalities ray by ray).

**Lemma C4 (closed form of (S)).** Let ρ ∈ C²([0,1)) be positive and κ/(1−κ)-concave (as all boundary-ray densities are by
Lemma C1 when p is C²), R(λ) = ∫_0^λ ρ. Then m_0 + R is κ-concave on [0,1] iff m_0 ρ′(0) ≤ (1−κ)ρ(0)². Consequently
  (S) ⟺ for a.e. x_1:  s · w(x_1) · ρ′_{x_1}(0) ≤ (1−κ)(1−s) · ρ_{x_1}(0)²,
a condition on the boundary point of each ray (value and slope of ρ at λ = 0) and the ray mass only.

*Proof.* F = m_0 + R is C¹ with F′ = ρ; F is κ-concave iff ψ = F^κ/κ (log F) is concave iff ψ′ = ρF^{κ−1} is nonincreasing iff
ρ′F ≤ (1−κ)ρ² on [0,1). This holds where ρ′ ≤ 0. Put γ′ = κ/(1−κ). Since ρ^{γ′} is concave (γ′ > 0), resp. log ρ concave,
resp. ρ^{γ′} convex (γ′ < 0), the set P = {ρ′ > 0} is an initial interval [0,λ_m) of [0,1) or empty, and
(1−κ)ρρ″ ≤ (1−2κ)ρ′² on [0,1) (this is the second-derivative form of γ′-concavity, 1 − γ′ = (1−2κ)/(1−κ)). On P the condition
reads m_0 ≤ Γ(λ) := (1−κ)ρ²/ρ′ − R, and Γ′ = ρ[(1−2κ)ρ′² − (1−κ)ρρ″]/ρ′² ≥ 0. So Γ is nondecreasing on P and the condition
holds on P iff m_0 ≤ Γ(0) = (1−κ)ρ(0)²/ρ′(0) (no condition if P = ∅). For (S) take m_0 = s·w/(1−s); the admissible
m_0 form the interval (0,Γ(0)], so "some m_0 ≥ s·w/(1−s)" is the same as m_0 = s·w/(1−s). ∎

**Corollary C2′.** (i) Every ray with ρ_{x_1} nonincreasing satisfies (S) (F is concave, hence κ-concave for κ ≤ 1, for every
m_0 > 0). (ii) If κ = ½ and p is constant on K (uniform measure on a planar convex body), then ρ_{x_1} = p|det DΦ| is affine,
with r_0 = ρ(0), r_1 = ρ(1−), and (S) ⟺ r_1 ≤ r_0/√s. Proof of (ii): affine positive ρ is 1-concave = κ/(1−κ)-concave for
κ = ½; ρ′(0) = r_1 − r_0, w = (r_0 + r_1)/2, and Lemma C4 reads s(r_1² − r_0²) ≤ (1−s)r_0², i.e. s r_1² ≤ r_0². [proved]

**Comparison with (b).** (S) is a per-ray balance between the initial slope of ρ and the share s/(1−s) of core mass per unit
ray mass; (b) is a sign condition on ρ′ along the whole ray. Neither implies the other: nonincreasing non-constant rays satisfy
(S) and violate (b); conversely in K2's own examples (uniform × exponential, B's Remark (3)) (S) fails on 23%–58% of the rays
although (b) holds (§7, [numerical]). Also (S) can fail on rays where (b) holds strictly: for κ = ½ affine rays, (b) is
r_1 ≥ r_0 while (S) is r_1 ≤ r_0/√s.

## 4. A class outside Proposition K2: uniform square (C2″) [proved]

**Corollary C2″.** Let μ be the uniform measure on K = (0,1)² (κ = ½, b ≡ 0, t ≡ 1), δ ∈ (0,1), h: (0,1) → (0,1)
nondecreasing and Lipschitz, s = ∫_0^1 (1−h) ∈ (0,1), and assume 1 − h(0+) ≤ √s. Then (a) holds, and every Borel B ⊂ U
with (I2) at the boundary points (along their Knothe rays) has μ(B) ≤ 1 − (δ√s + 1 − δ)². If h is not constant, hypothesis (b)
fails for all x_1 in an interval (x_*,1), so Proposition K2 does not apply. (By the reflection x_1 ↦ 1 − x_1 the same holds for
nonincreasing h with 1 − h(1−) ≤ √s.) Examples: h = 0.4 + 0.2x_1 (s = ½, 1 − h(0) = 0.6 ≤ 0.707); h = 0.5 + 0.45x_1.

*Proof.* Knothe map: the first marginals have densities (1−h)/s and 1, so T_1(x_1) = s^{−1}∫_0^{x_1}(1−h), T_1′ = (1−h)/s > 0
continuous, and T_2(x_1,x_2) = (x_2 − h(x_1))/(1 − h(x_1)), so T(x_1,h(x_1)) = (T_1(x_1),0). D = T_1 − id has D(0+) = D(1−) = 0
and D′ = (1 − h − s)/s nonincreasing, so D is concave and D ≥ 0. Φ(x_1,λ) = (x_1 + λD(x_1), (1−λ)h(x_1)). Where h is
differentiable, det DΦ = −[((1−λ) + λT_1′)h + (1−λ)Dh′] < 0 on [0,1] (h > 0, T_1′ > 0, D ≥ 0, h′ ≥ 0), so
ρ_{x_1}(λ) = (1−λ)(h + Dh′) + λT_1′h is affine and positive, r_0 = h + Dh′, r_1 = T_1′h = (1−h)h/s.
(a): Φ is locally Lipschitz. Fix y_1 ∈ (0,1). For each λ ∈ [0,1] the map ξ ↦ (1−λ)ξ + λT_1(ξ) is an increasing continuous
bijection of (0,1) (T_1 is one), so there is a unique ξ(λ) with Φ_1(ξ(λ),λ) = y_1; ξ(λ) is continuous, and nonincreasing in λ
because (1−λ)ξ + λT_1(ξ) = ξ + λD(ξ) is nondecreasing in λ (D ≥ 0). Hence λ ↦ H(λ) := Φ_2(ξ(λ),λ) = (1−λ)h(ξ(λ)) is
continuous and strictly decreasing (h ∘ ξ is positive and nonincreasing, 1−λ strictly decreasing), with H(0) = h(y_1), H(1) = 0.
So the vertical segment {y_1}×(0,h(y_1)) = U ∩ {x_1 = y_1} is met exactly once by the rays, at λ = H^{−1}(x_2), which is a
decreasing function of x_2. This gives injectivity, image = U, and the monotonicity of λ∘Φ^{−1} on verticals.
(S): since r_0 ≥ h, r_1 ≤ r_0/√s follows from T_1′ ≤ 1/√s, i.e. 1 − h(x_1) ≤ √s, which holds for all x_1 because h is
nondecreasing and 1 − h(0+) ≤ √s. Theorem C2 with Corollary C2′(ii) gives the bound (φ_{1/2,δ}(s) = (δ√s + 1 − δ)²).
(b) fails: if h is non-constant and nondecreasing, then 1 − h(1−) < s (1 − h ≥ 1 − h(1−) everywhere, strictly on an interval).
For x_1 near 1 (with h differentiable at x_1), r_1 − r_0 = h(T_1′ − 1) − Dh′ ≤ h(1 − h − s)/s < 0, so ρ_{x_1} is strictly
decreasing. ∎

So (b) can be dropped for this class, at the price of (I2) along the boundary rays instead of (H_T) at the boundary points.
(The paper's remark in Problem prob:K2 that boundary conditions do not suffice without (b) refers to (H_T), the whole-segment
condition; with all initial pieces of the boundary rays the 1D analogue is exactly Proposition boundary.)

## 5. A weakening of (b) under (H_T) only (C3) [proved; elementary]

**Proposition C3.** In Proposition K2 replace (b) by
(b1) for a.e. x_1: ρ_{x_1} ≤ ρ_{x_1}(1−δ) on (0,1−δ) and ρ_{x_1} ≥ ρ_{x_1}(1−δ) on (1−δ,1).
Then the conclusion holds under (H_T) at the boundary points (the hypothesis of K2). For unimodal ρ (all boundary rays, by
Lemma C1), (b1) holds if the mode is ≥ 1−δ and ρ(1−) ≥ ρ(1−δ). (b) ⟹ (b1), and (b1) allows rays that decrease near λ = 1.

*Proof.* |E_{x_1}| ≤ δ, and with J = (1−δ,1): ∫_E ρ − ∫_J ρ = ∫_{E∖J} ρ − ∫_{J∖E} ρ ≤ ρ(1−δ)(|E∖J| − |J∖E|) =
ρ(1−δ)(|E| − δ) ≤ 0. So μ(B) ≤ μ(R_δ), and K2's Steps 2–4 (which use (a) only, §7 (O1)) give μ(R_δ) ≤ 1 − φ(s). ∎

## 6. Uniform square: exact criterion, and a counterexample to dropping (b) on the boundary rays

**Setting S.** μ uniform on K = (0,1)² (κ = ½), h ∈ C¹([0,1]) with 0 < h < 1, s = ∫_0^1 (1−h), and, with
T_1′ = (1−h)/s, D = T_1 − id, r_0 := h + Dh′, r_1 := T_1′h = (1−h)h/s, assume **r_0 > 0 on [0,1]**.
Under S, (a) holds: det DΦ = −[(1−λ)r_0 + λr_1] < 0 on [0,1]², ∂_1Φ_1 = (1−λ) + λT_1′ > 0 and D(0) = D(1) = 0, so
Φ_1(·,λ) is an increasing bijection of (0,1) for each λ, and on the vertical over y_1 the height H(λ) = Φ_2(ξ(λ),λ) is C¹
with H′ = det DΦ/∂_1Φ_1 < 0, H(0) = h(y_1), H(1) = 0; this gives injectivity, image U and the monotonicity in (a).
ρ_{x_1}(λ) = (1−λ)r_0 + λr_1 is affine, w = (r_0 + r_1)/2, ∫_0^1 w = μ(U) = 1 − s.

**Proposition C6 (exact value of the boundary-ray problem) [proved].** Under S, for every δ ∈ (0,1),
  sup{μ(B) : B ⊂ U Borel, mes(B ∩ [x,y]) ≤ δ|x−y| for every boundary point x and every y ∈ [x,T(x)]}
    = δ(1−s) + ½δ(1−δ)P(h),    P(h) := ∫_0^1 (r_1 − r_0)_+ dx_1,
whereas 1 − φ_{1/2,δ}(s) = δ(1−s) + δ(1−δ)(1−√s)². Hence (I2) along the boundary rays implies μ(A) ≥ φ(s) for all such B
**iff P(h) ≤ 2(1−√s)²** — a condition independent of δ.

*Proof.* Per ray, Q := sup{∫_E ρ: E ⊂ (0,1) Borel, |E ∩ (0,λ′)| ≤ δλ′ ∀λ′}. If r_1 ≥ r_0 (ρ nondecreasing): E = (1−δ,1) is
admissible, and |E| ≤ δ with Lemma bathtub (applied to ρ(1−·)) shows it is optimal: Q = ∫_{1−δ}^1 ρ = δ(r_1 + ½δ(r_0 − r_1)).
If r_1 < r_0 (ρ decreasing): for admissible E, N(λ) := |E ∩ (0,λ)| ≤ δλ, so ∫_E ρ = ∫_0^1 ρ dN = ρ(1)N(1) + ∫_0^1 N(λ)(−ρ′)dλ
≤ δ[ρ(1) + ∫_0^1 λ(−ρ′)] = δw; and the right-aligned combs E_N = ∪_{j<N} ((j+1−δ)/N,(j+1)/N) are admissible
(|E_N ∩ (0,λ′)| ≤ δλ′, with equality at λ′ = (j+1)/N) with ∫_{E_N} ρ → δw. In both cases Q = δw + ½δ(1−δ)(r_1 − r_0)_+.
"≤": the area formula, as in Theorem C2, gives μ(B) ≤ ∫_I Q. "≥": B_N := Φ({(x_1,λ): r_1 ≥ r_0, λ > 1−δ} ∪
{(x_1,λ): r_1 < r_0, λ ∈ E_N}) is Borel (Φ is a homeomorphism of I×(0,1) onto U), satisfies the condition at every boundary
point (each ray section is admissible and Φ(x_1,·) has constant speed), and μ(B_N) → ∫_I Q by dominated convergence. So the
supremum is ∫Q = δ(1−s) + ½δ(1−δ)P. Finally 1 − (δ√s + 1 − δ)² = δ(2−δ) − δ²s − 2δ(1−δ)√s = δ(1−s) + δ(1−δ)(1−√s)². ∎

**Corollary C6.1 [proved].** (i) Under S, P(h) ≤ ∫ r_1 = (s − ∫(1−h)²)/s ≤ 1 − s (because r_0 > 0 gives (r_1 − r_0)_+ ≤ r_1,
and ∫(1−h)² ≥ s²). Since 1 − s ≤ 2(1−√s)² ⟺ s ≤ 1/9: **for every core with s ≤ 1/9 in Setting S, (I2) along the boundary
rays gives the sharp bound, with no monotonicity hypothesis.**
(ii) Integration by parts (D(0) = D(1) = 0) gives ∫Dh′ = −∫D′h, hence ∫_0^1 (r_0 − r_1) = (2/s)∫_0^1 ((1−h) − s)² ≥ 0.
So in Setting S hypothesis (b) (r_1 ≥ r_0 a.e.) holds **only for constant h**: Proposition K2 covers only the product case of
the uniform square, while C2″ and C6.1(i) cover open sets of non-product cores.

**Theorem C7 (hypothesis (b) cannot simply be dropped, even with all initial pieces of the boundary rays) [proved].**
Let μ be uniform on (0,1)² and h(x) = η g(x) with η = 1/200 and
  g(x) = 1 − ½cos(πx) + (2/5) sin(50πx).
Then Setting S holds (so (a) holds), s = 1 − η = 0.995, (b) fails, and P(h) ≥ 1.76·2(1−√s)². Consequently, for every
δ ∈ (0,1) there is a Borel B ⊂ U with mes(B ∩ [x,y]) ≤ δ|x−y| for every boundary point x of C and every y ∈ [x,T(x)], and
  μ(B) > 1 − φ_{1/2,δ}(s) + 0.37·δ(1−δ)(1−√s)²,
i.e. μ(K∖B) < φ_{1/2,δ}(μ(C)). So the conclusion of Proposition K2 fails without (b), even when the condition at the boundary
points is strengthened from (H_T) to (I2) along the whole boundary rays.

*Proof.* General identities for h = ηg, g ∈ C¹, g > 0, ∫g = 1, ηg < 1: s = 1 − η, T_1′ = (1 − ηg)/(1−η),
D = ηG/(1−η) with G(x) = ∫_0^x (1 − g), so r_0 = ηg + η²Gg′/(1−η), r_1 = ηg(1 − ηg)/(1−η), and exactly
  r_1 − r_0 = η²[g(1−g) − Gg′]/(1−η),  P(h) = η²J(g)/(1−η),  J(g) := ∫_0^1 [g(1−g) − Gg′]_+ dx.
Since 1 − √(1−η) = η/(1 + √(1−η)),  P(h)/(2(1−√s)²) = ½J(g)(1 + (1−η)^{−1/2})² ≥ 2J(g).
Now take g as stated: c = ½, A = 2/5, k = 25, g = 1 − c cos(πx) + A sin(2πkx); ∫g = 1, g ≥ 1 − c − A = 1/10.
G = (c/π)sin(πx) − (A/(2πk))(1 − cos 2πkx), g′ = cπ sin(πx) + 2πkA cos(2πkx), and expanding,
g(1−g) − Gg′ = −2ckA sin(πx)cos(2πkx) + R(x), |R| ≤ (c+A)(1+c+A) + c² + cA/k + 2A² = 2.288.
Hence J(g) ≥ ∫_{cos 2πkx < 0} (2ckA sin(πx)|cos 2πkx| − 2.288) dx = 2ckA·I_k − 1.144, with
I_k = ∫_0^1 sin(πx)[−cos 2πkx]_+ dx. From [−cos θ]_+ = 1/π − ½cos θ + (2/π)Σ_{m≥1}(−1)^{m+1}cos(2mθ)/(4m²−1) and
∫_0^1 sin(πx)cos(2πjx)dx = 2/(π(1−4j²)): I_k = 2/π² + 1/(π(4k²−1)) − (4/π²)Σ_{m≥1}(−1)^{m+1}/((4m²−1)(16m²k²−1)), and the
alternating sum lies in (0, 1/(3(16k²−1))), so I_k > 2/π². Thus J(g) > 4ckA/π² − 1.144 = 20/π² − 1.144 > 0.882, and
P/(2(1−√s)²) > 1.76. Admissibility: |G| ≤ c/π + A/(πk) < 0.1643, |g′| ≤ cπ + 2πkA < 64.41, so
r_0 ≥ η[g − η|G||g′|/(1−η)] ≥ η[0.1 − 0.0532] > 0, and 0 < h < 0.01. Proposition C6 gives
sup μ(B) − (1 − φ(s)) = δ(1−δ)(1−√s)²[P/(2(1−√s)²) − 1] > 0.76·δ(1−δ)(1−√s)²; choose B = B_N with N large
(margin 0.37 instead of 0.76 for safety). (b) fails by C6.1(ii). ∎

Numerical confirmation (`code_C/c6_counterexample.py`, independent of the above estimates): for η = 0.01, k = 20 one gets
P/(2(1−√s)²) = 2.82 and sup μ(B)/(1 − φ(s)) = 1.0041, 1.0032, 1.0023, 1.0014, 1.0005 for δ = 0.1, 0.3, 0.5, 0.7, 0.9; for
η = 0.05, k = 10 (s = 0.95) the ratio is 1.0031 at δ = 0.1. Per-ray maxima agree with an LP to 5·10⁻¹⁵. [numerical]

*Mechanism.* The BB comparison of K2 is blind to the slopes of the individual rays; only their integral
∫(r_0 − r_1) = (2/s)∫((1−h) − s)² enters. A high-frequency ripple in h (amplitude O(η), frequency k) does not change s or this
integral to leading order, but it makes the ray slopes r_1 − r_0 = O(η²k) alternate in sign from ray to ray. On the decreasing
rays the combs gain ½δ(1−δ)(r_0 − r_1) over the far end. This gain is O(η²k), while the sharp target leaves only
δ(1−δ)(1−√s)² = O(η²) of room above δ(1−s).

**Scope of C7.** C7 concerns the condition at the boundary points (all initial pieces of the boundary rays). The extremal sets
B_N are combs on the decreasing rays; whether a variant of B_N also satisfies (I2) at the interior points of C (along the
interior Knothe segments, which here are nearly parallel translates of the boundary rays) is not settled (see §8). So C7 proves
the assertion in Problem prob:K2 that the conditions at interior points must be used (there it was justified only by (H_T) and
dimension one); it does not decide Problem prob:K2 itself.

## 7. What the proof of K2 gives without (b) [proved]

(O1) Steps 2–4 of the proof of K2 use only (a) and the Knothe structure: under (a) alone, μ(R_δ) ≤ 1 − φ(s) for the far-end
set R_δ = Φ(I×(1−δ,1)). Only Step 1 (the per-ray bathtub) uses (b). So "K2 without (b)" is exactly the statement that the
per-ray excesses e_{x_1} := Q_{x_1} − ∫_{1−δ}^1 ρ_{x_1} ≥ 0 (Q as in §6) are paid for by the slack of the BB comparison:
∫e ≤ 1 − φ(s) − μ(R_δ). This is the form in which the gap appears (with (I2) at boundary points only). C7 shows that it can fail.
(O2) For θ ∈ [0,1), Step 2 with 1−δ replaced by θ gives T^{⟨θ⟩}(C) ⊂ K∖Φ(I×(θ,1)), so with Step 3:
G(θ) := s + μ(Φ(I×(0,θ])) ≥ μ(T^{⟨θ⟩}(C)) ≥ M_κ(s,1;1−θ), the two-dimensional counterpart of the one-ray inequality
F(θ) ≥ M_κ(F(0),F(1);1−θ) used in C2. Integrating the fibrewise form of Step 3 gives, for a.e. x_1,
((1−θ) + θT_1′(x_1))·M_up(x_1,θ) ≥ (m_C(x_1)/s)·M_κ(s,1;1−θ), where m_C(x_1) = ∫_{h}^{t} p(x_1,·) and M_up(x_1,θ) is the μ-mass of
the vertical half-segment above Φ(x_1,θ) on the vertical through it. This is local in the fibre index x_1 but lives on verticals,
whereas the sparsity lives on rays. For the uniform square the two accountings are reconciled exactly by Proposition C6.
(O3) A "localized K2" is false: the far end of a subfamily J ⊂ I of rays can exceed its share,
μ(Φ(J×(1−δ,1))) > ω(1−s)μ(Φ(J×(0,1))) (numerically up to a factor 1.09 on single rays, §8). So per-ray bounds against the
per-ray budget w·ω(1−s) cannot combine K2 on the monotone rays with C2 on the others.

## 8. Numerics, missing lemma, evidence

Code in `code_C/` (all runs at nice 10, single core, < 3 minutes each; no data files written).
* `c1_square_boundary.py`: uniform square, smooth h; boundary-ray supremum / (1−φ(s)) ≤ 0.995 for all shapes and
  δ ∈ {0.1,…,0.95} tested (low-frequency h; consistent with C6, which shows these ratios are below 1 iff P ≤ 2(1−√s)²).
* `c2_share_check.py` (N1): (S) via M_max = inf_{ρ′>0}[(1−κ)ρ²/ρ′ − R] (equal to the closed form of C4). Unif⊗Exp examples of
  K2 (all rays increasing): (S) fails on 91–232 of 401 rays (worst ratio M_max/(s w/(1−s)) between 0.50 and 0.998). Uniform
  square: (S) holds on all rays for h = 0.4+0.2x, 0.45+0.1x, 0.3+0.3x, 0.6−0.3x, 0.5+0.45x, 0.3+0.4|x−½| (worst ratio 1.14–4.76)
  while (b) fails on more than half of the rays; it fails on 23/401 rays for h = 0.2+0.6x.
* `c3_budget.py` (O3): the per-ray formula Q = δw + max_b[(1−δ)R(b) − R((1−δ)b)] for unimodal ρ agrees with an LP to 10⁻¹⁵; far
  end / budget up to 1.022 (Unif⊗Exp, h = 1 + ½ sin 2πx) and 1.09 (square, h = 0.05 + 0.9x); summed per-ray C2.1 bounds below
  1 − φ(s) in all seven test configurations (for affine rays C2.1 is exact, so for the square it equals the true supremum).
* `c4_virtual_core.py` (N2): (1) Unif⊗Exp with h = c + εg, c ∈ {0.5,1,2}, four perturbations g, δ ∈ {0.3,0.7}: both
  (∫Ψ − (1−φ(s)))/((1−φ(s))ε²) and (∫Q − (1−φ(s)))/((1−φ(s))ε²) converge to negative constants (−0.001 to −0.33) as ε → 0, where
  Ψ(w,M) = (M+w)χ(w/(M+w)) is the per-ray C2.1 bound with the largest admissible core M = (1−κ)ρ(0)²/ρ′(0)_+ (Lemma C4). The first
  variation vanishes: δM = −εe^{−c}(g + d′/c), ∫δM = 0 when ∫g = 0 (hand computation). (2) Random search, 150 configurations
  e^{−x_2−V(x_1)} with convex V and random h, and uniform square with random low-frequency h: max ∫Q/(1−φ(s)) = 0.99999 (attained
  in a monotone, K2-covered, near-product case) and 0.998; max ∫Ψ/(1−φ(s)) = 1.0036 (the configuration of N2, with 41% non-monotone
  rays, ∫Q/(1−φ(s)) = 0.840).
* `c5_square_criterion.py`: identity of C6 checked to 8 digits; adversarial search with ≤ 8 cosine modes (sigmoid parametrization)
  gives P/(2(1−√s)²) ≤ 0.47 for s ≤ 0.2, 0.53 at s = 0.4, 0.75 at s = 0.6, 0.87 at s = 0.8. (An unconstrained run drifted to
  s = 1 in floating point, a degenerate artifact.) Low modes do not reach the counterexample regime; high frequencies do (C7).
* `c6_counterexample.py`: the numbers quoted after Theorem C7.

**The gap.** By C7, a proof of K2 without (b) must use (I_T) at interior points x of C, i.e. the initial pieces of the Knothe
segments [x,T(x)] that cross ∂C at a point z(x) and then run through U with the "credit" |x − z(x)| already spent in C. By C2
and C6.1, nothing more is needed when the per-ray share condition holds, or (uniform square) when s ≤ 1/9 or
∫(r_1−r_0)_+ ≤ 2(1−√s)².

**Smallest precise missing lemma (interior-ray lemma for the uniform square).** In Setting S of §6, let B ⊂ U be Borel with
mes(B ∩ [x,y]) ≤ δ|x−y| for every x ∈ C and every y ∈ [x,T(x)] (T(x) = (T_1(x_1),(x_2 − h(x_1))/(1 − h(x_1)))). Then
μ(B) ≤ δ(1−s) + δ(1−δ)(1−√s)².
This is the first case not covered by C2/C6; every quantity in it is explicit (affine ray densities, explicit fans of interior
segments, exact coverage T_δ(C) = K∖R_δ). The decisive instance is the configuration of C7. A proof would have to show that
on the decreasing rays the interior-ray conditions cut the comb gain ½δ(1−δ)∫(r_0 − r_1)_+ down to at most the BB slack. A
disproof would answer Problem prob:K2 negatively for Knothe rays in the plane. That would not contradict Theorem BN, whose
A_δ uses all segments through a point.

**Evidence, and which way it points.** In the configuration of C7 the interior segments that reach U start at heights
x_2 ∈ (h, ≈2h), and to first order they are translates of the boundary ray of the same abscissa (direction (D, −h(1−x_2)/(1−h))).
For a start point at offset ε = x_2 − h, the credit is δ·ε/r_0 in ray units. Along such a segment the ray coordinate λ′ of the
boundary rays it crosses satisfies λ′ ≈ t − ε/J(λ′) (J = |det DΦ|), so the right-aligned comb with N teeth is seen with a
cumulative prefix error O(ελ′/N), which the credit O(ε) absorbs for N large. This heuristic suggests that the comb gain survives
inside each region of decreasing rays. Near the transitions between increasing and decreasing rays (width ≈ D = O(η) in x_1),
interior segments drift from comb rays onto far-end rays and can violate (I_T) unless the sections are interpolated through the
block-plus-comb family (zero on (0,(1−δ)b), full on ((1−δ)b,b), comb on (b,1)). Whether such an interpolation keeps a positive
total gain is the open point. If it does, (I_T) along Knothe rays does not suffice without (b); if not, the interior-ray lemma
is the missing two-dimensional transfer. [heuristic]

**Numerical test of the interior-ray conditions** (`code_C/c7_interior.py`, configuration of C7 with η = 0.01, k = 20).
B = far end on the increasing rays and right-aligned comb with N teeth on the decreasing rays (exactly the sets B_N of C6).
For each sampled x ∈ C with T(x) ∈ U (x_2 = h + o(1−h)h(T_1), offsets o from 10⁻⁵ to 0.9), the segment [x,T(x)] is sampled at
2·10⁴ points, mapped back to ray coordinates, and max_t[∫_0^t 1_B − δt] is computed. Results: **no violation of (I_T)** in
7200 random interior segments (δ ∈ {0.2, 0.5, 0.8}, N ∈ {20, 40, 80}), nor in 8658 segments starting within ±3·10⁻³ of the 40
transitions between increasing and decreasing rays. Sanity check: with left-aligned combs (not prefix-sparse) the same test flags
220 of 600 segments. Segments with T(x) ∈ C stay in C here: the graph of h deviates from its chord over horizontal
distances |D| ≤ 0.002 by about 2·10⁻⁶, far less than the height of x above the graph. [numerical]
The only mechanism for a violation found by hand is a segment with offset o < δ(1−δ) drifting from a comb ray onto a far-end
ray. This needs a start point within ≈ o·|D| of a transition, a set the sampling does not resolve. It can be removed by
replacing the comb by the empty set on the decreasing rays within distance max|D| of the transitions. The cost of this is at
most ½δ(1−δ)∫_{strips}(r_0−r_1)_+, and r_0 − r_1 vanishes at the transitions, so the cost is O((k·max|D|)²) = O(10⁻³) of the gain. [heuristic]

**Revised assessment of the gap.** The evidence points toward a **negative answer to Problem prob:K2 for Knothe rays**: in the
configuration of C7, (I_T) at all points of C along their Knothe segments probably still allows μ(K∖B) < φ(μ(C)). The smallest
precise missing statement is then the following.
*Lemma (interior combs, to be proved).* In the configuration of Theorem C7, for every δ ∈ (0,1) and all large N, the set B′_N
obtained from B_N by deleting the combs on the rays within distance max|D| of the sign changes of r_1 − r_0 satisfies (I_T)
at every x ∈ C, and μ(B′_N) > 1 − φ_{1/2,δ}(s).
Together with C6 this lemma would show that (b) cannot be dropped from Proposition K2 even under (I_T) along all Knothe rays,
so that the transport proof needs other plans than Knothe's or more segments than the Knothe segments. Evidence: the numerical
test above, and the first-order computation λ′ ≈ t − ε/J(λ′) giving prefix error O(ελ′/N) against credit δε/r_0. If instead
the lemma fails, the interior-ray lemma above (the positive statement) is the missing two-dimensional transfer.
