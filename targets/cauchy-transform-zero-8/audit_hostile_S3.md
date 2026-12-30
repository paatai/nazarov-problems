Curated by Paata Ivanisvili

# Hostile audit of N054, second text, part S3: Sections 3.4 to 3.6 and Theorem 5(d), first sentence, of `n054_C2_audit_version/constructor_2.md`

Started: 2026-12-30 12:42 PST. Hostile auditor (the same as for part R4 of the first text). No other report on this text is read.

## 0. Verdicts

* **3.4 (A): VALID.**
* **3.4 (B) (a.e. half-orbit that stays in M_+ tends to an atom): the statement is true, the proof has a GAP** for recurrent orbits inside of M_+ (their flux through the small circles tends to 0 without a contradiction). Repaired: F2 (Poincare-Bendixson in S_n). Theorem 5 does not depend on this case.
* **3.4 (C), (D) (atoms are ends in the sense of Definition 5, flux t_0 = 2 pi abs(Re m_j), shift a_0 = -+2 pi Im m_j): VALID WITH FIXES** F1 (choice of the radii, so that the circles are not covered by other discs) and F3 (reasons in (D)).
* **3.4 (E), condition (N_e), sum C_j < oo: VALID.**
* **(S), (P) for the surface with ends: VALID** (relative to 3.1, 3.2 and [1], 3.9, 3.10).
* **No other ends: VALID**, but not said in the text; F5 (a).
* **3.5 (uniqueness): VALID WITH FIX F4** (the radii must not be chosen after phi', since theta is already fixed; the flux bound can be had for the old radii).
* **3.6 (Theorem 4 (a), (b) for solutions off their atoms): VALID.**
* **Theorem 5 (d), first sentence: VALID**, relative to F1-F7 of my report on part R4; no step of the proof of Theorem 3 uses finite area or (N). F5 (b) adds why the result is an item.
* No fatal point; no alarm file.

## 1. Table: step - what I checked - result

### 1.1 Section 3.4, (A) to (C) (interim, saved step by step)

| step | what I checked | result |
|---|---|---|
| sign of the flux | outward flux density of phi through a curve is Im(F dz); for F = m/(z-x) this is Re m d alpha; Re m < 0: inward | correct |
| **flux at c_{j,i}** | the lower bound "enter with the flux 2 pi abs(Re m_j) up to e_{j,i}" is known from 3.1 (4) only for the part of c_{j,i} that is not covered by other discs B_{l,i}; Lemma 13 does not exclude that c_{j,i} is covered (rho_{l,i} for l > j is not compared with rho_{j,i}) | true for i >= i(j) after a better choice of the radii: F1 |
| (A) | flux that leaves <= e, that meets E <= 2 pi e, that goes to other circles c_{l,i'} <= C abs(nu)(B\{x_j}) + o(1); Fatou for "infinitely many i'"; Borel-Cantelli for "leaves B_{j,i'} again". h that start in a disc B_{l,i'}: flux -> 0. All h have exactly one last entrance, so their flux is well defined | correct, all l and i (only upper bounds) |
| **(B)** | "flux of the half-orbits" does not depend on i only for orbits that have a cross-section (which are met once). For a *recurrent* set of orbits inside of M_+ the entrances at the circles of level i have a flux <= C 2^{-i} for every i without any contradiction | **gap for recurrent orbits**; (B) is true, F2 gives the proof; Theorem 5 does not need this case |
| (C) | flux of A*_j is t_j (upper bound: last entrance; lower bound: F1 and (A)); the cut parts lie in disjoint discs; (B) is used only for orbits with one end in an atom, there the argument of the text is complete | correct after F1 |

### 1.2 Section 3.4, (D): A_j is an end with the residue m_j

| step | what I checked | result |
|---|---|---|
| t_0, a_0, signs | W = m log(z-x): psi_{t'}x = phi_{a'}x iff it'-a' in 2 pi i m Z; t' > 0 gives m = -(t'+ia')/2 pi for Re m < 0 and m = (t'+ia')/2 pi for Re m > 0, in both cases with psi_{t'}x = phi_{a'}x | correct |
| pieces of k_s up to the first return, exit or charge | disjoint for different s; those that end at charges in B\{x_j} have s in a set of measure <= C e (this includes the small atoms, psi-lines end at them with the flux 2 pi abs(Im m_l^n)) | correct |
| k_s(t) = l'(s') | closed curve k_s, l', l, arc of c in the simply connected domain D_0 = int B\(l u {x_j}): it is simple, because k_s is a cross-cut of D_0 and is crossed by l' in one direction only; so t = flux through the arc + O(e), abs(s-s') <= 2 pi abs(m)+O(e) | correct |
| k_s does not come to c | the same with the arc of c only, s > C_1 | correct |
| "each of these lines meets the set ... in an interval of length <= 1+Ce, by Cauchy's theorem" | Cauchy's theorem alone is not enough (a line could meet the same k_s twice around a small charge, or leave the strip and come back). True, since k_s is a cross-cut of D_0: each line meets each k_s at most once, and ds is preserved | correct, reason to be added: F3 (it even gives C e instead of C e^{1/2}) |
| first return | k_s leaves l to the left and comes back from the right, so the curve crosses l once and separates c from x_j; clockwise; it'-a' = -2 pi i m+O(e) | correct |
| lines in Ee cross once | they pass from outside to inside, always in the same direction | correct |
| from S_n to M | "most points are on lines in Ee at a parameter > C_1": by Z_n^{-1} -> Z^{-1} for Omega_{i'}, i' large (proof of Lemma 7), the F_n-line through x comes from c without a charge in between; the bound for unit intervals of l passes to U_S = phi_S A_j\phi_{S+1}A_j by averaging over phi_a, 0 <= a <= 1; Lemma 8 for the pairs (x,x), (x,y) in bounded windows | correct, two lines to be added (F3) |
| exactly once | flux through psi_{[0,t']}x is t' <= t_0+C e, at least once up to C e | correct |
| del-loops where arcs and atoms accumulate | all of them enter only through abs(nu)(B\{x_j}) <= e_{j,i} = 2^{-i-j} abs(m_j); for given del the exceptional measure has limsup <= C e_{j,i}^{1/2} for every i, so it is 0 | correct |
| backward ends via -nu | gives psi_{-t'}x = phi_{-a'}x; with y = psi_{-t'}x this is psi_{t'}y = phi_{a'}y, the same loop; x -> y is injective and preserves mu up to O(e) | correct (one line, F3) |

*Numerical test (my own code).* F = sum m_l/(z-x_l), m_0 = -+(1+0.55i) at 0, 26 atoms of masses about 0.03*2^{-k} at distances 0.6*0.75^k (accumulating), one far atom that makes the total mass 0. First return of the psi-line to the phi-line, 8 phi-lines, abs(z) = 0.3 ... 0.001, i.e. inside of the accumulation region: for Re m_0 < 0 48 of 48 points return, max of abs(t'-t_0)+abs(a'-a_0) is 1.5e-2 at abs(z) = 0.3 (relative charge e = 2.6e-2) and falls to 1e-4 (step size error). For Re m_0 > 0 32 of 48 points return near (t_0,a_0) (largest deviation 3.3e-2 at abs(z) = 0.03, where the loop reaches out to abs(z) about 0.4; 1e-4 for abs(z) <= 0.003); the other 16 (abs(z) = 0.3 and 0.1) have abs(s) < a_0, so that the point phi_{a_0}x is not on the recorded piece of the line: this is the restriction S > C_1 in the text and not a counterexample. Both sign conventions of Definition 5 are confirmed.

### 1.3 Section 3.4 (E), (S) and (P) for the surface with ends, no other ends

| step | what I checked | result |
|---|---|---|
| cut-off W | Lemma 2(b) of [1] needs only nu^Om = density on a rectifiable set and nu^Om(C) = 0, not that nu^Om is a solution | correct |
| jumps of 1_{A^i} over Omega_i | co-area along the lines: at most 2 int abs(grad W) abs(F^Om) dA integrated over the levels; W(Z) is absolutely continuous through the points of E, too | correct, <= C/i |
| **partition of the other jumps, sum C_j < oo** | they lie at the ends of the lines of Omega_i on c_{j,i}\union_{l not j}B_{l,i}, each one belongs to exactly one j; variation on both sheets, for phi and psi: <= 4 int_{c_{j,i}} abs(F) abs(dz) <= C abs(m_j), independent of i; sum_j abs(m_j) <= norm(nu) | correct |
| mu(A^i) < oo, 1_{A^i} -> 1, V_{i,j} | mu(A^i) <= 2 int_{W>0} abs(F^Om)^2; the discs have total area -> 0; diam V_{i,j} <= 4 rho_{j,i} -> 0 for each j | correct |
| every atom has an end, with the sign | j runs through all of J; Re m_j not 0 by the choice of theta | correct |
| **no other ends** | for any end A' the argument "m'_j = m_j" in 1.4 gives m' = nu({x'}), and abs(Re m') = t_0'/2 pi > 0; so x' is one of the atoms x_j, m' = m_j, and by (C) A' consists of the same half-orbits as A_j up to their beginnings. (Disjointness must not be used here: a long forward end can overlap with a backward end on orbits that run from atom to atom) | correct; the text does not say it: F5 |
| (S) | typical x_0, l, om given; i so large that phi_{[-l-1,l+1]}x_0 is over Omega_i, then k, r, n. The circles inside of the thin strips are charges of nu_n^Om and are counted in Lam_n, so few orbits of psi^n end there | correct (relative to 3.1, 3.2 and [1], 3.9) |
| (P) | orbits of S_n reach the poles only in infinite time, so all segments exist; Lemma 8 in bounded windows; genus 0 in S^2 minus poles | correct |
| Var_phi(eps) = 2 int_E 2 pi abs(Re g) ds (3.3, and [1], 3.10) | every point of E is passed twice, each time with the flux pi abs(Re g) ds: Var_phi(eps) = 2 pi int_E abs(Re g) ds, in agreement with nu = (1/2pi)(D_phi+iD_psi)1_{M_+} | factor 2 too large, only finiteness is used: cosmetic |

### 1.4 Section 3.5 (uniqueness)

| step | what I checked | result |
|---|---|---|
| (a) | the count of the visits to E uses only the limits in 3.1 on compact sets J in E; atoms are not in E; sum over J of abs(nu)(J) is finite | correct |
| **3.2 for phi'** | the flux of phi' through c_{j,i} is known only for a.e. radius. The text wants to choose the radii after phi' is given; but the exceptional set of directions in 3.1 depends on the radii, and theta is already fixed | **order of the choices not admissible**; repaired without a new choice: F4 |
| (b), (c) in Omega_i | D^_n may contain discs B_{l,i}; phi'_a x is over Omega_i for 0 <= a <= a_1, so it cannot enter them; F_n^Om -> F^Om in L^2(A_{j,n}); (3.1) replaces 3.7 | correct |
| (d) near an end | an infinite line is followed for all a > 0; phi'_a x = phi_a x on [0,l] as soon as both pieces are over Omega_i | correct |
| (e) | the open intervals on which phi' runs through a line may be infinite; by (a) they do not accumulate; at the points of E nothing changes | correct |
| other items (M',...) | nu(C) = 0, so oo is not an end point and Z' is a.e. finite; (1.6), 1.3 give the isomorphism; (P) of M' is not needed | correct |
| nu(C) not 0 | Lemma 11 with one fixed L, L^{-1}(oo) not an atom of nu^ | correct |

### 1.5 Theorem 5 (d), first sentence

| place in [1], Section 4 | is finite area or (N) used? | result |
|---|---|---|
| 4.1 | only kap = k_0 mu, a probability measure. "(S) with 0 in T, 0 in Sig for kap-most x": dominated convergence with the density k_0(phi_s psi_t x), fine for sigma-finite mu. Orbits that run into a cylinder: k_0(phi_. x) in L^1(R), so the mass of the end pieces tends to 0 and m_n(x) to a positive number; closed orbits around a cylinder: F3 of my report R4 | no |
| 4.2, 4.3 | normalization with kap_n; (4.2) is an estimate by the energy 8 pi, for all of M; compactness in L^2(kap) | no |
| 4.4, 4.5 | Fatou on M; local statements | no |
| 4.6 | {Z = z} is invariant; full measure is excluded by int Z dkap = 0 | no |

So Theorem 3 survives infinite cylinders and infinitely many of them: VALID, with the fixes F1-F7 of my report on part R4 (I have not seen their final form in constructor_1_v2.md). Test: X = infinite cylinder (two ends, F = m/(z-x_1)-m/(z-x_2)): Z = exp, int abs(Z_phi)^2 dmu = 8 pi. To get an *item* one also needs (N_e) for the new Z: F5.

### 1.6 Section 3.6, rest (Theorem 4 (a), (b) for solutions off their atoms)

| step | what I checked | result |
|---|---|---|
| reduction to nu(C) = nu'(C) = 0 | one L with L^{-1}(oo) no atom of nu^, nu'^; both squares get the factor L'^{-2} | correct |
| same flows | 3.5 with (phi',psi') = flows of the item of nu', theta outside of both countable sets | correct |
| converse: eps' = sig(Z)eps | n_phi(eps')+n_psi(eps') has a finite integral over A_j, so (1.1) gives loops without jumps (the integrals are >= 1 if there is a jump) and half-orbits with finitely many jumps; a.e. half-orbit crosses the loops c_i, i >= i_0, so the sign is the same on almost all of them; iota A_j is a backward end with (t_0,a_0) unchanged, residue -m_j | correct |
| (b) | U does not meet supp nu, so it contains no end point and no jump | correct |

## 2. Issues and fixes (exact texts)

No fatal point. F1, F2, F4 are *to be fixed*, F3 and F5 are reasons to be added, the rest is cosmetic.

**F1 (Lemma 13 and first lines of 3.4: circles covered by other discs).** Add to Lemma 13: "The radii are chosen one after the other, with rho_l < dist(x_l, c_1 u ... u c_{l-1}) [for a.e. choice of rho_1,...,rho_{l-1} no x_l is on these circles]. So the circles are pairwise disjoint, and for j < l either B_l is in the interior of B_j or B_l and B_j are disjoint." Add in 3.4 before "So if Re m_j < 0": "If c_{j,i} meets a disc B_{l,i}, l not j, then B_{j,i} is contained in B_{l,i} and abs(m_j) <= abs(nu)(B_{l,i}\{x_l}) <= 2^{-i-l}abs(m_l). For i >= i(j) this is false for all l; so c_{j,i} does not meet other discs of Omega_i, and by 3.1 (4) the flux of the lines of Omega_i that end at (start at) c_{j,i} is the integral of (Im(F dz))^- (of (Im(F dz))^+) over c_{j,i}." *Used in:* (C), lower bound of the flux of A*_j, hence t_0 = 2 pi abs(Re m_j). In (A) and (B) only upper bounds are needed; there all l and i are allowed. In (A) add: "(The h that start at points of c_{j,i} in a disc B_{l,i'}, l not j, have a flux that tends to 0 as i' -> oo.)"

**F2 (complete proof of (B)).** Replace the proof by: "Let R be the set of the x in M_+ with phi_s x in M_+ for all s > 0 for which the claim is false. A line of Omega_i that contains a point of R has finite length (3.1) and does not end at E; so it ends at a circle c_{l,i} and enters B_{l,i}. By (A), and by the first remarks if Re m_l > 0, the flux of these lines is at most f_i = C sum_l e_{l,i} -> 0.
(1) *Let Y in R, mu(Y) < oo, such that no orbit of phi spends more than the time 1 in Y (closed orbits: in one period). Then mu(Y) = 0:* by (3.1) the part of Y over Omega_i has a measure <= f_i. With Y in R\phi_1 R we get phi_1 R = R up to a null set; so a.e. orbit that meets R is contained in M_+. In the same way the closed orbits in R and the dissipative part of phi on R are null sets, since otherwise they would contain such a Y with mu(Y) > 0. So phi is conservative on R: for G in R with mu(G) > 0 a.e. point of G comes back to G at arbitrarily large times.
(2) *Suppose mu(R) > 0.* Let x be a typical point of R, r small, T as in (S), G = {t in T : 0 < t < r, psi_t x in R}; |G| > 0, and psi_{[0,r]}x is in M_+. By (S2) and (1), applied to phi_{(0,del)}psi_{G'}x, for every G' in G with |G'| > 0: for a.e. t in G' the orbit of psi_t x meets psi_{G'}x at arbitrarily large times. (*) Let t_1 be such a point for G' = G and a point of density of G, y = psi_{t_1}x. So phi_a y = psi_{t_2}x with a > 0, t_2 not t_1. By Lemma 8 phi_{[0,a]}y meets the piece of the orbit of psi between these two points only finitely often; let phi_{a_1}y = psi_{t_3}x be the first of these points after y, k the piece of the orbit of psi between y and psi_{t_3}x. Then phi_{[0,a_1]}y and k form a simple closed curve in M_+. By Lemma 8 for the two orbits through y (as in [1], 3.10 (P)), for large n the orbits of phi^n, psi^n through y contain a simple closed curve c_n of the same kind in the sheet +, with nearly the same parameters. In C it is a Jordan curve that consists of a piece of an F_n-line and of a piece k_n of a line of psi^n. F_n-lines do not cross the first piece, and they cross k_n only from its left to its right side. *So no F_n-line meets k_n twice.* But G' = {t in G between t_1 and t_3} has positive measure; by (*) for a.e. t in G' the orbit of phi through psi_t x is in k at the times 0 and a(t) > 0, and in M_+ in between; by Lemma 8 for large n the F_n-line through psi_t x meets k_n near these two times. This is a contradiction. QED"
*What depends on it:* only the statement (B). In (C) and in Theorem 5 only orbits with one end in an atom occur; they form a dissipative set, and for them (1) (or the text) is a complete proof.

**F3 ((D), three reasons).** (a) Replace the sentences from "The phi^n-lines in B that do not come from c start at charges in B" to "so the measure of the set of these s is at most C e/e^{1/2}" by: "*k_s comes back to l:* otherwise it would stay for all times in the simply connected domain int B\(l u {x_j}), in the sheet +, without meeting a charge or tending to another atom; as S_n has no closed orbits and no saddle connections in the direction of psi^n, it would tend to x_j (all s but finitely many). But near x_j an orbit of psi^n that tends to x_j meets every orbit of phi^n that ends there, because Re m_j^n is not 0." Then the formula at the first return holds for all s in (S,S+1) but a set of measure <= C e (instead of C e^{1/2}). [If the old text is kept: "each of these lines meets each k_s at most once, since k_s is a cross-cut of this domain and is crossed in one direction only, and (s,t) are flat coordinates; so it meets the set in a set of length <= 1." Cauchy's theorem alone does not give this.]
(b) After "at a parameter s > C_1" add: "[Let U_S = phi_S A_j\phi_{S+1}A_j. Since Z_n^{-1} -> Z^{-1} in measure for Omega_{i'}, i' large (proof of Lemma 7), for most x in U_S the F_n-line through Z(x) has nearly the same past as the orbit of x, without a charge; so it comes from c, unless the half-orbit of x in A_j begins in B; those have a flux <= C e. Let N_n be the set of the points l(s), l in Ee, s > C_1, for which the claim is false; it has a measure <= C e on every piece of length 1 of l. As phi^n_a preserves the measure and phi^n_a -> phi_a, mu(U_S n N_n) <= int_0^1 mu{x in phi_{S-1}A_j\phi_{S+1}A_j : phi^n_a x in N_n}da+o(1) <= C e(1+2t_0)+o(1).]"
(c) At "(for Re m_j > 0 we apply the following to -nu ...)" add: "This gives psi_{-t'}x = phi_{-a'}x; for y = psi_{-t'}x it means psi_{t'}y = phi_{a'}y with the same closed curve, and x -> y is injective and preserves mu up to C e."

**F4 (3.5, the flux of phi' and the order of the choices).** Replace "the proof used only |Z_{phi'}| = 1/|F| ... since they are limits of phi^n, psi^n.]" by: "In the proof let Y_{j,i} be the set of the x with Z(x) not in union_l B_{l,i_0} for which phi'_a x is over B_{j,i} for some a in (0,l), and del the flux of phi' at the first entrances into B_{j,i} after a point outside of B_{j,i_0}. So mu(Y_{j,i}) <= l del. With rho = rho_{j,i} the orbit crosses all circles |z-x_j| = rho', rho < rho' < 2rho, before such an entrance; so by Banach's formula
 del <= rho^{-1} int_{rho < |Z-x_j| < 2rho}|Z_{phi'}|dmu = 2 rho^{-1} int_{rho < |z-x_j| < 2rho}|F|dA <= C(|m_j|+I_j(nu-m_j del_{x_j},rho)) <= C|m_j|,
if in Lemma 13 the radii are taken so small that also I_j(nu-m_j del_{x_j},rho_j) <= |m_j|. The rest of the proof uses only |Z_{phi'}| = 1/|F|." *Reason:* the radii may not be chosen after phi': the exceptional directions of 3.1 depend on the radii, theta is fixed before phi', and for new radii (3.1) is not known for this theta.

**F5 (two sentences).** (a) At the end of 3.4: "*There are no other ends:* let A' be an end of the item, x' its end point, m' its residue, t_0' its flux. The proof of m'_j = m_j in 1.4, applied to the loops of A', gives m' = nu({x'}). As |Re m'| = t_0'/2 pi > 0, x' is an atom of nu; so x' = x_j and m' = m_j for some j. Hence A' has the same direction and the same flux t_j as A_j. By (C) all half-orbits in M_+ that tend to x_j in this direction have together the flux t_j; so A' and A_j consist of the same half-orbits up to their beginnings." (b) In 3.6 after the first sentence: "If the surface has ends A_j for which (N_e) holds in the form of 5.1 (the part j of the jumps of 1_{A^k} lies on the deep side of a loop c_{j,q} of A_j, q = q(k,j) -> oo as k -> oo), then the embedding Z of Theorem 3 satisfies (N_e) with V_{k,j} = the disc of Z(c_{j,q(k,j)}) (Lemma 10); so (M,iota,eps,Z) is an item for every branch eps (its sign at the ends: as for eps' below)."

**Cosmetic.** (i) Var_phi(eps) = 2 pi int_E |Re g|ds, Var_psi(eps) = 2 pi int_E |Im g|ds (3.3, and [1], 3.10): the text has twice this. (ii) "for all x but a part C e^{1/2}+o(1)" becomes C e+o(1) with F3 (a). (iii) 5.2 (iv), "the lines start on E or at atoms and end at oo", uses (B) for all half-orbits, so F2.

*Order of the constants, as I read it with the fixes:* nu, L; radii rho_{j,i} for all i, j (F1, F4); three kinds of countable sets of directions for all Omega_i; theta; subsequence of n; M, phi, psi. Ends: del; i; S; n. (S): x_0, l, om; i; k; r; n. Uniqueness: phi', psi'; l, i_0; i. This order is consistent.

## 3. The points that decide the validity (own derivation)

1. *Loops around an atom at which arcs and atoms accumulate.* Fix B = B_{j,i}. In S_n, sheet +, let l be a line of phi^n from c to x_j and let k_s start on its left side at l(s), s > 2 pi abs(m)+1. Three things can happen: k_s meets a charge in B\{x_j} (measure of these s <= 2 pi abs(nu_n)(B\{x_j}) <= C e, whatever the charges are); k_s reaches c (impossible: the closed curve l([0,s]), k_s, arc of c encloses only charges <= 2e, so s <= 2 pi abs(m)+O(e)); k_s comes back to l, then from the right. In the last case k_s([0,t']) and the piece of l are a Jordan curve that separates c from x_j, and it'-a' = -2 pi i nu_n(inside) = -2 pi i m_j+O(e). Nothing about the number or the position of the small atoms and arcs is used, only e = 2^{-i-j} abs(m_j). Then n -> oo by Lemma 8, S -> oo, i -> oo.
2. *(N_e) with sum C_j < oo.* On c_{j,i} the integral of abs(F) abs(dz) is at most (2 pi+2^{-i-j}) abs(m_j), for all i. So the orbits of phi, psi cross c_{j,i} with a flux <= C abs(m_j), independent of i, and sum_j abs(m_j) <= norm(nu). The cut-off W at the level i costs at most C/i. This is all.
3. *Uniqueness.* An end is an infinite line, and the second flow follows it for ever, as soon as it is over Omega_i up to the time l. The only new danger are orbits that run into small discs B_{j,i} in a bounded time; the length-area estimate del <= 4 pi l/log(rho_{j,i_0}/rho_{j,i}) excludes them for phi, and for phi', too, if the flux bound C abs(m_j) (needed for the sum over j) is taken from F4.

## 4. Attempts to refute

* *Atoms only, dense in the plane.* Every sum_j m_j del_{x_j} with sum abs(m_j) < oo and sum m_j = 0 is a solution off its atoms; E is empty, eps is constant on each sheet, all orbits stay in M_+ for ever. (C) works: every A*_j has the flux 2 pi abs(Re m_j), all orbits are cut. (B) is then the statement that a.e. orbit runs from an atom to an atom; here the proof in the text is not sufficient (F2).
* *Two atoms m, -m:* X is a cylinder, one forward and one backward end with the same (t_0,a_0), residues of opposite sign, disjoint after the cut in (C). Correct.
* *A small atom inside of the disc of a large one, large i:* excluded by abs(m_j) <= 2^{-i-l} abs(m_l) (F1).
* *An end that no A_j sees:* its residue would be nu({x'}) = 0 (F5).
* *A second flow that uses the freedom at the ends:* at an end no orbit comes back, so there is nothing to choose; at E the argument (e) is local.
* *Signs of t_0, a_0, residues:* numerical test in 1.2, both signs of Re m.
* *Theorem 3 on an infinite cylinder and on a surface with infinitely many cylinders:* no step uses finite area (table 1.5).

*Not checked:* Sections 0 to 2 and 3.1 to 3.3 (taken as given; I used Lemma 13, (3.1), the claim in 3.2, Lemma 10 and 1.4), Lemma 9 of [1] away from the ends (part R3), the final text of constructor_1_v2.md. F1 to F5 are mine and have not been read by anybody else; F2 and F4 are the ones that need a second reader.

## 5. The question of the source, and credit

*Does this answer the question?* The question is to describe the finite measures with C(nu) = 0 |nu|-a.e. My part gives: the atoms of nu^ are exactly the ends of the surface, with the masses as residues, and nu determines its item. What remains is said correctly on the first page: at every atom in C the equation (0.2) is a condition on the embedding; it is not decided which surfaces with two or more ends have a balanced embedding, and the embeddings of a given surface are not described. A status decision has to take this into account for measures with atoms.

*Credit (a short search only, two queries).* That a double pole of a quadratic differential is the end of a half-infinite cylinder whose circumference and direction are given by the residue is classical (Strebel; see also Gendron and Tahar, arXiv:1705.03240). The connection between measures with an algebraic Cauchy transform and quadratic differentials is known for finitely many arcs and atoms (Shapiro, Takemura, Tater; Martinez-Finkelshtein, Rakhmanov; Bogvad, Shapiro, Enseign. Math. 62 (2016)). I found nothing for arbitrary finite complex measures or for surfaces of this measure theoretic kind with infinitely many ends.
