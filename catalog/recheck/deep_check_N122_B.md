Curated by Paata Ivanisvili

# N122, second independent deep reading (n = 3, Meissner's conjecture)

**Verdict (22 December 2026, before the first report was opened): the proof is complete. No gap found. Theorem 1.1 and Theorem 1.2 are VALID.**

**What it settles for the sheet: only n = 3 (minimum and all minimizers). For n >= 4 nothing is claimed and the question stays open. Status word: PARTIALLY SOLVED (n = 3 solved, n >= 4 open), provided the first reading is positive too.**

## 1. Source

M. Liu, "The minimum volume of a body of constant width in three dimensions", preprint, 12 December 2026, 61 pages, DOI 10.5281/zenodo.25122121 (version 1; PDF md5 eadbb026e2964eb26a2485591fe35339, source archive md5 4e6b88361bc1a23d1436d2b660959a8d). Unrefereed. Automated assistance disclosed by the author, who states that he checked the proofs himself and takes full responsibility.

- 22 December 2026: version 1 is still the only version. A copy on a second preprint server (no. 2612.01390v1) has the same text, word for word, apart from the server stamp.
- No erratum, withdrawal or objection was found. No published independent check was found either.
- A web tracker lists a paper of 16 December 2026 on tetrahedral symmetry as a "disproof". I opened that paper. The label is wrong: the paper shows that no minimizer has all rotational symmetries of the regular tetrahedron. The Meissner bodies have only threefold symmetry, so this agrees with Theorem 1.1. The paper uses the method of the preprint and raises no objection.

## 2. Match with the question

Theorem 1.1 (verbatim up to notation): "Every convex body K in R^3 of constant width w > 0 satisfies vol(K) >= (pi/12)(8 - 3 sqrt3 arccos(1/3)) w^3. Equality holds precisely when w^{-1}K is congruent to one of the two Meissner tetrahedra of width one."

Question on the sheet: "For n >= 3, determine m_n(w) and the minimizers."

| Part of the question | Answer |
|---|---|
| class of bodies | all convex bodies of constant width, no symmetry or regularity assumed: same class |
| n = 3, value m_3(w) | (pi/12)(8 - 3 sqrt3 arccos(1/3)) w^3 = 0.41986004... w^3: answered |
| n = 3, minimizers | exactly the two Meissner tetrahedra up to congruence: answered |
| n >= 4 | not treated: open. A preprint of 18 December 2026 gives only a lower bound for n = 4 |

## 3. Table of the proof

Numbering as in the PDF. "Encl." means that the decimals were certified by my own ball arithmetic (Section 5).

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 2.1 (support map, A = 2V + 2pi/3, wedge observation) | VALID | 1-Lipschitz from adding two unit-ball inequalities; Q(-n) = I - Q(n); Blaschke's identity from the symmetric cubic V(t); \|x-(p-n)\|^2 <= 1-(a+b-1)\|x-p\|^2 |
| Section 2.2 (four contacts, jets, gluing, paired area) | VALID | perpendicularity of the chords, boundary jets, convexity across the seams and at the origin, area factor g, admissibility of U and L, reduction 4R arcsin(e) arcsin(d/R) |
| Prop. 2.2 (rectangular comparison) | VALID | Section 11 and Appendix A, see below |
| Section 2.3 (Theorem 1.1 from Theorem 1.2 and Prop. 2.2) | VALID | value of A_M recomputed; eight choices, two congruence classes; equality case |
| Cor. 2.3 (finite extremal sets) | not checked | not used for Theorems 1.1 and 1.2; depends on sources that I did not open |
| Lemma 2.4 (common mates, retained arcs) | VALID | distance 1 + 2uv of the two candidate arcs; r >= R for the normals; extremes argument; uses Prop. 2.2 |
| Lemma 2.5 (cut by a unit triangle, arms) | VALID | section = projection = Reuleaux triangle; squared distance 1 + (3/4)(1-cos t)(1-cos s) - (3/2) eps eps' sin t sin s recomputed |
| Prop. 3.1 (pressure measure) | VALID | see Section 4, point 1 |
| Lemma 3.2 (creases) | VALID, encl. | measurable charts, J = M/(CD) sinusoidal, J(0) = v at a fixed endpoint mate, ratios R_1 and R_s, Pi <= kappa T also for infinite crease length |
| Lemmas 4.1-4.6 (one vertex) | VALID, encl. | concave majorant; simplex integrals and their monotonicity; tent comparison that fixes B; marks (C_1, C_2, 1/3); mixed bound K_*; profile |
| Lemma 5.1 (at least three high vertices) | VALID, encl. | finiteness from Omega > .38088; T_M - B A_M > .0388055 > 2 S_* |
| Lemmas 5.2, 5.3 (returns, cost of an arc) | VALID, encl. | counting inequality; (g o n)'' <= -(1-1.225c); segment area |
| Lemmas 5.4, 5.5 (separation, no triple contact) | VALID, encl. | variance identity, signed coordinates, L_1 and P(x) recomputed, five-point argument, interpolation |
| Lemmas 6.1-6.4 (contact graphs) | VALID, encl. | see Section 4, point 3; all four rows for the omitted corner recomputed |
| Lemmas 7.1-7.6, Prop. 7.7, Cor. 7.8 (five unit distances) | VALID, encl. | cap test (7.7), sector bound P(d), facing mates Phi, first moment, both final inequalities |
| Prop. 8.1, Lemma 8.2 (pendant edge) | VALID, encl. | h^2 and the wing integral in coordinates; majorant v/R - t/sqrt6 (equality only at two pins); both counts; coefficients .136, .0053, C_k |
| Prop. 9.1 (three arms) | VALID, encl. | both moment inequalities, deletion of the lower mates of q_3, function P(t,w) |
| Section 10 (last three arcs) | VALID, encl. | supporting plane through two given directions, (10.2)-(10.8), F and F_* |
| Theorem 1.2 | VALID | follows from Lemma 6.1, Props. 7.7, 8.1, 9.1 and Section 10 |
| Section 11 up to Lemma 11.2 | VALID | sections H_U, H_L; area and support identities (11.3); concavity of P and Z; Lemma 11.1; multipliers B, C with signs; crossed tangents; B_o, Phi in both forms, orientation |
| Lemma 11.2 and Appendix A | VALID | all series and recurrences; polynomials P_1, P_2 in exact arithmetic; sigma_M, sigma_N |
| Theorem 1.1 | VALID | |

No repairs are needed.

## 4. The weakest points and why they hold

1. **First variation in a class that is not a vector space (Prop. 3.1).** Every boundary point p is displaced by a whole compact convex set eps W(p); the displaced set is rescaled to diameter at most one and completed to a body C_eps of width one. Completion is proved in the text. Since the displaced mate of p lies in C_eps, the radial function satisfies (rho_eps - rho) n.u <= -eps f + o(eps) uniformly. Only this one-sided bound is used, and minimality is applied to C_eps itself, so no derivative of the completion is needed. Separation of convex sets and weak compactness give one measure for all tests at once.
2. **Vertices, creases, accumulation.** No finiteness is assumed. High vertices are finitely many because each has Omega > .38088. All other vertices, possibly infinitely many and accumulating, enter only through the nonnegative measure B nu - eta. Creases are handled by countably many Borel charts, and the bound Pi <= kappa T holds even if their total length is infinite. Contacts between a smooth and a nonsmooth site carry no mass.
3. **Completeness of the contact graphs (Lemma 6.1).** |H| is 3 or 4. For |H| = 4 there are at least four loaded edges, so the graph is a four-cycle, a triangle with a pendant edge, five edges, or complete. The four-cycle is excluded by Lemma 6.4 and the complete graph by assumption. For |H| = 3 the cases triangle, path, one edge and no edge are all treated; in the path and one-edge cases the fourth vertex is produced by a count, not assumed.
4. **Rectangular comparison (Section 11, Appendix A).** The fillings are only C^{1,1}. The mixed terms with P_xy are handled by difference quotients, and slope jumps enter with the favourable sign. The final scalar inequality is tight: at e = 1/2 its margin is 21056841/21568000000, about .00098, against .555. I recomputed it in exact arithmetic.
5. **Small numerical margins.** The argument needs B A_M + 2 S_* < T_M; the margin is .000175. Other tight comparisons: .0974 against .0961 (Section 8, A low), 1.27698 against 1.275 (Lemma 6.1), .0156 against .0136 (Lemma 6.4), the constant C_k of Section 8 for k = 1, .00904 against .00674. All are certified. They compare finitely many closed expressions, so there is no hidden discretization.

## 5. Computations

All programs are my own and stay outside the repository; every formula was derived before it was coded.

- Ball arithmetic, 200 bits: 120 comparisons of Sections 3-6 and 149 comparisons of Sections 7-10, all certified.
- Exact rational arithmetic: 51 checks for Appendix A and the end of Section 11, all correct, including the listed series coefficients and the absence of roots of P_1, P_2 on [0, 1/4] (Sturm).
- Lemma 11.2 tested directly from the definitions on a 160 x 160 grid of (d, e) from .02 to .5 (a test, not a proof): sigma_M <= .01149 (claimed .0125), sigma_N <= .0301 (claimed .031); the orientation bound is tightest at d = e = 1/2 (2.204 against 2.22); Q_*/H_0 stays below U_0(p) and approaches it as p -> 0.

## 6. Attempts to refute

- **Both Meissner bodies in the pressure framework.** I solved the linear equilibrium at each vertex for the unknown atoms. They come out symmetric (error below 2e-10), positive, with total area A_M and total pressure T_M. The bounds S <= S_* and lambda_1 + lambda_2 <= C_2 Omega are attained at the vertex where the three retained arcs meet, and Pi = kappa T holds for both bodies. No lemma of Sections 3-5 tested this way is violated by the true extremals.
- **Rectangular comparison against other fillings.** For 120 random finite sets X of diameter one that contain the four points I computed the paired area of the width-one body (eta(X) + theta(X))/2, where eta(X) is the intersection of the unit balls about X and theta(X) that of the unit balls about eta(X). None is below min(A(U), A(L)). In 23 cases (small d, e) the difference is below the mesh error of about 6e-6, so these decide nothing. On the 30 squares d = e = 1/2 the smallest excess is .00012.
- **Known results.** The value is above all proved lower bounds (.41275 and a computer-assisted .4144) and below the volume .42043... of the tetrahedrally symmetric body.

## 7. Cited theorems

- Meissner 1911, p. 43 (complete sets have constant width): opened, agrees; it is also proved in the text.
- Dol'nikov's intersection theorem: not needed, the case used is proved in the text.
- Area formula (Federer 3.2.3), Lusin-Souslin theorem (Kechris 15.1, 15.2), first variation of volume (Schneider, Section 5.1), Blaschke selection theorem (Schneider, Section 1.8): the books were NOT opened. For the first three I compared the statements in freely accessible notes; the hypotheses are met. The selection theorem is standard.
- Hynd and Bogosel are used only for Corollary 2.3, which is not needed here; not opened.

## 8. Proposed text for the sheet (at most 10 lines)

> **Solution for n = 3 (Meissner's conjecture).** M. Liu [Liu26, Theorem 1.1] (preprint, 12 December 2026, version 1; automated assistance disclosed by the author; proof checked independently twice by this project): every convex body K in R^3 of constant width w satisfies Vol(K) >= (pi/12)(8 - 3 sqrt3 arccos(1/3)) w^3, with equality exactly for the two Meissner tetrahedra. Moreover every minimizer of width one contains four points at mutual distance one [Liu26, Theorem 1.2]. The proof uses a measure on the diameters of a minimizer and a comparison of pairs of opposite boundary patches. **For n >= 4 the problem is open:** neither m_n(w) nor a minimizer is known.

Bibliography: [Liu26] M. Liu, *The minimum volume of a body of constant width in three dimensions*, preprint (2026), version 1, DOI 10.5281/zenodo.25122121.

## 9. Comparison with the first report

Opened on 22 December 2026 after my verdict was on file (01:01 PT). Sections 1-8 were not changed afterwards.

- **Verdict:** the same. Both readings find a complete proof of Theorems 1.1 and 1.2, no gap and no necessary repair, and both say that only n = 3 is settled.
- **Weak points:** the first reader names the same places (rectangular comparison, first variation, creases, counting with thin margins, separation). I name in addition the completeness of the contact graphs and accumulating vertices.
- **Numbers:** all values that occur in both reports agree (T_M - B A_M against 2 S_*, Lemma 6.4, Prop. 8.1, the maxima .01149, .0301 and 2.204 in Lemma 11.2, the final fraction).
- **Found by the first reader, missed by me:** in Section 9 the bound L_i >= t_i^3/32 is credited to Section 8, but it is proved in Lemma 5.3. I checked the source; the remark is correct. It is a wrong cross-reference, the bound itself is proved.
- **Sharper constant:** he notes that 1.435 in (5.5) could be 1.475; my computation gives 1.4756.
- **Different tests:** he tested the theorem on Meissner polyhedra, by descent and by linear programming; I solved the equilibrium at the vertices of both Meissner bodies and compared fillings from completed random sets. No test contradicts the theorem.
- **Same limitation:** neither of us opened the books cited for the area formula, the Lusin-Souslin theorem and the first variation of volume. These are standard statements and their hypotheses are met.
