Curated by Paata Ivanisvili

# STATUS: paper/turan-measurable-progressions (problem N129)

Status: DRAFT, paper audit pending.

"Turán's lemma for measurable sets: arithmetic progressions and products". **Version 1.1**, 29 December 2026, 21:37 PT, 12 pages, amsart, 10 references. Problem N129. Target: `targets/turan-measurable-sharp`.

| file | md5 |
|---|---|
| main.tex | 43e3da86c8f1ebd6ee07ebca3364da80 |
| main.pdf | dcd1bb294d8b80db1bac988183389b99 (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Changes since version 1 (21:08 PT, md5 05974c7891285e65e0ac2db361e7a119)

1. New Theorem 1.2(a): the constant 4 for products with arbitrary real steps (Theorem Q). Its proof is the new Section 6.
2. Theorem 1.3(a) is now the logarithmic form of this theorem. The former Theorem 1.3(a) (cyclic order) is Remark 7.1.
3. The former Theorem 1.4 (geometric mean, 2e) is Proposition 1.4; the proof is unchanged (Section 8).
4. New title, abstract, last paragraph of Section 1.4, and the question on the factor ½ in Section 9.

Sections 2 to 5 did not change, except for references.

## Sources

| source | md5 |
|---|---|
| constructor_A2.md | eb314d91eb5d6971bf4797b208208cfc |
| H: hostile audit of A2, n129P_audit_hostile.md | d115e91e0549ddb64cd3fe42f3a1c4b3 |
| R: blind reader (level 1), n129P_blind_reconstruction.md | d6a018b12a4cbe183b7e5351a0e645e6 |
| HQ: hostile audit of Theorems U and Q, n129Q_audit_hostile.md | a05731a89ce08dc51084a082837e3c9d |
| R2: second blind reader, Theorems U and Q, n129Q_blind_reconstruction.md | Theorems U and Q PROVED, level 1 (md5 a4d86043a6ff4d34889089c6e9fa821f) |

I = integrator, the author of this text. **He is also the author of H**, so H and I count as one reader.

## What is proved, and who has checked it

| statement | origin of the printed proof | checked by |
|---|---|---|
| Theorem 1.1, inequality with ½(4\|I\|/\|E\|)^N | R, simplified by I | R, H/I (H also with an own proof) |
| Theorem 1.1, ½·4^N best for every N | constructor, R | R, H/I |
| Theorems 1.1 and 1.2(b), strict inequality | R, shortened by I | R, I |
| **Theorem 1.2(a), constant 4, arbitrary steps** | **HQ (short proof, Section 5 of his report), rewritten by I** | statement: R (first proof, longer), HQ, I; **printed proof: HQ (author) and I only** |
| Theorem 1.2(b), \|h_k\| ≤ 2π/\|I\|, factor ½ | R | R, I (H only for \|h_k\| ≤ 2/\|I\|) |
| Theorem 1.3(a), logarithmic form | as Theorem 1.2(a) | as Theorem 1.2(a) |
| Theorem 1.3(b), example | constructor (limit), R (every δ) | R, H/I |
| Theorem 1.3(b), polynomials | I | H/I; it also follows from R, Section 5.3(ii), as h → 0 |
| Proposition 1.4, 2e and the geometric mean | R | R, HQ, I |
| Remark 4.1, long intervals | H, R; uses the quoted theorem of Tikhonov and Yuditskii | R, H/I |
| Remark 7.1, cyclic order | R | R, I |
| Proposition 9.1, extremal sums | constructor; second part from R; inf E > 0 is derived, not assumed | R, H/I |

**The short proof (Section 6).** I read it line by line and derived every step again; no gap. Own test: `targets/turan-measurable-sharp/code_integration/short_Q.py` (law (a) and estimate (b) of Lemma 6.1; Lemma 6.2 for 18,846 random configurations; κ(K) ≤ mK/(1+q); the final function). The program of HQ is `short_proof_check.py`.

## New wording by the integrator (nobody else has read it)

1. Lemma 3.1 and Lemma 3.2: the sine is used only once; the rest is a statement on distances, (3.6).
2. Theorem 1.1 for |I| > 2π/h: Lemma 3.2 with L = d for one period, in place of a second lemma on the circle.
3. Lemma 2.2: Chebyshev's theorem and the arcsine law in one statement.
4. Section 5.2: uniqueness in Chebyshev's theorem in place of a divided difference.
5. Section 6: notation of the paper; (6.9) and the lines after it (the function G is convex).
6. Section 9, "The bound of Remez": the case that |I| is a multiple of the period.

## Points that a paper auditor should attack first

1. Section 6: Lemma 6.1(a) (harmonic measure) and (b) (the set D, the maximum over W); (6.4) and the point x₁ < 0; the measure λ; (6.7); the three cases of κ(K); the last inequality (reserve: 1.3688 against log 4 = 1.3863).
2. Section 6.2: μ depends on p through t₀, but it is the same for all factors.
3. Lemma 3.2: the cases t < x, x ≤ t < t₀, t > t₀; Case 2; (3.5) for L = d; end points.
4. Section 4: the coordinate c is the same for all factors; for L > d the choice of β₁ and 2dK < 4L.
5. Section 5.2: the limit points t*, η; the case t* = t₀; constant factors.
6. Theorem 1.3(b): the numbers 0.42, 0.3 and δ². (8.2): the intervals J_x at the ends of I.
7. Remark 4.1 depends on a quoted theorem (Tikhonov–Yuditskii, Theorem 1.2, compared with arXiv:1809.09726v2).
8. Section 1.3. Opened: Tikhonov–Yuditskii and Friedland (arXiv; quotation compared again today), Nazarov 1993 (author's file), long extracts of Ganzburg 2012 and Andrievskii 2002. Not opened: Remez 1936, Turán 1953, Nazarov 1992 (quoted from the sheet). **Not opened, possibly relevant:** M. I. Ganzburg, Constr. Approx. 17 (2001), 275–306. The search for inequalities for products with arbitrary frequencies was short (HQ and I found nothing).
