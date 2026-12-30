Curated by Paata Ivanisvili

**Later result (30 December 2026, 10:38 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/leja-general-3/constructor_B6_v2.md` (hostile audit valid with fixes, blind reconstruction of level 1; sheet N162, result (j)). Let K be uniformly perfect with doubling equilibrium measure μ and let all points lie on the support of μ. If for all N, T every disc B contains at most A(1 + Tμ(B)) of the last T of the first N points, then Λ_n ≤ C n^C. The condition is sufficient, not necessary: it holds for Leja sequences of the circle and fails for some τ-Leja sequences of the circle with τ < 1.

# STATUS — paper/leja-doubling

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 10:09 PT: the general question is answered; the paper stays FINAL.** Note added that polynomial growth is false for some uniformly perfect sets in the plane (N162, Main Theorem of the sheet; paper leja-superpolynomial-uniformly-perfect). No theorem or proof changed. Places: Section 1.1 (the sentence that called the question open) and the note in Section 1.5. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 605fd11b42ba527d4630677e3b9571d1 (before: ad83b73da2f0121706ca38fa6e14ccf1), `main.pdf` 11 pages.

**29 December 2026, 19:40 PT: both open questions of Section 1.5 are answered in a later paper**, `paper/leja-planar-sets` (final, passed two independent paper audits; problem N162, `targets/leja-general-2/AUDIT.md`): Λ_n grows at most polynomially for the Leja sequences of the boundary of a square, of convex polygons and of polygonal arcs, and Λ_n ≤ exp(C log⁴n) for all τ-Leja sequences of all uniformly perfect sets. Dated notes in Section 1.5, Remark 7.3 and Section 8.2; the last sentence of the abstract is changed; new reference [8] (later numbers moved by one). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `ad83b73da2f0121706ca38fa6e14ccf1`, `main.pdf` md5 `e526f5d46ec0d8bebeb3aa1cb8314634`, 11 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `72f31e4f93146fb4a0b10e916bbfe55c`, `main.pdf` md5 `ffa9b0846dc19300421b9c148fae3932`.

- Title: *Lebesgue constants of Leja points on polygons and on sets with doubling equilibrium measure*. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). 11 pages, 13 references. Final on 22 December 2026, 13:53 PT.
- Target: `targets/leja-complex-5` (`AUDIT.md`: verified, N162 stays partial). Sheet N162, result (d); the sheet links the paper.
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 605fd11b42ba527d4630677e3b9571d1 (before the notes of 30 December 2026: ad83b73da2f0121706ca38fa6e14ccf1; before the notes of 29 December 2026: 72f31e4f93146fb4a0b10e916bbfe55c) |
| `main.pdf` (11 pages) | 9c2012ab9a447a741b0a6cac1df52bf5 (changes with every build) |
| `AUDIT_paper_1.md` | 5fb30aba21a4a1f5c66c3de7b1736616 |
| `AUDIT_paper_2.md` | a71de493101630dbe686a1e5b6097423 |
| `code_audit1/fixes.diff` | 0a4a462f111ebb4b66f4e5847364bcf1 |
| `code_audit2/fixes.diff` | e423324f3b8bb8c89911f8373961987c |
| audited version of `main.tex` (12:56 PT) | 71ffccf8c36d7555330ab99835e408f7 |

## Paper audits
Two independent audits of the same text. Audit 1: fatal 0, major 0, minor 5 (M1–M5). Audit 2: fatal 0, major 0, minor 8 (F1–F8). All 13 fixes are in the text, also the optional one (M5). No theorem and no proof changed, except for the clarifications below.

| Place | Fixes | Change |
|---|---|---|
| Section 1.3 | M5, F3, F4 | the choice between two reference points in [10] is a reformulation of the averaging in [2]; Corollaries 2.3 and 2.5 of [11]; "for most pairs k < n ≤ N … a power of N" |
| Section 1.4 | F5 | the discs are those about x_i with j < i < m, and one about a point where abs(w_m) is maximal |
| Lemma 5.1 | M4 | reason for the bound of the pseudohyperbolic distance |
| Remark 7.1 | M2, F2 | the end points of the arc count as vertices; at an end point there is one segment instead of two |
| Remark 7.2 | M3, F1 | each arc is compared with the union of J and the arcs before it; the two arcs at a are added |
| Section 8.1 | F6 | "a better bound than" |
| Proposition 8.1 | M1 | x_0 is the common end point of the two segments |
| Section 8.2 | F7, F8 | "the choice with equal weights between two reference points"; the exponent has its own letter |

Deviations from the audits, only in the wording:
1. M3 and F1 repair the same step of Remark 7.2; the text has one common version. M2 and F2 both concern the end points in Remark 7.1; both are applied.
2. M4: "the strong form of the triangle inequality", because the simple form gives only 3/8 > 1/e.
3. F8: the letter is ψ(τ) and not θ(τ), because θ_i denotes angles in Section 7.

Note N1 of audit 1 (is Theorem 2.7 of [8] the right number?): yes, according to H. Aikawa, K. Hirata, Ann. Inst. Fourier 58 (2008), pp. 430–431, who quote [8, Theorem 2.7] for this statement: a bounded simply connected plane domain is an NTA domain if and only if the harmonic measures of the domain and of the complement of its closure are doubling. The original was not opened.

Not done: audit 2 remarks that, by Proposition 6.2, the words "that starts at a point of Γ" could be dropped in the abstract and in Corollary 2. This is not a fix; the statements stay as they were audited.

## Statements, proofs and checks
| Statement | Proof in the paper | Checks |
|---|---|---|
| Theorem 1 (lower bounds for abs(w_n) and abs(w_n'), Λ_n ≤ exp(C(log n)^q), local law) | the proof of the blind reconstruction, which is shorter than the constructor's; it is also the proof on the sheet | hostile audit and blind reconstruction of the target; both paper audits |
| Corollary 2 (Jordan polygons) | reflection principle, as in both reports | same |
| Remark 7.3 (the letter T is not covered) | short computation | on the sheet; hostile audit, A3; both paper audits |
| Proposition 6.2 (any starting point) | short proof, written for the paper; the hostile audit has another one (A1) | both paper audits, line by line |
| Remark 7.1 (polygonal arcs, bent segments) | as in the hostile audit, A2(ii) | both paper audits, line by line |
| Remark 7.2 (quasicircles) | citation of Jerison–Kenig, and a short passage from arcs to discs; the hostile audit has another proof (A2(i)) | both paper audits, line by line; the step repaired by M3 and F1 was read once more at the merge |
| Proposition 8.1 (Key Lemma at a vertex; "Remark V" of `constructor_A2.md`) | three lines | both paper audits, line by line |
| Section 8.1, second paragraph | heuristic, marked as such in the text | read in both paper audits; it is not a proof |

The sheet names Proposition 6.2 and Remarks 7.1 and 7.2 only in the sentence that links the paper; Proposition 8.1 is not on the sheet.

## Sources
| Source | md5 |
|---|---|
| `constructor_A.md` | 52440833d151eb5c0a5154232dd70a56 |
| `audit_hostile_A.md` | 86a8d4635c401212c5228bc0730e070d |
| `blind_reconstruction_A.md` | 8f1184347c2ad219b904adcf7c668b16 |
| `AUDIT.md` | dbc7054da79a56906402501c719904b6 |
| `constructor_A2.md` (note on the limits, not audited) | 486e7a77cf032bec9cbe2c82ac5a2916 (with the correction of 22 December 2026, 23:24 PT: eb4aed00100778360e35f0ebb852ca65) |
| sheet N162, `problem.tex` (source of the draft) | e27a39574b9f2f2012e0f81ebd813f31 |

## Deviations from the sources
- The theorem has the form exp(C(log n)^q) with two constants, for n ≥ 2, where q depends only on c_0 and B (by-product in `AUDIT.md`). So the correction E0 (n ≥ 3) is not needed.
- Proposition 6.1 is stated for nodes anywhere in K and for points z_0 at distance at most 5δ from Γ (sources: nodes on Γ, |z_0 − x_l| = 3δ). The proof is the same. Only the last step of the proof of Theorem 1 uses that the nodes lie on Γ, and this makes Proposition 6.2 short.
- Fixes of the hostile audit. E0: see the first point. E1 and E4 concern passages of the constructor's proof that are not used here. E2 and E3 are in Section 7.1: the reflection principle in place of the Schwarz–Christoffel formula, and r_1 so small, depending on Γ, that only the two sides at the vertex matter.
- Section 8.1 corrects a sentence of `constructor_A2.md`. The note says that the method stops at exp(C log² n) "even with an ideal local law". This is meant only if the term −G_j(∞) in (3.3) is dropped, and the paper says so.

## Not in the paper
- Averages of the norms of the fundamental polynomials: they are a result of `targets/leja-complex-3` and are already in `paper/leja-plane`, Theorem 4. Section 1.3 quotes them.
- The result for smooth outer boundaries (sheet, item (b)); there is no paper on it, and the text does not mention it.
- Finite unions of disjoint quasicircles and arcs (hostile audit, A2(iii)); Lemma S and the statement (P) of `constructor_A2.md`.
- Numerical values.

## References
Checked for the draft and in the audits: bibliographic data of all 13 entries; the quotations from [2], [3], [7], [10], [11] in the sources. Not opened in the original: [8] and [4]. For [8], Theorem 2.7, see note N1 above; for [4], Theorem VII.3.5, the statement was read on the web page of the authors of the book, and the published correction concerns only the other implication.
