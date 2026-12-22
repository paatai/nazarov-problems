Curated by Paata Ivanisvili

# Hostile audit A: `basins-at-maximum-order` (N067, part (b))

File audited: `constructor_A.md`, md5 09167745e3bca5f7e22db5261fed9ebb (unchanged during the audit). Tuesday 22 December 2026, Pacific time. Started 04:37 PT; verdict saved 05:22 PT (first complete version); final version, same verdict, with small corrections of the report and the runs with other seeds: 05:30 PT. No `blind_*` file of the target was opened before this version was saved.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 3 (cheap branching, deterministic) | **VALID** |
| Theorem 1: P⁰{M ≥ m} ≥ e^{−Cm} for all m ≥ 1 | **VALID WITH FIXES** (W1, W2: two sentences in Section 5.3; no estimate changes) |
| Corollary 2: e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}, and the same for the area of A(p) | **VALID** (with W1, W2; the upper bounds use Theorem 2 of `targets/basin-counts-chains`, which is recorded as verified there; I checked its statement and that the definitions of M and P⁰ agree, but I did not audit its proof again) |
| (F3): M(p) ≥ \|A(p)\|/π | **VALID** |
| Novelty | new as far as I can tell (Section 5) |
| N067 | part (b) is answered. Part (a) is on record as answered. With both, every question of the sheet is answered: **solved** (Section 6) |

How the proof was checked: two complete readings; in both, every inequality of Sections 3–8 was derived again by hand, with the constants. The numerics of Section 4 are evidence only; no step of the proof depends on them.

## 2. Required fixes

**W1 (Section 5.3, definition of O(z)).** O(z) is not defined when z lies on the end part of a bar: ℓ_j−R_j < s ≤ ℓ_j on a bar that is not the root (also for leaves), ℓ_J−R_J < |s| ≤ ℓ_J on the root. Lemma 13 applies Lemma 4 to arbitrary points z_e of elements, so also to these. *Fix:* add
> (iv) z on one of the remaining end parts: O(z) = {B}.

Lemma 4 stays true with the same proof. If A = B: the last junction has position ℓ_j−2R_j, so all junctions of B and all children have distance ≥ R_j; the other elements have distance ≥ R_{j−1} by (G2); a leaf has no other elements. If A ≠ B: z ∈ C with s > R_{a−1}, or z ∈ Γ_C∖C, and the text covers both cases. Lemma 5 is stated for all z_0 ∈ Γ; with (iv) it holds as stated. Sections 6–8 use O(z) at a point of an end part only in Lemma 13.

**W2 (Section 5.3, convention).** The point c is both a junction of the parent and the foot of the two children. For "the lowest bar A such that Γ_A contains z and e" and for the bound e^{2.5a+0.1} in Lemma 5 one has to say: *the junction c counts as an element of the bar that carries it (and of the ancestors of that bar), not of the children with foot c.* The proof of Lemma 4 uses this convention tacitly.

*Optional.* (O1) Section 12: the weight is e^{|Re z²|/8} on |Im z²| ≤ 1/n, not e^{|z|²/8}; and what is used is the density of polynomials on a *strip* (Lemma 2), not only on the line. (O2) "Q large" is very large: λ < ϖ²/4, that is Q^{−3/2} < n^{−8}/4, holds only from about log Q = 31 on. This is harmless for a statement with inexplicit constants, but the constant C of Theorem 1 is astronomically large, and the text should say so once.

## 3. The seven points of attack

**(1) Theorem 3.** *Existence of the polynomial.* Lemma 2 is correct. The space of continuous ψ on the closed strip with ψe^{−c_0|Re X|} → 0 contains φ_h and all polynomials; an annihilating measure λ has ∫e^{c_0|Re X|}d|λ| < ∞; Φ(ζ) = ∫e^{iζX}dλ is holomorphic in |Im ζ| < c_0 and all its derivatives at 0 vanish, so Φ ≡ 0; φ̂ decays like e^{−β''|ξ|} with β'' > β, so Fubini applies on the whole strip. The hypotheses hold for φ_h: in X = z² it is holomorphic for |Im X| < π/n, real on ℝ and O(e^{−|Re X|/2}) in both directions (this needs n ≥ 1 only). It is important that the approximation holds on a strip of width 2/n and not only on the line: Cauchy's estimate then controls derivatives at the cost of powers of n.
*Inequalities.* Lemma 3(a): |T_h| ≥ 0.7e^{−3}e^{|Re z²|/2} = 0.0349…e^{…} ≥ (1/40)e^{…}. Lemma 3(b): the two formulas for Re(zσ), Im(zσ) are right; (E²+0.54E)/(1+E)² increases in E, value 0.385 at E = 1; (1+0.54E)/(1+E)² decreases, value 0.269 at E = e^{1/2}. The error is ≤ 40τe^{−3|Re z²|/8} relative to T_h. Correct.

**(2) The global construction.** *Fock norm.* A(s)² ≤ e^{5j+0.2} on level j and n_jℓ_j = n_0ΔQ(2/Q)^j, so ‖F‖² ≤ C_Qn_0Σ(2e⁵/Q)^j. The bounded number of overlapping elements is proved by an independent set in a graph with out-degrees ≤ 3 (a share ≥ 1/7; the text claims 1/9). *Interactions.* For a given point there is exactly one lowest common ancestor on each level a, with at most C_Q^{a+1} elements below it at distance ≥ R_{a−1} ≥ ΔQ^{max(a−2,0)}: the sum of the tails converges doubly exponentially and is uniform in J. *Levels.* (5.2) works because the drop h ranges over a finite set with mesh 0.1; all bars of level j have amplitude between e^{2.5j−1} and e^{2.5j+0.1}. *One maximum.* The set S is a connected neighbourhood of the tree without its end parts, it is invariant under the ascending flow and contains exactly one critical point p_*. So every point of S∖{p_*} lies on a curve that starts at p_*. The basins are not constructed one by one: they are counted by area, |S| ≥ c_Qn_0 and each basin has area π. This is rigorous, by (F3).

**(3) Sensitivity of the flow along a flat crest.** This is the heart of the matter, and it is handled correctly. (a) The crests are not flat: on level j the potential has the slope μ_j = 1/(2ℓ_j) towards the root, so the total drop along a bar is ≤ 1. (b) The allowed error on level j is ε_j = e^{−Δ}ℓ_j^{−2} ≪ μ_j. So the direction is controlled by a margin, not by fine tuning; and transversally the flow contracts at rate ≥ ½. (c) The price is log(1/ε_j) ≤ C_Q(1+j) for each of ≤ C_Q(1+j) coefficients per unit of length. The level j has length n_0(2/Q)^j·ΔQ, so the total price is C_Qn_0Σ(1+j)²(2/Q)^j ≤ C_Qn_0. This is why log m disappears: high precision is needed only on the few long bars. The longest bar has length about m^{½+O(1/log Q)}, not m. (d) *Effect of the children on the parent* (Lemma 6): it is of size n(θ_1+μ_{j−1}+τ+e^{−n/2})e^{−x²/8}, against the slope θe^{−|x|}+μ_j. (e) *Effect of the parent on the children* (Lemma 8): here θ ≫ θ_1, and the proof works only because the density of the parent is odd near the junction, so that its slope acts on the axis of the child in second order: θ² = θ_1·n²/(2Q²), nτ/θ_1 = 2n³/Q². I derived this again and tested it numerically with a control (Section 4). (f) *Critical points off the axis* (Lemma 9(b)): the comparison needs n⁵θ and n⁶θ small; correct.

**(4) Palm probability; a true maximum.** Proposition 11 gives, for every f that satisfies (5.6), a nondegenerate local maximum p_* at distance ≤ 2 from the centre of the root (strict concavity of U_f on the rectangle |s| ≤ 1, |ν| ≤ w(R); 2γ(1) = 0.484 ≥ 0.4). The invariance of S is checked at every type of boundary point: ends, sides of main parts, foot parts below and above height 2, corners and kinks. The passage from 3π·E#{p ∈ [0,1)²} to [−2,2)² gives the factor 3π/16; the intensity 1/(3π) is right. The event is symmetric about F, so (F2) applies; Šidák's inequality is applied to countably many jointly Gaussian real variables, in its product form. Constants: Σ2^k/√k! = 22.9 ≤ 50; P{|X| ≤ r/√2} = erf(r/√2) ≥ 0.68r ≥ r/2 for r ≤ 1; 4^k/√k! ≤ 2^{−k} for k ≥ 64e.

**(5) The quoted facts.** *[NSV]* (arXiv:math/0510654v3, read for this purpose): Theorem 1.2 (area π, the basins cover ℂ up to countably many smooth curves), Lemmas 2.4–2.6 (invariance), Lemma 7.2 (nondegenerate critical points). They say what is quoted. *`basin-counts-chains`*: Theorem 2 has the same definition of M and of P⁰; range m ≥ 2, and m = 1 is trivial. Its status there: hostile audit VALID, blind reconstruction VALID. For the area, {|A(p)| ≥ a} ⊂ {M(p) ≥ a/π}. Correct.

**(6) Numerical test.** Section 4. Trees with two generations of branches behave as claimed.

**(7) What remains of N067.** Section 6.

*Further checks without result (no error found):* choice of the parameters in the order Q; n, θ, θ_1, τ, ϖ, λ, p_h; R; Δ (no circle); phases κ (the tree has no cycles); J = 1; the foot of a child inside the strip of its parent; kinks of the strip functions; the part of a child between R_{j−1}−1 and R_{j−1}; negative slope of the root bar on the other side of the centre; Lemma 1 near the ends of a bar (used only at distance ≥ R_j).

## 4. Numerics (own code, `code_audit_A/`; evidence only)

The true parameters cannot be simulated (log Q ≥ 31). Two kinds of tests were made.

*(A) The lemmas with the relations of the proof between the parameters.*
- `check_junction.py`: Lemma 3(a), (b) at 4.8·10⁶ random points, n = 2..40, h ∈ [1,3]: no violation; worst values 0.0498 (claim 0.025), 1.0003 (claim 0.75), 2.0000 (claim 0.5).
- `check_lemmas.py`: Lemmas 6, 8, 9(b) with Q = 30, 100, 300, 1000, n = ⌈8 log Q⌉, θ = 1/(2Q²), θ_1 = θ/n², exact φ_h (τ = 0), h = 1.4, 2, 2.6. The gradient divided by the claimed lower bound (without its constant c): Lemma 6 ≥ 0.52, Lemma 8 ≥ 0.86, Lemma 9(b) ≥ 1.0. For h = 1.4 the values of Lemma 8 fall with Q (1.00, 1.00, 0.90, 0.87); the slope of the child alone gives the positive limit 0.69 (`lemma8_limit.py`). *Controls:* without the slope on the child the ratio of Lemma 8 is negative (−0.02); with an even instead of an odd density of the parent it is −2917. So both devices are needed. *A failed run, and why:* with bars cut at |s| = 14 the ratio of Lemma 6 was between −20 and −24000. The cut has distance 5 from the point |x| = 9 and its effect e^{−25/2} is larger than θe^{−9}; the lemma assumes distance ≥ R_j. With cuts at 20 and at 26 the ratio is 0.523 in all cases.
- `junction_gradient.py`: the disturbance of the main crest as a function of the Fock norm N of the correction. It decreases when N grows, but slowly (n = 2: 0.032 at N = 2, 0.021 at N = 7·10⁴). No rate is claimed.

*(B) Trees with softer parameters* (`tree_flow.py`, `tree_depth2.py`, `tree_seeds.py`): h = 2, n = 1.5, slopes 0.06, a correction P with norm 0.156; random remainder λ·(Gaussian entire function). For each tree: zeros, critical points, end points of the ascending curves from a grid and from points on and beside all crests (offsets 0, ±0.15), zeros reached from A(p).

| Tree (half-lengths) | without P (λ = 10^{−5}) | with P, λ = 10^{−4} | with P, λ = 10^{−3} |
|---|---|---|---|
| A: root 9, 2 bars of 5 | 3 maxima on the crests, share 0.38 | 1 maximum, share 1.000, \|A\|/π = 117, 147 basins | 1, 1.000, 103, 134 |
| B: root 16, 4 bars of 5 | 5, 0.19 | 1, 1.000, 184, 220 | 1, 1.000, 168, 205 |
| C: root 12, 2 of 8, 4 of 4 | 7, 0.13 | 1, 1.000, 179, 224 | 1, 1.000, 150, 194 |
| C2: root 15, 2 of 11, 4 of 5 | – | 1, 1.000, 261, 315 | 4, 0.968, 189, 252 |
| C3: root 12, 2 of 14, 4 of 5 | – | 1, 1.000, 292, 358 | 5, 0.950, 201, 266 |

("Share": part of the tested crest points that ascend to the maximum p at the centre of the root. Seed 7. Five more seeds for A, B, C at both values of λ, `tree_seeds.txt`: 1 maximum on the crests in all 30 runs; share 1.000 in 29 of them and 0.999 in one, C with λ = 10^{−4}.) In all cases the number of basins found is ≥ |A(p)|/π, as (F3) says.
- *The first version of P failed.* I first fitted P with a bound on its norm only. The trees with one generation were fine, but in C, C2, C3 the smallest bars were lost (share 0.83–0.89). Near the crests this P is as good as the final one; but its size at distance 10 was 10^{−2}, more than the amplitude e^{−5} of the smallest bars. With a P that decays faster (5·10^{−12} at distance 10) and the same trees the share is 1.000. In the proof this point is taken care of by the order of the choices: first p_h, then R, then Δ. (`tree_depth2_plain.txt` keeps the failed case C3.)
- *λ = 10^{−3}* is not small against the amplitude e^{−5} of the smallest bars; the losses in C2, C3 are at the ends of these bars.
- *The range m = 6–20* asked for lies below the construction: one bar of half-length 0.5 already has 22–38 basins at its maximum (`tree_seeds.txt`). The table covers 134–358 basins.

## 5. Literature and novelty

Own search, 22 December 2026: web search (two queries), OpenAlex (six queries; 71 works that cite [NSV] and 15 that cite Abreu's paper, titles screened), Crossref (two queries), arXiv (five queries, newest first). No bound for the tail of M and no result on cheap branching of crests was found. Nearest items: S. Codis, D. Pogosyan, C. Pichon (2018; number of ridges per maximum for real Gaussian fields, simulations; already on the sheet); an unrefereed manuscript of December 2026 on the mean of N_z, whose abstract says that no neighbour-count tail and no maximum-degree law is asserted. The web search showed no text of this project.
**Novelty verdict:** Theorem 1, Corollary 2 and Theorem 3 are new as far as I can tell. The credits in Section 10 of the constructor's file (crests: [NSV], Section 9; Bernstein's problem; Šidák) are right.

## 6. What this means for N067; accepted wording

*The question.* [NSV], Section 12.3: "we expect that its average equals 8. It is also interesting to look at the decay of the tails of M." The sheet: (a) prove E⁰M = 8; (b) determine the order of decay of P⁰{M > m}. *Sense of "order":* the authors' own theorems (1.3, 1.5, 1.6) are two-sided bounds with different constants in the exponent. Corollary 2 has exactly this form. So (b) is answered: the order is e^{−Θ(m)}. Part (a) is on record as answered in the negative (E⁰M < 8; the mean number of boundary curves is 8). *Not asked and open:* the limit of −(1/m) log P⁰{M ≥ m}, any explicit constant, the exact value of E⁰M. **N067 can be called solved** as soon as (b) has passed both checks. The suggestion in [NSV] to perturb zⁿ−1 leads to a lower bound of smaller order, e^{−Cm²} (sheet).

*Wording that I accept* (the text of Section 12 with O1 and one more sentence):
> **Part (b): the tail is exponential.** There are absolute constants C, c > 0 such that e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for every integer m ≥ 1. So −log P⁰{M ≥ m} is of exact order m. The constants are not explicit, and those of the proof are extremely bad. The existence of the limit of −(1/m) log P⁰{M ≥ m} is not known.

In the sketch of the proof: "T(z)−e^{z²/2}−e^{−h−z²/2} can be approximated on {|Im z²| ≤ 1/n} by polynomials in z² with an error ≤ τe^{|Re z²|/8}, τ as small as we like (a duality argument as in Bernstein's problem)". The rest of Section 12 is correct as it stands. Not to be written: any statement about the size of the constants beyond this, or that the limit exists.
