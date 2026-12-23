Curated by Paata Ivanisvili

# Blind reconstruction of the statements in blind_statements_A.md (laguerre-gaps, part A)

## 0. Sources, times, level

- Statements: `blind_statements_A.md`, md5 2eff1e6574fe85b328155c0866221392. Rules: RULES_BLIND2.md.
- Start 13:33 PT, 22 December 2026. At 14:03 PT, after 30 minutes, I had complete proofs of the implications
  Statement 2 ⟹ Statement 1 ⟹ Statement 1′ ⟹ Statement 3 (Sections 2–5) and no complete proof of Statement 2.
  At 14:03 PT I opened `blind_hints_A.md` (md5 d54bc02fbe21a5d94a232bebd8b505a5). **The level is therefore 2.**
  Section 6 (proof of Statement 2) follows the plan of the hints: function N, closed formula, real axis, upper half plane.
  All details and proofs in Section 6 are mine.
- Not opened: constructor_A.md, SKETCH.md, audit files and code of this folder. The folder was not listed.
- Corollary 5.1 of `targets/semi-one-sided-5/constructor_A2.md` is not used and was not opened. Section 5 proves what is needed directly.
- Disclosure: earlier I did a blind check of `targets/semi-one-sided-5` (my report blind_reconstruction_A2.md there) and editorial work
  on the paper on semi-one-sided problems. In that report the inequality |q_i(a)| ≤ 1 occurs as a hypothesis, without proof, and the differential equation
  (5.2) is of the kind used there. I had not seen Statements 1, 2, 3 or a proof of 1′ before.

## 1. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| 1 (with the strict part) | VALID | implication from Statement 2 at level 1, Statement 2 at level 2 |
| 1′ | VALID | same |
| 2 (with the strict part) | VALID | level 2 |
| 3 (with the case of equality) | VALID | implication from Statement 1 at level 1, rest level 2 |

No correction of the statements is needed.

## 2. Notation and elementary facts

Let a ≥ 0. Define φ_q, δ_q by exp(az/(1−z)) = Σφ_q z^q and exp(−az/(1−z)) = Σδ_q z^q, and φ_q = δ_q = 0 for q < 0. Then φ_0 = δ_0 = 1,
and φ_q > 0 for all q ≥ 0 if a > 0. From Σ_k L_k(s)z^k = (1−z)^{−1}exp(−sz/(1−z)) one gets

(2.1) L_k(s) = Σ_{m≤k} δ_{k−m}L_m(s−a), L_k(s) = Σ_{m≤k} φ_{k−m}L_m(s+a).

Put e_k = L_k(−a) and l_k = L_k(a). Since L_m(0) = 1, (2.1) gives

(2.2) e_k = φ_0+…+φ_k ≥ 1, l_k = δ_0+…+δ_k.

The functions L_m(s−a) are orthonormal for ⟨·,·⟩_a, and the functions L_m(s+a) are orthonormal for ∫_{−a}^∞ fg e^{−(s+a)}ds. Hence

(2.3) G_ij := ⟨L_i,L_j⟩_a = Σ_m δ_{i−m}δ_{j−m}, H_ij := ∫_{−a}^∞ L_iL_j e^{−(s+a)}ds = Σ_m φ_{i−m}φ_{j−m},

(2.4) H_{0j} = φ_j, H_{i+1,j+1} = H_ij + φ_{i+1}φ_{j+1}.

Fix k ≥ 1 and use the index set {0,…,k}. The lower triangular matrices A = (δ_{i−m}) and B = (φ_{i−m}) are inverse to each other,
G = AA^T, and l = A𝟏 with 𝟏 = (1,…,1)^T. So G^{−1} = B^TB and G^{−1}l = B^T𝟏, that is

(2.5) (G^{−1})_{ij} = H_{k−i,k−j}, (G^{−1}l)_i = e_{k−i}.

**The matrix of Statement 2.** Put P_ij = H_ij/(e_ie_j) and Δ_ij = P_ij − P_{i+1,j+1}. The difference of the right side and the left side of
Statement 2 is e^a Σ_{i,j≤n} c_ic_jΔ_ij. So Statement 2 says: (Δ_ij)_{i,j≤n} ≥ 0, and it is positive definite if a > 0.
For a = 0 we have H = identity and e_i = 1, so Δ = 0 and Statement 2 is an equality.

## 3. Statement 2 implies Statement 1

If a = 0, then r = L_k, r(0)² = 1 = ‖r‖_0². If k = 0, then r = L_0 = 1 and r(a)² = 1 = ‖r‖_a² (here J = ∅ = {0,…,k−1}).
Let a > 0 and k ≥ 1.

**Step 1 (a matrix inequality).** Let w = diag(w_0,…,w_k) be real with w_k = 0, and suppose that M := G+wG+Gw−ll^T ≥ 0. Write r = Σx_iL_i; so
x_k = 1 and x_i = 0 for i < k, i ∉ J. Then (Gx)_i = ⟨L_i,r⟩_a = 0 for i ∈ J, hence x^TwGx = Σ_i w_ix_i(Gx)_i = 0: for i ∈ J the last
factor is 0, for i < k, i ∉ J the factor x_i is 0, and w_k = 0. Therefore ‖r‖_a² − r(a)² = x^TGx − (l^Tx)² = x^TMx ≥ 0.

**Step 2 (passage to H).** Multiply M by G^{−1} from both sides and reverse the order of the indices (i → k−i). By (2.5) the result is

M̃ = H + w̃H + Hw̃ − ee^T, w̃_i = w_{k−i}, and the condition w_k = 0 becomes w̃_0 = 0.

**Step 3 (choice of w̃).** Take w̃_0 = 0 and w̃_j = e_{j−1}/φ_j for 1 ≤ j ≤ k. Then M̃_{00} = 1−1 = 0 and
M̃_{0j} = φ_j(1+e_{j−1}/φ_j) − e_j = φ_j+e_{j−1}−e_j = 0 for j ≥ 1. For i,j ≥ 1 insert H_ij = H_{i−1,j−1}+φ_iφ_j and e_i = e_{i−1}+φ_i:

M̃_ij = (H_{i−1,j−1}+φ_iφ_j)(1+w̃_i+w̃_j) − (e_{i−1}+φ_i)(e_{j−1}+φ_j) = H_{i−1,j−1}(1+w̃_i+w̃_j) − e_{i−1}e_{j−1},

because φ_iφ_j(w̃_i+w̃_j) = e_{i−1}φ_j+e_{j−1}φ_i. So M̃ = 0 ⊕ X with X_ij = H_ij(1+w_i′+w_j′) − e_ie_j, w_i′ = e_i/φ_{i+1}, 0 ≤ i,j ≤ k−1.

**Step 4 (X is the matrix of Statement 2).** We have e_{i+1}/e_i = 1+φ_{i+1}/e_i = (w_i′+1)/w_i′. Hence, by (2.4),

w_i′w_j′e_{i+1}e_{j+1}Δ_ij = H_ij(w_i′+1)(w_j′+1) − w_i′w_j′(H_ij+φ_{i+1}φ_{j+1}) = H_ij(1+w_i′+w_j′) − e_ie_j = X_ij.

So X = DΔD with a positive diagonal matrix D, on {0,…,k−1}. By Statement 2 with n = k−1, X is positive definite. Thus M ≥ 0, and
Step 1 gives r(a)² ≤ ‖r‖_a².

**Step 5 (strictness).** Suppose equality. Then x^TMx = 0 and M ≥ 0. Since M̃ = 0 ⊕ X with X positive definite, the kernel of M̃ is spanned by the first unit
vector, so (Gx)_i = 0 for all i < k. So r is orthogonal to L_0,…,L_{k−1}, and its coefficient at L_k is 1. Hence r(s) = L_k(s−a),
and L_k(s−a) = Σ_{j≤k}φ_{k−j}L_j(s) by (2.1). All these coefficients are positive, so J = {0,…,k−1}. ∎

(For J = {0,…,k−1} indeed r(s) = L_k(s−a), r(a) = 1 = ‖r‖_a, an equality.)

## 4. Statement 1 implies Statement 1′

q_0 = 1 because ‖1‖_a = 1. For i ≥ 1, q_i = ±r/‖r‖_a where r is the function of Statement 1 with k = k_i and J = {0,k_1,…,k_{i−1}}.
So |q_i(a)| ≤ 1. By the strict part, if a > 0 and {0,k_1,…,k_{i−1}} ≠ {0,1,…,k_i−1}, then |q_i(a)| < 1. ∎

## 5. Statement 1 implies Statement 3

**Reduction.** Replacing v(z) by v(ζz) shows that the cost does not depend on ζ (the k-th coefficient and v_k are multiplied by numbers of modulus 1).
So let ζ = 1. Then μ̂(q) = M, and with a = 2M we have δ_μ(z) = exp(−2Mz/(1−z)) = Σδ_qz^q. Let D_k = (δ_{k−i})_{i≥0} ∈ ℓ². The conditions are
⟨v,D_0⟩ = v_0 = 1 and ⟨v,D_k⟩ = 0 for k ∈ K. The minimum of ‖v‖² under these linear conditions is the entry (0,0) of the inverse of the Gram
matrix of D_0,D_{k_1},…,D_{k_n} (K = {k_1<…<k_n}, k_0 := 0; the vectors are linearly independent). By (2.3), ⟨D_k,D_l⟩ = ⟨L_k,L_l⟩_a. Let q_i = Σ_{j≤i}β_ijL_{k_j} be the
Gram–Schmidt functions of Statement 1′, β_ii > 0. The inverse Gram matrix is β^Tβ, so

(5.1) cost_μ(K)² = Σ_{i=0}^n α_i(a)², where α_i = β_{i0} is the coefficient of L_0 in q_i, α_0 = 1.

**Differential equation.** For fixed polynomials, (d/da)⟨f,g⟩_a = ⟨f,g⟩_a − f(a)g(a). Let Γ be the Gram matrix of L_{k_0},…,L_{k_n}; βΓβ^T = I. Write
β′ = Cβ with C lower triangular. Differentiation gives C+C^T+I−qq^T = 0 with q = (q_i(a))_i. So C_ii = (q_i²−1)/2 and C_ij = q_iq_j for j < i:

(5.2) α_i′ = ½(q_i²−1)α_i + Σ_{j<i} q_iq_jα_j, α_i(0) = 0 for i ≥ 1 (for a = 0 we have q_i = L_{k_i}).

The coefficients E_i(a) of exp(az/(1−z)) satisfy E_i′ = Σ_{j<i}E_j, E_0 = 1, E_i(0) = 0 for i ≥ 1. By Statement 1′, |q_i| ≤ 1. By induction on i,

(5.3) |α_i(a)| ≤ ∫_0^a exp(½∫_b^a(q_i²−1)) Σ_{j<i}|q_iq_j||α_j| db ≤ ∫_0^a Σ_{j<i}E_j(b)db = E_i(a).

With (5.1) and a = 2M this is cost_μ(K)² ≤ Σ_{q≤n}E_q².

**Equality.** Let M > 0 and K ≠ {1,…,n}. Let i be the first index with k_i ≠ i; then k_i > i and {0,k_1,…,k_{i−1}} = {0,…,i−1} ≠ {0,…,k_i−1}. By
Section 4, |q_i(b)| < 1 for all b ∈ (0,a], where q_i(b) stands for the value at the point b of the function q_i formed with ⟨·,·⟩_b. The term j = 0 in (5.3) is |q_i(b)|·1·1 < 1 = E_0(b). So |α_i(a)| < E_i(a), and
cost_μ(K)² < ΣE_q². For K = {1,…,n}: q_i(s) = L_i(s−a), q_i(a) = 1, (5.2) becomes the equation of E_i, and equality holds. (For M = 0 both sides are 1 for every K.) ∎

## 6. Proof of Statement 2

Let a > 0. We show that Δ is positive definite. In this section z is the index variable, t ∈ (0,a] is the space variable, and ′ = d/dt. The
integer index m corresponds to z = m+1.

### 6.1 Divided differences

For 0 ≤ i ≠ j, (se^{−s}L_i′(s))′ = −ie^{−s}L_i gives (i−j)∫_{−a}^∞L_iL_je^{−s}ds = −[se^{−s}(L_i′L_j−L_iL_j′)]_{−a}^∞. With e_i(a) = L_i(−a) and
g_i := a(d/da)log e_i(a) this reads

(6.1) P_ij = (g_i−g_j)/(i−j) (i ≠ j), P_mm = e^{−a}(1+∫_0^a e^τL_m(−τ)²dτ)/e_m²,

the second formula since ∫_{−a}^∞L_m²e^{−s}ds = 1+∫_0^aL_m(−τ)²e^τdτ. Hence for i ≠ j

(6.2) Δ_ij = [(g_i−g_{i+1})−(g_j−g_{j+1})]/(i−j), Δ_mm = P_mm−P_{m+1,m+1}.

### 6.2 Two solutions

Consider the equation

(E_z) ty″+(1+t)y′−(z−1)y = 0, equivalently (te^ty′)′ = (z−1)e^ty, t > 0, z ∈ ℂ.

Let Λ(z;t) = Σ_j (1−z)_j(−t)^j/(j!)² be the solution with Λ(z;0) = 1; Λ(m+1;t) = L_m(−t). Let V(z;t) be the Frobenius solution
V = −Λ log t+Σ_{j≥1}b_j(z)t^j, b_j polynomials in z. Λ and V are entire in z. Let ψ = Γ′/Γ, γ = Euler's constant, and

(6.3) U(z;t) = V(z;t)+c(z)Λ(z;t), c(z) = iπ−2γ−ψ(1−z).

As t → 0, U = −log t+c(z)+O(t|log t|), tU′ = −1+O(t|log t|). As a function of z, U has simple poles at z = 1,2,3,…, and no other poles; near z = m+1

(6.4) c(z) = −1/(z−m−1)+O(1).

From (te^t(ΛU′−Λ′U))′ = 0 and the behaviour at 0:

(6.5) te^t(ΛU′−Λ′U) = −1.

### 6.3 Shift of the index

**Lemma 1.** Let z ∉ {0,1,2,…}. Write U = U(z;t), U_+ = U(z+1;t), Λ, Λ_+ similarly, and D = U_+−U. Then
(i) zU_+ = (z+t)U+tU′, zΛ_+ = (z+t)Λ+tΛ′; (ii) tU_+′ = zD and tU′ = zD−tU; (iii) D′ = U; (iv) z(ΛU_+−Λ_+U) = −e^{−t}; (v) D → −1/z as t → 0.

*Proof.* Let y solve (E_z) and R = (z+t)y+ty′. Then R′ = y+(z+t)y′+y′+[(z−1)y−(1+t)y′] = z(y+y′), so tR′ = z(ty+R−(z+t)y) = z(R−zy), and
(tR′)′ = z(z(y+y′)−zy′) = z²y. So (tR′)′+tR′−zR = z²y+z(R−zy)−zR = 0, that is, R solves (E_{z+1}). For y = Λ: R → z as t → 0 and R is bounded, so R = zΛ_+.
For y = U: R = z(−log t+c(z))−1+o(1), and c(z+1) = c(z)−1/z because ψ(−z) = ψ(1−z)+1/z. A solution of (E_{z+1}) is determined by the coefficients of log t and 1 in
its expansion at 0. So R = zU_+. This is (i). Then zU_+′ = R′ = z(U+U′) gives D′ = U, and zU_+′t = tR′ = z(R−zU) = z·zD gives tU_+′ = zD; (i) is also
tU′ = zD−tU. (iv): by (i) and (6.5), z(ΛU_+−Λ_+U) = t(ΛU′−Λ′U) = −e^{−t}. (v): D → c(z+1)−c(z) = −1/z. ∎

### 6.4 The function N

For t = a put W(z) = (aU′(z;a)+Λ(z;a))/U(z;a) and N(z) = W(z)−W(z+1).

**Lemma 2.** N(z) = −∫_0^a e^tU(z;t)U(z+1;t)dt / (e^aU(z;a)U(z+1;a)), if z ∉ {0,1,2,…} and U(z;a)U(z+1;a) ≠ 0.

*Proof.* By Lemma 1 (i), (ii), aU′/U = zU_+/U−z−a and aU_+′/U_+ = z−zU/U_+. With (iv), at t = a,

N·UU_+ = z(U_+²+U²−2UU_+)−aUU_++(ΛU_+−Λ_+U) = zD²−aUU_+−e^{−a}/z.

So e^aUU_+N = Q(a) with Q(t) = e^t(zD²−tUU_+)−1/z. By (ii), (iii),
Q′ = e^t[zD²−tUU_++2zDU−UU_+−(zD−tU)U_+−zDU] = e^t[zD(D+U−U_+)−UU_+] = −e^tUU_+, and Q(0+) = z·z^{−2}−1/z = 0 by (v). ∎

**Lemma 3 (interpolation).** W is analytic near z = m+1 (m = 0,1,2,…), W(m+1) = g_m and W′(m+1) = P_mm−1. Hence N(m+1) = g_m−g_{m+1} and
N′(m+1) = P_mm−P_{m+1,m+1}, and by (6.2)

(6.6) Δ_ij = (N(i+1)−N(j+1))/(i−j) for i ≠ j, Δ_mm = N′(m+1).

*Proof.* Put x = z−m−1. By (6.4), xc(z) = −1+c_0x+O(x²), so −xU(z;t) = Λ(z;t)−xY(t)+O(x²) with Y = V(m+1;·)+c_0Λ(m+1;·), a solution of (E_{m+1}); the
same holds for the t-derivatives. Λ(m+1;a) = e_m ≥ 1. So, at t = a, with Λ = Λ(z;a),

W = [aΛ′−x aY′−xΛ+O(x²)]/[Λ−xY+O(x²)] = aΛ′/Λ+x[−1+a(Λ′Y−ΛY′)/Λ²]+O(x²).

By (6.5) (which holds for Y as well) a(Λ′Y−ΛY′) = e^{−a}. The value at x = 0 is aΛ′/Λ = g_m. Differentiating (te^tΛ′)′ = (z−1)e^tΛ in z one gets
(te^t(Λ_z′Λ−Λ′Λ_z))′ = e^tΛ², so ∂_z(aΛ′/Λ) = e^{−a}∫_0^ae^τΛ²dτ/Λ². Altogether W′(m+1) = −1+e^{−a}(1+∫_0^ae^τL_m(−τ)²dτ)/e_m² = P_mm−1 by (6.1). ∎

### 6.5 The closed upper half plane

**Lemma 4.** (i) If Im z ≥ 0, z ∉ {1,2,…}, then U(z;t) ≠ 0 for all t > 0. (ii) If Im z > 0, then f_1(z) := aU′(z;a)/U(z;a) and f_2(z) := −Λ(z;a)/U(z;a) have
positive imaginary parts. (iii) N is analytic in a neighbourhood of the closed upper half plane.

*Proof.* Let y = Im z ≥ 0. From (E_z), (te^tIm(U′Ū))′ = y e^t|U|². As t → 0, te^tU′Ū = −Ū+o(1) and Im U → Im c(z) = π−Im ψ(1−z). So

(6.7) te^tIm(U′Ū) = π−Im ψ(1−z)+y∫_0^te^τ|U|²dτ ≥ π,

since ψ(w) = −γ+Σ_{j≥0}(1/(j+1)−1/(j+w)) has Im ψ(w) ≤ 0 for Im w ≤ 0. This proves (i) and the claim on f_1 (Im(U′/U) = Im(U′Ū)/|U|²).
For f_2 let Im z > 0. In the same way te^tIm(Λ′Λ̄) = y∫_0^te^τ|Λ|²dτ > 0, so Λ(z;a) ≠ 0. Let Y(t) = U(z;t)−κΛ(z;t), κ = U(z;a)/Λ(z;a). Then Y(a) = 0,
Y = −log t+c(z)−κ+o(1), and the same computation gives te^tIm(Y′Ȳ) = Im(c(z)−κ)+y∫_0^te^τ|Y|²dτ; at t = a this is
0 = Im(c(z)−κ)+y∫_0^ae^τ|Y|²dτ. So Im κ ≥ Im c(z) ≥ π > 0, and f_2 = −1/κ has positive imaginary part. (iii): W is analytic near every z with Im z ≥ 0, z ∉ {1,2,…}
by (i), and near 1,2,… by Lemma 3. ∎

### 6.6 Monotonicity in t for real index

**Lemma 5.** Let x be real, x ∉ {1,2,…}. Then S_x(t) := √t e^t|U(x;t)|² is strictly increasing on (0,∞), and S_x(0+) = 0.

S_x(0+) = 0 is clear from U = −log t+O(1). Λ and V are real for real x, and Im c(x) = π.

*Case A: x ≥ 1/2.* Let p = Re U and q = Im U = πΛ. The function E = e^{t/2}Λ satisfies (tE′)′ = (t/4+x−½)E, E(0) = 1; so E ≥ 1 and E′ ≥ 0. By (6.7) with
y = 0, t(pq′−p′q) = πe^{−t}; so t(pp′+qq′) = t(q′/q)(p²+q²)−πe^{−t}p/q. With q′/q = E′/E−½,

t^{1/2}e^{−t}S_x′ = (½+t)(p²+q²)+2t(pp′+qq′) = (p²+q²)(½+2tE′/E)−2πe^{−t}p/q.

Here |2p/q| ≤ (p²+q²)/q² and q² = π²e^{−t}E², so the last term is at most (p²+q²)/(πE²) ≤ (p²+q²)/π in modulus. So S_x′ > 0, because ½ > 1/π.

*Case B: x < 1.* We prove the integral formula of Nicholson type

(6.8) e^t|U(x;t)|² = 2∫_0^∞ e^{(2x−1)p}k(t,p)dp, k(t,p) = e^{t coth p}K_0(t/sinh p)/sinh p (x < 1, t > 0),

with the modified Bessel function K_0. It implies the lemma: since coth p−1/sinh p = tanh(p/2),

(6.9) √t k(t,p) = (sinh p)^{−1/2}e^{t tanh(p/2)}g(t/sinh p), g(y) = √y e^yK_0(y) = ∫_0^∞e^{−v}(v(2+v/y))^{−1/2}dv

(put v = y(cosh τ−1) in K_0(y) = ∫_0^∞e^{−y cosh τ}dτ). Both t-dependent factors increase with t, the first one strictly.

*Proof of (6.8). (1) Equation.* Let ∂ = t d/dt. Every solution y of (E_x) gives E = e^{t/2}y with ∂²E = RE, R = t²/4+(x−½)t. So the products of two such functions, and
P = e^t|U|², satisfy

(6.10) ∂³P = 4R∂P+2(∂R)P = (t²+(4x−2)t)∂P+(t²+(2x−1)t)P.

The three products of e^{t/2}Λ and e^{t/2}V are solutions with the behaviour 1+o(1), −log t+o(1), log²t+o(1) at 0. So they form a basis, and a solution of (6.10) is
determined by A,B,C in its expansion A log²t+B log t+C+o(1) at 0. For P = e^t|U|² this expansion is

(6.11) P = (log t+2γ+ψ(1−x))²+π²+o(1).

*(2) The right side of (6.8) solves (6.10).* Put S = sinh p, y = t/S, η = t coth p = y cosh p, K = K_0(y), K₁ = y∂_yK; then y∂_yK₁ = y²K. At fixed p, ∂ = y∂_y, and
Sk = e^ηK, S∂k = e^η(K₁+ηK), S∂²k = e^η[(y²+η+η²)K+2ηK₁],
S∂³k = e^η[(2y²+η+3ηy²+3η²+η³)K+(y²+3η+3η²)K₁].
At fixed t, ∂_pη = −y/S, ∂_pK = −(cosh p/S)K₁, ∂_pK₁ = −(cosh p/S)y²K, ∂_pS^{−1} = −(cosh p/S)S^{−1}. With T := 2∂k+k = S^{−1}e^η[(1+2η)K+2K₁] and t = yS this gives
S t∂_pT = −e^η[(η+2η²+3y²+4ηy²)K+(3η+2η²+2y²)K₁].
Since t² = η²−y², S t²(∂k+k) = e^η[(η²−y²)(1+η)K+(η²−y²)K₁]. Subtracting,

(6.12) ∂³k = t²(∂k+k)−∂_p(tT).

Bounds, locally uniformly in t > 0: k = S^{−1}e^{t tanh(p/2)}·e^yK_0(y). For p → 0, (y∂_y)^j[e^yK_0(y)] = O(y^{−1/2}), so ∂^jk = O(p^{−1/2}) for j ≤ 3. Moreover
T = 2t^{−1/2}∂(t^{1/2}k) = O(p^{1/2}) by (6.9), because t tanh(p/2) = O(p) and yg′(y) = O(1/y) = O(p). For p → ∞, ∂^jk = O(pe^{−p}). Since 2x−1 < 1, we may differentiate (6.8) under the
integral sign, and in the integration by parts of e^{(2x−1)p}∂_p(tT) the boundary terms vanish. So the right side P_2 of (6.8) satisfies
∂³P_2 = t²(∂P_2+P_2)+(2x−1)t(2∂P_2+P_2), which is (6.10).

*(3) Behaviour at 0.* As 0 ≤ t tanh(p/2) ≤ t, P_2 = (1+O(t))P_3 with P_3(t) = 2∫_0^∞e^{(2x−1)p}h(t/sinh p)dp/sinh p, h(y) = e^yK_0(y). For
0 < Re σ < min(½,2−2x) the Mellin transform ∫_0^∞t^{σ−1}P_3dt is 2·I_1(σ)I_2(σ) with

I_1 = ∫_0^∞e^{(2x−1)p}(sinh p)^{σ−1}dp = 2^{−σ}Γ(1−x−σ/2)Γ(σ)/Γ(1−x+σ/2) (put v = e^{−2p}),
I_2 = ∫_0^∞y^{σ−1}h(y)dy = Γ(σ)∫_0^∞(cosh τ−1)^{−σ}dτ = 2^{−σ}π^{−1/2}Γ(½−σ)Γ(σ)².

2I_1I_2 decays exponentially on vertical lines, and in −1 < Re σ < min(½,2−2x) its only pole is σ = 0. Mellin inversion and a shift of the line to Re σ = −½ give
P_3(t) = Res_{σ=0}(2I_1I_2t^{−σ})+O(t^{1/2}). With ψ(½) = −γ−2log 2, ψ′(½) = π²/2, ψ′(1) = π²/6,

2I_1I_2t^{−σ} = 2σ^{−3}exp(−σ(log t+2γ+ψ(1−x))+π²σ²/2+O(σ³)),

so the residue is (log t+2γ+ψ(1−x))²+π². This is (6.11). So both sides of (6.8) are the same solution of (6.10). ∎

### 6.7 The real axis

**Lemma 6.** Im N(x) > 0 for real x ∉ {0,1,2,…}; so Im N ≥ 0 on ℝ.

*Proof.* Let θ(t) be a continuous argument of U(x;t)U(x+1;t). By (6.7), (arg U)′ = πe^{−t}/(t|U|²) = π/(√t S_x). So θ′ = πt^{−1/2}(1/S_x+1/S_{x+1}) > 0. Put
F = (S_xS_{x+1})^{3/2}/(π(S_x+S_{x+1})). Then e^t|U(x;t)U(x+1;t)| = t^{−1/2}(S_xS_{x+1})^{1/2} = Fθ′. The function (αβ)^{3/2}/(α+β) is strictly increasing in α > 0 and in β > 0. So by Lemma 5
F is strictly increasing, and F(0+) = 0. By Lemma 2 and an integration by parts,

e^a|U(x;a)U(x+1;a)|·Im N(x) = ∫_0^aFθ′sin(θ(a)−θ(t))dt = ∫_0^aF′(t)(1−cos(θ(a)−θ(t)))dt > 0.

(d/dt cos(θ(a)−θ(t)) = θ′sin(θ(a)−θ(t)); the boundary terms of F·(cos(θ(a)−θ)−1) vanish.) The points 0,1,2,… follow by continuity (Lemma 4 (iii)). ∎

### 6.8 The upper half plane

**Lemma 7.** Im N ≥ 0 in the upper half plane.

*Proof.* N(z) = f_1(z)−f_1(z+1)−f_2(z)+f_2(z+1) with f_1,f_2 as in Lemma 4 (W = f_1−f_2). A function f with positive imaginary part in the upper half plane has the
representation f(z) = αz+β+∫_ℝ(1+sz)/(s−z)·dν(s) with α ≥ 0, β ∈ ℝ and a finite positive measure ν. Since (1+sz)/(s−z) = z+(1+z²)/(s−z),
(a) |f(z)| ≤ C(1+|z|²)/Im z; (b) f(z)/z → α and f(z+1)/z → α for z = Re^{iθ}, R → ∞, for each fixed θ ∈ (0,π) (dominated convergence: (1+sz)/((s−z)z) → 0 for each s, and it is
bounded by 1+(1+|z|²)/(|z|Im z)). Therefore

(6.13) |N(z)| ≤ C(1+|z|²)/Im z, N(Re^{iθ})/R → 0 for each θ ∈ (0,π).

v = −Im N is harmonic in the upper half plane and continuous up to ℝ, with v ≤ 0 on ℝ. Fix z_0 with Im z_0 > 0 and let R > 2|z_0|. The Poisson formula in the half disc
{|z| < R, Im z > 0} has a nonnegative kernel; on the arc its density with respect to dθ is
(R²−|z_0|²)/(2π)·(|Re^{iθ}−z_0|^{−2}−|Re^{iθ}−z̄_0|^{−2}) ≤ C_0 Im z_0 sin θ/R. So

v(z_0) ≤ C_0 Im z_0∫_0^π|N(Re^{iθ})|(sin θ/R)dθ.

By (6.13) the integrand is bounded by a constant and tends to 0 for each θ. So v(z_0) ≤ 0. ∎

### 6.9 Conclusion

By Lemmas 4, 6, 7, N is analytic in a neighbourhood of the closed upper half plane and Im N ≥ 0 there. So (Herglotz–Nevanlinna, the measure is given by the boundary values)

N(z) = αz+β+(1/π)∫_ℝ(1/(s−z)−s/(1+s²))Im N(s)ds, α ≥ 0, β ∈ ℝ, ∫Im N(s)(1+s²)^{−1}ds < ∞.

At x_i = i+1 (i = 0,1,…) N(x_i) is real by Lemma 3. Since Im N ≥ 0 on ℝ is real analytic, its zero at x_i has order at least 2, and Im N(s)/(s−x_i)² is integrable. Put
z = x_i+iε and let ε → 0 (dominated convergence):

N(x_i)−N(x_j) = (x_i−x_j)(α+(1/π)∫Im N(s)ds/((s−x_i)(s−x_j))), N′(x_i) = α+(1/π)∫Im N(s)ds/(s−x_i)².

With (6.6) this is, for all real c_0,…,c_n,

(6.14) Σ_{i,j≤n}c_ic_jΔ_ij = α(Σ_ic_i)²+(1/π)∫_ℝ(Σ_{i≤n}c_i/(s−i−1))²Im N(s)ds.

If c ≠ 0, the rational function in (6.14) has finitely many zeros, and Im N(s) > 0 for s ∉ {0,1,2,…}. So the sum is positive. This is Statement 2 for a > 0 with strict
inequality. For a = 0 see Section 2. ∎ With Sections 3–5 all four statements are proved.

## 7. Remarks, special cases, numerical checks

1. *α = 0 in (6.14).* By (6.13), N(z)/z → 0 along rays, so α = 0. Hence ∫_{−a}^∞(Σc_mL_m/L_m(−a))²e^{−s}ds − ∫_{−a}^∞(Σc_mL_{m+1}/L_{m+1}(−a))²e^{−s}ds equals
(e^a/π)∫_ℝ(Σc_m/(s−m−1))²Im N(s)ds.
2. *Exact identity behind Section 3.* Sections 3.1–3.4 give, for r as in Statement 1, a > 0 and k ≥ 1,
‖r‖_a²−r(a)² = Σ_{i,j<k}b_ib_jΔ_ij with b_i = (e_ie_{i+1}/φ_{i+1})⟨r,L_{k−1−i}⟩_a.
Since (d/da)‖f‖_a² = ‖f‖_a²−f(a)² for fixed f, this is also the derivative in a of the squared distance from L_k to span{L_j: j ∈ J}. So for a > 0 this distance is strictly increasing in a, unless J = {0,…,k−1}, when it is 1.
3. *Special cases.* a = 0: equality in Statements 1 and 2, and in Statement 3 (M = 0). J = ∅: Statement 1 says L_k(a)² ≤ ‖L_k‖_a² = Σ_{j≤k}δ_j². J = {0,…,k−1}: r = L_k(·−a), equality.
n = 0 in Statement 2: Δ_00 = 1−(1+a²)/(1+a)² = 2a/(1+a)² > 0. K = ∅ in Statement 3: 1 = 1. K = {2}: q_1(a)² = (1−a)²/(1+a²) < 1 for a > 0.
4. *Numerical checks* (scripts in /tmp, multiple precision, at most one process).
   - Statement 1: 400 random cases (k ≤ 14, random J ≠ {0,…,k−1}, a between 0.02 and 90): r(a)²/‖r‖_a² ≤ 0.979 < 1.
   - Statement 2: Δ (n = 8) positive definite for a = 0.01, 0.1, 1, 5, 25, 80.
   - Statement 3: 490 cases (M = 0.05, 0.4, 1, 3, 10; K ⊂ {1,…,7}, |K| ≤ 4): ratio of the two sides ≤ 0.99895 for K ≠ {1,…,n}, and 1 up to 10^{−52} for K = {1,…,n}.
   - The block form of M̃ in Section 3, the identity in Remark 2, Lemma 1, (6.5), (6.7), Lemma 2 (four pairs (z,a)), Lemma 3 (m ≤ 6, three values of a), (6.12) and the closed forms before it: confirmed to the working precision or the precision of the difference quotients.
   - (6.8): seven pairs (x,t) with −12.25 ≤ x ≤ 0.45 and 0.02 ≤ t ≤ 20, relative error below 10^{−21}. Lemma 5: no violation for 61 values of x in [−8.5,6.5] on a grid of t from 10^{−5} to 18.
   - Im N > 0 at 543 real and 600 non-real points for a = 0.3, 2, 11. Formula (6.14) with α = 0 for a = 1 and five index pairs: agreement to about 10^{−5} (the tail of the integral was only estimated).

## 8. Literature (searched from 14:13 PT on, after Sections 2–6 were saved)

- (6.8) is a case of a known type of formula. For positive arguments, products W_{λ,μ}(αt)W_{λ,μ}(βt) of Whittaker functions are the integrals
  ∫_0^∞(coth(v/2))^{2λ}exp(−(α+β)t(cosh v)/2)K_{2μ}(t√(αβ)sinh v)dv up to Gamma factors (Erdélyi 1938; Buchholz's book, chapter on products; Gradshteyn–Ryzhik 6.669). (6.8) is the continuation to α = e^{iπ}, β = e^{−iπ}, μ = 0, λ = x−½, with sinh p·sinh v = 1.
  Nicholson type integrals for Laguerre functions with another kernel are due to Durand (SIAM J. Math. Anal. 9 (1978), 76–86; new derivation by Cohl and Durand, arXiv:2508.08085, Section 6.2; stated for positive parameter α of the Laguerre functions).
  Volkmer (arXiv:1608.04780) proves complete monotonicity for the modulus of Whittaker functions with another weight. Only (6.8) is needed here and it is proved above.
- That Laguerre type functions give Nevanlinna functions of the index is classical spectral theory. I found no statement on N or on differences of such functions with respect to a unit shift of the index.
- Statements 1, 1′, 2, 3: nothing found. Queries: arXiv abstracts (Laguerre with Nicholson-type, Pick or Nevanlinna function, truncated weight, lacunary Gram–Schmidt, singular inner function); four web searches on the projection of L_k on [a,∞), on polynomials
  normalized to the left of the support, on Pick functions of the index, and on minimal norm problems with vanishing Taylor coefficients for the atomic inner function; two web searches on product formulas. Related but different: Turán type inequalities
  for L_n(−x) (Segura, arXiv:1110.0870) and minimal norm problems for nonvanishing functions with prescribed first coefficients (Beneteau, Khavinson and others). This is a short search, not a proof of novelty.
- No search result showed text of this project.

## 9. Comments on the statements and the hints

- All statements are correct as written. In Statement 1 for k = 0 the only J is ∅ = {0,…,k−1}, an equality, consistent with the strict part.
- The hints are correct as far as I used them: the normalization of U in hint 5, the closed formula in hint 6, the monotonicity in hint 7 and the signs in hint 8 are confirmed by the proofs above. My proof of Statement 2 ⟹ Statement 1 (Section 3) does not use
  hints 1–3; it works with a diagonal multiplier instead of the derivative and the duality.
- In hint 7 the splitting at x = 1 is not essential: the argument from the equation works for x ≥ ½ and the integral formula for x < 1.
