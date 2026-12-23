Curated by Paata Ivanisvili

# Roadmap (level 2) — intermediate statements for Theorem 1, without proofs (problem N164)

For a reconstructor who has worked with `blind_statements_A.md` and needs the plan. Every statement below should be proved or refuted. [S] is the manuscript of L. Silvestre named there.

## Plan

θ = Σ_jθ_j. Near the origin θ_j is a thin strip of width δ_j(t) and amplitude a_j, with a_j/δ_j ≤ ΛH_j, H_j → ∞ faster than exponentially in j. It moves in the linear flow of the strips with smaller index, which stretches it by a factor R_j ≥ H_j^6 between the time when it is inserted and T. During the last S_j units of its own time (S_j is a power of log H_j) it carries the slowly growing wave of [S], Section 8, whose velocity has a hyperbolic point at the origin. All errors of this explicit function are put into f.

## Notation

b, E, p = −b′, U: the shear profile of [S], (7.1). λ_f = λ_f(μ), h = λ_fμ: [S], (7.18). L = μ^{−1/12}, r(s) = L^{−22}e^{hs}. On the cylinder 𝕋×ℝ ∋ (x,Y): ∇_λ = (λ∂_x,∂_Y), Δ_λ = λ²∂_x²+∂_Y², V_λ[q] = (−∂_Y,λ∂_x)(−Δ_λ)^{−1/2}q, ω(Y) = (1+Y²)^{1/2+α}.

## Statements

**(A) Linear estimate, one period.** Let 1 ≤ S ≤ L^{14}. For the linearization at a reference graph Z of the graph equation [S], (6.2), on [−S,0], with Z = Z^{(1)}+Z^{(2)}, Z^{(1)} = O(L^{−22}) containing only the harmonics ±1, and Z^{(2)}, λ−λ_f, B and the exterior field of size ≤ L^{−28} in C^{m+2}: the solution with zero datum at −S satisfies sup_se^{−hs}‖f(s)‖_{H^m} ≤ L^{C_m}sup_se^{−hs}‖F(s)‖_{H^m}, also with an additional real transport term c_r∂_xf, ‖c_r‖_{H^m} ≤ L^{−P_m}. (Compare [S], Proposition 10.2.)

**(B) Wave without dissipation.** If |λ−λ_f|+|B| ≤ L^{−A₀}, there is a family of exact solutions of the graph equation on [−S,0], S ≤ L^{14}, depending five times differentiably on an amplitude parameter η ∈ [−1,2], which differs from the approximate wave of [S], Lemma 8.1, at amplitude ηr(s), by at most L^{−A₁}r(s).

**(C) Wave with dissipation.** There are c_*, C_* > 0 and for each k numbers K_k, A(k), C_k, independent of α, such that for L ≥ L(k,α): if λ, B, d are smooth on [−S,0], |λ−λ_f|+|B| ≤ L^{−A(k)}, d ≥ 0, sup d ≤ d_*, t₀+∫d ≤ d_* ≤ e^{−K_kL}, and b̃(s) = exp(−(t₀+∫_{−S}^sd)|D_Y|^{2α})b, then there is a smooth W(s,x,Y;η), η ∈ [0,1], even in (x,Y), with W = b̃ for η = 0; |∂_η^i∂^ι(W−b̃)| ≤ C_kr(s)/ω for i+|ι| ≤ k, i ≤ 5;
|∂_η^i∂^ι(W_s+λBYW_x+V_λ[W]·∇_λW+d(−Δ_λ)^αW)| ≤ d_*^{16}r(s);
and for the matrix 𝖠 of the derivatives of V_λ[W] at 0 in the variables (x/λ,Y): 𝖠₁₂ ∈ [c_*,C_*], |𝖠₁₁|+|𝖠₂₁| ≤ C_*r(s), and 𝖠₂₁ ≥ c_*r(s) for η = 1.
*Hint.* Write W = θ_Z+Υ, where θ_Z is transported by the full velocity. The correction Υ satisfies a transport equation along a flow whose derivatives are bounded by e^{CL}.

**(D) Truncation.** Let W(x,Y;η) have the bounds in (C), let η(X) = η₀χ₀(X/ℓ), χ = χ₀(X/𝖫)χ₀(Y/D), D ≤ ℓ ≤ 4D, 𝖫 ≥ D², and G(X,Y) = χW(λX,Y;η(X)). Then in the plane 𝒰G·∇G and (−Δ)^αG differ from χ times the corresponding periodic expressions, evaluated at x = λX, η = η(X), by O(D^{−1}log 𝖫) in C². The derivative of 𝒰G at 0 differs from that of the periodic velocity by the same amount.

**(E) Recursion.** H_j = exp(Γ₁(1+ϖ)^{j−1}), L_j = K₁ϖ log H_j, D_j = H_j^8, S_j = 8 log H_j/h_j, T−(time of insertion of strip j) = 2τL_i^{12}/H_i with i = i(j) the largest index with log H_i ≤ ½log H_j; width at insertion w_j = δ_{j−1}(T)H_j^{−C₃}. The direction of strip j is the image of the direction of strip j−1 at the time of insertion under the linear flow of the strips < j. Then R_j ∈ [H_j^6,H_j^{C₁}] with C₁ independent of ϖ; the total dissipation acting on strip j is ≤ H_j^{−2/5}; on the last S_j units of time the hypotheses of (C) hold; in the frame of strip j the vector tangent to strip j+1 grows by a factor between e^{cL_j} and e^{CL_j}. (Compare [S], Lemma 3.1.)

**(F) Force.** The error of θ_j in the linear flow of the strips < j, the nonlinear part of the older velocity on θ_j, the velocity of the younger strips on θ_j, and the insertion terms are bounded in C^{1,ϵ} by H_j^{−2} (by H_k^{−2} for the pair j < k).
