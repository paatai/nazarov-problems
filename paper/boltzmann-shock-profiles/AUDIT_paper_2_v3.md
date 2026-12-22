Curated by Paata Ivanisvili

# Paper audit 2 of draft 3: paper/boltzmann-shock-profiles

22 December 2026, final 09:48 PT. Audited file: `main.tex`, md5 03a007e536143b4d3738753cb9642b74 (1705 lines, 39 pages). Problem N183.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 3.**
**Theorem 5 (every profile), read as an independent reader: proof complete and correct.**

Files in `code_audit2_v3/`: `fixes.diff` (md5 0cbccb06a9feecb1beb610f52fa34711, tested: `patch -p1`, three runs, 39 pages, no warnings, no overfull boxes; result md5 bb6e28ab2681a0d53abdaabae4dcfef8), two optional diffs (Section 4), tests with outputs.

## 1. What was read

- `main.tex` completely, line by line: Sections 1–12, Appendix A, bibliography. All proofs were redone, not only Section 10 and Appendix A.
- Both target folders (the two `AUDIT.md`, `blind_reconstruction_A.md` of the second folder, `every_profile_without_L2.diff`), `STATUS.md`, `REVISIONS.md`, sheet N183.
- Of the audits of draft 1: the first lines with the verdicts and the two `fixes.diff`, because their fixes had to be checked. Not opened: the report and the folder of audit 1 of draft 3.

## 2. The proofs

"Correct" means: every step was derived again, with the function spaces and the dependence of the constants.

| Part | Result | Points that were checked with special care |
|---|---|---|
| Sections 2, 3 | correct | Archimedes' law; Lemma 2.2 with a constant independent of s; symmetry of the lattice rates (Lemma 3.1); Lemma 3.3 |
| Section 4 | correct | the exit set, the retraction, the Conley–Ważewski argument with the two hyperbolic rest points, also if one unstable dimension is 0 |
| Section 5 | correct | hot Maxwellians; Lemma 5.2; Propositions 5.3 and 5.4 with constants independent of the Mach number |
| Section 6 | correct | Proposition 6.2 (dense gas costs entropy); exactly two rest points; sign of H_infinity |
| Section 7 | correct | "Dirac mass or density" (Lemma 7.1); lower semicontinuity; no concentration at xi = 0; mild form of the limit |
| Section 8 | correct | number and types of the pieces, choice of the piece, limits at both ends, continuous representative |
| Section 9 | correct | Lemma 9.2; Propositions 9.3 and 9.5; Theorem 2(c), (d) |
| **Section 10, Theorem 3** | **correct** | see 2.1 |
| Section 11, Theorem 4 | correct | shells and windows, gamma = 0, bounded measurable b |
| Section 12 | correct | Proposition 12.1, Steps 1–3; threshold 1.93897 |
| **Appendix A, Theorem 5** | **correct** | see 2.2 |

### 2.1 Section 10

- Uniqueness for the operator U, (10.2), (10.3): the boundary term vanishes along a sequence because of the weight.
- Proposition 10.1: A <= 2rCA + C/r with constants independent of delta; A is finite for each delta; the induction uses only f, …, f_m.
- Proposition 10.2: the splitting of the kernel; membership in L^2(M^{-1}dv) on the whole line without boundary data; the entropy identity and the vanishing boundary terms; zero fluxes exclude the kernel of L.
- Proposition 10.3: contact points, also on the left half-line; the sign in Step 3; steps (alpha)–(gamma); the limit is not zero because of the normalization; it has zero fluxes.
- Lemma 10.4: Jacobians (1 ± sigma·omega)/8, the integrals over the angle are finite. Proposition 10.5: iteration in L^1 and L^2.
- Lemma 10.6: the sphere identity, the trace theorem, the weights. Proposition 10.7: (1) also for beta = 0, (2), (3).
- Section 10.6: one delta for all derivatives; positivity, also at xi = 0. Remark 10.8 (i) and (ii).

### 2.2 Appendix A

- (A.4) for moments that are only locally integrable; (A.5): the positions y_m come from the convergence in measure; (A.6) with a constant independent of s and theta.
- Section A.2: factor 8/7, uniform in N.
- Lemma A.1: (A.9) and (A.10) with both cases for z_*; the moving level, integral of dy/N(y) equal to 2N^{-1/2}; (A.12)–(A.15); the contradiction with D >= 0 at both ends. The limit of Y_N at ±infinity follows from the weak convergence and m_2 <= C.
- Section A.4: exponent 13/4; the step from q to q'; the recursion (1)–(4): A_k <= 27 s_k, k and k-1 at least 2 in (3), K_0 >= 8C_3.
- Section A.5: (A.18)–(A.20); the iteration in L^1(I, dy) uses rho in L^2_loc(dx); (A.21); the inequality H_f <= H_infinity, so the constants depend only on (j, P, E).

## 3. Minor points (all in `fixes.diff`)

- **m1. Section 1.2, after Theorem 5.** The parenthesis "(Theorem 5 has one proof, which was checked line by line by a second reader.)" is a remark on checks and does not belong in a paper. Remove it. The status belongs in `STATUS.md`.
- **m2. Section 1.3.** Profiles for BGK models of systems are not mentioned. Added, one sentence and one reference: C. M. Cuesta, S. Hittmeir, C. Schmeiser, *Weak shocks of a BGK kinetic model for isentropic gas dynamics*, Kinet. Relat. Models 3 (2010), 255–279 (data and content checked).
- **m3. (A.13).** "One checks that" is replaced by the four-line proof.

## 4. Optional: stronger forms of Theorem 5

Both diffs are applied after `fixes.diff`; only one of them can be used. Both were tested (39 pages, no warnings).

**(A) `optional_without_L2.diff`** (md5 a9d3280ce5da088581214e846e936d7d; result d4b8a88b838265b4eb927dd5aac96e3c). Theorem 5 without "rho in L^2_loc". The proof is that of `every_profile_without_L2.diff` of the target folder. **I read it line by line: correct.** The minimal solution of Duhamel's formula on a short interval has density at most 3X; the difference h to F has equal particle fluxes at both ends, one is <= 0 and the other >= 0; so h vanishes at the ends and then on the interval. With the writer of draft 3 these are two readers. **Recommendation: use at least this form.**

**(B) `optional_every_profile.diff`** (md5 216ae0c3ac6a9344fea1b69ecc29fcec; result 1064f3ff85812675fd98371db712d474). *Every symmetric mild solution with the fluxes (j, P, E), bounded energy density (any bound C_0), rho in L^1_loc and the limits M_± has all properties of Theorems 1–3; the entropy production is then finite.* Three hypotheses of the present Theorem 5 disappear: the unspecified constant C_2, rho in L^2_loc, and the finite entropy production. The complete proof is in the diff. It is (A) and two new steps:

1. *(vi) in A.1.* The production of |xi| gives (int xi|xi|F dv)' >= m_2/4 - 9/4. The left side is the derivative of a function with values in [-1, 1]. So the mean of m_2 over unit intervals is at most 17, and (v) gives m_2 <= C with an absolute constant.
2. *"Dense regions near ±infinity" in A.5.* For W = int xi|v|^4 F dv we have W' <= -c m_5 + C/rho, and m_5 >= c > 0 by Lemma 6.1. So W' <= -c' where rho >= R_2. Near ±infinity W is almost constant and W' is almost zero outside of a set of small measure in x. So the set {rho >= R_2} has small measure in y there, and every y_0 has neighbours y_1, y_2 with rho <= R_2. For bounded y_0 any neighbours with finite density suffice. So rho is bounded, first with a bound that depends on f; then Theorem 3 and the entropy identity hold, and the entropy bound gives the constants that depend on (j, P, E) only.

This form has one writer and no second reader. **It needs a second check before it is used** (new text: (vi), about 6 lines; A.5, about 25 lines). In my opinion it is worth it: the statement becomes "every axially symmetric profile with bounded energy density".

## 5. The fixes of the audits of draft 1

All of them are in draft 3, word for word (43 of 48 and 20 of 24 added lines) or in substance. The differences (12.1, [ABN], the title of Povzner's paper, 1.5, 9.4) are deliberate and are listed in `STATUS.md` or `REVISIONS.md`.

## 6. Abstract, introduction, literature

- No claim goes beyond the theorems. Sections 1.4 and 1.5 agree with the proofs.
- Compared with the sources: the quotations of Pogan–Zumbrun (Section 1.3), Nazarov–Zumbrun (Section 5) and Golse 2005 (Section 12); Métivier–Zumbrun, Theorem 1.1; Duan–Li–Zhang; Wynter; Albritton–Bedrossian–Novack; Erbar, Lemma 2.6; Cai–Torrilhon with the threshold 1.939; Problem 4.3 of the list of the American Institute of Mathematics.
- All 57 entries were compared with Crossref; no difference. Not in Crossref: [ABN], [AIM], [AIMPL], [CS], [DLZ], [NT], [Wa], [Wy].
- Novelty: `catalog/recheck/priority_check_1222.md`, Section 5, and a new search: no earlier existence proof for strong shocks.
- House style: author line, pdfauthor, the sentence in the Acknowledgments once, no forbidden names, no internal terms except m1.

## 7. Tests (evidence only)

- `check_inequalities.py`: Lemmas 2.1, 2.2, 5.2(i), 9.2, 10.4, 10.6, the mean over the angle in Section 11, the jump conditions. No violation.
- `check_every_profile.py`: Section A.2, (A.10), (A.12), (A.13), the error in Step 3 of Lemma A.1, the first paragraph and the recursion of A.4; the two inequalities of the stronger form (B). No violation.
- `lattice_shock.py`: finite systems with exact collisions as in Section 3 on small lattices (66–118 points, 15 000–86 000 collisions). There are exactly three collision invariants, the retraction of Section 4 has no violation, and for the Mach numbers 1.5, 2 and 3 the orbit between the two equilibria is found. Flux defect at most 1 percent, entropy balance up to 10, 7 and 5 percent (first order scheme), sup m_2/P = 2.2, 2.3, 2.5.

## Corrections (22 December 2026, 10:15 PT, at the merge)

The verdict, the results on the proofs, the minor points and the diffs are unchanged. Four sentences above say more than was checked:

1. *Section 6, bibliography.* Also [Gr2] (Grad 1963, "Asymptotic theory of the Boltzmann equation. II") has no entry in Crossref; the search returns a different paper of the same year. So 48 of the 57 entries were compared, nine could not be. For [Po] only the English translation is in Crossref.
2. *Section 7, `check_inequalities.py`.* "No violation" holds up to the Monte Carlo error: for Lemma 2.1 the sampled ratios are 0.990 (bound: at least 1), 1.002 and 1.004 (bound: at most 1).
3. *Section 7, `lattice_shock.py`.* What was computed is a stationary solution on a finite interval with the two equilibria as boundary values, not an orbit on the whole line. The iteration was stopped after 3000 steps, when the change per step was about 5e-6; the tolerance 1e-9 was not reached. The flux defect is at most 1.1 percent. The entropy flux decreases only up to increases of at most 1e-3.
4. *The same test, choice of the lattices.* They were chosen by a search such that both discrete Maxwellians with the given fluxes exist. On two coarser or shorter lattices that were tried before, the cold state does not exist for Mach number 2 and larger, and the first iteration failed there. For large n its existence is Proposition 6.3; the test says nothing about that.
