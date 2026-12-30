Curated by Paata Ivanisvili

# Hostile audit: N223, o-minimal text

Started: Tue Dec 29 11:08:30 PM PST 2026. File under audit: older_texts/n223_ominimal_text.md
md5 of the audited file checked: 4f1f416bb4422f3d655cc9112e58f9e5.

**Conflict of interest (please read first).** I am the author of `lebesgue-constants-nonconvex-2/constructor_A.md`, written on 29 December 2026 before I saw this text. Its Theorem M has the same dichotomy with weaker numbers (N^{1/4} instead of N^{1/2}; constant c(W) instead of c(n)). The notes under audit are older (about 15:25 PT; mine about 22:05 PT), so the priority inside the project is theirs. An independent proof makes me less likely to look for an error in the statement; so the steps that differ from mine (Lemma P with exponent 1/2, the constant c(n), the cusp paragraph, Lemma W) are checked line by line, and a second auditor without this conflict is advisable if the statement goes on the sheet.

## Log
- (between 23:08 and 23:14 PT) Quotations checked against `problem.tex` and `paper/lattice-lebesgue/main.tex` (t:stable, t:tame, l:grid, list of open questions, items 3 and 4): verbatim and correctly used. (iv) with ε = 1/2 gives the constant c(n)(4n)^{-n}; t:tame(1) does give a constant that depends only on n.
- (between 23:08 and 23:14 PT) **Credit issue (to be fixed).** The planar case of (α) is older than the credits say. L. Brandolini, *Estimates for Lebesgue constants in dimension two*, Ann. Mat. Pura Appl. (4) 156 (1990), 231-242, DOI 10.1007/BF01766981 (abstract, excerpts of the text and the zbMATH review read, not the full paper): for the interior of a closed curve in R^2 that consists of finitely many C^5 pieces, on each of which the curvature is identically 0 or vanishes at most at the end points, and is not identically 0 on at least one piece, the Lebesgue constants have the order N^{1/2}; the review adds that this is best possible because polyhedra have logarithmic growth. Also E. Liflyand (1986, 1989), quoted as Theorem 1.3 in his survey (arXiv funct-an/9501003, read): a piece of the boundary of class C^{[(n+2)/2]} with a point where no principal curvature vanishes gives cN^{(n-1)/2}; for n = 2 this is Lemma P for ONE set, b = 0. Brandolini 1993 (abstract and introduction read) needs a boundary of class C^{[n/2]+5} and nonzero Gauss curvature. The sheet cites only the 1993 paper.

## Table: step - what I checked - result (saved 23:14 PT)

| Step | Checked | Result |
|---|---|---|
| Lemma P (1) window | FT of φ∗φ is (FT φ)^2 >= 0 because φ is even; total mass ψ(0) = ∫φ^2 = 1; the measure acts by translations and unimodular factors | ok |
| (2) points on Γ | abscissas of two lattice points on NΓ+b differ by >= 1/√17 (slope <= 4rk_1 <= 4), so <= CN points, each with weight <= ψ(0) = 1 | ok |
| (3) boundary term | integration by parts in η: first term ψ(x,g(x))e(..)/(2πiξ_ν), second one O(ξ_ν^{-2}); |ξ| <= √(17/16)|ξ_ν| | ok |
| (3) stationary point | g' increasing, |g'(x)| >= k_0|x|, so |x_σ| <= σ_0/k_0 = r/4; |g(x_σ)| <= k_1r^2/32 <= r/32; ψ > 0 on |y| < 2r | ok |
| (3) size | inner part: |ξ_ν|^{-1/2}(a(x_σ)|∫_{-K}^{K}e(γs^2/2)ds| + o(1)), full integral |γ|^{-1/2} >= k_1^{-1/2}; outer part <= C/(k_0K)|ξ_ν|^{-1/2} (monotone derivative, bounded variation of a). First K, then ρ_0; depends only on k_0,k_1,r,ω,φ | ok |
| (4) sum - integral | split ψ_N 1_D = ψ_N - ψ_N 1_{D^c}. The far part gives O((1+d)^{-A}); here one needs that the segment from x to the support of the far part crosses NΓ+b: true in the disc of radius 3rN; outside of it the second error term takes over. The smooth part: Poisson, FT of ψ_N at |t+m| >= 1/2 | ok; the word "segment" argument is missing in the text (cosmetic) |
| (4) L^2 | ∫(1+dist)^{-2A} <= C·length = CN | ok |
| (5) order of constants | c_2, c_3, C are fixed before κ; then N_0 >= 2ρ_0/κ. Main term κ^{1/2}N^{1/2}, errors CκN^{1/2} | ok |
| Decomposition | cells are locally closed, so E is closed; dim(cl S∖S) < dim S; type locally constant and definable | ok |
| Case A | nonzero symmetric form has v with II(v,v) ≠ 0; transversality and II ≠ 0 are open conditions; the base point of the section is a point of the section curve near p', not p' itself; k_0,k_1,ω,r uniform for |y-p''| <= ρ because Φ ∈ C^2; dependence on b only through j | ok |
| Case B | O∖E connected (projection of E has measure 0 in the hyperplane); unbounded O give 0; S = ∅ is impossible (then W△∅ would have no interior points) and is covered by the argument | ok |
| (N) in case (β) | W△P has dimension <= n-1, so it is a finite union of cells in each of which one coordinate is a function of the preceding ones: <= CN^{n-1} lattice points for all b. This replaces the grid lemma and needs no family version | ok, simpler |
| constant | t:tame(1): c(n); (iv) with ε = 1/2: factor (4n)^{-n} | ok, depends only on n |
| Test example | recomputed: 6.16, 8.57, 11.63, 15.56 for W; 5.81, 7.46, 9.25, 11.21 for the triangle (coarser grid) | reproduced |

## Remaining statements
**Cusps (fixed W, lengths -> 0).** Let D be the base set. At distance > s from ∂D only finitely many cusps are present, so there W is a finite union (outwards) or D minus a finite union (inwards) of sets bounded by arcs ξ = x_i ± te^{-1/t}; (te^{-1/t})'' = e^{-1/t}/t^3 > 0, so these arcs are strictly curved. If a cusp changes D at all, it changes D at some distance s > 0 from ∂D; the boundary of the finite union contains an open clean arc there, and Lemma P applies. Correct. (C1) already forces h_i -> 0, so (xi) adds only uniformity in K.
**Further necessary condition (n = 2, never checked before).** Let A, C be the ends of a chord of length ℓ, B a point of the graph at height h > 0 over it, O = midpoint - M·(unit normal). Then |A-O| = |C-O| <= M + ℓ^2/(8M), |B-O| >= M + h, and points of the piece on or below the chord have distance <= M + C/M. So for large M the farthest point q is an inner point over the chord; the piece lies in the disc |x-O| <= |q-O| and meets its tangent at q only in q; the tangent is not vertical. So q is exposed for the region under the graph, which has the horns of (ii)(b) by the Hölder condition; (iii) and (iv) give (N) with c(n, exponent). Correct; if the point lies under the chord, use the region above.
**Lemma W.** Re-derived: reduction to α >= c_0; law of a random coset; expected number of columns with |V_u| < N^{-β} is O(N^{c_0/4+c_0/4-c_0}); of columns with |V_u| >= N^{-β}, s < N^{-α}: N_1N^{-c_0} = O(N^{-3c_0/4}), so typically there are none; the number of columns with s(V_u) >= N^{-c_0} is typically >= c_1N_1 (approximate a fixed set {s >= δ_0} of positive measure by finitely many intervals and use Markov's inequality); (F) with h <= 1. Correct.

## Issues
1. **To be fixed (credit).** Replace the credit by: "Lemma P for one set and b = 0 is known: E. Liflyand (1986, 1989; Theorem 1.3 of his survey), and L. Brandolini, Ann. Mat. Pura Appl. (4) 156 (1990), 231-242, who proves the order N^{1/2} for planar domains bounded by finitely many C^5 arcs of which at least one is curved and notes that polygons have logarithmic growth. New: uniformity in b and in the parameters, plane sections for n >= 3 with one nonzero principal curvature, and the dichotomy for all definable sets."
2. **To be fixed (reference).** C^2 cell decomposition and dim(cl S∖S) < dim S are used without a source: van den Dries, Miller, Duke Math. J. 84 (1996), 4.2 (C^p cells, every p, every o-minimal expansion of the real field) and 4.7.
3. **To be fixed (Lemma W, example).** "of arbitrary lengths <= 1" must read "of arbitrary lengths between δ_i and 1". For a hair of length ℓ_i << δ_i the claim s >= δ_i is false, the lines that meet it have measure about δ_i, and with suitable ℓ_i there is no free window for a sequence of N.
4. **To be fixed (Lemma W, last sentence).** Add "whose boundary has upper Minkowski dimension < 2"; for ONE sequence of N valid in all directions quote the sentence of the sheet on λ_j and use the proof of Lemma W along that sequence.
5. **Cosmetic.** In the cusp paragraph add "if at least one cusp changes the set" (a square without cusps has only ln^2 N). In (4) of Lemma P add: "the segment from x to a point of the far part crosses NΓ+b".

## Verdicts
| Statement | Verdict | Novelty |
|---|---|---|
| Lemma P | VALID | known for one set and b = 0 (Liflyand 1986/89, Brandolini 1990); the uniform form is routine |
| Theorem O, (α)/(β) | VALID WITH FIXES (1, 2) | n = 2, piecewise C^5 boundary: Brandolini 1990; n = 2, all o-minimal structures: both paper audits of this project (22 December); n >= 3: new as far as I can tell |
| (N) with a constant c(n) for all definable sets | VALID | new: closes open item 3 of the paper, and item 4 for definable sets; stronger than (v) of the sheet |
| Cusps with lengths -> 0, fixed W | VALID (cosmetic fix 5) | new on the sheet, easy |
| Further necessary condition (clean Hölder arcs are straight), n = 2 | VALID | new on the sheet, easy consequence of (iii) |
| Lemma W | VALID | generalizes the first part of (xii)(c); new, small |
| Lemma W, example and last sentence | VALID WITH FIXES (3, 4) | - |

**Scope.** The conjecture (all bounded W containing a ball) stays open. The theorem removes the sentence "Also open are bounded sets ... definable in an o-minimal expansion ... not polynomially bounded" from the sheet, for every n.
**Not checked:** the proofs of t:tame(1) and t:stable (audited earlier; only their statements were compared); the full text of Brandolini 1990.

## Consequences for my own report (constructor_A.md, md5 8f27efcb8f1d235b03cbd2c487468575)
1. Its Theorem M is contained in Theorem O, which is older and stronger (N^{1/2}, c(n)). Only one of the two should go on the sheet: Theorem O. My "new for n >= 3" has to be read with this priority.
2. **Error in my Section 5.1(c)** (and in my final message): I said that the item "cusps at all places and at all scales" contains the lattice statement for arbitrary thin collars. For a FIXED set W with cusp lengths -> 0 this is false: the longest cusps have clean curved sides, so ||Z^2 ∩ NW|| >= cN^{1/2} for N >= N_0(W). The claim is true only for the version with constants that are uniform over all families of cusps.

**Which sheet was compared.** My local checkout is from 29 December, 16:37 PT. The current remote sheet and paper (main, last commit 29 December, 19:34 PT) were read as well: the o-minimal item and the question on the constant c(n) are still listed as open there, and the items used above are unchanged.

Finished: Tue Dec 29 11:20:33 PM PST 2026.
