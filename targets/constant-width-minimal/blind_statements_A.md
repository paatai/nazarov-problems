Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): bodies of constant width of small volume in high dimensions

Only definitions, hypotheses and claims. Please prove or refute from this file alone. Do not open any other file of this folder.

## Definitions

* A convex body K ⊂ R^n (compact, convex, non-empty interior) has *constant width* 2 if h_K(u) + h_K(−u) = 2 for every unit vector u, where h_K(u) = max_{x∈K} ⟨x,u⟩.
* B^n is the closed unit ball of R^n, κ_n its volume. r_n is the smallest number r such that some body of constant width 2 in R^n has the volume r^n κ_n (the minimum exists by compactness). Trivially r_1 = 1 and 0 < r_n ≤ 1.
* The unit sphere S^{N−1} ⊂ R^N carries the normalized rotation invariant measure ν_N and the geodesic distance.
* Spherical bodies of constant width, for 0 < w < π. For 0 < w ≤ π/2 let 𝒞_N(w) be the class of all sets K ⊂ S^{N−1} with K = {x ∈ S^{N−1} : ⟨x,q⟩ ≥ cos w for all q ∈ K} (the complete sets of diameter w). For π/2 < w < π let 𝒞_N(w) be the class of all polars K* = {x ∈ S^{N−1} : ⟨x,q⟩ ≥ 0 for all q ∈ K}, K ∈ 𝒞_N(π−w). (It is known that 𝒞_N(w) is the class of the spherical convex bodies of constant width w; this is not needed.)
* V_N(w) = inf { ν_N(K) : K ∈ 𝒞_N(w) }.

## Claims

**Theorem 1 (the limit exists).** The limit r_∞ = lim_{n→∞} r_n exists. More precisely, for all integers n, k ≥ 1

r_{kn} ≤ (8n)^{1/n} r_n, and r_∞ ≤ (8n)^{1/n} r_n.

**Theorem 2 (the limit is larger than √3 − 1).** r_∞ ≥ 14√2/25 = 0.7919… . In particular r_∞ > √3 − 1 = 0.7320… .

**Theorem 3 (the sphere).** For every w ∈ (0, π) the limit lim_{N→∞} V_N(w)^{1/N} exists. (Equivalently: if σ_n(w) is the infimum of (ν_{n+1}(K)/ν_{n+1}(cap of radius w/2))^{1/n} over all spherical bodies K ⊂ S^n of constant width w, then lim_n σ_n(w) exists.)

**Proposition 4 (a formula for the limit).** For a body K ⊂ R^n of constant width 2 let F_K(y) = max_{q∈K} |y−q| and Θ(K) = (n/(2πe))^{1/2} · inf_{t>0} ( ∫_{R^n} exp(t(4 − F_K(y)²)) dy )^{1/n}. Then r_∞ = inf over all n ≥ 1 and all such K of Θ(K).

## Black boxes

* Every set of diameter 2 in R^N is contained in a body of constant width 2 (Meissner; see any survey on constant width).
* The Brunn–Minkowski inequality and the logarithmic concavity of the Gaussian measure.
* Jung's theorem: a set of diameter 2 in R^n lies in a ball of radius √(2n/(n+1)).
* The Poincaré inequality on the sphere (first eigenvalue n−1 on S^{n−1}); the area formula for Lipschitz maps.

## Known, and not to be proved here

* Schramm (1988): r_n ≥ √(3 + 2/(n+1)) − 1. Arman, Bondarenko, Nazarov, Prymak, Radchenko (2025): limsup r_n ≤ 0.89072. So with Theorems 1 and 2: 0.7919 < r_∞ < 0.8908.

## Not claimed

* The value of r_∞, monotonicity of the sequence r_n, or a rate of convergence from below.
