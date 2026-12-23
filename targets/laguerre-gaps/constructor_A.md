Curated by Paata Ivanisvili

# Constructor report A — N134: Laguerre polynomials with gaps on a half-line (Lemma P), and Conjecture X for one point mass (laguerre-gaps)

Tuesday 22 December 2026, Pacific time. Proof complete 12:56 PT, report finished 13:06 PT. Prior reports used: targets/semi-one-sided-5/constructor_A.md
(md5 66daa992f71c400f6029ebe323692742) and constructor_A2.md (md5 a0df0bdf77ca7076fa0b05fe0dec267e), only for Corollary 3.

**Status: PROVED (Lemma P in full, that is, item (L1) of Section 7 of constructor_A2.md); N134 itself stays OPEN.** Proved: Theorem 1 (Lemma P,
for every index set and every a ≥ 0), Theorem 2 (the index shift of the Laguerre polynomials, normalized at −a, is a contraction), and Corollary 3
(Conjecture X for one point mass of any mass and every finite set K; it uses Corollary 5.1 of constructor_A2.md). **Not claimed:** Conjecture X for
more than one atom, inequality (Z′), or an answer to N134.

---

## 1. Claims

L_m are the Laguerre polynomials (L_m(0) = 1, orthonormal in L²((0,∞),e^{−s}ds)), and ⟨f,g⟩_a = ∫_a^∞ f(s)g(s)e^{−(s−a)}ds, ‖f‖_a² = ⟨f,f⟩_a.

> **Theorem 1.** Let a ≥ 0, k ≥ 0, J ⊂ {0,1,…,k−1} (any subset, also ∅), and let r = L_k − Σ_{j∈J}c_jL_j be the residual of L_k with respect to
> span{L_j : j ∈ J} in ⟨·,·⟩_a. Then r(a)² ≤ ‖r‖_a². The inequality is strict if a > 0 and J ≠ {0,…,k−1}. Equivalently, the distance of L_k from
> span{L_j : j ∈ J} in L²([a,∞),e^{−(s−a)}ds) is a nondecreasing function of a ≥ 0.
> In particular (**Lemma P**): for 0 < k_1 < … < k_n the Gram–Schmidt orthonormalization q_0,…,q_n of L_0,L_{k_1},…,L_{k_n} in
> L²([a,∞),e^{−(s−a)}ds) satisfies |q_i(a)| ≤ 1 for all i.
>
> **Theorem 2.** Let a ≥ 0. For all real c_0,…,c_n,
>   ∫_{−a}^∞ (Σ_m c_m L_{m+1}(s)/L_{m+1}(−a))² e^{−s}ds ≤ ∫_{−a}^∞ (Σ_m c_m L_m(s)/L_m(−a))² e^{−s}ds,
> with strict inequality if a > 0 and c ≠ 0.
>
> **Corollary 3.** Let μ = Mδ_ζ, M ≥ 0, |ζ| = 1. Then cost_μ(K) ≤ D(M,|K|) for every finite K ⊂ {1,2,3,…} (Conjecture X of constructor_A.md for one
> atom). For M > 0 equality holds only for K = {1,…,|K|}.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Theorem 2 | [proved] Sections 3–5, self-contained up to standard facts on ψ, K_0 and Tricomi's U |
| Corollary 3 | [proved], using Corollary 5.1 of constructor_A2.md (proved there) |
| Conjecture X for two or more atoms; (Z′); N134 | [open], not treated here |

**Idea in three lines.** Duality turns Theorem 1 into a monotonicity in a, and an exact identity turns this into Theorem 2, which has no derivative.
The matrix of Theorem 2 consists of the divided differences at m = 1,2,3,… of an explicit function N(z), built with the second solution of
Laguerre's equation. N has nonnegative imaginary part on the real line, by a phase argument and a formula of Nicholson type; so N is a Nevanlinna
function and its Pick matrix is positive.

**Notation.** ℓ_m(t) = L_m(−t) = Σ_jC(m,j)t^j/j! > 0 (t ≥ 0). E_m(t) ≥ 0 is the coefficient of w^m in exp(tw/(1−w)); E_0 = 1, and E_m(t) > 0 for t > 0. Since
Σ_mL_m(s)w^m = (1−w)^{−1}exp(−sw/(1−w)), we have ℓ_m = Σ_{q≤m}E_q, E_m = ℓ_m − ℓ_{m−1}, and E_m′ = ℓ_{m−1} for m ≥ 1. A prime is d/dt or d/da. γ is Euler's constant and
ψ = Γ′/Γ.

## 3. Reduction of Theorem 1 to Theorem 2

For a = 0 everything is trivial (L_m is orthonormal and L_m(0) = 1). Let a > 0.

**3.1. Derivative in a.** For a fixed polynomial f, ‖f‖_a² = ∫_0^∞f(a+u)²e^{−u}du, so (d/da)‖f‖_a² = ∫_0^∞2ff′(a+u)e^{−u}du = ‖f‖_a² − f(a)² (integration by parts). Let
d(a) = min_c‖L_k − Σ_{j∈J}c_jL_j‖_a² = ‖r‖_a². It is a quotient of Gram determinants, so it is smooth; the derivative with respect to c vanishes at the
minimizer, so d′(a) = ‖r‖_a² − r(a)². Hence Theorem 1 says that d′(a) ≥ 0, and > 0 for a > 0 if J ≠ {0,…,k−1}. (If J = {0,…,k−1}, then r is L_k minus its projection
on the polynomials of degree < k, so r(a+u) = L_k(u), and r(a)² = 1 = ‖r‖_a².)

**3.2. Duality.** Let J ≠ {0,…,k−1} and I = {k−i : 0 ≤ i < k, i ∉ J} ⊂ {1,…,k}. In L²((0,∞),e^{−u}du) let X_j(u) = L_j(u−a). Then

  (3.1)  d(a)·dist(1, span{X_j : j ∈ I})² = 1.

*Proof.* Use the coordinates L_i(u) ↔ z^i (orthonormal). By the generating function, L_j(a+u) ↔ C_j = Σ_{i≤j}d_{j−i}z^i and X_j ↔ Σ_{i≤j}E_{j−i}z^i, where Σd_iw^i = exp(−aw/(1−w))
is the inverse of ΣE_iw^i. So D_i = Σ_{i≤m≤k}E_{m−i}z^m (0 ≤ i ≤ k) is the dual basis of C_0,…,C_k: ⟨C_j,D_i⟩ = Σ_md_{j−m}E_{m−i} = δ_{ij}. Let r be the residual of C_k with respect to
C_j, j ∈ J. Then r ⊥ C_j (j ∈ J) and ⟨r,C_k⟩ = ‖r‖², so r/‖r‖² = D_k + Σ_{i<k,i∉J}b_iD_i; and r ∈ span{C_j : j ∈ J∪{k}} is orthogonal to D_i, i < k, i ∉ J. So r/‖r‖² is the residual
of D_k = z^k with respect to these D_i, and its norm is 1/‖r‖. The isometry z^m → z^{k−m} maps D_k to 1 and D_i to Σ_lE_{k−i−l}z^l ↔ X_{k−i}. ∎

**3.3. Monotone Gram matrices.** For j ≥ 1, ⟨1,X_j⟩ = E_j(a) > 0. Put M_{mn}(a) = ⟨X_m,X_n⟩ and G_{mn}(a) = M_{mn}/(E_mE_n) (m,n ≥ 1). For real b_j,
‖1 − Σ_{j∈I}b_jX_j/E_j‖² = 1 − 2Σb_j + Σb_ib_jG_{ij}(a). *If −G′(a) is positive definite (on every finite index set) for all a > 0*, then for every b ≠ 0 the right side has a
negative derivative in a. The minimizer b is not 0, because ⟨1,X_j⟩ ≠ 0. So dist(1,span{X_j})² has a negative derivative (envelope argument as in 3.1), and by (3.1)
d′ > 0. This is Theorem 1.

**3.4. The identity.** Let H_{mn}(a) = M_{mn}/(ℓ_m(a)ℓ_n(a)) = ⟨Y_m,Y_n⟩, Y_m = X_m/ℓ_m(a), m,n ≥ 0. For m,n ≥ 1,

  (3.2)  −G_{mn}′ = d_md_n(H_{m−1,n−1} − H_{mn}),   d_m = ℓ_mℓ_{m−1}/E_m² > 0.

*Proof.* In coordinates M_{mn} = Σ_{q≤min(m,n)}E_{m−q}E_{n−q}, so M_{mn} − M_{m−1,n−1} = E_mE_n. Since M_{mn} = e^{−a}∫_{−a}^∞L_mL_ne^{−s}ds, M_{mn}′ = ℓ_mℓ_n − M_{mn}. With E_m′ = ℓ_{m−1} and E_m+ℓ_{m−1} = ℓ_m,
−E_m²E_n²G_{mn}′ = (E_mE_n + ℓ_{m−1}E_n + E_mℓ_{n−1})M_{mn} − E_mE_nℓ_mℓ_n = (ℓ_mℓ_n − ℓ_{m−1}ℓ_{n−1})M_{mn} − E_mE_nℓ_mℓ_n = ℓ_mℓ_nM_{m−1,n−1} − ℓ_{m−1}ℓ_{n−1}M_{mn}. Divide by E_m²E_n². ∎

Now Σ_{m,n≥1}c_mc_n(H_{m−1,n−1} − H_{mn}) = ‖Σc_mY_{m−1}‖² − ‖Σc_mY_m‖², and Y_m(u) = L_m(u−a)/L_m(−a). So −G′ is positive definite if and only if the strict form of
Theorem 2 holds. **It remains to prove Theorem 2 for a > 0**, that is: Δ_{mn} := H_{m−1,n−1} − H_{mn} (m,n ≥ 1) is positive definite.

## 4. Two solutions of Laguerre's equation and the function N

Fix a > 0. All functions of t below live on (0,∞), and z is a complex parameter. Consider

  (4.1)  (te^tf′)′ = (z−1)e^tf,  that is,  tf″ + (1+t)f′ + (1−z)f = 0.

**4.1. First solution.** Λ(z;t) = Σ_{j≥0}C(z−1,j)t^j/j! is entire in z and t, solves (4.1) (compare coefficients), Λ(z;0) = 1, and Λ(m;t) = ℓ_{m−1}(t) for m = 1,2,…. Where
Λ(z;a) ≠ 0, put h(z) = aΛ′(z;a)/Λ(z;a). For integers m,n ≥ 1

  (4.2)  H_{m−1,n−1} = (h(m)−h(n))/(m−n) (m ≠ n),   H_{m−1,m−1} = h_z(m) + e^{−a}/Λ(m;a)².

*Proof.* By (4.1), ((te^t)(Λ′(z)Λ(w) − Λ(z)Λ′(w)))′ = (z−w)e^tΛ(z)Λ(w); so (z−w)∫_0^ae^tΛ(z;t)Λ(w;t)dt = e^aΛ(z;a)Λ(w;a)(h(z)−h(w)), and for w → z,
∫_0^ae^tΛ(z;t)²dt = e^aΛ(z;a)²h_z(z). By orthonormality on (0,∞), M_{m−1,n−1} = e^{−a}∫_{−a}^∞L_{m−1}L_{n−1}e^{−s}ds = e^{−a}(δ_{mn} + ∫_0^ae^tΛ(m;t)Λ(n;t)dt). Divide by Λ(m;a)Λ(n;a). ∎

**4.2. Second solution.** Let c(z) = iπ − 2γ − ψ(1−z), analytic in ℂ∖{1,2,3,…}. The point t = 0 is a regular singular point of (4.1) with double exponent 0, and it is the only
finite singular point. So there is a solution 𝒴(z;t) = −log t·Λ(z;t) + Σ_{j≥1}b_j(z)t^j, with polynomials b_j and a series that converges for all t, locally uniformly in z.
Put U(z;t) = 𝒴(z;t) + c(z)Λ(z;t). Then, locally uniformly in z ∈ ℂ∖{1,2,…}, as t → 0+,

  (4.3)  U = −log t + c(z) + O(t(1+|log t|)),   tU′ = −1 + O(t(1+|log t|)),

and U is the only solution of (4.1) with U = −log t + c(z) + o(1). The expression te^t(ΛU′−Λ′U) is constant and tends to −1, so

  (4.4)  ΛU′ − Λ′U = −e^{−t}/t.

For real z = x ∉ {1,2,…} we write U(x;t) = P(x;t) + iπΛ(x;t) with P real.

**Lemma 4.1.** Let z ∉ {0,1,2,…}, A = U(z;t), B = U(z+1;t). Then tA′ = zB − (z+t)A, B′ = A′+A, and tB′ = z(B−A). The same relations hold for Λ(z;t), Λ(z+1;t).
*Proof.* Let f solve (4.1) and g = (tf′+(z+t)f)/z. By (4.1), (tf′)′ = (z−1)f − tf′, so zg′ = (z−1)f − tf′ + f + (z+t)f′ = z(f+f′). Hence g′ = f+f′, tg′ = z(g−f), and (te^tg′)′ = z(e^t(g−f))′ =
ze^t(g−f+g′−f′) = ze^tg, which is (4.1) for z+1. If f = U(z;·), then g = −log t + c(z) − 1/z + o(1), and c(z+1) = c(z) − 1/z because ψ(1−z) = ψ(−z) − 1/z; so g = U(z+1;·). If f = Λ(z;·), then g
is regular with g(0) = 1, so g = Λ(z+1;·). ∎

**Lemma 4.2.** Let W(z;t) = tU′/U + Λ/U (where U ≠ 0). If z ∉ {0,1,2,…} and A,B ≠ 0 at t, then

  (4.5)  W(z;t) − W(z+1;t) = − (1/(e^tA(t)B(t))) ∫_0^te^τA(τ)B(τ)dτ.

*Proof.* By Lemma 4.1, tA′/A = zB/A − z − t and tB′/B = z − zA/B; the difference is z(B−A)²/(AB) − t. Next, Λ(z)B − Λ(z+1)A = (t/z)(Λ(z)A′ − Λ′(z)A) = −e^{−t}/z by Lemma 4.1 and (4.4). So the left side of
(4.5) is [z(B−A)² − tAB − e^{−t}/z]/(AB) = Φ/(e^tAB), Φ(t) = e^t(z(B−A)² − tAB) − 1/z. We have (B−A)′ = A and t(AB)′ = z(B²−A²) − tAB, so
Φ′ = e^t[z(B−A)² − tAB + 2zA(B−A) − AB − z(B²−A²) + tAB] = −e^tAB, since (B−A)²+2A(B−A) = B²−A². As t → 0, B−A → −1/z and tAB → 0, so Φ(0+) = 0. ∎

## 5. Proof of Theorem 2

Let ℂ_+ = {Im z > 0}. Put W(z) = W(z;a) and **N(z) = W(z) − W(z+1)**.

**Lemma 5.1.** (a) If Im z ≥ 0, z ∉ {1,2,…} and t > 0, then te^tIm(Ū U′) = Im c(z) + Im z·∫_0^te^τ|U(z;τ)|²dτ ≥ π, with equality for real z. In particular U(z;t) ≠ 0.
(b) F_1(z) = aU′(z;a)/U(z;a) and F_2(z) = −Λ(z;a)/U(z;a) are analytic in ℂ_+ with positive imaginary part.
*Proof.* (a) By (4.1), (te^tŪU′)′ = te^t|U′|² + (z−1)e^t|U|²; take imaginary parts and integrate. By (4.3), Im(Ū·tU′) = Im U + O(t(1+|log t|)²) → Im c(z) as t → 0. Since ψ(w) = −γ + Σ_{n≥0}(1/(n+1) − 1/(n+w)),
Im ψ(w) has the sign of Im w, so Im c(z) = π − Im ψ(1−z) ≥ π, with equality for real z.
(b) Im F_1 = a Im(ŪU′)/|U|² > 0 by (a). For F_2 let z ∈ ℂ_+. As in (a), te^tIm(Λ̄Λ′) = Im z∫_0^te^τ|Λ|²dτ > 0, so Λ(z;t) ≠ 0 for t > 0, and ρ(t) = U(z;t)/Λ(z;t) is continuous on (0,a]. As t → 0, Im ρ → Im c(z) ≥ π. Suppose
Im ρ(t_0) = 0 for some t_0 ∈ (0,a], and let r = ρ(t_0) ∈ ℝ, f = U − rΛ. Then f solves (4.1), f = −log t + c(z) − r + o(1), and as in (a) t_0e^{t_0}Im(f̄f′)(t_0) ≥ Im c(z) ≥ π; but f(t_0) = 0. So Im ρ > 0 on (0,a], and
F_2 = −1/ρ(a) has positive imaginary part. ∎

**Lemma 5.2.** W is analytic in a neighbourhood of {Im z ≥ 0}. For m = 1,2,… W(m) = h(m) and W_z(m) = H_{m−1,m−1} − 1. Hence N is analytic in a neighbourhood of {Im z ≥ 0}, and for m,n ≥ 1

  (5.1)  (N(m)−N(n))/(m−n) = Δ_{mn} (m ≠ n),   N_z(m) = Δ_{mm}.

*Proof.* Away from the points 1,2,… this is Lemma 5.1(a). Let m ≥ 1. The function c has a simple pole at m with residue −1, and Λ(m;a) = ℓ_{m−1}(a) > 0. So 1/U(z;a) = 1/(𝒴+cΛ) is analytic near m, equal to −(z−m)/Λ(m;a) + O((z−m)²).
By (4.4), aU′/U = h − e^{−a}/(ΛU), so W = h + (Λ − e^{−a}/Λ)/U near m; this is analytic, W(m) = h(m), and W_z(m) = h_z(m) − 1 + e^{−a}/Λ(m;a)² = H_{m−1,m−1} − 1 by (4.2). Now (5.1) follows from (4.2). ∎

**Lemma 5.3 (modulus).** For every real x ∉ {1,2,3,…} the function V(x;t) = √t e^t|U(x;t)|² is nondecreasing on (0,∞).
*Proof. Case x > 1.* Let λ = e^{t/2}Λ(x;t), p = e^{t/2}P(x;t). Both solve (tf′)′ = (t/4+x−½)f, λ(0) = 1, so tλ′ ≥ 0 and λ ≥ 1. By (4.4), t(λp′−λ′p) = −1, that is, tp′ = (tλ′/λ)p − 1/λ. Since V = √t(p²+π²λ²),
√t V′ = ½(p²+π²λ²) + 2p·tp′ + 2π²λ·tλ′ = (½+2tλ′/λ)(p²+π²λ²) − 2p/λ ≥ ½·2π|p|λ − 2|p|/λ ≥ (π−2)|p| ≥ 0.
*Case x < 1.* We show

  (5.2)  |U(x;t)|² = 2∫_0^∞e^{2tξ}ξ^{−x}(1+ξ)^{x−1}K_0(2t√(ξ(1+ξ)))dξ.

Let α = 1−x > 0 and I(s) = Γ(α)U_{Tr}(α,1,s) = ∫_0^∞e^{−sη}η^{α−1}(1+η)^{−α}dη for Re s > 0 (U_{Tr} is Tricomi's function). For s_1,s_2 > 0,

  (5.3)  I(s_1)I(s_2) = 2∫_0^∞e^{−(s_1+s_2)ξ}ξ^{α−1}(1+ξ)^{−α}K_0(2√(s_1s_2ξ(1+ξ)))dξ.

Indeed 2K_0(2√(pq)) = ∫_0^∞e^{−pσ−q/σ}dσ/σ with p = s_1(1+ξ), q = s_2ξ, so the right side is ∬exp(−s_1η_1−s_2η_2)ξ^{α−1}(1+ξ)^{−α}dξdσ/σ with η_1 = ξ+σ+ξσ, η_2 = ξ(1+σ)/σ. The map (ξ,σ) → (η_1,η_2) is a bijection of (0,∞)²
with inverse ξ = η_1η_2/(1+η_1+η_2), σ = η_1/(1+η_2); moreover 1+η_1 = (1+ξ)(1+σ), 1+η_2 = η_1/σ, η_1η_2/((1+η_1)(1+η_2)) = ξ/(1+ξ), and |∂(η_1,η_2)/∂(ξ,σ)| = (1+σ)η_1/σ². So
(η_1η_2)^{α−1}((1+η_1)(1+η_2))^{−α}dη_1dη_2 = (ξ/(1+ξ))^{α−1}·(σ/((1+ξ)(1+σ)η_1))·((1+σ)η_1/σ²)dξdσ = ξ^{α−1}(1+ξ)^{−α}dξdσ/σ, which proves (5.3).
Put s_1 = te^{iφ}, s_2 = te^{−iφ}. The function I continues analytically to the Riemann surface of the logarithm, so the left side of (5.3) is an entire function of φ. The right side becomes
2∫_0^∞e^{−2tξcos φ}ξ^{α−1}(1+ξ)^{−α}K_0(2t√(ξ(1+ξ)))dξ and is analytic in the connected open set {|Re φ| < π, Re cos φ > −1}, because K_0(ρ) ≤ (π/(2ρ))^{1/2}e^{−ρ}. The two sides agree for φ ∈ iℝ, hence for φ ∈ [0,π), and by
dominated convergence (e^{2tξ}K_0(2t√(ξ(1+ξ))) ≤ C_t(1+|log ξ|) for ξ ≤ 1 and ≤ C_tξ^{−1/2} for ξ ≥ 1) also for φ = π. Finally f(t) = I(te^{−iπ}) solves (4.1) with z = x (from sI″+(1−s)I′−αI = 0), and I(s) = −log s − 2γ − ψ(α) + o(1) as s → 0; so
I(te^{−iπ}) = −log t + iπ − 2γ − ψ(1−x) + o(1), that is, U(x;t) = I(te^{−iπ}). Since α is real, I(te^{iπ}) is the complex conjugate. This gives (5.2).
From (5.2), with ρ = 2t√(ξ(1+ξ)),
  V(x;t) = 2∫_0^∞ξ^{−x}(1+ξ)^{x−1}(4ξ(1+ξ))^{−1/4}·[√ρ e^ρK_0(ρ)]·exp(t(√(1+ξ)−√ξ)²)dξ.
Here √ρe^ρK_0(ρ) = √ρ∫_0^∞e^{−2ρsinh²(v/2)}dv = √2∫_0^∞e^{−ζ²}(1+ζ²/(2ρ))^{−1/2}dζ (put ζ = √(2ρ)sinh(v/2)) is increasing in ρ. So the integrand is increasing in t for every ξ. ∎

**Lemma 5.4 (boundary).** Im N(x) ≥ 0 for all real x.
*Proof.* By continuity (Lemma 5.2) we may assume x ∉ {0,1,2,…}. Let A = U(x;t), B = U(x+1;t); they have no zeros on (0,∞) by Lemma 5.1(a). By (4.3), A and B have a positive real part tending to +∞ as t → 0, so there are continuous
arguments with arg A, arg B → 0 as t → 0+. Let θ = arg A + arg B. By Lemma 5.1(a) (equality case), θ′ = Im(A′/A+B′/B) = πt^{−1}e^{−t}(|A|^{−2}+|B|^{−2}) > 0. By (4.5),

  Im N(x) = (1/(e^a|A(a)B(a)|)) ∫_0^ae^t|A(t)B(t)| sin(θ(a)−θ(t))dt = (1/(e^a|A(a)B(a)|)) ∫_0^{θ(a)}Ω sin φ dφ,

where φ = θ(a)−θ(t) and Ω = e^t|AB|/θ′. With V_A = √t e^t|A|² and V_B = √t e^t|B|² all powers of t and e^t cancel:

  Ω = te^{2t}|A|³|B|³/(π(|A|²+|B|²)) = (1/π)(V_AV_B)^{3/2}/(V_A+V_B).

This is increasing in V_A and in V_B, so by Lemma 5.3 (for x and x+1) Ω is a nondecreasing function of t, that is, a nonincreasing nonnegative function of φ ∈ (0,θ(a)). Therefore ∫_0^{θ(a)}Ω sin φ dφ ≥ 0: over each full period, and over
the last incomplete one, the positive part comes first and is multiplied by larger values of Ω. ∎

**Lemma 5.5.** Im N ≥ 0 in ℂ_+.
*Proof.* Let F be analytic in ℂ_+ with Im F ≥ 0, F(z) = αz + β + ∫(1/(s−z) − s/(1+s²))dσ(s), α ≥ 0, β ∈ ℝ, ∫dσ(s)/(1+s²) < ∞. Let z = Re^{iθ}, R ≥ 1. For real s, |s−z| ≥ max(R,|s|)sin θ, hence
|1/(s−z) − s/(1+s²)| = |1+sz|/((1+s²)|s−z|) ≤ (R^{−1}+min(R,|s|))/((1+s²)sin θ). By dominated convergence, R^{−1}∫_0^π|F(Re^{iθ}) − αRe^{iθ}|sin θ dθ → 0 as R → ∞. The function F(z+1) has the same α = lim_{y→∞}F(iy)/(iy).
By Lemma 5.1(b), N(z) = F_1(z) − F_1(z+1) − F_2(z) + F_2(z+1), so the linear terms cancel and

  (5.4)  R^{−1}∫_0^π|N(Re^{iθ})|sin θ dθ → 0  (R → ∞).

The function u = Im N is harmonic in ℂ_+, continuous on {Im z ≥ 0} and u ≥ 0 on ℝ. By Poisson's formula for the half disc {|z| < R, Im z > 0}, for |z| ≤ R/2, u(z) ≥ ∫_0^πP_R(z,θ)u(Re^{iθ})dθ with
0 ≤ P_R(z,θ) = ((R²−|z|²)/(2π))(|Re^{iθ}−z|^{−2} − |Re^{−iθ}−z|^{−2}) ≤ 11 Im z·sin θ/R. By (5.4) the right side tends to 0, so u(z) ≥ 0. ∎

**End of the proof of Theorem 2.** N is a Nevanlinna function: N(z) = αz + β + ∫(1/(s−z) − s/(1+s²))dσ(s). Let m_1 < … < m_k be positive integers, c ∈ ℝ^k∖{0}, z_j = m_j+iε. Then

  Σ_{i,j}c_ic_j(N(z_i)−conj N(z_j))/(z_i−z̄_j) = α(Σc_j)² + ∫|Σ_jc_j/(s−z_j)|²dσ(s).

As ε → 0 the left side tends to Σc_ic_jΔ_{m_im_j} by (5.1). So, by Fatou's lemma, Σc_ic_jΔ_{m_im_j} ≥ ∫(Σ_jc_j/(s−m_j))²dσ(s) ≥ 0. Since N is analytic across ℝ, dσ = π^{−1}Im N(s)ds. By Lemma 5.2 W(1) = h(1) is real, so by Lemma 5.1(a)
Im N(0) = Im W(0) = π(e^{−a} − Λ(0;a)²)/|U(0;a)|² = π(e^{−a}−e^{−2a})/|U(0;a)|² > 0 (Λ(0;a) = ΣC(−1,j)a^j/j! = e^{−a}). So dσ has a positive density near 0, and the integral is positive for c ≠ 0. Thus Δ is positive definite. This proves Theorem 2,
and with Section 3 also Theorem 1. ∎

**Proof of Corollary 3.** Theorem 1 with J = {0,k_1,…,k_{i−1}}, k = k_i, gives |q_i(a)| ≤ 1 for all a ≥ 0. This is the hypothesis of Corollary 5.1 of constructor_A2.md for all masses, so Conjecture X holds for Mδ_ζ and K. *Equality.* In the notation of
Proposition 5 there, cost² = Σ_{i≤n}|α_i|², α_0 = 1, |α_i| ≤ E_i, D² = ΣE_i², and α_i′ = (G_{ii}−1)α_i + 2Σ_{m<i}G_{im}α_m with |G_{im}| = |e_i(ζ)||e_m(ζ)|. If K ≠ {1,…,n}, let i be the least index with k_i ≠ i. Then {0,k_1,…,k_{i−1}} ≠ {0,…,k_i−1}, so
|e_i(ζ)| < 1 for every positive mass, hence |G_{im}| < 1 for m < i, and the comparison in Proposition 5(c) gives |α_i(M)| < E_i(M) for M > 0 (the term m = 0 is strictly smaller). So cost < D. For K = {1,…,n} equality is Theorem 2 of
constructor_A.md. ∎

## 6. Numerical checks (evidence only; no proof uses them)
- `code_A/check_certificate.py`: every formula of Sections 4 and 5 at random points (contiguous relations, (4.3), (4.5), Lemma 5.1(a), (5.2), the values (5.1) including the diagonal), V increasing, and Im N ≥ 0 on grids on the real
  line and in ℂ_+ for a between 0.01 and 40.
- `code_A/check_laguerre_gaps.py`: Theorem 1 for m ≤ 40 and J = ∅, the duality (3.1) for 400 random (J,k,a), and Δ > 0 (through −G′ and (3.2)) for index sets {1,…,60} and {1,…,130}.
- `code_A/exact_minors.py`: independent exact evidence for Theorem 2: the leading principal minors of order ≤ 24 of the matrix (ℓ_mℓ_nM_{m−1,n−1} − ℓ_{m−1}ℓ_{n−1}M_{mn})_{m,n≥1}, computed in ℚ[a], are polynomials in a with nonnegative
  coefficients, and the coefficients of a^k,…,a^{k²} of the minor of order k are positive.

## 7. Bearing on N134 and what stays open
1. Lemma P was item (L1) of the list of missing lemmas in constructor_A2.md. It is now proved, with strict inequality except in the trivial case. So for one atom, sparse heads K are never worse than {1,…,|K|}: Conjecture X holds for μ = Mδ_ζ.
2. **N134 stays open.** The extremal problem behind it allows all measures. For general measures the analogue ∫|e_i|²dμ̄ ≤ 1 is false (constructor_A2.md, Section 5), so the argument for Corollary 3 does not extend as it stands.
3. *What may carry over.* Theorem 2 replaces a derivative in the mass by a shift of the index, and the certificate N is a function of the index z. For a general measure there is no such function of z, but the reduction in Section 3 (duality, then
   monotonicity of a normalized Gram matrix) is general.
4. The special cases that were found first and have shorter proofs: J = ∅ is the inequality L_m(x)² ≤ ∫_0^∞e^{−s}L_m(x+s)²ds for x ≥ 0. Here m(∫_x^∞e^{−t}L_m²dt − e^{−x}L_m(x)²) = xe^{−x}L_m′(x)² + ∫_x^∞(t−1)e^{−t}L_m′(t)²dt by integrating
   d/dt[te^{−t}L_m′²+me^{−t}L_m²] = −e^{−t}[(1−t)L_m′²+mL_m²], and the last integral is ∫_0^x(1−t)e^{−t}L_m′² for x ≤ 1, because the identity at x = 0 says ∫_0^∞(t−1)e^{−t}L_m′² = 0. If J ⊃ {0,…,p}, then the first p+1 indices can be removed:
   the problem (J,k) is the problem ({j−p−1 : j ∈ J, j > p}, k−p−1).

## 8. Literature and credit
- The question (Lemma P) and Corollary 5.1 are from constructor_A2.md. N134 is a question of F. Nazarov.
- Formulas like (5.2) go back to J. W. Nicholson (J_ν²+Y_ν² as an integral of K_0; G. N. Watson, *A Treatise on the Theory of Bessel Functions*, §13.73). For products of Whittaker functions formulas equivalent to (5.3) are in the tables (I. S. Gradshteyn,
  I. M. Ryzhik, 6.669), and L. Durand (1975, 1978) found many formulas of this type. The use of (5.2) for monotonicity in t is as for x(J_ν(x)²+Y_ν(x)²) in Watson, §13.74. **Verdict: KNOWN in substance**; the proof here is self-contained.
- Nevanlinna functions, Pick matrices with boundary points, and the Phragmén–Lindelöf argument are standard.
- Theorem 1 and Theorem 2: we searched arXiv for Laguerre polynomials with gaps, Laguerre functions on a shifted half-line, monotonicity of Christoffel functions in the end point, and Müntz–Laguerre systems. We found nothing close. Related in spirit: Müntz–Legendre
  polynomials (P. Borwein, T. Erdélyi, J. Zhang, Trans. Amer. Math. Soc. 342 (1994)), where values at an end point of orthonormal systems with arbitrary exponents are controlled. **Verdict: NEW AS FAR AS WE CAN TELL** (short search, no complete review).

## 9. Steps an auditor should attack
1. Section 3.2: the dual basis and the reversal z^m → z^{k−m}. 3.4: the identity (3.2), and that it uses H with index m−1 (so Y_0 = 1 occurs).
2. (4.2): the extra term e^{−a}/Λ(m;a)² on the diagonal, and the matching term in W_z(m) (Lemma 5.2). This is where the choice W = tU′/U + Λ/U (and not tU′/U + κΛ/U with another κ) is irrelevant for (5.1) but decisive for Lemma 5.4.
3. Lemma 4.2: the constant of integration is 0. 4. Lemma 5.1: signs of Im ψ and the behaviour at t → 0.
5. Lemma 5.3: the change of variables in (5.3), the continuation to φ = π, and the case x > 1. 6. Lemma 5.4: the exact cancellation in Ω and the alternating argument. 7. Lemma 5.5: the growth estimate near the real axis (the weight sin θ).
8. The end of the proof: the passage ε → 0 and the strictness.

## 10. Proposed sheet text (LaTeX)

```latex
\textbf{One point mass (Conjecture X for $\mu=M\delta_\zeta$).}
Let $L_m$ be the Laguerre polynomials and $\langle f,g\rangle_a=\int_a^\infty fg\,e^{-(s-a)}ds$.

\begin{theorem}
Let $a\ge0$, $J\subset\{0,\dots,k-1\}$, and let $r$ be the residual of $L_k$ with respect to $\operatorname{span}\{L_j:j\in J\}$ in
$\langle\cdot,\cdot\rangle_a$. Then $r(a)^2\le\|r\|_a^2$. In particular the orthonormalization $q_0,\dots,q_n$ of
$L_0,L_{k_1},\dots,L_{k_n}$ in $L^2([a,\infty),e^{-(s-a)}ds)$ satisfies $|q_i(a)|\le1$.
\end{theorem}

\begin{corollary}
For $\mu=M\delta_\zeta$, $|\zeta|=1$, and every finite $K\subset\{1,2,\dots\}$ we have $\operatorname{cost}_\mu(K)\le D(M,|K|)$, with equality
for $M>0$ only if $K=\{1,\dots,|K|\}$.
\end{corollary}

\emph{Idea of the proof.} Since $\frac{d}{da}\|f\|_a^2=\|f\|_a^2-f(a)^2$, the theorem says that the distance from $L_k$ to
$\operatorname{span}\{L_j:j\in J\}$ increases with $a$. By duality this distance is the inverse of the distance from $1$ to the span of the
polynomials $L_{k-i}(\cdot-a)$, $i\notin J$, in $L^2((0,\infty),e^{-u}du)$. An exact identity for the derivative of the Gram matrix of these polynomials,
normalized by $\int_0^\infty L_m(u-a)e^{-u}du=1$, reduces everything to the following statement without a derivative.

\begin{theorem}
The map $L_m/L_m(-a)\mapsto L_{m+1}/L_{m+1}(-a)$, $m\ge0$, is a contraction in $L^2((-a,\infty),e^{-s}ds)$.
\end{theorem}

Its matrix consists of the divided differences at $z=1,2,\dots$ of
\[ N(z)=-\frac{\int_0^a e^tU(z;t)U(z+1;t)\,dt}{e^aU(z;a)U(z+1;a)}, \]
where $U(z;\cdot)$ solves $tf''+(1+t)f'+(1-z)f=0$, $U=-\log t+i\pi-2\gamma-\psi(1-z)+o(1)$ as $t\to0$. For real $x$ the function
$\sqrt t\,e^t|U(x;t)|^2$ increases with $t$ (a formula of Nicholson type), and an alternating-sum argument gives $\operatorname{Im}N(x)\ge0$. So $N$ has
nonnegative imaginary part in the upper half plane, and its Pick matrix at the points $1,2,\dots$ is positive.
```
