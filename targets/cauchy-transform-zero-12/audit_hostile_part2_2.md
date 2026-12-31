Curated by Paata Ivanisvili

# N054, isolated ends, second part, Section 12 (positive measures, combs): hostile audit 2

Audited file: `n054_ends2_audit_version/constructor_A_ends2.md`, md5 8b515a07d0629d0427ae4e7ab666f529 (checked), **Section 12** only. Quoted there: [E] = constructor_A_ends.md (same folder), [Co] = text on combs, [1], [2], [B1], [B2]. Sections 8 to 11 are read for their statements and for the question whether they apply to M_c; their proofs belong to another auditor. Audit: 30 December 2026, 20:34 to 20:59 PT. No blind report and no other audit report on this text was read.

## 0. Verdict table

| Part | Verdict | Remarks |
|---|---|---|
| 12.1, definition of M_c | **VALID** | version of the flows: one sentence, issue 3 |
| Lemma 14: (S) along phi and psi, L' = 0 a.e. | **VALID WITH FIXES** | (S) is true; the sets T, Sig must be cut at the ends of the window, otherwise "small flux" in (S3) fails, issue 1 |
| Lemma 14: connected, eps, (N_e), residues m_j and -m | **VALID** | |
| Lemma 15: embeddings of c = embeddings of M_c with x_0 at oo; "balanced" | **VALID** | |
| 12.2: replacement of (P) | **VALID WITH FIXES** | closed orbits of psi must be admitted as polygons; crossings are points of differentiability, issue 2 |
| Theorem E6 (a), one isolated atom: \|p+p'\| <= p-p' | **VALID** | J bounded or not; agrees with direct computation, Section 4 |
| Theorem E6 (b), any number of isolated atoms | **VALID** | first sentence also proved in another way, 3.5 |
| Theorem E6 (c), Borel | **VALID** | also proved in another way, 3.5; wording, issue 6 |
| Lemma 16 and its consequences | **VALID** | a simpler explicit form for combs: issue 5 |
| Remarks 12.5 | **VALID** | in (1) add "in the normalization Z = q_1+O(q_1^2)" |
| Sections 8 to 11 for M_c | applicable | with the fixes of issue 2; their proofs were not audited here |

**Nothing is wrong in the statements of Section 12, and there is no gap that is not closed in Section 2 below. Two texts have to be corrected (issues 1 and 2).**

*The seven points of attack.* (1) Correct: dL is singular; the sheet -1, the levels with J = a > H and the folds make no trouble; only the window in (S3) needs the cut (3.1, issue 1). (2) Correct (3.2). (3) Correct after the addition on closed orbits (3.3, issue 2). (4) Correct: Theorem E2 needs isolation of A_1 only; for combs no mass is lost at oo, with an explicit bound (3.4, 3.5). (5) Correct (3.6). (6) Nothing is lost; for combs with an atom the words "up to an additive constant" can even be deleted (issue 4). (7) The criterion agrees with direct computation: for 16 finite combs (atom and density on one or two arcs, one or two levels, with and without symmetry), and for free holes, where the disc has a positive radius (Section 4).

## 1. Table: step - checked - result

**20:44 PT. First complete reading of Section 12; the quoted definitions and lemmas were read at the source** ([1] = target -8, constructor_1.md, Sections 0, 1; [2] = constructor_2.md, Sections 0, 1, 4, 5; [B1], [B2] of target -9; [Co] = paper/cauchy-combs 1.2, Sections 1, 3, 9; [E]).

| Step | Checked | Result |
|---|---|---|
| 12.1, M_c | (M_c,iota): both flows preserve du dv (tau preserves length, psi is a rotation of every class); iota phi_s = phi_{-s} iota, the same for psi; at the fold the direction of psi fits (tau(w) = v_0'-(w-v_0)+o) | OK; the version of the flows (Definition 1 fixes them at every point) is not mentioned |
| Lemma 14, good lines | (12.1) follows from (T) and [Co], Lemma 9.2 (a), (b), (c); J(tau v,tau w) = J(v,w) from (C2) | OK |
| (S1), (S2) along phi | s' = s+2(H(w)-H_0) on the sheet -1, \|t'-t\| <= Cdr; injective, as the classes above H_0+4dr contain P, so they are longer than 2r | OK |
| (S3) along phi | "small flux" is not true for the sets T, Sig of the text, because of the ends s = +-l, t = +-r of the window; true if T, Sig are cut by Cdr there | to be fixed |
| (S) along psi | dL is singular: atoms of dL = values a with \|{J(v_0,.) = a > H}\| > 0, the rest is the image of length under H, and H has the approximate derivative 0 a.e. off A. So \|D_r\| = o(r) for a.e. level | OK; for (S3) the same remark on the ends |
| connected, branch | invariant sets are unions of lines and of classes, J < oo; one jump on every phi-orbit off A, flux \|Sm\A\| | OK |
| ends, (N_e) | A_j: backward end, t_0 = \|A_j\|, a_0 = 0, residue m_j; x_0: forward end, t_0 = 2 pi m, residue -m; loops = closed psi-orbits; jumps of A^k = {\|u\| < k} at the levels k (deep side of the loops of x_0) and -k (\|{H < -k}\A\| -> 0) | OK |
| Lemma 15 | both directions with [Co], Lemmas 3.2, 3.3, [2], Lemma 10, Theorem 5 (a); (E5) from U(Z(u,v)) = u+const | OK |

**20:57 PT. Remaining parts of Section 12, and the use of Sections 8 to 11 for M_c.**

| Step | Checked | Result |
|---|---|---|
| 12.2 (1), (2), (4) | [Co], Theorem 1.5 (a); (1.1), (1.2) of [B1] in the coordinates (u,v); the proofs of [1], Lemmas 0, 1, 1.2, 1.3, of [2], 1.2, 1.3, Lemma 10, Theorem 5 (a), and of [B1], 5.1, 5.2, 5.4 were read with the question "is (P) used?": no | OK |
| 12.2 (3) | crossing numbers with one embedding; closed orbits of psi | OK after issue 2, see 3.3 |
| 12.3, isolated atoms | J >= b off A_j means C_b(v) = A_j; q_j, \|q_j\| < e^{b/m_j}: q(phi_s x) = q e^{s/m_j}, q(psi_t x) = q e^{it/m_j}, mu = m_j^2\|q\|^-2 dA; at x_0 q_0 = e^{-(u+iv)/m} with the residue -m | OK |
| E6 (a) | Theorem E2: exactly two ends, x_1 isolated, eps = 1 on V_+, x_0 any end; by Lemma 15 "x_0 at oo" is what is needed | OK, 3.4 |
| E6 (b) | E3 (b1): EMB compact also for x_0 not isolated, c_j continuous, finite intersections; if I does not contain x_1, take I u {x_1}; I empty: existence | OK, 3.5 |
| E4' for M_c | HH, S_A, K_A (Proposition 13) need [B2], Lemma 3, an embedding with y_1 at oo (L o Z_0), nothing of (P); x_0 isolated for J <= B, eta_00 = 0 | OK |
| E6 (c) | combs: conditions for almost all arguments; ends of the list = atoms and x_0; only (B1) with x_0 at oo; the constant in Lemma 16 is a Borel function of m_1, b | OK, second proof in 3.5 |
| Lemma 16, consequences | side of gam_u, constant, both directions; F_l continuous for convergence a.e. (integrand <= 1); for given L finitely many l | OK, 3.6 |
| 12.5 | (1) from Theorem E2; (2) trivial; (3) nothing claimed | OK |

## 2. Issues, with the exact text of every fix

(20:53 PT) No fatal issue, no gap that is not closed below. No statement of Section 12 changes.

**1. To be fixed (Lemma 14, (S3), "small flux").** In Definition 1 of [1] H is the union of the h_t with |s| < l, and P the union of the k_s with |t| < r. With the sets T, Sig of the text (S3) is false in general, because of the ends of the window. *Example:* on the sheet -1 the point k_s(t) on the line tau(w) is the point h_{t'}(s') with s' = s+2(H(w)-H_0). If H(w) < H_0, then s' < -l for all s in (-l,-l+2(H_0-H(w))), so these points are in P\H, for a set of s of positive measure; the lines w with H(w) < H_0 can have a flux of the order r. In the same way t' >= r for t close to r. *Fix (along phi): replace "Let T = {|t| < r : w(t) in P}, Sig = {|s| < l : |sig_0+s| > 4dr}." by*
> "Let T = {|t| < r-10dr : w(t) in P}, Sig = {|s| < l-4dr : |sig_0+s| > 4dr}; the ends of the window are cut off because of (S3)."

*and the sentence on (S3) by*
> "(S3): Let s be in Sig, |t| < r. If the point k_s(t) lies on the line of h_{t'}, t' in T, it is h_{t'}(s') with |s'-s| <= 2dr, so |s'| < l, and it is in H. Otherwise it lies on a line within 3r of v_0 (of v_0') that is not in P (in tau(P)) or belongs to a w(t') with r-10dr <= |t'| <= r+6dr; all these lines together have a flux <= Cdr. Let t be in T, |s| < l. Then h_t(s) = k_{s'}(t') with |t'| <= |t|+6dr < r, and this is in P, except if |sig_0+s| <= 6dr or |s| >= l-6dr; the orbits of psi on these levels have a flux <= Cdr."

*Fix (along psi): after "|t'-t| <= (1+l/L(u_0-r))|D_r| = o(r)." insert*
> "Call this bound del_r and take T = (-r,r), Sig = {|t| < l-2del_r : v_t not in D_r}. Then every phi_s psi_t x, t in Sig, |s| < r, is a point psi_{t'}phi_s x with |t'| < l; and psi_t phi_s x, |t| < l, |s| < r, is a point phi_s psi_{t_1}x, t_1 in Sig, except on lines of D_r and on lines v_{t_1} with ||t_1|-l| <= 3del_r, together of flux o(r)."

[(S) itself is true for M_c; only the choice of the sets has to be corrected. "Small flux" is not used later for M_c, because 12.2 (2) replaces Lemma 0 of [B1].]

**2. To be fixed (12.2 (3), closed orbits of psi).** "Polygons are taken with sides on orbits of psi that are shorter than the period" excludes the polygons that are needed most: the small loops of ALL ends of M_c are full closed orbits of psi (psi_{t'}x = phi_{a'}x implies a' = 0 and t' = a multiple of the period), and they are used as closed polygons in [E], Lemma 2, Propositions 6 and 10, and in Theorem E3 (a). *Replace this sentence by*
> "Polygons have sides {psi_t y : a <= t <= b} with b-a at most the period; a full closed orbit of psi is a closed polygon with one side and no corner."

*and after "because d_psi Z_0 = i d_phi Z_0 at almost every point of the orbits" insert*
> "[by (0.0) in [1] all crossings of typical polygons are points at which Z_0 is differentiable along both orbits, with the derivatives Z_phi and iZ_phi, not 0; so the local intersection number of the two image curves there is the sign of the crossing]".

**3. Cosmetic (12.1, version of the flows).** Definition 1 fixes the flows at every point. *Add at the end of 12.1:* "[Version of the flows: on every level the class C is identified, up to null sets, with the circle R/|C|Z, on which psi acts everywhere (this adds a null set of points); phi is given by the formula on the set of the complete lines v, tau(v) for v in a set of full length that is invariant under tau, and phi is the identity elsewhere.]"

**4. Optional (Theorem E6, additive constant).** Nothing is lost by "up to an additive constant for H and J": the mass is |Sm|/2pi, and c has at least one atom. *For a comb with an atom the words can be deleted:* let nu be the measure of an embedding, x_1 an atom. The image of nu under z -> a(z-x_1) has the potential U+k(a), k(a) = int(log^+|w|+min(log a,-log|w-x_1|))dnu(w); k is continuous and increasing in a > 0, k(a) -> -oo for a -> 0 and k(a) -> +oo for a -> oo, because nu({x_1}) > 0. So for one a the constant is 0, and c itself is the comb of the image measure. (For combs without atoms the words are needed: H = J = 1, tau(v) = -v.) The criterion is invariant, too: a constant kap multiplies q_1 by e^{kap/m_1}, p and p' by e^{-kap/m_1}; another origin of v' rotates p+p' and leaves p-p' unchanged.

**5. Optional (12.4, a simpler and explicit form of Lemma 16).** Lemma 16 is correct. For combs the potential gives more:
> "**Lemma 16'.** Let Z be an embedding of c with Z = q_1+O(q_1^2) at the atom A_1, isolated at the level b, nu its measure, U its potential, K = (m-m_1)log^+(4e^{-b/m_1}). Then U(Z(u,v)) = u+k_0 with k_0 = int_{w not 0} min(0,log|w|)dnu(w), -K <= k_0 <= 0, and |Z(u,v)| >= e^{(u-K)/m}-1 for a.e. v and all u > H(v). So an embedding h = 1/q_1+O(1) of M_c satisfies h(x_0) = 0 if and only if |h(u,v)| <= 2e^{-(u-K)/m} for a.e. (u,v) in Om with u > K+m.
> *Proof.* U-u is constant (Lemma 15). For z -> 0 U(z) = m_1log|z|+int_{w not 0}(log|w|-log^+|w|)dnu+o(1), and u = m_1log|q_1| = m_1log|z|+o(1). By Koebe's theorem the image of the cylinder contains B(0,e^{b/m_1}/4) and no other charge, so |w| >= e^{b/m_1}/4 for the other charges. Now use U(z) <= m log(1+|z|). QED"

In Theorem E4' eta_00 = 0 can then be replaced by int int_{K+m < u < n} min(1,(|h|-2e^{-(u-K)/m})^+)du dv <= 1/n. *Moreover this bound passes to limits a.e.; so for M_c Theorem E3 (a) at the end x_0 (no loss of compactness at oo, J not bounded) has a second proof that does not use loops.*

**6. Optional (Theorem E6 (c), a short second proof).** See 3.5 below: E6 (c) follows from the compactness (E3 (a), or issue 5 with [Co], Lemma 5.1) and Novikov's theorem on Borel sets with compact sections; Theorems E4', E5 and Lemma 16 are not needed for it. *In the text* the words "M_c is a Borel function of c" should be: "all data can be written as functions on the fixed set R x Sm x {1,-1}, equal to 0 for u <= H(v)".

## 3. The points that decide the validity, with my own derivation

(20:54 PT)

**3.1. (S) along psi (attack point 1).** Fix a typical v_0 and L(u) = |{w : J(v_0,w) < u}|. *Split the circle.* (i) w with J(v_0,w) = a > H(w), a real. For b in (H(w),a) the class C_b(w) has positive length, and by the ultrametric rule (C2) J(v_0,.) = a and H < a a.e. on it. So a.e. w of this kind belongs to a value a that is taken on a set of positive length: the image of length on this part consists of countably many point masses. (ii) w with J(v_0,w) = H(w) real, so w is not in A. H has the approximate derivative 0 at a.e. such w ([Co], Lemma 9.2 (b)), so off a null set H is Lipschitz on countably many pieces with the derivative 0, and the image of this part is carried by a null set of R. (iii) w with J(v_0,w) = -oo (only if v_0 is in A). So dL on R is singular, L'(u_0) = 0 for a.e. u_0, and the two-sided derivative gives |D_r| = L(u_0+r)-L(u_0-r) = o(r). *The parallel orbit.* For |s| < r and v_t not in D_r: v_t is in C_{u_0-r}(v_0), so H(v_t) <= J(v_0,v_t) < u_0-r, and (u_0+s,v_t,1) is on both orbits; the two lengths from v_0 to v_t differ by at most |D_r| per turn, and there are at most 1+l/L(u_0-r) turns. The sheet -1 follows with iota. At the folds nothing happens, because an orbit of psi has no fold and the lines with H(v_t) >= u_0-r are in D_r. *So neither a dense set of levels where classes join nor a dense set of ends disturbs (S), because both have zero speed at a.e. level.* This is correct. What has to be corrected is only the window in (S3) (issue 1).

**3.2. (N_e), residues (attack point 2).** Definition 5 of [2] with a_0 = 0: for x = (u,v,1) psi_{t'}x = x with t' = |C_u(v)|. For v in A_j, u -> -oo: C_u(v) decreases to A_j, backward end, m_j = |A_j|/2pi. For u -> oo: |C_u(v)| -> 2pi m, forward end, residue -m. The jumps of A^k at the level k are on lines v with H(v) < k, and all points (k,v) are on the deep side of the loop of x_0 at a typical level i < k [this side is everything except {(u,w) : u < i, w in C_i}]; so the part C_0 <= 4pi m, no rest. At the level -k: the points (-k,v), v in A_j, are on the deep side of the loops of A_j at levels > -k: C_j = 2|A_j|; the rest is 2|{H < -k}\A| -> 0. Sum C_j < oo. Correct, also for infinitely many atoms and for atoms that are not isolated.

**3.3. Crossing numbers without (P) (attack point 3).** The set on which Z_0 fails to have the derivatives Z_phi, iZ_phi, not 0, along the two orbits is a null set O; by (0.0) in [1] ((S2) only) no crossing of typical orbits is in O. The curves Z_0(Lam), Z_0(Lam') have only the images of the crossings in common ([1], 1.3 and its mixed version, proved with (S), (E1) to (E3)). At a crossing (s,t) -> Z_0(Lam(s))-Z_0(Lam'(t)) has the differential (Z_phi ds', -+iZ_phi dt'), not singular; so its local degree is the sign of the crossing. On S^2 the sum of the local degrees of two closed curves is 0. So the number of crossings of typical closed polygons is 0, and [B1], 2.2 to 2.4, [B2], Lemma 3, (3.2) hold for M_c. Closed orbits of psi are needed as polygons (issue 2); the argument is the same for them. *Is (P) used elsewhere?* I went through [E] and Sections 8 to 11: existence of an embedding ([Co], Theorem 1.5 (a)), Lemma 0 of [B1] (coordinates (u,v)), polygons, side functions and (3.2) as above, nothing else.

**3.4. Theorem E6 (a) (attack point 4).** Hypotheses of Theorem E2 for M_c: (S) (Lemma 14), connected, a branch with (N_e) and exactly the two ends A_1, x_0; A_1 isolated: on {u < b, v in A_1} both flows are the translations of m_1 log q_1, eps = 1 on the sheet 1; x_0 is an end in the sense of Definition 5, and Theorem E1 allows this without isolation. In [E] the end x_2 is used in three places only: the points Z(x_2) in Lemma 2, the sign change of Z^{1/2} along a small loop of x_2 (Propositions 6 and 10), and Z(x_2) = oo for the maps Z_lam. For M_c the loops of x_0 are the classes C_u with large u; a typical line v in A_1 meets such a loop exactly once, so the loop separates 0 from oo for every embedding in EMB. All this is independent of whether J is bounded. So (a) is right. *Consistency:* if A_1 is an arc, Bieberbach's theorem for zeta -> g(4e^{b/m_1}zeta/(1+zeta)^2), Z = g(q_1) ([Co], proof of Proposition 1.11), gives |c(Z)-e^{-b/m_1}/2| <= e^{-b/m_1}/2 for all embeddings (origin of v' at the end of the arc) and c(Z) not 0; so (a) must give |p+p'| > p-p' for all combs whose only atom is one arc. Test 2 confirms it.

**3.5. Compactness at oo, and Theorem E6 (b), (c) in the language of [Co] alone.** Let A_1 be isolated at the level b, and let Z_n be embeddings of c with Z_n = q_1+O(q_1^2). By Lemma 16' (issue 5) U_n(Z_n(u,v)) = u+k_n with -K <= k_n <= 0, K independent of n. So (E5) holds with one constant K, and by [Co], Lemma 2.1 (a) (mass m_1 at 0) and Proposition 3.7 (b) |Z_n(u,v)| <= R(t) for v in the class C_t of A_1, u < t (k_n <= 0); every class of any level is contained in some C_t, because J < oo. So [Co], Lemma 5.1 (with J_n = J), gives a subsequence with Z_n -> Z a.e., (E1) to (E3), (E5) for Z; (E4) follows as in [Co], Section 8.4: off the atoms from e_n o tau = e_n, at the atoms from [Co], Lemma 2.1 (b) and k_n <= 0. At the isolated atoms the injective functions Z_n o q_j^{-1} are locally bounded, so all coefficients converge, and those of Z are not degenerate. *Hence the set of normalized embeddings of c is compact, bet_j/alp_j are continuous on it, for J bounded or not.* This proves (b), first sentence: finitely many atoms at a time are enough. *(c):* the set K_iso of the combs of mass 1 with (C1) to (C6), (T), with at least one atom and all atoms isolated, is a Borel set (conditions for almost all arguments); choose for A_1 the longest atom (the first one, if there are several) and a rational level b, Borel functions of c; extend Z by 0 to {u <= H(v)}. The set of the pairs (c,Z), c in K_iso, Z a normalized embedding with bet_j = 0 for all j, is a Borel set in K_iso x L^0, and all its sections are compact. So its projection is a Borel set (Novikov; Kechris, 28.8, or 18.18). QED [For combs without atoms every embedding is balanced.] So (c) holds, and even more: the set of the balanced combs in K_iso is itself Borel. This confirms the results of 12.3, 12.4 by a way that uses neither (S), (P), polygons nor Theorems E4', E5.

**3.6. Lemma 16 (attack point 5).** Recomputed. *Side of gam_u:* the image O of the cylinder {u < b, v in A_1} with oo is open and connected, contains {|w| > 4e^{-b/m_1}} and does not meet gam_u, u > b; so it lies on the side of oo. If Lam(u) < 2, one side lies in a spherical disc of radius Lam(u) about a point of gam_u, with an area <= pi Lam(u)^2; if this is less than a_0, it is not the side of oo, so it contains 0 = h(x_0) [gam_u separates 0 and oo, because a typical line of A_1 crosses it exactly once], and |h| = tan(dist(0,h)/2) <= tan(Lam(u)) <= 4Lam(u) on gam_u. *Constant:* C = 4pi(2pi m)^2 max(16,lam_0^{-2}), lam_0 = min(1,(a_0/pi)^{1/2}); it depends on m and b/m_1 only. E_l counts one sheet, area of S^2 = 4pi. The direction "(12.2) implies h(x_0) = 0" holds since F_l -> 2pi m min(1,|a|^2). Correct.

## 4. Numerical test on own combs

20:49 PT, folder `n054_ends2_audit_hostile_2_code/`. *Combs (Tests 1 to 5):* mass 1, one level: H = 0 off the atom, J = 0 off A x A, one atom A (one or two arcs), so M_c is {u > 0} x R/2piZ glued along A to {u < 0} x R/|A|; the other arcs are folded once (tau(v) = -v, a measure on the line), or in the pieces of the n-th step of a Cantor set (then the new end points are left as a free border), or not at all (free holes). p and p' are computed *from the comb alone*: Dirichlet's principle (2.2) of [E] for odd functions (antiperiodic traces on u = 0, elements with graded meshes, `combdisc.py`).

**Test 1 (density on two intervals of the line and one isolated atom).** F = (1/z)((z-a)(z+c)/((z-b)(z+d)))^{1/2}, c chosen such that both intervals have the same level. Direct computation: c(Z_0) = -A C(nu)(0)/m_1, C(nu)(0) = (m_1/2)(1/b-1/a+1/c-1/d), log A = lim(log z-(1/m_1)int_a^z F). From the comb: -(p+p') and p-p':

| a, b, c, d | direct c(Z_0) | -(p+p') | p-p' |
|---|---|---|---|
| 1, 2, 1, 2 | 0 | 0.0000000 | -1e-5 |
| 1, 2, 1.0935, 3 | -0.0322720 | -0.0322734 | -1e-5 |
| 1, 4, 0.8872, 2 | 0.0434990 | 0.0435023 | -2e-5 |
| 1, 1.3, 1.4269, 5 | -0.1257321 | -0.1257359 | -1e-5 |

So p = p' up to the error of the discretization (the embedding is unique, [Co], Corollary 1.10), and |p+p'| <= p-p' says p = 0, that is C(nu)(0) = 0; it holds only in the first line. This tests the signs in (0.1), (0.3), Lemma 15 and the natural coordinate.

**Test 2 (one atom, A one arc, one hole).** By [Co], Proposition 1.11, no embedding is balanced. For the free hole the exact disc is known (P = z^{-1/2}, Q by elliptic integrals): m_1 = 0.3: centre 0.32534, radius 0.07131; from the comb 0.32529, 0.07089. For the Cantor foldings of the steps 1 to 5 the radii decrease: 0.0659, 0.0621, 0.0594, 0.0576, 0.0565 (the discs are nested), and always |p+p'| > p-p'. In agreement with Bieberbach's theorem, which gives |c-1/2| <= 1/2 with c not 0.

**Test 3 (one atom, two holes [a,b], [-d,-c]).** Explicit injective maps f_2 o f_1 (Joukowski maps of the outside of the two slits with parameters in [-1,1]) compared with the disc:

| a, b, c, d | c(Z_0) | disc from the comb, real part | \|p+p'\| <= p-p' | explicit maps reach |
|---|---|---|---|---|
| 1, 4, 1.0258, 5 | -0.0093 | -0.1209 to 0.0858 | yes | -0.1054 to 0.0752 |
| 1, 4, 1.0569, 7 | -0.0203 | -0.1584 to 0.0761 | yes | -0.1331 to 0.0654 |
| 1, 1.5, 1.0628, 1.8 | -0.0213 | -0.0420 to -0.0075 | no | -0.0416 to -0.0077 |
| 1, 1.5, 1.2109, 3 | -0.0680 | -0.1152 to -0.0537 | no | -0.1128 to -0.0538 |

In the first two lines Z_0 is not balanced, but other embeddings are, as the criterion says; in the last two lines no map reaches 0. With Cantor foldings (steps 3, 4) in both holes the discs are a little smaller and the answers are the same.

**Test 4 (transition).** For a = 1, b = 1.5 and d = 1.5, 1.8, 2.2, 2.6, 3, 4 the criterion and the explicit maps give the same answer in every case (yes only for d = 1.5; for d = 4: disc -0.1524 to -0.0725, explicit maps -0.1471 to -0.0727).

**Test 5 (no symmetry, complex p and p').** A = two arcs of different lengths l1, l2; the measure lives on two curved arcs, F = (1/z)((z-a)/(z-c))^{1/2}((z-b)/(z-d))^{1/2} with a = 1 and complex b, c, d (Newton's method for the periods). Direct c(Z_0) against -(p+p') from the comb:

| l1/l2 | direct c(Z_0) | -(p+p') | p-p' (folded once) | p-p' (free holes) |
|---|---|---|---|---|
| 0.600 | 0.024208-0.137762i | 0.024206-0.137761i | -2e-5 | 0.04496, imaginary part 1e-16 |
| 0.333 | 0.157563-0.192837i | 0.157561-0.192837i | -2e-5 | 0.04217, imaginary part 1e-16 |
| 0.429 | 0.163817-0.161576i | 0.163819-0.161574i | -2e-5 | 0.06335, imaginary part 1e-16 |

p-p' is real and >= 0, as Theorem E1 (b) says, also without symmetry.

**Test 6.** U(Z(u,v)) = u+k_0 with the k_0 of Lemma 16' in four examples on the line (there k_0 = 0, since all other charges have |w| > 1 after the normalization).

**Test 7 (two levels, so H and J are not constant).** Intervals [a,b] at the level 0 and [-d,-c] at the level h > 0; M_c is a half-cylinder over A, a cylinder over the circle without B'' for 0 < u < h, and a half-cylinder over the whole circle (`test7.py`):

| a, b, c, d | h | direct c(Z_0) | -(p+p') | p-p' | disc for free holes | explicit maps reach |
|---|---|---|---|---|---|---|
| 1, 2, 1.5, 3 | 0.2536 | 0.061388 | 0.061393 | -4e-5 | 0.0403 to 0.0931 | 0.0409 to 0.0921 |
| 1, 2, 2, 3 | 0.5783 | 0.116414 | 0.116420 | -3e-5 | 0.1106 to 0.1465 | 0.1106 to 0.1455 |
| 1, 3, 3, 4 | 0.9136 | 0.183715 | 0.183725 | -3e-5 | 0.1819 to 0.2404 | 0.1818 to 0.2362 |
| 1, 3, 2.9, 20 | 0.2942 | 0.126098 | 0.126102 | -4e-5 | 0.0801 to 0.1872 | 0.0888 to 0.1826 |

**Test 8 (solutions without symmetry, two levels).** 1/c = 1/a-1/b+1/d gives C(nu)(0) = 0. For (a,b,c,d) = (1,2,1.2,3), (1,1.5,2,6), (1,1.2,3.75,10), h = 0.066, 0.266, 0.615: |p|, |p'| <= 2e-5 from the comb, so the criterion holds (with equality), as it must. [Two runs with a small level difference, h = 0.047 and 0.014, were not usable: the number of modes in the code was too small.]

*The criterion |p+p'| <= p-p' agrees with the direct computation in all usable cases.* For the Cantor foldings only the comb side was computed (nested discs with decreasing radii between the two exact cases "folded once" and "free hole"). Not tested: supports that are not compact, supports of positive area, two and more atoms.

## 5. What is not covered for combs; what was not checked

*Not covered by Theorem E6 (said plainly).*
1. *Atoms that are limits of other charges.* As soon as one atom of the comb is not isolated, E6 says nothing. With infinitely many such atoms no Borel criterion exists (Theorem 3 (b) of the sheet). With finitely many of them the question is open: neither a criterion nor an obstruction is known.
2. *Two and more isolated atoms: no single inequality.* The criterion is a countable family of finite conditions (all finite sets I, all n), with coefficients from linear boundary value problems. No bound for n is given: in the polynomial form (Theorem E4 (iii), J bounded, (R), X° connected) the non-existence of a balanced embedding is seen at some finite I and n, its existence is not.
3. *One isolated atom:* p and p' are the solutions of two linear problems on the double cover, not a formula in H, tau, J.
4. *Unbounded J:* the form with the polynomial inequalities (Theorem E4) is stated for bounded J only; for unbounded J one has E4' with (12.2) (or with issue 5).
5. *All balanced embeddings* of a comb, and conditions on the support of nu instead of the comb: not treated. The relation between the embeddings of M_c and those of the surface of e^{i th}nu is left open (12.5 (3), said correctly there).

*Not checked:* the proofs of Sections 8 to 11 and of [E] (other auditors); I used Theorems E1, E2, E3, E4', E5 as given and checked that they apply to M_c. The quoted results of [1], [2], [B1], [B2], [Co] were read (statements, and the proofs where the use of (P) mattered), not audited again. The numerical tests have an accuracy of 1e-5 to 1e-3.

## 6. Relation to the question; novelty

*Relation.* The brief for this text asks: for combs with isolated atoms, a condition on the comb that holds if and only if a balanced embedding exists; first case one atom. Section 12 answers this: for one isolated atom by one inequality between two numbers of the comb (E6 (a)), for any number of isolated atoms by a countable family of finite conditions (E6 (b)), and this condition is a Borel condition (E6 (c)). Together with Theorem 3 (b) of the sheet the border line for positive measures is: all atoms isolated - Borel; infinitely many atoms that are not isolated - in general not Borel. Between the two (finitely many atoms that are not isolated) nothing is known. In the sheet the sentences "for surfaces and combs whose atoms are all isolated in the support ... a criterion is not excluded" ((v) on the first pages) and the item "Which combs with atoms have a balanced embedding" have to be changed accordingly.
*Novelty (one short search, 30 December 2026).* For plane domains of finite connectivity the disc theorem behind (a) belongs to the circle of H. Groetzsch's theorems. The Encyclopedia of Mathematics ("Groetzsch theorems", with "Ueber die Verschiebung bei schlichter konformer Abbildung schlichter Bereiche II", Ber. Verh. Saechs. Akad. Wiss. Leipzig 84 (1932), 269-278) describes extremal maps onto complements of arcs of confocal ellipses and hyperbolas, and a disc as the range of a neighbouring functional; Goluzin (Mat. Sbornik 2 (44), 1937) treats log f'(z), with Grunsky's shorter proof. This credit should stay in the text ([E], 6.2). I found nothing on combs with atoms, on the equation at an atom as a condition on a comb, or on Borel criteria of this kind. New, as far as I can tell: the use for solutions with atoms, the surface M_c for combs that contain no open set, and the Borel statement.
