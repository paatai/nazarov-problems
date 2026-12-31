Curated by Paata Ivanisvili

# Hostile audit of n054_C5_audit_version/constructor_C5_positive_line.md (N054; Theorems C5 and C6: positive solutions on the real line)

Started: 30 Dec 2026 18:18 PST. md5 of the text: 70226357eceead78434d9386cf5b84f6 (checked).

## 0. Verdicts

**Result: both theorems are correct. I checked every line and every estimate and found no gap, no wrong sign, no wrong constant and no counterexample. Nothing has to be changed; two optional additions are in Section 2.**

| Statement | Verdict |
|---|---|
| 1.1 (closing of the tree), 1.2 (constants, (1.1), description of K_T) | VALID |
| Section 2 = (ii): no infinite branch, no positive solution with support K_T (all kinds of mass in the segments, atoms at limit points included) | VALID |
| 3.1 to 3.3: the compact convex set KK, the map Phi, a fixed point is a solution with support K_T | VALID |
| 3.4, 3.5: estimates, all masses positive, Phi maps KK into KK | VALID |
| 3.6: continuity, fixed point theorem; so (i) | VALID |
| Section 4: POS analytic, T -> K_T Borel, reduction | VALID |
| **Theorem C5** (supports of finite positive solutions on the line: complete analytic, not Borel) | **VALID** |
| 5.1 (no infinite branch, point charges) | VALID |
| 5.2 (cluster lemma, C_1 <= 10^3) | VALID |
| 5.3, 5.4 (infinite branch, continuity of T -> X(T), upper bound) | VALID |
| **Theorem C6** (positions of positive point charges, in R and in C: complete analytic, not Borel) | **VALID** |
| Section 6, Remarks (1) to (6) | VALID |

*Points of the attack list:* positivity: Steps 3, 4, 7. Fixed point (space, continuity, compactness): Steps 3, 4. Limits at every point, all radii: Step 3. Support, limit points: Steps 1, 3. Case without an infinite branch, all positive solutions: Step 2. Reduction and upper bound: Step 5. C6: Step 6. Tests: Step 7. *Programs:* n054_C5_audit_hostile_code/ (three files).

## 1. Log of the audit (appended step by step)

### Step 1. Read completely; Sections 0 and 1

| Claim | My derivation | Result |
|---|---|---|
| T^ is a tree, closed upwards | initial segments of u >= s are >= initial segments of s; u' >= u >= s | correct |
| T^ has an infinite branch iff T has one | {s in T : s <= u|length(s)} is closed under initial segments, has a node of every length, and at most u(1)...u(n) nodes of length n: Koenig | correct |
| live children of v are closed upwards; a live node has infinitely many live children, and only finitely many dead ones, all elder | change one coordinate of the branch; the new sequence is >= the old one | correct |
| order of the constants | for c: rho_c [tau of the node before c; the tau decrease, so this is the smallest number so far] -> d_c -> del_c -> tau_c -> positions x_c = w_v+rho_c. eps_v depends only on n(v). No circle, no dependence on T | correct |
| (1.1) | P_c = [w_v+rho_c-d_c/4, w_v+rho_c+d_c+tau_c]; younger siblings have rho_{c'} <= eps^3 rho_c; right neighbours of the children are at distance about d_v/4; the nearest point of K_T outside of P_v is a younger or elder sibling or w_p, at distance >= rho_v-2(d+rho of younger) >= rho_v/2 | correct |
| K_T = Y_v, w_v, limit points of branches | a sequence of points in different Y_v has infinitely many children of one node (limit w_v) or follows a branch (diameters of P_v tend to 0); the Y_v are open in K_T | correct |
| dead children c of a live v | live siblings have larger k, so smaller rho: they are all to the LEFT of c. This is the only place where the closing of the tree is needed | correct |
**Sections 0, 1: VALID.**
- 18:23: step 1 saved

### Step 2. Section 2: no infinite branch, every positive solution with this support

| Point | My derivation | Result |
|---|---|---|
| which nu are allowed | any nu >= 0 with supp nu = K_T: atoms at a_v, z_v (forced, isolated points), any kind of mass in I_v (density, atoms, singular), atoms at the w_v. Without infinite branch K_T has no other points, so nothing is forgotten | correct |
| L(x) = Rr(x) < oo at atoms | a_v, z_v isolated; left of w_v there is no point of K_T within rho_v/2, so C_r(nu)(w_v) = L(w_v)-(part of Rr with y > w_v+r), monotone in r: the limit exists only if Rr(w_v) < oo | correct |
| inequality at a_v | Rr(a_v) >= nu(z_v)/(2del_v)+Q_v/(2d_v); L(a_v) <= 8A_v/d_v+2alp_v/rho_v (total mass 1, distance >= rho_v/2) | correct |
| inequality at z_v | L(z_v) >= nu(a_v)/(2del_v); Rr(z_v) <= 2Q_v/d_v+2alp_v/rho_v | correct |
| (2.1) | Q_v <= 16A_v+4alp d/rho; sum: M_v <= 17.8A_v+4.3 alp d/rho | correct, factor 2 to spare |
| w_v an atom | v != o, since nothing is to the left of w_o; Q_v <= 4d_v/rho_v; M_c <= 4rho_c/rho_v; nu(w_v) <= Q_v+d_v/rho_v <= 5d_v/rho_v; M_v <= (34*6+10)d_v/rho_v = 214 eps_v^3 | correct |
| induction | well-founded relation; sum over the children of 300eps_c^3 <= (300/999)eps_v^3; M_v <= 44eps_v^3; works for infinitely many children | correct |
| root | A_o = sum M_c <= kap, M_o <= 34A_o < 1: contradiction | correct |
| what is not used | the equation inside of the I_v; finiteness of energies; anything on the density | right |
*Attempt to refute it:* infinitely many children could hold each other (every child is pushed to the right by the younger ones, as in a geometric sequence). But the charge that c can hold is at most C eps_c^3 times the charge to the left of c (younger children and w_v); if there is no charge at w_v, this gives M_c = 0 for all c. So the charge would have to sit at the limit point w_v; and an atom at w_v needs charges to the left of it, outside of P_v. The text covers exactly this case.
**(ii): VALID.**
- 18:23: step 2 saved

### Step 3. Sections 3.1 to 3.3: the space KK, the map, a fixed point is a solution

| Point | My derivation | Result |
|---|---|---|
| lam_c, B_u | sum over k >= k_0 of 2^{-(k-k_0+1)} = 1; n(v,k) >= k+1; sum of B_u over the live u >= v is (4/5)sum 5^{-n}M_v^0 = M_v^0; dead: B_c = eps_c^3 M_v^0/5 or d_cB_v/(5d_v), so sum B_v < oo | correct |
| KK | carried by the union of the Y_v: closed, because nu(Y_v) is continuous (Y_v open and closed in K_T) and the tails sum_{v late}1.1B_v are uniformly small; so no mass can go to the w_v or to the limit points of branches; convex, not empty | correct |
| (3.2) | -1/d_v from s_v, 1/(x_v-w_v) = 4/d_v from the children: right signs | correct |
| (a) | the field of the others at a_v is G_v+del_v int dnu/((a_v-y)(x_v-y)), at z_v it is G_v-del_v int dnu/((z_v-y)(x_v-y)); both kernels are > 0 off the pair; with G_v = 0 the two equations are exactly (a) | correct, both masses > 0 |
| (b), live v | Q+S = M'-D, Q = 4S+d Err give S = (M'-D-d Err)/5 and Q as in the text | correct |
| (b), dead v | Q' = d_v(field of all others at x_v), minus d_vG_p if p is dead (G_p = 0 at a fixed point) | correct |
| (c) and the remark | residue of the function at y is 1; at oo 1/z; jump gives the density (1/pi)k_v/sqrt; mean value of the two sides 0; |x-y+r(y)| <= tau+tau^2/|y-s| and |x-y| >= |y-s|/2 give |k_v| <= 3tau/|y-s| | correct |
| N_v = M'_v | N_v-M'_v = sum over the live descendants in generation n of N_u-M'_u, at most 3 5^{-n}M_v^0; so 0; this gives G_v = 0 for all live v, then for the dead ones from the top down | correct |
| solution, support | equations at a_v, z_v; at all inner points of the I_v (density smooth inside, so the principal value exists for all radii); a_v, z_v are isolated, so for small r nothing changes; end points of I_v, w_v, limit points of branches have mass 0; supp nu = closure of the union of the Y_v = K_T | correct |
**3.1 to 3.3: VALID.**
- 18:25: step 3 saved

### Step 4. Sections 3.4 to 3.6: estimates, Phi(KK) in KK, continuity

| Point | My derivation | Result |
|---|---|---|
| (3.3) | dead c: <= 1.06B_c; live c: I_u with error 1/40, pairs and dead subtrees <= 4 sum eps; D_v <= 1.6eps_vM_v^0+... | correct |
| (3.4), p live | live siblings 2.06F, dead 4eps_c^3F, Y_p (0.82+..)M_p^0/d_p, outside of P_p 15(rho_v/(lam_prho_p))F <= 15 2^{n(p)}eps_v^3F | <= 3F, correct |
| (3.4), v and p dead | E_p = 5E_v; 5.25+small+5(5^{j-1}-2) <= 5^j-2 | correct; j <= n(v) |
| (3.5) | |1/(y-x_v)-1/d_v| <= 2tau_v/d_v^2 on I_v; |1/(x_v-y)-4/d_v| <= 64rho_c/d_v^2 on P_c; outside: M_p^0 = 5M_v^0/lam_v, d_v/rho_v = eps_v^3 | correct |
| (3.6) | live: about 4.2B_v/d_v; dead: (2+5^{n(v)}+small)B_v/d_v; the masses in (a): 32eps_v^6 5^{n(v)+1}B_v | correct, much room |
| 3.5, live v | |M'_v/M_v^0-1| <= 7 sum_{u<v}eps_u <= kap; Q'_v/B_v-1 = (M'_v/M_v^0-1)-D_v/M_v^0+d_vErr_v/(4M_v^0) | correct |
| 3.5, dead v, live p | the live siblings are all to the left at distance rho_v(1+O(eps)), so the push is to the RIGHT and equal to E_v(1+-(1/40+2kap)); the rest <= 5eps_vE_v; own segment to the right: Q'_v > 0 | correct |
| 3.5, dead v, dead p | field at x_v minus field at x_p: the charges outside of P_p cancel up to (d_p/rho_p)O_p; I_p gives nu(I_p)(1/d_p-4/(5d_p)) = nu(I_p)/(5d_p) > 0; so Q'_v/B_v = nu(I_p)/B_p+O(100eps_p) | correct; h_v-h_p = 10^{-n(p)}/30 >= 10^{-2-n(p)} |
| Phi affine and continuous | all kernels are continuous on the sets that carry the measures (these sets are open and closed in K_T); the sum over the infinitely many live children is nu of one open and closed set; M'_v is a finite recursion along the path; tails uniformly small | correct |
| fixed point theorem | M(K_T) with the weak-* topology is locally convex, KK compact and convex, Phi continuous and affine: Markov-Kakutani | correct |
**(i): VALID.** Positivity: nu(I_v) >= 0.95B_v, the bracket in (c) is >= Q'_v-eps_vB_v > 0, the kernels in (a) are positive.
- 18:25: step 4 saved

### Step 5. Section 4: the reduction and the analytic upper bound

| Point | My derivation | Result |
|---|---|---|
| POS analytic | pairs (K,nu) in CC x (finite measures on R, weak topology): "supp nu = K" by countably many intervals; (nu,x,r) -> C_r(nu)(x) Borel, continuous from the right in r, so rational r suffice for "limit = 0"; "nu-a.e. x" by Kechris 17.25; projection along a Polish space | correct |
| T -> K_T Borel | {T : K_T meets J} = union over the v with Y_v meeting J of {T : v in T^} (J open, K_T = closure); each of these sets is open and closed (finitely many s <= v); so the preimages of the generators of the Borel sets of CC (Kechris 12.C) are open | correct |
| K_T in POS iff T has an infinite branch | (i), (ii), 1.1 | correct |
| "complete" | as the text says it: every analytic set can be reduced by a Borel map; a non-Borel analytic set (Kechris 27.1) is the preimage of POS under a Borel map, so POS is not Borel | correct |
**Section 4: VALID. So Theorem C5 is VALID.**

### Step 6. Section 5: Theorem C6

| Point | My derivation | Result |
|---|---|---|
| X_T isolated | J_v accumulates at s_v+-tau_v only, which are not in X_T | correct |
| 5.1 | the atoms of nu are exactly the points of X_T; only the equations at a_v, z_v and Q_v = nu(J_v) > 0 are used; no atom at w_v | correct |
| 5.2, transformation | t_j-t_l = sinh(j-l)/(c_jc_l), so the equation at j is (c_j/tau)(k*mu)_j+e_j = 0 | correct |
| 5.2, symbol | 2i sum sin(n th)/sinh n = 2i sin(th)P(th); 2i sin(th) = e^{i th}-e^{-i th} belongs to del_1-del_{-1} | correct |
| 5.2, constants | P >= 2r_0/(1+r_0)^2 = 0.393; |P'| <= 3.41; sum|g_n| <= max 1/P+(pi^2/3)^{1/2}max|(1/P)'| <= 60 (true value 2.06); |mu_j^0| <= 60 M tau sup|e| | correct |
| 5.2, lam | lam_{j-1}-lam_{j+1} = f_j; associativity of the convolutions: l^1 with bounded sequences | correct |
| 5.3 | (5.2) prevents loss of mass to s_v+-tau_v, so KK is compact; b = (Q'_v-small)/M is in [0.2B_v,0.53B_v], |mu_j^0| <= eps_vB_v: charges positive and (5.2) is kept; mu^0 is linear and bounded in e, e depends continuously on nu uniformly on J_v; 3.4, 3.5 use only nu(I_v) and the position of the charge in I_v | correct |
| (0.1) | isolated points, absolutely convergent sums | correct |
| 5.4 | X(T) infinite, each member depends locally on finitely many conditions "v in T^", so T -> X(T) is continuous; EQ+ is a projection of a Borel set in R^N x l^1; in C the same map works | correct |
**Section 5: VALID. So Theorem C6 is VALID (R and C).**
- 18:25: steps 5, 6 saved

### Step 7. Tests with the exact constants of 1.2 (own programs, folder n054_C5_audit_hostile_code/)

*line_equilibrium.py:* finite pieces of a tree T^ (live nodes, dead chains up to four generations, several live children; cut off at some live nodes, which carry their charge in the segment); segments as point charges at s_v; unknown: all charges; equations: a_v, z_v, G_v = 0, splitting among the live children, total mass 1; plain elimination, Phi and B_v not used. 14 nodes (6096 digits), 13 nodes (5448 digits), 6 nodes. Results: **all charges are positive**; Q_v = B_v up to 1e-18 for live and dead nodes; pairs <= 1e-24 eps_vB_v; O_v/E_v along a dead chain: 1, 9, 49, 249 (text: <= 5^j-2 = 3, 23, 123, 623); (3.4) for live parents: 1/3 of the bound; (3.6): 0.08 of the bound.
*clusters.py:* cluster lemma with random bounded e, own implementation: residual 1e-14, sum Q exact, |mu^0| <= 2.1 tau sup|e|; min P = 0.499, max|P'| = 1.10, sum|g_n| = 2.06. The map Phi of Section 5 with exact constants on 6 nodes (dead chain of length 3; 494 charges) and on 7 nodes (two live generations; 575 charges): the iteration converges (change 3e-55 after 8 steps), all charges are positive, (0.1) holds at all pairs up to 3e-67 and 5e-55, and at the points of the clusters up to 3e-13 (the clusters are cut at |j| = 40, which explains this size).
*segment_density.py:* the density in 3.2 (c) has the mass Q'_v (exact in 30 digits) and cancels the force of the outer charges at inner points of the segment up to 1e-32; |k_v| |y-s_v|/tau_v <= 1.47 (text: 3).
- 18:25: step 7 saved

### Step 8. Section 6 and attempts to refute the whole

1. *Remarks (2), (3), (4):* one atom is a solution, so "carries" would be trivial; positive solutions without atoms on a line have a density (sheet, (H)(c)), so Remark (3) is a Borel necessary condition. (4) is right: for T = {o} take a segment of charge 1 with the density as in (c); the two equations at a_o, z_o then determine nu(a_o), about 2del/d, and nu(z_o), about -2del/d (the influence of these charges on the density is of the order (tau/d)(del/d)). This is a real solution with the support K_T, although T has no infinite branch.
2. *Is the closing of the tree harmless?* It changes T into T^, but "infinite branch" is the same for both (Koenig). It is needed: a dead node to the left of all live siblings would be pushed to the left.
3. *Can a tree without infinite branch, but with infinite branching, have a solution?* The only way out would be charge at the limit points w_v (Step 2); an atom there needs a push from the left, and only w_v with v != o can have it, with at most 5d_v/rho_v of the total mass. So the root cannot be served.
4. *Conflict with the formula on a line, (H)(c) of the sheet?* No: it describes the solutions by sets E, F, and for a given support one has to find F; the condition that the limit points carry no unwanted mass is not a closed one.
5. *Conflict with (E)(a) of the sheet?* No: (E)(a) is about sets in the plane that CARRY solutions without atoms. On a line this question is trivial: such sets are exactly the sets of positive length. So in C5 the atoms are the source of the complexity.
**Section 6: VALID.**
- 18:28: step 8 and verdict table saved

## 2. Points to correct

None is necessary. Optional additions:
- *Theorem C6, last sentence:* "The same is true for sequences in C, and for bounded sequences all of whose points are isolated." [X(T) is of this kind, and these conditions are Borel.]
- *Section 6, new remark:* "On a line a Borel set carries a non-zero positive solution without atoms if and only if it has positive length. So here the atoms make the question difficult; in the plane it is not a Borel question even without atoms (sheet, (E)(a))."

## 3. What the results decide

- For the class of the source, finite POSITIVE measures: there is no Borel condition on a compact set K that decides whether K is the support of a solution, not even on the real line; and none on a sequence of points that decides whether the points carry positive charges in equilibrium (on a line or in the plane). In both cases the question is as hard as possible for an existence question of this kind (complete analytic).
- *Not decided:* which folded combs with atoms have a balanced embedding. On a line the comb determines the measure for compact support (sheet, (3)), so examples on a line cannot answer this question; the text says so in Remark (1). Theorem 1 of the sheet (the list by folded combs) is not affected.
- C6 closes the point that C4 left open (positive charges); the last sentence of Remark (4) in C4_v2 can now refer to it.

## 4. Not checked

Used as known: Kechris 12.C (12.11), 17.25, 27.1 (compared with the book), Markov-Kakutani, Koenig, the fact quoted in Remark (3). The tests use finite pieces of trees; the infinite sums over live children are covered by the proof only.
- 18:28: finished
