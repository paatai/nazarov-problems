Curated by Paata Ivanisvili

# First reader's check: N112 (fifth Busemann–Petty problem), arXiv:2612.41854v1

**Final verdict (30 December 2026, 03:55 PT): the theorem is CONFIRMED for every n ≥ 3.** Every convex body in the sense of N112 is an ellipsoid. The proof that I vouch for is the project's own computer-assisted proof, not the printed one. It uses no data and no program of the author. It is not refereed.

| n | proof | my part |
|---|---|---|
| 3, 4 | `n003_n004/PROOF_n3_n4.md` | written by me; a hostile reader found it valid and wrote second programs |
| 5–13 | older proof of this project | not checked here |
| 14–64 | `n014_n064/PROOF_n14_n64.pdf` | written by me; certificates for 42–64 were computed by three helpers with these programs; both checkers accept all of them; a hostile reader checked the transport part and both checkers |
| 65–76 | `n065_n076/PROOF_strip.md` | proof of reader B on the basis of my text `SYSTEM.md`. I derived its Lemmas 1–5 and Theorem 6 again and find them right. I did not run its programs. A hostile reader did, and he wrote a second program for the interior position |
| ≥ 77 | `n077_n079/`, `n080_n123/`, `n124_up/` | written by me; a second person compared program and text |

**Verdict on the preprint itself.** The statement of Theorem 1.1 is true. The printed proof is not complete as it stands, for two reasons. (1) The error below must be repaired. (2) For n = 3, 4 and for n ≥ 26 its finite parts are computer tests whose data are not public (more than 10,000 tests for n = 40–79 alone). I found no wrong step there.

**One real error, repaired.** In Section 24 (main.tex l. 2723–2737) a constant is about 1 % too small. The printed final numbers for 90 ≤ n ≤ 123, and possibly up to 164, are not justified as they stand. With the correct constant and new certificates the result holds in all these dimensions.

The rest of the analytic part is right, up to small slips.

Text: Shihao Shao, *Central sections, polarity, and the fifth problem of Busemann and Petty*, arXiv:2612.41854v1, 25 December 2026, 84 pages; automated assistance disclosed by the author. "l." means a line of main.tex.

## The error

The maximum over s of 2sp − (1+H/λ)s² − γλ(p−s)² is p²(1+γλ−γH)/(1+H/λ+γλ). The text (l. 2731–2734) has p²(1−γH)/(1+H/λ+γλ), which is smaller. Example: p = λ = 1, H = 2, γ = 0.1 gives 0.2903, the text gives 0.2581. The correct "sharper" test is

γK_e²/(1+γK_e) > (b₁² + γb₁ − γH)/(b₁ + H + γ), H = K_e/(1+γK_e).

K_e grows by 1.50 % (n = 90), 1.15 % (115), 1.14 % (116), 1.07 % (123), 0.78 % (164), and K_o by 0.96 % to 0.56 %. Both constants enter every angular moment A_j. The printed scores leave less room below the limit 1: 0.99998713 for n = 116, 0.99920469 for n = 98. The weaker test l. 2717–2720 is right, and for n ≥ 165 the text uses only that one.

Repair: a better radial weight in the slice recurrence (instead of u = 1 + 0.6(R−A)₊², l. 2749 and 3165) wins back more than the correction costs.

## What I proved again, rigorously

| n | how | size | the paper |
|---|---|---|---|
| 3 | covariance position, one parameter L = min ϱ | 23 certificates | 1,682 records |
| 4 | the paper's test on a complete cover, then its local theorem | 240 records, two verifiers | 146 records |
| 4 | second, independent proof | 13 certificates | – |
| 14–40 | covariance position alone; boxes in C = c/A, s and, from n = 20 on, ⟨ϱ^(n−1)⟩ | 116 to 749 boxes per n; 9,412 boxes in all, 5,565 of them with multipliers | two positions; more than 10,000 boxes |
| 77–123 | interior position; score < 1 for 0 < a ≤ a_n, with the corrected constant | 618 intervals, 3,205 multiplier vectors | up to 89: covariance position (1,837 tests for 80–89); 90–115: 242 intervals |
| 124–199 | slices, heat flow and tails in interval arithmetic | 384 cells | 116–247: 4,206 cells |
| ≥ 200 | the same, uniform in n: 223y/150 ≤ 0.97948; for n ≥ 248 even 0.62807 | 76 and 38 strips | n ≥ 248: 0.90698, 38 strips |

Texts and programs: `code_deep_check_N112_A/README.md`.

Two independently written programs accept the certificates for n = 4 and for every n = 14, …, 40.

Also rigorous, each with an own program:

- Proposition 13.2 (entropy, 1.2296, a/n < 0.18934), Proposition 13.3 (2.92 and 223/150), the constant 2.895 of Section 23, Proposition 14.1 (28.223; own dual certificate, value 28.22293).
- Section 16, both rows. Exclusion of large C = c/A in Section 21 for n = 27–247. Both corrected tail kernels of Section 25. The end points a_n for n = 90–115.
- The transport bound B ≥ 1 − 0.35e and its cubic variant (own weights), and the scalar comparison tables for n = 16–25.

## How the range 41 ≤ n ≤ 76 was closed

On 29 December my certificates did not reach this range. On 30 December it was closed with five additions. All of them are proved in the texts named above.

- **41–64, covariance position alone:** the bound B ≥ √(15/16) and a sharper form of it in the transport inequality; a second transport inequality; up to eight additional radial functions in one certificate; the entropy start of the box around the ball. Result: 249 to 336 boxes per dimension, no box smaller than .002 outside the shells around the ball, about one to two core hours per dimension.
- **65–76, two positions:** the interior position closes most values of the affine invariant a. In the remaining windows it gives an interval for the invariant C. The pairs (C, a) are then covered by 3 to 73 boxes in the covariance position.
- **Letwin's theorem** is no longer an open assumption: `n014_n064/PROOF_n14_n64.pdf`, Appendix C, contains a complete proof from published results. I checked it line by line.

My estimate of 29 December (at least 6,000 core hours for 42–76) was far too high, because it was made without these additions.

## Line-by-line result

| Part | what I did | result |
|---|---|---|
| Theorem 1.1, Section 1 | compared with N112 | same problem |
| Local stability theorem for n ≥ 6 (Sections 1, 3; not used for Theorem 1.1) | re-derived by hand with all numbers | right |
| I, n = 4, 5 (Sections 2–6, 12) | re-derived; n = 4 recomputed | right |
| I, n = 3 (Sections 7–12) | re-derived; identities tested on a smooth body that is not an ellipsoid; finite part replaced by own proof | right |
| II (Sections 13–17) | re-derived; all constants recomputed | right |
| III (Sections 18–21, n = 6–89) | every inequality re-derived; finite tests only as in the table above | right; finite part replaced by the project's own proof |
| IV (Sections 22–27, n ≥ 90) | re-derived; finite part replaced by own proof | right except the error above |

The general inequalities of Parts II and IV were also tested in floating point on cubes, cross-polytopes, l_p balls, cylinders and direct sums.

Only read, not recomputed: the finite tests for 5 ≤ n ≤ 13 (our own proof covers these n), the constants of the signed angular integrals (l. 2272–2300), and the historical remarks.

## External theorems

- **Letwin**, arXiv:2607.24164, Theorem 1.2: Var⟨MX, X⟩ ≤ 8|M|² for isotropic log-concave X. Statement and constant are used correctly. It is an unrefereed preprint of 2026. I read the whole proof (moment measures, a Stein kernel, the H⁻¹ inequality of Barthe and Klartag) and find it right. The paper needs it for every n ≥ 26, my proofs need it for every n ≥ 14. A shorter version of his proof is now Appendix C of `n014_n064/PROOF_n14_n64.pdf`. The case M = Id with the same constant is also in arXiv:2607.23307.
- **Kipp–Milman**, arXiv:2611.41211, Lemmas 2.1 and 2.2 and Appendix A: also an unrefereed preprint of 2026. I read the proofs of these lemmas and find them right. The versions used here are proved again in my texts.
- **Used only in my own proofs:** for n ≥ 32 the bound Var|X|² ≤ 5.568n for even laws (Letwin gives 8n; it follows from Proposition 14.1 and the same H⁻¹ inequality). For n = 77, 78, 79 the isoperimetric theorem in real projective space (C. Viana, J. Differential Geom. 125, 2023, Corollary 1.3). That paper is refereed; I compared the statement but did not read the proof.
- Classical and taken as known: Brunn–Minkowski, Blaschke–Santaló, Funk–Hecke, spherical isoperimetry, Brenier–Caffarelli transport.

## Comparison with N112

Theorem 1.1 is N112 without a hidden hypothesis: the same equation, all convex bodies with 0 inside (symmetry follows from the equation), no smoothness, any constant, all n ≥ 3.

## Smaller mistakes, all harmless

- l. 2574–2576: a − H_f = log b − δ − m E log t; the text has n log b.
- l. 2117: with the stated scaling factors the determinant is A₀C₀ − D_T B₁². The printed formula is right only for D_T = 1. This matters for a program with n ≥ 39.
- l. 2397: tr(EH·D₀) ≥ 0 is used but not said; it is true.
- l. 506–508: the last pivot is a concave quadratic, not affine. Checking the end points still suffices.
- l. 2136–2139 and l. 2033: the C-ranges of the four triples and the lower ends of the c-intervals for n ≥ 36 are not printed.
- l. 463, 580, 2033: labels point to subsections instead of lemmas, or a condition is not repeated.
- l. 2996–2997: the decay s⁻⁴ holds only up to a factor of at most 1.034, because the factor is (N−4)² and not N². Only the decay 1/s is used.
- l. 3494: the text itself says that the archived verifiers for n = 42, 43 had a wrong sign in the transport term and are patched at run time.

## Weakest points

1. The proof is a long computer proof in every dimension. All finite parts are checked in exact or interval arithmetic with the library python-flint (for n ≥ 124 with own C++ interval arithmetic). Two independent programs exist for n = 3–12 and 14–76. For n = 13 and n ≥ 77 there is one program and a second reading of it. (Added on 30 December, 05:26 PT: for n = 77 to 123 a second program with own certificates exists now, `code_deep_check_N112_A/second_77_123/`; for n ≥ 105 reader B has an own proof with own programs.)
2. Letwin's theorem and its proof in Appendix C of `n014_n064/PROOF_n14_n64.pdf`. Everything for n ≥ 14 depends on it.
3. The regularity theory of the Brenier map (n ≥ 18) and, for some windows with 65 ≤ n ≤ 79, the published theorem of C. Viana. I compared its statement, not its proof.

## Search, 29 December 2026

- arXiv: only v1, no withdrawal, no journal reference. The archive DOI 10.5281/zenodo.25622421 is reserved but not public (404, last tried on 30 December at 03:47 PT).
- No public objection and no independent check found. The MathWorld page "Fifth Busemann-Petty Problem" (29 December) reports the claim.

First version 29 December 2026, final version 30 December 2026, by an automated reader of this project. Both verdicts were written without knowledge of the second reader's report.
