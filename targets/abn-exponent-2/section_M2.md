Curated by Paata Ivanisvili

# N131, Theorem M2: two intervals of equal length against an arbitrary set (exact inequality) — full proof

Conventions: e(x) = e^{2πix}, f^(ξ) = ∫f(t)e(−tξ)dt, ℂ_− = {Im z < 0}; for a function g put g^♯(z) = conj g(z̄). P_S = multiplication by 1_S, P_Σ = Fourier multiplier 1_Σ. H¹, H² = Hardy spaces of ℂ_−; F ∈ H¹ ⇒ ∫_ℝF = 0; functions with inverse Fourier support in [0,∞), i.e. ∫_0^∞g(t)e(−tξ)dt with g ∈ L², are the elements of H².

**Theorem M2.** Let S = S_1 ∪ S_2, S_1 ⊂ [x_1−c,x_1], S_2 ⊂ [x_2,x_2+c], x_1 ≤ x_2, c > 0, and let Σ ⊂ ℝ be measurable, 0 < |Σ| < ∞. Then ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for intervals I, J with |I| = |Σ|, |J| = 2c. In particular, if S is a union of two intervals of equal length, ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ with |J| = |S|, |I| = |Σ|, and C(S,Σ) ≤ C(J,I).
(By f ↔ f^ the same holds if Σ is a union of two intervals of equal length and S is arbitrary.)

## 1. Boole maps
**Lemma 1.** Let Σ = ∪_{j=1}^N[l_j,r_j], l_1<r_1<l_2<…<r_N, |Σ| = 2β. There are real μ_1<…<μ_{N−1}, c_k > 0, d ∈ ℝ such that m(ξ) = ξ + d − Σ_kc_k/(ξ−μ_k) satisfies m(l_j) = −β, m(r_j) = β, and Σ = {ξ ∈ ℝ : m(ξ) ∈ [−β,β]}. Moreover Im m(ξ) ≤ Im ξ for Im ξ < 0, and m′ ≥ 1 on ℝ∖{μ_k}.
*Proof.* A(ξ) = Π(ξ−l_j), B(ξ) = Π(ξ−r_j). A − B has degree N−1 and leading coefficient Σ(r_j−l_j) = 2β. At ξ ∈ {r_j, l_{j+1}}: A(r_j) has the sign (−1)^{N−j}, B(l_{j+1}) has the sign (−1)^{N−j}; so A−B has the sign (−1)^{N−j} at r_j and (−1)^{N−j+1} at l_{j+1}: one zero μ_j in each gap (r_j,l_{j+1}), and these are all zeros. Put m = β(A+B)/(A−B). Then m = −β iff A = 0, m = β iff B = 0; m has simple poles at μ_j, m(ξ) = ξ + O(1) at ∞. m + β = 2βA/(A−B). At μ_j we have A = B, and the residue of m is 2βA(μ_j)/(A−B)′(μ_j); A(μ_j) has the sign (−1)^{N−j}, (A−B)′(μ_j) the sign (−1)^{N−j+1} (A−B changes sign there from (−1)^{N−j} to (−1)^{N−j+1}); so the residue is −c_j < 0. This gives the formula; m′ = 1 + Σc_k/(ξ−μ_k)² ≥ 1, so m increases from −∞ to ∞ between consecutive poles, on each such interval m takes the values −β, β exactly once, at l_j, r_j. Im m(ξ) = Im ξ(1 + Σc_k/|ξ−μ_k|²). ∎

## 2. The prolate function
Let c, β > 0, J = [−c,c], I = [−β,β], ω = 2πβ.
**Lemma 2** (Slepian–Pollak; proof included). There are an even entire function ψ, real on ℝ, ψ ∈ L²(ℝ), and numbers M ∈ (0,c²), λ ∈ (0,1), ν > 0 such that
(a) ((c²−t²)ψ′)′ = −ω²(M−t²)ψ;  (b) ψ > 0 on J, ψ′ < 0 on (0,c), and M = ∫_0^ct²ψ/∫_0^cψ;
(c) Ψ(y) := ∫_Jψ(t)e(−ty)dt = νψ(cy/β) (y ∈ ℂ);  (d) ∫_IΨ(y)e(ty)dy = λψ(t) (t ∈ ℂ), and ∫_IΨ(y′) sin(2πc(y−y′))/(π(y−y′)) dy′ = λΨ(y) (y ∈ ℝ).
*Proof.* Let ψ be the ground state of u ↦ −((c²−t²)u′)′ + ω²t²u on L²(J) with the boundary condition (c²−t²)u′ → 0 at ±c (equivalently: u bounded); its lowest eigenvalue χ =: ω²M is simple, ψ is positive on (−c,c), even, and analytic on J (regular singular end points; ψ(±c) ≠ 0, since otherwise the power series at c vanishes). The kernel e^{−iωst/c} is symmetric and −((c²−t²)k_t)_t + ω²t²k is symmetric in s, t for k = e^{−iωst/c}: it equals (ω²s² + ω²t² − ω²s²t²/c² − 2iωst/c)k. So 𝓕ψ(s) = ∫_Jψ(t)e^{−iωst/c}dt is again a bounded solution, 𝓕ψ = νψ on J; ν = ∫_Jψ/ψ(0) > 0. This continues ψ to an entire function, (a) holds on ℂ, and 𝓕ψ = νψ is (c) (s = cy/β). By (c) and evenness ∫_IΨ(y)e(ty)dy = ν(β/c)∫_Jψ(s)e^{iωts/c}ds = (βν²/c)ψ(t): the first part of (d) with λ = βν²/c; so ψ ∈ L²(ℝ), its Fourier transform is λ^{−1}1_IΨ. Multiplying the first part of (d) by e(−ty) and integrating over t ∈ J gives the second part. λ∫_Jψ² = ∫_IΨ² < ∫_ℝΨ² = ∫_Jψ². Integrating (a) over (0,c) gives ∫_0^c(M−t²)ψ = 0. So M ∈ (0,c²), and q = (c²−t²)ψ′ has q(0) = q(c) = 0, q′ < 0 for t < √M, q′ > 0 for t > √M; so q < 0 in (0,c). ∎

## 3. The functions b, b_t and the density D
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

## 4. The identity
**Proposition 6.** Let Σ, m be as in Lemma 1, |Σ| = 2β, and f_i ∈ L²(S_i), S_1 ⊂ [x_1−c,x_1], S_2 ⊂ [x_2,x_2+c], x_1 ≤ x_2. Then
 (4.1) λ(‖f_1‖² + ‖f_2‖²) − ∫_Σ|f_1^ + f_2^|²dξ = ∫_ℝ D(m(ξ)) |f_1^(ξ) − θ(m(ξ))f_2^(ξ)|² dξ ≥ 0.
*Proof.* m maps ℂ_− into ℂ_−, |Im m(ξ)| ≥ |Im ξ|, and m(ξ) = ±β only at the 2N end points p of Σ, where m′ ≥ 1; so log⁺|m(ξ)∓β|^{-1} ≤ K(1 + Σ_plog⁺|ξ−p|^{-1}) in the closed half-plane. We use: (*) if H ∈ H¹ is bounded in ℂ_− and q is analytic in ℂ_−, |q| ≤ K(1+Σ_plog⁺|ξ−p|^{-1}), with continuous boundary values on ℝ off the points p and the poles μ_k of m (a finite set), then qH ∈ H¹ and ∫_ℝqH = 0 (the integrals of |qH| over horizontal lines are bounded, and the boundary values are the ones above a.e.). At the μ_k the functions q below are bounded but in general not continuous, since m = ∞ there.
The functions g_i(ξ) = f_i^(ξ)·(f_i^)^♯(ξ) are entire, = |f_i^|² on ℝ. For i = 2: e(x_2ξ)f_2^(ξ) and e(−(x_2+c)ξ)(f_2^)^♯(ξ) are transforms of functions on [0,c] (∫_0^cf_2(x_2+t)e(−tξ)dt and ∫_0^c f̄_2(x_2+c−t)e(−tξ)dt); so e(−cξ)g_2 is a bounded function in H¹; the same for g_1. By (3.2) and Lemma 3, q = e(cξ)·(b_t/b)(m(ξ)) is as in (*): |e(cξ)| = e^{2πc|Im ξ|} ≤ e^{2πc|Im m(ξ)|}. Hence ∫(b_t/b)(m)|f_i^|² = ∫q·e(−cξ)g_i = 0 and by (3.3)
 (4.2) ∫_ℝD(m)|f_i^|² = ∫_ℝ(λ − 1_Σ)|f_i^|² = λ‖f_i‖² − ∫_Σ|f_i^|² (1_I(m(ξ)) = 1_Σ(ξ)).
Similarly e(x_2ξ)f_2^ and e(−x_1ξ)(f_1^)^♯ are transforms of functions on [0,c]; so H = f_2^·(f_1^)^♯ = e(−(x_2−x_1)ξ)·(bounded H¹ function) is a bounded H¹ function because x_2 ≥ x_1. By Lemma 4 q = Φ∘m is as in (*), so ∫Φ(m)f_2^ f̄_1^ = 0 and, with Dθ = 1_I − Φ,
 (4.3) ∫_ℝD(m)θ(m) f_2^ f̄_1^ dξ = ∫_Σ f_2^ f̄_1^ dξ.
Expanding the right side of (4.1) and inserting (4.2), (4.3) gives λ(‖f_1‖²+‖f_2‖²) − ∫_Σ|f_1^|² − ∫_Σ|f_2^|² − 2Re∫_Σf_2^f̄_1^. The integral is ≥ 0 by Proposition 5. ∎

## 5. End of the proof
By (4.1) ‖P_ΣP_Sf‖² ≤ λ‖f‖² for f ∈ L²(S). For S = J (x_1 = x_2 = 0), Σ = I (m = id) this gives ‖P_IP_J‖² ≤ λ, and Lemma 2 gives equality for ψ1_J: ∫_IΨ² = λ∫_Jψ². So λ = ‖P_IP_J‖², and ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for all finite unions Σ of intervals with |Σ| = 2β. If Σ is measurable, 0 < |Σ| < ∞, choose finite unions Σ_n with |Σ_n| = |Σ|, |Σ_nΔΣ| → 0; ‖(P_Σ − P_{Σ_n})P_S‖ ≤ (|ΣΔΣ_n||S|)^{1/2} → 0 (Hilbert–Schmidt norm). ‖P_IP_J‖ depends only on |I||J|. ∎
