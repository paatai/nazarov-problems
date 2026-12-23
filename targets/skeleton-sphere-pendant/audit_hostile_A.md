Curated by Paata Ivanisvili

# Hostile audit A — target `skeleton-sphere-pendant` (problem N069)

Auditor A, 22 December 2026 (Pacific time), 00:05–01:06. Audited file: `constructor_A.md`, md5 6bef601cbe4a9daa7493ab7825fb6d67; claims as in `MAIN_READY.txt`. No `blind_*` file was opened. Programs: `code_audit_A/` (one or two processes, `nice -n 10`); they are evidence, not proof.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (1) Theorem 1: ∫ρ ≤ π/2 ⟹ \|∫(1/η+η̄)ρ dA\| < 2∫ρ dA | **VALID** |
| (2) Theorems 2, 2′: simply connected, area ≤ 2π, one point sink at a prime end ⟹ no interior critical point | **VALID** |
| Remark and Section 7: false for caps of area > 3π, and for univalent ψ without a bound on the area | **VALID** |
| (3) Theorem 3: N ≥ 2, Morse–Smale ⟹ both sides of every loop saddle contain a point; every vertex has degree ≥ 2 | **VALID** |
| (4) Corollary 4: N = 3, only figure-eight, theta, digon with a loop; no isthmus | **VALID** |
| Section 9 (what remains) and Section 12 (sheet text) | **VALID WITH FIXES** F1–F5 |
| Novelty | new as far as I can tell; nearest works in Section 7 |

No gap was found in a proof. Three supplements by the auditor (Section 5, complete proofs, **a second reader is needed**):
- **S1.** Claim (3) holds for every configuration with nondegenerate critical points, hence *almost surely for every N ≥ 2*; "Morse–Smale" is not needed.
- **S2.** For every N ≥ 4 a vertex of degree *exactly two* occurs with positive probability. So the bound in (3) is sharp for N = 2 and all N ≥ 4, and for N = 3 it is sharp if and only if the third map occurs.
- **S3.** For every N ≥ 13 isthmuses occur with positive probability. So this item of Section 9 is not open for large N.

## 2. Required fixes

- **F1 (Morse–Smale).** For N ≥ 4 it is not known that almost every configuration is Morse–Smale, so Theorem 3 as written gives no almost sure statement for N ≥ 4. Section 9 says this, the sheet text (Section 12) does not. Either say on the sheet that it is open, or use S1.
- **F2 (isthmuses).** Section 9 lists "whether isthmuses occur on the sphere for some N ≥ 4" as open. By S3 they occur for every N ≥ 13. Without S3: for all large N by rescaling the planar Theorem 3(b) of `skeleton-topology-2`. Open is only 4 ≤ N ≤ 12.
- **F3 (credits on the sheet).** The planar version (problem N068, target `skeleton-topology-2`) came first; Theorem 2′ and the topological part of Theorem 3 are its transfer, new are the inequality of Theorem 1 and the area hypothesis. Cite also the unrefereed preprint of Deng, Jiang, Yang and Zou (arXiv:2611.38451, November 2026; see Section 7).
- **F4 (two words in the sheet proof).** "A vertex of degree one would lie in …" must be "of degree at most one". "Let q be the outer function with \|q\|²(1+\|Φ\|²) = 1 on the circle": add "after replacing Φ(η) by Φ(rη), r < 1; the bound is uniform as r → 1" (for a general D there are no boundary values to work with, and the strict inequality needs the uniform bound δ(P_r) ≥ δ(P_{1/2})).
- **F5 (N = 3).** "every skeleton" → "almost surely the skeleton" (or "of a Morse–Smale configuration"); almost every configuration of three points is Morse–Smale by `paper/sphere-skeletons`, Theorem 1.10(b).

## 3. Answers to the points of attack

**3.1. Where "at most half of the sphere" is used; equality.** Only in Lemma 2: P ≤ λ ≤ ½ makes √(1−2P) real, and the bracket 2λ−2√(λ(λ−P)) = 2P/(1+√(1−P/λ)), nonincreasing in λ, is bounded below by its value at λ = ½. Everything else (Lemma 1, (3.4), Theorem 2(i), Steps 1–3 of Theorem 2′) holds for every area; Section 5 only has to verify |Ω| ≤ 2π. Equality λ = ½ is allowed: strictness comes from δ(P) > 0, that is from P > 0, that is from ψ not constant. In the application |Ω| = 2θ/N with the angle θ ∈ (0,2π) at the sink, so |Ω| < 2π even for N = 2.
The number ½ is the limit of the method: for fixed λ the lower bound for 2λ−|M|/π is P²(1/(4λ)−½)+O(P³) as P → 0. It is not the exact threshold of the inequality. Caps violate it only for λ > ¾, but numerically there is a (not univalent) polynomial ψ with λ = 0.70 and |M|/π−2λ = 1.8·10⁻⁵, the same value by quadrature and by Lemma 1 (`ineq_beyond.out`). So the true threshold lies in [½, 0.70]; it is irrelevant for the application and I did not pursue it.

**3.2. Regularity at saddles, corners, cusps.** Ω is a component of S²∖J_s, not a basin. J_s∖{a} = δ_1∪{s}∪δ_2 is the whole unstable manifold of s, so it is C^∞ also at s; no corner arises at the saddle. The only corner is a. There |z|²∇U = z+O(|z|²) is a smooth field with a star node, so distinct gradient curves have distinct directions at a and the angle of Ω lies in (0,2π): neither a cusp nor a slit. Theorem 2′ allows both at a_0 anyway, since only |V| ≤ C(1+|log|x−a_0||) is used. Without the Morse–Smale assumption a region can have right angles at saddles; the proof of S1 uses no boundary regularity at all.

**3.3. Reduction from a pendant edge to (2).** Correct. N ≥ 2 is used exactly once, for the existence of q_*. The component Ω found in Lemma 4 consists of curves coming from m, so it has no point of A. In 5.2 Ω may be either component of S²∖J_s. The ascending separatrix of s that enters Ω cannot leave it, and U increases along it backwards, so it comes from a critical point in Ω. This is the contradiction with Theorem 2′.

**3.4. The list for N = 3.** Re-derived. M ≤ 2N−4 = 2 and S = M+1. M = 1: two loops at one vertex, one plane map (1). M = 2, j edges between the vertices, 3−j loops: j = 3 theta (2); j = 2 digon with a loop (3), the two faces of the digon being equivalent; j = 1: loops at different vertices: dumbbell (4); both loops at one vertex: the pendant edge lies in the face of the figure-eight bounded by both loops (5) or by one (6). Maps (5), (6) have a vertex of degree one, (4) is excluded in `paper/sphere-skeletons` (Theorem 1.10(a)); (1), (2), (3) have no isthmus.

**3.5. The two remaining questions.** *Does the third map occur for N = 3?* Correctly stated, and it is all that remains for N = 3; since degree one is excluded, it is the same as: does degree two occur for N = 3? By S2 degree two does occur for all N ≥ 4, so there is no general obstruction. (Normal form for a further attack: after a rotation a maximum at 0 gives U = log|1+αz²+βz³|−(3/2)log(1+|z|²)+const with 0 ≤ α < 3/2, β ∈ ℂ; the question is whether 0 can have degree two.) *N ≥ 4:* "the classification" is correct but should be made precise: (i) is almost every configuration Morse–Smale; (ii) which maps occur; (iii) do isthmuses occur for 4 ≤ N ≤ 12.

## 4. Line-by-line audit

**Theorem 1.** ¼Δlog(|g_0|²+|g_1|²) = ρ; f = e^H(g_0(r·),g_1(r·)) has ‖f‖ = 1 on 𝕋; (3.2) are the Fourier coefficients 0 and 1. *Lemma 1:* recomputed. Boundary term ¼∫2e^{−iθ}Σ(n+m)⟨f_n,f_m⟩e^{i(n−m)θ}dθ = πΣ(2m+1)⟨f_{m+1},f_m⟩ and 2m+1 → 2m by (3.2); pole term −πβ. *(3.3):* Σn‖f_{n+1}‖² = λ−P. *(3.4):* both bounds for κ are right, (1+|β|)² ≤ 1+2P/(1−P) = (1+P)/(1−P). *Positivity:* (2−4P+P²)²−4(1−P)²(1−2P) = P⁴, both sides nonnegative on [0,½], squaring is allowed. *Monotonicity:* (1−P)³(1+P)−(1−2P) = P³(2−P) > 0. All identities checked by computer algebra (`symbolic_checks.out`). *Limit r → 1:* P_r is nondecreasing because L is subharmonic, P_{1/2} > 0 because ψ is not constant, δ is increasing and P_r ≤ λ_r ≤ ½; M_r → M by dominated convergence. Injectivity is not used; poles of ψ are harmless.

**Theorem 2.** Neumann function, (4.1) also for η ∈ 𝕋, existence, uniqueness (test functions |ζ|^{|n|}e^{−inθ}), independence of Φ: correct. (4.2): 2∂_ζN(0,η) = (1/2π)(1/η+η̄), = s̄_0/π at s_0; correct. Theorem 1 is applied to Φ with M ≠ 2s̄_0∫ρ for every s_0 ∈ 𝕋 at once.

**Theorem 2′.** Step 1: Kellogg–Warschawski for C^{1,α} Jordan domains with nonvanishing continuous derivative (Pommerenke, Theorems 3.5 and 3.6) is quoted correctly; localisation by reflection is correct. Step 2: |Φ(ζ)−a_0| ≥ dist(Φ(ζ),∂D) ≥ c(1−|ζ|)²; the bound for ∫|log|ζ−η||ϱ by the mean value property is correct. Step 3: ||ζ|−1| = t|2cos ϑ+t|/(|ζ|+1) ≥ (t/3)|2cos ϑ+t|; B_j = 0; c = 0 because u is bounded at ∞. Correct.

**Theorem 3, Corollary 4.** See 3.2–3.4. (F1)–(F3), Lemma 3 and Lemma 4 are correct on the compact sphere. Area: (N/2)|Ω_ϵ| = ∫∂_{|z|}U|dz| ≤ 2π+O(ϵ), signs checked.

**Section 7.** Cap: −Δv = 2ρ, ∂_nv = 0, numerator c²(x−1)((c²−1)x−2); critical point −2/(c²−1) ∈ 𝔻 iff c² > 3. The Koebe-type example gives equality. Both correct; lead 10 of the sweep is false as stated there (no area bound) and true for area ≤ 2π.

## 5. Supplements (by the auditor; second reader needed)

Notation of `constructor_A.md`. k = N/2.

### S1. Morse–Smale is not needed
**Let N ≥ 2 and let all critical points of U be nondegenerate** (almost every A: `paper/sphere-skeletons`, Proposition 1.5). **Then (a) of Theorem 3 holds, and (b) from every local maximum come at least two gradient curves that converge to saddles.**

*(a)* The proof in 5.2 uses only that s is nondegenerate, (F1) and (F2): the ascending separatrix that enters Ω comes from some critical point of Ω̄∖{s}, hence of Ω, maximum or saddle.

*(b)* Let at most one such curve come from m. Take Γ, Q, T(q) as in Lemma 4 and let E ⊂ Γ be the set of q for which T(q) converges to a saddle, |E| ≤ 1. As there, all T(q), q ∈ Γ∖E, end at one a ∈ A; the set W of m and all curves coming from m is open, W∩A = ∅; if E = ∅ then W = S²∖{a} and N = 1. So E = {q_*}. W is simply connected (a compact subset of W is carried into the disc Q by the backward flow). Near other points b ∈ A there are no points of W, as their basins are open.
*Flux.* In a chart at a let D_ϵ = {|z| < ϵ}, I_ϵ = W∩∂D_ϵ, S_ϵ = W∩D_ϵ, W_ϵ = W∖S̄_ϵ. For small ϵ each T(q), q ≠ q_*, crosses ∂D_ϵ once and T(q_*) does not meet D_ϵ; so I_ϵ is an open arc, the homeomorphic image of Γ∖{q_*}. For bounded ϕ̃ ∈ C¹(W) with ∫_W|∇ϕ̃|² < ∞
 (G) ∫_{W_ϵ}∇U·∇ϕ̃ = k∫_{W_ϵ}ϕ̃ − ∫_{I_ϵ}ϕ̃ ∂_{|z|}U|dz|.
Indeed, apply the divergence theorem to Q and the tube of the curves T(q), q in a compact subarc Γ′ of Γ∖{q_*}, cut at I_ϵ; on the two lateral curves ∂_nU = 0. Let Γ′ increase to Γ∖{q_*}; ∇U is bounded on W_ϵ, T(q_*) is a null set, the flux through Γ∖Γ′ tends to 0. With ϕ̃ = 1 and ϵ → 0: |W| ≤ 2π/k = 4π/N ≤ 2π.
*In the disc.* Let Φ : 𝔻 → W be conformal, Φ(0) = m, v = U∘Φ. By the length–area principle there are ϵ_j → 0 for which Φ^{−1}(I_{ϵ_j}) has length → 0; it is a crosscut that separates 0 from Φ^{−1}(S_{ϵ_j}), so these decreasing sets shrink to one point s_0 ∈ 𝕋. For ϕ ∈ C¹(𝔻̄) vanishing near s_0, (G) with ϕ̃ = ϕ∘Φ^{−1} gives ∫_𝔻∇v·∇ϕ = k∫_𝔻ϕϱ. The function v_0 of 4.1 for D = W and this s_0 satisfies the same. So u = v−v_0 satisfies ∫∇u·∇ϕ = 0 for these ϕ, and the function extended by u(ζ) = u(1/ζ̄) is weakly harmonic, hence harmonic, in ℂ∪{∞}∖{s_0} (test with χ+χ(1/ζ̄)). ∂W consists of a and arcs of finitely many separatrices with their saddles, so it is a null set, W̄ ≠ S², and we may assume ∞ ∉ W̄. As a ∈ ∂W and |U| ≤ C(1+|log|x−a||) on W, Steps 2 and 3 of 4.3 apply without change: u is constant. So U on W is the solution of Theorem 2 for D = W, |W| ≤ 2π, and has no critical point in W. But m ∈ W. ∎

### S2. Degree exactly two occurs for every N ≥ 4
**For every N ≥ 4 there is a nonempty open set of configurations with a local maximum of degree exactly two; its two saddles are joined to the same two points of A.**

*Example.* B = N(N−2)/8, b = N((N−2)/6)^{1/2}, Y = x+iy, F_η(Y) = 1−(N/2−η)Y²+bY³−BY⁴, η > 0 small. Take the four zeros of F_η and N−4 points at Y = ∞ (separated at the end). Up to a constant U = log|F_η(Y)|−(N/2)log(1+|Y|²), which is even in y.
*(i)* F_η′ = −Y(N−2η−3bY+4BY²), and 9b²−16B(N−2η) = N(N−2)(4η−N/2) < 0. So F_η increases on (−∞,0) and decreases on (0,∞): it has exactly two real zeros x_− < 0 < x_+, both simple, and U_x(x,0)/x < 0 on (x_−,x_+) (value −2N+2η at 0).
*(ii)* Write g = U_x, U_y = y·κ(x,y); g, κ are even in y. By (i), for small r, y_1, η_1 and η ≤ η_1, on the strip Σ = [x_−+r,x_+−r]×[−y_1,y_1] we have g = −(x−ξ(y))ℓ(x,y), ℓ ≥ c_0 > 0, with ξ smooth and even, ξ(0) = 0. Let X = x−ξ(y), K(y) = κ(ξ(y),y), so that κ = K+Xm with |m| ≤ C_m. From the Taylor polynomial −Nx²−ηy²−3bxy²−2By⁴ (weights 2 for x, 1 for y; the coefficient of y⁴ is −B−N(N−2)/8 = −2B) one gets ξ = −3by²/(2N)+…, U(ξ(y),y) = U(0)−ηy²+(−2B+9b²/(4N))y⁴+… = U(0)−ηy²+By⁴+…, hence K(y) = −2η+4By²+O(ηy²+y⁴). So K is increasing on [0,y_1] with one zero y_η, y_η² ≈ η/(2B). In Σ the critical points are 0 and s^± = (ξ(y_η),±y_η). 0 is a nondegenerate maximum, s^± are nondegenerate saddles.
*(iii)* Choose r and X_1 so that the points of Σ with X = X_1 and small |y| lie in a disc around x_+ in which every descending curve ends at x_+, for all η ≤ η_1. The descending flow is Ẋ = X(ℓ+ξ′ym)+ξ′yK, ẏ = −y(K+Xm). Put C = 4C_m/c_0 and 𝒢 = {0 ≤ X ≤ X_1, y_ηe^{−CX} ≤ y ≤ y_ηe^{CX}}. In 𝒢, |K| = O(y_η²X) and ξ′ = O(y), so Ẋ ≥ (c_0/2)X for small η. On the upper curve K ≥ 0, so ẏ ≤ C_myX < CyẊ; on the lower curve K ≤ 0, so ẏ ≥ −C_myX > −CyẊ. So curves in 𝒢 leave it only through X = X_1. The unstable direction at s^+ has slope |dy/dX| ≤ (C/2)y_η, so the branch with X > 0 enters 𝒢; it leaves at X = X_1 with y ≤ y_ηe^{CX_1} → 0 as η → 0, that is, inside this disc. The same for X < 0 and x_−. So both descending separatrices of s^+, and by symmetry of s^−, end at x_+ and x_−.
*(iv)* The four curves with s^±, x_± form a Jordan curve J in Σ∪(two discs). It meets the arc {X = 0, |y| ≤ y_1} only at s^±, transversally, so its interior D contains 0; D lies in Σ∪(two discs), so 0 is the only critical point in D, and D∩A = ∅. A gradient curve from 0 to a saddle stays in D and is the branch of the stable manifold of s^+ or s^− that enters D. Conversely, that branch comes from a critical point of D̄ with a larger value of U, that is from 0. So deg(0) = 2.
*(v)* Everything is stable under small changes of A (nondegenerate critical points, trapping discs, finitely many compact pieces of separatrices), also when the point at ∞ is split into N−4 points. ∎
For N = 3 this mechanism is impossible: F = 1−(3/2)Y²+bY³ has real zeros on both sides of 0 iff b² ≤ ½, and the coefficient of y⁴ is (3/4)(b²−½).

### S3. Isthmuses occur for every N ≥ 13
**For every N ≥ 13 there is a nonempty open set of configurations with a loop saddle.** (Its edge is an isthmus, since K∩J_s = {s} and the two ascending separatrices lie on different sides of J_s.)

*Example.* n = ⌊(N−1)/2⌋ ≥ 6, m = N−1−2n ∈ {0,1}. With Legendre polynomials let p = Σ_{k≤n, k≡n (2)}(2k+1)P_k and h(x) = ∫_0^x(p²+ε)dt, ε > 0. h is an odd polynomial of degree 2n+1, so h(x) = xR(1−2x²) with a real polynomial R of degree n, R > 0 on [−1,1]. The zeros of R lie outside [−1,1]; writing them as (β_j+β_j^{−1})/2, 0 < |β_j| < 1, we get R(cos θ) = const·∏_j|e^{iθ}−β_j|². Let A consist of 1, β_j, 1/β̄_j (j ≤ n) and, if m = 1, of ∞, in the coordinate z = ρζ, where ζ is the stereographic coordinate and ρ² = N/(n+½)−1 > 0. Up to a constant
 U = log|z−1|+Σ_jlog|z−β_j||1−β̄_jz|−(N/2)log(1+|z|²/ρ²).
*(i)* On |z| = 1, z ≠ 1: ∂_{|z|}U = ½+n−N/(1+ρ²) = 0. So the circle C is invariant.
*(ii)* On C, |1−β̄_jz| = |z−β_j| and |z−1| = 2x, x = sin(θ/2), cos θ = 1−2x². So U = log h(sin(θ/2))+const, and h′ > 0: on each open half circle U increases from z = 1 to s = −1. So s is the only critical point on C∖{1} and both open half circles are gradient curves from s to 1.
*(iii)* At s: ∂_θ²U = −h′(1)/(4h(1)), ∂_θ∂_{|z|}U = 0, and Δ_zU = −Λ with Λ = 2Nρ²/(1+ρ²)² = (2n+1)(1−(2n+1)/(2N)). So ∂²_{|z|}U = h′(1)/(4h(1))−Λ. As ε → 0, h′(1)/h(1) → p(1)²/∫_0^1p² = σ := (n+1)(n+2)/2, because p(1) = ∫_0^1p² = Σ(2k+1) = σ. For N = 2n+1: σ/4−Λ = (n²−5n−2)/8 > 0; for N = 2n+2: σ/4−Λ = (n+1)(n−6)/8+1/(4(n+1)) > 0. So for small ε, s is a nondegenerate saddle whose two descending separatrices are the half circles; both end at a = 1.
*(iv)* Stability under small changes of A as in Lemma 5 of `skeleton-topology-2` (this also separates coinciding β_j, if any). ∎
Within this family (R(cos θ) as above) n ≥ 6 is also necessary (linear program; not used). For N ≤ 3 there is no isthmus; 4 ≤ N ≤ 12 is open.

*Consequences for `paper/sphere-skeletons`, Question 10.2:* for every N ≥ 4 the zero graph has two parallel edges on a nonempty open set, for every N ≥ 13 also loops. For N = 4 the example of S2 is numerically Morse–Smale, with vertices of degrees 2 and 6: a seventh type besides the six seen there.

## 6. Independent computations

- `symbolic_checks.py`: the algebra of Lemma 2 and Section 7, exactly.
- `ineq_direct.py`: Theorem 1 by direct quadrature of ρ, without the disc f; 216 random ψ with λ ≤ ½ (60 % with λ = ½), rotated on the sphere, 63 with poles in 𝔻. Largest |M|/(2πλ) = 0.984; 2λ−|M|/π ≥ δ(P) always.
- `ineq_adversarial.py`: Lemma 1 against quadrature: 5·10⁻¹⁵. Maximisation over polynomials of degree 8 at λ = ½: ratio 0.999993, reached with P → 0 (base point near the boundary). So 1 is approached and not attained.
- `caps.py`: the solution of 4.1 by quadrature agrees with the closed form for caps; zeros of the gradient located by winding numbers: none for areas up to 2.974π, one at −2/(c²−1) for 3.024π, 3.2π, 3.6π.
- `skel.c`, `run_skel.sh`: about 96 000 configurations, N = 3, 4, 5, 6, 8, 12, uniform, clustered, near a great circle, near-coincident pairs (Euler relation checked for each). No vertex of degree 0 or 1, no loop saddle; for N = 3 only figure-eight (23 253) and theta (747).
- `degree_two.py`: S2 for N = 4,…,12, η = 0.005–0.05: degree two each time, also after moving all points by 10⁻⁵ (for N = 4 by 10⁻⁴).
- `isthmus.py`: S3 for N = 13,…,40: invariance, monotonicity, ∂²_{|z|}U(s) > 0. Tracing without using the invariance finds the loop saddle for N = 13, 15, 17; a perturbation of size 10⁻⁹ destroys it (strong transversal instability). So the probability in S3 is positive but hopeless in a simulation, as in the plane.
- `fold3.py`, `fold_scan.py`: dedicated scans next to the fold set (a maximum at 0 with α = N/2−η in 1+αz²+βz³+…), with N/2−α ≤ 10⁻³. For N = 4 a pair of saddles with the same two ends in 19 of 400 samples, for N = 5 in 12 of 300, although random samples (also the 3·10⁴ of the paper for N = 4) show none. For N = 3, on a grid of 2040 parameters (all β up to rotation and reflection, 0.05 ≤ |β| ≤ 100, 3/2−α = 10⁻², 10⁻³, 10⁻⁴): none; 3 points not resolved. This is better evidence for Conjecture 10.1 of the paper than random sampling.

## 7. Novelty (own search, 22 December 2026)

Searched: arXiv (36 queries: hot spots, Neumann function or Green's function with boundary pole, narrow escape, critical points of logarithmic potentials on the sphere, stagnation points of vortices, gravitational allocation, spherical area of holomorphic maps, mean field equation), works citing Nazarov–Sodin–Volberg (62) and Holden–Peres–Zhai (13) in a citation index, repository deposits up to 22 December 2026, web. Nothing on Theorems 1–3, S1–S3 or on skeletons for N points beyond what the sheet lists.
Nearest:
1. *This project, N068 (`skeleton-topology-2`)*: the planar versions of Theorems 2′ and 3, and planar examples with isthmuses and with degree two. Must be credited. The inequality of Theorem 1 is not a consequence.
2. *H. Deng, X. Jiang, X. Yang, J. Zou*, arXiv:2611.38451 (28 November 2026, unrefereed; automated assistance disclosed): second Neumann eigenfunctions on a simply connected Lipschitz domain of S² have no interior critical point if the closure lies in an open hemisphere and μ₂ > 2. A different problem. It does not imply Theorem 2: Ω need not lie in a hemisphere, and the limit "large room joined by a thin channel at the sink", which connects the two problems in the plane, has μ₂ → 0. They also lift (1,√2Φ,Φ²)/2 to ℂ³, which is close in spirit to q(1,ψ).
3. *Freitas* (2000): positively curved discs whose second Neumann eigenfunction has an interior maximum; so a restriction for positive curvature is natural. *Bandle; Langford–Laugesen; Provenzano–Savo* (2026): eigenvalue comparison on simply connected spherical domains, first with area ≤ 2π, later without; no statement on critical points.
4. *Dufresnoy, Yamashita*: sharp bound for the spherical derivative at 0 in terms of the area; a different functional. *Grebenkov* (2016): exact formula for the mean exit time through a boundary arc by conformal maps, planar. *Singer, Schuss, Holcman*: narrow escape on the sphere with a cap removed, asymptotics.

**Verdict: Theorems 1, 2, 2′, 3 and Corollary 4 are new as far as I can tell.** They are not trivial: a vertex of degree one is compatible with plane topology and with all area and flux counts, and Theorem 2 fails for large domains, for two sinks and for domains with a hole.

## 8. Match with the source; status; accepted wording

Question 12.6: "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." The claims give a necessary condition for all N and shorten the list for N = 3. This is progress on exactly this question; the status stays **partial**, literature status STILL OPEN.

Accepted text for the sheet. Sentences marked [S1]–[S3] only after a second reader has confirmed the supplements; without them replace the first sentence by "For every Morse–Smale configuration of N ≥ 2 points every vertex of the skeleton has degree at least two (for N ≥ 4 it is open whether almost every configuration is Morse–Smale)" and drop the third paragraph.

```latex
\textbf{No vertex of degree one (every $N\ge2$; third pass).} If all critical points of $V$ are nondegenerate, which holds almost surely, then
at least two trajectories from every local maximum end at saddles; so almost surely every vertex of the skeleton has degree at least two. %[S1]
If both descending separatrices of a saddle end at the same $a_i$, then each of the two domains bounded by them contains another point of the
configuration. For $N=3$ this excludes the two maps with a pendant edge: almost surely the skeleton of three points is the figure-eight, the
theta graph or the digon with a loop, and it has no isthmus. The planar version, for the Gaussian entire function, is on sheet N068.

\emph{Proof in brief.} A vertex of degree at most one would lie in a simply connected domain $D$ without points $a_i$, of area at most
$4\pi/N\le2\pi$, in which $V$ solves $\Delta_SV=-N/2$ with zero normal derivative and one point sink on the boundary. Let
$\Phi:\mathbb D\to D$ be conformal, $\Phi(0)=x_0$, with the sink at $\Phi(s_0)$, and $\rho=|\Phi'|^2/(1+|\Phi|^2)^2$. Then $\nabla V(x_0)=0$
if and only if $\int_{\mathbb D}(\eta^{-1}+\bar\eta)\rho\,dA=2\bar s_0\int_{\mathbb D}\rho\,dA$. This is impossible: replace $\Phi(\eta)$ by
$\Phi(r\eta)$, $r<1$, let $q$ be the outer function with $|q|^2(1+|\Phi|^2)=1$ on the circle and $q\cdot(1,\Phi)=\sum f_n\eta^n$, so that
$\sum\|f_n\|^2=1$ and $\sum\langle f_{n+1},f_n\rangle=0$. With $\lambda=\sum n\|f_n\|^2=\frac1\pi\int\rho\,dA\le\frac12$, $P=1-\|f_0\|^2$ and
$\beta=\langle f_1,f_0\rangle/\|f_0\|^2$,
\[
\frac1\pi\int_{\mathbb D}\Bigl(\frac1\eta+\bar\eta\Bigr)\rho\,dA=2\sum_{n\ge1}n\langle f_{n+1},f_n\rangle-\beta ,
\]
and by the Cauchy--Schwarz inequality the modulus of the right-hand side is at most
$2\lambda-\bigl(2-\sqrt{1-2P}-\sqrt{(1+P)/(1-P)}\bigr)$, where the bracket is positive and increases with $P$, hence stays away from $0$ as
$r\to1$. For domains of area larger than $3\pi$ the statement is false (spherical caps).

\textbf{Degree two and isthmuses occur.} For every $N\ge4$, with positive probability the skeleton has a vertex of degree exactly two; its two
edges separate the same two basins. (Take the zeros of $1-(\frac N2-\eta)Y^2+N\sqrt{\frac{N-2}6}\,Y^3-\frac{N(N-2)}8Y^4$ with small $\eta>0$ and
$N-4$ points near $\infty$; the vertex is $Y=0$.) %[S2]
For every $N\ge13$, with positive probability the skeleton has an isthmus. (There are explicit configurations for which a
circle through exactly one $a_i$ consists of $a_i$, a saddle and its two descending separatrices.) %[S3]

\noindent\emph{Still open:} for $N=3$, whether the digon with a loop occurs (equivalently, whether degree two occurs; random samples show only
the figure-eight and the theta graph); for $N\ge4$, whether almost every configuration is Morse--Smale, and the classification, including
isthmuses for $4\le N\le12$.
```

Wording to avoid: "for almost every configuration" without S1 when N ≥ 4; "isthmuses are open for N ≥ 4"; "area at most half of the sphere is necessary" (only "some bound is necessary").

## 9. Sentences in `paper/sphere-skeletons/main.tex` that become outdated (md5 1b3e96fe8ac357b976d45b2a1213bb2e; not changed)

- 118–122 (Theorem 1.4(e)), 127 (last sentence), 493: true, but without object: there are no vertices of degree one.
- 213 (caption), 234, 236, 240, 252 ("it remains to exclude maps (3), (5) and (6)"), 1030, 1072, 1165: only map (3) remains.
- 1013, 1022–1026 (Lemma, case x_1 = x_2), 1101 and 1113 (Proposition on the walls, part (c): "theta or map (5)"), 1118, 1121 ("leaves map (5) open"): the case x_1 = x_2 never occurs, on Π_60 the type is theta.
- 252 (third question), 1148 ("the zero graph was always simple"), 1173–1177 (Question 10.2 and the remarks on |𝒯_4| ≤ 6): by S2 and S3 the zero graph is not simple on nonempty open sets for every N ≥ 4.
- `problems/N069-…/problem.tex`, 40–43 and 142–145: "one of five explicit maps", "whether only the figure-eight and the theta occur" (now: one of three).

## 10. Files

`code_audit_A/`: `symbolic_checks.py/.out`, `ineq_direct.py/.out`, `ineq_adversarial.py/.out`, `ineq_beyond.py/.out`, `caps.py/.out`, `skel.c`, `run_skel.sh`, `skel.out`, `fold3.py/.out`, `fold_scan.py/.out`, `degree_two.py/.out`, `isthmus.py/.out`.
