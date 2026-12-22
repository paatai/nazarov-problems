Curated by Paata Ivanisvili

# Paper audit 2: `paper/spherical-harmonics-nodal-count` (N089)

22 December 2026, 07:34–07:56 PT. Audited: `main.tex`, md5 31c741f344743c1fb2e8bcf7eb45f934 (18 pages; unchanged at the end), `anc/certify_constant.py`, md5 4b419352db479717ac3ef5ad2bdb77c1. The other auditor's files were not opened.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 1, MINOR 5)

All numbered statements are correct as printed (Remark 8.8 needs one more condition, issue 4), and all proofs are complete. The only serious point is credit: a result that the paper counts as new, Theorem 3(c), and an upper bound that the paper does not mention are in Leydold's thesis of 1993. According to `STATUS.md` nobody had seen the thesis; it is available online, and I read the relevant chapter.
`code_audit2/fixes.diff` contains all fixes (11 replacements). It was applied to a copy with `patch -p1`: three runs of `pdflatex`, no warnings, 18 pages.

## Issues

### 1. MAJOR (credit): Leydold's thesis contains Theorem 3(c) and a better bound than Harnack's
Source: J. Leydold, *Nodal properties of spherical harmonics*, thesis, Universität Wien, 1993, https://statmath.wu.ac.at/papers/93-01-01.ley.abs.html (PostScript file, 131 pages, md5 of `93-01-01.ley.ps.gz`: beda12d42a7db6dcd0be66df6eb98faf). Chapter "Non-singular curves":
- p. 68, **Theorem 2a**: a nonsingular spherical harmonic of degree `l >= 2` has at most `(l-1)(l-3)+4` nodal domains. With Proposition 2.4: `N(f) <= n²-4n+6` for all `f ≠ 0`. For `n >= 4` this is better than Harnack's bound, which the paper presents as the best one of this kind.
- p. 68, **Corollary 1**: sharp bounds for the number of nodal domains of nonsingular harmonics of degree 1, 2, 3, 4: 2, 3, 4, 7. (The bound for degree 2 is printed as 2; this is a misprint, his Theorem 1 gives 3.) By Proposition 2.4 this is Theorem 3(c). The paper gives credit for `n <= 3` (Harnack) and for the example of degree 4, and says that "all other statements" are new; so it claims the bound `N <= 6` for `n = 4` as new.
- p. 69, **Lemma 1**: the maximal number of nodal domains is attained by a singular harmonic. The first part of Theorem 3(b) says more (every maximizer is singular), but the lemma should be quoted. Also, Theorem 2a implies `D(f) < M_n` for nonsingular `f` and all `2 <= n <= 8` (checked), not only for `n <= 6`.

The main results (Theorems 1, 2, 3(a), 3(b) for `n >= 9`, 4–6, 8) are not touched: for large `n` the bound of the thesis is `(1+o(1))n²`.
*Fix:* one sentence in "Upper bounds", a new version of the last sentences on Theorem 3 in "Nodal domains", the name in the statement of Theorem 3(c), and a reference in open question (4).

### 2. MINOR: "The later conjecture of Leydold [Ley96]"
The conjecture `max D = M_n` is already in the thesis, p. 9. *Fix:* "The better known conjecture of Leydold [Ley93, p. 9], [Ley96]".

### 3. MINOR: "The simple examples in the quotation are the separable harmonics"
The source does not say which examples it means. *Fix:* "are presumably".

### 4. MINOR: Remark 8.8, a missing condition, and the role of the computation
For the order `n/(4s)` the construction needs `arcsin(1/(4s)) < θ_*`. For `s = 3` this does not follow from the estimate by hand in Section 8.7, only from the certificate (`θ_* > 0.0970 > 0.084 > arcsin(1/12)`). So the sentences "A computer is used only for the numerical value of c_0" and "No other statement in this paper depends on a computation" are not quite right; the remark also says "Numerically, s = 7 is the best choice" (true, checked for `s < 40`). *Fix:* the condition is added, and the two sentences except the remark.

### 5. MINOR: examples of odd degree
Theorem 1 of the thesis also has nonsingular harmonics of every odd degree `n` with `(n-1)²/4 + 2` or `+ 3` nodal domains. *Fix:* half a sentence in "Lower bounds".

### 6. MINOR: where the thesis can be read
Several statements rest on it, and it is unpublished. *Fix:* the link in the bibliography.

## Statements, line by line

| Statement | Result |
|---|---|
| Lemmas 2.1–2.3, Proposition 2.4 | correct. The case that a nodal domain is all of `W`, the bijection from the Mayer–Vietoris sequence, and "no cycles, connected" checked |
| Theorem 1, Lemmas 3.1, 3.2 | correct, also for singular `f`; for odd `N(f)` the involution has a fixed component |
| Theorem 2, Lemma 5.1 | correct, see below |
| Theorem 3 (a), (b) | correct. New proof of `D < M_n`: `P_n` is convex on `[cos θ_n,1]`, so `1-cos θ_n > 2/(n(n+1))`, `sin θ_n > 2/(n+1)`; correct for all `n >= 2`, also `n = 2`, where `P_n''` has no zeros. Numerically `sin θ_n (n+1)/2 >= 1.20` for `n <= 400` |
| Theorem 3 (c) | correct; not new (issue 1) |
| Theorem 4 (a), (b) | correct. The maximum of two terms is the division of the total length by the smaller of the two lower bounds |
| Theorem 5 | correct (Jensen, invariance, Schur's lemma, addition theorem on `x·x = 1`); tested numerically for 15 harmonics |
| Theorem 6, Lemmas 8.1–8.6 | correct, see below |
| Corollary 7, Remark 8.7 | correct |
| Remark 8.8 | correct with the condition of issue 4 |
| Theorem 8 | correct, also for `m = 1` and `m = n` |

**Lemma 5.1.** (iv) `v = u_t/u` starts above `β = k/√2` and cannot fall below it; `k >= 4ρ` is used for `n(n+1)sin²θ <= k²/2`. The interpolation: `G` is analytic for `e^{-2h} < |w| < e^{2h}` because `e^{1/10}(2/3)^{1/2} < 0.91`; `|Π| >= (1-e^{-h})^{2m}` on both circles of radius `e^{±h}`, so the bounds for `E` and `R` do not depend on the positions of the sign changes; `m <= k_0` is what makes both the frequencies of `R` and the pairing with `T` harmless. Correct.
**Section 5.3.** Step 2 (disjoint domains) is complete, including the case of nested components. Step 3: the count gives more than `(2/3)ηn²` choices for at most `(1/3)ηn²` good indices. Step 5: the limit discs are contained in `|y| <= ρ-1`, where `g` is defined, and `b_i ≠ 0`. Step 6: correct.
**Section 8.** Lemma 8.2: the maximum of `|p_j|` lies in `[τ_j, π/2]`, and (8.3) follows; numerically the true amplitude is larger than the bound by a factor of at least 4.4 (`n = 2`) and at least 89 (`n = 85`). (8.5), (A1)–(A3), the numbers of cells (`Z-3` cells for `Z` zeros in the band), the southern cap for odd `k`, and Lemma 8.3(d) for `p = 2` checked. The right side of (8.10) can be used for every fixed `η, θ_a, θ_b`, so the order of the limits does not matter.
*Test of the construction at fixed degrees* (`code_audit2/check_construction.py`, floating point with logarithmic scaling, evidence only): for `n` = 1680, 2800, 5600 and admissible `η, θ_a, θ_b`, conditions (A1)–(A3), the amplitude bound of Lemma 8.2 and the signs of `g` on the boundary and at the centre of the octagon of every index `i` hold at all sampled points. The number of octagons is 707640, 1966800, 7870400, which is larger than `m²+m` in all three cases; divided by `n²` it is 0.25072, 0.25087, 0.25097 (limit `1/4+c_0` = 0.25108). A first version of this test had no scaling; it underflowed and was discarded.

## The certificate
Rerun: output identical. Every rounding goes in the right direction (`sin` by consecutive partial sums, `π` by Machin's formula, `log 2` with its tail, end points for monotone integrands). Independent values: `θ_* = 0.0970632485`, `c_0 = 0.00108207226`.

## Points named in `STATUS.md`
1 (proof of `D < M_n`), 2 (maximum of two terms), 3 (limits), 4 (estimate by hand of `θ_*`, certificate), 5 (Remark 8.8 for all odd `s >= 3`; Remark 8.7), 6 (odd `N(f)`): all checked, correct; for 5 see issue 4.

## Sources opened
Nazarov–Sodin (quotation, Section 5.2, Theorem 5.6: exact). Gichev, Theorem 3 (sharp bound on all spheres; he has no bound for the number of components). Eremenko–Jakobson–Nadirashvili, Remarks 1.2 and 2.2, Theorem 2.1, quotation: exact. Leydold 1996, Lemma 8 and Section 2: exact. Bérard–Helffer 2016, Theorem 4, and 2014, (3.3): exact. Jakobson–Mangoubi, Section 10.3; Jung, Theorems 1.1 and 3.1; Nazarov–Polterovich–Sodin, (1.7) and Section 7.3: as quoted. Leydold 1993: pp. 9, 63–71. Bibliographic data: 17 entries agree with Crossref; for Lewy 1977 Crossref has only the reprint in his Selecta. Three web searches for earlier upper bounds for the number of nodal components: nothing beyond the works that the paper cites and issue 1.

## Style
Author line, `pdfauthor`, Acknowledgments sentence: as required. No internal jargon. No overfull lines. The abstract claims nothing beyond the theorems.

## Corrections for other files
Problem sheet N089, "Credit". Old: "For $n\le3$ Corollary~C(c), and for $n\le6$ the fact that maximisers of $D$ are singular, follow already from Harnack's bound; that six components occur in degree $4$ is in \cite{Ley93}." New: "Corollary~C(c) is due to Leydold \cite[Corollary~1, p.~68]{Ley93} (stated for the number of nodal domains of nonsingular harmonics). His bound $D(g)\le(n-1)(n-3)+4$ for nonsingular $g$ \cite[Theorem~2a, p.~68]{Ley93} implies that maximisers of $D$ are singular for $n\le8$; that some maximiser is singular is his Lemma~1, p.~69." The same credit is missing in `our_status` of the index entry, which lists the values 1, 2, 3, 6 among the new results.

## Addendum, 08:24 PT (at the merge, after `AUDIT_paper_1.md` was opened)
The text above is unchanged. One correction: replacement 1 in my `fixes.diff` says that Leydold "proved" `D(f) <= (n-1)(n-3)+4` for nonsingular `f`. I had read the statement and its consequences, but not checked the proof. Audit 1 did, and it is right: from "arcs longer than `π/n` on a circle, at most `q` through each point" the thesis concludes that there are at most `2(n-1)q` arcs, but for `q >= 2` there can be `2nq-2` arcs (equally spaced arcs of length `2πq/(2nq-2)`; checked for `n` = 4, …, 11). `q >= 2` occurs for `n = 6` and all `n >= 6`, not for `n <= 5`. The bound itself is true for `n >= 5`, because Theorem 1 of the paper gives less (checked for `n <= 400`; for `n >= 8` it follows from `n/sin θ_n < n(n+1)/2`). So the paper must say "stated", as in audit 1, and so must the text that I propose for the sheet. The verdict does not change.
