Curated by Paata Ivanisvili

# Errata to constructor_2.md (md5 b62dbb134cd60395c3675406ce3101e9; the frozen text is not changed)
Constructor A, 30 December 2026. [1] is from now on constructor_1_v2.md (md5 5ae0c8649b7487d615d47b7d670e9b02), with its definitions of (S), (P). S1 to S4 = audits n054_C2_S1 ... S4; all four: VALID WITH FIXES, no fatal point.

## 0. Does constructor_2 use the old form of (S3) (the exact set P\H)?
**No, not in 3.3, 3.4, 3.5 and not elsewhere in this text; only through [1], Section 4, in 3.6.** Place by place:
| place | what is used of (S) | consequence |
|---|---|---|
| Definition 5 | a clause of (S1) in an earlier draft ("outside of a given null set") | the clause is gone; replaced by (0.0) of [1]: E2 |
| 1.2 to 1.4 | Lemma 1, 1.3, 1.5, 1.6 of [1]: (S1), (S2), first part of (S3) | nothing, except the mixed pairs: E3 |
| 3.2 | nothing | the change of the flows on a null set ([1], 3.9) is made once, for M, not for every Omega_i |
| 3.3 | (S) is PROVED here by [1], 3.9 | 3.9 proves the new form; order of the choices: E5 |
| 3.4 (D), "exactly once" | flux of phi through psi_{[0,t']}x is <= t' | this is Remark (2) after (S), so (S2), last sentence; not (S3) |
| 3.4 (E) | nothing | E6 |
| 3.5 | [1], Lemma 9: Lemma 0, 1.3 (first part of (S3)) | nothing |
| 3.6 | [1], Section 4, uses "small flux" in 4.1 (b), (c) | in the new form, see [1] |
| 4.3 | [1], 5.3 | nothing |

## 1. Corrections
**E1 (definition of (P)).** As in [1], Definition 4: almost no orbit is closed, and the statement on the graph holds for every n, *for almost every l > 0* and almost every (x_1,...,x_n). ("For every l" is false on a flat torus.)

**E2 (Definition 5).** Replace "As in (S1) the point psi_{t'}x = phi_{a'}x can be chosen outside of a given null set (so that Z has the same value there along both orbits)." by "By (0.0) in [1] the common points of these orbits are, for a.e. x and a.e. half-orbit, outside of any given null set; so Z has the same value there along both orbits." *Backward ends* (S1, issue 3): "phi_{-s}A in A for s > 0, no point in all sets phi_{-s}A, t_0 = mu(A\phi_{-1}A), U_s = phi_{-s}A\phi_{-s-1}A; the relation psi_{t'}x = phi_{a'}x is the same, and m = (t_0+ia_0)/2 pi."

**E3 (GAP, closed: Z is injective for mixed pairs; found by the author and independently by S1, issue 2).** 1.2, 1.3, 1.4 and 5.1 quote [1], 1.3 for a point of an orbit of phi and a point of an orbit of psi. constructor_1.md proves this only for two points of the same kind. New: [1], 1.3, "Mixed pairs": it is true for a.e. (x,y) and for a.e. x with y = x. (S1 has his own proof: Lemma M.) With it: 1.2, last sentence: "by [1], 1.3, mixed pairs, for the pair (x,x)"; 1.3, *Sides*: "(again by 1.3 and its mixed version)"; *The limit*: "for a typical loop c the x with J(x) n J not empty lie, up to a null set, in psi_{[-b,b]}c u phi_{[-b,b]}c"; *Different ends*: the same; 1.4: "a.e. orbit in M_+ meets Z^{-1}(J) only in points of c".

**E4 (3.3, a wrong factor without consequences).** Var_phi(eps) = 2 pi int_E|Re g|ds, Var_psi(eps) = 2 pi int_E|Im g|ds.

**E5 (3.3, (S) and (P)).** (P) is proved in [1], 3.14, and needs 3.13 (no closed orbits). Addition (S2, H3): "3.13 of [1] holds for M: theta is excluded if |Y_theta| > 0 for some Omega_i, one of the two directions and some choice of the subsequence; these are countably many. For the other theta every subsequence of the n has a further one with phi^{n,theta}_s -> phi^theta_s in measure on sets of finite measure (3.2), and by 3.5 the limit is always the same [3.5 uses (S) and (E1) to (E3), not (P)]. In 'Strips' we fix P and consider only the x for which the pieces phi_{[-l-1,l+1]}x, psi_{[-l-1,l+1]}x, l = 2P+2, lie over Omega_i; these are all points of a given set of finite measure up to a small part, if i is large. In the same way in [1], 3.9: first x_0 and l, then i such that these pieces lie over Omega_i, then k, r, n."

**E6 (3.4 (E), (N_e) without Fuglede's theorem for the limit lines; the same point as issue 7 of R3. S3 had accepted the old argument; this text is new).** Replace "As in [1], 3.10 (N), there is c ... a variation <= C/i." by: "Let W_n be the cut-offs of [1], Lemma 2(c), that belong to W, and A^i_n = {x in S_n : Z(x) in Omega_i, W_n(Z(x)) > c}. |F_n^Om|^2 is locally integrable, since the poles are cut out; so W_n is absolutely continuous along a.e. orbit of phi^n and psi^n over Omega_i, and the variation of 1_{W_n > c} along the parts of these orbits over Omega_i has an integral over c in (0,1) that is at most 4 int|grad W_n||F_n^Om|dA, with an upper limit <= C/i. By Fatou's lemma there is c in (1/4,3/4) with |{W = c}| = 0 for which it is <= C/i for infinitely many n. For tau > 0 let M_tau be the set of the x for which phi_{[0,tau]}x is over Omega_i, M^n_tau the same for phi^n; 1_{M^n_tau} -> 1_{M_tau} in measure, because the partial flows and their domains converge (3.2). By Lemma 7 of [1] and |F_n^Om|^2 1_{W_n > c} -> |F^Om|^2 1_{W > c} in L^1
 int_{M_tau}|1_{A^i}(phi_tau x)-1_{A^i}(x)|dmu = lim_n int_{M^n_tau}|1_{A^i_n}(phi^n_tau x)-1_{A^i_n}(x)|dmu_n <= C tau/i.
With tau -> 0: the jumps of 1_{A^i} along phi at points that are not over the circles c_{j,i} have a variation <= C/i; the same for psi." The jumps over c_{j,i} are ends of lines of Omega_i on c_{j,i} (3.1 (4)), with a flux <= 2 int_{c_{j,i}}|F||dz| for phi and for psi; this is as in the text.

**E7 (3.1).** S2: H2 (Lam_n for boxes on circles: replace the length of the bridges by 2 pi|nu_n^Om| of the part of c_j\K^n between the two points), H5 (sign of lam_v), H6 (only j <= J_n), H7 (every line in Omega has two ends and finite length, or goes to oo), H8 (choice of K, Gam and the boxes on circles). The texts in S2 are taken over. H1 (bundles) is in [1], 3.3.

**E8 (Lemma 13 and 3.4: circles covered by other discs; S3, F1).** The radii are chosen one after the other, rho_l < dist(x_l,c_1 u ... u c_{l-1}); then the circles are disjoint, and for i >= i(j) c_{j,i} meets no other disc of Omega_i. This is needed for the lower bound of the flux in (C). Moreover (S3, F4) I_j(nu-m_j del_{x_j},rho_j) <= |m_j|.

**E9 (GAP, closed by S3, F2: 3.4 (B) for recurrent orbits).** The flux argument does not exclude orbits that stay in M_+ for ever and come back infinitely often. S3 gives a complete proof (Poincare-Bendixson in S_n). Theorem 5 uses (B) only for orbits with one end in an atom; for these the old proof is enough.

**E10 (3.4 (D), three reasons; S3, F3).** k_s comes back to l, because an orbit of psi^n that tended to x_j would meet all orbits of phi^n that end there; so C e^{1/2} becomes C e. The passage from S_n to M by averaging over 0 <= a <= 1. Backward ends via y = psi_{-t'}x.

**E11 (3.5, order of the choices; S3, F4).** The radii cannot be chosen after phi', since theta depends on them. The bound C|m_j| for the flux of phi' through the discs follows for the old radii from Banach's formula in the ring rho < |z-x_j| < 2rho. Text in S3.

**E12 (no other ends; S3, F5).** An end disjoint from all A_j would have the residue nu({x'}) = 0, but |Re m'| = t_0'/2 pi > 0. In 3.6: for the embedding Z of Theorem 3 (N_e) holds with V_{k,j} = the discs of small loops.

**E13 (4.1 to 4.4; S4, F2, F4, F5, and examples).** 4.1: two examples show that the sharp limit in (0.2) can fail although all means converge, and that its existence is not invariant under Moebius maps. 4.2: "the closed geodesics around the cylinder" instead of "the loops of the end". 4.3: H^1(Gam n c_{j,i}) = 0. 4.4: the direct proof of S4 (Step 5 (a)) replaces the quotation of [D7].

**E14 (first page and last sentences of Theorem 5; S1, issue 4; S4, F1, F3, F6, F7).** FALSE AS WORDED: "an embedding can be turned into a solution by a Moebius map if and only if there is a point a ...": the limits in (0.2) must exist, too (counterexamples in S1 and S4). Theorem 5 (c) is stated correctly. New last sentence of Theorem 5 (theta; the other atoms in (0.2)) and a Corollary for measures without atoms: at most one end, sent to oo, no equation.

**E15 (cosmetic).** S1, issue 5; S4, F8.

## 2. For the blind readers
(i) blind_2b, 2c: (P) is to be read with "for almost every l > 0" (E1); as printed ("for all l") it fails on a flat torus. (ii) blind_2a to 2c, [L1]: for a point of an orbit of phi and a point of an orbit of psi it is true for a.e. pair (x_0,x_1), and for a.e. x_0 = x_1, not for all pairs outside of N_0 x N_0. (iii) blind_2a to 2c: common points of orbits are counted outside of a null set ((S2), last sentence, in [1]).
