Curated by Paata Ivanisvili

# STATUS — paper/mps-critical-length, version 2

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 2.1 (29 December 2026, 18:21 PT): notes on the later paper only. The notes were corrected at 19:49 PT, see the last section of `REVISIONS.md`.** Nazarov's question has a negative answer (`paper/mps-critical-length-counterexample`, sheet N138, disproved). Changed: the date line, the last two sentences of the abstract, one new paragraph at the end of Section 1.1, one new reference; old and new text in `REVISIONS.md`. No theorem, proof, constant or number of a statement changed. 23 pages. `main.tex` md5 `9bd96994b12d0364162ddb98fa97dd88`, `main.pdf` md5 `8205deb948d5b717e201bceeaae6e337` (changes with every build). Build: three runs of pdflatex; no errors, no undefined references, one vertical overfull box of 2.2 pt. The record below belongs to version 2; its remark that N138 stays partial is outdated.

- **Version 2**, 22 December 2026, 14:02 PT. **Pages:** 22, `amsart`.
- **Title:** "Biorthogonal functions and the McGehee–Pigno–Smith inequality for real frequencies" (unchanged).
- **Problem:** N138, which stays partial: the paper says in the abstract, in Sections 1.1 and 1.5 and in Section 10 that Nazarov's question is open in general. Targets: `targets/mps-critical-length` (version 1), `targets/mps-alternating-cosets` (the two new theorems, Theorems E and F of the sheet).
- **New in version 2:** Theorem 1.9 and Corollary 1.10 (chains of lattice runs in arbitrary cosets), Theorem 1.11 and Corollary 1.12 (residues modulo 1 in an arc of length less than ½), Section 9 with complete proofs, Section 10 with a new question. No theorem, proof or constant of version 1 has changed; Sections 2–8 are identical to those of version 1.
- **Version 1** (15 pages, final, 06:12 PT) stays in this folder: `main_v1.tex` ce163593cbfa70fa2cc21dce4a97a8a0, `main_v1.pdf` 6c2f2abd9ef6311d3d1f16b0289f5ea7. Its record, with the sources and checks of all statements of Sections 1–8, is `STATUS_v1.md`.
- Companion of `paper/mps-inequality` (quoted as [Iv]); version 5 of that paper quotes version 2 of this one.

| File | md5 |
|---|---|
| `main.tex` (1004 lines) | 7d7b6b0818406d4290131e315d7d9e68 |
| `main.pdf` (22 pages) | d42ad6c037f7423ea9beb059e58f23d3 |
| `REVISIONS.md` (all changes against version 1, sources of the new proofs, fixes) | 79f40e96b183ae3fe23a0e8f3c6b8662 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs outside the repository; no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build. The abstract has 1917 characters (limit 1920).

## Paper audits

| Report | md5 | Verdict | Read |
|---|---|---|---|
| `AUDIT_paper_v2_1.md` | 2cdfea0e412024a4256d04c4449f0126 | ACCEPT WITH FIXES: 0 fatal, 0 major, 7 minor (and 1 minor for version 5 of `paper/mps-inequality`) | all new and changed parts of draft 2 of version 2; by the author of the two blind reconstructions |
| `AUDIT_paper_v2_2.md` | a519f73d768aec1a6b4e018d4761638c | ACCEPT WITH FIXES: 0 fatal, 0 major, 4 minor (and 1 minor for version 5 of `paper/mps-inequality`) | the same; this reader is also the merger |
| `AUDIT_paper_1.md`, `AUDIT_paper_2.md` | cfa03f9cd0d9387c823f3f2896a4c453, 5566bce3be4edf60b566bd80acedbe83 | ACCEPT WITH FIXES (version 1; all fixes applied) | all of version 1 |

`AUDIT_paper_1.md` had the md5 69c41ade8110ce5230048da8600fff59 when version 1 was merged (06:12 PT). At 06:20 PT its author confirmed the final version 1 (Section 5) and added a proposal (Section 6, `code_audit1/optional_chains.diff`): the inequality for the dyadic chains of the old Question 9.2, with θ_i alternating between 0 and ½. This is a special case of Corollary 1.10. The proof there is a different one (weighted norms and an iteration); it has not been checked by anybody else and is not used.

Patches: `code_audit_v2_1/fixes.diff` 9b0ff848ad0482026256308f086f88a4, `code_audit_v2_2/fixes.diff` 67d00408f32eb0d07fce57a54c71898d, both against draft 2 (`main.tex` 5d9846e5246107d76584e208464498fb).

**Applied:** all 11 fixes; two pairs of them concern the same place. List in `REVISIONS.md`, "Fixes of the two readings".

**Deviations from the audits:** none in content. Wording only: Section 1.5 has the text of audit v2_1 (the proposal of audit v2_2 says the same with more words). In Remark 9.6 the two proposals are combined: the blocks are named (v2_2) and the sign is μ − λ = x + y + g (v2_1).

## The new statements and what covers them

"Two proofs" = `targets/mps-alternating-cosets`: hostile audit VALID and blind reconstruction VALID (level 1), with different proofs. The proofs in the paper are shorter than both; both readers of version 2 checked them line by line and found them complete and correct.

| Paper | Sheet N138 | Before the paper | In the paper |
|---|---|---|---|
| Theorem 1.9, Corollary 1.10 | Theorem E | two proofs | reduced to Proposition 9.2 |
| Theorem 1.11, Corollary 1.12 | Theorem F | two proofs | reduced to Proposition 9.7; constant c_3(1−2η)²/(1+Q) as on the sheet |
| Lemma 9.1 | — | the end of both proofs, in other forms | one lemma for both theorems, explicit constants |
| Proposition 9.2 (weights 1/λ, no density condition) | — | blind reconstruction only | complete proof; so it now has three readers |
| Lemmas 9.3, 9.4, Proposition 9.5 | — | same statements in the target, other proofs | new steps: junctions on the negative axis, L² bound by Parseval's identity on one coset |
| Proposition 9.7 (weights 1/λ) | text after Theorem F | blind reconstruction, sheet | the multiplier of the sheet, estimated only on [0,∞) and on ½+ℤ |
| Lemma 9.8 | quoted on the sheet | known (Kadec 1964) | with proof |
| Remark 9.6 | — | in part in version 1 | complete proof in the remark |
| Question 10.2 and the text after it | "What remains open" | — | informal where the text says so |

The multiplier in the proof of Theorem F on the sheet (bound (11) there) had one reader. The two readers of version 2 checked it too: correct.

**Not in the paper:** Section 7 of `targets/mps-alternating-cosets/audit_hostile_A2.md` (a lower L² bound on an interval implies the L¹ inequality on the same interval). It has one author and no audit.

## Other files

- `code/free_points.py`, `code/cleared_zones.py`: evidence for Remark 9.3 of version 1. That remark was a plan; Theorem 1.9 gives more, and version 2 does not contain it. The scripts are not mentioned in version 2.
- `code_check_v2/`: numerical tests of Section 9 by the writer; `code_audit_v2_1/`, `code_audit_v2_2/`: tests by the two readers. Evidence only.

## Bibliography

New entries: Lyubarskii–Seip (Crossref, doi 10.4171/rmi/224; abstract and introduction of the arXiv version read), Kadec (Math-Net.Ru; two papers that quote it), Young (place of the theorem taken from two papers that quote the book; the book was not opened). The paper contains a proof of Kadec's theorem. For the other entries see `STATUS_v1.md`.

**Present files (checked on 30 December 2026, 08:48 PT):** after the correction of the notes on 29 December 2026, 19:49 PT `main.tex` has the md5 b0e8cc95eb2751d3851d2f370c055c5e, and `main.pdf` has 23 pages; a new build of this text gives the same PDF text. The md5 values above are those of the text before that change.
