Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N149: Theorems A, B, C, Corollary, Proposition, Remarks)

Audited file: `constructor_A.md`, md5 b3f1553dd0c0452291a3b92a82da1425.
Started: 29 December 2026, 11:25 AM PT. First complete verdict: 29 December 2026, 12:30 PM PT.
"paper I", "paper II", "sheet" are as in the audited file. C, c > 0 depend on m, N (and on the test functions where these occur) only. I did not read the blind files, except `blind_statements_A.md`.

## 0. Verdicts

**No fatal error. The induction (Hölder for one measure + localization) is correct**; I wrote out every step (Sections 1–6) and attacked it numerically. One step has a real gap (F1), which is closed by a short lemma with the hypotheses at hand; the other fixes are missing details.

| claim | verdict |
|---|---|
| Proposition (coercivity) | **VALID WITH FIXES** F1–F4 |
| Theorem A, N = 1 (Simon's conjecture for one critical point of any order) | **VALID**; F1 does not concern it (no non-resonant tuples); F4 is detail |
| Theorem A, N ≥ 2 | **VALID WITH FIXES** F1, F4 |
| Theorem B | **VALID WITH FIXES** F1–F5 |
| Corollary | **VALID WITH FIXES** F1, F6 (definition of Λ_A for even m) |
| Theorem C | **VALID WITH FIXES** F7 (length of the interval); the perturbation step is confirmed by exact rational algebra |
| Remark (a) | heuristic, no claim |
| Remark (b) | k ≥ 3: true, **not proved in the text, coefficient wrong by the factor 3/2** (E1); complete proof in Section 9. k = 2: conjecture |
| Remark (c) | **VALID**, two small additions (coset argument, triangle case) |

*Conditional on* the audited results that are quoted; I checked that their hypotheses match, not their proofs: `prop:two` (all m_k = 1), Theorem 2 of the sheet for (4−x²)², `lem:trunc`, `lem:HA`, `lem:gn`, `lem:energy`, and the theorems of Rakhmanov, Denisov and Nazarov–Peherstorfer–Volberg–Yuditskii.

**Answers to the nine points.** 1: one measure for all m, also outside [−2,2] and for the subtracted terms (Lemma 1); Hölder in the right direction. 2: true for each degree separately (2.2–2.5, `check2`, `check3`); the test with complex φ_ω and polarization is enough; each resonance set is one coset of a torus (two sets on the line); the reduction of the largest exponent is proved in the text only for resonant tuples: F1. 3: exponents exist in every case (table in Section 3), κ = 2, r = 3 included. 4: exponents correct, base cases give exactly N_1. 5: correct with F4; a small remaining mass is harmless; the error of a cut is paid by the short neighbour. 6: K depends on m, N only. 7: correct; N_m of the truncations is bounded. 8: correct, exact polynomials in Section 8. 9: both directions correct.

**What is new.** The proof of "⇒" in arXiv:2605.06722 (the only claim of it in the literature for m ≥ 3) is not valid: its Proposition 8.4 is false (Section 10.1). So Theorem A is new for N = 1, m ≥ 3 in the direction "⇒" ("⇐" is Yan 2018), and for N ≥ 2, m ≥ 3 in both directions; Theorem B is new for k ≥ 2 and answers a question of Kupin (2005, Section 6.2); Theorem C, the Proposition and Remark (c) are new as far as I could find.

## 1. Step 1 (positivity, one measure for all m) — correct; the proof of the formula on the line was missing

*Circle.* `eq:Hint` of paper II: H_W(α) = −∫W log(1−|f|²)dm = ∫W log|𝔞|²dm for finitely supported α and every weight W ≥ 0 (then for every real trigonometric polynomial W, by linearity). 𝔞 does not depend on W, |𝔞| ≥ 1. For W = 1 only the term −log(1−|α_n|²) is left. So ϖ_x = log|𝔞|²dm and H_0 = −Σlog(1−|α_n|²) ≤ C‖α‖_2² for ‖α‖_∞ ≤ ½.

*Line.* The formula used in Step 1 is only announced in the outline on the sheet. Papers I and II prove H_A ≥ 0 in another way. Complete proof:

**Lemma 1.** Let x be finitely supported, x_{2n} > −2. Let 𝔞 be the inverse transmission coefficient of J_x and E_i its eigenvalues outside [−2,2]. For every real polynomial A
 H_A(x) = (1/2π)∫_{−2}^2 A(y)√(4−y²) log|𝔞|²dy + Σ_i|∫_{±2}^{E_i}A(t)√(t²−4)dt| = ∫A dϖ_x,
 ϖ_x = (1/2π)log|𝔞|²√(4−y²)dy on (−2,2), n(y)√(y²−4)dy for |y| > 2, n(y) = number of E_i beyond y. So ϖ_x ≥ 0 does not depend on A.

*Proof.* Let E = z+1/z, |z| < 1, ψ_n = z^n to the right of supp x, Jψ = Eψ; to the left ψ_n = 𝔞(z)z^n+𝔟(z)z^{−n}. With g(z) = 𝔞(z)∏p_n: (1−z²)g(z) is a Laurent polynomial, g is analytic at 0 and g(0) = 1 (put ψ_n = z^n·(…): p_n h_{n−1} = (1+z²−q_nz)h_n−p_{n+1}z²h_{n+1}). If g(z) = 0, 0 < |z| < 1, then ψ ∈ ℓ², so E is an eigenvalue, z is real; the zeros z_i are simple. For |z| = 1, z ≠ ±1, the Wronskian gives |𝔞|²−|𝔟|² = 1. For small z, g = det((E−J)(E−J_0)^{−1}), so log g = −Σ_k tr(J^k−J_0^k)/(kE^k).
 Let W(z) = Σ_jW_jz^j = −(z−1/z)²A(z+1/z); this is even in j and W = 4sin²φ·A(2cos φ) on |z| = 1. Let log g = Σ_{j≥1}c_jz^j.
 (i) *Coefficient side.* Σ_{j≥1}W_jc_j = (1/2πi)∮W log g dz/z over a small circle. With W dz/z = A(E)√(E²−4)dE (√(E²−4) = 1/z−z) this is Σ_kφ_k tr(J^k−J_0^k), Σφ_kE^k = Φ(E), Φ' = polynomial part of A√(E²−4); this is the Φ of the papers, since (1/π)∫√(4−t²)/(t−z)dt = √(z²−4)−z. Also W_0 = (1/π)∫_{−2}^2A√(4−t²)dt = c_A. Hence H_A(x) = −W_0Σlog p_n+Σ_{j≥1}W_jc_j.
 (ii) *Spectral side.* Divide g by the Blaschke factors (z_i−z)/(1−z_iz)·sgn z_i. The quotient has no zeros in the disc and at most simple poles or zeros at ±1, so the mean value theorem holds for its logarithm:
 (1/2π)∫W log|𝔞|dφ = W_0[−Σlog p_n−Σlog|z_i|]+Σ_{j≥1}W_j[c_j−Σ_i(z_i^j−z_i^{−j})/j].
 So H_A(x) = (1/2π)∫W log|𝔞|dφ+Σ_iG(β_i), β_i = 1/z_i, G(β) = −W_0log|β|−Σ_jW_j(β^j−β^{−j})/j, G(±1) = 0, G'(β) = −W(β)/β = (β−1/β)²A(β+1/β)/β; with t = β+1/β this is d|∫_{±2}^tA√(s²−4)ds|/dβ. The first integral is (1/2π)∫_{−2}^2A√(4−y²)log|𝔞|²dy. ∎

(Without 𝔞: apply Lemma `lem:energy` of paper I to the N-periodic continuation of x, N large and fixed. It gives H_A(x) = ∫A dϖ with one measure ϖ ≥ 0 for all A of bounded degree; this is enough for (1), but not for Step 2.)

*Inequality (1).* A_{m−1} = A_m^{(m−1)/m} on all of ℝ, because A_m = (4−y²)^{2m} is an even power; W_{m−1} = W_m^{(m−1)/m}. Hölder with the exponents m/(m−1), m: H_{m−1} = ∫A_m^{(m−1)/m}·1 dϖ ≤ H_m^{(m−1)/m}H_0^{1/m}. This is (1); the direction is right. For A = 1: Φ = y²/2, c_A = 2, H_0 = ½Σq_n²+Σ(p_n²−1−log p_n²) ≤ C‖x‖_2² for ‖x‖_∞ ≤ 1.

*Check:* `code_audit_A/check1_positive_measure.py`: both sides agree to 38 digits or better for A = 1, (4−y²)^{2,4,6}, (2−y)^4, (y(4−y²))^4, also with 2 and 3 eigenvalues outside [−2,2]; on the circle to 13 digits or better (N = 1, 2, 3).

## 2. Step 2 (orders of the homogeneous parts) — true; one gap (non-resonant tuples), two imprecisions

Notation: κ = 1, Ω = θ_0+(2π/N)ℤ on the circle, κ = 2, Ω = {0,π} on the line; M = κm, w = 2κ(m+1), b(z) = ∏_{ω∈Ω}(z−e^{iω}). (On the circle the frequencies of α are −ω; I do not write this.) ♯ = identity or complex conjugation, z_a = e^{±iη_a}.

**2.1 Imprecision: the resonance set on the line.** H_A is invariant under S², not under S. So H^{(r)}(x) = Σ_{σ∈{0,π}}Σ_je^{iσj}Σ_sk_σ(s)∏_ax_{j+s_a}, and there are two symbols, P_σ on T_σ = {Σφ_a+σ ≡ 0 mod 2π}. The text has only {Σ±φ_a ≡ 0}. Every tuple in {0,π}^r is resonant on exactly one of the T_σ. On the circle σ = 0. Each T_σ is one coset of a connected torus of dimension r−1 (the character ∏z_a is primitive), so it does not split.

**2.2 Lemma 2 (iterated sums).** Let 0 < ε ≤ d ≤ 1, Ψ ∈ C^∞ with support in [−R,R] and |Ψ^{(i)}| ≤ B_i, and let Q ≥ 1.
(a) If |e^{iν}−1| ≥ cd, then Σ_{n'<n}εe^{iνn'}Ψ(εn') = e^{iνn}Ψ_1(εn)+O((ε/d)^Q) for all n, supp Ψ_1 ⊂ [−R,R].
(b) If ν ≡ 0, the sum is Ψ_1(εn)+O(ε^Q), Ψ_1 = 0 left of −R and constant right of R.
In both cases |Ψ_1^{(i)}| ≤ B_i', where B_i' depends on the B's, c, R, Q only.
*Proof.* (a) Ψ_1 = Σ_{k<Q}c_kε^{k+1}Ψ^{(k)}, c_0 = (e^{iν}−1)^{−1}, (e^{iν}−1)c_k = −e^{iν}Σ_{i=1}^kc_{k−i}/i!. So |c_k| ≤ C_kd^{−k−1}, hence |Ψ_1^{(i)}| ≤ C since ε ≤ d. The function G(n) = e^{iνn}Ψ_1(εn) satisfies G(n+1)−G(n) = εe^{iνn}Ψ(εn)+O(ε(ε/d)^Q), and there are O(1/ε) sites. (b) Euler–Maclaurin. ∎

**2.3 Circle, H^{(r)}(x^ε) = O(ε^{2m+1}) for every r.** ∏ρ_n·(𝔟, 𝔞) comes from the product of the matrices I+[[0,u_n],[ū_n,0]], u_n = α_ne^{iθn} = εΣ_ωe^{i(θ−ω)n}φ_ω(εn) (a finite sequence with O(1/ε) terms). The part of degree l is the sum over n_1 < … < n_l of u_{n_1}ū_{n_2}u_{n_3}…. Let d = dist(θ,Ω) ≥ ε. After an odd number of steps the frequency is θ−(ω_1−ω_2+ω_3−…) with an alternating sum that has one + more; this sum is in Ω because Ω is a coset of a group, so (a) applies. After an even number of steps the frequency is in Ω−Ω, a finite set, and (a) with d = 1 or (b) applies. The errors stay O((ε/d)^Q), since each further step multiplies by O(ε) and sums O(1/ε) terms. The last factor has compact support; so for odd l the complete sum is O((ε/d)^Q), for even l it is O(1). For d ≤ ε all are O(1). ∏ρ_n^{−1} = exp(½Σ_kΣ_n|α_n|^{2k}/k) has bounded homogeneous parts. Each monomial of the part of degree r of log(1+|𝔟|²) contains a part of 𝔟, so it is O(min(1,(ε/d)^Q)). As W_m ≤ Cd^{2m}, the integral is O(ε^{2m+1}). ✓

**2.4 Line, H^{(r)}(x^ε) = O(ε^{4m+3}) for r ≤ 4m+1.** Imprecision of the text: the diagonal factors are not x_j/sin φ times 1; for even j there is cos φ. It is cleaner to use the sites n: x_{2n} = ε²(φ_0+φ_π)(2εn), x_{2n+1} = ε²(φ_0−φ_π)(2εn+ε) are ε² times smooth functions of εn. Transfer matrices T_n = p_{n+1}^{−1}[[y−q_n,−1],[p_{n+1}²,0]], (u_n,p_nu_{n−1}) ↦ (u_{n+1},p_{n+1}u_n), are real with determinant 1. With 𝒫 = [[e^{iφ},e^{−iφ}],[1,1]], y = 2cos φ, Λ = diag(e^{iφ},e^{−iφ}): 𝒫^{−1}T_n𝒫 = Λ+(2i sin φ)^{−1}R_n, where R_n is analytic in (x_{2n+1},x_{2n+2}), 0 at 0, with trigonometric polynomials of φ as coefficients. In the interaction picture the diagonal entries have the frequency 0 and the off-diagonal ones ±2φ in n; |e^{2iφ}−1| = 2|sin φ| = 2d. The part of degree s of R_n/sin φ is ε^{2s}/d = ε·(ε/d)·ε^{2s−2} times a smooth function of εn, so ≤ Cε if d ≥ ε. An entry of 𝔟 contains an odd number of off-diagonal factors, so its final frequency is ±2φ, and Lemma 2 gives, as before, O((ε/d)^Q) for all its homogeneous parts if d ≥ ε. For all d a product with l ≤ r factors 1/sin φ of total degree r is ≤ Cε^{2r}(εd)^{−l} = C(ε/d)^r(εd)^{r−l} ≤ C(ε/d)^r. So the part of degree r of log|𝔞|² = log(1+|𝔟|²) is ≤ C min((ε/d)^r,(ε/d)^Q) (d ≤ ε, d ≥ ε), and ∫_0^1d^{4m+2}(…)dd = O(ε^{4m+3}) for r < 4m+3. ✓
*Why only this contributes to H^{(r)}:* fix x and let t → 0. For d ≥ Ct the function log|𝔞(tx)|² is analytic in t/d, the region d ≤ Ct contributes O(t^{4m+3}) (|𝔞| ≤ C(1+t/d)^C), and an eigenvalue of J_{tx} has distance O(t²) from ±2 and contributes O((t²)^{2m+3/2}). So for r ≤ 4m+1 H^{(r)}(x) is the integral of the part of degree r. We need only r ≤ 2m+1. ✓

**2.5 From test sequences to zeros of the symbol.** Let 3 ≤ r ≤ 2m+1 and K = w−κr > 0. Insert x^ε = ε^κΣ_ωe^{iωj}φ_ω(εj) and expand φ_ω(ε(j+s)) in powers of εs. A tuple with Σ±ω_a+σ ≢ 0 gives O(ε^∞) (Poisson summation). The others give H^{(r)}(x^ε) = Σ_qε^{κr+q−1}L_q(φ)+O(ε^∞) with L_q(φ) = Σ_{resonant (ω_a)}∫P^{(q)}_{(ω_a)}(D)∏_aφ^♯_{ω_a}dt; P^{(q)}_{(ω_a)} is the part of degree q of the Taylor expansion of P at (ω_a), a polynomial on the hyperplane {Σ±η_a = 0}. By 2.3, 2.4 L_q(φ) = 0 for all φ_ω and all q < K. Let q be the smallest number for which some P^{(q)}_{(ω_a)} ≠ 0, and suppose q < K.
 *Polarization with multiplicities.* Put φ_ω = Σ_it_iψ_{ω,i} with complex t_i (circle), real t_i and real ψ (line). All coefficients of the polynomial L_q in t_i, t̄_i vanish. The type of a tuple is the number of times that each φ_ω and each conj φ_ω occurs. Tuples of the same type differ by permutations of the factors α and of the factors ᾱ; P is symmetric under them, so they contribute equally. So for every tuple ∫P^{(q)}_{(ω_a)}(D)∏ψ_adt = 0 for all ψ_a ∈ C_c^∞, complex ones as well (on the line by multilinearity). With Fourier transforms: ∫_{Σ±η_a=0}P^{(q)}∏ψ̂_a(η_a) = 0, so P^{(q)} = 0 on the hyperplane, a contradiction. Real φ_ω would not be enough on the circle; the text allows complex ones, as needed. Hence
 (O) *P has a zero of order ≥ K = w−κr at every resonant tuple of points of Ω.* ✓

**2.6 GAP: the bound k_a ≤ ⌈K/2⌉ for non-resonant tuples.** Write x = Σe^{iωj}ξ^ω. The term with the frequencies (ω_a) is a form in the ξ^{ω_a} with the symbol P(ω_a+η_a), a Laurent polynomial in the z_a on {∏z_a = c}, c = e^{−i(Σ±ω_a+σ)}. The ξ^ω have all frequencies, so one needs a *global* algebraic statement.
 c = 1: (O) says that P vanishes to order K at z = (1,…,1); this is the only zero needed, P ∈ 𝔪^K (𝔪^K is 𝔪-primary), and z_1−1 = (z_2⋯z_r)^{−1}−1 ∈ (z_2−1,…,z_r−1) reduces the largest exponent to ≤ ⌈K/2⌉. ✓
 c ≠ 1: the text says "1 ∈ 𝔪, so P ∈ 𝔪^q for all q" and then uses ∏z_a = 1, which is false here. The conclusion does not follow: P = 1 satisfies everything that is used, but 1 is not in the ideal I_K generated by the ∏(z_a−1)^{k_a} with Σk_a = K, k_a ≤ ⌈K/2⌉ (K ≥ 2), since all these vanish at e_a = (1,…,c,…,1). Without the bound Step 3 breaks down: for κ = 1, r = 4, m ≥ 3 one has 2m−2 > M, and the best available bound of Σe^{iσj}(∇^{2m−2}y_1)y_2y_3y_4 is C‖∇^My_1‖_2‖y‖_6³, which is not ≤ CN_m (for waves of amplitude ε and length 1/ε it is ε^{m+3}, N_m = ε^{2m+1}).
 **Fix (Lemma 3).** Let c ≠ 1, R = ℂ[z_1^{±1},…,z_r^{±1}]/(∏z_a−c). If P ∈ R vanishes to order ≥ ⌊K/2⌋ at the r points e_a, then P ∈ I_K.
 *Proof.* It is enough to show this in the local ring at every point z⁰. At least one coordinate of z⁰ is ≠ 1. If two are, z_a⁰, z_b⁰ ≠ 1, the generator (z_a−1)^{⌈K/2⌉}(z_b−1)^{⌊K/2⌋} is a unit. If only one is, then z⁰ = e_a, z_a−1 is a unit, and I_K contains locally all ∏_{b≠a}(z_b−1)^{k_b} with Σk_b = ⌊K/2⌋, that is the power ⌊K/2⌋ of the maximal ideal at e_a (it is generated by the z_b−1, b ≠ a, because z_a = c∏_{b≠a}z_b^{−1}). ∎
 *The hypothesis holds:* at e_a the frequencies are ω_b for b ≠ a and one frequency φ_a that is determined by the resonance relation. So φ_a is an alternating sum of an odd number of points of Ω with one + more (circle), resp. an element of {0,π} (line). Hence **φ_a ∈ Ω, again because Ω is a coset of a group**, the point e_a is a resonant tuple of critical frequencies, and (O) gives order ≥ K there. ∎
 For N = 1 on the circle there are no non-resonant tuples, so Theorem A for one critical point does not need this fix. For N ≥ 2 and for Theorem B it is needed.

**2.7 Result of Step 2.** For all finitely supported x with ‖x‖_∞ ≤ δ
 (R) H_m(x) = Σ_jh̃_j(x), h̃_j = c_0|(b(S)^Mx)_j|²+Σ_ic_ie^{iσ_ij}∏_{a≤r_i}(∇^{k_a}y_a)(j+s_a)+g_j(x), c_0 = 2^{−m} resp. ½,
 finitely many i, 3 ≤ r_i ≤ 2m+1, Σk_a = w−κr_i, k_a ≤ ⌈(w−κr_i)/2⌉, |g_j(x)| ≤ CΣ_{|i|≤R_0}|x_{j+i}|^{2m+2}; h̃_j depends only on x_i with |i−j| ≤ R_0.
 The g_j are the Taylor remainders of the original local terms (analytic for ‖x‖_∞ < δ_0), so the sum of all degrees ≥ 2m+2 is ≤ C‖x‖_{2m+2}^{2m+2}. ✓ The polynomials g_ω exist by Bézout, since the (b/(z−e^{iω}))^M, ω ∈ Ω, have no common zero; ∇^Mξ^ω_j = e^{−iω(j+M)}(g_ω(S)b(S)^Mx)_j and b(S)^M(e^{iωj}ξ^ω) = (b/(z−e^{iω}))^M(S)(S−e^{iω})^M(e^{iωj}ξ^ω) give the comparability with N_m. ✓

*Credit:* for the circle and N = 1 the statement of 2.7 (order ≥ 2(m+1)−2k in degree 2k with exponents ≤ m) is Lemma 5 of Yan 2018 (used with his Lemma 4), proved there by a formula of Hall–Littlewood type; the audited file must cite this. The proof by test sequences is new and needs no formula.
*Checks:* `check2_…` (each degree separately, ε = 0.2, 0.1, 0.05): local exponents tend to w−1 for N = 1, 2, 3, m ≤ 4 and for (4−y²)^{2,4,6}, all r. `check3_symbol_orders.py` (exact symbols, nilpotent amplitudes, 120 digits): at **every** resonant tuple the order is ≥ w−κr (line m = 1, 2, 3; circle N = 1, 2, 3, m = 2, 3; for example (4−y²)⁴, r = 4: orders 4, 6, 8, 6, 4 at 0000, 000π, 00ππ, 0πππ, ππππ). For Ω = {0,π/2} and {0,2π/3}, m = 3, the order in degree 6 is 0 instead of 2: the polygon condition is necessary.

## 3. Step 3 (inequalities (2) and (3)) — correct

*(2).* `lem:gn` holds with 2m+2 instead of 6 and M instead of m: its proof uses only N_i² ≤ CN_{i−1}N_{i+1}, that is 1/p_{i−1}+1/p_{i+1} = 2/p_i and p_i > 2 for i < M. As 1/(2m+2) = κ/w and ½ = (M+κ)/w, 1/p_i = (i+κ)/w. For a term of (R): Σ_a1/p_{k_a} = (w−κr+κr)/w = 1, k_a ≤ M, so Hölder is exact, and each factor is ≤ CN_m^{1/p_{k_a}}. So the sum of the **absolute values** of the terms is ≤ CN_m. ✓

*(3), the norms.* B = N_{m−1}(x), D = ‖b(S)^Mx‖_2², M' = M−κ = κ(m−1). (S−e^{iω})^{M'}(b/(z−e^{iω}))^M is divisible by b^{M'}, so ‖∇^{M'}ξ‖_2 ≤ CB^{1/2} (this has to be said, since ξ is defined with M).
 (a) ‖∇^iξ‖_{p'_i} ≤ CB^{1/p'_i}, 1/p'_i = (i+κ)/(2κm), 0 ≤ i ≤ M'. ✓ (interpolation between κ/(2κm) and (M'+κ)/(2κm) = ½)
 (b) i < M': s = (2κm−1)/(i+κ) > 2 because i+κ ≤ κm−1; |g_n|^s ≤ Σ||g_{j+1}|^s−|g_j|^s| ≤ sΣmax(|g_j|,|g_{j+1}|)^{s−1}|∇g_j|; Hölder with (s−1)/p'_i+1/p'_{i+1} = (s(i+κ)+1)/(2κm) = 1 gives ‖∇^iξ‖_∞^s ≤ CB. ✓
 (c) κ = 2: ‖∇^{M'+1}ξ‖_2² ≤ ‖∇^{M'}ξ‖_2‖∇^{M'+2}ξ‖_2 ≤ CB^{1/2}D^{1/2}; ‖∇^{M'}ξ‖_∞² ≤ 2‖∇^{M'}ξ‖_2‖∇^{M'+1}ξ‖_2 ≤ CB^{3/4}D^{1/4}. ✓

*(3), every admissible (k_a).* k_a ≤ ⌈(w−κr)/2⌉ gives k_a ≤ m+1−r/2 ≤ m−1 = M' for κ = 1 (r ≥ 4 even), and k_a ≤ 2m+2−r for κ = 2, that is ≤ M'+1 for r = 3 and ≤ M' for r ≥ 4. Σ_a(k_a+κ)/(2κm) = w/(2κm) = 1+1/m.

| case | choice of q_a | bound |
|---|---|---|
| no k_a = M' (and none M'+1) | any 1/q_a ≤ 1/p'_{k_a}, Σ1/q_a = 1 | CB^σ (s = 0) |
| exactly one k_a = M', the others smaller | q = 2 there; for the others Σ1/p' = ½+1/m ≥ ½ | CB^σ |
| two k_a = M', no M'+1, r ≥ 4 | then the other k are 0 and r = 4; 2, 2, ∞, ∞ | CB·‖ξ‖_∞² = CB^σ |
| κ = 2, r = 3, (M'+1,M'+1,0) | 2, 2, ∞ | C(B^{1/4}D^{1/4})²B^{2/(4m−1)}, s = ½ |
| κ = 2, r = 3, (M'+1,k_2,k_3), k_2+k_3 = 2m−1 | 2 there; Σ_{2,3}1/p' = ½+3/(4m); if one of them is M', the other is 1: take 2 and ∞ | s = ¼ |
| κ = 2, r = 3, two or three k_a = M' (sum 4m−2: (M',M',2), or m = 2, (2,2,2)) | 2, 2, ∞; ∇²ξ in ℓ^∞ by (b) if m ≥ 3, by (c) if m = 2 | s = 0, resp. ⅛ |

Between p' and ∞ use ‖g‖_q ≤ ‖g‖_{p'}^{p'/q}‖g‖_∞^{1−p'/q}. Each bound is CB^τD^s, 0 ≤ s ≤ ½. All norms used are homogeneous under ξ ↦ ε^κξ(ε·) with B ~ ε^{2κm−1}, D ~ ε^{w−1} (for (c): ε^{2m+1/2} and ε^{2m}), and Σ1/q_a = 1, so τ(2κm−1)+s(w−1) = κr+(w−κr)−1 = w−1. Hence τ/(1−s) = σ = (w−1)/(2κm−1), and B^τD^s ≤ ηD+C_ηB^σ. ✓ Tail: ‖x‖_{2m+2}^{2m+2} ≤ ‖x‖_∞²‖x‖_{2m}^{2m} ≤ CB^{1+2κ/(2κm−1)} = CB^σ (i = 0 < M' because m ≥ 2). ✓ The quadratic part is exactly 2^{−m}D, resp. ½D. So D ≤ CH_m+CB^σ and N_m ≤ CH_m+CB^σ. ✓ (The text omits the case (M',M',2) and the triple (2,2,2); both are harmless.)

## 4. Step 4 (short supports) — correct

Let supp x lie in an interval with L sites. The induction hypothesis H_{m−1} ≥ cN_{m−1} = cB (with δ_m ≤ δ_{m−1}) and (1) give H_m ≥ cB^{m/(m−1)}‖x‖_2^{−2/(m−1)}. Since σ−m/(m−1) = −(2κ−1)/((2κm−1)(m−1)) and B ≥ ‖x‖_{2m}^{2m} ≥ L^{1−m}‖x‖_2^{2m},
 B^σ/H_m ≤ C L^{(2κ−1)/(2κm−1)}·‖x‖_2^{2/(m−1)−2m(2κ−1)/((2κm−1)(m−1))} = C(L^{2κ−1}‖x‖_2²)^{1/(2κm−1)},
 because (2κm−1)−m(2κ−1) = m−1. With (3) this is (4). ✓ 
*Base cases.* m−1 = 1: on the circle `prop:two` for all m_k = 1; its 𝒟(α) = Σ_k(‖∂β_k‖_2²+‖β_k‖_4⁴)+‖v‖_2² is comparable to ‖b(S)α‖_2²+‖α‖_4⁴ = N_1 (Plancherel; ‖v‖_4⁴ ≤ ‖v‖_∞²‖v‖_2²). On the line Theorem 2 of the sheet for A = (4−y²)², b = (z²−1)² = b_0^{κ·1}: exactly N_1. ✓ The induction cannot start at m = 0: for m = 1 there is no inequality (1), and 2κ/(2κm−1) > 1 in Step 6.

## 5. Step 5 (localization) — correct; three details have to be added

Let R_0 be the range in (R) and of the filters b(S)^M, (g_ω(b/(z−e^{iω}))^M)(S), and D_j = Σ_ω(|∇^Mξ^ω_j|²+|ξ^ω_j|^{2m+2})+|(b(S)^Mx)_j|²+|x_j|^{2m+2}; ΣD_j ≤ CN_m(x).

**5.1 Partition.** F(ℓ) = ℓ^{2κ−1}∫_a^{a+ℓ}X² is continuous, F(0) = 0, strictly increasing where F > 0, and F → ∞ if X ≢ 0 on (a,∞), *however small the remaining mass is*: the last interval simply extends beyond supp x. ℓ_ν ≥ K because X ≤ 1; so there are finitely many intervals. All of them, also the last one, satisfy ℓ_ν^{2κ−1}∫_{I_ν}X² = K^{2κ}. ✓ (The end points need not be integers; only the cuts matter.)

**5.2 First detail: blocks.** s = C_0λ/K ≥ C_0, C_0 = 100R_0, gives ⌊K/(4C_0)⌋ blocks in 𝒲. Omit the first and the last one, and let 𝒥* be the union of 𝒥 and its two neighbours, so 𝒥* ⊂ 𝒲. By the pigeonhole principle some 𝒥 has Σ_{𝒥*}D ≤ (C/K)Σ_𝒲D and ∫_{𝒥*}X² ≤ (C/K)∫_𝒲X² (the two ratios have the mean ≤ 3/#). *The smallness is needed on 𝒥*, not only on 𝒥.* In 𝒥 let χ_ν fall from 1 to 0 in the first third and χ_{ν+1} rise from 0 to 1 in the last third, |∇^iχ| ≤ C_is^{−i}. The gap is > 2R_0, so Σ_νH_m(x^ν) = H_m(χx), Σ_νN_m(x^ν) = N_m(χx), χ = Σχ_ν. The two cuts of one interval are in intervals 𝒲 of length ≤ ℓ_ν/4 at its two ends, so all 𝒲 are disjoint, and supp x^ν has length ≤ 3ℓ_ν/2.

**5.3 Second detail: which local terms.** H_m(x)−H_m(χx) must be written with the densities h̃_j of (R), not with the original densities h_j: these are not bounded by D_j (for example the quadratic part W_0|α_n|²+2Re ΣW_{−j}ᾱ_nα_{n+j}), only their sums are. With (R): h̃_j(x) = h̃_j(χx) unless dist(j,∪𝒥) ≤ R_0. **Claim:** for y ∈ {x,χx}
 (L) Σ_{dist(j,𝒥)≤R_0}(|h̃_j(y)|+|(b(S)^My)_j|²+|y_j|^{2m+2}) ≤ C[Σ_{𝒥*}D+s^{−2M}Σ_{𝒥*}|x_j|²].
 *Proof.* Let η be a cut-off, η = 1 at distance ≤ 4R_0 from 𝒥, η = 0 at distance ≤ 4R_0 from the complement of 𝒥*, |∇^iη| ≤ Cs^{−i}. The terms in (L) are those of ηy = ζx, ζ ∈ {η,ηχ}. By the proof of (2) (absolute values inside the sum) the left side is ≤ CN_m(ζx). For a polynomial 𝒫 the Newton formula ζ_{j+k} = Σ_i binom(k,i)∇^iζ_j gives 𝒫(S)(ζx) = Σ_i(∇^iζ)·𝒫_i(S)x, 𝒫_i(z) = z^i𝒫^{(i)}(z)/i!. For 𝒫 = b^M, 𝒫_i is divisible by b^{M−i} for i ≤ M, and |∇^iζ| ≤ Cs^{−M} for i ≥ M. So ‖b(S)^M(ζx)‖_2 ≤ CΣ_{i≤M}s^{−i}‖b(S)^{M−i}x‖_{ℓ²(𝒥')} ≤ CΣ_ωΣ_{i≤M}s^{−i}‖∇^{M−i}ξ^ω‖_{ℓ²(𝒥'')}, 𝒥'' ⊂ 𝒥* an interval of ≥ s sites. Now use
 **Lemma 4.** On an interval with s ≥ 2M sites s^{−i}‖∇^{M−i}ξ‖_2 ≤ C(‖∇^Mξ‖_2+s^{−M}‖ξ‖_2), 0 ≤ i ≤ M. *Proof.* Let π be the polynomial of degree < M with the same ∇^kπ, k < M, at the left end. ξ−π is an M-fold sum of ∇^Mξ, so ‖∇^k(ξ−π)‖_2 ≤ s^{M−k}‖∇^Mξ‖_2; ‖∇^kπ‖_2 ≤ Cs^{−k}‖π‖_2 for polynomials of degree < M, uniformly in s ≥ 2M; ‖π‖_2 ≤ ‖ξ‖_2+s^M‖∇^Mξ‖_2. ∎
 Finally ‖ξ^ω‖_{ℓ²(𝒥'')} ≤ C‖x‖_{ℓ²(𝒥*)}. ∎

**5.4 Third detail: summation.** Let I' be the shorter neighbour, |I'| = λ. ∫_𝒲X² ≤ ∫_{long}X² = K^{2κ}ℓ_{long}^{1−2κ} ≤ K^{2κ}λ^{1−2κ}, so
 s^{−2M}∫_{𝒥*}X² ≤ C(K/λ)^{2κm}·K^{−1}·K^{2κ}λ^{1−2κ} = (C/K)·K^wλ^{1−w}, and by Jensen ∫_{I'}X^{2m+2} ≥ λ(λ^{−1}∫_{I'}X²)^{m+1} = λ(K^{2κ}λ^{−2κ})^{m+1} = K^wλ^{1−w}. ✓
 So the last term of (L) is ≤ (C/K)∫_{I'}X^{2m+2}. This is the point of the proof: the error is paid by the *short* neighbour, although the cut is in the long one. Every interval is I' for at most two cuts. Summation over all cuts gives (5) with C independent of K ≥ K_0. ✓ This uses that the neighbour I' satisfies the *equality* in 5.1, and this is so for all intervals, also for the last one.

‖x^ν‖_2² ≤ 3K^{2κ}ℓ_ν^{1−2κ} ✓ (x^ν reaches into a neighbour only if that one is longer, and then its mass is ≤ K^{2κ}ℓ_ν^{1−2κ}). ‖x^ν‖_∞ ≤ δ. So (4) applies to x^ν with L^{2κ−1}‖x^ν‖_2² ≤ CK^{2κ}. ✓

## 6. Step 6 — correct

H_m(x) ≥ Σ_νH_m(x^ν)−(C/K)N_m(x) ≥ c(1+CK^{2κ/(2κm−1)})^{−1}(1−C/K)N_m(x)−(C/K)N_m(x). The constants come from (4) and (5) and do not depend on K. 2κ/(2κm−1) = 2/(2m−1) ≤ 2/3, resp. 4/(4m−1) ≤ 4/7, so a fixed large K = K(m,N) works. ✓ The upper bound is (2) with the tail. So the Proposition holds for m, with δ_m = min(δ_{m−1},δ_0(m)). ∎

## 7. Passage to α and J, Corollary

**Theorem A.** (⇒) ∫W_m log w > −∞ implies w > 0 a.e., so α_n → 0 (Rakhmanov). Let |α_n| ≤ δ for n ≥ n_0, α^{(L)} = α·1_{[n_0,L)}. `lem:trunc` (stated there for every trigonometric polynomial W ≥ 0) gives sup_LH_m(α^{(L)}) < ∞, the Proposition sup_LN_m(α^{(L)}) < ∞. The entries of b(S)^mα^{(L)} and b(S)^mα with index in [n_0,L−Nm) agree, so b(S)^mα ∈ ℓ², α ∈ ℓ^{2m+2}. (⇐) α ∈ ℓ^{2m+2} gives α_n → 0; N_m(α^{(L)}) ≤ ‖b(S)^mα‖_2²+‖α‖_{2m+2}^{2m+2}+C, since at most 2Nm entries of b(S)^mα^{(L)} differ and they are bounded by 2^m. So H_m(α^{(L)}) is bounded, and `lem:trunc` gives the integral. ✓ (So N_m of the truncations is bounded; this was asked.)

**Theorem B.** A and A_k = (4−y²)^{2k} have the same zeros in [−2,2] with the same multiplicities, so Λ_A(J) < ∞ ⟺ Λ_{A_k}(J) < ∞ for J ∈ 𝒥 (`lem:HA`(c) in both directions). (⇒) `lem:HA`(d) (Denisov) gives dj → 0, `lem:HA`(b) sup_nH_{A_k}(x^{(n)}) < ∞, the Proposition with m = k gives dj ∈ ℓ^{2k+2}, (S²−1)^{2k}dj ∈ ℓ². (⇐) As for Theorem A with `lem:HA`(b). (r2) for A: b_A = (z²−1)^{2k}b_* with b_* ≠ 0 on the unit circle. 1/b_* has an absolutely convergent Fourier series, so for the *bounded* sequence y = (S²−1)^{2k}dj: b_*(S)y ∈ ℓ² ⟺ y ∈ ℓ². ✓ (Not in the text; needed for general A.) (S²−1)^{2k} is the 2k-th difference of p_n and of q_n separately. ✓

**Corollary.** W_A = 4^{m−1}sin^{2m}Nθ = 4^{m−1}2^{−m}(1−cos 2Nθ)^m, so it is Theorem A with 2N for N, θ_0 = 0. ✓ **Fix:** for even m the polynomial (4−x²)^{m−1}U_N^{2m} is negative outside [−2,2] and has zeros of odd multiplicity at ±2; then no A ≥ 0 on ℝ (the class of the sheet) has these zeros, and H_A, `lem:HA` are not available. The statement stays true if for J(α), whose spectrum is in [−2,2], Λ_A(J(α)) is defined by the integral alone (X = ∅); the substitution y = 2cos θ (`eq:Lw` of paper II) uses A only on [−2,2]. This convention must be stated. For N = 1 there are no interior zeros.

## 8. Theorem C — correct; the sketch completed

A_k = (y(4−y²))^{2k} = |b|², b = (z²+1)^k(z²−1)^{2k}. Let p = 1, q_n = η_1(−1)^n+η_2cos κ'n.

**8.1 Exact quartic part (this replaces the perturbation theory).** Since p = 1, the mean per site of H_A is the mean of ⟨(Φ(J)−Φ(J_0))e_n,e_n⟩, a polynomial Ση_1^iη_2^je_{ij}(κ'). For k = 2 (deg Φ = 14) exact rational arithmetic (`check5_theoremC_exact.py`) gives with u = e² = 4sin²(κ'/2), if no product of at most 4 of the characters −1, e^{±iκ'} is accidentally 1 (true for 0 < κ' < π/3):
 e_{02} = 4u⁴−2u⁵+¼u⁶ = 4u⁴(1−u/4)², e_{20} = e_{11} = e_{30} = e_{21} = e_{12} = e_{03} = e_{40} = e_{31} = e_{13} = 0,
 e_{22} = 64u−64u²+6u³+(15/2)u⁴−(3/2)u⁵, e_{04} = 273u²−792u³+(16023/16)u⁴−… .
 So all claims of the text on e_2, e_4 are true: one gap for (−1)^n alone (e_{40} = 0), O(κ'⁴) for the drift alone, mixed term 64κ'²(1+O(κ')). The heuristic value is A(e)/(4e²) = ¼u(4−u)⁴ = 64u−64u²+24u³−…; the difference is −18u³+… (the first-order gaps at ±2cos(κ'/2) are changed by the wave, A = O(κ'⁸), A' = O(κ'⁶) there). ✓ Gap: coupling of the degenerate pair φ, φ+π+κ' ≡ −φ through the two intermediate states of energy e at E = −e: 2·η_1(η_2/2)/(−2e), half-width g = η_1η_2/(2e); a gap contributes (1/π)∫γA√(4−y²)dy = A(e)g²/2. ✓

**8.2 k = 2.** The local density is analytic in q_n, …, q_{n+L}, so the terms of degree ≥ 5 are ≤ C|η|⁵ per site, uniformly in κ'. ✓ With η_1 = η_2 = η = κ'^{5/2} and small κ': mean ≥ η⁴(63u−Cu²)−Cη⁵ ≥ 32κ'²η⁴, because e_{02} ≥ 0, η⁵ = κ'^{5/2}η⁴.
 *Finite x.* Take κ' = 2π/P, P even, and x = this q on Λ sites, P | Λ, 0 elsewhere. The sum over full periods is exact, the ends cost O(η²): H_{A_2}(x) ≥ 32κ'²η⁴Λ−Cη². (For general κ' the oscillating sums would cost O(η²/κ').)

**8.3 k ≥ 2.** A_2 = A_k^{2/k} on ℝ, so H_{A_2} ≤ H_{A_k}^{2/k}H_0^{1−2/k} by Lemma 1, H_0 ≤ Cη²Λ, and H_{A_k}(x) ≥ cκ'^kη^{k+2}Λ if Λ ≥ Cκ'^{−2}η^{−2} = Cκ'^{−7}. On the other side N(x) := ‖b(S)x‖_2²+‖x‖_{2k+2}^{2k+2} ≤ C[Λ(κ'^{4k}η²+η^{2k+2})+η²]. Choose Λ ≈ κ'^{−4k}: N(x) ≤ Cη² → 0 and H_{A_k}(x) ≥ cκ'^{−k/2}η², so H/N ≥ cκ'^{−k/2} → ∞. ✓ (The text says only "a very long interval"; one needs N(x) → 0 as well for the next step.)

**8.4 J.** Choose x^{(i)} with N(x^{(i)}) ≤ 2^{−i}, H_{A_k}(x^{(i)}) ≥ 4^iN(x^{(i)}), ‖x^{(i)}‖_∞ → 0, and let dj consist of ⌈2^{−i}/N(x^{(i)})⌉ translates of x^{(i)} (by even numbers, distances > range of all local terms), i = 1, 2, …. Then dj → 0, so J−J_0 is compact and J ∈ 𝒥; ‖b(S)dj‖_2²+‖dj‖_{2k+2}^{2k+2} ≤ Σ2^{1−i}, so (r2) and dj ∈ ℓ^{2k+2}; H_{A_k} of the truncations between two translates is ≥ Σ_{i≤I}4^i2^{−i} → ∞, and `lem:HA`(b) gives Λ_{A_k}(J) = ∞. ∎ By `eq:compare` of paper I the same holds for every A ≥ 0 with exactly these zeros and multiplicities. "For N ≥ 3 the same mechanism works" is not proved and should be marked as a remark.

## 9. Remarks (a), (b), (c)

**(a)** is a heuristic; nothing is claimed that could be checked.

**(b)** *One edge.* The statement for k ≥ 3 is true, but the text has only a numerically found coefficient, and **this coefficient is wrong by the factor 3/2**. `check6_remark_b.py`: H^{(4)}/(4^{2k−6}η⁴κ'⁴) → 1.4996, 1.4995, 1.4993 (κ' = 0.0125) for k = 3, 4, 5; so the mean per site n is (3/2)·4^{2k−6}η⁴κ'⁴. Explanation: near −2 the effective potential is δ(1−cos 2κ'j), δ = κ'²η²/32 (checked: the edge of the periodic matrix is −2−δ(1+O(κ'²))); its mean gives ¼A(−2)δ² = 4^{2k−6}η⁴κ'⁴, its second harmonic opens a gap of half-width δ/2 and adds ½A(−2)(δ/2)², half as much.
 **Proposition (b).** *Let A ≥ 0 have at 2 a zero of multiplicity 2k ≥ 6 and A(−2) ≠ 0. There is J ∈ 𝒥 with (r2), dj ∈ ℓ^{2k+2}, Λ_A(J) = ∞.*
 *Proof.* x_j = ηcos κ'j for 0 ≤ j < 2Λ, 0 elsewhere. For u_n = (−1)^nv_n supported inside: −⟨J_xu,u⟩−2‖u‖² = ΣU_nv_n²−Σp_n(v_n−v_{n−1})², U_n = p_n+p_{n+1}−q_n−2 = −ηθcos κ'(2n+1), θ = 1−cos κ'. Take v = g(1+τU), τ = 1/(4κ'²) (so |τU| ≤ η/8), g a tent function on ℓ = C_1/(ηκ') sites. Then:
 - 2τU²−(τ∇U)² has the mean τη²θ²(1−2τsin²κ') ≥ δ := η²θ²/(8κ'²) ≈ η²κ'²/32, and an oscillating part with a primitive O(η²κ');
 - U has a primitive O(ηκ'); |U|(τU)² and |p_n−1|(τ∇U)² are O(η³κ'²); the mixed terms are ≤ Cηκ'|g||∇g|+C|∇g|².
 So −⟨J_xu,u⟩−2‖u‖² ≥ (δ−Cηκ'/ℓ−C/ℓ²−Cη³κ'²)Σg² ≥ (δ/3)‖u‖² for C_1 large, η small. There are ≥ cΛηκ' such u with disjoint, not neighbouring supports, so by min–max J_x has ≥ cΛηκ' eigenvalues ≤ −2−δ/3. By Lemma 1 H_A(x) ≥ cΛηκ'·(δ/3)^{3/2} ≥ cΛη⁴κ'⁴. On the other side N(x) = ‖b(S)x‖_2²+‖x‖_{2k+2}^{2k+2} ≤ C[Λ(η²κ'^{4k}+η^{2k+2})+η²], as (z−1)^{2k} divides b. With η = κ'², Λ ≈ κ'^{−11}: H_A(x) ≥ cκ', N(x) ≤ C(κ'^{4k−7}+κ'⁴) ≤ Cκ'⁴ (k ≥ 3). So N(x) → 0, H_A/N ≥ cκ'^{−3} → ∞, and J is built as in 8.4. ∎ (In general η = κ'^s with 2/(k−1) < s < 2k−2; empty for k = 2.)
 For k = 2 "the condition should be right" is a conjecture supported by scaling only; mark it so. (Then both edges contribute to order η⁴κ'⁴: 8.62η⁴κ'⁴.)

**(c)** *Circle, equal multiplicities m ≥ 3: Lukic's condition is right iff Ω is a regular polygon.* Correct. Lukic's condition for equal multiplicities is equivalent to ∏(S−e^{−iθ_k})^mα ∈ ℓ², α ∈ ℓ^{2m+2} (partial fractions).
 *If:* Theorem A (one point: N = 1; two opposite points: N = 2). ✓
 *Only if, the combinatorial step.* If 2ω_1−ω_2 ∈ Ω for all ω_1, ω_2 ∈ Ω, then Ω is invariant under ω ↦ 2ω_1−(2ω_2−ω) = ω+2(ω_1−ω_2). Let G be the group generated by Ω−Ω. 2G preserves the finite set Ω, so 2G and G are finite, G is cyclic, and Ω ⊂ ω_1+G is a union of cosets of 2G, which has index 1 or 2 in G. If Ω were only one of two cosets, Ω−Ω would generate 2G ≠ G. So Ω = ω_1+G. ✓ (The text has only "so it is a coset".) Hence a non-polygon has ω_1, ω_2 with ω_* = 2ω_1−ω_2 ∉ Ω; then D = ω_1−ω_2 satisfies D ≢ 0 and 2D ≢ 0 (otherwise ω_* = ω_1 or ω_2).
 *The analytic step.* θ = ω_*+ελ, |λ| ≤ 1: u_n = ε(φ_1e^{i(D+ελ)n}+φ_2e^{i(2D+ελ)n}), φ_i = φ_i(εn). The frequencies of degree 1 are D, 2D, those of degree 2 are 0, ±D, those of degree 3 are D, 2D, 0, 3D. A change of variables I+F_n, F_n = O(ε), F_n = 0 for |n| ≥ C/ε, removes all non-resonant terms up to degree 3 (finitely many divisors, all bounded below): (I+F_{n+1})^{−1}(I+[[0,u_n],[ū_n,0]])(I+F_n) = I+ε²·(diagonal, slow)+ε³[[0,β(εn)e^{iελn}],[c.c.,0]]+O(ε⁴), β = cφ_1²φ̄_2, c = [(e^{iD}−1)(e^{−iD}−1)]^{−1} = |1−e^{iD}|^{−2}. The product over O(1/ε) sites gives 𝔟 = ε²∫βe^{iλt}dt+O(ε³). So no other term can cancel it: the linear part is O(ε^∞), all other cubic frequencies are non-resonant, degree ≥ 5 contributes O(ε³). *One exception:* if 3D ≡ 0 (two vertices of an equilateral triangle) the triple (2,1,2) also has the frequency ω_*, with the same coefficient: β = c(φ_1²φ̄_2+φ_2²φ̄_1). For φ_1, φ_2 ≥ 0, φ_1φ_2 ≢ 0 it does not cancel. (Missing in the text.) W(ω_*) > 0, so H ≥ cε·ε⁴ = cε⁵, while N_m = O(ε^{2m+1}), 2m+1 ≥ 7. A union of ⌈ε_i^{−5}⌉ translates, ε_i = 2^{−i}, gives α → 0 with Lukic's condition and ∫W log w = −∞. ✓ Two points not opposite, two points at distance 2π/3, 0 and π/2 (Yan) are all covered; checked in `check2`, `check3` for {0,π/2}, {0,2π/3}, m = 3.

## 10. Literature: what is known, what arXiv:2605.06722 proves

**10.1 arXiv:2605.06722** (one author, one version, 7 May 2026, unrefereed). *Claim* (Theorem 1.1): for W = (1−cos θ)^m, every m ≥ 1: ∫W log w > −∞ ⟹ Δ^mα ∈ ℓ², α ∈ ℓ^{2m+2}; with Yan's theorem the equivalence (Corollary 1.2). Nothing on several critical points, nothing on Jacobi matrices. **The proof is not valid; there is a fatal gap in the only analytic step.** (I read the source of the paper.)
 1. *Theorem 6.4* gives the critical part of degree 2k only the order m+1−k at the diagonal point. The true order is 2(m+1−k) (Yan's Lemma 5; 2.7 above). Its proof rests on Proposition 6.2 ("structural consequence of Yan's recursion"), which is stated with a reference and without proof.
 2. ***Proposition 8.4 is false.*** It says: a monomial M_n of degree 2k, 2 ≤ k ≤ m, with m+1−k differences satisfies |Σ_{n≤N}M_n| ≤ ε Σ|Δ^mα_n|²+ε Σ|α_n|^{2m+2}+C_{ε,m}, C_{ε,m} independent of N. In the proof Hölder's inequality is used on {0,…,N} with Σ1/p = (m+1+k)/(2m+2) < 1 "with an additional harmless constant factor"; this factor is N^{(m+1−k)/(2m+2)}. Counterexample: α_n = ae^{ian} (0 < a < 1), M_n = (Δ^{m+1−k}α)_nᾱ_n|α_n|^{2k−2}: M_n does not depend on n, |Σ_{n≤N}M_n| ≈ a^{m+1+k}N, Σ|Δ^mα_n|²+Σ|α_n|^{2m+2} ≈ 2a^{2m+2}N; as m+1+k < 2m+2, the inequality fails already for ε = 1 if a is small and N → ∞ (for every 2 ≤ k ≤ m, so also for k ≥ 3, where no part of the quartic block is involved). Theorem 8.5, Theorem 8.6 (coercivity) and Theorem 9.1 depend on it.
 3. With the true order 2(m+1−k) the exponents add up to exactly 1. Then the terms are scale-critical: they are ≤ C·N_m, but not ≤ ε·N_m+C_ε. So *no absorption argument of this kind can work*; one needs positivity. This is what the induction of the audited file supplies.
 4. (8.9), "𝒫_m^{(N)}(α) ≥ −C_m", is deduced from 𝒫_m = 𝐖ᵀM𝐖, M ≥ 0, where 𝐖 contains monomials in X_1, X_2, Y_1. This is positivity of the symbol as a polynomial. The coefficient map sends the square of a linear form in X_1, X_2, Y_1 to a sum of products of differences of α, α, ᾱ, ᾱ, not to a square, so nothing follows for Σ_n.
 The earlier preprint arXiv:2604.23032 (same author, m = 1, 2, 3) states the needed estimate for m = 3 (its Proposition "Quartic and sextic corrections") with "discrete interpolation and Cauchy–Schwarz, exactly as in the lower-order cases" and no computation. arXiv:2601.12332 (same author, all critical points) was withdrawn ("The proofs of Theorem 3.9 and Lemma 4.1 are incorrect").
 **Consequence: for one critical point and m ≥ 3 the implication "⇒" has no valid proof in the literature that I could find** (searches on 29 December 2026, arXiv listings and web). It is new here, if the audited proof stands, and it does.

**10.2 Known results that contain parts of the claims.**
 - One critical point: m = 1 Simon (OPUC 1, Section 2.8); m = 2 Simon–Zlatoš 2005; all m if α ∈ ℓ⁴ Golinskii–Zlatoš 2007, Theorem 1.4; all m if (S−1)α ∈ ℓ² Lukic 2016, Theorem 1.1; "⇐" for all m Yan 2018, Theorem 4.
 - Regular polygon: N = 2, m = 1 Simon–Zlatoš 2005; all N, m if α ∈ ℓ⁴ Golinskii–Zlatoš (m = 1 also Breuer–Simon–Zeitouni 2018, Theorem 7.1); N = 2, m = 2 if α ∈ ℓ⁶, (S−1)α ∈ ℓ³ Du 2023, Theorem 4.52; m ≤ 2 this project (Theorem 12). New: m ≥ 3, N ≥ 2, both directions.
 - Jacobi: k = 1 Kupin 2004; "⇐" for p, q with first differences in ℓ² Kupin 2005, Theorem 3, Corollary 4; the equivalence for such J: Theorem 5 of the sheet. New: Theorem B for k ≥ 2.
 - Lukic's condition fails for 0, π/2 with 3, 3: Yan 2026 (unrefereed).

**10.3 Credits missing in the audited file.**
 (i) Yan 2018, Lemmas 4 and 5: Step 2 and the upper bound (2) for N = 1 are his. (ii) Lukic 2016: the use of test sequences in sum rules (Step 2). (iii) Simon, Simon–Zlatoš, Golinskii–Zlatoš by name ("known: m ≤ 2" is not enough). (iv) Kupin 2005, Section 6.2, *asks* for the necessary and sufficient conditions for (4−x²)^{m−1/2} and writes that the answer "presently appears to be out of reach"; Theorem B answers this for odd m, and this should be said. (v) Nazarov–Peherstorfer–Volberg–Yuditskii for the sum rule and the semicontinuity behind `lem:HA`, Denisov and Rakhmanov for dj → 0, α → 0; Denisov–Kupin for the criterion on the circle; Breuer–Simon–Zeitouni, Theorem 2.5, for the interpolation inequality. (vi) Du 2023 (above). (vii) The Proposition is the lattice form of a coercivity statement for the higher energies of the defocusing cubic Schrödinger and of the Korteweg–de Vries equation; Hölder's inequality for the moments of the measure k²log|a|dk is used in that context by Laurens (arXiv:2206.09050, Section 7), and two-sided estimates of another kind are in Koch–Tataru 2018 and Molnar 2016. I did not find the scale-invariant inequality of the Proposition there, but this should be searched before publication.

## 11. Numerical checks (programs and outputs in `code_audit_A/`)

| program | what | result |
|---|---|---|
| `check1_positive_measure.py` | Lemma 1, one measure for all weights, H_0, direction of (1) | both sides agree to ≥ 38 digits on the line (6 weights, 3 matrices, up to 3 eigenvalues outside), ≥ 13 digits on the circle; H_m/right side of (1) between 1.1 and 2.1 |
| `check2_orders_test_sequences.py` | Step 2, **each degree r separately**, complex φ_ω, all frequencies | local exponents of H^{(r)}(x^ε) at ε = 0.1 → 0.05: circle 4.8–5.0 (w−1 = 5), 6.6–7.0 (7), 8.95–8.97 (9); line 6.94–6.96 (7), 10.75–10.85 (11), 14.37–14.67 (15), increasing to w−1. For Ω = {0,π/2}, m = 3: r = 6 has the exponent 5.03 instead of 7 |
| `check3_symbol_orders.py` | order of the zero of the exact symbol at **every** resonant tuple, slopes at s = 10^{−6}, 10^{−7} | ≥ w−κr in all cases (line m = 1, 2, 3, r ≤ 7; circle N, m as in Section 2.7); fails only for non-polygons, r = 6 |
| `check4_coercivity.cpp` | minimization of H_m/N_m, quadruple precision, exact gradient, wave packets with drift and chirp, plateaus, several scales | see below |
| `check5_theoremC_exact.py` | e_{ij} of Theorem C, exact rational polynomials, k = 2, 3 | Section 8.1 |
| `check6_remark_b.py` | coefficient in Remark (b), edge shift at −2 | factor 3/2; δ = κ'²η²/32 confirmed |
| `check8_localization.cpp` | **Step 5, inequality (5) itself**: the partition, the choice of the blocks and the cuts of the proof, for random multi-scale x of length 60000, K = 32, …, 512 | (relative error)·K for K = 32 → 512: 3.3 → 1.4, 7.5 → 3.8 (circle, m = 2), 48 → 20, 120 → 80 (circle, m = 3), 142 → 46, 2219 → 359, 71 → 10 (line, m = 2). So the error is ≤ C/K as claimed, with a large C for large M (the lower constant that this proof gives is tiny) |
| `check7_hill_family.cpp` | H_m/N_m for u = c+a cos t (continuum limit at y = 2) | minimum 0.198, 0.070, 0.016, 0.004 for m = 1, 2, 3, 4 |

**Coercivity, circle.** N = 1: 0.2500 (m = 2) is the linear value 2^{−m}; for |α| ≤ 0.4 the minimum is a little below it for m = 3 (0.1210), m = 4 (0.0583), N = 2 (0.2025, 0.0912 for m = 2, 3), N = 3, m = 3 (0.0670). These are effects of the lattice at large amplitude: for |α| ≤ 0.1 the minima are 0.1247 (N = 1, m = 3), 0.2465 (N = 2, m = 2), 0.1222 (N = 2, m = 3), 0.1180 (N = 3, m = 3), so the deviation from 2^{−m} is of order |α|². So the values 0.250 and 0.125 of the text are right in the scaling limit.
**Coercivity, line. The value "0.10 for (4−x²)⁴" of the text is not the minimum.** Already the two-parameter family u = c+a cos t gives 0.070; free minimization gives 0.0127 (length 80; two independent seeds 0.01266, 0.01268). A plateau c > 0 moves the gap of the wave towards the edge, where A_m vanishes; this is the cheap direction. I tested whether complexity or scaling drives the quotient to 0: one, two, three copies of the best profile with perturbations, reoptimized, give 0.01266, 0.01166, 0.01134 (fits a+b/L with a ≈ 0.0107); stretching to amplitude 0.024 and 0.006 gives 0.0086 and 0.0090. So the infimum is positive but about 0.008–0.009 for m = 2; for m = 3 values 0.0023 occur. Nothing contradicts the Proposition. The minimizers have a small (−1)^j-component: both edges are used at once.

*Not reproducible in the text:* the numbers H^{(r)}(x^ε)/ε^{11} are given without the functions φ_ω.

## 12. Fixes, imprecisions, overclaims

**Fixes that are needed for the proofs**
 F1 (Step 2, needed for N ≥ 2 and for the line). Non-resonant tuples: the bound k_a ≤ ⌈(w−κr)/2⌉ does not follow from "1 ∈ 𝔪". Add Lemma 3 and the remark that the r points e_a are resonant tuples of points of Ω (Section 2.6).
 F2 (Step 1). Add the proof of the formula for H_A with the two-sided scattering data (Lemma 1), or use `lem:energy` of paper I.
 F3 (Step 2, line). Two resonance sets Σφ_a ∈ πℤ; the diagonal factor is cos φ for even j; use the site variable n (2.1, 2.4).
 F4 (Step 5). Compare the densities of (R), not the original local terms; blocks with their neighbours, small mass on 𝒥*; Lemma 4 (5.2, 5.3).
 F5 (Theorem B). For general A: b_*(S) is invertible on ℓ^∞ and ℓ² (Section 7).
 F6 (Corollary). For even m define Λ_A(J(α)) by the integral over [−2,2] only (Section 7).
 F7 (Theorem C). Choose the length Λ ≈ κ'^{−4k} and κ' = 2π/P, so that N(x) → 0 as well; otherwise translates cannot be summed. Quote the exact polynomials e_{ij} instead of second-order perturbation theory (8.1–8.3).

**Errors that do not affect the theorems**
 E1. Remark (b): the coefficient is (3/2)·4^{2k−6}, not 4^{2k−6}.
 E2. Numerical checks: 0.10 for (4−x²)⁴ is not the minimum (≤ 0.0087).
 E3. Step 3: the triples (M',M',2) and, for m = 2, (2,2,2) are not discussed (harmless).

**Overclaims / wording**
 O1. "'⇒' is claimed in arXiv:2605.06722": add that the proof there is not valid (10.1), otherwise the reader takes the case N = 1 for known.
 O2. "For N ≥ 3 the same mechanism works" (Theorem C) and "for k = 2 the condition should be right" (Remark (b)) are not proved: mark as remark and conjecture. Remark (b) for k ≥ 3 was not proved either; a proof is in Section 9.
 O3. "Kupin 2005, Section 6.2, had sufficient conditions only": the sufficient conditions are his Theorem 3 and Corollary 4; Section 6.2 poses the question that Theorem B answers.
 O4. Remark (c), "so it is a coset" and the triangle case need the two lines given in Section 9.
