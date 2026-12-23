Curated by Paata Ivanisvili

# Hand-over notes for bang-degree-2, large-spaces-2, jacobi-simon-counterpart-2 (21 December 2026, 22:40 PT)

Start from the statement files; the first derivations are in catalog/recheck/sweep2_E2.md (blocks N144, N145, N139, N141, N142, N149). Further notes (all in /tmp/e2, not in the repository):
- bang-degree-2: /tmp/e2/bang/N144_N145_derivations.md; numerical checks /tmp/e2/bang2/{phi2.py, phi3.py, two2.py, n145ex.py}; text of the source [NSV]: /tmp/e2/bang2/nsv.txt.
- large-spaces-2: /tmp/e2/final/N139_N141_N142.md (helper report, with a second proof of the hereditary form and of Theorem 1').
- jacobi-simon-counterpart-2: /tmp/e2/final/N149.md, /tmp/e2/n149/NOTES.md, code /tmp/e2/n149/num/ha.py (H_A for finite sequences), texts of the papers in /tmp/e2/n149/txt.

Points that are not in the sweep report but are used in the statement files:
- bang-degree-2, Theorem 2: the recursion of the sharpened lemma works along any path of length L from the maximum point x_0 through zeros of f, f', ..., f^{(N-1)} in this order: S_A(l,N) < eL. By Rolle there is such a path of length <= 1 + min(x_0, 1-x_0).
  For (c): apply the one-sided version on both sides: S_A(l,N_1) + S_A(l,N_2) < e.
- bang-degree-2, Theorem 5(a): prove it directly with the iterated quotient rule and the bound prod M_{l_i}/l_i! <= (M_k/k!) a_1^m/(a_1...a_m) for l_1+...+l_m = k, l_i >= 1 (a_j = A(j)/j nondecreasing); no Banach algebra theory is needed.
- large-spaces-2, Theorem 1': the hypothesis makes t -> ||x+th||^2 - s t^2 ||h||^2 convex, hence ||x+h||^2 >= ||x||^2 + 2j(h) + s||h||^2 for every j with j(x) = ||x||^2, ||j|| = ||x||.
- jacobi-simon-counterpart-2, Corollary 1 follows from Theorem 1; for Theorem 2(b) use the Verblunsky coefficients alpha_n = (-1)^n (n+2)^{-s} and Lukic 2016, Theorem 1.1, after rotation by pi.
