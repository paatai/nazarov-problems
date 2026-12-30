Curated by Paata Ivanisvili

# N131, file O1: blind reconstruction of S1 (Lemma 24), S2 (Theorem 19), S3 (Theorem 21)

Source: only `blind_inputs/n131_O1_blind_statements.md` (md5 9c3c440fde3b3aba62a00ab92ef26169). No level 2 request was needed.

## Table of verdicts

| claim | verdict | level | where |
|---|---|---|---|
| S1 (Lemma 24) | PROVED, exactly as stated | 1 | Part I |
| S2 (Theorem 19), both statements: A_η(Σ,S) ≤ B_j (j ≥ 2) and A(S,Σ) ≤ B_2+(σ_1−σ_2)m(S) | PROVED, exactly as stated | 1 | Part II |
| S3 (Theorem 21), (a) and (b) | PROVED, exactly as stated (reading of the terms: 3.0) | 1 | Part III |

Used as black boxes: (N); (F1) m(G) ≤ |G|/2, (F3), (F4); the pointwise theorem for one interval (S3 only); Theorem 4 of round 3, the exact transplantation (S3 only). Theorem 15 and the Main Theorem are not used. S2 implies Theorem 15 (2.5 below), so Part II is also an independent proof of Theorem 15.

## Main ideas

**S1.** Test function Ψ(X,Y) = (2/π)Re arccos((X−2Y)/c)−ΛRe Y; its positive part is plurisubharmonic on {Re X > 0, Re Y > 0} (Λ ≥ 4/c makes Ψ ≤ 0 on the cut X−2Y ∈ (−∞,−c]). It is ≤ 1 on S, ≤ Ψ_Z on Z, ≤ Ψ_∞ elsewhere; compare the 1/y terms at iy. The bound 1+H/(2γ) is the Poisson integral of Re X.

**S2.** For F ∈ PW_{tΣ} let F_j be its parts and v_j = (1/(2πt))log|F_j|. (1) *Barrier:* U_j = ∫_0^{σ_j}½u_{G_s}ds with sets G_s ⊃ S that grow when s decreases; a point x ∉ S joins at the time s at which ∂_y(P[U_1^s]+P[U_2^s])(x) reaches g(s)+s, where U_j^s = ∫_s^{σ_j}. (2) *Measure:* with θ_s the derivative of the holomorphic completion of u_{G_s}, X = ∫_{σ_2}^{σ_1}θ+2∫_s^{σ_2}θ and Y = ∫_s^{σ_2}θ satisfy the hypotheses of S1 with q = σ_2−s, γ = g(s)+s, so |G_s| ≤ 𝓡(Δ,σ_2−s,g(s)+s)|S|. (3) *Contact argument:* D_t = sup(v_j−U_j) (over F, j, x) is ≤ δ for large t. Inside {x ∈ G_s for all s < σ_j} because v_j is subharmonic; at the other points because all partial sums E_i = F_1+…+F_i (components ordered from left to right) are smaller than the top: in the lower half-plane E_i consists of the left components, in the upper one of F minus the right components, and the two blocks are separated by a gap. (4) Duality of projections transfers the bounds from the parts F_j to the points η ∈ Σ_j.

**S3.** (F) by transplantation with the weight e^{−2πtβ̃}; (H), (N) by comparing the pair at the set T with the larger e(T), which gives A_y(T,T′) ≤ u_T(y)+½e(T); (b) by comparing d(S) and d(Σ).

---

# Part I. S1 (Lemma 24): PROVED (level 1)

Notation: ℍ = upper half-plane, P_z[φ] = Poisson integral of φ at z ∈ ℍ. For a set E of finite measure

  (1.1) πy·P_{iy}[1_E] = ∫_E y²/(y²+x²)dx → |E| (y → ∞).

## 1.1 The function a(w)

Let a(w) = Re arccos w on ℂ∖((−∞,−1]∪[1,∞)) (principal branch: conformal map onto the strip 0 < Re ζ < π, w = cos ζ), a = 0 on [1,∞), a = π on (−∞,−1]. With ζ = θ+iη: w = cosθ coshη − i sinθ sinhη, and every w ∈ ℂ has this form with θ = a(w) ∈ [0,π].

(a1) a is continuous on ℂ, 0 ≤ a ≤ π, harmonic off the two rays; for real w, a(w) = arccos(max{−1,min{1,w}}), a nonincreasing function of w.
(a2) a is subharmonic in ℂ∖(−∞,−1]: it is harmonic there off [1,∞), and on [1,∞) it takes its minimal value 0, so the sub-mean value inequality is trivial there.
(a3) If b ∈ [−1,0] and Re w ≥ b, then a(w) ≤ arccos b. Indeed, let θ = a(w). If θ ≤ π/2, then θ ≤ arccos b. If θ > π/2, then b ≤ Re w = cosθ coshη ≤ cosθ (cosθ < 0), so θ ≤ arccos b.

## 1.2 The test function

Fix c ∈ (Δ,H+2γ] and Λ ≥ max{4/c,(4/π)(c²−Δ²)^{−1/2}} with Ψ_∞ > Ψ_Z (note Ψ_Z ≥ 0). For Re X ≥ 0, Re Y ≥ 0 put

  Ψ(X,Y) = (2/π)a((X−2Y)/c) − Λ Re Y,  Ψ⁺ = max{Ψ,0}.

**Claim 1.** For the functions X(z), Y(z) of the lemma, V(z) = Ψ⁺(X(z),Y(z)) is continuous and subharmonic in ℍ and 0 ≤ V ≤ 2.
*Proof.* Continuity and the bounds are clear. Let W = X−2Y and let O = {z ∈ ℍ : W(z) ∉ (−∞,−c]}, an open set. In O the function a(W/c) is subharmonic by (a2) (a subharmonic function composed with a holomorphic one) and Re Y is harmonic; so Ψ(X,Y) and V are subharmonic in O. If z ∈ ℍ∖O, then W(z) is real and ≤ −c, so 2Re Y = Re X − W ≥ c and Ψ ≤ 2−Λc/2 ≤ 0 because Λ ≥ 4/c; hence V(z) = 0 = min V, and the sub-mean value inequality holds at z trivially. So V satisfies the local sub-mean value inequality at every point. ∎

X and Y have finite nontangential boundary values a.e. (functions with nonnegative real part). As Ψ⁺ is continuous on {Re X ≥ 0, Re Y ≥ 0}, V has the boundary values V* = Ψ⁺(X,Y)|_ℝ a.e., and

  (1.2) V(z) ≤ P_z[V*], z ∈ ℍ:

for η > 0 the bounded continuous subharmonic function V(·+iη) on the closed half-plane satisfies V(z+iη) ≤ P_z[V(·+iη)]; let η → 0 (dominated convergence).

**Claim 2 (boundary estimates, a.e.).** (b1) V* ≤ 1 on ℝ; (b2) V* ≤ Ψ_Z on Z; (b3) V* ≤ Ψ_∞ off S∪Z.
*Proof.* Let p = Re Y ≥ 0.
(b1) Re W = Re X−2p ≥ −2p. If 2p ≤ c, then by (a3) Ψ ≤ φ(p) := (2/π)arccos(−2p/c)−Λp. The function s ↦ arccos(−s) has derivative (1−s²)^{−1/2}, so it is convex on [0,1]; φ is convex on [0,c/2], φ(0) = 1, φ(c/2) = 2−Λc/2 ≤ 0; hence φ ≤ 1. If 2p > c, then Ψ ≤ 2−Λp ≤ 2−Λc/2 ≤ 0.
(b2) On Z ⊂ ℝ∖S the number W is real and W = Re X−2p ≥ H+2γ−2p. By (a1) Ψ ≤ (2/π)arccos(max{−1,min{1,(H+2γ−2p)/c}})−Λp ≤ Ψ_Z.
(b3) Off S∪Z, W is real, p ≥ q and W ≥ H−2p, so Ψ ≤ f(p) := (2/π)arccos(max{−1,min{1,(H−2p)/c}})−Λp. We show f(p) ≤ max{Ψ_∞,0} for p ≥ q. At p = q: H−2q = Δ ∈ [0,c), f(q) = Ψ_∞. For p ∈ [q,H/2] the number w = H−2p runs through [0,Δ] and f′(p) = (4/π)(c²−w²)^{−1/2}−Λ ≤ (4/π)(c²−Δ²)^{−1/2}−Λ ≤ 0, so f ≤ f(q). On [H/2,(H+c)/2] we have w/c ∈ [−1,0], where arccos is convex (its second derivative is −w(1−w²)^{−3/2} ≥ 0), so f is convex there and f ≤ max{f(H/2),f((H+c)/2)}, and f((H+c)/2) = 2−Λ(H+c)/2 ≤ 2−Λc/2 ≤ 0. For p ≥ (H+c)/2, f(p) = 2−Λp ≤ 0. Since Ψ_∞ > Ψ_Z ≥ 0, (b3) follows. ∎

## 1.3 The comparison at infinity

Since Δ ≥ 0, Ψ_∞ ≤ (2/π)arccos 0 = 1. By (1.2) and Claim 2,

  V(iy) ≤ Ψ_∞+(1−Ψ_∞)P_{iy}[1_S]−(Ψ_∞−Ψ_Z)P_{iy}[1_Z].

On the other side V(iy) ≥ Ψ(X(iy),Y(iy)), and Ψ is a smooth function near the point (H,q), because (H−2q)/c = Δ/c ∈ [0,1); so X(iy) = H+O(y^{−2}), Y(iy) = q+O(y^{−2}) give Ψ(X(iy),Y(iy)) = Ψ_∞+O(y^{−2}). Multiply by πy, let y → ∞ and use (1.1): 0 ≤ (1−Ψ_∞)|S|−(Ψ_∞−Ψ_Z)|Z|. Hence

  |S∪Z| = |S|+|Z| ≤ (1+(1−Ψ_∞)/(Ψ_∞−Ψ_Z))|S| = (1−Ψ_Z)/(Ψ_∞−Ψ_Z)·|S|.

Taking the infimum over the admissible (c,Λ) gives the second bound (if there is no admissible pair, the infimum is +∞ and nothing is claimed).

## 1.4 The bound 1+H/(2γ)

Re X ≥ 0 is harmonic, so by the Herglotz representation Re X(z) ≥ P_z[Re X|_ℝ]. As Re X ≥ 0 on S, ≥ H+2γ on Z, ≥ H elsewhere, Re X(iy) ≥ H−H·P_{iy}[1_S]+2γ·P_{iy}[1_Z]. Multiply by πy and let y → ∞: 0 ≥ −H|S|+2γ|Z|. So |S∪Z| ≤ (1+H/(2γ))|S|. ∎

*Remarks.* (1) The proof uses only X(iy) = H+o(1/y), Y(iy) = q+o(1/y). (2) The restriction c ≤ H+2γ is not used; it only restricts the infimum.

---

# Part II. S2 (Theorem 19): PROVED (level 1; uses S1, (F1), (F4), (N); Theorem 15 is not used)

Conventions. Σ_j = [a_j,b_j], σ_j = b_j−a_j, numbered so that σ_1 ≥ … ≥ σ_N; |S| = 1, S ⊂ [−R_S,R_S], S has n components, κ_S = the smallest distance of two components of S (κ_S = 1 if n = 1). g(τ) (τ < σ_2) = the smallest distance of two components of Σ of length > τ, g(τ) = g(0) =: g_* for τ < 0; g is nondecreasing, constant on each [σ_{m+1},σ_m). For F ∈ PW_{tΣ} let F_j be the part of F with F_j^ = F^·1_{tΣ_j}. For a set A and r > 0, A^{(r)} = A+(−r,r). P[φ](z) = P_z[φ], z ∈ ℍ. "y" is always Im z.

**Plan.** Step 1: facts on u_G. Step 2: a decreasing family of open sets G_s (−ε < s < σ_1) is built by a monotone evolution (s runs downwards); S1 bounds |G_s|. Step 3: for U_j = ∫_{−ε}^{σ_j}½u_{G_s}ds one has |F_j(x)| ≤ exp(2πt(U_j(x)+δ))·‖F‖_{L²(ℝ∖S)} for all large t (contact argument). Step 4: from the parts F_j to A_η(Σ,S) (duality) and to A(S,Σ).

## 2.1 Step 1: facts on u_G

G always denotes a bounded open set which is a finite union of intervals with disjoint closures. "Gaps" of G are the components of ℝ∖G (two of them are unbounded).

(G1) u_G(z)−y is bounded and harmonic in ℍ, hence u_G(z) = y+P_z[u_G|_ℝ], and u_G = Im Φ_G with

  θ_G(z) := Φ_G′(z) = 1+(1/π)∫_G u_G(ξ)(ξ−z)^{−2}dξ,  Re θ_G = ∂_yu_G, Im θ_G = ∂_xu_G,  θ_G(iy) = 1+O(y^{−2}),

the O uniform for G ⊂ [−R,R].

(G2) Let ν_G = Re θ_G on ℝ. By symmetry (u_G(z̄) = u_G(z), u_G harmonic near points of G) ν_G = 0 on G; for x ∉ closure(G), θ_G(x) = ν_G(x) = 1+(1/π)∫_Gu_G(ξ)(ξ−x)^{−2}dξ ≥ 1 is real. This formula shows that ν_G is convex on each open gap, and on the unbounded gaps it decreases to 1 at infinity.

(G3) *Let G ⊂ [−R,R] and let all bounded gaps of G have length ≥ κ_1. Then ν_G(x) ≤ C_1(1+d^{−1/2}) for x ∉ closure(G), d = dist(x,G), C_1 = C_1(κ_1,R).*
Proof. By (F1) u_G(z) ≤ |y|+|G|/2 ≤ M := κ_1+R for |y| ≤ κ_1. If (x−ϱ,x+ϱ)∩G = ∅, ϱ ≤ κ_1, then u_G|_{ℍ} extends by odd reflection to a harmonic function in the disc B(x,ϱ), so ν_G(x) ≤ (2/ϱ)sup_{B(x,ϱ)}u_G. For d ≥ κ_1/8 take ϱ = κ_1/8. Let d < κ_1/8 and let α be the end point of G nearest to x, say x = α+d; then (α,α+κ_1)∩G = ∅. In the slit disc B(α,κ_1/2)∖[α,α+κ_1/2) the subharmonic function u_G is ≤ M and it vanishes on the slit. Put ω = ((z−α)/(κ_1/2))^{1/2} (upper half-disc). The harmonic function (2/π)arg((1+ω)/(1−ω)) of the upper half-disc is 1 on the half-circle, 0 on the diameter and ≤ (2/π)·2arcsin|ω| ≤ 2|ω|. So u_G(z) ≤ 2M(2|z−α|/κ_1)^{1/2} there. On B(x,d) ⊂ B(α,2d) this gives u_G ≤ 4M(d/κ_1)^{1/2}, and (x−d,x+d) = (α,α+2d) does not meet G. Hence ν_G(x) ≤ (2/d)·4M(d/κ_1)^{1/2} = 8M(κ_1d)^{−1/2}. ∎

The same estimate (u_G ≤ C|z−e|^{1/2} near an end point e) and interior gradient estimates give |u_G′(x)| ≤ C dist(x,∂G)^{−1/2} on ℝ, so u_G|_ℝ ∈ W^{1,p} for p < 2, θ_G−1 is in the Hardy space H^p(ℍ), 1 < p < 2, and therefore

(G4) Re θ_G(z) = P_z[ν_G] ≥ 0; and ∫_ℝ(ν_G−1)dx = 0 (ν_G−1 is integrable, and πy(Re θ_G(iy)−1) → 0). In particular ∫_{−R}^{R}ν_Gdx ≤ 2R if G ⊂ [−R,R].

(G5) u_G ≤ u_{G′} if G ⊂ G′; u_{(x−d,x+d)}(x) = d; m(G) ≤ |G|/2 (F1).

## 2.2 Step 2: the family G_s

**Order of the constants.** Let ε_0 ≤ 1 satisfy 3ε_0+ε_0^{1/2} ≤ g_*/2 and, if Δ = σ_1−σ_2 > 0, ε_0 < Δ. Fix ε ∈ (0,ε_0). Put
 M_1 = 7(1+2(σ_1+1)/g_*), R = R_S+M_1+1;
 ρ_0 ≤ min{ε/n,κ_S/8}; κ ≤ min{ε/n,κ_S/4}; C_1 = C_1(κ/2,R) from (G3);
 h ≤ ε/8 so small that, with ϑ := h^{1/2}: ϑ(σ_1+1) ≤ min{ε/(2n),ρ_0,κ_S/8}, 2ϑh ≤ κ/2, C_1(h+2(h/ϑ)^{1/2}) ≤ ε/4 (possible since h/ϑ = h^{1/2} → 0).
 S′ = S^{(2ρ_0)}: n components, distances ≥ κ_S/2.

**The evolution.** s_* := σ_2+ε if Δ > 0, s_* := σ_2 = σ_1 if Δ = 0. For s_* < s < σ_1 let G_s = (S′)^{(ϑ(σ_1−s))}, and let O_K = (S′)^{(ϑ(σ_1−s_*))} (= S′ if Δ = 0). Take a grid −ε = s_0 < s_1 < … < s_K = s_* of mesh ≤ h which contains all points σ_m+ε of (−ε,s_*). On (s_{k−1},s_k) the function s ↦ g(s−ε) is a constant g_{(k)}. Put

  T_k = g_{(k)}+s_k−2ε ≥ g_*−3ε > 0.

For k = K,K−1,…,1 do the following. Given are the open set O_k (at most n components, bounded gaps of length ≥ κ/2) and G_s for s > s_k. For x ∉ closure(O_k) let

  L_k(x) = ∫_{s_k}^{σ_1}½(ν_{G_s}(x)−1)ds+∫_{min(s_k,σ_2)}^{σ_2}½(ν_{G_s}(x)−1)ds.

All G_s here are contained in O_k; by (G2) L_k is ≥ 0, continuous and convex on every open gap of O_k, and on the unbounded gaps it is monotone and tends to 0 at infinity. So for every open gap I of O_k the set J = {x ∈ I : L_k(x) < T_k} is an open interval or empty (for the unbounded gaps: an unbounded interval).
 *Update.* If I is bounded and |J| < κ, the whole gap is filled. In the other cases the new gap is closure(J). Let O′_k ⊃ O_k be the open set with these new gaps.
 *Motion.* G_s = (O′_k)^{(ϑ(s_k−s))} for s_{k−1} < s < s_k, O_{k−1} = (O′_k)^{(ϑ(s_k−s_{k−1}))}.
Since 2ϑh ≤ κ/2, the bounded gaps of G_s and of O_{k−1} have length ≥ κ/2. Every component of these sets contains a component of S′, so there are at most n components and at most n−1 bounded gaps at each time.

For x ∈ ℝ put s(x) = sup{s ∈ (−ε,σ_1) : x ∈ G_s}, sup ∅ = −ε. From the definition G_{s′} ⊃ (G_s)^{(ϑ(s−s′))} for s′ < s; so x ∈ G_s for s < s(x), x ∉ G_s for s > s(x), and

  (2.1) |s(x)−s(x′)| ≤ |x−x′|/ϑ (x,x′ ∈ ℝ);  (x−d,x+d) ⊂ G_s with d = ϑ(s(x)−s) if s < s(x).

**Bookkeeping set.** Let S* be the union of O_K, of all sets O_{k−1}∖O′_k (points taken by the motion), of all sets {L_k < T_k} in the filled gaps, and of the finite set of all end points. Each bounded gap is filled at most once, so

  (2.2) |S*| ≤ |S|+4nρ_0+2nϑ(σ_1+ε)+nκ ≤ 1+6ε.

A point x ∈ G_s∖S*, s < s_*, was taken at an update: s(x) = s_k for some k with s_k > s, and

  (2.3) L_k(x) ≥ T_k, k = k(x).

**Lemma 1.** |G_s| ≤ M_1 for all s; hence G_s ⊂ [−R,R].
Proof. By monotonicity let s < s_*. Let X̂ = ∫_s^{σ_1}θ_{G_{s′}}ds′+∫_{min(s,σ_2)}^{σ_2}θ_{G_{s′}}ds′, Ĥ = (σ_1−s)+(σ_2−s)⁺. By (G4) and Fubini ∫_ℝ(Re X̂−Ĥ)dx = 0. Off G_s, Re X̂ ≥ Ĥ, and Re X̂ ≥ 0 everywhere. If x ∈ Z_s := G_s∖S*, then ν_{G_{s′}}(x) = 0 for s′ < s_k = s(x), so by (2.3)
 Re X̂(x) = 2L_k(x)+(σ_1−s_k)+(σ_2−s_k)⁺ ≥ 2g_{(k)}−4ε+2s_k+(σ_1−s_k)+(σ_2−s_k)⁺ ≥ 2g_*−4ε+σ_1+σ_2,
and Ĥ ≤ σ_1+σ_2+2ε (consider s ≤ σ_2 and s > σ_2). So Re X̂−Ĥ ≥ 2g_*−6ε ≥ g_* on Z_s, and 0 ≥ −Ĥ|S*|+g_*|Z_s|. Hence |G_s| ≤ |S*|+|Z_s| ≤ (1+2(σ_1+1)/g_*)·7 = M_1. Each component of G_s contains a point of S′ ⊂ [−R_S−1,R_S+1]. ∎ (The construction itself does not use Lemma 1.)

**The functions U_j.** U_j(x) = ∫_{−ε}^{σ_j}½u_{G_s}(x)ds (x ∈ ℝ), w_j(x) = ∫_{−ε}^{σ_j}½(ν_{G_s}(x)−1)ds. U_j is continuous with support in [−R,R], U_1 ≥ U_2 ≥ … ≥ U_N ≥ 0, and by (G1), (G4)

  (2.4) P[U_j](z)+½(σ_j+ε)y = ∫_{−ε}^{σ_j}½u_{G_s}(z)ds, ∂_yP[U_j](z) = P_z[w_j] (z ∈ ℍ).

w_j is bounded: w_j ≥ −½(σ_j+ε), and as ν_{G_s}(x) = 0 for s < s(x), dist(x,G_s) ≥ ϑ(s−s(x)) for s > s(x) by (2.1), (G3) gives w_j(x) ≤ ½C_1∫_{s(x)}^{σ_1}(1+(ϑ(s−s(x)))^{−1/2})ds < ∞ uniformly in x.

**Lemma 2.** For a.e. x ∈ ℝ with s(x) < σ_2+ε/2: w_1(x)+w_2(x) ≤ g(s(x)−ε/2)−2ε.
Proof. If x ∈ S′ (then s(x) = σ_1), the left side is −½(σ_1+σ_2+2ε) < 0, while g ≥ g_* > 2ε. Let x ∉ closure(S′). For s_{k−1} ≤ s < s_k and x ∉ closure(G_{s′}) for all s′ > s, by (2.1) and (G3)
 ∫_s^{s_k}½(ν_{G_{s′}}(x)−1)(1+1_{s′<σ_2})ds′ ≤ ∫_0^hC_1(1+(ϑb)^{−1/2})db = C_1(h+2(h/ϑ)^{1/2}) ≤ ε/4. (2.5)
Let L_s(x) = ∫_s^{σ_1}½(ν_{G_{s′}}(x)−1)ds′+∫_{min(s,σ_2)}^{σ_2}½(ν_{G_{s′}}(x)−1)ds′, so L_{s_k} = L_k. As ν_{G_{s′}}(x) = 0 for s′ < s(x),
 w_1(x)+w_2(x) = L_{s(x)}(x)−½(s(x)+ε)−½(min{s(x),σ_2}+ε) ≤ L_{s(x)}(x)−s(x)−ε+ε/4, (2.6)
because s(x)−σ_2 < ε/2.
 (A) s_{k−1} < s(x) < s_k. Then x ∉ O′_k, so (a.e.) x lies in a set J of step k: L_k(x) < T_k, and L_{s(x)}(x) ≤ T_k+ε/4 by (2.5). (2.6) gives w_1+w_2 ≤ g_{(k)}+(s_k−s(x))−2ε−ε+ε/2 ≤ g_{(k)}−2ε, and g_{(k)} = g(s(x)−ε) ≤ g(s(x)−ε/2).
 (B) s(x) = s_k with 1 ≤ k < K. Then x ∉ G_s for s > s_k, hence x ∉ O′_{k+1} and (a.e.) L_{k+1}(x) < T_{k+1}, L_k(x) ≤ T_{k+1}+ε/4. As in (A), w_1+w_2 ≤ g_{(k+1)}+(s_{k+1}−s_k)−2ε−ε+ε/2 ≤ g_{(k+1)}−2ε, and g_{(k+1)} = g(s′−ε) with s′ ∈ (s_k,s_{k+1}), s′−ε ≤ s(x)+h−ε ≤ s(x)−ε/2.
 (C) s(x) ≥ s_K = s_*. If Δ > 0, then s(x) ≥ σ_2+ε is excluded. If Δ = 0, then L_K = 0 < T_K and the gaps of O_K = S′ are ≥ κ, so O′_K = S′ and x ∈ closure(S′).
 (D) s(x) = −ε. Then x ∉ O′_1, (a.e.) L_1(x) < T_1, and by (2.5) w_1+w_2 = L_{−ε}(x) ≤ T_1+ε/4 = g_{(1)}+s_1−2ε+ε/4 ≤ g_*−2ε, because s_1 ≤ −ε+h and g_{(1)} = g_* (s_1−ε < 0). ∎

**Lemma 3.** For a.e. s ∈ (−ε,σ_2): |G_s| ≤ 𝓡(Δ_ε,σ_2−s,γ_ε(s))·(1+6ε+2Rε^{1/2}), where Δ_ε = σ_1−s_* (= Δ−ε if Δ > 0, = 0 if Δ = 0) and γ_ε(s) = g(s−ε)+s−2ε−½ε^{1/2} ≥ g_*/2.
Proof. Let s be off the grid, q = σ_2−s, H = Δ_ε+2q,
 X = ∫_{s_*}^{σ_1}θ_{G_{s′}}ds′+2∫_s^{σ_2}θ_{G_{s′}}ds′, Y = ∫_s^{σ_2}θ_{G_{s′}}ds′.
By (G1), (G4), X and Y are holomorphic in ℍ with nonnegative real parts, X(iy) = H+O(y^{−2}), Y(iy) = q+O(y^{−2}); their real parts have the boundary values given by the same integrals of ν_{G_{s′}}. X−2Y = ∫_{s_*}^{σ_1}θ_{G_{s′}}ds′ is real at every x ∉ closure(O_K), because G_{s′} ⊂ O_K for s′ > s_* (G2). So it is real a.e. on ℝ∖S*.
Let ξ(x) = ∫_{σ_2}^{s_*}ν_{G_{s′}}(x)ds′ and Ξ = {x ∈ [−R,R] : ξ(x) ≥ ε^{1/2}}. By (G4) ∫_{−R}^Rξdx ≤ 2Rε, so |Ξ| ≤ 2Rε^{1/2}. Put S** = S*∪Ξ, Z = G_s∖S**. Off S**∪Z we are off G_s, so ν_{G_{s′}} ≥ 1 for s′ > s and Re X ≥ H, Re Y ≥ q. Let x ∈ Z, s(x) = s_k > s as in (2.3). Since ν_{G_{s′}}(x) = 0 for s′ < s_k, one checks for s_k ≤ σ_2 and for s_k > σ_2 separately that
 ∫_{s_k}^{σ_1}ν_{G_{s′}}(x)ds′+∫_{min(s_k,σ_2)}^{σ_2}ν_{G_{s′}}(x)ds′ ≤ Re X(x)+ξ(x) (equality in the first case).
The left side is 2L_k(x)+(σ_1−s_k)+(σ_2−s_k)⁺ ≥ 2g_{(k)}−4ε+σ_1+σ_2 as in Lemma 1. Moreover H ≤ σ_1+σ_2−2s, and g_{(k)} = g(s′−ε) ≥ g(s−ε) for s′ ∈ (max{s,s_{k−1}},s_k). Hence Re X(x) ≥ H+2(g(s−ε)+s−2ε−½ε^{1/2}) = H+2γ_ε(s). By the choice of ε_0, γ_ε(s) ≥ g_*−3ε−½ε^{1/2} ≥ g_*/2 > 0. So S1 applies to X, Y, S**, Z: |G_s| ≤ |S**∪Z| ≤ 𝓡(Δ_ε,q,γ_ε(s))|S**|, and |S**| ≤ 1+6ε+2Rε^{1/2} by (2.2). ∎

## 2.3 Step 3: the contact argument

**Proposition 4.** Let ε and the family G_s be fixed as in 2.2. For every δ ∈ (0,1) there is t_0 such that for t ≥ t_0, all F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|² ≤ 1, all j and all x ∈ ℝ: |F_j(x)| ≤ exp(2πt(U_j(x)+δ)).

*Proof.* Let v_j = (1/(2πt))log|F_j|, a subharmonic function in ℂ.

**(a) A priori bound.** By (N) ‖F‖_2² ≤ c_0^{−1}e^{C_0t|Σ|}, and |F_j(x)| ≤ (tσ_j)^{1/2}‖F‖_2. So D_t := sup_{F,j,x}(v_j(x)−U_j(x)) ≤ C_2 for all t ≥ 1 with C_2 independent of t. Suppose that D := D_t > δ; we derive a contradiction for all large t. All constants below are independent of t, F, x_0 and D ∈ (δ,C_2]. By definition v_l ≤ U_l+D on ℝ for all l. As F_l(z)e(−ta_lz) ∈ H²(ℍ) and F_l(z)e(−tb_lz) ∈ H²(lower half-plane), Jensen's inequality for H² gives

  (2.7) v_l(z) ≤ P[U_l](z)+D−a_ly, v_l(z̄) ≤ P[U_l](z)+D+b_ly (z ∈ ℍ).

**(b) Interior points.** *If (x_0−ϱ,x_0+ϱ) ⊂ G_s for all s ∈ (−ε,σ_j), then v_j(x_0) ≤ U_j(x_0)+D−(ε/π)ϱ.* Indeed ∫_{−ε}^{σ_j}½u_{G_s}(z)ds is harmonic in B(x_0,ϱ) and even in y, so its mean over the half-circle z = x_0+ϱ′e^{iθ}, 0 < θ < π, ϱ′ < ϱ, is U_j(x_0). With (2.7) and (2.4)
 2v_j(x_0) ≤ (1/π)∫_0^π(v_j(z)+v_j(z̄))dθ ≤ 2D+(1/π)∫_0^π(2P[U_j](z)+σ_jy)dθ = 2D+2U_j(x_0)−(ε/π)∫_0^πϱ′sinθdθ = 2D+2U_j(x_0)−(2ε/π)ϱ′.
Let ϱ′ → ϱ. If dist(x_0,S) < ρ_0, this applies with ϱ = ρ_0 and all j, since (x_0−ρ_0,x_0+ρ_0) ⊂ S′ ⊂ G_s.

**(c) Claim.** *There are c_5 > 0 and λ_t → 0 (t → ∞) such that for dist(x_0,S) ≥ ρ_0*

  (2.8) v_l(x_0) ≤ U_1(x_0)+D−c_5+λ_t for all l.

**(d) The claim implies the proposition.** Let t be so large that λ_t ≤ c_5/4, and let F, j, x_0 satisfy v_j(x_0) ≥ U_j(x_0)+D−κ′, where κ′ > 0 is smaller than c_5/4, (ε/π)ρ_0 and (ε/π)ϑc_5/R. By (b) dist(x_0,S) ≥ ρ_0. By (2.8) U_1(x_0)−U_j(x_0) ≥ 3c_5/4−κ′ ≥ c_5/2. Since U_1(x_0)−U_j(x_0) = ∫_{σ_j}^{σ_1}½u_{G_s}(x_0)ds, u_{G_s}(x_0) = 0 for s > s(x_0) and u_{G_s} ≤ |G_s|/2 ≤ R, we get s(x_0)−σ_j ≥ c_5/R. By (2.1) (x_0−ϱ,x_0+ϱ) ⊂ G_s for all s < σ_j with ϱ = ϑc_5/R, and (b) gives v_j(x_0) ≤ U_j(x_0)+D−(ε/π)ϱ, a contradiction. So D_t ≤ δ for t ≥ t_0.

**(e) Proof of the claim: preparations.** Let dist(x_0,S) ≥ ρ_0. Let ω(r) be the modulus of continuity of the functions P[U_j] on the closed half-plane (U_j ∈ C_c(ℝ)); A_* = max of all |a_l|,|b_l|; g_max = the largest distance of two components of Σ; c_3 = ϑε²/64; c_4 = ½min{c_3,δ}.

*F is small near x_0.* For z ∈ ℍ, |z−x_0| ≤ r ≤ ρ_0/2, the function f = (1/(2πt))log⁺|F| satisfies at z and at z̄

  (2.9) f ≤ C_3r+(1/(4πt))log(1+1/(πy)).

Let B⁺ = B(x_0,ρ_0)∩ℍ, I = (x_0−ρ_0,x_0+ρ_0) ⊂ ℝ∖S, ω_z = harmonic measure of B⁺. By (2.7) f ≤ C := max U_1+C_2+A_*ρ_0+log N in B⁺. On I the density of ω_z is ≤ (1/π)y/((x−ξ)²+y²) ≤ 1/(πy), and the half-circle has ω_z-measure (2/π)arctan(2Im w/(1−|w|²)) ≤ 2y/ρ_0, w = (z−x_0)/ρ_0, |w| ≤ ½. log⁺|F| is subharmonic, and by Jensen's inequality for the concave function log(1+·) and the measure ω_z|_I of mass ≤ 1, ∫_Ilog⁺|F|dω_z ≤ ½log(1+∫_I|F|²dω_z) ≤ ½log(1+1/(πy)). This gives (2.9) with C_3 = 2C/ρ_0; the same for z̄.

*Choice of r.* r ≤ min{ρ_0/2,ϑε/4} with 2ω(r) ≤ c_3/2, ω(r)+A_*r+C_3r ≤ δ/2, 2ω(r)+g_maxr ≤ c_4. Let c_5 = ½min{c_4,(4ε/π)r}.

**(f) Cuts.** Order the components of Σ from left to right and let 1 ≤ i ≤ N−1; 𝓛 = the set of the first i components, 𝓡 = the others, E_i = Σ_{k∈𝓛}F_k, e_i = (1/(2πt))log|E_i|. In the lower half-plane we use E_i = Σ_{k∈𝓛}F_k, in the upper one E_i = F−Σ_{l∈𝓡}F_l. By (2.7), for z = x_0+re^{iθ}, 0 < θ < π, y = r sinθ,
 e_i(z̄) ≤ D+max_{k∈𝓛}(P[U_k](z)+b_ky)+(log N)/(2πt),
 e_i(z) ≤ max{D+max_{l∈𝓡}(P[U_l](z)−a_ly), f(z)}+(log N)/(2πt).
So e_i(z)+e_i(z̄) ≤ max{2D+M(z), D+f(z)+max_k(P[U_k](z)+b_ky)}+(log N)/(πt), where M(z) = max{P[U_k](z)+P[U_l](z)−g_{kl}y : k ∈ 𝓛, l ∈ 𝓡} and g_{kl} = a_l−b_k > 0 is the distance of Σ_k and Σ_l.
 *The second entry* is ≤ D+U_1(x_0)+ω(r)+A_*r+C_3r+(1/(4πt))log(1+1/(πy)) ≤ 2D+2U_1(x_0)−δ/2+(1/(4πt))log(1+1/(πy)), because D+U_1(x_0) ≥ δ.
 *The first entry, pairs with min(σ_k,σ_l) ≤ s(x_0)−ε/4.* Let l′ be the shorter one. By (2.1) and (G5) u_{G_s}(x_0) ≥ ϑ(s(x_0)−s) for s < s(x_0), so U_1(x_0)−U_{l′}(x_0) ≥ ½∫_{s(x_0)−ε/4}^{s(x_0)}ϑ(s(x_0)−s)ds = c_3, and P[U_k](z)+P[U_l](z)−g_{kl}y ≤ 2U_1(x_0)−c_3+2ω(r) ≤ 2U_1(x_0)−c_4.
 *Pairs with min(σ_k,σ_l) > s(x_0)−ε/4.* Then s(x_0)−ε/4 < σ_2 and g_{kl} ≥ g° := g(s(x_0)−ε/4) by the definition of g. One of k, l is ≥ 2 in the numbering by length, so P[U_k]+P[U_l] ≤ P[U_1]+P[U_2], and the expression is ≤ f_1(z) := P[U_1](z)+P[U_2](z)−g°y.
Altogether, with λ_t(θ) = (log N)/(πt)+(1/(4πt))log(1+1/(πr sinθ)),

  (2.10) e_i(z)+e_i(z̄) ≤ 2D+max{f_1(z), 2U_1(x_0)−c_4}+λ_t(θ),

where f_1 has to be omitted if s(x_0)−ε/4 ≥ σ_2.

**(g) Mean values.** If f_1 is omitted, the mean of the maximum in (2.10) over 0 < θ < π is 2U_1(x_0)−c_4. Let s(x_0)−ε/4 < σ_2 and f_2 = f_1+U_1(x_0)−U_2(x_0) ≥ f_1. On the half-circle f_2 ≥ 2U_1(x_0)−2ω(r)−g_maxr ≥ 2U_1(x_0)−c_4, so max{f_1,2U_1(x_0)−c_4} ≤ f_2. The function Φ(x+iy) = P[U_1+U_2](x+i|y|)−g°|y| is continuous in ℂ, and by (2.4) its distributional Laplacian is the measure μ = 2(w_1+w_2−g°)dx on ℝ. For |x−x_0| < r ≤ ϑε/4 (2.1) gives s(x) < s(x_0)+ε/4 < σ_2+ε/2, so by Lemma 2 for a.e. such x
 w_1(x)+w_2(x) ≤ g(s(x)−ε/2)−2ε ≤ g(s(x_0)−ε/4)−2ε = g°−2ε.
The mean of Φ over |z−x_0| = r is Φ(x_0)+(1/2π)∫_0^rμ(B(x_0,ϱ))dϱ/ϱ ≤ U_1(x_0)+U_2(x_0)−(1/2π)∫_0^r4ε·2dϱ = U_1(x_0)+U_2(x_0)−(4ε/π)r. So the mean of f_2 is ≤ 2U_1(x_0)−(4ε/π)r.
In both cases, by the sub-mean value property of e_i,
 2e_i(x_0) ≤ (1/π)∫_0^π(e_i(z)+e_i(z̄))dθ ≤ 2D+2U_1(x_0)−2c_5+λ̄_t, λ̄_t = (1/π)∫_0^πλ_t(θ)dθ → 0,
i.e. e_i(x_0) ≤ D+U_1(x_0)−c_5+λ̄_t for 1 ≤ i ≤ N−1. For i = N, E_N = F and by (2.9) (mean over the circle) e_N(x_0) ≤ C_3r+λ̄_t ≤ δ/2+λ̄_t ≤ D+U_1(x_0)−c_5+λ̄_t, since D > δ and c_5 ≤ c_4/2 ≤ δ/4. The part of F belonging to the i-th component from the left is E_i−E_{i−1} (E_0 = 0). So (2.8) holds with λ_t = λ̄_t+(log 2)/(2πt). ∎

## 2.4 Step 4: conclusion of S2

**(a) L²-norms of the parts.** *For F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|² ≤ 1 and t ≥ t_0(δ): ‖F_j‖_2² ≤ C exp(2πt(2max U_j+3δ)).*
Proof. Let m = ⌈tg_*⌉, a = tg_*/(2m) ∈ [¼,½] (t ≥ 1/g_*), and let φ_j be the function with φ_j^ = 1_{I_j} * β^{*m}, where I_j = tΣ_j+[−tg_*/2,tg_*/2] and β = (2a)^{−1}1_{[−a,a]}. β^{*m} is a probability density on [−tg_*/2,tg_*/2], so φ_j^ = 1 on tΣ_j and = 0 a.e. on tΣ_i, i ≠ j; hence F_j = F*φ_j. Moreover |φ_j(x)| ≤ min{|I_j|,1/(π|x|)}·|sin(2πax)/(2πax)|^m and 2πa ≥ π/2 > 1. So ‖φ_j‖_1 ≤ C(1+log t), and |φ_j(x)| ≤ |x|^{−1−tg_*} for |x| ≥ 1. Choose R_1 > 1 with g_*log R_1 ≥ C_0|Σ| and let |x| > R_2 := R_S+R_1. As F = 1_{ℝ∖S}F+1_SF,
 ‖F_j‖_{L²(|x|>R_2)} ≤ ‖φ_j‖_1+‖F‖_2∫_{|x|>R_1}|φ_j|dx ≤ C(1+log t)+c_0^{−1/2}e^{C_0t|Σ|/2}·2R_1^{−tg_*}/(tg_*) ≤ C′(1+log t).
On |x| ≤ R_2 Proposition 4 gives ∫|F_j|² ≤ 2R_2exp(4πt(max U_j+δ)). ∎

**(b) Duality.** *Let P, Q, Q_j be orthogonal projections in a Hilbert space, ‖PQ‖ < 1, Q_jQ = Q_j. If ‖Q_jF‖² ≤ K‖(1−P)F‖² for all F ∈ Ran Q, then ‖Q_jf‖² ≤ K‖(1−Q)f‖² for all f ∈ Ran P.*
Proof. T = Q−QPQ is positive and invertible on Ran Q, ⟨TF,F⟩ = ‖(1−P)F‖². Let f ∈ Ran P, e = Q_jf, F = T^{−1}e ∈ Ran Q. Then ‖(1−P)F‖² = ⟨e,F⟩ = ⟨e,Q_jF⟩ ≤ ‖e‖K^{1/2}‖(1−P)F‖, so ‖(1−P)F‖ ≤ K^{1/2}‖e‖. And ‖e‖² = ⟨f,e⟩ = ⟨f,F−QPF⟩ = ⟨f,PF−QPF⟩ = ⟨(1−Q)f,(1−Q)PF⟩ = −⟨(1−Q)f,(1−Q)(1−P)F⟩ ≤ ‖(1−Q)f‖K^{1/2}‖e‖. ∎
With P = multiplication by 1_S and Q, Q_j = the Fourier projections onto tΣ, tΣ_j (‖PQ‖ < 1 by (N)), (a) gives for f ∈ L²(S), t ≥ t_0(δ):

  (2.11) ∫_{tΣ_j}|f^|² ≤ K_j∫_{ℝ∖tΣ}|f^|², K_j = C exp(2πt(2max U_j+3δ)).

**(c) From (2.11) to points of tΣ_j.** *For f ∈ L²(S) with ∫_{ℝ∖tΣ}|f^|² = 1 and x_0 ∈ tΣ_j: |f^(x_0)|² ≤ C(1+K_j), C independent of t ≥ 1 and x_0.*
Proof. G = f^ is entire and in PW_{[−R_S,R_S]}, so log|G(x+iy)|² ≤ P_{x+i|y|}[log|G|²]+4πR_S|y|. Taking the mean over the discs' ring ½ < |z−x_0| < 1 (mean over the circle of radius r, then over r ∈ (½,1)),
 log|G(x_0)|² ≤ ∫_ℝlog(1+|G(x)|²)k(x−x_0)dx+C, ∫k = 1, 0 ≤ k(x) ≤ C_4/(1+x²).
On E_0 = (ℝ∖tΣ)∪tΣ_j, by Jensen, ∫_{E_0}log(1+|G|²)k ≤ log(1+C_4∫_{E_0}|G|²) ≤ log(1+C_4(1+K_j)). On E_1 = tΣ∖tΣ_j we have |x−x_0| ≥ tg_*, so the k-mass μ_1 of E_1 is ≤ 2C_4/(tg_*), and ∫_{E_1}|G|² ≤ c_0^{−1}e^{C_0t|Σ|} by (N) (δ(S,tΣ) = 1−‖PQ‖² is symmetric in the two projections). Hence ∫_{E_1}log(1+|G|²)k ≤ μ_1log(1+μ_1^{−1}C_4c_0^{−1}e^{C_0t|Σ|}) ≤ C, because m ↦ m log(1+a/m) is increasing. ∎

**(d) The exponents.** Let F ∈ PW_{tS}. Then F(x) = f^(tx) with f^(u) := F(u/t), and f is supported in −S. The set −S is also a finite union of measure 1, so everything above may be applied to −S instead of S. With ∫_{ℝ∖Σ}|F|²dx = t^{−1}∫_{ℝ∖tΣ}|f^|²du, (c) gives for η ∈ Σ_j, t ≥ t_0: |F(η)|² ≤ Ct(1+K_j)∫_{ℝ∖Σ}|F|². For 1 ≤ t ≤ t_0 a bound of this form with a constant follows from (N). Since δ > 0 is arbitrary,

  (2.12) A_η(Σ,S) ≤ 2max U_j for η ∈ Σ_j (for every ε ∈ (0,ε_0)).

Also ‖F‖² = Σ_j‖F_j‖² and U_1 ≥ U_j, so by (a) A(S,Σ) ≤ 2max U_1.

**Lemma 5 (upper semicontinuity of 𝓡).** If Δ_i,q_i ≥ 0, γ_i > 0 and (Δ_i,q_i,γ_i) → (Δ,q,γ), γ > 0, then limsup 𝓡(Δ_i,q_i,γ_i) ≤ 𝓡(Δ,q,γ).
Proof. H_i = Δ_i+2q_i → H, and 1+H/(2γ) is continuous. Let (c,Λ) be admissible for (Δ,q,γ) with Ψ_∞ > Ψ_Z. Put c_i = min{c,H_i+2γ_i} → c (c ≤ H+2γ); c_i > Δ_i for large i. Put Λ_i = max{Λ,4/c_i,(4/π)(c_i²−Δ_i²)^{−1/2}} → Λ. Then (c_i,Λ_i) is admissible for (Δ_i,q_i,γ_i) and Ψ_∞^{(i)} → Ψ_∞. The functions φ_i(p) = (2/π)arccos(max{−1,min{1,(H_i+2γ_i−2p)/c_i}})−Λ_ip converge uniformly on bounded sets of p ≥ 0 and are ≤ 2−Λ_ip ≤ 0 for p ≥ 2/Λ_i, so Ψ_Z^{(i)} → Ψ_Z. Hence limsup 𝓡(Δ_i,q_i,γ_i) ≤ (1−Ψ_Z)/(Ψ_∞−Ψ_Z). Take the infimum. ∎ (In particular s ↦ 𝓡(Δ,σ_2−s,g(s)+s) is upper semicontinuous on each [σ_{m+1},σ_m), hence Borel, and it is ≤ 1+σ_1/g_*.)

**(e) End of the proof of S2.** By (F1), Lemma 1 and Lemma 3, for j ≥ 2 and x ∈ ℝ
 2U_j(x) = ∫_{−ε}^{σ_j}u_{G_s}(x)ds ≤ ½∫_{−ε}^{σ_j}|G_s|ds ≤ ½εM_1+½(1+6ε+2Rε^{1/2})∫_0^{σ_j}𝓡(Δ_ε,σ_2−s,γ_ε(s))ds.
M_1 and R do not depend on ε. Let ε → 0. For s ∈ (0,σ_2), s ≠ σ_m for all m, we have g(s−ε) = g(s) for small ε, so γ_ε(s) → g(s)+s, and Δ_ε → Δ. The integrands are ≤ 1+2σ_1/g_* (first entry of the minimum, γ_ε ≥ g_*/2). By Fatou's lemma and Lemma 5
 limsup_{ε→0} 2max U_j ≤ ½∫_0^{σ_j}𝓡(Δ,σ_2−s,g(s)+s)ds = B_j.
With (2.12): **A_η(Σ,S) ≤ B_j for η in the j-th longest component, j ≥ 2.**
For j = 1: for s_* < s < σ_1 we have G_s ⊂ S^{(3ρ_0)}, and s_*−σ_2 ≤ ε, so
 2U_1(x) ≤ ½εM_1+½∫_0^{σ_2}|G_s|ds+½εM_1+(σ_1−s_*)m(S^{(3ρ_0)}).
As ε → 0 also ρ_0 → 0, and m(S^{(3ρ_0)}) → m(S) by (F4). Hence limsup 2max U_1 ≤ B_2+(σ_1−σ_2)m(S), and by the last line of (d) **A(S,Σ) ≤ B_2+(σ_1−σ_2)m(S).** ∎

*Remark (what the proof gives in addition).* For every ε the bound is pointwise: |F_j(x)|² ≤ exp(2πt(∫_{−ε}^{σ_j}u_{G_s}(x)ds+2δ))∫_{ℝ∖S}|F|², t ≥ t_0; and for |S| ≠ 1 the bounds are multiplied by |S|.

## 2.5 Remarks on S2

(1) *Theorem 15 is a corollary.* For τ ∈ [σ_{m+1},σ_m) (2 ≤ m ≤ N) g(τ) = g_m, H = σ_1+σ_2−2τ, γ = g_m+τ, and the first entry of 𝓡 is 1+H/(2γ) = (g_m+s̄)/(g_m+τ) ≤ (g_m+s̄)/(g_m+σ_{m+1}). So 2B_2 = ∫_0^{σ_2}𝓡dτ ≤ Σ_{m=2}^N(σ_m−σ_{m+1})(g_m+s̄)/(g_m+σ_{m+1}), and S2 gives Theorem 15.
(2) *Order of the choices in Part II:* S, Σ → ε_0 → ε → (M_1, R, independent of ε) → ρ_0, κ → C_1(κ/2,R) → h, ϑ = h^{1/2} (now G_s, U_j are fixed) → δ → C_2, C_3, r, c_5 → κ′ → t_0. At the end δ → 0 for fixed ε, then ε → 0.
(3) *Why the time is delayed by ε (g(s−ε) instead of g(s), start at σ_2+ε).* When a new component enters at s = σ_m, the admissible gap drops and points with a too large normal derivative join at once. Because they join already at s = σ_m+ε, one has U_1−U_m ≥ const > 0 at these points, and pairs containing the m-th component are not critical there. This is the reason why only g(τ), the gap between components longer than τ, enters.
(4) *Numerical check (S an interval, where A_η(Σ,S) should be the Martin function u_Σ(η)).* 60 random Σ with 2–5 components: (height n_j of Σ)/(2max U_j) ≤ 0.9984 for all j; 25 random Σ, 4 values of s each: |G_s|/𝓡 ≤ 0.979. No violation. (Only a sanity test, it is not used in the proof; programs: `n131_O1_blind_code/`.)

---

# Part III. S3 (Theorem 21): PROVED (level 1; uses Theorem 4 of round 3, the theorem for one interval, (F1), (F3))

## 3.0 Conventions

T, T′, … are finite unions of disjoint bounded closed intervals of measure 1; K_i are the components of T.
* "Monotone on both sides of 0" in Theorem 4 of round 3 means: ϱ is nonincreasing on (−∞,0] and nondecreasing on [0,∞) (as for ϱ = 1_{ℝ∖Σ}, 0 ∈ Σ an interval).
* A_y(T,T′) ≥ 0 always, i.e. A_y(T,T′) ≤ B implies B ≥ 0: for F(x) = ∫_{tT′}e((x−y)ξ)dξ we have |F(y)|² = t², ∫|F|² = t. So universal bounds β_i are ≥ 0. (β_i = +∞ is allowed where no bound is known.)
* For a hull B of consecutive components of T and a bounded function ℓ ≥ 0 on T∖B, ℓ̃ is the function on ℝ∖B with ℓ̃(y) = sup{ℓ(y′) : y′ ∈ T∖B, y′ ≥ y} to the right of B and ℓ̃(y) = sup{ℓ(y′) : y′ ∈ T∖B, y′ ≤ y} to the left of B (sup ∅ = 0). It is the smallest majorant of ℓ (extended by 0 to ℝ∖(T∪B)) which is monotone (nonincreasing) away from B. On the two gaps of T next to B it is constant.
* e(T) and h(T) are minima over a finite set 𝒜(T) of admissible pairs (κ,β), κ > 0, with (|hull T|,0) ∈ 𝒜(T). This pair is admissible: A_x(T′,T) ≤ A_x(T′,hull T) ≤ |hull T|u_{T′}(x) (monotonicity and the pointwise theorem for one interval). As |hull T| ≥ 1, the minimum defining e(T) is over a nonempty set.

## 3.1 Weighted transplantation

**Lemma 6.** Let B be a hull of consecutive components of T, let ℓ ≥ 0 be continuous and bounded on each component of T∖B, and let A_y(T,T′) ≤ ℓ(y) for y ∈ T∖B. Then A_x(T,T′) ≤ u_B(x)+E_xℓ̃(X_τ) for x ∈ T∩B (exit from B), with constants independent of x.

Proof. Let ε > 0. There is C_ε with |F(y)|² ≤ C_εe^{2πt(ℓ(y)+ε)}N², N² := ∫_{ℝ∖T}|F|², for y ∈ T∖B, t ≥ 1, F ∈ PW_{tT′}. Put ϱ = 0 on B and ϱ(y) = e^{−2πt(ℓ̃(y)+ε)} on ℝ∖B. Then ϱ ≤ 1, and ϱ|F|² ≤ C_εN² on T∖B, so

  (3.1) ∫|F|²ϱ ≤ (1+C_ε)N².

Let x ∈ B. The weight ϱ(x+·) is nonincreasing on (−∞,0] and nondecreasing on [0,∞). The function y ↦ F(x+y) is f^(y) with f ∈ L²(−tT′), |−tT′| = t. By Theorem 4 of round 3, applied with the interval J = [−t/2,t/2],

  (3.2) |F(x)|² ≤ K∫|F|²ϱ, K = sup{|Q(x)|² : Q ∈ PW_J, ∫|Q|²ϱ ≤ 1}.

*Bound for K.* Let Q ∈ PW_J, ∫|Q|²ϱ ≤ 1, V = log|Q|². V is subharmonic and V ≤ C_Q+2πt|Im z|. Let ω_z be the harmonic measure of D_B = ℂ∖(ℝ∖B). (F3), applied with φ = max{V,−M} and M → ∞, gives V(z) ≤ ∫_{ℝ∖B}Vdω_z+2πtu_B(z), z ∈ D_B. Let η ∈ (0,1), and let ω̄ and p̄ be the mean of ω_z over z ∈ B(x,η) (area mean) and its density on ℝ∖B. The sub-mean value property of V gives
 V(x) ≤ ∫_{ℝ∖B}Vdω̄+2πt·mean_{B(x,η)}u_B.
By Jensen's inequality ∫Vdω̄ = ∫log(|Q|²ϱ/p̄)dω̄+∫log p̄dω̄+∫(−log ϱ)dω̄ ≤ log∫|Q|²ϱ+∫p̄log p̄+2πt(mean_{z∈B(x,η)}E_zℓ̃+ε), and ∫p̄log p̄ = 2∫log(p̄^{1/2})dω̄ ≤ 2log∫p̄^{3/2}. Hence

  (3.3) K ≤ (∫p̄^{3/2})²·exp(2πt(mean_{z∈B(x,η)}(u_B(z)+E_zℓ̃)+ε)).
*The density p̄.* Let B = [−b,b] (translation). For s ∈ (−b,b) the harmonic measure of D_B at s has the density p_s(y′) = (1/π)(b²−s²)^{1/2}(y′²−b²)^{−1/2}|y′−s|^{−1}, |y′| > b. For Im z ≠ 0 the harmonic measure on ℝ∖B is the first exit from the half-plane followed by the exit from B: p_z(y′) = 𝖯_z(y′)+∫_B𝖯_z(s)p_s(y′)ds with the Poisson kernel 𝖯_z(s) = (1/π)|y|/((x_z−s)²+y²) ≤ (1/π)/|z−s|. The area mean of 𝖯_z(s) over z ∈ B(x,η) is ≤ C_η/(1+s²), uniformly for x ∈ B, because 1/|z−s| is locally integrable in the plane. And ∫_{−b}^bp_s(y′)ds ≤ (1/π)(y′²−b²)^{−1/2}∫_{−b}^b(b²−s²)^{1/2}/(|y′|−s)ds ≤ C_b(|y′|−b)^{−1/2}(1+|y′|)^{−3/2} (the last integral is ≤ πb and is O(1/|y′|)). So p̄ ≤ C_η/(1+y′²)+C_ηC_b(|y′|−b)^{−1/2}(1+|y′|)^{−3/2}, and ∫p̄^{3/2} ≤ C(η,b), uniformly in x ∈ B.
*Continuity.* ℓ̃ is constant on the two gaps next to B, so z ↦ E_zℓ̃ (:= ℓ̃ on ℝ∖B) is continuous in a neighbourhood of the compact interval B in ℂ, and so is u_B. Choose η such that the mean in (3.3) is ≤ u_B(x)+E_xℓ̃+ε for all x ∈ B. Then (3.1)–(3.3) give |F(x)|² ≤ Ce^{2πt(u_B(x)+E_xℓ̃+2ε)}N² for all x ∈ T∩B, t ≥ 1, F ∈ PW_{tT′}, C independent of x. ∎

## 3.2 Three observations

**(O1)** If T is an interval, T is good: A(T,T′) = A(T′,T) ≤ |T|m(T′) ≤ ½.

**(O2)** (F) implies that T is good. Let |T′| = 1. Lemma 6 with ℓ = β_i on K_i ⊂ T∖B gives A_x(T,T′) ≤ u_B(x)+E_xβ̃ ≤ ½ for x ∈ T∩B, and A_y(T,T′) ≤ β_i ≤ ½ for y ∈ K_i ⊂ T∖B. So A(T,T′) ≤ ½.

**(O3)** For y ∈ T: A_y(T,T′) ≤ u_T(y)+½e(T′). Indeed let (κ,β) ∈ 𝒜(T′), κ ≥ 1, be a pair with e(T′) = κ−1+2β. Admissibility for T′ says A_y(T,T′) ≤ κu_T(y)+β (the roles: T is the set, T′ the spectrum), and κu_T(y)+β = u_T(y)+(κ−1)u_T(y)+β ≤ u_T(y)+½(κ−1)+β, since u_T ≤ m(T) ≤ ½.

## 3.3 Proof of (a)

Let (S,Σ) be a pair. Since A(λS,μΣ) = λμA(S,Σ), we may assume |S| = |Σ| = 1; we have to show A(S,Σ) ≤ ½. If one of S, Σ is an interval or satisfies (F), then it is good by (O1), (O2), and A(S,Σ) = A(Σ,S) ≤ ½. Otherwise both satisfy (H) or (N). By the symmetry of A let T be the one with the larger value of e and T′ the other one: e(T′) ≤ e(T). By (O3)

  (3.4) A_y(T,T′) ≤ u_T(y)+½e(T) for y ∈ T.

If T satisfies (H), then A(T,T′) ≤ m(T)+½e(T) = ½(1−d(T)+e(T)) ≤ ½.
If T satisfies (N), then by (3.4) and the definition of the universal bounds A_y(T,T′) ≤ min{u_T(y)+½e(T),β_i} = ℓ(y) for y ∈ K_i. ℓ ≥ 0 is continuous on each K_i. Lemma 6 gives A_x(T,T′) ≤ u_B(x)+E_xℓ̃ ≤ ½ for x ∈ T∩B, and for y ∈ T∖B we have A_y(T,T′) ≤ sup ℓ ≤ ½. So A(T,T′) ≤ ½. ∎

## 3.4 Proof of (b)

Let |S| = |Σ| = 1. If S or Σ is good, A(S,Σ) ≤ ½ by the symmetry of A. Otherwise d(S) ≥ h(S) and d(Σ) ≥ h(Σ). By symmetry we may assume d(S) ≥ d(Σ). Let (κ,β) ∈ 𝒜(Σ) with h(Σ) = 1−(1−2β)/κ. Then 1−2m(S) = d(S) ≥ d(Σ) ≥ h(Σ) gives 2m(S) ≤ (1−2β)/κ, i.e. κm(S)+β ≤ ½. Admissibility: A_x(S,Σ) ≤ κu_S(x)+β ≤ ½ for x ∈ S. So A(S,Σ) ≤ ½. ∎

*Remarks.* (1) (H) is stronger than the condition in (b): for κ ≥ 1, β ≥ 0 one has κ−1+2β−(1−(1−2β)/κ) = (κ−1)(κ−1+2β)/κ ≥ 0, so e(T) ≥ h(T) as long as the pair that gives e(T) has β ≥ 0. The larger number e(T) is needed for (N) through (3.4). (2) In (N) only the values of ℓ on T∖B enter ℓ̃; sup ℓ ≤ ½ is used on T∖B only. (3) By Theorem 5 of round 3 the conclusion passes to measurable S with a uniform constant for Σ with a bounded number of components.
