Curated by Paata Ivanisvili

# N165 — Theorem H⁺: an SQG flow compresses a level line at the rate M^β‖∇θ₀‖_∞, for every β < 1. Complete proof

Target sqg-gradient-growth-8, constructor A, 30 December 2026 (PT). Everything is proved here, except the results (Q1)–(Q6) of Section 1. These were audited (`audit_hostile_A.md`: valid). [C8] Three of them are quoted in a slightly more general form than there: (Q2) without a bound for ∇η₀, (Q3)–(Q5) with "≤" and for Lipschitz ϑ, (Q4) with A(t)+A₀; the hostile auditor of this text has checked these extensions.

**Version with the fixes, 30 December 2026.** This is the audited text (md5 7eb803026bce4e23572ab599c08bf9e9; unchanged copy: `constructor_Hplus_audited.md`) with the fixes F1 to F3 and C1 to C9 of `audit_hostile_Hplus.md`. Every changed place has a mark in square brackets. Checks: `AUDIT_Hplus.md`.

[F2] The theorem gives no new bound for G(M). It shows that the compression of a level line can exceed the initial gradient by almost the full power of M. By (Q6) an exponent above 1 needs such a compression at the points where |∇θ| is largest. In case (B) the compressed level line is {Θ = 0} on a line of oddness, and it is not shown that |∇Θ| is largest there; so (B) removes one obstacle to an exponent above 1, but it is neither the necessary condition nor a sufficient one.

(SQG_κ): Θ_t+u·∇Θ+κΛΘ = 0, u = ∇^⊥Λ^{-1}Θ, ∇^⊥ = (−∂_y,∂_x), Λ = (−Δ)^{1/2}.

**Theorem H⁺.** For every ε ∈ (0,1/40) and all small κ there are a torus and a smooth Θ₀ on it with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−5ε}, such that the solution of (SQG_κ) has one of the following properties.
(A) At some time t ≤ κ^{−ε} there is a point z with |∇Θ(z,t)| = ‖∇Θ(t)‖_∞ and −e·∂_eu(z,t) ≥ κ^{−1+6ε}, where e = ∇Θ(z,t)/|∇Θ(z,t)|. [F3] In the proof this is the case in which ‖∇Θ(t)‖_∞ > κ^{−2} for some t ≤ κ^{−ε}; then G(1/κ) ≥ κ^{−2+5ε}.
(B) [F1] There are a straight line ℓ with unit normal e, on which Θ = 0 and u·e = 0 for all times (so ∇u is diagonal on ℓ in the directions (ℓ,e), with entries (a,−a), a = −e·∂_eu), a segment σ ⊂ ℓ of length ρ ≤ κ^{1−5ε}/100 and a time interval I' ⊂ [0,κ^{−ε}], such that for all t ∈ I' the mean of a(·,t) over σ is ≥ r := 0.01κ^ε/ρ ≥ κ^{−1+6ε}, and |I'| ≥ r^{−1}log(1/κ). In particular for every t ∈ I' there is a point z ∈ σ with a(z,t) ≥ r.

In both cases the level line of Θ through z is compressed in the direction of its normal at the rate ≥ κ^{−1+6ε}.
*In the normalization κ = 1:* let P₀ be the period and θ(x,t) = κ^{−1}Θ(P₀x/2π, P₀t/(2πκ)). This is a 2π-periodic solution of θ_t+u·∇θ+Λθ = 0 with ‖θ₀‖_∞ ≤ M := 1/κ, and the quotient of ∇u and of ‖∇θ₀‖_∞ does not change. So for every β < 1 there are arbitrarily large M and smooth data with ‖θ₀‖_∞ ≤ M for which a level line is compressed, in the sense of (A) or (B), at a rate ≥ M^β‖∇θ₀‖_∞.
(The direction e has to be fixed as in (A), (B): for an arbitrary unit vector the shear in a thin front gives −e·∂_eu ≥ c‖∇Θ‖_∞/log(1/κ), and the statement would follow from the known lower bound G(M) ≥ c_αM^α, α < 1.)

*Idea.* A big steady flow has a saddle P that does not lie on a line of oddness in y, and its outflow line x = 0 runs into a wall y = Y_w (a line of oddness) at the point O. A front of height b = κ^ε on x = 0 is compressed at P at a rate λ ~ 1 until its thickness is ~κ^{1−ε}; it travels to O and collides there with its mirror image. The front makes its own saddle of strain b/(thickness) at O.

## 1. Conventions and quoted results
**Parameters.** ε ∈ (0,1/40), κ ≤ κ₀(ε), 𝓛 = log(1/κ), b = κ^ε, δ = κ^{ε/3}, δ₁ = κ^{ε/4}, L = 𝓛³, n = ⌈4/ε⌉, D = (n+4)L𝓛², x_p = κ^{5ε}, ϑ₀ = 𝓛^{−6}, c₁ = 4ϑ₀.
𝒦 denotes numbers ≥ 1 that are at most exp((log 𝓛)^C), C depending only on ε, on the number of derivatives and on the exponents of the numbers of this type that were fixed before; they may change from line to line. So 𝒦 ≤ κ^{−s} for every s > 0, and powers of 𝓛 are of type 𝒦. A length of type 1/𝒦 is the inverse of such a number. 𝒦° denotes numbers of type 𝒦 that do not depend on the small lengths r₀, r₁, q₀ introduced below. "a ~ b" means equality up to a factor 𝒦.

**(Q1) Background** [Lemma 7.1 of `sqg-gradient-growth-6`]. F: ℝ → [−1,1] is a fixed smooth odd non-decreasing function, F = 0 on [0,1], F = 1 on [2,∞). On S = (ℝ/2πLℤ)×ℝ there is a smooth ψ, odd in x, odd in y, even about x = πL/2, with Λψ = F(ψ) and: ψ_y > 0 for 0 < x < πL; ψ_x > 0 for 0 < x < πL/2, y > 0; ψ ≥ 2 for C₀ ≤ x ≤ πL−C₀, y ≥ C₀; |ψ| ≤ CL, |∇ψ| ≤ C log L, |∂^jψ| ≤ C_j(log L)^{C_j}; ψ_x ≥ c log min(y,L) for 0 ≤ x ≤ C₀, y ≥ C₀²; λ := ψ_xy(0,0) ∈ [c,C log L].
Consequences: ψ_y ≥ min(x,πL−x,1)/𝒦 for |y| ≤ C₀², and ψ_x ≥ min(y,1)/𝒦 for 0 ≤ x ≤ C₀, y > 0 (positive kernels; for ψ_y see Step 3 of the proof of Lemma 7.2 there. [C2] For ψ_x: ψ_x = Λ^{-1}(F'(ψ)ψ_x) in the class even about x = 0, odd about x = πL/2, odd in y, where Λ^{-1} has a positive kernel; this kernel is ≥ min(y,1)/𝒦 for 0 ≤ x,x' ≤ C₀, 0 < y ≤ C₀², C₀ ≤ y' ≤ C₀+1, and ∫₀^{C₀}F'(ψ)ψ_xdx' = F(ψ(C₀,y')) = 1 for y' ≥ C₀. For y ≥ C₀² use the bound above); ψ_xy ≥ 0 for |x| ≤ c/log L (ψ_y = Λ^{-1}(F'(ψ)ψ_y); the kernel of Λ^{-1} on functions odd in x is non-decreasing in x for 0 < x ≤ min(x',πL/2), because the Dirichlet heat kernel of an interval is log-concave in x with its maximum between x' and the centre; and F'(ψ) = 0 for |x'| ≤ c/log L).

**(Q2) The big flow with walls** [C9: Steps 1, 2 of the proof of Theorem H in `constructor_A.md`, and Sections 7.1–7.5 (up to (7.6)) of `uses_sqg-gradient-growth-6_constructor_A.md`; the blind reader of Theorem H has another proof, part I of `blind_reconstruction_A.md`]. For Y_w of type 𝒦, large enough (here also Y_w ≥ 8D, 4Y_w ∈ 2πLℕ), let 𝒳 be the class of functions of period 2πL in x that are odd in x and odd about y = Y_w and y = −Y_w; 𝒞 = {0 < x < πL, |y| < Y_w}. ψ_g ∈ 𝒳 equals ψ(x,y) for |y| ≤ Y_w/2, ψ(x,Y_w−y) for Y_w/2 ≤ y ≤ Y_w (joined smoothly near Y_w/2), ψ_g(x,−y) = −ψ_g(x,y); Λψ_g = F(ψ_g)+O(κ^{10}) with derivatives. N_p = {|ψ_g| < p}. Let η₀ ∈ 𝒳, |η₀| ≤ b, supp η₀ ⊂ {|ψ_g| ≤ 1/8}, Θ(0) = F(ψ_g)+η₀, T_* of type 𝒦, ‖∇Θ(t)‖_∞ ≤ κ^{−2} on [0,T_*]. Let Θ = Θ_out+Θ_in, both solutions of f_t+u·∇f+κΛf = 0, Θ_out(0) = F(ψ_g), Θ_in(0) = η₀. Then for t ≤ T_*
 (1.1) |u−∇^⊥ψ_g| ≤ δ₁ on N_{9/16}; |Θ_out| ≤ κ𝒦 on N_{1/2}; |Θ_in| ≤ κb𝒦 outside N_{1/4};
 (1.2) u = V_e+∇^⊥Λ^{-1}(Θ_in+ρ_o) on N_{5/16}, V_e = ∇^⊥ψ_e, |∂^j(ψ_e−ψ_g)| ≤ 𝒦δ for every j, |ρ_o| ≤ κ𝒦, ψ_e, ρ_o ∈ 𝒳.
[In (Q2) η₀ need not have derivatives of type 𝒦; the proof uses only the size and the support of η₀.]

**Local setting (LS) for (Q3)–(Q5).** Q = {x,y > 0}, Q_R = Q∩{|z| < R}; N(v) = 1/(2π|v|), G(z,z') = N(x−x',y−y')−N(x+x',y−y')−N(x−x',y+y')+N(x+x',y+y') (kernel of Λ^{-1} for functions odd in x and in y), V = (∂_yG,−∂_xG), W[f](z) = ∫_QV(z,z')f(z')dz', U_R = W[1_{Q_R}]. The velocity u is smooth and divergence free, u₁ odd in x, u₂ odd in y. ϑ is Lipschitz, odd in x and in y, |ϑ| ≤ b everywhere [C1], −b ≤ ϑ ≤ 0 on Q_{R₀}, d := 1+ϑ/b ∈ [0,1], ‖∇ϑ‖_∞ ≤ e^{C𝓛}, and almost everywhere on Q_{R₀}
 (1.3) d_t+u·∇d ≤ −(κ/b)Λϑ.
[In the quoted theorems ϑ_t+u·∇ϑ+κΛϑ = 0, that is, equality in (1.3). Their proofs only integrate this equation against non-negative weights with support in Q_{R₀}, so ≤ is enough.]

**(Q3)** [Theorem E′, steps 2–6 of its proof]. (LS); 𝓛_E ≥ C, X = C_*𝓛_Eb/λ (C_* absolute), CX ≤ R₀ ≤ e^{𝓛_E}X; u = E+b(U_{R₀}−W[d1_{Q_{R₀}}]) with E₁ ≥ 0.9λx−τ, E₂ ≤ −0.9λy+τ, |E| ≤ 2λ|z|+τ on Q_{R₀/2}, 0 ≤ τ ≤ 0.01b; α(t) = ∫d over {x < R₀/4, R₀/8 < y < R₀/4}. There is a weight q_Z, 0 ≤ q_Z ≤ C𝓛_E, q_Z ≥ c(X/R₀)^{1/2} on Q_{R₀/8}, such that Z = ∫_Qdq_Zdz satisfies
 Z' ≤ −(c₀λ/𝓛_E)Z+C𝓛_Eλα(t)+Cκ𝓛_E²R₀+Cλe^{−𝓛_E/2}X².
Moreover ∫fu₁^−dz ≤ λe^{−𝓛_E}X³ for every f with 0 ≤ f ≤ 1 and support in {x ≥ X, |z| ≤ R₀/2}.

**(Q4)** [proof of Theorem E, with A_* replaced by A(t)+A₀, as in part (b) of the proof of Theorem E2]. There is an absolute ε₀ > 0: let (LS) hold, l > 0, Λ₀ ≥ 1, R = 32Λ₀l ≤ R₀, u = E+b(U_R−W[d1_{Q_R}]) with E₁ ≥ −τ, E₂ ≤ τ, 0 ≤ τ ≤ 0.01b, |E| ≤ E_* on Q_{R/8}; ∫_{Q_R}d ≤ ε₀l², A(t) := ∫_{Q_R∩{y>l/2}}d; 0 < A₀ ≤ l², Λ₀ ≥ 1+log(l²/A₀). There is a weight q_Y, 0 ≤ q_Y ≤ 3l, q_Y ≥ l/e on Q_l, such that Y = ∫_Qdq_Ydz satisfies
 Y' ≤ −(b/(11l))Y+C(E_*+bΛ₀)(A(t)+A₀)+Cκl²(1+log⁺(‖∇ϑ‖_∞l/b)).

**(Q5)** [Theorem E2, with the length of the interval that its proof gives]. (LS), u = E+b(U_{R₀}−W[d1_{Q_{R₀}}]) on Q_{R₀/8} with E₁ ≥ −τ, E₂ ≤ τ, 0 ≤ τ ≤ 0.01b, |E| ≤ E_*; I an interval, |I| ≥ 3R₀/b, ∫_{Q_{R₀}}d ≤ h₀R₀ for t ∈ I, h₀ ≥ (κ/b)R₀(1+log⁺(‖∇ϑ‖_∞R₀/b)), Λ₀ = 2+log(R₀/h₀), K = C(Λ₀+E_*/b)^C, h₀ ≤ R₀/K. Then there are ρ ≤ h₀K^{C log Λ₀} and an interval I' ⊂ I, |I'| ≥ 200Λ₀ρ/b, with u₁(ρ,0,t) ≥ 0.01b for t ∈ I'.

**(Q6)** [Proposition 4 of `sqg-gradient-growth-6`]. If −e·∂_eu ≤ S₀, e = ∇Θ/|∇Θ|, at all points of largest gradient for times ≤ t, then ‖∇Θ(t)‖_∞ ≤ max(‖∇Θ₀‖_∞,C‖Θ₀‖_∞S₀/κ).

## 2. The datum, the arm, and where there is no deficit
**A priori bound.** If ‖∇Θ(t)‖_∞ > κ^{−2} at some time t ≤ κ^{−ε}, then (Q6) gives a point of largest gradient at an earlier time with −e·∂_eu ≥ cκ^{−1}; this is (A). So from now on ‖∇Θ‖_∞ ≤ κ^{−2} on [0,κ^{−ε}]; then also ‖∇u‖_∞ ≤ κ^{−2−o(1)}. [C7] (With N₁ = κ^{−2}, M₂ = ‖∇²Θ‖_∞, D₂ = ∫|∇²Θ(z)−∇²Θ(z')|²|z−z'|^{−3}dz' ≥ cM₂³/N₁ at a maximum point, |∇²u(z)| ≤ C(ρ'D₂)^{1/2}+CN₁/ρ' with ρ' = N₁/M₂, and ‖∇u‖_∞ ≤ CN₁(1+log(2+M₂/N₁)), one gets M₂M₂' ≤ −cκM₂³/N₁+CN₁³M₂/κ+CN₁M₂²(1+log(2+M₂/N₁)), so M₂ ≤ κ^{−6} on [0,κ^{−ε}].)

**The arm.** For small r₀ of type 1/𝒦 put y_* = Y_w−r₀/4096, y_*' = Y_w−r₀/8192, U_a(y) = ∂_xψ_g(0,y) (≥ 1/𝒦 for r₀ ≤ y ≤ y_*'), and 𝔱(y) = ∫_{r₀}^yχ_w(y')dy'/U_a(y') for y ≥ r₀, χ_w smooth, χ_w = 1 for y ≤ y_*, = 0 for y ≥ y_*': the travel time on the axis of the arm. Then 𝔱(y_*') ≤ 𝒦°(Y_w+log(1/r₀)). Let T_* := 4(𝔱(y_*')+L) ≤ κ^{−ε}, q₁ := C₃λr₀², C₃ such that |ψ_g| ≤ q₁ for |x|, |y−Y_w| ≤ r₀. For r₀ ≤ y ≤ y_*' the part |x| ≤ πL/2 of {|ψ_g| ≤ 2q₁} lies in |x| ≤ 𝒦°r₀ (near its ends ψ_g ≈ λxy, resp. λx(Y_w−y); in between ψ_g ≥ |x|/𝒦°), and there |∂_xψ_g−U_a(y)| ≤ 𝒦°x²U_a(y), because ψ_g is odd in x, and odd in y near P, in Y_w−y near O. With (1.1)
 (2.1) |u₂/U_a(y)−1| ≤ η := 𝒦°r₀²+𝒦δ₁/r₀ for r₀ ≤ y ≤ y_*', |x| ≤ πL/2, |ψ_g| ≤ 2q₁, t ≤ T_*.
We fix r₀ so small that ηT_* ≤ 1/(10λ), 32r₀ ≤ 1, |ψ_g| ≤ 1/64 for |x|,|y| ≤ 2r₀, and such that for |y| ≤ 2r₀ the bounds (F2), (F3) of Section 3 hold. Then we fix x_w ≤ r₀ of type 1/𝒦 with |ψ_g| ≤ q₁ for 0 ≤ x ≤ x_w, r₀ ≤ y ≤ y_*, and q₀ of type 1/𝒦 with 2q₀ ≤ |ψ_g| for x_w ≤ x ≤ r₀, r₀ ≤ y ≤ y_* (and 4q₀ ≤ q₁).

**The datum.** Π(x) = (1−ϑ₀)S₁(x/x_p)+ϑ₀arsinh(x/x_p)/arsinh(πL/x_p), S₁ smooth, odd, non-decreasing, S₁ = 1 on [1,∞), S₁' > 0 near 0. On 𝒞
 (2.2) η₀ = bΠ(x)S₁((Y_w−|y|)/x_p)χ₀(ψ_g)χ₁(4x/L),
χ₀ smooth and even, χ₀(q) = 1 for |q| ≤ 1/16, = 0 for |q| ≥ 1/8; χ₁ smooth, non-increasing, χ₁(s) = 1 for s ≤ 1, = 0 for s ≥ 2; η₀ is extended to an element of 𝒳, Θ₀ := F(ψ_g)+η₀. Since F(ψ_g) = 0 where η₀ ≠ 0, |Θ₀| ≤ 1; and ‖∇Θ₀‖_∞ ≤ Cb/x_p+𝒦 ≤ κ^{−5ε}. For 0 ≤ x ≤ πL
 (2.3) 1−ϑ₀ ≤ Π ≤ 1 for x ≥ x_p; bϑ₀/(C𝓛(x_p+x)) ≤ bΠ'(x) ≤ Cb/(x_p+x); |Π^{(i)}(x)| ≤ C_i(x_p+x)^{−i}.
By (Q2) Θ = Θ_out+Θ_in. The maximum principle on 𝒞 gives 0 ≤ Θ_in ≤ b on 𝒞, and ‖∇Θ_in‖_∞ ≤ κ^{−5} for t ≤ T_* (linear equation with ‖∇u‖_∞ ≤ κ^{−2−o(1)}: smoothing on time steps κ³).

**Lemma 2.1 (clean regions).** Let ζ = b−Θ_in ∈ [0,b] on 𝒞, C₁log L ≥ sup{|u(z,t)|: z ∈ N_{9/16}, t ≤ T_*}, T_s := L/(32C₁log L) (≥ 𝓛^{5/2}). Then ζ ≤ bϑ₀+κ𝒦
 (2.4) for t ≤ T_s on {3q₀/2 ≤ |ψ_g| ≤ 1/64, 0 < x ≤ L/6} and on {|y| ≤ 1, r₀/2 ≤ x ≤ L/8, |ψ_g| ≤ 1/64};
 (2.5) for T_s ≤ t ≤ T_* on {2q₀ ≤ |ψ_g| ≤ q₁, 0 < x ≤ L/8, r₀ ≤ y ≤ y_*, 𝔱(y) ≥ (1+2η)(t−T_s)+2}.
Moreover |Θ_in| ≤ κb𝒦 for t ≤ T_s on {L/2+1 ≤ x ≤ πL, |y| ≤ Y_w/4}.
*Proof.* On 𝒞, for f ∈ 𝒳, Λf(z) = ∫_𝒞k(z,z')(f(z)−f(z'))dz'+β(z)f(z) with k > 0 and 0 ≤ β ≤ C/dist(z,∂𝒞)+𝒦. So
 (2.6) ζ_t+u·∇ζ+κ∫_𝒞k(ζ−ζ')dz' = κβ(b−ζ).
*Scheme.* Let N = ⌈8/ε⌉ and 𝒰₀ ⊃ 𝒰₁ ⊃ … ⊃ 𝒰_N be (time dependent) open sets on which dist(z,∂𝒞) ≥ 1/𝒦, and H_i ∈ [0,4], i < N, functions with derivatives ≤ 𝒦, such that H_i ≥ 1 on the part of 𝒰_i at distance ≤ 1/𝒦 from its boundary, H_i = 0 on 𝒰_{i+1}, and ∂_tH_i+u·∇H_i ≥ −𝒦δ₁ on 𝒰_i. Suppose ζ ≤ bϑ₀+κ𝒦 on 𝒰₀ at the initial time t_a. *Then ζ ≤ bϑ₀+κ𝒦 on 𝒰_N.* Indeed, if ζ ≤ bϑ₀+A_i on 𝒰_i (A₀ = b), compare ζ on 𝒰_i with Z_i = bϑ₀+κ𝒦+A_iH_i+𝒦(κb+A_iδ₁)(t−t_a). At a point of 𝒰_i where ζ−Z_i is positive and maximal over 𝒰_i, H_i < 1, so the point has distance ≥ 1/𝒦 from the complement of 𝒰_i; there −κ∫k(ζ−ζ') ≤ κ𝒦A_i+κ𝒦b (the first term from the variation of Z_i inside 𝒰_i, the second from ζ' ≤ b outside), κβ(b−ζ) ≤ κ𝒦b, and ∂_tZ_i+u·∇Z_i ≥ 𝒦(κb+A_iδ₁)−A_i𝒦δ₁. If the factor 𝒦 in Z_i is large enough, this is impossible. So ζ ≤ bϑ₀+A_{i+1} on 𝒰_{i+1} with A_{i+1} = 𝒦(κb+A_iδ₁)+κ𝒦, and A_N ≤ κ𝒦, since δ₁^N ≤ κ².
*Admissible cut-offs* (S(s) smooth, non-decreasing, 0 for s ≤ 0, 1 for s ≥ 1; all with shifts depending on i): (a) functions of |ψ_g|: |u·∇|ψ_g|| ≤ δ₁C log L on N_{9/16}. (b) S(x−x_{i+1}(t)), x_i(t) = L/4−2i−2C₁(log L)t: ∂_t+u·∇ gives S'·(2C₁log L+u₁) ≥ 0. (c) 1−S((4x/r₀)−1)S(2−|y|) (with intermediate steps): here u₁ ≤ δ₁ and sgn(y)u₂ ≥ −δ₁ for 0 < x < πL/2, |y| ≤ 2, because −∂_yψ_g ≤ 0 and sgn(y)∂_xψ_g ≥ 0. (d) S(2N[(1+2η)(t−T_s)+1+(i+1)/N−𝔱(y)]) on y ≥ r₀, |ψ_g| ≤ 2q₁, |x| ≤ πL/2: ∂_t+u·∇ gives 2NS'·(1+2η−u₂𝔱'(y)) ≥ 0 by (2.1) (𝔱' ≤ 1/U_a, and 𝔱' = 0 for y ≥ y_*'); it is 1 near y = r₀. (e) a cut-off in x, 0 for x ≤ L/7−i−1, 1 for x ≥ L/7−i−½: for y ≥ r₀, |ψ_g| ≤ 2q₁, L/8 ≤ x ≤ πL/2 one has y ≥ Y_w/2 if r₀ is small [for r₀ ≤ y ≤ Y_w/2 and these x, ψ_g ≥ r₀/𝒦° > 2q₁ = 2C₃λr₀²], and there −∂_yψ_g ≥ 0, u₁ ≥ −δ₁.
*First set of (2.4):* 𝒰_i = {a_i < |ψ_g| < a_i', 0 < x < x_i(t)} with a_i increasing from q₀ to 3q₀/2, a_i' decreasing from 1/32 to 1/64, H_i from (a), (b); x_N(t) ≥ L/6 for t ≤ T_s. At t = 0 ζ = b−η₀ ≤ bϑ₀ on 𝒰₀, since there x ≥ x_p, Y_w−|y| ≥ x_p. *Second set:* the same with (a) only from above, (b), and (c). *(2.5):* initial time T_s, 𝒰_i from (a) between 3q₀/2 and 2q₁, (d), (e); at t = T_s use (2.4). *Last claim:* the same scheme for |Θ_in| on 𝒰_i ⊂ N_{5/16}∩{x > L/2+i/N, |y| < y_i(t)}, y_i(t) = Y_w/2−2i−2C₁(log L)t ≥ Y_w/4, with the levels of |ψ_g| between 1/4 and 5/16 (outside N_{1/4} use (1.1)). The cut-offs are functions of x (decreasing; for |y| ≤ Y_w/2 one has −∂_yψ_g ≤ 0, u₁ ≤ δ₁) and S(|y|−y_{i+1}(t)); Θ_in(0) = 0 there, no term κβb occurs, and the values |Θ_in| ≤ b outside give κb𝒦. □

**The truncated deficit.** Let d₀ = ζ/b = 1−Θ_in/b on 𝒞 and
 (2.7) d := (d₀−c₁)₊/(1−c₁), c₁ = 4ϑ₀ = 4𝓛^{−6}.
Then 0 ≤ d ≤ 1, 0 ≤ d₀−d ≤ c₁, d = 1 where Θ_in = 0, and d = 0 where ζ ≤ bϑ₀+κ𝒦, in particular on the sets in (2.4), (2.5). Moreover
 (2.8) d_t+u·∇d ≤ −κ∫_𝒞k(d−d')dz'+κβ(1−d) almost everywhere on 𝒞.
[For d₀ this holds with equality, by (2.6). d = φ(d₀) with φ convex, non-decreasing: φ'(d₀)(d₀−d₀') ≥ φ(d₀)−φ(d₀'), and φ'(d₀)(1−d₀) = 1_{d₀>c₁}(1−d₀)/(1−c₁) = 1_{d₀>c₁}(1−d).]
Let ϑ^♯ ∈ 𝒳 be the function that is equal to b(1−d) on 𝒞 (Lipschitz, because d = 1 on ∂𝒞); then the right side of (2.8) is (κ/b)Λϑ^♯, and ‖∇ϑ^♯‖_∞ ≤ 2κ^{−5}. So for every set 𝓡 ⊂ 𝒞 whose boundary has the length ≤ 𝒦
 (2.9) κ|∫_𝓡b^{−1}Λϑ^♯dz| ≤ κ𝒦
[|∫1_𝓡Λf| ≤ ½∫|v|^{−3}(2π)^{−1}min(2sup|f|,‖∇f‖_∞|v|)·min(C|∂𝓡||v|,2|𝓡|)dv ≤ C sup|f|(|∂𝓡|log(κ^{−C})+|𝓡|)].

## 3. The flow of V_e near P
In this section and in Sections 4–6 only |y| ≤ Y_w/3 matters, where ψ_g = ψ. Let u_s = ∇^⊥ψ, U₀(y,t) = ∂_xψ_e(0,y,t) (velocity of V_e on the axis x = 0), A₀ = ∂_yU₀ = ∂_x∂_yψ_e(0,y,t). Facts, for |y| ≤ Y_w/3:
(F1) ∂_x∂_yψ_e ≥ −𝒦δ for |x| ≤ c/log L (see (Q1)); so ∂_xV_{e,1} = −∂_x∂_yψ_e ≤ 𝒦δ there.
(F2) A₀ ≥ λ/2 for |y| ≤ 2r₀, and A₀(0,t) = λ+O(𝒦δ).
(F3) |u_s| ≥ 1/𝒦 on N_{1/2}∩{|x| ≤ πL/2} outside the box {|x|,|y| < r₀} [for |y| ≥ C₀ points of N_{1/2} have |x| ≤ C₀; use the lower bounds for ψ_y and ψ_x in (Q1)].
Let h(y,t) be the solution of h_t+U₀h_y = −A₀h, h(y,0) = x_p, and H(z,t) = h(y,t)+min(|x|,1), h₀(t) = h(0,t). By (F2) and Lemma 3.1 (i), h₀(t) = x_pe^{−λt}(1+o(1)) for t ≤ C𝓛. Let t₁ be the first time [C3] with h₀(t₁) = κ^{1−ε}; so
 (3.1) λt₁ = (1−6ε)𝓛+o(1), t₁ ≤ C𝓛 ≤ T_s.
Let r₁ ≤ r₀⁵ be a further length of type 1/𝒦, fixed at the end of Section 6 (all statements hold with every smaller r₁).

**Lemma 3.1.** Let z ∈ N_{3/8}, |x| ≤ L, |y| ≤ Y_w/4, 0 ≤ τ ≤ t ≤ t₁, Φ_{τ,t}(z) = (X,Y) the flow of V_e backwards from time t to time τ, H_τ = H(Φ_{τ,t}(z),τ), H = H(z,t). Then |Y| ≤ |y|+𝒦δ, |X| ≤ πL/2, and
(i) |∂_y^jh| ≤ 𝒦h, 𝒦^{−1}κ^{1−ε} ≤ h ≤ 2x_p, h(y,t) ∈ [½,2]h₀(t) for |y| ≤ r₀ (the bounds for h hold for |y| ≤ Y_w/3, with the same proof, because backward characteristics on the axis move towards 0 [C5]), H_τ ≥ H/𝒦;
(ii) |∂_x^i∂_y^jX| ≤ 𝒦H_τH^{−i}, |∂_x^i∂_y^jY| ≤ 𝒦H^{−i} for i+j ≥ 1;
(iii) for |x| ≤ 10r₁ the point Φ_{0,t}(z) lies in N_{1/16}∩{|x| ≤ L/8}, and ∂_xX(0) ≥ (x_p+|X(0)|)/(𝒦H), where X(0) = X at τ = 0;
(iv) if 4h₀(t) ≤ x ≤ r₀ and |y| ≤ r₀, then X(0) ≥ x_p.
*Proof.* Let ' = d/ds, s = t−τ. Write ∂_yψ_e = xA(x,y,t) (A even in x), ∂_xψ_e = U(x,y,t) (even in x). Backwards in time X' = XA, Y' = −U. In |x| ≤ πL/2 we have xψ_y ≥ 0, yψ_x ≥ 0; so |X| increases and |Y| decreases in s, up to 𝒦δ. As speeds are ≤ C log L, |X| ≤ L+C𝓛log L < πL/2. ψ changes by at most 𝒦δ along the trajectory.
(i) g = h_y/h satisfies g_t+U₀g_y = −∂_yA₀−A₀g, A₀ ≥ −𝒦δ, hence |g| ≤ 𝒦t₁; higher derivatives by induction. Let Y₀(τ) be the backward characteristic on the axis; log h(y,t) = log x_p−∫₀^tA₀(Y₀,τ)dτ ≤ log x_p+𝒦δ. The part of the trajectory outside |y| < r₀ takes a time ≤ 𝒦, and ∫A₀dτ over it is the logarithm of the quotient of two values of ψ_x(0,·), up to 𝒦δ, so it is ≤ log 𝒦; inside, |∫(A₀(Y₀,τ)−A₀(0,τ))dτ| ≤ 𝒦°∫|Y₀|dτ ≤ 𝒦°r₀+𝒦δ, since |Y₀| decreases exponentially in s. So h(y,t) ≥ h₀(t)/𝒦, and h(y,t) ∈ [½,2]h₀(t) for |y| ≤ r₀ (r₀ small). Along a trajectory with |X| ≤ r₀
 (3.2) (log h(Y,τ))' = A₀+O(𝒦°X²), (log|X|)' = A₀+O(𝒦°X²)
[h' = −h_t−Uh_y = A₀h+(U₀−U)h_y; U−U₀ = O(X²), A−A₀ = O(X²), evenness]. Moreover, as long as |X| ≤ r₀, ∫X²ds ≤ 𝒦°r₀²log(1/r₀) and ∫|X|ds ≤ 𝒦°r₀log(1/r₀): in the box |X| grows exponentially in s, and the time spent in the arm |y| ≥ r₀ is ≤ 𝒦°log(1/r₀). So with A₀ ≥ −𝒦δ both quantities in (3.2) are non-decreasing in s up to a factor 2, and H_τ ≥ H/4 as long as |X| ≤ r₀; afterwards H_τ ≥ r₀/2.
(ii) *First derivatives, |X| ≤ r₀.* For one of the fields H∂_x, ∂_y at z (H = H(z,t) is a constant here) let p be the derivative of X divided by H_τ, q the derivative of Y. By (3.2) (log H_τ)' = A₀+O(𝒦°X²), so
 (3.3) p' = O(𝒦°X²)p+O(𝒦°)q, q' = −(∂_yU)q+O(𝒦°|X|H_τ)p, ∂_yU ≥ −𝒦δ.
[A−A₀, XA_x = O(X²); |X∂_yA| ≤ 𝒦°H_τ; ∂_xU = O(|X|).] By the bounds for ∫X²ds and ∫|X|ds, and since the total time is ≤ C𝓛, |p|,|q| ≤ 𝒦 for small r₀. For the field H∂_x (p = 1, q = 0 at s = 0) one gets |q| ≤ 𝒦°r₀log(1/r₀)H_τ and p ∈ [½,2] (H_τ is non-decreasing in s up to a factor 4).
*First derivatives, |X| ≥ r₀.* Since |X| increases in s up to 𝒦δ, the trajectory first has |X| ≤ r₀ and, after some s₁, |X| ≥ r₀/2; then it stays in N_{1/2}∩{|x| ≤ πL/2} outside the box {|x|,|y| < r₀/2}. Let Φ^σ be the flow of u_s over a time σ (|σ| ≤ C𝓛) along such a piece, from z₁ to z₂. DΦ^σu_s(z₁) = u_s(z₂); ∇ψ(z₂)·DΦ^σv = ∇ψ(z₁)·v; so in the frames (u_s,∇ψ/|∇ψ|²), |∇ψ| = |u_s|,
 (3.4) DΦ^σ(αu_s+β∇ψ/|∇ψ|²)(z₁) = ((α+aβ)u_s+β∇ψ/|∇ψ|²)(z₂), |a| ≤ 2∫|∇u_s||u_s|^{−2}dσ
[a' is the shear, |a'| ≤ 2|∇u_s||u_s|^{−2}]. By (F3) |DΦ^σ| ≤ 𝒦, and by Duhamel's formula the flow of V_e = u_s+O(𝒦δ) differs from it by 𝒦δ in C¹. So derivatives of (X,Y) at time τ are ≤ 𝒦 times those at the time t−s₁, and H_τ ≥ r₀/2: this gives (ii) for i+j = 1.
*Higher derivatives.* Let Z^α be a product of k ≥ 2 fields from {H∂_x,∂_y}. As long as |X| ≤ r₀, the pair (Z^αX/H_τ, Z^αY) solves (3.3) with additional terms: sums of products of a derivative ∂_X^a∂_Y^c of XA or of U, a+c ≥ 2, with a factors Z^βX = O(𝒦H_τ) and c factors Z^γY = O(𝒦) of lower order. As |∂_Y^c(XA)| ≤ 𝒦|X| ≤ 𝒦H_τ, these terms are O(𝒦) in both equations. The propagator of (3.3) is bounded by 𝒦 and the time by C𝓛; induction gives the claim. For |X| ≥ r₀ the same argument works with the propagator bounded above.
(iii) Let |x| ≤ 10r₁. |ψ(z)| ≤ 𝒦°r₁, so |ψ| ≤ 𝒦°r₁+𝒦δ < 1/16 on the trajectory, and |X| ≤ 10r₁+C𝓛log L ≤ L/8. *Case 1:* |X| ≤ r₀ up to τ = 0. Then ∂_xX(0) = pH₀/H ≥ H₀/(2H), H₀ = H_{τ=0} = x_p+|X(0)|. *Case 2:* |X| = r₀ at a point z₁ = (r₀,Y₁) (say x > 0). There v = ∂_x(X,Y) satisfies v₁ = pH_τ/H ≥ r₀/(2H), |v₂| ≤ 𝒦°r₀log(1/r₀)v₁, and |Y₁| ≤ 𝒦°(r₁+𝒦δ)/r₀, because ψ_y ≥ X/𝒦° near the x-axis. Write v = αu_s+β∇ψ/|∇ψ|² at z₁. Then β = ∇ψ·v, so |β| ≤ 𝒦°v₁(|Y₁|+r₀²log(1/r₀)), and −α = (ψ_yv₁−ψ_xv₂)/|∇ψ|² ≥ v₁/(2λr₀), because ψ_y(z₁) = λr₀(1+O(𝒦°r₀)), |ψ_x(z₁)| ≤ 𝒦°|Y₁| and |Y₁| ≤ r₀² (r₁ ≤ r₀⁵). Let z₀ = Φ_{0,t}(z) = (X(0),Y(0)). In (3.4) |a| ≤ 𝒦°r₀^{−2}: for |X| ≤ 1 we have |u_s| ≥ |X|/𝒦° and |X|' ≥ |X|/𝒦°−𝒦δ, for |X| ≥ 1 |u_s| ≥ 1/𝒦° and the time is ≤ C𝓛. So the first component of the image of v under the steady flow is
 ψ_y(z₀)(−α−aβ)+βψ_x(z₀)/|∇ψ(z₀)|² ≥ ψ_y(z₀)v₁[1/(2λr₀)−𝒦°log(1/r₀)]−𝒦°v₁r₀²log(1/r₀)|ψ_x(z₀)||∇ψ(z₀)|^{−2}.
Here |∇ψ(z₀)| ≥ ψ_y(z₀) ≥ r₀/𝒦° and |ψ_x(z₀)| ≤ 𝒦°|Y(0)| ≤ 𝒦°(r₁+𝒦δ)/r₀. So for small r₀, then small r₁ (r₁ ≤ r₀⁵) and small κ it is ≥ v₁/𝒦° ≥ r₀/(𝒦°H). Replacing u_s by V_e costs 𝒦δ|v|. As x_p+|X(0)| ≤ L, this gives (iii).
(iv) As long as |X| ≤ r₀, (3.2) shows that |X|/h(Y,τ) changes at most by the factor ½ or 2, and x/h(y,t) ≥ 4h₀(t)/(2h₀(t)) = 2. So X(0) ≥ h(·,0) = x_p if |X| ≤ r₀ up to τ = 0; otherwise X(0) ≥ r₀/2 ≥ x_p. □

## 4. The approximate front
For smooth f, odd in x, with support in {|x| ≤ L, |y| ≤ Y_w/4} (extended to an element of 𝒳) let |f|_{k,t} = max_{i+j≤k}sup_zH(z,t)^i|∂_x^i∂_y^jf(z)|. By oddness all convolution kernels below decay like e^{−cr/L} for r ≥ L, so the images of the support under the symmetries in y contribute less than every power of κ.

**Lemma 4.1.** Let v = ∇^⊥Λ^{-1}f, i+j ≤ k, t ≤ t₁, |y| ≤ Y_w/3. Then
(a) H^{1+i}|∂_x^i∂_y^jΛf| ≤ 𝒦|f|_{k+2,t};
(b) H^i|∂_x^i∂_y^jv₂| ≤ 𝒦|f|_{k+1,t}; |∂_y^jv₁| ≤ 𝒦min(|x|,1)|f|_{k+2,t}; H^i|∂_x^i∂_y^jv₁| ≤ 𝒦H|f|_{k+2,t} for i ≥ 1.
*Proof.* ∂_y commutes with the operators, so let j = 0. The kernels are O(r^{−2−m}) (m = 1 for Λ, m = 0 for ∇Λ^{-1}), their derivatives of order i are O(r^{−2−m−i}). Fix z, H = H(z,t). By Lemma 3.1 (i) h(y',t) ∈ [½,2]h(y,t) for |y'−y| ≤ 1/𝒦. *Part |y'−y| > 1/𝒦:* ≤ 𝒦sup|f|. *Part |y'−y| ≤ 1/𝒦, |x'−x| > H/2:* put the x-derivatives on the kernel; the integral of r^{−2−m−i} is ≤ CH^{−m−i} if m+i ≥ 1, ≤ C𝓛 if m = i = 0. *Part |y'−y| ≤ 1/𝒦, |x'−x| ≤ H/2* (smooth cut-off): put them on f. There H(z',t) ≥ H/8, and f varies in x' on the scale H, in y' on the scale 1; Taylor's formula for r < H and the bound O(r^{−2−m}) for r > H (integral ≤ CH·H^{−1−m}, resp. C𝓛) give C𝓛H^{−m−i}|f|_{i+2}. For v₁: v₁ = 0 for x = 0, and ∂_xv₁ = −∂_xΛ^{-1}∂_yf is covered by the bound for v₂, applied to ∂_yf. □

**Construction.** Let χ_t(z) be the product of a smooth function of ψ_g (1 on N_{1/4}, 0 outside N_{5/16}), a smooth even function of x (1 for |x| ≤ 5L/8, 0 for |x| ≥ 3L/4) and a smooth function of y (1 for |y| ≤ D+1, 0 for |y| ≥ D+2); χ_D(y) = 1 for |y| ≤ D+1, 0 for |y| ≥ D+2. Put B^{(0)}(z,t) = (η₀χ_D)(Φ_{0,t}(z)) and for j ≥ 0
 (4.1) ∂_tB^{(j+1)}+V_e·∇B^{(j+1)} = −χ_t[κΛB^{(j)}+Σ_{i+l=j}(∇^⊥Λ^{-1}B^{(i)})·∇B^{(l)}], B^{(j+1)}(0) = 0.
Let B = Σ_{j=0}^mB^{(j)}, m = ⌈12/ε⌉, u_B = ∇^⊥Λ^{-1}B. (All B^{(j)} have support in N_{11/32}∩{|x| ≤ L, |y| ≤ D+L}, since the sources have support in N_{5/16}∩{|x| ≤ 3L/4, |y| ≤ D+2}, ψ changes by ≤ 𝒦δ along trajectories, and speeds are ≤ C log L; and D+L ≤ Y_w/4.)

**Lemma 4.2.** For 0 ≤ t ≤ t₁:
(a) |B^{(j)}|_{k,t} ≤ 𝒦_kb(κ^ε𝒦_k)^j for all k; so |B|_{k,t} ≤ 𝒦b.
(b) Let R := B_t+(V_e+u_B)·∇B+κΛB. For |y| ≤ D: |R| ≤ κ^{10} on N_{1/4}∩{|x| ≤ 1}, |R| ≤ κb𝒦 everywhere.
(c) For |y| ≤ D, outside N_{1/4}∩{|x| ≤ L/2+1}: |B|+|∇B| ≤ κb𝒦.
(d) For |x| ≤ 10r₁, |y| ≤ D: b/(𝒦(h+|x|)) ≤ B_x ≤ 𝒦b/(h+|x|) and |B_y| ≤ 𝒦|x|B_x; the same for B^{(0)}; here the factors 𝒦 do not depend on r₁.
(e) For 4h₀(t) ≤ x ≤ r₀, |y| ≤ r₀, |ψ_g| ≤ 1/32: B ≥ b(1−ϑ₀)−𝒦bκ^ε.
*Proof.* (a) *j = 0.* By (2.3) and since χ₀(ψ_g), χ₁, χ_D have derivatives ≤ 𝒦, |∂_x^i∂_y^j(η₀χ_D)| ≤ 𝒦b(x_p+min(|x|,1))^{−i} = 𝒦bH(z,0)^{−i} for |y| ≤ D+2. In the chain rule each term is a derivative ∂_X^a∂_Y^c of η₀χ_D at (X(0),Y(0)), ≤ 𝒦bH₀^{−a}, times a derivatives of X(0) and c derivatives of Y(0) with together i derivatives in x, ≤ 𝒦H₀^aH^{−i} by Lemma 3.1 (ii). *Induction.* If a source g satisfies H^i|∂_x^i∂_y^jg| ≤ M_gH^{−μ}, μ ∈ {0,1}, at each time, then in the same way, with H_τ ≥ H/𝒦, the solution ∫₀^tg(Φ_{τ,t}(z),τ)dτ satisfies these bounds with 𝒦M_gt₁. By Lemma 4.1 (a) κΛB^{(j)} is such a source with μ = 1, M_g = κ𝒦|B^{(j)}|_{k+2}, and κ/H ≤ 𝒦κ^ε. By Lemma 4.1 (b) v·∇B^{(l)} = v₁∂_xB^{(l)}+v₂∂_yB^{(l)}, v = ∇^⊥Λ^{-1}B^{(i)}, is one with μ = 0, M_g = 𝒦|B^{(i)}|_{k+2}|B^{(l)}|_{k+1}: a factor b = κ^ε is gained. Only finitely many derivatives are used, since j ≤ m.
(b), (c) Summing (4.1), for |y| ≤ D+1
 R = χ_t[κΛB^{(m)}+Σ_{i+l≥m; i,l≤m}(∇^⊥Λ^{-1}B^{(i)})·∇B^{(l)}]+(1−χ_t)[κΛB+u_B·∇B].
The first part is ≤ 𝒦κ^{ε(m+1)}κ^{−1} ≤ κ^{10}. B^{(0)} vanishes outside N_{3/16}∩{|x| ≤ L/2+½} (support of η₀ in N_{1/8}∩{|x| ≤ L/2}; |X| increases in s up to 𝒦δ). Outside this set H ≥ 1/𝒦, and there the source of B^{(1)} is −κχ_tΛB^{(0)} = O(κb𝒦) with all derivatives (distance ≥ 1/𝒦 from the support of B^{(0)}, after an intermediate set). Points outside N_{1/4}∩{|x| ≤ L/2+1} at time t were outside a slightly larger neighbourhood of N_{3/16}∩{|x| ≤ L/2+½} before. By induction with nested sets, one for each j ≤ m, the B^{(j)}, j ≥ 1, are O(κb𝒦) with derivatives outside N_{1/4}∩{|x| ≤ L/2+1}. This is (c); and as 1−χ_t = 0 on N_{1/4}∩{|x| ≤ 5L/8, |y| ≤ D+1}, the second part of R is O(κb𝒦) and vanishes on N_{1/4}∩{|x| ≤ 1}.
(d) By Lemma 3.1 (iii) B^{(0)} = bΠ(X(0)) near such points, so B^{(0)}_x = bΠ'(X(0))∂_xX(0) ≥ [bϑ₀/(C𝓛(x_p+|X(0)|))]·[(x_p+|X(0)|)/(𝒦H)] ≥ b/(𝒦H); the other terms are ≤ 𝒦bκ^ε/H by (a). The upper bound is (a). B_y is odd in x, |∂_xB_y| ≤ 𝒦b/H and |B_y| ≤ 𝒦b: so |B_y| ≤ 𝒦b|x|/h ≤ 2𝒦b|x|/(h+|x|) if |x| ≤ h, and |B_y| ≤ 𝒦b ≤ 2𝒦b|x|/(h+|x|) if |x| > h.
(e) By Lemma 3.1 (iv) X(0) ≥ x_p, and X(0) ≤ L/8, |ψ_g(Φ_{0,t}(z))| ≤ 1/16; so B^{(0)} = bΠ(X(0)) ≥ b(1−ϑ₀). Use (a). □

## 5. The density p
**Lemma 5.1 (range).** If r₁ is small enough, then |Θ_in(z,t)| < B(4r₁,y,t) for |x| ≤ 3r₁, |y| ≤ D−1, t ≤ t₁.
*Proof.* Let m(x) be smooth, even, convex, m = 3.5r₁ for |x| ≤ 3r₁, m = |x| for |x| ≥ 4r₁ (so m ≥ |x|, m−xm' ≥ 0), S as in Section 2, and
 Z(z,t) = B^{(0)}(m(x),y,t)+bE(t)+2bS(|y|−D+1), E(t) = κ𝒦+𝒦(r₁²+δ₁/r₁)t.
Z ≥ 0 and Z is even in x. [C6] On the torus B^{(0)}(m(x),y,t) is continued by 0 for |y| ≥ D+L, and in S(|y|−D+1) |y| is the distance to 4Y_wℤ. *Where Z ≥ Θ_in is clear:* for x ≤ 0 near P (there Θ_in ≤ 0; −πL ≤ x ≤ 0); outside N_{1/4} by (1.1); for x ≥ L/2+1 by Lemma 2.1; for |y| ≥ D (Θ_in ≤ b). At t = 0 Z ≥ bΠ(m(x)) ≥ bΠ(x) ≥ η₀ for |x| ≤ 4r₁ (χ₀(ψ_g(m,y)) = 1 there for small r₁, |y| ≤ D), and Z ≥ η₀ for |x| ≥ 4r₁. *In the remaining set* 𝒩 = N_{1/4}∩{0 < x < L/2+1, |y| < D}: since B^{(0)}_t = −V_e·∇B^{(0)},
 Z_t+u·∇Z = bE'+[m'u₁(z)−V_{e,1}(m,y)]B^{(0)}_x(m,y)+[u₂(z)−V_{e,2}(m,y)]B^{(0)}_y(m,y)+2bS'·sgn(y)u₂.
For x ≥ 4r₁ the brackets are u−V_e, ≤ 2δ₁ in modulus; for x < 4r₁, V_{e,1} = −xA gives
 −V_{e,1}(m)+m'V_{e,1}(x) = (m−xm')A(m)+xm'(A(m)−A(x)) ≥ −𝒦δ−𝒦r₁³ (A ≥ −𝒦δ by (F1), A even in x),
|V_{e,2}(x)−V_{e,2}(m)| ≤ 𝒦r₁². With 0 ≤ B^{(0)}_x(m,y) ≤ 𝒦b/r₁ for m ≤ 10r₁, |B^{(0)}_x(m,y)| ≤ 𝒦b/r₁ otherwise, |B^{(0)}_y| ≤ 𝒦b, sgn(y)u₂ ≥ −δ₁ (|y| ≥ D−1, x < πL/2) and κ|ΛZ| ≤ κ𝒦b/r₁² we get Z_t+u·∇Z+κΛZ > 0 on 𝒩 if the factor 𝒦 in E is large. By the maximum principle Θ_in ≤ Z. For |x| ≤ 3r₁, |y| ≤ D−1 this is Θ_in ≤ B^{(0)}(3.5r₁,y,t)+bE(t). By Lemma 4.2 (d) B^{(0)}(4r₁,y)−B^{(0)}(3.5r₁,y) ≥ br₁/𝒦_a with a factor 𝒦_a that does not depend on r₁, and |B−B^{(0)}| ≤ 𝒦bκ^ε. As E ≤ 𝒦_a'r₁²+𝒦δ₁/r₁+κ𝒦, where 𝒦_a' does not depend on r₁ either, the claim follows for small r₁. The lower bound follows by oddness. □

Let 𝒟 = {|x| < 3r₁, |y| < D−1}. For z ∈ 𝒟 let Z(z,t) ∈ (−4r₁,4r₁) be the number with B(Z,y,t) = Θ_in(z,t) (Lemma 5.1, 4.2 (d)), and
 w = Θ_in−B (on the whole torus), p(z,t) = ∫_x^Z(s−x)B_x(s,y,t)ds ≥ 0 in 𝒟, p = 0 outside 𝒟.

**Lemma 5.2.** In 𝒟, with H = H(z,t): w² ≤ 𝒦bp/H; (b/𝒦)(Z−x)² ≤ p; |∫_x^ZB_y(s,y)ds| ≤ 𝒦(H|w|+p); p ≤ (𝒦/b)w².
*Proof.* Let x ≥ 0. By Lemma 4.2 (d) b/(𝒦(h+|s|)) ≤ B_x(s,y) ≤ 𝒦b/(h+|s|) for |s| ≤ 10r₁; w = ∫_x^ZB_xds, so p ≥ w²/(2sup B_x) with the supremum over the segment. *First claim:* if Z ≥ x/2, the supremum is ≤ 𝒦b/H. If Z < x/2, then |w| = ∫_Z^xB_x ≤ 𝒦∫_Z^{3x/4}B_x, because ∫_{3x/4}^xB_x ≤ 𝒦∫_{x/2}^{3x/4}B_x; so p ≥ x|w|/𝒦; also p ≥ hw²/(𝒦b) and |w| ≤ 𝒦b; together (h+x)w² ≤ 𝒦bp. *Second:* B_x ≥ b/𝒦. *Third:* |B_y| ≤ 𝒦|s|B_x, so the integral is ≤ 𝒦max(x,|Z|)|w|, which is enough if |Z| ≤ 2H. If |Z| > 2H, then |∫_{3Z/4}^ZB_x| ≥ b/𝒦 ≥ |w|/𝒦 and |s−x| ≥ |Z|/4 there, so p ≥ |Z||w|/𝒦. *Fourth:* p ≤ |Z−x||w|, |Z−x| ≤ 𝒦|w|/b. □

**Near and far part of Λ.** Let K > 0 be the kernel of Λ on (ℝ/2πLℤ)×ℝ, Λf(z) = ∫K(z−z')(f(z)−f(z'))dz' (functions in 𝒳 are regarded as functions on this cylinder). Let K = K^n+K^f, K^n = K·1_{|y−y'| ≤ L𝓛²/4}, and Λ^nf = ∫K^n(f−f')dz'. *If g(z') is odd in x', or is a translate in x' of such a function, then |∫K^f(z−z')g(z')dz'| ≤ e^{−c𝓛²}sup|g|,* because ∫g dx' = 0 over a period and K(x,y) differs from its mean in x by at most Ce^{−|y|/L} for |y| ≥ L. (For even functions there is no such decay; this is why K is split.)

**Lemma 5.3.** Let u_c := V_e+u_B and u−u_c = 𝐡 = (𝐡₁,𝐡₂) on N_{5/16}; so 𝐡 = ∇^⊥Λ^{-1}(w+ρ_o) and |𝐡| ≤ 3δ₁ there. For |x| ≤ 2r₁, |y| ≤ D−L𝓛²/2, t ≤ t₁
 (5.1) p_t+u·∇p+κΛ^np ≤ (𝒦(δ+b)+𝒦_br₁²)p−𝐡₁w−𝐡₂∫_x^ZB_yds+κ|Z−x||∫_{𝒟^c}K^n(z−z')w(z')dz'|+κ^9,
where 𝒦_b does not depend on r₁.
*Proof.* As p = (Z−x)Θ_in−∫_x^ZB ds and B(Z,y,t) = Θ_in: ∂p/∂Θ_in = Z−x, p_x = −w, p_y = −∫_x^ZB_yds, p_t = −∫_x^ZB_tds (at fixed Θ_in). With Θ_{in,t}+u·∇Θ_in = −κΛΘ_in and B_t = −u_c·∇B−κΛB+R
 p_t+u·∇p = −κ[(Z−x)ΛΘ_in−∫_x^ZΛB(s,y)ds]+∫_x^Z[u_{c,1}(s,y)−u_{c,1}(x,y)]B_xds+∫_x^Z[u_{c,2}(s,y)−u_{c,2}(x,y)]B_yds−𝐡₁w−𝐡₂∫_x^ZB_yds−∫_x^ZR ds.
*Strain.* ∂_xu_{c,1} ≤ 𝒦(δ+b) for |x| ≤ 10r₁ by (F1) and Lemma 4.1 (b); so the second term is ≤ 𝒦(δ+b)p. *Shear.* |V_{e,2}(s)−V_{e,2}(x)| ≤ 𝒦r₁|s−x|, |B_y| ≤ 𝒦r₁B_x: this part is ≤ 𝒦_br₁²p. For u_B: |∂_xu_{B,2}| ≤ 𝒦b/(h+|x|) and |s||∫_x^sds'/(h+|s'|)| ≤ C𝓛|s−x| [if |s−x| ≤ |s|/2, then |s'| ≥ |s|/2 on the segment], |B_y| ≤ 𝒦|s|B_x: ≤ 𝒦bp. *R:* ≤ κ^{10}|Z−x|.
*Viscosity, near part.* For z' put Θ^♭ = Θ_in, Z^♭ = Z on 𝒟, Θ^♭(z') = B(z'), Z^♭(z') = x' outside 𝒟; σ = x'−x. Then
 (5.2) (Z−x)(Θ_in(z)−Θ^♭(z'))−∫_x^Z[B(s,y)−B(s+σ,y')]ds−(p(z)−p(z')) = ∫_{Z^♭(z')}^{Z+σ}[B(s,y')−B(Z^♭(z'),y')]ds.
[Insert p(z') = (Z^♭−x')Θ^♭(z')−∫_{x'}^{Z^♭}B(s,y')ds.] If |y−y'| ≤ L𝓛²/4 and z' ∈ 𝒟 or |σ| ≤ r₁/2, the segment lies in |s| ≤ 10r₁, |y'| ≤ D, where B increases in x, so the right side is ≥ 0. If z' ∉ 𝒟 and |σ| > r₁/2, its modulus is ≤ 𝒦b(Z−x)²/r₁ ≤ 𝒦p/r₁ [now Z^♭ = x', |x'| ≥ 3r₁; for |Z−x| ≤ r₁ |B_x| ≤ 𝒦b/r₁ on the segment, for |Z−x| > r₁ use |B| ≤ 𝒦b; Lemma 5.2], and ∫_{|σ|>r₁/2}K ≤ C/r₁. Multiplying by K^n and integrating, −κ[(Z−x)Λ^nΘ^♭−∫_x^ZΛ^nB ds] ≤ −κΛ^np+κ𝒦p/r₁², and κ𝒦/r₁² ≤ δ. Finally Λ^nΘ_in−Λ^nΘ^♭ = −∫_{𝒟^c}K^nw.
*Viscosity, far part:* −κ∫K^f[(Z−x)(Θ_in(z)−Θ_in(z'))−∫_x^Z(B(s,y)−B(s+σ,y'))ds]dz' = −κp(z)∫K^f+κ∫K^f[(Z−x)Θ_in(z')−∫_x^ZB(s+σ,y')ds]dz' ≤ 0+e^{−c𝓛²}. □

## 6. The energy estimate near P
Let g_1(x) be smooth, even, non-increasing in |x|, g_1 = 1 for |x| ≤ r₁, = 0 for |x| ≥ 2r₁. Let ϖ = 𝒦_c/b with 𝒦_c such that p ≤ ½ϖw² in 𝒟 (Lemma 5.2). For j = 0,…,n let g^{(j)}(y) be smooth, even, non-increasing in |y|, g^{(j)} = 1 for |y| ≤ (j+1)L𝓛², = 0 for |y| ≥ (j+1)L𝓛²+L𝓛²/2, |g^{(j)′}| ≤ 1. So D−L𝓛²/2 bounds all supports, and g^{(j+1)} = 1 at distance ≤ L𝓛²/2 from the support of g^{(j)}. Put
 𝓔_j(t) = ∫g^{(j)}[g_1p+(1−g_1)ϖw²]dz, 𝒲_j(f)² = ∫g^{(j)}min(H,1)f²dz (integrals over |x| ≤ πL).
By Lemma 5.2
 (6.1) 𝒲_j(w)² ≤ 𝒦b𝓔_j, ∫_{|x|≥r₁}g^{(j)}w² ≤ 𝒦b𝓔_j, ∫_𝒟g^{(j)}p ≤ 𝒦𝓔_j, ϖ∫g^{(j)}w² ≤ 𝒦𝓔_j/min h.

**Lemma 6.1.** Let f be odd in x, |f| ≤ M₀, v = ∇^⊥Λ^{-1}f, and let 𝓨 be the set of pairs (z,z') with 0 < x,x' < πL, z or z' in supp g^{(j)}, |y−y'| ≤ L𝓛²/4. Then with r = |z−z'|
(i) ∬_𝓨|f||f'|r^{−1}min(1,xx'/r²)dzdz' ≤ 𝒦𝒲_{j+1}(f)²;
(ii) ∫g^{(j)}min(H,1)|v|² ≤ 𝒦𝒲_{j+1}(f)²+e^{−c𝓛²}M₀², and the same for ∫_{|x|≥r₁}g^{(j)}|v|²;
(iii) ∫g^{(j)}min(H,1)^{−1}|v|² ≤ 𝒦M₀².
*Proof.* (i) Schur's test with x^{−1/2}: ∫r^{−1}min(1,xx'/r²)(x/x')^{1/2}dz' ≤ Cx over the half plane, and x ≤ CLmin(H,1). (ii) For functions odd in x the kernel of v on 0 < x,x' < πL is ≤ Cr^{−2}min(1,x'/r)e^{−cr/L} in modulus. The part |y−y'| > L𝓛²/4 gives e^{−c𝓛²}M₀. As ∫min(H,1)^{−1}dx ≤ 𝒦, the L¹ norm of f on unit strips in y is ≤ 𝒦 times its weighted L² norm; this bounds the part 1/𝒦 < |y−y'| ≤ L𝓛²/4, where the kernel is ≤ 𝒦, and for |x| ≥ r₁ also the part |x'| < r₁/2. For |y−y'| ≤ 1/𝒦 the values of h(·,t) are comparable. *Part H/4 < H' < 4H:* decompose f = Σf_k, f_k = f·1{2^{−k−1} < H ≤ 2^{−k}}; ∇Λ^{-1} is bounded on L²; on each layer finitely many f_k count; multiply by 2^{−k} and sum. *Part H' ≥ 4H or H' ≤ H/4:* there |x−x'| ≥ c max(H,H'); integrating in y' one gets the kernels C|x−x'|^{−1}, resp. Cx'|x−x'|^{−2}, and the one-dimensional kernels (H/H')^{1/2}/x' (x' > x) and (H/H')^{1/2}x'/x² (x' < x) satisfy Schur's test with constants that do not depend on h. (iii) ‖v‖_{L^{2q}} ≤ CqM₀𝒦 on unit cells; take q = 𝓛, Hölder's inequality, and ∫(h+|x|)^{−q/(q−1)}dx ≤ C𝓛, since h ≥ κ. □

**Proposition 6.2.** 𝓔_0(t) ≤ 𝒦κ²b for 0 ≤ t ≤ t₁.
*Proof.* w(0) = 0 for |y| ≤ D+1, so 𝓔_j(0) = 0. We show, for j < n and t ≤ t₁,
 (6.2) 𝓔_j' ≤ ρ𝓔_j+𝒦κ^ε(𝓔_j+𝓔_{j+1})+𝒦κ(b𝓔_j)^{1/2}+𝒦κ²b, ρ = 𝒦(δ+δ₁)+𝒦_br₁².
Write g = g^{(j)}, g⁺ = g^{(j+1)}.
*1. Weights.* ∫u₂g'(y)[g_1p+(1−g_1)ϖw²]: on N_{1/4}∩{|x| ≤ L/2+1} and |y| ≥ L𝓛² we have |x| ≤ C₀ and sgn(y)∂_xψ_g ≥ c, so sgn(y)u₂ ≥ 0, and this part is ≤ 0. Elsewhere |w| ≤ |Θ_in|+|B| ≤ κb𝒦 by (1.1), Lemma 2.1 and 4.2 (c), the density is ≤ 𝒦κ²b. In x: for x > 0 g_1' ≤ 0, p−ϖw² ≤ 0 where g_1' ≠ 0, and u₁ ≤ 2δ₁ (−∂_yψ_g ≤ 0); so ∫gu₁g_1'(p−ϖw²) ≤ 𝒦δ₁∫_{r₁<|x|<2r₁}gϖw² ≤ 𝒦δ₁𝓔_j.
*2. Inner part,* by Lemma 5.3. The first term gives ≤ (𝒦(δ+b)+𝒦_br₁²)∫gg_1p ≤ (𝒦(δ+b)+𝒦_br₁²)𝓔_j. *The main term:*
 −∫gg_1𝐡₁[w]w = ∫gg_1w∂_yΛ^{-1}w = ½∬ww'(gg_1−g'g_1')∂_yG_S(z−z')dzdz' (G_S = kernel of Λ^{-1} on the cylinder, g' = g(y') etc.).
For gg_1 = const it would vanish. |gg_1−g'g_1'| ≤ 𝒦r, and it is 0 if neither point is in the support; w is odd in x. The pairs with |y−y'| > L𝓛²/4 give e^{−c𝓛²}; the others are pairs of 𝓨, so by Lemma 6.1 (i) this is ≤ 𝒦𝒲_{j+1}(w)² ≤ 𝒦b𝓔_{j+1}. Further −∫gg_1𝐡₁[ρ_o]w ≤ 𝒲_j(w)(∫g min(H,1)^{−1}|𝐡[ρ_o]|²)^{1/2} ≤ 𝒦κ(b𝓔_j)^{1/2} by Lemma 6.1 (iii). By Lemma 5.2
 ∫gg_1|𝐡₂||∫_x^ZB_yds| ≤ 𝒦∫gg_1|𝐡₂|H|w|+𝒦δ₁∫gg_1p ≤ 𝒦𝒲_j(w)[𝒲_{j+1}(w)+e^{−c𝓛²}+κ]+𝒦δ₁𝓔_j ≤ 𝒦b(𝓔_j+𝓔_{j+1})+𝒦κ(b𝓔_j)^{1/2}+𝒦δ₁𝓔_j+e^{−c𝓛²}.
−κ∫gg_1Λ^np = −κ∫pΛ^n(gg_1) ≤ κ𝒦∫g⁺p ≤ κ𝒦𝓔_{j+1}. In the last term |Z−x| ≤ (𝒦p/b)^{1/2} and |x−x'| ≥ r₁, so it is ≤ κ𝒦(𝓔_j/b)^{1/2}(b𝓔_{j+1})^{1/2} ≤ κ𝒦(𝓔_j+𝓔_{j+1}).
*3. Outer part.* w_t+u·∇w+κΛw = −R−(u−V_e−u_B)·∇B. For |x| ≥ r₁ on N_{1/4}∩{|x| ≤ L/2+1}: |∇B| ≤ 𝒦b, u−V_e−u_B = 𝐡, |R| ≤ κb𝒦 (4.2 (b)); so with Lemma 6.1 (ii), (iii) the contribution is ≤ ϖ∫_{|x|≥r₁}g|w|(𝒦b|𝐡|+κb𝒦) ≤ 𝒦b(𝓔_j+𝓔_{j+1})+𝒦κ(b𝓔_j)^{1/2}+e^{−c𝓛²}. Elsewhere |R|+|∇B| ≤ κb𝒦, |u−V_e−u_B| ≤ C𝓛: contribution ≤ ϖκb𝒦∫g|w|1_{|x|≥r₁} ≤ 𝒦κ(b𝓔_j)^{1/2}. *Viscosity:* near part: −2wΛ^nw ≤ −Λ^n(w²), so it is ≤ −κϖ∫w²Λ^n(g(1−g_1)) ≤ κϖ𝒦∫g⁺w² ≤ κ𝒦𝓔_{j+1}/min h ≤ 𝒦κ^ε𝓔_{j+1} by (6.1) and Lemma 3.1 (i). Far part: −2w∫K^f(w−w')dz' ≤ 2|w||∫K^fw'dz'| ≤ e^{−c𝓛²}, since w is odd in x.
*Conclusion.* This is (6.2). With r₁² ≤ 1/(𝒦_b𝓛²) (now r₁ is fixed) ρt₁ ≤ C; Gronwall's inequality for E_j := sup_{[0,t₁]}𝓔_j gives E_j ≤ 𝒦κ^εE_{j+1}+𝒦κ²b. As E_n ≤ 𝒦b trivially (|Θ_in|,|B| ≤ 𝒦b, p ≤ 𝒦b, ϖw² ≤ 𝒦b) and nε ≥ 4, E_0 ≤ 𝒦κ²b. □

**Theorem 6.3 (thin deficit near P).** For the function d of (2.7)
 (6.3) ∫_{0<x<r₀, |y|<r₀}d(z,t)dz ≤ 𝒦h₀(t) for 0 ≤ t ≤ t₁.
*Proof.* By (6.1) and Proposition 6.2 ∬_{|x|,|y|<r₀}|w| ≤ 𝒲_0(w)(∬_{|x|,|y|<r₀}H^{−1})^{1/2} ≤ 𝒦(b𝓔_0)^{1/2} ≤ 𝒦κb. For 4h₀(t) ≤ x < r₀, |y| < r₀, Lemma 4.2 (e) gives Θ_in = B+w ≥ b(1−ϑ₀)−𝒦bκ^ε−|w|, so d₀ ≤ 2ϑ₀+|w|/b; as c₁ = 4ϑ₀, d ≤ 2|w|/b there. For x < 4h₀(t) use d ≤ 1. So the integral is ≤ 8r₀h₀(t)+𝒦κ, and h₀(t) ≥ κ^{1−ε}. □

## 7. Along the arm
Let 𝔱_* = 𝔱(y_*), 𝔱_a = 𝔱(Y_w−r₀/4) (≤ 𝔱_*, 𝔱_*−𝔱_a ≤ 8/λ because U_a(y) = λ(Y_w−y)(1+O(𝒦°r₀²)) for Y_w−y ≤ r₀/4), t_f := 𝔱_a+t₁−4/λ (≤ T_*), and
 h̄(t) := x_p for t ≤ 𝔱_*, h̄(t) := h₀(t−𝔱_*) for 𝔱_* ≤ t ≤ t_f.
h̄ is non-increasing up to a factor 2, e^{1.1λt}h̄(t) is non-decreasing up to a factor 2, h̄ ≥ κ^{1−ε}, and h̄(t_f) ≤ 𝒦κ^{1−ε}.

**Proposition 7.1.** ∫d dz over {0 < x < r₀/8, r₀/2048 < Y_w−y < r₀/4} is ≤ 𝒦h̄(t) for 0 ≤ t ≤ t_f.
*Proof.* For 0 ≤ s ≤ t₁−3/λ define y_+(t), y_−(t) by
 𝔱(y_+(t)) = min{(1−2η)(t−s), 𝔱_*} (t ≥ s), 𝔱(y_−(t)) = (1+2η)(t−s−3/λ) (t ≥ s+3/λ), and the regions
 𝓡^s(t) = {0 < x < r₀, |y| < r₀}∪{0 < x < x_w, r₀ ≤ y < y_+(t)} for s ≤ t ≤ s+3/λ, 𝓡^s(t) = {0 < x < x_w, y_−(t) < y < y_+(t)} for t ≥ s+3/λ.
*Claim:* ∫_{𝓡^s(t)}d ≤ 𝒦h₀(s) for s ≤ t ≤ T_*, as long as y_−(t) < y_*. At t = s this is (6.3). By (2.8) and (2.9) the derivative of the integral is ≤ κ𝒦 plus the inflow through the boundary. Through y = y_+(t) nothing enters: by (2.1) u₂ ≥ (1−η)U_a > ẏ_+ (if y_+ = y_*, the fluid leaves as well). Through y = y_−(t) nothing enters, because ẏ_− = (1+2η)U_a > u₂. Through y = −r₀ and {y = r₀, x_w ≤ x ≤ r₀} the fluid leaves (sgn(y)∂_xψ_g > 0 there and |u−∇^⊥ψ_g| ≤ δ₁). Through x = 0 there is no flux. Through x = r₀, |y| < r₀, and through x = x_w, r₀ ≤ y ≤ y_+(t), only fluid with d = 0 can enter: for t ≤ T_s by (2.4) (on x = x_w: 2q₀ ≤ |ψ_g| ≤ q₁ ≤ 1/64), for t ≥ T_s by (2.5), since the part of 𝓡^s(t) with 𝔱(y) < (1+2η)(t−T_s)+2 is empty (T_s−s−3/λ ≥ 2). At t = s+3/λ the region becomes smaller. As h₀(s) ≥ κ^{1−ε} and T_* ≤ 𝒦, the claim follows.
*The deficit that is there from the beginning.* Let 𝓡(t) = {0 < x < r₀, |y| < r₀}∪{0 < x < x_w, r₀ ≤ y < y_*} for t ≤ T_s and 𝓡(t) = {0 < x < x_w, y_c(t) < y < y_*}, 𝔱(y_c(t)) = (1+2η)(t−T_s)+2, for t > T_s. At t = 0 d > 0 only for x < x_p, by (2.2), (2.3), so ∫_{𝓡(0)}d ≤ 𝒦x_p; the same argument gives ∫_{𝓡(t)}d ≤ 𝒦x_p for t ≤ T_*, as long as y_c(t) < y_*.
*Covering.* Let Y_w−y ∈ (r₀/2048,r₀/4), so 𝔱(y) ∈ [𝔱_a,𝔱_*], and s := t−𝔱(y)−1/λ. If 0 ≤ s ≤ t₁−3/λ, then y_−(t) < y < y_+(t) for this s, because (1−2η)(t−s) > 𝔱(y) and (1+2η)(t−s−3/λ) < 𝔱(y) follow from 2ηT_* ≤ 1/(5λ); this holds then also for all heights y' with |𝔱(y')−𝔱(y)| ≤ 1/(2λ). For t ≤ t_f we have s ≤ t_f−𝔱_a−1/λ = t₁−5/λ. So the heights in question with s ≥ 0 are covered by at most 20 regions 𝓡^s(t) with s ≥ t−𝔱_*−2/λ, and there the deficit has an area ≤ 𝒦h₀((t−𝔱_*−2/λ)₊) ≤ 𝒦h̄(t). Heights with s < 0 occur only for t ≤ 𝔱_*+1/λ, when h̄(t) ≥ x_p/𝒦; for them use 𝓡(t) (for t > T_s they satisfy 𝔱(y) > t−1/λ ≥ (1+2η)(t−T_s)+2). In {x_w ≤ x < r₀/8} and at these heights 2q₀ ≤ |ψ_g| ≤ q₁, so d = 0 by (2.4), (2.5) [𝔱(y) ≥ 𝔱_a = t_f−t₁+4/λ ≥ (1+2η)(t−T_s)+2 for T_s ≤ t ≤ t_f, since T_s ≥ t₁+𝓛²]. □

## 8. At the wall
*Coordinates.* Θ^w(x,y) = −Θ(x,Y_w−y) is a solution of (SQG_κ), odd in x and in y, with velocity u^w = (u₁,−u₂)(x,Y_w−y). In the new coordinates O = 0, the front comes down along the y-axis, and the fluid leaves along the wall y = 0. Write again u, d for u^w and for d(x,Y_w−y,t), and ϑ := −b(1−d) for x,y > 0 near 0, extended by the symmetries (it is −ϑ^♯(x,Y_w−y)). By (2.8) the setting (LS) of Section 1 holds with R₀ := r₀/4 for 0 ≤ t ≤ T_*. *The external flow.* Let E := u−b(U_{R₀}−W[d1_{Q_{R₀}}]). Claim: for z ∈ Q_{R₀/2}
 (8.1) E₁ ≥ 0.9λx−τ, E₂ ≤ −0.9λy+τ, |E| ≤ 2λ|z|+τ, τ := 2b𝓛^{−4}.
Indeed, near O ψ_g(x,Y_w−y) = ψ(x,y) = λxy(1+O(𝒦°|z|²)), and the stream function of u^w is −ψ_g(x,Y_w−y) plus corrections; ∇^⊥(−λxy) = (λx,−λy). The corrections are: (1) V_e−∇^⊥ψ_g, smooth with the symmetries: components ≤ 𝒦δ|x|, 𝒦δ|y|; (2) the velocity of the part |z| ≥ R₀ of Θ_in: for |z| ≤ R₀/2 smooth with the symmetries, ≤ 𝒦b|x|, 𝒦b|y|; (3) the velocity of ρ_o, ≤ κ𝒦; (4) the velocity of ±b(d₀−d)1_{Q_{R₀}}, where 0 ≤ d₀−d ≤ c₁: ≤ C𝓛c₁b ≤ Cb𝓛^{−5} (kernel O(r^{−2}), ‖∇d‖_∞ ≤ κ^{−C}). For small r₀ this gives (8.1).

Put R₁ := r₀/32 (= R₀/8), L₁ := b/(22λ), 𝓛_E := 40𝓛, X := C_*𝓛_Eb/λ. By Proposition 7.1, for 0 ≤ t ≤ t_f,
 (8.2) ∫_{0<x<2R₁, R₁/64<y<4R₁}d dz ≤ 𝒦h̄(t) (R₁/64 = r₀/2048, 4R₁ = r₀/8).

**(a) The total deficit is small:** a_tot := sup_{t≤t_f}∫_{Q_{R₁}}d ≤ 𝒦κ^{9ε/2}. By (Q3), (8.1) and α(t) ≤ 𝒦h̄(t) ≤ 𝒦x_p,
 Z(t) ≤ Z(0)+C𝓛²sup α+C𝓛³κR₀/λ+C𝓛e^{−20𝓛}X² ≤ 𝒦x_p,
because at t = 0 d > 0 only for x < x_p or y < x_p (by (2.2)), so Z(0) ≤ C𝓛·C𝒦x_p. On Q_{R₁} the weight of Z is ≥ c(X/R₀)^{1/2} ≥ κ^{ε/2}/𝒦; so a_tot ≤ 𝒦κ^{5ε−ε/2}.

**(b) The arm above the height ~L₁.** Let φ(y) = ∫₀^yφ'(s)ds, φ'(s) = 2s for s ≥ L₁/4, φ'(s) = ½L₁exp(−(L₁/4−s)𝓛²/L₁) for 0 ≤ s < L₁/4 (so φ is, up to e^{−c𝓛²}, ≤ y², and φ ≥ 3L₁²/16 for y ≥ L₁/2). Let θ(z) = θ₁(x)θ₁(y), θ₁(s) = exp(−(s−R₁/64)₊𝓛²/R₁), ω a smooth cut-off function of |z|, ω = 1 for |z| ≤ R₁/4, = 0 for |z| ≥ R₁/2; ϕ := φ'θω, 𝒴 := ∫_Qdφθω dz. Where |z| ≥ R₁/8, θ ≤ e^{−0.05𝓛²}; we write "tiny" for terms ≤ e^{−c𝓛²}. By (1.3) (viscous term as in (2.9))
 (8.3) 𝒴' ≤ ∫dϕu₂+∫dφωu·∇θ+κ𝒦+tiny.
*Self-interaction.* The part of u₂ that is produced by ϑ in Q_{R₀} is b(U_{R₀,2}−W₂[d1_{Q_{R₀}}]) = −b∫_{Q_{R₀}}(1−d')∂_xG dz' ≤ −b∫_{Q_{R₁}}(1−d')∂_xG dz' for |z| ≤ R₁/8 (∂_xG ≥ 0 for |z'| ≥ 8|z|, since ∂_x∂_yG ≥ 0 there). With U₂ := −∫_{Q_{R₁}}∂_xG dz' its contribution to (8.3) is ≤ b∫dϕU₂+b∬_{Q_{R₁}²}dd'ϕ∂_xG+tiny, and
 ∬dd'ϕ∂_xG = ½∬dd'ϕ(∂_x+∂_{x'})G+½∬dd'(ϕ'−ϕ)∂_{x'}G (ϕ' = ϕ(z')).
Now (∂_x+∂_{x'})G = π^{−1}(x+x')(r_x^{−3}−r_{xy}^{−3}) ≥ 0, r_x² = (x+x')²+(y−y')², r_{xy}² = (x+x')²+(y+y')², and d' ≤ 1. So the first term is ≤ ½∫dϕ(−U₂+J), where J = ∫_{Q_{R₁}}∂_{x'}G dz' is an integral of G over the arc |z'| = R₁, 0 ≤ J ≤ 2.3xyR₁^{−2} for |z| ≤ R₁/8. In the second term |ϕ'−ϕ| ≤ C(𝓛²/L₁)r[max(ϕ,ϕ')+e^{−c𝓛²}] [C4: ∇ω ≠ 0 only for |z| ≥ R₁/4, where θ ≤ e^{−c𝓛²}; the new term is tiny], |∂_{x'}G| ≤ Cr^{−2} and ∫_{Q_{R₁}}d'r^{−1}dz' ≤ Ca_tot^{1/2}; so it is ≤ C𝓛²L₁^{−1}a_tot^{1/2}∫dϕ. Since −U₂ ≥ (2/π)arsinh(y/x)−2.3y/R₁ ≥ −2.3y/R₁ for |z| ≤ R₁/8 and b/L₁ = 22λ, the whole contribution is
 ≤ (b/2)∫dϕ(U₂+J)+Cλ𝓛²a_tot^{1/2}∫dϕ+tiny ≤ (Cb/R₁)∫dϕy+𝒦λκ^{9ε/4}∫dϕ+tiny ≤ 0.02λ∫dϕy+tiny,
because ϕ is tiny for y < L₁/8, and L₁/8 = κ^ε/(176λ) ≫ 𝒦κ^{9ε/4}.
*Sum.* With (8.1) and τ ≤ 0.01λy for y ≥ L₁/8 (τ = 2κ^ε𝓛^{−4}, λL₁/8 = κ^ε/176)
 ∫dϕu₂ ≤ ∫dϕ(−0.9λy+τ+0.02λy)+tiny ≤ −0.86λ∫dϕy+tiny ≤ −1.7λ𝒴+tiny,
since φ'y = 2y² ≥ 2φ−tiny for y ≥ L₁/4, and φ ≤ (L₁/𝓛²)φ', so φ'y ≥ (𝓛²/8)φ, for L₁/8 ≤ y ≤ L₁/4. In the second term of (8.3) the x-part is ∫dφωθ₁(y)θ₁'(x)u₁ ≤ (𝓛²/R₁)∫d1_{x≥R₁/64,|z|≤R₁/2}u₁^−dz ≤ e^{−𝓛} by the last statement of (Q3) (θ₁' ≤ 0; X ≤ R₁/64), and the y-part is ≤ (𝓛²/R₁)∫_{x<R₁,R₁/64<y<R₁}d|u₂| ≤ 𝒦h̄(t) by (8.2), |u| ≤ C𝓛 there. So 𝒴' ≤ −1.7λ𝒴+𝒦h̄(t). As 𝒴(0) ≤ 𝒦x_p and h̄(t') ≤ 4e^{1.1λ(t−t')}h̄(t) for t' ≤ t,
 (8.4) 𝒴(t) ≤ 𝒦h̄(t), and A(t) := ∫_{y>L₁/2, |z|<R₁/64}d dz ≤ C L₁^{−2}𝒴(t)+tiny ≤ 𝒦κ^{−2ε}h̄(t), 0 ≤ t ≤ t_f.

**(c) The scale L₁.** Use (Q4) with l = L₁, Λ₀ = 4𝓛, R = 32Λ₀L₁ (≤ R₁/64), A₀ = κ²L₁², E_* = C𝓛b. Its hypotheses hold: ∫_{Q_R}d ≤ a_tot ≤ ε₀L₁² (9ε/2 > 2ε); the velocity of the part R ≤ |z| < R₀ of ϑ has u₁ ≥ 0 ≥ u₂ on Q_{R/8} (∂_xG, ∂_yG ≥ 0 for |z'| ≥ 8|z|) and is ≤ Cb there, and by (8.1) E₁ ≥ −τ, E₂ ≤ τ, |E| ≤ 2λR+τ ≤ C𝓛b. As b/(11L₁) = 2λ,
 Y' ≤ −2λY+C𝓛b(A(t)+κ²)+Cκ𝓛, so Y(t) ≤ e^{−2λt}Y(0)+𝒦b^{−1}h̄(t)+𝒦κ.
Y(0) ≤ 1, and for t_f−1/λ ≤ t ≤ t_f we have e^{−2λt} ≤ Ce^{−2λt₁} ≤ κ^{3/2} by (3.1) (ε < 1/40), h̄(t) ≤ 𝒦κ^{1−ε}. Since q_Y ≥ L₁/e on Q_{L₁},
 (8.5) ∫_{Q_{L₁}}d dz ≤ (e/L₁)Y(t) ≤ 𝒦κ^{1−3ε} for t_f−1/λ ≤ t ≤ t_f.

**(d) Localization.** Use (Q5) with R₀ replaced by L₁, I = [t_f−1/λ,t_f] (|I| = 1/λ ≥ 3L₁/b = 3/(22λ)), h₀ := 𝒦κ^{1−3ε}/L₁ ≤ 𝒦κ^{1−4ε}, E_* = C𝓛b and τ as before (the part L₁ ≤ |z| < R₀ of ϑ again has the good signs). h₀ ≥ (κ/b)L₁C𝓛, and h₀ ≤ L₁/K because K = C(Λ₀+E_*/b)^C is a power of 𝓛. Λ₀ = 2+log(L₁/h₀) ≥ ½𝓛. So there are ρ ≤ h₀K^{C log Λ₀} ≤ 𝒦κ^{1−4ε} ≤ κ^{1−5ε} and an interval I' ⊂ I with |I'| ≥ 100𝓛ρ/b and
 (8.6) u₁(ρ,0,t) ≥ 0.01b for t ∈ I'.

## 9. Conclusion
Let t ∈ I'. On the wall y = 0 (coordinates of Section 8) u₁(0,0,t) = 0, so by (8.6) the mean of a := ∂_xu₁(·,0,t) over 0 < x < ρ is u₁(ρ,0,t)/ρ ≥ 0.01b/ρ = r [F1]. By (d) of Section 8 ρ ≤ 𝒦κ^{1−4ε} ≤ κ^{1−5ε}/100, so r ≥ κ^{−1+6ε}. The stream function is odd in y: so u₂ = 0 and ∂_xu₂ = 0 on the wall, ∂_yu₂ = −∂_xu₁ = −a, and u₁ is even in y, so ∂_yu₁ = 0. Moreover Θ = 0 on the wall. This is (B) with ℓ = {y = Y_w}, e = (0,1) in the original coordinates; the interval I' lies in [0,t_f] ⊂ [0,T_*] ⊂ [0,κ^{−ε}] and |I'| ≥ 200Λ₀ρ/b ≥ 100𝓛ρ/b = 𝓛/r [F1]. If the a priori bound of Section 2 fails, (A) holds. The torus has the periods 2πL and 4Y_w ∈ 2πLℕ, so all functions are periodic on the square torus of side 4Y_w. ∎

## 10. Order of the constants
ε → F, C₀, L = 𝓛³, n, m, N, D → the constants of (Q1), (Q2) → Y_w ≥ 8D (type 𝒦) → r₀ together with T_* = 4(𝔱(y_*')+L) (possible, because 𝔱(y_*') ≤ 𝒦°(Y_w+log(1/r₀)) and η = 𝒦°r₀²+𝒦δ₁/r₀) → x_w → q₀ → r₁ (Lemma 3.1 (iii), Lemma 5.1, ρt₁ ≤ C in Proposition 6.2) → κ₀. All these lengths are of type 1/𝒦, so fixed powers of them are absorbed by κ^{−ε/100}. x_p = κ^{5ε} and h₀(t) are powers of κ, smaller than all of them.

*Exponents:* near P the deficit is ~h₀(t), down to κ^{1−ε}. At the wall one loses κ^{−2ε} in (8.4) (L₁ ~ κ^ε), κ^ε·κ^{−ε} in (8.5) (factor b from the velocity, 1/L₁ from the weight), and κ^{−ε} in h₀ = area/L₁; so ρ ~ κ^{1−4ε}, and the strain is b/ρ ~ κ^{−1+5ε}.

*What is not claimed.* No growth of ‖∇Θ‖_∞ beyond the known power: on the wall Θ = 0 on the incoming streamline of O, so the new saddle compresses only the level {Θ = 0} of a front whose values near this line are small. [F3] It is not known whether (A) occurs. In case (B) the bound ‖∇u‖_∞ ≤ C𝓛‖∇Θ‖_∞ gives ‖∇Θ(t)‖_∞ ≥ κ^{−1+7ε}, that is, the known exponents below 1 again.

*Credit* [added after the hostile audit, Section 7 there]. Compression of fronts at a saddle of the SQG flow: P. Constantin, A. J. Majda, E. Tabak, Nonlinearity 7 (1994), 1495–1533. Flows that are odd in both variables, with a saddle at the corner of a quadrant: A. Kiselev, V. Šverák, Ann. of Math. 180 (2014), 1205–1220; A. Zlatoš, Adv. Math. 268 (2015), 396–403 (both for the Euler equation); S. He, A. Kiselev, Duke Math. J. 170 (2021), 1027–1041 (inviscid SQG). Patches of opposite sign that are driven into such a corner, which is the geometry at O: A. Kiselev, L. Ryzhik, Y. Yao, A. Zlatoš, Finite time singularity for the modified SQG patch equation, Ann. of Math. 184 (2016), 909–948. (Q6) is a nonlinear maximum principle: P. Constantin, V. Vicol, Geom. Funct. Anal. 22 (2012), 1289–1321. The density p of Section 5: P. D. Killworth, M. E. McIntyre, J. Fluid Mech. 161 (1985), 449–492; M. E. McIntyre, T. G. Shepherd, J. Fluid Mech. 181 (1987), 527–565.
