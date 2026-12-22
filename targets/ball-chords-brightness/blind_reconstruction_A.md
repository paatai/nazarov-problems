Curated by Paata Ivanisvili

# Independent blind reconstruction of `blind_statements_A.md` (ball, chords or sections, brightness)

* Statements file: md5 `4626059b1dd3c96369a2f22bb6936656`, read 07:12 PT, 22 December 2026.
* Level 1. Until the time of this version (first version, 08:38 PT) no other file of the folder has been opened (see section 11 for the log).
* All proofs below are my own. The code is in `code_blind_A/`.

## 0. Verdicts

| statement | verdict | remarks |
|---|---|---|
| Claim 1 (d = 3, equal chords, constant brightness) | VALID | full proof for all convex bodies; sections 1, 3–7; one step (a pointwise inequality in 2 or 3 variables, for 63 parameter intervals) is verified by my own interval arithmetic program; the range of the parameter near the ball is done by hand |
| Claim 2 (d = 3, equal central sections, constant brightness) | VALID | same proof with other constants |
| Claim 3 (odd φ, every d ≥ 3) | VALID | full proof by hand, section 2 (one page) |
| Claim 4, local statement | VALID | full proof by hand, section 8; it works exactly for k > (d−1)/2 |
| Claim 4, last sentence (k = d−1, constant 4d/(d+1)²) | NOT RECONSTRUCTED in this version | section 9 |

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
With V = T ξ^{tan} (ξ^{tan} is the tangential part of ξ; ⟨V,ξ⟩ = τ_{ij}ξ_iξ_j) and ∇ξ^{tan} = −⟨θ,ξ⟩ id: div V = ⟨div T,ξ⟩−⟨θ,ξ⟩tr T. So ∫τξξδ″ = −∫div V δ′ = −∫⟨div T,ξ⟩δ′+∫tr T⟨θ,ξ⟩δ′ = ∫div div T δ−∫tr T δ, since tδ′(t) = −δ(t). The sum is ∫(div div T+tr T)δ, and tr T = |∇φ|². (φ ∈ C³ gives div div T ∈ C⁰, enough for the last integration by parts in the weak sense; formula 2.1 below is the classical form.) ∎

**Step 2.** Assume G ≡ c₀. Then R[E] = mc₀ is constant, E is even and continuous (as a distribution it is the double divergence of a C² tensor, so it is a continuous function), and R is injective on even functions, so E ≡ c₁ := mc₀/|S^{d−2}| ≥ 0. With div T = Δφ∇φ+½∇|∇φ|², div div T = (Δφ)²+⟨∇φ,∇Δφ⟩+½Δ|∇φ|², and Bochner's formula ½Δ|∇φ|² = |∇²φ|²+⟨∇φ,∇Δφ⟩+(m−1)|∇φ|² (Ric = m−1), we get
 E = |∇²φ|²+(Δφ)²+2⟨∇φ,∇Δφ⟩+m|∇φ|² ≡ c₁.  (2.1)
(For φ ∈ C³ all terms are continuous, and ½Δ|∇φ|² is understood in the weak sense and given by Bochner's formula, by approximation.)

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

(4.7) *Range of c.* **Claim 1: c < 1.84.** Let l₁(M) and u₁(M) be the bounds of (4.4) and (4.3); both increase in M. For M ≤ 0.783: c ≤ u₁(0.783) < 1.836. For M ∈ [0.783,0.79]: l₁ ≥ l₁(0.783) > 1.844 > 1.842 > u₁(0.79) ≥ u₁(M); for M ∈ [0.79,0.8126]: l₁ ≥ l₁(0.79) > 1.879 > 1.860 > u₁(0.8126); for M ≥ 0.8126: l₁ ≥ l₁(0.8126) > 1.999 and u₁ ≤ u₁(1) = 2 — this last comparison is refined below. **Claim 2: c < 1.3096** by (4.3).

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

Two elementary inequalities: t^{−1/2} ≥ 1−(t−1)/2+b(t−1)² with b = 1/5 on (0,2.05], and with b = 3/8−(5/16)η on (0,1+η]. (Second one: the third Taylor polynomial of t^{−1/2} at 1 is a lower bound. First one: true for t ≤ 1; for t ≥ 1 the difference has a second derivative ¾t^{−5/2}−0.4, first positive and then negative, vanishes with its derivative at 1 and is positive at 2.05.)

**Claim 1, 0 < c−1 = ε² ≤ 2·10^{−5}.** By (4.5) M ≤ 1.2248ε ≤ 0.0055. By (4.1) at the side where ρ_± ≤ 1: γ² ≤ (1−M)^{−2}−1 ≤ 0.0112. Take λ = 2 in section 5, and a triple as in Lemma 4; put X = X_2+1 = 2c−3−f_++2h_+. Let f_+ = 1−s. Since h_± ≤ ρ_±, h_++h_− ≤ 2, the constraint gives f_++f_− ≤ 2c, so f_− ≤ 1+s+2ε² ≤ 2c, and X ≤ 2ε²+2φ+s. Let μ = γ²/(1−φ²+γ²) ≤ 0.0113. From √r ≤ 1+γ²/(1−φ²),
 Q_±²/√r ≥ (1−φ²)(ρ_±²+γ²)/(1−φ²+γ²) = ρ_±²∓2φρ_±μ =: P_±,
P_++P_− = 2+2φ²(1−2μ), P_+−P_− = 4φ(1−μ), 0.988 ≤ P_± ≤ 1.0113. (1.3) gives 2 ≥ P_+(1−s)^{−1/2}+P_−(1+s+2ε²)^{−1/2}, so with the elementary inequality
 2φ²(1−2μ)+2φ(1−μ)s+b[P_+s²+P_−(s+2ε²)²] ≤ P_−ε².  (7.1)
*First pass,* b = 1/5: 0.395s² ≤ 1.0113ε²+2.45ε|s|+0.01ε|s|, so |s| ≤ 6.7ε ≤ 0.03. *Second pass,* b = 0.365: 2φ²(1−2μ)+2φ(1−μ)s+0.721s² ≤ 1.056ε². With z = s+2φ the left side is ≥ 0.79φ²−0.92|φz|+0.721z² ≥ 0.453z². So |z| ≤ 1.527ε and **X ≤ 1.54ε**.
*Step 2.* By Lemma 4, f_− ≤ 2h_−−1+X ≤ 1−2φ+X, H ≥ f_−^{−1/2}, so ρ_−/Q_−−ρ_−H ≤ 1−(1+(X−φ²)/(1−φ)²)^{−1/2} ≤ X/(2(1−M)²). In (6.1) take s(φ) = φ; by (4.1) Q_− ≤ ρ_−²/(1−M) ≤ 1/(1−M). So (1−M)³∫_Pγ² ≤ X∫_Pφ. On domains P with |P| ≤ 2π, (∫_Pφ)² ≤ T∫_P|∇φ|², T = 2π(2log2−1) (torsional rigidity of the hemisphere), and ∫_Pφ² ≤ ½∫_P|∇φ|² (Faber–Krahn; first Dirichlet eigenvalue 2 of the hemisphere). Hence ∫_Pγ² ≤ TX²(1−M)^{−6}, and by (1.5) and e ≤ 2φ²+γ²: 4π(c−1) ≤ 2∫_Pγ², i.e.
 c−1 ≤ (2log2−1)(1−M)^{−6}X² ≤ 0.38630·1.0337·1.54²(c−1) < 0.948(c−1). Contradiction.

**Claim 2, 0 < c−1 = ε² ≤ 1.17·10^{−5}.** *Bound of M.* By (4.1) g² ≤ M/(1−M) (at the side a_± ≤ 1). As in (4.6) and with √(1+g²)−1 ≥ 0.498g² (valid for g² ≤ 0.008·… , see below), and with tan²t₁ = M/(10(1−M)): w*(t₁) ≥ 0.9M, ∫_{t₁}^{π/2}dt/sin t = log cot(t₁/2) ≤ ½log(40/M), so ∫_P|∇w|² ≥ 2π·2(0.9M)²/log(40/M) and c−1 ≥ 0.2M²/log(40/M). This gives M ≤ 0.0212 and then M² ≤ 0.13ε. (Details in the final version.)
*Step 1.* λ = 1, X = X_1 = 2c−2−f_++h_+². Let f_+ = h_+²−s; X = 2ε²+s, f_− ≤ h_−²+s+2ε². Let U_± = Q_±²/(h_±√(a_±r)) = a_±(1+g²/a_±²)^{3/2}/√r. By Bernoulli's inequality (1+g²/a_±²)^{3/2} ≥ 1+3g²/(2a_±²) and √r ≤ 1+3g²/(2(1−w²)), so
  U_++U_− ≥ [2+3g²/(1−w²)]/[1+3g²/(2(1−w²))] = 2.  (7.2)
(1.4) reads 2 ≥ U_+(f_+/h_+²)^{−1/2}+U_−(f_−/h_−²)^{−1/2}. As before: 2bs²(1−o(1)) ≤ ε²(1+o(1))+½|U_+/h_+²−U_−/h_−²||s|, and |U_+/h_+²−U_−/h_−²| ≤ 10.4|w|g² ≤ 10.6M² ≤ 1.38ε. Two passes give X ≤ 1.76ε.
*Step 2.* f_− ≤ a_−+X, the bracket in (6.2) is ≤ X/(2a_−); s(w) = w, Q_− ≤ (1−M)^{−1/2}: ∫_P|∇w|² ≤ 4TX²(1−M)^{−3}; e ≤ g²/(1−M²); so c−1 ≤ ½(2log2−1)X²(1−M)^{−3}(1−M²)^{−1} < 0.65(c−1). Contradiction.

### 7.2 The remaining range, by computer (rigorous)

`code_blind_A/certificates.txt` contains for a chain of intervals [c₁,c₂] the data (M, s₀, L, the numbers λ_j and X_{λ_j}, the nodal values of s and κ on 12 equal intervals of [0,M]). The program `code_blind_A/verify.cpp` proves with interval arithmetic (outward rounding, branch and bound, mean value forms) for every line:

1. max w < M for all bodies with c ≤ c₂ ((4.4), (4.5) in Claim 1; (4.4), (4.6) in Claim 2);
2. the numbers X_λ satisfy Lemma 4 for c = c₂ (3 variables);
3. (6.5) holds, with F_± computed for c = c₂ (3 variables w, |∇w|, y; near w = |∇w| = 0 in the factorised form 𝒢 = w𝒢₁+|∇w|²𝒢₂);
4. V(s₀) < 4πL(c₁−1).

By monotonicity in c, Lemma 5 excludes all c ∈ [c₁,c₂]. The intervals cover [1+1.2·10^{−5}, 1.84] in Claim 1 and [1+10^{−5}, 1.3096] in Claim 2. With 7.1 and (4.7) all c > 1 are excluded; so c = 1 and K is a ball with centre o. ∎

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

## 9. Claim 4, last sentence

Open in this version.

## 10. Questions (b), (c)

To be written after the literature search.

## 11. Log

07:12 PT statements file read. 08:38 PT first version. No other file of the folder opened so far. No git command.
