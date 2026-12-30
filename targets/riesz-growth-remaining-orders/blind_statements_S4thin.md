Curated by Paata Ivanisvili

# N055: the last open statement for the blind reconstruction (S4-thin), 30 December 2026, 6:38 AM PT

All other statements that the answer to Question 10.4 needs have a finished blind reconstruction. What is left is one statement on non-integer orders. A complete proof of S4-thin (level 2 allowed) finishes the blind check of the fifth report (S1 of `n055_H5_blind_statements.md`) for the purpose of the question.

**Setting.** K(v) = v|v|^{-s-1} on R^d. A measure mu is *nice* if mu(B(x,r)) <= Lambda r^s for all balls. *Reflectionless*: the equation (LE) in the "Setting" of `n055_H5_level2.md`.

**S4-thin.** Let s > 5 be not an integer, s < d-1, m = floor(s). Let mu_j != 0 be nice reflectionless measures in R^d (the constants Lambda may depend on j), T_j -> infinity, C_0 >= 1, 0 < c_0 < 1, such that
(1) mu_j(B(x,r)) <= T_j^{C_0} r^s for all x and all r > 0;
(2) supp mu_j ∩ B(0,T_j^{c_0/4}) lies in the T_j^{-c_0}-neighbourhood of an affine plane of dimension m+1;
(3) sup_j ∫_{|y|>=1}|y|^{-s-1}dmu_j < infinity, and for every R the energies ∬_{B(0,R)^2}|x-y|^{1-s}dmu_j dmu_j are bounded in j.
Then mu_j does not converge weakly to c H^m|_P for any affine m-plane P and any c > 0.

**May be used without proof** (each has a finished blind reconstruction in this project):
- the statement S2 of `n055_H4_blind_statements.md` (no concentration of energy in thin clusters);
- the statement S2 of `n055_H5_blind_statements.md` (weighted energies do not concentrate; it is L1 = Theorem W in `n055_H5_level2.md`);
- L2 of `n055_H5_level2.md` (weak limits: convergence of the energies, zero field of the limit, growth of the limit);
- every theorem of the published papers of the repository on reflectionless measures, and your own finished reports.

**Level 2.** L3 to L6 of `n055_H5_level2.md` are the key lemmas of a known proof (statements only). You may use them as a guide or go another way. Say in the report which of them you prove, and mark every step that is only quoted.

**How the question follows from S4-thin** is described in Section 2.2 and 2.3 of `EX/integration/n055v3/CASE_TABLE.md` (not needed for the proof of S4-thin). You may read these two sections; please do not read Section 4 of that file and none of the constructor's texts.
