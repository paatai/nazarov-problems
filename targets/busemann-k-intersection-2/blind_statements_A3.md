Curated by Paata Ivanisvili

# Blind reconstruction A3 — statements-only brief (target `busemann-k-intersection-2`, part 3, problem N118)

Level 1: hypotheses and conclusions only; prove or refute independently, with complete proofs. Hints on request: `blind_hints_A3.md` (level 2).
**Allowed reading:** this brief; `targets/ROLES.md`; the sheet `problems/N118-*/problem.tex`; `paper/busemann-k-intersection/main.tex`; the literature, including Christ, arXiv:1506.00157
(near equality in the Riesz-Sobolev inequality). You may use as given: Theorem C' of part 2 with constants that are locally uniform in k (statement in `blind_statements_A2.md`, C1).
**Forbidden:** all other files of `targets/busemann-k-intersection-2/` and other folders under `targets/`. **Write only** `blind_reconstruction_A3.md`, `code_blind_A3/`.

**Setting** as in `blind_statements_A2.md`: V_k(K) = |{ |(||x||_K^{-n+k})^| > 1 }|, 0 < k < n/2 real, R(f) = ||Lambda f||_{L^{n/k}}/||f||_{L^{n/(n-k)}}, Lambda = T_k/T_k1.

**C1.** Let n >= 2 and let m >= 4 be an even integer. There is eps > 0 such that for every real k with |k - n/m| <= eps and every origin-symmetric star body K in R^n: V_k(K) <= V_k(B_K), with
equality only for centred ellipsoids. (No condition on the sign of the Fourier transform.)
**C2.** For real even f in L^{n/(n-k)}(S), f not 0, let T(f) = |Lambda f|^{n/k-2} Lambda f. Then R(T(f)) >= R(f). If I_kK and I_k(I_kK) exist, then |I_k(I_kK)| |I_kK|^{-(n-k)/k} >= |I_kK| |K|^{-(n-k)/k}.
Say for each claim: proved, refuted, or not decided.
