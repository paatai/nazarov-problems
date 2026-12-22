Curated by Paata Ivanisvili

# N108: does the proof of Petty's inequality in R³ classify the solutions of Π²K = cK?

22 December 2026 (PT). Read completely: Chen, Feng, Li, Xi, Xu, *Petty's conjectured projection inequality in dimension three*, unrefereed preprint, August 2026 (DOI 10.5281/zenodo.21828434 for all versions, 10.5281/zenodo.21828435 on the sheet; 20 pages), and Sections 1, 2, 5 of Saroglou, arXiv:1409.4347. P(K) = |ΠK|/|K|².

## 1. Answer

**No.** The proof does not contain a path of bodies on which P changes, to first order or otherwise. It has three parts.
1. *Class reduction (Schneider, Saroglou).* min P = min M, M(K) = max_x h_{Π²K}(x)/(h_K(x)|K|). Only a minimizer is used, not a general critical point.
2. *One direction.* h_{Π²K}(e) ≥ 4(∫A_e(t)^{1/2}dt)² (Saroglou, Corollary 5.5), A_e(t) = area of K∩{x·e = t}. Here K is moved: Steiner symmetrizations along directions ν ⊥ e. The motion is monotone for the one number h_{Π²K}(e), not for |ΠK|. (For |ΠK| no such monotonicity holds: Steiner symmetrization fails for P in general, as Saroglou proved; quoted in arXiv:1409.4347, p. 2.)
3. *One-dimensional inequality* for q(s) = (A_e(rs)/πr²)^{1/2}, where e is the direction of minimal support in isotropic position.

**What it gives for a solution** Π²K = cK (then P(K) = c/|K|): for every direction x
(1) c·h_K(x) ≥ 4(∫A_x(t)^{1/2}dt)²,
and hence c ≥ (3π²/4)|K|, with equality only for ellipsoids. With Saroglou's upper bound: (3π²/4)|K| ≤ c ≤ 8|K|, the ends are attained exactly for ellipsoids and prisms. For a solution with 3π²/4 < P(K) < 8 all inequalities of the proof are strict and nothing follows.

**Why no path can be read off.** For a solution K and every convex body N, with D(A,B) = V(A,A,B)³/(|A|²|B|) ≥ 1 (Minkowski's inequality),
(2) P(N) = P(K)·D(N,K)/D(ΠK,ΠN).
(From V(N,N,Π²K) = V(ΠK,ΠK,ΠN).) Both factors are 1 at N = K and stationary there. So on every C²-smooth path through a solution P is constant to first order. To show that K is not a solution, one needs a formula for the derivative of P that is proved without the equation. In the case of intersection bodies (Milman, Shabelman, Yehudayoff) the volume of IK is monotone under Steiner symmetrization, and |K| is constant; for ΠK no such symmetrization is known.

## 2. Is the proof of the preprint correct?

I found **no gap in the proof of Theorem 1.1** (the inequality and its equality case). Checked line by line: the reduction to q; (3.6)–(3.10); extreme points (Proposition 3.1); the block integrals; Lemmas 3.2–3.4, Proposition 3.5, (3.28), Lemma 3.6 (also for blocks beyond s = 1 and for the block that crosses s = 1); approximation from above; equality case.
The numerical margins are small but correct; verified with interval and exact rational arithmetic (`code_A/check_preprint.py`): min W − π²/192 = 0.00177…, min Θ₀ − π/128 = 3.8·10⁻⁵, min E + 1/45 = 1.3·10⁻⁴, and the polynomial inequalities of Lemma 3.3. Section 5 (the upper bound 18) was read, but its quotations from Schneider were not checked; it is not needed here.
*Consequence for the sheet:* the lower bound c ≥ (3π²/4)|K| for solutions can be stated with this reference ("proof read and checked by us, not refereed").

## 3. Short proofs of the two inequalities of Saroglou

**Lower bound.** Let K_x(t) ⊂ x^⊥ be the section of K at height t. For a unit vector w ⊥ x and m = x×w, |K|w^⊥| = ∫(h_{K_x(t)}(m)+h_{K_x(t)}(−m))dt. So ΠK|x^⊥ is, up to a rotation by 90°, the difference body of the Minkowski integral K̄_x = ∫K_x(t)dt, and
(3) h_{Π²K}(x) = V₂(K̄_x − K̄_x) = 4V₂(∫K_x(t)dt) if K = −K.
By Brunn–Minkowski this is at least 4(∫A_x(t)^{1/2}dt)². Equality holds if and only if almost all sections orthogonal to x are homothetic (and K̄_x is symmetric). No symmetrization and no approximation is needed.
**Upper bound for zonoids.** With the generating measure N of K, Π²K is given by the four-fold integral (1.1) of `constructor_A.md`, and 8|K|h_K ≥ h_{Π²K} is Hlawka's inequality |q₁|+…+|q₄| ≥ |q₁+q₂|+|q₁+q₃|+|q₁+q₄| for q₁+…+q₄ = 0; the exact remainder is 2min|q_i| for the sign pattern (+,+,−,−) and 0 otherwise. So for every solution
(4) (8|K|−c)h_K(x) = (16/3)∫⁴m(x·z₁,…,x·z₄)dN⁴ for all x.

## 4. What came out instead of the classification

`constructor_A.md`: **Theorem 1.** A prism whose base is not a parallelogram has a neighbourhood in which all solutions are prisms. (Corollary: with the ninth pass, the strictly convex solutions other than ellipsoids, if there are any, can accumulate modulo linear maps only at each other and at the cube.) **Proposition 2.** If every strictly convex solution attracts its neighbourhood under Π², then only ellipsoids are left.

## 5. Tested and not useful, or open

- *Monotonicity for bodies symmetric in the coordinate planes.* The proof for bodies of revolution would extend if Π² preserved the property "h_K decreases when the normal is rotated from e₁ to e₂". The linearized kernel is not positive for elongated bodies of revolution (`code_A/kernel_test.py`), so this fails in general.
- *Other solutions.* Newton's method for the smooth equation in even spherical harmonics (`code_A/newton_solutions.py`; classes with the symmetry of the cube, the icosahedron, D₂–D₆, degree up to 36; without symmetry only degree 8): all positive solutions found, about 750 runs with convergence, are ellipsoids; the others change sign and are not resolved. This does not see singular solutions, for example near prisms.
- *Reformulation.* If ρ_C⁴ = f_K is the density of S_K, then Π²K = cK is equivalent to 𝓘(𝓘(C)) = c^{1/2}C for the operator ρ_{𝓘(C)}(w) = 2(det∫_{C∩w^⊥}zz^Tdz)^{1/4} on star bodies; the intersection body operator has the area of the section in place of the determinant of its inertia matrix. The method of Milman, Shabelman and Yehudayoff does not apply directly, because the exponent of the invariant norm of f_K is 3/4 < 1.
- *The method of Y. Zhang (arXiv:2611.17926) for ΠK = cK°.* It integrates the inequality "area of the section K∩v^⊥ ≤ area of the projection of K onto v^⊥ along the boundary point with normal v" against S_K and shows that equality must hold; then K is an ellipsoid. For Π²K = cK this cannot work directly: prisms are solutions, and for a prism whose base is not a Radon curve the integrated inequality is strict.
- *Open:* parallelepipeds in Theorem 1; the classification in R³. For d ≥ 4 see Section 6; formula (3) also uses that the projections are planar.

## 6. Dimension d ≥ 4

The proof of Theorem 1 starts from κ ≤ 1, that is, Π²K ⊂ 2^d|K|^{d−2}K for zonoids. For d ≥ 4 this is Saroglou's Conjecture 1.3 (arXiv:1409.4347) and open. So neither the theorem nor an answer to the question on direct sums of balls, planar bodies and segments follows for d ≥ 4. No counterexample was found or looked for by computation.

## 7. Proposed text for the sheet N108 (only after the checks of `constructor_A.md`)

*Status line, replace the last sentence:* "Every prism over a base that is not a parallelogram, and every ellipsoid, is isolated from all other solutions. Open: whether every strictly convex solution in ℝ³ is an ellipsoid; for d ≥ 4, the classification beyond polytopes and bodies of revolution."

*New item in "Our progress":* "**Prisms are isolated.** Let C = −C ⊂ ℝ² be a convex body that is not a parallelogram. There is ε > 0 such that every K with Π²K = cK whose Banach–Mazur distance to C×[−1,1] is less than 1+ε is a prism. Idea: for a zonoid with generating measure N the equation says that Σ_k Φ(z₁+z_k) and κΣ_i Φ(z_i) have the same integral with respect to N⁴ for all even Φ of degree 1, where κ = c/(8|K|) ≤ 1 and z_i are the four vectors of Cramer's rule for v₁,…,v₄ (for Φ = |x·v| this is Hlawka's inequality and contains Saroglou's Π²K ⊂ 8|K|K).
Take Φ(v) = min(|v₃|,H(v')), which vanishes exactly on the plane of the base and on the axis. If K is close to a prism, a blow-up shows that the small deviations have to satisfy a mixing equation whose only solutions are linear, or a few vectors carry the deviation; for a single vector the left side exceeds the right side by a fixed factor, unless the base is a parallelogram."

*In "Related problems":* "For n = 3 the proof of Chen, Feng, Li, Xi and Xu was read and checked by us (unrefereed). It gives c ≥ (3π²/4)|K| for every solution, with equality only for ellipsoids, but no classification: it contains no path on which |ΠK||K|^{−2} changes."
