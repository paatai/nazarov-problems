Curated by Paata Ivanisvili

# N066, Proposition 25 of the second text: statement (Part A) and list of lemmas without proofs (Part B)

Part A alone is level 1; Parts A and B are level 2. Statements are copied from `constructor_A2.md` (md5 8959d8d6d06d62ece202031ef97cd8bc), Sections 3-9; all proofs are left out.
*Allowed:* this file; the first text `n066_T3_audit_version.md`, quoted as [A] (md5 257a6de7a7a50af42cd113b8e9d35d25), complete, also with its proofs (it passed a hostile audit and a blind reconstruction); the paper of Nazarov, Sodin and Volberg, quoted as [NSV]. *Not allowed:* the other files `n066_D2_*`, `n066_A3_*`, the audits, the folder `targets/neighbour-tail-order-2`.
All notation (separatrix, clock, leg, stop, slow interval, exit phase, constraint times, V_g, phi_{f,gamma,g}, F, c = c_R + i c_I, x, rho, eta, the constants C_1', ..., C_6', Y_0, L_1, D_1, m, Lambda, the set 𝒜 of frequencies, t_i^♯, properties (Z2), (Z3)) is that of [A], Sections 6 and 7. The sign conventions are those of [A].

## Part A. Setting and statement

**3.1. The good event.** Let M be large, M^{C_4} ≤ T ≤ e^{M}, K = C_1M², and let Y_0, L_1, D_1, m, Λ be the powers of K in (7.1), with C_1' ≥ 10^5 and each C_j' a sufficiently large multiple of C_{j−1}' (see 5.1). Now T is not tied to K; we take C_4 ≥ 2C_6'+1, so that T ≥ K^{C_6'}. As before Δ = T/K^{60}, G = e^{Δ/100}.
Put c_* = 1/2000, R_T = (4MT)^{1/2}+10. Let 𝒢_T be the event that
 (g1) U ≤ M in D(0,R_T+10), and |ξ_k| ≤ e^{M}(1+k) for all k ≥ 0;     (g4) ||F(s)|−1| ≥ G^{−c_*} for every critical point s ∈ D(0,2) of U.
**3.2. Regularity along γ.** Since U decreases along γ, −M ≤ U ≤ M on γ((−∞,T]), and by Cauchy–Schwarz
     |γ(r)−γ(r')| ≤ (2M|r−r'|)^{1/2},  r, r' ≤ T.                                             (3.1)
So γ((−∞,T]) ⊂ D(0,R_T), and the bounds (7.2) of [A] hold at all points γ(r), r ≤ T. Lemmas 8(i), 9(i), 14, 15, 16 of [A] hold for such curves. *(Given; checked by two readers.)*
**3.3. Lemmas 17–19.** Let ‖g‖_* = sup{|g_w(ζ)| : |w| ≤ R_T, |ζ| ≤ 8}. If ‖g‖_* ≤ M, then again |h|, |h'|, |h''| ≤ H = e^{3M} near γ. Lemmas 17, 18, 19 of [A] hold with these data. *(Given; checked by two readers.)*
Let 𝓕_4 be the event that 𝒢_T holds and that there are a saddle s ∈ D(0,1) and a descending separatrix γ of s, clock at K^{−5}, with U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2.

> **Proposition 25.** Let f ∈ 𝒢_T, let γ be a separatrix as in 𝓕_4 with a leg [r_a,r_2] as in Lemma 15, and let 𝔇 = {t_1,…,t_k} be as in 7.2, t_{k+1} = r_a, t_{k+2} = r_2. There is an entire function g_1 with Fock norm 1 such that V_{g_1}(t_i) = 0 for 1 ≤ i ≤ k+2 and |φ''_{f,γ,g_1}(0)| ≥ exp(−Λ⁵).

(In [A], Proposition 20, the same is proved for curves that stay in D(0,M). Here the curve may travel as far as (2MT)^{1/2}.)

## Part B. List of lemmas (statements only; every one has to be proved, or replaced by another argument)
### B1. Test functions, choice of the frequency
**4.1. Test functions.** Let u = z−s, u(r) = γ(r)−s, and let p_f be the Taylor polynomial of f of degree Λ⁴ at the point 0. We use h = e^{ζu}u²Υ(u)·p_f/f with a polynomial Υ of degree ≤ Λ and ζ ∈ 𝒜 (Section 7.6). Then hf is entire, and as in 7.6 ‖hf‖ ≤ exp(CΛ⁴)·(largest coefficient of Υ). Let r_Λ = 100MΛ². By (3.1)
     |u(r)| ≤ 1+(2Mr)^{1/2} for 0 ≤ r ≤ T,    |u(r)| ≤ 15MΛ for r ≤ r_Λ.                                     (4.1)
On the 1/K-neighbourhood of γ((−∞,T]) |p_f/f| ≤ e^{4M}, and p_f/f = 1+O(e^{−Λ³/2}) on that of γ((−∞,r_Λ]).
Put J(r) = J_ζ(r) = Re(ζu(r))−r and Ψ = Ψ(ζ) = max_{[0,r_2]}J_ζ. By (4.1) J_ζ(r) ≤ −r/2 for r ≥ r_Λ. As in (7.14),
     Ψ ≥ 40Λϱ_0;   J(r) ≥ Ψ−Λϱ_0 implies |u(r)| ≥ 10ϱ_0, 2/K² ≤ r ≤ r_Λ.                                    (4.2)
As in 7.6 let x = |X(γ(r))|, y = ζX(γ(r)), w = e^{2r}x^{−2}, V_h(r) = ∫_{−∞}^re^{−2v}d[h(γ(v))], and for h_1, h_2 with V_{h_j}(t_i) = 0, 1 ≤ i ≤ k+2,
     𝔔(h_1,h_2) = (1/2i)∫_{−∞}^{r_2}w[conj(V_{h_1})V̇_{h_2}−V_{h_2}conj(V̇_{h_1})+2iα̇conj(V_{h_1})V_{h_2}]dr.                       (4.3)
Then 𝔮(h) = −4𝔔(h,h) (see (7.11)). By Lemma 19, as in (7.13), *Proposition 25 follows if we find h_1, h_2 of the form 4.1 with V_{h_j}(t_i) = 0 for 1 ≤ i ≤ k+2, with polynomials Υ whose largest coefficient is ≤ exp(Λ²), and |𝔔(h_1,h_2)| ≥ exp(−Λ²)*: by polarization |𝔔(h,h)| ≥ exp(−Λ²) for one of the four functions h = h_1+i^jh_2, and
then g = hf/‖hf‖ or ig has the required properties. Lemma 21 is valid (only Lemma 16 is used).

Let φ_1 = ν = K^{−50}, κ_1 = K^{−3}.

> **Lemma 26.** All ζ ∈ 𝒜 except for a set of area ≤ ¼|𝒜| have the properties (Z2), (Z3) of Lemma 22 and
> (Z1') if J_ζ(r_0) = Ψ(ζ) and u_0 = u(r_0), then J_ζ(r) ≤ Ψ(ζ)−(κ_1/4)|u(r)−u_0|² for all r ∈ [0,r_2] with |u(r)−u_0| ≥ 1.

A ζ with these properties is called *generic*; it is of *type B* if J_ζ(t_i^♯) ≥ Ψ−D_1 for some i ≤ k+1, and otherwise of *type A*.

> **Type B.** If there is a generic ζ of type B, then Proposition 25 holds. (As in [A], Section 7.9; (Z1) and (Z4) are not needed.)

From now on ζ is generic and of type A.

### B2. Near-maximal points; one visit to each cell
**5.1. Constants.** Put (rounded to integers where necessary)
     ω = K^{−60},  ϖ = K^{−190},  Ω = K^{380},  W = K^{432},  n_3 = K^{813},  n_2 = K^{858},  d = K^{860}.                    (5.1)
As in [A], Y_0 = K^{C_1'}, ΛL_1 = K^{C_2'}, D_1 = K^{C_3'}, ε_A = 4Y_0/(ΛL_1) = 4K^{C_1'−C_2'}. Let τ_A = 1/(20ε_A), δ_A = 10(ε_AY_0d)^{1/2}. We take C_1' ≥ 10^5 (this is also > C_8+1260 with the constant C_8 of 9.3; C_8 = 3500 is enough), C_2' ≥ 10C_1', C_3' ≥ 4C_2'. So Y_0 ≥ K^{10^5} is larger than any product of powers of the numbers in (5.1) that occurs below, ε_A ≤ Y_0^{−8}, D_1 ≥ (ΛL_1)^4, and Λ is much larger than D_1.

> **Lemma 27.** Let J(r) ≥ Ψ−4d. Then r is not one of the times t_1,…,t_{k+2} and lies in no exit phase, x(r) ≥ 1/(5Λ), and the following holds.
> (hf) If |y(r)| ≥ Y_0/20, then |Re y(r)−1| ≤ 13K(d|y(r)|)^{1/2}.
> (sl) If |y(r)| < Y_0/10, then all r' with |r'−r| ≤ 4τ_A lie in the slow interval of r, and c_R(r') ≥ ½, |1−c_R(r')|+|c_I(r')| ≤ 2ε_A, 0.8 ≤ x(r')/x(r) ≤ 1.25. Moreover |Re y(r)−1| ≤ δ_A and |c_I(r)| ≤ CK³x(r)+Λ^{−19}.

> **Claim S.** Let r' ≠ r'' be times ≤ r_2, γ(r'')−γ(r') = δν with a unit vector ν ⟂ X(γ(r')) and |δ| ≤ K^{−12}. It is impossible that x ≤ 20η, c_R ≥ ½ and |c_I| ≤ K^{−6} on the pieces of γ of the length K^{−3}|δ| before and after both points.
We call a time r *aligned* if x(r) ≤ 20η, c_R(r) ≥ ½ and |c_I(r)| ≤ K^{−7}.

> **Lemma 28 (one visit).** Let r_0 ∈ [0,r_2], z_0 = γ(r_0), x_0 = x(r_0), |z_0−s| ≥ 2ϱ_0 (ϱ_0 = K^{−5} is the radius of the clock).
> (i) If x_0 ≥ ω³, then {r ≤ r_2 : |γ(r)−z_0| < ϖ} is an interval, and |X(γ(r))−X(z_0)| ≤ x_0/50 on it.
> (ii) If x_0 < ω³, let S be the component of {r ≤ r_2 : |γ(r)−z_0| < ω} that contains r_0. Then x ≤ 2K^{−58} on S, and every r ≤ r_2 with |γ(r)−z_0| < ω² belongs to S.

> **Lemma 29 (two cases for a cell).** Let J(r_c) ≥ Ψ−4d, z_c = γ(r_c), 𝒩_c = {r ∈ [0,r_2] : J(r) ≥ Ψ−4d, |γ(r)−z_c| < ϖ}. At least one of the following holds.
> (I) There is σ ∈ {1,−1} with σIm y(r) ≥ φ_1|y(r)|/10 for all r ∈ 𝒩_c.
> (II) x(r_c) < ω³. For all r ∈ 𝒩_c |y(r)| ≤ 2, c_R(r) ≥ ½ and |c_I(r)| ≤ CK³x(r)+Λ^{−19}. There is a smooth unit vector field e_a on D(z_c,ω) of slow eigendirections of DX with ⟨X(γ(r)),e_a(γ(r))⟩ > 0 for all r ∈ 𝒩_c.

### B3. The constraint space
**6.1. The polynomial Π.** Consider h = e^{ζu}u²·u^jΠ(u)·p_f/f with a polynomial Π of degree ≤ n_2. The conditions V_h(t_i) = 0 for 1 ≤ i ≤ k+2 and *all* 0 ≤ j ≤ n_3 are (k+2)(n_3+1) ≤ (K^{44}+2)(K^{813}+1) < K^{858} linear equations for the coefficients of Π. So there is a solution Π ≠ 0; let its largest coefficient (in powers of u) have the absolute value 1. For ξ ∈ ℂ, |ξ| ≤ Ω, let
     p_ξ(u) = Σ_{j≤n_3}(ξ(u−u_0))^j/j!,   h_ξ = e^{ζu}u²Π(u)p_ξ(u)·p_f/f.                                       (6.1)
Then V_{h_ξ}(t_i) = 0 for 1 ≤ i ≤ k+2 and all these ξ. Here u_0 = u(r_0), J(r_0) = Ψ. As ΩW = K^{812} = n_3/K, we have |p_ξ(u)| ≤ e^{Ω|u−u_0|}, and
     p_ξ(u) = e^{ξ(u−u_0)}(1+O(e^{−n_3/2})),  p_ξ'(u) = ξe^{ξ(u−u_0)}+O(e^{−n_3/2}|e^{ξ(u−u_0)}|)  for |u−u_0| ≤ W.                 (6.2)

**6.2. Sizes.** J'(r_0) = 0, so Re y(r_0) = 1 and x(r_0) ≥ 1/(2Λ). Let σ_0 = u([r_0,r_0+K^{−3}Λ^{−1}]). On it J ≥ Ψ−1, and diam σ_0 ≥ Λ^{−3}. Let A_Π = max_{σ_0}|Π| > 0. A connected set of diameter D has a capacity ≥ D/4, so by the Bernstein–Walsh inequality |Π(u)| ≤ A_Π(CΛ³(1+|u−u_0|))^{n_2} for all u. In particular A_Π ≥ e^{−Λ}, because |Π| ≥ 1 somewhere in |u| ≤ 1. Put
     𝔄 = e^{Ψ}A_Π ≥ e^{−Λ}.
*(a) If r ∈ [0,r_2] and J(r) ≤ Ψ−d, then e^{−r}(|h_ξ|+|h_ξ'|)(γ(r)) ≤ 𝔄e^{−d/4} for |ξ| ≤ Ω. (b) If J(r) ≥ Ψ−4d, then |u(r)−u_0| ≤ W/2 and e^{−r}(|h_ξ|+|h_ξ'|)(γ(r)) ≤ 𝔄e^{d/K}.*
*Negligible terms.* A function Q of r is called *negligible* if |Q| ≤ 𝔄e^{−d/8}, a number (or a product of two functions) if it is ≤ 𝔄²e^{−d/9}. Factors T², Λ^C are absorbed. *(c) The times r < 0 are negligible in (4.3) for h_1, h_2 ∈ {h_ξ}*
We write E_ξ = e^{−2r}h_ξ(γ(r)), V_ξ = V_{h_ξ}; so V̇_ξ = Ė_ξ+2E_ξ, w^{1/2}|E_ξ| = e^{−r}|h_ξ|/x and w^{1/2}|V̇_ξ| = e^{−r}|h_ξ'|.

### B4. V in terms of E
Let χ_♯ : ℝ → [0,1] be smooth, χ_♯ = 0 on (−∞,0], χ_♯ = 1 on [1,∞), and
     χ_1(r) = χ_♯((J(r)−Ψ)/d+3),   χ_2(r) = χ_♯(2(J(r)−Ψ)/d+6).                                         (7.a)
So χ_1 = 1 for J ≥ Ψ−2d, χ_2 = 1 for J ≥ Ψ−5d/2, and χ_1 = χ_2 = 0 for J ≤ Ψ−3d. On the supports of χ_1, χ_2 Lemma 27 applies, x ≥ 1/(5Λ), and |χ_j'| ≤ CΛK/d. Let t(r) be the next constraint time, as in Lemma 16(a), and recall w(r)^{1/2} = e^{ρ(r)} ≤ Λ³e^{−(v−r)/2}w(v)^{1/2} for r ≤ v ≤ t(r), if r is not in an exit phase.

**7.1.** *For r ∈ [0,r_2] outside the exit phases and |ξ| ≤ Ω*
     w^{1/2}V_ξ(r) = w^{1/2}[χ_1(r)E_ξ(r)+2𝓟_ξ(r)]+negligible,   𝓟_ξ(r) = −∫_r^{t(r)}χ_1E_ξdv.                         (7.b)
*In the exit phases w^{1/2}V_ξ and w^{1/2}V̇_ξ are negligible.*

*Slow and fast times.* Let 𝒮 = {r ∈ [0,r_2] : J(r) ≥ Ψ−4d, |y(r)| ≤ Y_0/16} and 𝒮^+ = {r : |r−r'| ≤ τ_A for some r' ∈ 𝒮}. By (sl), on 𝒮^+ and up to the time τ_A after a point of 𝒮^+ we have |1−c_R|+|c_I| ≤ 2ε_A, |y| ≤ Y_0/12, and |γ(v)−γ(r)| ≤ 2x(r)|v−r| for r ∈ 𝒮^+, |v−r| ≤ τ_A.
The times r ∈ 𝒮^+ are called *slow*; the times r with J(r) ≥ Ψ−4d, r ∉ 𝒮^+, are called *fast*, and for them |y(r)| > Y_0/16. (On 𝒮^+ |y| may be between Y_0/16 and Y_0/12.)

**7.2. The local primitive at fast times.** Write E_ξ = E_♯·Πp_ξ, E_♯ = e^{−2r}e^{ζu}u²(p_f/f)(γ), so Ė_♯ = (y_♯−2)E_♯ with y_♯ = y+2X/u+O(e^{−Λ²}), |y_♯−y| ≤ K^{6}|y|/Λ. Let J(r) ≥ Ψ−4d, |y(r)| ≥ Y_0/20, and put
     τ_J(r) = 1/(100K(d|y(r)|)^{1/2}),  I(r) = [r−τ_J(r),r+τ_J(r)],   Π^*(r) = max_{I(r)}|Π(u(·))|.                              (7.c)
On I(r) x, |y| and arg X change by ≤ 2%, and J changes by ≤ 1. Polynomials Υ of degree n satisfy (Bernstein–Walsh)
     |Υ| ≤ 3max_{I(r)}|Υ(u(·))|  in the x(r)τ_J(r)/(C_7n²)-neighbourhood of the arc u(I(r)).                          (7.d)
Let Υ be a polynomial of degree n ≤ 2n_2, Υ^*(r) = max_{I(r)}|Υ(u(·))|, N = d, and
     a_0 = Υ/(y_♯−2),  a_{j+1} = −ȧ_j/(y_♯−2),   a[Υ] = Σ_{j<N}a_j.
Then (E_♯a[Υ])' = E_♯(Υ+ȧ_{N−1}), and with ρ_t = τ_J/(4C_7n²)
     |a_j(r)| ≤ (6Υ^*(r)/|y(r)|)θ^j (j < N), |ȧ_{N−1}(r)| ≤ 12Υ^*(r)θ^N,   θ = 2N/(ρ_t|y|) ≤ CNKn_2²(d/Y_0)^{1/2} ≤ Y_0^{−1/4}.                 (7.e)
*Dependence on ξ.* For Υ = Πp_ξ put ã_ξ(r) = e^{−ξ(u(r)−u_0)}a[Πp_ξ](r). Then
     |ã_ξ(r)| ≤ 13Π^*(r)/|y(r)|,   |ã_ξ(r)−ã_0(r)| ≤ C(Ωxρ_t)θΠ^*/|y|+e^{−n_3/3}Π^*/|y| ≤ CNΩx(r)Π^*(r)/|y(r)|²+Λ^{−20}Π^*(r)/|y(r)|.            (7.f)

> **Lemma 30.** Let |ξ| ≤ Ω, r ∈ [0,r_2] outside the exit phases.
> (a) If r ∉ 𝒮^+, then w^{1/2}𝓟_ξ(r) = w^{1/2}χ_1(r)E_♯(r)a[Πp_ξ](r)+negligible.  (b) If r ∈ 𝒮^+, then w^{1/2}𝓟_ξ(r) = −w^{1/2}∫_r^{r+τ_A}χ_1E_ξdv+negligible.
> (c) If J(r) ≤ Ψ−5d/2, then w^{1/2}V_ξ(r) and w^{1/2}V̇_ξ(r) are negligible.

### B5. The average over frequencies
**8.1. Fourier series.** Let J(r_c) ≥ Ψ−4d, z_c = γ(r_c) (chosen in 9.2), and let ψ_0 be a real smooth function of u with support in the disc |u−(z_c−s)| ≤ ϖ/2 and |∂^jψ_0| ≤ C_jϖ^{−j} for all j ≥ 0. Let Q_W be the square with the centre u_0 and the side 4W; by 6.2(b) it contains this disc and all points u(r) with J(r) ≥ Ψ−4d. Put
     𝒟 = {ξ ∈ (π/(4W))ℤ[i] : |ξ| ≤ Ω},   ψ^(ξ) = (4W)^{−2}∫_{Q_W}ψ_0(v)e^{−2iIm(ξ(v−u_0))}dA(v),   ψ(v) = Σ_{ξ∈𝒟}ψ^(ξ)e^{2iIm(ξ(v−u_0))}.
Then ψ is real, and with Ω = ϖ^{−2} (j large, depending on C_5')
     |ψ−ψ_0|+|∇(ψ−ψ_0)| ≤ Λ^{−20} on Q_W,    C_ψ := Σ_{ξ∈𝒟}|ψ^(ξ)|(1+|ξ|) ≤ ϖ^{−2}.                               (8.1)

**8.2. The averaged form.** On the support of χ_2 let E = E_♯Π, e = e^{r}E/conj(X), 𝔞 = |e| = w^{1/2}|E|, and for functions A_ξ, B_ξ put ⟨conj(A)B⟩ = Σ_{ξ∈𝒟}ψ^(ξ)conj(A_{−ξ})B_ξ. *Then*
     Σ_{ξ∈𝒟}ψ^(ξ)𝔔(h_{−ξ},h_ξ) = ∫χ_2[ψ(u)Im(conj(e)e')−½∂_{iX}ψ(u)|e|²]dr + 𝓔 + 𝓡,                              (8.2)
     𝓔 = ∫χ_2w{4c_I⟨conj(𝓟)𝓟⟩+(2/i)[(1−conj c)⟨conj(𝓟)E⟩−(1−c)⟨conj(E)𝓟⟩]}dr,   |𝓡| ≤ 𝔄²e^{−d/10}+Λ^{−19}∫χ_2(|e||e'|+|e|²)dr.
The first integral localizes the main term in space: for ψ ≈ 0 outside a small disc only the visit of γ to this disc counts. If ψ = 0 on γ, the main term is −½∫∂_{iX}ψ|e|²dr.

### B6. End of the proof
**9.1. Π is a slowly varying amplitude.** For r in the support of χ_2 let τ(r) = τ_J(r), I(r) as in (7.c), if r is fast, and τ(r) = τ_S := 1/δ_A = 1/(10(ε_AY_0d)^{1/2}) < τ_A, I(r) = [r−τ_S,r+τ_S], if r ∈ 𝒮^+. In the second case J changes on I(r) by ≤ 2, because |Re y(r)−1| ≤ δ_A and |ẏ| ≤ ε_AY_0/4; u(I(r)) is an almost straight arc, and (7.d) holds with τ_S. Let Π^*(r) = max_{I(r)}|Π(u(·))| and 𝔞_♯ = w^{1/2}|E_♯|, so 𝔞 = 𝔞_♯|Π|.
With Π̇ = (d/dr)Π(u(r))
     |Π̇(r)| ≤ Cn_2²Π^*(r)/τ(r),    Π^*(r)² ≤ (Cn_2²/τ(r))∫_{I(r)}|Π(u(v))|²dv.                                      (9.1)
and for every measurable set 𝒰 of times and all functions Φ, Φ_1 ≥ 0 with Φ(r) ≤ 2Φ(v)+Φ_1(v) for r ∈ 𝒰, v ∈ I(r)
     ∫_𝒰χ_2𝔞_♯²Π^{*2}Φdr ≤ Cn_2²∫_{{J≥Ψ−4d}}𝔞²(Φ+Φ_1)dr.                                                        (9.2)
Moreover 1/τ(r) ≤ K^{500}Y_0^{−1/2}|y(r)| in both cases (|y| ≥ ½, δ_A ≤ Y_0^{−3}), and x(r)τ(r) ≤ Λ^{−2/5}.

**9.2. The cell.** Let μ(B) = ∫1{J(r) ≥ Ψ−4d, γ(r) ∈ B}x𝔞²dr and μ_tot = μ(ℂ). By 6.2(b) the points γ(r) with J(r) ≥ Ψ−4d are covered by n_c ≤ K^{1250} discs of radius ϖ/8, and each of these discs that contains such a point γ(r) is contained in D(γ(r),ϖ/4). So we can fix r_c with J(r_c) ≥ Ψ−4d and
     μ_c := μ(D(z_c,ϖ/4)) ≥ μ_tot/n_c,  z_c = γ(r_c).
Moreover μ_tot ≥ Λ^{−20}𝔄², and 𝓡 in (8.2) is ≤ Λ^{−15}μ_tot.

**9.3. The error 𝓔.** *There is an absolute constant C_8, which does not depend on C_1',…,C_6' or on the order j in 8.1, with*
     |𝓔| ≤ K^{C_8}{ ∫_{{J≥Ψ−4d}}𝔞²|ψ(u)|(1_{{|y|≥Y_0/25}}/|y|+ε_A1_{{|y|≤Y_0/12}})dr+(Y_0^{−1}+ε_A)μ_tot }.                          (9.3)

> **Case (I) of Lemma 29.** Let χ_c be a smooth function of u, 0 ≤ χ_c ≤ 1, χ_c = 1 for |u−(z_c−s)| ≤ ϖ/4, χ_c = 0 for |u−(z_c−s)| ≥ ϖ/2, |∂^jχ_c| ≤ C_jϖ^{−j}. For ψ_0 = −σχ_c the number −(8.2) is ≥ μ_tot.
> **Case (II) of Lemma 29.** Let e_b = ie_a, δ(z) = ⟨X(z),e_b(z)⟩ in D(z_c,ω). For ψ_0 = δχ_c the number (8.2) is ≤ −μ_tot/(2n_c).

> **Conclusion.** In both cases |Σ_{ξ∈𝒟}ψ^(ξ)𝔔(h_{−ξ},h_ξ)| ≥ μ_tot/(2n_c) ≥ e^{−3Λ}; so |𝔔(h_{−ξ},h_ξ)| ≥ e^{−4Λ} for some ξ ∈ 𝒟, and this gives Proposition 25 by B1.

*Order of the constants:* K is large; C_1' ≥ 10^5, and each of C_2', C_3', C_4', C_5' is a sufficiently large multiple of the preceding one; Λ = K^{C_5'}. If you use other constants, only the final form |φ''(0)| ≥ exp(−K^{C}) with an absolute C matters, together with the vanishing of V_{g_1} at all k+2 times.
