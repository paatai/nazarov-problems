Curated by Paata Ivanisvili

# Hostile audit A3: N210, part 3 (saturated case in the plane, every p above the critical value)

22 December 2026, PT. First version 11:34 (its head said 11:45); this is the final version, 12:14. Audited: `constructor_A_part3.md`, md5 d37a75f825cb8996bda0bbcc7fd25eaa. Read for it: `blind_statements_A3.md` (named in the task), parts 1 and 2, `AUDIT.md`, the sheet N210. The verdicts were fixed in the first version, before I opened the blind reconstruction of part 3 (11:55, for the recording).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **E**: (Sat) for site percolation on Z^2, every p in (p_c,1): P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} | **VALID** |
| **E'**: the conjecture in the plane for every finite law with P(max) != p_c^site(Z^2) | **VALID** (part 1, E, and the reduction, which I derived again: Section 4) |
| **H**: Lemma 3.1 (linking), Lemma 3.2 (access) | **VALID WITH FIXES** (F2, F3) |
| Lemma 2.1 (curves), Lemma 4.1 (comparison), Lemmas 5.1, 5.2, 6.1, Section 7 | **VALID** (F1 in Lemma 2.1, F4 for (E2)) |

*Quantifiers.* The result is for all n >= n_0; delta > 0 and n_0 depend only on the law of w_0. This is the form of the problem. Nothing is uniform as P(max) -> p_c.

## 2. Fixes (all minor, none changes a statement)

- **F1 (Lemma 2.1, Step 4, (2.3)).** For a chord of Ext J the sites that change sides are those of R and of A, not those of gamma. In both cases they lie in the closure of R. So replace |R|+7w^2 by (r+1)^2; the rest does not change.
- **F2 (Lemma 3.1, (3.1)).** T(gamma_v) must count only the sites in E (y_v can be an open site of J). "y_v is not a port" is false for outer pairs: y_v can be a port of an inner pair of the same group (this happens often in the tests). True and sufficient: y_v is not an end of a top pair.
- **F3 (Lemma 3.2).** The boundary curve of V can pass through a site more than once, also through x. Take for zeta a simple closed curve around Omega that is contained in this boundary. Then x is counted once.
- **F4 ((E2)).** Kesten's Proposition 5.8 is about edges. The version for sites on the lattice with diagonals follows from exponential decay and the van den Berg-Kesten inequality, as in Lemma 3.5 of part 1. (I did not open the lecture notes; the proposition is quoted in this form in two later papers.)

## 3. The attacks

1. **Choice of J; measurability; union over curves.** J is a function of the configuration in the box, and (U), (L), (E1)-(E3) hold for all curves at once, so no union bound over curves is needed. Order of the constants: theta; beta_1 (depends on theta and p only, because the function F in Step 1 does not contain kappa_1); kappa_1; c_2'; e_1; delta, eta; K. There is no circle.
2. **Step 1 of Lemma 2.1 (bulbs; Crofton).** F is continuous on the compact set because |C| >= |S|/2 keeps C away from sets without interior. F > 0 also for norms that are not strictly convex: the proof uses only nu(lines that meet a segment) = g-length > 0. If H_1 and H_2 have one common point, the segments between two small discs cannot all pass through it.
3. **Links.** Ends of pieces cannot coincide: a block that is kept has a site off J, so its two ends are different, and s is self-avoiding. A direct step between two ports outside E does no harm; the links also exist with edges in E only (tested). Two links of different groups, or two inner links, with a common site give a chord with at most tau+tau'-1 open sites and at least tau+tau' ports on both sides. The cut condition of Robertson and Seymour for disjoint paths across a disc gives the existence independently: at most four pairs are separated by a chord, and (NV) covers the chords with at most three open sites.
4. **Access (Lemma 3.2).** Can another link separate {a,b} from Omega, with Omega enclosed between that link and J? (I checked this case only after reading Section 11 of the blind reconstruction, where it is named as an omission of its first version.) The proof of Lemma 3.2 covers it: the curves S_i have at most 5 open sites and are contractible in U on whichever side of the link they run, and the arcs A^i must cover a and b. The cases x = a, x = b, x on Omega, and "no path at all" are covered.
5. **Boundary of the box, origin.** The boxes 3Q in use contain no end of s, so the origin and the last site are outside. Steps between the box and its complement are kept.
6. **Exact length, counting.** The length is not preserved in a box: the path becomes longer by at most K'^2 sites per box, and the surplus is cut off at the end, which is disjoint from all boxes in use. |s^L cap R_j| > |s cap R_j| exactly for j in L, so the map is injective. No factor 2^{o(n)} is lost.
7. **Volume order.** The only bound that is exponential in n is 7.1. Every path with n sites visits a connected set of at least n/K^2 squares, "typical" depends on 3Q only, and pi_K -> 0 as K -> infinity. All other estimates need only probability -> 1 at the fixed scale K. So finite open clusters (the confined case) need no separate treatment, and the cost e^{-c sqrt n} of a large finite cluster plays no role.
8. **p close to p_c.** p > p_c is used for the exponential decay of closed clusters connected with diagonals (p_c + p_c^* = 1) and for lambda > 0. K, h and delta depend on p.
9. **Lemma 5.2.** The curve J_B belongs to the old configuration; it is used for the new one only in the zone where both agree. The comparison is with the value m^h(Q), and both exchanges cost at most 1/2.

## 4. The reduction for laws with several values (own derivation)

Normalise min = 0 and max = 1, let c > 0 be the distance from 1 to the second largest value, p = P(w_0 = 1), and suppose (Sat) with delta. (i) If every path in SAW_n has at least m sites that are not open, there are m disjoint closed cutsets around 0, so the probability is at most (1-theta(p))^m. (ii) Otherwise M_n >= n-m. Let s be the first maximal path; it has a set Z of at most m/c sites that are not open. Open them. Then s is open, and every open path of the new configuration is maximal for the old one, because it loses at most the weight that s loses. So 1 <= N_n(new) <= |Pi_n(old)|. The old configuration is recovered from an open path of the new one, a subset Z and the values on Z.
So P(M_n >= n-m, |Pi_n| <= 2^{eta n}) <= e^{-delta n} 2^{eta n} binom(n, <= m/c) (|T|/p)^{m/c}. Take m = eta n and eta small. []

*Remark (not checked by a second reader, not for the sheet).* The same argument gives: for P(max) = p_c^site(Z^d), d >= 2, the conjecture is equivalent to (Sat) at p = p_c. In (i) use M_n/n -> 1 at p_c together with the concentration bound 3.3 of part 1. (By Lemma 3.4 of part 1, limsup b_k(p)/k <= b_m(p)/m + Bm^{-1/3} for the mean b_m(p) of the maximal number of open sites, with B independent of p; the left side is 1 for p > p_c, and b_m is continuous in p.) So in the plane exactly (Sat) at p = p_c would remain.

## 5. Tests (evidence only; own programs in `code_audit_A3/`)

All outputs are in `outputs.txt`.
- `linking_check small`: J = boundary of a 4 x 4 or 5 x 4 rectangle, in three positions relative to the edges, all configurations, all sets of ports, all groupings. In the 8395 configurations with (NV) (67394 cases) all links exist and are disjoint, and tau_v <= 2.
- `linking_check random`: 126 curves with (NV) on both sides in random configurations (side 160, p = 0.95, 0.90, 0.80, 0.75): 142180 links, all disjoint, tau_v <= 2; two access paths for all 72655 top pairs.
- `mincut_check`: 9 exact minimisers of Phi (minimum cut; side 240 to 400, p = 0.95 and 0.90, kappa_1 = 8). (NV) holds for all chords with at most 5 open sites on both sides; the curves stay within 0.07K of the boundary of S.
- `gluing_check`: Lemma 4.1 from end to end with random dense open paths; the new path is checked completely. **One run failed.** In the first version of the program J and Omega only had to be more than 2 sites apart. It passed 48 constructions (p = 0.95, 0.90), and then gave "not self-avoiding" for p = 0.80, side 140: a link of J ran along Omega. In that configuration an arc without any open site leads from J to Omega, so the hypothesis of Lemma 3.2 (Omega far from J) does not hold; this is an error of the test, not of the lemma.
  The program now tests this hypothesis before it constructs a link (at least 3 open sites on every arc from J to Omega; by (3.1) no link can then touch Omega). With it: 15 constructions for p = 0.95 and 0.90 (sides 140 and 160, about 140 ports on J; none discarded) and one for p = 0.85 (side 280; two configurations discarded), no failure. For p = 0.80 (sides 160, 200) and p = 0.75 (side 240) all 27 configurations were discarded, because at these sides Omega is not far enough from J. So this program gives no evidence on the complete construction for p <= 0.80; Lemmas 3.1 and 3.2 themselves were tested there (see above).

## 6. Novelty and wording

NEW AS FAR AS I CAN TELL. Searched: arXiv (8 queries on self-avoiding, open, maximal and disjoint paths in percolation), the web (2 queries). Nothing on the number of longest, maximal or n-step open self-avoiding paths with exponential probability. Lacoin (2014) and Garet-Gouere-Marchand (2017) treat growth rates. The list of the papers that cite the source could not be loaded today; I rely on the search of 6 December on the sheet.
*Credit to add:* curves with few open sites, a norm for their cost and an isoperimetric comparison are the method of M. Biskup, O. Louidor, E. B. Procaccia, R. Rosenthal, *Isoperimetry in two-dimensional percolation*, Comm. Pure Appl. Math. 68 (2015), 1483-1531. Disjoint paths across a disc: N. Robertson, P. D. Seymour, *Graph minors VI*, J. Combin. Theory Ser. B 41 (1986), 115-138.

*Accepted wording for the sheet.* "Let d = 2 and let omega_0 take finitely many values, with P(omega_0 = max) != p_c^site(Z^2). Then there are delta > 0 and n_0, depending on the law of omega_0, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for all n >= n_0. In particular, for site percolation with p_c < p < 1 the number N_n of open self-avoiding paths with n sites from 0 satisfies P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for all large n." Open: P(omega_0 = max) = p_c^site(Z^2) in the plane, and d >= 3. The status of the problem stays partial.
