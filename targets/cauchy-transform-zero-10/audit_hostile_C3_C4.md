Curated by Paata Ivanisvili

# Hostile audit of n054_C4_audit_version/ (N054): constructor_C4_point_charges.md (Theorem C4) and constructor_C1_addendum.md (Theorem C3)

Started: 30 Dec 2026 16:29 PST.

## 0. Verdicts

**Result: Theorem C4 is correct; I checked every line and found no gap, no wrong constant and no counterexample. One remark outside of the proof (C4, Remark (4), positive charges) is misleading and has to be changed; I give an explicit example. Theorem C3 is correct after a small change of the definition of "balanced" for surfaces that are not connected.**

| Statement | Verdict |
|---|---|
| C4, Section 1: order of the constants, (1.1), (1.2) for all pairs | VALID |
| C4, Lemma 1 and part (ii) (no infinite branch: m = 0) | VALID |
| C4, 3.1: pairing, (3.1), (3.2); Lemma 2, (3.3), all four cases | VALID |
| C4, 3.2, 3.3 and part (i) (infinite branch: all charges different from 0) | VALID |
| C4, Section 4: EQ analytic, T -> X(T) continuous, completeness | VALID |
| **Theorem C4** (also for bounded real isolated points, real charges) | **VALID** |
| C4, Remarks (1), (2), (3), (5) | VALID |
| C4, Remark (4) (positive charges) | VALID WITH FIXES (Fix 1): the conditional statement is right, "There is no such theorem for them" is not justified; x_j = tanh(ju), m_j = 1/cosh(ju) are infinitely many positive charges in equilibrium |
| **Theorem C3**: BAL is analytic (upper bound) | **VALID WITH FIXES** (Fix 2: definition of balanced; two references) |
| Theorem C3: lower bound (BAL is not Borel, reduction) | VALID (it is Theorem C1) |
| Addendum, Section 2 (point charges) | VALID WITH FIXES (Fix 1, Fix 3) |
| Addendum, Section 3 (paragraph for the sheet, label) | VALID WITH FIXES (Fix 4: one sentence says more than is proved; "complex" is missing; one unnecessary condition) |

*Points of the attack list:* constants, (1.1), (1.2): Step 1. Lemma 1: Step 2. 3.1, (3.2), (3.3): Step 3. 3.2, 3.3, Section 4: Step 4. Tests: Step 5. Remarks: Step 6. C3: Step 7. Rest of the addendum: Step 8. *Programs:* n054_C4_audit_hostile_code/ (three files).

## 1. Log of the audit (appended step by step)

### Step 1. Read; Sections 0 and 1 of C4

md5 of both texts agree with the task (337037921e02..., 9753884d1cb8...).
*Order of the constants:* o: d_o = 1, R_o = eps_o. For c in the order of the enumeration: mu_c [R_u of ALL earlier nodes, so of the parent and of the elder siblings] -> rho_c = eps_c mu_c^2 -> d_c = eps_c rho_c^2 -> R_c = eps_c d_c^2 -> a_c = w_v+rho_c, z_c, w_c. No circle; no number depends on the tree. Correct.

| Claim | My derivation | Result |
|---|---|---|
| sum of eps over the proper descendants of u_i | they have indices > i, so <= kap sum_{j>i}2^{-j} = eps_{u_i} | correct |
| (1.1) | a_u-a_v = sum over the path of (d+R+rho), first term d_v, R_v <= eps_v d_v, rho_c <= eps_c R_v^2, d_c <= eps_c rho_c^2: total <= d_v(1+3 eps_v), at every depth | correct |
| (1.2) | c elder than c': rho_{c'} <= eps_{c'}R_c^2 <= eps_{c'}rho_c; so |x-y| >= rho_c-rho_{c'}-2d_{c'} >= rho_c/2 | correct for all pairs of siblings |
| all points different and isolated | a_v, z_v: distance >= min(d_v,R_v) from P_v, >= rho_v/2 from the siblings, >= R of the parent from its pair, and so on up to the root (finitely many steps) | correct |
| X_T in [0,2] | (1.1) for v = o | correct |
| finite case, (0.1) | for isolated points and m in l^1 the sums converge absolutely and are equal to the limit | correct |
**Sections 0, 1: VALID.**
- 16:32: step 1 saved

### Step 2. Section 2 of C4: Lemma 1 and part (ii)

| Point | My derivation | Result |
|---|---|---|
| induction | "the Lemma for v" = for ALL E, e, m with (2.1). If it fails for v, it fails for a child, and so on: an infinite branch. This works for nodes with infinitely many children and for trees of any rank | correct |
| bound of E_c on X_c | E: 1; a_v: bet and alp in the right places, |m_{a_v}|/|x-a_v| <= alp; |m_{z_v}|/|x-z_v| <= bet d_v/R_v; siblings: 2M_{c'}/max(rho_c,rho_{c'}) <= 2M_{c'}/rho_c | correct |
| summation over infinitely many children | 4d_c = 4 eps_c^3 mu_c^4 <= eps_c R_v^3; 8d_c = 8 eps_c rho_c^2 <= eps_c rho_c; sum eps_c <= kap; M is finite because m is in l^1, so "kap M" can be moved to the left side | correct |
| equation at z_v, at a_v | alp <= 1+M/R_v; bet <= 1+M/d_v | correct |
| s <= 3+4kap s | M/R_v+M/d_v <= 2kap(R_v+R_v^2/d_v)s <= 4kap s; s <= 3/(1-4kap) = 3.02 | correct |
| result | ||m|| <= d_v(s-1)+2kap R_v^2 s <= 2.1 d_v (better than the claim 4d_v) | correct |
| case e = 0 | |E| <= e' for every e' > 0, so ||m|| <= 4d_v e' -> 0 | correct |
| (ii) | v = o, E = 0 | correct |
*Remark.* (ii) says more than needed: charges that are 0 at some points of X_T are excluded, too. So the set of the sequences X for which the equations at ALL points of X have a solution m != 0 in l^1 (zeros allowed) is not Borel either; the condition "all m_j != 0" is not the source of the complexity.
**Section 2, hence (ii): VALID.**
- 16:32: step 2 saved

### Step 3. Section 3.1 of C4 and Lemma 2 (all cases)

| Point | My derivation | Result |
|---|---|---|
| the pairing | every point of X_T except a_0 is in exactly one pair; pi(x) is a_k, a_{k+1} or z_v, never x or x*; the chain x, pi(x), ... reaches a_0 after finitely many steps | correct |
| (3.1) | the equation at x*, solved for m_x | correct |
| (3.2) | a_{k+1}: th = 0; z_k: 1/(1+r/d_k), |th| <= r_{k+1}/d_k <= 2 eps_{v_k}d_k; z_c: 0; a_c (child of v_k): <= 2d_c/max(rho_c,rho_{k+1}); children off the branch: R_v/(R_v+rho_c(+d_c)), |th| <= 2rho_c/R_v <= 2 eps_c R_v | correct |
| sum of eps' along a chain | every eps_u occurs at most three times: <= 3kap | correct |
| e_{k-1} <= eps_{v_k}e_k | e_{k-1} = g(a_k)/r_k = e_k d_k/r_k, d_k = eps_{v_k}rho_k^2 <= eps_{v_k}R_{k-1} | correct |
| the four sums of g | g(P_c) <= 3g(z_c) (geometric series over the depth); g(P_c) <= 6 eps_c rho_c g(a_{k+1}); g(P_{v_k}) <= 2g(a_k); without a_k: <= 4g(a_{k+1}) | correct, uniform in the depth |
| O_k <= 4e_{k-1} | the terms: 4e_{k-2}, e_{k-1}, r_k/R_{k-1} <= 2 times e_{k-1}, 12 sum eps_c r_k e_{k-1}; for k = 0 read e_{-1} = 0 | correct |
| (3.3), x = a_{k+1}, z_k | 4 eps_{v_k}+sum eps_c+eps_{v_{k+1}} | <= 5 eps', correct |
| (3.3), child c of v_k | E_c >= (R_k/max)e_k >= e_k/eps_{v_k}, because max <= eps_{v_k}R_k^2 in both orders of c and v_{k+1}; for the siblings c' one needs max(rho_{c'},rho_{k+1}) max(rho_c,rho_{c'}) >= rho_{c'} max(rho_c,rho_{k+1}): true in all orders of the three numbers | <= 6 eps', correct |
| (3.3), child c of v off the branch | a_v: eps_v d_v; siblings; P_c; outside of P_v: <= 3E_v (induction on the distance to the branch), E_v/E_c = R_v/d_v = eps_v d_v | <= 5 eps', correct |
| rho_c >> rho_{k+1} and rho_c << rho_{k+1} | |a_c-a_{k+1}| is >= max/2 in both cases, and only this is used | no problem |
**3.1, Lemma 2: VALID.**
- 16:36: step 3 saved

### Step 4. Sections 3.2, 3.3, 4 of C4

| Point | My derivation | Result |
|---|---|---|
| form of the equations | dividing (3.1) by sig(x)g(x): 1+t_x = (1+th_x)(1+t_{pi(x)})+S_x(t), |S_x| <= 7 eps'_x(1+||t||); so J_x = th_x(1+t_{pi(x)})+S_x; q_x is real, so sig = +-1 | correct |
| telescoping | Psi(t)_x-Psi(t)_{pi(x)} = J_x(t), Psi(t)_{a_0} = 0; so t = Psi(t) is equivalent to all equations at the points x*, x in X | correct |
| contraction in l^oo(X) | 9 times 3kap = 0.027; ||t|| <= 0.027/0.973 < 0.03 | correct |
| which equations hold | x -> x* is a bijection of X, so all points except a_0 | correct |
| absolute convergence of the double sum | sum over y of |m_y|/|x*-y| <= 6g(x)/del_x [three parts: x, pi(x), rest]; g^2/del: <= 2 eps_{v_k}g(a_k)^2, <= 4 eps_c, <= eps_c; the terms with a_0: |y-a_0| >= 1 | correct |
| equation at a_0 | antisymmetry; only m_{a_0} f(a_0) is left, m_{a_0} = 1 | correct |
| EQ is analytic | right-continuity in r (dominated by |m_l|/r), so rational r suffice; projection of a Borel set along the Polish space l^1 | correct |
| reduction | T' is infinite, X(T) is an infinite sequence; the j-th point depends on finitely many nodes; continuous; T' has an infinite branch iff T has one | correct |
| real isolated bounded points, real charges | the same reduction; these sets are analytic, too | correct |
**3.2, 3.3, Section 4: VALID. So Theorem C4 is VALID.**

### Step 5. Tests of C4 with the EXACT numbers of Section 1 (own programs)

*lemma2_all_cases.py* (trees with 121 nodes, about 240 points, three branches with children elder and younger than v_{k+1}; differences x-y computed along the paths, 80 digits): (1.1), (1.2) hold for all pairs. (3.2): |th|/eps' <= 0.89 (bound 2). (3.3): left side/(eps' g) <= 8e-4 (bound 7) in all cases. sum g = 1.001. ||t|| = 5.0e-4. All equations hold up to 2e-81 (relative), and the equation at a_0, which was not imposed, up to 6e-82. Lemma 1 for random fields on 40 nodes: ||m||/(4 d_v sup|outer field|) <= 0.5 for every v. The same programs with kap = 1/50 instead of 1/1000 (85 nodes): (3.3) <= 0.018, ||t|| = 0.0099, all equations hold; so there is a lot of room in the constants.
*exact_elimination.py* (plain elimination, no use of g and pi): 5 nodes with 42762 digits and 6 nodes with 341499 digits: the full tree gives an invertible matrix, ||m|| = 0.73 d_o for a random field; with the branch cut at its last point a_K the kernel vector agrees with sig g up to 5.0e-4, and the equation at a_0 holds in all digits.
- 16:37: steps 4, 5 saved

### Step 6. Section 5 of C4 (remarks)

(1), (2), (3), (5): correct [(3): for three points the kernel is (1/(x_2-x_3), 1/(x_3-x_1), 1/(x_1-x_2)), no zero entry].
**(4), positive charges.** The second half is correct: if sum m_jm_l|x_j|/|x_j-x_l| < oo, then (sum m_j)^2 = sum m_j^2, so there is only one charge. But the first half, "There is no such theorem for them", does not follow and is misleading: without this summability there are infinite equilibrium sets of POSITIVE charges.
*Explicit example (found in this audit; one line of proof).* For any u > 0 let x_j = tanh(ju), m_j = 1/cosh(ju), j in Z. The points are real, bounded, isolated; m_j > 0, sum m_j < oo. Since 1/(tanh a-tanh b) = cosh a cosh b/sinh(a-b),
 sum_{l != j} m_l/(x_j-x_l) = cosh(ju) sum_{l != j} 1/sinh((j-l)u) = 0 for every j,
with absolute convergence. (Here sum_j m_j sum_l m_l/|x_j-x_l| = oo and (sum m_j)^2 > sum m_j^2; for u = log 2: 20.54 > 2.89.) This agrees with item (H)(a) of the sheet: every infinite summable sequence of positive numbers is the sequence of the masses of a purely atomic positive solution.
So "which sets of positions carry positive charges in equilibrium?" is a real question, and the text does not decide whether these sets form a Borel set.
**Remark (4): VALID WITH FIXES (Fix 1 below). The same words occur in constructor_C1_addendum.md, Section 2.**
- 16:37: step 6 saved

### Step 7. Theorem C3 (constructor_C1_addendum.md, Section 1)

Read for this step: [2], Lemmas 11 to 13, 3.1 to 3.5; [1], 2.2 to 2.4, 3.4, 3.7, 3.8, Lemma 7, 3.11 to 3.13.

| Point | My derivation | Result |
|---|---|---|
| (a) U, SOL Borel | nu -> |nu|(G), nu -> Cc nu in L^1_loc, (nu,x,r) -> C_r nu(x) are Borel, right-continuity in r, Kechris 17.25 for |nu| | correct |
| nu(C) != 0 | L = 1/(z-a): nu_1 = L_*nu-nu(C)del_0; Borel in nu (a is chosen from a countable partition); same surface and sign by [2], Lemma 11; so BAL is the preimage of its part in {nu(C) = 0} under a Borel map | correct |
| elementary measures | code them by the arcs (C^1 embeddings of [0,1]), the atoms, the polynomials: a Borel set in a Polish space; F_sig off the arcs and |sig|, norms are Borel in the code; critical trajectories are finitely many, so the flows exist a.e. for all times; they depend continuously on (code, theta) away from the arcs, as in 9.2 | correct (coding should be said in half a sentence) |
| the relation "a is an approximation of nu" | K_n compact, increasing, K_n in the arcs of sig_{n'} for n' >= n, |nu|(C minus (K_n and x_1,...,x_{J_n})) <= 2^{-n}, ||sig_n-nu|| <= 2^{-n}, (x_j) lists all atoms of nu [sum |nu({x_j})|^2 = (nu x conj nu)(diagonal)]: Borel conditions. Nothing else is used of nu_n in [2], 3.1 to 3.5 | correct |
| (b) convergence of the WHOLE sequence for all theta outside of a countable set | this is proved in [1], 3.13, and [2], 3.3: |Y_{th} n Y_{th'}| = 0 for th != th' and ANY choice of the subsequences ([1], 3.7), so only countably many theta are bad for some subsequence; for the others every subsequence has a further one that converges, and the limit is unique ([1], 3.11; [2], 3.5) | correct; quote these two places instead of the sketch |
| (c), "only if" | nu in BAL: every approximation works, nu' = the measure of Z' | correct |
| (c), "if" | for a.e. theta the limits ARE the flows of the surface of e^{i theta}nu, by (b). But "the embedding is balanced iff nu' is in SOL" uses [2], 5(a), which needs (N_e) for Z'; this is known only for connected M ([2], 5.1) | small gap for surfaces that are not connected: Fix 2 |
| the conditions are Borel | Z', D in L^0(C x {1,-1}); composition with measure preserving maps does not depend on versions; (E1) as an integral equation in C (a.e. orbit avoids oo); (E2) for h = 1_Q, Q finite unions of dyadic squares, is enough (monotone limits, outer regularity); (E3): a measure without atoms; Z'(M) = {density of the image measure > 0} | correct |
| quantifiers | "there are Z', D, nu'": projection; "for a.e. theta": |A_{(nu,a)}| > r for all rational r < 2pi, analytic by Kondo-Tugue; "there is an approximation": projection. The approximation is chosen BEFORE theta, as needed | correct |
| (d) | norm continuous, values in one ball; C1 (i), (ii) for all theta outside of Th(nu_T) | correct |
**Theorem C3: VALID WITH FIXES (Fix 2); the lower bound (BAL is not Borel) needs no fix.**
- 16:42: step 7 saved

### Step 8. The rest of constructor_C1_addendum.md (Sections 2 and 3)

| Sentence | My check | Result |
|---|---|---|
| numerical test, 6 nodes | program run again: 48907 digits, max|sig m/g-1| = 5.0e-4, equation at a_0 up to 7e-48912 | correct |
| closure of the atoms countable: all embeddings are Moebius maps after the given one | f is injective and holomorphic outside of the closure K ([2], 5(d)); isolated points of K are removable for injective maps into S^2 and the extension stays injective; transfinite induction over the derivatives of K; limit steps are clear, since K^(lam) is the intersection | correct |
| then [2], 5(c) is a Borel condition | yes, for given (Z, masses) | correct |
| "The construction of C1 cannot be copied: ... (Cc nu)^2 = sum m_j^2/(z-x_j)^2, without simple poles" | the formula is correct for absolutely convergent double sums. Without this it is false: for x_j = tanh(ju), m_j = 1/cosh(ju), M = sum m_j (Step 6) one has (Cc nu)^2 = sum m_j^2/(z-x_j)^2+(M^2-sum m_j^2)/(z^2-1), with simple poles at the limit points -1 and 1 [the difference is holomorphic outside of -1, 1 and O(1/|z-+1|) on circles; tested up to 1e-98]. The sentence is a heuristic reason, not a proof | Fix 3 |
| "Positive charges only: no such theorem" | see Step 6 | Fix 1 |
| paragraph: "The same is true for point charges alone." | not proved in the sense of the sentence before it (existence of a balanced embedding of the surface): Section 2 itself says "I have no theorem". What is proved is the statement on positions | Fix 4 |
| paragraph: "with one end, near which the sign has no jumps, a balanced embedding always exists" | true, but the condition is not needed: send the end point to oo ([2], Theorem 5(c), Corollary). The condition is needed only for an atom at a finite point | Fix 4 |
| paragraph: "exactly as hard as ..." | correct by C3, if the surface is given by a measure that solves the equation off its atoms; for the space SS only the lower bound is proved | correct in this sense |
| paragraph: which measures | the first sentences do not say that all this is for COMPLEX measures; the source is about positive ones | Fix 4 |

## 2. Points to correct (exact texts)

**Fix 1 (positive charges; C4, Remark (4), and addendum, Section 2).** Replace the first sentence of Remark (4), "There is no such theorem for them: if ...", by: "For them this text decides nothing. If all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = ... = (1/2)sum_{j not l}m_j m_l, so there is only one charge. Without this summability there are infinite sets of positive charges in equilibrium, for example x_j = tanh(ju), m_j = 1/cosh(ju), j in Z, u > 0 [1/(x_j-x_l) = cosh(ju)cosh(lu)/sinh((j-l)u)]. Whether the sets of positions of positive charges in equilibrium form a Borel set is not decided here." Addendum, Section 2, last lines: replace "no such theorem; with the summability just named only a single charge is in equilibrium (C4, Remark (4))" by "not decided (C4, Remark (4))".

**Fix 2 (Theorem C3, definition of balanced).** Add to the statement: "Here an embedding Z' is called balanced if there is nu' in SOL with Cc nu'(Z'(x)) = eps(x)/Z'_phi(x) for a.e. x in M and Cc nu' = 0 a.e. off Z'(M). If M is connected, this is the definition of C1, since then (N_e) holds for every embedding ([2], 5.1), and [2], Theorem 5(a), gives exactly one such measure." In (c) delete "the embedding is balanced iff it is in SOL". In (b) replace the bracket "[For subsequences, ... a contradiction.]" by "[[1], 3.13, first part, and [2], 3.3; the proof of 3.7 in [1] allows any choice of the subsequences.]", and after "They form a standard Borel space" insert "(coded by the arcs as C^1 embeddings of [0,1], the atoms and the polynomials)".

**Fix 3 (addendum, Section 2).** Replace "The construction of C1 cannot be copied: it uses" by "I do not know how to copy the construction of C1: it uses", and add after "without simple poles": "(if the double sum diverges, simple poles can occur at limit points of the atoms: for x_j = tanh(ju), m_j = 1/cosh(ju), M = sum m_j one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2+(M^2-sum_j m_j^2)/(z^2-1))".

**Fix 4 (addendum, Section 3, paragraph for the sheet).** (a) Title: "What is known on complex solutions with atoms." (b) Replace "The same is true for point charges alone. For finitely many points ... not even on a line." by: "For point charges alone there is a similar result on the positions: for finitely many points it is linear algebra whether they can carry charges, all different from zero, in equilibrium; for infinitely many points and real or complex charges of finite total variation this is again a complete analytic question, even for bounded sets of isolated points on a line." (c) Replace "with one end, near which the sign has no jumps, a balanced embedding always exists" by "with one end a balanced embedding always exists: send the end point to infinity". (d) Last sentence: "Not covered by this paragraph: positive measures; for them it is not known which folded combs with atoms have a balanced embedding, and nothing is proved here on the sets of positions of positive charges." (e) Label: "... With atoms a complete list up to one equation at every atom and, for complex measures, a proof that ...".
- 16:43: step 8 and fixes saved

## 3. What the results decide

- *Theorem C4* is the clearest negative result of the series: point charges only, positions on a line, bounded, isolated; the proof needs nothing but absolutely convergent sums and one classical theorem on trees. It says that no Borel condition on the positions decides whether they carry real or complex charges, all different from 0 and of finite total variation, in equilibrium. By (ii) the same holds if zeros are allowed and the equation is required at all points of X.
- *It does not decide:* positive charges (the class of the source); the closed set of the positions; the surfaces of these measures. In the examples of C4 the charges at a_{k+1} and z_k have opposite signs; so the method does not apply to positive charges as it is.
- *Theorem C3* makes the negative answer of C1/C2 exact for measures: "some embedding of the surface of nu is balanced" is a complete analytic condition on nu; the upper bound shows that nothing worse happens.

## 4. Not checked

For C4: nothing is left out; used as known: the theorem on trees (Kechris 27.1). For C3: the quoted parts of [1] and [2] (Lemmas 11 to 13, 3.1 to 3.5 of [2]; 3.7, Lemma 7, Lemma 9, 3.13 of [1]) were read for the way in which they are used, not audited again; Kondo-Tugue is used as known. The two citations were compared with the book: 27.1 (the set of the ill-founded trees is complete analytic) and 29.26 (mu(A_x) > r is an analytic condition for analytic A) say exactly what is used. The upper bound for the space SS is not claimed in the text and was not examined.
- 16:44: sections 3, 4 and the verdict table saved
- 16:45: proofread, finished
