Curated by Paata Ivanisvili

# N050, Theorem E1 and Lemma P (random reflectionless measures, a near 0 or 2): blind reconstruction (level 1)

STATUS: FINAL, 5:06 AM PT, 30 December 2026; started 4:58 AM PT, 30 December 2026. Read: `blind_inputs/n050_E1_blind_statements.md` (md5 9efe58078d88d8bf0e6725077ac1ce35) only.

## 0. Results
| Claim | Verdict |
|---|---|
| Lemma P | **PROVED** (Section 2) |
| Theorem E1 (i) | **PROVED** (Sections 3–6; a_0 is not effective) |
| Theorem E1 (ii) | **PROVED** (Sections 3–6) |

## 1. Conventions and three general facts
C denotes constants that depend on s, d only. N_Λ carries the topology of convergence against C_c(R^d). It is compact and metrizable (closed: ν(open ball) is lower semicontinuous, and a closed ball is contained in slightly larger open balls). ŷ = y/|y|. Integrals of powers: for ν ∈ N_Λ and 0 < p ≤ 3 (dyadic annuli)
(1.1) ∫_{|y|<r}|y|^{p−s}dν ≤ CΛ(1+1/p)r^p, ∫_{|y|>r}|y|^{−p−s}dν ≤ CΛ(1+1/p)r^{−p}, ∫_{r<|y|<r'}|y|^{−s}dν ≤ CΛ(1+ln(r'/r)).
In particular ν({0}) = 0. So ν ↦ ∫f dν is continuous on N_Λ if f is continuous and |f(y)| ≤ C_f(1+|y|)^{−s−δ}, δ > 0. The maps (ν,y) ↦ ν−y and (ν,l) ↦ ν^l are continuous; (ν^l)^{l'} = ν^{ll'}, (ν−ly)^l = ν^l−y, ∫f dν^l = l^{−s}∫f(z/l)dν(z).

**(A) Limits.** Let P_j be stationary laws and P_j → P weakly. Then P is stationary. *Proof.* (S1), (S3): continuity. (S2) for h(ν,y) = F(ν)g(y), F ∈ C(N_Λ), g ∈ C_c(R^d): both sides are means of continuous functions of ν, namely F(ν)∫g dν and ∫F(ν−y)g(−y)dν(y) (F(ν_j−y) → F(ν−y) uniformly for y in compact sets if ν_j → ν). So (S2) holds for P and these h; both sides of (S2) are measures on N_Λ×R^d which are finite on compact sets, so they are equal. ∎

**(B) Typical points.** Let P satisfy (S2), and let 𝖯 be a Borel set of measures such that for P-almost all ν we have ν−x ∈ 𝖯 for ν-almost all x. Then ν ∈ 𝖯 or ν = 0, P-almost surely. *Proof.* Use (S2) with h(ν,y) = 1{ν ∉ 𝖯}e^{−|y|²}: E1{ν ∉ 𝖯}∫e^{−|y|²}dν = E∫1{ν−y ∉ 𝖯}e^{−|y|²}dν(y) = 0. ∎ Example: 0 ∈ supp ν or ν = 0 almost surely.

**(C) Additional data.** (A) and (B) will also be used for random pairs (ν,ζ), where ζ lies in a compact metrizable (or, in Section 2, standard Borel) space on which translations act, if (S2) holds in the form
(1.2) E∫h(ν,ζ,y)dν(y) = E∫h(ν−y,ζ−y,−y)dν(y), h ≥ 0 Borel.
The proofs are the same. *Example:* if ζ is independent of ν and has a translation invariant law, then (1.2) follows from (S2): with h̄(ν,y) = E_ζh(ν,ζ,y) the right side is E∫h̄(ν−y,−y)dν(y) = E∫h̄(ν,y)dν(y).

## 2. Lemma P
**Notation.** G_r(y) = e^{−|y|²/(2r)}, Φ_k(y) = r_k^{−s/2}(1−(y·e)²/r_k)G_{r_k}(y) = −r_k^{1−s/2}∂_e²G_{r_k}(y); Φ_k is even. By (1.1)-type estimates, for ν ∈ N_Λ
(2.1) ∫|Φ_k|(1+|y|/√r_k)dν ≤ CΛ, |∫Φ_k(z−y)dν(z)−∫Φ_k(z)dν(z)| ≤ CΛ|y|/√r_k for |y| ≤ √d·√r_k.
Let g_k(ν) = ∫Φ_kdν. The claim is (1/K)Σ_{k≤K}E[h g_k] ≥ −CΛ((1+log K)/K)^{1/2}. On {ν = 0} g_k = 0; below all means are over {ν ≠ 0}.

**Random cubes.** Let l = 1+⌈log_2K⌉, M = K+l. Let ζ be the following system of cubes: half-open cubes of the side 2^M√r_0 that tile R^d, shifted by a vector which is uniformly distributed in such a cube and independent of ν, and all their dyadic subcubes of the sides 2^j√r_0, 1−l ≤ j ≤ M. The law of ζ is translation invariant, so (1.2) holds. Let Q_j(x) be the cube of the side 2^j√r_0 which contains x. (Note 2^k√r_0 = √r_k.) For bounded Borel functions F(ν,ζ) let
(𝖤_jF)(ν,ζ) = ν(Q_j(0))^{−1}∫_{Q_j(0)}F(ν−y,ζ−y)dν(y).
By (B) ν(Q_j(0)) > 0 almost surely (the cubes of measure 0 form a ν-null set).

**Lemma 2.1.** 𝖤_j is the orthogonal projection in L²(ν,ζ) onto a subspace which decreases in j: 𝖤_j𝖤_i = 𝖤_i𝖤_j = 𝖤_{max(i,j)}. If 0 ≤ F ≤ 1, then 0 ≤ 𝖤_jF ≤ 1.
*Proof.* For y ∈ Q_j(0) the cube of ζ−y around 0 is Q_j(0)−y, and it has the same measure for ν−y. So 𝖤_jF does not change if (ν,ζ) is replaced by (ν−y,ζ−y), y ∈ Q_j(0). This gives 𝖤_j𝖤_i = 𝖤_i for i ≥ j, and 𝖤_i𝖤_j = 𝖤_i by Fubini in Q_i(0). *Symmetry:* E[F'·𝖤_jF] = E∫h(ν,ζ,y)dν(y) with h = F'(ν,ζ)F(ν−y,ζ−y)1{y ∈ Q_j(0)}/ν(Q_j(0)); (1.2) exchanges F and F'. ∎

**Lemma 2.2 (positivity).** E∫f(ν,ζ)f(ν−y,ζ−y)Φ_k(y)dν(y) ≥ 0 for every bounded Borel f.
*Proof.* G_{r_k} = c·G_{r_k/2}∗G_{r_k/2}, so Φ_k(y) = c'∫_{R^d}η(u)η(u−y)du with η = ∂_eG_{r_k/2} (an odd function), c' > 0. Let f_y = f(ν−y,ζ−y), 𝐅(u) = ∫f_yη(u−y)dν(y), G = G_1, 𝐍(u) = ∫G(u−z)dν(z) > 0 (functions of (ν,ζ) and u ∈ R^d; 𝐅 is bounded). For (ν−z,ζ−z) in place of (ν,ζ) they become 𝐅(u+z), 𝐍(u+z). The left side is c'E∫f_0η(u)𝐅(u)du = c'E∫∫f_0η(u)𝐅(u)G(u−z)𝐍(u)^{−1}du dν(z). By (1.2) (absolute convergence: the integral of the absolute values is E∫|f_0η𝐅|du < ∞) and the substitution u → u−z this is c'E∫∫f_zη(u−z)𝐅(u)G(u)𝐍(u)^{−1}du dν(z) = c'E∫𝐅(u)²G(u)𝐍(u)^{−1}du ≥ 0. ∎

**Proof of Lemma P.** Fix k, 1 ≤ k ≤ K, and let H = 𝖤_{k−l}h, H' = 𝖤_{k+l}h, H_y = H(ν−y,ζ−y), H'_y likewise; 0 ≤ H, H' ≤ 1.
*Step 1.* For y ∈ Q_{k−l}(0) we have |y| ≤ √d2^{−l}√r_k, so by (2.1) |g_k(ν−y)−g_k(ν)| ≤ CΛ2^{−l} and |g_k−𝖤_{k−l}g_k| ≤ CΛ2^{−l}. Hence E[h g_k] ≥ E[h𝖤_{k−l}g_k]−CΛ2^{−l} = E[H g_k]−CΛ2^{−l}.
*Step 2.* By (1.2) and Φ_k(−y) = Φ_k(y), E[H g_k] = E∫½(H_0+H_y)Φ_kdν(y) = E∫√H_0√H_yΦ_kdν(y)+½E∫(√H_0−√H_y)²Φ_kdν(y). The first term is ≥ 0 by Lemma 2.2 with f = √H. As (√a−√b)² ≤ |a−b| and by the Cauchy–Schwarz inequality and (2.1),
E[H g_k] ≥ −½E∫|H_0−H_y||Φ_k|dν(y) ≥ −½(CΛ)^{1/2}I_k^{1/2}, I_k = E∫|H_0−H_y|²|Φ_k(y)|dν(y).
*Step 3.* |H_0−H_y|² ≤ 3|H_0−H'_0|²+3|H'_0−H'_y|²+3|H'_y−H_y|². The first term contributes at most CΛe_k, e_k = E|H−H'|², by (2.1), and so does the third one by (1.2). The middle term is ≤ 3 and vanishes if 0 and y lie in the same cube of the side 2^{k+l}√r_0 = 2^l√r_k. For given ν and y the probability (over ζ) that they lie in different ones is ≤ √d|y|/(2^l√r_k). So by (2.1) the middle term contributes at most CΛ2^{−l}. Altogether I_k ≤ CΛ(e_k+2^{−l}).
*Step 4.* By Lemma 2.1 e_k = ‖𝖤_{k−l}h‖²−‖𝖤_{k+l}h‖², and the sum telescopes: Σ_{k=1}^Ke_k = Σ_{j=1−l}^{K−l}‖𝖤_jh‖²−Σ_{j=1+l}^{K+l}‖𝖤_jh‖² ≤ Σ_{j=1−l}^{l}‖𝖤_jh‖² ≤ 2l. So
(1/K)ΣE[h g_k] ≥ −CΛ2^{−l}−CΛ·(1/K)Σ_k(e_k+2^{−l})^{1/2} ≥ −CΛ2^{−l}−CΛ(2l/K+2^{−l})^{1/2}.
As 2^{−l} ≤ 1/(2K) and l ≤ 2+2 log K, this is ≥ −CΛ((1+log K)/K)^{1/2}. ∎ **Lemma P: PROVED** (only (S2) was used).

## 3. Averages over the scales
Let 𝒮 be the space of the symmetric real d×d matrices, ⟨A,B⟩ = tr AB; ≥ is the usual order. Fix χ ∈ C_c^∞((1,2)), χ > 0 on (1.2,1.8), χ ≥ 0, ∫_0^∞χ(ρ)dρ/ρ = 1. Let b: N_Λ → 𝒮 be one of the two functions
(3.1) b(ν) = ∫(I−sŷ⊗ŷ)|y|^{−s}χ(|y|)dν (for a → 0), b(ν) = ∫ŷ⊗ŷ|y|^{−s}χ(|y|)dν (for a → 2),
and m(ν) = ∫|y|^{−s}χ(|y|)dν. These functions are continuous, |b| ≤ CΛ, and b(ν^l) = ∫(…)|y|^{−s}χ(|y|/l)dν(y). For 0 < ε < 1 and a sign ς (ς = +1 for a → 0, ς = −1 for a → 2) let
(3.2) A_ε(ν) = ε∫_0^∞e^{−εt}b(ν^{e^{ςt}})dt.
A_ε is continuous on N_Λ (the integrals over [0,T] converge uniformly), |A_ε| ≤ CΛ, and
(3.3) A_ε(ν^{e^{ςh}}) = e^{εh}[A_ε(ν)−ε∫_0^he^{−εt}b(ν^{e^{ςt}})dt] for h ≥ 0; hence |A_ε(ν^l)−A_ε(ν)| ≤ CΛε|ln l| for all l > 0 with ε|ln l| ≤ 1.

**Lemma 3.1.** Let P satisfy (S1). Then E⟨∇g(A_ε(ν)), A_ε(ν)−b(ν)⟩ = 0 for every g ∈ C¹(𝒮).
*Proof.* By (S1) E g(A_ε(ν^{e^{ςh}})) = E g(A_ε(ν)). By (3.3) and the continuity of b the derivative of h ↦ A_ε(ν^{e^{ςh}}) at h = 0+ is ε(A_ε(ν)−b(ν)), and the difference quotients are bounded. Differentiate at h = 0 and divide by ε. ∎

**Lemma 3.2.** Let P_j be laws with (S1) on N_Λ, ε_j → 0, and let the laws of (ν,A_{ε_j}(ν)) under P_j converge weakly to the law of a pair (ν,B). Let Π be the orthogonal projection onto ker B. Then
(3.4) E⟨Π,b(ν)⟩ = 0.
*Proof.* Lemma 3.1 passes to the limit: E⟨∇g(B),B−b(ν)⟩ = 0 for g ∈ C¹(𝒮), since the function is continuous and bounded on the compact range. Let 0 ≤ φ ≤ 1 be in C_c(R), φ(0) = 1, φ_δ(x) = φ(x/δ), g_δ(B) = tr(∫_0^{B}φ_δ) (functional calculus). Then g_δ ∈ C¹(𝒮) and ∇g_δ(B) = φ_δ(B). For δ → 0 φ_δ(B) → Π, boundedly. So E⟨Π,B−b(ν)⟩ = 0, and ⟨Π,B⟩ = tr ΠB = 0. ∎

This is the main identity: *on the kernel of the averaged matrix the unaveraged matrix has the trace 0 in the mean.*

## 4. The case a → 0
Let P_j be stationary laws on N_Λ under which ν is almost surely K_{a_j}-reflectionless, a_j → 0, and P_j → P weakly. Let ς = +1, b(ν) = ∫(I−sŷ⊗ŷ)|y|^{−s}χ(|y|)dν, B_j = A_{a_j}. Passing to a subsequence, the laws of (ν,B_j(ν)) converge to the law of (ν,B); ν has the law P, which is stationary by (A).

**Lemma 4.1.** For ψ ∈ C_c^∞(B(0,q)), R ≥ 2q let I_a(ψ) = I_{a,R,ν}(ψ) be the expression in the definition of "K_a-reflectionless" with ψ in place of φ (without the condition ∫ψdν = 0; the integrals converge absolutely). Then a_jI_{a_j}(ψ) = ∫ψ(x)B_j(ν)x dν(x)+o(1), uniformly in ν ∈ N_Λ.
*Proof.* Near part: |K_a(x−y)||ψ(x)−ψ(y)| ≤ C_ψ|x−y|^{2−a−s}, so by (1.1) the double integral over B(0,R)² is bounded for a ≤ 1; the factor a_j makes it o(1). Far part, |x| < q, |y| > R ≥ 2q: DK_a(z) = |z|^{−s−a}(I−(s+a)ẑ⊗ẑ) is even, so K_a(x−y)−K_a(−y) = |y|^{−s−a}(I−(s+a)ŷ⊗ŷ)x+O(|x|²|y|^{−s−a−1}); the error contributes O(a_j) by (1.1), and s+a_j may be replaced by s with an error a_j·a_j∫_{|y|>R}|y|^{−s−a_j}dν = O(a_j). It remains to compare a_j∫_{|y|>R}(I−sŷ⊗ŷ)|y|^{−s−a_j}dν with B_j. By (3.2) and the substitution ρ = |y|e^{−t}
B_j(ν) = ∫(I−sŷ⊗ŷ)|y|^{−s}·a_j∫_0^∞e^{−a_jt}χ(|y|e^{−t})dt dν = a_j∫(I−sŷ⊗ŷ)|y|^{−s−a_j}κ_j(|y|)dν, κ_j(|y|) = ∫_0^{|y|}ρ^{a_j−1}χ(ρ)dρ.
κ_j = 0 on [0,1], κ_j is constant on [2,∞), and this constant tends to 1. So the difference is at most Ca_j∫_{1<|y|<R+2}|y|^{−s}dν+o(1)·a_j∫_{|y|>1}|y|^{−s−a_j}dν = o(1) by (1.1). ∎

**Step 1: supp ν ⊂ ker B a.s.** If ν is K_a-reflectionless, ψ_1, ψ_2 ∈ C_c^∞(B(0,q)), then φ = ψ_1∫ψ_2dν−ψ_2∫ψ_1dν is admissible, so I_a(ψ_1)∫ψ_2dν = I_a(ψ_2)∫ψ_1dν. Multiply by a_j. By Lemma 4.1 the continuous function
Θ(ν,B) = |∫ψ_1(x)Bx dν·∫ψ_2dν−∫ψ_2(x)Bx dν·∫ψ_1dν|
satisfies Θ(ν,B_j(ν)) = o(1) uniformly, P_j-almost surely. So EΘ(ν,B) = 0. With countably many pairs ψ_1, ψ_2 we get: almost surely Θ = 0 for all pairs. If ν ≠ 0, choose ψ_2 with ∫ψ_2dν ≠ 0; it follows that ∫ψ(x)Bx dν = β∫ψdν for all ψ with one vector β, so Bx = β for ν-almost all x, and for all x ∈ supp ν. By (B) 0 ∈ supp ν, so β = 0.

**Step 2: dim ker B = s a.s. on {ν ≠ 0}.** Let V = ker B, n = dim V, Π the projection onto V. On {ν ≠ 0} supp ν ⊂ V, so
⟨Π,b(ν)⟩ = ∫(n−s|Πŷ|²)|y|^{−s}χ(|y|)dν = (n−s)m(ν).
Moreover n ≥ s: if n < s, cover V∩B(0,ρ) by C(ρ/δ)^n balls of radius δ; so ν(B(0,ρ)) ≤ C(ρ/δ)^nΛδ^s → 0 for δ → 0, and ν = 0. On {ν = 0} b(ν) = 0. So ⟨Π,b(ν)⟩ ≥ 0, and by (3.4) (n−s)m(ν) = 0 almost surely on {ν ≠ 0}. By (3.3) and (S1) for P_j the pair (ν^l,B) has the same law as (ν,B) for every fixed l > 0 (E_jF(ν^l,B_j(ν^l)) = E_jF(ν,B_j(ν)) and B_j(ν^l)−B_j(ν) → 0 uniformly). So (n−s)m(ν^l) = 0 almost surely on {ν ≠ 0} for all rational l > 0. If ν ≠ 0, then m(ν^l) > 0 for some rational l, because ν({0}) = 0 and χ > 0 on (1.2,1.8). Hence n = s.

**Step 3: s not an integer.** Then Step 2 gives ν = 0 almost surely, which contradicts (S3).

**Step 4: s an integer.** By Steps 1, 2 almost surely ν = 0 or supp ν ⊂ V, V a linear subspace of dimension s. Let 𝓕 = {cH^s|_V: V a linear subspace, dim V = s, c ≥ 0}∩N_Λ, a compact subset of N_Λ.
**Lemma 4.2.** Let P be a stationary law for which almost surely ν = 0 or supp ν lies in a linear subspace of dimension s. Then P is the law of a random element of 𝓕.
*Proof.* Let 𝖯 be the set of all ν ∈ N_Λ for which lim_{l→0}ν^l exists and lies in 𝓕; it is a Borel set (l ↦ ν^l is continuous, so rational l suffice). Let supp ν ⊂ V, dim V = s. As ν(B(x,r)) ≤ Λr^s, ν = fH^s|_V with a bounded function f. For ν-almost all x, x ∈ V is a Lebesgue point of f, and then (ν−x)^l → f(x)H^s|_V for l → 0, because V−x = V. So ν−x ∈ 𝖯 for ν-almost all x, and by (B) ν ∈ 𝖯 almost surely (0 ∈ 𝖯 trivially). Let ν_0 = lim_{l→0}ν^l. By (S1) ν^l has the law P for every l, so ν_0 has the law P. ∎
This proves (ii) for a_j → 0.

## 5. The case a → 2
Let P_j be stationary laws on N_Λ under which ν is almost surely K_{a_j}-reflectionless, a_j → 2, ε_j = 2−a_j, P_j → P weakly. Now ς = −1, b(ν) = ∫ŷ⊗ŷ|y|^{−s}χ(|y|)dν ≥ 0, A_j := A_{ε_j}. So 0 ≤ A_j(ν) ≤ C_1ΛI. For ν ∈ N_Λ let 𝒜_j(ν) be the 𝒮-valued measure A_j(ν−x)dν(x).

**Lemma 5.1.** With I_a(ψ) as in Lemma 4.1, ε_jI_{a_j}(ψ) = ½∫d𝒜_j(ν)(x)∇ψ(x)+o(1), uniformly in ν ∈ N_Λ, for ψ ∈ C_c^∞(B(0,q)).
*Proof.* Far part: |K_a(x−y)−K_a(−y)| ≤ C|x||y|^{−s−a}, |x| < q, |y| > R ≥ 2q; by (1.1) the double integral is bounded for a ≥ 1. Near part: ψ(x)−ψ(y) = ⟨∇ψ(x),x−y⟩+O(|x−y|²); the remainder contributes at most C_ψ∫∫_{B(0,R)²}|x−y|^{3−a−s}dνdν, which is bounded by (1.1). The main term is ½ε_j∫[∫_{B(0,R)}|x−y|^{−s−2+ε_j}(x−y)⊗(x−y)dν(y)]∇ψ(x)dν(x), only |x| < q matters. With z = y−x the bracket times ε_j is ε_j∫ẑ⊗ẑ|z|^{−s+ε_j}d(ν−x)(z) over a set that contains B(0,q) and lies in B(0,R+q). By (3.2) and ρ = |z|e^t
A_j(ν−x) = ε_j∫ẑ⊗ẑ|z|^{−s+ε_j}κ_j(|z|)d(ν−x)(z), κ_j(|z|) = ∫_{|z|}^∞ρ^{−ε_j−1}χ(ρ)dρ;
κ_j = 0 on [2,∞), κ_j is constant on [0,1], and this constant tends to 1. By (1.1) the difference is ≤ Cε_j∫_{c<|z|<C'}|z|^{−s+ε_j}d(ν−x)+o(1)·ε_j∫_{|z|<1}|z|^{−s+ε_j}d(ν−x) = o(1). ∎

**The limit object.** Let 𝒳 be the set of the pairs (ν,𝒜), ν ∈ N_Λ, 𝒜 ≥ 0 an 𝒮-valued Radon measure with |∫⟨Ψ,d𝒜⟩| ≤ C_2Λ∫|Ψ|dν for Ψ ∈ C_c(R^d;𝒮); C_2 is chosen such that (ν,𝒜_j(ν)) ∈ 𝒳. 𝒳 is compact and metrizable. A_j is continuous, so ν ↦ 𝒜_j(ν) is continuous. We have 𝒜_j(ν−y) = 𝒜_j(ν)−y, and by (3.3) 𝒜_j(ν^l)−𝒜_j(ν)^l → 0 uniformly for fixed l, where 𝒜^l(E) = l^{−s}𝒜(lE). Passing to a subsequence, the laws of (ν,𝒜_j(ν),A_j(ν)) under P_j converge weakly to the law of a triple (ν,𝒜,B), (ν,𝒜) ∈ 𝒳, 0 ≤ B ≤ C_1ΛI. As in (A) we get from (S1), (S2) for P_j:
(5.1) (ν^l,𝒜^l,B) has the same law as (ν,𝒜,B), l > 0;
(5.2) (1.2) holds for ζ = 𝒜, so (B) may be used for (ν,𝒜);
(5.3) E F(ν,𝒜)B∫g dν = E∫F(ν−y,𝒜−y)g(−y)d𝒜(y) for F ∈ C(𝒳), g ∈ C_c(R^d).
(For (5.3) use (S2) for P_j with h(ν,y) = F(ν,𝒜_j(ν))A_j(ν)g(y), and A_j(ν−y)dν(y) = d𝒜_j(ν)(y); both sides are means of continuous functions of the triple.)

**Step 1: the density of 𝒜 is constant.** For (ν,𝒜) ∈ 𝒳 we have 𝒜 = A(x)dν(x) with a bounded function A ≥ 0. Let α(ν,𝒜) = lim_{r→0}𝒜(B(0,r))/ν(B(0,r)) if the limit exists and all ν(B(0,r)) > 0, otherwise α = 0 (open balls; r rational suffices, so α is a Borel function). By the differentiation theorem of Besicovitch A(x) = α(ν−x,𝒜−x) for ν-almost all x, and for ν-almost all x and all R > 0
l^{−s}∫_{B(x,lR)}|A(y)−A(x)|dν(y) ≤ ΛR^s·ν(B(x,lR))^{−1}∫_{B(x,lR)}|A(y)−A(x)|dν(y) → 0 (l → 0).
By (B), (5.2) this holds almost surely for x = 0 on {ν ≠ 0}: D(ν^l,𝒜^l) → 0 for l → 0, where D(ν,𝒜) = ∫_{B(0,R)}|α(ν−y,𝒜−y)−α(ν,𝒜)|dν(y); here α(ν^l,𝒜^l) = α(ν,𝒜) is used. By (5.1) D(ν^l,𝒜^l) has the same law as D(ν,𝒜). So D = 0 almost surely for all R ∈ N. Thus on {ν ≠ 0} almost surely 𝒜 = A_1ν with the constant matrix A_1 = α(ν,𝒜) ≥ 0. Let W = Im A_1 = (ker A_1)^⊥, k = dim W.

**Step 2: ker A_1 ⊂ ker B a.s. on {ν ≠ 0}.** By (5.3), then (5.2) for h(ν,𝒜,y) = F(ν,𝒜)α(ν,𝒜)g(y), E F(ν,𝒜)B∫g dν = E∫F(ν−y,𝒜−y)α(ν−y,𝒜−y)g(−y)dν(y) = E F(ν,𝒜)α(ν,𝒜)∫g dν. This holds for all F ∈ C(𝒳). So E[B | ν,𝒜] = A_1 on {ν ≠ 0}. Let Π_1 be the projection onto ker A_1. Then E1{ν ≠ 0}⟨Π_1,B⟩ = E1{ν ≠ 0}⟨Π_1,A_1⟩ = 0, and since B ≥ 0, BΠ_1 = 0 almost surely on {ν ≠ 0}.

**Step 3: supp ν ⊂ W a.s.** Let Π be the projection onto ker B. By (3.4) (Lemma 3.2 with ς = −1) E⟨Π,b(ν)⟩ = 0, and b(ν) ≥ 0. So almost surely ⟨b(ν)v,v⟩ = ∫⟨ŷ,v⟩²|y|^{−s}χ(|y|)dν = 0 for v ∈ ker B, in particular for v ∈ ker A_1 (on {ν ≠ 0}). By (5.1) and α(ν^l,𝒜^l) = α(ν,𝒜) the same holds for ν^l for all rational l > 0. The annuli l·{1.2 < |y| < 1.8} cover R^d∖{0}, and ν({0}) = 0. So y ⊥ ker A_1, i.e. y ∈ W, for ν-almost all y.

**Step 4: ν is invariant under the translations by W, a.s. on {ν ≠ 0}.** As in Section 4, Step 1, I_{a_j}(ψ_1)∫ψ_2dν = I_{a_j}(ψ_2)∫ψ_1dν holds P_j-almost surely for ψ_1, ψ_2 ∈ C_c^∞. Multiply by 2ε_j and use Lemma 5.1; in the limit, almost surely for all ψ_1, ψ_2 (first for a countable dense family)
(∫d𝒜∇ψ_1)∫ψ_2dν = (∫d𝒜∇ψ_2)∫ψ_1dν.
Let ν ≠ 0. Choose ψ_2 with ∫ψ_2dν ≠ 0. With Step 1: A_1∫∇ψdν = λ∫ψdν for all ψ ∈ C_c^∞ with one vector λ. Let u ∈ R^d, w = A_1u. Then ∫∂_wψdν = ⟨λ,u⟩∫ψdν. Apply this to the translates ψ(·+tw): the function f(t) = ∫ψ(x+tw)dν(x) satisfies f' = ⟨λ,u⟩f, so f(t) = f(0)e^{t⟨λ,u⟩}. But |f(t)| ≤ ‖ψ‖_∞Λρ^s if supp ψ lies in a ball of radius ρ. So ⟨λ,u⟩ ≠ 0 would give f(0) = 0 for all ψ, that is ν = 0. Hence f is constant: ν is invariant under translations by w, for every w ∈ Im A_1 = W.

**Step 5: conclusion.** On {ν ≠ 0} almost surely ν lives on W (Step 3) and is invariant under W (Step 4). So ν = cH^k|_W with a number c > 0. As ν ∈ N_Λ, cω_kr^k ≤ Λr^s for all r > 0; r → 0 and r → ∞ give k = s. So if s is not an integer, ν = 0 almost surely, a contradiction to (S3). If s is an integer, P is the law of cH^s|_W with a random subspace W of dimension s and a random c ≥ 0. This proves (ii) for a_j → 2.

## 6. End of the proof of Theorem E1
(ii) Let P be a weak limit of (P_j) along a subsequence. If a_j → 0 along it, Section 4 applies, if a_j → 2, Section 5. **PROVED.**
(i) Let s be not an integer and suppose that there is no such a_0. Then for every n ≥ 2 there are a_n ∈ (0,1/n)∪(2−1/n,2) and a stationary law P_n on N_Λ under which ν is almost surely K_{a_n}-reflectionless. The set of all Borel probabilities on the compact space N_Λ is weakly compact. So a subsequence of (P_n) converges weakly to a law P with a_n → 0 or a_n → 2. By (A) P is stationary, and Section 4, Step 3, or Section 5, Step 5, gives a contradiction. The number a_0 depends on s, d, Λ only (it is not effective). **PROVED.**

## 7. Remarks
1. Lemma P is not used in this proof of Theorem E1. Its role (positivity of averages over the scales) is taken over by (3.4), an exact identity that follows from (S1) alone.
2. Where the hypotheses enter: (S1) in (3.4), (5.1) and in the identification of the limit laws; (S2) in (B), (5.2), (5.3); (S3) only to exclude ν = 0. The reflectionless property is used only after multiplication by a_j resp. 2−a_j, in the limit.
3. In the case a → 0 the matrix B is an average over large scales (up to e^{1/a_j}) and need not be ≥ 0; (3.4) does not need this. In the case a → 2 it is an average over small scales and ≥ 0.
4. *Used without proof:* weak compactness of probabilities on compact metric spaces; Besicovitch's differentiation theorem for Radon measures; the derivative of B ↦ tr Φ(B) is Φ'(B).
5. *Level:* 1 (from the statements only; no request for key lemmas). No numerics were needed. The proof gives no value for a_0.
