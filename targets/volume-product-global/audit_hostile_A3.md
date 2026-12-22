Curated by Paata Ivanisvili

# Hostile audit of `volume-product-global`, third file: one inequality that contains the fifth and the eighth Busemann–Petty problem (N112, N113)

Audited file: `constructor_A3.md`, **md5 c8d513d7bf719ca0458b77bfa40eb6f7** (= [A3], 12:12 PT). It uses `constructor_A.md` (= [A]) and Lemma 6 of `constructor_A2.md` (= [A2]); I had read both line by line for `audit_hostile_A2.md` and found them valid. Audit from 12:14 PT, Tuesday 22 December 2026. First version 12:31 PT (md5 e8354c3d3991bedfdedab6040b5484a4); final version 12:33 PT, written before I opened any proof of another reader. Changes since the first version: numbers of tests, one test added, the word "heuristically" in remark 3, the comparison with the statements file; no change of a verdict.
Read: [A3] completely; `MAIN_READY_A3.txt`. Sources opened: Andrews–Clutterbuck, arXiv:1204.5079, Theorem 1; the Zentralblatt review of Caffarelli 1996; Klartag, arXiv:2303.14938v2, Section 1; Bizeul–Klartag–Lehec, arXiv:2610.05474v2, Section 1. After the first version I compared `blind_statements_A3.md` (md5 ffa4e49b02fb9f2c2a24da9a8ef7933e; statements only, named in my task) with [A3]: the definitions, Theorem 4 and Corollary 5 agree. No other `blind_*` file, no `code_blind_*` folder and no other audit was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 9 (transport proof of Minkowski's inequality with a remainder), (a), (b), (c), and the approximation of M′ | **VALID**; one sentence should be added in (c) (fix 1) |
| Proposition 10 (range δ ≤ c/log n) | **VALID** |
| Proposition 11 (range δ ≤ n^{−Q}) | **VALID** |
| **Theorem 4**, with the statement on equality | **VALID** |
| **Corollary 5** (a), (b), (c) | **VALID** |
| Order of magnitude (degree 4: D(M)/δ → 6/((n+3)(n+4))); n = 3 fails in degree 6 | correct, recomputed and confirmed numerically |
| Novelty | new as far as I can tell |

So the fifth and the eighth problem have a second proof for n ≥ n₀. It shares with [A], [A2] the position, the kernels, Lemma 5 and Theorem 2, but not the self-improving argument with E|ρ_Kⁿ−1|.

## 2. Line by line

**Statement and reductions.** D(M) and δ(K,M) are invariant under linear maps of K, because (I(TK))° is a multiple of T(IK)°, and V₁(K,λL)ⁿ/|λL| does not depend on λ. Both are continuous in the Hausdorff metric, so smooth bodies of positive curvature in the position (P) suffice, with constants that do not depend on K. The passage "D(M) = 2θ′δ and D(M) ≤ θ′δ imply δ = 0" is right; then K is homothetic to M (Minkowski), and M is an ellipsoid (Blaschke–Santaló).

**Corollary 5.** (a) right. (b) With V₁ⁿ = |K|^{n−1}|M|e^δ the computation of [A2, Lemma 6] is an identity; δ ≤ D(M) ≤ θδ with θ < 1 gives δ = D(M) = 0. (c) h_{(IK)°} = 1/A_K; V₁(K,M) ≤ C₁^{−1}|K| and |M| ≥ C₂^{−n}|K|; right.

**Lemma 9.** *Regularity.* K and N have C^∞ boundary with positive curvature, so they are uniformly convex, and Caffarelli's theorem gives a potential in C^{2,α} up to the boundary. M′ itself is only a limit of such N_j, and only statements that survive the limit are used for it.
*Parity.* T is odd by uniqueness; so Z is odd, EZ = 0, and ⟨Z,θ⟩, Z_i|Z_i| have median 0 on the symmetric body K. This is the form in which (KLS) is used in (a), (b).
*(3.1).* ∫_{∂K}⟨T,ν⟩ ≤ ∫h_NdS_K, |N| = |K|, det DT = 1, and μ−1−log μ ≥ (√μ−1)² (equivalent to √μ−1 ≥ log√μ). E𝒴 ≤ n(e^{δ/n}−1) ≤ 2δ. *(3.2):* ‖W₁‖² ≤ 9𝒴 since μ_i ≤ 4 there; ‖W₂‖ ≤ 𝒴^{1/2}(2+𝒴^{1/2}) ≤ 3𝒴. Right.
*(a)* averaging over θ costs n^{−1/2} on both sides. *(b)* x² ≤ Ax+B with A² ~ δ log n, B ~ (log n)^{1/2}n^{3/2}δ. Right.
*(c)* The Taylor remainder uses that the segment from X to T(X) lies in CnB. The first-order term is written with the Neumann problem −ΔF_i = ∂_ig, which is solvable because ∂_ig is odd. The good part W₁ is paired with E‖∇F‖² ≤ C(log n)E|∇g|² (Poincaré), the bad part W₂ with sup‖∇F‖. The gradient bound: 2ω₀(s/2) ≥ ℓs for ω₀(s) = ½ℓ𝒟 sin(πs/𝒟), decay e^{−π²t/𝒟²}, slope (π/2)ℓ at 0, integral ℓ𝒟²/(2π). In dimension 1 the exact constant is 1/8 < 1/(2π). With 𝒟 ≤ Cn: Cn^{5/2}·δ+Cn²·δ ≤ Cn³δ. Right.
For K = B and N = ellipsoid close to B one has E|Z|² ≈ δ, and (c) is an equality up to a constant for quadratic g. So (a) and (c) are sharp up to the logarithm.

**4.1.** K has the position, M′ has not; what is needed for M′ is proved: c√nB ⊂ M′ ⊂ C√nB (from the bounded quotient of the radii, |M′| = |K| and E|Y| ≥ E|X|−C(δlog n)^{1/2}), moments of |⟨Y,u⟩| (closeness to a ball in total variation, then Borell), negative moments of |Y|. (KLS) is used for K only. So [A, Section 6, Step 2] applies to M′. The inclusion N ⊂ CnB in Lemma 9 is satisfied with room.

**4.2.** ‖𝒯‖² = E|N|^{2k}/k!; |∇N_j| ≤ (k−j)N_{j+1}; E N_j(N)² = (k−j)!n^{−k}‖𝒯‖². In the downward induction the bound for E f_j(Y) does not depend on A, and CA(δlog n)^{1/2} ≤ C holds if c(Q) ≤ A^{−2}; so P(N_j(X) > A) ≤ C/A+Σ_{i>j}P(N_i(X) > 2A) closes after k ≤ k₀ steps. The truncated function is globally Lipschitz with constant CA. Right.

**4.3, 4.4.** E g(X) = E[rq], E g(Y) = (Λ′/Λ)E[r_Mq]; |g| ≤ CN₀, |∇g| ≤ C(N₁+N₀) for |x| ~ √n. The errors of the truncation are smaller than any power of 1/n. n³S² ≤ C(log n)²·nS by (Q4). With q = 2Q the middle term is absorbed, because (nb)^{−1/q} ≤ n for nb ≥ n^{−2Q}. Result: nb ≤ 2n^{−2+0.07}δ+3n^{−2Q}. Right.

**5.1.** With t = n^{−Q/15}, s = t²: n^{−Q/3} = t⁵, so e ≤ Ct³ against the main term 2tf′(0). f(0) = f′(0)(1+O(n^{1−Q/15})), which is ≤ n^{−Q/25} for Q > 37.5. Right.
**5.2.** Var r̃ ≤ Cn²(S/n+ε₂nS) ≤ CnS needs ε₂ ≤ n^{−2}, that is Q ≥ 50. The seminorm of r̃ is ≤ (Cn^{−2}S)^{1/2}, so S ≤ 2U. Here r_2 = 0 is not needed for r̃, because the sums start at k = 4.
**5.3.** xⁿ−yⁿ ≥ x(x^{n−1}−y^{n−1}) for x ≥ y. ϖ₀/ϖ = √n·ϖ = n^{1/4}ϖ₀^{1/2}. Right.
**5.4.** |λ_k| = Γ((k+1)/2)Γ((n−1)/2)/(Γ(½)Γ((n−1+k)/2)); 1/|λ_k| ≥ (k/n)^{(n−2)/2} for k ≥ n (also checked numerically). The two cases for k₁ are right; for n = 50,…,10⁵ and S between n^{−200} and n^{−n²} the logarithm of (bound)/(n^{−10}S) is below −700 with C = 10.
**5.5.** Duality: Σa_k‖u_k‖² = sup(E uq)². (i) E_k²λ_k² is maximal at k = 4 for all n ≥ 7. (ii) dim(H_k)λ_k² ≤ 1+k/n in all tested cases. (5.3): the constant nκ_n/((n−1)Λ|K|) is 1/Eρ_K^{n−1}; the part of the integral with |x| < c₁ cancels because c₁B ⊂ K∩M′ and Eq = 0. (iii) The directions in which ρ_K is large are controlled by E(r_*−2)₊ ≤ |K∖M′|/|K| times a power of k₁, and δ < n³S makes this ≤ n^{−2}. (iv) and the last inequality: with sup-norms ≤ k₁^C the conditions hold for Q ≥ 32(C+1), an absolute number (checked for C = 12); there is no circular choice, because C comes only from (ii). So (E[qu])² ≤ C(log n)δn^{−3}.
**5.6 and Section 6.** S ≤ Cn^{−3}(log n)δ, D(M) ≤ nb ≤ Cn²S. The three ranges: δ ≥ c(Q+1)/log n (Theorem 2 of [A] alone); n^{−Q} ≤ δ ≤ c(Q+1)/log n (Proposition 10 with Q+1: n^{−Q−1} ≤ δ/n); δ ≤ n^{−Q} (Proposition 11 with the same Q). They cover everything. Right.

**Order of magnitude.** For h_K = 1+εu, u of degree k with mean square 1: D(M) = n(E_k/2−n)(n−1)²λ_k²ε², δ(K,M) = (n/2)(E_k−n+1)(1+(n−1)λ_k)²ε². For k = 4 the quotient is 6/((n+3)(n+4)), the same as the formula in [A3]. For n = 3, k = 6 it is 2.5 > 1; for n = 4, k = 6 it is 0.5.

## 3. Fixes and remarks
1. **Lemma 9(c), one sentence.** v_i = ∂_ig does not satisfy the Neumann condition, so the theorem of Andrews and Clutterbuck, which is for smooth solutions with this condition, cannot be started at t = 0. Add: "On a convex domain the Neumann heat semigroup satisfies |∇P_tv| ≤ P_t|∇v|, so P_εv_i has the Lipschitz constant ≤ ℓ, and the theorem is applied from the time ε on; then ε → 0." The bound does not change. This is the only gap I found, and it is formal.
2. **Section 7, item 3.** I checked it: with Theorem 2 in the form nb ≤ C(log n)²/n (errata E1 of [A]) the exponent 5 becomes 3, because only the range δ ≥ c/log n uses Theorem 2 in this way.
3. **The logarithms and the KLS conjecture.** Three preprints of October 2026 state that the Poincaré constant of an isotropic log-concave measure is bounded by an absolute constant: Z. Song, X. Zhang, arXiv:2610.01447; P. Bizeul, B. Klartag, J. Lehec, arXiv:2610.05474 (version 2 of 15 December 2026); K. Balasubramanian, S. Kasiviswanathan, arXiv:2610.07728. They are unrefereed, and I did not check them. None of the three reports mentions them. *If this is correct, all logarithms disappear:* P ≤ C in [A] gives S ≤ C/n² and nb ≤ C/n, so |IK||(IK)°| ≥ (1−C/n)κ_n² (heuristically this is the right order: for the cross-polytope the expansion of degree 4 gives D(M) ≈ 3.4/n); in [A3] Lemma 9 holds without log n, the first range becomes δ ≥ c, and **D(M) ≤ (C/n)δ(K,M)**. The published bound of Klartag (2023) is the right basis for the theorems; a remark with these references should be added.
4. **Literature for Section 8.** Add: Y.-D. Liu, G. Xiong, K.-W. Yang, *Sharp quantitative stability for the Minkowski first inequality via a quadratic estimate for the cone-volume measure*, Adv. Math. (2026), DOI 10.1016/j.aim.2026.110886 (seen only in abstracts); A. Figalli, P. van Hintum, M. Tiba, arXiv:2310.20643 and 2407.10932 (sharp stability of the Brunn–Minkowski inequality).
5. Section 7, item 5 (Conjecture S) is a heuristic remark: the degrees k ≥ k₀ would also have to be treated in the smallest range. The sheet should not use it as a statement.
6. The sheet text refers to "item (xii)" of N112, which must be there first. The text is correct.

## 4. Numerics (own programs, evidence only; `code_audit_A3/`)
- `ratio.py`: D(M) and δ(K,M) for bodies of revolution in ℝⁿ, n = 3, 4, 5, 8, 12, 20, 40, 80, 160; error 10^{−13} on ellipsoids. *Small perturbations:* the predicted quotient is confirmed, for k = 4 up to n = 80. For k = 4 also n³S/δ was compared with its prediction 24n²(n+2)/((n+3)(n+4)²), which tends to 24: agreement within 1.5 % for all nine n; so the power of n in Proposition 11 is the right one. *Far from the ball* (17 bodies: l_q balls of revolution, balls cut by slabs and cylinders, convex hulls of a ball and two points at distance between 1.5 and 4√n): n²D(M)/δ(K,M) ≤ 17 for the 149 of 153 pairs (body, n) that the program resolves (in the other four D(M) is below the rounding level); the largest values, 13.4, 15.5, 16.8 for n = 40, 80, 160, belong to points at distance √n. So these examples suggest D(M) ≤ (C/n²)δ, and nothing contradicts Theorem 4. *A false alarm:* with a plain quadrature the thin slab gave values up to 93 for n = 160; this was an error at the kink of ρ_K. With the integral split there the value is 0.09, stable to four digits under refinement.
- `bookkeeping.py`: the eigenvalue inequalities of Lemma 9 (2·10⁵ random spectra), the Gamma formula and the bounds for λ_k and dim(H_k)λ_k², the exponents of 5.4 and 5.5.
These tests concern bodies of revolution and elementary inequalities only; Lemma 9 and Propositions 10, 11 were checked by reading.

## 5. Literature (12:19–12:31 PT)
Local collection of 157,670 preprints; 10 arXiv queries (stability of the Minkowski, Brunn–Minkowski and Blaschke–Santaló inequalities, mixed volumes, intersection bodies); three web searches. No inequality between the Santaló deficit of (IK)° and the Minkowski deficit of K and (IK)° was found, and no bound of this kind for all bodies. The method (transport plus Poincaré inequality) is known, as [A3] says: Figalli–Maggi–Pratelli, Eldan–Klartag (arXiv:1110.6584). **Novelty verdict:** Theorem 4 is new as far as I can tell.

## 6. Wording for the sheet
The proposed text ([A3], Section 10) is acceptable. I would add one sentence: "If the Poincaré constants of isotropic log-concave measures are bounded, as is claimed in recent preprints, the powers of log n can be omitted."
