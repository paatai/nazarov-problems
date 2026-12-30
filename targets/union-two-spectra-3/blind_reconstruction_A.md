Curated by Paata Ivanisvili

# Blind reconstruction, problem N132 (uniform Zygmund inequalities for unions of two sets of frequencies)

Started 29 December 2026, 19:13 PT. Skeleton saved: 29 December 2026, 19:18 PT. Finished: 29 December 2026, 19:30 PT.
Input: only `exchange/blind_inputs/n132_blind_statements.md`. Level: 1 (no hints read).
Not opened: constructor's files, audits, sheets, papers of the project (also not the paper named in fact K3).

## Verdict table (updated after every step)
| Claim | Verdict | Where |
|---|---|---|
| S1 | PROVED | Sections 0-6 |
| S2 | PROVED | Section 8 (uses Sections 0, 1, 7) |
| S3 | PROVED (A = 15, error linear in ε) | Section 7 |
| S4 | PROVED (even with η/√2 in place of η) | Section 9 |
| S5 | PROVED (direct proof; void because of S6(a)) | Section 10 |
| S6 | PROVED ((a) with 1/32; (b) with any constant < 1/32) | Sections 11, 12 |
| S7 | PROVED | Section 13 |
| S8 | PROVED | Section 14 |
| S9 | PROVED | Section 15 |
| S10 | PROVED (c(m) explicit) | Section 16 |

## Main ideas (order of the proof)
1. Lemma 1: if for every measure m in (m_0,1) the number of orthonormal functions that nearly vanish on a set of measure ≥ m is bounded, then (with K2) the constant is uniform on (m_0,1). Soft argument: jump of a dimension function, one translation.
2. Lemma 0: for N orthonormal functions every sparse part of a density is O((R/N)^{1/2}) in L².
3. Theorem U: a function with ĥ(0) ≠ 0, bounded L² norm and negative spectrum in D dyadic blocks is bounded below off a small set, uniformly in the position of the blocks (Jensen's inequality, one scale after the other, Fejér kernels continued into the disc).
4. S1: triangular elimination i = 1,…,J with Theorem U. S3: elementary extremal computation (|g| ≤ ½, g = −½ on E, ∫g = 0). S2 = S3 + Lemma 1 with m_0 = 1/3.
Notation: κ without index in Sections 5–16 is (R/N)^{1/2}; κ′, κ_i, κ_D are thresholds.

---
# Part A. Theorem 1 (S1)

## 0. Conventions and the density lemma
e(x) = e^{2πix}. For t ∈ 𝕋: E−t = {x : x+t ∈ E}. Because E is fixed and ∫_E|f|² ≤ ‖f‖², trigonometric polynomials suffice in the definition of C(E,Λ).
γ_1,…,γ_N are orthonormal functions in L²_Λ, Λ finite; ρ(λ,λ′) = N^{−1}Σ_l γ̂_l(λ)·conj γ̂_l(λ′). The matrix ρ is N^{−1} times an orthogonal projection of rank N, so
ρ ≥ 0, tr ρ = 1, ‖ρ‖ = 1/N, ‖ρ‖²_HS = 1/N. For A, B ⊂ Λ put g_{AB} = N^{−1}Σ_l P_Aγ_l·conj(P_Bγ_l), a trigonometric polynomial. Then
(0.1)  ĝ_{AB}(k) = Σ_{a∈A, b∈B, a−b=k} ρ(a,b).   Always κ := (R/N)^{1/2}.

**Lemma 0.** Let 𝒦 be a set of integers each of which has at most R representations k = a−b, (a,b) ∈ A×B. Then Σ_{k∈𝒦}|ĝ_{AB}(k)|² ≤ κ².
*Proof.* Cauchy–Schwarz in (0.1): |ĝ_{AB}(k)|² ≤ R·Σ_{a−b=k}|ρ(a,b)|². Sum over k: at most R‖ρ‖²_HS = R/N. ∎

**Corollary 0.** If R(A) ≤ R, then g_{AA} = N^{−1}Σ_l|P_Aγ_l|² = p_A + w_A with the constant p_A = N^{−1}Σ_l‖P_Aγ_l‖² and ‖w_A‖ ≤ κ.
*Proof.* p_A = ĝ_{AA}(0). Every k ≠ 0 has at most R representations; Lemma 0 with 𝒦 = ℤ∖{0}. ∎

**(K2), short proof, for completeness.** Let Λ ⊂ ⋃_{ν≤J}Γ_ν, R(Γ_ν) ≤ R, F = 𝕋∖E, μ(F) ≤ 1/(4J²(1+R)). Split Λ into disjoint Γ′_ν ⊂ Γ_ν and f = Σf_ν accordingly.
∫_F|f_ν|² = μ(F)‖f_ν‖² + Σ_{λ≠λ′} f̂_ν(λ)conj f̂_ν(λ′)1̂_F(λ′−λ); the off-diagonal matrix has Hilbert–Schmidt norm at most (RΣ_{r≠0}|1̂_F(r)|²)^{1/2} ≤ (Rμ(F))^{1/2}. So
∫_F|f|² ≤ JΣ_ν∫_F|f_ν|² ≤ J(μ(F)+(Rμ(F))^{1/2})‖f‖² ≤ [1/(4J(1+R)) + ½(R/(1+R))^{1/2}]‖f‖² ≤ ½‖f‖², because (R/(1+R))^{1/2} ≤ 1−1/(2(1+R)). Hence C(E,Λ) ≤ 2. ∎

## 1. Reduction lemma ("bounded dimension implies uniform constant")
**Lemma 1.** Let 0 ≤ m_0 < 1 and let 𝓛 be a non-empty family of subsets of ℤ. Suppose
(i) there are m_1 ∈ (m_0,1) and C_1 < ∞ with C(E,Λ) ≤ C_1 for all Λ ∈ 𝓛 and all E with μ(E) ≥ m_1;
(ii) for every m ∈ (m_0,1) there are N(m) ∈ ℕ and ε(m) > 0 such that N^{−1}Σ_{l≤N}∫_E|γ_l|² > ε(m) with N = N(m), for all Λ ∈ 𝓛, all E with μ(E) ≥ m and all orthonormal γ_1,…,γ_N ∈ L²_Λ.
Then for every m ∈ (m_0,1): sup{C(E,Λ) : Λ ∈ 𝓛, μ(E) ≥ m} < ∞.

*Proof.* For m ∈ (m_0,1) let d(m) be the largest integer d ≥ 0 with the property: for every ε > 0 there are Λ ∈ 𝓛, E with μ(E) ≥ m and a d-dimensional subspace V ⊂ L²_Λ with
∫_E|v|² ≤ ε‖v‖² for all v ∈ V. By (ii) d(m) ≤ N(m)−1 < ∞ (an orthonormal family of N(m) elements of V would contradict (ii)). d is non-increasing in m, and d(m) = 0 for m ≥ m_1 by (i).
If d(m) = 0, then for some ε > 0 no f ∈ L²_Λ, f ≠ 0, Λ ∈ 𝓛, satisfies ∫_E|f|² ≤ ε‖f‖² with μ(E) ≥ m, that is, C(E,Λ) ≤ 1/ε. So it is enough to show d ≡ 0 on (m_0,1).

Suppose not; put b = sup{m : d(m) ≥ 1} ∈ (m_0,m_1]. Then d = 0 on (b,1) and d ≥ 1 on (m_0,b). As d is integer valued and non-increasing, there is a ∈ (m_0,b) with d ≡ d_0 ≥ 1 on (a,b).
Put c = (a+b)/2 and δ = min{(b−a)/4, (b−b²)/2} > 0. Choose m_n ↑ b, m_n ∈ (a,b), and Λ_n ∈ 𝓛, E_n with μ(E_n) ≥ m_n, V_n ⊂ L²_{Λ_n}, dim V_n = d_0, ∫_{E_n}|v|² ≤ n^{−1}‖v‖² on V_n.
Then μ(E_n) → b: if μ(E_n) ≥ b+κ for infinitely many n with some κ > 0, b+κ < 1, then d(b+κ) ≥ d_0 ≥ 1, impossible.

*Choice of a shift.* t ↦ μ(E_n∩(E_n−t)) is continuous on 𝕋, equals μ(E_n) at t = 0 and has mean value μ(E_n)². For large n, δ < μ(E_n)−μ(E_n)², so there is t_n with μ(E_n′) = μ(E_n)−δ for E_n′ = E_n∩(E_n−t_n).
For large n μ(E_n′) ≥ c. Let V_n′ = {v(·+t_n) : v ∈ V_n} ⊂ L²_{Λ_n}. For w = v(·+t_n): ∫_{E_n−t_n}|w|² = ∫_{E_n}|v|² ≤ n^{−1}‖w‖².

*V_n′ is close to V_n.* Let κ_n = max{dist(w,V_n) : w ∈ V_n′, ‖w‖ = 1}. Claim κ_n → 0. Otherwise κ_n ≥ κ > 0 for infinitely many n; take w_n ∈ V_n′ of norm 1 with dist(w_n,V_n) ≥ κ and W_n = V_n⊕ℂw_n.
For u = v+zw_n ∈ W_n: |z|κ ≤ dist(u,V_n) ≤ ‖u‖, ‖v‖ ≤ (1+1/κ)‖u‖, hence (∫_{E_n′}|u|²)^{1/2} ≤ n^{−1/2}(‖v‖+|z|) ≤ n^{−1/2}(1+2/κ)‖u‖. So d(c) ≥ d_0+1, while c ∈ (a,b). Contradiction.

*Gain of measure.* Let κ_n < 1. The orthogonal projection onto V_n maps V_n′ injectively, hence (equal dimensions) onto V_n, and is bounded below by 1−κ_n on V_n′. So every v ∈ V_n, ‖v‖ = 1, is the projection of some
w ∈ V_n′ with ‖w‖ ≤ 1/(1−κ_n), ‖v−w‖ ≤ κ_n/(1−κ_n), and (∫_{E_n−t_n}|v|²)^{1/2} ≤ (κ_n+n^{−1/2})/(1−κ_n) → 0. Thus V_n is uniformly small on E_n∪(E_n−t_n), a set of measure μ(E_n)+δ ≥ b+δ/2 for large n.
Hence d(b+δ/2) ≥ d_0 ≥ 1 with b < b+δ/2 < 1: contradiction. ∎

**Remark 1.** If 𝓛 contains with Λ all finite subsets of Λ, it is enough to know (ii) for finite Λ ∈ 𝓛 (with ε(m)/2 for general Λ): approximate γ_l by P_{F}γ_l, F ↑ Λ finite, and orthonormalize; the Gram matrix tends to the unit matrix.

## 2. Analytic tools
P_r(t) = Σ_k r^{|k|}e_k(t) = (1−r²)/((1−r)²+4r sin²πt) (0 ≤ r < 1; P_0 = 1). log⁺ = max(log,0). "Analytic" = trigonometric polynomial H = Σ_{k≥0}Ĥ(k)e_k; for it H_r = Σ_{k≥0}r^kĤ(k)e_k = H∗P_r.

**Lemma 2.** Let H be analytic, 0 ≤ r < 1, y ∈ 𝕋, |H_r(y)| ≥ a > 0, (|H|²∗P_r)(y) ≤ B, 0 < κ < 1 and S = {z ∈ 𝕋 : |H(z)| ≤ κ}. Then (1_S∗P_r)(y) ≤ [log⁺(1/a) + ½log⁺B + ½]/log(1/κ).
*Proof.* log|Σ_kĤ(k)ζ^k| is subharmonic, so log a ≤ ∫P_r(y−z)log|H(z)|dz. Let ω = (1_S∗P_r)(y). The part over S is ≤ −ω log(1/κ). If ω < 1, by Jensen's inequality the part over S^c is
≤ ½(1−ω)log(B/(1−ω)) ≤ ½log⁺B + ½·e^{−1}; if ω = 1 it is 0. ∎

**Lemma 3.** Let n ∈ ℕ, r = e^{−1/n}, P = P_r and F_n = Σ_{|l|<n}(1−|l|/n)e_l (Fejér kernel), F_n^{[r]} = Σ_{|l|<n}(1−|l|/n)r^{−l}e_l. Then for all t ∈ 𝕋, x,y,z ∈ 𝕋, A ≥ 1:
(a) |F_n^{[r]}(t)| ≤ 6P(t);  (b) ∫_{|t|>A/n}P(t)dt ≤ 1/A;  (c) if |x−y| ≤ A/n, then P(x−z) ≤ (1+11A)²P(y−z).
*Proof.* (a) F_n(ζ) = (1/n)(sin πnζ/sin πζ)² for complex ζ, and F_n^{[r]}(t) = F_n(t−i/(2πn)). Here |sin(πnt−i/2)|² = sin²πnt+sinh²½ ≤ cosh²½ < 1.272 and |sin(πt−i/(2n))|² = sin²πt+sinh²(1/(2n)) ≥ sin²πt+1/(4n²).
Since 1−r ≤ 1/n, (1−r)²+4r sin²πt ≤ 4(sin²πt+1/(4n²)); and 1−r² = 1−e^{−2/n} ≥ (1−e^{−2})/n ≥ 0.864/n by concavity. So |F_n^{[r]}(t)|/P(t) ≤ (1.272/n)·4/(1−r²) ≤ 5.9.
(b) For |t| ≤ ½: P(t) ≤ (1−r²)/(4r·4t²) ≤ (2/n)·e/(16t²), so the integral is ≤ 2·(e/(8n))·(n/A) < 1/A.
(c) P(t) = (1−r²)/|1−re(t)|². |1−re(y−z)| ≤ |1−re(x−z)|+2π|x−y| ≤ |1−re(x−z)|+2πA/n, and 1/n ≤ (1−r)/(1−e^{−1}) ≤ 1.6(1−r) ≤ 1.6|1−re(x−z)|; 2π·1.6 ≤ 10.1; so |1−re(y−z)| ≤ (1+10.1A)|1−re(x−z)|. ∎

## 3. Step lemma
**Lemma 4.** For all θ, κ ∈ (0,1), B_0 ≥ 1, q ≥ 1 there is κ′ = κ′(θ,κ,B_0,q) ∈ (0,1) such that the following holds. Let n, L ∈ ℕ, n ≤ L ≤ qn, let h be a trigonometric polynomial with ĥ(k) = 0 for k < −L and ‖h‖ ≤ B_0. Then
μ{|h| ≤ κ′} ≤ μ{|h∗F_n| ≤ κ} + θ.
*Proof.* Let r = e^{−1/n}, P = P_r, H = e_Lh; H is analytic and |H| = |h|.
*Step 1:* |h∗F_n| ≤ C_0·|H_r|∗P with C_0 = 6e^q. Indeed (h∗F_n)(x) = ∫H(y)Q(y)dy, Q(y) = e_{−L}(y)F_n(x−y) = Σ_{|l|<n}(1−|l|/n)e(lx)e_{−(L+l)}(y), and all L+l > 0 because n ≤ L. By Parseval we may multiply Ĥ(j) by r^j and the coefficient of e_{−j} in Q by r^{−j}:
(h∗F_n)(x) = ∫H_r(y)·r^{−L}e_{−L}(y)F_n^{[r]}(x−y)dy. Here r^{−L} = e^{L/n} ≤ e^q, and Lemma 3(a) gives the claim.
*Step 2.* Let B_1 = 2B_0²/θ, a = κ/(2C_0), A = max(1,4B_1/a²), B_2 = 4B_1²/a². Let x be a point with |(h∗F_n)(x)| > κ and (|h|²∗P∗P)(x) ≤ B_1. Let Y = {y : |H_r(y)| ≥ a}. By Step 1, and |H_r|² ≤ |H|²∗P,
2a = κ/C_0 ≤ (|H_r|∗P)(x) ≤ a + (∫_YP(x−y)dy)^{1/2}·((|h|²∗P∗P)(x))^{1/2}, so ∫_YP(x−y)dy ≥ a²/B_1.
The set of y with |y−x| > A/n has P(x−·)-measure ≤ 1/A ≤ a²/(4B_1) (Lemma 3(b)); the set where (|h|²∗P)(y) > B_2 has P(x−·)-measure ≤ B_1/B_2 = a²/(4B_1). So there is y ∈ Y with |y−x| ≤ A/n and (|h|²∗P)(y) ≤ B_2.
Let S = {|h| ≤ κ′}. Lemma 2 at y and Lemma 3(c) give (1_S∗P)(x) ≤ (1+11A)²·[log⁺(1/a)+½log⁺B_2+½]/log(1/κ′) =: η(κ′), and η(κ′) → 0 as κ′ → 0. Choose κ′ with η(κ′) ≤ θ/2.
*Step 3.* 1_S∗P ≤ 1 everywhere and ∫|h|²∗P∗P = ‖h‖² ≤ B_0². Therefore μ(S) = ∫1_S∗P dμ ≤ μ{|h∗F_n| ≤ κ} + μ{|h|²∗P∗P > B_1} + η(κ′) ≤ μ{|h∗F_n| ≤ κ} + θ/2 + θ/2. ∎

## 4. Uniqueness theorem for D negative dyadic blocks
Dyadic block of index s ≥ 0: 𝓑_s = {k ∈ ℤ : −2^{s+1} < k ≤ −2^s}.

**Theorem U.** For D ∈ {0,1,2,…}, c_0 ∈ (0,1], B_0 ≥ 1, θ ∈ (0,1) there is κ = κ_D(θ,c_0,B_0) ∈ (0,1) such that: if h is a trigonometric polynomial with ‖h‖ ≤ B_0, |ĥ(0)| ≥ c_0, whose negative frequencies
(k < 0 with ĥ(k) ≠ 0) lie in at most D dyadic blocks, then μ{|h| ≤ κ} ≤ θ. (The position of the blocks does not enter.)

*Proof.* Induction on D. D = 0: h is analytic. Lemma 2 with r = 0 (H_0 = ĥ(0), P_0 = 1, B = B_0²) gives μ{|h| ≤ κ} ≤ [log(1/c_0)+log B_0+½]/log(1/κ), which is ≤ θ for suitable κ.
D−1 → D (D ≥ 1): we may assume that h has a frequency in exactly D blocks; let s be the largest index and n = 2^s. Then ĥ(k) = 0 for k < −2n (even for k ≤ −2n). Let f = h∗F_n. Since F̂_n(k) = 0 for |k| ≥ n = 2^s,
f has no frequency in 𝓑_s; the other negative frequencies of f lie in the D−1 remaining blocks. Also f̂(0) = ĥ(0) and ‖f‖ ≤ ‖h‖ ≤ B_0. By the induction hypothesis μ{|f| ≤ κ_{D−1}(θ/2,c_0,B_0)} ≤ θ/2.
Lemma 4 with L = 2n, q = 2, κ = κ_{D−1}(θ/2,c_0,B_0) and θ/2 in place of θ gives μ{|h| ≤ κ′} ≤ θ/2+θ/2 with κ′ = κ′(θ/2,κ_{D−1}(θ/2,c_0,B_0),B_0,2) =: κ_D(θ,c_0,B_0)
(take also the minimum with κ_{D−1}(θ,c_0,B_0) so that fewer blocks are covered). ∎

*Remark 2.* The lacunarity is used only through "largest negative frequency ≤ 2 × smallest one" inside a block; blocks [δL,L] with fixed δ would do as well (q = 1/δ).
The theorem fails for unrestricted negative spectrum, of course (h = 1_{E^c}).

## 5. Proof of S1, general part
Fix J, R, D. Let 𝓛 be the family of all Λ as in S1. 𝓛 is closed under passing to subsets (restrict the sets Λ^(i); numbers of representations decrease). (K2) gives hypothesis (i) of Lemma 1 for some m_1 < 1.
So by Lemma 1 (with m_0 = 0) and Remark 1 it is enough to prove for every m ∈ (0,1):

**Proposition 5.** There are N ∈ ℕ and ε > 0, depending on J, R, D, m, such that N^{−1}Σ_{l≤N}∫_E|γ_l|² > ε for all finite Λ ∈ 𝓛, all E with μ(E) ≥ m and all orthonormal γ_1,…,γ_N ∈ L²_Λ.

*Proof. Notation.* Suppose N^{−1}Σ_l∫_E|γ_l|² ≤ ε and κ = (R/N)^{1/2} ≤ 1. Write P_i = P_{Λ^(i)}, g_{ji} = N^{−1}Σ_lP_jγ_l·conj(P_iγ_l), p_i = ĝ_{ii}(0) = N^{−1}Σ_l‖P_iγ_l‖². Then Σ_ip_i = 1 and ĝ_{ji}(0) = 0 for i ≠ j (disjoint spectra).
*(a) Size.* Split Λ into disjoint Γ′_ν ⊂ Γ_ν (ν ≤ J). R(Λ^(i)∩Γ′_ν) ≤ R, so Corollary 0 gives g_{ii} ≤ JΣ_νN^{−1}Σ_l|P_{Λ^(i)∩Γ′_ν}γ_l|² ≤ Jp_i + W_i with ‖W_i‖ ≤ J²κ. As |g_{ji}|² ≤ g_{jj}g_{ii}:
‖g_{ji}‖ ≤ ½‖g_{ii}+g_{jj}‖ ≤ J+J² ≤ 2J², and ∫|g_{ji}|dμ ≤ (p_jp_i)^{1/2}.
*(b) Spectrum.* Let i ≤ j. By (0.1) ĝ_{ji}(k) = Σρ(λ′,λ) over λ′ ∈ Λ^(j), λ ∈ Λ^(i), λ′−λ = k. By hypothesis the k < 0 with more than R such representations lie in at most D blocks 𝓑_s. By Lemma 0 the part of g_{ji} with the other negative frequencies has norm ≤ κ.
*(c) On E.* Σ_{j=1}^Jg_{ji} = N^{−1}Σ_lγ_l·conj(P_iγ_l), so by Cauchy–Schwarz ∫_E|Σ_jg_{ji}|dμ ≤ ε^{1/2}p_i^{1/2} ≤ ε^{1/2}.

*Constants, chosen in the order i = J, J−1, …, 1:* c_J = 1/(2J), κ_i = κ_{JD}(m/4, c_i, 2J³) (Theorem U with JD blocks), and for i < J: c_i = min{1/(2J), min_{i′>i}(mκ_{i′}/(4J))²}.
Finally choose ε and N so that ε^{1/2} ≤ mκ_i/8 and Jκ ≤ mκ_i/8 for all i, and κ ≤ 1.

*Claim: p_i ≤ c_i for i = 1,…,J.* Let i be the smallest index with p_i > c_i. Put h = Σ_{j≥i}g_{ji} = h⁰+h¹, where h¹ collects from every g_{ji}, j ≥ i, the "other" negative frequencies of (b): ‖h¹‖ ≤ Jκ.
h⁰ has negative frequencies in at most JD blocks; ĥ⁰(0) = p_i > c_i. More precisely h⁰ = Σ_jg⁰_{ji} with g⁰_{ji} a Fourier projection of g_{ji}, so ‖h⁰‖ ≤ J·2J² = 2J³. By Theorem U μ{|h⁰| ≤ κ_i} ≤ m/4, so
∫_E|h⁰|dμ ≥ κ_i(m−m/4) = ¾mκ_i.
On the other hand h⁰ = Σ_{j=1}^Jg_{ji} − Σ_{j<i}g_{ji} − h¹, and by (c), (a) and p_j ≤ c_j for j < i:
∫_E|h⁰|dμ ≤ ε^{1/2} + Σ_{j<i}(p_jp_i)^{1/2} + Jκ ≤ mκ_i/8 + J·mκ_i/(4J) + mκ_i/8 = ½mκ_i. Contradiction, since κ_i > 0. So the claim holds.
Consequently 1 = Σp_i ≤ J·1/(2J) = ½, a contradiction. ∎

This proves the general part of S1: G(m) = sup{C(E,Λ) : Λ ∈ 𝓛, μ(E) ≥ m} is finite for 0 < m < 1 by Lemma 1, and G(1) = 1; G ≥ 1 because C(E,Λ) ≥ 1 for Λ ≠ ∅.

## 6. Proof of S1 (a)–(d)
Let R(Λ_1), R(Λ_2) ≤ R (R ≥ 1) and Λ = Λ_1∪Λ_2.
**(a)** Let {k ≥ 1 : M(−k) > R} meet at most D intervals [2^s,2^{s+1}). Take J = 2, Γ_ν = Λ_ν, Λ^(1) = Λ_2∖Λ_1, Λ^(2) = Λ_1. For i = j no k ≠ 0 has more than R representations. For (i,j) = (1,2) the representations
k = λ′−λ, λ ∈ Λ_2∖Λ_1, λ′ ∈ Λ_1, k < 0, are at most M(k) = M(−|k|) many; if there are more than R of them, then |k| lies in one of the D intervals, that is, k ∈ (−2^{s+1},−2^s]. So the general part applies with (2,R,D).
**(b)** Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ: a−b ≥ 0 always, so M(−k) = 0 for k ≥ 1; (a) with D = 0.
**(c)** {k ≥ 1 : M(−k) > R} ⊂ [δL,L]∩[1,∞), which meets at most D = ⌊log_2(1/δ)⌋+2 of the intervals [2^s,2^{s+1}); apply (a).
**(d)** Λ_1∩Λ_2 = ∅. Call {λ,λ′} ⊂ Λ a *bad pair* if one of its elements is a ∈ Λ_1, the other one b ∈ Λ_2, M(a−b) > R and |a−b| ∉ ⋃_{s∈𝒮}[2^s,2^{s+1}). For λ ∈ Λ let rk(λ) be the largest r such that there are
λ_0 < λ_1 < … < λ_r = λ in Λ with all {λ_{i−1},λ_i} bad. By hypothesis rk(λ) ∈ {0,…,J−1}. Put Λ^(i) = {λ : rk(λ) = i−1}, i = 1,…,J: a disjoint union. If {λ′,λ} is bad and λ′ < λ, then rk(λ) ≥ rk(λ′)+1.
Let i ≤ j, k < 0, |k| ∉ ⋃_{s∈𝒮}[2^s,2^{s+1}), and consider the representations k = λ′−λ with λ ∈ Λ^(i), λ′ ∈ Λ^(j). Here λ′ < λ and rk(λ′) = j−1 ≥ i−1 = rk(λ), so {λ′,λ} is not bad. There are at most R representations with
λ,λ′ ∈ Λ_1 and at most R with λ,λ′ ∈ Λ_2. If there is one with λ ∈ Λ_1, λ′ ∈ Λ_2, then (not bad!) M(−k) ≤ R, so there are at most R of this type; if there is one with λ ∈ Λ_2, λ′ ∈ Λ_1, then M(k) ≤ R, so again at most R.
Altogether at most 4R. Hence the k < 0 with more than 4R representations lie in ⋃_{s∈𝒮}(−2^{s+1},−2^s]: at most D blocks. As J ≥ 2, Λ is contained in a union of J sets with R(Γ_ν) ≤ R ≤ 4R, and the general part applies with (J,4R,D). ∎

**Result: S1 is PROVED (level 1).** The case J = 1, D = 0 contains (K1).

---
# Part B. Theorem 2 (S2) and S3

## 7. Proof of S3
*Setting.* α_i = P_{Λ_1}γ_i, β_i = P_{Λ_2}γ_i, G_1 = N^{−1}Σ|α_i|², G_2 = N^{−1}Σ|β_i|², g = N^{−1}Σα_i·conj β_i, κ = (R/N)^{1/2} ≤ 1, m = μ(E), G = N^{−1}Σ|γ_i|² = G_1+G_2+2Re g ≥ 0.
**Lemma 6.** Let w = ½(G_1+G_2−1). Then ‖w‖ ≤ κ, ½+w ≥ 0, |g| ≤ ½+w, ∫g dμ = 0, ‖g‖ ≤ ½+κ, and |½+g|² ≤ ½G+w².
*Proof.* By Corollary 0 G_j = p_j+w_j, ‖w_j‖ ≤ κ, p_1+p_2 = N^{−1}Σ‖γ_i‖² = 1; w = ½(w_1+w_2). |g| ≤ (G_1G_2)^{1/2} ≤ ½(G_1+G_2) = ½+w. ∫g = N^{−1}Σ⟨α_i,β_i⟩ = 0 because Λ_1∩Λ_2 = ∅.
|½+g|² = ¼+Re g+|g|² ≤ ¼+Re g+(½+w)² = (½+w+Re g)+w² = ½G+w². ∎

**Theorem 7 (S3 with explicit constants).** If ∫_EG dμ ≤ ε, then m ≤ 1/3 + (8/9)Re∫g²dμ + (4/3)ε + (128/9)κ.
*Proof.* Let u = Re g, v = Im g. Since u²+v² ≤ (½+w)², Re g² = u²−v² ≥ 2u²−(½+w)².
*On E.* Let Q = ½G = ½+w+u ≥ 0, ∫_EQ ≤ ε/2. Then u = Q−(½+w) and 2u²−(½+w)² ≥ (½+w)²−4Q(½+w). Now ∫_E(½+w)² ≥ m/4+∫_Ew ≥ m/4−κ, and because Q ≤ (½+w)+|u| ≤ 1+2|w|,
4∫_EQ(½+w) ≤ 2∫_EQ+4∫_EQ|w| ≤ ε+4∫(1+2|w|)|w| ≤ ε+4κ+8κ² ≤ ε+12κ. So ∫_ERe g² ≥ m/4−ε−13κ.
*On E^c.* 2u² ≥ u−1/8 (this is 2(u−¼)² ≥ 0). ∫_{E^c}(½+w)² ≤ (1−m)/4+κ+κ² ≤ (1−m)/4+2κ. As ∫u = 0, ∫_{E^c}u = −∫_Eu = ∫_E(½+w)−∫_EQ ≥ m/2−κ−ε/2. So
∫_{E^c}Re g² ≥ ∫_{E^c}u−(1−m)/8−∫_{E^c}(½+w)² ≥ m/2−(3/8)(1−m)−ε/2−3κ.
*Sum.* Re∫g² ≥ m/4+m/2+3m/8−3/8−(3/2)ε−16κ = (9/8)m−3/8−(3/2)ε−16κ. Multiply by 8/9. ∎

**S3 follows with A = 15:** N^{−1}Σ∫_E|γ_i|² ≤ 1 always, so we may replace ε by min(ε,1) ≤ ε^{1/2}. The error is even linear in ε. **S3 is PROVED (level 1).**
*Remark 3.* Without errors the same computation with Cauchy–Schwarz on E^c gives Re∫g² ≥ (3m−1)/(4(1−m)); its tangent line at m = 1/3 is the inequality of S3.

## 8. Proof of S2
Let 𝓛 be the family of all Λ = Λ_1∪Λ_2 with R(Λ_1), R(Λ_2) ≤ R and min{M(k),M(−k)} ≤ R for all k ≥ 1. Replacing Λ_2 by Λ_2∖Λ_1 changes neither Λ nor the hypotheses (M(k) can only decrease), so we may assume Λ_1∩Λ_2 = ∅.
𝓛 is closed under passing to subsets. We apply Lemma 1 with m_0 = 1/3. Hypothesis (i) is (K2) with J = 2. Hypothesis (ii), by Remark 1 for finite Λ: let m ∈ (1/3,1), μ(E) ≥ m, γ_1,…,γ_N ∈ L²_Λ orthonormal,
N^{−1}Σ∫_E|γ_i|² ≤ ε, κ = (R/N)^{1/2} ≤ 1. For k ≥ 1 let k* ∈ {k,−k} with M(k*) ≤ R. By Lemma 0 (A = Λ_1, B = Λ_2, 𝒦 = {k* : k ≥ 1}) Σ_{k≥1}|ĝ(k*)|² ≤ κ². Since ĝ(0) = 0,
|∫g²dμ| = |Σ_kĝ(k)ĝ(−k)| = 2|Σ_{k≥1}ĝ(k*)ĝ(−k*)| ≤ 2κ‖g‖ ≤ 2κ(½+κ) ≤ 3κ.
Theorem 7 gives m ≤ μ(E) ≤ 1/3+(8/3)κ+(4/3)ε+(128/9)κ ≤ 1/3+(4/3)ε+17κ. This is false if ε = ε(m) = (m−1/3)/4 and N = N(m) is so large that 17κ < (m−1/3)/2 (and κ ≤ 1).
So (ii) holds and Lemma 1 gives sup{C(E,Λ) : Λ ∈ 𝓛, μ(E) ≥ m} =: H(R,m) < ∞ for 1/3 < m < 1; for m = 1 the constant is 1.
*The parenthesis in S2:* if min{M(k),M(−k)} ≥ 1 for some k ≥ 1, then a−b = k and a′−b′ = −k, so a+a′ = b+b′ with a,a′ ∈ Λ_1, b,b′ ∈ Λ_2. If this equation has no solution, the minimum is always 0 ≤ R. ∎

**S2 is PROVED (level 1).**

---
# Part C. The remaining statements, in the order of the file

## 9. Proof of S4 (notation of Section 7; w as in Lemma 6)
Let σ = 1−2·1_E (so σ = −1 on E, +1 on E^c) and D(x) = N^{−1}Σ_i|α_i(x)−σ(x)β_i(x)|².
*Step 1: ∫D dμ ≤ η².* On E D = G, so ∫_ED = ε′ := ∫_EG ≤ ε. On E^c D = G_1+G_2−2Re g; because ∫Re g = 0,
∫_{E^c}D = ∫_{E^c}(G_1+G_2)+2∫_ERe g = ∫_{E^c}(G_1+G_2)+∫_E(G−G_1−G_2) = 1−2∫_E(G_1+G_2)+ε′ = 1−2∫_E(1+2w)+ε′ ≤ 1−2m+4κ+ε′. Sum: ≤ 1−2m+2ε+4κ = η².
*Step 2: two nearly constant functions.* Fix t and a unitary N×N matrix U with Σ_{i,j}U_{ij}(A_t)_{ij} = ‖A_t‖_{S_1}. Put
F_1(x) = N^{−1}ΣU_{ij}α_i(x+t)conj α_j(x), F_2(x) = N^{−1}ΣU_{ij}β_i(x+t)conj β_j(x), a = ∫F_1 = N^{−1}‖A_t‖_{S_1} ≥ 0, b = ∫F_2 ∈ ℂ.
Then ‖F_1−a‖ ≤ κ: with the matrix X = (α̂_i(λ))_{i≤N,λ∈Λ_1} we have F̂_1(k) = Σ_{λ−λ′=k}e(λt)T(λ,λ′), T = N^{−1}XᵀU·conj X; ‖X‖ ≤ 1 (compression of an orthonormal system) and ‖X‖²_HS = Σ‖α_i‖² ≤ N, so ‖T‖_HS ≤ N^{−1/2}
and Σ_{k≠0}|F̂_1(k)|² ≤ R‖T‖²_HS ≤ κ² as in Lemma 0. In the same way ‖F_2−b‖ ≤ κ.
*Step 3: comparison.* Let σ_t(x) = σ(x+t)σ(x). Then
F_1(x)−σ_t(x)F_2(x) = N^{−1}Σ_{i,j}U_{ij}[(α_i−σβ_i)(x+t)·conj α_j(x) + (σβ_i)(x+t)·conj((α_j−σβ_j)(x))].
As |ΣU_{ij}y_i conj z_j| ≤ |y||z|, |F_1−σ_tF_2|(x) ≤ D(x+t)^{1/2}G_1(x)^{1/2}+G_2(x+t)^{1/2}D(x)^{1/2}, and ∫|F_1−σ_tF_2| ≤ (∫D)^{1/2}(p_1^{1/2}+p_2^{1/2}) ≤ √2·η since p_1+p_2 = 1.
*Step 4.* σ_t = −1 exactly on the set of measure s = s(t) in the statement. Hence
√2·η ≥ ∫|a−σ_tb| − ∫|F_1−a| − ∫|F_2−b| ≥ s|a+b|+(1−s)|a−b|−2κ ≥ min{s,1−s}(|a+b|+|a−b|)−2κ ≥ 2a·min{s,1−s}−2κ.
So **min{s(t),1−s(t)}·N^{−1}‖A_t‖_{S_1} ≤ η/√2+κ ≤ η+(R/N)^{1/2}.** ∎   **S4 is PROVED (level 1)**, with the better factor 1/√2.

## 10. Proof of S5
*Logical remark.* By S6(a) (Section 11) (ARITH_R) is false for every R ≥ 1, so S5 is void. Here is a direct proof that does not use this.
**Lemma 8.** For E with μ(E) = m ∈ (0,1) and k ≠ 0: |1̂_E(k)| ≤ sin(πm)/π. *Proof.* |1̂_E(k)| = ∫_Ecos(2π(kx+φ))dx for some φ; cos(2π(kx+φ)) has the same distribution as cos 2πx, so the integral over a set of measure m is at most ∫_{−m/2}^{m/2}cos 2πx dx. ∎
**Lemma 9.** Let Λ_1, Λ_2 be finite, disjoint, R(Λ_j) ≤ R, ρ a state with ‖ρ‖ ≤ 1/N, S ⊂ ℤ finite. Then Σ_{k∈S}|D_k(ρ)| ≤ ½+R|S|³/(2N).
*Proof.* Let ρ_λ = ρ(λ,λ) ≤ 1/N. |ρ(a,b)| ≤ (ρ_aρ_b)^{1/2} ≤ ½(ρ_a+ρ_b), so Σ_{k∈S}|D_k| ≤ ½Σ_{a∈Λ_1}n_aρ_a+½Σ_{b∈Λ_2}n′_bρ_b with n_a = #{k ∈ S : a−k ∈ Λ_2}, n′_b = #{k ∈ S : b+k ∈ Λ_1}.
If n_a ≥ 2, there are k ≠ k′ in S with (a−k)−(a−k′) = k′−k, both terms in Λ_2; for given {k,k′} there are at most R such a. So at most R|S|²/2 elements a have n_a ≥ 2, and n_a ≤ |S| always: Σ_an_aρ_a ≤ Σ_aρ_a+R|S|³/(2N).
The same for b. Add, and use Σ_aρ_a+Σ_bρ_b = 1. ∎

*Proof of S5.* We may assume Λ_1∩Λ_2 = ∅. By Lemma 1 (m_0 = 0; (i) is (K2)) and Remark 1 it is enough to exclude, for given m ∈ (0,1), finite systems with N^{−1}Σ∫_E|γ_i|² ≤ ε, μ(E) ≥ m, when N is large and ε small.
Take E′ ⊂ E with μ(E′) = m. From ∫_{E′}(1+2w+2Re g) ≤ ε we get (10.1) Re∫_{E′}g ≤ −m/2+ε/2+κ. Define δ_m > 0 by sin(πm)/(πm) = 1−2δ_m.
Let ε₁ = (mδ_m/8)², let η ≤ 1 be the number that (ARITH_R) gives for ε₁, τ = ηmδ_m/24, S = {k ≠ 0 : |1̂_{E′}(k)| ≥ τ}; |S| ≤ τ^{−2}. Let N ≥ 1/η, κ ≤ 1. With D_k = D_k(ρ) = ĝ(k), D_0 = 0:
|∫_{E′}g| ≤ Σ_{k∈S}|D_k||1̂_{E′}(−k)| + Σ_{k∉S,|D_k|≤η}|D_k||1̂_{E′}(−k)| + Σ_{k∉S,|D_k|>η}|D_k||1̂_{E′}(−k)|.
(S is symmetric.) First sum: by Lemmas 8, 9 ≤ (sin πm/π)(½+R/(2Nτ⁶)) = (m/2)(1−2δ_m)(1+R/(Nτ⁶)). Second sum: ≤ ε₁^{1/2} = mδ_m/8 (Cauchy–Schwarz and (ARITH_R)).
Third sum: ≤ τη^{−1}Σ|D_k|² ≤ τη^{−1}(½+κ)² ≤ 3τ/η = mδ_m/8. If N is so large that R/(Nτ⁶) ≤ δ_m/2, the total is ≤ (m/2)(1−2δ_m+δ_m/2+δ_m/2) = (m/2)(1−δ_m).
Together with (10.1): −(m/2)(1−δ_m) ≤ −m/2+ε/2+κ, that is, mδ_m/2 ≤ ε/2+κ. False for small ε and large N. ∎   **S5 is PROVED (level 1); it is void by S6(a).**

## 11. Proof of S6(a)
*Families in F_p³.* p odd prime, N = p−1. For i ∈ F_p^* let V_i = {(s,is,is²) : s ∈ F_p}, U_i = {(−t,it,it²) : t ∈ F_p}, K = {(x,y,xy) : x,y ∈ F_p}. Then
(11.1) V_i×U_i → K, (v,u) ↦ v−u, is a bijection: v−u = (s+t, i(s−t), i(s²−t²)), and (s,t) ↦ (s+t,i(s−t)) is a bijection of F_p² because p is odd and i ≠ 0.
(11.2) (V_i−V_i)∩(V_j−V_j) = {0} = (U_i−U_i)∩(U_j−U_j) for i ≠ j: a difference in V_i is (d,id,id(s+s′)) with d = s−s′; (d,id) = (d′,jd′) forces d = 0. For U_i replace d by −d in the first coordinate.
(11.3) Each V_i and each U_i is a Sidon set: for d ≠ 0 the element (d,id,id(s+s′)) determines s−s′ and s+s′, hence (s,s′).

*Transfer to ℤ.* For c ∈ F_p let c̃ ∈ {0,…,p−1} be its representative; Ṽ_i, Ũ_i ⊂ {0,…,p−1}³ are the coordinatewise lifts. Let Ψ(x,y,z) = x+4py+16p²z; Ψ is injective on ℤ³∩(−p,p)³ (two such points differ by less than 2p in each coordinate).
Let W = max|Ψ| on (−p,p)³, X = 5W, T_i = 2^iX (i = 1,…,p−1), Z = 2^{p+3}X, and
A_i = Ψ(Ṽ_i)+T_i+Z, B_i = Ψ(Ũ_i)+T_i, Λ_1 = ⋃A_i, Λ_2 = ⋃B_i.
All these sets are pairwise disjoint (X > 4W, and Z is larger than all other terms together).
*R(Λ_1) ≤ 1.* Let a−a′ = c−c′ ≠ 0, a ∈ A_i, a′ ∈ A_{i′}, c ∈ A_j, c′ ∈ A_{j′}. Then T_i−T_{i′}−T_j+T_{j′} is a multiple of X of absolute value ≤ 4W < X, so 2^i+2^{j′} = 2^j+2^{i′}, and by uniqueness of binary expansions {i,j′} = {j,i′} as multisets: either i = j, i′ = j′, or i = i′, j = j′.
The Ψ-parts satisfy Ψ(ṽ−ṽ′) = Ψ(w̃−w̃′), so ṽ−ṽ′ = w̃−w̃′ and v−v′ = w−w′ in F_p³, where v ∈ V_i, v′ ∈ V_{i′}, w ∈ V_j, w′ ∈ V_{j′}.
If i = j ≠ i′ = j′: v−w = v′−w′ ∈ (V_i−V_i)∩(V_{i′}−V_{i′}) = {0}, so a = c, a′ = c′. If i = i′ ≠ j = j′: v−v′ = w−w′ ∈ (V_i−V_i)∩(V_j−V_j) = {0}, contradiction with a ≠ a′. If all four indices agree: (11.3). So R(Λ_1) ≤ 1, and in the same way R(Λ_2) ≤ 1.

*The state.* α_i = p^{−1/2}Σ_{a∈A_i}e_a, β_i = p^{−1/2}Σ_{b∈B_i}e_b, γ_i = (α_i+β_i)/√2 are orthonormal (i = 1,…,N); ρ = N^{−1}Σ_i γ̂_i⊗conj γ̂_i. ‖ρ‖ = 1/N. ρ(a,b) = 1/(2pN) if a ∈ A_i, b ∈ B_i for the same i, and 0 for other (a,b) ∈ Λ_1×Λ_2.
By (11.1) each k ∈ K has for each i exactly one representation k = v−u; let k̃_i = ṽ−ũ ∈ (−p,p)³ be its lift. For q ∈ ℤ³∩(−p,p)³ with q ≡ k let f_q = N^{−1}#{i : k̃_i = q}. Then D_{Z+Ψ(q)}(ρ) = f_q/(2p), and all other D's vanish.
Every k ∈ K has at most 2³ = 8 lifts q in (−p,p)³, and Σ_{q≡k}f_q = 1. So Σ_{q≡k}f_q² ≥ 1/8, and
**Σ_k|D_k(ρ)|² ≥ p²·(1/8)/(4p²) = 1/32 > 1/33, max_k|D_k(ρ)| ≤ 1/(2p), ‖ρ‖ = 1/(p−1).** Choose p with 1/(p−1) ≤ η. ∎
Consequently (ARITH_R) fails for every R ≥ 1 (take ε < 1/33: for ‖ρ‖, max|D_k| ≤ η the sum in (ARITH_R) runs over all k).

## 12. Proof of S6(b)
Use Λ_1, Λ_2, A_i, B_i, α_i, β_i, γ_i, N = p−1 from Section 11. Here R = 1, κ = N^{−1/2} and g = N^{−1}ΣP_{Λ_1}γ_i·conj P_{Λ_2}γ_i = (1/(2N))Σ_iα_i·conj β_i = Σ_kD_ke_k. All frequencies of g are positive (they are Z+Ψ(q)), so ∫g² = ∫g = 0; ‖g‖² ≥ 1/32.
*The function.* Let 𝒯(z) = z·min{1,1/(2|z|)} (𝒯(0) = 0), so |𝒯(z)| ≤ ½. By Lemma 6 |g| ≤ ½+w, ‖w‖ ≤ κ, so |g−𝒯(g)| = (|g|−½)_+ ≤ |w| and ‖g−𝒯(g)‖ ≤ κ. Put Φ_0 = ½+Re 𝒯(g); 0 ≤ Φ_0 ≤ 1.
For r ≠ 0: |Φ̂_0(r)| ≤ |(Re g)^(r)|+κ ≤ max_k|D_k|+κ ≤ 1/(2p)+N^{−1/2}.
*Lower bound.* τ_i := ∫Φ_0α_i·conj β_i dμ = p^{−1}Σ_{a∈A_i,b∈B_i}Φ̂_0(b−a). Then N^{−1}Σ_iτ_i = 2∫Φ_0g = ∫g+2∫(Re g)g+2∫Re(𝒯(g)−g)·g. Since 2(Re g)g = |g|²+g², the first two terms give ‖g‖² ≥ 1/32, and the last one is
at most 2κ‖g‖ ≤ 2κ(½+κ) ≤ 3κ in absolute value. So |N^{−1}Στ_i| ≥ 1/32−3κ.
*Polynomial.* Φ = Φ_0∗F_n (Fejér kernel) is a trigonometric polynomial with 0 ≤ Φ ≤ 1 and |Φ̂(r)| ≤ |Φ̂_0(r)|; for large n the finitely many numbers Φ̂(b−a) are so close to Φ̂_0(b−a) that |N^{−1}Σ_i∫Φα_i·conj β_i| ≥ 1/32−4κ.
*Singular values.* Let Y = (Φ̂(b−a))_{a∈Λ_1,b∈Λ_2}, x_i = p^{−1/2}1_{A_i}, y_i = p^{−1/2}1_{B_i}: two orthonormal systems with ⟨Yy_i,x_i⟩ = ∫Φα_i·conj β_i. Σ_i⟨Yy_i,x_i⟩ = tr(YQ) with the partial isometry Q = Σ_i⟨·,x_i⟩y_i of rank N, and |tr(YQ)| ≤ Σ_{j≤N}s_j(YQ) ≤ Σ_{j≤N}s_j(Y) (Ky Fan). So Σ_{j≤N}s_j(Y) ≥ N(1/32−4κ). Also s_1(Y) = ‖Y‖ ≤ ‖Φ‖_∞ ≤ 1.
If M′ is the number of singular values ≥ 1/140, then N(1/32−4N^{−1/2}) ≤ M′+N/140, so M′ ≥ N(1/32−1/140−4N^{−1/2}) → ∞ as p → ∞. Choose p such that M′ ≥ M and 1/(2p)+N^{−1/2} ≤ 1/M. ∎
**S6 is PROVED (level 1)**; in (b) every constant < 1/32 is possible in place of 1/140.

## 13. Proof of S7
*N ≤ 2.* Let n = |K|^{1/2} = |V_i| = |U_i|; |K| ≥ 2 gives n ≥ 2. The subgroup generated by K and all V_i, U_i is finitely generated and torsion-free, so it is isomorphic to ℤ^d and has a total order compatible with addition (lexicographic order).
Let k_0 < k_1 be the two smallest elements of K, v_0^i < v_1^i the two smallest elements of V_i, and u_0^i > u_1^i the two largest elements of U_i. By (1) K = {v−u} with each element represented once. The smallest is v_0^i−u_0^i = k_0.
Every other pair (v,u) has v ≥ v_1^i or u ≤ u_1^i, so v−u ≥ min{v_1^i−u_0^i, v_0^i−u_1^i}, and both of these are elements of K different from k_0. So k_1 = min{v_1^i−u_0^i, v_0^i−u_1^i} and d := k_1−k_0 ∈ {v_1^i−v_0^i, u_0^i−u_1^i} for every i.
If N ≥ 3, two different indices i, j have the same alternative. If d = v_1^i−v_0^i = v_1^j−v_0^j, then v_1^i−v_1^j = v_0^i−v_0^j are two different representations of one element as v−v′, v ∈ V_i, v′ ∈ V_j, which contradicts (2); in the case d = u_0^i−u_1^i = u_0^j−u_1^j the same with U. So N ≤ 2.
*F_p³.* The sets V_i, U_i, K of Section 11 satisfy |K| = p², |V_i| = |U_i| = p, (1) is (11.1), and (2) follows from (11.2): v−v′ = z−z′ with v,z ∈ V_i, v′,z′ ∈ V_j gives v−z = v′−z′ ∈ (V_i−V_i)∩(V_j−V_j) = {0}. Here N = p−1. ∎
**S7 is PROVED (level 1).**

## 14. Proof of S8
Σ_k|D^m_k|² = Σ m(a)·conj m(a′)·ρ(a,b)·conj ρ(a′,b′), the sum over a,a′ ∈ Λ_1, b,b′ ∈ Λ_2 with a−b = a′−b′. The terms with a = a′ have b = b′; they give Σ_{a,b}|m(a)|²|ρ(a,b)|² ∈ [0, ‖m‖²_∞‖ρ‖²_HS] and ‖ρ‖²_HS ≤ ‖ρ‖tr ρ ≤ 1/N.
For a ≠ a′ with ρ_a, ρ_{a′} > 0 define K(a′,a) = (ρ_aρ_{a′})^{−1/2}Σ_{b,b′∈Λ_2, b−b′=a−a′}ρ(a,b)·conj ρ(a′,b′), and K(a′,a) = 0 in all other cases. (If ρ_a = 0, then ρ(a,b) = 0 for all b, since |ρ(a,b)|² ≤ ρ_aρ_b.)
So the terms with a ≠ a′ give Σ_{a,a′}K(a′,a)x(a)conj x(a′) = ⟨Kx,x⟩, x(a) = ρ_a^{1/2}m(a). K depends only on ρ. *Self-adjoint:* conj K(a,a′) = (ρ_aρ_{a′})^{−1/2}Σ_{b−b′=a′−a}conj ρ(a′,b)·ρ(a,b′); exchange the names b, b′ to get K(a′,a).
*Norm:* |ρ(a,b)ρ(a′,b′)| ≤ (ρ_aρ_bρ_{a′}ρ_{b′})^{1/2}, so |K(a′,a)|² ≤ (Σ_{b−b′=a−a′}(ρ_bρ_{b′})^{1/2})² ≤ RΣ_{b−b′=a−a′}ρ_bρ_{b′} (at most R terms because a−a′ ≠ 0). Therefore
‖K‖²_HS ≤ RΣ_{b≠b′}ρ_bρ_{b′}·#{(a,a′) ∈ Λ_1² : a−a′ = b−b′} ≤ R²(Σ_{b∈Λ_2}ρ_b)² ≤ R². ∎   **S8 is PROVED (level 1).**

## 15. Proof of S9
(R fixed; "C(E,Λ_1∪Λ_2) bounded by a function of R and μ(E)" is called (Z).) Let μ(E) = m and G = G_1+G_2+2Re g, w as in Section 7. Then 2Re∫_Eg = ∫_EG−∫_E(1+2w), so
(15.1) |Re∫_Eg − ½(∫_EG−m)| ≤ κ, κ = (R/N)^{1/2}.   (Here only ‖w‖ ≤ κ is used, which holds for all N.)
*(P_m) for all m ⟹ (Z).* We may assume Λ_1∩Λ_2 = ∅. By (K2), Lemma 1 (m_0 = 0) and Remark 1 it is enough to find for each m ∈ (0,1) N and ε such that N^{−1}Σ_i∫_E|γ_i|² > ε for finite Λ_1, Λ_2 and μ(E) ≥ m. Suppose the mean is ≤ ε, and take E′ ⊂ E with μ(E′) = m.
(15.1) for E′ and (P_m) give −(1−δ)m/2 ≤ Re∫_{E′}g ≤ ½(ε−m)+κ, that is, δm/2 ≤ ε/2+κ. This is false for ε = δm/4 and N ≥ N_0 with κ < δm/4.
*(Z) ⟹ (P_m).* Let C = C(R,m) ≥ 1 be a bound of C(E,Λ_1∪Λ_2) for μ(E) = m. Then ∫_EG = N^{−1}Σ∫_E|γ_i|² ≥ 1/C, and (15.1) gives Re∫_Eg ≥ −m/2+1/(2C)−κ ≥ −m/2+1/(4C) if κ ≤ 1/(4C), that is, for N ≥ N_0 := 16C²R.
This is ≥ −(1−δ)m/2 with δ = 1/(2Cm). Testing (Z) with f = e_λ gives 1/C ≤ m (if Λ_1∪Λ_2 = ∅ there is nothing to prove), so δ ≤ ½ < 1. ∎   **S9 is PROVED (level 1).**

## 16. Proof of S10 (notation of Section 7)
*Constants depending on m only.* Let κ_1 = κ_1(m) := κ_0(m/8,½,2) from Theorem U with D = 0 (θ = m/8, c_0 = ½, B_0 = 2), and **c(m) := mκ_1²/32.**
*Constants depending on m and δ.* Let κ_2 := κ′(m/4,κ_1/2,2,2/δ) from Lemma 4 (θ = m/4, κ = κ_1/2, B_0 = 2, q = 2/δ).
*Constants depending on m, δ, R.* ε_0 := mκ_2²/8, N_0 ≥ R with 4R/N_0 ≤ mκ_2²/8.

Let N ≥ N_0, μ(E) ≥ m, ε ≤ ε_0, M(k) ≤ R for k < −L, and suppose that c := Σ_{−δL<k<0}|ĝ(k)|² < c(m). Put h = ½+g = h⁰+h¹+h², where h¹ is the part of g with frequencies k < −L, h² the part with frequencies −δL < k < 0, and
h⁰ = ½+(the part of g with frequencies in [−L,−δL]∪(0,∞)). (ĝ(0) = 0.) By Lemma 0 ‖h¹‖ ≤ κ = (R/N)^{1/2} ≤ 1. ‖h²‖ = c^{1/2}. ‖h⁰+h²‖ ≤ ‖h‖ ≤ (¼+(½+κ)²)^{1/2} < 2, the same for ‖h⁰‖.
*Step 1 (scale 1/(δL)).* Let n = ⌈δL⌉ ≥ 1. F̂_n(k) = 0 for |k| ≥ n, and every frequency k ∈ [−L,−δL] satisfies |k| ≥ n (k is an integer). So f = h⁰∗F_n has no negative frequencies, f̂(0) = ½, ‖f‖ ≤ 2, and Theorem U (D = 0) gives μ{|f| ≤ κ_1} ≤ m/8.
Let f′ = (h⁰+h²)∗F_n. ‖f′−f‖ ≤ ‖h²‖ = c^{1/2}, so by Chebyshev μ{|f′| ≤ κ_1/2} ≤ m/8+4c/κ_1² ≤ m/8+4c(m)/κ_1² = m/4.
*Step 2 (scale 1/L).* h⁰+h² has no frequencies below −L, hence none below −L′ with L′ = ⌈L⌉. Since δ ≤ 1 ≤ L: n = ⌈δL⌉ ≤ L′ ≤ L+1 ≤ 2L ≤ (2/δ)δL ≤ (2/δ)n. Lemma 4 with (n, L′, q = 2/δ) gives μ{|h⁰+h²| ≤ κ_2} ≤ μ{|f′| ≤ κ_1/2}+m/4 ≤ m/2.
*Step 3.* So ∫_E|h⁰+h²|² ≥ κ_2²(m−m/2) = mκ_2²/2 =: 4X, X = mκ_2²/8. On the other hand Lemma 6 gives ∫_E|h|² ≤ ½∫_EG+∫w² ≤ ε/2+κ², and h⁰+h² = h−h¹, so ∫_E|h⁰+h²|² ≤ 2∫_E|h|²+2‖h¹‖² ≤ ε+4κ² ≤ ε_0+4R/N_0 ≤ 2X. Contradiction because X > 0.
Hence Σ_{−δL<k<0}|ĝ(k)|² ≥ c(m). ∎   **S10 is PROVED (level 1).** (For δL ≤ 1 the sum is empty; then the proof shows that the situation is impossible for N ≥ N_0, ε ≤ ε_0.)

---
# Part D. Closing remarks
**Level.** Everything above is level 1: no hints were read, and fact (K3) was neither opened nor used. (K1) was not used either (it is the case J = 1, D = 0 of S1); (K2) is proved in Section 0.
**Tools from the literature.** Only textbook facts: subharmonicity of log|polynomial| and Jensen's inequality; the closed form of the Fejér kernel; |tr(YQ)| ≤ Σ_{j≤N}s_j(Y) for a contraction Q of rank ≤ N (K. Fan, Proc. Nat. Acad. Sci. USA 37 (1951), 760–766);
finitely generated torsion-free abelian groups are free. The idea "few orthonormal functions are small on E, then translate" is, as far as I remember, already in Nazarov's 1993 paper (from memory, source not opened); Lemma 1 with its proof was written independently. The reference to K. Fan is also from memory; the inequality is proved in Section 12.
**Order of the constants.** S1: J,R,D,m → c_J → κ_J → c_{J−1} → … → c_1 → κ_1 → (ε,N) → Lemma 1. In Theorem U: θ,c_0,B_0 → κ_0 → … → κ_D, and in Lemma 4: B_1 → a → A, B_2 → κ′. S2: m → (ε,N). S5: m → δ_m → ε₁ → η → τ → (N,ε). S6: η or M → p. S10: m → κ_1 → c(m); then δ → κ_2; then R → (N_0,ε_0).
Explicit value in S10: κ_1 = exp(−(16 log 2+4)/m), so c(m) = (m/32)·exp(−(32 log 2+8)/m) is admissible.
**Not effective.** Lemma 1 is an argument by contradiction, so G in S1 and H in S2 are not explicit (the statements ask only for existence).
**Self-check (hostile reading of my own text).** Degenerate cases: empty Λ^(i) (then p_i = 0, no step needed), δL ≤ 1 in S10, block s = 0 (n = 1, F_1 = 1), ρ_a = 0 in S8, infinite Λ (Remark 1), μ(E) = 1. Cases with M(k) = ∞ are allowed.
**Numerical checks** (small script, not stored): S6(a) for p = 3,5,7,11: R(Λ_1) = R(Λ_2) = 1 and Σ|D_k|² = 0.194, 0.160, 0.146, 0.125 ≥ 1/32; bijection (11.1); Lemma 3(a) (largest ratio 2.55 < 6); inequality of Lemma 4, Step 1, and Lemma 2 on 400 random polynomials; Theorem 7 on 20000 random triples (G_1,G_2,g). No violation. They are no part of the proofs.
**What is not claimed.** The uniform inequality for all unions of two sets and all μ(E) ≤ 1/3 (without the hypotheses of S1) is not proved or refuted here.
