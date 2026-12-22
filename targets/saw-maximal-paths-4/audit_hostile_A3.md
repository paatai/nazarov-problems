Curated by Paata Ivanisvili

# Hostile audit of `targets/saw-maximal-paths-4/constructor_A3.md` (N210: (Pl) for every p in (p_c,1), and the conjecture for P(max) > p_c)

22 December 2026, started 14:57 PT, first version 15:21 PT, final version 15:35 PT.
Audited: `constructor_A3.md`, md5 4c52391051dd5d65213fe21b9e245a00 (frozen 15:14 PT, `MAIN_READY_A3.txt`). I read completely, one after the other, the remarks `coauthor_remarks_A3.md` (md5 4e51851f739bde4fb033c8d6f3212778), a version of 15:05 PT, and the frozen version; the verdicts are for the frozen version. Two points that I had noted for the version of 15:05 PT ((5.1) of the source is false in the form that was quoted; (4.4) was required for too many points v) are already corrected in it. I did not open `blind_*_A3.md`, `reader_A3.md` or the report of the second auditor.
*Possible bias.* I am the author of the first proof of Version B (`code_audit_A/extension_all_p.md`) and the recorder of N210. Of the results of this file only Lemma L was read by me before (earlier today, as its second reader).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1**: for d >= 2, p_c < p < 1 and pi > 0 there is M such that (Pl) has probability >= 1-pi | **VALID** (read for d >= 3; the remarks for d = 2 were not checked, the plane is settled) |
| **Theorem 2**: the conjecture for every law with finite support and p_c^site(Z^d) < P(w_0 = max) < 1 | **VALID** |
| (Ren) for site percolation and every p > p_c | **VALID**; an exact reference exists (Section 2) |
| Lemmas A-D (reduction), E-G (pattern), 1-4 (environment), 5-7 (two phases), 8, 9 (no flat interface), 10 (compactness), H, I (typical boxes), L (appendix) | **VALID** |

No fatal error and no gap. No change of the mathematics is required. Section 6 lists changes of wording.

**The label "solved" does not follow from this file alone.** For d >= 3 the law with P(max) = p_c^site(Z^d) is not covered here. N210 is solved only if `saw-maximal-paths-5` (p = p_c, d >= 3) also passes both checks; I did not read it.

## 2. (Ren): is it true for sites, and for all p > p_c?

Yes. There are two independent supports, 1 and 2:
1. The proof in 4.1 is complete, given Grimmett and Marstrand 1990, Section 5 (b), (5.7) and Theorem A. That paper works with site percolation on Z^d. The two cubes in 4.1 are concentric with margin L/5, so Lemma L applies. I compared the quotations with the text. It is right that (5.1) of that paper is not used: with a constant that does not depend on the distance of the two sites it is false.
2. **Exact reference:** M. D. Penrose, *A central limit theorem with applications to percolation, epidemics and Boolean models*, Ann. Probab. 29 (2001), no. 4, 1515-1546, **Lemma 3.4**: for site percolation, every d >= 2 and every p in (p_c,1), with probability -> 1 a comparable box has exactly one open cluster that crosses it in all directions, and all other open clusters in the box have a diameter less than (diam)^{1/(2d)}. With (5.7) this gives (g1) and (g2), even without the restriction to the middle cube. The proof there is a sketch based on a "finite slab lemma" (Lemma 3.3) that is proved for sites.

The papers of Antal and Pisztora and of Pisztora treat bonds; the file does not use them.

## 3. The points named in the task

**Lemma 1.** dA is contained in XX, *-connected, and has at least |A|^{(d-1)/d} blocks (projections). A good block of dA has a site of X in K_z, because X leaves b_z^+; and a neighbour block without sites of X contains a site of K_z. So it is mixed. Correct; the constant alpha depends on L_1 and d only.

**Lemma 2.** The only random statement is |U_1| <= 2eps_1n^d. Every component Z_i of the set of bad or mixed blocks is at least half mixed or more than half bad, so (c) and (d) cover all cases. The constant c(kappa) does not depend on rho. The remark after the proof is right and is what is needed next to a pattern.

**Lemma 3.** The tube of blocks has its projections well inside A for every position of the cube A in the hyperplane (factor about 0.27 of the half side, tested for random normals). c_1 does not depend on nu, delta_1 and a.

**Lemma 4.** Efron-Stein with the trivial bound; correct for d >= 3. The translate is by a lattice vector, so the two flows have the same law.

**The two phases, Lemma 5.** A component D of E \ B with two neighbours in B would enlarge B; so u(D) is unique. With dead pieces counted as B', every contact between H and B' is an edge from B to V(r) or to a live piece. Also components of E \ B that are joined to K_0 only through V(r) are in H; they never touch B'. Correct.

**Lemma 6.** The new connection y_i - u_i - B - K_1 - B - u_j - y_j has all inner sites in E. The parts in the pieces are disjoint because u_i and u_j are different; the two paths in B exist by Menger's theorem; the longer arc of the Hamiltonian cycle of K_1 has at least |K_1|/2+1 sites. The other strands are not touched, so the result is an open filling of the *same link set*, also if there are several strands, and it is strictly longer if there are at most ell sites between y_i and y_j. The path lies in b*, so inside Q. A half-strand that is shorter than floor(ell/2) ends on the inner boundary of Q. Correct. A site y_i outside b* (a live piece at the boundary of b*) does no harm.

**Lemma 7.** (a) First kind: w_u belongs to one u if it is in a piece and to at most 2d if it is in V(r). Second kind: at least 1/(2d) of the u have different y_u, and 2N different exit sites are on the sphere. Total 2dm+dm. (b) All sites that are counted are joined to X_rho inside B(y,rho+1), so they are new sites of X_{rho+1}. The differential inequality is integrated correctly, and Lemma 1 is applied only if |X_rho| >= M_0. Correct.

**Lemma 8.** I recomputed every exclusion: (e1), (e2) together delta_1a^{d-1}; (e3), (e4), (e6) and |S(CC)| at most C_d delta_1a^{d-1}; (e5) at most 4dF/m_0. All constants depend on d only.
- *Kinds I and II are exhaustive:* after u a path is in V(r) or in the live piece at u; it can leave this piece only into V(r), since u is used.
- *Levels:* the path has no site of H in Lambda_0, and x_{k+1},...,x_{k'} are in H; so every landing site is above Lambda_0.
- *Fat pieces:* the count of sites of D in the two thin layers is what makes F_D large; |X| >= h/3 suffices, no upper bound for D is needed otherwise.
- *Hall:* sets with at least 2d elements, each element in at most 2d of them.
- *Half-strands that leave through a side* contain a site of S(CC) that is not y_i, by (e6). *Below:* they contain a site of V(r) in Lambda_0, and there are few. *Above:* they contain a crossing of Pi+z', because CC between these levels is contained in Pi+z' (tested for random normals, also at the edges).
- So 2N <= F+C_d delta_1a^{d-1} and N >= F-C_d delta_1a^{d-1}-4dF/m_0, against F >= c_1a^{d-1}. Correct. A path of the family need not be used up to its end, so sites of B' above level h/2 do not matter.

**Lemma 9.** The crossings are prolonged through the open face down to level -D_2, which belongs to K_0. V(r) may use the outer layers of P above this level; then the landing is there, and this is allowed. No half-strand can cross level -D_2. Correct.

**Lemma 10, order of limits.** For the counterexamples i_0 = j and l_j -> infinity; for each fixed scale 2^{-i} and each fixed kappa the constants of Lemma 2 do not depend on j. The perimeter bound C is uniform in i, because each scale is used with the same total number C_0l^{d-1} of contacts. The ball is centred at a point of the reduced boundary, eta is fixed before j -> infinity. Correct.

**7.2.** With delta_3 = c_d delta_1^2 the plate, its translate and CC lie in the half ball, the signs are right, and (7.1) implies (6.1) (checked with exact fractions and random directions). Only finitely many plates occur, and their number does not depend on l.

**7.3, places next to the pattern.** "Regular next to xi" depends only on the sites outside P: Lemma 1 for sets outside P is monotone in the sites of P; F(Pi) uses only sites of Pi; the clusters that are gained touch the face and are small; for Lemma 2 only blocks with b_z^+ in w are used. So the pattern and the corridor are independent, and the product bound (Liggett, Schonmann, Stacey) gives (T2). (T1) and (T2) are both events of high probability for the same configuration; their independence is not used.
**The chain.** The component Gamma has diameter >= 2 log M, so the complement of a *-cluster of bad places cannot be on the wrong side. s visits b and leaves b*, so it meets Gamma. Along the chain the alternative "B' small or H small" cannot change, since one step changes the two numbers by at most theta l^d/100 and their sum is at least 0.9 theta l^d. Correct.

**Order of the constants.** L_1, alpha, c_1, c_H, theta -> delta_1 -> delta_3, delta_2 -> i_0, eta_0 -> lists -> l -> R (ell >= 4|B(0,10l)|) -> M -> c_M -> K -> eps, rho -> n. c_1 and C_8 do not depend on the plate, so delta_1 does not depend on eta_0. No circle.

**Step 0, s visits the pattern deeply (interface with `constructor_A2.md`).** If a site of s has Euclidean distance < k_d from a site of K_0, Lemma G gives a place: K_0 is connected and all its sites have an open neighbourhood of radius D_1 = 2k+2, so the property "the ball B_2(x,k) meets s" spreads over K_0 up to the face of T. If not, s has no site in K_0, and this is all that Sections 5 and 6 use. There is no third case. s may use the outer layers of P.

**Statement 2 (few closed sites, boxes with closed sites).** Lemma A: the m sets S_j are disjoint sets of closed sites, and the claim is the van den Berg-Kesten inequality for one decreasing event. At most eps n boxes contain a closed site of s; they are not used. Lemma B is stated for maximal paths and boxes in which s is open, so the added sites have weight 1, and the removed ones at most 1. With eps = rho = 1/(40K^d) the count gives 3v/4 boxes with (Pl). c_M does not depend on K. So the equivalence with the statement on open paths is not needed. Correct.

## 4. Attacks that failed

1. Landings of several crossings on one strand close to each other: excluded by Lemma 6, which needs only one long detour through K_1.
2. A piece that is large but touches V(r) in few sites: Lemma 1 for its part between two thin layers forbids it inside a plate; elsewhere it is harmless.
3. An interface that follows the face of the pattern, or a phase B' that is thin near the face: Lemma 9.
4. Finite clusters inside H: excluded, since H is a part of G_*.
5. A phase H that is large but contains no site of s: possible, but the chain ends at a site of s, where Lemma 7 (b) applies.
6. A strand that is short because Q = b*: a strand through a site of Gamma leaves B(v_q,9l).
7. Uniformity in the direction of the plate: c_1 and C_8 are uniform; (F2) is used for finitely many plates.
8. A lower bound for P(1 <= #open paths <= 2^{delta n}) that is larger than e^{-cn}: large finite clusters cost only exp(-Cn^{(d-1)/d}), but linearly many of their boxes would need a unique longest filling.

## 5. Computations (`code_audit_A3/`; evidence only)

| Program | What is tested | Result |
|---|---|---|
| `lemmas567.cpp`, `.txt` | all open fillings in small boxes of Z^2 and Z^3; cases with a unique longest filling that avoids K_1: structure of the pieces, Lemma 5, Lemma 6 (more than ell sites between two landings), count of Lemma 7 (a) | 1301 cases, 600 pairs of landings on one strand: no violation. Control: for fillings that are not the longest, 9910 of 11182 cases violate Lemma 6, so the test is sensitive and the maximality is needed |
| `flux_count.py`, `.txt` | site percolation in Z^3 with an open reservoir and arcs as strands: one neighbour u(D) for each piece, Lemma 5, every crossing is of kind I, of kind II or ends in B', different landing sites by matching, half-strands <= F | all passed |
| `plates.py`, `.txt` | geometry of the plates for random normals, d = 2,...,6: levels, Pi+z' and CC, tube of blocks in Lemma 3, 7.2 | all passed |
| `environment.py`, `.txt` | site percolation on Z^3: (g1), (g2); F(Pi)/a^2 and the difference for the translate, four normals, three densities | All tested blocks are good for p = 0.60 from L = 40 on, for p = 0.50 from L = 80 on, for p = 0.40 and 0.45 at L = 130 (two blocks each); for p = 0.36 none is good up to L = 130. This is as expected: L/10 has to exceed the diameters of the finite clusters, and the largest one grows much slower than L. F/a^2 is stable in a and nearly independent of the normal (0.012, 0.043, 0.19 for p = 0.36, 0.42, 0.60); the mean difference for the translate is small, and smaller for the larger a in 11 of 12 cases |

## 6. Changes of wording (none is needed for correctness)

1. 7.4 (iv): "because the strand through y leaves b*" -> "because the strand through y leaves B(v_q,9l)" (if Q = b*, no strand leaves b*).
2. 4.4: say that W is the cube of the blocks z with b_z^+ in B(v,10l).
3. 7.3: before the insertion of the pattern use the shares theta +- 2^{-i_0}, afterwards theta +- 2^{1-i_0}; so the word "conclusions" is exact.
4. Section 10: Penrose 2001 does not only quote the result for sites; it states and proves it (Lemma 3.4). This is the reference for (Ren).
5. Section 11: delta depends on d and on the law, and it is not explicit.

## 7. Novelty

New as far as I can tell. Searches of today for the earlier parts (arXiv, OpenAlex, web; see `audit_hostile_A.md`, Section 8) found no paper on the number of maximal or of open self-avoiding paths of fixed length with an exponential bound for the lower tail; I made no new search for this file, except for (Ren). The method (a reservoir that forces distant landings, and the count of 2F half-strands against a cut of size F) is not in the papers that I know.

## 8. Accepted wording for the sheet

"Let d >= 2 and let omega_0 have finite support with P(omega_0 = max) > p_c^site(Z^d). Then the conjecture holds: there are delta > 0 and n_0, depending on d and the law, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for all n >= n_0." For d >= 3 this contains Theorem 6 of the sheet and the bound of Theorem 5; only the statement of Theorem 5 that delta depends on d alone for P(max) close to 1 is not contained.
The status "solved" may be used only when the case P(omega_0 = max) = p_c^site(Z^d), d >= 3, is also verified.
