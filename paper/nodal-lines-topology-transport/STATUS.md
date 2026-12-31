Curated by Paata Ivanisvili

# STATUS of paper/nodal-lines-topology-transport

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Large nodal lines and saddles with four long arms: topology and mass transport". Version 1.1, 30 December 2026, 12:07 PT (audited draft: version 1.0, 30 December 2026, 10:29 PT). Problem N091 (Nazarov and Sodin 2010, Question 6.2), second round, Parts D, D', E, F, G, items (13) and (16) of the sheet; also relevant for N093. N091 stays partial. The proofs use no computation.

| | |
|---|---|
| Pages | 18 (draft: 18), 25 references (24), `amsart` |
| `main.tex` | md5 `0895baa70800bebac455357dfbc603c0` (draft: `fdd6c982f7b9a8cad367ef88ef68e3bb`) |
| `main.pdf` | md5 `ef34cfb2ad48257f24c235798e6554fc` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `86a43dbf89105aae7fa004faef694c9a`; programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `94b022d8c296db023b37f7a2416b67eb`; programs in `code_audit2/` |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results, and where the proofs come from

| theorem | claim of the target | proof in the paper |
|---|---|---|
| 1.1, 1.3 | D, D' | constructor; details of the nesting argument from the blind reader |
| Corollary 1.2 (conditional) | D.1 | constructor; the case of the sphere in the complete form of the hostile auditor |
| 1.4, Corollary 1.5 | G, G.1 | blind reader (it gives the divergence of the integral, a little more than the claim) |
| 1.6 | E | constructor, with the numbers checked by the hostile auditor |
| 1.7 | F | constructor; n >= 11 and the proof of Lemma 5.1 by stabilizers from the hostile auditor |
| 1.8(a) | F.1 | constructor |
| 1.8(b) | F.2, odd n | blind reader; it does not use Part B. Lemma 6.2 has a shorter proof by the integrator |
| Corollary 1.9 | – | follows from 1.8(b) and from the companion paper `nodal-four-arms-projective` |

Sources: `n091_R2_DE_audit_version.md` (md5 c8efdc10...), `n091_R2_F_audit_version.md` (a57c6baf...), `n091_R2_G_audit_version.md` (b0260053...); hostile audit `n091_R2_DEFG_audit_hostile.md` (77ae9fb6...), blind reconstruction `n091_R2_DEFG_blind_reconstruction.md` (6864a8cc...).

## Fixes (exact texts in `REVISIONS.md`)

| no. | place | source |
|---|---|---|
| 1 | abstract | audit 1, C2; audit 2, 4 |
| 2 | abstract | audit 1, C2; audit 2, 4 |
| 3 | abstract | audit 1, C2; audit 2, 4 |
| 4 | Section 1.1 | audit 1, C3; audit 2, 2 |
| 5 | Section 1.3 | audit 1, C5; audit 2, 3 |
| 6 | Section 1.4, after (1.2) | audit 1, C3; audit 2, 2 |
| 7 | Section 1.4, after (1.3) | audit 1, C4 |
| 8 | Section 1.4, after Theorem 1.8 | audit 2, 2 |
| 9 | Section 1.4, after Corollary 1.9 | audit 1, O1; audit 2, 2 |
| 10 | Section 1.5, Merging of clusters | audit 2, 1 (the graphs in the source are quasi-transitive) |
| 11 | Section 1.5, Fields with fast decay | merger, consequence of audit 2, 2 |
| 12 | Remark 3.5 | audit 1, O2 (confirmed in audit 2) |
| 13 | Section 4.3, first line (proof of Lemma 4.6) | audit 1, C1 |
| 14 | proof of Lemma 5.2 | audit 2, optional a (also checked in audit 1) |
| 15 | heading of Section 5.3 | merger, layout (no lone heading at the end of a page) |
| 16 | (6.2) | audit 2, 5 |
| 17 | proof of Lemma 6.4, Step 1 | audit 2, 5 |
| 18 | references (new entry) | audit 1, C3; audit 2, 2 |

*One gap in a proof was closed:* in Section 4.3 the parameter theta was only bounded by (beta-5)/4; for theta > 12 part (i) of the proof of Lemma 4.6 failed (audit 1, C1). *Credit corrected:* the argument of Häggström, Peres and Schonmann is about infinite clusters; the merger opened their Section 7 and confirmed audit 2.
*Not applied:* optional item O3 of audit 1 (a sentence on the known upper bound for four arms); it is in the companion papers.

## What was read by whom

The eight points that the draft listed for the auditors were all checked by both auditors; the proofs among them (Section 6.3 with Lemma 6.4, Lemma 6.2, Lemmas 5.1 and 5.2, Lemmas 3.3 and 3.4, Lemma 4.6) were derived again. No error was found in a statement.
*Quoted:* `nodal-four-arms-projective` (version 2.1), `nodal-domains-bounded` (version 1.1), both final; [MRV23, Theorem 1.3]. **The companion paper `nodal-four-arms-projective-2` (Theorems 1.1 and 1.3) is quoted only for what is known and in the remark after Corollary 1.9; it was still a draft at the time of this version. If its numbers or statements change, the places 4, 6, 8, 9, 11 and 18 of the list of fixes have to be adapted.** (Added on 31 December 2026: it is final since 30 December, version 1.1; its theorems have the same numbers and the same text as in the draft. Nothing has to be adapted.)
*Not opened by either auditor:* [Rus78] (his Proposition 1 is quoted in the same form in arXiv:1510.03943; the hostile auditor of the target read the paper), [Ale96], [AT07], [AW09], [BLPS99], [BS07], [Gra73], [Gut09], [Hag97], [MN17], [Sma59], [SW01].

*Not in the paper:* an unchecked remark of the hostile auditor that alternative (b) of Corollary 1.5 holds without a condition (his Section 4.2, "Proposition G*").
