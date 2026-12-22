Curated by Paata Ivanisvili

# Blind reconstruction A5: Problem 8 near the ball, with explicit neighbourhoods, in every dimension n ≥ 3

**State of this file: FINAL, 22 December 2026, 13:58 PT** (work began at 13:36 PT). Statements: `blind_statements_A5.md`, md5 860bb196e27def7417f8de1eba38cedb.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 10(a)** | **VALID, with the numbers of the statement**; the proof gives more (Theorem A) | 1 | Sections 1, 2 |
| **Theorem 10(b)** | **VALID, with the numbers of the statement**; the proof gives more (Theorem B) | 1 | Sections 3, 4 |

*Corrections to the statement:* none.

**Theorem A (contains (a)).** Let n ≥ 3 and let K ⊂ ℝⁿ be an origin-symmetric convex body that solves Problem 8. Suppose that E[ρ_K^{n−1}w⊗w] is a multiple of the identity and that max ρ_K/min ρ_K ≤ 1+η_n, where
 η_n = min{1/(7n), (8/5)(log n)/n²}.
Then K is a ball.

For 3 ≤ n ≤ 41 the minimum is 1/(7n), for n ≥ 42 it is (8/5)(log n)/n² [11.2·log 41 > 41, 11.2·log 42 < 42, and (log n)/n decreases for n ≥ 3]. As 1/21 > 0.025, 1/(7n) > 1/(11n) and (8/5)log 42 > 4, η_n > R_n−1 for every n ≥ 3.

**Theorem B (contains (b)).** Let n ≥ 3 and let K ⊂ ℝⁿ be an origin-symmetric convex body that solves Problem 8. If d_BM(K,B) ≤ 1+ε′_n, where
 ε′_n = min{1/(4n(n+6)), 2.65(log n)/n³},
then K is an ellipsoid.

ε′_n ≥ ε_n for every n ≥ 3: 1/108 > 0.009; for n ≥ 44, 2.65 log n > 10; for 3 ≤ n ≤ 43, n²/(n+6) ≤ 10.6 log n, because the difference n²/(n+6)−10.6 log n is convex in n and negative for n = 3 and n = 43, so ε′_n = 1/(4n(n+6)).

## 0. What was read; route

*Read:* the rules, the statement file, and the three allowed files `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` (13:36 PT). The proof below uses from them only the notation, the multipliers of the spherical Radon transform, and the remark that the position (a) is the one of a critical point of T ↦ ∫_K|Tx|^{−1}dx; the chain of deficits of `constructor_A2.md` is not used.
*Not opened:* the hints, and all files on A4 and A5. The statement file allows Lemma 9 of `blind_statements_A4.md`; the task forbids the blind files on A4. I did not open that file; Lemma 3 below is my own substitute. *Earlier contact:* on the same day I wrote the blind reconstruction of `constructor_A.md` (high dimensions, Problem 5), and I audited a file on Problems 5 and 8 in another folder. I had not seen any version of Theorem 10.
*Deviation from the rules:* at 13:58 PT, when the text was finished, I ran `git status` on the target folder to check which files I had written. Its output showed the names of other new and changed files of the folder. I opened none of them, and nothing in this report was changed afterwards except this paragraph and the time in the header.

*Route.* By the Alexandrov–Fenchel inequality the mixed volumes V_j = V(K[j],B[n−j]) form a log-concave sequence. Comparing V₂/V₁ with V_n/V_{n−1} one gets an energy inequality for h_K in which the density of S_K enters linearly; it holds for every convex body, without a remainder and without smoothness. For a solution of Problem 8 the right side is a covariance of h_K and G^{n+1}, G = the normalized section function. In the position (a), G−1 has only harmonics of degree ≥ 4. Degree 4 has the good sign, and in the degrees ≥ 6 the multiplier is small. The nonlinear terms are absorbed, since max ρ_K/min ρ_K is close to 1.

**Notation.** ‖·‖ is the norm of L²(σ), κ_n = |B|, f_k the projection of f ∈ L²(σ) to the spherical harmonics of degree k; −Δ = k(k+n−2) on them. 𝓡f(u) is the mean of f over S∩u^⊥. On harmonics of even degree k, 𝓡 = λ_k with
 λ₂ = −1/(n−1), λ₄ = 3/((n−1)(n+1)), λ₆ = −15/((n−1)(n+1)(n+3)), |λ_{k+2}| = |λ_k|(k+1)/(n+k−1) < |λ_k|.
Lebesgue measure on S is nκ_nσ.

---

## 1. Two consequences of the Alexandrov–Fenchel inequality

**Proposition 1.** *Let n ≥ 3, let K ⊂ ℝⁿ be a convex body with 0 in its interior, S_K = nκ_nf·σ with f ∈ L¹(σ), and let h = h_K, E h = 1, u = h−1. Put χ = −E[uf]/E f. Then χ < 1 and*

E|∇h|² − (n−1)E u² ≤ (n−1)χ, (1.1)
Eρ_K^n ≥ (1−χ)ⁿ ≥ 1−nχ. (1.2)

*Proof.* Let V_j = V(K[j],B[n−j]) > 0. By the Alexandrov–Fenchel inequality V_j² ≥ V_{j−1}V_{j+1}, 1 ≤ j ≤ n−1; so V_j/V_{j−1} does not increase in j. We have
 V₀ = κ_n, V₁ = κ_nE h = κ_n, V_{n−1} = (1/n)S_K(S) = κ_nE f, V_n = |K| = (1/n)∫h dS_K = κ_nE[hf], and V_n = κ_nEρ_K^n,
 V₂ = κ_n(E h²−E|∇h|²/(n−1)).
The last formula: for smooth h the mixed area measure S(K,B,…,B) has the density (Δh+(n−1)h)/(n−1) with respect to nκ_nσ; integrate by parts. In general take smooth convex bodies K_i → K. Then h_i → h uniformly, ∇h_i → ∇h almost everywhere (convex functions), and |∇h_i| is bounded.
Put q = V_n/V_{n−1} = E[hf]/E f = 1−χ; q > 0, so χ < 1. From V₂/V₁ ≥ q: 1+E u²−E|∇h|²/(n−1) ≥ 1−χ, which is (1.1). From V_j/V_{j−1} ≥ q for all j: V_n ≥ V₀qⁿ, which is the first part of (1.2); the second one is Bernoulli's inequality. ∎

(1.1) has an exact meaning: the left side is Σ_k(k−1)(k+n−1)‖u_k‖².

---

## 2. Proof of Theorem A

Let K be as in Theorem A, η = η_n, Q = (1+η)^{n−1}, θ = Q−1. Dilations change neither the hypotheses nor the claim, so let E h = 1, h = h_K, u = h−1, ρ = ρ_K. u is even. We show u = 0.

**2.0. Numbers.** (n−1)η ≤ 1/7 and (e^z−1)/z increases, 7(e^{1/7}−1) < 1.0755. So
 Q ≤ e^{1/7} < 1.154, θ < 0.154, θ ≤ 1.0755(n−1)η. (2.1)
For a body with K = −K, min h = min ρ =: m and max h = max ρ ≤ (1+η)m. As E h = 1, m ≤ 1 ≤ (1+η)m. So −η ≤ u ≤ η, m ≥ 1/(1+η). Let N = Eρ^{n−1}; N ≥ m^{n−1} ≥ 1/Q.

**2.1. The harmonics of ρ^{n−1}.** Write
 ρ^{n−1} = 1+(n−1)u+Ψ−D, Ψ = (1+u)^{n−1}−1−(n−1)u ≥ 0, D = h^{n−1}−ρ^{n−1} ≥ 0,
and x = ‖u‖, y = ‖Σ_{k≥4}u_k‖, y₆ = ‖Σ_{k≥6}u_k‖, p = ‖Ψ−D‖/(n−1). For k ≥ 2: (ρ^{n−1})_k = (n−1)u_k+(Ψ−D)_k. The hypothesis on E[ρ^{n−1}w⊗w] says (ρ^{n−1})₂ = 0. So ‖u₂‖ ≤ p and
 x² = ‖u₂‖²+y² ≤ p²+y². (2.2)

**2.2.** *With χ from Proposition 1,* p² ≤ 0.096x²+(0.162/n)χ. (2.3)
*Proof.* |Ψ−D| ≤ max(Ψ,D), so ‖Ψ−D‖² ≤ ‖Ψ‖²+‖D‖².
By Taylor's formula Ψ ≤ ½(n−1)(n−2)(1+η)^{n−3}u², so ‖Ψ‖/(n−1) ≤ ½(n−2)ηQx ≤ (Q/14)x and ‖Ψ‖²/(n−1)² ≤ 0.0068x².
0 ≤ D ≤ max ρ^{n−1}−min ρ^{n−1} ≤ m^{n−1}θ ≤ θ, so ‖D‖² ≤ θE D. For 0 < ρ ≤ h, hⁿ−ρⁿ = ∫_ρ^h ns^{n−1}ds ≥ (nρ/(n−1))(h^{n−1}−ρ^{n−1}), so D ≤ ((n−1)(1+η)/n)(hⁿ−ρⁿ). By Taylor's formula and (1.2)
 E(hⁿ−ρⁿ) ≤ 1+½n(n−1)(1+η)^{n−2}x²−(1−nχ) = n[½(n−1)(1+η)^{n−2}x²+χ].
Hence ‖D‖²/(n−1)² ≤ (θ/(n−1))(1+η)[½(n−1)(1+η)^{n−2}x²+χ] = ½θQx²+(θ(1+η)/(n−1))χ. Here ½θQ ≤ 0.0889, and θ(1+η)/(n−1) ≤ 1.0755·(22/21)/(7n) ≤ 0.162/n. ∎

**2.3.** *χ ≥ 0, and with κ = 0.63*
 χ ≤ (15Q/(n+3))y₆²+3Q·yp+κ(y+p)². (2.4)
*Proof.* As u has no harmonics of degree 0 and 1, the left side of (1.1) is ≥ 0, so χ ≥ 0.
The section function of K is κ_{n−1}𝓡(ρ^{n−1}) = κ_{n−1}N·G, G = 𝓡(ρ^{n−1}/N), E G = 1. Since K solves Problem 8, f = c₁G^{n+1} with a constant c₁. So χ = −E[uG^{n+1}]/E G^{n+1} ≤ −E[uG^{n+1}], because E G^{n+1} ≥ 1.
Let G = 1+γ and τ = (n+1)γ. Then γ₀ = 0, γ₂ = 0, and γ_k = (λ_k/N)((n−1)u_k+(Ψ−D)_k) for k ≥ 4. By Bernoulli's inequality and 1+γ ≤ e^γ
 G^{n+1} = 1+τ+Φ, 0 ≤ Φ ≤ e^τ−1−τ ≤ C_*τ², C_* = (e^{τ_*}−1−τ_*)/τ_*², τ_* := (n+1)θ ≥ sup τ;
for G ≤ max ρ^{n−1}/N ≤ Q, and (e^τ−1−τ)/τ² increases on ℝ. As E u = 0 and u ≥ −η,
 −E[uG^{n+1}] = −E[uτ]−E[uΦ] ≤ −E[uτ]+ηC_*E τ². (2.5)
*Linear term.* −E[uτ] = −((n+1)/N)Σ_{k≥4}λ_k[(n−1)‖u_k‖²+E u_k(Ψ−D)_k]. Since λ₄ > 0 and |λ_k| ≤ |λ₆| for k ≥ 6, −(n²−1)Σ_{k≥4}λ_k‖u_k‖² ≤ (n²−1)|λ₆|y₆² = 15y₆²/(n+3). Since |λ_k| ≤ λ₄ for k ≥ 4, the other part is at most (n+1)λ₄·y·(n−1)p = 3yp. With 1/N ≤ Q: −E[uτ] ≤ Q(15y₆²/(n+3)+3yp).
*Quadratic term.* E τ² ≤ (n+1)²λ₄²N^{−2}((n−1)y+(n−1)p)² ≤ 9Q²(y+p)².
*The number ηC_*.* **ηC_* ≤ 0.052.** For 3 ≤ n ≤ 41, η = 1/(7n) and by (2.1) τ_* ≤ 1.0755(n²−1)/(7n) ≤ s := 0.15365n; so ηC_* ≤ (e^s−1−s)/(7ns²) = 0.02195·(e^s−1−s)/s³. The last quotient is Σ_{j≥2}s^{j−3}/j!, a convex function of s > 0; at the ends s = 0.46095 and s = 6.29965 of the range it is < 1.28 and < 2.15. So ηC_* < 0.048. For n ≥ 42, η = (8/5)(log n)/n² and τ_* ≤ 1.0755·1.6·log n =: s, s = 1.7208 log n; so ηC_* ≤ (1.6 log n/n²)e^s/s² ≤ 0.5404·n^{−0.2792}/log n ≤ 0.051.
Hence 9Q²ηC_* ≤ 9·1.332·0.052 < 0.63, and (2.4) follows. ∎

**2.4. Conclusion.** The numbers (k−1)(k+n−1) increase in k; they are n+1, 3(n+3), 5(n+5) for k = 2, 4, 6. By (1.1)
 3(n+3)(y²−y₆²)+5(n+5)y₆² ≤ (n−1)χ.
Insert (2.4). As 15Q(n−1)/(n+3) < 17.4 ≤ 2n+16, the term with y₆² on the right is at most (5(n+5)−3(n+3))y₆². So
 3(n+3)y² ≤ (n−1)[3Q·yp+κ(y+p)²]. (2.6)

*Let y > 0, v = p/y.* From (2.3), (2.2), (2.4) and y₆ ≤ y
 v² ≤ 0.096(1+v²)+(0.162/n)[15Q/(n+3)+3Qv+κ(1+v)²], (2.7)
and (2.6) says 3(n+3)/(n−1) ≤ 3Qv+κ(1+v)² ≤ 3.462v+0.63(1+v)². (2.8)
 (i) 3 ≤ n ≤ 9. In (2.7) 0.162/n ≤ 0.054 and 15Q/(n+3) ≤ 2.885: 0.8699v² ≤ 0.2550v+0.2859, so v < 0.74, and the right side of (2.8) is < 4.47. But 3(n+3)/(n−1) ≥ 4.5 for n ≤ 9.
 (ii) n ≥ 10. In (2.7) 0.162/n ≤ 0.0162 and 15Q/(n+3) ≤ 1.332: 0.8937v² ≤ 0.0766v+0.1278, so v < 0.43, and the right side of (2.8) is < 2.78. But 3(n+3)/(n−1) > 3.
Both cases are contradictions. So y = 0.

*Let y = 0.* Then x ≤ p by (2.2), χ ≤ κp² by (2.4), and (2.3) gives p² ≤ (0.096+0.054·0.63)p² ≤ 0.14p². So p = 0, x = 0, h = 1, and K = B. **This proves Theorem A, and with it Theorem 10(a).** ∎

---

## 3. The position

For a symmetric matrix H let |H| be the Hilbert–Schmidt norm.

**Lemma 2.** *Let H be symmetric with trace 0, |H| ≤ 1/10, and W_t(w) = |e^{tH}w|^{−1}, w ∈ S, 0 ≤ t ≤ 1; W_t′ is the derivative in t. Let c(s) = (1+s²)exp(7s+¼e^{2s}s²). Then*
 (a) −E W_t′ ≥ 2t|H|²·((n−1)/(n(n+2)))·exp(−2|H|−¼e^{2|H|}|H|²);
 (b) E|W_t′| ≤ e^{5|H|}(1+|H|²)|H|·(2/(n(n+2)))^{1/2}.

*Proof.* Let h_i be the eigenvalues of H; Σh_i = 0, |h_i| ≤ |H|.
(a) For a standard Gaussian vector Z, |x|^{−1} = π^{−1/2}∫_0^∞t^{−1/2}e^{−t|x|²}dt gives E|SZ|^{−1} = π^{−1/2}∫_0^∞t^{−1/2}∏_i(1+2ts_i²)^{−1/2}dt for S with singular values s_i. As |Z| and Z/|Z| are independent, with y = 2t
 E W_t = ⟨𝒫_t⟩, 𝒫_t(y) = ∏_i((1+ye^{2th_i})/(1+y))^{−1/2},
where ⟨·⟩ is the mean with respect to the probability density on (0,∞) proportional to y^{−1/2}(1+y)^{−n/2}. Let ℓ(z) = e^z/(1+e^z), z₀ = log y. Then ℓ′(z) = 1/(2+e^z+e^{−z}), so e^{−|v|}ℓ′(z₀) ≤ ℓ′(z₀+v) ≤ e^{|v|}ℓ′(z₀), ℓ′(z₀) = y/(1+y)² ≤ ¼. As Σh_i = 0,
 −(d/dt)log 𝒫_t = Σ_ih_iℓ(z₀+2th_i) = Σ_ih_i[ℓ(z₀+2th_i)−ℓ(z₀)],
which lies between 2t|H|²e^{−2|H|}ℓ′(z₀) and 2t|H|²e^{2|H|}ℓ′(z₀). The upper bound gives log 𝒫_t ≥ −¼e^{2|H|}|H|². So −E W_t′ = ⟨𝒫_t·(−(d/dt)log 𝒫_t)⟩ ≥ 2t|H|²e^{−2|H|}exp(−¼e^{2|H|}|H|²)⟨y/(1+y)²⟩, and ⟨y/(1+y)²⟩ = B(3/2,(n+1)/2)/B(1/2,(n−1)/2) = (n−1)/(n(n+2)).
(b) W_t′ = −⟨Aw,w⟩|e^{tH}w|^{−3}, A = He^{2tH}, and |e^{tH}w|^{−3} ≤ e^{3|H|}. For symmetric A, E⟨Aw,w⟩² = (2|A|²+(tr A)²)/(n(n+2)). Here |A| ≤ e^{2|H|}|H| and 0 ≤ tr A = Σh_i(e^{2th_i}−1) ≤ 2e^{2|H|}|H|². So E⟨Aw,w⟩² ≤ 2e^{4|H|}|H|²(1+2|H|²)/(n(n+2)). Use the Cauchy–Schwarz inequality and (1+2s²)^{1/2} ≤ 1+s². ∎

**Lemma 3.** *Let n ≥ 3, 0 < ε ≤ 1/(27(n+1)), and let K = −K be a convex body with B ⊂ K ⊂ (1+ε)B. There is a symmetric positive definite T with det T = 1 such that E[ρ_{TK}^{n−1}w⊗w] is a multiple of the identity and*
 max ρ_{TK}/min ρ_{TK} ≤ exp(ε(0.556n+1.556)).

*Proof.* Let ω = ρ_K^{n−1}; 1 ≤ ω ≤ (1+ε)^{n−1}. So ω = c̄(1+ϑ) with a constant c̄ > 0 and |ϑ| ≤ ϰ := tanh(½(n−1)log(1+ε)) ≤ ½(n−1)ε. On the compact set 𝓗 = {H symmetric, tr H = 0, |H| ≤ 1/10} the continuous function 𝓕(H) = E[ω(w)|e^Hw|^{−1}] has a maximum, at H₀ say. Let W_t belong to H₀ as in Lemma 2.
*H₀ is an interior point.* 𝓕(H₀) ≥ 𝓕(0) gives E[(1+ϑ)(W₁−W₀)] ≥ 0, so −E∫_0^1W_t′dt ≤ ϰ∫_0^1E|W_t′|dt. By Lemma 2, |H₀|²·(n−1)/(n(n+2))·exp(−2|H₀|−¼e^{2|H₀|}|H₀|²) ≤ ϰe^{5|H₀|}(1+|H₀|²)|H₀|(2/(n(n+2)))^{1/2}, that is (for H₀ = 0 there is nothing to prove)
 |H₀| ≤ ε(n(n+2)/2)^{1/2}c(|H₀|). (3.1)
Now ε(n(n+2))^{1/2} < ε(n+1) ≤ 1/27 and c(1/10) < 2.05; so |H₀| < 0.0262·2.05 < 0.054 < 1/10.
*Position.* Let Q′ be symmetric with trace 0. (e^{H₀}e^{2tQ′}e^{H₀})^{1/2} = e^{H_t} with H_t symmetric, tr H_t = 0, H_t → H₀ as t → 0, and |e^{H_t}w| = |e^{tQ′}e^{H₀}w|. So t ↦ E[ω|e^{tQ′}e^{H₀}w|^{−1}] has a local maximum at t = 0: E[ω(w)⟨Q′e^{H₀}w,e^{H₀}w⟩|e^{H₀}w|^{−3}] = 0. With T = e^{H₀} and polar coordinates this is, up to a positive factor, ∫_{TK}⟨Q′z,z⟩|z|^{−3}dz = 0, and again by polar coordinates E[ρ_{TK}^{n−1}⟨Q′w,w⟩] = 0. As Q′ is arbitrary, E[ρ_{TK}^{n−1}w⊗w] is a multiple of the identity.
*Size of H₀.* For Q′ = H₀ the same condition says E[ωW₁′] = 0. So −E W₁′ ≤ ϰE|W₁′|, and Lemma 2 with t = 1 gives
 |H₀| ≤ ½ε(n(n+2)/2)^{1/2}c(|H₀|) ≤ 0.0131·c(|H₀|). (3.2)
Starting with |H₀| < 0.054 we get successively |H₀| < 0.0193, < 0.0151, and c(0.0151) < 1.112. So √2|H₀| ≤ 0.556·ε(n+1).
*Conclusion.* Let h₁, h_n be the largest and the smallest eigenvalue of H₀. e^{h_n}B ⊂ TB ⊂ TK ⊂ (1+ε)TB ⊂ (1+ε)e^{h₁}B, and h₁−h_n ≤ √2|H₀|. So max ρ_{TK}/min ρ_{TK} ≤ (1+ε)exp(0.556ε(n+1)) ≤ exp(ε(0.556n+1.556)). ∎

---

## 4. Proof of Theorem B

Let d_BM(K,B) ≤ 1+ε, ε = ε′_n. There is T₁ ∈ GL(n) with B ⊂ T₁K ⊂ (1+ε)B, and T₁K solves Problem 8, because the equation is GL(n)-invariant. (n+1)/(4n(n+6)) decreases in n and is 1/27 for n = 3; so ε(n+1) ≤ 1/27, and Lemma 3 applies to T₁K. Let K′ = TT₁K. It solves Problem 8 and has the position of Theorem A, and max ρ_{K′}/min ρ_{K′} ≤ e^ζ, ζ = ε(0.556n+1.556). *We show e^ζ−1 ≤ η_n.*
* n = 3: ζ = 3.224/108 < 0.02986, e^ζ−1 < 0.031 < 1/21.
* 4 ≤ n ≤ 41: ζ ≤ (0.556n+1.556)/(4n(n+6)) ≤ 0.139/n ≤ 0.035, so e^ζ−1 ≤ 1.018ζ ≤ 0.1416/n < 1/(7n) = η_n.
* n = 42: ζ ≤ 24.908/8064 < 0.00309, e^ζ−1 < 0.0031 < 0.00339 < η_n.
* n ≥ 43: ζ ≤ 2.65(log n)(0.556+1.556/43)n^{−2} ≤ 1.57(log n)/n² < 0.0033, so e^ζ−1 ≤ 1.002ζ < 1.58(log n)/n² < η_n.

By Theorem A K′ is a ball, so K is an ellipsoid. **This proves Theorem B, and with it Theorem 10(b).** ∎

---

## 5. Remarks

1. *The dependence on n.* For large n the neighbourhoods are larger than in the statement by a factor of order log n: (log n)/n² for (a), (log n)/n³ for (b). The logarithm comes from (2.5). There u is bounded by η in the maximum norm and Φ is integrated with respect to σ; so the exponential factor e^{n²η} is multiplied by η, and n²η may grow like a small multiple of log n.
2. *Where the hypotheses are used.* The position is used in ‖u₂‖ ≤ p and γ₂ = 0. Without it the conclusion is false (ellipsoids); for an ellipsoid close to B, χ = (n+1)‖u₂‖²+…, and (1.1) is satisfied. The equation is used only in the formula for χ in 2.3. Convexity is used in Proposition 1. Symmetry is used for max h = max ρ, min h = min ρ, and for the absence of odd harmonics.
3. *(1.1) is not sharp near the ball.* For a small smooth perturbation of the ball χ = Σ_k(k−1)(k+n−1)‖u_k‖²+…, so (1.1) loses a factor n−1. The proof works in spite of this: the term of degree 4 has the good sign, and for degree 6 one needs only 15(n−1)/(n+3) < 5(n+5).
4. *Proposition 1 holds for all bodies.* It contains no assumption of closeness to the ball. Whether it helps in the dimensions in which Problem 8 is open was not examined.
5. *Dimensions 3 and 4.* According to `constructor_A2.md` with its errata, Problem 8 is settled for n = 3 and n = 4 (open: 5 ≤ n < n₀). This was not used here. In these two dimensions Theorem 10 also follows from the global results.

## 6. Tests (evidence only; programs in `code_blind_A5/`)

* `check_constants.py`: all numbers quoted in Sections 2–4. The inequalities (2.7) and (2.8), with all constants evaluated for each n instead of the rounded ones, are incompatible for η = η_n and n = 3, …, 20000, 10⁵, 10⁶; the right side of (2.8) is at most 0.67 times the left side (n = 42).
* `check_af.py`: (1.1) and (1.2) for 2800 bodies of revolution, n = 3, 4, 5, 7, 10, 20, 40, not only close to the ball: no violation; (n−1)χ is at least 1.44 times the left side of (1.1). The formulas for V₁, V₂, V_{n−1}, V_n agree with the coefficients of the polynomial |K+sB| (n = 3, 4, 6; ten digits), and the values of λ₄, λ₆ are confirmed (n = 3, 4, 7, 12).
* `check_chain.py`: 1486 bodies of revolution in the position of Theorem A with max ρ/min ρ ≤ 1+η_n, n = 3, …, 100: (1.1), (1.2), (2.3), and (2.4) with −E[uG^{n+1}]/E G^{n+1} in place of χ (its proof holds for every body in this position). All are satisfied; the largest quotient of the two sides of (2.4) is 0.68. In a first version of this program one quotient was 1.47. It belonged to a body with ‖u‖ = 7·10^{−9}, for which both sides were below 10^{−16}, the size of the rounding errors; bodies with ‖u‖ < 10^{−7} (172 of them) are now left out.
* `check_position.py`: Lemma 2 for random H, n = 3, 5, 12 (sampling): the left side of (a) is at least 1.06 times, the left side of (b) at most 0.73 times the right side. Lemma 3 in ℝ³ for ε = 0.009 and three weights ω that take only the values 1 and (1+ε)²: |H₀| is between 0.0100 and 0.0106, the bound (3.2) is 0.0137, and the moments of ρ_{TK}² are equal.

Solutions of Problem 8 other than ellipsoids are not known, so the theorem itself cannot be tested.

## 7. Literature

(Searched 13:54–13:56 PT, after the proofs were on file at 13:50 PT; thirteen arXiv queries and one web search. Only the constant 2.65 in Theorem B was adjusted later, at 13:56 PT; before that it was 2.5, which is not better than the statement for 43 ≤ n ≤ 54.)

* M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball* (arXiv:2101.08384, 2021): for n ≥ 3 a body that satisfies the equation of Problem 5 or 8 and is sufficiently close to the ball in the Banach–Mazur distance is an ellipsoid. The theorem gives no size of the neighbourhood. I read the introduction and searched the text for explicit constants, without a result; I did not read the proof.
* Uniqueness proofs for Minkowski-type problems by inequalities of Brunn–Minkowski type are known; e.g. M. Ivaki, E. Milman, *Uniqueness of solutions to a class of isotropic curvature problems* (arXiv:2304.12839), use a local version of the Brunn–Minkowski inequality (abstract only). I did not find (1.1) used for Problem 8.
* *Verdict.* Explicit neighbourhoods as in Theorem 10: new as far as I can tell. The qualitative statement is known (first item). No search result came from a copy of this repository.
