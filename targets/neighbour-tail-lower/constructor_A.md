Curated by Paata Ivanisvili

# Constructor A — target `neighbour-tail-lower` (problem N066): P{N_z ≥ N} ≥ exp(−CN^{7/5})

Started 03:02 PT, finished 04:06 PT, December 22, 2026. Status: claimed, audit pending.

## 1. Result box

> f is the Gaussian entire function, U = log|f| − ½|z|², N_z the number of neighbours of the basin that contains z.
>
> **Theorem 1.** There is an absolute constant C such that P{N_z ≥ N} ≥ exp(−CN^{7/5}) for all N ≥ 1 and z ∈ ℂ.
>
> Known before: exp(−½N² log N − 4N²) ≤ P{N_z ≥ N} ≤ Ce^{−cN}. So cN − C ≤ −log P{N_z ≥ N} ≤ CN^{7/5}. This is a partial answer to Question 12.4 of Nazarov–Sodin–Volberg; the order stays open.
>
> **Theorem 2 (deterministic).** For every n ≥ 1 and N = 2^n−1 there is an entire function F with a zero a and N saddles, each joined by its two descending separatrices to a and to a zero b_k, the b_k different; this survives perturbations that are allowed with probability ≥ exp(−CN^{7/5}). (Exact form: `blind_statements_A.md`.)
>
> **Proposition 3.** Properties of the vertex model M(ω) = e^ω(1+2e^{3ω}cos(rω+iλ)).

*Main idea.* The ascending curves that start at a run up a crest (a curve along which U grows with slope g and across which U = −(distance)²). At its end there is a zero b of f exactly on the crest. The ascending curves split there and go to the left and to the right, along two new crests, and so on: a binary tree with N forks. In front of every fork zero b sits a saddle, joined to b and, down the tree, to a. *Difficulty:* the ascending flow contracts areas like e^{−2t}, so far from a the basin of a is an extremely thin neighbourhood of the tree, and each of the N forks has to be placed with a precision e^{−T}, T the travel time from a. This is done by a topological argument (theorem of Poincaré–Miranda) with one real parameter per fork. *Cost.* N zeros need an area of order N, so the longest crests have length √N. If their slope is g, their travel time is T = √N/g, and the precision costs N·T; their depth is D = g√N, and this costs D^{3/2} per unit of length. The sum N^{3/2}/g + (g√N)^{3/2}√N is minimal for g = N^{1/10}, and then it is of order N^{7/5}. (For one path of length R in place of N forks the same count is R/g+(gR)^{3/2}R, with the minimum R^{8/5}; this is the true order for the distance to the sink, [NSV], Theorem 1.5.) The free space needed around a crest of length L is only of order D^{1/2} ≈ L^{3/5}, so the tree fits into an area of order N, and there is no loss in the exponent.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Proposition 3 | [proved], §4 |
| Theorem 2 | [proved], §§5–9 |
| Theorem 1 | [proved] from Theorem 2, §10 |
| Checks of the vertex model, of Lemma 5.4, and of a tuned tree with 3 forks | [numerical], §12, `code_A/` |
| 7/5 is the correct exponent | heuristic only, not claimed |
| Upper bound | unchanged (Ce^{−cN}, `basin-counts-chains`) |

## 3. Notation

|g|_♭(z) = |g(z)|e^{−|z|²/2}, U_g = log|g|_♭. For |τ| = 1, w ∈ ℂ let (𝒯_{w,τ}g)(z) = g(τ̄(z−w))e^{zw̄−|w|²/2}; then |𝒯_{w,τ}g|_♭(z) = |g|_♭(τ̄(z−w)), and 𝒯_{w,τ}𝒯_{w',τ'} = ϑ·𝒯_{w+τw',ττ'} with a constant |ϑ| = 1. φ(u) = (2π)^{−1/2}e^{−u²/2}, Φ(z) = ∫_{−∞}^zφ. Moving the path of integration gives, for real a, b,

(3.1) |φ(a−ib)| = φ(a)e^{b²/2}, |Φ(a−ib)| ≤ e^{b²/2}Φ(a); and Φ(−a) ≤ e^{−a²/2} for a ≥ 0, Φ(z)+Φ(−z) = 1.

*Ascending curves* are the solutions of z' = ∇U(z). A saddle s has two ascending separatrices (ascending curves that start at s) and two descending ones (they end at s if traversed upwards). If U = −y²+log|M(ζ)|, ζ = x+iy, M analytic, then U_x = Re(M'/M), U_y = −2y−Im(M'/M). ΔU = −2 outside the zeros. C, c are positive absolute constants which may change.

## 4. The vertex model

Let 0.9 ≤ r ≤ 1, λ real,

M(ω) = M_λ(ω) = e^ω(1+2e^{3ω}cos(rω+iλ)) = e^ω+e^{λ}e^{(4−ir)ω}+e^{−λ}e^{(4+ir)ω}, V = V_λ = log|M_λ|, ω = x+iy.

The three terms are called, in this order, the stem, the right arm (it dominates the left one for y > 0) and the left arm.

**Proof of Proposition 3.** *The real axis, λ = 0.* Put N_0(x) = 1+2e^{3x}cos rx, K(x) = 1+e^{3x}(8cos rx−2r sin rx); then V_x = K/N_0 on ℝ. Let x_1 = arctan(4/r)/r. K > 0 on (−∞,x_1]: for x ≤ −0.71 because e^{3x}(64+4r²)^{1/2} ≤ 0.119·8.25 < 1, for −0.71 ≤ x ≤ 0 because cos rx > 0 ≥ sin rx, for 0 ≤ x ≤ x_1 because tan rx ≤ 4/r. On [x_1,π/r) we have K' = e^{3x}((24−2r²)cos rx−14r sin rx) < 0, since (24−2r²)/(14r) < 4/r; moreover K(x_1) = 1 and K(π/(2r)) = 1−2re^{3π/2r} < 0. So K has exactly one zero x_s in (−∞,π/r), and x_1 < x_s < π/(2r). N_0 > 0 on (−∞,π/(2r)] (for x ≤ −0.24 because 2e^{−0.72} < 1, else because cos rx ≥ 0); on [π/(2r),π/r) N_0' < 0 and N_0 has exactly one zero x_b, a simple one. This gives the signs of V_x, and M has a simple zero at x_b. With E = e^{3x_s}cos rx_s > 0, K(x_s) = 0 reads 2re^{3x_s}sin rx_s = 1+8E, so

(4.1) V_yy(x_s) = −V_xx(x_s) = −K'(x_s)/N_0(x_s) = (7+(32+2r²)E)/(1+2E) ∈ [7,17].

*The ascending separatrix σ⁺.* Write M_0 = e^{4ω}(2c+q), c = cos rω, q = e^{−3ω}, σ = sin rω, sh = sinh ry, ch = cosh ry, u = rx. In x ≥ x_s ≥ x_1 ≥ 1.3258 we have |q| = e^{−3x} < 0.0188. As −Im(M_0'/M_0) = Im((2rσ+3q)/(2c+q)), Im σc̄ = sh·ch, and |Im σq̄|, |Im qc̄| ≤ |q|(sh+ch|sin 3y|), |sin 3y| ≤ 3.34 sh for y > 0,

(4.2) V_y·|2c+q|² = 4r sh·ch+Im(2rσq̄+6qc̄) ≥ (4r−35|q|)sh·ch ≥ 2.9 sh·ch (x ≥ x_s, y > 0).

On the half-line x = x_s, y ≥ 0, let Q(y) = V_x·|2c+q|² = 4|2c+q|²−Re[(2rσ+3q)·conj(2c+q)] = 16|c|²+10Re cq̄+|q|²−4r sin u cos u−2rRe σq̄; Q(0) = 0. Since |c|² = cos²u+sh², |ch cos 3y−1| ≤ ½sh²+4.5y² ≤ 6.1sh², |sh sin 3y| ≤ 3.34sh² and 0 < cos u ≤ cos arctan(4/r) ≤ 0.243, the function Re cq̄ = |q|(cos u ch cos 3y+sin u sh sin 3y) differs from its value at y = 0 at most by 4.9|q|sh², and Re σq̄ = |q|(sin u ch cos 3y−cos u sh sin 3y) at most by 7|q|sh². So

(4.3) Q(y) ≥ (16−49|q|−14|q|)sh² ≥ 14sh² (y ≥ 0).

σ⁺ starts at x_s vertically into the upper half-plane. By (4.2), (4.3) it cannot leave {x > x_s, y > 0}: at its first exit after a short time it would be on x = x_s, y > 0, where V_x > 0. (Near x_s: V_x(x_s,y) = by²+O(y⁴), b > 0, by symmetry and (4.3); inserting x = x_s+αy²+… into the equation of σ⁺ gives α = b/(3ν) > 0, where ν = V_yy(x_s). So σ⁺ enters x > x_s.) y increases along it, and V_y ≥ 2.9sh·ch/(2ch+0.02)² ≥ 0.7tanh ry, so y → ∞.

*Dependence on λ.* V is harmonic, so arg M is constant along its gradient curves. Let s(λ) be the continuation of x_s, M_λ'(s(λ)) = 0. For small |λ| the descending separatrix of s(λ) that is close to (−∞,x_s] goes to x → −∞, where M = e^ω(1+O(e^{3x})). So y(λ) = lim Im ω along it exists and equals arg M_λ(s(λ)) (the branch with y(0) = 0), and

(4.4) y'(0) = Im ∂_λlog M_λ(x_s)|_{λ=0} = −2e^{3x_s}sin rx_s/N_0(x_s) = −(1+8E)/(r(1+2E)) ∈ [−4/r,−1/r]. ∎

*The model for small λ, high up.* In (4.2), (4.3) replace c, σ by cos(rω+iλ), sin(rω+iλ). This changes V_y|2c+q|², Q and |2c+q|² at most by C|λ|ch². As sh ≥ c·ch for y ≥ 1/10, there is an absolute λ_1 > 0 such that for |λ| ≤ λ_1

(4.5) V_y ≥ c, |V_x| ≤ C on {x ≥ x_s, y ≥ 1/10}; V_x > 0 on {x = x_s, y ≥ 1/10}.

Now the model with a perturbation. For g ≥ 1 and an analytic function η̂ let

(4.6) Ṽ(ω) = log|M_λ(ω)+η̂(ω)|−(Im ω)²/g².

**Lemma 4.1.** There are absolute constants λ_0 ∈ (0,1/100) and C_1 such that for all Y_1 ≥ 1, X_1 ≥ C_1 there are X_2 > 2, η_0 > 0, C_4 (depending on X_1, Y_1) with the following property. Let 𝔅 = [−X_1,X_2]×[−Y_1,Y_1], |λ| ≤ λ_0, g^{−2} ≤ η_0, and |η̂| ≤ η_0 in the 1-neighbourhood of 𝔅. Then:
(a) Ṽ has a nondegenerate saddle s̃ with |s̃−x_s| ≤ 1/10. One descending separatrix of s̃ (the *upper* one) ends at a simple zero b̃ of M_λ+η̂, |b̃−x_b| ≤ 1/10, without leaving 𝔅. The other one (the *lower* one) leaves 𝔅 through the side x = −X_1, at a height ỹ with |ỹ| ≤ 5λ_0; ỹ ≤ −λ_0/2 if λ = λ_0, and ỹ ≥ λ_0/2 if λ = −λ_0.
(b) An ascending curve that enters 𝔅 at −X_1+iy, |y| ≤ λ_0/4, y ≠ ỹ, leaves 𝔅 through the side Im ω = Y_1 if y > ỹ, and through Im ω = −Y_1 if y < ỹ, in a point with x_s−1/10 ≤ Re ω ≤ X_2−1. Its time in 𝔅 is ≤ C_4+(1/6)log(1/|y−ỹ|). On it |∇Ṽ| ≤ C_4, and |M_λ+η̂| ≥ 1/C_4 in the discs of radius 1/C_4 around its points. If y ↓ ỹ (y ↑ ỹ), the exit point tends to the exit point of the right (left) ascending separatrix of s̃.
(c) s̃, b̃, ỹ, and the exit points in (b), depend continuously on the data (y,λ,η̂,g^{−2}), the exit points also at y = ỹ if they are defined there by the limits in (b). For fixed λ and g the change of ỹ is ≤ C_4δ if η̂ changes by at most δ in the 1-neighbourhood of 𝔅.

*Proof.* All constants are uniform in r ∈ [0.9,1] by compactness. *1. Near the axis.* Consider first λ = 0, η̂ = 0, g = ∞. The interval [−2,x_s] and the parts of σ^± (σ^− is the mirror image of σ⁺) with |y| ≤ 1/10 form a compact set 𝒦 without zeros of M_0, on which x_s is the only critical point; σ⁺ reaches the height 1/10 at a point with x > x_s. By the persistence of hyperbolic critical points and their local invariant curves, and by the continuous dependence of solutions on the data, there is an absolute number λ_2 > 0 such that for |λ|, |y| ≤ λ_2, g^{−2} ≤ λ_2 and |η̂| ≤ λ_2 (near 𝒦) the following holds. There is a saddle s̃ near x_s; the union W of s̃ and its descending separatrices is, for −2 ≤ x ≤ x_s+c, a curve close to the axis; an ascending curve that starts at −2+iy stays close to the axis until it enters a small fixed neighbourhood 𝒰 of x_s; there it tends to s̃ if it is on W, and otherwise it leaves 𝒰 close to σ⁺ or to σ^−, according to the side of W on which it is; then it reaches the height ±1/10 at a point with x ≥ x_s+c. In 𝒰 the vertical distance d of the curve from W satisfies d' ≥ 6d, because the expanding eigenvalue of the model is ≥ 7; so the time in 𝒰 is ≤ C+(1/6)log(1/d_0), d_0 the distance at the entrance. The upper separatrix ends at a zero b̃ near x_b, because in the model V_x < 0 on (x_s,x_b) and near a simple zero all descending curves end at the zero.

*2. High up.* By (4.5) and its mirror image, for |λ| ≤ λ_1, η̂ = 0, g = ∞ the curves that reach {|y| = 1/10, x ≥ x_s+c} go on to |y| = Y_1+1 within x ≥ x_s, in a time ≤ C(Y_1+1), and |x| ≤ C(Y_1+1) =: X_2−3 on them. If g^{−2} and η̂ are small enough, depending on Y_1, this remains true up to |y| = Y_1 with x ≥ x_s−1/10, x ≤ X_2−1.

*3. Far to the left.* For x ≤ −2, |y| ≤ 1, |λ| ≤ 1/100 write M_λ = e^ω(1+ϖ), ϖ = 2e^{3ω}cos(rω+iλ), |ϖ| ≤ 4e^{3x} ≤ 0.01. M_λ'/M_λ = 1+ϖ'/(1+ϖ) is real for y = λ = 0, and its derivatives with respect to ω and λ are ≤ 45e^{3x}. So V_x ≥ 0.9, |V_y| ≤ 45e^{3x}(|y|+|λ|), and by Gronwall's lemma the height of a gradient curve of V changes between x = −∞ and x = −2 at most by 0.05(|y|+|λ|), where |y| is its height at x = −2 (∫_{−∞}^{−2}50e^{3x}dx ≤ 0.042). For the perturbed potential on [−X_1,−2] there is an additional change which tends to 0 with η_0 (X_1 fixed), say ≤ λ_0/100.

*Conclusion.* By (4.4) there is an absolute λ_0 ≤ min(λ_1,λ_2/10,1/100) such that 0.9|λ| ≤ −y(λ)sgn λ ≤ 4.6|λ| for |λ| ≤ λ_0. On the lower separatrix of the model arg M_λ = y(λ), and arg M_λ = Im ω+O(e^{−3X_1}) at x = −X_1. So for X_1 ≥ C_1 and small η_0 the statements on ỹ follow. A curve that enters 𝔅 at −X_1+iy, |y| ≤ λ_0/4, is at x = −2 at a height ≤ λ_0 ≤ λ_2, so Step 1 and Step 2 apply to it; the distance d_0 in Step 1 is ≥ |y−ỹ|/C(X_1), because the flow between x = −X_1 and 𝒰 is a diffeomorphism with bounded derivatives. This gives (b); the bounds for ∇Ṽ and M_λ+η̂ hold because all curves stay in a compact set without zeros. (c) is the continuous (and smooth) dependence of the objects in Steps 1–3 on the data; near s̃ it follows from the continuity of the local invariant curves and from the fact that curves passing s̃ closely leave 𝒰 close to its ascending separatrix. ∎

## 5. The tree

**5.1. Parameters.** Let r = 2^{−1/10}, so 0.93 < r < 0.94. For j ≥ 0 let

g_j = G2^{j/10}, μ_j = μ2^{3j/10}, L_j = f_{j−2}+μ_j, f_j = f_{j−2}+L_j (f_{−1} = f_{−2} = 0),
ℓ_j = L_j−g_j, p_j = L_j−2g_j, D_j = Σ_{i=0}^j(g_iℓ_i+3g_i²), D_{−1} = 0.

L_j will be the length and g_j the slope of an edge of scale j; μ_j is the free space around it. As f_j = 2f_{j−2}+μ_j, we have f_j = Σ_{0≤i≤j/2}2^iμ_{j−2i} = μ2^{3j/10}Σ_{0≤i≤j/2}2^{2i/5}, and hence

(5.0) 0.4μ2^{j/2} ≤ L_j ≤ f_j ≤ 5μ2^{j/2}, μ_j ≤ L_j; L_j and f_j increase with j.

The constants are chosen in this order, and all of them are absolute: λ_0, C_1 from Lemma 4.1; X_1 ≥ C_1 and Y_1, large (see the proof of Lemma 6.1); X_2, η_0, C_4 from Lemma 4.1; G, large; μ, large in terms of G. "G large", "μ large" is used finitely many times. By (5.0) D_j ≤ C(Gμ+G²)2^{3j/5}, μ_j² = μ²2^{3j/5}, ℓ_j/g_j ≥ c(μ/G)2^{2j/5}, g_{j+1}² ≤ 2G²2^{j/5}. So for μ large, for all j ≥ 0,

(5.1) D_j+100g_{j+1}²+j+1 ≤ 10^{−4}μ_j², ℓ_j/g_j ≥ 100g_{j+1}²+j.

n ≥ 1 is the number of generations, N = 2^n−1.

**5.2. Edge functions.** For 0 ≤ j ≤ n let

(5.2) E_j(ζ) = e^{ζ²/2+g_jζ}[Φ(ℓ_j−ζ)−Φ(−3g_{j+1}−ζ)] = ∫_{−3g_{j+1}}^{ℓ_j}(2π)^{−1/2}e^{−u²/2+(u+g_j)ζ}du,

an entire function. Let I_j = [−3g_{j+1},ℓ_j] ⊂ ℝ and d = dist(ζ,I_j), ζ = x+iy. By (3.1), applied to the bracket for x ≥ 0 and to Φ(3g_{j+1}+ζ)−Φ(ζ−ℓ_j), which is the same number, for x < 0, the bracket is ≤ 2exp(½y²−½(d²−y²)) in modulus. As |e^{ζ²/2+g_jζ}|_♭ = e^{g_jx−y²} and g_jx ≤ g_jℓ_j+g_jd ≤ g_jℓ_j+g_j²+d²/4,

(5.3) |E_j|_♭(ζ) ≤ 2e^{g_jx−d²/2} ≤ 2e^{g_jℓ_j+g_j²−d²/4}.

Let Ê_j = E_j for j < n and Ê_n(ζ) = (ζ/p_n)E_n(ζ). As |ζ| ≤ ℓ_n+d, (5.3) gives |Ê_j|_♭(ζ) ≤ e^{g_jℓ_j+2g_j²−d²/5} for all j ≤ n (G large).

**5.3. Recursion.** F_0 = E_0, and for 1 ≤ j ≤ n

(5.4) F_j = Ê_j+e^{λ}c_j^+𝒯_{L_j,i}F_{j−1}^{(+)}+e^{−λ}c_j^−𝒯_{L_j,−i}F_{j−1}^{(−)}, c_j^± = exp(g_jℓ_j+3g_j²∓2ig_jg_{j−1}).

Here F_{j−1}^{(±)} are two functions F_{j−1} with their own parameters, and λ ∈ [−λ_0,λ_0] is a parameter of this step. Finally F = e^{−D_n}F_n.

So F = Σ_eA_e, where e runs over the 2^{n+1}−1 *edges* of a binary tree: one edge of scale n, the *trunk*; every edge e of scale j(e) = j ≥ 1 ends in a *fork* v(e) with a parameter λ_{v(e)}, where two edges of scale j−1 start, its *right child* (first term with 𝒯_{L_j,i}) and its *left child*. There are N forks; the vector of parameters is λ ∈ 𝒬 := [−λ_0,λ_0]^N. Every edge has its coordinate ζ_e = τ̄_e(z−w_e), |τ_e| = 1. If p is the parent of e and has the scale j+1, then

(5.5) ζ_p = L_{j+1}+iζ_e (right child), ζ_p = L_{j+1}−iζ_e (left child); the coordinate of the sibling of e is −ζ_e.

Unfolding (5.4) we get

(5.6) |A_e|_♭(z) = e^{κ_e}|Ê_j|_♭(ζ_e(z)), κ_e = −D_j+Σ_u(±λ_u) (j = j(e)),

the sum over the n−j forks u between the trunk and e, with the sign + (−) if the path turns right (left) at u. The set core(e) = {z: ζ_e(z) ∈ I_j} is a segment. By the bound for Ê_j and g_jℓ_j+3g_j² = D_j−D_{j−1},

(5.7) |A_e|_♭(z) ≤ e^{λ_0(n−j)−D_{j−1}−g_j²−dist(z,core e)²/5}.

*Reflection.* g*(z) = conj g(z̄) maps the family of functions (5.4) to itself: right and left are exchanged and the parameters change their signs. So it is enough to consider right children in the proofs below.

*Local form.* Fix e. There is an entire function F_{(e)} with |F_{(e)}|_♭(ζ_e(z)) = |F|_♭(z), namely F_{(e)} = 𝒯^{−1}F, 𝒯 the product of the operators 𝒯 between the trunk and e. All ratios A_{e'}/A_{e''} are ratios of functions of ζ_e in which the operators common to e' and e'' and all other common factors cancel. Let A_e^0 be the term A_e with the bracket [Φ−Φ] in (5.2) replaced by 1.

**Lemma 5.1 (forks).** Let e be an edge of scale j ≥ 1, e_+ and e_− its right and left child, s = ζ_e−p_j. Then

A_{e_±}^0/A_e^0 = e^{±λ_{v(e)}}exp((3g_j∓ig_{j−1})s−s²), divided by 1+s/p_n if e is the trunk.

*Proof.* 𝒯_{L,i}(e^{ζ²/2+hζ}) = exp(−½(ζ−L)²−ih(ζ−L)+ζL−½L²). Divide by e^{ζ²/2+gζ} and insert ζ = L−2g+s, where L = L_j, g = g_j, h = g_{j−1}: the exponent is −(ζ−L)²−ih(ζ−L)−gζ = −(s−2g)²−ih(s−2g)−gL+2g²−gs = −s²+(3g−ih)s−gL−2g²+2igh, and gL+2g² = gℓ_j+3g². So the factor c_j^+ gives the claim for e_+; e_− follows by reflection. ∎

**Lemma 5.2 (geometry).** Let e ≠ e' be edges which are not *adjacent*, i.e. neither is a child of the other one and they are not siblings. Put M = j(e') if e' is an ancestor of e, M = j(e) if e' is a descendant of e, and otherwise let M+1 be the scale of the last common ancestor. Then M ≥ max(j(e),j(e')), dist(core e,core e') ≥ μ_M/2, and |κ_e+D_{j(e)}−κ_{e'}−D_{j(e')}| ≤ 2(M+1)λ_0. For given e and M there are at most 2^{M+2} such e'.

*Proof.* By induction on j and (5.5), the cores of an edge of scale j and of all its descendants lie, in the coordinate of this edge, in [−3g_{j+1},f_j]×[−f_{j−1},f_{j−1}]: the subtree of the right child, which is contained in [−3g_j,f_{j−1}]×[−f_{j−2},f_{j−2}] in the coordinate of the child, is turned by 90° and shifted to L_j; its real parts are in L_j+[−f_{j−2},f_{j−2}] ⊂ [μ_j,f_j], its imaginary parts in [−3g_j,f_{j−1}], and 3g_j ≤ f_{j−1}. Let h be an edge of scale m, in its coordinate, and T, T' the sets consisting of its right (left) child and the descendants of this child. The core of the right child lies on the line x = L_m, −3g_m ≤ y ≤ ℓ_{m−1}; the other cores of T are in y ≥ L_{m−1}−f_{m−3} = μ_{m−1}; T' is in y ≤ 3g_m. (i) If e = h and e' is a descendant but not a child, then M = m and the distance is ≥ μ_{m−1} = 2^{−3/10}μ_m. The case of an ancestor is the same with the roles exchanged. (ii) If h is the last common ancestor, e in T and e' in T', then M = m−1; one of them, say e, is not a child of h, and the distance is ≥ μ_{m−1}−3g_m ≥ μ_{m−1}/2 by (5.1). The estimate for κ: the forks between the trunk and the last common edge cancel; in case (i) at most M forks remain, in case (ii) the fork v(h) (difference 2λ) and at most 2M further ones. Number: one ancestor of scale M, at most 2^{j+1} descendants (then M = j), at most 2^{M+1} edges in the sibling tree. ∎

Let 𝒩_e = {z: dist(z,core e) ≤ 2g_{j+1}+1}, j = j(e). On 𝒩_e∩{Re ζ_e ≥ −1} we have |A_e^0|_♭ ≥ e^{κ_e−6g_{j+1}²} (times |ζ_e/p_n| for the trunk), because g_jx−y² ≥ −g_j−(2g_{j+1}+1)².

**Lemma 5.3 (distant edges).** For j(e) = j ≥ 1 and z ∈ 𝒩_e, the sum of |A_{e'}|_♭(z) over all e' ≠ e not adjacent to e is ≤ e^{−μ_j²/100}e^{κ_e−6g_{j+1}²}.

*Proof.* dist(z,core e') ≥ μ_M/2−2g_{j+1}−1 ≥ μ_M/3 (M ≥ j and (5.1)). By (5.6), the bound for Ê and Lemma 5.2, with j' = j(e'), |A_{e'}|_♭(z) ≤ exp(κ_e+D_j−D_{j'}+2(M+1)λ_0+g_{j'}ℓ_{j'}+2g_{j'}²−μ_M²/45) ≤ exp(κ_e+D_j+(M+1)−μ_M²/45) ≤ exp(κ_e−6g_{j+1}²−μ_M²/90) by (5.1) for M in place of j. Sum over e' (≤ 2^{M+2} for each M ≥ j) and M; as μ_M² ≥ 10⁴(M+1), Σ_{M≥j}2^{M+2}e^{−μ_M²/90} ≤ e^{−μ_j²/100}. ∎

**5.4. Corridors and boxes.** Let e have scale j ≥ 1 and ζ = ζ_e = x+iy. The *box* of e is 𝔅_e = {ζ = p_j+ω/g_j: ω ∈ 𝔅}; ω is called the box coordinate. The *corridor* of a right child e is

𝒞_e = {Y_1/g_{j+1} ≤ x ≤ ℓ_j/2, −1 ≤ y ≤ 2g_{j+1}} ∪ {ℓ_j/2 ≤ x ≤ p_j−X_1/g_j, |y| ≤ 1/g_j},

for a left child it is the mirror image, and for the trunk 𝒞_e = {X_1/g_n ≤ x ≤ p_n−X_1/g_n, |y| ≤ 4/g_n}. For the trunk let also 𝔄 = {|ζ| ≤ 4X_1/g_n}. (In the coordinate of a right child the parent comes from y = +∞ along x = 0; the fork of the parent is at y = 2g_{j+1}.)

**Lemma 5.4 (approximation).** There is an absolute constant C_2 such that for X_1, Y_1 ≥ C_2, G ≥ G_0(X_1,Y_1,X_2,η_0) and μ ≥ μ_0(G) the following holds for all n ≥ 1, all λ ∈ 𝒬 and all e with j = j(e) ≥ 1.
(a) In the 1/(2g_{j+1})-neighbourhood of 𝒞_e, F = A_e^0(1+h) with an analytic function h, |h| ≤ C_2(e^{−g_jx}+e^{−g_j(p_j−x)/2}).
(b) F_{(e)}(ζ) = q_ee^{ζ²/2}(M_{λ_{v(e)}}(ω)+η̂_e(ω)), ζ = p_j+ω/g_j, q_e a constant, |η̂_e| ≤ η_0/2 in the 1-neighbourhood of 𝔅.
(c) For the trunk, F_{(e)}(ζ) = q_0e^{ζ²/2}(ωe^ω+η̂_0(ω)), ω = g_nζ, |η̂_0| ≤ G^{−1} for |ω| ≤ 4X_1+1.
In (b), (c) the potential is U_F = const+log|M_λ+η̂_e|−(Im ω)²/g_j², resp. const+log|ωe^ω+η̂_0|−(Im ω)²/g_n².

*Proof.* The last sentence follows from ½Re ζ²−½|ζ|² = −(Im ζ)². (a) Let e be a right child or the trunk. A point of the neighbourhood satisfies x > 0, u := p_j−x > 0 and (i) x ≤ ℓ_j/2+1, −2 ≤ y ≤ 2g_{j+1}+1/(2g_{j+1}), or (ii) x ≥ ℓ_j/2−1, |y| ≤ 2/g_j (for the trunk |y| ≤ 5/g_n in both cases). In all cases y² ≤ 4g_{j+1}²+3. We estimate the contributions to h; first let e be a right child, p its parent, e_− its sibling. Write g_+ = g_{j+1}.

(1) *Parent.* By Lemma 5.1 for p and (5.5), s = ζ_p−p_{j+1} = 2g_++iζ = t+ix, t = 2g_+−y ∈ [−1/(2g_+),2g_++2], and |A_p^0/A_e^0| = e^{−λ}exp(−3g_+t−g_jx+t²−x²)·(|1+s/p_n| if p is the trunk). The bracket of A_p is ≤ 2e^{x²/2}, because Im ζ_p = x. Since −t(3g_+−t) ≤ 2, |A_p/A_e^0| ≤ Ce^{−g_jx}.

(2) *Sibling.* |A_{e_−}^0/A_e^0| = e^{−2λ}|e^{2ig_js}| = e^{−2λ−2g_jx}. Its bracket at the coordinate −ζ is Φ(3g_+−ζ)−Φ(−ℓ_j−ζ); the second term is ≤ e^{y²/2−ℓ_j²/2} ≤ 1. The first one is ≤ e^{y²/2} ≤ e^{2+2g_+²} ≤ e^{2+g_jx} if x ≥ 3g_+ (g_j = rg_+, 3r ≥ 2). If x ≤ 3g_+, it is ≤ 1+|Φ(ζ−3g_+)| ≤ 1+e^{2+2g_+²−(3g_+−x)²/2} ≤ 1+e^{2+g_jx}, because min_x[(3g_+−x)²/2+0.9g_+x] = 2.295g_+² ≥ 2g_+². So |A_{e_−}/A_e^0| ≤ Ce^{−g_jx}.

(3) *The bracket of e* is 1−Φ(−3g_+−ζ)−Φ(ζ−ℓ_j). |Φ(−3g_+−ζ)| ≤ e^{2+2g_+²−(3g_++x)²/2} ≤ e^{−g_jx}. |Φ(ζ−ℓ_j)| ≤ e^{y²/2−(ℓ_j−x)²/2}, which is ≤ e^{−ℓ_j²/10} in case (i), and ≤ e^{1−g_j²/2−g_ju} ≤ e^{−g_ju} in case (ii), as ℓ_j−x = g_j+u.

(4) *Children of e.* By Lemma 5.1, s = −u+iy, |A_c^0/A_e^0| = e^{±λ}exp(−3g_ju±g_{j−1}y−u²+y²). The coordinate of the child is y+i(2g_j+u) (right), −y−i(2g_j+u) (left), so its bracket b_c is ≤ 2e^{(2g_j+u)²/2} and, using Φ(z)+Φ(−z) = 1, |b_c| ≤ 1+2e^{(2g_j+u)²/2−(3g_j−|y|)²/2} (if |y| ≤ 3g_j; ℓ_{j−1} ≥ 3g_j). In case (i) u ≥ ℓ_j/3, and the first bound gives the exponent ≤ −u²/2−g_ju+Cg_+² ≤ −ℓ_j²/20. In case (ii) g_{j−1}|y|+y² ≤ 3. For u ≥ 1.6g_j the first bound gives ≤ Cexp(2g_j²−g_ju−u²/2) ≤ Ce^{−g_ju/2}, because g_ju/2+u²/2 ≥ 2.08g_j². For 0 < u ≤ 1.6g_j the second one gives ≤ Ce^{−3g_ju}+Cexp(−g_ju−u²/2−2.5g_j²) ≤ Ce^{−g_ju}.

(5) *Other edges.* By Lemma 5.3 and the lower bound for |A_e^0|_♭ their contribution is ≤ e^{−μ_j²/100}.

By (5.1), ℓ_j²/20 and μ_j²/100 are ≥ g_jℓ_j+1 ≥ g_jx+1, so all tiny terms are ≤ e^{−g_jx}. This proves (a) for right children. For the trunk (1), (2) are absent, in (3) |Φ(−3g_{n+1}−ζ)| ≤ e^{1−(3g_n+x)²/2} ≤ e^{−g_nx}, and in (4), (5) we have to divide by |ζ/p_n| ≥ c/(g_nℓ_n) in case (i), ≥ 1/3 in case (ii); this does not change the result.

(b) Let |ω| ≤ R := X_1+X_2+Y_1+2, s = ω/g_j, so |s| ≤ R/g_j ≤ 1 for G large. Take for q_e the coefficient of e^{ζ²/2+g_jζ} in A_e^0 (in the coordinate ζ_e), times e^{g_jp_j}. By Lemma 5.1, A_e^0 and A_{e_±}^0 are q_ee^{ζ²/2} times e^ω and e^{±λ}e^{(4∓ir)ω−ω²/g_j²}, because g_{j−1} = rg_j; for the trunk the first one has the factor 1+s/p_n. The brackets differ from 1 at most by e^{−g_j²/4}, by the estimates in (3), (4) with |u|, |y| ≤ R/g_j. Parent and sibling contribute ≤ Ce^{−g_jx} ≤ Ce^{−g_jℓ_j/2} by (1), (2), the other edges ≤ Ce^{−μ_j²/100}. So |η̂_e| ≤ C(R)G^{−2} ≤ η_0/2. (c) The same with (3), (4) (case (i)) and (5) for |x|, |y| ≤ (4X_1+1)/g_n ≤ 1: |Φ(−3g_{n+1}−ζ)| ≤ e^{1−(3g_n−1)²/2}, and the other terms are ≤ g_nℓ_n·Ce^{−g_nℓ_n−1}. ∎

## 6. The flow along the edges

In this section f is an entire function which has the same description as F in Lemma 5.4, with slightly larger errors: with f_{(e)} in place of F_{(e)},

(6.1) f = A_e^0(1+h), |h| ≤ C_2(e^{−g_jx}+e^{−g_j(p_j−x)/2})+ℓ_n^{−3}, in the 1/(2g_{j+1})-neighbourhood of 𝒞_e;
f_{(e)}(ζ) = q_ee^{ζ²/2}(M_{λ_{v(e)}}(ω)+η̂_e(ω)), |η̂_e| ≤ η_0, in the 1-neighbourhood of 𝔅;
f_{(e)}(ζ) = q_0e^{ζ²/2}(ωe^ω+η̂_0(ω)), |η̂_0| ≤ 2/G, for |ω| ≤ 4X_1+1 (trunk).

This holds for f = F and all λ ∈ 𝒬. U = U_f. The time of an ascending curve is the parameter t in z' = ∇U(z). In a box coordinate, ω' = g_j²∇Ṽ(ω) with Ṽ as in (4.6), g = g_j: the time in a box is g_j^{−2} times the time in Lemma 4.1.

**Lemma 6.1 (corridors).** Let e be an edge of scale j ≥ 1, ζ_e = x+iy.
(a) Let e be a right child. An ascending curve which starts on the line x = Y_1/g_{j+1} with 0 ≤ y ≤ 2g_{j+1}−1/g_{j+1} stays in 𝒞_e until it reaches the line x = p_j−X_1/g_j, i.e. the side Re ω = −X_1 of the box 𝔅_e, at a point with |Im ω| = g_j|y| ≤ λ_0/8. For left children the mirror image holds.
(b) If e is the trunk, the same holds for curves starting on x = X_1/g_n with |y| ≤ 3/g_n.
(c) The time is ≤ ℓ_j/g_j+1.

*Proof.* (a) In 𝒞_e, U = const+g_jx−y²+log|1+h|. By (6.1), if X_1 and Y_1 are large, |h| ≤ 1/2 in the discs of radius 1/(2g_{j+1}) around points of 𝒞_e, so there |log(1+h)| ≤ 2|h|, and by Cauchy's estimate

|∇log|1+h|| ≤ err(x) := Cg_{j+1}(e^{−g_jx}+e^{−g_j(p_j−x)/2}+ℓ_n^{−3}).

So x' = g_j+O(err), y' = −2y+O(err), and err ≤ g_j/10. As long as the curve is in 𝒞_e, dt ≤ 1.2dx/g_j, and, since g_{j+1} ≤ 1.1g_j, g_{j+1} ≤ ℓ_n and ℓ_j ≤ ℓ_n,

(6.2) ∫err dt ≤ (C_3/g_j)(e^{−0.9Y_1}+e^{−X_1/2}+ℓ_n^{−1}) ≤ λ_0/(40g_j);

here X_1, Y_1 are chosen, depending only on C_2, λ_0 (C_3 is absolute). Hence y(t) = y(0)e^{−2t}+O(λ_0/(40g_j)), which lies in [−1,2g_{j+1}]. If x ≥ ℓ_j/2, then t ≥ (ℓ_j/2−1)/(1.1g_j) ≥ ℓ_j/(3g_j), and 2g_{j+1}e^{−2ℓ_j/(3g_j)} ≤ λ_0/(40g_j) by (5.1) (G large). So |y| ≤ λ_0/(20g_j) for x ≥ ℓ_j/2. This proves that the curve stays in 𝒞_e, and (a). (b) Here log|ζ| has to be added to U; ∇log|ζ| = (x,y)/|ζ|². This increases x', and |y|' ≤ −2|y|+|y|/x²+err. As ∫x^{−2}dt ≤ 1.2g_n^{−1}∫_{X_1/g_n}^∞x^{−2}dx ≤ 1.2/X_1 ≤ 0.1, we get |y(t)| ≤ e^{0.1}(|y(0)|e^{−2t}+λ_0/(40g_n)) ≤ 3.5/g_n, and ≤ λ_0/(10g_n) for x ≥ ℓ_n/2. (c) The time is ≤ ∫dx/(g_j−err) ≤ ℓ_j/g_j+2g_j^{−2}∫err dx ≤ ℓ_j/g_j+1. ∎

**Lemma 6.2 (boxes).** Let e be a right child, of scale j, of the edge p, v = v(p). An ascending curve that enters 𝔅_p through Re ω = −X_1 at a height |y| ≤ λ_0/4, y > ỹ_v, leaves it through Im ω = Y_1, and from there on it satisfies the assumption of Lemma 6.1(a) for e. The same holds for y < ỹ_v and the left child.

*Proof.* Lemma 4.1(b) with g = g_{j+1}. The exit point is ω = x'+iY_1, x_s−1/10 ≤ x' ≤ X_2−1, that is ζ_p = p_{j+1}+ω/g_{j+1}, and by (5.5) ζ_e = −i(ζ_p−L_{j+1}) = Y_1/g_{j+1}+i(2g_{j+1}−x'/g_{j+1}). As x_s ≥ 1.32 and X_2 ≤ G², the claim follows. ∎

Here and below s̃_v, b̃_v, ỹ_v are the objects of Lemma 4.1(a) in the box 𝔅_e, v = v(e).

**Lemma 6.3 (near a).** Let G be large. In 𝔄, f has exactly one zero a with |g_nζ_e(a)| ≤ 1/20 (e the trunk); it is simple. For |θ| ≤ 0.9π let γ_θ be the ascending curve that starts at a at the time t = 0 in the direction e^{iθ} (in the coordinate ζ_e of the trunk). It reaches the line Re ω = X_1 (ω = g_nζ_e) inside 𝔄, crosses it transversally in a point with |Im ω| ≤ 3, and this takes a time ≤ C(X_1)/g_n². The crossing point depends continuously on θ. The point ω = 1/10 lies in the basin of a.

*Proof.* The potential in the coordinate ω is Ṽ_0 = log|ωe^ω+η̂_0|−(Im ω)²/g_n²; it is a small perturbation of V_0 = log|ω|+Re ω. For V_0: arg ω+Im ω is constant along gradient curves; the only critical point is −1. For 0 < θ ≤ 0.9π the curve arg ω+Im ω = θ from 0 is ω = ρe^{iα}, ρ = (θ−α)/sin α, 0 < α ≤ θ; so Im ω = θ−α ∈ [0,0.9π), 0.9π < 3. For θ = 0 it is (0,∞), for θ < 0 the mirror image. ∂_xV_0 = 1+x/|ω|² > 0 for x ≥ 0, and Re ω = (θ−α)cot α < 0 only for α > π/2, where |ω| ≤ π; so the line Re ω = X_1 is crossed once, transversally, and |ω| ≤ X_1+3 before. Moreover Re ω > −1 on the curve, because (π−α)|cot α| < 1 for π/2 < α < π. In polar coordinates V_0 = log ρ+ρcos α, and the curves satisfy dα/dρ = −sin α/(1+ρcos α), dt = g_n^{−2}ρdρ/(1+ρcos α); this is smooth up to ρ = 0, and 1+ρcos α = 1+Re ω > 0. So the curves with |θ| ≤ 0.9π, including their beginning, form a compact family, and all statements are stable under small perturbations (the zero of the perturbed function is simple and close to 0, and in polar coordinates around it the equation is a small smooth perturbation of the above one). The segment (0,1/10] is a descending curve of V_0 that ends at 0. ∎

## 7. The choice of the parameters

*Angles.* Let v be a fork, e_1 (the trunk), e_2,…,e_m = e the edges from the trunk to the edge e with v(e) = v, and v_i = v(e_i), so v_m = v; we call m the depth of v; e_i has the scale n−i+1. For i < m let δ_i = +1 if e_{i+1} is the right child of e_i, and −1 otherwise. Put

x_v = 1/2+Σ_{i<m}δ_i2^{−i−1}, θ_v = 0.9π(2x_v−1).

The numbers x_v, v running over the forks, are the numbers k2^{−n}, 0 < k < 2^n, each once; so |θ_v−θ_u| ≥ 1.8π2^{−n} for u ≠ v, and |θ_v| ≤ 0.9π−1.8π2^{−n}. For i < m, θ_v > θ_{v_i} if and only if δ_i = +1.

*Modified paths.* Let λ ∈ 𝒬, F = F_λ. For a fork v of depth m define a number Y_v(λ) as follows. Follow γ_{θ_v} to the box 𝔅_{e_1} (Lemmas 6.3 and 6.1(b)); let y_1 be the height (Im ω) at which it arrives. If m = 1, Y_v = y_1. If m > 1 and δ_1(y_1−ỹ_{v_1}) > 0, follow the curve through the box to its exit point; otherwise pass to the exit point of the right (δ_1 = +1), left (δ_1 = −1) ascending separatrix of s̃_{v_1}. From the exit point follow the ascending curve to the box 𝔅_{e_2} (Lemmas 6.2 and 6.1(a); the exit point of the separatrix is a limit of the exit points in Lemma 6.2 and satisfies the same inequalities); let y_2 be the height of arrival. Continue in the same way at v_2,…,v_{m−1}, and put Y_v = y_m.

**Lemma 7.1.** Y_v and ỹ_v are continuous on 𝒬, |Y_v| ≤ λ_0/8, and ỹ_v ≤ −λ_0/2 if λ_v = λ_0, ỹ_v ≥ λ_0/2 if λ_v = −λ_0.

*Proof.* F_λ depends continuously on λ, locally uniformly in z, so h, η̂_e, η̂_0 depend continuously on λ in the neighbourhoods of the (compact) corridors and boxes. Continuity of ỹ_v and of the (extended) exit points is Lemma 4.1(c), the rest is continuous dependence of solutions on the data, with transversal crossings of the lines. The bounds are Lemma 6.1(a),(b) and Lemma 4.1(a). ∎

**Proposition 7.2.** There is λ* ∈ 𝒬 such that for F = F_{λ*} and every fork v the lower descending separatrix of s̃_v ends at a; it is the curve γ_{θ_v}, traversed downwards. The upper one ends at the zero b̃_v ∈ 𝔅_e.

*Proof.* The functions Y_v−ỹ_v (v ranging over the N forks) are continuous on the cube 𝒬, positive on the face λ_v = λ_0 and negative on the face λ_v = −λ_0. By the theorem of Poincaré–Miranda they have a common zero λ*. Let F = F_{λ*}.

For v as above let I_v be the set of all θ ∈ [−0.9π,0.9π] such that γ_θ passes the boxes 𝔅_{e_1},…,𝔅_{e_{m−1}}, enters 𝔅_{e_i} at a height y with δ_i(y−ỹ_{v_i}) > 0, and so arrives at 𝔅_e; y_v(θ) denotes its height of arrival, t_v(θ) the time of arrival. By Lemmas 6.1–6.3, I_{v_1} = [−0.9π,0.9π] and I_{v_{i+1}} = {θ ∈ I_{v_i}: δ_i(y_{v_i}(θ)−ỹ_{v_i}) > 0}.

*Claim 1: I_v is an interval, and y_v is C¹ with*

(7.1) ½e^{−2t_v(θ)} ≤ y_v'(θ) ≤ 2e^{−2t_v(θ)}.

Let γ_θ(t) be the point of γ_θ at time t and J = det(∂_tγ,∂_θγ). Then ∂_tJ = (div ∇U)J = −2J along the curve. In polar coordinates around a (proof of Lemma 6.3; now in the coordinate ζ_e), ρ²/2 = t(1+O(ρ)), α = θ+O(ρ), ∂_θα = 1+O(ρ), ∂_θρ = O(ρ²); so J → 1 for t → 0, and

(7.2) det(∂_tγ,∂_θγ) = e^{−2t}.

Let e = e_m have the scale j, and let ζ_e = x+iy. The crossing point of γ_θ with x = p_j−X_1/g_j is P(θ) = γ_θ(t_v(θ)), and P' = ∂_θγ+t_v'∂_tγ, so det(∇U(P),P') = e^{−2t_v}. As P' is vertical, U_x(P)·dy/dθ = e^{−2t_v}. In the box coordinate U_x = g_j∂_{Re ω}Ṽ, dy = d(Im ω)/g_j, and ∂_{Re ω}Ṽ ∈ [½,2] at Re ω = −X_1 (Step 3 of the proof of Lemma 4.1). This is (7.1) (the changes of coordinates (5.5) preserve the orientation, so the sign is the same for all edges). So y_v is increasing on every interval contained in I_v; by induction on i all I_{v_i} are intervals.

*Claim 2: for every fork v, θ_v ∈ I_v and y_v(θ_v) = ỹ_v.* Induction on the depth m. For m = 1, Y_v = y_v(θ_v), and this is ỹ_v by the choice of λ*. Let m > 1. By the induction hypothesis y_{v_i}(θ_{v_i}) = ỹ_{v_i} for i < m. We show θ_v ∈ I_{v_i} by induction on i ≤ m. This is true for i = 1. If it is true for some i < m, then, as y_{v_i} is increasing on the interval I_{v_i}, which contains θ_v and θ_{v_i}, the number y_{v_i}(θ_v)−ỹ_{v_i} has the sign of θ_v−θ_{v_i}, which is δ_i; so θ_v ∈ I_{v_{i+1}}. Thus the path in the definition of Y_v is never modified, and y_v(θ_v) = Y_v = ỹ_v.

By Claim 2, γ_{θ_v} enters 𝔅_e at the point where the lower separatrix of s̃_v leaves it, so the two curves coincide. The rest is Lemma 4.1(a). ∎

## 8. The width of the bundles

From now on F = F_{λ*}. Let T = Σ_{j=1}^nℓ_j/g_j; by (5.0) T ≤ C2^{2n/5}, and T ≥ ℓ_n/g_n ≥ 100g_{n+1}²+n.

**Proposition 8.1.** There is a number E with n+4T ≤ E ≤ C2^{2n/5} such that for every fork v (depth m, notation of §7):
(a) if |θ−θ_v| ≤ 2^{−n−1}, then θ ∈ I_v, δ_i(y_{v_i}(θ)−ỹ_{v_i}) ≥ e^{−E} for i < m, and t_v(θ) ≤ E;
(b) if 2^{−n−2} ≤ |θ−θ_v| ≤ 2^{−n−1}, then |y_v(θ)−ỹ_v| ≥ e^{−E}, and y_v(θ)−ỹ_v has the sign of θ−θ_v.

*Proof.* Let Θ_v be the set of all θ ∈ I_v with |θ−θ_{v_i}| ≥ 2^{−n−2} for i < m, and

t_v^* = sup_{Θ_v}t_v(θ), β_v = sup{log(1/|y_v(θ)−ỹ_v|): θ ∈ Θ_v, |θ−θ_v| ≥ 2^{−n−2}}.

Let θ be as in the definition of β_v. All points between θ and θ_v belong to I_v (an interval). θ_{v_i} ∉ I_v for i < m, because y_{v_i}(θ_{v_i}) = ỹ_{v_i}; so θ_{v_i} is not between θ and θ_v, and as |θ_v−θ_{v_i}| ≥ 2^{−n−2}, all points between θ and θ_v belong to Θ_v. By (7.1) |y_v(θ)−ỹ_v| ≥ ½2^{−n−2}e^{−2t_v^*}, i.e.

(8.1) β_v ≤ (n+3)log 2+2t_v^*.

On the other hand, if θ ∈ Θ_v then θ belongs to the set in the definition of β_{v_i} for every i < m. So the time of γ_θ in the box of v_i is ≤ (C_4+β_{v_i}/6)/g_{n−i+1}² by Lemma 4.1(b). With the times in 𝔄 and in the corridors (Lemmas 6.3, 6.1(c)),

(8.2) t_v^* ≤ C/g_n²+Σ_{i≤m}(ℓ_{n−i+1}/g_{n−i+1}+1)+Σ_{i<m}(C_4+β_{v_i}/6)/g_{n−i+1}².

With A_0 = C(n+T), C large, we get β_v ≤ A_0+Σ_{i<m}q_iβ_{v_i}, q_i = 1/(3g_{n−i+1}²). By induction on the depth β_v ≤ A_0Π_{i<m}(1+q_i) ≤ A_0exp(Σ_j1/(3g_j²)) ≤ 2A_0, because Σ_jg_j^{−2} ≤ G^{−2}Σ_j2^{−j/5} ≤ 8G^{−2}. By (8.2) also t_v^* ≤ 2A_0. Put E = 2A_0.

By Claim 2 and (7.1), I_v is the set of θ ∈ [−0.9π,0.9π] with δ_i(θ−θ_{v_i}) > 0 for i < m, and θ_v has the distance ≥ 1.8π2^{−n} from all θ_{v_i} and from ±0.9π. So if |θ−θ_v| ≤ 2^{−n−1}, then θ ∈ I_v and |θ−θ_{v_i}| ≥ 2^{−n−2}, i.e. θ ∈ Θ_v, and (a) follows; (b) follows from the definition of β_v and the monotonicity of y_v. ∎

## 9. Stability, and the proof of Theorem 2

Let E be the number of Proposition 8.1 and E_1 = 4E.

**Proposition 9.1.** Let f be an entire function with

(9.1) |f−F|_♭(z) ≤ e^{−3max(E_1,D_j)} for z ∈ 𝒩_e, for every edge e of scale j ∈ {1,…,n}.

Then f has a zero a' whose basin contains the point with ζ_e = 1/(10g_n), e the trunk, and U_f has N different saddles s_v (one for each fork) such that one descending separatrix of s_v ends at a' and the other one at a zero b_v; the zeros b_v are pairwise different and different from a'. (Here G and μ are sufficiently large absolute constants.)

*Proof.* *1. The description (6.1).* Since E ≥ n+4T and T ≥ ℓ_n/g_n ≥ 100g_{n+1}²+n, we have for μ large

(9.2) n+6g_{n+1}²+3log(g_nℓ_n) ≤ E = E_1/4.

As −κ_e ≤ D_j+λ_0n, in the neighbourhoods of 𝒞_e and 𝔅_e in Lemma 5.4 (they lie in 𝒩_e∩{Re ζ_e ≥ −1}) |f−F|/|A_e^0| ≤ exp(−2E_1−D_j−κ_e+6g_{j+1}²)·(|p_n/ζ_e| for the trunk) ≤ e^{−1.5E_1}; similarly |f_{(e)}−F_{(e)}| ≤ e^{−1.5E_1}|q_0e^{ζ²/2}| for the trunk and |ω| ≤ 4X_1+1. So f satisfies (6.1), and the functions h, η̂_e, η̂_0 for f and for F differ at most by e^{−1.4E_1}. Hence Lemmas 6.1–6.3 apply to f. The objects that belong to f get a prime or an upper index f: a', s̃_v^f, b̃_v^f, ỹ_v^f, γ_θ^f. By Lemma 4.1(c)

(9.3) |ỹ_v^f−ỹ_v| ≤ C_4e^{−1.4E_1} ≤ ½e^{−E}.

The upper separatrix of s̃_v^f ends at b̃_v^f ∈ 𝔅_e. The boxes are pairwise disjoint and disjoint from 𝔄: 𝔅_e lies in the disc of radius 1 around the point ζ_e = p_j of core(e), 𝔄 in the disc of radius 1 around the point ζ = 0 of the trunk, and these points have mutual distances ≥ min(μ/2,p_0) > 2 (Lemma 5.2 for edges that are not adjacent; by (5.5) the points of an edge and of its child have a distance ≥ p_{j−1}, those of siblings 2p_{j−1}; the point ζ = 0 is on the core of the trunk, at distance ≥ p_n from the points of the trunk and of its children). So the b̃_v^f are pairwise different and different from a'. By Lemma 6.3 the point ω = 1/10 is in the basin of a'.

*2. The label of a point.* Let v be a fork of depth m, with the notation of §7, and let Σ_v be the set of all points γ_θ(t), |θ−θ_v| ≤ 2^{−n−1}, 0 < t ≤ t_v(θ), of ascending curves of F; by Proposition 8.1(a) all these curves arrive at 𝔅_e, e = e_m. The map (t,θ) ↦ γ_θ(t) is injective, and by (7.2) its Jacobian determinant is e^{−2t}. So θ and t are C¹ functions on Σ_v; we write θ = ϑ(z), the *label* of z. ∇ϑ is orthogonal to ∂_tγ = ∇U_F, and the component of ∂_θγ orthogonal to ∇U_F has the length e^{−2t}/|∇U_F|. As t ≤ E on Σ_v,

(9.4) ∇ϑ·∇U_F = 0, |∇ϑ| = |∇U_F|e^{2t} ≤ |∇U_F|e^{2E}.

*3. Curves of f.* Let |θ−θ_v| ≤ 3·2^{−n−3}. *Claim:* γ_θ^f passes the boxes 𝔅_{e_1},…,𝔅_{e_{m−1}} on the same sides as γ_{θ_v} and arrives at the side Re ω = −X_1 of 𝔅_e in a point of Σ_v with a label ϑ, |ϑ−θ| ≤ 2^{−n−3}.

In 𝔄, up to |ω| = 1, the curves are described in polar coordinates around the zero by an equation which is smooth up to the zero (proof of Lemma 6.3); so γ_θ^f and γ_θ reach |ω| = 1 in points which differ by ≤ Ce^{−1.4E_1} in the coordinate ω. As |∇ϑ| ≤ Cg_n there (t ≤ C/g_n²), γ_θ^f is in Σ_v at |ω| = 1, with a label that differs from θ by ≤ 2^{−n−5}. From now on let t be the time on γ^f = γ_θ^f. In the parts of 𝔄 with |ω| ≥ 1/2, in the corridors and in the boxes (on curves as in Lemma 4.1(b)) we have |∇U_F| ≤ Cg_{n+1} and, by Cauchy's estimate for log((1+h_f)/(1+h_F)) and log((M_λ+η̂^f)/(M_λ+η̂^F)), |∇U_f−∇U_F| ≤ Cg_{n+1}e^{−1.4E_1}. Hence, as long as γ^f is in Σ_v, by (9.4)

|dϑ(γ^f(t))/dt| = |∇ϑ·(∇U_f−∇U_F)| ≤ Cg_{n+1}²e^{2E−5.6E} ≤ e^{−3E}.

So in a time ≤ 2E the label changes by ≤ 2Ee^{−3E} ≤ 2^{−n−5}; it stays in the interior of [θ_v−2^{−n−1},θ_v+2^{−n−1}], and therefore γ^f, which does not come back to a (U_f increases along it), can leave Σ_v only through the final part {γ_θ(t_v(θ))} of its boundary, which is on the side Re ω = −X_1 of 𝔅_e. Now we follow γ^f along the edges. By Lemmas 6.3 and 6.1(b) for f it arrives at 𝔅_{e_1}, in a time ≤ C/g_n²+ℓ_n/g_n+1. Suppose that it has arrived at 𝔅_{e_i}, i < m, staying in Σ_v. The point of arrival has a label ϑ with |ϑ−θ_v| ≤ 2^{−n−1}; it is the point where γ_ϑ arrives, so its height is y_{v_i}(ϑ), and by Proposition 8.1(a) and (9.3) δ_i(y_{v_i}(ϑ)−ỹ_{v_i}^f) ≥ ½e^{−E}. By Lemma 4.1(b), 6.2 and 6.1(a) for f, γ^f passes 𝔅_{e_i} on the side δ_i in a time ≤ (C_4+(E+1)/6)/g_{n−i+1}² and arrives at 𝔅_{e_{i+1}} after a further time ≤ ℓ_{n−i}/g_{n−i}+1. The total time up to the arrival at 𝔅_e is ≤ C+T+n+8(C_4+E)G^{−2} ≤ 2E. This proves the claim by induction.

*4. Conclusion.* Let y_v^f(θ) be the height at which γ_θ^f arrives at 𝔅_e. By the claim, y_v^f(θ) = y_v(ϑ) with |ϑ−θ| ≤ 2^{−n−3}. For θ = θ_v±3·2^{−n−3} we have 2^{−n−2} ≤ ±(ϑ−θ_v) ≤ 2^{−n−1}, so by Proposition 8.1(b) and (9.3) y_v^f(θ)−ỹ_v^f has the sign ±. y_v^f is continuous between these two points. So there is θ with y_v^f(θ) = ỹ_v^f, and then the lower separatrix of s̃_v^f is the curve γ_θ^f, traversed downwards; it ends at a'. With s_v = s̃_v^f, b_v = b̃_v^f the proposition is proved. ∎

**Proof of Theorem 2.** We take the function F of §8, translated such that the point ζ_e = 1/(10g_n) of the trunk becomes the origin; this changes neither |F|_♭ (up to the translation) nor the norm. (iii) is Proposition 9.1, if the sets are as in (ii).

*(i) The norm.* Let ‖g‖² = π^{−1}∫|g|_♭²dA and k_p(z) = e^{zp̄−|p|²/2}; then |k_p|_♭(z) = e^{−|z−p|²/2} and |⟨k_p,k_q⟩| = e^{−|p−q|²/2}. By (5.2), for an edge e of scale j < n, A_e is an integral ∫c(p)k_p|dp| over the segment I'_e = {ζ_e ∈ [−3g_{j+1}+g_j,ℓ_j+g_j]}, with |c| ≤ (2π)^{−1/2}e^{κ_e}max_{u≤ℓ_j}e^{−u²/2+(u+g_j)²/2} ≤ e^{λ_0n−D_j+g_jℓ_j+g_j²/2} ≤ e^{λ_0n}. Let 𝒮 be the union of these segments. Its length is ≤ Σ_{j<n}2^{n−j}·2L_j ≤ C2^n by (5.0). A disc of radius 1 meets at most three of the segments: if I'_e and I'_{e'} have a distance ≤ 2, then e and e' are adjacent, by Lemma 5.2 and (5.1), and a set of pairwise adjacent edges has at most three elements (an edge and its two children). So sup_p∫_𝒮e^{−|p−q|²/2}|dq| ≤ C, and ‖Σ_{e≠trunk}A_e‖² ≤ ∫∫|c(p)||c(q)|e^{−|p−q|²/2}|dp||dq| ≤ Ce^{2λ_0n}2^n ≤ C2^{1.03n}. For the trunk (5.7) gives ‖A_e‖² ≤ Cℓ_n ≤ C2^n. So ‖F‖² ≤ C2^{1.03n} ≤ CN^{7/5}.

*(ii) The sets.* All 𝒩_e are contained in a square S_0 of side Cf_n ≤ C2^{n/2} (Lemma 5.2, first line of the proof); let ε_0 = e^{−3E_1}. For the scales j ∈ {1,…,n} with D_j > E_1 let S_j be the (compact) union of the 𝒩_e, j(e) = j, and ε_j = e^{−3D_j}. If |f−F|_♭ ≤ ε_j on S_j for these j and for j = 0, then (9.1) holds. S_0 is covered by C(2^n/E_1+1) discs of radius ϱ_0 = (3E_1)^{1/2}. 𝒩_e, e of scale j, is covered by 4L_j/D_j^{1/2}+2 discs of radius ϱ_j = (3D_j)^{1/2}, because D_j^{1/2} ≥ (g_jℓ_j)^{1/2} ≥ 4g_{j+1}+2 by (5.1). So

Σ_jq_jϱ_j⁴ ≤ C(2^nE_1+E_1²)+CΣ_{j=1}^n2^{n−j}(L_jD_j^{3/2}+D_j²).

Here E_1 ≤ C2^{2n/5} by Proposition 8.1, D_j ≤ C2^{3j/5} and L_j ≤ C2^{j/2}, so L_jD_j^{3/2} ≤ C2^{7j/5}, D_j² ≤ C2^{6j/5}, and the sum is ≤ C2^{7n/5}+CΣ_{j≤n}2^{n+2j/5} ≤ C2^{7n/5} ≤ CN^{7/5}. ∎

## 10. Probability: proof of Theorem 1

**Lemma 10.1.** Let compact sets S_j be given (finitely many), S_j covered by q_j discs of radius ϱ_j ≥ 1, and 0 < ε_j < 1, ϱ_j² ≥ log(1/ε_j). Then P{|f|_♭ ≤ ε_j on S_j for all j} ≥ exp(−CΣ_jq_jϱ_j⁴).

*Proof.* Let D(w,ϱ) be one of the discs, ε' the corresponding number. The function f_w(z) = f(z+w)e^{−zw̄−|w|²/2} = Σ_kξ_k^{(w)}z^k/√k! has the law of f, |f|_♭(w+z) = |f_w|_♭(z), and the ξ_k^{(w)} are continuous linear functionals of f, jointly Gaussian for all w and k, for each w independent standard complex Gaussian. Let K = ⌈8eϱ²⌉. If |ξ_k^{(w)}| ≤ ε'/(2(K+1)^{1/2}) for k ≤ K and |ξ_k^{(w)}| ≤ 2^{k/2} for k > K, then |f_w|_♭ ≤ ε' on |z| ≤ ϱ: by the Cauchy–Schwarz inequality the terms k ≤ K give ≤ (ε'/(2(K+1)^{1/2}))(K+1)^{1/2}(Σ|z|^{2k}/k!)^{1/2}e^{−|z|²/2} ≤ ε'/2, and as ϱ^k/√k! ≤ (eϱ²/k)^{k/2} ≤ 8^{−k/2}, the others give ≤ Σ_{k>K}2^{−k} ≤ 2^{−K} ≤ e^{−15ϱ²} ≤ ε'/2. Replace the conditions |ξ| ≤ c by |Re ξ|, |Im ξ| ≤ c/√2. By Šidák's inequality (first for finitely many functionals, then in the limit) the probability that all these conditions hold, for all k and all discs, is at least the product of the single probabilities. For k ≤ K a single one is ≥ cε'²/(K+1) ≥ e^{−Cϱ²}, for k > K it is ≥ 1−2e^{−2^{k−1}}, and the product over k is ≥ e^{−CKϱ²−C} ≥ e^{−C'ϱ⁴}. ∎

**Proof of Theorem 1.** By Fact 2 of the blind sheet the law of N_z does not depend on z; let z = 0. If 2^{n−1} ≤ N ≤ 2^n−1, then P{N_0 ≥ N} ≥ P{N_0 ≥ 2^n−1} and 2^n−1 ≤ 2N; so it is enough to consider N = 2^n−1, n ≥ 1. Let F, S_j, ε_j, q_j, ϱ_j be as in Theorem 2, and ℬ = {g entire: |g|_♭ ≤ ε_j on S_j for all j}; ℬ = −ℬ. If f ∈ F+ℬ, then by Theorem 2(iii) and Fact 1 almost surely 0 ∈ B(a), and B(b_1),…,B(b_N) are N different neighbours of B(a). By the shift inequality (Fact 3) and Lemma 10.1

P{N_0 ≥ N} ≥ P{f ∈ F+ℬ} ≥ e^{−‖F‖²}P(ℬ) ≥ exp(−CN^{7/5}). ∎

## 11. Remarks

1. *Where 7/5 comes from.* For slopes g_j = G2^{αj/2}, 0 ≤ α < 1 (with the ratio r = 2^{−α/2}, and with other vertex models if r is far from 1), the same count gives T ≈ N^{(1−α)/2}, D_n ≈ N^{(1+α)/2}, and the cost N·T+N^{1/2}D_n^{3/2} ≈ N^{(3−α)/2}+N^{(5+3α)/4}. The two exponents are equal for α = 1/5, i.e. g_n ≈ N^{1/10}, and then they are 7/5. Constant slopes would give N^{3/2}, the heuristic exponent mentioned in the project's record on the upper bound (`basin-counts-chains`).

2. *Is 7/5 the right exponent?* Not known, and nothing in this direction is claimed. A heuristic argument in favour: N neighbours and the saddles between them need an area ≥ cN, so most of the N curves from the saddles to a have to cover a distance of order N^{1/2}. A curve of length R along which the slope is g needs the time R/g, and the area contracts by e^{−2R/g}, which has to be compensated by N coincidences; and near a curve of depth gR the function f is prescribed with precision e^{−gR} on a strip of width (gR)^{1/2}. For one curve this count is exact ([NSV], Theorem 1.5). A superlinear lower bound for −log P{N_z ≥ N} would need a proof that the N coincidences are almost independent; I have no such proof.

3. *Why there is no loss in the exponent.* (a) The free space around an edge of scale j only has to be of order D_j^{1/2} ≈ 2^{3j/10}, which is small compared with the length 2^{j/2}; so the tree lives in an area CN. (b) Each passage near a saddle costs additional time ≤ E/(6g_j²), and Σg_j^{−2} < ∞ because the slopes grow geometrically. (c) Stability is measured by labels (9.4), i.e. by the flux, and not by a product of Lipschitz constants.

4. *Saddle connections.* The parameters λ* are such that s_v is joined to a, never to another saddle. By Proposition 9.1 the picture is stable, so nothing has to be assumed about generic properties of F itself.

5. *Difference to N067(b).* For the number M of basins that meet at a local maximum −log P⁰{M ≥ m} is of order m (`maxima-tail-exponential`), because the ascending flow contracts towards the maximum and no precision is needed. For N_z the relevant curves have to be found inside an exponentially thin basin.

## 12. Checks

*By hand.* (a) n = 1: one fork; for λ = 0 the function is real on the real axis, a ≈ 0, the saddle and the zero b_1 are on the axis, N = 1. (b) Lemma 5.1 at s = 0: stem and arms have equal moduli and phase 0; each arm is, up to a factor of modulus 1 and the level, the crest e^{ζ_c²/2+g_{j−1}ζ_c} in its own coordinate ζ_c. (c) (7.2) and the total flux: the flux of ∇U out of a is 2π, twice the area of the basin; the part which is still in the tree at time t is e^{−2t} times the initial one.

*Numerical checks* (`code_A/`, output in `code_A/output.txt`; not part of the proof).
- `vertex.py`: Proposition 3 for r = 0.90, 2^{−1/10}, 0.96, 1: V_yy(x_s) ≈ 16.6; the measured slopes of y(λ) agree with (4.4) (between −4.362 and −3.888, relative difference < 10^{−4}); σ⁺ stays in x > x_s and rises.
- `check_tree.py`: Lemma 5.4 for trees with n = 2, 3, 4, 6, G = 3,…,18 and random parameters: |h| ≤ 1.0·(e^{−g_jx}+e^{−g_j(p_j−x)/2}) on the corridors, and G²·sup|η̂_e| stays bounded (66 to 89 in the normalization of the program). This also confirms the phases in c_j^± and the free space μ_j.
- `check_geometry.py`: Lemma 5.2 by brute force for n = 5, 8, 9: the smallest distance divided by μ_M is 2^{−3/10} = 0.812, and the counts are ≤ 2^{M+2}.
- `tree3.cpp` (32 digits): the tree with n = 2 (3 forks), G = 3, μ = 24, lengths 24.0, 29.5, 60.4, with λ = 0 at the first fork and ±λ' at the two others. Bisection finds λ'* = −3.3·10^{−6} for which the lower separatrix of the saddle at the second-level fork passes the first saddle at a distance 2·10^{−8} and ends at a. The window of such λ' has the width 2.531·10^{−20}. The prediction from (7.1), ∫_0^πe^{−2t(θ)}dθ divided by the rate |dỹ/dλ'|, is 2.535·10^{−20}; ratio 0.998.

## 13. Match with the sheet; what stays open

*Verbatim question* (sheet N066, [NSV], Question 12.4): "Find the order of decay of P{N_z > N} as N → ∞."

*Answered:* partially. New: P{N_z ≥ N} ≥ exp(−CN^{7/5}), which replaces exp(−½N² log N−4N²). With the upper bound Ce^{−cN}: cN−C ≤ −log P{N_z ≥ N} ≤ CN^{7/5}. (P{N_z > N} = P{N_z ≥ N+1}, which changes only the constants.) *Open:* the order itself. Missing is a superlinear lower bound for −log P{N_z ≥ N}, or a construction with a smaller cost.

## 14. Literature and novelty verdict

[NSV] F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935: Question 12.4; nothing is proved there about the tail of N_z. Their §9.2 uses one long crest with a small slope (F = z^k(k!)^{−1/2}exp(zR^{−3/5}−R^{2/5}), k = R²) for the lower bound of the distance to the sink; the balance between depth and contraction is taken from there. Two web searches on December 22, 2026, and the earlier screenings recorded on the sheet (works citing [NSV] and L. D. Abreu's paper on local maxima of spectrograms) found no result on the tail of N_z except the project's own ones; a preprint of December 2026 on the mean of N_z, already recorded on the sheet N065, says explicitly that it does not treat the tail. New as far as I can tell: the branching tree of crests, the vertex model with a zero on the crest, the choice of the parameters by the theorem of Poincaré–Miranda, and the bound. The proof is self-contained except for the facts listed on the blind sheet, the standard theorems on hyperbolic critical points, and the inequalities of Cauchy and Šidák.

## 15. Steps an auditor should attack hardest

1. **Lemma 4.1**, uniformity: λ_0 and C_1 must not depend on Y_1, X_1, because the arrival heights in Lemma 6.1 have to be ≤ λ_0/8, and this fixes X_1, Y_1. This is why (4.5) is needed up to height ∞.
2. **Lemma 5.4(a)**, items (2) and (4): the brackets [Φ−Φ] grow like e^{(Im)²/2} away from their crest; check the regions where the first and the second bound for them are used.
3. **Lemma 5.2 and 5.3**: distance ≥ μ_M/2 with M ≥ the scale of both edges, and μ_M² against D_M.
4. **Proposition 7.2**: the modified paths make Y_v continuous on the whole cube; at λ* no modification occurs (induction on the depth, monotonicity of y_v on I_v).
5. **Proposition 8.1**: the recursion for β_v; here Σg_j^{−2} < ∞ and the separation 2^{−n} of the angles θ_v are used.
6. **Proposition 9.1**, Step 3: the label estimate (9.4), and that γ_θ^f stays in Σ_v.
7. **§9(ii)**: the count of the discs and the arithmetic of the exponents.

## 16. Proposed sheet text (LaTeX)

```latex
\textbf{Partial answer (lower bound improved).} There are absolute constants $C,c>0$ such that, for all $N\ge1$ and $z\in\C$,
\[
\exp\bigl(-CN^{7/5}\bigr)\ \le\ \P\{N_z\ge N\}\ \le\ Ce^{-cN}.
\]
(The lower bound replaces $\exp(-\frac12N^2\log N-4N^2)$.)

\emph{Mechanism of the lower bound.} The gradient curves that end at a zero $a$ come down along a ``crest'', a line along
which $U$ has a constant slope $g$ and across which $U$ is $-(\text{distance})^2$. At the upper end of the crest there is a
zero $b$ on the crest; in front of it lies a saddle joined to $b$ and to $a$, and to the left and to the right of it two new
crests start. Iterating this one gets a binary tree with $N=2^n-1$ forks in a region of area $O(N)$, i.e.\ $N$ neighbours
of $B(a)$. The basin of $a$ is exponentially thin near the far ends of the tree, so every fork has to be placed with a precision
$e^{-T}$, where $T$ is the travel time; that all $N$ forks can be placed simultaneously follows from the theorem of
Poincar\'e--Miranda, with one parameter for each fork. The cost is of order $NT+(gL)^{3/2}L$ with $L=N^{1/2}$, $T=L/g$, and it is
minimal for $g=N^{1/10}$. For a single curve this balance is the one in \cite[Section~9.2]{NSV07}, where it gives the exponent
$8/5$ for the distance to the sink.

\textbf{Open:} the order of decay. No superlinear lower bound for $-\log\P\{N_z\ge N\}$ is known.
```
