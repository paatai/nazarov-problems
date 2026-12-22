Curated by Paata Ivanisvili

# Sketch — zygmund-exponent-3 (N133: the optimal exponent β* in the quantitative Zygmund theorem)

Started Tuesday 22 December 2026, 04:25 PT. This file: 05:10 PT (working notes, not claims).

Notation as on the sheet N133: 𝕋 = ℝ/ℤ, |E| = μ(E), R(Λ) = max number of representations of a non-zero difference, C(E,Λ) best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|² for spec f ⊂ Λ. Known: log C ≤ C R²/μ² (power 2, no loss); log C ≤ C (R/μ) log 2K for unions of K arcs; the same with N for Λ in an interval of length N; lower bound log C ≥ c/μ on arcs (Sidon blocks). Main question: is β* = 1?

## 0. Reformulations used below (all elementary)

- (F1) By the bathtub principle, β* = inf β such that μ{|f| < e^{-t}} ≤ B(R,β) t^{-1/β} for all f with ‖f‖₂ = 1, spec f ⊂ Λ, R(Λ) ≤ R, t ≥ 1.
- (F2) β* = 1 follows if the factor log 2K can be dropped for all finite unions of arcs (sheet). Conversely, a proof of β* ≤ 1+α for all E gives log C ≤ C_ε R^{…} μ^{-1-α-ε} for all K.
- (F3) "Distribution doubling": if for every such f and every level s with m(s) = μ{|f| ≤ s} ≤ 1/2 one has m(e^{A R/m(s)} s) ≥ (1+c) m(s), then β* = 1. (Iterate; the exponents A R/m_j form a geometric series.) The known proof gives this with gain 1/n, n ≍ R/m, instead of c.

## 1. Which side is more likely? Counterexample mechanisms, and why each one fails

- (C1) *One deep zero of a Sidon block* (Mandelbrojt/Erdős–Turán): k ≍ t frequencies in [0, k²], level e^{-ck} on an arc of length ≍ 1/k. Measure ≍ 1/t. This is the extremal arc.
- (C2) *Zeros at m points.* A block with k frequencies has only k−1 vanishing conditions. Order ν_i at x_i gives level e^{-t} on length ≍ (ν_i/k²)e^{-t/ν_i}. The function ν ↦ ν e^{-t/ν} is convex for ν < t, so splitting the order over several points loses.
- (C3) *Several blocks at the same scale* (one per point). A block for smallness e^{-t} on an arc of length ≍ 1/t has ≍ t elements in a window of length ≍ t². The Sidon density bound |Λ ∩ I| ≤ 1 + √(2R|I|) allows only O(√R) such blocks in one window. Blocks at different scales give arcs of different lengths, and the longest one dominates.
- (C4) *Corrections by two-sided blocks* (the mechanism of the negative answer to Havin's question, N128): a correction that produces a deep zero at a new point must be centred at the frequencies it corrects, so all corrections at one scale compete for the same window. Same budget as (C3).
- (C5) *Sums over lacunary scales* f = Σ f_j(M_j x), M_j super-lacunary (R stays bounded; products are not allowed, because they have large R). The values at different scales are nearly independent, so μ{|Σ f_j| < ε} ≤ min_j sup_w μ{|f_j − w| < ε}: no gain over one block. High-order contact between terms at very different scales is impossible (the derivatives live at different scales).
- (C6) *Approximate periodicity* (Λ in a Bohr set of small width ε): replicating the small set along the period costs a factor ε in the arc length; no gain. Exact periodicity is a dilation, also no gain.
- (C7) *Taylor-regime count* (many frequencies below 1/s, s = grain size of E, as in the Hadamard example): with K grains of size s one needs K·J conditions, J ≈ t/log(1/(Ws)), from ≤ √(2RW) frequencies in [0,W]. Optimizing over W and s gives μ ≲ √R/t. No gain.

All of these give μ{|f| < e^{-t}} ≲ C(R)/t. **Heuristic conclusion: β* = 1**, and the factor log 2K is an artefact of the method. (Not a proof.)

## 2. Where the upper-bound proofs lose, and the crux

- One step of the known proof: n ≍ R/μ shifts of f have a small combination if n+1 shifts of E still intersect in a set of measure ≍ μ. By the union bound this needs E to be almost invariant up to 1/n at the scale of the shifts, so one step gains only ≍ μ/n.
- For unions of arcs one can do better: all shifts by at most a quarter of the median component length keep half of the measure at once, and every component then grows by a fixed proportion. So the factor log K only comes from sets with structure at log K scales with *thin gaps*: thick Cantor sets ("Swiss cheese") with J levels, each level removing a proportion ρ_j, Σρ_j ≲ 1.
- For exact n-term exponential sums thick Cantor sets are harmless: the Bernstein–Walsh bound with the Green function of a set of capacity ≈ that of its hull gives cost e^{O(nΣρ_j)} = e^{O(n)}. The loss comes from the approximation errors, which multiply from level to level (e^{Cn} per level) because the relation at a coarse scale has to be taken from the set filled so far.
- Periodic thick Cantor sets are solved (targets/zygmund-exponent, constructor_B, Theorem B9): lattice shifts make the finer levels invisible, so one relation from E itself serves all levels. For *random positions* of the holes no coarse shift keeps E, and this fails. The random thick Cantor set is the smallest open case.

## 3. Ideas tried or planned

1. Multi-rate growth at the median component scale (done in my head: it removes log K when the lengths of the components and the gaps have no multi-scale structure; for thick Cantor sets it still needs one step per level).
2. "Most shifts" as in the Rademacher/Hadamard proof (pigeonhole over the set of good shifts): the common set then has measure e^{-cn}μ. For Hadamard gaps the number of bad directions grows only like log(1/μ), so this is absorbed; here it grows like R/μ(E′), so it is not. This is the structural difference between the two classes.
3. Numerics: for fixed B₂-sets Λ (Mian–Chowla, Erdős–Turán blocks) minimize the least eigenvalue of T_E over all E of measure μ by alternating between the eigenvector and its sublevel set, from random starts (random unions of arcs, thick Cantor sets). Is the best E an arc? — to run next.
4. If nothing closes: an OBSTRUCTION report with the smallest missing lemma, and the partial results that are complete.

## Update, 06:17 PT
- The numerics of item 3 are done (constructor_A.md, §6): for Mian–Chowla sets the arc beats every multi-component set found; for blocks at measures above their natural scale many short arcs win (a finite-size effect). They cannot decide β*.
- The crux of §2 is now exact: β* is the optimal exponent in the *thin-gap lemma* (constructor_A.md, Theorem 2 and Proposition 4). Everything except thin gaps grows by a fixed proportion per step (Lemma 1). The simplest open instance is an arc with thin holes at L ≫ n ≍ R/μ levels, already with periodic positions (Theorem B9 covers only L ≲ n), and then with random positions.
