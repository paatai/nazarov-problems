Curated by Paata Ivanisvili

# N082 (bi-Lipschitz factorization F = φ·(U∘h) in the disc): hostile audit of constructor_C.md

- Target: `targets/bilipschitz-factorization-literal/constructor_C.md`, md5 05614838e77654568dbcdf8fa2b387fe.
- Started: Tue Dec 29 19:25 PST 2026.
- **FINAL VERDICT (Tue Dec 29 08:03:21 PM PST 2026):**
  - **T1 (Theorem 1): VALID.**
  - **T2 (Theorem 2, linear problem) with Lemma 4.1: VALID.**
  - **P3.3 (the map h, C¹ also at the critical zeros): VALID.**
  - The literal question of the source (§7.1, both arXiv versions) is answered: yes, with φ a positive function chosen after F, C(‖q‖) = 1+C‖q‖. The restatement of the sheet (φ a solution of the same equation, chosen after F) stays open.
  - Issues: eight, all cosmetic (Section 2, with the text of each fix); one sentence in a remark (Section 8 (5) of the target) is wrong, it is not used. The constants are absolute but not explicit (compactness).
- Not checked: the project-internal credits to `../bilipschitz-factorization-3/`; the text of the classical theorems beyond Section 5; other reports on N082 were not read.

## 0. Claims under audit
- **T1 (Theorem 1).** Absolute ε₀, C₀: q ∈ L^∞(𝔻) real, ‖q‖ ≤ ε₀, F ≢ 0 real, ΔF+qF = 0 in 𝔻 ⟹ F = φ·(U∘h), U harmonic in 𝔻, h a C¹ diffeomorphism of 𝔻 onto 𝔻, h(0) = 0, φ continuous, |φ−1| ≤ C₀‖q‖, ‖Dh−I‖ ≤ C₀‖q‖.
- **T2 (Theorem 2).** The linear problem Δ(ψF)−4Re ∂_z(μf) = Σρ_x (f = 2F_z) has a bounded linear solution operator between the weighted ℓ¹-type spaces 𝒳 → 𝒴, norm absolute.
- **P3.3.** μ in the weighted space, small norm κ ⟹ h: 𝔻 → 𝔻 with coefficient μ, ‖Dh−I‖ ≤ Cκ, C¹ also at the critical zeros.
- Interpretation: the printed question of the source has the answer yes; the restatement of the sheet (φ a solution of the same equation) is not treated.


## 1. Table: step – what I checked – result
(second pass; every line re-derived by hand; numerical constants re-computed, see `n082_C_audit_code/`)

| Step | What I checked | Result |
|---|---|---|
| Source, §7.1 | read in both arXiv versions. v1 p. 31: "a positive function φ, 0 < C^{-1}(ε) ≤ φ ≤ C(ε)", "C¹-smooth with controlled differential ‖dh‖, ‖dh^{-1}‖ ≤ C(ε)"; v2 p. 30: "a positive function φ", "C¹-smooth (or Lipschitz)", C(‖q‖). Lemma 3.4 (both versions) is with the φ of Lemma 3.3 | quotation in the text correct |
| §1 (1.1), φ₀ | scaling (ρ ≤ 1, ‖q‖ ≤ 1); fixed point w = 𝔾(q+qw): ‖w‖ ≤ 1/15; div(φ₀²∇(F/φ₀)) = 0 | correct |
| Lemma 2.1 | (i)–(v); (iv): \|z'−w\| ≤ (1+1/0.99)ρ/A, s ≤ 1.5152ρ, D(z',s) ⊂ D(w,1.54ρ), M ≤ 8(\|F(z')\|+ρ\|∇F(z')\|) | correct |
| Lemma 2.2 | ρ₁ ≤ 1 automatically; 1.7ρ₁/2 ≥ 4δ; \|F(z)\| ≥ 0.9m; contradiction with (v) needs 2δ ≤ (1−\|z\|)/10, true since 1−\|z\| ≥ 80δ | correct |
| (2.1)–(2.4) | constants: C₁ → A, C₂ → c₀ (depends on A, C₁, C₂ only) → C₃ = C₂(1+3C₁/c₀), c₁ = c₀/(4C₂); no circle | correct |
| Lemma 2.3 | (a) cover, Σd_x² ≤ 100; (b) d_y ≤ 1.0041 d_x, D_y ⊂ D(z_x,41.3d_x); (d) partition of unity: at most one factor ≠ 1, sum ≥ 1 | correct |
| (3.1) | monotonicity of t/(t+a) | correct |
| 𝒳, 𝒴 complete | 𝒳_x is a quotient of a Banach space by a closed subspace; sup of weighted ℓ¹ sums: Cauchy sequences converge cell by cell, Fatou | correct |
| Lemma 3.1, (3.4) | own derivation, see 3.1 below; symbolic test on explicit h, U | correct |
| Prop. 3.2 | every term of 𝒩 is quadratic in (μ, ψ, d∇ψ); cell norms are submultiplicative; Σ‖Y‖²_{(x)}Φ_x ≤ ‖Y‖²_𝒴 | correct |
| Theorem 2 from Lemma 4.1 | order of the sums over Q and x; locally finite cover; telescoping sum | correct |
| Lemma 4.1 as used | (4.2), (4.3) are needed for every z ∈ ℂ, and are stated so | correct |
| Lemma 5.1 | (i) uses R ≥ 100, r-dependent counts only in C_*, N_*; (ii) chain through the cells meeting Δ₀; Δ₀ ∩ Z = ∅ because A·25c₀ ≤ 25·10^{-4}; (iii) 𝒞 finite | correct |
| Lemma 5.2 | see 3.2 below. Compact component ⇒ neighbourhood N with ∂N ∩ K = ∅ (component = quasi-component in the compact set K ∩ D̄(0,2)); maximum principle for F/φ₀; Lemma 2.2 with M = 2Λ | correct |
| Lemma 5.3 | hitting probability 0.2927 > ¼; exterior Green function ≤ 1.29; the removed cores B_y are essential; other cores B_{y'} do not meet D(ζ,d_y/100) (0.0601 < 1/12) | correct |
| Lemma 5.4 | (A), (C) layer-cake integrals, (B) two cases for z, log-capacity term; ϑ → 0 | correct, see 3.3 |
| Case 1 | Green potential, cut-off, (5.2), (5.3); C in (5.3) independent of Λ, R, r | correct |
| Case 2 | (5.4) with Kato and Harnack; p_y ∝ ω_yS_y; Lemma 5.5; the case distinction depends on (F,Q) only, not on ρ, so all maps are linear in ρ | correct, see 3.3 (d), 3.4 |
| 5.8 | order Λ → R → r → ε₁ | correct |
| Lemma 6.1, 6.2 | (a), (b); reflection (coefficient (z/z̄)²·conj μ(1/z̄)); weights of the reflected discs | correct |
| 6.3 | splitting at \|z\| = 2/3; composition formula; Möbius map M: 0.6957 ≤ \|M\| ≤ 0.9927, 0.0332 ≤ \|M'\| ≤ 1.1796 on D̄(0,¾) | correct |
| Section 7 | simple discs near a zero of order k ≥ 2; tail of the ℓ¹ sum; Dh continuous at Z | correct |

**Tests of the statement:** Section 3.7 (explicit examples, linear programs `check3_*`, `check4`).

## 2. Issues
- **I1 (cosmetic, wrong remark, not used).** Section 8 (5): "The exponent 1/6 … must be smaller than a third of the exponent in Lemma 5.2 (i)". With exponent β = ½ in Lemma 5.2 a third is 1/6 itself, so the remark contradicts the proof. The true condition for weights with exponent α and exit exponent β is α < β/(1+β): with W(ρ) ≤ min(a, C(Λ/ρ)^β) one gets Σ_{∂_a}ω_yR_y^α ≤ CΛ^αa^{1−α/β}, and max over a of min(1,1/(Λa))·Λ^αa^{1−α/β} = Λ^{α−1+α/β}, which is small iff α(1+1/β) < 1; (C) needs α < β only. For β = ½ this is α < 1/3; the proof uses α = 1/6 and gets Λ^{-1/2}. Correct text: "must be smaller than β/(1+β), β the exponent in Lemma 5.2 (i); here β = ½ and 1/6 < 1/3". (The bracket after Lemma 5.2, "α < β/3 can be used", is sufficient and correct.)
- **I2 (cosmetic).** Theorem 1 does not say in which sense F is a solution. Add: "F ∈ L¹_loc(𝔻) and ΔF+qF = 0 in 𝒟'(𝔻); then ΔF ∈ L¹_loc, so F ∈ L^p_loc for all p < ∞, so F ∈ W^{2,p}_loc for all p < ∞."
- **I3 (cosmetic).** "𝒳 and 𝒴 are Banach spaces" (3.3) has no proof. Add: "𝒳_x is the quotient of the Banach space of pairs (a,b) by the closed subspace {a+div b = 0}. If (ρ⃗ⁿ) is a Cauchy sequence, then ρⁿ_x → ρ_x in 𝒳_x for every x, and for every finite set X' ⊂ X and every z, Σ_{x∈X'}‖ρⁿ_x−ρ_x‖_xΦ_x(z) ≤ liminf_m‖ρ⃗ⁿ−ρ⃗^m‖_𝒳. The same argument works for 𝒴, because the D_x cover 𝔻∖Z and ‖·‖_{(x)} controls the C^{1,1/2} norm of ψ and the C^{1/2} norm of μ on D_x."
- **I4 (cosmetic).** End of 5.7: "|z_v−z_Q| ≤ 3Rd_Q" does not follow from Lemma 5.1 (i) as stated (that gives 4.5Rd_Q), only from the sharper bounds in its proof (d_x ≤ 1.02(1+10^{-4}R)d_Q, |z_x−z_Q| ≤ Rd_Q+2.01(1+10^{-4}R)d_Q). Write 5Rd_Q; only C_* changes.
- **I5 (cosmetic).** Add after 5.8: "ε₂, and hence ε₀, C₀, come from a compactness argument; they are absolute, but no explicit value is obtained."
- **I6 (cosmetic).** Double use of letters: h_y (Lemma 5.3) and the map h; G (5.6) and G = (1+ψ)F; a (5.4) and a₀, a in 𝒳_x; T and 𝒯.
- **I7 (cosmetic).** Section 8 (3) "without any loss": say "up to absolute constants (apply the estimate for harmonic functions in 0.9𝔻; h(0) = 0, U(0) = 0 if F(0) = 0)".
- **I8 (sheet text, Section 12).** Add: "Whether φ can be chosen as a solution of the same equation, after F, remains open", and delete in the list "Not answered" of the sheet the sentence "The same is open if φ may be any positive function, not necessarily a solution".

No fatal issue, and no issue that touches the logic of the proof.

## 3. Decisive points, own derivations

**3.1 The exact equation, for bounded measurable μ, across {F = 0} and across Z.** We look for a real G with G = Re 𝒲, 𝒲_z̄ = μ𝒲_z. Put X = 𝒲_z. Then p := 2G_z = X + conj(𝒲_z̄) = X+μ̄X̄, hence X = (p−μ̄p̄)/(1−|μ|²) and 𝒲_z̄ = μX = (μp−|μ|²p̄)/(1−|μ|²) = 𝒥. Given G ∈ W^{1,2}_loc, define X := p−𝒥̄ and 𝒥 by these formulas (algebraic identities a.e., only |μ| ≤ k < 1 is used). A pair (X,𝒥) ∈ L²_loc is (𝒲_z,𝒲_z̄) for some 𝒲 ∈ W^{1,2}_loc of a disc iff ∂_z̄X = ∂_z𝒥 in 𝒟'. Now ∂_z̄X = ½ΔG−conj(∂_z𝒥), so the condition is ½ΔG = 2Re ∂_z𝒥, i.e. (3.3). All is in 𝒟'; no regularity of μ is needed, and the nodal set plays no role (ψF, μf are just functions; no division by F or f occurs in (3.3), (3.4)). By Stoilow 𝒲∘h^{-1} is holomorphic, so G∘h^{-1} is harmonic near every point of h(𝔻∖Z). The equation is never needed on Z: Z is discrete, U is bounded near h(Z), so h(Z) is removable for the harmonic function U. Splitting (3.4): 𝒥−μf = μ(p−f)+|μ|²(μp−p̄)/(1−|μ|²), p−f = ψf+2ψ_zF; symbolic test with two explicit (h,W,ψ): residuals 10^{-40} (`check1`). **Correct.**

**3.2 Exit probabilities (Lemma 5.2 (i)).** K = {|F/φ₀| ≥ 1.2ΛS_Q} ∪ (ℂ∖𝔻) is closed. If it had a bounded component K₁, then K₁ ⊂ 𝔻 compact, and |u| would have an interior strict maximum over a neighbourhood N with ∂N ∩ K = ∅; impossible, as div(φ₀²∇u) = 0. So every component contains ℂ∖𝔻, and K is connected. K comes close to Q: by the choice of δ(z_Q) as (almost) the largest simple scale, |F| cannot stay below MS on D(z_Q,80C₁Mδ) (otherwise F would be almost constant on D(z_Q,4δ), and D(z_Q,2δ) would be simple); with M = 2Λ this gives dist(z_Q,K) ≤ 160C₁Λδ(z_Q) = C'Λd_Q, unless this disc leaves 𝔻, and then ℂ∖𝔻 ⊂ K is as close. T ∩ K = ∅. Beurling's projection theorem in D(z_Q,ρd_Q) (quoted correctly: Garnett–Marshall III.9.2, for closed sets E: ω(0,E) ≥ ω(0,E*), E* ⊃ [C'Λ,ρ) here) gives P(leave D(z_Q,ρd_Q) before τ) ≤ C(Λ/ρ)^{1/2}. No property of T (connectedness, regularity) is used. **Correct; C is independent of Λ, R, r, F, Q.**

**3.3 The factor ½ at every point z (Lemma 5.4, (5.3), Case 2), general exponents.** Weights with exponent α, exit exponent β (text: α = 1/6, β = ½). For y ∈ ∂𝒞 put R_y = 1+|z_y−z_Q|/d_Q ≥ 26.
 (a) *Pointwise comparison.* d_y ≤ R_yd_Q (d is Lipschitz) and t/(t+s) increases in t, so for EVERY z ∈ ℂ: Φ_y(z)^{1/α} ≤ R_yd_Q/(R_yd_Q+|z−z_y|) ≤ R_yd_Q/(d_Q+|z−z_Q|) = R_yΦ_Q(z)^{1/α}. So Σ_yω_yΦ_y(z) ≤ Φ_Q(z)Σ_yω_yR_y^α: the dependence on z has disappeared, far cells included.
 (b) *Tail.* 3D_y lies at distance ≥ R_yd_Q/2 from z_Q, so Σ_{R_y≥ρ}ω_y ≤ C(Λ/ρ)^β.
 (c) *Far cells ∂_c:* Σω_yR_y^α ≤ CΛ^βR^{α−β}, small for R ≥ R(Λ) if α < β.
 (d) *High cells ∂_a, total mass a:* Σω_yR_y^α ≤ CΛ^αa^{1−α/β} (split the integral at ρ₀ = Λa^{-1/β}). In Case 2 the relative strength carries the factor S_Q/S_* ≤ C min(1,1/(Λa)); the maximum over a is at a = 1/Λ and equals Λ^{α−1+α/β}. Small iff α < β/(1+β).
 (e) *Small cells ∂_b (d_y ≤ rd_Q):* (a) is not enough here; the gain comes from Φ_y itself. |z−z_Q| ≥ 3Rd_Q: Φ_y(z) ≤ (2r)^αΦ_Q(z). |z−z_Q| < 3Rd_Q: Φ_Q(z) ≥ (4R)^{−α}; cells at distance ≥ r^{1/2}d_Q from z have Φ_y(z) ≤ r^{α/2}; the cells closer to z have total mass ≤ N₀ω(D(z,4r^{1/2}d_Q)), and this is ≤ C(Λ/ρ)^β+log(2ρ)/log(ρ/2r^{1/2}) for every ρ ≥ 3R. For fixed Λ, R this tends to 0 as r → 0, uniformly in z, F, Q.
 In Case 1 all S_y, y ∈ ∂𝒞, are ≥ S_Q/(2C₃) and ∂_a = ∅; in Case 2 the relative strengths are ≤ Cω_yS_Q/S_* with S_* ≥ cS_Q. The constants in front (Harnack on 25D_Q, derivatives of χ at the scale d_y, C₃, C₈, C₉, N₀) do not contain Λ, R, r. So Λ → R → r is a legitimate order. **Correct.**
 *Why there is no conservation law against (4.3):* in Case 1 all harmonic moments of the source are conserved, and the gain is only the spreading over many small cells (e) near K; in Case 2 only the total mass is conserved, and it is given to cells with S_y ≥ ΛS_Q (d). In the extreme case F = const all cells are of Whitney type, there is only (e), and the sources run to the circle, where they disappear.

**3.4 Case 2: which family is compact, why the limit problem is solvable (Lemma 5.5).** Rescale by d_Q, S_Q. The region 𝒞̄ consists of at most N_*(R,r) discs with centres in |ζ| ≤ 2R and radii in [r/2,R]; on the discs 100D̂_v one has |F̂| ≤ C₃²Λ and |ΔF̂| ≤ ‖q‖C₃²Λ. So the set of all rescaled configurations (discs + F̂) with ‖q‖ → 0 is precompact in C¹ near V = ∪10D̄_v, and the limits are harmonic near the compact connected set V. The definition of Case 2 passes to the limit (|F^∞(ζ)−F^∞(0)| ≥ ¼ somewhere in V), so f^∞ = 2∂_zF^∞ ≢ 0 is holomorphic with finitely many zeros in V.
 *Critical zeros in the region or on its boundary:* harmless. One only needs a connected compact set K in the open connected set V₁∖{f^∞ = 0} which contains one circle around every cell; removing finitely many points does not disconnect a plane domain, and the radii s_v are chosen so that the circles avoid the zeros.
 *The circle |z| = 1:* never touches the region: d_v ≤ 10^{-7}(1−|z_v|), so in the rescaled picture the circle is at distance ≥ 10^7·r/2 from every cell of 𝒞̄. Cells near the circle with d_y ≤ rd_Q are in ∂_b, they are targets only.
 *Solvability:* for μ-transport j = −μf the only condition is ∫(ρ−ρ') = 0 (div j = ρ−ρ' with |j| ≤ C|f|, j = 0 near the zeros of f). Inside a single cell, where f may vanish, the source is first moved to the annulus |ζ−z_v| ≈ s_v by w_v = χ_vG_v, with ψ if |F| ≥ c₁S_v on 2D_v, with μ if |f| ≥ c₁S_v/d_v on 2D_v (one of the two holds for every cell, (2.4)).
 *Uniformity:* if no c_*, ε₂ depending only on (Λ,R,r) existed, a sequence with ‖q_i‖ → 0 would have a limit for which a network with some c > 0 exists, and this network works for large i (f̂_i → f^∞ uniformly, finitely many circles). For fixed ‖q‖ > 0 f could vanish on curves, so ε₂ is really needed; it does not depend on F. **Correct.**

**3.5 The map.** For μ = Σμ_x with e_x = |μ_x|_*: |𝖡ω_i(z)| ≤ C|ω_i|_*(d_i/(d_i+|z−z_i|))² (principal value estimate with [ω]_{1/2} near D_i, ∫|ζ−z|^{-2} far away), so Σ_i|𝖡ω_i(z)| ≤ CΣ|ω_i|_*Φ_i(z): the FULL transform, real and imaginary part, converges absolutely at every z. The Hölder norm of 𝖡ω_i on another cell D_* needs only d_* ≤ C(d_i+|z−z_i|), which is the slow variation of d. So ω_j = μ_j(1+Σ𝖡ω_i) is a contraction in the ℓ¹-type space, and g_z−1 = 𝖡ω is ≤ Cκ everywhere. The reflection step uses |1−z̄_jz| ≥ |z−z_j| in the closed disc (weights of the reflected cells are ≤ 8^{1/6} times the old ones); uniqueness of the normalized solution gives |g| = 1 on the circle. All constants absolute. **Correct.**

**3.6 C¹ at Z.** Near z₀ ∈ Z d(z) ≥ c|z−z₀|, so all cells near z₀ have Φ_x(z₀) ≥ c', and Σ_{|z_x−z₀|<s}‖Y‖_{(x)} is the tail of a convergent series: μ, ψ → 0 at z₀. Then h = (conformal)∘(principal solution with small total norm τ(s)) near z₀, and Dh has a limit, a complex multiplication. c, s₀ depend on F, but only the existence of the limit is claimed; the bound C₆κ is uniform. **Correct.**

**3.7 Attempts to refute the statement.** First order in ‖q‖: F = F₀+εF₁, ΔF₁ = −q₁F₀, h = id+εV, φ = 1−εψ. The theorem says: there is W with ΔW = q₁F₀, W = ψF₀−∇F₀·V, |ψ|+|DV| ≤ C, C independent of F₀.
 (a) *Order-n zero.* F₀ = Re zⁿ, |q₁| ≤ 1: solving mode by mode, for the modes j ≤ n+1 with ∫₀^r and for j ≥ n+2 with ∫_r^1, gives |W| ≤ C (log n/n)|z|^{n+2}log(e/|z|); as |∇F₀| = n|z|^{n−1} and the cells have size ≈ |z|/n, ψ and V can be taken cell by cell with |ψ|+|DV| ≤ C(log n/n)|z|²log(e/|z|), uniformly in n. No obstruction, also for q₁ supported near 0 only; μ → 0 at the zero, as the theorem says (the NPS coefficient has constant modulus there).
 (b) *Radial solutions, F > 0:* U = const, φ = F/F(0). Trivial.
 (c) *A long line of critical zeros* (local form of Im T_N): F₀ = sin x sinh y, a_j = πj, source cos(kx)sgn(y)F₀. The solutions W with growth ≤ e^{|y|} and W(a_j) = 0 are explicit; on y = 0 they force V₂(x,0) = cos(kx)/(k(1+k)(2+k)). So |V| ≈ 1/(2k) is much larger than the cells, but |DV| ≤ ½ for all k, and ψ is bounded in every strip (`check4`). (A map with |V| ≤ C·(cell size) would need a growing mode e^{(1+k)|y|}; so a purely local construction of h fails here. The text does not claim it: V = 𝖢μ is non-local.)
 (d) *Linear programs* (`check3_*`, `results_LP.txt`): best t with |ψ|, |DV| ≤ t, for q₁ made bad by alternating maximisation over polynomials of degree 8–10, |q₁| ≤ 1. Ring with a gap (critical points at the N-th roots of unity except 1; it destroys the NPS map), N = 4, 8, 12, 16: t = 0.047, 0.037, 0.033, 0.032; with ψ = 0: 0.18, 0.25, 0.28, 0.31, growing like log N. Almost constant functions 1+(z/0.7)^N, N = 4, 8: 0.032, 0.037; with ψ = 0: 9 and 3.6·10⁴. Im T_N, double zeros, zeros of order up to 12, exponentials, double exponentials, gradients exp(cΣz^{2^j}): t ≤ 0.041 with ψ. No growth anywhere. This is what the theorem predicts, and it shows again that ψ is indispensable ((A1), (A4)).
 (e) *(A1), (A4)* concern ψ prescribed or ψ = 0. In the text ψ is used in Case 1 and in the cells of type P (F ≠ 0, ∇F possibly 0), i.e. exactly where μ cannot move a source. *(A3)* excludes solutions φ with |φ−1| ≤ C₀|λ| and (1+M|λ|)-bi-Lipschitz h; with C₀ from Theorem 1 and M = 2C₀ this only shows that the φ of Theorem 1 is not a solution in general. The flux argument for (A1) breaks for free φ, since ∫_{∂G}∂_n(ψF) is not controlled by |ψ| ≤ C when ψ varies at small scales near ∂G. No contradiction.
 (f) *Zeros accumulating at the circle, unbounded F:* every cell is compactly contained in 𝔻, all constants are per cell, no global quantity of F (growth, number of zeros) occurs in any estimate. Checked again in Lemma 5.2: the alternative "D(z_Q,ρ₁) ⊄ 𝔻" is the only place where the circle enters.

**3.8 Order of the constants (checked, no circle).** C₁ (interior estimates) → A(C₁) → C₂(C₁) → c₀(A,C₁,C₂) → C₃, c₁(C₁,C₂,c₀); N₀ numerical → C₈(C₁,c₀, Beurling), C₉ and c₂ numerical (Harnack, Green function of an exterior disc), C₁₀(C₈,N₀) → C₁₁(C₃,C₈,C₉,C₁₀,c₂,N₀) → Λ(C₁₁,C₃) → R(C₁₁,Λ) → r(C₁₁,C₈,N₀,Λ,R) → N_*(R,r), then ε₂, c_* (compactness, Λ,R,r) → ε₁ = min(¼,1/Λ,ε₂) → C_*, C₇, C₄ = 2C₇ → C₅. Independently κ₁, κ₂, κ₀, C₆ (Beurling transform). Last ε₀: 2CC₄‖q‖ ≤ ½, 4C²C₄²‖q‖ ≤ ½ (self-map and contraction of the ball of radius 2CC₄‖q‖), C₅ε₀ ≤ min(κ₀,½), C₀ε₀ ≤ ½. The maximal family of cells is chosen for each F, but all constants are uniform over all such families.

## 4. Does the theorem answer the question of the sheet?
The question as printed in the source (§7.1; v1: "a positive function φ, 0 < C^{-1}(ε) ≤ φ ≤ C(ε)", "C¹-smooth with controlled differential") is answered: yes, for ‖q‖ ≤ ε₀, with φ, U, h chosen after F, h: 𝔻 → 𝔻, h(0) = 0, C(‖q‖) = 1+C‖q‖, and without smoothness of q. The smallness of ‖q‖ is an assumption of the source (Section 3 there). The consequence named in the source (Theorems 1.4 and 3.2 without the double logarithm) follows at once, since the Jacobian of h is 1+O(‖q‖). The printed text recalls Lemma 3.4, where φ is the special solution of Lemma 3.3, constructed before F; for that reading the answer is no ((A1) of the sheet). Both answers have to be stated together. *Still open:* the "precise restatement" of the sheet (φ a positive SOLUTION, chosen after F), one-sided bounds for φ given before F, explicit constants. Theorem 1 says nothing on them; by (A3) its φ is not a solution in general.


## 5. Novelty and credit
Short search (29 December 2026: arXiv and web, four queries on bi-Lipschitz or C¹ versions of the factorization, on nodal sets of planar Schrödinger solutions, on bi-Lipschitz criteria for the Beltrami equation): no paper with this result was found; papers that use the factorization (Logunov–Malinnikova review; Landis conjecture paper, Invent. Math. 241 (2025)) use the quasiconformal version. Nearest results: Cai–Zhu–Zhuge (arXiv:2512.07297; one bi-Lipschitz map for all solutions if det A is constant; already on the sheet), and Mateu–Orobitg–Verdera, "Extra cancellation of even Calderón–Zygmund operators and quasiconformal mappings" (arXiv:0802.1185; bi-Lipschitz solutions for piecewise Hölder coefficients on finitely many C^{1+ε} domains), which should be mentioned next to Lemma 6.1. Quoted theorems checked: Beurling's projection theorem = Garnett–Marshall Theorem III.9.2, its square-root consequence = Corollary III.9.3; Astala–Iwaniec–Martin Theorem 15.0.7 = Schauder regularity C^{1,α}_loc for Beltrami systems with C^α coefficients. Credits in Section 11 of the target are fair as far as the published literature is concerned; its references to `../bilipschitz-factorization-3/` were not checked (I was told not to read that folder).
