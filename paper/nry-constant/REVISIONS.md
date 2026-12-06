# Revisions after the two paper audits

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS and found no mathematical error. All required changes and all optional suggestions have been applied. The theorem, the constant κ = 0.0902865829580702…, and every number stated in the paper are unchanged. Section numbers below refer to the revised paper.

## Required changes

### Audit 1, R1: a general claim about all near-extremal bodies

**Problem.** §1.3 and the caption of Figure 1(a) said that the near-extremal bodies approach the pentagon after rescaling. The paper proves this only for the explicit family of §6.3.

**Fix.** The claim is now restricted to that family:
- §1.3 now reads "Our near-extremal bodies (Section 6.3) are tall. … their left parts approach the pentagon …".
- The caption of Figure 1(a) now reads "The limit shape of the left parts of the near-extremal bodies of Section 6.3 …".

No stability statement is claimed.

### Audit 1, R2: the shear argument is a sketch, not a confirmation

**Fix.** Every passage that presented Remark 8.3 as an independent confirmation now calls it a sketched alternative argument:

- **Abstract.** It now reads: "The computer-assisted step is confirmed independently by a three-dimensional branch-and-bound in ball arithmetic, and we sketch a second argument for the upper bound by averaging over shears."
- **§1.3.** The branch-and-bound is now described as the independent confirmation, and the text notes that it is included with the paper. Remark 8.3 is described as "an alternative argument for the upper bound", which is sketched there. The organization paragraph now says "a sketch of an alternative argument for the upper bound".
- **§5.3.** The former list "(a) branch-and-bound, (b) shear proof" is replaced:
  - One paragraph describes the single independent confirmation by a different method: `branch_bound_1.py` and `branch_bound_2.py`. Both are in `code/` and were re-run.
  - A separate paragraph says that the argument of Remark 8.3 reaches the bound by a different route. It says that `shear_certificate.py` certifies only the final one-variable inequality, that the reduction itself is only sketched, and that "we do not count this argument as a confirmation".
- **Remark 8.3.**
  - Its title is now "An alternative argument by averaging over shears".
  - It now opens: "We only sketch it: several steps below are stated without proof, and the argument is not used elsewhere in the paper."
  - What the programs check is now stated precisely. `shear_algebra.py` checks the identities of the duality step on the generators, including the identity that produces P. `shear_certificate.py` checks z₀ and the positivity of P/(z−z₀)². The text adds "the other steps of the reduction are not checked by computer".
- **The gap noted by Audit 1 (also Audit 2, O7).** The remark applies (8.2) with m = c_a(Q) + κ. It now justifies m ∈ (−1/2, 0) by showing that c_a(Q) ∈ [−1/2, −1/3]. Both bounds come from Chebyshev's inequality:
  - c_a ≥ −1/2 because φ is nondecreasing;
  - c_a ≤ −1/3, for the measure (1+x)dx, because φ(x)/(1+x) is nonincreasing by concavity.
- **Code.** The docstrings of `shear_algebra.py`, `shear_certificate.py` and a comment in `algebra.py` now say "alternative argument" instead of "alternative proof".

### Audit 1, R3 (also Audit 2, O1): what `certificate.py` checks

**Fix (code).** `certificate.py` now asserts, in exact arithmetic, the expanded form of D(t) displayed in the proof of Lemma 5.2:

```python
assert sp.expand(D - (-144*k**2*(1 + t**2)**2 + 96*k*(t**5 - 3*t**4 + t**3 - t**2 + 2) - 16*(1 - t**3)**2)) == 0
```

The assertion passes.

**Fix (text).** §5.3, item 1, now says exactly what is checked: "(5.3), the stated formulas for a, b and β, and the expanded form of D". The opening paragraph of §5.3 now lists "the identities of Step 1" among the algebra verified by `algebra.py`, which is where they are checked.

### Audit 2, R1: Step 2 of `certificate.py` ran in floating point

**Cause.** Three calls of `lower()` passed the integer pair `(0, 0)` as the s-interval. The midpoint `(0 + 0)/2` is then the float `0.0`, and it made every Step-2 bound a float.

**Fix.**
- All three calls now pass `(Fr(0), Fr(0))`: the D″ check on I\*, and the b and D checks in `step2`.
- `lower()` now ends with `assert isinstance(lb, Fr)`, so a floating-point bound can never be returned silently again.
- §5.3 now adds: "the program checks that every range bound it computes is a rational number".

**Verification.** I ran an instrumented copy outside the repository.
- Old code: 841 calls of `lower()`, of which 118 returned floats. These were exactly the Step-2 bounds.
- New code: all 841 bounds are `Fraction`s.
- The exact smallest certified bounds are D″ ≥ 15.72 on I\*, D ≥ 2.978·10⁻⁴, b ≥ 0.3346, β ≥ 5.941·10⁻⁴ and 12α − β² ≥ 7.725·10⁻⁶. These are the margins stated in §5.3.

**Re-run of all programs.** Every program in `code/` was re-run after its last edit, and every `*_output.txt` was regenerated and compared with the previous outputs.

| program | exit | output compared with the previous one |
|---|---|---|
| `certificate.py` | 0 | byte-identical |
| `algebra.py` | 0 | byte-identical |
| `example.py` | 0 | byte-identical |
| `shear_algebra.py` | 0 | byte-identical |
| `shear_certificate.py` | 0 | identical except one line, changed on purpose (Audit 2, O4) |
| `branch_bound_1.py` | 0 | identical except the timing line, which now reports CPU time (Audit 1, C2) |
| `branch_bound_2.py` | 0 | identical except the timing line, which now reports CPU time (Audit 1, C2) |
| `certificate_tests.py` (new) | 0 | new output (Audit 1, C1) |

The branch-and-bound box counts are unchanged:
- `branch_bound_1`: 113,105 rest boxes, 1,929 slab boxes and 32 boxes in B.
- `branch_bound_2`: 143,665 certified boxes, 2,532 discarded and 64 in B.

Every output and every claim in the paper is unchanged. The appendix now prints the output of `certificate.py` directly from `certificate_output.txt` with `\lstinputlisting`, so the printed copy cannot drift from the file.

## Optional suggestions applied

### Audit 1

- **C1. Shipped tests.** The new program `code/certificate_tests.py` runs `certificate.py` from its source and does two things:
  - It checks that the three mutations named in §5.3 make the certificate fail (κ − 10⁻⁴, D − 10⁻³ and β − 1/20), while the unmodified certificate passes.
  - It compares each of the 841 range bounds with exact values of the polynomial: at the corners (with k = K_L and k = K_H) and at 150 random rational points per box (with random rational k ∈ [K_L, K_H]). That is 132,878 evaluations, with no violation. In 2 cases the value equals the bound exactly, at corners where the Taylor bound is sharp.

  §5.3 now describes this program, replacing the former "121,500 random points". It is also listed in the appendix table.
- **C2 / Audit 2, O9. Running times.**
  - The times are now CPU times, with the note "processor times on our machine … only indicative".
  - The table entries are 1 s, 10 s, 1 s, <1 s, 30 s, 30 s, 1 s and 2 s, as measured.
  - §1.3 says "a few seconds", and §5.3 says "about one second of processor time" and "about half a minute of processor time".
  - The branch-and-bound programs now print `time.process_time()`.
  - The `certificate.py` docstring now says "(a few seconds)".
- **C3.** "Exact computation (example.py) gives" now reads "Rigorous enclosures computed by example.py give" (§6.3).
- **C4.** "checked numerically" now reads "checked by the computation, in exact rational arithmetic" (end of §5.2).
- **C5 / Audit 2, O5.** "three explicit polynomials in two variables" now reads "a few explicit polynomials in one or two variables on explicit intervals and rectangles" (§1.3).
- **C6.** The abstract now reads "approached by the left parts (hexagons) of tall, sheared admissible heptagons".
- **C7.** Remark 8.1 now reads "among the functions h that vanish on (−1, −t\*), this is the largest one allowed by the condition that w + h be nonincreasing".
- **C8.** Definition 3.1 no longer lists "w nonincreasing" as a separate condition. It now notes "(hence w = (w+h) − h is nonincreasing)".
- **C9 / Audit 2, O8.** §5.3 now explains how `branch_bound_1.py` works:
  - It uses the coordinates m = s(1−t), t and g = c/(1−m), and the polynomial (1−t)Φ. That polynomial vanishes on the segment {m = 0, t = 1}, which is the image of the face {t = 1}.
  - For m ≤ 2⁻¹¹ it certifies (1−t)Φ = (1−t)Φ₁ + mΦ₂ with Φ₁, Φ₂ > 0 (the "slab" boxes).
  - This gives Φ ≥ 0 on F ∩ {t < 1}, and hence on F by continuity.
- **C10 / Audit 2, O2.** In NRY's source, `**` is the first numbered equation of an amsart document with global numbering. §1.1 now says "(numbered (1) in the arXiv version of [NRY])".
- **C11.** The preamble now has `\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi`, which removes the TeX engine banner from the PDF metadata. The PDF metadata now contains only the title and the author.

### Audit 2

- **O3.** The appendix now gives the software versions used (Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0, python-flint 0.9.0). It also notes that `algebra.py` calls the Galois group routine of recent SymPy versions as a cross-check.
- **O4.** In `shear_certificate.py`, the docstring wrongly said "Descartes: one positive root"; S has 3 sign changes.
  - The docstring now cites a Sturm count.
  - The program now asserts `count_roots(0, None) == 1`.
  - The program now prints "positive roots of S (Sturm count): 1" in place of the Descartes line.
- **O6.** The claim about the height is now precise. In §1.3 and Remark 3.3, J₀ is said not to involve the height, and "of the constraints that the height imposes on (w, h)" only h > 0 is kept.
- **O10.** §6.4 now notes that Dedekind's theorem in [La] is stated for monic polynomials. It is applied to 360⁵S(k/360), which is monic, has the same splitting field and discriminant 360²⁰·disc(S), and has the same factorization patterns modulo 13 and 23. I checked these claims symbolically.

## Compilation

`latexmk -pdf` exits 0 and produces 14 pages. The log has no errors, warnings, undefined references, or overfull or underfull boxes. The four-line output listing is kept on one page. I then ran `latexmk -c`.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
