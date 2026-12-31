Curated by Paata Ivanisvili

# N054, Theorem C2 (positive measures with atoms, no Borel condition on the comb): hostile audit 1

Audited file: `n054_C2_audit_version/constructor_C2.md`, md5 80352f50a797b595aa2b6a8f94ecd247 (checked), with `code/`. My half: the statement, Parts 0 to 3 and 6. Parts 4, 5, 7, 8, 9 are read only for the logic (another auditor checks them). Audit: 30 December 2026, 16:24 to 16:55 PT. No blind report and not the other hostile report was read.

## 0. Verdict table

| Part | Verdict | Remarks |
|---|---|---|
| Statement (Theorem C2) | **VALID WITH FIXES** | wording "up to an additive constant" (issue 1); it follows from 5.3, Section 8 and 9.1 |
| Part 0 | VALID | |
| Part 1 (constants, order of the choices) | **VALID** | notation, issue 2 |
| Part 2 (positivity, b_s = 0 for all nodes at once, infinite trees, 2.5) | **VALID WITH FIXES** | definition of b_s at a limit atom, issue 3 |
| Part 3 (comb axioms and (T), all embeddings, formula (3.1)) | **VALID WITH FIXES** | 3.4 (b): one sentence, issue 6; issues 4, 5 optional or cosmetic |
| Part 6 (map of the folded surface) | **VALID** | |
| Borel map (9.1), use of the trees | **VALID WITH FIXES** | two sentences, issue 7 |
| Use of paper/cauchy-combs (Theorems 1.4, 1.5, 1.6 (c), Corollary 1.10) | **VALID** | hypotheses satisfied literally, see Section 1 |
| Interfaces with Parts 4, 5, 7, 8 | fit together | Section 3.5; no error found there, verdict by the other auditor |

**No gap and nothing wrong in my half. All fixes are single sentences; none changes a statement, a constant or the logic.**

*The seven points of attack.*
(1) *6.2, 6.3.* Correct. The only input is that Im g vanishes on a set of positive capacity in every cell and that g is injective (area of g(HD)); 3.3 below.
(2) *3.4 (b).* Correct, no embedding is forgotten: every embedding is phi o Z_0 with phi in UD. UD is larger than the set of embeddings, but Part 5 uses only necessary conditions for all of UD; 3.2 below.
(3) *2.2 and positivity.* Correct: one contraction for all nodes at once, also for infinite T; positivity is a counting argument, stable under later nodes and under the limit; 3.1 below.
(4) *Axioms.* Correct: (C5), (C6), (T) do not contain tau; the rest follows from J_0(v,w) = J_0(v',w) for v, v' in the interior of S_I. The ends of the holes are null sets, the arcs of the atoms are not changed; 3.4 below.
(5) *Order of the choices.* Correct: r_t uses earlier nodes only, N_I only n(t) and beta_t, C_0 is chosen last and is larger than all absolute constants, nothing in Section 1 depends on T.
(6) *Borel map, trees.* Correct with two more sentences (issue 7).
(7) *[Co].* The hypotheses of 1.4, 1.5, 1.6 (c) are satisfied literally. One wording: the comb is reproduced up to an additive constant (issue 1).

## 1. Table: step - checked - result

[Co] was read in the version of the branch (paper/cauchy-combs/main.tex, version 1.2): Definitions 1.1 to 1.3, Theorems 1.4 to 1.7, Corollary 1.10, Sections 11 and 12.

**16:30 PT. First complete reading; Parts 0 and 1.**

| Step | Checked | Result |
|---|---|---|
| Part 0, spaces | K = triples in L^0 (values in [-oo,oo), resp. the circle, convergence in measure): Polish; Tr closed in {0,1}^(N^(<N)); the map must be Borel for the Borel structure of L^0 (see 9.1 below) | OK |
| Part 0, "that is, if and only if c is the comb of a solution" | [Co], Theorem 1.5(b) gives the comb only after a constant is added to H, J, u | wording, issue 1 |
| Part 0, last sentence | a Borel B would make {T : c_T in B} Borel; the trees with an infinite branch are not Borel (Kechris 27.1) | OK |
| Part 1, order | r_t uses only K_t and numbers of nodes s with n(s) < n(t); the parent is one of them, so L_u is defined; K_t, C_0 are absolute; nothing depends on T | OK |
| (1.1) | r_t^(1/8) = (2^(-n(t)-C_0)q_t)^125, every factor of M is <= 1/q_t | OK |
| (1.2)-(1.4) | recomputed: L_t = 1/(4K_t^3 rho_t), 1/(r_tL_t) = 8K_t^3(L_ur_t)^(1/2), L_u/L_t = 8K_t^3L_u^(3/2)r_t^(3/2), (rho_t/r_t^2)beta_t^(1/2)K_t^4 = 2L_u^(1/2)r_t^(1/8)K_t^4 | OK |
| (1.5) | clusters nested; D_t of brothers disjoint (r's differ by powers 1000); H_t, W_t the only holes in D_t outside of the children; distances of the x_s through the last common ancestor | OK |
| notation | q_t in Part 1 (a minimum) and q_t in Part 2 (a number in [0.6,0.7]) are different | cosmetic, issue 2 |

**16:33 PT. Part 2 (every formula derived again; own test `n054_C2P_audit_hostile_1_code/part2.py`: true exponents, 4 nodes, 22000 digits, exact sums over zeros and charges).**

| Step | Checked | Result |
|---|---|---|
| (2.1) | log P_I = 2rho/(z-h)+O(rho^2/\|z-h\|^2); P_t is even about x_u (the root is odd, zero and interval are mirrored); expansion in even powers of z-x_u outside and inside | OK |
| 2.1 | xi(x) = atoms+(1/2)end points-zeros to the right; order zero, H_t; x_t-e_t, x_t; x_t+q_te_t, E_t; zero, W_t in (x_u,x_u+e_u/2), where xi = 0 (the next zero is x_u+q_ue_u, q_u >= .6); mirror pairs in (x_u-e_u/2,x_u), where xi = 1. Places of later nodes keep their values. F_T-C(nu0) entire and 0 at oo; Re F = 0 on the intervals. Test: xi only 0, 1/2, 1; 0 to the right and 1 to the left of every atom | OK |
| 2.2 | e_s^-1(95/63-1/q_s) recomputed; (a) to (d); contraction with the factor (.67)^2/8; the map sends [.6,.7]^T into itself; continuity in T: tail of the sums is small uniformly in s (for n(s) > n(t) > N the term is <= e_sC/r_s). b_* = 5/3-2/3+small. Test: e_sb_s = 0 up to 10^-10800, b_*-1 = -2e-64 | OK; meaning of b_s at a limit atom, issue 3 |
| 2.3 | mu_s = (mu_u/r_s)q_se_s(16/63)^(1/2), signs of the four factors at x_s; r_s^10 <= mu_s; (2.2). Test: \|theta\| <= .038 with K = 64,...,512 (in the text K >= 2^(C_0+1) is larger) | OK |
| 2.4 | (2.3): two circles, 2 x 4d_t x 2.1mu_u/r_t <= 17mu_ud_t/r_t; weak limit; no mass at the points p_sig (union of the D_t with \|t\| = N has mass <= sum 2^(-n(t)) -> 0); masses of the atoms between mu_s/2 and 2mu_s also at limit atoms (circles between the clusters); (2.4). Test: \|theta\| <= .036 | OK |
| 2.5 | decomposition A = O_u x Q's x deeper G's; g_1'(0) = minus the contributions of the clusters with r <= r_t because b_u = 0; cubic term r_t^3e_u^-3. Test: log ratio = 1.53(r_t/e_u)^3, as the proof says; <= r_t^2 with (1.1) | OK |

**16:38 PT. Part 3 (own test of the axioms `axioms.py`: a line measure with 2 atoms and 3 intervals, new pairing on one of them, 6000 random quadruples, no violation).**

| Step | Checked | Result |
|---|---|---|
| 3, first lines | Im F_T < 0, so W is injective; V_T(x+i0) = pi nu0_T((x,oo)); Z_0 is a system of lines of nu0_T: (L1) to (L4) checked directly | OK, one line should be added, issue 4 |
| 3.1 (C1), (C2) | tau_T is a reflection of the components of S_I\C_I, H_0 = const = c there; J_0(v,w) is the same for all v in the interior of S_I: = c for w in +-S_I, and otherwise the maximum beginning at an end point of S_I (H_0 >= c there by upper semicontinuity) | OK |
| 3.1 (C3) | pairs in one component are nested, pairs in different components are disjoint, a pair {w,-w} contains a whole component or nothing of it | OK |
| 3.1 (C4) | the separated point y is in the same component as v, so J_0(y,.) = J_0(v,.) and J_0(v,y) = c | OK |
| 3.1 (C5), (C6), (T) | contain only H and J, which are unchanged; so also the condition near the ends of the holes and on the arcs of the atoms is that of nu0_T ([Co], Theorem 1.4(b)). The sets C_I have length 0 | OK |
| 3.2 | the glueing W -> -W+const is conformal; E_T = holes, limit atoms, points p_sig; D_T connected | OK; coordinate at the centres of the folds, issue 5 |
| 3.3 | disjoint annuli, finite area because phi(oo) = oo; a limit atom is not in D_T | OK |
| 3.4 (a) | (E4): every v except a null set is of one of the three kinds; (E5); (E2): Dirichlet integral of psi_t <= 4^(-n(t)) because log(1/r_t) grows like 1000^n(t), coarea formula, U_T(p_sig+iy) > U_T(p_sig), so the level line would end at p_sig and psi would be unbounded on it; the ends alp, bet have neighbourhoods without charges | OK |
| 3.4 (b) | see 3.2 below. [Co], Theorem 1.6(c) is applicable: both measures are solutions off their atoms by Theorem 1.5(b), with equivalent combs | OK after one sentence (boundedness of f), issue 6 |
| 3.4 (c) | Z_u = 1/C nu_Z(Z), (Z_0)_u = 1/F_T(Z_0); mean value of 1/(w-w') over a circle; atoms of nu_Z = phi(x_s) by 3.3 | OK |

**16:38 PT. Part 6 (own test `part6.py`: hole [-1,1], N periods of a set of Cantor type, the map g from the minimum principle).**

| Step | Checked | Result |
|---|---|---|
| 6.1 | Hp_T simply connected (van Kampen) and hyperbolic (bounded subharmonic function, not constant); boundary behaviour of g; reflection; Herglotz, E_T without the holes has length 0; N_I does not depend on T | OK |
| slopes 1+O(2^(-C_0)) | from 4.3 (product along a branch); uses Lemma 4.1 only, no circle with 6.3 | OK |
| 6.2 | dV_T = const(1+theta)(2-cos alp)d alp from (2.4); l_i <= C rho/N_I also for the first and the last cell; the middle third of a cell is bi-Lipschitz after scaling, so its capacity is >= c; trace inequality by compactness; f is < 1/2 near K relative to Hp, so (1-\|f_n\|) is admissible for the capacity | OK |
| 6.3, (6.3) | int_I v_0^2 <= C(rho/N_I) area g(HD) <= C om^3 rho^3; sig_g(I) <= C om^(3/2)rho^2; Hilbert transform | OK |
| 6.3, (6.4) | signs of N^I at a, b; test function chi o g: vanishes at C_I because the limit values of g there lie in [g(a-0),g(b+0)]; Dirichlet integral <= C/om; measure of the exceptional set | OK |
| test | N = 1, 3, 9, 27, 81: sig_g(I) = .04/N, int v_0^2 = .017/N^2, g(a-0)-P^I(a) = .1/N, all much smaller than the bounds with om = N^(-1/3) | OK |

**16:40 PT. Borel map (9.1) and trees.**

| Step | Checked | Result |
|---|---|---|
| criterion | if (T,v) -> h(T,v) is Borel up to null sets in v, then T -> h(T,.) in L^0 is Borel (the integrals int psi(v,h(T,v))dv generate the Borel sets) | OK |
| T -> nu0_T | q_t(T) continuous (2.2), tails of the product uniform in T, supports in [-3,3], mass 1; so weakly continuous | OK |
| end points v_I^+- | end points of intervals have no mass, so nu0_T((x,oo)) is continuous there | OK |
| arcs of the atoms | nu0_T((x_s,oo)) at an atom: weak convergence alone is not enough; true by the uniform tails (2.3) | OK with one sentence, issue 7 |
| U_T(x) at fixed x | near x only one possible interval with a density bounded uniformly in T, or no charge | OK |
| J_0 | supremum over a countable dense set; U_T(p_sig) is not larger than the supremum over the points near p_sig (a segment is not thin at its points); arcs of atoms as first or second argument in the same way | OK, issue 7 |
| tau_T | explicit; C_I depends on T through v_I^-, \|S_I\| only, N_I does not | OK |
| trees | c_T in B is a Borel condition on T; {T with an infinite branch} is complete analytic, so not Borel; only this is used, not that T -> c_T is injective | OK |

**16:45 to 16:53 PT. Second hostile reading, from the beginning.** The same results. In detail once more:

| Step | Checked | Result |
|---|---|---|
| 3.1 (C4) | both positions of the separated point (w_1 or w_2 in the component of v) | OK |
| 3.2 | accumulation points of holes: infinitely many children of one node, or else a branch, whose initial pieces are in T | OK |
| 3.4 (a), (E2) at p_sig | if alp = p_sig, then U_T(p_sig) >= u, the boundary curve y = Y(x) of Q tends to p_sig (a limit p_sig+iy_0, y_0 > 0, is impossible, since U_T(p_sig+iy_0) > u), and psi is unbounded on it. One null set of levels u for all branches at once | OK |
| 3.4 (b) | G without supp nu_1 is even connected (through the gaps); points of e_1 on holes and limit atoms are not in phi_1(D_T), because phi_1 is open and injective; limits along almost all lines v and -v agree in the coordinate W, so f is absolutely continuous on almost all lines across J | OK |
| 6.3 | the points x of I with p <= P^I(x) <= alp'-2et rho form an interval that begins at a and lies in I, because alp' <= g(b+0) <= P^I(b) | OK |
| 9.1 | closure of all possible charges = possible intervals, atoms, points p_sig; so near every other x at most one interval | OK |
| Parts 4, 5, 7, 8 | all displayed formulas derived again, too (see 3.5) | no error found |

## 2. Issues, with the exact text of every fix

No fatal issue and no gap in my half. The theorem does not change.

**1. To be fixed (Section 0, wording).** By [Co], Theorem 1.5(b), a balanced embedding gives a solution whose comb is c after a constant is added to H, J and u. *Replace* "that is, if and only if c is the comb of a solution." *by* "that is, if and only if c is, up to an additive constant for H and J, the comb of a solution." The same in 9.2.
[For combs without atoms the present sentence is literally false: H = J = 1, tau(v) = -v has an embedding, but on a segment of capacity a the potential of [Co] is log a-int log^+|w|dnu <= 0. For combs with an atom x_0, so for all c_T, it is literally true: the image of nu under z -> a(z-x_0) has the potential U+k(a), k(a) = int (log^+|w|+min(log a,-log|w-x_0|))dnu(w), and k(a) runs through all real numbers for 0 < a < oo, because nu({x_0}) > 0. The theorem is not affected in either case.]

**2. Cosmetic (notation).** q_t is a minimum in Section 1 and a number in [0.6,0.7] from Section 2 on. *Fix:* call the first one kappa_t: "Let kappa_t be the minimum ... r_t = (2^(-n(t)-C_0) kappa_t)^1000."

**3. To be fixed (2.2, definition of b_s).** If s has infinitely many children in T, x_s is a limit of zeros and charges, and "the derivative at x_s of the logarithm of" the product is not defined literally. *Replace the first sentence of 2.2 by:*
> "For s in T let b_s be the sum of the logarithmic derivatives at x_s of the factors (z-x_s)Q_s, P_s, R and P_t, Q_t (t in T, t not s) of (z-x_s)F_T(z), with the exception of the factors P_t, t a child of s in T. (The sum converges absolutely, see (c), (d). If s has only finitely many children, it is the derivative at x_s of the logarithm of (z-x_s)F_T(z)/prod P_t(z), t the children of s in T.)"
[2.5 and 5.2 use b_s exactly in this sense.]

**4. Optional (Section 3, first lines).** That Z_0 is a system of lines of nu0_T can be said directly. *Text:* "[Definition 1.3 in [Co]: (L1) U_T(Z_0(u,v)) = u and (Z_0)_u = 1/F_T(Z_0). (L2) On an interval I dV_T = -pi dnu0_T, and V_T jumps by pi nu0_T({x}) at an atom x; so the image of dv/2pi under the ends on both sides is nu0_T, and U_T(e(v)) = H_0(v). (L3) W is conformal on Hp, |W'|^2 = |F_T|^2. (L4) is (E2) for phi = id, which is proved in 3.4 (a).] "

**5. Cosmetic (3.2).** W is a coordinate near a folded point only if the point is not the centre of its component. *Replace* "W, up to sign and constants, is a coordinate near these points;" *by* "W, up to sign and constants, is a coordinate near these points, except at the centres v = (a+b)/2 of the components, where (W-W_0)^2 is a coordinate;".

**6. To be fixed (3.4 (b), one sentence).** "near an inner point of J f is on both sides injective and holomorphic, so it is in W^(1,2)" needs that f is bounded there. *Move the sentence on f(oo) = oo to the front and write:*
> "By (E5) |Z(u,v)| >= e^(u-K)-1; so f(w) -> oo as w -> oo, f has a simple pole at oo and maps a neighbourhood of oo onto a neighbourhood of oo. As f is injective a.e., it is bounded on the rest of G. *f is holomorphic across the image J of the interior of an interval:* near an inner point of J f is on both sides bounded, injective and holomorphic, so it is in W^(1,2) (its Dirichlet integral is the area of the image), ..."
[Or quote [Co], Lemma 10.1(b): f is bounded almost everywhere on every disc.]

**7. To be fixed (9.1, two sentences).** *Add after* "and so are the ends of the intervals of the atoms": "[the masses of single charges are continuous in T on the set where they exist, for an atom by the formula for the residue, and by (2.3) the sums over all charges in a given half-line converge uniformly in T]". *Add after* "U_T is continuous off the atoms and the points p_sig": "(and U_T(p_sig) is the upper limit of U_T(x), x -> p_sig, x real, since the line is not thin at p_sig). If |v| or |w| belongs to the arc of an atom x_s, the same formula holds with x_s in the place of the point of I or I'; J_0 = -oo if both belong to the same arc."

**8. Cosmetic (3.1).** In K tau(v) = v where H = -oo (Section 0). *Replace* "for all other v let tau_T(v) = -v" *by* "for all other v let tau_T(v) = -v, but tau_T(v) = v on the intervals of the atoms".

## 3. The points that decide the validity, with my own derivation

**3.1. Positivity and b = 0 for all nodes at once (2.1, 2.2).** *Positivity.* On R arg F_T(x+i0) is locally constant and changes only at the zeros (+pi when one passes a zero from right to left, above it), at the atoms (-pi) and at the end points (-pi/2). So xi = -arg/pi counts atoms and half end points minus zeros to the right. Let u be a node that is already there. Directly to the right of x_u the next charge or zero is the zero x_u+q_ue_u, so xi = 0 on (x_u,x_u+e_u/2), and xi = 1 on (x_u-e_u/2,x_u) up to the zero x_u-e_u. A child t inserts on the right side only pairs (zero,charge), on the left side only pairs (charge,zero). Such pairs leave xi unchanged outside of themselves and give the values 1/2 (interval), 1 resp. 0 inside. So the induction can go on for ever, in every place where later children come; xi is in {0,1/2,1}, it is 1/2 exactly on the intervals, and it jumps from 0 to 1 at an atom. This is -Im F_T >= 0. For infinite T one passes to the limit; no mass is lost at the points p_sig, because it is at most the mass of all D_t with |t| = N.
*b = 0.* 1/q_s = 95/63+e_sB_s, and B_s contains q_t only through the zero x_t+q_te_t. For n(t) < n(s) the influence is 16e_s/e_t, for n(t) > n(s) it is 16e_se_t/r_t^2 (t a child of s is the worst case). Both are summable with a total <= 1/8, uniformly in s; so there is a contraction in the maximum norm on [.6,.7]^T, for infinite T, too. It is important that all other parts of e_sB_s are small, because e_s = r_s^10 is much smaller than every distance: e_sC/r_s, e_s/rho_s, sum 2^(-n(t))e_s.

**3.2. No embedding is forgotten (3.4 (b)).** Let g be the map of 6.1; it is in UX, and its existence uses only uniformization. Z_1 = g o Z_0 is an embedding by (a). Let Z be any embedding of c_T, in the sense of Definition 1.2 of [Co] (measurable, (E1) to (E5)). c_T is a folded comb with (T), so by Theorem 1.5(b) both measures are solutions off their atoms, and their combs are equivalent. Theorem 1.6(c) gives f with Z = f o Z_1, e = f o e_1 a.e., injective a.e., and holomorphic on the components of the complement of supp nu_1 where U_(nu_1) is not constant. Now g(D_T)\{oo} is open and contains no image of a folded point (g is injective on X_T) and no limit atom. So supp nu_1 meets it only in the images of the intervals that are not holes and in isolated atoms, and the rest is the image of Hp, -Hp and the gaps, where U_(nu_1)(g(z)) = U_T(z)+const is not constant. f is holomorphic there. Across the image of an interval that is not a hole f has equal boundary values from both sides, *because tau_T(v) = -v there and (E4) says e(-v) = e(v)*; with the bound for f (issue 6) f is in W^(1,2) and holomorphic. The remaining points are isolated. So f is holomorphic and injective on g(D_T), f(oo) = oo, and phi = f o g is in UD. *What is lost:* the condition e(tau_T(v)) = e(v) on the holes is not used; so UD is larger than the set of all embeddings. This does no harm: Part 5 derives necessary conditions for all phi in UD. *What would be wrong:* to claim that all embeddings are of the form f o g with real f, as in Part 7; the text does not claim it.

**3.3. The folded hole is almost a slit with a free image (6.2, 6.3).** On a hole Im g is 0 on C_I, a set that has positive capacity in every cell of relative size 1/N_I. So the trace of Im g on I satisfies int_I v_0^2 <= C(rho/N_I) int|grad Im g|^2, and the Dirichlet integral is the area of g(HD), <= C rho^2, because g is injective. All estimates of 6.3 follow from this: g(x+i0) differs in L^2(I) from the real function P^I(x) by C(rho^3/N_I)^(1/2). For the end points one needs that the gap between P^I(a) and g(a-0) cannot be covered: the points x of I with P^I(x) in the gap would be mapped near the gap, but near C_I g has its limit values in [g(a-0),g(b+0)]; the test function chi o g turns this into gap <= C om_I rho. The constant om_I = N_I^(-1/3) is far from sharp (test: gap = .1 rho/N_I), but N_I is a free number, so nothing is lost. N_I depends on n(t), beta_t only.

**3.4. The comb axioms and (T).** H and J are the functions of nu0_T. (C5), (C6), (T) and the first part of (C2) do not contain tau. Only J(tau(v),w) = J(v,w), H(tau(v)) = H(v), (C3), (C4) have to be checked for v in the holes, and all of them follow from one fact: J_0(v,w) = J_0(v',w) for all v, v' in the interior of S_I and a.e. w. The ends of S_I and the points of C_I form a null set. The arcs of the atoms are not touched by the new pairing.

**3.5. Do the two halves fit together?** (Parts 4, 5, 7, 8, 9 read for the logic at 16:41 PT; in the second reading I derived the displayed formulas of 4.1 to 4.3, 5.1 to 5.3, 7.1 to 7.4, 8.1, 8.2 again. The verdict on these parts belongs to the other auditor.)

| Property | Proved in | Used in |
|---|---|---|
| every embedding is phi o Z_0 with phi in UD (nothing on the holes, phi not real) | 3.4 (b) | 5.3 only |
| phi in UX gives an embedding | 3.4 (a) | Section 8 (phi = f o g) |
| formula (3.1) for C_r on circles that are images of curves without charges | 3.4 (c) | 5.2, 8.1, 8.2 (middle radii) |
| b_s = 0 for s in T, \|b_*-1\| <= 2^-5 | 2.2 | 5.2, 5.3; 2.5; 7.3, 8.1, 8.2 |
| mirror intervals: P_t even about x_u | 2, (2.1) | 2.2 (b_* and b_s do not see the children's P_t), 5.2, 8.2 |
| hole and mirror interval have the same density up to r_t^2 | 2.5 | 8.2 only |
| density on the holes (2.4) | 2.4 | 6.2, 8.2 |
| masses mu_s, (2.2), (2.3) | 2.3, 2.4 | 3.4 (a) (E2), 5.2 (M_j -> m_u > 0), 8.2 |
| g close to the identity on the holes, (6.3), (6.4) | 6.3 | 7.1, 7.2, 8.2 |
| slopes of g are 1+O(2^(-C_0)) | 4.3 | 6.3, 7.1 |

*Direction "balanced => infinite branch".* For phi in UD Lemma 4.1 is applicable, because phi(oo) = oo makes the images of circles positively oriented. Signs of (5.1): H_t is to the left of x_t, so c/(x_t-h_t)^3 = c/d_t^3 = -A_tL_ty_t; the holes H_q of the children are to the right, so c/(x_t-h_q)^3 = -c/r_q^3 = +A_qL_ty_q, because rho_q^2 = 4L_tr_q^3. So balance at x_t is y_t = sum of the y of the children, balance at x_* is y_o = 1, up to errors with a small total sum. In 5.2 the errors are o(s_j): s_j/r_j^2 = (r_(j+1)/r_j^3)^(1/2), s_j^-2d_(j+1)^2/r_(j+1) and s_j^-3rho_(j+1)r_(j+1) tend to 0. Only the radii |a^(j)|s_j are used; this is allowed, because C_r -> 0 for all r is assumed. The induction on the rank uses that sum |y_q| over infinitely many children is finite; this comes from the induction hypothesis (sum of del over all descendants), not from a bound for each y. OK.
*Direction "infinite branch => balanced".* phi = f o g is in UX, so it is an embedding. The equations E_s = 0, E_* = 0 are phi''(x_s)/2phi'(x_s) = b_s (b_* for *). Exponents in 8.2: y_(t_j) = O(r_j^(5/4)), images of I and I' symmetric up to l_t = r_t^(11/4), uncancelled force (rho_tl_t)^(1/2)/r_t^2 = r_t^(17/8-2) = r_t^(1/8) -> 0. All radii r are covered. The only place where 2.5, that is b_s = 0 and the mirror intervals, is indispensable is this one. OK.
*No circle:* Section 6 uses 2.4 and 4.1-4.3, Section 7 uses 6 and 4, 3.4 (b) uses only the existence of g (6.1). c_T does not depend on anything chosen in Sections 7, 8. *I see no missing link between the halves.*

## 4. The question of the coordinator (one paragraph)

Yes, in the following exact sense. Let BAL be the set of all folded combs with (T) of mass 1 that have a balanced embedding, that is, that come from a solution (up to an additive constant). By C2 there is no Borel set B of triples (H,tau,J) with B n K_T = BAL, and this is true already for combs with atoms, compact support and a common bound for J. So every test of the comb that is built from countably many measurable operations gives a wrong answer for some comb with atoms, and the words "there is an embedding that satisfies the equation at every atom" cannot be replaced by such a test. [BAL is analytic for combs with J <= B, see step (2) of the remark below; so there it is complete analytic, and the definition with one quantifier "there is an embedding" is of the best possible kind. The text does not say this.] What C2 does *not* say: (i) It is a statement on combs, not on measures. For a given measure nu "C(nu) = 0 nu-a.e." is a Borel condition on nu, and the list "folded comb with (T) and balanced embedding" ([Co], Theorem 1.6(a)) remains a complete description of all positive solutions. C2 says that the second entry of this list cannot be removed by a Borel condition on the first one. (ii) The effect comes from atoms that are limits of other charges. If all atoms are isolated and the support is compact, there is a Borel criterion (remark below); for finite combs it is explicit ([Co], Proposition 12.1). After C2 there remain open for positive measures: (a) an explicit criterion for combs whose atoms are all isolated; (b) combs with atoms that are not isolated, but only finitely many of this kind (the construction of C2 gives nothing there: if only finitely many nodes of T have infinitely many children, then T has an infinite branch if and only if for some node t the part of T after t is infinite and finitely branching, and this is a Borel condition); (c) purely atomic measures with infinitely many atoms, some of them not isolated: for them the comb says nothing beyond the equation, and C2 does not apply, because its combs carry densities; (d) natural conditions that are not Borel; (e) the set of all balanced embeddings of a comb, if there are several; (f) geometric conditions on the support. The question "for which positive measures" is then answered by a list, and C2 is the reason why the list keeps the equation at the atoms.

**Remark (isolated atoms; own, written during this audit, checked by nobody else).** *Let K_iso be the set of all c = (H,tau,J) in K_T with J bounded above for which every atom is isolated, that is, a class of some level. The set of all c in K_iso with a balanced embedding is a Borel subset of K.* [K_T and K_iso are Borel, because they are given by conditions for almost all arguments.] So the heuristic sentence in 9.3 (2) is correct and can be proved. Proof: (1) Let J <= B. For u > B there is one class only, so every embedding is there an injective holomorphic function of q = e^(u+iv), and up to a map az+b it is normalized: Z = q+O(1/q) at oo. By Koebe's theorem all normalized embeddings satisfy |Z(u,v)| <= 2e^(max(u,B+1)) a.e. (2) Let P be the set of the pairs (c,Z), c in K_T, J <= B, Z a normalized embedding of c. If (c_n,Z_n) are in P and c_n -> c, c in K_T, then a subsequence of Z_n converges a.e. to a normalized embedding of c. This is [Co], Lemma 5.1 together with the proof of Theorem 1.5 (a) in Section 8.4, which uses only H_n -> H, tau_n -> tau, J_n -> J, the uniform bounds and e_n o tau_n = e_n. So P is closed in {c in K_T : J <= B} x L^0, its sections are compact, and the pairs with Z balanced form a Borel subset of P. (3) At an isolated atom Z = x_j+alp q_j+bet_j q_j^2+..., and balance is bet_j = 0 ([Co], Proposition 1.11). bet_j is a continuous function on the section over c. So for c in K_iso the normalized balanced embeddings form a compact set. A Borel set with compact sections has a Borel projection (Novikov; Kechris, Section 28). Take the union over B in N. QED

## 5. What was not checked

- [Co] = paper/cauchy-combs is used as final; I read the statements and the proofs that are quoted here (Lemma 5.1, Section 8.4, Lemma 10.1, proof of Theorem 1.6 (c), Section 12), not the others.
- Parts 4, 5, 7, 8: see 3.5. I found no error there, but the detailed report on them is the one of the other auditor.
- Standard facts: uniformization, van Kampen, Koebe, Herglotz' formula, removability and Weyl's lemma, capacity under bi-Lipschitz maps, the line is not thin at its points, trees with an infinite branch are not Borel (Kechris 27.1).
- The numerical tests use milder constants than Section 1: they check formulas and signs, not the size of C_0.

## 6. Relation to the question of the sheet; novelty

*Sheet and paper.* The sheet names as open which combs with atoms have an embedding that satisfies the equation at all atoms; [Co], Section 12.2, says "we do not know a condition on (H,tau,J) alone that tells whether there is a balanced embedding". C2 answers this for the class of all combs with atoms: there is no Borel condition. Whether this changes the label is for the coordinator to decide; C2 does not by itself give a criterion, it shows that for combs with infinitely many atoms that are not isolated no better kind of answer than the present one can be expected. For complex measures the text claims nothing (9.3 (4)).
*Novelty.* One short search (30 December 2026). The method (Borel map from trees) is standard in descriptive set theory; in complex analysis the nearest results are Bishop, Conformal removability is hard (EMS Surv. Math. Sci. 2026: the conformally removable compact sets are not a Borel set) and item (E)(a) of the sheet (compact sets that carry positive solutions without atoms). There the objects are compact sets; I found no result of this kind for equilibrium equations of point charges, for infinitely many equations for the second coefficients of univalent functions, or for combs. The mechanism of C2 (second coefficient at an atom = - own hole + holes of the children, so that a demand 1 has to be passed on for ever) is new as far as I can tell.
