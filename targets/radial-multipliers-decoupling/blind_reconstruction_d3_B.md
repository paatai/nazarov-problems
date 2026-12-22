Curated by Paata Ivanisvili

# Blind reconstruction B of Theorem D3 (dimension three, arbitrary coefficients)

EARLY VERSION, 01:21, December 22, 2026, Pacific time. The complete proofs are being written; this file will be replaced.

| Claim | Preliminary verdict | Status |
|---|---|---|
| (a) Sph(p,3), 1 ≤ p < 4/3, arbitrary h | VALID | proof found, being written |
| (b) weak type endpoint for the cone multiplier in ℝ⁴, 1 < p < 4/3 | VALID | follows from (a) and [HNS2, Cor. 1.3] |
| (c) endpoint local smoothing in ℝ³, q > 4 | VALID | follows as in Section 12 of `constructor_B.md` |
| (d) the same for p < 3/2, q > 3 under (LS)₃, (RS)₃ | VALID (as an implication) | the new step does not depend on the exponent |

**Disclosure.** Level 1; the hints file was not opened. I am the author of `blind_reconstruction_A.md`, written a few hours earlier; its last supplement already contains a proof of (a)–(c). That file was not opened for this task, but I know its content. So this text is a new and simplified write-up with a complete check, not an independent second discovery.

**Route.**
1. The step that fails is Proposition 7.1 of `constructor_B.md`. For d = 3 its conclusion is false for general sets: for a random walk along a light ray the square of the L² norm is larger than the right side by a factor log N (computed, `code_blind_d3_B/random_walk_L2.py`).
2. Substitute: after a change of the summands that costs at most U^{-1}M in L¹(ℝ³), the L² estimate holds. This is enough for the level set estimate.
3. Comparable radii: a ladder of scales H_{j-1} ≈ H_j^{1-γ}; in every cube of side H_j delete, in phase space, the cells (θ,𝔮) that are met by two different subcubes. The L² norm then grows only by a factor 1+1/H_j per step. The deleted part is small in L¹, because four contacts in general position determine a parameter up to two small balls.
4. Contacts with much larger spheres: the same deletion, with a counting lemma for a list of tangent planes.
