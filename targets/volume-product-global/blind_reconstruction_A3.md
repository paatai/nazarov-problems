Curated by Paata Ivanisvili

# Blind reconstruction A3: one inequality that contains the fifth and the eighth Busemann–Petty problem in high dimensions

**State of this file: final, 22 December 2026, 12:53 PT.** Statements: `blind_statements_A3.md`, md5 ffa4e49b02fb9f2c2a24da9a8ef7933e. Start 12:14 PT; level 1 throughout. The proofs of Sections 2–8 were on file at 12:30 PT. The addition in Section 9 was written after the literature search (12:32 PT), the tests were completed afterwards.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 4** (D(M) ≤ (C(log n)⁵/n)·δ(K,M), M = (IK)°, equality only for ellipsoids) | **VALID**; a stronger inequality is proved: D(M) ≤ n^{−1−1/40}·δ(K,M) for n ≥ n₀ | 1 | Sections 2–7 |
| **Corollary 5** (a), (b), (c) | **VALID**; (c) even with n^{−1/40} in place of C(log n)⁵ | 1 | Section 8 |

*Corrections to the statements:* none is needed. The hints file was not opened.

*Route.* Let T be the Brenier map from K to M (after a dilation |M| = |K|), and u(x) = T(x)−x. The proof of Minkowski's inequality by transport gives E Σ(μ_i−1−log μ_i) ≤ 2δ(K,M) for the eigenvalues μ_i of DT. With Klartag's isoperimetric inequality this becomes a coupling (X,X′) of the uniform distributions on K and M with E min(|X′−X|,s)² ≤ C√(log n)·s·δ: linear in δ, and without loss of powers of n. So the harmonics of degree k ≥ 4 of ρ_K^{n−1} are those of ρ_M^{n−1} up to an error that is small of the order √δ. M is almost a ball, and its harmonics are damped by the Radon transform as in the proof for solutions. For very small δ a second estimate is needed, which loses powers of n but is linear in δ for all degrees; it comes from the boundary terms in the transport proof.

## 0. What was read

- For this task: the rules, `blind_statements_A3.md`, and `blind_reconstruction_A.md`, `blind_reconstruction_B.md` (md5 b34a51cd4f55963acc4465f1a1916104, 8804663e8d2ee49975f17f4512c9d51c), called [A] and [B] below. `blind_hints_A3.md` was not opened.
- *Disclosure.* Before this task I had been the hostile auditor and the recorder of the first part of this target. So I had read `constructor_A.md`, `SKETCH.md` and `blind_hints_A.md` completely, files that are forbidden or not needed now. They contain nothing on δ(K,M) or on transport. On Problem 8 `constructor_A.md` has one remark (a lower bound for |K||K°| of solutions, from D((IK)°) ≤ C(log n)⁴/n). The computation in Section 8(b) below, Minkowski's inequality combined with Hölder's inequality, is that of the public sheet N113, item (ii), which I knew. I have not opened `constructor_A2.md`, `constructor_A3.md`, any audit by others, or `blind_reconstruction_A2.md`. From the listing made for the record I know that these files exist. The coordinator's record task told me that a file on the eighth problem in high dimensions exists. At the final check (12:52 PT, after all proofs and tests) a status command showed me the names of newer files of this folder (`constructor_A4.md`, `blind_statements_A4.md`, `blind_hints_A4.md`, `MAIN_READY_A4.txt` and files in `code_A4/`); I opened none of them.

## 1. Conventions and facts from [B]

σ is the uniform probability on S; integrals over S without a measure are with respect to σ. C, c > 0 are absolute constants, C_k, C_{k,p}, … depend on the indices only; the indices will be fixed absolute numbers. n is large. ℋ_k: spherical harmonics of degree k, f_k the projection of f to ℋ_k. R is the Radon transform (mean over great subspheres), R = μ_k on ℋ_k, E_k = k(k+n−2). For even k: E_kμ_k² ≤ C_kn^{1−k}; for even k ≥ 4 the numbers (E_kμ_k)² and E_kμ_k² decrease in k, (E₄μ₄)² ≤ Cn^{−2}, E₄μ₄² ≤ Cn^{−3} ([B], (1.1), (8.2)).

For a body L with the radial function ρ_L let r_L = ρ_L^{n−1}/∫ρ_L^{n−1}. If Y is uniform in L, then for bounded f
 (1.1) ∫r_Lf = a_L^{−1}E|Y|^{−1}f(Y/|Y|), a_L = E|Y|^{−1}.

**Position.** Both sides of Theorem 4 are invariant under K ↦ AK, A ∈ GL(n): (I(AK))° = |det A|^{−1}A(IK)°, V₁(AK,AM) = |det A|V₁(K,M), and δ(K,M), D(M) do not change if M is multiplied by a constant. So we may assume that K is in the position of [B], Lemma 1. Let X be uniform in K. Then ([B], Lemmas 1, 2)
- (F1) (r_K)₂ = 0, that is E|X|^{−3}X⊗X = (a_K/n)Id; c ≤ E⟨X,θ⟩² ≤ C (θ ∈ S); E|X|^p ≤ C_pn^{p/2}, E|X|^{−p} ≤ C_pn^{−p/2}, a_K ≥ cn^{−1/2}; P(|X| ≤ c₁√n) ≤ C_pn^{−p}; c ≤ ρ_K ≤ Cn; Var g(X) ≤ ΛE|∇g(X)|², Λ = C log n; Carbery–Wright: ‖Q(X)‖_{L^p} ≤ C_{k,p}‖Q(X)‖_{L^2} for polynomials of degree ≤ k.
- (F1′) For θ ∈ S and integers p, j ≥ 1: ∫r_K(w)|⟨w,θ⟩|^p(1−⟨w,θ⟩²)^{−j}dσ(w) ≤ C_{p,j}n^{−p/2}. *Proof.* By (1.1) the left side is a_K^{−1}E|⟨X,θ⟩|^p|X|^{2j−p−1}|QX|^{−2j}, Q the projection to θ^⊥. Use Hölder's inequality and E|QX|^{−q} ≤ C_qn^{−q/2}; the latter is proved like [B], (2.2), with blocks of q+1 orthonormal coordinates in θ^⊥. ∎

**The body M.** G = R r_K satisfies c ≤ G ≤ C, ∫G = 1, and |K∩u^⊥| is a constant times G(u). Let M₀ be the convex body with h_{M₀} = 1/G, a multiple of (IK)°. Put ψ = −log G, φ = log ρ_{M₀}, e = ψ−φ ≥ 0, β = ∫e, 𝒮 = ∫|∇G|² = Σ_{k≥4}E_kμ_k²‖(r_K)_k‖₂², 𝒰 = ‖ΔG‖₂² = Σ_{k≥4}E_k²μ_k²‖(r_K)_k‖₂². Then
- (F2) 𝒮 ≤ C(log n)²n^{−2} ([B], Lemma 5); for even k₀ ≥ 4: Σ_{k>k₀}E_kμ_k²‖(r_K)_k‖₂² ≤ C_{k₀}n^{−k₀/2} ([B], Lemma 4(b)).
- (F3) β ≤ C𝒮+C∫e|ΔG|, and β ≤ C_B(𝒮+n^{−B}) for every fixed B ≥ 2 ([B], Proposition 7); D(M₀) ≤ nβ ([B], Section 6). So D(M₀) ≤ C(log n)²/n for every K.
- (F4) Let η = ∫|r_{M₀}−1|. Then η ≤ C(nβ)^{1/2}. This is [B], Lemma 8; its proof uses only the Blaschke–Santaló inequality for the body with the functions ψ, φ and nβ ≤ 1.

Let M = λM₀ with |M| = |K|, and δ = δ(K,M). Let X′ be uniform in M; r_M = r_{M₀}.

**Large δ.** If δ ≥ n^{1/30}, then D(M) ≤ C(log n)²/n ≤ n^{−1−1/40}δ. *From now on δ ≤ n^{1/30}.*

## 2. The coupling

Let ℓ = √(log n). By Klartag's theorem and (F1), for locally Lipschitz g on K with a median m_g: E|g(X)−m_g| ≤ Cℓ·E|∇g(X)|.

**Lemma A.** Let K, M be origin-symmetric convex bodies, |K| = |M|, c·Id ≤ Cov K ≤ C·Id, δ = δ(K,M) ≤ n. There are X uniform in K and X′ uniform in M, on one probability space, such that u = X′−X satisfies E|u| ≤ Cℓ(√δ+δ) and
 (2.1) E min(|u|,s)² ≤ C(ℓ²(δ+δ²)+ℓsδ) for all s > 0. In particular E min(|u|,s)² ≤ Cℓsδ for s ≥ ℓ(1+δ).

*Proof.* Approximate K, M in the Hausdorff metric by smooth, uniformly convex, origin-symmetric bodies K_j, M_j with |K_j| = |M_j|. Then δ(K_j,M_j) → δ, and the couplings have a weakly convergent subsequence, with uniform marginals on K and M; the functions of u in the lemma are continuous and bounded on a large ball. So let K, M be smooth and uniformly convex. Let T = ∇Φ: K → M be the Brenier map between the uniform measures. It is smooth up to the boundary (Caffarelli), DT is symmetric and positive definite, det DT = 1, and T is odd by uniqueness. Let μ_i be the eigenvalues of DT and a = Σ_i(μ_i−1−log μ_i) = tr DT−n ≥ 0. As T(x) ∈ M,
 (2.2) |K|E tr DT(X) = ∫_K div T = ∫_{∂K}⟨T(x),ν(x)⟩dS ≤ ∫_{∂K}h_M(ν)dS = nV₁(K,M) = n|K|e^{δ/n}.
So E a ≤ n(e^{δ/n}−1) ≤ 2δ. Let u = T(x)−x. Since μ−1−log μ ≥ c·min((μ−1)²,|μ−1|),
 (2.3) ‖Du‖_HS ≤ C(√a+a)
(the eigenvalues ≤ 2 contribute ≤ Ca to the sum of the squares, the others at most (Σ_{μ_i>2}|μ_i−1|)² ≤ Ca²).
 *First moment.* Let g be a standard Gaussian vector. For fixed g the function ⟨u(x),g⟩ is odd, so 0 is a median, and E|⟨u(X),g⟩| ≤ CℓE|Du(X)g|. Take the mean over g: E|u| ≤ CℓE‖Du‖_HS ≤ Cℓ(√δ+δ).
 *Truncated second moment.* Let f = min(|u|,s)². A median of f is at most (2E|u|)² ≤ Cℓ²(δ+δ²). Almost everywhere |∇f| ≤ 2|u|1_{|u|<s}‖Du‖ ≤ C(f^{1/2}√a+sa). So
 E f ≤ Cℓ²(δ+δ²)+Cℓ((E f)^{1/2}(E a)^{1/2}+sE a) ≤ ½E f+Cℓ²(δ+δ²)+Cℓsδ. ∎

**Consequences.** (a) *c√n ≤ λ ≤ C√n.* Indeed M lies between cλB and CλB, so cλ ≤ E|X′| ≤ Cλ, and |E|X′|−E|X|| ≤ E|u| ≤ n^{1/25}, while c√n ≤ E|X| ≤ C√n. So
 (2.4) c√n ≤ ρ_M ≤ h_M ≤ C√n, P(|X′| ≤ s) ≤ (Cs/√n)^n, cn^{−1/2} ≤ a_M ≤ Cn^{−1/2}.
(b) *Harmonics of r_M.* As nβ ≤ C(log n)²/n, η is small. For even 2 ≤ k ≤ k₀, Q ∈ ℋ_k with ‖Q‖₂ = 1, and p ≥ 2:
 (2.5) ∫Q²r_M ≤ 2, ‖(r_M)_k‖₂ ≤ C_{k₀,p}η^{1−1/p}.
This is [B], Lemma 9. Its proof needs (∫|Q|^pr_M)^{1/p} ≤ C_{k,p}(∫Q²r_M)^{1/2}; for M this follows from the inequality of Carbery and Wright for X′ and from (2.4), because ∫|Q|^pr_M and n^{−kp/2}E|Q(X′)|^p have a quotient between two constants.

## 3. The harmonics of low degree

**Lemma B.** Let k₀ ≥ 4 be even, n ≥ n(k₀), δ ≤ n^{1/30}. For even 4 ≤ k ≤ k₀
 E_kμ_k²‖(r_K)_k‖₂² ≤ n^{−2−1/25}δ + C_{k₀}n^{1−k}‖(r_M)_k‖₂².

*Proof.* Let Y ∈ ℋ_k, ‖Y‖₂ = 1. Y is the restriction of p(x) = 𝒯(x,…,x) with a symmetric k-tensor 𝒯 with zero traces, and ‖𝒯‖² = n(n+2)⋯(n+2k−2)/k! ≤ C_kn^k ([A], Lemma 2(b)); ‖·‖ is the Hilbert–Schmidt norm. Let g(x) = |x|^{−1}Y(x/|x|) = |x|^{−k−1}p(x). By (1.1)
 (3.1) |∫r_KY| ≤ a_K^{−1}|E g(X)−E g(X′)|+(a_M/a_K)|∫r_MY|, a_K^{−1} ≤ C√n, a_M/a_K ≤ C.
It remains to estimate Δ := E|g(X)−g(X′)|.

*(a) Moments.* For r ≤ k let V_r(𝒯) = E‖𝒯(X^r,·)‖², where X is inserted in r places, and let V̄_r be the supremum of V_r over all symmetric tensors of an order between r and k₀, with zero traces and norm ≤ 1. Then
 (3.2) V̄₀ = 1, V̄₁ ≤ C, V̄_r ≤ C_{k₀}n^{⌊r/2⌋−1}Λ^r for 2 ≤ r ≤ k₀.
 r = 1 is Cov X ≤ C·Id. By the Poincaré inequality for the components, V_r ≤ ‖E𝒯(X^r,·)‖²+r²ΛV_{r−1}.
 *r = 2.* Let A be symmetric, tr A = 0, ‖A‖ = 1, q(x) = ⟨Ax,x⟩, t² = E|X|². By (F1) E|X|^{−3}q(X) = 0, so |E q(X)| = t³|E(t^{−3}−|X|^{−3})q(X)|. By the Poincaré inequality, Carbery–Wright and (F1), ‖|X|²−t²‖_{L⁴} ≤ C(Λn)^{1/2}, hence ‖t³|X|^{−3}−1‖_{L²} ≤ C(Λ/n)^{1/2}; and E q² ≤ CΛ+(E q)². So |E q(X)| ≤ C(Λ/n)^{1/2}(Λ^{1/2}+|E q(X)|), that is |E q(X)| ≤ CΛn^{−1/2} ≤ 1. So the trace-free part of Cov X has norm ≤ 1, and ‖E𝒯(X²,·)‖ ≤ ‖𝒯‖, since the traces of 𝒯 vanish. This gives V̄₂ ≤ CΛ.
 *r ≥ 3 odd.* E𝒯(X^r,·) = 0, since X and −X have the same law; so V_r ≤ r²ΛV_{r−1}.
 *r ≥ 4 even.* For a tensor U with ‖U‖ = 1 let 𝒯^U be the contraction of 𝒯 with U in the last places, a symmetric trace-free r-tensor of norm ≤ ‖𝒯‖. Then |⟨E𝒯(X^r,·),U⟩| = |E⟨X,𝒯^U(X^{r−1},·)⟩| ≤ (E|X|²)^{1/2}V_{r−1}(𝒯^U)^{1/2}. So V̄_r ≤ C_{k₀}(n+Λ)V̄_{r−1}. This proves (3.2) by induction.
 In particular E p(X)² ≤ C_{k₀}n^{k/2−1}Λ^k‖𝒯‖² ≤ C_{k₀}n^{3k/2−1}Λ^k, and with Carbery–Wright and (F1)
 (3.3) E g(X)² ≤ (E|X|^{−4k−4})^{1/2}(E p(X)⁴)^{1/2} ≤ C_{k₀}n^{k/2−2}Λ^k. By (2.4), (2.5): E g(X′)² ≤ (C/n)∫Y²r_M ≤ C/n.

*(b) Three events.* Let τ = n^{1/20}; so ℓ(1+δ) ≤ τ, and by (2.1) E min(|u|,τ)² ≤ Cℓτδ, P(|u| > τ) ≤ Cℓδ/τ. Let c₁ be as in (F1) and so small that by (2.4) also P(|X′| ≤ c₁√n) ≤ 2^{−n}.

*𝒜₁ = {|u| > τ}.* By (3.3) E(|g(X)|+|g(X′)|)1_{𝒜₁} ≤ C_{k₀}n^{k/4−1}Λ^{k/2}(ℓδ/τ)^{1/2} (as k ≥ 4, the term for X′ is the smaller one).

*𝒜₂ = {|u| ≤ τ, and |X| or |X′| is < ½c₁√n}.* Then both |X|, |X′| < c₁√n. As |Y| ≤ ‖𝒯‖ on S and |∇g(x)| ≤ (2k+1)‖𝒯‖|x|^{−2},
 |g(X)−g(X′)| ≤ C_kn^{k/2}|u|(|X|^{−2}+|X′|^{−2}):
if |u| ≤ |X|/2, integrate ∇g along the segment, where |x| ≥ |X|/2; if |u| > |X|/2, then |X|^{−1} ≤ 2|u||X|^{−2}, and |X′| ≤ 3|u| gives |X′|^{−1} ≤ 3|u||X′|^{−2}. So
 E|g(X)−g(X′)|1_{𝒜₂} ≤ C_kn^{k/2}(E min(|u|,τ)²)^{1/2}[(E|X|^{−4}1_{|X|<c₁√n})^{1/2}+(E|X′|^{−4}1_{|X′|<c₁√n})^{1/2}] ≤ C_{k₀}n^{−k₀}√δ,
since the last bracket is ≤ C_qn^{−q} for every q, by (F1) and (2.4).

*𝒜₃ = the rest: |u| ≤ τ, |X|, |X′| ≥ ½c₁√n.* We have |p(X+u)−p(X)| ≤ Σ_{j=1}^k C(k,j)‖𝒯(X^{k−j},·)‖|u|^j and ||X′|^{−k−1}−|X|^{−k−1}| ≤ C_kn^{−(k+2)/2}|u|. With |u|^j ≤ τ^{j−1}min(|u|,τ), the Cauchy–Schwarz inequality and (3.2),
 E|g(X)−g(X′)|1_{𝒜₃} ≤ C_{k₀}(ℓτδ)^{1/2}[n^{−(k+1)/2}Σ_{j=1}^kV_{k−j}(𝒯)^{1/2}τ^{j−1}+n^{−(k+2)/2}V_k(𝒯)^{1/2}].
For j ≥ 1, V_{k−j}(𝒯) ≤ C_{k₀}n^{k/2−2}Λ^k‖𝒯‖² (for j = 1 because k−1 is odd; for k−j ≤ 1 because k ≥ 4), and V_k(𝒯) ≤ C_{k₀}n^{k/2−1}Λ^k‖𝒯‖². As ‖𝒯‖ ≤ C_kn^{k/2}, the right side is at most
 C_{k₀}(ℓτδ)^{1/2}n^{−1/2}·n^{k/4−1}Λ^{k/2}τ^{k−1} ≤ C_{k₀}n^{k/4−3/2}Λ^{k/2}ℓ^{1/2}τ^k√δ.

*(c) Sum.* a_K^{−1}Δ ≤ C_{k₀}Λ^{k/2}ℓ^{1/2}√δ·(n^{k/4−1/2}τ^{−1/2}+n^{k/4−1}τ^k)+C_{k₀}n^{1/2−k₀}√δ. Square this and multiply by E_kμ_k² ≤ C_kn^{1−k}: the first term gives n^{−k/2}τ^{−1} ≤ n^{−2−1/20}, the second one n^{−1−k/2}τ^{2k} = n^{−1−2k/5} ≤ n^{−2.6}, each times C_{k₀}Λ^{k₀}ℓδ, and the third one is negligible. For n ≥ n(k₀) the sum is ≤ ¼n^{−2−1/25}δ. With (3.1) the lemma follows. ∎

*Remark.* For Theorem 4 as stated, ‖(r_K)_k‖₂ ≤ C(nδ)^{1/2}·(powers of log n) + C‖(r_M)_k‖₂ for k = 4 would be enough. The lemma gives more, because the bad event 𝒜₁ has a small probability of the order δ/τ.

## 4. A second estimate, linear in δ in L²

**Lemma C.** Let K, M be origin-symmetric convex bodies with |K| = |M|, c·Id ≤ Cov K ≤ C·Id, cB ⊂ K, M ⊂ CnB, δ = δ(K,M) ≤ 1, and let ξ = n·log(ρ_K/ρ_M) on S. Then
 (4.1) ∫min(ξ²,1)(ρ_K^n+ρ_M^n) ≤ Cn⁵δ∫ρ_M^n.

*Proof.* Both sides are continuous in the Hausdorff metric; so we may again assume that K, M are smooth and uniformly convex. T, u, a are as in Section 2, X′ = T(X). By (2.1) E min(|u|,s)² ≤ Cℓ²δ for 0 < s ≤ 1. Note ∫ρ_K^n = ∫ρ_M^n.

*(i) The set {|ξ| > ½}.* Let ρ_M < ρ_K at w ∈ S and y = sw with (ρ_K+ρ_M)/2 ≤ s ≤ ρ_K. The gauge function ‖·‖_M has a Lipschitz constant ≤ C, because M ⊃ cB. So dist(y,M) ≥ c(‖y‖_M−1) ≥ c(ρ_K−ρ_M)/(2ρ_M) ≥ cξ/(2n). Moreover ((ρ_K+ρ_M)/2)^n ≤ (1−c)ρ_K^n if ξ > ½. As X′ ∈ M, |u| ≥ dist(X,M). So
 c∫_{ξ>1/2}ρ_K^n ≤ P(|u| ≥ c/n)·∫ρ_K^n ≤ Cn²ℓ²δ∫ρ_M^n.
In the same way, with |u| ≥ dist(X′,K) and K ⊃ cB: ∫_{ξ<−1/2}ρ_M^n ≤ Cn²ℓ²δ∫ρ_M^n. On {ξ > ½} we have ρ_M^n ≤ ρ_K^n, on {ξ < −½} ρ_K^n ≤ ρ_M^n. So the part |ξ| > ½ of (4.1) is proved.

*(ii) Boundary terms.* Let f = min(|u|,1)² on K, and for x ∈ ∂K with the outer normal ν let γ(x) = h_M(ν)−⟨T(x),ν⟩ ≥ 0. By the divergence theorem, |x| ≤ Cn and the estimate of ∇f in Section 2
 (4.2) |K|^{−1}∫_{∂K}f⟨x,ν⟩dS = E(nf(X)+⟨X,∇f(X)⟩) ≤ nE f+CnE|∇f| ≤ Cn(ℓ²δ+(E f)^{1/2}δ^{1/2}+δ) ≤ Cnℓ²δ.
By (2.2) and div T ≥ n
 (4.3) |K|^{−1}∫_{∂K}γ dS = |K|^{−1}(nV₁(K,M)−∫_K div T) ≤ n(e^{δ/n}−1) ≤ 2δ.
For x = ρ_K(w)w ∈ ∂K one has ⟨x,ν⟩dS(x) = |S|ρ_K(w)^ndσ(w), and |K| = (|S|/n)∫ρ_K^n. As ⟨x,ν⟩ ≤ Cn, (4.2) and (4.3) say
 (4.4) ∫f(ρ_K(w)w)ρ_K^ndσ ≤ Cℓ²δ∫ρ_K^n, ∫γ(ρ_K(w)w)ρ_K^ndσ ≤ Cδ∫ρ_K^n.

*(iii) The set {|ξ| ≤ ½}.* Let x = ρ_K(w)w.
 If ξ > 0, then as in (i) cξ/n ≤ dist(x,M) ≤ |u(x)|, so min(ξ²,1) ≤ Cn²f(x).
 If ξ < 0, then ρ_M(w)⟨w,ν⟩ ≤ h_M(ν) = γ(x)+⟨x,ν⟩+⟨u(x),ν⟩, that is (ρ_M−ρ_K)⟨w,ν⟩ ≤ γ(x)+|u(x)|. Here ⟨w,ν⟩ = h_K(ν)/ρ_K(w) ≥ c/n and ρ_M−ρ_K ≥ ρ_K|ξ|/n ≥ c|ξ|/n. So |ξ| ≤ Cn²(γ+|u|), and min(ξ²,1) ≤ Cn⁴(f(x)+min(γ(x),1)).
 With (4.4) ∫_{|ξ|≤1/2}ξ²ρ_K^n ≤ Cn⁴ℓ²δ∫ρ_K^n, and ρ_M^n ≤ 2ρ_K^n on this set. ∎

## 5. The case n^{−60} ≤ δ ≤ n^{1/30}

Fix k₀ = 140, p = 60. Lemma B, (2.5), (F4) and (F2) give, as E_kμ_k² ≤ Cn^{−3} for k ≥ 4,
 𝒮 ≤ Cn^{−2−1/25}δ+Cn^{−3}Σ_{4≤k≤k₀}‖(r_M)_k‖₂²+Cn^{−70} ≤ Cn^{−2−1/25}δ+Cn^{−3}(nβ)^{1−1/p}+Cn^{−70}.
With (F3) for B = 70: β ≤ C₂(n^{−2−1/25}δ+n^{−3}(nβ)^{1−1/p}+n^{−70}). If the second term in the bracket is larger than the sum of the two others, then (nβ)^{1/p} ≤ 2C₂n^{−2}, so nβ ≤ (2C₂)^{60}n^{−120}. Otherwise nβ ≤ 2C₂(n^{−1−1/25}δ+n^{−69}). So for all δ ≤ n^{1/30} and n ≥ n₀
 (5.1) nβ ≤ Cn^{−1−1/25}δ+n^{−68}.
If δ ≥ n^{−60}, then D(M) ≤ nβ ≤ n^{−1−1/30}δ.

## 6. The case δ < n^{−60}

By (5.1) nβ ≤ n^{−60}. k₀ = 140 as before.

*Step 1: M is uniformly close to a ball.* As |ρ_K^n−ρ_M^n| ≤ 2min(|ξ|,1)(ρ_K^n+ρ_M^n), the Cauchy–Schwarz inequality and Lemma C give |K△M|/|K| ≤ Cn^{5/2}√δ. With R₀ = (∫ρ_M^{n−1})^{1/(n−1)} we have ρ_M = R₀r_M^{1/(n−1)}, and by (2.4) r_M^{1/(n−1)} ≤ C; so |r_M^{n/(n−1)}−1| ≤ C|r_M−1| and |M△R₀B|/|R₀B| ≤ Cη ≤ C(nβ)^{1/2}. So the uniform probabilities on K and on R₀B differ on every set by at most C(n^{5/2}√δ+(nβ)^{1/2}) ≤ Cn^{−27.5} =: τ₁. By the argument of [B], Section 8, Step 1 (densities at 0 of the even log-concave variables ⟨·,u⟩ on K and on R₀B; c√n ≤ R₀ ≤ C√n) |G−1| ≤ C√τ₁ ≤ n^{−13} on S. Since min ψ ≤ φ ≤ ψ,
 (6.1) |ψ|, |φ| ≤ 2n^{−13}, 0 ≤ e ≤ 4n^{−13}, ½ ≤ r_M ≤ 2.

*Step 2: splitting of r_K.* Let m_K = ∫ρ_K^{n−1}, m_M = ∫ρ_M^{n−1}. By (6.1) ρ_M^{n−1} is between ½ and 2 times λ^{n−1}. Let w = (ρ_K^{n−1}−ρ_M^{n−1})/m_K and c₀ = m_M/m_K, so r_K = w+c₀r_M; let w₁ = w·1_{|ξ|≤1}, w₂ = w·1_{|ξ|>1}. On {|ξ| ≤ 1} |ρ_K^{n−1}−ρ_M^{n−1}| ≤ 2|ξ|ρ_M^{n−1}; on {|ξ| > 1} use ρ^{n−1} ≤ Cρ^n (ρ_K, ρ_M ≥ c). By (4.1), and as λ ≤ C√n, |m_K−m_M| ≤ C(n^{5/2}√δ+n⁶δ)m_M, so c₀ ≤ 2, and
 (6.2) ‖w₁‖₂² ≤ Cn⁵δ, |w₂| ≤ r_K+2r_M, ∫|w₂| ≤ Cn⁶δ.

*Step 3: the harmonics of high degree.* For bounded even f let 𝒮_>(f) = Σ_{k>k₀}E_kμ_k²‖f_k‖₂², 𝒰_>(f) = Σ_{k>k₀}E_k²μ_k²‖f_k‖₂². By monotonicity in k, with Q := ‖r_M−1‖₂²,
 𝒮_>(w₁)+𝒰_>(w₁) ≤ Cn^{−k₀}‖w₁‖₂² ≤ n^{−20}δ, 𝒮_>(r_M) ≤ Cn^{−3}Q, 𝒰_>(r_M) ≤ Cn^{−2}Q.
For w₂ we use [B], Lemma 3: E_kμ_k² = Σ_{j≥k/2}b_jλ_{k,j} with 0 < b_j ≤ Cn√j, λ_{k,j} ≥ 0, λ_{k,j} = 0 for k > 2j, and Σ_kλ_{k,j}‖f_k‖₂² = ∬f(v)f(v′)⟨v,v′⟩^{2j}. All terms are nonnegative, and E_k ≤ 4j²n if λ_{k,j} ≠ 0. So with t = ⟨v,v′⟩
 𝒮_>(w₂)+𝒰_>(w₂) ≤ Σ_{j>k₀/2}(1+4j²n)b_j∬w₂(v)w₂(v′)t^{2j} ≤ C∬|w₂(v)||w₂(v′)|n²t^{k₀+2}(1−t²)^{−7/2}
 ≤ Cn²·∫|w₂|·sup_v∫(r_K+2r_M)(v′)t^{k₀+2}(1−t²)^{−7/2}dσ(v′) ≤ Cn²·n⁶δ·n^{−(k₀+2)/2} ≤ n^{−20}δ,
by (6.2), (F1′) and r_M ≤ 2.

*Step 4: a linear system.* From Step 3, Lemma B (with ‖(r_M)_k‖₂² ≤ Q) and E_k ≤ Cn for k ≤ k₀:
 (6.3) 𝒮 ≤ C(n^{−2−1/25}δ+n^{−3}Q), 𝒰 ≤ C(n^{−1−1/25}δ+n^{−2}Q).
By (F3), (6.1) and ∫e² ≤ 4n^{−13}β: β ≤ C𝒮+C∫e|ΔG| ≤ C𝒮+C(n^{−13}β)^{1/2}𝒰^{1/2}, so
 (6.4) β ≤ C(𝒮+n^{−13}𝒰).
Let g = (n−1)(φ−∫φ). By (6.1) |g| ≤ 1, r_M = e^g/∫e^g and ∫e^g ≥ 1. So Q ≤ ∫(e^g−1)² ≤ 3∫g² ≤ 3n²Var φ. Here φ = −log G−e, Var(log G) ≤ 4∫(G−1)² = 4Σ_{k≥4}μ_k²‖(r_K)_k‖₂² ≤ 𝒮/n, and Var e ≤ ∫e² ≤ 4n^{−13}β. So
 (6.5) Q ≤ C(n𝒮+n^{−11}β).
Insert (6.3) and (6.4) in (6.5): Q ≤ Cn^{−1−1/25}δ+Cn^{−2}Q. For n ≥ n₀ this gives Q ≤ Cn^{−1−1/25}δ, then 𝒮 ≤ Cn^{−2−1/25}δ, 𝒰 ≤ Cn^{−1−1/25}δ, β ≤ Cn^{−2−1/25}δ, and D(M) ≤ nβ ≤ n^{−1−1/30}δ. ∎

## 7. Theorem 4

**Theorem 4⁺.** *There is an absolute constant n₀ such that for n ≥ n₀ and every origin-symmetric convex body K ⊂ ℝⁿ, with M = (IK)°:* D(M) ≤ n^{−1−1/40}·δ(K,M).

This is the summary of Sections 1 (large δ), 5 and 6. As n^{−1/40} ≤ (log n)⁵, it contains the inequality of Theorem 4 for n ≥ n₀ with any C ≥ 1.

*Equality in Theorem 4.* Let D(M) = (C(log n)⁵/n)δ(K,M). By Theorem 4⁺ and C(log n)⁵ > n^{−1/40} this is only possible if δ(K,M) = 0 = D(M). By the equality case of the Blaschke–Santaló inequality M is an ellipsoid; by the equality case of Minkowski's inequality K is homothetic to M, so K is an ellipsoid. Conversely, for an ellipsoid K = AB we have M = |det A|^{−1}κ_{n−1}^{−1}K, and both sides are 0. ∎

## 8. Corollary 5

Let ε_n = n^{−1−1/40} (or C(log n)⁵/n); for n ≥ n₀ ε_n < 1. Note h_M = 1/A for M = (IK)°, and M° = IK.

*(a)* If h_KA = c, then K = cM, δ(K,M) = 0, so D(M) = 0, M is an ellipsoid, and K = cM too.

*(b)* Let dS_K = cA^{n+1}dθ, dθ the Lebesgue measure on S. Then V₁(K,M) = (1/n)∫A^{−1}·cA^{n+1}dθ = c|IK|. By |K| = (1/n)∫h_KcA^{n+1}dθ and Hölder's inequality with the exponents (n+1)/n and n+1,
 |IK| = (1/n)∫(h_KA^{n+1})^{n/(n+1)}h_K^{−n/(n+1)}dθ ≤ (|K|/c)^{n/(n+1)}|K°|^{1/(n+1)}, that is c^n|IK|^{n+1} ≤ |K|^n|K°|.
Hence
 δ(K,M) = log(c^n|IK|^n/(|K|^{n−1}|M|)) ≤ log(|K||K°|/(|IK||(IK)°|)) = D(M)−D(K) ≤ D(M).
With Theorem 4: D(M) ≤ ε_nδ(K,M) ≤ ε_nD(M), so D(M) = 0, and IK is an ellipsoid. There is an ellipsoid F with IF = IK, because I(AB) = |det A|κ_{n−1}A^{−T}B and every ellipsoid has this form (n ≥ 3). So R(ρ_K^{n−1}) = R(ρ_F^{n−1}), and since R is injective on even continuous functions, K = F.

*(c)* The assumption is C₁h_M ≤ h_K ≤ C₂h_M, so C₁M ⊂ K ⊂ C₂M, |K| ≤ C₂^n|M|, and V₁(K,M) ≤ (1/n)∫(h_K/C₁)dS_K = |K|/C₁. So δ(K,M) ≤ log(|K|/(C₁^n|M|)) ≤ n·log(C₂/C₁), and
 D((IK)°) ≤ ε_n·n·log(C₂/C₁), which is C(log n)⁵log(C₂/C₁), and with Theorem 4⁺ even n^{−1/40}log(C₂/C₁). ∎

## 9. An addition: small δ (not among the statements)

**Theorem 4⁺⁺.** *There are absolute constants C₃, n₀ such that for n ≥ n₀ and δ = δ(K,M) ≤ 1:* D(M) ≤ (log n)^{C₃}·(δ/n²+δ²/n).

*Proof.* Only the event 𝒜₁ in Lemma B has to be treated more carefully, now with τ = 2ℓ. By (2.1) P(𝒜₁) ≤ Cδ. Write p(X) = E p(X)+(p(X)−E p(X)). By (3.2) |E p(X)| ≤ C_{k₀}n^{k/4−1/2}Λ^{k/2}‖𝒯‖, and by the Poincaré inequality Var p(X) ≤ k²ΛV_{k−1}(𝒯) ≤ C_{k₀}n^{k/2−2}Λ^k‖𝒯‖², because k−1 is odd. So with (F1), Hölder's inequality and Carbery–Wright
 E|g(X)|1_{𝒜₁} ≤ |E p(X)|·E|X|^{−k−1}1_{𝒜₁}+C_kn^{−(k+1)/2}(Var p(X))^{1/2}P(𝒜₁)^{1/2} ≤ C_{k₀}Λ^{k/2}(n^{k/4−1}δ+n^{k/4−3/2}√δ)+n^{−k₀}√δ;
here E|X|^{−k−1}1_{𝒜₁} ≤ C_kn^{−(k+1)/2}P(𝒜₁)+C_qn^{−q}P(𝒜₁)^{1/2}, by splitting at |X| = c₁√n. By (3.3) E|g(X′)|1_{𝒜₁} ≤ Cn^{−1/2}√δ. The estimates on 𝒜₂ and 𝒜₃ stay, with τ = 2ℓ. After multiplication by a_K^{−1} ≤ C√n, squaring, and multiplication by E_kμ_k² ≤ C_kn^{1−k}, we get for even 4 ≤ k ≤ k₀
 (9.1) E_kμ_k²‖(r_K)_k‖₂² ≤ H+C_{k₀}n^{1−k}‖(r_M)_k‖₂², H := (log n)^{C}(n^{−3}δ+n^{−2}δ²).
Use (9.1) in place of Lemma B in Sections 5 and 6. In Section 5 one gets nβ ≤ C nH+n^{−68}, and n^{−68} ≤ n^{−8}δ if δ ≥ n^{−60}. In Section 6 the term n^{−2−1/25}δ in (6.3) becomes H+n^{−20}δ ≤ 2H, and Q ≤ CnH, β ≤ CH as before. ∎

*The order for δ → 0 is right up to the logarithm.* Let log ρ_K = εY, Y ∈ ℋ_k, k ≥ 4 even, ε → 0, and κ = (n−1)μ_k. Then log h_M = const−κεY+O(ε²), and to the second order
 δ(K,M) = (n/2)(E_k−n+1)(1+κ)²ε²‖Y‖₂², D(M) = (n/2)(E_k−2n)κ²ε²‖Y‖₂²
(the first formula because the second variation of δ(K,M) depends only on log h_K−log h_M). For k = 4, κ = 3/(n+1), the quotient D(M)/δ(K,M) tends to 6/((n+3)(n+4)). The tests below are compatible with D(M) ≤ Cδ(K,M)/n² for all K (with C ≥ 9/log 2, if the formal limit in test 3 is right). This is not proved.

## 10. Tests (evidence only; programs in `code_blind_A3/`)

All bodies are invariant under O(p)×O(q), n = p+q; G, h_M, ρ_M, V₁(K,M) are one-dimensional integrals or minima. V₁(K,K) = |K| holds to 14 digits, and for ellipsoids δ and D(M) vanish up to 3·10^{−12}.
1. *Second order* (`check_second_order.py`): log ρ_K = ε·(zonal harmonic of degree k), n = 8, 12, 20, k = 4, 6, 8, ε → 0. The formulas of Section 9 for δ(K,M) and D(M) hold with quotients 1.000 ± 0.004, and the deviations for ε and −ε cancel.
2. *Named bodies* (`check_ratio.py`), n = 12, 20, 50, 200, q = 1, 2, n/2: small perturbations of the ball, ℓ_{1.5}- and ℓ₄-sums, products of two balls. n²D(M)/δ(K,M) is between 0.05 and 7.9; for small perturbations of degree 4 it is 5.80 to 5.85 for n = 200 (6n²/((n+3)(n+4)) = 5.795).
3. *Further bodies* (`check_more.py`): ℓ_r-sums with r = 1, 1.1, 1.2, 1.5, 2.5, 4, 8 and random ℓ₄-combinations of such sums with random sizes, n = 12, 20, 50, 100, 200, q = 1, 2, n/2; 201 bodies. For 200 of them the two positions of item 4 agree within 2 %; for the exception (ℓ₈-sum, n = 200, q = 2) they give n²D/δ = 0.79 and 0.75. The largest value of n²D/δ is 6.24, 8.02, 10.49, 11.62, 12.27 in these five dimensions, always for the ℓ₁-sum with q = n/2. For this family the angle has a Gaussian limit: z = √(2n)(θ−π/4) has the law N(0,1) under σ and N(0,2) under r_K. A formal computation gives n²D(M) → 9/2, δ(K,M) → ½log 2, n²D/δ → 9/log 2 ≈ 12.98; the program gives 4.456, 0.3481, 12.80 for n = 800.
 In all cases of items 2 and 3 D(M) ≤ n^{−1−1/40}δ(K,M) holds, already for n = 12.
4. *An apparent contradiction, explained.* In a first run of test 3 a double cone with n = 200 gave n²D/δ ≈ 3·10⁴. D(M) and δ(K,M) are invariant under diag(I_p,τI_q), but the program gave different values for the same body in different positions: the quadrature fails for very flat bodies. Now every body is first put into the position with (r_K)₂ = 0 and is computed in two positions; the double cone has n²D/δ = 7.50. `check_invariance.py` does the same for the ℓ_r-sums and products of test 2, in three positions: D(M) and δ(K,M) agree within 0.4 %, for one body (ℓ_{1.5}-sum, n = 200, q = 1) within 1.1 %.

## 11. Literature (searched 12:30–12:32 PT, after the proofs of Sections 2–8 were on file at 12:30 PT; two web searches, five arXiv queries; no result came from a copy of this repository)

- *The transport proof of Minkowski's and the Brunn–Minkowski inequality* and its use for stability: A. Figalli, F. Maggi, A. Pratelli, Invent. Math. 182 (2010), 167–211 (quantitative Wulff inequality; constant of the order n⁷; trace inequality), and Ann. Inst. H. Poincaré Anal. Non Linéaire 26 (2009), 2511–2519. The estimates (2.2), (2.3), the L¹ bound for u and the use of boundary terms are in their spirit.
- *Stability that does not deteriorate with the dimension:* R. Eldan, B. Klartag, *Dimensionality and the stability of the Brunn–Minkowski inequality*, arXiv:1110.6584: if |(K+T)/2| ≤ R(|K||T|)^{1/2}, K isotropic, then W₂(μ_K,μ_T) ≤ C√n·n^{−1/4}σ_n^{1/2}R^{5/2}; also by the Brenier map. Lemma A is a statement of this kind for a small deficit δ, linear in δ, with a truncated distance. I did not find it in this form.
- *The combination* with (IK)°, that is an inequality D((IK)°) ≤ ε_nδ(K,(IK)°), was not found; nor any common treatment of the fifth and the eighth problem in high dimensions. For Problem 8 only the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin 2021) and results of this collection are known to me.
- *Information.* A preprint of October 2026 claims that the Cheeger constant of isotropic log-concave measures is bounded below by an absolute constant (Z. Song, X. Zhang, arXiv:2610.01447v3; unrefereed; not checked here). If it is correct, all powers of log n in this report and in [A], [B] can be replaced by constants. Nothing here uses it.
- *Verdict:* Theorem 4, Theorem 4⁺ and Corollary 5(b), (c) are new as far as I can tell.

## 12. Where the hypotheses enter

- *n ≥ n₀:* E₄μ₄² ≤ Cn^{−3}, ε_n < 1. For n = 2 Theorem 4 is false: M is a multiple of K° turned by a right angle, so for Radon curves δ(K,M) = 0 and D(M) > 0 in general.
- *Klartag's theorem* is used twice: as a Poincaré inequality (Λ) and as an L¹ inequality (ℓ). For Theorem 4⁺ any bounds Λ, ℓ = n^{o(1)} are enough.
- *Not used* from the list of black boxes: gradient bounds for the Neumann heat equation. The truncation in Lemma A replaces them.
- *No constant is computed.* k₀ = 140, p = 60 and the exponents 60, 1/20, 1/30, 1/40 are fixed numbers, so n₀ is an absolute constant.
