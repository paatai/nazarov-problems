Curated by Paata Ivanisvili

# N053, statement (Q') of `ad-regular-zbar-kernel-3`: not decided. Exact obstruction and four facts

**Dated note, 29 December 2026, 23:08 PT:** the question of problem N053 is answered; the answer is no: see `targets/ad-regular-zbar-4/AUDIT.md`. Statement (Q′), not decided here, is proved there. Facts (A) to (D) stay true.

22 December 2026, Pacific time; started 09:13. **No proof that nu does not exist, and no construction. N053 stays open.** Notation of [K3] = `ad-regular-zbar-kernel-3/constructor_A.md`. The facts below are proved (short proofs in `SKETCH.md`) but unaudited; none of them settles (Q'). The stationary phase route of [K3, Section 7] was not used.

**Setting.** L_s(z) = z - s conj z, |s| < 1. For a compact clopen piece F of E = supp nu and a loop Gamma in the complement of E around F let P_F(s;t) = int e^{t c} d zeta over L_s(Gamma), where c is the Cauchy transform of the image of nu under L_s. P_F is holomorphic in (s,t), |s| < 1, t in C.

**(A) Meaning of the law.** (1.1) implies d/ds log P_F(s;t) = t(lambda + gamma(t)) at s = 0, for every F. So (1.1) prescribes the first-order response of nu to non-conformal linear maps, and it is the same for all pieces. If gamma is entire, the zeros of t -> P_F(0;t) are stationary under all L_s.
**(B) Where the lower density bound enters.** If nu has linear growth and satisfies (1.1), and if there are pieces with nu(F_k) >= c diam F_k and diam F_k / dist(F_k, E \ F_k) -> 0, then gamma = 0. AD-regularity excludes such isolated pieces. This explains gamma = 0 for the discs of Jaye and Nazarov, and it is the only place found where the lower bound matters. It gives no contradiction for AD-regular nu.
**(C) Rigidity.** If nu is AD-regular with unbounded support and constant densities of all orders, and if the images of nu under L_s have this property for all small s, then nu is a multiple of length on a line. So a counterexample to (Q') loses the law under non-conformal linear maps.
**(D) Integrability.** e^{tC} is in L^p_loc for p < 1 + 1/k, k = |t| sup|u - gamma(t)| < 1 (t in the component of 0), because Phi_t is quasiconformal up to a reflection. This is compatible with the exponential growth of the moments of C at non-flat scales.

**Obstruction.**
1. The law is additive in F and local. Every special choice of F (elongated pieces, unions, pieces at corners, annular pieces of a set invariant under a dilation) gives an identity that follows from those of its parts. So ideas (1) and (2) of the task produce no algebraic contradiction at one scale.
2. The law is of first order in s. By (C), second-order information in s would finish the proof, but (1.1) does not contain it, and boundedness of T_K does not give it: for the images one would need the Cauchy kernel as well.
3. For large t, bounding gamma through P_F needs one F for which the dominant contributions to P_F do not cancel. Without this one is back at the coincidences of critical values of C in [K3, Section 7].
4. Construction (idea 4): one functional equation in t per piece at every scale, against finitely many parameters per generation for a finite pattern. I found neither a formal obstruction nor a scheme.

**What would help.** (i) Any second-order version of (A) for blow-up limits of a mu with T_K bounded; or (ii) a proof that for some F and some direction the growth of P_F(0;t) is not reduced by cancellation; this would give gamma of exponential type zero, and non-constant polynomials would remain to be excluded.
