Curated by Paata Ivanisvili

# N233: polynomials with few terms and random sparse spectrum — reduction to a deterministic small-ball statement, and the bound for large sets (constructor A)

Problem: N233 (Nazarov's list, problem 5). Started 10:32 PT, this version 12:09 PT, Tuesday 22 December 2026.
Files: `SKETCH.md`, `blind_statements_A.md`, `blind_hints_A.md`, this file.

**Status: PARTIAL.** For polynomials with few terms (at most (log n)^{1/3}, respectively c(log n/log log n)^{1/2}) the question is reduced exactly, up to one exceptional value of p, to a deterministic statement (D_β) about Laurent polynomials on tori (Theorem 4, Corollary 5): there is a number β* ∈ [0, 1/2], defined without probability, such that the sparse form of the question holds for p < 1 − β* and Nazarov's question has a negative answer for p > 1 − β*. In particular a positive answer to N233 for a single p ∈ (1/2, 1) would imply a uniform small-ball bound for all Laurent polynomials whose exponents form a union of two linearly independent sets, which is a torus form of Nazarov's union question (N132) for two Sidon sets. Unconditionally we prove the desired inequality for polynomials with few terms and all sets E with μ(E) > 1 − 1/k(p), k(p) = ⌊1/(1−p)⌋ + 1 (Theorem 3). **Not claimed:** (D_β) for any β ≤ 1/2, hence not the sparse form of the question for any p > 1/2; anything for polynomials with more than about (log n)^{1/2} terms (except Theorem 4(b)); step 5 of the outline.

---

## Claims

Notation. T = R/Z with Lebesgue measure μ, e(y) = e^{2πiy}, ‖·‖ the norm of L²(T). For Λ ⊂ Z: R(Λ) = sup_{r≠0} #{(λ,λ')∈Λ²: λ−λ'=r}; C(E,Λ) is the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|²dμ for f with spectrum in Λ (μ(E) > 0). 0 < p < 1, N = ⌊n^p⌋, δ = N/n ≤ n^{p−1}, A_n is a uniformly random N-element subset of {1,…,n}. The number of terms of a trigonometric polynomial is the size of its spectrum. Haar is the normalized Haar measure on T^t.

For finite S ⊂ Z∖{0}: Λ(S) = {κ ∈ Z^S : Σκ_a a = 0}, ‖κ‖₁ = Σ|κ_a|, W_L(S) = span_Q{κ ∈ Λ(S): ‖κ‖₁ ≤ L} ⊂ Q^S, and for S' ⊂ S (Q^{S'} = vectors supported in S') r_L^S(S') = |S'| − dim_Q(W_L(S) ∩ Q^{S'}).

For β ∈ (0,1]: 𝒞_β = all (t, M), t ∈ N, M ⊂ Z^t finite, nonempty, with rank_Q(Y) ≥ β|Y| for all Y ⊂ M. Q_c(y) = Σ_{v∈M}c_v e(⟨v,y⟩) (y ∈ T^t, 0 ≠ c ∈ C^M). ω_β(η) = sup Haar{y ∈ T^t: |Q_c(y)| ≤ η‖c‖₂}, the supremum over all (t,M) ∈ 𝒞_β and c. **(D_β):** ω_β(η) → 0 as η → 0+. β* = inf{β ∈ (0,1]: (D_β) holds}. ω_β is nondecreasing in η; 𝒞_β decreases when β increases, so (D_β) ⟹ (D_{β'}) for β' ≥ β.

> **Theorem 1.** Let 0 < α < 1 − p, γ = 1 − p − α, and let s ≥ 2, L ≥ 1 be integers with s² log(3sL) ≤ (γ/2) log n. With probability ≥ 1 − 6n^{−γ}: r_L^S(S') ≥ α|S'| for all S' ⊂ S ⊂ A_n with 1 ≤ |S| ≤ s (1.1). When (1.1) holds for S, S is a union of k = ⌈1/α⌉ sets X_j with W_L(S) ∩ Q^{X_j} = {0}; if L ≥ 4, then R(X_j) ≤ 1.
>
> **Proposition 2.** Let 0 < ε < 1 − p, L ∈ N. With probability ≥ 1 − 6n^{−ε}, every S' ⊂ A_n with 2 ≤ |S'| ≤ (n^{ε/(2L)} − 1)/2 satisfies dim W_L(S') ≤ (p+ε)|S'|.
>
> **Theorem 3.** Let k = ⌊1/(1−p)⌋ + 1, γ = 1 − p − 1/k > 0, s_n = ⌊(γ^{1/2}/2)(log n/log log n)^{1/2}⌋. For n ≥ n₀(p), with probability ≥ 1 − 6n^{−γ}: every S ⊂ A_n with |S| ≤ s_n is a union of k sets with R ≤ 1; hence C(E,S) ≤ M_k(μ(E)) for all E with μ(E) > 1 − 1/k, where M_k(m) = exp{A k²σ^{−5}log(2k/σ)}, σ = m − 1 + 1/k, A absolute; and for 0 < ε < 1/k there is δ(k,ε) > 0 with μ{|P| < δ‖P‖} < 1 − 1/k + ε for every P ≠ 0 with spectrum in such an S.
>
> **Theorem 4.** (a) If (D_α) holds for some α ∈ (0, 1−p), there are F: (0,1] → (0,∞), γ > 0, n₀ such that for n ≥ n₀, with probability ≥ 1 − 6n^{−γ}, ∫_E|P|²dμ ≥ F(μ(E))‖P‖² for all P with spectrum in A_n and at most ⌊(log n)^{1/3}⌋ terms and all measurable E with μ(E) > 0.
> (b) If (D_β) fails for some β ∈ (1−p, 1], there is m₁ > 0 such that for every η > 0 there is K(η) with: with probability → 1 there is P ≠ 0 with spectrum in A_n, at most K(η) terms and μ{|P| < η‖P‖} ≥ m₁. Consequently for every F: (0,1] → (0,∞) and every s_n → ∞, with probability → 1 the inequality ∫_E|P|² ≥ F(μ(E))‖P‖² fails for some P with spectrum in A_n and at most s_n terms and some E with μ(E) > 0; N233 has a negative answer for this p.
> (c) (D_β) holds for every β ∈ (1/2, 1]; so β* ∈ [0, 1/2].
>
> **Corollary 5.** Let 𝒮(p) be the statement: there are F: (0,1] → (0,∞) and s_n → ∞ such that with probability → 1 the inequality ∫_E|P|² ≥ F(μ(E))‖P‖² holds for all P with spectrum in A_n and at most s_n terms and all E with μ(E) > 0. (i) 𝒮(p) holds if p < 1 − β* and fails if p > 1 − β*; in the second case N233 has a negative answer for p. (ii) If N233 has a positive answer, or 𝒮(p₀) holds, for one p₀ ∈ (1/2,1), then (D_{1/2}) holds: a small-ball bound, uniform in t, M and c, for all Laurent polynomials Q_c whose exponent set M is a union of two linearly independent sets.

**Ledger.**
| Claim | Tag |
|---|---|
| Lemmas 1.1, 1.2, Theorem 1, Proposition 2 | [proved] |
| Theorem 3 | [proved], uses `paper/zygmund-union-large-sets`, Theorem 1 and Corollary 2 (final) |
| Lemmas 3.1, 3.2 | [proved] |
| Theorem 4(a) | [proved] as an implication; the conclusion is [conditional on (D_α), α < 1−p] |
| Theorem 4(b), Corollary 5 | [proved] |
| Theorem 4(c) | [proved], uses Nazarov 1993, Theorem 3.6 |
| Remarks 5.1, 5.2 | [proved] |
| (D_β) for β ≤ 1/2; 𝒮(p) for some p > 1/2 | open, not claimed |
| Steps 2–4 of the outline as a proof of (D_α) | [failed], Section 6 |
| Theorem 1 for sets of size n^{o(1)} | not proved (only Proposition 2, which is weaker), Remark 1.3 |

---

## 1. Hereditary rank of small subsets (outline, step 1)

**Lemma 1.1 (heights).** Let S ⊂ Z∖{0}, 1 ≤ |S| ≤ s, L ≥ 1, S' ⊂ S, V = W_L(S) ∩ Q^{S'}. Then V has a basis of vectors in Z^{S'} with entries of absolute value at most H = sL^s.

*Proof.* The set {κ ∈ Λ(S): ‖κ‖₁ ≤ L} spans W = W_L(S), so it contains a basis R_1, …, R_D of W. D ≤ |S| − 1, because W lies in the kernel of the functional ℓ(κ) = Σκ_a a, which is not zero (0 ∉ S ≠ ∅). Every κ ∈ W has a unique representation κ = Σ_i y_i R_i, y ∈ Q^D, and κ ∈ V if and only if By = 0, where B = ((R_i)_a)_{a∈S∖S', i≤D}. So y ↦ Σy_iR_i is an isomorphism of ker B onto V. Every column of B has ℓ¹-norm at most L. Let ϱ = rank B. If ϱ = D, then V = 0. Let ϱ ≤ D − 1, and let I (rows) and J (columns), |I| = |J| = ϱ, be such that B_{I,J} is nonsingular (for ϱ = 0 both are empty and the determinant is 1). Then ker B = ker B_I. For j ∉ J let y^{(j)} ∈ Z^D have the entries y_j = det B_{I,J}, y_i = −det(B_{I,J} with column i replaced by B_{I,{j}}) for i ∈ J, and 0 otherwise. By Cramer's rule B_I y^{(j)} = 0. The D − ϱ vectors y^{(j)} are linearly independent, since the coordinate j ∉ J is nonzero only for y^{(j)}; so they form a basis of ker B. Their entries are zero or, up to sign, ϱ×ϱ minors of B, hence at most L^ϱ by Hadamard's inequality (Euclidean norms of the columns are at most their ℓ¹-norms). The vectors Σ_i y^{(j)}_iR_i form a basis of V, lie in Z^{S'}, and their entries are at most Σ_i|y^{(j)}_i||(R_i)_a| ≤ D L^{ϱ+1} ≤ (s−1)L^{s−1} ≤ H. ∎

**Lemma 1.2.** Let V ⊂ Q^σ be a subspace, dim V = v. At most n^{σ−v} points x ∈ {1,…,n}^σ satisfy ⟨κ,x⟩ = 0 for all κ ∈ V. More generally, an affine subspace of Q^σ of dimension σ − v contains at most (n₁)^{σ−v} points of Z^σ in a box whose sides contain at most n₁ integers.

*Proof.* The rows of a matrix form a basis of the direction space V^⊥ (dimension σ−v); σ−v of its columns are linearly independent, so the projection onto these coordinates is injective on V^⊥ and on every translate. ∎

**Proof of Theorem 1.** For distinct x_1,…,x_σ ∈ {1,…,n}, P({x_i} ⊂ A_n) = Π_{i<σ}(N−i)/(n−i) ≤ δ^σ (and it is 0 if σ > N).

Suppose (1.1) fails for some S' ⊂ S ⊂ A_n, |S| ≤ s. Put σ = |S'|, V = W_L(S) ∩ Q^{S'}, v = dim V > (1−α)σ. Since V ⊂ ker ℓ and ℓ ≠ 0 on Q^{S'} (the elements of S' are positive), v ≤ σ − 1, so σ ≥ 2. Enumerate S' = {x_1,…,x_σ}; then V becomes a subspace of Q^σ, it has a basis of v vectors in ([−H,H]∩Z)^σ (Lemma 1.1), and ⟨κ, x⟩ = 0 for κ ∈ V. There are at most (2H+1)^{σv} such subspaces, for each at most n^{σ−v} tuples x (Lemma 1.2), and each tuple of distinct numbers is contained in A_n with probability at most δ^σ. Hence

 P((1.1) fails) ≤ Σ_{σ=2}^{s} Σ_{(1−α)σ<v≤σ−1} (2H+1)^{σv} n^{σ−v} δ^σ.

Here n^{σ−v}δ^σ ≤ n^{pσ−v} ≤ n^{−γσ}, and 2H+1 ≤ 3sL^s ≤ (3sL)^s, so (2H+1)^{σv} ≤ exp(σ s² log(3sL)) ≤ n^{γσ/2} by the hypothesis (v < s). So every summand is at most n^{−γσ/2}, and with q = n^{−γ/2} ≤ (3sL)^{−s²} < 1/2 the sum is at most Σ_{σ≥2}σq^σ = q²(2−q)/(1−q)² ≤ 6q² = 6n^{−γ}.

*Partition.* Let (1.1) hold for S. Let ē_a be the image of the unit vector e_a in Q^S/W_L(S). The rank of (ē_a)_{a∈S'} is dim (Q^{S'}+W_L(S))/W_L(S) = r_L^S(S'). Horn's theorem [H] (for matroids: Edmonds [E]): a finite family of vectors is a union of k linearly independent subfamilies if and only if |Y| ≤ k·rank(Y) for every subfamily Y. For k = ⌈1/α⌉, k r_L^S(S') ≥ kα|S'| ≥ |S'|. So S = X_1 ∪ … ∪ X_k with (ē_a)_{a∈X_j} linearly independent, that is, W_L(S) ∩ Q^{X_j} = {0}.

*R(X_j) ≤ 1 if L ≥ 4.* Otherwise there are r ≠ 0 and different pairs (λ_1,λ_1') ≠ (λ_2,λ_2') in X_j² with λ_i − λ_i' = r. Then κ = e_{λ_1} + e_{λ_2'} − e_{λ_1'} − e_{λ_2} satisfies ℓ(κ) = 0, ‖κ‖₁ ≤ 4 ≤ L, so κ ∈ W_L(S) ∩ Q^{X_j} = {0}. So the multisets {λ_1,λ_2'} and {λ_1',λ_2} coincide; as λ_1 ≠ λ_1', this gives λ_1 = λ_2 and λ_1' = λ_2', a contradiction. ∎

**Proof of Proposition 2.** Let S' ⊂ A_n, 2 ≤ σ = |S'| ≤ (n^{ε/(2L)}−1)/2, and u = dim W_L(S') > (p+ε)σ; again u ≤ σ−1. W_L(S') has a basis of u vectors κ ∈ Λ(S') with ‖κ‖₁ ≤ L; there are at most (2σ+1)^L vectors κ ∈ Z^σ with ‖κ‖₁ ≤ L (each is a sum of L elements of {0,±e_1,…,±e_σ}). So for given σ there are at most (2σ+1)^{Lu} ≤ (2σ+1)^{Lσ} ≤ n^{εσ/2} possible subspaces W_L(S') ⊂ Q^σ, and as before the probability of the bad event is at most Σ_{σ≥2}σ n^{εσ/2} n^{pσ−(p+ε)σ} = Σ_{σ≥2} σ n^{−εσ/2} ≤ 6n^{−ε}; note that n^{ε/2} ≥ 5^L ≥ 5 when the range of σ is not empty. ∎

**Remark 1.3 (local and global rank).** Proposition 2 is step 1 of the outline in its literal form: relations of bounded length *supported in* S', for sets of polynomial size. It does not give the partition into k sets: Horn's theorem needs one matroid on S, and its rank r_L^S(S') also counts relations supported in S' that are combinations of short relations of S through elements outside S'. For these the heights of Lemma 1.1 enter, and the union bound limits s to about (log n/log log n)^{1/2}. I do not know whether Theorem 1 (with α < 1−p fixed and L = 4) holds for s = n^{o(1)}.

---

## 2. Theorem 3: sets of large measure

Quoted from `paper/zygmund-union-large-sets` (final; Theorem 1 and Corollary 2, labels `thm:large`, `cor:ball`): *Let J, R ∈ N, 1 − 1/J < m ≤ 1. If Λ ⊂ Γ_1 ∪ … ∪ Γ_J with Γ_j ⊂ Z, R(Γ_j) ≤ R, and μ(E) ≥ m, then C(E,Λ) ≤ exp{A J²R²s^{−5}log(2JR/s)}, s = m − 1 + 1/J, A absolute. For 0 < ε < 1/J there is δ(J,R,ε) > 0 with μ{|f| < δ‖f‖} < 1 − 1/J + ε for all f with spectrum in such a Λ.*

**Proof of Theorem 3.** k > 1/(1−p), so γ > 0. Apply Theorem 1 with α = 1/k, L = 4 and s = s_n ≥ 2. For n ≥ n₀(p), s_n²log(12s_n) ≤ (γ/4)(log n/log log n)(log 12 + ½ log log n) ≤ (γ/2) log n. So with probability ≥ 1 − 6n^{−γ} every S ⊂ A_n with |S| ≤ s_n is a union of ⌈1/α⌉ = k sets with R ≤ 1. The rest is the quoted theorem with J = k, R = 1. ∎

---

## 3. The lifted model

**Lemma 3.1.** Let S ⊂ Z∖{0} be finite and nonempty, L ∈ N, W = W_L(S), Γ = W ∩ Z^S.
(i) Γ ⊂ Λ(S), and Z^S/Γ is free of rank t = |S| − dim W ≥ 1. Fix an isomorphism ψ: Z^S/Γ → Z^t and put M_a = ψ(e_a + Γ), a ∈ S.
(ii) The vectors M_a are different from each other and from 0, and rank_Q{M_a: a∈S'} = r_L^S(S') for S' ⊂ S. In particular, if r_L^S(S') ≥ α|S'| for all S' ⊂ S, then (t, {M_a : a ∈ S}) ∈ 𝒞_α.
(iii) There is θ ∈ Z^t with ⟨M_a,θ⟩ = a for all a ∈ S.
(iv) For κ ∈ Z^S: Σκ_aM_a = 0 if and only if κ ∈ Γ. If κ ∈ Λ(S) and ‖κ‖₁ ≤ L, then κ ∈ Γ.

*Proof.* (i) ℓ = 0 on W, so Γ ⊂ Λ(S). If mκ ∈ Γ with m ≥ 1 and κ ∈ Z^S, then κ ∈ W, so κ ∈ Γ; thus Z^S/Γ is torsion-free, hence free, of rank |S| − rank Γ = |S| − dim W (W is spanned by integer vectors). dim W ≤ |S| − 1 as in Lemma 1.1. (ii) ψ extends to an isomorphism Q^S/W → Q^t which maps ē_a to M_a; so the rank is r_L^S(S') (Section 1). M_a = M_b means e_a − e_b ∈ Γ ⊂ Λ(S), so a = b; M_a = 0 means e_a ∈ Λ(S), so a = 0, which is excluded. Since the M_a are different, every Y ⊂ {M_a} is {M_a : a ∈ S'} for exactly one S', and rank Y = r_L^S(S') ≥ α|Y|. (iii) ℓ vanishes on Γ, so ℓ(κ) = ⟨ψ(κ+Γ),θ⟩ for some θ ∈ Z^t; take κ = e_a. (iv) Σκ_aM_a = ψ(κ+Γ), and ψ is injective. The second statement holds by the definition of W. ∎

So P(x) = Σ_{a∈S}c_ae(ax) = Q(xθ) with Q(y) = Σ_a c_ae(⟨M_a,y⟩). The next lemma compares the curve x ↦ xθ with the whole torus.

**Lemma 3.2 (transfer).** In the situation of Lemma 3.1 let s = |S|, ‖c‖₂ = 1, 0 < η ≤ 1 and L ≥ 64s/η². With φ(u) = exp(−|u|²/η²), u ∈ C,
 |∫_T φ(P)dμ − ∫_{T^t}φ(Q)dHaar| ≤ 2^{−L},
and for every λ > 0: μ{|P| ≤ η} ≤ e( Haar{|Q| ≤ λη} + e^{−λ²} + 2^{−L} ).

*Proof.* Identify C with R², ⟨ξ,u⟩ = Re(ξ̄u). Then φ(u) = ∫_{R²}ρ(ξ)e^{i⟨ξ,u⟩}dξ with the probability density ρ(ξ) = (η²/4π)e^{−η²|ξ|²/4}. So the two integrals are ∫ρ(ξ)Ψ_P(ξ)dξ and ∫ρ(ξ)Ψ_Q(ξ)dξ, Ψ_P(ξ) = ∫_T e^{i⟨ξ,P⟩}dμ, Ψ_Q(ξ) = ∫_{T^t}e^{i⟨ξ,Q⟩}dHaar. Fix ξ, put z_a = |ξ||c_a| and β_a = arg c_a − arg ξ. Then ⟨ξ,P(x)⟩ = Σ_a z_a cos(2πax + β_a), and the Jacobi–Anger expansion e^{iz cos φ} = Σ_{m∈Z}i^mJ_m(z)e^{imφ} gives, with absolute convergence (|J_m(z)| ≤ (z/2)^{|m|}/|m|! for z ≥ 0, by J_{−m} = (−1)^mJ_m and |J_ν(x)| ≤ |x/2|^ν/Γ(ν+1) for ν ≥ −1/2, x ∈ R, DLMF 10.14.4),
 e^{i⟨ξ,P(x)⟩} = Σ_{κ∈Z^S} b_κ e(ℓ(κ)x), e^{i⟨ξ,Q(y)⟩} = Σ_{κ∈Z^S} b_κ e(⟨Σκ_aM_a, y⟩), b_κ = Π_a i^{κ_a}J_{κ_a}(z_a)e^{iκ_aβ_a}.
Integration gives Ψ_P(ξ) = Σ_{κ∈Λ(S)}b_κ and Ψ_Q(ξ) = Σ_{κ∈Γ}b_κ (Lemma 3.1(iv)); Γ ⊂ Λ(S), and every κ ∈ Λ(S)∖Γ has ‖κ‖₁ > L. Therefore
 |Ψ_P(ξ) − Ψ_Q(ξ)| ≤ Σ_{l>L} Σ_{‖κ‖₁=l} Π_a (z_a/2)^{|κ_a|}/|κ_a|! ≤ Σ_{l>L} Σ_{j∈N_0^S, Σj_a=l} Π_a z_a^{j_a}/j_a! = Σ_{l>L}(Σz_a)^l/l! ≤ Σ_{l>L}(|ξ|s^{1/2})^l/l!,
because for given j at most Π_a2^{j_a} vectors κ have |κ_a| = j_a, and Σ|c_a| ≤ s^{1/2}. Under ρ, η²|ξ|²/4 has the exponential distribution with mean 1, so ∫ρ(ξ)|ξ|^ldξ = (2/η)^lΓ(l/2+1) ≤ (2/η)^l(l!)^{1/2} by the logarithmic convexity of Γ. Together with l! ≥ (l/e)^l the difference of the two integrals is at most
 Σ_{l>L}(2s^{1/2}/η)^l (l!)^{−1/2} ≤ Σ_{l>L}(4es/(η²l))^{l/2} ≤ Σ_{l>L}2^{−l} = 2^{−L},
since 4es/(η²l) < 4e/64 < 1/4 for l > L ≥ 64s/η².
For the second statement use 1_{|u|≤η} ≤ eφ(u) and φ(u) ≤ 1_{|u|≤λη} + e^{−λ²}. ∎

---

## 4. Proof of Theorem 4 and Corollary 5

**4.1. Proof of (a).** Let α ∈ (0,1−p) with (D_α), γ = 1−p−α, s_n = ⌊(log n)^{1/3}⌋, L_n = s_n². For n ≥ n₀, s_n ≥ 2 and s_n²log(3s_nL_n) ≤ (log n)^{2/3}(log 3 + log log n) ≤ (γ/2)log n, so by Theorem 1, with probability ≥ 1 − 6n^{−γ}, (1.1) holds with L = L_n for all S ⊂ A_n with 1 ≤ |S| ≤ s_n. We work on this event. By homogeneity let ‖P‖ = 1, S = spec P, |S| ≤ s_n. By Lemma 3.1(ii) and the definition of ω_α, Haar{|Q| ≤ η'} ≤ ω_α(η') for all η' > 0.

For m ∈ (0,1] put λ(m) = (log(8e/m))^{1/2} ≥ 1, η₂(m) = ½sup{η ∈ (0,1]: eω_α(η) ≤ m/8} and η(m) = η₂(m)/λ(m) ∈ (0,1/2]. By (D_α) the set is not empty, and since ω_α is nondecreasing, eω_α(η₂(m)) ≤ m/8. The functions η₂ and η are nondecreasing. Let G_n be the set of all m ∈ (0,1] with e2^{−L_n} ≤ m/8 and L_n ≥ 64s_n/η(m)². If m ∈ G_n and m < m' ≤ 1, then m' ∈ G_n; and since L_n/s_n = s_n → ∞, every m ∈ (0,1] belongs to G_n for all sufficiently large n.

*Case m = μ(E) ∈ G_n.* Lemma 3.2 with η = η(m) and λ = λ(m) gives μ{|P| ≤ η(m)} ≤ e(ω_α(η₂(m)) + e^{−λ(m)²} + 2^{−L_n}) ≤ 3m/8 < m/2, so ∫_E|P|² ≥ η(m)²(m − m/2) = η(m)²m/2.

*Case m ∉ G_n.* P has at most s_n terms, and by Nazarov's form of Turán's lemma ([N93, Theorem 1.4]; in the form of [RS, Lemma 2.3]: ∫_E|Σ_{j≤J}a_je_{ν_j}|² ≥ c_J(m)Σ|a_j|² for μ(E) ≥ m, c_J(m) = (m/2)(m/28)^{2J−2}), ∫_E|P|² ≥ c_{s_n}(m).

Define F(m) = min{ η(m)²m/2, min{c_{s_n}(m) : n ≥ n₀, m ∉ G_n} }. For every m the set {n: m ∉ G_n} is finite, so F(m) > 0, and F does not depend on n. ∎

**4.2. Proof of (b).** Let β ∈ (1−p,1] and let (D_β) fail. As ω_β is nondecreasing, m₀ = lim_{η→0}ω_β(η) = inf ω_β > 0. Let m₁ = m₀/2. Fix η > 0. By the definition of ω_β(η/2) ≥ m₀ there are (t,M) ∈ 𝒞_β and c, ‖c‖₂ = 1, with Haar{|Q_c| ≤ η/2} > 3m₀/4. Put K(η) = |M|.

*Step 1: normalization.* Replace M by {(v,1): v∈M} ⊂ Z^{t+1} and Q_c by Q'(y,y') = e(y')Q_c(y). |Q'| = |Q_c|, so the measure of the small-ball set does not change; since (v,1) ↦ v is linear, rank{(v,1): v∈Y} ≥ rank Y, so the new pair is in 𝒞_β. Now all vectors have last coordinate 1. Let V₀ = span_Q(M) ∩ Z^{t+1}, a direct summand of rank d = rank M, with a basis b_1,…,b_d that forms the columns of a matrix B, and write v = Bṽ, ṽ ∈ Z^d. Then ⟨v,y⟩ = ⟨ṽ,B^Ty⟩. The homomorphism y ↦ B^Ty, T^{t+1} → T^d, is surjective, because the dual map ṽ ↦ Bṽ is injective; so it maps Haar measure to Haar measure, and the small-ball probability of Σc_ve(⟨ṽ,u⟩) on T^d is the same. Ranks of subsets do not change. With f = B^Te_{t+1} ∈ Z^d we have ⟨ṽ,f⟩ = (Bṽ)_{t+1} = 1. After renaming: M ⊂ Z^d, rank M = d, (d,M) ∈ 𝒞_β, ⟨v,f⟩ = 1 for all v ∈ M, ‖c‖₂ = 1 and Haar{y∈T^d: |Q_c(y)| ≤ η/2} > 3m₀/4.

*Step 2: generic lines.* Let h: [0,∞) → [0,1] be continuous, h = 1 on [0,η/2], h = 0 on [η,∞), and g = h(|Q_c|) ∈ C(T^d). By Fejér's theorem there is a trigonometric polynomial g₁ with ‖g−g₁‖_∞ ≤ m₀/8 and frequencies m ∈ Z^d, |m|_∞ ≤ K₁. Let K = max(K₁, 2max_{v∈M}|v|_∞), and call θ ∈ Z^d *generic* if ⟨m,θ⟩ ≠ 0 for all m ∈ Z^d with 0 < |m|_∞ ≤ K. For generic θ the integers a_v(θ) = ⟨v,θ⟩, v ∈ M, are different, so P_θ(x) = Σ_vc_ve(a_v(θ)x) = Q_c(xθ) has norm 1, and ∫_Tg₁(xθ)dx = ∫_{T^d}g₁. Hence
 μ{|P_θ| < η} ≥ ∫_Tg(xθ)dx ≥ ∫_{T^d}g₁ − m₀/8 ≥ ∫_{T^d}g − m₀/4 ≥ Haar{|Q_c| ≤ η/2} − m₀/4 > m₀/2 = m₁. (4.1)

*Step 3: planting.* Let V₁ = max_{v∈M}|v|₁ and let Θ_n be the set of generic θ ∈ Z^d with |θ − ⌊n/2⌋f|_∞ ≤ n/(4V₁). For θ ∈ Θ_n and n ≥ 8, a_v(θ) = ⌊n/2⌋ + ⟨v,θ−⌊n/2⌋f⟩ ∈ [1,n]. The box contains at least c₁n^d integer points, and by Lemma 1.2 at most (2K+1)^d(n+1)^{d−1} of them are not generic; so |Θ_n| ≥ c₂n^d for large n (c_i > 0 and the constants C below do not depend on n). Let σ = |M|, Σ(θ) = {a_v(θ): v∈M}, and X = #{θ∈Θ_n: Σ(θ) ⊂ A_n}. Let δ = N/n, so ½n^{p−1} ≤ δ ≤ n^{p−1}.

First moment: P(Σ(θ) ⊂ A_n) = Π_{i<σ}(N−i)/(n−i) ≥ (δ/2)^σ for large n, so EX ≥ c₂n^d(δ/2)^σ ≥ c₃n^{d−(1−p)σ} → ∞, because d = rank M ≥ βσ > (1−p)σ.

Second moment: consider pairs (θ,θ') ∈ Θ_n². If Σ(θ) ∩ Σ(θ') = ∅, then P(Σ(θ)∪Σ(θ') ⊂ A_n) = Π_{i<2σ}(N−i)/(n−i) ≤ P(Σ(θ)⊂A_n)P(Σ(θ')⊂A_n), because (N−σ−i)/(n−σ−i) ≤ (N−i)/(n−i); these pairs do not contribute positively to the variance. If |Σ(θ)∩Σ(θ')| = j ≥ 1, then P(Σ(θ)∪Σ(θ') ⊂ A_n) ≤ δ^{2σ−j}. In this case let U = {v∈M: a_v(θ) ∈ Σ(θ')} and π(v) the element of M with a_{π(v)}(θ') = a_v(θ); π: U → M is injective and |U| = j. There are at most (σ+1)^σ possible (U,π). Given θ and (U,π), θ' satisfies the equations ⟨π(v),θ'⟩ = a_v(θ), v ∈ U, whose rank is rank π(U) ≥ βj since (d,M) ∈ 𝒞_β; so by Lemma 1.2 there are at most (n+1)^{d−βj} such θ'. Hence
 Var X ≤ Σ_{j=1}^σ(σ+1)^σ(n+1)^d(n+1)^{d−βj}δ^{2σ−j} ≤ C n^{2d}δ^{2σ}Σ_{j=1}^σ n^{−(β−(1−p))j} ≤ C' n^{−(β−(1−p))}(EX)²,
and P(X = 0) ≤ Var X/(EX)² → 0. If X ≥ 1, take P = P_θ for a θ with Σ(θ) ⊂ A_n: spec P ⊂ A_n, at most K(η) terms, and μ{|P| < η‖P‖} > m₁ by (4.1). This proves the first statement.

*The consequence.* Let F: (0,1] → (0,∞) and s_n → ∞. Choose η with η² < F(m₁). For n large, K(η) ≤ s_n, and with probability → 1 there is P as above; choose E ⊂ {|P| < η‖P‖} measurable with μ(E) = m₁. Then ∫_E|P|² ≤ η²m₁‖P‖² < F(μ(E))‖P‖². In particular, for every F the inequality in N233 fails for all large n with probability larger than 0.01. ∎

**4.3. Proof of (c).** Let β > 1/2, (t,M) ∈ 𝒞_β, ‖c‖₂ = 1. For K ≥ 4max_{v∈M}|v|_∞ let θ ∈ Z^t with ⟨m,θ⟩ ≠ 0 for 0 < |m|_∞ ≤ K, for instance θ = (1,b,…,b^{t−1}) with b > 2K (if m ≠ 0 and i₀ is the smallest index with m_{i₀} ≠ 0, then b does not divide m_{i₀}). The integers a_v = ⟨v,θ⟩ are different.

*R({a_v}) ≤ 1/(2β−1).* Let r ≠ 0 have h ≥ 1 representations r = a_{v_i} − a_{v_i'} with different pairs. By the choice of K, v_i − v_i' = w ≠ 0 does not depend on i, so the v_i are different, and v_i' = v_i − w. Let Y = {v_i} ∪ {v_i − w} ⊂ M, and consider the graph on Y with the h edges {v_i, v_i−w}. All its edges have the form {y,y−w}, so it is a disjoint union of q ≥ 1 paths {y, y−w, …, y−ew} (there are no cycles because w ≠ 0), and |Y| = h + q, h ≥ q, rank Y ≤ q + 1 (one point of each path and w). Since rank Y ≥ β|Y|, q + 1 ≥ β(h+q) ≥ 2βq, so q ≤ 1/(2β−1), and h ≤ (q+1)/β − q = (1+q(1−β))/β ≤ 1/(2β−1).

*Small balls on T.* Nazarov [N93, Theorem 3.6]: if R(Λ) < ∞, then C(E,Λ) ≤ exp{B(ε,R(Λ))μ(E)^{−2−ε}} for every ε > 0 and every E with μ(E) > 0. Let R₀ = ⌊1/(2β−1)⌋ and B = max_{R≤R₀}B(1,R). With Λ = {a_v}, E = {|P_θ| < η}, P_θ(x) = Σc_ve(a_vx), ‖P_θ‖ = 1, we get 1 ≤ C(E,Λ)η² if μ(E) > 0, that is, μ(E) ≤ ν(η) := (B/(2log(1/η)))^{1/3} for 0 < η < 1. ν does not depend on t, M, c.

*Back to the torus.* Let τ > 0. Choose h as in Step 2 of 4.2, g = h(|Q_c|) and a trigonometric polynomial g₁ with ‖g−g₁‖_∞ ≤ τ and frequencies of size at most K₁; let θ be as above with K ≥ max(K₁, 4max_{v∈M}|v|_∞). As in (4.1), Haar{|Q_c| ≤ η/2} ≤ ∫g ≤ ∫g₁ + τ = ∫_Tg₁(xθ)dx + τ ≤ ∫_Tg(xθ)dx + 2τ ≤ μ{|P_θ| < η} + 2τ ≤ ν(η) + 2τ. The left side does not depend on τ, so ω_β(η/2) ≤ ν(η) → 0. ∎

**4.4. Proof of Corollary 5.** (i) If p < 1−β*, choose α ∈ (β*,1−p); there is β' < α with (D_{β'}), so (D_α) holds, and (a) applies. If p > 1−β*, choose β ∈ (1−p,β*); (D_β) fails by the definition of β*, and (b) applies. (ii) If (D_{1/2}) failed, (b) with β = 1/2 > 1−p₀ would show that 𝒮(p₀) fails and that N233 has a negative answer for p₀. By Horn's theorem 𝒞_{1/2} consists of the (t,M) for which M is a union of two linearly independent sets. ∎

---

## 5. Remarks

**5.1 (what is known on (D_{1/k})).** For k ∈ N and 0 < ε < 1/k there is δ > 0 with ω_{1/k}(δ) ≤ 1 − 1/k + ε. *Proof.* By Horn's theorem M is a union of k linearly independent sets M_i. For θ as in 4.3 with K ≥ 4max|v|_∞, the sets {a_v: v∈M_i} have R ≤ 1: a coincidence a_{v_1}−a_{v_1'} = a_{v_2}−a_{v_2'} ≠ 0 gives v_1 + v_2' = v_1' + v_2, and linear independence gives equal multisets, so equal pairs. Apply Corollary 2 of `zygmund-union-large-sets` to P_θ and return to the torus as in 4.3. ∎ Since 𝒞_β ⊂ 𝒞_{1/⌈1/β⌉}, for every β > 0 and ε > 0 there is δ > 0 with ω_β(δ) ≤ 1 − 1/⌈1/β⌉ + ε. What is missing for β ≤ 1/2 is ω_β(η) → 0.

**5.2 (relation to N132).** If the small-ball form of Nazarov's union question for two sets with R ≤ 1 has a positive answer (μ{|f| < η‖f‖} ≤ ν(η) → 0 for all f with spectrum in a union of two such sets), then (D_{1/2}) holds with ω_{1/2}(η/2) ≤ ν(η); the proof is that of 5.1. So (D_{1/2}) is a torus form of N132 for two Sidon sets, and by Corollary 5(ii) it is necessary for a positive answer to N233 for any p > 1/2. Section 6 of `paper/zygmund-union-large-sets` ("A model on T^n") proposes a torus model of N132 with exponents in {0,…,b−1}^n and R ≤ R₀ in Z^n, and records two special cases in which a small-ball bound holds that does not depend on n (exponents in a Hamming ball of bounded radius: Corollary 8 there; exponents with mutual Hamming distances ≥ βn and R ≤ R₀). (D_{1/2}) is the variant in which both parts are linearly independent and the coordinates are not bounded.

**5.3 (consistency).** For p < 1/2 Theorem 4(c) and (a) give the sparse form of the answer, in agreement with Nazarov's theorem (bounded multiplicities). The exponent set {(1,j): 0 ≤ j < ℓ} ⊂ Z² of an arithmetic progression of length ℓ ≥ 2 has rank 2 and lies in 𝒞_{2/ℓ}; the planting of 4.2 puts such progressions in A_n when 2/ℓ > 1−p, which is the source of the necessary decay of F in item (ii) of the sheet.

---

## 6. Where steps 2–4 of the outline stop

In the lifted model the question for few terms is, up to the threshold p = 1−β*, exactly (D_α) for α < 1−p. Steps 2–4 propose to prove it by conditioning on the phases of the popular differences (large spectrum of E), splitting the spectrum into components, and showing that the rest is conditionally close to a complex Gaussian with a variance V that is not small on most of E. Two points could not be closed:
1. After conditioning on the characters generated by the popular differences, the components are the classes of M modulo the span Δ of these differences. The classes need not be independent modulo Δ, so the conditional law is not a sum of independent terms; it is a polynomial of the same type for M/Δ, and the argument has to be repeated with new popular differences.
2. A component can be a long path u, u+d_1, u+d_1+d_2, … whose steps are popular elsewhere in the spectrum. Its contribution |B(x)|² to V is the square of a polynomial in the popular phases, and to show that V is not small on E one has to solve the same problem for B, whose spectrum lies in sums of popular differences; these do not inherit a rank bound from Theorem 1.
I have no bound for the number of repetitions. Nor is this a counterexample: I also tried to violate (D_β) for small β (products, sums of independent blocks, staircase and nested products, generic exponents, flat coefficients); every construction I found that makes a polynomial small on a fixed fraction of the torus at all levels η contains, for small η, subsets Y with rank Y < β|Y|.

---

## 7. Bearing on the question

* For few terms the answer to N233 depends only on the deterministic number β* ∈ [0,1/2]: positive for p < 1−β* (sparse form), negative (for N233 itself) for p > 1−β*. If β* > 0, Nazarov's question has a negative answer for p close to 1.
* A positive answer to N233 for one p ∈ (1/2,1) needs (D_{1/2}), a torus form of N132 for two Sidon sets. So N233 cannot be settled positively without progress on a problem of the type of N132.
* Unconditionally, for few terms and large sets (μ(E) > 1 − 1/k(p)) the inequality holds with a constant that depends only on p and μ(E).
* Step 5 (many terms) is not touched; Theorem 4(b) shows that a counterexample to (D_β), β > 1−p, would already settle the whole question negatively.

## 8. Literature

* Horn's theorem [H]; the matroid version is due to Edmonds [E]. Theorem 1 and Proposition 2 are counting arguments of a standard kind; no novelty is claimed for them in themselves.
* Nazarov's theorem for R(Λ) < ∞ and Turán's lemma: [N93]. The union theorem: `paper/zygmund-union-large-sets`. The sheet N233 records that no work on this random model was found (searches of December 2026); a quick search in OpenAlex on 22 December 2026 (four queries on sparse random spectra, unions of Sidon sets, anti-concentration on tori, partitions of random sets) gave nothing relevant.
* Verdict: Theorems 3 and 4 and Corollary 5: NEW AS FAR AS WE CAN TELL.

References: [N93] F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, Algebra i Analiz 5 (1993), no. 4, 3–66 (Theorem 1.4, Theorem 3.6). [H] A. Horn, A characterization of unions of linearly independent sets, J. London Math. Soc. 30 (1955), 494–496. [E] J. Edmonds, Minimum partition of a matroid into independent subsets, J. Res. Nat. Bur. Standards Sect. B 69B (1965), 67–72. [RS] `paper/random-sparse-zygmund`, Lemma 2.3.

## 9. Steps an auditor should attack

1. Theorem 1: the union bound runs over subspaces V of bounded height, not over S (Lemma 1.1: the basis of V through the kernel of B, Hadamard; V is supported in S'); v ≤ σ−1; the exponent −γσ.
2. The use of the global rank r_L^S (not dim W_L(S')) in Horn's theorem and in Lemma 3.1(ii).
3. Lemma 3.2: which κ contribute to the difference (Lemma 3.1(iv)); the factor Π2^{j_a}; the moment of |ξ|; the condition L ≥ 64s/η².
4. Theorem 4(a): finiteness of {n: m ∉ G_n} for fixed m; monotonicity of η(m); that F does not depend on n.
5. Theorem 4(b): Step 1 (surjectivity of y ↦ B^Ty, permanence of 𝒞_β under homogenization); Step 3: the rank bound is applied to π(U) ⊂ M; genericity excludes coincidences; negative correlation for disjoint copies.
6. Theorem 4(c): the path decomposition and h ≤ 1/(2β−1); the order of choices θ, τ, uniformity in t, M, c.
7. Theorem 3: hypotheses of the union theorem (R ≤ 1 for each part, measure > 1 − 1/k).

## 10. Proposed text for the sheet (LaTeX)

```latex
\item[(ix)] \emph{Polynomials with few terms} (third pass; claimed, audit pending). For $\beta\in(0,1]$ let
$(D_\beta)$ be the statement
\[
\sup\ \bigl|\{y\in\mathbb T^t:\ |Q(y)|\le\eta\|Q\|_2\}\bigr|\ \longrightarrow\ 0\qquad(\eta\to0),
\]
where the supremum is over all $t\in\mathbb N$, all finite $M\subset\mathbb Z^t$ with $\operatorname{rank}Y\ge\beta\,\#Y$
for every $Y\subset M$, and all $Q(y)=\sum_{v\in M}c_ve^{2\pi i\langle v,y\rangle}\ne0$. Let $\beta^*$ be the infimum of all
$\beta$ for which $(D_\beta)$ holds; then $\beta^*\le\frac12$, by \cite[Theorem~3.6]{Naz93}. If $p<1-\beta^*$, there are
a function $F>0$ and $s_n\to\infty$ such that with probability tending to $1$ the inequality of the question holds for all
$P$ with at most $s_n$ terms; if $p>1-\beta^*$, the question has a negative answer. In particular, a positive answer for
one $p\in(\frac12,1)$ would imply $(D_{1/2})$, a small-ball bound that is uniform over all Laurent polynomials whose exponents
form a union of two linearly independent sets (a torus form of problem N132 for two Sidon sets). Unconditionally, with
probability tending to $1$, all $P$ with spectrum in $A_n$ and at most $c(p)(\log n/\log\log n)^{1/2}$ terms satisfy
$\|P\|^2\le M(p,\mu(E))\int_E|P|^2$ for all $E$ with $\mu(E)>1-1/k$, $k=\lfloor1/(1-p)\rfloor+1$
(from the union theorem for sets of large measure, \texttt{paper/zygmund-union-large-sets}).
```

"Still open" for few terms: $(D_\beta)$ for $\beta\le\frac12$, that is, the value of $\beta^*$; for many terms: everything (outline, step 5).
