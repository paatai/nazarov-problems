Curated by Paata Ivanisvili

# STATUS — paper/lattice-lebesgue, version 4

Status: draft 1, before the paper audits (22 December 2026, 04:50 PT)

- **Title:** Lebesgue constants of dilates of non-convex sets and a conjecture of Nazarov. 14 pages, 19 references, `amsart`.
- **Problem:** N223 (Liflyand, Online J. Anal. Comb. 1 (2006), Section 4.2, p. 38; conjecture of F. Nazarov). Partial: the conjecture is proved for large classes of sets; for general bounded sets with a ball it stays open, and the paper says so.
- **Why a new version:** version 3.2 (40 pages) is much weaker than the sheet N223. Version 4 is a new text around the results of `targets/quasiperiodic-halos` (Theorems A–G and L), with complete proofs.
- **Version 3.2** (passed two paper audits as version 3) is kept in `version_3_2/` (`main.tex`, `main.pdf`, `STATUS.md`, unchanged). Section 1.6 of the new paper lists its results that are not repeated. `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, the two files `*_v3.md` and the folders `code_audit*` belong to versions 1 to 3, as do all files in `code/` except `check_v4.*`.

| File | md5 |
|---|---|
| `main.tex` (633 lines) | `5a6855e9db6bddc210e50eb44a061dbd` |
| `main.pdf` (14 pages) | `37279fa3b9edb37dab52f7ddf37ca8f2` |
| `version_3_2/main.tex` | `d1c20e21d30a21b896d3733713d6f835` |
| `version_3_2/main.pdf` | `2933de5d92fc94ca5a2d5a0b219cf31b` |
| `code/check_v4.py`, output `code/check_v4.txt` | `7e9fc869f39ff7b0307e3685a062b956`, `ba47cc73c611952753d90d1be74fbb86` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

## Sources of the proofs

| File | md5 |
|---|---|
| `targets/quasiperiodic-halos/constructor_B.md` (= CB) | `728a1c82ab97eb65684ccd790780d320` |
| `targets/quasiperiodic-halos/audit_hostile_C.md` (all statements VALID, no fix in a proof) | `8a9e67722f641f2666aec24ddd60fb16` |
| `targets/quasiperiodic-halos/blind_reconstruction_C.md` (= BC; all VALID, own proofs) | `b74f2fdc8276bfd36636b749b9326dbd` |
| `targets/quasiperiodic-halos/lead_level_sets.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` (= BB; Theorem L) | `a93b0c95fa08109b9019b1dd3ff103a6`, `2fca1e19cbf4d4d2ce243c60931c4795`, `fbc5d194048e43224f8e9851861b1df4` |
| `targets/quasiperiodic-halos/AUDIT.md` | `93a5483e98d3370ea98345a963771fab` |
| version 3.2 of this paper, Section 3 (lattice form, descent) | see above |
| sheet N223, `problem.tex` | `03e1d330523fa5d00eb62b9a13cf121b` (since then only the link to version 3.2 was changed: `08c62bec430d1c71c74a6ca683bf29b5`) |

## Statements and how they were checked

"Both" = hostile audit C and blind reconstruction C of `targets/quasiperiodic-halos` (for Theorem 1.9: audit B and blind reconstruction B). "v3" = both checks of `targets/lattice-lebesgue` and two paper audits of version 3.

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
| Lemma 2.2 | CB, (1.1); BB, Lemma 1; part (2) is new in this form | (1) both; (2) see below |
| Lemmas 2.3, 2.4 | CB, (1.2), (1.3) | both, standard |
| Lemma 4.1 | CB, Lemma 2(i); BC, Lemma 3 | both |
| Lemma 4.2 | BC, Lemma 2 (Fubini instead of the tubes of CB) | blind proof; the statement in the form of Lemma 4.3(2): both |
| Lemma 4.3 | CB, Lemma 2 | both |
| Lemmas 6.1, 6.2 | BC, Lemmas 6, 7 | blind proof; Lemma 6.1 also CB, Lemma 3 |
| **Proposition 9.1** | CB, Section 10, item 1 ("near every vertex …") | hostile audit C only; formulation and the elementary proof are new here. **Please check completely** |
| **Remark 3.2** (cusp) | version 3, Section 8 (heuristic) | the computation is new here. **Please check** |
| Remark 4.4 (W may depend on N) | CB, end of Section 4 | hostile audit C only |

## Changes against the reports (please check these first)

1. **Tree sums.** The criterion is stated for the tree sum 𝒯(S) of a set, without the numbers τ, H, ϑ of CB, Theorem 1. The window and the cap in the proof of Theorem 1.4 enter through Lemma 2.2(2): the points with small first coordinate have the same weights in the tree of the cap and in the full tree. (T1) is needed only for the cap U, whose sections over y with y₁ < τ+h/2 are those of V_*.
2. **Theorem 1.4.** The corkscrew condition for V_* is checked for 0 < s ≤ 2r_0 with r_0 ≤ r_1/2 (CB: r_0 = r_1/2).
3. **Theorem 1.7(2)** follows BC (cells and distance to the boundary) with ρ_i(U;y), the radius of balls in the section, in place of the length of intervals in fibres.
4. **Theorem 1.10**, Step 5: one level u_* for all dyadic t, as in CB, Section 9(5); constants renamed.
5. **Proposition 9.1**: no criterion is used; the tree of an orthant is explicit.

## Left out

- The proofs of BC for Theorems 1.4 and 1.10 (rational direction, rational point near θ) and the form of the criterion with orthogonal projections.
- The lattice form of Theorem 1.2 and the general statement about counterexamples in CB, Section 10 (one check only).
- The bound for the measure of the levels that are bad at some scale (BB, 6.2(3); one check only).
- All results of version 3 for the plane that are not contained in the new theorems (listed in Section 1.6), and the numerical experiments.

## Bibliography

- Quotations and statements of [Li] (Section 4.2, Theorem 1.3, (6.1)), [DEKL] ((1.10)), [Ha] (Theorems 1.2, 1.3) and [Leb] (Corollaries 1, 4) were compared again with the texts. [Tr], [NP], [AD], [Als], [Pe], [LRZ], [Ko], [Yu], [Po], [Be]: as in version 3 and on the sheet. [Bai]: as on the sheet.
- Data of [Bai], [Leb], [DM], [vdD] checked on Crossref. Not opened: [KN] (cited for the inequality of Erdős and Turán, Chapter 2, Theorem 2.5), [vdD] (Chapters 3 and 4, standard facts).
- arXiv:2612.03970 is marked as an unrefereed preprint.

## For the merger

- Sheet N223: the sentence on the paper points to `version_3_2/main.pdf` for now; add version 4. Item (ix) says "in the paper" for results of version 3; they stay in `version_3_2/`.
- `REVISIONS.md`, first section.
