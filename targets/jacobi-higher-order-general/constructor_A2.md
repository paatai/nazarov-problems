Curated by Paata Ivanisvili

# N149: exact conditions for all J when the zeros of A lie in (−2,2) and have multiplicity at most 4; Lukic's modified conjecture for multiplicities at most 2

Target `targets/jacobi-higher-order-general/`, constructor A, second result, 22 December 2026 (PT). It does not use `constructor_A.md`. Status: complete proof, not yet audited.

**Results.**
- *Theorem C (circle).* For critical points θ_1,…,θ_K with multiplicities m_k ∈ {1,2} and all complex Verblunsky coefficients, ∫∏(1−cos(θ−θ_k))^{m_k}log w dθ > −∞ if and only if α = Σβ^{(k)} with (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2}. This is Lukic's modified form of Simon's conjecture. (It is false in general if multiplicity 3 is allowed: Yan; Theorem 10 of the sheet.)
- *Theorems D, D′ (line).* For every polynomial A ≥ 0 with A(±2) ≠ 0 whose zeros in (−2,2) have multiplicity ≤ 4, at arbitrary points, and for all J ∈ 𝒥 (eigenvalues outside [−2,2] allowed): an exact condition for Λ_A(J) < ∞, with an explicit quadratic correction B. In local form: dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ², b_2(S)(dj−B(dj)) ∈ ℓ⁴, B of finite range. For one zero 2c, |c| < 1, of multiplicity 4 the condition is written out in Corollary 2; for c = 0 it is Theorem 8 of the sheet.

*Method.* On the circle the quartic part of the sum rule has a closed symbol (Lemma 1): a second mixed difference of the weight. So on slow waves at the critical points it equals D|z|⁴ (m = 1) and D(6|z|²|z'|²+((|z|²)')²) (m = 2), plus small terms: both are nonnegative. The sextic part is bounded below by test sequences (Lemma 4). The line is reduced to the circle by the Geronimus relations; the part of dj that is not of this form (it contains the effect of the eigenvalues) has frequencies near 0 and π, where A ≠ 0, and it decouples (Lemma 8).

---

## 1. Statements

*Circle.* Let θ_1,…,θ_K ∈ ℝ/2πℤ be distinct, m_k ∈ {1,2}, W(θ) = ∏_k(1−cos(θ−θ_k))^{m_k}. Let μ be a probability measure on the unit circle with infinite support, w the density of its absolutely continuous part with respect to dθ/2π, α = (α_n)_{n≥0} its Verblunsky coefficients, (Sα)_n = α_{n+1}.

> **Theorem C.** ∫W log w dθ/2π > −∞ if and only if α = Σ_{k=1}^Kβ^{(k)} with (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k.

*Line.* Let A ≥ 0 be a polynomial with A(±2) ≠ 0 whose zeros in [−2,2] are 2cos θ_k, 0 < θ_k < π, 1 ≤ k ≤ K (K ≥ 1), with the multiplicities 2m_k, m_k ∈ {1,2}. Put Ω = {±θ_1,…,±θ_K}, m_{±θ_k} = m_k. dj is the sequence x_{2n} = 2(p_n−1), x_{2n+1} = q_n of the sheet. For a family ξ = (ξ^{(ω)})_{ω∈Ω} of sequences with ξ^{(−ω)} the complex conjugate of ξ^{(ω)} put

(1.1) B(ξ)_j = ⅛(Σ_{ω∈Ω}cot(ω/2)ξ^{(ω)}_j)²+⅛(−1)^j(Σ_{ω∈Ω}tan(ω/2)ξ^{(ω)}_j)².

(The two sums are purely imaginary, so B(ξ) is real.)

> **Theorem D.** Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if there are such ξ^{(ω)}, ω ∈ Ω, with (S−e^{iω})^{m_ω}ξ^{(ω)} ∈ ℓ² and ξ^{(ω)} ∈ ℓ^{2m_ω+2}, and ρ ∈ ℓ², with
>
>  dj = Σ_{ω∈Ω}ξ^{(ω)}+B(ξ)+ρ.

*Local form.* For ω ∈ Ω let ℓ_ω be a polynomial with ℓ_ω(e^{iω'}) = 1 if ω' = ω and 0 for the other ω' ∈ Ω, and such that the coefficients of ℓ_{−ω} are conjugate to those of ℓ_ω. For real x let B(x) := B((ℓ_ω(S)x)_ω), a quadratic expression in x of finite range. Let b_A(z) = ∏_{ω∈Ω}(z−e^{iω})^{m_ω} and b_2(z) = ∏_{ω∈Ω, m_ω=2}(z−e^{iω})². ((r2) of the sheet is b_A(S)dj ∈ ℓ².)

> **Theorem D′.** Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if
>  dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ², b_2(S)(dj−B(dj)) ∈ ℓ⁴.

If all zeros have multiplicity 4, then b_2 = b_A and the third condition follows from the second. If all zeros are double, then b_2 = 1 and the conditions are equivalent to "(r2) and dj ∈ ℓ⁴" (Theorem 2 of the sheet in the case A(±2) ≠ 0).

**Corollary 1.** Let A ≥ 0, A(±2) ≠ 0, and let J = J(α) be as on the sheet (spectrum [−2,2], real α). If all zeros of A in (−2,2) have multiplicity ≤ 4, then the equivalence (Lukic's modified conjecture for J(α)) of the sheet is true for all such J.

**Corollary 2.** Let 2c, −1 < c < 1, be the only zero of A in [−2,2], of multiplicity 4. For J ∈ 𝒥, Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶ and y_{j+4}−4cy_{j+3}+(4c²+2)y_{j+2}−4cy_{j+1}+y_j ∈ ℓ², where
 y_{2n} = 2(p_n−1)+\frac{1+c²}{4(1−c²)²}(q_n−2c(p_n−1))², y_{2n+1} = q_n+\frac{c}{2(1−c²)²}(2(p_{n+1}−1)−cq_n)².
For c = 0 this is the condition of Theorem 8 of the sheet.

---

## 2. Claim ledger and black boxes

| Claim | Tag |
|---|---|
| Lemma 1 (symbol of the quartic form) | [proved]; checked numerically |
| Lemmas 2, 3 (band-limited functions) | [proved] |
| Lemma 4 (sextic form) | [proved]; checked numerically |
| Proposition 5 (two-sided inequality on the circle), Theorem C | [proved] from R, G |
| Lemma 6 (H_A∘Γ = ½H) | [proved] from SR; checked numerically |
| Lemmas 7, 8, Proposition 9 (two-sided inequality on the line) | [proved] |
| Theorems D, D′, Corollaries 1, 2 | [proved] from TR, De |

*Black boxes.*
- **G** (Geronimus). The Schur function f_0 of μ has the Schur parameters α_n, and w = (1−|f_0|²)/|1−zf_0|² a.e. on |z| = 1.
- **R** (Rakhmanov). If w > 0 a.e., then α_n → 0.
- **De** (Denisov, Proc. AMS 132 (2004)). If σ_ess(J) = [−2,2] and σ'_ac > 0 a.e. on [−2,2], then p_n → 1, q_n → 0. It applies if J ∈ 𝒥 and Λ_A(J) < ∞.
- **SR** (the sum rule for finite perturbations; NPVY, Case, Killip–Simon; a proof is recorded in `targets/jacobi-simon-counterpart/constructor_A.md`, Lemma 3.1). For a finitely supported real x on ℤ with x_{2n} > −2 let J_0+x be the two-sided matrix with p_n = 1+x_{2n}/2, q_n = x_{2n+1}, and H_A(x) = Σ_n[Φ_A(J_0+x)−Φ_A(J_0)]_{nn}−a_0Σ_nlog p_n. For ζ = e^{iφ}, 0 < φ < π, let u solve p_{n+1}u_{n+1}+q_nu_n+p_nu_{n−1} = (ζ+ζ^{−1})u_n with u_n = ζ^{−n} near −∞, u_n = 𝔞(ζ)ζ^{−n}+𝔟ζ^n near +∞. Then 𝔞 extends to an analytic function in |ζ| < 1, and H_A(x) = (1/2π)∫_{−π}^πA(2cos φ)4sin²φ log|𝔞(e^{iφ})|dφ+(a sum of nonnegative terms over the zeros of 𝔞 in |ζ| < 1).
- **TR** (truncation; from NPVY, Theorem 1.4, (10), Corollary 2.3; recorded as Lemma 6.2 there). Let p_n → 1, q_n → 0, n_0 ≥ 1, x = dj, and x^{(n)}_j = x_j for 2n_0 ≤ j < 2n, x^{(n)}_j = 0 otherwise. Then Λ_A(J) < ∞ if and only if sup_nH_A(x^{(n)}) < ∞.

---

## 3. The functional on the circle

Let V ≥ 0 be a trigonometric polynomial, V(θ) = Σ_{|j|≤M}c_je^{ijθ}, c_{−j} = \bar c_j. Put a(φ) = V(−φ) = Σ\bar c_je^{ijφ}. The zeros ω_1,…,ω_K of a in ℝ/2πℤ are the *critical frequencies*. We assume that their orders are 2m_k with m_k ∈ {1,2}:

(3.1) a(ω_k+ξ) = D_kξ^{2m_k}+O(|ξ|^{2m_k+1}), D_k > 0; K_1 = {k: m_k = 1}, K_2 = {k: m_k = 2}.

(For V = W: ω_k = −θ_k.) dm = dθ/2π, α̂(φ) = Σ_nα_ne^{−iφn}, L = a(D) is the convolution operator with the symbol a: (Lα)_n = Σ_jc_jα_{n−j}, L(e^{iφ·}) = a(φ)e^{iφ·}.

For finitely supported α: ℤ → 𝔻 let (φ_n,g_n) be the solution, |z| = 1, ρ_n = (1−|α_n|²)^{1/2}, of

(3.2) φ_n = ρ_n^{−1}(φ_{n+1}+α_nz^ng_{n+1}), g_n = ρ_n^{−1}(g_{n+1}+\bar α_nz^{−n}φ_{n+1}), (φ_n,g_n) = (0,1) for large n.

Then |g_n|²−|φ_n|² = 1. Put H(α) = ∫V·2log|g_{−∞}|dm = ∫V log(1+|φ_{−∞}|²)dm ≥ 0. With f_n = z^{−n}φ_n/g_n we have

(3.3) f_n = (α_n+zf_{n+1})/(1+\bar α_nzf_{n+1}), 1−|f_n|² = ρ_n²(1−|f_{n+1}|²)/|1+\bar α_nzf_{n+1}|², H(α) = −∫V log(1−|f_{−∞}|²)dm (|f_n| = |φ_n/g_n| does not depend on n for n near −∞).

log(1+\bar α_nzf_{n+1}) = Σ_{j≥1}E_{n,j}z^j in the disc, and E_{n,j} is a polynomial in α_n,…,α_{n+j} and their conjugates. So with h(α_n,…,α_{n+M}) = −c_0log(1−|α_n|²)+2ReΣ_{j=1}^M\bar c_jE_{n,j}

(3.4) −∫V log(1−|f_n|²)dm = h(α_n,…,α_{n+M})−∫V log(1−|f_{n+1}|²)dm, H(α) = Σ_{n∈ℤ}h(α_n,…,α_{n+M}).

h is real-analytic on 𝔻^{M+1}, h(0) = 0, and h(e^{iγ}α) = h(α). So only monomials with as many α's as \bar α's occur in its Taylor series, h = O(|α|²), and for ‖α‖_∞ ≤ ½

(3.5) H(α) = Q(α)+T_4(α)+T_6(α)+R_8(α), |R_8(α)| ≤ CΣ_n|α_n|⁸,

where Q, T_4, T_6 are translation invariant forms of finite range, of degree 2, 4, 6. H is continuous on {α ∈ ℓ¹: ‖α‖_∞ ≤ ½} in the norm of ℓ¹, and all this holds for such α.

*Symbols.* A form T(α^1,α^2,α^3,α^4) = Σ_nΣ_ic(i)α^1_{n+i_1}\bar α^2_{n+i_2}α^3_{n+i_3}\bar α^4_{n+i_4} (finite sum over i ∈ ℤ⁴) has the symbol τ(φ_1,…,φ_4) = Σ_ic(i)e^{i(φ_1i_1−φ_2i_2+φ_3i_3−φ_4i_4)}. Only its values on Γ_4 = {φ_1−φ_2+φ_3−φ_4 ∈ 2πℤ} matter. The same for forms of degree 6. T_4, T_6 also denote the polarized forms, symmetric in the arguments α^1,α^3,(α^5) and in α^2,α^4,(α^6). τ_4, τ_6 are their symbols. Since T_4(α) is real, T_4(α^2,α^1,α^4,α^3) is the conjugate of T_4(α^1,α^2,α^3,α^4). By (3.2), φ_{−∞} = εΣα_nz^n+O(ε³) if α is replaced by εα, so

(3.6) Q(α) = ∫V|Σα_nz^n|²dm = (1/2π)∫a(φ)|α̂(φ)|²dφ = Re Σ_n(Lα)_n\bar α_n.

**Lemma 1.** On Γ_4, with d = φ_1−φ_2 ≡ φ_4−φ_3 and d' = φ_1−φ_4 ≡ φ_2−φ_3, d, d' ∉ 2πℤ,

(3.7) τ_4(φ_1,…,φ_4) = ⅛{a(φ_1)+a(φ_2)+a(φ_3)+a(φ_4)+cot(d/2)cot(d'/2)[a(φ_1)−a(φ_2)+a(φ_3)−a(φ_4)]}.

*Proof.* Replace α by εα in (3.2): φ_{−∞} = ε𝒜+ε³ℬ+O(ε⁵), 𝒜 = Σα_nz^n, ℬ = Σ_{n_1<n_2<n_3}α_{n_1}\bar α_{n_2}α_{n_3}z^{n_1−n_2+n_3}+½(Σ|α_n|²)𝒜. The part of order ε⁴ of log(1+|φ_{−∞}|²) is 2Re\bar 𝒜ℬ−½|𝒜|⁴, so T_4(α) = 2Re∫V\bar 𝒜(ℬ−¼|𝒜|²𝒜)dm.
Let 𝒞_n be the coefficient of z^n in ℬ−¼|𝒜|²𝒜. In a triple with n_1−n_2+n_3 = n one has n_3−n_2 = n−n_1, n_1−n_2 = n−n_3. For triples with n_1, n_3 ≠ n the condition n_1<n_2<n_3 means n−n_1 > 0 > n−n_3; symmetrizing in n_1, n_3 gives ½·1[(n−n_1)(n−n_3)<0] = ¼(1−sgn(n−n_1)sgn(n−n_3)), and −¼ from |𝒜|²𝒜 leaves −¼sgn sgn. The triples with n_1 = n or n_3 = n do not occur in the first sum of ℬ; in −¼|𝒜|²𝒜 they give −¼(2α_nΣ_k|α_k|²−|α_n|²α_n), and the second term of ℬ gives +½α_nΣ_k|α_k|². Hence, with sgn 0 = 0,

 𝒞_n = ¼|α_n|²α_n−¼Σ_{n_1−n_2+n_3=n}sgn(n_3−n_2)sgn(n_1−n_2)α_{n_1}\bar α_{n_2}α_{n_3}.

Since ∫V\bar 𝒜z^ndm = Σ_l\bar c_{n−l}\bar α_l, T_4(α) = 2ReΣ\bar c_Δκ'α_{n_1}\bar α_{n_2}α_{n_3}\bar α_{n_4} with Δ = n_1−n_2+n_3−n_4, κ' = ¼1[n_1=n_2=n_3]−¼s_{12}s_{32}, s_{ij} = sgn(n_i−n_j). In the complex conjugate sum rename (n_1,n_2,n_3,n_4) → (n_2,n_1,n_4,n_3); then Δ → −Δ, c_{−Δ} = \bar c_Δ, and κ' → ¼1[n_2=n_1=n_4]−¼s_{12}s_{14}. Add the two and symmetrize in n_1↔n_3 and in n_2↔n_4: T_4 has the kernel

(3.8) \bar c_Δ·⅛{#(i: the three n_j with j ≠ i coincide)−(s_{12}+s_{34})(s_{14}+s_{32})}.

Put p = n_1−n_2, p' = n_1−n_4; then n_3−n_4 = Δ−p, n_3−n_2 = Δ−p'. The product in (3.8) is (sgn p+sgn(Δ−p))(sgn p'+sgn(Δ−p')), which vanishes unless p, p' lie between 0 and Δ. So (3.8) is a kernel of finite range, and its symbol is the sum over Δ, p, p' with n_1 = 0, n_2 = −p, n_4 = −p', n_3 = Δ−p−p'. On Γ_4 the exponent φ_1n_1−φ_2n_2+φ_3n_3−φ_4n_4 is pd'+p'd+Δφ_3 modulo 2π. For all Δ ∈ ℤ and t ∉ 2πℤ, Σ_p(sgn p+sgn(Δ−p))e^{ipt} = i cot(t/2)(1−e^{iΔt}) (geometric sum). So the second part of (3.8) contributes
−⅛·i²cot(d/2)cot(d'/2)Σ_Δ\bar c_Δe^{iΔφ_3}(1−e^{iΔd})(1−e^{iΔd'}) = ⅛cot(d/2)cot(d'/2)[a(φ_3)−a(φ_4)−a(φ_2)+a(φ_1)],
because φ_3+d ≡ φ_4, φ_3+d' ≡ φ_2, φ_3+d+d' ≡ φ_1. The four indicator terms give ⅛Σ_ja(φ_j) (for n_1=n_2=n_3: p = 0, p' = Δ, exponent Δφ_4; the others are similar). ∎

---

## 4. Slow waves at the critical frequencies

C denotes constants that depend only on V (or on A), C_κ may also depend on κ. Choose κ_0 ∈ (0,1/100) so small that for every sum s of at most 8 terms ±ω_k: s ∈ 2πℤ or dist(s,2πℤ) ≥ 32κ_0, and that the power series at the critical frequencies used below (and, for the line, in Lemma 8) converge for |ξ_j| ≤ 16κ_0; these are finitely many analytic functions. Let ϑ ∈ C_c^∞(ℝ) be even, 0 ≤ ϑ ≤ 1, ϑ = 1 on [−½,½], ϑ = 0 outside [−1,1]. For α ∈ ℓ¹ and 0 < κ ≤ κ_0 let

(4.1) z_k(t) = (1/2π)∫ϑ(ξ/κ)α̂(ω_k+ξ)e^{iξt}dξ (t ∈ ℝ), X_n = Σ_kz_k(n)e^{iω_kn}, v = α−X,
 N = N(α) = Σ_{k∈K_1}(‖z_k'‖_2²+‖z_k‖_4^4)+Σ_{k∈K_2}(‖z_k''‖_2²+‖z_k‖_6^6) (norms of L^p(ℝ)).

ẑ_k is supported in [−κ,κ], and v̂ = (1−Σ_kϑ((·−ω_k)/κ))α̂ vanishes at distance ≤ κ/2 from the critical frequencies. ‖z_k‖_∞, ‖X‖_∞, ‖v‖_∞ ≤ C‖α‖_∞ (the kernels κϑˇ(κt) are bounded in ℓ¹ uniformly in κ ≤ 1). For band-limited functions (|ξ| ≤ 1) the ℓ^p(ℤ) norm is ≤ C times the L^p(ℝ) norm, and ‖z_k^{(i+j)}‖_p ≤ Cκ^i‖z_k^{(j)}‖_p.

**Lemma 2.** Let ‖z_k‖_∞ ≤ δ ≤ 1 for all k.
(a) If k ∈ K_2: ‖z_k‖_p ≤ δ^{1−6/p}N^{1/p} (p ≥ 6), ‖z_k'‖_3 ≤ 2N^{1/3}, ‖z_k''‖_2 ≤ N^{1/2}. If k ∈ K_1: ‖z_k‖_p ≤ δ^{1−4/p}N^{1/p} (p ≥ 4), ‖z_k'‖_2 ≤ N^{1/2}.
(b) Let z_1, z_2, … be any of the z_k, m_1, m_2, … their orders. Then ‖z_1z_2z_3‖_2 ≤ N^{1/2}, ‖z_1z_2z_3z_4‖_2 ≤ δN^{1/2}, ‖z_1'z_2z_3‖_2 ≤ 2δN^{1/2}, ‖z_1^{(m_1)}z_2‖_2 ≤ δN^{1/2}, ‖z_1'z_2‖_2 ≤ 2N^{1/2}. The same holds if the factors are translated by arbitrary real numbers.
*Proof.* (a) ‖z'‖_3³ = ∫(|z'|\bar z')z' = −∫(|z'|\bar z')'z ≤ 2∫|z'||z''||z| ≤ 2‖z'‖_3‖z''‖_2‖z‖_6, so ‖z'‖_3 ≤ (2N^{1/2}N^{1/6})^{1/2}. The rest is clear. (b) Hölder with (a): in particular ‖z_k‖_p ≤ δ^{1−6/p}N^{1/p} for all k and p ≥ 6; exponents (6,6,6), (8,8,8,8); for z_1' with m_1 = 2: (3,12,12), ‖z‖_{12} ≤ δ^{1/2}N^{1/12}, and (3,6); with m_1 = 1: (2,∞,∞), (2,∞). ∎

*Symbols near critical frequencies.* Let T be a form of degree 4 as in Section 3, y^j_n = z_j(n)e^{iω_jn} (from now on ω_j is the frequency that belongs to z_j) and ν = ω_1−ω_2+ω_3−ω_4. The sum over n is Σ_ne^{iνn}G(n) with G ∈ L¹ band-limited to |ξ| ≤ 4κ. By Poisson's summation formula T(y^1,…,y^4) = 0 if ν ∉ 2πℤ, and if ν ∈ 2πℤ it is ∫G, that is

(4.2) T(y^1,y^2,y^3,y^4) = (2π)^{−3}∫_Πτ(ω+ξ)ẑ_1(ξ_1)\overline{ẑ_2(ξ_2)}ẑ_3(ξ_3)\overline{ẑ_4(ξ_4)}dξ, Π = {ξ_1−ξ_2+ξ_3−ξ_4 = 0}.

If τ(ω+ξ) = ξ^βe(ξ) for |ξ_j| ≤ 4κ_0, with e analytic for |ξ_j| ≤ 16κ_0, multiply e by a cut-off function and write it as a Fourier integral e(ξ) = ∫ě(y)e^{i(y_1ξ_1+y_2ξ_2+y_3ξ_3)}dy with ě ∈ L¹(ℝ³). Then

(4.3) |T(y^1,…,y^4)| ≤ ‖ě‖_1sup_y∫_ℝ|z_1^{(β_1)}(t+y_1)||z_2^{(β_2)}(t−y_2)||z_3^{(β_3)}(t+y_3)||z_4^{(β_4)}(t)|dt.

The same argument applies to forms of other degrees, and to multilinear maps of finite range with values in sequences: if the symbol of the output is ξ^βe(ξ), the ℓ² norm of the output is ≤ C sup_y‖∏z_j^{(β_j)}(·+y_j)‖_2.

**Lemma 3.** If ‖z_k‖_∞ ≤ δ ≤ 1 for all k, then
|T_4(X)−Σ_{k∈K_1}D_k‖z_k‖_4^4−Σ_{k∈K_2}D_k∫(6|z_k|²|z_k'|²+((|z_k|²)')²)dt| ≤ C(κ+δ^{1/2})N.

*Proof.* T_4(X) is the sum of (4.2) with τ = τ_4 over the quadruples of critical frequencies with ν ∈ 2πℤ. Put φ_j = ω_j+ξ_j. By (3.1), a(φ_j) = ξ_j^{2m_j}·(analytic).
(i) *ω_1 ≠ ω_2 and ω_1 ≠ ω_4.* In (3.7) the cotangents are analytic near ξ = 0, so τ_4 is a sum of terms ξ_j^{2m_j}e_j(ξ). By (4.3) and Lemma 2 each is ≤ C‖z_j^{(2m_j)}‖_2‖zzz‖_2 ≤ CκN.
(ii) *ω_1 = ω_2 ≠ ω_4 = ω_3* (or the same with 2 and 4 exchanged). In (3.7) cot(d'/2) is analytic, d = ξ_1−ξ_2 = ξ_4−ξ_3, and a(φ_1)−a(φ_2) = (ξ_1−ξ_2)·Σ_{i+j=2m_1−1}ξ_1^iξ_2^je_{ij}(ξ): if a(ω_1+ξ) = ξ^{2m}b(ξ), then a(φ_1)−a(φ_2) = (ξ_1^{2m}−ξ_2^{2m})b(ξ_1)+ξ_2^{2m}(b(ξ_1)−b(ξ_2)). The same for φ_3, φ_4. So τ_4 is a sum of terms ξ_1^iξ_2^je(ξ), i+j = 2m_1−1, and ξ_3^iξ_4^je(ξ), i+j = 2m_3−1, with analytic e. If m_1 = 2: (i,j) = (3,0) gives ≤ C‖z_1'''‖_2‖zzz‖_2 ≤ CκN, (2,1) gives ≤ C‖z_1''‖_2‖z_2'z_3z_4‖_2 ≤ CδN. If m_1 = 1, (1,0) gives ≤ C‖z_1'‖_2‖z_2‖_4‖z_3‖_8‖z_4‖_8 ≤ CN^{1/2}N^{1/4}(δ^{1/4}N^{1/8})² (z_2 belongs to K_1). The other cases are the same by symmetry.
(iii) *ω_1 = … = ω_4 = ω_k.* Here d = ξ_1−ξ_2, d' = ξ_1−ξ_4, φ_3 = φ_1−d−d', so the bracket in (3.7) is ∫_0^d∫_0^{d'}a''(φ_1−s−s')dsds', that is dd' times a mean value of a'', and dd'cot(d/2)cot(d'/2) = 4+O(d²+d'²) is analytic. If m_k = 1, then a'' = 2D_k+O(|ξ|) and τ_4 = D_k+O(|ξ|), where O(|ξ|) is a sum of terms ξ_je_j(ξ); the main term gives D_k∫|z_k|⁴, the others ≤ C‖z_k'‖_2‖z_k‖_6³ ≤ Cδ‖z_k'‖_2‖z_k‖_4². If m_k = 2, then a''(ω_k+ξ) = 12D_kξ²+O(|ξ|³). With c = ½(ξ_1+ξ_3) = ½(ξ_2+ξ_4) one has ξ_1−s−s' = c+(½d−s)+(½d'−s'), so the mean of (ξ_1−s−s')² over the rectangle is c²+(d²+d'²)/12, and
 τ_4 = ½D_k(12c²+d²+d'²)+O(|ξ|³),
the remainder being a sum of terms ξ^βe_β(ξ), |β| = 3. In (4.2) ξ_1, ξ_3 are −i∂ on z_1, z_3 and ξ_2, ξ_4 are i∂ on \bar z_2, \bar z_4. So c² = ¼(ξ_1+ξ_3)(ξ_2+ξ_4) gives ¼∫|(z_k²)'|² = ∫|z_k|²|z_k'|², d² = −(ξ_1−ξ_2)(ξ_3−ξ_4) gives ∫((|z_k|²)')², and d'² gives the same. The main term is D_k∫(6|z_k|²|z_k'|²+((|z_k|²)')²). The remainder is ≤ C(‖z'''‖_2‖zzz‖_2+‖z''‖_2‖z'zz‖_2+‖z'‖_3³‖z‖_∞) ≤ C(κ+δ)N. ∎

*Remark.* On constants ζ_k the form T_4 is therefore Σ_{K_1}D_k|ζ_k|⁴ exactly. (In the recorded proof for m_k ≡ 1 only "≥" was known, from test sequences.)

---

## 5. The sextic form

Let 𝒮 be the set of the *noncritical* σ ∈ ℝ/2πℤ of the form σ = ω_a−ω_b+ω_c. For ζ ∈ ℂ^K put

(5.1) n_σ(ζ) = ½Σ_{(a,b,c): ω_a−ω_b+ω_c≡σ}[1+cot((σ−ω_a)/2)cot((σ−ω_c)/2)]ζ_a\bar ζ_bζ_c,
 L_6(ζ) = Στ_6(ω_{k_1},…,ω_{k_6})ζ_{k_1}\bar ζ_{k_2}ζ_{k_3}\bar ζ_{k_4}ζ_{k_5}\bar ζ_{k_6} (sum over the sextuples with ω_{k_1}−ω_{k_2}+…−ω_{k_6} ∈ 2πℤ), F_6(ζ) = L_6(ζ)−¼Σ_{σ∈𝒮}a(σ)|n_σ(ζ)|².

By (3.7), with a(ω_a) = a(ω_b) = a(ω_c) = 0, d = ω_a−ω_b ≡ σ−ω_c, d' = ω_a−σ:

(5.2) τ_4(ω_a,ω_b,ω_c,σ) = ⅛a(σ)[1+cot((σ−ω_a)/2)cot((σ−ω_c)/2)], so Σ_{(a,b,c)}τ_4(ω_a,ω_b,ω_c,σ)ζ_a\bar ζ_bζ_c = ¼a(σ)n_σ(ζ).

**Lemma 4.** If ζ_k = 0 for k ∈ K_1, then F_6(ζ) ≥ 2Σ_{k∈K_2}D_k|ζ_k|⁶.

*Proof.* Let R ≥ 1, χ = χ_R ∈ C_c^∞(ℝ), 0 ≤ χ ≤ 1, supported in [−1,R+1], χ = 1 on [0,R], such that χ on [−1,0] and χ(R+·) on [0,1] do not depend on R. For small ε > 0 let α^ε = X^ε+V^ε,
 X^ε_n = εΣ_kζ_kχ(εn)e^{iω_kn}, V^ε_n = −½ε³Σ_{σ∈𝒮}n_σ(ζ)χ(εn)³e^{iσn}.

*Step 1: the coefficient side.* If y^j_n = G_j(εn)e^{iν_jn} with G_j ∈ C_c^∞(ℝ), then ŷ^j(φ) = ε^{−1}Σ_{q∈ℤ}Ĝ_j((φ−ν_j+2πq)/ε) by Poisson's formula, so for a form T with symbol τ

(5.3) T(y^1,…,y^4) = ε^{−1}(2π)^{−3}∫_Πτ(ν+εξ)Ĝ_1(ξ_1)\overline{Ĝ_2(ξ_2)}Ĝ_3(ξ_3)\overline{Ĝ_4(ξ_4)}dξ+O(ε^{10}) if ν_1−ν_2+ν_3−ν_4 ∈ 2πℤ, and O(ε^{10}) otherwise;

similarly for forms of degree 2 and 6. All frequencies below are ω_k (k ∈ K_2) or σ ∈ 𝒮. Hence:
- Q(X^ε) = ε²ε^{−1}Σ_k|ζ_k|²(1/2π)∫a(ω_k+εξ)|χ̂|²dξ+O(ε^{10}) = ε⁵ΣD_k|ζ_k|²∫χ''²+O(ε⁶). The mixed term of Q between X^ε and V^ε is O(ε^{10}) (ω_k ≠ σ), and Q(V^ε) = ¼ε⁵Σ_σa(σ)|n_σ(ζ)|²∫χ⁶+O(ε⁶).
- T_4(X^ε): in the cases (i), (ii) of the proof of Lemma 3 (all orders are m = 2) τ_4(ω+εξ) = O(ε³(1+|ξ|)^4), in case (iii) it is ½ε²D_k(12c²+d²+d'²)+O(ε³(1+|ξ|)^4). So T_4(X^ε) = ε⁴ε^{−1}[ε²Σ_kD_k|ζ_k|⁴∫(6χ²χ'²+((χ²)')²)+O(ε³)] = 10ε⁵Σ_kD_k|ζ_k|⁴∫χ²χ'²+O(ε⁶).
- The part of T_4(α^ε) that is linear in V^ε is 4Re T_4(X^ε,X^ε,X^ε,V^ε) = −2ε³ε³ε^{−1}Re Σ_σΣ_{(a,b,c)}τ_4(ω_a,ω_b,ω_c,σ)ζ_a\bar ζ_bζ_c\overline{n_σ(ζ)}∫χ⁶+O(ε⁶) = −½ε⁵Σ_σa(σ)|n_σ(ζ)|²∫χ⁶+O(ε⁶) by (5.2). The parts of higher degree in V^ε are O(ε²ε⁶ε^{−1}).
- T_6(α^ε) = ε⁶ε^{−1}L_6(ζ)∫χ⁶+O(ε⁶), R_8(α^ε) = O(ε⁸ε^{−1}).
Since ¼−½ = −¼,

(5.4) lim_{ε→0}ε^{−5}H(α^ε) = Σ_{k∈K_2}D_k[|ζ_k|²∫χ''²+10|ζ_k|⁴∫χ²χ'²]+F_6(ζ)∫χ⁶.

*Step 2: the transfer matrices.* Fix k ∈ K_2 with ζ_k ≠ 0 and λ ∈ ℝ, and let z = e^{i(−ω_k+ελ)} in (3.2). Then α^ε_nz^n = εζ_kχ(εn)e^{iλεn}+(terms ε·smooth(εn)·e^{iν'n} with ν' ∉ 2πℤ)+O(ε³). The partial sums over n ≥ s/ε converge to ζ_k∫_s^∞χ(t)e^{iλt}dt uniformly in s (summation by parts for the oscillating terms), Σ_n|α^ε_n| is bounded, and ∏ρ_n^{−1} = 1+O(ε). By Gronwall's inequality (φ_n,g_n) converges, n ~ t/ε, to the solution of
 −φ' = ζ_kχe^{iλt}g, −g' = \bar ζ_kχe^{−iλt}φ, (φ,g) = (0,1) for t ≥ R+1.
Let G_{k,R}(λ) = |g(−∞)|. *Claim:* liminf_{R→∞}R^{−1}log G_{k,R}(λ) ≥ (|ζ_k|²−λ²/4)^{1/2} for |λ| < 2|ζ_k|. Put s = −t and r = e^{−iλt}(\bar ζ_k/|ζ_k|)φ/g; |r| < 1 since |g|²−|φ|² = 1. Then d(log|g|)/ds = |ζ_k|χRe r and dr/ds = iλr+|ζ_k|χ(1−r²). At t = R the value r does not depend on R. On [0,R], where χ = 1, the fixed points are r_± = (iλ±(4|ζ_k|²−λ²)^{1/2})/(2|ζ_k|), |r_±| = 1, and (r−r_+)/(r−r_−) is multiplied by exp(−s(4|ζ_k|²−λ²)^{1/2}); since |r| < 1 at the start, r → r_+, so the mean of |ζ_k|Re r over [0,R] tends to |ζ_k|Re r_+ = (|ζ_k|²−λ²/4)^{1/2} as R → ∞. For t ≥ R, log|g| ≥ 0, and on [−1,0] log|g| decreases by at most |ζ_k|.

*Step 3.* V(−ω_k+ελ) = a(ω_k−ελ) = ε⁴D_kλ⁴+O(ε⁵). For Λ_0 > 0 and small ε the intervals |θ+ω_k| ≤ εΛ_0 are disjoint, so H(α^ε) ≥ Σ_{k∈K_2}(1/2π)∫_{|λ|≤Λ_0}V(−ω_k+ελ)·2log|g^ε_{−∞}|εdλ. By Fatou's lemma and (5.4), after Λ_0 → ∞,
 Σ_kD_k[|ζ_k|²∫χ''²+10|ζ_k|⁴∫χ²χ'²]+F_6(ζ)∫χ⁶ ≥ Σ_{k∈K_2}D_k(1/π)∫_ℝλ⁴log G_{k,R}(λ)dλ.
Divide by R and let R → ∞: ∫χ⁶ = R+O(1), ∫χ''² and ∫χ²χ'² are bounded. With Fatou's lemma and the claim, F_6(ζ) ≥ ΣD_k(1/π)∫_{|λ|<2|ζ_k|}λ⁴(|ζ_k|²−λ²/4)^{1/2}dλ = ΣD_k(32/π)|ζ_k|⁶∫_{−1}^1s⁴(1−s²)^{1/2}ds = 2ΣD_k|ζ_k|⁶, since the last integral is π/16. ∎

---

## 6. The two-sided inequality on the circle

**Proposition 5.** There are κ ∈ (0,κ_0], δ, c > 0 and C such that for all α ∈ ℓ¹(ℤ) with ‖α‖_∞ ≤ δ

(6.1) c(N(α)+‖v‖_2²) ≤ H(α) ≤ C(N(α)+‖v‖_2²),

N(α) and v being formed with this κ. The upper bound holds for every κ ≤ κ_0 and ‖α‖_∞ ≤ ½, with C = C_κ.

*Proof.* Let ‖α‖_∞ ≤ δ. Then ‖z_k‖_∞, ‖X‖_∞, ‖v‖_∞ ≤ Cδ, and we may write δ for Cδ. ‖X‖_p ≤ CΣ‖z_k‖_p. On the support of v̂, a ≥ c_κ > 0, so c_κ‖v‖_2² ≤ Q(v) ≤ C‖v‖_2². Let 0 < η ≤ ½.

(a) *Quadratic part.* The mixed term of Q(X+v) is (1/π)∫aΣ_kϑ_k(1−Σ_lϑ_l)|α̂|²dφ ≥ 0, ϑ_k = ϑ((·−ω_k)/κ). So Q(α) ≥ Q(X)+Q(v), and by (3.1), Q(X) = Σ_k(1/2π)∫a(ω_k+ξ)|ẑ_k|²dξ ≥ (1−Cκ)Σ_kD_k‖z_k^{(m_k)}‖_2².

(b) *T_4(X)*: Lemma 3. The terms with (|z_k|²)' and |z_k|²|z_k'|² are nonnegative, so T_4(X) ≥ Σ_{K_1}D_k‖z_k‖_4^4−C(κ+δ^{1/2})N.

(c) *The part of T_4 linear in v* is 4Re T_4(X,X,X,v) = 4ReΣ_{(a,b,c)}T_4(z_ae^{iω_a·},z_be^{iω_b·},z_ce^{iω_c·},v). Put σ = ω_a−ω_b+ω_c.
If σ is critical, split z_k = z_k^{lo}+z_k^{hi}, z_k^{lo} the part with the multiplier ϑ(8ξ/κ). The product of three functions z^{lo} has frequencies |ξ| ≤ 3κ/8, and v̂ = 0 at distance ≤ κ/2 from σ; so the corresponding form vanishes (as in (4.2)). In the other terms there is a factor with ‖z_k^{hi}‖_2 ≤ C_κ‖z_k^{(m_k)}‖_2 ≤ C_κN^{1/2}, and the sum of all of them is ≤ C_κδ²N^{1/2}‖v‖_2.
If σ ∈ 𝒮, then τ_4(ω_a+ξ_1,ω_b+ξ_2,ω_c+ξ_3,σ+ξ_4) = τ_4(ω_a,ω_b,ω_c,σ)+Σ_{j≤3}ξ_je_j(ξ), and by (4.3) and Lemma 2(b) (‖z'zz‖_2 ≤ 2δN^{1/2}) the second part contributes ≤ CδN^{1/2}‖v‖_2. With (5.2) we get

(6.2) 4Re T_4(X,X,X,v) = ReΣ_nW_n\bar v_n+O(C_κδN^{1/2}‖v‖_2), W_n = Σ_{σ∈𝒮}a(σ)n_σ(z(n))e^{iσn}, z = (z_1,…,z_K).

(d) *Completing the square.* Let y_n = −(2(1−η))^{−1}Σ_{σ∈𝒮}n_σ(z(n))e^{iσn}; ‖y‖_2 ≤ CN^{1/2} by Lemma 2(b). Since L is a convolution with a finitely supported kernel and L(e^{iσ·}) = a(σ)e^{iσ·}, (1−η)Ly = −½W+ρ, ‖ρ‖_2 ≤ CΣ‖(n_σ(z))'‖_2 ≤ CδN^{1/2}. From 0 ≤ (1−η)Q(v−y) we get (1−η)Q(v) ≥ 2Re⟨(1−η)Ly,v⟩−Re⟨(1−η)Ly,y⟩ = −Re⟨W,v⟩+½Re⟨W,y⟩+2Re⟨ρ,v⟩−Re⟨ρ,y⟩. In ⟨W,y⟩ the products of terms with σ ≠ σ' have mean frequency σ−σ' ∉ 2πℤ and vanish by band-limitation; so ½Re⟨W,y⟩ = −(4(1−η))^{−1}Σ_σa(σ)∫|n_σ(z(t))|²dt ≥ −¼Σ_σa(σ)∫|n_σ(z)|²dt−CηN, and

(6.3) (1−η)Q(v)+Re⟨W,v⟩ ≥ −¼Σ_{σ∈𝒮}a(σ)∫|n_σ(z(t))|²dt−CηN−CδN^{1/2}(‖v‖_2+N^{1/2}).

(e) *The rest of T_4* (degree ≥ 2 in v) is ≤ C(‖X‖_∞+‖v‖_∞)²‖v‖_2² ≤ Cδ²‖v‖_2².

(f) *T_6.* The terms with at least one v are ≤ C‖v‖_2(‖X‖_{10}+‖v‖_{10})⁵ ≤ C‖v‖_2(δ²N^{1/2}+δ⁴‖v‖_2). As in (4.2), (4.3), T_6(X) = ∫L_6(z(t))dt+O(sup_yΣ∫|z_{k_1}'(t+y_1)||z_{k_2}(t+y_2)|⋯|z_{k_6}(t+y_6)|dt), and the last integrals are ≤ CδN: if k_1 ∈ K_2, by Hölder with exponents (3,15/2,…,15/2) and ‖z_k‖_{15/2}⁵ ≤ (δ^{1/5}N^{2/15})⁵; if k_1 ∈ K_1, with (2,10,…,10) and ‖z_k‖_{10}⁵ ≤ (δ^{2/5}N^{1/10})⁵.
Let z^{[2]} be z with the components k ∈ K_1 replaced by 0. The difference of L_6(z)−¼Σa(σ)|n_σ(z)|² = F_6(z) and F_6(z^{[2]}) is a sum of monomials of degree 6 with a factor z_l, l ∈ K_1, and ∫|z_l||z_{k_2}|⋯|z_{k_6}| ≤ ‖z_l‖_4∏‖z_{k_i}‖_{20/3} ≤ N^{1/4}(δ^{1/10}N^{3/20})⁵ = δ^{1/2}N. So by Lemma 4

(6.4) T_6(X)−¼Σ_σa(σ)∫|n_σ(z)|²dt ≥ 2Σ_{k∈K_2}D_k‖z_k‖_6^6−Cδ^{1/2}N.

(g) *R_8* ≤ CΣ|α_n|⁸ ≤ C(Σ_k‖z_k‖_8^8+‖v‖_8^8) ≤ Cδ²(N+‖v‖_2²).

*Sum.* H(α) ≥ Q(X)+ηQ(v)+[(1−η)Q(v)+4Re T_4(X,X,X,v)]+T_4(X)+T_6(X)+…, so with c_1 = min_kD_k

 H(α) ≥ (1−Cκ)Σ_kD_k‖z_k^{(m_k)}‖_2²+Σ_{K_1}D_k‖z_k‖_4^4+2Σ_{K_2}D_k‖z_k‖_6^6+ηQ(v)−C(κ+η)N−C_κδ^{1/2}(N+‖v‖_2²)
 ≥ (c_1−C(κ+η)−C_κδ^{1/2})N+(ηc_κ−C_κδ^{1/2})‖v‖_2².

Choose κ = η with 2Cκ ≤ c_1/4, then δ small. This is the lower bound. *Upper bound:* Q(α) ≤ 2Q(X)+2Q(v) ≤ C(N+‖v‖_2²); T_4(X) ≤ CN by Lemma 3 and ∫|z|²|z'|² ≤ ‖z'z‖_2² ≤ 4N for k ∈ K_2; |T_4(X,X,X,v)| ≤ C‖X‖_6³‖v‖_2 ≤ CN^{1/2}‖v‖_2; |T_6(X)| ≤ C‖X‖_6^6 ≤ CN; the other terms as above. (Here only ‖α‖_∞ ≤ ½ is used: Lemmas 2 and 3 hold with ‖z_k‖_∞ ≤ C instead of δ ≤ 1, with other constants.) ∎

---

## 7. Proof of Theorem C

*Reduction.* log⁺w ≤ w ∈ L¹. So if V_1, V_2 ≥ 0 are bounded and V_1/V_2 lies between two positive constants, ∫V_1log w > −∞ iff ∫V_2log w > −∞. We prove the theorem for every V as in Section 3 with the zeros θ_k = −ω_k of order 2m_k; e^{−iθ_k} = e^{iω_k} =: w_k. By G, since 1−zf_0 is an outer function and log|1−zf_0| ∈ L¹(dm), ∫V log w dm > −∞ iff Z(f_0) := −∫V log(1−|f_0|²)dm < ∞. (3.3) and the first formula of (3.4) hold for the Schur functions f_n of α_n, α_{n+1}, …; so, with values in [0,∞],

(7.1) Z(f_{n_0}) = Σ_{n_0≤k<n}h(α_k,…,α_{k+M})+Z(f_n), Z(f_n) ≥ 0.

*Comparison of decompositions.* **Lemma 5′.** Let β^{(k)} ∈ ℓ¹(ℤ), α = Σ_kβ^{(k)}, and let M_0 be the maximum of the norms ‖(S−w_k)^{m_k}β^{(k)}‖_2, ‖β^{(k)}‖_{2m_k+2}. Then N(α)+‖v‖_2² ≤ C_κ(M_0²+M_0⁶).
*Proof.* z_k and v depend linearly on α. For l ≠ k the multiplier ϑ_k vanishes near ω_l, so ϑ_k(φ) = q(φ)(e^{iφ}−w_l)^{m_l} with smooth q, and the contribution of β^{(l)} to z_k has all L^p norms, 2 ≤ p ≤ ∞, and all norms of derivatives ≤ C_κ‖(S−w_l)^{m_l}β^{(l)}‖_2. The same holds for its contribution to v, for every l, because 1−Σϑ_k vanishes near ω_l. The contribution of β^{(k)} to z_k has the L^p norm ≤ C‖β^{(k)}‖_p, and its derivative of order m_k has the L² norm ≤ C‖(S−w_k)^{m_k}β^{(k)}‖_2, since ξ^{m}ϑ(ξ/κ)/(e^{i(ω_k+ξ)}−w_k)^m is bounded. ∎

(⇒) Let Z(f_0) < ∞. Then w > 0 a.e., so α_n → 0 by R, and Z(f_{n_0}) < ∞ for all n_0. Take κ, δ from Proposition 5 and n_0 with |α_n| ≤ δ for n ≥ n_0; for n > n_0 let α^{(n)} = α on [n_0,n) and 0 elsewhere. H(α^{(n)}) = Σ_kh(α^{(n)}_k,…,α^{(n)}_{k+M}) differs from Σ_{n_0≤k<n−M}h(α_k,…,α_{k+M}) ≤ Z(f_{n_0}) by at most 2M bounded terms. So N(α^{(n)})+‖v^{(n)}‖_2² ≤ C by (6.1). As n → ∞, α^{(n)} → α' := α1_{[n_0,∞)} boundedly and pointwise; z_k^{(n)} and its derivatives converge pointwise to those of z_k, and v^{(n)} → v pointwise ((4.1) is a convolution with a rapidly decreasing kernel). By Fatou's lemma z_k^{(m_k)} ∈ L², z_k ∈ L^{2m_k+2}, v ∈ ℓ². Put β^{(k)}_n = z_k(n)e^{iω_kn}. Then β^{(k)} ∈ ℓ^{2m_k+2}, and |((S−w_k)^{m_k}β^{(k)})_n| = |Δ^{m_k}z_k(n)| ≤ ∫_n^{n+m_k}|z_k^{(m_k)}|dt·C is in ℓ². Now α = Σβ^{(k)}+v+(α−α'), and the last two sequences are in ℓ²; add them to β^{(1)}.

(⇐) Let α = Σβ^{(k)} as in the theorem. Then α_n → 0. Choose n_0 with |α_n| ≤ ½ for n ≥ n_0, and let α^{(n)}, β^{(k,n)} be the restrictions to [n_0,n), extended by 0. ‖(S−w_k)^{m_k}β^{(k,n)}‖_2 is bounded in n: apart from at most 4 bounded terms near n_0 and n the entries are those of (S−w_k)^{m_k}β^{(k)}. By Lemma 5′ and the upper bound in (6.1), sup_nH(α^{(n)}) < ∞. Let γ^{(n)} = α on [0,n), 0 on [n,∞), with the Schur functions f_0^{(n)}. By (7.1) (with f_n^{(n)} = 0) Z(f_0^{(n)}) = Σ_{0≤k<n}h(γ^{(n)}_k,…,γ^{(n)}_{k+M}), which differs from H(α^{(n)}) by boundedly many bounded terms. So Z(f_0^{(n)}) ≤ C. f_0^{(n)} → f_0 locally uniformly in the disc and |f_0^{(n)}| ≤ 1; so (f_0^{(n)})^j → f_0^j weakly in L²(V dm) for every j, and Z(f) = Σ_{j≥1}j^{−1}∫V|f|^{2j}dm is lower semicontinuous: Z(f_0) ≤ liminf Z(f_0^{(n)}) < ∞. ∎

*Remark.* For given α one may take β^{(k)}_n = e^{iω_kn}z_k(n) for n large: if some decomposition exists, this one has the required properties (Lemma 5′ and Fatou), with α−Σβ^{(k)} ∈ ℓ².

---

## 8. The Geronimus relations

From now on A is as in Theorem D and V(θ) = 4sin²θ·A(2cos θ). V is even, so a = V. Its zeros are the ω ∈ Ω, of order 2m_ω, and 0 and π, of order 2, because A(±2) ≠ 0 (so m_0 = m_π = 1). Hence Sections 3–6 apply to this V; the critical frequencies are Ω ∪ {0,π}. All α are real now. For ‖α‖_∞ < 1 let Γ(α) be the sequence

(8.1) Γ(α)_{2m} = 2{[(1−α_{2m−3})(1−α_{2m−2}²)(1+α_{2m−1})]^{1/2}−1}, Γ(α)_{2m+1} = (1−α_{2m−1})α_{2m}−(1+α_{2m−1})α_{2m−2}.

Its Taylor series is Γ = Γ_1+Γ_2+Γ_3+…, Γ_1(α)_j = α_{j−1}−α_{j−3}, i.e. Γ_1 = s(D) with s(φ) = e^{−iφ}−e^{−3iφ} = 2i sin φ e^{−2iφ}, |s(φ)|²A(2cos φ) = V(φ);
Γ_2(α,α)_j = −α_{j−2}²−¼(α_{j−1}+α_{j−3})² for even j, Γ_2(α,α)_j = −α_{j−2}(α_{j−1}+α_{j−3}) for odd j.
Γ_i is an i-linear symmetric map of finite range that commutes with S². For the bilinear map Γ_2 one has

(8.2) Γ_2(e^{iφ·},e^{iφ'·})_j = ⅛s(φ)s(φ')[cot(φ/2)cot(φ'/2)+(−1)^jtan(φ/2)tan(φ'/2)]e^{i(φ+φ')j}.

(The left side is −e^{i(φ+φ')(j−2)} times 1+cos φcos φ' for even j and cos φ+cos φ' for odd j, that is times ½(1+cos φ)(1+cos φ')+½(−1)^j(1−cos φ)(1−cos φ'); and s(φ)s(φ') = −4sin φ sin φ'e^{−2i(φ+φ')}, (1±cos φ)/sin φ = cot(φ/2), tan(φ/2).)

H_A(x) is a sum of densities of finite range, real-analytic for small x, so it is defined and smooth on {x ∈ ℓ¹: ‖x‖_∞ < 1}. By [NPVY] its quadratic part is Q_A(x) = ½⟨A(J_0)x,x⟩ = (1/4π)∫A(2cos φ)|x̂(φ)|²dφ.

**Lemma 6.** For real α ∈ ℓ¹(ℤ) with ‖α‖_∞ ≤ ½ and ‖Γ(α)‖_∞ < 1, H_A(Γ(α)) = ½H(α).

*Proof.* By continuity we may assume that α has finite support. Let z ≠ 0 and let (Φ_n,Ψ_n) solve Φ_{n+1} = ρ_n^{−1}(zΦ_n−α_nΨ_n), Ψ_{n+1} = ρ_n^{−1}(Ψ_n−α_nzΦ_n). Put u_m = z^{−m}(1−α_{2m−1})^{−1/2}(Φ_{2m}+Ψ_{2m}). *Claim:* with p_m = 1+½Γ(α)_{2m}, q_m = Γ(α)_{2m+1},

(8.3) p_{m+1}u_{m+1}+q_mu_m+p_mu_{m−1} = (z+z^{−1})u_m.

Write Φ, Ψ for Φ_{2m}, Ψ_{2m} and b = α_{2m}, c = α_{2m+1}, a' = α_{2m−1}, b' = α_{2m−2}. Since Φ_{2m+2}+Ψ_{2m+2} = ((1−c)/(1+c))^{1/2}(zΦ_{2m+1}+Ψ_{2m+1}), one gets p_{m+1}u_{m+1} = z^{−m}(1−a')^{1/2}[zΦ+z^{−1}Ψ−b(Φ+Ψ)]. The inverse recursion is Φ_n = (Φ_{n+1}+α_nΨ_{n+1})/(zρ_n), Ψ_n = (α_nΦ_{n+1}+Ψ_{n+1})/ρ_n; it gives p_mu_{m−1} = z^{−m}(1−a')^{−1/2}[z^{−1}(Φ+a'Ψ)+z(a'Φ+Ψ)+b'(1+a')(Φ+Ψ)]. Finally q_mu_m = z^{−m}(1−a')^{−1/2}[(1−a')b−(1+a')b'](Φ+Ψ). In the sum the terms with b and b' cancel, and z^m(1−a')^{1/2} times the sum is (1−a')(zΦ+z^{−1}Ψ)+z^{−1}(Φ+a'Ψ)+z(a'Φ+Ψ) = (z+z^{−1})(Φ+Ψ). This is (8.3).
Let (Φ_n,Ψ_n) = (0,1) near −∞. Then u_m = z^{−m} near −∞, and near +∞ Ψ_n = 𝔞(z) is constant, Φ_n = 𝔟(z)z^n, so u_m = 𝔞z^{−m}+𝔟z^m. So 𝔞 is the function of SR for x = Γ(α). 𝔞 is a polynomial, and |Ψ_{n+1}|²−|Φ_{n+1}|² = |Ψ_n|²−|z|²|Φ_n|² (α real) shows |Ψ_n| > |Φ_n| for |z| ≤ 1, so 𝔞 has no zeros in the closed disc. By SR, H_A(Γ(α)) = (1/2π)∫V log|𝔞|dφ. Finally |𝔞| = |g_{−∞}| on |z| = 1: 𝔞 is the entry (2,2) of the product M_L⋯M_{−L}, M_n = ρ_n^{−1}[[z,−α_n],[−α_nz,1]], and g_{−∞} that of M'_{−L}⋯M'_L, M'_n = ρ_n^{−1}[[z,α_n],[α_nz,1]] (see (3.2)); M_n^T = E^{−1}M'_nE with E = diag(1,−z), so (M_L⋯M_{−L})^T = E^{−1}(M'_{−L}⋯M'_L)E has the same diagonal entries. Hence H_A(Γ(α)) = ½∫V·2log|g_{−∞}|dm = ½H(α). ∎

---

## 9. The two-sided inequality on the line

Fix κ_1 > 0 such that A(2cos φ) ≥ c_A > 0 for dist(φ,πℤ) ≤ 4κ_1 and that every sum s of at most 4 elements of Ω satisfies s ∈ πℤ or dist(s,πℤ) ≥ 16κ_1. (In particular dist(ω,πℤ) ≥ 16κ_1 for ω ∈ Ω.) Let ψ, ψ̃ be smooth, even, π-periodic functions with values in [0,1]; ψ = 1 for dist(φ,πℤ) ≤ κ_1/2, ψ = 0 for dist(φ,πℤ) ≥ κ_1; ψ̃ = 1 for dist(φ,πℤ) ≤ 2κ_1, ψ̃ = 0 for dist(φ,πℤ) ≥ 4κ_1. In Section 4 (for V = 4sin²θA(2cos θ)) take κ_0 ≤ κ_1/8. Let 𝓛 be the set of the real α ∈ ℓ¹(ℤ) with α̂(φ) = 0 for dist(φ,πℤ) ≤ κ_1/2. For α ∈ 𝓛 the components z_0, z_π of (4.1) vanish, and only z_ω, ω ∈ Ω, occur; z_{−ω} is the conjugate of z_ω.

**Lemma 7 (splitting).** There are δ_1 > 0 and C such that for every real x ∈ ℓ¹(ℤ) with ‖x‖_∞ ≤ δ_1 there are α ∈ 𝓛 and a real r ∈ ℓ¹ with x = Γ(α)+r, r̂(φ) = 0 for dist(φ,πℤ) ≥ κ_1, ‖α‖_∞+‖r‖_∞ ≤ C‖x‖_∞. They are given by

(9.1) y = x−Γ(α)+Γ_1(α), α = ℛy, r = ψ(D)y, ℛ = ((1−ψ)/s)(D).

The construction also works for bounded x with ‖x‖_∞ ≤ δ_1, and if x^{(n)} → x pointwise, ‖x^{(n)}‖_∞ ≤ δ_1, then α^{(n)} → α and r^{(n)} → r pointwise.
*Proof.* (1−ψ)/s is smooth, its value at −φ is the conjugate of that at φ; so ℛ and ψ(D) are convolutions with real rapidly decreasing kernels. Γ_{≥2} = Γ−Γ_1 satisfies ‖Γ_{≥2}(α)−Γ_{≥2}(α')‖ ≤ C(‖α‖_∞+‖α'‖_∞)‖α−α'‖ in ℓ^∞ and in ℓ¹. So for small δ_1, α ↦ ℛ(x−Γ_{≥2}(α)) is a contraction with the factor ½ of the ball ‖α‖_∞ ≤ 2‖ℛ‖_{∞→∞}‖x‖_∞, also in the ℓ¹ norm. The fixed point satisfies Γ_1α = (1−ψ)(D)y, so Γ(α)+r = Γ_1α+Γ_{≥2}(α)+ψ(D)y = y+Γ_{≥2}(α) = x. Every iterate depends continuously on x for bounded pointwise convergence, and the iteration converges uniformly. ∎

For α ∈ 𝓛, ‖α‖_∞ ≤ ½·(small), let 𝒢(α) = ∇H_A(Γ(α)), i.e. 𝒢(α)_j = (∂H_A/∂x_j)(Γ(α)). This is a real-analytic map of finite range, commuting with S²; let 𝒢 = 𝒢_1+𝒢_2+… be its Taylor series. 𝒢_1 = A(2cos D)Γ_1, with the symbol A(2cos φ)s(φ).

**Lemma 8.** There is δ_2 > 0 such that for α ∈ 𝓛, ‖α‖_∞ ≤ δ ≤ δ_2, with N = N(α) and v from (4.1),

(9.2) ‖𝒢(α)‖_2 ≤ C_κ(N+‖v‖_2²)^{1/2}, ‖ψ̃(D)(𝒢(α)−𝒢_1(α))‖_2 ≤ C_κδ(N+‖v‖_2²)^{1/2}.

*Proof.* *Step 1: relations for the symbols.* ⟨x,y⟩ = Σx_jy_j is the real pairing and * the adjoint with respect to it. Differentiate Lemma 6 in the direction β (real, finitely supported): ⟨𝒢(α),Γ'(α)β⟩ = ½⟨∇H(α),β⟩, Γ'(α)β = Γ_1β+2Γ_2(α,β)+3Γ_3(α,α,β)+…. H has only terms of even degree, so ½∇H has the terms V(D)α, ½∇T_4(α) of degrees 1 and 3 and no term of degree 2. Hence

(9.3) Γ_1*𝒢_2(α) = −2Γ_2(α,·)*𝒢_1(α), (9.4) Γ_1*𝒢_3(α) = ½∇T_4(α)−2Γ_2(α,·)*𝒢_2(α)−3Γ_3(α,α,·)*𝒢_1(α).

These are identities between polynomial maps of finite range, so they hold for all bounded α, also after polarization for complex exponentials. A bilinear map B of finite range that commutes with S² acts by B(e^{iφ_1·},e^{iφ_2·})_j = Σ_{σ∈{0,π}}b^σ(φ_1,φ_2)e^{i(φ_1+φ_2+σ)j} with trigonometric polynomials b^σ; the same for trilinear maps. Let g_2^σ, g_3^σ belong to 𝒢_2, 𝒢_3. Since 𝒢_1 has the symbol A(2cos φ)s(φ), (9.3) gives, with \bar s the symbol of Γ_1*,

(9.5) \bar s(φ_1+φ_2+σ)g_2^σ(φ_1,φ_2) = A(2cos φ_1)e_1^σ(φ_1,φ_2)+A(2cos φ_2)e_2^σ(φ_1,φ_2), e_1^σ, e_2^σ trigonometric polynomials.

*Step 2: g_2 near critical pairs.* Let φ_j = ω_j+ξ_j, ω_j ∈ Ω, of orders m_1, m_2. A(2cos φ_j) = ξ_j^{2m_j}·(analytic). *Claim:* g_2^σ = ξ_1^{m_1}f_1+ξ_2^{m_2}f_2 near ξ = 0 with analytic f_1, f_2. If ω_1+ω_2+σ ∉ πℤ, then \bar s ≠ 0 near the point and the claim follows from (9.5) (even with exponents 2m_j). If ω_1+ω_2+σ ∈ πℤ, then \bar s = (ξ_1+ξ_2)·(unit), so (ξ_1+ξ_2)g = ξ_1^{2m_1}b_1+ξ_2^{2m_2}b_2 with g = g_2^σ and analytic b_1, b_2. Let g = Σg_{ij}ξ_1^iξ_2^j. We must show g_{ij} = 0 for i < m_1, j < m_2. The coefficient of ξ_1^iξ_2^j on the left is g_{i−1,j}+g_{i,j−1}, and it is 0 if i < 2m_1 and j < 2m_2. From (1,0): g_{00} = 0. If m_1 = 2: (2,0) gives g_{10} = 0. If m_2 = 2: (0,2) gives g_{01} = 0. If m_1 = m_2 = 2: (3,0) gives g_{20} = 0 and then (2,1) gives g_{11} = 0. This proves the claim.

*Step 3: g_3 at resonant critical triples.* Let ω_1, ω_2, ω_3 ∈ Ω, ω_1+ω_2+ω_3+σ ∈ πℤ. *Claim:* g_3^σ(ω_1,ω_2,ω_3) = 0. Put φ_j = ω_j+ξ_j, φ = φ_1+φ_2+φ_3+σ. On the left of (9.4) the symbol is \bar s(φ)g_3^σ, \bar s(φ) = (ξ_1+ξ_2+ξ_3)·(unit). We show that the symbol of the right side is O(|ξ|²); then g_3^σ(ω_1,ω_2,ω_3) = 0.
The last term of (9.4) contains a factor A(2cos φ_j) = O(ξ_j²). In the second term 𝒢_2 is applied to two of the exponentials, with φ_i, φ_j, and produces the frequencies χ = φ_i+φ_j+σ'; then 2Γ_2(α,·)* with the third one, φ_l, produces φ = χ+φ_l+σ''. Since φ is near πℤ and φ_l is near ω_l ∉ πℤ, χ is not near πℤ, so \bar s(χ) ≠ 0, and by (9.5) g_2^{σ'}(φ_i,φ_j) = O(ξ_i²+ξ_j²). The first term occurs only for σ = 0 (T_4 commutes with S). For real sequences ⟨∇T_4(α),β⟩ = 4T_4(α,α,α,β), and the symbol of ½∇T_4 is the mean over the permutations of (φ_1,φ_2,φ_3) of 2τ_4(φ_1,−φ_2,φ_3,φ_1+φ_2+φ_3) (a factor e^{iφn} in a conjugated argument of T_4 has the frequency −φ). Here ω_1, −ω_2, ω_3 ∈ Ω and φ_4 = φ_1+φ_2+φ_3 is near 0 or π: a quadruple of critical frequencies of V with ω_4 ≠ ω_1, ω_3. So ω_1−ω_4 ∉ 2πℤ and ω_1+ω_2 ≡ ω_4−ω_3 ∉ 2πℤ: this is case (i) of the proof of Lemma 3, and τ_4 = O(ξ_1²+ξ_2²+ξ_3²+(ξ_1+ξ_2+ξ_3)²). This proves the claim.

*Step 4: estimates.* Let α = X+v as in (4.1). *Degree 1:* ‖𝒢_1(α)‖_2² = (1/2π)∫A(2cos φ)²|s|²|α̂|²dφ ≤ CQ(α) ≤ C(N+‖v‖_2²). *Degree 2:* the terms with v are ≤ Cδ‖v‖_2, and by Step 2, (4.3) for maps, and ‖z_1^{(m_1)}z_2‖_2 ≤ δN^{1/2} (Lemma 2), ‖𝒢_2(X)‖_2 ≤ CδN^{1/2}. *Degree 3:* the terms with v are ≤ Cδ²‖v‖_2; ‖𝒢_3(X)‖_2 ≤ C‖X‖_6³ ≤ CN^{1/2}. In ψ̃(D)𝒢_3(X) only the triples with ω_1+ω_2+ω_3+σ ∈ πℤ occur, because the output of the others has frequencies at distance ≥ 16κ_1−3κ > 4κ_1 from πℤ; by Step 3 their symbols are Σξ_je_j(ξ), and ‖z'zz‖_2 ≤ 2δN^{1/2}, so ‖ψ̃(D)𝒢_3(X)‖_2 ≤ CδN^{1/2}. *Degree ≥ 4:* pointwise |𝒢_{≥4}(α)_j| ≤ CΣ_{|i|≤C}|α_{j+i}|⁴, and ‖α‖_8⁴ ≤ C(δN^{1/2}+δ³‖v‖_2) as in Lemma 2. ∎

**Proposition 9.** There are κ, δ, c > 0 and C such that for all real x ∈ ℓ¹(ℤ) with ‖x‖_∞ ≤ δ, with α, r from Lemma 7 and N = N(α), v from (4.1),

(9.6) c(N+‖v‖_2²+‖r‖_2²) ≤ H_A(x) ≤ C(N+‖v‖_2²+‖r‖_2²).

Moreover, for each fixed κ there are δ_3 > 0 and C with

(9.7) H_A(Γ(α)+r) ≤ C(N(α)+‖v‖_2²+‖r‖_2²) for all α ∈ 𝓛 and all real r ∈ ℓ¹ with ‖α‖_∞, ‖r‖_∞ ≤ δ_3.

*Proof.* The second derivative of H_A at w is a band matrix with entries that are analytic functions of w, and at w = 0 it is A(J_0). So by Taylor's formula, for small w = Γ(α) and r,

(9.8) H_A(Γ(α)+r) = ½H(α)+⟨𝒢(α),r⟩+Q_A(r)+O((‖α‖_∞+‖r‖_∞)‖r‖_2²).

(9.7) follows from the upper bound in (6.1) and the first part of (9.2). For x as in Lemma 7, r̂ is supported in dist(φ,πℤ) ≤ κ_1, so Q_A(r) ≥ ½c_A‖r‖_2² and ⟨𝒢(α)−𝒢_1(α),r⟩ = ⟨ψ̃(D)(𝒢(α)−𝒢_1(α)),r⟩. With y from (9.1), Γ_1α = (1−ψ)(D)y and r = ψ(D)y, so ⟨𝒢_1(α),r⟩ = (1/2π)∫A(2cos φ)ψ(1−ψ)|ŷ|²dφ ≥ 0. By (6.1) (κ as in Proposition 5, δ small) and (9.2),
 H_A(x) ≥ (c/2)(N+‖v‖_2²)+½c_A‖r‖_2²−C_κδ(N+‖v‖_2²)^{1/2}‖r‖_2−Cδ‖r‖_2²,
and the lower bound follows for small δ. The upper bound is (9.7). ∎

---

## 10. Proof of Theorems D and D′

**Lemma 10.** If ζ is finitely supported on ℤ, Δζ_n = ζ_{n+1}−ζ_n, then ‖Δζ‖_3² ≤ 2‖ζ‖_6‖Δ²ζ‖_2. If ζ is a sequence on ℕ_0 with ζ ∈ ℓ⁶ and Δ²ζ ∈ ℓ², then Δζ ∈ ℓ³.
*Proof.* With f(w) = |w|w, |f(w)−f(w')| ≤ (|w|+|w'|)|w−w'|: Σ|Δζ_n|³ = ReΣ\overline{f(Δζ_n)}(ζ_{n+1}−ζ_n) ≤ Σ|ζ_n|(|Δζ_{n−1}|+|Δζ_n|)|Δ²ζ_{n−1}| ≤ 2‖ζ‖_6‖Δζ‖_3‖Δ²ζ‖_2. For the second statement apply this to ζ1_{[0,n)}, whose second differences are those of ζ up to at most 4 bounded terms, and let n → ∞. ∎

*Consequence.* Let ξ^{(ω)} be as in Theorem D, or truncations ξ^{(ω)}1_{[2n_0,2n)} of such sequences. Apply Lemma 10 to ζ_j = e^{−iωj}ξ^{(ω)}_j: (S−e^{iω})ξ^{(ω)} is in ℓ³ (in ℓ² if m_ω = 1), and for the truncations the norms are bounded uniformly in n. If e ∈ ℓ³ and ξ ∈ ℓ⁶, then eξ ∈ ℓ². We write O(ℓ^p) for sequences with a norm in ℓ^p that is bounded uniformly in n. For every polynomial (or symbol with a rapidly decreasing kernel) q

(10.1) q(S)ξ^{(ω)} = q(e^{iω})ξ^{(ω)}+O(ℓ³), because q(e^{iφ})−q(e^{iω}) = (e^{iφ}−e^{iω})·(smooth).

**Proof of Theorem D, "⇒".** Let Λ_A(J) < ∞. By De, x = dj → 0. Take κ, δ from Proposition 9 and n_0 with |x_j| ≤ δ for j ≥ 2n_0. By TR and (9.6), N(α^{(n)})+‖v^{(n)}‖_2²+‖r^{(n)}‖_2² ≤ C, where α^{(n)}, r^{(n)} belong to x^{(n)}. As n → ∞, x^{(n)} → x' := x1_{j≥2n_0} pointwise, α^{(n)} → α, r^{(n)} → r pointwise (Lemma 7), and also the functions in (4.1) converge pointwise, with all derivatives. By Fatou's lemma x' = Γ(α)+r, α = X+v, X_n = Σ_{ω∈Ω}z_ω(n)e^{iωn}, with z_ω^{(m_ω)} ∈ L², z_ω ∈ L^{2m_ω+2}, v, r ∈ ℓ², everything bounded.
Put ξ^{(ω)} = Γ_1(z_ωe^{iω·}). As in the proof of Theorem C, (S−e^{iω})^{m_ω}ξ^{(ω)} ∈ ℓ² and ξ^{(ω)} ∈ ℓ^{2m_ω+2}; ξ^{(−ω)} is the conjugate of ξ^{(ω)}. Now Γ_1v, Γ_2(X,v), Γ_2(v,v) ∈ ℓ², and |Γ_{≥3}(α)_j| ≤ CΣ_{i=1}^3|α_{j−i}|³ ∈ ℓ². So x' = Σ_ωξ^{(ω)}+Γ_2(X,X)+ℓ². By (10.1) for the sequences z_ω(·)e^{iω·}, ξ^{(ω)} = s(ω)z_ωe^{iω·}+ℓ³, and shifts of z_ωe^{iω·} are multiples of it up to ℓ³; so with (8.2) and ℓ³·ℓ⁶ ⊂ ℓ²

(10.2) Γ_2(X,X)_j = Σ_{ω,ω'∈Ω}⅛[cot(ω/2)cot(ω'/2)+(−1)^jtan(ω/2)tan(ω'/2)]ξ^{(ω)}_jξ^{(ω')}_j+ℓ² = B(ξ)_j+ℓ².

Hence x = Σξ^{(ω)}+B(ξ)+ρ, ρ ∈ ℓ² (x−x' has finite support).

**"⇐".** Let x = dj = Σξ^{(ω)}+B(ξ)+ρ as in the theorem. Then x_j → 0, so p_n → 1, q_n → 0. Fix κ (from Proposition 5) and let n_0 be large, n > n_0, ξ^{(ω,n)} = ξ^{(ω)}1_{[2n_0,2n)}, ρ^{(n)} = ρ1_{[2n_0,2n)}. Since B acts pointwise, x^{(n)} = Σ_ωξ^{(ω,n)}+B(ξ^{(·,n)})+ρ^{(n)}. The norms ‖(S−e^{iω})^{m_ω}ξ^{(ω,n)}‖_2, ‖ξ^{(ω,n)}‖_{2m_ω+2}, ‖ρ^{(n)}‖_2 are bounded in n, and all sup norms are small if n_0 is large. Put η^{(ω)} = ℛξ^{(ω,n)}, α = Σ_ωη^{(ω)} (they depend on n). Then α ∈ 𝓛, ‖α‖_∞ is small, and:
- Γ_1α = Σ(1−ψ)(D)ξ^{(ω,n)} = Σξ^{(ω,n)}+O(ℓ²), since ψ vanishes near ω, so that ‖ψ(D)ξ^{(ω,n)}‖_2 ≤ C‖(S−e^{iω})^{m_ω}ξ^{(ω,n)}‖_2;
- η^{(ω)} = s(ω)^{−1}ξ^{(ω,n)}+O(ℓ³) by (10.1) (ψ(ω) = 0), and so Γ_2(α,α) = B(ξ^{(·,n)})+O(ℓ²) as in (10.2);
- Γ_{≥3}(α) = O(ℓ²), because α = O(ℓ⁶).
So x^{(n)} = Γ(α)+r^{(n)} with ‖r^{(n)}‖_2 ≤ C and small ‖r^{(n)}‖_∞. The η^{(ω)} satisfy ‖(S−e^{iω})^{m_ω}η^{(ω)}‖_2+‖η^{(ω)}‖_{2m_ω+2} ≤ C, so N(α)+‖v‖_2² ≤ C by Lemma 5′. By (9.7), H_A(x^{(n)}) ≤ C for all n, and Λ_A(J) < ∞ by TR. ∎

**Proof of Theorem D′.** In both directions we use: if y^{(ω)}, ω ∈ Ω, satisfy (S−e^{iω})^{m_ω}y^{(ω)} ∈ ℓ², y^{(ω)} ∈ ℓ^{2m_ω+2}, y^{(−ω)} = conjugate of y^{(ω)}, and x = Σ_ωy^{(ω)}+e with a real e ∈ ℓ³ ∩ ℓ^∞, then B(x) (local form) = B(y)+ℓ². Indeed ℓ_ω(S)x = Σ_{ω'}ℓ_ω(e^{iω'})y^{(ω')}+ℓ³ = y^{(ω)}+ℓ³ by (10.1), and products of ℓ³ with ℓ⁶ or with bounded ℓ³ sequences are in ℓ².
"⇒": By Theorem D x = Σξ^{(ω)}+B(ξ)+ρ. B(ξ) ∈ ℓ³ because ξ^{(ω)} ∈ ℓ⁶. So x ∈ ℓ⁶, B(x) = B(ξ)+ℓ², and x−B(x) = Σξ^{(ω)}+ℓ². b_A(S)ξ^{(ω)} ∈ ℓ². b_2(S)ξ^{(ω)} ∈ ℓ² if m_ω = 2, and ∈ ℓ⁴ if m_ω = 1.
"⇐": Let the three conditions hold and y = x−B(x); B(x) ∈ ℓ³∩ℓ^∞, y ∈ ℓ⁶. (dj ∈ ℓ⁶ gives x_j → 0.) The polynomials b_A(z)/(z−e^{iω})^{m_ω}, ω ∈ Ω, have no common zero, so there are polynomials e_ω with Σ_ωe_ω(z)b_A(z)/(z−e^{iω})^{m_ω} = 1. Let y^{(ω)} = e_ω(S)[b_A/(·−e^{iω})^{m_ω}](S)y. Then y = Σy^{(ω)}, (S−e^{iω})^{m_ω}y^{(ω)} = e_ω(S)b_A(S)y ∈ ℓ², y^{(ω)} ∈ ℓ⁶, and if m_ω = 1, b_2 divides b_A/(z−e^{iω}), so y^{(ω)} ∈ ℓ⁴. Replacing y^{(ω)} by half the sum of y^{(ω)} and the conjugate of y^{(−ω)} we may assume the reality condition (y is real). Now x = Σy^{(ω)}+B(x) with B(x) ∈ ℓ³, so B(x) = B((y^{(ω)}))+ℓ², and Theorem D gives Λ_A(J) < ∞. ∎

*If all zeros are double:* b_2 = 1, and the third condition says dj−B(dj) ∈ ℓ⁴; as dj ∈ ℓ⁶, B(dj) ∈ ℓ³ ⊂ ℓ⁴, so dj ∈ ℓ⁴, B(dj) ∈ ℓ², and the second one is (r2). Conversely (r2) and dj ∈ ℓ⁴ imply the three conditions.

**Proof of Corollary 1.** On the sheet, Λ_A(J(α)) < ∞ iff ∫W_Alog w dθ > −∞, W_A(θ) = A(2cos θ)sin²θ. The critical points are ±θ_k with m_k = ½μ(2cos θ_k) ≤ 2 and 0, π with multiplicity 1. W_A is comparable with ∏(1−cos(θ−θ_k))^{m_k}, so this is Theorem C. ∎

**Proof of Corollary 2.** Let c = cos θ, s = sin θ, Ω = {±θ}. Take ℓ_θ(z) = (z−e^{−iθ})/(2is), ℓ_{−θ}(z) = −(z−e^{iθ})/(2is). For real x, Im(ℓ_θ(S)x)_j = −(x_{j+1}−cx_j)/(2s). The sums in (1.1) are 2i cot(θ/2)Im ξ^{(θ)}_j and 2i tan(θ/2)Im ξ^{(θ)}_j, and cot(θ/2) = (1+c)/s, tan(θ/2) = (1−c)/s. So B(x)_j = −(8s⁴)^{−1}[(1+c)²+(−1)^j(1−c)²](x_{j+1}−cx_j)², the bracket is 2(1+c²) for even and 4c for odd j, and y = x−B(x) is the sequence of the corollary. b_A(z) = (z²−2cz+1)² = z⁴−4cz³+(4c²+2)z²−4cz+1. Since b_2 = b_A, Theorem D′ gives the claim.
For c = 0: y_{2n} = 2(p_n−1)+¼q_n², y_{2n+1} = q_n, and the condition is q_n+2q_{n+1}+q_{n+2} ∈ ℓ², 2(p_n+2p_{n+1}+p_{n+2}−4)+¼(q_n²+2q_{n+1}²+q_{n+2}²) ∈ ℓ², dj ∈ ℓ⁶. The first one and q ∈ ℓ⁶ give q_n+q_{n+1} ∈ ℓ³ (Lemma 10), so q_n²−q_{n+1}² ∈ ℓ², and the second one is p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ²: this is Theorem 8. ∎

---

## 11. Numerical checks (evidence only; no proof uses them)

- `code_A2/check_circle.py` (`check_circle.txt`): the kernel (3.8) against the quartic coefficient of H (6 digits, by extrapolation) and against (3.7) (machine precision); H_A(Γ(α)) = ½H(α) for a random real α and A = (x−0.7)⁴(x+0.4)² (13 digits).
- `code_A2/check_circle_scaling.py`: the limit (5.4) for one, two and three critical frequencies of multiplicity 2; the values of ε^{−5}H approach Σ_kD_k[|ζ_k|²∫χ''²+10|ζ_k|⁴∫χ²χ'²+2|ζ_k|⁶∫χ⁶] (so there seems to be equality in Lemma 4).
- `code_A2/check_correction.py`: for waves of amplitude ε and length 1/ε at the zeros of A = (x−1.1)⁴, (x−1.1)⁴(x+0.5)⁴ and x⁴, H_A is of order ε³ without the correction B and of order ε⁵ with it.

## 12. Scope and literature

*What is settled.* All A with A(±2) ≠ 0 and zeros of multiplicity ≤ 4 in (−2,2), all J ∈ 𝒥. This contains Theorem 8 of the sheet, Theorem 2 of the sheet for A(±2) ≠ 0, and it proves for these A and all J ∈ 𝒥 what the sheet suggests in "What remains" (i): dj has to be replaced in (r2) by dj plus a quadratic correction. On the circle Theorem C contains Theorem 9 of the sheet (critical points 0, π with multiplicities 2, 1) and Theorem 4 (all multiplicities 1).
*What is not covered.* (1) Zeros at ±2: then 0 or π is a critical frequency of V with m ≥ 3 on the circle, and the part r of dj no longer decouples. (2) Multiplicity ≥ 6: then products of three waves are not in ℓ², cubic corrections are needed (the term 𝒩_3 of the sheet), and the effective energy at a single zero is the next NLS integral, whose coercivity (in a form that is stable under localization) I have not studied. In case (ii) of Lemma 3 and for the quartic term nothing changes, but the sextic terms with two derivatives have no obvious sign.
*The opposite direction* (no finite set of local conditions): false for all weights covered here, by Theorem D′.
*Literature.* The question on the circle: B. Simon (OPUC 1, §2.8), modified by M. Lukic (Constr. Approx. 38 (2013)). Known before for multiplicities (1,…,1) (Theorem 4 of the sheet; Simon, Simon–Zlatoš for one and two points), (2) for one point (Simon–Zlatoš), (2,1) at opposite points (Theorem 9 of the sheet; Breuer–Simon–Zeitouni for one half and real α); counterexamples with multiplicity 3 (Yan 2026; Theorem 10 of the sheet). The method of test sequences (Lemma 4) is that of the recorded proof of Theorems 2 and 4, which goes back to an idea of Lukic (2016). The density |z''|²+6|z|²|z'|²+((|z|²)')²+2|z|⁶, which appears here for m = 2, is that of a known conserved energy of the defocusing nonlinear Schrödinger equation. (A 2026 preprint that claimed the modified conjecture for all multiplicities was withdrawn by its author; it is not used.) The Geronimus relations are classical. New as far as I can tell: the closed symbol (3.7) in this use, Theorem C for general points and multiplicities ≤ 2, Lemma 8 and Theorems D, D′.

## 13. Steps an auditor should attack hardest

1. Lemma 1: the bookkeeping of the triples with n_1 = n or n_3 = n, and the symmetrization to (s_{12}+s_{34})(s_{14}+s_{32}).
2. Lemma 3 (ii): both differences a(φ_1)−a(φ_2) and a(φ_3)−a(φ_4) are divisible by d; the powers of N and δ for mixed orders (m_1,m_3) = (1,2).
3. Lemma 4: (5.4), in particular the coefficient −¼, and that no term of order ε³, ε⁴ survives.
4. Proposition 5 (c): v is orthogonal to the slow part at critical sums; (d): completing the square; (f): K_1-components in the sextic terms.
5. Lemma 6: identity (8.3); 𝔞 has no zeros in the disc.
6. Lemma 8: the relations (9.3), (9.4), and Steps 2, 3 (division by the simple zero of \bar s at 0 and π).
7. Proposition 9: ⟨𝒢_1(α),r⟩ ≥ 0.
8. Theorem D, "⇐": the uniform bounds for the truncated sequences.

---

## Errata after the audit (22 December 2026)

No statement and no proof step needed a change. Fixes of the hostile audit (`audit_hostile_A2.md`, Section 5):
- **F1** (Section 12, credits). Known cases of Theorem C to be added: L. Golinskii, A. Zlatoš, Constr. Approx. 26 (2007), Theorem 1.4 (all multiplicities if α ∈ ℓ⁴); Z. Du, arXiv:2312.01323, Theorem 4.52 (multiplicities 2, 2 at opposite points if α ∈ ℓ⁶ and (S−1)α ∈ ℓ³). For one critical point of any order: J. Yan 2018 (one direction); the other direction is claimed by D. Piao, arXiv:2605.06722 (2026, unrefereed).
- **F2** (Section 9, before Lemma 8). Replace "‖α‖_∞ ≤ ½·(small)" by "‖α‖_∞ ≤ ½ and so small that ‖Γ(α)‖_∞ < 1".
- The status line "not yet audited" is outdated. In Lemma 4 there seems to be equality (numerically, to many digits, in both checks); the proof needs only "≥".
