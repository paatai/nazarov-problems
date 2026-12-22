Curated by Paata Ivanisvili

# Constructor report A2 — N134: a sufficient inequality for the minimum of |v| on the support, for all measures (semi-one-sided-maximizers)

Tuesday 22 December 2026, PT. Addendum to `constructor_A.md` (frozen, md5 294025f1d9096a32c4ebd4f546150f43); its notation is used, and "[S5, …]", "[S5b, …]" as
there. Finished TIME and frozen (READY_A2.txt).

**Status: PARTIAL.** Proved: Conjecture X for a head K follows if for every measure at least one point of the support satisfies an inequality between |v|
and ‖v‖ in which the mass does not occur (Proposition 6). The version with constants gives N134. The point is that at a maximizer |v| is constant on
the support, so the *minimum* of |v| over the support is enough, while the average over the measure is not (inequality (S) of [S5] is false). For heads
with one element the inequality reduces to a concrete one for δ_μ = exp(−2Σμ̂(q)z^q) (Proposition 7), and it holds for k ≤ 2 (Remark 8).
**Not claimed:** the inequality (S-min) in general, Conjecture X for any new head, N134. Numerically (S-min) survived all searches (Section 3).

## 1. Claims

Let Ψ_n : [1,∞) → [1,∞), n ≥ 1, be the function of [S5, Proposition 4]: Ψ_n(Σ_{q≤n}E_q(t)²) = (Σ_{q≤n}E_q(t))² for t ≥ 0. So Ψ_1(1+a²) = (1+a)² for a ≥ 0.

**Proposition 6 [proved].** (a) Let K be a finite nonempty set of positive integers and n = |K|. Suppose that for every finite positive measure μ ≠ 0

    (S-min)   min_{ζ∈supp μ} |v_{μ,K}(ζ)|² ≤ Ψ_n(‖v_{μ,K}‖²).

Then Conjecture X holds for K: cost_μ(K) ≤ D(μ(𝕋),n) for all μ. It is enough to know (S-min) for the maximizers μ ∈ ⋃_{M>0}𝓜_K(M).
(b) Suppose there are C ≥ 1 and 0 < ε ≤ 1 with min_{supp μ}|v_{μ,K}|² ≤ C(1 + (|K|/μ(𝕋))^{1−ε})‖v_{μ,K}‖² for every finite nonempty K and every finite positive measure μ ≠ 0. Then
N134 has an affirmative answer.

**Proposition 7 (one head position) [proved].** Let k ≥ 1, let μ be a finite positive measure on 𝕋, p_k = Σ_{i<k}δ̂_μ(i)z^i and G = ‖p_k‖² = Σ_{i<k}|δ̂_μ(i)|². With v = v_{μ,{k}},
|v| ≤ 1 + (|δ̂_μ(k)|/G)|p_k| on 𝕋 and ‖v‖² = 1 + |δ̂_μ(k)|²/G. If |p_k(ζ)|² ≤ G at a point ζ ∈ supp μ, then |v(ζ)|² ≤ Ψ_1(‖v‖²). Consequently, if

    (m_k)   min_{ζ∈supp μ} |p_k(ζ)|² ≤ Σ_{i<k}|δ̂_μ(i)|²   for every finite positive measure μ ≠ 0,

then Conjecture X holds for K = {k}, that is, |δ̂_μ(k)|² ≤ 4μ(𝕋)²Σ_{i<k}|δ̂_μ(i)|² for every finite positive μ.

**Remark 8 [proved].** (m_1) and (m_2) hold. For k = 2 even the average of |p_2|² over μ is at most μ(𝕋)G. For k = 3 the average version fails: for atoms of
masses 6 ± √2 at ±1, G = 97, while the average of |p_3|² is 299/3; the minimum over the atoms is 81 − 56√2 < 2 (`k3_example.py`).

## 2. Proofs

*Proof of Proposition 6.* (a) Put c(M) = max_{μ(𝕋)=M}cost_μ(K)² = e^{−2M}m_K(M). By Theorem 1, c is locally Lipschitz on [0,∞), c(0) = 1, c ≥ 1, and
c′(M+) = 2(V_K^+(M)² − c(M)). Let M > 0 and choose μ ∈ 𝓜_K(M) with V(μ) = V_K^+(M). By [S5, Proposition 3(d)] |v_{μ,K}| = V(μ) on supp μ. So (S-min) for μ gives
V_K^+(M)² ≤ Ψ_n(‖v_{μ,K}‖²) = Ψ_n(c(M)), and c′(M+) ≤ f(c(M)) with f(s) = 2(Ψ_n(s) − s), M > 0. By [S5, Section 6] f is continuous on [1,∞) and positive on (1,∞);
d(M) = D(M,n)² satisfies d′ = f(d), and Γ = d^{−1} is continuous on [1,∞) with Γ(1) = 0 and Γ′ = 1/f on (1,∞). Let M_1 > 0. If c(M_1) = 1, then c(M_1) ≤ d(M_1). Otherwise
let a = max{M ∈ [0,M_1] : c(M) = 1}. On (a,M_1] we have c > 1, and Γ∘c is locally Lipschitz with right derivative Γ′(c(M))c′(M+) ≤ 1 (if c′(M+) < 0, it is negative). A
continuous function with right derivatives ≤ 1 on [a′,M_1) increases by at most M_1−a′ on [a′,M_1]. We let a′ ↓ a, where Γ(c(a′)) → Γ(1) = 0. So
Γ(c(M_1)) ≤ M_1−a ≤ M_1, that is, c(M_1) ≤ d(M_1) = D(M_1,n)². This is Conjecture X for K at mass M_1.
(b) If μ ∈ 𝓜_K(M) and M > 0, then min_{supp μ}|v_{μ,K}|² = V(μ)² = U(μ)‖v_{μ,K}‖² by [S5, Proposition 3(d)]. So the hypothesis is the one of Corollary 3(iii). ∎

*Proof of Proposition 7.* Let g = Σ_{i<k}conj(δ̂(i))z^{k−i}. On 𝕋, g = z^kconj(p_k), so |g| = |p_k| and ‖g‖² = G; and ĝ(0) = 0. With C_k = Σ_{i≤k}conj(δ̂(k−i))z^i we have
C_k = conj(δ̂(k)) + g, ⟨1,C_k⟩ = δ̂(k) and ‖C_k‖² = |δ̂(k)|² + G. By [S5, Section 5], v = x/‖x‖² with x = 1 − (δ̂(k)/‖C_k‖²)C_k = (G − δ̂(k)g)/(G + |δ̂(k)|²) and
‖x‖² = 1 − |δ̂(k)|²/‖C_k‖² = G/(G + |δ̂(k)|²). Hence v = 1 − (δ̂(k)/G)g. This gives ‖v‖² = 1 + |δ̂(k)|²/G and |v| ≤ 1 + (|δ̂(k)|/G)|p_k| on 𝕋. With a = |δ̂(k)|/G^{1/2} the
condition |p_k(ζ)|² ≤ G gives |v(ζ)| ≤ 1 + a, and (1+a)² = Ψ_1(1+a²) = Ψ_1(‖v‖²), because Ψ_1(1+E_1(t)²) = (1+E_1(t))² with E_1(t) = 2t. If (m_k) holds, then (S-min) holds for
K = {k} and every μ ≠ 0, and Proposition 6(a) gives 1 + |δ̂(k)|²/G = cost_μ({k})² ≤ D(μ(𝕋),1)² = 1 + 4μ(𝕋)². ∎

*Proof of Remark 8.* p_1 = 1 and G = 1 for k = 1. For k = 2, p_2 = 1 − 2μ̂(1)z, and |p_2(ζ)|² − G = −4Re(μ̂(1)ζ). Its integral over μ is −4Re(μ̂(1)∫ζdμ)
= −4|μ̂(1)|² ≤ 0, since ∫ζdμ is the complex conjugate of μ̂(1). For k = 3 and masses 6 ± √2 at ±1: μ̂(1) = 2√2, μ̂(2) = 12, δ̂(1) = −4√2, δ̂(2) = 2μ̂(1)² − 2μ̂(2) = −8, so
G = 1 + 32 + 64 = 97, |p_3(±1)|² = (7 ± 4√2)² = 81 ± 56√2, and the average is 81 + 56√2·2√2/12 = 299/3. ∎
*Comments.* Conjecture X for {1} is [S5, Theorem 2]. For {2} it also follows from [S5b, Proposition 5(c)], whose hypothesis is the average inequality for k = 2. So
nothing new follows for these two heads. The example for k = 3 is a simpler counterexample to "∫|e_i|²dμ̄ ≤ 1 for all measures" than the one in [S5b, Section 5].

## 3. Numerics [numerical; no proof uses it] (`code_A/`)
- *(S-min)* (`smin_climb.py`): hill climbs that maximize min_{supp μ}|v|²/Ψ_n(‖v‖²) over the measure (up to 6 atoms, mass up to 24) for random heads. SMINTEXT
  Values near 1 occur only in degenerate cases (v close to 1) and for periodic measures. The measure that refutes (S) has the average quotient 1.0851 and the
  minimum quotient 0.1200 (`smin_controls.py`).
- *Local maxima.* 775 local maxima of cost_μ(K) over measures of fixed mass, found by ascent from random starts (n ≤ 4, max K ≤ 20): at all of them
  max|v|² ≤ Ψ_n(‖v‖²). At the 96 maximizers of the survey in constructor_A.md the quotient lies between 0.41 and 1, with 1 exactly for the heads q·{1,…,n}.
- *(m_k)* (`minlemma.py`): 60 000 random measures and hill climbs, k ≤ 15: no violation; the largest quotient is 1 (k = 1 and k-periodic measures).

## 4. What is missing
- (S-min) for all measures, or only for maximizers, gives Conjecture X. For n = 1 this is (m_k): for every positive measure μ some point ζ of its support satisfies
  |Σ_{i<k}δ̂_μ(i)ζ^i|² ≤ Σ_{i<k}|δ̂_μ(i)|². The function |p_k|² − G has mean 0 on 𝕋 and depends only on μ̂(1), …, μ̂(k−1).
- A weaker inequality than (m_k) that holds: there is t ∈ (0,1] such that (m_k) holds for tμ. *Proof.* Put G(t) = Σ_{i<k}|δ̂_{tμ}(i)|², so G(0) = 1 ≤ G(t). As in [S5, proof
  of Proposition 3(c)], G′(t) = 2∫(G(t) − |p_k^{(t)}|²)dμ, where p_k^{(t)} is p_k for tμ. If (m_k) failed for all tμ, 0 < t ≤ 1, then G would be strictly decreasing on [0,1],
  a contradiction. ∎ The missing step is to go from some tμ to μ.
- *One atom.* For μ = Mδ_1 the inequality (m_k) is L_{k−1}(x)² ≤ Σ_{i<k}L_i^{(−1)}(x)², x = 2M (Laguerre polynomials). This is the case i = 1 of Lemma P in [S5b, Section 7].
  Equivalently, the function x ↦ Σ_{i<k}L_i^{(−1)}(x)² is nondecreasing on [0,∞).

## 5. Points an auditor should attack
1. Proposition 6(a): the right derivative of Γ∘c when c is not differentiable, and c′(M+) at M where several maximizers exist (only one with V = V_K^+ is used).
2. Proposition 7: the formula v = 1 − (δ̂(k)/G)g and that the triangle inequality is used in the right direction.
3. Section 4, second item: G′ along the ray, and that G(0) = 1 is the minimum of G.

## 6. Literature
Nothing beyond the searches of constructor_A.md. (m_k) and (S-min): I found no statement of this kind. For functions of the form δ_μ e^{−M} = exp(−H_μ), zero-free
functions in the unit ball of H^∞, coefficient inequalities of a different kind are the subject of the Krzyż conjecture; I did not look for relations.
