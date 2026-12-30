Curated by Paata Ivanisvili

# N082, literal question (LQ), constructor C: progress log

Started: Tuesday 29 December 2026, 18:34 PT.

## Entry 1 (Tuesday 29 December 2026, 18:42 PT). Reading done, first check of the main plan
- Read: sheet, constructor_A.md (Steps 1-14), IDEAS.md, constructor_B.md Part V.
- Working hypothesis: (LQ) is TRUE. The scheme "cells + one-step transport + contraction + path" seems to close. Points that I have checked by hand so far [to be written in detail]:
  (i) cells can be defined by the condition "|F|+r|grad F| at z controls sup of |F| on D(z,2r)" (no doubling index, no monotonicity needed); delta is Lipschitz by construction;
  (ii) the set {|F| >= Lambda S_Q} meets D(z_Q, C Lambda delta_Q) by the gradient estimate alone, and is joined to the unit circle (maximum principle); Beurling's estimate gives the decay with exponent 1/2;
  (iii) weights Phi_Q(z) = (delta_Q/(delta_Q+|z-z_Q|))^alpha with small alpha (1/6), NOT alpha = 2: with alpha = 2 the contraction fails for far cells, because harmonic measure decays only like R^{-1/2};
  (iv) V can be made tangential to the unit circle with the same bounds (reflected kernel), so h maps the disc onto itself.
- To do: details of one-step lemma, regularity of the path, write-up.

## Entry 2 (Tuesday 29 December 2026, 18:58 PT). Decision: (LQ) is TRUE; direct nonlinear proof, no path in time
**Exact reformulation.** g qc of the disc with g_zbar = mu g_z, G real, p = 2G_z, J = (mu p - |mu|^2 pbar)/(1-|mu|^2). Then G o g^{-1} is harmonic iff
 (E) Delta G = 4 Re d_z J (checked by hand and symbolically with an explicit g and U).
With G = (1+psi)F and f = 2F_z: Delta(psi F) - 4Re d_z(mu f) = qF + 4Re d_z N(psi,mu), N at least quadratic, every term contains a factor mu.
**Function space.** Cells x (centre z_x, size d_x), weights Phi_x(z) = (d_x/(d_x+|z-z_x|))^{1/6}; norm of (psi,mu): sup_z sum_x e_x Phi_x(z), where e_x = scaled C^{1,1/2} x C^{1/2} norm on the cell x. In this space the quadratic term is again an admissible source (e_x^2 <= (sup e) e_x), so Banach's fixed point theorem gives an exact solution with norm <= C||q||, as soon as the LINEAR problem Delta(psi F) - 4Re d_z(mu f) = rho is solved in it.
**Linear problem.** One-step lemma: unit source at the cell Q -> sources of total weighted strength <= 1/2 at other cells (harmonic measure of a region T of bounded complexity around Q). Two cases: F almost constant on T (Green potential, psi only); F not almost constant on T (bounded geometry, compactness, flow with mu only, distribution p_y proportional to omega_y S_y).
**Map.** The same norm controls the full Beurling transform (not only its real part): |Dh - I| <= C||q||. By reflection h maps the disc onto itself, h(0)=0. Also h is C^1 (conformal differential at the critical zeros of F).
**Claim (all steps checked by hand, text in preparation).** For ||q|| <= eps_0: F = phi (U o h), U harmonic in D, h a C^1 diffeomorphism of D onto D, h(0)=0, |Dh - I| <= C||q||, phi continuous, |phi - 1| <= C||q||.

## Entry 3 (Tuesday 29 December 2026, 19:12 PT). Complete text, version 1
constructor_C.md contains the complete proof of Theorem 1 (affirmative answer to the literal question, C^1 version, |Dh-I| <= C||q||, |phi-1| <= C||q||, h(D)=D, h(0)=0). blind_statements_C.md: setting and claims. level2_hints_C.md: second-level hints for a blind reconstructor. First self-check done (all constants, order of the choices, both cases, boundary, critical zeros). A second self-check follows; any change will be recorded here and in MAIN_READY.txt.

## Entry 4 (Tuesday 29 December 2026, 19:18 PT). Second self-check, version 1.1
Line-by-line check of all sections. No mathematical change; clarifications: bound of psi in Case 1 written out ((alpha), (beta), (gamma) in 5.6), product rule for |.|_*, choice of eps_0 in 3.6. Checked again: independence of C_11 of Lambda, R, r; order of the constants; (4.3) for all z; behaviour at the circle; critical zeros.

## Entry 5 (Tuesday 29 December 2026, 19:32 PT). Additions requested by the coordinator
constructor_C.md is frozen (version 1.1). New files: source_comparison.md (question of the source against Theorem 1), variants.md ((a) C^{1,alpha} up to the circle: proved for one absolute alpha > 0; (b) div(A grad F)+qF = 0: proved for A close to I in C^{1,1}, and in C^{0,gamma} if det A = 1; false for A only continuous; (c) eigenfunctions in all discs of radius c lambda^{-1/2}: proved), constructor_C_errata.md (E1: a wrong side remark in Section 8 (5), no proof affected; A1: shorter proof of Proposition 3.3).
