Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N013: which commutators occur? A criterion for every rank)

Start: Tue Dec 29 09:30:29 AM PST 2026. End: Tue Dec 29 09:58:23 AM PST 2026.
Audited file: `targets/almost-intertwine-criterion/constructor_A.md`, md5 `a792eb0be2f5668c94dbb4fd6fa118a6`. I did not open the blind reconstruction. Papers were kept outside the repository.

## 0. Verdicts

| Claim | Mathematics | Novelty |
|---|---|---|
| Theorem 1(a) | **VALID** | known: Lin–Sine 1983, Theorem 5, with the same proof; Badea 2002, Theorem 2.3 |
| Theorem 1(b) | **VALID** | known in substance: Rosenblum 1969 for self-adjoint operators, same proof |
| Theorem 1(c) | **VALID** | not found in this form; it is the Gram matrix formula applied to a known factorization |
| Corollary 2 | **VALID** | as (c) |
| Remark 1 | **VALID WITH FIXES** (F3: common atoms) | – |
| Remark 2 | **VALID** (addition F5 advised) | – |
| Introduction, "Known part", ledger | **VALID WITH FIXES** (F1 overclaim, F2 credits, F4 wording) | – |

I found no error in a proof. The main objection is to the introduction: Theorem 1 does **not** settle the item that the sheet leaves open. Part (c) is the uniform boundedness of the truncated operators, written in coordinates. N013 should stay partial, and testing conditions for rank ≥ 2 should stay on the list of open items.

## 1. Line-by-line check

**(a).**
- *Telescoping.* U₂^{−k−1}(XU₁−U₂X)U₁^k = U₂^{−k−1}XU₁^{k+1} − U₂^{−k}XU₁^k, so S_n = U₂^{−n}XU₁^n − X and s ≤ 2‖X‖. Correct.
- *Averages.* S_kU₁−U₂S_k = U₂^{−k}KU₁^k − K and Σ_{k=1}^nU₂^{−k}KU₁^k = U₂S_{n+1}−K. Hence Y_nU₁−U₂Y_n = K−(U₂S_{n+1}−K)/n, and the error is ≤ (s+‖K‖)/n. Correct; K need not be a commutator here.
- *Compactness.* The closed balls of B(H₁,H₂) are compact in the weak operator topology (WOT) for all Hilbert spaces, separable or not. X ↦ XU₁−U₂X is WOT-continuous, because (XU₁h,k) = (X(U₁h),k) and (U₂Xh,k) = (Xh,U₂∗k). For a cluster point X of the sequence (Y_n) one takes a subnet; its indices tend to infinity, so the commutators of the subnet still tend to K in norm. For non-separable spaces a convergent *subsequence* need not exist, and the proof does not use one (F4).
- *The least norm is attained.* The solutions of norm ≤ m+1 form a WOT-closed subset of a ball, and the norm is WOT-lower semicontinuous. Correct. The same semicontinuity gives ‖X‖ ≤ s for the cluster points, so m ≤ s ≤ 2m.
- *Constants.* s = 2m occurs (U₁ = 1, U₂ = −1, and example E1 below). s = √2·m occurs (H₁ = ℂ, U₁ = 1, U₂ = multiplication by ζ on L²(dm), X1 = 1). The smallest quotient s/m found by a numerical search was 1.34. The claim m ≤ s is safe; it is not claimed to be sharp.

**(b).** Both identities for R_t are correct: the index shift gives the factors t^{k−1}−t^k = (1−t)t^{k−1} for k ≥ 1 and the single term −X (respectively K) for k = 0. (1−t)Σ_{k≥1}t^{k−1} = 1 gives ‖R_t‖ ≤ 2‖X‖, and (1−t)‖R_tU₁‖ ≤ (1−t)s′ → 0. Equivalently, −R_t is the unique solution of X(tU₁)−U₂X = K.

**(c).**
- *Adjoint.* (h,U₁^{−k}Ac) = (A∗U₁^kh,c), so 𝒜_n∗h = (A∗U₁^kh)_k and ℬ_n𝒜_n∗ = ΣU₂^{−k−1}BA∗U₁^k = S_n. Correct.
- *Index convention.* The (l,k) block of 𝒜_n∗𝒜_n is A∗U₁^{l−k}A, that of ℬ_n∗ℬ_n is B∗U₂^{l+1}U₂^{−k−1}B = B∗U₂^{l−k}B. **Both matrices carry the same convention; no transpose or conjugate is needed.** Reversing the index (or conjugating) in *both* matrices changes nothing. Doing it in one of them, or transposing the r×r blocks in one of them, gives a wrong formula (§2).
- *Spectral radius.* ‖S_n‖² = ρ(S_n∗S_n), and ρ(CD) = ρ(DC) holds for bounded C: E → F, D: F → E between different spaces, because the nonzero spectra agree. Neither commutativity nor positivity is used. The product of two positive semidefinite matrices has a real nonnegative spectrum, and ρ(GH) = ‖G^{1/2}H^{1/2}‖².
- *A, B not injective.* Never used. A change (A,B) → (AG^{−∗},BG) turns T_n(M_A)T_n(M_B) into a similar matrix, so the number depends only on K.
- The bounds m² ≤ sup ≤ 4m² follow from (a). The constant 4 is attained (E1).

**Corollary 2.** A1 = a, B1 = b, BA∗h = (h,a)b, M_A = μ, M_B = ν. Correct.

**Consistency with Part A(ii) of the sheet.** If F is the function of A(ii), let L be the block lower triangular Toeplitz matrix of F and T = Re L. After reversing the order of the blocks in both matrices, T_n(M_A) ≤ T and T_n(M_B) ≤ 4Re(L^{−1}) = 4L^{−1}TL^{−∗}. So ρ(T_n(M_A)T_n(M_B)) ≤ 4‖T^{1/2}L^{−1}T^{1/2}‖² ≤ 4, as it must be for ‖X‖ ≤ 1.

**Remark 1.** False as it stands if μ and ν have a common atom and "boundedness" is that of the truncated transform, which ignores the diagonal; this is the setting of Hytönen's theorem quoted on the sheet. For μ = ν = δ₁ the truncated transform is 0, but no X exists. In general, with a common atom ζ₀, e = 1_{ζ₀}(U₁)a and f = 1_{ζ₀}(U₂)b, we have ((XU₁−U₂X)e,f) = 0 and (Ke,f) = ‖e‖²‖f‖² ≠ 0. Without common atoms the remark is correct.

**Remark 2.** Correct.

## 2. Computations

Programs: `code_audit_A/`. The Toeplitz matrices were built from the spectral measures, S_n from powers of the operators.

- `check_formula.py`: Haar unitary matrices of sizes ≤ 9, complex Gaussian A, B, n = 1,…,8, 40 pairs for each r. Relative error of ‖S_n‖² = ρ(T_n(M_A)T_n(M_B)): 5.6·10⁻¹⁵ (r=1), 4.9·10⁻¹⁵ (r=2), 6.0·10⁻¹⁵ (r=3). With the conjugate of T_n(M_A) the quotient of the two sides ranges over [0.11, 11]; with transposed blocks (r ≥ 2) over [0.10, 9.1]. Non-injective A, B and r > dim H_i: error 1.2·10⁻¹⁴. K of full rank (§5(iii)): 3.5·10⁻¹⁵. All identities of (a) and (b): ≤ 2·10⁻¹⁴.
- `check_exact.py`: over the Gaussian rationals the characteristic polynomials of S_n∗S_n and T_n(M_A)T_n(M_B) agree up to a power of x in 27 of 27 cases (r, n ≤ 3), and disagree with the conjugate of T_n(M_A) in every case with n > 1.
- `check_least_norm.py`: m by convex optimization, also with common eigenvalues (non-unique X): 146 cases, 1.62 ≤ s/m ≤ 2.00.
- `examples.py`, `check_examples_direct.py`: §5(iv).

## 3. Citations

- **Badea** (arXiv source and the published text; same numbering). *Theorem 2.1:* V an isometry, T power bounded; X = TZ−ZV has a bounded solution with Z(I−VV∗) = 0 iff sup_n‖Σ_{j≤n}T^jXV∗^{j+1}‖ < ∞. *Corollary 2.2:* U unitary, T power bounded; the operator matrix (T X; 0 U) is similar to T⊕U iff it is power bounded. *Theorem 2.3:* T a coisometry, V power bounded; there is a bounded solution with (I−T∗T)Z = 0 iff sup_n‖Σ_{j≤n}T∗^{j+1}XV^j‖ < ∞. With T = U₂, V = U₁, X = −K the side condition is void and Theorem 2.3 is the equivalence in (a) with the same sums; Theorem 2.1 is the mirror image with ΣU₂^jKU₁^{−j−1}. The citation is correct. The inequalities m ≤ s ≤ 2m and the limit points are in the proofs only (with a Banach limit). Badea calls Corollary 2.2 "known" and refers to Foias–Williams, Wu, Conway–Morrel–Stampfli and Carlson–Clark–Foias–Williams.
- **Lin–Sine** (read). The file cites them only for "the principle". That is too little. *Theorem 5* (pp. 157–158): if T is power bounded on a Banach space X, then y∗ ∈ (I−T∗)X∗ iff sup_k‖Σ_{j<k}T∗^jy∗‖ < ∞; the proof takes a weak-∗ closure point of n^{−1}Σ_{k≤n}Σ_{j<k}T∗^jy∗. For T∗(X) = U₂^{−1}XU₁ on B(H₁,H₂), the dual of the trace class, and y∗ = U₂^{−1}K, the sums are S_k and the solution is −X. **This is part (a) with the proof of the file.**
- **Sz.-Nagy**, Acta Sci. Math. (Szeged) 11 (1947), 152–157. The operator (U₂ K; 0 U₁) has the powers (U₂^n U₂^nS_n; 0 U₁^n). So s < ∞ iff all its integer powers are uniformly bounded, iff it is similar to a unitary operator; then H₂⊕0 has an invariant complement, and such a complement is the graph of a solution X. For two unitary operators (a) goes back to this.
- **Rosenblum 1969** (I read the introduction and the main theorem in an online extract; the publisher's file did not open): for self-adjoint A, B, (B+iy)T_y − T_y(A−iy) = Q has a unique solution, BX−XA = Q has a bounded solution iff {‖T_y‖: y > 0} is bounded, and weak limits of T_y are solutions. This is (b) for self-adjoint operators.
- **Kapustin 2015** (read). Page 127 contains the identity X−U₂^{−N}XU₁^N = Σ_{k=1}^NU₂^{−k}(U₂X−XU₁)U₁^{k−1}; the right side is −S_N. On the circle his regularization is, up to a factor, the half-sum of −R_t and its mirror image (p. 130).

## 4. Is part (c) known?

I did not find the formula with block Toeplitz matrices as a criterion for (1). Its ingredients are known:

- *Factorization.* For matrices, S_n = ℬ_n𝒜_n∗ is the "Krylov" representation of the inverse of a displacement operator: V. Y. Pan and X. Wang, *Inversion of displacement operators*, SIAM J. Matrix Anal. Appl. 24 (2003), 660–677, Corollary 4.2 and Theorem 4.8 (rank of K = displacement rank). For unitary operators the Gram matrices of these sequences are block Toeplitz. The rest is the formula ‖Σ(·,x_k)y_k‖² = ρ(G_xG_y) with Gram matrices G_x, G_y.
- *Truncation.* For r = 1 the kernel of S_n is (1−(w z̄)^n)/(z−w), a standard regularization of the Cauchy kernel; the bound 2‖X‖ is the multiplier argument of Liaw–Treil, Rev. Mat. Iberoam. 29 (2013), 53–74, Lemma 2.1, for a point mass in place of ρ ∈ L¹.
- *Criteria by Fourier coefficients.* M. Cotlar and C. Sadosky characterized the boundedness of the Hilbert transform by the positivity of finite, piecewise Toeplitz matrices formed from the Fourier coefficients of the measures: for one measure in Studia Math. 53 (1975), 75–101, Proposition 2.1; for two measures in Proc. Sympos. Pure Math. 35, Part 1 (1979), 383–407. Their inequality is ∫|Hf|²dμ ≤ M²∫|f|²dν for polynomials f. It forces μ to be absolutely continuous, so it is a different problem for singular measures; but a criterion of this *type* is not new.
- In the literature on Toeplitz products and the Sarason conjecture (Hardy space: the rank-one case with dμ = |g|²dm, dν = |f|²dm) I found Poisson and testing conditions, but no criterion with T_n(|g|²)T_n(|f|²).

The statement "was not found in the literature" is acceptable for the formula if the file also says that it is an elementary reformulation.

## 5. What the criterion adds to the sheet

**(i) Is it a condition on the spectral measures alone?** Yes, on the *matrix* measures M_A, M_B. This is no gain: it is clear beforehand that the answer depends only on them. If P₁, P₂ are the projections onto the reducing subspaces generated by ran A and ran B, then P₂XP₁ is again a solution, and the pair (U₁,A) restricted to P₁H₁ is determined by M_A up to unitary equivalence. The criterion A(ii) of the sheet is also expressed by M_A and M_B only; the file does not mention it. The *scalar* spectral measures do not suffice for r ≥ 2: in E5 and E6 below all vectors a₁, a₂, b₁, b₂ have the same scalar spectral measures, and X exists in E5 but not in E6.

**(ii) Is it more than a restatement?** No. On L²(M_A) and L²(M_B) the operator S_n is

(S_nf)(z) = z̄ Σ_{−n<j≤0}σ̂(j)z^j, σ = M_Af,

a partial sum of the Fourier series of the vector measure M_Af. So (c) says: X exists iff these partial sums are uniformly bounded from L²(M_A) to L²(M_B). The matrix formula computes the norm of an operator of rank ≤ nr. What it does give:
- an explicit form without the auxiliary function F of A(ii), at the price of a factor 2 in the norm, and without assumptions on atoms, spectral type or the kernel of K;
- a rigorous lower bound m ≥ ½ρ(T_n(M_A)T_n(M_B))^{1/2} from the 2n−1 Fourier coefficients of index |j| < n, for every single n.

What it does not give: a condition that can be verified. Finitely many n never prove existence. A sparse sequence of n is not enough either (E4), and the convergence can be logarithmically slow (E8a). There is no localization to arcs. For r ≥ 2 the open problem is the two-weight inequality with matrix measures for f ↦ ∫(w−z)^{−1}dM_A(w)f(w). Testing theorems with matrix measures are known for well localized (dyadic) operators (Bickel, Culiuc, Treil, Wick, Trans. Amer. Math. Soc. 371 (2019), 6213–6240); I found none for the Hilbert transform.

**(iii) Infinite rank, compact K.** (a) and (b) hold for every bounded K; (c) is stated only for finite rank. The extension is immediate:

> Let E be any Hilbert space, A ∈ B(E,H₁), B ∈ B(E,H₂), K = BA∗, and T_n(M_A) = (A∗U₁^{l−k}A)_{0≤l,k<n} ∈ B(Eⁿ), similarly T_n(M_B). Then ‖S_n‖² = ρ(T_n(M_A)T_n(M_B)) = ‖T_n(M_A)^{1/2}T_n(M_B)^{1/2}‖², and all conclusions of (c) hold.

The proof is the same, since ρ(CD) = ρ(DC) for bounded operators. Every bounded K has this form: K = V|K|, E = H₁, A = |K|^{1/2}, B = V|K|^{1/2}. If K is compact, so are A, B and the matrices T_n, and for each fixed n the number is the limit of those of the truncations K_r of rank r, since ‖S_n(K)−S_n(K_r)‖ ≤ n‖K−K_r‖. The limits in r and the supremum in n cannot be interchanged in general: the pieces of K may have no solution although K has one (E5, E8a).

**(iv) Tests.** μ is the Cantor measure on the arc {e^{ix}: 0 ≤ x ≤ 1}, U the multiplication by z on L²(μ), V = U−2(·,z̄)1, ν the spectral measure of V and 1 (Herglotz function 1/F_μ). The table shows ρ_n = ρ(T_n(M_A)T_n(M_B)).

| Example | X exists? | n=1 | 16 | 256 | 1024 | last value |
|---|---|---|---|---|---|---|
| E1: rank-one perturbation, X = I, K = 2(·,z̄)1 | yes, m = 1 | 4 | 3.69 | 3.99 | 3.998 | 3.994 (n=4096) |
| E2: K = (·,q z̄)1, q ∈ L²(μ) unbounded | no | 6.83 | 5.45 | 14.9 | 23.5 | 32.3 (4096) |
| E3: the pair (μ,μ) | no | 1 | 45.3 | 253 | 978 | 2715 (4096) |
| E5: X = V, VU−UV = 2(·,z̄)z−2(·,z̄²)1, rank 2 | yes, m ≤ 1 | 0.48 | 3.96 | 3.37 | 3.998 | 3.996 (2048) |
| E6: 2(·,z̄)z+2(·,z̄²)1, rank 2 | no | 15.0 | 717 | 4047 | 15630 | 20380 (2048) |
| E7: X = I, unitary perturbation of rank 2, singular 2×2 matrix measure | yes, m ≤ 1 | 4 | 3.996 | 4.000 | 4.000 | 4.000 (2048) |
| E8a: Lebesgue measure, X = [P₊,φ], φ = log\|1−z\| ∈ BMO, rank 2 | yes | 0.82 | 1.61 | 1.97 | 2.07 | 2.17 (8192) |
| E8b: the same, φ = \|1−z\|^{−1/4} ∉ BMO | no | 0.12 | 0.59 | 2.39 | 4.79 | 13.55 (8192) |

- E1: the maximum over n ≤ 200 is 4.0000000000 = 4m². E5, E7: the maximum over n ≤ 100 is 4.000000 ≤ 4m².
- E2: μ and ν are mutually singular, and a solution would have to be the multiplication by q̄/2. The growth exponent is 0.29 (expected 0.315). E3: 0.77 (expected 0.738). E8b: 0.500 (expected 0.5).
- E8a: each of the two rank-one pieces of K alone has no solution (for one of them ρ_n = 64.9 at n = 4096), their sum has one. Since S_n → −X weakly, sup ρ_n ≥ ‖X‖² = π²/4 = 2.47; at n = 8192 the value is still 12% below this.
- **E4, a warning.** a = 1 with U₁ = 1 (μ = δ₁) and ν = Σ_{k≥1}|1−w_k|²δ_{w_k}, w_k = e^{2πi/2^k}. The only candidate is X1 = 1/(1−w), and ‖X1‖² = Σ1 = ∞, so no X exists. Here ρ_n = Σ_k|1−w_k^n|². For n = 2^j it equals 6.7893 for *every* j; for n = (4^j−1)/3 it grows like 6j (115.6 for j = 19). So a check along the powers of 2 would wrongly report existence.
- `check_examples_direct.py` compares E1, E3, E5, E6, E7 with explicit unitary matrices (relative error ≤ 4·10⁻¹⁴).

## 6. Required fixes

- **F1 (overclaim, lines 5 and 22).** The sheet asks for conditions "that can be tested", and Remark 1 of the file itself says that (c) is not a testing condition. Also, the sheet lists three open items, not one, and (c) is stated for finite rank only. Replace the end of line 5 by: "One of the items it leaves open is: conditions on the spectral measures, for commutators of rank ≥ 2, that can be tested. Theorem 1(c) does not settle it. It rewrites the uniform boundedness of the truncated operators S_n, for finite rank, as a uniform bound for finite matrices formed from the Fourier coefficients of the matrix spectral measures." In line 22 add that the scalar spectral measures do not suffice for r ≥ 2, and compare with A(ii) of the sheet, which also uses only M_A and M_B: here no auxiliary function is needed, but a factor 2 is lost.
- **F2 (credits, lines 26 and 48).** (a) is Theorem 5 of Lin and Sine, with its proof, for the operator X ↦ U₂^{−1}XU₁, and Theorem 2.3 of Badea; for unitary operators see also Sz.-Nagy (1947). (b) is Rosenblum's theorem for unitary operators; the ledger must not list it as new. For (c) add: S_n is on p. 127 of Kapustin (2015), the factorization is known for matrices (Pan–Wang), criteria by Fourier coefficients for the Hilbert transform are due to Cotlar and Sadosky, and (c) is an elementary reformulation. Delete the contrast "formulated for the regularized operators, not for the spectral measures": S_n is itself a regularized operator.
- **F3 (Remark 1).** Add "if μ and ν have no common atoms; if they have one, no X exists".
- **F4 (wording, lines 13 and 16).** "Nonnegative" means positive semidefinite. "Weak limit point" means a cluster point in the weak operator topology, that is, the limit of a subnet.
- **F5 (advised, Remark 2).** The supremum must be taken over all n; the powers of 2 are not enough (E4).
- **Optional.** State (c) for every bounded K as in §5(iii).

## 7. Recommendation

Theorem 1 and Corollary 2 are correct and can go on the sheet as a short remark next to A(ii), marked as an elementary reformulation of known facts. The status of N013 does not change. Open item (a) of the sheet should be worded as "testing (local) conditions": the present words "or other conditions on the spectral measures" are already met by A(ii) and by (c).

## 8. Files

`audit_hostile_A.md`; `code_audit_A/check_formula.py`, `check_exact.py`, `check_least_norm.py`, `examples.py`, `check_examples_direct.py`.
