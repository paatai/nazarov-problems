STATUS: FINAL (2026-12-08 01:00 UTC). Hostile audit B (with literature check) of `constructor_B.md` (FINAL 2026-12-07 23:50 UTC).
Verdict: no fatal error. Every [proved] claim is VALID or VALID WITH FIXES (Fix 1: "Statement B equivalent to Conjecture C" is
an overclaim; Fix 2: meaning of M on Σ0 in Theorem A; Fix 3: labelled separatrix in Theorem P3, Step 3). Statement B is correctly
[open]; no numerics are used in proofs. Literature: Propositions 1 and 2 are classical in substance (Laguerre's centre of mass
of the zeros, Bôcher 1904); the 3-or-5 count is known (Kidambi 1999); Theorem A, Theorem 8.3, Theorem P3 and Proposition 10.1
are new as far as we can tell. Independent numerics (8000 sampled configurations, each computed by two methods, and 22,500
symmetric configurations on the wall Π_60) agree with every claim and found no counterexample to Statement B.

# Hostile audit B — sphere-skeletons (N069), second pass: N = 3

Curated by Paata Ivanisvili

Audited version: `targets/sphere-skeletons/constructor_B.md` with STATUS line "FINAL (2026-12-07 23:50 UTC)", and `code_B/`.
Context read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, `blind_statements_B.md`, `paper/sphere-skeletons/main.tex`
(Theorem crit, Lemma trap, Lemma limits, Lemma sym, Lemma arc, Remark rem:general, Conjecture P, Corollary cor:conditional,
Theorem small(c), Figure fig:six). Own code: `code_auditB/` (written from scratch; it does not import `code_B/`).
Labels: "(F1)", "(F2)" are the constructor's labels for facts quoted from the paper ((F1): for N = 3 at most 5 critical points
and at most 2 that are degenerate or nondegenerate maxima, [paper, Remark rem:general(a)]; the same remark also gives at most
3N − 6 = 3 nondegenerate saddles, quoted below as "rem:general(a)"; (F2) = trapping discs, [paper, Lemma trap]). My required
fixes are called Fix 1, Fix 2, … (Section 5).

## 1. Verdict table

| Claim (constructor_B.md) | Verdict | Fix |
|---|---|---|
| Proposition 1 (gradient formula, all N) | VALID | Fix 6 (attribution); Fix 4 optional |
| Lemma 3.1 (degree-2 map with fixed points 1, ω, ω², multipliers −2, is 1/w²) | VALID | — |
| Proposition 2 (h = φ∘h₀∘φ⁻¹, h₀ = 1/w²) | VALID | Fix 6 (attribution) |
| Proposition 2′ (potential in w-coordinates) | VALID | — |
| Moduli ≅ H³; D3h of order 12; walls; chamber Ch0 | VALID | — |
| Lemma 4.1 (critical points ⇔ geodesics γ_w; the modulus of R′ is h₀^#(w)e^{2τ}; fold point c*(w)) | VALID | — |
| Key Lemma 4.2 (c*(w) ∈ Ch0 ⇔ w ∈ S_0^in) and Σ0 = c*(S_0^in) | VALID | — |
| Barrier Lemma 5.1, Corollary 5.2, Remark (direct check) | VALID | — |
| Lemma 6.1 (exclusion; 150° < arg s₂ < 180°) | VALID | — |
| Lemma 6.2 (index counts) | VALID | Fix 5 optional (presentation) |
| Theorem A (positions; Ω open, connected, nondegenerate, Ω ∩ Σ0 = ∅) | VALID WITH FIXES | Fix 2 |
| Tube Lemma 8.1 | VALID | — |
| Corollary 8.2 (δ(s₂), δ(s₅); M = 1 ⇒ figure-eight; table of M = 2 types) | VALID | — |
| Theorem 8.3 (𝒯₃ ⊆ {(1), (2), (3), (5), (6)}; dumbbell excluded) | VALID | — |
| Theorem P3 (Conjecture P for N = 3; a.e. configuration Morse–Smale) | VALID WITH FIXES | Fix 3 |
| §10 reduction: B ⇒ C, C ⇔ B on Ω \ E, B ⇔ B′, equivalent forms of theta | VALID WITH FIXES | Fix 1 |
| Statement B tagged [open] | correct | — |
| Proposition 10.1 (a), (b), (c) | VALID | — |
| §10 crossing criteria (lines, field lines, blow-up model line computation) | VALID | — |
| §11 numerics and all [numerical] items: not used in any proof | correct | — |

No fatal error was found. Fixes 1–3 are wording or completeness fixes (each is one to four sentences, given in Section 5);
none changes a statement that is used later.

## 2. Detailed checks (line by line)

### Proposition 1 (gradient formula, all N) — VALID
* Chart gradient: round metric λ²|dz|², λ = 2/(1+|z|²), so ∇_S V = λ⁻²·2∂V/∂z̄ ✓. With q = conj(p′/p):
  conj R = q/(N − z̄q), conj R − z = (q(1+|z|²) − Nz)/(N − z̄q), 1 + z̄ conj R = N/(N − z̄q), hence
  N·T_z(f(z)) = q(1+|z|²) − Nz and 2∂V/∂z̄ = N T_z(f(z))/(1+|z|²) ✓ (recomputed).
* T_z(u) = (u − z)/(1 + z̄u) has matrix [[1, −z],[z̄, 1]] ∈ ℂ*·SU(2): a rotation, T_z(z) = 0, T_z′(z) = 1/(1+|z|²) > 0 ✓.
  Direction = arg T_z(f(z)); length (2/(1+|z|²))·((1+|z|²)²/4)·N|T_z f|/(1+|z|²) = (N/2)|T_z f| = (N/2)tan(d/2) ✓.
* d(x, f(x)) < π for x ∉ A: T_z(f(z)) = ∞ ⇔ 1 + z̄ f(z) = 0 ⇔ q = ∞ ⇔ z ∈ A ✓, so the shorter arc is unique.
* Second form: e(x→−y) = −e(x→y), tan(d(x,y)/2) = cot(d(x,−y)/2), −f = ι∘f = h ✓; h(z) = −1/R = z − Np/p′ ✓;
  h(∞) finite, so h(x) = x ⇔ x ∈ A ✓. At a critical point the formula reads 0 = 0 (d = π).
* The proof is written at finite points of a chart with ∞ ∉ A; the point x = ∞ is covered by rotating (h is chart
  independent, see Fix 4). Not a gap.
* Independent check (`code_auditB/t1_formulas.py`): N = 3, 4, 5, 7, 1200 random (A, x): max relative error 7.0e−13 [numerical].

### §3: Lemma 3.1, Proposition 2 — VALID
* h = (e₁z² − 2e₂z + 3e₃)/(3z² − 2e₁z + e₂) (recomputed from zp′ − 3p). No common root of numerator and denominator (it would
  be a double root of p), deg h = 2, fixed points = zeros of p, h′ = 1 − N + Npp″/p′² = −2 at the zeros ✓.
* Lemma 3.1: three distinct fixed points of a degree-2 map are all d + 1 = 3 fixed points, so ∞ is not fixed and
  P − wQ = κ(w³ − 1); Q = −κw² + βw + γ, P = βw² + γw − κ ✓; P′ − wQ′ = Q + 3κw², so g′(ζ) = 1 + 3κζ²/Q(ζ) ✓ (Q(ζ) ≠ 0 since
  P, Q are coprime); g′ = −2 at the three roots gives Q(ζ) = −κζ² at three points, so β = γ = 0 ✓.
* Proposition 2: multipliers are conjugation invariant ✓. (A shorter proof is the Möbius covariance of h; see Section 4.)
* Independent check: 500 configurations × 20 points, max chordal |h(φ(w)) − φ(1/w²)| = 5.7e−14 [numerical].

### Proposition 2′ (potential in w-coordinates) — VALID
* Chordal distance |σM(w) − σM(a)| = 2|w − a|/√(Q(w)Q(a)), Q(w) = |αw+β|² + |γw+δ|² for M ∈ SL(2,ℂ) ✓ (recomputed).
* 2/Q = 2|M′|/(1+|M|²) ✓; λ_X(P) = 1/(−⟨X, p⟩) = (1 − |c|²)/|P − c|² ✓ (recomputed: |c|² = (x₀−1)/(x₀+1),
  |P − c|² = 2(x₀ − P·x)/(1+x₀)); hence Q_c(w) = −⟨X_c, n(w)⟩ ✓.
* Q_c(w) = (X₀−X₃)|w|² − 2Re(w̄(X₁+iX₂)) + (X₀+X₃) = A(|w − w_c|² + ρ²) using X₀² − |X|² = 1 ✓; (w_c, ρ) are the
  upper-half-space coordinates of c ✓.
* Independent checks: spread of U(φ(w)) − [log|w³−1| − (3/2)log Q_c(w)] within one configuration ≤ 5.4e−14; spherical
  derivative of φ against (1−|c|²)/|P−c|²: relative error ≤ 1.0e−14 [numerical]. (c computed from the SL(2) matrix by my own
  formula X₀ = (|α|²+|γ|²+|β|²+|δ|²)/2, X₃ = (|β|²+|δ|²−|α|²−|γ|²)/2, X₁+iX₂ = −(ᾱβ+γ̄δ).)

### Moduli ≅ H³, D3h of order 12, walls, chamber Ch0 — VALID
* c = φ⁻¹(0_B) is rotation invariant, and φ₁⁻¹(0) = φ₂⁻¹(0) ⇒ φ₁φ₂⁻¹ fixes 0_B ⇒ rotation ✓; surjective ✓; the quotient map
  is a submersion ✓.
* Relabelling: φ′ = φ∘ψ, ψ ∈ S₃ = ⟨ωw, 1/w⟩ ✓; mirror image: φ′ = σ∘φ∘ρ with ρ = 1/w̄ fixing 1, ω, ω² ✓. All commute with h₀ ✓.
  I also checked U_{g(c)}∘g = U_c + const for g ∈ D3h (from Q_{g(c)}(g(w)) = |g′(w)|Q_c(w) and |g(w) − g(a)|² =
  |g′(w)||g′(a)||w − a|²), so g maps the w-picture of c onto that of g(c), with types preserved ✓.
* D3h = D₃ × ⟨1/w̄⟩; orientation-reversing elements: 1/w̄, ω/w̄, ω²/w̄ (the last two have no fixed circle) and the reflections
  w̄, ωw̄, ω²w̄. So exactly four mirrors Π_C, Π_0, Π_60, Π_120 ✓, all through 0_B; the group is the Coxeter group A₁ × A₂ and
  permutes the 12 chambers simply transitively ✓. Ch0 = {x₃ > 0, 0 < arg(x₁+ix₂) < π/3}; its walls are Π_C, Π_0, Π_60
  (Π_120 meets cl(Ch0) only along the axis) ✓.

### Lemma 4.1 (critical points ⇔ geodesics; fold) — VALID
* (a) φ(w) critical ⇔ h(φ(w)) = ι(φ(w)) ⇔ h₀(w) = J_c(w) ⇔ c ∈ γ_w (h₀(w) ≠ w since w ∉ {1, ω, ω²}) ✓.
* (b) At a fixed point of f, |R(z)| = |z|, so |R′(z)| = R^#(z) = h^#(z) (w ↦ −1/w is a rotation) ✓; conjugating by the
  isometry φ: (Ĉ_w, g_c) → S² gives h^#(φ(w)) = h₀^#₀(w)·λ_X(Q)/λ_X(P) ✓; for X(τ) = (e^{−τ}p + e^{τ}q)/√(−2⟨p,q⟩):
  ⟨X,X⟩ = −1, unit speed, λ_X(Q)/λ_X(P) = e^{2τ} ✓; h₀^#₀(w) = 2|w|(1+|w|²)/(1+|w|⁴) ✓.
* (c) from [paper, Thm crit(b)] ✓ (|R′| at a critical point is chart independent since it equals h^#).
* Independent checks: at c ∈ γ_w, |∇U(φ(w))| ≤ 5.4e−14; relative error of |R′| = h₀^#₀(w)e^{2τ} ≤ 5.2e−10; converse
  (h₀(w) = J_c(w) at all critical points of 300 random configurations) ≤ 1.1e−13 [numerical].

### Key Lemma 4.2 (c*(w) ∈ Ch0 ⇔ w ∈ S_0^in) — VALID
* The ball point of X(τ*) has direction P + Q/h₀^#₀(w) ✓. Recomputed: (1+|w|²)V = (ρ(2e^{iθ} + e^{−2iθ}), −(ρ−1)³(ρ+1)/(2ρ)) ✓
  (ρ = |w| here); the vertical component is > 0 ⇔ ρ < 1 ✓.
* ψ′(θ) = Re((2u−2)/(2u+1)) = (2 − 2cos 3θ)/|2u+1|² ≥ 0 ✓; F(kπ/3) = 3e^{ikπ/3} (k even), e^{ikπ/3} (k odd) ✓; the lift is
  nondecreasing, of degree 1 and fixes kπ/3, so it maps each (kπ/3, (k+1)π/3) onto itself ✓.
* Consequences: Σ0 = c*(S_0^in) (smooth image of a surface: null) ✓; every degenerate critical point of c ∈ Ch0 lies in
  S_0^in ✓; 0 and ∞ are never critical for c ∈ Ch0 (γ_0 = γ_∞ is the axis) ✓.
* Independent check: 3000 random w, 0 mismatches [numerical].

### §5 Barrier Lemma 5.1 and Corollary 5.2 — VALID
* Lemma 5.1: D̄ in an open hemisphere ⇒ −x ∉ D̄ ⇒ h(x) ≠ −x ⇒ x not critical; g(t) = κ(cos t − 1) + (n·v)sin t < 0 on (0, π)
  when n·v ≤ 0 ✓. Uses only Proposition 1.
* h₀(K) ⊂ K for K = C₀, ℓ_0, ℓ_60, ℓ_120 ✓. Small sides for c ∈ Ch0 ✓.
* Crossing directions of the six rays recomputed, all correct. At 0 and ∞ the three inward cones intersect in the tangent
  cone of S_3; at −1, −ω² = e^{iπ/3}, −ω = e^{−iπ/3} the field points into S_3^in, S_1^in, S_4^in ✓ (h₀ maps these corners to
  zeros, which lie on both circles, so the lemma applies to both circles).
* "At most once": every meeting is a strict crossing from the large to the small side, and the small side is forward
  invariant ✓.
* Direct check via Proposition 2′: on C₀, Re(3w³/(w³−1)) = 3/2 and ∂_rΨ = 3/2 − 3(1−x)/(1+R²−2x) > 0 ⇔ R² > 1 ✓; on a mirror
  line the normal derivative of log|w³ − 1| vanishes and −∂_nΨ = −3Re(n̄w_c)/D ✓.

### §6 Lemma 6.1 (exclusion) — VALID
* J_c maps the small cap D of a barrier into S² \ D̄ (−D ∩ D̄ = ∅ as κ > 0) ✓. arg h₀ = −2 arg ✓. Each exclusion recomputed:
  S_1 (ℓ_60), S_3 (ℓ_0), S_4 (ℓ_120), and in S_2: h₀(w) ∈ (0°, 120°) must avoid the closed small side [60°, 240°] of ℓ_60,
  so −2 arg w ∈ (−360°, −300°), i.e. 150° < arg w < 180° ✓.

### Lemma 6.2 (index counts) — VALID
* Every listed down-set recomputed: boundary rays/arcs are crossed inwards (Cor. 5.2), corners at 0, ∞, −1, e^{±iπ/3} are
  handled by the corner statements of Cor. 5.2, 0 and ∞ are not critical, no critical points on the circles.
  Values: S_3^in: 1−1 = 0; S_2^in ∪ S_3^in: 1−2 ⇒ n(S_2^in) = −1; S_4^in ∪ S_3^in: 1−1 ⇒ 0; S_1^in ∪ S_2^in ∪ S_3^in: 1−2 ⇒ 0;
  S_5^in ∪ S_4^in ∪ S_3^in: 1−2 ⇒ −1; unit disc: 1−3 ⇒ n(S_0^in) = 0; sectors from 0 to ∞ give n(S_j^out) = 0 (j = 1..5);
  sphere: 2−3 = −1 ⇒ n(S_0) = 1, n(S_0^out) = 1 ✓.
* Presentation (Fix 5, optional): in the full-sector down-sets a zero can lie in the interior of D (ω in S_1 ∪ S_2 ∪ S_3); the
  formula n(D) = 1 − #(zeros in D̄) counts it correctly, but the text only mentions discs attached at zeros on ∂D.

### Theorem A — VALID WITH FIXES (Fix 2)
* (i) For r ≠ S_0^in, every critical point in r of every c ∈ Ch0 is nondegenerate (Key Lemma), none lies on ∂r (Cor. 5.2;
  0, ∞ not critical), none accumulates at a zero ((F2), uniformly in c). So N_r is locally constant on Ch0, including at
  points of Σ0 ✓; Ch0 is connected ✓.
* (ii) c on the axis at height s is the dipole a_k = e^{−s}ω^{k−1} ✓; saddles at radius e^{−2s} on the rays 60°, 180°,
  300°, |R′| = 2; maxima 0, ∞ ✓ [paper, dipoles]. Near c_ax exactly five critical points ✓; the one near ∞ is alone in out,
  and n(S_j^out) = 0 for j ≠ 0 forces S_0^out ✓; the saddles are forced into S_0^in, S_2^in, S_5^in by Lemma 6.1 ✓; the
  maximum near 0 cannot sit in S_2^in or S_5^in (count −1) ✓.
* (iii) ≤ 2 points in S_0^in, index sum 0 ⇒ ∅ or {max, saddle} ✓; types of m₀, s₂, s₅ constant ✓.
* (iv) The fibre of D2 over w is (τ₀(w), τ*(w)) (geodesic convexity of Ch0, c*(w) ∈ Ch0) ✓; D2 is open with connected fibres
  over the connected S_0^in, hence connected ✓; Ω = Φ(D2) ✓; Ω is open because nondegenerate maxima persist ✓. The first
  sentence of (iv) (a nondegenerate maximum in S_0^in excludes degenerate points by (F1)) is correct ✓.
* Gap in wording (Fix 2): "Ω := {c ∈ Ch0 : M = 2}", "Ω ∩ Σ0 = ∅" and "Conversely M = 2 gives m′ ∈ S_0^in" (proved by (iii)
  only for c ∉ Σ0) leave open whether a degenerate local maximum on Σ0 counts in M. The statement is true under either
  reading by an argument that is not written: for c ∈ Σ0, S_0^in contains the degenerate point d = φ(w_d) and at most one
  other critical point x. A maximum x, or a degenerate x, is excluded by (F1) (with m₀ and d that would be three points that
  are degenerate or maxima). A nondegenerate saddle x is excluded too: at c′ = X_{w_d}(τ*(w_d) + ε) ∈ Ch0 (ε small) the point
  w_d is a nondegenerate saddle (Lemma 4.1(b),(c)), so w_d, x(c′), s₂, s₅ would be four nondegenerate saddles, against
  rem:general(a) (equivalently: with m₀ the index sum would be −3, not 2 − N = −1).
  So S_0^in = {d}, ind(d) = n(S_0^in) = 0, and an isolated critical point of index 0 is not a local maximum; M = 1 on Σ0.

### §8 Tube Lemma 8.1 — VALID
* D′ forward invariant ✓; ascending separatrices of s leave D′ backwards and never return ✓; W = e_s ∩ D′ is a cross-cut ✓;
  the two components are forward invariant, each in one basin and containing its zero ✓; one descending separatrix into each ✓.

### Corollary 8.2 — VALID
* (a) The down-sets contain only s₂, resp. s₅ (Theorem A, Lemma 6.1) and exactly two zeros ✓.
* (b) M = 1 ⇒ all descending separatrices end at zeros ⇒ Morse–Smale; G = path ω—ω²—1; figure-eight ✓.
* (c) δ(s₅) ⊂ int(S_3^in ∪ S_4^in ∪ S_5^in) ∪ {1, ω²} and δ(s₂) ⊂ int(S_2^in ∪ S_3^in) ∪ {ω, ω²}; distinct trajectories do not
  meet, so (C₀-arc from 1 through e^{iπ/3} to ω) ∪ δ(s₂) ∪ δ(s₅) is a Jordan curve; the complementary component T0 adjacent to
  that arc contains the open sector (0°, 120°) of the disc, hence s′ ✓; δ(s′) cannot cross δ(s₂), δ(s₅) (c ∉ E) or C₀
  outwards, so δ(s′) ⊂ T0 and ends at zeros on ∂T0 ✓.
* Table recomputed through the duals: {1, ω} → theta; {1, ω²}, {ω, ω²} (doubled edge) → (3); {ω², ω²} (loop at ω², enclosing no
  zero) → (5); {1, 1}, {ω, ω} → (6) ✓. Dumbbell: needs a zero-graph loop at the middle vertex separating the two leaves; the
  loop of δ(s′) lies in T0 and encloses no zero ✓.

### Theorem 8.3 — VALID
* Every type of positive probability is realised by a Morse–Smale configuration off the walls (Morse–Smale is open, types are
  locally constant), hence after D3h by one in Ch0 \ Σ0; Corollary 8.2 gives the list and excludes the dumbbell ✓.

### Theorem P3 (Conjecture P for N = 3) — VALID WITH FIXES (Fix 3)
* Step 1 ✓ (the submersion is open; walls nowhere dense; D3h preserves nondegeneracy and saddle connections; Cor. 8.2(b),(c)).
* Step 2 (E closed in Ω) ✓: the three cases (zero: trapping discs uniform in c; another saddle s_j: hyperbolicity, and δ(s_j)
  ends at a zero by Cor. 8.2(a); the same saddle: c ∈ E).
* Step 3 ✓ after Fix 3: the analytic splitting function of [paper, cor:conditional] belongs to a pair (b, σ) with σ one of
  the two ascending separatrices of s_k. Near c, b(c′) can converge to s_k only along the continuation of the separatrix σ along
  which b(c) converges at c (it enters a linearising neighbourhood of s_k next to σ; otherwise it leaves along a branch of
  δ(s_k) and is trapped at a zero). With this sentence, "(b, s_k) connected at c′ ⇔ Δ(c′) = 0" is correct.
* Step 4 ✓: a nonempty open subset of Z(Δ₁) ∪ Z(Δ₂) contains an open subset of one Z(Δᵢ) (closed sets, Baire), so Δᵢ ≡ 0 on
  the connected B_c and B_c ⊂ E ✓. Ω connected (Theorem A) ⇒ V ∈ {∅, Ω} ✓.
* Step 5 ✓: a descending separatrix along ray 60° cannot leave the disc (C₀ is crossed only inwards) and cannot converge to the
  maximum 0, so the descending eigenline is across ℓ_60; the case "both at ω²" makes G three disjoint loops by the 3-fold
  symmetry, but G is connected ✓ (also [paper, Thm families(a)]); persistence near c_ax ✓.
* Remark (E null, hence a.e. Morse–Smale) ✓. Measure: Σ0, walls, E are null in H³ and the quotient map is a submersion ✓.

### §10: Statement B and the reduction — VALID WITH FIXES (Fix 1)
* Statement B is correctly tagged [open] ✓.
* B ⇒ Conjecture C ✓; Conjecture C ⇒ B on Ω \ E ✓ (open non-theta set would have positive probability); B ⇔ B′ ✓ (B′ ⇒ B by
  local constancy on the connected Ω and Step 5; B ⇒ E = ∅ by definition).
* Overclaim (Fix 1): row 11 of the summary table says "Statement B …, equivalently Conjecture C", and the STATUS line says
  "Statement B on all of Ω (equivalent to Conjecture C)". What is proved is B ⇔ B′ ⇒ C and C ⇔ (B on Ω \ E). C does not give B
  at points of E: at a point where a splitting function has a zero without sign change (a tangential connection), the
  configurations on both sides can be theta, so C can hold while B fails there.
* "Equivalent forms of theta" bullet ✓: the degrees of m′ in maps (3), (5), (6) are 2, 1, 1 (and 3 in theta); out is backward
  invariant with only m₀ in it, so out ⊂ A(m₀) ✓.
* The bullet "Structure at the fold" and the "Observed refinement" are tagged [numerical] and are not used ✓.

### Proposition 10.1 (Statement B on the walls) — VALID
* Limit argument: nondegenerate critical points of c have unique continuations and every critical point of c_n accumulates
  at one of c, so c has exactly the five limits, with the same types ✓. Barriers not containing c keep their small sides ✓.
  On a mirror circle L, maxima and minima of U|L alternate on each zero-free open arc, starting and ending with a maximum ✓.
* (a) 1/w̄ preserves sectors; s₂, s₅, s′ are fixed, hence on C₀; strict concavity of Σ log|2 sin((θ−θ_j)/2)| on each arc ⇒
  exactly one critical point per arc ⇒ m₀, m′ ∉ C₀; [paper, Lemma arc(i)] ⇒ theta ✓.
* (b) s₂ ∈ (−1, 0), m₀ ∈ (1, ∞), m′ ∈ (0, 1) ✓; in the second case five points on ℝ̂ \ {1} in the order m₀, s₂, then three on
  (0, 1) with pattern max–min–max, so a saddle is a local maximum of U|L and its separatrix along L reaches the saddle in
  fourth position: a saddle connection ✓; in the first case δ(s′) = g(δ(s₅)) ends at {1, ω} ✓.
* (c) g(m₀) = m₀, g(m′) = m′, g(s′) = s′, g(s₂) = s₅ ✓; on L \ {ω²} no critical point lies on the ray at 240° (0, ∞ are not
  critical), so the order along L is (m′, s′ in some order), m₀, and alternation forces m′, s′, m₀ ✓; δ(s′) ends at {z, g(z)} ✓.

### §10 crossing criteria — VALID
* Lines: ∂_{e^{iθ}}U = 3[Re(e^{iθ}w²/(w³−1)) − κ_L/Q_c(w)] with ∂_{e^{iθ}}Q_c = 2κ_L constant on L, so the flow crosses in the
  direction e^{iθ} ⇔ κ_L > Q_c(w)Re(e^{iθ}w²/(w³−1)) ✓. Field lines arg(w³−1) = const: the planar part is tangent and the
  normal part of the descending field is a positive multiple of the normal part of (w − w_c) ✓. Blow-up model: −∇F =
  3(ū² + u + κ̄), normal component q² + (r − r² + α) on {p = r} ✓; the passage from the model to Ω is correctly marked unproved.

## 3. Independent numerics (evidence only; not used in any verdict above)

Code in `code_auditB/` (single-threaded numpy/scipy/mpmath, written independently of `code_B/`).
* `t1_formulas.py`: Propositions 1, 2, 2′, the visual-metric factor, Lemma 4.1(a),(b) and its converse, Key Lemma 4.2; results
  quoted in Section 2.
* `t2_theoremA.py` (original sphere coordinates; critical points from a degree-5 polynomial in a random chart, three charts):
  normalises each sample to Ch0 and tests Theorem A, Lemma 6.1, Corollary 8.2(a) and the δ(s′) endpoints.
  - uniform, 4000 samples: M = 1: 3821, M = 2: 179; no failure; δ(s′) = {1, ω} in all 179.
  - samples in Ω drawn through D2 (w area-uniform in S_0^in, τ ∈ (τ₀(w), τ*(w)) weighted towards both ends, i.e. towards the
    fold Σ0 and towards ∂Ch0), 2000 samples: all M = 2; no failure; δ(s′) = {1, ω} in all 2000.
  - clustered (two points moved towards the first, scale factor 10^U(−2, −0.3)), 2000 samples: 12 "region" and 2 "δ(s₅)"
    flags. All 14 are artefacts of this solver (fixed tolerances 2e−4 at cluster scales down to about 1e−3, and missed roots);
    see the w-plane recomputation of the same samples below.
* `t3_wplane.py` (same samples, replayed random stream): everything recomputed in the normalised w-plane with
  U_c(w) = log|w³−1| − (3/2)log(|w − w_c|² + ρ²). Critical points are the fixed points of Φ(w) = conj(N(w)/D(w)),
  N = w̄_c − (|w_c|²+ρ²)w², D = 1 − w_c w² (this is h₀(w) = J_c(w), J_c(w) = w_c − ρ²/conj(w − w_c)), found among the roots of the
  degree-5 polynomial (w − w_c)(D² − w̄_c N²) + ρ²N² in 50-digit arithmetic and Newton-polished (residuals < 1e−30); types from
  the exact Hessian; separatrices integrated in the plane (DOP853, rtol 1e−11) with zero tolerance 1e−3 and saddle tolerance
  min(1e−6, 1e−3·distance).
  - clustered, 2000 samples (ρ down to 1.4e−3): M = 1: 1985, M = 2: 15, exactly 3 or 5 critical points, no failure of
    Theorem A, Lemma 6.1 or Corollary 8.2(a); δ(s′) = {1, ω} in all 15. With a looser saddle tolerance (0.2 × distance) nine
    samples flagged δ(s₅); all have w_c nearly real (c near Π_0), and `t3b_trace.py` shows the branch of δ(s₅) towards ω²
    passing within 1e−2 to 1e−1 of s₂ and then ending at ω², as expected near Π_0 (on Π_0 with M = 1, δ(s₅) runs along the real
    axis into s₂).
  - uniform, 4000 samples: identical M-split (3821/179), no failure, δ(s′) = {1, ω} in all 179.
  - samples in Ω, 2000 (run with the integrator's step cap floored at 2e−3; the cap 0.1 × distance made near-fold samples
    very slow): all with exactly five critical points in the regions of Theorem A, δ(s₂) = {ω, ω²}, δ(s₅) = {1, ω²}, and
    δ(s′) = {1, ω} in all 2000. One sample was flagged by my absolute degeneracy threshold (|det Hess| < 1e−25): it is m₀ at
    w ≈ 5343 + 7028i, where the w-chart shrinks lengths; the scale-free ratio det/|H|² there is 0.5 (isotropic maximum).
* `t4_wall60.py`: the wall Π_60 (Proposition 10.1(c), the only wall where the alternative theta / map (5) is not decided):
  w_c = t e^{iπ/3}, t² + ρ² > 1. Coarse grid 60 × 60 (t ∈ [0.01, 30], ρ ∈ [0.005, 30]): 147 points with five critical points,
  all in t < 0.26, 1.0 < ρ < 4.42; order m′, s′, m₀ on the ray at 60° in all; δ(s′) = {1, ω} (theta) in all 147, never
  {ω², ω²}. Fine geometric grid 150 × 150 of t ∈ [1e−4, 0.3], ρ ∈ [1, 4.6]: 17678 points with five critical points (4822 with
  three, none with another count); order m′, s′, m₀ on the ray in all; δ(s′) = {1, ω} in all 17678, never {ω², ω²}. So no
  numerical sign of map (5) on Π_60, where Proposition 10.1(c) leaves it open.

## 4. Literature

Searches: the polar derivative / Laguerre literature (Marden, *Geometry of polynomials*, §13; Prasolov, *Polynomials*,
Thm 1.1.6; Aziz, Bull. Austral. Math. Soc. 33 (1986)); Bôcher, "A problem in statics and its relation to certain algebraic
invariants", Proc. Amer. Acad. Arts Sci. 40 (1904), and Walsh's work on Jacobians of binary forms (Trans. AMS 22 (1921));
relaxed Newton maps (including an unrefereed 2026 preprint on the relaxed Newton family and work on attracting cycles of the
relaxed Newton method); point vortices on the sphere (Kidambi, PhD thesis 1999; Kidambi–Newton, Physica D 116 (1998) and 140
(2000)); anti-holomorphic dynamics for critical points (Khavinson–Neumann 2006; Luce–Sète–Liesen 2015; Bergweiler–Eremenko,
"Green's function and anti-holomorphic dynamics on a torus", Proc. AMS 144 (2016), building on Lin–Wang, Ann. Math. 2010).

| Claim | Status | Comment |
|---|---|---|
| Proposition 1 (gradient formula) | known in substance | h(z) = z − Np/p′ is Laguerre's centre of mass of the zeros with respect to z, and D_y p(z) = 0 ⇔ y = h(z) (polar derivative). Bôcher (1904), Theorems I–II: for particles on the sphere with total mass zero, the spherical field is the stereographic image of the plane field, intensity multiplied by (1 + r²)/2. Putting mass −N at −x (radial at x, so it does not change ∇_S U(x)), projecting from −x, and using that the plane field at 0 of unit masses at b_i equals that of mass N at the harmonic mean N/Σb_i⁻¹ (Laguerre's centroid) gives Proposition 1 in a few lines. Proofs of Laguerre's theorem through spherical force fields are classical (see the references in Aziz 1986). No explicit statement of the cot formula was found. |
| Proposition 2 (conjugacy to 1/w²) | known in substance | Laguerre's centroid is Möbius covariant (Prasolov defines it through a Möbius map sending z to ∞ and shows independence of the choice); any three points are Möbius equivalent to 1, ω, ω², and there h(w) = w − (w³ − 1)/w² = 1/w². Lemma 3.1 is the uniqueness part of the multiplier description of quadratic rational maps. Not found stated for the N-relaxed Newton map of a cubic. |
| Moduli ≅ H³, D3h chamber, Proposition 2′ | standard tools | conformal barycentre / visual metric; new in this application. |
| 3 or 5 critical points for N = 3 | known | Kidambi 1999 (stagnation points of three identical vortices on the sphere; the paper cites it); torus analogue: Lin–Wang, Bergweiler–Eremenko. |
| Lemma 4.1, Key Lemma 4.2, fold surface Σ0, Theorem A | new as far as we can tell | not found. |
| Barrier lemma, Corollary 5.2, Lemmas 6.1–6.2 | new as far as we can tell (elementary) | close in spirit to Laguerre's theorem on circular regions. |
| Theorem 8.3 (dumbbell excluded), Theorem P3 (Lemma P for N = 3), reduction to Statement B, Proposition 10.1 | new as far as we can tell | Kidambi–Newton classify streamline topologies, i.e. level sets of the same function U, not the gradient skeleton; no classification of gravitational-allocation skeletons for N = 3 was found. |

## 5. Required fixes

* **Fix 1 (§0 row 11 and STATUS line; required).** Replace "Statement B …, equivalently Conjecture C" and "(equivalent to
  Conjecture C)" by: "Statement B ⇔ B′ (no saddle connection on Ω) ⇒ Conjecture C; Conjecture C ⇔ Statement B on Ω \ E".
* **Fix 2 (Theorem A; required).** Either define M as the number of nondegenerate local maxima, or add after (iv): "For
  c ∈ Σ0, S_0^in contains only the degenerate point d: a second point that is a maximum or degenerate contradicts (F1); a
  nondegenerate saddle x is impossible because at c′ = X_{w_d}(τ*(w_d) + ε) the points w_d, x, s₂, s₅ would be four
  nondegenerate saddles (at most 3 by [paper, Remark rem:general(a)]; also the index sum would be −3 ≠ −1). Hence
  ind(d) = n(S_0^in) = 0, d is not a local maximum, and M = 1 on Σ0."
* **Fix 3 (Theorem P3, Step 3; required).** Attach Δ to the pair (b, σ) with σ the ascending separatrix of s_k along which b
  converges at c, and add: "for c′ near c, b(c′) can converge to s_k only along the continuation of σ, because it enters a
  linearising neighbourhood of s_k next to σ and otherwise leaves along a branch of δ(s_k), which ends at a zero
  (Corollary 8.2(a))."
* **Fix 4 (Proposition 1; optional).** Add: "the point x = ∞ is covered by rotating the chart; h is chart independent, being
  determined by X for non-critical x (or by Möbius covariance of Laguerre's centroid)."
* **Fix 5 (Lemma 6.2; optional).** Say that zeros in the interior of a down-set are sinks of the regularised field Y_A of
  index +1, so n(D) = 1 − #(zeros in D̄) also when a zero is interior (full-sector down-sets).
* **Fix 6 (attribution; required for any write-up).** Identify h as Laguerre's centre of mass of the zeros with respect to z
  (polar derivative), cite Laguerre/Marden and Bôcher (1904) for Proposition 1, and say that Proposition 2 is a direct
  consequence of the Möbius covariance of Laguerre's centroid; the name "relaxed Newton map" may be kept as a second name.
