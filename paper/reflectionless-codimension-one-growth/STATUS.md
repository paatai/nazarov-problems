Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS of the paper `reflectionless-codimension-one-growth`

*Reflectionless measures of codimension one without a lower mass bound* (N052, part (b); N051).

- Version 1.0 (first complete version), 30 December 2026, 06:39 PT, 18 pages, 21 references, `amsart`, md5 of `main.tex`: 7f04450f9572b70cfc7dd9add2f27a54.
- The theorem has passed a hostile audit (VALID, first proof) and a blind reconstruction (PROVED, level 1, second proof); see `targets/reflectionless-codimension-one-growth/AUDIT.md`. **The paper itself has not been read by anybody but its author:** two independent paper audits are needed. It is not a copy of the sources; the differences are listed below.
- Final result: Theorem 1 (d ≥ 2): every nonzero measure with μ(B(x,r)) ≤ Cr^(d−1) that is reflectionless for the (d−1)-Riesz transform is c·H^(d−1) on a hyperplane. This answers Question 4.10 of Tolsa's survey (ICM 2026) for n = d−1, in both versions of the question. Corollary 2: the same for every n, if the support lies in an (n+1)-plane. Theorem 3: a Liouville theorem for Lipschitz functions, from which Theorem 1 follows.
- Open, and said so in the paper: 2 ≤ n ≤ d−2, in both versions.
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes.

## Sources (md5)

| Text | md5 |
|---|---|
| second proof: `blind_reconstruction_X2.md` (this is the proof in the paper) | d554290a447f6aa869c6efe3b15f8ad6 |
| first proof: `constructor_X.md` / hostile audit `audit_hostile_X.md` | 288ef9f3e59273d158147d88b89a2fdf / 26eb55dca5bfc7fdc05ab828ef0d5c08 |
| basic facts: `paper/reflectionless-below-codimension-one/main.tex`, version 1.1 (final) | 5c0006421223ce76757730aef855971f |

The first two rows are in `targets/reflectionless-codimension-one-growth`.

## Why the second proof

It is shorter, it does not use the regularity results of `paper/flat-reflectionless-measures`, and with Section 2 the paper is complete in itself: only one published fact is quoted, the boundedness of the field of a reflectionless measure (Jaye and Nazarov, part I, Corollary 7.2). The first proof is described in Section 9.2, with a full proof of its main identity.

## Where the proofs come from, and what is new in the paper

| Section | Source | New in the paper (please read these places with special care) |
|---|---|---|
| 2.1, limits | blind text, 1.1, 1.2 | Lemma 2.1: strong convergence of the gradients from the energy identity |
| 2.2, 2.3 | `reflectionless-below-codimension-one`, Section 2 and Lemma 5.1 | Lemma 2.2: the localized equation (2.3) for every Lipschitz function with Δw ≥ 0; it gives at once "reflectionless implies div T = 0" (Lemma 2.3) and the tool for Lemma 2.6. The converse direction (blind text, 1.3) is not needed any more |
| 2.3, d = 2 | hostile audit, item 4 | – |
| 2.4 (no dust) | the same paper, Section 3 | written for u in place of the measure; Lemma 2.5 (representation of F by a Liouville argument) replaces the renormalized field; Corollary 2.7(iii) |
| 3 (attained supremum) | the same paper, Lemma 6.1 | end of Step 2: a jump condition for T replaces the reflection argument |
| 4, 5, 6, 7 | blind text, Sections 2 to 5 | written out in full; no change of the method |
| 8.1 | blind text, Lemma 6.1 | constants written out |
| 8.2 | blind text, 6.2 | Case B (ii): 0 ∈ G_v from Corollary 2.7(iii) |
| 9.1 | hostile audit, Step 11; `flat-reflectionless-measures`, Section 8.2 | – |
| 9.2 | first proof, (2.7), with the proof of the hostile audit, Step 4 | – |

## Corrections of the hostile audit

| Item of `audit_hostile_X.md`, Section 3 | In the paper |
|---|---|
| 1, 2, 3 (three places in the first proof) | these steps do not occur in the paper: the proof in the paper is the second one |
| 4 (d = 2) | included: Section 2.3, "The case d = 2" |
| 5 (credits) | included: Sections 1.3 and 2.4 |
| 6 (two outdated sentences of `paper/flat-reflectionless-measures`) | not a point of this paper; Section 1.3 says that the case was left open there |
| 7 (short proof of the identity (2.7)) | included: Lemma 9.4 |

## Checks made for the paper

- `code/check_identities.py` (result: `code/out_check_identities.txt`): the identities (4.5) and (9.1) for random harmonic polynomials, d = 3 and 4, and (9.1) for u = |x·a − b| with a measure that is not zero. All differences are of the size of rounding errors.
- Question 4.10 was compared with the printed version (SIAM, doi 10.1137/25M1804054, pages 313–340) and with arXiv:2607.16457: same number, same wording; the definitions of "reflectionless" and "n-flat" there are quoted in Section 1.1.
- Looked up in the original texts on 30 December 2026: Jaye–Nazarov I (Corollaries 6.5, 6.6, 7.2, 8.5; numbers of arXiv:1409.8556) and II (Question 1.2(b), Proposition 3.1); Tolsa, arXiv:2512.14534, Corollary 1.4 and the sentence before it; Chen–Liu–Liu, arXiv:2609.32179, Theorems 1.2 and 1.3. From abstracts, reviews or later papers only: Nazarov–Tolsa–Volberg (two papers), Prat–Puliatti–Tolsa, Dąbrowski–Tolsa, Mattila, Mattila–Preiss, Huovinen (Huovinen's symmetric measure on three lines was also checked by hand). Rodiac, Tavares–Terracini, Cheng–Wang and Simon–Wickramasekera are quoted as in `flat-reflectionless-measures` and in the hostile audit. Bibliographic data: Crossref and arXiv.
- Search for newer papers on reflectionless measures (arXiv, 30 December 2026): nothing after arXiv:2609.32179 that concerns the question.

## Points to attack

1. Lemma 2.2: the limit δ → 0 of the double integral; the use of (2.3) with X = φv/|v| in Lemma 2.6; order of the constants (Λ before δ_0).
2. Lemma 2.3: F_μ is, up to the sign, the function T_μ(1) of Jaye and Nazarov; both use a balancing function φ_0; Corollary 7.2 there needs no L² bound.
3. Proposition 3.1, Step 2: the means over spheres; the blow-up at z is supported in a hyperplane; T⁻ω = T⁺ω. Step 4: the weight φ and the inequality for g_φ.
4. Lemma 4.1: limits of points of the support (Corollary 2.7(iii)); no density is used.
5. Lemma 4.2: the factor k and the vector field χ(y + khe).
6. Proposition 5.2: Step 3 (number of balls times τ^(d−α) gives τ^(1−α)); Step 5 (P_i/κ_i → 0; Δ𝔪 does not depend on h); Step 6 (the constraint b ≤ 1).
7. Proposition 6.1: choice of R_i; Step 2 (the path from the height λ down to Q); Step 3 (no mass on {h = 0}).
8. Lemma 7.1: β = d+1+α; both parts of (7.1); (5.2) and (5.3) for the rescaled functions, with the part ε|z−z_*|² of ℓ(z).
9. Proposition 7.2: the selection stops; |z_*| ≤ 5/16; (7.1) at t = s(z); κ¹ at the scale s_* is at least η.
10. Lemma 8.1: the constants in Step 2; the signs in Step 4; Step 5 near a graph that is only known to be Lipschitz.
11. Section 8.2: R_j/r_j → ∞; Case A; Case B (i)–(iii), in particular the slope at 0.
12. Section 1: the wording about the question of Tolsa; the claims about the literature; the sentence on Huovinen's kernel; what is said to be new.
