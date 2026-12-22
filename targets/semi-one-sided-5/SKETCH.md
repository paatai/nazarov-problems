Curated by Paata Ivanisvili

# Sketch — N134, fifth pass (semi-one-sided-5)

Started Tuesday 22 December 2026, 06:40 PT; last update 12:29 PT (Sections 5, 6 and the remark in Section 3 are new). **Main problem: N134** (remove the logarithm in Nazarov's Theorem 2.4). No second
problem. Rules: WAVE2 and WAVE3. Earlier passes: `targets/semi-one-sided/`, `-2/`, `-4/` and the paper (version 4).

## 0. Reformulation (07:00 PT)
For a positive measure μ of mass M on the circle let δ_μ = exp(−2Σ_{q≥1}μ̂(q)z^q) and, for a finite set K of positive integers,
cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for k ∈ K}. The missing lemma (L*) of the paper, for |F| = ν, follows from a bound
cost_μ(K) ≤ c_0e^{B|K|+AM} for μ = l·χ_E dm, E = 𝕋∖F, l = log(1/ρ), M = l(1−ν) (constructor_A.md, Theorem 1).

## 1. The decision (07:40 PT): the proof side is right, and there is a sharp extremal principle
Numerics (random search, hill climbs, joint optimization of measure and head): cost_μ(K) ≤ D(M,|K|), where D(M,n) is the cost of the dense head
{1,…,n} for one atom of mass M. Equality only for one atom and K = {1,…,n}. This is **Conjecture X**. It gives (L*) with C = 4√2, ϑ = 1/6.
Proved: the dense heads (coefficient majorants). Lacunary blocks are far below the bound. No counterexample mechanism (Riesz products,
refinement of the measure at many far apart places at different scales, heads with 2–4 terms in each scale) comes near it.

## 2. Certificates for general K that fail
- Gap-confined corrections (the construction of the fourth pass; optimal for {1,…,n}): exceed D by factors up to e^{14.9} for clusters.
- Certificates supported on {0} ∪ K (triangular system): exceed D by up to e^{55}.
- The Euler operator D = z d/dz − z(log δ)′ (v ↦ v − Dv/k, optimal for {1,…,n}), one shot or iterated with truncation: exceed D by up to
  e^{16.7} and e^{9.6}.
- Increments of cost² when the head positions are added in increasing order: numerically each is ≤ E_i(M)², but the recursion of the majorant,
  d_i ≤ (2M/i)Σ_jj·d_{i−j}, fails (ratio 1.088). The weaker recursion d_i ≤ 2MΣ_{j<i}d_j holds numerically and gives only (1+2M)^n.

## 3. Comparison in the mass (08:20 PT; (S) was refuted at 09:50 PT, see ERRATA_A.md; its weaker form (Z′) survives, Section 5)
c(M) = cost_{Mμ̄}(K)² satisfies c′ = 2(∫|v|²dμ̄ − c), v the minimizer. Numerically ∫|v|²dμ̄ ≤ Ψ_n(‖v‖²) (**inequality (S)**), with equality for one atom and
{1,…,n}; and this inequality implies Conjecture X by comparison (constructor_A.md, Proposition 4).
*A step that fails.* For one head term k, (S) would follow from ∫|δ_{<k}|²dμ̄ ≤ ‖δ_{<k}‖², but this is false (ratio up to 1.127 in a hill climb,
three atoms, mass about 12, k = 6). So (S) needs the interaction with the constant term.

## 4. The coordinator's facts and the product inequality (from 09:00 PT)
Checked: (1) is the derivative formula above; (2) follows from the block inverse of the Gram matrix; (3) and (4) are Proposition 3(a), (b);
(7) and (8) are Proposition 3(c), (d); (10): for the projection determinantal process on the span of conj(θ)z^k (k ∈ K), P(J ⊂ [0,∞)) = e^{−2Mn}det B[K] and
P(J ⊂ [1,∞)) = e^{−2Mn}det B[K−1], so the ratio is cost²; (11) for inner θ. (6), the Laguerre form for one atom, was only derived formally.
On (9): U_K ≤ C(1+n/M) would give cost ≤ e^{C(M+n log(2+M))}. This is not new: it is not better than Nazarov's Lemma 2.5, which gives
C^n(1+log 1/ρ)^n in place of the cost. A bound U ≤ C(1+(n/M)^{1−ε}) would solve the problem.
Product inequality UP, (U−1)·min_{k∈K}log R_k ≤ C: a hill climb over measure, mass and head (n ≤ 7, positions ≤ 40) stopped at the dense head and
one atom, value 2.743 (M ≈ 0.71). The coordinator found 3.48 for K = {1,2,3,5,6,7,8} and two groups of atoms. Both (S) and UP stand; (S) is stronger
(it gives the sharp bound for each K) and has the extremal case built in. (Later: (S) is false, UP still stands.)

## 5. Second report (09:50–10:27 PT; constructor_A2.md, ERRATA_A.md)
- (S) is false: K = {6}, three atoms, M = 11.9 (ERRATA_A.md). The hill climbs before 09:28 used M ≤ 8 and missed this region.
- *Survives:* (Z′), ∫|v|²dμ̄ ≤ Λ(M,n)², Λ(M,n) = L_n(−2M); it implies Conjecture X (constructor_A2.md, Proposition 6).
- A linear flow in the mass for numbers α_i with cost² = Σ|α_i|² (Proposition 5); for one atom, Conjecture X follows from |q_i(a)| ≤ 1 for Laguerre polynomials
  with gaps on a half-line (Corollary 5.1).
- False: ∫|e_i|²dμ̄ ≤ 1 for all measures, max|v| ≤ Λ, the one-term lemma of Section 3.

## 6. Weaker bounds: removing one frequency, paths of measures (10:38–12:29 PT; NOTE.md)
- *Removal lemma (R)*, some k ∈ K with cost(K)² ≤ C(1+M/n)^p cost(K∖k)²: implies N134 [proved], open; numerically the constant (p = 2) stays below 4, extremal for one
  atom and {1,…,n}. It does not follow from |δ| ≤ e^M (example with a zero of δ in the disc). The Euler multiplier gives a proved bound that is far too large.
- *The ray:* numerically ∫|v|²dμ̄/‖v‖² ≤ 1.36(1+(n/M)^{1/2}) for the measures searched; false for general measures (corrected 12:46 PT, NOTE.md), so only maximizers can be used. For μ = lχ_Edm it is a statement that v does not concentrate on E.
- *Other orders of filling E* end with the same non-concentration problem. *Constant mass P_r∗μ:* exact identity log cost = ∫_0^1(mean frequency of v_r)dr/r; the
  trivial bound of the mean frequency by max K gives max K in place of |K|.
- Decision: no theorem in this step. Recommended next: (R) for one atom with k = max K (a statement on sparse Laguerre sums on [2M,∞), NOTE.md);
  numerically the constant is 3.82 there, extremal for {1,…,n}.
