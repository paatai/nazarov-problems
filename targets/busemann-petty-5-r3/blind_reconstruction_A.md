Curated by Paata Ivanisvili

# Blind reconstruction A: target `busemann-petty-5-r3` (Problem 5 of Busemann and Petty in ℝ³)

**Log (Pacific time, 22 December 2026).** 12:14 start. Read: the rules, `blind_statements_A.md` (md5 45229a4e784a4751b24f06c1c77bd87e) and the sheet `problems/N112-*/problem.tex`. Everything in this version was found at level 1. First version saved at 12:33. The energy identity (6.1) for claim A was found and tested before 12:37. At 12:54 the file `blind_hints_A.md` has not been opened.

## 0. Verdicts

| Claim | Verdict | Level | Remarks |
|---|---|---|---|
| **A** | **OPEN** in this version; a route is in Section 6 | 1 | energy identity (6.1), spectral gap 16/9, closeness to a ball |
| **B1** | **PROVED** | 1 | the constant is that of the extremal systems of equiangular lines |
| **B2** | **PROVED** | 1 | from B1 and its case of equality |
| **B3** | **PROVED** | 1 | the argument gives 1.28400 |
| **C** | **PROVED** | 1 | compactness; N₀ is not explicit |
| **D1** | **PROVED** | 1 | two proofs of the second statement |
| **D2** | **PROVED** | 1 | equivalent to the second statement of D1 |
| **D3** | **PROVED** | 1 | the inequality holds for every solution, without the hypothesis that S_K is isotropic |

## 1. Notation

K is an origin-symmetric convex body, h = h_K, ρ = ρ_K, A(u) = |K∩u^⊥|, S = S_K. For a solution A(u) = C/h(u), that is, IK = C·K°. Let q = C/|K|; by the allowed facts q ≥ ¾, with equality only for ellipsoids. Both sides of all inequalities below behave in the same way under linear maps of K, and linear images of solutions are solutions. For every K and every u
 (1.1) A(u) ≤ |K|u^⊥| = h_{ΠK}(u) = ½∫|⟨u,v⟩|dS(v), ∫h dS = 3|K| (in ℝⁿ: n|K|).

## 2. B1 and B2

**Lemma 1.** Let μ be a probability measure on S^{n−1}, n ≥ 2, with ∫⟨u,v⟩²dμ(v) = 1/n for all u ∈ S^{n−1}. Then
 ∬|⟨u,v⟩|dμ(u)dμ(v) ≤ (2+(n−1)√(n+2))/(n(n+1)),
and in the case of equality |⟨u,v⟩| ∈ {1, 1/√(n+2)} for all u, v ∈ supp μ.

*Proof.* Let t₀ = 1/√(n+2), D = 1/(2t₀(1+t₀)²) and
 p(t) = D(−t⁴+(1+2t₀+3t₀²)t²+t₀²(1+2t₀)).
Expanding, one finds for all t
 p(t)−t = D(t−t₀)²(1−t)(t+1+2t₀).
So p(t) ≥ |t| on [−1,1] (p is even), with equality only for |t| ∈ {t₀,1}. Next, ∬⟨u,v⟩²dμdμ = 1/n and ∬⟨u,v⟩⁴dμdμ ≥ 3/(n(n+2)). For the second fact let T = ∫u^{⊗4}dμ and let T₀ be the same tensor for the uniform probability measure. Then ⟨T,T₀⟩ = ∬⟨u,v⟩⁴ = 3/(n(n+2)) = ⟨T₀,T₀⟩, where v is uniformly distributed; so ⟨T,T⟩ = ⟨T₀,T₀⟩+|T−T₀|². As D > 0, with 1/(n+2) = t₀²
 ∬|⟨u,v⟩| ≤ ∬p(⟨u,v⟩) ≤ D(−3t₀²/n+(1+2t₀+3t₀²)/n+t₀²(1+2t₀)) = D(1+2t₀)(1/n+t₀²).
Inserting D and t₀ gives the stated number (`code_blind_A/checks.py`; with σ = √(n+2) both sides are (σ−1)(σ+2)/(n(σ+1))). In the case of equality p(⟨u,v⟩) = |⟨u,v⟩| for μ⊗μ-almost all (u,v). The set of the pairs with this property is closed, so it contains supp μ × supp μ. ∎

**Proof of B1.** Let q_n be the constant in B1; so the bound in Lemma 1 is 2q_n/n. By a linear map we may assume that S is isotropic; then μ = S/s₀, s₀ = S(S^{n−1}), satisfies the hypothesis of Lemma 1. Let m₀ = min h·A. By (1.1), the Cauchy–Schwarz inequality and Lemma 1
 m₀s₀²/(n|K|) = m₀s₀²/∫h dS ≤ m₀∫h^{−1}dS ≤ ∫A dS ≤ ∫h_{ΠK}dS = ½∬|⟨u,v⟩|dSdS ≤ (q_n/n)s₀².
So m₀ ≤ q_n|K|. For n = 3, q₃ = (2+2√5)/8 = (1+√5)/4. ∎

**Proof of B2.** For a solution h·A = C, so C ≤ q₃|K|. Suppose that C = q₃|K|. Then there is equality in Lemma 1 for the isotropic linear image, so |⟨u,v⟩| ∈ {1,1/√5} for all u, v in the support of S. Two different points of the support have a distance bounded from below, so the support is finite and K is a polytope. But no polytope is a solution. ∎

## 3. B3

Let K be a solution and u ∈ S². For x uniformly distributed in K the density of |⟨x,u⟩|/h(u) on [0,1] is 2g(s), where g(s) = h(u)|K∩(u^⊥+sh(u)u)|/|K|. So g(0) = h(u)A(u)/|K| = q, ∫₀¹g = ½, and by the Brunn–Minkowski inequality f = √g is concave on [0,1]; as K is symmetric, f is non-increasing. By B2 and the allowed facts ¾ ≤ q < q₃ = (1+√5)/4. Let t = 2∫₀¹s²g ds = E⟨x,u⟩²/h(u)².

*Upper bound for t.* Let ℓ(s) = √q(1−βs) with ∫₀¹ℓ² = ½, that is, 1−β+β²/3 = 1/(2q); as ½ < q < 3/2, there is one such β ∈ (0,1). f−ℓ is concave and vanishes at 0, so there is s₀ with f ≥ ℓ on [0,s₀] and f ≤ ℓ on [s₀,1]. Hence ∫(s²−s₀²)(f²−ℓ²)ds ≤ 0, and since ∫(f²−ℓ²) = 0, t ≤ t_max = 2q∫s²(1−βs)²ds = 2q·M, M = 1/3−β/2+β²/5.

*Lower bound for t.* Let f*(s) = √q for s ≤ 1−δ and f*(s) = √q(1−s)/δ for 1−δ ≤ s ≤ 1, with ∫f*² = ½, that is, 1−2δ/3 = 1/(2q). On [0,1−δ] f ≤ f*. On [1−δ,1] f−f* is concave, ≤ 0 at the left end and ≥ 0 at the right end, so it changes its sign at most once, from − to +. As above, t ≥ t_min = 2q∫s²f*²/q ds = 2q·N, N = 1/3−2δ/3+δ²/2−2δ³/15.

Both bounds depend only on q. So with the ellipsoid 𝓔 with h_𝓔(u)² = E⟨x,u⟩²/t_max we have h_𝓔² ≤ h² ≤ (t_max/t_min)h_𝓔², that is, 𝓔 ⊂ K ⊂ (M/N)^{1/2}𝓔. The two normalizations give δ = (3β−β²)/2. The number β increases with q; for q = ¾ it is (3−√5)/2 = 0.3819…, and for q = q₃ it is 0.44923… < 0.4493. The polynomial 1.285²·N−M in β has no zero in [0.38,0.4493] and is positive there (Sturm sequence in rational arithmetic, `code_blind_A/checks.py`). So (M/N)^{1/2} < 1.285. ∎

(At q = q₃ the value is 1.28399, at q = ¾ it is 1.25831.)

## 4. C

Suppose that the claim is false. Then there are solutions K_j that are not ellipsoids, whose groups G_j = {T ∈ GL(3): TK_j = K_j} are infinite or have orders tending to infinity. The John ellipsoid (the ellipsoid of largest volume in K_j) is unique, so it is invariant under G_j. By linear maps we may assume that it is the unit ball B. So G_j is a closed subgroup of O(3), and B ⊂ K_j ⊂ √3B. If G_j is infinite, it contains a circle group, K_j is a body of revolution, and so an ellipsoid; this is excluded. So the G_j are finite, and their orders tend to infinity. A finite subgroup of O(3) contains a rotation group of index at most 2, and a finite rotation group of order > 60 is cyclic or dihedral. So G_j contains a cyclic group of rotations of an order m_j → ∞; after rotations of K_j its axis is fixed.

By Blaschke's selection theorem a subsequence of K_j converges to an origin-symmetric convex body K, B ⊂ K ⊂ √3B. Support functions and areas of central sections converge uniformly, so K is a solution. K is invariant under all rotations about the axis, because every rotation about it is a limit of elements of G_j. So K is an ellipsoid. If 𝓔 ⊂ K is an ellipsoid, then (1−τ)𝓔 ⊂ K_j for every τ > 0 and large j, so |𝓔| ≤ |B|. Hence B is the John ellipsoid of K, and K = B. So (1−ε)B ⊂ K_j ⊂ (1+ε)B for large j, and K_j is an ellipsoid by the local theorem, a contradiction. ∎

## 5. D1, D2, D3

**D1.** For every convex body L, IL ⊂ ΠL, because L∩u^⊥ ⊂ L|u^⊥. With L = K° this is the first inclusion. In the plane u^⊥ the polar body of K∩u^⊥ is K°|u^⊥. By the Blaschke–Santaló inequality in the plane
 (5.1) h_{ΠK°}(u) = |K°|u^⊥| ≤ π²/|K∩u^⊥| = (π²/C)h(u).
This is the second inclusion. For the last statement, IK = C·K° and Busemann's intersection inequality |IK| ≤ (3π²/4)|K|² give C³|K°| ≤ (3π²/4)|K|². As C ≥ ¾|K|, C²|K°| ≤ π²|K|, and equality implies C = ¾|K|, so K is an ellipsoid. ∎

*Second proof, without C ≥ ¾|K|.* By (5.1) and the first inclusion |K°∩v^⊥| ≤ (π²/C)ρ(v). Let 𝖱f(u) be the integral of f over S²∩u^⊥; so ½𝖱(ρ²) = C/h and ½𝖱(h^{−2})(v) = |K°∩v^⊥|. Then 3C|K°| = C∫h^{−3} = ½∫h^{−2}𝖱(ρ²) = ½∫ρ²𝖱(h^{−2}) = ∫ρ²|K°∩v^⊥|dv ≤ (π²/C)∫ρ³ = 3π²|K|/C.

**D2.** ∫f_Kh du = 3|K| and ∫h^{−3}du = 3|K°|. So the claim is 3|K| ≥ (C/π)²·3|K°|, the last statement of D1. ∎

**D3.** By (1.1), A = C/h and the Cauchy–Schwarz inequality
 ∬|⟨u,v⟩|dSdS = 2∫h_{ΠK}dS ≥ 2C∫h^{−1}dS ≥ 2C·S(S²)²/∫h dS = (2q/3)S(S²)² ≥ ½S(S²)².
Equality implies q = ¾, so K is an ellipsoid. Isotropy of S was not used. ∎

## 6. Claim A

Let S_K have the density f, f·h⁴ = (C/π)²w, and let α(u) be the angle between u and y = ∇h(u). The substitution x = y/|y|, dx = hf|y|^{−3}du gives the identity
 (6.1) ∫|∇ρ²|²dx = 4(C/π)²∫w·sec α·|∇(1/h)|²du
(test: `code_blind_A/energy.py`). By (1) and the Funk–Hecke formula the spherical harmonic components satisfy (ρ²)_l = (C/π)(1/h)_l/P_l(0), and P_2(0)² = 1/4, P_4(0)² = 9/64, P_l(0)² < 9/64 for l ≥ 6. If 1/h has no component of degree 2 (this can be reached by a linear map), then the left side is ≥ (64/9)(C/π)²∫|∇(1/h)|². So with w ≤ 3/2 the claim follows as soon as sec α < 32/27 everywhere. The missing part in this version: the bound for sec α in a suitable position.
