Curated by Paata Ivanisvili

# N067(b): the exact order of the tail of M (basins that meet at a local maximum). Ideas, 22 December 2026, 03:52–04:45 PT

Known before: e^{-C m log m} <= P0{M >= m} <= C e^{-cm} (`targets/basin-counts-chains`). Question here: is the factor log m needed?

## Idea 0 (fails). One long crest
A flat crest of length m costs log(1/slope) = log m per unit of length. A comb with two generations (length m/log m, teeth log m) gives m log log m, a comb with k generations m log^(k) m. So one needs a tree with infinitely many generations, and each branching must be cheap.

## Idea 1 (fails). Tree of crests with "natural" junctions
A branching costs a drop h of the level. The bars of generation j (from the leaves) then have amplitude e^{hj}, and a crest of amplitude A costs A^2 per unit of length. For binary branching the sum over generations converges only if h < (1/4) log 2 = 0.173. The superposition of flat half-crests has a much larger drop (0.4 and more). If a side crest of relative amplitude e^{-h} is attached to a straight main crest by superposition, it disturbs the main crest by about e^{-h} (at best e^{-2h}); with K side crests the main crest needs a slope of this size K times, and one needs h < (1/4) log K. This is why the earlier report believed in m log m.

## Idea 2 (works). A junction with a disturbance e^{-nh}, n as large as we like
Only Delta U = -2 near the tree matters: e^{z^2/2} and e^{-h-z^2/2} are the main crest (level 0) and the side crest (level -h). Their "sum with temperature 1/n"
 T(z) = (e^{n z^2/2} + e^{-nh} e^{-n z^2/2})^{1/n}
is analytic near the cross {xy = 0}, joins the crests monotonically, and disturbs the main crest by e^{-nh} only. It is not entire. But T(z) - e^{z^2/2} - e^{-h-z^2/2} is a function of X = z^2 that decays like e^{-|X|/2}, and polynomials in X are dense for the weight e^{-c|X|} on a strip |Im X| <= beta (Bernstein's problem; two-line proof by duality and the Fourier transform). So a polynomial p(z^2) repairs the junction, at a constant cost.
With K = Q^2/2 side crests per bar, ratio Q of the lengths, drop <= 2.6 per generation and n = 4 log Q everything converges: cost O(1) per leaf.

## Idea 3. Levels must not spread
The level along a bar varies by O(1), so after J generations the levels of the leaves would differ by O(J), which costs a power of m. Remedy: junctions with drops from the finite set 1.4, 1.5, ..., 2.6, chosen so that all bars of one generation have the same level up to 0.1 at their feet.

## Result
P0{M >= m} >= e^{-Cm}. With the known upper bound: -log P0{M >= m} is of order m. N067(b) is answered.
The ascending flow contracts towards crests, so no fine tuning is needed (in contrast to N066).
