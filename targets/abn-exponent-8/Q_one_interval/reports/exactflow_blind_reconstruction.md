Curated by Paata Ivanisvili

# Blind reconstruction: N131, exact inequality for one interval and a finite union

Start: Thu Dec 31 02:41 AM PT 2026. Read: briefs/OWN_VM_RULES.md, briefs/CHECK_BRIEF.md, blind_inputs/N131_exactflow_level1.md (md5 3c360a6d3e8a0d0a6eef7533ee8e0681). Nothing else about this statement was opened.

| statement | verdict | level |
|---|---|---|
| (a) 0 < u ≤ |T|/2 | PROVED | 1 |
| (b) |F(b)|² ≤ 4π Re∫_b^∞ (MF) conj F, and the same on (−∞,b) | PROVED | 1 |
| (c) interval S | PROVED | 1 |

## 1. (a), and the algebra of q

*(a)* On T no factor of q is 0 or ∞, so |q| ∈ (0,∞), u > 0, and 2|q|^{1/2} ≤ 1+|q| gives u ≤ |T|/2. ∎

*(q)* The poles α_j are simple, so q(w) = 1−Σ_jc_j/(w−α_j) with −c_j = (α_j−β_j)Π_{i≠j}(α_j−β_i)/(α_j−α_i). For i ≠ j the point α_j is outside of [α_i,β_i], so each quotient is > 0, and c_j > 0. Comparing the coefficients of 1/w at ∞: Σ_jc_j = Σ_j(β_j−α_j) = |T|. For all w, v that are not poles
 (1) q(w)−q(v) = (w−v)Σ_jc_j/((w−α_j)(v−α_j)), q'(w) = Σ_jc_j/(w−α_j)² > 0.
So q increases on (α_i,β_i) from −∞ to 0: q maps every component of T diffeomorphically onto (−∞,0), and on T
 (2) 1−q(w) = 1+|q(w)| = Σ_jc_j/(w−α_j).

## 2. (b) implies (c)

Let S = (c−L/2,c+L/2) (end points do not matter), F ∈ PW_T, and for 0 ≤ t ≤ L let (F_t)^ := e^{−π(L−t)u}F^. As u is bounded and F^ ∈ L²(T) ⊂ L¹(T), t ↦ F_t is C¹ with values in L²(ℝ), ∂_tF_t = πMF_t, and F_t(y) is continuous in (t,y). Hence
 Φ(t) := ∫_{|y−c|>t/2}|F_t(y)|²dy
is C¹ on [0,L] and
 Φ'(t) = 2πRe∫_{|y−c|>t/2}(MF_t)conj F_t dy −½|F_t(c+t/2)|²−½|F_t(c−t/2)|².
By (b) for F_t ∈ PW_T, at b = c+t/2 (right half line) and at b = c−t/2 (left half line), the two last terms are together at most 2πRe∫_{|y−c|>t/2}(MF_t)conj F_t. So Φ' ≥ 0 and
 ∫_{ℝ∖S}|F|² = Φ(L) ≥ Φ(0) = ‖F_0‖² = ∫_T|F^|²e^{−2πLu}dw ≥ e^{−πL|T|}‖F‖²,
the last step by (a). ∎

## 3. Proof of (b)

**Step 0 (reductions).** M commutes with translations, so b = 0. If F ∈ PW_T, then F(−y) has its spectrum in −T; q_{−T}(−w) = 1/q_T(w), and u does not change under q → 1/q. So the second inequality for T is the first one for −T. With a := F^ ∈ L²(T) let
 I(a) := 4πRe∫_0^∞(MF)(y)conj F(y)dy.
|I(a)| ≤ 2π|T|‖a‖² and |F(0)|² ≤ |T|‖a‖², so both sides of |F(0)|² ≤ I(a) are continuous in L²(T), and we may assume a ∈ C_c^∞(T).

**Step 1 (kernel).** ∫_0^∞e^{2πixy−2πεy}dy = (i/2π)(x+iε)^{−1}. So 4πRe∫_0^∞e^{−2πεy}(MF)conj F dy = 2Re∫∫u(w)a(w)ā(v) i(w−v+iε)^{−1}dwdv, and after symmetrisation in (w,v) this is
 ∫∫(u(w)+u(v)){ε Re[a(w)ā(v)]−(w−v)Im[a(w)ā(v)]}((w−v)²+ε²)^{−1}dwdv.
Im[a(w)ā(v)] vanishes for w = v and is smooth, so for ε → 0
 (3) I(a) = 2π∫_Tu|a|²dw−∫∫(u(w)+u(v))Im[a(w)ā(v)](w−v)^{−1}dwdv (bounded integrand).

**Step 2 (reduction to one half line).** For p < 0 let w_i = w_i(p) ∈ (α_i,β_i) be the solutions of q(w_i) = p, and e_i := (√c_j/(w_i−α_j))_{j=1..N} ∈ ℝ^N. By (1), ⟨e_i,e_{i'}⟩ = 0 for i ≠ i' and |e_i|² = q'(w_i). Let
 A(p) = (A_1,…,A_N)(p) := Σ_ia(w_i)q'(w_i)^{−1}e_i ∈ C_c^∞((−∞,0);ℂ^N), U(p) := |T||p|^{1/2}/(1+|p|), so u = U∘q.
Then |A(p)|² = Σ_i|a(w_i)|²/q'(w_i), hence ∫_Tu|a|²dw = ∫_{−∞}^0U|A|²dp, and A_jdp is the image of a_jdw, a_j(w) := √c_ja(w)/(w−α_j), under q:
 (4) ∫_Ta_j(w)φ(q(w))dw = ∫_{−∞}^0A_j(p)φ(p)dp (φ bounded on compact sets).
By (1), Im[a(w)ā(v)]/(w−v) = Σ_jIm[a_j(w)ā_j(v)]/(q(w)−q(v)) if q(w) ≠ q(v). Integrate over {|q(w)−q(v)| > ε}, use (4) in both variables for every j, and let ε → 0 (after summation on the left, and for each j on the right, the integrands are bounded with compact support):
 (5) I(a) = Σ_jJ(A_j), J(A) := 2π∫U|A|²dp−∫∫(U(p)+U(p'))Im[A(p)Ā(p')](p−p')^{−1}dpdp'.

**Step 3 (scalar inequality).** *For A ∈ C_c^∞((−∞,0)): J(A) ≥ |T|·|∫_{−∞}^0A(p)dp/(1−p)|².*
Put p = −e^{−2s}, b(s) := |T|^{1/2}A(p)e^{−s}/cosh s ∈ C_c^∞(ℝ). Then dp = 2e^{−2s}ds, U = |T|/(2cosh s), 1−p = 2e^{−s}cosh s, p−p' = 2e^{−s−s'}sinh(s−s'), and (cosh s+cosh s')/sinh(s−s') = cosh((s+s')/2)/sinh((s−s')/2). So |T||∫A dp/(1−p)|² = |∫b|², and with b_± := e^{±s/2}b
 J(A) = ½(K(b_+)+K(b_−)), K(g) := 2π∫|g|²ds−∫∫Im[g(s)ḡ(s')]/sinh((s−s')/2)dsds'.
Let G(k) = ∫g(s)e^{−iks}ds. From ∫g(s'+r)ḡ(s')ds' = (1/2π)∫|G|²e^{ikr}dk and ∫_{−∞}^∞sin(kr)/sinh(r/2)dr = 2πtanh(πk):
 K(g) = ∫|G(k)|²(1−tanh πk)dk = ∫|G(k)|²e^{−πk}dk/cosh πk.
Let B(z) = ∫b(s)e^{−izs}ds (entire), h(z) := e^{−πz/2}B(z). The transforms of b_± are B(k±i/2), and |h(k±i/2)|² = e^{−πk}|B(k±i/2)|². Hence
 J(A) = ½∫(|h(k+i/2)|²+|h(k−i/2)|²)dk/cosh πk.
B decays rapidly in |Im z| ≤ ½, so the residue theorem for h(z)/sinh πz in this strip gives h(0) = ½∫(h(k+i/2)+h(k−i/2))dk/cosh πk. Since ∫dk/cosh πk = 1, Cauchy–Schwarz yields |∫b|² = |h(0)|² ≤ J(A). ∎

**Step 4 (end).** By (4) with φ = 1/(1−p): X_j := ∫A_jdp/(1−p) = √c_j∫_Ta(w)dw/((w−α_j)(1−q(w))). By (2) Σ_j√c_jX_j = ∫_Ta dw = F(0). So by Σc_j = |T|, Step 3 and (5)
 |F(0)|² ≤ |T|Σ_j|X_j|² ≤ Σ_jJ(A_j) = I(a). ∎

## 4. Remarks and checks (not part of the proof)

**4π in (b) is optimal for every T.** For a(w) := (1−q(w))A(q(w)) one gets A_j = √c_jA, equality in the Cauchy–Schwarz step of Step 4, and I(a)/|F(0)|² = J(A)/|∫b|². With B(z) = e^{πz/2−εz²} (b is a Gaussian, a ∈ L²(T); the forms are continuous) this ratio is e^{ε/2}∫e^{−2εk²}dk/cosh πk → 1 for ε → 0.

**Exponent in (c).** For N = 1 the largest eigenvalue λ_0 of the time–band limiting operator satisfies 1−λ_0 ~ 4√π·√c e^{−2c}, c = π|S||T|/2 (Fuchs 1964, quoted from memory). So the factor e^{−π|S||T|} has the right exponent.

**Numerical tests** (N = 1, 2, 3, 4; one of the examples has a gap of length 0.02):
- direct test of (b) with all integrals taken in y and a polynomial basis on each component: the minimum of I/|F(b)|² over the span lies between 1.00006 and 1.15 (never below 1), for b = 0 and 0.37 and both half lines;
- direct test of (c) for |S| = 0.2, 0.6: the difference of the two forms is positive definite on the same spans;
- the identity I(a) = Σ_jJ(A_j) with the strip formula of Step 3 against direct integration in y, random F: relative difference 7·10^{−9} (N = 1) and 10^{−6} (N = 2) with the k-integral cut at |k| = 14; 11 equal digits for N = 3, 4 with the cut at |k| = 70 (for N = 3, 4 the cut at 14 is too short: up to 3·10^{−4}).

**What is used.** Elementary: the residue theorem, the Fourier transform of 1/sinh, Cauchy–Schwarz. The only structural fact is (1): (q(w)−q(v))/(w−v) is a positive kernel of rank N, which splits the form for T into N copies of the form for one interval. No hint was used. (c) needs that S is an interval: the flow shrinks S to a point.

**Verdict: PROVED as stated, (a), (b), (c), level 1.** End: Thu Dec 31 02:48:16 AM PST 2026
