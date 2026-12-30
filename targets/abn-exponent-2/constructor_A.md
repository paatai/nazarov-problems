Curated by Paata Ivanisvili

# N131 (abn-exponent-2): the exponent π for one set in boundedly many intervals against an arbitrary set — report of Constructor A

Started Tuesday 29 December 2026, 4:13 PM PT; this version: Tuesday 29 December, 9:13 PM PT. Working log: `log_A.md`; numerical scripts: `code_A/`.

**Status: PARTIAL.** The question (is κ* = π, that is, are two intervals the worst case for the exponent in the Amrein–Berthier–Nazarov inequality?) is NOT settled for two general sets; for them only π ≤ κ* ≤ 8 log 2 is known. Proved here: the exponent is π for every set Σ of finite measure if the other set S is
 (a) a union of two intervals of equal length at any distance (exact comparison with two intervals, no loss of constants);
 (b) a union of two intervals of any lengths whose distance is at least a quarter of their total length, or smaller in an explicit range;
 (c) a union of boundedly many intervals whose gaps are not too small compared with their lengths (explicit condition).
This covers most of the sub-case which the sheet names as open ("Σ consists of two intervals whose distance is comparable to their lengths, E arbitrary"). It does not cover two intervals of different lengths at small distance, small gaps between three or more intervals, or sets with an unbounded number of pieces. No pair with a larger exponent was found.

## 1. Claims

**Setting.** f^(ξ) = ∫f(x)e^{−2πixξ}dx; P_S = multiplication by 1_S; P_Σ = Fourier multiplier 1_Σ; C(S,Σ) = the best constant in ‖f‖² ≤ C(∫_{ℝ∖S}|f|² + ∫_{ℝ∖Σ}|f^|²), f ∈ L²(ℝ); C(S,Σ) = 1/(1−‖P_ΣP_S‖). κ* = limsup_{t→∞}t^{−1}sup{log C(S,Σ) : |S||Σ| ≤ t}. All sets are measurable; Σ is any set with 0 < |Σ| < ∞. γ(q) = 2 artanh sin(πq/2) for 0 < q < 1. In all statements the roles of S and Σ can be exchanged.

**Theorem 1 (equal lengths; exact).** Let c > 0, x_1 ≤ x_2, S ⊂ [x_1−c,x_1] ∪ [x_2,x_2+c]. Then ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for intervals with |I| = |Σ|, |J| = 2c. So if S is a union of two intervals of equal length, then C(S,Σ) ≤ C(J,I) with |J| = |S|, |I| = |Σ|.

**Theorem 2 (any lengths).** Let J_1, J_2 be intervals of lengths l_1 ≥ l_2 > 0 at distance d > 0, l = l_1+l_2, S ⊂ J_1 ∪ J_2, T = l|Σ|. If d ≥ l/4, then C(S,Σ) ≤ C(1+T)^Ce^{πT} with C = C(d/l). The same holds for d < l/4 if, with h = d/l, s_2 = l_2/l and V(h) = (1+2h) artanh sin(π/(2(1+2h))),
  V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1+(½−s_2)/(1+h)).
(Sufficient, rounded up: h ≥ .153 for s_2 = .1; .056 for s_2 = .2; .025 for s_2 = .3; .020 for s_2 = 1/3; .026 for s_2 = .4.)

**Theorem 3 (M intervals).** Let S ⊂ J_1∪…∪J_M, |J_k| ≤ s, mutual distances ≥ h > 0. For every η ∈ (0,1]: C(S,Σ) ≤ C exp([(s+h)γ(s/(s+h)) + ηs]|Σ|), C = C(M,h/s,η). So the exponent is π (that is, C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every η > 0) if S = J_1∪…∪J_M and (s+h)γ(s/(s+h)) ≤ π|S|; for three intervals of equal length s this holds as soon as the gaps are ≥ .0124·s.

**Corollary 4 (all pairs of intervals).** If S is contained in two intervals of total length l, at any distance d > 0 and with any lengths, then log C(S,Σ) ≤ 1.10·π·l|Σ| + C log(2+l|Σ|), C = C(d/l). (Numerical evaluation of an explicit elementary function, see Section 3.4.)

**Theorem 5 (known; short new proof).** If J is an interval, then ‖P_ΣP_J‖ ≤ ‖P_IP_J‖ for an interval I with |I| = |Σ| (conjecture of Donoho and Stark, proved by Abreu and Speckbacher).

**Proposition 6 (dependence on the number of pieces).** In the sheet's theorem on separated pieces (Σ in q intervals of length ≤ b at distances ≥ K(q,η)b ⇒ C ≤ C(q,η)e^{(π+η)b|E|}) the constants cannot be chosen independently of q.

## 2. Claim ledger

| Statement | Tag | Where |
|---|---|---|
| Theorem 1 | PROVED, new as far as we can tell | Section 3.1 |
| Theorem 2 | PROVED, new as far as we can tell | Section 3.2 |
| Theorem 3 | PROVED, new as far as we can tell; uses Nazarov's Turán lemma and the coarse-graining idea of the sheet | Section 3.3 |
| Corollary 4 | PROVED up to the numerical maximization of an explicit function on a grid with an error estimate | Section 3.4 |
| Theorem 5 | KNOWN (Abreu–Speckbacher); proof with Boole maps, no source found | Section 3.5 |
| Proposition 6 | PROVED | Section 3.6 |
| Lemma CM (exit times are completely monotone in the gap) | PROVED, side result | Section 3.7 |
| Exponent π for all finite unions of intervals | OPEN; reduced on a heuristic level to (SH) or to convexity in the gap | Section 4 |
| Exponent π for general sets | OPEN | Section 4 |
| κ* > π | no evidence: no counterexample in any numerical test | Section 4 |

All proofs were re-read line by line by the author after writing; there has been no independent check yet.

# 3. Proofs

The three main proofs are self-contained up to the results quoted; they are also available as separate files. Names used there: Theorem M2 = Theorem 1; Theorems U, U′ and the Corollary in Section 4 of `section_U.md` = Theorem 2; Theorem G = Theorem 3.

## 3.1 Proof of Theorem 1 (file `section_M2.md`)

### N131, Theorem M2: two intervals of equal length against an arbitrary set (exact inequality) — full proof

Conventions: e(x) = e^{2πix}, f^(ξ) = ∫f(t)e(−tξ)dt, ℂ_− = {Im z < 0}; for a function g put g^♯(z) = conj g(z̄). P_S = multiplication by 1_S, P_Σ = Fourier multiplier 1_Σ. H¹, H² = Hardy spaces of ℂ_−; F ∈ H¹ ⇒ ∫_ℝF = 0; functions with inverse Fourier support in [0,∞), i.e. ∫_0^∞g(t)e(−tξ)dt with g ∈ L², are the elements of H².

**Theorem M2.** Let S = S_1 ∪ S_2, S_1 ⊂ [x_1−c,x_1], S_2 ⊂ [x_2,x_2+c], x_1 ≤ x_2, c > 0, and let Σ ⊂ ℝ be measurable, 0 < |Σ| < ∞. Then ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for intervals I, J with |I| = |Σ|, |J| = 2c. In particular, if S is a union of two intervals of equal length, ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ with |J| = |S|, |I| = |Σ|, and C(S,Σ) ≤ C(J,I).
(By f ↔ f^ the same holds if Σ is a union of two intervals of equal length and S is arbitrary.)

#### 1. Boole maps
**Lemma 1.** Let Σ = ∪_{j=1}^N[l_j,r_j], l_1<r_1<l_2<…<r_N, |Σ| = 2β. There are real μ_1<…<μ_{N−1}, c_k > 0, d ∈ ℝ such that m(ξ) = ξ + d − Σ_kc_k/(ξ−μ_k) satisfies m(l_j) = −β, m(r_j) = β, and Σ = {ξ ∈ ℝ : m(ξ) ∈ [−β,β]}. Moreover Im m(ξ) ≤ Im ξ for Im ξ < 0, and m′ ≥ 1 on ℝ∖{μ_k}.
*Proof.* A(ξ) = Π(ξ−l_j), B(ξ) = Π(ξ−r_j). A − B has degree N−1 and leading coefficient Σ(r_j−l_j) = 2β. At ξ ∈ {r_j, l_{j+1}}: A(r_j) has the sign (−1)^{N−j}, B(l_{j+1}) has the sign (−1)^{N−j}; so A−B has the sign (−1)^{N−j} at r_j and (−1)^{N−j+1} at l_{j+1}: one zero μ_j in each gap (r_j,l_{j+1}), and these are all zeros. Put m = β(A+B)/(A−B). Then m = −β iff A = 0, m = β iff B = 0; m has simple poles at μ_j, m(ξ) = ξ + O(1) at ∞. m + β = 2βA/(A−B). At μ_j we have A = B, and the residue of m is 2βA(μ_j)/(A−B)′(μ_j); A(μ_j) has the sign (−1)^{N−j}, (A−B)′(μ_j) the sign (−1)^{N−j+1} (A−B changes sign there from (−1)^{N−j} to (−1)^{N−j+1}); so the residue is −c_j < 0. This gives the formula; m′ = 1 + Σc_k/(ξ−μ_k)² ≥ 1, so m increases from −∞ to ∞ between consecutive poles, on each such interval m takes the values −β, β exactly once, at l_j, r_j. Im m(ξ) = Im ξ(1 + Σc_k/|ξ−μ_k|²). ∎

#### 2. The prolate function
Let c, β > 0, J = [−c,c], I = [−β,β], ω = 2πβ.
**Lemma 2** (Slepian–Pollak; proof included). There are an even entire function ψ, real on ℝ, ψ ∈ L²(ℝ), and numbers M ∈ (0,c²), λ ∈ (0,1), ν > 0 such that
(a) ((c²−t²)ψ′)′ = −ω²(M−t²)ψ;  (b) ψ > 0 on J, ψ′ < 0 on (0,c), and M = ∫_0^ct²ψ/∫_0^cψ;
(c) Ψ(y) := ∫_Jψ(t)e(−ty)dt = νψ(cy/β) (y ∈ ℂ);  (d) ∫_IΨ(y)e(ty)dy = λψ(t) (t ∈ ℂ), and ∫_IΨ(y′) sin(2πc(y−y′))/(π(y−y′)) dy′ = λΨ(y) (y ∈ ℝ).
*Proof.* Let ψ be the ground state of u ↦ −((c²−t²)u′)′ + ω²t²u on L²(J) with the boundary condition (c²−t²)u′ → 0 at ±c (equivalently: u bounded); its lowest eigenvalue χ =: ω²M is simple, ψ is positive on (−c,c), even, and analytic on J (regular singular end points; ψ(±c) ≠ 0, since otherwise the power series at c vanishes). The kernel e^{−iωst/c} is symmetric and −((c²−t²)k_t)_t + ω²t²k is symmetric in s, t for k = e^{−iωst/c}: it equals (ω²s² + ω²t² − ω²s²t²/c² − 2iωst/c)k. So 𝓕ψ(s) = ∫_Jψ(t)e^{−iωst/c}dt is again a bounded solution, 𝓕ψ = νψ on J; ν = ∫_Jψ/ψ(0) > 0. This continues ψ to an entire function, (a) holds on ℂ, and 𝓕ψ = νψ is (c) (s = cy/β). By (c) and evenness ∫_IΨ(y)e(ty)dy = ν(β/c)∫_Jψ(s)e^{iωts/c}ds = (βν²/c)ψ(t): the first part of (d) with λ = βν²/c; so ψ ∈ L²(ℝ), its Fourier transform is λ^{−1}1_IΨ. Multiplying the first part of (d) by e(−ty) and integrating over t ∈ J gives the second part. λ∫_Jψ² = ∫_IΨ² < ∫_ℝΨ² = ∫_Jψ². Integrating (a) over (0,c) gives ∫_0^c(M−t²)ψ = 0. So M ∈ (0,c²), and q = (c²−t²)ψ′ has q(0) = q(c) = 0, q′ < 0 for t < √M, q′ > 0 for t > √M; so q < 0 in (0,c). ∎

#### 3. The functions b, b_t and the density D
b(z) = ∫_0^cψ(t)e(−tz)dt is entire; for Im z < 0 put b_t(z) = ∫_c^∞ψ(t)e(−tz)dt, b_∞ = b + b_t. By Lemma 2(d) and ∫_u^∞e(t(y′−z))dt = e(u(y′−z))/(2πi(z−y′)),
 (3.1) b_∞(z) = (2πiλ)^{-1}∫_I Ψ(y′)dy′/(z−y′), b_t(z) = (2πiλ)^{-1}∫_I Ψ(y′)e(−c(z−y′))dy′/(z−y′), Im z < 0.
As Ψ is entire, both functions extend continuously to ℝ∖{±β} (and analytically across each of the three intervals), with at most logarithmic singularities at ±β:
 (3.2) |b_t(z)| ≤ K e^{−2πc|Im z|}(1+|z|)^{-1}(1 + log⁺|z−β|^{-1} + log⁺|z+β|^{-1}), Im z ≤ 0.
For y ∈ ℝ write b(y) = C(y) − iS(y), C = ∫_0^cψcos(2πty)dt = ½Ψ(y), S = ∫_0^cψ sin(2πty)dt.
**Lemma 3.** (i) b(z) ≠ 0 for Im z ≤ 0, and |b(z)| ≥ κ/(1+|z|) there with some κ > 0; S(y) > 0 for y > 0. (ii) For y ∈ ℝ∖{±β}: Re b_t(y) = ((1_I(y)−λ)/λ)·Re b(y).
*Proof.* (i) b(0) = ½Ψ(0) > 0. For z ≠ 0, 2πiz b(z) = ψ(0) − ψ(c)e(−cz) + ∫_0^cψ′(t)e(−tz)dt, and |e(−tz)| ≤ 1; since ψ′ < 0 and ψ(c) > 0, |2πiz b(z)| ≥ ψ(0) − ψ(c) − ∫_0^c|ψ′| = 0, with equality only if e(−tz) is constant in t ∈ (0,c), which is impossible. As |z| → ∞ in the closed half-plane the last integral tends to 0 (Riemann–Lebesgue), so lim inf|2πz b(z)| ≥ ψ(0) − ψ(c) > 0. This gives the lower bound. In the same way 2πyS(y) = ψ(0) − ψ(c)cos 2πcy + ∫_0^cψ′cos(2πty)dt > 0. (ii) Plemelj's formula in (3.1) (1/(y−i0−y′) = PV 1/(y−y′) + πiδ) gives Re b_t(y) = λ^{-1}[½1_IΨ(y) − ½∫_IΨ(y′)sin(2πc(y−y′))/(π(y−y′))dy′] = λ^{-1}[½1_IΨ − ½λΨ](y) by Lemma 2(d). ∎

Define θ = b̄/b (= b^♯/b) on ℝ, |θ| = 1, and
 (3.3) D = λ − 1_I + 2λRe(b_t/b) on ℝ∖{±β};  Φ = λ(1 + b_t/b − b^♯b_t/b²) on ℂ_− and, by continuity, on ℝ∖{±β}.
**Lemma 4.** Φ is analytic in ℂ_−, |Φ(z)| ≤ K(1 + log⁺|z−β|^{-1} + log⁺|z+β|^{-1}), and Φ − 1_I = −Dθ on ℝ∖{±β}.
*Proof.* |b^♯(z)| ≤ Ke^{2πc|Im z|}/(1+|z|) in ℂ_−; with (3.2) and Lemma 3(i) this gives the bound. On ℝ, b(Φ − 1_I + Dθ) = (λ−1_I)(b + b̄) + λ(b_t + b̄_t) + [λ b̄b_t/b − λb̄b_t/b] = 2(λ−1_I)Re b + 2λRe b_t = 0 by Lemma 3(ii). ∎

**Proposition 5.** D ≥ 0 off I, and D ≥ 1 − λ on (−β,β).
*Proof.* Since |b_∞|² = |b|² + |b_t|² + 2Re(b̄b_t), D = λ(|b_∞|² − |b_t|²)/|b|² − 1_I. *Off I:* for |y| > β the number y − y′ has a constant sign for y′ ∈ I and Ψ > 0 on I; so by (3.1) |b_t(y)| ≤ (2πλ)^{-1}|∫_IΨ(y′)dy′/(y−y′)| = |b_∞(y)|. *On I:* put T = −Im b_t; by Lemma 3(ii) b_t = ((1−λ)/λ)C − iT, and a computation gives
 (3.4) D − (1−λ) = 2S(λT − (1−λ)S)/|b|².
D is even (ψ is real), S > 0 on (0,β). So we need λT ≥ (1−λ)S on (0,β).

*Step 1 (prolate equation in y).* e(−ty) satisfies ((β²−y²)u_y)_y − 4π²c²y²u = ((c²−t²)u_t)_t − ω²t²u (both sides are −4π²(β²t² + c²y² − t²y²)u + 4πity·u). Integrating against ψ over (0,c) and using (a) and ψ′(0) = 0:
 (3.5) ((β²−y²)C′)′ + (ω²M − 4π²c²y²)C = 0, ((β²−y²)S′)′ + (ω²M − 4π²c²y²)S = −2πc²ψ(0)y.
Integrating over (c,∞) for y = z ∈ ℂ_− (no boundary terms: c²−t² vanishes at c, exponential decay at ∞) shows that b_t satisfies the homogeneous equation in ℂ_−, hence on (−β,β), where it is analytic; so T satisfies it too. T is odd.
On [0,β) C > 0. The function F = (β²−y²)(T′C − TC′) is constant there, and G = (β²−y²)(S′C − SC′) satisfies G′ = −2πc²ψ(0)yC < 0. With k = 1/((β²−y²)C²) we get T/C = F∫_0^yk, S/C = ∫_0^yGk ≤ G(0)∫_0^yk. S/C > 0, G(0) = β²S′(0)C(0) > 0. So, if F ≥ 0,
 (3.6) T/S ≥ F/G(0) = T′(0)/S′(0) on (0,β).
*Step 2 (y = 0).* L(s) := b_t(−is/2π) = ∫_c^∞ψ(t)e^{−st}dt for s > 0; it is analytic at s = 0 too, L(0) = b_t(0) = ((1−λ)/λ)C(0) = ((1−λ)/λ)∫_0^cψ > 0 and T′(0) = −2πL′(0), S′(0) = 2π∫_0^ctψdt. The homogeneous equation for b_t reads
 (3.7) ((ω²+s²)L′)′ = (c²s² + ω²M)L, s ≥ 0.
L(s) ~ ψ(c)e^{−cs}/s > 0 as s → ∞. If L were not positive on [0,∞) it would have a minimum L(s_0) ≤ 0, s_0 > 0, L′(s_0) = 0; L(s_0) = 0 is impossible (L ≢ 0), and L(s_0) < 0 gives L″(s_0) < 0 by (3.7), a contradiction. So L > 0. Let μ = √M < c and W(s) = (ω²+s²)(L′ + μL)e^{−μs}. By (3.7)
  W′ = e^{−μs}[(c²s²+ω²μ²)L + 2μsL − μ²(ω²+s²)L] = e^{−μs}[(c²−μ²)s² + 2μs]L > 0 (s > 0),
and W(s) → 0 as s → ∞. Hence W(0) < 0, that is −L′(0) > √M L(0). By the Cauchy–Schwarz inequality and Lemma 2(b) ∫_0^ctψ ≤ (∫_0^cψ∫_0^ct²ψ)^{1/2} = √M∫_0^cψ. So
  T′(0)/S′(0) = −L′(0)/∫_0^ctψ > √M L(0)/(√M∫_0^cψ) = (1−λ)/λ.
In particular T′(0) > 0, F = β²T′(0)C(0) > 0, and (3.6) gives λT ≥ (1−λ)S on (0,β). ∎

#### 4. The identity
**Proposition 6.** Let Σ, m be as in Lemma 1, |Σ| = 2β, and f_i ∈ L²(S_i), S_1 ⊂ [x_1−c,x_1], S_2 ⊂ [x_2,x_2+c], x_1 ≤ x_2. Then
 (4.1) λ(‖f_1‖² + ‖f_2‖²) − ∫_Σ|f_1^ + f_2^|²dξ = ∫_ℝ D(m(ξ)) |f_1^(ξ) − θ(m(ξ))f_2^(ξ)|² dξ ≥ 0.
*Proof.* m maps ℂ_− into ℂ_−, |Im m(ξ)| ≥ |Im ξ|, and m(ξ) = ±β only at the 2N end points p of Σ, where m′ ≥ 1; so log⁺|m(ξ)∓β|^{-1} ≤ K(1 + Σ_plog⁺|ξ−p|^{-1}) in the closed half-plane. We use: (*) if H ∈ H¹ is bounded in ℂ_− and q is analytic in ℂ_−, |q| ≤ K(1+Σ_plog⁺|ξ−p|^{-1}), with continuous boundary values on ℝ off the points p and the poles μ_k of m (a finite set), then qH ∈ H¹ and ∫_ℝqH = 0 (the integrals of |qH| over horizontal lines are bounded, and the boundary values are the ones above a.e.). At the μ_k the functions q below are bounded but in general not continuous, since m = ∞ there.
The functions g_i(ξ) = f_i^(ξ)·(f_i^)^♯(ξ) are entire, = |f_i^|² on ℝ. For i = 2: e(x_2ξ)f_2^(ξ) and e(−(x_2+c)ξ)(f_2^)^♯(ξ) are transforms of functions on [0,c] (∫_0^cf_2(x_2+t)e(−tξ)dt and ∫_0^c f̄_2(x_2+c−t)e(−tξ)dt); so e(−cξ)g_2 is a bounded function in H¹; the same for g_1. By (3.2) and Lemma 3, q = e(cξ)·(b_t/b)(m(ξ)) is as in (*): |e(cξ)| = e^{2πc|Im ξ|} ≤ e^{2πc|Im m(ξ)|}. Hence ∫(b_t/b)(m)|f_i^|² = ∫q·e(−cξ)g_i = 0 and by (3.3)
 (4.2) ∫_ℝD(m)|f_i^|² = ∫_ℝ(λ − 1_Σ)|f_i^|² = λ‖f_i‖² − ∫_Σ|f_i^|² (1_I(m(ξ)) = 1_Σ(ξ)).
Similarly e(x_2ξ)f_2^ and e(−x_1ξ)(f_1^)^♯ are transforms of functions on [0,c]; so H = f_2^·(f_1^)^♯ = e(−(x_2−x_1)ξ)·(bounded H¹ function) is a bounded H¹ function because x_2 ≥ x_1. By Lemma 4 q = Φ∘m is as in (*), so ∫Φ(m)f_2^ f̄_1^ = 0 and, with Dθ = 1_I − Φ,
 (4.3) ∫_ℝD(m)θ(m) f_2^ f̄_1^ dξ = ∫_Σ f_2^ f̄_1^ dξ.
Expanding the right side of (4.1) and inserting (4.2), (4.3) gives λ(‖f_1‖²+‖f_2‖²) − ∫_Σ|f_1^|² − ∫_Σ|f_2^|² − 2Re∫_Σf_2^f̄_1^. The integral is ≥ 0 by Proposition 5. ∎

#### 5. End of the proof
By (4.1) ‖P_ΣP_Sf‖² ≤ λ‖f‖² for f ∈ L²(S). For S = J (x_1 = x_2 = 0), Σ = I (m = id) this gives ‖P_IP_J‖² ≤ λ, and Lemma 2 gives equality for ψ1_J: ∫_IΨ² = λ∫_Jψ². So λ = ‖P_IP_J‖², and ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for all finite unions Σ of intervals with |Σ| = 2β. If Σ is measurable, 0 < |Σ| < ∞, choose finite unions Σ_n with |Σ_n| = |Σ|, |Σ_nΔΣ| → 0; ‖(P_Σ − P_{Σ_n})P_S‖ ≤ (|ΣΔΣ_n||S|)^{1/2} → 0 (Hilbert–Schmidt norm). ‖P_IP_J‖ depends only on |I||J|. ∎

## 3.2 Proof of Theorem 2 (file `section_U.md`)

### N131, Theorem U: two intervals of unequal lengths against an arbitrary set — full proof

Conventions: e(x) = e^{2πix}, f^(ξ) = ∫f(t)e(−tξ)dt, G^♯(z) = conj G(z̄). For S, Σ of finite measure δ(S,Σ) = 1 − ‖P_ΣP_S‖² = min{∫_{ℝ∖Σ}|f^|² : f ∈ L²(S), ‖f‖ = 1}; the best constant in the Amrein–Berthier–Nazarov inequality satisfies 1/δ ≤ C(S,Σ) ≤ 2/δ. Letters C, c denote positive constants which may change; they depend only on the ratio d/l of the theorem.

**Theorem U.** Let J_1, J_2 be intervals of lengths l_1 ≥ l_2 > 0 at distance d > 0, l = l_1 + l_2, and assume
  d ≥ l/4 and d ≥ l·l_2/(2l_1).
Let S ⊂ J_1 ∪ J_2 be measurable and let Σ be any measurable set with 0 < |Σ| < ∞. Then with T = l|Σ|
  C(S,Σ) ≤ C(1+T)^C e^{πT},  C = C(d/l).
In particular the exponent is π if S = J_1 ∪ J_2. The second condition follows from the first one if l_2 ≤ l_1/2, and both hold if d ≥ l/2. The roles of S and Σ can be exchanged.

By dilation l = 1; write s_i = l_i, h = d, so s_1 + s_2 = 1, T = |Σ|. J_1 is to the left of J_2 (reflect otherwise). For bounded T the claim follows from Nazarov's theorem δ ≥ c e^{−66T}; so let T be large. Let f ∈ L²(S), ‖f‖ = 1, ∫_{ℝ∖Σ}|f^|² = δ, f_i = f1_{J_i}, F_i = f_i^, F = F_1 + F_2 = f^. These are entire functions, bounded by 1 on ℝ, and tend to 0 at ±∞. Let ε ∈ [δ^{1/2}, 2δ^{1/2}] (chosen later), 
  G = {ξ ∈ ℝ : |F(ξ)| > ε},  T_i = log⁺(|F_i|/ε),  Z = T_1 + T_2,  Q = |F_1|² − |F_2|²,  T_Q = log⁺(|Q|/ε²).
G is open and |G| ≤ |Σ| + δ/ε² ≤ T + 1. All these functions are ≤ C T, because log(1/ε) ≤ 33T + C.

#### 1. Tools
Λφ(ξ) = (1/π) PV∫(φ(ξ) − φ(y))(ξ−y)^{−2}dy; −Λ generates the Cauchy process X_t. For an open set O of finite measure let τ_O be the exit time and u_O(ξ) = E_ξτ_O. By rearrangement (Brascamp–Lieb–Luttinger) u_O ≤ |O|/2.

**Lemma 1.** Let H ≢ 0 be the Fourier transform of a function (in L¹) which vanishes off an interval of length b, c > 0, φ = log⁺(|H|/c). Then φ is Lipschitz with compact support and Λφ ≤ πb a.e.
*Proof.* H is entire and tends to 0 on ℝ; this gives the first statement (φ is piecewise smooth, |φ′| ≤ |H′|/c). After a modulation the interval is [−b/2,b/2], so |H(z)|e^{−πb|Im z|} is bounded, and with w = log|H| on ℝ we have log|H(ξ±iy)| ≤ P_y[w](ξ) + πby, y > 0 (Poisson–Jensen inequality in both half-planes). Let H(ξ) ≠ 0. Then log|H| is harmonic near ξ; subtract log|H(ξ)|, divide by y and let y → 0: the two one-sided normal derivatives, whose sum is 0, are both ≤ −Λw(ξ) + πb. So Λw(ξ) ≤ πb. If |H(ξ)| > c, then φ − (w − log c) is ≥ 0 and vanishes at ξ, so Λφ(ξ) ≤ Λw(ξ) ≤ πb. If |H(ξ)| < c, then φ = 0 near ξ and Λφ(ξ) = −(1/π)∫φ(y)(ξ−y)^{−2}dy ≤ 0. The points with |H| = c are isolated. ∎

**Lemma 2.** If φ is Lipschitz with compact support, Λφ ≤ κ a.e. (κ ≥ 0 a constant) and O is open, |O| < ∞, then φ(ξ) ≤ E_ξφ(X_{τ_O}) + κu_O(ξ); more generally E_μφ(X_0) ≤ E_μφ(X_{τ_O}) + κE_μτ_O for every initial law μ.
*Proof.* For φ ∈ C_c^∞ this is Dynkin's formula. In general mollify: Λ(φ∗ρ_n) = (Λφ)∗ρ_n ≤ κ, and φ∗ρ_n → φ uniformly. ∎

Lemma 1 applies to F_i with b = s_i. It applies to Q with b = 2s_1: Q = F_1F_1^♯ − F_2F_2^♯ on ℝ is the transform of f_1∗f̃_1 − f_2∗f̃_2 (f̃(t) = conj f(−t)), which vanishes off [−s_1,s_1]. So
 (1.1) ΛT_i ≤ πs_i, ΛT_Q ≤ 2πs_1, hence ΛZ ≤ π, a.e. on ℝ.
Off G we have |F_1+F_2| ≤ ε. Hence there
 (1.2) |T_1 − T_2| ≤ log 2 and T_Q ≤ T_2 + 2,
since |F_1| ≤ |F_2| + ε ≤ 2max(|F_2|,ε), and |Q| = |Re(F·conj(F_1−F_2))| ≤ ε(2|F_2| + ε) ≤ 3ε·max(|F_2|,ε).

#### 2. The ghost set
For K ≥ 2 let N_K = {ξ ∉ G : Z(ξ) > 2K}. For ξ ∈ N_K both |F_i(ξ)| ≥ e^{K−1}ε by (1.2), so |F/F_2| ≤ e^{1−K} < ½ and ϑ := Arg(1 − F/F_2) is smooth near N_K, |ϑ| ≤ 6e^{−K} on N_K.

**Lemma 3.** ΛZ ≤ −2πh + ϑ′ a.e. on N_K.
*Proof.* p = F_1F_2^♯ equals F_1·conj F_2 on ℝ and is the transform of a function whose exponentials are e((x_2−x_1)ξ) with x_i ∈ J_i, x_2 − x_1 ∈ [h,1+h]. So p = e(hξ)p̃(ξ), with p̃ bounded and analytic in {Im z > 0} and |p̃| = |F_1F_2| on ℝ. Let w = log|F_1F_2| on ℝ. As in Lemma 1, log|p̃(ξ+iy)| ≤ P_y[w](ξ) gives ∂_y log|p̃|(ξ) ≤ −Λw(ξ) where p̃(ξ) ≠ 0. By the Cauchy–Riemann equations ∂_y log|p̃| = −(arg p̃)′; so Λw ≤ (arg p̃)′ = (arg p)′ − 2πh. On N_K, F_1 = −F_2(1 − F/F_2), so p = −|F_2|²(1 − F/F_2) and arg p = π + ϑ mod 2π. Finally Z ≥ w − 2log ε with equality on N_K, so ΛZ ≤ Λw there. ∎

**Lemma 4 (counting).** Let ξ_0 ∈ ℝ. One can choose ε ∈ [δ^{1/2}, 2δ^{1/2}] and K ∈ [C log T, C log T + 1] such that the part of N_K in |ξ−ξ_0| ≤ T^{10} is a union of at most T^{C_1} intervals (C_1 does not depend on the constant C in K).
*Proof.* Let H be one of F, F_1, F_2, I an interval of length 1 with centre c_I, and c = δ^{1/2}. *Claim:* ∫_I|(log⁺(|H|/c))′| ≤ CT². If |H| ≤ c on I this is clear. Otherwise |H(ξ_1)| > c for some ξ_1 ∈ I, while |H| ≤ e^C for |z−c_I| ≤ 16 (put the origin of the t-axis into the convex hull of J_1 ∪ J_2; then |H(z)| ≤ ‖f‖_1e^{2π(1+h)|Im z|}). Let z_1,…,z_n be the zeros of H in |z−c_I| < 8 and B = ∏(z−z_j). By Jensen's formula n ≤ C log(e^C/c) ≤ CT. The function g = log|H/B| is harmonic for |z−c_I| < 8, g ≤ C there (|B| ≥ 8^n on |z−c_I| = 16), and g(ξ_1) ≥ log c − n log 9 ≥ −CT; by Harnack's inequality |g|, |g′| ≤ CT on I. If ξ ∈ I and |H(ξ)| > c, then Σ_jlog|ξ−z_j| ≥ log c − g(ξ) ≥ −CT; every term is ≤ log 9 and n ≤ CT, so |ξ−z_j| ≥ e^{−CT} for each j. Hence the integral of |(log|H|)′| over {|H| > c} ∩ I is at most Σ_j∫_{|ξ−z_j| ≥ e^{−CT}, ξ∈I}|ξ−z_j|^{−1}dξ + CT ≤ n·CT + CT ≤ CT².
By the coarea formula the number of solutions in I of |F| = ε, integrated over log ε ∈ [log δ^{1/2}, log 2δ^{1/2}], is ≤ CT²; so for a suitable ε there are at most T^{C} solutions in |ξ−ξ_0| ≤ T^{10}. For this ε ≥ c the function Z has variation ≤ CT² on every I; so for a suitable K in the given interval Z = 2K has at most T^C solutions in |ξ−ξ_0| ≤ T^{10}. The end points of the components of N_K are among all these solutions. ∎

**Lemma 5.** With ε, K as in Lemma 4 (C in K large) and ξ_0 ∈ ℝ: |N_K ∩ [ξ_0−T³, ξ_0+T³]| ≤ |G|/(2h) + C.
*Proof.* Let φ = (Z−2K)⁺. It is Lipschitz with compact support, φ ≤ CT. As in the proof of Lemma 1, Λφ ≤ ΛZ a.e. on {Z > 2K} and Λφ ≤ 0 a.e. on {Z < 2K}. Let χ_R(ξ) = χ((ξ−ξ_0)/R) with a smooth even χ, 1_{[−1,1]} ≤ χ ≤ 1_{[−2,2]}, non-increasing on [0,∞); |Λχ_R(ξ)| ≤ (C/R)min(1,R²/|ξ−ξ_0|²). Λ is symmetric, so by (1.1) on G and Lemma 3 on N_K, for T ≤ R ≤ T^9,
  ∫φΛχ_R = ∫χ_RΛφ ≤ π|G| − 2πh∫_{N_K}χ_R + ∫_{N_K}χ_Rϑ′.
By Lemma 4 and an integration by parts on each of the at most T^{C_1} intervals the last integral is at most C T^{C_1}e^{−K} ≤ 1. Let μ(R) = |{φ > 0} ∩ [ξ_0−R,ξ_0+R]|; as {φ > 0} ⊂ G ∪ N_K,
 (2.1) 2πhμ(R) ≤ (π+2πh)|G| + 1 + (CT/R)Σ_{k≥0}4^{−k}μ(2^{k+1}R).
Since μ(r) ≤ 2r, the sum is ≤ CR, so μ(R) ≤ CT for T ≤ R ≤ T^9. Put this into (2.1) for R = T³ and the terms with 2^{k+1}R ≤ T^9; the other terms contribute at most (CT/R)·Σ4^{−k}2^{k+2}R ≤ CT·T^{−5}. So |∫φΛχ_R| ≤ (CT/T³)(CT) + 1 ≤ C, and the displayed inequality gives 2πh|N_K ∩ [ξ_0−T³,ξ_0+T³]| ≤ π|G| + C. ∎

#### 3. End of the proof
Since ∫_Σ|F|² = 1−δ ≥ ½ there is ξ_0 with |F(ξ_0)| ≥ (2T)^{−1/2}. Put A = log(|F(ξ_0)|/ε), so that log(1/δ) ≤ 2A + C log T. Let ε, K be as in Lemmas 4, 5, and
  O = {ξ : |ξ−ξ_0| < T³ and (|F(ξ)| > ε or Z(ξ) > 2K)}, an open set containing ξ_0 (if A > 0),
  |O| ≤ |G| + |N_K ∩ [ξ_0−T³,ξ_0+T³]| ≤ (1 + 1/(2h))T + C.
At the time τ_O either |X−ξ_0| ≥ T³, which has probability ≤ C E τ_O/T³ ≤ C/T² (Dynkin's formula for 1−χ_{T³/2}), or T_2(X_{τ_O}) ≤ 2K. As T_2 ≤ CT,
 (3.1) E_{ξ_0}T_2(X_{τ_O}) ≤ 2K + C ≤ C log T.
*Case 1:* ||F_1(ξ_0)| − |F_2(ξ_0)|| ≥ ¼|F(ξ_0)|. Then |Q(ξ_0)| = (|F_1|+|F_2|)·||F_1|−|F_2|| ≥ ¼|F(ξ_0)|², so T_Q(ξ_0) ≥ 2A − 2. Let τ_G ≤ τ_O be the exit time from G ∩ (ξ_0−T³,ξ_0+T³). Lemma 2 for T_Q (κ = 2πs_1), (1.2) (outside G; the exit from the window is treated as in (3.1), T_Q ≤ CT), and then Lemma 2 for T_2 (κ = πs_2) from the time τ_G to τ_O give
  2A − 2 ≤ 2πs_1E τ_G + E T_2(X_{τ_G}) + C ≤ 2πs_1E τ_G + πs_2E(τ_O − τ_G) + C log T.
Here E τ_G ≤ |G|/2 and E τ_O ≤ |O|/2; the coefficient 2s_1 − s_2 of E τ_G is positive, so
  2A ≤ ½π(2s_1−s_2)|G| + ½πs_2|O| + C log T ≤ ½π(2s_1 + s_2/(2h))T + C log T ≤ π(s_1+s_2)T + C log T, because h ≥ ¼.
*Case 2:* ||F_1(ξ_0)| − |F_2(ξ_0)|| < ¼|F(ξ_0)|. As max|F_i(ξ_0)| ≥ ½|F(ξ_0)|, we get |F_2(ξ_0)| ≥ ¼|F(ξ_0)|, T_2(ξ_0) ≥ A − 2, and by Lemma 2 for T_2 and (3.1)
  A − 2 ≤ ½πs_2|O| + C log T ≤ ½πs_2(1 + 1/(2h))T + C log T ≤ ½πT + C log T,
because h ≥ s_2/(2s_1) means s_2(1+1/(2h)) ≤ s_2 + s_1 = 1.
In both cases log(1/δ) ≤ 2A + C log T ≤ πT + C log T. ∎

#### 4. Smaller distances
For h > 0 put V(h) = (1+2h)·artanh sin(π/(2(1+2h))); V is decreasing, V(h) → π/2 as h → ∞, V(h) = log(2/(πh)) + o(1) as h → 0.

**Theorem U′.** Let J_1, J_2, S, Σ, l, T be as in Theorem U (l_1 ≥ l_2, any distance d > 0), s_2 = l_2/l, h = d/l. If
 (4.1) V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1 + (½−s_2)/(1+h)),
then C(S,Σ) ≤ C(1+T)^Ce^{πT}, C = C(h).
**Corollary.** The same conclusion holds for ALL l_1 ≥ l_2 > 0 as soon as d ≥ l/4. (If s_2 ≤ 1/3, then s_2/(2s_1) ≤ 1/4 and Theorem U applies; if s_2 > 1/3, then V(h) ≤ V(1/4) = 1.975… < π, and (4.1) holds, since ½π(1+4/3) = 3.66… and s_2 ≤ ½.)

Notation and normalization (l = 1, T large) as before; ε = δ^{1/2}, K = C log T, W_r = (ξ_0−r, ξ_0+r). For open G of finite measure let f_G = π1_G − 2πh1_{ℝ∖G} and v_G(ξ) = sup_τE_ξ∫_0^τf_G(X_t)dt (τ = stopping times with E_ξτ < ∞).

**Lemma 6.** v_G ≤ V(h)|G|.
*Proof.* Let P_t be the semigroup of X, w_0 = 0, w_{n+1} = (P_tw_n + ∫_0^tP_rf_Gdr)⁺; w_n increases with n, and w_n → v_G as n → ∞ and then t = 2^{−k} → 0. Let G* = (−|G|/2,|G|/2), and w_n* the functions for G*; they are symmetric and non-increasing on [0,∞). By induction ∫_Ew_n ≤ ∫_{E*}w_n* for every E of finite measure, E* = (−|E|/2,|E|/2): ∫_Ew_{n+1} is the supremum of ∫_{E′}(P_tw_n + ∫_0^tP_rf_Gdr) over E′ ⊂ E; f_G = π(1+2h)1_G − 2πh; by Riesz' inequality ∫_{E′}P_r1_G ≤ ∫_{E′*}P_r1_{G*}, and ∫_{E′}P_tw_n = ∫w_nP_t1_{E′} ≤ ∫w_n^{sym}P_t1_{E′*} ≤ ∫w_n*P_t1_{E′*} (w^{sym} = symmetric rearrangement; P_t1_{E′*} is symmetric and decreasing, so the induction hypothesis applies). Letting |E| → 0 we get sup w_n ≤ w_n*(0) and v_G ≤ v_{G*}(0).
For G = (−b,b), b = |G|/2: let ρ = b/sin(πh/(1+2h)) and v(ξ) = E_ξ∫_0^{τ}f_G, τ = exit time of (−ρ,ρ), v = 0 outside. The Green function of (−ρ,ρ) at 0 is π^{−1}arcosh(ρ/|y|), so v(0) = 2(1+2h)∫_0^b arcosh(ρ/y)dy − 2πhρ = 2(1+2h)[b·arcosh(ρ/b) + ρ arcsin(b/ρ)] − 2πhρ = 2b(1+2h)arcosh(ρ/b) = |G|V(h) (arcosh(1/cos x) = artanh sin x). The choice of ρ makes the coefficient of (ρ−|ξ|)^{1/2} at ±ρ vanish (∫_{−ρ}^{ρ}f_G(y)(ρ²−y²)^{−1/2}dy = 2π(1+2h)arcsin(b/ρ) − 2π²h = 0). So v is continuously differentiable, v′ = 0 outside (−ρ,ρ), and Λv′ = −π(1+2h)(δ_b − δ_{−b}) in (−ρ,ρ); hence v′(ξ) = −π(1+2h)(g(ξ,b) − g(ξ,−b)) ≤ 0 for ξ > 0 (g = Green function of (−ρ,ρ)), and v ≥ 0. Moreover Λv ≥ f_G on ℝ (outside [−ρ,ρ] one has Λv = −π^{−1}∫v(y)(ξ−y)^{−2}dy, increasing in |ξ|, and continuous at ±ρ with value −2πh). By Dynkin's formula E∫_0^τf_G ≤ E∫_0^τΛv = v(0) − Ev(X_τ) ≤ v(0) for every τ. ∎

**Lemma 7.** Z(ξ) ≤ v_G(ξ) + C log T for ξ ∈ W_{T³/2}, where G = {|F| > ε}.
*Proof.* Let κ_1, κ_2, κ_3 be smooth with values in [0,1]: κ_1(r) = 1 for r ≤ 0, = 0 for r ≥ log 2; κ_2(r) = 0 for r ≤ 0, = 1 for r ≥ 2; κ_3 = 1 on [−1,1], = 0 off [−2,2]; and
  χ_N(ξ) = κ_1(log(|F|/ε))·κ_2(Z−2K)·κ_3((ξ−ξ_0)/T³).
On {χ_N > 0} we have |F| ≤ 2ε and Z > 2K, so |F_i| ≥ e^{K−2}ε, |F/F_2| ≤ 2e^{2−K}, |ϑ| ≤ Ce^{−K}, and Lemma 3 holds with the same proof. Together with ΛZ ≤ π this gives a.e. on W_{2T³}
 (4.2) ΛZ ≤ (1−χ_N)π + χ_N(−2πh + ϑ′) ≤ f_G + ϑ′χ_N on {Z ≥ 2K+2} ∩ W_{T³},
because χ_N = 1 there if |F| ≤ ε. Put q = ϑχ_N, a Lipschitz function with support in W_{2T³}, |q| ≤ Ce^{−K}, |q′| ≤ e^{CT} (on {χ_N>0} the |F_i| are ≥ ε ≥ e^{−CT}). Let ζ_1 = −𝓗q, 𝓗 = Hilbert transform; as Λ = 𝓗∂ and 𝓗² = −1, Λζ_1 = q′; and |ζ_1| ≤ C sup|q|·(1 + log(T³ sup|q′|/sup|q|)) ≤ CTe^{−K} ≤ ¼. Let ζ_2 be the Green potential of |ϑχ_N′| in W_{2T³}: Λζ_2 = |ϑχ_N′| in W_{2T³}, ζ_2 = 0 outside. By the claim in the proof of Lemma 4 (for F, F_1, F_2, on 4T³ intervals of length 1) ∫|ϑχ_N′| ≤ Ce^{−K}T^5; since |ϑχ_N′| ≤ e^{CT} and the Green function is ≤ C + log⁺(T³/|ξ−y|), 0 ≤ ζ_2 ≤ CT·e^{−K}T^5 + e^{−T} ≤ ¼ if K = C log T with C large. So φ = Z − ζ_1 − ζ_2 satisfies on O′ = {Z > 2K+2} ∩ W_{T³}
  Λφ ≤ f_G + ϑ′χ_N − (ϑχ_N)′ − |ϑχ_N′| ≤ f_G.
Dynkin's formula (φ is Lipschitz near O′, Λφ ∈ L²_loc, and the occupation density of X up to τ_{O′} is in L²; mollify) gives φ(ξ) ≤ E_ξφ(X_{τ_{O′}}) + E_ξ∫_0^{τ_{O′}}f_G ≤ E_ξφ(X_{τ_{O′}}) + v_G(ξ). At τ_{O′} either Z ≤ 2K+2, or X has left W_{T³}. The second event has probability ≤ CT^{−3}E_ξτ_{O′}, and Z ≤ CT. Finally E_ξτ_{O′} ≤ CT: applying the last inequality with φ ≥ −1, 0 ≤ C log T + 1 + CT·CT^{−3}E τ_{O′} + π(1+2h)E|{t<τ_{O′}: X_t ∈ G}| − 2πhE τ_{O′}, and the time spent in G before leaving W_{T³} has mean ≤ C|G| log T (Green function of W_{T³}). So E τ_{O′} ≤ C T log T, which is enough. ∎

**End of the proof of Theorem U′.** Let ξ_0, A be as in Section 3 (with ε = δ^{1/2}), τ_G = exit time of G ∩ W_{T³}, u = E_{ξ_0}τ_G ≤ |G|/2. As in (3.1), X_{τ_G} ∈ W_{T³/2} up to probability C/T². The strategy "continue at least until τ_G" gives v_G(ξ_0) ≥ πu + E v_G(X_{τ_G}). By (1.2) 2T_2 ≤ Z + 1 off G, so with Lemma 7
 (4.3) E T_2(X_{τ_G}) ≤ ½E v_G(X_{τ_G}) + C log T ≤ ½(v_G(ξ_0) − πu) + C log T.
*Case 1* of Section 3: 2A ≤ 2πs_1u + E T_2(X_{τ_G}) + C ≤ ½v_G(ξ_0) + π(2s_1−½)u + C log T. Here 2s_1 − ½ > 0, u ≤ |G|/2, |G| ≤ T+1, and by Lemma 6 2A ≤ ½T[V(h) + π(2s_1−½)] + C log T ≤ πT + C log T by the first condition in (4.1) (2π − π(2s_1−½) = ½π(1+4s_2)).
*Case 2:* T_2(ξ_0) ≥ A − 2, so by Lemma 2 and (4.3) A ≤ ½v_G(ξ_0) − π(½−s_2)u + C log T. Moreover log⁺(|F|/ε) vanishes off G and F has its spectrum in an interval of length 1+h, so Lemmas 1, 2 give A ≤ π(1+h)u + CT·CT^{−2}. Hence A(1 + (½−s_2)/(1+h)) ≤ ½V(h)T + C log T, and A ≤ ½πT + C log T by the second condition in (4.1). ∎

## 3.3 Proof of Theorem 3 (file `section_G.md`)

### N131, Theorem G: boundedly many intervals with gaps that are not too small, against an arbitrary set — full proof

Notation, Λ, X_t and Lemmas 1, 2, 3, 6, 7 as in `section_U.md`. γ(q) = 2 artanh sin(πq/2), 0 < q < 1.

**Theorem G.** Let S ⊂ J_1 ∪ … ∪ J_M, intervals with |J_k| ≤ s and mutual distances ≥ h > 0, and let Σ be any measurable set with 0 < |Σ| < ∞. For every η ∈ (0,1]
  C(S,Σ) ≤ C exp( [(s+h)γ(s/(s+h)) + ηs]·|Σ| ), C = C(M, h/s, η) (independent of the positions of the J_k and of Σ).
**Corollaries.** (a) If S = J_1∪…∪J_M and (s+h)γ(s/(s+h)) ≤ π|S|, then C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every Σ. (b) (s+h)γ(s/(s+h)) = πs(1+O((s/h)²)) as h/s → ∞: the exponent of widely separated pieces is that of one piece, with an explicit rate. The constant C must depend on M (combs). The roles of S and Σ can be exchanged.

**Lemma 6′.** For α, β > 0 and open G, |G| < ∞, sup_τE_ξ∫_0^τ(α1_G − β1_{ℝ∖G})(X_t)dt ≤ ((α+β)/2π)·γ(α/(α+β))·|G| (τ with finite mean).
*Proof.* This is Lemma 6 with π(1+2h), 2πh replaced by α+β, β. ∎

*Proof of Theorem G.* Let s = 1, T = |Σ|, T large (for bounded T use Nazarov's theorem). C, c, C_i depend only on M, h, η. Let f ∈ L²(S), ‖f‖ = 1, δ = ∫_{ℝ∖Σ}|f^|² minimal, F = f^, F_k = (f1_{J_k})^, ε = δ^{1/2}; log(1/ε) ≤ CT by Nazarov's theorem. G = {|F| > ε}, |G| ≤ T+1.

**Step 1 (coarse set).** Let κ ∈ (0,½). *There are c > 0 and a union G* of at most C closed cells of the grid cTℤ, |G*| ≤ (T+1)/(1−κ), such that |F| ≤ ε′ := e^{ηT}ε outside G*.* G* is the union of the cells I with |I∩G| > (1−κ)|I|. Let I be another cell, c_k the centre of J_k. F_k(ξ)e(c_kξ) has j-th derivative ≤ π^j; let P_k be its Taylor polynomial of degree < D = ⌈LcT⌉ at the centre of I; the error on I is ≤ (πcT/2)^D/D! ≤ (πe/2L)^{LcT}. The function p = ΣP_k(ξ)e(−c_kξ) is a limit of exponential sums with at most MD frequencies; by Nazarov's Turán lemma [N93, Theorem 1.5] sup_I|p| ≤ (C_0/κ)^{MD}sup_{I∖G}|p|, as |I∖G| ≥ κ|I|. Take Lc = η/(2M log(C_0/κ)) and then L so large that (πe/2L)^{LcT} ≤ e^{−ηT}ε. As |p| ≤ (1+M)ε on I∖G, we get |F| ≤ Ce^{ηT/2}ε + ε ≤ ε′ on I.

**Step 2 (far clusters).** Put consecutive J_k into the same cluster if their distance is ≤ T³. For a cluster 𝒦 let F^𝒦 = Σ_{k∈𝒦}F_k. *Then |F^𝒦| ≤ ε″ := C log T·ε′ outside G_1 := {ξ : dist(ξ,G*) ≤ 1}.* Let φ be the convolution of the indicator function of the T³/2-neighbourhood of the hull of 𝒦 with the Gaussian density of standard deviation T². On S, |φ − 1_𝒦| ≤ 2e^{−T²/8}. The function φ^ satisfies |φ^(ξ)| ≤ min(CT³, 1/|ξ|)e^{−2π²T⁴ξ²}, so ∫|φ^| ≤ C log T and ∫_{|ξ|≥1}|φ^| ≤ e^{−T²}. As F^𝒦 = φ^∗F + O(e^{−T²/8}), the claim follows from Step 1.
There is ξ_0 with |F(ξ_0)| ≥ (2T)^{−1/2}, and k_0 with |F_{k_0}(ξ_0)| ≥ |F(ξ_0)|/M. From now on only the cluster of J_{k_0} is used; its intervals are J_1 < … < J_{M′}, M′ ≤ M, with gaps in [h,T³], and Φ = F_1+…+F_{M′}, |Φ| ≤ ε″ off G_1. Put T_k = log⁺(|F_k|/ε″), m = max_kT_k ≤ CT, W = (ξ_0−T³, ξ_0+T³), K = C log T. Then
 (1) log(1/ε) ≤ m(ξ_0) + 2ηT + C log T.
Let c′ > 0 be so small that G** = {dist(ξ,G_1) < c′T} has |G**| ≤ |G*| + ηT + C (possible, since G* has at most C cells).

**Step 3 (two kinds of phases).** *(A) If ξ ∈ G**∩W and τ is the exit time of G**∩W, then m(ξ) ≤ E_ξm(X_τ) + πE_ξτ.* This is Lemma 2 for T_i, where T_i(ξ) = m(ξ).
*(B) If y ∈ W∖G** and m(y) > K+C, there is a stopping time σ, not later than the exit time of W, such that X_t ∉ G_1 for t < σ, and*
  m(y) ≤ E_y[(m(X_σ) + C)·1{X_σ ∈ G_1}] + K + C + CT·P_y(X_σ ∉ W) − πhE_yσ.
Proof of (B). Let M′ ≥ 2 (if M′ = 1 then m(y) = 0, because F_1 = Φ). For 1 ≤ k < M′ put L_k = F_1+…+F_k, R_k = Φ − L_k, Z_k = T_{L_k}+T_{R_k} (T_H = log⁺(|H|/ε″)). Let m(y) = T_i(y). As F_i = L_i − L_{i−1} (L_0 = 0, L_{M′} = Φ) and |Φ(y)| ≤ ε″, there is k ∈ {i−1,i}, 1 ≤ k < M′, with |L_k(y)| ≥ (|F_i(y)|−ε″)/2, and then |R_k(y)| ≥ |L_k(y)|−ε″; so ½Z_k(y) ≥ m(y) − C. L_k and R_k are transforms of functions living to the left and to the right of a gap of length ≥ h, and L_k+R_k = Φ. Lemma 3 (which does not use the lengths of the intervals) gives ΛZ_k ≤ −2πh + ϑ′, ϑ = Arg(1−Φ/R_k), where |Φ| ≤ 2ε″ and Z_k > 2K. With χ_N, ζ_1, ζ_2 defined as in the proof of Lemma 7 (F, ε, Z replaced by Φ, ε″, Z_k) the function φ_k = ½(Z_k − ζ_1 − ζ_2) satisfies |ζ_j| ≤ ¼ and Λφ_k ≤ −πh on O_k = {ξ ∈ W∖G_1 : Z_k(ξ) > 2K+2}, since χ_N = 1 on O_k. [The hull of the cluster has length ≤ CT³, so in the claim of Lemma 4 the numbers of zeros and the variations are ≤ T^C; they are multiplied by e^{−K}.] Let σ be the exit time of O_k ∋ y; Dynkin's formula gives φ_k(y) ≤ E_yφ_k(X_σ) − πhE_yσ. If X_σ ∈ G_1, then φ_k ≤ m + log M + 1 there; if X_σ ∈ W∖G_1, then Z_k ≤ 2K+2; if X_σ ∉ W, use φ_k ≤ CT. ∎(B)

**Step 4 (iteration).** Start at ξ_0. In G**∩W use (A); after it the process is outside G** or outside W. At a point of W∖G** with m > K+C use (B). Stop at the first time θ at which the process is outside W, or at a point of W∖G** with m ≤ K+C, or at the end of a phase (B) with X_σ ∉ G_1. θ is at most the exit time of W, so Eθ < ∞. During (A) the process is in G**. Let ν be the number of the phases (B). Adding up,
  m(ξ_0) ≤ K + C + C·Eν + CT·P(X_θ ∉ W) + E∫_0^θf(X_t)dt,  f = π1_{G**} − πh1_{ℝ∖G**}.
A phase (B) starts outside G** and, if it is not the last one, ends in G_1, at distance ≥ c′T. For a starting point y, P_y(|X_σ−y| ≥ c′T) ≤ C E_yσ/(c′T) (Dynkin's formula for a smooth cut-off function). Hence Eν ≤ 1 + C E θ/(c′T); in the same way P(X_θ ∉ W) ≤ C Eθ/T³ + 1{ξ_0 ∉ W} = C Eθ/T³. So with a constant C_6
  m(ξ_0) ≤ C log T + E∫_0^θ(f + C_6/T)(X_t)dt ≤ C log T + ½(1+h)γ( 1/(1+h) + C_6/(π(1+h)T) )|G**|
by Lemma 6′ (α = π + C_6/T, β = πh − C_6/T > 0). γ is smooth at 1/(1+h) < 1, so the last term is ≤ ½(1+h)γ(1/(1+h))|G**| + C. With (1), |G**| ≤ (T+1)/(1−κ) + ηT + C and C(S,Σ) ≤ 2/δ,
  log C(S,Σ) ≤ 2 log(1/ε) + C ≤ (1+h)γ(1/(1+h))·(1/(1−κ) + η)T + 4ηT + C log T.
κ and η are arbitrary; this is the claim. ∎

## 3.4 Proof of Corollary 4

Normalize l = 1, h = d, s_1 + s_2 = 1, s_1 ≥ s_2, T = |Σ|, δ = δ(S,Σ). The proofs in Section 3.2 do not use the conditions on (s_2,h) before the last lines; they give for every h > 0, with C = C(h),
  log(1/δ) ≤ πT·max{ s_1 + s_2/(4h), s_2(1+1/(2h)) } + C log(2+T)  (Cases 1, 2 of Theorem U),
  log(1/δ) ≤ πT·max{ [V(h)+π(2s_1−½)]/(2π), V(h)/(π(1+(½−s_2)/(1+h))) } + C log(2+T)  (Cases 1, 2 of Theorem U′).
Since S lies in an interval of length 1+h, Theorem 5 and the asymptotics for two intervals give log(1/δ) ≤ π(1+h)T + C log(2+T). Let ρ(s_2,h) be the minimum of the two maxima and of 1+h. For h ≤ .08, ρ ≤ 1.08; for h ≥ ¼ the exponent is π by Theorem 2. For .08 ≤ h ≤ ¼, ρ was computed on the grid s_2 = 0, .00025, …, ½ and 4000 values of h in [.08,.3] in geometric progression with ratio 1.00033: the maximum is 1.0920, at s_2 = .0535, h = .092. The functions involved have s_2-derivatives at most 1+1/(2h) ≤ 7.25 and (log h)-derivatives at most 3.2 in absolute value on this region, so between grid points ρ changes by less than .002. Hence ρ < 1.10. ∎

## 3.5 Proof of Theorem 5 (one interval)

Let first Σ be a finite union of N intervals, |Σ| = 2β, m the map of Lemma 1 of Section 3.1, I = [−β,β], Σ = m^{−1}(I). Put e_0 = 1, e_k(ξ) = √c_k/(ξ−μ_k), 1 ≤ k < N.
*(i)* Σ_{m(ξ)=y}e_k(ξ)e_l(ξ)/m′(ξ) = δ_kl for real y. The left side is the sum of the residues of R = e_ke_l/(m−y) at the N zeros of m−y. The other residues: at ∞, −1 for k = l = 0 and 0 otherwise; at μ_j, 1/(m−y) has a simple zero with 1/(m−y) ~ −(ξ−μ_j)/c_j, so the residue is −1 if k = l = j and 0 otherwise. The sum of all residues is 0.
*(ii)* So (U_kg)(ξ) = e_k(ξ)g(m(ξ)), 0 ≤ k < N, are isometries of L²(ℝ) with orthogonal ranges and ΣU_kU_k* = 1 (N functions, N preimages), and 1_ΣU_k = U_k1_I.
*(iii)* Let 0 ∈ J, f ∈ L²(J), F = f^. (U_k*F)(y) = Σ_{m(ξ)=y}e_k(ξ)F(ξ)/m′(ξ), the sum over all N roots of m(ξ) = y in ℂ, is an entire function of y (the sum is symmetric in the roots, and a root tends to a pole μ_j only if y → ∞). As |Im ξ| ≤ |Im y| with the same sign for every root, and 0 ∈ J, the exponential bounds of F in the two half-planes pass to U_k*F (for large |y| the roots are simple and e_k/m′ is bounded at them). By the Paley–Wiener theorem U_k*F = f_k^ with f_k ∈ L²(J).
*(iv)* ∫_Σ|F|² = Σ_k‖1_IU_k*F‖² = Σ_k∫_I|f_k^|² ≤ ‖P_IP_J‖²Σ_k‖f_k‖² = ‖P_IP_J‖²‖f‖². General Σ: approximation as in Section 5 of 3.1. ∎

## 3.6 Proof of Proposition 6

Let 0 < s, σ < 1, S = ∪_{j<M}(j+[0,s]), Σ = ∪_{k<N}(k+[0,σ]). Let p = Σ_{k<N}c_ke^{2πikx}, ∫_0^1|p|² = 1, with ∫_{[0,1]∖[0,s]}|p|² = δ_N(s) minimal. Let G ∈ L² have its spectrum in [0,σ], ‖G‖ = 1 and ∫_{ℝ∖[0,M]}|G|² = δ′_M → 0 as M → ∞. F = pG has its spectrum in Σ. Since σ ≤ 1, Σ_j|G(x+j)|² = 1 for every x; so ‖F‖ = 1 and ∫_{ℝ∖S}|F|² ≤ δ_N(s) + ‖p‖_∞²δ′_M ≤ δ_N(s) + Nδ′_M. Hence limsup_{M→∞}δ(S,Σ) ≤ δ_N(s) = e^{−Nγ(s)(1+o(1))}, N → ∞ (Slepian 1978, discrete prolate sequences), and γ(s) ≥ πs. So for M large (depending on N) log C(S,Σ) ≥ (π−o(1))Ns = (π/σ−o(1))·s|Σ|. Here S consists of M intervals of length b = s at distances 1−s ≥ Ks if s ≤ 1/(K+1). With constants K, C independent of M the theorem would give log C(S,Σ) ≤ (π+η)s|Σ| + O(1), which is false for σ < π/(π+η) and N → ∞. ∎

## 3.7 A side result: exit times are completely monotone in the gaps

u_S(x) = mean exit time of the Cauchy process from S (Λu_S = 1 on S, u_S = 0 off S). (Heuristic remark, not used in this report: for Σ an interval, log C(S,Σ) ≈ 2π|Σ|·max u_S for a fixed finite union S.)
**Lemma CM.** Let S′ ⊂ (−∞,0], S″ ⊂ [0,∞) be finite unions of bounded intervals, S_h = S′ ∪ (S″+h), h > 0. For x ∈ S′ the function h ↦ u_{S_h}(x) is completely monotone on (0,∞), in particular convex and non-increasing; the same holds for u_{S_h}(x+h), x ∈ S″.
*Proof.* Let G′, G″ be the Green operators of Λ on S′, S″ (positive kernels, independent of h), J_h the operator with kernel 1/(π(h+z−y)²), y ∈ S′, z ∈ S″. With u′ = u_{S_h}|_{S′} and u″(z) = u_{S_h}(z+h) the equation Λu = 1 becomes u′ = G′1 + G′J_hu″, u″ = G″1 + G″J_h^Tu′. Iteration gives u′ = Σ_{n≥0}(G′J_hG″J_h^T)^n(G′1 + G′J_hG″1), a convergent series of non-negative terms. As (h+z−y)^{−2} = ∫_0^∞te^{−t(z−y)}e^{−th}dt with z−y ≥ 0, all kernels are completely monotone in h; products, positive combinations and pointwise limits of completely monotone functions are completely monotone. ∎

# 4. Bearing on the question, and what stays open

**What the theorems say about κ*.** The value κ* is a supremum over all pairs. Theorems 1–3 show that the exponent π cannot be exceeded by pairs in which one set consists of two intervals (equal lengths; or distance ≥ a quarter of the total length; or in the range of Theorem 2) or of boundedly many intervals with gaps that are not too small. They do not determine κ*. The general bounds π ≤ κ* ≤ 8 log 2 are unchanged.

**Open, in increasing generality.**
1. Two intervals of different lengths at small distance, Σ arbitrary (Corollary 4: exponent < 1.10π). Critical: a short interval close to a long one.
2. M ≥ 3 intervals with gaps below the bound of Theorem 3. The bound by the hull gives the exponent π·(length of the hull)/|S|.
3. Pairs in which both sets need an unbounded number of intervals on the natural scales. No tool of this report applies; the switching argument of Theorem 3 costs log M per change of the dominating pieces, and Proposition 6 shows that a loss of this kind is real for separated pieces.

**Heuristic reductions (not proved; details in the log).**
- (SH), log 1.15: for finite unions, semiclassically, the exponent π would follow from θ_j(x) ≥ E_xθ_j(X_τ) − C on S, where e^{θ_j(x)} is the norm of F ↦ F_j(x) on PW_Σ with the norm of L²(ℝ∖S) and F_j is the part of F with spectrum in the j-th interval of Σ. In all numerical tests (60 random pairs, |S||Σ| = 6.5) (SH) held up to 0.06.
- (Conv), log 1.36: it would also follow if log C(S′∪(S″+h),Σ) is convex in h up to o(|S||Σ|). Lemma CM is the case of an interval Σ. Numerically (4 shapes, areas 6.5 and 11.5) convexity holds up to oscillations of size O(1).
- For Σ = two intervals (SH) means that an extremal function has at least as many zeros near S as a sequence of density |gap of Σ| (a local Sturm–Hurwitz statement; log 1.28, 1.29).
**Mechanisms that fail** (log): monotonicity of the norm when a gap is closed with the other set fixed is false as an exact statement and, for combs, at the exponential scale; the certificate behind Theorem 1 does not exist for unequal pieces if the delay is replaced by an arbitrary inner function (tested numerically for areas 4 and 6); the constraints used for Theorem 2 (types, |F_1|²−|F_2|², determinant, ghost gain, hull), tested numerically with Σ = one interval, do not beat the bound by the hull when the short interval has at most 5 % of the total length and the distance is at most 0.3 %.
**Search for a larger exponent.** What was really tested: random search with local optimization, 2–3 intervals on both sides, areas |S||Σ| < 1.5 (larger areas in that program were spoiled by quadrature errors); a search with two unequal intervals S and up to 4 intervals Σ at area 4, where the optimizer always degenerated to two intervals; 60 random pairs at area 6.5 (through (SH), up to O(1) in the logarithm); combs, where the exponent is explicit. No pair above two intervals was found. This is weak evidence only.

# 5. Literature

Searched on 29 December 2026: six web queries, listed in log 1.51; main theorems of the following papers read, not the complete papers.
- **Known:** the comparison for one interval: Donoho–Stark (small area), Baeza-Guasch arXiv:2307.04558 (first version: |S||Σ| ≤ 1; the current abstract requires |Σ|·(essential diameter of S) ≤ 1), Abreu–Speckbacher arXiv:2607.19192 (all areas; preprint); stability: arXiv:2610.01299. For characteristic functions of two intervals and an interval Σ: K. Oganesyan, arXiv:2406.14921, Theorem 3 (bringing the intervals together increases the concentration).
- **Related, no overlap found:** numbers of eigenvalues in (ε,1−ε) for unions of intervals: Landau–Widom 1980, arXiv:2609.14946, arXiv:2610.32082; higher dimensions: Jaming math/0612367; restriction estimates: arXiv:2502.13786.
- **Verdict:** Theorems 1–3, Corollary 4, Proposition 6: NEW AS FAR AS WE CAN TELL. Theorem 5: KNOWN; for the proof with Boole maps no source was found (one query only). Not searched: MathSciNet, zbMATH, books.
- **Credit for tools:** Slepian–Pollak and Slepian (prolate functions, discrete prolate sequences), Fuchs (asymptotics), Boole / Letac / Aaronson (Boole maps), Brascamp–Lieb–Luttinger and Riesz (rearrangement), Nazarov 1993 (Turán lemma, a priori bound), Krein and Cotlar–Sadosky (certificates of the type used in Theorem 1), and the sheet of N131 (reduction to finitely many intervals; log|F| along the Cauchy process as a submartingale).

# 6. Steps an auditor should attack first

1. Section 3.1, Proposition 5 (D ≥ 1−λ on I): signs in the equations (3.5), (3.7), the maximum principle for L and W. Section 3.1, (4.3): the use of Φ∘m ∈ H^∞ up to logarithms at the end points of Σ and boundedness at the poles of m.
2. Section 3.2, Lemma 3 (ghost inequality): the direction of the inequality for the inner factor, Λw ≤ (arg p̃)′, and the factor e(hξ) with the right sign.
3. Section 3.2, Lemma 7: the correction ζ_1 = −𝓗(ϑχ_N), its sup norm, and (4.2) in the zone ε < |F| < 2ε.
4. Section 3.2, Case 1/Case 2 at ξ_0; the use of T_Q ≤ T_2+2 off G for the SHORTER interval.
5. Section 3.2, Lemma 6: the rearrangement for the optimal stopping problem and the explicit solution.
6. Section 3.3, Step 1 (Turán lemma with polynomial coefficients, choice of c, L), Step 3 (choice of k; m ≥ T_{L_k} − log M on G_1), Step 4 (number of phases).
7. Section 3.4: the grid computation.

# 7. Proposed text for the sheet

```latex
\item (New as far as we can tell, 29~December 2026.) \emph{One set in two or in boundedly many intervals, the other one arbitrary.} Let $\Sigma$ be any set with $0<|\Sigma|<\infty$. By $C(E,\Sigma)=C(\Sigma,-E)$ the roles of the two sets can be exchanged.
(i) If $E$ is a union of two intervals of equal length, at any distance, then $C(E,\Sigma)\le C(J,I)$ for intervals $J,I$ with $|J|=|E|$, $|I|=|\Sigma|$.
(ii) If $E$ is contained in two intervals of lengths $l_1,l_2$ at distance $d\ge\frac14(l_1+l_2)$, then $C(E,\Sigma)\le C(1+T)^Ce^{\pi T}$ with $T=(l_1+l_2)|\Sigma|$ and $C$ depending only on $d/(l_1+l_2)$.
(iii) Let $\gamma(q)=2\,\mathrm{artanh}\sin\frac{\pi q}2$. If $E$ is contained in $M$ intervals of length at most $s$ with mutual distances at least $h>0$, then for every $\eta\in(0,1]$
\[C(E,\Sigma)\le C(M,h/s,\eta)\,\exp\Bigl(\bigl[(s+h)\gamma\bigl(\tfrac{s}{s+h}\bigr)+\eta s\bigr]|\Sigma|\Bigr).\]
So the exponent is $\pi$ if $E$ is the union of these intervals and $(s+h)\gamma(\frac s{s+h})\le\pi|E|$, for example for three intervals of equal length $s$ with gaps at least $0.0124\,s$.
What remains open: two intervals of different lengths at small distance, small gaps between three or more intervals, and all pairs in which neither set consists of boundedly many intervals. For two general sets still only $\pi\le\kappa^*\le8\log2$ is known.

% additional bibliography
\bibitem{BG} O.~Baeza-Guasch, \emph{Phase symmetrization and a no-aliasing concentration principle in Paley--Wiener spaces}, arXiv:2307.04558.
\bibitem{Oga} K.~Oganesyan, \emph{Quadratic spectral concentration of characteristic functions}, arXiv:2406.14921.
\bibitem{Sle78} D.~Slepian, \emph{Prolate spheroidal wave functions, Fourier analysis, and uncertainty. V: The discrete case}, Bell System Tech.\ J.\ \textbf{57} (1978), 1371--1430.
```
