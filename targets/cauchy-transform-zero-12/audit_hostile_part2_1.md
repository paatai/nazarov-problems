Curated by Paata Ivanisvili

# N054, constructor_A_ends2.md: hostile audit, part 1 (Sections 8, 9, 10, 11)

Audited text: `EX/n054_ends2_audit_version/constructor_A_ends2.md`, md5 8b515a07d0629d0427ae4e7ab666f529. Audit started 30 December 2026, 20:34 PT.
Section 12 is checked by another auditor. constructor_B_ends.md and blind reports were not opened.

## Result

**No statement is wrong, and no fatal gap.** Theorems E3, E4, E4', Proposition 13 are proved; I have derived every step again, and tested Proposition 13, (10.2), (GI_n) with my own program on the disc with three poles. All points of attack named by the author hold: x_0 not isolated (C.1), no periods and signs, Step 2, Step 4 (exact identity), Step 5 (C.2), lam_i^n -> 0, a.e. convergence (C.3), (B2).

**One real gap in the text: Theorem E5, "SS is analytic".** The flows in the space (ii) are classes modulo null sets, (S) and (P) are conditions on points. The theorem is true. Text T3 (Issue 3) repairs the proof without expressing (S), (P): two larger analytic sets are separated, with polygons whose vertices have laws with densities. Two small gaps in the same proof: the constant C (T4a) and the choice of the sets A^k (T4b). The Remark on the space of the measures needs injective curves as a condition (T7).

**Fixes of wording that matter for the sheet:** 8.3 "the border line is exact" is too strong; the case of finitely many ends in C that are not isolated is not covered (T2). 13.1 describes E4 (iii), not E4' (T6). E4' must say "without constant term at x_1", and x_0 has to be chosen (Issue 5). a_0(Z) must be defined (T1).

**The question of the panel reader (Section F):** formally answered for connected surfaces with isolated ends: a necessary and sufficient condition on the surface, and it is Borel. With area 0 and connected complement of the support it is a list of polynomial systems (E4 (iii)); in general it is a countable list of approximation tests (E4'), close to the definition. Not covered: finitely many atoms that are limits of charges, the end at oo as a limit (in E4, E4', E5), several components, a finite criterion for three or more ends, existence of the sign, a list by free data.

## Verdict per statement (VALID / VALID WITH FIXES / GAP / WRONG)

| Statement | Verdict | Time (PT) |
|---|---|---|
| Theorem E3 (a) (compactness; Z(x_0) = oo for x_0 not isolated) | VALID | 20:40 |
| Theorem E3 (b) (finite sets of ends) | VALID WITH FIXES (Issue 1: a_0 is not defined in 8.1) | 20:40 |
| Statement 8.3 | VALID WITH FIXES (wording too strong: Issue 2, text T2) | 20:52 |
| Proposition 13 | VALID | 20:40 |
| Theorem E4 | VALID | 20:43 |
| Theorem E4' (10.8) | VALID WITH FIXES (one clause of the statement and two sentences: Issue 5) | 20:54 |
| Theorem E5 | VALID WITH FIXES (the text for "SS is analytic" has a gap; repaired by T3, Issue 3; also Issues 4, 7) | 20:50 |
| Section 13.1 to 13.3, as far as they concern surfaces | VALID WITH FIXES (13.1 too strong for E4': Issue 6, text T6; one line for 13.3: Issue 8) | 20:54 |

## A. Tests on explicit examples

Own program (not the author's): X = unit disc, disc points y_1 = 0, y_2 = 0.45+0.1i, y_3 = -0.2-0.5i, orders <= 3 at each (9 complex coefficients). Here everything is explicit: S_A = sum A_{jl}(q-y_j)^{-l}, K_A = sum conj(A_{jl})(q/(1-conj(y_j)q))^l.

| Test | Result |
|---|---|
| (9.1), <f,K_A> = pi(A,bet(f)), numerical integral over the disc, 4 random A, f = an entire function | relative error 4e-6 (error of the grid) |
| (9.1) for f = K_B | 1e-5 |
| symmetry 10.3 (a) of (A,bet(r_B)) and of (A,bet(S_B)) | 3e-12 |
| (10.2) for h = 1/q+cq, c = 0 | -74.0179 = -74.0185 |
| (10.2), c = 0.46+0.39i | -73.8690 = -73.8691 |
| (10.2), c = -0.95 | -15.80304 = -15.80306 |
| largest quotient of the two sides of (GI_n) over all A, c = 0; 0.6e^{0.7i}; -0.95; i | 0; 0.6000; 0.9500; 1.0000 (= \|c\|; equality for a slit, as it must be) |
| the same for maps that are NOT injective: c = 1.05; 1.4i | 1.48; 37.1: (GI_n) is violated already for n = 3 |

*Constant C in E5:* for k = (2q_1/rho_1)^N the sup norm on |q_1| = rho_1/2 is 1 and the Dirichlet integral inside is pi N: no estimate from the same circle (Issue 4).
*Reflected orbits (Issue 7):* F = the Cauchy transform of a solution on an arc, F^- = -F^+ there. The straight orbit goes through the arc and changes the sheet; the reflected one, z(d+a) = z(d-a) on the other sheet, satisfies dz/ds = eps/F, too. Both flows are in the space (ii); only the first one is the surface of nu.

## B. Line by line: step - what I checked - result

| Step | What I checked | Result |
|---|---|---|
| 8.1, a_j | a_j = z_j+m_j/C(nu)(z_j) with C(nu)(z_j) = -m_jc_j/A_j | correct, never z_j |
| E3 (a), convergence | [B1], 5.1, 5.2 for maps into S^2 with energy <= 8 pi, without exceptional segments | correct |
| E3 (a), at x_1 | g_n omits oo (half-orbits of x_0 cannot converge to an inner point of the cylinder x_1); Koebe; limit injective | correct |
| E3 (a), other isolated ends | g_n(\|q_1\| < rho_1) contains \|z\| < rho_1/4, so 1/Z_n is bounded there; the limit is Z o q_j^{-1}, injective | correct; z_j finite uses Z(x_0) = oo, which is proved in the next paragraph (order only) |
| E3 (a), x_0 not isolated | C.1: for a small loop c with Z(c) in a disc about z without 0, oo: n_c(y,y') = +-1 for y near x_1, y' deep in x_0 (read off from Z), so arg Z_n has the increment +-2 pi along c for EVERY n; bounded energy on the family of the loops, Fatou, uniform convergence on c, so Z_n(c) lies in a slightly larger disc and the increment is 0 | correct: Z(x_0) = oo |
| E3 (a), continuity | subsequences; coefficients converge by local uniform convergence; a_j in S^2 since A_j not 0 | correct for j not 0; for j = 0 the numbers are not defined in the text, but (b2) uses a_0: Issue 1 |
| E3 (b1) | closed sets {c_j = 0} in a compact space; x_0 may be a limit of charges | correct |
| E3 (b2) | {(Z,a) : a_j(Z) = a} closed in EMB x S^2; a common point is no end point, since a_j is not z_j, also for j = 0 | correct with Issue 1 |
| E3 (b3) | oo is an end point or not | correct |
| 8.4 | E1 for the pairs (x_1,x_0), (x_2,x_0): c_2 does not change under (Z-z_2)/A_2 | correct |
| 9.1, HH | [B2], Lemma 3; g_psi = ig_phi closed | correct, complex Hilbert space |
| Prop. 13 (a) | int Delta_A = 0 on every disc (no logarithm), so the functional is defined modulo constants and bounded (Poincare with the mean removed); flux of u around each y_j is 0, so ik has no periods in C without the points Z_0(y_j) | correct |
| (b) | P_{iA} = iQ_A, Q_{iA} = iP_A | correct |
| (c), (9.1) | -e int Re f d_ru da = pi sum l Re(A_lbet_l); Q_A = -iP_{iA}; f -> if | correct, sign and factor pi |
| (d) | Ar(P_A) = 0: the mixed terms are +-l pi Re(A_lb_l); <K_A,S_A> = 0 | correct |
| 10.1, (R) | off supp nu F is holomorphic; F not 0, eps without jumps: disc points | correct |
| 10.2, r_A | triangular system for the polar parts (w^l at y_1, (w-eta_{i0})^{-l} at y_i); orders up to 2n+1 are enough | correct |
| (GI_n) as matrix inequality; (10.1) | A_jc_j = eta_1^2/eta_0^3-eta_2/eta_0^2 | correct |
| 10.3 (a) | residue of r_Adr_B at y_i, formal change of the coordinate; Green for P_A, P_B (equation of P_A with the test function k Re P_B gives the signs of the text) | correct; tested |
| 10.3 (b), (c) | every component of X^o contains a y_i; closed graph | correct |
| 10.4 | int over the sphere minus discs minus H; Prop. 13 (d); Cauchy-Schwarz; approximation by finite combinations | correct; (10.2) tested |
| 10.5, Step 1 | homogeneous form of the error; polarization with sA, B/s; B -> <k_A,K_B> is linear although K_B is antilinear; well defined if K_B = 0; norm bound | correct |
| Step 2 (degeneration) | (u_n+c_n)(h_n-a_n) = e_n; c_n bounded or unbounded; at y_i u has the pole, so u+c is not 0; constant term at y_{i'}: c_n(eta_{i'0}-a_n) = e_n; the case i = 1 is trivial (pole) | correct; used only for components on which h is not constant |
| Step 3 | poles of r_n moved, no poles at the y_i with i not in GAM because all eta_{i0}(h_n) are different (first n points); constants may depend on the component, only derivatives matter | correct |
| Step 4 | for every small e: int over X_e of the components in GAM minus int_{C\ union D_i}\|r'\|^2 = int(N-1)\|r'\|^2 EXACTLY (N_e = N-1 on D_i(e)); the negative part lives on the compact set H away from the poles; components with h constant contribute >= 0 | correct |
| Step 5 (point evaluations) | C.2 | correct, also if S^2\H has many components: b lies in the same component V as w_0 |
| Step 6 | (E2) from N <= 1, h_phi = 0 on the other components, (R); (E3) by [B1], 5.4 (M connected), so GAM is everything; (10.1) and eta_{j1} not 0 give eta_{j0} not 0 | correct |
| 10.6 | J_n against g^n: only the constant terms lam_i^n are free; w^2 as second function; at y_1 orders l < n; X^o connected gives g_{A_2} = h^2+const at ALL y_i | correct; connectedness is really used |
| E4', necessity | k = h-S in HH with the bound by (10.2); strong convergence off x_1, 1/h_m near x_1 | correct |
| E4', sufficiency | C.3: a.e. convergence of a subsequence; weak lower semicontinuity for chi_l^{1/2}(h)h_phi; density of the chi_l; jets are bounded functionals ((9.1), 10.3 (c)) at isolated ends without (R) | correct; the text for the convergence can be shorter (Issue 5) |
| E4', (B2) | h is an embedding, so eta_{j1} is not 0, and (10.1) excludes eta_{j0} = 0; x_1 has the pole of h, so Z(x_1) = 0 | correct |
| E3 (b) + E4' | finite I: add x_1; (B2) for I is (b2) for I after the Moebius map a -> oo | correct; the last sentence of 10.8 needs the two cases (Issue 5) |
| E5, Lusin separation | two disjoint analytic sets in a standard Borel space | correct strategy |
| E5, "SS is analytic" | the flows of the space (ii) are classes modulo null sets; (S), (P) speak about points and a fixed version ([1], Definition 1) | GAP in the text, repaired by Issue 3 (text T3): (S), (P) need not be expressed at all |
| E5, (N_e) with {\|q_j\| < 1/k} | V_{k,j} shrinks for every j, not uniformly in j | needs a subsequence: Issue 4 |
| E5, list complete | [2], 3.4 (F), is for items with an embedding; for the separation it must hold for all sig that have the data | direct proof in T3 (iv) |
| E5 (1), dense sequence in HH | u orthogonal to all f_phi (closed polygons); g orthogonal to all u gives g = f_phi; so "(f_i)_phi and u_i span a dense subspace" is a certificate for "f_i dense in HH" | correct and elegant |
| E5 (2), constant C | outside \|h\| <= 8/rho_1 (even 4/rho_1) correct; inside not: q^N has the sup norm 1 on the unit circle and the Dirichlet integral pi N | Issue 4 (use the circle 3rho_1/4) |
| E5 (2), other S and C in E4' | the proof of 10.8 uses of S only: polar part 1/q_1, finite Dirichlet integral off x_1, h-S in HH, the bound C | correct, sufficient for the complement |
| E5 (3), negation | Q+iQ is enough (approximation with the bound, multiply by 1-1/m); fails for every x_0 and for (B2) | correct; the constant term must be fixed (Issue 5) |
| E5, Remark on the space (i) | the surface belonging to nu must be unique among all surfaces admitted in the data | not proved as written: Issue 7 |

## C. Points that decide the validity, with my own derivation

**C.1 x_0 not isolated in E3 (a).** Let Z_n -> Z a.e., z = Z(x_0) in C\{0}. Fix x in U_s, s large, so that c = c(x) is a small loop for Z: Z(c) lies in a disc Del about z whose closure contains neither 0 nor oo, and Z(c) is a Jordan curve with z inside. For a.e. y near x_1 and a.e. y' in the end x_0 behind c (3.2) in [B2] gives n_c(y,y') = ind_{Z(c)}(0,z) = +-1.
n_c belongs to the surface. For fixed n choose such y, y' with Z_n(y) near 0 and Z_n(y') near oo (positive measure, Lemma 10 of [2] for Z_n): ind_{Z_n(c)}(0,oo) = +-1. So arg Z_n has the increment +-2 pi along c for every n. The energies int int_{c(x)}|dZ_n|^2dx over a set of positive measure of such x are bounded; by Fatou for a.e. x a subsequence
converges uniformly on c(x). Then Z_n(c) is in a neighbourhood of Del without 0, oo, and arg Z_n has the increment 0. Contradiction. The loops need not be small for Z_n; this is not used.

**C.2 Step 5 of 10.5.** Let N >= 2 on the closed disc B about w_0, H = {N = 0}, V the component of S^2\H with B in V, b = eta_{i0}(h) in V\B. (10.4) for r with the only pole b gives |B||r'(w_0)|^2 <= int_B|r'|^2 <= int_H|r'|^2. So r'(w_0) = int_H r' conj(g_0). The kernels (w-a)^{-2}, a near b, are uniform limits of such r' on H u {w_0}. So
E(a) := int_H conj(g_0)(w-a)^{-2}dA = (w_0-a)^{-2} near b, hence on V\{w_0}; but E is holomorphic at w_0. (Pushing the pole, as in Runge's theorem, in dual form.) It needs that b and w_0 are in the same component, which holds because V is a union of sets h(G). No regularity of H is needed; |H| = 0 is trivial.

**C.3 Weakly convergent sequences in HH converge a.e. (E4').** Let <k_n,k_n> <= C, k_n normalized at x_1. (1) k_n as maps into S^2 have energy <= 8C for phi and for psi. [B1], 5.1 uses only this and that S^2 is bounded; so a subsequence converges a.e. to a map kap : M -> S^2. (2) f -> f-f(x_1) is continuous from HH into the measurable functions with convergence in measure (closed
graph theorem for F-spaces, [B2], Lemma 3); so {k_n} is bounded in measure and kap is finite a.e. (3) Convex combinations of the tails converge in HH to the weak limit k (Mazur), so a.e. for a subsequence, and they converge a.e. to kap. So kap = k. This is a compactness of Rellich type; it is true although the surface need not contain any open set, because 5.1 uses the flat
coordinates of (S).

**C.4 What is finite in the criteria.** In (iii) of E4 the unknowns for given n are finitely many numbers eta; the solvability is a semialgebraic condition on the finitely many numbers bet(S_A), <K_A,K_B>. In (ii) and in E4' the number of the coefficients of k is not bounded for given n. This is a real difference (Issue 6).

## D. Issues with the text of every fix

**Issue 1 (E3 (b2); small).** a_0(Z) is used (j runs through all of J, also in "is not an end point"), but 8.1 defines a_j only where z_j, A_j are finite.
> **T1 (8.1, after the definition of a_j).** If x_0 is isolated, let 1/Z = A_0(q_0+c_0q_0^2+O(q_0^3)) at x_0 and a_0(Z) = -c_0/A_0 in C. [For L(z) = z/(1-z/a), a = L^{-1}(oo), 1/L o Z = 1/Z-1/a, and L o Z is balanced at x_0 if and only if a = a_0(Z); in particular a_0(Z) is not oo = Z(x_0).] By (a) A_0, c_0, a_0 are continuous on EMB, too. For a finite set I in (b2) one may add x_1 to I.

**Issue 2 (8.3; wording, too strong).** "So the border line is exact ... without this assumption it is not." Theorem 3 of the sheet has infinitely many atoms that are limits of charges. If only finitely many ends (even one) are not isolated, Theorem 3 says nothing, and of E3-E5 only (b1) applies, to a single such end that is sent to oo; the sheet itself lists this case as missing.
> **T2.** So: *with all ends isolated the condition is the condition for all finite sets of ends, and it is a Borel condition (Section 11); for infinitely many ends that are not isolated there is in general no Borel condition. The case between, at least two ends of which finitely many are not isolated, is open; if x_0 is the only end that is not isolated, (b1) decides whether there is a solution with x_0 at oo, but not whether there is one with x_0 in C.*

**Issue 3 (Theorem E5, "SS is analytic"; the main point of this audit).** An element of the space (ii) is a class of flows modulo null sets. (S), (P) are conditions on the points of a fixed version; a change on a null set can destroy or create "no exceptional crossings" ([1], Remark (1)). "Can be chosen as measurable functions" and "(P) is a Borel condition" have no meaning before this is settled. The theorem is true. The shortest repair does not express (S), (P):
> **T3 (replaces "SS is analytic").** "sig satisfies (S), (P)" means: some version of its flows does. Let SS_1, SS_2 be as above. *It is enough to find disjoint analytic sets AA_1, AA_2 in the space (ii), SS_i in AA_i;* a Borel set BB that contains AA_1 and does not meet AA_2 has the property of the theorem. AA_1, AA_2 may contain sig without (S), (P).
> (i) *Classes.* Let Om = [0,1] and let x : Om -> M, s : Om -> R be measurable such that the law of (x,s) has a density. Then phi_s x is defined a.e. on Om by the classes, and depends on (sig,x,s) in a Borel way (approximate phi by continuous maps in measure). So "phi_s x = psi_t y a.e. on Om" (or with iota) is a Borel condition, if the laws of (x,s) and (y,t) have densities.
> (ii) *Random polygons.* These are finitely many sides, each on an orbit of phi or psi of a point x_i : Om -> M between two times a_i, b_i : Om -> R, such that the laws of (x_i,a_i), (x_i,b_i) have densities, and the end of a side is the beginning of the next one (or its image under iota) in the sense of (i). *If f is absolutely continuous along a.e. orbit and f o iota = f, the sum of the integrals of df over the sides of a closed random polygon is 0 a.e.*, since f has at a vertex a.e. the same value along both orbits. For (S), (P)-surfaces the polygons of [B1], 2.2, 2.4 are of this kind: by the last sentence of (S2) the time at which the orbit of a typical x meets the orbit of a random y is in no given null set [if both orbits belong to one point x, take the base points phi_a x, psi_b x with random a, b; [1], Remark (1)].
> (iii) *Common data for AA_1 and AA_2:* a finite or infinite list of cylinders V_j with coordinates q_j, eps constant on V_{j,+}, numbers C_j, sum C_j < oo, and sets A^k as in (N_e): the jumps of 1_{A^k} on {|q_j| < 1/k}, j <= k, have a variation <= C_j, all others together at most del_k -> 0.
> (iv) *Then every isolated end x' of sig is in the list.* If not, let V' be its cylinder, t' > 0 the flux of phi (or of psi) into it. For given i a smaller cylinder V'' of x' does not meet {|q_j| < 1/k}, j <= i, k large. A.e. half-orbit in V'' has finite time in A^k (mu(A^k) < oo) and, up to a flux o(1), positive time near its beginning; so 1_{A^k} has jumps in V'' of a variation >= t'-o(1). But it is <= sum_{j > i}C_j+del_k. For i -> oo t' = 0, a contradiction.
> (v) *AA_1:* moreover a map Z with (E1), (E2), (E3) and a point a that is the balance point of all ends of the list (except of an end that lies at a). *AA_2:* at least two ends in the list; the data (1), (2), (3) below, where the u_i are given by closed random polygons; and for a.e. (y,y') a random polygon from y to y' (its first side starts at y, its last one ends at y').
> (vi) *AA_1 and AA_2 are disjoint.* Let sig be in both; after a Moebius map a = oo. By (iv) both lists contain the same ends. By (ii) the u_i are orthogonal to all f_phi, f in HH; so the f_i are dense in HH. By the polygons from y to y' Lemma 3 of [B2] holds: if the derivatives converge in L^2, then for a subsequence w_m(y')-w_m(y) converges for a.e. (y,y'). h = 1/Z (normalized at x_1) has h-S in HH, <h-S,h-S> <= C. The first half of the proof of Theorem E4' uses nothing else and gives a k that violates nothing in (3), for the I, n that belong to the end x_0 at oo, or to (B2) if there is none. Contradiction.
> (vii) SS_1 is in AA_1 by definition, and SS_2 is in AA_2 by [B1], 2.2, [B2], Lemma 4, Theorem E3 (b) and Theorem E4' (here (S), (P) are used). Both sets are analytic by (i).

**Issue 4 (E5; two small gaps).** (a) *The constant C.* The Dirichlet integral of h-S over {|q_1| < rho_1/2} is not estimated by the values on the circle |q_1| = rho_1/2 (example q^N).
> **T4a.** On |q_1| = 3rho_1/4 also |h| <= 8/rho_1, so |h-S| <= m := 8/rho_1+max|S| there, and by the Taylor coefficients the integral of |(h-S)'|^2 over |q_1| < rho_1/2 is <= (4 pi/9)m^2. So C := 128 pi/rho_1^2+2 int_{|q_1| > rho_1/2}|S_phi|^2+(4 pi/9)m^2 is a bound (S with any additive constant). "C >= this number" is part of the data.

(b) *(N_e).* The V_{k,j} shrink to x_j for every j, but not uniformly in j; so "the jumps on {|q_j| < 1/k} have a variation <= C_j, all others tend to 0" is not (N_e) literally.
> **T4b.** For isolated ends V_{k,j} is in {|q_j| < 1/i} for k >= k(i,j). Take A^{k_i} with k_i >= k(i,j) for j <= i and add the parts j > i to the rest; its variation still tends to 0, because sum_{j > i}C_j -> 0.

**Issue 5 (E4'; statement and two sentences).** (a) (10.6) and (B) depend on the additive constant of h, which is not fixed in the statement. *Insert:* "h = S_{A_1}+k, without constant term at x_1". (b) *Shorter text for the a.e. convergence (replaces the brackets on the points y_j):*
> **T5.** The maps k_n : M -> C in S^2 have bounded energies, and [B1], 5.1 uses only this; so a subsequence converges a.e. to a map kap into S^2. kap is finite a.e., because {k_n} is bounded in measure. By Mazur's theorem and [B2], Lemma 3, convex combinations of the tails converge a.e. to k; they also converge to kap. So kap = k.

(c) *The last sentence of 10.8* ("equivalent to countably many conditions: for all finite I and all n ...") omits that x_0 has to be chosen: it is "(B2) for all I and n, or there is an end x_0 such that (B1) holds for all I and n".
**Issue 6 (13.1, "The criterion in one sentence"; too strong for E4').** "A finite system of inequalities ... whose coefficients are computed ... from finitely many linear boundary value problems" is true for (iii) of Theorem E4 only. In E4' the number of the coefficients of k is not bounded for given I and n, and (10.6) are integrals of chi_l(h)|h_phi|^2, not polynomials with coefficients from boundary value problems. (iii) needs X^o connected, not only supp nu of area 0. The choice between nu(C) = 0 and an end at oo is missing.
> **T6.** *For a connected surface with a sign whose ends are all isolated a balanced embedding exists if and only if one of the following possibilities - nu(C) = 0, or one of the ends at oo - passes all tests (I,n), I a finite set of ends, n = 1, 2, ... The test (I,n): there is a finite linear combination k of fixed functions f_1, f_2, ... on the surface (the number of its terms is not bounded in advance) for which finitely many integrals and jets of S+k satisfy finitely many inequalities up to 1/n* (Theorems E3 (b), E4'). *If almost every point of the surface is a disc point and the disc points form a connected set, for instance if supp nu has area 0 and does not separate the plane, the test (I,n) is a finite system of polynomial inequalities and equations for finitely many numbers; its coefficients come from finitely many linear boundary value problems* (Theorem E4 (iii)).

**Issue 7 (Remark after Theorem E5, the space (i) of the measures; not proved as written).** AA_1 and AA_2 consist now of measures nu, and the surface sig belongs to the data. They are disjoint only if nu determines sig. Theorem 5 (b) of [2] gives this among items with (S), (P), which are not expressed. Without them it is false: let nu live on an arc and let every orbit that comes to the arc go back on the other sheet; these flows preserve the measure, respect iota, and Z(z,+-1) = z satisfies (E1) to (E3) and (0.1).
> **T7.** *Remark.* The same proof works for the space (i), for fixed th and all nu for which th is not in the exceptional set of [2], Theorem 5 (b). Data: moreover sig in the space (ii) and Z_0 : M -> C, Z_0 o iota = Z_0, with (E1), (E2), (E3), (0.1) for e^{i th}nu, such that for a.e. x the continuous curves s -> Z_0(phi_s x), t -> Z_0(psi_t x) are injective. These are Borel conditions; they hold for the surface of nu ([1], 1.3 and (P)), and they determine sig: in the proof of Lemma 9 of [1] the condition (S) of the second flow is used only in (d), (e), to exclude Z_0(phi'_a x) = Z_0(phi'_{a'} x) for a not a'.

(Checked for Lemma 9 in [1] and for its version with atoms, [2], 3.5: the additional steps there use only the measure and |Z_{phi'}| = 1/|F|. If the Remark is deleted instead, nothing else changes.)

**Issue 8 (two sentences).** (a) 8.1, "At other isolated ends": "as Z(x_j) is not Z(x_0), all coefficients converge" uses Z(x_0) = oo, which for x_0 not isolated is proved only afterwards. *Add:* "(for x_0 not isolated Z(x_0) = oo is shown in the next paragraph)". (b) In (B1) the end x_0 is a disc point, so it is isolated in Theorems E4, E4', E5; only E3 (b1) allows a limit. *Add to 13.3:* "Tests by inequalities if the end at oo is a limit of charges (Theorem E3 (b1) covers this case, E4 and E4' do not)."

## E. Quotations, black boxes, what was not checked

*Quoted places that I read in the published copies:* [1] v2, Definitions 1 to 4, 1.3, 3.9, 3.11 to 3.13; [2], (0.1) to (0.4), 1.2, 1.3, 3.4 (F), 4.1, 5.1, 5.2, Theorem 5; [B1], 2.1 to 2.4, 5.1 to 5.4; [B2], Lemmas 3, 4, (3.2); constructor_C1_v2.md, 9.1; the sheet, Theorem 3, its section on the spaces and "what this does not say". The quotations are correct: 5.1 and 5.2 of [B1] use only the energy bound and the absolute continuity along the orbits, as the text says.
*Used as known:* Koebe's theorem, Fatou, Riesz, Mazur, closed graph theorem (for a continuous map from a Hilbert space into the measurable functions), Weyl's lemma, Lusin's separation theorem, Kechris 17.25.
*Not checked:* Section 12 (combs) and all clauses on combs in Section 13 (another auditor); the claims that refer to letter B (8.4 last sentence, 13.3): I did not open constructor_B_ends.md. The program code_A/test_GI.py I have read but not run; my numbers in Section A come from my own program.
*Not used by me as an argument:* the literature on univalent functions; for the disc (GI_n) is the generalized Grunsky inequality with several poles, so the shape of (GI_n) is known there.

## F. Is "the condition for all finite sets I" an answer to the question of the panel reader?

The reader asked for "a condition on the surface and the sign (on the comb) that holds if and only if a balanced embedding exists", for connected surfaces whose ends are all isolated, and said that together with Theorem 3 of the sheet this "would be a criterion where a Borel condition can exist, and a proof of impossibility where it cannot".

**Formally: yes, for surfaces.** Theorem E3 (b) with Theorem E4' is necessary and sufficient, for every connected surface with (S), (P) and any number of ends, all isolated; it is formulated on (M,phi,psi,iota) alone (functions S, f_i, integrals and jets on the surface); no embedding and no measure is given in advance. The sign enters only through the hypotheses (finite variation, constant near the ends) and through the list of the ends: once the ends are known, the condition does not depend on eps. By Theorem E5 the condition is Borel. So the pair "Borel condition here, none in general" is proved.

**In substance there are two levels, and the text should say so.**
1. *Theorem E4 (iii)* (almost every point a disc point, disc points connected) is a real criterion: for every (I,n) a finite system of polynomial inequalities and equations for finitely many numbers, with coefficients from linear problems on the surface. For two ends, one of them at oo, one inequality between two numbers is enough (Theorem E2).
2. *Theorem E4'* (all surfaces) is weaker in content. It says: for all (I,n) there is a finite combination S+k that is an embedding and balanced up to 1/n in countably many tests. This is the definition of a balanced embedding, made countable by compactness (Theorem E3 (a)) and by a dense sequence in HH. It proves that the condition is Borel, which was the question; it is not a test that one would carry out. A reader may object here; T6 states the difference openly.

**The condition "for all finite sets I" itself** is needed only for infinitely many ends. For finitely many ends I = J is enough, and the quantifier over n remains. That finite sets suffice is a true theorem (compactness of EMB), not a reformulation: it fails if the condition at an end is not closed.

**Not covered:**
- atoms that are limits of other charges, if there are only finitely many of them, even one (Issue 2; only (b1) applies, to a single such end at oo); in particular one isolated atom and one that is not;
- the end at oo as a limit of charges: E3 (b1) reduces it to finite sets, but E4, E4', E5 need it isolated (Issue 8);
- surfaces with several components;
- a bound for n, or a criterion by finitely many numbers, for three or more ends, and also for two atoms with nu(C) = 0;
- which surfaces have a sign of finite variation, which signs and residues occur, how many balanced embeddings there are, and a list of the solutions with atoms by free data (the reader's second wish);
- combs: Section 12, checked by another auditor.

**Recommended sentence for the sheet:** *"For a connected surface whose ends are all isolated the existence of a balanced embedding is equivalent to a Borel condition on the surface with its sign, which can be written down: countably many tests, each with finitely many integrals (Theorems E3 to E5); if the support has area 0 and does not separate the plane, the tests are polynomial inequalities. If infinitely many ends are not isolated, there is in general no Borel condition (Theorem 3). For finitely many ends that are not isolated the question is open."*
