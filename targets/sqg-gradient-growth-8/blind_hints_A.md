Curated by Paata Ivanisvili

# N165, text 8: level-2 input for Statement 9 (statements and definitions only, no proofs)

Source: `targets/sqg-gradient-growth-6/constructor_A.md` (Sections 7.1–7.5) and `targets/sqg-gradient-growth-8/constructor_A.md` (Section 3d, Steps 1, 2, 5). Who has checked the lemmas: an independent hostile audit (`n165_8_audit_hostile.md`, item D0) checked Lemmas 7.1, 7.2, 7.4, formula (7.6) and their version on the torus (Key lemma 1) line by line: correct. The rest of Section 7 of target 6 (7.3, 7.5–7.9) was read only by the constructor and a second reader who works with him.

## 0. Corrected form of Statement 9
As first written, Statement 9 allows any unit vector e. Then it is a short consequence of the known lower bound for the gradient, because the shear in a thin front counts. What is proved, and what should be checked, is this.

**Statement 9′.** For every ε ∈ (0,1/40) and all small κ there are a torus and a smooth Θ₀ on it with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−ε}, such that the solution of (SQG_κ) has one of the following properties.
(A) At some time t ≤ κ^{−ε} there is a point z with |∇Θ(z,t)| = ‖∇Θ(t)‖_∞ and −e·∂_eu(z,t) ≥ κ^{−2/3+4ε}, where e = ∇Θ(z,t)/|∇Θ(z,t)|.
(B) There are a straight line ℓ with unit normal e, on which Θ = 0 and u·e = 0 for all times, a number ρ ≤ κ^{2/3−ε} and a time interval I' ⊂ [0,κ^{−ε}] of length ≥ log(1/κ)·ρκ^{−ε}, such that for every t ∈ I' there is a point z ∈ ℓ at which ∇u(z,t) is diagonal in the directions (ℓ,e) with the entries (a,−a), a ≥ κ^{−2/3+4ε}.
(For the length of I': in Statement 8 one may replace |I'| ≥ h₀/b by |I'| ≥ 200Λ₀ρ/b; the proof gives this.)

## 1. Conventions
κ ∈ (0,κ₀(ε)), 𝓛 = log(1/κ), b = κ^ε. ∇^⊥ = (−∂_y,∂_x), u = ∇^⊥Λ^{-1}Θ.
*Type 𝒦.* 𝒦 denotes numbers ≥ 1 that are at most exp((log 𝓛)^C), where C depends only on ε, on the number of derivatives, and on the corresponding exponents of the numbers of type 𝒦 that were fixed before. The value may change from line to line. So 𝒦 ≤ κ^{−s} for every s > 0 and small κ, and every power of 𝓛 is of type 𝒦. "Of type 1/𝒦" is the inverse.
L is a fixed power of 𝓛: L = 𝓛² in Section 2, L = 𝓛³ in Section 3 (Lemmas 7.1, 7.2 hold for all L ≥ L₀; 7.4 and (7.6) for every fixed power ≥ 2 of 𝓛). S = (ℝ/2πLℤ)×ℝ, D = (0,πL)×ℝ. For functions on S that are odd in x, Λ^{-1} is given on D by a positive kernel, which is ≤ C|z−z'|^{−1}e^{−c|z−z'|/L}.
F: ℝ → [−1,1] is one fixed smooth, odd, non-decreasing function with F = 0 on [0,1], F = 1 on [2,∞).

## 2. The lemmas of target 6 (on the cylinder S)
**Lemma 7.1 (background).** For L ≥ L₀ there is a smooth ψ on S, odd in x, odd in y, even about x = πL/2, with Λψ = F(ψ) and
(a) ψ_y > 0 in D; ψ_x > 0 for 0 < x < πL/2, y > 0;
(b) ψ ≥ 2 on {C₀ ≤ x ≤ πL−C₀, y ≥ C₀};
(c) |ψ| ≤ CL, |∇ψ| ≤ C log L, |∂^jψ| ≤ C_j(log L)^{C_j}; ψ_x ≥ c log min(y,L) for 0 ≤ x ≤ C₀, y ≥ C₀²;
(d) λ_s := ψ_xy(0,0) satisfies c ≤ λ_s ≤ C log L.
(C₀, C, c, C_j depend only on F and j. The steady flow is u_s = ∇^⊥ψ = (−ψ_y,ψ_x): at P = (0,0) the fluid comes in along the x-axis and leaves along the y-axis.)

**Lemma 7.2 (coercivity).** Let V = F'(ψ) ≥ 0 and Q(f) = ⟨Λf,f⟩−∫_SVf² for f ∈ H^{1/2}(S) odd in x. For every such f there is a number a with ‖f−aψ_y‖²_{H^{1/2}} ≤ 𝒦Q(f).
*Corollary.* If ∫_SfVψ_y dz = 0, then ‖f‖²_{H^{1/2}} ≤ 𝒦Q(f).
*Decay.* There is μ of type 1/𝒦 with ∫_Se^{2μ|y|}(ψ_y²+|∇ψ_y|²)dz ≤ 𝒦.

*Setting of Lemma 7.4 and (7.6).* L = 𝓛², t₁ ≤ C𝓛. Datum Θ₀ = F(ψ)+η₀, η₀ = (b/L)xχ₀(ψ)χ₁(x/L) for |x| ≤ πL, with smooth even χ₀, χ₁, χ₀(q) = 1 for |q| ≤ 1/16, = 0 for |q| ≥ 1/8, χ₁(s) = 1 for |s| ≤ 1/4, = 0 for |s| ≥ 1/2. Θ is the solution of (SQG_κ) on S; it is assumed that ‖∇Θ(t)‖_∞ ≤ κ^{−1} on [0,t₁]. N_p = {z ∈ S: |ψ(z)| < p}. Θ = Θ_out+Θ_in, where both functions solve the linear equation f_t+u·∇f+κΛf = 0 with the velocity u of Θ, Θ_out(0) = F(ψ), Θ_in(0) = η₀. δ = κ^{ε/3}, δ₁ = κ^{ε/4}. (Before Lemma 7.4 it is proved that ‖Θ(t)−F(ψ)‖_{L²(|y−y₀|<1)} ≤ δ for all y₀ and t ≤ t₁.)

**Lemma 7.4 (the tube around the axes).** For 0 ≤ t ≤ t₁:
(i) |Θ| ≤ Cb on N_{5/8}, and |u−u_s| ≤ δ₁ on N_{9/16};
(ii) |Θ_out| ≤ κ𝒦 on N_{1/2};
(iii) |Θ_in| ≤ κb𝒦 on S∖N_{1/4}.

**Formula (7.6) (external flow).** Let χ_o be a smooth even function of ψ, χ_o = 0 on N_{3/8}, = 1 outside N_{7/16}; Ψ_e = Λ^{-1}(χ_oΘ_out), ρ_o = (1−χ_o)Θ_out; ψ_e = ψ+ω_e(ψ)(Ψ_e−ψ) with a smooth even ω_e = 1 on N_{5/16}, = 0 outside N_{11/32}; V_e = ∇^⊥ψ_e. Then for 0 ≤ t ≤ t₁
 (7.6) |∂^j(ψ_e−ψ)| ≤ 𝒦δ on S for every j (𝒦 depends on j); u = V_e+∇^⊥Λ^{-1}(Θ_in+ρ_o) on N_{5/16}; |ρ_o| ≤ κ𝒦.

## 3. Key lemmas of the proof of Statement 9
**Set-up with walls.** L = 𝓛³, ψ from Lemma 7.1. For Y_w ≥ L² of type 𝒦 let 𝒳 be the class of functions of period 2πL in x that are odd in x and odd about the two lines y = Y_w and y = −Y_w (so they have the period 4Y_w in y). (SQG_κ) preserves 𝒳. Let 𝒞 = {0 < x < πL, |y| < Y_w}; on 𝒳 the operator Λ^{-1} is given on 𝒞 by a positive kernel. Let ψ_g ∈ 𝒳 be the function with ψ_g(x,y) = ψ(x,y) for |y| ≤ Y_w/2 and ψ_g(x,y) = ψ(x,Y_w−y) for Y_w/2 ≤ y ≤ Y_w (joined by a smooth partition of unity near y = Y_w/2), ψ_g(x,−y) = −ψ_g(x,y). N_p = {|ψ_g| < p}. The point P = (0,0) is a saddle of ∇^⊥ψ_g that lies on no line of oddness in y; the points O = (0,±Y_w) are saddles on the walls, with inflow along x = 0 and outflow along the wall.

**KEY LEMMA 1 OF THE PROOF OF STATEMENT 9 (existence of the big flow; control of the perturbation for long times).** There is Y⁰ of type 𝒦 such that for every Y_w ≥ Y⁰ of type 𝒦 (for example with 4Y_w ∈ 2πLℕ), every T_* of type 𝒦 and all small κ the following holds.
(a) Λψ_g = F(ψ_g)+r_g with |∂^jr_g| ≤ C_jκ^{10} for every j.
(b) Let η₀ ∈ 𝒳 be smooth, |η₀| ≤ b, ‖∇η₀‖_∞ ≤ 𝒦, η₀ = 0 where |ψ_g| ≥ 1/8, and let Θ be the solution of (SQG_κ) with Θ(0) = F(ψ_g)+η₀. Suppose that ‖∇Θ(t)‖_∞ ≤ κ^{−2} for 0 ≤ t ≤ T, where T ≤ T_*. Let Θ = Θ_out+Θ_in, both solutions of the linear equation f_t+u·∇f+κΛf = 0 with the velocity u of Θ, Θ_out(0) = F(ψ_g), Θ_in(0) = η₀. Then for 0 ≤ t ≤ T, with δ = κ^{ε/3}, δ₁ = κ^{ε/4}:
 ‖Θ(t)−F(ψ_g)‖_{L²(𝒞)} ≤ δ; |Θ| ≤ Cb on N_{5/8}; |u−∇^⊥ψ_g| ≤ δ₁ on N_{9/16}; |Θ_out| ≤ κ𝒦 on N_{1/2}; |Θ_in| ≤ κb𝒦 outside N_{1/4};
and (7.6) holds with ψ_g in place of ψ (same definitions of χ_o, Ψ_e, ρ_o, ω_e, ψ_e, V_e; these functions belong to 𝒳 or have its symmetries).
(By the maximum principle on 𝒞: if 0 ≤ η₀ ≤ b on 𝒞, then 0 ≤ Θ_in ≤ b on 𝒞.)

**KEY LEMMA 2 OF THE PROOF OF STATEMENT 9 (the thin layer at P).** *Please try to prove this one from Key lemma 1 before using it.* Let S₁ be smooth, odd, non-decreasing, S₁ = 1 on [1,∞); χ₀ as in Section 2; χ₁ smooth, non-increasing, χ₁(s) = 1 for s ≤ 1, = 0 for s ≥ 2. For every sufficiently small r₀ of type 1/𝒦 and every x_p of type 1/𝒦 that is sufficiently small, depending on r₀, the following holds for small κ. Let η₀ ∈ 𝒳,
 η₀ = bS₁(x/x_p)S₁((Y_w−|y|)/x_p)χ₀(ψ_g)χ₁(4x/L) on 𝒞,
Θ, Θ_in as in Key lemma 1, ζ = b−Θ_in on 𝒞 (so 0 ≤ ζ ≤ b), t₁ = 2𝓛/λ_s, T_s = 𝓛^{5/2}, and suppose ‖∇Θ(t)‖_∞ ≤ κ^{−2} for t ≤ T_s. Then
 ∫_{0<x<r₀, |y|<r₀}ζ(z,t)dz ≤ 𝒦κ^{2/3}b^{4/3} for t₁ ≤ t ≤ T_s.

What remains for Statement 9′ after these lemmas: the way of the layer along the line x = 0 from P to the wall (it takes a time of type 𝒦), and the wall, for which Statements 7 and 8 are meant. If ‖∇Θ(t)‖_∞ > κ^{−2} at some time t ≤ κ^{−ε}, then alternative (A) holds (Reduction A of the reader).
