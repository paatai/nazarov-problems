Curated by Paata Ivanisvili

# Status — paper/turan-small-sets-2

Status: FINAL (version 1, revision 2; 07:06 PT, 22 December 2026). The fixes of paper audits 1 and 2 are merged. The three additions made after them were derived again by paper audit 3: all correct (Section 3).

**Revision 4 (12:33 PT, 30 December 2026): version 2 of the later paper; the paper stays FINAL.** The dated note at the end of Section 1.3 has one more sentence: version 2 of `paper/small-exceptional-sets` (final) has B(x) = C/log(1/x) with ε_n = 0, and B(x) = Cx^{1/21}(log(e/x))^{2/3} with ε_n = log(Cn). The reference [Iv3] names version 2; the version line is new. No theorem, proof or number of a statement changed. The new sentence was read by paper auditor 1 of that paper, who made this change. Exact old and new text: `REVISIONS.md`. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.

**Revision 3 (18:40 PT, 29 December 2026): Problem Q is answered in a later paper.** Note: the question (Problem Q) has been answered: yes, for all pairs (P, E), with B(x) = C(log log(1/x))²/log(1/x) and ε_n = 0 (`paper/small-exceptional-sets`, Theorem 1.1; problem N234). The abstract says so, and a dated note is at the end of Section 1.3. New reference [Iv3]. The sentences on what remains open in this paper describe the state of 22 December 2026. The rates of this paper for its special classes are better and are not superseded. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `557b22d492f917967854bd39876e1ffa`, `main.pdf` md5 `4cb560cdaae3effdd60822272be8f3a0`, 14 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `2f79c08f07ef2a0a4c5e8bd7b881a095`, `main.pdf` md5 `bd67b95122c686401d181862cb4f9d94`.

- **Title:** *Turán's lemma with small exceptional sets, II: exceptional sets with small neighbourhoods*. 14 pages, `amsart`, 11 references.
- **Problem:** N234 (Nazarov's page of unsolved problems, problem 6). The question stays **open**; the paper says so in the abstract and in Section 7.
- **Target:** `targets/turan-small-sets-3`. Hostile audit A and blind reconstruction A: all statements valid; no correction of a statement and no change of a proof demanded.
- **Paper audits:** both ACCEPT WITH FIXES, 0 FATAL, 0 MAJOR. Audit 1 read the version of 06:00 PT (md5 cd4714d7...), audit 2 the version of 05:34 PT (md5 097497b3...). The two versions differ only in the words "of equal length" in Section 1.3. Audit 3 read revision 1 (md5 7a77cd3f...): the three additions are correct; two small changes of the text.

| File | md5 |
|---|---|
| `main.tex` | 7ee4c484e4b6e9a744ae216d3cef4029 (before revision 4: 557b22d492f917967854bd39876e1ffa; before revision 3: 2f79c08f07ef2a0a4c5e8bd7b881a095) |
| `main.pdf` | 71f601696ed3c6e908dbd3c5d7d7e516 (before revision 4: 4cb560cdaae3effdd60822272be8f3a0) |
| `diff_after_audits.diff` (all changes since the version that audit 1 read) | 0befeda4c103bd2c48b4f2d729328287 |

| Source | md5 |
|---|---|
| `targets/turan-small-sets-3/constructor_A.md` (04:34 PT) | b4f4863de040f83fcbaf67657bcb0f4b |
| `targets/turan-small-sets-3/audit_hostile_A.md` (05:12 PT) | b36064bef5c9dec5f3e55cd25556422b |
| `targets/turan-small-sets-3/blind_reconstruction_A.md` (06:18 PT) | c2179bda3004d8f10ef5c77f3799054c |
| `targets/halasz-gap-inequality/AUDIT.md` (lattice inequality, verified) | 9365c0e093969e5d3c033732df051bd5 (with the dated update of 22 December 2026, 23:18 PT: c279e7a3b9fab6b730680fe779579dcb) |
| sheet N234, item (vii) (proof of the lattice inequality) | db130a23172ff59ce2bd282745ea934f |
| `paper/turan-small-sets/main.tex` (version 2.1, revision 1; cited as [Iv1]) | 0d0c11ace74842da191b2562fb5d3b04 |
| `AUDIT_paper_1.md` | ad450965ec6c5227ddd1369c707d9f9e |
| `AUDIT_paper_2.md` | 9143c8cfa522ee92fb7bdcb14fadb4a8 |
| `AUDIT_paper_3_additions.md` | e10da472c197a81f4ca358eb3b40d73e |

**Build:** three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files in the folder. The PDF contains a time stamp, so its md5 changes with every build. The paper relies on no computation; there is no folder `code/`.

## 1. Why a second paper
The first paper has 30 pages and is finished. The new part has its own tool (lattice inequality with holes, random dilation) and its own statements. So it is a separate paper, and `paper/turan-small-sets` is unchanged. With the next revision of the first paper, two additions would be useful: a pointer to this paper in its Sections 1.5 and 12, and the better rates for unions of intervals (Proposition 4.4 here) next to its Proposition 10.3.

## 2. Statements, sources, checks
"Target checks" = hostile audit A and blind reconstruction A. "Paper audits" = both audits of this paper, every step derived again.

| Paper | Source | Checks |
|---|---|---|
| Proposition 1.1 (central version) | Proposition R of the target | target checks, paper audits |
| Theorem 1.2, Corollary 1.3, (1.7), Corollary 1.4 | Theorem C, Corollaries C2, C1; Audit A, O3 | target checks (in the form of the target), paper audits (in the form of the paper) |
| Theorem 1.5 | Theorem D | target checks (two different proofs), paper audits |
| Corollary 1.6 with ψ | paper audit 2, optional addition; the form without ψ passed both paper audits | **addition A2**: paper audit 3 |
| Theorem 1.7 | Corollary D1 and Section 5 of the target | (a): target checks; (b), (c): Audit A; all: paper audits |
| Theorems 2.1–2.4 | Halász 1983, Nazarov 1993, [Iv1], Erdélyi 2017 | cited; statements compared with the sources by the writer and by both paper audits |
| Lemma 2.5, Lemma 3.1, Lemma 4.1, Remark 4.2, Proposition 4.3, Lemma 5.1, Remark 6.1, Sections 7.1, 7.2 (2) | target, Audit A (O1–O3, Remark S), `halasz-gap-inequality` | paper audits |
| Proposition 2.6 (lattice inequality) | sheet N234, (vii) | verified in its own target; paper audits |
| Proposition 4.4, Corollary 4.5, Remark 4.6 (unions of intervals, rate (m\|E\|)^(1/2)) | paper audit 1, optional addition | **addition A1**: paper audit 3 |
| Remark 5.2 (exponents 1/4 and 1/6 in Theorem 1.5) | blind reconstruction A, Section 5.1 | **addition A3**: paper audit 3 |
| Remark 6.2 | `SKETCH.md` | heuristic, marked as such, not used |

## 3. Additions after paper audits 1 and 2: checked by paper audit 3
Each of them has a complete proof in the paper. Each was checked by its author, by the writer and by paper audit 3, whose auditor wrote none of them and derived every step again (`AUDIT_paper_3_additions.md`): all correct. All other changes since the audits are the fixes of the audits, and the few lines of the introduction and of Section 7.2 that refer to these additions; see `diff_after_audits.diff`.

- **A1. Section 4.4 (Proposition 4.4, Corollary 4.5, Remark 4.6).** Text of paper audit 1 (`code_audit1/optional.diff`), unchanged; it replaces the earlier remark on few intervals. Rate (m|E|)^(1/2) with the factor (30n²)^m; so Problem Q holds for unions of at most φ(1/|E|) intervals with B(x) = C sup(yφ(1/y))^(1/2). This answers problem (2) of the earlier Section 7.2 in the sense of Problem Q; the problem is now formulated with a power of n as factor. Points checked: the constant 2 in the maximal inequality; |J_i| ≥ (i+1)/(16m); the bounds for #A_l and for the measure of the components in A_l; the constant 78; the two cases in Corollary 4.5. Checked by: paper audit 1 (author), writer, paper audit 3.
- **A2. Corollary 1.6 with ψ.** Text of paper audit 2 (`code_audit2/optional_spread.diff`), merged with the fix of audit 1 at the same place. It follows from (1.9), because τ^(1/12) ≤ ψ(|E|)^(1/12) + (φ(n)/n)^(1/12). Example: Λ(P) ≤ |E|^(-a) n for a < 2. The abstract states the new condition. Checked by: paper audit 2 (author), writer, paper audit 3.
- **A3. Remark 5.2.** Theorem 1.5 holds with max(|E|^(1/4), τ^(1/6)). The proof follows blind reconstruction A (local bound on two short intervals that contain the outermost lattice points). The constants were computed again for the random dilation of Lemma 4.1 (σ in [3/4, 1]), with N ≥ 8n and v ≤ 1/16. It is a remark, because only one of the two target checks proved this form. Checked by: blind reconstruction A (its own version), writer, paper audit 3.

## 4. Fixes of the paper audits
All ten fixes of audit 1, all five of audit 2 and the two small changes of audit 3 are in the text; see `REVISIONS.md`.

## 5. Checks of the writer
All proofs were derived again after writing. Proposition 2.6 was tested with 60 digits for 300 random configurations: no violation. (1.7) and θ(E) ≤ 3(m|E|)^(1/3) were tested for 400 random unions of up to 200 intervals: no violation (largest quotient 2.52). Bibliographic data: Crossref and arXiv.
