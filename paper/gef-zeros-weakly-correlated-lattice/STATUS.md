Curated by Paata Ivanisvili

## Revision 2 (19:35 PT, 22 December 2026): the credit for the tail also in the abstract; the paper stays FINAL

The abstract and the sentence after the theorem in Section 1.2 now say that the tail Ce^(−cR⁴) was first obtained by Z. He (2026). In Section 1.5, item (3), "a function of 𝒵 alone" is made precise: a translation-equivariant function of 𝒵 alone.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors.
`main.tex` md5 `474bf9e1d67bd344625d0704d07e4c4b`, `main.pdf` md5 `534c54bf255edf019ef45ceaf11f408a`, 17 pages.
The text before (commit 807d3bcb): `main.tex` md5 `79b7248be74196973689e1322882e1d5`, `main.pdf` md5 `0f0a926c61de27fc75bb5dfb75ef814f`. The record of that text follows.

# STATUS: paper/gef-zeros-weakly-correlated-lattice

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied); revision 1 of 22 December 2026 changes credits only

## Revision 1 (02:09 PT, 22 December 2026): credit for the tail; the paper stays FINAL

The first construction of invariant matchings with the tail e^(-cR^4), for the zeros and for the Ginibre process, is Theorem 1.1 of Z. He, *Signed flux and invariant matchings at the scale of holes*
(unrefereed manuscript, version 1.0, 15 December 2026, DOI 10.5281/zenodo.25225186). Two readers checked its proof independently, in a copy that lacks about one page of standard estimates, which they
supplied (`catalog/recheck/sweep3_A.md`, Section 1.1; `catalog/recheck/deep_check_N063_B.md`). So the paper does not call it a claim any more. Three changes:

1. Section 1.3, "Matchings and transportations": "were also claimed in an unrefereed manuscript of December 2026 [He26], which was removed from its repository" is replaced by "were first constructed by He
   [He26, Theorem 1.1], in an unrefereed manuscript of 15 December 2026" and two sentences on the removed record and on the check of the proof; "Our proof is independent of it" is replaced by "The
   construction in the present paper was found later and is different".
2. Section 1.5 (6), Ginibre process: "as claimed in [He26]. Our proof is in a separate report" is replaced by "first constructed in [He26, Theorem 1.1]. A different proof, found later, is in a separate report".
3. Reference [He26]: version number and date of the removal added.

Title, theorems and proofs are unchanged. The paper auditors have not read the new sentences. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no
warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version of 21 December 2026

Final version of 21 December 2026, 18:09 PT. The results have passed the hostile audit and the blind reconstruction of the source report and are recorded on the sheets N073 and N063.

- Title: *Zeros of the Gaussian entire function as a weakly correlated perturbation of the lattice*. 17 pages, `amsart`, 14 references.
- Target: `targets/weakly-correlated-lattice` (problem N073; parts (i) and (ii) of problem N063).

| file | md5 |
|---|---|
| `main.tex` (750 lines), revision 1 | 79b7248be74196973689e1322882e1d5 |
| `main.pdf` (17 pages), revision 1 | 0f0a926c61de27fc75bb5dfb75ef814f |
| `main.tex`, version of 21 December | 3b36438fe9f7e3f5161bf69f8857dd01 |
| `main.pdf`, version of 21 December | e34201f219f5c648e32c1df9a3171bca |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes;
auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. No git write command was run. The paper relies on no computation, so there is no
`code/` folder.

## Paper audits

| file | verdict | md5 (last version) |
|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 8 minor) | 2680494b674e1d9a978f176a14251376 |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 13 minor) | 03c21c68ba7fe276426a2c7945937f5b |

Both audits refer to the version of 17:36 PT (`main.tex` 9cc2e6c339c567c51acb6da8c30b0b6f). Applied: M1-M8 of audit 1 and m1-m13 of audit 2. No theorem, constant or step of a proof was changed. In short:

- Statements in the abstract and in Section 1.2 restricted to what Theorem 2 proves (one finite set; finite sets for total variation).
- Credits: Sodin's survey for sigma as the counterpart of F (new reference), partition and scales of Elboim-Spinka-Yakir and Sodin-Tsirelson, increments of arg F in the paper on the Jancovici-Lebowitz-Manificat law (its Lemma 10), hypotheses in Timar's theorems, content of the removed manuscript, its registered DOI.
- Section 1.4 and 1.5: wording. Section 6.1: Koenig's lemma and measurability of the greedy rule. Section 8: dependence of the data on the labels. Section 10.4: definition of O. Section 11: stationary version of the transportation (checked once more in the merge).

Where the audits propose different texts for the same point:

- M3/m5, Section 1.3: the text of m5.
- M6/m4/m13: scales as in M6, partition as in m4, increments of arg F as in m13 (with r >= 1). The reference to Sodin, Wennman and Yakir on the electric flux in m13 is optional and was left out.
- M8/m5, Section 1.5 (6): replaced by the statement that the question for the infinite Ginibre process has a positive answer, too (recorded on sheet N063, `targets/ginibre-lattice-matching/AUDIT.md`, 18:06 PT). The heading of Section 1.5 is now "Open questions and remarks", because item (6) is not open any more.
- m9: the text says separately on which labels the data and Phi depend.
- In addition: the quotation of the question on the Ginibre process in Section 1.1 is now dated (2010); the announcement of G. Pete and A. Timar (abstract of a talk, 26 October 2026) is cited in Sections 1.3 and 1.5 (3) (new reference).

Lemma 8.2 and Section 11 were read line by line a third time in the merge: no problem found.

## Sources (read only)

| file | md5 (17:36 PT) |
|---|---|
| `constructor_A.md` (with its Section 15, corrections F1-F6) | c78b898eaefadae11a1eb1de34b78774 |
| `audit_hostile_A.md` | 2ed986415758c39550b967e5588a6bf4 |
| `blind_reconstruction_A.md` | a9b0f4c250f1b26031cd9eefcf265876 |
| `AUDIT.md` | 81d8c4af486edec29c5ccc4d48e29444 |
| sheet N073, `problem.tex` | d1d74544ef02089e5e41cbc7592bf5e9 |
| sheet N063, `problem.tex` | c13b01ca2a91767ed6d566028732d529 |

## Contents

- Theorem 1 = Theorem 1 of sheet N073; Theorem 2 = Theorem 2 of sheet N073; Corollary 3 = the theorem of sheet N063 (parts (i), (ii)) with optimality.
- The proof follows the constructor's route (audited line by line): F as a white noise integral with the phase of sigma, integer flow on the grid, scale function, blocks, exchange,
  chains, stability, shift of the noise for the total variation.

## Corrections of the checks that are included

- F1: the convention on V (one linear space of full measure on which all F_Y are defined), Section 2.4, used in (10.6).
- F2, F3: the truncated algorithm of the report and the word "executable" are not needed any more, see deviation 1.
- F4: Section 1.5, item (5), says that Theorem 2 alone does not explain the Jancovici-Lebowitz-Manificat law.
- F5: does not apply, see deviation 2.
- F6: the soft version without a rate (Bowen-Kun-Sabok, Timar) is credited in Section 1.3, with "should", as on the sheet; also Buckley-Sodin.
- Credit for the tail: the unrefereed manuscript of December 2026 whose record was removed is cited with author, title and DOI. The paper does not say that the tail alone is new.

## Deviations from the report

1. Locality (Section 8). The report runs a truncated algorithm Phi_r. The paper uses the same three steps in a symmetric form: two configurations in the good event with the same
   local integers and the same order of the labels give the same (square, rank). As the local data take countably many values, this defines a map Gamma_r, and Phi is defined by it.
   So no truncated scale function and no notion of an executable recipe is needed. The good event for the total variation contains K_r(lambda_j) itself.
2. The upper bounds of the Jancovici-Lebowitz-Manificat law (Theorem 3 of the sheet, known as an estimate) are left out, because the main theorems do not use them.
3. (5.3) is stated for P(R >= t) (the report has >), with the constant t/4 in the proof; it is used with >= in Case A of Lemma 8.1.
4. A short proof of the lower bound for the hole probability (Sodin-Tsirelson) is included in Section 11.
5. A(p) and a(p) are defined as the smallest sets with minimal boundary flow, instead of through the smallest radius. This is the same choice.

Both paper audits confirm these deviations.

## Points to watch

- The announcement of G. Pete and A. Timar (almost sharp discrepancy condition for factor matchings of a point process with Z^d) has no text yet. When a text appears, compare it with Section 1.3 and Section 1.5 (3).
- Section 1.5 (6) refers to "problem N063 of this collection" for the proof for the Ginibre process. Replace this by a citation if that proof appears as a paper.
