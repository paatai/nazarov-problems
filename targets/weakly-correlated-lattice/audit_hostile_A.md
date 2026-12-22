Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N073, zeros of the Gaussian entire function as a weakly correlated perturbation of the lattice)

Monday 21 December 2026. Started 16:17 PT; final version 16:41 PT.

**Audited version (final):** md5 `e73c20b04341b478b2a5130182895169` (526 lines). Read before it: `87c98ff2ced2ae79b6107eabcd79570a` (first reading; Theorem 3 there had the restriction |A|+|B| ≤ c_1 d) and
`e9426062cbf067c17be4983579b1b622`. The last change (`e9426062` → `e73c20b0`) renames the zeros of G and adds a remark on credit; I checked the diff. The rates in Theorems 1(c), 2, 3 are now e^{−cr}, e^{−cd}, not
e^{−cd^{4/5}} as in the task message, and Theorem 3 has no restriction on |A|+|B|. The blind reconstruction was not opened.

## 1. Verdicts

| statement | verdict | novelty |
|---|---|---|
| Theorem 1(a), (b): bijection, tail Ce^{−cR⁴} | **VALID** | PARTLY KNOWN: with log R in [ST06], [NS10]; without it only claimed, in an unrefereed manuscript that was removed (5.2) |
| Theorem 1(c): quasi-local function of i.i.d. labels, exceptional probability Ce^{−cr} | **VALID** (F2 recommended) | NEW AS FAR AS WE CAN TELL |
| Theorem 2(i) (B may be infinite, bound C\|A\|e^{−cd}) and (ii) | **VALID** | NEW AS FAR AS WE CAN TELL; without a rate it follows from known results (5.2) |
| Theorem 3: total variation, all finite A, B, bound C(\|A\|+\|B\|)e^{−cd} | **VALID WITH FIXES** (F1, F3: two clarifications of a few lines) | NEW AS FAR AS WE CAN TELL |
| Theorem 4: upper bounds of the JLM law for s ≥ CR | **VALID WITH FIXES** (F4, F5: wording and credit only; the proof is correct as it stands) | KNOWN as a statement on the zeros; new is only that it is read off from ξ |

No statement has to be weakened: the rate e^{−cr^{4/5}} or a size restriction in Theorem 3 is not needed. F1–F3 make definitions precise, F4–F6 correct credits and wording (Section 4); no argument changes.

**Does it answer N073?** Yes, for the question of [NS10, Section 2.1] as it is worded, once "weakly correlated" is given one of the two explicit meanings of the report. Two things are not covered: the word "Gaussian" in
[NS10, Section 1.4.2], and the JLM law for α < 1 (and all lower bounds). I recommend "solved (for explicit notions of weak correlation)" with these two remarks. See Section 5.

## 2. The points named in the task

1. **Labels and shifts of the lattice.** Correct. The phase s = σ/|σ| in the kernel is what makes M = F/σ (and not only |F|e^{−|z|²/2}) equivariant. I re-derived (1.4) from Legendre's relation and (1.6) from
   s(w+ω) = ε(ω)s(w)e^{i Im(ω̄w)}: the exponent of K(z+ω,w+ω)/σ(z+ω) reduces to zw̄−|w|²/2. Checked to 10^{−59} with σ from the theta series; without the phase s the identity fails completely (Section 6).
   Everything after 1.4 is defined through (M,τ,β) by rules that commute with Λ (half-open cells, lexicographic order, Re(e^{−iβ}a) inside a cell).
2. **Integer flow.** Correct. The increment of (1/2π)arg M along [v_1,v_2] is h(v_2)−h(v_1) mod 1, so g ∈ Z, |g−f| < 1, and g uses M on one side of one cell only. The h-terms telescope around a cell; the winding number is n(λ)−1 because M has
   one pole in Q_λ. Zeros on the grid have probability 0. There are no boundary effects, since the lattice is infinite and blocks are finite.
3. **The bound e^{−cL⁴}.** No theorem on large deviations in domains with bad boundary is used; Lemma 3.2 is self-contained. (E_1) moments of order p = ⌈L²⌉: P ≤ CL⁴exp(2L²log(2L²)−2ηL⁴). (E_2) |F| ≤ e^{−ηL²/2} on D(0,ηL) forces |ζ_n| ≤ e^{−ηL²/2} for
   n ≤ (ηL)², probability ≤ e^{−η³L⁴}. The rest is deterministic: Jensen (59.1+0.2 ≤ 60), ∫_{D(0,3L)}|U| ≤ CηL⁴ (discs of radius 2ηL, the term πs⁴/4 = 4πη⁴L⁴ is harmless), and ∫_{D(0,2L)}|∇U| ≤ Cε^{−1}ηL⁴+CεL² = C√η L³ for ε = √η L. The flow through
   *some* contour of radius ≈ R is then ≤ CκR² by averaging over the radius (5.2), so no contour is fixed in advance. This is why there is no logarithm.
4. **Greedy partition.** Termination: Lemma 7.1 uses only ℛ and τ, so there is no circularity with 5.1. (5.1), (5.2), (5.3), (5.5) (count (7·8)² = 3136), (5.6) checked with constants; C_6 does not depend on κ_0. Every boundary edge of B(c) is a boundary edge of an A(c') or a(c') with
   c' near c, because the owner is a function of the family of sets that contain the point and of τ.
5. **Tail in (b).** |ξ_λ| ≤ 14ℛ(λ) (I get 13·1.0205 < 14) and (4.3), a union bound over the pairs (μ,L) with |μ−λ| < 200L. Correct, for all R ≥ 0, without a logarithm.
6. **Rate in (c).** e^{−cr} instead of e^{−cr^{4/5}} comes from Lemma 4.1 (far apart bad discs have the product bound). See Section 3 for Lemma 4.1 and for Case B.
7. **Theorem 3.** No conditional densities are used, but an explicit injective shift of the noise. See Section 3.

## 3. Line by line: what I re-derived

**Section 1.** (1.1)–(1.3), (1.5): correct. (1.3) needs only that p is an integer. **Lemma 3.1.** G' is holomorphic on |ζ| < 10, D(ζ,3) ⊂ D(0,5) for ζ on ∂Q, ∫_{D(0,5)}|ζ−a|^{−1} ≤ 10π. Correct.

**Lemma 4.1.** (1) Wick's formula gives the permanent of the matrix (E g_iḡ_j) with row i repeated p_i = L_i² times (an integer, since L_i is a power of 2); a permanent is at most the product of the absolute row sums. For w ∉ Y_i∪Y_j: |z_i−w| ≥ 487L_i, 487²/4 = 59292 ≥ 59000,
and ¼|a|²+¼|b|² = ½|(a+b)/2|²+⅛|a−b|². So the product over i of e^{2ηL_i⁴}·CL_i⁴·(Ce^{−59000L_i²})^{L_i²}: correct. No independence of the 𝔅_i is used. (2) The passage F ↔ F_i costs only the change of η to η/2, η/4; with the threshold −(η/4)L² one has
|F| ≤ e^{−ηL²/5} on D(0,ηL), as η ≤ 1/10. (3) Cauchy–Schwarz over the 2^N choices of J. Correct.

**Lemma 7.1.** *Case A:* P(⋂A_i) ≤ ∏P(A_i)^{1/n_1} and Σ_v e^{−c|v|⁴/n_1} ≤ C√n_1 against 1/(n_1+1)!. Correct (r must be exponentially large in T, which is allowed). *Case B:* both λ_i and λ_{i+1} lie in D(μ_{i'},2202L_{i'}) because 200+2000+2 = 2202; after the big move from i to i* the
index i' cannot occur again, since otherwise λ_{j+1} ∈ D_{i'} with j+1 > i*. The used pairs (μ,L) are different elements of I', so their discs D(μ,10³L) are disjoint and Lemma 4.1 applies. Number of choices: (T+2)² for a small move, CL⁴ for (μ,y'), 2^{n+m} for the types. Since
L⁴ ≥ (T/2)³L, the factor e^{−cc_2T³r/16} beats exp((r/100T)log(2(T+2)²)) for large T; c, c_2, C do not depend on T. Correct.

**Lemma 7.2.** Step 1: r/400 = 2.5ρ, so a relevant bad disc cannot be centred outside D(λ,r/2). Step 2: chains from D(λ,r/10) stay in D(λ,r/5), and the neighbours of their points in D(λ,r/4). Step 3: 4.2ρ, 8.4ρ+2, 12.6ρ+4 < 30ρ, and 33ρ < r/10 = 100ρ. Correct.

**Lemma 8.1.** (G3): net of Cr²e^{4r} points; at each of them P{|T_zF(0)| ≤ Cre^{−2r}}·P{|(T_zF)'(0)| ≤ 2e^{−r/2}} ≤ Cr²e^{−5r}. The independence of T_zF(0) and (T_zF)'(0) is right, and (T_wH)'(0) = (H'(w)−w̄H(w))e^{−|w|²/2}. (G4) uses that β is independent of F. (β): arg(F̃/σ) = arg(F/σ)+χ, and (G2) excludes
a jump of h; so g̃ = g, hence ñ = n by (2.2); Rouché on |w| = e^{−r²/10} needs r²/40 > r/2+log 4. Correct.

**Theorem 1(c), Theorem 2.** On the good event the pair (cell, rank) of b(λ) is the same for F and F_Y, because by (7.1) it is a function of the integers and of τ. For infinite B: the label discs D(λ,d/3) and D(μ,d_μ/2) are disjoint, and Σ_{μ∈B}e^{−cd_μ/2} ≤ C|A|e^{−c'd}. Correct.
I tested the statement for infinite B against the rigidity of the zeros (number and centre of mass of the zeros in a disc are determined by the zeros outside): no contradiction, since the lattice points in the gap between A and B are not seen by ξ_B.

**Section 9 (Theorem 3).** This is the most delicate part. I found no gap.
- *Good event.* (g5): given F, failure has probability ≤ #I·4e^{−r²/5}/ε, #I ≤ Ckr⁴. All other parts are union bounds over k ≤ e^{r/10} points.
- *Frozen function.* |G−F|_* ≤ Cε near S uses |F−Ĥ_μ|_* ≤ ε Σ1.3^n/√(n!)+Cr²(1.3/3)^{r²} on Q_μ and the reproducing kernel. Since ε/ϖ = e^{−r²/900}, G has one zero ω_j in D(b_j,ϖ), and no other in D(b_j,4ϖ).
- *(9.4), (9.5).* T_{ω_j}ℓ_j(0) = 1 and the off-diagonal terms are O(re^{3r/2}ϖ). The matrix is within ke^{−r²/110} of I in the norm of ℓ^∞. So |y_j| ≤ 4e^{−r²/4} and ‖q‖ ≤ e^{−r²/5}, also for k up to e^{r/10}; this is why no size restriction is needed.
- *Claim 1.* (F+q)(a_j) = F(a_j)+q(a_j) = 0, and a_j is in the disc in which F+q has only one zero; so the recipe for V+𝔧q finds a_j. Correct. The rounded coefficients do not change, since |c_n(q;μ)| ≤ ‖q‖ ≤ e^{−r²/5}.
- *Claim 2.* For fixed frozen data the shift acts in a fixed k-dimensional space, x is standard Gaussian there and independent of V^⊥. The extension T̃ to a ball of radius e^{−r²/90} is holomorphic, bounded by e^{−r²/5}, so ‖DT̃‖ ≤ e^{−r²/6}; T̃ = T on 𝔹∩O because two zeros of F_j^x in the
  relevant cells are ≥ ½e^{−r} apart. Injectivity on O, the Jacobian |det_C(I+DT̃)|², and the density ratio (Σx_l T̄_l = ∫\overline{𝔧q}dV is controlled by the growth of F, not by |x|): correct. The images for different frozen data are disjoint by Claim 1: 𝖲(V) determines x̂, hence G, and the a_j, hence the ω_j.

**Theorem 4.** (10.1): 14·1.163 < 17, Vitali with factor 3. 10.3: Hölder ΣL_i² ≤ (ΣL_i)^{2/3}(ΣL_i⁴)^{1/3}, ΣL_i ≤ 2R from disjointness, union bound with 1/N! and Lemma 4.1. Correct.

## 4. Fixes (all minor; exact text)

**F1 (Section 1.3; used in (9.6) with a shift that depends on V).** After (1.6) add: "*Convention.* V is identified with the sequence of its coordinates in X. For Y' in a fixed countable family of finite unions of cells, their complements, and C, the coefficients ζ_n^{Y'} are linear series in
these coordinates that converge a.s. The set 𝔛 of all V for which all these series converge and sup_n|ζ_n^{Y'}|/(n+1) < ∞ is a linear space of full measure that contains L²(C). On 𝔛 we define F_{Y'} by these series. So F_{Y'}[V+φ] = F_{Y'}[V]+F_{Y'}[φ] holds for all V∈𝔛 and all φ∈L²(C) at the same time."

**F2 (Section 7, definition of Φ_r).** Replace "if the recipe cannot be carried out for λ (no owner, not enough zeros, …) put Φ_r(𝔇) = 0" by: "The recipe is *executable* for λ if λ has an owner c, the block of c and the blocks of all c' with G(c'→c) > 0 lie, with their lattice neighbours, in D(λ,r), these
neighbours have owners, E ≤ n holds for c and these c', and c holds |B(c)| zeros after the exchange. This depends only on the integers n, g and on τ. If the recipe is not executable, put Φ_r(𝔇) = 0."

**F3 (Section 9.1, after (g5)).** Add: "As 𝒵∩Λ = ∅ a.s., ξ_{λ_j} ≠ 0; so (g3) implies that the recipe is executable for F, and by Lemma 8.1(β) also for F_j and for F+q."

**F4 (Section 0, Theorem 4, and Section 10: what is used).** Add at the end of Section 10: "Theorem 4 does not follow from Theorems 1(c), 2, 3 alone: their exceptional probabilities e^{−cr}, with r ≤ R, are larger than e^{−cR^{3α−2}} for α > 1. The proof uses (6.2) and the product bound of Lemma 4.1."
(Otherwise a reader could think that the decay of correlations explains the JLM law.)

**F5 (Section 10.3, first lines: credit).** Replace "These orders are known up to R^{±ε} from [NSV08], …, and for α ≥ 2 from [ST05], [Kr06]" by: "These upper bounds are known. For fixed 1 < α < 2 the proof in [NSV08, Section 3] ends with exp(−cR^{3α−2}), without ε (the theorem there is stated with ε); α = 2 is [ST05]; for
α > 2 the bound of [Kr06] is stronger, exp(−(α/2−1)(1+o(1))R^{2α}log R); the lower bound exp(−CR^{3α−2}) for 1 < α < 2 is also in [Kr06]."

**F6 (Section 11 and "What remains": credit for a soft version).** Add: "Without a rate, a weakly correlated ξ can be obtained from known results. By Bowen, Kun and Sabok ([BKS], *Perfect matchings in hyperfinite graphings*, arXiv:2106.01988v2, Theorem 1.1) a hyperfinite one-ended bipartite graphing with a positive measurable fractional perfect matching has a measurable perfect matching; Timár
[Combinatorica 43 (2023), 421–427, Theorems 1 and 4] derived from it factor matchings of stationary processes that have equivariant allocations. With the weights m(Q_λ∩B(a))/π, B(a) the gradient-flow basins of [NSV07], this gives a perfect matching of Λ and 𝒵 that is an equivariant function of 𝒵 itself, with the tail of the
basin diameters. As 𝒵 is mixing, so is this ξ. The argument gives no rate of decorrelation." In "What remains" replace "a matching that is a factor of 𝒵 alone" by "a matching that is a factor of 𝒵 alone and has a *rate* of decorrelation". One more related reference: J. Buckley, M. Sodin, *Fluctuations of the increment
of the argument for the Gaussian entire function*, J. Stat. Phys. 168 (2017), 300–330, arXiv:1608.05590 (the increments of arg F along curves).

## 5. Does the theorem answer the question of the source?

### 5.1. The exact words (read in the arXiv sources)
- [NS10, Section 2.1], after Theorem 2.1: "It would be interesting to find a version of Theorem 2.1 with weakly correlated perturbations ξ_{k,l} at large distances. This could shed some light to the reasons hidden behind the Jancovici-Lebowitz-Manificat Law."
- [NS10, Section 1.4.2]: "Unfortunately, we do not know how to represent random complex zeroes as independent, or weakly correlated, Gaussian perturbations of the lattice points, so we cannot use the heuristics given above."
- [ST06, Introduction]: "Our construction of the matching between the flat CAZP and the lattice points √π Z² is not explicit. For this reason, the main theorem gives no information about correlations between ξ_{k,l}. On large distances, the correlation function of the underlying Gaussian process decays rapidly (see for
  example [SoTsi, Sect. 3.2]). Probably, ξ_{k,l} can be chosen as to be nearly independent on large distances. It is also compatible with the result of [SoTsi3]. On small distances we expect a negative correlation, for two reasons: …"
- Also [NS10, Section 2.1]: "It seems that the question about the existence of a matching between the lattice and 𝒵 with tails decaying as exp(−cλ⁴) remains open …" (this is sheet N063).

None of these texts defines "weakly correlated".

**Assessment.** (1) The request of Section 2.1 is a construction. Theorem 1 is a version of Theorem 2.1 with a better tail, and Theorems 2, 3 give exponential decay of covariances of Lipschitz functions and of the total variation (β-type) coefficients for finite sets. Both are standard meanings of "weakly correlated at large distances", and (c)
is stronger than what the restatement on the sheet asks ("a quantitative decay of covariances (or of mixing coefficients) in the distance"). It also confirms the "Probably" of [ST06]. So the question is **solved** in this sense. (2) It is not a representation by *Gaussian* perturbations: (b) excludes Gaussian ξ_λ. For independent
Gaussian perturbations such a representation is impossible ([NS10, Section 1.2]: the variance of smooth linear statistics tends to a positive limit for them and to 0 for 𝒵); for weakly correlated Gaussian ones nothing is said. (3) The hope behind the question (the JLM law) is fulfilled **in part**: upper bounds for α > 1, by the block structure (F4);
nothing for ½ < α < 1, and no lower bounds. The sentence "Ideally (c) should be strong enough to run the heuristic above" of the sheet is therefore not fully reached.

### 5.2. Novelty: does it follow quickly from known results?
- [ST06], [NS10, Theorem 2.1]: marriage lemma and averaging; no information on correlations, by their own words. No.
- [NSV07]: the basins are a factor of F, almost independence for distant discs. Together with [BKS] and Timár's argument this gives the *qualitative* statement (correlations tend to 0), see F6. I checked the hypotheses: the weights are positive on the edges by definition, the action of Λ is amenable (hyperfinite), and the graph is locally finite and one-ended (by the
  long gradient curve theorem of [NSV07] a bounded set meets finitely many basins, all bounded; so neighbouring cells stay connected outside a bounded set when finitely many basins and cells are removed). With the modified basins of [NSV07, Theorem 1.7] (their algorithm is explicit and can be run on a grid that is invariant under Λ) the tail would be e^{−cR⁴(log R)^{−3/2}}. **So the weakest reading of N073 was within reach of the literature, although I found it
  nowhere stated.** It would not settle the restatement on the sheet, which asks for a *quantitative* decay: no rate can be extracted from [BKS], a measure-theoretic existence theorem. The quantitative statements need the integer-valued local flow, and this is the new idea.
- Chatterjee–Peled–Peres–Romik (gravitational allocation), Hoffman–Holroyd–Peres (stable allocation), Holroyd–Pemantle–Peres–Schramm, Timár: factor allocations and matchings, with tails for Poisson points (the stable allocation exists for every ergodic process); no decay of correlations of a displacement field. No.
- Dereudre–Flimmel–Huesmann–Leblé (2405.19881), Lachièze-Rey–Yogeshwaran (2402.13705), Butez–Dallaporta–García-Zelada (2404.09549), Huesmann–Leblé (2404.18588), Lachièze-Rey's survey (2510.18392): moments of ξ versus hyperuniformity; existence of ξ with finite moments. Klatt–Last–Lotz–Yogeshwaran (2506.05907), Flimmel (2503.12179, 2610.24650): mixing of
  ξ is an *assumption* there. None constructs a weakly correlated ξ for 𝒵. No.
- Elboim–Spinka–Yakir (2506.16873): invariant, not a factor; "We do not know whether the logarithmic correction can be removed for the GEF zeros".
- The removed manuscript of 15 December 2026 (see `catalog/recheck/C.md`; a cached text was read): claims an *invariant* matching with tail e^{−cr⁴} for 𝒵 and Ginibre, by signed real fluxes through dyadic squares, Hall's theorem and averaging. It says itself that it gives no factor; no word on correlations. The rule "outward flux ≤ half of the sites" is common to both.
- Pete–Timár: only the title and the abstract of a talk (26 October 2026) on *i.i.d.* perturbed lattices. I could not compare it. This is the one item to watch before a paper is written.

Searches: eight web searches on 21 December 2026 (factor matchings, perturbed lattices, weakly correlated displacements, GEF zeros, Ginibre, finitary codings, basins and correlations, increments of the argument), and the sources of the papers above.

**By-product.** Theorem 1(b) answers part (ii) of sheet N063, and T(z) = λ+ξ_λ for z ∈ Q_λ answers part (i). (T^{−1}{a} is a cell, of area π, and |T(z)−z| ≤ |ξ_λ|+√(π/2).) This audit covers these statements too.

## 6. Numerics (evidence only; `code_audit_A/`)
- `check_identities.py` (60 digits, σ from the theta series): (1.4) holds to 1.4·10^{−59}; (1.6) to 4·10^{−60} for a noise on 144 points of a Λ-periodic grid and ω = √π(2−i); without the phase s the relative error is of order 1.
- `full_matching.py` (independent of the constructor's code; every cell uses its own Taylor expansion, zeros from polynomial roots). Windows of 65×65 cells, seeds 2 and 3: g integer up to 4·10^{−16}, no violation of antisymmetry or of (2.2) in 4225 cells, mean |g| = 0.23, max |g| = 1. Blocks of Section 5 at constant scale 4, 5, 7 cells: all 2164 inner blocks can
  export; after the exchange each of the 1310 blocks whose neighbours are also inside the window holds exactly |B(c)| zeros, and no zero is used twice.

## 7. Remarks (not needed for the verdict)
1. *The covariances sum to zero.* For ξ as in Theorem 1, Σ_{μ∈Λ}Cov(ξ_0,ξ_μ) = 0 as a real 2×2 matrix. Indeed, for h ∈ C_c^∞ the linear part of Σ_λh((λ+ξ_λ)/R) has variance → π^{−1}∫⟨C∇h,∇h⟩dm, C the sum of the covariances (Theorem 2(ii)); the quadratic remainder has variance O(R^{−2}) by (b) and Theorem 3; the variance for 𝒵 tends to 0. So
   ∫⟨Cx,x⟩|ĥ(x)|²dm(x) = 0 for all h, and C = 0. This is consistent with the negative correlations at small distances expected in [ST06], and it shows again that independent perturbations are impossible.
2. The natural limit for the rate is e^{−cd²}, as for F. The rate e^{−cd} comes from the greedy chains and from (G1)–(G3).
3. The constants are absolute but far from anything visible: C_6 = 3136·2·912·4 ≈ 2.3·10⁷, so κ_0 ≈ 8.5·10^{−11}. As the mean of w(μ) is about 0.9 (Section 6), the event Bad(μ,L) is typical for L up to about 10^{10}, and typically ℛ ≥ 10^{10}. This is harmless for the theorems (all estimates are for large scales, with C adjusted),
   and the numerics indicate that blocks of a few cells already work.

## 8. Not checked
The texts of Holroyd–Pemantle–Peres–Schramm, Chatterjee–Peled–Peres–Romik, Krishnapur (statements taken from [NSV08] and the abstract), and any text by Pete and Timár. The application of [BKS] in F6 is an argument of this audit, checked only as described in 5.2; the sheet text therefore says "should give".

## 9. Text for the sheet
`code_audit_A/n073_text.tex` (status line, three items for "Previous results", the section "Our progress", five bibliography entries). Compiled in a copy of the sheet under /tmp: no errors, no overfull lines. It claims exactly Theorems 1–4 above, says in which sense the question is answered, and what is not achieved.
