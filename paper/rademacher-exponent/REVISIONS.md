# Revisions — paper/rademacher-exponent

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH FIXES)

Every required fix of both audits is applied; no optional suggestion that changes content was taken. Page count unchanged (16 pp.).

| Fix | Location | Change |
|---|---|---|
| Audit 1 S1 | Abstract | Added: "Thus the optimal power κ* in this inequality satisfies 2 ≤ κ* ≤ 4; its exact value remains open." |
| Audit 1 S1 | §1.2, end of the paragraph after Corollary 1.2 | Added: "The exact value of κ* remains open; see Section 8." |
| Audit 1 P1 = Audit 2 S1 | §1.3, last sentence | Now: "Since Theorem 1.3 is sharp up to the constant, the bad subspace for the threshold ½μ(E) cannot in general be taken smaller, and within this scheme a further improvement has to come from a larger gain per step or a cheaper step; this is discussed in Section 7." |
| Audit 2 M1 | §1.5 "The bounds 2 ≤ κ* ≤ 6" (also used in Remark 7.6(iii)) | f_N = Σ_{\|n\|≤N} a_n φ_{2n} = Σ ξ_{2n} a_n e(2nθ), with the note "(in [NNS] the sign at the frequency 2n is written ξ_n)"; X_N is the event ξ_{2n} = 1 for all \|n\| ≤ N. μ(E_N), ‖f_N‖ and the ratio are unchanged ((ξ_{2n}) has the law of (ξ_n)). |
| Audit 2 C1 | §1.5 "Tools" | "bounds of this kind for real subspaces appear, for example, in [TV, Lemma 2.2] (the distance from a random sign vector to a fixed subspace, proved there with Talagrand's convex-distance inequality; see [Ta]) and in [RV, Corollary 3.1], where they are deduced from the Hanson–Wright inequality." (no priority claim; no "projection lemma") |
| Audit 2 C1 | Remark 3.6 | "For real subspaces, concentration of the norm of such projections around √d (equivalently, of the distance to the orthogonal complement) is proved in [TV, Lemma 2.2], by means of Talagrand's convex-distance inequality (see [Ta]), and in [RV, Corollary 3.1], ..." |
| Audit 2 P1 | After the proof of Lemma 7.3 | "need not be preserved by the step, so the lemma cannot be iterated as it stands." |
| Audit 1 (STATUS) | `STATUS.md` | The claim "the abstract says this" is now true; md5 values and the audit record updated. |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 c574e09b60128e598950c026fe1cf650; `main.pdf` md5 79d41c836bcb14544c94456786dc4ac1.
