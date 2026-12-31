Curated by Paata Ivanisvili

# Blind reconstruction B14 (file n017_B14.md, S1 to S5)

Input md5: dc74da0151c7d298f88445b578996e4f. Started 2026-12-30 16:26 PT.
Read: only the statement file (level 1, no lemmas in it). Used: my own reports on N017 (in particular n017_B1213, called "Report B1213": Theorems P, Q, Lemma 3.1).

## Verdict table (updated as I go)

| Statement | Verdict | Level |
|---|---|---|
| S1: zeros of power type, all p | PROVED (Steps 1, 2) | 1 |
| S2: n ≥ 3, smooth Ω, p = 2, polynomial tests | PROVED; the sign does not matter: for n ≥ 3 it is constant (Step 3) | 1 |
| S3: one Riesz transform, w on finitely many hyperplanes | PROVED (Step 3) | 1 |
| S4: smooth isolated zeros of finite type, p = 2 | PROVED, D = n+2μ (Step 3; uses the known criterion) | 1 |
| S5: local tests, all p | PROVED (Steps 1, 2) | 1 |

## Log

- 2026-12-30 16:26 PT skeleton saved.

## Step 1 (2026-12-30 16:28 PT): Theorems P and Q for linear maps with values in ℝ^d — PROVED

Notation of Report B1213: 𝒟 dyadic system, A_P, B_P ⊂ P subcubes of side 2^{−M}ℓ(P), κ_P ≥ 0. L: ℝⁿ → ℝ^d linear and onto (otherwise replace the target space by the range of L), m > 0. For a finite measure α on ℝ^d let I_α(s) := ∫|s−z|^mdα(z), |α| the mass, c_α the vector of the medians of the d coordinates, B(α) := I_α(c_α).

**Median facts in ℝ^d** (constants depend on m, d). (m1) I_α(s) ≤ C(|α||s−c|^m+I_α(c)). (m2) I_α(s) ≥ ½d^{−m/2}|α||s−c_α|^m: take a coordinate i with |s_i−(c_α)_i| ≥ d^{−1/2}|s−c_α|; half of α lies on the other side of (c_α)_i in this coordinate. (m3) B(α) ≤ CI_α(s) for all s; (m4) α ≤ α' ⟹ B(α) ≤ CB(α') (from (m1), (m2)).

**Theorem P'.** Theorem P of Report B1213 holds with b_P(y) = |Ly−d_P|^m, d_P ∈ ℝ^d, and the test functions 1_Q, 1_Q|Ly−c|^{m(p'−1)}, c ∈ ℝ^d.
*Proof.* The proof there uses the linear function e only through |e(y)−d|^m and (m1) to (m4): φ_K(y) = I_{α_K}(Ly) with α_K a measure on ℝ^d, increasing when K shrinks; A_K = |α_K|, B_K = B(α_K), c_H = c_{ν_H}; (1.2) uses (m1) and (m2) for ν_H at the point c_{α_K}; (1.3) uses (m2), (m3) and telescoping. Nothing else changes. ∎ Recall that only the sums over A_P ⊂ Q in (P1) and over B_P ⊂ Q in (P2) are needed.

**Lemma 1.1 (half sets in ℝ^d).** Let ω ≠ 0 be a finite measure on ℝ^d and d_ω its vector of coordinate medians. There is ε = ε(m,d) > 0 such that for every finite measure ν on ℝ^d: ω({z : I_ν(z) ≥ εI_ν(d_ω)}) ≥ ½|ω|.
*Proof.* Let |a+b|^m ≤ C_0(|a|^m+|b|^m), I_ν(d_ω) > 0 (it is finite in our use). Suppose Z := {I_ν < εI_ν(d_ω)} has ω(Z) > ½|ω|. Fix z_0 ∈ Z. For z ∈ Z: |ν||z−z_0|^m ≤ C_0(I_ν(z)+I_ν(z_0)) ≤ 2C_0εI_ν(d_ω) =: |ν|ϱ^m. So more than half of ω lies in the ball |z−z_0| ≤ ϱ, each coordinate median differs from that of z_0 by at most ϱ, and |d_ω−z_0| ≤ √dϱ. Then I_ν(d_ω) ≤ C_0(I_ν(z_0)+|ν||d_ω−z_0|^m) ≤ C_0ε(1+2C_0d^{m/2})I_ν(d_ω), impossible for small ε. ∎

**Theorem Q'.** T_♯f(x) := Σ_Pκ_P1_{A_P}(x)∫_{B_P}|Lx−Ly|^mf(y)dσ(y). If for all Q ∈ 𝒟, c ∈ ℝⁿ: ‖T_♯φ‖_{L^p(w)} ≤ ‖φ‖_{L^p(σ)} for φ = 1_Q, 1_Q|L(y−c)|^{m(p'−1)}, and ‖T_♯*ψ‖_{L^{p'}(σ)} ≤ ‖ψ‖_{L^{p'}(w)} for ψ = 1_Q, 1_Q|L(x−c)|^{m(p−1)}, then ‖T_♯‖ ≤ C(n,p,m,M,d).
*Proof.* As for Theorem Q. d_P := coordinate medians of L under w|_{A_P}, c_P := those of L under σ|_{B_P}, T_♯ ≤ C(S_1+E+S_2) with the kernels κ_P1_{A_P}1_{B_P} times |Lx−c_P|^m, |c_P−d_P|^m, |Ly−d_P|^m.
*S_2.* For φ ≥ 0 apply Lemma 1.1 to ω = L-image of w|_{A_P} and ν = L-image of φσ|_{B_P}: on a set A_P^♯ ⊂ A_P with w(A_P^♯) ≥ ½w(A_P), ∫_{B_P}|Lx−Ly|^mφdσ ≥ ε∫_{B_P}|Ly−d_P|^mφdσ. By (2.1) of Report B1213, ‖S_2φ‖_{L^p(w)} ≤ C‖T_♯φ‖_{L^p(w)}: (P2). (P1): by (m2) T_♯*1_Q(y) ≥ cΣ_{A_P⊂Q}κ_P1_{B_P}(y)w(A_P)|Ly−d_P|^m. So S_2 is bounded by Theorem P'. *S_1:* the same for T_♯*.
*E* (Theorem P with m = 0): by (m2) T_♯1_Q(x) ≥ cΣ_{B_P⊂Q}κ_P1_{A_P}(x)σ(B_P)|Lx−c_P|^m, and |Lx−c_P| ≥ d^{−1/2}|d_P−c_P| on a half set of A_P (take the coordinate in which |d_P−c_P| is largest, and the side of d_P away from c_P). With (2.1): (P2). (P1): the same for T_♯*. ∎

## Step 2 (2026-12-30 16:29 PT): S1 and S5 — PROVED

K(v) := Ω(v/|v|)|v|^{−n}, K(0) := 0. For kernels ≥ 0 the supremum over the truncations is the operator itself (monotone convergence), and tests for T hold for every operator with a smaller nonnegative kernel.

**S1.** *Necessity:* the test functions are bounded with bounded support, so they belong to L^p(σ), L^{p'}(w).
*Sufficiency.* The zero set Z of Ω is compact. For each θ₀ ∈ Z there is an open neighbourhood on S^{n−1} on which Ω(θ) ≈ Σ_j|L_jθ|^{m_j}. So there are finitely many open sets G_k, closed sets F_k ⊂ G_k whose interiors cover Z, and finite lists (L_{kj},m_{kj})_j with Ω ≈ Σ_j|L_{kj}θ|^{m_{kj}} on G_k. The pairs (L_i,m_i) of the statement are all (L_{kj},m_{kj}); they depend only on Ω. There is c_2 > 0 with Ω ≥ c_2 outside of ∪F_k.
Let T, T* pass the tests (constant 1).
(1) *Region Ω ≥ c_2:* Report B1213, Step 3 (R), which uses only the tests on 1_R: the operator with kernel K1_{Ω≥c_2} is bounded.
(2) *Directions in F_k:* by homogeneity K(v) ≈ Σ_j|L_{kj}v|^{m_{kj}}|v|^{−n−m_{kj}} for v/|v| ∈ G_k. Apply Lemma 3.1 of Report B1213 to F_k ⊂ G_k: with finitely many positions ω = (t,α,β),
K(x−y)1_{F_k}((x−y)/|x−y|) ≤ CΣ_ωΣ_jΣ_{P∈𝒟^t}ℓ(P)^{−n−m_{kj}}|L_{kj}(x−y)|^{m_{kj}}1_{A_P}(x)1_{B_P}(y),
and each of the operators T_♯^{k,j,ω} on the right is ≤ CT, because (x−y)/|x−y| ∈ G_k and |x−y| ≈ ℓ(P) on A_P×B_P, and at most C cubes P occur for given x, y. So T_♯^{k,j,ω} and its adjoint pass the tests with 1_R, 1_R|L_{kj}(y−c)|^{m_{kj}(p'−1)}, respectively 1_R, 1_R|L_{kj}(x−c)|^{m_{kj}(p−1)}, and are bounded by Theorem Q'.
T is at most C times the sum of these finitely many operators. **S1 is PROVED** (for all n ≥ 2, 1 < p < ∞, common point masses allowed; the zero set may be infinite, e.g. Ω = |θ₁|).

**S5.** Let k(x,y) ≈ |L(x−y)|^m|x−y|^{−n−m} for all x ≠ y (k(x,x) = 0). In each of the 3ⁿ adjacent systems 𝒟^t take M = 0, A_P = B_P = P, κ_P = ℓ(P)^{−n−m}. As in Report B1213, Step 2 (B13-S1): cT_♯^{(t)} ≤ T ≤ CΣ_tT_♯^{(t)}. Assume only the local tests
‖1_RT(1_Rη)‖_{L^p(w)} ≤ ‖1_Rη‖_{L^p(σ)}, η = 1, |L(y−c)|^{m(p'−1)}, and ‖1_RT*(1_Rζ)‖_{L^{p'}(σ)} ≤ ‖1_Rζ‖_{L^{p'}(w)}, ζ = 1, |L(x−c)|^{m(p−1)}.
They hold for each T_♯ = T_♯^{(t)} and R = Q ∈ 𝒟^t. In the proof of Theorem Q' the hypotheses (P1), (P2) of Theorem P' are needed only for the sums over P ⊂ Q (here A_P = B_P = P). All functions in these sums live on Q, and the comparison is local:
- S_2, (P2): for φ ≥ 0 supported in Q, (2.1) and Lemma 1.1 for the cubes P ⊂ Q give ‖Σ_{P⊂Q}κ_P1_P∫_P|Ly−d_P|^mφdσ‖_{L^p(w)} ≤ C‖Σ_{P⊂Q}κ_P1_{P^♯}∫_P|Lx−Ly|^mφdσ‖_{L^p(w)} ≤ C‖1_QT_♯φ‖_{L^p(w)}.
- S_2, (P1): Σ_{P⊂Q}κ_Pw(P)1_P|Ly−d_P|^m ≤ C1_QT_♯*1_Q.
- E: Σ_{P⊂Q}κ_P1_Pσ(P)|Lx−c_P|^m ≤ C1_QT_♯1_Q, then (2.1) for P ⊂ Q; the same for the dual. S_1 is S_2 for T_♯*.
So each T_♯^{(t)} is bounded by Theorem P', and so is T. **S5 is PROVED** (for every 1 < p < ∞).

## Step 3 (2026-12-30 16:29 PT): S2, S3, S4 — PROVED

**S2.** *The sign does not matter:* for n ≥ 3 the sphere S^{n−1} minus finitely many points is connected, so the real continuous function Ω has a constant sign there. Replace Ω by −Ω if necessary (T becomes −T): Ω ≥ 0. (For n = 2 this argument fails, e.g. Ω = θ₁.)
*The exponents can be taken even.* Let θ₀ be a zero, η ∈ θ₀^⊥ small, θ(η) = (1−|η|²)^{1/2}θ₀+η. As L_jθ₀ = 0: Ω(θ(η)) ≈ Σ_j|L_jη|^{m_j}. Join maps with the same exponent to one map, so m_1 < … < m_r. If L_k vanishes on θ₀^⊥∩∩_{j<k}ker L_j, then |L_kη| ≤ CΣ_{j<k}|L_jη| on θ₀^⊥, and |L_kη|^{m_k} ≤ CΣ_{j<k}|L_jη|^{m_j} for |η| ≤ 1; such an L_k can be omitted (go through k = 1,…,r in order). For every remaining k there is ξ ∈ θ₀^⊥ with L_jξ = 0 for the remaining j < k and L_kξ ≠ 0. Then h(t) := Ω(θ(tξ)) is C^∞ near 0, h ≥ 0 and h(t) ≈ |t|^{m_k}. So not all derivatives of h at 0 vanish, h(t) = at^ℓ(1+o(1)) with a ≠ 0, hence m_k = ℓ is an integer, and it is even because h ≥ 0 for t of both signs. The same relation holds on the sphere near θ₀, since L_jθ(η) = L_jη.
*End.* So all zeros are of power type with even exponents. By S1 for p = 2 (p'−1 = p−1 = 1), T is bounded iff T, T* pass the tests on 1_R and 1_R|L_i(y−c)|^{m_i}. As m_i is even, |L_i(y−c)|^{m_i} is a polynomial of degree m_i. So the tests on 1_Rq, deg q ≤ D := max_im_i (D := 0 without zeros), are sufficient; they are trivially necessary. **S2 is PROVED.**

**S3.** Let w = Σ_{j=1}^Nw_j, w_j carried by {x_i = ξ_j} (disjoint pieces). For x_i = ξ_j the truncated kernels are
φ_{a,b}(|x−y|)(ξ_j−y_i)|x−y|^{−n−1} = s_j(y)·φ_{a,b}(|x−y|)|x_i−y_i||x−y|^{−n−1}, s_j(y) := sgn(ξ_j−y_i), with 0 ≤ φ_{a,b} ≤ 1.
So R_{i;a,b}f = T⁺_{a,b}(s_jf) w_j-almost everywhere, and T⁺_{a,b}f = R_{i;a,b}(s_jf) there (where s_j = 0, both kernels vanish; replace s_j by 1 at these points). Hence ‖T⁺_{a,b}‖_{L^p(σ)→L^p(w_j)} = ‖R_{i;a,b}‖_{L^p(σ)→L^p(w_j)}, and
‖T⁺_{a,b}f‖^p_{L^p(w)} = Σ_j‖R_{i;a,b}(s_jf)‖^p_{L^p(w_j)} ≤ N‖R_{i;a,b}‖^p‖f‖^p_{L^p(σ)}.
So sup‖T⁺_{a,b}‖ ≤ N^{1/p}sup‖R_{i;a,b}‖; let a → 0, b → ∞ (monotone convergence). The converse is |R_{i;a,b}f| ≤ T⁺|f|. **S3 is PROVED,** with the constant N^{1/p}. (With B13-S1: in this case the four families of tests for T⁺ decide for R_i.)

**S4.** Let N be an integer with 2N ≥ N_i for all i. For u ∈ θ_i^⊥ small put Ω̃_i(u) := Ω((θ_i+u)/|θ_i+u|): C^∞, ≥ c|u|^{N_i}. Let P_i be its Taylor polynomial of degree 2N at 0. Then |Ω̃_i−P_i| ≤ C|u|^{2N+1} ≤ C|u|Ω̃_i, so ½Ω̃_i ≤ P_i ≤ 2Ω̃_i for |u| ≤ δ. For v ∈ ℝⁿ let s := v·θ_i, v' := v−sθ_i, and
H_i(v) := s^{2N}P_i(v'/s), Q_i(v) := H_i(v)+K|v'|^{2N}.
Both are homogeneous polynomials of degree 2N (|v'|² = |v|²−s²), and even functions. In the cone |v'| ≤ δs: H_i(v) ≈ |v|^{2N}Ω(v/|v|) and |v'|^{2N} ≤ C|v|^{2N}Ω(v/|v|), so Q_i(v) ≈ |v|^{2N}Ω(v/|v|). In the double cone |v'| ≤ δ|s| Q_i ≥ 0 with zeros only on ℝθ_i. Outside, |v'| ≥ c_δ|v|, and Q_i ≥ |v|^{2N} if K is large. So Q_i ≥ 0 vanishes exactly on ℝθ_i.
Choose one zero θ_j for each of the lines ℝθ_i and put Ω_μ := Π_jQ_j, μ = 2N·(number of lines): a homogeneous polynomial ≥ 0 of even degree.
*Comparison on S^{n−1}.* Near a chosen zero θ_j: Ω_μ ≈ Q_j ≈ Ω. Near −θ_j: Ω_μ(θ) ≈ Q_j(θ) = Q_j(−θ) ≈ Ω(−θ); if −θ_j is a zero, this is ≈ Ω(θ) by hypothesis; if Ω(−θ_j) > 0, then Ω_μ ≤ C ≤ CΩ. Elsewhere Ω ≥ c. So Ω_μ ≤ CΩ and Ω ≤ C(Ω_μ+Ω1_{Ω≥c_2}) for small c_2 > 0.
*End.* As in B12-S2: let T_1 have the kernel Ω_μ(x−y)|x−y|^{−n−μ} (Ω' = 1), D := n+2μ. If T, T* pass the tests on 1_R|q|, deg q ≤ D, then |T_1(1_Rq)| ≤ T_1(1_R|q|) ≤ CT(1_R|q|), the same for T_1^* and for all truncations, so T_1 is bounded by the known criterion. The operator with kernel K1_{Ω≥c_2} is bounded by (R) of Report B1213 (tests on 1_R). T ≤ C(T_1+this operator). Necessity is trivial. **S4 is PROVED** with D = n+2μ.

## Step 4 (2026-12-30 16:38 PT): Scope, dependence, self-check

**Dependence.** Steps 1 and 2 use Report B1213 (proof of Theorem P, (2.1), Lemma 3.1, (R)); a gap there would carry over to S1, S2, S4 and S5. S3 is independent of everything. S4 uses the known criterion for kernels Ω_mΩ', which the statement allows; S1, S2, S3, S5 do not. No unrefereed preprint, no hint: level 1.

**What is new compared with Report B1213.** (1) Lemma 1.1: for the vector of coordinate medians the "half set" argument works for maps with values in ℝ^d. (2) S1 allows infinite zero sets. (3) S5: for A_P = B_P = P all hypotheses of the dyadic theorem are local.
**Remarks.** In S1 the tests are global. The local version is proved only for kernels comparable with |L(x−y)|^m|x−y|^{−n−m} for all x ≠ y, as in S5. In S2 the number D is max m_i, the largest order of a zero. For n = 2 the sign of Ω can change, and S2 says nothing about this case.

**Self-check.** Steps 2 and 3 were re-read in the saved file, Step 1 was checked once. Numerical plausibility tests on nested chains (d = 2, M = 0, one atom of σ and one of w per cube, random search):
- global tests, 4 to 12 cubes: norm/test ≤ 1.23 for p = 2, m = 1 and ≤ 1.17 for p = 3, m = 1.5; no clear growth;
- local tests, p = 2: ≤ 1.30; p = 3: the ratio rises slowly with the length of the chain (1.22, 1.35, 1.41, 1.38, 1.72 for 4, 8, 12, 18, 26 cubes). This is not special to S5: with geometric weights the known unweighted case m = 0 gives 1.50, 1.65, 1.73, 1.75 for 10, 26, 60, 120 cubes, the chains with m = 1.5 give the same values, and the sequence levels off, as for Hardy's inequality.
These tests prove nothing; A_P ≠ B_P was not tested. Nobody else has checked the proofs.
**To audit first:** Lemma 1.1 and its use for S_2; in S2 the reduction to even exponents; in S4 the comparison near −θ_j; in S5 that (P1), (P2) are local.
