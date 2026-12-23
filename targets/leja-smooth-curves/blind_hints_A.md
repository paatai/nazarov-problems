Curated by Paata Ivanisvili

# Hints of level 2 for `blind_statements_A.md`: Leja sequences on compact sets with smooth outer boundary

Open this file only after an own attempt at level 1, and write down the time when you opened it. It contains statements of intermediate lemmas and one-line ideas. Nothing is proved here: every statement has to be proved by the reader or replaced by another one. What may be used without proof is listed in `blind_statements_A.md`.

**What takes the place of a decoupling of distant parts of the curve.** It is not shown that distant parts of Γ act independently. In good parameters the interaction of distant parts is given by a smooth kernel with mean zero, so its effect is a smooth linear statistic of the nodes. Such statistics are bounded by the quantity λ that is to be estimated (Lemma 4). For two reference points that are balanced around a base point the effect is of second order in the distances (Lemma 6). The inequalities for λ that result are closed by an energy argument (Lemmas 8–12).

**Standing assumptions.** K satisfies (S), 0 < τ ≤ 1, (x_j) is a τ-Leja sequence of K with x_j ∈ Γ for j ≥ 1, x_0 ∈ K is arbitrary. c = cap(K), μ is the equilibrium measure of K, ℓ = log(e/τ) ≥ 1, 𝕋 = ℝ/2πℤ, e(θ) = e^{iθ}. C, C_4, C_6 ≥ 1 and c_0, c_1 > 0 are constants that depend only on K: not on n, τ, x_0, the sequence, or on the parameters r, ρ below.

---

## 1. Parameters and kernel

**Lemma 1 (parameters in which the equilibrium measure is uniform).** For every i there is a C^∞ map z_i: 𝕋 → Γ_i such that
(a) if Γ_i is a curve, z_i is bijective and z_i′ ≠ 0 everywhere;
(b) if Γ_i is an arc, z_i(θ) = F_i(cos θ) with an injective F_i ∈ C^∞([−1,1]), F_i′ ≠ 0 on [−1,1]; so z_i is even and injective on [0,π];
(c) the restriction of μ to Γ_i is the image under z_i of p_i dθ/2π, where p_i = μ(Γ_i) > 0.
*Idea:* regularity of the Green function up to the boundary and the Hopf lemma; at an end point of an arc the square root opens the slit.

**Notation.** 𝕋_* is the disjoint union of N copies 𝕋_1, …, 𝕋_N of 𝕋; z: 𝕋_* → Γ is z_i on 𝕋_i; μ̃ is p_i dθ/2π on 𝕋_i (a probability measure with image μ); dx is Lebesgue measure on 𝕋_*. Distances are taken inside one 𝕋_i, on the circle. A function, measure or distribution on 𝕋_* is **even** if it is even on every 𝕋_i for which Γ_i is an arc (no condition on the other 𝕋_i).

**Lemma 2 (splitting of the logarithmic kernel).** For x, y ∈ 𝕋_* with z(x) ≠ z(y) let 𝖪(x,y) = log|z(x)−z(y)| − log c. Let s(x,y) = 0 if x, y lie on different components, s(x,y) = log|e(x)−e(y)| on a curve component, and s(x,y) = log|e(x)−e(y)| + log|e(x)−e(−y)| on an arc component. Then
(a) 𝖪 = s + 𝗄 with a real function 𝗄 ∈ C^∞(𝕋_*×𝕋_*); 𝖪, s, 𝗄 are symmetric, and even in each variable;
(b) ∫𝖪(x,y)dμ̃(y) = ∫s(x,y)dμ̃(y) = ∫𝗄(x,y)dμ̃(y) = 0 for every x ∈ 𝕋_*;
(c) 𝖪 ≤ C, and ∫|𝖪(x,y)|dy ≤ C for every x.
*Idea:* the divided differences of z_i, respectively F_i, do not vanish; the first equality in (b) is the equilibrium property of μ.

---

## 2. Potentials, excess, smooth statistics

**Nodes.** For j ≥ 1 choose θ_j ∈ 𝕋_* with z(θ_j) = x_j. The *positions* of x_j are P_j = {θ_j} on a curve and P_j = {θ_j, −θ_j} on an arc. Let ν_j = δ_{θ_j} on a curve and ν_j = ½(δ_{θ_j}+δ_{−θ_j}) on an arc. If x_0 ∈ Γ, define P_0 and ν_0 in the same way. If x_0 ∉ Γ, then x_0 lies in the inner domain G_i of a curve Γ_i, and ν_0 is the image under z_i^{−1} of the harmonic measure of G_i at x_0. Put σ_m = Σ_{j<m}ν_j − mμ̃ (total mass 0) and (𝒦σ)(x) = ∫𝖪(x,y)dσ(y).

**Facts.**
(F1) U_m(x) := log|w_m(z(x))| − m log c = (𝒦σ_m)(x) for x ∈ 𝕋_*, and ∫U_mdμ̃ = 0.
(F2) The *excess* M_m := max U_m = log(‖w_m‖_K/c^m) is ≥ 0, M_0 = 0, and U_m(p) ≥ M_m − log(1/τ) for p ∈ P_m, m ≥ 1.
(F3) g(z) ≤ C dist(z,K)^{1/2} near K; with the Separation Lemma, |x_i−x_j| ≥ c_1τn^{−2} for 0 ≤ i ≠ j < n, n ≥ 2.

From now on n ≥ 1 is fixed and **λ := max_{0≤m≤n}M_m**. The goal is λ ≤ Cℓ(1+log n).

**Lemma 3 (coercivity).** Let H^s_+ be the space of even real f ∈ H^s(𝕋_*), and 𝓔(f) = −⟨𝒦f,f⟩. 𝓔 is a continuous quadratic form on H^{−1/2}_+, and 𝓔(f) ≥ c_0‖f‖²_{H^{−1/2}} for every f ∈ H^{−1/2}_+ of total mass 0 (the masses on the single components need not vanish). Moreover 𝓔(f) ≥ 0 for every real f ∈ H^{−1/2}(𝕋_*) of total mass 0, even or not.
*Idea:* in Fourier coefficients s is diagonal and definite up to finitely many dimensions, 𝗄 is a compact perturbation, and strict positivity is the positivity of the logarithmic energy of neutral distributions in the plane.

**Lemma 4 (smooth statistics are bounded by the excess).** |∫ψdσ_m| ≤ C‖ψ‖_{C²}λ for every ψ ∈ C²(𝕋_*) and 0 ≤ m ≤ n.
*Idea:* by Lemma 3, up to an additive constant every even ψ is of the form 𝒦ψ_1; U_m has mean zero and is bounded above by λ.

---

## 3. Balanced references: a substitute for the Key Lemma of the source paper

For A, B > 0 put α = B/(A+B), β = A/(A+B); so α+β = 1 and αA = βB. For ξ ∈ (ℝ∪{∞})∖{0} let Φ(ξ;A,B) = α log(|ξ+A|/|ξ|) + β log(|ξ−B|/|ξ|), Φ(∞;A,B) = 0. Let κ = 1/5.

**Lemma 5 (two elementary inequalities).** There is an absolute constant C such that
(E1) Φ(ξ;A,B) ≤ 0 if ξ ∉ (−e^{−κ}A, e^{−κ}B);
(E2) Φ(ξ;A,B) ≤ C[log(B/ξ) + log(min(A,B)/min(A,ξ))] if 0 < ξ < e^{−κ}B, and Φ(ξ;A,B) ≤ C[log(A/|ξ|) + log(min(A,B)/min(|ξ|,B))] if −e^{−κ}A < ξ < 0.
*Idea:* concavity of the logarithm; (E1) is an elementary inequality of the source paper.

**Base point and excluded index.** Let x ∈ 𝕋_i, 1 ≤ m ≤ n, and let k be either ∅ (nothing is excluded) or an index in {0,…,m−1}. Put
U_m^{(k)} = Σ_{j<m, j≠k}∫𝖪(·,y)dν_j(y) (so U_m^{(∅)} = U_m); d = the minimum of 1 and of the distances from x to the positions p ∈ P_j ∩ 𝕋_i, 1 ≤ j < m, j ≠ k (d = 1 if there are none); D = log^+(1/|z(x)−x_0|) if k ≠ 0 or k = ∅, and D = 0 if k = 0.

**Lemma 6 (balanced references).** Let d > 0 and 0 < a, b ≤ 1, and let α, β belong to A = 2tan(a/2), B = 2tan(b/2). Then
 αU_m(x−a) + βU_m(x+b) ≤ U_m^{(k)}(x) + C[(λ+1)ab + ℓ(1+log(1/d)) + D].
*Idea:* run the switching strategy of the source paper downwards in the index j. The two references start at x−a and x+b and move to positions of nodes nearer to x, always on both sides of x and with the balanced weights α, β. Lemma 5 is for the singular part s. For the smooth part 𝗄 use Lemma 4 on the blocks of indices between two moves: the balance cancels the first-order term, and the products of the two distances decrease geometrically.

**Lemma 7 (comparison of values).** Let x, x_* ∈ 𝕋_i, |x−x_*| ≤ ½, 1 ≤ m ≤ n, and let d > 0 and D belong to x, m, k. Then
 U_m(x_*) ≤ U_m^{(k)}(x) + C[(λ+1)|x−x_*| + ℓ(1+log(1/d)) + D].
*Idea:* Lemma 6 with one reference at x_* and the other one on the other side of x, at a distance between ½ and 1, at a point where U_m ≥ −Cλ.

---

## 4. Averages

Fix an even φ ∈ C_c^∞((−1,1)), φ ≥ 0, ∫φ = 1, and let φ_r(t) = r^{−1}φ(t/r), 0 < r ≤ 1/8; convolutions are taken on every 𝕋_i. Put V_m = φ_r∗U_m, V_m^{(2)} = φ_r∗V_m and L = ℓ(1+log n+log(1/r)).

**Lemma 8.** For 1 ≤ m ≤ n: (a) U_m ≤ V_m + C_4(r(λ+1)+L) and U_m ≤ V_m^{(2)} + C_4(r(λ+1)+L) on 𝕋_*; (b) ‖V_m′‖_∞ ≤ C_4(λ+1+L/r).
*Idea:* average Lemma 7 over the base point. In (b) there is no term λ/r, and this is essential for the end of the proof.

**Lemma 9.** For 0 ≤ m ≤ n, 𝒦(φ_r∗σ_m) = V_m + e_m with ‖e_m‖_{C¹(𝕋_*)} ≤ Cr²λ (V_0 = 0).
*Idea:* the singular parts agree because φ is even; for the smooth parts use Lemma 4.

---

## 5. Energy of the smoothed discrepancy

Let 𝓔_m = 𝓔(φ_r∗σ_m) ≥ 0 for 0 ≤ m ≤ n, E = C_6(r(λ+1)+L), and Q = C_4(λ+1+L/r), the bound of Lemma 8(b).

**Lemma 10 (recursion).** C_6 can be chosen such that 𝓔_{m+1} ≤ 𝓔_m − 2M_m + 2E for 0 ≤ m < n.
*Idea:* expand the square; the new node is a near-maximum of U_m (F2), and Lemmas 8(a), 9 pass to the smoothed quantities.

**Lemma 11 (small excess implies small energy).** If 0 ≤ m ≤ n and M_m ≤ E, then 𝓔_m ≤ C(E^{3/4}Q^{5/4} + r⁴λ²).
*Idea:* V_m has mean zero, is bounded above by E and has Lipschitz constant Q; interpolate for the norm of H^{1/2} and use Lemma 3.

**Lemma 12 (the energy bounds the maximum).** For 0 ≤ m ≤ n and 0 < ρ ≤ 1/8: max V_m ≤ C[(𝓔_m log(e/ρ))^{1/2} + ρQ + r²λ].
*Idea:* Cauchy–Schwarz inequality for the form 𝓔, tested with a bump of width ρ at the maximum.

---

## 6. Conclusion

**Proposition 13 (the excess is logarithmic).** λ ≤ Cℓ(1+log n) for all n ≥ 1.
*Idea:* by Lemma 10 the energy decreases as long as the excess is above E, and by Lemma 11 it is small when the excess is below E; so all 𝓔_m are small compared with λ². Apply Lemmas 8(a) and 12 at an index m with M_m = λ. Fix first ρ, then r, depending only on K, so that λ ≤ θλ with θ < 1 would follow if λ were larger than Cℓ(1+log n).

**Corollary 14 (lower bounds).** Let x ∈ 𝕋_i, m = n, and k, d > 0, D < ∞ as in Section 3. Then U_n^{(k)}(x) ≥ −C[λ+1 + ℓ(1+log n) + ℓ(1+log(1/d)) + D].
*Idea:* boundedly many applications of Lemma 7, along a chain of points from a point of 𝕋_i with U_n ≥ −Cλ to x.

**Theorem 1.** Item 1 is Proposition 13. Item 2 is Corollary 14 at x = θ_k with the excluded index k, together with (F3) and the identity log|w_n′(x_k)| = (n−1)log c + U_n^{(k)}(θ_k) for x_k ∈ Γ; if k = 0 and x_0 ∉ Γ, average over ν_0. Item 3 follows from items 1 and 2 with the Bernstein–Walsh inequality and Cauchy's estimate at distance n^{−2} from K.

---

## 7. Order of the argument

1. Lemmas 1, 2: everything is transferred to circles; the kernel is explicit up to a smooth part with mean zero.
2. Lemmas 3, 4: the energy form is coercive; smooth statistics of the first m nodes are O(λ), for all m ≤ n at once.
3. Lemmas 5–7: a one-sided comparison of values of log|w_m| at neighbouring points, with a loss λ·(distance) + O(log). This is the step in which distant parts of the curve are under control.
4. Lemmas 8, 9: averages over arcs of a *fixed* small length r are Lipschitz with a constant O(λ), apart from L/r.
5. Lemmas 10–12: the energy of the discrepancy, smoothed at the scale r, is a monotone quantity as long as the excess is large, and it bounds the excess.
6. Proposition 13, Corollary 14, Theorem 1.

*Points where care is needed.* Several components (only the total mass of σ_m vanishes); end points of arcs (even functions of θ); a starting point inside the hull; no constant may depend on r or ρ before these are fixed.
