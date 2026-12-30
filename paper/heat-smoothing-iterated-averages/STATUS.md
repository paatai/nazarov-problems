Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-iterated-averages

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 10:15 PT: the dated note is sharper now.** Section 1.4 gives the exact rate 2d/p in Gauss space (best possible constant for all d together) and names the paper `heat-smoothing-gauss-space`, Section 1, as the source, in place of the sheet. No theorem and no proof was changed; version number and status stay. `main.tex` md5 7df97f9e8f49c295976fe8885bbff059.

**30 December 2026, 08:17 PT: dated note.** Sections 1.1 and 1.4 say now that the Gaussian form of the conjecture is proved for every p ≥ 2, with the rate d/(p − 1). So the rate c_p·d/log(ed) of this paper is superseded, and the logarithm there is not necessary; the convexity theorem for iterated averages is not concerned. Source: sheet N213, item (xii); `targets/heat-smoothing-7W/AUDIT.md`. No theorem and no proof was changed; version number and status stay. `main.tex` md5 then efd2ca2ebec7a67f7d0ab11dd72f7906 (before: 6f5dd710e5aaaac2e2762e1bb3bf6395), `main.pdf` 11 pages.

"Iterated averages and heat smoothing in Gauss space". Version 1.1, 30 December 2026, 06:29 PT. Problem N213 (stays PARTIAL). Target `targets/heat-smoothing-7Q`.

| | |
|---|---|
| Pages | 11, 9 references, `amsart` |
| `main.tex` | md5 `6f5dd710e5aaaac2e2762e1bb3bf6395` |
| `main.pdf` | md5 `7a631a3dfbdedc9beaf67743b3fd52a1` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `2a62c747e5a402007ea1f5ab2519340a` (programs and outputs in `code_audit1/`; `fix.py`, which the report names, is not copied, it is replaced by the merged text) |
| `AUDIT_paper_2.md` | md5 `78d955f99e6f9c2e4c40fdfd9417358b` |

Both auditors derived all proofs again and found no gap: fatal 0, major 0. The merger is auditor 1. All numbers of theorems, lemmas and equations are those of version 1.0.

## Fixes (1.x = report 1, 2.x = report 2)
| Fix | Place in version 1.1 | Class |
|---|---|---|
| 1.4 "c_p depends only on p" | abstract | cosmetic |
| 1.1, 2.5 rate d/(log(ed))^2 in place of d/(log d)^2 (d = 1) | abstract, Section 1.1 | minor |
| 2.4 the conjecture is stated for all 1 < p < infinity in [HMO17] | Section 1.1 | cosmetic |
| 1.2, 2.3 dimension one: "open for n >= 2" in Section 1.1; the reason for n = 1 in Section 1.4 (text of report 2, with "scalar functions" from report 1) | Sections 1.1, 1.4 | minor |
| 1.3 credit: earlier bound for small times with (log(e/t))^2 | Section 1.1 | minor |
| 2.1 comparison with [Cort26] for large p | Section 1.2; sheet N213 (x) | minor |
| 1.5 Bakry-Emery Ricci curvature, integrability conditions in [WY26] | Section 1.2 | cosmetic |
| 2.2 the gradient term has the same coefficient as the Hessian term | Section 1.3 | minor |
| Optional, in both reports (1.O1, 2.O1): least m with q <= (3/2)^(m+1); the constant is bounded from below on bounded intervals of p (text of report 2) | Section 4, end of the proof of Theorem 1.1 | optional |
| 2.O3 the reason for "not convex" (shorter sentences) | Section 1.2 | optional |

**Not applied:**
- 1.O2 (a condition on lambda in Theorem 1.2 is necessary if r^(m+1) > 2, by Proposition 6.1 and continuity in lambda). It is optional and was read by one auditor only; complete text in `AUDIT_paper_1.md`.
- 2.O2 (factor p-1 in the constant of (b), (c)). Checked by the merger, it is correct. It changes only the value of a constant that is not optimized, and the new comparison with [Cort26] uses the simple bound c_p <= p^(-2).
- Items 1 to 3 of "Other optional improvements" in report 1 (wording).

## Records of version 1.0 (05:11 PT)
**What is new:** in Gauss space, for every p > 2, all dimensions and values in a Hilbert space, the rate c_p d/log(ed) (new for p > 4; before c_p d/(log d)^2, Cortooms). Convexity of iterated averages (Theorem 1.2, new for m >= 1).
**What stays open:** the rate c_p d for any p > 2 (cube, and Gauss space of dimension at least 2; in Gauss space it is proved since, see the note above); the rate d/log(ed) on the cube for p > 4. Nothing is claimed for 1 < p < 2.

**Why a separate paper:** the companion paper `heat-smoothing-one-logarithm` (final) is about the cube and 2 <= p <= 4; its title and method (one average, a four-point inequality) do not fit the new result.

## Sources
Q = `constructor_Q.md` (md5 8ca7cf70fa088dd3856c127dcbccd3ac), H = `audit_hostile_Q.md` (f934b780680ecbd1a4d6fd8ad42aea37), B = `blind_reconstruction_Q.md` (0c83593a7a115b152b182e42365ad950), I = integrator (writer of this draft).
Quoted without proof: standard facts on Hermite polynomials; Lemma 3.1 of the companion paper (only for Corollary 7.2).

## Who checked what
| Statement of the paper | Statement checked by | The proof that is printed | Printed proof read by |
|---|---|---|---|
| Lemma 2.1 (smoothness) | H (Lemma R) | H, slightly more general | H (author), I |
| Prop. 3.1, Lemmas 3.2, 3.3, Prop. 3.4, 3.5 | H, line by line | Q, with other names for the quantities | Q (author), H, I; formulas tested by I with an own program (m = 2, n = 1, 6 to 8 digits) |
| Theorem 1.2 | H, B (other proof) | Q | Q, H, I |
| Theorem 4.1 | H (inequality (*) in D2), not in B | Q and H | Q, H, I; tested by computer (H, I) |
| Theorem 1.1(a) | H, B (other proof) | Theorem 4.1 and integration over the segment; **this last step is by I** (Q chooses a good starting point instead) | I |
| Theorem 1.1(b), (c) | H, B | B, Section 7; (b) follows from (c) | B (author), I |
| Remark 5.1 (all of L^p) | H | H, with Hoelder in place of hypercontractivity | H, I |
| Prop. 6.1 (one average, q > 2) | H (own proof, own numerical test) | H | H (author), I |
| Theorem 7.1 | H, B | B, Section 8 | B (author), I |
| Corollary 7.2, example of the star graph | H (issue 1) | H, with Lemma 3.1 of the companion paper | H, I (value -0.455 recomputed) |

## Points to attack first
1. Prop. 3.1, part (4): weights r^(m-j) and the order of the steps. Prop. 3.4: the telescoping sum (3.10) and the covariance.
2. Prop. 3.5(b): every product other than the main one has a factor 1/lambda; no constant depends on n.
3. Theorem 4.1: Step 1 (sign of the mean of nu_j), Step 2 (Gronwall), Step 4 (value at s = 0, where the chain degenerates).
4. Section 5.1: differentiability of beta for s < t and continuity at s = t; h(t/2) <= 2h(t).
5. Lemma 2.1(b) at s = 0, and (c).
6. Prop. 6.1: passage delta -> 0 and Laplace's method.
7. Credit: Wu-Yu (m = 0), Cortooms (Section 5.2), Poon and Gamma_2-calculus (only through the companion paper).

**Dated note, 30 December 2026.** The steps that only the integrator had read (Section 5.1, integration over the whole segment) or that had one proof by the hostile auditor (Lemma 2.1, Proposition 6.1, star graph) were read and derived again by both paper auditors.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

Literature opened for version 1.0: Cortooms (version 2: Theorem 1, Section 4, proof of Theorem 5), Heilman-Ivanisvili (arXiv:2612.36345, introduction), Wu-Yu (arXiv:2611.13040, Theorems 1-5, Remark 1), Heilman-Mossel-Oleszkiewicz (arXiv version: Theorem 1.2, Proposition 5.5). Not opened: Cattiaux-Guillin-Roberto (bibliographic data checked; cited through Heilman-Ivanisvili), Meyer (cited through Mendel-Naor), Eskenazis-Ivanisvili and Mendel-Naor (data from the companion paper).
