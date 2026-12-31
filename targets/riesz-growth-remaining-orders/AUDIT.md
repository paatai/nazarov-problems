Curated by Paata Ivanisvili

# Audit record: Question 10.4 of Jaye and Nazarov, the remaining orders (N055)

**Label of the sheet: Solved: yes, for all s in (1,d-1), integer or not, with an eps > 0 that depends only on d and s. The strong form eps = s/2 (growth like R^s), in which the authors are especially interested, is open.** State: 30 December 2026, 7:45 AM PT. All checks were made by automated readers.

## 1. What is claimed

For all d >= 3 and 1 < s < d-1 there is eps = eps(d,s) > 0 with R^{-s/2-eps} mu(B(0,R)) -> infinity for every nonzero nice reflectionless measure mu for the s-Riesz transform. Orders s < 3 and s = 4, 5, and s >= d-3 or small d: target riesz-growth-all-radii (Part I of the paper). New here: s = 3 (every g < 41/27), non-integers s > 4 and integers s >= 6 in all dimensions. Paper: reflectionless-growth-remaining-orders (Part II, version 1.1, 48 pages).

## 2. Texts and verdicts

*Level 1*: the blind reader had only the statement. *Level 2*: also the statements of the key lemmas, without proofs. The case by case table (which statement, which reader, level, hint for every order s and dimension d) is CASE_TABLE.md in this folder.

| Text (audited md5) | Claim | Hostile audit | Blind reconstruction |
|---|---|---|---|
| constructor_R4.md (5b222d24934094936f23f489ef580887) | mean potential, thinness, all s, d | VALID WITH FIXES (2) | PROVED, level 2 |
| constructor_R4b.md (1d7088b9771f40c2e3ae1189448e63e7) | thinness, second level, integers | VALID WITH FIXES (1), two auditors | PROVED, full form, level 1 |
| constructor_H3.md (caf23fe4f9b3313dfd29739557c04149) | non-integers and integers under (C); no planes | VALID | second reader: S1, S2, S4 PROVED, S3 PROVED if its condition is read for both parts, level 1. First reader: closed without a proof |
| constructor_H4.md (92d57b5272ebe90fd657587f3f359011) | no concentration of energy; integers s >= 6 | VALID | first reader: S1, S2 PROVED, level 1 (S1 with first-level thinness for all radii up to T^{1-eps}, which is B7 of the R4 report). Second reader: stopped, notes only |
| constructor_H5.md (ab4061c3e57c93067c8c7b8206c4155f) | weighted form (S2); no planar pairs; non-integers s > 5 (S1) | VALID | S2: PROVED by the first reader, level 2. S1: in steps, see Section 3 |
| constructor_S3.md, version 2 (7e32faee71ef67757f2b1f1502ccac0a) | theorem on R^4 | VALID WITH FIXES (1) | first reader: PROVED, level 1, by another method; one 3x3 matrix inequality in two variables is verified by a computer in ball arithmetic. Second reader: PROVED, level 2 (the growth fact (F) is quoted) |
| constructor_R7.md (7115af3daface4964aa809d4cd26efe3) | s = 3 in all dimensions, given S3 | VALID | PROVED, level 1. Its inputs F1, F1' (small gain and square function with an effective far field; Part I, Theorem 4.1(b) and Corollary 4.9) for s = 3: blind reconstruction PROVED, blind_reconstruction_F1.md; before this task (about 6:10 AM PT, for the H5 task) the reader had read the density theorem and its proof in the paper reflectionless-growth-all-radii, which contains the same two facts for s in {2,3}; the scheme is the one of his own G2 report, which he had written before that |

R5 and R6 (hostile: VALID WITH FIXES) are not needed for the theorem; R6 is a second proof for integers s >= 6 with the same exponent.

## 3. The last case: non-integer s in (5,d-3), d >= 20

| step | blind proof |
|---|---|
| S4-thin: thin nice reflectionless measures do not converge to a multiple of H^m on an m-plane, m = floor(s) | three proofs, all level 2: blind_reconstruction_H5.md (with a hint of the coordinator for one lemma, L3), blind_reconstruction_1_S4thin.md and blind_reconstruction_2_H5.md (both without a hint). The three proofs use different ideas at the key point |
| L7: growth of the density on flat scales, from S4-thin | blind_reconstruction_L7.md: PROVED, level 2, without a hint; no condition on (s,d) |
| S1 from L7, with the lemmas H4-L4, H4-L5, H4-L6 for s > 5 | blind_reconstruction_S1fromL7.md: PROVED, level 2, without a hint, with the three lemmas for every s > 5, integer or not, and every d > s+1. Before that blind_reconstruction_2_H5.md, Section 2, level 2, which quotes the three lemmas |
| what they rest on | S2 of H4 (level 1), S2 of H5 (level 2, one blind proof), L2 (level 2, both H5 readers), thinness B7 (level 2) |

The last two steps were given to two of the three readers of S4-thin (L7 to the S4-thin reader, the rest to the second H5 reader) after the integrator had reported that nobody had treated them. The integrator has read the first proof of S4-thin, the proof of S2 of H5, the proof of L7 and the proof of S1 from L7 line by line: correct; and he has compared the statements at the points where they are used (class of measures, constants, conditions on (s,d)): they fit, see CASE_TABLE.md, Section 2. Two small points of T4: in T4.2 the bound near xi = 0 is needed for all degrees l, not only for l = 0 (it is true, because all multipliers are O(xi^2) there); in T4.3 the limit is first cH^m, and then c = 1 follows from F_1(0). REDUCTION_row14.md is a page of the integrator, not blind and older than these two reports: it writes out how the other blind reports fit together in this case.

## 4. Paper audits and vote

- *Paper audits.* Two independent audits of Part II: ACCEPT WITH FIXES, all statements and proofs VALID, no fatal and no major issue; all fixes are merged (version 1.1, final). Reports and list of the fixes: paper/reflectionless-growth-remaining-orders/AUDIT_paper_1.md, AUDIT_paper_2.md, STATUS.md. Part I has two paper audits, too.
- *Vote, 30 December 2026* (catalog/recheck/panel_N055_G.md, panel_N055_H.md, panel_N055_I.md): 3 of 3 for "solved", about 85:15, 75:25 and 70:30. They did not check the proofs. All three voted under the condition that the last blind reconstruction (Section 3) is positive, and all three want the strong form eps = s/2 to be named as open next to the label. Their strongest objection: the authors say that they are especially interested in eps = s/2, and this is open for every s for which such measures exist. Their answer: this sentence stands outside the numbered question, and it asks for a better answer to "this question". Copy that they read: EX/panels/N055_neutral, tex md5 0fe85ee9...

## 5. Fixes of the hostile audits, and where they are carried out in the paper

* R4: U(y,R) is the sum over 2^i <= T/2: definition before (5.1). a > 0: Section 2.2, from [I, (F2)]. Continuity of f: Proposition 5.4.
* R4b: the bound (2.1) for all r >= t_2: Section 9.2, regime (F), check of (6.1), with (9.2) for max(r,T^{eps_1}t). Order of the exponents: eps_a = 6 eps_1, eps_2 = eps_b = 2^{10} eps_1, eps_1 < 2^{-14} eps_*.
* H4, F1: Proposition 3.2, Step 4, uses a centre off R^n, so all integrals converge absolutely. F2: exponents as above. F3: proof of Theorem 4.1. F5: Lemma 3.3 uses only s >= D-3. F7: credits in Section 1.4 and in the remark at the end of Section 4. F8: used in Section 9.3.
* H3, F1, F2: not needed any more. F3: after (10.1). F4: Lemma 10.6, Step 3. F5: Lemma 10.11. F6: contained in Lemma 3.3 and [I, Lemma 4.5]. F7: Lemma 7.4. F8: before the proof of Lemma 10.6. The sentence on Schwartz functions (audit of the draft of Part I): Lemma 10.6, Step 3.
* H5, F0/F1: (T1) in Section 4.3. F2: beginning of Section 10.8. F3: Section 10.5 (class L_m). F4: proof of Theorem 10.12. F5: proof of Theorem 4.1. F6: Lemma 10.14, Step 5. F7: after Lemma 10.4. F8: after the definition of planar measures.
* S3, F1: Proposition 3.2 is stated and proved for s >= 3, so it contains the case s = 3, n = 4 that is needed (the auditor gives another proof, with the stress tensor in place of the form in R^5). F2: Section 15.2. F3: Lemma 13.4. F4: Section 14.3. F6: credit to Rodiac in Section 1.4.
* R7, corrections 1 to 4: not needed, because Section 16 uses the thinness of Part I (Section 9 there) and the blow-up of Section 7.

## 6. What the integrator changed compared with the audited texts

General form of the mean value estimate (Proposition 5.6); one theorem for both levels of thinness (Theorem 6.1); the case of a thin cluster by the weighted theorem on energies; one lemma for all s > 3 below the flat scales; s = 4 with an exponent that does not depend on d; the forms for measures of finite energy by mollification; the blow-up for s = 3. Both paper auditors read these points with special care: correct. No blind reader has seen them; the question does not need them if the constructors' texts are correct (CASE_TABLE.md, Section 5).

## 7. What stays open, and limits of the checks

- The strong form mu(B(0,R)) >= c(mu)R^s for all large R. All exponents of the theorem are smaller than s.
- For s = 2 and s = 4 the number eps is positive but not explicit. The exponents are not optimal; for s >= 7 the same proof gives larger ones (paper STATUS.md, option O1), which are not claimed.
- Only at level 2 (the statements of the key lemmas were given) are the blind reconstructions of: s = 2; the first level of thinness in high dimensions (R4); S2 of H5, L2, S4-thin, L7 and S1 from L7 for the non-integer s in (5,d-3), d >= 20. One of the three readers of S4-thin had a hint for one lemma. The reader of F1, F1' for s = 3 had read Part I before. The author of blind_reconstruction_H5.md had by mistake printed short working notes of the blind readers of H3 and H4 (2 to 3 KB, no proofs; these readers had not opened the texts of the constructor). He says so at the beginning of his report, and two remarks from these notes are marked in his attempts at level 1; the proof of S2 that counts here follows the level 2 plan. He had opened neither the constructor's texts nor a hostile report. (This sentence was added on 31 December 2026.)
- S2 of H5 has one blind proof only. Quoted theorems from the literature and from the other papers of this project were not proved again.
- Part E of blind_reconstruction_S3.md is about the limits of the method with certificates, and about what they mean for N047 and N052 (a). It is not a part of this question. The integrator had asked for it on 30 December, after the first message of the reader about his method. The reader calls E2 and E3 proved, level 1; E4 is numerical, except for the first line of its table and a simple certificate for N = 3. There is no report of a second reader on these proofs. The authors who worked on N052 (a) knew E2, E3 and E5, and one of them used the density of E3 to test his own ideas. No theorem of this record, no sheet and no paper uses Part E. E3 is about kernels that are invariant under translations; Theorems VI and VII of the sheet N052 use kernels with a fixed origin, for s < 2, and E3 does not exclude these. (Added on 31 December 2026.)

## 8. Programs and files

paper/reflectionless-growth-remaining-orders/code/: check_counts.py (all exponents, exact arithmetic), check_radial_lemma.py (Section 12). In this folder: programs of the blind readers in n055_S3_blind_code/ (certificate and verification for the theorem on R^4), n055_S3_recon2_code/, code_n055_S4thin_blind/, code_n055_H4_blind/; programs of the hostile auditors in code_n055_*_hostile/. Statements given to the blind readers: blind_statements_*.md, blind_level2_*.md (L7 and the lemmas H4-L4, L5, L6 are in blind_level2_H5.md and blind_level2_H4.md). In the reports a file EX/n055_X_blind_reconstruction.md is blind_reconstruction_X.md here.

*Names of folders in the texts (added 31 December 2026, 13:35 PT).* `targets/riesz-growth-integers`, `targets/riesz-growth-large-s` and `targets/riesz-growth-codim-one` were the working folders of the constructors. Their texts R, R2, R3 and H2 are in `../riesz-growth-all-radii`; R4 to R7, H3 to H5, S3 and `FINAL_all_s.md` are in this folder. Two working notes, `NOTE_H_to_S3.md` and `NOTE_H_to_S3_2.md`, are not stored. The first one is the count for s = 3 (in ℝ⁴ it is enough to exclude growth rates of 7/9 and more); the count is written out in `constructor_R7.md`. The second one is quoted for (8.1) in `constructor_S3.md`; a complete proof of (8.1) is in `audit_hostile_S3.md`, F1.

## Recorded

30 December 2026, 07:57 PT. Published in commit be0969b2f (07:49 PT). Entered: `problems.yaml` (N055, with the new target; one sentence at N045), `catalog/openness/B_riesz.md` (P104-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, dated notes in five papers and in six older audit records, the sheets N045 and N052. N055: **partial → solved** (answer yes), literature status STILL OPEN. Counts: 114 solved here (97 solved, 17 disproved), 41 partial, 82 solved in the literature, 0 open.
