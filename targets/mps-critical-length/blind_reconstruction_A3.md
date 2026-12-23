Curated by Paata Ivanisvili

# Blind reconstruction A3 (level 1): R5, R6, R7

First version 22 December 2026, 03:08 PT; final version 03:15 PT. Input: only `blind_statements_A3.md` (md5 in Section 8). No other file of the target, no paper and no sheet of the project was opened.

## Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| R5 (Theorem 7) | **VALID** | complete, Section 2 |
| R6 (Corollary 10) | **VALID** | complete, Section 3; once with Kahane's theorem and compactness, once without any imported theorem |
| R7 (Corollary 12) | **VALID**, with c ≥ c₁(R₀,θ)/(1+K) | complete, Section 4; uses the inequality for one lattice run that the statements file allows |

No correction to the statements. All constants depend only on the parameters named in the statements, not on N and not on the frequencies.

## 1. Conventions

e(x) = e^{2πix}, ĝ(ξ) = ∫_ℝ g(t)e(−ξt)dt, ‖·‖_p is the norm of L^p(ℝ); functions on an interval are extended by 0. I_T = {|t| ≤ T/2}. The frequencies are λ_1 < … < λ_N, and f = Σ_j a_j e(λ_j t). If F is bounded and vanishes off I_T, then ∫F f̄ dt = Σ_j ā_j F̂(λ_j).

**Lemma 1 (completion).** Let 𝓗 be the space of h ∈ L²(ℝ) with ĥ = 0 a.e. on (0,∞).
(i) For real u ∈ L²(ℝ) there is h = Pu ∈ 𝓗 with Re h = u a.e. and ‖h‖_2 = √2‖u‖_2.
(ii) If h ∈ 𝓗 and Re h ≥ 0 a.e., then e^{−h}−1 ∈ 𝓗, |e^{−h}| ≤ 1 and ‖e^{−h}−1‖_2 ≤ ‖h‖_2.

*Proof.* (i) Let ĥ = 2·1_{(−∞,0)}û. Since û(−ξ) is the conjugate of û(ξ), (h+h̄)^ = 2û and ‖ĥ‖_2² = 4·½‖û‖_2². (ii) For s > 0 let h(t−is) = ∫_{−∞}^0 ĥ(ξ)e(ξt)e^{2πξs}dξ. This is a holomorphic function of t−is in the lower half-plane. It is the Poisson integral of h, so its real part is ≥ 0, and ∫|h(t−is)|²dt ≤ ‖h‖_2². For Re z ≥ 0 we have |e^{−z}−1| = |∫_0^1 z e^{−xz}dx| ≤ |z|. So e^{−h(t−is)}−1 is holomorphic in the lower half-plane and its L² norms on horizontal lines are bounded by ‖h‖_2. By the Paley–Wiener theorem its boundary function, which is e^{−h(t)}−1 a.e., belongs to 𝓗. ∎

**Lemma 2 (biorthogonal functions).** Let J be a bounded interval, let ν_1,…,ν_m be real, and suppose that ∫_J|Σ c_n e(ν_n t)|²dt ≥ AΣ|c_n|² for all c, A > 0. Then there are g_1,…,g_m ∈ L²(J) with ĝ_n(ν_k) = δ_{nk} and ‖Σ b_n g_n‖_2 ≤ A^{−1/2}‖b‖ for all b ∈ ℂ^m. The hypothesis is invariant under translations of J and of the set {ν_n}.

*Proof.* Let Vc = Σc_n e(ν_n t) ∈ L²(J). Then V*V ≥ A, and (V*g)_k = ĝ(ν_k). Put g_n = V(V*V)^{−1}δ_n. Then V*g_n = δ_n and ‖Σb_n g_n‖² = ⟨(V*V)^{−1}b,b⟩ ≤ A^{−1}‖b‖². A translation of J multiplies c_n by numbers of modulus 1, a translation of the frequencies multiplies the sum by a function of modulus 1. ∎

**Lemma 3 (localisation).** In Lemma 2 let J = {|t| ≤ ℓ/2} and let φ ∈ C_c^∞(−ρ,ρ), φ ≥ 0, ∫φ = 1, |φ̂(ξ)| ≤ C_φ(1+|ξ|)^{−4}. Put G_n(t) = ∫φ(u)e(ν_n u)g_n(t−u)du. Then
(a) G_n = 0 for |t| > ℓ/2+ρ, and Ĝ_n(ξ) = ĝ_n(ξ)φ̂(ξ−ν_n); in particular Ĝ_n(ν_k) = δ_{nk};
(b) |G_n| ≤ ‖φ‖_2 A^{−1/2};
(c) ‖Σ b_n G_n‖_2 ≤ A^{−1/2}‖b‖;
(d) for every measurable E ⊂ ℝ: ‖Ĝ_n 1_E‖_2 ≤ A^{−1/2}C_φ(1+dist(ν_n,E))^{−4}, and |Ĝ_n(ξ)| ≤ (ℓ/A)^{1/2}C_φ(1+|ξ−ν_n|)^{−4}.

*Proof.* (a) is clear. (b) is the Cauchy–Schwarz inequality. (c) Σb_nG_n = ∫φ(u) [Σ_n b_n e(ν_n u) g_n](·−u) du. By Lemma 2 the function in brackets has norm ≤ A^{−1/2}‖b‖ for every u; use Minkowski's inequality and ∫φ = 1. (d) follows from (a), ‖ĝ_n‖_2 ≤ A^{−1/2} and |ĝ_n| ≤ ‖g_n‖_1 ≤ ℓ^{1/2}A^{−1/2}. ∎

The point of Lemma 3 is that every g_n is smoothed *in its own frame*. The convolution Σb_n g_n * φ would lose the factor φ̂(ν_n), which is not bounded below uniformly in the frequencies. The functions G_n are bounded, their transforms decrease fast away from ν_n, and they are still exactly biorthogonal.

## 2. Proof of R5

Let I′ = {|t| ≤ T/2−ρ}, ℓ = T−2ρ, and let λ_1 < … < λ_N satisfy ∫_{I′}|Σc_je(λ_jt)|²dt ≥ AΣ|c_j|². Constants C_i depend only on T, ρ, A. (For one frequency the hypothesis says A ≤ ℓ.)

**Separation.** For c = δ_n−δ_m the hypothesis gives 2A ≤ ∫_{I′}|e((λ_n−λ_m)t)−1|²dt ≤ 4π²(λ_n−λ_m)²·ℓ³/12. So λ_{n+1}−λ_n ≥ δ with δ = δ(T,ρ,A) ∈ (0,1], and λ_n−λ_m ≥ δ(n−m) for n > m.

**Blocks.** Fix φ as in Lemma 3 for ρ, and let G_n be the functions of Lemma 3 for J = I′ and the frequencies λ_n. They vanish off I_T. Let B_k = {n : 4^k ≤ n < 4^{k+1}}, k = 0,1,…,K₀, where 4^{K₀} ≤ N < 4^{K₀+1}. For given numbers ε_n with |ε_n| = 1 put

f_k = 4^{−k} Σ_{n∈B_k, n≤N} ε_n G_n.

Since #B_k = 3·4^k, Lemma 3 gives
(2.1) |f_k| ≤ C_1, ‖f_k‖_2 ≤ C_1 2^{−k}, f_k = 0 off I_T;
(2.2) f̂_k(λ_n) = 4^{−k}ε_n for n ∈ B_k, and f̂_k(λ_n) = 0 for n ∉ B_k.
Let n ≥ 4^{k+1}. By Lemma 3(d) with E = [λ_n,∞) and the separation,
(2.3) ‖f̂_k 1_{[λ_n,∞)}‖_2 ≤ 4^{−k}Σ_{m∈B_k} A^{−1/2}C_φ(1+δ(n−m))^{−4} ≤ C_2 4^{−k}(n−4^{k+1}+1)^{−3}.
(Σ_{r≥s}(1+δr)^{−4} ≤ δ^{−4}Σ_{r≥s}r^{−4} ≤ 2δ^{−4}s^{−3} for s ≥ 1, with s = n−4^{k+1}+1.)

**The dual function.** Let h_k = P|f_k| (Lemma 1), 0 < ε ≤ 1, E_k = exp(−ε Σ_{i>k}h_i) and

F = Σ_{k=0}^{K₀} f_k E_k.

(2.4) *F = 0 off I_T and |F| ≤ B := C_1/(1−e^{−εC_1}).* Let P_0 = f_0 and P_k = P_{k−1}e^{−εh_k}+f_k; then F = P_{K₀}. With s = |f_k| = Re h_k ∈ [0,C_1] we have e^{−εs} ≤ 1−s/B by convexity, so |P_{k−1}| ≤ B implies |P_k| ≤ B(1−s/B)+s = B; and |P_0| ≤ C_1 ≤ B.

(2.5) *E_k−1 ∈ 𝓗 and ‖E_k−1‖_2 ≤ ε√2 Σ_{i>k}‖f_i‖_2 ≤ C_3 ε 2^{−k}.* This is Lemma 1 for εΣ_{i>k}h_i.

(2.6) *For n ∈ B_l: |F̂(λ_n)−4^{−l}ε_n| ≤ C_4 ε 4^{−l}.* By (2.2), F̂(λ_n)−4^{−l}ε_n = Σ_k r_k with r_k = (f_k(E_k−1))^(λ_n).
 – k ≥ l: |r_k| ≤ ‖f_k‖_2‖E_k−1‖_2 ≤ C_1C_3 ε 4^{−k}, and the sum over k ≥ l is ≤ 2C_1C_3 ε4^{−l}.
 – k < l: r_k = ∫ f̂_k(ξ)(E_k−1)^(λ_n−ξ)dξ, and the second factor vanishes for ξ < λ_n. So by (2.3) and (2.5), |r_k| ≤ C_2C_3 ε 8^{−k}(n−4^{k+1}+1)^{−3}. For k = l−1 this is ≤ C_2C_3 ε 8^{1−l} ≤ 8C_2C_3 ε4^{−l}. For k ≤ l−2 we have n−4^{k+1} ≥ ¾4^l, and the sum over these k is ≤ C ε4^{−3l}.

**Conclusion.** Choose ε = min(1,1/(2C_4)) and ε_n = a_n/|a_n| (ε_n = 1 if a_n = 0). For n ∈ B_l we have 4^{−l} ≥ 1/n. Hence

½Σ_n|a_n|/n ≤ Re Σ_n ā_n F̂(λ_n) = Re ∫_{I_T}F f̄ dt ≤ B∫_{I_T}|f|dt,

which is R5 with c = 1/(2B). ∎

*Remarks.* (1) By translation the same constant works for every interval of length T. (2) The hypothesis cannot be dropped: for λ_2−λ_1 → 0 and a = (1,−1) the left side tends to 0. (3) The order of the frequencies is used only for k < l in (2.6), where multiplication by E_k moves spectrum to the left.

## 3. Proof of R6

Let R₀ ≥ 1, 0 < θ < 1, and let 𝒞 = 𝒞(R₀,θ) be the class of the finite 1-separated sets with at most θR₀ points in every interval of length R₀. Put L = (1+θ)/2, ρ = (1−L)/2, so θ < L < 1. By R5 with T = 1 it suffices to prove:

**Proposition 4.** There is A = A(R₀,θ) > 0 such that ∫_{|t|≤L/2}|Σ_{λ∈Λ}c_λe(λt)|²dt ≥ AΣ|c_λ|² for all Λ ∈ 𝒞 and all c.

*First proof (Kahane's theorem and compactness).* Suppose that it is false. Then for every k ≥ 1 there are Λ_k ∈ 𝒞 and c^{(k)} with Σ|c^{(k)}_λ|² = 1 and ∫_{|t|≤L/2}|Σc^{(k)}_λe(λt)|²dt ≤ 1/k. Choose real x_k such that the sets Λ_k+x_k have mutual distances > R₀+1, and let Λ be their union. Λ is 1-separated, and an interval of length R₀ meets at most one of the sets Λ_k+x_k, so it contains at most θR₀ points of Λ. Hence D⁺(Λ) ≤ θ < L. By Kahane's theorem there is A₀ > 0 with ∫_{|t|≤L/2}|Σ_{λ∈Λ}c_λe(λt)|²dt ≥ A₀Σ|c_λ|² for all finitely supported c. The coefficients c^{(k)}, moved to Λ_k+x_k, multiply the sum by e(x_kt) only. So A₀ ≤ 1/k for all k, a contradiction. ∎

*Second proof (no imported theorem).* See Section 5.

R6 follows: c(R₀,θ) is the constant c(1,ρ,A) of R5. If θR₀ < 1, the class contains only the empty set and nothing is claimed.

## 4. Proof of R7

Let Λ = {λ_1 < … < λ_N} be 1-separated and the disjoint union of a set {λ_n : n ∈ S} ∈ 𝒞(R₀,θ) and of K lattice runs R_1,…,R_K. The rank j is the rank in Λ. Let T = 1 and L, ρ, A as in Section 3. Constants depend on R₀ and θ only.

We repeat Section 2 with one change: the functions g_n, G_n are defined only for n ∈ S, by Lemmas 2 and 3 for the frequencies λ_n, n ∈ S, on {|t| ≤ L/2} (Proposition 4), and

f_k = 4^{−k}Σ_{n∈B_k∩S}ε_nG_n, with the blocks B_k of the ranks *in Λ*.

Since #(B_k∩S) ≤ 3·4^k and λ_n−λ_m ≥ n−m for n > m (Λ is 1-separated), (2.1) and (2.3) hold as before, (2.3) for every n ≥ 4^{k+1}, n ∈ S or not. (2.4) and (2.5) do not change. So with r_k as in (2.6)

(4.1) Σ_k|(f_k(E_k−1))^(λ_n)| ≤ C_4 ε4^{−l} for all n ∈ B_l, n ∈ S or not.

For n ∈ S∩B_l this gives |F̂(λ_n)−4^{−l}ε_n| ≤ C_4ε4^{−l}, as before. Now let n ∈ B_l, n ∉ S. By Lemma 3(d), |f̂_k(λ_n)| ≤ C4^{−k}Σ_{m∈B_k}(1+|n−m|)^{−4}. For k ≥ l−1 the sum over m is ≤ 3; for k ≤ l−2 it is ≤ C4^{−3l}, because n−m ≥ ¾4^l. Hence Σ_k|f̂_k(λ_n)| ≤ C4^{−l}, and with (4.1) and 4^{−l} < 4/n

(4.2) |F̂(λ_n)| ≤ C_5/n for all n ∉ S.

With ε and ε_n as in Section 2 and f = Σ_{j≤N}a_je(λ_jt),

½Σ_{n∈S}|a_n|/n ≤ Re Σ_{n∈S}ā_nF̂(λ_n) = Re∫F f̄ dt − Re Σ_{n∉S}ā_nF̂(λ_n) ≤ B∫_{|t|≤1/2}|f|dt + C_5Σ_{n∉S}|a_n|/n.

By the inequality for one run, Σ_{n∉S}|a_n|/n = Σ_{i=1}^KΣ_{n∈R_i}|a_n|/n ≤ 260.1K∫_{|t|≤1/2}|f|dt. Therefore

Σ_{n≤N}|a_n|/n ≤ (2B+260.1K(1+2C_5))∫_{|t|≤1/2}|f|dt. ∎

So c ≥ c₁(R₀,θ)/(1+K). The proof shows more: R7 holds for every 1-separated set Λ = S ∪ S′ for which Σ_{j∈S′}|a_j|/j ≤ C′‖f‖_1 is known.

## 5. Proposition 4 without Kahane's theorem

Let m = ⌊θR₀⌋ ≥ 1. Let Λ ∈ 𝒞, λ_1 < λ_2 < …, and Λ_i = {λ_j : j ≡ i mod m}, i = 1,…,m. If λ_{j+m}−λ_j < R₀, the interval [λ_j,λ_j+R₀) would contain m+1 > θR₀ points. So every Λ_i is R₀-separated. Let η = (1−θ)/(10R₀); then m/R₀+5mη ≤ θ+(1−θ)/2 = L, because m ≤ θR₀ ≤ R₀. Below, "bound on length ℓ" means a lower bound A > 0 as in Lemma 2 for intervals of length ℓ; "uniform" means: depending on R₀ and θ only.

*Step 1. Every R₀-separated set has a uniform bound on length ℓ₁ = 1/R₀+η* (Ingham). Let k(t) = cos(πt/ℓ₁) for |t| ≤ ℓ₁/2, k = 0 elsewhere; k̂(ξ) = (2ℓ₁/π)cos(πℓ₁ξ)/(1−4ℓ₁²ξ²). Put q = ℓ₁R₀ > 1. For frequencies ν_n with gaps ≥ R₀ and fixed n, Σ_{j≠n}|k̂(ν_j−ν_n)| ≤ 2(2ℓ₁/π)Σ_{r≥1}1/(4q²r²−1) ≤ (2ℓ₁/π)(2/q²)Σ_{r≥1}1/(4r²−1) = (2ℓ₁/π)q^{−2}. So ∫_{|t|≤ℓ₁/2}|Σc_ne(ν_nt)|²dt ≥ ∫k|Σc_ne(ν_nt)|²dt ≥ (2ℓ₁/π)(1−q^{−2})Σ|c_n|².

*Step 2. One more point.* Let M be 1-separated with bound A on length ℓ, and let λ have distance ≥ 1 from M. Then M∪{λ} has a bound on length ℓ+2η that depends only on A, ℓ, η. Let g = c_λe(λt)+Σ_{μ∈M}c_μe(μt), J = {|t| ≤ ℓ/2}, J′ = {|t| ≤ ℓ/2+η}, and Dg(t) = g(t)−(2η)^{−1}∫_{−η}^{η}g(t+s)e(−λs)ds. Then De(νt) = (1−σ(ν−λ))e(νt) with σ(x) = sin(2πηx)/(2πηx), σ(0) = 1. So D removes the term with λ, and |1−σ(μ−λ)| ≥ κ(η) > 0 for μ ∈ M. Hence κ²Σ_M|c_μ|² ≤ A^{−1}∫_J|Dg|² ≤ 4A^{−1}∫_{J′}|g|². Since M is 1-separated, ∫_J|Σ_Mc_μe(μt)|²dt ≤ C(ℓ)Σ_M|c_μ|², and so ℓ|c_λ|² ≤ 2∫_J|g|²+2C(ℓ)Σ_M|c_μ|² ≤ C∫_{J′}|g|².

*Step 3. Unions.* Let M′, M″ be disjoint, M′∪M″ 1-separated, with bounds A′ on length ℓ′ and A″ on length ℓ″. Then M′∪M″ has a bound on length ℓ′+ℓ″+4η that depends only on A′, A″, ℓ′, ℓ″, η. Let λ ∈ M′. By Lemma 2 there is u ∈ L²(|t| ≤ ℓ′/2) with û(λ) = 1 and û = 0 on M′∖{λ}, and by Step 2 and Lemma 2 there is w ∈ L²(|t| ≤ ℓ″/2+η) with ŵ(λ) = 1 and ŵ = 0 on M″; both norms are bounded by a constant. Then k_λ = u*w vanishes for |t| > (ℓ′+ℓ″)/2+η, k̂_λ = ûŵ is 1 at λ and 0 at all other points of M′∪M″, and |k̂_λ| ≤ ‖u‖_1‖w‖_1 ≤ C. Let φ be as in Lemma 3 with η in place of ρ and K_λ = (φ e(λ·))*k_λ. So K̂_λ(ξ) = k̂_λ(ξ)φ̂(ξ−λ) has the same values on M′∪M″, |K̂_λ(ξ)| ≤ C(1+|ξ−λ|)^{−4}, and K_λ vanishes for |t| > (ℓ′+ℓ″)/2+2η. In the same way we get K_μ for μ ∈ M″. Since the points are 1-separated, Schur's test gives ‖Σ_νb_νK_ν‖_2 = ‖Σ_νb_νK̂_ν‖_2 ≤ C‖b‖. For g = Σ_νc_νe(νt) we have ∫g K̄_ν dt = c_ν, so Σ|c_ν|² = ∫g·(Σc_νK_ν)^‾dt ≤ C‖c‖(∫_{|t|≤(ℓ′+ℓ″)/2+2η}|g|²)^{1/2}.

*Conclusion.* By Step 1 and m−1 applications of Step 3, Λ = Λ_1∪…∪Λ_m has a uniform bound on length m(1/R₀+η)+4(m−1)η ≤ m/R₀+5mη ≤ L, hence on length L. ∎

*Two facts used.* (1) Bessel inequality for a 1-separated set: let k_ℓ ≥ 1 on {|t| ≤ ℓ/2} be a Schwartz function; then ∫_J|Σc_μe(μt)|² ≤ Σ|c_μ||c_μ′||k̂_ℓ(μ′−μ)| ≤ C(ℓ)Σ|c_μ|². (2) Schur's test for the kernel (1+|ξ−ν|)^{−4} on ℝ×(1-separated set): both marginals are bounded by absolute constants.

## 6. Special and degenerate cases

`code_blind_A3/`, floating point, evidence only. `dual_function.py` builds F for given frequencies; `ratio.py` searches for small values of q(a) = ‖f‖_1/(Σ|a_j|/j), i.e. for upper bounds of the best constant; `gram.py` computes the L² constant A of a set on a given length.

- *N = 1.* All three claims say T|a_1| ≥ c|a_1|; here F = f_0 and there is no error term.
- *Clusters.* They are excluded by the hypothesis of R5 (Separation in Section 2) and by 1-separation in R6, R7. The hypothesis is needed: for two points at distance d and T = 1 the search gives q = 0.83, 0.50, 0.10, 0.021 for d = 1, 0.5, 0.1, 0.02; for three points 0, d, 2d it gives 0.76, 0.25, 0.011 for d = 1, 0.5, 0.1.
- *N large with gaps close to 1.* For R5 with T = 1 and λ_j = γj the hypothesis on length 1−2ρ holds uniformly in N if γ(1−2ρ) ≥ 1 and not if γ(1−2ρ) < 1. So for gaps 1+1/N there is no uniform A: on length 0.9 I find A = 0.36, 8·10^{−3}, 6·10^{−7} for N = 16, 32, 64. For large N such sets lie in no class of R6 with fixed R₀, θ, the constants of the proof tend to 0 as θ → 1, and nothing is claimed there. The ratios themselves stay bounded below in the search: for N = 8, 16, 32, 64 I found 0.57, 0.54, 0.51, 0.48 for gap 1+1/N and 0.63, 0.56, 0.52, 0.49 for the integers.
- *Sets of R6.* The uniform A of Proposition 4: for 40 random sets of the class for each of (R₀,θ) = (3,2/3), (5,4/5), (8,3/4), (8,7/8), (5/2,4/5) and L = (1+θ)/2, the smallest A is ≥ 0.10 for N = 25, 100, 400. The ratio: for 2 points of 3, 7 points of 8 and random gaps in [1,2] the search gives q ≥ 0.47 up to N = 64.
- *R7.* S with gaps 1.5 and K = 0, 1, 2, 4 runs of length 6 with incommensurable shifts: q = 0.51, 0.44, 0.42, 0.40.
- *Not trivial.* For a_j = 1 for all j we have ‖f‖_∞ = N, so ‖f‖_1 ≥ ‖f‖_2²/‖f‖_∞ and the L² hypothesis give only a constant, while R5 gives c·log N.
- *The dual function* (7 sets, N ≤ 64, ε = 0.2 and 0.05). Random unimodular ε_n. |F| ≤ B; F = 0 off I_T up to 2·10^{−15}; the error 4^l|F̂(λ_n)−4^{−l}ε_n| on S is at most 0.48 for ε = 0.2 and 0.092 for ε = 0.05, in agreement with (2.6). A shift of all frequencies by x multiplies f_k and F by e(xt) and does not change |f_k|, h_k, E_k and the errors; in a test with x = 10⁴/7 and new ε_n the errors had the same size (0.26 and 0.35 for ε = 0.2; 0.087 and 0.091 for ε = 0.05). For S with two runs, n|F̂(λ_n)| ≤ 0.54 off S, as (4.2) predicts. With the spectrum of h_k on the wrong half-line the error is up to three times larger.

## 7. Literature (searched after the proofs had been written down)

- *Kahane's theorem*, checked in the source: J.-P. Kahane, *Sur les fonctions moyenne-périodiques bornées*, Ann. Inst. Fourier 7 (1957), 293–314, Théorème 4 (pp. 305–306) with Théorème 3(c). For a sequence Λ with inf|λ−λ′| > 0, the infimum of the lengths |I| for which ‖Σa(λ)e^{iλx}‖_{L²(I)} and (Σ|a(λ)|²)^{1/2} are equivalent is 2πΔ, where Δ = lim_{t→∞} sup_r (n(r+t)−n(r))/t. With e^{2πiλt} this is the statement used in Section 3. The second proof of Proposition 4 does not need it.
- *Known L¹ inequalities.* Integers and T = 1: McGehee, Pigno and Smith. Real frequencies with gaps ≥ 1 and T > 1: Nazarov; explicit constants by Jaming, Kellay and Saba (arXiv:2303.10919), who say that the case T = 1 is open. Gaps tending to infinity and every T > 0, with a constant that depends on the sequence: Jaming, Kellay, Saba and Wang (arXiv:2409.07093). R5 contains the last result: such a sequence has D⁺ = 0, so by Kahane's theorem it satisfies the hypothesis of R5 on every interval. More generally, R5 with Kahane's theorem gives the L¹ inequality for every separated sequence with D⁺ < T.
- I did not find R5, R6 or R7 in two searches for such statements. This was not a complete search.
- *Disclosure.* The search began at 03:10 PT, after the proofs were on file. No search result showed text of this project.

## 8. Files

- Input: `blind_statements_A3.md`, md5 `6eeade7d7c46205303bd535780eaa82f`.
- `code_blind_A3/dual_function.py`, `ratio.py`, `gram.py`, with their outputs in `.txt` files.
- The inequality for one lattice run (constant 260.1) is used in Section 4 as given; I did not prove it. It is consistent with the search (there Σ|a_j|/j ≤ 2.6‖f‖_1).
