# Blind reconstruction B (second pass) — dilation-transport (N105)

Curated by Paata Ivanisvili. Blind reconstructor, 2026-12-09. **Level reached: 1** (statements R1–R5 of
`blind_statements_B.md` only; no key lemmas were supplied, none were needed).

Read: `targets/ROLES.md`, `blind_statements_B.md`, `NOTE.md`, `AUDIT.md` (it contains only the first-pass sections),
`constructor_A.md` §§0–8 (first-pass, verified; only **L2** and **P3** are cited below). Literature: Klartag, *Needle
decompositions in Riemannian geometry*, Mem. AMS 249 (2017) no. 1180, arXiv:1408.6322v1 (the only arXiv version; TeX source
read in /tmp; theorem numbers below are those of v1, where Definition 1.1 and Theorem 1.2 share a counter, so the
"Localization theorem" is Thm 1.2, matching the Mem. AMS citation). Not read: `constructor_B.md`, `audit_hostile_B.md`,
`code_B/`, the first-pass `audit_hostile.md` and `blind_reconstruction.md`. Code: `code_blind_B/` (1 thread, nice 10).

## Verdicts

| Item | Verdict | Extra hypotheses / remarks |
|---|---|---|
| R1 | **[proved]** | None. (Convention: T(x) := inf K if F_C(x) = 0 and sup K if F_C(x) = 1.) Only (I2) at the endpoints of the gaps, and only on the parts of their rays inside the gap, is used. |
| R2 | **[proved]** | Core C = Ã (closed core, §2), applied to A ∪ Ã (needed because Ã ⊄ A in general; μ(A ∪ Ã) = μ(A)). cl_K(A_δ) works too. |
| R3 | **[proved]** | None (κ < 1 as stated). Sharp: equality occurs with one component and with two (§3.2). With two, C = (α,a₁] ∪ {c} ∪ [b₂,β) and T(a₁) = T(c) = T(b₂) = c. |
| R4 | **[proved]** | None beyond (a), (b). Fixed-time Jacobian estimate checked: the correct form is det DT_t ≥ ((1−t) + t(det DT)^{1/2})²; the "1-concave" form det DT_t ≥ (1−t) + t det DT is false. |
| R5 | **[proved]** (Klartag Thm 1.2/1.4/1.5 + R1 on each needle) | n ≥ 2, N = 1/κ, C^∞ positive density on open convex K, ∫\|x\|dμ < ∞, and T nondecreasing along each needle at *every* point of C ∩ needle (§5.2). **Yields sharp BN in ℝⁿ for all κ-concave μ (−∞ < κ ≤ 1) and Borel A**: the approximations (affine hull, truncation, smoothing of p^γ rather than of μ, compact inner approximation of A_δ) all go through (§5.4). |

## 0. Conventions and cited facts

K = (α,β) (n = 1), F(x) = μ((α,x)), extended by F(α) = 0, F(β) = 1; F: K → (0,1) is an increasing homeomorphism
because p > 0. M_κ(a,b;θ) = (θa^κ + (1−θ)b^κ)^{1/κ} (geometric mean for κ = 0), φ(u) = M_κ(u,1;δ), χ(w) = 1 − φ(1−w),
ψ(w) = χ(w)/w on (0,1]. B = K∖A.

**F1 (φ, χ, ψ).** φ is continuous, nondecreasing, concave on [0,1], φ(1) = 1 ([constructor_A §1], verified; for κ ∉ {0,1},
φ′(u) = δ(δ + (1−δ)u^{−κ})^{(1−κ)/κ} is nonincreasing). Hence χ is convex with χ(0) = 0, and ψ is nondecreasing on (0,1]
(for 0 < u < v: χ(u) ≤ (u/v)χ(v) + (1 − u/v)χ(0)). **For κ < 1, φ is strictly concave** (φ′ strictly decreasing on (0,1):
for 0<κ<1 the base δ + (1−δ)u^{−κ} strictly decreases and the exponent is > 0; for κ < 0 it strictly increases and the exponent
is < 0; φ = u^δ for κ = 0). Then χ is strictly convex, and **ψ is strictly increasing** (the convexity inequality above is strict).

**F2 (restrictions).** If I ⊂ K is an open interval, μ_I = μ(·∩I)/μ(I) is κ-concave on I with positive density:
for Borel E, G ⊂ ℝ, t(E∩I) + (1−t)(G∩I) ⊂ (tE + (1−t)G) ∩ I, and M_κ is 1-homogeneous.

**F3 (P3 of constructor_A §4, verified first pass).** Let ν be κ-concave on an open interval (α′,β′) with positive density,
x₀ ∈ (α′,β′).
- (left form) If E ⊂ (α′,x₀) is Borel and |E∩(y,x₀)| ≤ δ(x₀−y) for all y ∈ (α′,x₀), then ν(E) ≤ 1 − φ(ν((x₀,β′))).
- (mirror form) If E ⊂ (x₀,β′) is Borel and |E∩(x₀,y)| ≤ δ(y−x₀) for all y ∈ (x₀,β′), then ν(E) ≤ 1 − φ(ν((α′,x₀))).

(Its proof uses Lemma L2 and the concave monotone map ν_κ → ν; no monotonicity of the density is assumed.)

## 1. R1 — the single-plan theorem [proved]

Assume (I2) for A ⊃ C, with C relatively closed in K and s = μ(C) ∈ (0,1). Since C ⊂ A, B ⊂ K∖C.

**1.1 Gaps and their common image point.** K∖C is open, hence the disjoint union of countably many open intervals (its
components, the *gaps*) J = (a,b). An endpoint of a gap that lies in K belongs to C (otherwise a neighbourhood of it lies in the
open set K∖C and the component would be larger). Because μ has no atoms and C ∩ J = ∅,
μ(C∩(α,b)) = μ(C∩(α,a)) when a, b ∈ K, i.e. F_C(a) = F_C(b). So both endpoints of a gap are sent by the plan to **the same**
point z = z_J ∈ [α,β], F(z) = F_C(a) = F_C(b). For a left boundary gap (α,b): F_C(b) = 0, so z = α; for a right boundary gap
(a,β): z = β. The point z may lie left of the gap (z ≤ a), inside it, or right of it (z ≥ b); nothing else is known about it
when there are several gaps.

**1.2 Mass ratios along the endpoint rays.** If a ∈ K and z > a, then F(a) ≥ s·F(z). If b ∈ K and z < b, then
1 − F(b) ≥ s·(1 − F(z)).
*Proof.* F(z) = F_C(a) = μ(C∩(α,a))/s ≤ F(a)/s. Likewise 1 − F(z) = 1 − F_C(b) = μ(C∩(b,β))/s ≤ (1−F(b))/s. ∎

**1.3 Pieces.** For a gap J = (a,b) with image point z put
P⁺_J = (a, min(z,b)) if z > a (then a ∈ K, because a = α forces z = α), and P⁺_J = ∅ otherwise;
P⁻_J = (max(z,a), b) if z < b (then b ∈ K), and P⁻_J = ∅ otherwise.
Then J∖(P⁺_J ∪ P⁻_J) ⊂ {z}: if z ≥ b, the ray [a,z] of the left endpoint covers J; if z ≤ a, the ray [z,b] of the right endpoint
covers J; if a < z < b, the two rays cover (a,z] and [z,b).

**1.4 Piece bound.** μ(B∩P) ≤ ψ(1−s)·μ(P) for every piece P.
*Proof for P = P⁺_J ≠ ∅.* Let b′ = min(z,b) ∈ (a,β], I = (α,b′), ν = μ_I (F2), E = B∩(a,b′). Every y ∈ (a,b′) lies in K on the
closed segment between a and T(a) = z, and y ≠ a, so (I2) at x = a gives |E∩(a,y)| ≤ |B∩(a,y)| ≤ δ(y−a). The mirror form of
F3 on (I,ν) with x₀ = a gives ν(E) ≤ 1 − φ(ν((α,a))) = χ(w), w := ν((a,b′)) = 1 − F(a)/F(b′) ∈ (0,1). Since F(b′) ≤ F(z), 1.2
gives F(a)/F(b′) ≥ s, i.e. w ≤ 1 − s. Therefore
μ(E) = F(b′)ν(E) ≤ F(b′)χ(w) = μ(P)·ψ(w) ≤ μ(P)·ψ(1−s), using μ(P) = F(b′)w and F1.
*Proof for P = P⁻_J ≠ ∅.* Let a′ = max(z,a) ∈ [α,b), I = (a′,β), ν = μ_I, E = B∩(a′,b). Every y ∈ (a′,b) lies in K on the segment
between b and z, so (I2) at b gives |E∩(y,b)| ≤ δ(b−y). The left form of F3 with x₀ = b gives
ν(E) ≤ 1 − φ(ν((b,β))) = χ(w′), w′ = ν((a′,b)) = 1 − (1−F(b))/(1−F(a′)) ≤ 1 − (1−F(b))/(1−F(z)) ≤ 1 − s by 1.2 (F(a′) ≥ F(z)).
As before μ(E) ≤ μ(P)ψ(w′) ≤ μ(P)ψ(1−s). ∎

**1.5 Conclusion.** By countable additivity (B ⊂ ⊔_J J, and the points z_J are null),
μ(B) = Σ_J [μ(B∩P⁺_J) + μ(B∩P⁻_J)] ≤ ψ(1−s) Σ_J μ(J) = ψ(1−s)(1−s) = χ(1−s) = 1 − φ(s),
i.e. μ(A) ≥ φ(s). ∎

**Remarks on the points flagged in the task.**
- *Countably many / accumulating gaps.* The per-piece bound is linear in μ(P) with the single constant ψ(1−s), so the sum over
  a countable family needs only countable additivity — no ordering of the gaps, no superadditivity of χ over the gaps, no
  limiting argument. Gaps accumulating at a point of C are covered (numerics with 12–25 accumulating gaps: §6).
- *Points of C that are limits of gaps.* They carry no B-mass (C ⊂ A) and the proof uses no constraint at them. T is defined at
  every point of C by the formula, so the rays of the gap endpoints exist even if these endpoints are themselves limits of
  other gaps.
- *Side of each gap.* Both endpoints go to the same z_J (1.1); the three cases are treated in 1.3. The only information used
  is: from a gap's left endpoint, the prefix condition on (a, min(z,b)); from its right endpoint, the suffix condition on
  (max(z,a), b). This is a sub-case of (I2) along the plan's own rays. It is strictly more than the full-segment information
  (H_T), which by the verified first-pass result P7 does not suffice.
- The proof also gives the gap-wise bound μ(B∩J) ≤ ψ(1−s)μ(J) for every gap J. When there is a single gap this is the
  P3/P4 bound with split point z, the transport centre.

## 2. R2 — consequence for A_δ [proved]

**Core used.** Ã = {x ∈ K : |A∩Δ| ≥ (1−δ)|Δ| for every nondegenerate compact interval Δ ⊂ K with x ∈ Δ}. Facts
(constructor_A §2.1, verified): Ã is closed in K; A_δ ⊂ Ã, and in fact A_δ = A ∩ Ã (an interval Δ ∋ x in K is an increasing union
of compact intervals containing x, and degenerate Δ give no condition); |Ã∖A| = 0 (Lebesgue density). Hence A_δ is Borel and
μ(Ã) = μ(A_δ). (cl_K(A_δ) ⊂ Ã would serve equally well.)

**Proof.** If μ(Ã) = 1 then μ(A) = 1. Otherwise put C = Ã, s = μ(C) = μ(A_δ) ∈ (0,1), A′ = A ∪ Ã (so μ(A′) = μ(A)),
B′ = K∖A′ ⊂ B. For x ∈ C and y ∈ K∖{x}, Δ = [min(x,y), max(x,y)] ⊂ K is a nondegenerate compact interval containing x, so
|B′∩(min,max)| ≤ |B∩Δ| ≤ δ|x−y|: (I2) holds (for every y, in particular on the rays of T). R1 gives
μ(A) = μ(A′) ≥ φ(μ(Ã)) = φ(μ(A_δ)). ∎

The information actually used is §1.5's: for each gap (a,b) of Ã with image point z, the condition at a on (a, min(z,b)) and
at b on (max(z,a), b), i.e. initial pieces of the rays of the single monotone plan μ_Ã → μ.

## 3. R3 — equality structure [proved, sharp]

**3.1 Proof.** Let κ < 1 and μ(A) = φ(s) in R1. Then μ(B) = Σ_P μ(B∩P) = Σ_P ψ(1−s)μ(P), with every term satisfying
μ(B∩P) ≤ μ(P)ψ(w_P) ≤ μ(P)ψ(1−s) (§1.4, w_P ∈ (0,1−s] the relative mass computed there). Hence equality holds termwise. Each
nonempty piece is an open interval, so μ(P) > 0, and ψ is strictly increasing (F1, κ < 1); so w_P = 1 − s for every nonempty
piece.
- P = P⁺_J ≠ ∅: w_P = 1−s means F(a) = sF(b′). The chain F(a) ≥ μ(C∩(α,a)) = sF(z) ≥ sF(b′) is then an equality, so
  μ((α,a)∖C) = 0 and z ≤ b. The set (α,a)∖C is open and μ-null, hence empty: **no gap lies left of J**.
- P = P⁻_J ≠ ∅: likewise (b,β) ⊂ C and z ≥ a: **no gap lies right of J**.

Every gap has at least one nonempty piece, so every gap is the leftmost or the rightmost gap. Hence **K∖C has at most two
components**. ∎

If there are two gaps J₁ < J₂, then J₁ has no P⁻ (else J₂ could not exist), so z₁ ≥ b₁; together with z₁ ≤ b₁ from its P⁺ this
gives z₁ = b₁, and likewise z₂ = a₂. Neither is a boundary gap: a left boundary gap has only a P⁻, which would make it the
only gap. So C = (α,a₁] ∪ [b₁,a₂] ∪ [b₂,β) with F(a₁) = sF(b₁) and 1−F(b₂) = s(1−F(a₂)). Inserting these into
μ(C) = F(a₁) + F(a₂) − F(b₁) + 1 − F(b₂) = s gives (1−s)(F(a₂)−F(b₁)) = 0. Hence a₂ = b₁ =: c and
C = (α,a₁] ∪ {c} ∪ [b₂,β), with c the common image of a₁, c, b₂.

**3.2 Both cases occur (so "two" cannot be improved).** Two-sided model: K = (−c_κ, c_κ), p(x) = p_κ(|x|)/2, where
S(ξ) = (1−κξ)^{1/κ} (e^{−ξ} for κ = 0) is the tail of ν_κ. Fix L ∈ (0,c_κ), s = S(L), B = (−δL,0) ∪ (0,δL), and either
C₁ = (−c_κ,−L] ∪ [L,c_κ) (one component) or C₂ = C₁ ∪ {0} (two components). By symmetry T(±L) = T(0) = 0, and for x ≤ −L,
T(x) ∈ [x,0]. For y ∈ (x,T(x)], (I2) asks (y+δL)₊ ≤ δ(y−x), which holds because (1−δ)y ≤ 0 ≤ δ(|x|−L); x ≥ L is symmetric and
the ray of 0 is degenerate. By the model identity φ(S(L)) = S(δL) [BN (6.1)], μ(B) = 1 − S(δL) = 1 − φ(s), i.e. equality.
Checked numerically for κ ∈ {−1/2, 0, 1/2} with the exact CDF (§6). Adding one more isolated point −c ∈ (−L,0) to C (three
components) violates (I2) at −c for this B, and the LP optimum drops to 0.936 (κ = 0) and 0.972 (κ = 1/2) of 1 − φ(s).

## 4. R4 — n = 2, Knothe plan [proved]

Notation of R4; κ ≤ 1/2; γ := κ/(1−2κ) ∈ (−1/2, ∞] (γ = ∞ for κ = 1/2, i.e. p constant). Recall M(a,b;θ) puts weight θ on a.
Borell: p((1−θ)x + θy) ≥ M_γ(p(x),p(y);1−θ) for x, y ∈ K (p is continuous, so the γ-concave version of the density is p).

**4.0 The Knothe map.** Marginal densities m(x₁) = ∫_{b}^{t} p dx₂ (of μ; its law is κ-concave on I by Borell, so it has a
continuous positive density) and m_C(x₁) = ∫_{h}^{t} p dx₂ (of μ(·∩C)); T₁ = M^{−1}∘M_C with M, M_C the CDFs of m and m_C/s.
M is C¹ with M′ = m > 0, so T₁ is locally absolutely continuous, strictly increasing, T₁′ = m_C(x₁)/(s m(T₁x₁)) > 0 a.e.
For fixed x₁, T₂(x₁,·) = G_{T₁x₁}^{−1}∘G_{C,x₁} (conditional CDFs) is C¹ and strictly increasing on (h(x₁),t(x₁)), with
∂₂T₂ = [p(x)/m_C(x₁)]/[p(Tx)/m(T₁x₁)] > 0 and T₂(x₁,h(x₁)) = b(T₁x₁). Multiplying, for a.e. x ∈ C:
**p(T(x))·T₁′(x₁)·∂₂T₂(x) = p(x)/s** (Monge–Ampère for triangular maps; ∂₁T₂ never enters).

**4.1 Bathtub along the boundary rays (uses (a), (b)).** By (a), μ(B) = ∫_I ∫_0^1 1_B(Φ(x₁,λ)) ρ_{x₁}(λ) dλ dx₁. For a.e. x₁ the
segment from x = (x₁,h(x₁)) to T(x) is λ ↦ Φ(x₁,λ), traversed at constant speed |T(x)−x|, so
E_{x₁} := {λ : Φ(x₁,λ) ∈ B} has |E_{x₁}| = |B∩[x,T(x)]|₁/|x−T(x)| ≤ δ. Since ρ_{x₁} is nondecreasing (b),
∫_{E} ρ ≤ ∫_{1−δ}^{1} ρ. Hence **μ(B) ≤ μ(Φ(I×(1−δ,1)))**.

**4.2 Inclusion (uses (a)).** Let T_t = (1−t)id + tT. For x ∈ C, T_t(x) = ((1−t)x₁ + tT₁(x₁), (1−t)x₂ + tT₂(x₁,x₂)) has the same
abscissa as Φ(x₁,t) = T_t(x₁,h(x₁)) and, by monotonicity of T₂(x₁,·), a larger or equal ordinate. If T_t(x) ∈ K∖C lies in
the image of Φ, then λ(T_t(x)) ≤ t, because λ∘Φ^{−1} decreases in x₂ on verticals. So, with N the null set
(K∖C)∖Φ(I×(0,1)): T_{1−δ}(C) ⊂ C ∪ Φ(I×(0,1−δ]) ∪ N.

**4.3 Fixed-time Jacobian estimate (Lemma).** For every t ∈ [0,1): μ(T_t(C)) ≥ M_κ(s,1;1−t) = ((1−t)s^κ + t)^{1/κ}.
*Proof.* T_t is injective (triangular with strictly increasing components). Let τ = (1−t)id + tT₁ and σ_{x₁} = (1−t)id + tT₂(x₁,·).
τ is locally AC with τ′ ≥ 1−t > 0, so its inverse is Lipschitz; σ_{x₁} is C¹ with σ′ ≥ 1−t. The section of T_t(C) at abscissa
τ(x₁) is σ_{x₁}([h(x₁),t(x₁))). Two one-dimensional changes of variables give
μ(T_t(C)) = ∫_I τ′(x₁) ∫_{h(x₁)}^{t(x₁)} p(T_t x) σ′_{x₁}(x₂) dx₂ dx₁, with Jacobian J_t = ((1−t)+tT₁′)((1−t)+t∂₂T₂)
(the determinant of the triangular matrix DT_t; the off-diagonal entry t∂₁T₂ is never needed). Pointwise, for a.e. x ∈ C, with
D = T₁′∂₂T₂:
- (determinant) J_t ≥ ((1−t) + t√D)² = M_{1/2}(1,D;1−t), by Cauchy–Schwarz. Equality holds iff T₁′ = ∂₂T₂. The "1-concave"
  version J_t ≥ (1−t) + tD is **false**: J_t − (1−t) − tD = −t(1−t)(1−T₁′)(1−∂₂T₂), which is negative whenever both diagonal
  entries are below 1 or both above 1;
- (density) p(T_t x) ≥ M_γ(p(x), p(Tx); 1−t) (Borell; T(x) ∈ K for x₂ > h(x₁));
- (Hölder for means) M_γ(a,b;θ)·M_{1/2}(c,d;θ) ≥ M_κ(ac,bd;θ), κ = γ/(1+2γ). Proof: for γ > 0 this is Hölder with
  exponents γ/κ and (1/2)/κ. For −1/2 < γ < 0 write a_i^γ = (a_ic_i)^{κα}·(c_i^{1/2})^{β} with α = γ/κ = 2γ+1 ∈ (0,1) and
  β = −2γ ∈ (0,1), α+β = 1; Hölder gives Σθ_i a_i^γ ≤ (Σθ_i(a_ic_i)^κ)^α(Σθ_i c_i^{1/2})^β, and raising to 1/γ < 0 reverses
  the inequality into the claim. For γ = 0 use M_{1/2} ≥ M_0. For γ = ∞, a = b gives a·M_{1/2}(c,d) = M_{1/2}(ac,ad).

Combining with 4.0: p(T_t x)J_t ≥ M_κ(p(x), p(Tx)D; 1−t) = M_κ(p(x), p(x)/s; 1−t) = p(x)M_κ(1,1/s;1−t). Integrating over C:
μ(T_t(C)) ≥ s·M_κ(1,1/s;1−t) = M_κ(s,1;1−t). ∎ At t = 1−δ this is (δs^κ + 1−δ)^{1/κ} = φ(s), with no loss.

**4.4 Conclusion.** By 4.2 and 4.3, μ(C) + μ(Φ(I×(0,1−δ])) ≥ φ(s). By (a), μ(Φ(I×(0,1−δ])) + μ(Φ(I×(1−δ,1))) = 1 − s, so
μ(Φ(I×(1−δ,1))) ≤ 1 − φ(s), and 4.1 gives **μ(B) ≤ 1 − φ(s)**. ∎

Remarks. (i) (b) is a genuine hypothesis. Without it, full-segment information of type (H_T) is insufficient (first-pass P7),
and one would need the initial-subsegment information of R1 together with L2. (ii) The hypotheses are not vacuous. For the unit
square, p = e^{−2.5x₂} (κ = 0) and h(x₁) = 0.5 + 0.15(x₁−0.5), numerics confirm (a), (b) and the conclusion (§6).

## 5. R5 — ℝⁿ via the L¹-optimal plan [proved; BN in ℝⁿ follows]

**5.1 Klartag's hypotheses, precisely** (arXiv:1408.6322v1, Thm 1.2 "Localization theorem"; Thm 1.4; Thm 1.5 "with a guiding
function"; Cor 4.7 "uniqueness of maximizer"). Klartag's curvature parameter is written k here to avoid a clash with BN's κ.
- n ≥ 2; k ∈ ℝ; N ∈ (−∞,1) ∪ [n,+∞].
- (M,d,μ) is an n-dimensional, connected, **geodesically convex** Riemannian manifold without boundary (completeness is not
  required), and μ = e^{−ρ}dvol with ρ ∈ C^∞(M), i.e. a **smooth positive density**.
- CD(k,N): Ric_{μ,N} = Ric_M + Hess ρ − (dρ)²/(N−n) ≥ k (N ∉ {n,∞}); Ric_M + Hess ρ ≥ k (N = ∞); for N = n, ρ must be
  constant.
- f ∈ L¹(μ), ∫f dμ = 0, and ∫|f(x)| d(x₀,x) dμ(x) < ∞ for some x₀.
- Conclusions: a partition Ω, a measure ν on Ω and measures μ_I such that (i) μ(E) = ∫μ_I(E)dν for Lebesgue-measurable E;
  (ii) ν-a.e. I is the image of a minimizing geodesic, and μ_I is supported on I and is either a point mass or a CD(k,N)-needle
  (γ_#(e^{−Ψ}dt), A ⊂ ℝ open connected, Ψ smooth, Ψ″ ≥ k + Ψ′²/(N−1)); (iii) ∫f dμ_I = 0. By Thm 1.4(iii) and 1.5(B),(C), for
  **any** maximizer u of ∫vf dμ over 1-Lipschitz v, the non-degenerate needles can be taken to be the relative interiors I of
  the transport rays of u, with I = γ(A) and u(γ(t)) = t; f = 0 μ-a.e. outside Strain[u]; π^{−1}(S) is measurable for
  ν-measurable S; the ray endpoints (Ends[u]) form a null set. Cor 4.7: if μ{f = 0} = 0, u is unique up to an additive
  constant.

**Application.** M = K (open convex ⊂ ℝⁿ, Euclidean), k = 0, **N = 1/κ** (κ ∈ (0,1/n] → N ∈ [n,∞); κ = 0 → N = ∞; κ < 0 →
N ∈ (−∞,0)). For smooth p > 0, CD(0,N) ⟺ p^{1/(N−n)} concave (N > n), log p concave, p constant (N = n), p^{1/(N−n)} convex
(N < 0). This follows from ∇²(p^γ) = −γp^γ·Ric_{μ,N} with γ = 1/(N−n) = κ/(1−nκ), and it is exactly Borell's condition for
κ-concavity. A CD(0,N)-needle has Ψ″ ≥ Ψ′²/(N−1), i.e. e^{−Ψ/(N−1)} concave (N > 1), convex (N < 0) or log-concave (N = ∞).
With 1/(N−1) = κ/(1−κ) this is a **one-dimensional κ-concave measure with the same κ**, with positive density on the whole open
needle. Take f = 1_C/s − 1. It is bounded, so the moment condition ⟺ ∫|x|dμ < ∞. Since |f| ≥ min(1, 1/s−1) > 0 everywhere,
point-mass needles are ν-null and μ(K∖Strain[u]) = 0.

**5.2 Statement proved.** Let n ≥ 2, κ ≤ 1/n, μ = p dx a κ-concave probability with p ∈ C^∞(K), p > 0 on an open convex K, and
∫|x|dμ < ∞. Let C ⊂ K be relatively closed, s = μ(C) ∈ (0,1), and u the (unique up to constants) maximizer for f = 1_C/s − 1.
Let T: C → K̄ be Borel with T_#μ_C = μ such that, for ν-a.e. needle I, T maps C ∩ I into Ī and is **nondecreasing on C ∩ I at
every point** (w.r.t. the order of I). Every L¹-optimal map from μ_C to μ moves μ_C-a.e. point along a transport ray of u, by
equality in u(x) − u(T x) ≤ |x − Tx| after integrating against μ_C: ∫u dμ_C − ∫u dμ = ∫uf dμ = W₁(μ_C,μ) = ∫|x−Tx|dμ_C. So
this is the meaning of "monotone along each transport ray". Assume the analogue of (I2): for every x ∈ C and every y ∈ K on
[x,T(x)], y ≠ x, |B∩(x,y)|₁ ≤ δ|x−y|. **Then μ(A) ≥ φ(s).**

*Proof.* (1) Normalize: μ̂_I = μ_I/μ_I(K) (0 < μ_I(K) < ∞ for ν-a.e. I). Then μ̂_I(C) = s by (iii), and μ̂_I is κ-concave
on the open interval I (5.1).
(2) *T acts needle-wise.* For ν-measurable S, T maps π^{−1}(S) ∩ C into π^{−1}(S) ∪ Ends[u] ∪ ∂K. Conversely, if
T(x) ∈ π^{−1}(S) for x ∈ C ∩ Strain[u], then x lies in a needle of S, since a strain point lies in the relative interior of
exactly one ray. μ(Ends[u] ∪ ∂K) = 0, hence μ_C(T^{−1}(Ends[u] ∪ ∂K)) = 0, and μ_C(C∖Strain[u]) = 0. So
μ(G ∩ π^{−1}(S)) = μ_C(T^{−1}(G) ∩ π^{−1}(S)) for Borel G, which by the disintegration reads
∫_S μ_I(G)dν = ∫_S μ_I(T^{−1}(G)∩C)/s dν for all S. Running G through a countable generating π-system gives
T_#(μ̂_I(·∩C)/s) = μ̂_I for ν-a.e. I.
(3) *T coincides with the 1D Bourgain–Bobkov plan at every point of C ∩ I.* Let ν₁ = μ̂_I(·∩C)/s, ν₂ = μ̂_I, and F₁, F₂ their
distribution functions along I (both atomless; F₂ is a homeomorphism). For x ∈ C∩I, monotonicity gives
{y ∈ C∩I : y < x} ⊂ {T ≤ T(x)}, so F₁(x) ≤ ν₂((·,T(x)]) = F₂(T(x)); and {y > x} ⊂ {T ≥ T(x)}, so F₂(T(x)) ≤ F₁(x). Hence
T(x) = F₂^{−1}(F₁(x)) for **every** x ∈ C∩I, including the gap endpoints (null sets), which are the only points R1 uses.
(4) R1 on the needle (K_I = I, μ̂_I, core C∩I relatively closed in I, the given T, (I2) inherited) gives μ̂_I(A) ≥ φ(s).
(5) μ(A) = ∫μ_I(A)dν ≥ φ(s)∫μ_I(K)dν = φ(s)μ(K) = φ(s). ∎

**5.3 What is assumed versus available.** R5 assumes T. For the inequality itself no global T is needed: step (4) can use each
needle's own monotone plan μ̂_I(·∩C)/s → μ̂_I. That these needle-wise plans glue into a measurable map that is L¹-optimal (moves
mass downhill on each ray) is the classical mass-balance property of transport rays (Evans–Gangbo; Caffarelli–Feldman–McCann).
I did not re-verify it here and it is not used in 5.4.

**5.4 Does this yield BN (1.5) in ℝⁿ for general κ-concave μ and Borel A? Yes.** Steps, each checked:
1. *Dimension.* μ lives on the relative interior K of its convex support in an affine subspace L of dimension d with κ ≤ 1/d
   (Borell). A_δ only involves segments in K ⊂ L, so the problem is d-dimensional. d = 0 is trivial; d = 1 is R2; assume
   d = n ≥ 2.
2. *Measurability of A_δ.* (y,z) ↦ |A∩[y,z]|₁ is Borel (Tonelli), so K∖Ã is the projection of a Borel set (analytic) and Ã,
   A_δ = A∩Ã are universally measurable. In ℝⁿ, Ã need not be closed, which is why step 4 uses compact subsets of A_δ.
   Example: K = ℝ², B = [0,1]×{0}, δ < 1/2. Every segment through (2,1/j) meets B in at most one point, so (2,1/j) ∈ Ã; but
   Δ = [0,2]×{0} gives |B∩Δ|₁ = |Δ|/2 > δ|Δ|, so the limit (2,0) ∉ Ã.
3. *Truncation and smoothing within the class.* K_R = K ∩ B(0,R) (convex; restriction preserves κ-concavity; first moment
   finite). On the inner parallel body K_{R,ε} = {x : dist(x, ℝⁿ∖K_R) > ε} (open, convex), mollify **the function**
   g = p^γ (γ = κ/(1−nκ); for κ = 0 use g = log p; κ = 1/n needs no smoothing). Mollifying preserves concavity (κ > 0, κ = 0)
   and convexity (κ < 0), so p_ε = g_ε^{1/γ} (resp. e^{g_ε}) is C^∞, positive and κ-concave on K_{R,ε}. By Jensen, g_ε ≤ g for
   concave g and g_ε ≥ g for convex g, so **p_ε ≤ p** in all cases, and p_ε → p pointwise on K_R. Dominated convergence gives
   μ_{R,ε} → μ in total variation (R → ∞, ε → 0), where μ_{R,ε} = p_ε dx on K_{R,ε}, normalized. Write μ_j = μ_{R_j,ε_j},
   K_j = K_{R_j,ε_j} for a sequence with μ_j → μ in total variation. Convolving the *measure* instead would not work: for
   κ > 0 it lowers the concavity parameter (κ₁κ₂/(κ₁+κ₂)).
4. *Core.* Given j, take compact C_j ⊂ A_δ ∩ K_j with μ_j(C_j) ≥ μ_j(A_δ) − 1/j (inner regularity). Segments of K_j ⊂ K are
   segments of K, so every x ∈ C_j satisfies the δ-property for every segment of K_j through x. Hence the (I2)-analogue holds
   on every needle's rays, for any plan. C_j ⊂ A.
5. *Apply 5.2 / 5.3 (needle-wise R1) to μ_j:* μ_j(A) ≥ φ(μ_j(C_j)) when μ_j(C_j) ∈ (0,1); the value 1 is trivial and positivity
   holds for large j since μ_j(A_δ) → μ(A_δ) > 0.
6. *Limit.* TV convergence gives μ_j(A) → μ(A) and μ_j(A_δ) → μ(A_δ). φ is continuous and nondecreasing, so
   μ(A) ≥ φ(μ(A_δ)). ∎

So R5 plus these approximations give the sharp BN inequality in ℝⁿ for every κ ∈ (−∞,1] and every Borel A. The only
non-measure-theoretic inputs are one L¹-optimal transport problem (Klartag's needles for f = 1_C/s − 1) and, on each needle,
the 1D single-plan theorem R1. The first-pass items left open in R5′ are settled here: first-moment truncation and smoothing
by step 3, κ-concavity of the needles (with the same κ) by 5.1.

## 6. Numerics (evidence only; `code_blind_B/`)

- `r1_lp.py` → `r1_lp_out.txt`: LP relaxation of R1 (cells of B as fractions; every (I2) constraint from every core node, or
  from gap endpoints only). 560 random instances: N = 300, κ ∈ {−1,−0.4,0,0.25,0.5,0.8,1}, model/reflected/two-sided/random
  κ-concave densities, 1–5 interior gaps plus boundary gaps. **0 violations**; max LP/(1−φ(s)) = 1.0000, reached only for
  boundary-gap model cases and κ = 1 (known equality cases). The LP never exceeds the proof's intermediate bound Σ_P μ(P)ψ(w_P).
- `r1_accumulating.py` → `r1_accumulating_out.txt`: 12–25 gaps accumulating at a core point, N up to 1500; max ratio 0.997.
- `r3_equality.py` → `r3_equality_out.txt`: exact equality for one and two components (κ ∈ {−0.5, 0, 0.5}, exact model CDF;
  (I2) excess ≤ 3·10⁻¹⁶); a third component breaks (I2); LP ratios 1.0000 / 1.0000 / 0.936 (κ = 0) and 0.972 (κ = 1/2) for
  1 / 2 / 3 components.
- `r4_knothe.py` → `r4_knothe_out.txt`: fixed-time estimate μ(T_t C)/M_κ(s,1;1−t) ≥ 1.0011 (min over 54 configurations: disk,
  square, "roof"; κ ∈ {1/2,0.3,0.1,0,−0.3,−1}; 10 values of t), computed from T₁ alone. Pointwise Jacobian ratio ≥ 1.00000
  (equality in the uniform case where T₁′ = ∂₂T₂). One outlier appeared in an earlier run of the generator (ratio 0.06), where
  p^γ had been clipped at 0 and so was not κ-concave; after making g positive on the domain it disappeared. The R4 example
  satisfies (a), (b) and the bound.
- `mean_holder_check.py` → `mean_holder_check_out.txt`: the determinant and Hölder-for-means inequalities of 4.3 hold on 2·10⁵
  samples for each γ ∈ [−0.49, 5]; the false "1-concave" determinant bound fails on ≈ 50% of samples.

## 7. Comparison with the written proof

Not performed: level-1 instructions forbade reading `constructor_B.md`; the coordinator should compare. Checkpoints where a
written proof is most likely to diverge from this reconstruction:
- R1: whether it uses T(a) = T(b) and the three positions of z.
- R1: whether it sums countably many gaps by a linear per-piece bound (as here) or by superadditivity over an ordering.
- R1: whether it needs constraints at core points other than gap endpoints.
- R3: whether the two-component case (a single core point at the transport centre) is recognized as attainable.
- R4: whether the determinant estimate uses exponent 1/2 (correct) and Borell's γ = κ/(1−2κ).
- R5: whether smoothing is done on p^γ (not on μ), whether A_δ is approximated by compact subsets (Ã is not closed in ℝⁿ),
  and whether T is required to be monotone at every point of C ∩ needle (gap endpoints are null sets).
