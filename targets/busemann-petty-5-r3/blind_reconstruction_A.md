Curated by Paata Ivanisvili

# Blind reconstruction A: target `busemann-petty-5-r3` (Problem 5 of Busemann and Petty in ℝ³)

**Log (Pacific time, 22 December 2026).** 12:14 start. Read: the rules, `blind_statements_A.md` (md5 45229a4e784a4751b24f06c1c77bd87e) and the sheet `problems/N112-*/problem.tex`. Everything in this report was found at level 1. First version saved at 12:33. The energy identity (Lemma 2) for claim A was found and tested before 12:37. The proof of A was complete at 13:06 (program `claimA.py`) and was written down at 13:09; the proof of (6.0) was found and tested at 13:12. The file `blind_hints_A.md` was not opened at all. Final version 13:16.

## 0. Verdicts

| Claim | Verdict | Level | Remarks |
|---|---|---|---|
| **A** | **PROVED** | 1 | the proof contains a small numerical verification of an explicit inequality in three parameters; the inequality ∫_K h_{ΠK} ≤ C² (sheet, item (x)(d)) is used and also proved, Section 6.5 |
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

**Result: A is true.** Besides the facts on the list we use one more known inequality from the sheet (item (x)(d); Fei's Proposition 3 for (IK)° = C^{−1}K): for every solution K ⊂ ℝ³
 (6.0) ∫_K h_{ΠK}(x)dx ≤ C².
The allowed fact C ≥ ¾|K| is itself a consequence of (6.0). A proof of (6.0), by the exact identity (6.6), is in Section 6.5 (numerical tests: `fei_check.py`, `fei_identity.py`).

*Notation.* ⟨F⟩ is the mean of F over S² with respect to the normalized measure σ, ‖F‖ = ⟨F²⟩^{1/2}, F_l is the component of F in the spherical harmonics of degree l. All functions are even, so l is even. F̄(u) is the mean of F over the circle S²∩u^⊥; by Funk–Hecke (F̄)_l = P_l(0)F_l, where P_2(0) = −1/2, P_4(0) = 3/8 and |P_l(0)| ≤ 5/16 for l ≥ 6. Put
 J = C/π, X = ρ², e = 1/h.
Then (1) says X̄ = J·e, that is,
 (6.1) X_l = J·e_l/P_l(0).
S = S_K has the density f, and the hypothesis is f·h⁴ ≤ (3/2)J² almost everywhere. Now f·h⁴ is the density of h dS with respect to h^{−3}du; these are (up to the factor 3) the cone measures of K and K°, both considered on ∂K° (by the normal map and by u → u/h(u)). So (1) and the hypothesis are invariant under T ∈ SL(3), with the same C. If h is differentiable at u, let y = ∇h(u) ∈ ∂K and let α be the angle between u and y. So sec α = |y|/h(u), and on S² |∇h| = h·tan α, |∇e| = e·tan α.

### 6.1 The energy identity and a criterion

**Lemma 2.** ⟨|∇X|²⟩ = 4⟨f h⁴·sec α·|∇e|²⟩ ≤ 6J²⟨sec α·|∇e|²⟩.

*Proof.* For almost all x ∈ S² the point y = ρ(x)x has one outer unit normal u, and |∇ρ(x)| = ρ(x)tan α, α = ∠(x,u). So |∇X|² = 4|y|⁴tan²α. As dx = h(u)|y|^{−3}dH²(y), ∫|∇X|²dx = 4∫_{∂K}|y|h(u)tan²α dH²(y). S = f du is the image of H² under the normal map, and h is differentiable almost everywhere, so also S-almost everywhere; there y = ∇h(u). So the integral is 4∫|y|h·tan²α·f du = 4∫sec α·f h⁴·h^{−2}tan²α du. ∎ (Test: `energy.py`.)

**Lemma 3.** Let K be a solution with f h⁴ ≤ (3/2)J² and X_2 = 0. Let sec α ≤ S' almost everywhere, |∇e_4| ≤ s₄·min e, t₀ = (1.185²−1)^{1/2} = 0.6357…, s₄ < t₀ and
 (6.2) 1.185+(S'−1.185)₊(1−s₄/t₀)^{−2} < 10.24/6.
Then K is a ball.

*Proof.* By (6.1) e_2 = 0. Let E_4 = ⟨|∇e_4|²⟩ and E_* = Σ_{l≥6}⟨|∇e_l|²⟩. By (6.1) and Lemma 2 (64/9)E_4+10.24E_* ≤ J^{−2}⟨|∇X|²⟩ ≤ 6⟨sec α|∇e|²⟩. Where sec α > 1.185 we have |∇e| = e·tan α > t₀·min e, so |∇e_4| ≤ (s₄/t₀)|∇e| and |∇(e−e_4)| ≥ (1−s₄/t₀)|∇e|. Hence ⟨sec α|∇e|²⟩ ≤ 1.185(E_4+E_*)+(S'−1.185)₊(1−s₄/t₀)^{−2}E_*. As 6·1.185 = 7.11 < 64/9 = 7.111…, (6.2) gives E_4 = E_* = 0. So h is constant. ∎

It remains to find a linear image of K with X_2 = 0 and with good bounds for S' and s₄. This is done in two steps.

### 6.2 First position: S isotropic

By a linear map and a dilatation we may assume that S is isotropic and S(S²) = 4C. Then D = f/J is the density of the probability measure S/S(S²) with respect to σ, and D_0 = 1, D_2 = 0. Let
 a = ‖D_4‖², b = ‖D_6‖², c = Σ_{l≥8}‖D_l‖², d = a+b+c = ⟨D²⟩−1.
Define η by h_{ΠK} = C(1+η). So η(x) = 2⟨|⟨x,·⟩|D⟩−1. With τ_l = ∫_0^1 tP_l(t)dt (τ_4 = −1/48, τ_6 = 1/128, τ_8 = −1/256, τ_10 = 7/3072, |τ_l| decreases) η = 2Σ_{l≥4}τ_lD_l and η̄ = 2Σ_{l≥4}τ_lP_l(0)D_l. Hence ⟨η⟩ = 0, η_2 = 0 and
 ⟨η²⟩ ≤ v = a/576+b/4096+c/16384, ⟨η̄²⟩ ≤ v̄ = (9/64)a/576+(25/256)b/4096+(35/128)²c/16384,
 |η| ≤ ζ = √a/8+√(13b)/64+0.04511√c, |η̄| ≤ β = 3√a/64+5√(13b)/1024+0.01128√c,
 ε := ⟨Dη⟩ = 2Σ_{l≥4}τ_l‖D_l‖² ≤ ε₊ = b/64+7c/1536−a/24.
(For the sup norms: |D_l| ≤ (2l+1)^{1/2}‖D_l‖; for l ≥ 8 Cauchy–Schwarz with Parseval's formula for |t| and (2/π)(1−t²)^{1/2}, Σ(2l+1)τ_l² = 1/3 and Σ(2l+1)τ_l²P_l(0)² = 8/(3π²).)

**Lemma 4.** Let p = ¾|K|/C ≤ 1 and θ = ρ(1+η)−1.
(a) 1/(1+η) ≤ ρ ≤ h ≤ J(1+η̄)²; so θ ≥ 0.
(b) p ≥ 1/(1+ε). So ε ≥ 0 and 1−p ≤ ε/(1+ε).
(c) ⟨ρ³⟩ = pJ, ⟨ρ⁴(1+η)⟩ ≤ J, ⟨ρ³θ⟩ ≤ (1−p)J.
(d) 1 ≤ J ≤ p^{−4}⟨(1+η)^{−3}⟩ ≤ (1+ε)⁴(1+c₃v), c₃ = (6−8ζ+3ζ²)/(1−ζ)³.
(e) D ≤ (3/2)Jh^{−4} and 1+d ≤ (3/2)J(1+4ε+(6+4ζ+ζ²)(v+ζ√(vd))).

*Proof.* (a) C/ρ = h_{IK} ≤ h_{ΠK} = C(1+η) on S². By (1) and Jensen's inequality J/h(u) = X̄(u) is at least the mean of (1+η)^{−2} over S²∩u^⊥, so ≥ (1+η̄(u))^{−2}. (b) ⟨Dh⟩ = ∫h dS/(4C) = 3|K|/(4C) = p. By (a) and Jensen's inequality p ≥ ⟨D/(1+η)⟩ ≥ 1/(1+ε). (c) ⟨ρ³⟩ = 3|K|/(4π) = pJ. ∫_Kh_{ΠK} = ¼∫_{S²}ρ⁴h_{ΠK} = πC⟨ρ⁴(1+η)⟩, so (6.0) gives the second relation. The third is the difference of the first two. (d) By Hölder's inequality pJ = ⟨ρ³⟩ ≤ ⟨ρ⁴(1+η)⟩^{3/4}⟨(1+η)^{−3}⟩^{1/4} ≤ J^{3/4}⟨(1+η)^{−3}⟩^{1/4}. Moreover (1+x)^{−3} = 1−3x+x²(6+8x+3x²)(1+x)^{−3}, and the last factor of x² decreases in x > −1. Finally J ≥ ⟨ρ⁴(1+η)⟩ ≥ ⟨(1+η)^{−3}⟩ ≥ 1. (e) D = f/J. So 1+d = ⟨D²⟩ ≤ (3/2)J⟨Dh^{−4}⟩ ≤ (3/2)J⟨D(1+η)⁴⟩, and ⟨Dη²⟩ ≤ ⟨η²⟩+‖D−1‖·‖η²‖ ≤ v+√d·ζ√v. ∎

*A bound for d.* As S is isotropic, ⟨⟨x,·⟩²D⟩ = 1/3, so 2/3 ≤ 1+η ≤ 2/√3. By (e) and (a) 1+d ≤ sup D ≤ (3/2)(16/9)J, and by (d), B2 and convexity (chord of (1+x)^{−3} over the range of η, ⟨η⟩ = 0) J ≤ ((1+√5)/3)⁴·1.5135. So d ≤ 4.4643. Now ε ≥ 0 implies b+c ≥ (8/3)a. So ε ≤ d/64, v ≤ d/1536 and |η| ≤ min{1/3, (3d/11)^{1/2}/8+(8d/2112)^{1/2}}, and (d), (e) give d ≤ Φ(d) with an explicit increasing function Φ. Iterating from 4.4643 gives d ≤ 0.6522 after 12 steps (`claimA.py`).

**Bounds in the first position.** Let J₊ = (1+ε₊)⁴(1+c₃v). By (a), with |y| ≤ max ρ ≤ max h,
 (6.3) max h ≤ J₊(1+β)², sec α ≤ S₁ = J₊(1+β)²(1+ζ).
With m = (1+J²)/2, (a) gives −2|η| ≤ X−1 and X−J² ≤ J²((1+η̄)⁴−1), so
 (6.4) ‖X−m‖ ≤ δ₁ = (J₊²−1)/2+(4v+J₊⁴((1+β)⁴−1)²β^{−2}v̄)^{1/2}.
For a symmetric matrix Q with trace 0 and eigenvalues λ₁ ≥ λ₂ ≥ λ₃ let Q(u) = ⟨Qu,u⟩. Then
 (6.5) −⟨X·Q(u)⟩ ≤ |λ₃|A₂, A₂ = 2(1+ζ)J₊ε₊/(1+ε₊)+v(3−2ζ)/(1−ζ)².
Indeed X = (1+η)^{−2}+θ(2+θ)(1+η)^{−2} and −Q(u) ≤ |λ₃|. As 2+θ ≤ 2(1+θ)³, θ(2+θ)(1+η)^{−2} ≤ 2(1+η)ρ³θ, with mean ≤ 2(1+ζ)(1−p)J. And (1+x)^{−2} = 1−2x+x²(3+2x)(1+x)^{−2}, where ⟨Q(u)⟩ = ⟨ηQ(u)⟩ = 0 since η_2 = 0, and the factor of x² is positive and decreasing.

### 6.3 Second position: X_2 = 0

**Lemma 5.** Let Δ > 0, ω = 2Δ/3, k = (4/15)(4√3−6), and
 ν₁ = (2/3)^{1/2}Δ(e^{2ω}−1)/ω, ν₂ = (4/3)Δ²e^{2ω}, δ₂ = e^{3ω/2}(e^{2ω}δ₁+m₊((2ν₁²+ν₂²)/15)^{1/2}), m₊ = (1+J₊²)/2,
 g₀ = 1−ωA₂−(2/9)Δ²e^{2ω}J₊²(1+β)⁴.
If A₂ < kΔ(g₀−(15/4)·0.3456·δ₂), then there is a symmetric Q with trace 0 and λ₁−λ₃ < Δ such that K' = e^QK satisfies (ρ_{K'}²)_2 = 0.

*Proof.* For T ∈ SL(3) let F(T) = 2∫_K|Tx|^{−1}dx/(4π) = ⟨ρ_K²(u)|Tu|^{−1}⟩ = ⟨ρ_{TK}²⟩. Let Q have trace 0 and λ₁−λ₃ = Δ, let G(t) = F(e^{tQ}), X_t = ρ²_{e^{tQ}K}. Differentiation of |e^{tQ}u|^{−1} and the substitution z = e^{tQ}u/|e^{tQ}u| give
 G'(t) = −⟨X_t(z)Q(z)⟩, G''(t) = ⟨X_t(z)g(z)⟩, g(z) = 3Q(z)²−2|Qz|².
Here ⟨g⟩ = (2/5−2/3)|Q|² = −(4/15)|Q|² and, as tr Q⁴ = ½|Q|⁴, ⟨g²⟩ = (36−72+56)/105·|Q|⁴ = (4/21)|Q|⁴; so ‖g−⟨g⟩‖ = (4/21−16/225)^{1/2}|Q|² < 0.3456|Q|² (tests of these formulas: `lemma_checks.py`). With s = |λ₃| we have s ∈ [Δ/3,2Δ/3], |λ_i| ≤ ω, |Q|² = 6s²−6sΔ+2Δ² ≤ (2/3)Δ² and |Q|² ≥ (4√3−6)Δs. By (6.5) for Q and −Q, −ωA₂ ≤ G'(0) ≤ sA₂. As G'' ≥ −2⟨X_t|Qz|²⟩ ≥ −(2/3)|Q|²e^{2ω}max X and G(0) = ⟨X⟩ ≥ ⟨(1+η)^{−2}⟩ ≥ 1, G(t) ≥ g₀ on [0,1]. By the same substitution
 ‖X_t−m‖² = ⟨(X(u)|e^{tQ}u|²−m)²|e^{tQ}u|^{−3}⟩ ≤ e^{3ω}(e^{2ω}‖X−m‖+m‖|e^{tQ}u|²−1‖)² ≤ δ₂²;
here |e^{tQ}u|²−1 is the quadratic form of M = e^{2tQ}−I, with mean square (2|M|²+(tr M)²)/15, |M| ≤ ν₁ and 0 ≤ tr M ≤ ν₂. So
 G''(t) ≤ −(4/15)|Q|²G(t)+‖X_t−m‖·‖g−⟨g⟩‖ ≤ −(4/15)|Q|²(g₀−(15/4)·0.3456·δ₂),
 G'(1) ≤ s(A₂−kΔ(g₀−(15/4)·0.3456·δ₂)) < 0.
The set 𝒟 of all e^Q with tr Q = 0 and λ₁−λ₃ ≤ Δ is compact; let F be maximal on 𝒟 at T = e^Q. If λ₁−λ₃ = Δ, then G'(1) < 0 shows F(e^{tQ}) > F(T) for some t < 1, a contradiction. So T is an interior point of 𝒟 in the positive definite matrices of determinant 1. As F(T) depends only on T^tT, F has a local maximum on SL(3) at T. So ⟨ρ_{TK}²(z)⟨Mz,z⟩⟩ = 0 for all symmetric M with trace 0. ∎

**Lemma 6.** For K' = e^QK as in Lemma 5 let X', e', α' be the corresponding quantities. Then
(a) sec α' ≤ S' = cosh(arccosh S₁+Δ);
(b) |∇e'_4| ≤ s₄·min e' with s₄ = 90^{1/2}·(3/8)(e^{ω/2}δ₁+4m₊sinh²ω)·e^ωJ₊(1+β)².

*Proof.* (a) Let y ∈ ∂K, v = u/h(u) ∈ ∂K° with ⟨y,v⟩ = 1; then sec α = |y||v|, and the corresponding points for K' are e^Qy, e^{−Q}v. Let σ_t = |e^{tQ}y||e^{−tQ}v|, and let x_t, u_t be the directions of the two vectors; their angle α_t has cos α_t = 1/σ_t. Then (log σ_t)' = Q(x_t)−Q(u_t) ≤ (λ₁−λ₃)sin α_t, because x_t⊗x_t−u_t⊗u_t has the eigenvalues ±sin α_t, 0. So (arccosh σ_t)' ≤ Δ. (b) Let q ∈ 𝓗_4 (harmonics of degree 4), ‖q‖ = 1. As in Lemma 5
 ⟨X'q⟩ = ⟨(X(u)−m)|e^Qu|^{−1}q(z)⟩_u+m⟨|e^{−Q}z|^{−2}q(z)⟩_z.
The first term is ≤ ‖X−m‖⟨|e^{−Q}z|^{−1}q²⟩^{1/2} ≤ e^{ω/2}δ₁. In the second term we may subtract 1+2Q(z) from |e^{−Q}z|^{−2}. With w = |e^{−Q}z|²−1 the difference is −(w+2Q(z))+w²/(1+w), where 0 ≤ w+2Q(z) ≤ 2ω²e^{2ω} ≤ 4sinh²ω (for ω ≤ 0.3; here ω ≤ 0.08) and w²/(1+w) ≤ 4sinh²ω. So ‖X'_4‖ ≤ e^{ω/2}δ₁+4m₊sinh²ω. By (6.1) and J ≥ 1, ‖e'_4‖ ≤ (3/8)‖X'_4‖. For Y ∈ 𝓗_l, |∇Y|² ≤ (2l+1)·½l(l+1)‖Y‖² pointwise, which is 90‖Y‖² for l = 4. Finally 1/min e' = max h_{K'} ≤ e^ωmax h. ∎

### 6.4 End of the proof

The numbers ζ, β, v, v̄, J₊, S₁, δ₁, m₊, A₂ are explicit functions of (a,b,c), increasing in b and c and (for fixed ε₊) in a, and ε₊ decreases in a. The program `claimA.py` divides the set a ≤ (3/11)·0.655, a+b+c ≤ 0.655 into boxes with the edges 0.002, 0.005, 0.005 and uses on every box the values at the unfavourable corners. Boxes with ε₊ < 0 and boxes on which (e) is violated contain no solution. On each of the other 204270 boxes a number Δ is found that satisfies the hypothesis of Lemma 5, and then (6.2) is checked with S' and s₄ from Lemma 6. All boxes pass; the largest values are

| S₁ | J₊ | Δ | S' | s₄ | left side of (6.2) | allowed in (6.2) |
|---|---|---|---|---|---|---|
| 1.1635 | 1.0415 | 0.119 | 1.2165 | 0.4242 | 1.4125 | 1.7066 |

So K' satisfies the hypotheses of Lemma 3, K' is a ball, and K is an ellipsoid. ∎

**Remarks.** (1) This is a proof with a small numerical verification (elementary functions of three parameters, margin 0.29 in (6.2)). (2) The source of the constant: for a body near a ball sec α is near 1, and Lemma 2 excludes f h⁴ ≤ c(C/π)² for every c < (1/4)(64/9) = 16/9. The proof uses 3/2 < 16/9, and 16/9 is the natural limit of the method. (3) The bounds of Section 6.2 and 6.3 were also evaluated by a second program, written from the text above, at 1811 random points of the admissible set; the maxima are slightly smaller than those in the table. (4) The hypothesis is used twice: for the L²-norm of D (closeness to a ball) and in Lemma 2.

### 6.5 Proof of (6.0)

(6.0) is quoted in the sheet; here is a proof, found at level 1. *For every origin-symmetric convex body K ⊂ ℝ³ and L = (IK)°, ∫_K h_{ΠL}dx ≤ 1.* For a solution L = C^{−1}K and ΠL = C^{−2}ΠK, which gives (6.0).

By approximation we may assume that ρ is smooth. Let r = ρ², A(u) = |K∩u^⊥| = ½∮r over S²∩u^⊥. By Busemann's theorem h_L = 1/A is a support function. On the set SO(3) of the right-handed orthonormal frames (x,u,w) consider the rotations about the axes of the frame, that is, the vector fields
 X_x: (x,u,w)' = (0,w,−u), X_u: (x,u,w)' = (−w,0,x), X_w: (x,u,w)' = (u,−x,0).
They preserve the measure dμ (dμ = dx ds with u running through S²∩x^⊥, or du dψ with x running through S²∩u^⊥), so ∫X_xF dμ = 0 etc., and [X_x,X_u] = X_w, [X_u,X_w] = X_x, [X_w,X_x] = X_u. Functions of x are killed by X_x, functions of u by X_u. A prime denotes X_u. As |L|x^⊥| = ½∮(φ²−φ_s²)ds for φ = h_L = 1/A on S²∩x^⊥,
 ∫_Kh_{ΠL} = ¼∫ρ⁴(x)|L|x^⊥|dx = ⅛∫(A^{−2}r²−A^{−4}r²(X_xA)²)dμ.
Put κ = A/π and r = κ+r₀, so ∮r₀dψ = 0 on every orbit of X_u, and ∮r² = 2A²/π+∮r₀². Hence
 ∫_Kh_{ΠL} = 1+⅛(I₁−I₂), I₁ = ∫A^{−2}r₀²dμ, I₂ = ∫A^{−4}r²(X_xA)²dμ.
Let R be the function with R' = r₀ and ∮R dψ = 0 on every orbit of X_u, and P = X_xR, V = X_wR, a = X_xA/A, b = X_wA/A. The commutators give
 a' = −b, b' = a, P' = X_xr₀−V = −κa−V, V' = X_wr₀+P = X_wr−κb+P, so X_wr = −P''−P+2κb.
Now r₀ = R' = X_wP−X_xV. Integration by parts with X_w and X_x, X_w(A^{−2}r₀) = A^{−2}(X_wr−κb−2br₀), X_x(A^{−2}r₀) = −A^{−2}a(2r₀+κ), and then with X_u, gives
 I₁ = ∫A^{−2}{2br₀P−P·X_wr+κbP+a(2r₀+κ)(P'+κa)}dμ = ∫A^{−2}{P²−P'²−κbP+2br₀P+a(2r₀+κ)(P'+κa)}dμ.
As I₂ = ∫A^{−2}a²(r₀+κ)²dμ and ∮aP'dψ = ∮bP dψ, all terms with κ cancel in the difference:
 I₂−I₁ = ∫A^{−2}{(P'−ar₀)²−P²−2br₀P}dμ.
Let Z = P−aR. Then P'−ar₀ = Z'−bR and r₀ = R', so the bracket is Z'²−Z²+(b²−a²)R²−2b(RZ)'−2aRZ−2abRR'. On every orbit ∮(−2b(RZ)'−2aRZ) = 0 because b' = a, and ∮(−2abRR') = ∮(ab)'R² = ∮(a²−b²)R². Therefore
 (6.6) ∫_K h_{Π(IK)°}dx = 1−⅛∫_{S²}A(u)^{−2}∮(Z'²−Z²)dψ du.
The rotation of the frame by π about u maps x to −x. R is invariant under it (r is even), P and a change their signs; so Z changes its sign, only odd frequencies occur in Z on the orbit, and ∮(Z'²−Z²)dψ ≥ 0 (Wirtinger). ∎ (Test of (6.6) for several bodies: `fei_identity.py`.)

## 7. Literature (searched after 13:09, only through the arXiv interface)

* B1: the bound in Lemma 1 is the classical upper bound (2+(n−1)√(n+2))/(n+1) for the maximal absolute projection constant of n-dimensional real spaces, divided by n; its proof by the polynomial p and the extremal role of maximal systems of equiangular lines are well known (cf. arXiv:2505.24526 and arXiv:2206.01596). The consequence for h_K(u)|K∩u^⊥| was not found.
* A, C, D: queries on the fifth Busemann–Petty problem, on intersection bodies together with polar bodies or centro-affine curvature gave only the local theorem (arXiv:2101.08384). No earlier version of these statements was found. This was a short search, not a systematic one.
