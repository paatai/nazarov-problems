# Referee report (Auditor #2)

**Paper.** *The best constant in an auxiliary inequality of Nazarov, Ryabogin and Yaskin on centers of mass*
(`paper/nry-constant/main.tex`, `main.pdf`, code in `paper/nry-constant/code/`).
**Cited source.** F. Nazarov, D. Ryabogin, V. Yaskin, arXiv:2305.15646 (TeX in `data/src/P139/`).

## VERDICT: PASS WITH MINOR REVISIONS

I found no mathematical error. I checked every statement and proof line by line and reproduced each key step independently: the exact algebra, the explicit heptagon, the lifting identity, the moment reduction, the maximum of J, numerical optimization over polygons and over the wide-limit problem, and the shear argument. All seven programs reproduce their shipped outputs. The theorem answers the quoted suspicion of NRY in exactly their setting. The paper compiles cleanly, its citations are correct, and the writing rules hold.

There is one required change. The paper says the certificate uses exact rational arithmetic with no rounding, but part of it actually runs in floating point. The fix touches three lines of code and does not affect the result.

### Required change

**R1. `code/certificate.py` does Step 2 of Lemma 5.2 in floating point.** This contradicts §5.3 (main.tex line 410: "The certificate uses exact arithmetic only … the rational numbers of the Python standard library for all range bounds, so no rounding occurs") and the docstring on line 3 of `certificate.py`.

- **Cause.** Lines 77, 82 and 84 pass the s-interval to `lower()` as the Python integer pair `(0, 0)`. Inside `lower()`, the midpoint is computed as `sc = (box[0][0] + box[0][1])/2`. With integers this is `0/2 = 0.0`, a `float`, because `/` is true division. That float then propagates through `s - sc` into the whole Taylor form.
- **Extent.** I instrumented `lower()`. It is called 841 times. 118 calls return a `float`, and these are exactly all the Step-2 bounds: D'' on the 64 pieces of [t_L, t_R], plus b and D on the remaining pieces. The other 723 calls, all from Step 3, return `Fraction`s.
- **Fix.** In the three calls on lines 77, 82 and 84, replace `((0, 0), ` with `((Fr(0), Fr(0)), `:
  - line 77: `lower(cD2, ((Fr(0), Fr(0)), (tL + (tR - tL)*i/64, tL + (tR - tL)*(i + 1)/64)))`
  - line 82: `lower(cb, ((Fr(0), Fr(0)), (t0, t1)))`
  - line 84: `lower(cD, ((Fr(0), Fr(0)), (t0, t1)))`

  The `(0, 0)` on line 69 is a dictionary key and is harmless. Optionally, add `assert isinstance(result, Fr)` inside `lower()` to prevent a regression. Then regenerate `certificate_output.txt` and recompile, since Appendix A prints the file through `\lstinputlisting`.
- **Effect of the fix.** I applied exactly this three-line change in a temporary copy. All 841 range bounds become exact `Fraction`s, and the output is byte-identical to the shipped `certificate_output.txt`. The smallest certified Step-2 margins are D ≥ 2.98·10⁻⁴, b ≥ 0.335 and D'' ≥ 15.7, far above any double-precision error. The two independent Arb certificates also cover this step. So the theorem is not in doubt, but as shipped the exactness claim is false. Either fix the code (preferred) or correct the claim.

### Recommended (optional) changes

- **O1.** §5.3(1) says `certificate.py` "checks the formulas in the proof of Lemma 5.2". It never checks the expanded form of D(t) printed there; it only uses D := 96κa − b². The expanded formula is correct (I checked it symbolically). Add `assert sp.expand(D - (-144*k**2*(1+t**2)**2 + 96*k*(t**5-3*t**4+t**3-t**2+2) - 16*(1-t**3)**2)) == 0` right after `D` is defined; I tested that this assertion passes.
- **O2.** In the arXiv version as compiled, NRY print (\*\*) as inequality **(1)** and the final inequality as **(2)**. "(\*\*)" is only their internal LaTeX label. Add "(inequality (1) in [NRY])" next to the display of (\*\*) (main.tex lines 67–69) so readers can find it in NRY. The quoted passage begins after NRY's equation reference, so the quote itself is verbatim.
- **O3.** State the software versions. Everything here was reproduced with Python 3.12.3, SymPy 1.14.0 and python-flint 0.9.0. `algebra.py` needs `Poly.galois_group`, which requires a recent SymPy.
- **O4.** The docstring on line 11 of `shear_certificate.py` says "(Descartes: one positive root)". The program's own output reports **3** sign changes, so Descartes' rule does not give uniqueness. Uniqueness comes from the Sturm counts (`certificate.py` line 34, `algebra.py` line 59, `shear_algebra.py` line 78). Correct the docstring.
- **O5.** §1.3 (line 150) speaks of "positivity of three explicit polynomials in two variables". In fact Step 2 concerns the one-variable polynomials b, D and D'' in t, and Step 3 the two-variable polynomials β and 12α − β². Suggested wording: "positivity of a few explicit polynomials in one or two variables".
- **O6.** §1.3 (line 150) says "the height of Q enters only through the strict inequality h > 0", and Remark 3.3 (line 244) says "The only trace of the height is the inequality h > 0". Both are informal. For fixed ℓ the lifted pairs form a proper subset of {(w,h) ∈ 𝒞 : h > 0}: for example, pointwise h ≥ √(ε² + w²/4) − w/2, since w = u − λ. The statements actually used, Lemma 3.2 and Proposition 4.3(b), are correct. Consider "essentially only through …".
- **O7.** Remark 8.3 applies (8.2) with m := c_a(Q) + κ, which requires m ∈ (−1/2, 0). Add the one-line reason: φ is concave and nondecreasing, so c_a(Q) ∈ [−1/2, −1/3], and hence m ∈ [−1/2 + κ, −1/3 + κ] ⊂ (−1/2, 0).
- **O8.** §5.3(a) says the programs "certify Φ > 0 away from a small box". That is incomplete for `branch_bound_1.py`. Its cube coordinates create a degenerate segment {m = 0, t = 1} on which the transformed Φ vanishes, and near it the program instead certifies Φ = (1−t)Φ₁ + mΦ₂ with Φ₁, Φ₂ > 0 (1,929 "slab" boxes). Mention this in half a sentence.
- **O9.** The quoted running times (about 1 s, 40 s and 30 s) depend on the machine. Here I measured 0.9 s, 28.9 s and 27.8 s of CPU time, and 2–3 s, 74 s and 82 s wall time on a loaded machine. Write "on our machine".
- **O10.** Lang's reduction theorem [La, VII §2] is stated for monic polynomials. A short note on the standard reduction to the monic polynomial 360⁵·S(k/360) would help; it is valid because 360 is prime to 13 and 23.

---

## (1) Correctness, line by line

- **§1–2 (setting, the class 𝒬, Lemmas 2.3–2.4).**
  - Checked the conventions for one-sided derivatives at x = 0, and the equivalence of property (c) of Definition 2.2 with the slope condition at E₀.
  - Checked the construction of the right part in Lemma 2.4(b): the point p = (1, y_p) lies strictly between the extended lines, so the polygon is admissible.
  - Checked that left parts of general normalized convex bodies, vertical sides allowed, lie in 𝒬.
  - The 1/12 example (the quadrilateral with vertices (−1,0), (0,±ℓ/2), (1,0)) gives c_p − c_a → −1/4 + 1/3 = 1/12. Correct.
- **§3 (lifting, Lemma 3.2).**
  - Re-derived the length element √(1+U'²) + √(1+L'²) = ℓ(w + 2h), the monotonicity of (w, h), and w ≥ (U−L)'₋(0)/ℓ ≥ 0.
  - Derived the identity c_p − c_a = J₀(w,h) = (−A + 2X)/(2 + 2H) − M/A by hand.
  - Numerically, on 16,465 random piecewise-linear Q ∈ 𝒬 of random heights, the largest discrepancy was 3.9·10⁻¹⁶.
- **§4 (moment reduction).**
  - Lemma 4.1: μ_f = μ_w − μ_h|₍₀,₁₎ ≥ 0 and τ ≤ 2(1 − A). Moving the free mass to r = 1 gives J₀ ≤ Ψ(n'). Correct.
  - Lemma 4.2: the upper principal representation, with p(r) = (r−1+t)²(r−1) ≤ 0 on [0,1], is correct, including the degenerate case m₀ − 2m₁ + m₂ = 0.
  - Proposition 4.3(a): checked.
  - Proposition 4.3(b): checked that P_ℓ(s,t,c) ∈ 𝒬, that u ≡ s + c and λ = s·1₍₋ₜ,₀₎, and that 0 < h ≤ ε on (−1,−t) and s ≤ h ≤ s + ε on (−t,0).
  - Formula (4.4)/(4.6) for J: SymPy and numerical checks.
  - Chain test: on the same 16,465 random Q, the chain J₀ ≤ Ψ(n') ≤ J(s,t,c) ≤ κ with (s,t,c) ∈ F had **0 violations**.
- **§5 (the final inequality).**
  - Lemma 5.1: an independent SymPy computation reproduces p₆, σ, q, κ = q(t*), the resultants and S. S has exactly one positive root (Sturm count).
  - Lemma 5.2: reproduced Φ = κ·Den − Num = α + βc + 3c² with α = as² + bs + 24κ, and D = 96κa − b² together with its expanded form. Checked D(t*) = D'(t*) = 0 and the logic of Steps 1–3.
  - Direct numerical maximization of J over F (a grid followed by local refinement) gives 0.090286582958070, attained at (s*, t*, 0) = (1.0500151…, 0.2228210…, 0). This agrees with κ to 15 digits.
- **§6 (proof of Theorem 1.1).**
  - The upper bound (§6.1) and non-attainment (§6.2) follow correctly from h > 0 and the uniqueness in Lemma 5.2.
  - §6.3: checked the slopes, the convexity, the parallel lines y = sℓ(x+t) and y = sℓ(x+t) + ℓ, and the bound |ΔA|, |ΔM| ≤ δ.
  - §6.4 (S₆): the discriminant is 2¹²·3⁵·31⁴·160621³. The factorization pattern is (1,5) mod 23 and (1,2,3) mod 13, which gives double transitivity plus a transposition, hence S₆. Correct.
- **§7 / Corollary 1.2, recomputed exactly.** The left part of Ω₁ is the hexagon with vertices (−1,10), (−99/100,0), (−1/5,0), (0,20), (0,120), (−99/100,21).
  - Area = 679/10.
  - c_a = −79301/203700.
  - c_p = −0.300555747967259797239180982457…
  - c_p − c_a = 0.08874714844903868091… > 1/12 + 0.0054.

  This agrees with main.tex line 467 to every printed digit, and the paper's rational square-root brackets check out exactly. Ω₁ is admissible: convex, no vertical side, projection [−1, ω] with ω > 0, maximal chord ℓ(0) = 100 at x = 0. The near-extremal gaps were recomputed independently in 60-digit arithmetic. For the heptagons at (s*,t*) with δ = 1/ℓ they are 1.4085·10⁻³, 1.4359·10⁻⁴, 1.4386·10⁻⁵ and 1.4389·10⁻⁷ at ℓ = 10², 10³, 10⁴, 10⁶. For the pentagons the gap is 0.09875/ℓ. All match line 446.
- **§8 (remarks).**
  - Remarks 8.1 and 8.2: checked.
  - Remark 8.3: the sketch can be reconstructed. (8.1) is a Cauchy–Crofton identity. (8.2) follows from Stieltjes integration by parts using e and e + 2φ'. Duality over the generators 1 and 1 + min(x,σ), with η = 1/2 − κ/z, reduces the problem to P(z) ≥ 0 on [2κ/(1−2κ), 1/2].
  - Exact check: disc_z P = 2¹⁵·3⁶·κ⁸·S(κ), with the double root at z₀ = 0.40433978870875…
  - Numerically, (8.2) and (8.3) hold on random profiles and are tight at the extremal configuration.

**Numerical stress tests of the main inequality, all independent of the paper's code.**

- 60,000 random admissible polygons: the maximum of c_p(0) − c_a(0) is 0.089127, below κ = 0.0902866.
- Local optimization over polygons in 𝒬 with up to 6 pieces, at ℓ = 10², 10³, 10⁴, 10⁵: the best values are 0.0895375, 0.0901879, 0.0902767 and 0.0902856. All are below κ, and κ − best ≈ 0.0987/ℓ, which is the pentagon constant stated by the paper.
- Direct optimization of J₀ over step-function pairs (w, h) in the wide-limit class, with no moment reduction: the maximum is 0.0902605 with 20 steps and 0.0902865639 with 45 steps (κ − max = 1.9·10⁻⁸). The values approach κ from below and never exceed it.

## (2) Computer-assisted part: reproducible, and rigorous after R1

All programs were run in a temporary copy, `/tmp/referee2_nry_q7x3/nry-constant/code`.

| program | arithmetic | result |
|---|---|---|
| `certificate.py` | SymPy plus `Fraction` (except Step 2, see R1) | output identical; 0.9 s CPU |
| `algebra.py` | SymPy, exact | output identical (critical-point equations, resultants, S₆) |
| `example.py` | exact | output identical |
| `branch_bound_1.py` | Arb, 120 bits | output identical; 113,105 + 1,929 slab + 32 boxes; minimum certified lower bound 4.9·10⁻¹⁰ |
| `branch_bound_2.py` | Arb, 120 bits | output identical; 143,665 certified + 2,532 discarded + 64 boxes; small box B certified |
| `shear_algebra.py` | SymPy, exact | output identical |
| `shear_certificate.py` | Arb, 300 bits, plus `fmpq` | output identical; P/(z−z₀)² > 0 with minimum about 0.0328 |

- **Soundness of the Taylor forms in `lower()`.** The κ-dependent coefficients are enclosed over [K_L, K_H] with K_H − K_L < 10⁻⁴⁸, using endpoint min/max; this is valid because κ > 0. The bound lo₀₀ − Σ max|·| r_s^a r_t^b is a valid lower bound.
- **Interval for t\*.** It comes from sign changes of p₆, which is monotone on [0,1]. The bound q(t_L) < κ < q(t_H) holds because q has positive coefficients.
- **Robustness tests.** The paper's mutation tests are replicated: lowering κ by 10⁻⁴, D by 10⁻³ or β by 1/20 each makes certification fail. The paper's random-point test is replicated with 126,150 points and no violation.
- **Arb programs.** Both use mean-value forms with interval gradients. On the small box they certify that the Hessian is positive definite and that ∂_cΦ > 0, using the exact facts Φ = 0 and ∇Φ = 0 at p\* (Lemma 5.1). Both are rigorous.

The only defect is R1.

## (3) The suspicion, and the setting of (\*\*)

I compiled NRY's TeX (after dropping the unused `ulem` package) and compared the quotes.

- The setting quote in main.tex lines 61–65 is NRY §3, "Outline of the proof of the upper bound", verbatim. It includes: no vertical sides, projection [−1, ω] with ω > 0, and the cross-section length ℓ(t) maximal at x = 0.
- The suspicion quote in line 72, "by itself is not sharp … we suspect that the best value is actually 1/12. However, …", is verbatim from NRY §3, where it follows "Note that (1)".
- Definition 2.1 (admissible polygons) and c_p(0), c_a(0), including E₀ in the boundary, match NRY's setting exactly.
- Theorem 1.1 answers the suspicion. The best constant is κ = 0.0902865829…, not 1/12; it is not attained; and Corollary 1.2 gives an explicit admissible heptagon with c_p − c_a > 1/12 + 0.0054.
- See O2 for NRY's printed equation numbers.

## (4) Citations

- [NRY]: Discrete Comput. Geom. 73 (2025), no. 4, 1016–1036; arXiv:2305.15646. Correct.
- [MTY]: Math. Ann. 390 (2024), no. 1, 1155–1169. Correct.
- [MRTY]: arXiv:2611.11635. Correct.
- [Jo], Arb: IEEE Trans. Comput. 66 (2017), no. 8, 1281–1292. Correct.
- [KS], [KN], [La] (GTM 211, Ch. VII §2), [Sa] and [CFG] are standard and correctly described. Publishers are omitted, consistent with the no-company-names rule.
- "[NRY, Section 3]" is the right location.

## (5) Writing rules

- The author is "Paata Ivanisvili" only: `\author`, the PDF metadata, and no other address, thanks or email lines.
- The only company names in the source, the PDF text and all code files are in the final acknowledgment line, which reads exactly "This work was done with Grok Bot and Cursor agents." (line 515).

## (6) Compilation

`cp -r` to `/tmp`, then `latexmk -pdf`. The build is clean: 13 pages, with no errors, warnings, undefined references or overfull boxes in the log. The text is identical to the shipped `main.pdf` (pdftotext comparison).

---

## Re-review of revised version

### FINAL VERDICT: PASS

The required change R1 is done correctly. `certificate.py` now runs Step 2, and every other range bound, entirely in exact rational arithmetic. All eight programs reproduce their stored outputs, and the theorem, the constant and every number in the paper are unchanged. The other edits introduce no error, and the paper compiles cleanly. I have no remaining required changes.

I worked from `REVISIONS.md`, a diff of the revised `main.tex` and `code/` against my saved copy of the original, and a fresh temporary copy at `/tmp/referee2_nry_q7x3/rev`. I did not read `targets/` or `AUDIT_paper_1.md`.

**1. Step 2 now runs in exact arithmetic.** I confirmed this three ways.

- **Code inspection.** The three Step-2 calls (lines 80, 85 and 87) now pass `(Fr(0), Fr(0))`, and no integer box remains. Every input to `lower()` is a `Fraction`:
  - the coefficients, via `Fr(int(q.p), int(q.q))`;
  - K_L and K_H, from `Fraction` bisection;
  - every box endpoint.

  Since a float or an integer midpoint would make the final bound a non-`Fraction`, the new `assert isinstance(lb, Fr)` at the end of `lower()` is a complete guard.
- **Instrumentation.** All 841 calls of `lower()` return a `Fraction`; the original returned 118 floats. The exact smallest bounds are D'' ≥ 15.72, D ≥ 2.978·10⁻⁴, b ≥ 0.3346, β ≥ 5.941·10⁻⁴ and 12α − β² ≥ 7.725·10⁻⁶. These match §5.3.
- **Guard test.** I put the integer pair `(0, 0)` back into one call in a scratch copy. The certificate then stops with an `AssertionError` from the new guard, so this class of bug can no longer pass silently.

The new assertion for the expanded form of D also passes.

**2. Re-run of all programs.** Every program exits with status 0 and writes nothing to stderr.

| program | result | processor time here |
|---|---|---|
| `certificate.py` | byte-identical to the stored output | 1.0 s |
| `certificate_tests.py` (new) | byte-identical | 9.2 s |
| `algebra.py` | byte-identical | 0.6 s |
| `example.py` | byte-identical | < 0.1 s |
| `shear_algebra.py` | byte-identical | 0.6 s |
| `shear_certificate.py` | byte-identical | 1.6 s |
| `branch_bound_1.py` | identical except the CPU-time line (28.3 s here, 28.9 s stored) | 28.8 s |
| `branch_bound_2.py` | identical except the CPU-time line (26.9 s here, 27.6 s stored) | 27.3 s |

The branch-and-bound box counts are unchanged: 113,105 rest, 1,929 slab and 32 in B for the first program; 143,665 certified, 2,532 discarded and 64 in B for the second. The appendix times are consistent with these measurements.

Compared with the original version, the only other code changes are:
- comments and docstrings ("alternative argument");
- `time.process_time()` in the branch-and-bound programs;
- in `shear_certificate.py`, a Sturm-count assertion and print in place of the Descartes line.

**3. The paper's claims are unchanged.** No hunk of the diff touches the statement of a theorem, corollary, lemma or proposition, or any proof in §§2–6. Theorem 1.1, Corollary 1.2, κ, the polynomial S, the example values, the gaps in §6.3 and the margins in §5.3 are as before. All of them were independently confirmed in my first report.

**4. The other edits are correct.**
- The abstract and §1.3 now call the branch-and-bound the independent confirmation, and Remark 8.3 a sketch. "A few explicit polynomials in one or two variables on explicit intervals and rectangles" is accurate.
- The new statement about the height ("J₀ does not involve the height; of the constraints the height imposes on (w,h) we keep only h > 0") is accurate, in §1.3 and Remark 3.3.
- §1.1: "(numbered (1) in the arXiv version of [NRY])" is correct; I checked it in my compiled copy of NRY's source.
- Definition 3.1: "w nonincreasing" is correctly dropped, since w = (w+h) − h is nonincreasing minus nondecreasing.
- §5.3 now describes the code exactly.
  - `algebra.py` does check the two identities of Step 1: M + A/2 = (s(1−t)²(1+2t) + c)/12, and the formula for c_p + 1/2.
  - `certificate_tests.py` is described correctly: three mutations, and 841 × 158 = 132,878 exact evaluations. I reviewed its logic.
  - The `branch_bound_1.py` paragraph is correct. (1−t)Φ is a polynomial in (m, t, c) that vanishes on {m = 0, t = 1}. Certifying it on [0,1]³ covers F ∩ {t < 1}, which is dense in F, so the continuity step is valid.
  - The paragraph that no longer counts the shear argument as a confirmation is accurate.
- §6.3: "Rigorous enclosures computed by example.py" is accurate, since the program uses exact rationals with `isqrt` square-root brackets.
- §6.4: the note on Lang's monic hypothesis is correct. 360⁵S(k/360) is monic in ℤ[k], has the same splitting field, and has discriminant 360²⁰·disc(S). Because 360 is invertible mod 13 and 23, its factorization patterns there are the same as those of S.
- Remark 8.1: "among the functions h that vanish on (−1,−t\*), this is the largest one" is correct.
- Remark 8.3: the new justification of m ∈ (−1/2, 0) is correct. Chebyshev's inequality gives c_a ≥ −1/2. Writing φ = (1+x)ψ, ψ is nonincreasing because φ is concave and φ(−1) ≥ 0; then Chebyshev's inequality for the measure (1+x)dx gives c_a ≤ −1/3. `shear_algebra.py` indeed checks the generator identities and 12x³Ψ = P, as now stated.
- Appendix A: the software versions are stated and the times are labeled as processor times. The listing prints the corrected `certificate.py`, and its output comes directly from `certificate_output.txt`.

**5. Compilation.** `cp -r` to `/tmp`, then `latexmk -pdf`, which exits 0. The result is 14 pages, and the log has no errors, warnings, undefined references, or overfull or underfull boxes. The text is identical to the shipped `main.pdf`. The PDF metadata contains only the title and the author.

**6. Writing rules.** These still hold. The author is "Paata Ivanisvili" only, and the only company names in the source, the PDF and all code files, including the new test program, are in the acknowledgment line "This work was done with Grok Bot and Cursor agents."
