Curated by Paata Ivanisvili

# Blind reconstruction A2 — statements-only brief (target `busemann-k-intersection-2`, part 2, problem N118)

Level 1: hypotheses and conclusions only; prove or refute independently, with complete proofs. Hints on request: `blind_hints_A2.md` (level 2).
**Allowed reading:** this brief; `targets/ROLES.md`; the sheet `problems/N118-*/problem.tex`; `paper/busemann-k-intersection/main.tex`; Yaskin, arXiv:2208.03882; the literature on
stability of sharp inequalities; textbooks. **Forbidden:** all other files of `targets/busemann-k-intersection-2/` and other folders under `targets/`.
**Write only** `blind_reconstruction_A2.md` and `code_blind_A2/` in this folder.

**Setting.** S = S^{n-1}, sigma the normalized surface measure, 0 < k < n/2 real, p = n/(n-k), q = n/k. For even f in L^p(S) let f_[k](x) = |x|^{-n+k} f(x/|x|); its Fourier transform
(with e^{-2 pi i x.xi}) is homogeneous of degree -k, and its restriction to S, a function in L^q(S), is T_kf. Lambda f = T_kf/T_k1. For an origin-symmetric star body K (rho_K > 0 continuous and even)
f_K = rho_K^{n-k}, V_k(K) = |{xi : |(||x||_K^{-n+k})^(xi)| > 1}|. If the k-intersection body I_kK exists, V_k(K) = c_{n,k} |I_kK| with a constant that depends only on n, k. B_K is the centred ball with
|B_K| = |K|; E runs through the centred ellipsoids; L_K is the isotropic constant, L_K^2 = (det int_K x x^T dx)^{1/n} |K|^{-1-2/n}; "triangle" is the symmetric difference.

**C1.** Let R(f) = ||Lambda f||_{L^q(sigma)}/||f||_{L^p(sigma)} and dist(f) = inf_{E, a real} ||f - a f_E||_p/||f||_p. There are delta, c > 0 (depending on n and k) such that for every real even
f in L^p(S), f not 0, with dist(f) <= delta: R(f) <= exp(-c dist(f)^2), and R(f) = 1 if and only if f = a f_E for some E and a not 0.

**C2.** There are delta, c > 0 (depending on n and k) such that for every origin-symmetric star body K in R^n with d(K) = inf_E |K triangle E|/|K| <= delta:
V_k(K)/V_k(B_K) <= exp(-c d(K)^2), with V_k(K) = V_k(B_K) only for centred ellipsoids.

**C3.** There is eta > 0 (depending on n and k) such that every origin-symmetric star body K in R^n with L_K <= (1+eta) L_B satisfies V_k(K) <= V_k(B_K), with equality only for centred ellipsoids.

Say for each claim: proved, refuted (with a counterexample), or not decided. Also say whether the exponent 2 in C1 and C2 can be replaced by a smaller one.
