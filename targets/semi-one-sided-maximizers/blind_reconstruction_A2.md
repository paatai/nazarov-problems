Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the second report on maximizers, semi-one-sided-maximizers (N134)

Started Tuesday 22 December 2026, 12:41 PT. Counterexample to (S-min) found 12:53 PT and verified exactly 12:55 PT; proofs of the other statements written by 12:56 PT; final version 13:02 PT. Level 1 throughout.

**Sources used.** `blind_statements_A2.md` (md5 d3f134c704b4a9372ad07595da3440e7), the common rules, and the message with the task, which says that the inequality (S-min) below has been refuted by the auditor for K = {2,3} and {2,5} (without the counterexample). (F1)–(F5) are used as allowed. The hints were not opened. Sections 0–6 with all verdicts were written by 12:56 PT, before `audit_hostile_A2.md` was opened (12:57 PT); Sections 7–11 were written afterwards. Disclosure: the same as in `blind_reconstruction_A.md` (earlier editorial work on the paper `paper/semi-one-sided`, blind reconstructions for `semi-one-sided-5` and for the first report of this target).

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Proposition 6(a), implication | VALID, in both forms | Section 1 |
| Proposition 6(a), hypothesis (S-min) "for every finite positive measure μ ≠ 0" | **FALSE for K = {2,3}** (own counterexample with two atoms, exact rational arithmetic; it fails for a whole family with large mass). So for this K the first form of 6(a) is void; the second form (only μ ∈ ⋃𝓜_K(M)) is not affected | Section 2 |
| Proposition 6(b) | VALID; its hypothesis is not affected by Section 2 | Section 1 |
| Proposition 7 | VALID | Section 3 |
| Remark 8 (a), (b) | VALID | Section 4 |
| Proposition 9 | VALID | Section 5 |
| Remark 10 (a), (b) | VALID | Section 6 |

*Correction needed:* state Proposition 6(a) with the hypothesis for μ ∈ ⋃_{M>0}𝓜_K(M) only (or for one-element sets K, where (S-min) is not refuted). All other statements are correct as they stand.

(S-min) for K and n = |K| denotes: min_{ζ∈supp μ}|v_{μ,K}(ζ)|² ≤ Ψ_n(‖v_{μ,K}‖²) for every finite positive measure μ ≠ 0.

## 1. Proposition 6

**(a)** Assume the inequality only for μ ∈ ⋃_{M>0}𝓜_K(M). Let M > 0 and let μ ∈ 𝓜_K(M) be a measure with max_𝕋|v_{μ,K}| = V_K^+(M). By (F2) |v_{μ,K}| is constant on supp μ, equal to V_K^+(M), and ‖v_{μ,K}‖² = c_K(M). So the hypothesis says V_K^+(M)² ≤ Ψ_n(c_K(M)), and by (F1)
 c_K′(M+) ≤ 2(Ψ_n(c_K(M))−c_K(M)) = f(c_K(M)) for all M > 0.
*Comparison.* Let M_1 > 0; we show c_K(M_1) ≤ d(M_1). This is clear if c_K(M_1) = 1. Otherwise let M_0 = max{M ≤ M_1: c_K(M) = 1}; it exists because c_K(0) = 1 and c_K is continuous. On (M_0,M_1] c_K > 1, and Γ is C¹ on (1,∞) with Γ′ = 1/f; so Γ∘c_K is locally Lipschitz there, and at almost every point it has the derivative c_K′(M+)/f(c_K(M)) ≤ 1. Integrate over [M_0+s,M_1] and let s → 0, using that Γ∘c_K is continuous with Γ(c_K(M_0)) = Γ(1) = 0: Γ(c_K(M_1)) ≤ M_1−M_0 ≤ M_1, that is, c_K(M_1) ≤ d(M_1) = D(M_1,n)².
So cost_μ(K)² ≤ c_K(μ(𝕋)) ≤ D(μ(𝕋),n)² for all μ ≠ 0, and for μ = 0 both sides are 1. This is Conjecture X for K. The first form of (a) has a stronger hypothesis. ∎
**(b)** For M > 0 and μ ∈ 𝓜_K(M), |v_{μ,K}| = max_𝕋|v_{μ,K}| on supp μ by (F2). So the hypothesis of (b), used only for these μ, is the hypothesis of (F4) with the same C and ε. ∎

## 2. (S-min) is false for K = {2,3}

**2.1 Formulas for K = {2,3}.** Let a = 2μ̂(1), b = 2μ̂(2), c = 2μ̂(3) and φ = 1/δ_μ = exp(az+bz²+cz³+…), φ_1 = a, φ_2 = b+a²/2, φ_3 = c+ab+a³/6. A function v is admissible iff δ_μv = 1+ηz+O(z⁴) for some η ∈ ℂ; so the first coefficients are those of φ(1+ηz), and the minimizer is
 v = 1+(φ_1+η)z+(φ_2+ηφ_1)z²+(φ_3+ηφ_2)z³ with η = −(φ_1+φ̄_1φ_2+φ̄_2φ_3)/(1+|φ_1|²+|φ_2|²),
because η minimizes |φ_1+η|²+|φ_2+ηφ_1|²+|φ_3+ηφ_2|². Also Ψ_2(1+4t²+(2t+2t²)²) = (1+4t+2t²)², t ≥ 0, since E_1(t) = 2t, E_2(t) = 2t+2t².

**2.2 The counterexample.** *Let ζ = (1+i√399)/20 and μ = 190(δ_ζ+δ_ζ̄). Then |v_{μ,{2,3}}|² ≥ 1.0049·Ψ_2(‖v_{μ,{2,3}}‖²) at both atoms.*
Proof. |ζ| = 1 and ζ = e^{iψ} with cos ψ = 1/20. μ̂(q) = 380cos qψ, so a = 38, b = −756.2, c = −113.62, and δ̂_μ(1) = −38, δ̂_μ(2) = 1478.2, δ̂_μ(3) = −5665097/150. All numbers are real; so v has real, even rational, coefficients:
 v̂(1) = −219.2481…, v̂(2) = −9809.6300…, v̂(3) = −10905.9996…, ‖v‖² = 215217740.22…,
 |v(ζ)|² = |v(ζ̄)|² = Σ_{i,j≤3}v̂(i)v̂(j)cos((i−j)ψ) = 221395627.36….
Let τ = 85.15. Then D(τ,2)² = 215277367.19… > ‖v‖² and Λ² := (E_0+E_1+E_2)(τ)² = 220304110.59… < |v(ζ)|². As Ψ_2 is increasing, Ψ_2(‖v‖²) < Ψ_2(D(τ,2)²) = Λ² < |v(ζ)|²/1.0049. ∎
All numbers are rational and were computed exactly (`code_blind_A2/check_smin_exact.py`, fractions); an independent evaluation from the definition of v, with the Gram matrix of C_0, C_2, C_3 in complex ball arithmetic, gives the same values.

**2.3 This is not an accident: a family.** *Let r > 0. For all sufficiently large M the measures μ_M = (M/2)(δ_{e^{iψ}}+δ_{e^{−iψ}}) with cos ψ = κ > 0, Mκ² = 1−rM^{−1/2}, violate (S-min) for K = {2,3}. Moreover (|v(e^{±iψ})|²−‖v‖²)/(Ψ_2(‖v‖²)−‖v‖²) ≥ c(r)M^{1/4}.*
Proof. The constants in O(·) depend on r. a = 2Mκ = 2M^{1/2}+O(1), b = 2M(2κ²−1), c = 2M(4κ³−3κ) = O(M^{1/2}). So
 φ_2 = −2M+4Mκ²+2M²κ² = −2rM^{1/2}+O(1), φ_3 = ab+a³/6+O(M^{1/2}) = −(8/3)M^{3/2}+O(M).
Let ω = 1+r². Then 1+φ_1²+φ_2² = 4ωM+O(M^{1/2}), η = −(4r/3ω)M+O(M^{1/2}), and
 v̂(1) = −(4r/3ω)M+O(M^{1/2}), v̂(2) = −(8r/3ω)M^{3/2}+O(M), v̂(3) = −(8/3ω)M^{3/2}+O(M), ‖v‖² = O(M³).
|v(e^{±iψ})|²−‖v‖² = 2[(v̂(1)+v̂(1)v̂(2)+v̂(2)v̂(3))κ+(v̂(2)+v̂(1)v̂(3))(2κ²−1)+v̂(3)(4κ³−3κ)] = 2v̂(2)v̂(3)κ−2v̂(1)v̂(3)+O(M²) = (64r/9ω²)M^{5/2}+O(M²).
On the other hand, if s = 1+4t²+(2t+2t²)², then s ≥ 4t⁴ and Ψ_2(s)−s = 8t³+12t²+8t ≤ C s^{3/4} for s ≥ 2; so Ψ_2(‖v‖²)−‖v‖² = O(M^{9/4}). ∎
(In 2.2 M = 380 and Mκ² = 0.95. By a numerical scan the largest quotient |v|²/Ψ_2(‖v‖²) in the family is > 1 from a mass between 110 and 120 on, with the maximum ≈ 1.0058 near M = 670.)

**2.4 What the counterexample does not do.** For it ‖v‖² < D(380,2)² by a wide margin, so it is no counterexample to Conjecture X. It is not a maximizer: |v(1)|² = 4.38…·10⁸ > |v(ζ)|², in contrast to (F2). So the second form of Proposition 6(a) stays possible for K = {2,3}. The hypothesis of Proposition 6(b) is not touched either: |v(ζ)|²/‖v‖² < 1.03 in 2.2, and this quotient tends to 1 in the family 2.3. But 2.3 shows that (S-min) cannot be saved by a constant factor in front of the difference Ψ_n(‖v‖²)−‖v‖².

## 3. Proposition 7

Write δ̂ = δ̂_μ, K = {k}. By (F5), v = x/‖x‖², x = 1−(⟨1,C_k⟩/‖C_k‖²)C_k. Here ⟨1,C_k⟩ = conj(Ĉ_k(0)) = δ̂(k) and ‖C_k‖² = Σ_{i≤k}|δ̂(i)|² = G+|δ̂(k)|². So ‖x‖² = 1−|δ̂(k)|²/(G+|δ̂(k)|²) = G/(G+|δ̂(k)|²), and
 v = (G+|δ̂(k)|²−δ̂(k)C_k)/G = 1−(δ̂(k)/G)Σ_{i=1}^kconj(δ̂(k−i))z^i,
because the coefficient of z⁰ in δ̂(k)C_k is |δ̂(k)|². On 𝕋 z^i = z^k·conj(z^{k−i}), so with j = k−i
**(3.1)** v = 1−(δ̂(k)/G)z^kconj(p_k) on 𝕋.
Hence |v| ≤ 1+(|δ̂(k)|/G)|p_k| on 𝕋, and ‖v‖² = 1+(|δ̂(k)|²/G²)·G = 1+|δ̂(k)|²/G.
Let t = |δ̂(k)|/(2√G). Then ‖v‖² = 1+4t² = E_0(t)²+E_1(t)² and Ψ_1(‖v‖²) = (1+2t)². If |p_k(ζ)|² ≤ G, then |v(ζ)| ≤ 1+|δ̂(k)|/√G = 1+2t, that is, |v(ζ)|² ≤ Ψ_1(‖v‖²).
*Consequence.* If every finite positive μ ≠ 0 has such a point ζ ∈ supp μ, then (S-min) holds for K = {k}, n = 1. By Proposition 6(a) and (F5) 1+|δ̂_μ(k)|²/G = cost_μ({k})² ≤ D(μ(𝕋),1)² = 1+4μ(𝕋)². For μ = 0 the inequality is trivial. ∎

## 4. Remark 8

**(a)** k = 1: p_1 = 1, G = 1, equality everywhere. k = 2: p_2 = 1−2μ̂(1)z, G = 1+4|μ̂(1)|², |p_2(ζ)|² = G−4Re(μ̂(1)ζ). As ∫ζdμ = conj(μ̂(1)), ∫|p_2|²dμ = μ(𝕋)G−4|μ̂(1)|² ≤ μ(𝕋)G. If |p_2|² > G held at all points of supp μ, then ∫(|p_2|²−G)dμ > 0, a contradiction. ∎
**(b)** μ̂(1) = (6+√2)−(6−√2) = 2√2, μ̂(2) = 12. δ̂(1) = −2μ̂(1) = −4√2, δ̂(2) = 2μ̂(1)²−2μ̂(2) = 16−24 = −8, and the sum of the squares is 1+32+64 = 97. p_3(±1) = −7∓4√2, |p_3(±1)|² = 81±56√2. The average is ((6+√2)(81+56√2)+(6−√2)(81−56√2))/12 = (972+224)/12 = 299/3 > 97. The minimum is 81−56√2 = 1.80… < 2. ∎

## 5. Proposition 9

By the generating function L_n^{(−1)} = L_n−L_{n−1} and L_n = L_n^{(1)}−L_{n−1}^{(1)} (multiply by 1−z), with L_{−1} = L_{−1}^{(1)} = 0. Moreover for n ≥ 1
**(5.1)** nL_n^{(−1)}(x) = −xL_{n−1}^{(1)}(x),
because z∂_zexp(−xz/(1−z)) = −xz(1−z)^{−2}exp(−xz/(1−z)).
*The identity.* Let A_k be the left side and B_k the right side. A_1 = 1−1 = 0. k = 2: A_2 = 1+x²−(1−x)² = 2x and B_2 = x(1+1) = 2x. Let k ≥ 2, α = L_{k−1}(x), β = L_{k−1}^{(1)}(x). By (5.1)
 A_{k+1}−A_k = (L_k−L_{k−1})²−L_k²+L_{k−1}² = −2L_{k−1}(L_k−L_{k−1}) = −2αL_k^{(−1)} = (2x/k)αβ.
In B_{k+1}−B_k the first sum gives α²/k, the middle term gives β²/k−L_{k−2}^{(1)}(x)²/(k−1), and the last sum gives L_{k−2}^{(1)}(x)²/((k−1)k). As 1/(k−1)−1/((k−1)k) = 1/k and L_{k−2}^{(1)} = β−α,
 B_{k+1}−B_k = (x/k)(α²+β²−(β−α)²) = (2x/k)αβ.
So A_k = B_k for all k ≥ 2 by induction. For x ≥ 0 the right side is ≥ 0. Hence
**(5.2)** L_{k−1}(x)² ≤ S_k(x) := Σ_{i<k}L_i^{(−1)}(x)² for all k ≥ 1, x ≥ 0.
*Point masses.* Let μ = Mδ_ζ, x = 2M. Then μ̂(q) = Mζ̄^q, δ_μ(z) = exp(−xw/(1−w)) with w = ζ̄z, δ̂_μ(i) = L_i^{(−1)}(x)ζ̄^i, and p_k(ζ) = Σ_{i<k}L_i^{(−1)}(x) = L_{k−1}(x). So (5.2) is the inequality |p_k(ζ)|² ≤ Σ_{i<k}|δ̂_μ(i)|².
*The second inequality.* By (5.1) and L_{k−1}^{(1)} = Σ_{j<k}L_j, L_k^{(−1)}(x) = −(x/k)Σ_{j<k}L_j(x). By (5.2) |L_j(x)| ≤ S_{j+1}(x)^{1/2} ≤ S_k(x)^{1/2} for j < k. So |L_k^{(−1)}(x)| ≤ xS_k(x)^{1/2}, which is L_k^{(−1)}(x)² ≤ x²S_k(x), or |δ̂_μ(k)|² ≤ 4M²Σ_{i<k}|δ̂_μ(i)|². ∎
(This argument uses (5.2) for all smaller indices and needs no variation of the mass. Another way: (5.2) for all masses says that (S-min) holds for the measures tμ, t > 0, and the comparison of Section 1 can be made along this ray.)

## 6. Remark 10

Let h = Σ_{q≥1}μ̂(q)z^q, δ = δ_μ = e^{−2h}, p = p_k; (|p|²)^(q) = Σ_{i=q}^{k−1}δ̂(i)conj(δ̂(i−q)) for 0 ≤ q < k, and ∫g dμ = Σ_qĝ(q)conj(μ̂(q)) for trigonometric polynomials g.
**(a)** ∂_tδ_{tμ} = −2hδ_{tμ}. At t = 1
 G′(1) = −4ReΣ_{i<k}conj(δ̂(i))Σ_{q=1}^iμ̂(q)δ̂(i−q) = −4ReΣ_{q=1}^{k−1}μ̂(q)conj((|p|²)^(q)) = −2(∫|p|²dμ−μ(𝕋)G(1)) = 2∫(G(1)−|p|²)dμ.
Apply this to tμ, t > 0: tG′(t) = 2t∫(G(t)−|p^{[t]}|²)dμ with p^{[t]} = Σ_{i<k}δ̂_{tμ}(i)z^i. Suppose that |p^{[t]}(ζ)|² > G(t) for all t ∈ (0,1] and all ζ ∈ supp μ. Then G′ < 0 on (0,1], so G(1) < G(0) = 1. But G(1) ≥ |δ̂_μ(0)|² = 1, a contradiction. ∎
**(b)** zδ′ = −2(zh′)δ gives iδ̂(i) = −2Σ_{q=1}^iqμ̂(q)δ̂(i−q). Multiply by conj(δ̂(i)) and sum over i < k:
 Σ_{i<k}i|δ̂(i)|² = −2Σ_{q=1}^{k−1}qμ̂(q)conj((|p|²)^(q)).
The left side is real, so it is equal to −Σ_{q=1}^{k−1}q[μ̂(q)conj((|p|²)^(q))+conj(μ̂(q))(|p|²)^(q)] = −Σ_{|q|<k}|q|(|p|²)^(q)conj(μ̂(q)) = −∫|D|(|p|²)dμ. ∎

## 7. Checks (not used in the proofs)

`code_blind_A2/`: `check_smin_exact.py` (Section 2.2: exact fractions, and ball arithmetic from the definition). `check_identities_A2.py`: the identity of Proposition 9 as an identity of polynomials for k = 1,…,14, exact; formula (3.1), ‖v‖² of Proposition 7 and both parts of Remark 10 for 300 random measures (1–5 atoms, k ≤ 7), errors ≤ 10^{−9} (difference quotient) and ≤ 10^{−14} (the others); Remark 8(a) without violation; the family 2.3 with 60 digits: the quotient |v|²/Ψ_2(‖v‖²) is 0.99972 for M = 110, 1.00047 for M = 120, 1.00577 for M = 670, and (|v|²−‖v‖²)/((Ψ_2(‖v‖²)−‖v‖²)M^{1/4}) tends to the constant 0.2475 that Section 2.3 predicts for r = 0.9 (0.24757 for M = 10⁸). `smin_search.py`: random search in double precision.
*How the counterexample was found.* Random searches with up to 5 atoms and masses up to 8 (or 90 per atom) found no violation, only quotients close to 1 for very small and very large masses. The asymptotic analysis for large M (φ_2 = b+a²/2 must be small against M) led to the family 2.3 at once.

## 8. For which K is (S-min) known?

It holds for K = {1} and K = {2} (Remark 8(a) and Proposition 7). For K = {k}, k ≥ 3, I have neither a proof nor a counterexample; for point masses it holds by Proposition 9. It fails for K = {2,3} (Section 2), and see Section 11. For the maximizers of K = {2,3} themselves the inequality is not in doubt numerically: in the examples of `blind_reconstruction_A.md`, Section 9 (M = 0.5, 1.5, 3), V² is well below Ψ_2(‖v‖²).

## 9. Literature (searched after the proofs, 12:59–13:01 PT)

arXiv abstracts (Laguerre polynomials with "sum of squares", "Turán type"; bounded nonvanishing functions and coefficients) and one web search. (5.1) is the case k = 1 of a formula of Szegő (*Orthogonal Polynomials*, p. 102; DLMF 18.36.2). Expansions of |L_n^{(α)}|² into sums of squares of another kind are in G. Gasper, arXiv:math/9307210. The identity of Proposition 9 and the inequality |δ̂_μ(k)|² ≤ 4μ(𝕋)²Σ_{i<k}|δ̂_μ(i)|² (for one atom) were not found; they are elementary. No result came from a copy of this repository.

## 10. The auditor's counterexample (read at 12:57 PT, after the verdict of Section 2 had been written down)

`audit_hostile_A2.md` (md5 df952f26bc77f20d10c432e9e2f78203), Section 2: K = {2,3}, two atoms of mass M/2 at 1 and ω = e^{2πix}. I checked every line with own code (`check_auditor.py`, ball arithmetic, 400 bits, from the definition of v; Ψ_n(‖v‖²) is bounded from above by Λ(τ,n)² for a τ with D(τ,n)² > ‖v‖²).

| Line of the audit | Check |
|---|---|
| |v| has the same value at both atoms | correct: z ↦ ωz̄ maps μ to itself, so conj(δ_μ(ωz̄)) = δ_μ(z), and conj(v(ωz̄)) is admissible with the same norm; by uniqueness it is v(z); put z = 1 |
| M = 403.4, x = 0.5155: |v|² = 288 708 425.6, Ψ_2(‖v‖²) ≤ 287 134 926.1, quotient 1.00548 | **confirmed, certified**: |v|² = 288708425.606, Ψ_2(‖v‖²) ≤ 287134926.05, quotient 1.005480; ‖v‖² = 2.80996…·10⁸, D(M,2)² = 1.0645·10^{11} |
| M = 150, x = 0.52505: quotient 1.0020 | **confirmed, certified**: 1.002076 |
| (S-min) fails in this family from a mass between 110 and 120 on; largest quotient 1.0058 | confirmed: 0.99973 for M = 110, 1.00011 for M = 115; maximum 1.00577 near M = 670 |
| M = 400, x = 0.5159: quotient 0.98 | confirmed: 0.98249 |
| {2,3,4} from about 126 on | confirmed; slightly earlier: 0.99986 for M = 120, 1.00028 for M = 126. Certified for M = 300, x = 0.5312: 1.00493 |
| {2,5} and {4,5} for masses above about 3000 | confirmed: 0.99992 and 0.99991 for M = 2500, 1.00024 and 1.00035 for M = 3200. Certified for M = 6000: x = 0.502622, 1.00071; x = 0.503559, 1.00098 |
| *Reason:* a low coefficient of δ_μ is small at |x−½| ~ M^{−1/2} | right in substance; more precisely, for K = {2,3} it is the coefficient φ_2 = δ̂_μ(1)²−δ̂_μ(2) of 1/δ_μ that is small against M. It vanishes at (x−½)√M ≈ 1/π, while δ̂_μ(2) ≈ 4M there |

So the auditor's counterexample is correct. It belongs to the same family as mine: 2.2 is M = 380, x = 0.51592 in his notation, and 2.3 proves that the family violates (S-min) for all large M.

## 11. Addition: (S-min) fails for every K = {2,…,n}, n ≥ 3 (written after Section 10; suggested by the example {2,3,4} of the audit)

**Theorem.** *Let n ≥ 3 and K = {2,…,n}. For all sufficiently large M there is κ_M > 0 of the order M^{−1/2} such that μ_M = (M/2)(δ_{e^{iψ}}+δ_{e^{−iψ}}), cos ψ = κ_M, violates (S-min); moreover the quotient (|v|²−‖v‖²)/(Ψ_{n−1}(‖v‖²)−‖v‖²) at both atoms is ≥ cM^{1/(2(n−1))}. The same holds for dK = {2d,…,nd}, d ≥ 1.*
Proof. Let exp(aw−2w²) = Σ_jh_j(a)w^j. So h_0 = 1, h_1 = a, jh_j = ah_{j−1}−4h_{j−2}, and h_j(a) = 2^{j/2}H_j(a/√8)/j! with the Hermite polynomials H_j. The zeros of h_j are real, simple and symmetric, and h_j, h_{j−1} have no common zero. Let a_0 = 2k_0 > 0 be a zero of h_{n−1} (n−1 ≥ 2), p = h_{n−2}(a_0) ≠ 0. The recursion gives h_{n−3}(a_0) = a_0p/4 = k_0p/2 and f := h_n(a_0) = −4p/n ≠ 0. Fix y ∈ ℝ with yp < 0. As a_0 is a simple zero, for large M there is a = a_0+O(M^{−1/2}) with h_{n−1}(a) = yM^{−1/2}. Let κ = a/(2√M).
*Coefficients of φ = 1/δ_μ.* 2μ̂(1) = a√M, 2μ̂(2) = −2M+a², 2μ̂(q) = O(M^{1/2}) for odd q and O(M) for even q. So Σ_q2μ̂(q)M^{−q/2}w^q = aw−2w²+O(M^{−1}) coefficientwise, and φ_j = M^{j/2}(h_j(a)+O(M^{−1})). In particular φ_n = M^{n/2}(f+O(M^{−1/2})), φ_{n−1} = M^{(n−2)/2}(y+O(M^{−1/2})), φ_{n−2} = M^{(n−2)/2}(p+O(M^{−1/2})), φ_{n−3} = M^{(n−3)/2}(k_0p/2+O(M^{−1/2})).
*The minimizer.* v is admissible iff v = φ(1+ηz) up to O(z^{n+1}); so v̂(j) = φ_j+ηφ_{j−1} (1 ≤ j ≤ n), and η = −Σ_{j≤n}φ_jφ_{j−1}/Σ_{j≤n}φ_{j−1}² = −M(yf/S+O(M^{−1/2})), S = p²+y², since only φ_{n−1}, φ_{n−2} matter in the denominator and only φ_nφ_{n−1} in the numerator. Therefore
 v̂(n) = M^{n/2}(fp²/S+O(M^{−1/2})), v̂(n−1) = −M^{n/2}(yfp/S+O(M^{−1/2})), v̂(n−2) = −M^{(n−1)/2}(yfk_0p/(2S)+O(M^{−1/2})), v̂(j) = O(M^{(j+1)/2}) for j ≤ n−3.
*The values at the atoms.* |v(e^{±iψ})|²−‖v‖² = 2Σ_{j<i}v̂(i)v̂(j)cos((i−j)ψ), where cos ψ = κ ≈ k_0M^{−1/2}, cos 2ψ = −1+O(M^{−1}), and cos qψ = O(M^{−1/2}) for odd q. The pairs (n,n−1) and (n,n−2) give −2M^{n−1/2}f²p³yk_0/S² and +M^{n−1/2}f²p³yk_0/S², all other pairs O(M^{n−1}). So
 |v(e^{±iψ})|²−‖v‖² = M^{n−1/2}(−f²p³yk_0/S²+O(M^{−1/2})), and the constant is positive because yp < 0.
*The other side.* ‖v‖² = O(M^n). If s = Σ_{j≤n−1}E_j(t)², t ≥ 1, then s ≥ ct^{2n−2} and Ψ_{n−1}(s)−s = 2Σ_{i<j≤n−1}E_iE_j ≤ Ct^{2n−3}; so Ψ_{n−1}(‖v‖²)−‖v‖² = O(M^{n−n/(2(n−1))}). The quotient is ≥ cM^{n/(2(n−1))−1/2} = cM^{1/(2(n−1))} → ∞.
*Dilations.* For a measure μ let μ_d be the measure ∫g dμ_d = ∫d^{−1}Σ_{ω^d=ζ}g(ω)dμ(ζ). Then δ_{μ_d}(z) = δ_μ(z^d), supp μ_d = {ω: ω^d ∈ supp μ}, and v_{μ_d,dK}(z) = v_{μ,K}(z^d), since the minimizer is unique and so invariant under z ↦ e^{2πi/d}z. All quantities in (S-min) are the same. ∎
*Check* (`check_family_n.py`, 80 digits): for n = 3, 4, 5, 6 the quotient of |v|²−‖v‖² and the leading term is 1.0000 for M = 10^{12}. For n = 3 the theorem is Section 2.3 (k_0 = 1, p = 2, y = −2r).
*Consequence.* For these K the first form of Proposition 6(a) is void. The hypothesis for maximizers and Conjecture X are not affected: here ‖v‖² = O(M^n), while D(M,n−1)² has the order M^{2n−2}, which is larger for n ≥ 3.
