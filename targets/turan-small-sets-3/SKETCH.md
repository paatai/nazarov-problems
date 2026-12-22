Curated by Paata Ivanisvili

# Sketch: Turán's lemma with small exceptional sets, all frequency sets (N234, third pass)

Started 02:35 PT, 22 December 2026. Main problem: N234 (second, only if blocked: N129, qualitative). Notation: P(t) = Σ_{k≤n} c_k e^{iρ_k t},
ρ_k real, I = [0,1], E ⊂ I measurable, x = |E|, M = sup_I|P|, m = sup_{I∖E}|P|, spread Λ = max ρ − min ρ. Question: M ≤ e^{B(x)n+o(n)} m, B(0+) = 0?

Status at 04:00 PT: no proof and no counterexample. One elementary reduction (item 0) and the exact points where the ideas below stop.

0. **Reduction to the centre of an interval (survives, elementary).** N234 is equivalent to the central version: |P(0)| ≤ e^{B_c(|E|)n+o(n)}
   sup_{[−1,1]∖E}|P| for all measurable E ⊂ [−1,1], B_c(0+) = 0. (Put r = √x; a maximum point in [r, 1−r] is the centre of a window of
   length 2r in I, where E has relative measure ≤ √x; a maximum point in [0,r) is compared with [r, 1−r] by Halász's theorem at the cost
   30n²e^{6n√(2r)}.) So the endpoint effect √x can be split off, and only two-sided estimates at a centre are needed. Folding (P(t)+P(−t))/2
   gives the equivalent one-sided form for cosine sums Σ b_j cos(ρ_j t) at t = 0.
1. **Lattice and Chebyshev multipliers (as in item (vii) of the sheet).** Values at t = kδ of the even part are Σ b_j T_k(cos ρ_jδ). A
   polynomial R = Σ r_kT_k with R(cos ρ_jδ) = 0, r_k = 0 at the indices that hit E and r_0 = 1 gives the estimate. The cost is
   e^{C·(number of hits)}, which is e^{CnK|E|} for N = Kn lattice points: a linear rate. The multiplier that kills the n frequencies has degree
   about 8n, so the 8n outermost lattice points must be free of E. This fails for porous sets E near the ends of the window (about 8nx of these
   points are hit for every dilation), and re-expanding at a hit costs a factor ≥ 1, so the recursion does not close. Fails there.
2. **Potential theory.** In a window of length θn/Λ the sum behaves like a polynomial of degree ≤ 2n, up to a factor e^{εn}. So a
   counterexample needs E of density ≥ c'(c) near the maximum point at the scale n/Λ, while |E| → 0 at scale 1. For frequencies ≥ 0 the
   function log|P| grows in the upper half-plane only like that of a polynomial, but in the lower half-plane like Λ|y|. With these two
   growth conditions alone (subharmonic functions instead of exponential sums) the claim is false, because the lower half-plane allows any
   behaviour on the real line. So a proof has to use that P is an exponential sum, not only its growth. Stops here.
3. **Interpolation determinants.** The ratio of maximal generalized Vandermonde determinants on I and on I∖E costs e^{cn²x}, because it
   measures all eigenvalues of the concentration operator and not only the largest one. The Harish-Chandra–Itzykson–Zuber integral shows that
   |det(e^{iρ_js_k})| is at most the polynomial (Vandermonde) value, and that polynomials are extremal if nΛ|E| ≪ 1; for large Λ the
   lower bounds for the nodes are far too small. Fails for large spread.
4. **Induction by a symmetry (Nazarov's proof on the circle).** For t ↦ −t and P^♯(t) = conj P(−t) (same frequencies) his Lemma 2 holds on a
   symmetric interval with f = (P+P^♯)/2, g = (P−P^♯)/2, but f and g keep all n frequencies, so there is no induction. No substitute for the
   doubling map z ↦ z² was found.
5. **Opposite direction (counterexample).** By Halász's theorem the superlevel set {|P| > m} is not contained in a short interval; by item 2 it is
   dense near the maximum point at the scale n/Λ. The known necessary conditions still allow "one large polynomial spike of width c²n/Λ and a
   sparse geometric train of small spikes". All constructions tried (products, sums of modulated clusters, unions of a cluster and a
   progression, quadratic frequencies as free Schrödinger evolution on the circle) fail: exponential concentration at rate e^{−cn} needs
   one structure with about n degrees of freedom (one cluster or one progression), and both types force |E| ≥ c'(c). Heuristic only.
