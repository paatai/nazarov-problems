Curated by Paata Ivanisvili

# N054, solutions with atoms: second independent hostile audit of `n054_NB_audit_version/constructor_C1.md`

Started: 2026-12-30 15:59 PST. Hostile auditor 2 (before: part R4 of the first text, part S3 of the second text, delta check R4). The other audit and the blind reports are not opened.

## 0. Verdicts

| statement | verdict |
|---|---|
| **Theorem C1** (i), (ii), continuity of T -> nu_T | **VALID WITH FIXES** (F1: one sentence in 5.4; F2: definition of "balanced") |
| **Corollary** | **VALID** (with F2) |
| **Theorem C2** | **VALID WITH FIXES** (F1; F3: wording of the sentence after it) |
| Lemma 1 (a), (b); Section 2; Lemma 2 | VALID |
| Section 4: nu_T in U, norm continuity, symmetry (4.4), Lemma 3 | VALID |
| Proposition 4 (a), 5.1 (orbits avoid E), 5.2, 5.3 (all embeddings are f o Z) | VALID |
| Proposition 4 (b), (5.1), (5.3) | VALID WITH FIX F1 |
| Lemma 5 (a), (b) | VALID |
| Section 7 (read more quickly) | VALID |
| Section 8: Lemma 6, (8.4), the equations, the fixed point, the balance over all radii | VALID |
| Section 9: SS, topology, DD, continuity of (T,theta) -> S_{T,theta}, connectedness, isomorphism, 9.3 | VALID |

No fatal point, no gap in the mathematics; F1 names a hypothesis that is satisfied. The topology on SS is natural, "belongs to a solution off its atoms" is used correctly, and with F3 the first page says exactly what is proved. **Opinion (Section 5): the theorem settles the atoms for complex measures in the negative sense (no Borel test on the surface and the sign); positive measures with atoms, the class of the source, are not touched.**

## 1. Table: step - what I checked - result

### 1.1 Sections 1 to 4

| step | what I checked | result |
|---|---|---|
| Lemma 1 (a), (b) | normal families; "not inside out" passes to limits (winding numbers); in (a) f(oo) = oo is forced by this property; in (b) the limit is bounded near 0 and 1, so entire and injective, f = z-i; the three derivatives tend to 1 | correct |
| choice of the numbers, (2.1)-(2.6) | order K_c, mu_c, r_c, rho_c, d_c, L_c, e_c; all inequalities recomputed: rho_c/r_c <= 2(eps/K)^5 mu^4, d_c/r_c <= 2 eps_c (eps/K)^4 mu^4, 1/(r_c L_c) <= 8 eps^5 mu^4/K^2, L_c >= 1/(eps_c r_c) | correct |
| E_TT | holes, z_v with infinitely many children, points p_s (possibly uncountably many); length < 1/100, since p_s is in B(z_{s|n},e^2) for every n | correct |
| 3.1, 3.2 | A_u = (e_u/w)(1+w^2/e_u^2)^{1/2} near z_u; psi_k in [-oo,0] iff X in [-4,-1]; n even, so no ring cut on R; order sig_k < s_k < 4^{1/n}s_k < sig_{k-1}; (3.3) by the maximum principle | correct |
| Lemma 2, (3.4) | telescoping product of e_{v_k}/r_{v_{k+1}} gives w_v/|z-z_v|; the errors are summable along the chain | correct |
| (4.1), (4.2) | nu = (i/2pi)(F_+-F_-)dz = (i/pi)F_+dz (sign recomputed from dbar F = pi nu); integral of ((X-1)/(4-X))^{1/2} over [1,4] is 3pi/2; n cuts of mass C(w_v/r_c)2^{-k}rho_c/n | correct |
| 4.2, 4.3 | adding one node costs C eps_c; so T -> nu_T is even uniformly continuous for the norm | correct |
| 4.4, nu_T in U | cuts accumulate only at E_T; Plemelj at inner points; nu_T is carried by the z_v and inner points of cuts | correct |
| 4.5, (4.4) | on N_c: |Im z| <= C rho_c e_c; G = F/P_c real on R with derivative C(w_v/r_c)/d_c; P_c = +-i 2^{1-k}|psi_k|^{1/2}(1+O(e_c)); dz = rho_c (i sin th+O(e_c)) dsig; so (i/pi)F_+dz is i times real up to e_c | correct |
| Lemma 3 | (log A_u)' = -e^2/(w(w^2+e^2)); ancestors give -1/w; b_v = -(1+th)/r_v; at most 1/eps_v terms of size 2/mu_v | correct |

### 1.2 Section 5 and Lemma 5

| step | what I checked | result |
|---|---|---|
| 5.1 (orbits avoid E) | curves gam lie between the ring cuts of index k and k+1; flux through gam <= int |F||dz|; mu(Z^{-1}(A)) <= 2 int_A |F|^2 from (E2); every point of E except the z_v is in O_q for all q (also the p_s, uncountably many); sum over the boundaries of the pieces -> 0; the z_v by the log log argument | correct, for phi and psi |
| 5.2 | on [-l,l] the curve stays in a compact part of S^2\E, so f o Z is absolutely continuous; (E2) by injectivity of f | correct |
| 5.3 | F^2 is meromorphic in C\E (also across the cuts); [1], 5.2, Remark, is quoted correctly. Own proof of the bracket: e^{i th}W along an orbit has a.e. the derivative +-1; if the sign were not constant, two times would have the same image, so phi_s x = phi_{s'}x or iota phi_{s'}x, against (P). Isolated singularities (poles of F^2, oo) are removable for injective maps into S^2 | correct |
| **5.4** | Theorem 5(a) of [2] is applied to (M,iota,eps,f o Z); this needs (N_e) for the new embedding. True by [2], 5.1, if M is connected; connectedness is proved only in 9.2 (4) and not mentioned here | correct after F1 (one sentence) |
| (5.1), (5.3) | recomputed: Cc nu_f(f(z)) = F(z)/f'(z); mean of 1/(w-w') | correct |
| atoms of nu_f | different ends have different end points (Lemma 10), the image of the jumps has no atoms; so the atoms are exactly the x_v, masses m_v | correct |
| Lemma 5 (a) | residue of F/(f-x_v) | correct |
| **Lemma 5 (b)** | orders in eta = r'/r = t^2/r^2 = r'^2/t^2: (1+t^2/e_v^2)^{1/2} = 1+O(eta); log G by Cauchy in |zeta| < r/3; |B|t, |D|/t, |b|t <= C eta^{1/2}, so all products of two of them are O(eta); the terms of order one half cancel after the integration except (b-B); error O(eta/t) = O(r'^{1/2}r^{-3/2}) -> 0 because r' <= r^{10}; x_v lies inside of f(|zeta| = 8r') for every f that does not turn the inside out; no mass of nu_f near the circle (points of E: their images are limits of values outside of f(annulus)) | correct |

### 1.3 Sections 7 and 8

| step | what I checked | result |
|---|---|---|
| 7.1 | the copy that does not see oo; f does not turn the inside out there | correct |
| 7.2 | hypotheses of Lemma 1(b) with M(eps_c) in both steps; overlapping annuli have the same coefficients; every step is used once, product of the quotients within 4 kap | correct |
| (7.2), (7.3) | signs recomputed: residue at H_c is -rho_c^2 y_c/4; expansion at z_v outside gives +L_v y_c for a child, -L_v y_v for v itself | correct |
| 7.4, 7.5 | limsup of partial sums; induction on the well-founded relation; contradiction 1 <= 3 C_1 kap | correct |
| Lemma 6 | discs B'_u disjoint; Re 1/(om-1) > -1/2; Re f' >= 1/8 in the half-plane; Im f >= Im z; f(oo) = oo gives "not inside out" | correct |
| 8.2, (8.4) | g_c''(z_v)/2 = +L_v, g_v''(z_v)/2 = -L_v; all cases of (8.4) (ancestors, elder and younger siblings, their descendants, the other root) | correct |
| 8.3 | (8.5); Psi maps YY into YY, contraction with the constant C kap in the sup norm; the fixed point satisfies (8.6), also at the roots and along the branch (partition of the nodes u >= (j,()) checked) | correct |
| 8.4 | sum of y_c over the children: at most one child on the branch, the others <= 3 kap; so (8.8) converges absolutely | correct |
| 8.5 (1) | which g_u contribute to beta_{v,i}, beta'_{v,i} | correct |
| **8.5 (2), all radii** | S is symmetric because f(conj z) = conj f(z) and x_v is real; so the integral over S' is real and only Re g Re nu and Im g Im nu remain; first part C eps_c by (4.4), second part C L_v(2e_c+y_c) -> 0 for fixed v because y_c -> 0; part near z_c <= C eps_c | correct; this is where the symmetry is really needed |

*Numerical test (my own code, 9000 digits).* Chains of 1, 2, 3 nodes below a root, all numbers as in Section 2, but with the exponent 2 instead of 10 in r_c (otherwise r of the second node is about 10^{-9842}); the factors P_c are left out. b_v r_v = -1.0000, g_v''(z_v)/2L_v = -1.0000, g_c''(z_v)/2L_v = +1.0000, b_root/Lam = 1.0000: the signs in Lemma 3, (7.2), (7.3), 8.2 are right. *Finite chain:* the equations at all nodes below the root can be solved, y = (0.0064, 6e-111, 4e-805), and then the equation at the root fails by 0.994 (it needs 1): this is (ii). *y = 1 along the chain:* the residuals at all nodes but the last one are 1e-31, 0.0064, 6e-111: this is (i).

### 1.4 Section 9 (space of surfaces with a sign, Theorem C2) and the Corollary

| step | what I checked | result |
|---|---|---|
| 9.1, topology | convergence in measure of rho and of the maps (x,s) -> phi_s(x), (x,t) -> psi_t(x) on bounded sets; metrizable and separable; for fixed rho it is the usual topology of measure preserving flows | **natural.** The proof uses only that (T,theta) -> S_{T,theta} is a Borel map on DD; so the theorem is true for every topology with the same Borel sets, that is, those generated by the integrals of h(rho) and of 1_B(phi_s x), 1_B(psi_t x) over bounded sets |
| every surface is isomorphic to one in SS | {eps = 1} is standard, sigma-finite, without atoms; rho > 0 with the right total mass | correct |
| (1) | nodes in exactly one of T_n^, T^ have large indices; those of T^ are near E_T, those of T_n^ in B(z_v,2r_a) with z_v in Sig_T; so K is not met for large n and F_{T_n}^2 -> F_T^2 on K; branches of T_n that are not in T leave T at such a node a | correct |
| (2) | W_l open (also in x); the start value uses F_{T_n}(z) -> F_T(z) itself, not only the squares: true off the cuts, factor by factor; trajectories that contain an arc of a cut are countably many | correct |
| (3) | DD Borel (measure of sections); flows preserve abs(F_T)^2 dA; convergence for a.e. (x,s), so in measure | correct |
| (4) | Pi = (Z,eps) is an isomorphism of the measure spaces; orbits avoid Sig_T (5.1 for E_T, countably many other points); (9.1) also across the cuts (5.3); connected: C\Sig_T is connected, invariant sets are locally constant in W | correct; uses 5.1, 5.3, [1], 1.3 and (P) |
| 9.3 | X Borel; T has an infinite branch iff the section X_T has positive length: for trees with a branch X_T contains the complement of Theta(nu_T), otherwise X_T is contained in Theta(nu_T), countable; no uniformity of Theta in T is needed | correct |
| "belongs to a solution off its atoms" | used only for S_{T,theta}, theta not in Theta(nu_T), where it is true by definition. Theta(nu) is not canonical, but the theorem holds for every class of surfaces that contains these S_{T,theta}; the small class makes it stronger | used correctly |
| Corollary | T -> nu_T is norm continuous, so the preimage of every norm Borel set, in particular of every weak-* Borel set, is Borel; trees with an infinite branch are Sigma^1_1-complete | correct |

## 2. Issues and exact fixes (none is fatal)

**F1 (5.4, a hypothesis is not mentioned; to be fixed).** Insert before "By [2], Theorem 5(a), e^{i theta}nu is the sum ...": "M is connected (9.2 (4); the proof there uses only 5.1 and 5.3). So (N_e), which holds for Z, holds for f o Z, too ([2], 5.1), and [2], Theorem 5(a), can be applied to (M,iota,eps,f o Z)." *What depends on it:* that nu_f exists for every f, so all of Sections 6 to 8.

**F2 (Section 0, definition of "balanced"; to be fixed).** The sentence "If Z' is another embedding of (M,iota), then (M,iota,eps,Z') gives another measure nu' in U" is known only if (N_e) holds for Z'. Replace it by: "If Z' is another embedding of (M,iota) and (N_e) holds for it - this is so for every embedding if (M,iota) is connected ([2], 5.1) -, then (M,iota,eps,Z') gives another measure nu' in U." All surfaces in Theorems C1 and C2 are connected, so nothing else changes.

**F3 (sentence after Theorem C2; wording).** "So the equation at the atoms cannot be replaced by a Borel condition on the measure" can be misunderstood: for a given measure the equation at its atoms *is* a Borel condition, and the set of all solutions is a Borel set in M(C). Replace the sentence by: "So one cannot decide by a Borel condition on nu in U, nor by a Borel condition on the surface and the sign, whether the surface carries a solution: the words 'there is an embedding' cannot be removed." With this the title and the first lines say exactly what is proved.

**Cosmetic.** (a) Title: "(Theorems C1 and C2)". (b) "Used from other texts": add [1], 1.3 (Z is injective on M/iota) and (P), used in 5.3 and 9.2 (4), and [2], 1.4 and 5.1. (c) 8.5: "f'(z_v), f''(z_v)" for z_v in E are defined by series, as said in 8.2 and 8.4; repeat it in (8.8).

## 3. The points that decide the validity (own derivation)

1. *Why all embeddings are f o Z with f injective only off E.* At a hole H_c the factors psi_k make F small (|P_c| <= 2^{1-k} on |zeta_c| = sig_k), so the flux through curves around H_c tends to 0 and almost no orbit comes to H_c. So the surface does not see that E is a set of positive length: it is there like a point, and Z can be composed with every injective holomorphic function on S^2\E. Conversely F^2 is meromorphic off E, and an orbit is a straight line for W = int F dz also across a cut, because it cannot run back in itself. Nothing else about the surface is used.
2. *Why the equation at z_v becomes y_v = sum of the y_c.* On a circle |z-z_v| = t between two generations of children F = (m/zeta)(1+b zeta+O(eta)) and f = x+beta(zeta+B zeta^2+O(t eta)); the integral of F/(f-x) is (m/beta)(b-B)+O(eta/t). B gets +L_v y_c from every child whose room lies outside of the circle, -L_v y_v from the own hole, and b_v is of size 1/r_v <= eps_v L_v; at the root b = Lam = L_o. This gives 1 = sum y_c at the root and y_v = sum y_c below, up to summable errors. A well-founded tree gives y = small by induction; a branch gives the solution y = 1 along it.
3. *Why all radii are needed and hold.* Between two generations C_r changes by an integral over a part of N_c with a mass of size (w_v/r_c)rho_c and a kernel of size 1/r_c; the product is about w_v(L_v/r_c)^{1/2} and tends to oo. Only the symmetry saves the limit: nu is imaginary on N_c up to e_c, f is real on R, so the real part of the integral is small and the imaginary part is 0.

4. *The theorem does not depend on how the limit at an atom is taken.* One could suspect that it comes only from the sharp limit in (0.2). It does not: (ii) uses the equation only at the radii tau_i, and the computation in Lemma 5(b) is the same for all radii in (tau_i,2tau_i), with the same error O(eta/t). So C_r(x_v) is constant up to o(1) there, and (ii) holds as well if "balanced" is defined by the means (0.3) of [2], or by the limit along some of these radii only. (i) gives the strongest version, all radii. So Theorems C1 and C2 are true for both notions, with the same proof. (This could be said in Remark (1) of Section 10.)

## 4. Attempts to refute

* *Trees without children, T = {()}:* only two atoms, E empty, f a Moebius map; the balance at z_j needs f^{-1}(oo) = z_j+1/b_j (or z_j is sent to oo). These are two different points, and sending one atom to oo does not balance the other one: no balanced embedding, in agreement with (ii). With one copy only, one atom could be sent to oo; so the two copies are needed.
* *Embeddings that turn the inside out in one copy:* 7.1 chooses the other copy. *Embeddings for which x_v = oo:* excluded in the chosen copy.
* *An atom with infinitely many children, all y_c equal to a small constant:* the partial sums would be unbounded, against (7.4) (limsup of partial sums must stay near y_v, |y_v| <= C). Oscillating partial sums are covered by the limsup.
* *Uncountably many branches, points p_s:* E contains segments anyway; 5.1 needs only the flux, not a capacity.
* *Dependence on theta:* f_y does not depend on theta; Theta(nu_T) is never needed uniformly.
* *A Borel condition that is not invariant under isomorphism:* also excluded, because BB is arbitrary.

## 5. Opinion: does this settle the part "solutions with atoms"?

**For complex measures yes, in the negative sense, if one asks for a test. For the question on the sheet as a whole no: positive measures with atoms remain, and this is the class of the source.**

*What is settled.* The sheet names as open "which surfaces with two or more ends, and for positive measures which combs with atoms, have an embedding that satisfies the equation at all atoms". Theorem C2 answers the first half for complex measures in general: no Borel condition on the surface and the sign decides it. By Theorem 5 of [2] every finite complex solution is a surface with a sign and an embedding, with one equation at every atom; Theorem C2 says that the embedding cannot be eliminated from this description by any Borel condition. In this sense Theorem 5 has its final form for general complex measures.

*What is not settled.*
1. **Positive measures with atoms.** In the source "measure" means a non-negative measure, and atoms are not excluded. The measures nu_T are neither positive nor real (4.5: they are imaginary on the ring cuts), and the text claims nothing about combs. Which combs with atoms have a balanced embedding is as open as before, also in the negative direction. The same is true for real measures and for measures that consist only of atoms.
2. **Finitely many atoms, or only isolated ones.** The example needs atoms at which infinitely many other atoms accumulate. For isolated ends the situation is different, see the remark. An explicit criterion is open there, too.
3. **A list in the sense of the sheet** ("objects that one can choose, and a rule that makes measures from them"). A set that is not Borel can still be the image of a simple set of free data. Theorem C2 excludes a test on the surface; it does not exclude a parametrization of the solutions in which surface and embedding are produced together.

*Remark (mine, a sketch, read by nobody else).* Call an end isolated if a small loop of it has a deep side without jumps of eps and without other ends. Let S be connected, with (S), (P), and with isolated ends only. The embeddings Z with int Z dkap = 0 (every embedding is one of them after a Moebius map) form a compact set in L^2(kap): the compactness argument of [1], 4.3, needs only (E2), and (E1) to (E3) pass to the limit (Z_psi = Z x Z_phi, weak times strong convergence; (E3) by connectedness). At an isolated end the end point x_j(Z) and the balance point a_j(Z) depend only on the Taylor coefficients up to order 2 of an injective holomorphic function, so they are continuous in Z. By [2], Theorem 5(c), S has a balanced embedding if and only if the compact set of all (Z,a), a in S^2, with x_j(Z) = a or a_j(Z) = a for every j, is not empty. If the relation is Borel in S (not written out), this is a Borel condition (Borel sets with compact sections, Kechris 28.8). So atoms that are not isolated are necessary for an example like nu_T; the text leaves this open under "Not claimed".

*Suggested sentence for the sheet:* "For complex measures with atoms no Borel condition on the surface and the sign decides whether there is an embedding that satisfies the equation at all atoms (Theorem C2); the example has infinitely many atoms that are not isolated. Open: positive measures with atoms, and an explicit criterion for finitely many ends." *On the label:* with this theorem alone I would keep "partial, because of the atoms", now with the reason "positive measures with atoms"; if the panel takes the question for complex measures only and accepts a proof that no Borel test exists as an answer, "solved" is defensible for that class.

## 6. Not checked

[1] and [2] beyond the statements used here (I audited parts of both before); the quotations from Kechris (27.1, 17.25, 28.8) are from memory. F1 to F3 and the remark in Section 5 are my texts and have not been read by anybody else.
