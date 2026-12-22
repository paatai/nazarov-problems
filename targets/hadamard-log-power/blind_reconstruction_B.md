Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): lacunary series and the power of the logarithm

Statements file: `targets/hadamard-log-power/blind_statements_A.md` (only file of the folder read; read at 01:02 PT, Tuesday 22 December 2026).
Started 01:02 PT. **First version** (work in progress).

## Verdict table (first version)

| Claim | Verdict so far |
|---|---|
| Theorem 1, E an arc, or a finite union of arcs of length ≥ |E|^C | proved here (Section 2) |
| Theorem 1, E an arbitrary measurable set | NOT YET RECONSTRUCTED; equivalent to a small-ball estimate (Section 3) |
| Corollary 2 | VALID, given Theorem 1 (Section 4) |
| Remark 3 | VALID (Section 5) |
| Proposition 4 | not yet; what is proved so far is in Section 6 |

Notation: L = log(2/|E|), ‖·‖ = ‖·‖_{L²(T)}, X = {f ∈ L²(T) : spec f ⊂ Λ₀}. C, c depend on q only and may change. If f = Σ_{n∈Λ₀} c_n e_n then ‖f‖² = Σ|c_n|².

## 1. Facts used

(F1) *Turán–Nazarov inequality* (statements file): sup_I|p| ≤ (C|I|/|E|)^{n−1} sup_E|p| for p(t) = Σ_{k=1}^n c_k e^{iλ_kt}, λ_k real, E ⊂ I measurable. L² form: with E' = {t ∈ E : |p(t)|² ≤ 2|E|^{−1}∫_E|p|²}, |E'| ≥ |E|/2, so
 sup_I|p|² ≤ 2(2C|I|/|E|)^{2(n−1)} |E|^{−1}∫_E|p|².  (1.1)
(F2) *Representations of differences.* There is R = R(q) such that every integer d ≠ 0 has at most R representations d = n − m with n, m ∈ Λ₀. (Proof: if n > m > 0 then d ≥ (1−1/q)n, so n ∈ [d, dq/(q−1)]; if n > 0 > m then max(n,|m|) ∈ [d/2,d]; similarly for negative elements; and at most 2 representations involve 0. Each of these ranges contains at most 1 + log_q(range ratio) elements of Λ₀.) Moreover, if |n| ≤ N < |n'|, n, n' ∈ Λ₀ and n' ≠ −n... then |n − n'| ≥ (1−1/q)|n'|.

## 2. Theorem 1 for sets that are unions of not too short arcs

**Proposition 2.1.** Let E be a disjoint union of finitely many arcs of length ≥ ℓ, |E| = δ, and Λ := log(2/ℓ). Then for all f ∈ X
 ∫_T|f|² ≤ exp(C(q)·L·(L+Λ)) ∫_E|f|².
In particular Theorem 1 holds for every E that contains an arc of length ≥ |E|^{C₁} (constant C(q)(1+C₁)²), e.g. for every arc.

*Proof.* We may assume that every arc has length in [ℓ,2ℓ) (cut the longer ones). Let J₁,…,J_M be the arcs, centred at θ_i, |J_i| = 2h_i, h_i ∈ [ℓ/2,ℓ).
*The weight.* Let r ∈ N and let ψ_i be the r-fold convolution of the probability density on [−h_i/(4r),h_i/(4r)] that is constant; ψ_i ≥ 0 is supported in [−h_i/4,h_i/4]. Put w_i = 1_{[θ_i−3h_i/4,θ_i+3h_i/4]}*ψ_i and w = Σ_iw_i. Then 0 ≤ w ≤ 1_E, w = 1 on J_i' := [θ_i−h_i/2,θ_i+h_i/2], ŵ(0) ≥ δ/2, and since |sin x/x| ≤ min(1,1/|x|), for |m| ≥ D := 8r/ℓ (so that 2π(h_i/(4r))|m| ≥ 2π)
 |ŵ(m)| ≤ Σ_i(1/(π|m|))·(2π)^{−r} ≤ (2ℓ)^{−1}2^{−r}|m|^{−1}.  (2.1)
(M ≤ 1/ℓ.)
*Splitting.* Let N = ⌈Dq/(q−1)⌉, P = Σ_{n∈Λ₀,|n|≤N}c_ne_n, h = f−P. If n, n' ∈ Λ₀, n ≠ n', and max(|n|,|n'|) > N, then |n−n'| ≥ (1−1/q)N ≥ D: for elements of the same sign |n| ≤ |n'|/q if |n| < |n'|; for opposite signs |n−n'| = |n|+|n'|; and if one of them is 0 this is trivial. So by (F2) and (2.1) the matrices W = (ŵ(n'−n))_{n≠n',|n|,|n'|>N} and W' = (ŵ(n'−n))_{|n|≤N<|n'|} satisfy
 ‖W‖²_{HS}, ‖W'‖²_{HS} ≤ RΣ_{|d|≥D}|ŵ(d)|² ≤ Rℓ^{−2}4^{−r}Σ_{d≥D}d^{−2} ≤ Rℓ^{−1}4^{−r} =: κ².
Hence ∫w|h|² ≥ ŵ(0)‖h‖²−κ‖h‖² and |∫wPh̄| ≤ κ‖P‖‖h‖.
*The low part.* P has at most M_P := 2(1+log_qN)+1 terms. By (1.1) with I = [θ_1−1/2,θ_1+1/2] (an interval of length 1) and the set ∪_iJ_i' of measure ≥ δ/2,
 ∫w|P|² ≥ ∫_{∪J_i'}|P|² ≥ (δ/4)(4C/δ)^{−2M_P}sup_T|P|² ≥ ε‖P‖², ε := exp(−C'(1+M_P)L).
*Conclusion.* Since ∫w|f|² = ∫w|P|²+∫w|h|²+2Re∫wPh̄, if κ ≤ δ/8 and 2κ² ≤ εδ/8 we get
 ∫_E|f|² ≥ ∫w|f|² ≥ ε‖P‖²+(3δ/8)‖h‖²−2κ‖P‖‖h‖ ≥ (ε/2)‖P‖²+(δ/8)‖h‖² ≥ min(ε/2,δ/8)‖f‖².
Now M_P ≤ C(q)(Λ+log r), so ε ≥ exp(−C(q)(Λ+log r)L), and 4^{−r}R/ℓ ≤ εδ/16 holds for r = ⌈C''(q)L(L+Λ)⌉ if C''(q) is large (then log r ≤ C(q)(L+Λ) and ε ≥ exp(−C(q)L(L+Λ))). ∎

*Remark.* For E a union of arcs of length ≥ ℓ the loss is exp(−CL(L+log(1/ℓ))): it is of the right order if ℓ ≥ |E|^{C₁}, but for very short arcs the number of frequencies |n| ≤ 1/ℓ that must be treated by the Turán inequality is too large. This is the difficulty for general E.

## 3. Theorem 1 is equivalent to a small-ball estimate

Let m_f(t) = |{θ : |f(θ)| < t‖f‖}|. Theorem 1 holds for all measurable E if and only if m_f(t) ≤ C₁exp(−c₁(log(1/t))^{1/2}) for all f ∈ X∖{0}, 0 < t ≤ 1, with C₁, c₁ > 0 depending on q only.
*Proof.* (⇒) Let ‖f‖ = 1 and E = {|f| < t}, |E| > 0. Theorem 1 gives 1 ≤ exp(CL²)t²|E| ≤ exp(CL²)t², so L ≥ (2log(1/t)/C)^{1/2}.
(⇐) Let ‖f‖ = 1, η = |E|^{−1}∫_E|f|². Then |{θ∈E : |f|² ≥ 2η}| ≤ |E|/2, so |{|f| < (2η)^{1/2}}| ≥ |E|/2. If 2η ≥ 1 there is nothing to prove; otherwise |E|/2 ≤ C₁exp(−c₁(½log(1/(2η)))^{1/2}), so log(1/(2η)) ≤ 2c₁^{−2}log²(2C₁/|E|), and η ≥ ½exp(−CL²). ∎
So it is enough to consider the sublevel sets of f itself.

## 4. Corollary 2 (given Theorem 1)

Let ‖f‖ = 1. By Section 3, |{log(1/|f|) > s}| ≤ 2exp(−c s^{1/2}) for s ≥ 0, c = (2/C(q))^{1/2} (this also shows f ≠ 0 a.e.). So for p ≥ 1
 ∫(log^+(1/|f|))^p = ∫_0^∞ps^{p−1}|{log(1/|f|) > s}|ds ≤ 2p∫_0^∞s^{p−1}e^{−c√s}ds = 4p Γ(2p)c^{−2p} = 2Γ(2p+1)c^{−2p} ≤ 2(2p/c)^{2p}.
For y = log x ≥ 0, y^p ≤ (p/(2e))^pe^{2y}; so ∫(log^+|f|)^p ≤ (p/(2e))^p∫|f|² ≤ p^{2p}. Hence ∫|log|f||^p ≤ 2(2p/c)^{2p}+p^{2p} ≤ (C'(q)p)^{2p}. ∎

## 5. Remark 3 (the power 2 is necessary, for arcs)

Let K ≥ 2, x_j = 2^j (1 ≤ j ≤ K), a_j = ∏_{l≠j}(x_j−x_l)^{−1}, f(θ) = Σ_{j=1}^Ka_je(2^jθ); spec f ⊂ {2^k : k ≥ 1}. For r ≥ 0, Σ_ja_jx_j^r equals 0 if r ≤ K−2 and h_{r−K+1}(x₁,…,x_K) if r ≥ K−1 (divided differences of x^r; h_s is the complete homogeneous symmetric polynomial), and h_s ≤ binom(s+K−1,K−1)2^{Ks}. So for |θ| ≤ 2^{−K}
 |f(θ)| = |Σ_{r≥K−1}(2πiθ)^r h_{r−K+1}(x)/r!| ≤ 2^{−K(K−1)}Σ_{r≥K−1}(2π)^r binom(r,K−1)/r! = 2^{−K(K−1)}(2π)^{K−1}e^{2π}/(K−1)!.
On the other hand ‖f‖ ≥ |a₁| = ∏_{l=2}^K(2^l−2)^{−1} ≥ 2^{−(K(K+1)/2−1)}. For the arc E = [−2^{−K},2^{−K}], |E| = 2^{1−K}, log(2/|E|) = K log 2, and
 ∫_E|f|² / ∫_T|f|² ≤ 2^{1−K}·2^{−2K(K−1)}(2π)^{2K−2}e^{4π}((K−1)!)^{−2}·2^{K(K+1)−2} = 2^{−K²+2K−1}(2π)^{2K−2}e^{4π}((K−1)!)^{−2} ≤ 2^{−K²/2}
for K ≥ K₀. So if ∫_T|f|² ≤ exp(C log^κ(2/|E|))∫_E|f|² held for all arcs, then K²/2·log 2 ≤ C(K log 2)^κ for all K ≥ K₀, and κ ≥ 2. ∎

## 6. Proposition 4: what is proved so far

Let A be the compression of multiplication by 1_E to X: ⟨Af,f⟩ = ∫_E|f|². In the basis (e_n)_{n∈Λ₀} its matrix is (\hat 1_E(n−m)). A − |E|·Id is Hilbert–Schmidt: by (F2) its HS norm squared is ≤ RΣ_{d≠0}|\hat 1_E(d)|² ≤ R|E|. So below |E| the spectrum of A consists of eigenvalues, and V := the span of the eigenvectors with eigenvalues < |E|/2 is finite-dimensional, with ∫_E|g|² ≥ ½|E|‖g‖² for g ⊥ V, and dim V ≤ 4R/|E|. The claim is dim V ≤ D log(2/|E|). (In progress: a bound by a power of the logarithm follows from the Λ(p) property of the difference set Λ₀ − Λ₀ with a constant that is polynomial in p.)

## 7. Numerical tests (evidence only)

`code_blind_B/product_sets.py` (120 digits): Λ₀ = {2^k : 1 ≤ k ≤ K}, E = {θ : the binary digits ω_p of θ are 0 for p ∈ P}, |E| = 2^{−|P|}. The smallest eigenvalue λ of the Gram matrix (∫_E e_{n−m}) satisfies −log(λ/|E|)/L² ≈ 1.18 for an arc of length 2^{−8}, 1.52 for the union of 16 arcs of length 2^{−12} at the points j/16 (this is an arc in the variable 16θ), 0.52 for two separated runs of 4 constrained digits, and it tends to 0 when the constrained digits are pairwise non-adjacent. So the loss looks like exp(−c Σ(length of a run)²), and consecutive constrained scales (arcs) are the worst case.
`code_blind_B/search_worst_set.py` (double precision): alternating minimisation over sets E that are unions of 2^{J−m} dyadic intervals of length 2^{−J} (J ≤ 10, m ≤ 4), started from arcs, periodic arrangements and random sets, found no set with −log(λ/|E|)/L² > 1.31; the worst sets found are periodic arrangements of arcs. No indication of a counterexample to Theorem 1.
