Curated by Paata Ivanisvili

# STATUS: `paper/ad-regular-zbar-rigidity/` (problem N053, second paper)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**Version 1.0**, 29 December 2026, 23:47 PT (audited: version 0.9, 29 December 2026, 22:55 PT). "Uniform rectifiability and the kernel z̄/z²". 32 pages, 24 references, 3 figures (TikZ), `amsart`. Target: `targets/ad-regular-zbar-4/` (record of the earlier checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | b3b0449118ae28c66922324b9f4b77d7 (version 0.9: 353c3a8be2f068a6774946d8cd5373af); since 31 December 2026, with the note named at the end of this file: eaebadc54de32923ab164b0e33c658d9 |
| `main.pdf` (contains a time stamp, changes with every build) | c56ef2226ae74c282be3bda011e1e542; since 31 December 2026: a8007984b483c5554dcf546abbe5c400 |
| `AUDIT_paper_1.md` (programs in `code_audit1/`) | 111d5e7d410dfa8c1c933c54b99ee4f2 |
| `AUDIT_paper_2.md` | d6bc30b72e3841b87c322934629201e8 |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes; auxiliary files removed. All numbers of theorems, lemmas and equations are those of version 0.9.

## Paper audits and fixes

Both auditors read version 0.9 completely and derived every statement again, independently of each other: no fatal and no major problem. The differences between the versions are in `code_audit1/merged_fixes.diff`.

| Fix | Report | Place |
|---|---|---|
| "AD-regular" excludes a point mass: the support has more than one point | audit 1, issue 1 (minor) | Section 1.1, before (1.1) |
| t₁ ∈ (0,1] | audit 1, issue 2 (cosmetic) | Lemma 9.1 |
| Why ∂ₓu = ∂ₓC = 0 between two lines (translation invariance alone gives only constants) | audit 1, issue 3 = audit 2, issue 1 (minor) | Section 9.7, Step 5; text of audit 1 with one reason more. Audit 2 has another proof: there are only finitely many lines, and C and u are constant on every component |
| From (10.16) to the T(1) theorem: BMO, smooth truncations; μ is comparable with length | audit 1, issue 4 (minor); audit 2, optional 1 | Section 10.7, Step 2 |
| The letter ψ had two meanings: now φ₁ in Claim 1 | audit 2, issue 2 (cosmetic) | Section 10.6, Claim 1 |
| Sheet N053: "T_μ(1) bounded off the support" implies boundedness on L²(μ), but is not equivalent to it for a fixed measure | audit 1, issue 5 (minor) | `problems/N053-…/problem.tex`, Precise restatement and Problem |

Optional items that are applied, because both readings support them: only finitely many chords meet B(0,r), since their densities are at least 1/|N| (Section 9.7, Step 4; audit 1, optional 2; the same estimate is in issue 1 of audit 2); Remark 4.13 of Hytönen and Kairema for (D3) (Section 9.2; both reports); Corollary 2 of Chunaev, Mateu and Tolsa for the range of t (Section 1.3; audit 2, optional 4; audit 1 opened the source too); in Section 11, item 5, M should not depend on C₀, and a partial answer for given C₀ (audit 2, optional 3; the merger checked the proof: rescaling, bounds for γ_m as in the proof of Theorem 1.4, Lemma 2.3, Corollary 1.7).

Not applied (optional): another letter for κ = 1/(32n) in Section 9 (audit 1, optional 1); a remark that the converse of the condition in Corollary 1.2 fails (audit 1, optional 3; it is on the sheet); the theorem of Mattila, Melnikov and Verdera through the curvature, without the T(1) theorem (audit 1, optional 5); the number of the chapter in the book of Christ (audit 2, optional 1; neither auditor opened the book).

After the merge all changed places were read again in the compiled PDF.

## What the paper proves

Theorem 1.1: for an AD-regular measure μ of dimension 1 in the plane, the operator with the kernel z̄/z² is bounded on L²(μ) if and only if μ is uniformly rectifiable. Corollary 1.2: the same if only T_μ1 is bounded off the support; this is the condition printed in the paper of Jaye and Nazarov, so their question has the answer no. Corollary 1.7: the only AD-regular measures with unbounded support and constant densities of all orders are the multiples of length on lines.

The paper is self-contained up to classical theorems (list below). It does not quote other papers of this collection.

## Theorems, and where the proofs come from

| Paper | Name in the project | Section | Proof taken from |
|---|---|---|---|
| Theorem 1.6 (γ is not entire) | Theorem Y | 3–8 | `targets/ad-regular-zbar-4/constructor_Y.md`, version 3 (md5 8c2708ec56c2238512e74e7e1c41529c) |
| Theorem 1.5 (γ is meromorphic; a pole forces a line) | Theorem G of the sheet | 9 | `targets/ad-regular-zbar-kernel-3/constructor_A.md`, Section 3 (md5 1ab772d2fd27ebf19b11c6bc1f0089f1); the last step is new, see D4 |
| Theorem 1.4 (blow-up limits) | Theorem F of the sheet | 10 | the same file, Section 4, with its errata F1, F2; `targets/ad-regular-zbar-kernel-2/constructor_A.md`, Section 5 (md5 cdf0f05844f390c49dba6694591eed77), with its errata F1, F2 |
| Lemma 3.3 (exponential type) | part of Theorem J | 3 | `constructor_Y.md`, 0.3 (J) |
| Theorem 1.1, Corollaries 1.2, 1.7 | main theorem | 1 | `constructor_Y.md`, 0.2; Corollary 1.2 from the second hostile audit, issue I1 |

Theorems F and G are *not* in `paper/ad-regular-zbar-kernel`; that paper contains only the results on self-similar and Moran sets. This is why they are proved here in full.

## Changes against the audited texts (nothing else was changed in the proofs)

- **D1 (Section 8.2).** The passage from the asymptotic identity to the differential equation (Lemma 8.2) is shorter than in `constructor_Y.md`, 8(b). First the size of D_b gives that the first dm coefficients of R^z vanish; then one integrates by parts and uses Watson's lemma once. This is the remark at the end of 8(b) in the source, used as the proof. γ has no constant term, so the sum begins with k = 1.
- **D2 (Section 8.1).** The bound |u| ≤ A of Lemma 2.2 is used, so (8.1) does not contain u. The lines are numbered by their direction θ at the critical point; this is issue I3 of the second audit.
- **D3 (Lemma 2.3).** The constant C_0 does not change in the limit (issue I2). The lemma is stated also for measures that satisfy the laws up to a finite order, because Section 10 needs this.
- **D4 (Section 9.7, Steps 3 to 5).** The source quotes Theorem D (supports that are smooth arcs off a discrete set). Here the end is elementary: the two boundary values of u on a segment have the sum 0; at a zero of the entire function two half-lines with equal density must meet, because of a logarithm; two parallel lines are impossible, because u is constant between them.
- **D5 (Section 10.7, Step 2).** From the bound of the discrete Cauchy sums to uniform rectifiability by the T(1) theorem and the theorem of Mattila, Melnikov and Verdera. The source uses the β-numbers and a theorem of David and Semmes.
- **D6 (Section 10.5).** The sum over all fat triples, the good scales and the six steps are as in the source, with the erratum "s_{n_1} ≤ c ε²" built in.
- **D7.** The Brownian proof of the end is only indicated (Remark 8.3) and marked as not used.
- **D8.** Notation: η, a for the half-plane (source: n, a_0), q for the number of the points ζ_j, κ(w) = 1/(w − j w̄) in Section 10, 𝔠 for the Menger curvature.

## Classical theorems used

Besicovitch's projection theorem; Radó's theorem; continua of finite length contain rectifiable arcs, boundary bumping; Hausdorff limits, Arzelà–Ascoli, Vitali; Watson's lemma, Phragmén–Lindelöf, the characteristic of Nevanlinna; dyadic cubes of Hytönen and Kairema; the inequality of Azuma and Hoeffding; Melnikov's identity; the T(1) theorem on spaces of homogeneous type; the theorem of Mattila, Melnikov and Verdera; for the easy implication the theorem of David.

## Checks

- The integrator read the proof of Theorem 1.6 and derived each step again, before the reports of the four readers were opened; no gap. Sections 9 and 10 were checked line by line while they were written out; no gap.
- Checks of the source text of Theorem 1.6: two hostile audits (VALID, no fix required) and two blind reconstructions (PROVED at level 2). Details: `targets/ad-regular-zbar-4/AUDIT.md`. All remarks of the auditors are carried out in the paper.
- Two independent paper audits of version 0.9, 29 December 2026 (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`): ACCEPT WITH FIXES. Not opened by the auditors, compared from memory only: the books, Huovinen's papers, Mattila–Melnikov–Verdera, David–Journé, David 1984, Melnikov.
- Numerical tests (audit 1, `code_audit1/`): the formula for p_K in Lemma 10.5 on 20,000 random triples; the partial fractions (10.2); three lines at 60°; the main term of Lemma 6.3 and the signs of the integers of Lemma 6.2 on 12 random atomic measures.
- All checks were made by automated readers, not by human referees.

## Note on the lower density (31 December 2026, 21:10 PT)

- Section 11, item 3, asked whether a positive lower density almost everywhere is sufficient in place of the lower bound in (1.1). This condition seems to be sufficient, by a known lemma of Nazarov, Tolsa and Volberg (2014) and Theorem 1.1. A dated note in the same item now says so, with the argument; one reference added (number 24; the book of Rudin is now 25). Details: `targets/ad-regular-zbar-4/AUDIT.md`, Section 9.
- Old text of the item: "Without the lower bound in (1.1) the theorem is false [15]. Which weaker condition is sufficient? A natural candidate is that the lower density of μ is positive almost everywhere, as in Huovinen's theorem on principal values." It stays; the note, in parentheses, follows it.
- No theorem, no proof and no number of a theorem or an equation changed, and the version number and the date on the first page stay. **The note was not read by the paper auditors**, and the argument in it has no hostile audit and no blind reconstruction; no theorem of the paper uses it.
- 32 pages, now 25 references. Build: four runs as above; no errors, no undefined references, no overfull boxes. The paper stays **FINAL**.
