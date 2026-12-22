Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of the statements of target `nodal-domain-tail` (N093)

FIRST VERSION (22 December 2026, 04:10 PT). The proofs are being written out; see the column "State".

Only `blind_statements_A.md` (md5 07c5b80a558e3ec68360d636076b8d07) was read in the target folder. Not opened: the constructor, audit, sketch, note and code files of the target, the sheet N093, the git history. No literature search has been made yet.

## Verdicts (preliminary)

| Claim | Verdict | State |
|---|---|---|
| Proposition C (lattice model, two-sided bounds with the exponent η) | VALID | proof found, explicit martingale; numerical check of the key identity to 10^{-12} |
| Theorem A, diameter | VALID | proof found (upper and lower bound), being written out |
| Theorem A, volume | VALID | proof found (two-point bound; double counting), being written out |
| Proposition B(i) | VALID | proof found; it gives the better constant 1/N with N = ⌈R/1.9⌉ |
| Proposition B(ii) | VALID | proof found; the lower bound a > 0 for the spectrum is not needed |

## Route in brief

1. *Reduction to a chain.* {g₁(x₁) > −g₂(x₂)}: the projections I, J of the component on the axes satisfy: I is the component of {α > min_J γ}, J the component of {γ < max_I α}. Let a = P(α < min_Jγ), b = P(γ > max_Iα), P = 1/a, Q = 1/b. Exploring one direction after the other gives a Markov chain for (P,Q). If the columns were blocked at the level 1/ξ and are now explored at the level 1/P, the new value of Q is max(Q₀,R) with P(R ≤ q) = ((q+ξ)/(q+P))². The chain dies if Q does not change.
2. *Explicit martingale.* For 0 ≤ ξ ≤ P, 0 ≤ ζ ≤ Q let 𝒰 be the analytic continuation in η from Re η < 0 of −∬_{p>P,q>Q}(p+ζ)²(q+ξ)²(p+q)^{η−6}dp dq. It is a martingale along the chain, it is ≥ 0 and at most C(P+Q)^η, and it vanishes at the dead states ξ = P, ζ = Q if and only if η⁴−10η³+31η²−30η+4 = 0, that is (η²−5η+3)² = 5. The smallest root is η = (5−√(13+4√5))/2. So the chain reaches the scale P+Q ≥ T with probability ≍ T^{−η}.
3. *Theorem A.* Finite range by truncation of q_i; blocks; extremes of a block are asymptotically those of independent peaks and dips with equal rates. Upper bound: a random shift of the block grid puts all points that matter into the cores of the blocks; cores are independent; steps with a large constant ratio of scales. Lower bound: independent annuli with a constant ratio, each crossed with probability ≥ Λ^{−η−ε}. Volume: P(z ∈ G₀) ≤ (min(|x|,|y|)·max(|x|,|y|))^{−η+o(1)} gives the upper bound; few large components meet a box, and stationarity gives the lower bound.
4. *Proposition B.* Topological lemma for regular zero sets in the plane, and stationarity; thin corridors have probability O(R^{−K}) for every K.
