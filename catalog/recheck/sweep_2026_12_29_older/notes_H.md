Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# N055 (growth of reflectionless measures): the integers s with s ≤ 14, or d−s ≤ 13, or d ≤ 57 (and some more). A lemma on Abel means of Riesz transforms

29 December 2026, 14:05 PT (first version; last change 14:11 PT). Written by the coordinator of this search. **Status (14:43 PT): own derivation; a hostile reader re-derived every step and tested the inequalities numerically; no wrong step in H1–H4. His corrections (title, Section 3 (i) and (iii), the remark after H2, the list of open pairs, the end point) are worked in. No audit of the project yet.** It replaces Lemma N of `notes_D.md` (block N055, second addendum) by a shorter argument that works for more pairs (s,d).

**Notation.** K_σ(v) = v|v|^{−σ−1} on ℝ^d. "Growth s": ν(B(x,r)) ≤ r^s for all balls. For three points x, y, z: p = |x−y|, q = |x−z|, r = |y−z|, 𝖬 and 𝗆 the largest and the smallest of them. "Vertex sum" of a function D(x;y,z), symmetric in y, z: D(x;y,z)+D(y;x,z)+D(z;x,y). [SQ] = `paper/riesz-square-function/main.tex`; [A], [A4], [A5] = `targets/riesz-null-forms-integer/constructor_A.md`, `constructor_A4.md`, `constructor_A5.md`; "CI" = `paper/reflectionless-cubic-identity/main.tex`.

## 1. Lemma H1 (the Abel means converge strongly in L²)

**Lemma H1.** *Let 0 < s < d, and let ν be a finite measure with compact support and growth s such that the regularized Riesz transforms K_{s,δ}∗ν, K_{s,δ}(v) = v·max(|v|,δ)^{−s−1}, are bounded in L²(ν), uniformly in δ > 0. For 0 < a < s put X_a = K_{s−a}∗ν. Then X_a converges in the norm of L²(ν) as a ↓ 0. If K_{s,δ}∗ν → V weakly in L²(ν) as δ → 0, the limit is V, and ∫|V|²dν = lim_{a↓0}∫|K_{s−a}∗ν|²dν.*

(No sign condition, s integer or not. P. Mattila and J. Verdera, J. Eur. Math. Soc. 11 (2009), 257–271, arXiv:0711.1291, proved the weak convergence of the truncations of all L²-bounded antisymmetric singular integrals for general measures; Lemma H1 says that the averages over the scales converge strongly. The proof works for every odd kernel, homogeneous of degree −s and C¹ on the sphere.)

*Proof.* Let supp ν ⊂ B(0,R), R ≥ 1. All constants C depend only on d and s, and a, b < h_0 := min{s/2,1/2}. As ν has growth s, ∫|x−y|^{−(s−a)}dν(y) ≤ C(R)/a; so X_a is a bounded function, and all integrals below with K_{s−a}, K_{s−b} converge absolutely.

*Step 1 (the X_a are bounded in L²(ν)).* For |v| = ϱ > 0
 K_{s−a}(v) = ∫_0^∞K_{s,δ}(v)dm_a(δ), dm_a(δ) = a(1−a/(s+1))δ^{a−1}dδ,
because m_a((0,ϱ]) = (1−a/(s+1))ϱ^a and ∫_ϱ^∞δ^{−s−1}dm_a = (a/(s+1))ϱ^{a−s−1}. The mass of (0,4R) is at most (4R)^a, and for δ > 4R we have |K_{s,δ}∗ν| ≤ 2Rδ^{−s−1}ν(ℝ^d) on supp ν. So sup_{0<a<h_0}‖X_a‖_{L²(ν)} < ∞. If K_{s,δ}∗ν → V weakly, then X_a → V weakly as a ↓ 0, since m_a((0,4R)) → 1 and m_a((δ_0,4R)) → 0 for every δ_0 > 0.

*Step 2 (mixed scalar products).* Let h = (a+b)/2, κ = (a−b)/2, σ = s−h. Then
(1) |⟨X_a,X_b⟩−‖X_h‖²| ≤ C(κ²/h)R^{2h}ν(ℝ^d) ≤ C·h·R^{2h}ν(ℝ^d) (scalar products and norms in L²(ν)).
Indeed K_{s−a}(u)·K_{s−b}(v)+K_{s−b}(u)·K_{s−a}(v) = 2cosh(κ log(|u|/|v|))·K_σ(u)·K_σ(v). Hence ⟨X_a,X_b⟩−‖X_h‖² = ∭D dν³ = ⅓∭Σ dν³ with D(x;y,z) = K_σ(x−y)·K_σ(x−z)·[cosh(κ log(p/q))−1] and its vertex sum Σ. *Claim:*
(2) |Σ| ≤ Cκ²(1+log(𝖬/𝗆))²(𝖬/𝗆)^{|κ|}𝖬^{−σ−1}𝗆^{1−σ}.
If 𝗆 ≥ 𝖬/4, all quotients of the distances are between ¼ and 4, and |D| ≤ Cκ²𝖬^{−2σ} for each term. Let 𝗆 = r = |y−z| < 𝖬/4 (the other cases are the same up to the names of the points). Then p, q ≥ ¾𝖬 and |p−q| ≤ r; so |D(x;y,z)| ≤ Cκ²(r/𝖬)²𝖬^{−2σ}. Since K_σ is odd,
 D(y;x,z)+D(z;x,y) = K_σ(y−z)·[Φ(y)−Φ(z)], Φ(w) = K_σ(w−x)·c(|w−x|/r), c(t) = cosh(κ log t)−1.
On the segment from y to z we have |w−x| ≍ 𝖬; with L = log(𝖬/r)+C, c ≤ ½κ²L²e^{|κ|L} and |tc′(t)| = |κ sinh(κ log t)| ≤ κ²Le^{|κ|L}, so |∇Φ| ≤ Cκ²(1+L)²e^{|κ|L}𝖬^{−σ−1}. Multiply by r^{−σ}·r. This is (2).
Integration of (2): let y be the common point of the smallest side and of a side of length ≍ 𝖬; sum over 𝖬 ≍ 2^i ≤ 4R and 𝗆 ≍ 2^{i−j}, j ≥ 0. By the growth of ν the inner integrals are at most
 Cκ²(1+j)²2^{|κ|j}·2^{−i(σ+1)}2^{(i−j)(1−σ)}·2^{is}2^{(i−j)s} = Cκ²(1+j)²·2^{2hi}·2^{−j(1+h−|κ|)}.
As |κ| ≤ h, the sum over j is bounded, and Σ_{2^i≤4R}2^{2hi} ≤ CR^{2h}/h. This gives (1).

*Step 3 (Cauchy sequence).* Let f(a) = ‖X_a‖², a bounded function on (0,h_0). From ‖X_a−X_b‖² ≥ 0 and (1): f((a+b)/2) ≤ ½(f(a)+f(b))+C_ν max(a,b). Let M and m be the upper and the lower limit of f at 0. Take c_k → 0 with f(c_k) → M and b_k ≤ c_k with b_k → 0, f(b_k) → m, and put a_k = 2c_k−b_k. Then M ≤ ½(M+m), so M = m: f has a limit ℓ at 0. Again by (1), ‖X_a−X_b‖² ≤ f(a)+f(b)−2f((a+b)/2)+C_ν max(a,b) → 2ℓ−2ℓ = 0. ∎

## 2. Lemma H2 (square functions, without the additive term)

**Condition (P⁻).** *There are h_0 > 0, c > 0, N such that for every σ ∈ (s−h_0,s) there is a kernel B^{(σ)} of order σ in ℝ^d with the properties (A1), (A2), (A3) of [A] — vertex sum = c_B·(vertex sum of K_σ(x−y)·K_σ(x−z)), size ≤ C_σ𝖬^{−σ−1}𝗆^{1−σ}, non-negative multipliers b_l — and with b_0(τ) ≥ c·c_B·τ²(1+|τ|)^{−N} for all τ.* (Only c and N have to be independent of σ, not C_σ.)

**Lemma H2.** *Let s > 1 and let (s,d) satisfy (P⁻). Let ν be as in Lemma H1 and V = lim_{a↓0}X_a. Then for every φ ∈ C_c^∞(0,∞) with ∫φ(t)t^{s−1}dt = 0*
(3) ∫∫_0^∞|r^{−s}∫φ(|y−x|/r)dν(y)|²(dr/r)dν(x) ≤ C_φ∫|V|²dν, *C_φ = C(φ,s,d).*

*Proof.* Let h ∈ (0,h_0), σ = s−h.
(a) ν has growth s > σ. So 𝖬^{−σ−1}𝗆^{1−σ} is ν³-integrable (the sum in Step 2 with κ = 0), and |K_σ(x−y)||K_σ(x−z)| is ν³-integrable, too. Integrating the vertex sums we get c_B‖X_h‖² = ∭B^{(σ)}_x(y,z)dν³. (For kernels without null forms this is [SQ], Proposition 6.4: the Wolff energy of ν for the order σ < s is finite.)
(b) For every x ∈ supp ν, ∬B^{(σ)}_xdνdν ≥ ∫b_0(τ)|∫|y−x|^{−σ−iτ}dν(y)|²dτ/|S^{d−1}|. For bounded densities this is (A3). In general take ν_ε = ν∗ϖ_ε, which has growth s with a constant independent of ε. The integrals of 𝖬^{−σ−1}𝗆^{1−σ} over {𝗆 < t} with respect to dν_ε(y)dν_ε(z) are ≤ C(R)t^{2h}/h, uniformly in ε; so ∬B_xdν_εdν_ε → ∬B_xdνdν, and in the same way ∫|y−x|^{−σ−iτ}dν_ε → ∫|y−x|^{−σ−iτ}dν. Use Fatou's lemma; all other terms in (A3) are ≥ 0.
(c) Fix φ_1 ∈ C_c^∞(0,∞) with ∫φ_1t^{s−1} = 1 and put φ_σ = φ−c_σφ_1 with ∫φ_σt^{σ−1}dt = 0; c_σ → 0 as σ → s. With Φ_σ(τ) = (2π)^{−1}∫φ_σ(u)u^{σ+iτ}du/u we have r^{−σ}φ_σ(ϱ/r) = ∫Φ_σ(τ)ϱ^{−σ−iτ}r^{iτ}dτ, Φ_σ(0) = 0 and |Φ_σ(τ)| ≤ C min{|τ|,|τ|^{−N−2}} uniformly in σ. By Plancherel's theorem in log r and (P⁻),
 ∫_0^∞|r^{−σ}∫φ_σ(|y−x|/r)dν(y)|²dr/r = 2π∫|Φ_σ(τ)|²|∫|y−x|^{−σ−iτ}dν(y)|²dτ ≤ C_φc_B^{−1}∬B^{(σ)}_xdνdν.
(d) Integrate over x and use (a): ∫∫|r^{−σ}∫φ_σ(|y−x|/r)dν(y)|²(dr/r)dν(x) ≤ C_φ‖X_h‖². Let h ↓ 0. The right side tends to C_φ∫|V|²dν by Lemma H1; on the left side use Fatou's lemma. ∎

*Remark.* If the other multipliers have uniform lower bounds, too (b_l ≥ c_lc_Bτ²(1+|τ|)^{−N_l} for l ≥ 2, b_1 ≥ c_1c_B(1+|τ|)^{−N_1}; true for the pairs of Section 3, because (i) there holds for all l), the square functions with the other harmonics can be added in (3), and in [SQ], Propositions 5.3 and 8.1, the additive term Λ²ν(ℝ^d) can be omitted if ∫|R^s_δν|²dν is replaced by its limit in the sense of Lemma H1.

## 3. Which pairs satisfy (P⁻)

(P⁻) holds for every pair with 1 < s < d and one of the conditions **s ≤ 14; d−s < 14; d ≤ 57** (s real; for integers s: s ≤ 14 or d−s ≤ 13 or d ≤ 57). This follows from the theorem of the sheet N041 if one keeps track of the constants:

(i) *Uniformity in j in the change of dimension ([A], Lemma 3.4).* Let (s′,d′) be positive with the kernel B′, d < d′, and let j run through [1,d′−d], σ = s′−j, 1 < σ < d. Then the multipliers of I_jB′ in dimension d satisfy b̂_l^{(d)}(τ) ≥ c_l|γ_l(τ)|²b̂_l^{(d′)}(τ), γ_l(τ) = ½|S^{j′−1}|Γ(j/2)Γ((σ+l+iτ)/2)/Γ((s′+l+iτ)/2), j′ = d′−d, **with c_l > 0 independent of j ∈ [1,j′].** So (s,d) satisfies (P⁻) if s ≤ s′−1 and d−s < d′−s′ (strictly, since j = s′−σ must be larger than s′−s). In [A] only the term k = 0 of the binomial series of ω = (2|t||t′|)^{−(j′−j)}(1−ξ²)^{−(j′−j)/2} is kept, and the constant obtained there tends to 0 as j ↓ 1 (if j′ ≥ 2), because the factor π^{j−1}/Γ(j−1) of (3.1) does. Instead subtract from (1−ξ²)^{−(j′−j)/2} its mean over the sphere S^{j′−1}. This function is a power series in ξ² with non-negative coefficients, so its expansion in Gegenbauer polynomials has non-negative coefficients, and the mean is the first one; the difference is again positive definite. The mean is Γ(j′/2)Γ((j−1)/2)/[Γ((j′−1)/2)Γ(j/2)], and its product with 1/Γ(j−1) is bounded below on (1,j′], since Γ((j−1)/2)/Γ(j−1) → 2 as j ↓ 1. For j = 1 use [A], Lemma 3.1 with d′ replaced by d+1. (The checker computed all coefficients: with α = (j′−j)/2 the coefficient of degree 2q is dim·m_j·(½)_q(α)_q/[(j/2)_q((j′−1)/2)_q] ≥ 0, m_j the mean. For the exchange of sum and integral decompose each power ξ^{2k}; the majorant of [A], Lemma 3.4, applies for each j > 1.) By [A], (3.4), c_B = c_{B′}π^jΓ((σ+1)/2)²Γ((s′+1)/2)^{−2} is continuous in j. So b_0(τ) ≥ c·c_Bτ²(1+|τ|)^{−N} with c, N independent of j.
(ii) *s ≤ 14.* Orders σ ∈ [13,14): [A5], Proposition 4.1 (kernel I_jB₀, B₀ of order 15, 1 < j ≤ 2). Its proof gives F_n^{(j)} ≥ F_n^{(1)} ≥ G_n, so the lower bounds are uniform in j, for d > 2σ; smaller dimensions by restriction. Orders σ < 13: by (i) from the order 14, which is positive in every dimension (j = 14−σ > 1).
(iii) *d−s < 14.* Put κ = d−σ. For σ ↑ s we have κ ↓ d−s. If d−s < 13, then κ < 13 for σ near s; take a large integer N; the pair (N−13,N) is positive ([A4], Theorem 9), and (i) with j = N−13−σ, 1 ≤ j ≤ N−d, gives (P⁻). If 13 ≤ d−s < 14, then 13 < κ < 14 for σ near s, σ < s. By [A5], Section 6, there are, for a fixed integer N ≥ 29 with N > d, kernels of order N−κ in dimension N whose multipliers are π^{−J}|Γ((N−κ+l+iτ)/2)/Γ((κ+l+iτ)/2)|², J = N−2κ, times those of the kernel of order κ in (ii), which are bounded below uniformly in κ (N > 2κ); then the change of dimension with the fixed integer j = N−d ≥ 1. The constant of the vertex sum is c_{B∗} = c_{B₀}π^{15−κ−J}Γ((N−κ+1)/2)²/Γ(8)², continuous in κ. (For an integer s one needs κ slightly above d−s; so d−s = 14 is not covered by this.)
(iv) *d ≤ 57, s > 14, d−s ≥ 14.* The positive pairs (s_1,60), s_1 = 17,19,…,43, and (49,65) of the sheet N041 give (P⁻) for (s,d) by (i) if s_1 ≥ s+1 and d−s < d_1−s_1. For 14 < s ≤ 42 there is an odd s_1 with s+1 ≤ s_1 < s+3 ≤ s+60−d and 17 ≤ s_1 ≤ 43. For s > 42 we have d−s < 15, and (49,65) can be used, since 65−49 = 16.

(v) *More pairs* (found by the checker). With the positive pairs (61,76) (constructor_A3.md), (49,65) and (16,65), (i) also gives: d−s = 14 for s ≤ 60; d−s = 15 for s ≤ 48; s = 15 for d ≤ 63; and all even integers s if d = 58. *Not covered*, although the sheet N050 has them: d = 58 with odd s, 17 ≤ s ≤ 41; d = 59 with 16 ≤ s ≤ 43; d−s = 14 with s ≥ 61. For them (i) gives no order slightly below s.

## 4. Theorem H3 (N055, second open item)

**Theorem H3.** *Let 1 < s < d−1 be real, integer or not, and let (s,d) satisfy (P⁻), for example s ≤ 14, or d−s < 14, or d ≤ 57. Let μ ≠ 0 be a nice measure (μ(B(x,r)) ≤ Λr^s) that is reflectionless for the s-Riesz transform. Then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < 2s/3.*

As 2s/3 > s/2, Question 10.4 of Jaye–Nazarov II has a positive answer along a sequence of radii for all these s. New are the integers 8 ≤ s ≤ d−8, d ≥ 20, with s ≤ 14 or d−s ≤ 13 or d ≤ 57. **What stays open along a sequence:** only pairs with d ≥ 58, s > 14, d−s ≥ 14 (for integers s ≥ 15), without those in Section 3 (v); that is, up to a few pairs, the range in which the sheets N041 and N050 are open. *End point (remark of the checker):* also limsup R^{−2s/3}μ(B(0,R)) = ∞; with 𝒜(R) = sup_{t≥R}t^{−2s/3}μ(B(0,t)) the iteration gives 𝒮(R) ≤ C𝒜(R)³, and Steps 1–3 of CI, Theorem 8.5, hold with s in place of k ([R11] in notes_D.md).

*Proof.* Let Λ = 1 and ν = χ_Rμ. By CI, Lemmas 2.1 and 5.1 (which hold for all real 1 < s < d; κ and the condition s ∉ ℤ do not occur in them) K_{s,δ}∗ν = V_δ+χ_R𝒯_δ with V_δ → V uniformly, |𝒯_δ| ≤ C and ∫𝒯_δf dμ → 0 for f ∈ L¹(μ) with compact support. So ν satisfies the hypotheses of Lemma H1, and K_{s,δ}∗ν → V weakly in L²(ν). Lemma H2 gives ∫∫|S_r^{φ,s}ν|²(dr/r)dν ≤ C_φ∫|V|²dν, that is, Lemma N of `notes_D.md` for this pair. The proof of Theorem A″ there uses the hypothesis (H) only through Lemma N; the other steps (|V(x)−V(z)|, CI, Lemma 8.3, the density changes U_τ, the iteration) need only s > 1 and g < s. ∎

## 5. Theorem H4 (a lower bound for all large R)

**Theorem H4** (added 14:11 PT). *Let 1 < s < d−1, let (s,d) satisfy (P⁻), and let μ ≠ 0 be nice and reflectionless for the s-Riesz transform. Then lim_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < 2s/(s+3).*

For integers s (and for non-integer s outside of (H): s ≤ 3 or s ≥ d−3 or d ≤ 11) the sheet N055 has only the exponents b < b_*(s), item (8)(ii), with b_*(2) = 1/5, b_*(3) ≈ 0.0105, b_*(4) ≈ 0.0033. Now they are 4/5, 1, 8/7 for s = 2, 3, 4. As 2s/(s+3) < s/2 for s > 1, this does **not** answer Question 10.4 for all large R. (For non-integer s with (H) the sheet has the larger exponent 2k/(3s+3−2k), k = ⌈s⌉; for s ↑ k it tends to 2k/(k+3), so the two results fit together.)

*Proof.* Let Λ = 1, R ≥ 1, ν = χ_Rμ, M = ν(ℝ^d) ≤ μ(B(0,2R)). We may assume that a := MR^{−s} ≤ 1. Let Φ ∈ C_c^∞((½,4)), 0 ≤ Φ ≤ 1, Φ = 1 on [1,2], F_t(x) = t^{−s}∫Φ(|y−x|/t)dν(y), U_t = −t∂_tF_t = t^{−s}∫φ(|y−x|/t)dν(y) with φ(t) = sΦ(t)+tΦ′(t), so ∫φ(t)t^{s−1}dt = 0. Let E = ∫∫_0^∞|U_t|²(dt/t)dν and A = ∫|V|²dν. By Lemma H2, E ≤ CA.
*(1) E ≥ c_0 > 0 for all large R, with c_0 depending on μ.* Let F^μ, U^μ be the same functions for μ in place of ν. If U^μ_t(x) = 0 for all t and μ-almost every x, take such an x in supp μ; F^μ_t(x) = c does not depend on t. If c = 0, then μ is carried by {x}, which is impossible. If c > 0, then μ(B(x,4t)) ≥ ct^s for all t, and the theorem is true. Otherwise there are T and a set G ⊂ B(0,R_1) with μ(G) > 0 and ∫_0^T|U^μ_t(x)|²dt/t ≥ c > 0 on G, and U_t = U^μ_t on G for t ≤ T if R ≥ R_1+4T.
*(2) A ≤ C_δ·M·a^{(2−4δ)/(s+1)} for every δ ∈ (0,¼).* As in the proof of Lemma N, A = lim_{ε→0}∫V·(K_{s,ε}∗ν)dν = ½∬K_s(x−z)·(V(x)−V(z))dν(x)dν(z), and |V(x)−V(z)| ≤ C(ϱ/R)(1+log⁺(R/ϱ)), ϱ = |x−z| (CI, Lemma 5.1). So A ≤ C_δ∬(ϱ/R)^{1−δ}ϱ^{−s}dνdν. Let 0 < η ≤ 1. The pairs with ϱ > ηR contribute at most C_δη^{1−δ−s}aM. For fixed x the points z with ϱ ≤ ηR contribute at most CΣ_{i≥1}(t_i/R)^{1−δ}F_{t_i}(x), t_i = 2^{−i}ηR. **Now F_t(x) = ∫_t^{8R}U_τ(x)dτ/τ** (F_τ = 0 on supp ν for τ > 8R), so this sum is at most C_δ∫_0^{8R}(min{τ,ηR}/R)^{1−δ}|U_τ(x)|dτ/τ ≤ C_δη^{1−2δ}(∫|U_τ(x)|²dτ/τ)^{1/2}. Integrating over x we get A ≤ C_δ{η^{1−2δ}(ME)^{1/2}+η^{1−δ−s}aM}, and with E ≤ CA: A ≤ C_δM{η^{2−4δ}+η^{1−δ−s}a}. Take η = a^{1/(s+1)}.
*(3)* So c_0 ≤ C_δM(MR^{−s})^b with b = (2−4δ)/(s+1), that is, M ≥ cR^{sb/(1+b)}, and sb/(1+b) → 2s/(s+3) as δ → 0. ∎

## 6. What this does not give

- For all large R nothing above s/2 (only Theorem H4), and nothing for the strong form μ(B(0,R)) ≥ cR^s.
- Nothing for N047: Theorems T and M need the forms with κ up to 2, not only κ → 0.
- For pairs without positivity Lemma H1 still holds: ∫|V|²dν = lim_{a↓0}⅓∭Σ_{s−a}dν³, Σ_{σ} the vertex sum of K_σ(x−y)·K_σ(x−z); but the sign of the right side is not visible.

## 7. Tests

Own program (not in the repository): the representation of K_{s−a} by the K_{s,δ} (three parameter sets, relative error < 2·10⁻⁹); the bound (2) for d = 3, 5, s = 1.2, 2, 3.7, κ from 10⁻³ to 0.3 and triangles with 𝗆/𝖬 down to 10⁻⁶ (3·10⁶ triangles per case): the quotient of the two sides stays below 1.6 and does not grow as κ → 0 or 𝗆/𝖬 → 0.

The checker's tests: the bound (2) in all positions of the smallest side, d = 2,…,13; (1) on a four-corner Cantor measure, where the order κ²/h is attained; the multipliers of eight pairs, among them (42,56), (43,57), (15,57), for σ = s−10⁻³ and s−10⁻⁴; the inequality (3) for flat measures in (6,13), (6,12), (4,12).

**Points that need the most care in an audit:** Step 2 (the vertex sum when the smallest side is not opposite to x, and the integration with the growth of ν); Step 3 (the limit of f); H2 (b) for measures without density; Section 3 (i), the mean of (1−ξ²)^{−α}; Section 3 (iii); in Theorem H4 part (1) and the use of F_t = ∫U_τdτ/τ in part (2).
