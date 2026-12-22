Curated by Paata Ivanisvili

# Critical reading of `constructor_A3.md` ((Pl) for every p in (p_c,1), every d >= 2)

Reader: author of `constructor_A2.md` and `NOTE_A3.md`. Tuesday 22 December 2026 (PT). Read completely, every line: first `coauthor_remarks_A3.md` (md5 4e51851f739bde4fb033c8d6f3212778) and the version of 15:03 (md5 3712c1334a821949121fef19bf6d78e2), then again the version of 15:05:59, **md5 cfb1cdecf29fe6498fcf1700cc4f902c, to which this report refers.**
Not read: `blind_*`, `audit_*`. Not opened by me: the papers quoted. Not checked by me: the proof of Lemma L (verified by others, `AUDIT.md`).

## Verdict
**The proof is correct after one necessary correction of a quotation (R1) and the small points W1-W7. I found no gap that needs a new idea.**
Five points that I had against the version of 15:03 are already repaired in the version of 15:05 in the same way: the condition eps_1(L_1) <= 1/8 for (4.4); Lemma I for points of the chain near P; Lemma 8 with the conclusions of Lemmas 1, 3 and (4.4) as hypotheses; the position z_0 = v-e_1+... of the plate of Lemma 9; the condition 2^{1-i_0} <= theta/10.

## R1. Necessary before the text is frozen: (4.1), (Ren), d >= 3
The statement (5.1), "P(0 and x are in the infinite cluster but not joined in D(x,m)) <= e^{-cm}", is false with c independent of x: for |x| much larger than exp(C m^{d-1}) the tube D(x,m) has a closed cross-section with probability close to 1. This is erratum F3 in `AUDIT.md` of this folder. The use here (|x| <= 3L, m = L/40) is harmless, but it needs another reference. *Replacement:*
"Lemma L (`check_section6.md`, Part 3; verified, see `AUDIT.md`): for d >= 3 and p > p_c there are C, a > 0 such that for all rho < r and x, y in Lambda(rho): P(x and y are joined to the boundary of Lambda(r) in Lambda(r), but not to each other in Lambda(r)) <= C e^{-a(r-rho)}; the same for cubes of even side with a common centre."
Use it for the cubes Lz+[-4L/5,9L/5)^d and b_z^+ (margin L/5, at most (3L)^{2d} pairs; a site of the infinite cluster is joined to the boundary of b_z^+). Then the imports are (b), (5.7) and, inside Lemma L, Theorem A of Grimmett and Marstrand. Change also Section 9 (item 1) and Section 10 (item 2).

## W. Small points
- **W1 (7.3).** "(P) and (4.4) for all v with |v-lk| <= 2l": (4.4) rests on Chebyshev's inequality (Lemma 2 (d)), which gives O((log l)^{2d} l^{-d}) for one v; this is not enough for a union over C l^d points v. Only v in l_1Z^d are used, a bounded number: write "for all v in l_1Z^d". (For (P) take the ball B(lk,12l) as a whole.)
- **W2 (7.3).** Lemma 3 is stated for plates with levels [-h,2h]; for the plates [1,2h] of Lemma 9 add "the proof of Lemma 3 is the same".
- **W3 (7.4, first lines).** Lemma 10 needs that G_* cap U_{v_i} is *equal* to the large cluster in U_{v_i}. The half-sentence "because its sites are joined to K_0" should say why this is enough: "K_0 has diameter > 20l. If the connection of a site x of G_* cap U_{v_i} to K_0 leaves B(v_i,9l) before it meets P, x is in the large cluster by (4.4); otherwise x is joined to P inside B(v_i,9l), and the open sites of P in B(v_i,10l) belong to the large cluster after insertion."
- **W4 (7.4 (iv)).** "y in G_*, because the strand through y leaves b*": add "so it contains a connected open set of diameter >= (log l)^3 in B(v_q,9l), and y is in the large cluster at v_q by (4.4)".
- **W5 (7.3, independence of the pattern).** Lemma 2 can be made a condition on w alone: *if |U_1| <= 2 eps_1 n^d in w, the conclusion holds for every open cluster GG, all of whose sites in w are joined to the outside of w, and every division of GG cap w.* The rest of its proof is deterministic. So insertion of P outside w changes nothing.
- **W6 (7.3).** The clusters gained by the insertion of P have diameter < (log l)^3 by (4.4) for the old configuration and touch P, so they have at most C l^{d-1}(log l)^3 = o(l^d) sites; no expectation is needed.
- **W7 (credit).** Lemma E is from `saw-maximal-paths-2/notes_dge3.md`, Section 3; `constructor_A2.md` took it from there.

## C. What I checked, line by line
| Part | Result |
|---|---|
| Lemma A | correct. S_j consists of closed sites with D(x) = j+1, so the sets are disjoint; A_j is in {norm <= n-2}; van den Berg-Kesten for a decreasing event. S14' is not needed |
| Lemmas B, C, D, proof of Theorem 2 | correct. (Pl) is used only for boxes in V'', that is, for unique longest fillings; the weaker form of (Pl) is enough. c_M does not depend on K, the places are not data |
| Lemmas E, F, G | correct, same as in A2. In G: B(y,k) is in B(x',D_1), y is within 1 of B_2(x,k); f(y_0) <= t+C. The alternative is exact: if s comes nowhere within Euclidean distance k of K_0, then K_0 is free of s |
| 4.1, (4.1) | (Ren) see R1. (g1), (g2) with margins are enough for (4.1), (4.4), Lemmas 1, 2, 3; I checked the positions of the cubes (b_z' has a cube of side L/10 in the region of (g2); the middle of the intersection is in the middle cube of z') |
| (4.3) | correct in Z^d and in boxes |
| (4.4) | correct |
| Lemma 1 | correct. |X| >= M_0 > |b_z^+|, so X leaves b_z^+; dA is in XX; |dA| >= |A|^{(d-1)/d} (each block of dA has at most 2d outer faces) |
| Lemma 2 | correct. Non-largest components have at most n^d/2 blocks also if Z_i is large; "at least half mixed" and "more than half bad" are complementary, since mixed blocks are good |
| Lemma 3 | correct for every normal. The preimage of A under the projection along e_1 contains a cube of side >= a/(4d), because nu_1 >= d^{-1/2} and h <= a/(100d); the lowest blocks of VV are below level -h, the highest above 2h; more than half of Z is killed |
| Lemma 4 | correct, d >= 3 by Efron-Stein with |Pi| <= C_d delta_1 a^d = o(a^{2d-2}); d = 2: E|Z| <= C a (log a)^2 |
| Lemma 5 | correct |
| Lemma 6 | correct. This is where "longest" is used: the new connection has more than ell inner sites, all in E, so in b* and outside V(r); the removed part may leave b*, which does no harm. A half-strand is not empty if y_i is not on the inner boundary of Q |
| Lemma 7 | (a) correct: each site of dB(v,rho+1) is w_u for at most 2d different u; the first exits of the half-strands are different. (b) correct: all sites that are counted are joined to X_rho inside H, so they are in X_{rho+1} |
| Lemma 8 | correct, see below |
| Lemma 9 | correct. The segments in front of the crossings may meet V(r) in the outer layer of P (depth < D_1); this gives landings of kind (I) at levels > -D_2 and does no harm. No half-strand leaves through level -D_2, because K_0 is free of r |
| Lemma 10 | correct. kappa is fixed before i -> infinity; the constant in the perimeter bound is c(kappa) for one kappa = c_d theta; De Giorgi gives a point in the open cube |
| 7.2 | correct: |x-z_0| delta_3 + delta_3 eta l is much smaller than h/4 = delta_1 a/4, because delta_3 <= c_d delta_1^2 |
| Lemmas H, I, 7.4 | correct with W1-W4. For i >= 21 the ball B(lk_i,20l) does not meet P; the chain keeps B(v_i,10l) in b*, because the places are in YY |
| Section 8 | no circle: c_1 depends on L_1, d; C_8 on d; so delta_1 is fixed before eta_0. R depends on l; M on R and l |

**Lemma 8 in detail.** I tried to break the count (6.2) and did not succeed.
(1) The pieces of two paths of kind (II) are different because their sites u are different; the piece of a path of kind (I) has again another u. So all connections (u_i,y_i) are disjoint, as Lemma 6 needs.
(2) Kind (I): the path has no site of H in Lambda_0, and from x_{k+1} on it is in H until x_{k'}; so y_i is above Lambda_0 also if k' > j. This is what makes a half-strand that leaves at the bottom pay with a site of H cap Lambda_0.
(3) Fat pieces are handled by the volume (e4); a neighbour of X that is in D but not in X is in one of the two thin layers; neighbours with projection outside A do not occur by (e3).
(4) y_i itself is not counted: it is not in S(CC) by (e6), not in Lambda_0, and below the lowest level of Pi+z'. So the two half-strands of y_i pay with two different sites.
(5) CC lies between the levels -h and 6h, and the part of a half-strand between the lowest and the highest level of Pi+z' has its projections in A^-; since z' differs from a multiple of nu by at most sqrt(d) and A^- has the margin 2 sqrt(d), this part is a crossing of Pi+z'.
(6) The homogeneity of the medium enters only through Lemma 4. It is necessary: without it the inequality 2N <= F' is no contradiction.

## S. Simplifications (optional)
- S1. Lemmas 8 and 9 now have the same hypotheses; Lemma 9 is the case in which Lambda_0 lies in K_0, and the two could be one lemma.
- S2. If the text is restricted to d >= 3, the remarks for d = 2 in (Ren) and Lemma 4 can be left out; the plane is proved in `saw-maximal-paths-2`.

## Interface with `constructor_A2.md`
Step 0 is Lemma 6.2 (a), (c), (d) of A2 with Gamma replaced by K_0; q small was used in A2 only to join the closed cube to the rest of the box, and this is now done by the chain of regular places. The sizes k, D_1, C, t are the same. The corridor of A2 consisted of open sites; here it consists of regular places, and the probability M^{-1/2} comes from l large instead of q small.
