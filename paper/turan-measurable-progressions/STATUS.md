Curated by Paata Ivanisvili

# STATUS: paper/turan-measurable-progressions (problem N129), version 2

Status: FINAL (Sections 1–9: two paper audits of version 1.1; Section 10: added later, blind reconstruction with a different proof; **Section 11 and all changes against version 1.3: two further independent paper audits, ACCEPT WITH FIXES, all fixes applied**).

"Turán's lemma for measurable sets: arithmetic progressions and products". **Version 2**, 30 December 2026, 11:18 PT, 19 pages, amsart, 20 references. Problem N129. Targets: `targets/turan-measurable-sharp` (Sections 1–10), `targets/turan-constant-four-M6` (Section 11).

| file | md5 |
|---|---|
| main.tex | 8691485ddfa16a0c65cb1ab2c782a51c |
| main.pdf | 2a8a96a5ec053445e4064a163ca0249b (contains a time stamp) |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes. All 75 numbers of version 1.3 (sections, statements, equations) are unchanged (compared by program).

## The two paper audits of version 2

`AUDIT_paper_3.md` (md5 b787291fb76ab171578ec2c58304b273) and `AUDIT_paper_4.md` (md5 fa3e6c0c547cc81c669cc97d49ff010d) are the reports of 30 December 2026 on this paper and on `paper/turan-canonical-mean` (there they are called `AUDIT_paper_1.md` and `AUDIT_paper_2.md`). Both read the draft of version 2 with 19 pages (md5 5e19e3b3ed585e9d496214c71245ac34): Section 11 completely, and all changes against version 1.3. Both: 0 fatal, 0 major, 2 minor issues. Both derived all proofs of Section 11 again, also Corollary 11.8, which had one reader before.

| Place | Change against the draft that they read | Source (A1 = report 3, A2 = report 4) |
|---|---|---|
| Section 1.1 | "whether A = 4 is possible for all sets" in place of "the best constant" | A2-P2 |
| Section 1.2 | conditions for the factor e^{o(n)} (spread O(n/abs(I)), abs(E)/abs(I) bounded from below) | A1-P2 = A2-P1 |
| Section 1.3, "General frequencies" | the constants 9 and 4 of `paper/turan-canonical-mean` | A1-P1, A2-P2 |
| Section 9, "General frequencies" | constant 4 for small spread and for small gaps, with reference | A1-O9 |
| Theorem 11.1 and its proof | K = 2 also if I is a whole number of periods (the same proof); reference to Lemma 11.4 | A2-5.1; A1-O8 |
| References | [L4] is version 1; [Fr] is accepted by J. Fourier Anal. Appl. | A1-P3, A2-5.4 |

**Not in this version: clusters and pairs.** A new Section 12 (Theorem S2 and the zeros of sums with pairs, `targets/turan-constant-four-C4`) was finished after the audits had started. No paper auditor has read it. It is in the draft of version 2.1.

## What is new

- **Section 11, "Progressions with missing terms".** Theorem 11.1: the frequencies are arbitrary different elements of a progression with step D, E is measurable. If D|I| ≥ 2.8, then sup over ℝ of |p| ≤ sum of |c_j| ≤ (4|I|/|E|)^{n−1} × geometric mean of |p| over E. For D|I| ≥ π the constant is 3.6, for one period it is 2. There is also a bound for each coefficient. Theorem 11.7: a few arbitrary additional frequencies. Corollary 11.8: nearly all frequencies in a progression with a large step, bounded mean spread, |E| ≥ δ₀|I|.
- Abstract: two sentences. Section 1.1: the sentence "If the frequencies belong to (2π/d)ℤ but have gaps, then we do not know this" is replaced, because it is now known for |I| ≥ 0.45 d. Section 1.2: first line, and one paragraph at the end. Section 1.3 ("One period"): a pointer. Section 9 ("General frequencies"): a pointer to the result for small sets in [L4]; "The method of this paper" is now "The method of Sections 2–8". References [AV], [L3], [L4], [Pr].

## Section 11: who has read what

| printed statement | source | readers of the source | printed proof |
|---|---|---|---|
| Lemma 11.2 (poles on the circle) | constructor M, Section 9B | hostile VALID; blind PROVED (own proof); integrator | same idea, new wording |
| Lemma 11.3 (law of the sum on the circle) | the same | the same | proof with a Blaschke product, as in the two reports |
| Lemma 11.4 (the function 𝔞) | Lemma 9B.3 with correction F1 of the hostile audit | the same | with Catalan's constant (F1) |
| Proposition 11.5 (mean cost of one step) | Section 9B | the same | the same |
| Theorem 11.1, supremum | Theorem M6 (a), (c) | hostile VALID (F1), blind PROVED level 1 | the same |
| Theorem 11.1, coefficients, and the sum of all |c_j| | hostile report Section 6 and blind report Section 3 (two proofs, independent of each other) | integrator | induction with binomial coefficients |
| Remark 11.6 | hostile report, integrator | integrator (numbers: 2.79371…) | – |
| Theorem 11.7 | Theorem M7 | hostile VALID, blind PROVED level 1 | the same; other form of the constants |
| Corollary 11.8 | Theorem M6 (b) | hostile VALID (F1), blind PROVED level 1 | new form (qualitative ε, no list of constants; case D ≥ π with e^{−n/20}); derived by both paper auditors |

Sources (md5): constructor_M6.md ce7fa7ebe5322b20965c41ab28557a65, audit_hostile_M6.md 425063fcd84510b940f7cfb55047a1a4, blind_reconstruction_M6.md af5e13ba4ece2ce3eb37928ade276314, all in `targets/turan-constant-four-M6/`. Quoted: Lemma 4.3 of paper/turan-constant-four-lists ([L3], version 1.1; doubling, constant 102).

Test (evidence only): `code_section11/check11.py`, 20,000 random sums with 2 to 5 terms, random sets and sublevel sets, each coefficient and the sum: no counterexample; the largest quotient is within 0.1 percent of the bound for K = 2 and within 0.7 percent for K = 3.6 and K = 4 (per factor).

---

# Records of version 1.3 (unchanged)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied). Section 10 was added after these audits. It is verified: blind reconstruction with a different proof (all four claims PROVED, level 1), and the printed proof was read line by line by the integrator.

"Turán's lemma for measurable sets: arithmetic progressions and products". **Version 1.3**, 29 December 2026, 23:54 PT, 16 pages, amsart, 16 references. Problem N129. Target: `targets/turan-measurable-sharp`.

| file | md5 |
|---|---|
| main.tex | 3bc8e24497a008cbaaca8afcf536a025 |
| main.pdf | 4f0d9bb1461dca43b7c2093c4ff429a1 (contains a time stamp) |
| AUDIT_paper_1.md | bae18c445b9f64f2591d977a270385a4 |
| AUDIT_paper_2.md | 58e6df8082f96652f5caffb2a2714a9f |

Both audits read version 1.1 (md5 43e3da86c8f1ebd6ee07ebca3364da80). Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes. All numbers of statements and equations of version 1.1 are unchanged (69 labels compared).

## Change from version 1.2 (md5 of main.tex c657d67ca594e38662c32958bc690e24) to version 1.3

Only the abstract and the keywords: one sentence on the exact constants (Section 10), one sentence on their proof, and the restriction of "short and elementary" to the inequalities with the constant 4. No statement, proof or number is changed.

## Fixes of the two paper audits (A1, A2) in version 1.2

| fix | place in version 1.2 |
|---|---|
| A1 Issue 1 = A2 m2 (overclaim "all sums of this type") | Section 1.1, last sentences |
| A1 Issue 2 = A2 m1 (polynomials are not always extremal for intervals) | Section 1.1, second paragraph |
| A1 Issue 3, A2 M1 (literature on intervals shorter than the period: Ganzburg 2001, Lukashov–Aktürk 2012, Aktürk 2014) | Section 1.3, new paragraph "Other intervals"; conjecture of Ganzburg in "One period" |
| A1 Issue 5 (Nazarov's Theorem 1.4 holds for arbitrary integer frequencies) | Section 1.3, "One period" |
| A1 Issue 6 ("exactly as the polynomial") | Section 9, after Proposition 9.1 |
| A1 Issue 7 = A2 c1 (\|f\| constant) | Lemma 3.2 with proof, Section 5.2 |
| A2 c2 (modulus of a monic polynomial) | proof of Lemma 2.2 |
| A1 Issues 8, 9, A2 M1 (sheet), A2 c3 (STATUS.md) | sheet N129; this file |
| coordinator: abstract without n ≥ 2 | abstract, first sentence |
| A1 O4 (preprint of Gorbachev and Tikhonov, 29 December 2026) | Section 1.3, "One period" |
| A2 optional 1 (Theorem 1.2(a) is strict), checked by the merger | end of Section 6.2 |
| A2 optional 3 (credit for Lemma 6.1(a): Letac), checked by the merger | proof of Lemma 6.1(a) |
| A1 O1 (answer to the question (9.1)) | new Section 10; Sections 1.2, 1.3 and 9 changed accordingly |

**Not applied.** A1 Issue 4: it said that Ganzburg 2001 could not be consulted. The paper has now been read by A2 and by the merger. It has no explicit constant for general real frequencies, so the sentence on Nazarov's 316 stays. A2 M1, one sentence on h\|I\| → 0, and A2 optional 2: superseded by Section 10. A2 optional 4 (DOIs), A1 O2 and O3 (shorter proofs), A1 O5: not needed.

## Section 10: what is proved, and who has checked it

| statement | origin of the printed proof | checked by |
|---|---|---|
| Theorem 10.1 (exact constants for all N, h, \|I\|, \|E\|; the inequality of Remez for all progressions) | paper auditor 1 (A1, O1) | statement: blind reader B, own complete proof; printed proof: integrator |
| Lemma 10.2 (Bernstein and Walsh), Lemma 10.3 (one arc) | known facts, proofs by A1 | B (Lemmas 1, 2 of his report), integrator |
| Lemma 10.4 (polarization of Green functions) | known (Brock and Solynin, Corollary 9.1, for bounded domains and poles in the half-space); proof by A1 | B (Lemma 3, own proof with the case of equality), integrator |
| Lemma 10.5 (moving the arcs) | A1 | printed proof: integrator; B has another argument (compactness and the case of equality, Lemmas 4, 5) |

B = `n129_O1_blind_reconstruction.md`, md5 77c597c551fbab5997b6864b11e73256, 29 December 2026, 23:45 PT; he saw only the statement file `blind_inputs/n129_O1_statement.md` (md5 6148b39e4ec49098a5618763425e6d55). His proof also covers the case L = d (Tikhonov and Yuditskii), so no published theorem on polynomials is needed. His tests (700 random sets for each N ≤ 4, 17,897 polarizations, 161,600 pairs (L, β)) agree with those of A1 (`code_audit1/`).

Not in the paper: B's remark that for L < d, β ≥ 2L − d and |E| < |I| only intervals at one end of I can be extremal, up to null sets (one reader). The paper does not say that Theorem 10.1 is new, because the texts of Lukashov and Aktürk are known to us only from their abstracts.

# Older records (version 1.1, 29 December 2026)

They were written before the paper audits. Since then both paper auditors have read the whole of version 1.1, also the "new wording by the integrator" and the points listed at the end, and found all of it correct. Ganzburg 2001 has been opened (point 8).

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
