Curated by Paata Ivanisvili

# Hostile audit of Theorem H+ (problem N165, critical SQG, compression of level lines)

Target: EX/n165_Hplus_audit_version.md, md5 7eb803026bce4e23572ab599c08bf9e9 (checked).
Started: 2026-12-30 08:53 PST. Finished: 09:22 PST.

**Verdict:** no fatal gap; every proof is complete and correct, given (Q1)-(Q6). Theorem H+: VALID WITH FIXES; the fixes F1-F3 concern the statement and its interpretation, not the proof. All lemmas and propositions: VALID (small additions C1-C10). The theorem gives no new bound for G(M).

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem H+** | **VALID WITH FIXES.** The printed statement is true and is proved for every β < 1. (B) has to connect ρ with the strain, otherwise its clause on the time interval is empty (F1); the word "necessary" in the header is wrong for case (B) (F2); (A) should say that then the gradient itself grows by the factor κ^{−2+5ε} (F3) |
| Lemma 2.1, (2.7)-(2.9) | VALID |
| Facts (F1)-(F3) of Section 3 of the text, Lemma 3.1 (i), (ii), (iii), (iv) | VALID |
| Lemma 4.1, construction of B, Lemma 4.2 (a)-(e) | VALID (C5) |
| Lemma 5.1, Lemma 5.2 | VALID (C6) |
| Lemma 5.3 (kernel of Λ in two parts) | VALID |
| Lemma 6.1, Proposition 6.2 (main term), Theorem 6.3 | VALID |
| Proposition 7.1 (covering) | VALID |
| (8.1), Section 8 (a), (b), (c), (d), Section 9 | VALID (C1, C4) |
| Order of the constants, scaling, torus against plane | correct |
| Quotations (Q1)-(Q6) | correct; three are slightly more general than the audited statements, and these extensions hold (C1, C2, C8, C9) |

Not judged: the proofs of (Q1)-(Q6) themselves (Lemmas 7.1, 7.2, 7.4 and (7.6) of target 6, Theorem H Steps 1, 2, Theorems E, E′, E2); I read them, but took them as audited, as my task says. "VALID" means: valid given these results.

## 1. Claims as I read them

*Theorem H+.* Fix ε in (0,1/40). For every κ ≤ κ₀(ε) there are a square torus of side P₀ = 4Y_w (type 𝒦) and a smooth Θ₀, |Θ₀| ≤ 1, ‖∇Θ₀‖ ≤ κ^{−5ε}, such that (A) or (B). Order of quantifiers: ε, then κ, then torus and datum, then the alternative; t ≤ κ^{−ε} in both cases. This is what is proved.
*Scaling (recomputed).* θ(x,t) = κ^{−1}Θ(P₀x/2π, P₀t/(2πκ)). Then θ_t, u_θ·∇θ and Λθ are κ^{−2}(P₀/2π) times Θ_t, u·∇Θ and κΛΘ (Λ^{−1}∇^⊥ has order 0). So κ = 1, period 2π, ‖θ₀‖ ≤ 1/κ = M, and ∇u and ∇θ₀ get the same factor κ^{−1}P₀/2π. The ratio is ≥ κ^{−1+6ε}/κ^{−5ε} = M^{1−11ε}. So "every β < 1" is right (take 11ε ≤ 1−β), and it holds for every large M, not only for a sequence.
*What is trivial and what is not.* e is fixed (normal of the level line), and in (B) ∇u is a pure strain on a line of oddness. The shear argument (known lower bound for ∇θ, 45° vector) does not give (A) or (B). At t = 0 the strain is ≤ C𝓛κ^{−5ε}. So the statement is not trivial.

## 2. Order of constants and quantifiers

ε → F, C₀, L = 𝓛³, n, m, N, D = (n+4)L𝓛² → constants of (Q1), threshold for Y_w in (Q2) → Y_w ≥ 8D → r₀ (and with it T_* = 4(𝔱(y_*')+L)) → x_w → q₀ → r₁ → κ₀.
Possible circles, checked:
1. *r₀ and T_*.* η = 𝒦°r₀²+𝒦δ₁/r₀, T_* ≤ 𝒦°(Y_w+log(1/r₀)+L), 𝒦° independent of r₀; so ηT_* ≤ 1/(10λ) is possible: first r₀, then κ. The constants 𝒦 in (1.1), (1.2) depend on T_*, so on r₀, but they only multiply δ, δ₁, κ. No circle.
2. *Y_w and T_*.* In (Q2) Y_w is fixed first and T_* is arbitrary of type 𝒦 after it (the functional 𝒜 is conserved up to κ𝒦 per unit of time, there is no Gronwall factor). No circle.
3. *r₁.* Needed: 𝒦°(r₁+𝒦δ)/r₀ ≤ r₀² (3.1 (iii)), 𝒦_a'r₁² < r₁/(2𝒦_a) (5.1), 𝒦_br₁²t₁ ≤ C (6.2). 𝒦_a, 𝒦_a', 𝒦_b come from Lemma 3.1 and Lemma 4.2 (d); B is constructed without r₁, so they do not depend on r₁. No circle.
4. x_p = κ^{5ε} and h₀(t) are smaller than all lengths of type 1/𝒦; Lemma 4.2 (d) holds with constants that do not depend on x_p only because of the arsinh tail of the datum (weight ϑ₀ = 𝓛^{−6}, type 1/𝒦). Checked.

## 3. Step table (step - what I checked - result)

| step | what I checked | result |
|---|---|---|
| (Q1) | against Lemma 7.1 and 7.2 (Step 3) of target 6; kernel on (0,πL) non-decreasing in x for x ≤ min(x',πL/2): p_t(·,x') log-concave, p_t(x,x) increasing on (0,πL/2) (theta function), so the maximum lies between x' and the centre | quoted correctly; the bound for ψ_x is not in Step 3 there, but the same argument gives it (C2) |
| (Q2) | against Theorem H, Steps 1, 2, and Key lemma 1. The hypothesis ‖∇η₀‖ ≤ 𝒦 of Key lemma 1 is dropped; I went through the proof (functional 𝒜(0), choice of Y, dissipation of Casimir and energy, Lemma 7.4 (i)-(iii), (7.6)): only |η₀| ≤ b, the support and ‖∇Θ(t)‖ ≤ κ^{−2} are used | correct, also for x_p = κ^{5ε} |
| (Q3)-(Q5) | against the proofs of E′ (steps 2-6), E (with A(t)+A₀), E2 (with the length of the interval of F2 of the audit); "≤" in (1.3) and Lipschitz ϑ: all functionals have weights ≥ 0 and only upper bounds of Y', Z' are used; the viscous term needs only sup|ϑ| and log‖∇ϑ‖. The bounds q_Z ≥ c(X/R₀)^{1/2} on Q_{R₀/8} and l/e ≤ q_Y on Q_l are not printed in the sources; they follow from the definitions of the weights (`weights_F1_schur.py`: c = 2.8; 1/e) | quoted correctly; |ϑ| ≤ b everywhere has to be added to (LS) (C1) |
| (Q6) | rescaled Proposition 4: factor C‖Θ₀‖S₀/κ | correct |
| Section 2, a priori bound | ‖∇Θ‖ > κ^{−2} gives S₀ ≥ cκ^{−1} by (Q6), so (A); ‖∇Θ_in‖ ≤ κ^{−5} (also directly: N' ≤ ‖∇u‖N−cκN²/b, so N ≤ C‖∇u‖b/κ ≤ κ^{−3−o(1)}) | correct |
| arm, (2.1), T_*, r₀, x_w, q₀ | {|ψ_g| ≤ 2q₁} is thin because ψ_g increases in x on (0,πL/2); parity in y at both ends gives the factor U_a(y) in the error | correct |
| datum (2.2), (2.3) | smooth and odd extension; |Θ₀| ≤ 1; ‖∇Θ₀‖ ≤ Cκ^{−4ε}+𝒦; two-sided bounds of Π' | correct |
| Lemma 2.1 | maximum point argument (H_i ≥ 1 near the boundary, so distance ≥ 1/𝒦), A_{i+1} = 𝒦(κb+A_iδ₁)+κ𝒦, δ₁^N ≤ κ²; sign of ∂_t+u·∇ for every cut-off (a)-(e); data at t = 0 and t = T_s; the case near x = πL (Dirichlet kernel) | correct |
| (2.7)-(2.9) | d₀−d = c₁(1−d₀)/(1−c₁) for d₀ > c₁; φ convex, φ'(d₀)(1−d₀) = 1_{d₀>c₁}(1−d); perimeter estimate | correct |
| Facts (F1)-(F3) of the text, (3.1), Lemma 3.1 (i), (ii), (iv) | equations of h, h_y/h, (3.2), (3.3), frames (3.4), sources of the higher derivatives | correct |
| Lemma 3.1 (iii) | D1 | correct |
| Lemma 4.1, construction, Lemma 4.2 | H(z') ≥ H/8 for |x'−x| ≤ H/2; gain κ/H ≤ 𝒦κ^ε and b per step; formula for R; supports; (d): (x_p+|X(0)|) cancels between Π' and ∂_xX(0), so 𝒦 is free of x_p and r₁; (e) by 3.1 (iv) | correct (C5) |
| Lemma 5.1 | m convex, m−xm' ∈ [0,4r₁]; sign of B^{(0)}_x(m,y); four regions where Z ≥ Θ_in is clear; initial time; B^{(0)}(4r₁)−B^{(0)}(3.5r₁) ≥ b/𝒦 | correct (C6) |
| Lemma 5.2 | all four claims, both signs of Z, the cases Z < x/2 and |Z| > 2H | correct |
| Lemma 5.3 | D2 | correct |
| Lemma 6.1 | (i) D3; (ii) comparable part, part H' ≥ 4H or ≤ H/4 (|x−x'| ≥ c max(H,H')), one-dimensional Schur tests; (iii) q = 𝓛 | correct |
| Proposition 6.2, Theorem 6.3 | D3; ∬|w| ≤ 𝒲_0(w)(∬H^{−1})^{1/2} ≤ 𝒦κb; c₁ = 4ϑ₀ absorbs ϑ₀+𝒦κ^ε | correct |
| Proposition 7.1 | D4 | correct |
| (8.1), torus against plane | D6 | correct |
| Section 8 (a)-(d), Section 9 | D5, D7 | correct |

## 4. Points that decide the validity (own derivations)

**D1. Lemma 3.1 (iii): ∂_xX(0) ≥ (x_p+|X(0)|)/(𝒦H) for |x| ≤ 10r₁. Correct.**
Backwards in time X' = XA, Y' = −U; for a variation (ξ,q), ξ' = (A+XA_x)ξ+XA_yq, q' = −U_yq−U_xξ. With p = ξ/H_τ and (log H_τ)' = A₀+O(𝒦°X²) one gets (3.3); U_y = ψ_{e,xy} ≥ −𝒦δ is (F1), so q is not amplified; U_x = O(|X|) because ψ_e is odd in x. The coupling is O(𝒦°𝓛)·O(𝒦°r₀log(1/r₀)) < 1 for small r₀, and for the field H∂_x this gives p ∈ [½,2], |q| ≤ 𝒦°r₀log(1/r₀)H_τ.
*Case 2* (the trajectory leaves |X| ≤ r₀ at z₁ = (r₀,Y₁)): for v = ∂_x(X,Y): α = v·u_s/|u_s|² = −(ψ_yv₁−ψ_xv₂)/|∇ψ|², β = ∇ψ·v. As ψ = λxy+O(|xy||z|²) (odd in x and in y), ψ_y(z₁) = λr₀(1+O(𝒦°r₀²)), |ψ_x(z₁)| ≤ 𝒦°|Y₁|, |Y₁| ≤ 𝒦°(r₁+𝒦δ)/r₀ ≤ r₀²; so −α ≥ v₁/(2λr₀), |β| ≤ 𝒦°v₁r₀²log(1/r₀). For the shear: with n = ∇ψ/|∇ψ|², w = n+au_s, w' = (∇u_s)w one finds a'|u_s|² = u_s·(∇u_s)n+n·(∇u_s)u_s, so |a'| ≤ 2|∇u_s||u_s|^{−2}, and ∫dσ/X² ≤ 𝒦°∫_{r₀}dX/X³ gives |a| ≤ 𝒦°r₀^{−2}. Hence |aβ| ≤ 𝒦°v₁log(1/r₀), which is small against −α ≥ v₁/(2λr₀): *this is the point that decides*, and it holds because β has the factor r₀² (that is, |v₂| ≤ 𝒦°r₀log(1/r₀)v₁ and |Y₁| ≤ r₀²). The last term βψ_x/|∇ψ|² at z₀ is ≤ 𝒦°v₁log(1/r₀)(r₁+𝒦δ)/r₀. So ∂_xX(0) ≥ ψ_y(z₀)v₁/(4λr₀) ≥ v₁/𝒦° ≥ r₀/(𝒦°H), and x_p+|X(0)| ≤ L. The constant depends on r₀, not on r₁. No sign can change: ∂_xX(0) > 0.
*Test* (`n165_Hplus_audit_code/identity_52_and_lemma31.py`): ψ = arsinh x·arsinh y (it has all signs of (Q1)), 400 random points and times, H from 10^{−10} to 10^{−3}: ∂_xX(0)·H/(x_p+X(0)) ≥ 0.16.

**D2. Lemma 5.3: the kernel split into near and far part. Correct.**
(a) *Identity (5.2)* holds for every B, every Z^♭ with Θ^♭ = B(Z^♭,y') (also for Z^♭ = x', p(z') = 0): insert p = (Z−x)Θ−∫_x^ZB and shift the variable in ∫_x^ZB(s+σ,y')ds. Checked also numerically (error 10^{−13}).
(b) *Near part.* z ∈ supp g_1g^{(j)}: |x| ≤ 2r₁, |y| ≤ D−L𝓛²/2; |y−y'| ≤ L𝓛²/4 gives |y'| < D−1, so z' ∉ 𝒟 means |x'| ≥ 3r₁. For z' ∈ 𝒟 the segment from Z^♭ to Z+σ lies in |s| ≤ 9r₁, |y'| ≤ D, where B_x > 0: right side ≥ 0. For z' ∉ 𝒟 it is ≤ 𝒦b(Z−x)²/r₁ ≤ 𝒦p/r₁, total ≤ κ𝒦p/r₁² ≤ δp.
(c) *Far part.* The bracket is p(z)−[(Z−x)Θ_in(z')−∫_x^ZB(s+σ,y')ds]. p(z) ≥ 0 has the good sign. Θ_in(·,y') and B(·+c,y') have mean 0 over a period in x', so only the non-zero Fourier modes of K in x count, and these are O(e^{−|y−y'|/L}): e^{−c𝓛²}. p itself is not odd (it is even in x), so Λp could not be cut off in this way; with the split only Λ^np occurs, and −κ∫gg_1Λ^np = −κ∫pΛ^n(gg_1) involves p only where g^{(j+1)} = 1. So the split is needed and it works.
(d) Transport terms: with u_c = V_e+u_B, ∫_x^Zu_c·∇B(s,y)ds−u₁w−u₂∫_x^ZB_y = [strain]+[shear]−𝐡₁w−𝐡₂∫_x^ZB_y; signs correct for Z < x, too. |s||∫_x^sds'/(h+|s'|)| ≤ C𝓛|s−x|: correct.

**D3. Proposition 6.2, main term. Correct.**
𝐡₁[w] = −∂_yΛ^{−1}w =: −Tw, T antisymmetric (kernel ∂_yG_S odd). So −∫gg_1𝐡₁[w]w = ⟨gg_1w,Tw⟩ = ½⟨w,[gg_1,T]w⟩, kernel (gg_1(z)−gg_1(z'))∂_yG_S(z−z'). w is odd and gg_1 even in x: folding to 0 < x,x' < πL replaces ∂_yG_S by ∂_yG_S(x−x',·)−∂_yG_S(x+x',·) = O(r^{−2}min(1,xx'/r²)), and the first factor is ≤ 𝒦r. Schur with x^{−1/2}: ∫r^{−1}min(1,xx'/r²)(x/x')^{1/2}dz' = Cx (homogeneous of degree 1; converges at x' = 0, at z, and at infinity like ∫r^{−3/2}dr). So the term is ≤ 𝒦∫g^{(j+1)}x w² ≤ 𝒦L∫g^{(j+1)}min(H,1)w² = 𝒦𝒲_{j+1}(w)² ≤ 𝒦b𝓔_{j+1}. The gain b = κ^ε comes from w² ≤ 𝒦bp/H (Lemma 5.2, first claim) and needs the weight x, that is, the oddness; without it 1/h would appear. The far pairs are e^{−c𝓛²}, although w ~ b for |y| > D+L: w is odd in x. Both points of a near pair lie where g^{(j+1)} = 1 (distance L𝓛²/4 < L𝓛²/2). 
Other terms: signs of the fluxes (u₂g' ≤ 0 on N_{1/4}∩{|x| ≤ L/2+1}, |y| ≥ L𝓛², because ψ_x ≥ c log L there and |x| ≤ C₀; u₁g_1'(p−ϖw²) ≤ 2δ₁|g_1'|ϖw²), outer part (ϖ·𝒦b = 𝒦, again the gain b from 𝒲²), viscous term κϖ∫g⁺w² ≤ κ𝒦𝓔_{j+1}/min h ≤ 𝒦κ^ε𝓔_{j+1}: correct. Iteration: E_j ≤ 𝒦κ^εE_{j+1}+𝒦κ²b for j < n, E_n ≤ 𝒦b, nε ≥ 4. The Gronwall factor e^{ρt₁} ≤ C needs only 𝒦_br₁²t₁ ≤ C.

**D4. Proposition 7.1, covering. Correct.**
Put τ = 𝔱(y) ∈ [𝔱_a,𝔱_*], s = t−τ−1/λ. For |τ'−τ| ≤ 1/(2λ): (1−2η)(t−s) ≥ τ+1/λ−1/(5λ) > τ' and (1+2η)(t−s−3/λ) ≤ τ−2/λ+1/(5λ) < τ', because 2ηT_* ≤ 1/(5λ); and τ' < 𝔱_* because Y_w−y > r₀/2048 > r₀/4096. For t ≤ t_f: s ≤ t_f−𝔱_a−1/λ = t₁−5/λ, allowed. 𝔱_*−𝔱_a = λ^{−1}log 1024 = 6.93/λ, so ≤ 9 values of s are enough. h₀(s) ≤ 2h₀((t−𝔱_*−2/λ)₊) ≤ Ch̄(t). s < 0 means τ > t−1/λ; then y > y_c(t), since (1+2η)(t−T_s)+2 ≤ t−1/λ. Fluxes: top y_+ moves with (1−2η)U_a < u₂, bottom y_− with (1+2η)U_a > u₂, so fluid only leaves; at x = r₀ and x = x_w the values of |ψ_g| lie in the ranges of (2.4), (2.5), so d = 0 there, also for the segment {y = r₀, x_w ≤ x ≤ r₀} (|ψ_g| ≥ 2q₀). The dissipation adds κ𝒦 ≤ κ^{1−ε}. At t_f the fluid with d = 1 that came from x > L/4 after the time T_s has not arrived: 𝔱_a ≥ (1+2η)(t_f−T_s)+2 because T_s ≥ t₁+𝓛².

**D5. Section 8 (b). Correct.** The deciding inequality: ∬dd'ϕ∂_xG = ½∬dd'ϕ(∂_x+∂_{x'})G+½∬dd'(ϕ'−ϕ)∂_{x'}G, (∂_x+∂_{x'})G ≥ 0 and d' ≤ 1. So the deficit can take back at most one half of ∫dϕ(−U₂), whatever its shape; what remains, (b/2)∫dϕ(U₂+J), is ≤ (Cb/R₁)∫dϕy. The commutator is ≤ C𝓛²L₁^{−1}a_tot^{1/2}, small against λL₁/b because a_tot ≤ 𝒦κ^{9ε/2} ≪ κ^{2ε}. (The bound (a) is needed here and for the hypothesis ∫_{Q_R}d ≤ ε₀L₁² of (Q4) in (c).) Then φ'y ≥ 2φ−tiny gives the rate 1.7λ > 1.1λ, so 𝒴 follows h̄. Checked: φ' continuous at L₁/4; φ ≤ (L₁/𝓛²)φ' below; ∂_xG ≥ 0 for |z'| ≥ 8|z| (q(·,s) increases on [0,s/2], x+x' ≤ 2|z| < s/2); J = ∫G cos over the arc. *Tests* (`kernel_facts_section8b.py`, `self_interaction_8b.py`): formula for (∂_x+∂_{x'})G to 10^{−14}; J ≤ 0.65xy/R₁² (text 2.3), tail of U₂ ≤ 0.96y/R₁ (text 2.3); for 400 sets d the first half is never exceeded and the commutator constant is ≤ 0.03.

**D6. (8.1), torus against plane. Correct.** G in (LS) is the kernel of the plane for odd-odd functions. ϑ is periodic; all images of Q_{R₀} except the four quadrants at O, and the part |z| ≥ R₀, are at distance ≥ R₀/2 from |z| ≤ R₀/2 and are odd in x and in y about O, so their velocity is smooth, with components ≤ 𝒦b|x|, 𝒦b|y| (the lattice sum converges because of the oddness). They belong to E. The error of the truncation, b(d₀−d)1_{Q_{R₀}} ≤ c₁b = 4b𝓛^{−6}, gives ≤ C𝓛c₁b ≤ Cb𝓛^{−5} < τ; the logarithm comes from ‖∇d‖ ≤ κ^{−C}. In Sections 3-6 everything is on the cylinder; periods in y enter only through e^{−c𝓛²}. The signs: ϑ < 0 for x,y > 0, U₁ > 0 > U₂, the same orientation as (λx,−λy). So front and background help each other.

**D7. Exponents of Section 8, recomputed.** Area at the arm: h̄ ≤ κ^{1−ε} at the end. (a) a_tot ≤ κ^{5ε}·κ^{−ε/2}. (b) A ≤ L₁^{−2}𝒴 ≤ κ^{−2ε}h̄. (c) Y ≤ e^{−2λt}+κ^{ε}·κ^{−2ε}h̄; e^{−2λt₁} = κ^{2−12ε} ≤ κ^{1.7} for ε < 1/40; area in Q_{L₁} ≤ Y/L₁ ≤ κ^{−2ε}h̄ ≤ κ^{1−3ε}. (d) h₀ = κ^{1−4ε}, ρ ≤ 𝒦κ^{1−4ε}, mean strain ≥ 0.01κ^ε/ρ ≥ κ^{−1+5ε}/𝒦; |I'| ≥ 200Λ₀ρ/b with Λ₀ ≥ ½𝓛. All up to factors 𝒦. The rates 1.7λ and 2λ are both larger than 1.1λ, so the old deficit (wall layer, 0 < y < x_p at t = 0) is gone at t_f. Correct.

## 5. Issues (fatal / to be fixed / cosmetic), with full text of the fixes

(F1, F2, F3 below are issues of this audit, not the facts (F1)-(F3) of the text.)

**Fatal:** none. **No proof has to be changed.** F1-F3 concern statements and their interpretation.

**F1 (to be fixed). (B): the clause on the length of I' is empty as printed.** The number ρ is not connected with a: the printed (B) only asks for *some* ρ ≤ κ^{1−5ε} and an interval of length ≥ log(1/κ)ρκ^{−ε}. If ∇u = diag(a,−a), a > κ^{−1+6ε}, at one time, this holds for a short interval by continuity, with a very small ρ. So as printed nothing is said about the duration. (The form F1 of the earlier audit, for β < 2/3, has the same defect.) The proof gives a meaningful statement: ρ and the segment do not depend on t ∈ I', and (8.6) bounds a mean. *Replace (B) by:*
"(B) There are a straight line ℓ with unit normal e, on which Θ = 0 and u·e = 0 for all times (so ∇u is diagonal on ℓ in the directions (ℓ,e), with entries (a,−a), a = −e·∂_eu), a segment σ ⊂ ℓ of length ρ ≤ κ^{1−5ε}/100 and a time interval I' ⊂ [0,κ^{−ε}], such that for all t ∈ I' the mean of a(·,t) over σ is ≥ r := 0.01κ^ε/ρ ≥ κ^{−1+6ε}, and |I'| ≥ r^{−1}log(1/κ). In particular for every t ∈ I' there is a point z ∈ σ with a(z,t) ≥ r."
*In Section 9 replace the first two sentences by:* "Let t ∈ I'. On the wall y = 0 u₁(0,0,t) = 0, so by (8.6) the mean of ∂_xu₁(·,0,t) over 0 < x < ρ is u₁(ρ,0,t)/ρ ≥ 0.01b/ρ = r. By (d) ρ ≤ 𝒦κ^{1−4ε} ≤ κ^{1−5ε}/100, so r ≥ κ^{−1+6ε}; and |I'| ≥ 200Λ₀ρ/b ≥ 100𝓛ρ/b = 𝓛/r."
*In the normalization κ = 1:* "mean compression ≥ r on σ during a time ≥ r^{−1}log M, with r ≥ M^β‖∇θ₀‖_∞." (r and 1/time scale in the same way.)

**F2 (to be fixed). Header, "which is necessary, but not sufficient".** By (Q6) an exponent above 1 needs a compression ≫ ‖∇θ₀‖ *at points where |∇θ| is largest*. (B) gives it at a point of a line on which Θ = 0; it is not shown that |∇Θ| is largest, or comparable with its maximum, there. So what (B) gives is not the necessary condition. *Replace the sentence "The theorem gives no new bound for G(M): … exponent above 1." by:*
"The theorem gives no new bound for G(M). It shows that the compression of a level line can exceed the initial gradient by almost the full power of M. By (Q6) an exponent above 1 needs such a compression at the points where |∇θ| is largest. In case (B) the compressed level line is {Θ = 0} on a line of oddness, and it is not shown that |∇Θ| is largest there; so (B) removes one obstacle to an exponent above 1, but it is neither the necessary condition nor a sufficient one."

**F3 (to be fixed). (A) hides the stronger fact that is proved.** (A) is used only if ‖∇Θ(t)‖_∞ > κ^{−2} for some t ≤ κ^{−ε}. Then the gradient has grown by the factor ≥ κ^{−2+5ε}, an exponent close to 2. The reader should see that the alternative is "a much larger growth of the gradient, or (B)". *Add to (A):* "This is the case in which ‖∇Θ(t)‖_∞ > κ^{−2} for some t ≤ κ^{−ε}; then G(1/κ) ≥ κ^{−2+5ε}." *Add to the last section:* "It is not known whether (A) occurs. In case (B) the bound ‖∇u‖_∞ ≤ C𝓛‖∇Θ‖_∞ gives ‖∇Θ(t)‖_∞ ≥ κ^{−1+7ε}, that is, the known exponents below 1 again."

**Cosmetic** (small additions to the text; no conclusion depends on them)

C1. (LS): add "|ϑ| ≤ b everywhere". The viscous terms of (Q3)-(Q5) use sup|ϑ| on the whole plane. True in Section 8, since 0 ≤ ϑ^♯ ≤ b on 𝒞.
C2. (Q1), lower bound of ψ_x: Step 3 of the proof of Lemma 7.2 gives only ψ_y. *Add:* "ψ_x = Λ^{−1}(F'(ψ)ψ_x) in the class even about x = 0, odd about x = πL/2, odd in y, where Λ^{−1} has a positive kernel; this kernel is ≥ min(y,1)/𝒦 for 0 ≤ x,x' ≤ C₀, 0 < y ≤ C₀², C₀ ≤ y' ≤ C₀+1, and ∫₀^{C₀}F'(ψ)ψ_xdx' = F(ψ(C₀,y')) = 1 for y' ≥ C₀. For y ≥ C₀² use (Q1)."
C3. Section 3: "the time with h₀(t₁) = κ^{1−ε}" should be "the first time" (h₀ is monotone only up to factors 1+o(1)).
C4. Section 8 (b): |ϕ'−ϕ| ≤ C(𝓛²/L₁)r max(ϕ,ϕ') is false where ω varies. *Replace by* "|ϕ'−ϕ| ≤ C(𝓛²/L₁)r[max(ϕ,ϕ')+e^{−c𝓛²}]" (∇ω ≠ 0 only for |z| ≥ R₁/4, where θ ≤ e^{−c𝓛²}); the new term is tiny.
C5. Lemma 4.1 is used for |y| ≤ Y_w/3, Lemma 3.1 (i) is stated for |y| ≤ Y_w/4. *Add to 3.1 (i):* "the bounds for h hold for |y| ≤ Y_w/3" (same proof: backward characteristics on the axis move towards 0).
C6. Lemma 5.1: Z is even in x, so it is not in 𝒳. *Add:* "On the torus B^{(0)}(m(x),y,t) is continued by 0 for |y| ≥ D+L, and in S(|y|−D+1) |y| is the distance to 4Y_wℤ."
C7. "‖∇u‖_∞ ≤ κ^{−2−o(1)}" (Section 2) needs a bound κ^{−C} for second derivatives. *Add:* "With N₁ = κ^{−2}, M₂ = ‖∇²Θ‖_∞, D₂ = ∫|∇²Θ(z)−∇²Θ(z')|²|z−z'|^{−3}dz' ≥ cM₂³/N₁ at a maximum point, |∇²u(z)| ≤ C(ρ'D₂)^{1/2}+CN₁/ρ' with ρ' = N₁/M₂, and ‖∇u‖_∞ ≤ CN₁(1+log(2+M₂/N₁)), one gets M₂M₂' ≤ −cκM₂³/N₁+CN₁³M₂/κ+CN₁M₂²(1+log(2+M₂/N₁)), so M₂ ≤ κ^{−6} on [0,κ^{−ε}]."
C8. Header: "(Q1)-(Q6) … quoted with exact statements". Three quotations are slightly more general than the audited statements: (Q2) without ‖∇η₀‖ ≤ 𝒦, (Q3)-(Q5) with "≤" and Lipschitz ϑ, (Q4) with A(t)+A₀. I checked these extensions (Section 3); say so in the header.
C9. (Q2) cites "Key lemma 1 in n165_8_level2.md", a file with statements only. The proof is in Theorem H, Steps 1, 2 of text 8 and in Sections 7.1-7.5 (up to (7.6)) of target 6; cite these.
C10. Notation: Z has four meanings (Z_i in 2.1, Z(z,t) in 5.1, the inverse function in Section 5, the functional in (Q3)); τ is a time in Section 3 and an error in Section 8. Rename in a paper.

## 6. What the theorem means for the question of the source

*The question* (KNV 2007, sheet): how fast does G(M) grow; c_αM^α ≤ G(M) ≤ Ce^{CM} for α < 1. **Theorem H+ does not answer it and gives no new bound**, neither from above nor from below. The text says so in its header and in its last paragraph; this is clear enough. Not clear are the word "necessary" (F2) and the content of (A) (F3).
*What it contributes* concerns one item of "What remains open": a lower bound with an exponent above 1. All constructions so far compress with a strain of the size of ‖∇θ₀‖ (up to logarithms), and then the exponent 1 is the limit. H+ shows that the flow itself can produce a pure strain larger than ‖∇θ₀‖ by M^β, every β < 1, on a segment of a line of oddness and for a time ≥ log M/strain. It contains Theorem H of text 8 (β < 2/3) and should replace it.
*What is missing for an exponent above 1.* (i) In case (B) Θ = 0 on the line x = 0 along which the fluid enters the new saddle, and Θ = 0 on ℓ. So the saddle compresses fluid with small values. By Theorem D′ of text 8 a value M^{−μ} with μ < β on the entering streamline would be enough (under the other hypotheses of that theorem), so now any μ < 1; no example is known. (ii) Theorem D′ needs a pointwise lower bound of the strain near the stable curve; H+ has a mean over σ. (iii) It is not known that |∇Θ| is largest near σ.


## 7. Novelty and credit

Short search (3 queries: growth of the strain or compression for critical SQG; fronts or patches that meet at a hyperbolic point on a line of symmetry; recent work on the KNV bound). Nothing found that contains H+ or a power of M for a compression of level lines. Credits that the text should give: Constantin-Majda-Tabak (compression of fronts at saddles), Constantin-Vicol (nonlinear maximum principle, Q6), Kiselev-Šverák, Zlatoš, He-Kiselev (odd-odd flows with a saddle at the corner), Killworth-McIntyre and McIntyre-Shepherd (density p). *To be added:* A. Kiselev, L. Ryzhik, Y. Yao, A. Zlatoš, Finite time singularity for the modified SQG patch equation, Ann. of Math. 184 (2016), 909-948: patches of opposite sign that are driven into the corner of a quadrant; the geometry at O is the same. (Seen: abstract and introduction.) New as far as I can see: the lower bound itself, the symmetrization with (∂_x+∂_{x'})G ≥ 0 and d' ≤ 1 with a weight that follows the arriving layer (Section 8 (b)), the logarithmic tail of the datum that keeps B monotone, the split of Λ in Lemma 5.3.
*Remark (own, conditional).* Without a rate the necessary condition itself is known if the manuscript of Silvestre (December 2026, unrefereed) is right: for its datum N = ‖∇θ‖_∞ is unbounded on [0,T_*) for κ = 0; D⁺N ≤ cN with c the compression at the points of largest gradient; the solutions of (SQG_κ) converge in C¹ on [0,T], T < T_*; so sup c/‖∇Θ₀‖ → ∞ as κ → 0. H+ gives a power, but at another place.

## 8. Recommended text for the sheet; what stays open

*For the third item of "What remains open" (at most eight lines), together with F4 of the audit of text 8:*
```latex
\emph{Compression by almost the full power of $M$} (hostile audit: valid). For every $\beta<1$ and all large $M$ there are smooth periodic data with $\|\theta_0\|_\infty\le M$ such that either $\sup_t\|\nabla\theta(t)\|_\infty\ge M^{1+\beta}\|\nabla\theta_0\|_\infty$, or, on a segment of a line of oddness of $\theta$ with normal $e$, the mean of $-e\cdot\partial_eu$ is at least $r$ during a time $\ge r^{-1}\log M$, with $r\ge M^\beta\|\nabla\theta_0\|_\infty$. (A thin front, made by a saddle of a steady flow, runs into this line and collides with its mirror image.) This gives no new bound for $G(M)$: an exponent above $1$ needs such a compression at points where $|\nabla\theta|$ is largest; here $\theta=0$ on the line and on the streamline that enters the saddle.
```
(No blind reconstruction yet; say so in the status line of the sheet. Constants: with 11ε ≤ 1−β, (A) gives the factor M^{2−5ε} ≥ M^{1+β}, and (B) in the form F1 gives r ≥ M^{1−11ε}‖∇θ₀‖.)

*What stays open.* (1) The growth of G(M); any exponent above 1. (2) Whether case (A) occurs. (3) A compression ≥ M^β‖∇θ₀‖ at points of largest gradient, or with values ≥ M^{−μ}, μ < β, on the streamline that enters the saddle. (4) The scale of the example: the period in the variables of (SQG_κ) is 4Y_w = κ^{−o(1)}, so the data are not bounded in C¹(𝕋²) after scaling (as for Theorem A of the sheet). (5) A blind reconstruction of H+.


## Log
- 09:22 PST: proofread; D5 corrected ((a) is used in (b) and in (c)); text for the sheet shortened; report finished
- 09:21 PST: verdict table saved; tests of the weights, of (F1) and of the Schur constants (C = 12.8 in 6.1 (i), 1.1 in 6.1 (ii), uniform in h): consistent
- 09:20 PST: Sections 6, 7, 8 saved
- 09:19 PST: C1-C10 saved
- 09:19 PST: F1, F2, F3 saved (statement of (B), meaning, statement of (A))
- 09:17 PST: step table completed; D6, D7 saved (Section 8: correct). Next: issues and fixes
- 09:17 PST: D3, D4, D5 saved (Prop. 6.2, Prop. 7.1, Section 8 (b): correct); test of the self-interaction inequality
- 09:15 PST: literature search (3 queries); D1, D2 saved (Lemmas 3.1 (iii), 5.3: correct)
- 09:13 PST: quotations (Q1)-(Q6) compared with their sources; numerical tests of the kernel facts of Section 8 (b), of identity (5.2) and of Lemma 3.1 (iii) in a model flow: consistent
- 09:10 PST: scaling, quantifiers, order of constants checked: correct (Sections 1, 2)
- 09:05 PST: md5 checked; target, sheet, n165_8_audit_hostile.md, the proofs of Theorems E, E', E2, H (n165_8_audit_version.md) and Sections 3.1, 7.1-7.8 of target 6 read once. First reading: no fatal gap seen; now line by line.
