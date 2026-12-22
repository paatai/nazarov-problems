Curated by Paata Ivanisvili

# Blind reconstruction B2 of `targets/boltzmann-shock-profiles` (problem N183), Theorem 5, level 1

Statements file: `blind_statements_A2.md`, md5 c364fdaca58e62d7a8b304ddf9fa529f. Tuesday 22 December 2026, start 05:08 PT, first version 07:46 PT. Of this folder I opened only that file. Level 1: the hints file was not opened.

## 0. Verdicts (first version; the detailed proofs are being written out)

| Claim | Verdict | State |
|---|---|---|
| S1 (energy bound) | VALID | proof found, Section S1 |
| S2 (weak limits) | VALID | proof found, Section S2 |
| Truncated existence (orbit from the supersonic to the subsonic equilibrium at every Mach number, entropy production bounded uniformly) | VALID | proof found: finite system of ODEs with exact conservation laws and H-theorem, Conley index |
| Theorem 5 (a), (b), (c) | VALID | route complete, details being checked |

## Route
1. *Reduced variables* z = (ξ, q), q = |v_⊥|². For axisymmetric f a collision conserves only the ξ-momentum and the energy, and the outcome has a density in (ξ',q'). So on the lattice ξ ∈ h(ℤ+½), q ∈ h²ℤ_{≥0} there is a finite velocity model with exact conservation laws and an exact H-theorem, whose outcomes are all lattice points of a two-dimensional region (no arithmetic of spheres).
2. *Truncated existence.* Velocities ε ≤ |ξ| ≤ 2R, q ≤ R². Positive bounded complete orbits with given fluxes are bounded below: the entropy production is finite, so the support of a limit is closed under collisions, hence everything or a few points with jE ≤ P²+O(h); and f(s) ≥ e^{−Ct}f(s∓t). Conley index: raise E at fixed j, P beyond (25/16)P²/j, where no equilibrium exists; the total index is 0. The two equilibria are hyperbolic with unstable dimensions k and k−1, k the number of velocities with ξ < 0. So there is a nonconstant orbit; its entropy production is the difference of the entropy fluxes of the two equilibria.
3. *S1.* d/ds∫ξ|ξ|f ≥ c∫|v_⊥|²f − CP bounds the averages of ∫|v_⊥|²f over unit intervals; Duhamel's formula near ξ = 0, with the integrable kernel log(1/τ), gives the supremum.
4. *S2.* Bounded entropy production gives |v−v_*|μ⊗μ ≪ its image under collisions; used twice this gives absolute continuity.
5. *Limit.* ∫ψf(s)dv, supp ψ ⊂ {ξ ≠ 0}, is Lipschitz in s uniformly, so there is a limit for every s. For almost every s concentration is excluded by the entropy production and by jE > P². The quadratic term converges for almost every fixed s.
6. *Choice of the limit.* The orbits pass from a neighbourhood of M_- to one of M_+ finitely often (each passage costs a fixed amount of entropy production); one of the limit orbits goes from M_- to M_+.
