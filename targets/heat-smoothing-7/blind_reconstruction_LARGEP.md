Curated by Paata Ivanisvili

# Blind reconstruction, N213, statements LARGEP (L1 to L3): tail spaces on the discrete cube for large p

| statement | verdict | level |
|---|---|---|
| L1 (lower bound (2/(17p)) d^{1-1/p} for E abs(f)^{p-2} f Nf on T_d) | PROVED (also with 2/(8.4p)) | 1 |
| L2 (decay e^{-td/(24p)} for p >= max(2, log d)) | PROVED (also with e^{-td/(12p)}) | 1 |
| L3 (comparison of E f[(e^{-sN}A_+)^2 - (e^{-sN}A_-)^2] with E R^2) | PROVED | 1 |

Input: only blind_inputs/n213_LARGEP.md (md5 153610562545c8cb5afcca6ddffcbcf5). No forbidden file was opened. Started: 30 December 2026, 15:56 Pacific.

## 0. Plan

- L3: write everything as an average over pairs (x,y) with respect to the symmetric kernel of e^{-sN}; two elementary inequalities for nonnegative numbers.
- L1: for f in T_d, phi(w) = E f[(T_w A_+)^2 - (T_w A_-)^2] is a polynomial in w with a zero of order >= d at 0. Interpolation between L^2 (abs(w) = 1) and L^infinity (w in [-1,1]) bounds phi by E abs(f)^p in a lens with corners 1 and -1. Schwarz lemma in the lens at w = e^{-s}, then L3 with the best s, then the comparison of E abs(f)^{p-2} f Nf with E R NR.
- L2: integrate L1 in time.

## 1. L3

P = e^{−sN} is an average with a kernel K(x,y) ≥ 0, K(x,y) = K(y,x), Σ_yK(x,y) = 1. So μ(x,y) = 2^{−n}K(x,y) is a symmetric probability measure on pairs with uniform marginals, and E g·Ph = E_μg(x)h(y). Put R_± = f_±^{p/2}, so R = R_+−R_-, R_+R_- = 0, E R² = E|f|^p.

**1.1. Same signs.** Let a = f_+^{1/2}, so A_+ = a^{p−1}, R_+ = a^p. From (PA_+−A_+)² ≥ 0: (PA_+)² ≥ 2A_+PA_+−A_+². Multiply by f_+ ≥ 0 and average:
E f_+(PA_+)² ≥ 2E a^{p+1}Pa^{p−1}−E a^{2p}.
By the symmetry of μ, E a^{p+1}Pa^{p−1} = ½E_μ(a(x)a(y))^{p−1}(a(x)²+a(y)²) ≥ E_μ(a(x)a(y))^p = E R_+PR_+. So
(1.1) E f_+(PA_+)² ≥ 2E R_+PR_+−E R_+², and in the same way E f_-(PA_-)² ≥ 2E R_-PR_-−E R_-².

**1.2. Opposite signs.** By Cauchy–Schwarz (PA_+)² ≤ P(A_+²) = Pf_+^{p−1}, and the same for A_-. With u = f_-(x), v = f_+(y) and the symmetry of μ
E f_-(PA_+)²+E f_+(PA_-)² ≤ E_μ1_{f(x)<0<f(y)}(uv^{p−1}+vu^{p−1}).
Here uv^{p−1}+vu^{p−1} ≤ u^p+v^p, because u^p+v^p−uv^{p−1}−vu^{p−1} = (u−v)(u^{p−1}−v^{p−1}) ≥ 0, and u^p+v^p ≤ (u^{p/2}+v^{p/2})² = (R(x)−R(y))². So
(1.2) E f_-(PA_+)²+E f_+(PA_-)² ≤ E_μ1_{f(x)<0<f(y)}(R(x)−R(y))² = ½E_μ1_{f(x)f(y)<0}(R(x)−R(y))² ≤ ½E_μ(R(x)−R(y))² = E R(I−P)R.

**1.3. Sum.** f = f_+−f_-, so E f[(PA_+)²−(PA_-)²] is the sum of the left sides in (1.1) minus the left side of (1.2). Since E R_+PR_- ≥ 0, E R_+PR_++E R_-PR_- = E R·PR+2E R_+PR_- ≥ E R·PR. Hence
(1.3) **E f[(PA_+)²−(PA_-)²] ≥ 2E R·PR−E R²−E R(I−P)R = E R²−3E R(I−e^{−sN})R.**
Finally E R(I−e^{−sN})R = Σ_S(1−e^{−s|S|})|R̂(S)|² ≤ sΣ_S|S||R̂(S)|² = sE R·NR. **L3 is proved** (in the slightly stronger form (1.3)). ∎

## 2. L1

For f = 0 everything is trivial. Let a = 1−1/p ∈ [1/2,1), f ≠ 0, M = E|f|^p = E R². For ω ∈ ℂ let T_ωg = Σ_Sω^{|S|}ĝ(S)w_S; so e^{−sN} = T_{e^{−s}}. For |ω| = 1, T_ω is an isometry of L² (complex functions). For ω ∈ [0,1], T_ω is an average with a nonnegative kernel, and T_{−ω}g(x) = (T_ωg)(−x). Put
φ(ω) = E f[(T_ωA_+)²−(T_ωA_-)²], ζ(ω) = (1+ω)/(1−ω), L = {|ω| < 1, |arg ζ(ω)| < aπ/2}.
ζ maps the unit disc conformally onto {Re ζ > 0}, ζ(0) = 1, and since |1−ω|²ζ = 1−|ω|²+2i Im ω, it maps U = {|ω| < 1, Im ω > 0} onto {0 < arg ζ < π/2}. L is a lens with corners ±1; it contains (−1,1).

**2.1. Lemma (every real f ≠ 0).** |φ| ≤ M on the closed lens.
Proof. φ is a polynomial with real coefficients, so φ(ω̄) is the conjugate of φ(ω). By the maximum principle and continuity it is enough to show |φ(ω₀)| ≤ M if ω₀ ∈ U, arg ζ(ω₀) = aπ/2. If f is multiplied by c > 0, both sides are multiplied by c^p; so let M = 1.
Let λ(ω) = (2/(πi))(Log ζ(ω)−log|ζ(ω₀)|). It is holomorphic in U and continuous on the closure of U without ±1; Re λ = (2/π)arg ζ ∈ [0,1], with Re λ = 0 on the segment (−1,1) and Re λ = 1 on the open upper half circle; λ(ω₀) = a. For λ ∈ ℂ let
f_λ = |f|^{p(1−λ)}sgn f, A_{±,λ} = f_±^{pλ/2} (0 where f = 0, resp. f_± = 0). Then f_a = f and A_{±,a} = f_±^{(p−1)/2} = A_±.
F(ω) = E f_λ[(T_ωA_{+,λ})²−(T_ωA_{−,λ})²] with λ = λ(ω) is holomorphic in U, bounded and continuous on the closure of U without ±1, and F(ω₀) = φ(ω₀). By the maximum principle for bounded holomorphic functions (finitely many boundary points may be omitted) it is enough to show |F| ≤ 1 on the open half circle and on the segment.
*Half circle:* Re λ = 1, so |f_λ| ≤ 1, |A_{±,λ}| = f_±^{p/2}, and T_ω is an isometry of L². So |F| ≤ E|T_ωA_{+,λ}|²+E|T_ωA_{−,λ}|² = E f_+^p+E f_-^p = 1.
*Segment:* Re λ = 0, so |f_λ| = |f|^p and |A_{±,λ}| = 1_{±f>0}. For ω ∈ [0,1): |T_ωA_{±,λ}| ≤ m_± := T_ω1_{±f>0} and m_++m_- ≤ 1, so |T_ωA_{+,λ}|²+|T_ωA_{−,λ}|² ≤ m_+²+m_-² ≤ 1 at every point; the same holds for ω ∈ (−1,0) because T_ωg(x) = (T_{|ω|}g)(−x). So |F| ≤ E|f|^p = 1. ∎

**2.2. Lemma.** If f ∈ T_d and s > 0, then
(2.1) E f[(e^{−sN}A_+)²−(e^{−sN}A_-)²] ≤ exp(−2d·tanh(s/2)^{1/a})·E|f|^p.
Proof. E f w_Sw_T = f̂(S△T), so φ(ω) = Σ_{S,T}f̂(S△T)ω^{|S|+|T|}(Â_+(S)Â_+(T)−Â_-(S)Â_-(T)). If f̂(S△T) ≠ 0, then |S|+|T| ≥ |S△T| ≥ d. So φ has a zero of order ≥ d at ω = 0.
Let Φ = (ζ^{1/a}−1)/(ζ^{1/a}+1), with the principal branch for |arg ζ| ≤ aπ/2. As ζ^{1/a} maps L conformally onto the right half-plane, Φ maps L conformally onto the unit disc; Φ is continuous on the closed lens (Φ(±1) = ±1), |Φ| = 1 on ∂L, and its only zero is a simple zero at ω = 0. So φ/Φ^d is holomorphic in L, continuous on the closed lens and bounded by M on ∂L (Lemma 2.1). Hence |φ| ≤ M|Φ|^d in L. For ω = e^{−s}: ζ = 1/τ with τ = tanh(s/2) ∈ (0,1), Φ = (1−τ^{1/a})/(1+τ^{1/a}) ≤ exp(−2τ^{1/a}), because (1−x)/(1+x) ≤ e^{−2x} for x ∈ [0,1]. ∎

**2.3. Choice of s.** Let f ∈ T_d, f ≠ 0, s > 0, τ = tanh(s/2). L3 and (2.1) give 3sE R·NR ≥ (1−exp(−2dτ^{1/a}))E R². Take τ = (2d)^{−a}, i.e. s = 2artanh((2d)^{−a}); then 2dτ^{1/a} = 1. artanh is convex on [0,1) and vanishes at 0, d^{−a} ≤ 1 and 2^{−a} ≤ 2^{−1/2}, so s ≤ 2d^{−a}artanh(2^{−1/2}) = 2d^{−a}log(1+√2). Therefore
(2.2) E R·NR ≥ c₀d^{1−1/p}E R² for all p ≥ 2, n ≥ d ≥ 1, f ∈ T_d, with c₀ = (1−e^{−1})/(6log(1+√2)) = 0.1195… > 1/8.4.

**2.4. From R to f.** For real u > v, u* = |u|^{p−2}u, r(u) = |u|^{p/2−1}u, Cauchy–Schwarz gives
(r(u)−r(v))² = (∫_v^u(p/2)|t|^{p/2−1}dt)² ≤ (u−v)∫_v^u(p²/4)|t|^{p−2}dt = (p²/(4(p−1)))(u−v)(u*−v*).
Let x^j be x with the j-th coordinate reversed. Nh(x) = ½Σ_j(h(x)−h(x^j)), so E g·Nh = ¼Σ_jE(g(x)−g(x^j))(h(x)−h(x^j)). Use this for (g,h) = (f*,f) and for (R,R):
(2.3) E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)E R·NR ≥ (2/p)E R·NR, because 2(p−1) ≥ p.
With (2.2) and E R² = E|f|^p: **E|f|^{p−2}f·Nf ≥ (2c₀/p)d^{1−1/p}E|f|^p, and 2c₀ > 2/8.4 > 2/17. L1 is proved**, even with 2/(8.4p) instead of 2/(17p). ∎

## 3. L2

Let f ∈ T_d, f_t = e^{−tN}f ∈ T_d, G(t) = E|f_t|^p. As p > 1, G is C¹ and by L1 G′(t) = −pE|f_t|^{p−2}f_t·Nf_t ≤ −(2/17)d^{1−1/p}G(t). So for all p ≥ 2
(3.1) ‖e^{−tN}f‖_p ≤ exp(−(2/(17p))d^{1−1/p}t)‖f‖_p.
If p ≥ log d (natural logarithm), then d^{−1/p} = exp(−(log d)/p) ≥ e^{−1}, so the rate in (3.1) is at least (2/(17e))·d/p, and 2/(17e) = 0.0432… > 1/24. **L2 is proved.** With 2c₀ instead of 2/17 one gets 2c₀/e = 0.0879… > 1/12, i.e. ‖e^{−tN}f‖_p ≤ e^{−td/(12p)}‖f‖_p. ∎

## 4. Remarks

**What is proved.** L1, L2, L3 as stated, no gap known to me. Constants I can prove: L1 with 2/(8.4p) instead of 2/(17p); L2 with 12 instead of 24; L3 with E R(I−e^{−sN})R instead of sE R·NR, see (1.3). (3.1) holds for all p ≥ 2, without p ≥ log d. In L2, log is the natural logarithm; with log₂ the hypothesis is stronger, so L2 also holds.
**Order of the choices.** p, n, d, f are given; a = 1−1/p; s = 2artanh((2d)^{−a}) depends only on p and d. No constant depends on n or f.
**What is not claimed.** Nothing about the sharpness of d^{1−1/p}/p or of d/p, and no decay linear in d for fixed p > 2.
**Standard facts used without proof.** Cauchy–Schwarz, Parseval, the maximum principle for bounded holomorphic functions with finitely many exceptional boundary points, conformal maps of sectors. No paper was used.
**Extra, not part of the verdicts: a better exponent for fixed p.** 1−1/p in L1 can be replaced by (2/π)arccos(1/p) = 1−(2/π)arcsin(1/p) > 1−1/p, with some c_p > 0 instead of 2/(17p) (for p = 2 this is 2/3 instead of 1/2). Let q = 2p/(p−1), β = arccos(1/p). For ξ ≠ 0, h ∈ ℂ² the derivative D of ξ ↦ |ξ|^{q−2}ξ in the direction h has a scalar product with h in the disc with centre |ξ|^{q−2}(|h|²+(q−2)κ²/2) and radius |ξ|^{q−2}(q−2)κ²/2, κ ≤ |h|; so its argument is at most arcsin((q−2)/q) = arcsin(1/p). Integrating along segments and differentiating the L^q norm in r = |z|, one sees that e^{−zN} is a contraction of L^q({−1,1}ⁿ;ℂ²) for |arg z| ≤ β, and by Hölder |φ(e^{−z})| ≤ E|f|^p there. The set {0}∪{e^{−z} : |arg z| < β} is a Jordan domain with an analytic corner of angle 2β at 1, so its Riemann map Φ with Φ(0) = 0 satisfies 1−|Φ(e^{−s})| ≥ c_p′s^{π/(2β)} for 0 < s ≤ 1 (Pommerenke, Boundary Behaviour of Conformal Maps, Thm 3.9). Now argue as in 2.2–2.4 with s = d^{−2β/π}.
**Numerical checks (not part of the proofs).** On 40000 random f each (n ≤ 5): L3 and (1.3); Lemma 2.1; (2.1) and (2.2) on T_d; the sector bound of the last remark. Minimisation for L1 (nine pairs (n,d), n ≤ 6, p = 2, 3, 6, 12, 30): the smallest value of p·E|f|^{p−2}f·Nf/(d^{1−1/p}E|f|^p) found is 2, the claim is 2/17. No violation.
Finished: 30 December 2026, 15:59 Pacific.
