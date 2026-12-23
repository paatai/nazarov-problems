Curated by Paata Ivanisvili

# Blind statements A — target `skeleton-topology-2` (problem N068)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Part I. A Neumann problem with a point sink on the boundary
Notation: 𝔻 = {|ζ| < 1}, 𝕋 = ∂𝔻, dA = area measure, |D| = area of D.

**Theorem 1 (general simply connected domains; the sink is a prime end).** Let D ⊂ ℂ be a simply connected domain of finite area (no other assumption on D or ∂D), let Φ : 𝔻 → D be a conformal bijection and s_0 ∈ 𝕋 (so s_0 stands for the prime end Φ(s_0) of D).
(i) There is a real function V ∈ C^∞(D), unique up to an additive constant, such that v = V∘Φ belongs to W^{1,1}(𝔻) and
  ∫_𝔻 ∇v·∇η dA = 2∫_𝔻 η|Φ'|² dA − 2|D| η(s_0)  for every η ∈ C¹(𝔻̄).
It satisfies ΔV = −2 in D. (This is the weak form of: ΔV = −2 in D, zero normal derivative on ∂D, and a point sink at the prime end that absorbs the whole flux 2|D|.)
(ii) ∇V(z) ≠ 0 for every z ∈ D.

**Theorem 1′ (classical form).** Let D ⊂ ℂ be a bounded Jordan domain and a_0 ∈ ∂D. Assume that every point b ∈ ∂D∖{a_0} has a neighbourhood in which D is, after a rotation, the set of points above the graph of a C^{1,α} function, for some α = α(b) ∈ (0,1). *Nothing* is assumed about ∂D at a_0: it may have a corner of any angle in [0,2π], a cusp, a spiral, or infinite length there. Let V ∈ C²(D) ∩ C¹(D̄∖{a_0}) be real with
  ΔV = −2 in D, ∂_nV = 0 on ∂D∖{a_0}, |V(z)| ≤ C(1 + |log|z−a_0||) for z ∈ D.
Then ∇V(z) ≠ 0 for every z ∈ D.

## Part II. The skeleton of the Gaussian entire function
f(z) = Σ_{k≥0} ζ_kz^k/√(k!), ζ_k independent standard complex Gaussian (E|ζ_k|² = 1); U(z) = log|f(z)| − ½|z|². *Trajectories* are the integral curves of dZ/dτ = −∇U(Z) on ℂ minus the zeros of f. The following facts hold almost surely and may be used (F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935, Theorems 1.2, 1.4 and Sections 2–6; they are standard for this model):
 (A1) all zeros of f are simple; all critical points of U are nondegenerate; since ΔU = −2, each of them is a local maximum or a saddle; zeros and critical points are locally finite;
 (A2) no trajectory joins two saddles;
 (A3) every nonconstant trajectory is bounded; forward in time it ends at a zero or converges to a saddle; backward in time it converges to a local maximum or to a saddle.
A saddle s has two *descending separatrices* δ_1(s), δ_2(s) (trajectories that leave s) and two *ascending separatrices* σ_1(s), σ_2(s) (trajectories that converge to s). By (A2), (A3), δ_i(s) ends at a zero a_i(s) and σ_i(s) comes from a local maximum m_i(s). s is a *loop saddle* if a_1(s) = a_2(s) = a; then J_s = δ_1(s) ∪ δ_2(s) ∪ {s,a} is a Jordan curve and its interior domain is the *bulb* of s.
The *skeleton* K is the plane graph (loops and multiple edges allowed) whose vertices are the local maxima of U and whose edges are e_s = σ_1(s) ∪ {s} ∪ σ_2(s), s a saddle, joining m_1(s) and m_2(s). The *degree* of a vertex m is the number of ascending separatrices that come from m (a loop counts twice). An *isthmus* is an edge e_s such that K∖e_s is not connected.

**Theorem 2 (what does not occur).** Almost surely: (a) the bulb of every loop saddle contains at least one zero of f; (b) every vertex of K has degree at least two.

**Theorem 3 (isthmuses occur).** (a) If s is a loop saddle, then e_s is an isthmus of K. (b) There is n_0 such that for every n ≥ n_0, with positive probability U has a loop saddle whose bulb contains exactly n zeros of f. (c) Almost surely K has infinitely many isthmuses.

**Theorem 4 (degree two occurs).** With positive probability K has a vertex of degree exactly two; almost surely there are infinitely many such vertices.

## What may be used
The facts (A1)–(A3) above; Carathéodory's theorem and the Kellogg–Warschawski theorem on boundary behaviour of conformal maps (Ch. Pommerenke, *Boundary Behaviour of Conformal Maps*, Springer 1992, Theorems 2.6 and 3.6); the stable manifold theorem and continuous dependence of trajectories and local invariant manifolds on the vector field; the elementary fact that for every entire function g and all R, ε > 0 the event sup_{|z|≤R}|f − g| < ε has positive probability; stationarity of |f(z)|e^{−|z|²/2}. All other published theorems with exact hypotheses.

## Not claimed
No list of all finite configurations that occur; no value of n_0 and no statement for small n ≥ 1; no probabilities or densities; nothing for the sphere or for other Gaussian functions; in Theorem 1 nothing about critical points on the boundary, and nothing for domains that are not simply connected.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.5: "Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" Say whether Theorem 2(b) is such a restriction (a finite plane graph whose bounded faces are simply connected may have a vertex of degree one inside a face), what Theorems 3 and 4 add, and whether any of the statements is in print.
