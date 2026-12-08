# constructor_A — bounded orthonormal bases of span{e^{iξ_j x}} (N187 = P054-Q1)

Status (2026-12-08, constructor A, first pass, NOT audited). Problem A of `NOTE.md` §2 is not solved. What is proved here
(complete proofs below, every constant tracked):

| # | Class of frequency sets Ξ | weight | constant C | tag |
|---|---|---|---|---|
| T1 | reformulations; closure under limits (incl. confluent); reduction to subsets of lattices δℤ | — | — | [proved] §1 |
| T2 | confluent limit (one point of multiplicity N: H = e^{iηx}·polynomials of degree < N) | 1_{3I} | 1 | [proved] §2 |
| T3 | any subset of a lattice ξ_0 + δℤ with δ ≥ 2π/3 (gaps arbitrary) | 1_J, J ⊂ 3I | 1 | [proved] §3 |
| T4 | separated: ξ_{j+1} − ξ_j ≥ γ_0 = π(32/27)^{1/2} ≈ 3.420 | rescaled triangle | (3/2)^{1/2} ≈ 1.225 | [proved] §4 |
| T5 | **arithmetic progressions ξ_j = ξ_0 + jδ, every step δ > 0, every N** | Geronimus weight | (π/√3)^{1/2} ≈ 1.347 | [proved] §5 |
| T6 | gluing principle: blocks with a common weight and small cross-Gram Schur norm | common | B(1−η)^{−1/2} | [proved] §6.1 |
| T7 | **confluent clusters** H = ⊕_i e^{iη_ix}P_{n_i−1}, multiplicities ≤ n_*, gaps η_{i+1} − η_i ≥ 7n_*^{9/4} | semicircle | 1.03 | [proved] §6.2 (uses Landau's Bessel bound) |
| T7' | distinct-frequency configurations close enough (non-explicitly) to a T7 configuration | semicircle | 1.04 | [proved] §6.2 |
| T7'' | as T7 with gaps ≥ 4.6n_*² | semicircle | 1.03 | [conditional on the Bessel-modulus bound (W)] Thm 6.3' |
| T8 | Christoffel barrier: every L²(w)-ONB has max_j sup_I|u_j| ≥ λ_w; λ_{1_{3I}} ≤ 1 (BE); A(1_{3I}) ⟸ flat-basis property FB | 1_{3I} | — | [proved] Rem. 6.6 |

T5 is the main new item. It contains the confluent limit (δ → 0) and the lattice case (δ ≥ 2π/3), and it covers the
intermediate regime N^{−ε} ≪ δ < 2π/3 that neither special case of the source covers (bandwidth (N−1)δ ≫ N^{1−ε}, separation
δ below the separated threshold). T7 is a mixture result (polynomial clusters + large gaps), but only at gap scale
n_*^{9/4}, far above the effective-bandwidth scale n_* where the difficulty sits. Normalisation: e^{iξx} throughout (see
NOTE §1 for the 2π-normalised source).
Smallest missing lemma (§6.3): the **two-cluster lemma** — uniform C-good pairs for P_{n−1} ⊕ e^{iDx}P_{n−1} when
0 < D < 7n^{9/4}, the critical range being D ≍ n. Numerics (§7): the natural universal candidate (frequency-ordered
Gram–Schmidt for a fixed weight) is ≤ 1.14 on I for APs, random, geometric and Cantor-like sets with N ≤ 64, but it grows
slowly in the two-cluster family with D = n (0.98, 1.16, 1.17, 1.32 for n = 16, 32, 48, 64, weight 1_{3I}). The growth is
an artefact of Gram–Schmidt: optimising over all L²(1_{3I})-ONBs (§7.4) gives ≈ 0.49–0.50 there, within 2% of the
Christoffel barrier λ ≤ 1 of Remark 6.6 [numerical]. So the evidence favours a positive answer, even with the fixed weight
1_{3I}, and the missing piece is a construction of a flat basis at the critical two-cluster scale. The Schur-norm gluing
with the Geronimus weight needs gap ≈ 0.4–0.7n² (measured), consistent with the n^{9/4} of T7 up to the Bessel bound used.

Conventions. I = [0,1], 3I = [−1,2], e_ξ(x) = e^{iξx}, H(Ξ) = span{e_ξ : ξ ∈ Ξ}. ⟨f,g⟩_w = ∫ f ḡ w. A weight w is
C-admissible if C^{−1}1_I ≤ w ≤ C1_{3I}; a C-good pair is (w, (u_j)) with w C-admissible, (u_j) an L²(w)-ONB of H, and
sup_I |u_j| ≤ C. For a matrix A, ‖A‖_{1→1} = max_k Σ_j |A_{jk}| (maximal column sum); it is submultiplicative.

---------------------------------------------------------------------------------------------------------------------------

## 1. Reformulations, invariances, closure under limits

**Lemma 1.1 (implications).** [proved] A(w_0) ⟹ A ⟹ B (with the same C) ⟹ Nikolskii ‖v‖_{L^∞(I)} ≤ C^{3/2}N^{1/2}‖v‖_{L²(3I)}.
*Proof.* A(w_0) ⟹ A: trivial. A ⟹ B: if w is C-admissible and (u_j) is an L²(w)-ONB, then for v = Σa_ju_j,
‖a‖² = ∫|v|²w ∈ [C^{−1}‖v‖²_{L²(I)}, C‖v‖²_{L²(3I)}]. B ⟹ Nikolskii: for x ∈ I, |v(x)| ≤ Σ|a_j||u_j(x)| ≤ C N^{1/2}‖a‖ ≤
C^{3/2}N^{1/2}‖v‖_{L²(3I)}. ∎

**Lemma 1.2 (rescaling of the weight).** [proved] Let m1_I ≤ w ≤ M1_{3I} (0 < m ≤ M) and let (u_j) be an L²(w)-ONB of H with
sup_I|u_j| ≤ B. Put λ = (mM)^{−1/2}. Then (λw, (λ^{−1/2}u_j)) is a C-good pair with C = max{(M/m)^{1/2}, B(mM)^{1/4}}.
*Proof.* ∫ λ^{−1/2}u_j · conj(λ^{−1/2}u_k) · λw = δ_{jk}. λw ≥ λm = (m/M)^{1/2} on I and λw ≤ λM = (M/m)^{1/2} on 3I, so λw
is (M/m)^{1/2}-admissible; sup_I λ^{−1/2}|u_j| ≤ B(mM)^{1/4}. ∎

**Lemma 1.3 (invariances).** [proved] (i) Ξ ↦ Ξ + c: multiply every function by the unimodular e^{icx}; good pairs are
preserved with the same w and C. (ii) Ξ ↦ −Ξ: f ↦ f(1 − ·) maps H(−Ξ) onto H(Ξ) and preserves I, 3I; (w, u) ↦
(w(1−·), u(1−·)). (iii) Scaling of I: x ↦ (x − a)/|I|, ξ ↦ ξ|I| turns the statement on a general I into the one on [0,1] with
bound C|I|^{−1/2}. ∎

For a multiset Ξ (points η_l with multiplicities m_l, Σm_l = N) put H(Ξ) = span{x^r e^{iη_lx} : 0 ≤ r < m_l} (the
"confluent" space; dimension N).

**Lemma 1.4 (closure under limits).** [proved] Let ξ^{(k)} = (ξ^{(k)}_1 ≤ … ≤ ξ^{(k)}_N) → ξ = (ξ_1 ≤ … ≤ ξ_N) in ℝ^N
(multisets). If every H(ξ^{(k)}) has a C-good pair, then so does H(ξ).
*Proof.* Newton basis: b^{(k)}_r(x) = [ξ^{(k)}_1, …, ξ^{(k)}_r]_η e^{iηx} (divided difference in η), r = 1..N. By the
Hermite–Genocchi formula b^{(k)}_r(x) = ∫_{Δ_{r−1}} (ix)^{r−1} exp(i x Σ_{s≤r} t_sξ^{(k)}_s) dt (Δ_{r−1} the standard simplex),
which is jointly continuous in (ξ_1, …, ξ_r, x); hence b^{(k)}_r → b_r := [ξ_1..ξ_r]e_·(x) uniformly on [−1,2]. Each b_r lies in
H(ξ) (a divided difference at a multiset is a combination of ∂_η^s e^{iηx} = (ix)^s e^{iηx}, s < multiplicity), and the b_r are
linearly independent: expanding e^{iηx} = Σ_m (ix)^m η^m/m! gives b_r(x) = Σ_{m ≥ r−1} (ix)^m h_{m−r+1}(ξ_1..ξ_r)/m! with h_0 = 1,
so b_r vanishes at x = 0 to order exactly r − 1. The same holds for b^{(k)}_r, so {b^{(k)}_r} is a basis of H(ξ^{(k)}).
Let (w_k, (u^{(k)}_j)) be C-good, u^{(k)}_j = Σ_r c^{(k)}_{rj} b^{(k)}_r, and Γ^{(k)} the Gram matrix of (b^{(k)}_r) in L²(w_k). Since
w_k ≥ C^{−1}1_I, Γ^{(k)} ≥ C^{−1}Γ^{(k)}_I (Gram matrix in L²(I)), and Γ^{(k)}_I → Γ_I, which is positive definite (the b_r are
analytic and independent, hence independent on I). So λ_min(Γ^{(k)}) ≥ c > 0 for large k, and c^{(k)*}Γ^{(k)}c^{(k)} = Id gives
‖c^{(k)}‖ ≤ c^{−1/2}. Pass to a subsequence with c^{(k)} → c and (Banach–Alaoglu, L¹(−1,2) separable) w_k → w weak-* in
L^∞(−1,2). The constraints ∫wφ ≥ C^{−1}∫_Iφ and ∫wφ ≤ C∫_{3I}φ (φ ≥ 0 in L¹) pass to the limit, so w is C-admissible. With
u_j = Σ_r c_{rj}b_r we have u^{(k)}_j → u_j uniformly on [−1,2], and
⟨u^{(k)}_j,u^{(k)}_l⟩_{w_k} − ⟨u_j,u_l⟩_w = ∫(u^{(k)}_jū^{(k)}_l − u_jū_l)w_k + ∫u_jū_l(w_k − w) → 0
(first term: uniform convergence and ∫w_k ≤ 3C; second: weak-*). Hence (u_j) is an L²(w)-ONB of H(ξ), and |u_j(x)| =
lim|u^{(k)}_j(x)| ≤ C on I. ∎

**Corollary 1.5 (reduction to lattice subsets).** [proved] Problem A holds with constant C iff for every δ > 0 and every finite
K ⊂ ℤ the set Ξ = δK has a C-good pair; then it also holds for all confluent multisets. By Proposition 3.1 only δ < 2π/3
matters. In the variable z = −e^{iδ(x−1/2)}, H(δK) = span{z^k : k ∈ K}, and x ∈ [−1,2] (resp. I) corresponds to the arc
{e^{iθ} : |θ − π| ≤ 3δ/2} (resp. its middle third). So Problem A is equivalent to: *lacunary polynomials span{z^k : k ∈ K}
on circular arcs of every length < 2π have, for a weight comparable (up to C) to normalised arc length and supported on the
arc, an orthonormal basis bounded by C on the middle third, uniformly in the arc and in K.*
*Proof.* Every Ξ is the limit of Ξ^{(q)} = {⌊qξ_j⌋/q} ⊂ q^{−1}ℤ (distinct for large q); apply Lemma 1.4. Confluent
multisets are limits of distinct configurations. The z-description: e^{iδkx} = (−1)^k e^{iδk/2} z^k. ∎

**Remark 1.6 (the room 3I∖I is necessary; boundedness on all of supp w is impossible).** [proved] Let Ξ be the confluent
point of multiplicity N (H = P_{N−1}, polynomials of degree < N) and w C-admissible. Since ∫|p|²w ≤ C∫_{−1}^{2}|p|², the
Christoffel function satisfies K_w(x,x) := sup_p |p(x)|²/∫|p|²w ≥ C^{−1}K_{[−1,2]}(x,x); at x = 2, with the Legendre ONB of
§2, K_{[−1,2]}(2,2) = Σ_{n<N}(2n+1)/3 = N²/3. For any L²(w)-ONB, Σ_j|u_j(2)|² = K_w(2,2) ≥ N²/(3C), so
max_j|u_j(2)| ≥ (N/(3C))^{1/2}. Likewise, if w ≤ C1_I (no room outside I) then max_j|u_j(1)| ≥ (N/C)^{1/2} (Legendre on
[0,1]: K(1,1) = N²). By Lemma 1.4's continuity argument (Christoffel functions at a point are continuous along converging
bases), the same lower bounds hold up to a factor 1 − o(1) for Ξ = εΞ_1, ε → 0. ∎

---------------------------------------------------------------------------------------------------------------------------

## 2. Confluent limit (polynomials): C = 1

**Proposition 2.1.** [proved] For H = e^{iηx}P_{N−1}, w = 1_{3I} and u_n(x) = e^{iηx}((2n+1)/3)^{1/2}P_n((2x−1)/3)
(P_n Legendre), n = 0..N−1, (w,(u_n)) is a 1-good pair; in fact sup_I|u_n| ≤ (2/π)^{1/2}(9/8)^{1/4} < 0.822.
*Proof.* With t = (2x−1)/3 ∈ [−1,1] for x ∈ [−1,2], dx = (3/2)dt and ∫_{−1}^1 P_nP_m = 2δ_{nm}/(2n+1), so the u_n are
orthonormal in L²(−1,2); they span e^{iηx}P_{N−1}. Admissibility: 1_I ≤ 1_{3I} ≤ 1_{3I}. For x ∈ I, |t| ≤ 1/3, and by the
Bernstein–Szegő bound (sin θ)^{1/2}|P_n(cos θ)| < (2/(πn))^{1/2} (0 < θ < π, n ≥ 1; Szegő, *Orthogonal Polynomials*,
Thm 7.3.3): |u_n(x)| < ((2n+1)/3)^{1/2}(2/(πn))^{1/2}(1 − t²)^{−1/4} ≤ (2/π)^{1/2}(9/8)^{1/4} ≈ 0.8217 (using (2n+1)/n ≤ 3).
For n = 0, |u_0| = 3^{−1/2}. ∎

---------------------------------------------------------------------------------------------------------------------------

## 3. Subsets of a coarse lattice: C = 1

**Proposition 3.1.** [proved] Let δ ≥ 2π/3, ξ_0 ∈ ℝ and Ξ ⊂ ξ_0 + δℤ finite (arbitrary gaps). Then there is an interval J with
I ⊂ J ⊂ 3I such that (1_J, (|J|^{−1/2}e_ξ)_{ξ∈Ξ}) is a 1-good pair.
*Proof.* The multiples of 2π/δ ≤ 3 meet [1,3]: if 2π/δ ∈ (2,3] take m = 1; if 2π/δ ≤ 2 consecutive multiples are ≤ 2 apart.
Let L = 2πm/δ ∈ [1,3] and J = [1/2 − L/2, 1/2 + L/2], so I ⊂ J ⊂ 3I. For ξ ≠ ξ' in Ξ, (ξ − ξ')L ∈ 2πℤ∖{0}, hence
∫_J e_ξ ē_{ξ'} = 0, while ∫_J|e_ξ|² = L. So (L^{−1/2}e_ξ) is an L²(1_J)-ONB of H(Ξ), bounded by L^{−1/2} ≤ 1, and
1_I ≤ 1_J ≤ 1_{3I}. ∎

---------------------------------------------------------------------------------------------------------------------------

## 4. Separated frequencies: C = (3/2)^{1/2}

**Lemma 4.1 (Neumann series in the column-sum algebra).** [proved] Let G = Id + E be an N×N Hermitian matrix with
‖E‖_{1→1} ≤ η < 1. Then G is positive definite and A := G^{−1/2} satisfies ‖A‖_{1→1} ≤ (1 − η)^{−1/2}.
*Proof.* E is Hermitian, so its maximal row sum equals its maximal column sum ≤ η, and the Schur test gives ‖E‖_{2→2} ≤ η;
thus spec(G) ⊂ [1−η, 1+η]. Let c_n = binom(−1/2, n); (−1)^nc_n = binom(2n,n)4^{−n} ≥ 0 and Σ|c_n|η^n = (1 − η)^{−1/2}. The
series Σc_nE^n converges in operator norm and equals G^{−1/2} (spectral theorem: Σc_nλ^n = (1+λ)^{−1/2} for |λ| ≤ η).
Submultiplicativity of ‖·‖_{1→1} gives ‖A‖_{1→1} ≤ Σ|c_n|η^n = (1 − η)^{−1/2}. ∎

**Corollary 4.2 (Löwdin orthonormalisation).** [proved] If (f_j) is a basis of H, G_{jk} = ⟨f_k, f_j⟩_w satisfies the hypothesis
of Lemma 4.1, and sup_I|f_j| ≤ B, then u_k = Σ_j (G^{−1/2})_{jk}f_j is an L²(w)-ONB with sup_I|u_k| ≤ B(1 − η)^{−1/2}.
*Proof.* ⟨u_k,u_l⟩ = (A^*GA)_{lk} with A = G^{−1/2} Hermitian, = δ_{kl}; |u_k(x)| ≤ Σ_j|A_{jk}||f_j(x)|. ∎

**Theorem 4.3.** [proved] If ξ_{j+1} − ξ_j ≥ γ for all j, with γ ≥ γ_0 := π(32/27)^{1/2} ≈ 3.4200, then Ξ has a C-good pair
with C = (3/2)^{1/2} ≈ 1.2247. (In the 2π-normalisation e^{2πiηx}: η-separation ≥ (8/27)^{1/2} ≈ 0.544, which contains the
source's separated case "> 1/|I|" read in that normalisation.)
*Proof.* Let w_T(x) = (2/3)(1 − (2/3)|x − 1/2|)_+, the density of 1/2 + U_1 + U_2 with U_i independent uniform on
[−3/4, 3/4]. So supp w_T = [−1,2], max w_T = 2/3, and w_T ≥ (2/3)(1 − 1/3) = 4/9 on I; ∫w_T e^{itx}dx =
e^{it/2}(sin(3t/4)/(3t/4))². Gram matrix of (e_{ξ_j}): G_{jk} = ⟨e_{ξ_k}, e_{ξ_j}⟩ = e^{i(ξ_k−ξ_j)/2}sinc²(3(ξ_k−ξ_j)/4), so
G_{jj} = 1 and |G_{jk}| ≤ (4/(3|ξ_k − ξ_j|))² ≤ 16/(9γ²|j−k|²). Hence ‖G − Id‖_{1→1} ≤ 2Σ_{m≥1}16/(9γ²m²) = 16π²/(27γ²) =: η
≤ 1/2. Corollary 4.2 with B = 1 gives an L²(w_T)-ONB bounded by 2^{1/2} on all of ℝ. Lemma 1.2 with m = 4/9, M = 2/3,
B = 2^{1/2}: C = max{(3/2)^{1/2}, 2^{1/2}(8/27)^{1/4}} = max{1.2247, 1.0434} = (3/2)^{1/2}. ∎

Remark 4.4. The ONB of Theorem 4.3 is bounded on all of ℝ, not only on I. Under the literal e^{iξx} reading of the source's
separated case (separation > 1), Theorem 4.3 does not apply: separation 1 is below the Ingham threshold 2π/3 of 3I, and
(e_{ξ_j}) is then not a uniform Riesz sequence on 3I. Arithmetic progressions of step 1 are covered by §5; general
1-separated sets (e^{iξx}) are not covered by any result here.

---------------------------------------------------------------------------------------------------------------------------

## 5. Arithmetic progressions of arbitrary step (main result)

**Theorem 5.1.** [proved] For every N ≥ 1, ξ_0 ∈ ℝ and δ > 0, the arithmetic progression Ξ = {ξ_0 + jδ : 0 ≤ j < N} has a
C-good pair with C = (π/√3)^{1/2} ≈ 1.3468 (C = 1 if δ ≥ 2π/3). The weight is independent of N and explicit; the ONB is the
sequence of orthonormal polynomials (on the unit circle) of a Geronimus measure, transplanted to 3I.

For δ ≥ 2π/3 this is Proposition 3.1. From now on 0 < δ < 2π/3, and by Lemma 1.3(i) ξ_0 = 0. Put
β = 3δ/2 ∈ (0, π), a = cos(β/2) ∈ (0,1), ρ = (1 − a²)^{1/2} = sin(β/2), and the closed arc Γ = {e^{iθ} : |θ − π| ≤ β}.

### 5.1 The Geronimus measure (constant Verblunsky coefficients −a)

Standard facts used (Simon, *Orthogonal Polynomials on the Unit Circle, Part 1*, AMS Colloq. Publ. 54.1, 2005):
(F1) Herglotz: every analytic F on 𝔻 with Re F > 0 and F(0) = 1 is F(z) = ∫(e^{iθ}+z)/(e^{iθ}−z)dμ(θ) for a unique probability
measure μ on ∂𝔻 (its Carathéodory function); Re F(re^{iθ}) is the Poisson integral of μ, so if F extends continuously to 𝔻̄
then dμ = Re F(e^{iθ})dθ/2π. (F2) Geronimus' theorem (Thm 3.1.4): if μ is nontrivial and f is defined by
F = (1 + zf)/(1 − zf) (the Schur function of μ), then the Schur parameters γ_n of f (Schur algorithm f_0 = f, γ_n = f_n(0),
f_{n+1} = (f_n − γ_n)/(z(1 − γ̄_nf_n))) are the Verblunsky coefficients α_n of μ. (F3) Szegő recursion (Thm 1.5.2) for the
orthonormal polynomials φ_n of μ: φ_{n+1} = ρ_n^{−1}(zφ_n − ᾱ_nφ_n^*), φ^*_{n+1} = ρ_n^{−1}(φ^*_n − α_nzφ_n), φ_0 = φ^*_0 = 1,
ρ_n = (1 − |α_n|²)^{1/2}, φ_n^*(z) = z^n conj(φ_n(1/z̄)); φ_n has degree exactly n with positive leading coefficient.

**Lemma 5.2.** [proved] Let q(z) = (1 − z)² + 4a²z, R the branch of q^{1/2} on 𝔻 with R(0) = 1, and
f(z) = ((1 − z) − R(z))/(2az). Then f is a Schur function with Schur parameters γ_n = −a for all n, F = (1 + zf)/(1 − zf)
extends continuously to 𝔻̄, and the probability measure μ of F is
  dμ = w_a(θ) dθ/2π,   w_a(θ) = (sin²(θ/2) − a²)^{1/2} / ((1 − a) sin(θ/2)) on |θ − π| < β,  w_a = 0 otherwise.
In particular μ has Verblunsky coefficients α_n ≡ −a and no singular part.
*Proof.* (a) q has the roots e^{±iθ_a}, cos θ_a = 1 − 2a² (product 1, sum 2cos θ_a ∈ (−2,2)), both on ∂𝔻; so R exists on 𝔻 and
extends continuously to 𝔻̄. The numerator of f vanishes at 0: R'(0) = q'(0)/2 = 2a² − 1, so (1 − z) − R = −2a²z + O(z²) and
f(0) = −a. f and f̃ = ((1−z) + R)/(2az) are the two roots of azX² − (1 − z)X − a = 0 (f + f̃ = (1−z)/(az), ff̃ = −1/z). f never
vanishes (X = 0 is not a root).
(b) Boundary values. For z = e^{iθ}, put s = sin(θ/2) ≥ 0 (θ ∈ [0,2π)); then 1 − z = −2is e^{iθ/2} and q = 4e^{iθ}(a² − s²).
On the open arc (s > a, i.e. |θ − π| < β) the two values of zX are −(ie^{iθ/2}/a)(s ∓ q_1) with q_1 = (s² − a²)^{1/2}, of moduli
(s ∓ q_1)/a; since (s − q_1)(s + q_1) = a², one is < 1 and the other > 1. Off the arc (s < a) both values have modulus
(s² + a² − s²)^{1/2}/a = 1. (c) |f| < 1 on 𝔻: by continuity, on the connected open arc f coincides with one of the two root
branches. If it were the large one, then |f| ≥ 1 on ∂𝔻, and 1/f (analytic, f has no zeros) would satisfy |1/f| ≤ 1 on 𝔻,
contradicting |f(0)| = a < 1. So |f| ≤ 1 on ∂𝔻, hence on 𝔻, and f is not constant (f ≡ −a does not solve the equation), so
|f| < 1 on 𝔻. (d) Fixed point: the equation gives zf(1 + af) = f + a, i.e. f = (f − γ_0)/(z(1 − γ̄_0f)) with γ_0 = −a; so the
Schur algorithm returns f_1 = f and all γ_n = −a. Since |γ_n| < 1 for all n, f is not a finite Blaschke product and μ is
nontrivial; by (F2), α_n ≡ −a. (e) Continuity of F on 𝔻̄: F has a pole only where zf = 1; with g = zf the equation reads
ag² − (1 − z)g − az = 0, and g = 1 forces (1 − a)(z − 1) = 0, i.e. z = 1. On [0,1], q > 0 and R > 0 (R(0) = 1, no zeros), so
R(1) = 2a, g(1) = −1, F(1) = 0. So F is continuous on 𝔻̄ and dμ = Re F(e^{iθ})dθ/2π by (F1). (f) Density. Off the arc
|zf| = 1, so Re F = (1 − |zf|²)/|1 − zf|² = 0. On the open arc zf = −ie^{iθ/2}τ/a with τ = s − q_1 ∈ (0, a), and
Re F = (a² − τ²)/|a + ie^{iθ/2}τ|². Using ie^{iθ/2} = −s + i cos(θ/2): |a + ie^{iθ/2}τ|² = a² − 2asτ + τ², and τ² = 2s² − a² − 2sq_1,
so the denominator is 2sτ(1 − a) and the numerator a² − τ² = 2q_1τ. Hence Re F = q_1/((1 − a)s) = w_a(θ). ∎
(Numerical confirmation: `code_A/geronimus_check.py`: total mass 1 to 1e−10 and Gram matrix of the recursion polynomials equal
to Id to ≤ 3e−9, n < 40, δ ∈ {10^{−3}, …, 2.09}.)

### 5.2 Explicit formula and bound for φ_n on the middle third

**Lemma 5.3.** [proved] For e^{iθ} on the open arc define κ ∈ (0,π) by cos κ = cos(θ/2)/ρ. Then for all n ≥ 0
  e^{−inθ/2}φ_n(e^{iθ}) = cos nκ + a cot κ · sin nκ + i (1 − a) sin(θ/2)/(ρ sin κ) · sin nκ.
*Proof.* With α_n ≡ −a, (F3) reads (φ_{n+1}, φ^*_{n+1})^T = T(z)(φ_n, φ^*_n)^T, T(z) = ρ^{−1}[[z, a],[az, 1]]. Let ζ = e^{iθ/2},
z = ζ². Then T = ζS with S = ρ^{−1}[[ζ, aζ^{−1}],[aζ, ζ^{−1}]], det S = 1, tr S = ρ^{−1}(ζ + ζ^{−1}) = 2cos(θ/2)/ρ = 2cos κ
(on the open arc |cos(θ/2)| < ρ because sin²(θ/2) > a²). By Cayley–Hamilton S² = 2cos κ·S − Id, and induction gives
S^n = U_{n−1}S − U_{n−2}Id (n ≥ 1), U_m = sin((m+1)κ)/sin κ, U_{−1} = 0. So φ_n = ζ^n(U_{n−1}(S𝟙)_1 − U_{n−2}) with
(S𝟙)_1 = ρ^{−1}(ζ + aζ^{−1}) = ρ^{−1}((1+a)cos(θ/2) + i(1−a)sin(θ/2)) = (1+a)cos κ + i(1−a)sin(θ/2)/ρ. Finally
cos κ·U_{n−1} − U_{n−2} = cos nκ (since cos κ sin nκ − sin(n−1)κ = cos nκ sin κ), which gives the formula for n ≥ 1; n = 0 is
trivial. ∎

**Lemma 5.4.** [proved] If |θ − π| ≤ δ/2 (the middle third of Γ), then |φ_n(e^{iθ})| ≤ (7/3)^{1/2} < 1.528 for all n ≥ 0.
*Proof.* Write the formula as cos nκ + P sin nκ + iQ sin nκ; by Cauchy–Schwarz |φ_n|² ≤ (1 + P²) + Q². Let ψ = θ − π,
|ψ| ≤ δ/2. Then |cos κ| = sin(|ψ|/2)/sin(3δ/4) ≤ sin(δ/4)/sin(3δ/4) = 1/(3 − 4sin²(δ/4)) ≤ 1/2 (δ/4 < π/6), so sin κ ≥ √3/2
and P² = a²cot²κ ≤ a²/3. Also Q ≤ (1 − a)/(ρ·√3/2) and (1 − a)/ρ = tan(β/4), tan²(β/4) = (1 − a)/(1 + a); so
Q² ≤ (4/3)(1 − a)/(1 + a). Thus |φ_n|² ≤ h(a) := 1 + a²/3 + (4/3)(1−a)/(1+a). h'(a) = 2a/3 − (8/3)(1+a)^{−2} ≤ 0 on [0,1], so
h ≤ h(0) = 7/3. ∎ (Numerically the maximum over n < 400 is ≈ 1.06.)

### 5.3 Transplanting to 3I

Let θ(x) = π + δ(x − 1/2), which maps [−1,2] onto [π − β, π + β] and I onto [π − δ/2, π + δ/2]; z(x) = e^{iθ(x)} =
−e^{iδ(x−1/2)}. Define W(x) = (δ/2π) w_a(θ(x)) for x ∈ (−1,2), W = 0 elsewhere, and u_n(x) = φ_n(z(x)), 0 ≤ n < N.

**Lemma 5.5.** [proved] (i) (u_n)_{n<N} is an L²(W)-ONB of H({jδ : 0 ≤ j < N}). (ii) W ≤ 4/(3π) < 0.4245 everywhere.
(iii) W ≥ 4√3/(3π²) > 0.2339 on I. (iv) sup_I|u_n| ≤ (7/3)^{1/2}.
*Proof.* (i) The substitution θ = θ(x) (dθ = δdx, bijective onto the support arc of μ because 2β < 2π) gives
∫u_nū_mW dx = ∫φ_nφ̄_m dμ = δ_{nm}. φ_n has degree n, so span{u_n} = span{z(x)^k : k < N} = span{e^{iδkx} : k < N}.
(ii) With ψ = δ(x − 1/2), sin(θ/2) = cos(ψ/2) ≥ cos(β/2) = a and w_a = (1 − a²/cos²(ψ/2))^{1/2}/(1 − a) ≤ ρ/(1 − a) = cot(β/4).
So W ≤ (δ/2π)cot(3δ/8) ≤ (δ/2π)(8/(3δ)) = 4/(3π) (cot u ≤ 1/u on (0, π/2)).
(iii) On I, |ψ| ≤ δ/2, cos(ψ/2) ≥ cos(δ/4), so w_a ≥ (1 − cos²(3δ/4)/cos²(δ/4))^{1/2}/(1 − a) =
(sin δ · sin(δ/2))^{1/2}/(cos(δ/4)·2sin²(3δ/8)) (cos²u − cos²v = sin(v+u)sin(v−u); 1 − cos(3δ/4) = 2sin²(3δ/8)). Using
cos(δ/4) ≤ 1, sin(3δ/8) ≤ 3δ/8, and concavity of sin on [0,π] (sin δ ≥ δ·sin(2π/3)/(2π/3), sin(δ/2) ≥ (δ/2)sin(π/3)/(π/3),
both = (3√3/(4π))δ for δ ≤ 2π/3): W ≥ (δ/2π)·(3√3/(4π))δ/(2·9δ²/64) = 4√3/(3π²) ≈ 0.233995.
(iv) Lemma 5.4. ∎ (Numerically W ∈ [0.3337, 0.4244] on I and max W = 0.4244 on 3I.)

*Proof of Theorem 5.1.* Lemma 5.5 and Lemma 1.2 with m = 4√3/(3π²), M = 4/(3π), B = (7/3)^{1/2}:
M/m = π/√3, so C = max{(π/√3)^{1/2}, (7/3)^{1/2}(mM)^{1/4}} = max{1.3468, 0.8575} = (π/√3)^{1/2}. ∎

Remarks 5.6. (a) As δ → 0, W tends to the semicircle weight (8/(9π))(9/4 − (x − 1/2)²)^{1/2} on 3I and u_n tends to the
Chebyshev polynomials U_n of the second kind on 3I (the confluent limit); as δ → 2π/3, a → 0, W → (1/3)1_{3I} and u_n →
unimodular exponentials. So T5 interpolates between the polynomial and the trigonometric regimes with a single formula.
(b) The weight depends on δ (not on N). This matters for gluing (§6).
(c) Exactness: since T5 uses orthonormal polynomials, the ONB is the frequency-ordered Gram–Schmidt basis of
e^{iξ_0x}, …, e^{iξ_{N−1}x} in L²(W).

---------------------------------------------------------------------------------------------------------------------------

## 6. Mixtures: gluing, confluent clusters, and the missing lemma

### 6.1 Gluing principle

**Proposition 6.1.** [proved] Let Ξ = Ξ_1 ⊔ … ⊔ Ξ_r, let w satisfy m1_I ≤ w ≤ M1_{3I}, and for each i let (u^{(i)}_k)_k be an
L²(w)-ONB of H(Ξ_i) with sup_I|u^{(i)}_k| ≤ B. Let X be the Hermitian matrix indexed by pairs (i,k), with
X_{(i,k),(i',l)} = ⟨u^{(i')}_l, u^{(i)}_k⟩_w for i ≠ i' and 0 for i = i'. If η := ‖X‖_{1→1} < 1, then H(Ξ) has an L²(w)-ONB
bounded by B(1 − η)^{−1/2} on I, hence a C-good pair with C = max{(M/m)^{1/2}, B(1 − η)^{−1/2}(mM)^{1/4}}.
*Proof.* The Gram matrix of the union of the block ONBs is G = Id + X. By Lemma 4.1 it is positive definite, so the union
(N functions) is a basis of H(Ξ); apply Corollary 4.2 and Lemma 1.2. ∎

Theorem 4.3 is the case of singleton blocks. The point of Prop. 6.1 is that the blocks must share one weight; T5's weight
depends on the step, so blocks that are APs with different steps cannot be glued this way without new ONBs.

### 6.2 Confluent clusters with large gaps

Let η_1 < … < η_r be real, n_1, …, n_r ≥ 1, n_* = max n_i, N = Σn_i, and H = ⊕_i e^{iη_ix}P_{n_i−1} (the confluent multiset
{η_i with multiplicity n_i}; it is the limit of clusters of distinct frequencies, Lemma 1.4). Semicircle weight on 3I:
W_0(x) = (4/(3π))(1 − t²)^{1/2}, t = t(x) = (2x − 1)/3, so that W_0dx = (2/π)(1 − t²)^{1/2}dt.

Cited fact (Landau, *Bessel functions: monotonicity and bounds*, J. London Math. Soc. (2) 61 (2000) 197–215): for all
ν > 0 and x > 0, |J_ν(x)| ≤ c_L x^{−1/3} with c_L = 0.7857468… (checked numerically for integer ν ≤ 200, x ≤ 400:
`code_A/bessel_check.py`, maximum 0.78574682).

**Lemma 6.2.** [proved] For k, l ≥ 0 and D ≠ 0, with λ = 3D/2,
  ∫ e^{iDx}U_k(t(x))U_l(t(x))W_0(x)dx = e^{iD/2}(2/λ) Σ_{j=0}^{min(k,l)} i^{m_j}(m_j + 1)J_{m_j+1}(λ),  m_j = |k − l| + 2j,
and its modulus is ≤ 2c_L(k + 1)(l + 1)|λ|^{−4/3}.
*Proof.* e^{iDx} = e^{iD/2}e^{iλt}. Linearisation U_kU_l = Σ_{j=0}^{min(k,l)}U_{|k−l|+2j} (from
2 sin((k+1)θ) sin((l+1)θ) = cos((k−l)θ) − cos((k+l+2)θ) and telescoping). With t = cos θ, U_m(t)(1 − t²)^{1/2} = sin((m+1)θ),
so ∫_{−1}^1 e^{iλt}U_m(t)(1−t²)^{1/2}dt = ∫_0^π e^{iλcos θ}sin((m+1)θ)sin θ dθ = (1/2)∫_0^π e^{iλcos θ}(cos mθ − cos(m+2)θ)dθ
= (π/2)i^m(J_m(λ) + J_{m+2}(λ)) = π i^m(m + 1)J_{m+1}(λ)/λ (∫_0^π e^{iλcos θ}cos(mθ)dθ = πi^mJ_m(λ); J_{ν−1} + J_{ν+1} =
(2ν/λ)J_ν). Multiply by 2/π. For the bound use |J_ν(−λ)| = |J_ν(λ)|, Landau, and
Σ_{j=0}^{min(k,l)}(|k − l| + 2j + 1) = (min(k,l) + 1)(max(k,l) + 1). ∎ (Formula checked against quadrature to 3e−13.)

**Theorem 6.3.** [proved, given Landau's bound] If η_{i+1} − η_i ≥ g for all i with g ≥ 7n_*^{9/4}, then H has an
L²(W_0)-ONB bounded by 1.5 on I, and a C-good pair with C = 1.03.
*Proof.* Blocks: u^{(i)}_k = e^{iη_ix}U_k(t(x)), k < n_i, an L²(W_0)-ONB of e^{iη_ix}P_{n_i−1}; on I, |t| ≤ 1/3 and
|U_k(cos θ)| = |sin((k+1)θ)/sin θ| ≤ (1 − t²)^{−1/2} ≤ (9/8)^{1/2} < 1.0607 =: B. By Lemma 6.2 with λ_{ii'} = (3/2)(η_{i'} − η_i),
|λ_{ii'}| ≥ (3g/2)|i − i'|, a column (i', l) of X has sum
  ≤ Σ_{i≠i'} 2c_L(l + 1)(n_i(n_i + 1)/2)|λ_{ii'}|^{−4/3} ≤ c_L n_*²(n_* + 1)·2ζ(4/3)(3g/2)^{−4/3} ≤ 6.60 n_*³ g^{−4/3}
(ζ(4/3) < 3.601, (2/3)^{4/3} < 0.5824, n_* + 1 ≤ 2n_*). For g ≥ 7n_*^{9/4} this is ≤ 6.60·7^{−4/3} < 0.50. Prop. 6.1 with
η < 1/2 gives the ONB bounded by 2^{1/2}B ≤ 2^{1/2}(9/8)^{1/2} = 1.5. Weight: on I, W_0 ≥ (4/(3π))(8/9)^{1/2} = 8√2/(9π) =: m > 0.4001, and
W_0 ≤ 4/(3π) =: M < 0.4245 on 3I. Lemma 1.2: C = max{(M/m)^{1/2}, 1.5(mM)^{1/4}} = max{(9/8)^{1/4}, 1.5·0.642} ≤ 1.03. ∎

**Lemma 6.4 (openness, fixed N).** [proved] If a multiset Ξ_0 (N points with multiplicity) has a C-good pair (w,(u^0_j)),
then for every ε > 0 there is a neighbourhood U of Ξ_0 in ℝ^N such that every Ξ ∈ U (in particular every configuration of N
distinct frequencies in U) has a (C + ε)-good pair with the same weight w.
*Proof.* Write u^0_j = Σ_r c_{rj}b_r^{Ξ_0} in the Newton basis of Lemma 1.4 and put v_j = Σ_r c_{rj}b_r^{Ξ}. By
Hermite–Genocchi, v_j → u^0_j uniformly on [−1,2] as Ξ → Ξ_0, so the Gram matrix G(Ξ) of (v_j) in L²(w) tends to Id and
G^{−1/2} → Id; u_j := Σ_k (G^{−1/2})_{kj}v_k is an L²(w)-ONB of H(Ξ) with u_j → u^0_j uniformly on [−1,2]. Admissibility of w
is unchanged. ∎

Corollary 6.5 (T7'). [proved] Every confluent configuration satisfying Theorem 6.3 has a neighbourhood (depending on the
configuration, not explicit) of distinct-frequency configurations, i.e. clusters of small width around the η_i with n_i points
each, all of which have 1.04-good pairs.

**Theorem 6.3'.** [conditional on (W)] (W): (x² − ν²)^{1/2}(J_ν(x)² + Y_ν(x)²) ≤ 2/π for x > ν ≥ 1 (classical
monotonicity of the Bessel modulus via Nicholson's formula, recalled from Watson, *Treatise on the Theory of Bessel
Functions*, 2nd ed., §13.74 — not re-checked in the source; numerically max (π/2)(x² − ν²)^{1/2}(J_ν² + Y_ν²) = 1 − 1.2e−9
over ν ∈ {0.6, 0.75, 1, …, 200}, x ∈ (ν, 51ν + 50], `code_A/bessel_modulus_check.py`). Under (W), the conclusion of
Theorem 6.3 (ONB bounded by 1.5 on I, C = 1.03) holds for gaps g ≥ 4.6n_*².
*Proof.* In Lemma 6.2, ν = m_j + 1 ∈ [1, 2n_* − 1]. Since |λ_{ii'}| ≥ 3g/2 ≥ 6.9n_*² ≥ 4n_*, ν < |λ|/2, so |λ|² − ν² ≥ (3/4)λ²
and (W) gives |J_ν(|λ|)| ≤ (2/π)^{1/2}(4/3)^{1/4}|λ|^{−1/2} < 0.85739|λ|^{−1/2}; hence |X_{(i,k),(i',l)}| ≤
1.71477(k + 1)(l + 1)|λ_{ii'}|^{−3/2}. Column sums, as in Theorem 6.3: ≤ 0.85739·n_*²(n_* + 1)·2ζ(3/2)(3g/2)^{−3/2}
≤ 4.878n_*³g^{−3/2} (ζ(3/2) < 2.6124, (2/3)^{3/2} < 0.5444), which is < 1/2 for g ≥ 4.6n_*² (threshold 9.756^{2/3} < 4.567).
The rest is the proof of Theorem 6.3. ∎

Remarks. (a) The exponent 9/4 comes from Landau's x^{−1/3}; Theorem 6.3' shows that the λ^{−1/2} bound gives gap ≍ n_*²,
which is what the numerics show for the analogous Geronimus blocks (§7.3: D* ≈ 0.4–0.7n²), so Schur-norm gluing with
these weights is exhausted at the scale n_*². Heuristic
(not proved): the cross terms decay like D^{−3/2}·(k+1)(l+1) because of the square-root edges of W_0 (endpoint
singularities of U_kU_lW_0), so the Schur sums need D ≳ n_*²; a weight vanishing to high order at ∂(3I) should bring the
threshold down towards the effective-bandwidth scale n_*, but then explicit bounded ONBs (Chebyshev/Geronimus) are lost.
(b) T7 is not uniform in the configuration once clusters have positive width (Cor. 6.5 is non-explicit); explicit-width
versions need quantitative control of the Newton coefficients (heuristically of size e^{cn_*}, not checked).

### 6.3 The smallest missing lemma

The general problem needs (i) decoupling of blocks at the effective-bandwidth scale (gap ≳ K·(block size)), and (ii) a
construction for blocks at distance ≲ K·(block size), where neither block structure dominates. The minimal instance is:

**Two-cluster lemma (TC).** [open] There is an absolute C such that for all n ≥ 1 and D > 0 the confluent space
H_{n,D} = P_{n−1} ⊕ e^{iDx}P_{n−1} has a C-good pair.
Known: D ≥ 7n^{9/4} (Theorem 6.3); the limit D → 0 is P_{2n−1} (T2). Open: 0 < D < 7n^{9/4}, critical D ≍ n (heuristic
phase-space picture, not proved: on 3I the cluster P_{n−1} occupies local frequencies |τ| ≲ (2n/3)(1 − t²)^{−1/2}, so the two
"ellipses" overlap in the middle of 3I when D ≲ 4n/3 and only near ∂(3I) otherwise). Evidence: the frequency-ordered Gram–Schmidt basis for weight 1_{3I} has sup on I
0.98, 1.16, 1.17, 1.32 at D = n, n = 16, 32, 48, 64 (maximum at the centre of I, on the first ≈ n/8 functions of the second
cluster), and ≈ 1.0–1.1 at D = 2n; for the semicircle weight 1.37 → 2.08. But this growth is an artefact of Gram–Schmidt:
optimising over all L²(1_{3I})-ONBs (§7.4) gives sup_I ≈ 0.494–0.500 at D = n (N = 16, 32, 64, 128), within 2% of the
unconditional lower bound of Remark 6.6 below. So TC very probably holds already with the fixed weight 1_{3I}, with
sup_I|u_j| ≈ 1/2 and hence C = 1 [numerical]; what is missing is a construction of the basis. A proof of TC with a mechanism that iterates (constant not
growing under merging) would be the core of a multi-scale proof of Problem A; a counterexample to TC would answer Problem A
negatively (by Lemma 1.4, clusters of small width converge to H_{n,D}).

**Remark 6.6 (Christoffel lower bound; Problem A(1_{3I}) as a flat-basis problem).** [proved] For any weight w and any
L²(w)-ONB (u_j) of an N-dimensional H, Σ_j|u_j(x)|² = K_w(x,x) := sup_{v∈H∖0}|v(x)|²/∫|v|²w, hence
max_j sup_I|u_j| ≥ λ_w := sup_{x∈I}(K_w(x,x)/N)^{1/2}. For w = 1_{3I}, the Borwein–Erdélyi inequality (NOTE §3) gives
K_w(x,x) ≤ N on I, so λ_w ≤ 1 for every Ξ. Consequently A(1_{3I}) (with constant max{1, C'}) follows from the
*flat-basis property* FB(C'): every H(Ξ) has an L²(3I)-ONB with max_j sup_I|u_j| ≤ C'λ_{1_{3I}}. BE supplies the size of
the barrier; what is missing is only flatness relative to it, a statement about the kernel curve x ↦ k_x (x ∈ I) in H.
A random unitary rotation of any ONB gives only O(λ_w(log N)^{1/2}) (union bound over a net of the curve; heuristic, not
needed). The numerics of §7.4 suggest that FB holds with C' ≈ 1.03 in all resolved test families (two and three clusters,
unequal clusters, APs, random sets; N ≤ 128).

---------------------------------------------------------------------------------------------------------------------------

## 7. Numerics (evidence only)

All code in `code_A/`; outputs in the `.txt` files there.
7.1 `geronimus_check.py`, `formula_check.py`: Lemma 5.2 (mass 1, Gram = Id to 3e−9) and Lemma 5.3 (formula vs recursion,
relative discrepancy ≤ 3e−7, near the arc ends); sup_I|φ_n| ≈ 1.06 (n < 2000), W ∈ [0.334, 0.4244] on I.
7.2 `gs_test.py` (mpmath, 120 digits; Gram condition numbers up to 1e100), `gs_growth.py` (300 digits),
`gs_two_clusters.py` (380 digits): sup over a grid of I of the frequency-ordered Gram–Schmidt (GS) and Löwdin bases.
- APs (step 0.05–3, N ≤ 30): GS ≈ 0.58–0.72 (weight 1_{3I}), ≈ 1.0–1.11 (semicircle). Löwdin grows slowly (0.83 → 1.09 for
  step 0.05, N = 10 → 30).
- Random (width 0.2N–5N), geometric 1.3^j, squares j²/10, Cantor-like (N ≤ 64): GS ≤ 1.14 (1_{3I}).
- Two clusters of n points (spacing 0.05), gap D: D = n/2: GS ≈ 0.70 (no growth to N = 64); D = n: 0.82, 0.98, 1.04, 1.16
  (N = 16..64), and 0.976, 1.160, 1.172, 1.317 (N = 32..128, finer run); D = 2n: 0.94, 1.01, 1.00, 1.12 (N ≤ 64) and
  1.01, 1.12, 1.02, 1.03 (N = 32..128).
What this shows: no configuration tested defeats boundedness by a large factor; the naive universal construction grows
slowly at the critical two-cluster scale. What it does not show: anything about optimal bases (see §7.4: they are flat)
or optimal weights, or the behaviour for N ≫ 128.
7.3 `cross_gram.py`: smallest gap D* with ‖X‖_{1→1} ≤ 1/2 for two Geronimus AP blocks of size n with common step δ:
δ = 0.05: D* ≈ 16, 54, 181, 724, 2896 for n = 4..64 (fitted exponent 1.92); δ = 0.5: 16, 45, 181, 724, 2896 (exponent 2.00);
δ = 1.5: 13, 38, 128, 431, 1722 (exponent 1.82). So D* ≈ 0.4–0.7 n²: Schur-norm gluing with these weights cannot reach D ≍ n.
7.4 `tc_optimize.py`, `tc_opt128.py` (outputs `tc_opt.txt`, `tc_opt128.txt`): fixed weight 1_{3I}; an L²(3I)-ONB V of H is
computed in 300–420 digits on a grid of I (161 or 241 points), then max_{grid, j}|(VU)| is minimised over unitary U
(Riemannian gradient descent with Cayley retraction on the L^p norm, p = 8 → 64), and the optimised U is re-checked on a
10× finer grid. λ = max_I (K(x,x)/N)^{1/2} is the lower bound of Remark 6.6.

| configuration (spacing 0.05 inside clusters) | N | GS | optimised (fine grid) | λ |
|---|---|---|---|---|
| two clusters, D = n | 16 / 32 / 64 / 128 | 0.824 / 0.976 / 1.160 / 1.318 | 0.4996 / 0.4971 / 0.4937 / 0.4939 | 0.4902 / 0.4895 / 0.4882 / 0.4876 |
| two clusters, D = n/2 | 16 / 32 / 64 | 0.682 / 0.694 / 0.703 | 0.4877 / 0.4889 / 0.4826 | 0.4818 / 0.4814 / 0.4777 |
| AP step 0.05 | 16 / 32 / 64 | 0.667 / 0.671 / 0.671 | 0.4863 / 0.4843 / 0.4856 | 0.4791 / 0.4783 / 0.4748 |

(The geometric family 2^{j/3} has frequencies up to 2·10^6; the grids do not resolve it, and the coarse-grid optimum did
not survive refinement (0.58 → 1.06 at N = 64); it is excluded.) Further families (`tc_more.py`, `tc_more.txt`; optimised / λ, fine grid): three clusters of 16 with gaps 16 (GS 0.976):
0.4977 / 0.4919; clusters of 32 and 8 at gap 8: 0.4851 / 0.4775; two clusters of 24 with internal spacing 0.3 and gap 12:
0.4918 / 0.4848; 48 random points in [0,24]: 0.4855 / 0.4791; 48 random points in [0,96] (GS 0.902): 0.5510 / 0.5440.
What this shows: for the resolved families the optimal ONB for the fixed weight 1_{3I} is within ≈ 1–3% of the
Christoffel barrier λ ≈ 0.48–0.55, uniformly in N ≤ 128, including the two-cluster family where GS grows (at N = 128: GS
1.318, optimum 0.494, ratio to λ 1.013). What it does not show: anything for N ≫ 128, for unresolved (very high
frequency) families, or a mechanism.
7.5 `tc_block.py` (`tc_block.txt`): explicit alternatives for two clusters (spacing 0.05), weight 1_{3I}. Block-Löwdin
(orthonormalise each cluster, then [V_1 V_2]G^{−1/2}) is numerically undefined or ≈ 0.92–1.06: the cosine of the smallest
principal angle between P_{n−1} and e^{iDx}P_{n−1} in L²(3I) is 1 − (< 10^{−6}) for D = n/2, n, and 0.99963 for D = 2n,
n = 16. GS in interleaved order: 0.86, 1.05, 1.01 (n = 16; D = n/2, n, 2n) and 1.05, 1.16, 1.12 (n = 32); reversed order
equals forward order (symmetry). So none of the simple explicit schemes is flat; only the optimised bases are. (The n = 64
line in `tc_block.txt` was computed with 300 digits, too few for N = 128; it is not used.)
Heuristic reading (not proved): near ∂(3I), P_{n−1} resolves local frequencies up to ≈ (2n/3)(1 − t²)^{−1/2}, which reaches
D in edge layers of width ≍ (n/D)²; the two cluster spaces share functions living in these layers, so they are nearly
parallel unless D ≳ n² (the Markov scale), which matches D* ≈ 0.4–0.7n² of §7.3. These edge functions are irrelevant on I
but destroy every gluing scheme that controls the full L²(3I) geometry.

---------------------------------------------------------------------------------------------------------------------------

## 8. Claims ledger (constructor A; nothing audited yet)

- C1 [proved §1] Lemma 1.1 (A(w_0) ⟹ A ⟹ B ⟹ Nikolskii), Lemma 1.2 (rescaling), Lemma 1.3 (invariances).
- C2 [proved §1] Lemma 1.4: good pairs pass to limits, including confluent limits.
- C3 [proved §1] Cor. 1.5: Problem A ⟺ uniform statement for lattice subsets δK, δ < 2π/3 (lacunary polynomials on arcs).
- C4 [proved §1] Remark 1.6: the room 3I∖I is necessary, and no ONB is bounded on all of 3I (confluent case).
- C5 [proved §2] Polynomials: Legendre on 3I, C = 1 (sup_I < 0.822).
- C6 [proved §3] Lattice subsets with δ ≥ 2π/3: C = 1.
- C7 [proved §4] Separation ≥ π(32/27)^{1/2} ≈ 3.42: C = (3/2)^{1/2}.
- C8 [proved §5] Arithmetic progressions, all steps, all N: C = (π/√3)^{1/2} ≈ 1.347 (Geronimus weight; uses Herglotz,
  Geronimus' theorem and Szegő recursion from Simon's OPUC Part 1, hypotheses checked in Lemma 5.2).
- C9 [proved §6.1] Gluing principle (common weight, ‖X‖_{1→1} = η < 1).
- C10 [proved §6.2, given Landau's bound] Confluent clusters with gaps ≥ 7n_*^{9/4}: C = 1.03; plus non-explicit perturbations
  (Cor. 6.5, C = 1.04).
- C10' [conditional on (W), §6.2 Thm 6.3'] Same with gaps ≥ 4.6n_*² ((W): (x² − ν²)^{1/2}(J_ν² + Y_ν²) ≤ 2/π, x > ν ≥ 1).
- C11 [open §6.3] Two-cluster lemma TC for 0 < D < 7n^{9/4} (0 < D < 4.6n² under (W)); this is the smallest missing piece.
- C12 [numerical §7.2] Frequency-ordered GS in L²(1_{3I}) grows slowly at D = n in the two-cluster family (≤ 1.32 at N = 128).
- C13 [numerical §7.3] Geronimus-block decoupling threshold D* ≈ 0.4–0.7n² (exponents 1.82–2.00).
- C14 [failed] Using the exponentials themselves (Löwdin of {e_ξ}) as a universal basis: the Löwdin basis grows with N already
  for APs of small step (§7.2), and the Riesz property fails below separation 2π/3 (NOTE §5).
- C15 [proved §6.3] Remark 6.6: Christoffel lower bound λ_w; with BE, λ_{1_{3I}} ≤ 1, so A(1_{3I}) is a flat-basis problem.
- C16 [numerical §7.4] For w = 1_{3I}, optimised ONBs reach ≈ 1.01–1.03·λ (λ ≈ 0.48–0.55) for two and three clusters,
  unequal clusters, APs and random sets, N ≤ 128: the GS growth of C12 is an artefact; TC very probably holds with the
  fixed weight 1_{3I}.
- C17 [numerical §7.5] Block-Löwdin, interleaved and reversed GS are not flat for two clusters; the two cluster subspaces
  are nearly parallel in L²(3I) for D ≲ 2n (edge layers of 3I; heuristic explanation of the n² gluing threshold).
