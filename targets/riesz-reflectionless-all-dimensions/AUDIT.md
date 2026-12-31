Curated by Paata Ivanisvili

# AUDIT — target `riesz-reflectionless-all-dimensions` (problems N052(a), N047; every dimension d ≥ 3; Part I: text H, Part II: text H2; 30 December 2026, PT)

Part I is unchanged except for the title and this line. **Its table of the settled and of the open s is replaced by the one in Part II.**

**Subject.** Question 1.2(a) of Jaye and Nazarov (J. Eur. Math. Soc. 2019): let s be not an integer, and let μ ≥ 0 be a measure on ℝ^d with μ(B(x,r)) ≤ r^s for all balls that is reflectionless for the s-Riesz transform. Is μ = 0? Known in this project before this target: yes for 1 < s < 4/3 + η_d in every dimension d ≥ 3 (η_d > 0 not explicit), for s slightly larger than an integer n under a condition on (n,d), for s slightly smaller than d − 1, and, for d = 3 only, for all 1 < s ≤ 7/5 and slightly beyond (`targets/riesz-reflectionless-middle-range`).

## Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed); computer-assisted. N047 and N052 stay PARTIAL.

> **Theorem H.** Let d ≥ 3 and 4/3 ≤ s ≤ 1.3712. Then the only reflectionless measure μ ≥ 0 on ℝ^d for the s-Riesz transform with μ(B(x,r)) ≤ r^s for all x and r is μ = 0.
> **Corollary 1.** In every dimension d ≥ 3 the same is true for all 1 < s ≤ 1.3712, and for 1 < s < 1.3712 + η′_d with some η′_d > 0 that is not explicit.
> **Corollary 2.** For these s and d the maximum principle of Eiderman and Nazarov holds: sup_{ℝ^d}|R^sμ| ≤ C(d,s)·sup_{supp μ}|R^sμ| for all μ = ρ dx, ρ ≥ 0 continuous with compact support.

**What holds for which d now** (non-integer s with 1 < s < d − 1):

| Dimension | Settled: μ = 0 | Open |
|---|---|---|
| every d ≥ 3 | 1 < s < 1.3712 + η′_d (this target; for s < 4/3 `paper/reflectionless-cubic-identity`); d − 1 − η(d) < s < d − 1 | see the next lines |
| d = 3 | in addition 1.3712 ≤ s < 1.471 + ε₀, and ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range`, Parts II and III; Part III is published together with this record) | exactly 1.471 + ε₀ ≤ s ≤ 2 − η(3) |
| d ≥ 4 | in addition n < s < n + η(n,d) for integers 2 ≤ n ≤ d − 2 with the condition on (n,d); for d ≤ 11 all these n | all other non-integer s with 1.3712 + η′_d ≤ s ≤ d − 1 − η(d) |

So for d ≥ 4 the interval from 4/3 + η_d to 1.3712 is new, and the end 1.3712 is the same in all dimensions. For d = 3 nothing new is settled; there the text is a second proof for s ≤ 1.3712. The numbers η′_d, η(d), η(n,d) are positive and not computed. (We take η′_d so large that 1.3712 + η′_d ≥ 4/3 + η_d.)

**The computer-assisted part.** Two inequalities are proved with a computer: S(y₁,|y_⊥|;s) > 0 for an explicit function of two real variables and s, with its limits at the three singular places, and κ − A[σ] > 0 for a number that depends on s. The dimension does not occur in them. They are verified with interval arithmetic for *all* s in [4/3, 1.3712]; s is an interval variable. Everything else is proved by hand.

## Claims and verdicts

| Part | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem R′ (`theorem_R_prime_all_d.md`) | if the quadratic form Q_x[m] is at least ω₀u(x)² for all m ≥ 0, then μ = 0; k = 2, every d ≥ 3 | VALID WITH FIXES (issue 1: the text was written for d = 3, real densities and another class of functions H) | allowed as a fact, not checked |
| Lemmas 1, 2 (H1, H2) | the convex part A of the form is ≥ 0 in ℝ^N for every N | VALID, also numerically | PROVED as stated, level 1 |
| Lemmas 3 to 6, Proposition A (H3) | criterion with a test charge in additional dimensions; critical tail at x; passage from s′ = 4 − s to s′ < 4 − s | VALID (issue 4: a remark on the size of δ) | PROVED as stated, level 1; own proof of the passage |
| Section 5, Section 8 (H4) | S > 0 with the three limits, κ > A[σ], for four certificates that cover [4/3, 1.3712] | VALID; program read line by line; certificates c and d run completely, a and b in part | PROVED, own certified program, all four certificates |
| Theorem H, 1 < s ≤ 1.3712 (H5) | | VALID, given [CI] | PROVED from (H3), (H4) and the two allowed facts |
| Corollary 1, slightly larger s | openness in s | noted as a consequence (issue 8) | not given to the reader |
| Corollary 2 | maximum principle | VALID, the argument of Eiderman and Nazarov | not given to the reader |

## Two verifications of the inequalities, for all s in [4/3, 1.3712]

| Program | Method | Size | Failures |
|---|---|---|---|
| `code_H/verify_A.cpp`, `ends.h`, `iv.h` (constructor) | intervals with directed rounding; Taylor polynomials of order 6 in the plane and order 1 in s with remainders; adaptive bisection; explicit estimates at x, 0 and infinity | 84 tasks for each of the four certificates | 0 |
| `code_blind_H/verify.cpp`, `limits.cpp` (blind reader, who knew the statements and the data, not the proof) | ball arithmetic with own elementary functions; second order mean value form in (log radius, angle, s); own closed form for the tail at x; own estimates in the three limits | 3,306,014 boxes | 0 |

Lower bounds of κ − A[σ] for the four certificates: 0.002795, 0.003309, 0.001774, 0.001308 (constructor); 0.003355, 0.003445, 0.001897, 0.001404 (blind reader, sharper estimates). The hostile auditor also evaluated S with an own program in quadruple precision (no point with S ≤ 0, values consistent with the certified bounds), and he minimized the form directly over nonnegative charges in infinite dimension and in dimension 4 (minimum larger than κ − A[σ], as it must be); this is evidence, not a part of the proof.

**Runs of the integrator** (one processor each). The constructor's program was run completely for certificates a and b, which the auditor had run only in part: 84 of 84 tasks VERIFIED each, no failure, and all 100 lines of both logs agree with the constructor's logs. The blind reader's program was run for all four certificates: no failure in 2,797,044 boxes (with larger first boxes than in his run, so another subdivision; with his first boxes the numbers agree, tested for one part), and all 16 lines with the limits and energies are the same. So every certificate has two complete runs of the constructor's program by different readers (a and b: constructor and integrator; c and d: constructor and auditor) and two of the blind reader's program (blind reader and integrator). All programs assume IEEE arithmetic; the first one also assumes that exp and log of the C library have a relative error below 2⁻⁵⁰.

## Fixes, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| audit 1 | Theorem R′ for k = 2, every d ≥ 3, nonnegative densities and H from (1.2): complete statement and proof | new file `theorem_R_prime_all_d.md`. The additions were followed line by line by the integrator. He also tested condition (M) numerically at random triples of points in dimensions 3, 4 and 7, with scales down to 10⁻¹⁵: the quotient abs(Φ)/MM stays below 2, and it grows if one of the exponents is changed by 0.1 (`code_integrator_H/`; evidence, not a proof) |
| audit 2 | the decay condition on H follows from (1.1) for all admissible s′, e | `constructor_H_v2.md`, Section 1 |
| audit 3 | Section 9, Remark 3, "s ≥ 4/3 is used nowhere", is wrong; it is used to have e ≥ 0 | `constructor_H_v2.md`, Section 9 |
| audit 4 | how small δ in (6.1) has to be depends on s (cosmetic) | `constructor_H_v2.md`, Section 6 |
| audit 5, 6, 7 | constants of the end 0 as in the program; reason for the energy of the remainder of the tail; r > 1/2 (cosmetic) | `constructor_H_v2.md`, Sections 5, 8. The logs contain no check sums of the certificate files; they are in the table below |
| audit 8 | corollary on slightly larger s | `constructor_H_v2.md`, after Theorem H; sheets N052, N047 |
| audit, novelty | credit to Schoenberg | `constructor_H_v2.md`, Section 9, Remark 4; sheet N052 |
| blind reader | no correction. His proof of the passage to s′ < 4 − s uses the same normalizations; he takes ω₀ = (κ − A[σ])/2 | |

No formula, no certificate and no program was changed.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_H_v2.md` | a376bae6bc0f456b5f51da0ea928dbfa | main text, version 2: the audited text with all fixes; list of the changes in its Section 10 |
| `constructor_H_audited.md` | e60be8c2382ed6544cd4f7d493f52754 | main text, audited version, unchanged |
| `theorem_R_prime_all_d.md` | 6c7e102c3294affcd2e18904ec7af82a | Theorem R′ for every d ≥ 3 and nonnegative densities, complete text (fix 1) |
| `MAIN_READY_H.txt` | 58ad9dade2f3fdead79b3e4ea6095b26 | delivery note of the constructor |
| `blind_statements_H.md` | c86d5f2768f1ad3967b04bb938a04f5b | statements (H1) to (H5) as given to the blind reader |
| `audit_hostile_H.md` | d22f9282ad5faddfb1029f0e91b658f8 | hostile audit; programs `code_audit_H/` |
| `blind_reconstruction_H.md` | 04993c69d9efb0c870aa753c66c4c3b8 | blind reconstruction; programs `code_blind_H/` |
| `code_H/cert_a.txt` | 40e775813e4b1b7db5cae0f48c368bdb | **certificate** for s in [1.3332, 1.3432] |
| `code_H/cert_b.txt` | 4e039ed5ac09bab4a81a6248fc5f73f0 | **certificate** for s in [1.3432, 1.3532] |
| `code_H/cert_c.txt` | 3cb6f2f487533533d1660c2fa85c0aa2 | **certificate** for s in [1.3532, 1.3632] |
| `code_H/cert_d.txt` | cbc160143031e94a4f41300f25692727 | **certificate** for s in [1.3632, 1.3712] |
| `code_H/verify_A.cpp` | 35ae6c9326fb219e7ea9e68739e35fbf | program of the constructor (with `ends.h`, `iv.h`, `runall.sh`) |
| `code_H/ends.h` | 0f75d18f209cba0d934f6086d6125ded | the three ends and the energy |
| `code_H/iv.h` | 330ff0e06e37d12c902b5aed5ff525a5 | interval arithmetic |
| `code_H/log_a.txt` | 9d4486db1a3aed565c6ccd5c569ace3b | complete log of the constructor; also `log_b.txt`, `log_c.txt`, `log_d.txt` |
| `code_blind_H/verify.cpp` | 2c813450be6d0d662ac6725bf1b73901 | program of the blind reader (with `ball.h`, `jet.h`, `model.h`, `eval.h`) |
| `code_blind_H/limits.cpp` | ea62a4f28ae386c3f5f0854d8ba325c8 | limits, energy and constants, blind reader |
| `code_integrator_H/test_condition_M.py` | 74af0c80810f6a8b2902e8b74d53ae6a | numerical test of condition (M) in Theorem R′, with controls; output in the same folder |

In the helper programs only the first line ("Curated by …") was added; the files listed in `MAIN_READY_H.txt` are unchanged. The programs that produced the certificates (`mkcert.py`, `mk2.py`, `mk3.py`, `optH.py`, `dual.py`, `spd.py`, `qf.py`, `qf2.py`) are search programs; no proof depends on them.

## Used from other targets

- `targets/riesz-reflectionless-middle-range/reduction_R9_S3.md`, Sections 1 to 5 (Theorem R): proved there for every d ≥ 3; hostile audit and blind reconstruction in that target. The auditor of text H went through these sections again with d arbitrary. The version there and the working version that he read have the same Sections 1 to 7.
- `paper/reflectionless-cubic-identity` (final): Theorem 1 (the range s ≤ 4/3), Theorem 5 (small scales), Proposition 7.3 (square function bound), Lemmas 2.1 and 2.2 and the end of the proof of Theorem 1 (openness in s). For s in (1,2) all of them hold in every dimension d ≥ 3.
- `paper/riesz-max-principle` (final), Theorem E, for the maximum principle.

## Points that decide the validity (for a further reader)

1. *Positivity in all dimensions (Lemma 1).* The kernel of A is expanded in powers of t = cos(angle). The coefficient of t^j is a convolution kernel in log(|y−x|/|z−x|). Its Fourier transform is a positive multiple of sin(θ(r+p) − θ(r)), θ = arg Γ(· + iξ/2), p = (s+1)/2 ≤ 2, r > −1/2; this is positive. Powers of a scalar product are positive definite in every dimension. This is why the dimension disappears.
2. *Only m ≥ 0 matters.* In Theorem R the positivity is used for mollifications of μ only. So the linear lower bound with a test charge is enough. For real m it would not be.
3. *Rings in additional dimensions (Lemma 3).* The mixed terms are exact for every n; the mutual energies of the spheres converge for n → ∞, because the directions become orthogonal and 2q = s′ − 1 < 2.
4. *The critical tail at x (Lemma 4).* The form is degenerate at x. The energy of the tail is an iterated integral that does not converge absolutely; it is the limit of the energies of the cut-off tails.
5. *Admissible exponents (Lemma 6).* The certificates are for the limit values s′ = 4 − s, e = (3s−4)/2, which are not admissible. The cancellations at x and at infinity are exact for all exponents, so the inequalities persist for s′ slightly smaller. How close one has to be depends on s; nothing uniform is needed.
6. *Order of the choices.* s; the certificate (H, σ, κ); then s′, e; then the origin, the exponents t < 2 and the majorant in Theorem R.

## Times (PT, 30 December 2026)

Text H ready: 14:20. Hostile audit: 14:43 to 15:50. Blind reconstruction: finished 15:31. Integration: from 16:00.

**Independence.** Constructor (H, with parts by R and S3), hostile auditor, blind reader and integrator are different readers. The blind reader saw the statements, the data files and two allowed facts only. All checks were made by automated readers.

## Known and new

*Question.* That (a) is open for 1 < s < d − 1 is said by Jaye and Nazarov and by Prat and Tolsa (references in the AUDIT.md of `riesz-reflectionless-middle-range`); Tolsa's survey of 2026 and Chen, Liu and Liu (arXiv:2609.32179) state the integer case as open. The auditor found no result for a non-integer s in (4/3, d − 1) outside this project (short search, 30 December 2026).
*Tools.* Reflectionless measures, compactness: Jaye and Nazarov. Maximum principle and its reduction: Eiderman and Nazarov. Positive symmetrization over three points: Melnikov; Mateu, Prat and Verdera. Positive definite functions on the spheres of all dimensions: Schoenberg (Duke Math. J. 9 (1942), 96–108). Linear lower bounds of a convex form by a test function (duality), interval arithmetic.
*From this project:* the kernel with three points and an origin and the weight abs(y)^(−e) (constructor R), Theorems R and R′ (constructor S3), the bounds for the density of `reflectionless-cubic-identity`.
*New, as far as we can tell:* the positivity of the convex part in all dimensions at once, the test charge in additional dimensions, and the resulting inequality without the dimension.

## Status

N052 and N047: `partial`, unchanged. The full range 1 < s < d − 1 is open; see the table at the beginning. Paper for this text and for text H2: `paper/reflectionless-every-dimension` (version 1.0, 30 December 2026, final after two independent paper audits).

## Recorded

30 December 2026, 18:23 PT. Published at 16:29 PT in commit e88dbf5b8; the runs of the integrator were added in commit 3280fa74d (18:12 PT). Entered at 16:33 PT: `problems.yaml` (N052, N047), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N052 and N047 stay **partial**; no count changed.

---

# Part II: text H2, all 1 < s ≤ 1.4012 in every dimension d ≥ 3 (30 December 2026, PT)

## Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed); computer-assisted. N047 and N052 stay PARTIAL.

> **Theorem H2.** Let d ≥ 3 and 4/3 ≤ s ≤ 1.4012 (in particular s = 7/5). Then the only reflectionless measure μ ≥ 0 on ℝ^d for the s-Riesz transform with μ(B(x,r)) ≤ r^s for all x and r is μ = 0.
> **Corollary 3.** In every dimension d ≥ 3 the same is true for all 1 < s ≤ 1.4012, and for 1 < s < 1.4012 + η′_d with some η′_d > 0 that is not explicit. For these s and d the maximum principle of Eiderman and Nazarov holds.

**Which part comes from where.** 1 < s < 4/3: `paper/reflectionless-cubic-identity`. 4/3 ≤ s ≤ 1.3712: Part I. 1.3712 ≤ s ≤ 1.4012: text H2, two intervals of s, [1.3712, 1.3912] and [1.3912, 1.4012], with four certificates each.

**What holds for which d now** (non-integer s with 1 < s < d − 1; this replaces the table of Part I):

| Dimension | Settled: μ = 0 | Open |
|---|---|---|
| every d ≥ 3 | 1 < s < 1.4012 + η′_d (Parts I and II; for s < 4/3 `paper/reflectionless-cubic-identity`); d − 1 − η(d) < s < d − 1 | see the next lines |
| d = 3 | in addition 1.4012 ≤ s < 1.471 + ε₀, and ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range`, Part III) | exactly 1.471 + ε₀ ≤ s ≤ 2 − η(3) |
| d ≥ 4 | in addition n < s < n + η(n,d) for integers 2 ≤ n ≤ d − 2 with the condition on (n,d); for d ≤ 11 all these n | all other non-integer s with 1.4012 + η′_d ≤ s ≤ d − 1 − η(d) |

So for d ≥ 4 the interval from 1.3712 to 1.4012 is new. For d = 3 nothing new is settled; there the text is a second proof for s ≤ 1.4012 by another method.

**What is new against Part I.** The term with the function H is replaced by a potential of another degree, |y|^{1−s}|z|^{1−s}|y−z|^{−2(2−s)}. The quadratic form then contains two numbers, c = u(x) and c′ = ∫|z|^{1−s}|z−x|^{−2(2−s)}dm(z). For four values of the quotient c′/c there is a test charge as in Part I, and three symmetric 2×2 matrices have to be positive on pairs of nonnegative numbers (Proposition B). Lemma 7 checks condition (M) of Theorem R for the new potential.

**The computer-assisted part.** For each of the two intervals: four inequalities S_j(y₁,|y_⊥|;s) > 0 with their limits at the three singular places, and three 2×2 matrices that are strictly copositive. The dimension does not occur. Verified with interval arithmetic for *all* s of the interval.

## Claims and verdicts

| Part | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| form (1.2), (1.4) | the new form is ≥ 0 in ℝ^N for every N | VALID | PROVED (K1) |
| Lemma 7 | the new potential is admissible in Theorem R, every d ≥ 3 | VALID (issues 2, 5 cosmetic); also tested numerically | PROVED (K2), own proof, also tested numerically |
| Proposition B | two constants, copositive 2×2 matrices | VALID (issue 6 cosmetic) | PROVED (K3) |
| Section 3, Lemma 8 | limits at x, 0, ∞; passage to admissible exponents | VALID (issues 3, 4 cosmetic) | PROVED (K3), own proof |
| certificates for s in [1.3912, 1.4012] | S_j > 0 with the limits, three matrices | VALID | PROVED (K4), own certified program |
| certificates for s in [1.3712, 1.3912] | the same | VALID; one correction for reproducibility (issue 1) | PROVED (K4), own certified program |
| Theorem H2 | | VALID, given [CI] and Part I | PROVED (K5), from (K1) to (K4) and four allowed facts (Theorem R, admissibility of the terms of Part I, Lemmas 1 and 2 of Part I, the range s ≤ 1.3712) |
| Corollary 3 | openness in s; maximum principle | VALID, as in Part I | not given to the reader |

## Who ran what completely

| Program | [1.3712, 1.3912] (files B2) | [1.3912, 1.4012] (files B3) |
|---|---|---|
| `code_H2/verify_B.cpp` with `endsB.h`, `iv.h` (constructor), run by the constructor | 255 tasks with `runB.sh`: 252 verified, 3 failed; these three were repeated with four parts of s, 12 tasks, all verified (`log_B2_extra.txt`) | 215 of 215 tasks verified |
| the same program, **run completely by the hostile auditor** | **264 of 264 tasks verified** with his task list `runB2.sh`, no failure; all 348 result lines identical with the two logs of the constructor (`code_audit_H2/my_log_B2.txt`). He did not repeat the run of `runB.sh` in which three tasks fail | **215 of 215 tasks verified**, no failure; all 287 result lines identical (`code_audit_H2/my_log_B3.txt`) |
| own rigorous programs of the auditor, `code_audit_H2/tight.py` and `matT.py` (ball arithmetic), only for the matrices and for the constants at the three ends, not for S_j > 0 at all points | verified for all four files and all three matrices | verified for all four files and all three matrices |
| `code_blind_H2/verify2.cpp`, `limits2.cpp` (blind reader; own program for everything) | no failure, 8 parts of s | no failure, 4 parts of s; both intervals together 9,501,652 boxes |

**Run of the integrator** (18:23 to 18:44 PT): the blind reader's program was run completely for both intervals, with no failure in 9,501,652 boxes. All 144 result lines, the 288 lines for one period near 0 (132,192 boxes) and the 98 lines with the matrices and the limits are the same as in the logs of the blind reader, apart from the running times. So for both intervals there are two independent complete verifications, by the constructor's and by the blind reader's program, and each of the two programs has been run completely by two readers.

## Corrections, and where they were carried out

| Issue of the audit | Content | Where |
|---|---|---|
| 1 (reproducibility) | `runB.sh` does not reproduce the verification for the files B2, because three tasks need four parts of s; the list of the tasks that were really verified is added | `constructor_H2_v2.md`, Section 6; script `code_H2/runB2.sh` of the auditor |
| 2 (cosmetic) | the exponent e₀ = max(s, 2Q) in Lemma 7 | `constructor_H2_v2.md`, Section 1 |
| 3 (cosmetic) | the other relative errors at infinity | Section 3 |
| 4 (cosmetic) | how close (s′,e) has to be to the limit values depends on s and on the certificate | Section 4 |
| 5 (cosmetic) | the reduction is used in the form of `theorem_R_prime_all_d.md`; how it is applied to the sum of the terms | Section 1 |
| 6 (cosmetic) | the critical quotient c′/c is about 1.4 to 1.5 | Section 2 |
| credit | several potentials with own constants were proposed before by constructor G | Section 7 |

The blind reader has no correction. He notes that s ≥ 4/3 is used in his proof of Lemma 7 (2Q = 4 − 2s ≤ s); the constructor and the auditor use max(s, 2Q) instead.

## Files of Part II

| File | md5 | Content |
|---|---|---|
| `constructor_H2_v2.md` | 150432340298b018c82fc6f700a3052c | text H2, version 2: the audited text with the corrections of the hostile audit; list of the changes in its Section 7 |
| `constructor_H2_audited.md` | bbc3e420c2e0704dfaeed7fa471200eb | text H2, audited version, unchanged |
| `MAIN_READY_H2.txt` | 90300633f27f66023e337f6b150fe889 | delivery note of the constructor |
| `blind_statements_H2.md` | 685de88403f3801d8c24225721dbd4df | statements (K1) to (K5) and the four allowed facts, as given to the blind reader |
| `audit_hostile_H2.md` | dd7360b232a8529ecba294ebebf19601 | hostile audit; programs and complete logs `code_audit_H2/` |
| `blind_reconstruction_H2.md` | 40a31cd099fc26bc606b1f256de420be | blind reconstruction; programs and logs `code_blind_H2/` |
| `code_H2/B2_0.txt` | 3d7b6dec5276925ef2b09a1a0b2053e6 | **certificate**, s in [1.3712, 1.3912], test charge for (g₀, g₁) = (1, 0) |
| `code_H2/B2_a.txt` | 6f53b7347e65317fdccf8741c3e1a70e | **certificate**, s in [1.3712, 1.3912], test charge for (g₀, g₁) = (1, 0.9) |
| `code_H2/B2_b.txt` | 24f866eaea665b8b7acd5037c5da4e52 | **certificate**, s in [1.3712, 1.3912], test charge for (g₀, g₁) = (1, 2) |
| `code_H2/B2_i.txt` | 363e5049bdd91acd406915a66bba637f | **certificate**, s in [1.3712, 1.3912], test charge for (g₀, g₁) = (0, 1) |
| `code_H2/B3_0.txt` | dd04174185b5484335735b6c923c5ca6 | **certificate**, s in [1.3912, 1.4012], test charge for (g₀, g₁) = (1, 0) |
| `code_H2/B3_a.txt` | bc7d4a44b7a93efe71cd9833d90dc26c | **certificate**, s in [1.3912, 1.4012], test charge for (g₀, g₁) = (1, 0.9) |
| `code_H2/B3_b.txt` | f062695496a1ae90089f25adb948cdae | **certificate**, s in [1.3912, 1.4012], test charge for (g₀, g₁) = (1, 2) |
| `code_H2/B3_i.txt` | c00fb6eb1bb426df2e76fe3a05443dc5 | **certificate**, s in [1.3912, 1.4012], test charge for (g₀, g₁) = (0, 1) |
| `code_H2/verify_B.cpp` | 80d13fae1efa865898b9fed54f5671e0 | program of the constructor (with `endsB.h`, `iv.h`) |
| `code_H2/endsB.h` | d8b1ecabf77abd71b21a59630cb35e63 | the three ends and the matrices |
| `code_H2/runB.sh` | 01a91e62b733726012def19e1cac7c5e | task list of the constructor (reproduces B3; for B2 use the next file) |
| `code_H2/runB2.sh` | 2462991d7b6c9072cc6b5eed0bdab965 | complete task list for B2, written by the hostile auditor |
| `code_audit_H2/my_log_B2.txt` | de769c0e5af261d86b3575a275dba6d3 | complete log of the hostile auditor, 264 tasks |
| `code_audit_H2/my_log_B3.txt` | 06feec5630e3dc855f97d10f5d5f3a4f | complete log of the hostile auditor, 215 tasks |
| `code_audit_H2/matT.py` | 2e0bedd72585001901eb559c93d97173 | own rigorous program of the auditor for the matrices; `tight.py` for the constants at the ends |
| `code_blind_H2/verify2.cpp` | dbe47460aff132ca9bc3ce2a279b3da4 | program of the blind reader (with `ball.h`, `jet.h`, `model2.h`, `eval2.h`) |
| `code_blind_H2/limits2.cpp` | 7f2b47924aa18d446563b5d881ef1e9a | matrices and limits, blind reader |
| `code_blind_H2/log_K4.txt` | e313fdc96916170a936d6dc26bac9857 | complete log of the blind reader |

In the helper programs only the first line ("Curated by …") was added; the files listed in `MAIN_READY_H2.txt` are unchanged. The programs that produced the certificates (`mkB.py`, `two.py`, `pair.py`, `lam.py`) are search programs; no proof depends on them, and nobody has checked them.

## Not checked by anybody else

- The numerical remark at the end of the text, that this class of forms ends at about s = 1.415.
- The two sentences of the integrator in Section 1 of `constructor_H2_v2.md` on the sum of the terms (they repeat Step 1 of the hostile audit).
- The written version of Theorem R′ in `theorem_R_prime_all_d.md` still has no second reader. (Added later on 30 December: the reduction for every d ≥ 3 is written out again, for both kernels together, in Sections 2 to 4 of `paper/reflectionless-every-dimension`; both paper auditors read it line by line and found it VALID.) The blind reader of H2 used the admissibility of its terms as an allowed fact; the hostile auditor of Parts I and II is the author of the estimates in it.

## Times (PT, 30 December 2026)

Text H2 ready: 15:58. Hostile audit: 16:02 to 18:13. Blind reconstruction: 16:28 to 16:55. Integration: from 18:21.

**Independence.** Constructor, hostile auditor and blind reader are those of Part I. The blind reader saw the statements, the data files, four allowed facts and his own report on Part I. All checks were made by automated readers.

## Status

N052 and N047: `partial`, unchanged. Paper for Parts I and II: `paper/reflectionless-every-dimension` (version 1.0, 30 December 2026, final after two independent paper audits); its two audit reports are in the same folder.

## Recorded (Part II)

30 December 2026, 19:47 PT. Published at 19:40 PT in commit 5bc465506. Entered: `problems.yaml` (N052, N047), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in the STATUS.md of six final papers. N052 and N047 stay **partial**; no count changed.
