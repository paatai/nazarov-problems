Curated by Paata Ivanisvili

# Hostile audit 2 of n054_components_audit_version/constructor_B_components.md (N054; 0.2, 0.3, Theorems H3, H4, H6)

Started: 30 Dec 2026 21:11 PST.

**VERDICT:** Theorems H3 (a), (b), (d), H4 and H6 are VALID as stated. **One hypothesis is missing: H3 (c) is false for surfaces without ends** (counterexample in Step 10); with the clause "X has at least one end" it is VALID (Issue 1; one clause, the proof stays). All other issues are wording, credit, and one optional addition (the bounds R_c in H6 cannot be omitted). Text, my part: VALID WITH FIXES.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| 0.2: (0.1), (0.2), one Hermitian matrix for every N | VALID (Issue 5, cosmetic) |
| Theorem H3 (a), (b), (d), O connected (3.1, 3.2) | VALID |
| Theorem H3 (c) | **VALID WITH FIX (Issue 1): X must have at least one end; false without ends** |
| Theorem H3, O not connected (3.3) | VALID (the same clause in (c)) |
| Sentence after H3 (use of H3 in H2) | VALID WITH FIX (Issue 2, wording) |
| Theorem H4: 0.3, 4.1, 4.2, 4.3 | VALID |
| 4.4, the R_i cannot be omitted | VALID (Issue 4, cosmetic) |
| Theorem H6 (4.5) | VALID (Issue 3, wording for the component X_0; Issue 6, optional addition) |
| Sources | add two or three references (Issue 7) |

Answers to the questions of the task. (1) G_e contains the free disc for EVERY e for which the curve is defined. The first inequality in (0.2) is needed only if all kernels of level N are 0. The system is finite: one Hermitian matrix. (2) w_0 is bounded by (3.1), del is fixed, so the disc survives. (3) |w_0-b_{i,0}| <= del cannot happen for an embedding; in the limit d_i stays away from 0 for all i that are used. (4) (c) with w_0 = 0 is right if x_0 is an end, and wrong without ends; (d) is right. (5) Poles of h_i^m outside of y_i do no harm: |(L o t)_phi| <= C|L|^2|t_phi|/(1+|t|^2). (6) Correct, also for infinitely many components. (7) Correct. (8) Correct in all five points; c = 0 needs a word. (9) Done for (4.1), (4.2), (0.2), with exact answers (Step 9).

## 1. Log of the audit (appended step by step)

### Step 1. Text read; plan

md5 c9865cfa948e963976ec28ad6c018bfc: agrees. Read: 0.1 to 0.3, Sections 3, 4 completely; 1, 2, 5 only for the notation. Order: 0.2 and 3.1, 3.2 (H3); 3.3; 4.1, 4.2 (H4); 4.3, 4.4; 4.5 (H6); own numerical test of (4.1) and of the term for the free disc; second reading for missing hypotheses.
- 21:14: step 1 saved

### Step 2. 0.2 and 3.1, 3.2: Theorem H3, O connected

| Point | My derivation | Result |
|---|---|---|
| (0.1) | J(w) = sum J^{[k]}(w_0)(w-w_0)^k, orthogonal powers: pi sum k|J^{[k]}(w_0)|^2 del^{2k} | correct |
| is the first inequality in (0.2) needed? | if some sum zK+yK_{j,i} is not 0, the second inequality forces the first one (left side >= 0). If AA = {0} (all K are 0), the second one is empty and only the first one excludes solutions: B_del(w) = pi del^2 > 0 = ||K_1||^2 | needed only if all kernels K_n, K_{j,i} of the level N are 0 (for example AA = {0}); right to include it (Issue 5) |
| finite system | (0.2) for all J, z, y iff (||K_J||^2-B_del(J))+||KK||^2-2Re LS >= 0 for all J, z, y; B_del(J) is a Hermitian form in the coefficients of J with entries polynomial in w_0, conj(w_0), del | correct: one Hermitian matrix of order 2N+3m_N |
| 3.1, G_e contains B | t({|q_0| < e_0}) is open and contained in t(X) up to a null set; B meets it in an open null set, so not at all; so B lies in the closed complement, and as B is open in the inner domain, for EVERY e for which t is defined on |q_0| <= e | correct |
| 3.1, inequality | t(X_e) in G_e minus B up to null sets: int|J'|^2 over t(X_e) <= int_{G_e}-int_B; the rest as in [B], Proposition 6 | correct |
| cases (a), (b) | affine maps keep free discs; for 1/t: a free disc of S^2 contains a disc of C; t_jD_j = A_j^2 excludes t_j = 0, so no end is at oo | correct |
| case (c), w_0 = 0 | bounded and balanced: no end at oo, so Z = a/t+b by [B], Lemma 1; bounded iff |t| >= del a.e. iff {|w| < del} is free | correct IF x_0 IS AN END (this was my first reading; without ends (c) is false, see Step 10); the disc must be centred at 0, since t is normalized without constant term |
| case (d), no end | x_0 is a point of O, t has a simple pole there; every embedding is a Moebius image of one t in EMB; bounded iff some t omits a disc; w_0 is free here | correct |
| (3.1) | J = w^2: s_2 = 1, s_1 = 0, K_J = K_2; int_B|2w|^2 = 4pi(del^2|w_0|^2+del^4/2) | correct; this is why N >= 2 |
| limit N -> oo | del fixed, w_0^{(N)} bounded, so w_0^{(N)} -> w_0; B_del(J) is continuous in w_0; all conditions are closed; the disc has the fixed radius del, so it survives | correct |
| (3.2) | with ||g_J||^2 <= ||K_J||^2-B_del(J): int_{O_e} = int_{G_e}-||K_J||^2+||g_J||^2 <= int_{G_e}-int_B | correct, for every small e and every J |
| n+1_B <= 1 | w' in f(O) with n+1_B >= 2: two preimages, or one and w' in B; Delta in f(O) (and in B); f(O) minus Delta connected, contains oo; H small, Delta near 1 | correct. Points of B outside of f(O) do no harm: there n+1_B = 1 is not counted on the left, which only helps |
| end | f in EMB, B is disjoint from f(O); additional equations; w_0 = 0 stays 0 in (c) | correct |
**Theorem H3 for connected O: VALID, except (c) for surfaces without ends (Step 10).**

### Step 3. 3.3: O not connected

| Point | My derivation | Result |
|---|---|---|
| image disc | with c = w_0-b_{i,0}, |c| > del: 1/{|z-c| < del} is the disc with centre conj(c)/(|c|^2-del^2) and radius del/(|c|^2-del^2) | correct |
| |c| <= del? | cannot happen for a free disc: t is open near y_i, so t(y_i) has a neighbourhood in t(X) (up to a null set), and B, open and free, does not meet it; so |w_0-t(y_i)| > del strictly | correct: the condition "> del" is necessary and is imposed for all i <= N' |
| polynomial | int_{B^i}|J'|^2 = pi sum k|J^{[k]}(c_i)|^2r_i^{2k}, c_i, r_i^2 rational with denominators d_i, d_i^2 | correct |
| d_i in the limit | pi|b_{i,1}|^2del^2/d_i^2 <= ||K_1^i||^2 (first inequality, J(v) = v) and b_{i,1}^{(N)} -> b_{i,1} not 0 (6.4 of [B]) give a lower bound for d_i | correct; so oo is not in the closure of B^i and B^i converges |
| 6.5 | 1_{B^i}(v) = 1_B(w); B^i is bounded, so B^i in G_e for small e; int_{G_e minus H'}|p|^2+int_Delta|p|^2 <= int_{G_e}(n+1_{B^i})|p|^2 <= int_{G_e}|p|^2 | correct |
**Theorem H3 for general O: VALID, with the same exception.**
- 21:15: steps 2, 3 saved

### Step 4. 4.1: the conditions of Theorem H4 are necessary

| Point | My derivation | Result |
|---|---|---|
| normal form | h_i = L_i o t_i, L_i in SL(2,C), t_i = 1/q_i+O(q_i); ||t_i-S_1^i|| <= ||K_1^i|| by [B], Proposition 6 with J = w (s_0 = 0); finite combinations with norm <= ||K_1^i|| approximate g_i (scale them down) | correct; also if K_1^i = 0 (then g_i = 0) |
| spherical derivatives | |(L o t)_phi| = 2|t_phi|/(|alp t+bet|^2+|gam t+del|^2) <= C|L|^2|t_phi|/(1+|t|^2), since |L^{-1}| = |L| for determinant 1 | correct: <= C|L|^4|t_phi|^2 for the squares |
| poles of h_i^m outside of y_i | they do no harm: the formula above has no singularity where gam t+del = 0; off a neighbourhood of y_i |(h_i^m)_phi|^2 <= C|(t_i^m)_phi|^2, which converges in L^1, and a.e. convergence holds for a subsequence; so L^1 convergence (dominated convergence with a converging majorant) | correct |
| near y_i | k_i^m -> g_i uniformly with derivatives in the coordinate q_i; S_1^i+k_i^m has the pole 1/q_i; as maps into S^2 they converge in C^1 | correct |
| (0.3) for h_i^m | for given n finitely many i, l <= n; the sum over all i for h is <= int chi_l dA by (E2) on M (int_X = (1/2)int_M) | correct; the slack 1/n is needed and sufficient |
| balance | second coefficient of L o t: D/(gam t_j+del)^2-gam A^2/(gam t_j+del)^3; at y_i: alp/gam-gam^{-2}(q-(del/gam)q^2+...) | correct; zero conditions as in (0.4), including h_i(x_j) = oo |
**4.1: VALID.**

### Step 5. 4.2, 4.3: they are sufficient

| Point | My derivation | Result |
|---|---|---|
| L_i^n | compact set {det = 1, |L| <= R_i}; diagonal sequence over the countable set I | correct |
| weak => a.e. | [B1], 5.1, needs only values in a bounded set, bounded Dirichlet integrals, absolute continuity along the orbits: applied to arctan Re k, arctan Im k (derivatives <= those of k). Set B' where a limit is +-pi/2: Fatou along the orbit gives, for a subsequence depending on x, bounded oscillation on |s| <= l, so B' is invariant (the full sequence converges at a.e. point); near y_i the k_i^n are a normal family with k_i^n(y_i) = 0, so B' misses this neighbourhood; M_i connected: B' is null | correct |
| the a.e. limit is g_i | both have the weak limit as derivatives, so they differ by a constant, 0 at y_i | correct |
| lower semicontinuity | h_i^n -> h_i a.e., (h_i^n)_phi bounded in L^2(R^3) by (0.3), l = 1; chi_l(h_i^n)^{1/2}(h_i^n)_phi converges weakly; for fixed m: sum_{i<=m} <= liminf sum_{i<=n} (all terms >= 0, n >= max(m,l)) | correct |
| infinitely many components | m -> oo by monotone convergence, after n -> oo | correct |
| all Borel functions | the chi_l are dense in {chi >= 0 continuous} for the sup norm and the total sum for chi = 1 is <= 4pi; then outer regularity | correct |
| not constant | t_i = S_1^i+g_i has the pole at y_i; the bound |L_i| <= R_i keeps L_i invertible | correct: here the R_i are used |
| (0.4) in the limit | t_j, A_j, D_j are continuous for weak convergence in AA_i; for fixed j the inequality holds for all n >= j | correct |
| 4.3 | the maps u with coordinates in WW form a separable metric space (subset of L^0 x L^2 x L^2); defect of the Cauchy-Riemann equation and the bound for |int u dlam_i| pass to the limit ([B1], 5.2; bounded convergence); necessity: d_i(h_i) > 0, choose R_i with 1/R_i < d_i(h_i) | correct; the psi-derivatives are bounded by the phi-derivatives and the defect |
**Theorem H4: VALID.**
- 21:16: steps 4, 5 saved

### Step 6. 4.4: the example

M_1: X_1 = sphere without finitely many points (rational square, no poles of order 2), so AA_1 = {0} and every embedding is a Moebius map of the given one, with full area; M_2: X_2 = D, one end at 0, c^* = 0, so zeta is balanced. Two disjoint images are impossible, since M_2 needs positive area. h_2 = eta zeta+w_0 = L_2(1/zeta), L_2(w) = w_0+eta/w, |L_2| of the size eta^{-1/2} -> oo; area(h_2) = O(eta^2). For given n choose eta with sup_{l<=n}chi_l area(h_2) < 1/(2n), then (0.3), (0.4) hold with k_1 = 0, k_2 = 0 (S_1^2 = 1/zeta). So without R_2 the condition of H4 is satisfied for every n, but M has no embedding. **4.4: VALID.** "Exactly the statement that no component shrinks to a point" is right for the direction that is used.

### Step 7. 4.5: Theorem H6

| Point | My derivation | Result |
|---|---|---|
| (4.2) | total area: sum over ALL components of int|J(w_i)_phi|^2 off {|q_i| < e} is <= int_{G_e}|J'|^2 by injectivity on M; subtract as in [B], Proposition 6 | correct |
| other components | for c not c(i) w_i is bounded on X_c (t avoids a neighbourhood of b_{i,0}), J(w_i)-J_{e(c),0} is in AA_{e(c)}; LS_{i,c} = <J(w_i)-J_{e(c),0},KK_{i,c}> | correct; for c = 0, i >= 1: w_i(y_0) = 0, J_{0,0} = J(0) = 0 |
| (4.1) | Cauchy-Schwarz in the direct sum AA_i + sum AA_{e(c)}; one Hermitian matrix as in [B] | correct; tested numerically (Step 8) |
| (ii), normalization | the equation is homogeneous of degree 2 in (gam,del), so |gam|^2+|del|^2 = 1 is no loss and keeps (gam,del) away from 0 in the limit; every (gam,del) not 0 is the second row of a Moebius map | correct |
| bounds | (4.1), i = 0, J = w, one test number: b_{j,k} (k >= 1) and b_{j,0}-b_{e(c),0} are bounded independently of N; the constants b_{e(c),0} are NOT seen by (4.1), i = 0; (i) bounds them | correct |
| functions | Riesz in the Hilbert direct sum (also for infinitely many c); J(f) = Phi_J on every component of every O_c, since each contains a y_j | correct |
| f not constant on X_c | |b_{e(c),1}| >= 1/R_c is closed | correct |
| constant on one component of O_c | such components are left out in n(w) and in the choice of y_i; at the end n <= 1, (E1), (E2) hold, f is not constant on M_c, so f_phi is not 0 a.e. ([1], Lemma 1) and there is no such component | correct |
| |c_N| -> oo | (u_N/c_N+1)(T_j-b_{i,0}) = b_{i,1}/c_N -> 0 at all y_j in X_c, u_N bounded in AA_{e(c)}: f = b_{i,0} near all these y_j, so f is constant on X_c: excluded by (i) | correct; for c = 0 the constant is c_N = 0 (say it, Issue 2) |
| number of preimages | S^2 minus H = union of f(G) over the components G of all O_c with f not constant; [B], 6.5, word by word with (4.2) for w_i | correct: this gives disjoint images of different M_c |
| end | (E3) on each M_c; (ii) with b_{i,1} not 0 gives the balance of L o f | correct |
**Theorem H6: VALID.**
- 21:17: steps 6, 7 saved

### Step 8. Second reading: is every hypothesis stated?

| Place | Hypothesis that is used | Stated? |
|---|---|---|
| H3, H4, H6 | (S), (P), eps of finite variation, ends isolated, no jumps near the ends, (N_e) | yes, in 0.1, for all ends (also finitely many) |
| H3 | N >= 2 (for (3.1)) | yes, 0.2 |
| H3 | O connected, or (3.3) y_i in every component of O | yes |
| H3 (a) | x_0 is the end that is sent to oo | the use in H2 (1) needs a choice of x_0: "for one of the ends x_j in the place of x_0" – not said (Issue 2, wording) |
| H3 (c) | x_0 is an END: only then balance at x_0 forces the affine images of 1/t, hence w_0 = 0 | **no** (found with the test in Step 9): Step 10, Issue 1 |
| H3 (d) | x_0 is a point of O | yes |
| H4 | y_i exists in every X_i; the other components: 4.3 | yes |
| H6 | (i) for c >= 1 only; different b_{i,0}; b_{i,1} not 0; b_{i,1} not 0 also in the limit | yes; the last is proved |
| H4, H6 | bounds R independent of n, N | yes; needed (4.4; Step 9 shows how the size of R_1 enters) |
Quantifiers: "there is del > 0 such that for every N" is right (Remark after 3.3); del = 1/m, R_c in N are enough, so the criteria are countable conditions.
- 21:22: step 8 saved

### Step 9. Numerical tests (they decide nothing in the proofs; they test signs, constants and quantifiers)

"Quotient" = largest value of |LS|^2/(right side) over all J, z, y of level N, so the system holds iff it is <= 1. N = 1, 2, ...

| Test (code) | Exact answer | Computed |
|---|---|---|
| (4.1), (4.2) for given maps, two discs, t_0 = 1/z+z/2 (omits an ellipse), t_1 = c+r(w+0.3w^2) (two_components.py), N = 1..10 | images disjoint: <= 1; overlap: > 1 from some N on | c = 0.8, r = 0.3: -> 0.549; c = 0, r = 0.38: -> 0.561 (disjoint); c = 1.2, r = 0.3 (overlap): 0.34, 0.58, 1.006, 1.49, 2.67, ..., 8.09; the same for i = 1 |
| (0.2) for given maps (two_components.py) | disc free: <= 1 | free: -> 0.755; not free (w_0 = 0.9, del = 0.45): 1.005 at N = 6, 1.295 at N = 10 |
| (0.2), system solved, no ends (Theorem H3 (d)): X = {|z-10| > 1}, x_0 = oo, del = 0.3 (free_disc_exterior.py); minimum over the b_k of the quotient, N = 1..5 | solvable for all N iff |w_0-10| <= 2-2del = 1.4 (Pick's inequality for 1/(t-w_0)) | |w_0-10| = 1.1: 0.09, 0.31, 0.46, 0.50, 0.52; 1.3: 0.09, 0.40, 0.70, 0.77, 0.78; 1.5: 0.09, 0.50, 1.05, 1.30, 1.40; 1.8: 0.09, 0.68, 2.0, 3.4, 5.0 |
| (4.1), i = 0, 1, two discs with one end each, exact maps: t_0 = 1/z, t_1 = p, p/(1-p)^2 = 0.1 w/(1-w)^2, c_1^* = 1.8 (5.1 of the text; no_bound_R.py, last line) | the images fill the sphere up to a slit, so (4.1) holds with largest quotient exactly 1 (no reserve: any wrong constant or sign would be seen) | N = 1, 2, 3, 4, 6, 8, 10: 0.9901, 1.0000, 1.0000, 1.0000, 1.0000, 1.0000, 1.0000 |
| (G_N^M) solved for two discs, y_0 at oo, y_1 balanced with c = c_1^*, |b_{1,1}| >= 1/20 (two_discs_solve.py): smallest quotient found, N = 1..5 (local optimization, so only an upper bound for the minimum) | y_0 at oo makes X_1 bounded, so by 5.1 of the text: no solution for all N if |c| >= 2; solvable for c = 1.8 (exact map above) | c = 3: 0.0025, 0.048, 0.56, 6.4, 81; c = 2.2: 0.0025, 0.027, 0.17, 0.65, 3.6; c = 1.8: at most 0.0025, 0.019, 0.084, 0.24, 0.44 |
| (4.1) without (i): b_{1,1} = beta -> 0, c = 2.2 and 3 (no_bound_R.py) | solvable for every N although there is no embedding (Issue 6) | c = 3, N = 5, beta = 1/20, 1/80, 1/320, 1/1280: 90, 5.6, 0.35, 0.022 |
The third test shows the border between 1.3 and 1.5, as it must be. The same program with w_0 = 0 gives 0.09, 18, 2.4e3, ... although X has the bounded embedding 1/(z-10): see Step 10.
- 21:23: step 9 (first part) saved

### Step 10. Theorem H3 (c) is false as stated if X has no end (one clause is missing)

0.2 allows surfaces without ends (x_0 = any point of O with any coordinate q_0), and H3 is stated for "finitely or countably many ends"; (c) has no restriction. For X without ends the conditions t_jD_j = A_j^2 are empty, and (c) would say: X has a bounded embedding iff for some del all systems with w_0 = 0 are solvable, that is (by the proof), iff some t in EMB omits a neighbourhood of 0.
*Counterexample.* Let O = X be a disc, |zeta| < 1, without ends, x_0: zeta = 0, q_0 = zeta+c zeta^2 with |c| >= 2 (near 0). Every t in EMB is t = 1/q_0+O(q_0) = 1/zeta-c+O(zeta). If t omits |w-w_0| < del, then F = 1/(t-w_0) = zeta+(c+w_0)zeta^2+... is univalent in the disc and |F| <= 1/del, so |c+w_0| <= 2(1-del) (Pick). So w_0 = 0 is impossible, although zeta is a bounded embedding. [In the test of Step 9: X = {|z-10| > 1}, q_0 = 1/z, c = -10.]
*Where the proof uses the end.* 3.1 (c) needs (b): "balanced at x_0" gives Z = a/t+b. This is right if and only if x_0 is an end; without ends Z = L o t with any Moebius map L, and the pole of L is the free number w_0: this is (d). *For X with at least one end (c) and its proof are correct* (also for exactly one end, m_N = 0).
*Consequence elsewhere:* only the sentence after H3 (use of H2 (2)): for components without ends (d) has to be used, not (c). H4 and H6 are not affected: there the condition gam del = 0 is required only "if y_i is an end", "if y_0 is an end".
- 21:25: step 10 saved (missing clause in H3 (c)); the row H3 (c) in step 8 and the remark in step 9 are corrected

## 2. Issues with replacement texts

**Issue 1 (to be fixed; H3 (c)): the hypothesis "X has at least one end" is missing.** See Step 10. Replace (c) by:

> *(c) Let X have at least one end (so x_0 is an end). X has a bounded balanced embedding if and only if there is del > 0 such that for every N (G_N^del) has a solution with t_jD_j = A_j^2 for j <= m_N and w_0 = 0.*
> *(d) If X has no end: X has a bounded embedding if and only if there is del > 0 such that for every N (G_N^del) has a solution (with any w_0).* [Here w_0 = 0 would be too much: the place of the free disc depends on the constant term of 1/q_0, that is, on the choice of the coordinate. Example: X = {|zeta| < 1}, q_0 = zeta+c zeta^2, |c| >= 2: if t in EMB omits |w-w_0| < del, then |c+w_0| <= 2(1-del) by Pick's inequality, so w_0 is not 0, but zeta is a bounded embedding.]

In 3.1 replace "(c) 1/t is bounded iff for some del the disc {|w| < del} is free for t." by:

> (c) As x_0 is an end, by (b) every bounded balanced embedding is an affine image of 1/t, t in EMB; 1/t is bounded iff for some del the disc {|w| < del} is free for t.

**Issue 2 (wording; the sentence after H3).** Replace "So for a.e. open surfaces with at most one component with infinitely many ends, H2 and H3 together are a criterion that uses only finite systems of polynomial inequalities, one component at a time." by:

> *So for a.e. open surfaces with at most one component with infinitely many ends, H2 and H3 together are a criterion that uses only finite systems of polynomial inequalities, one component at a time:* condition (1) of H2 holds for M_i iff (a) holds with one of the ends of M_i in the place of x_0, or (b) holds, or, if M_i has no end, (d) holds; condition (2) is (c), or (d) if M_i has no end; and only del = 1/m, m = 1, 2, ..., have to be tried.

**Issue 3 (wording; 4.5): the component X_0 in the inequalities with i >= 1.** For c = 0, c not c(i), the formula c_N = b_{i,1}/(b_{e(c),0}-b_{i,0}) has no meaning, since y_0 is the pole. After the display that defines LS_{i,c} add:

> (For c = 0 we have e(0) = 0, T_0 has a pole and w_i vanishes at y_0; so J_{0,0} = J(0) = 0.)

and replace "and c_N = b_{i,1}/(b_{e(c),0}-b_{i,0}) (numbers for N)." by:

> and c_N = b_{i,1}/(b_{e(c),0}-b_{i,0}) if c >= 1 (numbers for N), c_N = 0 if c = 0; so the following case can occur only for c >= 1.

**Issue 4 (cosmetic; 4.4).** After "h_2 = eta zeta+w_0 with a small number eta > 0." add:

> Here k_1 = 0 (AA_1 = {0}, y_1 is a disc point), k_2 = 0 (S_1^2 = 1/zeta), and L_2(w) = (w_0w+eta)/w, divided by (-eta)^{1/2}; so (0.4) holds with 0 on the left side.

**Issue 5 (cosmetic; 0.2).** The first inequality in (0.2) follows from the second one if one of the functions K_n, K_{j,i} of the level N is not 0. [If K_J is not 0, take z_n = conj(s_n); if K_J = 0, take any combination that is not 0.] So it is needed only if all of them are 0 (then it says that there is no solution). One may add: "(the first inequality is needed only if all K_n, K_{j,i} of the level N are 0)".
- 21:25: section 2, issues 1 to 5 saved

**Issue 6 (optional addition; 4.5): the numbers R_c in H6 cannot be omitted either.** The text says this only for H4. Proof (checked numerically with no_bound_R.py): let M_0, M_1 be the surfaces of H5 (a) with X_i = D, one end each and |c_0^*|, |c_1^*| >= 2; M has no balanced embedding. For given N take gam = 0, del = 1, T_0 = jet of 1/zeta+const at y_0, T_1 = jet of beta p at y_1, p(omega) = omega/(1-c_1^*omega) = omega+c_1^*omega^2+... (so b_{1,2} = 0 in the coordinate q_1, and (ii) holds). i = 0: J(t_0) has no regular part except the constant, and the coefficients of J(beta p) of order >= 1 are O(beta); i = 1: w_1 = 1/omega-c_1^* on X_1, so J(w_1) has no regular part except the constant, and on X_0 w_1 = beta/t_0 = O(beta) as a jet. For fixed N ||K_J^i||^2 >= const(N) > 0 for normalized J, so (4.1) holds for small beta. So every (G_N^M) without (i) is solvable. Replacement for the last sentence of Theorem H6: "This contains no assumption on the number of the ends; the numbers R_c cannot be omitted; it is needed only if ...".

**Issue 7 (credit; Section 6, Sources).** The idea of (0.2) – subtract the area of a free disc in the area theorem – is classical for the disc (bounded univalent functions). Add:

> A free disc means, after a Moebius map, a bounded function. For X = D without ends inequalities of the type (0.2) are classical: Nehari, Trans. Amer. Math. Soc. 75 (1953), 256-286 (bounded univalent functions); Bazilevich, Math. USSR Sb. 13 (1971), 626 ff., gives a necessary and sufficient condition for univalent functions with |f| < 1 by the same idea (the area of the free disc is subtracted in the area theorem). For systems of functions with disjoint images also: Lebedev, Trudy Mat. Inst. Steklov 60 (1961), 211-231.
- 21:27: issues 6, 7 saved; steps 2, 3, 6 corrected

## 3. The points that decide the validity (own derivations)

**A. Why (0.2) with a FIXED del is enough (H3).** Let f = S_1+g_1, J(f) = S_J+s_0+g_J on O, g_J in AA. Stokes on O_e = O\{|q_0| < e} and on G_e, together with "S_J is orthogonal to AA" (for the disc: S_J = sum s_n zeta^{-n}, K_J = sum conj(s_n)zeta^n, ||K_J||^2 = pi sum n|s_n|^2), gives the *identity*
 int_{O_e}|J(f)'|^2 = int_{G_e}|J'|^2-||K_J||^2+||g_J||^2,
for embeddings and for the limit function alike. So "||g_J||^2 <= ||K_J||^2-int_B|J'|^2 for all J" gives int_{G_e}(n+1_B)|J'|^2 <= int_{G_e}|J'|^2 for all J, n = number of preimages (the points of O_e that are mapped to the outside of G_e only help). Polynomials J' separate f(O) minus a disc from its complement (Runge), so n+1_B <= 1 on f(O): injectivity AND the free disc come from one inequality. For the limit one needs only that B does not move to oo or shrink: del is fixed, and J = w^2 gives |w_0| <= ||K_2||/(2 pi^{1/2}del) by the mean value property. With del = del(N) -> 0 the term disappears; so the order "one del for all N" cannot be changed.

**B. Where H3 needs an end.** For an end x_0 balance removes the translation from the normal form (Z = a/t+b), so the free disc of t has to be at 0; without an end the translation is free. This is the difference between (c) and (d), and (c) is false without ends (Step 10, Issue 1).

**C. H4: what can be lost in the limit.** The pair (t_i, L_i): t_i stays in a weakly compact set and keeps its pole, so t_i cannot become constant; the area inequality is lower semicontinuous, also for the sum over infinitely many components (first n -> oo for a finite part of the sum, then the part grows). The only possible loss is L_i -> oo, that is, h_i -> a point; the R_i exclude exactly this. (0.3) for the limit is (E2) on all of M, and this contains both "h_i is an embedding" and "the images are disjoint".

**D. H6: which constants does (4.1) not see?** On X_c, c >= 1, w_i is in const+AA_{e(c)}; the norm does not see the constant. For i = 0 the constant is b_{e(c),0}: bounded only by (i). For i >= 1 it is c_N = b_{i,1}/(b_{e(c),0}-b_{i,0}); it is unbounded only if b_{e(c),0}-b_{i,0} -> 0, that is, if f takes the same value at y_i and y_{e(c)}. Then (u_N+c_N)(T_j-b_{i,0}) = b_{i,1} with bounded u_N forces f = b_{i,0} at all y_j of X_c with all derivatives, so f is constant on X_c, against |b_{e(c),1}| >= 1/R_c. So the case "same value on two components" is excluded *before* the number of preimages is counted, and the count n <= 1 is then the same Runge argument on S^2 with the sum over all components. If only one component G of O_c has f constant on G, nothing breaks: y_i in G is not used, and after n <= 1 (E1), (E2) on the connected M_c exclude such a G.
- 21:28: section 3 saved

## 4. Two paragraphs

**(1) Does it answer the question of the sheet?** The open point is "which surfaces with several components have embeddings with disjoint images" (with the balance at the ends). My part of the text gives: for one connected a.e. open component, a criterion by finite systems of polynomial inequalities for "balanced embedding with a free disc" and "bounded balanced embedding" (H3, with Issue 1); together with H2 (not checked by me) this answers the question for a.e. open surfaces with at most one component with infinitely many ends. For a.e. open surfaces with any numbers of ends H6 is a criterion by polynomial systems for all components together, with the bounds R_c, which are really needed (Issue 6). For all other surfaces H4 is a criterion with explicit integrals and the bounds R_i. H4 and H6 are "for every n (N) there are numbers with ..." criteria: they are correct and explicit, but not a geometric condition on the surface. Still open, as the text says: a criterion without the bounds, or component by component, for surfaces that are not a.e. open; a simpler condition for several components with infinitely many ends; ends that are not isolated.

**(2) Novelty and credit (short search, not exhaustive).** For discs the subject is classical: inequalities of Grunsky's type for functions with disjoint images (Lebedev 1961, Alenitsyn, Aharonov 1969, Hummel 1972, Wlodarczyk 1980), and for one free disc the bounded univalent functions (Nehari 1953; Bazilevich 1971 with a necessary and sufficient area condition, the same idea as (0.2)). Newer: Radnell-Schippers-Staubach (Conform. Geom. Dyn. 23, 2019) and Shirazi (ibid. 24, 2020) study Grunsky operators for several discs with disjoint images in the sphere or in a compact surface; there discs are mapped INTO a surface, not surfaces into the sphere. I found no source for the form used here: components that are arbitrary Riemann surfaces (any connectivity, any genus as input), the equations of balance at the ends, and the passage to all N with a free disc or with the bounds R_c. The methods (area theorem, Riesz, Runge, compactness) are standard. The sentence of the text "I do not claim that H2 to H4 and H6 are new for finitely many plane domains" is right and should stay; add Issue 7.

## 5. Not checked

Sections 1, 2, 5 (H1, H2, H5) – used only: the statement of H5 (a) as the exact answer in a numerical test and in Issue 6. 0.1 only as the list of hypotheses. [B] Sections 1 to 4, 6: checked in an earlier audit by me; [1], [2], [B1], [B2], [A], [A2]: used as quoted ([B1], 5.1, 5.2, 5.4 were read again for 4.2). The numbers in "Numerical check of H3" of the text were not recomputed; my own test (Step 9) is independent of them.
- 21:28: sections 4, 5 saved
- 21:35: step 9 completed (exact maps with quotient 1; systems for two discs)
- 21:36: second reading finished; report complete
