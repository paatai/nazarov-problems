Curated by Paata Ivanisvili

# Status of the paper "Reflectionless measures on undulated layers and crossing hyperplanes" (P2, problem N060)

Status: DRAFT, paper audit pending. Version 1, Wednesday 30 December 2026, 00:41 PT. 11 pages. md5 of main.tex: 24c1b1da703f49182e4494e8d7ed44e9.

**Content.** Theorem 1.1: for every d >= 2, d-1 < s < d and every even L, a real-analytic family mu_{w,eps} of reflectionless measures on undulated layers near equally spaced hyperplanes (L masses near 1 and one amplitude); not products for eps != 0. Corollary 1.2: the reflectionless non-products are not contained, up to rigid motions, in countably many families with a bounded number of parameters (locally Lipschitz dependence). Theorem 1.3: for every s and m >= 2 a measure dist(X,E)^a on m hyperplanes through a (d-2)-plane E with equal angles.

**Sources.** `targets/reflectionless-full-description/constructor_R.md` (md5 771dfea1cfdafad048c62183963e7d34) and `constructor_R3.md` (md5 a98b50b7f7c3c202d0c81c83c186359f), both after the fixes of the hostile audit; Theorem 1.3 and Remark 8.2 come from `blind_reconstruction_R.md` (md5 6d20d4b0b002ac5cc737582d4c3a5e70; Theorem 1 with its by-product, and Theorem 5). Quoted: only the definition of [JNRT] and standard tools (analytic implicit function theorem, Poisson summation, Hoelder theory of Fourier multipliers on the circle). The papers P1, [RP], [RAD] are cited in the introduction and in remarks only.

**Deviations from the audited texts. A paper auditor should read these places first.**
1. One proof for all w and L (Section 5); the case w = (1,...,1) of R is contained in it.
2. The unknown amplitude is divided out: Psi = Phi(w,k,eps(e+psi))/eps, one application of the analytic implicit function theorem (Lemma 4.3).
3. Lemma 2.1 is a new formulation of the criterion, with windows D_J and a cut-off |x-x'| > delta in the plane; it serves Theorems 1.1 and 1.3.
4. Proposition 4.2 is proved with the formula (4.2) for the function phi_xi and Poisson summation; no numerical value is used.
5. Corollary 1.2: Brouwer's theorem instead of a local diffeomorphism.
6. Theorem 1.3 has not been in any constructor text. It was found and proved by the blind reader of R; the integrator checked that proof line by line and wrote the present version with the formula T(a) = integral of g(tau) tau^a. It has had no hostile audit.

**Checks by the author of the draft.** Read completely once after writing, on 30 December 2026.
