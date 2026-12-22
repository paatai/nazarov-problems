Curated by Paata Ivanisvili

# What is left after `constructor_A4.md`: positivity after integration in x (a question, one negative remark, experiments)

Constructor A, Tuesday 22 December 2026, 11:52 PT. Short note, not a report. Notation of `constructor_A4.md` (= [A4]) and `constructor_A.md` (= [A]). For ρ>=0 bounded with compact support let

    T_W(ρ) = ∫ R^sρ.(K_W*ρ) ρ dx.

**Why this form.** By [A4, Theorems A4.2 and A4.5], if the exponent of W' increases with the scale, T_W is not the integral of a form 𝒬_x(ρ) that is non-negative for each x, for no null part of natural size. The proof of N052(a) in [A] uses only the integrated inequality T_W(ν)>=c·(square functions) for the measure ν=χ_Rμ itself. So the remaining question is about T_W on ρ>=0.

**Question.** Let W'>0 be such that its local exponent -rW''(r)/W'(r) lies between s and s+2 for all r, for example W'(r)=r^{-s-κ_1}(1+r)^{-(κ_2-κ_1)} with 0<κ_1<κ_2<2. Is T_W(ρ)>=0 for all ρ>=0? If yes, is there a lower bound by the distance of ρ to 2-planes, as in [A, Section 7B] for κ<κ_c?
(If ρ_t is the gradient flow of the Riesz energy ½∬|x-y|^{1-s}dρdρ/(s-1), ∂_tρ=-div(ρR^sρ), then T_W(ρ_t) is the time derivative of ½∬W(|x-y|)dρ_tdρ_t. So the question is whether the second, repulsive energy -½∬Wdρdρ decreases along the first flow.) For W'(r)=r^{-s-κ}, 0<κ<2, s<=3, s+κ<d, and for sums of such kernels, T_W>=0 by [A, Theorem 4].

**Remark 1 (kernels that are smooth at 0 do not work) [proved].** *Let 1<s<d, let W be radial and of class C^2 on R^d with bounded second derivatives, and ΔW(x_0)<0 for some x_0 != 0. Then T_W(ρ)<0 for some ρ>=0 in C_c^∞(R^d).*
Proof. Let σ>=0 be radial, in C_c^∞(R^d\{0}), ∫σ=1, with ∫ΔWσ<0, and η>=0 radial and radially decreasing in C_c^∞(R^d), ∫η=1, η_h=h^{-d}η(./h). Put ρ=mη_h+σ with m>0 so small that D:=mΔW(0)+∫ΔWσ<0. The field K_W*ρ=∇(W*ρ) vanishes at 0, is C^1 uniformly in h, and its derivative at 0 tends to (D/d)·Id as h->0, by symmetry. The field R^s(mη_h) is mh^{-s}F(x/h), where F=K_s*η is radial and points outwards (reflect in the hyperplanes that separate x from 0; K_s decreases with the distance and η is radially decreasing). So
∫R^s(mη_h).(K_W*ρ)mη_hdx = m^2h^{1-s}[(D/d)∫F(x).xη(x)dx+o(1)] -> -∞, because s>1. The other part of T_W(ρ), ∫R^s(mη_h).(K_W*ρ)σdx+∫R^sσ.(K_W*ρ)ρdx, stays bounded. QED
The condition holds for K_W=K_{s+κ}*φ_ε*φ_ε if s+κ>d-1, since then ∫ΔW=0. For d=3, s>=4/3, κ>s this is the case. So for d=3 the mollified expressions J^0(κ,ε;ν) of [A, 10.5] are not non-negative for fixed ε and all ν; in (RP) the limit ε->0 with fixed ν is essential.
In general the reason is that a kernel W' that is much smaller at small scales than r^{-s} does not see the self-repulsion of small clusters.

**Remark 2 (near a plane) [computation].** For ρ=(1+εf)H^2|_P (P a 2-plane, f in C_c^∞(P)), R^s and K_W* vanish on the constant part, and T_W=ε^2∫_PR^sf.(K_W*f)dx+O(ε^3). If -W is a superposition of Gaussians e^{-b|x|^2} with positive coefficients (for example for W'(r)=r^{-s-κ_1}(1+r^2)^{-(κ_2-κ_1)/2}), the quadratic term is positive for f != 0, because the Fourier transforms of the two potentials have the same sign. So the planes, which are null, are not an obstruction at second order.

**Experiments [numerical, exploratory; scripts and output in `code_A6/`].**
(a) Densities on a 2-plane that depend on one variable: minimization of T_W(f)/∫f^3 over f>=0 (160 cells, smoothing over 2 cells) for (s,κ_1,κ_2)=(1.4,1.1,1.1), (1.4,1.1,1.55), (1.49,1.0,1.5), (1.49,0.3,1.5): the minima found were between 0.59 and 1.19.
(b) Sums of 2 to 4 Gaussian clusters in R^3: the correlation of the fields R^sρ and K_W*ρ in L^2(ρ), 520 random configurations each and a local minimization, for (s,κ_1,κ_2)=(1.45,1.5,1.5), (1.45,0.9,1.5), (1.45,0.9,1.9), (1.49,0.1,1.95): no negative value.
(c) Control for Remark 1, W(x)=-e^{-|x|^2}, a cluster of mass 0.008 and radius h in the centre of 14 clusters of radius 0.5 and total mass 1 at distance 2.2: T_W=0.0024, 0.0011, -0.0016, -0.0092 for h=10^{-6}, 10^{-8}, 10^{-9}, 10^{-10}.
The test (b) is not very sensitive: it also finds no negative value for the kernel with κ_1=0.1, κ_2=8. So these experiments are only weak evidence for a positive answer.
