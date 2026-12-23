Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `riesz-null-forms-integer`; N037, N041, N045, N050, N056, also N046)

VERSION: FINAL, 04:17 PT, 22 December 2026 (first version 02:19 PT). Audited: `constructor_A.md` (md5 96d1d9280f082fae825d4fba130ea6fe), `code_A/forms_alldim.json` (sha256 1be7eff6…), `code_A/certificates_fd.json` (sha256 fa54b16f…), `code_A/verify_alldim.py`, `code_A/verify_fd.py`. [I] = `targets/riesz-square-function/constructor_A.md`, which I had read line by line for the record of that target.
No `blind_*` file of this target was opened. Scripts and outputs of this audit: `code_audit_A/`.

---

# 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 2.1–2.4, Propositions 2.5, 2.6 (bounds, multipliers) | **VALID** |
| Lemmas 3.1–3.5 (change of dimension and of order, real j) | **VALID**, with one missing hypothesis in 3.4 (F1) |
| Theorem 3 (stability) | **VALID WITH FIXES**: (ii) needs s′−j < d (F1) |
| Proposition 4.1 (order 13, all dimensions) | **VALID**; verified by my own program, by a different method |
| Proposition 5.1 (14 pairs in fixed dimension) | **VALID**; verified by my own program, by a different method |
| Theorem 1 (which pairs are positive) | **VALID**. For integers s = n it even gives all pairs with d ≤ 52 (Section 6) |
| Theorem 2 (all consequences of [I]) | **VALID**; nothing new is needed for integer s |
| Section 8, item 5 (where the class of kernels ends) | numerical remark, true only for integer exponents (F5). The method does end: see Section 7 |
| Novelty | new as far as I can tell |

I found no error in a proof. The result is complete for d ≤ 50 (integers: d ≤ 52), for s ≤ 13 and for d−s ≤ 3. It is not a result for all pairs, and by `constructor_A2.md` the method cannot give all pairs: no pair with s ≥ 62, d−s ≥ 36 or with s ≥ 32, d−s ≥ 60 is positive (audited in `audit_hostile_A2.md`: VALID).

# 1. Required fixes (all minor)

- **F1 (missing hypothesis).** Theorem 3(ii) and Lemma 3.4: add s′−j < d. Without it (s′−j,d) is not an admissible pair; example: (s′,d′) = (10,11), d = 2, j = 1. The proof uses s−1 < d for the absolute convergence of ∬I_j|B′||f||f|. In Section 6 the condition always holds, because s < d is given there.
- **F2.** After (2.7): "Let v ≥ −K for all pairs" is not an extra assumption; it follows from (K2), since Q occurs in L only with exponents ≥ −H−K. Say so.
- **F3.** Section 9 and 12: for d ≥ 51 the range of [I] still adds 3 < d−s ≤ s_d (s_51 = 3.19…). It is empty for integers. The open range is d ≥ 51, s > 13, d−s > s_d, minus the rectangles. The text of Section 12 can stay if it says "among the remaining pairs some are also settled".
- **F4 (sheets).** On N037 the criterion of Menger curvature type is stated with the explicit kernel B_x of [I]. For the new pairs it holds with B_x+N_x, not with B_x. The sheet must say this. The same holds for the identity on N041.
- **F5 (wording).** Section 8, item 5: "this suggests … that this class ends between s = 13 and s = 15" is about integer exponents only; see Section 7.3.

# 2. The kernels and their multipliers (Section 2 of the text)

- *V.* V(PQ) = 0, V(P+Q−R) = 0, V = d/dt on the curve PQ = 1, C fixed. V L is symmetric in P,Q. V L₀ is the kernel of [I] (recomputed term by term). (A1) is a linear identity between Laurent polynomials; it holds pointwise, for every triangle, so the added kernels N = V(L−L₀) have vertex sum exactly 0. Checked in exact arithmetic for all 19 forms (constant 2(s−1) in every case).
- *Lemma 2.1.* Correct. Case |y−z| smallest: (P−Q)² ≤ 4R, and V[(P−Q)T] does not lower the weight because (V acting on (P−Q)^{2i}) is multiplied by P−Q. Case |x−y| smallest: the terms of too low weight are κ_iP^{−H−i}(Q−R)^{2i+1}Q^{−H−i}; up to weight 1−H they equal κ_i C^{2i+1}(PQ)^{−H−i}, which V annihilates. This needs W_k(1,0,1) = 0 and nothing else. □ and ∂_R lower the weight by at most 1 in both cases.
  The bounds hold up to and including collinear triangles (D = 0 is harmless, since D/(PQR) is bounded by 4M^{−2} in absolute value: it is −1/ϱ², ϱ the circumradius). Numerically the three quotients converge to constants as μ/M → 10^{−6}, for s = 13 (K = 1), 15, 21, 49 (`aud2_numeric.py`).
- *Lemma 2.2.* ℓ = u^{−1}F(u,C) with F(0,C) = Σ_k(C²−4)^kW_k(1,0,1) = 0; |Cu|+u² ≤ 0.88. Correct.
- *Lemma 2.3.* Correct. The Beta integral, the continuation in ζ in the half-strip Re ζ > −1, |Im ζ| < |τ| (β_n decays like e^{−|t|} although its single terms do not), the shift identity αΦ(α,ν)−νΦ(α+1,ν+1)+νΦ(α−1,ν+1) = iτΦ(α,ν), and (q)_n/Γ(q+n) = 1/Γ(q) also for integers q ≤ 0: all recomputed.
- *Lemma 2.4.* A_{l,n} is right. The Abel limit is legitimate: R_θ ≥ R/2, so (2.4) is a majorant. Gauss' sum needs c−a−b = Δ−u−v > 0. For L = L₀ (2.9) is the multiplier of [I]. (2.10) recomputed (a_j = G_{j+1}/G_j). Direct quadrature of the kernels against (2.9): (13,15), (13,17), (13,30), (15,56), (21,53), (27,53), (37,53), (43,57), (49,57), l = 0,1,2,3,5, τ = 0.4, 1.5, 5: relative differences at most 6·10⁻¹² (4·10⁻⁸ for (13,15), where the kernel is most singular).
- *Lower bounds (A3).* For fixed l: near τ = 0 the factor τη|Γ(x_l−K+iη)|² or τη|G₀|² is ≥ cτ², and ≥ c > 0 for l = 1 (pole of Γ at 0); the polynomial factor is positive on the closed half-line, hence bounded below; for |τ| ≥ 1 Stirling gives a power of |τ|. No uniformity in l is claimed or needed: in [I, Theorem 3] the degree l of ψ is fixed. Correct also for l = 0, where x_0 = −1/2.

# 3. Change of dimension and order (Section 3 of the text)

- *Lemma 3.1.* A harmonic polynomial of y is harmonic in (y,t), so degree l goes to degree l. Dominated convergence needs s−1 < d. Correct.
- *(3.1)–(3.3).* F = 4ab−(a+b−g)²; the constant 2^jπ^{j−1}/Γ(j−1) agrees with |S^{j−1}||S^{j−2}| for integers j ≥ 2. F dadbdg is invariant under permutations; this is why the vertex sum of I_jB′ is I_j of the vertex sum. (3.3) recomputed.
- *Lemma 3.2, 3.3.* With A = s′+1, E = s′−1 the conditions A > j, E > j are s′−j > −1 and s′−j > 1. So the new kernel has exactly the size (A2) of order s. The constant in (3.4) is π^jΓ(H)²/Γ(H′)², recomputed. The constants blow up as s ↓ 1; no uniformity is claimed.
- *Lemma 3.4.* The point is that ω = (2|t||t′|)^{−(j′−j)}(1−ξ²)^{−(j′−j)/2} has non-negative coefficients in powers of t·t′; so ω is a sum of kernels g_i(t)g_i(t′), and |g_i(t)g_i(t′)| ≤ C_iω, which makes all integrals absolutely convergent. γ_l has no zeros and decays like |τ|^{−j/2}. So the factor τ² at 0 and the polynomial decay are inherited. Correct for real j ≥ 1, with F1.
- *Lemma 3.5 (0 < j < 1; used only for 12 < s < 13, d ≥ 16).* □F = 6, F_aF_b+F_bF_g+F_gF_a = 4F, so □F^κ = 2κ(2κ+1)F^{κ−1}: recomputed. For κ > 1 the extension of F^κ by 0 is C¹ with locally integrable second derivatives. Both sides of I_{j+2}(□B′) = π²J_j are analytic in 0 < Re j < s′−1; I checked the convergence of J_j for ϱ,ϱ′ → ∞ (inner integral ϱ^{−j−1}(1+|ϱ−ϱ′|)^{j−s′}, total ∫ϱ^{j−s′−2}dϱ).
  Step 3: the kernels 2(t·t′)C^{n−1}k_nω are positive definite because m′_n ≥ 0 for **all** n; so this lemma can be used only for the form that is positive in all dimensions, and it is used only there. (3.8): the orders of the singularities are as stated; I also checked the uniformity for |t| ≤ 1, where t′ = 0 and w = 0 merge. Correct.
  Numerical test of (3.6), j = 0.3, 0.5, 0.8: the vertex sum of the continued kernel is the multiple (3.4) of p_s with relative error below 10⁻⁷; the same for j = 1, 1.7, 2.5, 4 within the accuracy of the quadrature (`aud3_order.py`).
- *A second proof for s ≤ 13.* Remark 3.6 (m_n = Σ_kw_{n,k}m′_{n+2k}, w_{n,k} > 0 for all real j > 0) follows from the binomial formula, the moments of (1−ξ²)^{(j−3)/2} and two Beta integrals; I derived it independently. It shows m_n > 0 for all n at once, for every real j ∈ (0,12), hence positivity in every dimension d > s. This confirms Theorem 1(a) by a route that does not use Lemma 3.4 or Step 3 of Lemma 3.5.
  Numerically (`aud3_order.py`): the kernel (3.6) at given triangles agrees with ΣC^nk_n, k_n the inverse transform of m_n, for j = 0.4, 0.7 (relative difference < 10⁻⁹) and j = 2.5 (2·10⁻⁵, the accuracy of the quadrature). For the new pairs (6,12), (6.5,13), (7.5,15), (12.5,16), (12.5,40), (9.3,31), (3.7,60), (11.99,25) all multipliers at l ≤ 4 and five values of τ are positive, while the kernel of [I] has b_0(0.1) < 0 for all of them except (12.5,16).

# 4. The certificates (Sections 4 and 5 of the text)

`aud1_exact.py` was written from (2.1), (2.2), (2.7) and (2.10). It reads only the numbers β(u,v), K and the pairs (s,d). All arithmetic is exact (integers and rationals; the zeros of three univariate polynomials are isolated in ball arithmetic with certified error bounds).

- *Order 13 (and 5, 7, 9, 11).* Vertex sum 24 p_s (8, 12, 16, 20). (K2): the polynomials W_k with W_k(1,0,1) = 0 exist (solved as a linear system, not read from the file). Π(x,e) > 0 on e ≥ 0: the leading coefficient in e, Π(x,0) and the discriminant in e have no zero for x ≥ 159 810; below, every x_n = (n−1)/2 was treated separately by Sturm sequences, that is n = 0, 1, …, 319 621. So Π(x_n,e) > 0 for all n ≥ 0 and e ≥ 0. The report proves the same with a sum of squares for x ≥ 2.
  (The large critical point is real: for x ≥ 2 there are pairs of zeros far away from the half-line e ≥ 0 that meet at x ≈ 1.6·10⁵.)
- *The 14 pairs.* v ≥ 0, u+v ≤ H, Σ_uβ(u,0) = 0, vertex sum 2(s−1)p_s. 𝒫(X_l,e) > 0 on e ≥ 0: Sturm sequences for l = 0, …, 19 one by one, and for all real X ≥ X_8, e ≥ 0 Bernstein coefficients on a triangle with bisection (at most 55 triangles, including the leading form at infinity). The report uses powers of X+e+c instead.
- I also read the two programs of the constructor and ran them: they check exactly the inequalities of the text.

So the reduction is: real s are obtained from odd integers by integration; for odd s all l and all τ are covered by polynomial inequalities in (x_n,e) or (X_l,e). There is no interval arithmetic in s and no truncation in l or τ.

# 5. Theorem 2 and the integer case

I went through [I, Sections 4.9, 5–9] with the new kernel. Properties used: the triple integral (from (A1) by symmetrization; absolute convergence from (A2)), the bounds [I, (5.2)] (equivalent to (A2)), invariance of {p,q,r > δ} under permutations, b_l ≥ 0 and completeness, and |φ̃|² ≤ C b_l. The list in Section 7 of the text is complete.
*Integer s.* Nothing more is needed than in [I]. The Jones energy and rectifiability use only the square function of degree l = 1 (b_1(τ) ≥ c(1+|τ|)^{−N}) and [Jaye–Nazarov–Tolsa, Theorem 3.2], which is stated for every integer s and every d; then Azzam–Tolsa and Edelen–Naber–Valtorta, also for all n < d. The direct proof of uniform rectifiability uses the rigidity lemma with the moment condition for l ≠ 1 and the bilateral weak geometric lemma of David and Semmes, for all n < d.
Planes: for integer s = n an n-plane must be in the null space. Indeed b_l(0) = 0 for all even l; for the form of order 13 only the odd degrees l = 1 and l = 3 have b_l(0) > 0.
*Uniformity.* Constants may depend on (s,d) in an uncontrolled way near s = 1, near s = d and at integers. All statements on the sheets are for fixed (s,d).

# 6. The range

(a), (b), (c), (d) and the table of intervals recomputed by hand and by enumeration (all d ≤ 50, s in steps of 1/20): no gap. For integers s = n the rectangles (d) cover more: **all pairs with d ≤ 52**. For d = 53 the integers n = 20, 22, …, 38, 44 remain open; the first open integer pair is (20,53).
Open: d ≥ 51, s > 13, d−s > s_d, minus the rectangles; for integers d ≥ 53, n ≥ 14, d−n ≥ 4, minus the rectangles. This is an infinite set (all large s and large d−s), so the distance to "all pairs" is not a matter of more certificates of the present kind.

# 7. How far is it from all pairs, and is there an obstruction?

**Answer.** Yes, there is an obstruction when s and d−s are both large; the method cannot give all pairs.

**7.1. A criterion (proved).** *Let T be a function on 𝒯, symmetric in P,Q,R, homogeneous of degree s−d, |T| ≤ C(16A²)^{(s−d)/2} (A the area), and let θ(t,C) = T(e^t,e^{−t},2cosh t−C). Suppose that (t,ω′) ↦ θ(t,2ω·ω′) is integrable on ℝ×S^{d−1}, that its transforms θ̂_l(τ) are ≥ 0 for all l and τ, that θ̂_1(0) = 0, and that θ̂_l ≢ 0 for some l. Then (s,d) is not positive.*
Proof. Integrate B·T over the space of triangles modulo similarity with the invariant measure (16A²)^{(d−3)/2}dPdQdR. By (A2) and s > 1 the integral converges absolutely. T and the measure are symmetric, so the integral is one third of the integral of c_Bp_sT. Each of the three terms of p_sT is integrable (½(P+Q−R)(PQ)^{−H} is C/2 on the cylinder), and they have the same integral, a multiple of θ̂_1(0) = 0. By Plancherel (after regularization with the heat kernel of ℝ×S^{d−1}, as in Lemma 3 of `constructor_A2.md`) the integral of B·T is also a sum over l of positive multiples of ∫b̂_l(τ)θ̂_l(τ)dτ, and this sum is > 0. Contradiction. ∎
The function T₀ = (16A²)^{(s−d)/2} ("s-planes of fractional dimension") is not integrable in t: θ is independent of t, even in C, with positive coefficients in every even degree. With a symmetric truncation (largest side at most Λ times the smallest, Λ → ∞) the same argument gives ∫B·T₀ = 0, that is b_l(0) = 0 for all even l, for **every** kernel with (A1)–(A3). This explains the factor τ².

**7.2. The obstruction exists.** After the first version of this report the constructor found functions T of the kind 7.1 (finite sums of P^{−a₁}Q^{−a₂}R^{−a₃}, symmetrized, a_j < (d−s)/2) for (s,d) = (31,91), (61,97), (101,202). With Theorem 3 it follows that no pair with s ≥ 62, d−s ≥ 36, or with s ≥ 32, d−s ≥ 60, is positive; moreover only the trivial decomposition of p_s is positive semi-definite there. I audited this separately, with my own exact program for the certificates: `audit_hostile_A2.md`, verdict VALID.
My own earlier search (dimension infinity, a smaller class of test functions T, n ≤ 3·10⁵, τ ≤ 6000; `lead_dual.py`) is consistent with it. The smallest value of the normalized integral of p_sT, which is 0 for an obstruction, was .255, .180, .144, .125, .085, .066, .004 for s = 5, 9, 13, 15, 21, 31, 61.

**7.3. What remains undecided for the method.** For d ≥ 51: (a) s ≥ 62 and 3 < d−s < 36; (b) 32 ≤ s < 62 and 3 < d−s < 60; (c) 13 < s < 32 and d−s > 3; in each case minus the rectangles of Section 6 (and minus the pairs s = 31, d ≥ 91 and s = 61, d ≥ 97). These sets are infinite. Numerical indications (linear programmes on grids, not proofs):
- *Dual side* (`aud7_dual_lp.py`): functions T as in 7.2 seem to exist also for (25,97), (41,89) and for d−s = 28 at s = 201. So the method seems to fail for s ≥ 26, d−s ≥ 72, for s ≥ 42, d−s ≥ 48 and for s ≥ 202, d−s ≥ 28 as well.
- *Primal side* (dimension infinity, where positivity is hardest; `lead_primal.py`: largest t with m_n(τ) ≥ t·(natural size), exact null space, 300-bit arithmetic, test on about 10⁴ other points). The bounds (A2) allow all real exponents u, v ∈ {0}∪[½,∞) (for ½ ≤ v < 1 with Σ_uβ(u,v) = 0), not only integers:

| s | exponents | K | t on the grid | minimum on the test points |
|---|---|---|---|---|
| 13 | integers | 0 | −0.81 | |
| 13 | integers | 1 | +0.21 | +0.19 |
| 13 | half-integers | 0 | +0.38 | +0.36 |
| 15 | half-integers | 0 | −0.05 | |
| 15 | half-integers | 1 | −0.009 | −0.013 |
| 15 | half-integers | 2 | +0.09 for n ≤ 5·10³ | violated at larger n, τ; not decided |
| 17 | half-integers | 1 | −0.12 | |

So half-integer exponents enlarge the class of kernels, and s = 15 in all dimensions is a borderline case that I cannot decide numerically. (The values in the first version of this section were wrong: the grid was too coarse near infinity.) In dimension infinity the method therefore seems to end somewhere between s = 13 and s = 25.

# 8. Novelty

**NEW AS FAR AS I CAN TELL**: the enlarged class of null forms, the change of dimension and order by integration over the fibres with a real parameter, the certificates, and Theorems 1 and 2 for the new pairs. The search of 21 December for [I] (identities for ∫|R^sν|²dν, positivity, higher codimension) covers these statements.
Credits in Section 10 are right. One addition is recommended: operations that change the dimension of positive definite functions by integration are classical (Matheron's "montée" and "descente", with fractional versions); the three-point version with a real parameter seems to be new. Uniform rectifiability for n-AD-regular measures (N046) is known for all pairs from a preprint of 2026.

# 9. Accepted wording for the sheets

*N041, N045, N056 (real s):* \provedrange = "if $d\le50$; for $d\ge51$ if $s\le13$ or $d-s\le3$, and for some further pairs"; \openrange = "$d\ge51$, $s>13$, $d-s>3$ (some of these pairs are also settled)".
*N050, N037 (integers n, resp. m in dimension n):* \provedrange = "if $d\le52$; for $d\ge53$ if $n\le13$ or $d-n\le3$, and for some further pairs"; \openrange = "$d\ge53$, $n\ge14$, $d-n\ge4$ (some of these pairs are also settled; the first open one is $n=20$, $d=53$)".
The paragraph "More pairs" of Section 12 is accepted with F1, F3, F4: the kernel B_x is to be replaced by B_x+N_x for the new pairs, and the condition for the change of order is "s′−j > 1, s′−j < d ≤ d′−j".

# 10. Numerical record (evidence only, except `aud1_exact.py`)

| Script | Content | Result |
|---|---|---|
| `aud1_exact.py` | exact proof of Propositions 4.1 and 5.1 from the numbers β | all verified |
| `aud2_numeric.py` | Lemma 2.1 for triangles with μ/M down to 10⁻⁶; kernels against (2.9) | bounded quotients; differences ≤ 6·10⁻¹² (one: 4·10⁻⁸) |
| `aud3_order.py` | (3.6) for j = 0.3, …, 4: vertex sum against (3.4); kernel against the series of Remark 3.6; signs of the multipliers for 8 new pairs | ratio 1; differences ≤ 10⁻⁹ (j < 1), 2·10⁻⁵ (j = 2.5); all positive |
| `lead_dual.py`, `lead_primal.py`, `aud7_dual_lp.py` | Section 7 | tables above |
| `aud4_dual.py`, `aud5_pairing.py`, `aud6_parseval.py` | belong to `audit_hostile_A2.md` | |
