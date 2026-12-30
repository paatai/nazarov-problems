Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms-projective-2

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Four-arm saddles of random spherical harmonics and large nodal components, II". Version 1.1, 30 December 2026, 12:49 PT (audited draft: version 1.0, 30 December 2026, 11:06 PT). Problem N091 (Nazarov and Sodin 2010, Question 6.2), second round, Parts A, B, C; consequences for N088, N096 and N225. All four problems stay partial. The proofs use no computation.

| | |
|---|---|
| Pages | 24 (draft: 24), 25 references, `amsart` |
| `main.tex` | md5 `e12815b6d49afb935a696fe2a9380fb3` (draft: `29fcedcea6bd87a6be84d552b11f6be7`) |
| `main.pdf` | md5 `442aac42f5fd84e842a3949bba39b3a7` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `d5ffa89daa327d40310df83c0bdb0c61`; programs in `code_audit1/` (the same texts as in its appendix) |
| `AUDIT_paper_2.md` | md5 `bf733cb336db73e4d36ce6f1c55732a4`; programs in `code_audit2/` (in the report: `n091_AUDIT_paper_P2_2_code`) |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results, and where the proofs come from

| theorem | claim of the target | proof in the paper |
|---|---|---|
| 1.1(a), (b) (E N_R >= c n^2 R^(-7-delta), sphere and plane) | B2 | Section 9: the method of the blind reader (clusters, patterns, Euler's formula), in a form of the integrator with small spots and "touched spots"; antipodal domains for odd n in Section 9.5. The constructor's own proof, with the fixes F1 and F4 of the hostile auditor, is in the target |
| Corollary 1.2(a) | B2 | immediate |
| Corollary 1.2(b) (windows [R/n, R^7/n]) | remark of the hostile auditor | integrator; one line from Theorem 1.1(a) and the earlier paper |
| 1.3 (four arms, exponent 5+delta) | B1, also for odd degree | constructor's chain with the fixes F5 to F7; Lemma 6.1 has a new short proof by the integrator |
| 1.4 (c (log n)^(1/2) <= L_n <= n^(3/2+eps)) | A1, A2 | lower bound: constructor (credit to Keller, Mossel and Sen: F8); upper bound: blind reader |
| 1.5(a) (variance, sphere) | C1 | constructor's idea (Hoelder and high moments), in the framework of `nodal-four-arms`; the blind reader has a different proof |
| 1.5(b) (variance, plane) | remark of the hostile auditor | integrator; **derived again in both paper audits** (there was no separate check before) |
| 1.6 (consequences of the crossing hypothesis (X)) | C2 | (i) as in the blind report; (ii), (iii) constructor and blind reader |

Sources: `n091_R2_ABC_audit_version.md` (md5 9fbd7221...), errata (061b2359...), hostile audit `n091_R2_ABC_audit_hostile.md` (d4f5fb85...), blind reconstruction `n091_R2_ABC_blind_reconstruction.md` (a2c9349c..., 11:03 PT).

## Fixes (exact texts in `REVISIONS.md`)

| no. | place | what | source |
|---|---|---|---|
| 1 | Section 1.1 | Question 6.2 of Nazarov and Sodin is quoted word for word | audit 2, 5 |
| 2 | Section 1.2, after Theorem 1.4 | no reference to readers of the project | audit 1, 7 |
| 3 | Section 1.3, before (1.1) | "for large n" (for n = 1, 2 the variance is 0) | audit 2, 6 |
| 4 | Section 1.3, after (1.1) | "for n >= n_0(eps)" | audit 2, 6 |
| 5 | Section 1.5, Sign changes and noise | credit: what Rivera and what Muirhead, Rivera and Vanneuville proved | audit 1, optional 2; audit 2, optional 2 |
| 6 | Section 3.2, before (3.1) | exact citation of [LNC, Lemma 2.2(b)] | audit 1, 5; audit 2, 10 (text of audit 2) |
| 7 | Section 3.2, after (3.1) | the variance bound is in the proof of [LNC, Lemma 2.2(d)] | audit 1, 5; audit 2, 10 (text of audit 2) |
| 8 | Section 6.2, before Lemma 6.1 | the older estimate is meant for each term of the sum | audit 1, 8 |
| 9 | Lemma 6.1(b) | hypothesis n >= 10R_1 in place of n >= R_1 | audit 1, 1; audit 2, 1 (text of audit 2) |
| 10 | Lemma 6.2 | radius 10R_1 in place of 100R_1 | audit 1, 1; audit 2, 2 (same text) |
| 11 | Lemma 7.1, proof of (a), three places | points p_j in place of e_j (e_0 is a number a few lines later) | audit 2, 8 |
| 12 | Lemma 7.1, proof of (b) | the exceptional event is smaller than every power of R | audit 1, 2; audit 2, 3 (text of audit 2) |
| 13 | Lemma 8.1 with its proof (5 places); proof of Theorem 1.3 | discs about x != q differ in the two spaces: rho + 1 in place of rho | audit 1, 3; audit 2, 4 (version of audit 1) |
| 14 | Remark 8.2(b) | no reference to internal records | audit 1, 7 |
| 15 | Section 9.1, definition of the clusters | the discs of the construction are closed | audit 1, 6 |
| 16 | Lemma 9.2, proof | equality on the closure, not in a neighbourhood | audit 2, 9; audit 1, optional 5 (text of audit 2) |
| 17 | Section 9.3, after (9.3) | exponent of R at most 7 in place of 5 | audit 1, 4; audit 2, 7 (text of audit 2) |
| 18 | Remark 9.10 | no reference to internal records | audit 1, 7 |

No theorem, proposition or corollary changed, and no number of a statement or equation. Three lemmas have a slightly different form: 6.1(b), 6.2 (ranges) and 8.1 (rho + 1).

*Two texts for one place.* No. 9: both conditions (n >= 20R_1 and n >= 10R_1) are right; the weaker one was taken. Nos. 6, 7, 12, 16, 17: the text of audit 2 (clearer). No. 13: the version of audit 1, because it uses Proposition 7.5 as it is stated; audit 2 keeps rho in Lemma 8.1 and refers to the proof of Lemma 7.3, which is also correct. No fix was rejected.
*Optional items.* Applied: no. 5, which both reports propose; the merger compared the sentence with both sources. Not applied, because only one report has them or because they are no fixes: audit 1, 1 (explicit T_0(R) in Theorem 1.1(b)), 3, 4; audit 2, 1, 3, 4, 5, 6.

## What was read by whom

Both auditors checked all proofs line by line, among them the ten points that the draft listed (Sections 9.4 to 9.6 and the noise level; Lemma 9.1; Lemma 6.1; Lemma 6.2; Lemma 7.3 and Proposition 7.5; Lemma 3.1 and (3.9); Proposition 4.1; Lemma 5.1 and Section 5.2; order of the constants; credits and openness). The parts that only the integrator had read before (Theorem 1.5(b) with Section 5.2, Lemma 6.1, Section 9 in its present form, Corollary 1.2(b)) were derived again by both. No error was found in a theorem.
*Quoted:* `nodal-four-arms` (version 1.1), `nodal-four-arms-projective` (2.1), `nodal-domains-bounded` (1.1), `nodal-lines-topology-transport` (1.1; its Lemma 3.1 and Theorem 1.6 have not changed), `large-nodal-components-lower`, `nodal-count-variance-upper`, all final. The auditors compared the quotations with these papers and did not audit them again.
*Not opened by either auditor:* [AT07], [AW09], [BS07], [Cha14], [Fre97], [Jan97], [KKL88], [RY97], [SW01], [Tal94]. (The list in audit 1 is too short: its author did not open [BS07], [SW01], [NS20], [BMM20], [BMM22], [KST23] either; audit 2 opened the last four, not completely.)
*Opened by the merger:* [RY97] (Numdam). Its Section 6, Theorem D, together with Theorem 2.1.3 and Proposition 2.1.5 (real segment in place of the inner disc), is what the proof of Lemma 6.2 needs: if the factors exp(i z_(j,1)) are put into the coefficients, the Taylor coefficients of the family are polynomials in the parameters with the growth that is required there.
*Quoted by:* `nodal-lines-topology-transport` (Theorems 1.1 and 1.3 of this paper); both are unchanged, so nothing has to be adapted there.
