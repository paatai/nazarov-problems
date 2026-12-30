Curated by Paata Ivanisvili

# N165: hostile audit of the text 8 (exponents above 1 for the growth of the gradient in critical SQG)

**Verdict:** no fatal gap; every proof is correct. Theorem H: VALID WITH FIXES (as printed the statement allows any direction e and is then a trivial consequence of the known lower bound; the proof gives a much better statement, see F1). Theorems B, D, D′, E, E1, E′, E2, S, A, Propositions 1, F, I, Lemma J and Sections 7.1, 7.2, 7.4, (7.6) of target 6: VALID (small fixes F2 to F6). Audited text: n165_8_audit_version.md, md5 f226658b5e009fdebc74d8afaa5f9169.
Started: Wednesday, 30 December 2026, 7:12 AM PT. No other report on this text was opened. Finished: 7:31 AM PT.

## 1. Verdict per theorem

| claim | verdict |
|---|---|
| **Theorem H** (compression M^β, β < 2/3) | **VALID WITH FIXES.** The proof is complete and correct, but the printed statement (also in the text for the sheet) allows *any* unit vector e. In this form it is a two-line consequence of Theorem A of the sheet, even with every β < 1, because of the shear in a thin front (D1). What the proof gives is much more, and new as far as I can see: a pure strain diag(a,−a) at a point of a line of oddness, that is, the compression of a level line in the direction of its normal. The statement has to say this (F1). One definition is missing (F5) |
| Sections 7.1, 7.2, 7.4 and (7.6) of `sqg-gradient-growth-6/constructor_A.md` and their version on the torus | **VALID** |
| **Theorem B** (slowly varying direction: at most M^{1+o(1)}) | **VALID** |
| Theorem E, Corollary E1 | **VALID** |
| Theorem E′ | **VALID** |
| Theorem E2 | **VALID**; the statement should contain the longer time interval that the proof gives (F2), and the loss is not "a power of the logarithm" (F3) |
| **Theorem D**, its Corollary, Theorem D′ | **VALID** (conditional statements; whether the hypotheses can hold with β > 0 is open, as the text says) |
| Theorem S | **VALID**; (b), (c) for asymmetric states are conditional on the existence of the state, as the text says |
| Theorem A, Proposition 1 | **VALID** (statements about the reduced system (LW)) |
| Propositions F, I, Lemma J, (4.3), the growth bound 0.118a in 4.5 | **VALID** |

No fatal gap. No proof has to be changed. No theorem of the text gives a new bound for G(M).

## 2. Table: step, what I checked, result

| step | what I checked | result |
|---|---|---|
| [6], Lemma 7.1 | barriers, monotone iteration, signs of ψ_x, ψ_y, lower bound of ψ_x in the arms, bounds of λ_s | correct |
| [6], Lemma 7.2, Corollary, decay of ψ_y | supersolution in the arms, cut-off in y, ground state formula with W and with ψ_y, combination (7.2), choice of a, exponential weight | correct |
| [6], Lemma 7.4, (7.6) | convexity inequality for v_i, splitting of Θ−F(ψ), antisymmetry of the self-interaction, L^p bound with p = log(1/κ), exponents, continuity in t_*; barriers in (ii), (iii); external flow ψ_e | correct |
| Thm H, Steps 1, 2 | preserved symmetries, ψ_g, coercivity with walls, energy and Casimir on the torus, choice of Y, tube | correct |
| Thm H, Steps 3, 4 | datum, sign of Θ_in, travel time (3.7), signs of the moving cut-offs, (3.8), (3.9) | correct with F5 |
| Thm H, Step 5 | splitting ζ = ζ^c+ζ^t, (3.10), the four terms of I_j', bracket Cnr/r₀, m_j² ≤ Cr₀bI_j, X₀ = (κb²)^{1/3}, iteration, (3.11) | correct |
| Thm H, Steps 6, 7 | fluxes through all sides of 𝓡(t), overlap of y_+ and y_−, (H1), (H2), α(t), hypotheses of E2 for R₀ = X, exponents | correct; statement F1 |
| Thm E | (F1)–(F4), symmetrization, three kinds of pairs, cut-offs, viscosity, strain at O | correct |
| Cor. E1 | (ii) at smaller scales (monotonicity of q(p,s) in p ≤ s/2), geometric series of times, last scale | correct |
| Thm E′ | (W2), (3.5), core, signs at the sides, bracket in step 3, arms, viscosity, sum, wall velocity | correct |
| Thm E2 | functional with constant weight on the incoming arm, average, choice of 𝒥, functional of Theorem E with A(t), number of steps, final ρ | correct; F2, F3 |
| Thm D, Cor., D′ | (3.2), fluxes, perimeter estimate, logarithm, lower bound, scaling to period 2π, three ranges of the jump length in D′ | correct |
| Thm B | (2.2), (2.3), four ranges of the distance, last step | correct |
| Thm A, Prop. 1 | closure, characteristics, three shock times, minimum of h, expansion for thin fronts | correct |
| Thm S | iteration, identity (3.14), cut-off argument near the wall and at infinity | correct |
| Prop. F, (4.3), Prop. I, Lemma J, bound 0.118a | recomputed | correct |
| [6], Proposition 7.3 (version with weights) and everything after (7.6) | not used by Theorem H (Step 2 has its own version on the torus, which was checked) | not judged |
| Section 4 otherwise, numerics of the author | read, not checked | not judged |

## 3. Issues

**Fatal:** none.

**To be fixed**

**F1. Theorem H: the statement must fix the direction e and the kind of the point z** (Section 3d; Claims; point (3) of the status; Theorem [H] in Section 7). Reason: D1. *Replacement:*
"**Theorem H.** For every ε ∈ (0,1/40) and all small κ there are a torus and a smooth Θ₀ on it with |Θ₀| ≤ 1 and ‖∇Θ₀‖_∞ ≤ κ^{−ε} such that the solution of (SQG_κ) satisfies one of the following.
(A) At some time t ≤ κ^{−ε} there is a point z with |∇Θ(z,t)| = ‖∇Θ(t)‖_∞ and −e·∂_eu(z,t) ≥ κ^{−2/3+4ε} for e = ∇Θ(z,t)/|∇Θ(z,t)|.
(B) There are a straight line ℓ with normal e, on which Θ = 0 and u·e = 0 for all times, a number ρ ≤ κ^{2/3−ε} and a time interval I' ⊂ [0,κ^{−ε}] of length ≥ log(1/κ)·ρ/κ^ε, such that for every t ∈ I' there is a point z ∈ ℓ with ∇u(z,t) = diag(a,−a) in the directions of ℓ and e, a ≥ κ^{−2/3+4ε}. (If ∇Θ(z,t) ≠ 0, it is parallel to e.)
In both cases the level line of Θ through z is compressed in the direction of its normal at the rate ≥ κ^{−2/3+4ε}. In the normalization κ = 1 the rate is ≥ M^β‖∇θ₀‖_∞, for every β < 2/3 and arbitrarily large M."
*Remark to be added:* "The condition on e is essential. For an arbitrary unit vector e the shear in a thin front gives max_{z,e}(−e·∂_eu) ≥ c‖∇Θ(t)‖_∞/log(1/κ), and then Theorem A of the sheet would give every β < 1." *What changes in the proof:* case (A) is the case ‖∇Θ‖_∞ > κ^{−2} of the a priori bound (Proposition 4 gives exactly this direction); in the conclusion add: u₁^♯ is even in y, so ∂_yu₁^♯ = 0 on the wall, and ∂_xu₂^♯ = 0; the time interval is the one of Theorem E2 in the form F2, with Λ₀ ≥ ½log(1/κ).
*For the sheet:* "[H] For every β < 2/3 there are arbitrarily large M and smooth periodic data with ‖θ₀‖_∞ ≤ M such that at some time the velocity compresses a level line of θ in the direction of its normal e at a rate −e·∂_eu ≥ M^β‖∇θ₀‖_∞, either at a point where |∇θ| is largest, or at a point of a line of oddness of θ, where ∇u is a pure strain." Replace "So the strain can grow by a power of M; for an exponent above 1 this is necessary" by "For an exponent above 1 such a compression is necessary at the points where |∇θ| is largest; in case of a line of oddness Theorem [H] does not give it there."

**F2. Theorem E2: the time interval.** The statement has |I'| ≥ h₀/b, but ρ may be as large as h₀K^{C log Λ₀}; so it does not contain the claim "for a time long compared with 1/strain" (status, point (3); Remark 2 after Theorem H). The proof gives it: I' = I_{R_n} is the second half of an interval of length 66Λ₀R_n/b, and ρ ≤ R_n/8. *Replace* "|I'| ≥ h₀/b" *by* "|I'| ≥ 200Λ₀ρ/b" (in the statement, in Claims) and add at the end of the proof: "Here |I_{R_n}| ≥ 33Λ₀R_n/b ≥ 264Λ₀ρ/b."

**F3. "Up to powers of the logarithm".** In Theorem E2 the loss is K^{C log Λ₀}, K = C(Λ₀+E_*/b)^C, Λ₀ = 2+log(R₀/h₀), that is exp(C(log log(R₀/h₀))²) for E_* ≤ Λ₀^Cb; this is more than every power of log(R₀/h₀). *Replace* "up to powers of log(R₀/h₀)" (status, point (3)) and "up to powers of $\log(R_0/h_0)$" (text for the sheet) *by* "up to a factor exp(C(log log(R₀/h₀))²)". (For Corollary E1 "powers of the logarithm" is right.)

**F4. The word "strain", and one sentence of the present sheet.** The sheet says that an exponent above 1 "needs a time at which ‖∇u‖_∞ exceeds ‖∇θ₀‖_∞ by a power of M". By D1 this happens already in Theorem A of the sheet (‖∇u‖_∞ ≥ c‖∇Θ‖_∞/log(1/κ)), so the sentence is true but empty. *Replacement for the sheet:* "This needs a time at which the velocity compresses the level lines at a point of largest gradient, −e·∂_eu with e = ∇θ/|∇θ|, faster than ‖∇θ₀‖_∞ times a power of M. (‖∇u‖_∞ itself is always large in a thin front, because of the shear along the front.)" In the text: status, point (3), replace "So the strain does not stay comparable with the initial gradient" by "So the compression of level lines does not stay comparable with the initial gradient".

**F5. Theorem H, Step 3: χ₁ is not defined.** With the χ₁ of [6] (χ₁ = 1 for |s| ≤ ¼) the plateau of η₀ would end at x = L/16, and the claim in Step 4 ("where η₀ < b, 0 < x ≤ L/4, …, |ψ_g| ≤ q₀") would be false. *Add:* "χ₁ smooth, non-increasing, χ₁(s) = 1 for s ≤ 1, = 0 for s ≥ 2 (as in Section 3c)"; then η₀ = b for x_p ≤ x ≤ L/4 near the axes, and η₀ = 0 for x ≥ L/2.

**F6. Credit for Theorem B.** A qualitative predecessor is not cited: N. Ju, Geometric constrains for global regularity of 2D quasi-geostrophic flows, J. Differential Equations (2006), DOI 10.1016/j.jde.2006.03.010, Theorem 3.2: for the critical dissipative equation there is no blow-up if |ξ(x+y,t)−ξ(x,t)| ≤ K|y| for |y| ≤ ρ and |∇^⊥θ(x,t)| ≥ Ω, together with a bound for ∇×ξ (I read the statement, not the proof). *Add to Section 5 and to the text for the sheet:* "That a Lipschitz direction field of ∇^⊥θ in the region of large gradient excludes singularities of the critical dissipative equation was proved by Ju (2006, Theorem 3.2), after Constantin and Fefferman for the Navier–Stokes equations; Theorem B is a quantitative version with the size of the gradient in terms of M and K."

**Cosmetic**

C1. Step 3 of Theorem H: "(after Y_w and T_*)" should read "(after Y_w; T_* is fixed together with r₀ in Step 4)", because T_* = 4(𝔱(y_*)+L) contains r₀.
C2. Step 4: the set {|ψ_g| ≤ 2q₁} also contains a neighbourhood of the line x = πL; add "in |x| ≤ πL/2".
C3. Step 4, (3.9): the comparison starts at t = T_s with ζ ≤ κ𝒦 and not with 0; add the constant κ𝒦 to Z_i.
C4. Step 5: "the rest is ≤ κ𝒦I_{j+2}" should be "≤ κ𝒦I_{j+2}+κ^9", since g_* = 1 only for x ≤ r₀ (then (3.10) is used).
C5. Claims, Theorem E: the bound for the strain needs a ≤ L²/32, as in Section 3b.
C6. Proposition I: if F has flat pieces, Φ has corners; add "for almost every t, with any choice of Φ' at a corner" (on a level set of positive measure Θ_t = 0, ∇Θ = 0, so ΛΘ = 0 almost everywhere).
C7. Text for the sheet, "Consequence" of [F]: "there are solutions" should be "there are smooth periodic solutions"; in the last brackets of [H] the version with m instead of m²/A also needs x₁ ≤ mρ/A and V ≤ ρ (Theorem D′).
C8. The number n of steps in Lemma 7.4 (i) need not be increased for the a priori bound κ^{−2}: cb³κ⁴ > κ^{4.8} holds for ε < 0.26.

## 4. The points that decide the validity, own derivations

**D0. Sections 7.1, 7.2, 7.4 and (7.6) of `sqg-gradient-growth-6/constructor_A.md` ("[6]") and their use on the torus (Step 2 of Theorem H): checked line by line, correct.** Notes of my derivation.
(a) *Lemma 7.1.* The lower barrier is Λ^{-1}1_A ≥ c₁C₀ on A (heat kernel at times ~ C₀², a quarter disc of radius C₀/2 lies in A for every point of A). Monotonicity: ∂_yψ⁰ = Λ^{-1}(2δ_{y=0}) ≥ 0 on D, ∂_xψ⁰ has the source 2sgn(y)δ_{x=0} in the class (even about x = 0, odd about πL/2, odd in y), both kernels are positive. ψ_x ≥ c log min(y,L): ∫₀^{C₀}Vψ_x dx' = F(ψ(C₀,y')) = 1 for y' ≥ C₀.
(b) *Lemma 7.2.* (Λ−V)|ψ| = F(ψ)−Vψ−O(e^{−c log²L}) and, for the odd extension of τ|ψ_x|, (Λ−V)H = ∫K[τ(x)E(z')−H(z')]dz' ≥ c'log L·1_{x≤C₀}−(log L)^C/L; so h is a strict supersolution in the arms. The two Hardy type inequalities combine to (7.2); on B₀ the ground state representation with ψ_y and k, ψ_yψ_y' ≥ 𝒦^{-1}dd' gives the bound for f−aψ_y; e^{Y₀/L} = e^{log⁴L} is of type 𝒦. ψ_y ∈ L² because ∫ψ_y dy ≤ CL and ψ_y ≤ C log L.
(c) *Torus version.* The localization error is ½∬KΣ(φ_j−φ_j')²ff' ≤ (C/Y_w)‖f‖²; the constants in Lemma 7.2 do not depend on Y_w, so Y_w can be taken larger than all of them. Near the wall φ_wf is odd in y' and ψ_{y'} is even, so a = 0. 𝒜 = ∫Φ(Θ)−½∫ΘΛ^{-1}Θ+∫𝓕(ψ_g^Y)−½∫θ^YΛ^{-1}θ^Y+O(κ^8); the last two integrals do not depend on Y up to O(κ^8), because 𝓕 is even and ψ_g is independent of y up to O(κ^{10}) near |y| = Y_w/2. −κ∫Φ'(Θ)ΛΘ ≤ −κ∫ΛΦ(Θ) = 0 for the convex Φ, so only κ∫Θ² remains.
(d) *Lemma 7.4 (i).* With ‖∇Θ‖ ≤ κ^{−2} the disc has the radius bκ²/2 and one needs cb³κ⁴ > κ^{4.8}, i.e. 3ε < 0.8: true, no change of n is needed. Exponents: δ^{2/3} = κ^{2ε/9} ≤ κ^{ε/5}/𝒦. The part (v_i^−−(n+5)b)_+ lives in {ψ < −1/4} for t < t_*, so it is separated from {ψ ≥ 5/8}.

**D1. Theorem H: what the proof gives, and what the printed statement says.**
*The proof is correct* (Steps 1 to 7 checked line by line, together with Theorems E′ and E2, see D2). *But the printed statement is much weaker than what is proved, and as printed it follows in two lines from the known lower bound for the gradient, even with 1 in place of 2/3.* The statement asks only for a point z and *some* unit vector e with −e·∂_eu(z,t) ≥ κ^{−2/3+4ε}. Let S be the symmetric part of ∇u; its eigenvalues are ±s(z), and s(z) = max_e(−e·∂_eu(z)). With ψ = Λ^{-1}Θ: S₁₁ = −ψ_{xy}, S₁₂ = ½(ψ_{xx}−ψ_{yy}), so in Fourier variables
|ξ|⁴ψ̂ = 4ξ₁ξ₂Ŝ₁₁+2(ξ₂²−ξ₁²)Ŝ₁₂, (∇Θ)^ = iξ|ξ|^{−3}[4ξ₁ξ₂Ŝ₁₁+2(ξ₂²−ξ₁²)Ŝ₁₂].
This is a singular integral operator of order 0, hence ‖∇Θ‖_∞ ≤ C(1+log(higher norms))·sup s. So *every* solution with ‖∇Θ(t)‖_∞ ≥ κ^{−1+3ε} (Theorem 4 of [6], or the published theorem with all α < 1) has at the same time a point with s ≥ cκ^{−1+3ε}/log(1/κ). The reason is the shear along a thin front: for u = (0,v(x)) the vector e at 45° to the front gives −e·∂_eu = |v'|/2. Example: for the front Θ = (2b/π)arctan(x/h) (the front in Theorem A of the sheet) ∂_xu₂ = −ΛΘ = −(2b/π)x/(x²+h²), so max_{z,e}(−e·∂_eu) = b/(2πh) = ¼·max|∇Θ|. The author says in Proposition 4 of [6] himself that "the shear does not count".
*What the proof gives is not trivial:* the point z lies on the wall y = Y_w, a line of oddness, so Θ = 0 and u₂ = 0 on this line and ∂_yu₁ = 0 there; ∇u(z) = diag(a,−a) with a ≥ κ^{−2/3+2ε}, a pure strain without shear, and e = (0,1) is the normal of the level line {Θ = 0} through z, so it is the direction of ∇Θ(z) if ∇Θ(z) ≠ 0. This has to be in the statement (F1).

**D2. Theorems E, E1, E′, E2.** All four facts (F1)–(F4) and all steps were recomputed.
(F1) (∂_x+∂_{x'})G = π^{−1}(x+x')(r_x^{−3}−r_{xy}^{−3}) ≥ 0. (F2) −V part: U₁ = (2/π)arsinh(x/y), −U₂ = (2/π)arsinh(y/x), least value of the sum at x = y: 1.122; the part |z'| > R is ≤ 1.43·(π/2)(x+y)/R ≤ 0.398. (F3) arc integral ≤ 2.86xy/R² ≤ 0.0224.
*The deciding step* is the bound without any smallness of the deficit in the core: ∫DW[D]·e = ½∬D D'K_s ≤ ½∬D(z)1(z')K_s = ½∫D(U·e+(F3)), because K_s ≥ 0 and D' ≤ 1. So the self-interaction of the deficit takes at most half of the main term, and 0.36−0.015 remains. This is right.
*E′:* the flux terms with χ₁'(y/X) have the bracket 7χ+(1−χ)−8 = 6χ−7 < 0 for x ≤ 2X and −7χ₁(8x/R₀) ≤ 0 for x ≥ 2X. (3.5) holds with p = 2+log⁺(R₀²/∫f) and C_* large. In step 7 the kernel V₁((ρ,0),·) is ≥ 0.54/ρ² on B (I computed the minimum; the text needs 0.17), |B| = 0.196ρ².
*E2:* the number of halvings of log(R_k/h_k) is ≤ C log Λ₀; at the end R_n ≥ 1280h_n gives ρ = (20h_nR_n)^{1/2} ≤ R_n/8. *The proof gives more than the statement:* I' = I_{R_n} has the length 33Λ₀R_n/b ≥ 264Λ₀ρ/b, whereas the statement has only |I'| ≥ h₀/b, which can be much shorter than ρ/b (F2).

**D3. Theorems D, D′, corollary.** Flux through y = η±r(t): (u₂−u₁η_x−η_t−r') has the right sign by (i) with s = ±r(t) ∈ [r₀,ρ]; through x = x₁ there is none because ζ = (m−Θ)₊ = 0 there; through x = 0 none because u₁ = 0. −∫_BΛζ ≤ ½∫min(2A,N_*|v|)min(P|v|,4rx₁)k(v)dv ≤ Aℓ(P+2x₁). Lower bound ρm²/(2N_*). Hence (3.1). For D′ the antisymmetric pairs inside B cancel, and (iii) bounds the values outside; the three ranges of |v| give CmP, CmPℓ+Cmrℓ, Cmr (the last one uses x₁ ≤ mρ/A). The scaling in the Corollary is right (θ = κ^{−1}Θ(ax,at/κ), a = P₀/2π).

**D4. Theorem B.** With e = ∇θ/N at a maximum point: ½d⁺N²/dt ≤ N²S−½D, D ≥ c₁N³/M. The four parts of the integral for S are ≤ C√(ρD), CKM(1+log(r₁/ρ))+CkN₀, kN₀log(r₁/ρ), CKM; KM = kN₀. On the set |∇θ| ≥ kN₀ of the annulus |ξ−e| ≤ ½ gives e·ξ ≥ 7/8, so |∇θ| ≤ (8/7)∂_eθ and the integral of ∂_eθ/|y| over the annulus can be integrated by parts. N³/M beats N²kN₀Lg for N > C'kMN₀Lg. Correct.

**D5. Theorem A, Proposition 1.** Recomputed: arcsine integral π log(h/2); φ_t+(v−2A/π)φ_y = −V_y; p' = (2A/π)p²−V_yp−V_yy; the three shock times; r' = −r² for V = V(t). Correct.

**D6. Theorem S, Propositions F, I, Lemma J, (4.3).** (S a) ψ_− = 𝒢1_{D_K} ≤ ψ_{n} ≤ ψ₀, monotone iteration; 𝒢 preserves "non-decreasing in x and y" because ∂_x of the odd extension is a non-negative measure for y > 0. Scaling JF(ψ_q/q) and the strain sJ²/q: correct. (S b) expansion of the square, Schur test with v: correct. (S c) the operator g ↦ 𝒢_H(Vg) has norm ≤ 1 in L²(V dz) by (b), so k ∈ L²(V dz); Re μ∫Vg k̄ χ = ½∫V|k|²u_s·∇χ; the wall part is a(2^{−j})·j log j, which tends to 0 along a subsequence because Σa(2^{−j}) < ∞ and Σ1/(j log j) = ∞; 𝓔(g) = 0 forces g = cv, excluded by ∫Vv² = ∞. Correct. (F) kernel y'/(π|z'−(x,0)|³); the connectedness argument for the point that stays is right. (4.3) (∂_y+∂_{y'})G_H = (y+y')/(π|z−z̄'|³), positive definite. (I) the three terms were recomputed; at corners of Φ (flat pieces of F) the identity holds for almost every t, because Θ_t = 0, ∇Θ = 0 and hence ΛΘ = 0 almost everywhere on a level set of positive measure. (J) D(Θ,p) ≥ ∫_{−p₁}^p(F−Θ) ≥ cp₁/4, measure 4J|I|/(cp₁) < p₂|I|. Correct.

## 5. Tests

`code_n165_8_hostile/kernel_facts.py` (output `out_kernel_facts.txt`); it decides nothing, all steps were checked by hand.
1. (F1): the closed formula for K_s agrees with a difference quotient of G (relative error 10^{−7}); K_s > 0 in 200000 random pairs.
2. The deciding inequality ½∬DD'K_s ≤ ½∫D(z)∫_{Q_R}K_s(z,z')dz'dz for 400 random functions 0 ≤ D ≤ 1 in |z| ≤ R/8 (random sets, discs, layers along the axes, random values): largest quotient 0.54.
3. Step 7 of Theorem E′: min over B of ρ²V₁((ρ,0),·) = 0.541 (the text uses 0.17), |B| = 0.196ρ².
4. Shear of an arctan front: max_{z,e}(−e·∂_eu)/max|∇Θ| = 0.2500, as in D1.

## 6. Order of the constants

*Theorem H.* Order: ε → F, C₀, L = 𝓛³ → Y_w (larger than all constants of Lemma 7.2 and of the decay of ψ_y, times 𝓛) → r₀ together with T_* = 4(𝔱(y_*)+L) (ηT_* ≤ 1; possible because the constant in 𝔱(y_*) ≤ 𝒦°(Y_w+log(1/r₀)) does not depend on r₀) → x_w → x_p → κ small. All these lengths are of type 1/𝒦 = κ^{o(1)}, so each finite power of them is absorbed by κ^{ε/100}. The number of steps n = ⌈60/ε⌉ is fixed before κ. X₀ = (κb²)^{1/3} balances κ²b³X₀^{−2} and κbX₀; both are κ^{4/3}b^{5/3}. Exponents: ∫ζ ≤ κ^{2/3}b^{4/3}, a ≤ κ^{2/3}b^{1/3}, h₀ = κ^{2/3}b^{−2/3}, compression b/ρ = κ^{−2/3}b^{5/3}, all up to 𝒦. Correct.
*Theorem E:* ε₀ absolute, then C. *E′:* k₀, then C_*, then c₀, then 𝓛 ≥ C. *E2:* K₃, then K₂ ≥ (1280K₃)², then K. No circle.
*Theorem B:* c₁ (Constantin–Vicol), then c₂ with C'c₂ ≤ c₁/8, then C'. *Theorem D:* C₀ absolute. *Theorem S:* no small constants.

## 7. What each theorem says about the printed question; what is worth a place on the sheet

**The printed question** (KNV 2007): how sharp is ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞exp exp{C‖θ₀‖_∞}; on the sheet: what is the growth of G(M)? Known: c_αM^α ≤ G(M) ≤ Ce^{CM} for every α < 1. *No theorem of this text improves either bound.* The text concerns one question of the list "What remains open": is there a lower bound with an exponent larger than 1?
- *Theorem H* (in the form F1): no bound for G. It shows that a compression ≫ ‖∇θ₀‖_∞, by a power M^β with β < 2/3, can be produced by the flow itself. This removes the reason why all earlier constructions stop at the exponent 1. But in the example the compressed level line is {Θ = 0} on a line of oddness; whether such a compression occurs at the points of largest gradient (which is what is necessary for an exponent above 1) is not shown.
- *Theorem D, Corollary, D′:* a conditional lower bound: a lasting saddle of strain M^β‖∇θ₀‖_∞ on a line of oddness, with a value M^{−μ} on the fluid in front of it, gives limsup log G/log M ≥ 1+β−μ. It says exactly what is missing after Theorem H.
- *Theorem B:* a conditional upper bound: M^{1+o(1)} for solutions whose direction of ∇θ varies slowly near the points of largest gradient. It says where an example with an exponent above 1 has to look different. It is no bound for G.
- *Theorems E, E1, E′, E2:* local theorems (a front of height b that runs into a wall makes the strain b/h₀); for the question they matter only through Theorem H.
- *Theorem S, Theorem A, Propositions F, I, Lemma J:* statements about steady states, about the linearized equation, about a reduced system, and identities. They give nothing for G; they are material for the next attempt.

**Worth a place on the sheet:** (1) Theorem D with its consequence, with the proof in brief (text [F] of Section 7 with C7); (2) Theorem B in two or three lines (text [G] with F6); (3) Theorem H in the corrected form F1 with six lines on the mechanism, as a remark on the open question about exponents above 1, not as progress on the size of G; (4) the correction F4 of the present sentence on ‖∇u‖_∞. **Not on the sheet:** E, E1, E′, E2 (one sentence inside the mechanism of H is enough), S, A, F, I, J and Section 4; they belong to the record of the target or to a paper.

## 8. Novelty and credit

Three searches (lower bounds and growth of the gradient for the critical equation; fronts that hit a symmetry axis, and geometric conditions on the direction of ∇θ; saddle-shaped solutions of Λψ = F(ψ)). Nothing found that contains Theorem D, E, E′, E2 or H, or a power of M for a compression. Theorem B has the qualitative predecessor of Ju (F6), besides Constantin–Majda–Tabak and Constantin–Vicol, which the text cites. The tools of Theorem H (monotone iteration for Λψ = F(ψ), energy–Casimir functional, nested cut-offs, impulse with antisymmetric self-interaction) come from [6] and from the two papers of the sheet. The inequality K_s ≥ 0 (F1 of Section 3b) and its use without smallness look new; the general setting (flows odd in both variables, integral of xy|z|^{−5}Θ) is standard, as the text says. For Theorem S (a): saddle-shaped solutions for bistable nonlinearities are due to E. Cinti (Ann. Sc. Norm. Super. Pisa 2013); [6] cites this, the present text does not; add it if Theorem S is used elsewhere. This was a short search. I read of the paper of Ju only the statement of Theorem 3.2 and its introduction.

## Log
- 7:12 AM PT skeleton saved, md5 of the text checked
- 7:12 AM PT brief read; claims and ledger of the text read
- 7:13 AM PT Theorems H, E, E', E2: statements and proofs read once
- 7:16 AM PT [6]: Lemmas 7.1, 7.2, 7.4, formula (7.6) and the torus version (Theorem H, Steps 1 and 2) checked line by line: correct. D0 saved
- 7:23 AM PT Theorem H, Steps 3 to 7: every line confirmed; main objection found: the printed statement allows any unit vector e and is then trivial (shear); the proof gives a pure strain on a line of oddness. D1 saved
- 7:24 AM PT Theorems E, E1, E', E2, D, D', corollary, B, A, Proposition 1: every line confirmed; the statement of E2 has a too short time interval. D2 to D5 saved
- 7:26 AM PT Theorem S, Propositions F and I, Lemma J, (4.3): every line confirmed. D6 saved. Next: the sheet
- 7:29 AM PT Section 1 and F1 saved; bound 0.118a in Section 4.5 recomputed (correct); Proposition 4 of [6] checked
- 7:29 AM PT Section 3 complete (F1 to F5, C1 to C8)
- 7:29 AM PT Section 2 saved
- 7:30 AM PT Sections 5 and 6 saved
- 7:30 AM PT literature: two searches; found a predecessor of Theorem B that the text does not cite (N. Ju 2006, Lipschitz direction field, critical dissipative equation)
- 7:30 AM PT F6, Sections 7 and 8, verdict line saved
- 7:31 AM PT third search (saddle-shaped solutions) made; proofread completely; report finished
