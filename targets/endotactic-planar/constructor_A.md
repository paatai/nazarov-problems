Curated by Paata Ivanisvili

# Permanence of endotactic systems with a two-dimensional stoichiometric subspace, and a siphon criterion (problems N199, N200, N201)

Constructor A. Started 21:52 PT, Monday 21 December 2026.

**Status: PROVED for dim S ≤ 2** (complete proof below; to be audited): every endotactic network, with any number of species, real exponents and measurable time-dependent rates in [η,1/η], is permanent on every positive class if its stoichiometric subspace has dimension 1 or 2. This contains the Persistence Conjecture (N199), the Extended Persistence Conjecture (N200) and the Extended Permanence Conjecture (N201) for dim S ≤ 2. In addition: a sufficient criterion for persistence of **bounded** trajectories of weakly reversible networks of any dimension in terms of critical siphons. Nothing else is claimed for dim S ≥ 3.

---

## 1. Claims

> **Setting.** A network 𝒩 is a finite nonempty set of reactions r = (P_r,v_r), P_r ∈ ℝ^d, v_r ∈ ℝ^d∖{0} (reaction P_r → P_r+v_r); S = span{v_r}. Fix η ∈ (0,1). For measurable κ: [0,∞) → [η,1/η]^𝒩 consider on ℝ^d_{>0}
>  (∗) x′ = Σ_rκ_r(t)x^{P_r}v_r.
> 𝒩 is *endotactic* if for every w ∈ ℝ^d for which 𝒩_w = {r : ⟨w,v_r⟩ ≠ 0} is nonempty, every r ∈ 𝒩_w that minimizes ⟨w,P_r⟩ over 𝒩_w satisfies ⟨w,v_r⟩ > 0. A *positive class* is 𝒫 = (x⁰+S)∩ℝ^d_{>0}, x⁰ ∈ ℝ^d_{>0}.
>
> **Theorem 1.** Let 𝒩 be endotactic, dim S = 2, 𝒫 a positive class. (a) Every compact subset of 𝒫 is contained in a compact convex polygon Q ⊂ 𝒫 that is forward invariant under (∗) for every admissible κ. (b) There is a compact K ⊂ 𝒫, depending only on 𝒩, η, 𝒫, such that for every admissible κ every solution with x(0) ∈ 𝒫 exists for all t ≥ 0 and is in K for t ≥ T, where T depends only on 𝒩, η, 𝒫 and a compact subset of 𝒫 containing x(0).
>
> **Theorem 2.** The same for dim S = 1 (Q is a compact segment).
>
> **Theorem 3.** Let 𝒩 be weakly reversible with complexes in ℝ^d_{≥0}, κ admissible, and x: [0,∞) → ℝ^d_{>0} a bounded solution of (∗). Assume (C): for every critical siphon Z with dim π_Z(S) ≥ 3 and every w ∈ ℝ^Z_{>0} the set of complexes of π_Z(𝒩) minimizing ⟨w,·⟩ is not a union of linkage classes of π_Z(𝒩). Then lim inf_{t→∞}x_i(t) > 0 for all i.
>
> *(Weakly reversible: every arrow P_r → P_r+v_r lies on a directed cycle of the graph of complexes; linkage classes: its connected components. π_Z: ℝ^d → ℝ^Z is the coordinate projection; π_Z(𝒩) consists of the reactions π_Z(P) → π_Z(P′) with π_Z(P) ≠ π_Z(P′), and its complexes and linkage classes are formed from these reactions. Siphon: Z ≠ ∅ such that every reaction P → P′ with P′_i > 0 for some i ∈ Z has P_j > 0 for some j ∈ Z. Critical: there is no c ∈ ℝ^d_{≥0}∖{0} with c ⊥ S and supp c ⊂ Z.)*

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemma 1 | normal form of the corners of the polygon (finite and at infinity) | [proved] |
| Lemma 2 | positivity of the velocity along conormals | [proved] |
| Lemma 3 | the convex chain at a corner | [proved] |
| Lemma 4 | positivity along edges | [proved] |
| Theorem 1 | | [proved] |
| Theorem 2 | | [proved] |
| Lemmas 5–7, Theorem 3 | | [proved] |
| `code_A/` | random tests | [numerical], not used |

**Black boxes used:** Carathéodory's theorem for ODEs (existence and uniqueness for right-hand sides measurable in t, locally Lipschitz in x). Nothing from the reaction-network literature is used.

**Changes against the first sketch.** The two cases "sector next to an edge" and "interior sector" are now one lemma, because in the coordinates of Lemma 1 the direction of the edge is at ϱ = ∞. The absorption statement (b) is proved by a nested continuous family of polygons instead of a reference to the two-species paper.

---

## 2. Preliminaries

For ℓ ∈ S* (or an affine function on x⁰+S, whose linear part we denote by the same letter) and κ ∈ [η,1/η]^𝒩 put
  V_ℓ(x;κ) = Σ_rκ_rx^{P_r}ℓ(v_r).
We say that **ℓ increases at x** if V_ℓ(x;κ) > 0 for all κ ∈ [η,1/η]^𝒩. For w ∈ ℝ^d let w|_S ∈ S* be the restriction of ⟨w,·⟩ to S.

**Weakly reversible networks are endotactic.** Suppose r ∈ 𝒩_w has the minimal level m = min_{𝒩_w}⟨w,P_·⟩ and ⟨w,v_r⟩ < 0. A directed path from P_r+v_r (level < m) back to P_r (level m) contains an arrow that starts at a level < m and changes the level; it is a reaction in 𝒩_w with source level < m, a contradiction.

**Lemma 0 (invariance).** *Let Q be a compact subset of 𝒫 that is the intersection of finitely many half-spaces {ℓ_j ≥ c_j} of the plane (or line) x⁰+S, and suppose that for every j ℓ_j increases at every x ∈ Q with ℓ_j(x) = c_j. Then for every admissible κ every solution with x(t₀) ∈ Q exists and stays in Q for all t ≥ t₀.*

**Proof.** The right-hand side of (∗) is measurable in t, and on compact subsets of ℝ^d_{>0} it is bounded and Lipschitz in x uniformly in t. So it suffices to show that the solution does not leave Q. Otherwise let t₁ be the supremum of the times t with x([t₀,t]) ⊂ Q. Then x(t₁) ∈ Q and there are j and times s_n ↓ t₁ with ℓ_j(x(s_n)) < c_j; so ℓ_j(x(t₁)) = c_j. V_{ℓ_j} is continuous in (x,κ) and positive on {x(t₁)}×[η,1/η]^𝒩, so V_{ℓ_j} ≥ c > 0 for x near x(t₁) and all κ. Hence ℓ_j(x(t)) ≥ c_j+c(t−t₁) for t > t₁ close to t₁, a contradiction. ∎

---

## 3. Corners in normal form

Let dim S = 2, Π = x⁰+S, C = Π∩ℝ^d_{≥0}. Since 𝒫 ≠ ∅, C is the closure of 𝒫, and 𝒫 is the set of points of Π where all x_i > 0. C is a closed convex polygon with nonempty interior in Π, bounded by finitely many of the lines {x_i = 0}; it contains no line, because a line in ℝ^d_{≥0} is a point. So C has at least one vertex; its recession cone is rec(C) = S∩ℝ^d_{≥0}, a closed convex cone without lines. If C is unbounded, its boundary contains exactly two unbounded edges, and we say that C has one **corner at infinity**, between these two edges. A **corner** is a vertex of C or the corner at infinity.

For an edge E of C let Z_E = {i : x_i = 0 on E} ≠ ∅ and e_E = Σ_{i∈Z_E}x_i on Π. Each x_i, i ∈ Z_E, is a positive multiple of e_E on Π (both are affine, vanish on the line of E and are ≥ 0, not identically 0, on C).

**Lemma 1 (half-corners).** *Let c be a corner and E one of the two edges at c. There are affine coordinates (ξ,ζ) on Π, a number ι ∈ {1,−1} (ι = 1 for a vertex, ι = −1 at infinity), ϱ_min ∈ ℝ, a continuous piecewise affine function w: [ϱ_min,∞) → ℝ^d with at most one kink, constants C₀ ≥ 1, θ₁ ∈ (0,1), and a region 𝔥 = 𝔥(c,E) ⊂ 𝒫 with the following properties.*
- *(i) ξ is a positive multiple of e_E.*
- *(ii) Every x ∈ 𝔥 can be written with θ ∈ (0,θ₁], ϱ ≥ ϱ_min, ζ(x) = θ^ι, ξ(x) = θ^ϱ, and then C₀^{−1}θ^{w_i(ϱ)} ≤ x_i ≤ C₀θ^{w_i(ϱ)} for all i.*
- *(iii) w(ϱ)|_S = A(ϱ)dξ + B dζ, where B is a constant with sign ι, and A: [ϱ_min,∞) → ℝ is continuous, strictly increasing and piecewise affine.*
- *(iv) If E, E′ are the two edges at c and 𝔥, 𝔥′ the corresponding half-corners, then ℓ^c := w(ϱ_min)|_S is the same element of S* for both; and 𝔥∪𝔥′ contains all points of 𝒫 that are sufficiently close to c. (Close to infinity means: |x| large.)*

**Proof.** *Vertex z.* Let a, b ∈ S be the directions of the two edges at z, pointing into the edges, and x = z+y₁a+y₂b. Then C ⊂ {y₁ ≥ 0, y₂ ≥ 0}, and near z the two sets coincide. Let I₀ = {i : z_i > 0}. For i ∉ I₀: x_i = a_iy₁+b_iy₂ with a_i,b_i ≥ 0, not both 0 (otherwise x_i = 0 on Π). Let I₁ = {i ∉ I₀ : b_i = 0 < a_i}, I₂ = {i ∉ I₀ : a_i = 0 < b_i}, I₁₂ = {i ∉ I₀ : a_i,b_i > 0}. Let E be the edge with direction b, i.e. E ⊂ {y₁ = 0}; Z_E = I₁ ≠ ∅, and I₂ ≠ ∅ for the other edge. Put ξ = y₁, ζ = y₂, ι = 1, ϱ_min = 1, 𝔥 = {0 < y₁ ≤ y₂ ≤ θ₁} with θ₁ small, and
w_i(ϱ) = ϱ (i ∈ I₁), 1 (i ∈ I₂∪I₁₂), 0 (i ∈ I₀).
For i ∈ I₁₂, b_iζ ≤ x_i ≤ (a_i+b_i)ζ; for i ∈ I₀, x_i is close to z_i > 0. So (ii) holds. As dx_i = a_idy₁+b_idy₂, w(ϱ)|_S = (ϱΣ_{I₁}a_i+Σ_{I₁₂}a_i)dξ + (Σ_{I₂}b_i+Σ_{I₁₂}b_i)dζ; this is (iii). (i) is clear. For the other edge the roles of (a,y₁) and (b,y₂) are exchanged; at ϱ = 1 both functions w are the indicator function of the complement of I₀, which gives (iv).

*Infinity, dim rec(C) = 2.* Let r₁, r₂ ∈ S∩ℝ^d_{≥0} span the extreme rays of rec(C). The two unbounded edges E₁, E₂ have the directions r₁, r₂. Let x^∞ ∈ Π be the intersection of the lines containing E₁ and E₂, and x = x^∞+s₁r₁+s₂r₂. Then E₁ ⊂ {s₂ = 0}, E₂ ⊂ {s₁ = 0}, and C ⊂ {s₁ ≥ 0, s₂ ≥ 0} (the line of E₁ supports C, and C+r₂ ⊂ C). Let I₀ = {i : r_{1,i} = r_{2,i} = 0} (x_i is a positive constant on Π), I₁ = {i : r_{1,i} > 0 = r_{2,i}}, I₂ = {i : r_{1,i} = 0 < r_{2,i}}, I₁₂ the rest. For i ∈ I₂, x_i = x^∞_i+s₂r_{2,i}, and x^∞_i ≥ 0 because E₁ ⊂ C; let I₂⁰, I₂⁺ be the subsets with x^∞_i = 0 and x^∞_i > 0. Z_{E₁} = I₂⁰ ≠ ∅. In the same way x^∞_i ≥ 0 for i ∈ I₁. For i ∈ I₁₂, x_i > 0 if s₁, s₂ ≥ 0 and s₁+s₂ is large. So all points with s₁, s₂ > 0 and s₁+s₂ large are in 𝒫.
For the edge E = E₁ put ξ = s₂, ζ = s₁, ι = −1, ϱ_min = −1, 𝔥 = {0 < s₂ ≤ s₁, s₁ ≥ 1/θ₁}, and
w_i(ϱ) = −1 (i ∈ I₁∪I₁₂), ϱ (i ∈ I₂⁰), min(ϱ,0) (i ∈ I₂⁺), 0 (i ∈ I₀).
With θ = 1/s₁, s₂ = θ^ϱ, ϱ ≥ −1: x_i is comparable to s₁ for i ∈ I₁∪I₁₂ if s₁ is large and s₂ ≤ s₁; x_i = r_{2,i}θ^ϱ for i ∈ I₂⁰; and x_i is comparable to max(1,s₂) = θ^{min(ϱ,0)} for i ∈ I₂⁺. So (ii) holds. As dx_i = r_{1,i}ds₁+r_{2,i}ds₂,
w(ϱ)|_S = (ϱΣ_{I₂⁰}r_{2,i}+min(ϱ,0)Σ_{I₂⁺}r_{2,i}−Σ_{I₁₂}r_{2,i})dξ − |r₁|₁dζ, |r₁|₁ = Σ_ir_{1,i}.
This gives (iii). At ϱ = −1 it is −|r₂|₁ds₂−|r₁|₁ds₁, which is symmetric in the two edges; (iv) follows.

*Infinity, rec(C) = ℝ_{≥0}r.* Then both unbounded edges E, E′ have the direction r, r ∈ ℝ^d_{≥0}∖{0}. Choose x^∞ on the line of E and b ∈ S such that x^∞+b is on the line of E′, and write x = x^∞+sr+yb. If r_i = 0, then x_i = x^∞_i+yb_i depends on y only. The points of C with s large are those with 0 ≤ y ≤ 1: the conditions x_i ≥ 0 with r_i > 0 hold for bounded y and large s, and the others say that y is in a fixed interval, which is [0,1] because E, E′ are edges. For E put ξ = y, ζ = s, ι = −1, ϱ_min = 0, 𝔥 = {0 < y ≤ 1/2, s ≥ 1/θ₁}, and
w_i(ϱ) = −1 (r_i > 0), ϱ (i ∈ Z_E, i.e. r_i = 0, x^∞_i = 0, b_i > 0), 0 (all other i).
For the last group x_i is an affine function of y that is positive on [0,1/2]. So (ii) holds (here ϱ > 0). w(ϱ)|_S = (ϱΣ_{Z_E}b_i−Σ_{r_i>0}b_i)dy − |r|₁ds gives (iii). For E′ use ξ′ = 1−y, b′ = −b, and the point x^∞+b in place of x^∞. At ϱ = 0 both functions w are minus the indicator function of {i : r_i > 0}, which gives (iv). ∎

*Convention.* On the line {ξ = ξ₀} "closer to the edge" means smaller ξ, i.e. larger ϱ. At a vertex the points near c have small ζ, at infinity large ζ. We call θ the *level*.

---

## 4. Positivity

Fix a half-corner 𝔥 with w, A, B as in Lemma 1 and write ℓ(ϱ) = w(ϱ)|_S. Since B ≠ 0, ℓ(ϱ) ≠ 0 for all ϱ. Put C₁ = max_rC₀^{|P_r|₁}. By Lemma 1(ii), for x ∈ 𝔥 with parameters (θ,ϱ),
 (4.1) C₁^{−1}θ^{⟨w(ϱ),P_r⟩} ≤ x^{P_r} ≤ C₁θ^{⟨w(ϱ),P_r⟩} for all r ∈ 𝒩.
(The exponents P_r are arbitrary real vectors; this is all that is used about them.)

**Lemma 2.** *(A) For every ϱ₀ ∈ [ϱ_min,∞) there are ν > 0 and θ₂ > 0 such that ℓ(ϱ₀) increases at all x ∈ 𝔥 with |ϱ−ϱ₀| ≤ ν and θ ≤ θ₂.*

*(B) Let J = (α,β) ⊂ [ϱ_min,∞), β ≤ ∞, be an interval on which w is affine and such that for all r, r′ ∈ 𝒩 the function ϱ ↦ ⟨w(ϱ),P_r−P_{r′}⟩ is either identically 0 on J or has no zero in J. Let μ ∈ J, and let J′ = [α′,β′] with α < α′ ≤ β′ < β, or J′ = [α′,∞) with α′ > α if β = ∞. Then there is θ₂ > 0 such that ℓ(μ) increases at all x ∈ 𝔥 with ϱ ∈ J′ and θ ≤ θ₂.*

**Proof.** (A) Let w₀ = w(ϱ₀). Since ℓ(ϱ₀) ≠ 0 and the v_r span S, 𝒩_{w₀} ≠ ∅. Let 𝒩⁰ be the set of r ∈ 𝒩_{w₀} with minimal ⟨w₀,P_r⟩. As 𝒩 is endotactic, ℓ(ϱ₀)(v_r) = ⟨w₀,v_r⟩ > 0 for r ∈ 𝒩⁰. There is c > 0 with ⟨w₀,P_r−P_{r′}⟩ ≥ 2c for r ∈ 𝒩_{w₀}∖𝒩⁰, r′ ∈ 𝒩⁰; by continuity of w there is ν > 0 with ⟨w(ϱ),P_r−P_{r′}⟩ ≥ c for these r, r′ if |ϱ−ϱ₀| ≤ ν. Fix r′ ∈ 𝒩⁰. The reactions outside 𝒩_{w₀} do not contribute to V_{ℓ(ϱ₀)}, and those in 𝒩⁰ contribute positively. So by (4.1)
V_{ℓ(ϱ₀)}(x;κ) ≥ x^{P_{r′}}[η⟨w₀,v_{r′}⟩ − η^{−1}C₁²θ^cΣ_{r∈𝒩_{w₀}∖𝒩⁰}|⟨w₀,v_r⟩|],
which is positive for small θ.

(B) Let T be the set of r ∈ 𝒩 for which ⟨w(ϱ),P_r⟩ is minimal among all ⟨w(ϱ),P_{r′}⟩, r′ ∈ 𝒩. By the assumption on J the signs of the differences do not depend on ϱ ∈ J, so T does not depend on ϱ ∈ J.
*Claim: ⟨w(ϱ),v_r⟩ > 0 for all r ∈ T and ϱ ∈ J.* On J the function A is affine with positive slope, and ⟨w(ϱ),v⟩ = A(ϱ)dξ(v)+B dζ(v) for v ∈ S. For v ≠ 0 this is an affine function of ϱ that is not identically 0 on J: if dξ(v) ≠ 0 it is not constant, and if dξ(v) = 0 it is the constant B dζ(v) ≠ 0. So it has at most one zero in J. Hence for all but finitely many ϱ ∈ J, ⟨w(ϱ),v_r⟩ ≠ 0 for all r ∈ 𝒩, i.e. 𝒩_{w(ϱ)} = 𝒩, and since 𝒩 is endotactic ⟨w(ϱ),v_r⟩ > 0 for r ∈ T. For r ∈ T the affine function ⟨w(ϱ),v_r⟩ is therefore ≥ 0 on J (continuity) and not identically 0; an affine function with these properties is > 0 on the open interval J.
So c₀ = min_{r∈T}⟨w(μ),v_r⟩ > 0. Let r ∉ T, r′ ∈ T, G(ϱ) = ⟨w(ϱ),P_r−P_{r′}⟩. G is affine on J, not identically 0, so without zeros, and G ≥ 0; so G > 0 on J. If J′ is compact, inf_{J′}G > 0. If J′ = [α′,∞), then G is affine and positive on (α,∞), so its slope is ≥ 0 and inf_{J′}G = G(α′) > 0. Let c > 0 be the minimum of these infima over all r ∉ T, r′ ∈ T. Fix r′ ∈ T. For ϱ ∈ J′, by (4.1),
V_{ℓ(μ)}(x;κ) ≥ x^{P_{r′}}[ηc₀ − η^{−1}C₁²θ^cΣ_{r∉T}|⟨w(μ),v_r⟩|] > 0 for small θ. ∎

**Critical values.** Let ϱ_min = ϱ₀ < ϱ₁ < … < ϱ_n be the following finitely many numbers: ϱ_min; the kink of w, if there is one; and all zeros in (ϱ_min,∞) of functions ⟨w(ϱ),P_r−P_{r′}⟩ on an affine piece of w on which this function is not identically 0. Each of the intervals J_j = (ϱ_j,ϱ_{j+1}), 0 ≤ j < n, J_n = (ϱ_n,∞) satisfies the assumptions of (B). Let ν_j be the number ν of (A) for ϱ₀ := ϱ_j, and choose m_j ∈ J_j. We put N = 2n+1 and
 μ_{2j} = ϱ_j, μ_{2j+1} = m_j (0 ≤ j ≤ n), so μ₀ < μ₁ < … < μ_N,
and choose σ₁ < σ₂ < … < σ_N with
 σ_{2j+1} ∈ (ϱ_j,ϱ_j+ν_j)∩J_j (0 ≤ j ≤ n), σ_{2j} ∈ (ϱ_j−ν_j,ϱ_j)∩J_{j−1} (1 ≤ j ≤ n), σ_{2j+1} < σ_{2j+2}.
Put σ₀ = ϱ_min, σ_{N+1} = ∞. By Lemma 2 there are τ > 0 and θ₃ > 0 such that
 (4.2) **for 0 ≤ i ≤ N, ℓ(μ_i) increases at all x ∈ 𝔥 with θ ≤ θ₃ and σ_i−τ ≤ ϱ ≤ σ_{i+1}+τ.**
(For even i = 2j the interval is contained in [ϱ_j−ν_j,ϱ_j+ν_j] if τ is small, so (A) applies; for odd i = 2j+1 it is a set J′ as in (B) in J_j.)

These choices are made once for each of the (finitely many) half-corners.

---

## 5. The chain at a corner

Let c be a corner with half-corners 𝔥 (edge E) and 𝔥′ (edge E′); quantities belonging to 𝔥′ carry a prime. We write A_i = A(μ_i); A₀ < A₁ < … < A_N. Let Λ > 0 be a parameter: Λ = λ → 0 if c is a vertex, Λ = Y → ∞ if c is at infinity. Let θ_* = λ or θ_* = 1/Y.

**The lines.** L₀ is the line {ℓ^c = ιΛ}, where ℓ^c is the linear form of Lemma 1(iv), i.e. A₀ξ+Bζ = ιΛ in the coordinates of 𝔥 (additive constants normalized to 0 in these coordinates). In 𝔥 write every line with conormal A_idξ+Bdζ as the graph ζ = φ_i(ξ) = D_i−(A_i/B)ξ. So D₀ = Λ/|B|. Put ξ_i = θ_*^{σ_i}, 1 ≤ i ≤ N; ξ₁ > ξ₂ > … > ξ_N. Define L₁,…,L_N successively: L_i has the conormal ℓ(μ_i) and passes through the point of L_{i−1} with ξ = ξ_i. So
 (5.1) D_i = D_{i−1}+((A_i−A_{i−1})/B)·ξ_i = Λ/|B| + Σ_{j=1}^i((A_j−A_{j−1})/B)·θ_*^{σ_j}.
Let H_i be the half-plane {A_iξ+Bζ ≥ B D_i} (it lies above the line, ζ ≥ φ_i(ξ), at a vertex, and below it, ζ ≤ φ_i(ξ), at infinity), and let
  R_c(Λ) = {x ∈ Π : x ∈ H_i for 0 ≤ i ≤ N and x ∈ H′_i for 1 ≤ i ≤ N′}.

*Remark on strips.* If c is the corner at infinity of a strip, ξ and ξ′ = 1−ξ are coordinates of the same kind; ℓ^c is one linear form, and we fix one additive constant for it, so that L₀ is one line. In the coordinates of 𝔥′ this changes D′₀ by a constant independent of Y, which plays no role below.

**Lemma 3.** *There is Λ_c (small at a vertex, large at infinity) such that for all Λ ≤ Λ_c (vertex), Λ ≥ Λ_c (infinity):*
- *(i) If x ∈ R_c(Λ)∩𝒫 lies on the line L_i, 1 ≤ i ≤ N, then ξ_{i+1} ≤ ξ(x) ≤ ξ_i (with ξ_{N+1} = 0), x ∈ 𝔥, and ℓ(μ_i) increases at x. If x lies on L₀, then ξ(x) ≥ ξ₁, ξ′(x) ≥ ξ′₁, x ∈ 𝔥∪𝔥′, and ℓ^c increases at x. The same holds for L′_i in 𝔥′.*
- *(ii) There is a constant C₂, independent of Λ, such that a point x ∈ C that is not in R_c(Λ) satisfies |x−c| ≤ C₂λ (vertex c), respectively |x| ≥ Y/C₂ (infinity).*
- *(iii) In R_c(Λ)∩{0 ≤ ξ ≤ ξ_N}: ζ ≥ λ/(2|B|) at a vertex, and ζ ≤ 2Y/|B| at infinity. At infinity R_c(Λ)∩C is bounded.*
- *(iv) B D_i is a continuous strictly increasing function of λ (vertex) and a continuous strictly decreasing function of Y (infinity), for 0 ≤ i ≤ N.*

**Proof.** *Size of the D_i and of the graphs.* We have σ_j > ϱ_min for j ≥ 1. At a vertex ϱ_min = 1, so θ_*^{σ_j} = λ^{σ_j} = o(λ). At infinity θ_*^{σ_j} = Y^{−σ_j}, and σ_j > −1 or σ_j > 0, so Y^{−σ_j} = o(Y). Hence D_i = (Λ/|B|)(1+o(1)), and also |A_iξ/B| = o(Λ) for 0 ≤ ξ ≤ ξ₁. So
 (5.2) φ_i(ξ) = (Λ/|B|)(1+o(1)) uniformly for 0 ≤ ξ ≤ ξ₁, 0 ≤ i ≤ N.

*Order of the graphs.* φ_i−φ_{i−1} is the affine function −((A_i−A_{i−1})/B)(ξ−ξ_i). At a vertex (B > 0) it is positive for ξ < ξ_i and negative for ξ > ξ_i; at infinity (B < 0) the signs are reversed. So for ξ_{i+1} ≤ ξ ≤ ξ_i (1 ≤ i ≤ N), and for ξ ≥ ξ₁ if i = 0,
 (5.3) max_jφ_j(ξ) = φ_i(ξ) at a vertex, min_jφ_j(ξ) = φ_i(ξ) at infinity,
and outside this interval φ_i is strictly smaller (larger) than the maximum (minimum). A point of ⋂_{j≤N}H_j satisfies ζ ≥ max_jφ_j(ξ), respectively ζ ≤ min_jφ_j(ξ). In particular *for ξ(x) ≥ ξ₁ the condition x ∈ H₀ implies x ∈ H_j for all j ≤ N.*

*(i)* Let x ∈ R_c∩𝒫 be on L_i, 1 ≤ i ≤ N. Then ζ = φ_i(ξ) is equal to the maximum (minimum) in (5.3), so ξ_{i+1} ≤ ξ ≤ ξ_i, and ξ > 0 as x ∈ 𝒫. By (5.2) ζ = (Λ/|B|)(1+o(1)), so the level θ = ζ^ι of x satisfies C^{−1}θ_* ≤ θ ≤ Cθ_* with a constant C independent of Λ; in particular θ → 0 and log θ = log θ_*+O(1). Since ξ ≤ ξ₁ is o(λ) at a vertex, o(Y) at infinity, and o(1) in a strip, x is in 𝔥. Its parameter ϱ = log ξ/log θ satisfies, because θ_*^{σ_{i+1}} ≤ ξ ≤ θ_*^{σ_i} (no lower bound if i = N): σ_i−o(1) ≤ ϱ ≤ σ_{i+1}+o(1). (For σ_i of either sign: log ξ ∈ [σ_{i+1}log θ_*, σ_ilog θ_*] and log θ = (1+o(1))log θ_*, so log ξ/log θ ∈ [σ_i−o(1),σ_{i+1}+o(1)] when i < N, and ≥ σ_N−o(1) when i = N.) So (4.2) applies for Λ beyond some Λ_c.
Let x ∈ R_c∩𝒫 be on L₀. By (5.3) ξ ≥ ξ₁, and by the same argument in 𝔥′ ξ′ ≥ ξ′₁.
– Vertex: ξ = y₁, ξ′ = y₂ = ζ. L₀ is {A₀y₁+By₂ = λ} with A₀,B > 0. Since y₁,y₂ > 0, max(y₁,y₂) is between λ/(A₀+B) and λ/min(A₀,B). If y₁ ≤ y₂, then x ∈ 𝔥, θ = y₂ is comparable to λ, and λ^{σ₁} ≤ ξ ≤ θ gives 1 ≤ ϱ ≤ σ₁+o(1); (4.2) with i = 0 applies. If y₂ ≤ y₁ use 𝔥′ in the same way (μ′₀ = ϱ_min and ℓ′(μ′₀) = ℓ^c).
– Infinity, dim rec(C) = 2: ξ = s₂, ξ′ = s₁, L₀ = {|r₁|₁s₁+|r₂|₁s₂ = Y}; max(s₁,s₂) is comparable to Y. If s₂ ≤ s₁, then x ∈ 𝔥, θ = 1/s₁, and Y^{−σ₁} ≤ s₂ ≤ s₁ gives −1 ≤ ϱ ≤ σ₁+o(1). Otherwise use 𝔥′.
– Strip: ξ = y ≥ ξ₁, ξ′ = 1−y ≥ ξ′₁, so 0 < y < 1 and s = Y/|r|₁+O(1) on L₀. If y ≤ 1/2, then x ∈ 𝔥, θ = 1/s, 0 < ϱ ≤ σ₁+o(1). Otherwise use 𝔥′.

*(ii)* Let x ∈ C violate one of the inequalities; let it be the one for H_i (the case of H′_i is the same). Vertex: A_iξ+Bζ < BD_i ≤ C λ with A_i ≥ A₀ > 0, B > 0 and ξ,ζ ≥ 0 on C; so ξ,ζ ≤ Cλ. Infinity: ζ > D_i−(A_i/B)ξ = D_i+(A_i/|B|)ξ with D_i ≥ Y/(2|B|) and ξ ≥ 0 on C. If A_i ≥ 0, then ζ ≥ Y/(2|B|). If A_i < 0, then ζ+(|A_i|/|B|)ξ ≥ Y/(2|B|). In both cases |x| ≥ Y/C₂ for large Y.

*(iii)* The bounds for ζ follow from ζ ≥ φ_N(ξ), respectively ζ ≤ φ_N(ξ), and (5.2). Let c be at infinity and x ∈ R_c∩C. If ξ ≤ ξ₁, then ζ ≤ φ_i(ξ) ≤ 2Y/|B| for the corresponding i. If ξ ≥ ξ₁ and ξ′ ≥ ξ′₁, then x ∈ H₀ bounds x: for dim rec(C) = 2 it says |r₁|₁s₁+|r₂|₁s₂ ≤ Y with s₁,s₂ ≥ 0; for a strip s ≤ Y/|r|₁+O(1) with 0 ≤ y ≤ 1. If ξ′ ≤ ξ′₁ use 𝔥′. In all cases x lies in a bounded set (for points of C with bounded s₁,s₂, or with 0 ≤ y ≤ 1 and s bounded above; s is bounded below on C because C contains no line).

*(iv)* At a vertex BD_i = λ+Σ_{j≤i}(A_j−A_{j−1})λ^{σ_j} with positive coefficients and exponents. At infinity BD_i = −Y+Σ_{j≤i}(A_j−A_{j−1})Y^{−σ_j}, with derivative −1−Σ_{j≤i}(A_j−A_{j−1})σ_jY^{−σ_j−1}. If σ_j ≥ 0 the corresponding term is ≤ 0, and if −1 < σ_j < 0 it tends to 0 as Y → ∞. So the derivative is negative for large Y. ∎

---

## 6. Edges

For an edge E choose n_E ∈ S with e_E(n_E) = 1; every x ∈ Π is x = p+e_E(x)n_E with p = p_E(x) on the line of E.

**Lemma 4.** *Let E₀ be a compact subset of the relative interior of E. There is δ₀ > 0 such that e_E increases at every x with p_E(x) ∈ E₀ and 0 < e_E(x) ≤ δ₀; and such x are in 𝒫.*

**Proof.** On the relative interior of E, x_i = 0 for i ∈ Z_E and x_i > 0 for i ∉ Z_E (an affine function that is ≥ 0 on E and vanishes at a relative interior point vanishes on E). So for small δ₀ the points in question satisfy x_i = c_ie_E(x), c_i > 0, for i ∈ Z_E, and x_i ∈ [C^{−1},C] for i ∉ Z_E. With w = 1_{Z_E}, C^{−1}δ^{w_i} ≤ x_i ≤ Cδ^{w_i}, δ = e_E(x), and w|_S is the linear part of e_E, which is not 0. So the proof of Lemma 2(A) (with constant w) applies. ∎

---

## 7. The polygons; proof of Theorem 1

**Parameters.** If C has vertices and possibly a corner at infinity, let λ be one common parameter for all vertices and Y the parameter of the corner at infinity. Let δ = (δ_E)_E be a positive number for each edge. Put
  Q(λ,Y,δ) = ⋂_cR_c ∩ ⋂_E{e_E ≥ δ_E} ⊂ Π.

**Proposition 5.** *There are λ₀, Y₀ and nondecreasing positive functions δ̄_E: (0,1] → (0,1] such that for every u ∈ (0,1], with λ = uλ₀, Y = Y₀/u and all δ with 0 < δ_E ≤ δ̄_E(u), the set Q = Q(λ,Y,δ) is a compact convex polygon contained in 𝒫, and for each of the half-planes {ℓ ≥ c} in its definition ℓ increases at every x ∈ Q with ℓ(x) = c.*

**Proof.** Let λ₀, Y₀ be such that Lemma 3 holds for all corners and all λ ≤ λ₀, Y ≥ Y₀, and that C₂λ₀ < |x⁰−z| for all vertices z and Y₀/C₂ > |x⁰|. By Lemma 3(ii), x⁰ ∈ R_c for all corners c and all these parameters.
*Q ⊂ C, compactness, Q ⊂ 𝒫.* Q ⊂ {e_E ≥ 0 for all E} = C. If C is unbounded, Q is bounded by Lemma 3(iii). So Q is compact and convex. Let x ∈ Q and x_i(x) = 0 for some i. If x_i is not constant on Π, the set {x_i = 0}∩C is an edge or a vertex. It is not an edge E, because e_E(x) ≥ δ_E > 0. If it is a vertex z, then x = z; but z ∉ R_z, since ξ(z) = ζ(z) = 0 and L₀ is {A₀ξ+Bζ = λ}. If x_i is constant on Π it is positive. So Q ⊂ 𝒫.
*Corner lines.* If x ∈ Q lies on L_i or L′_i of the corner c, then x ∈ R_c∩𝒫, and Lemma 3(i) gives the assertion.
*Edge lines.* Let x ∈ Q, e_E(x) = δ_E, and let c₁, c₂ be the two corners at E. In the half-corner 𝔥 of c₁ at E, ξ(x) is a fixed multiple of δ_E. If δ_E is so small that ξ(x) ≤ ξ_N, Lemma 3(iii) gives ζ(x) ≥ λ/(2|B|) if c₁ is a vertex, ζ(x) ≤ 2Y/|B| if c₁ is at infinity. For p = p_E(x), ζ(p) = ζ(x)−δ_Edζ(n_E). So if δ_E is small compared with λ, ζ(p) ≥ λ/(4|B|), respectively ζ(p) ≤ 3Y/|B|. The same holds at c₂. So p lies in the set E₀(u) of points p of the line of E with ζ(p) ≥ λ/(4|B|) at the vertices of E and ζ(p) ≤ 3Y/|B| at infinity, if E is unbounded. E₀(u) is a compact subset of the relative interior of E, and E₀(u) ⊃ E₀(u′) for u ≤ u′. By Lemma 4 e_E increases at x if δ_E is smaller than a bound that depends on E₀(u). All conditions on δ_E that were used at u are of the form δ_E ≤ (a positive number depending on u), and they can be satisfied by one positive number for all u′ ∈ [u,1], because ξ_N, λ are bounded below and Y is bounded above on [u,1], and E₀(u′) ⊂ E₀(u). Let δ̄_E(u) ∈ (0,1] be the supremum of the numbers that satisfy all conditions for all u′ ∈ [u,1], divided by 2, and replace δ̄_E(u) by min(δ̄_E(u),e_E(x⁰)). This is nondecreasing in u, and with this choice x⁰ ∈ Q for all u ∈ (0,1]; in particular Q is never empty. ∎

**The family Q_u.** Put δ_E(u) = ∫₀^uδ̄_E(v)dv; since δ̄_E is nondecreasing and u ≤ 1, 0 < δ_E(u) ≤ uδ̄_E(u) ≤ δ̄_E(u), and δ_E(·) is continuous, strictly increasing, with δ_E(u) → 0 as u → 0. Let Q_u = Q(uλ₀,Y₀/u,(δ_E(u))). Write the finitely many half-planes in the definition as {ℓ_j ≥ c_j(u)}, j ∈ 𝒥; the ℓ_j do not depend on u. **Every c_j is a continuous strictly increasing function of u ∈ (0,1]**: by Lemma 3(iv) for the corner lines (λ increases and Y decreases with u), and by construction for the edges. Hence Q_u ⊂ int Q_{u′} for u′ < u.

*Exhaustion.* Let K₀ ⊂ 𝒫 be compact. By Lemma 3(ii), K₀ ⊂ ⋂_cR_c if u is small, because K₀ has a positive distance from the vertices and is bounded. Also δ_E(u) < min_{K₀}e_E for small u. So K₀ ⊂ Q_u for small u.

**Proof of Theorem 1(a).** By the exhaustion property, Proposition 5 and Lemma 0. ∎

**Proof of Theorem 1(b).** Let K = Q₁. By (a) every solution starting in 𝒫 starts in some Q_{u₀}, exists for all times and stays in Q_{u₀}. Fix u₀ ∈ (0,1).
*A uniform velocity.* For j ∈ 𝒥 the set 𝒵_j = {(x,u) : u₀ ≤ u ≤ 1, x ∈ Q_u, ℓ_j(x) = c_j(u)} is compact, and V_{ℓ_j}(x;κ) > 0 on 𝒵_j×[η,1/η]^𝒩 by Proposition 5. By compactness and continuity there are c > 0 and ρ > 0 such that for all j ∈ 𝒥, u ∈ [u₀,1], κ ∈ [η,1/η]^𝒩:
 (7.1) x ∈ Q_u and ℓ_j(x)−c_j(u) ≤ ρ imply V_{ℓ_j}(x;κ) ≥ c.
(Otherwise there would be sequences with ℓ_j(x_n)−c_j(u_n) → 0 and lim inf V ≤ 0, and a limit point in 𝒵_j would contradict positivity.)
*One step.* By uniform continuity of the c_j on [u₀,1] choose h > 0 with c_j(u′)−c_j(u) ≤ ρ/2 for all j and u ≤ u′ ≤ u+h, u, u′ ∈ [u₀,1]. Let x(t₀) ∈ Q_u with u ∈ [u₀,1) and u′ = min(u+h,1). For t ≥ t₀, x(t) ∈ Q_u. By (7.1) the function g_j(t) = ℓ_j(x(t))−c_j(u) ≥ 0 has derivative ≥ c at almost every t with g_j(t) ≤ ρ. So it reaches the value ρ after a time at most ρ/c, and it cannot become smaller than ρ later. At time t₀+ρ/c: ℓ_j(x)−c_j(u′) ≥ ρ−ρ/2 > 0 for all j ∈ 𝒥, so x ∈ Q_{u′}.
*Conclusion.* After at most ⌈(1−u₀)/h⌉ steps the solution is in Q₁ = K, where it stays. So T = ⌈(1−u₀)/h⌉ρ/c, which depends only on 𝒩, η, 𝒫, u₀. A compact set containing x(0) is contained in Q_{u₀} for some u₀. ∎

**A local statement (used in Section 9).** *Let z be a vertex of C and λ ≤ λ₀. If x: [t₁,t₂] → 𝒫 is a solution of (∗) and x(t₁) ∈ R_z(λ), then x(t) ∈ R_z(λ) for all t ∈ [t₁,t₂].* Indeed, by Lemma 3(i) the linear form of each of the lines defining R_z(λ) increases at every point of R_z(λ)∩𝒫 on this line (no lower bound on ξ is needed), so the argument of Lemma 0 applies. By Lemma 3(ii), 𝒫∖R_z(λ) is contained in the ball of radius C₂λ around z, and z ∉ closure of R_z(λ) (R_z(λ) is closed and does not contain z).

---

## 8. Proof of Theorem 2

Let S = ℝa, 𝒫 = {x⁰+ua : α < u < β}, v_r = ν_ra, ν_r ≠ 0. The interval (α,β) is not ℝ, because ℝ^d_{≥0} contains no line. In the coordinate u, (∗) reads u′ = Σ_rκ_rx^{P_r}ν_r.
*Finite end point, say α > −∞.* Let Z = {i : x_i = 0 at u = α} ≠ ∅; then a_i > 0 and x_i = a_i(u−α) for i ∈ Z, and x_i is bounded above and below near u = α for i ∉ Z. With w = 1_Z and θ = u−α, C^{−1}θ^{w_i} ≤ x_i ≤ Cθ^{w_i}, and ⟨w,a⟩ = Σ_Za_i > 0. So 𝒩_w = 𝒩, and the reactions with minimal ⟨w,P_r⟩ have ν_r > 0. As in Lemma 2(A), u′ > 0 for all admissible κ if u−α is small. In the same way u′ < 0 near a finite end point β.
*Infinite end point, say β = ∞.* Then a ∈ ℝ^d_{≥0}; x_i is comparable to u for a_i > 0 and a positive constant for a_i = 0. With w = −1_{{a_i>0}} and θ = 1/u, C^{−1}θ^{w_i} ≤ x_i ≤ Cθ^{w_i}, ⟨w,a⟩ < 0, 𝒩_w = 𝒩, and the reactions with minimal ⟨w,P_r⟩ satisfy ⟨w,v_r⟩ > 0, i.e. ν_r < 0. So u′ < 0 for large u.
Hence there are α < α₀ < β₀ < β such that u′ > 0 for α < u ≤ α₀ and u′ < 0 for β₀ ≤ u < β, for all admissible κ. All segments [α₁,β₁] with α < α₁ ≤ α₀, β₀ ≤ β₁ < β are forward invariant, and K = [α₀,β₀] absorbs a given compact set after a uniform time, because |u′| is bounded below by a positive constant on compact subsets of (α,α₀] and of [β₀,β). ∎

---

## 9. Proof of Theorem 3

Let x be a bounded solution, 0 < x_i(t) ≤ M, M ≥ 1. Since all P_r ∈ ℝ^d_{≥0}, the monomials are bounded and |x′(t)| ≤ M₁ for almost every t. Suppose that lim inf_{t→∞}x_i(t) = 0 for some i. Then the ω-limit set Ω of x contains points with zero coordinates. For y ∈ Ω let Z(y) = {i : y_i = 0}. Choose y ∈ Ω such that **Z = Z(y) ≠ ∅ is maximal with respect to inclusion** among all Z(y′), y′ ∈ Ω.

**Lemma 5.** *Z is a critical siphon.*

**Proof.** *Siphon.* Suppose there are a reaction r* and i ∈ Z with P′_{r*,i} > 0 and P_{r*,j} = 0 for all j ∈ Z. Then v_{r*,i} = P′_{r*,i} > 0, and x^{P_{r*}} = ∏_{j∉Z}x_j^{P_{r*,j}} is bounded below by a positive constant near y. If v_{r,i} < 0 for a reaction r, then P_{r,i} > P′_{r,i} ≥ 0, so x^{P_r} ≤ Cx_i^{P_{r,i}} → 0 as x_i → 0. So there are c′,ϵ > 0 with x_i′(t) ≥ c′ for almost all t with |x(t)−y| < ϵ. Let t_n → ∞, x(t_n) → y. For large n, |x(t)−y| < ϵ on [t_n−ϵ/(2M₁),t_n], so x_i(t_n) ≥ c′ϵ/(2M₁). This contradicts x_i(t_n) → y_i = 0.
*Critical.* If c ∈ ℝ^d_{≥0}∖{0}, c ⊥ S, supp c ⊂ Z, then ⟨c,x(t)⟩ = ⟨c,x(0)⟩ > 0 for all t, but ⟨c,x(t_n)⟩ → ⟨c,y⟩ = 0, a contradiction. ∎

Write x_Z = π_Z(x).

**Lemma 6.** *There are ε₀ ∈ (0,1), T₀ and η′ ∈ (0,1) such that on every time interval in [T₀,∞) on which |x_Z(t)| < ε₀, the function u = x_Z satisfies u′ = Σ_ρκ̃_ρ(t)u^{P_ρ}v_ρ, where (P_ρ,v_ρ) runs through the different reactions of π_Z(𝒩) and κ̃ is measurable with values in [η′,1/η′].*

**Proof.** *Claim: there are ε₀, ζ₀ > 0 and T₀ such that t ≥ T₀ and |x_Z(t)| < ε₀ imply x_j(t) ≥ ζ₀ for all j ∉ Z.* Otherwise there are t_n → ∞ with |x_Z(t_n)| → 0 and min_{j∉Z}x_j(t_n) → 0; a limit point y′ of x(t_n) is in Ω and Z(y′) is strictly larger than Z, a contradiction. For such t, x_Z′ = Σ_rκ_r(t)∏_{j∉Z}x_j^{P_{r,j}}·x_Z^{π_Z(P_r)}π_Z(v_r), and the products over j ∉ Z are in a fixed compact subset of (0,∞), since ζ₀ ≤ x_j ≤ M and P_{r,j} ≥ 0. Reactions with π_Z(v_r) = 0 do not contribute; reactions with the same projection are added. ∎

Let 𝓜 = π_Z(𝒩), S_Z = π_Z(S) (the span of the reaction vectors of 𝓜) and s = dim S_Z. 𝓜 is weakly reversible: a directed cycle of 𝒩 through a reaction with nontrivial projection is mapped to a closed directed walk (after omission of trivial steps), and an arrow on a closed directed walk lies on a directed cycle. By Section 2, 𝓜 is endotactic. Since x_Z(t) ∈ x_Z(0)+S_Z for all t and x_Z(t_n) → 0, we have x_Z(0) ∈ S_Z, so **x_Z(t) ∈ S_Z∩ℝ^Z_{>0} for all t**. We show that lim inf|x_Z(t)| > 0, which contradicts x_Z(t_n) → 0 and proves Theorem 3. By x_Z(t_n) → 0 there is t₀ ≥ T₀ with |x_Z(t₀)| < ε₀.

**Case s = 0.** Then x_Z is constant and positive, a contradiction.

**Case s = 1.** S_Z∩ℝ^Z_{>0} = {ua : u > 0} with a ∈ ℝ^Z_{>0}. By Section 8 for the network 𝓜 and the rates in [η′,1/η′] (finite end point α = 0) there is α₀ > 0 with α₀|a| < ε₀ such that u′ > 0 whenever x_Z = ua, 0 < u ≤ α₀, t ≥ T₀. So u(t) ≥ min(u(t₀),α₀) for t ≥ t₀.

**Case s = 2.** 𝒫_Z = S_Z∩ℝ^Z_{>0} is a positive class of 𝓜, and the origin is a vertex of its closure S_Z∩ℝ^Z_{≥0}, a two-dimensional cone without lines. Let 𝓡(λ) denote the set R_c(λ) of Section 5 for the network 𝓜, the constant η′, the class 𝒫_Z and the vertex c = origin; all constants below are those of this situation. Choose λ ≤ λ₀ so small that C₂λ < ε₀ and x_Z(t₀) ∈ 𝓡(λ) (possible by Lemma 3(ii)). We claim x_Z(t) ∈ 𝓡(λ) for all t ≥ t₀. Otherwise let t₁ be the supremum of the times t with x_Z([t₀,t]) ⊂ 𝓡(λ). There are points x_Z(s_n) ∉ 𝓡(λ), s_n ↓ t₁, and by Lemma 3(ii) |x_Z(s_n)| ≤ C₂λ, so |x_Z(t₁)| ≤ C₂λ < ε₀. So |x_Z| < ε₀ near t₁, where x_Z solves the system of 𝓜 (Lemma 6), and by the local statement at the end of Section 7 it stays in 𝓡(λ) for some time after t₁, a contradiction. As the origin has a positive distance from 𝓡(λ), lim inf|x_Z(t)| > 0.

**Case s ≥ 3.** By Lemma 5 and assumption (C), for every w ∈ ℝ^Z_{>0} the set T_w of complexes of 𝓜 minimizing ⟨w,·⟩ is not a union of linkage classes of 𝓜. Let h(u) = Σ_{i∈Z}(u_ilog u_i−u_i) on ℝ^Z_{≥0} (0 log 0 = 0); h is continuous, h(0) = 0, and h(u) < 0 if 0 ≤ u_i ≤ 1 for all i and u ≠ 0.

**Lemma 7.** *There is ε₁ ∈ (0,ε₀) such that Σ_ρκ̃_ρu^{P_ρ}⟨log u,v_ρ⟩ < 0 for all u ∈ ℝ^Z_{>0} with |u| < ε₁ and all κ̃ ∈ [η′,1/η′]^𝓜, where log u = (log u_i)_i.*

**Proof.** Otherwise there are u(k) → 0 and κ̃(k) such that, with ω(k) = −log u(k) (all coordinates of ω(k) tend to +∞),
 (9.1) Σ_ρκ̃_ρ(k)e^{−⟨ω(k),P_ρ⟩}⟨ω(k),v_ρ⟩ ≤ 0 for all k.
Passing to a subsequence we may assume that for all pairs of complexes Q, Q′ of 𝓜 ⟨ω(k),Q−Q′⟩ converges in [−∞,∞]. Let U be the span of all differences Q−Q′ for which the limit is finite. Then ⟨ω(k),·⟩ is bounded on bounded subsets of U; let w(k) = ω(k)−pr_Uω(k) (orthogonal projection), so ω(k)−w(k) is bounded and w(k) ⊥ U. For large k: all coordinates of w(k) are positive; ⟨w(k),Q−Q′⟩ = 0 if the limit for (Q,Q′) is finite; and ⟨w(k),Q−Q′⟩ > 0 if the limit is +∞. Hence T_{w(k)} is, for large k, a fixed set T: the set of Q such that the limit for (Q,Q′) is not +∞ for any Q′. T is not a union of linkage classes. So some linkage class contains a complex in T and a complex outside T; it is strongly connected (𝓜 is weakly reversible), so there is a reaction ρ₀ with source in T and product P_{ρ₀}+v_{ρ₀} ∉ T. Hence ⟨ω(k),v_{ρ₀}⟩ → +∞.
Let m(k) = min_Q⟨ω(k),Q⟩ over all complexes. For Q ∈ T, ⟨ω(k),Q⟩−m(k) is bounded, say by b. Divide the sum in (9.1) by e^{−m(k)}:
– ρ₀ contributes at least η′e^{−b}⟨ω(k),v_{ρ₀}⟩ → +∞.
– A reaction ρ with source in T and product in T contributes at least −C (⟨ω(k),v_ρ⟩ is bounded). A reaction with source in T and product outside T contributes a positive number for large k.
– Let the source P_ρ be outside T, and D(k) = ⟨ω(k),P_ρ⟩−m(k) → +∞. If ⟨ω(k),v_ρ⟩ < 0, then, because the product P_ρ+v_ρ is a complex, ⟨ω(k),P_ρ+v_ρ⟩ ≥ m(k), so |⟨ω(k),v_ρ⟩| ≤ D(k), and the contribution is at least −(1/η′)D(k)e^{−D(k)} → 0.
So the sum in (9.1) divided by e^{−m(k)} tends to +∞, a contradiction. ∎

Now let |x_Z(t₀)| < ε₁, t₀ ≥ T₀ (possible since x_Z(t_n) → 0), and b₁ = min{−h(u) : u ∈ ℝ^Z_{≥0}, |u| = ε₁} > 0, b₂ = min(b₁,−h(x_Z(t₀))) > 0. While |x_Z| < ε₁, (d/dt)h(x_Z(t)) = ⟨log x_Z,x_Z′⟩ < 0 for almost every t, by Lemmas 6 and 7. We claim −h(x_Z(t)) ≥ b₂ for all t ≥ t₀ with |x_Z(t)| < ε₁. Let (t₁,t] be the maximal interval ending at t, contained in [t₀,t], on which |x_Z| < ε₁. Either it starts at t₀ and −h(x_Z(t)) ≥ −h(x_Z(t₀)) ≥ b₂, or |x_Z(t₁)| = ε₁ and −h(x_Z(t)) ≥ −h(x_Z(t₁)) ≥ b₁ ≥ b₂. Since h(u) → 0 as u → 0, |x_Z(t)| is bounded below by a positive constant for t ≥ t₀. ∎

*Remark.* Condition (C) with constant rates appears in an unrefereed preprint of 2026 (E. Feliu, arXiv:2610.11679) as part of a more general notion. New here are time-dependent rates and that nothing has to be assumed about siphons with dim π_Z(S) ≤ 2. Theorem 3 contains the facet theorem of D. F. Anderson and A. Shiu (SIAM J. Appl. Math. 70 (2010) 1840–1858, Theorem 3.4).

---

## 10. Edge cases and sanity checks

1. *Real exponents.* P_r enters only through (4.1); negative and non-integer exponents are allowed in Theorems 1 and 2. In Theorem 3 P_r ≥ 0 is used (bounded monomials, Lemma 5).
2. *Endotacticity is used with vectors w ∈ ℝ^d*, not only with their restrictions to S: the levels ⟨w,P_r⟩ of sources in different translates of S depend on w itself. The proof uses the specific vectors w(ϱ), 1_{Z_E}.
3. *Corner at infinity with parallel edges* (rec(C) a ray), *classes with one vertex*, *bounded classes*: all are covered by Lemma 1.
4. *Several coordinates vanishing at a vertex* (I₁₂ ≠ ∅) cause the change of the exponents at ϱ_min = 1; this is why the line L₀ has the conormal ℓ^c.
5. *Test against a known non-permanent system.* X → 2X, 2X → 3X is not endotactic; Lemma 2(A) at infinity fails for it, as it must.
6. *Numerical tests* (`code_A/chain_test.py`, output `chain_test.out`; `code_A/siphon_test.py`, output `siphon_test.out`; not part of the proof). For 2000 random endotactic networks (weakly reversible networks with 3–5 species and dim S = 2; endotactic, not weakly reversible networks with 2 species) and the three kinds of corners, the chain was built as in Sections 4 and 5 at an extremely small level, and the worst-case velocity (rates in [0.2,5]) was evaluated at 60 points of each line: no violation. Lemma 7: 300 random networks with (C), 3·10⁵ points near the origin: no violation. In an earlier version of this second test the points were not close enough to the origin (ω_i ≥ 60) and 9 of 5·10⁵ points violated the inequality; in all of them the second smallest level ⟨ω,Q⟩ was only 1 to 3.2 above the smallest one, and the inequality holds at 2ω. So ε₁ in Lemma 7 does depend on the network, as the proof by compactness suggests.

**Order of the constants:** (𝒩,η,𝒫) → Lemma 1 (w, C₀, θ₁) → critical values ϱ_j, ν_j, m_j → σ_i, τ, θ₃ → Λ_c, λ₀, Y₀ → δ̄_E(u) → δ_E(u), Q_u → for given u₀: c, ρ, h, T.

## 11. Match with the sheets

- *N199, verbatim:* "Any weakly reversible mass-action system is persistent." **Proved for dim S ≤ 2 and any number of species, with permanence.** Open for dim S ≥ 3 (outside the criterion of Theorem 3 and the published special classes).
- *N200, verbatim:* "Any endotactic κ-variable mass-action system is persistent." **Proved for dim S ≤ 2.**
- *N201, verbatim:* "Any endotactic κ-variable mass-action system is permanent", with the footnote "Same for power-law." **Proved for dim S ≤ 2, including power-law systems with real exponents.**
- Known before: two species (Craciun–Nazarov–Pantea 2013, Theorems 6.2, 6.4); persistence of *bounded* trajectories for dim S = 2 and lower-endotactic stoichiometric subnetworks (C. Pantea, SIAM J. Math. Anal. 44 (2012) 1636–1673, Theorem 5.1); permanence for strongly endotactic networks (Gopalkrishnan–Miller–Shiu, SIAM J. Appl. Dyn. Syst. 13 (2014) 758–797, Theorem 1.1) and for one linkage class (Boros–Hofbauer, SIAM J. Appl. Dyn. Syst. 19 (2020) 352–365, Theorem 4.2). Several papers credit permanence for dim S = 2 to Pantea's paper; it assumes boundedness explicitly.

## 12. Novelty and credit

*Searches (21–22 December 2026):* arXiv: "endotactic" (20 titles), "weakly reversible" (95), "complex balanced" (148), siphons (30), boundary equilibria (10), toric differential inclusions, new submissions since 1 December; zbMATH: "endotactic" (19), "global attractor conjecture" (21), "persistence conjecture" (9); about 30 web searches, among them "permanence" with two-dimensional stoichiometric subspace. No proof of boundedness or permanence for dim S = 2, d ≥ 3 was found. **Verdict: new as far as we can tell** (Theorem 1 for d ≥ 3; Theorem 2 is an easy consequence of the cited theorem on strongly endotactic networks). The full conjectures are claimed in unrefereed manuscripts listed on the sheets; the proof here is independent of them.

*Credit.* The idea of invariant polygons whose sides are orthogonal to critical directions is due to Craciun, Nazarov and Pantea (two species); near vertices of a two-dimensional class it was used by Pantea. New here: the normal form of Lemma 1, which treats corners at infinity and vertices of classes in ℝ^d in the same way, Lemma 2(B) up to the edges, and Theorem 3 with variable rates.

## 13. What an auditor should attack hardest

1. Lemma 1: comparability constants, in particular at infinity for i ∈ I₂⁺ and in the strip.
2. Lemma 2(B): that T is independent of ϱ and that all reactions in T have ⟨w(ϱ),v_r⟩ > 0 on the whole open interval; the case J′ = [α′,∞).
3. Lemma 3(i): the range of ϱ on the used parts of the lines, including L₀ and i = N.
4. Proposition 5: Q ⊂ 𝒫 and the compactness of E₀(u).
5. Monotonicity of c_j(u) at infinity (Lemma 3(iv)).
6. Section 9, case s = 2: re-entry of x_Z into the region |x_Z| < ε₀.

## 14. Proposed sheet text (LaTeX, for N201; N199 and N200 refer to it)

```latex
\item \emph{Two-dimensional stoichiometric subspaces.} Let $\mathcal N$ be an endotactic network with any number of species, real
exponents and measurable rates $\kappa_r(t)\in[\eta,1/\eta]$. If the stoichiometric subspace $S$ has dimension at most $2$, the system is
permanent on every positive class: every class is exhausted by compact convex polygons that are forward invariant for all admissible rates,
and all trajectories enter one compact subset of the class, uniformly for compact sets of initial points. So the Persistence Conjecture and
the Extended Persistence and Permanence Conjectures hold for $\dim S\le2$.

\emph{Proof in brief.} The class is a polygon, possibly unbounded. Near a vertex, and near infinity, all concentrations are comparable to
monomials $\theta^{w_i(\varrho)}$, where $\theta\to0$ is the level and $\varrho$ the direction of approach. The covector $w(\varrho)|_S$ turns
monotonically from the inward conormal of one edge to that of the next. Finitely many directions are critical (two source monomials cross, or
$w$ has a kink). Near a critical direction use the side with conormal $w(\varrho_j)|_S$; between two critical directions the dominant sources
are fixed, all their reactions point inwards by endotacticity, and one side with an arbitrary intermediate conormal suffices, also up to the
edge. Joining these sides at suitable directions gives a convex chain at each corner. Together with sides parallel to the edges they form a
polygon with inward velocities. A continuous nested family of such polygons gives permanence.
```
Bibliography data used: G. Craciun, F. Nazarov, C. Pantea, SIAM J. Appl. Math. 73 (2013) 305–329; C. Pantea, SIAM J. Math. Anal. 44 (2012) 1636–1673, DOI 10.1137/110840509; M. Gopalkrishnan, E. Miller, A. Shiu, SIAM J. Appl. Dyn. Syst. 13 (2014) 758–797; B. Boros, J. Hofbauer, SIAM J. Appl. Dyn. Syst. 19 (2020) 352–365, DOI 10.1137/19M1248431; D. F. Anderson, A. Shiu, SIAM J. Appl. Math. 70 (2010) 1840–1858, DOI 10.1137/090764098.
