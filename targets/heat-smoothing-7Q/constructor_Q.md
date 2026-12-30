Curated by Paata Ivanisvili

# N213, constructor Q: iterated averages; heat smoothing in Gauss space with one logarithm for ALL p ≥ 2

Problem: N213 (heat smoothing for tail spaces). Folder `targets/heat-smoothing-7Q/`. Written 30 December 2026, from 02:05 PT.

**Status: PARTIAL.** Proved: in Gauss space, for every p ≥ 2, the rate d/log(ed) (Theorem Q1; for p ≤ 4 this is in constructor A, for p > 4 it is new here; the best rate known to me before is d/(log d)²).
Proved on every symmetric Markov semigroup, in particular on the cube: the composition identity (Theorem Q3) and, on the cube, the exact m-level formula (Section 3).
NOT claimed: the full rate c_pd for any p > 2; any improvement ON THE CUBE for p > 4 (there the formula of Section 3 is exact, but Section 4 uses the chain rule; see Section 8).

## 1. Claims
> **Setting.** γ is the standard Gaussian measure on ℝⁿ, E its mean, 𝖫 = Δ−x·∇, N = −𝖫, P_t = e^{t𝖫}. For d ≥ 1 let T_d be the space of finite sums of Hermite polynomials of degrees ≥ d, with values in ℝ or in a real or complex Hilbert space.
>
> **Theorem Q1.** For every p ≥ 2 there is c_p > 0 such that for all n, d ≥ 1 and f ∈ T_d:
>  (a) ‖P_tf‖_p ≤ exp(−c_pdt/log(e/t))‖f‖_p for 0 < t ≤ 1 and ‖P_tf‖_p ≤ exp(−c_pdt)‖f‖_p for t ≥ 1;
>  (b) ‖Nf‖_p ≥ c_p(d/log(ed))‖f‖_p;   (c) for p > 2: Re E|f|^{p−2}<f,Nf> ≥ c_p(d/log(ed))E|f|^p, hence ‖P_tf‖_p ≤ exp(−c_pdt/log(ed))‖f‖_p for all t ≥ 0.
>
> **Theorem Q2 (iterated averages).** Let 1 < r < 2, m ≥ 0. There is λ_0(r,m) such that for λ ≥ λ_0, ρ_j = λ^jρ_0, ρ_0 > 0, and every positive polynomial-type function g_0 (class 𝒫, inf g_0 > 0) the function
>   s ↦ log E K_m^r,  K_0 = P_{ρ_0s}g_0,  K_j = P_{ρ_js}(K_{j−1}^r) (j = 1..m),  is convex on (0,∞), for all n.  (For m = 0: E(P_sg_0)^r. The exponent r^{m+1} may be as large as one likes; one average alone allows only exponents ≤ 2.)
>
> **Theorem Q3 (composition identity).** Let (P_t) be a symmetric Markov semigroup on a finite set, 𝖫 its generator, E the mean. Let s ↦ h_s > 0 be ANY smooth family of functions, c, ρ, κ real, K(R) = P_Rh_s, F(s) = E(P_{R_0+ρs}h_s)^{1+c}. Put K = P_Rh_s (R = R_0+ρs), Π = K^{1+c}/F,
>  A = 𝖫K/K, A_c = 𝖫K^c/K^c, M = A−A_c, Y = cA+A_c, D_κ = ∂_s−κ∂_R, ζ = (1+c)(P_R∂_sh_s)/K+ρY. Then  (log F)'' = Var_Π(ζ−κM)+(ρ+κ)²E_ΠMY+(1+c)E_Π[D_κ²log K].
>  On the cube E_ΠMY ≥ 0 for 0 ≤ c ≤ 1 (Lemma 3 of constructor A). So an outer average never costs convexity: log F is convex as soon as s ↦ log(P_{R−κs}h_s)(X) is convex for every point X.

## 2. Notation for Sections 3–7
Let p > 2, q = p/2. Choose m ≥ 0 with q < 2^{m+1} and r = q^{1/(m+1)} ∈ (1,2), a = r−1 ∈ (0,1). f ≠ 0 in T_d, u = P_tf, g = K_0 = P_T|u|², K_j = P_{R_j}(K_{j−1}^r), F = E K_m^r. q_j := r^{m+1−j} (so q_0 = q, q_{m+1} = 1).
Ray: t = t_1+s, T = T_1+Ls, R_j = ρ_js, with T_1 > 0, L ≥ 1, ρ_0 := 1+L, ρ_j := λ^jρ_0. Dash = d/ds. e_j := e^{−R_j}, c_T := 1/(e^{2T}−1).
*Class 𝒫:* smooth functions all of whose derivatives have at most polynomial growth. u is a polynomial of some degree D; the component of degree D of z ↦ u(e^{−T}x+(1−e^{−2T})^{1/2}z) does not depend on x, so g(x) ≥ c_0 > 0 for all x. Hence K_j ≥ c_j > 0, all K_j, K_j^{±1}, log K_j are in 𝒫 for all s ≥ 0,
and all differentiations and integrations by parts below are allowed, also at s = 0 (one-sided).
*Chain.* 𝐆 = law of (X_0,…,X_m), standard Gaussian vectors with E X_i⊗X_l = e_{il}Id, e_{il} := ∏_{i<k≤l}e_k (i ≤ l). It is a Markov chain and E_𝐆[φ(X_{j−1})|X_j,…,X_m] = (P_{R_j}φ)(X_j). 𝖫_J := Σ_{i,l}e_{il}∇_i·∇_l−ΣX_i·∇_i is the Ornstein–Uhlenbeck generator of 𝐆:
 E_𝐆φ𝖫_Jψ = −E_𝐆<∇φ,∇ψ>, <ξ,ζ> := Σ_{i,l}e_{il}ξ_i·ζ_l. On functions of one X_j it is 𝖫.
*Densities.* H_j := ∏_{i≥j}K_i(X_i)^a. 𝔼 := mean with respect to Γ = F^{−1}H_0K_0·𝐆. Since H_{j−1}K_{j−1} = H_jK_{j−1}^r, the variables 𝒢_j = (X_j,…,X_m) have the density F^{−1}H_jK_j. The conditional law of X_{j−1} given 𝒢_j depends on X_j only.
*Functions.* ν_j = 𝖫K_j/K_j, χ_j = 𝖫_JH_j/H_j, η_j = ν_j−χ_j, Y_j = aν_j+χ_j = rν_j−η_j, κ_j = K_j'/K_j, θ = P_T|∇u|²/g, N_2 = P_T(|∇²u|²+|∇u|²).

## 3. The exact m-level formula [proved]
G_0 := ρ_0η_0, δ_0 := 0; for j ≥ 1: δ_j := 𝔼[G_{j−1}|𝒢_j], G_j := ρ_jη_j+δ_j; Ỹ_j := rκ_j−G_j; 𝓡_j := ρ_j²η_jY_j+2ρ_jδ_jY_j+aδ_j².
> **Proposition 1.** (log F)'' = Var_Γ(Ỹ_m)+Σ_{j=0}^{m−1}q_{j+1}𝔼Var(Ỹ_j|𝒢_{j+1})+Σ_{j=0}^m q_{j+1}𝔼𝓡_j+4q_0𝔼[N_2/g−θ²].
> The same formula holds on the cube, with |∇u|², |∇²u|²+|∇u|² replaced by Γ(u), Γ_2(u) of constructor A, 𝐆 = the chain X_{j−1} = X_j·(independent signs of mean e_j), and 𝖫_J = ½Σ_i(σ_i−1), where σ_i flips the i-th coordinate of all X_j together.

*Proof.* (1) *Moves.* ∂_t|u|² = 𝖫|u|²−2|∇u|² and, by ∇𝖫 = 𝖫∇−∇, ∂_t|∇u|² = 𝖫|∇u|²−2|∇²u|²−2|∇u|². With G := P_T|∇u|² = θg: g' = ρ_0𝖫g−2G, G' = ρ_0𝖫G−2N_2, so κ_0 = ρ_0ν_0−2θ and g'' = 2ρ_0𝖫g'−ρ_0²𝖫²g+4N_2. For j ≥ 1:
 K_j' = ρ_j𝖫K_j+P_{R_j}((K_{j−1}^r)') and K_j'' = 2ρ_j𝖫K_j'−ρ_j²𝖫²K_j+P_{R_j}((K_{j−1}^r)''). The first relation divided by K_j reads κ_j = ρ_jν_j+r𝔼[κ_{j−1}|𝒢_j].                         (3.1)
(2) *Symmetry.* For a function φ of X_j: 𝔼[𝖫(K_jφ)/K_j] = F^{−1}E_𝐆[H_j𝖫_J(K_jφ)] = 𝔼[χ_jφ]. In particular 𝔼χ_j = 𝔼ν_j, 𝔼η_j = 0, 𝔼G_j = 0.                                                   (3.2)
(3) F''/F = r𝔼[aκ_m²+K_m''/K_m]; by (1), (2): 𝔼[K_j''/K_j] = 𝔼[2ρ_jχ_jκ_j−ρ_j²χ_jν_j]+r𝔼[aκ_{j−1}²+K_{j−1}''/K_{j−1}] for j ≥ 1, 𝔼[g''/g] = 𝔼[2ρ_0χ_0κ_0−ρ_0²χ_0ν_0]+4𝔼[N_2/g]. Hence
 F''/F = Σ_{j=0}^m q_j𝔼[aκ_j²+2ρ_jχ_jκ_j−ρ_j²χ_jν_j]+4q_0𝔼[θ²]+4q_0𝔼[N_2/g−θ²].                                                                                                  (3.3)
(4) *Squares.* Elementary identities (r = 1+a, η = ν−χ, Y = rν−η):
 j = 0:  r{aκ_0²+2ρ_0χ_0κ_0−ρ_0²χ_0ν_0+4θ²} = Ỹ_0²+𝓡_0   (use 2θ = ρ_0ν_0−κ_0);
 j ≥ 1:  r{aκ²+2ρχκ−ρ²χν+(κ−ρν−δ)²} = (rκ−ρη−δ)²+ρ²ηY+2ρδY+aδ².   (Both sides equal r²κ²−2rκ(ρη+δ)+r(ρ²νη+2ρνδ+δ²).)
 By (3.1) 𝔼[Ỹ_{j−1}|𝒢_j] = κ_j−ρ_jν_j−δ_j, so 𝔼Ỹ_{j−1}² = 𝔼Var(Ỹ_{j−1}|𝒢_j)+𝔼(κ_j−ρ_jν_j−δ_j)². Starting with q_0 = rq_1 and going up from j = 0 to j = m, the sum in (3.3) becomes
 q_{m+1}𝔼Ỹ_m²+Σ_{j<m}q_{j+1}𝔼Var(Ỹ_j|𝒢_{j+1})+Σ_jq_{j+1}𝔼𝓡_j. Finally F'/F = r𝔼κ_m = 𝔼Ỹ_m. On the cube the only change is the source of the formulas in (1) (constructor A, 4.1). ∎
Numerical check: `code_Q/check_m2.py` (A), `check_Q13.py` (cube, m = 1, 2, against finite differences, 8 digits).

## 4. Gauss space: 𝔼𝓡_j is a quadratic form in Hessians and gradients [proved]
w_j := log K_j, b_j := ∇w_j(X_j), Λ_j := ∇²w_j(X_j). For functions α, β on the chain that are sums of functions of single variables, <∇α,∇β> as above and <∇²α,∇²β> := Σ_{i,l}e_{il}²α_i'':β_l''. For ψ = Σψ_l(X_l) write ∇²ψ[ξ,ζ] := Σ_lψ_l''((Cξ)_l,(Cζ)_l), (Cξ)_l := Σ_ie_{il}ξ_i.
> **Lemma 1 (Bochner).** Let v ∈ 𝒫 be a sum of functions of single variables, e^v𝐆 a probability measure with mean E_v, d(α) := 𝖫_Jα+<∇α,∇v>. Then E_vd(α)φ = −E_v<∇α,∇φ> and
>  (i) E_vd(α)d(β) = E_v[<∇²α,∇²β>+<∇α,∇β>−∇²v[∇α,∇β]];
>  (ii) E_vd(α)(𝖫_Jψ+|∇ψ|²) = E_v[<∇²α,∇²ψ>+<∇α,∇ψ>+∇²ψ[∇α,∇v−2∇ψ]].
*Proof.* After a linear change of variables 𝐆 is a standard Gaussian measure and <·,·> the Euclidean product. Then ∇𝖫β = 𝖫∇β−∇β, and 𝖫+∇v·∇ is symmetric for e^v𝐆, so −E_v<∇α,(𝖫+∇v·∇)∇β> = E_v<∇²α,∇²β>.
(i) −E_v<∇α,∇d(β)> with ∇d(β) = (𝖫+∇v·∇)∇β−∇β+∇²v∇β. (ii) ∇(𝖫ψ+|∇ψ|²) = (𝖫+∇v·∇)∇ψ−∇ψ−∇²ψ∇v+2∇²ψ∇ψ. ∎

Put φ_j := aΣ_{l>j}w_l (so log H_j = aw_j+φ_j), ψ_j := w_j−log H_j = (1−a)w_j−φ_j, v_j := log(F^{−1}H_jK_j) = rw_j+φ_j−log F, and d_j := the operator d of Lemma 1 for v = v_j (on functions of 𝒢_j). Since ν_j = 𝖫w_j+|∇w_j|² and χ_j = 𝖫_Jlog H_j+|∇log H_j|², we have η_j = d_j(ψ_j).
> **Lemma 2 (push-forward).** Let α = ωw_j+α⁺, ω constant, α⁺ a sum of functions of the single variables X_{j+1},…,X_m. Then 𝔼[d_j(α)|𝒢_{j+1}] = d_{j+1}((ω/r)w_{j+1}+α⁺).
*Proof.* ∇K_{j+1} = e_{j+1}P_{R_{j+1}}(rK_j^rb_j), i.e.  𝔼[b_j|𝒢_{j+1}] = b_{j+1}/(re_{j+1}).                    (4.1)
For φ depending on 𝒢_{j+1}: 𝔼d_j(α)φ = −𝔼<∇α,∇φ> = −Σ_{l>j}e_{jl}ω𝔼b_j·∇_lφ−𝔼<∇α⁺,∇φ>. Insert (4.1) and e_{jl} = e_{j+1}e_{j+1,l}: this is −𝔼<∇((ω/r)w_{j+1}+α⁺),∇φ> = 𝔼d_{j+1}((ω/r)w_{j+1}+α⁺)φ. ∎
Define constants s_j := ρ_0+…+ρ_j, s_{−1} := 0, ω̂_0 := 0, ω_j := (1−a)ρ_j+ω̂_j, ω̂_{j+1} := ω_j/r−as_j, and functions Ψ̂_j := ω̂_jw_j−s_{j−1}φ_j, Ψ_j := ρ_jψ_j+Ψ̂_j = ω_jw_j−s_jφ_j. By Lemma 2 and φ_j = aw_{j+1}+φ_{j+1}, induction gives
   G_j = d_j(Ψ_j),   δ_j = d_j(Ψ̂_j).                                                                    (4.2)
> **Proposition 2.** With 𝔅_j^{(k)} := <∇^k(ρ_j²ψ_j+2ρ_jΨ̂_j),∇^k(2aw_j+φ_j)>+a|∇^kΨ̂_j|² (k = 1, 2),
>  Σ_jq_{j+1}𝔼𝓡_j = Σ_jq_{j+1}𝔼(𝔅_j^{(1)}+𝔅_j^{(2)}) + Σ_{0≤i<l≤m}q_{i+1}a(ω_i/r)²e_{i+1,l}²·𝔼Λ_l:(Λ_{i+1}−re_{i+1}²𝔼[Λ_i|𝒢_{i+1}]).
*Proof.* ∇v_j−2∇w_j = −∇ψ_j and ∇v_j−2∇log H_j = ∇ψ_j. So Lemma 1 (ii), applied with ψ = w_j and with ψ = log H_j, gives for every α
 𝔼d_j(α)Y_j = 𝔼[<∇²α,∇²(2aw_j+φ_j)>+<∇α,∇(2aw_j+φ_j)>+∇²φ_j[∇α,∇ψ_j]],
and Lemma 1 (i) gives 𝔼δ_j² = 𝔼[|∇²Ψ̂_j|²+|∇Ψ̂_j|²−∇²(rw_j+φ_j)[∇Ψ̂_j,∇Ψ̂_j]]. Hence 𝔼𝓡_j = 𝔼(𝔅_j^{(1)}+𝔅_j^{(2)})+𝔼𝔑_j, where, because ρ_j²ψ_j⊗ψ_j+2ρ_jΨ̂_j⊗ψ_j = Ψ_j⊗Ψ_j−Ψ̂_j⊗Ψ̂_j,
 𝔑_j = ∇²φ_j[∇Ψ_j,∇Ψ_j]−r∇²φ_j[∇Ψ̂_j,∇Ψ̂_j]−ar∇²w_j[∇Ψ̂_j,∇Ψ̂_j].
Let 𝔞_l(α) := 𝔼Λ_l((C∇α)_l,(C∇α)_l). Since rq_{j+1} = q_j,
 Σ_jq_{j+1}𝔼𝔑_j = aΣ_l{Σ_{j<l}[q_{j+1}𝔞_l(Ψ_j)−q_j𝔞_l(Ψ̂_j)]−q_l𝔞_l(Ψ̂_l)}.                                (4.3)
For j < l the vector (C∇Ψ_j)_l is e_{jl}ω_jb_j plus a function of 𝒢_{j+1}, and by (4.1) its conditional mean given 𝒢_{j+1} is (C∇Ψ̂_{j+1})_l. As Λ_l depends on X_l, l ≥ j+1, we get 𝔞_l(Ψ_j) = 𝔞_l(Ψ̂_{j+1})+e_{jl}²ω_j²𝔼Λ_l:Cov(b_j|𝒢_{j+1}).
So the 𝔞-terms in (4.3) telescope: Σ_{j<l}[q_{j+1}𝔞_l(Ψ̂_{j+1})−q_j𝔞_l(Ψ̂_j)] = q_l𝔞_l(Ψ̂_l)−q_0𝔞_l(Ψ̂_0) = q_l𝔞_l(Ψ̂_l), and only the covariances remain.
Finally ∇²K_{j+1} = e_{j+1}²P_{R_{j+1}}∇²(K_j^r) means Λ_{j+1}+b_{j+1}⊗b_{j+1} = e_{j+1}²𝔼[rΛ_j+r²b_j⊗b_j|𝒢_{j+1}]; with (4.1): r²e_{j+1}²Cov(b_j|𝒢_{j+1}) = Λ_{j+1}−re_{j+1}²𝔼[Λ_j|𝒢_{j+1}], and e_{jl}² = e_{j+1}²e_{j+1,l}². ∎
Numerical check of Proposition 2 with all constants: `code_Q/check_m2.py` (B), m = 2, n = 1, 9 digits.

> **Proposition 3.** There is λ_0 = λ_0(r,m) such that Σ_jq_{j+1}𝔼𝓡_j ≥ 0 if ρ_j = λ^jρ_0, λ ≥ λ_0, for all e_1,…,e_m ∈ (0,1] and all n.
*Proof.* M denotes constants depending on r, m only; λ ≥ 2. Then s_j ≤ 2ρ_j, and by induction |ω_j| ≤ Mρ_j, |ω̂_j| ≤ Mρ_{j−1} for j ≥ 1. Let k ∈ {1,2} and x_j := (𝔼|∇^kw_j|²)^{1/2}, y_j := ρ_jx_j. Since 0 ≤ e_{il} ≤ 1, |𝔼<∇^kw_i,∇^kw_l>| ≤ x_ix_l. Expanding,
 𝔅_j^{(k)} = ρ_j²{2a(1−a)|∇^kw_j|²+(1−3a)<∇^kw_j,∇^kφ_j>−|∇^kφ_j|²}+2ρ_j<ω̂_j∇^kw_j−s_{j−1}∇^kφ_j,2a∇^kw_j+∇^kφ_j>+a|∇^kΨ̂_j|².
The first term gives 2a(1−a)y_j². All other terms are, in absolute value and in the mean, at most M times a sum of terms ρ_j²x_jx_l, ρ_j²x_lx_{l'}, ρ_jρ_{j−1}x_ix_{i'} with l, l' > j and i, i' ≥ j; each of them is ≤ λ^{−1}y_{·}y_{·}, because x_l = y_l/ρ_l and ρ_j/ρ_l ≤ λ^{−1} for l > j.
The last sum in Proposition 2 (only k = 2) consists of terms ≤ Mρ_i²x_l(x_{i+1}+x_i) with l > i, again ≤ Mλ^{−1}y_{·}y_{·}. (𝔼|𝔼[Λ_i|𝒢_{i+1}]|² ≤ x_i².) So the total is ≥ (2a(1−a)−M/λ)Σ_jy_j² for k = 1 and k = 2 (note q_{j+1} ≥ 1). ∎

## 5. Proof of Theorem Q2 [proved]
Without the t-move (K_0 = P_{ρ_0s}g_0) we have κ_0 = ρ_0ν_0, i.e. Section 3 with θ = 0 and without the last term of Proposition 1. So (log F)'' ≥ Σq_{j+1}𝔼𝓡_j ≥ 0 by Proposition 3. ∎

## 6. The differential inequality [proved]
> **Lemma 3.** θ² ≤ N_2/g+c_Tθ at every point.
*Proof.* Fix x and put v(z) = u(e^{−T}x+(1−e^{−2T})^{1/2}z) ∈ L²(γ). As (1−e^{−2T})^{−1} = 1+c_T: P_T|∇u|²(x) = (1+c_T)<Nv,v>, P_T|∇²u|²(x) = (1+c_T)²(‖Nv‖²−<Nv,v>). By Cauchy–Schwarz
 (P_T|∇u|²)² ≤ (1+c_T)²‖v‖²‖Nv‖² = g·[P_T|∇²u|²+(1+c_T)P_T|∇u|²] = g·[N_2+c_TP_T|∇u|²]. ∎
> **Proposition 4.** Let b = log F along the ray, λ ≥ λ_0. (i) −b' ≥ 2q𝔼θ ≥ 0. (ii) b'' ≥ −2c_{T(s)}·(−b'). (iii) −b'(0+) ≤ Mρ_m𝔼θ, where at s = 0 𝔼 is the mean with density g^q/E g^q.
*Proof.* (3.1) and κ_0 = ρ_0ν_0−2θ give b' = r𝔼κ_m = Σ_jq_jρ_j𝔼ν_j−2q𝔼θ. By symmetry 𝔼𝖫w_j = −𝔼<∇w_j,∇v_j>, so 𝔼ν_j = −a𝔼|b_j|²−aΣ_{l>j}e_{jl}𝔼b_j·b_l, and by (4.1), iterated, 𝔼[b_j|𝒢_l] = b_l/(r^{l−j}e_{jl}). Hence
 𝔼ν_j = −a𝔼|b_j|²−aΣ_{l>j}r^{j−l}𝔼|b_l|² ≤ 0. This is (i). (ii): Propositions 1, 3 and Lemma 3 give b'' ≥ 4q𝔼[N_2/g−θ²] ≥ −4qc_T𝔼θ; use (i).
(iii) At s = 0 all e_j = 1 and K_j = g^{r^j}, b_j = r^jb_0; so −𝔼ν_j ≤ M𝔼|b_0|², and |b_0|² = |∇g|²/g² ≤ 4θ, because ∇g = e^{−T}P_T(2Re<u,∇u>). ∎

## 7. Proof of Theorem Q1 [proved]
p = 2: orthogonality. Let p > 2, f ∈ T_d, ‖f‖_p = 1.
**(a), 0 < t ≤ 1.** Let κ_* := −t^{−1}log‖P_tf‖_p ≥ 0. The function β(s) = log E(P_{t−s}|P_sf|²)^q on [0,t] is continuous, β(0) ≤ log E|f|^p = 0, β(t) = −pκ_*t, and β' = −2q𝔼θ (mean with density g^q, at the times (s,t−s)), since (∂_t−∂_T)g = −2P_T|∇u|².
So ∫_0^t𝔼θ ds ≤ κ_*t, and there is s_1 ∈ (0,t/2) with 𝔼θ ≤ 2κ_* at the times t_1 = s_1, T_1 = t−s_1 ∈ [t/2,t]. Take the ray from this point with L = log(e/t) ≥ 1, λ = λ_0. As 2c_τ = (d/dτ)log(1−e^{−2τ}), Proposition 4 gives for all s ≥ 0
 −b'(s) ≤ (1−e^{−2T_1})^{−1/L}(−b'(0+)) ≤ (2/t)^{1/L}·Mρ_m·2κ_* ≤ e·M·2λ^mL·2κ_*,   (1−e^{−2T_1} ≥ 1−e^{−t} ≥ t/2; ρ_m = λ^m(1+L)).
On the other hand, by Jensen's inequality F(s) ≤ E K_{m−1}^{r²} ≤ … ≤ E g^q ≤ E|P_{t_1+s}f|^p ≤ C_fe^{−pds}, because f is a finite sum of Hermite polynomials of degrees ≥ d. Comparing b(s) ≥ b(0)−s·4eMλ^mLκ_* with b(s) ≤ log C_f−pds for s → ∞: pd ≤ 4eMλ^mLκ_*. So κ_* ≥ c_pd/log(e/t).
**t ≥ 1:** P_tf = P_1^{[t]}P_{t−[t]}f, apply the case t = 1 to the functions P_1^iP_{t−[t]}f ∈ T_d; [t] ≥ t/2.
**(b)** f = ∫_0^∞P_tNf dt and Nf ∈ T_d; by (a) ‖f‖_p ≤ ‖Nf‖_p(∫_0^1e^{−c_pdt/log(e/t)}dt+∫_1^∞e^{−c_pdt}dt) ≤ C_p(log(ed)/d)‖Nf‖_p (for t ≥ 1/d: log(e/t) ≤ log(ed)).
**(c)** Φ(x) = |x|^{p−2}x, h(x) = |x|^{p/2−1}x on the Hilbert space 𝓗, k = Re E<Φ(f),Nf>. For x ≠ y the quotient Re<Φ(x)−Φ(y),x−y>/|h(x)−h(y)|² lies in [m_p,M_p], 0 < m_p ≤ M_p < ∞ (homogeneity and compactness in the real plane spanned by x, y).
Let X, Y be standard Gaussian vectors with correlation e^{−s}. Then E Re<Φ(f(X))−Φ(f(Y)),f(X)−f(Y)> = 2Re E<Φ(f),f−P_sf>. Dividing by 2s and s → 0: k ≥ m_pE|∇h(f)|². The upper bound gives 1−Re E<Φ(f),P_sf> ≤ M_pE<h(f),h(f)−P_sh(f)> ≤ M_psE|∇h(f)|² ≤ (M_p/m_p)sk.
Hence ‖P_sf‖_p ≥ ½ for s := min{1,m_p/(2M_pk)}, and (a) gives c_pds ≤ log 2·log(e/s). If s < 1: d ≤ C_pk·log(C_pk) with C_pk ≥ e, so k ≥ c_pd/log(ed). If s = 1: d ≤ C_p, and k ≥ c_p suffices: let μ = E h(f), V = E|h(f)−μ|² ≤ E|∇h(f)|² ≤ k/m_p (Poincaré).
h^{−1} satisfies |h^{−1}(x)−h^{−1}(y)| ≤ 2|x−y|^{2/p}, and E f = 0; so |μ|^{2/p} = |E(f−h^{−1}(μ))| ≤ 2V^{1/p}, |μ|² ≤ 2^pV and 1 = E|h(f)|² ≤ (2^p+1)V.
The decay estimate follows from (d/dt)E|P_tf|^p = −pRe E<Φ(P_tf),NP_tf>. ∎

## 8. Proof of Theorem Q3 [proved]
Put 𝒦 := P_R∂_sh_s, 𝒦_2 := P_R∂_s²h_s, ℒ := 𝒦/K. Along the ray K' = 𝒦+ρ𝖫K, K'' = 𝒦_2+2ρ𝖫𝒦+ρ²𝖫²K; and D_κlog K = ℒ−κA, D_κ²log K = (𝒦_2−2κ𝖫𝒦+κ²𝖫²K)/K−(ℒ−κA)². Hence
 K''/K−(K'/K)² = D_κ²log K+2(ρ+κ)[𝖫𝒦/K−ℒA]+(ρ²−κ²)[𝖫²K/K−A²].
𝖫 is symmetric, so E_Π𝖫𝒦/K = F^{−1}E K^c𝖫𝒦 = E_ΠA_cℒ, E_Π𝖫²K/K = E_ΠA_cA, E_ΠM = 0. With (log F)'' = Var_Π((1+c)K'/K)+(1+c)E_Π[K''/K−(K'/K)²], (1+c)K'/K = ζ+ρM and (1+c)A = Y+M:
 (log F)'' = Var_Π(ζ+ρM)−2(ρ+κ)(1+c)E_ΠℒM−(ρ²−κ²)E_ΠM(Y+M)+(1+c)E_ΠD_κ²log K.
Now Var_Π(ζ+ρM) = Var_Π(ζ−κM)+2(ρ+κ)E_ΠζM+(ρ²−κ²)E_ΠM² and (1+c)ℒ = ζ−ρY; the terms with ζM and M² cancel and the coefficient of E_ΠMY is 2ρ(ρ+κ)−(ρ²−κ²) = (ρ+κ)². ∎
Numerical check: `code_Q/check_comp.py` (κ = 0 and κ = 1, 10 digits).

## 9. What this means for N213; what is open
1. *The obstruction for p ≥ 4 is removed in Gauss space, at the price of the same single logarithm as for p ≤ 4.* One average (P_T|u|²)^q has, for q = p/2 > 2, a negative multiple of the Hessian term E|∇²log g|² in the second derivative, and for q = 2 no positive one (thin shells). With iterated averages of exponents r < 2 all Hessian terms are positive, and there is no error from the size of the windows: the only loss is −2c_T𝒩 from the first average.
2. *The remaining logarithm* comes from Lemma 3 (the t-move at S = 0), exactly as in constructor A. For 2 < p < 4 the additional S-move (matrix-valued lift, notes_A 1.35–1.53) is expected to remove it. The composition with outer averages (Theorem Q3, Section 3 (3)) does not see how the inner family is produced; so for p ≥ 4 only an inner functional with exponent r < 4 is needed. [heuristic for the full rate: a quantitative inner inequality with tilts is needed]
3. *On the cube* Proposition 1 is exact; the outermost average is free (Lemma 3 of constructor A); but Lemma 1 has additional terms from jumps of size O(1). A certificate that is local in the chain cannot exist on the cube (notes_Q, Q11), although no violation of log-convexity was found numerically (notes_Q, Q9; n ≤ 4 by optimisation, mixtures of product functions up to n = 3000). [open]
4. Theorem Q1 for d/log d on the cube and p > 4: open.

## 10. Claim ledger
- Theorem Q1 (a), (b), (c); Theorem Q2; Theorem Q3; Propositions 1–4; Lemmas 1–3: [proved], not audited.
- Proposition 1 on the cube, Theorem Q3 on the cube: [proved]; numerically confirmed for n = 2–5.
- Proposition 2: numerically confirmed for m = 2, n = 1.
- "Known before": d/(log d)² for all p ≥ 2 (cube, hence Gauss space); d/log d for p ≤ 4 (constructor A, this project).

---
*Notes of the integrator, 30 December 2026 (PT); the audited text ends above this line. Issue numbers: `audit_hostile_Q.md`, Section 2.*
1. (Issue 1.) The last sentence of Theorem Q3 is true on the cube for 0 ≤ c ≤ 1 and in Gauss space, and false for general symmetric Markov semigroups. Correct statement: Corollary 7.2 of `paper/heat-smoothing-iterated-averages`. In Q3, E is the mean of a probability measure for which 𝖫 is symmetric, and R_0+ρs ≥ 0.
2. (Issue 2.) The regularity statement of Section 2 has a proof in the audit (Lemma R); it is printed as Lemma 2.1 of the paper.
3. (Issue 3.) Section 7 (c): the two-point bounds for vectors are proved in the audit (Lemma V). The paper prints the shorter proof of the blind reader, which needs only the upper bound.
4. (Issue 4.) "One average alone allows only exponents ≤ 2" has a proof in the audit; it is printed as Proposition 6.1 of the paper.
5. (Issue 5.) Credit: Theorem Q2 for m = 0 is known (H. Wu, L. Yu, arXiv:2611.13040, Theorem 4). The comparison in Section 7 (c) is that of Cortooms, Section 4, (7) and (8).
6. (Issue 6.) m is the least integer ≥ 0 with q < 2^{m+1} (m = 0 is enough for q = 2); β is C¹ on [0,t) only; extension to all of L^p: Remark 5.1 of the paper.
7. (Issue 7.) The remarks 2 and 3 of Section 9 that quote notes are heuristic or numerical. They were not audited and are not in the paper.
