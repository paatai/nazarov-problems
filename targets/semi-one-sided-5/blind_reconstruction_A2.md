Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the second set of statements of semi-one-sided-5 (N134): flows for the cost

Started Tuesday 22 December 2026, 11:01 PT; proofs of Statements 1–6 written by 11:05 PT, Statement 7 by 11:07 PT, literature search 11:07 PT, final version 11:08 PT. Level 1 throughout; the hints were not opened.

**Sources used.** Only `blind_statements_A2.md` and the common rules. The statements file does not allow the paper `paper/semi-one-sided` as a black box, and nothing from it is used; all proofs below are self-contained. Disclosure: in an earlier task I made editorial corrections in that paper after its audits. I have not opened it, or any other file of the target folder, for this reconstruction.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| 1 (E_q, Λ as Laguerre polynomials) | VALID | Section 2 |
| 2 (cost² = Σ|α_i|², α_0 = 1) | VALID | Section 3 |
| 3 (flow of the α_i) | VALID | Section 4 |
| 4 (G_ii ≤ 1 implies |α_i| ≤ E_i and cost ≤ D) | VALID | Section 5 |
| 5 (one atom, Laguerre polynomials on [a,∞)) | VALID (one clarification of the wording) | Section 6 |
| 6 (energy bound implies cost ≤ D, monotonicity) | VALID; a weaker hypothesis is enough | Section 7 |
| 7 (a), (b) (counterexamples) | VALID, both, certified in ball arithmetic: G_11 = 1.1287…, ∫|v|²dμ̄ = 78.93… > Ψ_1(‖v‖²) = 72.74…; max|v| ≥ 1.267·Λ(M,4) | Section 8 |

No statement needs a correction. Only the notation in Statement 5 should say that the polynomials q_i depend on a (Section 6).

## 1. Notation and three algebraic facts

⟨f,g⟩ = ∫f ḡ dm, 𝒫 = the polynomials in z. For a formal power series f and p ∈ 𝒫 put [f,p] = Σ_qf̂(q)conj(p̂(q)) (a finite sum); [f,p] = ⟨f,p⟩ if f ∈ H². For a formal power series g let T_ḡ: 𝒫 → 𝒫 be the linear map with
 T_ḡz^k = Σ_{j=0}^kconj(ĝ(j))z^{k−j}.

**(1.1)** T_f̄T_ḡ = T_{conj(fg)}: both sides map z^k to Σ_sconj(Σ_{j+l=s}ĝ(j)f̂(l))z^{k−s}. In particular these maps commute.
**(1.2)** [gf,p] = [f,T_ḡp]: for p = z^k both sides are Σ_jĝ(j)f̂(k−j); both sides are conjugate-linear in p.
**(1.3)** C_k = T_{conj(δ_μ)}z^k. C_k has degree k and leading coefficient conj(δ̂_μ(0)) = 1; C_0 = 1. For v ∈ H², (δ_μv)^(k) = [δ_μv,z^k] = ⟨v,C_k⟩ by (1.2).

For a *probability* measure μ̄ let h(z) = Σ_{q≥1}μ̄^(q)z^q and A = T_h̄. A lowers the degree.
**Lemma 1.** *For p, r ∈ 𝒫: ⟨Ap,r⟩+⟨p,Ar⟩ = ∫p r̄ dμ̄−⟨p,r⟩.*
Proof. Both sides are sesquilinear, so let p = z^a, r = z^b. ⟨Az^a,z^b⟩ = conj(ĥ(a−b)) = conj(μ̄^(a−b)) = ∫ζ^{a−b}dμ̄ if a > b, and 0 otherwise. ⟨z^a,Az^b⟩ = ĥ(b−a) = ∫ζ^{a−b}dμ̄ if b > a, and 0 otherwise. For a = b the left side is 0 and the right side is μ̄(𝕋)−1 = 0. ∎
(In other words, 1+2 Re h is the Poisson integral of μ̄.)

For μ = Mμ̄ we have δ_μ = exp(−2Mh), φ_μ = exp(2Mh). The coefficients are polynomials in M, and coefficientwise ∂_Mδ_μ = −2hδ_μ, ∂_Mφ_μ = 2hφ_μ. With (1.1) and (1.3)
**(1.4)** ∂_MC_k = T_{conj(−2hδ_μ)}z^k = −2AC_k.
With Lemma 1 this gives
**(1.5)** ∂_M⟨C_k,C_l⟩ = −2⟨AC_k,C_l⟩−2⟨C_k,AC_l⟩ = 2⟨C_k,C_l⟩−2∫C_kC̄_ldμ̄.

## 2. Statement 1

Definition: L_q^{(α)}(x) = Σ_{j=0}^qC(q+α,q−j)(−x)^j/j!, C(y,i) = y(y−1)…(y−i+1)/i!, for all real α. The classical generating function is
 Σ_{q≥0}L_q^{(α)}(x)z^q = Σ_j((−xz)^j/j!)Σ_{i≥0}C(i+j+α,i)z^i = Σ_j((−xz)^j/j!)(1−z)^{−j−α−1} = (1−z)^{−α−1}exp(−xz/(1−z)),
by the binomial series; it holds for every real α as an identity of formal power series. With α = −1, x = −2M the right side is exp(2Mz/(1−z)), so E_q(M) = L_q^{(−1)}(−2M). Λ(M,n) is the coefficient of z^n in (1−z)^{−1}exp(2Mz/(1−z)), which is the case α = 0; so Λ(M,n) = L_n(−2M). ∎

Consequences used below: ∂_Mexp(2Mz/(1−z)) = 2(z+z²+…)exp(2Mz/(1−z)), that is
**(2.1)** E_i′ = 2Σ_{m<i}E_m, E_0 = 1, E_i(0) = 0 for i ≥ 1; so E_i ≥ 0 for M ≥ 0. With D² = Σ_{i≤n}E_i², Λ = Σ_{i≤n}E_i:
**(2.2)** (D²)′ = 4Σ_{m<i≤n}E_mE_i = 2Λ²−2D², D(0,n) = 1.

## 3. Statement 2

Fix μ and K, and let V_j = span{C_{k_0},…,C_{k_j}} = span{e_0,…,e_j}; the C_{k_i} have different degrees, so they are linearly independent, and V_j has dimension j+1. By (1.3) v is admissible for {k_1,…,k_j} iff ⟨v,C_0⟩ = 1 and ⟨v,C_{k_i}⟩ = 0, 1 ≤ i ≤ j. These are finitely many linearly independent continuous conditions, so the admissible set is a nonempty closed affine subspace of H², parallel to V_j^⊥, and its unique element v_j of minimal norm is the one that lies in V_j. Let 𝓛(p) = [φ_μ,p] for p ∈ 𝒫. By (1.2), (1.3)
 𝓛(C_k) = [φ_μ,T_{conj(δ_μ)}z^k] = [δ_μφ_μ,z^k] = [1,z^k], that is, 𝓛(C_0) = 1 and 𝓛(C_k) = 0 for k ≥ 1.
So the conjugate-linear functionals p ↦ ⟨v_j,p⟩ and 𝓛 agree on the basis C_{k_0},…,C_{k_j} of V_j, hence on V_j. In particular ⟨v_j,e_i⟩ = 𝓛(e_i) = α_i for i ≤ j, and since v_j ∈ V_j
**(3.1)** v_j = Σ_{i=0}^jα_ie_i, cost_μ({k_1,…,k_j})² = Σ_{i=0}^j|α_i|².
As e_0 = C_0 = 1, α_0 = φ̂_μ(0) = 1. ∎

(The numbers α_i do not depend on j; this is why one sequence serves all j.)

## 4. Statement 3

Let μ = Mμ̄, M ≥ 0. The Gram matrix (⟨C_{k_i},C_{k_j}⟩)_{i,j} is positive definite for every M, and its entries are polynomials in M (with complex coefficients). The formulas of the Gram–Schmidt process use only arithmetic operations and square roots of positive functions. So e_i = Σ_{j≤i}r_{ij}C_{k_j} with C^∞ functions r_{ij} of M and r_ii > 0; here r_ii is the leading coefficient of e_i, by (1.3). A prime denotes ∂_M.

By (1.4), e_i′ = −2Ae_i+Σ_{j≤i}r_{ij}′C_{k_j}. The last sum lies in V_i, so it equals Σ_{m≤i}s_{im}e_m, and comparing the coefficients of C_{k_i} we get s_ii = r_ii′/r_ii ∈ ℝ. Put s_{im} = 0 for m > i. We differentiate ⟨e_i,e_m⟩ = 1_{i=m} and use Lemma 1:
 0 = ⟨e_i′,e_m⟩+⟨e_i,e_m′⟩ = −2(⟨Ae_i,e_m⟩+⟨e_i,Ae_m⟩)+s_{im}+conj(s_{mi}) = −2(∫e_iē_mdμ̄−1_{i=m})+s_{im}+conj(s_{mi}).
As ∫e_iē_mdμ̄ = G_{mi}, this says s_{im}+conj(s_{mi}) = 2(G_{mi}−1_{i=m}). For m = i, since s_ii is real, s_ii = G_ii−1. For m < i, s_{mi} = 0, so s_{im} = 2G_{mi}. Thus
**(4.1)** e_i′ = −2Ae_i+(G_ii−1)e_i+2Σ_{m<i}G_{mi}e_m.
Now α_i = [φ_μ,e_i], and φ_μ′ = 2hφ_μ. By (1.2), [2hφ_μ,e_i] = 2[φ_μ,Ae_i]. The bracket is conjugate-linear in the second argument, and conj(G_{mi}) = G_{im}. Hence
 α_i′ = 2[φ_μ,Ae_i]+[φ_μ,e_i′] = 2[φ_μ,Ae_i]−2[φ_μ,Ae_i]+(G_ii−1)α_i+2Σ_{m<i}G_{im}α_m,
which is the claimed system. At M = 0: δ_μ = φ_μ = 1, C_k = z^k, e_i = z^{k_i}, and α_i = φ̂_μ(k_i) = 0 for i ≥ 1. ∎

*Check:* K = {1}: C_1 = z−2M conj(c), c = μ̄^(1); e_1 = z, α_1 = φ̂_μ(1) = 2Mc, G_11 = 1, G_10 = ∫ζ̄dμ̄ = c, and α_1′ = 2c = 2G_10α_0.

## 5. Statement 4

Let G_ii ≤ 1 for all i ≤ n and all masses in [0,M] (G_00 = 1 always). By the Cauchy–Schwarz inequality in L²(μ̄), |G_{im}| ≤ (G_iiG_mm)^{1/2} ≤ 1. For i ≥ 1 let ρ_i(s,t) = exp∫_s^t(G_ii−1) ∈ (0,1], s ≤ t. Statement 3 and α_i(0) = 0 give
 α_i(t) = 2∫_0^tρ_i(s,t)Σ_{m<i}G_{im}(s)α_m(s)ds, so |α_i(t)| ≤ 2∫_0^tΣ_{m<i}|α_m(s)|ds, 0 ≤ t ≤ M.
Now use induction on i: |α_0| = 1 = E_0, and if |α_m| ≤ E_m on [0,M] for all m < i, then by (2.1) |α_i(t)| ≤ ∫_0^tE_i′ds = E_i(t). The bound for the cost follows from Statement 2: cost_{Mμ̄}({k_1,…,k_j})² = Σ_{i≤j}|α_i|² ≤ Σ_{i≤j}E_i(M)² = D(M,j)². ∎

## 6. Statement 5

Let μ = Mδ_1, a = 2M. Then μ̂(q) = M for all q and δ_μ(z) = exp(−az/(1−z)), so δ̂_μ(q) = L_q^{(−1)}(a) is real. All C_k and e_i have real coefficients.
*Values at 1.* C_k(1) = Σ_{q≤k}δ̂_μ(q) is the coefficient of z^k in (1−z)^{−1}exp(−az/(1−z)), so C_k(1) = L_k(a).
*Gram matrix.* (1.5) with μ̄ = δ_1 and ∂_a = ½∂_M gives
 ∂_a⟨C_k,C_l⟩ = ⟨C_k,C_l⟩−L_k(a)L_l(a), that is, ∂_a(e^{−a}⟨C_k,C_l⟩) = −e^{−a}L_k(a)L_l(a).
⟨C_k,C_l⟩ is a polynomial in a, so e^{−a}⟨C_k,C_l⟩ → 0 as a → ∞. We integrate over [a,∞):
**(6.1)** ⟨C_k,C_l⟩ = ∫_a^∞L_k(s)L_l(s)e^{−(s−a)}ds for all k, l ≥ 0 and a ≥ 0.
*Conclusion.* The families (C_{k_i})_{i≤n} in H² and (L_{k_i})_{i≤n} in L²([a,∞),e^{−(s−a)}ds) have the same Gram matrix. The coefficients r_{ij} of the Gram–Schmidt process with r_ii > 0 depend only on the Gram matrix. So e_i = Σ_{j≤i}r_{ij}C_{k_j} and q_i = Σ_{j≤i}r_{ij}L_{k_j} with the same real numbers r_{ij} = r_{ij}(a), and
 e_i(1) = Σ_jr_{ij}C_{k_j}(1) = Σ_jr_{ij}L_{k_j}(a) = q_i(a).
*Signs:* the convention is that the coefficient of L_{k_i} in q_i is positive.
*Consequence.* For μ̄ = δ_1, G_ii = |e_i(1)|² = q_i(a)². The masses M′ ∈ [0,M] correspond to a′ = 2M′ ∈ [0,a]. So the hypothesis |q_i(a′)| ≤ 1 is the hypothesis of Statement 4, and cost_{Mδ_1}(K) ≤ D(M,|K|). ∎

*Clarification of the wording.* The polynomials q_i depend on the end point: q_i = q_i^{[a]}. In the hypothesis "|q_i(a′)| ≤ 1 for all a′ ∈ [0,a]" one has to read q_i^{[a′]}(a′), the polynomial of the interval [a′,∞) at its left end point.

*Checks.* a = 0: q_i = L_{k_i}, e_i = z^{k_i}, and both values are 1. K = {1,…,n}: q_i(s) = L_i(s−a), so q_i(a) = L_i(0) = 1; then G_{im} = 1 for all i, m, the systems for α_i and E_i coincide, and cost_{Mδ_1}({1,…,n}) = D(M,n): equality in Statement 4. K = {2}: q_1(s) = (L_2(s)−a²/2+a)/(1+a²)^{1/2}, q_1(a) = (1−a)/(1+a²)^{1/2}, so |q_1(a)| ≤ 1 for all a ≥ 0; the hypothesis is not empty.

## 7. Statement 6

Fix a probability measure μ̄ and a finite nonempty K, n = |K|. Let v = v_{Mμ̄,K}, c(M) = ‖v‖² = cost_{Mμ̄}(K)², J(M) = ∫|v|²dμ̄. By (3.1) v = Σ_{i≤n}α_ie_i, so J = Σ_{i,m}ᾱ_iG_{im}α_m. By Statement 3 and G_{mi} = conj(G_{im})
 c′ = 2ReΣ_iᾱ_iα_i′ = 2Σ_i(G_ii−1)|α_i|²+4ReΣ_{m<i}ᾱ_iG_{im}α_m = 2Σ_{i,m}ᾱ_iG_{im}α_m−2Σ_i|α_i|²,
**(7.1)** c′ = 2J−2c, c(0) = 1.
Together with (2.2), writing D = D(M,n), Λ = Λ(M,n):
**(7.2)** ∂_M[e^{2M}(D²−c)] = 2e^{2M}(Λ²−J).
The hypothesis J ≤ Λ² makes the right side ≥ 0; this is the monotonicity. At M = 0 the bracket is 1−1 = 0. So c(M) ≤ D(M,n)² for all M ≥ 0. A finite positive measure μ ≠ 0 is Mμ̄ with M = μ(𝕋), and for μ = 0 or K = ∅ the cost is 1 = D(0,n) = D(M,0). ∎

**Remark 7.3 (what is really needed).** (i) For given μ̄, K, M only the hypothesis for this μ̄, this K and all masses in [0,M] is used. (ii) It is enough to know J ≤ Λ² at the masses with c > D². Indeed, if D²−c < 0 at M_1, let M_0 < M_1 be the last mass before M_1 with D²−c = 0; on (M_0,M_1] we have c > D², so by (7.2) e^{2M}(D²−c) is nondecreasing there and ≥ 0 at M_1, a contradiction. (iii) If Ψ_n is the function with Ψ_n(D(M,n)²) = Λ(M,n)² (D and Λ are increasing in M), then the autonomous inequality J ≤ Ψ_n(c) for all M would imply cost ≤ D too. (By (3.1), c ≥ |α_0|² = 1. For y > 1 let θ(y) > 0 be the mass with D(θ(y),n)² = y, and θ(1) = 0; θ is C¹ on (1,∞), because (D²)′ > 0 for M > 0 by (2.2). Where c > 1, (7.1) and (2.2) give (θ∘c)′ = c′/(D²)′(θ(c)) ≤ (2Ψ_n(c)−2c)/(2Ψ_n(c)−2c) = 1; since θ(c(0)) = 0, integration from the last zero of c−1 gives θ(c(M)) ≤ M.) For n = 1: D² = 1+4M², Λ = 1+2M, which is the function Ψ_1 of Statement 7(a). Statement 7(a) says that this stronger inequality is false.

## 8. Statement 7

Everything in (a) and (b) is an explicit function of finitely many decimals: moments of μ̄, the recursion kδ̂(k) = −2MΣ_{q=1}^kqμ̄^(q)δ̂(k−q), the Gram–Schmidt process, and v = Σα_ie_i. I evaluated these formulas in ball arithmetic (Arb through python-flint, 300 bits; `code_blind_A2/cost_tools.py`, `check_statement7.py`). The input decimals are taken as exact numbers, the weights are divided by their sum (in (b) this sum is 1.0001), and the constraints v(0) = 1, (δv)^(k) = 0 are recomputed at the end (the balls contain 0, radii below 10^{−80}). So the following inequalities are rigorous, not only numerical.

**(a)** ∫|e_1|²dμ̄ = G_11 = 1.12871499…, so > 1.12. |α_1| = 7.52907…, ‖v‖² = 57.68699…, ∫|v|²dμ̄ = 78.93354…, Ψ_1(‖v‖²) = (1+|α_1|)² = 72.74514…. Both claims of (a) hold.
**(b)** At ζ = exp(2πi·5677/20000): |v(ζ)| = 36.01488…, while Λ(M,4) = 28.41770…; so max_𝕋|v| ≥ 1.267Λ(M,4) > 1.2Λ(M,4). The claim holds.

*What the examples show and what they do not show.* (a) violates the hypothesis G_ii ≤ 1 of Statement 4, so that hypothesis is false in general. For |K| = 1 the two parts of (a) are related: with g = G_11 the Cauchy–Schwarz inequality gives J ≤ (1+g^{1/2}|α_1|)², so J > Ψ_1(c) is possible only if G_11 > 1. (b) shows that the pointwise bound |v| ≤ Λ on 𝕋, which would imply the hypothesis of Statement 6 at once, is false. Neither example violates the hypothesis J ≤ Λ² of Statement 6 at its own mass or the inequality cost ≤ D: in (a) J = 78.93… < Λ² = 618.41…, ‖v‖² < D² = 570.68…; in (b) J = 493.98… < Λ² = 807.56…, ‖v‖² = 176.70… < D² = 263.73… (all certified).

## 9. Sanity checks (not used)

`code_blind_A2/check_identities.py`. *Exact rational arithmetic:* Statement 1 for q, n ≤ 12; (6.1) and C_k(1) = L_k(a) for k, l ≤ 12 as identities between polynomials in a. *Random measures* (12 cases, 1 to 5 atoms, |K| ≤ 4, K ⊂ {1,…,10}, M ≤ 3): Σ|α_i|² agrees with the cost computed independently from the normal equations; central differences (step 2^{−60}) agree with Statement 3 and with (7.1) up to 10^{−34}; in all 12 cases G_ii ≤ 1 held on a grid of masses, and the conclusion of Statement 4 held.
*Degenerate cases.* K = ∅: cost 1 = D(M,0). M = 0: all e_i are monomials, cost 1. K = {1,…,n}: V_n is the space of all polynomials of degree ≤ n, e_i = z^i, G_ii = 1, α_i = φ̂_μ(i), and Statement 4 reduces to the coefficientwise bound |φ̂_μ(i)| ≤ E_i(M), which follows directly from |μ̂(q)| ≤ M; so the statements are neither trivially true nor trivially false.

## 10. Literature (searched only after the proofs were written)

arXiv abstracts, 11:07 PT: "singular inner function" with "Taylor coefficients", "atomic singular inner function", Laguerre with "model space" or "inner function", "Gram–Schmidt" with flow and Toeplitz, "minimal norm" with "Hardy space". Two web searches on (6.1) and on the extremal problem. No result came from a copy of this repository.
*Known:* Statement 1 is the classical generating function. That the Taylor coefficients of exp(−az/(1−z)) are L_q^{(−1)}(a) is standard. The proof of Statement 2 is the usual description of a minimal norm problem with finitely many linear conditions. The method of Statement 3 (differentiate a Gram–Schmidt basis along a one-parameter family) is the standard one for flows of orthonormal bases; compare the Schur flows of orthogonal polynomials on the unit circle (L. Golinskii, arXiv:math/0511269), where the weight is changed and not the vectors.
*Not found:* Statements 3–6 for the cost, identity (6.1) in this form, and the examples of Statement 7. (6.1) is elementary and may well be folklore. So: new as far as this short search can tell, apart from Statement 1 and the general principles named above.
