Curated by Paata Ivanisvili

# Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.1, 30 December 2026, 6:56 AM PT (audited version: 1.0, 30 December 2026, 6:01 AM PT). Problem N055, Question 10.4 of Jaye and Nazarov.

| | |
|---|---|
| Pages | 48 (audited version: 48), 13 references, `amsart` |
| `main.tex` | md5 `abd045095704e45dc2ec75038303c922` (audited version: `619cdf918bb30edbd2fe2f426d11ce3b`) |
| `main.pdf` | md5 `cc1e330fe55820c0ec897aa49df15e95` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `0716308db2e782470bce85a30219bf53`; programs in `code_audit1/` (in the report: n055_AUDIT_paper_II_1_code) |
| `AUDIT_paper_2.md` | md5 `4e3609f07e82d212cbde337a87cfd532`; it came without programs |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs: no errors, no undefined references, three overfull boxes (4.4 pt, 3.2 pt, 1.0 pt; the same as before). The numbers of all 199 labels are the same as in version 1.0 (compared by program).

## Content

Theorem 1.1: the answer to Question 10.4 is yes for all s in (1,d-1) and all d >= 3, with some eps = eps(d,s) > 0. The strong form mu(B(0,R)) >= c(mu)R^s stays open. Part A (Sections 3 to 11): all s > 3 with exponents that do not depend on d. Part B (Sections 12 to 16): s = 3 with every exponent below 41/27. For s < 3 the paper quotes Part I (version 2.0, md5 74e3eeea12806fe4ce572afa1c6fcc71).

## Checks of the statements

The proofs were found in texts of this project (`targets/riesz-growth-remaining-orders/`). Every text had a hostile audit and a blind reconstruction before or while this paper was written; the paper itself had the two paper audits. Level 1: the blind reader had only the statement. Level 2: also the statements of the key lemmas, without proofs. The table for every order s and every dimension d, with the name of the report, is `CASE_TABLE.md` in the target folder.

| In this paper | Source | Hostile audit | Blind reconstruction | Paper audits |
|---|---|---|---|---|
| Theorem 4.1, Corollary 4.2 (the energy does not concentrate) | H4, H5 | VALID | H4-S2 PROVED, level 1; H5-S2 PROVED, level 2 | VALID (2) |
| Section 5 (mean value of the potential), Theorem 6.1 (thinness, two levels) | R4, R4b | VALID WITH FIXES | R4 PROVED, level 2; R4b PROVED, level 1 | VALID (2) |
| Theorem 9.1, integers s >= 5 | H4 (s = 5: R3) | VALID | PROVED, level 1 | VALID (2) |
| Theorem 9.1, s = 4 | H2 | VALID | PROVED, level 1, with a number that depends on d | VALID (2) |
| Theorem 10.12, Lemma 10.13 (no planes in thin clusters) | H5, H3 | VALID | S4-thin PROVED by three readers, level 2; one of them had a hint for one lemma. For 3 < s < 5: H3-S4 PROVED, level 1 | VALID (2) |
| Proposition 10.1 (growth on flat scales) | H5 | VALID | L7 (from S4-thin) PROVED, level 2 | VALID (2) |
| Theorem 11.1, non-integers s > 5 | H5 | VALID | S1 from L7, with the lemmas for the scales t and t^2/T: PROVED, level 2 | VALID (2) |
| Theorem 11.1, 3 < s < 5 | H2, H3 | VALID | PROVED, level 1 | VALID (2) |
| Theorem 12.1 (the theorem on R^4) | S3 | VALID WITH FIXES | PROVED by two readers: level 1, with a computer for one matrix inequality; level 2 | VALID (2) |
| Theorem 16.1, s = 3 | R7 | VALID | PROVED, level 1; F1, F1' for s = 3 (Part I, Theorem 4.1(b), Corollary 4.9): blind reconstruction PROVED, by a reader who had read Part I before | VALID (2) |

Only the paper audits cover the points in which this paper goes beyond its sources; they are listed under "Older records" below.

## Fixes of the two paper audits (merge of 30 December 2026)

Both audits found all statements and proofs VALID: no fatal and no major issue. No statement of a theorem and no number of a theorem, lemma or equation was changed. A1 and A2 are the two reports.

| Issue | Class | Place | What was done |
|---|---|---|---|
| A2, 1 | minor | abstract; Section 12.1 | the theorem on R^4 is described with its condition at small scales |
| A2, 2 (= A1, optional 1) | minor | Section 1.6 | eps = s/2 is read as mu(B(0,R)) >= c(mu)R^s; text of A2, with "nice and reflectionless" in place of "of this kind" |
| A1, 3 and A2, 3 (= C2) | minor | proof of Lemma 7.3 | cut-off min(1,(3-2\|x\|)_+) with compact support in B(0,2) |
| A2, 3 | minor | proof of Lemma 7.3; Section 2.2 | cut-off that is 0 off B(0,3 rho), Lipschitz constant 1/rho; condition \|z\|+2 rho < T/16 |
| A1, 1 and A2, 4 (= C1) | minor | Table 1 | larger exponents of Part I for 3 < s < 11/3 and 4 < s < 13/3, text C1, and for s = 5 (A1) |
| A1, 2 | minor | Section 2.1 | why 0 in supp mu is no restriction |
| A1, 4 | cosmetic | proof of Lemma 3.3(b); before (16.1) | [PG, Lemma 14.4(b)], [I, Lemma 2.1] and [SO, Theorem 1.3] cited |
| A2, 5 | cosmetic | Section 1.6 | one sentence on sequences of radii with [CI, PG, AD, SO] |
| A1, 5, A2 (formal points) (= C4) | cosmetic | 12 comment lines | "% BLIND" lines deleted (not printed); the state of the checks is in `targets/riesz-growth-remaining-orders/AUDIT.md` |
| A1, 7 | cosmetic | preamble | 14 unused macros deleted |
| A1, 6 | cosmetic | both sheets | "for s < 3, s != 2, this is the number in the table" |
| A2, 6 and 7 | cosmetic | both sheets | were already made by the integrator (6:46 AM PT); checked |
| A2, 8 | cosmetic | N055_fields.yaml | was already made by the integrator; not a file of this folder |

Not applied, because they are optional and no fix: A1, optional 2 to 5; A2, optional 1 to 6; O1, O2 and O3 of CORRECTIONS_for_merge.md. O1 (larger exponents for s >= 7: s/2+(s^2-5s-2)/(2s(s+5)) for integers, s/2+(s-1)/(2(s+3)) for non-integers) was derived by the integrator, both paper auditors found it correct; it is an option for a later version and is not claimed. O2 is a shorter choice of the centres in Section 15.

## Older records (from version 1.0, shortened)

Sources (constructors' texts in `targets/riesz-growth-remaining-orders/`): Sections 3, 4, 7, 8, 9: H4; Section 4 (weights), 10, 11: H5, H3; Sections 5, 6: R4, R4b; Sections 12 to 15: S3 (version 2); Section 16: R7. All fixes of the hostile audits are built in (list in AUDIT.md of the target).

New compared with these texts, and read by the two paper auditors with special care (all correct): Proposition 5.6 for a general far field; Theorem 6.1 in one form for both levels; Step 3 of Section 6.4 (Corollary 4.2 with the weight g(Psi)); one lemma for all s > 3 in Section 8; epsilon_4 in Theorem 9.1 does not depend on d; Theorem 11.1 for 3 < s < 5 with the proof of Section 10; Lemma 3.3 for measures of finite energy; Proposition 16.2 with the blow-up of Section 7.

Quoted results: [I] Theorems 1.2, 4.1, Propositions 4.4, 4.8, 4.11, 7.1, 9.4, Lemmas 2.1, 3.1, 3.2, 4.5, 4.7, 4.10, 9.2, Corollary 4.9; [AD] Theorem 1.3(a), Corollary 3.6; [CI] Lemmas 6.1, 6.2, Proposition 6.3, (6.4); [PG] Lemma 14.4; [SO] Theorem 1.3.

Programs: code/check_counts.py (all exponents, exact arithmetic), code/check_radial_lemma.py (Section 12). No proof uses a computation except the ten values in Table 2 and the numbers in the proof of Lemma 12.5.
