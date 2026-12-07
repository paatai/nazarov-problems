STATUS (2026-12-07, in progress): proofs of B1, B2(a)–(d), B3 written (§§1–5); numerical sanity checks (§6) pending.

# Blind reconstruction B (level 1) — target lattice-lebesgue (N223)

Curated by Paata Ivanisvili. Reconstructor B, **level 1** (statements only).

Inputs used: `blind_statements_B.md`, `NOTE.md` §§1–5, the tools allowed there, and Hanson's arXiv:2003.01561v2 (downloaded to
/tmp only, to check the exact form of his Theorems 1.1 and 1.2). Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file,
`blind_statements_A.md`, `blind_reconstruction_A.md`, `code_A/`, `code_blindA/`. Because of the blindness rule I did **not** compare
with the written proof; that comparison is left to the coordinator.

## 0. Verdicts

| claim | verdict | what the proof uses |
|---|---|---|
| B1 | VALID, with the stated constant C₀²/(48γ) and λ₀ = max((|π|(2/s₀)^γ/κ)², e^{6γ}) | Hanson fibre inequality in direction π, MPS cardinality bound per fibre, a sum–integral comparison |
| B2(a) | VALID ((H) with γ = 1 in every direction) | cones conv({x} ∪ D) ⊂ W |
| B2(b) | VALID ((H) with γ = 1 in every direction) | open sector at a minimising boundary point (Lipschitz graph) |
| B2(c) | VALID ((H) with γ = 1 in every direction) | open sector of int P at a minimising vertex/edge point |
| B2(d) | VALID for the conclusion (L_λ ≥ (C₀²/(48 max(γ,1))) ln²λ, uniformly in translations), since (H) holds in the given direction π. The words "in every lattice direction" are **false** for class (d) (counterexample in §3.4) and must be read as "in the direction π". | hypothesis = (H), then B1 |
| B3 | VALID, with c = C₀ⁿ/(2ⁿ·6^{n−1}·n!) depending only on n, and λ₀ depending only on n, the ball radius r and π | Hanson in direction π, plus a uniform convex-body lemma (Lemma Y, proved here from MPS + Hanson by induction; Yudin's theorem is not used) |

## 1. Conventions, tools, and four elementary lemmas

‖A‖ = ∫_{𝕋ⁿ}|Σ_{k∈A} e(k·x)| dx for finite A ⊂ ℤⁿ (‖∅‖ = 0). |v| is the Euclidean norm, ‖U‖ the operator norm of a matrix,
y' = (y₂, …, y_n) for y ∈ ℝⁿ, (u)₊ = max(u, 0), ⌊·⌋ the floor. C₀ is the MPS constant; C₀ ≤ 1 (take m = 1 in MPS).

**(T1) MPS** (Hanson Thm 1.1, checked in arXiv v2): for integers a₁ < ⋯ < a_m and u_j ∈ ℂ, ∫₀¹|Σ_j u_j e(a_j t)| dt ≥ C₀ Σ_j |u_j|/j.
Zero coefficients are allowed. Since Σ_{j≤m} 1/j ≥ ln(m+1): **(T1')** ‖A‖ ≥ C₀ ln(1 + |A|) for every finite A ⊂ ℤ.

**(T2) Hanson, Thm 1.2** (checked in arXiv v2): if A ⊂ ℤ × ℤ^{n−1} is finite and m₁ < ⋯ < m_J are the first coordinates that
occur, with fibres A_m = {y' : (m, y') ∈ A}, then ‖A‖ ≥ C₀ Σ_{k=1}^J ‖A_{m_k}‖/k. (Proof, as in Hanson: for fixed x' the function
t ↦ Σ_k e(m_k t) F_{A_{m_k}}(x') is a trigonometric polynomial in t with coefficients F_{A_{m_k}}(x'); apply (T1) and integrate in x'.)

**(T3)** ‖A + v‖ = ‖A‖ for v ∈ ℤⁿ, ‖UA‖ = ‖A‖ for U ∈ GL_n(ℤ), and every primitive π ∈ ℤⁿ is the first row of some U ∈ GL_n(ℤ).

**Lemma 1.1 (levels).** Let n ≥ 2, π ∈ ℤⁿ primitive, U ∈ GL_n(ℤ) with first row π, A ⊂ ℤⁿ finite, and m* ∈ ℝ with π·k ≥ m* for all
k ∈ A. Put m₀ = ⌊m*⌋ and, for j ≥ 1, F_j = {(Uk)' : k ∈ A, π·k = m₀ + j} ⊂ ℤ^{n−1}. Then |F_j| = #{k ∈ A : π·k = m₀ + j} and
‖A‖ ≥ C₀ Σ_{j≥1} ‖F_j‖/(j+1).

*Proof.* (Uk)₁ = π·k, so F_j is the fibre of UA over the first coordinate m₀ + j, and k ↦ Uk is injective. Every occurring first
coordinate m of UA is an integer ≥ m* ≥ m₀. If F_j ≠ ∅ and m₀ + j = m_k is the k-th occurring level, then m₁, …, m_k ∈ {m₀, …, m₀+j},
so k ≤ j + 1. Apply (T2) to UA, use ‖UA‖ = ‖A‖ (T3), drop nothing but replace 1/k by the smaller 1/(j+1); empty F_j contribute 0. ∎

**Lemma 1.2 (sum vs. integral).** Let q ≥ 1 be an integer, a ≥ 0, M ≥ 1 an integer, f(u) = ((u − a)₊)^q, X = (ln(M+1) − a)₊. Then
Σ_{i=1}^M f(ln i)/i ≥ X^{q+1}/(q+1) − (π²/6) q X^{q−1}   (X⁰ := 1).

*Proof.* f is nondecreasing and, on (−∞, ln(M+1)], Lipschitz with constant qX^{q−1}. For x ∈ [i, i+1] (1 ≤ i ≤ M) we have
0 ≤ ln x − ln i ≤ 1/i, hence f(ln i) ≥ f(ln x) − qX^{q−1}/i. As f ≥ 0 and ∫_i^{i+1}dx/x ≤ 1/i,
f(ln i)/i ≥ ∫_i^{i+1} f(ln i) dx/x ≥ ∫_i^{i+1} f(ln x) dx/x − qX^{q−1}/i². Summing over i and substituting u = ln x gives
Σ ≥ ∫_0^{ln(M+1)} f(u) du − (π²/6)qX^{q−1}, and the integral equals X^{q+1}/(q+1) because a ≥ 0. ∎

**Lemma 1.3.** Let q ≥ 1, φ_q(x) = x^{q+1}/(q+1) − (π²/6)q x^{q−1}. If X ≥ V ≥ 0 and V² ≥ (π²/3)q(q+1), then φ_q(X) ≥ V^{q+1}/(2(q+1)).

*Proof.* φ_q'(x) = x^{q−2}(x² − (π²/6)q(q−1)) ≥ 0 for x ≥ V (for q = 1, φ₁'(x) = x), so φ_q(X) ≥ φ_q(V); and
(π²/6)qV^{q−1} ≤ V^{q+1}/(2(q+1)) is exactly V² ≥ (π²/3)q(q+1). ∎

**Lemma 1.4 (sector lemma, n = 2).** Let π ∈ ℝ² \ {0}, e = π/|π|, e^⊥ = e rotated by +90°, x* ∈ ℝ², ρ > 0, α ∈ (0, π/2], ψ₀ ∈ (−π, π],
and Σ = {x* + θ(cos ψ e + sin ψ e^⊥) : 0 < θ < ρ, |ψ − ψ₀| < α} (an open sector). If Σ ⊂ {y : π·(y − x*) ≥ 0}, then for every
s ∈ (0, |π|ρ sin(α/2)) the set Σ ∩ {π·y = π·x* + s} contains a closed segment of length ≥ αs/(2|π|).

*Proof.* First |ψ₀| ≤ π/2 − α. Otherwise, say ψ₀ > π/2 − α (the other case is symmetric); pick ψ with max(π/2, ψ₀ − α) < ψ < ψ₀ + α.
Then π/2 < ψ < 3π/2, so cos ψ < 0 and y = x* + (ρ/2)(cos ψ e + sin ψ e^⊥) ∈ Σ has π·(y − x*) < 0, a contradiction. Hence every ψ
with |ψ − ψ₀| < α/2 has |ψ| < π/2 − α/2, so cos ψ > sin(α/2). Put t = s/|π| < ρ sin(α/2). For such ψ the point
y_ψ = x* + t e + t tan ψ e^⊥ lies in Σ (its distance to x* is t/cos ψ < ρ) and π·(y_ψ − x*) = s. As ψ runs over (ψ₀ − α/2, ψ₀ + α/2),
t tan ψ runs over an open interval of length t(tan(ψ₀ + α/2) − tan(ψ₀ − α/2)) ≥ tα (mean value theorem, tan' ≥ 1). It contains a
closed interval of length tα/2 = αs/(2|π|). ∎

**Lemma 1.5 (cone slices).** Let d ≥ 2, E ⊂ ℝ^d, w ∈ ℝ^d \ {0}, ℓ(x) = w·x, u₋ = inf_E ℓ > −∞. Suppose B̄(z, ρ) ⊂ E (ρ > 0) and
conv({x} ∪ B̄(z, ρ)) ⊂ E for every x ∈ E (true if E is convex, or if E is star-shaped with respect to every point of B̄(z, ρ)).
Put H = ℓ(z) − u₋ (so H ≥ |w|ρ > 0). Then for every t ∈ (0, H] the slice E ∩ {ℓ = u₋ + t} contains a (d−1)-dimensional closed
Euclidean ball of radius ρt/(2H), i.e. a set {y : ℓ(y) = u₋ + t, |y − c| ≤ ρt/(2H)} with ℓ(c) = u₋ + t.

*Proof.* Pick x ∈ E with ℓ(x) ≤ u₋ + t/2. Then 0 < u₋ + t − ℓ(x) ≤ ℓ(z) − ℓ(x) ≤ H (using t ≤ H and ℓ(x) ≥ u₋), so
1 − θ := (u₋ + t − ℓ(x))/(ℓ(z) − ℓ(x)) lies in [t/(2H), 1]. The ball θx + (1−θ)B̄(z, ρ) = B̄(c, (1−θ)ρ), c = θx + (1−θ)z, lies in
conv({x} ∪ B̄(z, ρ)) ⊂ E, and ℓ(c) = ℓ(x) + (1−θ)(ℓ(z) − ℓ(x)) = u₋ + t. Its section by the hyperplane {ℓ = u₋ + t} through its centre
is a (d−1)-ball of radius (1−θ)ρ ≥ ρt/(2H). ∎ (For d = 2 the "ball" is a segment of length ≥ ρt/H.)

## 2. B1 — proof

**Theorem B1.** Let W ⊂ ℝ² be bounded and satisfy (H) for a primitive π with constants κ ∈ (0,1], γ ≥ 1, s₀ ∈ (0,1]. Put
D := |π|, L := ln λ, L₁ := ln(D(2/s₀)^γ/κ). Then for every b ∈ ℝ²:
(i) if λs₀ ≥ 2 and L ≥ L₁: ‖ℤ² ∩ (λW + b)‖ ≥ (C₀²/3)[(L − L₁)²/(2γ) − γπ²/6];
(ii) if λ ≥ λ₀ := max((D(2/s₀)^γ/κ)², e^{6γ}): ‖ℤ² ∩ (λW + b)‖ ≥ (C₀²/(48γ)) ln²λ.

*Proof.* A := ℤ² ∩ (λW + b) is finite. (H) makes W nonempty, so u₋ is finite.

*Step 1 (levels).* For y = λx + b with x ∈ W, π·y = λπ·x + π·b ≥ m* := λu₋ + π·b. Lemma 1.1 (n = 2, m₀ = ⌊m*⌋) and (T1') give
‖A‖ ≥ C₀² Σ_{j≥1} ln(1 + N_j)/(j+1),  N_j := #{k ∈ A : π·k = m₀ + j}.

*Step 2 (counting one fibre).* Let s_j := (m₀ + j − m*)/λ; since m* − m₀ ∈ [0,1), s_j ∈ ((j−1)/λ, j/λ]. A point k ∈ ℤ² with
π·k = m₀ + j lies in λW + b iff x = (k − b)/λ ∈ W, and then π·x = u₋ + s_j. So
{k ∈ A : π·k = m₀ + j} = ℤ² ∩ (λ(W ∩ {π·x = u₋ + s_j}) + b). If 2 ≤ j ≤ λs₀ then 0 < s_j ≤ s₀ and (H) gives a segment σ_j ⊂ W on
{π·x = u₋ + s_j} of length ≥ κs_j^γ; λσ_j + b is a segment of length ≥ λκs_j^γ on the line ℓ_j = {π·y = m₀ + j}. As π is primitive,
ℤ² ∩ ℓ_j = k_j + ℤτ with τ = (−π₂, π₁), |τ| = D (Bézout). In the parametrisation θ ↦ k_j + θτ the segment is an interval of
θ-length ≥ λκs_j^γ/D, which contains at least λκs_j^γ/D − 1 integers (whether or not the segment is closed). Hence, using s_j > (j−1)/λ,
ln(1 + N_j) ≥ ln(κλ^{1−γ}(j−1)^γ/D) = γ ln(j−1) − (γ−1)L − ln(D/κ).
With i = j − 1 and u₁ := ((γ−1)L + ln(D/κ))/γ ≥ 0, and since also ln(1 + N_j) ≥ 0:
ln(1 + N_{i+1}) ≥ γ (ln i − u₁)₊ for 1 ≤ i ≤ M := ⌊λs₀⌋ − 1.
No property of W ∩ ℓ_j beyond containing σ_j is used: the fibre may be an arbitrary finite set, (T1') only needs its cardinality.

*Step 3 (summation).* Dropping the levels j = 1 and j > λs₀ and using 1/(j+1) = 1/(i+2) ≥ 1/(3i):
‖A‖ ≥ (C₀²γ/3) Σ_{i=1}^M (ln i − u₁)₊/i ≥ (C₀²γ/3)[X²/2 − π²/6], X := (ln(M+1) − u₁)₊ (Lemma 1.2, q = 1, a = u₁).
If λs₀ ≥ 2 then M + 1 = ⌊λs₀⌋ ≥ λs₀/2, so ln(M+1) − u₁ ≥ L + ln(s₀/2) − ((γ−1)L + ln(D/κ))/γ = (L − L₁)/γ. For L ≥ L₁ this gives
X ≥ (L − L₁)/γ and ‖A‖ ≥ (C₀²/3)[(L − L₁)²/(2γ) − γπ²/6], which is (i).

*Step 4 (threshold).* L₁ = ln D + ln(1/κ) + γ ln(2/s₀) ≥ ln(2/s₀) > 0. If λ ≥ λ₀ then L ≥ 2L₁ ≥ L₁, λ ≥ e^{L₁} ≥ 2/s₀, and
(L − L₁)² ≥ L²/4, so by (i) ‖A‖ ≥ C₀²[L²/(24γ) − γπ²/18]. Finally L ≥ 6γ gives L²/(48γ) ≥ 3γ/4 > γπ²/18, hence ‖A‖ ≥ C₀²L²/(48γ). ∎

Remarks. (1) Nothing about W is used except boundedness and (H): no ball, no measurability, no connectedness. (2) The leading
constant of (i) is C₀²/(6γ); the stated 1/48 absorbs the factor 1/4 from (L − L₁)² ≥ L²/4 and a factor 1/2 for the −γπ²/18 term.
(3) λ₀ depends only on (κ, γ, s₀, |π|), and neither λ₀ nor the bound depends on b, as claimed.

## 3. B2 — proofs

In each case I verify (H) for an arbitrary primitive π (in fact for every π ≠ 0); the conclusion
L_λ(W) ≥ (C₀²/(48γ)) ln²λ uniformly in translations, for λ ≥ λ₀(W, π), then follows from B1 (one direction suffices).

### 3.1 (a) star-shaped with respect to a disc
Let D = B̄(z, r) ⊂ W (r > 0) with W star-shaped with respect to every p ∈ D. For x ∈ W, conv({x} ∪ D) = ∪_{p∈D}[p, x] ⊂ W (D convex).
Fix π, let u₋ = inf_W π·x, H = π·z − u₋. Then H ≥ |π|r (the point z − rπ/|π| ∈ W) and H ≤ |π| diam W (π·z − π·x ≤ |π||z − x| for
x ∈ W). Lemma 1.5 (d = 2, ℓ = π·x, E = W) shows that for 0 < s ≤ H the set W ∩ {π·x = u₋ + s} contains a segment of length
rs/H ≥ (r/(|π| diam W)) s. Hence (H) holds with **γ = 1**, κ = r/(|π| diam W) (≤ 1/2), s₀ = min(1, |π|r) (≤ H). VALID.

### 3.2 (b) Ω ⊂ W ⊂ Ω̄, Ω a bounded Lipschitz domain
Definition used (any standard one implies it; e.g. P. Grisvard, *Elliptic problems in nonsmooth domains*, 1985, Def. 1.2.1.1; the
strong local Lipschitz condition of Adams–Fournier, *Sobolev spaces*, 4.9; Stein's minimally smooth domains): Ω ⊂ ℝ² is bounded and
open, and every p ∈ ∂Ω has an open neighbourhood V and orthonormal coordinates (y₁, y₂) in which Ω ∩ V = {y ∈ V : y₂ > φ(y₁)} for a
Lipschitz φ (constant M ≥ 0). [Grisvard writes y₂ < φ; reflect.] (Grisvard Thm 1.2.2.2: for bounded open sets this is equivalent to
the uniform cone property; only the following pointwise consequence is needed.)

*Cone at a boundary point.* Write p = (p₁, φ(p₁)) and take ρ > 0 with B(p, ρ) ⊂ V. If y = p + v with v₂ > M|v₁| and 0 < |v| < ρ,
then y ∈ V and y₂ = φ(p₁) + v₂ > φ(p₁) + M|v₁| ≥ φ(p₁ + v₁), so y ∈ Ω. This is an open sector with vertex p, axis the y₂-direction,
half-angle α = arctan(1/M) ∈ (0, π/2] and radius ρ.

*(H).* Fix π. Ω̄ is compact, so π·x attains its minimum on Ω̄ at some x*; x* ∉ Ω (a nonconstant linear function has no local
minimum on an open set), so x* ∈ ∂Ω. Since Ω is dense in Ω̄ and Ω ⊂ W ⊂ Ω̄, u₋ = inf_W π·x = π·x*. The sector Σ at x* lies in
Ω ⊂ W ⊂ {π·y ≥ u₋}. Lemma 1.4 gives, for 0 < s < |π|ρ sin(α/2), a segment of length ≥ αs/(2|π|) in W ∩ {π·x = u₋ + s}. So (H)
holds with **γ = 1**, κ = min(1, α/(2|π|)), s₀ = min(1, |π|ρ sin(α/2)/2). VALID.

### 3.3 (c) polygons
P closed, bounded, nonempty, P = cl(int P), ∂P = S₁ ∪ ⋯ ∪ S_N with closed segments S_k. Fix π. The minimum u₋ of π·x on P is
attained at some x*, and x* ∉ int P, so x* ∈ ∂P. Choose ρ > 0 smaller than dist(x*, S_k) for every k with x* ∉ S_k. Each S_k ∋ x*
meets B(x*, ρ) inside at most two radii {x* + θv : 0 ≤ θ < ρ} (v a unit vector along S_k), so ∂P ∩ B(x*, ρ) ⊂ Z, where Z is {x*}
together with finitely many such radii. B(x*, ρ) \ Z is a finite union of open sectors with vertex x* and radius ρ (the punctured
disc if there are no radii). Each such sector is connected and disjoint from ∂P, hence contained in int P or in ℝ² \ P. Because
x* ∈ cl(int P), the open set int P ∩ B(x*, ρ) is nonempty; Z has empty interior, so int P meets, and therefore contains, one of
these sectors. Shrink it to an open sub-sector Σ of half-angle α ≤ π/2. Then Σ ⊂ P ⊂ {π·y ≥ u₋}, and Lemma 1.4 gives (H) with
**γ = 1**, κ = min(1, α/(2|π|)), s₀ = min(1, |π|ρ sin(α/2)/2). VALID. (No convexity or connectedness of P is used.)

### 3.4 (d) polynomial cusp at the extreme in one direction π
Reading of the hypothesis: u₋ = inf_W π·x, and W ⊇ {x : π·x = u₋ + s, ℓ(x) ∈ [g₁(s), g₂(s)], 0 < s ≤ s₀}, where ℓ is a linear
"transversal coordinate" (ℓ(τ) ≠ 0 for τ ⊥ π) and g₂ − g₁ ≥ κs^γ. On the line {π·x = u₋ + s}, ℓ is affine with slope
|ℓ(τ/|τ|)| ≤ |∇ℓ| per unit length, so {ℓ ∈ [g₁, g₂]} is a closed segment of length ≥ κs^γ/|∇ℓ|. Hence (H) holds **in the direction
π** with γ' = max(γ, 1) (for s ≤ 1, s^γ ≥ s if γ < 1), κ' = min(1, κ/|∇ℓ|), s₀' = min(1, s₀); B1 gives
L_λ(W) ≥ (C₀²/(48γ')) ln²λ uniformly in translations for λ ≥ λ₀(κ', γ', s₀', |π|). So the conclusion of B2 is VALID for (d).

**But the phrase "satisfies (H) … in every lattice direction" is false for class (d).** Counterexample:
W = {(x₁, x₂) : 0 < x₁ ≤ 1, |x₂| ≤ x₁²} ∪ ([1, 2] × {0}). In direction π = (1, 0): u₋ = 0 and W ∩ {x₁ = s} ⊇ {s} × [−s², s²] for
0 < s ≤ 1, so W is in class (d) with γ = 2. In the lattice direction (−1, 0): inf_W(−x₁) = −2 and, for 0 < s < 1,
W ∩ {−x₁ = −2 + s} = {(2 − s, 0)} is a single point, which contains no segment of positive length; (H) fails in this direction for
every κ, γ, s₀. (Only one direction is needed for the ln² bound, so the conclusion is unaffected.)

## 4. A uniform convex-body lemma (replaces Yudin's theorem)

**Lemma Y.** Put c₁ = C₀, β₁ = 0 and, for d ≥ 2, c_d = C₀c_{d−1}/(6d), β_d = β_{d−1} + ln 4 + π√(d(d−1)/3); thus
c_d = C₀^d/(6^{d−1} d!) and β₂ = ln 4 + π√(2/3) ≈ 3.95. For every d ≥ 1 and every bounded convex K ⊂ ℝ^d containing a closed ball of
radius ρ > 0:  ‖ℤ^d ∩ K‖ ≥ c_d ((ln ρ − β_d)₊)^d.

The constant depends only on d and the inradius bound ρ, not on the shape, position or orientation of K. This is the "uniformity"
needed in B3. It is proved directly, so Yudin's theorem (Mat. Zametki 25 (1979) 119–122; I could not access the text, and the
survey only says "convex, closed, bounded, containing a ball") is not used.

*Proof.* Induction on d. d = 1: K ⊇ [z − ρ, z + ρ]. If ρ ≤ 1 there is nothing to prove; if ρ > 1 the interval contains
≥ 2ρ − 1 ≥ ρ integers, so ‖ℤ ∩ K‖ ≥ C₀ ln(1 + ρ) ≥ C₀ ln ρ by (T1').

d ≥ 2: assume ln ρ > β_d (else trivial), so ρ > 4. Let B̄(z, ρ) ⊂ K, u₋ = inf_K x₁, H = z₁ − u₋ ≥ ρ > 4. Lemma 1.1 with π = e₁,
U = I, m* = u₋ gives ‖ℤ^d ∩ K‖ ≥ C₀ Σ_{j≥1} ‖F_j‖/(j+1) with F_j = ℤ^{d−1} ∩ K_{m₀+j}, K_m := {y' : (m, y') ∈ K} (bounded, convex).
For 2 ≤ j ≤ H, t_j := m₀ + j − u₋ ∈ (j−1, j] ⊂ (0, H], so by Lemma 1.5 (E = K convex, ℓ = x₁) K_{m₀+j} contains a closed
(d−1)-ball of radius ρt_j/(2H) > ρ(j−1)/(2H). By the induction hypothesis (monotone in the radius),
‖F_j‖ ≥ c_{d−1} f(ln(j−1)),  f(u) = ((u − a)₊)^{d−1},  a = ln(2H/ρ) + β_{d−1} ≥ ln 2.
With i = j − 1, M = ⌊H⌋ − 1 ≥ 3 and 1/(i+2) ≥ 1/(3i), Lemma 1.2 (q = d − 1) gives
‖ℤ^d ∩ K‖ ≥ (C₀c_{d−1}/3) φ_{d−1}(X),  X = (ln(M+1) − a)₊.
Since ln(M+1) = ln⌊H⌋ ≥ ln(H/2), X ≥ V := ln ρ − ln 4 − β_{d−1} > β_d − ln 4 − β_{d−1} = π√(d(d−1)/3). Lemma 1.3 (q = d − 1,
q(q+1) = d(d−1)) gives φ_{d−1}(X) ≥ V^d/(2d), so ‖ℤ^d ∩ K‖ ≥ (C₀c_{d−1}/(6d))V^d ≥ c_d (ln ρ − β_d)^d, as V ≥ ln ρ − β_d > 0. ∎

## 5. B3 — proof

**Theorem B3.** Let n ≥ 2, W ⊂ ℝⁿ bounded, π ∈ ℤⁿ primitive, u₋ = inf_W π·x, s₀ > 0, and suppose W₋ = W ∩ {π·x < u₋ + s₀} is
convex and contains a closed ball B̄(z, r), r > 0. Fix U ∈ GL_n(ℤ) with first row π and put r' = r/‖U^{−1}‖ (≤ r, since U^{−1} is a
nonsingular integer matrix). Let Λ₁ = (ln(4/r'))₊ + β_{n−1} + π√(n(n−1)/3) and λ₀ = max(2/r', e^{2Λ₁}). Then for all λ ≥ λ₀ and
b ∈ ℝⁿ:  ‖ℤⁿ ∩ (λW + b)‖ ≥ c lnⁿλ  with  c = c_n/2ⁿ = C₀ⁿ/(2ⁿ·6^{n−1}·n!).
(For n = 2, c = C₀²/48.) c depends only on n; λ₀ only on n, r and π (through U); neither depends on b or s₀.

*Proof.* *(i) Geometry after U.* Let W̃ = UW and W̃₋ = UW₋ = W̃ ∩ {y₁ < u₋ + s₀}, a convex set; inf_{W̃} y₁ = inf_{W̃₋} y₁ = u₋ (W̃₋
contains every point of W̃ with y₁ < u₋ + s₀). U B̄(z, r) ⊇ B̄(Uz, r') since |U^{−1}w| ≤ ‖U^{−1}‖|w|; so B̄(Uz, r') ⊂ W̃₋. Put
H' = (Uz)₁ − u₋ = π·z − u₋. Then H' ≥ r' (the ball lies in {y₁ ≥ u₋}) and H' < s₀ (the ball lies in {y₁ < u₋ + s₀}). Lemma 1.5
(E = W̃₋, ℓ = y₁, ball B̄(Uz, r')) shows: for 0 < s ≤ H', the slice S(s) := {v' ∈ ℝ^{n−1} : (u₋ + s, v') ∈ W̃} — which, because
s < s₀, equals the slice of W̃₋ and is therefore bounded and convex — contains a closed (n−1)-ball of radius r's/(2H').

*(ii) Fibres.* A := ℤⁿ ∩ (λW + b); for k ∈ A, π·k ≥ m* := λu₋ + π·b. Lemma 1.1 gives ‖A‖ ≥ C₀ Σ_{j≥1}‖F_j‖/(j+1) with
F_j = {(Uk)' : k ∈ A, π·k = m₀ + j}. Now k ∈ A iff y = Uk ∈ ℤⁿ ∩ (λW̃ + Ub), and (m₀ + j, y') = λv + Ub with v ∈ W̃ iff
v₁ = u₋ + s_j (s_j := (m₀ + j − m*)/λ ∈ ((j−1)/λ, j/λ]) and y' = λv' + (Ub)'. Hence F_j = ℤ^{n−1} ∩ (λS(s_j) + (Ub)').

*(iii) One fibre.* For 2 ≤ j ≤ λH' we have 0 < s_j ≤ H', so λS(s_j) + (Ub)' is a bounded convex subset of ℝ^{n−1} containing a
closed ball of radius λr's_j/(2H') > r'(j−1)/(2H'). Lemma Y in dimension n − 1 gives
‖F_j‖ ≥ c_{n−1} f(ln(j−1)),  f(u) = ((u − a)₊)^{n−1},  a = ln(2H'/r') + β_{n−1} ≥ ln 2.

*(iv) Summation.* λ ≥ 2/r' gives λH' ≥ 2, so M := ⌊λH'⌋ − 1 ≥ 1 and ln(M+1) ≥ ln(λH'/2). With i = j − 1 and 1/(i+2) ≥ 1/(3i),
Lemma 1.2 (q = n − 1) gives ‖A‖ ≥ (C₀c_{n−1}/3)φ_{n−1}(X) with X = (ln(M+1) − a)₊ ≥ V := ln(λr'/4) − β_{n−1}. For λ ≥ e^{2Λ₁},
V ≥ ln λ − Λ₁ + π√(n(n−1)/3) ≥ π√(n(n−1)/3) and V ≥ ln λ − Λ₁ ≥ (ln λ)/2. Lemma 1.3 (q = n − 1) gives
‖A‖ ≥ (C₀c_{n−1}/(6n))V^n = c_n V^n ≥ c_n 2^{−n} lnⁿλ. ∎

Remark. Convexity of W₋ is used only for the slices S(s), 0 < s ≤ H', near the extreme. The part of W above the level u₋ + s₀ is
arbitrary, and W itself need not contain more than the ball in W₋.
