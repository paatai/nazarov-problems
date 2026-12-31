Curated by Paata Ivanisvili

# The folded comb is natural: proof for a dated note (30 December 2026)

The dated note of 30 December 2026 in Section 1.8 of this paper says that the folded comb is natural in the sense of Definition 1.6, and gives the reason in short. This is the proof with all steps. It was not read by the paper auditors; one more reader checked it step by step.

[CC] = `paper/cauchy-combs`, version 1.2; (L1) to (L4) are in Definition 1.3 there, (E2) in Definition 1.2.

**Claim.** Let ν ∼ ν′ in the sense of Definition 1.6, with the sets N, N′ and the map h. Then ν and ν′ have the same folded comb, up to a rotation of the circle and one constant that is added to H and J.

**Notation.** U and U′ are the potentials with the normalization of [CC], Section 1.2; for compact support they differ from those in Definition 1.6 only by constants. F = 𝒞ν and F′ = 𝒞ν′, and U′∘h = U + c on ℂ∖N with a constant c. (H, Z) is the system of lines of ν, e(v) the end of the line v, Ω = {(u,v): u > H(v)}, and (H, τ, J) the comb of ν, so J(v,w) = J_U(e(v), e(w)), where J_U(x,y) is the infimum of all t such that x and y lie in one component of {U < t}. By [CC], Theorem 1.4(a), ν′ has only one comb up to a rotation. So we have to show that (H + c, Z′) with Z′(u + c, v) = h(Z(u,v)) is a system of lines of ν′, with the same τ, and that its function J is J + c.

**Points.** If one of N, N′ is a point, the other one is, too, because the complement of a point is not conformally equivalent to the complement of a full continuum. Then h(z) = az + b, and all this is clear.

**Full continua.** By (1.3) there is u₀ with U = u₀ on N and U ≥ u₀ near N, and in the same way u₀′ for U′ and N′. U is upper semicontinuous and N is compact, so U(z) → u₀ for z → N; the same holds for U′. The map h is proper, so z → N if and only if h(z) → N′. Hence u₀′ = u₀ + c.

1. *Almost every line avoids N.* For almost every v we have U(Z(u,v)) = u for all u > H(v). Suppose that Z(u₁,v) ∈ N for some u₁ > H(v). Then u₁ = u₀, and for u < u₁ close to u₁ the point Z(u,v) is near N and U(Z(u,v)) = u < u₀, a contradiction. The end e(v) lies in N only for a set of v of measure 2πν(N) = 0.

2. *(L1) and (L2).* So for almost every v and every R the part u ≤ R of the line, together with its end, is a compact set in ℂ∖N. There h is holomorphic. Hence h∘Z(·,v) is locally absolutely continuous, U′(h∘Z) = u + c, and the limit at the end is h(e(v)) with U′(h(e(v))) = H(v) + c. From U′∘h = U + c we get F = (F′∘h)h′ almost everywhere off N. By (L3) a set of area 0 is met by almost every line only for a null set of u. So (h∘Z)_u = h′(Z)/F(Z) = 1/F′(h∘Z) for almost all (u,v). The image of dv/2π under h∘e is h_*ν = ν′.

3. *(L3).* U is constant on N, so F = 0 almost everywhere on N; the same holds for F′ and N′. Off N the measure |F′|²dA is the image of |F|²dA under h, because |F|² = |F′∘h|²|h′|². So |F′|²dA is the image of du dv under h∘Z.

4. *Sublevel sets.* Let t ≤ u₀. Then {U < t} does not meet N, {U′ < t + c} does not meet N′, and h maps the components of the first set onto those of the second. Let t > u₀, and let D be the component of {U < t} that contains N. Then D∖N is connected. For let R be the image of a thin ring 1 < |ζ| < 1 + ε under a conformal map of {|ζ| > 1} onto ℂ∖N, so thin that R ⊂ D. The set R ∪ N is a neighbourhood of N. A component of D∖N that does not meet R would be open and closed in D, which is impossible; and since R is connected, only one component meets it. The same is true for N′ and the component D′ of {U′ < t + c} that contains it. So D∖N is the only component of {U < t}∖N that comes near N, and D′∖N′ is the only component of {U′ < t + c}∖N′ that comes near N′. Hence h(D∖N) = D′∖N′, and h maps the other components onto each other. This gives J_{U′}(h(x), h(y)) = J_U(x,y) + c for all x, y ∉ N. By step 1 the function J of (H + c, h∘Z) is J + c, and the classes of the level u + c for ν′ are the classes of the level u for ν.

5. *(L4).* Let u ≠ u₀ be a level for which (E2) holds for ν, and let C be a class of it. By (E2) there is an absolutely continuous closed curve γ on the circle with γ(v) = Z(u,v) for almost all v ∈ C and with the derivative iZ_u(u,v) on C and 0 off C. (It is closed, because the two formulas for [v₁,v₂] and [v₂,v₁] add up to 0.) Every point of γ is a limit of points Z(u,v_k) with v_k ∈ C and U(Z(u,v_k)) = u; on a gap of C it is the value at the end points of the gap. Since U(z) → u₀ ≠ u for z → N, the curve does not meet N. It is compact, so h is holomorphic near it. Hence h∘γ is absolutely continuous with the derivative i(h∘Z)_u on C and 0 off C. This is (E2) for h∘Z and the level u + c. Only one level, u₀, is left out.

6. *The pairs.* From e(τ(v)) = e(v) we get h(e(τ(v))) = h(e(v)).

So ν′ has the comb (H + c, τ, J + c). ∎

The condition on ∂N and ∂N′ in Definition 1.6 is not used.
