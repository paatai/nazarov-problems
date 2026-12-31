Curated by Paata Ivanisvili

# N027, target a1-weak-type-definability, constructor P: the periodic function P

Started 30 December 2026, 05:12 PT. Task: solve the outer problem, write the functional P(phase), compute it, prove that it is not constant.
Notation: u = 1−a/2Q, v = 1−b/2Q, y = g/Q, κ = 1−1/Q, Λ+log₂Λ = log₂(1/κ), δ = κΛ = 2^{−Λ}, θ = Λ mod 1. Status of each item is given; "proved" = proved by hand here, unchecked.

**Which outer function? (added 10:35 PT)** The outer function of the theorem is h_full (general jumps with level functions, found by S), not the function Φ of Section 1 (jumps with v_- = 0 only); Φ ≤ h_full. Sections 1, 3 and 4 below treat Φ: they give the first, simpler version of the method, and the number 1.268348 of Section 4 is an upper bound for the limit problem with Φ only. **The certificate for h_full is in upper_certificate_P.md (complete proof, program code_P/outT.cpp, lpT.cpp).** Section 2 (limit problem, facts (a)-(e)) holds for every outer function with exact growth; Ψ of Section 1 is a supersolution for h_full too (Lemma E of upper_certificate_E.md).

## 1. The outer function for jumps with v_- = 0 (proved)

Φ is the least function on [0,1]² that is ≥ 0, concave in u and in v, and satisfies
 (J1) Φ(u,v) ≥ ½Φ(u,2v)+uv(1−u) (v ≤ ½), (J2) Φ(u,v) ≥ ½Φ(2u,v)+uv(1−v) (u ≤ ½).
**Explicit supersolutions:** Ψ(u,v) = uv[(1−u)log₂(1/v)+log₂(1/u)] and Ψ(v,u). *Proof.* −v log₂v, u(1−u), −u log₂u are concave; (J1) holds with equality; Ψ(u,v)−½Ψ(2u,v) = uv[u log₂(1/v)+1] ≥ uv(1−v). ∎
So Φ exists (infimum of the class), 0 ≤ Φ ≤ min(Ψ(u,v),Ψ(v,u)), Φ = 0 on the boundary, Φ(u,v) = Φ(v,u).
**Limit.** q_n(u,v) = 2ⁿΦ(u,2^{−n}v)−n u(1−u)v does not decrease in n by (J1), and q_n ≤ uv[(1−u)log₂(1/v)+log₂(1/u)]. So H_u(v) = lim q_n(u,v) exists for all v > 0; it is concave in v,
 H_u(v) = ½H_u(2v)+u(1−u)v, H_u(v) = v[u(1−u)log₂(1/v)+π_u(log₂(1/v))], π_u 1-periodic, −u(1−u) ≤ π_u ≤ u log₂(1/u).
*Numerical:* Φ(u,v) = ½Φ(u,2v)+uv(1−u) exactly for v ≤ u/2, so H_u is given by one octave. For u > u\* = 0.6035: Φ = u(1−u)/2−(v−½)T(u) for ½ ≤ v ≤ u, Φ = v(1−v)/2−(u−½)T(v) for v ≥ u, T(u) = −(u−½)log(2u−1).

## 2. The limit problem and P(θ)

For the phase θ put H^θ_u(η) = 2^θH_u(2^{−θ}η)−θu(1−u)η = η[−u(1−u)log₂η+π_u(θ−log₂η)]; again H(η) = ½H(2η)+u(1−u)η.
Unknown: G_ρ(t), 0 < t ≤ 1, ρ ≥ 0. Put c_ρ(t) = ρ(1−t)+tG_ρ(t), and let f(t,·) be the least concave function on [0,∞) with
 f(t,0) ≥ c_0(t); f(t,η) ≥ ½[f(t,2η)+c_ρ(t)], ρ = t(2η−t²/2), for η > t²/4; liminf_{η→∞}[f(t,η)−H^θ_t(η)]/η ≥ 0. (2.1)
 G_ρ(1) = 0, −∂_tG_ρ(t) = k_ρ(t) := sup_{η>0}[f(t,η)−c_ρ(t)]/η. (2.2)
 **P(θ) = 6 lim_{t→0}G_0(t) = 6∫₀¹k_0(t)dt**, and (formal, the work of the other constructors) T(κ) = Λ+P(θ)+o(1).
**Facts (proved).** (a) *Strategies.* If a node η = η(t) is prescribed, (2.2) with this η is linear and its solution is affine in ρ: G = α(t)+β(t)ρ, −β′ = [−(1−t)−tβ]/η, so β ≤ 0. G_ρ is the supremum over all such schedules; so **G_ρ(t) is convex and nonincreasing in ρ.**
(b) *Comparison.* If (Ĝ,f̂) satisfies (2.1), f̂(t,·) concave, −∂_tĜ_ρ ≥ sup_η[f̂−ĉ_ρ]/η, Ĝ(1) ≥ 0, then G ≤ Ĝ. *Proof.* Let M(t) = sup_ρ(G_ρ−Ĝ_ρ)⁺. By (2.1) f−f̂ ≤ tM(t) (averages of differences of c; at infinity both contain the same H). At the optimal η: −∂_t(G_ρ−Ĝ_ρ) ≤ (t/η)[M−(G_ρ−Ĝ_ρ)], and the optimal η is ≥ t²/4. So M cannot grow when t decreases from 1, and M(1) = 0. ∎
(c) *Finite ρ-grid for upper bounds.* c ↦ sup_η[f−c]/η is convex. So if the inequality for Ĝ holds at ρ_0 = 0 < ρ_1 < … < ρ_K, it holds for the linear interpolation in ρ, and for ρ > ρ_K with Ĝ_ρ := Ĝ_{ρ_K}; there f̂ = H+tĜ_{ρ_K}−t³(1−t)/2 is admissible for large η.
(d) *Polygons.* Since c_ρ is convex in ρ, the jump values are convex in η between the vertices of f(t,2·). So if H is replaced by a concave polygon with vertices in a set N, 2N = N, then all contact points are in N, and (2.1) is needed only at N.
(e) *Phase.* With the nodes η = 2^{θ+j}s, 1 ≤ s < 2, H^θ_t(η)/η = −t(1−t)(j+θ)+ω_t(s), ω_t(s) = lim[Φ(t,2^{−n}s)/(2^{−n}s)−n t(1−t)].
So P(θ) for one θ has certified upper bounds (c), (d) and lower bounds (a) from finite data.

## 3. Certified upper function for the outer problem of Section 1 (only v_- = 0) (design proved, program `code_P/outup2.cpp`; exact check in 128-bit integers passes for R = 32, 64, 128)

Grid in u and in v: 2^{−k}(1−r/(2R)); doubling is a shift by R. Cell c = [u_{c+1},u_c], step D_c, d(u) = (u_c−u)(u−u_{c+1}) ≤ D_c²/4. Below the diagonal
 F(u,v) = B(u,v)+d(u)L_c(v), B bilinear on the cells, L_c(v) = V l(v/V), V = V(c) a node (0.12 ≤ V/u ≤ 0.25), l(x) = 0 for x ≥ 1, 1−x for ½ ≤ x ≤ 1, l(x) = ½l(2x)+x for x ≤ ½; F(v,u) = F(u,v).
The nodes of B satisfy (J1) with the gain u(1−u)+e(u), e = min(u²/4,1/16)/R² ≥ D_c²/4, for v > V/2, and with the exact gain for v ≤ V/2. As u(1−u) = chord+d(u) and l(x)−½l(2x) = x for x ≤ ½ (≥ 0 for x ≥ ½), F satisfies (J1) at all points. **So no error accumulates for v → 0**, and F(u,v)/v−n u(1−u) is given by one octave.
Checked at the nodes: concavity of B in u and v; the kink of B at v = V is ≥ D_c²/4 (V is chosen in a contact zone), this absorbs the only convex kink of L_c; the kink of B in u at u_c is ≥ D_{c−1}L_{c−1}+D_cL_c; (J2) with the slack 2d·L. Near the corner (u,v < 2^{−M}): min with Ψ of Section 1; boundary data Ψ+0.21uv/R² on the corner square. For v → 0 all conditions are inherited from one octave to the next.
Hence Φ ≤ F for max(u,v) ≥ 2^{−M}, and an upper bound for H_u, 2^{−M+3} ≤ u ≤ 1, that is quadratic in u on each cell.

## 4. Certified upper bound for the limit problem; with the datum of Section 3 it gives 1.268348 (program `code_P/lpup.cpp`)

b = 7/4, nodes η_n = b2^j(1+r/R); H, G as in Section 2 without the term −θt(1−t)η (Section 2(e)): P = 6G_0(0+)−log₂b. ρ-grid 0 = ρ_0 < ρ_1 < … < ρ_K, Ĝ linear in ρ between the grid points and constant for ρ ≥ ρ_K.
On a t-cell [t_1,t_0], h = t_0−t_1: H_n(t) = chord+d(t)·(concave in η) from Section 3; F_n = f̂_n−H_n and κ_m = −∂_tĜ_{ρ_m} are linear in t, so Ĝ is quadratic. Conditions for all t in the cell, for the nodes η_n > t_1²/4:
(C1) F_n ≥ ½F_{n+R}+½[tĜ_{ρ(t,η_n)}(t)−t³(1−t)/2]; (H satisfies the doubling relation exactly)
(C2) η ↦ f̂(t,η) concave at the nodes, and the first segment, extended to η = 0, is ≥ c_0(t) = tĜ_0(t);
(C3) ρ_m(1−t)+tĜ_m(t)+κ_m(t)η_n ≥ f̂_n(t) for all m, n.
*They give a supersolution* (Section 2(b)–(d)): f̂ = polygon with the vertices (0,c_0), (η_n,f̂_n); between two nodes and for t²/4 < η < first node the jump values are convex in η, and at η = t²/4 the jump inequality is concavity.
*Check.* Each condition is g(t) ≥ 0 with g smooth up to concave kinks (Ĝ is convex in ρ), so g ≥ min(g(t_0),g(t_1))−(h²/8)max(g″)⁺. The second derivatives are, with S = |∂_ρĜ|, ρ′ = 2η−3t²/2:
(C1) g″ ≤ ½(2κ⁺+2S|ρ′|+t|κ′|+2t|∂_ρκ||ρ′|+3t); (C2) concavity inside the cell follows from the ends, because the correction d(t)·(concave) helps; first segment: g″ ≤ 2κ_0+t|κ_0′|; (C3) g″ = −2κ_m−tκ_m′+2η_n(ℓ−j−M′).
So margins of this size are added at the ends of the cell; they are computed from the values of the step before (times 1.2) and compared a posteriori with the final values. For η ≥ η_max: F = const = tĜ_{ρ_*}−t³(1−t)/2, ρ_* = the budget of the last octave.
*Tail.* For t < τ = 2^{−10} put Ĝ_ρ(t) = Ĝ_0(τ)+∫_t^τ s[3log₂(1/s)+0.9]ds for all ρ (from H ≤ the function of Ψ, Section 1); contribution 1.6·10⁻⁵ to G_0.
*Result* (R = 256, M = 13, M′ = 17, 128 ρ-points per octave): Ĝ_0(τ) = 0.34593463, P(log₂(7/4)) ≤ 1.268348. The same without margins: 1.268317; numerical value 1.268237.
*To do:* a bound for the rounding errors (relative inflation 2·10⁻¹³ is in the program) and an independent check.
