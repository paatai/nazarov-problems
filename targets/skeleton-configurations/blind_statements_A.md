Curated by Paata Ivanisvili

# Blind statements A — target `skeleton-configurations` (problem N068)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
f(z) = Σ_{k≥0} ζ_k z^k/√(k!), ζ_k independent standard complex Gaussian (E|ζ_k|² = 1); U(z) = log|f(z)| − ½|z|². *Trajectories* are the integral curves of dZ/dτ = −∇U(Z) on ℂ minus the zeros of f. Almost surely (these facts may be used; F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935, and for the last one a companion result): all zeros of f are simple; all critical points of U are nondegenerate, hence local maxima or saddles (ΔU = −2 off the zeros), and locally finite; every trajectory is bounded; no trajectory joins two saddles. For a saddle s the two *ascending separatrices* σ_1(s), σ_2(s) are the two trajectories that converge to s as τ → +∞; almost surely each of them converges to a local maximum m_i(s) as τ → −∞.

The *skeleton* K = K_f is the plane graph (loops and multiple edges allowed) with the local maxima of U as vertices and one edge e_s = σ_1(s) ∪ {s} ∪ σ_2(s), joining m_1(s) and m_2(s), for every saddle s.

A *finite plane multigraph* is a pair Γ = (V,E): V ⊂ ℂ is finite and nonempty, E is a finite set of pairwise disjoint subsets of ℂ∖V (the edges); each edge is an open arc whose closure is either an arc joining two distinct points of V, or a Jordan curve that contains exactly one point of V (a loop). Isolated vertices, multiple edges, loops and disconnected graphs are allowed. The edges are assumed to be piecewise C¹ (for example polygonal). |Γ| denotes the union of V and of the edges, and the *faces* are the components of ℂ∖|Γ|. Two such multigraphs are *equivalent* if some orientation-preserving homeomorphism of ℂ maps V onto V′ and |Γ| onto |Γ′|.

A *finite subgraph* of K is a pair (V′,E′) where V′ is a finite nonempty set of local maxima of U and E′ is a finite set of edges e_s of K with both ends in V′. (Nothing is said about the other edges of K at the points of V′.)

## Claims
**Theorem 1.** Let Γ be any finite plane multigraph and M any integer. With positive probability K_f has a finite subgraph Γ′ that is equivalent to Γ and is such that every bounded face of Γ′ contains at least M zeros of f.

**Corollary 2.** Almost surely, for every finite plane multigraph Γ and every M, K_f contains infinitely many pairwise disjoint finite subgraphs that are equivalent to Γ and whose bounded faces contain at least M zeros each.

So, if "finite part of the skeleton" means a finite subgraph with its embedding in the plane, up to orientation-preserving homeomorphisms, then there is no almost sure topological restriction at all.

**Theorem 3 (deterministic form).** For every finite plane multigraph Γ, every M and all sufficiently large real N in some unbounded set there are an entire function g and R, η > 0 such that for every entire function f with sup_{|z|≤R}|f−g| < η the following holds: there are nondegenerate local maxima and nondegenerate saddles of log|f| − ½|z|² in D(0,R) such that both ascending separatrices of each of these saddles converge to one of these maxima, and the graph formed by them is equivalent to Γ; each of its bounded faces contains at least M zeros of f.

## What may be used
The facts listed under "Setting"; the Riesz decomposition of subharmonic functions; Kato's inequality; the Schoenflies theorem for closed discs; the stable manifold theorem; the elementary fact that for every entire function g and all R, η > 0 the event sup_{|z|≤R}|f−g| < η has positive probability; stationarity of |f(z)|e^{−|z|²/2} and ergodicity of the translations.

## Not claimed
Nothing about finite parts of K together with the information that a vertex has no further edges, or that a face contains exactly one zero (that is, is a basin). In that finer reading there are restrictions (for instance, it is claimed in another target that almost surely no vertex of K has degree one). No probabilities or densities, no bound for N, no statement that Γ′ is an induced subgraph.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.5: "By the skeleton of the gradient flow we mean the connected planar graph with vertices at local maxima of U and edges corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is: Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" The sheet restates it as: a finite part is a finite subgraph together with its embedding in the plane, up to orientation-preserving homeomorphisms of ℂ; describe the finite embedded plane multigraphs that occur as finite parts with positive probability. Say whether Theorem 1 answers this, and whether any of the statements is in print.
