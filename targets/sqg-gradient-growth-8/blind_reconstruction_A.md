Curated by Paata Ivanisvili

# N165, statements A of sqg-gradient-growth-8: blind reconstruction

Started: Wed Dec 30 07:14:33 AM PST 2026. Input: `blind_inputs/n165_8_blind_statements.md`, md5 29a447b6df4a168f81d9c909015ec6fa. For the level 2 part also `blind_inputs/n165_8_level2.md`, md5 3ecdb0076e83dedc6d044951b0de27bb. No other text of the project on N165 was opened. Finished: Wed Dec 30 09:07:24 AM PST 2026.

| Statement | Verdict | Level |
|---|---|---|
| 3 | PROVED, even with log M in place of log(kM) | 1 |
| 9 | corrected form 9′: PROVED from Lemmas 7.1, 7.2 (parts I–V at the end); the first form follows. At level 1: only the Reductions A, B | 2 |
| 5 | PROVED (strain bound even with 9b/4π) | 1 |
| 6 | PROVED | 1 |
| 1 | PROVED | 1 |
| 2 | PROVED | 1 |
| 4 | PROVED | 1 |
| 10 | (a), (b) PROVED; (c) PROVED for g ≠ 0 in L²(V), false for g living on {V = 0} | 1 |
| 7 | PROVED (u₁(ρ,0) ≥ 0.48b, last term even e^{−𝓛}X²) | 1 |
| 8 | PROVED | 1 |
| 11 | PROVED | 1 |

Conventions: C, c are positive absolute constants that may change. For smooth periodic f: Λf(x) = (1/2π) p.v.∫_{ℝ²}(f(x)−f(x+y))|y|^{−3}dy. J = rotation by π/2, ∇^⊥ = J∇.

## Statement 3: PROVED (level 1), even with log M in place of log(kM)
Let g = ∇θ, u = Λ^{−1}Jg. Maximum principle: |θ| ≤ M. Fix t, a point x with |g(x)| = N = N(t), e := ξ(x). As e·g ≤ |g| ≤ N, the function e·g (e fixed) has a maximum at x. From g_t+u·∇g+Λg = −(∇u)^Tg:
(3.1) for a.e. t: N'(t) ≤ N·σ−D, σ := −e·∂_eu(x), D := Λ(e·g)(x) = (1/2π)∫(N−e·g(x+y))|y|^{−3}dy ≥ 0
(N is locally Lipschitz; at a point of differentiability N' is the derivative of |g| at any maximum point).
**(a) D ≥ c_1N²/M.** Let φ be a smooth radial function, φ = 0 on B_1, φ = 1 off B_2. For ρ > 0: 2πD ≥ ∫φ(y/ρ)(N−e·g(x+y))|y|^{−3}dy ≥ cN/ρ−CM/ρ² (integrate by parts, e·g = ∂_eθ). Take ρ = C'M/N.
**(b) The stretching.** The kernel of Λ^{−1} is 1/(2π|y|). So σ = −(1/2π)p.v.∫(y·e)|y|^{−3}(e·Jg(x+y))dy (at infinity in the sense of smooth cut-offs, θ is periodic). Let R := 1/(2K) = M/(2kN_0), r := c_2/(MN), and assume N ≥ kN_0; then r < R if c_2 is small. Split with smooth radial cut-offs at the radii r and R.
*Far part.* Jg = J∇θ; integration by parts gives ≤ CM∫_{|y|>R}|y|^{−3}dy+CM/R ≤ CM/R = CkN_0.
*Near part, |y| ≤ 2r.* Since |g| ≤ N, |e·Jg(x+y)|² ≤ N²−(e·g(x+y))² ≤ 2N(N−e·g(x+y)). By Cauchy–Schwarz the near part is ≤ C∫_{|y|≤2r}|y|^{−2}(2N(N−e·g))^{1/2}dy ≤ C(NDr)^{1/2}.
*Middle part, r ≤ |y| ≤ R, where |g(x+y)| < kN_0:* ≤ CkN_0log(R/r).
*Middle part where |g(x+y)| ≥ kN_0.* Here |y| ≤ 1/(2K), so by hypothesis |ξ(x+y)−e| ≤ K|y| ≤ 1/2. As e·Je = 0, |e·Jg(x+y)| ≤ K|y||g(x+y)|. Moreover ξ·e = 1−½|ξ−e|² ≥ 7/8, so |g| ≤ (8/7)e·g there. For 0 < ϱ ≤ R let
 m(ϱ) := ∫_{|y|≤ϱ, |g|≥kN_0}|g(x+y)|dy ≤ (8/7)(∫_{|y|≤ϱ}e·∇θ(x+y)dy+πϱ²kN_0) ≤ C(Mϱ+kN_0ϱ²) ≤ CMϱ,
because kN_0ϱ ≤ kN_0R = M/2. So this part is ≤ CK∫_{r≤|y|≤R,|g|≥kN_0}|y|^{−1}|g|dy = CK∫_r^Rϱ^{−1}dm(ϱ) ≤ CK(m(R)/R+∫_r^Rm(ϱ)ϱ^{−2}dϱ) ≤ CKM(1+log(R/r)) = CkN_0(1+log(R/r)).
(The part of the cut-off regions outside [r,R] is estimated in the same way.)
Altogether σ ≤ C(NDr)^{1/2}+CkN_0ℒ, ℒ := 1+log(R/r) = 1+log(M²N/(2c_2kN_0)).
**(c) Conclusion.** Nσ ≤ ½D+CN³r+CkN_0Nℒ, and CN³r = Cc_2N²/M ≤ ¼c_1N²/M for small c_2. By (3.1), (a): whenever N(t) ≥ kN_0,
 N' ≤ −¼c_1N²/M+C_3kN_0Nℒ.
Let n := N/(kMN_0). The right side is negative if n > 4C_3c_1^{−1}(1+log(M³n/(2c_2))), and this holds for all n ≥ C_4log M (M ≥ 2, C_4 large, because log n ≤ n^{1/2}). So N(t) cannot cross the level max(N_0,kN_0,C_4kM(log M)N_0) upwards, and N(t) ≤ CkM(log M)N_0 ≤ CkM log(kM)N_0 on [0,T]. ∎

## Tool: the Λ-flux of a set
**Lemma P.** Let W ∈ L^1(ℝ²) with ∫|W(z+h)−W(z)|dz ≤ min(P|h|,B) for all h (P, B > 0), and let f be Lipschitz with constant N, |f(z)−f(z')| ≤ 2A. Then |∫WΛf| ≤ 3AP(1+log⁺(NB/(AP))).
*Proof.* By symmetry of the kernel ∫WΛf = (1/4π)∬(W(z)−W(z'))(f(z)−f(z'))|z−z'|^{−3}dzdz', so |∫WΛf| ≤ ½∫_0^∞min(Nϱ,2A)min(Pϱ,B)ϱ^{−2}dϱ. Let D := max(B/P,A/N). ϱ < A/N: ≤ PA/2. A/N < ϱ < D: ≤ APlog⁺(NB/(AP)). ϱ > D: ≤ AB/D ≤ AP. ∎
Example: W = 1_R, R a bounded set with a piecewise C¹ boundary of length p: P = 2p, B = 2|R| (if z ∈ R, z+h ∉ R, then z ∈ ∂R−[0,1]h, a set of area ≤ p|h|).
**(CC)** If φ is smooth and convex, then φ'(Θ)ΛΘ ≥ Λφ(Θ) pointwise (Córdoba–Córdoba). So Θ_t+u·∇Θ+κΛΘ = 0 gives ∂_tφ(Θ)+u·∇φ(Θ)+κΛφ(Θ) ≤ 0.

## Statement 1: PROVED (level 1)
As Θ is odd in x, u₁ is odd in x and u₁(0,y) = 0. Let φ_j ≥ 0 be smooth, convex, nonincreasing, φ_j(v) = 0 for v ≥ m, |φ_j'| ≤ 1, φ_j(v) → (m−v)_+ uniformly, and f := φ_j(Θ). So 0 ≤ f ≤ m+A ≤ 2A, f is N_*-Lipschitz.
Let r(t) := r₀e^{σS(t−t₀)}, so r(t₀) = r₀, r(t₀+T) = ρ, r' = σSr. R(t) := {(x,η(x,t)+s) : 0 < x < x₁, |s| < r(t)}, m_j(t) := ∫_{R(t)}f dz. Write F(x,s,t) = f(x,η+s,t), b := u₂−η_t−u₁η_x at (x,η+s,t). Since div u = 0, u·∇f = ∂_x(u₁F)+∂_s((u₂−u₁η_x)F). Hence by (CC)
 m_j' ≤ −∫_0^{x₁}[bF]_{s=−r}^{s=r}dx+r'∫_0^{x₁}(F(x,r)+F(x,−r))dx−∫_{−r}^r[u₁F]_{x=0}^{x=x₁}ds−κ∫_{R(t)}Λf.
By (i) b(x,r) ≥ σSr = r' and −b(x,−r) ≥ r' (r₀ ≤ r ≤ ρ); so the first two terms are together ≤ 0. The third is 0: u₁ = 0 at x = 0, and F(x₁,s) = 0 for |s| ≤ ρ by (ii). For the last one use Lemma P for R(t): |R(t)| = 2rx₁, the length p of ∂R(t) satisfies 2x₁ ≤ p ≤ 4r+2(x₁+V_η), so |R|/p ≤ r ≤ ρ, and
 m_j' ≤ CκAℓ(r(t)+x₁+V_η).
Integrate; ∫r dt ≤ ρ/(σS), m_j(t₀) ≤ 2A·2r₀x₁ = 4Ax₁ρe^{−σST}. Let j → ∞:
 ∫_{R(t₀+T)}(m−Θ)_+dz ≤ 4Ax₁ρe^{−σST}+CκAℓ(ρ/(σS)+(x₁+V_η)T).
*Lower bound.* Θ(0,y) = 0, so |Θ(x,y)| ≤ N_*x; by (ii) m ≤ N_*x₁. So for each s ∫_0^{x₁}(m−Θ)_+(x,η+s)dx ≥ ∫_0^{m/N_*}(m−N_*x)dx = m²/(2N_*), and the left side is ≥ ρm²/N_*. Divide by ρ. ∎

## Statement 2: PROVED (level 1)
("Periodic" means with respect to a square lattice.) By Statement 1 with A = 1, x₁ ≤ ρ, e^{−σST} ≤ κ/(Sρ), (x₁+V_η)T/ρ ≤ 1/(σS), σ ≤ 1 ≤ ℓ:
 m²/N_* ≤ C₀(κ/S+2κℓ/(σS)) ≤ 3C₀κℓ/(σS), so N_*ℓ ≥ m²σS/(3C₀κ) ≥ κ^{−1−β+o(1)}N₀.
If N_* < κ^{−1−β}N₀, then N_*ρ ≤ κ^{−O(1)}, ℓ ≤ C log(1/κ) = κ^{o(1)}. In both cases N_* ≥ κ^{−1−β+o(1)}N₀.
*Scaling.* If Θ solves (SQG_κ) and λ > 0, then θ(x,t) := κ^{−1}Θ(λx,λt/κ) solves (SQG_1): every term of the equation is multiplied by λκ^{−2}. Choose λ so that θ is 2π-periodic. ‖θ₀‖_∞ ≤ 1/κ =: M, θ₀ is smooth and not constant, and sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞ is the same as for Θ, so ≥ N_*/N₀. Hence G(1/κ) ≥ κ^{−1−β+o(1)} along the sequence, and limsup log G(M)/log M ≥ 1+β. ∎

## Statement 4: PROVED (level 1)
Put a := 2A/π.
**(a) The potential of the arcsine profile.** ∂_xΘ(x') = a(h²−x'²)^{−1/2} for |x'| < h, 0 for |x'| > h. For |x| ≤ h, x = h cos α, x' = h cos β:
 ∫_{−h}^h log|x−x'|(h²−x'²)^{−1/2}dx' = ∫_0^π(log h+log|cos α−cos β|)dβ = π log(h/2),
by log|cos α−cos β| = −log 2−Σ_{n≥1}(2/n)cos nα cos nβ. So v = V−(1/π)aπ log(h/2) = V+a log(2/h) for |x| ≤ h: v does not depend on x there.
**(b) (LW).** The level lines are γ(q,y,t) = c_qh(y,t), c_q = sin(πq/2A) ∈ (0,1), and they lie in |x| < h. So ∫_0^γv dx = c_qhv and γ_t+∂_y∫_0^γv dx = c_q(h_t+∂_y(hv)). As c_q ≠ 0, (LW) holds iff h_t+∂_y(hv) = 0.
**(c) Equation for φ = log h.** v = V+a(log 2−φ), v_y = V_y−aφ_y, so h_t+∂_y(hv) = 0 is
(4.1) φ_t+cφ_y+V_y = 0, c := V+a(log 2−1−φ).
*V = V(t).* φ is constant along ẏ = c, and y(t;y₀) = y₀+∫_0^tV+a(log 2−1−φ₀(y₀))t, ∂y/∂y₀ = 1−atφ₀'(y₀). φ₀ is periodic and not constant, so max φ₀' > 0. For t < t* := 1/(a max φ₀') = π/(2A max φ₀') the map y₀ ↦ y is a diffeomorphism and φ is smooth. At a point y₀ where φ₀' is maximal φ_y = φ₀'/(1−atφ₀') → ∞ as t → t*. So the breakdown is exactly at t*. min φ is constant for t < t*, so min_yh is. Finally ∂_yv = −aφ_y = w/(1+tw) with w := −aφ₀'(y₀) and 1+tw > 0; this is ≤ 0 if w ≤ 0 and < 1/t if w > 0.
*V = λy.* Along ẏ = c we have φ̇ = −λ, and p := φ_y satisfies (differentiate (4.1)) ṗ = −c_yp = −λp+ap², c_y = λ−ap. If p(0) > λ/a = πλ/(2A), then ṗ = p(ap−λ) blows up in finite time. If sup φ_y(·,0) ≤ λ/a, then on each characteristic min(p(0),0) ≤ p ≤ λ/a, so c_y ≥ 0 and c_y is bounded; so ∂y/∂y₀ = exp∫c_y ∈ [1,e^{Ct}], the characteristic map is a diffeomorphism of ℝ for every t, and φ(y(t;y₀),t) = φ₀(y₀)−λt is a smooth solution for all times. So there is breakdown iff sup φ_y(·,0) > πλ/(2A). ∎

## Kernels on the quadrant (for Statements 5–8)
Q = {x,y > 0}, N(p,q) = (p²+q²)^{−1/2}/2π, k(p,q) := p(p²+q²)^{−3/2}/2π = −N_p(p,q). For Θ odd in x and in y, Λ^{−1}Θ(z) = ∫_QG(z,z')Θ(z')dz' with G = N(x−x',y−y')−N(x+x',y−y')−N(x−x',y+y')+N(x+x',y+y'), and ∇^⊥Λ^{−1}Θ = −∫_QV(z,z')Θ(z')dz', V = (∂_yG,−∂_xG). If Θ = −b(1−d) on Q_R, then on Q
(K1) u = E+b∫_{Q_R}V(·,z')(1−d(z'))dz', E = ∇^⊥Λ^{−1}(Θ1_{|z|≥R}).
**(K2)** ∫_QV(z,z')dz' = ((2/π)arsinh(x/y),−(2/π)arsinh(y/x)). *Proof.* This is the velocity of −sgn x sgn y; u₁ = −Λ^{−1}∂_yΘ = 2Λ^{−1}(sgn(x)δ(y)) = (1/π)∫_{−x}^x(v²+y²)^{−1/2}dv. The second component by symmetry.
**(K3)** For 0 ≤ d ≤ 1 supported in Q_R write ∫∂_xG d' = D₂[d]+I₂[d], ∫∂_yG d' = −D₁[d]+I₁[d], where
 D₂[d](z) = ∫d'{N_p(x−x',y−y')−N_p(x−x',y+y')}dz', I₂[d](z) = ∫d'{k(x+x',y−y')−k(x+x',y+y')}dz',
 D₁[d](z) = −∫d'{N_q(x−x',y−y')−N_q(x+x',y−y')}dz', I₁[d](z) = ∫d'{k(y+y',x−x')−k(y+y',x+x')}dz'.
The braces in I₁, I₂ are ≥ 0, and with d ≡ 1 on Q the integrals are 0 ≤ I₂ ≤ (1/π)arsinh(y/x), 0 ≤ I₁ ≤ (1/π)arsinh(x/y): *half of (K2)*. *Proof.* ∫_0^∞(k(p,y−y')−k(p,y+y'))dy' = y/(πp(p²+y²)^{1/2}), and ∫_x^∞y dp/(p(p²+y²)^{1/2}) = arsinh(y/x).
The kernels of D₁, D₂ are antisymmetric in z ↔ z' and ≤ 1/(π|z−z'|²) in absolute value.
**(K4)** For |z| ≤ R/8: |∫_{Q∖Q_R}∂_yG dz'| ≤ (9/4)x/R, |∫_{Q∖Q_R}∂_xG dz'| ≤ (9/4)y/R. *Proof.* ∂_yG = 0 at x = 0, |∂_x∂_yG| ≤ 4·(3/4π)(8/7)³|z'|^{−3} for |z'| ≥ 8|z|, and ∫_{Q∖Q_R}|z'|^{−3} = π/(2R).
**(K5)** For 0 ≤ d ≤ 1, m = ∫d: ∫d(z')|z−z'|^{−1}dz' ≤ 2(πm)^{1/2}; ‖D_i[d]‖_{L²(Q)} ≤ C‖d‖_{L²} ≤ Cm^{1/2} (Riesz transforms of d and of its reflections).

## Statement 5: PROVED (level 1)
Note L ≤ R/32. Weight: w = w₀χ, w₀ = e^{−x/L}h(y); h ∈ C^{1,1}, h = 1+y/L for y ≤ L/2, 0 ≤ h ≤ 3/2, h = 0 for y ≥ L, |h'| ≤ C/L, |h''| ≤ C/L²; χ = χ(x) nonincreasing, 1 for x ≤ R/20, 0 for x ≥ R/10, |χ'| ≤ C/R, |χ''| ≤ C/R². On supp w: |z| ≤ R/8. J(t) := ∫_Qdw dz. On Q_R d_t+u·∇d = −(κ/b)ΛΘ, div u = 0, u·n = 0 on the axes, so
(5.1) J' = ∫_Qd u·∇w dz−(κ/b)∫_QwΛΘ dz.
By (K1), (K3) u₁ = E₁+b(U₁^R−I₁+D₁), u₂ = E₂+b(U₂^R+I₂+D₂), U^R := ∫_{Q_R}V(·,z')dz'. Let g := χ∇w₀, so ∇w = g+w₀χ'e₁, g₁ = −w/L ≤ 0. ∫d u·∇w = T_a+T_b+T_c+T_d:
**T_a := b∫d(g₁D₁+g₂D₂).** The kernels are antisymmetric, so |T_a| ≤ (b/2π)Σ_i∬dd'|g_i(z)−g_i(z')||z−z'|^{−2}. With q := e^{−x/L}1_{x<R/10,y<L}: |g(z)−g(z')| ≤ CL^{−2}|z−z'|(q(z)+q(z')) (g_i = e^{−x/L}m_i, m_i bounded by C/L with Lipschitz constant C/L², m_i = 0 for x ≥ R/10 or y ≥ L). So by (K5) with m ≤ ε₀L²: |T_a| ≤ C(b/L)ε₀^{1/2}∫dq. Here q ≤ w for y < L/2, x < R/20, and e^{−x/L} ≤ e^{−1.6Λ₀} ≤ A_*/L² for x ≥ R/20 (Λ₀ ≥ 1+log(L²/A_*), A_* ≤ L²). So |T_a| ≤ C₅ε₀^{1/2}(b/L)(∫_{y<L/2}dw+2A_*).
**T_b: the rest of ∫d u·g over y < L/2.** There g₂ = w/(hL) ∈ [2w/(3L),w/L], E₁ ≥ 0 ≥ E₂, and by (K2)–(K4) U₁^R−I₁ ≥ (1/π)arsinh(x/y)−(9/4)x/R, U₂^R+I₂ ≤ −(1/π)arsinh(y/x)+(9/4)y/R. Moreover (9/4)x/R ≤ (1/2π)arsinh(x/y): since y < L/2, the right side is ≥ (1/2π)arsinh(2x/L), which is ≥ 0.229·min(1,x/L), and (9/4)x/R ≤ min(0.225,0.071x/L). And (9/4)y/R ≤ 0.036. Therefore
 T_b ≤ −(b/L)∫_{y<L/2}dw{(1/2π)arsinh(x/y)+(2/3π)arsinh(y/x)−0.036} ≤ −0.24(b/L)∫_{y<L/2}dw,
because arsinh ϱ+arsinh(1/ϱ) ≥ 2arsinh 1 > 1.76.
**T_c: the same terms over y > L/2.** |g| ≤ (C/L)e^{−x/L}, and the velocity without D is ≤ E_*+Cb(1+arsinh(x/y)+arsinh(y/x)). For L/2 < y < L, e^{−x/L}(1+arsinh(x/y)+arsinh(y/x)) ≤ C(1+log⁺(L/x)). As 0 ≤ d ≤ 1 and ∫_{y>L/2}d ≤ A_*: ∫_{L/2<y<L}d log⁺(L/x) ≤ 2Λ₀A_*+L∫_0^{Le^{−2Λ₀}}log(L/x)dx ≤ 2Λ₀A_*+L²e^{−2Λ₀}(1+2Λ₀) ≤ CΛ₀A_*. So |T_c| ≤ C(b/L)(E_*/b+Λ₀)A_*.
**T_d := ∫d w₀χ'u₁.** On R/20 < x < R/10, y < L: w₀|χ'| ≤ (C/L)e^{−1.6Λ₀}, |u₁| ≤ E_*+Cb(1+arsinh(x/y)+|D₁|), ∫d ≤ L², ∫d|D₁| ≤ CL² by (K5), and ∫d arsinh(x/y) ≤ CΛ₀L² (as in T_c, with R instead of L and log R/L ≤ CΛ₀). So |T_d| ≤ (C/L)e^{−1.6Λ₀}(E_*+bΛ₀)L² ≤ C(b/L)(E_*/b+Λ₀)A_*.
**Diffusion.** W = w1_Q has the total variation ≤ CL and ∫W ≤ CL². Lemma P: |(κ/b)∫WΛΘ| ≤ C(κ/b)AL(1+log⁺(N_*L/A)).
**Conclusion.** Choose ε₀ (≤ 1/32) with C₅ε₀^{1/2} ≤ 0.1. As ∫_{y>L/2}dw ≤ CA_*,
 J' ≤ −(b/11L)J+C(b/L)(E_*/b+Λ₀)A_*+C(κ/b)AL(1+log⁺(N_*L/A)), J(0) ≤ (3/2)ε₀L².
Gronwall, and ∫_{Q∩{|z|<L}}d ≤ eJ+A_* (w ≥ e^{−1} for x < L, y < L/2), give the first claim.
**The strain.** ∂_x∂_yG(0,z') = 4∂_p∂_qN(z') = (6/π)x'y'|z'|^{−5}. E is smooth near 0, E₁ = 0 for x = 0 and E₁ ≥ 0 for x > 0, so ∂_xE₁(0) ≥ 0 and ∂_xu₁(0,t) ≥ (6b/π)∫_{Q_L}K(1−d), K := xy|z|^{−5} = ½sin 2φ r^{−3}. For λ > 0 ∫_{Q_L}K(1−d) ≥ ∫_{Q_L}min(K,λ)−λa. Choose λ with |{K > λ}| = a. {K > λ} = {r < (sin 2φ/2λ)^{1/3}}, so with I := ∫_0^{π/2}(sin 2φ)^{2/3}dφ ≥ 1: a = ½(2λ)^{−2/3}I, (2λ)^{−1/3} = (2a/I)^{1/2} ≤ L/4, and the right side is ∫_{Q_L∖{K>λ}}K = ½(2λ)^{1/3}I−1/(2L) ≥ ½(2a)^{−1/2}−1/(2L) ≥ (3/8)(2a)^{−1/2}. So ∂_xu₁(0,t) ≥ (9b/4π)(2a)^{−1/2}. ∎

**(K6)** If z, z' ∈ Q, |z'| ≥ 8|z|, then ∂_yG(z,z') ≥ 0 and ∂_xG(z,z') ≥ 0. *Proof.* Let F(q) := q{((x−x')²+q²)^{−3/2}−((x+x')²+q²)^{−3/2}}, an odd function, ≥ 0 for q ≥ 0. Then 2π∂_yG = F(y'+y)+F(y'−y). This is ≥ 0 if y' ≥ y. If y' < y ≤ |z'|/8, then x'−x ≥ 0.86|z'| and 0 < y−y' < y+y' ≤ |z'|/4. F(q) = (3/2)∫_{(x'−x)²}^{(x'+x)²}q(s+q²)^{−5/2}ds is nondecreasing for q ≤ (x'−x)/2, since ∂_q(q(s+q²)^{−5/2}) = (s−4q²)(s+q²)^{−7/2}. So F(y+y') ≥ F(y−y'). ∂_xG by symmetry.

## Statement 6: PROVED (level 1)
Let C₆ be the constant of Statement 5 and B := E_*/b+Λ₀. Constants: C₇ (in K₁ = C₇Λ₀B), then C₈, C₉ := C₈/32, C₁₀, all large and absolute; the tail condition is used for C₉Λ₀K₁h ≤ L ≤ L₀. (h ≤ L₀ is understood.)
If L₀ < C₉Λ₀K₁h, then a := ∫_{Q_{L₀}}d ≤ ε₀L₀² ≤ L₀²/32, and the last part of Statement 5 gives ∂_xu₁(0,t) ≥ cb/L₀ ≥ c'b/(Λ₀K₁h) for all t ∈ [0,T]. Let now L₀ ≥ C₉Λ₀K₁h.
**Scales.** L_j := (32Λ₀)^{−j}L₀, R_j := 32Λ₀L_j; so R_{j+1} = L_j. Let J ≥ 0 be the first index with L_J < C₈Λ₀²K₁h. Then L_j ≥ C₉Λ₀K₁h for all j ≤ J. Times: t₀ = 0, t_{j+1} := t_j+C₁₀(L_j/b)(1+log Λ₀).
**Claim (j)**, 0 ≤ j ≤ J: ∫_{Q_{R_j}}d ≤ ε₀L_j² for t_j ≤ t ≤ T. For j = 0 this is an assumption.
*Statement 5 applies on [t_j,T] with L = L_j, R = R_j, A_* := 32Λ₀L_jh.* A_* ≤ L_j², because L_j ≥ 32Λ₀h; L_j²/A_* ≤ L₀/h, so Λ₀ ≥ 1+log(L_j²/A_*); the condition on y > L_j/2 is the tail condition. The far field for R_j is E^{(j)} = E+b∫_{Q_{R₀}∖Q_{R_j}}V(·,z')(1−d(z'))dz'. On Q_{R_j/8} (K6) gives E₁^{(j)} ≥ E₁ ≥ 0 ≥ E₂ ≥ E₂^{(j)}, and (K4) (its proof bounds ∫_{Q∖Q_{R_j}}|V|) gives |E^{(j)}| ≤ E_*+b. So for t_j ≤ t ≤ T
 ∫_{Q_{L_j}}d ≤ C₆{e^{−b(t−t_j)/(11L_j)}ε₀L_j²+(B+1)·32Λ₀L_jh+κAL_j²b^{−2}(1+log⁺(N_*L_j/A))}
 ≤ C₆e^{−b(t−t_j)/(11L_j)}ε₀L_j²+K₁L_jh (C₇ large; the last term in the braces is ≤ L_j²h/L₀ ≤ L_jh).
If C₁₀ is large, then for t ≥ t_{j+1} the first term is ≤ ½ε₀(32Λ₀)^{−2}L_j².
*Step j → j+1 (j < J).* L_j ≥ C₈Λ₀²K₁h, so K₁L_jh ≤ L_j²/(C₈Λ₀²) ≤ ½ε₀(32Λ₀)^{−2}L_j² if C₈ ≥ 2^{11}/ε₀. Hence ∫_{Q_{R_{j+1}}}d = ∫_{Q_{L_j}}d ≤ ε₀L_{j+1}² for t ≥ t_{j+1}.
**Last scale.** For t ≥ t_{J+1}: a := ∫_{Q_{L_J}}d ≤ ½ε₀(32Λ₀)^{−2}L_J²+K₁L_Jh. As L_J < C₈Λ₀²K₁h, this is ≤ C(Λ₀K₁h)². As L_J ≥ C₉Λ₀K₁h ≥ 64K₁h, it is also ≤ L_J²/32. So Statement 5 gives ∂_xu₁(0,t) ≥ (3b/4π)(2a)^{−1/2} ≥ cb/(hΛ₀K₁).
**Time.** t_{J+1} ≤ C₁₀(1+log Λ₀)b^{−1}ΣL_j ≤ C(L₀/b)(1+log Λ₀) ≤ C(L₀/b)Λ₀. ∎

## Statement 10: (a), (b) PROVED; (c) PROVED if "g ≠ 0" means ∫_HV|g|² > 0, false otherwise (level 1)
**(a)** *Bounds.* G ≥ 0 on Q×Q. ψ_∞ := ∫_QG(·,z')dz' = (2/π)(x arsinh(y/x)+y arsinh(x/y)) < ∞ by (K2). For h ≥ 0 on Q let Th := ∫_QG(·,z')F(h(z'))dz'. T is monotone, 0 ≤ F ≤ 1 on [0,∞), so Tψ_∞ ≤ ψ_∞.
*Monotonicity.* Let f be bounded on H, odd in x and nondecreasing in x. As G(z,z') = G_H(z,(x',y'))−G_H(z,(−x',y')), ϕ := ∫_QG(·,z')f dz' = lim_{R→∞}∫_{|x'|<R}G_H(·,z')f dz' on H, and for τ > 0
(10.1) ϕ(x+τ,y)−ϕ(x,y) = ∫_HG_H(z,z')(f(x'+τ,y')−f(x',y'))dz' ≥ 0
(the strips of width τ at |x'| = R contribute ≤ Cτy/R). In the same way with x and y exchanged.
*Lower barrier.* S_s := {x,y > s}, φ_s := ∫_{S_s}G(·,z')dz' = sφ_1(·/s). By (10.1), for f = ±1_{S_1} extended oddly, φ_1 is nondecreasing in x and in y, so φ_1 ≥ φ_1(1,1) =: c > 0 on S_1. With s := 1/c: φ_s ≥ 1 on S_s. If h ≥ φ_s, then F(h) ≥ 1_{S_s} and Th ≥ φ_s.
*Solution.* ψ_0 := ψ_∞, ψ_{n+1} := Tψ_n is decreasing and ≥ φ_s; its limit ψ satisfies ψ = Tψ (dominated convergence), φ_s ≤ ψ ≤ ψ_∞. Extend ψ oddly in x and y; F is odd, so the formula with G holds on ℝ². f := F(ψ) is bounded; locally ψ is |·|^{−1}/2π * (fχ) plus a smooth function (derivatives of G in z decay like |z'|^{−3}). So ψ ∈ C^{1/2}_loc, and f ∈ C^{k,α}_loc gives ψ ∈ C^{k+1,α}_loc; hence ψ ∈ C^∞.
*Signs.* By induction with (10.1) all ψ_n, and ψ, are nondecreasing in x for y > 0 and in y for x > 0. Divide (10.1) for ϕ = ψ by τ → 0 (Fatou): ψ_x(z) ≥ ∫_HG_H(z,z')∂_xf(z')dz' on H. ∂_xf ≥ 0 is not identically 0 (f = 0 for x = 0, f = 1 on S_s). So ψ_x > 0 for y > 0; by symmetry ψ_y > 0 for x > 0. ψ_x(0,0) = 0, and G_H((0,y),z')/y → y'/(π|z'|³) as y → 0; so by Fatou ψ_xy(0) ≥ ∫_Hy'|z'|^{−3}∂_xf dz'/π > 0. It is finite, since ψ is smooth. ∎
**(b)** Let g be complex valued, ∫V|g|² < ∞ (V ≥ 0). As 𝒢(Vv) = v and G_H is symmetric and positive,
 ∬G_HVV'|g||g'| ≤ ½∬G_HVV'(|g|²v'/v+|g'|²v/v') = ∫V|g|²v^{−1}𝒢(Vv) = ∫V|g|² < ∞.
This is the claim. Expanding the square, with absolutely convergent integrals,
(10.2) 𝓠(g) := ∫V|g|²−∫Vg·conj 𝒢(Vg) = ½∬G_HVV'vv'|g/v−g'/v'|²dzdz' ≥ 0.
The same estimate says that h ↦ V^{1/2}𝒢(V^{1/2}h) has norm ≤ 1 on L², so ∫V|𝒢(Vg)|² ≤ ∫V|g|². ∎
**(c)** P := g−𝒢(Vg); then ∫V|P|² < ∞ and μg = −∇^⊥ψ·∇P. (Meaning: g ∈ L²_loc(H), equation in the sense of distributions, ∇ψ ∈ W^{1,2}_loc(H) as in (a); the chain rule for |P|² is then the commutator lemma of DiPerna and Lions. For g ∈ C¹ nothing is needed.) V = F'(ψ) is constant along ∇^⊥ψ and div ∇^⊥ψ = 0. So for real Lipschitz η with compact support in H
(10.3) Re ∫ημVg·conj P = −½∫ηV∇^⊥ψ·∇|P|² = ½∫V|P|²∇^⊥ψ·∇η.
*Cut-off.* Y := 1+log⁺(1/y), r := 1+|z|, q := log(1+log(Y+r)). By the assumptions |∇^⊥ψ·∇Y| ≤ v/y ≤ CY(1+log r), |∇^⊥ψ·∇r| ≤ |∇ψ| ≤ C(Y+log r). So |∇^⊥ψ·∇q| ≤ C(Y+r)(1+log r)/((Y+r)(1+log(Y+r))) ≤ C. The sets {q ≤ 2n} are compact in H. Take η_n = η(q/n), η = 1 on [0,1], η = 0 on [2,∞). The right side of (10.3) is ≤ (C/n)∫V|P|² → 0, the left side tends to Re(μ𝓠(g)), and 𝓠(g) is real. So Re μ·𝓠(g) = 0.
If 𝓠(g) = 0, then by (10.2) g = cv for Vdz-almost all z, and |c|²∫Vv² = ∫V|g|² < ∞ gives c = 0, that is ∫V|g|² = 0. Hence Re μ = 0 if ∫V|g|² > 0. ∎
**Remark.** If g ≠ 0 but Vg = 0, (c) fails. Take F, ψ from (a): V = 0 on {ψ ≥ 1}. In Q the flow ∇^⊥ψ has no critical point, and each level curve {ψ = c'} meets the diagonal once. Let s(z) be the travel time from the diagonal and a ∈ C_c^∞((1,2)), a ≠ 0. Then g := a(ψ)e^{−μs} is smooth, Vg = 0, and μg+∇^⊥ψ·∇g = 0, for every μ ∈ ℂ. So the statement needs g ≠ 0 in L²(V).

## Statement 7: PROVED (level 1)
**Units.** Take X = b = 1 (scale space by X, time by X/b, ϑ by b). Then λ becomes Γ := λX/b = C_*𝓛, C ≤ R₀ ≤ e^𝓛, τ ≤ 0.01, ‖∇ϑ‖_∞ ≤ e^𝓛, |ϑ| ≤ 1. R₁ := R₀/4, A₁ := {x < R₁, y < R₁/2}, A₂ := {x < R₁, R₁/2 ≤ y < R₁} (in Q); so α = ∫_{A₂}d. As in (K4), for |z| ≤ R₀/2: |∫_{Q∖Q₀}∂_yG dz'| ≤ 12x/R₀, |∫_{Q∖Q₀}∂_xG dz'| ≤ 12y/R₀.
**Weight.** s := log((1+y)/(1+x)), W₀ := F(s), F(s) = e^s for s ≤ 0, 1+s for s ≥ 0; p := F'(s) = min(1,(1+y)/(1+x)). ∂_xW₀ = −p/(1+x), ∂_yW₀ = p/(1+y), both Lipschitz. χ(x) := 1−((2x/R₁−1)_+)² for x ≤ R₁, 0 for x ≥ R₁. η = η(y) smooth, 1 for y ≤ R₁/2, 0 for y ≥ R₁, |η^{(j)}| ≤ CR₀^{−j}. w := W₀χη. 0 ≤ w ≤ C𝓛, w ≥ ½ on {x,y < 1}. On A₁: w_x ≤ 0 ≤ w_y. J := ∫_Qdw.
 J' = ∫d u·∇w−κ∫_QwΛϑ (κ in the new units), u = E+(U₁−I₁+D₁,U₂+I₂+D₂).
**Main part on A₁ (without D).** By (H2), (K2), (K3), 12/R₀ ≤ 0.01Γ, it is ≤ −∫_{A₁}d(𝒟−τ(|w_x|+w_y)), where
 𝒟 := |w_x|(0.89Γx+(1/π)arsinh(x/y))+w_y(0.89Γy+(1/π)arsinh(y/x)).
*τ-terms.* If x ≥ y: (1/π)arsinh(x/y) ≥ 0.28 and w_y = pχ/(1+y) ≤ |w_x|(1+x), so τ(|w_x|+w_y) ≤ 0.01|w_x|(2+x) ≤ 0.08|w_x|(0.28+0.89Γx). If y ≥ x: χ = p = 1, |w_x| = 1/(1+x) ≤ 1, w_y(0.28+0.89Γy) = (0.28+0.89Γy)/(1+y) ≥ 0.28, so again ≤ 0.08𝒟.
*Lower bounds.* 𝒮 := x|w_x|+yw_y satisfies 𝒮 ≥ cp·min(1,|z|) on A₁ (for x ≥ R₁/2 and ϑ₁ := 2x/R₁−1: χ+x|χ'| ≥ 1−ϑ₁²+2ϑ₁ ≥ 1), and 𝒟 ≥ 0.89Γ𝒮. Also 𝒟 ≥ c₁(Γ/𝓛)w with c₁ = c₁(C_*): for x,y ≤ 1 |w_x|, w_y ≥ ¼, so 𝒟 ≥ 1.76/(4π) ≥ 0.08w = 0.08(Γ/C_*𝓛)w; for x ≥ max(y,1) w = pχ, 𝒟 ≥ cΓ(pχ+xp|χ'|) ≥ cΓw; for y ≥ max(x,1) 𝒟 ≥ 0.44Γ ≥ cΓw/𝓛.
**The direct term** T_a := ∫d∇w·(D₁,D₂) = ½Σ_i∬dd'(∂_iw(z)−∂_iw(z'))𝒦_i(z,z')dzdz', |𝒦_i| ≤ 1/(π|z−z'|²), z,z' ∈ Q₀.
*(P1) Both points in A₁, |z| ≤ r' := |z'|; assign the pair to z'.* M₁(z') := ∫_{A₁,|z|≤r'}|∇w(z)−∇w(z')||z−z'|^{−2}dz ≤ C𝓛p(z')min(1,r'):
 – r' ≤ 4: |D²w| ≤ C, so M₁ ≤ C∫_{|z|≤r'}|z−z'|^{−1}dz ≤ Cr'.
 – r' ≥ 4, any case: ∫_{A₁,|z|≤r'}|∇w|dz ≤ C𝓛r' (∬_{x<y<r'}(1+x)^{−1} ≤ r'log(1+r'); the other parts are ≤ Cr').
 – r' ≥ 4, x' ≥ y': |z−z'| ≥ x'/4 gives ≤ C𝓛r'/x'²+C|∇w(z')| ≤ C𝓛/(1+x'). For |z−z'| ≤ x'/4 |D²w| ≤ C(1+x')^{−2}, which gives ≤ C/(1+x'). And p(z') ≥ 1/(1+x').
 – r' ≥ 4, y' ≥ x' (p = 1): |z−z'| ≥ y'/4 gives ≤ C𝓛. For |z−z'| ≤ y'/4 |∇w(z)−∇w(z')| ≤ C min(1,|z−z'|), which gives ≤ C(1+log y') ≤ C𝓛.
 So (P1) contributes ≤ C𝓛∫_{A₁}d𝒮 ≤ (C/C_*)∫_{A₁}d𝒟 ≤ 0.05∫_{A₁}d𝒟 if C_* is large.
*(P2) z ∈ A₁, z' ∈ Q₀∖(A₁∪A₂); ∇w(z') = 0; assign to z.* If |z| ≤ R₁/4: |z'| ≥ R₁, and since N_p is even in q and N_q even in p, |𝒦₁| ≤ Cx|z'|^{−3}, |𝒦₂| ≤ Cy|z'|^{−3}: contribution ≤ C𝒮(z)/R₁. If |z| ≥ R₁/4: |∇w(z)| ≤ Cp(z), ∫|z−z'|^{−2}dz' ≤ C(1+log(R₁/(R₁−x))), contribution ≤ (C/Γ)𝒟(z)(1+log(R₁/(R₁−x))). This is ≤ 0.05𝒟 unless R₁−x ≤ R₁e^{−c₂Γ}; on that strip |∇w| ≤ C/R₁, and its total contribution is ≤ CR₁e^{−c₂Γ}(1+c₂Γ) ≤ e^{−𝓛} for large C_*.
*(P3) One point z in A₂, the other z' ∈ Q₀ arbitrary; assign to z.* Let l := 1+log(1+R₀) ≤ C𝓛. On A₂ |∂₁w| ≤ (1+x)^{−1}+Cl/R₀, |∂₂w| ≤ Cl/R₀. For |z−z'| ≥ R₁/8: ≤ CR₀^{−2}∫_{Q₀}|∇w|+C|∇w(z)| ≤ C. For |z−z'| ≤ R₁/8 and x' < R₁: |∇w(z)−∇w(z')| ≤ C min(1,|z−z'|), so ≤ C(1+log R₀) ≤ C𝓛. For x' ≥ R₁ (jump of χ'): ≤ C+C(l/R₀)log(R₁/(R₁−x))1_{x>R₁/2}. Since 0 ≤ d ≤ 1,
(7.1) ∫_{A₂}d log(R₁/ϱ)dz ≤ 3𝓛α+CR₀²𝓛e^{−3𝓛} for ϱ = R₁−x and for ϱ = x.
As R₀ ≤ e^𝓛, (P3) contributes ≤ C𝓛α+Ce^{−𝓛} (note l/R₀ ≤ C).
**Main part on A₂.** w_x ≤ 0, E₁ ≥ −τ, U₁−I₁ ≥ −12x/R₀: these terms are ≤ C∫_{A₂}d. |w_yE₂| ≤ C(l/R₀)ΓR₀ ≤ CΓ𝓛. |w_y(U₂+I₂)| ≤ C(l/R₀)(1+log(R₁/x)) for x < R₁; use (7.1). Total ≤ CΓ𝓛α+Ce^{−𝓛}.
**Diffusion.** The total variation of w1_Q is ≤ C𝓛R₀, ∫_Qw ≤ C𝓛R₀², ‖∇ϑ‖_∞ ≤ e^𝓛. Lemma P: κ|∫_QwΛϑ| ≤ Cκ𝓛R₀(1+log⁺(Ce^𝓛R₀)) ≤ Cκ𝓛²R₀.
**Conclusion.** J' ≤ −0.7∫_{A₁}d𝒟+CΓ𝓛α+Cκ𝓛²R₀+Ce^{−𝓛}, and ∫_{A₁}d𝒟 ≥ c₁(Γ/𝓛)(J−C𝓛α). In the original units
 J' ≤ −c₀(λ/𝓛)J+Cλ𝓛α+Cκ𝓛²R₀+Ce^{−𝓛}bX.
J(s) ≤ C𝓛R₀², a ≤ 2J, and (𝓛/λ)bX = X²/C_*. Gronwall on [s,t] gives (3.4), with e^{−𝓛}X² in the last term.
**The velocity on the wall.** By (K6) (formula with F) ∂_yG((ρ,0),z') = (y'/π){((x'−ρ)²+y'²)^{−3/2}−((x'+ρ)²+y'²)^{−3/2}} ≥ 0. So u₁(ρ,0,t) ≥ −τ+b∫_{D⁺}∂_yG((ρ,0),z')(1−d')dz', D⁺ := {|z'−(ρ,0)| < ρ/2, y' > 0} ⊂ (0,X)² for ρ ≤ X/2. With polar coordinates (r,φ) around (ρ,0) the second term in the braces is ≤ 3^{−3} times the first one, so ∂_yG ≥ k̃ := 0.96 sin φ/(πr²) on D⁺. Let ∫_{D⁺}d ≤ a ≤ ρ²/20, a > 0. For μ = 0.96/(πa) we have {k̃ > μ} = {r² < a sin φ} ⊂ D⁺, a set of the area ½∫_0^πa sin φ dφ = a. Hence ∫_{D⁺}k̃(1−d) ≥ ∫_{D⁺}min(k̃,μ)−μa = ∫_{D⁺∖{k̃>μ}}k̃ = (0.96/π)∫_0^π sin φ·½log(ρ²/(4a sin φ))dφ ≥ (0.96/π)log 5 > 0.49. So u₁(ρ,0,t) ≥ 0.48b ≥ 0.01b. As u₁(0,0,t) = 0, the mean of ∂_xu₁ over the segment is u₁(ρ,0,t)/ρ. ∎

## Statement 8: PROVED (level 1)
m_ϱ(t) := ∫_{Q_ϱ}d, B := E_*/b+Λ₀ (≥ 2), K₂ := C₂B³, K₃ a large absolute constant.
**Step.** Let h ≥ h₀, L ≤ R₀, I₁ ⊂ I an interval, |I₁| ≥ 3L/b, m_L ≤ hL on I₁, and K₃(hL)^{1/2} ≤ L' ≤ L/160. *Then there is an interval I₁' ⊂ I₁, |I₁'| ≥ 3L'/b, with m_{L'} ≤ K₂hL' on I₁'.*
*Localization.* On Q_{L/8} u = E'+b∫_{Q_L}V(·,z')(1−d')dz', E' := E+b∫_{Q_{R₀}∖Q_L}V(·,z')(1−d')dz'; by (K6), (K4) E'₁ ≥ −τ, E'₂ ≤ τ, |E'| ≤ E_*+b.
*Time average.* G(s) := sgn(s)log(1+|s|), Λ' := log(1+L/L') ≤ CΛ₀, w := Λ'+G((y−x)/L') ∈ [0,2Λ'] on Q_L, η := η₁(x/L)η₁(y/L), η₁ smooth, 1 on [0,1/40], 0 on [1/32,∞), w₂ := wη. With s = (y−x)/L', G' = 1/(1+|s|): w_y = −w_x = G'/L'.
 (i) The part of ∫d u·∇w₂ with η∇w and without D: by (K2)–(K4) it is ≤ −(b/L')∫dηG'{(1/π)(arsinh(x/y)+arsinh(y/x))−2·(9/4)/32−2·0.01} ≤ −0.4(b/L')∫dηG'.
 (ii) The part with w∇η and without D is ≤ (CΛ'/L)∫_{Q_{L/8}}d(E_*+b+b arsinh(x/y)+b arsinh(y/x)). As in Statement 5 (T_c), for 0 ≤ d ≤ 1, ∫_{Q_L}d ≤ hL, log(L/h) ≤ Λ₀: ∫_{Q_L}d(log⁺(L/x)+log⁺(L/y)) ≤ CΛ₀hL. So (ii) ≤ CbΛ₀Bh.
 (iii) D: antisymmetry. |G'(s)−G'(s')| ≤ |s−s'|G'(s)G'(s'), so |∇w₂(z)−∇w₂(z')| ≤ C|z−z'|{L'^{−2}(ηG'(z)+ηG'(z'))+(L'L)^{−1}+Λ'L^{−2}}, and by (K5) this part is ≤ Cb(hL)^{1/2}{L'^{−2}∫dηG'+hL((L'L)^{−1}+Λ'L^{−2})} ≤ 0.1(b/L')∫dηG'+CbΛ₀h for large K₃.
 (iv) Diffusion: w₂1_Q has the variation ≤ CΛ'L, so by Lemma P ≤ CκΛ'L(1+log⁺(‖∇ϑ‖_∞R₀/b)) ≤ CΛ₀bh₀ by the assumption on h₀.
 So d/dt∫dw₂ ≤ −0.3(b/L')∫dηG'+CbΛ₀Bh. Integrate over I₁; ∫dw₂ ≤ 2Λ'hL, |I₁| ≥ L/b, and G' ≥ 1/5, η = 1 on Q_{4L'}: the mean of m_{4L'} over I₁ is ≤ K₄hL', K₄ := CΛ₀B.
*From the mean to all times.* I₁ contains disjoint intervals of the length 4L'/b that cover at least half of it; on one of them, I₂, the mean of m_{4L'} is ≤ 2K₄hL', and in the first quarter of I₂ there is t₁ with m_{4L'}(t₁) ≤ 8K₄hL'. Let I₁' := [t₁,sup I₂], |I₁'| ≥ 3L'/b, and w₁ := η₂(x/L')η₂(y/L'), η₂ smooth, 1 on [0,1], 0 on [2,∞). Then (terms as in (ii), (iii), (iv))
 d/dt∫dw₁ ≤ (C/L')(E_*+bΛ₀)(m_{4L'}+h₀L')+(Cb/L'²)(hL)^{1/2}m_{4L'}+Cbh₀;
 here ∫_{Q_{4L'}}d(log⁺(L'/x)+log⁺(L'/y)) ≤ CΛ₀m_{4L'}+CL'²e^{−2Λ₀}Λ₀ ≤ CΛ₀m_{4L'}+Ch₀L'. Integrate from t₁: m_{L'} ≤ ∫dw₁ ≤ 8K₄hL'+CB(K₄hL'+h₀L') ≤ K₂hL' on I₁'. ∎ (Step)
**Iteration.** (L_0,h_0) := (R₀,h₀) and the interval I. As long as x_j := L_j/h_j ≥ x_* := (200K₂)² (we may take K₂ ≥ K₃), apply the step with L_{j+1} := K₃(h_jL_j)^{1/2}, h_{j+1} := K₂h_j (L_{j+1}/L_j = K₃x_j^{−1/2} ≤ 1/160). Then x_{j+1} = (K₃/K₂)x_j^{1/2}; so 200 ≤ 200K₃ ≤ x_{j+1} ≤ x_j^{1/2}. As log x_0 ≤ Λ₀, the iteration ends after J ≤ C log Λ₀ steps with 200 ≤ x_J < x_*, and J ≥ 1 because h₀ ≤ R₀/K. So L_J = x_Jh_J ≤ (200K₂)²K₂^Jh₀ ≤ h₀K^{C log Λ₀}.
**Conclusion.** ρ := (20h_JL_J)^{1/2}. 2√2ρ ≤ L_J (x_J ≥ 160), so on I' := I_J ∫_{0<x,y<2ρ}d ≤ h_JL_J = ρ²/20. The last part of the proof of Statement 7 (with X = 2ρ; it uses only E₁ ≥ −τ and ∂_yG ≥ 0 on the wall) gives u₁(ρ,0,t) ≥ −τ+0.49b ≥ 0.01b. ρ ≤ L_J ≤ h₀K^{C log Λ₀}, |I'| ≥ 3L_J/b ≥ h₀/b. ∎

## Statement 11: PROVED (level 1)
C' denotes constants that depend on C₁. We repeat the proof of Statement 1 with better bounds for f = φ_j(Θ) → (m−Θ)_+, 0 ≤ f ≤ m+|Θ|.
*In R(t)* (0 < x < x₁, |s| < r ≤ ρ): |Θ| ≤ 4C₁m, so 0 ≤ f ≤ C'm, and m_j(t₀) ≤ C'm·2r₀x₁ = C'mx₁ρe^{−σST}.
*Outside.* Let z ∈ R(t), z' = z+h = (x',y'), x'' := |x'|. |Θ(z')| = |Θ(x'',y')| (Θ is odd in x). With s' := y'−η(min(x'',x₁),t): |s'| ≤ |h|+|s|+V_η ≤ |h|+2ρ, x'' ≤ x₁+|h|. So
 |f(z)−f(z')| ≤ Φ(|h|), Φ(h) := min{N_*h, C'm(1+h/x₁)(1+h/ρ), 4A}.
As in Lemma P (the pairs with both points in R(t) cancel by antisymmetry)
 −∫_{R(t)}Λf ≤ (1/2π)∫|h|^{−3}|{z ∈ R : z+h ∉ R}|Φ(|h|)dh ≤ ∫_0^∞h^{−2}min(ph,|R|)Φ(h)dh, |R| = 2rx₁, p ≤ 4r+2(x₁+V_η).
Recall m ≤ N_*x₁ (from (ii)) and x₁ ≤ ρ.
 0 < h < m/N_*: ≤ p∫N_*dh = pm.
 m/N_* < h < x₁: Φ ≤ 4C'm; ≤ 4C'pm log(N_*x₁/m) ≤ C'pmℓ'.
 x₁ < h < ρ: Φ ≤ 4C'mh/x₁; ≤ 2rx₁·4C'(m/x₁)log(ρ/x₁) ≤ C'rmℓ', because ρ/x₁ ≤ N_*ρ/m.
 h > ρ: Φ ≤ min(4A,4C'mh²/(x₁ρ)). With h_* := (Ax₁ρ/m)^{1/2}: ∫h^{−2}Φ ≤ 4C'mh_*/(x₁ρ)+4A/h_* ≤ C'(Am/(x₁ρ))^{1/2}; times |R|: ≤ C'r(Amx₁/ρ)^{1/2} ≤ C'rm, because x₁ ≤ mρ/A.
So −κ∫_{R(t)}Λf ≤ C'κmℓ'(r(t)+x₁+V_η). The rest of the proof of Statement 1 is unchanged:
 ρm²/N_* ≤ C'mx₁ρe^{−σST}+C'κmℓ'(ρ/(σS)+(x₁+V_η)T). Divide by ρm. ∎

## Statement 9 at level 1: two reductions (the proof of the corrected form 9′ is at the end of the file, level 2)
The file `targets/sqg-gradient-growth-6/constructor_A.md` (Lemmas 7.1, 7.2, 7.4, formula (7.6)) was not available to me: not on the branch, not in the shared folder. So the lemmas could not be used, and I do not know what they say.
Let S₀ := κ^{−2/3+4ε}, σ(z,e,t) := −e·∂_eu(z,t).
**(9.1)** Let f_t+u·∇f+κΛf = 0, |f| ≤ b, N_f := ‖∇f‖_∞, u the velocity of Θ. As in (3.1) and (a) of Statement 3: N_f' ≤ N_fσ−c₁κN_f²/b for a.e. t, with σ taken at a maximum point of |∇f| and e = ∇f/|∇f|. So if σ < S₀ everywhere on [0,t], then N_f ≤ max(N_f(0),S₀b/(c₁κ)) there.
**Reduction A (gradient growth is enough).** *If a solution as in Statement 9 has ‖∇Θ(t₁)‖_∞ > max(‖∇Θ₀‖_∞,2c₁^{−1}κ^{−5/3+4ε}) for some t₁ ≤ κ^{−ε}, then the conclusion of Statement 9 holds.* Proof: let t₂ ∈ (0,t₁] be the first time at which N = ‖∇Θ‖_∞ attains its maximum over [0,t₁]. N is locally Lipschitz and N < N(t₂) before t₂, so there are times t ↑ t₂ with N'(t) ≥ 0 at which (9.1) holds with f = Θ, b = 1. There σ ≥ c₁κN(t), and N(t) → N(t₂) > 2c₁^{−1}κ^{−5/3+4ε}. ∎
**Reduction B (a thin corner layer is enough).** *Suppose that Θ is odd in x and in y, |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−ε}, and that there are ϑ, b, R₀, h₀ and an interval I ⊂ [0,κ^{−ε}], |I| ≥ 3R₀/b, with: ϑ_t+u·∇ϑ+κΛϑ = 0, ϑ odd in x and in y, |ϑ| ≤ b, ‖∇ϑ(0)‖_∞ ≤ κ^{−C}; on I: −b ≤ ϑ ≤ 0 on Q_{R₀}, ∫_{Q_{R₀}}(1+ϑ/b) ≤ h₀R₀, and E := u−b∫_{Q_{R₀}}V(1−d) satisfies E₁ ≥ −0.01b, E₂ ≤ 0.01b, |E| ≤ b(log 1/κ)^C on Q_{R₀/8}; C(κ/b)R₀log(1/κ) ≤ h₀, κ^C ≤ h₀/R₀ ≤ κ^c, and b/h₀ ≥ κ^{−2/3+3ε}. Then the conclusion of Statement 9 holds.* Proof: otherwise σ < S₀ on [0,κ^{−ε}], and by (9.1) ‖∇ϑ‖_∞ ≤ κ^{−C}. So Statement 8 applies, with Λ₀ ≤ C log(1/κ), K ≤ (log 1/κ)^C, K^{C log Λ₀} ≤ exp(C(log log 1/κ)²) = κ^{−o(1)}. It gives t ∈ I and ρ ≤ h₀κ^{−o(1)} with u₁(ρ,0,t) ≥ 0.01b. So at some point z of the wall, for e = (0,1), σ(z,e,t) = −∂_yu₂ = ∂_xu₁ ≥ 0.01b/ρ ≥ κ^{−2/3+3ε+o(1)} > S₀, a contradiction. ∎
**The exact point where I am stuck.** I have no proof that such a Θ exists. *Heuristics, not a proof:* take the cellular flow −sin x sin y (or a lattice of vortices with the same signs) plus a perturbation of size b = κ^{1/6+} that is −b inside (0,2π)² and odd about its sides. The layer at the y-axis is compressed at the saddle (0,π); its thickness near the origin becomes ≈ κ/b, limited by diffusion, at the time ≈ λ^{−1}log(1/κ) (λ = strain at the saddles). The layers of the other sides return along three saddles after ≈ 6·(1/6)λ^{−1}log(1/κ); this is where b = κ^{1/6} comes from, and b/(κ/b) = b²/κ = κ^{−2/3}. What is missing: control of the big flow under the perturbation b for a time λ^{−1}log(1/κ), and regularity of the layer along the axis near (0,π). (In the model of point vortices I computed for the 2×2 square lattice one unstable mode, with the growth rate 0.10λ. This is less than λ/6, so it would not destroy the picture.)

## Checks
All proofs were read a second time after they were written. Computer checks (not part of the proofs): (K2) and the identity in (K3) to 10 digits; signs in (K6) and the bound in (K4) for 2·10⁶ random pairs; the bracket in T_b of Statement 5 has the minimum 0.39 (I use 0.24); M₁(z')/(p(z')min(1,r')) in Statement 7 grows like 1.2·(1+log(1+r')) for r' up to 10⁵. Sources outside the statements file: only standard facts (Córdoba–Córdoba inequality, the nonlinear lower bound for Λ at a maximum point, Riesz transforms, the commutator lemma of DiPerna and Lions).

# LEVEL 2: Statement 9′ (corrected form of Statement 9)
Input: `blind_inputs/n165_8_level2.md`, md5 3ecdb0076e83dedc6d044951b0de27bb (statements only), read on Wed Dec 30 08:20 AM PST 2026. Given facts that I use without proof: Lemmas 7.1, 7.2. Everything else below is proved here, or marked as missing. Notation of that file: 𝓛 = log(1/κ), b = κ^ε, 𝒦, L = 𝓛³, ψ, ψ_g, N_p, 𝒳, 𝒞, F, λ_s, δ = κ^{ε/3}, δ₁ = κ^{ε/4}.
Plan: (I) Key lemma 1; (II) Key lemma 2; (III) the way along x = 0 to the wall; (IV) the wall, with Statements 7 and 8; (V) conclusion.

| Step | Status |
|---|---|
| I (a), (b) big flow (Key lemma 1) | PROVED from Lemmas 7.1, 7.2 (level 2) |
| II thin layer at P (Key lemma 2, exact form) | PROVED (level 2) |
| III transport to the wall | PROVED (level 2) |
| IV wall | PROVED (level 2; uses Statements 7, 8) |
| V Statement 9′ | PROVED (level 2) |

## I. Key lemma 1
**I.1 The walls.** For functions odd in x on S the kernels of Λ^{±1} decay like e^{−c|y−y'|/L} (all x-frequencies are ≥ 1/L). By the decay in Lemma 7.2, |∂^jψ| ≤ 𝒦 and interpolation, |∂^jψ_y(x,y)| ≤ 𝒦e^{−|y|/𝒦} for every j. For |s| ≤ 1 let ψ^s ∈ 𝒳 be, for 0 ≤ y ≤ Y_w, ψ^s := θψ(x,y−s)+(1−θ)ψ(x,Y_w−y), θ = θ(y) a cut-off, 1 for y ≤ Y_w/2−1, 0 for y ≥ Y_w/2+1 (for y < 0 in the same way with ψ(x,y−s) and −ψ(x,Y_w+y)). ψ^0 = ψ_g. If Y_w ≥ Y⁰ := 𝒦𝓛, then near the junction the two functions differ by ≤ κ^{11}, and so do the values of Λ on ψ^s and on the function used near the point. Since Λψ = F(ψ): 
(I.1) Λψ^s = F(ψ^s)+r^s, |∂^jr^s| ≤ C_jκ^{10}, also for ∂_s-derivatives. This is (a). Below ⟨·,·⟩, ‖·‖ are over 𝒞, |𝒞| ≤ 𝒦.
**I.2 Coercivity.** V^s := F'(ψ^s), Q_s(f) := ⟨Λf,f⟩−∫V^sf², τ^s := θ_*(y)ψ_y(x,y−s), θ_* = 1 for |y| ≤ Y_w/8, = 0 for |y| ≥ Y_w/4. *For f ∈ 𝒳 with ∫fV^sτ^s = 0: ‖f‖²_{H^{1/2}} ≤ 𝒦(Q_s(f)+κ^5‖f‖²).* Proof: let θ₁²+θ₂² = 1, θ_i = θ_i(y), θ₁ = 1 for |y| ≤ Y_w/3, = 0 for |y| ≥ 2Y_w/3, |θ_i'| ≤ C/Y_w. Then Q_s(f) = Q_s(θ₁f)+Q_s(θ₂f)−½Σ_i∬(θ_i(z)−θ_i(z'))²f f'k_Λ(z,z'), and because of the decay of the kernel k_Λ of Λ the last sum is ≤ (CL/Y_w²)∫f²+κ^{9}‖f‖². θ₁f is a function on S, odd in x, and Q_s differs from Q (shifted by s) on it by ≤ κ^9‖f‖²; its integral against Vψ_y is ≤ κ^9‖f‖. By the corollary of Lemma 7.2 Q_s(θ₁f) ≥ 𝒦^{−1}‖θ₁f‖²_{H^{1/2}}−κ^8‖f‖². θ₂f, seen from the wall, is a function g(x,y'), y' = Y_w−y, on S that is odd in y'. ψ_y is even in y', V too, so ∫gVψ_y = 0 and Q_s(θ₂f) ≥ 𝒦^{−1}‖θ₂f‖²−κ^8‖f‖². If Y⁰ is large (of type 𝒦), CL/Y_w² is absorbed. ∎
**I.3 The functional.** 𝔽' = F, 𝔽(0) = 0, F*(θ) := sup_q(qθ−𝔽(q)) for |θ| ≤ 1 (the supremum is attained for |q| ≤ 2): convex, even, |θ| ≤ F*(θ) ≤ 2|θ|. For φ := Λ^{−1}Θ let A(Θ) := ∫F*(Θ)−½⟨Θ,Λ^{−1}Θ⟩, B(φ) := ½⟨φ,Λφ⟩−∫𝔽(φ). Since F* is the dual of 𝔽 and |F'| ≤ C: F*(θ)+𝔽(q)−qθ ≥ c(θ−F(q))². Hence
(I.2) B(φ)+c‖Θ−F(φ)‖² ≤ A(Θ).
*Evolution.* (CC) for F* gives d/dt∫F*(Θ) ≤ 0; ⟨Θ,Λ^{−1}Θ⟩' = −2κ‖Θ‖², because ∫Λ^{−1}Θ u·∇Θ = 0. So A(Θ(t)) ≤ A(Θ(0))+κ𝒦. As F(ψ_g) and η₀ have disjoint supports, A(Θ(0)) ≤ A(F(ψ_g))+2∫|η₀|+|⟨η₀,Λ^{−1}F(ψ_g)⟩| ≤ A(F(ψ_g))+b𝒦. By F*(F(q)) = qF(q)−𝔽(q) and (I.1) A(F(ψ_g)) ≤ B(ψ_g)+κ^9. By (I.1) |∂_sB(ψ^s)| = |⟨∂_sψ^s,r^s⟩| ≤ κ^9. So for |s| ≤ 1, t ≤ T
(I.3) B(φ(t))+c‖Θ−F(φ)‖² ≤ B(ψ^s)+b𝒦.
With f := φ−ψ^s: B(φ)−B(ψ^s) = ⟨f,r^s⟩+½Q_s(f)+O(∫|f|³), and ∫|f|³ ≤ 𝒦‖f‖³_{H^{1/2}} (H^{1/2} ⊂ L^4 ∩ L²).
**I.4 The shift.** At t = 0 f = Λ^{−1}η₀+O(κ^9) for s = 0, so ‖f‖_{H^{1/2}} ≤ b𝒦. By the implicit function theorem (∫V^s(τ^s)² ≥ 1/𝒦, all derivatives ≤ 𝒦) there is a continuous s(t), as long as inf_s‖φ−ψ^s‖ ≤ 1/𝒦₁ and |s| < 1, with ∫f V^sτ^s = 0, f = φ−ψ^{s(t)}. By I.2 and (I.3) ‖f‖²_{H^{1/2}} ≤ 𝒦(b+‖f‖³); by continuity ‖f‖_{H^{1/2}} ≤ 𝒦b^{1/2} as long as |s| < 1. Then by (I.3) ‖Θ−F(φ)‖ ≤ 𝒦b^{1/2}, so
(I.4) ‖Θ(t)−F(ψ^{s(t)})‖_{L²(𝒞)} ≤ 𝒦b^{1/2}.
*s is small.* Let P(t) := ∫Θ(t)τ⁰, P₀(s) := ∫F(ψ^s)τ⁰; −P₀'(0) = ∫V^0(τ⁰)²+O(κ^9) ≥ 1/𝒦, |P₀''| ≤ 𝒦. P' = ∫Θu·∇τ⁰−κ∫ΘΛτ⁰. As ∇^⊥ψ^s·∇F(ψ^s) = 0, ∫F(ψ^s)∇^⊥ψ^s·∇τ⁰ = 0; and ‖u−∇^⊥ψ^s‖ ≤ ‖Θ−F(ψ^s)‖+κ^9. So |P'| ≤ 𝒦b^{1/2}, |P₀(s(t))−P₀(0)| ≤ |P(t)−P(0)|+𝒦b^{1/2} ≤ 𝒦b^{1/2}, and by continuity |s(t)| ≤ 𝒦b^{1/2}. Hence for t ≤ T
(I.5) ‖Θ(t)−F(ψ_g)‖_{L²(𝒞)} ≤ 𝒦b^{1/2} ≤ δ. ∎ (first claim of (b))
**I.5 Regularity.** (REG) If ‖∇Θ‖_∞ ≤ κ^{−2} on [0,T] and |∇^jΘ(0)| ≤ 𝒦_j, then ‖∇^jΘ(t)‖_∞ ≤ κ^{−C_j} (standard: on balls of radius κ^7 the oscillation of Θ is ≤ κ^5, much smaller than κ, so after a Galilean shift the local small-data theory of the critical equation applies at this scale and gives bounds for all derivatives that are powers of κ^{−1}; compare P. Constantin, J. Wu, Ann. Inst. H. Poincaré Anal. Non Linéaire 25 (2008) for the regularity of Hölder continuous solutions). So ‖∇u‖_∞ ≤ κ^{−C}, and by (9.1) every solution f of the linear equation f_t+u·∇f+κΛf = 0 with smooth data ≤ 𝒦 is κ^{−C}-Lipschitz. For |f| ≤ m₀ on a ball B_r and Lipschitz f: |∫_{B_r}∇^⊥(1/2π|z−z'|)f(z')dz'| ≤ C m₀𝓛+κ.
**I.6 The gap.** Let u_g := ∇^⊥ψ_g, δ₂ := 𝒦b^{1/2} as in (I.5). Θ_out(0) = F(ψ_g) vanishes on N_1. Let f^± ∈ 𝒳 solve the linear equation with f^±(0) = F(ψ_g)^± on 𝒞; then 0 ≤ f^± ≤ 1 on 𝒞, Θ_out = f^+−f^−. Let c(t) := κM(1+t), g^± := (f^±−c(t))_+ on 𝒞. *Claim: for M of type 𝒦 and t ≤ T: g^± ≤ κ^{100} on N_{5/8}.*
*Levels.* p_k := 1−k/(8n) (0 ≤ k ≤ n), p_{n+j} := 7/8−j/80 (0 ≤ j ≤ 10); Δ_k := p_k−p_{k+1}; n of type 𝒦 is fixed at the end; "𝒦" does not depend on n here. χ_k ∈ C^∞(ℝ), nonincreasing, 1 for q ≤ p_{k+1}, 0 for q ≥ p_k, |χ_k'| ≤ C/Δ_k, |χ_k''| ≤ C/Δ_k². a_k(t) := ∫_{ψ_g≤p_k}g^++∫_{ψ_g≥−p_k}g^−, x(t) := ∫χ_{n+9}(ψ_g)g^++∫χ_{n+9}(−ψ_g)g^−. All levels ±p_k lie at a distance ≥ 1/𝒦 from ∂𝒞.
*Inequality.* Where f^+ > c: g^+_t+u·∇g^+ = −κΛf^+−κM. The part of −Λf^+ from |z−z'| > r_k := Δ_k/𝒦 is ≤ 𝒦Δ_k^{−1}; with M replaced by Mn (still of type 𝒦) it is ≤ M; the near part is ≤ the near part of −Λg^+, and this is ≥ 0 where f^+ ≤ c. So, as u_g·∇χ_k(ψ_g) = 0,
 d/dt∫χ_k(ψ_g)g^+ ≤ ∫g^+χ_k'(ψ_g)(u−u_g)·∇ψ_g+κ𝒦Δ_k^{−2}a_{k−1}.
For k ≥ 1 and ψ_g(z) ∈ [p_{k+1},p_k]: on B(z,r_k) F(ψ_g) = 0, so u−u_g = w+u_loc[g^+]−u_loc[g^−], u_loc[f] := ∫K_k(z−z')f(z')dz' with the kernel K_k of ∇^⊥Λ^{−1}, cut off smoothly at r_k, and |w| ≤ 𝒦Δ_k^{−1}δ₂ (far part by (I.5) and Cauchy–Schwarz; near parts of Θ_in, |Θ_in| ≤ b, and of min(f^±,c) by I.5). K_k is odd, so
 ∫g^+∇(χ_k(ψ_g))·u_loc[g^+] = ½∬g^+g^{+}'K_k(z−z')·(∇χ_k(ψ_g)(z)−∇χ_k(ψ_g)(z'))dzdz' ≤ 𝒦Δ_k^{−2}∬_{|z−z'|<r_k}g^+g^{+}'|z−z'|^{−1} ≤ 𝒦Δ_k^{−2}a_{k−1}^{3/2} (0 ≤ g ≤ 1).
The mixed term is ≤ 𝒦Δ_k^{−1}‖g^+1_{ψ_g≤p_{k−1}}‖₂‖g^−1_{ψ_g≥3/4−1/160}‖₂ ≤ 𝒦Δ_k^{−1}(a_{k−1}x)^{1/2}. (B(z,r_k) lies in {ψ_g ≤ p_k+Δ_k/2} ⊂ {ψ_g ≤ p_{k−1}}; only for k = n, where Δ_n = 1/80 > Δ_{n−1}, a_{k−1} has to be read as a_{n−⌈n/10⌉}, which does not change the iteration below.) Together (g^− in the same way), for 1 ≤ k ≤ n+9:
(I.6) d/dt{∫χ_kg^++…} ≤ 𝒦Δ_k^{−2}(δ₂+a_{k−1}^{1/2})a_{k−1}+𝒦Δ_k^{−1}(a_{k−1}x)^{1/2}.
For k = 0: d/dt{…} ≤ 𝒦n‖u−u_g‖₂+κ𝒦n² ≤ 𝒦nδ₂, so a_1 ≤ 𝒦nTδ₂ ≤ κ^{ε/3}.
*Iteration.* a_k^*, X: suprema over [0,t] of a_k, x. ϵ := κ^{ε/10}. For k ≥ 2: a^*_{k+1} ≤ ϵa^*_{k−1}+𝒦TΔ_k^{−1}(a^*_{k−1}X)^{1/2}. Let X(t) ≥ X₀ := (2ϵ)^{n/8}, β_k := a_k^*/X. While β ≥ (𝒦Tn/ϵ)², two steps multiply β by ≤ 2ϵ; afterwards β_{k+1} ≤ 𝒦Tnβ_{k−1}^{1/2}. Hence β_n ≤ 𝒦(Tn)². The next 8 steps (Δ = 1/80) give β_{n+8} ≤ (𝒦T)²β_n^{1/16} ≤ 𝒦T³n^{1/8}. By (I.6) for k = n+9: x' ≤ 𝒦T³n^{1/8}X whenever X(t) ≥ X₀. So X(T) ≤ X₀exp(𝒦T⁴n^{1/8}) ≤ exp(−(n/8)(ε𝓛/10−1)+𝒦T⁴n^{1/8}) ≤ e^{−n}, if n := (𝒦T⁴)²+𝓛² (type 𝒦). As x ≥ ∫_{N_{3/4}}(g^++g^−) and g^± are κ^{−C}-Lipschitz, the claim follows. ∎
**I.7 The remaining statements of (b).** By the claim |Θ_out| ≤ κ𝒦 on N_{5/8}; |Θ_in| ≤ b; so |Θ| ≤ Cb on N_{5/8}, and as for w above |u−u_g| ≤ 𝒦b^{1/2} ≤ δ₁ on N_{9/16}. *Θ_in outside N_{1/4}:* let G ∈ C^∞ be nonincreasing, G = 1 on (−∞,3/16], G = 0 on [7/32,∞). B := b{κM(1+t)+G(|ψ_g|−Mδ₂t)} satisfies B_t+u·∇B+κΛB ≥ b{κM−Mδ₂G'+G'(u−u_g)·∇|ψ_g|−κ𝒦} ≥ 0 for M of type 𝒦, and B ≥ |η₀| at t = 0. So |Θ_in| ≤ B ≤ κb𝒦 outside N_{1/4} (Mδ₂T < 1/32).
*(7.6).* On N_{5/16} ω_e = 1, ψ_e = Ψ_e, u = ∇^⊥Λ^{−1}(χ_oΘ_out+ρ_o+Θ_in) = V_e+∇^⊥Λ^{−1}(Θ_in+ρ_o); |ρ_o| ≤ κ𝒦 since supp(1−χ_o) ⊂ N_{7/16}. On supp ω_e ⊂ N_{11/32} Ψ_e−ψ_g = Λ^{−1}(χ_oΘ_out−F(ψ_g)−r_g), where χ_oΘ_out−F(ψ_g) vanishes on N_{3/8} and has the L²-norm ≤ 𝒦b^{1/2}; the distance is ≥ 1/𝒦, so all derivatives are ≤ 𝒦δ. ∎ **Key lemma 1: PROVED** (from Lemmas 7.1, 7.2).

## II. Key lemma 2 (the thin layer at P)
**Lemma II (= Key lemma 2).** Let r₀ be of type 1/𝒦 and small, x_p of type 1/𝒦 and small depending on r₀; η₀, Θ_in, ζ = b−Θ_in, t₁ = 2𝓛/λ_s, T_s = 𝓛^{5/2} as in Key lemma 2, ‖∇Θ‖_∞ ≤ κ^{−2} on [0,T_s]. Then ∫_{0<x<r₀,|y|<r₀}ζ dz ≤ 𝒦κ^{2/3}b^{4/3} for t₁ ≤ t ≤ T_s.
λ := λ_s, r₃ := 𝓛²r₀ (small, type 1/𝒦), 𝓡 := {0 < x < r₃, |y| < r₃}; there Θ_in = b−ζ, 0 ≤ ζ ≤ b.
**II.0 Lower bounds for ∇ψ.** ψ_y = Λ^{−1}(Vψ_y), V = F'(ψ) lives on |ψ| ≥ 1, at a distance ≥ 1/𝒦 from the axes; λ_s = ∂_xψ_y(0) = ∫∂_xG_D(0,z')Vψ_y dz' ≥ c. The part of this integral over |y'| ≥ C'L log L is < c/2 for a large C' (decay e^{−c|y'|/L} of the kernel, ψ_y ≤ C log L), so ∫_{|y'|≤C'L log L}Vψ_y ≥ 1/𝒦; by the evenness of ψ about x = πL/2 half of it lies in x' ≤ πL/2. For |z|,|z'| ≤ C'L log L, x,x' ≤ πL/2 the kernel G_D of Λ^{−1} on D is ≥ xx'/𝒦 (L^{−C} is of type 1/𝒦). So ψ_y ≥ x/𝒦 for |z| ≤ L, x ≤ πL/2. In the same way (ψ_x = Λ^{−1}(Vψ_x), ψ_x is odd in y and odd about x = πL/2, positive for 0 < x < πL/2, y > 0) ψ_x sgn y ≥ |y|/𝒦 for x ≤ L/8, |y| ≤ 1.
**II.1 The velocity.** By (7.6) u = V_e+∇^⊥Λ^{−1}(Θ_in+ρ_o) near the axes, V_{e1} = −x(λ+O(𝒦r₃+𝒦δ)), V_{e2} = y(λ+O(𝒦r₃))+O(𝒦δ+𝒦x²) on 𝓡 (ψ_e is odd in x). Let θ_c be a smooth cut-off, 1 on 𝓡, 0 outside 2𝓡. For x > 0 Θ_in = bθ_c−ζθ_c+(1−θ_c)Θ_in; on ½𝓡 the velocity of the first and of the last term has |u₁| ≤ C(b/r₃)x. All parts of u[Θ_in] are ≤ Cb𝓛, |u[ρ_o]| ≤ κ𝒦 (I.5). As b𝓛 ≪ λb𝓛²: u₁ ≤ −0.9λx for b𝓛²/4 ≤ x ≤ r₃, |y| ≤ r₃. And |u−u_g| ≤ δ₁ on N_{9/16}.
**II.2 The equation for ζ.** ζ_t+u·∇ζ = κΛΘ_in. In ΛΘ_in(z) = ∫(Θ_in(z)−Θ_in(z'))k dz', k = 1/(2π|z−z'|³), the z' ∉ 𝒞 give ≤ Cb/x (x ≤ 1, z near the axes, far from the walls), and so do the z' ∈ 𝒞 with |z−z'| ≥ ½min(x,x'). So with k_s := k·1{|z−z'| < ½min(x,x')}
(II.1) ζ_t+u·∇ζ ≤ κ∫_𝒞(ζ(z')−ζ(z))k_s dz'+C₁κb/x (for x ≥ 1 with 𝒦 in place of 1/x).
**II.3 ζ away from the layer.** x_b(t) := max(x_pe^{−λt/2},b𝓛²). *ζ ≤ 𝒦κb/x+κ^{40} on {2x_b(t) ≤ x ≤ r₃, |y| ≤ r₃/2} for 0 ≤ t ≤ T_s.* Let N := 100𝓛, x̂ := min(x,1) (smoothed),
 B := b{κM(1+t)/x̂+(20(|ψ_g|+Mδ₁t))^N+(|y|/r₃)^N+exp(x−L/8+C₂t log L)+(x_b(t)/x)^N}, M of type 𝒦.
At t = 0 ζ ≤ B: ζ(0) > 0 only if x < x_p, or |ψ_g| ≥ 1/16, or x ≥ L/4, or |y| ≥ Y_w−x_p, and there B ≥ b. Where B < b: x > x_b(t), |y| < r₃, |ψ_g| < 1/20, x < L/8. There every term is nondecreasing along the flow, up to κ^{60}b: |u·∇|ψ_g|| ≤ 𝒦δ₁ ≤ Mδ₁; for |y| ≥ 𝒦δ₁ u₂ has the sign of y (II.0), and for |y| ≤ 𝒦δ₁ the third term is < κ^{60}; |u₁| ≤ C₂log L; u₁ < 0 (II.1 for x ≤ r₃, II.0 for x ≥ r₃), and (∂_t+u₁∂_x)log(x_b/x) ≥ −λ/2+0.9λ > 0 for x ≤ r₃ (for x ≥ r₃ the last term is < κ^{60}). The first term grows at least at the rate bκM/x̂. At a point where ζ touches B from below, the κ-terms in (II.1) are ≤ κ𝒦b/x̂: for |z−z'| ≤ x̂/(𝒦N) the second differences of B are ≤ 𝒦b|z−z'|²/x̂², for the other z' use 0 ≤ ζ ≤ b. So for M large of type 𝒦 ζ cannot cross B. On the set of the claim |ψ_g| ≤ 𝒦r₃² ≤ 1/50 and x−L/8+C₂T_slog L ≤ −𝓛^{2.9} (L = 𝓛³); so B ≤ 𝒦κb/x+κ^{40}. ∎
**II.4 The first moment.** X_c := κ^{1/3}b^{2/3}, c(t) := κ^{2/3}b^{1/3}(1+2C₁t), g := (ζ−c(t))_+. Since 𝒦κb/x ≤ 𝒦κ ≤ c(t) for x ≥ b𝓛², II.3 gives g = 0 on {2x_b(t) ≤ x ≤ r₃, |y| ≤ r₃/2}. For x ≥ X_c: c' = 2C₁κb/X_c ≥ C₁κb/x. As ζ(z')−ζ(z) ≤ g(z')−g(z) where ζ(z) > c, and g(z')−g(z) ≥ 0 where g(z) = 0, (II.1) gives in the sense of distributions
(II.2) g_t+u·∇g ≤ κ∫(g(z')−g(z))k_s dz'+C₁κ(b/x)1{x < X_c}.
Let w(y) := 1/cosh(y/r₀); |w'| ≤ w/r₀; for |y| ≥ r₃/2 w ≤ 2e^{−𝓛²/2}, so cutting off at |y| = r₃/2 costs only errors ≤ κ^{40}, which I omit. D(t) := ∫_{0<x<2x_p,|y|<r₃/2}g x w dz. Then
 D' ≤ ∫g(wu₁+xw'u₂)dz+κ∬(g(z')−g(z))k_s x w(y)dz'dz+C₁κb∫_{x<X_c}w dz.
*(1) Diffusion.* The last term is ≤ CκbX_c = Cκ^{4/3}b^{5/3}. By the symmetry of k_s the second one is κ∫g(z)∫(W(z')−W(z))k_s dz'dz with W = xw, and the inner integral is ≤ 𝒦 (first differences on the set where k_s is not even, second differences otherwise). So it is ≤ κ𝒦∫gw ≤ κ𝒦(bD)^{1/2}, by (II.3) below.
*(2) The strain.* ∫g w V_{e1} ≤ −0.98λD. The smooth parts of u₁ in II.1 give ≤ 0.01λD. In ∫gxw'V_{e2} the main term is −λ∫gxw(y/r₀)tanh(y/r₀) ≤ 0; the rest is ≤ r₀^{−1}(𝒦r₃²+𝒦δ+𝒦x_p²)D ≤ 0.02λD, if first r₀ (𝒦r₃² = 𝒦𝓛⁴r₀² ≤ 0.01r₀) and then x_p is small. The velocity u₂[Θ_in+ρ_o] gives ≤ (Cb𝓛/r₀)D ≤ 0.01λD.
*(3) The self-interaction.* It remains −∫g w u₁[ζθ_c]. Write ζθ_c = gθ_c+min(ζ,c)θ_c. |u₁[min(ζ,c)θ_c]|+|u₁[ρ_o]| ≤ 𝒦κ^{2/3}b^{1/3} by I.5; this gives ≤ 𝒦κ^{2/3}b^{1/3}∫gw ≤ 𝒦κ^{2/3}b^{1/3}(bD)^{1/2} ≤ 0.01λD+𝒦κ^{4/3}b^{5/3}. For the main part −u₁[f] = ∂_yΛ^{−1}f, with the kernel ∂_yG_x+(smooth part ≤ 𝒦xx'), G_x = N(x−x',y−y')−N(x+x',y−y'). The smooth part gives ≤ 𝒦D·∫gx ≤ 𝒦bx_p²D. ∂_yG_x is antisymmetric in z ↔ z', and |∂_yG_x| ≤ C min(r^{−2},xx'r^{−4}), r = |z−z'|. So
 ∬g(z)g(z')w(y)∂_yG_x = ½∬gg'(w(y)−w(y'))∂_yG_x ≤ (C/r₀)∬g g'(w(y)+w(y'))min(r^{−1},xx'r^{−3})dzdz' ≤ (Cb𝓛/r₀)∫gxw = (Cb𝓛/r₀)D ≤ 0.01λD,
because ∫g(z')min(r^{−1},xx'r^{−3})dz' ≤ Cbx𝓛 (r < x: ≤ Cbx; r > x: x' ≤ 2r).
*(4) Mass and moment.* For each y (∫g dx)² ≤ 2b∫xg dx, since 0 ≤ g ≤ b. So
(II.3) (∫gw dz)² ≤ C∫(∫g dx)²w dy·∫w dy ≤ CbD.
*Conclusion.* D' ≤ −0.8λD+𝒦κ^{4/3}b^{5/3}, D(0) ≤ 1. For t ≥ t₁ = 2𝓛/λ e^{−0.8λt} ≤ κ^{1.6} ≤ κ^{4/3}b^{5/3} (ε < 1/40). So D ≤ 𝒦κ^{4/3}b^{5/3} on [t₁,T_s], and there x_b = b𝓛² (as x_pe^{−λt₁/2} ≤ κ). As w ≥ ½ for |y| ≤ r₀: on x ≥ 2b𝓛² ζ ≤ 𝒦κb/x+κ^{40}, with the integral ≤ 𝒦κb; on x ≤ 2b𝓛² ζ ≤ c+g. By (II.3)
 ∫_{0<x<r₀,|y|<r₀}ζ ≤ 𝒦κb+c(t)·4b𝓛²r₀+C(bD)^{1/2} ≤ 𝒦κ^{2/3}b^{4/3}. ∎ **Lemma II: PROVED.**

## III. The way along x = 0 to the wall
ỹ := Y_w−y, O = (0,Y_w). Order of the parameters (all of type 𝒦 or 1/𝒦): L, Y_w, r₀, then R₀ (the radius used at O in part IV), ν, p_*, x_p, then κ. For r₀/2 ≤ y ≤ Y_w−R₀/32 let v(y) := ∂_xψ_g(0,y) ≥ 1/𝒦 (II.0, Lemma 7.1(c), symmetry near O), s(y) := ∫_{r₀/2}^y dy'/v (travel time), σ₀ := s(r₀) ≤ C, τ_O := s(Y_w−R₀/32) ≤ 𝒦₀(1+log(1/R₀)), 𝒦₀ independent of R₀; q₀ := λR₀², ν := 1/(100(1+τ_O)). T := T_s+2τ_O+2 (type 𝒦) is the final time; assume ‖∇Θ‖_∞ ≤ κ^{−2} on [0,T].
**III.1 The tube.** 𝒯 := the part of {0 < ψ_g < 2q₀, r₀/2 ≤ y ≤ Y_w−R₀/32} at the y-axis. Since ψ_g = xv(y)+O(𝒦x³) (near O ψ_g = λxỹ(1+O(𝒦R₀²))), x ≤ 𝒦₀R₀ on 𝒯. ∂_xψ_g is even in x and |u−u_g| ≤ δ₁. So on 𝒯 |u₂/v(y)−1| ≤ 𝒦₀R₀²+𝒦δ₁ ≤ ν, if R₀ is small.
**III.2 ζ outside the layer.** Let p_* ≤ q₀/8, x_p ≤ p_*/𝒦, x_p ≤ R₀/64. *Claim: ζ ≤ 𝒦κb+κ^{40} on {z ∈ 𝒯 : p_*/2 ≤ ψ_g ≤ q₀, ỹ ≥ R₀/16} if t ≤ T and s(y) ≥ (1+ν)(t−T_s)_++σ₀+1; for t ≤ T_s also if s(y) ≤ σ₀+1.* The last part is II.3 (ψ_g ≥ p_*/4 implies x ≥ 2x_p, and s(y) ≤ σ₀+1 implies y ≤ r₃/2 = 𝓛²r₀/2). For the first part compare ζ on 𝒯 with
 B₂ := b{κM(1+t)+((ψ_g+Mδ₁t)/(2q₀))^N+min(1,((p_*/4)/(ψ_g−Mδ₁t)_+)^N)+e^{N[(1+ν)(t−T_s)−s(y)+σ₀]}+(R₀/(32ỹ))^N}.
The upper end ỹ = R₀/32 of 𝒯 needs no condition, since B₂ ≥ b there. *t = 0:* where B₂ < b: ψ_g > p_*/4, so x > x_p, and ỹ ≥ R₀/32 > x_p, x < 1: ζ(0) = 0. *Lower strip r₀/2 ≤ y ≤ r₀:* II.3 for t ≤ T_s; for t > T_s the fourth term is ≥ 1. *Along the flow* all terms are nondecreasing where B₂ < b: |u·∇ψ_g| ≤ 𝒦δ₁ ≤ Mδ₁; (∂_t+u·∇)[(1+ν)(t−T_s)−s(y)] = 1+ν−u₂/v ≥ 0; ỹ decreases. The κ-terms in (II.1) are ≤ κ𝒦b at a touching point (x ≥ p_*/𝒦 there). So ζ ≤ B₂ for M of type 𝒦. ∎
**III.3 Mass balance.** Let ω ∈ C^∞(ℝ) be nondecreasing, 0 on (−∞,0], 1 on [1,∞); ϖ(q) = 1−ω(2q/p_*−1) (1 for q ≤ p_*/2, 0 for q ≥ p_*); and
 W(z,t) := ϖ(ψ_g)·ω((t−t₁)/(1+ν)−s(y))·ω((s(y)−e(t))/σ₀)·ω(16ỹ/R₀−1) on 𝒯, m(t) := ∫_𝒯ζW dz,
where e(t) := 0 for t ≤ T_s, e(t) := σ₀+1+(1+ν)(t−T_s) for t > T_s. m(t₁) = 0. At t = T_s W, and so m, jumps downwards. (∂_t+u·∇)W has the following parts. Second factor: ω'·(1/(1+ν)−u₂/v) ≤ 0. Fourth factor: ≤ 0, as u₂ > 0. Third factor for t > T_s: ω'σ₀^{−1}(u₂/v−(1+ν)) ≤ 0. Third factor for t ≤ T_s: ≤ 𝒦 and supported in {x < r₀, r₀/2 ≤ y ≤ r₀}, where Lemma II holds (t ≥ t₁): contribution ≤ 𝒦κ^{2/3}b^{4/3}. First factor: |ϖ'(ψ_g)u·∇ψ_g| ≤ 𝒦δ₁, supported in {p_*/2 ≤ ψ_g ≤ p_*, s(y) ≥ e(t)}, where ζ ≤ 𝒦κb+κ^{40} by III.2. Diffusion: ζ_t+u·∇ζ = κΛΘ_in, and W1_𝒯, extended oddly in x, has a total variation ≤ 𝒦; Lemma P: ≤ κb𝒦. So m' ≤ 𝒦κ^{2/3}b^{4/3} (note κb ≤ κ^{2/3}b^{4/3}), and
(III.1) m(t) ≤ 𝒦κ^{2/3}b^{4/3} for t₁ ≤ t ≤ T.
**III.4 Result.** Let α(t) := b^{−1}∫ζ over {0 < x < R₀/4, R₀/8 < ỹ < R₀/4}. There ψ_g ≤ q₀. For t ∈ I_O := [t₁+(1+ν)(τ_O+1),T_s+(s(Y_w−R₀/4)−2σ₀−1)/(1+ν)] W = 1 on the part with ψ_g ≤ p_*/2, and III.2 applies to the other part. Hence α(t) ≤ 𝒦κ^{2/3}b^{1/3}, t ∈ I_O. As ντ_O ≤ 1/100 and τ_O−s(Y_w−R₀/4) ≤ C, |I_O| ≥ T_s−t₁−C ≥ ½𝓛^{5/2}. ∎

## IV. The wall
Let Q = {x,ỹ > 0}, z = (x,ỹ) measured from O, ϑ(x,ỹ,t) := −Θ_in(x,Y_w−ỹ,t), ũ := (u₁,−u₂). The reflection y ↦ ỹ changes the sign of ∇^⊥, so in these coordinates ũ is ∇^⊥Λ^{−1} of −Θ, ϑ_t+ũ·∇ϑ+κΛϑ = 0, ϑ is odd in x and in ỹ, |ϑ| ≤ b, −b ≤ ϑ ≤ 0 on Q near O, d = 1+ϑ/b = ζ/b.
**IV.1 Statement 7 applies** on I_O with the radius R₀ and with Λ₇ := C𝓛 in the role of its 𝓛, X := C_*Λ₇b/λ. ‖∇ϑ‖_∞ ≤ κ^{−C} ≤ e^{Λ₇}b/X (I.5), CX ≤ R₀ ≤ e^{Λ₇}X. (H1) is clear. (H2): E = ũ−b(U−W[d1_{Q₀}]) is the velocity of V_e, of Θ_in outside B(O,R₀), and of ρ_o. By (7.6), and since ψ_e is odd about the wall, the first one is (λx,−λỹ)(1+O(𝒦R₀+𝒦δ)); the second one has |E₁| ≤ C(b/R₀)x, |E₂| ≤ C(b/R₀)ỹ for |z| ≤ R₀/2 (symmetries); the third one is ≤ κ𝒦 ≤ 0.01b =: τ. So (H2) holds. (3.4), with s = the left end of I_O, and III.4 give for t in the right half I₁ of I_O (t−s ≥ ¼𝓛^{5/2} ≫ Λ₇²/λ):
(IV.1) a(t) = ∫_{0<x,ỹ<X}d ≤ C{e^{−c₀λ(t−s)/Λ₇}Λ₇R₀²+Λ₇²·𝒦κ^{2/3}b^{1/3}+κΛ₇³R₀/λ+e^{−Λ₇/3}X²} ≤ 𝒦κ^{2/3}b^{1/3}, |I₁| ≥ ¼𝓛^{5/2}.
**IV.2 Statement 8 applies** on I₁ with X in the role of R₀. The far field is E' = E+b∫_{Q₀∖Q_X}V(·,z')(1−d')dz'; by (K6) E'₁ ≥ −τ, E'₂ ≤ τ, and |E'| ≤ 2λX+τ+b ≤ C𝓛b on Q_{X/8}. h₀ := a^*/X with a^* := 𝒦κ^{2/3}b^{1/3} from (IV.1), so h₀ = 𝒦κ^{2/3}b^{−2/3} (X = 𝒦b). h₀ ≥ (κ/b)X(1+log⁺(‖∇ϑ‖_∞X/b)), Λ₀ = 2+log(X/h₀) ∈ [𝓛/2,𝓛], K = C(Λ₀+C𝓛)^C ≤ 𝓛^C, h₀ ≤ X/K, |I₁| ≥ 3X/b (= 3C_*Λ₇/λ ≤ C𝓛). So there are ρ ≤ h₀K^{C log Λ₀} ≤ h₀exp(C(log 𝓛)²) and I' ⊂ I₁ with u₁(ρ,0,t) ≥ 0.01b for t ∈ I'.
*Length of I'.* In the proof of Statement 8 replace x_* = (200K₂)² by (10⁵K₂Λ₀²)². Then the last x_J is ≥ 10⁵K₃Λ₀², ρ = L_J(20/x_J)^{1/2}, and |I'| ≥ 3L_J/b = 3ρ(x_J/20)^{1/2}/b ≥ 200Λ₀ρ/b; the bound for ρ keeps its form. So
(IV.2) ρ ≤ 𝒦κ^{2/3}b^{−2/3}, |I'| ≥ 200Λ₀ρ/b, u₁ ≥ 0.01b at the point (ρ,Y_w) for t ∈ I'.

## V. Statement 9′: PROVED (level 2)
Let ε ∈ (0,1/40), b = κ^ε. Torus: periods 2πL in x and 4Y_w in y (4Y_w ∈ 2πLℕ if one wants a square lattice). Θ₀ := F(ψ_g)+η₀, η₀ as in Key lemma 2 with r₀, x_p from III. F(ψ_g) and η₀ have disjoint supports, so |Θ₀| ≤ 1; ‖∇Θ₀‖_∞ ≤ 𝒦 ≤ κ^{−ε}. T ≤ 𝒦 ≤ κ^{−ε}.
**Case 1: ‖∇Θ(t)‖_∞ > κ^{−2} for some t ≤ T.** The proof of Reduction A gives times t' ≤ T with N(t') ≥ ½κ^{−2}, N'(t') ≥ 0, at which (9.1) holds: at every maximum point z of |∇Θ(t')|, with e = ∇Θ/|∇Θ|, −e·∂_eu(z,t') ≥ c₁κN(t') ≥ ½c₁κ^{−1} ≥ κ^{−2/3+4ε}. This is (A).
**Case 2: ‖∇Θ‖_∞ ≤ κ^{−2} on [0,T].** Then I–IV apply. ℓ := {y = Y_w}, e := (0,1). Θ is odd about ℓ, so Θ = 0 and u₂ = 0 on ℓ for all times, and u₁ is even about ℓ; hence on ℓ ∂_xu₂ = ∂_yu₁ = 0, and ∇u is diagonal with the entries (a,−a), a = ∂_xu₁. By (IV.2) ρ ≤ 𝒦κ^{2/3−2ε/3} ≤ κ^{2/3−ε}, and |I'| ≥ 200Λ₀ρ/b ≥ 100𝓛ρκ^{−ε} ≥ log(1/κ)·ρκ^{−ε}, I' ⊂ [0,T]. As u₁ = 0 at O, for every t ∈ I' there is a point z = (x,Y_w), 0 < x < ρ, with
 a ≥ 0.01b/ρ ≥ 0.01κ^{ε}κ^{−2/3+2ε/3}/𝒦 = κ^{−2/3+5ε/3}/𝒦 ≥ κ^{−2/3+4ε}.
This is (B), and z is even within the distance ρ of the corner O. ∎
**Remarks.** 1. Statement 9 in its first form (any unit vector e) follows: in both cases −e·∂_eu ≥ κ^{−2/3+4ε} at some point and time.
2. *What is level 2:* the flow with walls, the data η₀, the splitting Θ = Θ_out+Θ_in, the scales L, T_s, t₁, the formulation of Key lemmas 1 and 2, and Lemmas 7.1, 7.2, which I use as given facts. Lemma 7.4 and (7.6) on the cylinder are not used: Part I proves what is needed on the flow with walls. *What is my own:* all proofs in I–V.
3. *The exponent 2/3* comes from II.4: the moment D gains κbX_c by diffusion, the mass is ≤ (bD)^{1/2}, and the cut-off level is c = κb/X_c on a strip of width ≈ b.
4. *Facts quoted without proof in I–V:* Lemmas 7.1, 7.2; positivity and the maximum principle for the linear equation on 𝒞; (CC); the regularity fact (REG); Sobolev embedding and the L²-boundedness of Riesz transforms; Statements 5–8 of this report, with their proofs above.
5. *Checks.* Parts I–V were read a second time line by line after they were written; this led to the exact exponent in Lemma II (the first version had b instead of b^{4/3}) and to the correction of II.0. No computer check was made for I–V.

**End of the work: Wed Dec 30 09:07:24 AM PST 2026.**
