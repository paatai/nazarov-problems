Curated by Paata Ivanisvili

# N132, statements S1–S4 (constructor B4): blind reconstruction

Started 30 December 2026, 08:17 Pacific time. Only source: `blind_inputs/n132_B4_blind_statements.md` (md5 37a0a7cfa0671c464167906b6a45582c). No other file on this subject was opened.

## Verdict table (final, 30 December 2026, 08:47 Pacific time)

| Statement | Verdict | Level | Known facts used | Constants |
|---|---|---|---|---|
| S4 (Theorem 16') | PROVED | 1 | (F), (T) | Step 1 of the proof; even ρ(Γ) ≤ 5p_0/8 |
| S3 (Theorem 16) | PROVED | 1 | S4, (K1) | p_0 = 1/(8C_m), ε = min{ε_1, 1/(16C_m)} |
| S2 (Theorem 15) | PROVED | 1 | (K1), (D), (L) | inequality (6) |
| S1 (Proposition 14) | PROVED | 1 | (C) | T = 8⌈5/(2δ)⌉², p_0(δ) = 3 |

Not requested, added as a check of the inputs: Appendix A proves (F); Appendix B derives (L), (D), (C) from (K1); Appendix C proves (K1) from Nazarov's form of Turán's lemma. So the only quoted theorem that is not proved in this file is that lemma (which contains (T)).

What was checked: all proofs were read a second time line by line. Numerical tests (small programs, not saved in this folder): the counts in S1, Step 2 for p = 3, 5, 7, 11 (all c, c'; the maximum 2 occurs only for c' = −c, σ ≠ τ); 12 random examples with p = 101, 211 and 4 to 10 classes, read in ℤ (each r ≠ 0 had at most 6 representations inside Λ_1 or Λ_2, and at most 13 as a−b); the decomposition of ⟨G_{S'_κ},G⟩ in S4, Step 5; the expansion of tr Υ³ and the bounds of A.3, A.4. Nazarov's lemma: the statement (arbitrary measurable E ⊂ I, factor e^{|I|·max|Re λ_k|}(A|I|/|E|)^{n−1}) was compared with a published review and a written summary of his Theorem 1; the original paper was not opened. Not checked: whether the known facts are used in the same way by the constructor (I have not seen that file).

## Plan
- S4: write ϱ = |G|² with a ℂ^N-valued G, test G against the part of Γ of a fixed "translation type"; (F) leaves at most J+1 frequencies for each type, (T) finishes. The order of constants is saved by a pigeonhole over finitely many levels.
- S3: S4 with J+1 plus (K1).
- S2: pointwise identity |α−wβ|² ≤ |α²−β²| for one direction; for the other direction bad families and Gaussian averages, which are uniformly integrable in L⁴.
- S1: union bound over forests in the graph of coincidences, then (C).

## 0. Conventions and three elementary facts
ℕ = {1,2,…}. (If R = 0 were allowed, replace R by 1 in S3, S4: 𝒵_0 ⊂ 𝒵_1 and 𝒢(0,·) ⊂ 𝒢(1,·).) ⟨u,v⟩ = Σ_l u_l·conj v_l on ℂ^N.

**0.1.** 𝒵_R and 𝒢 are closed under subsets (clear from the definitions). A B_2-set is in 𝒵_1: a−b = c−d ≠ 0 gives a+d = b+c, so {a,d} = {b,c}, and a ≠ b forces a = c, b = d. Hence 𝒢 ⊂ 𝒵_R.

**0.2.** Let γ_1,…,γ_N ∈ L²_Λ be orthonormal, Λ finite. For V ⊂ Λ put G_V(x) = N^{-1/2}(P_Vγ_l(x))_{l≤N} ∈ ℂ^N, G = G_Λ. Then for V, W ⊂ Λ
 (0.a) ⟨G_V,G_W⟩ = Σ_{a∈V, b∈W} ρ(a,b) e_{a−b}, |G|² = ϱ, ∫|G_V|² dμ = ρ(V), ρ(Λ) = 1.
The vectors (γ̂_l(λ))_λ are orthonormal in ℓ²(Λ), so Nρ is the matrix of an orthogonal projection of rank N. Hence
 (0.b) Σ_{λ,λ'}|ρ(λ,λ')|² = tr ρ² = 1/N and 0 ≤ ρ_λ ≤ 1/N.

**0.3.** Let V ⊂ W ⊂ Λ, W ∈ 𝒵_R. Then ⟨G_V,G_W⟩ = ρ(V)+v with ∫v = 0 and ‖v‖² ≤ R Σ_{a∈V, b∈W}|ρ(a,b)|². (The coefficient of e_r, r ≠ 0, is a sum of at most R terms ρ(a,b) with a−b = r; Cauchy–Schwarz.) In particular |G_W|² = ρ(W)+v_W with ‖v_W‖² ≤ R/N.

## S4 (Theorem 16'): proof from (F) and (T)
**Step 1, constants (in this order).** B = max(1, B(J,m)) from (T). τ_0 = 1, and for i = 0,1,2,… one after the other
 Q_i = (1+2/τ_i)^J, η_{i+1} = (p_0/(8JBQ_i))², τ_{i+1} = min{τ_i, τ(η_{i+1})} [τ(·), N(·) from (F)].
Then I = ⌈4J/p_0⌉, ε_1 = p_0²/(64B²Q_I), N_1 = ⌈max{N(η_1),…,N(η_I), 5R/τ_I², 64B²RQ_I/p_0²}⌉. All these numbers depend only on J, m, p_0, R, q, C, H; τ_i decreases and Q_i increases in i.

Let Λ, E, γ_1,…,γ_N, N ≥ N_1, ∫_Eϱ ≤ ε_1 and Γ be as in S4. Put S = Γ. If Λ = M_1∪…∪M_J with M_j ∈ 𝒵_R, put B_j = M_j∖(S∪M_1∪…∪M_{j−1}). Then Λ = S⊔B_1⊔…⊔B_J, B_j ∈ 𝒵_R, S ∈ 𝒢 ⊂ 𝒵_R.

**Step 2, frequencies with large mass.** For k ∈ ℤ, j ≤ J let S_k^j = {a ∈ S : a−k ∈ B_j}. S_0^j = ∅ because S∩B_j = ∅. For k ≠ k' the set S_k^j∩S_{k'}^j has at most R elements: if a is in it, then k'−k = (a−k)−(a−k') is a representation of k'−k ≠ 0 in B_j−B_j, and it determines a. So by (0.b)
 (1) ρ(S_k^j∩S_{k'}^j) ≤ R/N for k ≠ k'.
For 0 ≤ i ≤ I let K_i^j = {k : ρ(S_k^j) ≥ τ_i}; it increases with i. *Claim: |K_i^j| ≤ 2/τ_i.* Otherwise there are n = ⌊2/τ_i⌋+1 different k in K_i^j; 2/τ_i < n ≤ 3/τ_i, and by (1) and N ≥ 5R/τ_I²
 1 ≥ ρ(∪S_k^j) ≥ nτ_i − (n²/2)(R/N) > 2 − (9/(2τ_i²))(τ_I²/5) ≥ 2 − 9/10 > 1, a contradiction.

**Step 3, choice of a level.** Let X_i^j = S∖∪{S_k^j : k ∈ K_i^j}; it decreases in i. For fixed j the sets X_i^j∖X_{i+1}^j, 0 ≤ i < I, are disjoint, so Σ_{i<I}Σ_jρ(X_i^j∖X_{i+1}^j) ≤ J, and there is i ∈ {0,…,I−1} with Σ_jρ(X_i^j∖X_{i+1}^j) ≤ J/I ≤ p_0/4. **Fix this i** and put S' = S∖∪_j(X_i^j∖X_{i+1}^j). Then
 (2) ρ(S∖S') ≤ p_0/4, and S'∩X_i^j ⊂ X_{i+1}^j for every j.

**Step 4, types.** For a ∈ S' and j ≤ J let κ_j(a) be the smallest k ∈ K_i^j with a ∈ S_k^j if there is one, and κ_j(a) = ∞ otherwise (then a ∈ X_i^j). The type κ(a) = (κ_1(a),…,κ_J(a)) has at most Π_j(|K_i^j|+1) ≤ Q_i values. Put S'_κ = {a ∈ S' : κ(a) = κ}; these sets partition S'.

*Claim.* For every type κ, every j and every integer k ≠ κ_j: ρ({a ∈ S'_κ : a−k ∈ B_j}) < τ(η_{i+1}).
 – κ_j ≠ ∞: then S'_κ ⊂ S_{κ_j}^j, the set in question lies in S_{κ_j}^j∩S_k^j, and by (1) its mass is ≤ R/N ≤ τ_I²/5 < τ_I ≤ τ_{i+1} ≤ τ(η_{i+1}).
 – κ_j = ∞: then S'_κ ⊂ S'∩X_i^j ⊂ X_{i+1}^j by (2). For k ∈ K_{i+1}^j the set is empty; for k ∉ K_{i+1}^j its mass is ≤ ρ(S_k^j) < τ_{i+1} ≤ τ(η_{i+1}).

By (0.a) the k-th Fourier coefficient of ⟨G_{S'_κ},G_{B_j}⟩ is Σ_{a∈S'_κ, a−k∈B_j}ρ(a,a−k). If κ_j ≠ ∞ put c_{κ,j} = Σ_{a∈S'_κ}ρ(a,a−κ_j) (here a−κ_j ∈ B_j for all a ∈ S'_κ); if κ_j = ∞ put c_{κ,j} = 0 and omit the term c_{κ,j}e_{κ_j}. The sets S'_κ ∈ 𝒢 and B_j ∈ 𝒵_R are disjoint subsets of Λ and N ≥ N(η_{i+1}). By the claim, all k ≠ κ_j belong to the range of summation in (F) for (S'_κ, B_j, η_{i+1}). So
 (3) ⟨G_{S'_κ},G_{B_j}⟩ = c_{κ,j}e_{κ_j}+w_{κ,j}, ‖w_{κ,j}‖² ≤ η_{i+1}.

**Step 5, testing G against one type.** Let u_κ = ρ(S'_κ)+Σ_{j : κ_j≠∞}c_{κ,j}e_{κ_j}. This is a trigonometric polynomial with at most J+1 frequencies. No κ_j is 0, because S_0^j = ∅ and τ_i > 0; so û_κ(0) = ρ(S'_κ). As G = G_S+Σ_jG_{B_j}, (3) and 0.3 (V = S'_κ, W = S) give
 ⟨G_{S'_κ},G⟩ = u_κ+v_κ+Σ_jw_{κ,j}, ‖v_κ‖² ≤ RΣ_{a∈S'_κ, b∈S}|ρ(a,b)|², so Σ_κ‖v_κ‖² ≤ R/N by (0.b).
Pointwise |⟨G_{S'_κ},G⟩| ≤ |G_{S'_κ}||G|, and ∫_E|G|² = ∫_Eϱ ≤ ε_1. Cauchy–Schwarz in x and then over the at most Q_i types (with Σ_κρ(S'_κ) ≤ 1), and ‖·‖_1 ≤ ‖·‖_2, give
 Σ_κ∫_E|u_κ|dμ ≤ Σ_κρ(S'_κ)^{1/2}ε_1^{1/2}+Σ_κ‖v_κ‖+Σ_κΣ_j‖w_{κ,j}‖
  ≤ (Q_iε_1)^{1/2}+(Q_iR/N)^{1/2}+Q_iJη_{i+1}^{1/2} ≤ 3p_0/(8B),
since Q_i ≤ Q_I, by the choice of ε_1, N_1 and η_{i+1} (each term is ≤ p_0/(8B)).

**Step 6, end.** (T) for u_κ and E: ρ(S'_κ) = |û_κ(0)| ≤ B∫_E|u_κ|dμ. Summing over κ: ρ(S') ≤ 3p_0/8. With (2): ρ(Γ) = ρ(S) ≤ 3p_0/8+p_0/4 < p_0. ∎

*Remarks.* (i) The point of the pigeonhole in Step 3: the error η_{i+1} must be small against the number Q_i of types, which depends on τ_i; this is possible because between the levels i and i+1 only the mass p_0/4 is lost. (ii) ε_1 and N_1 do not depend on Λ, E, Γ, γ; the level i does, but every level i < I is covered by the constants. (iii) Nothing is assumed about the pairs B_j, B_{j'}; the parts G_{B_j} enter only through (3). (iv) S4 is stated for finite Λ, as the definition of ρ. If Λ is infinite, S4 holds with ε_1/2 in place of ε_1: the Gram–Schmidt orthonormalizations γ_l^{(n)} of P_{Λ∩[−n,n]}γ_l converge to γ_l in L², so ∫_Eϱ^{(n)} ≤ ε_1 for large n, the proof gives ρ^{(n)}(Γ) ≤ 5p_0/8, and n → ∞ gives ρ(Γ) ≤ 5p_0/8 < p_0.

## S3 (Theorem 16): proof from S4 and (K1)
Let 𝓛 be the family of all subsets of the sets M∪Γ, M ∈ 𝓜, Γ ∈ 𝒢. It is non-empty and closed under subsets. Each Λ ∈ 𝓛 is a union of J+1 sets from 𝒵_R (0.1; fill up with empty sets if M needs fewer than J sets). By (K1), used with J+1 in place of J, it is enough to find for every m ∈ (0,1) an N and an ε > 0 with ∫_Eϱ dμ > ε for all finite Λ ∈ 𝓛, all E with μ(E) ≥ m and all orthonormal γ_1,…,γ_N ∈ L²_Λ. Then 𝓛 is uniform, and so is its subfamily {M∪Γ}.

**Constants (in this order).** Fix m ∈ (0,1). C_m = max(1, sup{C(E,M) : M ∈ 𝓜, μ(E) ≥ m}) < ∞, because 𝓜 is uniform. p_0 = 1/(8C_m) ≤ 1/8. Let ε_1, N_1 be the constants of S4 for (J+1, m, p_0, R, q, C, H). Put N = N_1, ε = min{ε_1, 1/(16C_m)}.

**Proof.** Let Λ ∈ 𝓛 be finite, Λ ⊂ M∪Γ, μ(E) ≥ m, γ_1,…,γ_N ∈ L²_Λ orthonormal, and suppose ∫_Eϱ dμ ≤ ε. Put M' = Λ∩M and Γ' = Λ∖M ⊂ Γ. Then Λ = M'⊔Γ', and Γ' ∈ 𝒢 by 0.1. S4 gives ρ(Γ') < p_0, so ρ(M') = 1−ρ(Γ') > 1−p_0 ≥ 1/2.
For every l we have P_{M'}γ_l = γ_l−P_{Γ'}γ_l and P_{M'}γ_l ∈ L²_M, hence
 C_m^{-1}‖P_{M'}γ_l‖² ≤ ∫_E|P_{M'}γ_l|²dμ ≤ 2∫_E|γ_l|²dμ+2‖P_{Γ'}γ_l‖².
The mean over l is, by (0.a),
 1/(2C_m) < C_m^{-1}ρ(M') ≤ 2∫_Eϱ dμ+2ρ(Γ') ≤ 2ε+2p_0 ≤ 1/(8C_m)+1/(4C_m) = 3/(8C_m),
a contradiction. So ∫_Eϱ dμ > ε. ∎

*Remark.* Induction gives at once: M∪Γ_1∪…∪Γ_n, Γ_i ∈ 𝒢, n fixed, is again a uniform family (J+n sets). With 𝓜 = {∅} [C(E,∅) = 0] the family 𝒢 itself is covered.

## S2 (Theorem 15): proof from (D), (K1), (L)
**(a) c(R)² ≤ κ(R).** Let Λ_1, Λ_2 ∈ 𝒵_R be finite and disjoint, α ∈ L²_{Λ_1}, β ∈ L²_{Λ_2}, ‖α‖ = ‖β‖ = 1. α, β are trigonometric polynomials. Let w = 1 where |α−β| ≤ |α+β| and w = −1 elsewhere (a Borel function). Then |α−wβ| = min{|α−β|, |α+β|}, so |α−wβ|² ≤ |α−β||α+β| = |α²−β²|, and
 c(R)² ≤ ‖α−wβ‖² ≤ ‖α²−β²‖_1 ≤ ‖α²−β²‖.
The infimum over α, β gives (a). In particular c(R) > 0 implies κ(R) > 0.

**(b) c(R) = 0 implies κ(R) = 0.** Let c(R) = 0 and fix m' ∈ (0,1/2). Choose m_0 ∈ (m',1/2). By (D) the supremum of C(E,Λ_1∪Λ_2) over disjoint Λ_1, Λ_2 ∈ 𝒵_R and μ(E) ≥ m_0 is infinite. By (K1) (bad families) there are, for every ε > 0 and N_0, some N ≥ N_0, finite disjoint Λ_1, Λ_2 ∈ 𝒵_R, E with μ(E) = m' and orthonormal γ_1,…,γ_N ∈ L²_{Λ_1∪Λ_2} with ∫_Eϱ dμ ≤ ε.

*Step 1 (vector functions).* Let G_i = G_{Λ_i} (0.2), G = G_1+G_2, and w = −1 on E, w = 1 on E^c = 𝕋∖E. By 0.3, |G_1|²+|G_2|² = 1+v with ‖v‖ ≤ 2(R/N)^{1/2}. Let D = |G_1−wG_2|², D⁺ = |G_1+wG_2|².
On E: D = |G|², so ∫_ED ≤ ε. Further |G_1−G_2|² = 2(1+v)−|G|² on 𝕋. Since Λ_1∩Λ_2 = ∅, ∫⟨G_1,G_2⟩ = 0 and ∫|G_1−G_2|² = 1. Hence
 ∫_{E^c}D = 1−∫_E|G_1−G_2|² = 1−2m'−2∫_Ev+∫_Eϱ ≤ 1−2m'+2‖v‖+ε,
 (4) ∫D dμ ≤ Δ := 1−2m'+2ε+4(R/N)^{1/2}.
Both D and D⁺ are ≤ 2(|G_1|²+|G_2|²) ≤ 2+2|v|. So
 (5) ∫D² ≤ 2∫D+2∫(2+2|v|)|v| ≤ Δ' := 2Δ+8(R/N)^{1/2}+16R/N, ∫(D⁺)² ≤ 8+8‖v‖² ≤ 8+32R/N.

*Step 2 (Gaussian averages).* Let g_1,…,g_N be independent standard complex Gaussian variables, 𝔼|g_l|² = 1, and
 α = N^{-1/2}Σ_lg_lP_{Λ_1}γ_l ∈ L²_{Λ_1}, β = N^{-1/2}Σ_lg_lP_{Λ_2}γ_l ∈ L²_{Λ_2}.
For ξ ∈ ℂ^N, 𝔼|Σg_lξ_l|⁴ = 2|ξ|⁴. At a fixed x, α∓wβ = Σ_lg_l(G_1∓wG_2)_l. So 𝔼∫|α−wβ|⁴ = 2∫D² and 𝔼∫|α+wβ|⁴ = 2∫(D⁺)². As w² = 1, α²−β² = (α−wβ)(α+wβ), and by Cauchy–Schwarz and (5)
 𝔼‖α²−β²‖² ≤ 2(∫D²)^{1/2}(∫(D⁺)²)^{1/2} ≤ Δ'' := 2(Δ'(8+32R/N))^{1/2}.

*Step 3 (norms).* Since α ⊥ β: ‖α‖²+‖β‖² = ‖N^{-1/2}Σg_lγ_l‖² = N^{-1}Σ|g_l|², with mean 1 and variance 1/N; it is < 3/4 with probability ≤ 16/N. Also ‖α²−β²‖² > 2Δ'' with probability ≤ 1/2 (if Δ'' > 0). So for N > 32 there is an outcome with ‖α‖²+‖β‖² ≥ 3/4 and ‖α²−β²‖² ≤ 2Δ''. For it
 |‖α‖²−‖β‖²| ≤ ∫||α²|−|β²|| ≤ ‖α²−β²‖ ≤ (2Δ'')^{1/2}.
If Δ'' ≤ 1/32, this is ≤ 1/4 and hence ‖α‖², ‖β‖² ≥ 1/4.

*Step 4 (normalization and limit).* Put α' = α/‖α‖, β' = β/‖β‖. Then
 α'²−β'² = (α²−β²)/‖α‖² + β²(‖β‖²−‖α‖²)/(‖α‖²‖β‖²).
By (L), ‖β²‖ = ‖β‖_4² ≤ (1+R)^{1/2}‖β‖². Hence
 (6) κ(R) ≤ ‖α'²−β'²‖ ≤ (1+(1+R)^{1/2})‖α²−β²‖/‖α‖² ≤ 4(1+(1+R)^{1/2})(2Δ'')^{1/2} whenever Δ'' ≤ 1/32, N > 32.
First keep m' fixed and let ε → 0, N → ∞ along the bad families: Δ → 1−2m', Δ' → 2(1−2m'), Δ'' → 8(1−2m')^{1/2}. Then let m' → 1/2: the right side of (6) tends to 0. So κ(R) = 0. ∎(b)

**(c)** By (a) and (b), c(R) > 0 ⇔ κ(R) > 0. By (D), c(R) > 0 ⇔ there is m_0 < 1/2 with sup{C(E,Λ_1∪Λ_2) : Λ_1, Λ_2 ∈ 𝒵_R disjoint, μ(E) ≥ m_0} < ∞. So the last sentence of S2 follows. ∎

*Remark.* The passage from L¹ to L² in (b) is not automatic for a single pair α, β (a set in 𝒵_R is only a Λ(4)-set, so |α|⁴ need not be uniformly integrable). The Gaussian average over N → ∞ orthonormal functions repairs this: the variances |G_i|² converge to constants in L², so |α|⁴ and |β|⁴ are uniformly integrable on Ω×𝕋.

## S1 (Proposition 14): proof from (C)
**Constants.** f = ⌈5/(2δ)⌉, T = 8f², p_0(δ) = 3. Let Φ(R,T,T',t) be the bound of (C); F_δ(t) = max{1, Φ(T+1,T,1,t)}.

**Step 1 (from ℤ to 𝔽_p³).** φ(x,y,z) = x+2py+4p²z. If d, d' ∈ ℤ³ have all coordinates in [−(p−1),p−1] and φ(d) = φ(d'), then d = d': for (u,v,w) = d−d' we have |u|,|v|,|w| ≤ 2p−2 < 2p and u = −2p(v+2pw), so u = 0, then v = −2pw = 0, w = 0. So φ is injective on {0,…,p−1}³, and for A, B ⊂ {0,…,p−1}³ the number of representations of an integer r as φ(a)−φ(b), a ∈ A, b ∈ B, is at most the number of solutions of a−b ≡ d (mod p) for one vector d; r ≠ 0 implies d ≢ 0. So it is enough to count representations in 𝔽_p³.

**Step 2 (algebra).** Let V_c⁺ = V_c, V_c⁻ = U_c; the points of V_c^σ are (σs,cs,cs²) (s ≠ 0 if σ = −). Let n(r) be the number of (v,v') ∈ V_c^σ×V_{c'}^τ with v−v' = r = (x,y,z), i.e. σs−τs' = x, cs−c's' = y, cs²−c's'² = z. The two linear equations have determinant τc−σc'.
 (i) *c ≠ c': n(r) ≤ 2.* If σ = τ the determinant is ±(c−c') ≠ 0. If σ ≠ τ it is ∓(c+c'), which vanishes only for c' = −c. If it is not 0, then n(r) ≤ 1. If c' = −c and σ ≠ τ, the equations say s+s' = σx, y = σcx, s²+s'² = z/c; so s is a root of 2s²−2σxs+x²−z/c, a polynomial of degree 2 (p is odd), and n(r) ≤ 2.
 (ii) *c = c', σ = τ, r ≠ 0: n(r) ≤ 1, and n(r) = 1 only if x ≠ 0 and c = σy/x.* Here s−s' = σx, y = σcx, z = c(s−s')(s+s'). If x = 0, then s = s' and r = 0. So x ≠ 0, c = σy/x, and s−s', s+s' are determined; p is odd.
 (iii) *c = c', σ ≠ τ: n(r) ≤ 1 for all r*, since the determinant is ∓2c ≠ 0.

**Step 3 (random shifts).** Let I = {c_1,…,c_N}. For r ∈ 𝔽_p³ and (σ,τ) ∈ {(+,+),(−,−),(+,−)} let 𝒢_r^{στ} be the graph on I in which {c,c'}, c ≠ c', is an edge if r ∈ (h_c+V_c^σ)−(h_{c'}+V_{c'}^τ) or r ∈ (h_{c'}+V_{c'}^σ)−(h_c+V_c^τ).
*Forests.* A graph with e ≥ 2f² edges and v non-isolated vertices has e < v²/2, so v > 2f, and it contains a forest with at least v/2 > f edges (spanning trees of the components, each with ≥ 2 vertices); so it contains a forest with exactly f edges.
*One forest.* Let F be a forest on I with f edges, r and (σ,τ) fixed. The map (h_c)_{c∈I} ↦ (h_c−h_{c'})_{{c,c'}∈F} (one orientation for each edge) is a surjective homomorphism (𝔽_p³)^I → (𝔽_p³)^F, because F has no cycles; so the f differences are independent and uniform in 𝔽_p³. The edge {c,c'} is in 𝒢_r^{στ} only if h_c−h_{c'} lies in a union of two sets with at most p² elements each (translates of ∓(V_c^σ−V_{c'}^τ), ±(V_{c'}^σ−V_c^τ)). So P(F ⊂ 𝒢_r^{στ}) ≤ (2/p)^f.
*Union bound.* There are at most (N²/2)^f forests with f edges and 3p³ choices of (r,σ,τ). As N² ≤ p^{1−2δ} and 2δf ≥ 5,
 P(some 𝒢_r^{στ} has ≥ 2f² edges) ≤ 3p³(N²/2)^f(2/p)^f ≤ 3p^{3−2δf} ≤ 3p^{−2} ≤ 1/p.
Outside this event every r and (σ,τ) has fewer than 2f² edges, i.e. fewer than 4f² ordered pairs (c,c'), c ≠ c', and by (i)
 (7) for every r and (σ,τ) there are at most 8f² = T solutions of r = a−b with a ∈ h_c+V_c^σ, b ∈ h_{c'}+V_{c'}^τ, c ≠ c' (all pairs c ≠ c' together).

**Step 4 (conclusion).** Work outside the exceptional event (probability ≤ 1/p). With the order c_1,…,c_N of I put
 A_c = (h_c+V_c)∖∪_{c' before c}(h_{c'}+V_{c'}), B_c = (h_c+U_c)∖(Λ_1∪∪_{c' before c}(h_{c'}+U_{c'})).
Then Λ_1 = ⊔_cA_c, Λ_2 = ⊔_cB_c, and Λ_1∩Λ_2 = ∅. By Step 1 all counts below may be made in 𝔽_p³.
 – *Λ_1 ∈ 𝒵_{T+1}.* Let r ≠ 0. Representations r = a−a' with a ∈ A_c, a' ∈ A_{c'}, c ≠ c': at most T by (7). With c = c': by (ii) only the single class c = y/x can occur, and it gives at most one. Total ≤ T+1. The same proof (with c = −y/x) gives Λ_2 ∈ 𝒵_{T+1}.
 – *Pairs.* r = a−b with a ∈ A_c, b ∈ B_{c'}, c ≠ c': at most T by (7) for (σ,τ) = (+,−). With a ∈ A_c, b ∈ B_c for one single c: at most 1 =: T' by (iii).
So (C) applies with (T+1, T, 1) in place of (R, T, T') and gives C(E,Λ_1∪Λ_2) ≤ Φ(T+1,T,1,μ(E)) ≤ F_δ(μ(E)). The counts do not involve E, hence this holds for all measurable E with μ(E) > 0 at the same time. T, F_δ depend only on δ. ∎

*Remark.* (α) For c' = −c one has V_c−U_{−c} ⊂ {y = cx}, and r can have two representations; this costs only the factor 2 in T. (β) For a single class V_c−U_c ⊂ {(u,v,uv) : u,v ∈ 𝔽_p}, and only the p points with t = 0 are missing; this set is the same for all c up to these points, so r can have up to N representations inside the classes together; this is why T' has to be counted for each single c. Λ_1 and Λ_2 are not covered by a bound for all representations r = a−b.

## Appendix A: independent proof of the known fact (F) (not requested; the verdicts do not need it)
(F) carries the whole weight of S3 and S4, so I tried to prove it. Let Λ, γ_l, S ∈ 𝒢, B ∈ 𝒵_R be as in (F). (The disjointness of S and B is not used.) Notation: 𝐚(λ) = N^{-1/2}(γ̂_l(λ))_l ∈ ℂ^N, so ρ(λ,λ') = ⟨𝐚(λ),𝐚(λ')⟩; S_k = {a ∈ S : a−k ∈ B}; τ ∈ (0,1]; K = {k : S_k ≠ ∅, ρ(S_k) < τ} (finite); c_k = Σ_{a∈S_k}ρ(a,a−k). To estimate: Σ_{k∈K}|c_k|². Since Nρ is an orthogonal projection,
 (A1) |ρ(λ,λ')| ≤ (ρ_λρ_λ')^{1/2} ≤ 1/N, Σ_{λ'}|ρ(λ,λ')|² = ρ_λ/N, Σ_{λ,λ'}|ρ(λ,λ')|² = 1/N, and Σ_{a∈V}𝐚(a)𝐚(a)* ≤ N^{-1}·Id for V ⊂ Λ.

**A.1 Duality.** On ℓ²(B;ℂ^N) let v_k(b) = 𝐚(b+k) if b+k ∈ S, v_k(b) = 0 otherwise (k ∈ K), and w(b) = 𝐚(b). Then ‖w‖² = ρ(B) ≤ 1, ⟨v_k,w⟩ = c_k, and with the positive operator T = Σ_{k∈K}v_kv_k*
 Σ_{k∈K}|c_k|² = ⟨Tw,w⟩ ≤ ‖T‖.

**A.2 Block structure.** T has the N×N blocks T(b,b') = Σ_{k∈K; b+k,b'+k∈S}𝐚(b+k)𝐚(b'+k)*. By (A1), 0 ≤ T(b,b) ≤ N^{-1}·Id. Let Υ be T without its diagonal blocks. Then Υ ≥ −N^{-1}·Id, and ‖T‖ ≤ λ+N^{-1}, where λ ≥ 0 is the largest eigenvalue of Υ (tr Υ = 0).
For b ≠ b' at most R integers k have b+k, b'+k ∈ S (S ∈ 𝒵_R); a pair a ≠ a' in S is (b+k,b'+k) for at most R triples (b,b',k) (B ∈ 𝒵_R). So ‖Υ‖²_HS ≤ R·R·Σ_{a≠a'}ρ_aρ_{a'} ≤ R². The negative eigenvalues are ≥ −1/N, hence
 (A2) λ³ ≤ tr Υ³+N^{-1}‖Υ‖²_HS ≤ tr Υ³+R²/N.

**A.3 Expansion.** tr Υ³ is the sum of ρ(p_1,p_3')ρ(p_2,p_1')ρ(p_3,p_2') over all pairwise different b_1,b_2,b_3 ∈ B and k_1,k_2,k_3 ∈ K for which the six elements
 p_1 = b_1+k_1, p_1' = b_2+k_1; p_2 = b_2+k_2, p_2' = b_3+k_2; p_3 = b_3+k_3, p_3' = b_1+k_3
are in S. Note p_i ≠ p_i', p_i, p_i' ∈ S_{k_i}, and p_1+p_2+p_3 = p_1'+p_2'+p_3'.
 – *k_1 = k_2 = k_3 = k.* The term is ρ_{p_1}ρ_{p_2}ρ_{p_3} with different p_i ∈ S_k. For p_1 ≠ p_2 at most R integers k have p_1, p_2 ∈ S_k, and ρ(S_k) < τ. Sum ≤ Rτ.
 – *Exactly two k_i equal,* say k_1 = k_3 = k ≠ k_2 (the other cases are cyclic shifts). The term is ρ_{p_1}|ρ(p_2,p_1')||ρ(p_3,p_2')| ≤ ½ρ_{p_1}(|ρ(p_2,p_1')|²+|ρ(p_3,p_2')|²) with p_1, p_1', p_3 ∈ S_k different. First part: for p_1 ≠ p_1' at most R values of k; for given k, k_2 at most R values of b_3 (b_3+k, b_3+k_2 ∈ S); Σ_{k_2}|ρ(p_1'+k_2−k,p_1')|² ≤ ρ_{p_1'}/N. So it is ≤ R²/(2N); the second part is the same with p_3 in place of p_1'. The three cases together: ≤ 3R²/N.
 – *k_1,k_2,k_3 pairwise different.* Then p_1 ≠ p_3', p_2 ≠ p_1', p_3 ≠ p_2'. The six elements determine b_1−b_2 = p_1−p_1' ≠ 0, so (b_1,b_2) has at most R values, and then all k_i and b_3 are determined. Sum ≤ R𝒩, where
 (A3) 𝒩 = Σ*|ρ(p_1,p_3')||ρ(p_2,p_1')||ρ(p_3,p_2')| over p_i,p_i' ∈ S, p_1+p_2+p_3 = p_1'+p_2'+p_3', p_i ≠ p_i', p_1 ≠ p_3', p_2 ≠ p_1', p_3 ≠ p_2'.
With (A2): (A4) Σ_{k∈K}|c_k|² ≤ 1/N+(Rτ+4R²/N+R𝒩)^{1/3}.

**A.4 Class (i): S ∈ 𝒵_R is a Λ(q)-set with constant C, q > 6.** Put u_a = ρ_a^{1/2}, t(a,a') = |ρ(a,a')|/(u_au_{a'}) ∈ [0,1] (0 if u_au_{a'} = 0) and σ(a,a') = u_au_{a'}t(a,a')² for a, a' ∈ S. In every term of (A3) each of the six elements occurs once in the product, so by Cauchy–Schwarz with the weights Π = Πu_{p_i}u_{p_i'}
 𝒩 ≤ (Σ*Π)^{1/2}(Σ*σ(p_1,p_3')σ(p_2,p_1')σ(p_3,p_2'))^{1/2}.
 – Σ*Π ≤ ∫|Σ_{a∈S}u_ae_a|⁶dμ ≤ C⁶(Σu_a²)³ ≤ C⁶, because q > 6.
 – σ ≥ 0 entrywise, and σ is positive semidefinite: |ρ(a,a')|² is the entrywise product of ρ and its conjugate (Schur), and σ = |ρ|² multiplied by u_a^{-1}u_{a'}^{-1}. Its trace is Σ_{a∈S}ρ_a ≤ 1. So σ = Σ_jβ_jx_jx_j*, β_j ≥ 0, Σβ_j ≤ 1, |x_j| = 1. With f_j = Σ_ax_j(a)e_a we get Σ_{a,a'}σ(a,a')e_{a−a'} = Σ_jβ_j|f_j|², a function with L^{q/2}-norm ≤ Σβ_j‖f_j‖_q² ≤ C².
 – Let Φ = Σ_{a≠a'}σ(a,a')e_{a−a'} (real). The second sum is ≤ ∫Φ³dμ ≤ ‖Φ‖_3³ (terms ≥ 0; only the conditions p_i ≠ p_i' were dropped). ‖Φ‖_{q/2} ≤ C²+1, and ‖Φ‖_2² ≤ RΣ_{a≠a'}σ(a,a')² ≤ RΣ|ρ(a,a')|² ≤ R/N. As 2 < 3 < q/2, Hölder gives ‖Φ‖_3 ≤ (R/N)^{θ/2}(C²+1)^{1−θ}, θ = 2(q−6)/(3(q−4)) > 0.
So 𝒩 ≤ C³(C²+1)^{3(1−θ)/2}(R/N)^{3θ/4} → 0 as N → ∞.

**A.5 Class (ii): S is a B_2-set with the bound H.** Split Σ*.
 – {p_1,p_2,p_3}∩{p_1',p_2',p_3'} = ∅: use |ρ(p_3,p_2')| ≤ 1/N and 2xy ≤ x²+y². For fixed p_1 ≠ p_3' (and for fixed p_2 ≠ p_1') there are at most H such relations. So this part is ≤ (1/N)·H·Σ|ρ|² = H/N².
 – Otherwise some p_i = p_j'. By the conditions in (A3) only p_1 = p_2', p_2 = p_3', p_3 = p_1' are possible. If p_1 = p_2', then p_2+p_3 = p_1'+p_3' and p_3 ≠ p_3', so p_3 = p_1' and p_2 = p_3' (B_2); by symmetry always all three hold. This part is ≤ Σ|ρ(p_1,p_2)ρ(p_2,p_3)ρ(p_3,p_1)| ≤ (Σ|ρ|²)^{3/2} = N^{-3/2}.
So 𝒩 ≤ H/N²+N^{-3/2}.

**A.6 End.** Let 𝒩_N be the bound of A.4 or A.5 (the larger one); it depends only on N, R, q, C, H and decreases to 0. For η > 0 take τ(η) = min{1, η³/(16R)} and N(η) with 1/N ≤ η/2 and 4R²/N+R𝒩_N ≤ η³/16 for N ≥ N(η). Then (A4) gives Σ_{k∈K}|c_k|² ≤ η/2+(η³/8)^{1/3} = η. This is (F). ∎

*Remark.* q > 6 is used only for the L³-convergence Φ → 0 in A.4. A numerical test (small random and structured examples in ℤ and in 𝔽_p³) confirmed the expansion of tr Υ³, the three bounds of A.3 and the Cauchy–Schwarz step of A.4.
(If the H relations in (ii) are counted up to the order of x,y and of z,w, replace H by 4H; nothing changes.)

## Appendix B: (L), (D) and (C) follow from (K1) (not requested)
**(L).** For g with spectrum in Λ ∈ 𝒵_R: ‖g‖_4⁴ = Σ_r|Σ_{a−b=r}ĝ(a)conj ĝ(b)|² ≤ ‖g‖⁴+RΣ_{a≠b}|ĝ(a)|²|ĝ(b)|² ≤ (1+R)‖g‖⁴.

**(D).** (⇐) Let the supremum for some m_0 < 1/2 be C_0 < ∞, and let α, β, w be as in the definition of c(R). One of the sets {w = 1}, {w = −1} has measure ≥ 1/2. If it is {w = 1} =: E, then f = α−β ∈ L²_{Λ_1∪Λ_2} has ‖f‖² = 2 and ∫_E|f|² ≤ ‖α−wβ‖², so ‖α−wβ‖² ≥ 2/C_0. In the other case take f = α+β. So c(R)² ≥ 2/C_0 > 0. (⇒) If the supremum is infinite for every m_0 < 1/2, then the proof of S2(b), which from this point on uses only (K1) and (L), gives κ(R) = 0, and c(R) = 0 by S2(a).

**(C).** *Single sets.* For finite Λ ∈ 𝒵_{R'} and N orthonormal functions, 0.3 gives ϱ = 1+v, ‖v‖ ≤ (R'/N)^{1/2}, so ∫_Eϱ ≥ m−(R'/N)^{1/2} ≥ m/2 if μ(E) ≥ m, N ≥ 4R'/m². By (K1) with J = 1 the family 𝒵_{R'} is uniform; let C_{R'}(m) be its bound.
*Classes.* Let R, T, T' be fixed and let 𝓛 be the family of all sets Λ_1∪Λ_2 as in (C) with these constants. It is closed under subsets, and its members are unions of two sets from 𝒵_R. Let Λ ∈ 𝓛 be finite, D_c = A_c∪B_c, μ(E) ≥ m. The representations r = d−d' in one D_c are of the forms a−a', b−b', a−b, b−a, so D_c ∈ 𝒵_{R'} with R' = 2R+2T'. In the same way every r ≠ 0 has at most 2R+2T representations d−d' with d ∈ D_c, d' ∈ D_{c'}, c ≠ c'; r = 0 has none. With G = Σ_cG_{D_c} and Cauchy–Schwarz as in 0.3
 ∫_Eϱ dμ ≥ Σ_c∫_E|G_{D_c}|²dμ−((2R+2T)/N)^{1/2} ≥ C_{R'}(m)^{-1}Σ_cρ(D_c)−((2R+2T)/N)^{1/2},
because ∫_E|G_{D_c}|² = N^{-1}Σ_l∫_E|P_{D_c}γ_l|² ≥ C_{R'}(m)^{-1}ρ(D_c). As Σ_cρ(D_c) = 1, the right side is ≥ 1/(2C_{R'}(m)) for N ≥ 4(2R+2T)C_{R'}(m)². (K1) with J = 2 gives a bound that depends only on R, T, T', m. ∎

**Consequence.** With the appendices, S1–S4 depend only on the two facts (K1) and (T). (T) follows from Nazarov's form of Turán's lemma (F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, Algebra i Analiz 5 (1993), no. 4, 3–66; English: St. Petersburg Math. J. 5 (1994), no. 4, 663–717): for a trigonometric polynomial u with n frequencies, sup_𝕋|u| ≤ (A/μ(E'))^{n−1}sup_{E'}|u|, A absolute. Apply it with n = J+1 and E' = {x ∈ E : |u| ≤ (2/m)∫_E|u|dμ}; μ(E') ≥ m/2 by Chebyshev.

## Appendix C: independent proof of (K1) from the Turán–Nazarov lemma (not requested; method of Nazarov, loc. cit.)
Let 𝓛 be closed under subsets, each member a union of J sets from 𝒵_R. D(m) = sup{C(E,Λ) : Λ ∈ 𝓛 finite, μ(E) ≥ m}. Infinite Λ give the same supremum (approximate f ∈ L²_Λ by partial sums).

**Proposition.** Let 0 < m' < m < 1, N ∈ ℕ, ε > 0 and suppose (★): ∫_{E'}ϱ ≥ ε for all finite Λ ∈ 𝓛, μ(E') ≥ m', γ_1,…,γ_N ∈ L²_Λ orthonormal. Then D(m) is finite, with a bound depending only on J, R, m, m', N, ε.

*This gives (K1).* First part: use m' = m/2. Bad families: if D(m) = ∞ and m' < m, then (★) fails for all N, ε; so for all N, ε there are finite Λ ∈ 𝓛, orthonormal γ_1,…,γ_N ∈ L²_Λ and E' with μ(E') ≥ m', ∫_{E'}ϱ < ε, and E' may be replaced by a subset of measure m'. (𝓛 = all unions of two disjoint sets from 𝒵_R.)

**C.1 Large sets.** For Λ ∈ 𝓛, f ∈ L²_Λ: ‖f‖_4 ≤ (1+R)^{1/4}J^{1/2}‖f‖ by (L). With δ_0 = 1/(4J²(1+R)) and μ(E^c) ≤ δ_0: ∫_{E^c}|f|² ≤ δ_0^{1/2}‖f‖_4² ≤ ½‖f‖². So D(m_1) ≤ 2 for m_1 ≥ 1−δ_0.

**C.2 Constants.** If N = 1, D(m) ≤ 1/ε. Let n = N−1 ≥ 1, ν = min{m−m', mδ_0}, C_1 = 8n²/ν, β = ν/(8n), ν'' = ν²/(32n²), X = (2A/β)^{2n} (A ≥ 1 from Nazarov's lemma). *Claim:* for m ≤ m_1 < 1−δ_0, D(m_1) is bounded by a finite function of D(m_1+ν''), n, ε, ν. As D = O(1) near 1 (C.1), at most 1/ν''+1 steps give the Proposition.
Let Λ ∈ 𝓛 be finite, μ(E) = m_2 ≥ m_1, f ∈ L²_Λ, ‖f‖ = 1, κ² = ∫_E|f|². By C.1 we may assume m_2 < 1−δ_0. We show κ ≥ κ_0 > 0 with κ_0 depending on the allowed quantities only.

**C.3 The scale t_0.** Let E_t = ∩_{k=0}^n(E−kt); t ↦ μ(E_t) is continuous, μ(E_0) = m_2. As ∫_0^1μ(E∩(E−t))dt = m_2², some t has μ(E_t) ≤ m_2²= m_2−m_2(1−m_2) ≤ m_2−ν. Let t_0 ∈ (0,1] be the smallest t with μ(E_t) ≤ m_2−ν. So μ(E_{t_0}) = m_2−ν and μ(E_t) ≥ m_2−ν ≥ m' for 0 ≤ t ≤ t_0.

**C.4 Small shifts are dependent.** Let 0 < t ≤ t_0, f_k = f(·+kt) ∈ L²_Λ, 0 ≤ k ≤ n. Then ∫_{E_t}|f_k|² ≤ κ². Let s be the smallest eigenvalue of the Gram matrix 𝒢 = (⟨f_j,f_k⟩). If s > 0, orthonormalize by 𝒢^{-1/2}: the N new functions have ∫_{E_t}ϱ ≤ s^{-1}N^{-1}Σ_k∫_{E_t}|f_k|² ≤ κ²/s, so s ≤ κ²/ε by (★). Hence in all cases there is a polynomial P_t(z) = Σ_{k≤n}a_kz^k, Σ|a_k|² = 1, with
 (C1) Σ_λ|f̂(λ)|²|P_t(e^{2πiλt})|² = ‖Σa_kf_k‖² ≤ s_0 := κ²/ε for every t ∈ (0,t_0].

**C.5 Zeros.** *If θ_0,…,θ_n are real with |P_t(e^{2πiθ_i})| < (δ/3)^n, 0 < δ ≤ 1, then ‖θ_i−θ_j‖ < δ for some i < j* (‖·‖ = distance to ℤ). Let z_1,…,z_d, d ≤ n, be the zeros of P_t and z* a point of the unit circle with |P_t(z*)| = max ≥ 1. If |z| = 1 and |z−z_l| ≥ δ for all l, then |P_t(z)| ≥ |P_t(z)/P_t(z*)| = Π|z−z_l|/|z*−z_l| ≥ Π|z−z_l|/(2+|z−z_l|) ≥ (δ/3)^n. So each e^{2πiθ_i} is at distance < δ from a zero; two of them, i < j, from the same zero; then 4‖θ_i−θ_j‖ ≤ |e^{2πiθ_i}−e^{2πiθ_j}| < 2δ.

**C.6 The frequencies cluster at the scale 1/t_0.** Let κ be so small that δ := 3s_0^{1/(4n)} ≤ 1; then (δ/3)^{2n} = s_0^{1/2}. Put L = δ^{1/2}/t_0. Let ν_f = Σ|f̂(λ)|²δ_λ (a probability measure), λ_0,…,λ_n independent with law ν_f, t uniform in (0,t_0] and independent of them. By (C1) and Chebyshev, for each t all |P_t(e^{2πiλ_it})|² < s_0^{1/2} with probability ≥ 1−(n+1)s_0^{1/2}; then ‖(λ_i−λ_j)t‖ < δ for some i < j by C.5. For an integer d with Y := |d|t_0 ≥ δ^{1/2}, P(‖dt‖ < δ) ≤ (δ+2δ(Y+δ))/Y ≤ 5δ^{1/2}. Hence
 P(|λ_i−λ_j| ≥ L for all i < j) ≤ δ_1 := (n+1)s_0^{1/2}+5n²δ^{1/2}.
Put η = δ_1^{1/n}. *There are r ≤ n points x_1,…,x_r with ν_f(∪_i(x_i−L,x_i+L)) ≥ 1−η.* Otherwise, given λ_0,…,λ_{i−1} (i ≤ n), λ_i avoids ∪_{j<i}(λ_j−L,λ_j+L) with probability > η, and the probability on the left would be > η^n = δ_1.
So f = f_1+…+f_r+f_*, where the f_i are orthogonal, f_i = P_{Λ^i}f, Λ^i ⊂ (x_i−L,x_i+L), and ‖f_*‖² ≤ η.

**C.7 Local exponential sums.** Let M = ⌈1/(C_1t_0)⌉ and let 𝓘 be the partition of [0,1) into M intervals of length 1/M ≤ C_1t_0. Write f_i = e_{x_i}p_i; p_i has its spectrum in (−L,L), so ‖p_i'‖ ≤ 2πL‖f_i‖. Let q_{i,I} be the mean of p_i over I. By Poincaré (constant |I|²/π²), Σ_I∫_I|p_i−q_{i,I}|² ≤ 4|I|²L²‖f_i‖² ≤ 4C_1²δ‖f_i‖². Put g = g_I := Σ_{i≤r}q_{i,I}e_{x_i} on I. Then ‖f−g‖ ≤ η^{1/2}+2C_1δ^{1/2}n^{1/2}, so
 ‖f−g‖² ≤ ω(κ) := 2η+8C_1²nδ. For fixed n, ε, ν, ω(κ) is increasing in κ and ω(κ) → 0 as κ → 0.

**C.8 Spreading.** Call I ∈ 𝓘 dense if μ(E∩I) ≥ β|I|. For dense I let E' = {x ∈ E∩I : |g_I|² ≤ 2μ(E∩I)^{-1}∫_{E∩I}|g_I|²}; μ(E') ≥ β|I|/2. Nazarov's lemma on the interval I (at most n real frequencies) gives sup_I|g_I| ≤ (2A/β)^{n−1}sup_{E'}|g_I|, hence ∫_I|g_I|² ≤ (2A/β)^{2n−2}(2/β)∫_{E∩I}|g_I|² ≤ X∫_{E∩I}|g_I|². Let Ẽ = E∪∪{I : I dense}. Then
 (C2) ∫_Ẽ|f|² ≤ κ²+2ω+2X∫_E|g|² ≤ κ²+2ω+2X(2κ²+2ω) ≤ 6X(κ²+ω(κ)).
*Gain of measure.* E∖E_{t_0} = ∪_{k=1}^n(E∖(E−kt_0)) has measure ν, so μ(E∖(E−kt_0)) ≥ ν/n for some k ∈ {1,…,n}. Let 𝓜_0 be the set of I with β ≤ μ(E∩I)/|I| ≤ 1−β, M_0 the measure of its union, and Ê the union of the I with μ(E∩I) > (1−β)|I|. Then μ(E△Ê) ≤ β+M_0. If M = 1, then Ê is ∅ or 𝕋; if M ≥ 2, then M ≤ 2/(C_1t_0), and μ(Ê∖(Ê−kt_0)) ≤ Mkt_0 ≤ 2n/C_1. So
 ν/n ≤ μ(Ê∖(Ê−kt_0))+2μ(E△Ê) ≤ 2n/C_1+2β+2M_0 = ν/(4n)+ν/(4n)+2M_0, i.e. M_0 ≥ ν/(4n).
The intervals in 𝓜_0 are dense, and each contains at least β|I| of Ẽ∖E. So μ(Ẽ) ≥ m_2+βM_0 ≥ m_2+ν²/(32n²) ≥ m_1+ν''.

**C.9 End.** 1 = ‖f‖² ≤ D(m_1+ν'')∫_Ẽ|f|² ≤ 6X·D(m_1+ν'')(κ²+ω(κ)). If D(m_1+ν'') < ∞, this fails for κ < κ_0, where κ_0 > 0 depends only on D(m_1+ν''), n, ε, ν (κ_0² ≤ 3^{−4n}ε is included, so that δ ≤ 1). So κ ≥ κ_0 and D(m_1) ≤ max{2, κ_0^{−2}}. ∎

**Consequence.** With the Appendices A–C, S1–S4 depend on no unproved project fact; the only quoted theorem is Nazarov's form of Turán's lemma (real frequencies, on an interval; it contains (T)).
