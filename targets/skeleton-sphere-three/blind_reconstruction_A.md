Curated by Paata Ivanisvili

# Blind reconstruction A — target `skeleton-sphere-three` (problem N069, three points)

Level 1, blind. December 22, 2026, started 01:00 PT. Files read in the repository: only `blind_statements_A.md` (md5 7605fd364c68458003086bc96182fa49), besides the rules. First version 01:37 PT, final version 01:58 PT.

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

**5.1. The other critical points, seen from s.** Let s be a nondegenerate saddle with (1.3). For c = re^{iφ} ∈ ℂ∖{0} put C = cos2φ and h = 2C+g(2−r^{−2}). The equation N(c) = 0 means d = (c/|c|²)(c²−g+2g|c|²), and with cos3φ = cosφ(2C−1), sin3φ = sinφ(2C+1) this is
 (5.1) d_1 = r cosφ·(h−1), d_2 = r sinφ·(h+1).
So for d_1, d_2 < 0 no critical point lies on the axes or in Q_2, and a critical point lies in Q_1 iff h < −1, in Q_3 iff h > 1, in Q_4 iff |h| < 1. Moreover
 (5.2) r² = g/(2g+2C−h), hence 2g+2C−h > 0.
*Type.* ∂N/∂w = 2w+2gw̄, ∂N/∂w̄ = 2gw−d, and w̄(2gw−d) = g−w² at a critical point. By Section 2, c is a nondegenerate saddle iff det DN = |∂N/∂w|²−|∂N/∂w̄|² > 0, i.e. iff |g−c²|² < 4|c|²|c+gc̄|². Divide by r⁴ and insert g/r² = 2g+2C−h:
 (5.3) c is a nondegenerate saddle ⟺ 4g(h+C) > h²−2hC−3; a nondegenerate maximum ⟺ 4g(h+C) < h²−2hC−3.

**Lemma 10.** There are at most four critical points in ℂ. Q_1 contains exactly one, the maximum c_1. Q_3 contains exactly one, c_3, and c_3 is a nondegenerate saddle. All the others are in Q_4.
*Proof.* Q_1: Lemma 3. Let a = |d_1|, b = |d_2| and x = −ξ, y = −η in (2.4). The second equation is η(2ξ+a) = bξ; here 2ξ+a ≠ 0. Insert η = bξ/(2ξ+a) in the first equation and multiply by (2ξ+a)²:
 4(2g+1)ξ⁴+8agξ³+[(2g−3)(a²+b²)−4g]ξ²−a(a²+b²+4g)ξ−a²g = 0. (5.4)
So there are at most four critical points in ℂ. Whatever the sign of the bracket, the coefficients have exactly one change of sign; by Descartes' rule there is exactly one root ξ > 0, and then η > 0. This is the only critical point c_3 in Q_3. For it h > 1, so h+C > 0, and 4g > 2h−4C by (5.2). Hence 4g(h+C)−(h²−2hC−3) > (2h−4C)(h+C)−h²+2hC+3 = h²−4C²+3 > 0, and c_3 is a nondegenerate saddle by (5.3). ∎

**Lemma 11 (the third saddle).** If c ∈ Q_4 is a nondegenerate saddle, then a_2 is the point of A farthest from c: |c−a_2| > |c−a_1| and |c−a_2| > |c−a_3|.
*Proof.* Let 𝒮 be the set of all pairs (g,c), g > ½, c ∈ Q_4, for which d := (5.1) satisfies d_1, d_2 < 0 and c is a nondegenerate saddle. On 𝒮 the points a_1, a_2, a_3 depend continuously on (g,c), because they are simple zeros of P in different quadrants.

*Step 1: 𝒮 is connected.* By (5.1)–(5.3) the map (g,c) ↦ (C,h,g) is a homeomorphism of 𝒮 onto
 T = {|C| < 1, |h| < 1, g > ½, 2g+2C−h > 0, 4g(h+C) > h²−2hC−3}.
Fix (C,h) in the open square. We have h²−2hC−3 < 1+2−3 = 0. If h+C ≥ 0, the last condition is always true and the section of T is the half-line g > m := max(½, h/2−C). If h+C < 0, the section is the interval m < g < M := (3+2hC−h²)/(4|h+C|). It is not empty iff m < M. Here ½ < M always holds, since it means (1+h)(3−h+2C) > 0; and h/2−C < M means 4C²−h² < 3. So the projection of T to the square is B = {h+C ≥ 0 or 4C²−h² < 3}. If C and h+C do not have the same strict sign, i.e. if C ≤ 0 ≤ h+C or h+C ≤ 0 ≤ C, then h² ≥ C², so 4C²−h² ≤ 3C² < 3. Therefore B = {|h| < 1, −½(3+h²)^{1/2} < C < 1}, which is connected. T is open, the projection T → B is open and continuous, and its fibres are intervals; so T is connected.

*Step 2: no ties.* Suppose that (g,c) ∈ 𝒮 and |c−a_2| = |c−a_j|, {j,k} = {1,3}. By Lemma 1(a), applied to the critical point c, there is a reflection ρ of S² that fixes c and a_k and interchanges a_2 and a_j. Then U∘ρ = U, so ρ(s) is a nondegenerate saddle; ρ(s) ≠ c, and ρ(s) ≠ s because |s−a_2| ≠ |s−a_j|. If ρ(s) were in Q_4, then by Lemma 10 the critical points would be s, c_1, c_3, c, ρ(s), i.e. four saddles and one maximum. But the sum of the indices of X on S² is 2, the points of A have index 1, maxima 1 and saddles −1, so #saddles = #maxima+1 if all critical points are nondegenerate, a contradiction. So ρ(s) = c_3. By Propositions 7 and 9 (which use only (1.3)) the descending separatrices of c_3 end at ρ(a_1) and ρ(a_2). One of these points is a_1: it is ρ(a_2) if j = 1 and ρ(a_1) if j = 3. But c_3 lies in the half-plane {Re w < 0}, which its descending separatrices cannot leave by (2.3), and a_1 does not lie there. This is a contradiction.

*Step 3.* By Step 2, 𝒮 is the disjoint union of the open sets where |c−a_2| > max(|c−a_1|,|c−a_3|) and where |c−a_2| < max(|c−a_1|,|c−a_3|). The first set is not empty: let (C,h) → (1,1) in the open unit square with g = 1; then c → 1/√3, d → 0, (w_1,w_2,w_3) → (√3,−√3,0) and (|c−a_1|,|c−a_2|,|c−a_3|) → (1,2,1). By Step 1 the second set is empty. ∎

**5.2. Pairs.** Call A *generic* if its three mutual distances are different, A is not contained in a great circle, and all critical points of U are nondegenerate. Let A be generic. For a saddle t let e*(t) be the pair of end points of its descending separatrices, two different points by Theorem 1.

**Proposition 12.** Let A be generic. Then U has one maximum and two saddles, or two maxima and three saddles. If s is a saddle and a_1, a_2, a_3 are numbered by increasing distance from s, then e*(s) = {a_1,a_2}, there is a saddle c_3 with e*(c_3) = {a_2,a_3}, and in the second case the third saddle c_4 has e*(c_4) = {a_1,a_3}.
*Proof.* U has a maximum and #saddles = #maxima+1 ≥ 2. Take a saddle s and normalize. By Lemma 10 the critical points are s, c_1, c_3 and at most two points in Q_4; by the index formula there are none, or there are two, one maximum and one saddle c_4. e*(s) is given by Theorem 1. The descending separatrices of c_3 stay in {Re w < 0} by (2.3) and end at two different points; so e*(c_3) = {a_2,a_3}. By Lemma 11 and Theorem 1, applied to the saddle c_4, e*(c_4) = {a_1,a_3}. ∎

**5.3. Proof of Theorem 2.** *Types.* The type of K_A and the number of maxima do not change under small perturbations of a Morse–Smale configuration (accepted fact), and generic configurations are dense: see "positive probability" below. So let A be generic.
 *One maximum m, two saddles.* K_A consists of m and two edges, whose closures are Jordan curves J_1, J_2 with J_1∩J_2 = {m}. J_2∖{m} is connected, so it lies in one component of S²∖J_1; the other component is a disc bounded by J_1 without J_2. The same holds with 1 and 2 interchanged. This is the figure-eight.
 *Two maxima, three saddles.* Suppose that an edge e_t is a loop at a vertex m, and let J = e_t∪{m}, a Jordan curve. The two descending separatrices of t leave t to different sides of J and do not meet J again. So the two points of e*(t) lie in different components of S²∖J. By Proposition 12 the pairs of the two other saddles t′, t″ are the two other pairs of points of A; so t′, t″ and their descending separatrices form a path between the two points of e*(t). This path does not meet J, a contradiction. So no edge is a loop, all three edges join the two maxima, and K_A is the theta graph.
 *Positive probability.* (I) Let g = 1, d = −10−10i. In Q_4 a critical point has x > ½|d_1| = 5, and there (2g+1)x²+(2g−1)y²+10x−10|y| ≥ 75+50−25 > g. So (2.4) has no solution in Q_4, U has exactly three critical points, and they are nondegenerate. (II) Let g = 1, d = 0 (three equidistant points on a great circle). The critical points are ∞, ±1/√3 (nondegenerate saddles) and ±i (nondegenerate maxima), by 3x²+y² = 1, xy = 0 and det DN = |2w+2w̄|²−|2w|². Nondegenerate critical points and their number persist under small perturbations; so there are open sets of triples with one and with two maxima. Almost every triple is generic: two equal distances, or three points on a great circle, are conditions of measure zero; and if A has a degenerate critical point, then after a rotation Σw_j = 0 and Σw_j² = 3. These (w_1,w_2) ∈ ℂ² form a smooth complex curve M, and the triples in question lie in the image of a smooth map SO(3)×M → (S²)³ from dimension 5 to dimension 6, a set of measure zero. So almost surely K_A is the figure-eight or the theta graph, and both have positive probability. ∎

## 6. The Lemma on one-way lines

Let p be critical and project from p: the point at angular distance θ from p in the direction v goes to cot(θ/2)v. Identify T_pS² with ℂ by e ↦ 1, n ↦ i (this may reverse the orientation; that is harmless). Then w_k = γ > 0, x(t) goes to the real point y = cot(t/2) = 1/T, and the differential of the projection maps n at x(t) to a positive multiple of i. As p is critical, w_k+w_i+w_j = 0: w_i = u+iv, w_j = −γ−u−iv, and v has the sign of n·a_i. On the real axis the second term of (2.1) and the contribution of w_k are real, so
 Im X(y) = Im[1/(y−w_i)+1/(y−w_j)] = v(|y−w_j|²−|y−w_i|²)/(|y−w_i|²|y−w_j|²) = v(γ+2u)(2y+γ)/(|y−w_i|²|y−w_j|²).
γ(γ+2u) = |w_j|²−|w_i|² has the sign of |p−a_i|−|p−a_j|, and 2y+γ = (γ/T)(T+2/γ) has the sign of T(T+2/γ); for t = π, y = 0 and 2y+γ = γ > 0; for t = 0 both sides vanish. If n·a_i = 0, then v = 0 and Im X = 0. ∎
*Meaning.* p is the point at infinity and −p the centroid of the triangle w_1w_2w_3; the great circles of the Lemma are its medians, and the direction of the crossing changes at the midpoint of the side w_iw_j (T = −2/γ) and at p.

## 7. The excluded cases (remarks)

1. *All points on a great circle through s* (d_2 = 0, all w_j real). ℝ is invariant and σ_± run along it to the largest and to the smallest w_j: on every arc of the great circle between neighbouring points of A, U is strictly concave as a function of the arc length, so there is no critical point on the way. As Σw_j = 0, these are the two with the largest modulus; so the statement of Theorem 1 remains true. If A lies in a great circle K and s is a nondegenerate saddle, then s ∈ K: otherwise K is a circle |w|²+2Re(κ̄w) = 1, and summation over w_j gives |S_2| ≤ Σ|w_j|² = 3. So every A on a great circle with nondegenerate critical points is Morse–Smale.
2. *Two equal sides.* If d_2 = 0 and only one w_j is real, i.e. d_1 < −2f³ after a reflection, then σ_− runs along the negative real axis, on which P has no zero, and ends at a critical point. So the hypothesis on the distances cannot be omitted. This happens exactly when A is not contained in a great circle, but is symmetric with respect to a great circle that contains s and is tangent to the descending separatrices of s.
3. *No assumption on the other critical points* is needed in Theorem 1′; a degenerate critical point may exist in Q_4.

## 8. Numerical checks (`code_blind_A/`, evidence only)

1. *Theorem 1 and the graph of pairs* (`check_theorem1.py`, `separatrix.c`; `output_theorem1.txt`). 20 000 triples in eight families of 2500: uniform; small triangles (scale down to 10⁻³); nearly isosceles, nearly on a great circle, two nearly equal points, a nearly antipodal pair, nearly isosceles and nearly on a great circle (perturbation 10⁻⁶ to 10⁻¹); near three equidistant points on a great circle. Both descending separatrices of all 44 147 saddles were integrated: 0 deviations from Theorem 1. In all triples with one maximum the pairs form a path, in all 4147 triples with two maxima a triangle. Among the 2500 uniform triples 103 had two maxima (about 4 %).
2. *Direct integration in ℝ³*, without the normal form of Section 1 (`check_direct_R3.py`): 87 saddles of 36 triples, 0 deviations (4 more triples were skipped, because the search from random starting points missed a critical point).
3. *Skeletons from the ascending separatrices* (`check_skeleton.py`): 60 of 60 triples with two maxima gave three edges between the two maxima, 60 of 60 with one maximum gave two loops.
4. *Steps of the proof* (`check_structure.py`), 40 000 random (g,d) with g−½ from 10⁻⁵ to 10³ and |d_1|, |d_2| over many orders of magnitude: quadrants and order of the w_j (Lemma 2); signs on the axes (2.2), (2.3), 160 000 points; crossing of Γ (320 000 points) and of Δ′ (136 062 points), Lemmas 6 and 8; number, quadrants and types of the critical points with (5.3), Lemmas 3 and 10; a_2 is farthest from the third saddle in all 23 528 cases, Lemma 11. In 40 configurations double precision was not sufficient; they were repeated with 60 digits. 0 failures.
5. *Lemma on one-way lines* (`check_lemma.py`), computed in ℝ³ from the definition: 334 555 signs, 0 wrong.

## 9. Points that an auditor should check first

1. *Lemma 6.* The contradiction at a second zero of Im(ζ/p) uses Re p < 0, i.e. d_1−2f³ < 0; this is where the sign normalization (1.3) enters. For Δ the corresponding second zero exists if q_1 < 0, but it lies at Re w = f/2 > 0 (Lemma 8); so Δ is a barrier only in the left half-plane, which is sufficient.
2. *Lemma 5.* The sign of c: both separatrices start on the side Im w > 0, on which there is no saddle (Lemma 3). This excludes the third saddle, which is in Q_4.
3. *Lemma 11, Step 2.* The connectedness argument passes through isosceles triples A (the set 𝒮 contains them); so ties have to be excluded, not only avoided.
4. *g > ½* is used only in Lemmas 3, 5, 10 and 11; Lemmas 2, 4, 6 and 8 hold for g > 0.

## 10. The question on the sheet

For N = 3 Theorem 2 answers Question 12.6 of Nazarov–Sodin–Volberg completely: the skeletons that are realized with positive probability are the figure-eight and the theta graph, i.e. the type is determined by the number (one or two) of local maxima. 

*Is it in print?* I searched only after the proofs were written (01:41 PT); no text of an older copy of this repository appeared in the results.
- *The question:* F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007), Question 12.6 (arXiv:math/0510654v3, Section 12.4).
- *Number of critical points, N = 3:* in print. R. Kidambi, P. K. Newton, *Streamline topologies for integrable vortex motion on a sphere*, Physica D 140 (2000), DOI 10.1016/S0167-2789(99)00233-X; I did not see the article itself; I read the corresponding chapter of Kidambi's thesis (1999), Proposition 4.3: three vortices on the sphere have 1, 3 or 5 nondegenerate stagnation points, in the last two cases two saddles and one centre, or three saddles and two centres. For equal strengths the stream function is a multiple of U. They classify the level lines (12 primitive patterns, general strengths); the gradient flow, its separatrices and the skeleton are not considered. The bound 5 is also the case n = 2 of the theorem of D. Khavinson and G. Neumann (Proc. Amer. Math. Soc. 134 (2006), Theorem 1: at most 5n−5 solutions of z̄ = r(z)).
- *Gravitational allocation on the sphere:* N. Holden, Y. Peres, A. Zhai (Proc. Natl. Acad. Sci. USA 115 (2018); arXiv:1704.08238) estimate the expected number of local maxima (order n/log n) and refer to Question 12.6; they do not describe skeletons.
- *Verdict:* I did not find Theorem 1, Theorem 2 or the Lemma in print. The number of maxima and saddles in Theorem 2 is known; the ends of the separatrices and the list of skeletons for N = 3 appear to be new. My searches were short (five queries).

## Appendix (second reading of Section 4 of `audit_hostile_A.md`)

Added December 22, 2026, 02:16 PT, on request, after my verdicts were on file. The text above is unchanged: it is the final version of 01:58 PT, md5 21b5dc9bbefa237c7c9faf63c7764693. I opened `audit_hostile_A.md` (md5 c1fbe3f1c4dcf52668386c9148154105) at 02:13 PT and read all of it, because Section 4 refers to its Section 3; no other file of the target was opened.

**Verdict: the elementary proof of Theorem 2 from Theorem 1 in Section 4 is VALID.** I derived each step again. One hypothesis should be written down (remark 1).

In the notation of Section 1 above, with p at infinity, v_i is w_i and x_i = |w_i|²; so Σv_i = 0, and a_i is the farther from p, the smaller x_i is.

| Step | Verdict | Derivation |
|---|---|---|
| (1) sides | VALID | \|a_i−a_j\|² = 4\|v_i−v_j\|²/((1+x_i)(1+x_j)) in the chart from p; the chart from −p gives the same, since \|v_i/x_i−v_j/x_j\|² = \|v_i−v_j\|²/(x_ix_j). As \|v_i+v_j\|² = x_k, \|v_i−v_j\|² = 2x_i+2x_j−x_k = 2G−3x_k. |
| (2) Hessian | VALID | W is my S_2. \|S_2\|² = Σx_i²+2Σ_{i<j}(2(v_i·v_j)²−x_ix_j), and with v_i·v_j = ½(x_k−x_i−x_j) this is 6Σx_i²−2G² = 6Σy_i². Maximum iff \|S_2\| < 3 iff Σy_i² < 3/2. |
| (3) farthest point at a maximum | VALID | y_i²+y_j² ≥ ½y_k² gives y_k² ≤ ⅔Σy_l² < 1. ψ(x_i)−ψ(x_j) = (x_i−x_j)(2G−3−3x_i−3x_j) = 3(x_i−x_j)(y_k−1), and y_k−1 < 0. So the order of the sides opposite to a_i is the order of the distances \|p−a_i\|. |
| (4) bisectors | VALID | For x·(a_i−a_j) = 0 the terms (1−a_i·a_j)/\|x−a_i\|² and (a_i·a_j−1)/\|x−a_j\|² cancel and \|x−a_k\|² = 2(1−x·a_k). The normals a_1−a_2, a_2−a_3, a_3−a_1 have the sum 0 and are not parallel, since three points of a sphere are not collinear. So the bisectors are three different great circles through two antipodal points; each Λ_k is the open lune {x·a_k < x·a_i, x·a_k < x·a_j}. No point of A lies on a bisector, because the distances are different. |
| (5) index count | VALID | With \|a_1−a_2\| < \|a_1−a_3\| < \|a_2−a_3\| the flow crosses B_13 and B_23 into Λ_3, and B_12 and B_13 out of Λ_1; at the two corners all inequalities are strict, so the corners can be rounded. For a field that points inwards, or outwards, on the boundary of a disc the sum of the indices is 1; points of A are sinks of index 1 (multiply X by \|x−a\|²). a_1, a_2 ∈ Λ_3, a_3 ∈ Λ_2. This gives the three equations; all maxima are in Λ_1 by (3); so S_2 = S_3 = 1, S_1 = M−1. |
| (6) conclusion | VALID | At most five critical points: conj(w) = R(w) with R = (3w²+2p_2w+p_1)/(p_2w²+2p_1w+3p_0) for P = w³+p_2w²+p_1w+p_0. R has degree exactly 2, because a common zero of numerator and denominator would be a double zero of P. So the critical points are among the 5 fixed points of a rational map of degree 4, and M ≤ 2. M = 1: the edges are a_1a_3 (saddle in Λ_2) and a_1a_2 (saddle in Λ_3), the two shorter sides. M = 2: also a_2a_3. |

**Remarks.**
1. *Hypothesis.* Section 4 assumes only different distances and nondegenerate critical points. Step (6) uses Theorem 1; so either add "A is not contained in a great circle", or quote that the conclusion of Theorem 1 also holds on a great circle (Section 7, item 1 above). Steps (1)–(5) do not need it.
2. *What it gives.* It replaces Lemmas 10–12 of Section 5 above (in particular the connectedness argument of Lemma 11) by a much shorter argument; only Theorem 1 is needed. The additional statement is correct: **the zero graph consists of the two shorter sides if there is one maximum, and of all three sides if there are two.** It agrees with Proposition 12 above.
3. *The remark on isosceles triangles* in Section 3 of the audit, which uses Section 4, is also correct. If the base is shorter than the legs and there is one maximum, the nearby generic triangles have the base and the shorter leg as zero graph, which is not constant near A; so A is not Morse–Smale, and as the critical points are nondegenerate, there is a saddle connection.
4. *Checks.* The identities in (1)–(3) hold exactly (computer algebra). In 5999 of 6000 random, nearly equilateral and nearly great-circle triples the numbers were (M_1,M_2,M_3;S_1,S_2,S_3) = (1,0,0;0,1,1) in 3944 cases and (2,0,0;1,1,1) in 2055 cases; one nearly degenerate triple was not resolved in double precision. Formula (4) was tested at 20 000 points.

The optional sentence for the sheet in Section 8 of the audit can be used.
