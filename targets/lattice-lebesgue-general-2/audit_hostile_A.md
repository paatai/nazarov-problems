Curated by Paata Ivanisvili

# Hostile audit A — target `lattice-lebesgue-general-2` (problem N223, n = 2)

22 December 2026, 07:24–07:42 PT. Audited: `constructor_A.md`, md5 8b3ed4a9abb4dc1fe786b1c478387e7a (the same at the end). No `blind_*` file was opened. Own programs: `code_audit_A/` (evidence, not proof). "The sheet" is the sheet N223, "the paper" is `paper/lattice-lebesgue/main.tex` (version 4); their items (ii)–(iv) are used as verified.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Lemma E** (a matched edge has mass ≥ 0.035 on its box, a, d ≥ 14) | **VALID** |
| **Theorem X** (robust localization with quadrants and matched edges) | **VALID** |
| **Theorem Y(a)** (curved arc with junk of small density) | **VALID** |
| **Theorem Y(b)** (corner with junk of small density) | **VALID**; in substance the known Theorem B of `lattice-lebesgue` in geometric form |
| **Corollary Z** and the corner version 6.3 | **VALID**, but weaker than what the older tools give (Section 5) |
| Remark P | VALID, trivial |
| Proposed sheet text | acceptable **with the fixes F1–F4** |
| Novelty | Lemma E, Theorem X with edges and Theorem Y(a) are new as far as I can tell |

**Overall: VALID WITH FIXES; the fixes concern wording and scope only. I found no gap.** N223 stays partial.

**Main finding.** The headline example does not need the new method. The window and the sublattices of items (iii), (iv) of the sheet, used with a window that shrinks slowly with N, prove more: in every dimension, exponentially thin cusps at all places and at all scales are harmless as soon as there are at most h^{−A} cusps of length ≥ h. No condition (C2) and no rational tangent direction is needed. Statement and proof: Section 5 (mine, not yet read by a second person). This settles the "model case" named as open on the sheet and in the paper, for polynomially many cusps.

## 2. The points of the order

1. **Lemma E.** *(3.1):* Euler–Maclaurin with ∫|φ′| ≤ 3.63+16π; correct. The true maximum in my test is 0.50, against 28.5. *(3.3):* derived again; the order of integration is harmless because |η−y| ≥ 3/8. Direct two-dimensional quadrature agrees with it, with second order convergence. *The box:* 228/L₂ and 260/L₁² are correct, and (1/π)ln(7/6)−228/2¹⁴−260/2²⁸ = 0.03515. The margin is small but sufficient. Direct sums over the lattice for L₁, L₂ from 64 to 1024 and random y₀ give I(κ) (0.1615 to 0.1939) with an error of at most 2·10⁻⁴.
2. **5.1, Step 2, (5.8), case (B).** Correct. All y(v₁) in (B) have the sign of d_k and modulus ≥ |d_k|/2, and any two of them differ by at least γ, because (5.7) holds for every v₁ ∈ V by convexity. (B) may have gaps; this does no harm. Brute force for two arcs and six pairs: the left side is at most 163·L₁min{1,(L₂/|d_k|)³}, against 4000.
3. **5.1, Step 3.** Correct. Consecutive bands fit exactly (8x_{i+1} = x_i/8), x_{i₁} > ξ₋/16 also if i₁ = 0, and x_i ≥ N^{−1/2} follows from 2^{d₀} ≥ 400Λ²θ, since (96/5)² = 368.7. (H_a) is used only for N^{−1/2} ≤ x_i ≤ s and L/N ≤ h_m ≤ x_i². For h_m > x_i² the trivial count is enough, because 4^{−m_i} ≤ (8·368.7·Λ²θ)².
4. **Order of the constants.** ε(λ,Λ) → s, L (hypothesis) → θ(r₀,Λ,ε) → d₀(L,Λ,θ) → j₀(λ,s). No circle. s may be decreased, because (H_a) is inherited by smaller s. j₀ ≥ 7, so a ≥ d ≥ 18.
5. **6.1.** Recounted term by term; correct. The factor (l+2) from the logarithm in (C1) gives the fourth and the fifth term, and the fifth is small because Nx ≥ N^{1/2}.
6. **Translates and all real N.** Covered. The hypotheses are uniform in z, and N₀ depends on z nowhere. N is real throughout.
7. **Are the hypotheses of Theorem Y weaker than those of the known theorems?** *Without junk, no:* a clean arc gives power growth (Liflyand–Ramm–Zaslavsky), and p₀ is an exposed point of Ω or of its complement, so item (iii) applies to it; the same holds for a clean corner. *With junk, yes:* item (iv) allows N^{2−ε} wrong points, and with shrinking windows N^{2−ε} wrong points in B(q_N,N^{−o(1)}). Theorem Y allows junk whose density tends to 0 arbitrarily slowly. Example (sketch): for each l choose the cells of a very fine grid at the distance x ≈ 2^{−l} from p₀, on both sides of the arc, independently with the probability 1/ln l. There the corkscrew and horn conditions fail near p₀ for W and for its complement, and the junk has more than N^{2−ε} points in every window B(p₀,N^{−o(1)}); (H_a) holds almost surely by large deviations. So Theorem Y(a) is a new result. In the other direction it needs an arc or a corner, while (iii) allows Hölder and John domains.

## 3. Line-by-line check

| Item | Result |
|---|---|
| 2.1–2.4 | correct; 2.2 (i), (ii) tested: true constants 6.79 and 44.0 against 7.2 and 47; Lemma Q: 0.151 against 0.1321 |
| 3.1–3.6 | correct. The complement of a half-plane is allowed because the windowed full lattice vanishes on the box |
| Section 4 | correct; Parseval is used for w ∈ ℓ² on an infinite set |
| (5.1)–(5.4), (i)–(iii) | correct; 7.2·2^{−18} = 2.75·10⁻⁵ ≤ τ²/40 = 3.06·10⁻⁵ |
| (5.5)–(5.8), Steps 1–4 | correct; 4000·3.1·3.6 = 44640 ≤ 4.5·10⁴ |
| Conclusion of (a) | correct: total density ≤ 0.145τ² < τ²/4; constant τ/(32 ln²2) = 2.3·10⁻³ ≥ 10⁻³ |
| 5.2 | correct; constant 4.4·10⁻³ |
| 5.3 | correct |
| 6.1, 6.3 | correct |
| 6.2 | discussion; one sentence is not right (F2) |
| 7.1–7.3 | read. 7.2 follows from Theorem X; 7.1 and 7.3 are opinions and are labelled as such |

## 4. Required fixes (text only)

- **F1 (scope).** "This covers, in this form, the model case …" (status) and the proposed sheet text: Corollary Z needs (C1) and (C2). "So thin cusps are never an obstruction" is an overclaim. Say "exponentially thin cusps with (C1), (C2)", or use Section 5.
- **F2 (6.2).** "but a point with a rational tangent direction is needed": not true. The sublattice in the proof of (iii), a matrix A ≈ N^{1/2}O with a rotation O, turns any tangent direction into an almost horizontal one; see Section 6, remark 1.
- **F3 (credit).** Theorem Y(b) is Theorem B of `lattice-lebesgue` (item (ix)(c) of the sheet) with a geometric hypothesis; the corner version of the example is known in substance.
- **F4 (sheet text).** "junk whose density in thin bands tends to 0 at small scales, uniformly" must be replaced by (H_a), (H_b); the ranges of x and h matter.

## 5. A stronger form of Corollary Z by the older tools (mine; needs a second reader)

**Theorem S.** Let n ≥ 2, 𝔹 the open unit ball of ℝⁿ, 𝕊 its boundary, U an open set that meets 𝕊. Let φ:(0,1]→(0,1] be nondecreasing with ln(1/φ(t))/ln(1/t) → ∞ as t → 0, for example φ(t) = te^{−1/t}. Let C_i (i in a countable set) be sets and h_i ∈ (0,1] with
(a) C_i lies in the φ(h_i)-neighbourhood of a segment of length ≤ h_i and in the 2h_i-neighbourhood of 𝕊;
(b) #{i : h_i ≥ s} ≤ Ks^{−A} for 0 < s ≤ 1, with some K, A ≥ 1;
(c) the closures of the C_i do not cover almost all of 𝕊∩U.
*If W ⊂ ℝⁿ is bounded and U∩(W△𝔹) ⊂ ⋃C_i, then W satisfies (N): ‖ℤⁿ∩(NW+z)‖ ≥ c(n,A) lnⁿN for all large real N and all z.*

So the cusps may point inwards or outwards in any direction, be attached at a dense set of points and at all scales, and W is arbitrary outside of U. The data of Corollary Z, on the whole circle and without (C2), satisfy (b) with A = 1.

*Proof.* C denotes constants that do not depend on N and z; |·| is also the surface measure on 𝕊.

*Step 1 (a clean window).* Let t = t_N = ½sup{s : φ(s) ≤ N^{−2}}. Then φ(t) ≤ N^{−2}, t_N → 0, and φ(3t) > N^{−2} for large N; so ln(1/t_N) = o(ln N). The points of 𝕊 at distance ≤ ρ ≤ 1 from a segment lie in a slab of width 2ρ, so their measure is at most C√ρ. Let G = (𝕊∩U)∖⋃C̄_i, |G| > 0. By (b) Σ√φ(h_i) < ∞. Choose s₀ with CΣ_{h_i≤s₀}√φ(h_i) ≤ |G|/8. Only finitely many C_i have h_i > s₀. So there is ρ₀ > 0 such that the set G₀ of the points of G at distance > ρ₀ from these C_i and from ℝⁿ∖U has |G₀| ≥ |G|/2. Let r = r_N = c₀t^{2A}. The q ∈ 𝕊 at distance ≤ 2r from some C_i with t ≤ h_i ≤ s₀ are at distance ≤ φ(h_i)+2r from its segment. There are at most Kt^{−A} such i, so these q have together the measure at most
CΣ_{h_i≤s₀}√φ(h_i) + CKt^{−A}√(2r) ≤ |G|/8+|G|/8
if c₀ is small. So there is q = q_N ∈ G₀ such that B(q,2r) ⊂ U and B(q,2r) meets no C_i with h_i ≥ t. Moreover ln(1/r_N) = o(ln N), and q_N, r_N do not depend on z.

*Step 2 (few junk points).* Let J be the set of the k ∈ ℤⁿ with |(k−z)/N−q| < r and (k−z)/N ∈ W△𝔹. They come from C_i with h_i < t, so φ(h_i) ≤ N^{−2}. Let ε = 1/(2A) ≤ ½. The C_i with h_i ≤ N^{−ε} lie in the 2N^{−ε}-neighbourhood of 𝕊 and give at most CN^{n−ε} points. There are at most KN^{εA} = KN^{1/2} others. For each of them NC_i+z lies in the N^{−1}-neighbourhood of a segment of length ≤ N, so it contains at most CN lattice points. Hence |J| ≤ C(N^{n−ε}+N^{3/2}) ≤ CN^{n−ε}.

*Step 3 (window and coset).* Let Q = ⌈N^{1−ε/2n}⌉. As Qⁿ ≥ N^{n−ε/2} > |J| for large N, some class x₀+Qℤⁿ contains no point of J. Multiply the coefficients by the window of radius rN of 1(d) of the sheet, centred at z+Nq; write w_r for it (it is called φ_r there), and restrict to this class, 1(c). Both do not increase the norm. So ‖ℤⁿ∩(NW+z)‖ ≥ ‖P‖, where P has the coefficients w_r((m−z₁)/N₁−q) for (m−z₁)/N₁ ∈ 𝔹 and 0 otherwise, N₁ = N/Q ≥ ½N^{ε/2n}, z₁ = (z−x₀)/Q. Here W has been replaced by the exact ball.

*Step 4 (the ball in a small window).* Apply the proof of (iii) (Section 5 of the sheet) with N₁, q, ξ = −q and r₁ = r, λ = N₁^{1/2}. We check how it depends on r. If x+q ∈ 𝔹, then ξ·x > |x|²/2; so h = r²/32 is admissible there. Let V* = T((𝔹−q)∩B(0,r)). Then V*/r is the image under T of the convex set {|x| < 1, 2ξ·x > r|x|²}, which contains B(ξ/2,¼). So it satisfies the horn condition with α = 1 and constants that depend on n only. The lemma on thin sections, applied to V*/r with λr in place of λ, gives (T1) with γ = 1 and C = C(n) for λ^{−1} ≤ δ ≤ r; for r ≤ δ ≤ 1 (T1) is trivial, since there are at most C(λr)^i nodes of level i. The low part of V* contains a ball of radius c(n)r². In the proof of the criterion the radius in (T2) is used only to show that the root is not poor, and for this a radius ≥ C(n)λ^{−σ₁/2} is enough. This holds for large N, because r_N ≥ N^{−o(1)}. So ‖P‖ ≥ c(n)lnⁿλ, and ln λ ≥ (ε/4n)ln N−1. ∎

*Remarks.* (1) With ℝⁿ∖W in place of W (as in (iii)) the same holds for the complement of a ball, and for one side of any C² hypersurface piece with definite second fundamental form. (2) A corner or another exposed point q of power type can serve as the fixed window centre if the cusps near q satisfy h_i ≤ C dist(x_i,q)^a with some a > 0; this contains 6.3. (3) (b) is needed for this method. With about e^{1/h} cusps of length h the lattice points within the distance N/ln N of the scaled sphere can be prescribed for a sequence of N, and the argument gives nothing. (4) `window.py`: for the circle, (C1) with K = 1 and the worst position of all cusps, the junk in the window has at most N^{1.07} points for N ≥ 2¹². `ball_window.py`: Step 4 for n = 2 and an irrational direction; the tree sum of the exact disc in windows of radius 1, 0.2, 0.05 divided by ln²λ increases with λ up to λ = 2¹⁹ (to 0.57, 0.35, 0.18).

## 6. Optional remarks (mine; sketches)

1. *Theorem Y without rational directions.* Let λ = ⌊N^{1/2}⌋ and let A be an integer matrix with A = λ(O+E), |E| ≤ 2/λ, where O maps the axes to the tangent and the normal at p₀. The sets {m : x₀+Am ∈ R} live at the scale N′ = N/λ. The arc is again a C² arc with slope O(1/λ) at p₀, so all slopes 2^{−j} ≥ λ^{−1/2} still occur. The junk in a band, summed over the λ²(1+o(1)) classes x₀, is the junk of R in this band. So (5.5) holds on average over x₀ as well, and some x₀ is good for at least half of the pairs. This gives Theorem Y(a) at *every* point of *every* C² arc with non-zero curvature, and in the same way Theorem Y(b) for corners with arbitrary sides, with a smaller absolute constant.
2. In a neighbourhood of a clean curved arc the bound ln²N is far from the truth (power growth). What Theorem Y adds is stability.

## 7. Literature

Queries of today: arXiv (6), web (1); E. Liflyand, A. Podkorytov, *Growth of Lebesgue constants*, Trans. A. Razmadze Math. Inst. 180 (2026), 167–174 (opened: hyperbolic crosses; the conjecture is not mentioned). No lower bound for sets with cusps, and no localization with slanted edges on dyadic boxes, was found. Known neighbours: Nazarov–Podkorytov 1995 (polygons), Travaglini 1993 (one angle), Liflyand–Ramm–Zaslavsky 1996 (curved piece without junk), items (ii)–(ix) of the sheet.

## 8. Wording that I accept for the sheet

```latex
\item[(x)] \emph{A curved arc with junk of small density} ($n=2$). Let $W\subset\R^2$ be bounded, $p_0\in\R^2$, $0<r_0\le1$, $g\in C^2[-r_0,r_0]$ with $g(0)=g'(0)=0$ and $g''\ne0$
everywhere, and let $\Omega$ be the part of the square $Q_0=p_0+[-r_0,r_0]^2$ above, or the part below, the arc $\{p_0+(\xi,g(\xi))\}$. Suppose that for every $\varepsilon>0$ there are $s,L>0$
such that for all $N\ge L$, $z\in\R^2$, $N^{-1/2}\le x\le s$ and $L/N\le h\le x^2$ there are at most $\varepsilon N^2xh$ points $k\in\Z^2$ for which $(k-z)/N$ lies in $W\triangle\Omega$ and in the
band $\{p_0+(\xi,\eta):\frac x8\le\xi\le8x,\ |\eta-g(\xi)|\le h\}$. Then $W$ satisfies (N) with an absolute constant. Away from $p_0$ the set $W$ may be arbitrary. The same holds for a corner with
sides parallel to the axes and junk of small density in rectangles at the corner; this is a geometric form of the perturbation theorem in (ix)(c).
```

If Theorem S passes a second check, it should replace Corollary Z on the sheet, and the sentence on the "model case" under "Still open" must change: what remains is junk of positive density at most scales near every curved arc and corner, and thin cusps in superpolynomial number.
