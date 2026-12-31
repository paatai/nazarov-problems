Curated by Paata Ivanisvili

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Section 1.5, item 3, called the conjecture open for definable sets in structures that are not polynomially bounded. It is proved for all bounded definable sets with interior points, with a constant that depends only on n (`paper/lebesgue-definable-sparse-lines`, Theorem 1.2; sheet N223). Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 15 pages. `main.tex` md5 `812169d8697643ba4e1317f78bed6011` (before: `d1c525d4a7f8123fd0a451d06b4d30b6`), `main.pdf` md5 `7a81788eff89dcad5e92d26fd3e034c5` (before: `c8ef0e936339d03a1b058dd48bcd2a92`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**28 December 2026, 13:18 PT: note on a formal proof, one reference.** Section 1.4 called the inverse theorem of Alsalem (arXiv:2612.03970, Theorem 3.15) a statement that is not checked. There is a formal proof in Lean (S. Eberhard, 9 December 2026, DOI 10.5281/zenodo.25019977), which was compiled on 28 December 2026; the sentence says so now. No theorem, proof or number of a statement changed; not read by the paper auditors. Old and new text: `REVISIONS.md`, last section. `main.tex` md5 d1c525d4a7f8123fd0a451d06b4d30b6, `main.pdf` md5 c8ef0e936339d03a1b058dd48bcd2a92 (before: aef668ea44178bb08130169a552b0d4e, d8394b61ccb71d93150d673d66b7ba8d), 15 pages.

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Section 1.5, item 1 (exponentially thin cusps); one reference. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 aef668ea44178bb08130169a552b0d4e, `main.pdf` md5 d8394b61ccb71d93150d673d66b7ba8d, 15 pages (other md5 sums in this file are older).

# STATUS — paper/lattice-lebesgue, version 4

**Dated note, 30 December 2026, 00:29 PT** (only here; `main.tex` is unchanged). Section 1.5, item 3, says that definable sets in structures that are not polynomially bounded are open. This is settled, with a constant that depends only on n; see the companion paper `lebesgue-definable-sparse-lines` (final since 30 December 2026), Theorem 1.2. The question of a constant c(n) in place of c(W) has the answer yes for definable sets.

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** Lebesgue constants of dilates of non-convex sets and a conjecture of Nazarov. 15 pages, 21 references, `amsart`. Merged 22 December 2026, 05:29 PT.
- **Problem:** N223 (Liflyand, Online J. Anal. Comb. 1 (2006), Section 4.2, p. 38; conjecture of F. Nazarov). Partial: the conjecture is proved for large classes of sets; for general bounded sets with a ball it stays open, and the paper says so.
- **Version 4 replaces version 3.2** (40 pages) as the paper on N223. It is a new text around the results of `targets/quasiperiodic-halos` (Theorems A–G and L), with complete proofs, in every dimension. Version 3.2 (final, passed two paper audits as version 3) is kept unchanged in `version_3_2/` (`main.tex`, `main.pdf`, `STATUS.md`); Section 1.6 of the new paper lists its results that are not repeated.
- `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, the two files `*_v3.md` and the folders `code_audit1`, `code_audit2`, `code_audit1_v3`, `code_audit2_v3` belong to versions 1 to 3, as do all files in `code/` except `check_v4.*`.

| File | md5 |
|---|---|
| `main.tex` (645 lines) | `32b089b1e34c60664fe60f42e669b830` |
| `main.pdf` (15 pages) | `31f0258dfb90bdc5181711bc9cba155d` |
| `AUDIT_paper_1_v4.md` (ACCEPT WITH FIXES; 0 FATAL, 1 MAJOR, 13 MINOR) | `6dfabb3f5092c72bf35e6a88b1b4cbfe` |
| `AUDIT_paper_2_v4.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 10 MINOR) | `42f61541ea557c28a1c7e718859dfedf` |
| `code_audit1_v4/fixes.diff`, `code_audit2_v4/fixes.diff` | `99a12a5d3e4650680236ccd4f9280eb7`, `6914d6f72e29b52aeee0b98f21e70465` |
| audited draft 1, `main.tex` | `5a6855e9db6bddc210e50eb44a061dbd` |
| `version_3_2/main.tex`, `version_3_2/main.pdf` | `d1c20e21d30a21b896d3733713d6f835`, `2933de5d92fc94ca5a2d5a0b219cf31b` |
| `code/check_v4.py`, output `code/check_v4.txt` | `7e9fc869f39ff7b0307e3685a062b956`, `ba47cc73c611952753d90d1be74fbb86` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The new PDF was read once from the beginning to the end, and its pages were looked at as images.

## Paper audits and merge

Both audits: all statements are correct as printed, and all proofs are complete. The merge changed no theorem, no constant and no number of a statement. Inside of numbered statements only words were added in Corollary 1.3(2) (definition of a Hölder domain) and in Remark 4.4 (c or α is fixed too). The list of all changes is in `REVISIONS.md`, first section.

**MAJOR 1 of audit 1 (credit), applied in full.** Travaglini (Colloq. Math. 65 (1993), p. 110) stated the bound for planar sets that agree with an angle near one point. This is now said in the abstract, after Theorem 1.4 together with its example, and in a paragraph of its own in Section 1.4. The page was compared again for the merge.

Deviations from the audits (all fixes are applied; at these places the text differs from the patches):
1. The credit to Travaglini in the abstract and after Theorem 1.4 is explicit. The patch of audit 1 has the paragraph in Section 1.4 and a reference to it.
2. [Li, Lemma 4.2] is cited for the localization by windows only, not for the restriction to cosets.
3. For superlevel sets of functions of class Cⁿ, [Li, Theorem 4.2] is cited in addition to [Li, Theorem 1.3], because Theorem 1.3 speaks of a domain, and a superlevel set need not be connected.
4. Section 1.5(3): the sets in Corollary 7.8(c) of version 3 are the closure of their interior. Both patches leave this out.
5. Section 1.6 now gives the *main* results of version 3 that are not contained in version 4. The explicit constants for points on few hyperplanes (Theorem 1.8 and Corollary 1.9 of version 3) are added to the list. Not listed there: the relaxation to functions with values in [0,1] (Proposition 10.2 of version 3), the remark on a thin frame (Remark 11.19) and the numerical experiments.

Not applied, because the audits call them optional:
- `code_audit1_v4/optional_after_fixes.diff` (a) and `code_audit2_v4/optional_plane.diff`: in the plane, Theorem 1.7(2) holds for every o-minimal expansion of the real field. The two proofs were found independently. The one of audit 1 was checked line by line by auditor 2 and is correct; the one of audit 2 has had no second check. The statement can be added if wanted.
- `code_audit1_v4/optional_after_fixes.diff` (b): one remark (Proposition 10.2 of version 3).

## Sources of the proofs

| File | md5 |
|---|---|
| `targets/quasiperiodic-halos/constructor_B.md` (= CB) | `728a1c82ab97eb65684ccd790780d320` |
| `targets/quasiperiodic-halos/audit_hostile_C.md` (all statements VALID, no fix in a proof) | `8a9e67722f641f2666aec24ddd60fb16` |
| `targets/quasiperiodic-halos/blind_reconstruction_C.md` (= BC; all VALID, own proofs) | `b74f2fdc8276bfd36636b749b9326dbd` |
| `targets/quasiperiodic-halos/lead_level_sets.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` (= BB; Theorem L) | `a93b0c95fa08109b9019b1dd3ff103a6`, `2fca1e19cbf4d4d2ce243c60931c4795`, `fbc5d194048e43224f8e9851861b1df4` |
| `targets/quasiperiodic-halos/AUDIT.md` | `93a5483e98d3370ea98345a963771fab` |
| version 3.2 of this paper, Section 3 (lattice form, descent) | see above |
| sheet N223, `problem.tex` | `03e1d330523fa5d00eb62b9a13cf121b` when draft 1 was written; the later changes concern the links to the paper, credits and the description of known and open cases, no proof |

## Statements and how they were checked

"Both" = hostile audit C and blind reconstruction C of `targets/quasiperiodic-halos` (for Theorem 1.9: audit B and blind reconstruction B). "v3" = both checks of `targets/lattice-lebesgue` and two paper audits of version 3. In addition both paper audits of version 4 checked all rows except the last one line by line; the two remarks in the last row were added in the merge.

| In the paper | Source | Checks |
|---|---|---|
| Theorem 1.2, Corollary 1.3 | CB, Theorem A, Examples 1–4 | both |
| Theorem 1.4 | CB, Theorem B | both |
| Theorem 1.5, Corollary 1.6 | CB, Theorem C, Corollary G | both |
| Theorem 1.7 | CB, Theorem D; proof of (2) from BC, Section 5 | both |
| Theorem 1.8 | CB, Theorem E | both |
| Theorem 1.9 | BB, Theorem L⁺; proof as in CB, end of Section 11, and on the sheet | both |
| Theorem 1.10 | CB, Theorem F | both |
| Theorem 1.11 | version 3, Theorem 1.2, Corollary 1.3 | v3 |
| Theorem 3.1 (criterion) | CB, Theorem 1 | both proofs use a criterion of this kind; this form: hostile audit; BC has another form (Proposition 1) |
| Lemma 2.2 | CB, (1.1); BB, Lemma 1; part (2) is new in this form | (1) both; (2) both paper audits |
| Lemmas 2.3, 2.4 | CB, (1.2), (1.3) | both, standard |
| Lemma 4.1 | CB, Lemma 2(i); BC, Lemma 3 | both |
| Lemma 4.2 | BC, Lemma 2 (Fubini instead of the tubes of CB) | blind proof; the statement in the form of Lemma 4.3(2): both |
| Lemma 4.3 | CB, Lemma 2 | both |
| Lemmas 6.1, 6.2 | BC, Lemmas 6, 7 | blind proof; Lemma 6.1 also CB, Lemma 3 |
| Proposition 9.1 | CB, Section 10, item 1 ("near every vertex …"); formulation and elementary proof of the paper | both paper audits: proof complete and correct |
| Remark 3.2 (cusp) | version 3, Section 8 (heuristic); computation of the paper | both paper audits |
| Remark 4.4 (W may depend on N) | CB, end of Section 4 | hostile audit C, both paper audits |
| Remark after the proof of Theorem 1.5 (general form); remark after Theorem 1.9 (F of class Cⁿ) | paper audit 1 | checked for the merge |

## Left out

- The proofs of BC for Theorems 1.4 and 1.10 (rational direction, rational point near θ) and the form of the criterion with orthogonal projections.
- The lattice form of Theorem 1.2 and the general statement about counterexamples in CB, Section 10 (one check only).
- The bound for the measure of the levels that are bad at some scale (BB, 6.2(3); one check only).
- All results of version 3 for the plane that are not contained in the new theorems (listed in Section 1.6), and the numerical experiments.

## Bibliography

21 entries, all cited. Two were added in the merge: [BK] (John domains; proposed by audit 2) and [KL] (Hardy's inequality for sets with nonnegative coordinates; proposed by audit 1).

- Compared with the texts: [Li] (Sections 1.2, 4.2, 4.3, 6.1), [Tr] (pp. 103–110), [NP] (§0, author's file), [DEKL] ((1.10)), [Ha] (Theorems 1.1–1.3), [Leb] (Corollaries 1, 2, 4), [Bai] (p. 895), [AD] (Sections 1.2, 1.3), [KL] (Theorem 4.2), [BK] (Section 1), [Als] (Theorem 3.15), [Pe] (introduction).
- Not opened: [KN] (cited for the inequality of Erdős and Turán, Chapter 2, Theorem 2.5), [vdD] (Chapters 3 and 4, standard facts), [DM], [Yu], [Be], [Po], [LRZ], [MPS], [Ko] (standard, or cited after [Li] and [Tr]).
- arXiv:2612.03970 is marked as an unrefereed preprint.
