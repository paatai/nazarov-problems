# Blind reconstruction A — statements only (target rough-burgers, problem N170)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §§6–7, `constructor_A.md`, any audit file, or `code_A/`).
𝕋 = ℝ/ℤ; f̂(k) = ∫_𝕋 f e^{−2πikx} dx; Λ = (−∂_xx)^{1/2} (symbol 2π|k|); H̃ = conjugate function (symbol −i sgn k, H̃ cos 2πkx = sin 2πkx,
H̃ sin 2πkx = −cos 2πkx), so Λ = ∂_x H̃. Equation (B): u_t + u u_x + Λu = 0 (u solves KNS (79) u_t = u u_x − Λu iff −u solves (B)).
Definition D (distributional solution with datum u₀ ∈ L¹) and the classes 𝒲_p(T), 𝒮(T), 𝒲^b_p(T), ℰ(T), 𝒲^∞(T): as in `NOTE.md` §2.

Known facts you may use without proof (KNS 2008 = `data/src/P046/`, `data/pdf/P046.txt`; companion paper `paper/burgers-continuity/main.tex`,
final and audited, Prop. 4.2 `prop:S`, Lemmas 2.2, 2.6, 3.5, 4.4): for u₀ ∈ L¹(𝕋) the KNS solution S(t)u₀ ∈ C([0,∞); L¹) is the L¹-limit,
uniformly in t, of the smooth solutions with smooth data ψ_N → u₀ in L¹, and
- (S1) ‖S(t)u₀ − S(t)v₀‖₁ ≤ ‖u₀ − v₀‖₁, ∫(S(t)u₀ − S(t)v₀)₊ ≤ ∫(u₀ − v₀)₊; constants are fixed points;
- (S2) ‖S(t)u₀‖₂ ≤ ‖u₀‖₂;
- (S3) for u₀ ∈ L^p, 1 < p < ∞: S(t)u₀ ∈ H¹(𝕋) ⊂ C(𝕋) for t > 0, and S(·)u₀ is smooth and classical on 𝕋 × [t₁, t₂] for 0 < t₁ < t₂;
- (S4) for mean-zero u₀ ∈ L^p, −S(t)(−u₀) is the solution of KNS Theorem 5.3; in particular S(t)u₀ → u₀ in L^p;
- (S5) ‖S(t)u₀‖_q ≤ ‖u₀‖_q for 1 ≤ q < ∞;
- the semigroup property, Galilean invariance S(t)u₀ = τ_{−mt}S(t)(u₀ − m) + m (m = mean of u₀), the Oleinik bound
  S(t)u₀(x + h) − S(t)u₀(x) ≤ h/t (h > 0) (companion Lemma 4.4(ii)), and the companion Theorem A (S(·)u₀ ∈ C([0,∞); H^s) for real u₀ ∈ H^s, 0 < s < ½).
Standard Hardy-space theory, conformal mapping and Fourier analysis may be used with precise references.

## Claims to reconstruct (prove or refute each, with your own proof)

**A1.** Let V(x) = (2/π) log cot(πx/2) for 0 < x < 1, extended 1-periodically. Then:
(a) V(1 − x) = −V(x); V is strictly decreasing on (0,1) from +∞ to −∞; V ∈ L^p(𝕋) for every p < ∞; V ∉ L^∞; ∫ e^{c|V|} < ∞ iff c < π/2; V̂(0) = 0.
(b) V ∈ H^s(𝕋) iff s < ½.
(c) ½V² + H̃V = ½ a.e. on 𝕋.
(d) u(x,t) := V(x) is a distributional solution of (B) with datum V on [0,∞) (Definition D, T = ∞); and −V is a stationary weak solution of
KNS (79) in the sense of KNS §1 (the definition at TeX l. 214–222 of `data/src/P046/`) on every [0, T].
(e) For every t > 0, V violates the Oleinik inequality V(x + h) − V(x) ≤ h/t (h > 0, a.e. x).

**A2.** For t₀ ∈ [0, ∞] put u^{t₀}(t) := V for 0 ≤ t ≤ t₀ and u^{t₀}(t) := S(t − t₀)V for t > t₀. Then:
(a) each u^{t₀} is a distributional solution of (B) with datum V (Definition D, T = ∞), and u^{t₀} ∈ C([0,∞); L^p(𝕋)) for every p ∈ [1,∞) and
u^{t₀} ∈ C([0,∞); H^s(𝕋)) for every s ∈ (0, ½);
(b) u^{t₀}(t) ≠ u^{t₁}(t) for all t ∈ (min(t₀,t₁), max(t₀,t₁)] (for every t > t₀ if t₁ = ∞);
(c) u⁰ = S(·)V is the KNS solution (real analytic and bounded for t > 0), and u^∞ ≡ V is unbounded at every time.
Consequently, for every p ∈ (1, ∞) and T > 0 the class 𝒲_p(T) contains infinitely many solutions with datum V (Question Q of `NOTE.md` §2 has a
negative answer for every p); the same holds for (79) with datum −V, also for KNS's own notion of weak solution.

**A3.** For real u ∈ L²(𝕋) the following are equivalent:
(i) (½u²)_x + Λu = 0 in 𝒟′(𝕋);
(ii) ½u² + H̃u = C a.e. for a constant C (then C = ½∫u² and u ∈ L⁴);
(iii) u is constant, or u = Im q(I*) a.e. for a non-constant inner function I with boundary function I*, where q(z) = 1 + (8/π²)(artanh √z)².
Moreover every bounded u satisfying (i) is constant. (For I(z) = z one gets V; for I(z) = zⁿ, V(nx).)
