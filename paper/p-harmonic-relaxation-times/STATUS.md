Curated by Paata Ivanisvili

# Status — paper/p-harmonic-relaxation-times

Status: merged version; all fixes of both paper audits applied (both: ACCEPT WITH FIXES); waiting for the two readings of the paper of Z. He

- Title: *Sharp bounds for asynchronous ℓ^p-relaxation with boundary values: an independent proof and refinements* (draft 1: *Sharp worst-case bounds for asynchronous ℓ^p-relaxation with boundary values*); 18 pages, 8 references. Version of 02:55 PT, 22 December 2026.
- Problem N218: Amir–Nazarov–Peres, arXiv:2508.19411, Section 6, Question 6.2 and the conjecture after it (quoted in Section 1.1).
- Target: `targets/p-harmonic-relaxation-2`; see its `AUDIT.md`.
- **Priority.** The conjecture and the worst-case order in n and ε for every 1 < p < ∞ were proved first by Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published on 21 December 2026 (WRS-P011775; the PDF was made on 20 December, 18:23 PT). Our first proof is dated 21 December, 21:16 PT (first commit 21:48 PT). It was found without knowledge of his text and uses a different method. The paper says so in the abstract and in Section 1.1, and claims nothing as new that is in his text. Two independent complete readings of his text are running; the wording will be adapted if one of them finds a gap. My own reading of his Sections 2, 3, 4.3 and 5, line by line, found none.

| file | md5 |
|---|---|
| `main.tex` | cf49a20f8e8e6cba34fad96bbadb1d4a |
| `main.pdf` (18 pages) | e8f90c74a0da34de04a86c12a010104c |
| `AUDIT_paper_1.md` (fatal 0, major 0, minor 15) | 44d8d88149e9b61d8bfa64018862b710 |
| `AUDIT_paper_2.md` (fatal 0, major 0, minor 8) | 78e6909bdd024e46e547586e4c8cbd4f |
| `main.tex`, draft 1 (read by both paper auditors) | e7c52376806a235f55862aaf0dee72e6 |
| source `constructor_A.md` (Theorems 1–6, with errata) | d121718257e50b627bca130cbde1756e |
| source `constructor_A2.md` (Theorems 7, 8) | 71ae8a512cd76dc30a86b489b926ca4d |
| source `audit_hostile_A.md` | c8dcc6d980719e44c036487e2cc613ed |
| source `blind_reconstruction_A.md` | db0f280999e414471d73367a56ee0d54 |
| source `blind_reconstruction_A2.md` | 0f8a28f6583881cdf8ffced14ceec7d7 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## What is stronger than, or not in, the paper of He
1. The factors D^(θ_p) (p ≥ 2) and D^(1/(p−1)) (p < 2), D the larger of 1 and the average degree inside the interior; log(1/ε) for p < 2 and constant boundary values. (His method also gives the factors with D, and the paper says so.)
2. The bound C n³D^(θ_p) for the time in which the error is halved, uniformly in the size δ of the error: display (7.3). His text has no such statement; a direct use of his estimates gives an additional factor 1 + log(1/δ).
3. The upper bounds for every order of the updates, in particular the cyclic order (Theorem 5), and for synchronous updates (Remark 6.2).
4. p = 2 and every graph: C n(t_B log(1/ε) + log n) (Theorem 4).
5. No boundary: consensus without the factor log n for p ≠ 2 (Theorem 6).
6. The lower bounds (Theorem 3) are his for p ≥ 2, for large n and ε ≤ 1/2, also for every order of the updates; here for n ≥ 24 and ε < 1. For ε ∈ (0,1/2] both papers have the full range of ε in the upper bounds.

## Numbers of the statements
All theorems, lemmas, propositions and remarks have the numbers of draft 1. New displays: (1.2), which is He's theorem, and (7.3). The displays of the other sections keep their numbers.

| Paper | Sheet N218 |
|---|---|
| Theorem 1 | (1) |
| Theorem 2 | (2), and the sentence on constant boundary values |
| Theorem 3 | (3) |
| Theorem 4 | (4) |
| Theorem 5 | (5) |
| Theorem 6 | (6) |

## Deviations from the audits
None in content. Where both audits have a text for the same point, `REVISIONS.md` says which one was taken (mostly that of audit 1 for D, both for Remark 7.3). The abstract, the paragraph on what is new and open question (1) were rewritten because of the paper of He, so the fixes there are contained in new sentences. The optional parts of both audits are not in the paper (one reader each).

## Checks of the statements
Theorems 1–6: two independent checks before the paper (hostile audit and blind reconstruction) and both paper audits. Proposition 7.2 at every single update, Proposition 8.3, Remarks 4.2, 6.2, 7.3 and 11.1 and the optimality in D: both paper audits.

**Not read by the paper auditors:** the new sentences on the paper of He (abstract; Sections 1.1–1.4; before Lemma 3.1; Sections 8.1, 8.2, 10 and 11). One of them is a statement about his method, checked only by the merger: "The factors with D can also be obtained by the method of [6], if one uses the sum 2|E_I| ≤ nD of the inner degrees instead of the bound n for each of them." Reason, in his notation: in (5), Σ l_i ≤ nD and concavity give Σ_(ij⊂S) w_ij ≤ C nD^θ F(S)^α; then W ≤ C n²D^θ Y in (6) and W ≤ C(Y + nD^θ Y^α) in (7); in (4), Σ d_i g_i^p ≤ Y + nD min(1, n^(p−1)Y); so H/Z ≤ C min(n²D^θ, 1 + nD^θ H^(−1/q)) in (8), because (nD)^(1/q) ≤ nD^θ and n(nD)^(1/q) ≤ n²D^θ; after the first sweep H ≤ C nD; the sum over the bands is C n³D^θ log(1/ε). For p < 2, A ≤ 2s(Σ d'_i)^(1/q) ≤ 2s(2nD)^(1/q).

## Other places that need a correction because of the paper of He (not changed here)
- `paper/lp-boundary/main.tex` (version 1.1): the abstract, Section 1 and the note at the end of Section 9 cite only the sheet N218 for the proof of the conjecture; the sentence "Bounds in terms of the given graph for p ≠ 2 are still open" in that note.
- `paper/lp-consensus/main.tex`, the question on worst profiles: its boundary analogue (Question 6.1 of Gan, Peres and Zuo) has a negative answer in He's Section 5.
