Curated by Paata Ivanisvili

# N010 — blind reconstruction A (level 1: statements only, so far)

22 December 2026, PT. Work began 05:38. Only `blind_statements_A.md` (md5 78b63279ae86365cc5e15ed94c16bc1f) was read. This is the first version (06:20 PT). It contains complete proofs of the easier statements and the exact list of what is missing.

## 0. Verdicts (first version)

| Statement | Verdict | Remark |
|---|---|---|
| S1 | **VALID**, complete proof (Section 1) | inner–outer factorization and the scalar Carleson theorem |
| S2 | not reconstructed yet | reduction to finite families in Section 4 |
| S3 | not reconstructed yet | |
| S4 (a) | **VALID**, complete proof (Section 2), with C = 5 | |
| S4 (b) | follows from S3 with N = 1 and ε/2 (Section 2) | |
| S5 | follows from S2 with ε/2 (Section 3) | |
| S6 (a) | **VALID**, complete proof (Section 5) | |
| S6 (b) | not reconstructed yet | |
| S6 (c), (d) | follow from (a) and (b) (Section 5) | |
| S7, c·Int ≤ A ≤ C | **VALID**, complete proof (Section 6) | |
| S7, C ≤ C log(d+1)·A | not reconstructed yet | |
| S8, S9, S10 | not reconstructed yet | S8 implies the sharpness in S7 if log log \|Z\| ≤ d^{1−ε} − 2, Section 6 |

## Conventions

⟨·,·⟩ is linear in the first argument. For z ∈ 𝔻 let k_z(ζ) = (1−z̄ζ)^{-1}; so ⟨f, k_z v⟩_{H²(ℂ^d)} = ⟨f(z), v⟩ and ‖k_z v‖² = |v|²/(1−|z|²). For an arc I with centre ζ_I let z_I = (1−|I|)ζ_I. All arcs have length measured by m, so |I| ≤ 1.

(dμ f,f) is defined on compact subsets K of 𝔻 by approximating a continuous f : K → H uniformly by simple functions with values in finite-dimensional subspaces; for f ≥ 0 scalar and F continuous, (dμ hF, hF) = |h|²(dμ F,F) on K, hence on 𝔻 by monotone convergence. If dim H = ∞, "countably additive" is understood weakly, so (μ(·)x,x) is a finite positive measure for every x, and ‖(μ(E)x,x)‖ ≤ ‖μ(𝔻)‖‖x‖².

## 1. S1

**Upper bound.** Let F : 𝔻 → H be analytic with ‖F(z)‖ ≤ 1, and let I be an arc. Let k = (1−|z_I|²)^{1/2} k_{z_I}, so ‖k‖_{H²} = 1 (if |I| = 1, then z_I = 0 and k = 1). For z = ρe^{iφ} ∈ Q_I and ζ_I = e^{iφ₀} we have |φ−φ₀| ≤ π|I| and ρ ≥ 1−|I|, so
|1 − z̄_I z| ≤ (1 − (1−|I|)²) + |φ−φ₀| ≤ 2|I| + π|I| ≤ 6|I|, and 1−|z_I|² = |I|(2−|I|) ≥ |I|.
Hence |k(z)|² ≥ 1/(36|I|) on Q_I. The function kF is in H²(H) and ‖kF‖ ≤ ‖k‖ = 1 (on 𝕋 we have ‖F‖ ≤ 1 a.e.). So
∫_{Q_I}(dμ F,F) ≤ 36|I| ∫_𝔻 |k|²(dμ F,F) = 36|I| ∫(dμ kF, kF) ≤ 36|I| C(μ).
This holds for every F with ‖F‖_∞ ≤ 1, in particular for those with ‖F‖ = 1 a.e. on 𝕋.

**Lower bound.** Let f ∈ H²(H), ‖f‖ = 1, f ≢ 0. For a unit vector e with ⟨f,e⟩ ≢ 0, log|⟨f,e⟩| ∈ L¹(𝕋), so log‖f‖ ∈ L¹(𝕋) (log‖f‖ ≥ log|⟨f,e⟩| and log⁺‖f‖ ≤ ‖f‖). Let h be the scalar outer function with |h| = ‖f‖ a.e. on 𝕋; then ‖h‖_{H²} = 1. For every unit e and z ∈ 𝔻, log|⟨f(z),e⟩| ≤ P[log|⟨f,e⟩|](z) ≤ P[log‖f‖](z) = log|h(z)|. Taking the supremum over e gives ‖f(z)‖ ≤ |h(z)|. So F = f/h is analytic (h has no zeros), ‖F(z)‖ ≤ 1 for all z, and ‖F(ζ)‖ = ‖f(ζ)‖/|h(ζ)| = 1 a.e. on 𝕋 (radial limits of f ∈ H²(H) exist a.e. in norm). Let ν = (dμ F,F), a finite positive measure (ν(𝔻) ≤ ‖μ(𝔻)‖). By the scalar Carleson embedding theorem
∫(dμ f,f) = ∫|h|² dν ≤ C sup_I ν(Q_I)/|I| · ‖h‖²_{H²} = C sup_I |I|^{-1}∫_{Q_I}(dμ F,F).
Taking the supremum over f, C(μ) ≤ C sup_F sup_I |I|^{-1}∫_{Q_I}(dμ F,F), where F ranges over functions with ‖F(z)‖ ≤ 1 and ‖F‖ = 1 a.e. on 𝕋. This proves both forms.

**The form with Φ.** For Φ analytic with values in the contractions and a unit x, F = Φx is analytic with ‖F(z)‖ ≤ 1, and Int(Φ^*μΦ) = sup_I sup_{|x|=1} |I|^{-1}∫_{Q_I}(dμ Φx,Φx). Conversely every F with ‖F(z)‖ ≤ 1 is Φe for Φ(z)y = ⟨y,e⟩F(z), a contraction. So the two suprema coincide. **S1 is VALID.**

Remark. This gives a sanity check of S2: S1 says that inner functions F suffice as test functions; S4 (b) says that inner functions of low McMillan degree do not.

## 2. S4

**(a).** Let r = 1−e^{−d}, f = Σa_nz^n, Σ|a_n|² ≤ 1, a_n ∈ ℂ^d. For |z| ≤ r and M ≥ 0
|Σ_{n>M}a_nz^n| ≤ r^{M+1}(1−r)^{−1/2} = e^{d/2}r^{M+1} ≤ e^{d/2}exp(−(M+1)e^{−d}).
Let M = ⌈e^d(d/2+log 4d)⌉; then the tail is at most 1/(4d), and M+1 ≤ 2de^d for d ≥ 2. For polynomials p = Σ_{n≤M}a_nz^n and q = Σ_{n≤M}b_nz^n we have sup_{|z|≤r}|p−q| ≤ (M+1)^{1/2}‖a−b‖. The unit ball of ℂ^{d(M+1)} = ℝ^D, D = 2d(M+1), has a ρ-net of at most (1+2/ρ)^D points inside it, ρ = (4d(M+1)^{1/2})^{−1}. So the unit ball of H²(ℂ^d) is contained in the union of (1+8d(M+1)^{1/2})^{2d(M+1)} balls of radius 1/(2d) with polynomial centres. The logarithm of this number is at most 4d²e^d·log(1+12d^{3/2}e^{d/2}) ≤ 4d²e^d·3d = 12d³e^d ≤ exp(5d) for d ≥ 2. **S4 (a) is VALID** (with C = 5).

**(b), from S3.** Let k ≤ exp(d^{1−ε}) and r = 1−e^{−d}. Products of contractions satisfy ‖ΠA_i−ΠA_i'‖ ≤ Σ‖A_i−A_i'‖, so it is enough to approximate each factor on |z| ≤ r with error at most 1/(2dk).
- *Rational inner functions of McMillan degree j ≤ k* are, by the theorem of Potapov, Θ = UΠ_{i≤j}(I−P_i+b_{a_i}P_i) with U unitary, P_i = v_iv_i^* of rank one and b_a(z) = (z−a)/(1−āz), a ∈ 𝔻. We have ‖vv^*−v'v'^*‖ ≤ 2|v−v'|. If 1−|a| ≤ δ, then |b_a(z)+a| = |z|(1−|a|²)/|1−āz| ≤ 2δe^d for |z| ≤ r; so for δ = e^{−d}/(16dk) the factor is within 1/(8dk) of the constant I−P−aP. For |a| ≤ 1−δ the function a ↦ b_a(z) has Lipschitz constant ≤ 3δ^{−2} for |z| ≤ r (the derivatives in a and ā are at most δ^{−1} and 2δ^{−2}). So each factor has a net of at most exp(C(d log(dk)+d)) elements with error ≤ 1/(2dk), U has a net of (Cd)^{2d²} elements, x one of (Cd)^{2d}. The logarithm of the number of products (all j ≤ k) is at most Ck(d log(dk)+d)+Cd²log d ≤ exp(d^{1−ε/2}) for d ≥ d₀(ε).
- *Products z^{N_1}⋯z^{N_k}x.* z^N = Σ_n z^nE_n with the spectral projections E_n. On |z| ≤ r we have |z^n| ≤ exp(−ne^{−d}) ≤ 1/(16dk) for n > M' = ⌈e^d log(16dk)⌉. So z^N is within 1/(16dk) of VD(z)V^*, V unitary, D(z) = diag(z^{l(1)},…,z^{l(d)}), l(i) ∈ {0,…,M'}∪{∞}, z^∞ = 0. Since ‖VDV^*−V'DV'^*‖ ≤ 2‖V−V'‖ for contractions D, one factor has a net of (Cdk)^{2d²}(M'+2)^d elements with error ≤ 1/(8dk). The logarithm for all k factors and x is at most Ck d²(log(dk)+d) ≤ exp(d^{1−ε/2}) for d ≥ d₀(ε).
In both cases the family 𝓕, as a set of contraction-valued functions ℂ → ℂ^d, satisfies the hypothesis of S3 with N = 1 and ε/2 in place of ε. The conclusion of S3 for N = 1 is exactly ∫|h|²(dμ F,F) ≤ ‖h‖² for F ∈ 𝓕, h ∈ H², and C(μ) ≥ c_{ε/2}(log d/log 2)². **S4 (b) follows from S3.**

## 3. S5, from S2

Let ε be as in S5. For i with d_i large, add to P_{H_i}T the constant functions x, x ∈ H_i, |x| ≤ 1. They are covered by (1+2d_i)^{2d_i} balls of radius 1/d_i, so the enlarged set T_i satisfies the hypothesis of S2 with ε/2 if d_i ≥ d₀(ε). S2 gives μ_i on H_i with ∫(dμ_i g,g) ≤ 1 for g ∈ T_i and C(μ_i) ≥ c log²d_i. The constants give ‖μ_i(𝔻)‖ ≤ 1. Choose i_1 < i_2 < ⋯ with c log²d_{i_k} ≥ 4^k and let μ = Σ_k2^{−k}μ_{i_k}, where μ_{i_k} acts on H_{i_k} and is zero on its complement. Since the H_i are orthogonal, ‖μ(E)‖ = sup_k2^{−k}‖μ_{i_k}(E)‖ ≤ 1/2, and (μ(·)x,x) = Σ_k2^{−k}(μ_{i_k}(·)P_{i_k}x,P_{i_k}x) is countably additive. For f ∈ T, ∫(dμ f,f) = Σ_k2^{−k}∫(dμ_{i_k}P_{i_k}f,P_{i_k}f) ≤ 1, and C(μ) ≥ 2^{−k}C(μ_{i_k}) ≥ 2^k for all k. So C(μ) = ∞. **S5 follows from S2.**

## 4. S2: reduction to finite families

Let r = 1−e^{−d}, let μ be supported in {|z| ≤ r}, and let T be covered by N balls of radius 1/d in the metric sup_{|z|≤r}|f−g|. In every ball that meets T choose a point of T. For f ∈ T there is a chosen g with |f−g| ≤ 2/d on {|z| ≤ r}. Since (Ah,h) ≤ tr(A)|h|² for A ≥ 0,
(∫(dμ f,f))^{1/2} ≤ (∫(dμ g,g))^{1/2} + (2/d)(tr μ(𝔻))^{1/2} ≤ (∫(dμ g,g))^{1/2} + 2(Int(μ)/d)^{1/2},
because tr μ(𝔻) ≤ d‖μ(𝔻)‖ ≤ d·Int(μ) (Q_𝕋 = 𝔻). So it is enough to find, for every set T₀ of at most exp(exp(d^{1−ε})) functions in the unit ball of L²(𝕋;ℂ^d), a measure μ as in S2 with Int(μ) ≤ 1, ∫(dμ g,g) ≤ 1/4 for g ∈ T₀ and C(μ) ≥ c_ε log²d (for d large; for small d a constant works). *Missing: the construction of μ.*

## 5. S6

**(a).** Fix the orthonormal basis that defines μ̄. For f ∈ H²(H) let f^♮(z) = conjugate of f(z̄), coordinatewise. If f = Σa_nz^n, then f^♮ = Σā_nz^n, so f ↦ f^♮ is a conjugate-linear isometry of H²(H) onto itself. For A ≥ 0 and u ∈ H, (Aū,ū) is the complex conjugate of (Āu,u), and both are real; so (Aū,ū) = (Āu,u). Hence
∫(dμ^∨ f,f) = ∫(dμ(w) f(w̄), f(w̄)) = ∫(dμ̄ f^♮, f^♮),
and the suprema over the unit ball agree. **S6 (a) is VALID.**

**(c), from (a) and (b).** Let μ₀ be the measure of (b): C(μ̄₀) ≤ C₀ and C(μ₀) ≥ c₀log²d. If S(μ̄) = S(μ), then c₀log²d ≤ C(μ₀) ≤ L·S(μ₀) = L·S(μ̄₀) ≤ L·C(μ̄₀) ≤ LC₀. If S(μ^∨) = S(μ), then S(μ₀) = S(μ₀^∨) ≤ C(μ₀^∨) = C(μ̄₀) ≤ C₀ by (a), with the same conclusion.

**(d), from (a) and (b).** Let d_k = 2^{2^k}, let μ_k be the measure of (b) for d_k, and let μ = ⊕_kμ_k on ⊕_kℂ^{d_k}; μ̄ is formed with the union of the bases. Then ‖μ(E)‖ ≤ sup_k‖μ_k(𝔻)‖ ≤ sup_kInt(μ̄_k) ≤ C·sup_kC(μ̄_k) ≤ CC₀ (Int(μ̄) = Int(μ)), and μ is weakly countably additive. For f = ⊕f_k, ∫(dμ̄ f,f) = Σ_k∫(dμ̄_kf_k,f_k) ≤ C₀‖f‖², so C(μ̄) ≤ C₀. And C(μ) ≥ C(μ_k) ≥ c₀log²d_k → ∞. C(μ^∨) = C(μ̄) by (a).
*Missing: (b).*

## 6. S7

J_μ^* is the adjoint of J_μ: ⟨J_μf,g⟩_{L²(μ)} = ∫⟨f(z),μ(dz)g(z)⟩ = ⟨f,∫k_z μ(dz)g(z)⟩_{H²}. So ‖J_μ^*‖² = ‖J_μ‖² = C(μ), and
‖J_μ^*(1_{Q_I}x)‖² ≤ C(μ)‖1_{Q_I}x‖²_{L²(μ)} = C(μ)(μ(Q_I)x,x), that is, A(μ) ≤ C(μ).
**c·Int ≤ A.** Let |x| = 1, h = k_{z_I}x. Then ⟨h,J_μ^*(1_{Q_I}x)⟩ = ⟨J_μh,1_{Q_I}x⟩_{L²(μ)} = ∫_{Q_I}k_{z_I}(z)(dμ(z)x,x), and (dμ x,x) ≥ 0. For z ∈ Q_I, Re(1−z̄_Iz) ≥ |I| and |1−z̄_Iz| ≤ 6|I| (Section 1); so Re k_{z_I}(z) = Re(1−z̄_Iz)/|1−z̄_Iz|² ≥ 1/(36|I|). Hence (μ(Q_I)x,x)/(36|I|) ≤ ‖h‖‖J_μ^*(1_{Q_I}x)‖ ≤ |I|^{−1/2}(A(μ)(μ(Q_I)x,x))^{1/2}, that is, (μ(Q_I)x,x) ≤ 36²|I|A(μ). So Int(μ) ≤ 1296·A(μ).
*Missing: C(μ) ≤ C log(d+1)·A(μ).*

**S8 gives the sharpness.** Let Z = Z(d,ε) be the set of S8 and n = |Z|. When I runs through all arcs, Q_I∩Z changes only when an end point of I passes the argument of a point of Z or |I| passes 1−|z|, z ∈ Z. So there are at most C(n+1)³ sets Q_I∩Z. For g = 1_{Q_I∩Z}x, |x| = 1, choose y from a net of the unit sphere of ℂ^d and c ∈ ℂ with |x−cy| ≤ |cy|/d; the net has (Cd)^{2d} elements. So the family {1_{Q_I∩Z}x} satisfies the hypothesis on 𝒢 if C(n+1)³(Cd)^{2d} ≤ exp(exp(d^{1−ε})), for example if n ≤ exp(exp(d^{1−ε})/4) and d ≥ d₀(ε). The measure of S8 (with T = ∅) then has A(μ) ≤ 1 and C(μ) ≥ c_εlog d. (S8 does not state a bound for |Z|; this is needed here.)
