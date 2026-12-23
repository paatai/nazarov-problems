Curated by Paata Ivanisvili

# Blind reconstruction A4: an explicit local theorem for the fifth Busemann–Petty problem in every dimension n ≥ 3

**State of this file: final, 22 December 2026, 13:56 PT.** Statements: `blind_statements_A4.md`, md5 5f516ae53970057c9d21e952948206f8. Start 13:32 PT; level 1 throughout. The proofs of Sections 2–7 and the exact check were on file at 13:46 PT; afterwards only the tests, the literature, remarks and small corrections of the wording were added.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 6(a)**, with the numbers R_n of the statement, all n ≥ 3 | **VALID** | 1 | Sections 3–6 |
| **Theorem 6(b)**, with the numbers ε_n of the statement, all n ≥ 3, and the bound 1+1/(90n²) | **VALID** | 1 | Section 7 |
| **Lemma 9**, with exactly the stated constant | **VALID** (convexity of K₀ is not needed) | 1 | Section 2 |

*Corrections to the statements:* none is needed. The hints file was not opened.

*Route.* Let r = ρ_K^{n−1}/E ρ_K^{n−1} and G = ℛr (spherical Radon transform). After a dilation a solution satisfies h_K = 1/G. Three inequalities are used: (I) the equation tested with r−1, where the sign of δ = log(h_K/ρ_K) ≥ 0 is used; (II) the pointwise inequality 1−e^{−δ} ≤ ⟨∇log h_K,∇log ρ_K⟩, multiplied by Gr, which gives an exact quadratic expression in r; (III) a bound of ‖∇r‖₂² by the same expression, from the convexity of K° (needed for n = 3, 4, 5 only). Together they say Σ_kB_k‖r_k‖² ≤ 0 with explicit B_k, and B_k > 0 for all k ≥ 4 if max ρ_K/min ρ_K ≤ R_n. For (b), a maximum of T ↦ ∫_{K₀}|Tx|^{−1}dx over the matrices of bounded condition number gives the position, and an identity for Gaussian integrals gives the constant of Lemma 9.

## 0. What was read

The rules and `blind_statements_A4.md`. From the earlier parts of this target I use only the pointwise inequality (3.1), which is Lemma 6 of `blind_reconstruction_B.md`; its proof is repeated. *Disclosure:* I wrote the audit and the record of the first part and the reconstruction A3, so I know the parts A and A3. I knew the names of the A4 files, and I opened none of them except the statements.

## 1. Notation

E and ∫ without a measure: mean over S = S^{n−1}, n ≥ 3 (in the proof of Lemma 2.1, E is also the expectation for Gaussian variables). ‖·‖₂ is the norm of L²(S). ∇, Δ: gradient and Laplacian on S. ℋ_k: spherical harmonics of degree k, E_k = k(k+n−2). ℛf(u) is the mean of f over S∩u^⊥; ℛ = μ_k on ℋ_k for even k,
 μ_k = (−1)^{k/2}|μ_k|, |μ_k| = ∏_{i=1}^{k/2}(2i−1)/(n+2i−3).
|μ_k| decreases in k; (n−1)|μ₂| = 1, (n−1)|μ₄| = 3/(n+1), (n−1)|μ₆| = 15/((n+1)(n+3)).

*Linear invariance.* Extend u ↦ |K∩u^⊥| to ℝⁿ∖0 as a function Â_K, homogeneous of degree −1. Then Â_{TK}(u) = |det T|Â_K(Tᵗu), h_{TK}(u) = h_K(Tᵗu). So TK solves Problem 5 if K does.

## 2. Lemma 9

**Lemma 2.1.** Let n ≥ 2, s₁ = max s_j ≥ … ≥ s_n = min s_j > 0, g_i(w) = s_i²w_i²/(Σ_js_j²w_j²)^{3/2}. Then
 (2.1) ∫(g₁−g_n) ≥ (π(n−1)/(2(n+2)))·(1−s_n²/s₁²)·∫(g_n−g₁)_+.

*Proof.* The functions are homogeneous of degree −1. So both integrals may be replaced by E g(Γ), Γ a standard Gaussian vector; this multiplies both sides by E|Γ|^{−1}. Let Z_j = s_jΓ_j. We use |Z|^{−3} = c∫₀^∞t^{1/2}e^{−t|Z|²}dt. Let
 y_j = 2ts_j²/(1+2ts_j²), Π(t) = ∏_j(1+2ts_j²)^{−1/2}, v_j = s_j²/(1+2ts_j²) = y_j/(2t).
Then E F(Z₁,Z_n)e^{−t|Z|²} = Π(t)·E F(Z̃₁,Z̃_n), where Z̃₁, Z̃_n are independent, centred, Gaussian with the variances v₁ ≥ v_n.
 *Left side.* v₁−v_n = (s₁²−s_n²)/((1+2ts₁²)(1+2ts_n²)) = (1−s_n²/s₁²)·y₁(1−y_n)/(2t), and y₁ ≥ y_n. So
 E(g₁−g_n)(Γ) ≥ (c/2)(1−s_n²/s₁²)∫t^{−1/2}Π·y_n(1−y_n)dt.
 *Right side.* E(Z̃_n²−Z̃₁²)_+ does not increase if v₁ increases. So it is at most its value for v₁ = v_n, which is v_n·½E|N₁²−N₂²| = v_n·½E|N₁−N₂|·E|N₁+N₂| = (2/π)v_n (N₁, N₂ independent standard Gaussian variables). So E(g_n−g₁)_+(Γ) ≤ (c/2)(2/π)∫t^{−1/2}Π·y_ndt.
 *An identity.* y_j′ = y_j(1−y_j)/t and Π′/Π = −Σ_jy_j/(2t). The function t^{1/2}Πy_n vanishes at 0 and at ∞ (n ≥ 2). So 0 = ∫(t^{1/2}Πy_n)′dt = ½∫t^{−1/2}Πy_n(3−2y_n−Σ_jy_j)dt. As Σ_jy_j ≥ ny_n, (n+2)∫t^{−1/2}Πy_n²dt ≤ 3∫t^{−1/2}Πy_ndt, that is
 ∫t^{−1/2}Πy_n(1−y_n)dt ≥ ((n−1)/(n+2))∫t^{−1/2}Πy_ndt. The three facts give (2.1). ∎

**Proof of Lemma 9.** Let f = ρ_{K₀}^{n−1}, a = min f; so a ≤ f ≤ a(1+κ), κ = e^{(n−1)τ₀}−1. For T ∈ SL(n) let 𝔣(T) = ∫_{K₀}|Tx|^{−1}dx, with the singular values s₁ ≥ … ≥ s_n of T. The set 𝒯 = {T ∈ SL(n): s₁ ≤ e^{x₀}s_n} is compact, 𝔣 is continuous. Let T be a maximum point of 𝔣 on 𝒯.
 *Claim: s₁ < e^{x₀}s_n.* Suppose that s₁ = e^{x₀}s_n. Let s₁ have the multiplicity p and s_n the multiplicity p′. 𝔣(UT) = 𝔣(T) for orthogonal U, and we may rotate K₀. So let T = diag(s_j). Let A be the diagonal matrix with the entries −1/p in the first p places, 1/p′ in the last p′ places, 0 elsewhere. Then tr A = 0, and e^{ηA}T ∈ 𝒯 for small η > 0. The derivative of 𝔣(e^{ηA}T) at η = 0 is
 −∫_{K₀}|Tx|^{−3}⟨ATx,Tx⟩dx = (1/(pp′))Σ_{i≤p, j>n−p′}∫_{K₀}|Tx|^{−3}(s_i²x_i²−s_j²x_j²)dx,
and in polar coordinates each term is a positive constant times ∫f·(g_i−g_j), with s_i = s₁, s_j = s_n. By (2.1) and the hypothesis on x₀
 ∫f(g_i−g_j) ≥ a[∫(g_i−g_j)−κ∫(g_j−g_i)_+] ≥ a[(π(n−1)/(2(n+2)))(1−e^{−2x₀})−κ]∫(g_j−g_i)_+ > 0.
So 𝔣 is not maximal at T, a contradiction.
 *End.* T is an interior point of 𝒯 in SL(n), so the derivative of 𝔣 in every direction A with trace 0 vanishes: ∫_{K₀}|Tx|^{−3}Tx⊗Tx dx is a multiple of Id. With K = TK₀ and polar coordinates this is E[ρ_K^{n−1}w⊗w] ∈ ℝ·Id. With b = min ρ_{K₀}: bB ⊂ K₀ ⊂ be^{τ₀}B, so b s_nB ⊂ K ⊂ be^{τ₀}s₁B and max ρ_K/min ρ_K ≤ e^{τ₀}s₁/s_n ≤ e^{τ₀+x₀}. ∎

*Remarks.* Convexity of K₀ is not used. The constant in (2.1) is the best one: if all s_j → 1, the estimates in the proof become equalities in the limit. The constant in Lemma 9 is asymptotically the best one for star bodies and κ → 0 (numerical evidence for n = 3 with the extremal set {|w₃| > |w₁|}, test 4; not needed here).

## 3. Three inequalities for solutions

Let K solve Problem 5, E[ρ_K^{n−1}w⊗w] ∈ ℝ·Id, max ρ_K/min ρ_K ≤ R = e^τ, R > 1. Put r = ρ_K^{n−1}/∫ρ_K^{n−1}, G = ℛr. As |K∩u^⊥| is a constant times G(u), a dilation of K gives h_K = 1/G. Let
 ψ = log h_K = −log G, φ = log ρ_K, δ = ψ−φ ≥ 0, q = R^{n−1}, M = max r, m = min r.
All these functions are Lipschitz (1/ρ_K is the support function of K°). ∫r = ∫G = 1, so m ≤ 1 ≤ M ≤ qm ≤ q. We have max h_K = max ρ_K, min h_K = min ρ_K. So 0 ≤ δ ≤ τ; and min h_K = 1/max G ≤ 1, so h_K = 1/G ≤ R. The function x/(1−e^{−x}) increases, hence
 (3.0) δ ≤ C·G(1−e^{−δ}), C := Rτ/(1−e^{−τ}).
Let r_k be the projection of r to ℋ_k, a_k = ‖r_k‖₂². K is symmetric and r₂ = 0, so r = 1+Σ_{k≥4 even}r_k, G = 1+Σμ_kr_k. Let X² = ∫(r−1)² = Σa_k. As r is Lipschitz, ΣE_ka_k = ∫|∇r|² < ∞.

**Pointwise inequality.** For almost every u ∈ S
 (3.1) 1−e^{−δ} ≤ ⟨∇ψ,∇φ⟩.
*Proof.* Let u be a point where h_K and P = 1/ρ_K = h_{K°} are differentiable. x = h_Ku+∇h_K is a boundary point of K, y = Pu+∇P one of K°. So 1 ≥ ⟨x,y⟩ = h_KP+⟨∇h_K,∇P⟩ = e^δ(1−⟨∇ψ,∇φ⟩). ∎

**(II).** 𝓔 := −(1/(n−1))Σ_kE_kμ_ka_k satisfies ∫Gr⟨∇ψ,∇φ⟩ = 𝓔 and
 (3.2) ∫Gr(1−e^{−δ}) ≤ 𝓔, ∫δr ≤ C𝓔.
*Proof.* ∇ψ = −∇G/G, ∇φ = ∇r/((n−1)r). So Gr⟨∇ψ,∇φ⟩ = −⟨∇G,∇r⟩/(n−1), and ∫⟨∇G,∇r⟩ = ΣE_kμ_ka_k. Use (3.1) and (3.0). ∎

**(I).** With ℓ(t) = (log t)/(t−1), ℓ(1) = 1:
 (3.3) ℓ(M)Σa_k+(n−1)Σμ_ka_k−(n−1)(M−1)(R/2)Σμ_k²a_k−(n−1)((q−M)/M)C𝓔 ≤ 0.
*Proof.* log r = (n−1)φ−const = −(n−1)log G−(n−1)δ−const. Test with r−1:
 ∫(r−1)log r = −(n−1)∫(r−1)log G−(n−1)∫(r−1)δ.
ℓ decreases, so (r−1)log r = ℓ(r)(r−1)² ≥ ℓ(M)(r−1)². Let g = G−1 and log G = g−η, η = g−log(1+g). Then 0 ≤ η ≤ g²/2 for g ≥ 0 and η ≤ g²/(2G) for g < 0; so 0 ≤ η ≤ Rg²/2, and
 −∫(r−1)log G = −Σμ_ka_k+∫(r−1)η ≤ −Σμ_ka_k+(M−1)(R/2)Σμ_k²a_k.
As δ ≥ 0, −∫(r−1)δ ≤ ∫(1−r)_+δ ≤ ((1−m)/m)∫rδ, and (1−m)/m ≤ (q−M)/M because m ≥ M/q. Use (3.2). ∎

**(III).** If nτ < 1, then with A₃ := (n−1)²(R+(n−1)C)/(1−nτ)
 (3.4) ΣE_ka_k = ∫|∇r|² ≤ M·A₃·𝓔.
*Proof.* |∇r|² = (n−1)²r²|∇φ|² ≤ (n−1)²M·r|∇φ|². As φ = ψ−δ,
 ∫r|∇φ|² = ∫r⟨∇ψ,∇φ⟩−∫r⟨∇δ,∇φ⟩.
The first term is ∫G^{−1}·Gr⟨∇ψ,∇φ⟩ ≤ R𝓔, because Gr⟨∇ψ,∇φ⟩ ≥ 0 by (3.1). For the second one let r = c₁P^{−(n−1)}, so −r∇φ = c₁P^{−n}∇P. The 1-homogeneous extension of P = h_{K°} is convex; so ΔP+(n−1)P ≥ 0 in the sense of distributions, that is ∫⟨∇F,∇P⟩ ≤ (n−1)∫FP for Lipschitz F ≥ 0. With F = δP^{−n} ≥ 0
 −∫r⟨∇δ,∇φ⟩ = c₁∫P^{−n}⟨∇δ,∇P⟩ = c₁∫⟨∇F,∇P⟩+nc₁∫δP^{−n−1}|∇P|² ≤ (n−1)∫δr+n∫δr|∇φ|² ≤ (n−1)C𝓔+nτ∫r|∇φ|². ∎

## 4. The quadratic form

Let λ ≥ 0, and λ = 0 if nτ ≥ 1. Add λ times (3.4) to (3.3), and insert 𝓔 = −(1/(n−1))ΣE_kμ_ka_k:
 (4.1) Σ_{k≥4 even}B_k(M,λ)a_k ≤ 0,
 B_k(M,λ) = ℓ(M)+(n−1)μ_k−(n−1)(M−1)(R/2)μ_k²+E_kμ_k[((q−M)/M)C+λMA₃/(n−1)]+λE_k.
If for the actual value of M ∈ [1,q] there is a λ ≥ 0 with B_k(M,λ) > 0 for all even k ≥ 4, then all a_k vanish, r = 1, ρ_K is constant, and K is a ball.

For k ≡ 0 (mod 4), μ_k > 0, and the good sign of (n−1)μ_k is important (k = 4 is the harmonic with the largest |μ_k|). The dangerous degrees are k = 6, 10, 14, ….

## 5. The criterion

Let A₁ = (q−1)C, λ₀ ≥ 0, a = A₁+λ₀A₃/(n−1), and for k = 6, 10, 14, …
 B_k = 1−(n−1)|μ_k|−aE_k|μ_k|+λ₀E_k,
 D_k = 1−q(n−1)|μ_k|·(1+(q−1)(R/2)|μ_k|)−(q−1)(λ₀A₃/(n−1))E_k|μ_k|.

**Proposition 5.1.** Suppose that nτ < 1 or λ₀ = 0, that (q−1)(R/2)μ₄ ≤ 1, D₆ > 0, and for every k = 6, 10, 14, … either B_k > 0 and D_k ≥ 0, or λ₀ > 0 and qa|μ_k| ≤ λ₀. Then every solution K of Problem 5 with E[ρ_K^{n−1}w⊗w] ∈ ℝ·Id and max ρ_K/min ρ_K ≤ R is a ball.

*Proof.* Let θ = (q−M)/(M(q−1)) ∈ [0,1] and λ = θλ₀. We show B_k(M,λ) > 0. Note
 1−θ = q(M−1)/(M(q−1)), ℓ(M) ≥ 1/M (with > for M > 1), 1/M−θ = (M−1)/(M(q−1)), ((q−M)/M)C = θA₁.
 *k ≡ 0 (mod 4).* B_k(M,λ) ≥ ℓ(M)+(n−1)μ_k(1−(q−1)(R/2)μ_k) > 0, since μ_k ≤ μ₄.
 *k ≡ 2 (mod 4), first case.* Subtract θB_k:
 B_k(M,λ) = θB_k+(ℓ(M)−θ)−(1−θ)(n−1)|μ_k|−(n−1)(M−1)(R/2)μ_k²−θ(M−1)(λ₀A₃/(n−1))E_k|μ_k|.
With θ(M−1) = (q−M)(M−1)/(M(q−1)) and M ≤ q the terms after θB_k are at least ((M−1)/(M(q−1)))·D_k ≥ 0, with strict inequality for the sum if M > 1. If M = 1, then θ = 1 and B_k(1,λ₀) = B_k > 0.
 *k ≡ 2 (mod 4), second case.* As (M−1)λ₀A₃/(n−1) ≤ (q−1)a,
 B_k(M,λ) ≥ ℓ(M)−(n−1)|μ_k|−(n−1)(M−1)(R/2)μ_k²+θE_k(λ₀−qa|μ_k|) ≥ (1/M)[1−q(n−1)|μ_k|(1+(q−1)(R/2)|μ_k|)] ≥ D₆/M > 0. ∎

|μ_k| decreases to 0; so for given n, R, λ₀ > 0 only finitely many k have to be checked.

## 6. The numbers in Theorem 6(a)

**n = 3, 4, 5.** All quantities except τ are rational if R, λ₀ are; τ = log R enters only through upper bounds, and we use τ ≤ d−d²/2+d³/3, d = R−1. `code_blind_A4/certificate.py` checks Proposition 5.1 in exact rational arithmetic:

| n | R | λ₀ | first case for k = | second case for k ≥ | min B_k | min D_k |
|---|---|---|---|---|---|---|
| 3 | 1.0036 | 0.00282 | 6, 10, …, 46 | 50 | 0.0107 (k = 22) | 0.368 |
| 4 | 1.0185 | 0.003185 | 6, 10, …, 30 | 34 | 0.0140 (k = 14) | 0.528 |
| 5 | 1.0335 | 0.00069 | 6, 10, …, 54 | 58 | 0.0273 (k = 6) | 0.631 |

**n = 6, λ₀ = 0.** |μ_k| = 3/((k+1)(k+3)), E_k|μ_k| = 3−9/((k+1)(k+3)). So B_k = 1−3A₁−(15−9A₁)/((k+1)(k+3)). For R = 1.044: q = 1.24023…, C ≤ e^{3τ/2} < 1.0668 (see below), A₁ < 0.2563, so B_k increases in k, and B₆ > 1−15/63−(180/63)·0.2563 > 0.029. D_k ≥ D₆ > 0.70, and (q−1)(R/2)μ₄ < 0.02.

**n ≥ 7, λ₀ = 0, q = 1+n²/140.** τ/(1−e^{−τ}) = e^{τ/2}(τ/2)/sinh(τ/2) ≤ e^{τ/2}, so C ≤ e^{3τ/2}.
 *Monotonicity.* E_{k+2}|μ_{k+2}| ≤ E_k|μ_k| is equivalent to (k+1)(k+2)(k+n) ≤ k(k+n−2)(k+n−1), that is to (n−6)k(k+n) ≥ 2n, which is true for n ≥ 7, k ≥ 6. So B_k ≥ B₆, D_k ≥ D₆ for k ≥ 6.
 *Bound of τ.* τ = log(1+n²/140)/(n−1). The derivative of log(1+x²/140) is at most 140^{−1/2} < 0.0846, and log 1.35 < 0.3002 < 6·0.0846. So τ ≤ 0.0846 for all n ≥ 7, and C < 1.1354. (3.4) is not used, because λ₀ = 0.
 *B₆.* E₆|μ₆| = 90(n+4)/((n−1)(n+1)(n+3)), so
 B₆ = 1−15/((n+1)(n+3))−(9/14)·C·(n²/(n²−1))·((n+4)/(n+3)).
 n ≥ 8: B₆ ≥ 1−15/99−(9/14)·1.1354·(64/63)(12/11) > 0.039. n = 7: C ≤ 1.35^{1/4} < 1.0780, B₆ ≥ 1−15/80−(9/14)·1.0780·(49/48)(11/10) > 0.034.
 *D₆ and μ₄.* q(n−1)|μ₆| = 15/((n+1)(n+3))+(15/140)n²/((n+1)(n+3)) < 0.295, (q−1)(R/2)|μ₆| < 0.02, so D₆ > 0.69; (q−1)(R/2)μ₄ = (3R/280)·n²/(n²−1) < 1. ∎

This proves Theorem 6(a) with the stated numbers. ∎

*Remarks.* (1) The largest R for which the criterion works (floating point) is 1.0036, 1.0187, 1.0345, 1.0455 for n = 3, 4, 5, 6; so there is little room in the stated numbers for this method. The method itself is not optimal: for smooth bodies near the ball δ ≈ ½|∇φ|², and (3.1) loses a factor 2. (2) For large n the condition is (q−1)·90/n² < 1−o(1). So 140 may be replaced by every number > 90 if n is large (floating point: by 134.5 for n = 7, 109.7 for n = 20, 97.7 for n = 100).

## 7. The numbers in Theorem 6(b)

Let d_BM(K,B) ≤ 1+ε_n. Then for some T₀ the body K₀ = T₀K has max ρ/min ρ ≤ 1+ε_n =: e^{τ₀}. Let e^{x₀} = R_n/(1+ε_n) > 1. If
 (7.1) 1−((1+ε_n)/R_n)² > (2(n+2)/(π(n−1)))·((1+ε_n)^{n−1}−1),
then Lemma 9 gives T such that TK₀ satisfies the hypotheses of (a). TK₀ solves Problem 5 (Section 1), so TK₀ is a ball and K is an ellipsoid. It remains to verify (7.1).

| n | R_n | ε_n | left side | right side |
|---|---|---|---|---|
| 3 | 1.0036 | 0.0013 | 0.004578 | 0.004141 |
| 4 | 1.0185 | 0.0062 | 0.024007 | 0.023829 |
| 5 | 1.0335 | 0.0099 | 0.045149 | 0.044777 |
| 6 | 1.044 | 0.0116 | 0.061106 | 0.060465 |
| 7 | 1.35^{1/6} | 3/245 | 0.072901 | 0.072342 |

(exact arithmetic in `certificate.py`; there also n = 7, …, 300.)

**n ≥ 8.** Let s = 3(n−1)/(5n²) ≤ 0.0657. Then (1+ε_n)^{n−1}−1 ≤ e^s−1 ≤ 1.0337s, so the right side of (7.1) is at most (2/π)(3/5)·1.0337·(n+2)/n² ≤ 0.3949·1.25/n < 0.494/n. Further log(1+n²/140) ≥ log(1+64/140) > 0.3764, so x₀ ≥ 0.3764/n−0.6/n² ≥ 0.3014/n, and the left side is 1−e^{−2x₀} ≥ (0.6028/n)(1−0.3014/n) > 0.58/n. ∎

*The uniform bound.* 1/(90n²) ≤ ε_n: for n = 3 1/810 < 0.00124 < 0.0013; for n = 4, 5, 6 1/(90n²) < 0.0007 < ε_n; for n ≥ 7 1/90 < 3/5. ∎

## 8. Tests (evidence only)

The programs are in `code_blind_A4/`. `certificate.py` is part of the proof for n = 3, 4, 5 (exact arithmetic); the others are only tests.
1. *The criterion* (`check_criterion.py`). B_k(M,λ) of (4.1) was evaluated directly for 401 values of M ∈ [1,q] and all even k ≤ 4000, independently of Proposition 5.1 and of `certificate.py`. The minima over M and k are 0.01075, 0.01406, 0.02732, 0.02979 for n = 3, 4, 5, 6, at M = 1 and k = 22, 14, 6, 6, as in Section 6. For 7 ≤ n ≤ 400 and q = 1+n²/140 all values are positive.
2. *True non-trivial solutions* (`check_radon.py`). The proofs of (3.1)–(3.4) and (4.1) do not use n ≥ 3, and for n = 2 there are non-elliptic solutions: the Radon curves. Six of them (ℓ_p in the quadrants 1, 3 and ℓ_{p′} in the quadrants 2, 4, 1.7 ≤ p ≤ 3), moved to the position r₂ = 0, satisfy all the inequalities. Left side/right side is 0.49 to 0.62 in (3.2) and 0.49 to 0.56 in (3.4). As (3.3) predicts, the harmonics of degree k ≡ 0 (mod 4) are much smaller than the others.
3. *Arbitrary convex bodies* (`check_bodies.py`). (3.1) and the inequality ∫r|∇φ|² ≤ ∫r⟨∇ψ,∇φ⟩+(n−1)∫δr+n∫δr|∇φ|² behind (3.4) hold for every convex body. They were tested for 160 bodies of revolution with vertices, flat parts and corners, n = 3, 4, 5, 8: the quotient right side/left side of the second one is between 1.14 and 7.5. *An apparent contradiction, explained:* the first run gave a violation of (3.1) by 0.09. The cause was an error in the program: the intersections of two bodies were built with a discontinuous radial function, so they were not convex. With the corrected bodies the smallest value of ⟨∇ψ,∇φ⟩−(1−e^{−δ}) is −1·10^{−16}.
4. *Lemma 9* (`check_lemma9.py`). (2.1) for 4000 random s, n = 3, 4, 6, 10, 30: left side/right side ≥ 1.0003, and close to 1 only for s close to (1,…,1). For rotation invariant star bodies with ρ^{n−1} ∈ {1,1+κ} (n = 3, 5, 10) the necessary log(s₁/s_n) is 0.59 to 0.91 of the smallest x₀ allowed by the lemma. For n = 3 and ρ² = 1+κ on {|w₃| > |w₁|}, 1 elsewhere, it is 0.9966 of it for κ = 0.0026.

## 9. Literature (searched 13:48–13:53 PT, after the proofs were on file at 13:46 PT)

- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, arXiv:2101.08384 (2021): for n ≥ 3 a solution of Problem 5 or 8 that is *sufficiently close* to the ball in the Banach–Mazur distance is an ellipsoid. Checked in the text (the theorem, Sections 3–7, and a search for key words in the rest): no numerical value of the distance is given. Their proof for Problem 5 uses the isotropic position (second moments of K, Section 4), an estimate of h_K−ρ_K by the Hardy–Littlewood maximal function (Lemma 2) and a contraction argument with "δ small enough" (Lemma 3). The proof here is different: another position, integration by parts instead of the maximal function, and only quadratic expressions, so the constants stay explicit.
- The parts A and A3 of this target treat all K for n ≥ n₀, without a value of n₀. They say nothing for a given dimension.
- No explicit neighbourhood was found. Queries: arXiv, "Busemann–Petty" with "fifth" (1 result, the paper above), with "neighborhood" in the abstract (0), "intersection body" with "polar" in the abstract (7), the 12 newest papers with "Busemann–Petty" in the abstract; two web searches. (A first set of three arXiv queries was empty because of an http redirect; it was repeated.) No result came from a copy of this repository.
- *Verdict:* the explicit numbers of Theorem 6 and Lemma 9 are new as far as I can tell. The local theorem itself, without numbers, is the theorem of 2021.

## 10. Where the hypotheses enter

- *n ≥ 3.* For n = 2 one has |μ_k| = 1 for all k, so B_k ≤ 0 for k = 6, 10, …, and the theorem is false: Radon curves close to the circle solve Problem 5.
- *The position.* Without it a₂ appears in (4.1), and for λ = 0 its coefficient is ℓ(M)−1−… ≤ 0. This must be so, since ellipsoids are solutions.
- *Convexity of K* is used in h_K ≥ ρ_K, in (3.1), and through ΔP+(n−1)P ≥ 0 in (3.4). No smoothness of K is assumed.
