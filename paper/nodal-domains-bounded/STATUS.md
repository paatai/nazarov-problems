Curated by Paata Ivanisvili

# STATUS — paper/nodal-domains-bounded

Status: FINAL, version 1.1 (version 1: two independent paper audits, ACCEPT WITH FIXES, all fixes applied; version 1.1, 29 December 2026, 22:13 PT: five changes in quotations and references, no statement and no proof changed, see `REVISIONS.md`)

**Version 1.1, dated note (13:13 PT, 30 December 2026): a credit is added; the paper stays FINAL.** In the passage on the credit of the theorem of Köhler-Schindler and Tassion there is a dated note and one reference (Stepanov 1988). No theorem, proof or number of a statement changed. The new sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `1a1bb6268e84dbabbebb91b5b4d98953` (before: `4eeb0c9f9af184e71c72cea18b838536`), `main.pdf` md5 `298247872a70610f3ebc976fdcb0fe72` (changes with every build), 26 pages.

- Title: "On the boundedness of nodal domains of planar Gaussian fields". 25 pages, 32 references, `amsart`. Version 1.1, 29 December 2026, 22:13 PT (version 1: 22 December 2026, 04:35 PT, 30 references).
- Problem N093 (Nazarov–Sodin 2016, Section 1.1.3), partial. Targets: `nodal-slit-plane`, `nodal-half-plane`, `nodal-domain-bounded`; Appendix A: planar case of `nodal-large-components` (N091).
- **The random plane wave in the whole plane stays open.** The abstract, Section 1.1 and Section 1.6 say so.
- Paper audits: `AUDIT_paper_1.md` (final version of 04:26 PT, md5 4023ca99973eea8aecd3291e41e19e52): fatal 0, major 1 (credit), minor 6. `AUDIT_paper_2.md` (md5 63157f3c232757322920522e9d16727a): fatal 0, major 0, minor 10. Both read draft 1 (24 pages, `main.tex` md5 a59ece1e22700a293384a9b4089f7f00) line by line and found all proofs complete and correct.
- **Version 1.1.** The quotation of Alexander's Theorem 3.4 (Ann. Probab. 24 (1996)) now contains the condition that is missing there, the invariance under the reflections in two orthogonal axes, and the reason: his Theorem 2.2, from which he derives it, is false as printed. The new paper `paper/nodal-domains-infinite-volume` (Section 8) gives the counterexample. The point was found in the hostile audit of `targets/nodal-domain-volume-literal` and confirmed with the text of the journal by both paper audits of the new paper. Audit 1 of the new paper also read the draft of the five changes (md5 9a2af15d5f1b4d989304ac23441bd12c): correct; the diff contains nothing else; no proof here uses Theorem 2.2 or 3.4 of Alexander. The longer text of change 2 was written in the merge of these audits.
- Changes against draft 1, with old and new text: `REVISIONS.md`. In short: credits (Köhler-Schindler–Tassion, Beliaev–Muirhead–Wigman, Vernotte, Klausen–Kravitz Corollary 1.3, Alexander Example 1.1, equal variances in Muirhead's Theorem 1.8), scope of two sentences of the abstract, one line each in the proofs of Lemma 6.1 and of Theorem 4, notation in Remark 7.2, three bibliographic data.

| File | md5 |
|---|---|
| `main.tex` (1036 lines) | 4eeb0c9f9af184e71c72cea18b838536 (version 1: c6df25ab8d8cb91b9a7a5e55bbca34ff) |
| `main.pdf` (25 pages) | ad22641534d80afab99c5a31a557f165 (version 1: ebd4b21d669a532ea09619e4a5cc933f) |

Build of version 1.1: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull lines; page 1 is 1.1 pt too high (not visible). Pages 1 and 2 (changes 1 and 2) and the text of change 3 were read again in the PDF. Version 1 was read once from the beginning to the end after its merge.

## Deviations from the audits

1. Köhler-Schindler–Tassion (A1-M1): the text says that their Theorem 1 is stated for percolation processes on ℤ² and that they note the extension to level lines of random fields. Audit 1 had "for all processes".
2. Klausen–Kravitz, Corollary 1.3 (A2-m7): the hypothesis "ergodic" was added; it is in the source.
3. Remark 3.8 (A1-m5): shorter text with the same content. The corners of the boundary are rounded off in both examples, because the boundary in Alexander's example is not smooth.
4. Vernotte (A2-m8): the order of the quantifiers in his Theorem 1.13 is given (for every δ, probability at least 1−δ, length at least c_δR^s).
5. "Box-crossing without positive association": the two audits had different texts for the same paragraph; the merged text contains the facts of both.
6. **One credit more than requested:** Bollobás–Riordan, Lemma 3.1, an inequality of the same form as Theorem 7 for product measures. It comes from the hostile audit of `targets/nodal-whole-plane` (F14), not from the paper audits. The lemma was read in arXiv:1001.4674v2; the number may differ in the printed version. **The two sentences on it were not read by the paper auditors.**

## Sources

| Short name | File | md5 |
|---|---|---|
| C1 | `nodal-slit-plane/constructor_A.md` | 0fa001a1df591e77ba3fd9c0ffae3a2c |
| B1 | `nodal-slit-plane/blind_reconstruction_A.md` | c3bc48b105abbdce2144a6fa50de5faa |
| H1 | `nodal-slit-plane/audit_hostile_A.md` | 15bfc1c8d7a299d45b458715603aaa6f |
|  | `nodal-slit-plane/AUDIT.md` | 7894bb978b4ae90087d0fc7e8330ec8b (with the dated update of 22 December 2026, 23:18 PT: 1af92a3a93c9d988d1c4030ec79b8b6e) |
| S1 | `nodal-slit-plane/supplement_finitely_many.md` | 12356d5a71fb8c5ff8d7b02d24b0bf19 |
| C2 | `nodal-half-plane/constructor_A.md` | ac30a5b4e99368f3a68d65c5278fc1b3 |
| B2 | `nodal-half-plane/blind_reconstruction_A.md` | dad41587549ad712074b70a6ac459ad1 |
| H2 | `nodal-half-plane/audit_hostile_A.md` | 4acd4af37e4018dc2498b96529eb4e04 |
|  | `nodal-half-plane/AUDIT.md` | 694badeb32efce72c94c69cc9fd16097 |
| C3 | `nodal-domain-bounded/constructor_A.md` | 094a4ff1b86733d638209f90c40f34c5 |
| B3 | `nodal-domain-bounded/blind_reconstruction_A.md` | b85323c874bee590d84a86a77daabbaa |
| H3 | `nodal-domain-bounded/audit_hostile_A.md` | 5e2ce518c1ce609d19fc325dcc65c7d4 |
|  | `nodal-domain-bounded/AUDIT.md` | 35e3f31864df9c07a01c97f8f5a33e38 |
| C4 | `nodal-large-components/constructor_A.md` | 6fba941d597d2fa3b827698840f44862 |
| B4 | `nodal-large-components/blind_reconstruction_A.md` | b107b82315c31ee4194760a8a8ca033c |
|  | `nodal-large-components/AUDIT.md` | 80791704477a82dc9b306eee09a12060 |
| N093 | `problems/N093…/problem.tex` | f010f18284e1919d080db8f616cd3c20 |

## Map: statements, sources, checks

Third column: checks before the paper audits. All statements were checked again line by line in both paper audits.

| Paper | Source | Checked by |
|---|---|---|
| Theorem 1, case (i) | C1 Theorems 1, 2; proof along B1 Sections 2–7 and N093 Section 3.1 | hostile audit and blind reconstruction ("both") |
| Theorem 1, case (ii) | B1 Section 5 (Theorem A) | reconstruction and a second reader |
| Lemmas 3.1–3.5 | B1 Sections 2–5; Alexander 1996, Lemma 2.6 | both |
| Remark 3.6 (finitely many unbounded components) | S1 | one reader; now both paper audits: complete and correct |
| Remark 3.7 (closed sets) | C1, erratum 3; short argument written for this paper | proposed by the auditor; now both paper audits: complete and correct |
| Remark 3.8 (spanning trees) | C1 Section 8, B1 Section 9, H1; audit 1, m5 | both |
| Corollary 2 | C1 Section 7; proof of B1 Section 8 | both |
| Remark 4.1 (sphere without a cut) | H1; proof written for this paper | statement in the audit; now both paper audits: complete and correct |
| Theorem 3 | C2 Section 5, with Lemma 5.1 (parity) instead of the separation lemma | both, with different proofs |
| Theorem 8, Appendix A | C4 Theorem 2; proof of B4 Sections 0–7 (plane, level 0) | both, with different proofs |
| Theorem 7 | B3 (exponent c₂/c₁); short proof of N093, Section 3.2 | reconstruction and a second reader |
| Lemma 6.1 | C3 Section 8, B3; new short proof | both; the new proof now by both paper audits (A2-m2 adds the last line) |
| Remark 6.2 | H3 (circles of radius 1 and 3), B3 Section 7.3 (b) | each part by one, read by the other |
| Theorem 4 | C3 Sections 4, 5; the cutting of arcs from B3 | both |
| Corollary 5, Remark 7.2 | C3 Section 6; H3 | both; Remark 7.2: audit |
| Theorem 6, Remark 8.7 | C3 Section 7 with Theorem 7 in place of its Lemma 4; C3, erratum 8 | both, with different proofs |

## Not in the paper

- `targets/nodal-domain-tail` (exact tail exponents for additive fields with equal variances; lower bounds for the tail) and `targets/nodal-whole-plane` (criteria for the whole plane). When this version was made, neither was recorded on the sheet N093, so the paper does not mention them. A section on the first one is prepared (about nine pages); it would be a new version with new paper audits.
- **Optional theorem of audit 1** (its Section 6, `code_audit1/optional_1.diff`, md5 d21defbf9640ee0d493f86a63513d99e): box-crossing at all scales and boundedness for fields with (1.1), six moments, no atoms and the symmetries of the square, without decay and without a density near 0; method of Köhler-Schindler and Tassion with Theorem 7. There is one proof and no second check, so it is not used. If it is confirmed, it would replace Lemmas 8.1–8.6 in a new version.
- The theorem of `nodal-half-plane` for finitely many unbounded domains (contained in Remark 3.6), simulations, the isotropic example of H1, Section 6.

## Bibliography

30 entries, all cited; data compared with the DOI registry or the arXiv pages on 22 December 2026. Not opened: Pitt, Borell, Burton–Keane (abstract), Rivera 2021 (quoted through Duminil-Copin et al.), and the books of Azaïs–Wschebor (contents), Grimmett (page 289 is quoted through Klausen–Kravitz) and Janson.
