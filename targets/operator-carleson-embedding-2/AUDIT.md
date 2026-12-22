Curated by Paata Ivanisvili

# AUDIT — target `operator-carleson-embedding-2` (problem N010; second target after `operator-carleson-curvature`; 22 December 2026, PT)

**Question.** Which positive operator measures μ on the disc embed H²(H) into L²(μ) (Nazarov–Treil–Volberg 1997, Section 4, item 4)? C(μ) is the best constant, Int(μ) the Carleson intensity, d = dim H.

## Claims and what each check covers
The names S1–S10 are those of `blind_statements_A.md`. Level 1: only the statements were known; level 2: also the short hints in `blind_hints_A.md`.
| Claim (constructor's file) | Content | Hostile audit | Blind reconstruction | Status |
|---|---|---|---|---|
| S1 (Theorem 1) | testing on inner columns times kernels suffices, any dimension | VALID | VALID, level 1 | **verified** |
| S2 (Theorem 2(i)) | every family of at most exp(exp(d^{1−ε})) functions loses c_ε log² d | VALID | VALID, level 2 | **verified** |
| S3 (Theorem 2(ii)) | the same for functions Θg, g ∈ H²(ℂ^N): loss (log d/log(N+1))² | VALID | VALID, level 2 | **verified** |
| S4 (Section 3.5, Corollary 2A(b),(c)) | the whole unit ball needs only exp(exp(Cd)) balls; inner functions of low degree | VALID WITH FIX W1 | (a) level 1, (b) level 2: VALID | **verified** |
| S5 (Corollary 2B) | version for dim H = ∞ | VALID | VALID, level 2 | **verified** |
| S6 (Theorem 3) | conditions that do not distinguish μ from its transpose or mirror image lose c log² d | VALID | (a) level 1, (b)–(d) level 2: VALID | **verified** |
| S7 (Theorem 4(i)) | c·Int ≤ A ≤ C ≤ C log(d+1)·A for the adjoint test on boxes | VALID | first part level 1, last inequality level 2: VALID | **verified** |
| S10 (Theorem 5(ii)) | bidisc: the adjoint test on rectangles loses at least c(log D)^{1/2} | VALID | VALID, level 2, with a deterministic measure | **verified** |
| S8 (Theorem 4(ii)) | no small family of direct and adjoint tests loses less than c_ε log d | VALID | **not reconstructed** | **hostile audit only** |
| S9 (Theorem 5(i), Corollary 5A) | bidisc: small families of functions or of open sets lose c_ε log D | VALID | **not reconstructed** (proved there only for functions bounded by 2^{D/32} and for open sets of measure ≥ 2^{−D/16}) | **hostile audit only** |
| Section 3.9 | explicit measure with A ≤ C, C(μ) ≥ c log d | VALID | not given to the reader | hostile audit only; not needed (W2) |
| Remark on reflections in the bidisc | no reflection-invariant condition works | correct, conditional on arXiv:2612.24626 (unrefereed) | not given to the reader | conditional; not on the sheet |

**S8 and S9 are not on the sheet and not in the index.** They stay in `constructor_A.md` with their proofs.

*Sharpness of the factor log(d+1) in S7.* In the statements it is a part of S8. It is on the sheet, because it has a proof of three lines from verified facts: take μ₀ of S6 with K = C(μ₀) ≥ c log² d and Int(μ₀) ≤ C, and add K^{1/2}·dm on a circle outside its support; then A ≤ CK^{1/2} by A(μ₀) ≤ C(μ₀), and C(·) ≥ K. The hostile auditor found this (W2). The blind reader uses the same argument, independently, in his proof of S10.

## Files
| File | md5 |
|---|---|
| `constructor_A.md` | c4e68ee0b5a9e5995b0ee93651e805b1 (049c143bf4ea36f4ee51d04d2bb9bbe5 before the errata; this is the audited version) |
| `audit_hostile_A.md` | 5e5ac8bf9ed97f4e3171b74727716ee4 |
| `blind_reconstruction_A.md` | 682ba820c59ea4d9c72c8c25601b8175 |
| `blind_statements_A.md`, `blind_hints_A.md` | 78b63279ae86365cc5e15ed94c16bc1f, eeb09d35edbdd42de92198ca89cc5bf3 |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | numerics (evidence only) |

## Verdicts
- **Hostile audit A** (05:38–06:16 PT): all theorems VALID; five fixes of wording and credit (W1–W5), no estimate changes. One complete reading with all estimates derived again, and a second reading of the critical steps.
- **Blind reconstruction A** (05:38 PT to 07:12 PT): S1–S7, S10 VALID with complete proofs, no correction of the statements; S8, S9 not reconstructed, with a precise description of what is missing. It opened the hints at 06:10 PT, after a level-1 version was on file.
- *Third reading* (recorder, who is the hostile auditor; 22 December 2026, 08:09–08:12 PT): the blind reconstruction was opened after the verdict of the audit was final. Sections 1–6, 8.1 and 8.2 were checked step by step; no error found. Sections 7 and 8.3 (S8, S9) were read, not checked.
- *Differences between the two proofs.* S2, S3: same idea (random vectors on the arcs of a lacunary tree; Hilbert's inequality for the past, independence for the future); the blind version has simpler constants and an exponential moment bound for a quadratic form in place of Gaussian concentration. S7: the constructor solves ∂̄u = g by an explicit kernel and Schur's test, the blind reader by Hörmander's estimate with the weight log(1/|z|), and he treats the points near the circle by a truncation with an almost orthogonality argument. S10: the constructor takes the random measure of S9 and a second moment estimate; the blind reader an explicit measure (one condition on binary digits at each vertex of a tree) and only first moments.
- *Disclosure of the blind reader:* at 07:06 PT, after his proofs were written, a web search showed him one sentence on Carleson measures on the bidisc that may come from a public copy of this repository; he did not open the source and changed nothing.

## Fixes
W1–W5: in `constructor_A.md`, "Errata after the audit", and on the sheet. W6 (traces and eigenvalues of noncommutative polynomials are only conjugate for μ and μ̄; no theorem is affected) was overlooked in the audit and found by the recorder when he wrote the paper; it is corrected on the sheet and in the errata. W7 (credit): the measures of S2, S3 and S6 are modelled on the example in Goldberg's paper of 2002 (Hilbert's matrix with Rademacher functions), which goes back to Nazarov, Treil and Volberg; found by the recorder at the same time, now on the sheet and in the errata.

## Known / new
- *Known:* c·Int ≤ C(μ) ≤ C log²(d+1)·Int and its sharpness (Nazarov–Treil–Volberg 1997, Katz 1997, Goldberg 2002, Nazarov–Pisier–Treil–Volberg 2002); for dim H = ∞ the embedding for μ and for its transpose are different (Rydhe 2017, Corollary 1.11); the dyadic analogue of the upper bound in S7 (from Blasco–Pott 2010 and Nazarov–Treil–Volberg 1997); trees with two depth-first orders in the bidisc (arXiv:2612.24626) and the reflection argument (Chalmoukis–Dayan 2025). S1 is elementary; its dyadic analogue is testing on bounded functions (Scurry; Hänninen 2017).
- *New as far as we can tell:* S2–S5, the order log² d in S6, the upper bound in S7 for H².

## Status and what stays open
N010 stays **partial**. The source asks for a condition on μ; none is given. What is excluded: symmetric conditions (S6), tests on small families fixed in advance (S2–S5), the adjoint test on boxes (S7 with sharpness). Not excluded: tests on functions that depend on μ. For small families of direct and adjoint tests together see S8 (hostile audit only).

Recorded on the sheet N010, 22 December 2026.

## Addition: the paper, and corrections of credit (22 December 2026, 09:35 PT)
`paper/operator-carleson-embedding` is final (18 pages; both paper audits: ACCEPT WITH FIXES, fatal 0; all statements correct and all proofs complete). It contains S1–S7 and S10. The first paper audit found three claims of credit or novelty that were too strong. They are corrected in the paper and on the sheet, and they correct "Known / new" above:
- **S6, the order log² d is not new in the strict sense.** It can also be obtained from the proof of Rydhe 2017, Corollary 1.11, with Hilbert's matrix and lacunary exponents (complete proof: Remark 6.2 of the paper). New as far as we can tell is the consequence for conditions on μ (S6(c)).
- **Lacunary exponentials in place of the Rademacher functions** (S6, and with random vectors S2 and S3) are not new in this context: Rydhe used them when he transferred the example of Nazarov, Treil and Volberg to H² (Int. Math. Res. Not. IMRN 2018, Theorem 1.3 and Section 4). His measure loses at least c log d. This completes W7.
- **S10:** the construction with the binary tree, two depth-first orders and conditions on binary digits, and both estimates for it, are those of Limani, Perfekt and Rydhe (arXiv:2612.24626, Section 4.1 and Lemma 4.1; unrefereed), not only the numbering. New is the passage to the adjoint test (adding arc length on a torus).
