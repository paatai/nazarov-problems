Curated by Paata Ivanisvili

# Paper audit 2: `paper/saw-maximal-paths-all-dimensions`

22 December 2026. Audited: `main.tex`, md5 2afef38f39a6989bc49d7f5c14811037 (draft of 15:45 PT, the md5 in STATUS.md; the earlier md5 09b3f98c... was replaced before I began). 30 pages, 22 references. I read the whole paper line by line, first Sections 10, 11, 12, then 9, 8, 7, 6, then 5, 4, 3, 2, 1. The files of audit 1 were not opened. I am the author of the second hostile audit of `constructor_A3.md`; I checked the text of the paper on its own.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 8** (C1-C8, exact texts in `code_audit2/changes.md`, tested together). All numbered statements are correct as printed, and all proofs are complete. The theorems do not claim more than is proved, given the companion paper [I] (final) for d = 2 and for p < p_c.

## 1. The places in "new form" (nobody but the writer had read them)

| Place | Verdict | What I checked |
|---|---|---|
| Lemma 2.2 (few closed sites) | correct, complete | theta(p') > 0 for p' > p >= p_c; the sets S_j are disjoint and p'-closed; BK for m-fold disjoint occurrence; sigma depends on the p'-open sites only, so its p'-open sites are closed independently with probability 1-p/p'; W_sigma >= number of open sites because min = 0; strict inequality at the end. Holds for p = p_c and d = 2 |
| Lemma 5.2 (room of 20 sites) | correct, complete | the sites y+ja-ke_1 agree with U_{f,c}(y,y+a) for f = -e_1, c = -1; phi on the room and on all its neighbours is smaller than phi(y), except for y, y+a; everything lies in B(y,9) |
| Lemmas 6.2, 6.3 (dense, good blocks) | correct, complete | only Theorem A of [GM] and Lemma 6.1; margins L/100, L/20 in (ii) and 13L/10, 3L/2-1 in (iii); (g1) for sets that meet the middle cube, (g2) in B(m,5L/4). The estimate (5.1) of [GM] is not used |
| Lemmas 6.7-6.10 (regular, traces, density, two phases, well connected) | correct, complete | all events depend on the sites in the cube only; a trace meets every b_z inside K_z for good z; components of W \ Gamma have a boundary of bad blocks; the choice of W_L(w) with n = floor(m/L)-3 blocks per side is possible; 3(d-1)/d >= 2 |
| Section 9 ("balanced", "dense") | correct, complete | the negation gives counterexamples with i_0 = l_0 = j, eta_0 = 1/j; (D3) is used for fixed kappa and i before j -> infinity; the perimeter bound is uniform in i; increasing i_0 is allowed; in Lemma 9.2 the ball contains P and P+zeta, and 32d delta_3 < delta_1/4 |
| Section 10 (regular positions, typical boxes, chain) | correct, complete | regularity of v depends on w_v only and w_{v_j} does not meet the pattern, so there is no conditioning; n_0 <= (300d/theta)^d; exponent -1/2 against (M/ln M)^d; Gamma cannot be enclosed; v(y) is well defined and B(y,l/4) lies in w_{v(y)}; Steps 1-5 with all constants. C3 concerns the citation in (T2) only |

## 2. The other sections

| Section | Verdict | Remarks |
|---|---|---|
| 2.1, 2.3 | correct | the added sites are open, so the weight grows by g |
| 3 | correct | both closed paths have 16 sites and contain the step (1,3)-(0,3); corners for c = 0, -2; exchange of u and v: c -> -2-c; Lemma 3.3: the constant does not depend on the size of the boxes |
| 4 | correct | Lemma 4.3 (2c): v'_i-v_i >= 10; Lemma 4.4, all five cases with N[U] in {Delta <= 2}; Lemma 4.2: Step 1 (monotone path in A), Step 3 (four possible exits, all through e_0), Step 4, Step 5 (v, g not in dB_n; sites outside B_n are closed, too); the direction in (4.2) and kappa <= kappa_1/2; the case p < p_c |
| 5.1, 5.3 | correct | uniqueness of the filling is used here only |
| 6.1 | correct | the two paths from q_a separate 0 from the end of the first path; diagonal moves need two of the coordinates 2,...,d, so d >= 3; bounded number of moves |
| 6.3, 6.6 | correct | Lemma 6.4(2): the separating set lies in S; Lemma 6.11: last and first block of a path in V \ S lie beyond the plate; uniform in nu and in the plate |
| 7 | correct | exchange through the reservoir gives a strictly larger filling; 2d to 1 maps in Lemma 7.3; start of the growth at (ln l)^3 |
| 8 | correct | kinds (I), (II), exclusions (e1)-(e6), Hall, the three exits of a half-strand; a <= 2l; Lemma 8.2 with levels -D_1,...,6h_0. No half-strand escapes the count |
| 11 | correct | 24d/400 < 1/16; (K/M)^d 2 eps n = n/(20M^d); number of data; c_M is fixed before K |
| 12 | correct after C4 | |

## 3. Cited theorems

| Citation | Hypotheses | Result |
|---|---|---|
| [GM, Theorem A] | site percolation, d >= 3, F infinite and connected, p_c(F) < 1 | text opened; (6.1) follows with the 0-1 law; F = wedge, F = plane |
| Menger | (a) sets of sites in the graph of the open sites of P; (b) two sets with at least two vertices in a 2-connected graph | used correctly |
| [BL, Theorem 3] | A in a cube, \|A\| <= n^d/2, bound min_r r\|A\|^{1-1/r}n^{d/r-1} | statement confirmed in two later papers; the deduction of (6.4) is correct |
| [EL] | gives positivity only | **C3**: the lower bound (1-2 eps)^{I+1} is proved in one sentence |
| [Ti, Lemma 2] | cycle space generated by unit squares | text opened; the special case is right, and the proof is repeated |
| [AFP, Prop. 3.38, Thm 3.59] | sets of finite perimeter in an open set | confirmed (text of 3.59; use of 3.38 in a later paper) |
| [BK85], [ES], Harris, Hall, Chernoff | standard | used correctly |
| [AB], [Me], [AV] | exponential decay for p < p_c, site percolation | used correctly |
| [Pe, Lemma 3.4] | site percolation, p > p_c, d >= 2: a unique crossing cluster, all others small | text opened; quoted correctly, not used |
| [AG], [BBR] | | abstract and introduction of [BBR] opened: "the general case remains open"; quoted fairly |
| [DKNPS] | | quotation compared with the arXiv text: exact |
| [I, Theorems 1.1, 1.2, 1.3, Section 11] | d = 2, all laws; d >= 2, p < p_c; d >= 3, p > p_c, weaker bound; Section 11 begins with local uniqueness | agree with the final version |

## 4. Abstract and introduction

The claims agree with Theorem 1.1 and Corollary 1.2. It is said clearly which cases are proved in [I]. "As far as we know ... new" is limited to d >= 3, p >= p_c. The outline describes the proof correctly. Two credits are missing: disjoint crossings (C6) and sets of finite perimeter in percolation (C7). Nothing is assumed on theta(p_c), and the paper says so.

## 5. The minor changes

- C1 Section 1.4: reason for the bound (e3^d)^v.
- C2 Section 7.1: wording of the definition of u(D).
- C3 Section 10.3: lower bound in the local lemma.
- C4 Remark (2): both parts of Lemma 6.10 are used.
- C5 abstract, last sentence.
- C6 before Lemma 6.11: credit [GM, Section 5(d)].
- C7 beginning of Section 9: credit Cerf (2000); new entry [Ce].
- C8 Section 6.2: K_z is unique.

## 6. Technical points

Three runs of pdflatex on a copy: no warnings, no undefined references, no overfull or underfull lines; the same with all changes. Author line, PDF author, acknowledgment sentence: as required. No forbidden names. `code/local_check.py` was run again, with ten times as many random pairs (60000 for d = 3, 12000 for d = 4): no failure. The paper uses no computer.

First version: 22 December 2026, 16:03 PT. Final version: 16:04 PT.
