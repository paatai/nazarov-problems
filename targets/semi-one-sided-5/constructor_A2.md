Curated by Paata Ivanisvili

# Constructor report A2 — N134: a flow for the cost, a corrected sufficient inequality, and the case of one atom (semi-one-sided-5)

Tuesday 22 December 2026, PT. Addendum to constructor_A.md (frozen, md5 66daa992f71c400f6029ebe323692742) and ERRATA_A.md; the notation of
constructor_A.md is used. Finished 10:27 PT, 22 December 2026 and frozen (READY_A2.txt).

**Status: PARTIAL.** Proved: a linear flow for the numbers that make up the cost along a ray μ = Mμ̄ (Proposition 5); Conjecture X follows from
an inequality (Z′) that is much weaker than the refuted inequality (S) (Proposition 6); for one atom, Conjecture X follows from a pointwise
bound for one explicit orthonormal system of Laguerre type (Corollary 5.1). Not claimed: Conjecture X, (Z′), the bound in Corollary 5.1, or
any case of N134 beyond constructor_A.md. Counterexamples to four natural stronger statements are given (Section 5).

---

## 1. Claims

**Notation.** Let μ be a finite positive measure on 𝕋, δ = δ_μ, φ = 1/δ_μ (a formal power series), K = {k_1 < … < k_n} ⊂ {1,2,…}, k_0 = 0. Let e_0,…,e_n be the
Gram–Schmidt orthonormalization in H² (positive leading coefficients) of the polynomials C_{k_0} = 1, C_{k_1}, …, C_{k_n}, C_k = Σ_{i≤k}conj(δ̂(k−i))z^i; so e_i has
degree k_i. Put α_i = ⟨φ,e_i⟩ = Σ_qφ̂(q)conj(ê_i(q)) (a finite sum) and G_{im} = ∫ē_ie_mdμ̄ for a probability measure μ̄. Let
Λ(M,n) = Σ_{q≤n}E_q(M). By the generating functions of the Laguerre polynomials, E_q(M) = L_q^{(−1)}(−2M) and Λ(M,n) = L_n(−2M).

**Proposition 5 (flow) [proved].**
(a) cost_μ({k_1,…,k_j})² = Σ_{i=0}^j|α_i|² for 0 ≤ j ≤ n; in particular α_0 = 1.
(b) Along μ = Mμ̄, M ≥ 0: dα_i/dM = (G_ii−1)α_i + 2Σ_{m<i}G_{im}α_m for 0 ≤ i ≤ n, and α_i = 0 for i ≥ 1 at M = 0.
(c) If G_ii ≤ 1 for all i ≤ n at every mass M′ ∈ [0,M], then |α_i(M)| ≤ E_i(M) for i ≤ n, hence cost_{Mμ̄}({k_1,…,k_j}) ≤ D(M,j) for all j ≤ n.

**Corollary 5.1 (one atom).** Let μ̄ = δ_ζ be a point mass. If |e_i(ζ)| ≤ 1 for 1 ≤ i ≤ n and all masses M′ ∈ [0,M], then Conjecture X holds for Mδ_ζ
and K. By rotation one may take ζ = 1. Equivalent Laguerre form of the hypothesis: for a = 2M′ and the Gram–Schmidt orthonormalization
q_0,…,q_n of the Laguerre polynomials L_0, L_{k_1}, …, L_{k_n} in L²([a,∞), e^{−(s−a)}ds), |q_i(a)| ≤ 1.

**Proposition 6 (a sufficient inequality) [proved, conditional].** Suppose that for every probability measure μ̄, every M ≥ 0 and every finite nonempty
K, the minimizer v = v_{Mμ̄,K} satisfies

  (Z′)  ∫|v|²dμ̄ ≤ Λ(M,|K|)².

Then Conjecture X holds, and e^{2M}(D(M,|K|)² − cost_{Mμ̄}(K)²) is a nondecreasing function of M. More generally, if μ_s, 0 ≤ s ≤ 1, is a C¹ path of positive
measures with μ_0 = 0 and ν_s = dμ_s/ds ≥ 0, and if ∫|v_{μ_s,K}|²dν_s ≤ ν_s(𝕋)Λ(μ_s(𝕋),|K|)² for all s, then cost_{μ_1}(K) ≤ D(μ_1(𝕋),|K|). In (Z′)
equality holds for point masses and K = {1,…,n}.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Proposition 5 (a)–(c), Corollary 5.1, Proposition 6 | [proved] §3, §4 |
| "|e_i(ζ)| ≤ 1 for one atom" (Lemma P) | [open]; numerical evidence §6 |
| (Z′), Conjecture X | [open]; numerical evidence §6 |
| (S); "max|v| ≤ Λ"; "∫|e_i|²dμ̄ ≤ 1 for all measures" | [false], §5 |

## 3. Proof of Proposition 5 and Corollary 5.1
**(a)** For k ≥ 1, ⟨φ,C_k⟩ = Σ_{i≤k}φ̂(i)δ̂(k−i) = (φδ)^(k) = 0, and ⟨φ,C_0⟩ = φ̂(0) = 1. Let W_j = span{e_0,…,e_j} = span{C_0,C_{k_1},…,C_{k_j}} and let P_j be the
orthogonal projection of (polynomials of degree ≤ max K) onto W_j; ⟨φ,w⟩ for w ∈ W_j only involves φ_{≤max K}. The vector v_j = Σ_{i≤j}α_ie_i = P_jφ_{≤max K}
satisfies ⟨v_j,C_k⟩ = ⟨φ,C_k⟩ for C_k ∈ W_j, that is, ⟨v_j,C_0⟩ = 1 and ⟨v_j,C_{k_i}⟩ = 0 for i ≤ j; and v_j ∈ W_j. The minimizer for {k_1,…,k_j} is the vector of
least norm with these conditions, and it lies in W_j; the conditions determine a unique vector of W_j. So v_j is the minimizer, and
cost_μ({k_1,…,k_j})² = ‖v_j‖² = Σ_{i≤j}|α_i|². For j = 0, v_0 = 1 and α_0 = ⟨φ,1⟩ = 1.

**(b)** Let N = max K and consider everything in ℂ^{N+1} (coefficient vectors). We have δ_{Mμ̄} = exp(−Mg) with g = 2Σ_{q≥1}μ̄̂(q)z^q.
The operator A f = P_+(ḡf) maps polynomials of degree ≤ N to polynomials of degree < N (P_+(ḡz^k) = Σ_{q=1}^kconj(ĝ(q))z^{k−q}). Since
C_k(M) = P_+(conj(δ_{Mμ̄})z^k) and Toeplitz operators with antianalytic symbols multiply, C_k(M) = exp(−MA)z^k and dC_k/dM = −AC_k. Let X be the
matrix with columns C_{k_0},…,C_{k_n}, X = QR with orthonormal columns e_i of Q and R upper triangular with positive diagonal. From (a),
X*φ = (1,0,…,0)^T (column of the numbers ⟨φ,C_{k_j}⟩), and X* = R*Q*, so R*α = (1,0,…,0)^T with α = Q*φ. Differentiating, α′ = −(R′R^{−1})*α. From
X′ = −AX we get Q*Q′ + R′R^{−1} = −W with W = Q*AQ, W_{mi} = ⟨Ae_i,e_m⟩. Here Q*Q′ is skew-Hermitian, and T := R′R^{−1} is upper triangular
with real diagonal. Comparing entries below the diagonal, (Q*Q′)_{im} = −W_{im} for i > m, hence (Q*Q′)_{mi} = conj(W_{im}) for m < i, so
T_{mi} = −W_{mi} − conj(W_{im}) for m < i and T_ii = −Re W_ii. Therefore

    α_i′ = −Σ_{m≤i}conj(T_{mi})α_m = (Re W_ii)α_i + Σ_{m<i}(conj(W_{mi}) + W_{im})α_m .

If μ̄ has a trigonometric polynomial as density, then ⟨Ae_i,e_m⟩ = ∫ḡe_iē_mdm, and since Re g = dμ̄/dm − 1 on 𝕋,
conj(W_{mi}) + W_{im} = 2∫(Re g)ē_ie_mdm = 2(G_{im} − ⟨e_m,e_i⟩) = 2G_{im} for m ≠ i, and Re W_ii = ∫(Re g)|e_i|²dm = G_ii − 1. Both sides of these
identities are, for fixed e's, affine functions of the numbers μ̄̂(q), |q| ≤ N, and depend continuously on them; by Fejér means every μ̄ is a
limit of such densities in these finitely many coefficients. So the identities, and (b), hold for all μ̄. At M = 0, C_k = z^k, e_i = z^{k_i} and
φ = 1, so α_i = 0 for i ≥ 1.

**(c)** The matrix G is positive semidefinite (a Gram matrix in L²(μ̄)), so G_ii ≤ 1 for all i implies |G_{im}| ≤ 1. By (b), where α_i ≠ 0,
d|α_i|/dM = (G_ii−1)|α_i| + 2Re(conj(α_i)Σ_{m<i}G_{im}α_m)/|α_i| ≤ 2Σ_{m<i}|α_m|. The function E_i satisfies E_i′ = 2Σ_{m<i}E_m (constructor_A.md,
Section 6). Induction on i: if |α_m| ≤ E_m on [0,M] for m < i, let M_0 be the last zero of α_i in [0,M] (or M_0 = 0, where α_i(0) = 0 for i ≥ 1); then
|α_i(M)| ≤ |α_i(M_0)| + ∫_{M_0}^M2Σ_{m<i}E_m = E_i(M) − E_i(M_0) ≤ E_i(M). With (a), cost² ≤ Σ_{i≤j}E_i² = D(M,j)². ∎

*Corollary 5.1.* For μ̄ = δ_ζ, G_ii = |e_i(ζ)|², and (c) applies. Rotation: replacing μ by its image under z ↦ ζ̄z (which moves an atom at ζ to 1) replaces
δ̂(q) by ζ^qδ̂(q), C_k(z) by ζ̄^kC_k(ζz), and e_i by a unimodular multiple of e_i(ζ·), so the values |e_i(ζ)| become |e_i(1)| for the atom at 1. Laguerre form: for the atom at 1
and mass M′, δ̂(j) = L_j^{(−1)}(a), a = 2M′ (generating function exp(−az/(1−z)) = Σ_jL_j^{(−1)}(a)z^j). The map U : z^m ↦ ℓ_m(u) = L_m(u)e^{−u/2} is unitary from H²
onto L²(0,∞), and by the addition formula L_k(a+u) = Σ_{m≤k}L_{k−m}^{(−1)}(a)L_m(u) we get UC_k(u) = L_k(a+u)e^{−u/2}. For polynomials f of degree ≤ N,
f(1) = Σ_m f̂(m) = (Uf)(0), because ℓ_m(0) = 1. Hence Ue_i(u) = q_i(a+u)e^{−u/2} with q_i as in the statement, and e_i(1) = q_i(a). ∎

## 4. Proof of Proposition 6
*Along a ray.* Let c(M) = cost_{Mμ̄}(K)², n = |K|, d(M) = D(M,n)². By constructor_A.md, Proposition 3(c), c′ = 2(∫|v|²dμ̄ − c), and by its Section 6,
d′ = 2(Λ(M,n)² − d). So (Z′) gives (c−d)′ ≤ −2(c−d), that is, (e^{2M}(c−d))′ ≤ 0. As c(0) = d(0) = 1, c ≤ d for all M ≥ 0, and e^{2M}(d−c) is
nondecreasing.
*Along a path.* Put m_s = μ_s(𝕋) and c_s = cost_{μ_s}(K)². The entries of B[K], B[K−1] are polynomials in finitely many Fourier coefficients of μ_s,
and det B[K−1] ≥ 1, so c_s is C¹, and by Proposition 3(c) its derivative is c_s′ = 2(∫|v_s|²dν_s − ν_s(𝕋)c_s). Hence c_s′ ≤ 2ν_s(𝕋)(Λ(m_s,n)² − c_s), while
(d(m_s))′ = ν_s(𝕋)d′(m_s) = 2ν_s(𝕋)(Λ(m_s,n)² − d(m_s)). So w_s = c_s − d(m_s) satisfies w_s′ ≤ −2ν_s(𝕋)w_s and w_0 = 0, and Gronwall's inequality gives w_1 ≤ 0.
*Equality.* For μ̄ = δ_ζ and K = {1,…,n}, v = φ_{≤n} with φ̂(q) = E_q(M)ζ̄^q (constructor_A.md, Theorem 2), so |v(ζ)| = Λ(M,n). ∎

## 5. Statements that fail (all checked with 600 or more bits)
1. **(S)** (constructor_A.md, Proposition 4) fails: K = {6}, atoms of weights 0.167, 0.673, 0.16 at e^{2πix}, x = 0.3556, 0.9791, 0.5985, M = 11.934:
   ∫|v|²dμ̄ = 78.934 > Ψ_1(‖v‖²) = 72.745 (`s_counterexample.py`).
2. **∫|e_i|²dμ̄ ≤ 1** fails for general measures: for the same μ̄, K = {6} and M = 11.934, ∫|e_1|²dμ̄ = 1.12872 (`one_atom.py`). So Proposition 5(c)
   cannot be applied to all measures, and the termwise inequality |α_i|′ ≤ 2Σ_{m<i}|α_m| fails as well.
3. **max_𝕋|v| ≤ Λ(M,|K|)** fails: K = {3,6,9,12}, M = 1.0275, six atoms of weights (0.3513, 0.2839, 0.0185, 0.0429, 0.0106, 0.2929) at
   x = (0.62066, 0.95487, 0.96006, 0.96457, 0.75003, 0.2908) (weights normalized to sum 1): max|v|/Λ = 1.2673 (`z_climb.py`). So (Z′) really needs μ̄ to be the measure
   that defines δ.
4. The one-term lemma ∫|δ_{<k}|²dμ̄ ≤ ‖δ_{<k}‖² fails (ratio 1.127; this is item 2 for K = {k}).

## 6. Numerics [numerical; no proof uses it] (`code_A/`)
- *(Z′)* and *Conjecture X* at large masses: `z_climb.py Zp`: 4116 hill climbs over measure (up to 7 atoms), mass 0.5–40 and head (n ≤ 7,
  positions ≤ 60); the largest value of ∫|v|²dμ̄/Λ² is 1.000000, for one atom and K = {1,…,n}. `large_mass_climb.py X`: 10 743 hill climbs,
  mass 5–40: no violation of Conjecture X; equality only for one atom and {1,…,n}. The best cases were recomputed with 600 bits.
  `z_climb.py Zp` for n ≤ 2, positions ≤ 100 and masses up to 100 (the region where (S) fails): 2166 climbs, no violation. For fixed heads
  (`z_fixed_heads.py`: 733 random heads with 2 to 5 terms, not of the form q·{1,…,n}, where q-periodic measures give equality; measure and mass
  in [0.5,60] optimized) the largest ratio is 0.39, attained at the smallest mass. (For M → 0 both sides of (Z′) tend to 1 for every head.)
- *Lemma P* (one atom at 1): `one_atom.py`: 9467 hill climbs (n ≤ 7, positions ≤ 80, M ≤ 20), restricted to indices i for which
  {k_1,…,k_i} ≠ {1,…,i}: |e_i(1)| < 1 in all cases, with values near 1 only for M → 0 (where all |e_i(1)| = 1). If {k_1,…,k_i} = {1,…,i}, then
  |e_i(1)| = 1. (An earlier test included i = 0, where the value is trivially 1; it said nothing.)
- *The coordinator's product inequality* (UP): (U−1)·min_k log(cost(K)²/cost(K∖k)²) stayed below 2.75 in 1308 climbs with M ≤ 8 and below 2.45
  in 2014 climbs with 3 ≤ M ≤ 40; the coordinator found 3.48. No violation found.
- A bug was found and fixed on the way: in the ball arithmetic library used here, a ball around 0 raised to the power 2 gives NaN. The
  outputs of `recheck.py` and `s_counterexample.py` were identical before and after the fix.

## 7. Smallest missing lemmas
(L1) *One atom.* Lemma P: for all a ≥ 0 and all k_1 < … < k_n, the orthonormalization q_i of L_0, L_{k_1}, …, L_{k_n} in L²([a,∞), e^{−(s−a)}ds) satisfies
|q_i(a)| ≤ 1. With Corollary 5.1 this proves Conjecture X for one atom.
(L2) *General measures.* (Z′) for all μ̄, or along some path for each μ. By Proposition 6 this gives Conjecture X, hence N134 (constructor_A.md,
Theorem 1). For N134 a weaker bound with constants is enough: if ∫|v|²dμ̄ ≤ Λ̃(M,n)² with an increasing Λ̃, the same comparison gives
cost² ≤ e^{−2M}(1+2∫_0^Me^{2t}Λ̃(t,n)²dt), and cost ≤ c_0e^{Bn+AM} for constants suffices.

## 8. Literature
The majorant Λ(M,n) = L_n(−2M) is the one in R. Zhang, arXiv:2607.10501 (2026), Lemma 3.3: for sums of m+1 exponentials with arbitrary real
frequencies, the orthonormal (Takenaka–Malmquist) functions on (0,∞) with weight e^{−αu} are bounded at −r by √α e^{αr/2}L_m(−αr), uniformly in
the frequencies. The proof there multiplies by inner factors (Volterra operators) and majorizes each step. Lemma P and (Z′) have the same form
("sparse is no worse than dense, with the Laguerre majorant"), but the orthogonal systems are different (here: Laguerre polynomials with
gaps on a shifted half-line), and we have not been able to transfer the argument. A classical model for sparse orthogonal systems whose
values at an endpoint are controlled uniformly in the exponents are the Müntz–Legendre polynomials (P. Borwein, T. Erdélyi, J. Zhang,
Trans. Amer. Math. Soc. 342 (1994), 523–542); we have not read that paper for this purpose.

## 9. Points an auditor should attack
1. Proposition 5(a): that the minimizer lies in span{C_0,C_k} and is the projection of the formal series φ. 2. 5(b): the triangular
bookkeeping (which of T, W is transposed), the skew-Hermitian part, and the passage from smooth densities to all measures. 3. 5(c): the zero set
of α_i and the case α_i ≡ 0. 4. Corollary 5.1: the identity e_i(1) = q_i(a) and the addition formula with parameter −1. 5. Proposition 6: the chain
rule along the path and the sign in Gronwall's inequality.
