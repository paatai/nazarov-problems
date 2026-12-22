Curated by Paata Ivanisvili

# Reconstruction of the statements of target `large-spaces-2` (problems N139, N141, N142)

Statements: `blind_statements_A.md`. All times Pacific. Proofs of all statements on file: 21 December 2026, 23:42. Literature search after that (Section 9). Numerical checks: Section 10.

## 0. This reconstruction is not blind

Level 1 was asked for. I do not meet it, for the following reasons.

- Earlier on the same day I worked on the sheets N139, N141, N142 and read the blocks on these problems in `catalog/recheck/sweep2_E2.md`. They contain the statement and a short proof of Theorem 1 (I re-derived that proof then), and statements with derivations close to Theorems 2, 3 and 5. A convolution proof of Theorem 4 on the sheet N142 was written by me. I also saw some lines of `paper/large-spaces/main.tex`.
- Today I listed the target folder once by mistake (names and sizes of the files). I opened only `blind_statements_A.md`; I did not open `constructor_A.md`, `SKETCH.md` or `MAIN_READY.txt`, and I did not go back to the sheets, the sweep report or the paper.

The proofs below were written from the statements file, without looking at those texts. They are complete and can be checked on their own. So the report is an independent check of the proofs, not a blind reconstruction. The coordinator was told this before the proofs were written down. The proof of Theorem 1 is the one I knew. The proofs of Theorems 4, 5 and 6 go through one lemma (Section 5) and differ from the proof that I had put on the sheet.

## 1. Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1 | VALID | constant as stated |
| Theorem 1' | VALID | constant as stated |
| Corollary 1 | VALID | C = 2C_0⁴/(kc²); (D) is used only for single coordinates |
| Theorem 2 | VALID | constant 32c⁻³ as stated; true also with C·c⁻¹log(2/c) (Section 4.3) |
| Theorem 3 | VALID | true without the logarithm, and with c⁻¹s⁻¹log(2/(cs)) in place of the stated bound (Section 4) |
| Theorem 4 | VALID | special case of Proposition K |
| Theorem 5 | VALID | with every C' > C, and with any β' < β in place of β/2 |
| Theorem 6 | VALID | the same |
| Theorem 7 | VALID | |

No statement has to be corrected.

## 2. Conventions and elementary facts

"C-large" is used with the definition of the statements file for every family (φ_j) in L²(m), Bessel or not. ‖c‖ is the ℓ² norm of a sequence. All families are indexed by finite or countable sets.

**(F1)** If (ψ_j) is a Bessel system, then Σ|(f,ψ_j)|² ≤ ‖f‖₂². (Duality: Σc_j(f,ψ_j) = (f,Σc_jψ_j).)

**(F2)** (Paley–Zygmund) If V ≥ 0, 0 < EV and EV² < ∞, then P(V ≥ ½EV) ≥ ¼(EV)²/EV². (EV ≤ ½EV + (EV²)^{1/2}P(V ≥ ½EV)^{1/2}.)

**(F3)** If n is a sum of independent random variables with values 0 and 1 and mean μ > 0, then E(1/(n+1)) ≤ 1/μ. (With p_i = P(the i-th variable is 1): E(1/(n+1)) = ∫₀¹E xⁿdx = ∫₀¹Π(1−p_i(1−x))dx ≤ ∫₀¹e^{−μ(1−x)}dx ≤ 1/μ.)

**(F4)** (small balls) There is an absolute constant C₂ ≥ 1 such that for all n ≥ 1, all u, w_1,…,w_n ∈ ℂ with |w_i| ≥ 1, and independent θ_i, uniform on [0,2π],
P(|u + Σ w_ie^{iθ_i}| < 1) ≤ C₂/n.

*Proof.* Identify ℂ with ℝ². Let B be the disc of radius ½ about 0 and κ = 1_B * 1_B. Then 0 ≤ κ ≤ π/4, κ = 0 outside the unit disc, and κ̂(x) = ∫κ(ξ)e^{i⟨x,ξ⟩}dξ = (∫_B cos⟨x,ξ⟩dξ)² ≥ 0; for |x| ≤ 1 we have κ̂(x) ≥ (π/4)²cos²(½) =: c₀. With S = Σw_ie^{iθ_i},
c₀P(|u+S| < 1) ≤ Eκ̂(u+S) = ∫κ(ξ)e^{i⟨u,ξ⟩}E e^{i⟨S,ξ⟩}dξ ≤ (π/4)∫_{|ξ|≤1}Π_i|J₀(|w_i||ξ|)|dξ, where J₀(r) = (1/2π)∫₀^{2π}cos(r cos θ)dθ.
There is an absolute c₁ > 0 with |J₀(r)| ≤ exp(−c₁min(r²,1)) for r ≥ 0. Indeed, for r ≤ 1, cos x ≤ 1 − (11/24)x² on [−1,1] gives 0 < J₀(r) ≤ 1 − (11/48)r². For r ≥ 1, |J₀(r)| < 1 because cos(r cos θ) is not a.e. equal to 1 or a.e. equal to −1, and J₀(r) → 0 as r → ∞; by continuity sup_{r≥1}|J₀(r)| < 1. As |w_i| ≥ 1 and |ξ| ≤ 1, min((|w_i||ξ|)²,1) ≥ |ξ|². So the integral is at most ∫_{ℝ²}e^{−c₁n|ξ|²}dξ = π/(c₁n). ∎

Since min(1, C₂/n) ≤ 2C₂/(n+1) for n ≥ 1 and 1 ≤ 2C₂/(n+1) for n = 0, the probability in (F4) is at most 2C₂/(n+1) for all n ≥ 0.

**(F5)** (moduli) Let X satisfy (D) with constant c for a *finite* system (ψ_j)_{j≤n}, let a_j > 0, Σa_j² ≤ 1 and 0 < c' < c. Then there is a finitely supported probability measure λ on the unit ball of X with ∫|(f,ψ_j)|dλ(f) ≥ c'a_j for all j.

*Proof.* Let W ⊂ ℝⁿ be the convex hull of the vectors (|(f,ψ_j)|)_j, ‖f‖_X ≤ 1. If the claim fails, W does not meet the convex set {y : y_j ≥ c'a_j for all j}. So there is b ≠ 0 with sup_W⟨b,w⟩ ≤ inf{⟨b,y⟩ : y_j ≥ c'a_j}. The infimum is finite, hence b ≥ 0, and it equals c'⟨b,a⟩. Normalize ‖b‖ = 1. By (D), c ≤ sup_W⟨b,w⟩ ≤ c'⟨b,a⟩ ≤ c' < c, a contradiction. ∎

## 3. Theorems 1, 1' and Corollary 1

**Proof of Theorem 1.** *Finite families.* Omit the indices with a_j = 0. (If none is left, y* = 0 will do.) For unimodular ε = (ε_j) let z(ε) = Σε_ja_jx_j. The continuous function ε ↦ ‖z(ε)‖ has a maximum on the torus, at ε say. Put z = z(ε), R = ‖z‖; then R ≤ M. Let y* ∈ Y* with ‖y*‖ = 1 and y*(z) = R.
Fix j and put h = ε_ja_jx_j, u = z − h. The vector u + e^{it}h is z(ε') with ε'_j = e^{it}ε_j, so ‖u+e^{it}h‖ ≤ R for all t. By PL-convexity
R² ≥ ‖u‖² + k‖h‖² ≥ ‖u‖² + ka_j²β².
So R > 0 and Re y*(h) = R − Re y*(u) ≥ R − (R² − ka_j²β²)^{1/2} ≥ ka_j²β²/(2R) ≥ ka_j²β²/(2M). As |y*(h)| = a_j|y*(x_j)|, we get |y*(x_j)| ≥ (kβ²/(2M))a_j. The functional y* does not depend on j.

*Countable families.* Let y*_N be the functional for the first N vectors. The unit ball of Y* is weak-* compact; let y* be a weak-* cluster point of (y*_N). For fixed j the set {y* : |y*(x_j)| ≥ (kβ²/(2M))a_j} is weak-* closed and contains y*_N for all N ≥ j. ∎

The proof uses only that ‖z(ε)‖ cannot be increased by changing one phase.

**Proof of Theorem 1'.** Only the finite case needs a change. Choose signs ε_j such that ‖z(ε)‖ is maximal; z, R, y*, h as before. For real τ let φ(τ) = ‖z−τh‖² and g(τ) = φ(τ) − sτ²‖h‖². The hypothesis for the points z − τ₁h, z − τ₂h says φ((τ₁+τ₂)/2) + s((τ₁−τ₂)/2)²‖h‖² ≤ (φ(τ₁)+φ(τ₂))/2, and since (τ₁²+τ₂²)/2 − ((τ₁+τ₂)/2)² = ((τ₁−τ₂)/2)², this is g((τ₁+τ₂)/2) ≤ (g(τ₁)+g(τ₂))/2. So g is convex (it is continuous). We have g(0) = R², and g(2) = ‖z−2h‖² − 4s‖h‖² ≤ R² − 4s‖h‖², because z − 2h is z with the sign ε_j reversed. Hence g(τ) ≤ R² − 2sτ‖h‖² for 0 ≤ τ ≤ 2. For small τ > 0 also φ(τ) ≥ (y*(z−τh))² = (R − τy*(h))². So
(R − τy*(h))² − sτ²‖h‖² ≤ R² − 2sτ‖h‖².
Subtract R², divide by 2τ and let τ → 0: R y*(h) ≥ s‖h‖² ≥ sa_j²β². (In particular R > 0.) Thus a_j|y*(x_j)| ≥ sa_j²β²/M. ∎

**Proof of Corollary 1.** Every y* with ‖y*‖ ≤ 1 is Jf with ‖f‖_X ≤ C_0. So |y*(Σc_jx_j)| = |(f,Σc_jψ_j)| ≤ ‖f‖₂‖c‖ ≤ C_0‖c‖, that is, M = C_0 is admissible. By (D) with b concentrated at the index j there is f with ‖f‖_X ≤ 1 and |(f,ψ_j)| ≥ c; as ‖Jf‖ ≤ C_0 and (Jf)(x_j) = (f,ψ_j), ‖x_j‖ ≥ c/C_0 =: β. For given (a_j) take y* from Theorem 1 and F = (2M/(kβ²))J⁻¹y*. Then |(F,ψ_j)| ≥ a_j and ‖F‖_X ≤ C_0·2M/(kβ²) = 2C_0⁴/(kc²). ∎

*Check.* L¹(m) is 2-uniformly PL-convex with k = ½: for numbers, (1/2π)∫|p+e^{it}q|dt ≥ (|p|²+½|q|²)^{1/2} (by homogeneity p = 1, q = r ≥ 0; the mean is 1 + r²/4 + … with non-negative coefficients for r ≤ 1, and for r ≥ 1 it is ≥ r + 1/(4r); compare the squares). Integrate over the space and use Jensen's inequality in t and the triangle inequality for the integral of the ℝ²-valued function (|z|,|h|/√2):
((1/2π)∫‖z+e^{it}h‖₁²dt)^{1/2} ≥ (1/2π)∫‖z+e^{it}h‖₁dt ≥ ∫(|z|²+½|h|²)^{1/2}dm ≥ (‖z‖₁²+½‖h‖₁²)^{1/2}. So Theorem 1 with Y = L¹(m), x_j = ψ_j, M = 1 gives: L^∞ is 4β⁻²-large if ∫|ψ_j| ≥ β. This agrees with Nazarov's theorem (constant of order β⁻²).

## 4. Theorems 2 and 3

### 4.1. Theorem 2

Let a_j ≥ 0, Σa_j² ≤ 1. We construct index sets J_1 ⊃ J_2 ⊃ … and F_0 = 0, F_1, F_2, … ∈ X. Let J_1 = {j : a_j > 0} and A_n = (Σ_{j∈J_n}a_j²)^{1/2}. If A_n = 0, stop and put F = F_{n−1}. Otherwise the hypothesis with J = J_n, b_j = a_j/A_n on J_n gives f ∈ X_{J_n}, ‖f‖_X ≤ 1, with v_j = (f,ψ_j), Σ_{J_n}a_j|v_j| ≥ cA_n.
Let G = {j ∈ J_n : |v_j| ≥ (c/2)a_j/A_n}. Then Σ_{J_n∖G}a_j|v_j| ≤ (c/2)A_n, so (c/2)A_n ≤ Σ_Ga_j|v_j| ≤ (Σ_Ga_j²)^{1/2}‖f‖₂ by (F1), that is, Σ_Ga_j² ≥ c²A_n²/4.
Put τ = 2A_n/c, r_j = (F_{n−1},ψ_j). For j ∈ G we have |τv_j| ≥ a_j. For θ uniform on [0,2π], P(|r_j+e^{iθ}τv_j| ≥ |τv_j|) ≥ ½, because |r+e^{iθ}w|² − |w|² = |r|² + 2|r||w|cos(θ+θ₀) ≥ 0 if cos(θ+θ₀) ≥ 0. Taking the mean over θ we find θ such that the set
G_n = {j ∈ J_n : |r_j + e^{iθ}τv_j| ≥ a_j}
has Σ_{G_n}a_j² ≥ c²A_n²/8. Put F_n = F_{n−1} + e^{iθ}τf and J_{n+1} = J_n∖G_n. Then
A_{n+1}² ≤ (1−c²/8)A_n², ‖F_n−F_{n−1}‖_X ≤ 2A_n/c.
As A_1 ≤ 1, Σ_n2A_n/c ≤ (2/c)/(1−(1−c²/8)^{1/2}) ≤ (2/c)(16/c²) = 32c⁻³. So F_n converges in X to some F with ‖F‖_X ≤ 32c⁻³.
Let a_j > 0. As a_j² ≤ A_n² for j ∈ J_n and A_n → 0, j lies in G_n for exactly one n. Then |(F_n,ψ_j)| ≥ a_j, and later steps do not change this number, since the functions added in step m > n belong to X_{J_m} and j ∉ J_m. So |(F,ψ_j)| ≥ a_j. ∎

(For real scalars take a sign instead of e^{iθ}; at least one sign gives |r±w| ≥ |w|.)

### 4.2. Theorem 3

*Finite systems.* Let c' = c/2 and λ as in (F5); write v_j = (f,ψ_j) for f chosen with the law λ, m_j² = E|v_j|². By (F1), Σm_j² ≤ 1. Let S_0 = {j : m_j² > 2a_j²/s}; then Σ_{S_0}a_j² ≤ s/2. For j ∉ S_0, (F2) and E|v_j| ≥ c'a_j give
P(|v_j| ≥ ½c'a_j) ≥ ¼c'²a_j²/m_j² ≥ c'²s/8 =: p.
Let f_1,…,f_N be independent with law λ, θ_1,…,θ_N independent and uniform, independent of the f_i, and F = (2/c')Σ_ie^{iθ_i}f_i. Then ‖F‖_X ≤ 2N/c'. Fix j ∉ S_0 and let n_j be the number of i with |(2/c')(f_i,ψ_j)| ≥ a_j. Condition on all f_i and on the θ_i of the other indices i, divide by a_j and apply (F4): the conditional probability of |(F,ψ_j)| < a_j is at most 2C₂/(n_j+1). By (F3) its mean is at most 2C₂/(Np). So the mean of Σ_{j∉S_0, |(F,ψ_j)|<a_j}a_j² is at most 2C₂/(Np) ≤ s/2 if N ≥ 4C₂/(ps) = 32C₂/(c'²s²). Take the least such N and a realization with this sum ≤ s/2. The exceptional set S has Σ_Sa_j² ≤ s, and as c' < 1, s < 1,
‖F‖_X ≤ 2N/c' ≤ C c⁻³s⁻².
This is stronger than the statement, because log(2/s) ≥ log 2.

*Countable systems.* Choose n with Σ_{j>n}a_j² ≤ s/2, put A = (Σ_{j≤n}a_j²)^{1/2} ≤ 1 and apply the finite case to (ψ_j)_{j≤n}, a_j/A and s/2. Then |(F,ψ_j)| ≥ a_j/A ≥ a_j for j ≤ n outside a set S' with Σ_{S'}a_j² ≤ A²s/2. Take S = S' ∪ {j > n}. ∎

### 4.3. Sharper forms (not needed for the verdicts)

**Theorem 3⁺.** In Theorem 3 one can take ‖F‖_X ≤ C₃c⁻¹s⁻¹log(2/(cs)). Moreover, for a finite system there is a random F ∈ X with this bound and a fixed set S_0, Σ_{S_0}a_j² ≤ s/2, such that P(|r_j+(F,ψ_j)| < a_j) ≤ s/2 for every j ∉ S_0 and all complex r_j.

*Proof.* Let c', λ, v_j be as before and V_j = |v_j|/(c'a_j). Then EV_j ≥ 1 and Σa_j²EV_j² ≤ c'⁻². Let B = 2/(sc'²), S_0 = {j : EV_j² > B}; so Σ_{S_0}a_j² ≤ s/2. For j ∉ S_0, E V_j1{V_j > 2B} ≤ EV_j²/(2B) ≤ ½ and E V_j1{V_j ≤ ¼} ≤ ¼, hence E V_j1{¼ < V_j ≤ 2B} ≥ ¼. Let L be the integer with 2^L ≤ 2B < 2^{L+1} and q_{l,j} = P(V_j > 2^l). The intervals (2^l,2^{l+1}], −2 ≤ l ≤ L, cover (¼,2B], so ¼ ≤ Σ_l2^{l+1}q_{l,j}, i.e. Σ_{l=−2}^L2^lq_{l,j} ≥ ⅛.
Let K = 32C₂/s, N_l = ⌈K2^l⌉, τ_l = 2^{−l}/c' and F = Σ_{l=−2}^Lτ_lΣ_{i≤N_l}e^{iθ_{l,i}}f_{l,i} with independent f_{l,i} of law λ and independent uniform phases. Then ‖F‖_X ≤ Σ_lτ_lN_l ≤ (1/c')Σ_l(K+2^{−l}) ≤ (K(L+3)+8)/c' ≤ C₃c⁻¹s⁻¹log(2/(cs)), because L+3 ≤ log₂(16B).
Let j ∉ S_0. If V_j(f_{l,i}) > 2^l, then |τ_l(f_{l,i},ψ_j)| = 2^{−l}V_ja_j > a_j. The number n_j of the pairs (l,i) with this property is a sum of independent 0–1 variables with mean Σ_lN_lq_{l,j} ≥ KΣ_l2^lq_{l,j} ≥ K/8. By (F4) (with the remaining terms and r_j in the role of u) and (F3), P(|r_j+(F,ψ_j)| < a_j) ≤ 2C₂·8/K = s/2. The rest is as in 4.2. ∎

**Theorem 2⁺.** Under the hypothesis of Theorem 2, X is C-large with C = C₄c⁻¹log(2/c). (The order c⁻¹ cannot be improved: for a system with one element ψ and c = sup{|(f,ψ)| : ‖f‖_X ≤ 1}, the best constant is C = 1/c.)

*Proof.* As in 4.1 with J_1 = {a_j > 0}, F_0 = 0. If A_n > 0, choose a finite J' ⊂ J_n with Σ_{J_n∖J'}a_j² ≤ A_n²/8. The closed subspace X_{J'} satisfies (D) with constant c for (ψ_j)_{j∈J'}. Theorem 3⁺ for X_{J'}, the numbers a_j/‖a_{J'}‖, s = ⅛ and r_j = (F_{n−1},ψ_j)/‖a_{J'}‖ gives H ∈ X_{J'} with ‖H‖_X ≤ C₃·8c⁻¹log(16/c)A_n such that |(F_{n−1}+H,ψ_j)| ≥ a_j for all j ∈ J' outside a set S with Σ_Sa_j² ≤ A_n²/8. Put F_n = F_{n−1}+H, J_{n+1} = (J_n∖J') ∪ S. Then A_{n+1} ≤ A_n/2, and the values at the indices of J'∖S are not changed later. The norms add up to at most 16C₃c⁻¹log(16/c). ∎

## 5. Key lemma for homogeneous spaces on 𝕋

Notation: for k ∈ L¹(𝕋), k*f is the convolution, (k*f)^(n) = k̂(n)f̂(n). If k is even (k̂(−n) = k̂(n)), then (k*f,ψ) = (f,k*ψ) for f, ψ ∈ L²(𝕋), since (f,ψ) = Σ_nf̂(n)ψ̂(−n). P_N is the orthogonal projection of L²(𝕋) onto the span of the zⁿ, |n| ≤ N. Φ_N is the Fejér kernel, Φ̂_N(n) = (1−|n|/N)₊, Φ_N ≥ 0, ‖Φ_N‖₁ = 1.

**Lemma K1 (compactness).** Let X be a homogeneous Banach space on 𝕋 and k ∈ L¹(𝕋). Then f ↦ k*f is a compact operator X → X of norm at most ‖k‖₁.

*Proof.* For f ∈ X the map w ↦ f(w̄·) is continuous and bounded from 𝕋 to X, so ∫k(w)f(w̄·)dm(w) is a Bochner integral in X with norm ≤ ‖k‖₁‖f‖_X; since X embeds continuously in L²(𝕋), it is k*f. With k = zⁿ we see that f̂(n)zⁿ ∈ X for f ∈ X; so zⁿ ∈ X if f̂(n) ≠ 0 for some f ∈ X. If k is a trigonometric polynomial, the range therefore lies in the span of finitely many zⁿ ∈ X. In general k is the L¹ limit of its Fejér means, so the operator is a norm limit of operators of finite rank. ∎

**Lemma K2.** Let (ψ_j)_{j≥1} be a Bessel system in L²(𝕋), a_j ≥ 0, Σa_j² ≤ 1 and 0 < ε ≤ 1. There are a real-valued even k ∈ L¹(𝕋) with ‖k‖₁ ≤ 1+ε and numbers t_j ∈ (0,1] such that Σa_j²/t_j² ≤ 1+ε, and the functions φ_j = t_j⁻¹k*ψ_j satisfy
‖Σc_j(φ_j−ψ_j)‖₂ ≤ ε‖c‖ for all finitely supported (c_j).

*Proof.* Let η = ε/4, κ_m = (1+ηm)⁻¹ (m ≥ 0), and let A be an integer with (A+1)/(A−1) ≤ 1+ε. Let V_N = (AΦ_{AN}−Φ_N)/(A−1). Then ‖V_N‖₁ ≤ 1+ε, V_N is real and even, V̂_N(n) = 1 for |n| ≤ N, V̂_N(n) = 0 for |n| ≥ AN, and 0 ≤ V̂_N ≤ 1.

*Choice of parameters.* For every N, Σ_j‖P_Nψ_j‖₂² = Σ_{|n|≤N}Σ_j|(z^{−n},ψ_j)|² ≤ 2N+1 < ∞ by (F1). Let N_{−1} = −1, P_{−1} = 0, N_0 = 1, j_0 = 1. For m = 1, 2, … choose first j_m > j_{m−1} with
(α) Σ_{j≥j_m}‖P_{N_{m−1}}ψ_j‖₂² ≤ (η2^{−m}κ_m)², (β) Σ_{j≥j_m}a_j² ≤ ε2^{−m}κ_m²,
and then N_m ≥ AN_{m−1} with
(γ) Σ_{j<j_m}‖ψ_j−P_{N_m}ψ_j‖₂² ≤ (η2^{−m})².
Let J_m = {j : j_m ≤ j < j_{m+1}}, t_j = κ_m for j ∈ J_m, and k = Σ_{i≥0}(κ_i−κ_{i+1})V_{N_i}. The series converges in L¹, and ‖k‖₁ ≤ (1+ε)κ_0 = 1+ε. By (β), Σa_j²/t_j² ≤ 1 + Σ_{m≥1}ε2^{−m} = 1+ε.

*The multiplier k̂.* Let N_{m−1} < |n| ≤ N_m, m ≥ 0. In k̂(n) = Σ_i(κ_i−κ_{i+1})V̂_{N_i}(n) the terms with i ≥ m add up to κ_m, the term with i = m−1 (if m ≥ 1) lies between 0 and κ_{m−1}−κ_m, and the terms with i ≤ m−2 vanish, because AN_i ≤ N_{i+1} ≤ N_{m−1} < |n|. So κ_m ≤ k̂(n) ≤ κ_{m−1} (and k̂(n) = 1 if m = 0). Hence for N_{m−1} < |n| ≤ N_{m+1} the number k̂(n)/κ_m lies between κ_{m+1}/κ_m and κ_{m−1}/κ_m (between κ_1 and 1 for m = 0). As κ_{m−1}/κ_m = 1+η/(1+η(m−1)) ≤ 1+η and κ_{m+1}/κ_m = 1−η/(1+η(m+1)) ≥ 1−η,
|k̂(n)/κ_m − 1| ≤ η for N_{m−1} < |n| ≤ N_{m+1}.
Moreover 0 ≤ k̂ ≤ 1 gives |k̂(n)/κ_m−1| ≤ κ_m⁻¹ for all n, and for |n| > N_{m+1} we have 0 ≤ k̂(n) ≤ κ_{m+1} ≤ κ_m, so |k̂(n)/κ_m−1| ≤ 1.

*The estimate.* Let E_mg = κ_m⁻¹k*g − g and g_m = Σ_{j∈J_m}c_jψ_j, so that Σc_j(φ_j−ψ_j) = Σ_mE_mg_m, ‖g_m‖₂² ≤ Σ_{J_m}|c_j|². We split g_m into its parts with frequencies |n| ≤ N_{m−1}, N_{m−1} < |n| ≤ N_{m+1}, |n| > N_{m+1}.
(i) Low part (m ≥ 1): ‖E_mP_{N_{m−1}}g_m‖₂ ≤ κ_m⁻¹‖c‖(Σ_{j≥j_m}‖P_{N_{m−1}}ψ_j‖₂²)^{1/2} ≤ η2^{−m}‖c‖ by (α). Sum over m: at most η‖c‖.
(ii) High part: ‖E_m(g_m−P_{N_{m+1}}g_m)‖₂ ≤ ‖c‖(Σ_{j<j_{m+1}}‖ψ_j−P_{N_{m+1}}ψ_j‖₂²)^{1/2} ≤ η2^{−m−1}‖c‖ by (γ). Sum over m ≥ 0: at most η‖c‖.
(iii) Middle part h_m = E_m(P_{N_{m+1}}−P_{N_{m−1}})g_m: ‖h_m‖₂ ≤ η‖g_m‖₂. The spectra of h_m and h_{m'} are disjoint if m ≠ m' have the same parity. So ‖Σh_m‖₂ ≤ ‖Σ_{m even}h_m‖₂+‖Σ_{m odd}h_m‖₂ ≤ 2η(Σ‖g_m‖₂²)^{1/2} ≤ 2η‖c‖.
Together at most 4η‖c‖ = ε‖c‖. ∎

The point is the order of the choices: ψ_j with j ∈ J_m may have its mass spread over *two* consecutive frequency windows. This does no harm, because κ_m decreases so slowly that k̂ is almost constant on two consecutive windows.

**Proposition K.** Let X be a homogeneous Banach space on 𝕋, (ψ_j)_{j≥1} a Bessel system in L²(𝕋), and 0 < ε ≤ 1. Suppose that X is C-large for every finite system (φ_j)_{j≤N} of the form φ_j = t_j⁻¹k*ψ_j with t_j > 0, k ∈ L¹(𝕋) real-valued and even, for which ‖Σc_j(φ_j−ψ_j)‖₂ ≤ ε‖c‖ for all c. Then X is (1+ε)^{3/2}C-large for (ψ_j)_{j≥1}.

*Proof.* Let a_j ≥ 0, Σa_j² ≤ 1, and take k, t_j, φ_j from Lemma K2. For each N there is G_N ∈ X, ‖G_N‖_X ≤ C, with |(G_N,φ_j)| ≥ (1+ε)^{−1/2}a_j/t_j for j ≤ N. Put F_N = (1+ε)^{1/2}k*G_N. Then ‖F_N‖_X ≤ (1+ε)^{3/2}C and (F_N,ψ_j) = (1+ε)^{1/2}(G_N,k*ψ_j) = (1+ε)^{1/2}t_j(G_N,φ_j), so |(F_N,ψ_j)| ≥ a_j for j ≤ N. By Lemma K1 a subsequence of (F_N) converges in the norm of X. Its limit F satisfies ‖F‖_X ≤ (1+ε)^{3/2}C and |(F,ψ_j)| ≥ a_j for all j, because f ↦ (f,ψ_j) is continuous on X. ∎

## 6. Theorems 4, 5 and 6

For finite systems the conclusions are contained in the hypotheses; let the systems be infinite.

**Theorem 4.** Enumerate L and let ψ_n = z^{−n}. In Proposition K the functions φ_n = t_n⁻¹k*z^{−n} = λ_nψ_n are multiples of characters, and |λ_n−1| = ‖φ_n−ψ_n‖₂ ≤ ε. So |(G,φ_n)| ≥ (1−ε)|(G,ψ_n)|, and X, being finitely C-large for (ψ_n), is C/(1−ε)-large for each of these finite systems (ε < 1). Hence X is (1+ε)^{3/2}(1−ε)⁻¹C-large for (ψ_n)_{n∈L}. Let ε → 0. ∎

**Theorem 5.** Let ε = β/4 and let (φ_j)_{j≤N} be as in Proposition K. Then φ'_j = φ_j/(1+ε) is a finite Bessel system, and ∫|φ'_j| ≥ (∫|ψ_j|−‖φ_j−ψ_j‖₂)/(1+ε) ≥ (β−β/4)/(1+β/4) ≥ (3/5)β ≥ β/2. By hypothesis X is C-large for (φ'_j), hence also for (φ_j) = ((1+ε)φ'_j). So X is (1+ε)^{3/2}C-large for (ψ_j). If the ψ_j are real-valued, so are the φ'_j, since k is real-valued; this gives the version for real systems.
*The special case.* U(𝕋) is a homogeneous Banach space: it is complete, ‖f‖₂ ≤ ‖f‖_∞ ≤ ‖f‖_U, rotations act as isometries, and ‖f−Σ_{|k|≤N}f̂(k)z^k‖_U → 0 by the uniform Cauchy property, so the trigonometric polynomials, on which rotations act continuously, are dense. If inf_j∫|ψ_j| = β > 0 (then β ≤ 1), apply the theorem with C = C(β/2). ∎

The same proof works with any β' < β in place of β/2 and gives C'-largeness for every C' > C (let ε → 0).

**Theorem 6.** Let X satisfy (D) with constant c for (ψ_j); then c ≤ 1. Let ε = c/4 and let (φ_j)_{j≤N} be as in Proposition K. For b_j ≥ 0, Σ_{j≤N}b_j² = 1, choose f ∈ X, ‖f‖_X ≤ 1, with Σb_j|(f,ψ_j)| ≥ c, and unimodular θ_j with |(f,φ_j−ψ_j)| = θ_j(f,φ_j−ψ_j). Then Σb_j|(f,φ_j−ψ_j)| = (f,Σb_jθ_j(φ_j−ψ_j)) ≤ ε, so Σb_j|(f,φ_j)| ≥ c−ε. Hence X satisfies (D) with the constant (c−ε)/(1+ε) ≥ (3/5)c ≥ c/2 for the finite Bessel system (φ_j/(1+ε))_{j≤N}. By hypothesis X is C(c/2)-large for it, hence for (φ_j)_{j≤N}, and Proposition K applies. ∎

## 7. Theorem 7

Suppose that the conclusion fails for some β ∈ (0,1]. Then for every n ≥ 1 there are a finite Bessel system (ψ_j^n)_{j≤d_n} of real-valued functions with ∫|ψ_j^n| ≥ β and numbers a_j^n ≥ 0, Σ_j(a_j^n)² ≤ 1, such that no F ∈ U(𝕋) with ‖F‖_U ≤ n satisfies |(F,ψ_j^n)| ≥ a_j^n for all j ≤ d_n.

*Step 1: trigonometric polynomials.* Let δ_n > 0 be at most β/8, at most 1/(4√d_n), and at most a_j^n/n for all j with a_j^n > 0. Choose real trigonometric polynomials p_j^n with ‖p_j^n−ψ_j^n‖₂ ≤ δ_n. Then ‖Σ_jc_jp_j^n‖₂ ≤ (1+δ_n√d_n)‖c‖ ≤ (5/4)‖c‖. Let q_j^n = (4/5)p_j^n. This is a Bessel system of real trigonometric polynomials with ∫|q_j^n| ≥ (4/5)(7/8)β ≥ β/2. *No F ∈ U(𝕋) with ‖F‖_U ≤ n/4 satisfies |(F,q_j^n)| ≥ a_j^n for all j.* Otherwise |(F,p_j^n)| ≥ a_j^n, and |(F,ψ_j^n)| ≥ a_j^n − δ_n‖F‖₂ ≥ a_j^n − (a_j^n/n)(n/4) ≥ ½a_j^n if a_j^n > 0; so 2F, of norm ≤ n, would satisfy |(2F,ψ_j^n)| ≥ a_j^n for all j.

*Step 2: glueing.* Let D_n be the largest degree of the q_j^n. If u is 2π-periodic with absolutely convergent Fourier series and v ∈ L¹, then ∫u(Mt)v(t) = Σ_lû(l)v̂(−lM) → ∫u∫v as M → ∞ (Riemann–Lebesgue and dominated convergence). For u = √2|cos t| the mean is 2√2/π > 0.9. So we can choose integers M_1 < M_2 < … with M_n > D_n, M_{n+1}−D_{n+1} > M_n+D_n and, for χ_j^n = √2cos(M_nt)q_j^n,
∫|χ_j^n| ≥ ¾∫|q_j^n| ≥ 3β/8 (n ≥ 1, j ≤ d_n).
The countable system {χ_j^n} consists of real-valued functions, and it is a Bessel system: let c = (c_j^n) be finitely supported and g_n = Σ_jc_j^nq_j^n. The functions √2cos(M_nt)g_n have pairwise disjoint spectra, contained in {M_n−D_n ≤ |l| ≤ M_n+D_n}, and ‖√2cos(M_nt)g_n‖₂² = ∫|g_n|²(1+cos 2M_nt) = ‖g_n‖₂², because |g_n|² has degree at most 2D_n < 2M_n. So the square of the norm of the sum is Σ‖g_n‖₂² ≤ Σ|c_j^n|².

*Step 3: contradiction.* By hypothesis U(𝕋) is C-large for {χ_j^n} with some C < ∞. Let n ≥ 4√2C. Apply this to the numbers a_j^n for this n and 0 for all other indices: there is F with ‖F‖_U ≤ C and |(F,χ_j^n)| ≥ a_j^n, j ≤ d_n. Let G = √2cos(M_nt)F = (z^{M_n}F+z^{−M_n}F)/√2. Multiplication by z^M is an isometry of U(𝕋), since it only shifts the intervals of frequencies in the definition of the norm. So ‖G‖_U ≤ √2C ≤ n/4, and (G,q_j^n) = (F,χ_j^n). This contradicts Step 1. ∎

The remark after Theorem 7 follows from Theorem 5 (for real systems) and Theorem 7. The proof works for every homogeneous space on which multiplication by z and z⁻¹ is isometric, for instance C(𝕋); for complex systems use z^{M_n}q in place of √2cos(M_nt)q.

## 8. Remarks on the statements

1. The fact quoted from Nazarov (if every (a_j) has some F, then X is C-large for some C) is not used above. His short proof, for completeness: if for every n some a^n, ‖a^n‖ ≤ 1, is not dominated by any F with ‖F‖_X ≤ 4ⁿ, take F for a_j = sup_n2^{−n}a_j^n (then Σa_j² ≤ ⅓); 2ⁿF dominates a^n, so 2ⁿ‖F‖_X > 4ⁿ for all n, which is impossible.
2. Cohen's factorization theorem and Kolmogorov's theorem are not needed: k is written down explicitly as a sum of de la Vallée-Poussin kernels.
3. Theorem 5 needs the hypothesis only for finite systems that are close to the given one in the sense of Proposition K. For a single system in a general homogeneous space the step from "finitely large" to "large" is thereby reduced to the stability of finite largeness under small perturbations ‖Σc_j(φ_j−ψ_j)‖₂ ≤ ε‖c‖. This stability is not obvious, since a perturbation that is small in ℓ² may be large at single small coordinates; it is clear when the perturbation is diagonal (Theorem 4).
4. (D) is stable under such perturbations (proof of Theorem 6), and so is a lower bound for ∫|ψ_j| (proof of Theorem 5). This is the common reason for the two theorems.

5. *Consistency check for Theorem 5.* Let X = C(𝕋). For a finite Bessel system with ∫|ψ_j| ≥ β and given a_j, Theorem 1 with Y = L¹(𝕋) gives F ∈ L^∞, ‖F‖_∞ ≤ 4β⁻², with |(F,ψ_j)| ≥ a_j; the Fejér means of (1+δ)F have norm ≤ (1+δ)4β⁻² and, if their order is large, still satisfy the finitely many inequalities. So C(𝕋) is C-large for finite systems with every C > 4β⁻², and by Theorem 5 (with β' < β close to β) it is C-large with every C > 4β⁻² for all countable systems with ∫|ψ_j| ≥ β. This is Nazarov's theorem for C(𝕋) (1997, Part 3), so Theorem 5 is consistent with what is known. For U(𝕋) the bound for finite systems is the open point.

## 9. Literature (searched after the proofs were on file)

*Disclosure.* Between 23:54 and 23:55 a web search for works on Nazarov's paper returned, among other results, a page of the public copy of this repository; the result list showed its status lines for N139, N140 and N142 (older results, no proofs, nothing on the present statements). I stopped that query and did not open the page. The proofs in Sections 2–7 were on file at 23:42 and have not been changed since, except for the Jensen step written out in the check in Section 3, the words “and put F = F_{n−1}” in 4.1 and the example after Theorem 2⁺.

| Statement | Found | Verdict |
|---|---|---|
| Theorem 1 | Y = L¹(m): F. Nazarov, Algebra i Analiz 9 (1997), no. 2, 272–287, Part 2 (real scalars, constant (3π/2)β⁻² for M = 1). Y = L¹(M,τ), τ a finite trace: F. Lust-Piquard, J. Funct. Anal. 149 (1997), 352–376, Theorem 5. Both choose signs that maximize a functional (Bang's method). | general Y: not found |
| Theorem 1' | Hilbert space: Bang's lemma. Equal weights a_j = n^{−1/2}, unit vectors with an ℓ^∞ lower estimate, Y* of type 2: W. B. Johnson, answer to MathOverflow question 22587. An L_p plank theorem for equal weights is in the survey of W. Verreault, arXiv:2203.05540, Theorem 4.16. Neither contains Theorem 1'. | not found |
| Theorems 2, 3 | Iteration over exceptional sets is the method of de Leeuw, Katznelson and Kahane (C. R. Acad. Sci. Paris 285 (1977)), described by Nazarov in Part 1 and by S. Kislyakov, Ann. Inst. Fourier 38 (1988), no. 2, 147–183, "Theorem on massiveness"; there a suitable sign sum is split as G + H with ‖G‖_X ≤ t and ‖H‖₂ small. | not found in this form |
| Theorem 4 | For X = C(𝕋) the passage from L^∞ to C(𝕋) by convolution with an L¹ function with slowly decreasing coefficients is standard (compare Lust-Piquard, Theorem 3(d), for matrix-valued functions). | known in substance |
| Theorems 5–7 | Nazarov (Part 3) writes that it is not known whether it is enough to check the finite subsystems of a given system with a uniform estimate. This is a different (harder) statement. | not found |

*Range of Theorem 1.* By W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110–150, the dual of every C*-algebra is 2-uniformly PL-convex (Haagerup), and a complex Banach lattice of cotype 2 has an equivalent 2-uniformly PL-convex lattice norm; L¹/H¹₀ has cotype 2 (Bourgain) and has no uniformly PL-convex renorming (Pisier). I take these facts from the zbMATH review of the paper and from arXiv:1704.02033, Section 12; I did not read the 1984 paper. If ‖·‖ ≤ ‖·‖' ≤ A‖·‖ and Theorem 1 holds for ‖·‖', it holds for ‖·‖ with the constant kβ²/(2A²M). So Theorem 1 gives a positive answer, for complex lattices of cotype 2 and for duals of C*-algebras, to the question of K. Ball for which spaces Y Nazarov's theorem holds (Handbook of the Geometry of Banach Spaces I (2001), Section 3.4; I know this question from earlier work and did not read it again now). It does not apply to L¹/H¹₀, so it does not settle the case of all spaces of cotype 2.

## 10. Numerical checks (evidence only; temporary scripts outside the repository)

- Theorem 1 for Y = L¹ of finite probability spaces, 400 random systems, phases found by coordinate ascent: |y*(x_j)| was always at least 4 times the bound. The value 4 is what one function gives: |y*(x)| = β against β²/(4M), M ≥ β.
- Theorem 1' for real ℓ_p, 1.05 ≤ p ≤ 2, s = p−1, 3000 random systems, with R in place of M: the smallest quotient was 1.000, so the constant cannot be improved in this form.
- (F4): n·P(|u+Σw_ie^{iθ_i}| < 1) ≤ 1.02 in all cases tried (n ≤ 100).
- Lemma K2 on systems in which every function has a large part of its mass at much higher frequencies: orthonormal, 20000 functions, three blocks: ‖Σc_j(φ_j−ψ_j)‖₂ ≤ 0.20‖c‖, 0.11‖c‖, 0.06‖c‖ for ε = 1, ½, ¼, and Σa_j²/t_j² = 1.14, 1.05, 1.01. Random non-orthogonal Bessel systems, 150 functions, four blocks: 0.11 and 0.06 for ε = 1, ½.
