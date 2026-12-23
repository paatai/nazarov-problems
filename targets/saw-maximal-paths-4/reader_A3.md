Curated by Paata Ivanisvili

# Critical reading of `constructor_A3.md` ((Pl) for every p in (p_c,1), every d >= 2)

FINAL. Reader: author of `constructor_A2.md` and `NOTE_A3.md`. Tuesday 22 December 2026 (PT). **This report refers to the frozen version of 15:14, md5 4c52391051dd5d65213fe21b9e245a00.**
Read completely, every line: `coauthor_remarks_A3.md` (md5 4e51851f739bde4fb033c8d6f3212778) and the versions of 15:03 (md5 3712c1334a821949121fef19bf6d78e2) and 15:05 (md5 cfb1cdecf29fe6498fcf1700cc4f902c); then every line that differs in the frozen version.
Not read: `blind_*`, `audit_*`. Not opened by me: the papers quoted. Not checked by me: the proof of Lemma L in the Appendix (verified by others, `AUDIT.md`; I checked only that the copy is word for word the text of `check_section6.md`).

## Verdict
**The frozen proof is correct. I found no gap.** This is one reading, by a person who works on the same problem; it does not replace the hostile audit and the blind reconstruction.

## R, W. Corrections against the earlier versions; all are in the frozen text (checked)
- **R1 (necessary).** (5.1) of Grimmett and Marstrand was quoted with a constant that does not depend on the distance of the two sites; in this form it is false (long thin tubes; erratum F3 in `AUDIT.md`). Now replaced by Lemma L.
- **R2.** L_1 must also satisfy eps_1(L_1) <= 1/8, otherwise (4.4) does not follow from Lemma 2 (b), (d).
- **R3.** Lemma 10 needs G_* cap U_v *equal* to the large cluster in U_v; the second inclusion was missing.
- **R4.** Lemma I: "U_{v_i} is outside P" was not proved for the points of the chain in Gamma, and it is not needed: cases (alpha), (beta).
- **R5.** Lemma 8 for places next to P: hypotheses (H1)-(H3) in place of (P) and (4.4).
- **W1** (4.4) only for v in l_1Z^d (Chebyshev is too weak for a union over all v). **W2** position of the plate of Lemma 9. **W3** i_0 with 2^{1-i_0} <= theta/10; h an integer. **W4** a label. **W5** Lemma 2 as a condition on w alone. **W6** size of the clusters gained by the pattern. **W7** credit for Lemma E.

## E. Two remarks on the frozen text (no gap; for an errata section if one is made)
- **E1 (7.4 (i), (H2) for the plate of Lemma 9).** Lemma 3 is stated for the levels [-h,2h], the plate of Lemma 9 has the levels [1,2h]. (H2) follows, because every crossing of z_0+A x [-h,2h] contains a crossing of z_0+A x [1,2h]; so the flow through the thinner plate is at least as large. (This is used in the configuration before the pattern is inserted, as the text says.)
- **E2 (7.4 (iv)).** "y in G_*, because the strand through y leaves b*": complete by "so it contains a connected open set of diameter >= (log l)^3 in B(v_q,9l) that contains y, and y is in the large cluster at v_q by (4.4)"; case (alpha) holds for i = q.

## C. What I checked, line by line
| Part | Result |
|---|---|
| Lemma A | correct. S_j consists of closed sites with D(x) = j+1, so the sets are disjoint; A_j is in {norm <= n-2}; van den Berg-Kesten for a decreasing event. S14' is not needed |
| Lemmas B, C, D, proof of Theorem 2 | correct. (Pl) is used only for boxes in V'', that is, for unique longest fillings; the weaker form of (Pl) is enough. c_M does not depend on K, the places are not data |
| Lemmas E, F, G | correct, same as in A2. In G: B(y,k) is in B(x',D_1), y is within 1 of B_2(x,k); f(y_0) <= t+C. The alternative is exact: if s comes nowhere within Euclidean distance k of K_0, then K_0 is free of s |
| 4.1, (4.1) | (Ren) correct with Lemma L: margin L/5, polynomially many pairs, sites of the infinite cluster are joined to the boundary of b_z^+. (g1), (g2) with margins are enough for (4.1), (4.4), Lemmas 1, 2, 3; I checked the positions of the cubes (b_z' has a cube of side L/10 in the region of (g2); the middle of the intersection is in the middle cube of z') |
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
| Lemmas H, I, 7.4 | correct (E1, E2). For i >= 21 the ball B(lk_i,20l) does not meet P; the chain keeps B(v_i,10l) in b*, because the places are in YY |
| Section 8 | no circle: c_1 depends on L_1, d; C_8 on d; so delta_1 is fixed before eta_0. R depends on l; M on R and l |

**Lemma 8 in detail.** I tried to break the count (6.2) and did not succeed.
(1) The pieces of two paths of kind (II) are different because their sites u are different; the piece of a path of kind (I) has again another u. So all connections (u_i,y_i) are disjoint, as Lemma 6 needs.
(2) Kind (I): the path has no site of H in Lambda_0, and from x_{k+1} on it is in H until x_{k'}; so y_i is above Lambda_0 also if k' > j. This is what makes a half-strand that leaves at the bottom pay with a site of H cap Lambda_0.
(3) Fat pieces are handled by the volume (e4); a neighbour of X that is in D but not in X is in one of the two thin layers; neighbours with projection outside A do not occur by (e3).
(4) y_i itself is not counted: it is not in S(CC) by (e6), not in Lambda_0, and below the lowest level of Pi+z'. So the two half-strands of y_i pay with two different sites.
(5) CC lies between the levels -h and 6h, and the part of a half-strand between the lowest and the highest level of Pi+z' has its projections in A^-; since z' differs from a multiple of nu by at most sqrt(d) and A^- has the margin 2 sqrt(d), this part is a crossing of Pi+z'.
(6) The homogeneity of the medium enters only through Lemma 4. It is necessary: without it the inequality 2N <= F' is no contradiction.

## S. Simplifications (optional)
- S1. Lemmas 8 and 9 now have the same hypotheses; Lemma 9 is the case in which Lambda_0 lies in K_0, and in a paper the two could be one lemma.
- S2. If the text is restricted to d >= 3, the remarks for d = 2 in (Ren) and Lemma 4 can be left out; the plane is proved in `saw-maximal-paths-2`.

## Interface with `constructor_A2.md`
Step 0 is Lemma 6.2 (a), (c), (d) of A2 with Gamma replaced by K_0; q small was used in A2 only to join the closed cube to the rest of the box, and this is now done by the chain of regular places. The sizes k, D_1, C, t are the same. The corridor of A2 consisted of open sites; here it consists of regular places, and the probability M^{-1/2} comes from l large instead of q small.
