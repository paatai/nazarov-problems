Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): Lebesgue constants of τ-Leja sequences in the plane (N162)

Input: only `blind_statements_A.md` of this folder and the two black boxes [AN], [P] fetched by their arXiv numbers (no web search before the proofs were written). Started 21 December 2026, 22:56 PT; first version (Theorems B, C) saved 23:45 PT; final version 22 December 2026, 00:05 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem C (norms of the Leja polynomials) | **VALID** (complete proof) | §2 |
| Theorem B (exp(C n^{1/2} log n) under (H)) | **VALID** (complete proof) | §3 |
| Theorem A (disc, every τ, every x₀, interior points allowed) | **VALID** (complete proof) | §4 |

Notation: C, C₁, … and c > 0 are constants which depend only on the quantities allowed in the statement; they may change from line to line. log is the natural logarithm.

---

## 1. Potential theory used in B and C

Let K satisfy (H). V := log(1/cap K), μ the equilibrium measure of K, U^σ(z) := ∫log(1/|z−t|)dσ(t).

**(1.1)** By (H), g_K(z) → 0 as z → K, so K is regular and U^μ = V − g_K on all of ℂ; in particular U^μ ≤ V on ℂ and U^μ = V on K (and in the bounded components of ℂ∖K, where g_K = 0).

**(1.2) Neighbourhoods.** For 0 < r ≤ 1 let K_r = {z : dist(z,K) ≤ r} and V_r = log(1/cap K_r). Then V_r ≥ V − A r^b.
*Proof.* K_r is regular (each boundary point lies on the boundary of a disc of radius r contained in K_r). By (H) and since g_K = 0 off the unbounded component, g_K ≤ A r^b on K_r. In the unbounded component Ω_r of ℂ∖K_r the function g_K − A r^b − g_{K_r} is harmonic, also at ∞, where its value is V − V_r − A r^b, and its boundary values are ≤ 0. So V − V_r − A r^b ≤ 0. ∎

**(1.3) Circles.** Let σ_a^r be the uniform probability measure on |z−a| = r. Then U^{σ_a^r}(z) = min(log(1/|z−a|), log(1/r)). Averaging twice, for a ≠ a',
I(σ_a^r, σ_{a'}^r) := ∫U^{σ_a^r}dσ_{a'}^r ≤ log(1/|a−a'|), with equality if |a−a'| ≥ 2r; and I(σ_a^r, σ_a^r) = log(1/r).

**(1.4) Energy of a block.** Let y₁, …, y_k be distinct points of K and 0 < r ≤ 1. Then
Σ_{i<j} log(1/|y_i−y_j|) ≥ ½[k²V − k²A r^b − k log(1/r)].
*Proof.* By (1.3) the ordered sum is ≥ Σ_{i≠j}I(σ_{y_i}^r,σ_{y_j}^r) = I(Σσ_{y_i}^r) − k log(1/r) ≥ k²V_r − k log(1/r), since k^{−1}Σσ_{y_i}^r is a probability measure on K_r. Use (1.2). ∎

**(1.5) Bernstein–Walsh.** |p(z)| ≤ ‖p‖_K e^{deg p · g_K(z)} for all z ∈ ℂ and polynomials p.

**(1.6)** If σ is a signed measure with compact support, finite energy and σ(ℂ) = 0, then I(σ) = ∫U^σdσ ≥ 0; hence |I(σ,σ')|² ≤ I(σ)I(σ') for two such measures (Saff–Totik, *Logarithmic Potentials with External Fields*, Lemma I.1.8).

For a sequence x₀, x₁, … let p_i(z) := Σ_{j<i} log(1/|z−x_j|) = −log|w_i(z)|, p₀ = 0, and
β_i := iV − min_K p_i, i.e. ‖w_i‖_K = (cap K)^i e^{β_i}, β₀ = 0.
(min_K p_i is attained: p_i is lower semicontinuous, finite somewhere on K.)

---

## 2. Theorem C

**Lower bound.** ∫p_m dμ = Σ_{j<m}U^μ(x_j) = mV by (1.1), so min_K p_m ≤ mV, i.e. β_m ≥ 0. ∎

**Upper bound.** Fix N ≥ 2; all indices below are ≤ N. Let D = diam K and c₀ := log(D/cap K) ≥ 0 (K lies in a disc of radius D).

*Step 1.* For 0 ≤ i ≤ m: β_i ≥ β_m − c₀(m−i).
Indeed p_i(z) = p_m(z) − Σ_{j=i}^{m−1}log(1/|z−x_j|) ≤ p_m(z) + (m−i)log D on K; take the minimum.

*Step 2 (window inequality).* For 0 ≤ a < m ≤ N and k = m − a:

  (2.1) k^{−1} Σ_{i=a}^{m−1} β_i ≤ β_a + C₁ log N, C₁ = C₁(A, b, τ, V).

Proof. The τ-Leja condition says p_i(x_i) ≤ min_K p_i + log(1/τ), so β_i ≤ iV − p_i(x_i) + log(1/τ). Let B = {x_a,…,x_{m−1}}. Splitting the indices j < i into j < a and a ≤ j < i,

  Σ_{i=a}^{m−1} p_i(x_i) = Σ_{i<j, both in B} log(1/|x_i−x_j|) + Σ_{i∈B} p_a(x_i) ≥ ½[k²V − k²A r^b − k log(1/r)] + k(aV − β_a),

by (1.4) and p_a ≥ aV − β_a on K. With r = N^{−1/b}, k²A r^b ≤ kA and log(1/r) = b^{−1}log N. Since Σ_{i=a}^{m−1} iV = (ka + ½k(k−1))V, subtraction gives
Σ_{i=a}^{m−1}(iV − p_i(x_i)) ≤ kβ_a − ½kV + ½kA + (k/2b)log N, and (2.1) follows. ∎

*Step 3 (halving the slope).* Claim: for every j ≥ 0 and all 0 ≤ a ≤ m ≤ N,

  (2.2) β_a ≥ β_m − 2^{−j}c₀(m−a) − e_j, e_j ≤ c₀ + jC₁ log N, e₀ = 0.

j = 0 is Step 1. If (2.2) holds for j and a < m, k = m−a, then by (2.1) and (2.2) for the indices i ∈ [a,m),
β_a + C₁log N ≥ k^{−1}Σ_{i=a}^{m−1}[β_m − 2^{−j}c₀(m−i) − e_j] = β_m − 2^{−j}c₀(k+1)/2 − e_j,
which is (2.2) for j+1 with e_{j+1} = e_j + 2^{−j−1}c₀ + C₁log N. (Averaging a linear function over the window halves its slope; each averaging costs C₁log N.)

*Step 4.* Take a = 0, m = N, j = ⌈log₂N⌉ in (2.2): 0 = β₀ ≥ β_N − c₀ − c₀ − (1+log₂N)C₁log N. So β_N ≤ C(log N)², C = C(A,b,τ,cap K,diam K). ∎

*Comment.* The usual energy argument gives only Σ_{m<n}β_m ≤ Cn log n, hence β_m ≤ C(m log m)^{1/2} for each single m. The gain comes from using the inequality on all windows, with the error log N per window and not per dyadic length, and from the fact that only log₂N halvings are needed.

---

## 3. Theorem B

**3.1 Separation** (as in [AN], Lemma 1). For 0 ≤ j < i < n, |x_i − x_j| ≥ Δ := ½τe^{−A}n^{−1/b}.
Proof. Let p = w_i, M = ‖p‖_K, δ = ½n^{−1/b}. By (1.5) and (H), |p| ≤ Me^{nA(2δ)^b} = Me^{A} on |z−x_i| ≤ 2δ (2δ ≤ 1). By Cauchy, |p'| ≤ Me^{A}/δ on |z−x_i| ≤ δ. So for |z−x_i| < Δ = τδe^{−A} ≤ δ, |p(z)| ≥ |p(x_i)| − Me^Aδ^{−1}|z−x_i| > τM − τM = 0. ∎

**3.2 Discrepancy in the Dirichlet norm.** Let n ≥ 2, r := Δ/2 ≤ 1 (so r^b ≤ 1/n and log(1/r) ≤ C log n), ν^r := n^{−1}Σ_{j<n}σ_{x_j}^r, σ := ν^r − μ. Then
I(σ) ≤ C(log n)/n.
Proof. I(σ) = I(ν^r) − 2∫U^μdν^r + V = I(ν^r) − V + 2∫g_K dν^r ≤ I(ν^r) − V + 2A r^b by (1.1). By (1.3), n²I(ν^r) ≤ Σ_{i≠j}log(1/|x_i−x_j|) + n log(1/r) = 2Σ_{m<n}p_m(x_m) + n log(1/r), and p_m(x_m) ≤ min_K p_m + log(1/τ) ≤ mV + log(1/τ). So I(ν^r) ≤ V + (|V| + 2log(1/τ) + log(1/r))/n. ∎

For a ∈ K let φ_a := U^{σ_a^r} = min(log(1/|·−a|), log(1/r)). Then

  (3.1) | n∫φ_a dν^r − n∫φ_a dμ | ≤ C n^{1/2} log n, and V − A r^b ≤ ∫φ_a dμ ≤ V.

Proof. ∫φ_a dσ = I(σ_a^r,σ) = I(σ_a^r − μ, σ) + ∫U^μ dσ, and ∫U^μdσ = −∫g_K dν^r ∈ [−A r^b, 0]. By (1.6) and 3.2, |I(σ_a^r−μ,σ)| ≤ (I(σ_a^r−μ)·C(log n)/n)^{1/2}, and I(σ_a^r−μ) = log(1/r) − V + 2∫g_K dσ_a^r ≤ C log n (the circle lies in K_r). The second statement: ∫φ_a dμ = ∫U^μ dσ_a^r. ∎

**3.3 Upper bound for the nodal polynomial.** For x ∈ K, by (1.3), −log|w_n(x)| = Σ_jlog(1/|x−x_j|) ≥ Σ_jI(σ_x^r,σ_{x_j}^r) = n∫φ_xdν^r ≥ nV − C n^{1/2}log n. So ‖w_n‖_K ≤ (cap K)^n exp(C n^{1/2}log n). (Theorem C is stronger, but is not needed here.)

**3.4 Lower bound for the derivatives.** Let k < n. By 3.1, |x_j−x_k| ≥ 2r for j ≠ k, so by the case of equality in (1.3)
Σ_{j≠k,j<n}log(1/|x_j−x_k|) = n∫φ_{x_k}dν^r − log(1/r) ≤ nV + C n^{1/2}log n.
Hence |w_n'(x_k)| = ∏_{j≠k}|x_k−x_j| ≥ (cap K)^n exp(−C n^{1/2}log n).

**3.5 Conclusion.** L_{k,n}(z) = w_n(z)/((z−x_k)w_n'(x_k)). Let ρ = n^{−1/b}. If x ∈ K, |x−x_k| ≥ ρ, then |w_n(x)|/|x−x_k| ≤ ‖w_n‖_K/ρ. If |x−x_k| < ρ, the polynomial w_n(z)/(z−x_k) is at x at most its maximum on |z−x_k| = ρ, which is ≤ ‖w_n‖_Ke^{nAρ^b}/ρ = e^A n^{1/b}‖w_n‖_K by (1.5). So |L_{k,n}(x)| ≤ e^An^{1/b}exp(C n^{1/2}log n), and Λ_n ≤ n·max_k‖L_{k,n}‖_K ≤ exp(C n^{1/2}log n) for n ≥ 2. Uniformly perfect sets satisfy (H) by [CT]. ∎

---

## 4. Theorem A

**Plan.** Nodes near the circle ("shallow") are treated by the switching inequality of [AN], with two reference points −a, b on the circle on both sides of the node, chosen at random with mean zero. New points: a τ-Leja point in the interior yields *virtual* reference points on the circle (L2), so all references lie on T; and interior points are integrated against harmonic measure, so only O(1) of them per scale can cost anything (Lemma 4.2). Nodes deep in the disc are treated by a dual interpolation argument (4.7).

### 4.0 Reductions and notation

T ⊂ K ⊂ D^. By the maximum principle ‖p‖_K = ‖p‖_T for polynomials. So (x_j) is a τ-Leja sequence of D^, and, the |L_{k,n}| being subharmonic, Λ_n(K) ≤ max_{D^}Σ_k|L_{k,n}| = max_TΣ_k|L_{k,n}| ≤ Σ_k‖L_{k,n}‖_T. D^ satisfies (H) with A = b = 1 (g = log|z| ≤ |z|−1), so Theorem B for D^ gives Λ_n ≤ n^{C} for 2 ≤ n < n₀(τ), with n₀(τ) as large as we wish. It remains to prove, for n ≥ n₀(τ),

  (4.1) ‖L_{k,n}‖_T ≤ n^C for all k < n.

C, c depend only on τ. ℓ := log(1/τ); s(z) := 1−|z| (depth); M_i := ‖w_i‖_T; u_i := log M_i − log|w_i| ≥ 0 on T. ω_z is harmonic measure of D at z ∈ D, ω_z = δ_z for z ∈ T. g(z,w) := log|(1−z̄w)/(z−w)| ≥ 0 (z ≠ w in D^), which is 0 if z or w is on T. Then (log|1−āz| is harmonic in z, with boundary values log|ζ−a|)

  (4.2) log|z−a| = ∫_T log|ζ−a| dω_z(ζ) − g(z,a), z ≠ a in D^;

in particular log|y−a| = ∫log|y−ζ|dω_a(ζ) for y ∈ T. Also |1−z̄w| ≥ max(s(z), s(w), |z−w|).

### 4.1 Consequences of the τ-Leja condition

(L1) ∫_T u_i dω_{x_i} + Σ_{j<i} g(x_i,x_j) ≤ ℓ. *Proof:* sum (4.2) over a = x_j: log|w_i(x_i)| = ∫log|w_i|dω_{x_i} − Σ_{j<i}g(x_i,x_j), and log|w_i(x_i)| ≥ log M_i − ℓ.

(L2) *(virtual points)* If E ⊂ T is Borel with ω_{x_i}(E) ≥ p > 0, there is ζ ∈ E with u_i(ζ) ≤ ℓ/p, i.e. |w_i(y)| ≤ e^{ℓ/p}|w_i(ζ)| for all y ∈ D^. *Proof:* otherwise ∫_Eu_idω_{x_i} > ℓ. If x_i ∈ T and x_i ∈ E, take ζ = x_i, p = 1. We call ζ ∈ T *admissible at time i* if |w_i(y)| ≤ e^{κ_*}|w_i(ζ)| for all y ∈ D^, with κ_* := 10ℓ.

(L3) g(x_i,x_j) ≤ ℓ for i ≠ j; so for x_i, x_j ∈ D the pseudohyperbolic distance |x_i−x_j|/|1−x̄_ix_j| is ≥ τ.

(L4) |x_i−x_j| ≥ c/n for i ≠ j < n (3.1 for D^).

### 4.2 Counting

(N1) #{i<n : |x_i−y| ≤ r, s ≤ s(x_i) < 2s} ≤ C(r/s+1), y ∈ D^ (cover the set by C(r/s+1) discs of pseudohyperbolic diameter < τ and use (L3)).

(N2) #{i<n : |x_i−y| ≤ r} ≤ C(nr+1), y ∈ D^. *Proof:* depths < 1/n: by (L4). Depths in [2^l/n, 2^{l+1}/n), l ≥ 0: ≤ C(nr2^{−l}+1) by (N1). If s(y) ≥ 2r at most 3 of these layers meet D(y,r); if s(y) < 2r only layers with 2^l ≤ 3nr. Sum.

(N3) If r ≥ s(y): Σ_{|x_i−y|≤r} s(x_i) ≤ C r log n + 1/n. *Proof:* the depths are ≤ 2r; dyadic layers s ∈ [n^{−2}, 2r] contribute ≤ s·C(r/s+1) ≤ Cr each; points of depth < n^{−2} contribute ≤ n·n^{−2}.

(N4) For every k < n: Σ_{i<n, i≠k} g(x_k,x_i) ≤ C log n. *Proof:* let s_k = s(x_k) > 0. The part i < k is ≤ ℓ by (L1). For i > k, with ρ = |x_i−x_k|/|1−x̄_ix_k| ≥ τ, g = log(1/ρ) ≤ (1−ρ²)/(2τ²) ≤ C s(x_i)s_k/D_i², D_i = |1−x̄_ix_k| ≥ max(s_k, |x_i−x_k|) ≥ r₀ := max(s_k, c/n). By (N3) the points with D_i ∈ [r,2r), r = 2^lr₀, contribute ≤ Cs_k(r log n + 1/n)/r². Summing over l: ≤ C s_k(log n)/r₀ + Cs_k/(nr₀²) ≤ C log n. ∎

### 4.3 The switching inequality

**Lemma 4.1.** Let k < n, x ∈ T, w_n(x) ≠ 0. Let π_n = δ_x, π_{n−1}, …, π_{k+1} be finitely supported probability measures on T such that π_i arises from π_{i+1} by moving a mass θ_i ∈ [0,1] to points admissible at time i. Then
log|L_{k,n}(x)| ≤ log(2/(τ|x−x_k|)) + κ_*Σ_{k<i<n}θ_i + Σ_{k<i<n} c_i, c_i := ∫log|y−x_i|dπ_{i+1}(y) − log|x_k−x_i|.
*Proof.* By downward induction on j = n, …, k+1,
log|w_n(x)| ≤ κ_*Σ_{i≥j}θ_i + Σ_{i≥j}∫log|y−x_i|dπ_{i+1}(y) + ∫log|w_j|dπ_j:
from j to j−1 write log|w_j(y)| = log|y−x_{j−1}| + log|w_{j−1}(y)| and move mass at cost ≤ κ_*θ_{j−1}. (All logarithms are finite: a point admissible at time i' > i is not a zero of w_{i'}, hence not one of w_{i+1}.) For j = k+1, ∫log|w_{k+1}|dπ_{k+1} ≤ log 2 + log M_k ≤ log 2 + ℓ + log|w_k(x_k)|. Finally |L_{k,n}(x)| = |w_n(x)|/(|x−x_k||w_k(x_k)|∏_{k<i<n}|x_k−x_i|). ∎

### 4.4 Half-plane coordinates at a shallow node

Fix k with s_k := s(x_k) ≤ s₀ := A₀(log n)/n, where A₀ = A₀(τ) ≥ 1 is fixed in 4.7; let n₀ be so large that s₀ ≤ 1/8. (Constants C may depend on A₀, hence only on τ.) Let y₀ = x_k/|x_k| and

  t(z) = i(y₀−z)/(y₀+z),

which maps D^∖{−y₀} onto the closed upper half-plane ℍ^, y₀ to 0, −y₀ to ∞ and T onto ℝ∪{∞}. From z = y₀(i−t)/(i+t) one gets

  (4.3) |z−w| = 2|t(z)−t(w)|/(|i+t(z)||i+t(w)|), |z−y₀| = 2|t|/|i+t|, |z+y₀| = 2/|i+t| (t = t(z)).

For X ∈ T we also write X for t(X). For X ∈ T and z ∈ D^ with t = t(z) ≠ 0,

  (4.4) log|X−z| − log|y₀−z| = log|X−t| − log|t| − ½log(1+X²) ≤ log|1−X/t| (X ≠ ∞); = −log|t| (X = ∞).

Let t_i = t(x_i). Facts: |x_i−y₀| ≤ 2|t_i|. At most C indices have |t_i| ≥ n ((4.3), (N2)). Since t is a Möbius map and (L3) is Möbius invariant,

  (N1') #{i<n : R ≤ |t_i| < 2R, s ≤ Im t_i < 2s} ≤ C(R/s+1) for all R, s > 0.

*Changing the base point.* For i ≠ k, x_i ≠ y₀:

  (4.5) log|y₀−x_i| − log|x_k−x_i| ≤ s_k + g(x_k,x_i).

For ζ ∈ T, |x_k−ζ|² = s_k² + (1−s_k)|y₀−ζ|², so log|x_k−ζ| ≥ log|y₀−ζ| − s_k; integrate over ω_{x_i} and use (4.2). By (N4) and ns₀ = A₀log n the sum of the right sides over i is ≤ C log n.

*Two-point references.* For a, b > 0 let p_L = b/(a+b), p_R = a/(a+b), π_{a,b} = p_Lδ_{−a} + p_Rδ_b (mean zero in the t-coordinate), and

  F_{a,b}(t) := ∫log|1−X/t|dπ_{a,b}(X) = p_Llog|1+a/t| + p_Rlog|1−b/t|, t ∈ ℍ^∖{0}.

F_{a,b} is harmonic in the open half-plane and tends to 0 at ∞.

A point t = c+id ∈ ℍ^∖{0} is called *right* if c > 0, d ≤ c; *left* if c < 0, d ≤ |c|; *upper* if d > |c|.

**Lemma 4.2.** Let a, b > 0, m = min(a,b), and let 𝒰_{a,b} be the set of right points with c ≥ 9b/10, left points with |c| ≥ 9a/10, and upper points with |t| ≥ m/8. If P₁, P₂, … ∈ 𝒰_{a,b} is a finite family with #{i : R ≤ |P_i| < 2R, s ≤ Im P_i < 2s} ≤ C₀(R/s+1) for all R, s > 0, then ΣF_{a,b}(P_i)^+ ≤ C(C₀).

*Proof.* F is invariant under (t,a,b) ↦ (λt,λa,λb) and under reflection, so let a = 1 ≤ b. Then ½ ≤ p_L < 1, p_R ≤ 1/b. C now depends on C₀ only.

(i) *Real points.* For 0 < θ ≤ 10/9, log|1−θ| ≤ −θ−θ²/2 (for θ ≤ 1 by the series; on (1,10/9], −log(θ−1) ≥ log 9 > 2.19 > θ+θ²/2). For x ≥ 9b/10 let θ = b/x: (1+b)F(x) ≤ b/x + log|1−θ| ≤ −b²/(2x²), so F(x) ≤ −b/(4x²). For x = −y, y ≥ 9/10, let θ = 1/y and v = b/y; as log(1+v) ≤ v − min(v,v²)/6, (1+b)F(−y) ≤ b log|1−θ| + log(1+v) ≤ −min(v,v²)/6, so F(−y) ≤ −(1/12)y^{−1}min(1,b/y).
In particular boundary points of 𝒰_{1,b} have F ≤ 0.

(ii) *Positive part on the inner interval* (−9/10, 9b/10). There F^+(x) ≤ log(1+1/|x|) + b^{−1}log(1+b/|x|). Moreover F(x) < 0 for −9/10 ≤ x ≤ −0.85 (there p_Llog(1/|x|−1) ≤ ½log(0.18) < −0.85 and p_Rlog(1+b/|x|) ≤ (1+b)^{−1}log(1+1.18b) < 0.45), and for 0.79b ≤ x ≤ 9b/10 (with θ = b/x ∈ [1.11,1.27], (1+b)F(x) ≤ θ + log(θ−1) < 0). So F^+ is supported on (−0.85, 0.79b). With Ψ(r) := ∫_{|x|≤r}F^+(x)dx over the inner interval,

  Ψ(r) ≤ C(1 + log^+r + (r/b)log(eb/r)) for 0 < r ≤ b, Ψ(∞) = Ψ(b) ≤ C(1+log b).

(iii) *Side points* P = c+id, R = |P|, d > 0. F(P) = ∫F dω_P, ω_P the Poisson measure with density d/(π((x−c)²+d²)). For left points |c| ≥ 9/10 and for right points c ≥ 9b/10; by (ii), on the support of F^+ we have |x−c| ≥ c'(|x|+R), so

  ∫F^+dω_P ≤ C d ∫F^+(x)(|x|+R)^{−2}dx ≤ C(d/R²)·(1 + log^+R + (R/b)log(eb/R)) if R ≤ b, and ≤ C(d/R²)(1+log b) if R ≥ 9b/10

(split into |x| ≤ R and dyadic shells and use (ii); for R ≥ 9b/10 the inner interval lies in |x| ≤ 2R).
For the negative part let J be the interval of length d adjacent to c on the side away from 0; ω_P(J) = ¼ and J consists of real points of 𝒰_{1,b} with |x| ≤ 2R. By (i),
 left, R ≤ b: ∫_JF dω_P ≤ −c/R; left with R > b, or right: ∫_JF dω_P ≤ −c b/R².

*Left, R ≤ b.* Since v log(e/v) ≤ 1 for v = R/b ≤ 1, F(P) ≤ R^{−1}[−c + C(d/R)(1+log^+R)]. This is ≤ 0 unless d ≥ c'R/(1+log^+R), and always F(P)^+ ≤ CR^{−1}(1+log^+R). For R in a dyadic interval, by the hypothesis at most C(1+log^+R) points have d ≥ c'R/(1+log^+R). So they contribute ≤ C(1+log^+R)²/R, and Σ over dyadic R ≥ 9/10 is ≤ C.
*Left with R > b, or right (R ≥ 9b/10).* F(P) ≤ −cb/R² + C(d/R²)(1+log b), which is ≤ 0 unless d ≥ d₀ := c'b/(1+log b); and F(P)^+ ≤ C(d/R²)(1+log b). For R dyadic, the points with d ∈ [s,2s), s ≥ d₀/2, contribute ≤ C(R/s+1)(s/R²)(1+log b) ≤ C(1+log b)/R, and there are ≤ C(1+log(R/b)+log(1+log b)) such dyadic s. The sum over dyadic R ≥ 9b/10 is ≤ C(1+log b)²/b ≤ C.

(iv) *Upper points*, R = |P| ≥ 1/8: at most C per dyadic R (their height is ≥ R/√2), and F(P) ≤ log(1+1/R) + b^{−1}log(1+b/R). The sum over dyadic R ≥ 1/8 is ≤ C + Cb^{−1}(1+log b)² ≤ C. ∎

**(4.6)** For all t ∈ ℍ^∖{0}, R = |t|: ∫(log|X−z|−log|y₀−z|)dπ(X) ≤ C + log^+(min(1,m)/R), where t = t(z) and π = π_{a,b}, m = min(a,b), or π = δ_X, m = |X| ∈ (0,∞].
*Proof.* For δ_X, X finite, the left side is ≤ log((|X|+R)/(R(1+X²)^{1/2})) ≤ log 2 + log^+(min(1,|X|)/R); for X = ∞ it is −log R. For π_{a,b} let a = m ≤ b (reflect otherwise). F_{a,b}(t) ≤ p_Llog(1+a/R) + p_Rlog(1+b/R) ≤ log 2 + log^+(m/R) + p_Rlog(b/m), and p_Rlog(b/m) ≤ (m/b)log(b/m) ≤ 1. The term −½∫log(1+X²)dπ ≤ −log^+m turns log^+(m/R) into ≤ log^+(min(1,m)/R). ∎

### 4.5 Admissible reference points produced by x_i

Let x_i ≠ y₀, −y₀, k < i < n, t_i = c+id, R = |t_i|. In the t-coordinate harmonic measure is Poisson measure, and by (L2) with p = 1/10 (or x_i itself if x_i ∈ T) there are points of T, admissible at time i, with coordinates

- (V1) t_i right: b' ∈ [c/2, c]; indeed ω_{x_i}((c/2,c)) = π^{−1}arctan(c/(2d)) ≥ π^{−1}arctan(1/2) > 1/10 if d > 0, and b' = c if d = 0;
- (V2) t_i left: −a' with a' ∈ [|c|/2, |c|] (reflection);
- (V3) t_i upper: b' ∈ (R/2, 4R) and −a' with a' ∈ (R/2, 4R); indeed, as (x−c)²+d² ≤ x²+√2xR+R² and d ≥ R/√2, ω_{x_i}((R/2,4R)) ≥ π^{−1}[arctan(4√2+1) − arctan(√2/2+1)] > 0.12.

In all cases the new points have coordinates of modulus ≤ 4R, and ≥ R/(2√2).

### 4.6 Shallow nodes

**Proposition 4.3.** If s(x_k) ≤ s₀ then ‖L_{k,n}‖_T ≤ n^C.

*Proof.* L_{k,n} has degree < n. If P has degree < n and |P(x*)| = ‖P‖_T, Bernstein's inequality gives |P(x)| ≥ ‖P‖_T/5 for x ∈ T with |x−x*| = 1/(2n) (the arc is ≤ π/(4n)). Hence ‖P‖_T ≤ 5 max{|P(x)| : x ∈ T, |x−x_k| ≥ 1/(4n)}. So let x ∈ T with |x−x_k| ≥ 1/(4n) and w_n(x) ≠ 0. We apply Lemma 4.1 with the following measures.

*Rules.* Let ρ₀ := max(s_k, 1/n). x_i is *near* if |t_i| ≤ ρ₀, otherwise *far*. Every π_i is a δ_X (X ∈ T) or a π_{a,b}. Its *size* m is |X| ∈ [0,∞], resp. min(a,b). π_n = δ_x. When x_i has been subtracted (i = n−1, …, k+1), with the size m of π_{i+1}:

(R0) x_i near. If m ≤ 4ρ₀, π_i = π_{i+1}. If m > 4ρ₀ (*near trigger*): if t_i = 0, π_i = δ_{y₀}. If t_i is right, introduce b' as right reference: π_i = δ_{b'} if π_{i+1} = δ_X with X ∈ (0,∞], π_i = π_{a,b'} if π_{i+1} = δ_{−a} or π_{a,b}. If t_i is left: symmetric. If t_i is upper: π_i = π_{a',b'}.

(R1) x_i far, π_{i+1} = δ_X. If X = 0, no change. Otherwise, by reflection, let X = b ∈ (0,∞]. If t_i is right: no change if c ≥ b/2, π_i = δ_{b'} if c < b/2. If t_i is left: π_i = π_{a',b} (δ_{−a'} if b = ∞). If t_i is upper: π_i = π_{a',b'} if R ≤ b/8, π_i = π_{a',b} if R > b/8.

(R2) x_i far, π_{i+1} = π_{a,b}. If t_i is right and c < 9b/10: π_i = π_{a,b'}. If t_i is left and |c| < 9a/10: π_i = π_{a',b}. If t_i is upper and R < m/8: π_i = π_{a',b'}. In the other cases (i.e. t_i ∈ 𝒰_{a,b}) no change.

(a', b' are the points of 4.5; −y₀ itself: if x_i = −y₀, then t_i = ∞; at most one index, no change, and c_i ≤ log 2 − log|x_k−x_i| ≤ C.) Each step is an allowed move with θ_i ≤ 1: if b is replaced by b' < b in π_{a,b}, then p_L decreases, so the mass at −a is only partly moved; similarly in the other cases.

*Number of changes.* The size never increases, so the near trigger occurs at most once (afterwards m ≤ 4ρ₀; note that a change in (R0) with t_i upper gives a', b' ≤ 4ρ₀). In (R1), (R2) a change turns a δ into a π_{a,b} (at most twice, counting the passage b = ∞), or multiplies one of the references by a factor ≤ 9/10 and does not increase the other. The new references of far points are ≥ ρ₀/(2√2) ≥ 1/(3n), and all but C of them are ≤ 4n (4.4). So the number of changes, and Σθ_i, are ≤ C log n.

*The costs c_i.* By (4.5), c_i ≤ ∫(log|y−x_i| − log|y₀−x_i|)dπ_{i+1}(y) + s_k + g(x_k,x_i) if x_i ≠ y₀, and the last two terms sum up to ≤ C log n.

(a) *Far points without change.* For π_{i+1} = δ₀ the integral is 0. For δ_b, c ≥ b/2: |b−t_i| ≤ |t_i|, so it is ≤ 0 by (4.4). For π_{a,b} it is ≤ F_{a,b}(t_i) with t_i ∈ 𝒰_{a,b}. For each maximal time interval with a fixed π_{a,b}, Lemma 4.2 with (N1') bounds the sum of these terms by C; there are ≤ C log n such intervals. Total ≤ C log n.

(b) *Far points with change.* Let m' be the size of π_i. By (4.6) the integral is ≤ C + log^+(min(1,m)/R), and m' ≤ m, m' ≤ 4R, so it is ≤ C + Φ(m') − Φ(m), Φ(m) := log^+(1/m). Before the near trigger all sizes are ≥ 1/(3n), except possibly the size |t(x)| of δ_x; but if |t(x)| < 1/(3n), then m ≤ 4ρ₀ from the start and there is no near trigger. After the near trigger (in the exceptional case: from the start) the size changes under (R1), (R2) only if the new reference, ≥ ρ₀/(2√2), is smaller than the old size ≤ 4ρ₀, so Φ increases by at most log 12 in total. Together Σ(Φ(m')−Φ(m)) ≤ C log n over the far changes, and the total of (b) is ≤ C log n.

(c) *Near trigger.* c_i ≤ log 2 − log|x_k−x_i| ≤ C log n by (L4); once.

(d) *Near points without change* (m ≤ 4ρ₀). For y with |t(y)| ≤ 4ρ₀, |y−x_i| ≤ |y−y₀|+|y₀−x_i| ≤ 10ρ₀. For π_{i+1} = π_{a,b} with, say, a = m ≤ 4ρ₀, the point b has mass p_R ≤ 4ρ₀/b if b > 4ρ₀, and |b−x_i| ≤ 2(b+ρ₀), so ∫log|y−x_i|dπ_{i+1} ≤ log(10ρ₀) + (4ρ₀/b)log(2b/ρ₀) ≤ log(Cρ₀). Hence c_i ≤ log(Cρ₀/|x_k−x_i|). These points satisfy c/n ≤ |x_i−x_k| ≤ |x_i−y₀|+s_k ≤ 3ρ₀, and by (N2) at most C(n2^{−l}ρ₀+1) of them have |x_i−x_k| ≤ 2^{−l}3ρ₀. So Σc_i ≤ C(nρ₀ + log(nρ₀) + 1) ≤ C log n.

Lemma 4.1 gives log|L_{k,n}(x)| ≤ log(8n/τ) + C log n. ∎

### 4.7 Deep nodes

Let 𝒟 = {k < n : s(x_k) > s₀}, s_k = s(x_k), λ_k = ‖L_{k,n}‖_T.

**Lemma 4.4.** There are M ∈ ℕ and A₀ depending only on τ, such that for n ≥ n₀(τ) and every k ∈ 𝒟 there is a polynomial S_k of degree < n with S_k(x_k) = 1, ‖S_k‖_T ≤ C and

  (4.7) Σ_{j∈𝒟, j≠k} |S_k(x_j)| s_j^M ≤ ½ s_k^M.

*Proof.* Let h = s_k, D_j = |1−x̄_jx_k| ≥ max(h, s_j, |x_j−x_k|), B_a(z) = (z−a)/(1−āz). Let E ≥ 1 (to be chosen, depending on τ), N(k) = {j ∈ 𝒟∖{k} : D_j ≤ e^Eh, s_j ≥ e^{−E}h}, and
p(z) = ∏_{j∈N(k)} B_{x_j}(z)/B_{x_j}(x_k) · ((1−|x_k|²)/(1−x̄_kz))^{2M}, p(x_k) = 1.
By (N1), at most C r/s indices j have D_j ∈ [r,2r), s_j ∈ [s,2s) (then s ≤ 2r).

*Size of the denominators.* As in (N4), Σ_{j∈N(k)}g(x_j,x_k) ≤ ℓ + CΣ_{j∈N(k)}hs_j/D_j² ≤ ℓ + CΣ_{r=2^lh}Σ_{s≥e^{−E}h/2, s≤2r}(r/s)hs/r² ≤ C₁(E+1), with C₁ = C₁(τ). So |p| ≤ e^{C₁(E+1)}4^M on D^, p(x_j) = 0 for j ∈ N(k), and for j ∈ 𝒟∖(N(k)∪{k}), |p(x_j)| ≤ e^{C₁(E+1)}(2h/D_j)^{2M}.

*Weighted sum.* For j ∉ N(k): D_j > e^Eh or s_j < e^{−E}h. Hence, with constants C_M depending on M and τ,
Σ_{j∈𝒟,j≠k}|p(x_j)|s_j^M ≤ e^{C₁(E+1)}C_M[Σ_{r≥e^Eh/2}(h/r)^{2M}r^M + Σ_{r≥h/2}(h/r)^{2M}r(e^{−E}h)^{M−1}] ≤ e^{C₁(E+1)}C_M(e^{−EM}+e^{−E(M−1)})h^M.
Choose an integer M ≥ C₁+3 and then E so large that this is ≤ h^M/16.

*Truncation.* p is analytic in |z| < 1+2η, η := ½e^{−E}h. On |z| = 1+η: |1−x̄_kz| ≥ h/2, and |B_{x_j}(z)|² = 1+(|z|²−1)(1−|x_j|²)/|1−x̄_jz|² ≤ 1+24η/s_j ≤ 13 for j ∈ N(k) (|1−x̄_jz| ≥ s_j−η ≥ s_j/2). As |N(k)| ≤ C(E,τ), |p| ≤ C₂(τ) there. So the Taylor polynomial S of degree n−1 of p satisfies |p−S| ≤ C₂η^{−1}(1+η)^{1−n} on D^. Since h > s₀ = A₀(log n)/n, this is ≤ n^{−M−3} for n ≥ n₀ if A₀ = A₀(E,M) is large. Put S_k = S/S(x_k), |S(x_k)−1| ≤ n^{−M−3}. Then the left side of (4.7) is ≤ 2(h^M/16 + n·n^{−M−3}) ≤ ½h^M, because h ≥ 1/n. ∎

**Conclusion for deep nodes.** Let Q = max_{k∈𝒟}λ_ks_k^{−M}, attained at k. As deg S_k < n, S_k = Σ_{j<n}S_k(x_j)L_{j,n}, and S_k(x_k) = 1. So
Qs_k^M = λ_k ≤ ‖S_k‖_T + Σ_{j∉𝒟}|S_k(x_j)|λ_j + Σ_{j∈𝒟,j≠k}|S_k(x_j)|·Qs_j^M ≤ C + Cn·n^C + ½Qs_k^M,
by Proposition 4.3, |S_k| ≤ ‖S_k‖_T on D^, and (4.7). Hence Q ≤ 2(C+Cn^{C+1})s_k^{−M} ≤ n^{C'}, and λ_k ≤ Q ≤ n^{C'} for all k ∈ 𝒟. (A₀ was chosen in Lemma 4.4 from τ alone; then Proposition 4.3 is applied with this A₀.)

### 4.8 End of the proof

Proposition 4.3 and 4.7 give (4.1), hence Λ_n ≤ n·n^C for n ≥ n₀(τ), and with 4.0, Λ_n ≤ n^{C_τ} for all n ≥ 2. **Theorem A is proved.** ∎

---

## 5. Tests and remarks

- *Degenerate cases.* n = 2, m = 2: covered, since all bounds hold for n, m ≥ 2 with a suitable constant. In Theorem A, x₀ = 0 or any interior point is allowed; for τ = 1 all later points lie on T by the maximum principle, but for τ < 1 interior points can occur at arbitrarily late times (e.g. x_m = 0 is admissible whenever ‖w_m‖_T ≤ 1/τ and all x_j ∈ T).
- *Not trivially true.* The crude energy argument gives only exp(C n^{1/2}log n) for ‖w_n‖_K/(cap K)^n (this is [P], Theorem 2.2, (2.6)), and only exp(Cn log n) for 1/|w_n'(x_k)|. Theorem C improves the first by the window argument; in Theorem B the second is improved by the exact mean value property of the smoothed potential at a separated node.
- *Consistency.* For Leja points of the circle (τ = 1, |x₀| = 1) ‖w_n‖ ≤ n+1 with equality for n = 2^m−1, so in Theorem C a power of log m in the exponent cannot be avoided in general; in Theorem A at least linear growth of Λ_n occurs.
- *Constants.* In Theorems B, C they depend on A, b, τ, cap K, diam K only (diam K enters only in Theorem C, through c₀).
- *Numerical evidence only* (`code_blind_A/`): `check_lemma.py` confirms the constant in (V3) (0.121) and that the sums in Lemma 4.2 stay bounded for full nets of interior points when b/a runs from 1 to 10⁵; `disc_tau_leja.py` computes Λ_n, n ≤ 256, for τ = 0.5, 0.2, 0.05 with random, deepest-possible and clustering interior choices: log Λ_n/log n stays roughly constant in n (between 0.8 and 3.4, larger for smaller τ).

## 6. Corrections to the statements

None. All three theorems are correct as stated.

## 7. Literature (searched after the proofs were written, 22 December 2026, 00:03–00:05 PT; no search result showed text of this project)

- [AN] V. Andrievskii, F. Nazarov (arXiv:2111.04607): real line, polynomial growth for uniformly perfect sets, also for τ-quasi Leja sequences. Used here: the idea of the switching inequality (their (3.1)) and of the separation lemma; their Key Lemma is stated for real points only, and they say that it fails in the complex setting. The replacement in §4 (virtual references from interior points, random two-point references with mean zero, a count of interior points) is new to me.
- [P] I. Pritsker (arXiv:1307.6076), Theorems 2.1, 2.2: discrepancy via the Dirichlet norm and ‖P_n‖_E ≤ (cap E)^ne^{C√n log n} under (H); §3.2–3.3 is this method. The step 3.4 (lower bound for w_n'(x_k)) and Theorems B and C were not found there.
- V. Totik, J. Approx. Theory 287 (2023), 105863 (subexponential growth for every nonpolar compact set), R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486; M. Ounaïes, J. Approx. Theory 213 (2017), 70–77 (Λ_n ≤ n for Leja points of D^ with |x₀| = 1).
- C. Pouchola, arXiv:2607.01836 (2026): lower bound limsup Λ_n(W_n(K)/n)^{1/2} ≥ 1/√2 for τ-Leja sequences of every nonpolar compact K ⊂ ℂ, and better upper bounds on the real line; no upper bound for complex sets.
- I found no published statement of Theorem A for τ < 1 or for interior starting points, of the rate in Theorem B, or of Theorem C.
