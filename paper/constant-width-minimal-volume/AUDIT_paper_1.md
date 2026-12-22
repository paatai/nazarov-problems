Curated by Paata Ivanisvili

# Paper audit 1: paper/constant-width-minimal-volume

"The smallest volume of bodies of constant width in high dimensions", 14 pages, draft 1. Tuesday, 22 December 2026. 04:52–05:38 PT.
Audited `main.tex`: md5 81225c3b2a2e849a8009b23e6e79c046 at the start and at the end. The report of the other auditor was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1, MINOR 11. All theorems are correct as printed, and all proofs are complete and correct. The MAJOR issue is not in a proof: the first question in Section 7, item (4), is printed as open, but its answer is no, already for n = 2.

`code_audit1/fixes.diff` contains all replacements (17, each old text occurs once). Applied to the audited text it compiles without errors, warnings or bad boxes (14 pages). `code_audit1/optional_1.diff` (after `fixes.diff`) adds a remark with a complete proof that M_n is not a local minimizer in its class for any n ≥ 2.

## 2. Proofs

I read every proof line by line and derived every estimate again.

**Statements that had been checked only once or not at all (the list in `STATUS.md`)**

| Statement | Result |
|---|---|
| Theorem 1.1 with the factor (6√n)^{1/n}, Lemma 3.1 | **complete and correct** |
| Remark 3.4 (Vol K ≥ ¼ r_∞ⁿ κ_n for all n and K) | **complete and correct**; the factor in the last display is at most 3.19 |
| Lemma 4.1 (new proof), Proposition 4.3 for n > 4·10⁴ | **complete and correct** |
| Remark 4.4 (1), the value 0.7985 | correct as a numerical statement (0.79851 at α = 0.576, β = 0.265) |
| Remark 4.4 (2) | **complete and correct** |
| Lemma 5.1 (from Han–Wu, all widths including π/2) | **complete and correct** |
| Lemma 5.2 (shorter proof) | **complete and correct** |
| Lemma 6.3 (shorter proof of the lower bound) | **complete and correct** |
| Proposition 6.2 in the subspace V | **complete and correct** |
| Section 6.4 (c), r(U_n) → r_0 | **complete and correct** |

Points that I checked with special care:

- *Lemma 3.1.* β exists because 2 is an interior point of [R,∞), as R < √2. β ≤ 1/(2−R) uses only v(R) ≥ 0. With t = nβ/4 the exponent is exactly −t(s−2)². 2(π/(2−√2))^{1/2} = 4.632 < 4.64, and 1 + 4.64√n ≤ 6√n for n ≥ 1.
- *Lemma 4.1.* The coefficients in (4.4) are −16/5, 9/25, 76/15, −9/40. After multiplication by α the coefficient of s is exactly 0. In exact arithmetic the bound is 3.99532 for h = 0.99, and it decreases in h. (The true maximum for these α, β is 3.97827.)
- *Proposition 4.3.* S is injective because the normal of L at S(u) is unique. The determinant of the differential is ⟨S(u),u⟩ times the determinant on u^⊥, because u^⊥ is mapped into u^⊥. E = −E is needed for the pairing of u and −u and holds.
- *Lemma 5.1 (i).* The converse uses that K′ contains the arcs from x to a neighbourhood of o. This needs c ≥ 0, which holds, also for w = π/2.
- *Lemma 5.2.* The right derivative t is a slope for s < 0 too. t + log(1/v) ≤ ℓ₀ gives both bounds in (5.3). In the range r > A the condition A ≥ 8t is all that is used. The sum of the three parts is at most 9(N+ℓ₀+1)²v.
- *Proposition 6.2.* Step 2 does not need Q ∈ K or Q ∈ V, only the concavity of E on C ⊂ ℝⁿ. In Step 3 the Lipschitz function A is needed at the points α_j, which may lie outside the set {s_j}; the extension covers this. The estimate |s|² ≤ ½ comes from (6.3), because every pair is counted twice in |P − P̄|².
- *Lemma 6.3.* λ₀ = λ_{n_b} = 0 and the monotonicity of Λ give the concavity of the reciprocal gaps, so the largest gap is the first or the last one, and g_i ≥ g/i. The numbers of the groups and of the single positions, the count n_b!/∏m! and the bound for δ are right. The order of the choices (m, then M, then n) is legitimate, because the bounds depend only on n, k_n, ϱ, R.
- *Section 6.4 (c).* K′ = K + [−1,1]e has the same Φ as K, because all coordinates of e are equal, and (2−√2)B ⊂ K′ ⊂ √3B.

**All other statements:** Lemmas 2.1, 2.2, Proposition 3.2, Lemma 3.3, Theorems 1.1, 1.3, Lemma 4.2, Theorem 1.2, (5.4), Lemma 5.3, Theorem 1.4, Lemmas 6.1, 6.4, Theorem 1.5: complete and correct (one clause is missing in Proposition 3.2: m4).

## 3. The special points

1. *Product construction and supermultiplicativity.* Correct. The proof does not say that r_n is monotone, and the text says clearly that Problem 1 stays open.
2. *Lower bound 14√2/25 = 0.79195….* Correct.
3. *Formula for r_∞ (Theorem 1.3).* Correct, for every body and every t > 0; the infimum over n = 1 is finite too.
4. *Theorem 1.4.* Correct for every w in (0,π). The case w = π/2 is credited to Radchenko, whose note gives the exact minimum for this width.
5. *Theorem 1.5.* Correct. The question is Question 1.3 of Arman, Bondarenko, Prymak and Radchenko; it is quoted word for word. The answer "positive on the exponential scale" is right, and the text says that the exact question has a negative answer for n ≥ 4 (Wang).
6. *Credits.* Schramm: both problems are quoted word for word (p. 181). Arman, Bondarenko, Nazarov, Prymak, Radchenko: M_n, the upper bound and the polynomial 8x⁶ − 76x⁴ + 54x² + 1 (Remark 1) are credited correctly.

## 4. Issues

### MAJOR

**M1. The first question in Section 7, item (4), is not open.**
Old text: "Has $M_n$ the smallest volume among the bodies of constant width $2$ in $\R^n$ that are invariant under all permutations of the coordinates?" The answer is no. For n = 2 this class contains the Reuleaux triangles with the axis x₁ = x₂, and M₂ is not a Reuleaux triangle (|M₂| = 2.9819, Reuleaux triangle 2.8191). The same happens for n = 3 (|M₃| = 3.6843; Meissner bodies 3.3589; both types have a threefold axis with three mirror planes) and for n = 4 (|M₄| = 3.9686; U₄: 3.549). In fact M_n is not even a local minimizer for any n ≥ 2 (Section 5).
*Fix:* the item now asks for the minimizers in the two classes and says what is known about M_n and U_n.

### MINOR

- **m1.** Abstract, last sentence. "this answers a question" does not say how, and it does not say which class is meant. New: "On the exponential scale this gives a positive answer to a question of Arman, Bondarenko, Prymak and Radchenko about the second class."
- **m2.** After Theorem 1.3. "these bounds are arbitrarily close to r_∞" is not true for every body. New: "the best of these bounds are arbitrarily close to r_∞".
- **m3.** Remark 3.4, last sentence. It is not proved that r_n approaches r_∞ from above. New: "We do not know an upper bound for r_n − r_∞ that tends to 0."
- **m4.** Proof of Proposition 3.2. Lemma 2.2 is for sets of diameter 2, but the text shows only that the diameter of P is at most 2. New clause: equality holds if |q_i − q_i′| = 2 for all i.
- **m5.** Section 1.3, Danzer's conjecture. "For n = 3 this is false by [Liu26]." The note [Pry26] proves exactly this statement as its Corollary 2 and says that the minimizers of the unrestricted problem are not needed for it. New: both sources, [Pry26, Corollary 2] first.
- **m6.** Section 1.3, credit. The remark after Theorem 1.4 in [ABPR25] contains also the inequality 2|U_n| ≥ |M_{n+1}|. With Lemma 6.4 it gives r(U_n) → r_0 at once. New: the inequality is mentioned.
- **m7.** Section 1.1. The minimizers for n = 3 are the two Meissner tetrahedra "up to congruence" (so in [Liu26]).
- **m8.** Section 6.4 (c). The simplex in the text has a fixed size. One sentence is missing: the group does not depend on the size of the simplex.
- **m9.** Sections 1.4 and 6.1. The letter w is the width in the whole paper, but here it is a normal vector. New letter: θ, which is not used elsewhere.
- **m10.** After Theorem 1.2. "We found no earlier improvement" can be supported by a source: Artstein-Avidan and Florentin (arXiv:2505.09200v3, Section 6.3.1, May 2025) call Schramm's bound the best known one and call the optimal asymptotic behaviour an open problem. New: one clause and one reference.
- **m11.** Section 1.3, sentence after Question 1.3. "M_n has the same property" is not clear, because M_n does not have the symmetries of a simplex. New: "M_n has the analogous property among the bodies that are invariant under all permutations of the coordinates".

## 5. Optional: `optional_1.diff`

**Statement.** For every n ≥ 2 there are bodies of constant width 2 arbitrarily close to M_n that are invariant under all permutations of the coordinates and have a smaller volume than M_n.

**Proof.** Let 𝒬 be the set of the unit vectors with positive coordinates. M_n ⊂ √2Bⁿ and √2u ∈ M_n for u ∈ 𝒬, so the support function h of M_n is √2|x| on the open cone over 𝒬 and (2−√2)|x| on the opposite cone. Let φ ≥ 0 be smooth, invariant under the permutations, not identically 0, with compact support in 𝒬, and let f(x) = |x|(φ(x/|x|) − φ(−x/|x|)). For small ε > 0 the function h − εf is convex: in the two cones the Hessian of h is √2/|x| or (2−√2)/|x| times the projection to x^⊥, the Hessian of f is at most c/|x| and vanishes on x, and near all other points x ≠ 0 we have f = 0. So h − εf is the support function of an invariant body K_ε. It has constant width 2, because f is odd. The derivative of |K_ε| at ε = 0 is −∫f dS = −((√2)^{n−1} − (2−√2)^{n−1})∫φ < 0. ∎

This is a complete proof, but it needs a second check before it is used. The computation agrees with a numerical test for n = 2 (`check_notmin.py`).

## 6. Sources and novelty

- Opened and compared: Schramm 1988 (p. 181); arXiv:2405.18501v2 (Section 3, Remark 1); arXiv:2406.18428v2 (Theorem 1.4, Question 1.3, the remarks on p. 3 and p. 4); arXiv:2606.30960v2 (Section 1, Theorem 1.1, definition of the width); arXiv:1905.09098 (Theorem 1, Lemma 2.3); arXiv:2004.10110 (Theorem 2); arXiv:2505.09200v3 (Sections 3 and 6.3.1); Hexagon 2612.02091v1, 2612.02994v1 (Theorem 1, Corollary 2), 2610.00650v2 (Theorems 1.1, A.1); Liu (Theorem 1.1); the abstract of Pullagurla. All quotations and numbers of statements are right. The bibliographic data agree with Crossref.
- Not opened: Jessen 1929, Jung 1901, Federer 1969, the book of Martini, Montejano and Oliveros. They are cited for standard facts.
- Search for earlier proofs of Theorems 1.1 to 1.5 (web, arXiv listings, Hexagon, until 22 December 2026): none found. Related texts that do not contain these results: Hexagon 2610.00561v2 and 2612.03774 (dimension 4), arXiv:2610.38257 (a necessary condition for minimizers), arXiv:2608.05125 (planar bodies with symmetries). They need not be cited.
- House style: author line, pdfauthor, the sentence in the Acknowledgments (once), claims of novelty, no internal words: in order.

## 7. Tests (evidence only)

| Script | Result |
|---|---|
| `check_numbers.py` | all numbers of Sections 1, 3, 4, 6; the coefficients of Lemma 4.1 in exact arithmetic |
| `best_const.py` | best constant of the argument in Section 4: 0.798506 |
| `check_sym.py` | Proposition 6.2, Step 3: 40,000 random cases with random blocks, no violation, largest |P+Q| = 2.000000; Lemma 6.3 for the ball: the n-th root of the quotient tends to 1 (0.990 for n = 1200) |
| `check_n3.py` | Theorem 1.5(a) for n = 3: the smallest quotient Φ(K)/Φ(M₃) over 300 random bodies is 1.0596 |
| `check_notmin.py` | the volumes in M1 (U₃ and U₄ by Monte Carlo: 3.362 ± 0.002 and 3.545 ± 0.003; literature 3.3635 and 3.5494); the first variation in Section 5 for n = 2: difference quotients −0.2278, −0.2215, −0.2184 for ε = 0.02, 0.01, 0.005, predicted limit −0.2153 |

I also looked for a body with Θ(K) < r_0, which would give r_∞ < r_0 by Theorem 1.3. For M_n the quotient Θ(M_n)ⁿ/r_0ⁿ tends to about 1.52. For small changes of M_n that keep the invariance under permutations the smallest value that I found is 1.38 (numerical, not a proof). So nothing is added to Section 7, item (1).

## 8. Files

- `code_audit1/fixes.diff`: md5 7e09a9214e5038be22fcc5ebb8a24f42; use `patch -p1` in the folder of the paper.
- `code_audit1/optional_1.diff`: md5 1f0898aa065a61fa9bdd89ae51495349; after `fixes.diff`.
