Curated by Paata Ivanisvili

# N162, part B10: blind reconstruction of Claims 1–4 (true Leja sequences, tau = 1)

Started: Wednesday 30 December 2026, 2:06 PM PT. Input: `blind_inputs/n162_B10.md` (md5 8102a0f0..., confirmed). Allowed and used: my own report on B9 (`n162_B9_blind_reconstruction.md`, md5 1283498d...), called [B9] below.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Claim 1 (finite version, every Leja sequence with first point x_0) | PROVED – Sections 3–7 | 1 |
| Claim 2 (one continuum) | PROVED – Section 8 | 1 |
| Claim 3 (comb with infinitely many teeth) | PROVED, in a stronger form: a⁴ in place of a², a_1 absolute, u ≥ 0 not needed – Section 2 | 1 |
| Claim 4 (kernels on Z) | PROVED, and π_s > 0 for all s > 0; the positivity uses a few numerically computed constants (not interval arithmetic) – Section 1 | 1 |

No level 2 request was made. The attempts to refute the claims are listed in Section 10.

## Material used
- The statements file. Claims 3 and 4 were a strong hint: they show that the tips of teeth and a discrete balayage are to be used. So for Claims 1 and 2 this reconstruction had more help than the one of B9.
- My own report [B9] (allowed). Its Sections 2, 3 and the scheme of its Proposition 5 are used here; through it also the lemmas (Q1)–(Q3) of the published paper on the totally disconnected example.
- Not opened: constructor_B9.md, constructor_B10.md, the audit folders, `targets/leja-general-3` (shared folder and repository), other reports on N162.

## Working notes (history only; the proofs are Sections 1–8)
### Step notes (saved 02:15 PM PT)
(M1) *Attempt to refute Claim 4 (numerically):* the Fourier series of kappa is k(q) = -gamma-(psi(q)+psi(1-q))/2, q = theta/(2 pi), k >= log 4 > 0. rho has the Fourier series 1-1/(Lambda k), Lambda = mean of 1/k = 0.4416. rho(1..5) = 0.3547, 0.0547, 0.0255, 0.0143, 0.0092, all positive up to 40; pi_s(j) > 0 for all tested s (0.05 to 20) and j <= 40. So Claim 4 looks true.
(M2) *Meaning of Claims 3, 4.* In the coordinate Z = log f of [B9] put teeth on K: K_a = {|f| <= e^{-a}} together with the arcs f in [e^{-a},1]. The tips are exactly the zeros of the first polynomial. Then a true Leja sequence takes exactly the tips. Claim 4 gives a random walk on the lattice: at visited tips the potential is the rho-average of its values (plus a positive term), so it is >= 0 if it is >= 0 at the unvisited tips.
(M3) *Plan for Claims 1, 2.* Let y be a maximum point of |w_t| on K_a that is not an unvisited tip. (i) Window of a^2 teeth with visited and unvisited teeth: impossible by Claim 3 and compactness. (ii) Window with unvisited teeth only: impossible, because outside K log|w_t| grows like t times the Green function, and inside it is almost constant near y (harmonic continuation). (iii) So all teeth in the window are visited. Then Harnack at larger scales gives a point off E where the potential is known up to C, as in Step 1 of Proposition 5 of [B9], and the steps "growth, far sites, exhaustion, almost constant" of [B9] apply.

### Step notes (saved 02:31 PM PT)
(M4) *Claim 4, proof idea.* kappa(m) = integral over (0,1) of (cos 2 pi m q - 1) k(q) dq. This gives both identities at once. Positivity of rho: shift the contour; 1/k has a cut (positive density) and one pole on Re q = 1/2, whose contribution is small. Positivity of pi_s: for 0 < s <= 5 from rho(j) >= c/j^2 (this also gives s < 2, not claimed but useful); for s >= 5 from the positivity of the harmonic function P(Z) = integral of e^{xu} cos(yu)/(u k(u)) du on the line Re Z = -5 (convexity, Polya).
(M5) *Claim 3, proof idea.* Let b_+, b_- >= 0 be the slopes of V at x -> +infinity, -infinity, d = b_+ + b_-. Green's identity gives: V_i = sum rho(m)V_{i+m} - 1_{i in sigma}/Lambda + d/Lambda. So V >= 0 on the whole lattice (recurrent walk). On the teeth u = sum pi_s V - log(1-e^{-s}) sum_{E} pi_s + s b_- > 0. On the line Re Z = -a: u >= sum p V - 2e^{-a}(1-d), and the first sum is >= c a^{-C}(1-d). d = 1 is impossible if E is not empty. The hypothesis u >= 0 is not needed. At the tips the derivative of u along the tooth is >= (1-d)/2 > 0; this is needed for exact Leja points.
(M6) *Maximum points y of |w_t| on K_a that are not unvisited tips (a = large constant).* (E1) visited and unvisited teeth within a^4: Claim 3 and compactness. (E2) nearest visited tip at a distance R, a^4 <= R <= M^c: Taylor expansion, the condition |w_t| <= max inside K forces a large slope towards the tips. (E3) no zero of w_t within M^c: Hopf lemma for a function with moderate doubling; if the doubling index is larger than M^3, log|w_t| is constant up to exp(-c M^2), which is impossible near the next zero. So all teeth near y are visited. (E4) Harnack then shows that there is no unvisited tip up to a macroscopic distance, and gives the point z_b of Step 1 of Proposition 5 in [B9].

### Step notes (saved 02:47 PM PT): design for Claims 1 and 2
(M7) *Difficulty.* If the arcs of the comb are thin, the two sides of an arc are far apart in units of the tooth spacing, and one side can be visited while the other is not. Then a second point could come too early. *Way out:* a **fat comb** E (closed Jordan domain with smooth boundary, arcs of a relative thickness that depends on p only). Then inside and outside of K are both accessible with Harnack constants that depend on p only.
(M8) *Regularity of the tips.* Use Faber polynomials of E instead of Fekete polynomials: log|f| = N g_E - 2T + beta + tiny. So the curve |f| = 1, which contains all tips, is almost straight on every scale below c r.
(M9) *Windows without zeros of w_t (E3).* A - V >= 0 is harmonic inside K. If it is extremely small near y, it is extremely small everywhere inside K (Harnack chain of length C M in the fat domain), also near the first point x_0. But x_0 is a zero of w_t: contradiction. This is why the first point is prescribed as a tip.
(M10) *Claim 2.* Iterate with K~ = a level set of the Green function around the previous set (again a Jordan domain), and use the stability of all Leja sequences with a given first point.
Status: Claims 3, 4 are written up; Claims 1, 2: all steps are clear, text follows.


# Proofs

## 1. Proof of Claim 4

ψ_0 is the digamma function, γ Euler's constant. For 0<q<1 let
 k(q) = −γ−½(ψ_0(q)+ψ_0(1−q)) = ½Σ_{n≥0}[1/(n+q)+1/(n+1−q)−2/(n+1)] = 1/(2q)+q²Σ_{n≥1}1/(n(n²−q²)),
extended with period 1, and 𝖪 = 1/k (𝖪 = 0 at the integers). k is symmetric about ½ and decreasing on (0,½], so k ≥ k(½) = log 4. 𝖪 is continuous, C² on [0,1], and 𝖪(q) = 2q+O(q⁴) at 0. Let Λ = ∫_0^1𝖪 dq = 0.4416… . Even sequences π and their Fourier series π̂(q) = Σπ(j)cos 2πjq are used.

**(1.1)** κ(m) = ∫_0^1(cos 2πmq−1)k(q)dq for all m∈ℤ. *Proof.* Let m ≠ 0 and T∈ℕ. Then ∫_0^T(cos 2πmu−1)du/u = ∫_0^1(cos 2πmq−1)·½Σ_{n<T}(1/(n+q)+1/(n+1−q))dq = ∫_0^1(cos 2πmq−1)k_T(q)dq−Σ_{n≤T}1/n, where k_T → k. The left side is −log(2π|m|)−log T−γ+o(1), by −log x = ∫_0^∞(cos xu−e^{−u})du/u. ∎

**(1.2)** If Σ|π(j)|log(2+|j|)<∞ and Σπ(j) = 1, then Σ_jπ(j)κ(j−l) = ∫_0^1(π̂(q)cos 2πlq−1)k(q)dq (Fubini, k>0).

**The weights ρ.** Let ρ̂ = 1−𝖪/Λ. Its coefficients satisfy ρ(0) = 0, ρ(j) = O(j^{−2}) and Σρ(j) = ρ̂(0) = 1. By (1.2) and (1.1) Σ_jρ(j)κ(j−l) = ∫_0^1[(k−Λ^{−1})cos 2πlq−k]dq = κ(l)−Λ^{−1}1_{l=0}.
*Positivity.* For j ≥ 1, ρ(j) = −Λ^{−1}∫_0^1e^{2πijq}𝖪(q)dq. We move the path to Im q → ∞. For q = a+ib, 0<a<1, b>0, Im k(q) = (b/2)Σ_n[1/((n+1−a)²+b²)−1/((n+a)²+b²)] is <0 for a<½ and >0 for a>½. So zeros of k lie on a = ½ only. There k(½+it) = −F(t), F(t) = Σ_n[1/(n+1)−(n+½)/((n+½)²+t²)], which increases from −log 4 to ∞. So there is exactly one zero t_0>0, and it is simple. On the vertical sides k(it) = −𝓡(t)−i/(2t) and k(1+it) = −𝓡(t)+i/(2t) with 𝓡(t) = Σ_{n≥1}t²/(n(n²+t²)) ≤ ζ(3)t². The residue theorem gives
 (1.3) Λρ(j) = I_j−(−1)^j(2π/F′(t_0))e^{−2πjt_0}, I_j = ∫_0^∞4t e^{−2πjt}/(1+4t²𝓡(t)²)dt.
For odd j this is positive. Numerically t_0 = 0.6375…, 2π/F′(t_0) = 3.327. For even j the quotient of I_j and e^{−2πjt_0} is at least ∫_0^{t_0}4te^{2πj(t_0−t)}/(1+4t²𝓡²)dt, which increases with j; for j = 2, multiplied by e^{−4πt_0}, it is ≥ 0.025, while (2π/F′(t_0))e^{−4πt_0} = 0.0011. So ρ(j)>0 for all j ≠ 0. *Size:* I_j ≥ 1/(π²j²)−16ζ(3)²·7!/(2πj)⁸, so for j ≥ 3, j²ρ(j) ≥ 0.998/(π²Λ) > 0.22; and ρ(1) = 0.3547, 4ρ(2) = 0.2186. Hence
 (1.4) ρ(j) ≥ 0.21/j² and ρ(j) ≤ C/j² (j ≠ 0).

**The weights π_s, s>0.** Let ε_s = −log(1−e^{−s}) = κ_s(0), G_s(l) = −½log(s²+4π²l²), E_s(q) = ½Σ_{n≥0}[e^{−s(n+q)}/(n+q)+e^{−s(n+1−q)}/(n+1−q)]. As in (1.1), G_s(l) = ∫_0^1(cos 2πlq−1)E_sdq−log s and ∫_0^1(E_s−k)dq = −log s. E_s−k is C² on [0,1]. Let π̂_s = E_s/(k+ε_s). This is continuous, C² on [0,1], and π̂_s(0) = 1; so π_s(j) = O(j^{−2}), Σπ_s = 1. By (1.2)
 Σ_jπ_s(j)κ_s(j−l) = ∫[(E_s−ε_sπ̂_s)cos 2πlq−k]dq+ε_sπ_s(l) = ∫(E_scos 2πlq−k)dq = G_s(l).
*Positivity.* We show π_s(j)>0 for all j and all s>0 (Claim 4 needs s ≥ 2). Since ε_s𝖪 = ε_sΛ(1−ρ̂), the function 1/(1+ε_s𝖪) = r̂_s with r_s = Σ_{n≥0}(ε_sΛ)^n(1+ε_sΛ)^{−n−1}ρ^{*n}, a strictly positive sequence with sum 1.

*(a) 0<s≤4.* Let H_s = κ_s−G_s. Then H_s(0) = log(s/(1−e^{−s})) > 0 and 0 < H_s(l) = ½log(1+s²/(4π²l²)) ≤ s²/(8π²l²) for l≠0, and Ĥ_s = k+ε_s−E_s. So π̂_s = 1−Ĥ_s/(k+ε_s), that is π_s = δ_0−Q_s*H_s with Q̂_s = 1/(k+ε_s) = (1−r̂_s)/ε_s. Hence Q_s(j) = −r_s(j)/ε_s ≤ −Λρ(j)/(1+ε_sΛ)² for j≠0 and 0<Q_s(0) ≤ Λ/(1+ε_sΛ). For j≠0 all terms −Q_s(j−l)H_s(l), l≠j, are positive, so
 π_s(j) ≥ −Q_s(j)H_s(0)−Q_s(0)H_s(j) ≥ (Λ/(1+ε_sΛ))·[ρ(j)H_s(0)/(1+ε_sΛ)−s²/(8π²j²)].
By (1.4) this is positive if 0.21·8π²H_s(0) > s²(1+ε_sΛ). On (0,4] the quotient of the two sides is ≥ 1.44 (minimum at s = 4). And π_s(0) ≥ 1−Q_s(0)H_s(0) ≥ 1−0.62.

*(b) s≥4.* We have π̂_s = p̂_s·r̂_s with p̂_s = E_s𝖪, so it suffices that p_s(j)>0. Unfolding the sum in E_s,
 (1.5) p_s(j) = P(−s+2πij), P(−s+iy) = ∫_0^∞e^{−su}cos(uy)𝖪(u)u^{−1}du.
P is harmonic in {Re<0} and bounded in {Re ≤ −1}. By Poisson's formula it is enough to show P(−4+iy)>0 for all y∈ℝ. Let h(u) = 𝖪(u)/u and g = e^{−4u}h. On (0,1): h decreases from 2 to 0, h(½) = 1.4427, and h″−8h′+16h ≥ 18 (the minimum is 20, at u = 1), so g″ ≥ 18e^{−4u}. For u>1 we use 𝖪 ≤ 0.7214, |𝖪′| ≤ 2, |𝖪″| ≤ 8.76. If |y| ≤ π/2, the integral over (0,½) is ≥ cos(π/4)·1.4427·(1−e^{−2})/4 > 0.22, the one over (½,1) is ≥ 0, and the one over (1,∞) is ≤ 0.003 in modulus. If |y| ≥ π/2, two integrations by parts give
 ∫_0^1g cos(uy)du = y^{−2}[∫_0^1g″(u)(1−cos uy)du−g′(1−)(1−cos y)] ≥ (18/y²)[(1−e^{−4})/4−4/(16+y²)−e^{−4}(16+y²)^{−1/2}] ≥ 0.44/y²,
and in the same way |∫_1^∞g cos(uy)du| ≤ 0.22/y². So P(−4+iy) ≥ c/(1+y²) with c>0. ∎

*Remark on numerics.* The numbers Λ, t_0, F′(t_0), I_2 and the bounds for 𝖪, 𝖪′, 𝖪″, h″−8h′+16h were computed in floating point arithmetic on fine grids for explicit smooth functions. All inequalities have a margin of at least 4 per cent. They are not certified by interval arithmetic.

*Consequence.* By Poisson's formula, for s ≥ 5
 (1.6) c·s/(s²+y²) ≤ P(−s+iy) ≤ C·s/(s²+y²).

## 2. Proof of Claim 3

I prove slightly more. *It suffices that E ≠ ∅ and that σ contains some l with |2πl−y_0| ≤ a⁴; the hypothesis u ≥ 0 is not needed, and a_1 is absolute. Moreover, at every tip 𝓏_l, l∈σ, the derivative of u in the direction of the tooth is positive:* (2.6).

**Notation.** 𝓏 = x+iy. V_i = V(𝓏_i) for i∈E, and V_l as in the claim for l∈σ. V is subharmonic in ℂ with a unit mass at each 𝓏_l, l∈σ. V+C_0 is positive and harmonic for |x|>1. By Herglotz there are b_± ≥ 0 with V(x+iy) = b_+(x−1)+∫P_{x−1}(y−t)V(1+it)dt for x>1 (P_x is the Poisson kernel), ∫|V(1+it)|(1+t²)^{−1}dt<∞, and the same for x<−1 with b_−. Let d = b_++b_−. By Harnack's inequality near the axis, Σ_j|V_j|/(1+j²)<∞ and
 (2.1) ∫_{|x|≤1, R<|y|<4R}|V|(1+1/dist(𝓏,2πiℤ))dA = o(R²), ∫_{|y|<R}|V(x+iy)|dy ≤ CR² for 1≤|x|≤R.

**Lemma 2.1.** Let p be a real sequence with p(j) = O(j^{−2}), Σp(j) = 1. Let p^(u) = Σp(j)e^{−2πiju} be C² between the integers with p^(u) = 1−iy_*u−ϑu+O(u²) for u↓0. Let 𝓏_* = −s+iy_* with s>0, or 𝓏_* = 0 (s=y_*=0) and p(0) = 0. Let N = log|𝓏−𝓏_*|−Σ_jp(j)log|𝓏−𝓏_j|, N_l = lim_{𝓏→𝓏_l}(N+p(l)log|𝓏−𝓏_l|), but N_0 = lim_{𝓏→0}(N−log|𝓏|) if 𝓏_* = 0. Suppose Σ_l|N_l|<∞. Then
 (2.2) V(𝓏_*) = Σ_jp(j)V_j+Σ_{l∈σ}N_l+½[(ϑ−s)b_++(ϑ+s)b_−] (with V_0 instead of V(𝓏_*) if 𝓏_* = 0).
*Proof.* From log|x+iy| = −∫_0^∞(e^{−u|x|}cos uy−e^{−u})du/u we get N = −∫_0^∞e^{−u|x|}Re[e^{iuy}(e^{∓us−iuy_*}−p^(u))]du/u for x>0 (sign −) and x<−s (sign +). The bracket is (ϑ−s)u+O(u²) and (ϑ+s)u+O(u²). Two integrations by parts, also at the integers, give N = α_±|x|/|𝓏|²+O(|𝓏|^{−2}) for |x|≥1+s, with α_+ = s−ϑ and α_− = −(s+ϑ), and ∇N = ∇(α_±|x|/|𝓏|²)+O(|x|^{−1}|𝓏|^{−2}). For |x| ≤ 1+s and |𝓏| large |N|+|∇N| ≤ C|𝓏|^{−2}(1+1/dist(𝓏,2πiℤ)). Let χ_R(𝓏) = χ(|𝓏|/R), χ = 1 on [0,1], χ = 0 on [2,∞). Green's formula for V and χ_RN (with small discs about the singularities removed) gives
 V(𝓏_*)−Σ_jχ_R(𝓏_j)p(j)V_j−Σ_{l∈σ}χ_R(𝓏_l)N_l = −(1/2π)∫V(2∇χ_R·∇N+NΔχ_R)dA.
On the right side |∇χ_R| ≤ C/R, |Δχ_R| ≤ C/R². By (2.1) the part |x| ≤ 1+s and the error terms contribute O(R^{−3})(o(R²)+R²log R) → 0. The Poisson part of V is o(R³) in L¹(|𝓏|<2R), so it contributes o(1). There remains V = b_±|x|, N = α_±|x|/|𝓏|². By Green's formula in the half-planes, where both functions vanish on the axis, this is −½(α_+b_++α_−b_−). ∎

**Three identities.** Let ε_𝓏 = −log|1−e^𝓏|.
(2.3) V(𝓏_j−s) = Σ_iπ_s(i)V_{j+i}−ε_sΣ_{i: j+i∈σ}π_s(i)+s·b_− for all s>0, j∈ℤ.
(2.4) V(𝓏_*) = Σ_jp(j)V_j+(s−ε)b_−−εb_+ for 𝓏_* = −s+iy_*, s>0, with p(j) = P(𝓏_*−𝓏_j), ε = ε_{𝓏_*}.
(2.5) V_i = Σ_mρ(m)V_{i+m}−Λ^{−1}1_{i∈σ}+d/Λ for all i∈ℤ.
*Proof.* (2.3), j=0: p = π_s, ϑ = s because E_s/(k+ε_s) = (1/(2u)−s/2+ε_s+O(u))/(1/(2u)+ε_s+O(u²)) = 1−su+O(u²), and N_l = −G_s(l)+Σ_jπ_s(j)κ(j−l) = −ε_sπ_s(l) by Claim 4. (2.4): as in Section 1, p^(u) = 𝖪(u)·½Σ_ne^{−s|n+u|−i(n+u)y_*}/|n+u| and Σ_jp(j)κ(j−l) = −log|𝓏_*−𝓏_l|; so N_l = 0, and p^(u) = 1−iy_*u−(s−2ε)u+O(u²), because Σ_{n≥1}e^{−sn}cos(ny_*)/n = ε. (2.5), i=0: p = ρ, s = 0, ϑ = 2/Λ, and by Claim 4 N_l = −κ(l)+κ(l) = 0 for l≠0, N_0 = Σρ(j)κ(j) = −1/Λ. ∎

**Proof of Claim 3.** *Step 1: V_i ≥ 0 for all i∈ℤ.* Let X_n be the random walk on ℤ with the step law ρ. It is irreducible, and recurrent because ∫_0^1dq/(1−ρ̂(q)) = Λ∫k dq = ∞. For i∈E, (2.5) gives V_i ≥ Σρ(m)V_{i+m}, and V_i ≥ −C_0. So V(X_{n∧τ}), τ = the hitting time of σ ≠ ∅, is a supermartingale that is bounded from below, and V_i ≥ E_iV(X_τ) ≥ 0.
*Step 2: d<1.* If d ≥ 1, then by (2.5) V_i ≥ Σρ(m)V_{i+m} for all i, with strict inequality for i∈E. So V ≥ 0 is superharmonic for a recurrent irreducible walk, hence constant. Then E = ∅, a contradiction.
*Step 3: the teeth.* By (2.3) and Step 1, for all j∈ℤ and s>0
 u(𝓏_j−s) = V(𝓏_j−s)+ε_s = Σ_iπ_s(i)V_{j+i}+ε_sΣ_{i: j+i∈E}π_s(i)+s·b_− > 0, since π_s>0, ε_s>0, E≠∅.
*Step 4: the line.* Let 𝓏_* = −a+iy_*, |y_*−y_0| ≤ 1, a ≥ 5. By (2.4) u(𝓏_*) = V(𝓏_*)+ε = Σ_jp(j)V_j+ε(1−d)+a·b_− ≥ Σ_jp(j)V_j−2e^{−a}(1−d). Let l∈σ, |2πl−y_0| ≤ a⁴. By (1.6) and (1.4) p(j) ≥ ca/(a²+(y_*−2πj)²) ≥ c′a^{−7}/(j−l)² ≥ c″a^{−7}ρ(j−l) for j≠l. By (2.5) at l, Σ_jp(j)V_j ≥ c″a^{−7}Σ_mρ(m)V_{l+m} = c″a^{−7}(V_l+(1−d)/Λ) ≥ c‴a^{−7}(1−d). For a ≥ a_1 this is larger than 2e^{−a}(1−d), and d<1. So u(𝓏_*)>0. ∎

**(2.6)** For l∈σ, (d/ds)u(𝓏_l−s)|_{s=0} = ½(1−b_++b_−) ≥ ½(1−d) > 0. *Proof.* V(x+iy)−V(−x+iy) is harmonic in ℂ (the singularities cancel), odd in x, and by (2.1) of at most linear growth. So it is (b_+−b_−)x. Hence V−log|𝓏−𝓏_l| has the x-derivative ½(b_+−b_−) at 𝓏_l, and log|(e^𝓏−1)/(𝓏−𝓏_l)| has the x-derivative ½ there. ∎

## 3. The set for Claims 1 and 2

I use Sections 2, 3 of [B9] with the same notation: p, α = 2/√p, X = 1+B/p, r_λ, r̂_ν, the nodes and (Q1)–(Q3), the sites 𝓛_λ, 𝓢, the numbers d(c), R_c = e^{−G/2}d(c), m = 2/log X, the charges a_0, a_c with (2.1), β, the states (λ,S), ℓ, ℓ_*, y = y(λ,S), the layers, R_∞, r(z), and the conventions for C, C_p, C_*. The number p·log X is called 𝔞 here, because a is now the length of the teeth. "[B9, (2.3)]" etc. refers to that report.

**The fat comb E.** Let ϖ = 1/(100p²). E is now a closed Jordan domain with C^∞ boundary. It is obtained from K̃ ∪ {|arg(−z)| ≤ ϖ, |z| ≤ 3+τ_1} (τ_1>0 small, so that the end of this sector lies in K̃) ∪ {|z| ≤ ϖr_0} ∪ ⋃_λ{(1−ϖ)r_λ ≤ |z| ≤ r_λ, |arg z| ≥ α} by rounding the corners (inside |arg z|>α/2, and away from the discs D(c,d(c)/4) of the sites). K̃ is a closed Jordan domain with analytic boundary as in [B9]. The rounding is done in the same way in all layers. So, after scaling by 1/r_λ, only finitely many shapes occur. ∂E has at every point z an interior and an exterior tangent disc of radius cr(z), c = c(p,K̃). The sites lie on ∂E, and E∩D(c,2R_c) = {|z| ≤ r_λ}∩D(c,2R_c).

*Lemma 2 of [B9] holds for this E* (𝓝 = {dist(z,E) ≤ εr(z), |z| ≤ R_∞}). The proof is the same with three remarks. (i) For z∈𝓝∩D(c,R_c) let n be the outer unit normal at c. Then Re((z−c)n̄) ≤ small error, so |z−a_c|² ≥ (1−o(1))(|z−c|²+ρ_c²); and if h ≥ 0 is the depth of z, (x²+(h+ρ)²)/((x+ρ/4)²+h²) is increasing in h, hence ≥ 16/17. (ii) In D(c,d(c)/4) we have ||z|−|c|| ≤ (ϖ+ε)|c|, so the free layers inside contribute at most C_p+0.05k. (iii) (Q2) holds for all z∈ℂ. In addition, by [B9, (2.3)], in the state (λ,S):
 (3.1) ℓ_*(z) ≥ y+(𝔞/2)k²−C(1+k) for z∈𝓝 in the layer λ+k, k ≥ 0.
*Lemma 3 of [B9] holds* with the same proof: g_E(z) ≥ c_*e^{−C_1M/√p}(dist(z,E)/r(z))^κ. Let η = c_3e^{−C_1M/√p} as there; so g_E ≥ 2η at a_0 and all a_c, and |β| ≤ CM² in E_η = {g_E<η}.

**Lemma 3.1.** Let T = M^{2000}, N = ⌈(M^{κ_1}/η)³⌉ with κ_1 = κ_1(p,K̃) large, χ = e^{−(β+iβ*)} in E_η. For large M there are a polynomial w of degree N and an analytic function f in a neighbourhood of the closure of E_{η/2} with:
(a) w = χ·(f−1) in E_{η/2}; |f| < e^{−T} on E; |f| > e^T on {g_E = η/2}; and log|f| = Ng_E−2T+β+O(e^{−T/4}) where |f| ≥ e^{−T}.
(b) For |ρ|<T the set {z∈E_{η/2}: |f| ≤ e^ρ} is a closed Jordan domain with analytic boundary.
(c) There is an analytic ψ on {|Re ζ|<T} with f∘ψ = e^ζ and image {e^{−T}<|f|<e^T}; ψ(ζ)=ψ(ζ′) iff ζ−ζ′∈2πiNℤ.
(d) The zeros of w are the N points x_l = ψ(2πil), and |w′(x_l)| = e^{−β(x_l)}/δ_l, δ_l = |ψ′(2πil)|.
*Proof.* Let Φ be the conformal map of Ĉ∖E onto {|ω|>1}, Φ(∞)=∞, and F the N-th Faber polynomial of E, F(z) = (2πi)^{−1}∮_{g_E=s}Φ(ξ)^N(ξ−z)^{−1}dξ for z inside {g_E = s}. For g_E(z) ≥ 2/N we move the path to g_E = 1/N: F = Φ^N+R, where |R| ≤ C·(length)/(distance) ≤ CN³ by [B9, (F3)] and Koebe's theorem (C absolute). So F = Φ^N(1+O(N³e^{−Ng_E})) for Ng_E ≥ 4log N, and |F| ≤ 2N⁴ on E_* := {Ng_E ≤ 4log N}. All zeros of F lie in the connected set E_*. Let Q = e^{−2T}F. Now we continue as in Steps 2, 3 of the proof of [B9, Lemma 1], with E_* in place of E: L interpolates χ, w = Q−L, f = (1+J)Q/χ, |J| ≤ e^{−Nη/4}. Since T ≥ CM²+12log N and Nη ≥ T², |f| < e^{−T} on E_* and |f| > e^T on {g_E = η/2}. If |f(z)| ≥ e^{−T}, then Ng_E ≥ T/2, which gives the formula in (a). The sets {|f|<e^ρ}, |ρ| ≤ T, are connected, because every component contains a zero of f and these lie in E_*; they are simply connected, and f has no critical values in {e^{−T} ≤ |·| < e^T}. This gives (b)–(d) as in [B9]. ∎

**Facts.** (3.2) log N ≤ 3C_1M/√p+C log M.
(3.3) {|f| ≤ e^T} ⊂ 𝓝 with ε = M^{−20}T^{−2}, if κ_1 is large. [There g_E ≤ 4T/N.] ψ is univalent in D(ζ_0,T/2) for Re ζ_0 = 0, and δ_l ≤ 2εr(x_l). So ψ(D(ζ_0,T/4)) has a diameter ≤ M^{−10}r.
(3.4) For every e∈∂E there is a tip x_l with |x_l−e| ≤ C′εr(e). (3.5) 1/δ_l ≤ N³. [As in [B9, (3.4), (3.5)]; for (3.5) use g_E−4(log N)/N, the Green function of E_*, because the zeros of f lie in E_*.]
(3.6) *Regularity of the curve 𝒯 := {|f| = 1}.* There is c_5 = c_5(p,K̃,G)>0 such that for y∈𝒯 and 0<d≤c_5r(y) the set 𝒯∩D(y,10d) is a graph over a straight line with slope ≤ 1/100; it separates the sides {|f|<1} and {|f|>1} of D(y,10d). The numbers |ψ′| at points of D(y,10c_5r(y))∩𝒯 differ by factors ≤ 2. The disc D(y,20c_5r(y)) contains none of the points a_0, a_c and does not meet {|z−a_c| ≤ ρ_c/2}. *Proof.* After scaling, g_E divided by its value g_0 at a point at a distance c from E is one of a compact family of positive harmonic functions that vanish on a smooth curve. So its gradient is uniformly Hölder continuous up to ∂E and ≥ c in modulus there. Since |∇β| ≤ C/r and Ng_0 ≥ M^{κ_1−C}, the direction of ∇log|f| is almost constant in D(y,10c_5r)∩{|f| ≥ e^{−T}} if c_5 is small.

**The set K_a.** Let a be a large absolute constant (fixed below), K⁰ = {|f| ≤ e^{−a}}, and
 K_a = K⁰ ∪ ⋃_{l=1}^Nψ([2πil−a,2πil]).
K⁰ is a closed Jordan domain with analytic boundary that contains E, and the N analytic arcs (*teeth*) are attached to it; their ends (*tips*) are the zeros x_l of w. In the coordinate ζ, K_a is near its boundary the comb {Re ζ ≤ −a}∪⋃[2πil−a,2πil]. K_a is a continuum with connected complement, and K_a ⊂ 𝓝.

**Harnack's inequality in K⁰.** (3.7) If h>0 is harmonic in int K⁰, then h(z) ≤ e^{C_HM}h(z′) for z,z′∈{|f| ≤ e^{−a−1}}, C_H = C_H(p,K̃). If z,z′ lie in E in the layers ν,ν′ with |ν−ν′| ≤ k and have distances ≥ cr from ∂E, then h(z) ≤ C(k)h(z′). *Proof.* From a point with |f| ≤ e^{−a−1} we reach the depth cr(z) in at most C log(r/δ)+C ≤ CM steps, by (3.6), (3.5), (3.2). E is fat, so we need at most C steps for each of the ≤ M+2 layers.
For z∈𝓝∩{|f| ≤ e}, z near ∂E, let z^{in}∈E and z^{out}∉K_a be points in D(z,c_5r(z)) with distances ≥ c_5r(z)/100 from 𝒯 on the two sides.

## 4. Situations. Two estimates

Let (x_t) be a Leja sequence of K_a whose first point x_0 is a tip. We say that at the time t ≥ 1 there is a *situation* with the state (λ,S) and the set σ ⊂ {1,…,N} of *unvisited* tips if the points x_0,…,x_{t−1} are the tips x_l, l∉σ, once each, and one point y_c∈K_a with |y_c−c| ≤ ρ_c/4 for each filled site c∈𝓥, and
(S1) if 𝓥≠∅, all unvisited tips lie in layers ≥ λ+1; (S2) λ ≤ M−2 or σ=∅.
The tip x_0 is always visited. Let
 V = log|w|+Σ_{c∈𝓥}log|(z−y_c)/a_c|+Σ_{l∈σ}log(1/|z−x_l|), A = max_{K_a}V, v = Σ_{l∈σ}log(1/|z−x_l|)−A.
V−log|w_t| is constant, so x_t is a point of K_a with V(x_t) = A. Put U = ℓ−v and U_* = ℓ_*−v. For |f| ≤ e^T
 (4.1) V−A = log|f−1|−U.
V ≤ A on K_a means
 (4.2) U ≥ log|f−1| on K_a; U_l := lim_{ζ→ζ_l}(U(ψ(ζ))−log|ζ−ζ_l|) ≥ 0 for l∈σ (ζ_l := 2πil).
A maximum point y* of V satisfies U(y*) = log|f(y*)−1| or is an unvisited tip with U_l = 0.
By Lemma 2 of [B9], ℓ−ℓ_* ≥ −0.04 in 𝓝, and |ℓ−ℓ_*| ≤ 0.001 in the wells of the free sites and at the points of 𝓝 in layers ≥ λ that have a distance ≥ r/C_p from the filled sites. If 𝓥 = ∅, then ℓ = ℓ_*.

**Lemma 4.1.** There is an absolute constant C_0 such that in every situation with σ≠∅: U_* ≥ −C_0 outside the discs 𝔻_l = ψ(D(ζ_l,1)), l∈σ, and 𝔸_c = {|z−a_c| ≤ ρ_c/2}, c free. (G large, then M large.)
*Proof.* This is the proof of [B9, Proposition 4] with other constants. g = −U_* = v−ℓ_* is subharmonic outside the unvisited tips and the free a_c, and tends to −∞ at ∞, because the number of free sites is ≥ p > m. So Ŷ = sup g outside the discs is attained at a point z_2 of the boundary of a disc. *z_2∈∂𝔻_l:* h = Ŷ−g∘ψ−log|ζ−ζ_l|+log π is ≥ 0 in D(ζ_l,π), equals log π at a point with |ζ−ζ_l| = 1, and h(ζ_l) ≥ Ŷ+log π−0.001 by (4.2). Harnack's inequality gives Ŷ ≤ ((π+1)/(π−1)−1)log π+0.001 < 1.1. *z_2∈∂𝔸_c, c∈𝓛_μ:* Let W⁺ be the component of D(c,R′)∖K_a that contains a_c, where R′∈[R_c/4,R_c/2] is chosen such that the circle has a distance ≥ 1/10 from all ζ_l in the coordinate ζ. Let a_c^* and b be as in [B9]: b ≥ −0.001 in W⁺, b ≤ log 5 on ∂𝔸_c, and g−b is harmonic in W⁺. On ∂W⁺∩K_a we have g ≤ −log|f−1|+0.001 by (4.2); on the circle g ≤ Ŷ+log 10. The harmonic measure ω of the circle at z_2 is ≤ C_pe^{−G/4} by Beurling's theorem. Let B_τ be the exit point of a Brownian motion from z_2. Then E[−log|f(B_τ)−1|; B_τ∈K_a] ≤ C with an absolute constant: −log|f−1| ≤ 1 on Γ_a := ∂K⁰ and ≤ 1+log⁺(1/s) at ψ(ζ_l−s); each time the path enters ψ(D(ζ_l,1)) it hits the tooth in this disc with a probability ≥ c before it leaves ψ(D(ζ_l,2)), and the part of the tooth with s<r with a probability ≤ Cr^{1/2}. So Ŷ−log 5 ≤ C+ω(Ŷ+C)⁺, and Ŷ ≤ C. ∎

**Lemma 4.2 (circular means).** Let y∈𝒯, δ_y = |ψ′(ψ^{−1}(y))|, T^{1/20}δ_y ≤ d ≤ c_5r(y), and let y^±∈D(y,d) be points on the two sides of 𝒯 with distances ≥ d/2 from 𝒯. Let 0 ≤ h ≤ e^{M²} be subharmonic in D(y,10d) and harmonic at all points with a distance > 8δ_y from 𝒯. Then, for large M, ∬_{D(y,8d)}h dA ≤ Cd²(h(y⁺)+h(y⁻)+1), C absolute. In particular h(z_0) ≤ C(h(y⁺)+h(y⁻)+1) for z_0∈D(y,5d), and the mean of h over {d<|z−z_0|<2d} has the same bound.
*Proof.* By (3.6) the two sides are C^{1,1/2} domains with constants that are invariant under scaling. Let 𝒯_τ be the curve at the distance τ from 𝒯 on one side, 8δ_y<τ≤d/100. The harmonic measure at y^± of the part of this side with distance >τ from 𝒯 has a density ≥ c/d on 𝒯_τ∩D(y,9d). So ∫_{𝒯_τ∩D(y,9d)}h|dz| ≤ Cd·h(y^±). We integrate over τ and use Harnack's inequality at distances ≥ d/100. This is the bound outside the strip 𝒮 = {dist(z,𝒯) ≤ 8δ_y}. For z∈𝒮, h(z) is at most its mean over D(z,200δ_y), and 𝒮 covers less than 6 per cent of this disc. So the integral I(θ) of h over 𝒮∩D(y,8d+θ) satisfies I(θ) ≤ 0.06·I(θ+200δ_y)+Cd²(h(y⁺)+h(y⁻)) for θ ≤ d/2. After cd/δ_y ≥ cM^{100} steps the remainder is ≤ 0.06^{cM^{100}}e^{M²}Cd² ≤ d². ∎

## 5. Exactness: near unvisited teeth only tips are maximum points

**Proposition 5.1.** If a is a large absolute constant, then for large G and then large M the following holds in every situation (t ≥ 1). Let y* be a maximum point of V on K_a that is not an unvisited tip. Then y* = ψ(ζ*) with Re ζ* = −a or ζ* = ζ_j−s, 0<s<a, and **all tips x_l with |ζ_l−ζ*| ≤ a⁴ are visited.**

*Proof.* V is subharmonic and not constant, so y*∉int K⁰; and V = −∞ at visited tips. This gives the form of ζ*. Suppose that some tip with |ζ_l−ζ*| ≤ a⁴ is unvisited. By (3.3) the window ψ(D(ζ*,T/8)) is very small. So by (S1) it has a distance ≥ r/C_p from all filled sites (if there are any); it contains no y_c, and |ℓ−ℓ_*| ≤ 0.001 in it. Let Ũ = U∘ψ and χ_0 = (V−A)∘ψ = log|e^ζ−1|−Ũ in D(ζ*,T/8). Ũ is harmonic except for logarithmic zeros at the unvisited ζ_l, and χ_0 is harmonic except at the visited ζ_l. By Lemma 4.1 and (4.2)
 (5.1) Ũ ≥ −C_0−0.001 outside the discs D(ζ_l,1), l∈σ; Ũ ≥ log|e^ζ−1| on the comb; Ũ_l ≥ 0 (l∈σ); χ_0 ≤ 0 on the comb, χ_0(ζ*) = 0, and χ_0 ≤ |Re ζ|+C.

**(E1) There is no visited tip with |ζ_l−ζ*| ≤ a⁴ (M large).** Otherwise there are such situations with M_k → ∞ (a fixed). We translate by multiples of 2πi such that |Im ζ*_k| ≤ π, and we pass to a subsequence such that ζ*_k → ζ*_∞ and for each l∈ℤ either l∈σ_k for all large k (l∈σ) or l∉σ_k for all large k (l∈E). σ and E both contain an l with |2πl−Im ζ*_∞| ≤ a⁴. For L∈ℕ let u_k = Ũ_k−Σ_{l∈σ_k,|l|≤L}log|ζ−ζ_l|. By (5.1) and the minimum principle u_k ≥ −C(L) in D(0,πL), and u_k(ζ*_k) ≤ C(L), since Ũ_k(ζ*_k) = log|e^{ζ*_k}−1|. (Both statements together also show that ζ*_k stays away from the visited tips.) By Harnack a subsequence of Ũ_k converges locally uniformly to a function W that satisfies the hypotheses of Claim 3 with C_0+1. The functions Ũ_k−log|e^ζ−1| are ≥ 0 on the comb and vanish at ζ*_k; they converge to u = W−log|e^ζ−1| in C¹ near ζ*_∞. If ζ*_∞ is not a tip, then u(ζ*_∞) = 0 contradicts Section 2. If ζ*_∞ = ζ_j is a tip, then j∈σ, ζ*_k = ζ_j−s_k with s_k ↓ 0. Since Ũ_k−log|e^ζ−1| is ≥ 0 at ζ_j and 0 at ζ_j−s_k, its derivative with respect to s is ≤ 0 somewhere in (0,s_k). In the limit (d/ds)u(ζ_j−s)|_{s=0} ≤ 0, which contradicts (2.6).
*So from now on all tips with |ζ_l−ζ*| ≤ a⁴ are unvisited.*

**(E2) There is no visited tip with |ζ_l−ζ*| ≤ T^{1/10}.** Suppose the nearest visited tip has the distance R∈(a⁴,T^{1/10}] from ζ*. Let 𝒥 be the set of visited j with |ζ_j−ζ*| ≤ T/16, y_j = Im(ζ_j−ζ*), so |y_j| ≥ R/2; q_2 = Σ_𝒥y_j^{−2}, R^{−2} ≤ q_2 ≤ C/R. Let H = χ_0−Σ_𝒥log|(ζ−ζ_j)/(ζ*−ζ_j)|. H is harmonic in D(ζ*,T/16), H(ζ*) = 0. By (5.1) the mean of H⁺ over the outer annulus is ≤ CT log T, so |H| ≤ CT log T in D(ζ*,T/128), and the second derivatives of H near ζ* are ≤ C(log T)/T ≤ Cq_2/R. Taylor's formula for the sum over 𝒥 gives for η = ξ+iυ, |η| ≤ R/8
 χ_0(ζ*+η) = 𝖺ξ+𝖻υ+½q_2(ξ²−υ²)+Err, |Err| ≤ Cq_2|η|²(|η|+a)/R.
Let ϱ = κ_5R with a small absolute κ_5, so that |Err| ≤ q_2|η|²/8 for |η| ≤ 2ϱ. The point ζ*−ϱ lies in {Re ζ ≤ −a}, so χ_0(ζ*−ϱ) ≤ 0 and 𝖺 ≥ (3/8)κ_5q_2R > 0. If ζ* is an inner point of a tooth, then 𝖺 = ∂_ξχ_0(ζ*) = 0, a contradiction. If ζ* is the root of a tooth, then χ_0>0 on this tooth near ζ*, a contradiction. In the remaining case Re ζ* = −a and 𝖻 = 0. There is a tip ζ_j = ζ*+a+iυ, |υ| ≤ π; it is unvisited, so χ_0(ζ_j) ≤ 0. But χ_0(ζ_j) ≥ (3/8)κ_5q_2Ra−½q_2π²−q_2(a²+π²)/8 > 0 because R ≥ a⁴ and a is large. Contradiction.

**(E3) The rest: no visited tip in D(ζ*,2R_1), R_1 = ½T^{1/10}.** Now χ_0 is harmonic in D(ζ*,2R_1), χ_0 = Re Σ_{k≥1}c_k(ζ−ζ*)^k, and |χ_0| ≤ CR_1 in D(ζ*,R_1) by (5.1) and Harnack. Let 𝖲(r)² = ½Σ|c_k|²r^{2k} be the mean of χ_0² over |ζ−ζ*| = r. χ_0 is not constant, and log 𝖲 is a convex function of log r.
*Case (i): 𝖲(2r_0) ≤ e^{M²}𝖲(r_0) for some r_0∈[R_1^{1/2},R_1/2].* By convexity the same holds for all smaller radii. Let K_1 be a large absolute constant, r_1 = r_0/K_1, n = 4⌈M²⌉, and P the Taylor polynomial of degree n of χ_0 at ζ*. In D(ζ*,r_1) we have |χ_0−P| ≤ 2(2K_1)^{−n}𝖲(2r_0) ≤ e^{−2.5M²log K_1}𝖲(r_1). Let D⁻ = D(ζ*,r_1/2)∩{Re ζ<−a} and Lm = sup_{D⁻}|χ_0|. By Remez' inequality sup_{D(ζ*,r_1)}|P| ≤ C_2^n sup_{D⁻}|P| with an absolute C_2. So, if K_1 is large, χ_0 = P+rem in D(ζ*,r_1) with |rem| ≤ e^{−M²}·Lm. By Markov's inequality for the convex set D⁻ the derivatives of χ_0 of order k = 1, 2 are ≤ C(n²/r_1)^k·Lm in the cr_1/n²-neighbourhood of D⁻, which contains D(ζ*,3a). Let ϕ = −χ_0. It is ≥ 0 on {Re ζ ≤ −a}. Let L_1 = ϕ(ζ*−r_1/4). By Harnack ϕ ≤ C(r_1/h)²L_1 at the points of D⁻ with distance h from the line Re ζ = −a; for h<cr_1/n² we use the gradient bound. This gives Lm ≤ Cn⁴L_1. By Hopf's lemma ϕ(ζ) ≥ c(x/r_1)L_1 at ζ = −a−x+i·Im ζ*, 0<x≤r_1/8.
 – ζ* an inner point of a tooth: ϕ(ζ*) = ∂_ξϕ(ζ*) = 0, so ϕ(ζ*−2a) ≤ Ca²(n²/r_1)²Lm ≤ Ca²n⁸L_1/r_1², but ϕ(ζ*−2a) ≥ ca·L_1/r_1. So r_1 ≤ Can⁸ ≤ CM^{16}. This is false, since r_1 ≥ M^{99}.
 – ζ* on Re ζ = −a: ∂_ξϕ(ζ*) ≤ −cL_1/r_1. At the root of a tooth this contradicts ϕ ≥ 0 on the tooth. Otherwise ∂_υϕ(ζ*) = 0, and at the unvisited tip ζ_j = ζ*+a+iυ, |υ| ≤ π, we get ϕ(ζ_j) ≤ −caL_1/r_1+Ca²n⁸L_1/r_1² < 0, a contradiction to χ_0(ζ_j) ≤ 0.
*Case (ii): 𝖲(2r) > e^{M²}𝖲(r) for all r∈[R_1^{1/2},R_1/2].* Then 𝖲(R_1^{1/2}) ≤ e^{−2M²}·CR_1 ≤ e^{−M²}, and |χ_0| ≤ Ce^{−M²} in D(ζ*,½R_1^{1/2}), in particular at ζ*−a−2. The function A−V is positive and harmonic in int K⁰, because all zeros of w_t lie on ∂K_a. (The second points are maximum points of earlier |w_{t′}| on K_a.) By (3.7)
 (5.2) 0 ≤ A−V ≤ e^{−M²/2} on {|f| ≤ e^{−a−1}}, that is, everywhere inside K⁰.
We look at the visited tip x_0 = ψ(ζ_0). Let 𝖷 = (V−A)∘ψ. In D(ζ_0,8a) we have 𝖷 ≤ C(a) by (4.1), Lemma 4.1 and ℓ−ℓ_* ≥ −0.04. The zeros of w_t in this disc are visited tips and at most one second point. One of the annuli {½<|ζ−ζ_0|<3/2}, {3/2<|ζ−ζ_0|<5/2} contains an annulus 𝒜 of width ≥ ½ that has a distance ≥ 1/10 from all zeros. It can be joined with D(ζ_0−2a,a/2) by a chain of at most C(a) discs that keep a distance ≥ 1/20 from the zeros. 𝖷 is harmonic there, bounded by C(a), and ≤ e^{−M²/2} in modulus on {Re ζ ≤ −a−1}. By the three circles theorem |𝖷| ≤ C(a)e^{−c(a)M²} on 𝒜. But the difference of the means of 𝖷 over the two boundary circles of 𝒜 is ≥ the logarithm of the quotient of the radii, since ζ_0 is a zero of w_t. For large M this is a contradiction. ∎

## 6. The order of the second points

**Proposition 6.1.** Let a be a large absolute constant, G large, M large. In a situation let y* be a maximum point of V on K_a that is not an unvisited tip. Then (a) there is a free site c*∈𝓛_λ∖S with |y*−c*| ≤ ρ_{c*}/4, and (b) all tips in the layers ≤ λ+2 have been visited.
*Consequence.* As in [B9, Section 5], after the time t there is again a situation: x_t is an unvisited tip, or the second point of a free site of the current layer. By induction this is true from t = 1 (state (0,∅), one visited tip) until all N tips and all pM sites have been visited. So **every Leja sequence of K_a with the first point x_0 consists, for t<n := N+pM, of all N tips and of one point y_c with |y_c−c| ≤ ρ_c/4 for every site c.**

*Proof.* Let y* lie in the layer λ+k*, k*∈ℤ. By (4.1) and |f−1| ≤ 1+e^{−a} on K_a,
 (6.1) U(y*) ≤ e^{−a}, U_*(y*) ≤ 0.1, that is, v(y*) ≥ ℓ(y*)−e^{−a} and v(y*) ≥ ℓ_*(y*)−0.1.
Let c_1∈𝓛_λ be free with |ℓ_*(c_1)−y| ≤ 0.001. Near c_1 there is a point z_1∈∂K⁰ with f(z_1) = −e^{−a}, |z_1−c_1| ≤ Cεr_λ, and (4.2) gives
 (6.2) v(z_1) ≤ ℓ(z_1) ≤ y+0.003.
*Step 0.* If |v(y*)−v(z_1)| ≤ 0.001, then ℓ(y*) ≤ y+0.004+e^{−a}, so ℓ_*(y*) ≤ y+0.05. By [B9, Lemma 2(c)] y*∈D(c*,R_{c*}) with a free site c*∈𝓛_{λ+k*}. There |ℓ−ℓ_*| ≤ 0.001, and with x = |y*−c*|/ρ_{c*} we get 7k*−0.001(2+k*)+½log(1+x²) ≤ 0.005+e^{−a}. So k* = 0, x ≤ 0.15; this is (a). If σ = ∅, then v is constant, and we are done. *From now on σ≠∅, so λ ≤ M−2.*

*Step 1: no unvisited tips near y*.* Let c_6 = c_5/40. We claim: there is no unvisited tip in D(y*,c_6r(y*)). Let R be the distance of ζ* from the nearest unvisited ζ_l. By Proposition 5.1, R>a⁴.
*(1a) R ≤ T^{1/10} is impossible.* As in Section 5 the window D(ζ*,T/8) is then far from the filled sites, and Ũ = U∘ψ is harmonic there except for logarithmic zeros at the unvisited ζ_l, Ũ ≥ −C_0−0.001 outside D(ζ_l,1). Let 𝒥 be the set of the unvisited j with |ζ_j−ζ*| ≤ T/16, y_j = Im(ζ_j−ζ*), q_2 = Σ_𝒥y_j^{−2}∈[R^{−2},C/R]. As in (E2), with Ũ−Σ_𝒥log|(ζ−ζ_j)/(ζ*−ζ_j)| in place of H (now its negative part is controlled, and its value at ζ* is ≤ 1), we get for |η| ≤ 2ϱ, ϱ = κ_5R, η = ξ+iυ:
 Ũ(ζ*+η) = Ũ(ζ*)+𝖺ξ+𝖻υ+½q_2(ξ²−υ²)+Err, |Err| ≤ q_2|η|²/8.
At η = ξ_1 := min(ϱ,q_2^{−1/2}) we have Ũ ≥ −C_0−1, so 𝖺 ≥ −C/ξ_1 ≥ −CR^{−1/2} ≥ −Ca^{−2}. The two points η = ξ_0±iϱ with ξ_0 = −a−Re ζ*∈[−a,0] lie on Re ζ = −a, where Ũ ≥ −2e^{−a} by (4.2). We add both inequalities: Ũ(ζ*) ≥ −2e^{−a}+𝖺|ξ_0|−q_2ξ_0²+(3/8)q_2ϱ² ≥ (3/8)κ_5²−C/a−2e^{−a}. If a is large, this contradicts Ũ(ζ*) ≤ e^{−a}.
*(1b)* Let R>T^{1/10}, and suppose that x_l is an unvisited tip with minimal distance d_1 ≤ c_6r(y*) from y*. By Koebe's theorem d_1 ≥ cT^{1/10}δ_l. In D(y*,d_1/2) the function U_* is harmonic by (3.6), and U_* ≥ −C_0; so (6.1) and Harnack give U_*+C_0 ≤ C in D(y*,d_1/4), C absolute. h = max(U_*+C_0,0) is subharmonic in D(y*,4d_1), and harmonic at distances > 8δ from 𝒯, by Lemma 4.1. We apply Lemma 4.2 with d = d_1/4 and a point y∈𝒯 next to y*: the mean of h over {d_1/4<|z−x_l|<d_1/2} is ≤ C. But U_*−log|z−x_l| is subharmonic near x_l with the value ≥ −0.001−log δ_l at x_l, by (4.2). So this mean is ≥ log(d_1/(4δ_l))−0.001. Hence d_1 ≤ Cδ_l, which is false for large M.
So the claim is true. Therefore U_* is harmonic in D(y*,c_6r(y*)), and by Harnack U_* ≤ C in D(y*,½c_6r(y*)). Let y^{in}∈E, y^{out}∉K_a be points of this disc with distances ≥ c_6r/20 from 𝒯. Since |∇ℓ_*| ≤ C(1+k*⁺)/r near y*, and by (3.1) and ℓ_* ≥ y−0.03 in 𝓝,
 (6.3) v(y^{in}), v(y^{out}), v(y*) ≥ ℓ_*(y*)−C(1+k*⁺) ≥ y+(𝔞/2)(k*⁺)²−C(1+k*⁺).

*Step 2.* For λ ≤ μ ≤ M+1 let H_μ = sup{v(z): |z| ≤ r̂_μ, z∉⋃_{l∈σ}𝔻_l}. By Lemma 4.1 v ≤ ℓ_*+C_0 on |z| = r̂_μ outside the 𝔻_l and on the ∂𝔻_l, l∈σ. v is harmonic outside the unvisited tips. So the maximum principle and [B9, Lemma 2(d)] give, as in [B9, (5.7)],
 (6.4) H_μ ≤ y+(𝔞/2)(μ−λ)²+C(1+μ−λ).
Let h_μ = max(H_μ−v,0). It is subharmonic in ℂ, and in D(0,r̂_μ) it is harmonic at distances > 8δ from 𝒯, equal to H_μ−v there, and ≤ e^{M²} by (3.5). Let J_μ(ρ) be its mean on |z| = ρ, a nondecreasing function of ρ.

*Step 3: k*<k_0 = k_0(p,K̃,G).* Let k* ≥ 1, λ* = λ+k* ≤ M, μ = λ*+1, h = h_μ. By (6.3), (6.4) h(y^{in}), h(y^{out}) ≤ C(1+k*). Outside K_a and inside E Harnack's inequality holds with constants C for points of the layers λ*−1, λ* with distances ≥ cr from 𝒯. So h ≤ C(1+k*) at such points, and with Lemma 4.2 near 𝒯 we get J(r̂_{λ*−1}) ≤ C(1+k*). As λ ≤ λ*−1, J(r̂_λ) ≤ C(1+k*), however large k* is. The circle |z| = r̂_λ has parts of an angular size ≥ c outside K_a (the corridor) and inside E (the fat spine) with distances ≥ cr_λ from 𝒯. So h ≤ C(1+k*) at some points on both sides, hence (Harnack) at points on both sides near c_1, and by Lemma 4.2 h(z_1) ≤ C(1+k*). On the other hand h(z_1) ≥ H_μ−v(z_1) ≥ v(y^{out})−v(z_1) ≥ (𝔞/2)k*²−C(1+k*) by (6.2), (6.3). So k* is bounded.

*Step 4: for every integer k_1 ≥ k_0+2 all tips in the layers ≤ λ+k_1 have been visited, if M ≥ M_1(k_1).* Suppose x_l, l∈σ, lies in the layer ν ≤ min(λ+k_1,M). By (S1) ν ≥ λ−1. Let μ = min(λ+k_1,M)+1, h = h_μ; H_μ ≤ y+C(k_1). By (4.2) the superharmonic function v+log|z−x_l| has at x_l a value ≤ ℓ(x_l)+log δ_l ≤ y+C(k_1)+log(2εr(x_l)). So the mean of v over {d<|z−x_l|<2d}, d = c_5r(x_l)/10, is ≤ y+C(k_1)−20log M, and H_μ ≥ v(y^{out}) ≥ y−C. Hence the mean of h is ≥ 20log M−C(k_1), and by Lemma 4.2 h(x_l^{in})+h(x_l^{out}) ≥ c·log M−C(k_1). On the other hand h ≤ C(k_1) at y^{in}, y^{out}, y* by (6.3). If k* ≥ −3, Harnack chains outside K_a and inside E of length C(k_1) give h(x_l^{in}), h(x_l^{out}) ≤ C(k_1). If k* ≤ −4, then 𝓥≠∅ and by (S1) h is harmonic and ≥ 0 in D(0,r̂_{λ−1}); Harnack in this disc gives h ≤ C(k_1) in the layer λ−2 on both sides of 𝒯, and then we use the chains from there. For large M this is a contradiction.

*Step 5.* We use Step 4 with k_1+1. Since σ≠∅, λ+k_1+1<M, and D(0,r̂_{λ+k_1}) contains no unvisited tip and meets no 𝔻_l, l∈σ. So h = H_{λ+k_1}−v is harmonic and ≥ 0 there, and h(y*) ≤ C(1+k_1)² with C independent of k_1. As |y*|, |z_1| ≤ r̂_{λ+k_0} = X^{−(k_1−k_0)}r̂_{λ+k_1}, Harnack's inequality gives |v(y*)−v(z_1)| ≤ C(1+k_1)²X^{−(k_1−k_0)} ≤ 0.001 for a suitable k_1 = k_1(p,K̃,G). Now Step 0 gives (a), and Step 4 gives (b). ∎

## 7. Proof of Claim 1

Let A ≥ 1. We fix, in this order: a (absolute); K̃ = the closed disc with centre −5 and radius 2; an even p ≥ p_0 with √p ≥ (3A+9)C_1; G; M large. Let K = K_a, let x_0 be any tip, and n = N+pM. K is a closed Jordan domain with analytic boundary and N attached analytic arcs; it is a continuum with connected complement.
Let (x_t) be a Leja sequence of K with the first point x_0. By Proposition 6.1 its first n points are the N tips and one point y_c, |y_c−c| ≤ ρ_c/4, for each site c. So near K, with a constant γ,
 log|w_n| = γ+log|f−1|−ℓ_1, ℓ_1(z) = G−m log|1−z/a_0|+Σ_{c∈𝓢}log|(z−a_c)/(z−y_c)|.
By (3.4) there is a tip x_k with |x_k| ≤ 3ϖr_0. There |1−x_k/a_0| ≤ 2, and the last sum is ≥ −0.04 as in [B9, Lemma 2(b)]. So ℓ_1(x_k) ≥ 0 for large G, and |w_n′(x_k)| = e^{γ−ℓ_1(x_k)}/δ_k ≤ e^γN³ by (3.5). There is a point z∈∂K⁰ with f(z) = −e^{−a} and |z+e^{iϖ}| ≤ Cε. There log|f−1|>0, the last sum is ≤ C, and |1−z/a_0| ≥ X^M; so ℓ_1(z) ≤ −2M+C and ‖w_n‖_K ≥ e^{γ+2M−C}. With (3.2)
 (7.1) min_{k<n}|w_n′(x_k)| ≤ exp(−2M+9C_1M/√p+C log M)‖w_n‖_K, log n ≤ 3C_1M/√p+C log M.
Hence n^A·min_{k<n}|w_n′(x_k)| ≤ exp(−M+C log M)‖w_n‖_K ≤ ‖w_n‖_K for large M, and n ≥ N ≥ A. The number n does not depend on the sequence. ∎

## 8. Proof of Claim 2

**Lemma 8.1.** Let K′ be an infinite compact set, x′_0∈K′, n ≥ 1, ϰ>0, and suppose that every Leja sequence of K′ with the first point x′_0 satisfies min_{k<n}|w_n′(x_k)| ≤ ϰ‖w_n‖_{K′}. Then there is ϵ>0 such that for every infinite compact K̂ with Hausdorff distance ≤ ϵ from K′ every Leja sequence of K̂ with |x̂_0−x′_0| ≤ ϵ satisfies min_{k<n}|ŵ_n′(x̂_k)| ≤ 2ϰ‖ŵ_n‖_{K̂}.
*Proof.* Otherwise there are K̂_i → K′ and Leja sequences of K̂_i with first points → x′_0 that violate the last inequality. For a subsequence the first n+1 points converge. The limits lie in K′ and are the first points of a Leja sequence of K′ with first point x′_0, because ‖ŵ_t‖_{K̂_i} converges to ‖w_t‖_{K′}. In the limit min_{k<n}|w_n′(x_k)| ≥ 2ϰ‖w_n‖_{K′}>0, a contradiction. ∎

**Proposition 8.2.** Let K′ be a continuum with connected complement, x′_0∈∂K′, A ≥ 1, ϵ>0. Then there are a set K″ (a closed Jordan domain with analytic boundary and finitely many attached analytic arcs), a point x″_0∈∂K″ and n″ ≥ A such that the Hausdorff distance of K′ and K″ is ≤ ϵ, |x″_0−x′_0| ≤ ϵ, and every Leja sequence of K″ with the first point x″_0 satisfies min_{k<n″}|w_{n″}′(x_k)| ≤ (n″)^{−A}‖w_{n″}‖_{K″}.
*Proof.* For s>0 the set K′_s = {g_{K′} ≤ s} is a closed Jordan domain with analytic boundary, and K′_s ↓ K′ for s ↓ 0. We fix s such that the Hausdorff distance of K′_s and K′ is ≤ ϵ/4 and there is ξ_0∈∂K′_s with |ξ_0−x′_0| ≤ ϵ/4. As in the proof of [B9, Proposition 7] we choose z_*∈∂K′_s∖{ξ_0} and a small ρ, 8ρ ≤ ϵ/4, and use the coordinate z = (z′−z_*−3ρe)/(ρe), e = outer unit normal at z_*. In this coordinate K′_s is a set K̃ as required in Section 3. Then we choose p (√p ≥ (3A+9)C_1), G, M and take K_a from Section 3 with this K̃. By (3.4) there is a tip x_0 at a distance ≤ C′ε from the image of ξ_0. Let K″ and x″_0 be K_a and x_0 in the old coordinates. The quotient in (7.1) is multiplied by 1/ρ in the old coordinates. Since ρ, p, G, A are fixed before M, the claim follows as in Section 7. ∎

**Proof of Claim 2.** Let K_1 be the closed unit disc, x_0^{(1)} = 1. Given K_j and x_0^{(j)}∈∂K_j (and, for j ≥ 2, a number n_j ≥ max(j,2) such that every Leja sequence of K_j with the first point x_0^{(j)} satisfies min_{k<n_j}|w_{n_j}′(x_k)| ≤ n_j^{−j}‖w_{n_j}‖), let ϵ_{j+1} ≤ 2^{−j}, ϵ_{j+1} ≤ ϵ_j/2 for j ≥ 2, be such that for j ≥ 2 the conclusion of Lemma 8.1 holds for K_j, x_0^{(j)}, n_j, ϰ = n_j^{−j} with ϵ = 2ϵ_{j+1}. Let K_{j+1}, x_0^{(j+1)}, n_{j+1} be given by Proposition 8.2 with K′ = K_j, A = j+2, ϵ = ϵ_{j+1}.
The K_j converge in the Hausdorff metric to a continuum K_∞, x_0^{(j)} → x_0∈K_∞, with distances ≤ Σ_{i>j}ϵ_i ≤ 2ϵ_{j+1}. Let K be the union of K_∞ and the bounded components of its complement: a continuum with connected complement, ∂K ⊂ K_∞, and ‖P‖_K = ‖P‖_{K_∞} for all polynomials P. Let (x_t) be any Leja sequence of K with the first point x_0. For t ≥ 1 the polynomial w_t is not constant, so x_t∈∂K ⊂ K_∞ by the maximum principle. So (x_t) is a Leja sequence of K_∞ with the first point x_0, and by Lemma 8.1
 min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2n_j^{−j}‖w_{n_j}‖_K for all j ≥ 2.
For A>0 and all j ≥ A+1 the right side is ≤ n_j^{−A}‖w_{n_j}‖_K, and n_j → ∞. If |w_n′(x_k)| ≤ n^{−A}‖w_n‖_K with k<n and z∈K, |w_n(z)| = ‖w_n‖_K, then Λ_n ≥ |w_n(z)|/(|z−x_k||w_n′(x_k)|) ≥ n^A/diam K. ∎

## 9. Points that decide the validity (for a checker)
1. *Lemma 2.1 and (2.3)–(2.5):* the terms with b_+, b_- (behaviour at infinity). With them V is ≥ 0 at all lattice points, by a recurrent random walk.
2. *Proposition 5.1:* (E1) uses compactness, so M is chosen after a. (E2) and (E3) treat the windows in which all teeth are unvisited; Claim 3 says nothing about them. In (E3)(ii) the prescribed first point x_0 (a tip, always visited) gives the contradiction.
3. *The fat comb (Section 3):* inside and outside of K_a are both accessible with constants that do not depend on M, and the curve of the tips is almost straight on all scales. Without this Step 1 of Proposition 6.1 would be in doubt.
4. *Lemma 2 of [B9] for the fat comb:* only the three remarks in Section 3 are given, not a complete new proof.
5. *Order of the constants:* a (absolute); A, K̃; p (depends on A only); G; k_0, k_1, κ_1; M; N. T = M^{2000}.

## 10. Checks made and not made
*Attempts to refute.*
- Claim 4: ρ(1..40) and π_s(0..40) for ten values of s from 0.05 to 20 are positive.
- Claim 3: for V = Σ log|1−exp((𝓏−𝓏_j)/10)|+c, all 1022 mixed patterns σ of period 10: V ≥ 1.17 at the visited tips, u>0 on all teeth, and u>0 on Re 𝓏 = −a for a = 1, 1.5, 2, 3, 5. For a = 0.3 and 0.7 there are patterns with u<0. So the condition a ≥ a_1 is necessary.
- Exactness (the main point of Claim 1) in the simplest case: true Leja sequences on the disc with N teeth, seven runs with N = 31, …, 128 and a = 2, …, 8: the first N points are exactly the tips (grid computation). For N = 23, a = 0.5 a point that is not a tip is taken. So the teeth must be long.
*Other tests.* The identities (2.3)–(2.5) hold numerically for one explicit V with errors ≤ 2·10^{−6}.
*Reading.* I re-read Sections 1–8 line by line after writing, with the aim to find an error. While writing I corrected Lemma 4.2 (small discs around unvisited tips); after the re-reading I changed only the wording. I know of no gap. There is no other reader yet.
*Not done.* No test of Sections 5, 6 for a comb, of Lemma 4.2, or of the complete process: the sets are far too large. The constants in Section 1 are not certified by interval arithmetic. Not examined: whether the first point can be arbitrary, novelty, the constructor's text.

Finished: Wednesday 30 December 2026, 02:55 PM PT.
