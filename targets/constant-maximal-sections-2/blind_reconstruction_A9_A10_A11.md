Curated by Paata Ivanisvili

# N110, blind reconstruction of A9 (Theorem 39, Corollary 40, Proposition 41), A10 (Theorems 43, 44, Corollary 45), A11 (Theorem 47, Proposition 48)

Started 2026-12-30 02:19 PST, last saved 2026-12-30 02:39 PST. Statements: blind_inputs/n110_A9_blind_statements.md (md5 7e318d61aa338c6ab9713cd453b48e50), n110_A10_blind_statements.md (md5 fe45fabd8bd8f9240727350765686a06), n110_A11_blind_statements.md (md5 b46b0a01ff4b75804d5241fb6bad4bd0).

| Statement | Verdict | Level |
|---|---|---|
| A9, Theorem 39 (Sp(3), F_4 on a subspace E) | PROVED (section A9.1; uses the F = 0 formulas of the permitted folder) | 1 |
| A9, Corollary 40 (cohomogeneity one on S(E)) | PROVED (section A9.2, from Theorem 39 and Corollary 28) | 1 |
| A9, Proposition 41 (the largest section is unique, s is continuous and odd) | PROVED (section A9.3) | 1 |
| A10, Theorem 43 (rate of kappa_L and rho_*) | PROVED (section A10.4) | 1 |
| A10, Theorem 44 (normal families of solutions) | PROVED (section A10.3) | 1 |
| A10, Corollary 45 (distance to polynomials) | PROVED (section A10.5) | 1 |
| A11, Theorem 47 (conditional rigidity for smooth bodies) | PROVED (section A11.1), conditional as stated | 1 |
| A11, Proposition 48 (kappa_L tends to 0) | PROVED (section A11.2) | 1 |

## Main ideas (A9)

* **Theorem 39.** The section formula, the linear relation and P_K − A_K at q of the case F = 0 hold with the measure dη on the arc replaced by dμ = dy dη on Ω = {(y,η)}, y ∈ F: all of them are linear in the slices K_y, and the remainders are dominated uniformly, also for small slices. For Sp(3) the final inequality uses only inequalities that hold slice by slice, so it carries over.
* For F_4 the final inequality contains products of moments (the position τ of the largest section is common to all slices). For arbitrary families of slices of different size it is *false*. So the convexity of K in the directions of F has to be used: √z is a concave function of (y,η) on the convex set Ω, hence p ↦ ∫z^{p/2}dμ/Γ(p+1) is log-concave (Borell), and this replaces the bounds with max z.
* **Corollary 40** follows from Theorem 39 and Corollary 28 of `constructor_A5.md`. **Proposition 41:** if the maximum is attained twice, K contains a cylinder (equality in Brunn–Minkowski), which contradicts that the surface area measure is absolutely continuous.

## Main ideas (A10, A11)

* **A10.** V_{φ∘G}(c) = V_φ(Gc) also for complex rotations G. Main step (Proposition A below): if V_{φ∘G} is bounded for the complex rotations with "angle" < ρ, then M_φ(t) ≤ C(t,ρ,d)(sup|φ| + bound), t < ρ. Proof by contradiction: at a suitable radius a sequence of counterexamples, rescaled at a point of maximum modulus, converges to e^{iζ}Ψ(y), and a Fourier transform of Ψ² ≠ 0 gives a lower bound of V. For polynomials of degree L, V_p is a polynomial of degree 2L, so osc V_p ≤ e^{−2ρL} stays small in complex directions up to ρ; this is the factor 2 in Theorem 43.
* **A11, Theorem 47:** interpolation between C⁰ and C^k and truncation of the odd part at a degree L that is a small negative power of sup|h_K − 1|. **Proposition 48:** a fixed φ_0 ∈ 𝒪_3 plus waves of high frequency whose energy fills the gap c − V_{φ_0}; only the Riemann–Lebesgue lemma is needed, uniformly in u.

## A9.1 Theorem 39: PROVED

**Sources.** [C1]–[C5] = `constructor_A.md`, …, `constructor_A5.md` of `targets/maximal-sections-cartan` (F = 0). m = 4 for Sp(3), m = 8 for F_4, dim E = 3m+2, n = dim E − 1 = 3m+1. Notation of [C3], [C4], [C5]: q = diag(1,0,−1)/√2, q' = diag(−1,2,−1)/√6, D = span(q,q'), D⁺ = {ξq+ηq' : ξ > √3|η|} (the open Weyl chamber), u_ε = cos ε q + sin ε q', 𝖥(x) = √6 tr x³, s = 𝖥(u), 𝖥(u_ε) = −sin 3ε, ℓ_m the functional (1.1) of [C1] (a combination of derivatives of order ≤ m at s = 0, ℓ_m(1) = 1).

### 1. Slices

Let F_K be the interior of the projection of K to F and K_y = {x ∈ E : (x,y) ∈ K}, y ∈ F_K. (If F = 0, F_K is one point with mass 1.) K_y is a G-invariant convex body in E, and 0 ∈ int K_y, because G has no fixed vector ≠ 0. By [C3, Lemma 15] the intersection of K_y with the closed chamber is {η_−(y) ≤ η ≤ η_+(y), √3|η| ≤ ξ ≤ ξ(y,η)}, |∂_ηξ| ≤ 1/√3, and z := ξ(y,η)² − 3η² vanishes at η_±(y) and is positive between them. Put

Ω = {(y,η) : y ∈ F_K, η_−(y) < η < η_+(y)}, dμ = dy dη; ' = ∂_η, Λ = ξξ' + η = z'/2 + 4η.

By Fubini's theorem, for u ∈ S(E), with A(u,t) = vol_{d−1}(K ∩ {⟨x,u⟩ = t}), A_K(u) = A(u,0),

(1.1) A(u,t) = ∫_{F_K} A_{K_y}(u,t) dy, P_K(u) = ∫_{F_K} P_{K_y}(u) dy

(the slice of K|u^⊥ over y is K_y|u^⊥).

### 2. c_2 − c_1 = (P_K − A_K)(q)

Since −q ∈ Gq, every A_{K_y}(q,·) is even, so A(q,·) is even; by the Brunn–Minkowski theorem A(q,·)^{1/(d−1)} is concave on its support. So M_K(q) = A_K(q), and

(2.1) c_2 − c_1 = (P_K − A_K)(q) = ∫_{F_K}(P_{K_y} − A_{K_y})(q) dy.

### 3. The linear relation c_2 − c_1 = −ℓ_m(N), N := M_K − A_K on S(E)

*Step 1.* Let (N_E,N_F) be the outer normal of K at (x,y) ∈ ∂K. For u ∈ S(E) Cauchy's formula and the divergence theorem in the two halves K ∩ {±⟨x,u⟩ > 0} give P_K(u) = ½∫_{∂K}|⟨N_E,u⟩|, A_K(u) = ½∫_{∂K} sgn⟨x,u⟩⟨N_E,u⟩. For a smooth even χ on S(E) let f(x) = ∫_{S(E)}|⟨u,x⟩|χ(u)dσ(u), x ∈ E. Then ∇f(x) = ∫ sgn⟨u,x⟩u χ dσ, and by Fubini

(3.1) ∫_{S(E)} χ (P_K − A_K) dσ = ½∫_{∂K}[f(N_E) − ⟨∇f(x),N_E⟩] dℋ^{d−1}.

*Step 2.* For almost every point of ∂K, x is regular (the x with a double eigenvalue form a set of codimension m+1 ≥ 2 in E), and we may assume x ∈ D⁺. As (gx,y) ∈ K, ⟨gx,N_E⟩ ≤ ⟨x,N_E⟩ for all g ∈ G; so N_E is orthogonal to the orbit Gx at x, that is N_E ∈ D, and ⟨wx,N_E⟩ ≤ ⟨x,N_E⟩ for w in the Weyl group, that is N_E is in the closed chamber. Let f_1 be the G-invariant function with f_1(x) = ⟨x,q⟩ on the closed chamber (even, Lipschitz, 1-homogeneous, smooth at regular points). So f_1(N_E) = ⟨q,N_E⟩ = ⟨∇f_1(x),N_E⟩ almost everywhere on ∂K.

*Step 3.* For 0 < ϱ < 1 let χ_ϱ = Σ_i ϱ^{6i}ĉ_{6i}^{−1}⟨f_1,Ĥ_{2i}⟩Ĥ_{2i} ([C1, Section 3]); it is smooth, and its transform f_ϱ is the Poisson integral of f_1|_{S(E)}. For ϱ → 1: f_ϱ → f_1 uniformly on S(E), ∇f_ϱ is bounded uniformly in ϱ and converges to ∇f_1 at regular points. So (3.1) and Step 2 give ∫χ_ϱ(P_K − A_K)dσ → 0. By [C1, Lemma 2] ĉ_{6i}^{−1}⟨f_1,Ĥ_{2i}⟩ = C ℓ_m(Ĥ_{2i}), C > 0. As P_K = c_2 on S(E),

Σ_i ϱ^{6i} ℓ_m(Ĥ_{2i}) ⟨c_2 − A_K, Ĥ_{2i}⟩ → 0 (ϱ → 1).

*Step 4.* A_K(u) = n^{−1}∫_{S(E)∩u^⊥} ρ̄, ρ̄ = ∫_{F_K}ρ_y^n dy, ρ_y the radial function of K_y. By Step 2 the angle between x and the normal of K_y is ≤ π/3, so |∇ρ_y| ≤ √3ρ_y and ρ̄ is Lipschitz. As in [C2, Lemma 8] A_K|_{S(E)} ∈ H^{1+3m/2}_inv, and ℓ_m is continuous on the even functions of this space ([C1, Section 4]), which near s = 0 are of class C^m in s. So the series converges absolutely for ϱ = 1, and ℓ_m(c_2 − A_K) = 0. With A_K = c_1 − N and ℓ_m(1) = 1 this is

(3.2) c_2 − c_1 = −ℓ_m(N). ∎

### 4. Sections near q: the formulas of [C4], [C5] with dμ

Let e = m/2 − 1 (e = 1 for m = 4, e = 3 for m = 8). The section formula ([C4, Prop. 21], [C5, Prop. 28]) for an invariant convex body in E is an integral over its arc of a kernel that does not depend on the body. With (1.1), for u = u_ε,

(4.1) A(u_ε,t) = C(ab(a+b))^{1−m} ∫_Ω dμ ∫_0^{z/2} p^m ∫_0^a∫_0^b W^e (p−k)_+^e dx dx̃ dp, k = (T+2ℓx)(T−2ℓx̃)/(x+x̃)²,

ℓ = √(3/2) η, T = t + 2η sin ε, W = xx̃(a−x)(a+x̃)(b+x)(b−x̃), a,b → 1/√2 for ε → 0. Write (p−k)_+^e = (p−k)^e + (k−p)_+^e (e is odd).

*The part (p−k)^e* gives exactly the polynomial terms of [C4, Lemma 22] and [C5, Lemma 29]; they are polynomials in z, η, t, sin ε under the integral ∫dμ.

*The part (k−p)_+^e.* K is bounded, so p, |ℓ| ≤ C on Ω, uniformly in y; let |T| ≤ 1, r = x+x̃. We have k ≤ (T²+2|ℓT|r)/r² and W ≤ Cr². On {k > p}: r ≤ r_p := |T|p^{−1/2} + 2|ℓT|p^{−1}. So the inner double integral is at most C∫_0^{r_p} r^{2e+1}((T²+2|ℓT|r)/r²)^e dr ≤ C r_p²(T²+2|ℓT|r_p)^e ≤ C|T|^m(p^{−1}+p^{−2−e}), and

(4.2) p^m · (inner integral) ≤ C|T|^m p^{m−2−e}(1+p^{1+e}) ≤ C'|T|^m on {(y,η,p) : (y,η) ∈ Ω, 0 < p < z/2},

because m−2−e = e ≥ 0. This set has finite measure, and C' does not depend on y: *small slices need no special treatment.* For fixed (y,η,p) and t = τε the scaling x → |ε|x, x̃ → |ε|x̃ gives, as in [C4], [C5], the limit of ε^{−m}(inner integral), locally uniformly in τ. By dominated convergence on the product space:

> **Lemma 1.** The formulas (3.2), (3.3) of [C4] (m = 4) and (3.1)–(3.6) of [C5] (m = 8) hold for a(ε,t) := A(u_ε,t), if every integral ∫…dη over the arc is replaced by ∫_Ω…dμ. The remainder is o(ε^m) uniformly for |t| ≤ c|ε|, for every c, and the contribution of (k−p)_+^e is at most C(|t|+|ε|)^m for small ε, t.

In particular ∂_t²a(0,0) < 0. So 0 is the only maximum point of a(0,·) (it is even and a(0,·)^{1/(d−1)} is concave), the maximum points t(ε) of a(ε,·) tend to 0, and then t(ε) = O(ε), exactly as in [C4, Lemma 23] and [C5, Section 5]. So the expansion of N(u_ε) = max_t a(ε,t) − a(ε,0) up to o(ε^m) given there also holds with dμ, and with (3.2):

(4.3) m = 4: c_2 − c_1 = U{(112/729)τ²S − (10/243)∫z⁴[(τ+2η)⁴ − 16η⁴]dμ}, S = ∫z⁵dμ, J = ∫ηz⁵dμ, τ = −J/S.

(4.4) m = 8: (c_2 − c_1)/U = H(τ_0) + L_3𝒮τ_1² + L_4(ψ_3'(τ_0)τ_1 + ½ψ_2''(τ_0)τ_1²), τ_0 = −𝒥/(2𝒮), τ_1 = ψ_2'(τ_0)/(2𝒮),

with H, ψ_2, ψ_3, 𝒮, 𝒥, L_k as in [C5] ((3.5), (3.6), (5.2), (5.3)), all integrals with respect to μ. Finally, by (2.1) and [C4, Lemma 25], [C5, Lemma 30] for every slice,

(4.5) c_2 − c_1 ≥ (U/40)∫ξ²z⁴Λ²dμ (m = 4), c_2 − c_1 ≥ 14U𝓔, 𝓔 = ∫ξ⁶z⁸Λ²/(1+η²/z) dμ (m = 8).

*The position τ (τ_0, τ_1) is common to all slices.* Everything else is linear in the slices.

### 5. Sp(3) (m = 4)

The proof of [C4, Section 6] uses, besides (4.3) and (4.5): the convexity of w ↦ w⁴ at every point of Ω; integrations by parts in η, slice by slice (z = 0 at η_±(y)); the inequalities ∫z⁶ξ^{−2} ≤ S and ∫z⁴(ξ²+3η²)²ξ^{−2} ≤ (13/5)S, which hold for every slice and so for μ; and the Cauchy–Schwarz inequality, which holds for μ. So, word for word, c_2 − c_1 ≤ (10U/(729S)) ∫z⁵Λdμ ∫z⁴(ξ²+3η²)Λdμ, and

c_2 − c_1 ≤ (10U/729)(13/5)^{1/2}∫ξ²z⁴Λ²dμ ≤ (400/729)(13/5)^{1/2}(c_2 − c_1) ≤ 0.89 (c_2 − c_1).

As c_2 ≥ c_1, c_1 = c_2 and Λ = 0 μ-almost everywhere.

### 6. Moments on Ω: where the convexity of K in the directions of F enters

Let Z_p = ∫_Ω z^p dμ, M_j = ∫_Ω z^{11−j}η^{2j}dμ (so M_0 = Z_11).

**(M1)** For integers k, i ≥ 0: ∫z^kη^{2i+2}dμ ≤ c(k,i)∫z^{k+1}η^{2i}dμ, c(k,i) = (2/7)((2i+1)/(k+1) + 1/6). This is [C5, Lemma 31(a)] for every slice. So M_1 ≤ (17/231)M_0, M_2 ≤ (2/15)M_1, M_3 ≤ (13/63)M_2, M_4 ≤ (25/84)M_3, ∫z⁹η²dμ ≤ (8/105)Z_10.

**Lemma 2 (Borell).** p ↦ Z_p/(2p)! is log-concave on the integers p ≥ 1. In particular

(6.1) Z_10Z_12 ≤ B_1Z_11², B_1 = 24!20!/22!² = 92/77 < 1.195; Z_9Z_12² ≤ B_2Z_11³, B_2 = 24!²18!/22!³ < 1.736.

*Proof.* The set {(ξ,η,y) : √3|η| ≤ ξ ≤ ξ(y,η), y ∈ F_K} is the intersection of K with a closed convex cone (times F) up to boundary points, so it is convex. Hence Ω is a bounded convex set in F⊕R and ξ(y,η) is a concave function on Ω. So ξ−√3η and ξ+√3η are non-negative and concave on Ω, and so is their geometric mean g = √z. Let V(h) = |{g > h}|, h > 0. By the Brunn–Minkowski theorem V^{1/dim Ω} is concave where V > 0; so V is log-concave, and it vanishes for large h. For real r > 0

∫_Ω g^r dμ = r∫_0^∞h^{r−1}V(h)dh, so ∫g^r/Γ(r+1) = I(r)/Γ(r), I(r) := ∫_0^∞h^{r−1}V(h)dh.

Let 0 < r_1 < r_2 < r_3. There are α, A > 0 such that V_0(h) = Ae^{−αh} satisfies I_0(r_i) = I(r_i) for i = 1, 3 (I_0(r) = AΓ(r)α^{−r}). As log V is concave on {V > 0} and log V_0 is affine, {V > V_0} is an interval (h_1,h_2). It is not empty, h_2 < ∞, and h_1 > 0: otherwise V−V_0 has one change of sign, from + to −, and then 0 = ∫h^{r_3−1}(V−V_0) < h_2^{r_3−r_1}∫h^{r_1−1}(V−V_0) = 0. The function h^{r_2−1} − a h^{r_1−1} − b h^{r_3−1} with a, b chosen so that it vanishes at h_1, h_2 is positive on (h_1,h_2) and negative outside [h_1,h_2] (divide by h^{r_1−1} and use w = h^{r_3−r_1}: a strictly concave function of w minus an affine one). So ∫(h^{r_2−1} − ah^{r_1−1} − bh^{r_3−1})(V−V_0)dh ≥ 0, that is I(r_2) ≥ I_0(r_2). Since log(I_0(r)/Γ(r)) is affine in r, r ↦ I(r)/Γ(r) is log-concave. With r = 2p: Z_p = ∫g^{2p}. The two inequalities are 22 = (20+24)/2 and 22 = (18+24+24)/3. ∎

*Remark.* The constants do not depend on dim F. For non-convex families of slices (6.1) fails without any bound, and so does the final inequality: for two sizes of slices with ratio 0.02 the right side of (4.4) can be 50 times (P_K − A_K)(q)/U (numerically, `n110_A9_blind_code/twosizes.py`).

**(M2) Bounds for τ_0.** 𝒥 = ∫ηρ'dμ, ρ' = 386z¹¹ + (8712/5)z¹⁰η² + 2112z⁹η⁴, 𝒮 = ∫ρ dμ, ρ = 421z¹¹ + (11286/5)z¹⁰η² + 3168z⁹η⁴ ≥ (421/386)ρ'. By the Cauchy–Schwarz inequality 𝒥² ≤ ∫η²ρ'∫ρ' ≤ (386/421)𝒮∫η²ρ', and by (M1) ∫η²ρ' ≤ [386c(11,0) + (8712/5)c(10,1)c(11,0) + 2112c(9,2)c(10,1)c(11,0)]Z_12 < 46.81 Z_12. As 𝒮 ≥ 421Z_11,

(6.2) τ_0² = 𝒥²/(4𝒮²) ≤ t_0Z_12/Z_11, t_0 < 0.02549;

and with (6.1): τ_0²Z_10 ≤ t_0B_1M_0, τ_0⁴Z_9 ≤ t_0²B_2M_0. (For F = 0, [C5] has instead τ_0² ≤ z_max/40 and bounds with z_max; these are not available here.)

### 7. F_4 (m = 8): the final inequality

All integrals are over Ω with respect to μ. p_1,…,p_4 are the polynomials of [C5] in r = η²/z, ‖p‖² = ∫p(r)²(1+r)(1+3r)^{−3}z¹¹dμ.

*What carries over without change.* The pointwise inequality H(τ) ≤ −τℒ − κ𝒮τ² for all real τ ([C5, Section 5], κ = 0.4906…); integration by parts in η on every slice ([C5, (4.3)]); the Cauchy–Schwarz inequality |∫Λz¹¹p(r)| ≤ ‖p‖𝓔^{1/2} ([C5, (4.2)]); and the inequalities [C5, (6.1)], which are obtained from (M1) alone:

(7.1) ‖p_1‖² ≤ 27.2𝒮, 0.4‖p_1‖² + 0.625‖p_2‖² ≤ 16𝒮, ‖p_3‖² ≤ 185𝒮, ‖p_4‖² ≤ 5900𝒮.

So, as in [C5, (5.4)], H(τ_0) ≤ (2𝒮)^{−1}∫Λz¹¹p_1∫Λz¹¹p_2 ≤ ‖p_1‖‖p_2‖𝓔/(2𝒮) ≤ 8𝓔, and |τ_0| = |𝒥|/(2𝒮) ≤ ‖p_1‖𝓔^{1/2}/(2𝒮) ≤ T_0(𝓔/𝒮)^{1/2}, T_0 = ½√27.2 < 2.608.

*What has to be done again.* By [C5, (3.6)], ψ_2'(τ_0) = ∫Λz¹¹p_3 + τ_0𝒢_2, ψ_3'(τ_0) = ∫Λz¹¹p_4 + τ_0𝒢_3,

𝒢_2 = −315M_0 + 26334M_1 + 36960M_2 + τ_0(25344∫z¹⁰η + 42240∫z⁹η³) + τ_0²((48048/5)Z_10 + 19712∫z⁹η²),

𝒢_3 = (1365/4)M_0 + (46431/2)M_1 − 1419880M_2 + τ_0(25344∫z¹⁰η − 1682560∫z⁹η³) + τ_0²(12936Z_10 − 1034880∫z⁹η²) − 344960τ_0³∫z⁹η − 49280τ_0⁴Z_9.

By (6.2), (6.1), (M1) and the Cauchy–Schwarz inequality, with the numbers y_1 = t_0B_1 < 0.03046, y_2 = t_0²B_2 < 0.001128, m_1 = 17/231, m_2 = (2/15)m_1:

τ_0²Z_10 ≤ y_1M_0; τ_0²∫z⁹η² ≤ (8/105)y_1M_0; |τ_0|∫z¹⁰|η| ≤ (y_1m_1)^{1/2}M_0; |τ_0|∫z⁹|η|³ ≤ ((8/105)y_1m_2)^{1/2}M_0; |τ_0|³∫z⁹|η| ≤ ((8/105)y_1y_2)^{1/2}M_0; τ_0⁴Z_9 ≤ y_2M_0.

So the terms of 𝒢_2 and 𝒢_3 that contain τ_0 are at most 1740M_0 and 12636M_0, and with (M1) (also M_1 ≥ (15/2)M_2)

(7.2) |𝒢_2| ≤ 6.03𝒮, |𝒢_3| ≤ 43𝒮.

*ψ_2''.* By [C5, (3.6)], ψ_2''(τ) = −315M_0 + ∫z¹⁰(26334η² + 50688ητ + 28828.8τ²) + ∫z⁹η²(36960η² + 84480ητ + 59136τ²). Both quadratic forms are positive definite (50688² < 4·26334·28828.8, 84480² < 4·36960·59136). So ψ_2''(τ) ≥ −315M_0 ≥ −(315/421)𝒮 for all real τ. (Here an upper bound is not needed, because L_4 < 0.)

*The sum.* |τ_1| = |ψ_2'(τ_0)|/(2𝒮) ≤ (½√185 + ½·6.03·T_0)(𝓔/𝒮)^{1/2} ≤ T_1(𝓔/𝒮)^{1/2}, T_1 = 14.67, and |ψ_3'(τ_0)| ≤ (√5900 + 43T_0)(𝒮𝓔)^{1/2} ≤ 189(𝒮𝓔)^{1/2}. With L_3 = 3008/229635 < 0.01310, |L_4| = 128/229635 < 0.0005575, (4.4) gives

(c_2 − c_1)/U ≤ 𝓔{8 + 0.01310·14.67² + 0.0005575(189·14.67 + ½(315/421)14.67²)} ≤ (8 + 2.82 + 1.60)𝓔 = 12.42𝓔.

With (4.5): 14U𝓔 ≤ c_2 − c_1 ≤ 12.42U𝓔. So 𝓔 = 0, c_1 = c_2 and Λ = 0 μ-almost everywhere. (All numbers of this section: `const_f4.py`, exact rational arithmetic; [C5, (3.1)–(3.6), (5.2)–(5.4), (6.1)]: `r26.py` of the folder.)

### 8. Conclusion

In both cases Λ = ½∂_η(ξ²+η²) = 0 almost everywhere on Ω. So for almost every y ∈ F_K the function ξ²+η² is constant on the arc of K_y (ξ is Lipschitz in η), that is, K_y is a ball with centre 0. K_y depends continuously on y ∈ F_K, so this is true for all y ∈ F_K, and K, the closure of its interior, is invariant under O(E). We have also seen c_1 = c_2. This is (a).

(b) If P_K, M_K are constant on S^{d−1}, (a) gives c_1 = c_2, so M_K ≡ P_K ≡ const, and K is a ball by the quoted theorem. ∎

*Remark.* The hypothesis P_K = c_2, M_K = c_1 was used on all of S(E) only in Section 3.

## A9.2 Corollary 40: PROVED

By [Corollary 28 of `constructor_A5.md`, target constant-maximal-sections-2] K is a ball, except possibly if dim E ∈ {14,26}, E ≠ R^d, and the identity component Γ_0 of Γ is, up to an isometry of E, Sp(3) or F_4 in the representation of Theorem 39 (or has the same orbits). In this case, after the isometry, every slice K_y is a union of orbits of Γ_0, that is of G; so K is G-invariant, and Theorem 39(b) applies. ∎

## A9.3 Proposition 41: PROVED

Let A(u,t) = vol_{d−1}(K ∩ {⟨x,u⟩ = t}) and let S_K be the surface area measure of K.

*Step 1.* P_K(u) = ½∫|⟨u,ν⟩|dS_K(ν) is constant and the cosine transform is injective on even measures. So S_K(ω) + S_K(−ω) = 2c·ℋ^{d−1}(ω) for Borel sets ω ⊂ S^{d−1}. Hence S_K is absolutely continuous: S_K(ω) = 0 if ℋ^{d−1}(ω) = 0.

*Step 2 (uniqueness).* Fix u, let [α,ω] be the support of A(u,·). A is upper semicontinuous in t, so the maximum M = M_K(u) > 0 is attained, and by the Brunn–Minkowski theorem A(u,·)^{1/(d−1)} is concave on [α,ω]. Suppose that A(u,t_1) = A(u,t_2) = M, t_1 < t_2. Then A = M on [t_1,t_2]. With B_i = K ∩ {⟨x,u⟩ = t_i} we have ½(B_1+B_2) ⊂ K ∩ {⟨x,u⟩ = (t_1+t_2)/2}, so there is equality in the Brunn–Minkowski inequality for B_1, B_2, which have the same positive volume. Therefore B_2 = B_1 + w. The set B_λ = B_1 + λw, 0 < λ < 1, is contained in the section of K at t_λ = (1−λ)t_1 + λt_2 and has the same volume M; both are convex bodies in the same hyperplane, so they are equal. Hence K ∩ {t_1 ≤ ⟨x,u⟩ ≤ t_2} is the cylinder B_1 + [0,1]w. Its lateral surface ∂B_1 + (0,1)w is a relatively open part of ∂K, has positive (d−1)-dimensional measure, and its outer normals are orthogonal to w. So S_K(S^{d−1} ∩ w^⊥) > 0, which contradicts Step 1. So the maximum is attained at exactly one point s(u).

*Step 3 (s is odd).* A(−u,t) = A(u,−t), so s(−u) = −s(u).

*Step 4 (continuity).* Let u_i → u. The numbers s(u_i) are bounded; let s* be the limit of a subsequence. If (u_i,t_i) → (u,t), then limsup A(u_i,t_i) ≤ A(u,t) (limits of points of the sections lie in the section K ∩ {⟨x,u⟩ = t}, and volume is upper semicontinuous for the Hausdorff metric). For t in the open interval (α,ω) A(u_i,t) → A(u,t). As A(u,·)^{1/(d−1)} is concave on [α,ω], sup_{(α,ω)}A(u,·) = M_K(u); so liminf M_K(u_i) ≥ M_K(u). Together A(u,s*) ≥ limsup A(u_i,s(u_i)) = limsup M_K(u_i) ≥ M_K(u). By Step 2 s* = s(u). So s(u_i) → s(u). ∎

No extra hypothesis was needed; d ≥ 3 is not used (for d = 2 the same proof works).

## A10.1 Preparations

z·w = Σz_iw_i, |z|² = Σ|z_i|²; on Q: |z|² = 1 + 2|Im z|² = cosh 2t(z). V is extended to complex-valued C¹ functions by the same formula (no complex conjugation). ∂_c, C_c for c ∈ S = S^{d−1}.

**(P1)** Every z ∈ Q with t(z) = t is z = cosh t θ + i sinh t v with real orthonormal θ, v, that is z = cos w θ + sin w v, w = it. For real orthonormal θ, v and w ∈ C: t(cos w θ + sin w v) = |Im w|. If φ is holomorphic on Q_ρ, then f(w) = φ(cos w θ + sin w v) is holomorphic and 2π-periodic in |Im w| < ρ; by Hadamard's three lines theorem log sup_{Im w = τ}|f| is convex in τ. Taking the supremum over θ, v (v ↦ −v) we get an even convex function of τ. So **log M_φ is convex and non-decreasing on [0,ρ)**, M_φ(0) = sup_S|φ|, and M_φ(t) = max_{t(z)=t}|φ|. Cauchy's inequality for f'(0): sup_S|∇φ| ≤ δ^{−1}M_φ(δ), 0 < δ < ρ.

**(P2)** For real orthonormal a, b and s ∈ C let G_s = G_s^{(a,b)} ∈ SO(d,C): G_sa = cosh s a + i sinh s b, G_sb = −i sinh s a + cosh s b, identity on {a,b}^⊥. For real s and ω ∈ S, ω = ω_1a + ω_2b + ω': |G_sω|² = cosh 2s (ω_1²+ω_2²) + |ω'|², so

(1.1) sinh² t(G_sω) = sinh² s · (1 − |ω'|²).

G_{iσ} (σ real) is a real rotation, and G_{s+iσ} = G_sG_{iσ}. So G_sS ⊂ {t(z) ≤ |Re s|}, and for φ holomorphic on Q_ρ, c ∈ S, the function 𝒱(s) = V_{φ∘G_s}(c) is holomorphic in |Re s| < ρ, with 𝒱(iσ) = V_φ(G_{iσ}c).

**(P3)** If V_φ ≡ v on S, then V_{φ∘G_s}(c) = v for all c ∈ S, |Re s| < ρ (𝒱 is constant on the imaginary axis).

**(P4)** If p is a real spherical polynomial of degree ≤ L, then V_p is a polynomial of degree ≤ 2L (Lemma 2.1 of my report on A7/A8), so σ ↦ V_p(G_{iσ}c) is a trigonometric polynomial of degree ≤ 2L. With v = ½(max V_p + min V_p) Bernstein's inequality |g(x+iy)| ≤ e^{2L|y|}max_R|g| gives

(1.2) |V_{p∘G_s}(c) − v| ≤ ½ e^{2L|Re s|} osc V_p.

**(P5)** Let φ be holomorphic on Q_ρ with components φ_k ∈ H_k, 0 < t < ρ. Then sup_S|φ_k| ≤ 2(1−e^{−t})^{−1}(dim H_k)e^{−kt}M_φ(t).
Proof: fix θ ∈ S. The mean value of φ(cos w θ + sin w v) over the unit vectors v ⟂ θ is A(w) = Σ_kφ_k(θ)P_k(cos w), P_k the zonal polynomial with P_k(1) = 1. A is even, holomorphic in |Im w| < ρ and |A| ≤ M_φ(t) for |Im w| ≤ t; so A(w) = Σ_jα_j cos jw, |α_j| ≤ 2e^{−jt}M_φ(t). And cos jw = Σ_{k≤j}c_{jk}P_k(cos w), |c_{jk}| = dim H_k|∫cos(jw)P_k dσ| ≤ dim H_k. So |φ_k(θ)| ≤ Σ_{j≥k}|α_j||c_{jk}|. ∎

## A10.2 The a-priori bound

> **Proposition A.** Let 0 < t_* < ρ. There is C = C(t_*,ρ,d) such that every odd function φ that is holomorphic on Q_ρ satisfies M_φ(t_*) ≤ C(M_φ(0) + B_φ), where B_φ² := sup{|V_{φ∘G_s^{(a,b)}}(c)| : a ⟂ b real unit vectors, c ∈ S, 0 ≤ s < ρ}.

*Proof.* If not, there are φ_i with 0 < R_i := M_i(0) + B_i < ∞ and M_i(t_*) ≥ iR_i (M_i = M_{φ_i}). Let L_i = log M_i, N_i its right derivative (non-decreasing), t_1 = (t_*+ρ)/2, 𝔤_i = L_i − log R_i. On [t_*,t_1]: 𝔤_i ≥ log i, and by convexity N_i ≥ (L_i(t_*)−L_i(0))/t_* ≥ (log i)/t_* → ∞.

**Step 1 (suitable radii).** *There are ε_i → 0 and t_i ∈ [t_*,t_1] such that, with N = N_i(t_i), for i large*
(S1) N_i(t_i+h) ≤ (1+ε_i)N and N_i(t_i−h) ≥ (1+ε_i)^{−1}N for 0 ≤ h ≤ N^{−1/2}; (S2) N ≤ (M_i(t_i)/R_i)^{1/d}.
The set of the t ∈ [t_*,t_1] with N_i > e^{𝔤_i/d} has measure ≤ ∫N_ie^{−𝔤_i/d}dt ≤ ∫_{log i}^∞e^{−g/d}dg → 0. Let ε > 0 be fixed and let E be the set of the t ∈ [t_*,t_1] with N_i(t+N_i(t)^{−1/2}) > (1+ε)N_i(t). Choose t^{(1)} ∈ E close to inf E, then t^{(2)} ∈ E close to the infimum of E ∩ (t^{(1)}+N_i(t^{(1)})^{−1/2}, t_1], and so on. N_i grows at least by the factor 1+ε from one of these points to the next, so there are finitely many of them, and |E| ≤ (1+o(1))Σ_kN_i(t^{(k)})^{−1/2} ≤ C(ε)N_i(t_*)^{−1/2} → 0. The set where N_i(t−N_i(t)^{−1/2}) < (1+ε)^{−1}N_i(t) is treated in the same way from the right to the left. So for every ε > 0 suitable t_i exist for i ≥ i(ε); let ε = ε_i → 0 slowly.
From (S1), for |h| ≤ N^{−1/2}: L_i(t_i+h) − L_i(t_i) ≤ Nh + ε_iN|h|; and for h ≥ 0, L_i(t_i−h) − L_i(t_i) ≤ −(1+ε_i)^{−1}N min(h,N^{−1/2}).

**Step 2 (blow-up).** Let |φ_i(z_i)| = M_i(t_i), t(z_i) = t_i. By (P1) and a real rotation z_i = cosh t_i b − i sinh t_i a = G_{t_i}b with fixed a, b; put u_i = G_{t_i}a. For ζ ∈ C, y ∈ Y := C^{d−2} = {a,b}^⊥⊗C let

z(ζ,y) = (1−y·y/N)^{1/2}[cos(ζ/N)z_i + sin(ζ/N)u_i] + N^{−1/2}y ∈ Q, Φ_i(ζ,y) = φ_i(z(ζ,y))/φ_i(z_i).

The bracket is cos w b + sin w a with w = ζ/N − it_i. So cosh 2t(z(ζ,y)) = |z|² = |1−y·y/N| cosh(2t_i − 2Im ζ/N) + |y|²/N, and locally uniformly in (ζ,y), as N → ∞,

(2.1) N(t(z(ζ,y)) − t_i) = −Im ζ − ½tanh t_i |Re y|² + ½coth t_i |Im y|² + O(1/N).

By Step 1 the Φ_i are locally bounded; for a subsequence t_i → t_∞ ∈ [t_*,t_1] and Φ_i → Φ locally uniformly on C^{d−1}, Φ entire, Φ(0,0) = 1, |Φ(ζ,y)| ≤ exp(−Im ζ − ½tanh t_∞|Re y|² + ½coth t_∞|Im y|²). For fixed y, e^{−iζ}Φ(ζ,y) is entire and bounded, so it is constant: **Φ(ζ,y) = e^{iζ}Ψ(y)**, Ψ entire, Ψ(0) = 1, |Ψ(y)| ≤ exp(−½tanh t_∞|y|²) for real y. The function Ψ² ∈ L¹(R^{d−2}) is continuous and not 0. So there is κ ∈ R^{d−2} with

(2.2) A_κ := ∫_{R^{d−2}} e^{2iκ·y}Ψ(y)² dy ≠ 0.

**Step 3 (V in a complex direction).** We write t, N, M for t_i, N_i(t_i), M_i(t_i), F_i := φ_i∘G_{t_i} on S. Let c_i = ν(a − N^{−1/2}κ) ∈ S, ν = (1+|κ|²/N)^{−1/2}. The points of C_{c_i} with ω_2 = ⟨ω,b⟩ > 0 are

ω(y) = N^{−1}(κ·y)a + ω_2b + N^{−1/2}y, y ∈ R^{d−2}, ω_2 = (1 − |y|²/N − (κ·y)²/N²)^{1/2} > 0,

dω = N^{−(d−2)/2}(1+o(1))dy locally uniformly, dω ≤ CN^{−(d−2)/2}dy for |y| ≤ ½N^{1/2}.

*(a) The limit.* G_tω(y) = z(ζ,y) with (1−|y|²/N)^{1/2}sin(ζ/N) = κ·y/N, so ζ = κ·y + O(1/N), locally uniformly in y. The tangent vector G_tc_i = ν(u_i − N^{−1/2}κ) at this point is the image of (ζ̇,ẏ), ẏ = −νκ, ζ̇ = νN cos(ζ/N)(1−|y|²/N)^{−1/2} = N(1+O(1/N)). Hence, locally uniformly in y,

∂_{c_i}F_i(ω(y))/(Nφ_i(z_i)) = ∂_ζΦ_i(ζ,y) + O(1/N) → i e^{iκ·y}Ψ(y).

*(b) Domination.* By (1.1) sinh²t(G_tω) = sinh²t(1−|y|²/N) on C_{c_i}; as sinh²t − sinh²r ≤ (t−r)sinh 2t for 0 ≤ r ≤ t, we get t − t(G_tω) ≥ ½tanh t |y|²/N. Cauchy's inequality for τ ↦ φ_i(G_t(cos τ ω + sin τ c_i)) on |τ| = 1/N, where t(·) ≤ t(G_tω) + C/N, and Step 1 give |∂_{c_i}F_i(ω)| ≤ N M_i(t(G_tω)+C/N) ≤ C'N M_i(t(G_tω)) and

|∂_{c_i}F_i(ω(y))| ≤ C'NM exp(−½min{½tanh t_*|y|², N^{1/2}}) for i large.

(The same bound holds for ω_2 ≤ 0.) So the part of C_{c_i} with |y|² > 4coth(t_*)N^{1/2} contributes O(N²M²e^{−√N}) to ∫(∂_{c_i}F_i)², and on the rest the functions of y are dominated by an integrable function.

*(c) Result.* F_i is odd, so ∂_{c_i}F_i(−ω) = ∂_{c_i}F_i(ω), and the half {ω_2 < 0} gives the same contribution. By (a), (b)

∫_{C_{c_i}}(∂_{c_i}F_i)² = 2N^{2−(d−2)/2}φ_i(z_i)²(−A_κ + o(1)), |∫_{C_{c_i}}∂_{c_i}F_i|² ≤ (C N^{1−(d−2)/2}M)² = C²N^{4−d}M².

Since 2−(d−2)/2 = 3−d/2 > 4−d, for i large

(2.3) B_i² ≥ |V_{F_i}(c_i)| ≥ |A_κ| N^{3−d/2}M².

**Step 4 (contradiction).** By (S2), N^{3−d/2} ≥ (M/R_i)^{−1/2} (for d ≤ 6 even N^{3−d/2} ≥ 1; for d > 6 use N^{d/2−3} ≤ (M/R_i)^{(d/2−3)/d}). So R_i² ≥ B_i² ≥ |A_κ|(M/R_i)^{−1/2}M², that is (M/R_i)^{3/2} ≤ 1/|A_κ|. But M/R_i ≥ M_i(t_*)/R_i ≥ i → ∞, while A_κ is fixed along the subsequence. ∎

*Remarks.* 1. Oddness is used only in (c), to exclude a cancellation of the contributions of the two points ±b. 2. The second term of V, which comes from the choice of the largest section, is smaller by the factor N^{1−d/2}.

## A10.3 Theorem 44: PROVED

**(i) The bound.** Let φ be a solution on Q_ρ, V_φ ≡ v, 0 < t < ρ. By (P3) B_φ² = |v| ≤ |C| sup_S|∇φ|², and by (P1) with δ = t/2: sup_S|∇φ| ≤ (2/t)M_φ(t/2) ≤ (2/t)(M_φ(0)M_φ(t))^{1/2} (convexity of log M_φ). So Proposition A gives, with C depending on t, ρ, d, M_φ(t) ≤ C(M_φ(0) + (M_φ(0)M_φ(t))^{1/2}) ≤ CM_φ(0) + ½C²M_φ(0) + ½M_φ(t), hence M_φ(t) ≤ (2C+C²)M_φ(0).

**(ii) Limits.** The solutions on Q_ρ with sup_S|φ| = 1 are bounded on every {t(z) ≤ t}, t < ρ, by (i), so they form a normal family on Q_ρ. If φ_i → φ locally uniformly on Q_ρ, then φ is holomorphic, φ_i → φ in C¹(S); so φ is real on S, odd, orthogonal to the linear functions, sup_S|φ| = 1, and V_φ = lim V_{φ_i} is constant: φ is a solution.

**(iii) The radius ρ_*.** Let ρ_* > 0; ρ_* < ∞ is known. Take ρ_i ↑ ρ_* and solutions φ_i on Q_{ρ_i}, sup_S|φ_i| = 1. For every ρ' < ρ_* the φ_i with ρ_i > ρ' form a normal family on Q_{ρ'}. A diagonal subsequence converges locally uniformly on the union Q_{ρ_*} of the Q_{ρ'}, and by (ii) the limit is a solution on Q_{ρ_*}. ∎

## A10.4 Theorem 43: PROVED

𝒪_L ⊂ 𝒪_{L+1}, so κ_L does not increase, and −L^{−1}log κ_L ≥ −L^{−1}log κ_3 → 0.

**Lower bound.** Let ρ_* > 0 and let φ be a solution on Q_ρ, ρ < ρ_*. Let p_L = Σ_{3≤k≤L}φ_k ∈ 𝒪_L (φ is odd and has no component in H_1). For t < ρ, (P5), dim H_k ≤ Ck^{d−2} and ‖φ_k‖_{C¹} ≤ (1+k)sup|φ_k| give ‖φ−p_L‖_{C¹} ≤ C_φL^{d}e^{−tL}. By the inequality (2.1) of my report on A7/A8 (sup|V_φ−V_p| ≤ |C|‖φ−p‖_{C¹}‖φ+p‖_{C¹}) osc V_{p_L} ≤ C'_φL^de^{−tL}, while sup|p_L| → sup|φ| > 0. So κ_L ≤ C''_φL^de^{−tL} and liminf(−L^{−1}log κ_L) ≥ t. Let t → ρ → ρ_*.

**Upper bound.** Suppose that limsup(−L^{−1}log κ_L) > 2ρ_*. Choose ρ > ρ' > ρ_* and L_i → ∞ with κ_{L_i} ≤ e^{−2ρL_i}, and let p_i ∈ 𝒪_{L_i} be real with sup|p_i| = 1, osc V_{p_i} = κ_{L_i}. Let v_i be as in (P4). By (1.2), for 0 ≤ s < ρ',

|V_{p_i∘G_s}(c)| ≤ |v_i| + e^{2L_iρ'}e^{−2ρL_i} ≤ |v_i| + 1, |v_i| ≤ |C|sup_S|∇p_i|².

So on Q_{ρ'} we have B_{p_i} ≤ 1 + |C|^{1/2}sup_S|∇p_i|, and as in Theorem 44 (i), for 0 < t < ρ': M_{p_i}(t) ≤ C(M_{p_i}(0) + 1 + M_{p_i}(t)^{1/2}) with M_{p_i}(0) = 1; hence M_{p_i}(t) ≤ C(t,ρ',d) for all i. A subsequence converges locally uniformly on Q_{ρ'} to a function φ that is real on S, odd, orthogonal to the linear functions, with sup_S|φ| = 1 and V_φ = lim V_{p_i} constant, because osc V_{p_i} → 0. So φ is a solution on Q_{ρ'}, and ρ_* ≥ ρ', a contradiction. (If ρ_* = 0 this argument is included.)

**The equivalence.** Every real-analytic function on S extends holomorphically to some Q_ρ, ρ > 0. If φ is odd, real-analytic, V_φ constant, and ℓ its linear part, then φ−ℓ has the same V; if φ−ℓ ≠ 0, it is a solution on some Q_ρ. So "every such function is linear" means ρ_* = 0. If ρ_* = 0, the two bounds give −L^{−1}log κ_L → 0, that is κ_L = e^{−o(L)}. If κ_L = e^{−o(L)}, the lower bound gives ρ_* ≤ 0. ∎

## A10.5 Corollary 45: PROVED

Let ρ > ρ_*. By Theorem 43 κ_L ≥ e^{−2ρL} for all L ≥ L_0(ρ,d), and κ_L > 0 for the finitely many smaller L; so κ_L ≥ c_1e^{−2ρL} for all L ≥ 3, c_1 = c_1(ρ,d) > 0. Let φ be as in the corollary, B = ‖φ‖_{C¹}, p ∈ 𝒪_L a minimizer of ‖φ−p‖_{C¹}, δ the minimum; δ ≤ B (take p = 0).

If sup|p| ≥ ½sup|φ|, then osc V_p ≥ ¼c_1e^{−2ρL}(sup|φ|)², and osc V_p ≤ 2sup|V_p−V_φ| ≤ 2|C|δ·3B because V_φ is constant. So δ ≥ c_1(24|C|)^{−1}e^{−2ρL}(sup|φ|)²/B.
If sup|p| < ½sup|φ|, then δ ≥ sup|φ−p| ≥ ½sup|φ| ≥ ½(sup|φ|)²/B ≥ ½e^{−2ρL}(sup|φ|)²/B. ∎

(For L even 𝒪_L = 𝒪_{L−1}; nothing changes. In all of A10 no extra hypothesis was needed. From `constructor_A2.md` only κ_L > 0 and ρ_* < ∞ were used, as quoted in the statements file and on the sheet; κ_L > 0 is also contained in Theorem 32(a).)

## A11.1 Theorem 47 (conditional): PROVED

Let c_0 > 0 and C_0 be as in the hypothesis; we may enlarge C_0 and assume C_0 ≥ 0. [R] is my report on A7/A8 (`n110_A7_blind_reconstruction.md`). Let k be an even integer with

k ≥ max{72, d+2, 24C_0}.

C_k denotes constants that depend on k, d only. Let ε ≤ 1 be small (chosen at the end, after k), and let K satisfy ‖h_K−1‖_{C^k} ≤ ε with M_K, P_K constant.

**Step 0 (normalization).** A translation removes the linear part of h_K, a dilatation gives P_K ≡ κ_{d−1}; both change h_K by at most C_kε in C^k. So h_K = 1+f, f orthogonal to the linear functions, ‖f‖_{C^k} ≤ C_kε ≤ 1, P_K ≡ κ_{d−1}, M_K constant. Let s = sup|f| ≤ C_kε. We assume s > 0 and derive a contradiction if ε is small. The interpolation inequalities ‖f‖_{C^j} ≤ C_k(sup|f|)^{1−j/k}‖f‖_{C^k}^{j/k}, 0 ≤ j ≤ k, give

(1) ‖f‖_{C^j} ≤ C_k s^{1−j/k}.

**Step 1.** Let f = f_e + f_o (even and odd part). By the quoted expansion and since P_K − M_K is constant, osc V_f ≤ C‖f‖³_{C^{12}} ≤ C_ks^{3−36/k}. By [R, 2.4, Step 2], ‖f_e‖_{C¹} ≤ C‖f‖²_{C²} ≤ C_ks^{2−4/k}, and by [R, 2.4, Step 3], V_f = V_{f_o} + ∫_{C_u}(∂_uf_e)². So, as s ≤ 1 and k ≥ 72,

(2) osc V_{f_o} ≤ C_k(s^{3−36/k} + s^{4−8/k}) ≤ C_ks^{5/2}.

**Step 2 (truncation).** Let L be the smallest integer with L ≥ 3 and L ≥ s^{−3/k}; so L ≤ 4s^{−3/k}. Let p = Σ_{3≤j≤L}(f_o)_j ∈ 𝒪_L. From sup|(f_o)_j| ≤ Cj^{(d−2)/2}‖(f_o)_j‖₂ ≤ C_kj^{(d−2)/2−k}‖(−Δ)^{k/2}f‖₂ and ‖(f_o)_j‖_{C¹} ≤ (1+j)sup|(f_o)_j|,

δ := ‖f_o − p‖_{C¹} ≤ C_kL^{d/2+1−k} ≤ C_kL^{−k/2} ≤ C_ks^{3/2}.

By (2), [R, (2.1)] and (1) with j = 1,

osc V_p ≤ osc V_{f_o} + 2|C|δ(2‖f_o‖_{C¹}+δ) ≤ C_k(s^{5/2} + s^{3/2}s^{1−1/k} + s³) ≤ C_ks^{9/4}.

Moreover sup|p| ≥ s − sup|f_e| − δ ≥ s − C_ks^{2−4/k} − C_ks^{3/2} ≥ s/2, if s ≤ s_1(k,d).

**Step 3.** The hypothesis gives osc V_p ≥ c_0L^{−C_0}(s/2)² ≥ c_04^{−C_0−1}s^{2+3C_0/k}. So c_04^{−C_0−1} ≤ C_ks^{1/4−3C_0/k} ≤ C_ks^{1/8}, because k ≥ 24C_0. Hence s ≥ s_2(c_0,C_0,k,d) > 0. If ε is so small that C_kε < min(s_1,s_2), depending on c_0, C_0, d, this contradicts s ≤ C_kε. So s = 0 and the normalized body is the unit ball. ∎

(The order of the constants: C_0, d → k → C_k, s_1 → s_2 → ε. No extra hypothesis.)

## A11.2 Proposition 48: PROVED

𝒪_L increases with L, so κ_L does not increase. We construct, for every η ∈ (0,1), a smooth odd φ without linear part with osc V_φ ≤ 2η and sup|φ| ≥ ½ (η small). Its partial sums p_L ∈ 𝒪_L converge to φ in C¹, so osc V_{p_L} → osc V_φ, sup|p_L| → sup|φ|, and limsup κ_L ≤ 8η. This proves the claim.

**Step 1 (the gap).** Let φ_0 ∈ H_3 be real, sup|φ_0| = 1. V_{φ_0} is a smooth even function, so V_{φ_0}(u) = ∫_{C_u}τ_0 with an even τ_0 ∈ C^∞(S) ([R, 3.6 (R)]). With τ := 1 + max|τ_0| − τ_0 ≥ 1 and c := |C|(1+max|τ_0|): V_{φ_0}(u) + ∫_{C_u}τ = c for all u ∈ S.

**Step 2 (decomposition of the metric).** *There are unit vectors e_1,…,e_r and even functions α_ν ∈ C^∞(S), α_ν = 0 where |⟨θ,e_ν⟩| < ½, with Σ_να_ν(θ)²⟨e_ν,w⟩² = |w|² for all θ ∈ S, w ⟂ θ.*
Let θ_0 ∈ S, let f_1,…,f_n be an orthonormal basis of θ_0^⊥, and 𝓕 = {f_i} ∪ {(f_i±f_j)/√2 : i < j}. The quadratic forms ⟨f,·⟩², f ∈ 𝓕, span all quadratic forms on θ_0^⊥, and |w|² = ½Σ_i⟨f_i,w⟩² + (2(n−1))^{−1}Σ_{i<j,±}⟨(f_i±f_j)/√2,w⟩² is a combination of them with positive coefficients. For e = (θ_0+f)/√2 we have ⟨e,w⟩² = ½⟨f,w⟩² on θ_0^⊥ and ⟨θ_0,e⟩ = 1/√2. By continuity, for θ in a neighbourhood U of θ_0: ⟨θ,e⟩ > ½, and |w|² = Σ_eβ_e(θ)⟨e,w⟩² on θ^⊥ with smooth positive β_e. The same coefficients serve −θ, since (−θ)^⊥ = θ^⊥. Cover S by finitely many sets U_μ ∪ −U_μ, take smooth even χ_μ with support in U_μ ∪ −U_μ and Σχ_μ² = 1, and let the α_ν be the functions χ_μβ_e^{1/2}.

**Step 3 (uniform Riemann–Lebesgue lemma).** *Let e ∈ S, and let A be continuous on {(u,θ) : θ ∈ C_u}, A = 0 where |⟨θ,e⟩| < ½. Then ∫_{C_u}A(u,θ)e^{iλ⟨θ,e⟩}dθ → 0 for λ → ∞, uniformly in u.*
Let e_u be the projection of e to u^⊥. If |e_u| < ½, the integral is 0. Otherwise it is ∫_{S^{d−2}}A(u,ρ_uω)e^{iλ|e_u|ω_1}dω with an isometry ρ_u : S^{d−2} → C_u, ⟨ρ_uω,e⟩ = |e_u|ω_1. The functions A(u,ρ_u·) are bounded and equicontinuous, hence relatively compact in C(S^{d−2}). For a fixed g ∈ C(S^{d−2}), ∫g e^{iβω_1}dω → 0 for β → ∞ (Riemann–Lebesgue; ω_1 has an absolutely continuous law), and this is uniform on relatively compact sets of functions g. Here β = λ|e_u| ≥ λ/2.

**Step 4 (waves).** For ν = 1,…,r let ψ_ν = λ_ν^{−1}(2τ)^{1/2}α_ν sin(λ_ν⟨θ,e_ν⟩), a smooth odd function, and φ_ν = φ_{ν−1} + ψ_ν. As ∂_u⟨θ,e_ν⟩ = ⟨e_ν,u⟩ on C_u,

∂_uψ_ν = (2τ)^{1/2}α_ν⟨e_ν,u⟩cos(λ_ν⟨θ,e_ν⟩) + O(1/λ_ν), (∂_uψ_ν)² = τα_ν²⟨e_ν,u⟩²(1 + cos(2λ_ν⟨θ,e_ν⟩)) + O(1/λ_ν).

V_{φ_ν} − V_{φ_{ν−1}} = ∫(∂_uψ_ν)² + 2∫∂_uφ_{ν−1}∂_uψ_ν − 2|C|^{−1}∫∂_uφ_{ν−1}∫∂_uψ_ν − |C|^{−1}(∫∂_uψ_ν)² (integrals over C_u). With φ_{ν−1} fixed and λ_ν → ∞, Step 3 shows that this is ∫_{C_u}τα_ν²⟨e_ν,u⟩² + o(1), uniformly in u ∈ S. We choose λ_1, λ_2, …, λ_r one after the other, so large that the sum of the errors is ≤ η and sup|φ_r−φ_0| ≤ η. By Step 2 with w = u, Σ_να_ν²⟨e_ν,u⟩² = 1 on C_u, so |V_{φ_r}(u) − V_{φ_0}(u) − ∫_{C_u}τ| ≤ η, that is |V_{φ_r}(u) − c| ≤ η for all u ∈ S.

**Step 5.** Let ℓ be the linear part of φ_r; it is the linear part of φ_r−φ_0, so sup|ℓ| ≤ C_dη. φ := φ_r − ℓ is smooth and odd, V_φ = V_{φ_r}, osc V_φ ≤ 2η, sup|φ| ≥ 1−(1+C_d)η ≥ ½ for small η. ∎

*Remark.* The proof gives no rate. Here κ_L is compared with 1; for the exponential rate see Theorem 43.

## Checks

Folder `n110_A9_blind_code/`.

1. *Part of the proof of Theorem 39 for F_4:* `const_f4.py`, exact rational arithmetic; it asserts every number quoted in Sections 6 and 7 of A9.1 and re-checks the four inequalities (7.1) independently of the folder. The program `r26.py` of the folder (formulas [C5, (3.1)–(3.6), (5.2)–(5.4)]) was run again here: all checks passed, the output is identical to the stored one.
2. *Not part of the proofs:* `families.py`: the quotient of the right side of (4.4) and (P_K−A_K)(q)/U is at most 0.364 for F = 0, 0.363 for cones with dim F = 1, 0.362 for dim F = 5, 0.350 in the limit dim F → ∞ (1500 random arcs each; proved bound 12.42/14 < 0.89). `twosizes.py`: families of slices that do not come from a convex body; the quotient exceeds 50.

## End

Last re-reading finished 2026-12-30 02:39 PST. All eight statements are proved at level 1; no extra hypothesis, no correction, no open step. What the proofs take from elsewhere: for A9 the F = 0 results of `targets/maximal-sections-cartan` (constructor files A to A5) and Corollary 28 of `constructor_A5.md`; for A10 only kappa_L > 0 and rho_* < infinity; for A11 only the quoted expansion of P_K − M_K; besides these, my own report on A7/A8. Read in the permitted sources: `constructor_A.md` to `constructor_A5.md`, `blind_reconstruction_A5.md` (F = 0; not used in the proofs) and `code_A5/r26.py` of `maximal-sections-cartan`, and `constructor_A5.md` of `constant-maximal-sections-2`. Not opened: `constructor_A2.md`, `constructor_A7.md` to `constructor_A11.md` of `constant-maximal-sections-2`, any audit or blind report on the eight statements.
