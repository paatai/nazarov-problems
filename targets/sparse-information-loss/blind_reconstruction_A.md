Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of target `sparse-information-loss` (N028)

* Statements file: `blind_statements_A.md`, md5 `6e8cceec1b10277dee4f7c8bfd5d1300`. Nothing else in the target folder was opened. (Disclosure: at 01:06 PT, in the same step in which I read the rules, I listed the file names of the target folder once; I saw the names `SKETCH.md`, `constructor_A.md`, `code_A` and opened none of them.) The only outside source used for the proofs is [LN] = arXiv:1508.05639v1 (Definition 2.1, Theorem 3.1, Lemmas 6.3 and 6.6, Section 8, Theorem 13.2, Section 14; read in the arXiv version).
* Start: Tuesday, December 22, 2026, 01:06 PT. First complete version (all proofs, before any literature search): 01:33 PT. Final version: 02:07 PT.

## 1. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | VALID | Section 3 |
| Theorem 1′ (a), (b) | VALID (N depends also on the fixed mollifier η) | Section 3 |
| Proposition 1 | VALID | Section 3 |
| Definition of a "monotone inequality" | does not make Theorem 1 trivial or empty, but Theorem 1 is exactly equivalent to two-sided pointwise domination (Proposition M) | Section 3.4 |
| Theorem 3 (a), (b), (c), (d), (e) | VALID | Sections 4–6 |
| Theorem 2 | VALID | Sections 4–6 |
| Proposition 4 | VALID, with an absolute constant c | Section 7.1 |
| Theorem 4: upper bound, pointwise form, sharpness | VALID | Section 7.2, 7.3 |
| Theorem 5 (a) | VALID, with an absolute constant in place of C_n | Section 8.2 |
| Theorem 5 (b) | VALID | Section 8.1 |

All proofs below are complete. Imported are only: the results of [LN] listed above, the L^p theory of Calderón–Zygmund operators and of Haar multipliers on unweighted L^p, the standard properties of the paraproduct of David and Journé, Doob's inequality and Hilbert's inequality.

**Idea of the counterexamples.** Over a cube R with ⟨σ⟩_R ≈ x the weight w doubles N times along a chain of nested cubes R = R_0 ⊃ R_1 ⊃ … ⊃ R_N while the averages of σ stay constant; on the rest of R the average of σ grows while w stays constant. Operators with T1 = 0 do not notice a constant σ, but a sparse operator adds up the N equal averages. Each chain uses only the part ε = 2^{−nN} of the σ-mass, so the step can be repeated 1/ε times, and in this way almost the whole σ-mass is used.

**Conventions.** |x| = max|x_i|. ℓ_Q is the side of Q, c_Q its centre, tQ the concentric cube with side tℓ_Q. All dyadic cubes are half-open. p′ = p/(p−1). C_n, C_{n,p}, … may change from line to line. Haar functions: h_I^e, e = 1, …, 2ⁿ−1, the standard ones, so |h_I^e| = |I|^{−1/2}1_I. Δ_I h = Σ_e (h,h_I^e)h_I^e; it is constant on the children of I. A Haar multiplier with |ε_{I,e}| ≤ 1 has norm at most 1 on L²(ℝⁿ) and at most C_{n,p} on L^p(ℝⁿ), 1 < p < ∞.

## 2. Tools

**(T1) Splitting** [LN, Lemma 6.6]. A Λ₀-Carleson family is, for every integer m ≥ 2, a union of m families that are (1+(Λ₀−1)/m)-Carleson. If the family is finite, one can take the classes {Q : d(Q) ≡ a mod m}, where d(Q) is the number of cubes of the family that strictly contain Q. (Reason: for a cube Q of the family, the total measure of the k-th generation of its descendants does not increase with k, so the generations m, 2m, … together have at most the measure Σ_{Q′⊊Q}|Q′|/m ≤ (Λ₀−1)|Q|/m.) Also: Λ-Carleson is the same as 1/Λ-sparse [LN, Section 6.1].

**(T2) Three lattices** [LN, Theorem 3.1]. {3Q : Q ∈ 𝒟} is a union of 3ⁿ dyadic lattices 𝒟^{(i)}. If 𝒮 ⊂ 𝒟 is Λ-Carleson, then {3Q : Q ∈ 𝒮} is a union of 3ⁿ families 𝒮^{(i)} ⊂ 𝒟^{(i)}, each of them 3ⁿΛ-Carleson: the cubes Q ∈ 𝒮 with 3Q ⊂ R lie in R, and the maximal ones are disjoint, so Σ|3Q| ≤ 3ⁿΛ|R|.

**(T3) Carleson embedding.** Let μ be a measure, 𝒯 a finite family of sets of finite positive measure, any two of them nested or disjoint, and a_R ≥ 0 with Σ_{R′∈𝒯, R′⊂R} a_{R′} ≤ Aμ(R) for R ∈ 𝒯. Then Σ_R a_R⟨|f|⟩_{R,μ}^p ≤ A(p′)^p‖f‖^p_{L^p(μ)}, 1 < p < ∞. *Proof.* The maximal sets with ⟨|f|⟩_{R,μ} > λ are disjoint and lie in {M_𝒯 f > λ}, so Σ{a_R : ⟨|f|⟩_{R,μ} > λ} ≤ Aμ(M_𝒯 f > λ). Integrate pλ^{p−1}dλ and use Doob's inequality. ∎

**(T4) A Hardy type inequality.** Let R be a cube, g ≥ 0 supported in R and 1 < p < ∞. Then ‖∫_R|x−y|^{−n}g(y)dy‖_{L^p(ℝⁿ∖R)} ≤ C_{n,p}‖g‖_p. *Proof.* ℝⁿ∖R is covered by 2n half-spaces that do not meet R; let {x_1 < 0} be one of them, with R ⊂ {y_1 ≥ 0}. Then |x−y| ≥ ½(|x_1|+y_1+|x̄−ȳ|), where x = (x_1,x̄). The kernel u ↦ (s+|u|)^{−n} on ℝ^{n−1} has L¹ norm ≤ C_n/s. By Minkowski's and Young's inequalities the L^p(dx̄) norm of the integral is at most C_n∫_0^∞(|x_1|+y_1)^{−1}‖g(y_1,·)‖_p dy_1, and Hilbert's inequality in L^p(0,∞) finishes the proof (for n = 1 there is no x̄). ∎

**(T5) Smooth sums over a sparse family.** Let 𝒬 be a δ-sparse family of cubes of one dyadic lattice, L ≥ 1, and let a_Q, b_Q, Q ∈ 𝒬, be functions with support in 3Q, |a_Q|,|b_Q| ≤ 1, |a_Q(x)−a_Q(x′)|, |b_Q(x)−b_Q(x′)| ≤ min(2, L|x−x′|/ℓ_Q). Then Th = Σ_Q|Q|^{−1}(∫hb_Q)a_Q is a Calderón–Zygmund operator with ‖T‖_{L²→L²} ≤ C_n/δ, C_K ≤ C_n, ω(t) = C_n min(1,Lt). So ‖T‖_{CZ} ≤ C_n(1/δ+1+log L).
*Proof.* If x,y ∈ 3Q, then ℓ_Q ≥ |x−y|/3, and for each side length at most 3ⁿ cubes Q of the lattice satisfy x ∈ 3Q. So |K(x,y)| ≤ Σ3ⁿℓ_Q^{−n} (over the dyadic side lengths ≥ |x−y|/3) ≤ C_n|x−y|^{−n}. If |x−x′| ≤ ½|x−y| and a_Q(x)b_Q(y) ≠ 0 or a_Q(x′)b_Q(y) ≠ 0, then ℓ_Q ≥ |x−y|/6. So |K(x,y)−K(x′,y)| ≤ C_nΣℓ_Q^{−n}min(2,L|x−x′|/ℓ_Q) ≤ C_n|x−y|^{−n}min(1,L|x−x′|/|x−y|). The same holds in y. Finally |(Th,g)| ≤ 9ⁿΣ|Q|⟨|h|⟩_{3Q}⟨|g|⟩_{3Q} ≤ 9ⁿδ^{−1}Σ_Q∫_{E_Q}Mh·Mg ≤ C_nδ^{−1}‖h‖_2‖g‖_2 with the maximal function M over all cubes. ∎

**(T6) Values of T1_R.** Let T be a Calderón–Zygmund operator with T1 ∈ L^∞ modulo constants. For every cube R, |T1_R| ≤ C_n(‖T‖_{CZ}+‖T1‖_*) almost everywhere on ½R. *Proof.* Let ψ ∈ L^∞ have mean 0 and support in ½R. By the definition of T1, (T1,ψ) = (T1_R,ψ)+∫_{ℝⁿ∖R}∫[K(x,y)−K(c_R,y)]ψ(x)dx dy. For x ∈ ½R and y ∉ R we have |x−c_R| ≤ ℓ_R/4 ≤ ½|y−c_R|, so e(x) = ∫_{ℝⁿ∖R}[K(x,y)−K(c_R,y)]dy satisfies |e(x)| ≤ ∫_{|u|≥ℓ_R/2}ω(ℓ_R/(4|u|))|u|^{−n}du ≤ C_n∫_0^{1/2}ω(t)dt/t. Hence T1_R = b−e+const on ½R with |b| ≤ ‖T1‖_*. The constant is bounded by C_n(‖T‖_{CZ}+‖T1‖_*), because ⟨|T1_R|²⟩_{½R} ≤ 2ⁿ‖T‖²_{L²→L²}. ∎

**(T7) Kernel of a Haar multiplier.** Let h be integrable with support in a finite union H of dyadic cubes and x ∉ H. Then |T_εh(x)| ≤ C_n∫|x−y|^{−n}|h(y)|dy. Indeed only the cubes I ∋ x that meet H contribute, |Σ_eε_{I,e}h_I^e(x)h_I^e(y)| ≤ 2ⁿ|I|^{−1}, the cubes that contain two given points x and y are nested, and their sides are at least |x−y|.

## 3. Theorems 1 and 1′, Proposition 1, and the notion of a monotone inequality

### 3.1 Positive operators that dominate sparse operators

**Lemma 3.1.** Let 𝒮 be Λ-Carleson. Fix a smooth φ with 0 ≤ φ ≤ 1, φ = 1 on [−1,1]ⁿ, supp φ ⊂ (−3/2,3/2)ⁿ, and put φ_Q(x) = φ((x−c_Q)/ℓ_Q). Then φ_Q = 1 on 2Q and supp φ_Q ⊂ 3Q. There is c = c(n,m,ρ,Λ) > 0 such that
K(x,y_1,…,y_m) = c Σ_{Q∈𝒮}|Q|^{−m}φ_Q(x)∏_iφ_Q(y_i) is the kernel of an operator T_𝒮 ∈ CZ_m^+(ρ).

*Proof.* Let s = max_i|x−y_i| > 0. If K(x,y) ≠ 0 at a term Q, then 3ℓ_Q ≥ s, and there are at most 3ⁿ such cubes of each side length. So the series and its derivatives converge locally uniformly off the diagonal {y_1 = … = y_m = x}; K is smooth there, 0 ≤ K ≤ cC s^{−nm}, |∇K| ≤ cC s^{−nm−1} in all variables. *Continuity in the form of* [LN, Section 8]: let x′,x″ ∈ Q, t ≥ 2 and y_i ∉ tQ for some i. For x on the segment [x′,x″] we have |x−y_i| ≥ (t−1)ℓ_Q/2 ≥ tℓ_Q/4, so |K(x′,y)−K(x″,y)| ≤ cC t^{−1}(tℓ_Q)^{−nm}. Since ρ is increasing and subadditive and ρ ≢ 0, we have ρ(1) > 0 and ρ(1) ≤ ⌈1/s⌉ρ(s) ≤ (2/s)ρ(s) for 0 < s ≤ 1; so t^{−1} ≤ 2ρ(t^{−1})/ρ(1). *Weak type:* T_𝒮[|f|] ≤ c3^{nm}Σ_{Q∈𝒮}∏⟨|f_i|⟩_{3Q}1_{3Q}. By (T2) this is a sum of 3ⁿ sparse operators with constant 3ⁿΛ, and Lemma 3.2 applies. If c is small enough, then all constants are at most 1. ∎

**Lemma 3.2.** If 𝒮 is Λ-Carleson, then |{𝒜_{𝒮,m}[f] > α}| ≤ C(n,m,Λ)(α^{−1}∏‖f_i‖_1)^{1/m} for f_i ≥ 0.
*Proof.* Let ‖f_i‖_1 = 1. Let Ω_i = {M^𝒟f_i > α^{1/m}} = ∪J with the maximal cubes J; |Ω_i| ≤ α^{−1/m}. Let g_i = f_i off Ω_i and g_i = ⟨f_i⟩_J on J. Then ‖g_i‖_1 = 1 and g_i ≤ 2ⁿα^{1/m}. If x ∉ Ω = ∪Ω_i, then no cube Q ∋ x of 𝒮 lies in one of the cubes J, so ⟨f_i⟩_Q = ⟨g_i⟩_Q and 𝒜_{𝒮,m}[f](x) = 𝒜_{𝒮,m}[g](x). With the disjoint sets E_Q, |E_Q| ≥ |Q|/Λ: for m ≥ 2, ∫𝒜_{𝒮,m}[g] ≤ ΛΣ|E_Q|∏⟨g_i⟩_Q ≤ Λ∏‖M^𝒟g_i‖_m ≤ C∏‖g_i‖_m ≤ Cα^{(m−1)/m}; so |{x ∉ Ω : 𝒜_{𝒮,m}[f] > α}| ≤ Cα^{−1/m}. For m = 1, ‖𝒜_𝒮g‖_2 ≤ 4Λ‖g‖_2 ≤ Cα^{1/2}, and the same follows. ∎

### 3.2 Proof of Theorem 1

*First inequality.* Let T ∈ CZ_m(ρ). By [LN, Theorem 13.2] for every f there are 14·3ⁿ-Carleson families 𝒮_1,…,𝒮_{3ⁿ} with |T[f]| ≤ CΣ_j𝒜_{𝒮_j,m}[|f|] a.e., C = C(n,m,ρ). By (T1) every 𝒮_j is a union of m′ = m′(n,Λ) families that are Λ-Carleson; here Λ > 1 is used. So |T[f]| ≤ NΣ_{k≤N}g_k, where each g_k is 𝒜_{𝒮,m}[|f|] with a Λ-Carleson family (possibly empty), N ≥ max(C,3ⁿm′). By (M1), (M3) and (M2), Φ(f;|T[f]|) ≤ κ(N)max_kΦ(f;g_k) = κ(N)max_kΦ(|f|;g_k) ≤ κ(N)‖Sp_m(Λ)‖_Φ.

*Second inequality.* Let 𝒮 be Λ-Carleson and T_𝒮, c as in Lemma 3.1. As φ_Q ≥ 1_Q, |𝒜_{𝒮,m}[f]| ≤ 𝒜_{𝒮,m}[|f|] ≤ c^{−1}T_𝒮[|f|] ≤ N(g_1+…+g_N) with g_k = T_𝒮[|f|] and N ≥ 1/c. So Φ(f;|𝒜_{𝒮,m}[f]|) ≤ κ(N)Φ(|f|;T_𝒮[|f|]) ≤ κ(N)‖CZ_m^+(ρ)‖_Φ. The third inequality is the inclusion CZ_m^+(ρ) ⊂ CZ_m(ρ). Take the larger one of the two numbers N. ∎

### 3.3 Proof of Theorem 1′ and of Proposition 1

**(a)** Let f_i = μ_i∗η_ε ∈ L_0^∞ and ν_i = |μ_i|; then |f_i| ≤ ν_i∗η_ε. By [LN, Theorem 13.2] there are families 𝒮_1,…,𝒮_{3ⁿ} (they depend on f), 14·3ⁿ-Carleson, with |T[f](z)| ≤ CΣ_jΣ_{Q∈𝒮_j}∏⟨|f_i|⟩_Q1_Q(z) for a.e. z. We multiply by η_ε(z−x) and integrate over z. Since η is even, for **every** x
|T^ε[μ](x)| ≤ CΣ_jΣ_{Q∈𝒮_j}∏_i⟨ν_i∗η_ε⟩_Q·(1_Q∗η_ε)(x).
*Cubes with ℓ_Q ≥ ε.* 1_Q∗η_ε ≤ 1_{3Q}, and ⟨ν_i∗η_ε⟩_Q = |Q|^{−1}∫1_Q∗η_ε dν_i ≤ 3ⁿ⟨ν_i⟩_{3Q}. So these cubes give at most 3^{nm}Σ_{Q∈𝒮_j}∏⟨ν_i⟩_{3Q}1_{3Q}(x), and by (T2), (T1) the family {3Q : Q ∈ 𝒮_j} is a union of a bounded number of Λ-Carleson families.
*Cubes with ℓ_Q < ε.* If (1_Q∗η_ε)(x) ≠ 0, then Q ⊂ B(x,2ε), and on Q we have ν_i∗η_ε ≤ ‖η‖_∞ε^{−n}ν_i(B(x,3ε)). Also Σ(1_Q∗η_ε)(x) ≤ ‖η‖_∞ε^{−n}Σ{|Q| : Q ∈ 𝒮_j, ℓ_Q < ε, Q ⊂ B(x,2ε)} ≤ ‖η‖_∞ε^{−n}·14·3ⁿ|B(x,2ε)|, by the Carleson condition for the maximal cubes of this sum. So these cubes give at most C∏_iε^{−n}ν_i(B(x,3ε)). Take a dyadic lattice with a generation of side ℓ ∈ [6ε,12ε), and let Q ∋ x be its cube of side ℓ. Then B(x,3ε) ⊂ 3Q and ε^{−n} ≤ 36ⁿ|3Q|^{−1}. The cubes 3Q with ℓ_Q = ℓ form one generation in each of the 3ⁿ lattices 𝒟^{(i)}; one generation is a 1-Carleson family. So the last product is at most CΣ_{i≤3ⁿ}Σ_{3Q∈𝒟^{(i)},ℓ_Q=ℓ}∏⟨ν_i⟩_{3Q}1_{3Q}(x). This proves (a) with N = N(n,m,ρ,Λ,‖η‖_∞).

**(b)** Let T = T_𝒮 be the operator of Lemma 3.1, μ_i ≥ 0 and ε ≤ ¼min ℓ_Q. For x ∈ Q ∈ 𝒮 we have B(x,ε) ⊂ 2Q, so ∫η_ε(z−x)φ_Q(z)dz = 1, and φ_Q∗η_ε = 1 on Q, so ∫φ_Q·(μ_i∗η_ε) = ∫(φ_Q∗η_ε)dμ_i ≥ μ_i(Q). All terms of the kernel are non-negative. So T^ε[μ](x) ≥ cΣ_{Q∈𝒮}∏⟨μ_i⟩_Q1_Q(x) for all x. ∎

**Proposition 1.** Let b = T1, b′ = T^*1 for T ∈ 𝒯^δ; ‖b‖_{BMO},‖b′‖_{BMO} ≤ C(n,δ). Let C be a large constant that depends on n and δ (and on the choice of the functions in the paraproduct). We use the well-known facts: C^{−1}Π_b ∈ 𝒯^δ if ‖b‖_{BMO} ≤ 1 (the kernel of Π_b satisfies the standard estimates with exponent 1), Π_b1 = b, Π_b^*1 = 0.
1. *Every T ∈ 𝒯^δ is dominated by sparse operators:* T has the weak type (1,1) with constant C(n,δ), and in the condition of [LN, Section 8] one can take ρ(t) = Ct^δ (for x′,x″ ∈ Q and y ∉ tQ with t ≥ 5 we have |x′−x″| ≤ ℓ_Q ≤ ½|x′−y|; for 2 ≤ t < 5 use the bound of |K|). So |Tf| ≤ N(g_1+…+g_N) with sparse g_k = 𝒜_{𝒮_k}|f|.
2. *Every sparse operator is dominated by one T ∈ 𝒯^δ:* the operator T_𝒮 of Lemma 3.1 (m = 1) with a small factor c; it is bounded in L² by (T5), and |K(x,y)−K(x′,y)| ≤ t|x−y|^{−n} ≤ t^δ|x−y|^{−n}, t = |x−x′|/|x−y| ≤ ½.
3. *Every T ∈ 𝒯^δ is a sum:* T = T_0+Π_b+Π_{b′}^* with T_01 = b−b−0 = 0, T_0^*1 = b′−0−b′ = 0 and C^{−1}T_0 ∈ 𝒯_0^δ. So |Tf| ≤ C(g_1+g_2+g_3) with g_1 = |C^{−1}T_0f|, g_2 = |Π_{b/C}f|, g_3 = |Π_{b′/C}^*f|.
4. 𝒯_0^δ ∪ C^{−1}𝒫 ∪ C^{−1}𝒫^* ⊂ 𝒯^δ.
Each of the six comparisons of two of the three numbers follows by one application of (M1)–(M3): 𝒯^δ by Sp: 1; Sp by 𝒯^δ: 2; 𝒯^δ by the maximum: 3; the maximum by 𝒯^δ: 4; Sp by the maximum: 2 and 3 for the function |f|; the maximum by Sp: 4 and 1. ∎

### 3.4 Does the definition of a monotone inequality make a statement trivial?

**Proposition M.** Let 𝒯, 𝒯′ ≠ ∅ be two classes of operators on (L_0^∞)^m. The following are equivalent.
(A) There is N_0 with ‖𝒯‖_Φ ≤ κ_Φ(N_0)‖𝒯′‖_Φ for every monotone inequality Φ.
(B) There is N_1 such that for all T ∈ 𝒯 and f there are T′_k ∈ 𝒯′ and f^{(k)} with |f_i^{(k)}| = |f_i|, k ≤ N_1, and |T[f]| ≤ N_1Σ_{k≤N_1}|T′_k[f^{(k)}]| a.e.
*Proof.* (B) ⇒ (A) is the argument of Section 3.2. (A) ⇒ (B): let Φ_0(f;g) be the smallest integer λ ≥ 1 such that g ≤ λΣ_{k≤λ}|T′_k[f^{(k)}]| a.e. for some T′_k ∈ 𝒯′, |f^{(k)}| = |f|, and ∞ if there is none. (M1) and (M2) are clear. If Φ_0(f;g_k) ≤ λ for k ≤ N, then NΣg_k ≤ NλΣ(at most Nλ terms), so (M3) holds with κ(N) = N. Moreover ‖𝒯′‖_{Φ_0} = 1. So (A) gives Φ_0(f;|T[f]|) ≤ N_0 for all T ∈ 𝒯 and f, which is (B). ∎

So the definition is as wide as it can be, and Theorem 1 is *equivalent* to the two pointwise statements "every T ∈ CZ_m(ρ) is dominated by N sparse operators" (this is [LN, Theorem 13.2], the deep part) and "every sparse operator is dominated by N positive Calderón–Zygmund operators" (Lemma 3.1, elementary). Consequences.
* Theorem 1 is neither empty nor trivially true. The quotient of the norms in ‖T[f]‖_{L^p(w)} ≤ N∏‖f_i‖_{L^{p_i}(v_i)}, its weak type version, and modular inequalities ∫Ψ(|Tf|)w ≤ N∫Ψ(|f|)v with Ψ of class Δ_2 are monotone inequalities, and they separate classes: for Φ(f;g) = ‖g‖_∞/‖f‖_∞ the maximal operator has ‖M‖_Φ = 1 and ‖Sp_1(Λ)‖_Φ = ∞.
* What Theorem 1 adds to [LN, Theorem 13.2] is only Lemma 3.1. It compares suprema over whole classes. (M2) lets the function f be replaced by |f|, and the operator may change with f. So it says nothing about a single operator or about subclasses. That this restriction is essential is shown by Theorem 3: Φ(f;g) = ‖g‖_{L²(w)}/‖f/σ‖_{L²(σ)} is a monotone inequality, and ‖𝒦_0‖_Φ < ∞ = ‖Sp_1(Λ)‖_Φ. By Proposition 1 the difference is caused by the paraproducts alone.
* Hypotheses. Λ > 1 is used only for (T1), but it is necessary: for Λ = 1 and Φ(f;g) = ‖g‖_∞/‖f‖_∞ (m = 1) we have ‖Sp_1(1)‖_Φ ≤ 1 and ‖CZ_1(ρ)‖_Φ = ∞. The logarithmic Dini condition is used only in the first inequality. For m = 1 it can be replaced by ∫_0^1ρ(t)dt/t < ∞, because the pointwise domination holds under this condition (Lerner and Ombrosi, J. Geom. Anal. 30 (2020), Theorem 2.2; read in arXiv:1901.00195), and the rest of the proof does not change.

## 4. The construction

### 4.1 Geometry

Fix N ≥ 3 and put ε = 2^{−nN}, K = 2^{nN} = 1/ε, x_j = 4^{nj}. For a dyadic cube R = a+r[0,1)ⁿ let q_R be its centre and
R_0 = R, R_i = q_R+2^{−i}r[−1,0)ⁿ (1 ≤ i ≤ N), F(R) = R_N.
R_{i+1} is a dyadic child of R_i, |F(R)| = ε|R|, and |x−q_R| ≤ r/8 on F(R). Let 𝒫(R) be the set of the 2^{nN}−1 dyadic subcubes P ≠ F(R) of R with side 2^{−N}r. For P = b+ℓ_P[0,1)ⁿ let R′(P) = b+ℓ_P[¼,½)ⁿ. This is a dyadic cube of side ℓ_P/4 (a grandchild of P), and
(4.1) |x−y| ≥ ℓ_P/4 for x ∈ R′(P), y ∉ P.

Let Q_0 be a cube z+[0,1)ⁿ, z ∈ ℤⁿ, and ℛ_0 = {Q_0}, ℛ_{j+1} = {R′(P) : P ∈ 𝒫(R), R ∈ ℛ_j}, 0 ≤ j < K. All R ∈ ℛ_j have the same side r_j; let λ_j = 2^{−N}r_j be the side of the cubes P ∈ 𝒫_j := ∪_{R∈ℛ_j}𝒫(R); r_{j+1} = λ_j/4. Put

G_j = ∪ℛ_j, F_j = ∪_{R∈ℛ_j}F(R) and E_j = G_j∖(F_j∪G_{j+1}) for j < K, F_K = G_K, B_j = F_j∪E_j for j < K, B_K = F_K.

Then B_j = G_j∖G_{j+1} for j < K, and Q_0 is the disjoint union of B_0,…,B_K. As x_{j+1}|R′(P)| = x_j|P|, we get for R ∈ ℛ_j and k ≥ j
(4.2) x_k|G_k∩R| = (1−ε)^{k−j}x_j|R|, x_j|F_j| = ε(1−ε)^j (j < K).

**The family.** 𝒮^{(N)} = {R_i : R ∈ ℛ_j, 0 ≤ j < K, 0 ≤ i ≤ N}.

**Lemma 4.1.** 𝒮^{(N)} consists of dyadic subcubes of Q_0 (so 𝒮^{(N)} ⊂ 𝒟_0), it is 3/8-sparse, it satisfies condition (i) of Theorem 4 with r = N+2 and condition (ii) with r = nN.
*Proof.* For i < N the set R_i∖R_{i+1} is a union of cubes P ∈ 𝒫(R). Put E_{R_i} = (R_i∖R_{i+1})∩E_j for i < N and E_{R_N} = F(R). These sets are pairwise disjoint, and for i < N |E_{R_i}| = (1−4^{−n})(1−2^{−n})|R_i| ≥ ¾·½|R_i|. The smallest cube of 𝒮^{(N)} that strictly contains R_{i+1} is R_i. If P ⊂ R_i∖R_{i+1}, the smallest one that strictly contains R′(P) is R_i, and ℓ_{R_i} = 2^{−i}r_j = 2^{N+2−i}ℓ_{R′(P)}. This is (i). The children of R_i, i < N, are R_{i+1} and at most 2^{n(N−i)}−2^{n(N−i−1)} cubes R′(P); together at most 2^{nN}. R_N has no children. ∎

### 4.2 Weights

Let 1 < p < ∞, c_1 ≥ 1. A pair of weights σ, w that vanish outside Q_0 is called *admissible* (with constants p, c_1) if
(A1) σ ≤ c_1x_j on B_j, 0 ≤ j ≤ K;
(A2) for every j ≤ K there is X_j ∈ [x_j,c_1x_j] with ⟨σ⟩_R = X_j for all R ∈ ℛ_j;
(A3) w ≤ c_1x_j^{1−p} on F_j, 0 ≤ j ≤ K, and w ≤ c_1εx_j^{1−p} on E_j, 0 ≤ j < K.

*Example 1.* σ_0 = x_j on F_j (0 ≤ j ≤ K), σ_0 = 0 on ∪E_j, and σ_+ = σ_0+1_{∪E_j}; w_p = x_j^{1−p} on F_j (j < K), w_p = εx_j^{1−p} on E_j (j < K), w_p = εx_K^{1−p} on F_K.
For σ_0 we have (backward induction in j, with x_{j+1}|R′(P)| = x_j|P|)
(4.3) σ_0(J) = x_j|J| for J = F(R), for J = P ∈ 𝒫(R) and hence for J = R_i, 0 ≤ i ≤ N (R ∈ ℛ_j, j < K), and σ_0(R) = x_j|R| for R ∈ ℛ_j, j ≤ K.
So (σ_0,w_p) is admissible with c_1 = 1. Since ⟨σ_+⟩_R = x_j+|R∩∪E_k|/|R| is the same for all R ∈ ℛ_j and lies in [x_j,2x_j], (σ_+,w_p) is admissible with c_1 = 2. All these weights are bounded, and σ_+, w_p > 0 on Q_0. Note σ_0(Q_0) = 1, and by (4.2)
(4.4) Σ_{j<K}σ_0(F_j) = 1−(1−ε)^K ≥ 1−1/e.

*Example 2 (one weight).* p = 2. Let F^σ(R) and F^w(R) be the halves {y_1 < y_1(c_{F(R)})} and {y_1 ≥ y_1(c_{F(R)})} of F(R). For R ∈ ℛ_j, j < K: σ = 2x_j, w = ε²/(2x_j) on F^σ(R); σ = ε²x_j/2, w = 2/x_j on F^w(R); σ = εx_j, w = ε/x_j on E_j; and σ = x_K, w = ε²/x_K on F_K. So σw = ε² on Q_0. (A1) and (A3) hold with c_1 = 2. (A2): ⟨σ⟩_R = X_j depends only on j, and X_j = x_jμ_j with μ_K = 1 and
μ_j = ε(1+ε²/4)+(1−ε)[μ_{j+1}+(1−4^{−n})ε] ∈ [ε+(1−ε)μ_{j+1}, 3ε+(1−ε)μ_{j+1}], so 1 ≤ μ_j ≤ 3. So the pair is admissible with c_1 = 3.

### 4.3 Lower bounds for the sparse operator

**Lemma 4.2.** Let 𝒮 = 𝒮^{(N)}, H = ∪_{j≤K}F_j, 1 < p < ∞. (a) ∫(𝒜_𝒮σ_0)^p w_p ≥ (1−1/e)(N+1)^p, while ‖1_H‖_{L^p(σ_+)} = ‖1_H‖_{L^p(σ_0)} = 1 and 1_Hσ_+ = σ_0. So ‖𝒜_𝒮‖_{p;σ→w_p} ≥ N/2 for σ = σ_0 and σ = σ_+.
(b) For p = 2, w = w_2 and σ = σ_0 or σ_+ the norm of g ↦ 𝒜_𝒮(gw) from L²(w) to L^{2,∞}(σ) is at least N/5.
*Proof.* On F(R), R ∈ ℛ_j, j < K, we have 𝒜_𝒮σ_0 ≥ Σ_{i=0}^N⟨σ_0⟩_{R_i} = (N+1)x_j by (4.3). (a): ∫(𝒜_𝒮σ_0)^pw_p ≥ Σ_{j<K}(N+1)^px_j^p·x_j^{1−p}|F_j| = (N+1)^pΣ_{j<K}σ_0(F_j); use (4.4). (b): let g = Σ_{j<K}x_j1_{F_j}. Then ‖g‖²_{L²(w)} = Σ_{j<K}x_j|F_j| ≤ 1 and gw = 1 on ∪_{j<K}F_j. As 𝒜_𝒮 is symmetric, ∫𝒜_𝒮(gw)σ_0 = ∫gw𝒜_𝒮σ_0 ≥ Σ_{j<K}(N+1)x_j|F_j| ≥ (1−1/e)(N+1). For every h ≥ 0, ∫_Hhσ ≤ ∫_0^∞min(σ(H),‖h‖²_{L^{2,∞}(σ)}t^{−2})dt = 2σ(H)^{1/2}‖h‖_{L^{2,∞}(σ)}, and σ(H) = 1. So ‖𝒜_𝒮(gw)‖_{L^{2,∞}(σ)} ≥ ½(1−1/e)(N+1) ≥ N/5. ∎

## 5. The upper bound

In this section 2 ≤ p < ∞, (σ,w) is an admissible pair with constants p, c_1, and C depends on n, p, c_1 only (not on N). ⟨f⟩_R = σ(R)^{−1}∫_Rfσ denotes the average with respect to σ. "Operator" means one of the following:
* (CZ) a Calderón–Zygmund operator T with ‖T‖_{CZ} ≤ 1;
* (M) a Haar multiplier T = T_ε ∈ ℳ_𝒟, where 𝒟 is a dyadic lattice that contains the dyadic subcubes of Q_0.
In both cases ‖T‖_{L^p(dx)→L^p(dx)} ≤ C.

**Theorem A.** (a) ‖T(fσ)‖_{L^p(w)} ≤ C(1+‖T1‖_*)‖f‖_{L^p(σ)} in the case (CZ). (b) ‖T(fσ)‖_{L^p(w)} ≤ C‖f‖_{L^p(σ)} in the case (M). (c) ‖T(fσ)‖_{L^p(ℝⁿ∖Q_0)} ≤ C‖f‖_{L^p(σ)} in both cases (without a condition on T1).

Here f ∈ L_0^∞; no condition on T^*1 is needed.

### 5.1 Two lemmas

For j < K, P ∈ 𝒫_j and R′ = R′(P) put X = 4^{−n}X_{j+1} ∈ [x_j,c_1x_j], α_P = X⟨f⟩_{R′}, β_P = X⟨|f|⟩_{R′}. Since σ(R′) = X_{j+1}|R′| = X|P|,
(5.1) α_P|P| = ∫_{R′}fσ, β_P|P| = ∫_{R′}|f|σ, x_j|P| ≤ σ(R′) ≤ c_1x_j|P|, |P|β_P^p ≤ Cx_j^{p−1}σ(R′)⟨|f|⟩_{R′}^p.

**Lemma 5.1 (outside of R).** For R ∈ ℛ_j let 𝓔_R = ∫_{R∩B_j}|f|^pσ+Σ_{P∈𝒫(R)}σ(R′(P))⟨|f|⟩^p_{R′(P)}, without the sum if j = K. Then ‖T(fσ1_R)‖^p_{L^p(ℝⁿ∖R)} ≤ Cx_j^{p−1}𝓔_R, and 𝓔_R ≤ ∫_R|f|^pσ.
*Proof.* fσ1_R = fσ1_{R∩B_j}+Σ_{P∈𝒫(R)}fσ1_{R′(P)}. By (A1), ‖T(fσ1_{R∩B_j})‖_p^p ≤ C∫_{R∩B_j}|f|^pσ^p ≤ Cx_j^{p−1}∫_{R∩B_j}|f|^pσ. Let x ∉ R, y ∈ R′(P), y′ ∈ P. By (4.1) |x−y| ≥ ℓ_P/4, so |x−y′| ≤ |x−y|+ℓ_P ≤ 5|x−y|. With the size estimate of the kernel (for (M): (T7)) we get |T(fσ1_{R′(P)})(x)| ≤ Cβ_P∫_P|x−y′|^{−n}dy′. So |ΣT(fσ1_{R′(P)})(x)| ≤ C∫_R|x−y′|^{−n}(Σβ_P1_P)(y′)dy′, and by (T4) and (5.1) its norm in L^p(ℝⁿ∖R) to the power p is at most CΣ|P|β_P^p ≤ Cx_j^{p−1}Σσ(R′(P))⟨|f|⟩^p_{R′(P)}. The last claim is Hölder's inequality. ∎

Lemma 5.1 for j = 0 is Theorem A(c).

**Lemma 5.2.** Let 𝒯_j = Σ_{R∈ℛ_j}σ(R)⟨|f|⟩_R^p. Then
(a) εΣ_{j=0}^K𝒯_j ≤ C‖f‖^p_{L^p(σ)};
(b) if 𝒜 ⊂ ∪_{j<K}{R′(P) : P ∈ 𝒫_j} contains for every R ∈ ∪_{j<K}ℛ_j at most 3ⁿ cubes R′(P) with P ∈ 𝒫(R), then Σ_{R′∈𝒜}σ(R′)⟨|f|⟩_{R′}^p ≤ C‖f‖^p_{L^p(σ)};
(c) Σ_{j<K}Σ_{R∈ℛ_j}Σ_{P∈𝒫(R)}σ(R′(P))|⟨f⟩_{R′(P)}−⟨f⟩_R|^p ≤ 2^p‖f‖^p_{L^p(σ)}.
*Proof.* (a) By (A2) and (4.2), for R̂ ∈ ℛ_i and j ≥ i, σ(G_j∩R̂) ≤ c_1x_j|G_j∩R̂| = c_1(1−ε)^{j−i}x_i|R̂| ≤ c_1(1−ε)^{j−i}σ(R̂). So Σ_{j≥i}Σ_{R∈ℛ_j,R⊂R̂}εσ(R) ≤ c_1σ(R̂). Now use (T3) for the tree ∪ℛ_j.
(b) For R ∈ ℛ_j, σ(R′(P)) ≤ c_1x_j|P| = c_1εx_j|R| ≤ c_1εσ(R). So Σ_{R′∈𝒜,R′⊂R̂}σ(R′) ≤ σ(R̂)+3ⁿc_1Σ_{R⊂R̂}εσ(R) ≤ Cσ(R̂) for every R̂ ∈ ∪ℛ_j, and (T3) applies.
(c) Let 𝓕_k be the σ-algebra on Q_0 whose atoms are the cubes R ∈ ℛ_k and the sets R∩B_i, R ∈ ℛ_i, i < k, and let D_kf = E_σ[f|𝓕_{k+1}]−E_σ[f|𝓕_k]. On R′(P), P ∈ 𝒫(R), R ∈ ℛ_k, D_kf = ⟨f⟩_{R′(P)}−⟨f⟩_R. So the left side is at most Σ_k‖D_kf‖^p_{L^p(σ)}. The map f ↦ (D_kf)_k has norm ≤ 1 from L²(σ) to L²(σ×counting measure) by orthogonality, and norm ≤ 2 from L^∞ to L^∞. The Riesz–Thorin theorem gives the norm ≤ 2 for 2 ≤ p < ∞. ∎ (Here p ≥ 2 is used.)

### 5.2 Proof of Theorem A in the case (CZ)

We may assume ‖T1‖_* ≤ 1 (otherwise divide T by 1+‖T1‖_*). It suffices to estimate T(fσ) on B_j with weight w and to sum the p-th powers over 0 ≤ j ≤ K. On B_j we write
fσ = Σ_{k≤j}fσ1_{B_k}+U_j, U_j = fσ1_{G_{j+1}} = Σ_{P∈𝒫_j}U_P, U_P = fσ1_{R′(P)} (U_K = 0).

**Step 1 (coarse sources).** w ≤ c_1x_j^{1−p} on B_j, and σ ≤ c_1x_k on B_k. So ‖T(fσ1_{B_k})‖_{L^p(w1_{B_j})} ≤ Cx_j^{−1/p′}‖fσ1_{B_k}‖_p ≤ C(x_k/x_j)^{1/p′}‖f1_{B_k}‖_{L^p(σ)} ≤ C2^{−n(j−k)}‖f1_{B_k}‖_{L^p(σ)} for k ≤ j. By Young's inequality in ℓ^p, Σ_j‖Σ_{k≤j}T(fσ1_{B_k})‖^p_{L^p(w1_{B_j})} ≤ CΣ_k‖f1_{B_k}‖^p_{L^p(σ)} = C‖f‖^p_{L^p(σ)}.

**Step 2 (fine sources: comparison with averages).** Let j < K, λ = λ_j, f̃ = Σ_{P∈𝒫_j}α_P1_P, g = Σ_{P∈𝒫_j}β_P1_P. Then ∫(U_P−α_P1_P) = 0. Let 2P = {|x−c_P| < λ}. If x ∉ 2P and y ∈ P, then |y−c_P| ≤ λ/2 ≤ ½|x−c_P|, so the smoothness of the kernel in y gives
|T(U_P−α_P1_P)(x)| ≤ 2β_P|P|·ω(λ/(2|x−c_P|))|x−c_P|^{−n}.
For y ∈ P, x ∉ 2P we have ½|x−c_P| ≤ |x−y| ≤ (3/2)|x−c_P|. So with θ(u) = ω(min(½,3λ/(4|u|)))|u|^{−n}1_{|u|≥λ/2},
(5.2) |TU_j| ≤ |Tf̃|+Cθ∗g+Σ_{P∈𝒫_j: x∈2P}(|TU_P|+|T(α_P1_P)|) on B_j,
and ‖θ‖_1 ≤ C_n∫_0^1ω(t)dt/t ≤ C_n. For every x at most 2ⁿ cubes P ∈ 𝒫_j satisfy x ∈ 2P.

**Step 3 (on E_j).** There w ≤ Cεx_j^{1−p}. If x ∈ E_j, then x ∉ R′(P) for all P. By (5.2), the boundedness of T on L^p(dx), Lemma 5.1 for the cubes R′(P) ∈ ℛ_{j+1} and (5.1),
∫_{E_j}|TU_j|^pw ≤ Cεx_j^{1−p}[Σ_{P∈𝒫_j}|P|β_P^p+x_{j+1}^{p−1}Σ_{R′∈ℛ_{j+1}}𝓔_{R′}] ≤ Cε[𝒯_{j+1}+𝒯_{j+2}+∫_{B_{j+1}}|f|^pσ] (𝒯_{K+1} = 0).
By Lemma 5.2(a) the sum over j < K is at most C‖f‖^p_{L^p(σ)}.

**Step 4 (on F_j).** There w ≤ c_1x_j^{1−p}. Let x ∈ F(R), R ∈ ℛ_j, and let r = r_j.

*(4a) The near cubes.* If x ∈ 2P, then P touches F(R); since |x−q_R| ≤ r/8 on F(R) and λ ≤ r/8, P ∈ 𝒫(R). By (4.1) |TU_P(x)| ≤ Cλ^{−n}∫_{R′(P)}|f|σ = Cβ_P. As |F(R)| = |P|, both ∫_{F(R)}|TU_P|^p and ∫|T(α_P1_P)|^p are at most C|P|β_P^p. So the near cubes contribute at most CΣ_Pσ(R′(P))⟨|f|⟩^p_{R′(P)}, where the sum is over the at most 3ⁿ cubes P ∈ 𝒫(R) that touch F(R), over R ∈ ℛ_j and j < K. By Lemma 5.2(b) this is at most C‖f‖^p.

*(4b) Decomposition of the averages.* Let h = XΣ_{R∈ℛ_j}⟨f⟩_R1_R, X = 4^{−n}X_{j+1}, and d = f̃−h. On P ∈ 𝒫(R) d = X(⟨f⟩_{R′(P)}−⟨f⟩_R), and d = −X⟨f⟩_R on F(R). By (5.1) and |F(R)| = ε|R|,
x_j^{1−p}‖d‖_p^p ≤ C[Σ_{R∈ℛ_j}Σ_{P∈𝒫(R)}σ(R′(P))|⟨f⟩_{R′(P)}−⟨f⟩_R|^p+ε𝒯_j], and x_j^{1−p}‖h‖_p^p ≤ C𝒯_j.
T and the convolution with θ are bounded on L^p(dx). So ∫_{F_j}(|Td|^p+(θ∗|d|)^p)w ≤ Cx_j^{1−p}‖d‖_p^p, and the sum over j is at most C‖f‖^p by Lemma 5.2(a),(c). The same holds for the function d′ that belongs to |f|; note g = h′+d′, h′ = XΣ⟨|f|⟩_R1_R.

*(4c) The function h.* We show
(5.3) ∫_{F_j}(|Th|^p+(θ∗h′)^p)w ≤ Cε𝒯_j.
Let R ∈ ℛ_j and write h = X⟨f⟩_R1_R+h1_{ℝⁿ∖R}. By (T6), |X⟨f⟩_RT1_R| ≤ Cx_j|⟨f⟩_R| on F(R) ⊂ ½R; this contributes at most Cx_j^p|⟨f⟩_R|^p·ε|R|x_j^{1−p} ≤ Cεσ(R)|⟨f⟩_R|^p. (**This is the only place where T1 ∈ L^∞ is used.**) Let u = T(h1_{ℝⁿ∖R}). For x ∈ ½R and y ∉ R, |x−q_R| ≤ r/4 ≤ ½|y−q_R|, so
|u(x)−u(q_R)| ≤ ∫_{|y−q_R|≥r/2}ω(r/(4|y−q_R|))|y−q_R|^{−n}|h(y)|dy ≤ C(θ′∗|h|)(x′) for all x,x′ ∈ ½R,
where θ′(v) = ω(min(½,3r/(8|v|)))|v|^{−n}1_{|v|≥r/4}, ‖θ′‖_1 ≤ C_n (because ½|y−q_R| ≤ |x′−y| ≤ (3/2)|y−q_R|). So on F(R) ⊂ ½R
|u|^p ≤ C⟨|u|^p⟩_{½R}+C⟨(θ′∗|h|)^p⟩_{½R}, averages with respect to dx.
Moreover ∫_{½R}|u|^p ≤ C∫_{½R}|Th|^p+C‖X⟨f⟩_RT1_R‖_p^p ≤ C∫_R|Th|^p+C∫_R|h|^p. Since |F(R)| = ε|R|, the sum over R ∈ ℛ_j gives ∫_{F_j}|u|^p ≤ Cε(‖Th‖_p^p+‖h‖_p^p+‖θ′∗|h|‖_p^p) ≤ Cε‖h‖_p^p. With x_j^{1−p}‖h‖_p^p ≤ C𝒯_j we get (5.3) for Th.
For θ∗h′: θ∗(X⟨|f|⟩_R1_R) ≤ C_nX⟨|f|⟩_R, which contributes at most Cεσ(R)⟨|f|⟩_R^p. If x ∈ F(R), x′ ∈ ½R, y ∉ R, then |x−y| ≥ 3r/8 ≥ |x−x′|, so |x′−y| ≤ 2|x−y| and θ(x−y) ≤ 2ⁿω(min(½,3λ/(2|x′−y|)))|x′−y|^{−n} =: θ″(x′−y), where |x′−y| ≥ r/4 ≥ λ; the function θ″1_{|v|≥λ} has L¹ norm ≤ C_n. So θ∗(h′1_{ℝⁿ∖R}) ≤ C⟨θ″1_{|v|≥λ}∗h′⟩_{½R} on F(R), and as before the contribution is at most Cεx_j^{1−p}‖h′‖_p^p ≤ Cε𝒯_j.

By (5.2), (4a), (4b), (4c) and Lemma 5.2(a), Σ_{j<K}∫_{F_j}|TU_j|^pw ≤ C‖f‖^p. Together with Steps 1 and 3 this proves Theorem A(a). ∎

### 5.3 Proof of Theorem A in the case (M)

Step 1 is the same. Let j < K, x ∈ B_j, P ∈ 𝒫_j.
*If x ∉ P:* only cubes I ∋ x that meet P contribute to TU_P(x). They strictly contain P, so h_I^e is constant on P and (U_P,h_I^e) = (α_P1_P,h_I^e) by (5.1). So TU_P(x) = T(α_P1_P)(x).
*If x ∈ P∖R′(P):* the cubes I ⊋ P give the same contribution to TU_P(x) and to T(α_P1_P)(x). (α_P1_P,h_I^e) = 0 for I ⊂ P. For U_P two more cubes can contribute, I = P and the child of P that contains R′(P); their contribution is at most Σ2ⁿ|I|^{−1}∫|U_P| ≤ 2^{2n+1}β_P.
So |TU_j| ≤ |Tf̃|+Cg on E_j and TU_j = Tf̃ on F_j.
*On E_j:* ∫_{E_j}|TU_j|^pw ≤ Cεx_j^{1−p}Σ_P|P|β_P^p ≤ Cε𝒯_{j+1}.
*On F_j:* f̃ = h+d as in (4b); ∫_{F_j}|Td|^pw is estimated as there. h is constant on every R ∈ ℛ_j. So (h,h_I^e) = 0 for I ⊂ R, and Th is constant on R. Hence ∫_{F(R)}|Th|^p = ε∫_R|Th|^p, and ∫_{F_j}|Th|^pw ≤ Cεx_j^{1−p}‖Th‖_p^p ≤ Cεx_j^{1−p}‖h‖_p^p ≤ Cε𝒯_j.
Sum over j with Lemma 5.2(a),(c). ∎

**Remark.** The proof does not use K = 1/ε. K matters only for the lower bound (4.4).

## 6. Theorem 3 and Theorem 2

### 6.1 Gluing

For N ≥ 3 let z_N = (4^N,0,…,0), Q^{(N)} = z_N+[0,1)ⁿ, V = ℝⁿ∖∪_{N≥3}Q^{(N)}, and 𝒮 = ∪_{N≥3}𝒮^{(N)}, where 𝒮^{(N)} is the family of Section 4 for Q_0 = Q^{(N)} and the parameter N. By Lemma 4.1 𝒮 ⊂ 𝒟_0 is 3/8-sparse. It does not depend on p.

**Lemma 6.1.** Let p ≥ 2, I ⊂ {3,4,…}. Let σ = w = 1 on V; for N ∈ I let (σ,w) on Q^{(N)} be admissible (Section 4.2, parameter N) with constants p, c_1; and σ = w = 0 on Q^{(N)}, N ∉ I. Then ‖T‖_{p;σ→w} ≤ C(n,p,c_1)(‖T‖_{CZ}+‖T1‖_*) for every Calderón–Zygmund operator T, and ‖T‖_{p;σ→w} ≤ C(n,p,c_1) for T ∈ ℳ_{𝒟_0}.
*Proof.* Let ‖T‖_{CZ}+‖T1‖_* ≤ 1 or T ∈ ℳ_{𝒟_0}. Since x_j ≥ 1, w ≤ C on ℝⁿ. Let f_N = f1_{Q^{(N)}}.
1. ‖T(f1_V)‖_{L^p(w)} ≤ C‖T(f1_V)‖_{L^p(dx)} ≤ C‖f1_V‖_{L^p(dx)} = C‖f1_V‖_{L^p(σ)}.
2. On Q^{(N)}: ‖T(f_Nσ)‖_{L^p(w1_{Q^{(N)}})} ≤ C‖f_N‖_{L^p(σ)} by Theorem A(a),(b).
3. Let W_N = {x ∉ Q^{(N)} : |x−z_N| < ½4^N}. The sets W_N are pairwise disjoint and contained in V: on W_N ½4^N < |x| < (3/2)4^N, and |z_M−z_N| ≥ ¾4^{max(M,N)} for M ≠ N. So w = 1 on W_N and ‖T(f_Nσ)‖_{L^p(W_N)} ≤ C‖f_N‖_{L^p(σ)} by Theorem A(c).
4. If |x−z_N| ≥ ½4^N, then |T(f_Nσ)(x)| ≤ C|x−z_N|^{−n}∫|f_N|σ ≤ C|x−z_N|^{−n}‖f_N‖_{L^p(σ)}σ(Q^{(N)})^{1/p′}, and σ(Q^{(N)}) ≤ c_1 by (A2) for j = 0. (For T ∈ ℳ_{𝒟_0} use (T7).) So the norm of T(f_Nσ) in L^p(w) over this set is at most C4^{−nN/p′}‖f_N‖_{L^p(σ)}.
In 2 and 3 the sets are disjoint for different N, so the p-th powers can be added; in 4 the norms are summable. ∎

### 6.2 Proof of Theorem 3

**(a), (b).** Let p = 2, σ = w = 1 on V, and (σ,w) = (σ_+,w_2) of Example 1 on every Q^{(N)}. The weights are strictly positive and locally bounded (only finitely many cubes Q^{(N)} meet a bounded set). (a) is Lemma 6.1.
(b): let H^{(N)} be the set H of Lemma 4.2 in Q^{(N)} and f = Σ_NN^{−1}1_{H^{(N)}}. Then ‖f‖²_{L²(σ)} = ΣN^{−2} < ∞, and by Lemma 4.2(a) ∫_{Q^{(N)}}𝒜_𝒮(fσ)²w ≥ N^{−2}(1−1/e)(N+1)² ≥ 1−1/e for every N. So 𝒜_𝒮(fσ) ∉ L²(w).

**(c).** Let ψ = χ_1−cχ_2 with smooth χ_i ≥ 0, χ_1 = 1 on [−1,1]ⁿ, supp χ_1 ⊂ (−3/2,3/2)ⁿ, supp χ_2 ⊂ (−3,3)ⁿ∖[−3/2,3/2]ⁿ, and c such that ∫ψ = 0. Let φ be smooth, 0 ≤ φ ≤ 1, φ = 1 on [−1,0]ⁿ, supp φ ⊂ (−3/2,3/2)ⁿ. Fix an integer m = m(n) ≥ 1. For R ∈ ℛ_j^{(N)} and 1 ≤ i ≤ N let ℓ_i = 2^{−i}ℓ_R, so R_i = q_R+ℓ_i[−1,0)ⁿ, and
T^{(N)}h(x) = Σ_{0≤j<K, m|j}Σ_{R∈ℛ_j}Σ_{i=1}^N ψ((x−q_R)/ℓ_i)·ℓ_i^{−n}∫h(y)φ((y−q_R)/ℓ_i)dy, T = Σ_{N≥3}T^{(N)}.
The supports are contained in q_R+ℓ_i(−3,3)ⁿ ⊂ 7R_i; the sum is locally finite. (T5) holds with 7Q in place of 3Q (only the constants C_n change), so ‖T‖_{CZ} ≤ C_n. T^*1 = 0, because ∫ψ = 0.
We estimate T^{(N)}σ_0 on F(R), R ∈ ℛ_j, m | j, j < K. If R ∈ ℛ_j lies in P̂ ∈ 𝒫_{j−1}, then P̂ = q_R+ℓ_R[−3/2,5/2)ⁿ. So all functions that belong to a cube R̃ ∈ ℛ_{j̃}, j̃ ≥ 1, have supports in the cube P̂ ∈ 𝒫_{j̃−1} that contains R̃. *Terms of R itself:* ψ((x−q_R)/ℓ_i) = 1 on F(R), and ℓ_i^{−n}∫σ_0φ(…) ≥ ⟨σ_0⟩_{R_i} = x_j, together at least Nx_j. *Terms of other cubes of generation ≥ j:* they vanish on F(R), since F(R) does not meet the other cubes of 𝒫_{j−1} and does not meet cubes of 𝒫_{j′}, j′ ≥ j. *Terms of R̃ ∈ ℛ_{j̃}, j̃ < j:* for each j̃ at most one cube R̃ contributes. Here σ_0 = 0 on P̂∖R̃ (or outside Q^{(N)} if j̃ = 0), and σ_0(R̃∩(q_{R̃}+ℓ_i(−3/2,3/2)ⁿ)) ≤ C_nx_{j̃}ℓ_iⁿ by (4.3), as ℓ_i is at least the side of the cubes P ∈ 𝒫(R̃). So these terms are at most C_nNx_{j̃} in modulus. Hence on F(R)
T^{(N)}σ_0 ≥ Nx_j−Σ_{j̃<j, m|j̃}C_nNx_{j̃} ≥ Nx_j(1−2C_n4^{−nm}) ≥ ½Nx_j
if m = m(n) is large. As σ_0(F_j) = ε(1−ε)^j decreases in j, with f = 1_{H^{(N)}} (then fσ = σ_0 on Q^{(N)}, ‖f‖_{L²(σ)} = 1)
‖T(fσ)‖²_{L²(w)} ≥ Σ_{j<K, m|j}¼N²x_j²x_j^{−1}|F_j| = ¼N²Σ_{j<K, m|j}σ_0(F_j) ≥ (N²/(4m))(1−1/e).
N is arbitrary, so ‖T‖_{σ→w} = ∞. By (a), T1 ∈ BMO∖L^∞.

**(d).** On Q^{(N)} let (σ_2,w_2) := (σ_+,w) for odd N and (σ_2,w_2) := (w,σ_+) for even N, where w is the weight w_p with p = 2; σ_2 = w_2 = 1 on V. Let T ∈ 𝒦_0 and let 𝒪, ℰ be the unions of the Q^{(N)} with odd and even N.
* Sources and targets in V∪𝒪: Lemma 6.1 with I = odd numbers.
* Sources and targets in V∪ℰ: ∫T(fσ_2)gw_2 = ∫fσ_2T^*(gw_2). By Lemma 6.1 with I = even numbers for the pair (w_2,σ_2) and for T^* ∈ 𝒦_0 (here T^*1 = 0 is used), this is at most C_n‖f‖_{L²(σ_2)}‖g‖_{L²(w_2)}.
* From Q^{(N)} to Q^{(M)}, N ≠ M: |T(f_Nσ_2)| ≤ C4^{−n·max(M,N)}‖f_N‖_{L²(σ_2)}σ_2(Q^{(N)})^{1/2} on Q^{(M)}, and σ_2(Q^{(N)}), w_2(Q^{(M)}) ≤ 2. So the norm of this block is at most C4^{−n·max(M,N)}, and the sum over M ≠ N is finite.
So ‖T‖_{σ_2→w_2} ≤ C_n, and ‖T‖_{w_2→σ_2} = ‖T^*‖_{σ_2→w_2} ≤ C_n. By Lemma 4.2(b) on Q^{(N)} the norm of f ↦ 𝒜_𝒮(fw_2) from L²(w_2) to L^{2,∞}(σ_2) is at least N/5 for every odd N, and the norm of f ↦ 𝒜_𝒮(fσ_2) from L²(σ_2) to L^{2,∞}(w_2) is at least N/5 for every even N.

**(e).** Let p ≥ 2; let σ = w = 1 on V, (σ,w) = (σ_+,w_p) on every Q^{(N)}. The first claim is Lemma 6.1, the second one Lemma 4.2(a). For 1 < p < 2 let (σ^{(p′)},w^{(p′)}) be the pair for p′ > 2 and put σ := w^{(p′)}, w := σ^{(p′)}. By duality ‖T‖_{p;σ→w} = ‖T^*‖_{p′;w→σ} = ‖T^*‖_{p′;σ^{(p′)}→w^{(p′)}}, which is bounded on 𝒦_0 = 𝒦_0^*, and in the same way ‖𝒜_𝒮‖_{p;σ→w} = ‖𝒜_𝒮‖_{p′;σ^{(p′)}→w^{(p′)}} = ∞. The family 𝒮 is the same for all p. ∎

### 6.3 Proof of Theorem 2

Lemma 6.1 contains ℳ_{𝒟_0}. This gives (a) with ‖T‖_{σ→w} ≤ C_n. (b) does not contain T. In (d) and (e) we used only Lemma 6.1, the size estimate of the kernel (for ℳ_{𝒟_0}: (T7)) and the invariance of the class under T ↦ T^*; ℳ_{𝒟_0} has this property. ∎

## 7. Proposition 4 and Theorem 4

### 7.1 Proposition 4

Let σ = σ_0, w = w_2 on one unit cube Q_0 ⊂ ℝⁿ (zero outside), N ≥ 3. They are bounded with bounded support, and ‖T‖_{σ→w} ≤ C_n for T ∈ 𝒦_0 by Theorem A. Let 𝒮′ = {R_i : R ∈ ℛ_j, j < K, 0 ≤ i < N} ⊂ 𝒮^{(N)}, f = 1_{Q_0} and g = AΣ_{j<K}x_j1_{F_j}, where A ≥ 1 is such that ‖g‖_{L²(w)} = 1 (recall that the norm of the sum is at most 1). ‖f‖_{L²(σ)} = 1. On the part R_i∩E_j of R_i, which has measure ≥ (3/8)|R_i|, both fσ and gw vanish. So Ω(u;R_i) ≥ (3/8)⟨u⟩_{R_i} for u = fσ and u = gw. Now ⟨fσ⟩_{R_i} = x_j, and ⟨gw⟩_{R_i} ≥ |F(R)|/|R_i|, because gw = A ≥ 1 on F(R). So
Σ_{Q∈𝒮′}|Q|Ω(fσ;Q)Ω(gw;Q) ≥ (9/64)Σ_{j<K}Σ_{R∈ℛ_j}Σ_{i<N}x_j|F(R)| = (9/64)NΣ_{j<K}σ_0(F_j) ≥ (9/64)(1−1/e)N. ∎

### 7.2 Theorem 4: the upper bound

**Finite families.** Let 𝒮 be finite, Λ-Carleson, with (i) or (ii). Let m = max(1,⌈8(Λ−1)⌉). By (T1) 𝒮 is a union of the classes 𝒮_a = {Q ∈ 𝒮 : d(Q) ≡ a mod m}, 0 ≤ a < m, and for Q ∈ 𝒮_a the cubes of 𝒮_a strictly inside Q have total measure ≤ |Q|/8. Let ch_a(Q) be the maximal ones. They are m generations of 𝒮 below Q. So in the case (i) ℓ_{Q′} ≥ 2^{−rm}ℓ_Q for Q′ ∈ ch_a(Q), and in the case (ii) ch_a(Q) has at most 2^{rm} elements.

*Free subcubes.* Let s = rm+3 and let 𝒥(Q) be the set of the dyadic subcubes J of Q with side 2^{−s}ℓ_Q that do not meet ∪ch_a(Q). Then Σ_{J∈𝒥(Q)}|J| ≥ ¾|Q|. In the case (i) every cube of this side is contained in a child or disjoint from all children; so the sum is ≥ (7/8)|Q|. In the case (ii) the remaining cubes J are contained in a child or contain a child; there are at most 2^{rm} cubes of the second kind, and their total measure is at most 2^{rm}2^{−ns}|Q| ≤ |Q|/8.

*Three disjoint sets.* Every J has 4ⁿ ≥ 4 dyadic grandchildren; let J^{(1)},J^{(2)},J^{(3)} be three different ones. Put H_{a,b} = ∪_{Q∈𝒮_a}∪_{J∈𝒥(Q)}J^{(b)}, b = 1,2,3. The sets Q∖∪ch_a(Q), Q ∈ 𝒮_a, are pairwise disjoint; so H_{a,1}, H_{a,2}, H_{a,3} are pairwise disjoint. Let E_{a,b} = ℝⁿ∖H_{a,b}. Every point x lies in at most one of the three sets H_{a,b}. So for any two points x,y there is b with x,y ∈ E_{a,b}:
(7.1) Σ_{b=1}^3 1_{E_{a,b}}(x)1_{E_{a,b}}(y) ≥ 1.

*The operators.* Let φ_Q be smooth, 1_Q ≤ φ_Q ≤ 1_{3Q}, |∇φ_Q| ≤ C_n/ℓ_Q. Let χ_J ≥ 0 be a smooth bump with support in J, χ_J ≤ 1, |∇χ_J| ≤ C_n/ℓ_J, ∫χ_J ≥ c_n|J|, and
b_{Q} = φ_Q−κ_QΣ_{J∈𝒥(Q)}χ_{J^{(b)}}, κ_Q = ∫φ_Q/Σ_J∫χ_{J^{(b)}} ≤ C_n, T_{a,b}h = Σ_{Q∈𝒮_a}|Q|^{−1}(∫hb_Q)b_Q.
Then ∫b_Q = 0, so T_{a,b}1 = T_{a,b}^*1 = 0; |b_Q| ≤ C_n, supp b_Q ⊂ 3Q, |∇b_Q| ≤ C_n2^s/ℓ_Q. 𝒮_a is 7/8-sparse. By (T5) with L = 2^s, ‖T_{a,b}‖_{CZ} ≤ C_n(1+s) ≤ C(n,Λ)(1+r).

*Domination.* Let 0 ≤ h ∈ L¹_loc and x ∈ E_{a,b}. On E_{a,b} we have b_Q = φ_Q for all Q ∈ 𝒮_a. So
1_{E_{a,b}}T_{a,b}(1_{E_{a,b}}h)(x) = 1_{E_{a,b}}(x)Σ_{Q∈𝒮_a}|Q|^{−1}φ_Q(x)∫_{E_{a,b}}hφ_Q ≥ Σ_{Q∈𝒮_a}|Q|^{−1}1_Q(x)∫_Qh(y)1_{E_{a,b}}(x)1_{E_{a,b}}(y)dy.
Sum over b and use (7.1), then sum over a: 𝒜_𝒮h ≤ Σ_{a,b}1_{E_{a,b}}T_{a,b}(1_{E_{a,b}}h) everywhere. The number of operators is M = 3m = M(Λ).

*Norms.* For f ∈ L_0^∞ apply this to h = |f|σ. As |1_{E}f| ≤ |f|, ‖𝒜_𝒮(fσ)‖_{L²(w)} ≤ Σ_{a,b}‖T_{a,b}‖_{σ→w}‖f‖_{L²(σ)} ≤ M C(n,Λ)(1+r)sup_{T∈𝒦_0}‖T‖_{σ→w}‖f‖_{L²(σ)}.

**Infinite families.** Let P ∈ 𝒟, k ≥ 1 and 𝒮_{P,k} = {Q ∈ 𝒮 : Q ⊂ P, ℓ_Q ≥ 2^{−k}ℓ_P}. This finite family is Λ-Carleson. If Q ∈ 𝒮_{P,k} is not maximal in it, then its parent Q̂ in 𝒮 belongs to 𝒮_{P,k}; and the children of Q in 𝒮_{P,k} are children of Q in 𝒮. So (i) or (ii) is inherited. Take an increasing sequence of cubes P that exhausts 𝒟, k → ∞, and use monotone convergence. ∎

### 7.3 Theorem 4: sharpness

Take 𝒮^{(N)}, σ_0, w_2 on one cube Q_0. By Lemma 4.1 𝒮^{(N)} is 3/8-sparse with (i) for r = N+2 and (ii) for r = nN. By Theorem A ‖T‖_{σ_0→w_2} ≤ C_n on 𝒦_0, and by Lemma 4.2 ‖𝒜_{𝒮^{(N)}}‖_{σ_0→w_2} ≥ N/2. ∎

## 8. Theorem 5

### 8.1 Part (b)

Let (σ,w) be the pair of Example 2 (Section 4.2) on Q_0 = [0,1)ⁿ, and σ = w = ε on ℝⁿ∖Q_0. Then σw = ε² on ℝⁿ. Put W = w/ε; so W^{−1} = σ/ε. W is bounded and bounded away from 0 (it takes finitely many positive values). This W is the weight called w in the statement.

**Passage to two weights.** For h = fW^{−1} we have ‖h‖_{L²(W)} = ‖f‖_{L²(W^{−1})}; so ‖T‖_{L²(W)} = ‖T‖_{W^{−1}→W} = ε^{−1}‖T‖_{σ→w} for every linear T, also for 𝒜_𝒮.

**Upper bound.** We show ‖T‖_{σ→w} ≤ C_n if ‖T‖_{CZ}+‖T1‖_* ≤ 1 or T ∈ ℳ_{𝒟_0}. For f with support in ℝⁿ∖Q_0: w ≤ 2, so ‖T(fσ)‖_{L²(w)} ≤ C‖εf‖_{L²(dx)} = Cε^{1/2}‖f‖_{L²(σ)}. For f with support in Q_0: on Q_0 use Theorem A(a),(b), on ℝⁿ∖Q_0 use w = ε ≤ 1 and Theorem A(c). So ‖T‖_{L²(W)} ≤ C_n2^{nN}(‖T‖_{CZ}+‖T1‖_*), and ‖T‖_{L²(W)} ≤ C_n2^{nN} on ℳ_{𝒟_0}.

**Lower bound.** Let 𝒮 = 𝒮^{(N)}, R ∈ ℛ_j, j < K. ⟨σ⟩_{F(R)} ≥ x_j and ⟨σ⟩_P ≥ 4^{−n}X_{j+1} ≥ x_j for P ∈ 𝒫(R). So ⟨σ⟩_{R_i} ≥ x_j for 0 ≤ i ≤ N and 𝒜_𝒮(σ1_{Q_0}) ≥ (N+1)x_j on F(R). Since ∫_{F(R)}w ≥ x_j^{−1}|F(R)|,
∫𝒜_𝒮(σ1_{Q_0})²w ≥ (N+1)²Σ_{j<K}x_j|F_j| ≥ (1−1/e)(N+1)², while ‖1_{Q_0}‖²_{L²(σ)} = σ(Q_0) = X_0 ≤ 3.
So ‖𝒜_𝒮‖_{L²(W)} = 2^{nN}‖𝒜_𝒮‖_{σ→w} ≥ 0.4·N2^{nN}.

**The A_2 constant.** [W]_{A_2} = ε^{−2}sup_Q⟨σ⟩_Q⟨w⟩_Q = 4^{nN}sup_Q⟨σ⟩_Q⟨w⟩_Q over all cubes. For Q = F(R) the product is ≥ 1. We show ⟨σ⟩_Q⟨w⟩_Q ≤ C_n for every cube Q ⊂ ℝⁿ; let ℓ be its side.
* If Q∩Q_0 = ∅, the product is ε². If ℓ > 1, then ⟨σ⟩_Q ≤ ε+σ(Q_0) ≤ 4 and w ≤ 2.
* Let ℓ ≤ 1 and Q∩Q_0 ≠ ∅. Let j ≤ K be the largest index such that ℓ ≤ r_j and Q meets G_j. If Q meets R ∈ ℛ_j, j ≥ 1, then Q lies in the cube P̂ = q_R+r_j[−3/2,5/2)ⁿ ∈ 𝒫_{j−1} that contains R (up to a set of measure 0), because ℓ ≤ r_j. So Q ⊂ R∪E_{j−1}, and for j = 0 Q ⊂ Q_0∪(ℝⁿ∖Q_0). By (A1), (A3) and the definition of the weights, σ ≤ 3x_j and w ≤ C_n/x_j on Q∖G_{j+1}: on E_{j−1} we have σ = εx_{j−1}, w = ε/x_{j−1} ≤ 4ⁿ/x_j; outside Q_0 (j = 0) σ = w = ε. Also w ≤ 2/x_{j+1} ≤ 2/x_j on G_{j+1}. So w ≤ C_n/x_j on Q.
 If j = K or Q∩G_{j+1} = ∅, then ⟨σ⟩_Q⟨w⟩_Q ≤ C_n. Otherwise r_{j+1} < ℓ ≤ r_j by the choice of j. The cubes R′ ∈ ℛ_{j+1} that meet Q lie in different cubes P ∈ 𝒫(R) that meet Q. There are at most (ℓ/λ_j+2)ⁿ of them, each has σ(R′) ≤ 3x_{j+1}r_{j+1}ⁿ = 3x_jλ_jⁿ. If ℓ ≥ λ_j, then σ(Q∩G_{j+1}) ≤ 3ⁿ(ℓ/λ_j)ⁿ·3x_jλ_jⁿ = 3^{n+1}x_jℓⁿ. If r_{j+1} < ℓ < λ_j, then σ(Q∩G_{j+1}) ≤ 3ⁿ·3x_{j+1}r_{j+1}ⁿ ≤ 3^{n+1}4ⁿx_jℓⁿ. In both cases ⟨σ⟩_Q ≤ C_nx_j, and the product is at most C_n.
So 4^{nN} ≤ [W]_{A_2} ≤ C_n4^{nN}. ∎

### 8.2 Part (a)

Let 𝒩 = sup{‖T‖_{σ→w} : T ∈ ℳ_𝒟}; we may assume 𝒩 < ∞. ℳ_𝒟 is invariant under T ↦ T^*, so 𝒩 is symmetric in σ and w. By (finite) approximation and monotone convergence we may assume that 𝒮 is finite: the constant a of a subfamily is not smaller. C denotes absolute constants. For a dyadic cube I let x_I = ⟨σ⟩_I, y_I = ⟨w⟩_I, z_I = x_Iy_I.

**Step 0.** z_I ≤ 𝒩² for all I ∈ 𝒟. Test T = (·,h_I)h_I with f = |I|^{1/2}h_I: |(fσ,h_I)|²‖h_I‖²_{L²(w)} = x_I²|I|·y_I ≤ 𝒩²σ(I). So A ≤ 𝒩².

**Step 1 (two facts from random signs).** Let R ∈ 𝒟, σ(R) > 0.
(8.1) Σ_{I⊂R}∫(Δ_Iσ)²w ≤ 𝒩²σ(R), Σ_{I⊂R}‖Δ_Iσ‖²_{L²(dx)}y_I ≤ 𝒩²σ(R).
(8.2) Σ_{I⊂R}x_I|∫Δ_Iσ·Δ_Iw dx| ≤ 5𝒩²σ(R).
*Proof.* Consider finitely many cubes I and then pass to the limit. (8.1): for independent random signs, E‖Σ_Iε_IΔ_I(σ1_R)‖²_{L²(w)} = Σ_I∫(Δ_I(σ1_R))²w and E‖Σ_{I,e}ε_{I,e}(σ1_R,h_I^e)h_I^e‖²_{L²(w)} = Σ_{I,e}|(σ1_R,h_I^e)|²y_I, because |h_I^e|² = 1_I/|I|. Both are ≤ 𝒩²σ(R).
(8.2): Let ℱ be the family of principal cubes: R ∈ ℱ, and the ℱ-children of F ∈ ℱ are the maximal dyadic cubes F′ ⊂ F with x_{F′} > 2x_F. Let π(I) be the smallest cube of ℱ that contains I. Then x_I ≤ 2x_{π(I)}. Let s_I be the sign of ∫Δ_IσΔ_Iw = ∫(Δ_Iσ)w, and T_F = Σ_{π(I)=F}s_IΔ_I, P_F = Σ_{π(I)=F}Δ_I. The left side of (8.2) is at most
2Σ_Fx_F∫_FT_F(σ1_R)w ≤ 2(Σ_Fx_F²w(F))^{1/2}(Σ_F‖T_F(σ1_R)‖²_{L²(w)})^{1/2}.
The last sum equals E‖Σ_Fε_FT_F(σ1_R)‖²_{L²(w)} ≤ 𝒩²σ(R). For the first sum let R = F_0 ⊋ F_1 ⊋ … be the cubes of ℱ that contain a point t. For i ≥ 1, x_{F_i}−x_{F_{i−1}} > ½x_{F_i}, and x_{F_i}−x_{F_{i−1}} = Σ_{F_i⊊I⊂F_{i−1}}Δ_Iσ(t) = P_{F_{i−1}}(σ1_R)(t). So Σ_{F≠R}x_F²1_F ≤ 4Σ_F|P_F(σ1_R)|², and by random signs Σ_{F≠R}x_F²w(F) ≤ 4𝒩²σ(R). For F = R, x_R²w(R) = z_Rσ(R) ≤ 𝒩²σ(R). Together the left side of (8.2) is at most 2√5·𝒩²σ(R) ≤ 5𝒩²σ(R). (If only finitely many I are taken, the chains F_i are cut off; the argument is the same.) ∎

**Step 2 (level sets).** 𝒮 is the union of at most 1+log_2(A/a) families 𝒮_k = {Q ∈ 𝒮 : 2^ka ≤ z_Q < 2^{k+1}a}, k ≥ 0. So (a) follows from

**Proposition 8.1.** Let 𝒮′ be finite and Λ-Carleson, ζ > 0 and ζ ≤ z_Q < 2ζ for Q ∈ 𝒮′. Then ‖𝒜_{𝒮′}‖_{σ→w} ≤ CΛ𝒩.

**Step 3 (main estimate).** For R ∈ 𝒮′
(8.3) ζΣ_{Q∈𝒮′,Q⊂R}σ(Q) ≤ CΛ𝒩²σ(R), and the same with w in place of σ.
*Proof.* By symmetry we consider σ. On R we use the probability measure ℙ = σ/σ(R), with expectation 𝔼. For t ∈ R let R = I_0 ⊋ I_1 ⊋ … be the dyadic cubes that contain t, ℓ_{I_k} = 2^{−k}ℓ_R, and let 𝓕_k be generated by the cubes I_k. Put x_k = x_{I_k} (positive ℙ-a.s.), y_k, z_k. Let L be such that ℓ_Q ≥ 2^{−L}ℓ_R for all Q ∈ 𝒮′ with Q ⊂ R; all times below are ≤ L.

*(i) The drift of z.* Let I = I_k, u = Δ_Iσ, v = Δ_Iw, x = x_I, y = y_I. The child I′ is chosen with probability σ(I′)/σ(I) = 2^{−n}(x+u)/x. So 𝔼[z_{k+1}−z_k|I_k = I] = x^{−1}⟨(x+u)²(y+v)⟩_I−xy = 2⟨uv⟩_I+x^{−1}⟨u²(y+v)⟩_I =: D(I), and
σ(I)|D(I)| ≤ 2x_I|∫_IΔ_IσΔ_Iw|+∫(Δ_Iσ)²w.
By (8.1), (8.2), 𝔼Σ_k|D(I_k)| = σ(R)^{−1}Σ_{I⊂R}σ(I)|D(I)| ≤ 11𝒩².

*(ii) Upcrossings.* Let U be the number of upcrossings of [ζ/4,ζ] by (z_k)_{k≤L}: disjoint time intervals [s,s′] with z_s ≤ ζ/4, z_{s′} ≥ ζ. Let H_k ∈ {0,1} be 1 from the first time when z ≤ ζ/4 until the next time when z ≥ ζ, and so on; H_k is 𝓕_k-measurable. Then Σ_{k<L}H_k(z_{k+1}−z_k) ≥ ¾ζU−ζ/4, since z ≥ 0. So ¾ζ𝔼U ≤ ζ/4+𝔼Σ|D(I_k)| ≤ 12𝒩² (ζ ≤ z_R ≤ 𝒩²).

*(iii) The entropy of x.* 𝔼[log(x_{k+1}/x_k)|I_k = I] = ⟨(1+u/x)log(1+u/x)⟩_I ≤ ⟨(u/x)+(u/x)²⟩_I = ⟨u²⟩_I/x², because s log s ≤ s(s−1).

*(iv) Classes.* Let m = ⌈2^{10}Λ⌉. For Q ∈ 𝒮′ let 𝒮′_i(Q) be the i-th generation of 𝒮′ below Q (𝒮′_0(Q) = {Q}). |∪𝒮′_i(Q)| does not increase with i and Σ_i|∪𝒮′_i(Q)| ≤ Λ|Q|, so |∪𝒮′_m(Q)| ≤ 2^{−10}|Q|. Split {Q ∈ 𝒮′ : Q ⊂ R} into m classes according to the generation below R modulo m. Fix one class 𝒮″. Let τ_1 < τ_2 < … < τ_ν be the times k with I_k ∈ 𝒮″ (ν = ν(t) is finite). Then I_{τ_{i+1}} ∈ 𝒮′_m(I_{τ_i}) and Σ_{Q∈𝒮″}σ(Q) = σ(R)𝔼ν. We claim
(8.4) ζ𝔼ν ≤ C𝒩².
Let i < ν and Q = I_{τ_i}, Q′ = I_{τ_{i+1}}.
*Type 1:* x_{Q′} ≤ 2⁹x_Q. Given 𝓕_{τ_i}, the probability of this event is at most Σσ(Q′)/σ(Q) ≤ 2⁹x_Q·2^{−10}|Q|/σ(Q) = ½.
*Type 2:* x_{Q′} > 2⁹x_Q. Let ν_2 be the number of i of this type. Then 𝔼ν ≤ 1+Σ_i[ℙ(i < ν, type 1)+ℙ(i < ν, type 2)] ≤ 1+½𝔼ν+𝔼ν_2, so 𝔼ν ≤ 2+2𝔼ν_2.
*Type 2A:* type 2 and z_k ≤ ζ/4 for some τ_i < k < τ_{i+1}. As z ≥ ζ at the times τ_i and τ_{i+1}, there is an upcrossing of [ζ/4,ζ] in [τ_i,τ_{i+1}]. So the number of these i is at most U.
*Type 2B:* type 2 and z_k > ζ/4 for τ_i ≤ k ≤ τ_{i+1}. For i ≤ ν let ρ_i be the smallest k ≥ τ_i such that z_k ≤ ζ/4, or x_k > 2⁹x_{τ_i}, or k = τ_{i+1}, or k = L. This is a stopping time, and in the case 2B x_{ρ_i} > 2⁹x_{τ_i}. Let Q = I_{τ_i} and s = x_{ρ_i}/x_{τ_i}. With respect to the normalized Lebesgue measure on Q the function s has mean 1 (the averages of σ are a martingale for dx), and 𝔼[G(s)|I_{τ_i} = Q] = ⟨sG(s)⟩_Q. So by s log s−s+1 ≥ 0 and log 2⁹−1 > 5
𝔼[log s|I_{τ_i} = Q] = ⟨s log s−s+1⟩_Q ≥ ⟨s(log s−1)1_{s>2⁹}⟩_Q ≥ 5ℙ(s > 2⁹|I_{τ_i} = Q).
By (iii) and z_k > ζ/4 for τ_i ≤ k < ρ_i, the left side is at most 𝔼[Σ_{τ_i≤k<ρ_i}⟨u²⟩_{I_k}/x_k²|I_{τ_i} = Q] ≤ (4/ζ)𝔼[Σ_{τ_i≤k<ρ_i}⟨u²⟩_{I_k}y_k/x_k|I_{τ_i} = Q]. The intervals [τ_i,ρ_i) are disjoint. So the expected number of the i of type 2B is at most (4/(5ζ))𝔼Σ_k⟨(Δ_{I_k}σ)²⟩_{I_k}y_k/x_k = (4/(5ζ))σ(R)^{−1}Σ_{I⊂R}‖Δ_Iσ‖²_2y_I ≤ (4/(5ζ))𝒩² by (8.1).
Together ζ𝔼ν ≤ 2ζ+2ζ𝔼U+(8/5)𝒩² ≤ C𝒩². This is (8.4); summing over the m ≤ CΛ classes we get (8.3). ∎

**Step 4 (testing).** For R ∈ 𝒮′ let u_R = Σ_{Q∈𝒮′,Q⊂R}x_Q1_Q. Then ∫u_R²w ≤ 2Σ_{Q⊂R}x_QΣ_{Q′⊂Q}x_{Q′}w(Q′) = 2Σ_{Q⊂R}x_QΣ_{Q′⊂Q}z_{Q′}|Q′| ≤ 4ζΛΣ_{Q⊂R}σ(Q) ≤ CΛ²𝒩²σ(R), all sums over cubes of 𝒮′, by the Carleson condition and (8.3). So 𝔗 := sup_Rσ(R)^{−1/2}‖u_R‖_{L²(w)} ≤ CΛ𝒩, and in the same way 𝔗^* ≤ CΛ𝒩 with σ and w exchanged. It is well known that ‖𝒜_{𝒮′}‖_{σ→w} ≤ C(𝔗+𝔗^*); for completeness: let f,g ≥ 0, and let ℱ and 𝒢 be the principal cubes in 𝒮′ for the averages ⟨f⟩_Q^σ and ⟨g⟩_Q^w (stop when the average more than doubles), F = π_ℱ(Q), G = π_𝒢(Q). F and G are nested. The cubes Q with G ⊂ F contribute to ∫𝒜_{𝒮′}(fσ)gw = Σ_Q⟨f⟩_Q^σx_Q⟨g⟩_Q^ww(Q) at most
4Σ_F⟨f⟩_F^σΣ_{G:π_ℱ(G)=F}⟨g⟩_G^wΣ_{Q:π(Q)=(F,G)}x_Qw(Q) ≤ 4Σ_F⟨f⟩_F^σ∫u_Fg_Fw, g_F = max_{G:π_ℱ(G)=F}⟨g⟩_G^w1_G,
and this is at most 4𝔗Σ_F⟨f⟩_F^σσ(F)^{1/2}‖g_F‖_{L²(w)} ≤ 4𝔗(Σ_F(⟨f⟩_F^σ)²σ(F))^{1/2}(Σ_G(⟨g⟩_G^w)²w(G))^{1/2} ≤ C𝔗‖f‖_{L²(σ)}‖g‖_{L²(w)}; the last step holds because the averages at least double along ℱ and 𝒢, so Σ_F(⟨f⟩_F^σ)²1_F ≤ (4/3)(M_σ^𝒟f)². The cubes with F ⊂ G are treated in the same way with 𝔗^*. This proves Proposition 8.1 and the first inequality of Theorem 5(a).

**One weight.** For w ∈ A_2^𝒟 let σ = w^{−1}. Then a ≥ 1 by the Cauchy–Schwarz inequality, A = [w]_{A_2^𝒟}, and ‖T‖_{L²(w)} = ‖T‖_{σ→w}. ∎

## 9. Special cases, sharpness of the hypotheses, remarks on the statements

1. **No trivial reason for the examples.** ⟨σ⟩_Q⟨w⟩_Q ≤ C is necessary for ℳ_𝒟 (Step 0 of 8.2). If σ is constant on a cube Q_0, then ⟨w⟩_I ≤ 𝒩²/σ for all I ⊂ Q_0, so w ≤ 𝒩²/σ there, and every sparse operator with cubes in Q_0 has norm ≤ 4Λ𝒩. So both weights have to vary, and by Theorem 5(a) the product ⟨σ⟩_Q⟨w⟩_Q must take values of very different size on the sparse family. In the example it runs through ≈ 2^{−n(N−i)}, 0 ≤ i ≤ N, along each chain R_0 ⊃ … ⊃ R_N.
2. **An independent check of Theorem 2(a), p = 2, on one cube Q_0.** Let w′ = 1/x_j on F_j (j < K), w′ = y_{j+1} on E_j, w′ = y_K on F_K, with y_K = ε/x_K, y_j = ε/x_j+(1−ε)y_{j+1}; so ε/x_j ≤ y_j ≤ (4/3)ε/x_j and ⟨w′⟩_R = y_j for R ∈ ℛ_j. Then for every dyadic I ⊂ Q_0 at most one of the functions Δ_Iσ_0, Δ_Iw′ is not 0: inside R, down to the side λ_j, the averages of σ_0 are constant, and all averages of w′ over P ∈ 𝒫(R), over the children of P and over R′(P) are equal to y_{j+1}. For such a pair ⟨σ_0⟩_J⟨w′⟩_J = ⟨σ_0w′⟩_J ≤ 1 and Σ_{I⊂J}∫(Δ_Iσ_0)²w′ = ∫_Jσ_0²w′−⟨σ_0⟩_J²⟨w′⟩_J|J| ≤ σ_0(J), because σ_0w′ ≤ 1; the same holds with σ_0 and w′ exchanged. These are the conditions (i)–(iii) in the criterion of Nazarov, Treil and Volberg (J. Amer. Math. Soc. 12 (1999), on the line) for the uniform boundedness of all Haar multipliers, and the fourth condition is empty, since Δ_Iσ_0·Δ_Iw′ = 0. So *any* two bounded weights with σw ≤ 1 and disjoint Haar supports give uniformly bounded Haar multipliers; the construction uses only this freedom.
3. **The maximal function does not see the examples.** In the proof of (8.2) we found Σ_{F∈ℱ}x_F²w(F) ≤ 5𝒩²σ(R). Since M^𝒟(σ1_R) ≤ 2sup_{F∋t}x_F on R, Sawyer's theorem gives ‖M^𝒟(·σ)‖_{L²(σ)→L²(w)} ≤ C𝒩. So for the pairs of Theorem 2 the dyadic maximal operator is bounded (in (d) in both directions), and the loss happens between M^𝒟 and the sparse operators.
4. **T1 ∈ L^∞ in Theorem 3(a)** cannot be replaced by T1 ∈ BMO; this is Theorem 3(c). No condition on T^*1 is needed. T1 enters only in (4c), through the mean values of T1_R near the centre of R.
5. **Exponents.** For 2 ≤ p < ∞ we have proved more than (e): ‖T‖_{p;σ→w} ≤ C_{n,p}(‖T‖_{CZ}+‖T1‖_*) for all T, with the pair (σ_+,w_p); for 1 < p < 2 the same holds with ‖T^*1‖_* and the exchanged pair.
6. **Theorem 4** holds with the same proof for the norms ‖·‖_{p;σ→w}, 1 < p < ∞, and for weak type norms, because it is a pointwise estimate.
7. **Theorem 5(a)** needs a > 0: for the pair of Theorem 2 the left side is infinite, the supremum on the right side is finite, and inf_{Q∈𝒮}⟨σ⟩_Q⟨w⟩_Q = 0. Theorem 5(b) shows that the order of the logarithm is sharp for one weight, also among the operators with T1 ∈ L^∞.
8. **Small remarks on the text of the statements; none of them is an error.** (a) In Theorem 1′ N depends also on ‖η‖_∞; η is fixed in the definitions. (b) "All constants equal to 1" in the definition of CZ_m(ρ) means "the estimates hold with the constant 1". (c) ℳ_𝒟 is understood with the standard Haar functions, |h_I^e| = |I|^{−1/2}1_I; this is used in Step 0 and in (8.1). (d) The constant in Theorem 5(a) can be chosen absolute. (e) In Theorem 3(e) the weights depend on p, but the family 𝒮 does not. (f) If κ(N) = 1 for all N (for example if Φ takes only the values 0 and 1), Theorem 1 gives equality of the three suprema.

## 10. Literature (searched after the proofs were written down, from 01:52 PT on)

No text from an older copy of this repository appeared in the searches.

* **Theorem 1, 1′.** The first inequality is [LN, Theorem 13.2]; independent pointwise dominations: Conde-Alonso and Rey (2016), Lacey (2017), Hytönen, Roncal and Tapiola (2017), Lerner (2016). For the elementary converse (a sparse operator is dominated by one positive smooth operator) I found no reference in this form.
* **Proposition 1.** The dyadic analogue is known: V. Fragkiadaki and I. Holmes Fay (arXiv:2201.06530, 2022) write 𝒜_𝒮 = Π_b+Π_b^*+T_τ with b = Σ_{Q∈𝒮}1_Q and a Haar multiplier T_τ, and deduce that the supremum of the norms of sparse operators on L^p(w) is comparable to the sum of the suprema for Π_b, Π_b^* and T_τ. They remark that it would be interesting if the paraproducts and the martingale transforms could be separated. For two weights Theorem 2 shows that the martingale transforms alone do not control the sum; for one weight Theorem 5 shows that they do up to exactly one logarithm.
* **One operator instead of a class.** M. Lacey, E. Sawyer and I. Uriarte-Tuero (J. Funct. Anal. 263 (2012); arXiv:1001.4043, Theorem 10.1) have a pair of *measures* (a Cantor measure and point masses at zeros of its Hilbert transform) for which the Hilbert transform is bounded and the pivotal condition fails; for this pair the maximal operator is unbounded in one direction (M. C. Reguera and J. Scurry, arXiv:1109.2027, last section; M. Lacey, arXiv:1304.5004, Section 11), hence also sparse operators. That example depends on the zeros of one transform. By remark 3 it is impossible for the class of all martingale transforms. This should be credited in any text on Theorem 3.
* **Opposite direction.** Weights with M bounded in both directions and singular integrals or a sparse operator unbounded: Reguera–Scurry (after Reguera–Thiele), Criado–Soria, and C. Hoang and K. Moen (arXiv:1609.03889; an explicit sparse family). Bounded sparse *square functions* and an unbounded Hilbert transform: S. Kakaroumpas (Trans. Amer. Math. Soc. 375 (2022)).
* **T1 ∈ L^∞ and oscillations.** C. Benea and F. Bernicot (Ann. Inst. Fourier 68 (2018)) and A. Lerner (arXiv:2605.25919): if T1 = 0, then |Tf| ≤ CΣ_{Q∈𝒮}Ω(f;Q)1_Q. J. Li (arXiv:2611.33783, Theorem 1.2): the bilinear form with Ω(f;Q)Ω(g;Q), if T1, T^*1 ∈ L^∞. F. Di Plinio (arXiv:2610.09771, Theorem I): T1 ∈ L^∞ is characterized by one-weight estimates with a linear dependence on [w]_{A_∞}; this is the closest relative of the difference between Theorem 3(a) and (c). Proposition 4 says that also the form with two oscillations is not bounded for a pair of weights for which all T ∈ 𝒦_0 are bounded. So these improved dominations do not give Theorem 3(a).
* **Testing theorems.** Haar multipliers: Nazarov, Treil and Volberg (1999). Positive dyadic operators: the same paper for p = 2, Lacey–Sawyer–Uriarte-Tuero (2009), S. Treil (arXiv:1201.1455).
* **Verdict.** I found no source with Theorem 2, Theorem 3, Proposition 4, Theorem 4 or Theorem 5; they are new as far as I can tell. In the sources that I found the question of [LN, Section 14] is not answered. Not checked: papers behind paywalls, and lecture notes.

## 11. Numerical checks (evidence only; `code_blind_A/`)

* `check_structure.py` (exact arithmetic): the family 𝒮^{(N)} listed explicitly for n = 1, N = 3,4,5 and n = 2, N = 3 is dyadic, has min|E_Q|/|Q| = 3/8 (n = 1), 45/64 (n = 2), max log_2(ℓ_{Q̂}/ℓ_Q) = N+2, and at most 2^{nN} children; the sums (4.4) and the bounds 1 ≤ μ_j ≤ 3; sup⟨σ⟩⟨w⟩ over intervals for Example 2 is between 1.05 and 1.27 (n = 1, truncated number of generations).
* `check_norms.py`: n = 1, truncated number K of generations: the norm of the discrete Hilbert transform is 0.98–1.23 for Example 1 and does not depend on N for fixed K. For Example 2 it is 1.04–1.70; the slow increase there comes from the single block F^σ(R) → F^w(R), whose norm tends to 2 when the grid is refined (checked separately: 1.18, 1.35, 1.47, 1.56 for 2⁴, 2⁶, 2⁸, 2¹⁰ grid points).
* `check_haar_full.py`: n = 1, N = 3 with the full number K = 8 of generations: ‖𝒜_𝒮‖ ≈ 4.24, while the best signs found for Haar multipliers give 1.65 and the dyadic paraproduct with T1 ∈ BMO gives 2.83. For fixed K the values for the Haar multipliers decrease when N grows.
* `check_directions.py`: the same dyadic paraproduct Π_b (T1 = b ∈ BMO, T^*1 = 0), n = 1, in both directions: from L²(σ) to L²(w) its norm grows (N = 3: 1.75, 2.23, 2.56, 2.83 for K = 2, 4, 6, 8), from L²(w) to L²(σ), that is, for the adjoint operator with vanishing T1, it stays between 1.04 and 1.13 in all cases. This is the asymmetry of Theorem 3(a), (c).
* `check_theorem5a.py`: 120 random pairs of weights with 2⁹ leaves: the quotients in (8.1), (8.2) and in the drift estimate are at most 0.39 (proved bounds 1, 5, 11), and ‖𝒜_𝒮‖/(Λ(1+log_2(A/a))𝒩) ≤ 0.44.
