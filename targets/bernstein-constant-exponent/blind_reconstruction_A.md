Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `bernstein-constant-exponent` (N156)

Monday 21 December 2026. Started 15:30 PT, first version 15:41 PT, complete version 15:58 PT. Read: the rules, the statements-only brief,
`targets/ROLES.md`, the sheets N155 and N156, `targets/bernstein-extremal-structure/constructor_A.md`, and literature. No other file of the target folder was opened and no git history was used. For the record: after the proofs were complete, a hygiene check with `git status` displayed the
name (not the content) of one other file of this folder, an audit script.

## 0. Verdicts

| Claim | Verdict | Where | Uses the structure theorem of N155? |
|---|---|---|---|
| **P1** (p → 0) | **VALID**, complete proof | Section 3 | no, only μ(p) = dist(\|x\|^p, E_1) |
| **P3** (p → ∞, constant 3/16) | **VALID**, complete proof | Sections 4, 5 | yes: T1, C6 |
| **P2** (analyticity) | **VALID**, complete proof | Section 6 | yes: T1, C6, Lemma 9.1 |
| **P4** (even integers) | **VALID**, complete proof (short; does not need P2) | Section 2 | no (R(2k) read as the continuous extension; by P2 it is also the analytic one) |
| **P5** (literature) | **VALID WITH TWO CORRECTIONS** | Section 7 | - |

Corrections to P5. (i) *The existence of the limit in P4 is implied by print:* Bernstein states in 1938 that L(p) = πμ(p)/|sin(πp/2)| is a continuous function of p > 0; this gives
μ(p)/|p−2k| → L(2k)/2. The number dist(x^{2k}log|x|, E_1) is also in print (Bernstein 1946). Only the identification of the two numbers was not found stated; it is a three-line
argument (Section 2). (ii) The 2026 deposit contains more than "exponentially small": it has 0 ≤ R − λ ≤ 3^{−p} + (1−λ)e^{2−2p} for p > 1, and the continuity and positivity of R at the
even integers. The constant 3/16, the analyticity and the second term for p → 0 are not there.

I know of no gap in Sections 2–6. By-products. (a) For every p > 0 not an even integer R(p) is *exactly* the norm of an explicit positive integral operator whose weight contains the boundary function u (Theorem A). In particular
λ(p) < R(p), and R(p) ≥ λ(p) ≥ 2p/(2p+1). (b) A sharper form of P1: μ(p) = (1/2)·max_{y>0}(y^p − y²/4) + O(p²log²(1/p)).

---

## 1. Conventions and imported results

E_1: entire functions of exponential type at most 1. It is a linear space. s = sin(πp/2). C, c are positive constants; what they depend on is said when it matters.
dist(f) = inf_{G∈E_1} sup_ℝ |f − G|. For f(x) = |x|^p this is μ(p) when p is not an even integer (**[B]**, Bernstein; part of the setting; also T1(a) below).

**[PL]** (Boas, *Entire functions*, Thm 6.2.4) If G ∈ E_1 and |G| ≤ M on ℝ, then |G(z)| ≤ M e^{|Im z|} in ℂ. The proof is by Phragmén–Lindelöf in a half-plane and applies also to G(z)(z+i)^{−a} in Im z > 0, a ≥ 0.

**[PW]** X := even functions D ∈ E_1 with ‖D‖² = ∫_ℝ|D|² < ∞ (complex Hilbert space). D ↦ (D(πk))_{k≥0} is an isomorphism of X onto ℓ²(ℕ_0), since ‖D‖² = πΣ_{k∈ℤ}|D(πk)|² (sampling theorem). Moreover ∫_ℝ|D(x+iη)|²dx ≤ e^{2|η|}‖D‖².
So by the mean value property Σ_k sup_{B(ξ_k,1)}(|D|² + |D'|²) ≤ C‖D‖² for every sequence with ξ_{k+1} − ξ_k ≥ c > 0 (C depends on c), and ‖D‖_∞ ≤ C‖D‖.

**From `bernstein-extremal-structure/constructor_A.md`** (hypothesis everywhere: p > 0 is not an even integer). F is the extremal function, L = μ(p)/|s|, σ = (−1)^{[p/2]}, σs = |s|.
* **T1**: F(z) = z^p + σμ(p)cos φ(z) for Re z ≥ 0, φ(z) = −iψ(iz), ψ: H → H conformal, continuous on the closed half-plane, ψ(0) = 0, ψ(−z̄) = −\overline{ψ(z)}; on ℝ, ψ = u + iv, u odd, v even; for x > 0: u > 0, 0 < v < π,
  **(EQ)** L sin v(x) sinh u(x) = x^p. v increases strictly from 0 to π on [0,∞); ψ is analytic across ℝ∖{0}. With ρ = π − v, ρ(x) = O(|x|^p e^{−|x|}), and ψ(z) = z + iπ − (1/π)∫_ℝ ρ(t)dt/(t−z), ψ(z) − z → iπ uniformly as z → ∞ in the closed half-plane. F is unique.
* **C6**: φ(x) − x increases from 0 to π on [0,∞), φ' > 1 on (0,∞), u(x) > x for x > 0; | |x|^p − F | = μ(p) exactly at ±x_k, φ(x_k) = πk, and x_k − π(k−1) → 0.
* **Lemma 9.1**: if 0 < x_1 < x_2 < …, limsup(x_k − π(k−1)) < π/2, and D ∈ E_1 is bounded on ℝ and has at least 2#{k: x_k ≤ r} zeros in |z| ≤ r for every r > 0, then D ≡ 0. (I re-checked the proof: Jensen gives ∫_1^r n(t)dt/t ≤ 2r/π + O(1), the zeros
  give at least 2J + (1 − 2h/π − o(1))log J at r = πJ + O(1), h < π/2 the limsup.)

**Standard tools** (quoted from memory, with their usual hypotheses): the theorems of Morera, Rouché, Montel, Helly (monotone functions with values in a fixed bounded interval have a pointwise convergent subsequence), Plemelj's jump formula for a density that is smooth near the point, Hilbert's inequality;
Fredholm index (compact perturbations do not change it). *Implicit function theorem:* Z_1, Z_2 complex Banach spaces, M holomorphic near (p_0,z_0) ∈ ℂ × Z_1 with values in Z_2, M(p_0,z_0) = 0, ∂_zM(p_0,z_0): Z_1 → Z_2 an isomorphism; then near (p_0,z_0) the zero set of M is the graph of a holomorphic map p ↦ z(p).

Two formulas that follow at once. For z ∈ H, ∫_0^∞(1/(t−z) − 1/(t+z))dt = iπ; ρ is even; hence
(1.1) ψ(z) − z = (1/π)∫_0^∞ v(t)[1/(t−z) − 1/(t+z)]dt = (1/π)∫_0^∞ log((t+z)/(t−z)) dv(t) (parts; v(0) = 0; the logarithm that vanishes at t = ∞),
(1.2) φ(y) = y + (2/π)∫_0^∞ v(t) y/(t²+y²) dt, y > 0; and u(x) − x = (1/π)∫_0^∞ log|(t+x)/(t−x)| dv(t), x > 0 (let z → x in (1.1); v is C¹ near x, so the logarithmic singularity is harmless).

---

## 2. A bounded representative of |x|^p modulo E_1; proof of P4

For p > 0, y > 0 put
 K_p(y) = (2/π)∫_0^∞ t^{p+1}/((y²+t²)cosh t) dt, K_p(0) = (2/π)∫_0^∞ t^{p−1}/cosh t dt, **q_p(y) = K_p(y) cos y**. It is continuous on [0,∞) and |q_p| ≤ K_p(0).

**Lemma 2.1.** Let k ≥ 1 be an integer, p > 0, |p − 2k| < 2, and for y > 0 let
 S_p^{(k)}(y) = −(y^p − y^{2k})/sin(πp/2) for p ≠ 2k, S_{2k}^{(k)}(y) = −(2/π)(−1)^k y^{2k} log y.
Then J_p^{(k)} := q_p − S_p^{(k)} extends from (0,∞) to an even entire function of exponential type ≤ 1, real on ℝ; it is continuous in (p,y), y ∈ ℂ.

*Proof.* Let ε = p − 2k ∈ (−2,2). First, for y > 0,
 (2.1) (y^ε − 1)/sin(πε/2) = (2/π)∫_0^∞ t^{ε+1}[1/(1+t²) − 1/(y²+t²)]dt (left side := (2/π)log y if ε = 0).
For −2 < ε < 0 this follows from ∫_0^∞ t^{ε+1}/(y²+t²)dt = −y^ε(π/2)/sin(πε/2); both sides are analytic for |Re ε| < 2 (the integrand is O(t^{Re ε+1}) at 0 and O(t^{Re ε−3}) at ∞). Since sin(πp/2) = (−1)^k sin(πε/2), J_p^{(k)}(y) = (2/π)∫_0^∞ N(y,t)dt with
 N(y,t) = (−1)^k y^{2k}t^{ε+1}/(1+t²) + [t^{p+1}cos y/cosh t − (−1)^k t^{ε+1}y^{2k}]/(y²+t²).
For fixed t the bracket is even and entire in y and vanishes at y = ±it (t^{p+1} − t^{ε+1+2k} = 0), so N(·,t) is even and entire. Let |y| ≤ r, r ≥ 1. If t ≥ 2(r+2), then |y²+t²| ≥ 3t²/4 and, combining the first and the last term,
|N| ≤ 2r^{2k}(r²+1)t^{ε−3} + 2t^{p−1}e^r/cosh t. If t < 2(r+2), use the maximum principle on |y| = r_1, r_1 ∈ {r+1, r+2} with |t − r_1| ≥ 1/2; there |y²+t²| ≥ |r_1−t|(r_1+t) ≥ 1, so |N| ≤ 2(r+2)^{2k}t^{ε+1} + t^{p+1}e^{r+2}/cosh t. As ε + 1 > −1 and ε − 3 < −1, the integral
converges locally uniformly in y ∈ ℂ and p, and |J_p^{(k)}(y)| ≤ C(1+|y|)^{C}e^{|y|}. ∎

**Definition.** L(p) := dist(q_p(|x|)) for every p > 0, and **R(p) := πL(p)/Γ(p)**.
If p is not an even integer, q_p(|x|) + |x|^p/s ∈ E_1 by Lemma 2.1 (take any k with |p−2k| < 2), so L(p) = μ(p)/|s|, and R is the R of the statement. If p = 2k, L(2k) = (2/π)dist(x^{2k}log|x|).

**Lemma 2.2.** L is continuous on (0,∞) and L ≤ K_p(0).
*Proof.* |dist(f) − dist(g)| ≤ sup|f−g|, and sup_y|q_p − q_{p'}| ≤ (2/π)∫_0^∞|t^{p−1} − t^{p'−1}|/cosh t dt → 0 as p' → p. ∎

**Proof of P4.** As p → 2k: μ(p)/|p−2k| = L(p)·|sin(πp/2)|/|p−2k| → (π/2)L(2k). By the definition of R this is Γ(2k)R(2k)/2, and by the formula for L(2k) it is dist(x^{2k}log|x|), the distance from x^{2k}log|x| to E_1. ∎
It is positive: if dist(f) = 0 for f = q_{2k}(|x|), then f ∈ E_1 (normal family by [PL]), so x^{2k}log|x| would be the restriction of an entire function. (Also R(2k) ≥ 4k/(4k+1) by (4.6) and continuity.)

---

## 3. Proof of P1 (elementary)

0 < p ≤ p_0 small, s = sin(πp/2) > 0, P := p log(1/p); constants are absolute. Let m := max_{y≥0}(y^p − y²/4). The derivative vanishes only at y_*, y_*^{2−p} = 2p, so the maximum is there. Since log y_*² = (2/(2−p))log(2p) = log(2p) + O(P), we have
y_*² = 2p(1+O(P)), y_*^p = 1 + (p/2)log(2p) + O(P²), so
 (3.1) m = 1 − (p/2)log(e/(2p)) + O(P²).
**Claim: |μ(p) − m/2| ≤ CP².** With (3.1) this is P1.

**3.1 Upper bound.** Let j(x) = sin x/x, j(0) = 1. From |x|^p = (2s/π)∫_0^∞ t^{p−1}x²/(x²+t²)dt define
 I(x) = (2s/π)∫_0^∞ t^{p+2}/((x²+t²)sinh t)dt, F_1(x) = |x|^p + j(x)I(x) = (2s/π)∫_0^∞ t^{p−1}·[x² + (t³/sinh t)j(x)]/(x²+t²)dt.
*F_1 ∈ E_1:* the bracket is even and entire in x and vanishes at x = ±it because j(it) = sinh t/t. By the maximum principle on |x| = r_1 ∈ {r+1,r+2}, |t−r_1| ≥ 1/2, the quotient is for |x| ≤ r at most 2[(r+2)² + (t³/sinh t)e^{r+2}]/(r+1+t); times t^{p−1} this is integrable for 0 < p < 1, with integral ≤ C_p(1+r)²e^r.

*Properties of I.* I is even, positive, decreasing in |x|. I_0 := I(0) = (2s/π)∫_0^∞ t^p/sinh t dt = (p+O(p³))(1/p + O(1)) = 1 + O(p). For |x| ≥ 1, I(x) ≤ (2s/π)x^{−2}∫_0^∞ t^{p+2}/sinh t dt ≤ Cp. For 0 < y = |x| ≤ 1 put θ = y^p − (I_0 − I(x)). Then θ = (2s/π)∫_0^∞ t^p(1/t − 1/sinh t)y²/(y²+t²)dt,
and 0 ≤ 1/t − 1/sinh t ≤ min(t/6, 1/t), 2s/π ≤ p give
 (3.2) 0 ≤ θ ≤ p[(1/6)∫_0^1 t^{p+1}min(1,y²/t²)dt + y²∫_1^∞ t^{p−3}dt] ≤ p y²(2 + log(1/y)) ≤ 2py.

*The approximant.* β := m/2 + KP², γ := I_0 − 2β, F := F_1 − β cos x − γj(x) ∈ E_1. Its error is
 e(x) := |x|^p − F(x) = β cos x + j(x)(γ − I(x)); e(0) = −β.
By (3.1), |1−2β| ≤ C_2P for p small (C_2 absolute, p ≤ p(K)), and 1/4 ≤ β ≤ 1.

(i) *|x| ≥ 1.* |γ − I(x)| ≤ |I_0−1| + |1−2β| + I(x) ≤ CP, so |e(x)| ≤ (β² + (γ−I(x))²)^{1/2} ≤ β + CP².
(ii) *0 < y = |x| ≤ 1, upper estimate.* Here γ − I(x) = y^p − 2β − θ, so e = β cos y + j(y)(y^p − 2β − θ), 5/6 ≤ j ≤ 1, θ ≥ 0.
 If y² ≤ C_1P: y^p ≤ m + y²/4 gives y^p − 2β ≤ y²/4 − 2KP², so e ≤ β(1 − y²/2 + y⁴/24) + y²/4 − (5/3)KP² = β + (y²/4)(1−2β) + βy⁴/24 − (5/3)KP² ≤ β + (C_1C_2 + C_1²)P² − (5/3)KP².
 If y² ≥ C_1P: y^p − 2β ≤ 1 − 2β ≤ C_2P, so e ≤ β − (11/24)βy² + C_2P ≤ β as soon as (11/96)C_1 ≥ C_2.
 Choose C_1 = 9C_2, then K large: e ≤ β on [−1,1]. (C_2 does not depend on K: take p so small that KP² ≤ P.)
(iii) *0 < y ≤ 1, lower estimate.* e + β = β(1 + cos y − 2j(y)) + j(y)y^p − j(y)θ. Since cos y ≥ 1 − y²/2 and j(y) ≤ 1 − y²/6 + y⁴/120, 1 + cos y − 2j(y) ≥ −y²/6 − y⁴/60 ≥ −y²/5. With y^p ≥ y and (3.2): e + β ≥ (5/6)y − y²/5 − 2py ≥ 0 for p ≤ 1/4.
Hence sup_ℝ|e| ≤ β + CP² ≤ m/2 + C'P², i.e. **μ(p) ≤ m/2 + C'P².**

**3.2 Lower bound.** Let F ∈ E_1 with M = sup_ℝ| |x|^p − F | < ∞, and δ ∈ (0,1), Ω(z) = (z² − δ²)sin z. Its zeros 0, ±δ, ±πk (k ≥ 1) are simple, and
 Ω'(0) = −δ², Ω'(±δ) = 2δ sin δ, Ω'(±πk) = (−1)^k(π²k² − δ²).
Since |F(x)| ≤ C(1+|x|)^p on ℝ, [PL] gives |F(z)| ≤ C(1+|z|)^p e^{|Im z|}. On |z| = π(N+1/2), |sin z| ≥ ce^{|Im z|}; so ∮F/Ω dz = O(N^{p−1}) → 0 and Σ_λ F(λ)/Ω'(λ) = 0 over the zeros λ (absolutely convergent). Therefore |Σ_λ|λ|^p/Ω'(λ)| ≤ M Σ_λ 1/|Ω'(λ)|, i.e. |A| ≤ MB with
 A = δ^p/(δ sin δ) + 2Σ_{k≥1}(−1)^k(πk)^p/(π²k²−δ²), B = 1/δ² + 1/(δ sin δ) + 2Σ_{k≥1}1/(π²k²−δ²).
As Σ1/(π²k²) = 1/6, δ²B = 2 + δ²/2 + O(δ⁴). As 2Σ(−1)^k/(π²k²) = −1/6 and 0 ≤ (πk)^p − 1 ≤ p(πk)^p log(πk), δ²A = δ^p(1 + δ²/6 + O(δ⁴)) − δ²/6 + O(pδ² + δ⁴) = δ^p + O(δ²|δ^p − 1| + pδ² + δ⁴).
Take δ² = 2p: δ²A = 1 + (p/2)log(2p) + O(P²), δ²B = 2(1 + p/2 + O(p²)), and M ≥ A/B = (1/2)(1 + (p/2)log(2p) − p/2) + O(P²) = m/2 + O(P²). So **μ(p) ≥ m/2 − CP².** ∎

**The consequence.** (μ(p) − 1/2)/p = −(1/4)log(e/(2p)) + o(1) → −∞. If μ = f on (0,ε) with f meromorphic at 0, then f is bounded near 0 along (0,ε), hence holomorphic at 0, f(0) = 1/2, and (f(p) − 1/2)/p would be bounded: contradiction. ∎
(So also R(p) = 2μ(p)(1 + O(p)) → 1, while λ(p) ≤ 2π/Γ(p) → 0 as p → 0, by Hilbert's inequality and t^p e^{−t} ≤ 1: R and λ are close only for large p.)

*Where the terms come from:* the extremal error has the points 0 and ±x_1, x_1 ≈ (2p)^{1/2}, and is close to (1/2)cos x beyond; the balance is y^p against y²/4 at y = x_1.

---

## 4. An exact eigenvalue identity

For a measurable weight W ≥ 0 on (0,∞) let T_W be the operator on L²(0,∞) with kernel (W(x)W(t))^{1/2}/(x+t). It is positive, since 1/(x+t) = ∫_0^∞ e^{−(x+t)τ}dτ. With w_0(t) = t^p e^{−t}: λ(p) = (2/Γ(p))‖T_{w_0}‖.

**Theorem A.** Let p > 0 not be an even integer, u as in T1, and
 **w(t) = t^p e^{−t}/(1 − e^{−2u(t)})**, t > 0.
Then ‖T_w‖ < ∞, R(p) = (2/Γ(p))‖T_w‖ (an eigenvalue), and there is a bounded continuous g > 0 on [0,∞) with
 (4.1) (πL/2) g(x) = ∫_0^∞ w(t)g(t)/(x+t) dt, x ≥ 0.

*Proof.* Put A(z) = (1/π)∫_0^∞ v(t)[1/(t−z) − 1/(t+1)]dt and a = e^A, analytic in ℂ∖[0,∞), a(z̄) = \overline{a(z)}, a > 0 on (−∞,0). Let g(x) = a(−x).

*Step 1 (jump).* By (1.1), ψ(z) − z = A(z) − A(−z) in H. So A extends analytically from H across (0,∞), and for x > 0: a(x+i0) = a(−x)e^{u(x)−x+iv(x)}, a(x−i0) = \overline{a(x+i0)}. By (EQ), e^{u}sin v = e^{u}x^p/(L sinh u) = 2x^p/(L(1−e^{−2u})). Hence
 (4.2) a(x+i0) − a(x−i0) = 2i a(−x)e^{−x}e^{u}sin v = (4i/L) w(x)g(x).
*Step 2 (size).* From cos φ = σ(F − z^p)/μ(p), F even, F(0) = σμ(p): |1 − cos φ(z)| ≤ C|z|^{min(p,2)} near 0 in Re z ≥ 0, so |φ(z)| ≤ C|z|^κ, κ = min(p,2)/2; thus v(x), u(x) = O(x^κ) as x → 0+. If Re ζ ≤ 0 then |t − ζ| ≥ max(t,|ζ|). So A(ζ) is bounded for Re ζ ≤ 0, |ζ| ≤ 1, and, writing v = π − ρ,
A(ζ) = −log(−ζ) + const + O(1/|ζ|) for Re ζ ≤ 0, |ζ| ≥ 1. For Re z ≥ 0, Im z > 0 use A(z) = (ψ(z) − z) + A(−z), where ψ(z) − z is bounded. Together with the symmetry: a = O(1) near 0 and **a(z) = O(1/|z|)** at infinity, uniformly in ℂ∖[0,∞). In particular g is bounded.
By (EQ), w = (L/2)e^{u−t}sin v, so w = O(t^κ) at 0; and since u(t) > t (C6),
 (4.3) w_0(t) < w(t) ≤ w_0(t)/(1−e^{−2t}) ≤ w_0(t)(1 + 1/(2t)).
*Step 3 (Cauchy integral).* Let a_1(z) = (2/(πL))∫_0^∞ w(t)g(t)/(t−z)dt. The density is real-analytic on (0,∞), so a_1 has continuous boundary values there, with the jump (4.2). So a − a_1 is analytic in ℂ∖{0}. Since ∮_{|z|=r}|dz|/|t−z| ≤ C(r/(r+t))(1 + log⁺(r/|t−r|)), wg = O(t^κ) at 0 and exponentially small at ∞,
∮_{|z|=r}|a−a_1||dz| → 0 as r → 0 and is O(1) as r → ∞. Hence all Laurent coefficients of a − a_1 vanish: a = a_1. At z = −x this is (4.1).
*Step 4 (norm).* f = w^{1/2}g is positive, f ∈ L²(0,∞) by Step 2, and T_wf = (πL/2)f by (4.1). For a symmetric kernel k ≥ 0 and f > 0 with ∫k(x,t)f(t)dt = Λf(x) one has |⟨Th,h⟩| ≤ ∬k·(1/2)(h(x)²f(t)/f(x) + h(t)²f(x)/f(t)) = Λ‖h‖². So ‖T_w‖ = πL/2 = Γ(p)R(p)/2. ∎

**Comparison with λ.** T_{w_0} is of trace class (trace ∫w_0/(2t) = Γ(p)/2) with a positive kernel. So its largest eigenvalue Λ_0 = Γ(p)λ(p)/2 = max⟨T_{w_0}f,f⟩/‖f‖² has a positive eigenfunction (replace f by |f|), which we write as w_0^{1/2}g_0, Λ_0g_0(x) = ∫w_0(t)g_0(t)/(x+t)dt. Let Λ = πL/2. By Tonelli
Λ∫w_0g_0g = ∬w_0(x)g_0(x)w(t)g(t)/(x+t) = Λ_0∫w g g_0. (Everything is finite: g is bounded, w_0^{1/2}g_0 ∈ L², g_0(t) ≤ C(∫_0^∞ w_0(τ)dτ/(t+τ)²)^{1/2} ≤ C't^{−1/2}, w = O(t^κ) at 0.) Hence, *exactly*,
 **(4.4) (R(p) − λ(p))/λ(p) = ∫_0^∞(w − w_0)g g_0 dt / ∫_0^∞ w_0 g g_0 dt > 0,** with (4.5) w − w_0 = t^p e^{−3t}e^{−2(u−t)}/(1−e^{−2u}).
Finally, testing T_{w_0} on w_0^{1/2}: if X, T are independent with density w_0/Γ(p+1), X+T has a Gamma law of index 2p+2 and E(X+T)^{−1} = 1/(2p+1). So
 (4.6) 2p/(2p+1) ≤ λ(p) ≤ 1, the upper bound because the trace is 1.

*Meaning.* If e^{−2u} is dropped, the nonlinear equation (EQ) becomes linear and its solution is given by the top eigenfunction of the operator of λ(p): e^{ψ(z)−z} = a(z)/a(−z). The correction e^{−2u} ≤ e^{−2t} gives the factor 3^{−p}.

---

## 5. Proof of P3

p ≥ 7 not an even integer, p → ∞; C, c do not depend on p. (Even p follow at the end by continuity.)

**5.1 Shape of g and g_0.** Let (W,h) be (w,g) or (w_0,g_0). h(x) is proportional to ∫W(t)h(t)/(x+t)dt; so h decreases and xh(x) increases, and h(p)min(1,p/t) ≤ h(t) ≤ h(p)max(1,p/t). Normalize h so that h(x) = ∫dm(t)/(x+t), dm = Wh dt/∫Wh. Let T have the density w_0/Γ(p+1). E T^{−j} = Γ(p+1−j)/Γ(p+1) = O(p^{−j}) for 1 ≤ j ≤ 6, E(T−p)² = p+2.
By (4.3), ∫Wh ≥ h(p)Γ(p+1)E[p/(p+T)] ≥ h(p)Γ(p+1)/3 (Jensen), so dm ≤ 3(1+1/(2t))(1+p/t)·(law of T), and by Cauchy–Schwarz
 ε_p := ∫(|t−p|/t)dm(t) ≤ 3(p+2)^{1/2}(E[T^{−2}(1+1/(2T))²(1+p/T)²])^{1/2} ≤ Cp^{−1/2}
(expand the squares: the second expectation is O(p^{−2})). Since |p/(pτ+t) − p/(pτ+p)| = (|t−p|/t)·pt/((pτ+t)(pτ+p)) ≤ |t−p|/t,
 (5.1) p h(pτ) = 1/(1+τ) + O(p^{−1/2}) uniformly for τ ≥ 0, for h = g and h = g_0.

**5.2 The denominator.** p²∫w_0gg_0dt = Γ(p+1)E[(pg)(pg_0)(T)] = Γ(p+1)(1/4 + O(p^{−1/2})), because |(1+τ)^{−2} − 1/4| ≤ |τ−1| and E|T/p − 1| = O(p^{−1/2}).

**5.3 v is almost a step.** L = Γ(p)R/π ≥ Γ(p)λ/π ≥ Γ(p+1)/(π(p+1)) by (4.6). By (EQ) and u > t, sin v(t) ≤ t^p/(L sinh t) ≤ π(p+1)t^p/(Γ(p+1)sinh t). For t ≤ 1 this is ≤ π(p+1)/Γ(p+1). For t ≥ 1, sinh t ≥ (2/5)e^t and Stirling give sin v(t) ≤ Cp(τe^{1−τ})^p, τ = t/p.
The function τe^{1−τ} increases on (0,1), decreases on (1,∞), and is 1 at τ = 1. So for fixed κ ∈ (0,1/4), sin v ≤ Ce^{−cp} on [0,(1−κ)p] and on [(1+κ)p,∞), c = c(κ) > 0. v is continuous and monotone, v(0) = 0, v(∞) = π; therefore
 (5.2) η_p := v((1−κ)p) + π − v((1+κ)p) ≤ C_κe^{−c_κp}.

**5.4 u at p/3.** Let Y have the density 3^{p+1}t^pe^{−3t}/Γ(p+1), i.e. Y = T/3 in law; Y/p → 1/3 in probability; the density of Y is at most 3/(2πp)^{1/2}. *Claim:* u(Y) − Y → log 2 in probability. Let x = τp, τ ∈ [1/4,1/2], and split (1.2), u(x) − x = (1/π)∫_0^∞ log|(t+x)/(t−x)|dv(t), a positive integrand:
 – over |t−p| ≤ κp: log((t+x)/(t−x)) = 2artanh(x/t) lies between 2artanh(τ/(1+κ)) and 2artanh(τ/(1−κ)), and the mass of dv/π is between 1 − η_p/π and 1;
 – over t > (1+κ)p: between 0 and η_p·2artanh(1/2);
 – over t < (1−κ)p: ω(x) ≥ 0 with ∫_{p/4}^{p/2}ω(x)dx ≤ (1/π)∫_0^{(1−κ)p}dv(t)·∫_{p/4}^{p/2}log((t+x)/|t−x|)dx ≤ η_p·Cp (scale x, t by p). As the density of Y is O(p^{−1/2}), E[ω(Y); p/4 ≤ Y ≤ p/2] ≤ Cp^{1/2}η_p → 0.
So with probability → 1, u(Y) − Y is within o(1) of the interval [2artanh((Y/p)/(1+κ)), 2artanh((Y/p)/(1−κ))]. Let p → ∞, then κ → 0: the limit is 2artanh(1/3) = log 2.

**5.5 The numerator.** By (4.5) and 0 ≤ 1/(1−e^{−2u}) − 1 = 1/(e^{2u}−1) ≤ 1/(2t),
 p²∫(w−w_0)gg_0dt = Γ(p+1)3^{−p−1}E[e^{−2(u(Y)−Y)}(1+O(1/Y))(pg)(pg_0)(Y)].
Here 0 < e^{−2(u−t)} < 1; E[1/Y] = 3/p; (pg)(pg_0)(Y) → (1+1/3)^{−2} = 9/16 in probability and is bounded; e^{−2(u(Y)−Y)} → 1/4 in probability. So the expectation tends to 9/64.

**5.6 End.** By (4.4): (R−λ)/λ = 3^{−p−1}(9/64 + o(1))/(1/4 + o(1)) = 3^{−p}(3/16 + o(1)). By (4.6) λ → 1. So 3^p(R − λ) → **3/16** as p → ∞ outside the even integers. R is continuous (Lemma 2.2), λ is continuous (T_{w_0} depends continuously on p in the Hilbert–Schmidt norm: dominated convergence with W(x)W(t)/(x+t)² ≤ W(x)W(t)/(4xt), W the supremum of w_0 over p' near p); so the bound |3^p(R−λ) − 3/16| ≤ ε, valid for non-even p ≥ p_ε, extends to the even integers ≥ p_ε. ∎

*The three factors:* 3^{−p−1} from the masses, 1/4 = ((p−t)/(p+t))² at t = p/3 from e^{−2(u−t)}, and (g(p/3)/g(p))² = (3/2)² = 9/4.

---

## 6. Proof of P2

**Theorem B.** L (hence R = πL/Γ > 0) is real-analytic on (0,∞). There are real-analytic functions 0 < x_1(p) < x_2(p) < … on (0,∞) such that for p not an even integer | |x|^p − F | = μ(p) exactly at x = 0, ±x_1(p), ±x_2(p), …. For p = 2k the same holds for x^{2k}log|x| and a best approximant.

**6.1 Solutions.** Let p_0 > 0. A *solution* at p_0 is a pair (ℓ_0,Ψ_0), ℓ_0 > 0, Ψ_0 ∈ E_1 even, real and bounded on ℝ, such that
 (6.1) e_0(y) := ℓ_0q_{p_0}(y) + Ψ_0(y) = cos φ_0(y), y ≥ 0,
where φ_0 is continuous on [0,∞), φ_0(0) = 0, real-analytic on (0,∞), φ_0' ≥ 1, and φ_0(y) − y → π as y → ∞.

**Lemma 6.1.** There is a solution at every p_0 > 0, with ℓ_0 = 1/L(p_0).
*Proof.* (a) *p_0 = p not an even integer.* By T1, cos φ(y) = σ(F(y)−y^p)/μ = (F(y) − y^p)/(sL) for y ≥ 0, since μσ = sL. By Lemma 2.1 −y^p/s = q_p(y) − (even function in E_1, real on ℝ). So cos φ = q_p/L + Ψ_p with Ψ_p ∈ E_1 even and real; |Ψ_p| ≤ 1 + K_p(0)/L on ℝ. The rest is C6.
(b) *p_0 = 2k.* Let p → 2k, p ≠ 2k, with φ_p, v_p, Ψ_p from (a). By Lemma 2.2 and (4.6) (R ≥ λ ≥ 2p/(2p+1)), L(p) → L(2k) > 0. By [PL] |Ψ_p(z)| ≤ Ce^{|Im z|}. By (1.2) φ_p(y) = y + (2/π)∫_0^∞ v_p(t)y/(t²+y²)dt with v_p increasing from 0 to π. By Helly's and Montel's theorems, along a sequence v_p → v_* pointwise and
Ψ_p → Ψ_* locally uniformly in ℂ. By dominated convergence φ_p(y) → φ_*(y) := y + (2/π)∫_0^∞ v_*(t)y/(t²+y²)dt = y + (2/π)∫_0^∞ v_*(yτ)dτ/(1+τ²) for y > 0, and cos φ_* = q_{2k}/L(2k) + Ψ_* on (0,∞). φ_* is real-analytic, φ_*(y) − y is non-decreasing (last formula, v_* is monotone) with values in [0,π]; so φ_*' ≥ 1.
*No loss at infinity:* sin v_p(x) ≤ x^p/(L(p)sinh x) by (EQ) and u > x. So there is X_0, independent of p near 2k, with sin v_p ≤ 1/2 on [X_0,∞). As v_p is continuous and tends to π, v_p ≥ 5π/6 on [X_0,∞), hence π − v_p(x) ≤ (π/2)sin v_p(x) ≤ Cx^{2k+1}e^{−x} there. So π − v_* is integrable, being bounded on [0,X_0], and φ_*(y) − y = π − (2/π)∫_0^∞(π−v_*(t))y/(t²+y²)dt → π.
*At 0:* cos φ_*(0+) = q_{2k}(0)/L(2k) + Ψ_*(0) = lim(q_p(0)/L(p) + Ψ_p(0)) = lim cos φ_p(0) = 1, and 0 ≤ φ_*(0+) ≤ π; so φ_*(0+) = 0. ∎

Fix p_0 and a solution. Let x_0 = 0 and φ_0(x_k) = πk, k ≥ 1. Then x_k − π(k−1) → 0 and e_0(x_k) = (−1)^k. For complex y with Re y² > 0, |y²+t²| ≥ max(|y|²,t²), so for Re p > 0
 (6.2) |K_p(y)| ≤ (2/π)|y|^{−2}∫_0^∞ t^{Re p+1}/cosh t dt.
So e_0 extends to a bounded holomorphic function on {Re y > x_1/2, |Im y| < x_1/4}; its derivatives are bounded on slightly smaller strips; as |e_0(x_{k+1}) − e_0(x_k)| = 2, the gaps x_{k+1} − x_k are ≥ c > 0. Also (−1)^ke_0''(x_k) = −φ_0'(x_k)² ≤ −1.
Fix r_0 < min(1, x_1/8) smaller than half of all gaps, and B_k = B(x_k,r_0), k ≥ 1 (disjoint discs in that domain); then r_1 ≤ r_0/2 so small that φ_0(r_1) ≤ π/2, |e_0 − (−1)^k| ≤ 1/2 on B(x_k,r_1), and, with constants independent of k: (−1)^k Re e_0'' ≤ −1/2 on B(x_k,r_1), and |e_0'(y)| ≥ r_1/2 on |y−x_k| = r_1, where e_0' has exactly one zero (x_k) inside.

**6.2 The critical value map.** For q ∈ H^∞(B_k), ‖q‖ < ε_0 := r_0r_1/8, we have |q'| ≤ r_1/4 on |y−x_k| ≤ r_1 (Cauchy). By Rouché e_0' + q' has exactly one zero ξ_k(q) in B(x_k,r_1), and
 V_k(q) := (e_0+q)(ξ_k(q)) = (1/2πi)∮_{|y−x_k|=r_1}(e_0+q)(e_0''+q'')/(e_0'+q')dy
is a holomorphic function of q, bounded uniformly in k, V_k(0) = (−1)^k, V_k'(0)q = q(x_k) (since e_0'(x_k) = 0).

*The equation.* For p ∈ ℂ near p_0, ℓ ∈ ℂ near ℓ_0 and D ∈ X near 0 let
 M(p,ℓ,D) = ( ℓq_p(0) + Ψ_0(0) + D(0) − 1 ; ( V_k(Q_k) − (−1)^k )_{k≥1} ), Q_k = (ℓq_p − ℓ_0q_{p_0} + D)|_{B_k}.
By (6.2) and [PW] (p,ℓ,D) ↦ (Q_k)_k is holomorphic into ℓ²((H^∞(B_k))_k) (note |x_k|^{−2} ∈ ℓ²; differentiation in p gives powers of log t) and vanishes at (p_0,ℓ_0,0). By the Cauchy estimates |V_k(Q_k) − (−1)^k| ≤ C‖Q_k‖ with C independent of k. So M maps a neighbourhood boundedly into ℓ²(ℕ_0). Its components are holomorphic, and a locally bounded ℓ²-valued map with holomorphic components is holomorphic
(on complex lines it is weakly holomorphic: ⟨M,b⟩ is a locally uniform limit of finite sums for b ∈ ℓ²). M(p_0,ℓ_0,0) = 0, and the partial derivative in (ℓ,D) at this point is
 𝓛(δ,D) = ( δq_{p_0}(x_k) + D(x_k) )_{k≥0}, 𝓛: ℂ × X → ℓ²(ℕ_0).

**Lemma 6.2.** 𝓛 is an isomorphism.
*Proof.* *Index 0.* S_1: D ↦ (D(x_{k+1}))_{k≥0} differs from the isomorphism S_0: D ↦ (D(πk))_{k≥0} of [PW] by an operator whose part with indices k ≥ K has norm ≤ C sup_{k≥K}|x_{k+1} − πk| → 0 (mean value theorem and [PW]). So S_1 − S_0 is compact and S_1 is Fredholm of index 0; 𝓛 differs from (δ,D) ↦ (δ;S_1D) by an operator of finite rank; so 𝓛 has index 0.
*Injectivity.* Let 𝓛(δ,D) = 0. By (6.1) q_{p_0}(x_k) = ((−1)^k − Ψ_0(x_k))/ℓ_0. With δ' = δ/ℓ_0, G := δ'Ψ_0 − D ∈ E_1 is even, bounded on ℝ, and G(±x_k) = δ'(−1)^k for all k ≥ 0. If δ' ≠ 0, the function G_r(z) = (G(z)/δ' + \overline{G(z̄)/δ'})/2 ∈ E_1 is real and bounded on ℝ with G_r(±x_k) = (−1)^k. It has a zero in every interval
(x_{k−1},x_k) and (−x_k,−x_{k−1}), so at least 2#{k≥1: x_k ≤ r} zeros in |z| ≤ r. Lemma 9.1 (its hypotheses hold: x_k − π(k−1) → 0) gives G_r ≡ 0, but G_r(0) = 1. If δ' = 0, D vanishes at all ±x_k and is bounded on ℝ, so D = 0 by Lemma 9.1. ∎

By the implicit function theorem for holomorphic maps of Banach spaces there are holomorphic ℓ(p) ∈ ℂ, D(p) ∈ X for |p−p_0| < r with ℓ(p_0) = ℓ_0, D(p_0) = 0, M(p,ℓ(p),D(p)) = 0, and the solution is unique near (ℓ_0,0). By uniqueness and the symmetry (p,ℓ,D) → (p̄,ℓ̄,\overline{D(\bar{·})}), for real p ℓ(p) is real and D(p) is real on ℝ. For real p put
 e_p = ℓ(p)q_p + Ψ_0 + D(p) on [0,∞), x_k(p) = ξ_k(Q_k(p)). Then e_p(0) = 1, e_p(x_k(p)) = (−1)^k, and p ↦ x_k(p) is real-analytic on a neighbourhood of p_0 that does not depend on k.

**Lemma 6.3.** For real p close to p_0: |e_p| < 1 on [0,∞) except at 0, x_1(p), x_2(p), …; and ℓ(p) = 1/L(p).
*Proof.* sup_{y≥0}|e_p − e_0| → 0 as p → p_0 (Lemma 2.2 and ‖D(p)‖_∞ ≤ C‖D(p)‖).
(1) *Near x_k, k ≥ 1:* on [x_k−r_1,x_k+r_1] (−1)^ke_p'' < 0 for p close to p_0, uniformly in k (e_p − e_0 = Q_k(p) is uniformly small on B_k; Cauchy), and e_p'(x_k(p)) = 0 (x_k(p) is real, being the only zero in a symmetric disc). So (−1)^ke_p has there a strict maximum, with value 1; it is > −1 there, by closeness to e_0.
(2) *On the rest of [r_1,∞):* φ_0' ≥ 1 and |y − x_k| ≥ r_1 give |φ_0(y) − πk| ≥ r_1 for all k ≥ 0, so |e_0| ≤ cos r_1 and |e_p| < 1.
(3) *On (0,r_1]:* e_0 ≥ 0 there, so e_p > −1. We show e_p < 1. Since e_0(y) = cos φ_0(y) ≤ cos y, it is enough to find y_0 > 0 independent of p with e_p < 1 on (0,y_0]; on [y_0,r_1] closeness suffices. Take k ≥ 1 with |p_0−2k| < 2. By Lemma 2.1 e_p = ℓ(p)S_p^{(k)} + Φ_p, Φ_p = ℓ(p)J_p^{(k)} + Ψ_0 + D(p), even and entire, Φ_p → Φ_{p_0} locally
uniformly in ℂ. As S_p^{(k)}(0) = 0, Φ_p(0) = 1 and Φ_p(y) = 1 + f(p)y² + O(y⁴), |y| ≤ 1, uniformly in p, f(p) → f(p_0).
 – *p_0 < 2* (k = 1): with p ≤ p̄ := (p_0+2)/2 < 2, S_p^{(1)}(y) = −(y^p−y²)/s ≤ −(y^{p̄} − y²), so e_p − 1 ≤ −cy^{p̄} + Cy² < 0 for small y.
 – *p_0 > 2* (take k ≥ 2): |S_p^{(k)}(y)| ≤ Cy^{min(p,2k)}log(1/y) ≤ Cy^{b}, b > 2, for p near p_0, y ≤ 1/2. At p = p_0, 1 − e_0(y) ≥ 1 − cos y gives f(p_0) ≤ −1/2. So f(p) ≤ −1/4 near p_0 and e_p − 1 ≤ −y²/4 + Cy^{min(b,4)} < 0 for small y.
 – *p_0 = 2* (k = 1): ε = p − 2, |ε| ≤ ε_1. Since sin(πp/2) = −sin(πε/2) and |sin(πε/2)| ≤ π|ε|/2, S_p^{(1)}(y) = −y²(1−y^ε)/sin(πε/2) ≤ −(2/π)y²(1−y^ε)/ε = −(2/π)y²∫_0^{log(1/y)}e^{−ετ}dτ ≤ −(2/π)y²(1−y^{ε_1})/ε_1 (also for ε = 0). For y^{ε_1} ≤ 1/2 this is ≤ −y²/(πε_1).
 So e_p − 1 ≤ −(ℓ_0/2)y²/(πε_1) + C_3y² with C_3 independent of ε_1 (it bounds |f(p)| and the O(y⁴)-term for p in a fixed neighbourhood of 2, where ℓ(p) ≥ ℓ_0/2); choose first ε_1 small, then y_0: e_p < 1 on (0,y_0] for |p−2| ≤ ε_1.
*The value of L.* G_p := −(Ψ_0+D(p))/ℓ(p) ∈ E_1 and q_p(|x|) − G_p(x) = e_p(|x|)/ℓ(p). So L(p) ≤ 1/ℓ(p). If some G ∈ E_1 had sup|q_p(|x|) − G| < 1/ℓ(p), we may take G real on ℝ (replace it by its real part (G(z)+\overline{G(z̄)})/2). Then G − G_p is bounded on ℝ and has the sign (−1)^k at ±x_k(p), k ≥ 0; so it has at least 2#{k: x_k(p) ≤ r} zeros in |z| ≤ r,
and limsup(x_k(p) − π(k−1)) ≤ r_1 < π/2. By Lemma 9.1 G = G_p, a contradiction. ∎

**Proof of Theorem B.** Near each p_0, L = 1/ℓ is real-analytic and positive. If p is not an even integer, |x|^p = −s·q_p(|x|) + (element of E_1), so −s·e_p(|x|)/ℓ(p) is |x|^p minus an element of E_1, with sup norm |s|L(p) = μ(p); by uniqueness (T1) this element is F. So | |x|^p − F | = μ(p)|e_p(|x|)|, and by Lemma 6.3 the maximum is attained exactly at 0, ±x_k(p). In particular the local functions x_k(p) are the k-th positive maximum points,
they agree on overlaps, and define real-analytic functions on (0,∞). For p = 2k the same computation applies to −(2/π)(−1)^kx^{2k}log|x|. ∎

Remark. (0,∞) is the natural interval at its left end: by P1, R(p) = 1 − (p/2)log(e/(2p)) + O(p) is not analytic (not even C¹) at 0.

---

## 7. P5: literature

**What I read.**
* S. N. Bernstein, *On the best approximation of |x|^p by polynomials of very high degree*, Izv. Akad. Nauk SSSR, Ser. Mat. 2 (1938), 169–180 (French text 181–190), in Collected Works II (1954), no. 73, pp. 262–272 (scanned text with recognition errors in the formulas). Section 7, for p > 1:
 μ(p) > (|sin(πp/2)|/π)Γ(p)(1 − 1/(p−1)) (45), and the asymptotic relation (46) for p → ∞. The closing **Note**: the approximant used there has the value 1/2 in the limit p → 0, "we conclude that lim μ(p) = 1/2, so that the asymptotic equality (46) holds also for p → 0". So **μ(0+) = 1/2 is Bernstein's (1938): confirmed**. No second term.
* S. N. Bernstein, *On the best approximation of |x−c|^p*, Dokl. Akad. Nauk SSSR 18 (1938), no. 7, 379–384 (Works II, no. 74). Formula (1), with p "any given positive number": E_n|x|^p ~ (1/π)|sin(πp/2)|L(p)/n^p = μ(p)/n^p, "**where L(p) is a certain continuous function**". In our notation L(p) = Γ(p)R(p). So the continuity of R, hence the existence of lim μ(p)/|p−2k|, is asserted in print.
* S. N. Bernstein, *New derivation and generalization of some formulas of best approximation*, Dokl. 54 (1946), 667–668 (Works II, no. 87), item 4: lim E_n[|x|^s(log|x|)^m; n] = A(s,m) := A_1(|x|^s(log|x|)^m) < ∞, and n^{2k}(log n)^{1−m}E_n[x^{2k}(log|x|)^m] → mA(2k,1). So the number dist(x^{2k}log|x|, E_1) = A(2k,1) of P4 is in print; its relation to μ(p)/|p−2k| is not stated there.
* D. S. Lubinsky, Constr. Approx. 25 (2007), 303–366 (author's version of November 2005) and his 2017 survey; M. Revers, JAT 165 (2013) and Results Math. 76 (2021); M. I. Ganzburg, arXiv:2103.09376, arXiv:2002.10512; Ganzburg–Lubinsky (L_2 case; mentions |x|^α log|x|): Bernstein's bounds; Lubinsky's Remark (c) after Theorem 1.3 says that the j-th zero of the extremal error (of the canonical product F*) is an increasing function of the exponent; nothing on the second term, on analyticity in the exponent, or on λ(p).
* A. J. Carpenter, R. S. Varga, *Some numerical results on best uniform polynomial approximation of x^α on [0,1]*, Lecture Notes in Math. 1550 (1993), 192–222 (β(α) = μ(2α)): (1.10), (1.11) are Bernstein's bounds R < 1 for all p > 0 and R > 1 − 1/(p−1) for p > 1; **(1.13): "He also established in [2] that lim_{α→0} β(α) = 1/2 =: β(0)"**, [2] being the 1938 paper. Tables of β for 13 values of α; the smallest,
 β(1/32) = 0.4529247687, against 1/2 − (p/4)log(e/(2p)) = 0.4518837 at p = 1/16 (difference 0.035·p²log²(1/p)). No second term.
* W. Liu, L.-L. Wang, B. Wu, J. Approx. Theory 291 (2023), 105897: conjecture that c = 2/R − 2 is unimodal in p (maximum near 0.59). Numerical; no small-p expansion.
* H. Wu, *Unimodality of a ratio of Bernstein approximation constants*, deposit of 16 November 2026, doi:10.5281/zenodo.24280405, **unrefereed** (I read a machine-extracted text). With d(a) = R(a)/2: (2.2) d(a) = πμ(a)/(2Γ(a)|sin(πa/2)|), with a continuous positive extension to the even integers; d is locally Lipschitz, log d + log Γ((a+1)/2) is convex. **(4.1): 0 ≤ 2d(a) − λ(a) ≤ 3^{−a} + (1−λ(a))e^{−2a+2} for a > 1.**
 His λ is the largest eigenvalue of the operator with kernel 2a(1+x+y)^{−a−1} on L²(0,∞); this operator is B*B and ours is BB* for (Bf)(t) = (t^{a−1}e^{−t}/Γ(a))^{1/2}∫_0^∞(2t)^{1/2}e^{−tx}f(x)dx, so the λ's agree. This is the claim "exponentially small", with the right rate. The underlying inequality (4.6) with the density (4.7) gives at best limsup 3^a(R−λ) ≤ 1/4 (same concentration at t = a/3); this is consistent with 3/16, and the constant is not computed. No lower bound besides 0. The proof there is by finite mixtures and duality; Theorem A and P3 above do not use it, and they confirm (4.1) independently up to the constant. The word "analytic" occurs there only for methods; no analyticity in a. Nothing on a → 0 beyond monotonicity.

**Verdict on P5.**
* μ(0+) = 1/2 is Bernstein's: confirmed (Note at the end of the 1938 paper).
* Second term of P1: not found. P2 (real-analyticity; analyticity of the alternation points): not found. Constant 3/16: not found. New as far as I can tell.
* P4: the statement "not in print" must be weakened as in Section 0.
* "R − λ exponentially small": confirmed as (4.1) of the deposit.
Searches (15:40–15:57 PT): nine web searches (constant and second term for small exponent; Bernstein 1938 in the original; x^{2k}log|x|; the 2023 paper and the deposit; analyticity and Hankel eigenvalue; Carpenter–Varga), then full-text searches in the papers above.

---

## 8. Numerical evidence (floating point; not used in the proofs)

`code_blind_A/`: `remez_mu.py` (μ(p) from the Remez algorithm and extrapolation), `eigen_identity.py` (λ(p), and R(p) by fixed-point iteration of Theorem A), `checks.py`; outputs in `output_*.txt`.

*Theorem A.* The iteration knows nothing about polynomials. It gives μ(1) = 0.280169499024 and μ(3) = 0.591106958627; Remez: 0.2801694990238 and 0.5911069586273. (EQ) holds along the computed solution with relative error < 10^{−10} (p ≤ 50).

*P3.* 3^p(R−λ), from (4.4):

| p | 1 | 3 | 5 | 9 | 15 | 25 | 50 | 100 | 150 | limit |
|---|---|---|---|---|---|---|---|---|---|---|
| 3^p(R−λ) | 0.22993 | 0.13804 | 0.12746 | 0.13593 | 0.15304 | 0.16782 | 0.17826 | 0.18297 | 0.18450 | 3/16 = 0.1875 |

*P1.*

| p | μ(p) (Remez) | 1/2 − (p/4)log(e/(2p)) | difference / (p²log²(1/p)) |
|---|---|---|---|
| 0.1 | 0.4361568637 | 0.4347640522 | 0.026 |
| 0.05 | 0.4595590258 | 0.4587176864 | 0.037 |
| 0.02 | 0.4791816229 | 0.4789056209 | 0.045 |
| 0.01 | 0.4878227405 | 0.4877199425 | 0.048 |
| 0.005 | 0.4930291995 | 0.4929935373 | 0.051 |

The bounds of Section 3 at p = 0.01: m/2 = 0.4878154, the measure with δ² = 2p gives the lower bound 0.4878223, the trial function with β = m/2 has error 0.4878296 on a grid.

*P4.* Γ(2k)R(2k)/2, with R from the iteration of Theorem A run at p = 2k, against lim n^{2k}E_n(x^{2k}log|x|; [−1,1]) = dist(x^{2k}log|x|) from the Remez algorithm:
k = 1: 0.45376884935 and 0.4537688493487; k = 2: 2.82879986052 and 2.8287998605147.

*P2.* R and x_1, x_2, x_3 computed from the iteration for p = 1.7, 1.8, …, 2.3: the sixth differences are 1.3·10^{−7}, −4.7·10^{−7}, −1.7·10^{−7}, −0.8·10^{−7}; p = 2 plays no special role (R(2) = 0.9075376987, x_1(2) = 1.585539).
