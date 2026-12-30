Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-iterated-averages

**Status: DRAFT, two paper audits pending**

"Iterated averages and heat smoothing in Gauss space". Version 1.0, 30 December 2026, 05:11 PT. Problem N213 (stays PARTIAL). Target `targets/heat-smoothing-7Q`.

| | |
|---|---|
| Pages | 11, 9 references, `amsart` |
| `main.tex` | md5 `eba2e29a6738fb0f2503783c354eb42b` |
| `main.pdf` | md5 `7bbf9ef6f4790e4e95299461fc07b739` (contains a time stamp, changes with every build) |

**What is new:** in Gauss space, for every p > 2, all dimensions and values in a Hilbert space, the rate c_p d/log(ed) (new for p > 4; before c_p d/(log d)^2, Cortooms). Convexity of iterated averages (Theorem 1.2, new for m >= 1).
**What stays open:** the rate c_p d for any p > 2 (cube, and Gauss space of dimension at least 2); the rate d/log(ed) on the cube for p > 4. Nothing is claimed for 1 < p < 2.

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

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

Literature opened for this draft: Cortooms (version 2: Theorem 1, Section 4, proof of Theorem 5), Heilman-Ivanisvili (arXiv:2612.36345, introduction), Wu-Yu (arXiv:2611.13040, Theorems 1-5, Remark 1), Heilman-Mossel-Oleszkiewicz (arXiv version: Theorem 1.2, Proposition 5.5). Not opened: Cattiaux-Guillin-Roberto (bibliographic data checked; cited through Heilman-Ivanisvili), Meyer (cited through Mendel-Naor), Eskenazis-Ivanisvili and Mendel-Naor (data from the companion paper).
