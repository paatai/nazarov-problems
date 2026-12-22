Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/neighbour-tail-lower` (problem N066), level 1

Statements file: `blind_statements_A.md`, md5 2995fa9e8d9c4dd9f46fe11bcbbe12d8. Tuesday 22 December 2026, start 04:10 PT, final version 04:58 PT (first complete version 04:49 PT). Of this folder I opened only that file. Programs: `code_blind_A/`.
*Disclosure.* Before this task I had read, for problem N069, the audit records of the planar targets `skeleton-topology-2` and `skeleton-configurations` and a few lines of `catalog/openness/C1_random_zeros.md` (questions on the skeleton; the conjecture E N_z = 8/3). They contain nothing on the tail of N_z. For N069 I had worked with finite sums of coherent states, with saddle connections and with "angles at a cluster"; this experience is used below.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, complete proof from Theorem 2 | Section 2 |
| Theorem 2 | **VALID**, complete proof by an own construction; in (i) even CN instead of CN^{7/5} | Sections 4–9 |
| Proposition 3 | **VALID**, complete elementary proof | Section 3 |

No correction to a statement is needed.

*Route.* F is a finite sum of coherent states placed along a binary tree which is embedded in the plane like an H-tree. Near the tree U_F is, up to small errors, the maximum of paraboloids; the flow −∇U runs along the edges of the tree to its root. At every vertex three coherent states meet as in Proposition 3; there a new saddle joins the stream. Along the edges the stream passes from one coherent state to the next through the gap between two zeros. All phases are found at once by the theorem of Poincaré–Miranda. The lateral instability of the flow is e^{(length)/(speed)}, the height that is lost is (length)·(speed); the speed m^{1/10} in the part of the tree with m leaves above it balances both and gives 7/5 (Section 9).

---

## 1. Notation

For w ∈ ℂ let k_w(z) = e^{zw̄−|w|²/2}. Then |k_w(z)|e^{−|z|²/2} = e^{−|z−w|²/2}, and in the norm ‖F‖² = π^{−1}∫|F|²e^{−|z|²}dA (= Σ|a_k|² for F = Σa_kz^k/√k!) we have |⟨k_w,k_{w'}⟩| = e^{−|w−w'|²/2}.

*Local form.* Let x, v ∈ ℂ, w = x−v. For all ζ

(1.1) k_w(x+ζ) = k_x(x+ζ)·exp(−|v|²/2 + i Im(xw̄) − v̄ζ).

(Indeed (x+ζ)(w̄−x̄)−½|w|²+½|x|² = −v̄ζ−i Im(xv̄)−½|v|².) So if f(x+ζ) = e^{u_0}k_x(x+ζ)G(κζ) with κ > 0, u_0 ∈ ℝ, then U_f(x+ζ) = u_0−½|ζ|²+log|G(κζ)|, and in the variables ω = κζ and with the time multiplied by κ² the curves of −∇U_f are the solutions of

(1.2) dω/dt = κ^{−2}ω − \overline{G'(ω)/G(ω)}.

For G = G_0 fixed and κ = ∞ we get the flow of −∇log|G_0|; along it arg G_0 is constant (*conservation of the phase*). For every f, Δ U_f = −2 off the zeros.

"Descending" means along −∇U. C, c denote positive absolute constants, which may change; constants with an index are fixed.

## 2. Theorem 1 follows from Theorem 2

**Lemma 1.** There is an absolute C_1 such that for all discs D(w_l,ϱ_l), ϱ_l ≥ 1, and ε_l ∈ (0,1) with ϱ_l² ≥ log(1/ε_l), 1 ≤ l ≤ q,

P{|f(z)|e^{−|z|²/2} ≤ ε_l on D(w_l,ϱ_l) for all l} ≥ exp(−C_1 Σϱ_l⁴).

*Proof.* Let f_l(z) = f(z+w_l)e^{−zw̄_l−|w_l|²/2} = Σ_kξ_k^{(l)}z^k/√k!. By Fact 2, for each l the ξ_k^{(l)} are independent standard complex Gaussians; all of them (for all l, k) are jointly Gaussian, and |f_l(z)|e^{−|z|²/2} = |f(z+w_l)|e^{−|z+w_l|²/2}. Fix l, write ϱ, ε, and let m = ⌈100ϱ²⌉, a_k = ε/(2√m) for k < m, a_k = 2^k for k ≥ m. If |ξ_k^{(l)}| ≤ a_k for all k, then for |z| ≤ ϱ

Σ_{k<m}a_k|z|^ke^{−|z|²/2}/√k! ≤ (ε/(2√m))·√m = ε/2 (Cauchy–Schwarz), Σ_{k≥m}2^kϱ^k/√k! ≤ Σ_{k≥m}2^k(eϱ²/k)^{k/2} ≤ Σ_{k≥m}2^k6^{−k} ≤ 2·3^{−100ϱ²} ≤ ε/2,

as √(e/100) < 1/6 and 3^{−100ϱ²} ≤ e^{−ϱ²}e^{−100} ≤ εe^{−100}. The event 𝓔_l = {|Re ξ_k^{(l)}|, |Im ξ_k^{(l)}| ≤ a_k/√2 for all k} has probability at least (cε/√m)^{2m}∏_{k≥m}(1−2e^{−4^k/2})² ≥ exp(−C m(log(1/ε)+log m)) ≥ exp(−C_1ϱ⁴). By Šidák's inequality (for finitely many of the real variables, then a monotone limit) P(∩_l𝓔_l) ≥ ∏_l∏_kP{|Re ξ_k^{(l)}| ≤ a_k/√2}P{|Im ξ_k^{(l)}| ≤ a_k/√2} = ∏_lP(𝓔_l). ∎

*Proof of Theorem 1.* Let n be minimal with N' = 2^n−1 ≥ N; then N' ≤ 2N−1. Take F, S_j, ε_j from Theorem 2 and ℬ = {g entire: |g|e^{−|z|²/2} ≤ ε_j on S_j for all j}, a symmetric Borel set. By (ii) and Lemma 1, P{f ∈ ℬ} ≥ exp(−C_1CN'^{7/5}); by (i) and the shift inequality P{f ∈ F+ℬ} ≥ exp(−(1+C_1)CN'^{7/5}). On this event (iii) gives a zero a with 0 ∈ B(a) and N' different zeros b_k ≠ a, each joined with a by the two descending separatrices of a saddle. By Fact 1, almost surely the B(b_k) are neighbours of B(a); so N_0 ≥ N' ≥ N. By Fact 2 the law of N_z does not depend on z. ∎

## 3. Proposition 3

Let λ = 0. M is real on ℝ, M(x) = e^x(1+2e^{3x}cos rx).

*(a) Zeros on the axis.* If −π/2 ≤ rx ≤ π/2, then M(x) ≥ e^x > 0. If rx < −π/2, then 2e^{3x} ≤ 2e^{−3π/2} < 1, so M > 0. On π/2 < rx < π the function 1+2e^{3x}cos rx has the derivative 2e^{3x}(3cos rx−r sin rx) < 0; it decreases from 1 to 1−2e^{3π/r} < 0. So the first zero x_b is simple and π/2 < rx_b < π.

*(b) Critical points on the axis.* M'(x) = e^xφ(x), φ(x) = 1+2e^{3x}(4cos rx−r sin rx). For rx < −π/2, |2e^{3x}(4cos rx−r sin rx)| ≤ 2√17e^{−3π/2} < 1, so φ > 0. For −π/2 ≤ rx ≤ arctan(4/r) we have 4cos rx−r sin rx ≥ 0, so φ ≥ 1. For arctan(4/r) < rx ≤ π/2, 4cos rx−r sin rx is negative and decreasing, so φ is strictly decreasing, from 1 to 1−2re^{3π/(2r)} < 0. On π/2 ≤ rx < π we have φ'(x) = 2e^{3x}((12−r²)cos rx−7r sin rx) < 0, so φ < 0 there as well. Hence there is exactly one critical point x_s < x_b, arctan(4/r) < rx_s < π/2, V_x = M'/M > 0 on (−∞,x_s) and < 0 on (x_s,x_b).

*(c) Type.* φ(x_s) = 0 means 2re^{3x_s}sin rx_s = 1+8E, E = e^{3x_s}cos rx_s > 0. Since M'' = e^x+2e^{4x}((16−r²)cos rx−8r sin rx), this gives M''(x_s) = −e^{x_s}(7+(32+2r²)E), and M(x_s) = e^{x_s}(1+2E). V is harmonic, so V_yy = −V_xx = −M''/M = (7+(32+2r²)E)/(1+2E) at x_s, a number between 7 and 16+r² ≤ 17. V_xy = 0 by symmetry. So x_s is a nondegenerate saddle.

*(d) The ascending curve.* Write ω = x+iy. Expanding M'M̄ for M = e^ω+e^{(4+ir)ω}+e^{(4−ir)ω} one gets

e^{−5x}|M|²V_y = 2re^{3x}sinh 2ry + cosh ry sin 3y(2r sin rx−6cos rx) + sinh ry cos 3y(6sin rx+2r cos rx),
e^{−2x}|M|²V_x = 1+8e^{6x}cosh 2ry+e^{6x}(8cos 2rx−2r sin 2rx)+e^{3x}S(x,y),
S = cosh ry cos 3y(10cos rx−2r sin rx)+sinh ry sin 3y(10sin rx+2r cos rx).

(Both identities were also checked with random numbers.) Let y > 0, x ≥ x_s. As |sin 3y| ≤ 3y ≤ (3/r)sinh ry and √(36+4r²) ≤ 6.4, the last two terms of the first formula are at most 6.4(3/(2r)+½)sinh 2ry ≤ 14 sinh 2ry in modulus. As x_s ≥ arctan(4/r)/r ≥ 1.32, 2re^{3x} ≥ 1.8·e^{3.96} > 90. So

(3.1) e^{−5x}|M|²V_y ≥ (2re^{3x}−14)sinh 2ry > 0 for x ≥ x_s, y > 0; in particular M ≠ 0 there.

On the line x = x_s the second formula vanishes at y = 0. Using cosh 2ry−1 = 2sinh²ry, |cosh ry cos 3y−1| ≤ ½sinh²ry+(9/2)y² and y ≤ sinh(ry)/r we get |S(x_s,y)−S(x_s,0)| ≤ 10.3(½+4.5/r²+3/r)sinh²ry ≤ 98 sinh²ry, hence

(3.2) e^{−2x_s}|M|²V_x(x_s,y) ≥ (16e^{6x_s}−98e^{3x_s})sinh²ry > 0 for y > 0.

So for ω' = ∇V the set {x ≥ x_s, y ≥ 0} is invariant (on y = 0 the field is tangent). By (3.2) V_xyy(x_s) > 0; the unstable curve of x_s for ω' = ∇V is x = x_s+γy²+…, where invariance gives γ(2V_yy−V_xx) = ½V_xyy, so γ > 0: the curve that leaves x_s into the upper half-plane enters Q = {x > x_s, y > 0} and stays there. By (3.1) y increases. On {x ≥ x_s, y ≥ y_0}, y_0 > 0, V_y ≥ (2re^{3x}−14)sinh(2ry)e^{5x}/(e^x+2e^{4x}cosh ry)² ≥ c tanh(ry_0) and |∇V| = |M'/M| is bounded: |M'| ≤ 11e^{4x+ry} and |M| ≥ 2e^{4x}sinh ry−e^x ≥ c(y_0)e^{4x+ry} outside a bounded part of this set, and on the bounded part M ≠ 0 by (3.1). So the curve exists for all times and y → ∞.

*(e) The parameter λ.* The saddle continues by the implicit function theorem. At λ = 0 the left branch is (−∞,x_s). For small |λ| it reaches a half-plane Re ω ≤ −X_0 near the axis, in which |M_λe^{−ω}−1| ≤ Ce^{3Re ω}; there V_x ≥ ½, |V_y| ≤ Ce^{3Re ω}, so it goes to −∞ and Im ω converges. arg M_λ is constant along it and is asymptotic to Im ω (at λ = 0, 1+2e^{3x}cos rx > 0 on (−∞,x_s], so no multiple of 2π appears). Hence y(λ) = arg M_λ(s(λ)), y(0) = 0. As M'_λ(s(λ)) = 0,

y'(0) = Im(∂_λM/M)(x_s) = Im(−2i e^{3x_s}sin(rx_s)/(1+2E)) = −2e^{3x_s}sin(rx_s)/(1+2E) = −(1+8E)/(r(1+2E)).

Since E > 0, 1 < (1+8E)/(1+2E) < 4. ∎

(Numbers for r = 1: x_s = 1.328074, x_b = 1.575229, E = 12.917, V_yy = 16.63, y'(0) = −3.888.)

**Addition (r = 1; used below).** *The curve W of (d) is asymptotic to the ray y = x/4: 4y−x → 0 along it.* Proof: M has no zero in Q, so arg M has a continuous branch Ψ on Q which vanishes on (x_s,x_b), and Ψ = 0 on W. Write M = e^{(4−i)ω}H, H = 1+e^{2iω}+e^{−(3−i)ω}. On the half-line x = 1.4, y ≥ 0 (1.4 ∈ (x_s,x_b)): Re H ≥ 1−0.95e^{−2y}−e^{−4.2} e^{−y} > 0, and at y = 0, H = e^{ix}(2cos x+e^{−3x}) has the argument x ∈ (0,π/2). So Ψ = 4y−x+Arg H with the principal value on this half-line, and for large y in all of Q. Along W, H → 1. ∎

---

## 4. Cells, crossings, and the local flow

### 4.1 Cells
A *cell* j consists of a centre w_j ∈ ℂ, a unit vector e_j, numbers 0 < σ_j < τ_j, c_j ∈ ℝ and a phase θ_j. It has the function T_j = e^{c_j+iθ_j}k_{w_j}, the paraboloid U_j(z) = U_{T_j}(z) = c_j−½|z−w_j|² and the segment I_j = {w_j+se_j: σ_j ≤ s ≤ τ_j}. The flow of −∇U_j is ż = z−w_j; it runs through I_j from its beginning to its end with the speed s.

We use the *slope* a(z) = −Im((z−w_j)ē_j)/Re((z−w_j)ē_j), which is constant along the flow of −∇U_j.

Our F is a finite sum ΣT_j. If f = T_j(1+𝖤) near I_j, then

(4.1) −∇U_f = z−w_j−\overline{𝖤'/(1+𝖤)}.

### 4.2 Crossings
At a *crossing* x two or three cells meet: x is the end of I_j for the *incoming* cells and the beginning of I_{j'} for the one *outgoing* cell, and the values U_j(x) are equal for the cells at x. The velocities v_j = x−w_j are τ_je_j, respectively σ_{j'}e_{j'}. Let κ be the scale at x and ϕ_j = θ_j+Im(xw̄_j). By (1.1) the sum of the cells at x is e^{u_0}k_x(x+ζ)e^{iϕ_{j'}}G_0(κζ) with G_0(ω) = Σe^{i(ϕ_j−ϕ_{j'})−v̄_jω/κ}, u_0 = U_j(x). There are three types; e is the direction of the outgoing cell and |v_{j'}| = κ:

- **hop**: one incoming cell, v = λκe_1, 2 ≤ λ ≤ 2.1, |arg(e_1/e)| ≤ φ_0; G_0(ω) = e^{−it}e^{−λē_1ω}+e^{−ēω}, t = ϕ_{j'}−ϕ_j;
- **vertex**: two incoming cells, v_1 = κ(4+i)e with the relative phase β, v_2 = κ(4−i)e with the relative phase α; G_0(ω) = M_{α,β}(−ēω), M_{α,β}(ω) = e^ω+e^{iβ+(4−i)ω}+e^{iα+(4+i)ω}. For α = β = 0 this is M of Proposition 3 with r = 1;
- **terminal crossing**: one incoming cell, v = 2κe, relative phase π: G_0(ω) = −e^{−2ēω}+e^{−ēω}.

For a cell j at x put P_j(ω) = −Im(v̄_jω/κ), the phase of its term up to the constant. *Coordinates.* (κ is always the scale of the crossing.) In an incoming cell we use the section Σ_j^- = {Re((z−w_j)ē_j) = τ_j−R/κ} with the coordinate p = τ_j²a; in an outgoing cell Σ_j^+ = {Re((z−w_j)ē_j) = σ_j+R/κ} with p = σ_j²a. There P_j = p(1+O(R/κ²)). R is a large constant, chosen below.

**Lemma 2 (models).** There are absolute φ_0, η_1, R_0, C > 0 such that for all R ≥ R_0 the following is true for the flow of −∇log|G_0| (κ = ∞, P in place of p); δ_R = Ce^{−R/5}.

(H) *Hop, |t| ≤ 1/5.* A curve that starts at P_1 = p, |p| ≤ 1/5, on the incoming section reaches the outgoing section at P = p−t+r(p), |r|+|r'| ≤ δ_R, in time ≤ CR and at a distance ≥ c from all zeros.
(V) *Vertex, |α|,|β| ≤ η_1.* There is a nondegenerate saddle s near the model saddle, with the rates ±μ, |μ−16.6| ≤ 1. One descending separatrix ends at a simple zero b near the model zero x_b. The other one reaches the outgoing section at P = Θ+O(δ_R), Θ = Θ(α,β) = arg M_{α,β}(s). One ascending separatrix reaches the section of cell 1 at P_1 = Θ−β+O(δ_R), the other one the section of cell 2 at P_2 = Θ−α+O(δ_R). Moreover |Θ| ≤ ϑ/2·(|α|+|β|)+C(α²+β²), ϑ = 2E/(1+2E) < 0.97. A curve that enters through cell 1 with P_1 slightly larger than that of the ascending separatrix, or through cell 2 with P_2 slightly smaller, leaves through the outgoing cell.
(T) *Terminal.* Every curve that enters with |P_1| ≤ 1/5 ends at the simple zero ω = 0.

*Proof.* (H) First φ_0 = 0, e = 1. G_0 = e^{−it−λω}(1+e^u), u = (λ−1)ω+it. Let η = Im ω. As long as |Im u| < π, arg(1+e^u) = ϑ'Im u with ϑ' ∈ [0,1], and at the start it is O(e^{−R}). Conservation of the phase: −λη+ϑ'((λ−1)η+t) = p+O(e^{−R}), so |η| ≤ (|p|+|t|)/(λ−ϑ'(λ−1))+O(e^{−R}) ≤ 0.41 and |Im u| ≤ 0.66 along the whole curve. The velocity is λ−(λ−1)\overline{m}, m = 1/(1+e^{−u}), and Re m ∈ (0,1), since Re e^{−u} > 0; so the curve moves to the right with speed ≥ 1, and |1+e^u| ≥ 1. At the exit arg(1+e^u) = Im u+O(e^{−R}), so −η+t = p+O(e^{−R}); this is P = p−t+O(e^{−R}). The same formulas give the derivative. For small angles: inside |ω| ≤ R_0 use continuity; outside one term dominates, |G_0'/G_0+v̄/κ| ≤ Ce^{−|ω|/2}, so the curve continues along the ray of the outgoing cell, and conservation of the phase gives the formula again.
(T) e = 1, G_0 = −e^{−2ω}(1−e^ω). For Re ω < 0 the velocity is 2+\overline{e^ω/(1−e^ω)}, with real part > 3/2. The phase −2η+arg(1−e^ω) is constant, equal to p+O(e^{−R}); as |arg(1−e^ω)| < π/2, |η| < 0.9. On Re ω = 0, 0 < |η| < 1, the phase is −(3/2)η∓π/2, of modulus > π/2. So the curve cannot reach this set, stays in Re ω < 0, |η| < 0.9 and moves to the right: it ends at 0.
(V) For α = β = 0 this is Proposition 3 with its Addition and the symmetry ω ↦ ω̄: Θ = 0, W is the ascending separatrix in cell 1, there arg M = P_1+Arg H with |Arg H| ≤ Ce^{−R/5} at the distance R; left branch: the real axis. For small α, β: in |ω| ≤ R_0 by continuity (implicit function theorem, stable manifold theorem); outside one term dominates, as in (H), and conservation of the phase gives β+P_1+O(δ_R) = Θ, α+P_2+O(δ_R) = Θ, P = Θ+O(δ_R). Since M'(s) = 0, ∂_βΘ = Im(∂_βM/M)(x_s) = Re(e^{(4−i)x_s})/M(x_s) = E/(1+2E), and the same for α. The last statement: near s, log M = const−(μ/2)(ω−s)²+…, so in the upper half-plane arg M > Θ exactly on the left side of the ascending separatrix, in the lower half-plane arg M < Θ on its left side; and arg M = β+P_1+o(1) in cell 1, α+P_2+o(1) in cell 2. ∎

### 4.3 Perturbed flows
Let G be holomorphic in |ω| ≤ 2R with |G−G_0| ≤ κ^{−2} there, and consider (1.2).

**Lemma 3.** For every δ > 0 and R ≥ R_0 there is K(δ,R) such that for κ ≥ K(δ,R) Lemma 2 remains true for (1.2), in the coordinates p, with δ_R replaced by δ_R+δ, and with a zero a of G near ω = 0, whose basin contains ω = 0, in (T). In addition, with constants C_R:

(P) *Passing a saddle.* Let p_1^* be the coordinate of the ascending separatrix on Σ_1^- and p_u that of the descending separatrix on the outgoing section. If p_1^* < p_1 ≤ p_1^*+c_R, the curve from p_1 leaves through the outgoing section at a coordinate p with |p−p_u| ≤ C_R(p_1−p_1^*)^{1−C_R/κ²}. The same for cell 2 and p_2^*−c_R ≤ p_2 < p_2^*.
(D) *Dependence.* If G, G̃ both satisfy the hypothesis and |G−G̃| ≤ η in |ω| ≤ 2R, η ≤ c_R, then the exit coordinates in (H) (same p, same phases) and the numbers p_1^*, p_2^*, p_u differ by at most C_Rη.

*Proof.* On compact sets off the zeros the field in (1.2) tends to −\overline{G_0'/G_0} with all derivatives (Cauchy estimates), uniformly in the parameters, which vary in compact sets. The curves in (H), (V) are crossed transversally by the sections and stay away from the zeros; so everything follows from the smooth dependence of solutions and of invariant manifolds on the field; near a simple zero of G the field times |G|² is smooth with an attracting node. (P): choose C² coordinates near s, with bounds that do not depend on G, in which the separatrices are the axes: ẋ' = x'A, ẏ' = −y'B, A(0) = λ_u, B(0) = λ_s, the expanding and the contracting rate. ΔU_f = −2 means λ_u−λ_s = 2κ^{−2}, and λ_u ≥ 7. In a small box |x'|,|y'| ≤ ρ_0, d log y'/d log x' = −λ_s/λ_u+O(|x'|+|y'|); the integral of the error over the passage is O(ρ_0). So a curve that enters at y' = ρ_0, x' = x_0' leaves at x' = ρ_0 with y' ≤ C(x_0')^{λ_s/λ_u}, and λ_s/λ_u ≥ 1−C/κ². The ways to and from the box are smooth maps. ∎

### 4.4 Transit through a cell
Let j be a cell with κ/q ≤ σ_j ≤ κ, 2κ ≤ τ_j ≤ √17κ, q = 2^{1/10}, and 𝒯_j = {z: σ_j+R/κ ≤ Re((z−w_j)ē_j) ≤ τ_j−R/κ, |a(z)| ≤ κ^{−2}}. For z ∈ 𝒯_j let d(z) be the distance of Re((z−w_j)ē_j) from {σ_j,τ_j}.

**Lemma 4.** Let f = T_j(1+𝖤) in 𝒯_j with |𝖤^{(l)}| ≤ C_2κ^l(e^{−c_2κd(z)}+η), l = 0, 1, 2, and ηκ² ≤ 1. For every δ > 0 there are R(δ), K(δ,R) such that for R ≥ R(δ), κ ≥ K(δ,R), η ≤ κ^{−3}: the curves of −∇U_f that start on Σ_j^+ at p with |p| ≤ 1/100 (|p| ≤ 1/25 if τ_j ≤ 2.1κ) reach Σ_j^- at (τ_j/σ_j)²p+r(p), |r|+|r'| ≤ δ; so |p| ≤ 1/5 there (17/100, respectively (2q)²/25 < 0.19). If f, f̃ are two such functions and |(f−f̃)/T_j| ≤ η̃ in the κ^{−1}-neighbourhood of 𝒯_j, the values r differ by at most Cκ²η̃.

*Proof.* With z = w_j+s(1−ia)e_j and 𝖾 = −ē_j\overline{𝖤'/(1+𝖤)}, (4.1) gives ṡ = s+Re 𝖾, ȧ = −(a Re 𝖾+Im 𝖾)/s, so |da/ds| ≤ C|𝖤'|/κ², and |∂_a(da/ds)| ≤ C(κ|𝖤''|+κ|𝖤'|²+|𝖤'|)/κ². Hence κ²|Δa| ≤ C∫|𝖤'|ds ≤ C(e^{−c_2R}+κ²η), and the integral of the derivative is ≤ C(e^{−c_2R}+κ²η). Since a is conserved up to this error, p changes from σ_j²a to τ_j²a+r. The last statement follows in the same way with Cauchy's estimates. ∎

---

## 5. The tree

### 5.1 Data
Let n ≥ 1, N = 2^n−1. The vertices of the complete binary tree have levels 0 (root) to n−1 (leaves); m_i = 2^{n−1−i} is the number of leaves above a vertex of level i. Put

κ_i = K m_i^{1/10}, g_i = ΓK m_i^{3/10}.

Constants are chosen in this order: η_0; δ; R; the integer m_*; Γ; K. All are absolute. θ_* = arctan(1/4), φ_* = (π/2−θ_*)/m_* ≤ φ_0.

Every vertex v has a direction e_v. Let v be a child of p, level(p) = i, κ = κ_i. *In the frame of p*: p = 0, e_p = −i ("down"). The left child has e_v = 1, the right child e_v = −1, and the right edge is the mirror image of the left one in the line iℝ. The *edge* ε(v) from v to p consists of consecutive cells; the end of one is the beginning of the next one. For the left child their directions and numbers (σ,τ) are

- first cell: direction 1, (κ_{i+1}, 2κ);
- n_v cells with direction 1, (κ, (1+λ')κ), 1 ≤ λ' ≤ 1.05;
- m_*−1 cells with directions e^{−ilφ_*}, 1 ≤ l < m_*, (κ, 2κ);
- last cell: direction e_{in} = e^{−i(π/2−θ_*)} = (4+i)e_p/√17, (κ, √17κ); it ends at p.

So at p the velocities are κ_i(4±i)e_p for the incoming cells and κ_ie_p for the first cell of ε(p): a vertex crossing of scale κ_i. All other crossings on ε(v) are hops of scale κ_i. Let Δ be the vector from the beginning of the first turning cell to p; |Δ| ≤ (m_*+4)κ_i, Re Δ > 0 > Im Δ; Y_i = |Im Δ|.

*Ends.* A leaf v has two incoming *source cells* with velocities κ_{n−1}(4±i)e_v at v, σ = κ_{n−1}, τ = √17κ_{n−1}. After the root v_0 comes one cell of direction e_{v_0}, (κ_0,2κ_0), a terminal crossing x_a, and behind it a *last cell* (κ_0,2κ_0) of the same direction. By a translation x_a = 0.

### 5.2 Lay-out
*Blocks.* To p of level i belongs the rectangle ℛ(p) = {|x| ≤ a_i/2, |y−Y_i| ≤ b_i/2} in the frame of p, with Y_{n−1} := 0, a_{n−1} = b_{n−1} = 10g_{n−1} and for i ≤ n−2

a_i = 2b_{i+1}+g_i, b_i = a_{i+1}+2g_i.

Its *outlet* is (0,Y_i−b_i/2), the middle of the lower side. The block of the left child is placed (turned by 90°) in {−a_i/2 ≤ x ≤ −g_i/2, |y−Y_i| ≤ a_{i+1}/2}, with its outlet at (−g_i/2,Y_i); the right one is the mirror image. This fixes all positions: the straight part of ε(v) has the length b_{i+1}/2−Y_{i+1}+g_i/2−Re Δ =: L (from v to the first turning), and n_v, λ' are chosen such that it is filled exactly (possible as L ≥ 40κ_i). The children's blocks lie in ℛ(p), at a distance ≥ g_i from its upper and lower side; between them is the *corridor* |x| < g_i/2.

*Sizes.* From a_i = 2a_{i+2}+4g_{i+1}+g_i and Σ_l2^lg_{i+2l} = g_iΣ_l2^{l}4^{−3l/10} ≤ Cg_im_i^{1/5} we get

(5.1) a_i, b_i ≤ CΓKm_i^{1/2}, b_i ≥ 2g_i, and ε(v) has length ≤ CΓKm_i^{1/2} and L ≥ g_i/4 ≥ (Γ/4)κ_i,

if Γ ≥ 100(m_*+4) (then |Δ| ≤ g_i/100). The number of cells of ε(v) is ≤ CΓm_i^{2/5}.

*Heights.* We choose the c_j such that −U_v = 10K² at all leaves v and such that the U_j agree at the crossings; this is possible, since the graph of the cells is a tree and the two subtrees at each vertex are mirror images. For z ∈ I_j put h(z) = −U_j(z). h is continuous on the tree and increases in the direction of the flow with the derivative s (the speed), κ/q ≤ s ≤ √17κ. Let h_i be its value at the vertices of level i. By (5.1), h_i ≤ 10K²+CΣ_{l≥i}κ_lΓKm_l^{1/2}, so

(5.2) h_i ≤ C_hΓK²m_i^{3/5}, C_h absolute.

Moreover c_j ≤ 0 for all j: c_j = −h+σ_j²/2 at the beginning of I_j, and h ≥ 10K² at leaves, h_{i+1} ≥ κ_i² for i+1 < n−1 by (5.1); for the source cells c_j = −10K²+17K²/2.

### 5.3 Domination
For z ∈ I_j and a cell i let gap_i(z) = U_j(z)−U_i(z).

**Lemma 5.** Let Γ ≥ Γ(m_*), z ∈ I_j, κ the scale of the edge of j, j not a source cell. (a) If i meets j at a crossing x, then gap_i(z) ≥ 0.4κ|z−x|. (b) For all other i, gap_i(z) ≥ 0.3κ², and gap_i(z) ≥ ¼dist(z,I_i)² if dist(z,I_i) ≥ 300 max(κ,κ(i)), κ(i) the scale of the edge of i.

*Proof.* For y ∈ I_i: U_i(z) = −h(y)−½|z−y|²−(y−w_i)·(z−y), hence with D = |z−y|

(5.3) gap_i(z) ≥ h(y)−h(z)+½D²−√17κ(i)D.

*Step 1: large distances.* Let y be the point of I_i nearest to z and D ≥ 300 max(κ,κ(i)). We show h(z)−h(y) ≤ D²/8; then gap ≥ D²/4 by (5.3). A path whose directions lie in a sector of opening θ < π has length ≤ D/cos(θ/2), D the distance of its ends (project on the bisector).
 – *y downstream of z*, that is, on the way from z to x_a (or in the last cell): h(z) ≤ h(y).
 – *Same edge*, y upstream: opening ≤ π/2−θ_*, length ≤ 1.3D, h(z)−h(y) ≤ 5.4κD ≤ D²/8.
 – *y ∈ ε(u), z ∈ ε(v), v parent of u* (or y in a source cell at the leaf v): in the frame of v the directions lie in a sector of opening ≤ π−θ_*, so the length is ≤ 8.3D and h(z)−h(y) ≤ 34.3κD ≤ D²/8.
 – *Siblings*, z ∈ ε(v), y ∈ ε(v') with the same parent p: let z^* be the mirror image of z in the axis of p. If y is nearer to p than z^* along the edge, then h(y) ≥ h(z). Otherwise h(z)−h(y) = h(z^*)−h(y) ≤ 5.4κ|z^*−y| ≤ 5.4κD, because z^* and y lie on the same side of the axis.
 – *All other pairs* with y not downstream of z. Claim: if z ∈ ε(v), level(v) = i'+1, then D ≥ g_{i'+1}/4. Let p be the parent of v. Up to the outlet of ℛ(v), z runs on the axis of ℛ(v); then it is in the corridor of p with x ≤ 0 and |y-coordinate| ≤ Y_{i'} (frame of p; v the left child). (1) y in the subtree of v, but not on an edge into v: then y lies in a block of a child of v, at a distance ≥ g_{i'+1}/2 from the axis of ℛ(v), respectively in ℛ(v), at a distance ≥ g_{i'}/2−|Δ| from the points of ε(v) that are not on this axis. (2) y in the subtree of the sibling v', not on ε(v'): y ∈ ℛ(v') ⊂ {x ≥ g_{i'}/2}. (3) Otherwise y ∉ int ℛ(p), and dist(z,∂ℛ(p)) ≥ min(b_{i'}/2−2Y_{i'}, b_{i'+1}/2) ≥ g_{i'+1}/2. The claim follows, also for the cell after the root. Now h(z) ≤ h_{i'} ≤ C_hΓK²m_{i'}^{3/5} by (5.2), and D²/8 ≥ Γ²K²m_{i'+1}^{3/5}/128; so h(z) ≤ D²/8 if Γ ≥ 200C_h.
 For pairs of the last kind D ≥ 300 max(κ,κ(i)) is automatic if Γ is large: apply the claim to z, and, if κ(i) > κ, to y (z is not downstream of y, or y is downstream of z and then z is not downstream of y); g ≥ Γκ/2. So from now on D < 300 max(κ,κ(i)), and j, i lie on the same edge, on consecutive edges or on sibling edges. As the straight parts have length ≥ (Γ/4)κ ≥ 10⁴κ, the path between z and I_i (length ≤ 8.3·300·1.1κ) contains at most one of the turning parts.

*Step 2: cells on one path.* Let c_0,…,c_m, m ≥ 1, be consecutive cells on the way downstream, with directions in a sector of opening ≤ π/2. Then

(5.4) (w_{c_m}−w_{c_0})·e_{c_m} ≥ 0.8κ and (w_{c_m}−w_{c_0})·e_{c_0} ≥ 0.8κ (κ the larger one of the scales of c_0, c_m).

Indeed w_{c_{k+1}}−w_{c_k} = τ_ke_k−σ_{k+1}e_{k+1}, so the first product is τ_0(e_0·e_m)−σ_m+Σ_{k=1}^{m−1}(τ_k−σ_k)(e_k·e_m). All scalar products are ≥ 0. For m = 1 it is ≥ 2κcos φ_*−κ (hop), 4κ−κ (vertex) or κ (terminal). For m ≥ 2 the term k = m−1 is ≥ κcos φ_* (hop) or 3κ (vertex), and the term k = m−2 (for m = 2: τ_0(e_0·e_m)) is ≥ 0.85κ; so the sum is ≥ 0.8κ. The second product is τ_0−σ_m(e_m·e_0)+Σ(τ_k−σ_k)(e_k·e_0) ≥ τ_0−σ_m ≥ 2κ'−qκ' ≥ 0.92κ' ≥ 0.85κ with the smaller scale κ' ≥ κ/q.
 Let i be upstream of j on such a path, and move from the end x of I_i downstream to z. On the cell c the derivative of U_c−U_i in the direction e_c is (w_c−w_i)·e_c ≥ 0.8κ/q, and U_c−U_i = 0 at x. So gap_i(z) ≥ 0.7κ·(length of the path from x to z). In the same way for i downstream of j, with (w_i−w_c)·e_c ≥ 0.8κ/q. If i and j do not meet, the path contains a whole cell, of length ≥ κ/q. By Step 1 and the last remark this covers all pairs on one edge or on consecutive edges with D < 300 max: the directions between z and I_i lie in a sector of opening ≤ π/2 (one straight part, one turning part, a vertex, and the straight part behind it).

*Step 3: siblings.* z ∈ ε(v) (left), i ∈ ε(v'), D < 300κ. Let i^* be the mirror cell of i, and let X(z) be the distance from the axis of p. Since |z−w_i|²−|z−w_{i^*}|² = 4X(z)X(w_{i^*}),
 gap_i(z) = gap_{i^*}(z)+2X(z)X(w_{i^*}).
The horizontal component of all directions on ε(v) is ≥ sin θ_* = 1/√17. So X(z) ≥ l(z)/√17, l(z) the length of the way from z to p, and X(w_{i^*}) ≥ √17κ/√17 = κ. By Step 2, gap_{i^*} ≥ 0. So gap_i(z) ≥ 0.48κl(z). If i and j are the two last cells, this is (a), as l(z) = |z−p|. If z is not in the last cell, l(z) ≥ 3.1κ. If z is in the last cell and i^* ≠ j, gap_{i^*}(z) ≥ 0.7κ·(distance of z from the beginning of the last cell), and the sum is ≥ 0.48κ·3.1κ. The source cells at a leaf are treated in the same way. ∎

**Corollary 6.** For K ≥ K(R,m_*,Γ): (a) In 𝒯_j (j not a source cell and not the last cell) Σ_{i≠j}(1+|w_i−w_j|/κ)²|T_i/T_j| ≤ C_2e^{−c_2κd(z)}, C_2, c_2 absolute. (b) At a crossing x, F(x+ζ) = e^{u_0}k_x(x+ζ)e^{iϕ}G(κζ) with |G−G_0| ≤ e^{−κ} for |κζ| ≤ 2R, u_0 = −h(x).

*Proof.* |T_i/T_j| = e^{U_i−U_j}. A point of 𝒯_j has a distance ≤ 5/κ from the axis, which changes U_i−U_j by ≤ 5|w_i−w_j|/κ, that is ≤ 30 for adjacent cells and ≤ gap_i/2 for the others if K is large (|w_i−w_j| ≤ Cκ if dist(z,I_i) < 300 max(κ,κ(i)), otherwise |w_i−w_j| ≤ 1.1dist(z,I_i)). *Counting:* every crossing is the end of at most two cells, and two crossings have a distance ≥ cK (on one edge or on consecutive edges the distance is at least the length of the way divided by 8.3; on sibling edges it is ≥ 1.5κ by the horizontal distances from the axis; otherwise it is ≥ g_{i'+1}/4). So at most C cells have dist(z,I_i) < 300 max(κ,κ(i)), and at most Cr² of the others have dist(z,I_i) ≤ r. Hence the cells of Lemma 5(b) contribute ≤ e^{−0.1κ²}, and d(z) ≤ 1.6κ. (b) in the same way: at x the cells that do not meet x have gap ≥ 0.3κ². ∎

---

## 6. Choice of the phases

A family of relative phases at all crossings determines the θ_j up to a common constant, since the cells form a tree. At the leaves put α = β = 0, at x_a the relative phase π. The free parameters are

t_c ∈ [−6η_0,6η_0] at every hop c, (α_p,β_p) ∈ [−η_0,η_0]² at every vertex p that is not a leaf.

Let 𝒫 be this cube, F_t the function for t ∈ 𝒫. *Constants:* η_0 ≤ min(η_1,1/300) with 4Cη_0 ≤ 1/1000 for the C in Lemma 2(V); δ = η_0/1000; R with δ_R ≤ δ and R ≥ R(δ) in Lemma 4; then m_*, Γ, K as required above and in Lemmas 3 and 4. By Corollary 6 all F_t satisfy the hypotheses of Lemmas 3 and 4 at all crossings and in all cells.

For every parameter we define a continuous function on 𝒫. The numbers d_i ∈ (0,δ) will be fixed in Section 7.

- *Hop c* from the cell j to the cell j'. Start in j: at p = 0 on Σ_j^+ if j begins at a hop; on the descending separatrix of the saddle of v in the outgoing cell if j is the first cell of ε(v). Follow the flow of F_t to Σ_{j'}^+; let p_c be the coordinate there, and G_c(t) = −p_c.
- *Vertex p* of level i, not a leaf, left child v: start at p = 0 on Σ_j^+ of the last cell j of ε(v), follow the flow to Σ_j^-, let p_1 be the coordinate there and G_{p,β}(t) = p_1−p_1^*−d_{i+1}, p_1^* the coordinate of the ascending separatrix of the saddle at p. For the right child, G_{p,α}(t) = p_2−p_2^*+d_{i+1}.

*Signs on the faces.* By Lemmas 2–4: if j begins at a hop, p_c = −t_c+O(3δ). If j is the first cell, the start is at p_u = Θ+O(2δ), |Θ| ≤ (ϑ+0.001)η_0 < 0.98η_0, and (τ/σ)² ≤ (2q)² < 4.6; so p_c = 4.6·0.98η_0·[−1,1]−t_c+O(12δ). Hence G_c > 0 for t_c = 6η_0 and G_c < 0 for t_c = −6η_0. At a vertex p_1 = O(δ), p_1^* = Θ−β+O(2δ), so G_{p,β} = β−Θ+O(4δ): for β = ±η_0 it has the sign of β, because |Θ| < 0.98η_0 and 4δ+d_{i+1} < 0.01η_0. In the same way G_{p,α} = α−Θ+O(4δ).

By the theorem of Poincaré–Miranda (after scaling of the cube) there is t ∈ 𝒫 at which all these functions vanish. **F := F_t for this t.** For this function the curves fit together:

(6.1) *For every vertex v ≠ v_0 of level i+1 with parent p, the descending separatrix γ_v of the saddle s_v in the outgoing direction passes through the points p = 0 of all sections Σ^+ behind the hops of ε(v) and arrives at p in cell 1 (cell 2) at the coordinate p_1^*+d_{i+1} (p_2^*−d_{i+1}).*

(If ε(v) is given, it has at least one hop, so all definitions make sense.)

## 7. Proof of (iii)

*Lipschitz constants.* On ε(v), as long as all coordinates are at most 1/25 in modulus (1/100 at the beginning of the last cell), the difference of the coordinates of two curves of the same function grows by a factor ≤ 5 in a cell with τ ≤ 2.1κ, ≤ 18 in the last cell, and ≤ 1+2δ at a hop; altogether by ≤ 18·6^{H} from the beginning of ε(v) to the entry section at p, where H = H_{i+1} is the number of hops of ε(v), level(v) = i+1.

*The offsets.* Let C_3 be a large absolute constant (depending on R). Put d_i = e^{−D_i},

D_1 = C_3, D_{i+1} = (1+C_3κ_i^{−2})(D_i+2H_i+C_3) for 1 ≤ i ≤ n−2.

Then for C_3 large and K² ≥ 2C_3

(7.1) C_R(2d_{i+1})^{1−C_R/κ_i²}·18·6^{H_i} ≤ d_i/4 for 1 ≤ i ≤ n−2, and C_R(2d_1)^{1−C_R/κ_0²} ≤ η_0.

As Σκ_i^{−2} ≤ CK^{−2} and H_i ≤ CΓm_{i−1}^{2/5}, we have D_i, H_i ≤ C N^{2/5} (C now depends on Γ, K, R, which are absolute).

*The class of f.* For 0 ≤ i ≤ n−2 let S_i be the closed 1-neighbourhood of the union of the edges ε(v), level(v) = i+1, and S_{−1} the closed 1-neighbourhood of the segment from v_0 to x_a. Put

ε_i = η_ie^{−h_i−1}, η_i = κ_i^{−4}exp(−D_{i+1}−2H_{i+1}−C_3) (0 ≤ i ≤ n−2), ε_{−1} = κ_0^{−4}e^{−C_3}e^{−h(x_a)−1}.

Let f satisfy |f−F|e^{−|z|²/2} ≤ ε_i on S_i for −1 ≤ i ≤ n−2. On S_i, near the edge, |T_j|e^{−|z|²/2} ≥ e^{−h_i−C} on the κ^{−1}-neighbourhoods of the 𝒯_j and of the crossings, because h ≤ h_i on ε(v); so f−F is there ≤ Cη_i|T_j|, respectively G_f−G_F = O(η_i) at a crossing. Therefore Lemmas 3 and 4 apply to f with the same phases, and all quantities change by at most C_Rκ_i²η_i. We write a tilde for the objects of f.

*Step 1: the saddles.* At every vertex v, U_f has a saddle s̃_v within C/κ of v, one descending separatrix of which ends at a zero b̃_v of f within C/κ of v. As different vertices have distances ≥ 10κ, the b̃_v are different from each other and from the zero ã near x_a. Let γ̃_v be the other descending separatrix, in the outgoing direction.

*Step 2: one edge.* Let v have level i+1. By (6.1) and (D), and by the Lipschitz constants, γ̃_v passes all sections behind the hops of ε(v) at coordinates of modulus ≤ C_Rκ_i²η_i6^{H+1}, and arrives at p at p̃_1 with |(p̃_1−p̃_1^*)−d_{i+1}| ≤ 20C_Rκ_i²η_i6^{H+2} ≤ d_{i+1}/2 (C_3 large). So its offset from the ascending separatrix of s̃_p is in [½d_{i+1}, (3/2)d_{i+1}], on the correct side; for right children in the same way.

*Step 3: all edges.* Claim: *for every ancestor p of v, of level i, let u be the child of p on the way from v; then γ̃_v arrives at p in the cell of ε(u) with an offset in [¼d_{i+1}, 2d_{i+1}] on the correct side.* For p the parent of v this is Step 2. Let it be true for p of level i ≥ 1. By (P) γ̃_v leaves p in the outgoing cell at a distance ≤ C_R(2d_{i+1})^{1−C_R/κ_i²} from γ̃_p (in the coordinate of the section), and until the entry section at the parent of p this distance grows by at most 18·6^{H_i}; by (7.1) it is then ≤ d_i/4. (During the way the coordinates of γ̃_p itself are ≤ C_Rκ²η6^{H}, or |p_u| ≤ η_0 at the beginning, so all lemmas apply.) As the offset of γ̃_p is in [½d_i,(3/2)d_i], that of γ̃_v is in [¼d_i,2d_i].
 For p = v_0: γ̃_v leaves v_0 at a distance ≤ η_0 from γ̃_{v_0}, so all these curves, and γ̃_{v_0} itself, start in the cell after the root with |p| ≤ 3η_0 ≤ 1/100 and enter the terminal crossing with |p| ≤ 1/5. By (T) they end at the zero ã near x_a = 0, and 0 ∈ B(ã).

So the N saddles s̃_v have one descending separatrix that ends at ã and the other one at b̃_v. This is (iii). For n = 1 there is only the root, which is a leaf, and Step 3 is its last paragraph. ∎

## 8. Proof of (i) and (ii)

*(i)* The centres have mutual distances ≥ cK ≥ 1: for cells on one path with small distance by (5.4), for siblings |w_i−w_{i^*}| ≥ 2κ and Step 3 above, otherwise by the lay-out. So Σ_i|⟨k_{w_i},k_{w_j}⟩| ≤ C, and by Schur's test ‖F‖² ≤ CΣe^{2c_j} ≤ C·(number of cells) ≤ CΣ_i2^{i+1}(m_i^{2/5}+1)+C2^n ≤ CN, since 2^i = m_0/m_i. This is better than required.

*(ii)* log(1/ε_i) = 1+h_i+4log κ_i+D_{i+1}+2H_{i+1}+C_3 ≤ C_4(m_i^{3/5}+N^{2/5}) =: ϱ_i², also for i = −1 with m_{−1} := m_0. We may take C_4 ≥ 4, so ϱ_i ≥ 2. Let i_* be the smallest i ≥ 0 with m_i ≤ N^{2/5} (exists, as m_{n−1} = 1).
 – *i < i_*:* S_i is the 1-neighbourhood of 2^{i+1} paths of length ≤ Cm_i^{1/2}; it is covered by q_i ≤ C2^i(m_i^{1/2}/ϱ_i+1) discs of radius ϱ_i, and ϱ_i ≤ Cm_i^{1/2} because m_i ≥ N^{2/5}. With 2^i ≤ N/m_i:
 q_iϱ_i⁴ ≤ C(N/m_i)m_i^{1/2}(m_i^{9/10}+N^{3/5}) = C(Nm_i^{2/5}+N^{8/5}m_i^{−1/2}). The sum over i < i_* is geometric in both terms, ≤ C(N^{7/5}+N^{8/5}N^{−1/5}) = CN^{7/5}.
 – *i ≥ i_*:* replace these S_i by S_* = ∪_{i≥i_*}S_i with ε_* = min_{i≥i_*}ε_i, ϱ_*² = 2C_4N^{2/5}. (iii) remains true. S_* lies in the 1-neighbourhoods of the 2^{i_*} blocks of level i_*, each of diameter ≤ Cm_{i_*}^{1/2} ≤ CN^{1/5}; so q_* ≤ C2^{i_*} ≤ CN^{3/5} (if i_* ≥ 1, m_{i_*} ≥ ½N^{2/5}), and q_*ϱ_*⁴ ≤ CN^{7/5}.
 – *i = −1:* S_{−1} is covered by C discs of radius ϱ_{−1}, cost ≤ CN^{6/5}. ∎

This proves Theorem 2, and with Section 2 Theorem 1. ∎

## 9. Why 7/5

Let a channel of the tree with m leaves above it have the speed κ(m) = m^x and the length m^{1/2} (N zeros b_k need an area of order N, so the lengths are of order m^{1/2} at best). The height lost is m^{1/2+x}; the lateral instability is e^{T}, T = Σm^{1/2−x} ~ N^{1/2−x}. A channel with height h needs discs of radius (h+T)^{1/2}: the cost of the root channel is N^{1/2}(N^{1/2+x})^{3/2} = N^{5/4+3x/2}, that of the dense part is (area)·T = N^{3/2−x}. Both are equal for x = 1/10 and then N^{7/5}. This is a heuristic optimum for constructions of this kind only.

## 10. Checks

1. *Degenerate cases.* n = 1: one vertex, four cells. The statement is not trivial: b_1,…,b_N have disjoint basins of area π, so the b_k reach distances ≥ c√N from a, while B(a) has area π. The streams are therefore extremely thin; this is where T comes from.
2. *Numerics (evidence only), `code_blind_A/tree.cpp`.* The construction with K = 8, phases found by successive steering, extended precision, all separatrices followed for the complete function F: for N = 3 (30 cells) and N = 7 (64 cells) all N saddles have one descending separatrix that ends at x_a and the other one at a different zero b_k. The Jacobian of the offsets at a vertex with respect to (α,β) is −0.4812, 0.5188; 0.5188, −0.4812; Lemma 2 predicts −(1+E)/(1+2E)+… , that is −0.4814, 0.5186. The amplification per hop is 4.0, as in Lemma 4. For N = 15 the offsets are below the machine precision.
3. *`code_blind_A/prop3.py`:* the identities in 3(d) (error 10^{−15}), the numbers for r = 0.9, 0.95, 1, y'(0) by differences.
4. *`code_blind_A/layout.py`:* the lay-out of Section 5 built literally (Γ = 300, m_* = 16, n = 2 and 4; up to 26000 cells) and Lemma 5 tested for up to 2·10⁸ pairs (sample point of a cell, other cell). Smallest values: 0.485 in (a) (claimed 0.4), 0.99 in (b) (claimed 0.3), 1.98 for the distant cells (claimed 1).
5. *What is used of f.* Only |f−F| on ∪S_j; nothing about generic position. Fact 1 is used only in Section 2.

## 11. The question on the sheet

Question 12.4 asks for the order of decay of P{N_z > N}. Together with the known upper bound Theorem 1 gives exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN}: log(1/P) lies between N and N^{7/5}. Before, the exponent was only known to be between 1 and 2 (up to a logarithm). The order itself remains open. 
*Literature.* A short search after the proofs were on file (04:56 PT, eight arXiv queries: gradient flow, basins, gravitational and stable allocation, number of neighbours, Gaussian entire function) showed only the source, Sodin–Tsirelson and work on allocations for Poisson points; no lower bound for the tail of N_z. This is not a complete search.
