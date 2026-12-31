Curated by Paata Ivanisvili

# N213, speeds: blind reconstruction of S5, S6, S7, S8

Thursday 31 December 2026 (Pacific time; started 00:03). STATE: complete.

Input: only EX/blind_inputs/N213_speeds_level1.md (md5 2d3df4ca2b8c1d2fecf3d07643173396). S1–S4 belong to another reader; S4 is used only for the wording of (i).
Order: S7, S6, S8, S5.

## 0. Verdicts
| statement | verdict | level |
|---|---|---|
| S5 | PROVED, with c′ = c(1−α)/4 for α < 1 and c′ = c/36 for α = 1 | 1 |
| S6 | PROVED, with the stronger (2.4); the two facts offered in the statement are used | 1 |
| S7 | PROVED | 1 |
| S8 | PROVED, both directions; converse with c = (1−θ)/C | 1 |

## 1. S7
P_t = e^{−tN}; π(x)p_t(x,y) = π(y)p_t(y,x) ≥ 0; E gNh = ½Σπ(x)J(x,y)(g(x)−g(y))(h(x)−h(y)), J ≥ 0. Let r := F^{p/2}, p′ = p/(p−1).
*Step 1.* By Hölder's inequality, symmetry and (A+B)/2 ≥ (AB)^{1/2}
 ‖P_tF‖_p‖F^{p−1}‖_{p′} ≥ E F^{p−1}P_tF = ½Σπ(x)p_t(x,y)[F(x)^{p−1}F(y)+F(y)^{p−1}F(x)] ≥ Σπ(x)p_t(x,y)r(x)r(y) = E rP_tr.
*Step 2.* Spectral theorem and Jensen's inequality: E rP_tr ≥ E r²·exp(−tE rNr/E r²).
*Step 3.* For a > b > 0: (a^{p/2}−b^{p/2})² = (p²/4)(∫_b^a x^{(p−2)/2}dx)² ≤ (p²/(4(p−1)))(a−b)(a^{p−1}−b^{p−1}). So E rNr ≤ (p²/(4(p−1)))E F^{p−1}NF.
As ‖F^{p−1}‖_{p′} = (E F^p)^{1−1/p} and E r² = E F^p, the three steps give S7. ∎ (F ≥ 0 is enough.)

## 2. S6
γ = standard Gaussian measure on ℝ^n. *p = 2:* the spectral theorem and Jensen give ‖e^{−tN}f‖₂ ≥ e^{−tI₂}‖f‖₂, I₂ ≥ 0. Let p > 2, so 1 < r < 2. For τ > 0 define s = s(τ) > 0 by e^{2s} = (e^{2τ}+1)/2, and a := e^{2s}, β := a−1 = (e^{2τ}−1)/2.
*Step 1:* (2.1) N*_τ(f) ≥ ‖e^{−pτN/2}f‖_p. For a polynomial G ≠ 0 let K = e^{−pτN/2}G. Then N_τ(K) ≤ ‖G‖_r and E fK = E(e^{−pτN/2}f)G. Polynomials are dense in L^r(γ).
*Step 2:* (2.2) N*_τ(f) ≤ ‖e^{−s(τ)N}f‖_p. Let K be entire, N_τ(K) < ∞, L(x) := ∫K(e^sx+iβ^{1/2}g)dγ(g). If x, g are independent with law γ, then e^sx+iβ^{1/2}g has exactly the law w_τ. So L is defined almost everywhere and ‖L‖_{L^r(γ)} ≤ N_τ(K) by Jensen's inequality. It remains to show
 (2.3) E fK = E(e^{−sN}f)L.
For *polynomials* K Mehler's formula e^{−uN}K(x) = ∫K(e^{−u}x+(1−e^{−2u})^{1/2}g)dγ(g) is an identity between polynomials in e^{−u}, so it holds for u = −s: L = e^{sN}K, and (2.3) follows. For *general* K put q := e^{−sN}f. Then
 E qL = C∬q(e^{−s}y)K(y+iη)e^{−|y|²/2a−|η|²/2β}dydη.
The mean value inequality for |K|^r and N_τ(K) < ∞ give |K(y+iη)| ≤ C_ε exp(((1+ε)/r)(|y|²/2a+|η|²/2β)) for every ε > 0; take (1+ε)/r < 1. So for fixed η we may shift y to y−iη and get
 E qL = C∬q(e^{−s}(y−iη))K(y)e^{−(y−iη)²/2a−|η|²/2β}dydη, (y−iη)² := Σ(y_j−iη_j)²,
which converges absolutely because β < a. As 1/β−1/a = 1/(aβ) and (1+β)/a = 1, the integral over η is Q(y)e^{−|y|²/2} with a polynomial Q that does not depend on K. So E qL = ∫QKdγ for all K with N_τ(K) < ∞. For polynomials K this is E fK; hence Q = f, which is (2.3). (E|fK| < ∞ by the growth bound with η = 0, since ar > 1.) So |E fK| ≤ ‖e^{−sN}f‖_p‖L‖_{L^r(γ)} ≤ ‖e^{−sN}f‖_pN_τ(K), and this is (2.2).

*Step 3.* Let ψ(τ) = log N*_τ(f); it is finite by (2.1), (2.2) and convex on (0,∞). By (2.1) and (2.2) ψ(τ) → ψ(0) := log‖f‖_p for τ → 0, so ψ is convex on [0,∞). By (2.1), for ε → 0,
 ψ(ε)−ψ(0) ≥ log‖e^{−pεN/2}f‖_p−log‖f‖_p = −(p/2)εI_p(f)+o(ε),
because (d/du)E|e^{−uN}f|^p = −p Re E|f|^{p−2}f̄Nf at u = 0. So ψ(τ) ≥ ψ(0)−(p/2)τI_p(f) for all τ > 0, and by (2.2) ‖e^{−s(τ)N}f‖_p ≥ exp(−(p/2)τI_p(f))‖f‖_p. For t > 0 choose τ with s(τ) = t, that is τ = ½log(2e^{2t}−1):
 (2.4) ‖e^{−tN}f‖_p ≥ exp(−(p/4)log(2e^{2t}−1)·I_p(f))‖f‖_p.
Since I_p(f) ≥ 0 (e^{−tN} is a contraction) and 2e^{2t}−1 ≤ e^{4t}, that is τ ≤ 2t, this gives S6. ∎
(2.4) is stronger for large t: there the factor of I_p is (p/2)(t+½log 2), not pt.

## 3. S8
φ(x) = |x|^{p−2}x; N = ΣE_i with E_if = (f(x)−f(x^i))/2, so ‖Nf‖_p ≤ n‖f‖_p on {−1,1}^n. x₁ = ½log(p−1) is the hypercontractive time: ‖Q‖_p ≤ e^{x₁d}‖Q‖₂ if Q has degree ≤ d.
*First part.* Let ‖f‖_p = 1, D = I_p(f), t ≥ 0. P_t is injective, so ‖P_tf‖_p = e^{−A} with 0 ≤ A < ∞. We have to show cA ≤ (t+x₁)D. Let A > 0 and 0 < δ < A/(t+x₁) (note t+x₁ > 0), η := A−(t+x₁)δ > 0. For m ∈ ℕ let d = ⌈δm⌉, F(x^{(1)},…,x^{(m)}) = ∏f(x^{(j)}) on {−1,1}^{nm}, G the part of F with |S| < d, and h = F−G. Then ‖F‖_p = 1, ‖P_tF‖_p = e^{−Am}, E φ(F)NF = mD, and
 ‖G‖_p ≤ e^{x₁d}‖G‖₂ ≤ e^{(x₁+t)d}‖P_tG‖₂ ≤ e^{(x₁+t)d}‖P_tF‖₂ ≤ e^{(x₁+t)d}‖P_tF‖_p ≤ e^{x₁+t}e^{−ηm}.
So G is exponentially small, while N has the norm ≤ nm. With |φ(a)−φ(b)| ≤ (p−1)|a−b|(|a|+|b|)^{p−2} and Hölder's inequality
 |E φ(h)Nh−E φ(F)NF| ≤ ‖φ(h)−φ(F)‖_{p′}‖Nh‖_p+‖φ(F)‖_{p′}‖NG‖_p ≤ C(p,t)nm e^{−ηm}, E|h|^p ≥ (1−‖G‖_p)^p.
ĥ(S) = 0 for |S| < d, so by hypothesis mD+C(p,t)nm e^{−ηm} ≥ cδm(1−o(1)). Divide by m and let m → ∞: D ≥ cδ. Let δ → A/(t+x₁): D ≥ cA/(t+x₁). ∎
*Converse.* C > 0 (for f = W_{{1}}, the first coordinate function, ‖P₁f‖_p = e^{−1}‖f‖_p and I_p(f) = 1). Let q := 1+e²(p−1) > p and 1/p = (1−θ)/2+θ/q, 0 < θ < 1. Let ĥ(S) = 0 for |S| < d, h ≠ 0. Then ‖P₁h‖₂ ≤ e^{−d}‖h‖₂ ≤ e^{−d}‖h‖_p, ‖P₁h‖_q ≤ ‖h‖_p (hypercontractivity), so ‖P₁h‖_p ≤ ‖P₁h‖₂^{1−θ}‖P₁h‖_q^θ ≤ e^{−(1−θ)d}‖h‖_p. By assumption e^{−CI_p(h)} ≤ e^{−(1−θ)d}, that is
 E|h|^{p−2}hNh ≥ ((1−θ)/C)d E|h|^p, 1−θ = (1/p−1/q)/(1/2−1/q). ∎
Order of the constants: p, c → f, t (hence A, D) → δ → η → m → ∞.

## 4. S5
𝕋 = ℝ/2πℤ with the normalized Haar measure; A := Σ|∂_j|^α has the multiplier Σ|m_j|^α. For 0 < α ≤ 1 (even ≤ 2) e^{−t|∂|^α} is the convolution with a symmetric probability measure (stable law mod 2π). Let sg(y) := sgn cos y, u_t := e^{−t|∂|^α}sg, f̃ the multilinear extension of f, f̃(e^{−s}x) = P_sf(x). Fix c from the supposition, and let f̂(S) = 0 for |S| < d.
*Step 1.* F(y) := f̃(sg(y₁),…,sg(y_n)). The sg(y_j) are independent uniform signs, so ‖F‖_p = ‖f‖_p. As sg(y+π) = −sg(y), sg has only odd frequencies. So W_S(sg(y)) = ∏_{j∈S}sg(y_j) has only frequencies m with supp m = S, for which Σ|m_j|^α ≥ |S|. Hence Σ|m_j|^α ≥ d on supp F̂, and by the supposition
 (4.1) ‖e^{−tA}F‖_p ≤ e^{−cdt}‖f‖_p.
(If the supposition is meant for trigonometric polynomials only, apply it to the Fejér means of F; they have no new frequencies and tend to F in L^p.)
*Step 2.* f̃ is affine in each variable and e^{−tA} averages over independent shifts, so e^{−tA}F(y) = f̃(u_t(y₁),…,u_t(y_n)). Write y_j = y′_j+π(1−x_j)/2 with x_j = ±1 uniform, y′_j uniform on (−π/2,π/2), all independent. As u_t(y+π) = −u_t(y), e^{−tA}F(y) = f̃(x₁u_t(y′₁),…,x_nu_t(y′_n)). For fixed x the mean over y′ is f̃(κx), κ = κ(t) := E u_t(y′_1) = ∫_𝕋 sg·u_t, because sg(y)u_t(y) = u_t(y′). By Jensen's inequality and (4.1)
 (4.2) ‖P_{s(t)}f‖_p ≤ e^{−cdt}‖f‖_p, s(t) := −log κ(t).
*Step 3 (s(t) is small).* The Fourier coefficients of sg have modulus 2/(π|k|) for odd k and are 0 otherwise. So
 1−κ(t) = (8/π²)Σ_{k>0 odd}k^{−2}(1−e^{−tk^α}) ≤ (8/π²)Σ_{k>0 odd}k^{−2}min(1,tk^α).
*α < 1:* Σ_{k odd}k^{α−2} ≤ 1+½∫_1^∞x^{α−2}dx ≤ 3/(2(1−α)), so 1−κ(t) ≤ 2t/(1−α). *α = 1, 0 < t ≤ 1:* Σ_{k≤1/t}1/k ≤ 1+½log(1/t) and Σ_{k>1/t}k^{−2} ≤ t²+t/2 (odd k), so 1−κ(t) ≤ (8/π²)(5/2)t log(e/t) ≤ 3t log(e/t). If 1−κ ≤ ½, then −log κ ≤ 2(1−κ).
*Step 4, α < 1.* For t ≤ (1−α)/4: s(t) ≤ 4t/(1−α). So for 0 ≤ τ ≤ 1 and t := (1−α)τ/4 we have s(t) ≤ τ, and by (4.2) ‖P_τf‖_p ≤ ‖P_{s(t)}f‖_p ≤ e^{−c′dτ}‖f‖_p with c′ := c(1−α)/4. For τ > 1 write P_τ = (P_{τ/k})^k with k ≥ τ; P_{τ/k} preserves the condition on f̂. This is S4(i) with c′.
*Step 4, α = 1.* Let 0 < τ ≤ 1, ℓ := log(e/τ) ≥ 1, t := τ/(36ℓ). Then log(e/t) = ℓ+log ℓ+log 36 ≤ ℓ(2+log 36), so 3t log(e/t) ≤ τ(2+log 36)/12 < τ/2 ≤ ½ and s(t) ≤ 6t log(e/t) < τ. By (4.2) ‖P_τf‖_p ≤ ‖P_{s(t)}f‖_p ≤ exp(−(c/36)dτ/log(e/τ))‖f‖_p. ∎
The proof uses only p ≥ 1.

## 5. Tests and remarks
1. *Attempts to refute (double precision, programs not stored).* S7: minimization over F on 500 random chains with 2–5 states, p from 1.05 to 10: no violation beyond rounding. S6 in the stronger form (2.4), n = 1, complex polynomials of degree ≤ 7, p = 2.2, 3, 4, 8, t from 0.01 to 2: no violation. S5: only the Jensen step ‖P_{s(t)}f‖_p ≤ ‖e^{−tA}F‖_p behind (4.2) (360 random cases, n ≤ 3) and the bounds of Step 3: no violation. S8 was not tested (its constant c is not known).
2. *Facts taken from the statement of S6 without proof:* convexity of log N*_τ(f) and N_τ(e^{−pτN/2}G) ≤ ‖G‖_r. The second one was tested for n = 1 (degree ≤ 5, p = 2.5, 4, 8): no violation. The first one was not tested.
3. *Standard facts used:* hypercontractivity on the cube (S8), Mehler's formula and density of polynomials in L^r(γ) (S6), positivity of e^{−t|∂|^α} for α ≤ 1 (S5).
4. *S8* shows: some c > 0 exists if and only if some C exists, and one may take C = (1+x₁)/c.
5. *S5:* c′ → 0 for α → 1, because Σ_{k odd}k^{α−2} diverges at α = 1; this is where the logarithm comes from. The cause is the jump of sgn cos.
6. *Independence.* Only the input file was opened in this task. From two earlier blind reconstructions on N213 I know my own reports (D1, P2); the pointwise inequality in S7, Step 3, occurs there too, nothing else was taken over. No hint was used.
