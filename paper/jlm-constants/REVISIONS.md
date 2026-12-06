# Revisions of `main.tex` in response to AUDIT_paper_1.md and AUDIT_paper_2.md

Both audits: PASS WITH MINOR REVISIONS. Every required change from both reports has been made. No theorem statement and no proof step changed in substance. Numbering of theorems, lemmas and equations is unchanged. Below, "A1-k" is item k of audit 1 and "A2-k" is item k of audit 2.

## Required changes

1. **NSV section numbers (A1-1).** The NSV citations now use the printed section numbers of arXiv:0707.3863:
   - `\cite[\S2.2]{NSV}` became `\cite[\S2.4]{NSV}` ("Operators T_w and shift invariance") in (G1), (A1) and (A2) of §2.1.
   - `\cite[\S2.6]{NSV}` became `\cite[\S2.7]{NSV}` ("Upper bounds for the increment of the argument", where good curves are defined) in Definition 2.1.

   Checked against the subsection order in `data/src/P042/JLM_15.tex`.
2. **Remark 3.2, which constraint limits t_R (A1-2).** The parenthetical "for the long arcs of Section 4 the last term in (b) limits the range of t_R" now reads: for the long arcs, the last term in Lemma 3.1(b) only requires t_R(log R)^5/R → 0, which is weaker than (1.4); the binding constraint on t_R is the cubic term in Step 2 of Section 5.
3. **§6.2, "exact" softened (A1-3).** "the decoupling is exact up to events of probability e^{-ω(a_R)}" now reads "for every fixed η > 0, the total decoupling error exceeds ηt_R only on events of probability e^{-ω(a_R)}".
4. **Shiffman–Zelditch setting (A1-4 and A2-5).** §1.1 now says:
   - the universal constant ζ(3/2)/(8π^{3/2}) appears in [SZ, Thm. 1.1] in the setting of random holomorphic sections of powers of a positive line bundle over a compact Kähler manifold (for instance, random SU(2) polynomials);
   - c_1 is obtained for the GEF in [KN, Thm. 1.4] and [BS, Thm. 1].

   Display (1.2) now ends with a period, so the new sentence starts cleanly.
5. **Ghosh–Nishry Theorem 5.2, "state" not "proved" (A1-5).** §6.4 now reads: "In their survey, Ghosh and Nishry state [GN, Thm. 5.2] that …". It adds that they indicate the result can be obtained by combining their results on the hole event with the approach of [Kri], but do not give the details. The identifier arXiv:1810.03268 was added to the [GN] bibliography entry.
6. **Remark 2.9(b), "at least" (A2-1).** "the shorter arc … contains |j−k|_*−1 of the arcs I_i" now reads "contains at least |j−k|_*−1 of the arcs I_i". The inequality |w_j − w_k| ≥ (2/π)|j−k|_* r is unchanged.
7. **Attribution of the bound on M(λ) (A2-2).** The sentence "Moreover, M(λ) ≃ min(|λ|^4,1), so M is bounded", which is a remark in [NS11] and not part of its theorem, was removed from Theorem 2.3. After the theorem, boundedness of M is now proved directly:
   - M is continuous;
   - s ↦ s^{-3}e^{-x/s} is unimodal with maximum 27e^{-3}x^{-3}, so Σ_{a≥1} a^{-3}e^{-x/a} differs from ∫_0^∞ s^{-3}e^{-x/s} ds = x^{-2} by at most 54e^{-3}x^{-3};
   - hence M(λ) = π^{-1} + O(|λ|^{-2}) as |λ| → ∞.

   The relation M(λ) ≃ min(|λ|^4,1) is now attributed to the remark after [NS11, Thm. 1.1].
8. **Unproved Ghosh–Nishry lower bound in §6.4 (A2-3).** The lower bound for all a ∈ (1,2) is now presented as an assertion that Ghosh and Nishry make without proof. The display with liminf ≥ −2δ³/3 is introduced by "If this assertion is granted, it gives". The parameter b in the point asymptotics is renamed τ in §6.4 and in the point-probability sentence of §1.3, to avoid a clash with the numerical constant b of Lemmas 2.8 and 3.1.
9. **Index set in the Dembo–Zeitouni theorems (A2-4; also A1-7).** A paragraph after Theorem 2.12 explains three things:
   - [DZ, Thm. 2.3.6] is formulated for sequences with speed n, and the remarks following it extend it to continuous-parameter families. [DZ, Thm. 4.2.13] is formulated for families indexed by ε → 0 with speed 1/ε.
   - Both statements and proofs carry over verbatim to families indexed by R → ∞ with speed a_R → ∞, where a_R need not be monotone.
   - Alternatively, the theorems can be applied along an arbitrary sequence R_k → ∞. This suffices for all limits in Theorem 1.1, since every limit superior or inferior as R → ∞ is attained along such a sequence.

   The inaccurate sentence "In [DZ] the theorem is stated with speed 1/ε, ε → 0" was removed. After Theorem 2.11, only the sentence on lower semicontinuity and essential smoothness remains, now citing [DZ, Thm. 2.3.6].

## Optional suggestions adopted

10. **Renamed error term (A1-6).** The error term ρ_R in Step 2 of §5 is renamed ε_R, to avoid a clash with ρ = √(40 log R).
11. **Endpoint α = 1/2 (A2-6).** After Corollary 1.2 a sentence now says: at α = 1/2, where φ(1/2) = 0, the limit in the Nazarov–Sodin question exists by the central limit theorem and (1.2), and equals log P{|ξ| > δ/√c_1} for a standard Gaussian ξ.
12. **Order of the partition proof (audit 2, §5 cosmetic).** The proof of (P1)–(P3) is reordered. (P3), and hence N ≥ L_0 + ℓ, is now proved before it is used in the proof of (P1).

## Optional suggestions not adopted

- **A1-8.** In the ICM quotation the glyph ϕ is kept, because φ (varphi) denotes x e^{-x} I_1(x) in Proposition 2.4. Both audits confirm that the words of the quotation are verbatim.
- **A2-7.** "American Mathematical Society" is kept in [HKPV]. It is a learned society, and both audits find this acceptable.
- **A2-8.** Tsirelson's later series on smooth linear statistics is not added; the audit does not require it.
- **Audit 2, §5 cosmetic.** The deliberately crude bound b_1ηR/(6t_R) in Lemma 4.2 is left unchanged; the audit calls it harmless.

## Compilation

- `latexmk -pdf main.tex` exits with code 0 and produces 16 pages.
- The log has no errors and no warnings: no undefined references or citations, and no overfull or underfull boxes.
- `latexmk -c` was run afterwards.
- In the PDF metadata, Author is "Paata Ivanisvili", and Creator and Producer are empty.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
