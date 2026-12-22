Curated by Paata Ivanisvili

# Constructor report A2 — N134: a sufficient inequality for the minimum of |v| on the support, for all measures (semi-one-sided-maximizers)

Tuesday 22 December 2026, PT. Addendum to `constructor_A.md` (frozen, md5 294025f1d9096a32c4ebd4f546150f43); its notation is used, and "[S5, …]", "[S5b, …]" as
there. Finished 12:31 and frozen (READY_A2.txt).

**Status: PARTIAL.** Proved: Conjecture X for a head K follows if for every measure at least one point of the support satisfies an inequality between |v|
and ‖v‖ in which the mass does not occur (Proposition 6). The version with constants gives N134. The point is that at a maximizer |v| is constant on
the support, so the *minimum* of |v| over the support is enough, while the average over the measure is not (inequality (S) of [S5] is false). For heads
with one element the inequality reduces to a concrete one for δ_μ = exp(−2Σμ̂(q)z^q) (Proposition 7), and it holds for k ≤ 2 (Remark 8). For measures
with one atom it holds for every k (Proposition 9, an inequality for Laguerre polynomials), and this gives Conjecture X for one atom and every
head with one element.
**Not claimed:** the inequality (S-min) in general, Conjecture X for all measures and any head other than {1,…,n} and {2}, N134. Numerically (S-min) survived all
searches (Section 3).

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

**Proposition 9 (one atom) [proved].** Let L_n^{(α)} be the Laguerre polynomials, L_n = L_n^{(0)}, and x ≥ 0. For k ≥ 2

    Σ_{i<k}L_i^{(−1)}(x)² − L_{k−1}(x)² = x[ Σ_{n=0}^{k−2} L_n(x)²/(n+1) + L_{k−2}^{(1)}(x)²/(k−1) + Σ_{n=0}^{k−3} L_n^{(1)}(x)²/((n+1)(n+2)) ],

and for k = 1 the left side is 0. Consequently, for a point mass μ = Mδ_ζ (ζ ∈ 𝕋, M ≥ 0) the inequality in (m_k) holds for every k ≥ 1, and
|δ̂_μ(k)|² ≤ 4M²Σ_{i<k}|δ̂_μ(i)|². Equivalently, L_k^{(−1)}(x)² ≤ x²Σ_{i<k}L_i^{(−1)}(x)² for all x ≥ 0 and k ≥ 1.

**Remark 10 [proved].** Let μ ≠ 0 be a finite positive measure, k ≥ 1, G(t) = Σ_{i<k}|δ̂_{tμ}(i)|² for t ≥ 0, and p_k, G = G(1) as above. (a) G′(1) = 2∫(G − |p_k|²)dμ.
Hence there is t ∈ (0,1] such that the inequality of (m_k) holds for tμ. (b) ∫_𝕋|D|(|p_k|²)dμ = −Σ_{i<k}i|δ̂_μ(i)|² ≤ 0.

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

*Proof of Proposition 9.* Put b_i = L_i^{(−1)}(x), A_n = Σ_{i≤n}b_i and T_n = Σ_{j≤n}A_j, T_{−1} = 0. The generating functions Σ_iL_i^{(α)}(x)z^i = (1−z)^{−α−1}exp(−xz/(1−z)) give
A_n = L_n(x) and T_n = L_n^{(1)}(x). From z(d/dz)exp(−xz/(1−z)) = −xz(1−z)^{−2}exp(−xz/(1−z)) we get n b_n = −xT_{n−1} for n ≥ 1. Let D_k = Σ_{i<k}b_i² − A_{k−1}². Then D_1 = 0 and, for k ≥ 1,
D_{k+1} − D_k = b_k² − A_k² + A_{k−1}² = −2b_kA_{k−1} = (2x/k)T_{k−1}A_{k−1}. As A_n = T_n − T_{n−1}, 2T_nA_n = A_n² + T_n² − T_{n−1}², so D_k = xΣ_{n=0}^{k−2}(A_n² + T_n² − T_{n−1}²)/(n+1). Summation by
parts of the last two terms, Σ_{n=0}^{k−2}(T_n² − T_{n−1}²)/(n+1) = T_{k−2}²/(k−1) + Σ_{n=0}^{k−3}T_n²(1/(n+1) − 1/(n+2)), gives the identity.
*One atom.* For μ = Mδ_ζ, μ̂(q) = Mζ̄^q and δ_μ(z) = exp(−xζ̄z/(1−ζ̄z)) with x = 2M; so δ̂_μ(i) = b_iζ̄^i. Hence p_k(ζ) = A_{k−1}, G = Σ_{i<k}b_i², and D_k ≥ 0 is (m_k) for μ. For the
coefficient bound consider μ_t = tMδ_ζ, 0 ≤ t ≤ 1, y(t) = δ̂_{μ_t}(k), and p^{(t)}, G(t) for μ_t. By Remark 10(a) for μ_t, G′(t) = 2M(G(t) − |p^{(t)}(ζ)|²) ≥ 0. From
∂_tδ_{μ_t} = −2M(Σ_{q≥1}ζ̄^qz^q)δ_{μ_t} we get y′(t) = −2MΣ_{q=1}^kζ̄^qδ̂_{μ_t}(k−q) = −2Mζ̄^kp^{(t)}(ζ), so |y′| ≤ 2MG^{1/2}. Where y ≠ 0,
(|y|/G^{1/2})′ ≤ |y′|/G^{1/2} − |y|G′/(2G^{3/2}) ≤ 2M. Since y(0) = 0, integrating from the last zero of y in [0,1] gives |y(1)| ≤ 2M G(1)^{1/2}. ∎

*Proof of Remark 10.* For a finite real measure ν and small ε let δ_ε = δ_{μ+εν}, p_ε = Σ_{i<k}δ̂_ε(i)z^i. We have ∂_εδ_ε = −2(Σ_{q≥1}ν̂(q)z^q)δ_ε, and only the part p_ε of δ_ε contributes to
the frequencies below k. With r_q = (|p_k|²)^(q) this gives, at ε = 0, ∂_ε‖p_ε‖² = −4ReΣ_{q≥1}ν̂(q)conj(r_q). On the other hand ∫|p_k|²dν = Σ_qr_qconj(ν̂(q)) = ν(𝕋)G + 2ReΣ_{q≥1}ν̂(q)conj(r_q).
So ∂_ε‖p_ε‖² = 2(ν(𝕋)G − ∫|p_k|²dν). (∗) Both sides are linear in the numbers ν̂(q), |q| < k; so (∗) also holds for ν = |D|μ, where ν̂(q) = |q|μ̂(q).
(a) (∗) with ν = μ is the formula for G′(1). If (m_k) failed for tμ for every t ∈ (0,1], then G′(t) = 2∫(G(t) − |p_k^{(t)}|²)dμ < 0 on (0,1], and G(1) < G(0) = 1. But G(1) ≥ |δ̂_μ(0)|² = 1.
(b) Let μ_r = P_r∗μ. Then δ_{μ_r}(z) = δ_μ(rz), so Σ_{i<k}|δ̂_{μ_r}(i)|² = Σ_{i<k}r^{2i}|δ̂_μ(i)|², with derivative 2Σ_{i<k}i|δ̂_μ(i)|² at r = 1. By (∗) with ν = |D|μ, ν(𝕋) = 0, it is −2∫|p_k|²d(|D|μ) =
−2∫|D|(|p_k|²)dμ. ∎

## 3. Numerics [numerical; no proof uses it] (`code_A/`)
- *(S-min)* (`smin_climb.py`): hill climbs that maximize min_{supp μ}|v|²/Ψ_n(‖v‖²) over the measure (up to 6 atoms, mass up to 24) for random heads. 979 climbs
  (n ≤ 6, max K ≤ 30) and 106 climbs restricted to masses ≥ ½ (`smin_climb.txt`, `smin_climb_mass.txt`): the largest quotients are 1 up to rounding, and
  at most 1 when recomputed with 200 bits. Most climbs end at measures where v is close to 1 and the quotient tends to 1 for trivial reasons (for
  example K = {2} and one atom of mass 1, where δ̂_μ(2) = 0). Among the 60 climbs with masses ≥ ½ that ended with ‖v‖² > 1.5 the largest quotient was
  1.000000. For periodic measures and heads q·{1,…,n} the quotient is 1. The measure that refutes (S) has the average quotient 1.0851 and the
  minimum quotient 0.1200 (`smin_controls.py`).
- *Local maxima* (`local_maxima_s.py`). 1979 local maxima of cost_μ(K) over measures of fixed mass, found by ascent from random starts (n ≤ 4, max K ≤ 20,
  masses 0.37 to 12): at all of them max|v|² ≤ Ψ_n(‖v‖²) up to rounding.
  At the 96 maximizers of the survey in constructor_A.md the quotient lies between 0.41 and 1; it is 1 exactly for the heads q·{1,…,n}, and at most 0.85 for
  the others (`survey_psi.py`).
- *(m_k)* (`minlemma.py`): 60 000 random measures with 2 ≤ k ≤ 15 and masses between 0.3 and 24, largest quotient min|p_k|²/G = 0.979; hill climbs with masses up to
  40 reached 1.000000 at a 3-periodic measure for k = 3. No violation.

## 4. What is missing
- (S-min) for all measures, or only for maximizers, gives Conjecture X. For n = 1 this is (m_k): for every positive measure μ some point ζ of its support satisfies
  |Σ_{i<k}δ̂_μ(i)ζ^i|² ≤ Σ_{i<k}|δ̂_μ(i)|². The function |p_k|² − G has mean 0 on 𝕋 and depends only on μ̂(1), …, μ̂(k−1).
- *What is known on (m_k).* It holds for k ≤ 2, for one atom and every k (Proposition 9; this is the case i = 1 of Lemma P in [S5b, Section 7]), and for some multiple
  tμ, 0 < t ≤ 1, of every measure (Remark 10(a)). In the proof of Proposition 9 the sum is positive because all terms come from the atom itself. For several atoms, the
  analogous sum at an atom ζ_j contains terms from the other atoms, and they have no sign; by Remark 10(a) the average over μ of these sums is G′(1)/2, which can be
  negative (Remark 8). So one needs a choice of the atom, not an average.
- *At maximizers for K = {k}* there is more information. By Proposition 7, V² − |v|² has the coefficient a = δ̂_μ(k)/G at z^k and the mean V² − ‖v‖². By Fejér and Riesz it is
  |h|² with a polynomial h = Σ_{j≤k}h_jz^j that vanishes at the atoms, so h_kconj(h_0) = a and V² − ‖v‖² = Σ_j|h_j|² ≥ 2|a|. Equality holds if and only if h = c(z^k − λ) with |λ| = 1;
  then all atoms lie on a rotation of the k-th roots of unity. (S-min) for {k} at such a maximizer is Σ_j|h_j|² ≤ 2|h_0h_k|G^{1/2}. I did not find a proof.

## 5. Points an auditor should attack
1. Proposition 6(a): the right derivative of Γ∘c when c is not differentiable, and c′(M+) at M where several maximizers exist (only one with V = V_K^+ is used).
2. Proposition 7: the formula v = 1 − (δ̂(k)/G)g and that the triangle inequality is used in the right direction.
3. Section 4, second item: G′ along the ray, and that G(0) = 1 is the minimum of G.

## 6. Literature
Nothing beyond the searches of constructor_A.md. (m_k) and (S-min): I found no statement of this kind. For functions of the form δ_μ e^{−M} = exp(−H_μ), zero-free
functions in the unit ball of H^∞, coefficient inequalities of a different kind are the subject of the Krzyż conjecture; I did not look for relations.
