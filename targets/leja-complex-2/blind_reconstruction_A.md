Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): Lebesgue constants of τ-Leja sequences in the plane (N162)

Input: only `blind_statements_A.md` of this folder and the two black boxes [AN], [P] fetched by their arXiv numbers (no web search before the proofs were written). Started 21 December 2026, 22:56 PT.

## 0. Verdict table (preliminary, first version)

| Claim | Verdict | Where |
|---|---|---|
| Theorem C (norms of the Leja polynomials) | **VALID** (complete proof) | §2 |
| Theorem B (exp(C n^{1/2} log n) under (H)) | **VALID** (complete proof) | §3 |
| Theorem A (disc, every τ, every x₀, interior points) | proof found, being written | §4 |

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

(being written)
