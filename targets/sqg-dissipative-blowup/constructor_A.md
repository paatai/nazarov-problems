Curated by Paata Ivanisvili

# Constructor A — SQG with small supercritical dissipation: blow-up with a force in C^{1,ϵ} (problem N164)

Written 22 December 2026, from 03:10 PT; end time in MAIN_READY.txt.

**STATUS: PARTIAL. Theorem 1 (blow-up for the forced equation, all small α > 0) PROVED [claimed; audit pending], with Sections 6–8 of the unrefereed manuscript [S] as external input. The question of N164 (no force) stays OPEN.**
The plan of `SKETCH.md` for the unforced equation fails for every α > 0; the three places are in `KILLTESTS.md`. Theorem 1 is the analogue for SQG of the theorem of Córdoba, Martínez-Zoroa and Zheng on the hypodissipative Navier–Stokes equations with a force in C^{1,ε}. Not claimed: anything about f = 0; a value of α₀ or ϵ; a force that is smoother than C^{1,ϵ} at the singular time.

---

## 1. Claims

> **Setting.** 𝕋² = (ℝ/2πℤ)², Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂₂,∂₁), 𝒰 = ∇^⊥Λ^{−1} (zero on constants).
>
> **Theorem 1.** There are α₀, ϵ ∈ (0,1/4) such that for every α ∈ (0,α₀) and every κ > 0 there are T ∈ (0,1] and real functions, even in x,
> θ ∈ C^∞([0,T)×𝕋²), f ∈ C^∞([0,T)×𝕋²) ∩ C([0,T]; C^{1,ϵ}(𝕋²)), sup_{[0,T]}‖f(t)‖_{C^{1,ϵ}} ≤ κ,
> with θ_t + 𝒰θ·∇θ + Λ^{2α}θ = f on [0,T)×𝕋² and ∫₀^T‖∇θ(t)‖_∞dt = ∞.
> If the bound by κ is dropped, one can take θ(0,·) = 0.
>
> **Lemma R (unforced equation, reduction to finite cascades).** Let 0 < α < 1/2 and m ≥ 3. If every mean-zero θ₀ ∈ C^∞(𝕋²) has a global smooth solution of θ_t + 𝒰θ·∇θ + Λ^{2α}θ = 0, then for all A, T
> sup{‖θ(t)‖_{H^m} : 0 ≤ t ≤ T, θ₀ ∈ C^∞(𝕋²) of mean zero, ‖θ₀‖_{H^m} ≤ A} < ∞.

**Claim ledger.**

| id | claim | tag | where |
|---|---|---|---|
| T1 | Theorem 1 | [proved here, using (S1)–(S4); audit pending] | §§3–8, 9.1, 9.2 |
| P5 | one strip with a growing wave, a slowly varying linear flow and small dissipation, up to an error d_*^{16} | [proved here, using (S1)–(S4)] | §§3–5 |
| R | Lemma R | [proved; standard argument] | §9.5 |
| O | the plan of `SKETCH.md` fails for every α > 0 | [heuristic analysis of exponents, not a theorem] | `KILLTESTS.md` |

**External input.** [S] = L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026 (unrefereed; automated assistance disclosed by the author). Two complete readings in this project found no gap in it (`catalog/recheck/deep_check_N169_A.md`, `deep_check_N169_B.md`). Used as a black box: (S1) Section 6.1 and Lemma 6.1; (S2) Lemma 6.2, Remark 6.3 and (6.12)–(6.13); (S3) Section 7.1, Lemma 7.1, Corollary 7.3 and (7.18); (S4) Section 8, in particular Lemma 8.1. They are restated in Section 2. The proof of Proposition 3.1 below follows the proof of [S], Proposition 10.2, for one period; it is given in full.
Not used: the fixed point theorem of [S], its comparison lemmas, and its Sections 9, 12, 13. The main theorem of [S] is not used.

**Idea.** Strips of width δ_j → 0 and amplitude a_j, a_j/δ_j = H_j → ∞, are nested around the origin. In [S] every strip carries a slowly growing wave, whose velocity stretches the next strips. In [S] all strips are present at time 0, and with dissipation they would not survive. Here strip j is inserted by the force shortly before it is needed, when it is still wide, and its wave is inserted at the very end. All other errors are put into the force too, because each strip is an explicit approximate solution with relative error H_j^{−5}.

C, c > 0 denote constants that may change from line to line. They depend only on the profile b fixed in 2.2, unless other dependence is indicated (C_m: also on m).

---

## 2. Notation and facts from [S]

**2.1. Kernels.** On ℝ², 𝒰θ = k∗θ with k(z) = (z₂,−z₁)/(2π|z|³), and (−Δ)^αθ(z) = c_α p.v.∫(θ(z)−θ(z′))|z−z′|^{−2−2α}dz′, 0 < c_α ≤ Cα for α ≤ 1/4. 𝒰 commutes with rotations (𝒰[θ∘O^t] = O(𝒰θ)∘O^t for O ∈ SO(2)) and with dilations. On 𝕋² the kernel of 𝒰 is k plus a function that is smooth on |z| ≤ 3 (periodize, grouping opposite translates; [S], after (2.3)), and for θ supported in |z| ≤ 1, |z| ≤ π one has Λ^{2α}θ(z) = (−Δ_{ℝ²})^αθ(z) − c_αΣ_{n≠0}∫θ(z′)|z−z′+2πn|^{−2−2α}dz′.
If θ is even then 𝒰θ is odd and 𝒰θ(0) = 0.

**2.2. The shear.** Fix the profile of [S], (7.1): b ∈ C_c^∞(ℝ) even, 0 ≤ b ≤ 1, b = 1 on [−1,1], b = 0 outside [−1−ε₀,1+ε₀], ε₀ < 1 small and fixed, p := −b′ > 0 on (1,1+ε₀), φ := |p|^{1/2} smooth. E₊ := [1,1+ε₀], E := E₊∪(−E₊), 𝔧(y) := sign y. U := |D_y|^{−1}p is smooth and odd, U′(0) > 0, |U| ≥ c on E; (U(y),0) is the velocity of the scalar b(y).
Cylinder: 𝒞 = 𝕋×ℝ with coordinates (x,Y), 𝕋 = ℝ/2πℤ. For λ > 0 put ∇_λ = (λ∂_x,∂_Y), Δ_λ = λ²∂_x²+∂_Y², V_λ[q] := (−∂_Y,λ∂_x)(−Δ_λ)^{−1/2}q. In the variables (X,Y), x = λX, this is 𝒰 acting on functions that are 2π/λ-periodic in X. For q = q(Y) the second component V_{λ,2}[q] vanishes and V_{λ,1}[q] = −∂_Y|D_Y|^{−1}q. Always λ ∈ [λ_c/2,2λ_c], with λ_c from 2.5.

**2.3. Graphs (S1).** For Z: 𝕋×E → ℝ small in C¹ let θ_Z(x,y+Z(x,y)) = b(y), y ∈ E, extended by the constants 0, 1 in the gaps. Since φ is flat at the endpoints of E, θ_Z is as smooth as Z. If Z(−x,−y) = −Z(x,y) ("odd"), θ_Z is even. Let B ∈ ℝ, let Φ be a vector field on 𝕋×[−3,3], and let (A_Z,C_Z) be the vector field V_λ[θ_Z]+(BY,0)+Φ evaluated at (x,y+Z(x,y)). Put
(2.1) 𝓕(Z) := C_Z − λA_Z∂_xZ.
*If Z_s = 𝓕(Z)+F, then θ = θ_Z satisfies ∂_sθ + v·∇_λθ = Ξ with v = V_λ[θ_Z]+(BY,0)+Φ and Ξ(x,y+Z) = p(y)F/(1+Z_y).* Here v·∇_λθ = v₁λθ_x+v₂θ_Y.
Linearization ([S], Lemma 6.1): with T_Zq(x,y) = ∬G((x−x′)/λ, y−y′+Z(x,y)−Z(x′,y′))q(x′,y′)λ^{−1}dx′dy′, G(z) = 1/(2π|z|) (over the lift of 𝕋×E),
(2.2) 𝓕′(Z)f = λ∂_x(−A_Zf+T_Z(pf)) + (λ∂_xΦ₁+∂_YΦ₂)(x,y+Z)f.
For Z = 0, Φ = 0: 𝓕(0) = 0 and 𝓕′(0)f = 𝓛_{λ,B}f := λ∂_x(−(U+By)f+T₀(pf)). If Φ = (u₀(Y),0), still 𝓕(0) = 0.

**2.4. Estimates for the kernels (S2).** Let m ≥ 8, |B| ≤ 1, ‖Φ‖_{C^{m+2}} ≤ 1 and ‖Z‖_{C^{m+2}(𝕋×E)} ≤ ρ_m, ρ_m small. C^i and H^i without further indication are norms on 𝕋×E.
(a) A_Z−A₀ and T_Z−T₀ have expansions in multilinear translation invariant operators in Z. ‖A_Z−A₀‖_{C^{m+1}} ≤ C_m(‖Z‖_{C^{m+2}}), and ‖∂_x(T_Z−T₀)q‖ ≤ C_m‖Z‖_{C^{m+2}}‖q‖ in H^m, in L², in H^i_xL²_y (i ≤ m), and in the norm that takes only derivatives of total order ≤ m with at most j in y, for q with zero extension in the space ([S], (6.7), (6.10) and the sentences after it). All coefficients are Lipschitz in λ, and depend on Φ, B in the obvious way.
(b) The terms of first order in the harmonics ±1 of Z map the harmonic k into k±1.
(c) For f, g small in H^m: 𝓕(Z+f)−𝓕(Z) = 𝓕′(Z)f−c(f)f_x+𝒬_Z(f), c(f) = λ(A_{Z+f}−A_Z), with ‖c(f)‖_{H^m} ≤ C_m‖f‖_{H^m}, ‖𝒬_Z(f)‖_{H^m} ≤ C_m‖f‖²_{H^m}; the differences c(f)−c(g) and 𝒬_Z(f)−𝒬_Z(g) are bounded in H^{m−1} by C_m‖f−g‖_{H^{m−1}} and C_m(‖f‖_{H^m}+‖g‖_{H^m})‖f−g‖_{H^{m−1}} ([S], (6.12), (6.13)).

**2.5. The linearization at the shear (S3).** Let v = 𝔧φf, f = Σ_kf_k(y)e^{ikx}. Since pf = φv, the equation f_s = 𝓛_{λ,0}f becomes, for k > 0 and κ = kλ, v_s = −iκ𝔧𝓑_κv, 𝓑_κ := |U|−φ(κ²−∂_y²)^{−1/2}φ on L²(E); for k < 0 take conjugates; for k = 0, v_s = 0. There are λ_c > 0 and, for small μ > 0, a number λ_f = λ_f(μ) = λ_c−c′μ²+O(μ⁴), c′ > 0, such that with h := λ_fμ and λ = λ_f:
(a) for |k| = 1 the evolution on L²(E) has norm ≤ C(1+min(|t|,1/μ))e^{h|t|} ([S], (7.15), (7.18));
(b) for |k| ≥ 2, c ≤ 𝓑_κ ≤ C ([S], Lemma 7.1: 𝓑_κ is increasing in κ, its lowest value is positive for κ > λ_c, and kλ_f ≥ 2λ_f > (3/2)λ_c).

**2.6. The wave (S4).** Put L = μ^{−1/12}, so μ = L^{−12}, and r₀ := L^{−22}, r(s) := r₀e^{hs}. There is F = F_μ ∈ C^∞(E) with ‖F‖_{C^m} ≤ C_m, F(−y) = −\overline{F(y)}, such that Z₁(x,y) := −Re(e^{ix}F(y)) satisfies 𝓛_{λ_f,0}Z₁ = hZ₁ and
(2.3) c ≤ G_{λ_f}(pF)(0) ≤ C, G_κ := (κ²−∂_y²)^{−1/2} ([S], (8.1), (8.2)).
For given m, A there are n and trigonometric polynomials Z₂,…,Z_n in x, odd, with smooth coefficients on E, such that 𝗓(ρ) := Σ_{i=1}^nρ^iZ_i satisfies for L ≥ L(m,A) and |ρ| ≤ 2r₀
(2.4) ‖𝗓(ρ)−ρZ₁‖_{C^m} ≤ C_mL^{−20}|ρ|, ‖∂_ρ^i(𝗓(ρ)−ρZ₁)‖_{C^m} ≤ C_mL^{−20}r₀^{1−i} (1 ≤ i ≤ 5),
(2.5) ‖hρ∂_ρ𝗓−𝓕_f(𝗓)‖_{H^m} ≤ L^{−A}|ρ|, ‖∂_ρ^i(hρ∂_ρ𝗓−𝓕_f(𝗓))‖_{H^m} ≤ L^{−A} (1 ≤ i ≤ 5).
Here 𝓕_f is (2.1) with λ = λ_f, B = 0, Φ = 0. This is [S], Lemma 8.1, with the derivatives in ρ added. Indeed, by [S], (8.7), ‖Z_i‖_{C^m} ≤ C_{i,m}μ^{−2⌊(i−1)/2⌋}. So for |ρ| ≤ 2r₀ the term of degree l ≥ max(2,i) contributes at most C|ρ|^{l−i}μ^{−2⌊(l−1)/2⌋} to the i-th derivative. For i = 0 the sum is ≤ C(|ρ|²+|ρ|³μ^{−2}) ≤ CL^{−20}|ρ|. For i = 1, 2 it is ≤ C(r₀+r₀²μ^{−2}) ≤ CL^{−20} and ≤ C(1+r₀μ^{−2}) ≤ CL². For 3 ≤ i ≤ 5 it is ≤ Cμ^{1−i} = CL^{12(i−1)} ≤ CL^{22(i−1)−20}. This is (2.4). And hρ∂_ρ𝗓−𝓕_f(𝗓) is a convergent power series in ρ whose terms start at degree n+1, with coefficients ≤ C_{m,n}^dμ^{1−d} at degree d; so its derivatives of order i ≤ 5 are ≤ C_{m,n}r₀^{1−i}(r₀/μ)^n ≤ C_{m,n}L^{88−10n}, and for i = 0 there is a factor |ρ|/r₀.

---

## 3. The linear estimate for one period

Let L be large, μ, λ_f, h, r₀, r(s) as in 2.5–2.6. Let 1 ≤ S ≤ L^{14} and 𝒥 = [−S,0]. For F: 𝒥 → H^i write
⦀F⦀_i := ess sup_{s∈𝒥}e^{−hs}‖F(s)‖_{H^i(𝕋×E)}.

**Reference.** Let λ, B be bounded measurable functions on 𝒥, and let Φ = Φ(s,·) and Z = Z(s,·) = Z^{(1)}+Z^{(2)} be measurable in s, where Z^{(1)} contains only the harmonics ±1, and
(3.1) ‖Z^{(1)}‖_{C^{m+2}} ≤ C⁰_mr₀, ‖Z^{(2)}‖_{C^{m+2}}+|λ−λ_f|+|B|+‖Φ‖_{C^{m+2}} ≤ L^{−28} on 𝒥,
with the fixed constants C⁰_m := 3sup_μ‖Z₁‖_{C^{m+2}}. The constants C_m, P_m, L(m) below depend on C⁰_m, but not on anything else in the reference.

**Proposition 3.1.** Let m ≥ 9. There are C_m, P_m such that for L ≥ L(m), under (3.1), for every real c_r with sup_𝒥‖c_r‖_{H^m} ≤ L^{−P_m} and i ∈ {m−1,m}: the problem
f_s = 𝓕′(Z)f−c_r∂_xf+F on 𝒥, f(−S) = 0,
with ⦀F⦀_i < ∞ has a unique solution f ∈ L^∞(𝒥;H^i)∩C(𝒥;H^{i−1}), and ⦀f⦀_i ≤ L^{C_m}⦀F⦀_i.

*Proof.* We write the proof for i = m; the other case is the same. Existence and uniqueness are standard: f solves a transport equation in x with a real coefficient, plus an operator that is bounded on H^m by 2.4(a). (No derivative in y occurs, so there are no boundary conditions.) We prove the bound.

*Step 1: the weighted equation.* Multiply by 𝔧φ. For v = 𝔧φf, by (2.2) and pf = φv,
(3.2) v_s = 𝔏v−c∂_xv+𝖱v+𝔧φF, 𝔏v = −λ_fU∂_xv+𝔧φλ_f∂_xT_{0,f}(φv), c = λA_Z−λ_fU+c_r,
𝖱v = −λ(∂_xA_Z)v+(λ∂_xΦ₁+∂_YΦ₂)(x,y+Z)v+𝔧φ(λ∂_xT_Z−λ_f∂_xT_{0,f})(φv).
T_{0,f} is T₀ at λ = λ_f. By 2.4(a), (3.1) and r₀² ≤ L^{−28},
(3.3) ‖c−c_r‖_{C^{m+1}}+‖𝖱‖ ≤ C_mr₀, where ‖𝖱‖ is the norm on L² and on H^i_xL²_y, i ≤ m,
and by 2.4(b) c−c_r and 𝖱 are sums of a part of this size that maps the harmonic k into k±1 and a part of size ≤ C_mL^{−28}.
Let P₁, P₀, P_H be the projections on |k| = 1, k = 0, |k| ≥ 2, and let T₁, T₀, T_H be the ⦀·⦀₀-norms of P₁v, P₀v, P_Hv; T = T₁+T₀+T_H; I = C⦀F⦀₀.

*Step 2: |k| = 1.* The source of P₁v in (3.2) is P₁(−c∂_xv+𝖱v+𝔧φF), and P₁(c∂_xv) = ∂_xP₁(cv)−P₁(c_xv). The parts that shift k by ±1 give nothing when they are applied to P₁v. So the norm of the source at time u is ≤ e^{hu}(I+CL^{−28}T₁+Cr₀(T₀+T_H)). By 2.5(a) the evolution is bounded by CL^{12}e^{h(s−u)}. Integration over u ∈ [−S,s] gives
(3.4) T₁ ≤ CL^{26}(I+L^{−28}T₁+r₀(T₀+T_H)).

*Step 3: k = 0.* P₀𝔏 = 0 and P₀(c∂_xv) = −P₀(c_xv). So ‖P₀v(s)‖ ≤ ∫_{−S}^se^{hu}(I+Cr₀T)du and T₀ ≤ (C/h)(I+r₀T).

*Step 4: |k| ≥ 2.* Let 𝖡 = |U|−φT_{0,f}φ, which acts as 𝓑_{|k|λ_f} on the harmonic k, and ℰ = ⟨v_H,𝖡v_H⟩, v_H = P_Hv. By 2.5(b) ℰ ≍ ‖v_H‖². The flow of 𝔏 conserves ℰ, since −iκ⟨𝓑v,𝔧𝓑v⟩ is imaginary. For the transport term we use that 𝖡v_H = P_H𝖡v_H, and integrate by parts:
−2Re⟨|U|v_H,c∂_xv_H⟩ = ∫|U|c_x|v_H|², 2Re⟨φT_{0,f}φv_H,c∂_xv_H⟩ = −2Re⟨φc_xT_{0,f}φv_H+φc∂_xT_{0,f}φv_H,v_H⟩.
Both are ≤ C‖c‖_{C¹}‖v_H‖², because T_{0,f} and ∂_xT_{0,f} are bounded on |k| ≥ 2. The other sources are P_H(−c∂_x(P₀+P₁)v+𝖱v+𝔧φF), of norm ≤ e^{hs}(I+Cr₀T). Hence (d/ds)ℰ^{1/2} ≤ Cr₀ℰ^{1/2}+Ce^{hs}(I+r₀T), and, as r₀ = o(h), T_H ≤ (C/h)(I+r₀T).

*Step 5: conclusion in L².* 1/h ≤ CL^{12}, so Steps 3, 4 give T₀+T_H ≤ CL^{12}(I+r₀T₁) for large L. Insert this in (3.4): the coefficient of T₁ on the right side is ≤ C(L^{26−28}+L^{26+12}r₀²) = C(L^{−2}+L^{−6}). So T ≤ CL^{26}I.

*Step 6: derivatives in x.* On |k| ≤ 1 they cost constants. On |k| ≥ 2 apply Step 4 to ∂_x^iv, i ≤ m. The commutator with c−c_r costs C_mr₀‖v‖_{H^i_xL²_y}, the one with c_r costs ‖[∂_x^i,c_r]∂_xv‖₂ ≤ C_m‖c_r‖_{H^m}‖f‖_{H^m}. As r₀/h → 0,
(3.5) sup_𝒥e^{−hs}‖v‖_{H^m_xL²_y} ≤ L^{C_m}(⦀F⦀_m+L^{−P_m}⦀f⦀_m).

*Step 7: the unweighted graph.* f satisfies f_s+(λ_fU+c)f_x = λ_f∂_xT_{0,f}(φv)+𝖱₀f+F, where 𝖱₀ is 𝖱 without the weight: 𝖱₀f = −λ(∂_xA_Z)f+(…)f+(λ∂_xT_Z−λ_f∂_xT_{0,f})(pf). Let X_j be the sup over 𝒥 of e^{−hs} times the L² norms of ∂_x^i∂_y^lf, i+l ≤ m, l ≤ j. For j = 0 the first term on the right is bounded by (3.5), as ‖∂_xT_{0,f}‖ ≤ C, and the energy estimate for the real transport gives X₀ ≤ (C_m/h)(L^{C_m}(⦀F⦀_m+L^{−P_m}⦀f⦀_m)+r₀X₀). For j ≥ 1, 1 ≤ l ≤ j,
‖∂_y^l∂_x^iλ_f∂_xT_{0,f}(pf)‖₂ ≤ C‖∂_y^{l−1}∂_x^{i+1}(pf)‖₂,
because ∂_yT_{0,f} is bounded; this contains one derivative in y less, at the same total order. The commutators of ∂_y^l with λ_fU∂_x have the same property. The terms with 𝖱₀ and with commutators of c−c_r are ≤ C_mr₀X_j by 2.4(a), those with c_r are ≤ C_mL^{−P_m}⦀f⦀_m. So X_j ≤ (C_m/h)(X_{j−1}+⦀F⦀_m+r₀X_j+L^{−P_m}⦀f⦀_m). Since r₀/h ≤ CL^{−10}, induction on j gives ⦀f⦀_m ≤ CX_m ≤ L^{C_m}(⦀F⦀_m+L^{−P_m}⦀f⦀_m) with C_m independent of P_m. Take P_m = C_m+1. ∎

---

## 4. The wave in a slowly varying linear flow, without dissipation

**Proposition 4.1.** For all m ≥ 9 and A₁ there is A₀ such that for L ≥ L(m,A₁) the following holds. Let 1 ≤ S ≤ L^{14}, let λ, B be continuous on 𝒥 and u₀(s,Y) odd in Y with
(4.1) |λ−λ_f|+|B|+‖u₀‖_{C^{m+20}([−3,3])} ≤ L^{−A₀} on 𝒥,
and let 𝓕 be (2.1) with Φ = (u₀,0). For η ∈ [−1,2] there is a unique solution Z₀(s,x,y;η) of Z_s = 𝓕(Z) on 𝒥 with Z₀(−S) = 𝗓(ηr(−S)). It is odd in (x,y), it vanishes for η = 0, and for 0 ≤ i ≤ 5
(4.2) ‖∂_η^i(Z₀(s;η)−𝗓(ηr(s)))‖_{C^m(𝕋×E)} ≤ L^{−A₁}r(s).

*Proof.* Let q = m+12 and take 𝗓 from 2.6 with q+2 in place of m and a large A = A₂. Put Z^a(s;η) = 𝗓(ηr(s)). Since r_s = hr, ∂_sZ^a = (hρ∂_ρ𝗓)(ηr(s)). So F^a := 𝓕(Z^a)−∂_sZ^a is the sum of (𝓕_f(𝗓)−hρ∂_ρ𝗓)(ηr(s)) and 𝓕(Z^a)−𝓕_f(Z^a). The second difference vanishes for Z^a = 0 (2.3), so by 2.4(a) its H^q norm is ≤ C_qL^{−A₀}‖Z^a‖_{C^{q+2}}. With ∂_η = r(s)∂_ρ and (2.4), (2.5), ⦀∂_η^iF^a⦀_q ≤ L^{−A₂}+C_qL^{−A₀} for i ≤ 5.
By (2.4) Z^a satisfies (3.1) with Z^{(1)} = ηr(s)Z₁.

*Existence.* Z₀ = Z^a+f is a solution if and only if f(−S) = 0 and f_s = 𝓕′(Z^a)f−c(f)f_x+F^a+𝒬(f), 𝒬 = 𝒬_{Z^a} (2.4(c)). For u in the ball ⦀u⦀_q ≤ L^{−A₃} let f = 𝖲(u) be the solution of f_s = 𝓕′(Z^a)f−c(u)f_x+F^a+𝒬(u), f(−S) = 0. As e^{hs} ≤ 1, ‖c(u)‖_{H^q} ≤ C_qL^{−A₃} ≤ L^{−P_q} and ⦀𝒬(u)⦀_q ≤ C_qL^{−2A₃} for A₃ large, so Proposition 3.1 gives ⦀f⦀_q ≤ L^{C_q}(L^{−A₂}+C_qL^{−A₀}+C_qL^{−2A₃}) ≤ L^{−A₃} if first A₃ and then A₂, A₀ are large. (C_q and P_q depend only on the bounds in (3.1), not on the degree n of 𝗓, so this order is possible.) If f = 𝖲(u), f̃ = 𝖲(ũ), then f−f̃ solves the linear equation with coefficient c(u) and source 𝒬(u)−𝒬(ũ)−(c(u)−c(ũ))f̃_x, so by 2.4(c) and Proposition 3.1 with i = q−1, ⦀f−f̃⦀_{q−1} ≤ C_qL^{C_q−A₃}⦀u−ũ⦀_{q−1}. The ball is complete in the norm ⦀·⦀_{q−1}. So 𝖲 has a fixed point f with ⦀f⦀_q ≤ L^{−A₃}. Two solutions with the same datum agree (energy estimate for the difference in L²). The map Z(x,y) ↦ −Z(−x,−y) preserves the equation, because u₀ and BY are odd in Y; so Z₀ is odd. For η = 0, Z = 0 is the solution.

*Derivatives in η.* Let Δ := Z₀(·;η+ε)−Z₀(·;η) and let Δ^a be the same difference for Z^a. By 2.4(c) with Z = Z₀(η), Δ_s = 𝓕′(Z₀)Δ−c(Δ)Δ_x+𝒬_{Z₀}(Δ). So Δ−Δ^a has the datum 0 at −S and solves an equation as in Proposition 3.1 with c_r = c(Δ), which is small in H^q (‖Δ‖_{H^q} ≤ 2L^{−A₃}+Cε), and with the source 𝒬_{Z₀}(Δ)−c(Δ)Δ^a_x+𝓕′(Z₀)Δ^a−Δ^a_s. In the norm ⦀·⦀_{q−4} this source is O(ε) plus a small multiple of ⦀Δ−Δ^a⦀_{q−4}, by 2.4(c); so Δ = O(ε), 𝒬_{Z₀}(Δ) and c(Δ)Δ_x are O(ε²), and dividing by ε we see that z = ∂_ηZ₀ exists and z_s = 𝓕′(Z₀)z, z(−S) = ∂_ηZ^a(−S). Hence g = ∂_η(Z₀−Z^a) solves
g_s = 𝓕′(Z₀)g+(𝓕′(Z₀)−𝓕′(Z^a))∂_ηZ^a+∂_ηF^a, g(−S) = 0.
Since ‖f‖_{C^{q−2}} ≤ C‖f‖_{H^q}, Z₀ satisfies (3.1) at the order q−4, and the source has ⦀·⦀_{q−4} ≤ C_q(L^{−A₃}+L^{−A₂}+L^{−A₀}). So ⦀g⦀_{q−4} ≤ L^{C_q−A₃+1}. Differentiate four times more; every derivative in η costs one derivative in (x,y). So ⦀∂_η^i(Z₀−Z^a)⦀_{q−3−i} ≤ L^{C_q−A₃} for i ≤ 5, with another C_q. As q−8 ≥ m+2 and r(s) = L^{−22}e^{hs}, (4.2) holds if A₃ is large. ∎

---

## 5. Adding the dissipation

Let 0 < α ≤ 1/4, ω(Y) := (1+Y²)^{1/2+α}, and ‖g‖_{C^l_ω} := Σ_{|ι|≤l}sup_𝒞ω|∂^ιg|, ∂^ι = ∂_x^{ι₁}∂_Y^{ι₂}.

**Proposition 5.1.** There are c_*, C_* > 0 (depending only on b) and, for every integer k ≥ 9, numbers K_k, C_k, A(k), which do not depend on α, and L(k,α) such that for L ≥ L(k,α) the following holds. Let 1 ≤ S ≤ L^{14}, 𝒥 = [−S,0], λ, B, d ∈ C^∞(𝒥), d ≥ 0, t₀ ≥ 0, d_* > 0 with
(5.1) |λ−λ_f|+|B| ≤ L^{−A(k)}, sup d ≤ d_*, t₀+∫_{−S}^0d(s)ds ≤ d_* ≤ e^{−K_kL},
and let b̃(s,·) := exp(−(t₀+∫_{−S}^sd)|D_Y|^{2α})b. There is a real function W ∈ C^∞([−S+¼,0]×𝒞×[0,1]), W = W(s,x,Y;η), even in (x,Y), with
(i) W(s,·;0) = b̃(s);
(ii) |∂_η^i∂^ι(W−b̃)| ≤ C_kr(s)ω^{−1} and |∂^ιb̃| ≤ C_kω^{−1} for i ≤ 4, i+|ι| ≤ k;
(iii) 𝓔[W] := W_s+λBYW_x+V_λ[W]·∇_λW+d(−Δ_λ)^αW satisfies |∂_η^i∂^ι𝓔[W]| ≤ d_*^{16}r(s) for i ≤ 4, i+|ι| ≤ k;
(iv) let 𝖠 = (𝖠_{ij}) be the matrix D_{X,Y}(V_λ[W(s,·;η)])(0), X = x/λ, which has trace 0. Then c_* ≤ 𝖠₁₂ ≤ C_*, |𝖠₁₁|+|𝖠₂₁| ≤ C_*r(s), and 𝖠₂₁ ≥ c_*r(s) if η = 1.

In the proof η ∈ [−1,2]. For functions g(s,x,Y;η) and f(s,x,y;η), y ∈ E, put
N_l(g) := sup_{s,η}e^{−hs}Σ_{i=0}^5‖∂_η^ig‖_{C^{l+5−i}_ω}, N^E_l(f) := sup_{s,η}e^{−hs}Σ_{i=0}^5‖∂_η^if‖_{C^{l+5−i}(𝕋×E)}.
M := e^{K′L}, where K′ depends only on k. Every constant below of the form C_{k,α}, L^{C_k}, e^{C_kL} is ≤ M if K′ is large (depending on k) and L ≥ L(k,α).

**Step 0: three auxiliary estimates.**

(5.2) *‖V_λ[q]‖_{C^l(𝒞)} ≤ C_{l,α}‖q‖_{C^{l+1}_ω} and ‖(−Δ_λ)^αq‖_{C^l_ω} ≤ C_{l,α}‖q‖_{C^{l+1}_ω}. If q = 0 for |Y| > 3, the first constant does not depend on α.* The operators commute with ∂_x, ∂_Y, so let l = 0. Lift q to the plane, X = x/λ. In V_λ[q](z) = p.v.∫k(z−z′)q(z′)dz′ the part |z−z′| ≤ 1 is ≤ C‖∇q‖_∞ since k is odd, and the rest is ≤ C∫ω(Y′)^{−1}∫_{|z−z′|≥1}|z−z′|^{−2}dX′dY′‖q‖_{C⁰_ω} ≤ C_α‖q‖_{C⁰_ω}. For the second estimate, the part |z−z′| ≤ 1 is ≤ C‖∇q‖_{L^∞(|Y′−Y|≤1)}, and the rest is ≤ C_α|q(z)|+C_α∫(1+|Y−Y′|)^{−1−2α}|q|dY′, where sup_x is understood; and ∫(1+|Y−Y′|)^{−1−2α}ω(Y′)^{−1}dY′ ≤ C_αω(Y)^{−1}.

(5.3) *Transport.* Let v = (BY+v̂₁,v₂)(s,x,Y;η), λ∂_xv̂₁+∂_Yv₂ = 0, and
|∂^ιv̂₁| ≤ C_l, |∂^ι∂_xv̂₁|+|∂^ιv₂| ≤ C_lr(s) for |ι| ≤ l+5, |∂_η^i∂^ι(v̂₁,v₂)| ≤ C_lr(s) for 1 ≤ i ≤ 5, i+|ι| ≤ l+5.
*Then the solution of ∂_sg+v·∇_λg = R, g(−S) = 0, satisfies N_l(g) ≤ e^{C′_lL}N_l(R).*
Proof. Let Ψ be the flow of ẋ = λ(BY+v̂₁), Ẏ = v₂. It preserves dxdY. A tangent vector satisfies |ξ̇₁| ≤ Cr|ξ₁|+C|ξ₂|, |ξ̇₂| ≤ Cr(|ξ₁|+|ξ₂|). Let 𝔴(s) = max(r(s)^{1/2},L^{−20}), which is nondecreasing, and n = |ξ₁|+𝔴^{−1}|ξ₂|. Since r ≤ 𝔴² ≤ 𝔴, ṅ ≤ C𝔴n. As ∫_𝒥𝔴ds ≤ 2r₀^{1/2}/h+L^{−20}S ≤ CL, |DΨ| ≤ L^{20}e^{CL} between any two times, and the same for the inverse, because the determinant is 1. The derivatives of Ψ of order i ≥ 2 satisfy the same linear equation with a source that is a polynomial in the lower ones with bounded coefficients; so they are ≤ e^{C_iL}. Along trajectories |Ẏ| ≤ Cr and ∫r ds ≤ 1, so ω changes by a bounded factor. Now g(s) = ∫_{−S}^sR(u)∘Ψ_{s→u}du and ∫_{−S}^se^{hu}du ≤ e^{hs}/h give the bound for i = 0. ∂_ηg solves the same equation with the source ∂_ηR−∂_ηv·∇_λg, which contains one derivative of g more; so the cases i = 1,…,5 follow one after the other. ∎

(5.4) *Composition.* If Z is small in C^{l+1}(𝕋×E) and f is small in C^l(𝕋×E), then θ_{Z+f}−θ_Z = 0 for |Y| > 3 and ‖θ_{Z+f}−θ_Z‖_{C^l} ≤ C_l‖f‖_{C^l}. If Z, f depend on η, the same holds with η as one more variable. Proof: extend Z, f across the gaps (bounded extension operators). Let y₁+Z(x,y₁) = Y = y₂+(Z+f)(x,y₂). Then (y₂−y₁)(1+∫₀¹Z_y(x,y₁+τ(y₂−y₁))dτ) = −f(x,y₂), so ‖y₂−y₁‖_{C^l} ≤ C_l‖f‖_{C^l}, and θ_{Z+f}−θ_Z = b(y₂)−b(y₁). To first order, θ_{Z+f}−θ_Z = pf+O(‖f‖_{C⁰}(‖Z‖_{C¹}+‖f‖_{C¹})).

**Step 1: the first approximation.** Υ₀(s,Y) := b̃−b is even, and ‖Υ₀‖_{C^l_ω} ≤ C_{l,α}d_*. (Υ₀ = −∫₀^{t}e^{−τ|D|^{2α}}|D|^{2α}b dτ, t ≤ d_*; |D|^{2α}b and its derivatives are ≤ C_{l,α}ω^{−1} by (5.2), and convolution with the kernel P_τ of e^{−τ|D|^{2α}}, 0 ≤ P_τ(Y) ≤ C_ατ|Y|^{−1−2α}, ∫P_τ = 1, preserves this decay for τ ≤ 1.) So V_λ[Υ₀] = (u₀(s,Y),0), u₀ odd, ‖u₀‖_{C^l} ≤ C_{l,α}d_*. If A(k) and K_k are large, (4.1) holds with m = k+190 and we take Z₀ from Proposition 4.1 for this u₀. By (2.4) and (4.2), for i ≤ 5 and derivatives in (x,y) of order ≤ k+190,
(5.5) Z₀ = ηr(s)Z₁+Z₀^{(2)}, |∂_η^iZ₀^{(2)}| ≤ L^{−18}r(s) ≤ L^{−40}.

**Step 2: errors.** For an odd graph Z and an even function Υ put W = θ_Z+Υ, v = V_λ[W]+(BY,0), let 𝓕_Υ be (2.1) with Φ = V_λ[Υ], and
𝖱^Z := Z_s−𝓕_Υ(Z), 𝖱^Υ := Υ_s+v·∇_λΥ+d(−Δ_λ)^αW.
By 2.3, 𝓔[W] = 𝖱^Υ+Ξ, Ξ(x,y+Z) = p(y)𝖱^Z/(1+Z_y).
For (Z₀,Υ₀): 𝖱^Z₀ = 0. Since Υ₀ does not depend on x and ∂_sΥ₀ = −d(−Δ_λ)^αb̃,
(5.6) 𝖱₀^Υ = V_{λ,2}[θ_{Z₀}−b]∂_YΥ₀+d(−Δ_λ)^α(θ_{Z₀}−b).

**Step 3: the recursion.** Put k_n := k+10(17−n), n = 0,…,16. Given (Z_n,Υ_n) with W_n, v_n and the errors 𝖱_n^Z, 𝖱_n^Υ, let Υ′ and f be the solutions of
∂_sΥ′+v_n·∇_λΥ′ = −𝖱_n^Υ, Υ′(−S) = 0; f_s = 𝓕′_{Υ_n}(Z_n)f+Φ′₂−λΦ′₁∂_xZ_n−𝖱_n^Z, f(−S) = 0,
where Φ′ = V_λ[Υ′] is evaluated at (x,y+Z_n), and put Z_{n+1} = Z_n+f, Υ_{n+1} = Υ_n+Υ′. Let x_n := N^E_{k_n}(𝖱_n^Z)+N_{k_n}(𝖱_n^Υ).

*Claim.* For 0 ≤ n ≤ 16: x_n ≤ (M^{16}d_*)^nM²d_* and N^E_{k_n}(Z_n−Z₀)+N_{k_n}(Υ_n−Υ₀) ≤ M⁸d_*.
For n = 0: θ_{Z₀}−b is O(r(s)) with its derivatives by (5.4), (5.5), and vanishes for |Y| > 3; so (5.6) and (5.2) give x₀ ≤ M²d_*.
Suppose the claim holds for n ≤ 15.
– *Hypotheses.* W_n−b̃ = (θ_{Z_n}−b)+(Υ_n−Υ₀). The first term is bounded by C_kr(s) and vanishes for |Y| > 3, the i-th derivative in η of the second is ≤ M⁸d_*e^{hs} in C_ω^{k_n+5−i}. As V_{λ,2}[b̃] = 0, ∂_xV_λ[b̃] = 0, ∂_ηb̃ = 0 and M^{C}d_* ≤ L^{−100}, v_n satisfies the hypothesis of (5.3) with l = k_n−2, with constants that do not depend on α. Also Z_n satisfies (3.1) at the order k_n with Z^{(1)} = ηr(s)Z₁ and Φ = V_λ[Υ_n], by (5.5).
– *Corrections.* (5.3) gives N_{k_n−2}(Υ′) ≤ Mx_n, and (5.2) gives ‖∂_η^iV_λ[Υ′]‖_{C^{k_n−i}} ≤ M²x_ne^{hs}. Proposition 3.1 with m = k_n for f, and with m = k_n−i for ∂_η^if (each derivative in η of the equation produces the term (∂_η𝓕′_{Υ_n}(Z_n))f, with one derivative in x more), and the embedding H^{j} ⊂ C^{j−2} give N^E_{k_n−7}(f) ≤ M⁴x_n. With (5.4), N_{k_n−7}(W_{n+1}−W_n) ≤ M⁶x_n. This proves the second part of the claim for n+1, as Σ_{i≤n}M⁵x_i ≤ 2M⁷d_*.
– *New errors.* From the definitions,
𝖱^Υ_{n+1} = V_λ[W_{n+1}−W_n]·∇_λΥ_{n+1}+d(−Δ_λ)^α(W_{n+1}−W_n),
𝖱^Z_{n+1} = −(𝓕_{Υ_n}(Z_n+f)−𝓕_{Υ_n}(Z_n)−𝓕′_{Υ_n}(Z_n)f)−(Φ′₂−λΦ′₁∂_x(Z_n+f))|_{Z_n+f}+(Φ′₂−λΦ′₁∂_xZ_n)|_{Z_n}.
In the first line ∇_λΥ_{n+1} = O(M⁸d_*)ω^{−1}, so N_{k_n−8}(𝖱^Υ_{n+1}) ≤ ½M^{16}d_*x_n. The second line is quadratic in (f,Φ′) (2.4(c)), so N^E_{k_n−9}(𝖱^Z_{n+1}) ≤ M(M⁴x_n)² ≤ ½M^{16}d_*x_n. As k_{n+1} = k_n−10, x_{n+1} ≤ M^{16}d_*x_n. The claim is proved.

**Step 4: the function W₁₆ := θ_{Z₁₆}+Υ₁₆.** Let K_k := 400K′, so M^{400}d_* ≤ 1. Then N_{k}(𝓔[W₁₆]) ≤ Mx₁₆ ≤ M^{259}d_*^{17} ≤ L^{−30}d_*^{16}, and e^{hs} = L^{22}r(s). So (iii) holds with a factor L^{−8} to spare. For η = 0 we have Z₀ = 0, all errors vanish, and W₁₆ = b̃. (ii) follows from (5.5), (5.4) and N_k(Υ₁₆−Υ₀) ≤ M⁸d_* ≤ L^{−30}. All functions have the required parity.
(iv): W₁₆ = b+Υ₀+(θ_{Z₁₆}−b)+(Υ₁₆−Υ₀). The function b gives the matrix with the single entry 𝖠₁₂ = U′(0) > 0. Υ₀ changes 𝖠₁₂ by C_αd_*. By (5.2) Υ₁₆−Υ₀ contributes at most M^{10}d_*e^{hs} ≤ L^{−10}r(s). Finally θ_{Z₁₆}−b = ηr(s)pZ₁+O(L^{−10}r(s)) in L^∞, supported in 1−Cr₀ ≤ |Y| ≤ 3 (by (5.5), Z₁₆−Z₀ = O(M⁸d_*e^{hs}) and the last formula in (5.4)). At distance ≥ ½ from the origin the derivative of the kernel is ≤ C|z|^{−3}, so the error contributes O(L^{−10}r). The main term is −ηrRe(e^{ix}pF); its potential is −ηrRe(e^{ix}G_λ(pF)(Y)), and with ∂_X = λ∂_x its contribution to 𝖠₂₁ = ∂_XV_{λ,2} is ηr(s)λ²G_λ(pF)(0), which is ηr(s)λ_f²G_{λ_f}(pF)(0)+O(L^{−10}r). Its contributions to the other entries are O(r). Now use (2.3).

**Step 5: smoothness.** W₁₆ and ∂_sW₁₆ have finitely many continuous derivatives. Let w = W₁₆−b̃; it is defined for η ∈ [−1,2] and vanishes for η = 0. First replace w by χ₀(Y/Y₀)w with χ₀ ∈ C_c^∞(ℝ) even, χ₀ = 1 near 0. As Y₀ → ∞ this changes w, ∂_sw, BY∂_xw, V_λ[w], (−Δ_λ)^αw and their derivatives by functions that tend to 0 uniformly on 𝒥×𝒞×[−1,2], because |Y|ω^{−1} → 0 and ω^{−1} is integrable. So (ii)–(iv) remain true for Y₀ large, with C_k replaced by 2C_k and half of the spare factor. Now w has compact support. Let w_κ be its convolution with a smooth kernel of total mass 1, supported in |x|,|Y|,|η| ≤ κ, 0 ≤ s′ ≤ κ (so w_κ(s) uses the values w(s−s′)), even in (x,Y). For s ≥ −S+¼ and η ∈ [0,1] put W := b̃+w_κ(·;η)−w_κ(·;0). As κ → 0, w_κ → w and ∂_sw_κ → ∂_sw together with all derivatives that occur in (ii)–(iv), uniformly, because w and ∂_sw are bounded with one derivative more (in η up to order 5). So for κ small (depending on L, S, d_*, …) W has all the properties. ∎

---

## 6. Truncation

Let χ₀ ∈ C_c^∞((−1,1)) be even, 0 ≤ χ₀ ≤ 1, χ₀ = 1 on [−½,½]. Let W(x,Y;η), η ∈ [0,1], be even in (x,Y), with
(6.1) |∂_η^i∂^ιW| ≤ C_Wω^{−1} for i+|ι| ≤ 4, W(x,Y;0) independent of x.
Let D ≥ 40, D ≤ ℓ ≤ 4D, 𝖫 ≥ D², η₀ ∈ [0,1], λ ∈ [λ_c/2,2λ_c], and
η(X) := η₀χ₀(X/ℓ), χ(X,Y) := χ₀(X/𝖫)χ₀(Y/D), G(X,Y) := χ(X,Y)W(λX,Y;η(X)).
For Q = Q(x,Y;η) write [Q](X,Y) := Q(λX,Y;η(X)). V[G] := 𝒰G on ℝ².

**Lemma 6.1.** There is C = C(C_W,α) such that for |ι| ≤ 2, on ℝ²,
(a) |∂^ι(V[G]·∇G−χ[V_λ[W]·∇_λW])| ≤ CD^{−1}log𝖫;
(b) |∂^ι((−Δ)^αG−χ[(−Δ_λ)^αW])| ≤ CD^{−1}log𝖫;
(c) |DV[G](0)−D_{X,Y}(V_λ[W(·;η₀)])(0)| ≤ CD^{−1}log𝖫;
(d) |∂^ιV[G]| ≤ C for |ι| ≤ 3.

*Proof.* We use for functions on ℝ² the norm ‖g‖_{C^l_ω} with ω = ω(Y). As in (5.2), |V[g]| ≤ C‖g‖_{C¹_ω}. This gives (d). Let Q satisfy |∂_η^i∂^ιQ| ≤ C_Wω^{−1} for i+|ι| ≤ 2, with Q(x,Y;0) = Q⁰(Y), and g := χ[Q].

*Claim A.* |V[g]−[V_λ[Q]]| ≤ CD^{−1}log𝖫 for |X| ≤ 2ℓ, |Y| ≤ D, and |V₂[g]| ≤ CD^{−1}log𝖫 for |X| ≥ ℓ, |Y| ≤ D.
For |X| ≤ 2ℓ the difference is p.v.∫k(z−z′)(H₁+H₂)(z′)dz′, H₁ = χ(z′)(Q(λX′,Y′;η(X′))−Q(λX′,Y′;η(X))), H₂ = (χ(z′)−1)Q(λX′,Y′;η(X)). First |H₁| ≤ Cω(Y′)^{−1}min(1,|z−z′|/D). The part |z−z′| ≤ 1 contributes O(1/D). For the rest, for each Y′,
(6.2) ∫_{|z−z′|≥1}|z−z′|^{−2}min(1,|z−z′|/D)dX′ ≤ CD^{−1}log D,
and ∫ω^{−1} < ∞. The function H₂ vanishes unless |X′| ≥ 𝖫/2 or |Y′| ≥ D/2. As |X| ≤ 2ℓ ≤ 𝖫/4, the first region contributes O(1/𝖫). In the second |H₂|+|∇H₂| ≤ CD^{−1−2α}+C1_{|X′|≥𝖫/2}, and ∫_{|Y′|≥D/2}ω(Y′)^{−1}(1+|Y−Y′|)^{−1}dY′ ≤ CD^{−1}log D; so it contributes O(D^{−1}log D).
Let |X| ≥ ℓ. Write g = χQ⁰+g₂, where g₂ = χ([Q]−Q⁰) is supported in |X′| ≤ ℓ and |g₂| ≤ Cη(X′)ω^{−1}. As χ₀(t) ≤ C(1−|t|)₊², we have η(X′) ≤ Cmin(1,|X−X′|²/ℓ²), and |∇g₂| ≤ C/ℓ at distance ≤ 1 from {|X′| ≥ ℓ}. So |V[g₂]| ≤ C/ℓ+C∫ω(Y′)^{−1}∫min(ℓ^{−2},|X−X′|^{−2})dX′dY′ ≤ C/ℓ. Next V₂[χQ⁰](z) = (2π)^{−1}∫∂_{X′}(χQ⁰)(z′)|z−z′|^{−1}dz′ and |∂_{X′}(χQ⁰)| ≤ C𝖫^{−1}ω^{−1}1_{|X′|≤𝖫}, so it is ≤ C𝖫^{−1}log𝖫. This proves Claim A. Since V_{λ,2}[Q⁰] = 0, it follows that |V₂[g]−[V_{λ,2}[Q]]| ≤ CD^{−1}log𝖫 for all X and |Y| ≤ D.

*Claim B.* |(−Δ)^αg−χ[(−Δ_λ)^αQ]| ≤ CD^{−1}log D on ℝ². The difference is c_α∫H(z,z′)|z−z′|^{−2−2α}dz′ with H = χ(z)Q(λX′,Y′;η(X))−χ(z′)Q(λX′,Y′;η(X′)), and |H| ≤ Cω(Y′)^{−1}min(1,|z−z′|/D). The part |z−z′| ≤ 1 is ≤ (C/D)∫₀¹ρ^{−2α}dρ, the rest is bounded as in (6.2).

*Derivatives.* We have ∂_XG = χ[λW_x]+g₁ with g₁ = (∂_Xχ)[W]+χη′[W_η], ∂_YG = χ[W_Y]+(∂_Yχ)[W], and the terms with derivatives of χ and η are ≤ CD^{−1} in C²_ω. In the same way ∂_X[V_λ[W]] = [V_λ[λW_x]]+η′[V_λ[W_η]], and similarly for (−Δ_λ)^α. So up to O(D^{−1}) the derivative ∂^ι, |ι| ≤ 2, of the differences V[G]−[V_λ[W]] and (−Δ)^αG−χ[(−Δ_λ)^αW] is the corresponding difference for Q = (λ∂_x)^{ι₁}∂_Y^{ι₂}W, which is independent of x for η = 0. Claims A and B apply. This proves (b), and (c), as η(X) = η₀ near 0. For (a) write
V[G]·∇G−χ[V_λ[W]·∇_λW] = χ(V₁[G]−[V_{λ,1}[W]])[λW_x]+χ(V₂[G]−[V_{λ,2}[W]])[W_Y]+V₁[G]g₁+V₂[G](∂_Yχ)[W].
[W_x] vanishes for |X| ≥ ℓ, so only |X| ≤ ℓ matters in the first term. All terms are O(D^{−1}log𝖫) together with their derivatives of order ≤ 2. ∎

---

## 7. The construction

**7.1. Constants.** The following constants are chosen in this order. (1) c_*, C_* from Proposition 5.1 and τ := 1/(4+4λ_c); (2) c₂, C₂ from Lemma 7.1; (3) K₁ := 14/c₂, C₁ := C₂K₁+1, C₃ := 100+10C₁, C₄ := 4(C₁+C₃); (4) K₉ and A(9) from Proposition 5.1 with k = 9; (5) ϖ := min(1/10, 1/(4K₉K₁)). All these numbers depend only on b. (6) N_ϖ := 2+⌈log 3/log(1+ϖ)⌉, Ω := 16^{N_ϖ+2}, **α₀ := ϖ/(200C₄), ϵ := ϖ/(100C₄)**. (7) Given α ∈ (0,α₀), a number Γ₁ that is large depending on everything before. (α₀ and ϵ are positive but extremely small; we make no attempt to estimate them.)
For j ≥ 1 put
Γ_j := Γ₁(1+ϖ)^{j−1}, H_j := e^{Γ_j}, L_j := K₁ϖΓ_j, D_j := H_j^8, μ_j := L_j^{−12}, h_j := λ_f(μ_j)μ_j, λ_{f,j} := λ_f(μ_j), r_j(s) := L_j^{−22}e^{h_js},
S₁ := 2τL₁^{12}, S_j := 8Γ_j/h_j for j ≥ 2, T := S₁/H₁,
I_j := [T−τL_j^{12}/H_j,T], I′_j := [T−2τL_j^{12}/H_j,T]; so I′₁ = [0,T].
For j ≥ 2 let i(j) be the largest i < j with Γ_i ≤ ½Γ_j, or 1 if there is none; i(1) := 1. Let t₁^{in} := 0 and, for j ≥ 2, let t_j^{in} be the left endpoint of I′_{i(j)}. The sequence t_j^{in} is nondecreasing and tends to T.
For Γ₁ large we have, for all j,
(7.1) T ≤ 1; S_j ≤ L_j^{14}−1; S_j ≥ 2τL_j^{12}+1 (j ≥ 2); H_j/H_{j−1} = e^{ϖΓ_{j−1}} ≥ L_j^{200+2A(9)}; I′_j ⊂ I_{j−1} and [T−2S_j/H_j,T] ⊂ I_{j−1} (j ≥ 2);
(7.2) Γ_j ≤ 2.2Γ_{i(j)}, hence H_{i(j)} ≥ H_j^{0.454} and j−i(j) ≤ N_ϖ; i(j+1) ≤ max(1,j−1).
(If i(j) is defined by the condition Γ_i ≤ ½Γ_j, then Γ_{i+1} > ½Γ_j. If there is no such i, then Γ₁ > ½Γ_j. As 1+ϖ < 2, i = j is never admissible for j+1.)
Since Σ_{k=i}^{j}ϖΓ_k = Γ_{j+1}−Γ_i,
(7.3) Σ_{k=i}^{j}L_k = K₁(Γ_{j+1}−Γ_i).

**7.2. The recursion.** Let j ≥ 1 and let θ₁,…,θ_{j−1} ∈ C^∞([0,T]×𝕋²) be constructed, even in z, with θ_k = 0 for t < t_k^{in}. Put M_{j−1}(t) := Σ_{k<j}D(𝒰θ_k)(t,0), a trace-free matrix; M₀ = 0.
*Frame.* 𝐞₁ := (1,0), g₁ := 1. For j ≥ 2 let 𝔳_j solve 𝔳̇ = M_{j−1}𝔳 on [t_j^{in},T], 𝔳_j(t_j^{in}) = 𝐞_{j−1}(t_j^{in}), and g_j := |𝔳_j|, 𝐞_j := 𝔳_j/g_j. Let 𝐞^⊥ = (−𝐞^{(2)},𝐞^{(1)}), O_j := (𝐞_j,𝐞_j^⊥) ∈ SO(2), R_j := g_j(T),
γ_j := 𝐞_j·M_{j−1}𝐞_j = ġ_j/g_j, m_j := 𝐞_j·M_{j−1}𝐞_j^⊥+𝐞_j^⊥·M_{j−1}𝐞_j.
*Sizes.* w₁ := H₁^{−C₃}, w_j := δ_{j−1}(T)H_j^{−C₃} for j ≥ 2, and
δ_j(t) := w_j/g_j(t), a_j := H_jw_j/R_j, ν_j(t) := a_j/δ_j(t) = H_jg_j(t)/R_j, s_j(t) := −∫_t^Tν_j.
*Coordinates.* (X,Y)^t := O_j^tz/δ_j. A direct computation ([S], (2.11)) gives
(7.4) ∂_t+M_{j−1}z·∇_z = 𝒜_j := ∂_t+(2γ_jX+m_jY)∂_X.
*Functions of time.* λ_j := λ_{f,j}R_j²/g_j², B_j := m_j/ν_j, d_j := δ_j^{−2α}/ν_j. Then 𝒜_j(λ_jX) = λ_jm_jY.
*Profile.* b̃_j(t,·) := exp(−∫_{t_j^{in}}^tδ_j^{−2α}dt′|D_Y|^{2α})b. Let t_j^w be the time with s_j(t_j^w) = −S_j (t₁^w = 0). On [t_j^w,T] let W_j(s,x,Y;η) be the function of Proposition 5.1 with k = 9, L = L_j, S = S_j, d_* = H_j^{−2/5}, the functions λ_j, B_j, d_j of s = s_j(t), and t₀ = ∫_{t_j^{in}}^{t_j^w}δ_j^{−2α}dt. (For j = 1, where λ₁ = λ_{f,1}, B₁ = 0 and d₁ are constant, take S = S₁+1 and t₀ = 0; this only changes b̃₁ slightly, and W₁ is defined for all s ≥ −S₁. For j ≥ 2 and −S_j ≤ s < −S_j+¼ put W_j(s,·;0) := b̃_j; only η = 0 is used for these s.) For t < t_j^w the bounds for b̃_j in Proposition 5.1(ii) and for its matrix in (iv) also hold; apply that proposition with d = 0 and t₀ = ∫_{t_j^{in}}^tδ_j^{−2α}.
*Cutoffs.* ζ ∈ C^∞(ℝ;[0,1]), ζ = 0 on (−∞,⅓], ζ = 1 on [⅔,∞). 𝖫_j := Ω²D_j²g_j², ℓ_j := 4D_jg_j²/R_j², χ_j := χ₀(X/𝖫_j)χ₀(Y/D_j),
η_j(t,X) := ζ(s_j(t)+S_j)χ₀(X/ℓ_j) (j ≥ 2), η₁ := χ₀(X/ℓ₁); ζ_j(t) := ζ(H_j(t−t_j^{in})) if i(j) ≥ 2, ζ_j := 1 if i(j) = 1.
*The strip.* θ_j(t,z) := a_jζ_j(t)G_j(t,O_j^tz/δ_j) for t ≥ t_j^{in}, θ_j := 0 for t < t_j^{in}, where
G_j := χ_jb̃_j(t,Y) for t ≤ t_j^w, G_j := χ_jW_j(s_j(t),λ_jX,Y;η_j(t,X)) for t ≥ t_j^w.
For j ≥ 2 and s_j ≤ −S_j+⅓ we have η_j = 0 and W_j = b̃_j, so G_j is smooth. It is supported in |X| ≤ 𝖫_j, |Y| ≤ D_j, that is, in |z| ≤ ℛ_j, where
(7.5) ℛ_j := 4Ω⁴D_j²w_jR_j,
once g_j ≤ ΩR_j is known. (7.10) below shows ℛ_j ≤ ½; so θ_j is a smooth even function on [0,T]×𝕋².

**7.3. The matrices.** By the homogeneity of 𝒰, D(𝒰θ_j)(t,0) = ν_jζ_jO_j(𝖠_j+𝖤_j)O_j^t. Here 𝖠_j is the matrix of Proposition 5.1(iv) for W_j at η = η_j(t,0) if t ≥ t_j^w, and the matrix with the single entry 𝖠₁₂ = −∂_Y²|D_Y|^{−1}b̃_j(0) if t < t_j^w; in both cases c_* ≤ 𝖠₁₂ ≤ C_*. 𝖤_j is the sum of the error in Lemma 6.1(c), with D = D_j, ℓ = ℓ_j, 𝖫 = 𝖫_j, and of the contribution of the smooth part of the kernel on 𝕋², which is ≤ Cδ_jℛ_j². The hypotheses of Lemma 6.1 hold because D_j ≤ ℓ_j ≤ 4D_j on [t_j^w,T] and 𝖫_j ≥ D_j², by (7.7) and (7.10) below, and because of (ii) in Proposition 5.1. So
(7.6) |𝖤_j| ≤ CΓ_jH_j^{−8}+Cδ_jℛ_j² ≤ H_j^{−7}.

**Lemma 7.1.** There are c₂, C₂ > 0, depending only on b, such that for Γ₁ large the recursion can be carried out for all j ≥ 1, and for all j ≥ 1:
(7.7) g_j(u) ≤ Ωg_j(t) for t_j^{in} ≤ u ≤ t ≤ T; in particular g_j ≥ Ω^{−1} and ν_j ≤ ΩH_j;
(7.8) R_j ≤ H_j^{C₁}, and R_j ≥ H_j^6 if i(j) ≥ 2;
(7.9) |M_j| ≤ C₂ΩH_j on [0,T], and c₂H_jL_j^{−11} ≤ γ_{j+1} ≤ C₂H_jL_j^{−11} on I_j;
(7.10) on [t_j^{in},T]: δ_j^{−2α}+δ_j^{−ϵ} ≤ 2ΩH_j^{1/100}, ∫_{t_j^{in}}^Tδ_j^{−2α}dt ≤ H_j^{−2/5}, ℛ_j ≤ H_j^{−80}; on [t_j^w,T]: ½H_j ≤ ν_j ≤ H_j, ½ ≤ g_j/R_j ≤ 1, T−t_j^w ≤ 2S_j/H_j, d_j ≤ H_j^{−2/5}, |λ_j−λ_{f,j}|+|B_j| ≤ L_j^{−A(9)}.

*Proof.* Induction on j. We assume all statements for indices < j (nothing for j = 1), and prove (7.7), (7.8), (7.10) for j first. Then θ_j can be constructed, and we prove (7.9) for j together with the facts (F1)–(F3) below about v_{j+1}, which are used for (7.7), (7.8) at later steps.

*The relative vector.* For j ≥ 1 and t ≥ t_{j+1}^{in} let v_{j+1} := (g_j(t_{j+1}^{in})/g_j(t))O_j(t)^t𝔳_{j+1}(t). Then v_{j+1}(t_{j+1}^{in}) = (1,0),
(7.11) g_{j+1}(t)/g_{j+1}(u) = (|v_{j+1}(t)|/|v_{j+1}(u)|)·(g_j(t)/g_j(u)),
and, since M_j = M_{j−1}+ν_jζ_jO_j(𝖠_j+𝖤_j)O_j^t and by the computation that gives (7.4),
(7.12) v̇ = [((0,m_j),(0,−2γ_j))+ν_jζ_j(𝖠_j+𝖤_j)]v, v = v_{j+1} (matrices are written by rows).
Let t_j^+ be the time with s_j = −S_j+1 for j ≥ 2, and t₁^+ := 0. The facts are:
(F1) ||v_{j+1}|−1| ≤ 2H_j^{−4} on [t_{j+1}^{in},t_j^+];
(F2) |v_{j+1}(t)| ≥ (1/16)|v_{j+1}(u)| for t_{j+1}^{in} ≤ u ≤ t ≤ T;
(F3) c L_j ≤ log(|v_{j+1}(T)|/|v_{j+1}(u)|) ≤ CL_j for every u ≤ T with s_j(u) ≤ −(7/4)τL_j^{12}, u ≥ t_{j+1}^{in}.

*Proof of (7.7), (7.8) for j ≥ 2.* Let i = i(j) and u ≥ t_j^{in}. By (7.11),
g_j(t)/g_j(u) = (g_i(t)/g_i(u))Π_{k=i+1}^{j}(|v_k(t)|/|v_k(u)|).
If i = 1, g_i = 1. If i ≥ 2, I′_i ⊂ I_{i−1}, so on [t_j^{in},T] γ_i ∈ [0,C₂H_{i−1}] by (7.9), and g_i(t)/g_i(u) ∈ [1,2] because (H_{i−1}/H_i)L_i^{12} is small. There are at most N_ϖ factors with k > i. (F2) gives (7.7). For (7.8) take t = T, u = t_j^{in}. For k = i+1: s_i(u) ∈ [−2τL_i^{12},−(7/4)τL_i^{12}], because ν_i ≤ H_i and ν_i = H_ig_i/R_i ≥ (1−o(1))H_i on I′_i; so (F3) applies. For k ≥ i+2: t_{k−1}^+ ≥ t_{k−1}^w ∈ I_{k−2} ⊂ I′_i, so u ≤ t_{k−1}^+ and |v_k(u)| ∈ [½,2] by (F1); and (F3), applied at t_{k−1}^+ (note −S_{k−1}+1 ≤ −2τL_{k−1}^{12}), gives cL_{k−1}−1 ≤ log|v_k(T)| ≤ CL_{k−1}+1. With (7.3), and c₂, C₂ suitable,
(7.13) c₂K₁(Γ_j−Γ_i)−CN_ϖ ≤ log R_j ≤ C₂K₁(Γ_j−Γ_i)+CN_ϖ.
The upper bound gives R_j ≤ H_j^{C₁}. If i ≥ 2, then Γ_i ≤ ½Γ_j, and log R_j ≥ 7Γ_j−CN_ϖ ≥ 6Γ_j. For j = 1, (7.7) and (7.8) are trivial.

*Proof of (7.10).* log(1/w_j) = Σ_{k≤j}C₃Γ_k+Σ_{k<j}log R_k ≤ (C₁+C₃)Σ_{k≤j}Γ_k ≤ 1.1(C₁+C₃)Γ_j/ϖ, and δ_j^{−1} = g_j/w_j ≤ ΩR_j/w_j ≤ Ωexp(C₄Γ_j/ϖ). With 2α < ϖ/(100C₄) and ϵ = ϖ/(100C₄) this gives the first bound. By (7.2), T−t_j^{in} ≤ 2τL_{i(j)}^{12}/H_{i(j)} ≤ L_j^{12}H_j^{−0.454}, which gives the second. By definition ℛ_j = 4Ω⁴D_j²R_jδ_{j−1}(T)H_j^{−C₃} ≤ 4Ω⁴H_j^{16+C₁−C₃} ≤ H_j^{−80} for j ≥ 2 (δ_{j−1} ≤ Ωw_{j−1} ≤ 1), and similarly for j = 1.
For j = 1 the rest is clear (g₁ = 1, ν₁ = H₁, λ₁ = λ_{f,1}, B₁ = 0). For j ≥ 2: on I_{j−1}, 0 < γ_j ≤ C₂H_{j−1} by (7.9). For T−t ≤ 2S_j/H_j, (7.1) gives t ∈ I_{j−1} and 1 ≤ R_j/g_j(t) ≤ exp(2C₂S_jH_{j−1}/H_j) ≤ 1+L_j^{−A(9)−2}. So ½H_j ≤ ν_j ≤ H_j for these t, the integral of ν_j over [T−2S_j/H_j,T] is ≥ S_j, and t_j^w lies in this interval. Moreover |B_j| ≤ 2|M_{j−1}|/ν_j ≤ 4C₂ΩH_{j−1}/H_j, and d_j ≤ 2ΩH_j^{1/100}·2/H_j.
So the hypotheses (5.1) hold for strip j: d_* = H_j^{−2/5} ≤ e^{−K₉L_j}, since K₉L_j = K₉K₁ϖΓ_j ≤ ¼Γ_j. The function θ_j is defined, and (7.6) holds.

*Proof of (F1).* Let j ≥ 2 and t ≤ t_j^+. There 𝖠_j+𝖤_j is the matrix ((0,β),(0,0)), c_* ≤ β ≤ C_*, up to an error 𝖤′ with |𝖤′| ≤ H_j^{−7}+2C_*r_j(−S_j+1) ≤ 2H_j^{−7}, because e^{−h_jS_j} = H_j^{−8}. Let 𝗆 be the maximum of |v₁|+|v₂| up to time t. By (7.12), exp(−2∫_{u}^{t}γ_j) = g_j(u)²/g_j(t)² ≤ Ω², ν_j ≤ ΩH_j and T ≤ 1,
|v₂| ≤ 2Ω³H_j^{−6}𝗆, |v₁−1| ≤ (2C₂ΩH_{j−1}+C_*ΩH_j)·2Ω³H_j^{−6}𝗆+2ΩH_j^{−6}𝗆.
So |v₁−1|+|v₂| ≤ H_j^{−4}, which gives (F1), and |v₂/v₁| ≤ 2H_j^{−4} at t_j^+. For j = 1 there is nothing to prove, and v₂/v₁ = 0 at t₁^+ = 0 = t₂^{in}.

*Proof of (F2), (F3), (7.9).* On [t_j^+,T] use the time s = s_j; write L, r, S for L_j, r_j, S_j. Here ζ_j = 1. (If i = i(j) ≥ 2, ζ_j = 1 for t ≥ t_j^{in}+1/H_j. The left endpoints of I′_i and I_i have distance τL_i^{12}/H_i > 1/H_j, and t_j^+ ∈ I_{j−1} ⊂ I_i.) We get v_s = 𝖢v with
(7.14) ½c_* ≤ 𝖢₁₂ ≤ 2C_*, |𝖢₁₁|+|𝖢₂₂| ≤ 2C_*r+L^{−100}, c_*r−L^{−100} ≤ 𝖢₂₁ ≤ C_*r+L^{−100},
by Proposition 5.1(iv) at η = 1, (7.6) and (|m_j|+2|γ_j|)/ν_j ≤ 12C₂ΩH_{j−1}/H_j ≤ ½L^{−100}. For z = v₂/v₁, z_s = 𝖢₂₁+(𝖢₂₂−𝖢₁₁)z−𝖢₁₂z², and |z| ≤ 2H_j^{−4} at the initial time.
(α) *−L^{−30} ≤ z ≤ K(r^{1/2}+L^{−40}) with K = K(b).* The upper barrier is nondecreasing in s, and on it z_s ≤ (3C_*+2)(r+L^{−80})−½c_*K²(r+L^{−80}) < 0. While −L^{−30} ≤ z ≤ 0 we have z_s ≥ −L^{−100}−(2C_*r+L^{−100})L^{−30}−2C_*L^{−60}; as ∫r ds ≤ r₀/h ≤ CL^{−10} and the length is ≤ L^{14}, z stays ≥ −2H_j^{−4}−CL^{−40}. (It is essential here that the errors in 𝖢₂₁ are much smaller than S^{−2}.)
(β) (log v₁)_s = 𝖢₁₁+𝖢₁₂z. By (α) its integral over any subinterval is ≥ −∫(2C_*r+L^{−100}+2C_*L^{−30})ds ≥ −CL^{−10} and ≤ C∫(r+r^{1/2}+L^{−40})ds+1 ≤ CL, since ∫r^{1/2}ds ≤ 2r₀^{1/2}/h ≤ CL. As v₁ ≤ |v| ≤ (1+z²)^{1/2}v₁ and z² ≤ CL^{−22}, this and (F1) prove (F2), even with ½ in place of 1/16, and the upper bound in (F3).
(γ) *There are c, C with cL^{−11} ≤ z ≤ CL^{−11} for s ≥ −(3/2)τL^{12}.* For s ≥ −2τL^{12} we have r ≥ e^{−1}r₀, because 2τλ_f ≤ 1. If z ≤ c′L^{−11} with c′ small, then z_s ≥ ½e^{−1}c_*L^{−22} by (7.14) and (α). So z reaches the height c′L^{−11} in time ≤ CL^{11} < ¼τL^{12} after s = −(7/4)τL^{12}, and stays above it. The upper bound is (α). By (γ) the integral of 𝖢₁₂z over [−(3/2)τL^{12},0] is ≥ cL, and with (β) this gives the lower bound in (F3).
On I_j we have s_j ≥ −τL_j^{12}, as ν_j ≤ H_j there. By (γ) and |z_s| ≤ CL^{−22}, (d/ds)log|v| = 𝖢₁₁+𝖢₁₂z+zz_s/(1+z²) ∈ [cL^{−11},CL^{−11}]. Now γ_{j+1} = γ_j+ν_j(d/ds)log|v_{j+1}| with ½H_j ≤ ν_j ≤ H_j and 0 ≤ γ_j ≤ C₂H_{j−1} ≤ L_j^{−100}H_j. This proves the second part of (7.9). The first part follows from |M_j| ≤ Σ_{k≤j}ν_k|𝖠_k+𝖤_k| ≤ CΩΣ_{k≤j}H_k. All constants c, C here depend only on b, so c₂, C₂ can be fixed at the beginning. ∎

---

## 8. The force; proof of Theorem 1

Let θ := Σ_jθ_j. Since θ_j = 0 for t < t_j^{in} → T, the sum is locally finite on [0,T), and θ ∈ C^∞([0,T)×𝕋²) is even. Define f by the equation. We use the C^{1,ϵ} norm on 𝕋², and
(8.1) ‖g‖_{C^{1,ϵ}} ≤ C(‖g‖_{C¹}+‖g‖_{C¹}^{1−ϵ}‖g‖_{C²}^{ϵ}).

**8.1. Bounds for θ_j.** δ_j ≥ Ω^{−1}δ_j(T), a_j/δ_j = ν_j ≤ ΩH_j, and by (7.5), the choice of w_j and (7.8)
(8.2) ℛ_j/δ_j(T) = 4Ω⁴D_j²R_j² ≤ H_j^{17+2C₁}, ℛ_j/δ_{j−1}(T) = 4Ω⁴D_j²R_jH_j^{−C₃} ≤ H_j^{−83−9C₁} (j ≥ 2).
By Proposition 5.1(ii), Lemma 6.1(d) and scaling, for 0 ≤ n ≤ 3 and all t,
(8.3) |D^nθ_j|+|D^n𝒰θ_j| ≤ Ca_jδ_j^{−n}, |∇θ_j(z)| ≤ Ca_jδ_j^{−2}|z|, |D^n𝒰θ_j(z)| ≤ Ca_jℛ_j²|z|^{−2−n} for 2ℛ_j ≤ |z| ≤ π.
(The second bound holds because θ_j is even. The third follows from the size of the support. The smooth part of the kernel on 𝕋² contributes ≤ Ca_jℛ_j² to all derivatives.) In this section C depends on α and b only; Γ₁ is chosen after α, so C ≤ H₁^{1/1000}.
Write u_k = 𝒰θ_k and 𝓔_j(z) := Σ_{k<j}u_k(z)−M_{j−1}z near the origin. Then f = Σ_jE_j+Σ_j𝓔_j·∇θ_j+Σ_{j<k}u_k·∇θ_j, where
E_j := ∂_tθ_j+M_{j−1}z·∇θ_j+u_j·∇θ_j+Λ^{2α}θ_j.

**8.2. The own error E_j.** *‖E_j(t)‖_{C^{1,ϵ}} ≤ H_j^{−2} for all j and t.*
In the coordinates (X,Y), with V[G] = 𝒰_{ℝ²}G and by (7.4), up to the smooth parts of the kernels on 𝕋², E_j = a_j𝖦(t,O_j^tz/δ_j),
𝖦 = ζ̇_jG_j+ζ_j{𝒜_jG_j+ζ_jν_jV[G_j]·∇G_j+δ_j^{−2α}(−Δ)^αG_j}.
*(1) t ≤ t_j^w.* G_j = χ_jb̃_j, and 𝒜_j(X/𝖫_j) = m_jY/𝖫_j because 𝖫̇_j = 2γ_j𝖫_j. So the bracket is
b̃_jm_jY∂_Xχ_j+ζ_jν_jV[G_j]·∇G_j+δ_j^{−2α}((−Δ)^αG_j−χ_j|D_Y|^{2α}b̃_j).
Apply Lemma 6.1 with W = b̃_j(t,Y), η₀ = 0, D = ℓ = D_j; V_λ[b̃_j]·∇_λb̃_j = 0. As |Yb̃_j| ≤ C, |m_j| ≤ 2C₂ΩH_{j−1} and log 𝖫_j ≤ CΓ_j, the bracket and its derivatives of order ≤ 2 in (X,Y) are ≤ C(ΩH_{j−1}D_j^{−2}+(ΩH_j+ΩH_j^{1/100})Γ_jD_j^{−1}) ≤ H_j^{−6}.
*(2) t ≥ t_j^w.* Here ζ_j = 1. Let [Q](X,Y) = Q(s_j,λ_jX,Y;η_j(t,X)). By 𝒜_j(λ_jX) = λ_jm_jY = ν_jλ_jB_jY and the definition of 𝓔[W],
𝒜_j[W_j] = ν_j[∂_sW_j+λ_jB_jY∂_xW_j]+[∂_ηW_j]𝒜_jη_j = ν_j[𝓔[W_j]−V_{λ_j}[W_j]·∇_{λ_j}W_j]−δ_j^{−2α}[(−Δ_{λ_j})^αW_j]+[∂_ηW_j]𝒜_jη_j.
So the bracket is the sum of
 (a) [W_j]m_jY∂_Xχ_j, bounded by CΩH_{j−1}D_j^{−2};
 (b) χ_j[∂_ηW_j]𝒜_jη_j, 𝒜_jη_j = ν_jζ′(s_j+S_j)χ₀(X/ℓ_j)+ζχ₀′(X/ℓ_j)m_jY/ℓ_j. Since |Y∂_ηW_j| ≤ C, the second term gives ≤ CΩH_{j−1}D_j^{−1}. The first is present only for −S_j ≤ s_j ≤ −S_j+1 and j ≥ 2, where |∂_ηW_j| ≤ Cr_j(−S_j+1) ≤ CH_j^{−8}; it gives ≤ CH_j^{−7};
 (c) ν_jχ_j[𝓔[W_j]], bounded by H_jd_*^{16} = H_j^{1−32/5};
 (d) ν_j(V[G_j]·∇G_j−χ_j[V_{λ_j}[W_j]·∇_{λ_j}W_j]) and δ_j^{−2α}((−Δ)^αG_j−χ_j[(−Δ_{λ_j})^αW_j]), bounded by C(H_j+ΩH_j^{1/100})Γ_jD_j^{−1} by Lemma 6.1.
The same bounds hold for the derivatives of order ≤ 2 in (X,Y). So the bracket is ≤ H_j^{−5} in C²(ℝ²).
*(3) Insertion.* ζ̇_j ≠ 0 only if i(j) ≥ 2 and t ∈ [t_j^{in},t_j^{in}+1/H_j]. There g_j ≤ 2, as |γ_j| ≤ |M_{j−1}| ≤ C₂ΩH_{j−1}, so δ_j ≥ ½w_j. The term a_jζ̇_jG_j has C^{1,ϵ} norm ≤ CH_ja_jw_j^{−1−ϵ} = CH_j²R_j^{−1}w_j^{−ϵ} ≤ H_j^{−3}, by (7.8) and (7.10).
*Conclusion.* For a function g(X,Y), ‖g(O^t·/δ)‖_{C^{1,ϵ}} ≤ Cδ^{−1−ϵ}‖g‖_{C²}. The bracket contributes ≤ Ca_jδ_j^{−1−ϵ}H_j^{−5} = Cν_jδ_j^{−ϵ}H_j^{−5} ≤ H_j^{−3}. The smooth parts of the kernels on 𝕋² contribute (smooth field of size Ca_jℛ_j²)·∇θ_j, with C^{1,ϵ} norm ≤ Ca_jℛ_j²a_jδ_j^{−2−ϵ} = Cν_j²ℛ_j²δ_j^{−ϵ}, and a smooth function of size Ca_jℛ_j². Both are ≤ H_j^{−3}, since ℛ_j ≤ H_j^{−80}. Away from |z| ≤ 1 the function Λ^{2α}θ_j is smooth with bounds Ca_jℛ_j². ∎

**8.3. Older velocity on strip j.** *‖𝓔_j·∇θ_j‖_{C^{1,ϵ}} ≤ H_j^{−2} for j ≥ 2.*
u_k is odd, so D²u_k(0) = 0 and by (8.3) and Taylor's formula |D^n𝓔_j(z)| ≤ C|z|^{3−n}Σ_{k<j}ν_kδ_k^{−2} for n = 0, 1, 2. As ν_k ≤ ΩH_k, δ_k ≥ Ω^{−1}δ_k(T), and δ_k(T)^{−2}H_k grows at least geometrically in k, the sum is ≤ 2Ω³H_{j−1}δ_{j−1}(T)^{−2}. On the support of θ_j, |z| ≤ ℛ_j, and ℛ_j ≥ δ_j. So the C¹ norm of 𝓔_j·∇θ_j is ≤ CΩ³H_{j−1}δ_{j−1}(T)^{−2}ℛ_j³a_jδ_j^{−2}, the C² norm is at most 1/δ_j times this, and by (8.1)
‖𝓔_j·∇θ_j‖_{C^{1,ϵ}} ≤ CΩ³H_{j−1}(ℛ_j/δ_{j−1}(T))²(ℛ_j/δ_j)ν_jδ_j^{−ϵ} ≤ CΩ^6H_j^{1−166−18C₁+17+2C₁+1+1/100} ≤ H_j^{−2}. ∎

**8.4. Younger velocity on strip j.** *For k > j, ‖u_k·∇θ_j‖_{C^{1,ϵ}} ≤ H_k^{−2}.*
By (7.7) and (8.2), ℛ_k/δ_j ≤ Ωℛ_k/δ_{k−1}(T) ≤ ΩH_k^{−83−9C₁}.
For |z| ≤ 2ℛ_k use |D^nu_k| ≤ Ca_kδ_k^{−n}, |∇θ_j| ≤ Ca_jδ_j^{−2}ℛ_k, |D²θ_j| ≤ Ca_jδ_j^{−2}, |D³θ_j| ≤ Ca_jδ_j^{−3} and δ_k ≤ ℛ_k ≤ δ_j. The derivatives of order ≤ 1 of the product are ≤ Cν_ka_jδ_j^{−2}ℛ_k = Cν_kν_jℛ_k/δ_j, those of order 2 are ≤ Cδ_k^{−1} times this.
For |z| ≥ 2ℛ_k use the last bound in (8.3) for u_k. For 2ℛ_k ≤ |z| ≤ δ_j, |∇θ_j| ≤ Ca_jδ_j^{−2}|z|; the derivatives of order ≤ 1 of the product are ≤ Ca_kℛ_k²a_jδ_j^{−2}|z|^{−2} ≤ Ca_ka_jδ_j^{−2}, and those of order 2 are ≤ Ca_ka_jδ_j^{−2}ℛ_k^{−1}. For |z| ≥ δ_j the derivatives of order ≤ 1 are ≤ Ca_kℛ_k²δ_j^{−2}·a_jδ_j^{−2} ≤ Ca_ka_jδ_j^{−2}, and those of order 2 are ≤ Cδ_j^{−1} times this. (Here a_ka_jδ_j^{−2} = ν_kν_jδ_k/δ_j.)
With (8.1), ‖u_k·∇θ_j‖_{C^{1,ϵ}} ≤ Cν_kν_j(ℛ_k/δ_j)δ_k^{−ϵ} ≤ CΩ^4H_k^{2+1/100−83} ≤ H_k^{−2}. ∎

**8.5. End of the proof.** Order the terms of f by the larger index: f = Σ_kf_k, f_k := E_k+𝓔_k·∇θ_k+Σ_{j<k}u_k·∇θ_j. By 8.2–8.4 sup_t‖f_k(t)‖_{C^{1,ϵ}} ≤ (k+1)H_k^{−2}, which is summable. Every f_k is smooth on [0,T]×𝕋², because the functions θ_j are smooth up to the time T. So f extends to a function in C([0,T];C^{1,ϵ}(𝕋²)), and f ∈ C^∞([0,T)×𝕋²).
*The integral of the gradient.* Let t ∈ [t_j^+,T), j ≥ 2. By Proposition 5.1(ii) and |b̃_j−b| ≤ C_αH_j^{−2/5} (with derivatives), W_j(s,0,Y;1) differs from b(Y) by O(L_j^{−20}) in C¹. Take Y₀ ∈ (1,1+ε₀) with b′(Y₀) ≠ 0 and let z be the point with coordinates (0,Y₀) in the frame of strip j. There |∇θ_j| ≥ cν_j ≥ ½cH_j. For k > j, θ_k = 0 near z, because ℛ_k < δ_j. For k < j, |∇θ_k(z)| ≤ Ca_kδ_k^{−2}|z| ≤ CΩH_kδ_j/δ_k, and ΩΣ_{k<j}H_kδ_j/δ_k ≤ 1, since δ_j ≤ 2δ_j(T) ≤ 2ℛ_j, δ_k ≥ Ω^{−1}δ_{j−1}(T) and (8.2). So ‖∇θ(t)‖_∞ ≥ ¼cν_j(t) on [t_j^+,T), and
∫₀^T‖∇θ(t)‖_∞dt ≥ ¼c∫_{t_j^+}^Tν_jdt = ¼c(S_j−1) → ∞ as j → ∞.
This proves Theorem 1, except for the bound by κ and the last sentence, which are in 9.1 and 9.2. ∎

---

## 9. Complements

**9.1. Small force.** By 8.5, sup_t‖f(t)‖_{C^{1,ϵ}} ≤ Σ_k(k+1)H_k^{−2} ≤ CH₁^{−2}. So for given κ > 0 this is ≤ κ if Γ₁ is large. (The strips with i(j) = 1 are part of the datum θ(0,·); for them E_j contains no insertion term.)

**9.2. Zero datum.** Near t = 0 only the finitely many strips with i(j) = 1 are present, since t_j^{in} > 0 if i(j) ≥ 2; so θ is smooth near t = 0, up to t = 0. Extend θ to a function in C^∞([−½,T)×𝕋²), even in x, multiply it for t < 0 by a smooth function of t that is 1 near 0 and 0 near −½, and define f on [−½,0] by the equation. This f is smooth. Shift the time by ½. As T ≤ ½ for Γ₁ large, the new time is ≤ 1. (Here the force is not small.)

**9.3. Without dissipation, and in the plane.** If the term Λ^{2α}θ is omitted, put d_j = 0, b̃_j = b; Section 5 reduces to W = θ_{Z₀} (Proposition 4.1, with u₀ = 0, and Step 5), and all other sections apply with simplifications. In ℝ² the same functions θ_j, which have compact support, give the statement with θ(t,·) ∈ C_c^∞(ℝ²); there are no periodic corrections.

**9.4. The meaning of the condition on f.** *Let θ ∈ C^∞([0,T′)×𝕋²) solve the equation with f ∈ L¹(0,T′;C^{1,ϵ}). If ∫₀^{T′}‖∇θ‖_∞dt < ∞ then sup_{t<T′}‖θ(t)‖_{C^{1,ϵ}} < ∞.* So in Theorem 1 the solution leaves the class C^{1,ϵ} at the time T although the force stays in it, and the equation is locally well posed in this class. (This remark is not used in the proof.)
Proof. Let g = ∇θ, u = 𝒰θ, δ_hg(x) = g(x+h)−g(x), Q = δ_hg/|h|^ϵ, ψ(t) = ‖Q(t)‖_∞. From g_t+u·∇g+Λ^{2α}g = −(∇u)^tg+∇f and δ_h(u·∇g) = u·∇_xδ_hg+δ_hu·∇_hδ_hg we get
Q_t+u·∇_xQ+δ_hu·∇_hQ+Λ_x^{2α}Q = −ϵ(δ_hu·h)|h|^{−2}Q+|h|^{−ϵ}δ_h(−(∇u)^tg+∇f).
By the maximum principle ψ′ ≤ ϵ‖∇u‖_∞ψ+‖∇u‖_∞ψ+[∇u]_ϵ‖g‖_∞+[∇f]_ϵ. Now [∇u]_ϵ ≤ C_ϵψ and ‖∇u‖_∞ ≤ C_ϵ(1+‖g‖_∞)(1+log(2+ψ)). So ψ′ ≤ C_ϵ(1+‖g‖_∞)(1+log(2+ψ))ψ+‖f‖_{C^{1,ϵ}}, and ψ stays bounded. ∎

**9.5. Proof of Lemma R.** Energy estimate (commutator estimate, H^{m−1} ⊂ L^∞ for m ≥ 3): (d/dt)‖θ‖²_{H^m}+2‖Λ^αθ‖²_{H^m} ≤ C_m‖θ‖³_{H^m}. So there is τ = τ(A,m) ∈ (0,T) with ‖θ(t)‖_{H^m} ≤ 2A on [0,τ] and ∫₀^τ‖θ‖²_{H^{m+α}}dt ≤ C(A). At order s > m the right side is C_s‖θ‖_{H^m}‖θ‖²_{H^s}. Going from s to s+α on successive subintervals of [0,τ], finitely many times, we get ‖θ(τ)‖_{H^{m+2}} ≤ C′(A).
Suppose the supremum is infinite. Then there are data θ₀^n with ‖θ₀^n‖_{H^m} ≤ A and sup_{[0,T]}‖θ^n‖_{H^m} → ∞; for large n the supremum is attained after τ. A subsequence of θ^n(τ) converges in H^{m+1} to some φ ∈ H^{m+2}. The solution Φ with datum φ exists for a short time and is smooth for positive times; by hypothesis it is global. It is bounded in H^{m+1} on [0,T]. For f = θ^n(τ+·)−Φ, (d/dt)‖f‖_{H^m} ≤ C(‖Φ‖_{H^{m+1}}+‖f‖_{H^m})‖f‖_{H^m} and ‖f(0)‖_{H^m} → 0. So sup_{[0,T]}‖f‖_{H^m} → 0, a contradiction. ∎
*Use.* To prove blow-up without force for one α > 0 it is enough to construct, for some A and T and for every J, a datum in the ball ‖θ₀‖_{H³} ≤ A for which ‖∇θ‖_∞ reaches the size J before the time T.

---

## 10. Bearing on N164, and what stays open

N164 asks: for fixed 0 < α < ½ and smooth data, is every solution of the equation *without force* global? **Theorem 1 does not answer this.** What it adds:
– a singularity for the supercritical dissipative SQG equation, for all small α, within a class of forces in which the equation is well posed; the force may be small in this class;
– the mechanism of [S] (slowly growing waves on thin strips) is compatible with a dissipation Λ^{2α}, if the strips do not have to survive from time 0.
What stays open: f = 0; every α that is not small; forces that are C^∞ up to the time T.

**Why the method does not give f = 0** (heuristic, details in `KILLTESTS.md`). If all strips are present at time 0, then (1) strips of width w are damped by exp(−cw^{−2α}), so the widths cannot decrease faster than a power of L_j, while the wave of one strip compresses only labels below a multiple of 1/L_j²; (2) the waves are damped by exp(−cR_j^{4α}) and have to be regained by a long phase of growth, in which faster waves amplify every error; (3) the plateau of the older strip is not preserved by the dissipation. Each point has a repair at the level of exponents, but together they need new propositions (preparation of the data through nonlinear flow maps, structure of the younger strips, prescribed coefficients) that are not proved. By Lemma R finite cascades would suffice.

---

## 11. Literature

Searched on 22 December 2026 (web, arXiv, two preprint servers; phrasings with "supercritical", "dissipative", "forced", "force", "singularity", "blow-up", "SQG").
– D. Córdoba, L. Martínez-Zoroa, F. Zheng, *Finite time blow-up for the hypodissipative Navier–Stokes equations with a force in L¹_tC^{1,ε}_x∩L^∞_tL²_x*, Arch. Ration. Mech. Anal. 250 (2026), 38; arXiv:2407.06776 (abstract, Theorem 1 and introduction read). Model for the statement of Theorem 1; the mechanism there is different.
– D. Córdoba, Ó. Domínguez, J. Lucas-Manchón, L. Martínez-Zoroa, *Blow-up at finite time for the generalized SQG equations in the Sobolev well-posedness regime*, arXiv:2608.17192 (introduction and Theorem 1 read). Forced, no dissipation, velocity γ ∈ (0,1) derivatives more singular than for SQG. The authors say explicitly that SQG (γ = 0) is outside the scope of their approach.
– D. Li, J. Rodrigo, *Blow up for the generalized surface quasi-geostrophic equation with supercritical dissipation*, Comm. Math. Phys. 286 (2009), 111–124 (abstract read). A different equation: according to the review in the MaRDI portal the analysis is for radial solutions of constant sign, which are stationary for the inviscid SQG equation.
– D. Córdoba, L. Martínez-Zoroa, *Global unique solutions with instantaneous loss of regularity for SQG with fractional diffusion*, arXiv:2303.07178 (Theorem 1.1 read): rough data, solution smooth for t > 0; no singularity from smooth data.
– F. Mengual, M. Solera, *Sharp nonuniqueness for the forced 2D Navier–Stokes and dissipative SQG equations*, arXiv:2601.00331 (abstract and Theorem 1.1 read): non-uniqueness with a force, not a singularity of a smooth solution.
– M. Coti Zelati, V. Vicol, arXiv:1410.3186: no blow-up for given data if α is close to ½.
– [S] and the two unverified manuscripts for the plane (X. Xu; Z. Wang) treat α = 0, f = 0.
**Verdict.** Theorem 1: NEW AS FAR AS WE CAN TELL. Lemma R: standard argument (compare T. Tao, *A quantitative formulation of the global regularity problem for the periodic Navier–Stokes equation*, Dyn. Partial Differ. Equ. 4 (2007)); no novelty claimed.
**Credit.** The strips, the slowly growing wave near the end of the unstable band, and its linear and weakly nonlinear theory are due to [S]. The idea to use a force of class C^{1,ε} in this kind of construction is due to Córdoba, Martínez-Zoroa and Zheng.

---

## 12. The steps an auditor should attack hardest

1. **Proposition 3.1**: the count of powers of L (Step 5) with S ≤ L^{14}, and the statement that the first order terms cannot map |k| = 1 into |k| = 1; the use of [S], (7.15), at k = 1 and of the positivity of 𝓑_κ for |k| ≥ 2.
2. **(5.3)**: the constant in e^{C′_lL} must not depend on α; the growth of DΨ near the hyperbolic points is only e^{CL}, because ∫r^{1/2}ds ≤ CL.
3. **Step 3 of Section 5**: the loss of derivatives (10 per step, 16 steps) and the claim that every new error has a factor d_* or is quadratic.
4. **Order of the constants in 7.1**: K₉ must be known before ϖ; C₁, C₃, C₄ must not depend on ϖ; Ω depends on ϖ, but Γ₁ is chosen after it.
5. **(7.7)–(7.8)**: the number of factors is bounded by N_ϖ for all j; the behaviour of v_k at the time t_j^{in} (is strip k−1 still without a wave?).
6. **Lemma 6.1**: the region ℓ ≤ |X| ≤ 𝖫, where the amplitude of the strip is reduced but the wave is absent; the slowly varying amplitude η(X) of the wave.
7. **8.3 and 8.4**: the exponents, in particular C₃ = 100+10C₁.
8. **Is the statement trivial?** The force is in C^{1,ϵ} uniformly up to the time T, and by 9.4 the equation cannot leave this class before ∫‖∇θ‖_∞ diverges.

**Checks made before the release of this file** (they do not replace the audit). Three independent hostile readings: Sections 2–5; Sections 6–9; consistency with known theorems, bookkeeping of all exponents, and numerical tests. They found no error; the gaps they found were local and have been repaired in this version. The numerical tests (not used in the proof): for smooth fronts of width 0.3, λ_c = 0.6194, 𝖠₁₂ = 0.554, 𝖠₂₁/r = 0.0434 > 0; in the full nonlinear periodic equation the wave grew at the rate h and a line parallel to the strip was stretched by the factor 16.40, against 16.40 predicted by the linear flow at the origin; the inequalities among exponents in Sections 7, 8 hold simultaneously for sample values of the constants; the errors in Lemma 6.1 were O(D^{−1}log 𝖫) in three examples.

---

## 13. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\textbf{Partial result (blow-up with a small $C^{1,\epsilon}$ force); the question itself is open.}
Write $\Lambda=(-\Delta)^{1/2}$.
\begin{theorem*}
There are $\alpha_0,\epsilon\in(0,\frac14)$ such that for all $\alpha\in(0,\alpha_0)$ and $\kappa>0$ there are $T\in(0,1]$,
$\theta\in C^\infty([0,T)\times\T^2)$ and $f\in C^\infty([0,T)\times\T^2)\cap C([0,T];C^{1,\epsilon}(\T^2))$ with
$\sup_t\|f(t)\|_{C^{1,\epsilon}}\le\kappa$,
\[
\theta_t+u\cdot\nabla\theta+(-\Delta)^{\alpha}\theta=f,\quad u=\nabla^\perp\Lambda^{-1}\theta,\qquad
\int_0^T\|\nabla\theta(t)\|_\infty\,dt=\infty .
\]
Without the bound by $\kappa$ one can take $\theta(0,\cdot)=0$.
\end{theorem*}
The equation is locally well posed in $C^{1,\epsilon}$ with such forces, so the singularity is not contained in the force.
This is the analogue of a theorem of C\'ordoba, Mart\'inez-Zoroa and Zheng \cite{CMZ} for the hypodissipative Navier--Stokes equations.
\emph{Idea of the proof.} Strips of width $\delta_j\to0$ and amplitude $a_j$, $a_j/\delta_j=H_j\to\infty$, are nested around the origin.
A strip carries a slowly growing wave (Silvestre \cite{S}) whose velocity stretches the next strips.
Strip $j$ is inserted by the force when it is still wide, so that the dissipation removes only a fraction $H_j^{-1/3}$ of it,
and its wave is inserted at the end with amplitude $H_j^{-8}$.
Each strip is an explicit approximate solution with relative error $H_j^{-5}$; the errors form the force.
The proof uses the linear and weakly nonlinear theory of one periodic wave in \cite{S} (an unrefereed manuscript, read twice in full in this project).

\textbf{What remains open.} The equation without force, for every $\alpha\in(0,\frac12)$. The construction does not extend directly:
strips and waves that are present at time $0$ are damped too strongly. For $\alpha>0$ it would suffice to construct, for data in a fixed ball
of $H^3$ and on a fixed time interval, solutions with arbitrarily large gradient.
\bibitem{S} L.~Silvestre, \emph{Formation of singularities for the surface quasi-geostrophic equation}, preliminary version, December 2026.
\bibitem{CMZ} D.~C\'ordoba, L.~Mart\'inez-Zoroa, F.~Zheng, \emph{Finite time blow-up for the hypodissipative Navier--Stokes equations with a force in $L^1_tC^{1,\varepsilon}_x\cap L^\infty_tL^2_x$}, Arch.\ Ration.\ Mech.\ Anal.\ \textbf{250} (2026), 38; arXiv:2407.06776.
```

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 1a6d7beb1b6d848bdeefe7ffc2c4d623). Items 1–5 are the fixes F1–F5 of `audit_hostile_A.md`, Section 7; items 6 and 7 come from the third reading. They concern the wording of Sections 9.4, 10, 11 and 13. No statement and no proof changes. Section 13 is superseded by the sheet N164.

1. (F1, scope; Section 13) The first words must say that the result is about the equation with a force, and that the question without a force stays open for every α ∈ (0,½).
2. (F2; 9.4, Sections 10 and 13) "The equation is locally well posed in this class" is not proved here: 9.4 is an estimate for smooth solutions. Read: as long as ∫‖∇θ‖_∞dt and ∫‖f‖_{C^{1,ϵ}}dt are finite, the norm of θ in C^{1,ϵ} stays bounded.
3. (F3; Section 13) "removes only a fraction H_j^{−1/3}": by (7.10) the fraction is at most H_j^{−2/5}.
4. (F4; Section 13) The statement of the theorem must say that its proof uses Sections 6–8 of the unrefereed manuscript [S].
5. (F5; Section 13) The sheet must also cite arXiv:2608.17192, Li–Rodrigo (2009) and Constantin–Tarfulea–Vicol, Comm. Math. Phys. 335 (2015), 93–141 (forced critical SQG: global regularity for forces in L^∞∩H¹ that do not depend on time).
6. (Credit; Sections 1, 11 and 13) Singularities with a force that stays in C^{1,ε} were constructed earlier by D. Córdoba and L. Martínez-Zoroa for the 3D Euler equations, *Blow-up for the incompressible 3D-Euler equations with uniform C^{1,1/2−ε}∩L² force*, arXiv:2309.08495 (September 2023); the paper with F. Zheng adds the dissipation and refers to it.
7. (Independence) `blind_reconstruction_A.md` proves Theorem 1 by another, elementary method, without the manuscript [S], and with α₀ = 1/3200000, ϵ = 1/400000. So "α₀ is not estimated" (Sections 0 and 10) refers only to the proof in this file.
