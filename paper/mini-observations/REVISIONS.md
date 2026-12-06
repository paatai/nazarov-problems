# Revisions to `main.tex` after the two paper audits

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS. All
four required changes and almost all optional points were applied. No mathematical statement or
proof changed in substance. The only change to a statement is that Proposition 4.5 now also
covers `k ≥ 0`. "A1"/"A2" below refer to the two audits.

## Required changes

1. **(a) Status of the separated bump conjecture** (§1 "Scope and novelty"; Introduction).
   [A1 item 1, A2 item 1]
   - The conjecture is now described as open in the refereed literature. Lerner [Ler22] is quoted:
     "This conjecture is still open." (checked in the source of arXiv:2008.05866, subsection "On
     the separated bump conjecture").
   - New sentence: a recent unrefereed preprint [Zho] claims a proof in L² for a class of doubling
     Young functions, first for sparse operators and then, through sparse domination, for
     Calderón–Zygmund operators, and outlines an argument that removes the doubling assumption;
     "we have not checked it."
   - New bibliography entry [Zho]: Y. Zhou, *The separated Orlicz bump theorem in L²*, unrefereed
     preprint (2026), arXiv:2610.35949.
     - Metadata was checked through the arXiv API: author Yuekai Zhou, v1 24 Oct 2026, v2 8 Nov
       2026, no journal reference.
     - The claims were checked in its source (the theorem labelled `thm:1side-bump`, the remark
       labelled `rem:sparse-cz`, and the final section). The source was downloaded to /tmp only.
   - Introduction: "remains open" is replaced by "is untouched by our examples".
   - The abstract's "the separated bump conjecture is not affected" is kept, as both audits allow.

2. **(b) Pérez's maximal-operator result** (§1 "Scope and novelty"). [A1 item 2, A2 item 4]
   - The text now says the bump must be on w: if ∫^∞ dt/Φ < ∞ and sup_I ⟨v⟩_I ‖w‖_{L^Φ(I)} < ∞, then
     M_{v^{1/2}} 𝓜 M_{w^{1/2}} is bounded on L² [Pér95], as recalled in [NRTV, §5.1]. This was
     checked against the NRTV source, which cites the same Pérez paper.
   - New display: with the bump on v, as in the question, even the maximal operator fails for the
     pair of Proposition 1.1, because v^{1/2} 𝓜(w^{1/2} 1_{[0,1]}) = v^{-1/2} and ∫ v^{-1} = ∫ 𝓜w = ∞.
   - New sentence: Proposition 1.1(ii) is this maximal-function obstruction carried over to H
     through the common 1/x tail of 𝓜w and πH1_{[0,1]}. This strengthens the "folklore"
     assessment.

3. **(c) One-sided Weyl/Besicovitch notions; the abstract's open case** (§4, abstract,
   Introduction). [A1 item 3, A2 items 2–3]
   - Definitions: a one-sided sequence is Weyl (resp. Besicovitch) almost periodic if it is the
     restriction of a two-sided Weyl (resp. Besicovitch) almost periodic sequence. This mirrors
     the existing one-sided Bohr definition.
   - Proposition 4.5 now covers both index sets.
     - Statement: every sequence b on ℤ with b_k = f'_k(0) for k ≥ 1 has ‖b‖_B = ∞. Hence neither
       (f'_k(0))_{k∈ℤ} nor (f'_k(0))_{k≥0} is almost periodic in any of the three senses, while
       (f'_k(ζ)) is almost periodic for both index sets.
     - Proof: this step is added. It also notes that the one-sided averages diverge, so the
       conclusion persists if the one-sided notions are defined through one-sided means.
   - "The question" paragraph (§4) is rewritten.
     - For k ≥ 0 and Bohr's notion, z^k already gives a negative answer (Proposition 4.2).
     - Without a uniform bound, the answer is negative for both index sets (Theorem 4.4,
       Proposition 4.5).
   - Abstract: "the uniformly bounded version remains open" becomes "the version with k ∈ ℤ and
     uniformly bounded f_k remains open".
   - §4 "Scope and novelty" now says which bounded cases our examples cover: only k ≥ 0 with Bohr's
     notion. The bounded cases k ∈ ℤ (natural version) and k ≥ 0 with Weyl or Besicovitch are
     open as far as we know.
   - Introduction, item (4): "when the f_k are not required to be uniformly bounded" is added.

4. **(d) "for bounded f_k"** (§4 "Scope and novelty"). [A1 item 4, A2 item 7]
   - New wording: "f_k(0) = ∫_𝕋 f_k dm for every f_k ∈ A(𝔻), so for uniformly bounded f_k the
     sequence (f_k(0))_k is the average over ζ ∈ 𝕋 of the almost periodic sequences (f_k(ζ))_k".

## Optional changes adopted

5. **Introduction, framing** [A1 e4, A2 item 9]:
   - "answers, in part, a question" becomes "concerns a question", consistent with §3
     ("complements the question rather than answers it").
   - The summary sentence now separates §§1 and 4 (negative answers to the literal question) from
     §2 (the proposed "ideal" bound fails even up to a constant factor).
6. **Introduction, verbatim policy**: now reads "formulas are retyped in TeX, with private macros
   of the TeX sources expanded", which is accurate for the poster and the web page too.
7. **BNS quotation**: `\big\vert` becomes `\Big\vert`, as in the source. [A1 e2, A2 item 10]
8. **§2 Conventions, harmonic-summand example** [A1 e1, A2 item 5]:
   - u = Re P with P a polynomial with real coefficients, so u is harmonic on ℂ with Riesz measure 0.
   - The tolerance min{c/4, 1/4} is simplified to c/4, which suffices because c < 1.
9. **§2 Conventions, both readings** [A1 e5]: new sentence saying that all examples are U^μ + C
   with μ(ℂ) = 1. They are therefore admissible both for potentials of probability measures and
   for subharmonic functions with Riesz mass at most 1. A duplicated phrase was also removed.
10. **§3**: "The abstract of the poster reads:" becomes "begins:", since only its first sentence
    is quoted. [A2 item 6]
11. **§4**: "(formulas are plain text in the original)" becomes "(in the original the formulas are
    written in HTML, not TeX)". [A2 item 11]
12. **Remark 4.6** [A1 e3, A2 item 8]:
    - "unavoidable with small arcs" is replaced by "unavoidable for any φ_l ∈ A(𝔻) with
      |φ_l| ≤ e^{-l} off J_l and |φ_l(0)| ≥ 1".
    - The Jensen bound is now displayed. It gives log‖φ_l‖_∞ ≥ l once m(J_l) ≤ 1/2, and
      m(J_l) → 0 because the arcs are disjoint.
13. **Cosmetic**: the maximal-function computation in §1 is set as a display to avoid loose
    spacing, and a repeated "Hence" in the proof of Proposition 4.5 is now "Therefore".

## Considered but not adopted

- **A2 item 1, last bullet**: citing a commented-out draft question in the NRTV arXiv TeX source
  as support for the separated-bump reading. Commented-out source text is not part of the paper.
  The reading is supported by [NRV, §1.2], which the note already cites.

## Build and checks

- `latexmk -pdf` exits 0.
  - The log has no errors, LaTeX warnings, undefined references or citations, or over/underfull
    boxes.
  - The PDF has 9 pages, author "Paata Ivanisvili", blank creator and producer fields, and no
    engine banner.
- `latexmk -c` was run. The directory now holds `main.tex`, `main.pdf`, the two audits and this
  file.
- A scan of `main.tex` and the PDF text finds company or product names only in the required final
  acknowledgments line.
- No git write commands were run.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
