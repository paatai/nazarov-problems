Curated by Paata Ivanisvili

# Panel, member B: N034 (Nazarov, Vasyunin and Volberg 2022, the function 𝓑 on (1,√3))

29 December 2026. Started 19:13 PT, finished 19:21 PT. I wrote my first opinion at 19:15 PT, before I read any status text on N034. No earlier panel has voted on N034. I did not open the reports of members A and C.

## Vote: GREEN solved. About 90 to 10.

**Status sentence.** "Solved: complete description, computer-assisted, no closed formula. Between 1 and √3 the function 𝓑 is a suspension bridge between arcs. There are disjoint compact intervals I_s ⊂ (1,√3), one for every dyadic rational s > 0, in the order of s and with dense union. A point of I_s has exactly one extremal splitting, into points of the arcs of the two dyadic neighbours of s (for an integer s: into a point of I_{s−1} and a point beyond √3); a point outside the arcs has none. This recursion determines 𝓑 on the whole interval, with error O(16^(−n)) after n levels. The constant c and the values of 𝓑 at a sequence of points a_i ∈ I_i were found before by L. Eriksson (working paper, 26 December 2026)."

## What the source asks

A remark: a statement of ignorance, without a question mark. "… we know 𝓑 exactly for x ≤ 1, know it up to an absolute constant factor for x ≥ √3 and do not have any clear idea about what 𝓑 may be between 1 and √3" (§1, p. 4). I read the whole paper in its TeX source. It does not ask for a formula. The sheet asks for "a formula, or … the extremal splittings"; Theorem A gives the splittings and the values, so nothing depends on this "or".

## The four points of the task

1. **"Knowing 𝓑 exactly".** On [0,1] the authors' answer is 𝓑 = 1 − 𝓐⁻¹. Here 𝓐 is given by a recursion on the dyadic rationals, 𝓐(t) = M[𝓐(t⁻),𝓐(t⁺)], and by continuity elsewhere; the abstract says "calculated exactly". An outside reader agrees: Eriksson writes that they "solved the dyadic distribution problem up to 1". Theorem A has the same form: dyadic labels, the same two neighbours, the same mean M, continuity elsewhere. On each arc 𝓑 is a finite combination of the two known regimes, p_s/2 + cΣw_jΦ(b_j(x)). Theorem A also proves which points have no extremal splitting; for [0,1] the source only states, without proof, that the other points have no extremal function. It is less explicit in one respect: in general the splitting solves a transcendental equation, and the end points of the arcs are limits. (On I_1 there is a closed formula: 𝓑(x) = ¼ + (c/2)Φ(b), b = (1+x²−2x√(2−x²))/(x²−1).)
2. **Points outside all arcs.** These are most points: between 1 and I_1 the arcs cover about 0.02%. (On [0,1] only countably many points have an extremal function.) 𝓑 is determined there, because the arcs are dense and 𝓑 is continuous. It is also computable: the finite recursion gives a lower bound, and inequality (5.8) of the reconstruction, added over the deeper levels, gives an upper bound. The unknown constant C is not needed. Own check (floating point, not a proof) at x = 1.05, 1.1, 1.2, 1.3, 1.4, all in gaps of level 7: the two bounds differ by 2·10⁻⁵, 2·10⁻⁶, 1·10⁻⁷, 9·10⁻⁹, 6·10⁻¹⁰, 4·10⁻¹¹, 2·10⁻¹² at the levels 1 to 7, and they contain the values of the constructor, for example 𝓑(1.2) = 0.36589570304….
3. **Computer-assisted parts.** They belong in the label but are no reason for "half". The source's proof on [0,1] is computer-assisted as well. Its declared standard is integer arithmetic; ball and interval arithmetic are another tool, but a rigorous one. Three sets of programs, written independently, and two different reductions give the same result.
4. **The constant c.** This is N033, not this question. N033 was counted as solved because Eriksson's theorem is "a characterization from which it can be computed exactly"; by the same measure Theorem A solves N034. It proves the value of c again, without his paper. New is everything between his points: "We leave the full pointwise identification of B between the contact levels open." He must be credited as fix F11 says. I found no later text with an answer (his deposits of 26 to 30 December, arXiv, web).

## The recorded reasons for "partial"

| Reason | Removed? |
|---|---|
| Log, 29 December: "between the points it is open, so the sheet stays partial" | Yes |
| Sheet, open: "a rigorous description of the extremal splittings there" | Yes, item 2 of Theorem A |
| Sheet, open: "a formula for 𝔹 on (1,√3)" | There is no closed formula. The source does not ask for one, and it has none on [0,1] |
| Sheet, open: "part (C) without the computer-assisted identity" | Yes: Theorem A does not use the identity on [0,1]. It was never part of the question |

## The strongest objection against my vote

"For a given x you offer an algorithm and not a formula. Almost every point of (1, 1.4) is reached only as a limit, the end points of the arcs are not explicit, and the certified inequalities have been read by automated readers only." The first half is true word for word of 𝓑 on [0,1], which the authors call known exactly. The second half concerns the trust in the proof, not the question; the label must say "computer-assisted".

## If the disk stays half: what is missing

Nothing that the source names. One would have to ask for a closed formula for q_s, r_s, or for a proof without a computer. The audit also lists explicit constants C (not needed, see point 2) and whether the supremum in the definition of 𝓑 is attained. The last item follows from Theorem A (own remark, not checked by others): **it is attained for no x > 1.** Let f be extremal, and let J be a largest dyadic interval with a non-zero Haar coefficient of f; then f is extremal on J, too. If the coefficient is ±1, then f = ±1 on J, so f ≥ x nowhere on J. Otherwise it gives an extremal splitting, and the two halves of f are extremal at its end points. For x ≥ √3 and outside the arcs there is no such splitting; from an arc the right end points lead beyond √3 in finitely many steps.

## For the paper

The fixes F1 to F12 must be built in. One number in claim A4 is inaccurate, without effect on Theorem A: the slope of λ₁ at a_1 is −682.3·T_1³, not −635·T_1³ (the reconstruction says so; I recomputed it).
