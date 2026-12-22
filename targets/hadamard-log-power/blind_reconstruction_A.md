Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): lacunary series and the power of the logarithm

Work started 21 December 2026, 23:24 PT. Written from `blind_statements_A.md` alone. Sections 1, 2 and Proposition 3.1 were on file at 00:18 PT on 22 December, before the literature search. Proposition 3.2 and Sections 4–6 were added afterwards; Proposition 3.2 uses nothing from the literature found.

## 0. Verdict table

| Claim | Verdict | Comment |
|---|---|---|
| Theorem 1 | **NOT RECONSTRUCTED** for arbitrary measurable E | proved (Propositions 3.1, 3.2) when E contains an arc, or a union of arcs of lengths ≥ |E|^A on at least half of its measure; no gap in the claim found |
| Corollary 2 | **equivalent to Theorem 1** (Section 2), so also not reconstructed | the implication Theorem 1 ⇒ Corollary 2 is VALID, and the converse holds, up to constants |
| Remark 3 | **VALID**, proved (Section 1) | explicit example, minimum ≤ e^{8π}2^{−N²} on an arc of length 2^{−N} |
| Proposition 4 (optional) | proved for the sets of Proposition 3.2; open for arbitrary E | |

No correction to the statements is suggested. The smallest missing step is in Section 4.

Prior knowledge: I know the theorem of F. Nazarov, A. Nishry, M. Sodin for Rademacher Fourier series with the power 6 (St. Petersburg Math. J. 2014, arXiv:1301.0529). I do not know a power-2 version of it from earlier work.

## 1. Remark 3 (proved)

Let N ≥ 1, x_k = 2^k for k = 1,…,N+1 and c_k = Π_{l≠k}(x_k − x_l)^{−1}. For a polynomial P of degree ≤ N, Σ_k c_kP(x_k) is the divided difference P[x_1,…,x_{N+1}], that is, the coefficient of x^N in P. So Σ_k c_kx_k^j = 0 for 0 ≤ j < N, and Σ_k c_kx_k^j = h_{j−N}(x_1,…,x_{N+1}) for j ≥ N, where h_m is the complete homogeneous symmetric polynomial; it has C(m+N,N) monomials, so 0 ≤ h_m ≤ C(m+N,N)x_{N+1}^m.

The function p(θ) = Σ_k c_ke(x_kθ) has its spectrum in {2^k : k ≥ 1}. Expanding the exponentials, for |θ| ≤ δ,

  |p(θ)| = |Σ_{j≥N}(2πiθ)^jh_{j−N}/j!| ≤ Σ_{m≥0}(2πδ)^{N+m}x_{N+1}^m/(N! m!) = (2πδ)^Ne^{2πδx_{N+1}}/N!.

Let δ = 1/x_{N+1} = 2^{−N−1} and I = [−δ,δ], so |I| = 2^{−N}. Then |p| ≤ e^{2π}(2π)^N2^{−N(N+1)}/N! on I. On the other hand ‖p‖² ≥ |c_1|², and |c_1| = Π_{l=2}^{N+1}(2^l − 2)^{−1} ≥ 2^{−(N+1)(N+2)/2+1}. Since (2π)^{2N}/(N!)² ≤ e^{4π},

  ∫_I|p|² ≤ |I| sup_I|p|² ≤ e^{8π}2^{−N²}‖p‖².

As log(2/|I|) = (N+1) log 2, the quotient ‖p‖²/∫_I|p|² is at least e^{−8π}exp(log²(2/|I|)/(4 log 2)) for N ≥ 1. For every γ < 2 and every C this exceeds exp(C log^γ(2/|I|)) if N is large. So the power 2 in Theorem 1 cannot be lowered, even for arcs. ∎

(The same example shows that the power 2 is needed in the sup-norm version, too.)

## 2. Corollary 2 and its equivalence with Theorem 1

**Theorem 1 ⇒ Corollary 2.** Let f ∈ X (see Section 3), ‖f‖ = 1, 0 < t < 1, E_t = {|f| < t}, a = |E_t| > 0. Theorem 1 gives 1 ≤ exp(C log²(2/a))∫_{E_t}|f|² ≤ exp(C log²(2/a)) t², so log(2/a) ≥ (2 log(1/t)/C)^{1/2}. Hence

  |{|f| < t}| ≤ 2 exp(−c(log(1/t))^{1/2}), c = (2/C)^{1/2}. (2.1)

In particular f ≠ 0 almost everywhere. For p ≥ 1 split ∫|log|f||^p at |f| = 1. For x ≥ 1, (log x)^p ≤ (p/(2e))^px², so the part |f| ≥ 1 is at most (p/(2e))^p. For the part |f| < 1, by (2.1) with t = e^{−s},

  ∫_{|f|<1}(log(1/|f|))^p = ∫_0^∞ps^{p−1}|{|f| < e^{−s}}|ds ≤ 2p∫_0^∞s^{p−1}e^{−cs^{1/2}}ds = 4pc^{−2p}Γ(2p) ≤ 4p(2p/c)^{2p}.

As 4p ≤ 4^p, the sum is ≤ (C′p)^{2p} for all p ≥ 1, with C′ depending on C only. ∎

**Corollary 2 ⇒ Theorem 1.** By Chebyshev's inequality |{|f| < t}| ≤ (C′p)^{2p}(log(1/t))^{−p}. With p = (log(1/t))^{1/2}/(eC′) (if this is ≥ 1) the right-hand side is e^{−2p}. So (2.1) holds, up to constants, for small t; for |E| = ε choose t = exp(−C″log²(4/ε)) such that |{|f| < t}| ≤ ε/2. Then ∫_E|f|² ≥ t²ε/2 ≥ exp(−C‴log²(2/ε))‖f‖². ∎

So Theorem 1 and Corollary 2 are the same statement up to the constants, and both say that a lacunary series with norm 1 is smaller than t only on a set of measure exp(−c(log(1/t))^{1/2}).

## 3. Theorem 1 when E contains an arc (proved)

**Proposition 3.1.** For every q > 1 there is C(q) such that ∫_E|f|² ≥ exp(−C(q)log²(2/ℓ))‖f‖² for every f ∈ X and every measurable E that contains an arc of length ℓ ∈ (0,1).

Here X = {f ∈ L²(𝕋) : spec f ⊂ Λ₀}. In particular Theorem 1 holds for arcs.

**Tools.** (T) F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, Theorem 1.4 (checked in the source, p. 14): if p(z) = Σ_{k=1}^nc_kz^{m_k} with distinct integers m_k and E ⊂ 𝕋 is measurable, then Σ|c_k| ≤ (14/|E|)^{n−1}sup_E|p|. Consequence (T₂): for every measurable F with |F| > 0, ∫_F|p|² ≥ (|F|/2)(|F|/28)^{2n−2}‖p‖². Indeed, the set F′ = {θ ∈ F : |p|² ≤ 2|F|^{−1}∫_F|p|²} has |F′| ≥ |F|/2 by Chebyshev's inequality, and ‖p‖ ≤ Σ|c_k| ≤ (28/|F|)^{n−1}(2|F|^{−1}∫_F|p|²)^{1/2}.

(A) Elementary facts on Λ₀, with κ = 1 − 1/q. (a) |m − m′| ≥ κ max(|m|,|m′|) for distinct m, m′ ∈ Λ₀: if 0 < m < m′, then m ≤ m′/q; if the signs differ (or one of them is 0), |m − m′| ≥ max. (b) #{m ∈ Λ₀ : |m| ≤ x} ≤ 3 + 2 log_q x for x ≥ 1. (c) If φ ≥ 0 is non-increasing and M ≥ 1, then Σ_{m∈Λ₀,|m|>M}φ(|m|) ≤ 2Σ_{j≥0}φ(Mq^j), because the j-th positive element above M is > Mq^{j−1}, and the same for the negative ones.

**The weight.** Let I = [θ₀ − ℓ/2, θ₀ + ℓ/2] ⊂ E, k ≥ 1 an integer, a = ℓ/(8k), ρ = (2a)^{−1}1_{[−a,a]}, J = [θ₀ − 3ℓ/8, θ₀ + 3ℓ/8] and β = 1_J ∗ ρ^{∗k}. Then 0 ≤ β ≤ 1_I, β = 1 on I′ = [θ₀ − ℓ/4, θ₀ + ℓ/4], and for d ≠ 0

  |β̂(d)| = |1̂_J(d)|·|sin(2πad)/(2πad)|^k ≤ b(|d|), b(x) := (πx)^{−1}(4k/(πℓx))^k.

Let M = 8ek/(πκℓ) and S = {m ∈ Λ₀ : |m| ≤ M}, n = #S ≤ 3 + 2log_qM. For x ≥ M one has 4k/(πℓκx) ≤ (2e)^{−1}M/x, hence b(κx) ≤ (πκx)^{−1}(2e)^{−k}(M/x)^k.

**Proof.** Write f = p + g with spec p ⊂ S and spec g ⊂ N = Λ₀∖S, and Q(h) = ∫β|h|² ≤ ∫_E|h|². With ∫βe_m\bar e_{m′} = β̂(m′ − m):

(i) By (T₂) on I′: Q(p) ≥ ∫_{I′}|p|² ≥ τ‖p‖², τ = (ℓ/4)(ℓ/56)^{2n−2}. (If S = ∅, then p = 0 and only (ii) is needed.)

(ii) Q(g) = (∫β)‖g‖² + Σ_{m≠m′∈N}ĝ(m)\overline{ĝ(m′)}β̂(m′−m), and ∫β = 3ℓ/4. By Cauchy–Schwarz the double sum is at most H₁‖g‖², H₁² = Σ_{m≠m′∈N}|β̂(m′−m)|². By (a), |m′ − m| ≥ κ max(|m|,|m′|) ≥ κM. The function (3 + 2log_qx)b(κx)² is decreasing for x ≥ e, and M ≥ 8e/π > e. So by (b), (c) and the bound for b,

  H₁² ≤ 2Σ_{m′∈N}(3 + 2log_q|m′|)b(κ|m′|)² ≤ C₁(q)(1 + log M)e^{−2k}M^{−2}.

(iii) |∫βp\bar g| ≤ H₂‖p‖‖g‖ with H₂² = Σ_{m∈S,m′∈N}|β̂(m′−m)|² ≤ n·2Σ_{j≥0}b(κMq^j)² ≤ C₂(q)n e^{−2k}M^{−2}.

If H₁ ≤ ℓ/4 and H₂² ≤ τℓ/8, then Q(g) ≥ (ℓ/2)‖g‖² and 2H₂‖p‖‖g‖ ≤ (τ/2)‖p‖² + (ℓ/4)‖g‖², so

  ∫_E|f|² ≥ Q(f) ≥ (τ/2)‖p‖² + (ℓ/4)‖g‖² ≥ (τ/2)‖f‖².

Since M ≥ 1/ℓ, both conditions follow from 2k ≥ (2n − 2)log(56/ℓ) + log(C₃(q)n(1 + log M)). With L = log(2/ℓ) and k = ⌈C₄(q)L²⌉ we have log M ≤ L + O_q(log(1 + L)), hence n ≤ C₅(q)L, and the condition holds if C₄ is large. Then τ/2 ≥ exp(−C(q)L²). ∎

**Proposition 3.2.** Let A ≥ 1. If E contains, up to a null set, a finite union U of disjoint arcs of lengths ≥ ℓ, with |U| ≥ |E|/2 and ℓ ≥ |E|^A, then ∫_E|f|² ≥ exp(−C(q,A)log²(2/|E|))‖f‖² for every f ∈ X.

*Proof.* Let U = ∪_{i≤s}I_i, |I_i| = ℓ_i ≥ ℓ, so s ≤ 1/ℓ. Use the weight β = Σ_iβ_i, where β_i is built from I_i as above with ℓ_i in place of ℓ and the same k. Then 0 ≤ β ≤ 1_E, ∫β = ¾|U| ≥ ⅜|E|, β = 1 on the union U′ of the middle halves, |U′| = |U|/2 ≥ |E|/4, and |β̂(d)| ≤ Σ_ib_i(|d|) ≤ ℓ^{−1}b(|d|) with b as above (for ℓ), since ℓ_i ≥ ℓ. The proof of Proposition 3.1 goes through with M = 8ek/(πκℓ). The factor ℓ^{−1} costs only a term O(log(1/ℓ)) in the condition on k. In (i), Turán's lemma is applied on U′, so τ = (|E|/8)(|E|/112)^{2n−2} is admissible. In (ii) one needs H₁ ≤ |E|/8. As log(1/ℓ) ≤ A log(1/|E|), one can take k = ⌈C(q,A)log²(2/|E|)⌉, and then n ≤ C(q,A)log(2/|E|). ∎

Consequences. (1) Theorem 1 holds, with a constant depending on A, for all sets E that are finite unions of arcs of lengths ≥ |E|^A. (2) Proposition 4 holds for these sets. Take V = span{e_m : m ∈ Λ₀, |m| ≤ M} with k ≈ C(q,A)log(2/|E|), so that H₁ ≤ |E|/8. Then dim V ≤ C(q,A)log(2/|E|), and for g ∈ X ⊖ V, ∫_E|g|² ≥ Q(g) ≥ (¾ − ⅛)|E|‖g‖² ≥ ½|E|‖g‖².

## 4. General measurable sets: what is missing

**Reduction.** It is enough to prove Theorem 1 for finite lacunary sums f and for finite unions of arcs E, with constants that do not depend on the number or the lengths of the arcs. Indeed, for a finite sum f and a measurable E choose an open U ⊃ E with |U∖E| small; ∫_{U∖E}|f|² ≤ |U∖E|‖f‖²_∞ → 0. Then approximate U from inside by finite unions of arcs, and general f by finite sums in L². So only the uniformity in the arc lengths is missing.

**Where Section 3 stops.** The arcs enter only through the weight β ≤ 1_E, whose Fourier transform is negligible at all differences m − m′ with |m′| > M ≈ log²(2/|E|)/ℓ. This separates the O(log(2/|E|)) low frequencies, for which Turán's lemma is used, from the high ones. If E consists of arcs much shorter than |E|^A for every A (for instance arcs of length exp(−|E|^{−1})), then either M is so large that Turán's lemma is applied to too many frequencies, or frequencies above M still see the fine structure of E. For such sets I have no proof of Theorem 1 with the power 2.

**Heuristic: why 2 is natural.** Consider the q-adic intervals containing a point of E. Along them the density of E grows from |E| to 1. Suppose the cost at each scale were exp(O(log(2/|E|)·log γ)), where γ is the density gain at that scale: Turán's lemma for the O(1) frequencies at that scale. Then the product over all scales would be exp(O(log²(2/|E|))), because the gains γ multiply to at most 1/|E|. For an arc all gains occur at the first log(1/|E|) scales, and Section 3 treats these scales together, by one application of Turán's lemma. What is missing for general E is a version that loses no constant factor at the (possibly unboundedly many) scales where the density does not change.

**A route that works with a larger power.** For Rademacher series F. Nazarov, A. Nishry and M. Sodin (Algebra i Analiz 25 (2013), no. 3, 147–184, arXiv:1301.0529) handle arbitrary sets as follows: an eigenvalue count for the off-diagonal operator A_E gives a "bad" subspace of dimension ≈ p²|E|^{−1/p}; small shifts show that f then has almost linearly dependent shifts; Nazarov's spreading lemma transfers smallness from E to a slightly larger set; and a difference inequality for the best constant gives the power 6. To obtain the power 2 along this route one would need (a) Proposition 4 in the form dim V ≤ D(q)log(2/|E|) for every measurable E, and (b) a spreading step with total cost exp(O(log²(2/|E|))) over all doublings of |E|. Even with (a), their difference inequality as it stands gives only about log⁴: one step enlarges E by the factor 1 + c/n, n = dim V, and costs exp(Cn log(1/|E|)). I did not find (a) or (b). So Theorem 1 for general measurable E is NOT RECONSTRUCTED here; I found no gap in the claim itself.

## 5. Numerical search for a counterexample (evidence only)

Temporary scripts, not kept. For Λ₀ = {2^k}, {±2^k}, {3^k} and a Hadamard set with ratio about 1.5, with 5–14 frequencies, I minimized ∫_E|f|²/‖f‖² over f and over sets E of fixed measure that are unions of cells of a grid of 8192 points. All integrals over cells were computed exactly. The minimization alternates between the minimal eigenvector f for E and the sublevel set of |f|, and starts from random sets, combs, Cantor-like sets, arcs and sublevel sets of random f.

- For {2^k} and |E| ≤ 1/8 the best set found is a single arc. For {3^k} it is a pair of antipodal arcs of length |E|/2, with the value 2λ(arc of length |E|/2); all frequencies are odd, so |f| has period ½. For {±2^k} and the ratio 1.5 the best sets are one or two arcs.
- The quotient −log(λ/|E|)/log²(2/|E|), where λ is the minimum, stays bounded in the resolvable range. For {2^k} it is 1.19, 1.31, 1.39, 1.45 for |E| = 2^{−3},…,2^{−6}.

So the search finds no counterexample, and the extremal sets are of the type covered by Proposition 3.2. This is not a proof.

## 6. Literature (searched 22 December 2026, 00:19–00:36 PT, after Sections 1, 2 and Proposition 3.1; no result came from a copy of this repository)

- F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, Theorem 3.6 (p. 47, checked in the source): if every integer r ≠ 0 has at most R representations r = m − m′ with m, m′ ∈ Λ, then ‖f‖² ≤ exp(B(ε,R)|E|^{−2−ε})∫_E|f|² for every ε > 0. Hadamard sets satisfy this. It is also quoted in the theses of O. Kovrijkine (Caltech, 2000) and A. Nishry.
- F. Nazarov, *Summability of large powers of logarithm of classic lacunary series and its simplest consequences*, preprint 1995: the power 10 for Hadamard gaps. I know it only through quotations (A. Nishry's thesis, arXiv:1310.7542; NNS 2013).
- F. Nazarov, A. Nishry, M. Sodin, Algebra i Analiz 25 (2013), no. 3, 147–184, arXiv:1301.0529: the power 6 for Rademacher Fourier series. Their Section 4 (sin^{2N}) shows that the power cannot be less than 2. My example in Section 1 is the analogue for {2^k}, with divided differences instead of a power of sine.
- I found no published proof of the power 2, neither for Hadamard series nor for Rademacher series. I do not know such a result from earlier work.
