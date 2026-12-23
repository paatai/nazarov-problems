Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): Problem 8 of Busemann and Petty in ℝ⁴

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* A *body* is an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3 (compact, convex, K = −K, interior points). |·| is the volume in the respective dimension, κ_n = |Bⁿ|.
* du is the Lebesgue measure on S^{n−1}, with total mass nκ_n. A_K(u) = |K∩u^⊥| is the (n−1)-dimensional volume of the central section.
* S_K is the surface area measure of K on S^{n−1}, S(K) = S_K(S^{n−1}) the surface area.
* K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S^{n−1}. Every body has an isotropic linear image.

## Claims

**Proposition 1 (all n ≥ 3).** If S_K is absolutely continuous with respect to du and dS_K = C·A_K^{n+1}du with a constant C > 0, then
S(K)ⁿ(∫A_Kⁿdu)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}(∫A_K^{n+1}du)ⁿ.
Moreover every linear image of K satisfies the same hypothesis (with another constant).

**Theorem B (n = 4).** Let K ⊂ ℝ⁴ be an isotropic origin-symmetric convex body. Then
S(K)⁴·(∫_{S³}A_K⁴du)⁵ ≥ 256π⁴·|K|³·(∫_{S³}A_K⁵du)⁴, with equality only for balls.

**Theorem A (n = 4).** Let K ⊂ ℝ⁴ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁵ for almost every u ∈ S³, C > 0 a constant. Then K is an ellipsoid.

## Black boxes

The Blaschke–Santaló inequality for origin-symmetric bodies; the Brunn–Minkowski theorem; the spectrum of the Laplacian on S^{n−1}; the Funk–Hecke formula (mean over great subspheres). The case n = 3 of these statements is the subject of `targets/volume-product-intersection-body/blind_statements_A.md` and may be used as a model.

## Remarks

* The constructor's proof of Theorem B ends with a finite computation in interval arithmetic (inequalities between explicit functions of one real variable). A blind reader may use rigorous interval arithmetic, own code.
* A numerical attempt to refute Theorem B is also useful.

## Not claimed

Anything for n ≥ 5. Anything on the fifth Busemann–Petty problem.
