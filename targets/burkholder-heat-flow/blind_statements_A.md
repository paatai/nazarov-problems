Curated by Paata Ivanisvili

# Statement only (target `burkholder-heat-flow`, problem N016)

**Setting.** For a function f: C -> C with locally integrable first derivatives write ∂f and ∂̄f for the complex derivatives (f_z, f_{\bar z}), so that Df(h) = ∂f h + ∂̄f \bar h. For a real 2x2 matrix A, written as A h = a_+ h + a_- \bar h with complex numbers a_+, a_-, put

- B_p(A) = [(p-1)|a_-| - |a_+|] (|a_+|+|a_-|)^{p-1} if 2 <= p < oo,
- B_p(A) = [|a_+|/(p-1) - |a_-|] (|a_+|+|a_-|)^{p-1} if 1 < p < 2

(Burkholder's functions). Let L(A) = |a_+|^2 - |a_-|^2 if |a_+|+|a_-| <= 1 and L(A) = 2|a_+| - 1 otherwise. Let f_t = e^{t Laplacian} f be the heat extension.

**Black box** (Agazzi, Astala, Banuelos et al., arXiv:2609.28311v2, Theorem 1 and Corollary 2). For every f: C -> C with Df in L^2 (respectively in L^p), int_C L(Df) dA >= 0 (whenever the integral converges absolutely) and int_C B_p(Df) dA >= 0.

**Claim.** Let 1 < p < oo, p != 2. There is a continuous function f: C -> C with Df in L^p(C) such that I(t) := int_C B_p(Df_t) dA satisfies

I(0) = 0, I(t) > 0 for all sufficiently large t, and I(t) -> 0 as t -> oo.

Consequently t -> I(t), t >= 0, is not monotone. (For p > 2 and phi = ∂̄f this says that the integral of Burkholder's function b(x,y) = (|x| - (p-1)|y|)(|x|+|y|)^{p-1} of the pair (B phi_t, phi_t), B the Beurling-Ahlfors transform, starts at 0, becomes negative and returns to 0.)

**What to deliver.** VALID (own complete proof), VALID WITH FIXES, INVALID or NOT RECONSTRUCTED (smallest missing step). It is allowed to use the black box, standard facts on the heat semigroup, and the known extremal functions for the lower bound of the norm of B (Lehto; Baernstein and Montgomery-Smith).
