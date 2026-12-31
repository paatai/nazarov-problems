Curated by Paata Ivanisvili

# AUDIT — target `nodal-large-components-2` (problem N091, second round; consequences for N088, N096, N225; 30 December 2026, PT)

**Subject.** Question 6.2 of Nazarov and Sodin (ICM 2010): the mean number of large nodal components of the random spherical harmonic f_n. Before this target: c·n²R^(−C) ≤ E N_R(f_n) ≤ C·n²R^(−1−c) for 1 ≤ R ≤ cn, with constants without values; N_R = number of nodal components of diameter at least R/n.

**Notation.** F = random plane wave. A zero saddle is a non-degenerate saddle with the value 0. π₄(r) = probability (Palm law) that no two of the four sectors at a zero saddle are joined within the distance r (unit 1/n; for F the unit is 1). L_n (n even) = mean number of changes of the sign T on the path cos t·f_n + sin t·f_n′, 0 ≤ t ≤ π; T = sign of the set {±f_n > 0} that contains a loop which is not contractible in the projective plane.

## 1. Verdict: VERIFIED (hostile audit and blind reconstruction passed for every claim)

| Claim | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| A1 | n even: L_n ≥ c(log n)^(1/2); so π₄(r) ≥ c(log n)^(1/2)n^(−2) for all r | VALID; credit F8 | PROVED, level 1 (other proof) |
| A2 | n even: L_n ≤ C_ε n^(3/2+ε) | VALID WITH FIXES (F2, F3) | PROVED, level 1 (other test function) |
| B1 | π₄(R) ≥ c_δ R^(−5−δ) for F, R ≥ 1, and for f_n, even or odd, if n ≥ R^(5/2+δ) | VALID WITH FIXES (F5; F6, F7 cosmetic) | PROVED, level 1 (other proof: differential inequality in the curvature) |
| B2 | E N_R(f_n) ≥ c_δ n²R^(−7−δ), 1 ≤ R ≤ cn; the analogue for F | VALID WITH FIXES (F1: a real gap, repaired; F4) | PROVED, level 1 (other proof); see Section 4 |
| C1 | Var N(f_n) ≥ c_ε n^(2−ε)/max{1, max_{L ≤ κ₀n} Lπ₄(L)²} | VALID | PROVED, level 1 (other proof) |
| C2 | under hypothesis (X): π₄(R) ≤ R^(−1/2+o(1)), Var N(f_n) ≥ n^(2−o(1)), E N_R ≤ n²R^(−2+o(1)) | VALID WITH FIXES (F2, F3), as a conditional theorem | PROVED, level 1, conditional |
| D, D.1, D′ | bounded nodal domains imply ∫rν(r)dr = ∞; consequence for f_n (conditional, R fixed); half-plane: ∫λ(r)dr = ∞, no hypothesis | VALID; credit H1; one step for the sphere written out (H2) | D and D′ PROVED, level 1; D.1 was not among the statements |
| E | F = q∗W with fast decay and symmetry under the rotation by 90°: π₄(R) ≥ cR^(−2) | VALID | PROVED, level 1 |
| F, F.1 | n odd: almost every 4-dimensional space of spherical harmonics contains a function with a zero saddle with four arms to the distance n/2; probability ≥ cε³(log n)^(−3/2) to be ε-close to such a function | VALID for n ≥ 11 (H3) | PROVED for n ≥ 13 and every radius less than πn/6, level 1 (other proof) |
| F.2 | π₄(r) ≥ n^(−6−δ) for r ≤ c_δ n, n odd | VALID WITH FIXES (H4, cosmetic), given Proposition B.8(a), which the auditor of Part B checked | PROVED, level 1, without Part B |
| G, G.1 | an unbounded nodal domain implies χ(r,ℓ₀) ≥ r^(−2)(log r)^(−1−ε) for arbitrarily large r; so one of two alternatives holds for F | VALID; credit H6 | PROVED, level 1, in the stronger form ∫rχ(r,ℓ₀)dr = ∞ |

(X): the number X_R of components of {f_n > 0} in a disc of radius R (unit 1/n) that meet the concentric disc of radius R/2 and the boundary satisfies E X_R² ≤ R^ε for every ε > 0, R₀(ε) ≤ R ≤ cn. **(X) is not known for f_n or F.**

*Not claimed:* the order of growth of E N_R (exponent of R between −7−δ and −1−c; predicted −2); growth for α ≤ 5/7; a single dyadic window; an unconditional improvement of the bounds for Var N(f_n); anything on (X) or on the boundedness of the nodal domains. The labels of N091, N088, N096 and N225 stay "partial".

*How independent are the checks?* The two blind readers had only the statements, the published papers of this collection and the literature. They found different proofs for A1, A2, B1, B2, C1, F, F.2. The hostile auditors read the texts line by line and derived the decisive steps again.

## 2. Fixes and where they were carried out

"Text" = the constructor's texts. The audited files are kept unchanged (`constructor_*_audited.md`); the corrected versions (`constructor_*.md`) carry a mark in square brackets at every changed place (25 changes in ABC, 4 in DE, 7 in F, 3 in G; each old text occurs exactly once).

| Mark | What was wrong or missing | Text | Paper |
|---|---|---|---|
| F1 (B2, Lemma B.14) | **Gap.** The map that isolates a domain is boundedly many-to-one only if the classes that are counted do not change at a near-tangency with a circle. New classes that depend on the image function only | B.6 (condition (B3)), B.7, proof of Lemma B.14 | not needed: Section 9 of `nodal-four-arms-projective-2` has another proof |
| F2 (A2, C2) | pairs with d(x,y) < 1/2, d(x,y₀) ≥ 1/2 were estimated wrongly; their contribution has a good sign and is dropped | C.4, C.5 | the test field in Section 3 is built such that this case does not occur separately (Proposition 3.2(c)) |
| F3 (A2, C2) | the function a₀ depended on all modes; define it with the modes of order ≤ λ² | C.3 | Section 3.3 (projections Π) |
| F4 (B2) | the number of zeros on small circles is needed for shifts whose size depends on the function | B.3, new part (c′) | Lemma 6.5 is used for the field h only |
| F5 (B1) | the points of a structure must lie near its first point | B.1, B.2(a) | Section 7.1 |
| F6, F7 (B1, B2) | wording: domain of χ, radii 1.1r_*, error terms, genericity of the path, meaning of "persists" | B.3, B.4, B.6, B.7 | Sections 7 and 8, as far as needed |
| F8 (A1) | credit to Keller, Mossel and Sen | Part A | Section 1.5 |
| E1 to E7 | errata of the author, checked by the auditor (`errata_ABC.md`) | all entered | E1, E2 in Section 7 |
| H1 (D) | credit to Russo 1978 | Part D | `nodal-lines-topology-transport`, Section 1.5 |
| H2 (D.1) | the sphere: complete marking argument; scope of the statement | Part D | Section 2.3 there |
| H3 (F) | value of n₀ | Part F | Theorem 1.7 there (n ≥ 11) |
| H4 (F.2) | radius of the sphere, a/4 in place of a/2, discs of radius n/2 | F.4 | Theorem 1.8(b) there has another proof (Section 6) |
| H5, H6 (G) | shorter argument; credit to Häggström, Peres and Schonmann | Part G | Sections 1.5 and 3 there |

## 3. Are the published statements exactly the proved forms?

| Published | Proved form | Remark |
|---|---|---|
| Sheet N091 (11); paper II, Theorem 1.3 | B1 for F and for all large n, even or odd | same |
| Sheet N091 (12), first statement; paper II, Theorem 1.1 | B2 | same |
| Sheet N091 (12), last sentence; paper II, Corollary 1.2(b) | B2 and the verified bound E N_R ≤ Cn²R^(−1−c) | one line; written by the integrator |
| Sheet N091 (13); paper I, Theorem 1.7, Corollary 1.9 | F, F.2, and the bounds for even n in `nodal-four-arms-projective` | the sheet has n ≥ 13 (both checks), the paper n ≥ 11 (hostile audit) |
| Sheet N091 (14); paper II, Theorem 1.4 | A1, A2 | same |
| Sheet N091 (15); paper II, Theorem 1.6 | C2 | conditional on (X) |
| Sheet N091 (16); paper I, Theorems 1.1 to 1.4 | D, D.1, D′, and G in the stronger form of the blind reader | the integral form of G: blind proof; the hostile auditor notes that the constructor's proof gives it, too (his Section 4.2, Step 4). D.1 has only the hostile audit (it was not among the blind statements) |
| Sheet N091, model case after (16); paper I, Theorem 1.6 | E | same |
| Sheet N096, Theorem 7; paper II, Theorem 1.5(a) | C1 | same |
| Sheet N225, addition after (12); paper II, Theorem 1.5(b) | **the version of C1 for the plane** | written by the integrator after a remark of the hostile auditor; **no separate check** when this was written; *derived again in both paper audits of paper II, see Section 9* |

"Paper I" = `nodal-lines-topology-transport`, "paper II" = `nodal-four-arms-projective-2`.

## 4. The blind proof of B2 and antipodal places

In the version of 10:41 PT the blind report used that for given points y₁, …, y_m there is a function in the space of spherical harmonics that is ≥ 1 near all of them. For odd n this is false if two of the points are nearly antipodal, because then the functions are odd. The integrator found this at 10:50 PT and told the coordinator. The final version (11:03 PT, md5 below) has the condition d(y_i,−y_j) ≥ 1/2 for odd n and shows that in the mean at most C log n domains touch two antipodal places. The integrator read the new text (B2.1(D), B2.7, B2.8) and found no gap. Section 9 of paper II was written before this version was known to the integrator; it uses the same idea with small spots, and at most C log R such domains. The constructor's proof of B2 had treated antipodal pairs correctly from the beginning (B.6, "Antipodal pairs").

## 5. Not checked separately

*(Items 1 and 2 are out of date since 13:19 PT, 30 December 2026: both papers are final, and the paper auditors derived these parts again.)*

1. The version of C1 for the random plane wave (Section 3, last line of the table).
2. The two papers as written: no paper audit yet. New proofs by the integrator in them: paper II, Lemma 6.1 (difference of f_n and F of the order R³n^(−2), by Duhamel's formula), the form of Section 9 with small spots, Theorem 1.5(b), Corollary 1.2(b); paper I, Lemma 6.2.
3. "Proposition G*" in Section 4.2 of `audit_hostile_DEFG.md`: the auditor's remark that alternative (b) of G.1 holds without a condition, and that for a fixed level u ≠ 0 crossing probabilities decay faster than every power. It is not used and not on the sheets. If it is confirmed, two entries of sheet N091 can be improved.
4. The sketches E.4 (2) and (5) in `constructor_DE.md` (random waves with a small spectral width; number of components for fields as in E). They are marked as sketches there and are not on the sheets.

## 6. Credits and novelty

Short searches by the constructor and by both hostile auditors (30 December 2026); they do not prove novelty.
- *A.* Hypercontractivity turns a small largest influence into many changes: J. Kahn, G. Kalai, N. Linial (1988), M. Talagrand (1994); the Gaussian version with the same order (log n)^(1/2): N. Keller, E. Mossel, A. Sen (2012). Variance bounds C/log for thresholds of Gaussian percolation: A. Rivera (2021), S. Muirhead, A. Rivera, H. Vanneuville (2023), after S. Chatterjee. The projective plane in percolation: M. H. Freedman (1997).
- *B.* The scheme for components (few critical points with small values, Euler's formula) is due to F. Nazarov and M. Sodin (2020); the use of saddles with four long arms for large components is from `targets/large-components-flips`.
- *C.* The theorem is a refinement of Theorem 1.3 of the paper `nodal-four-arms`. Four-arm saddles in the study of component counts: D. Beliaev, M. McAuley, S. Muirhead (2020, 2022).
- *D.* L. Russo (1978) for lattices; mass transport: O. Häggström (1997), I. Benjamini, R. Lyons, Y. Peres, O. Schramm (1999).
- *E.* Counting changes on a path to an independent copy: D. Beliaev, S. Muirhead, A. Rivera (2020); the three states on the torus: A. Rivera (2021), Lemma 4.2.
- *F.* The odd nodal line: A. Eremenko, D. Jakobson, N. Nadirashvili (2007); diffeomorphism groups: S. Smale (1959), A. Gramain (1973); families of nodal sets over projective spaces in min–max theory: L. Guth (2009), F. C. Marques and A. Neves (2017).
- *G.* The transport argument: O. Häggström, Y. Peres, R. H. Schonmann (1999); bounded components at levels ℓ > 0: S. Muirhead, A. Rivera, H. Vanneuville (2023), Theorem 1.3.
- New as far as we can tell: the exponents 5 and 7; the monotone lemma (one parameter in place of a union bound over many signs); four arms for odd degree by an argument of Borsuk–Ulam type; the bounds for L_n; C1 with the square of π₄; the consequences of (X); D for nodal lines with the exponent −2, D′, E without positive association, G for saddles.

## 7. Files of this folder

| File | md5 | Content |
|---|---|---|
| `constructor_ABC_audited.md` | 9fbd7221be1b1054586a8c72ef82f5e0 | text on Parts A, B, C as audited |
| `constructor_ABC.md` | 06e78f5b556602e50e536f622131ee42 | the same with the errata and the fixes F1 to F8 (marks at 25 places) |
| `constructor_DE_audited.md` | c8efdc1035e64a44d325b76c0fed43bb | text on Parts D, E as audited |
| `constructor_DE.md` | e68d124945caa888dfd8be5e3fb4aa4b | the same with H1, H2 |
| `constructor_F_audited.md` | a57c6bafb1495d5501184acec81fbe54 | text on Part F as audited |
| `constructor_F.md` | 8534859f66f4d57ff8ab3b84b8d04e0f | the same with H3, H4 |
| `constructor_G_audited.md` | b0260053d1731b5c68f850c7b321a8d2 | text on Part G as audited |
| `constructor_G.md` | 9023675d1af0b0e64a58c004d9271efd | the same with H5, H6 |
| `errata_ABC.md` | 061b2359a1fda99e5c70f4866831fc91 | author's errata E1 to E7 |
| `audit_hostile_ABC.md` | d4f5fb8551051ec5ffd0d3ac5820b79b | hostile audit of Parts A, B, C |
| `audit_hostile_DEFG.md` | 77ae9fb6255cfcfde6781bf879f7ba8b | hostile audit of Parts D to G |
| `blind_reconstruction_ABC.md` | a2c9349c4807be6dbb9af4b9a4f22949 | blind reconstruction of A1 to C2 (final state, 11:03 PT) |
| `blind_reconstruction_DEFG.md` | 6864a8cc6599a6916be5343454b9d1d9 | blind reconstruction of D to G |
| `blind_statements_ABC.md` | 5f726e8d71aeae6ac4c4c9bbf90ec1be | what the blind reader of A to C received |
| `blind_statements_DEFG.md` | 1fbd1e4c2b086182bf57994c142896b4 | what the blind reader of D to G received |
| `uses_V_blind_reconstruction.md` | a03a67077827308a26cfa4c8a2ed8d03 | older report [V], cited in Parts B and C |
| `uses_Vprime_blind_reconstruction.md` | 7a2376b425a5daa5c134370d172316c1 | older report [V′], cited in Part B |
| `code/sign_changes.py` | 42f556c277f5a87736939bb757a02983 | constructor: simulation of L_n |
| `code_audit_ABC/constants.py` | 427e342bf0170a9969ab8a7cc597ab19 | auditor: check of constants |
| `code_audit_ABC/coupling.py` | b436f74ac282c34ec11a5a58b081fd8f | auditor: size of f_n − F |
| `code_audit_ABC/signchanges.py` | a6f2715504f3e0cc8a6705c110cf8891 | auditor: simulation of L_n |
| `code_audit_DEFG/bern.py` | f9776c3800fb3a6f88d5f150f2689354 | auditor: test of Lemma B.1 |
| `code_audit_DEFG/canon.py` | e002cbc2583cdc35983717608da40939 | auditor: test of Lemma B.1 on the sphere |
| `code_audit_DEFG/flip.cpp` | 1f400c6f18ef407aaabf44449920f4b4 | auditor: test of Theorem F |
| `code_blind_DEFG/ftest.py` | 03aec036f3150cad0126b8a31339ff0f | blind reader: test of Theorem F |

`uses_V_blind_reconstruction.md` and `uses_Vprime_blind_reconstruction.md` are two older reports of blind readers of this project (variance and first lower bound, both of 30 December 2026, about 01 PT). They are here because the constructor's text cites their lemmas ("[V]", "[V′]"); the hostile auditor of Parts A to C read again what is used from [V], Section 3. Their results are also in the papers `nodal-four-arms` and `nodal-four-arms-projective`, which passed two paper audits each.

*Checksums (added 31 December 2026, 13:36 PT).* In four programs only blanks around the sign for the matrix product were added after the table was made. Their md5 now: `code/sign_changes.py` a9d09b95aa1d9dd22eb2964ff6c6fe77, `code_audit_ABC/signchanges.py` 662ce151d900572db0b9d9417bde0045, `code_audit_DEFG/canon.py` b0da2c718b030f8f04fed01869e4c2b3, `code_blind_DEFG/ftest.py` ce05f5a064d7912ec91dd927666fe1bf.

## 8. Times (Pacific time, 30 December 2026)

Constructor: Parts A to C frozen at 03:50, Parts D to G in the morning, errata before 09:00. Hostile audits: ABC 09:01 to 09:43; DEFG 09:02 to 09:41. Blind readers: DEFG 09:02 to 09:52; ABC 09:02 to 10:55, corrected for odd n at 11:03. Integration: 10:09 to 11:21 (paper I 10:29, paper II 11:06).

## 9. Recorded

30 December 2026, 11:41 PT. Published in commit cf9640b52 (11:31 PT). Entered: `problems.yaml` (N091, its target is this folder now; N096, N088, N225 with their old targets), `catalog/openness/C2_nodal.md` (P067-Q18, P127-Q1, P040-Q2 / P067-Q16), `catalog/openness/ATT_attributed.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. All four problems stay **partial**; no count changed.

Added at 12:20 PT: the paper `nodal-lines-topology-transport` is final since commit 883b90ae8 (12:13 PT; version 1.1, two independent paper audits). N091 stays **partial**.

Added at 14:07 PT: the paper `nodal-four-arms-projective-2` is final since commit 601263fd7 (13:19 PT; version 1.1, two independent paper audits). The version of C1 for the random plane wave (Section 3, last line of the table; Section 5, item 1; Theorem 1.5(b) of the paper) was derived again in both paper audits; it has no blind reconstruction. Entered: `problems.yaml` (N091, N225), `catalog/openness/ATT_attributed.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The four problems stay **partial**.
