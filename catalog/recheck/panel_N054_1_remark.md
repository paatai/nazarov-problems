Curated by Paata Ivanisvili

# Remark to the vote on N054: positive solutions on one analytic curve

22 December 2026, 09:05 PT. Written by reader 1 of the panel. Checked by nobody else, no literature search. The vote uses it only as an illustration.
Notation as on the sheet: C(ν) is the principal value, 𝒞ν(z) = ∫dν(w)/(z−w), and ν is a solution if C(ν) = 0 ν-a.e.

**Proposition.** Let ν ≠ 0 be a finite positive solution without atoms.
(a) If ν is carried by a compact simple real-analytic arc Γ, then Γ is a segment of a line.
(b) ν is not carried by a real-analytic closed Jordan curve.

For C^∞ curves both statements fail. The measure with 𝒞ν(z) = 2z((z²−i)²−1)^(−1/2) is a positive solution on the two arcs ±√(t+i), −1 ≤ t ≤ 1, of a hyperbola (preimage of the arcsine measure under z²), and there are a simple C^∞ arc and a C^∞ Jordan curve that contain both arcs. On the sheet the proposition is known for boundaries of convex sets.

## Proof of (a)

**Step 1: the normal component vanishes on all of Γ.** Let z:[0,L] → Γ be an analytic parametrization, z′ ≠ 0; regard ν also as a measure on [0,L]. We have z(s)−z(t) = (s−t)B(s,t) with B analytic and without zeros near [0,L]². So z′(s)/(z(s)−z(t)) = 1/(s−t) + A(s,t) with A analytic near [0,L]². The imaginary part of z′(s)C_r(ν)(z(s)) is the integral of Im A(s,t) over |z(s)−z(t)| > r. Let r → 0: N(s) := ∫Im A(s,t)dν(t) = 0 for ν-almost every s. N is real-analytic on an open interval J ⊃ [0,L], and it vanishes on an infinite subset of [0,L], because ν has no atoms. So N = 0 on J.

**Step 2: the conjugate function is monotone.** Let Ω = ℂ∪{∞} ∖ Γ, m = ν(ℂ), Φ(z) = ∫log(z−w)dν(w) = U+iV. Then Φ′ = 𝒞ν in Ω, and Φ has the period 2πim. Let h: {|ζ|>1} → Ω be conformal, h(∞) = ∞. For w = z(t), 0 < t < L, consider arg(h(e^{iθ})−w) as a function of θ (the two end points of Γ are ν-null). Its derivative is Im A(s,t)ds/dθ where h(e^{iθ}) = z(s) ≠ w, and it jumps by +π at each of the two passages through w. So it is bounded on a period, uniformly in w, and V−m·arg ζ is a bounded harmonic function. As ν has no atoms, V is continuous up to |ζ| = 1. By Step 1 the increment of V along an arc of the circle is π times the ν-measure of the part of Γ that is passed. Hence dV ≥ 0 on the circle, dV ≠ 0, and ∂_θV > 0 for |ζ| > 1 by Poisson's formula.

**Step 3: a comb domain.** On the universal cover {Re σ > 0}, ζ = e^σ, each value v of V is taken exactly once on every line Re σ = const. Along the level curve {V = v} the function U is strictly monotone, because the derivative of Φ∘h does not vanish (∂_θV > 0), and it tends to +∞ as |ζ| → ∞. So F = Φ∘h∘exp maps {Re σ > 0} bijectively onto O = {u+iv : u > H(v)}, where H(v) is the limit of U on the curve {V = v} as |ζ| → 1. H has the period 2πm.

**Step 4: symmetry near Γ.** Extend z to a conformal map of a convex neighbourhood Q of [0,L] that is symmetric about ℝ, with Q∩ℝ ⊂ J, and let S(z(s)) = z(s̄). Let V = 0 at z(0), and continue V around z(0) to both sides of Γ. The derivative of V along z(s), s ∈ (Q∩ℝ)∖[0,L], is N(s) = 0. So for Im s → 0− and for Im s → 0+ the boundary values of V(z(s)) are πν([0,s]) and −πν([0,s]) (they are 0 for s < 0). Therefore the difference of the analytic functions Φ(z(s)) and conj Φ(z(s̄)), Im s < 0, has imaginary part 0 on Q∩ℝ. By reflection it extends analytically across Q∩ℝ, and it is U−U = 0 for s < 0. So it vanishes: Φ(S(x)) = conj Φ(x) modulo 2πim for x ∈ Ω near Γ.

**Step 5: conclusion.** By Step 4 S maps the end of the curve {V = v} near Γ to the end of {V = −v}, with the same values of U. So H(−v) = H(v), and O is symmetric about ℝ. Hence T = Φ^(−1)∘conj∘Φ is a well defined anticonformal bijection of Ω with T(∞) = ∞. Near Γ it is equal to S, because Φ modulo 2πim is injective by Step 3. So T, continued by the identity on Γ, is an anticonformal bijection of the sphere, that is, T(z) = αz̄+β. A map of this form with more than one fixed point is the reflection in a line, and all points of Γ are fixed. ∎

## Proof of (b)

Let z have the period L. Now z′(s)/(z(s)−z(t)) = (π/L)cot(π(s−t)/L)+A(s,t) with a periodic analytic A, and as in Step 1 N(s) = ∫Im A(s,t)dν(t) = 0 for all s. But ∫_0^L Im A(s,t)ds is, for every t, the change of arg(z(s)−z(t)) from s = t to s = t+L, which is ±π. So ∫_0^L N ds = ±πm ≠ 0, a contradiction. ∎

## Numerical test (evidence only; the program is not kept)

On three curved analytic arcs (two cubics, one sine curve) I took k = 2,…,5 subarcs with positive masses, each at least 0.6/k of the total mass, and lengths and gaps at least 4 % of the parameter interval. The solution with these masses is unique (Lemma 1 of `blind_reconstruction_supplement_A.md`). A search over the end points and masses always left an imaginary part of at least 2 % of the norm of the density. On a line it is 0.

## What it says about the open item "which sets carry positive solutions"

A set on one connected analytic arc carries a positive solution without atoms if and only if it has positive length and the arc is a segment. The next case is two disjoint analytic arcs. There Steps 1 and 4 still hold on each arc, but the local reflections need not extend to one global map, as the hyperbola shows.
