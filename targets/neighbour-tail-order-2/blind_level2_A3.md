Curated by Paata Ivanisvili

# N066, text A3: level 2 file for the blind reader (statements only, no proofs)

Written 30 December 2026, 8:05 AM PT, by the auditor of A3. Record the time when you open it. Part 2 (results of the first and second text, [A] and [A2], in the constants of A3) may be used without proof; Part 3 (the lemmas of A3) is to be proved.

**Answers to your questions.** (1) At regular saddles no lower bound for the transversal speed is used. The first variation may be arbitrarily small; then the second one is not small ((2.6), (2.7a)), without a hypothesis on the position of γ relative to s. So "s enclosed by a later part of γ" is not a separate case. Only at nearly degenerate saddles the first variation is bounded from below (Lemma 35).
(2) No multiplicity lemma, no passage through points x and no area argument is used. The substitute is (2.7b), the measure of a set of angles. θ_0 depends on the level Y of ρ, not on T: θ_0 = ℓ = e^{−Y}G^{−10} at regular saddles, θ_0 = ℓ_N = δe^{−2Y}G^{−5} at nearly degenerate ones.
(3) Theorem 4 is not used; from [A2] only (2.1), a part of (2.4), and Proposition 25 (2.6).

## 1. Definitions
**Constants.** K = C_1M², ϱ_0 = K^{−5}, η = K^{−20}, m_0 = K^{44}, H = e^{3M}; Λ = K^{A_2}, x_d = K^{A_1}/Λ with absolute constants 1 ≪ A_1 ≪ A_2; G = exp(Λ^{12}), Δ = ⌈10⁴ log G⌉, c_* = 1/2000, R_T = (4MT)^{1/2}+10. M is large, T ≤ e^{M}, and C_6 is so large that T ≥ M^{C_6} implies K^{60}Δ ≤ T/100. So e^{10M}, T^{10}, e^{m_0}, e^{K^{10}}, exp(10Λ^{10}) ≤ G^{1/1000}, and T ≥ K^{50}.
**Saddles.** F = (f'/f)'. DX(s) has the eigenvalues 2+δ_s and −δ_s, δ_s := |F(s)|−1 > 0. s is *regular* if δ_s ≥ G^{−c_*}.
**Good pair (f,γ) up to the time r^♯ ≤ T:** γ is a descending separatrix of a saddle s ∈ D(0,2), clock at ϱ_0, and
 (g1) U ≤ M in D(0,R_T+10), |ξ_k| ≤ e^{M}(1+k) for all k ≥ 0 (this fails with a probability ≤ Ce^{−T});
 (7.2) for w = s and all w = γ(r), r ≤ r^♯: −M ≤ U(w) ≤ M, |f_w(ζ)| ≥ ½|f_w(0)| for |ζ| ≤ 2/K, and |X| ≤ K, |D^jX| ≤ K^{j+1} (j = 1,2,3) in D(w,1/K).
**Along γ:** x = |X(γ)|, α = arg X(γ), c = F(γ)e^{2iα} = c_R+ic_I, ρ(r) = r−log x(r). Exactly: x'/x = 1−c_R, α' = c_I, ρ' = c_R. (e^{−2ρ(r)} is the offset at the time 0 at which a neighbouring trajectory leaves γ at the time r.) *Slow interval:* a maximal interval in [0,r^♯] with x ≤ 2η that contains a point with x ≤ η. *Stop:* a zero of c_R in an interval with x ≤ 20η.
**Leg j** (j ≥ K⁴ an integer, Y = jΔ): there are r_a < r_2 ≤ r^♯−K with ρ(r_a) = Y, ρ(r_2) = Y+Δ, ρ < Y on [0,r_a); x ≤ 2η on [r_a−8Δ,r_2+K]; c_R ≥ ½ on [r_a,r_2+K] (so r_a > 8Δ, because x(0) ≥ ϱ_0). *Constraint times:* t_1 < … < t_k are all stops in (0,r_a) with x ≤ x_d (k ≤ m_0), t_{k+1} = r_a, t_{k+2} = r_2.
**Perturbations.** For entire g = Σξ_k(g)z^k/√k!: h = g/f, V_g(r) = ∫_{−∞}^r e^{−2v}d[h(γ(v))], ‖g‖² = Σ|ξ_k(g)|², ‖g‖_* = sup{|g_w(ζ)| : |w| ≤ R_T+10, |ζ| ≤ 8}+sup_k|ξ_k(g)|/(1+k). P_g = law of a GEF g; P_g{‖g‖_* ≤ M/2} ≥ ½. Let f_ϑ = f+ϑg, and let γ_ϑ be its separatrix near γ, from the saddle s_ϑ near s. *Normal form on [0,r']:*
     γ_ϑ(r+σ_ϑ(r)) = γ(r)+iω_ϑ(r)X(γ(r)) for 0 ≤ r ≤ r',  σ_ϑ(0) = 0                                   (1.1)
(for complex ϑ the pair (z, conj z) is complexified; this clock of γ_ϑ differs from the clock at ϱ_0 by ≤ G^{−4} in all cases below). W_ϑ is the trajectory of f_ϑ through γ(r_2), written as (1.1) on [r_a,r_2] with ω^W_ϑ(r_2) = 0, and φ(ϑ) = φ_{f,γ,g}(ϑ) = e^{−2Y}(ω_ϑ(r_a)−ω^W_ϑ(r_a)).
**Box and window of the leg j:** B = B(f,γ) = {g : |Im V_g(t_i)| ≤ e^{−ρ(t_i)}, 1 ≤ i ≤ k+1};  ℓ = e^{−Y}G^{−10};  B^{good} = {g ∈ B : ‖g‖_* ≤ M, max(ℓ|φ'(0)|, ℓ²|φ''(0)|) ≥ G^{−25}e^{−2Y}}.

## 2. Results of [A], [A2] that you may use
They remain true if the constants in the definitions are changed by at most one percent. (f,γ) is always a good pair, and ' = d/dr.

**(2.1) Regularity** ([A2], 3.2; [A], Lemma 9(i)). If (g1) holds and γ is as in Theorem 6, then (f,γ) is a good pair up to the time T, and γ((−∞,T]) ⊂ D(0,R_T). For every good pair d|γ−s|/dr ≥ (3/2)|γ−s| while |γ−s| ≤ 10ϱ_0; so |γ(r)−s| ≤ ϱ_0e^{3r/2} for r ≤ 0, and x(0) ≥ ϱ_0.
**(2.2) Slow motion** ([A], Lemmas 14, 16(c)). On an interval I ⊂ [0,r^♯] with x ≤ 20η one has c_R' ≤ −1 where |c_R| ≤ ½; so c_R has at most one zero t in I, c_R ≥ ½ at the times ≤ t−1 of I and c_R ≤ −½ at the times ≥ t+1 of I. There are at most m_0 slow intervals; their complement in [0,r^♯] has a length ≤ K^{41}. A slow interval begins at a time > 0 with c_R ≥ 1;
if it has no stop, then c_R > 0 on it, and c_R ≥ ½ except in its last unit of time. Always |c_R|, |c_I| ≤ 2K², and ∫_0^{r^♯}(1+x+|c_I|)dr ≤ T².
**(2.3) Moving frame** ([A], (7.7)). Let ‖g‖_* ≤ M. As long as (1.1) holds with |ω_ϑ| ≤ K^{−10} and H|ϑ| ≤ K^{−10}x, the function q = e^{−2ρ}ω_ϑ satisfies
     |q'−ϑIm V_g'| ≤ CK^7H²(1+|c_I|+x)e^{−2ρ}(|ω_ϑ|²+|ω_ϑ||ϑ|/x+|ϑ|²/x²),   |σ_ϑ'| ≤ C(|c_I||ω_ϑ|+K³x|ω_ϑ|²+H|ϑ|/x).
**(2.4) Window** ([A], Lemma 17, (7.5); [A2], 3.3). Let γ have the leg j, s regular, ‖g‖_* ≤ M, |Im V_g(t_i)| ≤ 4e^{−ρ(t_i)} for 1 ≤ i ≤ k+1. Then |Im V_g(r)| ≤ G^{1/20}e^{−ρ(r)} on [0,r_a]. For complex |ϑ| ≤ 4ℓ (1.1) holds on [0,r_a], analytic in ϑ, with |ω_ϑ|+|σ_ϑ| ≤ G^{−8} (the curve stays in place up to the level Y), and e^{−2ρ(r)}ω_ϑ(r) = ϑIm V_g(r)+O(|ϑ|²G^{1/2}).
**(2.5) Two curves with the same leg** ([A], Lemma 18(a),(b), in a form that covers both windows). Let γ have the leg j (s regular or not), ‖g‖_* ≤ M, 0 < ϑ_0 ≤ ℓ, and suppose that for complex |ϑ| ≤ 2ϑ_0 (1.1) holds on [0,r_a], analytic in ϑ, with |ω_ϑ|+|σ_ϑ| ≤ G^{−4}. Then |ω^W_ϑ| ≤ G^{−9} on [r_a,r_2], φ is analytic in |ϑ| ≤ 2ϑ_0, |φ| ≤ 2G^{−4}e^{−2Y}, φ(0) = 0, φ'(0) = Im V_g(r_2).
If ϑ is real, |ϑ| ≤ 2ϑ_0, and (f_ϑ,γ_ϑ) is also a good pair with the leg j, then |φ(ϑ)| ≤ Ge^{−2(Y+Δ)}.
**(2.6) Proposition 25 of [A2].** Let γ have the leg j, s regular. There is an entire function g_1 with ‖g_1‖ = 1, V_{g_1}(t_i) = 0 for 1 ≤ i ≤ k+2, and |φ''_{f,γ,g_1}(0)| ≥ exp(−Λ⁵).
*Role:* in the direction g_1, which no constraint sees, the second variation is not small; the bound depends on K only.
**(2.7) From 7.5 of [A].** Let s be regular. (a) If γ has the leg j, then P_g(B^{good}) ≥ 0.1·P_g(B) and P_g(B) ≥ e^{−T³}.
(b) Let f, g be independent GEFs, F_θ = cos θ·f+sin θ·g, G_θ = −sin θ·f+cos θ·g, and let a ≥ 0, j ≥ K⁴ be integers. For a C¹ family 𝔟 = (s_θ,γ_θ), 0 ≤ θ ≤ ℓ, of saddles of F_θ with one of their separatrices let 𝒯_𝔟 be the set of the θ ∈ [0,ℓ] for which (F_θ,γ_θ) is a good pair with the leg j, s_θ is regular, e^{−a−1} < P_g(B(F_θ,γ_θ)) ≤ e^{−a}, and G_θ ∈ B^{good}(F_θ,γ_θ). Then
     |𝒯_𝔟| ≤ CℓG^{38}e^{−Δ},   and for fixed f and a fixed pair (s_0,γ_0) of f = F_0, 𝔟 = the family through it:   P_g{𝒯_𝔟 ≠ ∅} ≤ 2^{8m_0}e^{−a}.
If a pair (s,γ) of F_{θ_0}, θ_0 ∈ [0,ℓ], has these properties at θ_0, it belongs to exactly one such family, and |s_θ−s|, |δ_{s_θ}−δ_s| ≤ G^{−9} on it.

## 3. The lemmas of A3 (to be proved)

**Lemma 33 (many legs).** Let (g1) hold, let γ be as in Theorem 6, and let 𝒥(γ) be the set of all j for which γ has the leg j (r^♯ = T). For every y ≥ 0 at least (T−y−K^{52}Δ)/Δ elements j of 𝒥(γ) satisfy jΔ ≥ y. All elements are ≤ T², and 𝒥(γ) is a union of at most m_0 sets of consecutive integers; so at most (2T²)^{2m_0} ≤ G sets 𝒥(γ) are possible.

**Classes.** Let 𝒥 be a finite set of integers ≥ K⁴ (possibly empty), j_n its largest element, 0 ≤ u ≤ 1/100. 𝒩^{(u)}_𝒥(f) is the number of the pairs (s,γ), s ∈ D(0,1+u), such that (f,γ) is a good pair up to the time r^♯ = r_2(j_n)+K (r^♯ = 0 if 𝒥 = ∅), r^♯ ≤ T, and γ has all legs j ∈ 𝒥. For u > 0 these conditions are relaxed: M+u, T+u for M, T; the bounds in (7.2) times 1+u and the radii times 1−u; ρ < jΔ+u; x ≤ 2η(1+u);
c_R ≥ ½−u; the times (8−u)Δ and (1−u)K; slow intervals defined with 2.1η. So 𝒩^{(u)}_𝒥 increases with u. 𝒩^{(u),R}_𝒥 counts only the pairs with δ_s ≥ (1−u)G^{−c_*}; for 0 < δ < G^{−c_*}, 𝒩^{(u),δ}_𝒥 counts only the pairs with (1−u)δ ≤ δ_s ≤ (2+u)δ.
*Measurability:* on a set of full measure these numbers are Borel functions of f, and those formed with (F_θ,G_θ) as in (2.7b) are Borel functions of (θ,f,g); so Fubini's theorem may be used, and the outer probabilities in the two claims are probabilities.
*Rice formula:* E𝒩^{(u),R}_∅ ≤ C,  E𝒩^{(u),δ}_∅ ≤ Cδ²,  and the expected number of the saddles s ∈ D(0,1) with δ_s < κ is ≤ Cκ² (0 < κ < 1).

**Proposition 34 (one step).** Let 𝒥 ≠ ∅, 𝒥' = 𝒥∖{j_n}, u ≤ 1/100−G^{−3}, u' = u+G^{−3}. Then
     (R)  E𝒩^{(u),R}_𝒥 ≤ G^{40}e^{−Δ}·E𝒩^{(u'),R}_{𝒥'};
     (N)  if j_nΔ ≥ 2 log(1/δ), then E𝒩^{(u),δ}_𝒥 ≤ G^{8}e^{−2Δ}·E𝒩^{(u'),δ}_{𝒥'}.
*Role:* it is applied to the elements of 𝒥(γ), the largest first: to all of them if δ_s ≥ G^{−c_*}, and to those with jΔ ≥ 2 log(1/δ) if δ ≤ δ_s ≤ 2δ, δ = 2^ie^{−T/4} < G^{−c_*}; the saddles with δ_s < e^{−T/4} are only counted, and they give the exponent T/2.

**Addition to (2.4), used in (R).** In (2.4) the form (1.1) holds up to the time r_a+2K, with |ω_ϑ|+|σ_ϑ| ≤ G^{−7}; up to this time the points, the speeds and the numbers c, ρ of γ_ϑ and γ differ by relative errors ≤ G^{−6}.

**Lemma 35 (first variation at a nearly degenerate saddle).** Let 0 < δ < G^{−c_*}, 𝒥 ≠ ∅, let (s,γ) be counted in 𝒩^{(u),δ}_𝒥(f), r_2 = r_2(j_n), λ = 2+δ_s, and let e_b be the unit vector in the direction in which γ leaves s. There is a number η_* ∈ [ϱ_0/2,2ϱ_0], depending only on f and γ, such that for all g with ‖g‖_* ≤ M
     V_g(r) = λη_*h'(s)e_b/δ_s+O(H²)  for 0 ≤ r ≤ r_2.
The P_g-probability that ‖g‖_* ≤ M and |Im V_g(r)| ≥ e^{−3M}/δ for all r ∈ [0,r_2] is at least 0.4.

**Lemma 36 (window at a nearly degenerate saddle).** In the situation of Lemma 35 let Y = j_nΔ ≥ 2 log(1/δ), ℓ_N = δe^{−2Y}G^{−5}, ‖g‖_* ≤ M. For complex |ϑ| ≤ 4ℓ_N (1.1) holds on [0,r_a+2K], analytic in ϑ, with |ω_ϑ|+|σ_ϑ| ≤ G^{−4} and e^{−2ρ(r)}ω_ϑ(r) = ϑIm V_g(r)+O(e^{−2Y}G^{−8}).
(Initial values: s_ϑ and the point γ_ϑ(0) of (1.1) are analytic in |ϑ| ≤ δ³e^{−CM}, |s_ϑ−s| ≤ 2|ϑ|H/δ_s, e^{−2ρ(0)}ω_ϑ(0) = ϑIm V_g(0)+O(|ϑ|²δ^{−6}e^{CM}).)
*Role:* ℓ_N is so small that no box is needed; (2.5) is then used with ϑ_0 = ℓ_N.
