# Constructor E — exact counterexample attempt (N116, planar Barker–Larman)

Status: **exact counterexample NOT proved.** (Saves: 17:20, 17:50, 18:03, 18:10, 18:13, 18:29, 18:43, 18:45 UTC.)
Tags: [proved] / [conditional] / [numerical] / [failed] / [heuristic].
Code (float64, evidence only, run with nice 10 and 2 threads):
- `code_E/dynamics_E.py` → `code_E/dynamics_E.txt` (arc dynamics);
- `code_E/drift_svd_E.py` → `code_E/drift_svd_E.txt` (drift-operator SVD);
- `code_E/mon_check_E.py` → `code_E/mon_check_E.txt` (hypothesis (Mon) of E11).

Notation is that of `constructor_A.md` §1, §5 and `constructor_A_phase2.md`:
- β = π/4, ρ₀ = 1, A(s) = 2arctan(1+s) − π/2, R = shift by π/2;
- u = r_K − 1 = v + w, with v R-even and w R-odd;
- F(u) = Π_odd ℓ_K = ½(ℓ_K − ℓ_K∘R), so F(u) = 0 ⟺ ℓ_K = ℓ_{R_{π/2}K};
- σ = σ_K with lift σ̂ = id + 2arctan r̃_K, and σ̂⁻¹ = id − 2arctan r_K;
- χ := R⁻¹σ, ψ := σR⁻¹, τ := ψχ = σ² (mod π);
- I₀ = [0, π/2]; ι(x) = π/2 − x;
- 𝒜_φG := G − G∘φ; S^φg(x) := Σ_{n∈ℤ} g(φⁿx) (orbit sum).

## 0. Results at a glance

| # | Statement | Tag |
|---|---|---|
| E0 | **G-class.** In the doubly symmetric class, phase 2's fold constraint c(u)=0 is the *affine hyperplane* ρ_K(π/4)=√2, i.e. Σ_{k≡0(4)} (−1)^{k/4} c_k = √2. On it, σ(0)=π/2 and σ(π/2)=π. | [proved] |
| E1 | **Primitive form.** If h = H′, then DF(u)h = (Π_odd(H + H∘σ))′. | [proved] |
| E2 | **Arc form.** At every body of the G-class, DF(u)h = f is the two-map cohomological equation 𝒜_ψH₀ − 𝒜_χH₁ = 2F₀ on one arc I₀, where χ and ψ fix both ends of I₀. | [proved] |
| E3 | **Multipliers.** At every body of the G-class: χ′(0)=ψ′(π/2)=λ, χ′(π/2)=ψ′(0)=1/λ, and τ′=1 at both ends. So the area identity holds on the whole class, not only at solutions. | [proved] |
| E4 | **Drift reduction.** The linear problem is equivalent to a single "drift equation" S^χ(𝒜_τH₀) = 2S^χF₀ + πm on the orbit circle of χ (m = mean of h). H₁ is then given by an explicit orbit sum. The matching at the ends is automatic at order 0 and reduces to one solvable jet relation at higher orders (Lemma E4′). | [proved] |
| E5 | **Annihilator.** The finite measures annihilating 𝒜_ψ(·) − 𝒜_χ(·) are exactly aδ₀ + bδ_{π/2}. | [proved] |
| E6 | **Route 2 engine.** Ekeland–Séré (JEMS 2021, Cor. 4), the formal solutions, and a uniform tame right inverse with blow-up δ⁻¹ near them (L*₁(δ)) together give exact counterexamples for all small δ. No second-derivative estimates and no explicit Nash–Moser constants are needed. | [conditional] |
| E7 | **Explicit-constant Route 2.** No published a-posteriori theorem with explicit constants fits. Ekeland 2011 Thm 4 is explicit but needs base-point-independent bounds. Ekeland–Séré leave r non-explicit. KAM-type explicit theorems need additive width loss. | [failed] |
| E8 | **Route 1 (L*₂).** L*₂ reduces to the Galerkin form of the same estimate (E–S Def. 2, Galerkin variant). No finite computation closes it. | [conditional]/[failed] |
| E9 | **Evidence.** At four certified bodies (δ = 0.08, 0.12, 0.2, 0.25): the drift of σ² in the Fatou coordinate of χ is one-signed, peaking at a_max = (0.901–0.915)·δ, and the multipliers obey E3. This predicts an inverse cost of order 1/δ with no derivative loss at leading order, consistent with phase 2's 1/(1.65δ). The SVD of the reduced drift operator matches the explicit leading-order value to ≤ 0.3%. The high bands (2–356 j_*, orbit frequency up to 1600) are better conditioned, with σ_min/|W|^{1/2} ∈ [1.01, 1.17] and no trend in j (§5b). | [numerical]/[heuristic] |
| E10 | **Smallest missing estimate.** The drift-inversion lemma L*_D (§6): a tame right inverse of (H₀, m) ↦ S^χ(𝒜_τH₀) − πm on the orbit circle, of size O(δ⁻¹). Its only regime not covered by the explicit leading-order construction is orbit frequency \|j\| ≳ 0.18δ⁻² (spatial frequency ≳ 0.8δ⁻³). In L², by duality, it is a *twist non-invariance inequality* ‖Φ − (τ̃⁻¹)′Φ∘τ̃⁻¹‖_{L²(W)} ≥ σ‖Φ‖ for 1-periodic Φ, with τ̃ = id + a (§6). | precise statement |
| E11 | **Open regime, qualitative.** If a is monotone on a stretch of Fatou length ≥ 2 + 3a_max, the twist inequality holds on every sufficiently high dyadic band of orbit frequencies, with a non-explicit constant. The proof uses semiclassical defect measures and frequency-contracting loops. Gluing across bands, explicit constants and δ-uniformity remain open. | [proved] (modulo standard semiclassical facts) |

## 1. The G-class

Call K *doubly symmetric* if it is centrally symmetric and symmetric under (x,y)↦(x,−y). Then ρ_K = Σ_{k even} c_k cos kφ, and K' := R_{π/2}K is
again doubly symmetric. For doubly symmetric K we have r̃_K(θ) = r_K(−θ). (The reflection maps L_θ to L_{−θ} and reverses orientation.)
Hence the reversibility relation σ̂(−θ) = −σ̂⁻¹(θ).

**Lemma 1.1 (diagonal crossings)** [proved]. Let K be doubly symmetric.
1. The four points of ∂K on the diagonals y = ±x are common boundary points of K and K'.
2. With θ_c := π/4 + arccos(1/ρ_K(π/4)), the zero set of w contains θ_c + (π/2)ℤ.
3. At those zeros, v(θ_c) = (ρ_K(π/4)² − 1)^{1/2} − 1.

In particular, near the disc (where w ≈ √2δ sin2θ has exactly four simple zeros), phase 2's fold function c(u) = v(x₀) vanishes iff ρ_K(π/4) = √2. We define the **G-class** 𝒢 := {K doubly symmetric, ρ_K(π/4) = √2}.

*Proof.*
1. The diagonal reflection 𝔡:(x,y)↦(y,x) maps ρ_K(φ) to ρ_K(π/2 − φ) = ρ_{K'}(φ) (ρ_K is even and π-periodic). So 𝔡 maps K onto K', and every point of ∂K fixed by 𝔡 lies on ∂K'.
2. The point P of ∂K at polar angle π/4 is P_K(θ) for the θ with θ − arctan r_K(θ) = π/4 and cos(θ − π/4) = 1/ρ_K(π/4). That is θ = θ_c, with r_K(θ_c) = tan(θ_c − π/4) = (ρ_K(π/4)² − 1)^{1/2}. Since P ∈ ∂K' and P lies on L_{θ_c} at clockwise distance r_K(θ_c) > 0, we get r_{K'}(θ_c) = r_K(θ_c). (This is the first step of constructor_A Prop 2(1), which does not use ℓ_{K₁} = ℓ_{K₂}.) As r_{K'} = r_K∘R, w(θ_c) = ½(r_K − r_{K'})(θ_c) = 0.
3. Then v(θ_c) = r_K(θ_c) − 1 − w(θ_c) gives the formula.
4. The images of θ_c under the symmetries give the other three zeros. ∎

**Lemma 1.2** [proved]. For K ∈ 𝒢:
- r_K(0) = r̃_K(0) = r_K(π/2) = r̃_K(π/2) = 1, σ(0) = π/2 and σ(π/2) = π;
- χ and ψ are increasing diffeomorphisms of I₀ (mod π) fixing both ends;
- ιχι = χ⁻¹ and ιψι = ψ⁻¹.

*Proof.*
- **Values at 0 and π/2.** L₀ = {x = 1} and (1, −1) = √2(cos(−π/4), sin(−π/4)) ∈ ∂K, so r_K(0) = 1 and r̃_K(0) = r_K(−0) = 1. Similarly L_{π/2} = {y = 1} contains (1,1), and r̃_K(π/2) = r_K(−π/2) = r_K(π/2) = 1. Hence σ̂(0) = 2arctan 1 = π/2 and σ̂(π/2) = π.
- **Fixed ends.** χ(0) = σ̂(0) − π/2 = 0 and χ(π/2) = π/2. ψ(0) = σ̂(−π/2) = σ̂(π/2) − π = 0 and ψ(π/2) = σ̂(0) = π/2.
- **Reversibility.** ιχι(x) = π − σ̂(π/2 − x) = π + σ̂⁻¹(x − π/2) = σ̂⁻¹(x + π/2) = χ⁻¹(x). Likewise ιψι(x) = π/2 − σ̂(−x) = π/2 + σ̂⁻¹(x) = ψ⁻¹(x). ∎

**Prop E3 (multipliers)** [proved]. Let K ∈ 𝒢 with C¹ boundary, and λ := σ̂′(0). Then
- χ′(0) = ψ′(π/2) = λ;
- χ′(π/2) = ψ′(0) = 1/λ;
- τ′(0) = τ′(π/2) = 1.

*Proof.*
- Differentiating σ̂(−θ) = −σ̂⁻¹(θ) gives σ̂′(−θ) = 1/σ̂′(σ̂⁻¹θ). At θ = π/2, using σ̂⁻¹(π/2) = 0, this gives σ̂′(−π/2) = 1/λ, and by periodicity σ̂′(π/2) = 1/λ.
- Then χ′ = σ̂′ on I₀, ψ′(x) = σ̂′(x − π/2), and τ′(0) = ψ′(0)χ′(0) = 1, τ′(π/2) = ψ′(π/2)χ′(π/2) = 1. ∎

*Remarks.*
- Phase 2's area identity σ′(x₀)σ′(x₁) = 1 (Prop 9b) was proved at exact solutions. Here it holds identically on 𝒢, as a consequence of the double symmetry.
- The certified bodies lie in 𝒢 to machine precision: ρ(π/4) − √2 = O(10⁻¹⁶) in `code_E/dynamics_E.txt`.
- In polar coefficients, 𝒢 is the affine hyperplane Σ_{k≡0 (4)} (−1)^{k/4} c_k = √2, since cos(kπ/4) = 0 for k ≡ 2 (4). So the fold of phase 2 (Props 9–10) is removed by **one linear constraint** on the unknowns. On targets, F(𝒢) ⊂ W := {f R-odd, even, f(0) = 0}, because F(u)(0) = ½(ℓ(0) − ℓ(π/2)) = ½(1+1−1−1) = 0. For even f the R-odd primitive is odd, so phase 2's second target condition (∂⁻¹f)(x₀) = 0 is automatic.

## 2. Linear theory on the G-class

**Prop E1 (primitive form)** [proved]. Let K_t be a C¹ family with r_{K_t} = r_K + t h + o(t), h ∈ C¹, and let H be a primitive of h. Then ℓ̇ = (H + H∘σ)′, and DF(u)h = (Π_odd(H + H∘σ))′.

If h has mean m, then H(x + π) = H(x) + πm, and Π_odd(H + H∘σ) is still π-periodic.

*Proof.* Theorem A of constructor_A gives ℓ̇ = h + (h∘σ)σ′ = (H + H∘σ)′, and Π_odd commutes with d/dθ.
For periodicity, H + H∘σ = m(id + σ̂) + (periodic), and Π_odd(m(id + σ̂)) = mΠ_odd(σ̂ − R) + (constant). The constant is killed in the derivative. ∎

Write f = F′ with F the R-odd primitive of f. (If f ∈ W, then F is odd and F(0) = F(π/2) = 0.) Set
- H₀ := H|_{I₀} and H₁ := H(· + π/2)|_{I₀};
- F₀ := F|_{I₀}.

**Prop E2 (arc form)** [proved]. Let K ∈ 𝒢. Then DF(u)h = f iff

  (a) 𝒜_ψH₀ − 𝒜_χH₁ = 2F₀ on I₀.

Moreover h ↦ (H₀, H₁) identifies primitives of C^k functions h with pairs in C^{k+1}(I₀) satisfying the matching conditions:

  (M) H₁(0) = H₀(π/2), H₁(π/2) = H₀(0) + πm, and H₁^{(j)}(0) = H₀^{(j)}(π/2), H₁^{(j)}(π/2) = H₀^{(j)}(0) for 1 ≤ j ≤ k+1.

*Proof.*
1. By E1, DF(u)h = f iff G := H + H∘σ satisfies Π_odd G = F + const. Since F is R-odd, this holds iff G∘R − G = −2F + const. It suffices to check this on I₀: on R(I₀) it follows from G∘R² = G + const and F∘R = −F.
2. For x ∈ I₀ we have σx = χx + π/2, so G(x) = H₀(x) + H₁(χx).
3. Also σ(x + π/2) = ψ̂(x + π) = ψ̂(x) + π, so G(x + π/2) = H₁(x) + H₀(ψx) + πm.
4. Hence G∘R − G = −2F₀ + const reads 𝒜_ψH₀ − 𝒜_χH₁ = 2F₀ + const. Evaluating at x = 0 (where χ, ψ fix 0 and F₀(0) = 0) shows the constant is 0.
5. (M) is continuity of H and of its derivatives at π/2 and at π ≡ 0. ∎

*Doubly symmetric perturbations.* Differentiating r(σθ) = r(−θ) along the family gives H∘σ + H∘(−id) = const. On the arc this becomes H₁∘χ + H₁∘ι = c and H₀∘ψ + H₀∘ι = c. So H₁ − c/2 is odd under the involution χι, and H₀ − c/2 is odd under the involution ψι (both are involutions by Lemma 1.2). The problem is equivariant, so averaging a solution over the symmetry produces a symmetric solution.

**Lemma E3′ (one-map cohomological equation)** [proved; standard]. Let φ be a C^∞ diffeomorphism of I₀ whose only fixed points are the ends, both hyperbolic, with attractor p₊ and repeller p₋. Let g ∈ C^∞(I₀) with g(p±) = 0.
1. S^φg converges absolutely and locally uniformly on the open arc.
2. There is G ∈ C^∞(I₀) with 𝒜_φG = g iff S^φg is constant. In that case G = Σ_{n≥0} g∘φⁿ + const, and S^φg = G(p₋) − G(p₊).

*Proof.*
- **Convergence.** |g(φⁿx)| ≤ C|φⁿx − p±| ≤ C′θ^{|n|} for some θ < 1.
- **Necessity.** Σ_{|n|≤N} g(φⁿx) = G(φ^{−N}x) − G(φ^{N+1}x) → G(p₋) − G(p₊).
- **Sufficiency.** G₊ := Σ_{n≥0} g∘φⁿ satisfies 𝒜_φG₊ = g.
  - Near p₊: on a neighbourhood U with φ(U) ⊂ U and |φ′| ≤ θ < 1, one has |(φⁿ)^{(k)}| ≤ C_kθⁿ for k ≥ 1. By Faà di Bruno, Σ_n (g∘φⁿ)^{(k)} converges uniformly, so G₊ is C^∞ near p₊, hence on I₀ \ {p₋}.
  - Near p₋: G₊ = S^φg − Σ_{n<0} g∘φⁿ, and the last sum is C^∞ near p₋ by the same argument applied to φ⁻¹. ∎

**Prop E4 (drift reduction)** [proved]. Let K ∈ 𝒢 be C^∞, with χ having no fixed point in (0, π/2) and λ ≠ 1. (Both hold near the formal solution and at all certified bodies; see §5.) Let f ∈ W ∩ C^∞ and put Φ := S^χF₀.

(i) If h solves DF(u)h = f, then

  (D) S^χ(𝒜_τH₀) = 2Φ + πm on (0, π/2),

where the series S^χ(𝒜_τH₀) converges absolutely.

(ii) Conversely, let H₀ ∈ C^∞(I₀) and m ∈ ℝ satisfy (D). Put g := 𝒜_ψH₀ − 2F₀ and H₁ := H₀(π/2) + Σ_{n≥0} g∘χⁿ. Then H₁ ∈ C^∞(I₀), (a) holds, and the order-0 matching conditions H₁(0) = H₀(π/2) and H₁(π/2) = H₀(0) + πm hold automatically. The higher-order conditions in (M) involve only the jets of H₀ and F₀ at the two ends, and Lemma E4′ settles them.

*Proof.*
1. **Telescoping identity.** Since ψ = τχ⁻¹, the symmetric partial sums of S^χ(𝒜_ψH₀) split as
   Σ_{|n|≤N} [H₀(χⁿx) − H₀(χ^{n−1}x)] + Σ_{|n|≤N} (𝒜_τH₀)(χ^{n−1}x).
   The first sum tends to H₀(p₊) − H₀(p₋) = H₀(0) − H₀(π/2): χ attracts to 0 (§5). The second converges absolutely, because 𝒜_τH₀ vanishes at the ends. So S^χ(𝒜_ψH₀) = H₀(0) − H₀(π/2) + S^χ(𝒜_τH₀).
2. **Proof of (i).** By (a), 𝒜_χH₁ = g. By Lemma E3′ (g vanishes at the ends since F₀ does), S^χg = H₁(π/2) − H₁(0), which equals H₀(0) + πm − H₀(π/2) by (M). Inserting the telescoping identity gives (D).
3. **Proof of (ii).** By (D) and the telescoping identity, S^χg = H₀(0) − H₀(π/2) + πm, which is constant. Lemma E3′ gives H₁ ∈ C^∞ with 𝒜_χH₁ = g, and its values at the ends are H₁(0) = H₀(π/2) (the sum vanishes at the fixed point 0) and H₁(π/2) = H₀(π/2) + S^χg = H₀(0) + πm.
4. **Higher-order jets.** The jet of H₁ at each end is computed from the formal solution of 𝒜_χH₁ = g at a hyperbolic fixed point, so it depends only on the jets of H₀, F₀, χ and ψ there. The matching is settled in Lemma E4′. ∎

*What E4 says.* The whole linear problem — one function equation with two unknown functions on I₀, i.e. the FIO of phase 2 Prop 7 — reduces to the scalar equation (D) on the **orbit circle** C_χ := (0, π/2)/χ ≅ ℝ/ℤ. Its operator is the χ-orbit sum of the coboundary of the near-identity, parabolic map τ = σ². The constant (j = 0) orbit mode is absorbed by the mean m of h. This is allowed in T𝒢, which only imposes h(π/2) = 0 (Corollary E4″). The non-constant orbit modes must be produced by the drift of τ relative to χ.

**Lemma E4′ (end jets)** [proved]. Under the hypotheses of E4, let H₀ ∈ C^∞(I₀) satisfy (D). Suppose its end jets satisfy the **jet relation**:

  J_{π/2} := jet_{π/2}H₀ is the formal solution, with constant term H₀(π/2), of (I − χ*)J = jet₀(𝒜_ψH₀ − 2F₀) at the hyperbolic fixed point 0.

Then H₁ from E4(ii) satisfies all of (M), so h := H′ is C^∞ on the circle and solves DF(u)h = f. The jet relation can always be arranged by a Borel correction of H₀ supported near π/2. Re-solving (D) afterwards with an H₀ that is flat at the ends (zero jets of order ≥ 1) does not disturb it.

*Proof.*
1. **Jets of H₁ at 0.** jet₀H₁ is the unique formal solution (I − χ*)G = jet₀g with G(0) = H₀(π/2). This holds because χ′(0) = λ ≠ 1, so the order-k coefficient of (I − χ*) is 1 − λ^k ≠ 0 for k ≥ 1. By the jet relation this G equals J_{π/2}, which is the matching at 0.
2. **Matching at π/2 via an identity.** For any H with monodromy πm, put E := H + H∘σ − F and Ξ := E∘R − E. Then Ξ∘R = −Ξ + const identically, since E(x + π) = E(x) + const. Hence the jet of the arc equation at π/2 is equivalent to its jet at 0, for *any* pair of end jets: the two end equations are a single equation on the circle. The R-oddness of F enters exactly here.
3. **Conclusion at π/2.** Let H be a smooth circle function with jets (jet₀H₀, J_{π/2}). By step 2, the jet of H at π ≡ 0, namely jet₀H₀ + πm, solves at π/2 the same hyperbolic formal equation (I − χ*)G = jet_{π/2}g as jet_{π/2}H₁, with the same constant term (E4(ii)). By uniqueness the two agree, which is the matching at π/2. ∎

(By E3, the naive 2×2 jet system at each order has rank one. Step 2 is the reason it is always consistent.)

**Corollary E4″ (the fold on 𝒢 is a rank-one coupling)** [proved]. Let K ∈ 𝒢 and let h be an x-symmetric solution of DF(u)h = f. Then

  h(π/2) = −f(0)/(1 − λ),  h(0) = λh(π/2).

In r-coordinates, T𝒢 = {x-symmetric h : h(π/2) = 0}. Hence an x-symmetric solution is tangent to 𝒢 iff f(0) = 0, i.e. iff f ∈ W. In particular DF(u)(T𝒢) ⊂ W, and a right inverse W → T𝒢 needs no correction.

*Proof.*
1. **x-symmetry at θ = 0.** The relation (h∘σ)σ′ = h(−·) gives h(π/2)λ = h(0).
2. **Value of f at 0.** Evaluate DF(u)h = Π_odd(h + (h∘σ)σ′) at θ = 0 directly (σ0 = π/2, σ(π/2) = π, σ′(0) = λ, σ′(π/2) = 1/λ). This gives 2f(0) = h(0)(1 − 1/λ) − h(π/2)(1 − λ), which is also the derivative of (a) at 0. Substituting step 1 gives 2f(0) = 2(λ − 1)h(π/2).
3. **Tangent space.** Along 𝒢 we have r(π/2) ≡ 1. Conversely, differentiating r_t(θ_c(t)) = (ρ_t(π/4)² − 1)^{1/2} gives h(π/2) = ρ̇(π/4)(√2 − r′(π/2)/√2), and r′(π/2) = O(δ) ≠ 2. ∎

Phase 2's two normal directions behave as follows in the doubly symmetric setting:
- The sign(w) cokernel direction (pairing F(x₀) with x₀ = π/2) vanishes identically on W, because F is odd.
- The remaining normal pair (h(π/2), which is phase 2's Dc, and f(0)) is coupled with the non-zero coefficient −(1 − λ) (−0.203 = −2.54δ at δ = 0.08; −2√2δ to leading order), so it is not degenerate.

**Prop E5 (annihilator)** [proved]. Let μ be a finite signed Borel measure on I₀ with ∫(𝒜_ψA − 𝒜_χB)dμ = 0 for all A, B ∈ C(I₀). Then μ = aδ₀ + bδ_{π/2}.

*Proof.* The hypothesis says ψ_*μ = μ and χ_*μ = μ, hence ψ_*|μ| = |μ|. Let x be an interior point and Δ_x = [x, ψx) (or (ψx, x]). The sets ψⁿΔ_x, n ∈ ℤ, are pairwise disjoint and |μ|(ψⁿΔ_x) = |μ|(Δ_x). Summing over n gives |μ|(Δ_x) = 0, because |μ|(I₀) < ∞. Countably many such Δ_x cover the open arc, so supp μ ⊂ {0, π/2}. Conversely, δ₀ and δ_{π/2} are invariant under both maps. ∎

This is the primitive-level form of phase 2's Prop 9(a): sign(w) ↔ point evaluations of F at the crossings. Closedness of the range and a quantitative inverse are *not* proved; that is the drift-inversion problem of §6.

*Conjugacy form of the nonlinear equation* [heuristic/formal; working note]. With ζ_u⁻¹ = id − A∘u and 𝒫_u(z) = ∫_{z−A(u(z))}^z u − C(u(z)), phase 2's P satisfies P(u) = 𝒫_u∘ζ_u. So Q = 0 iff 𝒫_u = Z∘ζ_u⁻¹ for an R-even Z.
- Leading orders: Z = w²/2, v = w²/6 − (w²)′/4, λ_ℓ := ℓ − 2 = w²/3 (not the multiplier λ of E3).
- These reproduce phase 2's normal form (T² ≈ time-1 map of ελ_ℓ − ε³/3).
- They also give the drift prediction a ≈ (τ − id)/(χ − id) ≈ (2/3)w. At δ = 0.08 this matches §5 within 3% at the peak (0.0726 vs 0.0750) and within ~10–13% near the ends (x = 0.2: 0.0260 vs 0.0297; x = 1.5: 0.0118 vs 0.0108).

## 3. Route 2: a-posteriori Nash–Moser

### 3.1 Published engines (exact statements)

**Ekeland 2011** (Ann. IHP C 28, 91–105, Thm 4; arXiv 1011.1288). Setting: X and Y graded Fréchet spaces, Y standard; F defined on {‖x‖_{k₀} < R}. Hypotheses:
1. F(0) = 0.
2. F is continuous and Gâteaux-differentiable.
3. ‖DF(x)u‖_k ≤ c₁(u)(m_k‖u‖_{k+d₁} + ‖F(x)‖_k).
4. DF(x)L(x) = I.
5. ‖L(x)v‖_k ≤ m′_k‖v‖_{k+d₂} for all x in the ball, uniformly.

Conclusion: F maps the ball onto {‖y‖_{k₀+d₂} < R/m′_{k₀}}. The constants are **explicit**.

*Why it does not apply* [failed]. Hypothesis 5 is base-point-independent: it does not allow ‖x‖_{k+d} on the right. For our map, L(x) undoes compositions with σ_x, so its C^k norm must involve C^{k+1} norms of σ_x. Ekeland–Séré themselves call such uniform bounds "very hard to find" in examples.

**Ekeland–Séré 2021** (JEMS 23, 3323–3349; arXiv 1811.07568), Def. 2, Thm 3 and **Cor. 4** (affine version). Setting:
- tame Banach scales (V_s), (W_s), 0 ≤ s ≤ S, with smoothing projectors Π(Λ) satisfying ‖Π(Λ)u‖_t ≤ A₁Λ^{(t−s)⁺}‖u‖_s and ‖(1−Π(Λ))u‖_t ≤ A₂Λ^{−(s−t)}‖u‖_s;
- norms may depend on ε, but S and the A_i may not.

Hypotheses on Φ_ε: it is G-differentiable on 𝔅_{s₀+m}(2ε^γ), and
- (2.9) |DΦ_ε(u)h|′_s ≤ a(|h|_{s+m} + ε^{−γ}|u|_{s+m}|h|_{s₀+m});
- (2.10) there is a right inverse L_ε(u) for u ∈ 𝔅_{s₀+max(m,ℓ)}(2ε^γ);
- (2.11) |L_ε(u)k|_s ≤ bε^{−g}(|k|′_{s+ℓ′} + ε^{−γ}|k|′_{s₀+ℓ′}|u|_{s+ℓ}).

Conclusion: for g′ > g, s₁ ≥ s₀ + max(m,ℓ), δ_* > s₁ + ℓ′, S large and r > 0 small, the bound |Φ_ε(𝔞_ε)|′_{δ_*} ≤ rε^{γ+g′} for some 𝔞_ε ∈ 𝔅_S(ε^γ) implies that there is u_ε ∈ 𝔅_{s₁}(ε^γ) with Φ_ε(𝔞_ε + u_ε) = 0.
- No second-derivative or quadratic estimates are required. S₀ = O(1/(g′−g)).
- The authors write that r "could be made explicit, but we will not do it here". Their proof applies, at each Galerkin step, the Banach-space surjection theorem (their Thm 5 = Ekeland 2011 Thm 2: uniformly bounded right inverses on B_X(0,R) ⇒ f(B_X(0,R)) ⊃ B_Y(0,R/M)).

### 3.2 Application scheme

The scheme uses singular perturbation in δ:
- **Spaces.** V_s = T𝒢 ∩ H^s(ℝ/πℤ) (even polar perturbations φ with Σ_{k≡0(4)} (−1)^{k/4}φ̂_k = 0); W_s = W ∩ H^s.
- **Projectors.** Fourier truncation, followed by a rank-one correction (of the k = 0 coefficient) that restores the linear constraint. The tame bounds (2.1)–(2.2) hold after shifting the scale index to s ≥ 1.
- **Norms.** ‖·‖_{s,δ} := δ^{−p}‖·‖_{H^s} on both sides, with p ≥ 2 and any γ > 0 in Cor. 4 (the ε^γ scaling is bookkeeping).
- **Map.** Φ_δ(u) := Φ(𝔞_δ + u), where Φ(ρ) := Π_odd ℓ_{K_ρ} and 𝔞_δ is the order-N truncation of the formal solution (phase 2 Prop 5(c); analytic coefficients), adjusted to lie in 𝒢. Cor. 4 is then used with base point 0, and its domain 𝔅_{s₀+m}(2ε^γ) is the ball ‖u‖_{H^{s₀+m}} ≤ 2δ^p.

Each hypothesis has the following status:
1. **G-differentiability and (2.9) with m = 1** — standard. ρ ↦ r_K comes from the implicit equation ρ(a)cos(a − θ) = 1, and ℓ = r + r(−·). DΦ(ρ)φ involves φ∘a with coefficients in ρ′, so the tame composition estimates apply. [proved in outline; routine, not written out]
2. **Smallness.** ‖Φ(𝔞_δ)‖_{H^{δ_*}} ≤ C_Nδ^{N+1}, because Φ(ρ_δ) is analytic in δ and its Taylor coefficients vanish to order N. In scaled norms this is ≤ C_Nδ^{N+1−p} ≤ rδ^{g′} once N > g′ + p − 1. [proved modulo the routine analyticity of δ ↦ Φ(ρ_δ) in H^s]
3. **(2.10)–(2.11) with g = 1** — this is **L*₁(δ)**: there are s₀, ℓ, ℓ′, b such that for δ ∈ (0, δ₀] and every ρ ∈ 𝒢 with ‖ρ − 𝔞_δ‖_{H^{s₀+max(1,ℓ)}} ≤ 2δ^p, DΦ(ρ): T𝒢 → W has a right inverse L(ρ) with
   ‖L(ρ)k‖_{H^s} ≤ bδ^{−1}(‖k‖_{H^{s+ℓ′}} + δ^{−p}‖k‖_{H^{s₀+ℓ′}}‖ρ − 𝔞_δ‖_{H^{s+ℓ}}) for s₀ ≤ s ≤ S − max(ℓ,ℓ′).
   In the δ-scaled norms this is exactly (2.11). [OPEN]

**Theorem E6** [conditional on L*₁(δ)]. If L*₁(δ) holds for δ ∈ (0, δ₀], then for every sufficiently small δ there is a doubly symmetric, strictly convex body K_δ with H^{s₁} boundary such that
- ℓ_{K_δ} = ℓ_{R_{π/2}K_δ},
- K_δ ≠ R_{π/2}K_δ (since c₂ = δ + O(δ^p)),
- ‖ρ_{K_δ} − 𝔞_δ‖_{H^{s₁}} ≤ δ^p.

*Proof.* Apply E–S Cor. 4 with ε = δ, using points 1–3 above. Strict convexity and K ≠ R_{π/2}K are open conditions satisfied by 𝔞_δ. ∎

*Remarks.*
- Phase 2 §5 needed L*₁ **plus tame quadratic estimates** and Hamilton's theorem, or explicit constants. With E–S, only L*₁(δ) remains, and no explicit constant is needed, because the formal solutions make the defect smaller than any power of δ.
- The price is uniformity in δ → 0 with polynomial blow-up. The numerics give g = 1: s₂ ≈ 1.65δ at δ = 0.02, 0.08, 0.2, and by §5 the governing drift is ≈ 0.905δ.

**Explicit-constant variant from the M256 body** [failed]. To use the residual 2.73·10⁻⁹¹ directly one needs an explicit r in E–S Thm 3, or another explicit tame theorem. None is published (E–S state r is not made explicit). The explicit a-posteriori KAM theorems (e.g. Figueras–Haro–Luque, Found. Comput. Math. 2017) work in analytic norms with *additive* width loss. Our linearization loses width *multiplicatively* (factor γ ≈ 1.56 at δ = 0.2; phase 2 §3), so the analytic scheme diverges. Making E–S explicit is mechanical but long, and it still needs L*₁ with explicit constants. Nothing was gained by this route beyond the reduction.

## 4. Route 1: L*₂

- [conditional] E–S's *tame Galerkin right-invertibility* (Def. 2, third bullet) is exactly the statement "the truncated linearizations Π′(Λ)DF(u)|_{E(Λ)} have right inverses with tame bounds uniform in Λ ≥ Λ₀, for u ∈ E(Λ) in a fixed ball". Under it Thm 3 holds. The proof (E–S §3) "consists in finding, by induction on n and using Theorem 5 at each step, a solution u_n ∈ E_n of the problem Π′_nF_ε(u_n) = Π′_{n−1}v", with Λ_n = Λ₀^{αⁿ} and target truncations M_n = Λ_n^ϑ. Here ϑ = 1 under Galerkin invertibility; under plain tame invertibility ϑ < 1, i.e. rectangular truncations with fewer target modes than unknown modes, exactly the "targets ≤ N_t, unknowns ≤ 2N_t" set-up of phase 2's numerics. So L*₂ (phase 2 §5) follows from, and in practice is, the Galerkin form of L*₁.
- [failed] *Contraction in M.* The degree-M and degree-(M+1) solutions differ by the effect of new modes acting through the FIO Π_odd(Ψ′ − 1)R* (phase 2 Prop 7). That FIO is not almost-diagonal, so a new high mode feeds back into all lower modes at strength O(1)·(inverse norm ~ 1/(1.65δ)), with no small factor. A contraction would need exactly the uniform inverse bound.
- [failed] *Two-scale (certified M ≤ M₁ plus analytic tail).* The high modes do not see an almost-linear or almost-diagonal operator. In the arc picture (§2) they see the same two-map cohomological equation, at orbit frequency j ~ ξδ. The tail estimate is therefore L*_D at high orbit frequency (§6), not a perturbative bound. Exponential Fourier decay of the certified bodies (strip width 0.02–0.1) controls the *data*, not the inverse.
- Descent / compactness (minimise ε over a compact class) [failed]. Interior minimisers would need only density of range DF, but boundary minimisers satisfy a consistent Fritz John condition. That trade-off is the width-loss problem again.

## 5. Numerical evidence (`code_E/dynamics_E.py`, float64, nice 10)

Certified M256 coefficient files from `code_A/`:

| δ | ρ(π/4)−√2 | λ = χ′(0) | χ′(0)χ′(π/2) | τ′−1 at ends | a_max | a_max/δ | max(τ−id)/(χ−id) | (2/3)max\|w\| | Fatou span (1e−3 from ends) |
|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 2e−16 | 0.79669 | 1 + 4e−10 | ≤ 3e−10 | 0.07318 | 0.9147 | 0.07330 | 0.07498 | [−27.9, 28.4] |
| 0.12 | 2e−16 | 0.70981 | 1 + 6e−10 | ≤ 8e−11 | 0.10875 | 0.9062 | 0.10907 | 0.11169 | [−18.4, 18.8] |
| 0.20 | 0 | 0.55951 | 1 − 6e−10 | ≤ 3e−10 | 0.18019 | 0.9010 | 0.18062 | 0.18228 | [−10.7, 11.1] |
| 0.25 | 0 | 0.47407 | 1 − 8e−10 | ≤ 7e−10 | 0.22626 | 0.9050 | 0.22533 | 0.22362 | [−8.3, 8.7] |

Notes on the table:
- The residuals ~1e−10 are central-difference errors (h = 1e−6); E3 makes these quantities exact.
- 0 is the attractor of χ and π/2 its repeller; τ moves points toward 0, so the drift a(t) := t(τx) − t(x) is positive. Here t is the Koenigs–Fatou coordinate of χ at 0, normalised by t(χx) = t(x) + 1 and checked to 1e−14.
- **a(t) is one-signed at every body** and vanishes only at the ends (exponentially in |t|).
- −log λ ≈ 2.84δ at δ = 0.08, matching the leading order λ ≈ 1 − w′(0) = 1 − 2√2δ (−log λ ≈ 2.83δ).
- [numerical] The ratio a_max/δ is ≈ 0.905 (range 0.901–0.915) across δ ∈ [0.08, 0.25]. The normal-form value is (2/3)·max|w|/δ ≈ 0.93 (2√2/3 ≈ 0.943 in the limit δ → 0).
- [heuristic] *Leading-order inverse of (D).* For the orbit mode e^{2πijt}, take H̃₀ = e^{2πijt}E(t) with E = Φ_jβ/(1 − e^{2πija(t)}) and Σ_n β(·+n) = 1.
  - β is supported where ja(t) mod 1 ∈ [¼, ¾] if j ≥ 1/(2a_max), and near a_max otherwise.
  - The worst mode is j = 1, with amplification 1/(2sin(πa_max)) = (0.176–0.192)/δ (in the output file), times sup β ≥ 1. So g = 1, with **no derivative loss**. The constant mode costs O(1) through m.
  - [numerical] Further measured quantities: sup|da/dt| = (1.32–1.47)δ² in Fatou time, and the bulk {a > a_max/2} has Fatou length (0.81–0.91)/δ.
  - The error terms are O(j·a·sup|a′|), and the non-resonant localisation needs j·sup|a′| ≲ ¼. So the construction controls itself for |j| ≲ j_* := δ⁻²/(4·1.4) ≈ 0.18δ⁻².
  - This is consistent in order of magnitude with phase 2's measured s₂ ≈ 1.65δ.

### 5b. Singular values of the reduced drift operator (`code_E/drift_svd_E.py`, output `code_E/drift_svd_E.txt`)

The operator is (D) in the Koenigs–Fatou coordinate t of χ:

  𝒟H̃(t) = Σ_n [H̃(t+n) − H̃(t+n+a(t+n))], t ∈ [0,1),

with H̃ supported in the window W = {a > frac·a_max} (sine basis, K ≥ 2.5·J·|W| modes), mapping L²(W, dt) → L²(ℝ/ℤ). Orbit modes are restricted to 1 ≤ |j| ≤ J, since j = 0 is absorbed by m. Here a(t) is a cubic spline through 6000 points. "LO" is the leading-order value σ_j^{LO} = (∫_W 4sin²(πja(t))dt)^{1/2} of the slowly modulated construction (for its minimal-norm version).

| δ | window (frac) | \|W\| | σ_min, bands 1..J | min_j σ_j^{LO} | σ_min/√δ | high bands (in units of j_*) | σ_min, high bands | σ_min/\|W\|^{1/2}, high bands | LO min per band / √(2\|W\|) |
|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.1 | 9.96 | 1.95614–1.95618 (J = 2, …, 160; K = 1015–39850) | 1.95297 | 4.374 | 10..40 (2.2–8.9) / 40..160 (8.9–35.6) / 160..640 (35.6–142) / 640..1600 (142–356) | 3.327 / 3.266 / 3.338 / 3.211 | 1.054 / 1.035 / 1.058 / 1.017 | 4.191, 4.191, 4.373, 4.420 / 4.463 |
| 0.20 | 0.3 | 6.12 | 1.90568–1.90569 (J = 20, 80) | 1.90649 | 4.261 | 20..80 (4.4–17.8) | 2.375 | 0.960 | 3.233 / 3.499 |
| 0.12 | 0.1 | 17.17 | 1.60052–1.60053 (J = 12, 50, 100) | 1.59988 | 4.620 | 25..100 (2.0–8.0) / 100..300 (8.0–24.0) | 4.521 / 4.449 | 1.091 / 1.074 | 5.485, 5.661 / 5.860 |
| 0.08 | 0.1 | 26.06 | 1.34063–1.34064 (J = 28, 84, 140) | 1.34038 | 4.740 | 56..140 (2.0–5.0) / 140..400 (5.0–14.2) / 400..1000 (14.2–35.6) | 5.965 / 5.903 / 5.337 | 1.168 / 1.156 / 1.045 | 6.750, 6.965, 7.071 / 7.220 |

(The deepest runs use K = 65180 sine modes and 2001 orbit modes at δ = 0.08, and K = 39850 and 3201 at δ = 0.2. Restricting H̃ to W can only lower σ_min, so the numbers are conservative for the full problem.)

[numerical] Four conclusions:
1. The smallest singular value of the reduced operator does not move when the band is enlarged from j_* to 5–36 j_*. It equals the explicit leading-order value of the j = 1 mode to 0.02–0.3%.
2. The open regime |j| ≳ j_* is *better* conditioned: σ_min there is 72–88% of the leading-order value and 1.2–4.4 times the global σ_min. Resonances (ja(t) ∈ ℤ) are avoided by the minimal-norm solution, as the heuristic predicts.
3. σ_min/√δ ≈ 4.4–4.7 across δ ∈ [0.08, 0.2], consistent with σ₁^{LO} ≈ 2π(∫_W a²)^{1/2} ∝ δ·δ^{−1/2}.
4. In the normalisation of the dual inequality of §6, the high-band constant σ_min/|W|^{1/2} lies in [1.03, 1.17] for frac = 0.1 (0.96 for the bulk-only window frac = 0.3).
   - It decays mildly with j/j_*: at δ = 0.08 it goes 1.168 → 1.156 → 1.045 over 2–36 j_*.
   - The decay is the same in units of j_* at different δ: about 1.04 for the bands ending at 36 j_*, both at δ = 0.2 and at δ = 0.08.
   - At δ = 0.2 it does *not* continue: 1.054, 1.035, 1.058, 1.017 on the bands 2–9, 9–36, 36–142 and 142–356 j_* (orbit frequencies up to 1600). So no derivative loss is visible in L² at fixed δ.
   - This is the scaling expected if the open core holds with σ ≥ c|W|^{1/2} uniformly in δ and j. Uniformity in δ is tested only down to δ = 0.08.

These are Fatou-time L² norms. Converting to the x-space norms of phase 2 introduces the Jacobian dx/dt ≈ 1.4δ in the bulk, so the √δ here and the δ of phase 2's s₂ are not in conflict. The quantitative statement transferred is: inverse cost of order δ⁻¹ in x-norms, with the worst direction being the lowest non-constant orbit mode.

## 6. The smallest missing estimate

**L*_D (drift inversion).** There are δ₀ > 0, s₀, ℓ, ℓ′ ≥ 0 and constants C_s such that the following holds for every δ ∈ (0, δ₀] and every K ∈ 𝒢 with ‖ρ_K − 𝔞_δ‖_{C^{s₀+ℓ}} ≤ δ^p:

for every Φ ∈ C^∞(ℝ/ℤ) (orbit circle of χ_K, in its Koenigs–Fatou coordinate) there are H₀ ∈ C^∞(I₀), constant near both ends, and m ∈ ℝ with

  S^{χ_K}(𝒜_{τ_K}H₀) = Φ + πm,  ‖H₀‖_{C^s(I₀)} + |m| ≤ C_sδ^{−1}(‖Φ‖_{C^{s+ℓ′}} + ‖Φ‖_{C^{s₀+ℓ′}}‖ρ_K − 𝔞_δ‖_{C^{s+ℓ}}δ^{−p}).

[conditional] **L*_D ⇒ L*₁(δ) ⇒ (Theorem E6) exact counterexamples for all small δ.** The first implication uses:
- Prop E4;
- Lemma E3′ with tame bounds (orbit sums along χ, constants O(1/(1−λ)) = O(1/δ));
- Borel corrections of the end jets (Lemma E4′);
- tangency to 𝒢, which is automatic for f ∈ W (Corollary E4″);
- symmetrisation;
- the change of variables between r-coordinates (h) and polar coordinates (ρ̇), which is a tame isomorphism of the tangent spaces.

These steps are routine but not written out.

**Status of L*_D.**
- The explicit construction of §5 covers orbit frequencies |j| ≲ j_* ≈ 0.18δ⁻². With the fundamental-domain length Δ ≈ 1.46δ at the peak, this is spatial frequency ξ ≲ ξ_* := 2πj_*/Δ ≈ 0.8δ⁻³. [heuristic; the error terms are explicit and could be made rigorous using the one-signed drift and the bound a′ = O(δ²)]
- **The genuinely open piece is the regime |j| ≳ δ⁻².** There the phase e^{2πija(t)} rotates within a single fundamental domain, so (D) is no longer a slowly-modulated multiplier. It becomes a two-map Fourier-integral problem on T*I₀, which is microlocal in nature. No quantitative estimate for it was obtained; Proposition E11 below gives a qualitative, band-wise one.
- **Dual form (twist non-invariance)** [proved: the identity and the duality are elementary]. In Fatou time, 𝒟 = P(I − U), where (UH̃)(t) = H̃(τ̃t), τ̃ := id + a, and P is the 1-periodisation. Hence

    𝒟*Φ = 1_W·(Φ − (τ̃⁻¹)′·Φ∘τ̃⁻¹),

  Let Π₀ remove the mean (the mean is absorbed by m). Then Π₀𝒟: L²(W) → L²₀(ℝ/ℤ) has a right inverse of norm ≤ 1/σ iff

    ‖Φ − (τ̃⁻¹)′·Φ∘τ̃⁻¹‖_{L²(W)} ≥ σ‖Φ‖_{L²(ℝ/ℤ)} for all 1-periodic Φ of mean zero.

  - For a single mode e^{2πijt}, the left side is ≈ (∫_W 4sin²(πja))^{1/2} = σ_j^{LO}. It tends to √(2|W|) once |j|·a_max ≫ 1 (i.e. |j| ≫ δ⁻¹), because ja(t) then sweeps many periods across W. So in the open regime there are no small divisors mode by mode.
  - The danger is instead high-frequency *combinations* that are approximately invariant on W under both t ↦ t + 1 and the twist τ̃. Wave-packet picture: for |j| ≫ δ⁻², τ̃* maps a packet at (t₀, 2πj) of width ≪ a(t₀) to a disjoint packet at (τ̃⁻¹t₀, 2πj(1 + a′(t₀))). Approximate invariance would require these chains to close up under the period-1 identification.
  - [numerical] The §5b high-band values show that no such combination exists for δ ∈ [0.08, 0.2], up to 24–356 j_*. There σ ≥ 0.72·min σ_j^{LO} on each band and σ ≥ 1.01|W|^{1/2} (window frac = 0.1).
  - **The open core of L*_D** is this inequality for Φ with Fourier support |j| ≳ δ⁻², with σ ≥ c|W|^{1/2} uniformly in δ. It must then be upgraded to H^s/C^s with tame constants.
- Evidence for this regime comes from two sources:
  - Phase 2's singular values (bounded below at ~1.65δ up to 1280 target modes). Since ξ_* ≈ 100 at δ = 0.2, ≈ 1500 at δ = 0.08 and ≈ 10⁵ at δ = 0.02, those data sample the open regime only at δ = 0.2 (up to ~13ξ_*).
  - The reduced operator itself (§5b, L² norms): the high-band constant σ_min/|W|^{1/2} stays in [1.01, 1.17]. This holds up to 356 j_* (j = 1600) at δ = 0.2, 36 j_* at δ = 0.08 and 24 j_* at δ = 0.12, with no trend at large j/j_*.
- That is [numerical] support for an L² version of L*_D at fixed δ ∈ [0.08, 0.2]. It does not show uniformity as δ → 0, nor the C^s tame form.

**Proposition E11 (band-wise non-invariance at high frequency; qualitative)** [proved, modulo two standard facts of semiclassical analysis: existence of semiclassical defect measures for bounded L² sequences (Gérard; Lions–Paul), and the change-of-variables formula for the principal symbol of an h-pseudodifferential operator].

Hypotheses:
- W = [t₋, t₊] with |W| > 1, and a ∈ C^∞(ℝ) with |a′| < 1/2, so that τ̃ = id + a is a diffeomorphism. Put U*Φ := (τ̃⁻¹)′·Φ∘τ̃⁻¹.
- 0 < a ≤ a_max < 1/2 near W̄.
- **(Mon)** a′ > 0 (or a′ < 0) on some [α, β] ⊂ W° with β − α ≥ 2 + 3a_max.

Conclusion: for all 0 < c₁ < c₂ there are J₀ and c > 0 such that, for all J ≥ J₀ and all 1-periodic Φ with Fourier support in {c₁J ≤ |j| ≤ c₂J},

  ‖Φ − U*Φ‖_{L²(W)} ≥ c‖Φ‖_{L²(0,1)}.

*Proof.*
1. **Set-up.** Suppose not. Then there are 1-periodic Φ_k, band-limited at J_k → ∞, with ‖Φ_k‖_{L²(0,1)} = 1 and ‖Φ_k − U*Φ_k‖_{L²(W)} → 0. Put h_k = 1/(2πJ_k), cut Φ_k off smoothly to a neighbourhood of W̄ ∪ τ̃⁻¹W̄, and pass to a subsequence with a defect measure μ ≥ 0 on W° × ℝ_ξ. Writing Op_h(b)e^{iλt} via the Weyl formula shows:
   - (a) supp μ ⊂ W° × {c₁ ≤ |ξ| ≤ c₂};
   - (b) the t-marginal of μ is the vague limit ν of |Φ_k|²dt on W°. ν is 1-periodic with ν([s, s+1]) ≥ 1 (compact sets are upper semicontinuous under vague limits), so μ ≠ 0.
2. **Periodicity.** Weyl quantisation commutes with translations and Φ_k(·+1) = Φ_k. Hence supp μ is invariant under T₁^{±1}: (t, ξ) ↦ (t ± 1, ξ), whenever both points lie in W° × ℝ.
3. **The twist.** ⟨Op(b)U*Φ, U*Φ⟩ = ⟨U Op(b) M_J U⁻¹Φ, Φ⟩, with Uu = u∘τ̃ and J = (τ̃⁻¹)′. The change of variables gives ∫b dμ = ∫(b∘κ)/τ̃′ dμ, with κ(t, ξ) = (τ̃t, ξ/τ̃′(t)). Hence κ maps supp μ into supp μ (where defined in W°).
4. **Loops.** Let A = [α + a_max, β − 1 − a_max], which has length ≥ 1. Let p₀ = (t₀, ξ₀) ∈ supp μ with t₀ ∈ A, and suppose a′ > 0 on [α, β].
   - Apply κ until the t-coordinate lands in [t₀ + 1 − a_max/2, t₀ + 1 + a_max/2]. This is possible because each step is ≤ a_max. Then apply T₁⁻¹.
   - All points stay in [α, β] ⊂ W° and in supp μ. Each loop has ≥ 1 κ-step, so |ξ| is multiplied by at most (1 + min_{[α,β]} a′)⁻¹ < 1.
   - Iterating, |ξ| → 0, which contradicts (a). Hence supp μ ∩ (A × ℝ) = ∅. (If a′ < 0, then |ξ| → ∞, again contradicting (a).)
5. **Conclusion.** A + ℤ ⊃ ℝ, so by step 2, supp μ ∩ (W° × ℝ) = ∅. This contradicts (b). ∎

*Scope.*
- E11 applies to the drift a(t) of every tested body [numerical; `code_E/mon_check_E.py` → `mon_check_E.txt`]. At each of the four bodies, a′ has exactly one sign change on W (window frac = 0.1). The two monotone stretches have Fatou lengths 3.7–13.0, against 2 + 3a_max = 2.2–2.7, with |a′| ≥ 0.02·max|a′| on them. A rigorous application at one body would also need a certified sign of a′ on one such stretch; that was not done.
- It proves that the reduced operator has **no approximate kernel concentrated in one dyadic band of high orbit frequency**, at each fixed body, with a non-explicit constant.
- It does **not** give:
  - the gluing across bands (cross-band leakage is O(sup|a′|) = O(δ²), to be compared with the unknown c);
  - explicit constants;
  - uniformity in δ;
  - the tame C^s form.
- The mechanism (loops κⁿT₁⁻¹ change log|ξ| by ≈ −(a(t+1) − a(t))/a(t) per loop) suggests the natural quantitative route: an escape-function/positive-commutator argument with the order-0 symbol log|ξ| + G(t), working at all scales at once. [heuristic]

## 7. Novelty

These items are, to our knowledge, new relative to `constructor_A*.md`, the paper and the literature:
1. **E0: the fold is a linear constraint.** In the doubly symmetric class, the fold-removing constraint of phase 2 is the *affine hyperplane* ρ(π/4) = √2 in polar coefficients, with an automatically matching codimension-one target space W. This replaces the G-form division by w².
2. **E3: the area identity holds on the whole G-class**, so the endpoint dynamics (χ, ψ hyperbolic with reciprocal multipliers, τ = σ² parabolic) is a property of the class, not of solutions.
3. **E2/E4: a reduction of the linearization** (an FIO on the circle) to one cohomological equation on the orbit circle of χ, with an explicit recovery of the second unknown. The quantity governing invertibility is the drift a(t) of σ² in the Fatou coordinate of χ: one-signed, a_max ≈ 0.905δ at all tested δ. This turns phase 2's black-box singular value 1.65δ into a mechanism, and isolates the open part of L*₁ in a specific frequency regime (orbit frequency ≳ δ⁻²).
4. **E6: a conditional theorem with a precise published engine** (Ekeland–Séré Cor. 4). The route needs no second derivatives and no explicit constants, so only L*₁(δ) stands between the existing formal solutions and an exact counterexample.
5. **E11 and the dual form: the first rigorous information on the open regime.** L²-drift inversion is equivalent to a non-invariance inequality for the twist τ̃ = id + a acting on 1-periodic functions. Band by band at high frequency, this inequality is proved qualitatively, by a defect-measure argument in which loops (κⁿ followed by a unit translation) contract frequencies on monotone stretches of the drift.

## 8. Ledger

- [proved] Lemmas 1.1, 1.2; Props E1, E2, E3, E4, E5; Lemmas E3′, E4′ (end jets at all orders); Corollary E4″ (the fold on 𝒢 as a rank-one coupling h(π/2) = −f(0)/(1−λ)).
- [proved in outline / routine] tame direct estimate (2.9) for Φ on T𝒢; δ-analyticity of the formal defect; the implication L*_D ⇒ L*₁(δ).
- [conditional] Theorem E6 (on L*₁(δ)); L*₂ ⇐ Galerkin form of L*₁.
- [numerical] Table of §5 (four certified bodies, float64); drift-operator SVD of §5b (three bodies; bands up to 356 j_* at δ = 0.2, 36 j_* at δ = 0.08, 24 j_* at δ = 0.12).
- [heuristic] the leading-order drift inversion and its domain of validity |j| ≲ 0.18δ⁻²; the conjugacy-form leading orders.
- [failed] explicit-constant Route 2; contraction in M; two-scale closure; descent/compactness; Ekeland 2011 Thm 4 (base-point-independent bounds).
- [proved] the dual form of L²-drift inversion (§6, twist non-invariance inequality).
- [proved, modulo standard semiclassical facts] Proposition E11 (band-wise qualitative non-invariance at high frequency, at any fixed drift with a long monotone stretch). Its hypothesis (Mon) holds numerically at all four bodies [numerical]; it is not certified.
- **Exact counterexample: not proved.** The single missing input is L*_D at orbit frequencies ≳ δ⁻² (equivalently L*₁(δ)). Its L² core is the twist non-invariance inequality of §6 for Fourier support |j| ≳ δ⁻², uniformly in δ. E11 proves it band by band at fixed δ, without constants; what is missing is a quantitative, all-scales version, e.g. by an escape function.
