# Revisions — paper/tsirelson-moderate

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH FIXES)

Every required fix of both audits is applied (merged where both address the same passage); no theorem, proof or constant changed. 15 pp.

| Fix | Location | New text (summary) |
|---|---|---|
| Audit 1 C2 = Audit 2 C1 | §1.1 | "We quote the passage from pages 8–9 of the arXiv version of [NS10]" |
| Audit 1 C1 = Audit 2 C2 | §1.3 | "It has been used by Rivera and Vanneuville [RV19] to compare nodal sets of Gaussian fields with nodal sets of fields with independent parts; the earlier quasi-independence estimate of Beffara and Gayet [BG17], for the signs of a Gaussian field at finitely many points, was obtained by a total-variation bound instead." |
| Audit 1 P1 | Abstract, last sentence | "All constants are effective, but the error bound is informative only for λ astronomically close to 0." |
| Audit 1 P1 = Audit 2 P1 | §1.2 | "The constants λ₀, r₁ and C are explicit (Section 5); C is very large and λ₀ is small (Remark 8.1)." |
| Audit 2 P2 | Remark 8.1, first sentence | "All constants in the proof are explicit; the constant C is very large and λ₀ is small." |
| Audit 1 M1 = Audit 2 P3 | Remark 8.1 | "… certifies a relative error of at most 3% in Theorem 1 for \|λ\| ≤ 7·10⁻²⁵ (and all r ≥ 38), but not for \|λ\| ≥ 7.1·10⁻²⁵." (the earlier 5.6·10⁻²⁵ was a grid point, and "only" was false) |
| Audit 1 M1, C1 | `STATUS.md` | the 3% threshold, the [BG17] credit, md5 values and the audit record updated |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 94f51e1b4918b052832beadaa7f03975; `main.pdf` md5 c94f4001f50685b806638e0fef3f5413.
