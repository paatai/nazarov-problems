Curated by Paata Ivanisvili

# Blind reconstruction A — target `skeleton-sphere-three` (problem N069, three points)

Level 1, blind. December 22, 2026, started 01:00 PT. Files read in the repository: only `blind_statements_A.md` (md5 7605fd364c68458003086bc96182fa49), besides the rules. FIRST VERSION; the final version is announced in the last line of the file.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1 (ends of the descending separatrices) | **VALID** | Complete proof, Sections 1–4. It is true for every single nondegenerate saddle; nothing has to be assumed on the other critical points (Theorem 1′). |
| Theorem 2 (figure-eight and theta graph, nothing else) | **VALID** | Section 5. The normal form of the paper is not needed. |
| Lemma (one-way lines) | **VALID** | Section 6. It is not needed for my proof of Theorem 1. |

*Route in two lines.* Put the saddle s at ∞. Then U = log|w³−3f²w+d| − (3/2)log(1+|w|²) with f² > ½. The two principal axes of the saddle and two level lines of arg(w³−3f²w+d) through ±f are crossed by the flow in one direction only; they enclose the two descending separatrices in two regions, each of which contains one point of A and no saddle.

## 1. Coordinates with the saddle at infinity

Let s be a critical point of U. Project stereographically from s: s = ∞, −s = 0, a_j ↦ w_j ∈ ℂ. Then
 |x−y| = 2|w−v|/((1+|w|²)(1+|v|²))^{1/2}, |s−y| = 2/(1+|v|²)^{1/2}, U = log|P(w)| − (3/2)log(1+|w|²) + const, P(w) = Π(w−w_j).
So a_j is the closer to s, the larger |w_j| is. Rotations about s and reflections of S² that fix s act as w ↦ e^{iβ}w and as reflections in lines through 0. In the chart z = 1/w, with e_1 = Σw_j and S_2 = Σw_j²,
 U = const − Re(e_1z) + O(|z|²), and if e_1 = 0: U = const − ½Re(S_2z²) − (3/2)|z|² + O(|z|³). (1.1)
Hence s is critical iff **Σw_j = 0**; s is a nondegenerate saddle iff |S_2| > 3, a nondegenerate maximum iff |S_2| < 3. Rotate so that S_2 = 6g, g ≥ 0, and put f = g^{1/2}. Then
 **P(w) = w³ − 3gw + d, d = d_1+id_2 = −w_1w_2w_3; for a nondegenerate saddle g > ½.** (1.2)
The reflections w ↦ w̄ and w ↦ −w̄ keep g and replace d by d̄ and −d̄. Q_1,…,Q_4 denote the open quadrants of ℂ.

**Lemma 1.** (a) If |s−a_i| = |s−a_j|, i ≠ j, then there is a reflection ρ of S² with ρ(s) = s, ρ(a_i) = a_j, ρ(a_k) = a_k; so |a_i−a_k| = |a_j−a_k|. (b) If g > 0, the numbers |w_j| are different and A∪{s} is not contained in a great circle, then d_1d_2 ≠ 0.
*Proof.* (a) |w_i| = |w_j|. The line {Re(w·conj(w_i−w_j)) = 0} contains 0; it contains w_k = −(w_i+w_j), because Re((w_i+w_j)conj(w_i−w_j)) = |w_i|²−|w_j|² = 0. The reflection in it interchanges w_i and w_j. (b) If d_2 = 0, the zero set of P is invariant under w ↦ w̄. As the |w_j| are different, every zero is fixed, so all w_j are real, and A∪{s} lies in a great circle. If d_1 = 0, then P(−w̄) = −conj P(w), and in the same way all w_j lie on iℝ; then S_2 ≤ 0, a contradiction. ∎

So if the three mutual distances are different and A is not contained in a great circle, then for every critical point s the distances |s−a_j| are different (first claim of Theorem 1), and for a nondegenerate saddle we may assume, after a reflection,
 **g > ½, d_1 < 0, d_2 < 0.** (1.3)

**Lemma 2.** Let g > 0, d_1 < 0, d_2 < 0. Then P has one zero in each of Q_1, Q_2, Q_3. If these zeros are called w_1, w_2, w_3 in this order, then |w_1| > |w_2| > |w_3|.
*Proof.* As Σw_j = 0, w_j = Aε^j+Bε^{−j}, ε = e^{2πi/3}, j = 0,1,2 (finite Fourier transform). Then P(w) = w³−3ABw−(A³+B³), so AB = g > 0: A = αe^{iθ}, B = βe^{−iθ}, α,β > 0. An interchange of two points interchanges A and B; so let α ≥ β; α = β is impossible, since then all w_j and d are real. Now d_1 = −(α³+β³)cos3θ, d_2 = −(α³−β³)sin3θ. So cos3θ, sin3θ > 0, and after a cyclic renumbering 0 < θ < π/6. With θ_j = θ+2πj/3,
 w_j = (α+β)cosθ_j + i(α−β)sinθ_j, |w_j|² = α²+β²+2g cos2θ_j.
θ_0 ∈ (0,π/6), θ_1 ∈ (2π/3,5π/6), θ_2 ∈ (4π/3,3π/2) give the quadrants, and cos2θ_0 > ½ > cos2θ_1 > −½ > cos2θ_2. ∎

From now on a_1, a_2, a_3 are numbered as in Lemma 2: a_1 is the point nearest to s, then a_2, then a_3.

## 2. The field

In the plane the field is, up to a positive factor,
 X(w) = −conj(P′(w)/P(w)) + 3w/(1+|w|²). (2.1)

**The two axes.** Let (1.3) hold. For real x, P′(x) = 3(x²−g) is real and Im P(x) = d_2; for real y, P′(iy) = −3(y²+g) is real and Re P(iy) = d_1. The second term of (2.1) is real on ℝ and imaginary on iℝ. Therefore
 (2.2) Im X(x) = −3d_2(x²−g)/|P(x)|²: on ℝ the flow crosses upwards for |x| > f and downwards for |x| < f;
 (2.3) Re X(iy) = 3d_1(y²+g)/|P(iy)|² < 0: **the imaginary axis is crossed from right to left everywhere.**

**Critical points.** P′/P − 3w̄/(1+|w|²) = 3N(w)/(P(w)(1+|w|²)) with N(w) = w²−g+2g|w|²−dw̄. So the critical points in ℂ are the zeros of N, i.e. the solutions of
 (2.4) (2g+1)x²+(2g−1)y²−d_1x−d_2y = g, 2xy = d_2x−d_1y.
As X = −conj(3N/(P(1+|w|²))), at a critical point det Hess U = det DX is a negative multiple of det DN.

**Lemma 3.** Let (1.3) hold. The closed upper half-plane contains exactly one critical point c_1; c_1 ∈ Q_1, and c_1 is a nondegenerate local maximum.
*Proof.* The second equation is y(2x−|d_1|) = −|d_2|x. If y = 0, then x = 0, against the first equation. If y > 0, then x ≤ 0 and x ≥ ½|d_1| are impossible by the signs; so 0 < x < ½|d_1| and y = |d_2|x/(|d_1|−2x), an increasing function of x with values from 0 to ∞. Along this arc the left side (2g+1)x²+(2g−1)y²+|d_1|x+|d_2|y of the first equation increases strictly from 0 to ∞. So there is exactly one solution. There ∂_xRe N = 2(2g+1)x+|d_1| > 0, ∂_yRe N = 2(2g−1)y+|d_2| > 0, ∂_xIm N = 2y+|d_2| > 0, ∂_yIm N = 2x−|d_1| < 0. So det DN < 0 and det Hess U > 0; as ΔU < 0, c_1 is a nondegenerate maximum. ∎

**Lemma 4 (argument of P).** Along the flow (d/dt)arg P = 3Im(wP′/P)/(1+|w|²). If F ∈ {f,−f}, λ ≥ 1 and P(w) = λP(F), then Im(wP′(w)/P(w)) = (6g/λ)Im((w−F)/P(F)).
*Proof.* (d/dt)log P = P′X/P = −|P′/P|²+3wP′/(P(1+|w|²)). Next wP′ = 3P+6gw−3d, and P(±f) = d∓2f³ gives 2gF−d = −P(F), so 6gw−3d = 6g(w−F)−3P(F). Divide by P(w) = λP(F). ∎

**Lemma 5 (start of the separatrices).** Let (1.3) hold. The descending separatrices of s are two curves σ_+, σ_−; near s, arg w → 0 on σ_+, arg w → π on σ_−, and **Im w > 0 on both.**
*Proof.* In z = 1/w = ξ+iη, U = log|1−3gz²+dz³|−(3/2)log(1+|z|²)+const, so −∇U = 6gz̄+3z−3d̄z̄²+O(|z|³), i.e.
 ξ̇ = (6g+3)ξ+O(|z|²), η̇ = −(6g−3)η+3d_2(ξ²−η²)+6d_1ξη+O(|z|³).
The unstable manifold is an analytic curve η = cξ²+O(ξ³), and comparison of the coefficients of ξ² in η̇ = 2cξξ̇ gives c = d_2/(6g+1) < 0. So η < 0 and η/ξ → 0 on both branches, and Im w = −η/|z|² > 0. ∎

## 3. The separatrix σ_+ ends at a_1

Let p = P(f) = d−2f³; p ∈ Q_3. Put ω = arg p ∈ (−π,−π/2). We have P(w)−p = (w−f)²(w+2f). The ray {λp : λ > 1} contains no critical value of P (the other critical value d+2f³ has the same imaginary part as p). So its preimage consists of three disjoint analytic arcs, each mapped homeomorphically onto the ray; two of them start at f, one at −2f, and all go to ∞, with arg w → (ω+2πk)/3. Let Γ be the union of f and the two arcs that start at f.

(i) Γ∩ℝ = {f}: on ℝ, Im P = d_2 = Im p, so λ = 1. (ii) Γ∩iℝ = ∅: on iℝ, |Re P| = |d_1| < |d_1|+2f³ = |Re p|, so λ < 1. (iii) Near f, 3f(w−f)² ≈ (λ−1)p, so the two arcs start in the directions ±e^{iω/2}, ω/2 ∈ (−π/2,−π/4). By (i), (ii) one arc, Γ⁻, starts in the direction e^{iω/2} and lies in Q_4; the other, Γ⁺, starts in the direction −e^{iω/2} and lies in Q_1. (iv) The limits of arg w are ω/3 ∈ (−π/3,−π/6) on Γ⁻ and (ω+2π)/3 ∈ (π/3,π/2) on Γ⁺; the other values of (ω+2πk)/3 do not belong to these quadrants.

Γ∪{∞} is a Jordan curve. Let Ω be the component of ℂ∖Γ that does not contain iℝ. By (ii) Ω ⊂ {Re w > 0}, by (i) and (iii) Ω∩ℝ = (f,∞), and by (iv) Ω contains the points with |arg w| ≤ π/7 and |w| large.

**Lemma 6.** X points into Ω at every point of Γ.
*Proof.* At f: X(f) = 3f/(1+g) > 0, the tangent of Γ is not real, and Ω lies on the side of (f,∞). On Γ^±∖{f} put ζ = w−f. By Lemma 4 (d/dt)arg P has the sign of Im(ζ/p). Suppose Im(ζ/p) = 0, ζ = tp, t ∈ ℝ∖{0}. Then ζ²(ζ+3f) = (λ−1)p gives p(tp+3f) = (λ−1)/t² > 0. With p = p_1+ip_2, p_1,p_2 < 0, the imaginary part gives t = −3f/(2p_1), and then the real part is t(p_1²−p_2²)+3fp_1 = 3f|p|²/(2p_1) < 0, a contradiction. So Im(ζ/p) has a constant sign on Γ⁺ and on Γ⁻; near f, ζ ≈ ∓ρe^{iω/2} on Γ^±, and the sign is that of ∓sin(−ω/2): negative on Γ⁺ and positive on Γ⁻. P is conformal along Γ^±∖{f} and maps the arcs, oriented from f to ∞, to the ray oriented outwards; so arg P > ω on the left side of the arcs. Ω lies to the left of Γ⁻ and to the right of Γ⁺, since the direction 1 is obtained from e^{iω/2} by a rotation through −ω/2 ∈ (0,π/2) and from −e^{iω/2} by a rotation through −(π+ω/2) ∈ (−π,0). So on both arcs X points into Ω. ∎

**Proposition 7.** σ_+ ends at a_1.
*Proof.* Let Ω⁺ = Ω∩{Im w > 0}; its boundary in ℂ lies in Γ⁺∪[f,∞). By Lemma 5 and (iv), σ_+ lies in Ω⁺ near s. It cannot leave Ω⁺: not through Γ⁺∖{f} by Lemma 6; not through (f,∞) by (2.2); not through f, because by Lemma 6 a trajectory that arrives at f was outside Ω just before. So σ_+ ⊂ Ω⁺. As U decreases along σ_+, it converges to a point of A or to a critical point in the closure of Ω⁺ in S² (critical points are isolated, being the zeros of (2.4), and s). By Lemma 3 the only critical points there are s and c_1. It is not s, because U < U(s) on σ_+, and not c_1, because c_1 is a nondegenerate maximum. So σ_+ ends at a point w_j with Re w_j ≥ 0, Im w_j ≥ 0; by Lemma 2 it is w_1. ∎

## 4. The separatrix σ_− ends at a_2

Let q = P(−f) = d+2f³ = q_1+iq_2; q_2 = d_2 < 0. Put ω′ = arg q ∈ (−π,0), φ = (ω′+π)/2 ∈ (0,π/2). Now P(w)−q = (w+f)²(w−2f), and as in Section 3 two arcs of {P = λq, λ > 1} start at −f, with −3f(w+f)² ≈ (λ−1)q, i.e. in the directions ±e^{iφ}. Let Δ be the arc that starts in the direction e^{iφ}.

(i) Δ lies in the open upper half-plane, since Im P = d_2 on ℝ would give λ = 1. (ii) Δ meets iℝ at most once: P(iy) = λq means d_1 = λq_1 and y³+3gy = (λ−1)|d_2|; so λ and then y are determined. Moreover then q_1 < 0, the tangent of Δ at this point iy_0 has the direction q/P′(iy_0), a positive multiple of −q, with real part −q_1 > 0; so Δ passes there from the left to the right half-plane and does not return. Hence Δ′ := Δ∩{Re w < 0} is an arc in Q_2 from −f either to iy_0, y_0 > 0, or to ∞. (iii) In the second case the limit of arg w on Δ′ is of the form (ω′+2πk)/3 and lies in [π/2,π]; so it is (ω′+2π)/3 < 2π/3.

Δ′ is a cross-cut of the Jordan domain Q_2 ⊂ S². So Q_2∖Δ′ has two components. Let 𝓛 be the one whose boundary contains (−∞,−f). Its boundary in ℂ consists of Δ′, (−∞,−f] and, in the first case, {iy : y ≥ y_0}. By (iii), 𝓛 contains the points with 5π/6 ≤ arg w < π and |w| large.

**Lemma 8.** X points into 𝓛 at every point of Δ′.
*Proof.* Put ζ = w+f. By Lemma 4 (d/dt)arg P has the sign of Im(ζ/q). Suppose ζ = tq, t ∈ ℝ∖{0}. Then ζ²(ζ−3f) = (λ−1)q gives q(tq−3f) > 0; the imaginary part gives 2tq_1 = 3f, so Re w = tq_1−f = f/2 > 0, which is impossible on Δ′. So the sign is constant on Δ′; near −f it is the sign of sin(φ−ω′) = sin((π−ω′)/2) > 0. So arg P increases, and the flow crosses Δ′ (oriented from −f) from right to left. 𝓛 is on the left: the direction −1 is obtained from e^{iφ} by a rotation through π−φ ∈ (0,π). ∎

**Proposition 9.** σ_− ends at a_2.
*Proof.* By Lemma 5 and (iii), σ_− lies in 𝓛 near s. It cannot leave 𝓛: not through Δ′ by Lemma 8; not through (−∞,−f) by (2.2); not through iy, y ≥ y_0, by (2.3) (a trajectory that arrives at a point of iℝ was in {Re w > 0} just before). If it arrived at −f, where X(−f) = −3f/(1+g) < 0, then just before it would be at −f+τ(1+O(τ)) with small τ > 0; but near −f the region 𝓛 lies in a sector between the directions e^{iφ} and −1. So σ_− ⊂ 𝓛 ⊂ Q_2. By Lemma 3 the closure of Q_2 in ℂ contains no critical point; U < U(s) on σ_−. So σ_− ends at a point of A in the closure of Q_2; by Lemma 2 it is w_2. ∎

**Theorem 1′.** *Let A be three distinct points and s a nondegenerate saddle of U such that |s−a_1|, |s−a_2|, |s−a_3| are different and A∪{s} is not contained in a great circle. Then one descending separatrix of s ends at the point of A nearest to s and the other one at the second nearest point.* (Lemma 1(b), Propositions 7 and 9.)

**Proof of Theorem 1.** By Lemma 1(a) the hypotheses of Theorem 1′ hold for every saddle. All critical points are nondegenerate and no descending separatrix ends at a saddle; so A is Morse–Smale. ∎

## 5. Theorem 2

(See the final version.)

## 6. The Lemma on one-way lines

(See the final version.)
