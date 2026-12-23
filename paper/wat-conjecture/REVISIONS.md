# Revisions — paper/wat-conjecture

## Revision 1
Revision 1 responds to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, both PASS WITH FIXES. Every required fix of both audits is
applied:
- audit 1: C-1 to C-6 and P-1 to P-6;
- audit 2: M1 and C1 to C4.

Where both audits address the same passage, the two replacement texts are merged; the table says which text was used. Four
optional suggestions that change only wording were also taken; they are listed separately. No optional suggestion that
changes content was taken.

Unchanged: title, author line, acknowledgment, theorem numbering, 12 pages. Locations give the compiled numbering and the line
numbers of revision 1 of `main.tex`. Inside table cells `\|` stands for `|`.

Build: three pdflatex passes, with no errors, no warnings (the three hyperref warnings are gone), no undefined references and
no overfull boxes. The same three underfull boxes remain in bibliography entries (badness 1117, 2035, 1242). Auxiliary files
were removed.
- `main.tex`: md5 6513adb26ac2bb355ad99d88e55bae03 (was c045b9bd289e06dec322ae5cc7604024);
- `main.pdf`: md5 24e420ded2d86535b487fb813b14fa59 (was d29c7ab1d52c2e3bf102b13ecca8d554).

### Required fixes
| # | Audit and item | Location | New text (in brief) |
|---|---|---|---|
| 1 | Audit 1 C-2 + audit 2 C1 | §1.2 (l. 91) | [NS, Proposition 2.3] now reads: the conjecture holds when \|φ\| = 1 "on an open set V ⊂ 𝕋 across which φ continues analytically and \|φ\| < 1 a.e. on 𝕋 ∖ V". This is audit 1's text, which contains audit 2's "open set V ⊂ 𝕋". The words "open arc" and "up to a null set" are gone. |
| 2 | Audit 1 C-2 + audit 2 C1 | Remark 4.6(a) (l. 286) | "continues analytically across an open set V ⊂ 𝕋" (the two texts are identical). |
| 3 | Audit 1 C-1 + audit 2 C2 | §1.2 (l. 91) | "Rotations other than the identity are not WAT [NS, §2, Remark (c)]; the identity is trivially WAT with symbol 1, since S^{*n}S^n = I." This is audit 1's text; audit 2's "being Toeplitz" gives the same reason. Symbol 1 is no longer attributed to Remark (c). |
| 4 | Audit 1 C-3 + audit 2 C3 | §1.2 (l. 91) | "… WAT with symbol 0 [NS, Proposition 2.1]; here \widehat{φ^n}(n) = φ′(0)^n, since φ^n = z^n(φ/z)^n." (the two texts are identical). |
| 5 | Audit 1 C-3 + audit 2 C3 | Remark 5.6 (l. 363) | "compare [NS, Proposition 2.1]; here \widehat{φ^n}(n) = g(0)^n = φ′(0)^n." This is audit 1's text, which contains audit 2's; g = φ/z is defined in the remark. |
| 6 | Audit 1 C-3 + audit 2 C3 | Example 7.2(a) (l. 411) | "here c_n = φ′(0)^n, since φ^n = z^n(φ/z)^n; compare [NS, Proposition 2.1]." This is audit 2's text, which contains audit 1's. |
| 7 | Audit 1 C-4 + audit 2 C4 | §1.2 (l. 91) | Merged text: "[Sh2] showed that every composition operator is mean asymptotically Toeplitz in a stronger sense: for every α > 0 the (C, α) means of S^{*n}C_φS^n converge in the strong operator topology, and for a non-rotation the diagonals tend to 0 in the Cesàro (C, α) sense (see [Shy, §1]). The proof of [NS, Theorem 2.2] also shows that, for a non-rotation, the Cesàro means of \|\widehat{φ^n}(n−k)\|² tend to 0 (see [Shy, (2)] and [AK2, (1.2)])." The "in particular" is gone. The mean-square statement is credited to the proof of [NS, Theorem 2.2], with Shayya's (2). Audit 1's words "by Wiener's theorem" are left out, because the preceding sentence already says that this proof uses Wiener's theorem. |
| 8 | Audit 1 C-5 | (F5), §2.3 (l. 146) | "(Theorem 2.33 of [Fo] holds on any finite measure space; Exercise 2.44 treats functions on an interval, and the circle case follows by parametrizing 𝕋 …)" (exact text). |
| 9 | Audit 1 C-6 | §1.2 (l. 91) and §1.4 (l. 118) | No change of text: [Sh3, p. 137] is now verified and kept. Checked against the publisher's free offprint on the author's web page, which carries the published pagination 117–139. P. 137 reads: "I conjecture that in this result the requirement that ϕ fix the origin can be dropped, i.e., that every composition operator not induced by a (non-identity) rotation is weakly asymptotically Toeplitz, with "weak asymptotic symbol" equal to zero. This proble[m], too, appears to be open." Audit 2 (§4) found the same. Recorded in `STATUS.md`. |
| 10 | Audit 1 P-1 (audit 2 optional P1) | Appendix A, heading (l. 506) | `\subsection*{The family \texorpdfstring{$S_w$}{S\_w}}` (exact text); the build has no warnings. |
| 11 | Audit 1 P-2 | Proof of Lemma 5.2 (l. 312) | "with the branch w^{π/α} = \|w\|^{π/α} e^{iπ arg w/α}, −ε < arg w < α + ε," replaces "the principal power" (exact text). |
| 12 | Audit 2 M1 (settles audit 1 P-3) | Example 7.5 (l. 435) | "Blaschke product" is kept, and audit 2's sentence is added after the Jensen argument: "The singular inner factor of B is also that of R_K = B/P_K, since P_K is a finite Blaschke product, so its value at 0 has modulus at least R_K(0); since R_K(0) → 1, this factor is trivial. The zeros of B are …" (exact text). This proves the claim that audit 1 P-3 found unproved, so audit 1's alternative wording ("an inner function") is not used. |
| 13 | Audit 1 P-4 | Remark 5.5(i) (l. 353) | "it is a bound for each such compact subset of the source circle." (exact text). |
| 14 | Audit 1 P-5 | §1.4 (l. 118) | "The reduction to absolute continuity is due to Nazarov and Shapiro [NS]; Lemma 3.1 and Corollary 3.2 only recall it." (exact text). |
| 15 | Audit 1 P-6 | §9, "Rates" (l. 474) | "By Proposition 7.1, the decay is exponential unless the closed set {β ≤ 1} is nonempty, and Remark 7.6 …" (exact text). |

### Optional suggestions taken (wording only)
| # | Audit and item | Location | New text (in brief) |
|---|---|---|---|
| 16 | Audit 1 O-3 | §7, after Example 7.2 (l. 416) | "So the decay is exponential unless the closed set {β ≤ 1} is nonempty." Same wording as fix 15, so that the overstatement does not survive in §7. |
| 17 | Audit 1 O-1 | §8, after Proposition 8.1 (l. 469) | Gessel's weight is renamed H, because ψ = ζ̄φ in this paper: "the case H ≡ 1, R = φ of … [x^n] H(f)/(1 − xR′(f)) = [t^n] H(t)R(t)^n for f = xR(f) (Gessel writes ψ for H)." |
| 18 | Audit 2 P2 | §9, Shayya's conjecture for d = 1 (l. 482) | "(after the change of variables x ↦ −x if necessary, which replaces f(x) by f(−x) and ν by −ν, f is …" (exact text). |
| 19 | Audit 2 P3 | Example 7.2(b) (l. 413) | "so β(ζ) < ∞ as in Remark 4.6(a), and β(ζ) = \|S_w′(ζ)\| …" (exact text). (F2) assumes β(ζ) < ∞, and this is now shown before (F2) is used. |

### Optional suggestions not taken
- Audit 1 O-2 (a rigorous bound for max_{\|z\|=0.8}\|G\| in Appendix A): it adds a new statement.
- Audit 1 O-4 (citing [Shy, (3)] and [AK2, (1.4)] instead of [Shy, AK1, AK2] in open question 3): it changes the citations. Audit 2
  (§3, item 12, and §4) verified the claim for all three works, including [AK1] (constant log(16/\|φ(0)\|²)).
- Audit 1 O-5 (renaming the Möbius map T in Lemma 5.2): cosmetic.
- Audit 1 O-6 concerns `STATUS.md`, not the paper. It is done there: md5 values, build line, and the audits' evidence for the
  book theorem numbers.

## Revision 2 (after both re-reviews of revision 1 passed)

| Point | Location | Change |
|---|---|---|
| Audit 2 re-review, optional (pre-existing) | Proof of Lemma 5.2 | "and, since επ/α < π/2, it maps the rest of the sector into the closed lower half-plane minus [0, ∞) ∪ {−i};" and "the closed lower half-plane minus [0, ∞) ∪ {−i} into" (the pole −i of the Cayley map is avoided) |

No statement, constant or label changed. `main.tex` md5 cca3860f5ae7031871596cc5811f6983; `main.pdf` md5 899052b98d2a2cdb37ce8d7ff8375924 (12 pp.).

## Revision 3 (22 December 2026, 17:28 PT; a credit)

| Point | Location | Change |
|---|---|---|
| Outdated sentence | Section 8, last sentence | Old: "By (d), Theorem A is equivalent to the absolute continuity of σ; we do not know a direct proof of this." New: "By (d), Theorem A is equivalent to the absolute continuity of σ; a direct proof is given in [Kr] (22 December 2026, not refereed, not checked by us)." |
| Acknowledgments | last section | the standard sentence of this project |
| New reference | Bibliography | [Kr]: A. Kravatskiy, note of 22 December 2026, 04:18 PT (entry as on the sheet of problem N166) |

No statement, constant or label changed. `main.tex` md5 6212c3aaa67f94febee4f67d46468ce5 (was cca3860f5ae7031871596cc5811f6983); `main.pdf` md5 6c59369d8ac06139301b6cc4c197eced (12 pp.).
