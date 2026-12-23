Curated by Paata Ivanisvili

# Blind reconstruction A — target `riesz-forms-higher-degree`

Final version, 22 December 2026. Level 1: of the target folder only `blind_statements_A.md` (md5 ebb587adb9a3f9fd8446eda752c344a9) was opened; no hints were used. The proofs in Sections 1–5 were written before any search in the literature (Section 3.7 was enlarged later; see the end of Section 7).

## 0. Verdicts

| Statement | Verdict | Remarks |
|---|---|---|
| R1 | VALID | complete proof |
| R2 | VALID for all k ≥ 3 | complete proof; for k ≤ 5 elementary, for k ≥ 6 only Siegel's integral and the invariant tensors of O(m) are quoted. The hypothesis d−s ≥ ⌊k/2⌋−1 can be weakened to "d−s ≥ ⌊k/2⌋−1 or d−s ∈ ℕ", and this is the exact range for the family γ_jV_j^{−(d−s)} (Proposition 3.2) |
| R3 | VALID | complete proof; k̂_0 > 0 can be weakened to k_0 ≢ 0 |
| R4 (i), (ii) | VALID | complete proof; c ≥ 0, the symmetry of N and the bound for N are not needed in (i) |

## 1. Conventions

δ = d−s. "Good test function" means bounded Borel function with bounded support. For a translation invariant Borel function G on (R^d)^j with ∫|G(0,x′)|dx′ < ∞ put I(G) = ∫G(0,x′)dx′ (I(G) = G for j = 1).

**(1.1)** If χ ∈ C_c(R^d), ∫χ = 1, then I(G) = ∫G(x)χ(x_i)dx for each i. Indeed x = (x_1,x_1+x′) gives ∫∫G(0,x′)χ(x_1+x′_i)dx_1dx′ with x′_1 = 0. Hence I(G∘σ) = I(G) for every permutation σ of the points.

**(1.2)** Each ρ_j is locally integrable on (R^d)^j; so for i < j and a.e. u ∈ (R^d)^i the function ρ_j(u,·) is locally integrable.

**(1.3)** *Exceptional sets.* For a.e. x = (x_1,…,x_j) the inequality (G) holds for all w and r at the same time: it holds for all rational (w,r) outside one null set, and B(w,r) is an increasing union of balls B(w_n,r_n) with rational data and r_n ↑ r. In the same way, for a.e. u the inequality (S) holds for all good test functions q_l at the same time: take a countable set 𝒬 of continuous functions with compact support such that every good q is an a.e. limit of a uniformly bounded sequence from 𝒬 with supports in one ball (mollify, then approximate uniformly); outside one null set (S) holds for all q_l ∈ 𝒬 and all ρ_j(u,·) are locally integrable, and dominated convergence gives (S) for all good q_l. The same holds for (S′) with fixed r. The good sets of x and of u are invariant under translations, so they contain (0,x′), (0,u′) for a.e. x′, u′.

## 2. R1

**Step 1: every term is a sum of kernels.** For μ = f dx each term T of the kinds (a)–(d) equals Σ_{j≤k}H_j(μ) with kernels H_j with j points that do not depend on f.
- (a) is clear.
- (b): Λr^sN(μ)−N′(μ), N′(x_1,…,x_{j+1}) = N(x_1,…,x_j)1_{B(x_1+v,r)}(x_{j+1}), and j+1 ≤ k.
- (c): Σ_{l,l′}∫φ(u)q_l(u,A)q_{l′}(u,B)dμ^{i+l+l′}, with i+2m ≤ k points; with the additional factor also the kernels multiplied by 1_{B(u_1,r)}(y), with i+2m+1 ≤ k points.
- (d): Σ_{l,l′}H_{l,l′}(μ), H_{l,l′}(A,B) = ∫q_l(A−a)q_{l′}(B−a)da, by Fubini; H_{l,l′} is translation invariant, bounded, and vanishes if the diameter of (A,B) is large.

**Step 2: comparison of coefficients.** Let F = ΣT be the given identity, and let G_j be the kernel with j points of F minus the sum of the kernels with j points of the terms. Then Σ_jt^j∫G_jf^{⊗j}dx = 0 for all t ≥ 0 and all bounded f ≥ 0 with compact support, so ∫G_jf^{⊗j} = 0 for each j. With f = Σt_if_i, the coefficient of t_1⋯t_j gives ∫Sym(G_j)f_1⊗⋯⊗f_j = 0 for all bounded f_i ≥ 0 with compact support. Hence Sym(G_j) = 0 a.e., and by translation invariance Sym(G_j)(0,x′) = 0 for a.e. x′. Since ρ_j is symmetric and translation invariant, (1.1) applied to G_jρ_j gives 𝔼_ρ[G_j] = 𝔼_ρ[Sym G_j] = 0. So 𝔼_ρ[F] = Σ𝔼_ρ[T]; all these numbers are finite, since kernels are bounded with bounded support in x′ and ρ_j(0,·) is locally integrable.

**Step 3: every term has 𝔼_ρ[T] ≥ 0.**
- (a) ∫N(0,x′)ρ_j(0,x′)dx′ ≥ 0.
- (b) 𝔼_ρ[T] = ∫N(0,x′)(Λr^sρ_j(0,x′)−∫_{B(v,r)}ρ_{j+1}(0,x′,y)dy)dx′ ≥ 0 by (G) with w = x_1+v = v and (1.3).
- (c) 𝔼_ρ[T] = ∫φ(0,u′)S(u′)du′, where S(u′) is the left side of (S) (of (S′), if the factor is present) for u = (0,u′) and the test functions A ↦ q_l(0,u′,A). By (1.3) S(u′) ≥ 0 for a.e. u′, although the test functions depend on u′.
- (d) For A = (0,A′) and a ∈ R^d we have ρ_{l+l′}(0,A′,B) = ρ_{l+l′}((0,A′)−a,B−a). By Fubini and the substitution Ã = (−a,A′−a), B̃ = B−a

 𝔼_ρ[T] = Σ_{l,l′=1}^m∫∫∫q_l((0,A′)−a)q_{l′}(B−a)ρ_{l+l′}(0,A′,B)da dA′dB = Σ_{l,l′=1}^m∬q_l(Ã)q_{l′}(B̃)ρ_{l+l′}(Ã,B̃)dÃdB̃ ≥ 0

 by (S) with i = 0, q_0 = 0. ∎

## 3. R2

Since k−2 < s < d, we have k ≤ d+1 and s > 1. V_j is symmetric (it is (j−1)! times the volume of the simplex), translation invariant and positive a.e. for j ≤ k.

### 3.1 Growth

Let x_1,…,x_j be in general position, 1 ≤ j ≤ k−1, and let P be the orthogonal projection of R^d onto the complement of span(x_h−x_1), of dimension q = d−j+1. Then V_{j+1}(x,y) = V_j(x)|P(y−x_1)|. Put

 c_j = ∫_{|y|<1}|Py|^{−δ}dy.

It is finite, because δ < q means s > j−1, and this holds for j ≤ k−1. By scaling ∫_{B(x_1,r)}V_{j+1}(x,y)^{−δ}dy = c_jr^{d−δ}V_j(x)^{−δ} = c_jr^sV_j(x)^{−δ}. With γ_1 = 1, γ_{j+1} = Λγ_j/c_j we get

**(3.1)** ∫_{B(x_1,r)}ρ_{j+1}(x,y)dy = Λr^sρ_j(x).

By symmetry x_1 may be replaced here by any of the points x_h. For an arbitrary centre w slice B(w,r) by translates of the range of P: each slice is a q-dimensional ball {|η−η_0| < t}, and ∫_{|η−η_0|<t}|η|^{−δ}dη ≤ ∫_{|η|<t}|η|^{−δ}dη, because |η|^{−δ} is radial and decreasing. Integration over the slices gives ∫_{B(w,r)}ρ_{j+1}(x,y)dy ≤ Λr^sρ_j(x), which is (G). Iteration of (3.1) shows that V_{i+h}(u,·)^{−δ} is locally integrable for every u ∈ (R^d)^i in general position, i ≥ 1, i+h ≤ k; in particular ρ_j(0,·) is locally integrable.

The reflection y → 2x_1−y preserves |x_1−y| and |P(y−x_1)| and changes the sign of K(x_1−y). So

**(3.2)** ∫_{ε<|x_1−y|<R}K(x_1−y)ρ_{j+1}(x,y)dy = 0,

where the integral converges absolutely (|K| ≤ ε^{−s} there).

**(S′)** holds with the value 0: by (3.1) with x_1 = u_1 the kernel Λr^sρ_{i+l+l′}(u,A,B)−∫_{B(u_1,r)}ρ_{i+l+l′+1}(u,A,B,y)dy is 0 a.e.

### 3.2 Reduction of (S) to l = l′ = m

Let i+2m ≤ k. By (3.1) with r = 1 a function ρ_j with j < k is the integral of Λ^{−1}1_{B(x_1,1)}(y)ρ_{j+1}(x,y) over y. For i ≥ 1 put

 q̃_l(a_1,…,a_m) = q_l(a_1,…,a_l)∏_{h=l+1}^mΛ^{−1}1_{B(u_1,1)}(a_h), 0 ≤ l ≤ m,

and for i = 0 the same with B(a_1,1) in place of B(u_1,1), 1 ≤ l ≤ m. Adding the missing 2m−l−l′ points one after the other we get ∬q_l(A)q_{l′}(B)ρ_{i+l+l′}(u,A,B)dAdB = ∬q̃_l(A)q̃_{l′}(B)ρ_{i+2m}(u,A,B)dAdB, where on the right A, B ∈ (R^d)^m. So with the good test function Q = Σ_lq̃_l the left side of (S) is ∬Q(A)Q(B)ρ_{i+2m}(u,A,B)dAdB, and (S) follows from

**(3.3)** ∬Q(A)Q(B)V_{i+2m}(u,A,B)^{−δ}dAdB ≥ 0 for good Q on (R^d)^m, u in general position, i ≥ 0, m ≥ 1, i+2m ≤ k.

### 3.3 Reduction to a kernel on pairs of m-planes

Let V_{n,m} be the set of real n×m matrices U with UᵀU = I.

**Lemma 3.1.** Let n ≥ 2m, 0 < t < 1 and δ ≥ m−1, δ > 0. The kernel det(I−tXᵀX)^{−δ/2}, X = UᵀU′, is positive semi-definite on V_{n,m}.

*Lemma 3.1 implies (3.3) for i ≥ 1.* Let E be the orthogonal complement of span(u_h−u_1), n = dim E = d−i+1 ≥ 2m, P the projection onto E, and let α, β be the n×m matrices with the columns P(a_h−u_1), P(b_h−u_1). Then V_{i+2m}(u,A,B) = V_i(u)|α∧β|, V_{i+m}(u,A) = V_i(u)|α|, where |α∧β| is the norm of the wedge product of all 2m columns and |α| = det(αᵀα)^{1/2}, and by the formula for the determinant of a block matrix

 |α∧β|² = det(αᵀα)det(βᵀβ−βᵀα(αᵀα)^{−1}αᵀβ) = |α|²|β|²det(I−XᵀX), X = U_αᵀU_β, U_α = α(αᵀα)^{−1/2}.

The function Q(A)|α|^{−δ} is integrable (3.1), and the kernel of Lemma 3.1 is continuous and bounded. So

 ∬Q(A)|α|^{−δ}Q(B)|β|^{−δ}det(I−tXᵀX)^{−δ/2}dAdB ≥ 0, 0 < t < 1.

The eigenvalues of XᵀX lie in [0,1]; so det(I−tXᵀX)^{−δ/2} increases to det(I−XᵀX)^{−δ/2} as t ↑ 1, and |Q(A)Q(B)||α∧β|^{−δ} is an integrable majorant. This gives (3.3).

*The case i = 0.* For T > 0 lift x ∈ R^d to x̂ = (T,x) ∈ R^{d+1}. For j points x̂_1∧⋯∧x̂_j = x̂_1∧(x̂_2−x̂_1)∧⋯∧(x̂_j−x̂_1), hence

 |x̂_1∧⋯∧x̂_j|² = V_j(x)²(T²+dist(0,aff(x))²).

The previous argument with E = R^{d+1}, n = d+1 ≥ k ≥ 2m, α = (â_h), β = (b̂_h) (where |α|^{−δ} ≤ T^{−δ}V_m(A)^{−δ} and |α∧β|^{−δ} ≤ T^{−δ}V_{2m}(A,B)^{−δ} are locally integrable) gives ∬Q(A)Q(B)|α∧β|^{−δ}dAdB ≥ 0. Multiply by T^δ and let T → ∞: T^δ|α∧β|^{−δ} increases to V_{2m}(A,B)^{−δ}. ∎

The numbers m that occur satisfy m ≤ ⌊k/2⌋, so the hypothesis of R2 gives δ ≥ m−1. It remains to prove Lemma 3.1. Sums, products (Schur) and pointwise limits of positive semi-definite kernels are positive semi-definite.

### 3.4 Lemma 3.1 for m = 1, for integers δ, and for m = 2 (this is enough for k ≤ 5)

*m = 1.* X = c is the inner product of two unit vectors, (1−tc²)^{−δ/2} = Σ_j((δ/2)_j/j!)t^jc^{2j}, and c^{2j} = ⟨U^{⊗2j},U′^{⊗2j}⟩.

*δ a positive integer (any m).* Let G, G′ be independent m×δ matrices with independent standard Gaussian entries. Integrating first over G and then over the δ columns of G′,

 E exp(√t⟨UG,U′G′⟩) = E exp((t/2)|XG′|²) = det(I−tXᵀX)^{−δ/2}.

The expansion of the exponential converges absolutely (E e^{|z|} ≤ 2E cosh z), so

**(3.4)** det(I−tXᵀX)^{−δ/2} = Σ_p(t^{p/2}/p!)⟨E(UG)^{⊗p},E(U′G)^{⊗p}⟩,

which is positive semi-definite.

*m = 2, δ ≥ 1.* Put a = δ/2 ≥ 1/2, let x_1, x_2 be the eigenvalues of XᵀX and let ((1−tx_1)(1−tx_2))^{−a} = Σ_jh_j^{(a)}t^j. By the generating function of the Gegenbauer polynomials h_j^{(a)} = (x_1x_2)^{j/2}C_j^{(a)}(z), z = (x_1+x_2)/(2√(x_1x_2)). The connection formula

 C_j^{(a)} = Σ_{0≤i≤j/2}c_{j,i}C_{j−2i}^{(1/2)}, c_{j,i} = (2(j−2i)+1)(a)_{j−i}(a−½)_i/((3/2)_{j−i}i!),

gives the identity of polynomials h_j^{(a)} = Σ_ic_{j,i}(x_1x_2)^ih_{j−2i}^{(1/2)}, with c_{j,i} ≥ 0 for a ≥ 1/2. Here x_1x_2 = (det X)², and det X = ⟨u_1∧u_2,u′_1∧u′_2⟩ is an inner product; and by (3.4) with δ = 1 the kernel h_l^{(1/2)} is positive semi-definite. So every h_j^{(a)} is positive semi-definite. ∎

### 3.5 Lemma 3.1 for all m

For δ = m−1 ≥ 1 use (3.4). Let a = δ/2 > (m−1)/2.

*A Gaussian formula.* By Siegel's integral there is a random positive definite m×m matrix S with density (det S)^{a−(m+1)/2}e^{−tr S}/Γ_m(a), and E e^{tr(YS)} = det(I−Y)^{−a} for symmetric Y < I. Let H be an m×m matrix with independent standard Gaussian entries, independent of S. As tr(XᵀXS) = |XS^{1/2}|²,

 det(I−tXᵀX)^{−a} = E exp(t|XS^{1/2}|²) = E exp(√(2t)tr(HᵀXS^{1/2})) = Σ_p((2t)^{p/2}/p!)E(tr(HᵀXS^{1/2}))^p,

with absolute convergence as before. Let W = (R^m)^{⊗p}. Since (tr M)^p = Tr M^{⊗p}, X = UᵀU′, and H, S are independent,

 E(tr(HᵀXS^{1/2}))^p = Tr(M_HᵀZM_S), M_H = E H^{⊗p}, M_S = E(S^{1/2})^{⊗p}, Z = (U^{⊗p})ᵀU′^{⊗p}.

*M_H and M_S.* Let Π be the average of O^{⊗p} over O ∈ O(m), the orthogonal projection of W onto the invariant tensors W^{O(m)}. H has the law of O_1HO_2 with independent uniformly distributed O_1, O_2 ∈ O(m), and H = O_3|H| with |H| = (HᵀH)^{1/2}, O_3 ∈ O(m). For fixed H the average of (O_1O_3|H|O_2)^{⊗p} is Π|H|^{⊗p}Π. So M_H = ΠE[|H|^{⊗p}]Π, which is symmetric and ≥ 0, as |H|^{⊗p} is. The law of S is invariant under S → OᵀSO, and (OᵀSO)^{1/2} = OᵀS^{1/2}O; so M_S commutes with Π, and ΠM_S = ΠM_SΠ is symmetric and ≥ 0. Hence

 Tr(M_HᵀZM_S) = Tr(ΠM_HZM_S) = Tr(N_pZ), N_p = (ΠM_SΠ)(ΠM_HΠ).

*The two factors of N_p commute.* Both commute with the action of the symmetric group 𝔖_p on W. For odd p we have Π = 0, since −I ∈ O(m). Let p = 2q, and let 𝒫 be the set of the partitions π of {1,…,2q} into pairs. By the first fundamental theorem for O(m) the space W^{O(m)} is spanned by the tensors θ_π = Σe_{i_1}⊗⋯⊗e_{i_{2q}}, the sum over all indices with i_a = i_b for {a,b} ∈ π; and σθ_π = θ_{σπ}. Let 𝒜 be the algebra of real 𝒫×𝒫 matrices that commute with 𝔖_{2q}, that is, A_{σπ,σπ′} = A_{π,π′}. For given π, π′ the graph π∪π′ is a union of cycles of even length, whose edges alternate between π and π′; the permutation that moves every cycle by one step interchanges π and π′. So A_{π,π′} = A_{π′,π}; all A ∈ 𝒜 are symmetric, and AB = (AB)ᵀ = BA for A, B ∈ 𝒜. The map ϑ: R^𝒫 → W^{O(m)}, e_π ↦ θ_π, is onto and commutes with 𝔖_{2q}, so it is an equivariant isomorphism of (ker ϑ)^⊥ onto W^{O(m)}. If T_1, T_2 are operators on W^{O(m)} that commute with 𝔖_{2q}, transport them to (ker ϑ)^⊥ and extend them by 0 on ker ϑ; this gives elements of 𝒜, so T_1T_2 = T_2T_1.

*End.* A product of two commuting symmetric operators ≥ 0 is symmetric and ≥ 0. So N_p = L² with L symmetric and Tr(N_pZ) = Tr(L(U^{⊗p})ᵀU′^{⊗p}L) = ⟨U^{⊗p}L,U′^{⊗p}L⟩ (Hilbert–Schmidt), a positive semi-definite kernel. ∎

This argument is not needed for k ≤ 5, where Section 3.4 suffices. With zonal polynomials it is the statement det(I−Y)^{−a} = Σ_κ(a)_κC_κ(Y)/|κ|!, (a)_κ = ∏_i(a−(i−1)/2)_{κ_i} ≥ 0 for partitions κ with at most m parts.

### 3.6 Consequences

Put h_r(y) = (2r)^{−s}1_{|y|<2r}−r^{−s}1_{|y|<r}. The functionals are sums of kernels: W_{ε,R} and D_{ε,R} have the kernels ∫_ε^Rr^{−2s}1_{|y−x|<r}1_{|z−x|<r}dr/r and ∫_ε^Rh_r(y−x)h_r(z−x)dr/r with 3 points; ∫|R_{ε′,R′}μ|²(1+Θ)dμ has kernels with 3+j ≤ k points, namely K_{ε′,R′}(x−y)·K_{ε′,R′}(x−z) times 1+Θ_0 or Θ_j(w_1−x,…,w_j−x), where K_{ε′,R′}(u) = K(u)1_{ε′<|u|<R′}; μ(R^d) has the kernel 1. All these kernels are bounded with bounded support.
- (3.1), used twice: 𝔼_ρ[W_{ε,R}] = ∫_ε^Rr^{−2s}(Λr^s)²dr/r = Λ²log(R/ε).
- ∫h_r(y)ρ_3(0,y,z)dy = (Λ−Λ)ρ_2(0,z) = 0, so 𝔼_ρ[D_{ε′,R′}] = 0.
- Integrate first over y and use (3.2) with x_1 = 0 and the remaining points (z,w): 𝔼_ρ[∫|R_{ε′,R′}μ|²(1+Θ)dμ] = 0.
- 𝔼_ρ[μ(R^d)] = ρ_1 = 1.

So for F = A(∫|R_{ε′,R′}μ|²(1+Θ)dμ+D_{ε′,R′}+μ(R^d))−W_{ε,R} we get 𝔼_ρ[F] = A−Λ²log(R/ε), which is < 0 if log(R/ε) > A/Λ²; and 𝔼_ρ[C·D_{ε′,R′}−W_{ε,R}] = −Λ²log(R/ε) < 0. By R1 there are no proofs of degree k. ∎

### 3.7 The exact range of d−s for the family of R2

**Proposition 3.2.** Let k ≥ 3, k−2 < s < d, δ = d−s, and let ρ_j = γ_jV_j^{−δ} with the constants of R2. This is a pseudo-random measure of degree k if and only if δ ≥ ⌊k/2⌋−1 or δ ∈ ℕ = {1,2,…}.

"If" is proved above; for δ ∈ ℕ use (3.4) for all m. In the case δ ∈ ℕ the number s is an integer ≥ k−1, and ρ_j(0,·) is the correlation function of the measure Λω_s^{−1}H^s on a uniformly distributed random s-plane through 0 (ω_s is the volume of the unit ball of R^s). So for integers s the measure of R2 is an average of real measures, and the inequalities of R2 are false for large pieces of s-planes; the content of R2 is the case s ∉ ℤ. "Only if" is an addition; it is not used for R1–R4.

**Lemma 3.3.** Let m ≥ 1, n ≥ 2m, and let ε < n−2m+1 be real. If ∬Q(α)Q(β)|α∧β|^{−ε}dαdβ ≥ 0 for all good Q on (R^n)^m, then ∏_{i=0}^{m−1}(ε−i) ≥ 0.

*Proof.* Put ν = n−m ≥ m. Let Z be the n×m matrix with the columns e_{2h−1}+ie_{2h}; so ZᵀZ = 0 (transposition without conjugation). Put ψ(β) = det(Zᵀβ)². Let β be an n×m matrix with independent standard Gaussian entries. We claim that for a.e. U ∈ V_{n,m}

**(3.5)** E[ψ(β)|U∧β|^{−ε}] = λψ(U), λ = c_0m!∏_{i=0}^{m−1}((ε−i)/(ν−i)), with a constant c_0 ∈ (0,∞).

Complete U by an n×ν matrix U^⊥ to an orthogonal matrix and write β = UG_1+U^⊥G_2; G_1, G_2 are independent and Gaussian, and |U∧β| = |G_2|. Put A = ZᵀU, B = ZᵀU^⊥. Then AAᵀ+BBᵀ = ZᵀZ = 0, and det A ≠ 0 for a.e. U. So C = A^{−1}B satisfies CCᵀ = −I, and det(Zᵀβ) = det(A)det(G_1+CG_2). Denote by e_r(X) the r-th elementary symmetric function of the eigenvalues of X, the sum of the principal minors of order r. If det(G_1+N) is expanded into products of minors of G_1 and N, then different minors of G_1 are uncorrelated (change the signs of rows and columns) and a minor of order m−r has the second moment (m−r)!. With the Cauchy–Binet formula and e_r(XY) = e_r(YX)

 E_{G_1}det(G_1+CG_2)² = Σ_{r=0}^m(m−r)!e_r(G_2ᵀCᵀCG_2) = Σ_{r=0}^m(m−r)!e_r(CᵀC·G_2G_2ᵀ).

The law of G_2 is invariant under G_2 → OG_2, O ∈ O(ν). The average over O of a minor of OWOᵀ with rows I and columns J is 0 for I ≠ J (use diagonal matrices with entries ±1) and does not depend on I for I = J (use permutation matrices); so by Cauchy–Binet the average of e_r(X·OWOᵀ) is e_r(X)e_r(W)/C(ν,r), where C(ν,r) is the binomial coefficient. Here e_r(CᵀC) = e_r(CCᵀ) = (−1)^rC(m,r), and e_r(G_2G_2ᵀ) = e_r(S) with S = G_2ᵀG_2. The density of S is proportional to (det S)^{(ν−m−1)/2}e^{−tr S/2}. With the weight |G_2|^{−ε} = (det S)^{−ε/2} the matrix S becomes, up to the factor c_0 = E|G_2|^{−ε}, a Wishart matrix with ν−ε > m−1 degrees of freedom, and its principal minors of order r have the mean ∏_{i<r}(ν−ε−i). Together

 E[ψ(β)|U∧β|^{−ε}] = ψ(U)c_0Σ_{r=0}^m(−1)^r(m−r)!(C(m,r)²/C(ν,r))∏_{i<r}(ν−ε−i) = ψ(U)c_0m!Σ_{r=0}^m(−1)^rC(m,r)∏_{i<r}((ν−ε−i)/(ν−i)),

and the last sum is ∏_{i<m}((ε−i)/(ν−i)) by the Chu–Vandermonde formula. This is (3.5).

For α = U(αᵀα)^{1/2} we have ψ(α) = |α|²ψ(U) and |α∧β| = |α||U∧β|, so E[ψ(β)|α∧β|^{−ε}] = λ|α|^{−ε−2}ψ(α). λ is real, so this holds for the real part ψ_1 and the imaginary part ψ_2 of ψ. With Q_g(α) = ψ_g(α)e^{−‖α‖²/2}, ‖·‖ the Euclidean norm of R^{nm},

 ∬Q_g(α)Q_g(β)|α∧β|^{−ε}dαdβ = (2π)^{nm/2}λ∫ψ_g(α)²|α|^{−ε−2}e^{−‖α‖²/2}dα.

These integrals converge absolutely, because |ψ(α)| ≤ C|α|². Cutting Q_g off to large balls we get good functions, so the left side is ≥ 0 for g = 1, 2. The integral on the right is positive for at least one g; hence λ ≥ 0. ∎

*Proof of "only if".* Let δ ∉ ℕ, δ < ⌊k/2⌋−1, and suppose that (S) holds. Let j be the integer with j−2 < δ < j−1; then 2 ≤ j ≤ ⌊k/2⌋. Put r = 2j−2, q = d−r. As 2j ≤ k ≤ d+1, we have r ≤ d−1, and δ < q because s > k−2 ≥ r. We use (S) only for i = 0, m = j and q_l = 0 for l < j:

 ∬Q(A)Q(B)V_{2j}(A,B)^{−δ}dAdB ≥ 0 for good Q on (R^d)^j.

*Coordinates.* Let (ā,α), ā = j^{−1/2}Σa_h ∈ R^d, α = (α_1,…,α_{j−1}) ∈ (R^d)^{j−1}, be the coordinates of A = (a_1,…,a_j) with respect to an orthogonal j×j matrix with the first row j^{−1/2}(1,…,1); in the same way B ↔ (b̄,β). The wedge product of the differences a_h−a_1 (h ≥ 2) has the norm √j|α_1∧⋯∧α_{j−1}| and the same span as α; and b_1−a_1 differs from j^{−1/2}(b̄−ā) by an element of span(α,β). Hence

 V_{2j}(A,B) = |(a_h−a_1)_{h≥2}∧(b_h−b_1)_{h≥2}∧(b_1−a_1)| = √j|α∧β||P_{α,β}(ā−b̄)|,

P_{α,β} the projection onto the complement E_{α,β} of span(α,β), dim E_{α,β} = q.

*A positive definite distribution.* Take Q(A) = φ(ā)ψ(α) with real φ ∈ C_c^∞(R^d), ψ ∈ C_c((R^d)^{j−1}). We get ∬φ(a)φ(b)K_ψ(a−b)dadb ≥ 0 for the even function

 K_ψ(x) = ∬ψ(α)ψ(β)|α∧β|^{−δ}|P_{α,β}x|^{−δ}dαdβ.

As ∫_{|x|<ϱ}|P_{α,β}x|^{−δ}dx = Cϱ^{d−δ} and |α∧β|^{−δ} is locally integrable, K_ψ is a tempered distribution; so its Fourier transform is a non-negative measure (Bochner–Schwartz).

*Its Fourier transform.* For Borel functions H ≥ 0

**(3.6)** ∫_{(R^d)^r}∫_{span(x)^⊥}H(ξ,x)dξdx = ∫_{R^d}|ξ|^{−r}∫_{(ξ^⊥)^r}H(ξ,x)|x_1∧⋯∧x_r|dxdξ, x = (x_1,…,x_r).

Indeed, for continuous H_1 with compact support in {ξ ≠ 0, x_1∧⋯∧x_r ≠ 0} compute the limit of (2η)^{−r}∬H_1(ξ,x)1{|ξ·x_h| < η for all h}dξdx for η → 0 in two ways: integrating first over ξ we get ∫|x_1∧⋯∧x_r|^{−1}∫_{span(x)^⊥}H_1dξdx, integrating first over x we get ∫|ξ|^{−r}∫_{(ξ^⊥)^r}H_1dxdξ; then put H_1 = H|x_1∧⋯∧x_r|. For χ ∈ C_c^∞(R^d∖{0}) we have ∫|P_{α,β}x|^{−δ}χ̂(x)dx = C∫_{E_{α,β}}|ξ|^{δ−q}χ(ξ)dξ with C > 0, since 0 < δ < q. So by (3.6) K̂_ψ is on R^d∖{0} the function

 C|ξ|^{δ−d}I_ψ(ξ), I_ψ(ξ) = ∬_{(ξ^⊥)^{j−1}×(ξ^⊥)^{j−1}}ψ(α)ψ(β)|α∧β|^{1−δ}dαdβ.

I_ψ is continuous for ξ ≠ 0, because |α∧β|^{1−δ} is locally integrable on (R^{d−1})^r (δ−1 < q = (d−1)−r+1). Hence I_ψ(ξ) ≥ 0 for all ξ ≠ 0 and all ψ.

*Contradiction.* Good functions on (ξ^⊥)^{j−1} are a.e. limits of uniformly bounded restrictions of such ψ with supports in one ball. So the hypothesis of Lemma 3.3 holds for n = d−1 ≥ 2(j−1), m = j−1, ε = δ−1 < q = n−2m+1, and ∏_{i=0}^{j−2}(δ−1−i) ≥ 0. But the last factor is δ−(j−1) < 0, and the other factors are ≥ δ−(j−2) > 0. ∎

*Remarks.* (1) For δ ∉ ℕ, δ < ⌊k/2⌋−1 the proposition says only that this family fails; it does not say that the inequalities of R2 have proofs of degree k then. (2) Smallest example: k = 4, d = 3, 2 < s < 3. Here V_4(A,B) = |α∧β| for the lifts α, β to R⁴ (T = 1), planes in R⁴ correspond to pairs (u,v) ∈ S²×S² up to sign, |α∧β| = |α||β||u·u′−v·v′|/2, and the eigenvalue of |u·u′−v·v′|^{−δ} on the functions P_2(v·v_0) is the eigenvalue on constants times −δ(1−δ)/((3−δ)(4−δ)) < 0. (3) s > k−2 is necessary and sufficient for the local integrability of V_k(0,·)^{−δ}.

## 4. R3

Put p = s−s_0 ≥ 0, S = S^{d_0−1}. Note d_0 ≥ 2.

### 4.1 Splitting of the space

Write R^d = R^{d′}×R^N ∋ X = (x,v):
- p = 0: N = 0, d′ = d ≥ d_0;
- p = 1: N = 1, d′ = d−1 ≥ d_0;
- p > 1: d′ = d_0, N = d−d_0 ≥ p (so N ≥ 2).

In all cases d′ ≥ d_0, N ≥ p, and N = p or p > 1. Put δ′ = d′−s_0; then δ′+(N−p) = d−s.

### 4.2 Bounds and positivity in R^{d_0}

*Bound.* For a triangle with the sides L_1 ≤ L_2 ≤ L_3 a monomial of Φ (in the squares of the sides) is at most L_1^{−2a}L_2^{−2(δ_0−a)} with some a < δ_0/2, hence ≤ (L_1L_2)^{−δ_0}. As V_3 ≤ L_1L_2,

**(4.1)** |Φ(|y|²,|z|²,|y−z|²)| ≤ CV_3(0,y,z)^{−δ_0}.

*Logarithmic coordinates.* For y = e^aω, z = e^bω′ homogeneity gives Φ(|y|²,|z|²,|y−z|²) = e^{−δ_0(a+b)}k(a−b,ω·ω′), k(t,c) = Φ(e^t,e^{−t},2cosh t−2c). The function k is even in t, |k(t,c)| ≤ C(1−c)^{−a*} for |t| ≤ 1 and |k(t,c)| ≤ Ce^{−(δ_0−2a*)|t|} for |t| ≥ 1, where a* < δ_0/2 is the largest exponent (for t ≥ 1 a monomial has size e^{(−a_1+a_2−a_3)t} = e^{−(δ_0−2a_2)t}). Since 2a* < δ_0 < d_0−1, the function (1−ω·e)^{−a*} is integrable on S. So k(t,ω·e) is integrable on R×S, and every k_l is bounded, even and exponentially decreasing.

*Positivity.* For a good function Q on R^{d_0} put q(a,ω) = e^{s_0a}Q(e^aω); q ∈ L²(R×S), since q is bounded, vanishes for large a and is O(e^{s_0a}). As dy = e^{d_0a}da dσ(ω) and d_0−δ_0 = s_0, the Funk–Hecke formula gives with an orthonormal basis Y_{l,ν} of spherical harmonics and q_{l,ν}(a) = ∫q(a,ω)Y_{l,ν}(ω)dσ(ω)

**(4.2)** ∬Q(y)Q(z)Φ(|y|²,|z|²,|y−z|²)dydz = Σ_{l,ν}∬q_{l,ν}(a)q_{l,ν}(b)k_l(a−b)dadb = (2π)^{−1}Σ_{l,ν}∫|q̂_{l,ν}(τ)|²k̂_l(τ)dτ ≥ 0.

### 4.3 From R^{d_0} to R^{d′}

**Lemma 4.1.** Let L be a uniformly distributed random d_0-dimensional linear subspace of R^{d′}. There is c′ ∈ (0,∞) such that for all Borel g ≥ 0 on (R^{d′})²

 E∬_{L×L}g(y,z)dλ_L(y)dλ_L(z) = c′∬g(y,z)V_3(0,y,z)^{−(d′−d_0)}dydz.

*Proof.* Both sides are Radon measures on the open set Ω of the d′×2 matrices M = (y,z) of rank 2, and they do not charge the complement (d_0 ≥ 2). The group O(d′)×GL_2(R) acts on Ω by M → OMg^{−1}, transitively because M = U(MᵀM)^{1/2} with U ∈ V_{d′,2}. Both measures are invariant under O(d′), and M → Mg^{−1} multiplies both by the same factor: |det g|^{d_0} on the left, |det g|^{d′}·|det g|^{−(d′−d_0)} on the right, as V_3(0,y,z) = |y∧z|. Multiplied by |y∧z|^{−d_0} both become invariant Radon measures on a homogeneous space, so they are proportional. (This is a formula of Blaschke–Petkantschin type.) ∎

Put Φ′(x_1,x_2,x_3) = V_3(x_1,x_2,x_3)^{−(d′−d_0)}Φ(|x_1−x_2|²,|x_1−x_3|²,|x_2−x_3|²) on (R^{d′})³. It is symmetric and translation invariant, by (4.1) |Φ′| ≤ CV_3^{−δ′}, and for good Q on R^{d′}, by Lemma 4.1 and (4.2) in each L,

**(4.3)** ∬Q(y)Q(z)Φ′(0,y,z)dydz = c′^{−1}E∬_{L×L}Q(y)Q(z)Φ(|y|²,|z|²,|y−z|²)dydz ≥ 0.

The integrals converge absolutely, because V_3(0,·)^{−δ′} is locally integrable (3.1 with d′, s_0 > 1, k = 3).

### 4.4 The pseudo-random measure

*First factor.* Let 1, γ_2|x_1−x_2|^{−δ′}, γ_3V_3^{−δ′} be the measure of R2 for (s_0,d′), k = 3 and the growth Λ/2. (For k = 3 the hypotheses of R2 are 1 < s_0 < d′.) Put ρ′_1 = 1, ρ′_2 = γ_2|x_1−x_2|^{−δ′}, ρ′_3 = γ_3V_3^{−δ′}+ηΦ′ with η > 0 so small that ηC ≤ γ_3. Then 0 ≤ ρ′_3 ≤ 2γ_3V_3^{−δ′}, so (G) holds with the constant Λ. For k = 3 the condition (S) concerns only (i,m) = (0,1), (1,1), and (S′) is void. For (0,1) the function ρ′_3 does not occur; for (1,1) the left side of (S) is the one of R2 plus η∬q_1(A)q_1(B)Φ′(u,A,B)dAdB ≥ 0 by (4.3). So ρ′ is a pseudo-random measure of order s_0, degree 3 and growth Λ in R^{d′}.

*Second factor.* On R^N let ρ″ be the measure of R2 of order p, degree 3 and growth 1, if N > p > 1; ρ″_j = |B^N|^{−(j−1)} (normalized Lebesgue measure, |B^N| the volume of the unit ball), if N = p ≥ 1; and ρ″_j = 1 if N = 0. It satisfies the conditions of Definition 1 with order p, degree 3 and growth 1.

*Product.* ρ_j(X_1,…,X_j) = ρ′_j(x_1,…,x_j)ρ″_j(v_1,…,v_j), j ≤ 3. Symmetry, translation invariance, local integrability and ρ_1 = 1 are clear. (G): B((w,w″),r) ⊂ B(w,r)×B(w″,r), so ∫ρ_{j+1}(X,Y)dY over the ball is at most Λr^{s_0}ρ′_j·r^pρ″_j = Λr^sρ_j. (S): let i = 1, m = 1, u = (u′,u″), and let first q_1(x,v) = Σ_{n=1}^Mf_n(x)g_n(v) with good f_n, g_n. Put 𝒦′_{00} = 1, 𝒦′_{0n} = ∫f_nρ′_2(u′,·), 𝒦′_{nn′} = ∬f_n⊗f_{n′}ρ′_3(u′,·,·), and define 𝒦″ in the same way with g_n, ρ″, u″. By (S) for ρ′ and ρ″ these two (M+1)×(M+1) matrices are positive semi-definite, hence so is their Schur product, and the left side of (S) is its value on the vector (q_0,1,…,1). A general good q_1 is the a.e. limit of its averages over dyadic cubes; these are finite sums of products, uniformly bounded, with supports in one bounded set. Dominated convergence gives (S). The case i = 0 is the same without the index 0. So ρ is a pseudo-random measure of order s, degree 3 and growth Λ in R^d.

### 4.5 A formula for radial weights

For a bounded Borel function F on (0,∞) with bounded support put F̃(r) = ∫_0^∞F(√(r²+t²))t^{p−1}dt if p > 0, and F̃ = F if p = 0. For κ ∈ {0,1} and two such functions F_1, F_2

**(4.4)** ∬F_1(|Y|)F_2(|Z|)(y·z)^κΦ′(0,y,z)ρ″_3(0,v,w)dYdZ = c*∬_{R×R}G_1(a)G_2(b)k_κ(a−b)dadb, G_i(a) = e^{(s_0+κ)a}F̃_i(e^a),

where Y = (y,v), Z = (z,w) and c* ∈ (0,∞) depends only on d_0, d′, N, p.

*Proof.* The left side converges absolutely (bounded functions with bounded support times the locally integrable CV_3^{−δ′}ρ″_3). If N ≥ 1, write v = tθ, w = t′θ′; ρ″_3(0,v,w) is a constant times (tt′)^{−(N−p)}(1−(θ·θ′)²)^{−(N−p)/2}, and the last factor is integrable over (S^{N−1})², because N = p or N−p < N−1. So the integration over v, w gives a constant times F̃_1(|y|)F̃_2(|z|), as t^{N−1−(N−p)} = t^{p−1}. By Lemma 4.1 the remaining integral over (R^{d′})² is c′^{−1} times the integral of F̃_1(|y|)F̃_2(|z|)(y·z)^κΦ over (R^{d_0})². In the coordinates y = e^aω, z = e^bω′ the integrand is e^{(s_0+κ)(a+b)}F̃_1(e^a)F̃_2(e^b)(ω·ω′)^κk(a−b,ω·ω′), and P_0(c) = 1, P_1(c) = c, so the integration over ω, ω′ gives σ(S)k_κ(a−b). ∎

### 4.6 The Riesz transform

Let F(ϱ) = ϱ^{−s−1}1_{ε<ϱ<R}. Then 𝔼_ρ[∫|R_{ε,R}μ|²dμ] = ∬F(|Y|)F(|Z|)(y·z+v·w)ρ_3(0,Y,Z)dYdZ, where ρ_3(0,Y,Z) = (γ_3V_3(0,y,z)^{−δ′}+ηΦ′(0,y,z))ρ″_3(0,v,w). The part with v·w is 0 by v → −v. The part with (y·z)γ_3V_3(0,y,z)^{−δ′} is 0 by y → −y. By (4.4) with κ = 1

 𝔼_ρ[∫|R_{ε,R}μ|²dμ] = ηc*∬G(a)G(b)k_1(a−b)dadb, G(a) = e^{(s_0+1)a}F̃(e^a).

The substitution t = e^aτ gives (s+1−p = s_0+1)

 G(a) = M(Re^{−a})−M(εe^{−a}), M(λ) = ∫_0^{√(λ²−1)}(1+τ²)^{−(s+1)/2}τ^{p−1}dτ for λ > 1, M(λ) = 0 for λ ≤ 1

(for p = 0: M(λ) = 1_{λ>1}, up to the values at two points). M is non-decreasing and bounded, so 0 ≤ G ≤ M(∞) < ∞ and the total variation of G is at most 2M(∞). G vanishes for a ≥ log R and is O(e^{(s_0+1)a}) as a → −∞, so G ∈ L¹∩L². Because ∫k_1 = k̂_1(0) = 0, the terms with G(a)² and G(b)² in the next integral vanish and

 ∬G(a)G(b)k_1(a−b)dadb = −½∬(G(a)−G(b))²k_1(a−b)dadb.

As ∫|G(b+t)−G(b)|²db ≤ M(∞)·|t|·2M(∞), we get

 𝔼_ρ[∫|R_{ε,R}μ|²dμ] ≤ C_1 = ηc*M(∞)²∫|t||k_1(t)|dt < ∞, for all 0 < ε < R.

### 4.7 The square function

With h_r(Y) = r^{−s}h_1(Y/r), h_1(Y) = 2^{−s}1_{|Y|<2}−1_{|Y|<1}, we have 𝔼_ρ[D_{ε,R}] = ∫_ε^R∬h_r(Y)h_r(Z)ρ_3(0,Y,Z)dYdZ dr/r. ρ_3(0,·) is homogeneous of degree −2δ′−2(N−p) = −2(d−s), so the inner double integral does not depend on r (r^{−2s+2d−2(d−s)} = 1) and

 𝔼_ρ[D_{ε,R}] = c_1log(R/ε), c_1 = ∬h_1(Y)h_1(Z)ρ_3(0,Y,Z)dYdZ.

The part γ_3V_3(0,y,z)^{−δ′}ρ″_3(0,v,w) contributes 0: for a.e. fixed Z its integral over |Y| < r is a finite constant times r^{d−δ′−(N−p)} = r^s, so its integral against h_1(Y) is 0. By (4.4) with κ = 0

 c_1 = ηc*∬g(a)g(b)k_0(a−b)dadb = ηc*(2π)^{−1}∫|ĝ(τ)|²k̂_0(τ)dτ, g(a) = e^{s_0a}h̃_1(e^a).

g is bounded, vanishes for a > log 2 and is O(e^{s_0a}) as a → −∞, so g ∈ L¹∩L². For 1 < r < 2 we have h̃_1(r) = 2^{−s}∫_0^{√(4−r²)}t^{p−1}dt > 0 (2^{−s} if p = 0), so g ≢ 0. As k̂_0 > 0, 0 < c_1 < ∞.

### 4.8 Conclusion

For F = A(∫|R_{ε,R}μ|²dμ+μ(R^d))−D_{ε,R} we have 𝔼_ρ[F] ≤ A(C_1+1)−c_1log(R/ε) < 0 if log(R/ε) > A(1+C_1)/c_1. F is a sum of kernels with at most 3 points, so R1 shows that there is no proof of degree three. ∎

*Remarks.* (1) k̂_0 > 0 can be weakened to k_0 ≢ 0: k̂_0 ≥ 0 is real analytic, since k_0 decreases exponentially, so it vanishes only on a discrete set, and ĝ is continuous and not identically 0. (2) The condition a_j > 0 follows from a_j < δ_0/2 and Σa_j = δ_0. (3) The constants C_1 and c_1 depend on Λ through η and γ_3.

## 5. R4

For a function H of triples of distinct points that depends only on the distances and is homogeneous of degree −2s put, with a fixed unit vector e,

 J(H) = ∫_{R^d}H(0,e,z)V_3(0,e,z)^{−δ}dz, if this converges absolutely. V_3(0,e,z) = |z−(z·e)e|.

(Up to a constant, J(H) is the factor of log(R/ε) in the expectation of H, cut off to scales between ε and R, with respect to the measure of R2 with k = 3.)

**Step 1: convergence.** If |H| ≤ C max^{−s−1}min^{1−s}, then J(|H|) < ∞. With z = rω near 0 the integrand is at most Cr^{1−s}r^{−δ}|ω∧e|^{−δ}, and r^{1−s−δ+d−1} = 1; the same holds near e. For large |z| it is at most C|z|^{−s−1−δ}|ω∧e|^{−δ}, and |z|^{−s−1−δ+d−1} = |z|^{−2}. The function |ω∧e|^{−δ} is integrable on S^{d−1}, and V_3^{−δ} is locally integrable, because δ < d−1, that is, s > 1.

The function p_s satisfies this bound: let y, z be the endpoints of the shortest side, L_1 = |y−z|, and let L_3 be the longest side; |x−y|, |x−z| ≥ L_3/2. The first term is at most (L_3/2)^{−2s} ≤ CL_3^{−s−1}L_1^{1−s}, since s > 1. The sum of the other two terms is K(y−z)·(K(y−x)−K(z−x)), of size at most L_1^{−s}·CL_1L_3^{−s−1} (mean value theorem if L_1 ≤ L_3/4, trivially otherwise).

**Step 2: J is invariant under permutations of the points.** Let J(|H|) < ∞.
- *x ↔ y:* the map w → e−w interchanges 0 and e, and z → e−z preserves V_3(0,e,z) and dz.
- *y ↔ z:* substitute z = z′/|z′|² in ∫H(0,z,e)V_3(0,e,z)^{−δ}dz; dz = |z′|^{−2d}dz′. The triple (0,z′/|z′|²,e) is |z′|^{−1} times a triple congruent to (0,e,z′). So H(0,z,e) = |z′|^{2s}H(0,e,z′), V_3(0,e,z)^{−δ} = |z′|^{2δ}V_3(0,e,z′)^{−δ}, and the powers cancel: 2s+2δ−2d = 0.

**Step 3: J(p_s) = 0.** Let T(x,y,z) = K(x−y)·K(x−z), and let 1_ε be the indicator function of {min > ε max}; it is homogeneous of degree 0 and symmetric. |T|1_ε is bounded by C_ε max^{−2s}, so Step 2 applies to it and J(p_s1_ε) = 3J(T1_ε), where T(0,e,z) = (e·z)|z|^{−s−1}. The integral of (e·z)|z|^{−s−1}V_3(0,e,z)^{−δ} over {ε < |z| < 1/ε} is 0 by z → −z. The set {1_ε = 1} (as a set of z) differs from {ε < |z| < 1/ε} only by a subset of

 {ε ≤ |z| ≤ ε(1+3ε)} ∪ {1/ε−1 ≤ |z| ≤ 1/ε} ∪ {|z−e| ≤ 3ε} (small ε).

On the first two sets the integral of |z|^{−s}V_3^{−δ} is C∫dr/r = O(ε), and on the third it is O(ε^{d−δ}) = O(ε^s). So J(p_s1_ε) → 0, and J(p_s1_ε) → J(p_s) by dominated convergence (Step 1).

**Step 4: J(B_x) ≥ 0.** For y = e^aω, z = e^bω′ homogeneity gives B_0(y,z) = e^{−s(a+b)}β(a−b,ω·ω′), β(t,c) = B(e^t,e^{−t},2cosh t−2c), even in t because B_x(y,z) = B_x(z,y). In these coordinates

**(5.1)** J(B_x) = ∫_R∫_{S^{d−1}}β(t,ω·e)(1−(ω·e)²)^{−δ/2}dσ(ω)dt,

as −s−δ+d = 0, and the integral converges absolutely by Step 1; in particular β(t,ω·e) is integrable on R×S^{d−1}. Let P_l be the Gegenbauer polynomials for R^d, P_l(1) = 1, and β_l(t) = ∫β(t,ω·e)P_l(ω·e)dσ(ω) ∈ L¹(R). Take f(y) = e^{(s−d)a}χ(a/T)Y_l(ω), χ ∈ C_c^∞(R) real, χ ≢ 0, Y_l a normalized real spherical harmonic of degree l. The hypothesis on B_x and the Funk–Hecke formula give

 0 ≤ T^{−1}∬χ(a/T)χ(b/T)β_l(a−b)dadb → ‖χ‖_2²∫β_l(t)dt (T → ∞).

So b_l := ∫β_l ≥ 0 for all l ≥ 0. Now (1−c²)^{−δ/2} = Σ_j((δ/2)_j/j!)c^{2j}, a series with positive terms, and c^{2j} = Σ_lm_{j,l}P_l(c) with m_{j,l} ≥ 0 (finite sums), because (ω·ω′)^{2j} = ⟨ω^{⊗2j},ω′^{⊗2j}⟩ is a positive semi-definite kernel on the sphere. By dominated convergence in (5.1)

 J(B_x) = Σ_j((δ/2)_j/j!)Σ_lm_{j,l}b_l ≥ 0.

**Step 5: (i).** All terms of the identity satisfy the bound of Step 1. By Steps 2 and 3, 0 = cJ(p_s) = 3J(B_x)+J(N). Both terms are ≥ 0, so J(N) = 0. N ≥ 0 is continuous and V_3 > 0 a.e., so N(0,e,z) = 0 for all z ≠ 0, e. Every triple of distinct points is similar to a triple (0,e,z), so N = 0.

**Step 6: (ii).** Now c·p_s = B_x+B_y+B_z, and max^{−s−1}min^{1−s} = (max·min)^{−s}(min/max) ≤ (max·min)^{−s}. So B is a function of the kind considered in the property, and B_x(y,z) = cK(x−y)·K(x−z). Take x = 0, z = e, y = re, r → 0: the right side is cr^{−s}, and the bound for B gives |B_0(re,e)| ≤ C′r^{1−s}. Hence c = 0, and then B = 0. ∎

*Remarks.* Step 3 shows that p_s takes both signs for every 1 < s < d (p_s > 0 for equilateral triangles, and J(p_s) = 0). In (i) the sign of c and the symmetry of N are not used; the bound for N follows from the bounds for p_s and B. The proof also gives J(B_x) = 0, so b_l = 0 for all even l (each even l occurs with a positive coefficient). The bound with the factor min/max is essential: c = 1, B_x(y,z) = K(x−y)·K(x−z), N = 0 satisfy all other hypotheses.

## 6. Numerical checks (evidence only; `code_blind_A/`)

- `check_R2.py`, `check_R2.txt`: the constants c_j of Section 3.1 against the closed formula π^{d/2}Γ((q−δ)/2)/(Γ(q/2)Γ(s/2+1)); the connection coefficients of Section 3.4 against the definition of h_j^{(a)}; the smallest eigenvalue of the matrices (det(I−tXᵀX)^{−δ/2}) for random m-planes, t = 0.98. In all cases with δ ≥ m−1 or δ ∈ ℕ the matrices are ≥ 0; for m = 2, δ = 0.3 there is a negative eigenvalue; the integral ∫P_2g for the example k = 4, d = 3 is negative and agrees with its closed form.
- `check_range.py`, `check_range.txt`: the formula for V_{2j} in the coordinates (ā,α), (b̄,β) (relative error 3·10^{−13}); formula (3.5) by simulation; its terms for m ≤ 4 (agreement up to 0.5 per cent); the last sum in exact arithmetic for m ≤ 6; the example on S²×S².
- `check_R3_R4.py`, `check_R3_R4.txt`: J(p_s) for seven pairs (d,s), of size 10^{−5} to 10^{−15}, while J(|p_s|) is between 2.8 and 11.2; the pairing (4.4) for κ = 1, d′ = d_0 and three quadruples (d_0,s_0,N,p), by Monte Carlo in R^{d_0+N} against the one-dimensional formula: 1960.9 (standard error 22.5) and 1930.5, 998.19 (1.98) and 998.31, 256.80 (0.75) and 257.82.

## 7. Imported facts and literature

**Imported facts**, all compared with the sources unless marked as textbook facts.
1. Connection formula C_n^{(μ)} = Σ_ℓ((λ+n−2ℓ)/λ)((μ)_{n−ℓ}/(λ+1)_{n−ℓ})((μ−λ)_ℓ/ℓ!)C_{n−2ℓ}^{(λ)}: Digital Library of Mathematical Functions, (18.18.16). Used with λ = 1/2, only for m = 2.
2. Siegel's integral ∫_{X>0}e^{−tr(TX)}(det X)^{a−(m+1)/2}dX = Γ_m(a)(det T)^{−a} for T > 0, a > (m−1)/2: loc. cit., (35.3.1), and (35.4.8) with κ = 0. Used for m ≥ 3 and for the Wishart laws in Lemma 3.3.
3. First fundamental theorem for O(m) in the tensor form, over R: Goodman–Wallach, Representations and Invariants of the Classical Groups (1998), Theorem 4.3.3 and Proposition 10.1.3, in the form of Theorem 5 of Tokcan–Gryak–Najarian–Derksen, arXiv:2005.12988 (I read the latter). Used for m ≥ 3 only.
4. Textbook facts: the Funk–Hecke formula; uniqueness of invariant Radon measures on homogeneous spaces (Lemma 4.1); the theorem of Bochner–Schwartz, the Fourier transform of |x|^{−δ} and the Chu–Vandermonde formula (Section 3.7 only).

Lemma 4.1 also follows from the linear Blaschke–Petkantschin formula (Schneider–Weil, Stochastic and Integral Geometry, Theorem 7.2.1, as quoted in arXiv:1711.06578, (23)), applied to pairs of points in R^{d′} and in L.

**Literature.** I found no source that contains R1–R4 or implies them.
- *R1.* The duality between proofs of bounded degree and "pseudo-correlation functions" is well known in other settings: moment hierarchies for packing problems (de Laat–Vallentin, arXiv:1311.3789; the translation invariant correlation measures of order 2t in Cohn–Salmon, arXiv:2108.10936, Definition 6.15) and realizability of correlation functions (Kuna–Lebowitz–Speer, Ann. Appl. Probab. 21 (2011), 1253–1281, Theorem 3.2). The conditions (G), (S′) and the measures here are different.
- *R2.* For n = 2m the kernel |α∧β|^{−δ} is the kernel of the Sin^λ-transform of Ólafsson–Pasquale, Adv. Math. 229 (2012), 267–293 (arXiv:1103.4557); their Theorem 6.4 gives all eigenvalues. The quotient of the eigenvalue for (2,…,2) and the one for constants is ∏_{i<m}((δ−i)/(2m−δ−i)) there, and Lemma 3.3 gives the same number for n = 2m. The set {1,2,…}∪[m−1,∞) in Lemma 3.1 is the Gindikin–Wallach set for a = δ/2.
- *Meaning of R2.* For s ∈ (d−1,d) Jaye–Nazarov–Reguera–Tolsa (Mem. Amer. Math. Soc. 266 (2020), no. 1293, arXiv:1602.02821, Theorem 1.1) prove that boundedness of the s-Riesz transform in L²(μ) implies the bound for the Wolff energy; for s ∈ (1,d−1)∖ℤ this is open in that paper. So for s ∉ ℤ the statement of R2 is not explained by known counterexamples.
- *R4.* p_s ≥ 0 for 0 < s < 1, and p_s changes sign for s > 1: Farag, Publ. Mat. 43 (1999), 251–260, Theorem 2 (integers s ≥ 2), Prat, Int. Math. Res. Not. 2004, no. 19, 937–981, Section 4, and Mateu–Prat–Verdera, arXiv:math/0411441, Section 2.1. I found neither the identity J(p_s) = 0 nor a decomposition result of the kind of R4.

**Course of the work.** The complete proofs of R1–R4 were saved at 06:16 PT; the searches began at 06:20 PT. Section 3.7 contained at first only the case k = 4, d = 3; Proposition 3.2 and Lemma 3.3 were found and added between 06:25 and 06:45 PT, after I had seen Theorem 6.4 of Ólafsson–Pasquale; their proofs do not use it.

**Disclosure.** No web result that I opened or saw came from an older copy of this repository. At 06:22 PT I searched for the words "Funk–Hecke" in a local folder of saved outputs that is shared with other workers on this machine; the search displayed two truncated lines (at most 200 characters each) of a file which is apparently a text of this project. One line says that certain theorems need only textbook facts; the other gives the size of the largest and the smallest side of a triangle in logarithmic coordinates and the type of the singularity on R×S^{d−1}. I did not open the file and stopped searching that folder. The proof of R4 had been saved before; nothing in this report was changed because of these lines.

## 8. What is taken for granted

As the statements allow: the existence of functions Φ as in R3 for the pairs (31,91), (61,97), (101,202), and the uniqueness property (s,d) in R4 (ii). I did not check either of them. Everything else is proved above, with the imported facts of Section 7.
