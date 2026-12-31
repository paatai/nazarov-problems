Curated by Paata Ivanisvili

# N054, surfaces with several components: hostile audit 1 (0.1, Theorems H1, H2 with Lemmas 1, 2 and the Corollary, Lemma 3, Proposition H5) of `n054_components_audit_version/constructor_B_components.md`

Started: 2026-12-30 21:11 PST. Hostile auditor 1. Finished: 21:37 PST. Not opened: other reports on this text.

## 0. Verdicts

| part | verdict |
|---|---|
| 0.1 setting, components, embeddings, balance | VALID WITH FIXES (F1, F2: two reasons) |
| Theorem H1 (a), (b), (c) | VALID (F3: name (S2)) |
| Theorem H2 (a), (b); 2.1 | VALID |
| Lemma 1 | VALID (F4: one sentence on the orbits) |
| Lemma 2 | VALID |
| Corollary, first sentence (no ends) | VALID |
| Corollary, second sentence (plane domains) | VALID WITH FIX (F5): it needs "a.e. orbit stays in O_i"; if only a.e. point is in O_i, it is false (example 3.5) |
| Remark on components that are not a.e. open | VALID |
| Lemma 3 | VALID WITH FIX (F6: del_j instead of del) |
| Proposition H5 (a), (b), last Remark | VALID |

No gap in the main statements, nothing wrong in H1, H2, Lemma 3, H5. The most important remark is F5: it concerns only the translation of the Corollary into the class O_SB.

## 1. Table: step - what I checked - result

### 1.1 Section 0.1 (setting, components, balance)

| step | what I checked | result |
|---|---|---|
| at most countably many components | the measure algebra of the invariant sets is atomic: a diffuse part would carry an invariant g with null level sets; by Fubini g(phi_s psi_t x) = g(x) for a.e. (s,t), and by (S2) these points fill a set of positive measure; sigma-finiteness gives countably many atoms | correct |
| M_i has (S), (P) | (S) is a statement on orbits of a.e. x, which stay in M_i; (P) for a.e. choice of points in M_i, a set of positive measure in M^n | correct |
| **"an isolated end lies in one component"** | on V_+ the flows are the translations of W = m log q on a connected punctured disc; so an invariant set contains almost all or almost nothing of V_+, and with iota the same for V | true; no reason in the text: F1 |
| (N_e) without an embedding | implies (N_e) of [2] for every embedding, because Z(abs(q_j) < 1/k) shrinks to Z(x_j) for each j | correct |
| the other direction | surfaces of measures satisfy (N_e) of [2] for one embedding; that they satisfy the new form is needed when H1 to H6 are applied to them, also in Lemma 3, where (N_e) for e^{i th}nu comes from [2], Theorem 5 (b); true, by moving the ends with large j into the rest | reason missing: F2 |
| (E2) for M | sum over i of 2 int_{Z_i(M_i)}h <= 2 int h for all h iff the images are disjoint up to null sets ([1], (1.6)) | correct, also for infinitely many i |
| balance | [2], Theorem 5 (a) needs (S), (N_e), an embedding; no other component comes near Z(x_j), because U_i contains a punctured neighbourhood of Z(x_j); so the atoms stay isolated and [A], Lemma 1, applies | correct |
| nu = sum nu_i, products 0 | (0.1) of [2] on each M_i; supports of the transforms disjoint up to null sets | correct |

### 1.2 Theorem H1

| step | what I checked | result |
|---|---|---|
| (a), [B1] 5.1 | read in version 4: used are int abs(Z_phi)^2 <= 8 pi on all of M, absolute continuity along both flows, and that for a.e. y the points phi_s psi_t y, abs(s), abs(t) < d, have positive measure ((S2)); neither (P) nor connectedness; the random points y_j have a law with a positive density on all of M; for embeddings the exceptional segments of [B1] do not occur | correct; the text does not mention that (S2) is used: F3 |
| (a), [B1] 5.2, 5.4 | limits of (E1), (E2) on M; {Z = z} is invariant; on the connected M_i null or full | correct |
| cases | int Z^n dlam_i -> int Z dlam_i; modulus 1 iff constant | correct |
| (b) | g_n omits in abs(q) < r three values that tend to three different limits; Montel after Moebius maps S_n -> S; convergence of the second derivative if g(0) is not oo | correct |
| (c) | Hersch, then a rotation from the left; the maps T_n are affine, so balance is kept | correct |

### 1.3 Theorem H2, Lemmas 1, 2, Corollary

| step | what I checked | result |
|---|---|---|
| 2.1 | Z = f o Z_0 with f holomorphic on O, not constant on any component; Z_0(Y) = O up to a null set, because Cc nu_0 is not 0 a.e. on O; so Z(Y) = f(O), open; open sets with a null intersection are disjoint | correct |
| E_i not empty | M has at least two components; every other U_k is open, not empty, and in E_i | correct, for every i |
| Lemma 1, free disc | R_n^{-1} -> id uniformly on compact sets, so abs(w-w^*) < rho/2 is free for R_n o Z; t_j is not even in the closure of Del, because U contains a punctured neighbourhood of t_j | correct |
| Lemma 1, points w_k | (t_j-w)^{-3} have different poles, so they are linearly independent on every disc, and a non-zero determinant exists | correct |
| Lemma 1, system | second coefficient of T o Z^n: T'(t)D+(1/2)T''(t)A^2 with T' = 1-sum lam/(t-w)^2, T''/2 = sum lam/(t-w)^3; the system is as printed; limit matrix -A_j^2(t_j-w_k)^{-3}, invertible; right side D_j^n -> 0 | correct |
| Lemma 1, injectivity | on abs(w-w^*) > rho/3: abs(w-w_k) >= rho/6; also at oo; every orbit of R_n o Z stays in the closed set abs(w-w^*) >= rho/2 for all times (continuity), so T_n is used only where it is injective, and (E1) to (E3) are kept | correct; the sentence on the orbits is missing: F4 |
| Lemma 2 | unbounded means positive area outside of every disc, so U_k has points b_n -> oo; an end of M_i at oo would fill a punctured neighbourhood of oo, against b_n in E_i; R_n(b_n) = oo, so R_n o Z_i is bounded; T_n is bounded on bounded sets off the disc | correct; M_k unbounded only on a null set does not occur by the definition |
| 2.4 (H2 (b)) | infinitely many disjoint discs in one disc; (E1), (E3) on each piece, (E2) by disjoint images (0.1); balance is kept by affine maps; the free disc for M' comes from U_i, i in I_b | correct |
| 2.5 (H2 (a)) | (1) from E_i; (2): of two components without bounded balanced embeddings one has finitely many ends, Lemma 2 applies to it | correct |
| Corollary | without ends every embedding is balanced, and a Moebius map makes the exception bounded, too | correct |
| Remark, components not a.e. open | (1),(2) => embedding uses no openness; for the converse with one component M_0 not a.e. open: apply Lemma 2 to i = 0 and k a.e. open, or to two a.e. open ones | correct |
| Corollary, second sentence (plane domains) | sources read: Oikawa, No. 4 (the regions of class O_SB = O_SD "coincide with those possessing merely weak boundary components"), and Jurchescu, Pacific J. Math. 8 (1958), 791-809, Theorem 11: the quotation is right. **But the embeddings of M_i are all injective holomorphic maps of O only if a.e. orbit stays in O**; [B], 0.4 allows orbits that leave O at a null set of times, and then the sentence is false (example in 3.5) | needs the condition: F5 |

*Numerical test of Lemmas 1, 2 (my own code; it proves nothing).* X = D with 2, 3, 4 ends, c_j^* such that the unbounded map f_0 = (1+z)/(1-z) is balanced; b_n = -n, the points w_k at random in a disc of the left half-plane, rho = 1.5. T_n o R_n o f_0 has the prescribed second coefficients (error <= 2e-8), its values stay below about n, and sum abs(lam) falls like 1/n. The number 36 rho^{-2} sum abs(lam), which is < 1 if the injectivity proof of the text applies, is for n = 20, 2e3, 2e5, 2e7:
2 ends: 3.4e2, 4.1, 0.040, 4e-4; 3 ends: 5.1e3, 67, 0.70, 7e-3; 4 ends: 3.1e4, 4.5e2, 4.2, 0.051.
So "for large n" can mean very large n; the limit is as in the proof.

*Simple examples (attack 7); one disc D with one end at 0 and the number c^* on every component.*
(i) Two components with abs(c^*) < 2: both are bounded, an embedding exists. (ii) abs(c_1^*) >= 2, abs(c_2^*) < 2: M_1 by 1/zeta (end at oo, the unit disc is free), M_2 bounded and small in the free disc; an embedding exists. (iii) abs(c_1^*), abs(c_2^*) >= 2: a balanced f without a pole in D is a Koebe function with abs(c^*) = 2 and has full area; every other balanced f has a pole in D (at 0 or at another point, for example zeta/(1-c^*zeta)), so its image contains a neighbourhood of oo. Two such images are never disjoint: no embedding, and (2) fails. (iv) A component all of whose embeddings have full area: (1) fails, and no other component has room. (v) Two half-planes: both components are also discs, without ends all is bounded. H2 gives the right answer in all these cases, and H5 (a) is the general form of (i) to (iii).

### 1.4 Lemma 3 and Proposition H5

| step | what I checked | result |
|---|---|---|
| R near y_j | m_j^2 = alp_j G(y_j), gam_j+G'/G = 2c_j^*; the other terms are O(1) | correct |
| size of R, zeros | sum 2^{-j-2} = 1/4; bounds 1/4+1/4+1/16 and (15/16)4-5/4 = 2.5; exactly two zeros in the ring A_j (double pole, winding number 0); abs(R) <= 5.5 on A_j | correct |
| radii rho_l' | dist(z(y_j),C') <= 2.1 rho_l for the B_j that meet the ring, sum of the diameters <= 3rho_l/16 | correct; each B_j is then inside or outside of every disc |
| flux | circles and folds inside of B^del, abs(R) <= 5/4 there; <= C_1 del | correct |
| flows | limit point in C', since y_j, zeros, poles, folds accumulate only there; points with dist >= s_0 are not in B^del for del < s_0/2 | correct |
| (N_e) | finite measure (finitely many B_j are left); variation at the ends 2 pi abs(m_j) times a constant, sum finite by (iv). **"the discs abs(q_j) < del of the finitely many other ends"**: del can be larger than rho_j | trivial correction: F6 |
| sign | length of a cut <= 20 abs(alp_j)^{1/2}; winding number 2 around it; variation summable by (iv) | correct |
| (a) | abs(a_2) <= 2 with equality only for Koebe functions (unbounded); p = r zeta+2r(1-r)zeta^2+..., so all values abs(c) < 2 occur for bounded functions | correct |
| (5.1) | without a pole 6/(1-abs(zeta)^2); with a pole f''/f' = g''/g'-2g'/g, g = 1/(f-a), abs(g) bounded below off p, Koebe for g' | correct |
| Jensen | u = f''/f'-f_th''/f_th' has at most a simple pole at p, U = (zeta-p)u; zeros at all y_j but at most one; log(r/abs(y_j)) >= 2^{-k-1}, so the left side is >= (4^k-1)2^{-k-1}, the right side O(k) | correct |
| end | u = 0 excludes a pole, f' = alp f_th' | correct |
| sectors | area th rho^2/2+O(rho); common vertex; the case th = 2 pi (slit plane) included | correct |
| example | k+1 components with the angle 2 pi/k: any k fit, k+1 do not | correct |
| last Remark | from Lemma 2: if two components have no bounded balanced embedding, each of them must have infinitely many ends | correct |

## 2. Issues and exact replacement texts

No fatal point. F5 corrects a sentence that is false in its literal reading; F1, F2, F4, F6 close small holes in proofs; F3 names what is used.

**F1 (0.1, an isolated end lies in one component).** Replace "an isolated end lies in one component." by

> an isolated end lies in one component [on V_+ the flows are the translations of W = m log q ([A], 0.1), and V_+ is connected in this coordinate; so a set that is invariant under phi, psi contains almost all or almost no points of V_+, and iota exchanges V_+ and iota V_+].

**F2 (0.1, (N_e)).** Replace "[For every embedding Z the sets Z({|q_j| < 1/k}) shrink to Z(x_j); so this is (N_e) of [2] for every embedding.]" by

> [The V_j are chosen pairwise disjoint, and {|q_j| < 1/k} means V_j if 1/k > rho_j. For every embedding Z the sets Z({|q_j| < 1/k}) shrink to Z(x_j); so this implies (N_e) of [2] for every embedding. Conversely let (N_e) of [2] hold for one embedding Z, with A^k, C_j, V_{k,j} and with a rest of variation d_k -> 0. For n = 1, 2, ... choose J_n with sum_{j > J_n}C_j <= 2^{-n} and then k = k_n > k_{n-1} so large that d_k <= 2^{-n} and V_{k,j} lies in Z({|q_j| < 1/n}) u {Z(x_j)} for j <= J_n. Count the parts j > J_n to the rest. The new rest has a variation <= 2^{1-n}, and a variation r_{n,j} in {|q_j| < 1/n}, sum_j r_{n,j} <= 2^{1-n}. So the sets A^{k_n} have the property above with C_j+sum_n r_{n,j} in place of C_j. Hence the surfaces of measures ([2], Theorem 5 (b)) satisfy it, if their ends are isolated.]

**F3 (Section 1 (a)).** Replace "[B1], 5.1, uses only this bound and the absolute continuity along the orbits, not (P) and not that M is connected;" by

> [B1], 5.1, uses only this bound, the absolute continuity along the orbits and [B1], 1.2, that is, (S2); it uses neither (P) nor that M is connected [the law of the random points has a positive density on all of M, so by 1.2 they come near a.e. point of every component; the exceptional segments there do not occur for embeddings];

**F4 (2.2, end of the proof of Lemma 1).** Replace "T_n = T with lam = lam^n; the properties (E1) to (E3) are preserved by injective holomorphic maps." by

> T_n = T with lam = lam^n. Del' is free for Z^n, and the derivative of Z^n along phi is not 0 a.e. ([1], Lemma 1); so Z^n is outside of Del' a.e. on M, and by continuity at all times of a.e. orbit. The closed set S^2\Del' lies in the domain of T_n, and there T_n is injective and holomorphic. So (E1) to (E3) are preserved.

**F5 (Corollary, second sentence).** Replace "For a component that is a plane domain this is a well-known property: the domain has a bounded injective holomorphic function that is not constant;" by

> Let O_i be connected and let a.e. orbit of M_i stay in O_i for all times (as in Lemma 3 below; [B], 0.4, requires only that a.e. point is in O_i). Then the embeddings of M_i are exactly the injective holomorphic maps of the plane domain O_i into S^2 [they are absolutely continuous along these orbits, and (E2) is injectivity], and "M_i has a bounded embedding" is a well-known property: the domain O_i has a bounded injective holomorphic function;

and add after the reference to Oikawa:

> (see also Jurchescu, Pacific J. Math. 8, 1958, 791-809, Theorem 11). If orbits leave O_i, only those injective holomorphic maps of O_i count that are absolutely continuous along a.e. orbit, and there may be no bounded one although O_i has bounded injective functions.

The last sentence is proved by the example in 3.5.

**F6 (5.2, (N_e)).** Replace "Remove from M the part over B^del and the discs |q_j| < del of the finitely many other ends. The rest has finite measure; its indicator function jumps at the circles and folds with a variation <= 2C_1 del, and at |q_j| = del with a variation <= C_1|m_j|;" by

> Let rho_j be so small that {|q_j| < rho_j} lies in B_j. Each B_j is inside or outside of every circle |z-c_l| = rho_l', and only finitely many B_j are outside of B^del (as subsets of X'), since the z(y_j) accumulate only at C'. Remove from M the part over B^del and, for these finitely many j, the discs |q_j| < del_j = min(del,rho_j/2). The rest has finite measure; its indicator function jumps at the circles and folds, which do not meet the B_j, with a variation <= 2C_1 del, and at |q_j| = del_j with a variation <= C_1|m_j|;

**Cosmetic.** (C1) 5.3, Jensen's formula: add "(if U(0) = 0, divide U by a power of zeta)". (C2) th is the direction in Lemma 3 and the angle of the sector in 5.3; use two letters. (C3) Corollary: "that is not constant" is superfluous after "injective". (C4) 2.3: add "(if oo is in U_k, Z_i is bounded, because U_k is open)", so that "b_n in C, b_n -> oo" is clear in every case.

## 3. Points that decide the validity (own derivations)

**3.1. Compactness without connectedness (H1 (a)).** What [B1], 5.1, needs: for a.e. y a random point y_j with abs(s), abs(t) < d, y_j = phi_s psi_t y. The set of these points has positive measure by (1.1) of [B1], which is a consequence of (S2) at y alone; its probability is positive, because the law has a positive density; so almost surely one of the y_j lies in it. Nothing is said about other components, and no orbit has to be recurrent. The limit is taken on all of M at once, so (E2) for the limit is again (E2) on all of M, and this contains the disjointness of the limit images. Connectedness enters only in 5.4 (the invariant set {Z = z} in M_i). So the dichotomy "embedding or point" on every component is complete.

**3.2. Lemmas 1 and 2.** For T = w+sum lam_k/(w-w_k) and Z^n = t+Aq+Dq^2+...: [T o Z^n]_2 = T'(t)D+(1/2)T''(t)A^2 = D-sum_k lam_k(D/(t-w_k)^2-A^2/(t-w_k)^3). With D = D_j^n -> 0 the system is a small perturbation of -A_j^2(t_j-w_k)^{-3}, an (m x m) matrix that is invertible for suitable w_k, as (t_1-w)^{-3}, ..., (t_m-w)^{-3} have poles at different points. The finiteness of the number of ends is used here and only here: with infinitely many ends there are infinitely many conditions, and H5 (b) shows that then Lemma 2 is false (two sectors). The rest of Lemma 2 is the choice of b_n in the image of the other component. It does not matter how thin U_k is near oo: one free disc around b_n is enough, its size is not used.

**3.3. H2 (b).** Affine maps are the only freedom that is used for the bounded pieces, so balance is never in danger; (E2) for infinitely many pieces is the sum of the areas of disjoint sets. The only information that passes between the pieces is "one disc is free".

**3.4. Lemma 3 and 5.3.** The flux through a circle abs(z-c_l) = rho_l' is int abs(R)^{1/2}abs(dz) <= (5/4)^{1/2}4 pi rho_l; the sum over l is O(del). If a trajectory of length < l stops at C', it enters B^del for every small del, and points outside of B^del can do this only in a set of measure <= l C_1 del. The area of q near C' may be infinite (the double poles y_j accumulate there), and the text avoids it correctly by the condition dist >= s_0. In 5.3 with h = 2^{-k-1}: log((1-h)/(1-2h)) = h+(3/2)h^2+... >= h, so 4^k-1 zeros on one circle give at least (4^k-1)2^{-k-1}, which grows like 2^{k-1}, against O(k).

**3.5. Example for F5: an a.e. open surface without ends, with O a simply connected plane domain that has bounded injective functions, but without a bounded embedding.** Let S be a square whose four sides are folded at their midpoints (a flat sphere) and I a closed segment in its interior. Take a dense sequence in the interior of I. Inductively let c_k be its first member that is not in the closures of the earlier gaps, let 0 < d_k <= 2^{-k} be such that the disc B(c_k,d_k) lies in the square and does not meet the earlier gaps, and let G_k be the open interval in I with the centre c_k and a length g_k so small that sum g_k < abs(I) and 2 pi/log(d_k/g_k) <= 2^{-k}. The gaps G_k are dense in I, and E = I without all G_k is closed and has positive length. X: cut S along every G_k and fold each of the two sides of G_k at its midpoint; on E nothing is changed, the orbits pass straight through. The area is finite, and eps = 1 on the square has finite variation. Let X_n be the surface in which only G_1, ..., G_n are treated in this way. It is a closed sphere (each gap gives two cone points of angle pi and one of angle 4 pi; Euler characteristic 2). A compact orbit piece meets I only finitely often, so finitely many typical orbit pieces of X are orbit pieces of X_n for large n. Hence (S) holds (almost every point of E is a point of density of E), closed orbits exist only in countably many directions, and (P) holds if the directions of phi and psi are not among them and not parallel to I (a closed orbit of X is a closed orbit of some X_n, and X_n is a sphere). By [B1] there is an embedding Z_0. It is holomorphic and injective on the Riemann surface X\E, which has full measure; so M is a.e. open with O = Z_0(X\E). (O is not artificially small: in X every point of E is a limit of cone points of angle pi.)
(1) *O has a bounded injective holomorphic function.* X\E is simply connected (it is the disc S\I together with open boundary arcs that are folded), so O is. A set of orbits of positive measure crosses E, and there Z_0 has values in S^2\O; as a.e. orbit avoids a given point ([1], proof of Lemma 1), S^2\O has more than one point. So O is conformally a disc.
(2) *M has no bounded embedding.* Let h be one, abs(h) <= R_0. Let chi_k = 0 for abs(z-c_k) <= g_k, chi_k = 1 for abs(z-c_k) >= d_k, and logarithmic between; its energy is 2 pi/log(d_k/g_k) <= 2^{-k}. Let v_n = inf_{k > n}chi_k and u_n = h v_n. u_n is 0 near every G_k with k > n. Near a point of G_k with k <= n we have v_n = 1 (the discs B(c_i,d_i), i > n, have their centres on the line of I and do not meet G_k), u_n = h, and X_n is folded as X. Along a.e. orbit through E h is absolutely continuous. So u_n is in W^{1,2}(X_n). With del = (1/2)(d_x-i d_y), dbar = (1/2)(d_x+i d_y) we have dbar h = 0, and on the closed surface X_n int abs(del u_n)^2 = int abs(dbar u_n)^2 <= R_0^2 2^{-n}. As del u_n = v_n h'+h del v_n, int v_n^2 abs(h')^2 -> 0; and v_n -> 1 a.e., because sum d_k^2 < oo. So h' = 0 a.e., h is constant, a contradiction to (E3). QED
So O is not in O_SB, but by the first sentence of the Corollary no M with this component and at least one more a.e. open component without ends has an embedding. This does not touch Theorem H2 or the first sentence of the Corollary (they speak of embeddings of M_i); only the translation into function theory of O needs the condition on the orbits.

## 4. The points of attack of the task, and attempts to refute

| attack | answer |
|---|---|
| (1) countably many components; end in one component | both right; reasons in 1.1; F1 |
| (2) [B1], 5.1, 5.2 without (P), without connectedness | right; read line by line; only (S2), (E1), (E2) are used; F3 |
| (3) images open; E_i not empty | right for every i, because M has at least two components (for a connected M nothing like (1) is claimed or needed) |
| (4) the linear system, limit matrix, injectivity | right (own derivation 3.2 and numerical test); F4 for the orbits |
| (5) an end of M_i at oo; b_n; M_k unbounded only on a null set | no end of M_i at oo, because it would fill abs(w) > R; b_n exist, because U_k is open and unbounded; "bounded" is defined up to null sets, so the last case does not occur |
| (6) infinitely many pieces, (E2) | right (3.3) |
| (7) simple examples | H2 agrees with all of them (end of 1.3) |
| (8) rho_l', folds, (N_e), sign | right; F6 (del_j) |
| (9) Jensen, uniqueness of f, sectors | right; C1 |

*Further attempts.* (a) *Balance lost by a Moebius map:* R_n is not affine, so R_n o Z_i is not balanced; the correction T_n repairs exactly this, and it does not move the free disc into the image, because it is injective outside of abs(w-w^*) <= rho/3. (b) *Many ends in total, but finitely many on every component:* H2 (a) allows it; nothing in 2.3 to 2.5 uses a bound that is uniform in i. (c) *Two components with infinitely many ends:* H5 (b) shows that (a) fails there, and the text says so. (d) *A component that is not a.e. open:* checked with the Remark: with at least two a.e. open components and finitely many ends the converse holds; I checked the cases i = 0 (free discs and the points b_n from an a.e. open M_k) and i >= 1 (free disc from the other a.e. open component) separately. (e) *Limits in H1:* a component that shrinks to a point p can shrink into the image of another component; the text claims nothing about p. (f) *Uniqueness in 5.3 with an end at oo:* if f(y_j) = oo, one zero of U is lost, and only one; the count 4^k-1 is right. (g) *Orbits that leave O:* this gave F5.

## 5. Question of the source, credit, not checked

The question ("which surfaces with several components have embeddings with disjoint images") is answered by H2 for a.e. open surfaces, if at most one component has infinitely many ends, in terms of one component at a time; this is stated correctly, also in the plain words at the beginning. H5 (b) is a correct proof that for infinitely many ends no criterion for k components at a time can exist. The credit to Ahlfors-Beurling, Sario, Jurchescu, Oikawa is right (I read the relevant passages of two of the sources). Hersch, Montel, Bieberbach with equality, Koebe, Jensen are used correctly.
*Not checked (not my part):* H3, H4, H6 (Sections 3, 4), the numerical check in Section 6, the general theory of [2] (Theorem 5) and of [B2] (Theorem B2), which I used as stated. *Read again for this audit:* [B1], 1.1, 1.2, 5.1 to 5.4; [B], 0.4, 4.1, 4.2, Lemma 8; [A], Lemma 1; [1], Definitions 1 to 4, (1.6), 5.2; [2], Definition 5, 5.1.
