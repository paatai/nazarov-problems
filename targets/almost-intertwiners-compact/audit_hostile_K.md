Curated by Paata Ivanisvili

# Hostile audit of constructor_K_v1.md (N013: X U_1 - U_2 X compact)

**Verdict (31 December 2026, 05:26 PT): VALID WITH FIXES.** Theorem E (i)-(iv): statements and proofs are correct, no gap; one step ("exchange the roles and pass to adjoints") needs an explicit sentence for (iii), (iv) (F3). The paragraph "What this says" claims more than (iv) proves (F1, F2). The last paragraph is correct but not up to date with the sheet (F4). Frozen file: md5 cc5317954e42a2715d39ae3033e198da.

## Fixes with exact new wording

**F1 (needed; overstatement).** "by (iv) no list of tests that is fixed in advance can do this unless it is as long as a net of the sphere". (iv) speaks only about tests of the form ||X_N u||, ||X_N^* v|| on vectors that do not depend on Z. Tests of another kind, or with vectors that depend on Z, are not excluded: one vector u, the top singular vector of X_N, decides everything. *New:* "and by (iv) no list of tests of the form ||X_N u||, ||X_N^* v||, with vectors u, v that are chosen independently of K, can do this unless the number of vectors grows exponentially in N, like a net of the sphere."

**F2 (needed; comparison with Part D).** The tests of Part D are NOT fixed in advance: the test functions 1_I e live in L^2(M_A), L^2(M_B), that is, the vectors 1_I(U_1)Ae, 1_I(U_2)Be depend on K = BA^*. So (iv) and Part D are not directly comparable, and "it cannot be expected" does not follow from (iv). *Replace the last two sentences by:* "For commutators K = BA^* of rank r Part D of the sheet gives a criterion with tests on the vectors 1_I(U_1)Ae and 1_I(U_2)Be, I an arc, e in C^r. If U_1 and U_2 have N eigenvalues each, these are of the order of N^2 arcs, and for each arc r vectors e suffice if constants depending on r are allowed. These vectors depend on K, so (iv) does not exclude a criterion of this kind for infinite rank; it excludes criteria with vectors that depend on U_1, U_2 only. The direct extension of the tests of Part D to infinite rank is not sufficient, already for trace class (Part D, (v))."

**F3 (to be added; passage to adjoints).** The reduction is correct, also for (iii), (iv), but this has to be said. *Add after "||U_1K^*U_2||_1 = ||K||_1":* "If the construction below is carried out for (U_2, U_1) and gives systems e'_{N,j} in H_2, f'_{N,i} in H_1 and operators X'_N with matrices Z'_N, put e_{N,j} = f'_{N,j}, f_{N,i} = e'_{N,i}, Z_N = (Z'_N)^*, X_N = (X'_N)^*. Then ||Z_N|| = ||Z'_N||, sum(X'_NU_2-U_1X'_N) = U_1K_Z^*U_2, X solves XU_1-U_2X = K_Z if and only if X^* solves the equation for (U_2,U_1), with the same norm, and in (iv) S_N and S'_N change places. The adjoint of a partial isometry is a partial isometry. So (ii)-(iv) are symmetric."

**F4 (last paragraph).** Correct: rank <= 5 implies compact, compact is contained in "every bounded X", and (a), (b), (c) of Part C (i) are equivalent. But it holds for U_1 = U_2, and the sheet now has 3 in the place of 5. *New:* "Nothing new is needed. Let U_1 = U_2 = U be the multiplication by z on L^2(mu). By Part C, (i), of the sheet the averages of the past and of the future satisfy W_N^- - W_N^+ -> 0 (weak operator topology) for every bounded X, if mu has the property (c) stated there; if not, there is a counterexample with a commutator of rank at most 5, and even at most 3. So for compact commutators the condition on mu is again (c), as for commutators of rank at most 3. For two operators U_1, U_2 the same holds with the measure given there."

**F5 (cosmetic).** "if U_1, U_2 are singular and their spectra have a common accumulation point": the word "singular" plays no role; write "for example it never means this if the spectra of U_1 and U_2 have a common accumulation point, whether U_1, U_2 are singular or not".
**F6 (cosmetic, blocks).** Case 1: write "|mu_{N,j}-lambda|, |nu_{N,i}-lambda| < min(eps_N, 1/N)" and "arcs all of whose points have distance < eps_N from lambda". Case 2: add "here F^N is the same set for all N; only the E^N have to be pairwise disjoint, and the X_N have orthogonal ranges because {f_{N,i}} is orthonormal".
**F7 (cosmetic, (iv)).** Add "(maximum over the empty set = 0)" and "c depends on the lists". Separability is not used anywhere.

## What was attacked, and the result

| Point | Result |
|---|---|
| (i), only if | telescoping sum, negative powers, uniform approximation, f = 1 on E, 0 on F: correct |
| (i), if | half-open arcs, so sums of projections are exact; compactness of B_{jk} from the closures; norm <= 6 pi\|\|X\|\|/N for each of the three diagonals (also cyclically, N >= 4); K is a norm limit of compact operators: correct |
| sigma_ess, infinite multiplicity | lambda isolated in the spectrum and in sigma_ess is an eigenvalue of infinite multiplicity; Case 2 is exactly this; a point that is both is in Case 1 |
| choice of points, degenerate arcs | distinct points, each with a positive distance from all others, radius = one third of it; E^N, F^N closed and disjoint. F^N = {lambda} is allowed in (3), which needs only two disjoint closed sets, not arcs: correct |
| (1), (2) | rank X_N <= N, so trace norm <= N eps_N\|\|Z_N\|\| for each of the two terms: correct |
| (3) | Y = YP_{E^N} = Q_{F^N}Y, YU_1 = U_2Y, one function f: Y = 0. Correct |
| (iii), convergence, order of choices | eps_N depends on w_N, eps only, not on Z; sum <= eps. X = sum X_N strongly, norm = sup \|\|Z_N\|\|; Q_{F^N}K_ZP_{E^N} sees only the N-th term because the E^M are disjoint |
| "least norm" | attained by sum X_N, and \|\|Q_{F^N}XP_{E^N}\|\| <= \|\|X\|\| gives the lower bound: correct |
| (ii), (a) => (b) | P_{E^N} -> 0 strongly and C^* compact, so \|\|CP_{E^N}\|\| -> 0 while \|\|X_N\|\| = 1: correct |
| (ii), (b) => (a) | Lambda is compact with isolated points, so finite; sigma_ess(U_i) minus Lambda is closed; P_{L_k} = P_{{lambda_k}}; the rest has finite rank because a compact set without points of sigma_ess is covered by finitely many arcs with finite rank; X minus the compressed operator has finite rank; mixed blocks compact by (i); Y is exact: correct, also for m = 0 or empty sigma_ess |
| (iv), "for all N >= N_0" | min(t_N,w_N) bounded, w_N -> infinity gives t_N <= T for ALL large N; the case "some a is missed by S_N" forces S'_N to cover the sphere; cap measure (1-T'^{-2})^{N-1} (also checked numerically); 1-x <= e^{-x}: correct |
| converse in (iv) | (1+2/delta)^{2N} = 5^{2N} for delta = 1/2; factor 2: correct |
| adjoint relation | X^*U_2-U_1X^* = U_1K^*U_2: correct (also numerically) |

Not checked: the pages of Kasparov and of Higson-Roe, and the search behind "we have not found them in the literature". The references Lin-Sine and Badea agree with those on the sheet.
