Curated by Paata Ivanisvili

# N054: real-analytic arcs that carry a positive solution are straight

Note to `panel_N054_3.md`, 22 December 2026, 09:08 PT. **Own remark, checked by nobody else. The vote does not use it.** No literature search was made. Notation as in `targets/pv-cauchy-measures-3/constructor_A.md`: C(ν) is the principal value, Cν(z) = ∫dν(w)/(z−w), and a solution is a measure with C(ν) = 0 |ν|-almost everywhere.

> **Remark.** Let Γ be a simple regular real-analytic arc (compact, analytic up to its end points), and let ν ≠ 0 be a positive solution without atoms that is carried by Γ. Then Γ is a line segment.

For C^∞ arcs this is false: the preimage of a segment parallel to ℝ under z² consists of two arcs of a hyperbola and carries a positive solution; join the two arcs by a C^∞ arc.

## Proof

Let z(s), 0 ≤ s ≤ ℓ, be the parametrization by arc length, extended to a conformal map of a δ-neighbourhood of [0,ℓ] onto a neighbourhood N of Γ. Let σ(z(s)) = z(s̄) be the reflection in Γ, τ = z′ the unit tangent, M = ν(ℂ). By the structure theorem ν = g ds. Let E = {g > 0}; so |E| > 0.

**Step 1: the field is tangential on all of Γ.** Let f(s) = Cν(z(s))z′(s) for s ∉ [0,ℓ]. It is ∫g(t)dt/(s−t) plus a function that is analytic near [0,ℓ]. So it has non-tangential boundary values f_± = C(ν)τ ∓ iπg almost everywhere, from above and from below. On E they are ∓iπg. The function f*(s) = conj f(s̄) has the boundary value conj f_− = −iπg = f_+ from above on E. By Privalov's uniqueness theorem f* = f. Off E we have f_+ = f_−, so f_+ = conj f_+ is real there. Hence for almost every x ∈ Γ

K(x) := ∫ Im(τ(x)/(x−w)) dν(w) = Im(C(ν)(x)τ(x)) = 0.

The kernel is real-analytic on Γ×Γ (its value for w = x is half the curvature). So K = 0 at all points of Γ.

**Step 2: a conformal map.** Let G = (ℂ∪{∞})∖Γ and ψ(z) = exp(M^{−1}∫log(z−w)dν(w)). This function is single-valued and has no zeros in G, and it has a simple pole at ∞. Let χ map {|ζ| > 1} conformally onto G, χ(∞) = ∞. For w ∈ Γ the function arg(χ(ζ)−w) − arg ζ is harmonic and bounded, uniformly in w. As ν has no atoms, arg ψ(χ(ζ)) − arg ζ is therefore continuous up to |ζ| = 1. When x moves on the left side of Γ from x₁ to x₂ in the direction of τ, arg(x−w) changes by ∫Im(τ(x)/(x−w))|dx|, minus π if w lies between x₁ and x₂; on the right side it is plus π. With K = 0 it follows that arg ψ changes by −πν((x₁,x₂))/M on the left side and by +πν((x₁,x₂))/M on the right side. As ν ≥ 0, arg ψ∘χ is monotone on the unit circle, with total change 2π. By Poisson's formula it is strictly increasing on every circle |ζ| = r > 1. So ψ maps the images of these circles to simple closed curves, and **ψ is injective on G**. This is the only place where ν ≥ 0 is used.

**Step 3: reflection.** By Step 1, Cν(σ(z))dσ(z) is the complex conjugate of Cν(z)dz in N∖Γ, a connected set. So ψ∘σ = T∘ψ there, with T(w) = c·conj w. At the points of N on the prolongation of Γ we have σ(z) = z, so |c| = 1 and T is a reflection. Let D = ψ(G). If w ∈ D tends to ∂D, then ψ^{−1}(w) tends to Γ, so σ(ψ^{−1}(w)) tends to Γ, and T(w) tends to ∂D. Hence T(∂D) = ∂D, and T(D) = D because T(∞) = ∞. So h = ψ^{−1}∘T∘ψ is an anticonformal bijection of G onto itself, and h = σ in N∖Γ. The maps h on G and σ on N together form an anticonformal bijection of the sphere that fixes ∞. So it is z ↦ α·conj z + β. It fixes every point of Γ, and the fixed points of such a map that has at least two of them form a line. ∎

**Closed curves.** On a real-analytic Jordan curve Γ Step 1 is the same, and 0 = ∫_Γ K|dx| = πν(Γ), because arg(x−w) changes by π when x runs once around Γ. So such a curve carries no positive solution.

## Numerical test

The proof shows more: on a curved real-analytic arc no finite positive measure ν ≠ 0 has K = 0 everywhere. (If K = 0, then f_+ = conj f_− almost everywhere, so f* = f, and Steps 2 and 3 apply; atoms only give jumps of arg ψ in the same direction.) `code_panel_N054_3/lp.py` computes the minimum of max|K| over all probability measures by linear programming (100, 200, 400 nodes). It is 0 for a segment and lies between 0.08 and 0.51 for seven curved arcs, six of them with inflection points; the values are stable under refinement. This is evidence only.

## What it means for the open question

For one real-analytic arc the set question is settled if this proof is confirmed. For several arcs only Step 1 remains: the field is tangential on the whole of every real-analytic arc that carries a part of ν. The general question stays open.
