Curated by Paata Ivanisvili

# N054, constructor_2.md: hostile audit, part S1 (first page, Section 0, Section 1 = Theorem 5 (a))

Audited text: `EX/n054_C2_audit_version/constructor_2.md`, md5 b62dbb134cd60395c3675406ce3101e9. Audit started 30 December 2026, 12:42 PT; skeleton saved 12:42 PT; finished 13:00 PT.
[1] = constructor_1.md (md5 e88b7638...) with the fixes of my report R1. No other report on this target was read.

## Result

**Theorem 5 (a), Lemma 10 and Lemma 11 are correct; verdict VALID WITH FIXES. No fatal point.** Every step of Section 1 was derived again; signs, residues and balance points were tested on explicit complex solutions. To be changed (texts in part D):
1. *Definition 5:* "simple" and "meet exactly once" must be counted outside of a null set, like (S1); otherwise the definition depends on the versions of the flows.
2. *1.2, 1.3, 1.4* quote [1], 1.3 for a phi-point and a psi-point. [1] proves this only for two points of the same kind, and for a mixed pair it is false for some pairs of typical points. It is true for a.e. pair and for a.e. pair (x,x): **Lemma M**, complete proof in C.1. With it all arguments of Section 1 work.
3. *First page:* the sentence "can be turned into a solution by a Moebius map if and only if there is a point a ..." is false as it stands (explicit counterexample in Issue 4: the limit in (0.2) need not exist). Theorem 5 (c) itself is stated correctly.
Correct as written: Lemma 11, the weak limits of nu_k (no loss of mass, countably many ends), m'_j = m_j with all signs, the local use of [1], 1.5 and 1.6 (also with dense atoms).

## Verdict per statement (VALID / VALID WITH FIXES / GAP / WRONG)

| Statement | Verdict | Time (PT) |
|---|---|---|
| Definition 5 (end), (N_e): consistent, measurable, not empty | VALID WITH FIXES (Issue 1: null sets; Issue 3: backward ends) | 12:59 |
| Lemma 11 (Moebius maps) | VALID | 12:55 |
| 1.2 (small loops, sum trick) | VALID WITH FIXES (Issue 2: Z injective on c(x)) | 12:59 |
| Lemma 10: sides of J, G^+ small, limit | VALID WITH FIXES (Issue 2) | 12:59 |
| Lemma 10: disjoint ends have different end points | VALID WITH FIXES (Issue 2) | 12:59 |
| 1.4: F is a Cauchy transform, limits of nu_k | VALID | 12:59 |
| 1.4: m'_j = m_j with signs | VALID WITH FIXES (Issue 2, one quotation); signs correct | 12:59 |
| 1.4: C(nu) = 0 off the atoms | VALID | 12:59 |
| Theorem 5 (a) | VALID WITH FIXES (Issues 1, 2) | 12:59 |
| First page, claims about the balance (statement only) | VALID WITH FIXES (Issue 4: one equivalence is false as stated) | 12:59 |

## A. Tests on explicit examples

Computed 12:54 PT (own program, flows by Runge-Kutta, loops psi_{t'}x = phi_{a'}x by Newton, closing error < 10^{-13}). "Residue" is computed from (t',a') with the signs of Definition 5.
| Example | Ends found | Theorem 5 (a), (c) |
|---|---|---|
| nu = m del_x, m = -0.7+0.4i, 0.5+0.9i, -0.3-0.8i | Re m < 0: phi moves towards x, forward end; Re m > 0: backward end; -+(t'+ia')/2pi = m in all three cases, so the signs of a_0 (both signs occur) and of m are right; second end at oo with the residue -m | nu_c = 0; (0.2) is empty, nu is a solution; a_1 = oo, a_2 = x |
| one atom x and one arc, F = kappa(z-c)/((z-x)rho), all parameters complex, c generic | x: residue = m; oo: residue = -kappa = -nu(C) | F = Cc nu up to 2*10^{-8}; solution off its atoms; C(nu)(x) not 0, so (0.2) fails, as it should for generic c |
| two atoms, m_1+m_2 not 0 | x_1, x_2, oo with the residues m_1, m_2, -(m_1+m_2) | (0.2) fails: C(nu)(x_1) = m_2/(x_1-x_2); no jumps of eps |
| one arc, F = 1/rho, nu(C) = 1 | one end at oo, residue -1 | no atom, no equation; solution |
| one end, F = kappa/((z-x)rho), nu(C) = 0 | one end at x | C(nu)(x) = 0.30 in modulus, not balanced; after sending a_1 to oo: C(nu')(L(x)) = 3*10^{-8} |
| Moebius maps L(z) = B/(z-A), two choices | | a_j(LZ) = L(a_j) up to 2*10^{-8}, for the finite end and for the end at oo (a_2 = centre of mass) |
| m = i (Re m = 0) | none: the orbits of phi around x are closed | (N_e) fails (every A^k has jumps 2 pi\|m\| along psi near x): such directions are excluded, consistently |
So Definition 5 and (N_e) are consistent and not empty, and they are satisfied by the simple solutions off their atoms. Surfaces without ends: (N_e) = (N).

## B. Line by line: step - what I checked - result

| Step | What I checked | Result |
|---|---|---|
| Lemma 11 | (z-a)-(z-a)^2/(z-w) = (z-a)(w-a)/(w-z) = 1/(L(z)-L(w)), the cases w = oo and w = a; integration against nu^ (mass 0); L affine; composition | correct |
| Lemma 11, invariance | [Q], Theorem 1 (a) is an equivalence for the points without mass alone, atoms allowed; F'(L)L' = F; single points without mass do not matter | correct |
| Lemma 11, (0.1) | (L o Z)_phi = L'(Z)Z_phi; (E1)-(E3) invariant; (N_e) is carried over with L(V_{k,j}) | correct |
| Definition 5, signs | ∮F dz = it'-a' over c(x), = -2 pi i m for a clockwise loop (forward end), = +2 pi i m counterclockwise (backward end) | correct, also for a_0 not 0; numerically confirmed |
| Definition 5, backward ends | "the same with phi_{-s}": the relation psi_{t'}x = phi_{a'}x is NOT changed, otherwise a_0 has the wrong sign | wording, Issue 3 |
| Definition 5, null sets | "simple" and "meet exactly once" are not invariant under changes of the flows on null sets | **Issue 1** |
| 1.2, (1.1) | U_s disjoint for integers s, mu(U_s) = t_0, both flows preserve mu; U_s in U_[s] u U_[s]+1 for real s | correct |
| 1.2, short loops | int \|Z_phi\|^2 <= 8 pi (E2); length <= (b int \|Z_phi\|^2)^{1/2} on each piece; Z continuous at the corner because psi_{t'}x is not in the null set | correct |
| 1.2, "Z is injective on c(x) by [1], 1.3" | c(x) consists of a psi-piece and a phi-piece; [1], 1.3 (and (1.2) there) compares only two points on orbits of the same kind | **Issue 2**, repaired by Lemma M |
| 1.3, sides | differentiability at a typical p, Z_phi(p) not 0; winding numbers of a Jordan curve; left component - right component = +1; h stays in one component before and after p | correct, given Lemma M ("Z(h) meets J only at Z(p)") |
| 1.3, G^+ small | flux of the h with s(y) < s_0 = length of {t : psi_tx in A\phi_{s_0}A}, small by (1.1); area of Z(A\phi_1A) = int \|Z_phi\|^2 > 0 | correct |
| 1.3, limit | D_{i'} closure in D_i because S^2\D_i is connected and contains the complement of a small disc; Borel-Cantelli; one limit for all h | correct; "disjoint" must be read for the J_i, finite measure by (M1) |
| 1.3, different ends | the half-orbits of A' use all but 2del_k of the psi-piece of c'_k, the phi-piece lies on one orbit; h in A and h' in A' have no common point | correct, given Lemma M; also for a forward and a backward end |
| 1.4, F_k = Cc nu_k | Var(1_{B_k}) <= Var(eps)+Var(1_{A^k}) < oo, mu(A^k) < oo; [1], 1.4 | correct |
| 1.4, (1) | jumps reached in the time 1: measure <= variation; for fixed j dominated convergence with n_phi+n_psi in L^1, a.e. orbit has a positive distance from x_j on [0,1] | correct |
| 1.4, (2), (3) | \|kap_{k,j}(f)-f(x_j)kap_{k,j}(C)\| <= C_j osc_{V_{k,j}} f, dominated by 2C_j sup\|f\|, sum C_j < oo: weak convergence on S^2 for countably many ends, no loss of mass (test function 1) | correct |
| 1.4, limit | F_k bounded in weak L^2, F_k -> F a.e. (F = 0 off Z(M)), Cc f continuous on S^2 for test functions f | correct: F = Cc nu, nu(C) = 0 |
| 1.4, m'_j = m_j | own computation of the four signs (C.2); x_l not in J for all l; nu_c(J) = 0; outside D: V_{k,l} in D for large k if x_l in D; dominated by C_l | correct, given Lemma M ("the points of M_+ over J are on c") |
| 1.4, nu({x_j}) = m'_j | needs Lemma 10 (different end points) and nu_c({x_j}) = 0 | correct |
| 1.4, 1.5 and 1.6 of [1] | see C.3: atoms may be dense near z_0; everything used is F = Cc nu with nu finite, Lebesgue points of dnu/d\|nu\|, and \|nu\| >= \|nu_c\| | correct |
| (0.2) | C(nu)(x_j) is the limit of the truncations; m_j not 0 as t_0 > 0 | correct |

## C. Points that decide the validity, with my own derivation

**C.1 Mixed pairs.** [1], 1.3 says: if b = phi_{s_0}x_0, b' = phi_{s_0'}x_0' (typical x_0, x_0') and Z(b) = Z(b'), then b' = b or iota b; "the same is true for points psi_{t_0}x_0". This is right for two phi-points and for two psi-points, and [1] uses only these cases (1.5, 3.11 (d), 5.2). Lemma 10 and 1.4
compare a phi-point with a psi-point. For such pairs the statement is false for some pairs of typical points: let M = C x {1,-1}, Z(s+it,.) = s+it, let sig exchange (u,u) and (u,u+1) for all real u (in one sheet, symmetrically in the other one) and be the identity elsewhere, and phi'_s = sig phi_s sig^{-1}, psi' = psi.
Then phi'_s = phi_s a.e., (S), (E1)-(E3) hold, but for x = (x_1,x_2), y = (x_2,y_2) the orbit of x under phi' passes the value Z = x_2+ix_2 at the point (x_2,x_2+1), and psi_R y passes it at (x_2,x_2). What is true, and sufficient, is the following.

**Lemma M.** *Let (M,iota) satisfy (S) (common points in (S1) outside of a given null set, as in v2), and let Z be an embedding.*
*(a) There is a null set N_0 such that for every null set N containing N_0, for a.e. x, all bounded Borel sets O in R^2 and all k >= 0*
 (M1)  int_M n_N(x,y;O)k(y)dmu(y) = int int_O k(psi_{-t}phi_s x)ds dt,  n_N(x,y;O) = number of the (s,t) in O with phi_s x = psi_t y not in N.
*So for a.e. (x,y) n_N(x,y;O) is finite, and it is the same for N and for N_0. The same holds with phi and psi exchanged.*
*(b) For a.e. (x,y) in M x M, and for y = x for a.e. x: if Z(phi_{s_0}x) = Z(psi_{t_0}y), then phi_{s_0}x = psi_{t_0}y or phi_{s_0}x = iota psi_{t_0}y, and this point is not in N_0.*

*Proof of (a).* Fix l with O in (-l,l)^2. At a typical point p (S2), with phi and psi exchanged, gives for small r sets T' in (-r,r), |T'| >= 3r/2, such that (t,s) -> psi_t phi_s p is injective and measure preserving on I x T' for all intervals I in (-2l,2l) of length del(p). A.e. orbit of phi consists of such points for a.e. s. By Vitali's
theorem (used again and again for the part that is not yet covered) R is, up to a null set S_x, a countable disjoint union of measurable sets E_i in s_i+T'_i. Let B be a measurable set that meets a.e. orbit of phi in a countable non-empty set (Ambrose's theorem on cross-sections), choose S_x for x in B, measurably, and let N_0 be the
union of the {phi_s x : s in S_x}, x in B (for all l = 1,2,...), and of a null set outside of which Z(p) is the value at 0 of both functions s -> Z(phi_s p), t -> Z(psi_t p). Every orbit meets N_0 in a null set of times, so mu(N_0) = 0. For s in E_i and t in an interval of length del_i the map (s,t) -> psi_{-t}phi_s x is injective and preserves the
measure; summing over i and over these intervals we get (M1) for N_0. For N in place of N_0 both sides are the same, as {s : phi_s x in N} is a null set for a.e. x.
*Proof of (b), density.* For open bounded O let E_O be the set of the (x,y) for which some (s,t) in O has phi_s x = psi_t y not in N_0 or phi_s x = iota psi_t y not in N_0 (N_0 = iota N_0). The maps (x,y) -> (psi_a x,phi_b y), (a,b) in R^2, are an action that preserves mu x mu. By Lebesgue's theorem, for a.e. (x,y) and all rectangles O with rational
corners: if (x,y) is not in E_O, then the set of the (a,b) in (-2r,2r)^2 with (psi_a x,phi_b y) in E_O has a measure o(r^2).
*Claim: if x, y are typical, Z(phi_{s_0}x) = Z(psi_{t_0}y) = z_0 and (s_0,t_0) in O, then this set has a measure >= r^2 for small r.* Then (x,y) is in E_O for all rational O that contain (s_0,t_0), and since n is finite by (a), (s_0,t_0) itself is such a pair of parameters. This is (b) for a.e. (x,y).
*Proof of the claim.* Let b_r, R_r(s,t) = phi_{s_0+rs}psi_{rt}x and b'_r, R'_r(s,t) = psi_{t_0+rt}phi_{rs}y be as in Lemma 1 of [1], and choose r' with |b'_{r'}|/|b_r| -> 1. Let W = R_r(U_r), W' = R'_{r'}(U'_{r'}), with N = 1 in (1.4). By (1.4) and Lemma 0 the integrals of |Z_phi|^2 over W u iota W and over W' u iota W' are both (2 pi+o(1))|b_r|^2, and by (E2)
the integral over all points with |Z-z_0| < (1+o(1))|b_r| is not larger. So int |Z_phi|^2 over W'\(W u iota W) is o(|b_r|^2). By (1.4) r'^2|Z_phi|^2/|b'_{r'}|^2 -> 1 in L^1 in the coordinates of W'; so mu(W'\(W u iota W)) = o(r'^2), and by symmetry mu(W\(W' u iota W')) = o(r^2). As mu(W) = (pi+o(1))r^2, mu(W') = (pi+o(1))r'^2, r'/r -> 1. Replacing y by
iota y and t_0 by -t_0 if necessary, we may assume mu(W n W') >= (pi/2-o(1))r^2.
Use (S) at x with the scale 4r. By (S3) W is, up to o(r^2), contained in the union P of the k_sig = psi_{(-4r,4r)}phi_sig x, sig in Sig, |sig-s_0| <= 3r. Let B' be the set of the b, |b| < 2r', for which psi_t phi_b y is in P n W for some t with |t-t_0| < 2r'. By (S2) at y (pi/2-o(1))r^2 <= mu(W' n W n P) <= 4r'|B'|, so |B'| >= (pi/8-o(1))r. Let b be in B', psi_t phi_b y = psi_tau phi_sig x
with such a sig. By (S1) for this sig and all a in (-2r,2r) but a set of measure o(r) there is a common point psi_{t''}phi_sig x = phi_{s'}psi_a x not in N_0 with |s'-sig|+|t''-a| = o(r). It is psi_{t''-tau+t}phi_b y, and |s'-s_0| <= 4r, |t''-tau+t-t_0| <= 9r. So (psi_a x,phi_b y) is in E_O for small r. These (a,b) have a measure
>= (pi/8-o(1))r(4r-o(r)) > r^2 (the b with |b| >= 2r have measure o(r), as r'/r -> 1).
*Pairs (x,x).* By (M1) int int int_O k(phi_{-a}x,psi_{-c}x)da dc dmu(x) = int int_O int k(x',psi_{-c}phi_a x')dmu(x')da dc = int int k(x',y)n(x',y;O)dmu(x')dmu(y). So for a.e. (x,a,c) the pair (phi_{-a}x,psi_{-c}x) has the property (b), and it has the same orbits as (x,x). QED

*What Lemma M gives in Section 1* (all orbits in question are in M_+, so the case iota is excluded): (i) Z is injective on c(x) for a.e. x that has a loop; (ii) for a.e. (x,y) Z(h) meets J only at the images of the common points of h and c(x); (iii) by (M1), for a.e. x_0 the x with J(x) n J(x_0) not empty form a set of measure <= 8b^2 [mixed pairs; pairs of
the same kind lie on the two orbits of x_0, a null set]; (iv) for a.e. x, a.e. orbit in M_+ meets Z^{-1}(J) only in points of c(x). These are the four places where the text quotes [1], 1.3 or (S2).

**C.2 The signs in m(c).** v = Z_phi(p), iv = Z_psi(p) at a typical point p of c. J is run through along psi from x to psi_{t'}x = phi_{a'}x, then along the orbit of phi back to x. The left side of a direction d is id.
| | psi-piece, direction iv: left -v, right +v | phi-piece, a' > 0: direction -v, right +iv | phi-piece, a' < 0: direction +v, right -iv |
|---|---|---|---|
| forward end: D right of J | phi enters D: 1_{A'} jumps 1 -> 0, flux t': -t'/2pi | psi enters D, 1 -> 0, flux a': -ia'/2pi | psi leaves D, 0 -> 1, flux -a': +i(-a')/2pi = -ia'/2pi |
| backward end: D left of J | phi leaves D: +t'/2pi | psi leaves D: +ia'/2pi | psi enters D: -i(-a')/2pi = +ia'/2pi |
So m(c) = -(t'+ia')/2pi for forward, +(t'+ia')/2pi for backward ends, for both signs of a_0. Second check: ∮_c F dz = it'-a' and = -+2 pi i nu(D) (clockwise, counterclockwise) give the same. All of c is used as k -> oo, because for a.e. point p of c p is in A^k for large k and is no jump of 1_{A^k} or eps along the crossing orbit.
The limit k -> oo in nu'(C) = 0: jumps of eps outside D u J -> nu_c(C\(D u J)); part l of the jumps of 1_{A^k} outside D -> m'_l if x_l is not in D u J, -> 0 if x_l is in D; dominated by C_l; no x_l lies on J, since a typical orbit avoids countably many points. So m(c) = nu(D). For loops with D_i shrinking to x_j: m_j = lim m(c_i) = nu({x_j}) = m'_j.
*By-product (for surfaces with (N_e) and an embedding):* for an end A and every a_0 that is admissible in Definition 5, -+(t_0+ia_0)/2pi = nu({x_A}); so a_0 and the residue are unique, and there is no end disjoint from all A_j (its residue would be nu({x}) = 0).

**C.3 [1], 1.5 and 1.6 with dense atoms.** The points x_l may be dense near z_0 = Z(b). I went through 1.5 (with the fixes of R1) and 1.6 with nu = nu_c+sum m_l del_{x_l}: (1.7): the jumps J' give |nu_c|(B(z_0,8|b_r|)) >= cr, and |nu| >= |nu_c|, because nu_c has no atoms. (1.8): only Lemma 1 and (0.1). (C), (A), (B): F = Cc nu, ||nu|| < oo,
z_0 a Lebesgue point of dnu/d|nu| with respect to |nu| (atoms included; true for |nu_c|-a.e. z_0), (1.7), (1.8). (A) gives |nu|(B(z_0,rho)) <= T rho c_rho, so z_0 is no atom and sum_{x_l in B(z_0,rho)}|m_l| = o(rho^{1/2}). (C') and (1.9) are the same. Conclusion: Theorem 2 of `pv-cauchy-structure` is stated for all finite complex measures, atoms allowed, on the
set X(nu), which contains the points with (1.9). On the rectifiable part |nu| has a finite density at |nu_c|-a.e. point (the atomic part has density 0 at H^1-a.e. point of a curve), so C(nu) = 0 there by (1.9). At the other points |nu| has density 0 and C(nu) = 0, and Theorem 1 of `cauchy-pv-zero-density`, which assumes nothing about nu elsewhere, says that they
form a null set. So C(nu) = 0 |nu_c|-a.e.

**C.4 Order of the choices in Lemma 10.** A, Z; N_0; del_i = 2^{-i}; s so large that most x in U_s have a del_i-loop of length < del_i, with s(y) >= i for all y but a flux 2^{-i}, and J(x) disjoint from J_1,...,J_{i-1} (possible by (iii) above, since sum_s mu(U_s n Y) <= mu(Y) < oo); then x = x_i typical. Nothing is circular.

## D. Issues with the text of every fix

**Issue 1 (to be fixed; Definition 5).** "Simple" and "meet psi_{[0,t']}x exactly once" depend on the flows on null sets, like (S1) in [1], v1. *Example:* the cylinder (0,oo) x (R/t_0Z) with phi = shift of s, psi = shift of t (a_0 = 0). Let K in (0,1), Lam in R/t_0Z be null sets, kap : (0,oo)\K -> K, lam : (R/t_0Z)\Lam -> Lam injective Borel maps, and let sig
exchange (kap(s),t) and (s,lam(t)) for s not in K, t not in Lam. With phi'_s = sig phi_s sig^{-1} (= phi_s a.e.) every half-orbit t = const, t not in Lam, meets every circle {s} x R/t_0Z, s not in K, twice, at (s,t) and at (s,lam(t)). So the cylinder is no end for (phi',psi), if the definition is read literally. In 1.3 the sentence "By (S2) the points p are typical for a.e. pair (x,y)" fails for the same reason.
*Text* (replace the sentence "As in (S1) ..." in Definition 5): "Common points of orbits are counted outside of the null set N_0 of Lemma M (a); for a.e. x the result is the same for every larger null set. So: psi_{t'}x is not in N_0, c(x) is simple if it has no other double point outside of N_0, and a half-orbit meets psi_{[0,t']}x exactly once if they have exactly one common
point outside of N_0. 'For all x but a set whose measure tends to 0' refers to the outer measure (the set of the x with a loop is a projection of a Borel set, hence universally measurable)." In 3.4 (D) nothing changes: Lemma 8 gives crossings of this kind, and (M1) gives "exactly once" from t' <= t_0+Ce.

**Issue 2 (to be fixed; 1.2, 1.3, 1.4: quotation of [1], 1.3 for a phi-point and a psi-point).** Insert Lemma M with its proof (part C.1), in [1] after 1.3 or here before 1.2. Then change: 1.2, last sentence: "by Lemma M (b) for the pair (x,x), because c(x) is simple and in M_+". 1.3, *Sides:* "By (M1) the points p are typical for a.e. pair (x,y)"; "(again by
Lemma M (b) and 1.3)". *The limit:* "By 1.3 and (M1) the x with J(x) n J not empty form a set of measure <= 8b^2; so we can choose loops c_i with pairwise disjoint J_i". *Different ends:* "by Lemma M (b) and 1.3 h meets c'_k". 1.4: "(by Lemma M (b) and 1.3 a.e. orbit in M_+ meets Z^{-1}(J) only in points of c)". In [1], 1.3 replace the last sentence of the first
paragraph by "The same is true for two points psi_{t_0}x_0, psi_{t_0'}x_0'; for a phi-point and a psi-point see Lemma M." (I had accepted that sentence in R1; the uses in [1], Section 1 concern pairs of the same kind, so the verdicts of R1 do not change.)

**Issue 3 (wording; Definition 5, backward ends).** *Text:* "*Backward ends:* phi_{-s}A in A for s > 0, no point in all sets phi_{-s}A, t_0 = mu(A\phi_{-1}A), U_s = phi_{-s}A\phi_{-s-1}A; the relation psi_{t'}x = phi_{a'}x is the same, and m = (t_0+ia_0)/2 pi." If phi_{a'} were replaced by phi_{-a'}, too, a_0 would change its sign and m'_j = m_j would be false.

**Issue 4 (to be fixed; first page: a sentence that is false as it stands).** "The equation says that a_j = oo" and "an embedding Z can be turned into a solution by a Moebius map if and only if there is a point a ... such that a_j = a for all ends whose end point is not a itself". a_j is defined by the limit (0.3) of means; a_j = oo gives (0.2) only if the limit in (0.2) exists.
Theorem 5 (c) says this correctly. *Counterexample to the sentence:* F_0 = m/z, nu_0 = m del_0. Change the branch, i.e. the sign of F_0, in the discs G_k with centre r_k = 2^{-k} and radius r_k^2, k >= 3, and in the images of the G_k under z -> 1/z. The circles get the charges (up to the sign) (2m/2 pi i)dz/z with sum of variations <= C|m| sum r_k < oo,
every circle has the charge 0 and int dnu'(w)/w = 0 on it. So nu' is a finite measure, a solution off its atoms with the same surface and the same embedding as nu_0, a_1 = oo for the end at 0, a_2 = 0 for the end at oo, and a = oo satisfies the condition of the first page. But for rho = r_k the circle |w| = rho cuts G_k into two halves, and
|int_{|w|>rho}dnu'(w)/(0-w)| = (2|m|/pi)(1+o(1)), while this integral is 0 if the circle |w| = rho meets none of the discs: the means tend to 0, the limit (0.2) does not exist. (Computed: 0.6886 = 2|m|/pi for k = 4,...,12; means 5*10^{-2}, 6*10^{-3}, 8*10^{-4}.) The same happens at oo. By (0.4) only a = oo and a = 0 are possible, and both fail; so no Moebius map gives a solution.
The example also shows that o(r) in the last condition of (c) cannot be replaced by O(r).
*Text:* "The equation says that a_j = oo, and that the integrals in (0.2) converge, not only their means." and "... can be turned into a solution by a Moebius map L if and only if there is a point a such that a_j = a for all ends with x_j not a, and, for L(a) = oo, the limits in (0.2) exist at the points L(x_j); this is so if |nu|(B(x_j,r)\{x_j}) = o(r), for example
for isolated atoms." The next sentence becomes: "For one end this is always possible (a = x_1), ...".

**Issue 5 (cosmetic).** (a) End of Section 0: "the integral is an integral of 1/(x_j-Z) over the jumps of eps" - add "plus the sum of m_l/(x_j-x_l) over the other ends with |x_l-x_j| > r". (b) Theorem 5 (a): add "sum |m_j| <= sum C_j < oo". (c) 1.4, last paragraph: "at most two jumps along phi and at most two along psi are mapped to a given point, and
D_phi, D_psi do not charge single points". (d) After Theorem 5 add the by-product of C.2: a_0 and the residue are determined by A, and every end that is disjoint from all A_j is excluded by (N_e), so the name "no other ends" is justified. (e) First page: "Every surface with ends, a branch and an embedding" - add "and without other ends (N_e)".

## E. Quotations, black boxes, what was not checked

*[1]* was quoted in the version v2, which I did not have; I used constructor_1.md with the fixes of my report R1. Needed from it: Lemma 1, 1.3 (pairs of the same kind), (1.6), 1.4, 1.5, 1.6. (P) is not used in Theorem 5 (a). *[Q]* in Lemma 11: Theorem 1 (a) there, an equivalence for the points without mass; correct. *Sheet, items (1), (2):* used for measures with atoms;
the statements in the papers `cauchy-pv-zero-density` (Theorem 1) and `pv-cauchy-structure` (Theorem 2) allow atoms. Ambrose's theorem (measurable cross-sections of measurable flows) is used only in Lemma M (a).
*For the other readers:* 3.4 (D), "meet psi_{[0,t']}x exactly once", and 5.1 (first arrival at c, sides) have to be read with the counting of Lemma M; 3.4 (D) uses Lemma 8, which gives this. In 3.4 (D) the direction of the loops (clockwise for Re m_j < 0) agrees with C.2. The formula a_j(L o Z) = L(a_j(Z)) in 4.1 was derived again and tested; I did not check the rest of
Section 4.
*Not checked:* Sections 2, 3, 4.2 to 4.4, 5; the proofs of the black boxes.
