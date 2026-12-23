Curated by Paata Ivanisvili

# Independent blind reconstruction of `blind_statements_A.md` (ball, chords or sections, brightness)

* Statements file: md5 `4626059b1dd3c96369a2f22bb6936656`, read 07:12 PT, 22 December 2026.
* Level 1 throughout: the hints file and all other files of the folder were not opened (log in section 11). All proofs below are my own and were written down before the literature search.
* Code in `code_blind_A/` (rigorous parts: `verify.cpp` with `certificates.txt`, `check_small_c.py`, `check_pinching.py`; the other scripts are searches or tests).

## 0. Verdicts

| statement | verdict | remarks |
|---|---|---|
| Claim 1 (d = 3, equal chords, constant brightness) | VALID | full proof for all convex bodies, sections 1, 3–7; one step (a pointwise inequality in 2 or 3 variables, for 63 intervals of the parameter c) is verified by my own interval arithmetic program; the range of the parameter near the ball is done by hand |
| Claim 2 (d = 3, equal central sections, constant brightness) | VALID | same proof with other constants |
| Claim 3 (odd φ, every d ≥ 3) | VALID | full proof by hand, section 2 (one page) |
| Claim 4, local statement | VALID | full proof by hand, section 8; it works exactly for k > (d−1)/2 |
| Claim 4, last sentence (k = d−1, constant 4d/(d+1)²) | VALID | full proof, section 9; by hand for d ≥ 14, with a rigorous interval check of an explicit inequality in one variable and one parameter for 3 ≤ d ≤ 20 |

## 1. Regularity and the pointwise relations (all dimensions, no smoothness assumed)

**Notation.** σ is the surface measure of S = S^{d−1}, m = d−1 its dimension, κ_m the volume of the unit ball of R^m. K is a convex body with o ∈ int K, ‖·‖ its gauge, ρ = 1/‖·‖ its radial function (homogeneous of degree −1 on R^d∖{o}), h its support function, n(θ) the outer normal at the point ρ(θ)θ. k is an integer, 1 ≤ k ≤ d−1.

**The two hypotheses.**

(S_k) ρ^k(θ)+ρ^k(−θ) is constant on S; after a dilatation the constant is 2. For k = 1 this says that all chords through o have length 2. For k ≥ 2 it is equivalent to "all k-dimensional central sections have the same volume": |K∩E| = (1/k)∫_{S∩E}ρ^k, and the spherical Radon transform over the great subspheres S∩E, dim E = k, is injective on even continuous functions (Funk, Helgason).

(B) |K|u^⊥|_{d−1} = cκ_m for all u ∈ S, with a constant c > 0 (c = R^{d−1} for a ball of radius R).

Write ρ^k = 1+w. By (S_k), w is odd: w(−θ) = −w(θ).

**Lemma 1.** Under (S_k), w ∈ C^{1,1}(S); ∂K is a C^{1,1} hypersurface.

*Proof.* Let u = ‖·‖, a convex function, and let U be a small ball with centre on S; there u ≥ α > 0 and u is L-Lipschitz. If u is smooth, D²(u^{−k}) = −k u^{−k−1}D²u + k(k+1)u^{−k−2}∇u⊗∇u ≤ C with C = k(k+1)α^{−k−2}L². By mollification, u^{−k} − C|x|²/2 is concave in U for every convex u with these bounds. So ρ^k is semiconcave near S, and so is x ↦ ρ^k(−x). By homogeneity ρ^k(x) = 2|x|^{−k} − ρ^k(−x), hence ρ^k is also semiconvex. A function which is semiconcave and semiconvex is C^{1,1}. ∎

**Lemma 2.** Assume (S_k) and (B). The surface area measure S_K has a density f with respect to σ, and for σ-almost every n
  0 < f(n) < 2c, f(n)+f(−n) = 2c.  (1.1)
If κ(x) is the Gauss–Kronecker curvature of ∂K at x (it exists a.e.) then f(n(θ)) = 1/κ(ρ(θ)θ) for σ-a.e. θ. If E ⊂ S is a null set then {θ : n(θ) ∈ E} is a null set, and if A ⊂ S is a null set then n(A) is a null set.

*Proof.* By Cauchy's formula |K|u^⊥| = ½∫|⟨n,u⟩|dS_K(n), and ½∫|⟨n,u⟩|dσ(n) = κ_m. So the even measures S_K+S_{−K} and 2cσ have the same cosine transform; by the injectivity of the cosine transform on even finite signed measures (Aleksandrov) they are equal. Hence S_K ≤ 2cσ, S_K = fσ, 0 ≤ f ≤ 2c and f(n)+f(−n) = 2c a.e. The Gauss map ν: ∂K → S is Lipschitz by Lemma 1, onto, and its Jacobian is κ. For σ-a.e. n the set ν^{−1}(n) is a single point (h is differentiable at almost every n). By the area formula ∫_{ν^{−1}(E)}κ dH^{m} = σ(E) for Borel sets E, and S_K(E) = H^m(ν^{−1}(E)) = ∫_E f dσ. The last formula shows that null sets E have null preimages; the images of null sets are null because ν is Lipschitz. If f = 0 on E then H^m(ν^{−1}(E)) = 0, so E = ν(ν^{−1}(E)) is a null set; therefore f > 0 a.e., and f < 2c a.e. by (1.1). Finally, for compact A ⊂ ∂K, A and ν^{−1}(ν(A)) differ by a null set, so ∫_A f(ν)κ dH^m = ∫_{ν(A)}f dσ = H^m(A). Hence f(ν)κ = 1 a.e. The map θ ↦ ρ(θ)θ is bi-Lipschitz, so everything can be said in terms of θ. ∎

**Lemma 3 (formulas).** Let p_± = |∇w|/(k(1±w)), ρ_± = (1±w)^{1/k}, all functions evaluated at θ. For a.e. θ, with f_± = f(n(±θ)), h_± = h(n(±θ)):

* surface element: |N(±θ)| = ρ_±^{m}√(1+p_±²), where N(θ) = ρ^{m−1}(ρθ−∇ρ) is the normal of length equal to the surface element;
* h_± = ρ_±/√(1+p_±²);
* f_± = ρ_±^{m}(1±w)^{m}(1+p_±²)^{(d+1)/2}/det D_±, where D_± = (1±w)δ + ((k+1)/k²)∇w⊗∇w/(1±w) ∓ ∇²w/k is a positive definite m×m matrix (on the tangent space of S at θ);
* (det D_+)^{1/m}+(det D_−)^{1/m} ≤ 2(det D̄)^{1/m}, D̄ = δ+((k+1)/k²)∇w⊗∇w/(1−w²).  (1.2)
* c is the mean value of |N| over S.

*Proof.* Put x = ρθ. In normal coordinates at θ: x_i = ρ_iθ+ρe_i, x_{ij} = (ρ_{ij}−ρδ_{ij})θ+ρ_ie_j+ρ_je_i. The normal is (ρθ−∇ρ)/Q, Q² = ρ²+|∇ρ|²; the first fundamental form is ρ²δ+∇ρ⊗∇ρ, with determinant ρ^{2(m−1)}Q²; the second fundamental form is (ρ²δ+2∇ρ⊗∇ρ−ρ∇²ρ)/Q ≥ 0. So the surface element is ρ^{m−1}Q, h = ρ²/Q and κ = det(ρ²δ+2∇ρ⊗∇ρ−ρ∇²ρ)/(ρ^{2(m−1)}Q^{m+2}). With ρ = (1+w)^{1/k}, P = ∇w/(k(1+w)): ∇ρ = ρP, ∇²ρ = ρ[∇²w/(k(1+w)) + (1−k)P⊗P], so ρ²δ+2∇ρ⊗∇ρ−ρ∇²ρ = ρ²[δ+(k+1)P⊗P−∇²w/(k(1+w))] = ρ²D_+/(1+w). This gives the formulas at θ. At −θ one has to replace w by −w: the odd function w satisfies ∇w(−θ) = ∇w(θ) as vectors of R^d, and its Hessian at −θ, transported to θ by the antipodal map, is −∇²w(θ). Convexity gives D_± ≥ 0, and det D_± ≠ 0 a.e. since f < ∞. (D_++D_−)/2 = D̄ because 1/(1+w)+1/(1−w) = 2/(1−w²). (1.2) is Minkowski's determinant inequality. The last statement: S_K(S) = ½(S_K+S_{−K})(S) = cσ(S), and S_K(S) = ∫|N|dσ. ∎

**The case d = 3 in explicit form.**

*Claim 1 (k = 1).* w = φ = ρ−1. Let γ = |∇φ|, ρ_± = 1±φ, Q_± = √(ρ_±²+γ²). Then |N(±θ)| = ρ_±Q_±, h_± = ρ_±²/Q_±, f_± = Q_±⁴/det D_±, and (1.2) becomes
  Q_+²/√f_+ + Q_−²/√f_− ≤ 2√r, r = 1+2γ²/(1−φ²).  (1.3)

*Claim 2 (k = 2).* ρ² = 1+w. Let g = ½|∇w|, a_± = 1±w, Q_± = √(a_±²+g²). Then |N(±θ)| = Q_±, h_±² = a_±³/Q_±², f_± = Q_±⁴/(a_± det D_±), and (1.2) becomes
  Q_+²/√(a_+f_+) + Q_−²/√(a_−f_−) ≤ 2√r, r = 1+3g²/(1−w²).  (1.4)

*Excess.* Let e(θ) = |N(θ)|+|N(−θ)|−2. In Claim 1, e = ρ_+Q_++ρ_−Q_−−2 = 2φ²+γ²[ρ_+/(Q_++ρ_+)+ρ_−/(Q_−+ρ_−)] ≥ 0; in Claim 2, e = Q_++Q_−−2 = g²[1/(Q_++a_+)+1/(Q_−+a_−)] ≥ 0. On the set {w = 0} we have ∇w = 0 a.e., so e = 0 there. With P = {w > 0}, |P| ≤ 2π,
  4π(c−1) = ∫_P e dσ.  (1.5)
So c ≥ 1, and c = 1 forces e = 0 a.e., that is w = 0 (in Claim 2: ∇w = 0, so w is constant and odd). **Therefore it is enough to exclude c > 1.**

## 2. Claim 3

Let m = d−1 ≥ 2, G(u) = ∫_{C_u}(∂_uφ)², T = ∇φ⊗∇φ (a symmetric 2-tensor on S, of class C²), Rψ(u) = ∫_{C_u}ψ. Since φ is odd, ∇φ(−θ) = ∇φ(θ), T and |∇φ|² are even.

**Step 1: (Δ+m)G = R[E], E = div div T+|∇φ|².** Let τ_{ij} be the extension of T to R^d∖{o}, homogeneous of degree 0 (so τ(x)x = 0). For ξ ≠ 0 put F(ξ) = ∫_S τ_{ij}(θ)ξ_iξ_jδ(⟨θ,ξ⟩)dσ(θ) = |ξ|^{−1}∫_{C_{ξ/|ξ|}}τ_{ij}ξ_iξ_j. F is homogeneous of degree 1 and F = G on S, so Δ_{R^d}F = (Δ_S+(d−1))G on S. For a tangent field V on S and a C¹ function ψ: R → R one has div_S(Vψ(⟨θ,ξ⟩)) = ψ div V+ψ′⟨V,ξ⟩; hence, in the sense of distributions in ξ ≠ 0, ∫⟨V,ξ⟩δ′(⟨θ,ξ⟩) = −∫div V δ(⟨θ,ξ⟩). Differentiate F twice; ∂_l δ(⟨θ,ξ⟩) = θ_lδ′, and τθ = 0, |θ| = 1:
 Δ_ξF = ∫[2 tr T δ + 4(τξ)·θ δ′ + τ_{ij}ξ_iξ_jδ″] = ∫[2 tr T δ+τ_{ij}ξ_iξ_jδ″].
With V = T ξ^{tan} (ξ^{tan} is the tangential part of ξ; ⟨V,ξ⟩ = τ_{ij}ξ_iξ_j) and ∇ξ^{tan} = −⟨θ,ξ⟩ id: div V = ⟨div T,ξ⟩−⟨θ,ξ⟩tr T. So ∫τξξδ″ = −∫div V δ′ = −∫⟨div T,ξ⟩δ′+∫tr T⟨θ,ξ⟩δ′ = ∫div div T δ−∫tr T δ, since tδ′(t) = −δ(t). The sum is ∫(div div T+tr T)δ, and tr T = |∇φ|². (φ ∈ C³, so T ∈ C² and all integrations by parts are classical for smooth approximations of δ.) ∎

**Step 2.** Assume G ≡ c₀. Then R[E] = mc₀ is constant, E is even and continuous, and R is injective on even functions, so E ≡ c₁ := mc₀/|S^{d−2}| ≥ 0. With div T = Δφ∇φ+½∇|∇φ|², div div T = (Δφ)²+⟨∇φ,∇Δφ⟩+½Δ|∇φ|², and Bochner's formula ½Δ|∇φ|² = |∇²φ|²+⟨∇φ,∇Δφ⟩+(m−1)|∇φ|² (Ric = m−1), we get
 E = |∇²φ|²+(Δφ)²+2⟨∇φ,∇Δφ⟩+m|∇φ|² ≡ c₁.  (2.1)
(φ ∈ C³, so Δφ ∈ C¹, |∇φ|² ∈ C² and all terms are classical.)

**Step 3.** The integral of a divergence is 0, so the mean value of |∇φ|² is c₁. Let y = Δφ, a C¹ function. At a maximum point of |y| we have ∇y = 0 and by (2.1) and |∇²φ|² ≥ y²/m: (1+1/m)y² ≤ c₁. So sup y² ≤ mc₁/(m+1). On the other hand φ is odd, so it has mean value 0, and since the first positive eigenvalue of −Δ is m, avg y² ≥ m·avg|∇φ|² = mc₁. Hence mc₁ ≤ mc₁/(m+1), c₁ = 0, ∇φ = 0, and φ = 0 as φ is odd. ∎

*Remarks.* (i) Only "φ has mean value 0" and "T is even" were used at the end, and the oddness enters through the injectivity of R. For even φ the statement is trivial in the other direction: T is again even (∇φ(−θ) = −∇φ(θ)), the same proof works, so **the conclusion for even φ is φ = const**; oddness can be replaced by "φ is odd or even". (ii) For d = 3 there is a second proof with E = Δ|∇φ|²+2det∇²φ and the maximum of |∇φ|².

## 3. Claims 1 and 2: plan

Let M = max w (M = max φ in Claim 1). M < 1. I assume c > 1 and derive a contradiction, in two steps.

* **Step 1** (section 5): f ≤ λh^k+X_λ almost everywhere, for each λ > 0, with explicit constants X_λ = X_λ(c,M) of the order √(c−1) for λ = 2 (k = 1), λ = 1 (k = 2). It comes from a comparison of the essential infimum and the essential supremum of f−λh^k.
* **Step 2** (section 6): the body −K∩cone(P) lies inside K∩cone(P), and its curvature is bounded below by Step 1. The first variation of the area gives an integral inequality which bounds c−1 above by C·X². For all possible c this is smaller than c−1.

## 4. A priori bounds for c and M

(4.1) **h ≥ (1−M)^{1/k}** on S, because min ρ^k = 1−M, so the ball of radius (1−M)^{1/k} with centre o is contained in K. In particular h_±^k ≥ 1−M.

(4.2) Let w(θ₀) = M. The point −(1−M)^{1/k}θ₀ of ∂K is a nearest boundary point to o, so K has there a supporting plane orthogonal to θ₀: K ⊂ {⟨x,θ₀⟩ ≥ −(1−M)^{1/k}}. If t < π/2 is the angle between θ and θ₀, ρ(−θ)cos t ≤ (1−M)^{1/k}, so
  w(θ) ≥ 1−(1−M)/cos^k t.  (obstacle)

(4.3) *Upper bounds of c.* For u ⟂ θ₀ the projection K|u^⊥ lies in the disc of radius (1+M)^{1/k} and in the half plane ⟨x,θ₀⟩ ≥ −(1−M)^{1/k}. So πc ≤ (π/2)(1+M)^{2/k}+2(1−M²)^{1/k}, i.e.
  Claim 1: c ≤ (1+M)²/2+(2/π)(1−M²); Claim 2: c ≤ (1+M)/2+(2/π)√(1−M²) ≤ ½+√(¼+4/π²) < 1.3096.

(4.4) *Lower bounds from the projection along θ₀.* By (obstacle), K contains at the angle t from θ₀ a point with distance ρ(θ)sin t from the axis. Claim 1: ρ(θ)sin t ≥ 2sin t−(1−M)tan t, with maximum 2(1−((1−M)/2)^{2/3})^{3/2} (at cos³t = (1−M)/2); Claim 2: ρ²sin²t ≥ (2−(1−M)/cos²t)sin²t, with maximum (√2−√(1−M))². So K|θ₀^⊥ contains a disc and
  Claim 1: c ≥ 4(1−((1−M)/2)^{2/3})³; Claim 2: c ≥ (√2−√(1−M))².

(4.5) *Claim 1:* **c ≥ ((1+M)^{4/3}+(1−M)^{4/3})³/8 ≥ 1+(2/3)M².** Apply the argument of section 5 to Φ_λ = f−λh and let λ → ∞. There are points θ_λ (in any prescribed set of full measure) with Φ_λ(n(θ_λ)) ≤ ess inf Φ_λ+1/λ and Φ_λ(n(θ_λ))+Φ_λ(n(−θ_λ)) ≤ 2c−2λ+1/λ. The second inequality, f ≥ 0 and h_± ≤ ρ_±, h_++h_− ≤ 2 give h_++h_− → 2, hence h_±−ρ_± → 0 and γ → 0, and f_++f_− ≤ 2c+1/λ. The first one, ess inf Φ_λ ≤ 2c−λmax h and max h = 1+M give h_+ → 1+M, hence φ(θ_λ) → M. In the limit (1.3) gives α₁y₁+α₂y₂ ≤ 2 with α_{1,2} = (1±M)², y = f^{−1/2}, y₁^{−2}+y₂^{−2} ≤ 2c. By Hölder's inequality α₁^{2/3}+α₂^{2/3} ≤ (α₁y₁+α₂y₂)^{2/3}(y₁^{−2}+y₂^{−2})^{1/3} ≤ 2^{2/3}(2c)^{1/3}. This is the first inequality. The second: all even Taylor coefficients of (1+M)^{4/3} are ≥ 0, so (1+M)^{4/3}+(1−M)^{4/3} ≥ 2+(4/9)M².

(4.6) *Claim 2:* **c−1 ≥ l(1−(1−M)/u₁²)−∫₀^{u₁}(1−√(1−4l²/(1−u²)))du** for all u₁ ∈ (√(1−M),1), 0 ≤ l ≤ ½√(1−u₁²). *Proof.* Q_++Q_− ≥ 2√(1+g²) by convexity of t ↦ √(t²+g²), so by (1.5) 2π(c−1) ≥ ∫_P(√(1+|∇w|²/4)−1). Let w* be the decreasing rearrangement of w_+ on the hemisphere {t ≤ π/2} (t is the distance from the pole); w*(π/2) = 0 since |P| ≤ 2π. By the Pólya–Szegő inequality on the sphere, with p = −dw*/dt, c−1 ≥ ∫₀^{π/2}(√(1+p²/4)−1)sin t dt. By (obstacle) w* ≥ 1−(1−M)/cos²t. For cos t₁ = u₁ and l ≤ ½sin t₁ use sin t(√(1+p²/4)−1) ≥ lp−(sin t−√(sin²t−4l²)) on (t₁,π/2) and ∫_{t₁}^{π/2}p = w*(t₁) ≥ 1−(1−M)/u₁²; finally u = cos t. ∎

(4.7) *Range of c.* **Claim 1: c < 1.84.** Let l(M) and u(M) be the bounds of (4.4) and (4.3); both increase in M. For M ≤ 0.783: c ≤ u(0.783) < 1.84. For the grid 0.783, 0.785, 0.79, 0.80, 0.82, 0.85, 0.90, 1.0 one has l(M_i) > u(M_{i+1}) (checked with interval arithmetic by the program), so M ≥ 0.783 is impossible. **Claim 2: c < 1.3096** by (4.3).

## 5. Step 1

Let λ > 0 and Φ(n) = f(n)−λh(n)^k. Since h(±n) ≥ ρ(±n), h(n)^k+h(−n)^k ≥ 2 and by (1.1)
  Φ(n)+Φ(−n) ≤ S := 2c−2λ for a.e. n.
Let i = ess inf Φ, s = ess sup Φ. For δ > 0 the set {Φ > s−δ} has positive measure, and on its antipodal set Φ ≤ S−s+δ. So i+s ≤ S. The set E_δ = {n : Φ(n) < i+δ} has positive measure, so by Lemma 2 {θ : n(θ) ∈ E_δ} has positive measure, and for almost all θ in this set
  Φ_+ ≤ i+δ, Φ_− ≤ s, Φ_++Φ_− ≤ S+δ, s ≤ S−i ≤ S−Φ_++δ, where Φ_± := f_±−λh_±^k = Φ(n(±θ)).
(n(−θ) is in general different from −n(θ); only Φ_− ≤ s is used at −θ.) All quantities stay in a compact set (0 < f_± ≤ 2c, and (1.3), (1.4) keep f_± away from 0), so for δ → 0 we get:

**Lemma 4.** f ≤ λh^k+X_λ a.e., where X_λ = max(S−Φ_+) over all (w,|∇w|,x), x ∈ (−1,1), with |w| ≤ M, h_±^k ≥ 1−M, f_± ≤ 2c, Φ_++Φ_− ≤ S, where in the two claims
 Claim 1: f_± = Q_±⁴/(r(1±x)²); Claim 2: f_± = Q_±⁴/(a_± r(1±x)²).

(Define x by 1+x = Q_+²/√(rf_+), resp. Q_+²/√(ra_+f_+). By (1.3), (1.4) the true f_− is at least the expression with 1−x. So Φ_++Φ_− ≤ S remains true for the expressions.) X_λ is non-decreasing in c and in M.

## 6. Step 2

**First variation.** Consider the surface −∂K over P, y(θ) = ρ_−(θ)θ, θ ∈ P = {w > 0}, H its mean curvature (mean of the principal curvatures), H = H(−θ). The first variation of the area ∫ρ√(ρ²+|∇ρ|²) in the direction ζ gives, for a Lipschitz function ζ which vanishes outside P,
 ∫_P[ζ(2ρ_−²+|∇ρ_−|²)+ρ_−⟨∇ρ_−,∇ζ⟩]/√(ρ_−²+|∇ρ_−|²) = ∫_P 2Hρ_−²ζ
(ρ_− ∈ C^{1,1}, so this is an integration by parts). With ζ = s(w)/ρ_−, where s: [0,M] → [0,∞) is piecewise C¹ and s(0) = 0, it becomes
 Claim 1: ∫_P s′(φ)γ²/Q_− = ∫_P 2s(φ)[ρ_−/Q_−−ρ_−H];  (6.1)
 Claim 2: ∫_P s′(w)g²/Q_− = ∫_P s(w)[a_−/Q_−−√a_− H].  (6.2)

**Lower bound of H.** Let e₁ = ∇w/|∇w| and let A₁₁, A₂₂ be the diagonal entries of D_−. Then 2H = tr(I^{−1}II) gives
 Claim 1: ρ_−H = [ρ_−²A₁₁/Q_−²+A₂₂]/(2Q_−); Claim 2: √a_− H = [a_−²A₁₁/Q_−²+A₂₂]/(2Q_−).
Let F_± = min{2c, min_λ(λh_±^k+X_λ)} for finitely many λ; f_± ≤ F_± by Lemma 4. With b_± := Q_±⁴/F_± (Claim 1), b_± := Q_±⁴/(a_±F_±) (Claim 2) we have det D_± ≥ b_±. Put y = A₂₂. D_+ ≥ 0 and D_++D_− = 2diag(r,1) give y ∈ (0,2), A₁₁ ≥ b_−/y and 2r−A₁₁ ≥ b_+/(2−y). Hence
  b_−/y+b_+/(2−y) ≤ 2r  (6.3)
and
 Claim 1: ρ_−H ≥ [ρ_−²Q_−²/(F_−y)+y]/(2Q_−); Claim 2: √a_− H ≥ [a_−Q_−²/(F_−y)+y]/(2Q_−).

**Symmetrisation.** Let Ψ(p) = √(1+2p²)−1, 0 < s₀ < 1/√2,
 V(s₀) = 2π∫₀¹(1−√(1−2s₀²(1−u)/(1+u)))du.
If v is a Lipschitz function which vanishes outside P, |P| ≤ 2π, then
  ∫_P[Ψ(|∇v|)−2s₀v] ≥ −V(s₀).  (6.4)
*Proof.* Replace v by v_+, and then v_+ by its decreasing rearrangement v* on the hemisphere: ∫v does not change and ∫Ψ(|∇v|) does not increase (Pólya–Szegő on S², Ψ convex, increasing, Ψ(0) = 0). With p = −dv*/dt ≥ 0 and v*(π/2) = 0, ∫v* = 2π∫₀^{π/2}p(1−cos t)dt, so the left side is ≥ 2π∫₀^{π/2}[Ψ(p)−2s₀tan(t/2)p]sin t dt ≥ −2π∫₀^{π/2}(1−√(1−q²/2))sin t dt, q = 2s₀tan(t/2) < √2, because sup_p(qp−Ψ(p)) = 1−√(1−q²/2). Put u = cos t. ∎

**Lemma 5.** Let L > 0, let s ≥ 0 and κ be continuous piecewise linear functions on [0,M] with s(0) = κ(0) = 0. Suppose that for all w ∈ [0,M], all |∇w| with h_−^k ≥ 1−M and all y ∈ (0,2) with (6.3)
  𝒢 := L·e−s′(w)·flux+s(w)·br+Ψ(κ′(w)|∇w|)−2s₀κ(w) ≤ 0,  (6.5)
where flux = γ²/Q_− (Claim 1), g²/Q_− (Claim 2), and br = [2ρ_−−ρ_−²Q_−²/(F_−y)−y]/Q_− (Claim 1), br = [a_−−½a_−Q_−²/(F_−y)−½y]/Q_− (Claim 2). Then c−1 ≤ V(s₀)/(4πL).

*Proof.* Integrate (6.5) at the true values over P. By (6.1), (6.2) and the lower bound of H, −∫s′·flux+∫s·br ≥ 0. By (6.4) with v = κ(w) the last two terms have integral ≥ −V(s₀). By (1.5) ∫_P e = 4π(c−1). (At the values of w where s′ or κ′ jumps, ∇w = 0 a.e. on the level set and the terms with s′, κ′ vanish.) ∎

## 7. Conclusion of the proof of Claims 1 and 2

### 7.1 Small c−1, by hand

The constants of this subsection are checked with interval arithmetic in `code_blind_A/check_small_c.py`.

Elementary inequality: t^{−1/2} ≥ 1−(t−1)/2+b(t−1)² with b = 1/5 on (0,2.05], and with b = 3/8−(5/16)η on (0,1+η]. (Second one: the third Taylor polynomial of t^{−1/2} at 1 is a lower bound. First one: true for t ≤ 1; for t ≥ 1 the difference has the second derivative ¾t^{−5/2}−0.4, first positive and then negative, it vanishes with its derivative at 1 and is positive at 2.05.)

**Claim 1, 0 < c−1 = ε² ≤ 2·10^{−5}.** By (4.5) M ≤ 1.2248ε ≤ 0.0055. By (4.1) at the side where ρ_± ≤ 1: γ² ≤ (1−M)^{−2}−1 ≤ 0.01105. Take λ = 2 in section 5 and a triple as in Lemma 4; put X = X_2+1 = 2c−3−f_++2h_+. Let f_+ = 1−s. Since h_± ≤ ρ_± and h_++h_− ≤ 2, the constraint Φ_++Φ_− ≤ 2c−4 gives f_++f_− ≤ 2c, so f_− ≤ 1+s+2ε² < 2c, and X ≤ 2ε²+2φ+s. Let μ = γ²/(1−φ²+γ²) ≤ 0.011. From √r ≤ 1+γ²/(1−φ²),
 Q_±²/√r ≥ (1−φ²)(ρ_±²+γ²)/(1−φ²+γ²) = ρ_±²∓2φρ_±μ =: P_±,
P_++P_− = 2+2φ²(1−2μ), P_+−P_− = 4φ(1−μ), and 0.988 ≤ P_± ≤ 1.012. (1.3) gives 2 ≥ P_+(1−s)^{−1/2}+P_−(1+s+2ε²)^{−1/2}, so by the elementary inequality
 2φ²(1−2μ)+2φ(1−μ)s+b[P_+s²+P_−(s+2ε²)²] ≤ P_−ε².  (7.1)
*First pass,* b = 1/5 (all arguments are < 2c < 2.05): with |φ| ≤ 1.2248ε we get |s| ≤ 6.6ε. *Second pass,* b = 0.3657: with z = s+2φ the left side is, up to 4bP|s|ε², at least φ²(2−4μ−4+4C)−|φz|(4C−2+2μ)+Cz² with C = 2b·min P = 0.723, which is ≥ 0.46z². The result is z ≤ 1.488ε and **X ≤ 1.497ε**.
*Step 2.* By Lemma 4, f_− ≤ 2h_−−1+X ≤ 1−2φ+X and H ≥ f_−^{−1/2}, so ρ_−/Q_−−ρ_−H ≤ 1−(1+(X−φ²)/(1−φ)²)^{−1/2} ≤ X/(2(1−M)²). In (6.1) take s(φ) = φ; by (4.1) Q_− ≤ ρ_−²/(1−M) ≤ 1/(1−M). So (1−M)³∫_Pγ² ≤ X∫_Pφ. For |P| ≤ 2π, (∫_Pφ)² ≤ T∫_P|∇φ|² with T = 2π(2log2−1), the torsional rigidity of the hemisphere (the torsion function is 2log(√2cos(t/2))), and ∫_Pφ² ≤ ½∫_P|∇φ|² (Faber–Krahn; the first Dirichlet eigenvalue of the hemisphere is 2). Hence ∫_Pγ² ≤ TX²(1−M)^{−6}, and by (1.5) and e ≤ 2φ²+γ²: 4π(c−1) ≤ 2∫_Pγ², i.e.
 c−1 ≤ (2log2−1)(1−M)^{−6}X² ≤ 0.894(c−1). Contradiction.

**Claim 2, 0 < c−1 = ε² ≤ 1.17·10^{−5}.** *Bound of M.* (4.6) at M = 0.0212 is larger than 1.17·10^{−5} (checked by the program `verify.cpp`), and the right side of (4.6) is non-decreasing in M; so M < 0.0212. By (4.1) at the side where a_± ≤ 1: g² ≤ M/(1−M) ≤ 0.0217, hence √(1+g²)−1 ≥ 0.497g² and, as in (4.6), 2π(c−1) ≥ 0.124∫_P|∇w|². With tan²t₁ = M/(10(1−M)) we have w*(t₁) ≥ 0.9M by (obstacle), sin²t₁ ≥ M/10, ∫_{t₁}^{π/2}dt/sin t = log cot(t₁/2) ≤ ½log(40/M), so ∫_P|∇w|² ≥ 2π(0.9M)²·2/log(40/M) and ε² ≥ 0.2M²/log(40/M). Since M²log(40/M) ≤ 0.2·0.131² for M ≤ 0.0212, this gives M² ≤ 0.131ε.
*Step 1.* λ = 1, X = X_1 = 2c−2−f_++h_+². Let f_+ = h_+²−s; then X = 2ε²+s and f_− ≤ h_−²+s+2ε². Let U_± = Q_±²/(h_±√(a_±r)) = a_±(1+g²/a_±²)^{3/2}/√r. By Bernoulli's inequality (1+g²/a_±²)^{3/2} ≥ 1+3g²/(2a_±²), and √r ≤ 1+3g²/(2(1−w²)), so
  U_++U_− ≥ [2+3g²/(1−w²)]/[1+3g²/(2(1−w²))] = 2.  (7.2)
(1.4) reads 2 ≥ U_+(f_+/h_+²)^{−1/2}+U_−(f_−/h_−²)^{−1/2}; f_− may be replaced by h_−²+s+2ε² (< 2.05h_−², because s < h_+² ≤ 1+M). With the elementary inequality, (7.2), U_±/h_±⁴ ≥ 1/a_±, 1/a_++1/a_− ≥ 2 and U_−/h_−² ≤ (1+g²/a_−²)^{5/2} ≤ 1.058:
 2bs² ≤ 1.058ε²+[½|U_+/h_+²−U_−/h_−²|+4bε²/(1−M)]|s|, |U_+/h_+²−U_−/h_−²| ≤ (5/2)(1.0227)^{3/2}·4|w|g²/(1−w²)² ≤ 10.6M² ≤ 1.39ε.
b = 1/5 gives |s| ≤ 2.72ε, then b = 0.3719 gives |s| ≤ 1.751ε and **X ≤ 1.757ε**.
*Step 2.* f_− ≤ h_−²+X ≤ a_−+X, so the bracket in (6.2) is ≤ 1−(1+X/a_−)^{−1/2} ≤ X/(2a_−); take s(w) = w and Q_− ≤ a_−^{3/2}(1−M)^{−1/2} ≤ (1−M)^{−1/2}. Then ∫_P|∇w|² ≤ 2X(1−M)^{−3/2}∫_Pw, so ∫_P|∇w|² ≤ 4TX²(1−M)^{−3}. Since e ≤ ½g²(1/a_++1/a_−) = |∇w|²/(4(1−w²)), (1.5) gives c−1 ≤ ½(2log2−1)X²(1−M)^{−3}(1−M²)^{−1} ≤ 0.637(c−1). Contradiction.

### 7.2 The remaining range, by computer (rigorous)

`code_blind_A/certificates.txt` contains for a chain of intervals [c₁,c₂] the data (M, s₀, L, the numbers λ_j and X_{λ_j}, the nodal values of s and κ on 12 equal intervals of [0,M]). The program `code_blind_A/verify.cpp` proves with interval arithmetic (outward rounding, branch and bound, mean value forms) for every line:

1. max w < M for all bodies with c ≤ c₂ ((4.4), (4.5) in Claim 1; (4.4), (4.6) in Claim 2);
2. the numbers X_λ satisfy Lemma 4 for c = c₂ (3 variables);
3. (6.5) holds, with F_± computed for c = c₂ (3 variables w, |∇w|, y; near w = |∇w| = 0 in the factorised form 𝒢 = w𝒢₁+|∇w|²𝒢₂);
4. V(s₀) < 4πL(c₁−1).

By monotonicity in c, Lemma 5 excludes all c ∈ [c₁,c₂]. The 63 intervals of Claim 1 cover c−1 ∈ [1.04·10^{−5}, 0.84], the 22 intervals of Claim 2 cover c−1 ∈ [4.09·10^{−6}, 0.3096] (about 17 seconds on one core; output in `verify_output.txt`). The certificates were found with `make_certificates.py` (linear programming; not part of the proof). The geometric formulas of sections 1 and 6 were also tested with 50 digits on random non-symmetric smooth bodies (`check_formulas.py`). With 7.1 and (4.7) all c > 1 are excluded; so c = 1 and K is a ball with centre o. ∎

## 8. Claim 4, local statement

Let m = d−1, k an integer, m/2 < k ≤ m, β = m−k ∈ [0,m/2), λ = m/k ≥ 1. Normalise as in section 1: ρ^k = 1+w, w odd; put φ = w/k, ω = sup|w| = O(ε). In this section C is a constant depending only on d, and o(1) is a quantity whose absolute value is bounded by a function of d and ω which tends to 0 as ω → 0. If c = 1 then K is a ball (see (8.2)). **Assume c > 1.**

**8.1. Rough bounds.** h ≥ min ρ gives 1+p_±² ≤ (max ρ/min ρ)², so |∇φ|² = O(ω). D_± ≥ 0 and D_++D_− = 2D̄ = 2+O(ω), so the matrix A := ∇²φ (= ∇²w/k) is bounded a.e.: |A| ≤ C. Moreover, for a.e. θ
 |N(±θ)| = (1±w)^λ√(1+p_±²), p_± = |∇φ|/(1±w).
Since (1+w)^λ+(1−w)^λ−2 = λ(λ−1)w²(1+o(1)) and λ(λ−1)k² = mβ,
 2(c−1) = avg(|N(θ)|+|N(−θ)|−2) = (1+o(1))J, J := avg(|∇φ|²+βmφ²).  (8.2)
(If β = 0, then λ = 1 and the term with w² is absent.) In particular c ≥ 1, and c = 1 only for φ = 0.

**8.2. The essential infimum of Φ = f−λh^k.** As in section 5, h(n)^k+h(−n)^k ≥ 2, so Φ(n)+Φ(−n) ≤ 2c−2λ a.e., and for every δ > 0 there is a set of positive measure of points θ with
 Φ_++Φ_− ≤ 2c−2λ+δ, s := ess sup Φ ≤ 2c−2λ−Φ_++δ.
Take δ = ω(c−1) and fix such a θ. With P_± = ∇φ/(1±w), A_± = A/(1±w),
 f_± = (1±w)^λ(1+p_±²)^{(d+1)/2}/det(1+E_±), E_± = (k+1)P_±⊗P_±∓A_±; h_±^k = (1±w)(1+p_±²)^{−k/2}.

*(i) A = o(1) at this point.* For symmetric E with 1+E ≥ 0, |E| ≤ C: 1/det(1+E) ≥ exp(−tr E+c₁|E|²) ≥ 1−tr E+c₁|E|², c₁ = c₁(d) > 0. The first order terms in A cancel up to O(ω), so f_++f_− ≥ 2+c₁|A|²−Cω; also λ(h_+^k+h_−^k) ≤ 2λ. Hence c₁|A|² ≤ 2(c−1)+Cω+δ = o(1).

*(ii) β > 0.* Now 1/det(1+E) = 1−tr E+½(tr E)²+½|E|²+o(1)|E|². With y = tr A = Δφ and q = |∇φ|, a direct expansion gives
 f_++f_− = 2+λ(λ−1)w²+2(λ−1)wy+(m−2k)q²+y²+|A|²+o(1)(|A|²+q²+φ²),
 λ(h_+^k+h_−^k) = 2λ−mq²+o(1)q²,
so
 Φ_++Φ_−−(2−2λ) = Θ+o(1)(|A|²+q²+φ²), Θ = |A|²+y²+2βφy+2βq²+βmφ².
Since |A|² ≥ y²/m and the form ((m+1)/m)y²+2βφy+βmφ² has determinant β(m+1−β) > 0, Θ is positive definite and the error is o(1)Θ. Hence Θ ≤ (1+o(1))2(c−1), all squares are O(c−1), and minimising over φ
 y²(m+1−β)/m ≤ Θ ≤ (1+o(1))2(c−1).  (8.3)
Moreover Φ_+ = 1+λw+y−λ(1+w)+O(c−1) = 1−λ+y+O(c−1).

*(iii) β = 0* (k = m, λ = 1). Let F_± = (1±w)(1+p_±²)^{(d+1)/2}/(1+dp_±²), G_± = (1+dP_±⊗P_±)^{−1}. Then f_± = F_±[1±tr(G_±A_±)+½(y²+|A|²)+o(1)|A|²]. By Bernoulli's inequality in the second order form,
 F_±−h_±^m = (1±w)(1+p_±²)^{−m/2}[(1+p_±²)^d/(1+dp_±²)−1] ≥ c₂q⁴.
The first order terms in A have the sum tr[(Γ(P_+)−Γ(P_−))A], Γ(P) = (1+p²)^{(d+1)/2}(1+dp²)^{−1}(1+dP⊗P)^{−1}; Γ is smooth and even, so this is O(|w|q²|A|) ≤ c₂q⁴+Cw²|A|². Therefore Φ_++Φ_− ≥ (1−o(1))(y²+|A|²)+c₂q⁴ ≥ (1−o(1))((m+1)/m)y²+c₂q⁴, which is (8.3) with β = 0, and |A|²+q⁴ = O(c−1). Moreover Φ_+ = F_+−h_+^m+y+O(q²|A|+|A|²) = y+o(√(c−1)).

In both cases
 **f ≤ λh^k+1−λ+X₀ a.e., X₀ = (1+o(1))·[2(c−1)m/(m+1−β)]^{1/2}.**  (8.4)

**8.3. |Δφ| ≤ (1+o(1))X₀ almost everywhere.** Let θ be any point where the formulas of Lemma 3 hold. tr D_+ ≥ m(det D_+)^{1/m} reads
 Δφ ≤ (1+w)[m+(k+1)p_+²]−m(1+w)^{1+λ/m}(1+p_+²)^{(d+1)/(2m)}f_+^{−1/m}.
*β > 0:* since 1+λw ≤ (1+w)^λ, (8.4) gives f_+ ≤ (1+w)^λ[1−(m/2)p_+²+X₀+o(1)(p_+²+X₀)]; with (1+x)^{−1/m} ≥ 1−x/m the right side is at most (1+w)[(k+1−(d+1)/2−m/2)p_+²+X₀]+o(1)(p_+²+X₀) = (1+o(1))X₀−(β−o(1))p_+². *β = 0:* f_+ ≤ (1+w)(1+p_+²)^{−m/2}(1+(1+o(1))X₀), and (d+1)/(2m)+½ = d/m, (1+p_+²)^{d/m} ≥ 1+(d/m)p_+², so the right side is ≤ (1+w)(m+dp_+²)(1+o(1))X₀/m = (1+o(1))X₀. In both cases Δφ ≤ (1+o(1))X₀. The same argument at −θ gives −Δφ ≤ (1+o(1))X₀.

**8.4. Conclusion.** φ is odd, so its expansion contains only spherical harmonics of odd degree j ≥ 1, with eigenvalues μ_j = j(j+m−1) ≥ m of −Δ. Since μ²/(μ+βm) increases in μ, avg(Δφ)² ≥ (m/(1+β))J. Together with (8.2), (8.3), (8.4):
 (m/(1+β))·2(c−1)(1−o(1)) ≤ avg(Δφ)² ≤ (1+o(1))·2(c−1)m/(m+1−β).
So m+1−β ≤ (1+β)(1+o(1)). But (m+1−β)−(1+β) = m−2β = 2k−(d−1) ≥ 1. For ω small this is a contradiction. Hence c = 1 and K is a ball with centre o. ∎

*Remark.* The proof uses only that k is a real number with (d−1)/2 < k ≤ d−1 and that (S_k) holds; for k < (d−1)/2 the two constants are in the wrong order. For d = 3, k = 1 we have equality: this is Claim 1, for which the global argument (section 6 instead of 8.4) gives the additional factor 2(2log2−1) = 0.7726 < 1.

## 9. Claim 4, last sentence (k = d−1)

Let k = m = d−1, so ρ^m = 1+w, and M = max w. Then min ρ^m = 1−M; all central sections of K have the volume κ_m, and the largest ball with centre o in K has central sections of volume (1−M)κ_m. So the hypothesis says exactly
  1−M ≥ 4d/(d+1)², i.e. M ≤ M_d := ((d−1)/(d+1))².
Let τ = c−1. By (8.2), or directly from |N(±θ)| = √(a_±²+g²) below, τ ≥ 0, and τ = 0 only for the ball. K is contained in the ball of radius (1+M)^{1/m}, so τ ≤ M < 1. **Assume 0 < τ < 1.** All statements up to 9.4 hold for every M < 1.

**Notation.** g = |∇w|/m, a_± = 1±w, s_± = g²/a_±² (= p_±² in Lemma 3), H_± = h_±^m = a_±(1+s_±)^{−m/2}, b_± = a_±(1+(d/m)s_±), B_± = b_±/H_± = (1+(d/m)s_±)(1+s_±)^{m/2} ≥ 1, t_± = f_±/H_±, ϖ = (d²+1)/m² = 1+2d/m². Note H_++H_− ≤ a_++a_− = 2 and 1−M ≤ H_± ≤ 1+M.

### 9.1. Two pointwise inequalities

For a.e. θ
  Δw/m² ≤ b_+(1−t_+^{−1/m}), −Δw/m² ≤ b_−(1−t_−^{−1/m}).  (9.1)
*Proof.* By Lemma 3, tr D_± = m b_±∓Δw/m and det D_± = a_±^d(1+s_±)^{(d+1)/2}/f_±, so (det D_±)^{1/m} = a_±(1+s_±)^{d/m}t_±^{−1/m} ≥ b_±t_±^{−1/m} by Bernoulli's inequality (d/m > 1). Use tr D_± ≥ m(det D_±)^{1/m}. ∎ Adding the two inequalities,
  b_+(t_+^{−1/m}−1) ≤ b_−(1−t_−^{−1/m}).  (9.2)

Let σ_± = (m/2)log(1+s_±). Since d/ds log[(1+(d/m)s)(1+s)^{m/2}] ≤ (d/m+m/2)/(1+s) = (m/2)ϖ/(1+s),
  B_−/B_+ ≤ e^{ϖ(σ_−−σ_+)} if w ≥ 0; B_−/B_+ ≤ 1 if w ≤ 0.  (9.3)

### 9.2. The weight

Let ω: (−1,1) → (0,∞) be continuous and non-decreasing with
  **ω(1−H_−)/ω(w) ≥ max{1, B_−/B_+} for all w ∈ (−1,1), g ≥ 0.**  (9.4)
Two examples:

* ω₁(x) = (1−x)^{−ϖ}. Indeed 1−H_− ≥ w, and ω₁(1−H_−)/ω₁(w) = (a_−/H_−)^ϖ = e^{ϖσ_−}.
* ω₂(x) = 1 for x ≤ 0, ω₂(x) = [((1+x)/(1−x))e^{−2x/(1+x)}]^ϖ for x ≥ 0 (this one is optimal for g → 0). *Proof of (9.4).* Let q = (log ω₂)/ϖ; q′(x) = 4x/((1−x)(1+x)²) ≥ 0. For w ≤ 0 (9.4) is trivial. Let w ≥ 0, x = 1−H_−, c₀ = a_−/a_+ ≤ 1, E = 1−e^{−σ_−}, v = (1+x)/(1+w) = 1+c₀E. As 2/(1+w) = 1+c₀ and 1−x = a_−e^{−σ_−}, q(x)−q(w) = σ_−+log v−(1+c₀)(1−1/v). By (9.3) it is enough that σ_++log v−(1+c₀)(1−1/v) ≥ 0. Now 1+s_+ = 1−c₀²+c₀²(1+s_−), so by concavity of log σ_+ ≥ c₀²σ_− ≥ c₀²E = c₀y with y = c₀E, and log(1+y)−(1+c₀)y/(1+y)+c₀y = [log(1+y)−y/(1+y)]+c₀[y−y/(1+y)] ≥ 0. ∎

### 9.3. Comparison lemma (replaces the ess inf / ess sup argument of section 5)

Let ξ(θ) = H_+−f_+ and T = max{0, ess sup_θ ω(w(θ))ξ(θ)}.

**Lemma 6.** (i) For a.e. n: f(n) ≤ h(n)^m+2τ+T/ω(1−h(n)^m). In particular f_− ≤ H_−+2τ+T/ω(1−H_−) for a.e. θ.
(ii) T ≤ max ω(x)χ, where the maximum is over all x ∈ [−M,M], χ ≥ 0 with
  (d/(2m))χ²/(1+x)+(χ+2τ)²/(2(1−x+χ+2τ)) ≤ 2τ.  (9.5)

*Proof.* (i) For a.e. n there is θ′ with n(θ′) = −n, and f(n) = 2c−f(−n) = 2c−h(−n)^m+ξ(θ′) ≤ h(n)^m+2τ+ξ(θ′), since h(n)^m+h(−n)^m ≥ 2. Moreover w(θ′) = ρ(θ′)^m−1 ≥ h(n(θ′))^m−1 = h(−n)^m−1 ≥ 1−h(n)^m, so ξ(θ′) ≤ T/ω(w(θ′)) ≤ T/ω(1−h(n)^m).
(ii) Let T > 0, 0 < δ < 1, and take θ in the set of positive measure where ω(w)ξ ≥ (1−δ)T. Put x = 1−H_−, μ = B_−/B_+, μ̂ = ω(x)/ω(w) ≥ max{1,μ} and χ = T/ω(x); so ξ ≥ (1−δ)μ̂χ. By (i), f_− ≤ H_−+y, y = χ+2τ. In (9.2) use (1−z)^{−1/m}−1 ≥ (1/m)(z+(d/(2m))z²) with z = ξ/H_+, and 1−(1+v)^{−1/m} ≤ (1/m)log(1+v) ≤ (1/m)(v−v²/(2(1+v))) with v = y/H_−:
 B_+[ξ+(d/(2m))ξ²/H_+] ≤ B_−[y−y²/(2(H_−+y))].
Divide by B_+; on the right μ ≤ μ̂; then divide by μ̂ and use μ̂ ≥ 1:
 (1−δ)χ+(d/(2m))(1−δ)²χ²/H_+ ≤ χ+2τ−(χ+2τ)²/(2(H_−+χ+2τ)).
H_+ ≤ 2−H_− = 1+x. Let δ → 0 (x stays in the compact set [−M,M]). Then (9.5) holds for a limit point, and T = ω(x)χ. ∎

### 9.4. Integral lemma

Let P = {w > 0}, a = 1−w ∈ [1−M,1] on P, ζ(w) = 2τ+T/ω(w), r(w) = (1+ζ(w)/a)^{−1/m}. By Lemma 6 (i), monotonicity of ω and 1−H_− ≥ w: t_− ≤ 1+ζ/H_− ≤ (1+ζ/a)(1+s_−)^{m/2}. With s = s_−, (1+s)^{−1/2} ≥ 1−s/2, (9.1) gives on P
 −Δw/m² ≤ a(1+(d/m)s)(1−r+rs/2) = a(1−r)+as[½+(d/m−½)(1−r)+(d/(2m))rs].
From H_− ≥ 1−M: s ≤ (a/(1−M))^{2/m}−1. Put
 ν(w) = (d/m−½)(1−r(w))+(d/(2m))[(a/(1−M))^{2/m}−1], V(0) = 0, V′(w) = (1−w)^{−1/2}exp∫₀^w ν(t)dt/(1−t).
Then V″/V′ = (½+ν)/a, and since |∇w|² = m²a²s,
 −Δ(V(w)) = −V′Δw−V″|∇w|² ≤ mZ(w), Z(w) := mV′(w)·a(1−r(w)).
Multiply by V(w) and integrate over P. The first Dirichlet eigenvalue of a set of measure ≤ |S|/2 is at least that of the hemisphere, which is m (Faber–Krahn on the sphere), so ∫_P V ≤ (|S|/2)^{1/2}m^{−1/2}(∫_P|∇V|²)^{1/2} and
 ∫_P|∇V(w)|² ≤ mZ̄∫_P V ⇒ ∫_P|∇V(w)|² ≤ mZ̄²|S|/2, Z̄ = max_{[0,M]}Z.
On the other hand (as in (1.5)) τ|S| = ∫_P e with e = √(a_+²+g²)+√(a_−²+g²)−2 ≤ ½g²(1/a_++1/a_−) = |∇w|²/(m²(1−w²)) ≤ |∇V(w)|²/m². Hence
  **2τ ≤ Z̄²/m.**  (9.6)

So the claim is proved as soon as **Z̄² < 2τm for all τ ∈ (0,1)**, where Z̄ is computed from (9.5). All quantities are monotone in M, so M = M_d is the worst case.

### 9.5. The numerical inequality

**d ≥ 14, by hand.** Take ω = ω₁. Let β = 1−M, ρ_M = 1/β ≤ ρ₀ := (d+1)²/(4d). (9.5) without the first term gives (χ+2τ)² ≤ 4τ(H_−+χ+2τ), so χ ≤ 2√(τ(τ+H_−)), H_− = 1−x ≥ β, and T ≤ max 2√(τ(τ+H))H^{−ϖ} = 2√(τ(τ+β))β^{−ϖ} (decreasing in H). For w ∈ [0,M] put R = a/β ∈ [1,ρ_M]; then ζ = A+Y with A = 2τ, Y = √(A(A+2β))R^ϖ. From m(1−r) ≤ log(1+ζ/a) ≤ (ζ/a)(1+ζ/a)^{−1/2},
 Z² ≤ e^{2N}ζ²/(a+ζ), N(w) = ∫₀^w ν/(1−t).
*Claim:* ζ² ≤ 2A R^j(a+ζ), j = 2ϖ−1 ≥ 1. Since Y² = A(A+2β)R^{j+1} and a = Rβ, this is A(1+R^{j+1}−2R^j) ≤ 2Y(R^j−1), and because Y ≥ AR^{(j+1)/2} ≥ AR it follows from 2R(R^j−1)−(1+R^{j+1}−2R^j) = R^{j+1}+2R^j−2R−1 ≥ R²−1 ≥ 0. So Z² ≤ 4τR^j e^{2N} = 4τρ_M^j·(1−w)^j e^{2N}. If ν ≤ j/2 = ½+2d/m², the last two factors have a product ≤ 1, and then
 Z̄²/(2τm) ≤ 2ρ₀^{2ϖ−1}/m = ((d+1)²/(2d(d−1)))·ρ₀^{4d/(d−1)²}.
The right side is decreasing in d and equal to 0.980 for d = 14. *Bound of ν:* ζ/a ≤ 2ρ_M+2√2 ρ_M^ϖ ≤ 5ρ₀^ϖ (τ,β ≤ 1), so ν ≤ (d/m−½)log(6ρ₀^ϖ)/m+(d/(2m))(ρ₀^{2/m}−1); both terms decrease in d, and for d = 14 they are ≤ 0.152 and ≤ 0.129. So ν < ½. ∎

**3 ≤ d ≤ 20, by computer (rigorous).** `code_blind_A/check_pinching.py` (interval arithmetic of mpmath, M = M_d, ω = ω₂) proves for all τ ∈ (0,1]: Z̄²/(2τm) ≤ 0.816 (d = 3), 0.742 (d = 4), 0.697 (d = 5), 0.665 (d = 6), …, 0.545 (d = 14), …, 0.51 (d = 20). For τ ≤ 10^{−4} the scaling χ ≤ √(2τ)·[…]^{−1/2} is used, for larger τ a grid with quotient 1.12 and monotonicity in τ.

So τ = 0, i.e. c = 1 and K is a ball with centre o. ∎ (For d = 3 the statement is also contained in Claim 2.)

*Remarks.* (i) There is a reserve: the constant 4d/(d+1)² is not needed; see question (c). (ii) The simpler argument with ess inf and ess sup of f−h^{d−1} (section 5 with λ = 1) does not work for all M ≤ M_d when d ≥ 11: the sum f_++f_−−h_+^m−h_−^m can be negative for small gradients as soon as w > d/(2d²+2d+1)^{1/2}, and M_d is larger than this number for d ≥ 11. The weight ω removes this difficulty.

## 10. Questions (b), (c)

**(b) Sources** (search made after the proofs were written, 08:49–08:52 PT).

* Claim 1 is Question 13 in D. Ryabogin, V. Yaskin, A. Zvavitch, *Harmonic analysis and uniqueness questions in convex geometry* (Recent Advances in Harmonic Analysis and Applications, Springer Proc. Math. Stat. 25, 2013); the authors say that it was suggested by R. J. Gardner. I found no paper which answers it.
* Claim 2: I found no source. Near results: E. Makai, H. Martini, *On bodies associated with a given convex body*, Canad. Math. Bull. 39 (1996), Theorem 3: if the central sections and the maximal sections have constant volume then K is a ball; it follows that the statement with sections and projections is simple if the two constants are equal (central section ≤ maximal section ≤ projection), which is the case c = 1 here. The case of two different constants is the content of Claim 2. (The survey above also asks, as an old question of Bonnesen, whether constant maximal sections and constant brightness characterise the ball; this is a different problem.)
* For two projection functions instead of a section function: S. Nakajima (1926, d = 3, C² boundary), R. Howard (Adv. Math. 204 (2006), constant width and brightness, d = 3, all convex bodies), R. Howard and D. Hug, D. Hug (Proc. Amer. Math. Soc. 137 (2009)). The regularity argument of Lemma 1 (semiconvex plus semiconcave gives C^{1,1}) is of the same kind as in these papers.
* For Claims 3 and 4 I found no source.

**(c) Weaker hypotheses.**

1. Claims 1 and 2 use only ρ^k(θ)+ρ^k(−θ) = const (k = 1, 2), the convexity of K, and S_K+S_{−K} = const·σ. It is enough to know the areas of the projections for a dense set of directions (continuity), and "constant sections" for a dense set of planes.
2. Claim 3: "odd" can be replaced by "odd or even" (conclusion φ = const). φ ∈ C^{1,1} should be enough: then (2.1) is a transport equation for Δφ ∈ L^∞ along the Lipschitz field ∇φ, and L^p estimates with large p can replace the maximum point; I did not carry this out.
3. Claim 4: k may be a real number in ((d−1)/2, d−1] if the first hypothesis is replaced by (S_k). For k < (d−1)/2 the second order argument has the wrong sign; I do not know whether the statement is true. For k = (d−1)/2 the constants are equal; for d = 3 the statement is then Claim 1.
4. k = d−1: the constant 4d/(d+1)² is not sharp for the method. The same argument (ω = ω₂) works, according to a floating point computation that I did not certify, as long as the relative volume 1−M of the central sections of the inner ball is at least 0.69 (d = 3), 0.56 (d = 4), 0.46 (d = 5), 0.39 (d = 6), 0.23 (d = 10), 0.10 (d = 20), 0.032 (d = 50), i.e. about 2.3/d; with the torsional rigidity of the hemisphere instead of the eigenvalue it is still a little better. For d = 3 no such hypothesis is needed (Claim 2). Whether it can be omitted for d ≥ 4 is not decided here.
5. That o is an interior point is needed for the formulation; convexity is used in Lemma 1, (4.1), (4.2), D_± ≥ 0 and the bound of the gradient.

## 11. Log (Pacific times, 22 December 2026)

* 07:12 statements file read. 07:12–08:47 level 1 work.
* 08:08 a second task (`blind_statements_A2.md`) was announced; that file was not opened before this report was finished. At the same time I listed the names of the files of the folder; no content was read.
* 08:20 first version saved (Claims 1–3); 08:21 all certificates verified; 08:29 section 8; 08:47 section 9.
* 08:49–08:52 literature search: six searches; no result came from a copy of this repository. 08:55 final reading and small corrections of wording.
* The hints file was not opened. No git command was used.
