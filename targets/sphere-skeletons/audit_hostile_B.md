STATUS: IN PROGRESS (2026-12-08 ~00:35 UTC). Hostile auditor B (with literature check) of `constructor_B.md` (second pass, N = 3).
Interim finding: no fatal error found so far; detailed checks of §§2–10 written below; numerics and literature being completed.

# Hostile audit B — sphere-skeletons (N069), second pass: N = 3

Curated by Paata Ivanisvili

Audited version: `targets/sphere-skeletons/constructor_B.md` with STATUS line "FINAL (2026-12-07 23:50 UTC)", and `code_B/`.
Context read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, `blind_statements_B.md`, `paper/sphere-skeletons/main.tex`
(Theorem crit, Lemma trap, Lemma limits, Lemma sym, Lemma arc, Remark rem:general, Conjecture P, Corollary cor:conditional,
Theorem small(c), Figure fig:six). Own code: `code_auditB/` (written from scratch; it does not import `code_B/`).

## 2. Detailed checks (line by line)

### Proposition 1 (gradient formula, all N) — VALID
* Chart gradient: round metric λ²|dz|², λ = 2/(1+|z|²), so ∇_S V = λ⁻²·2∂V/∂z̄ ✓. With q = conj(p′/p):
  conj R = q/(N − z̄q), conj R − z = (q(1+|z|²) − Nz)/(N − z̄q), 1 + z̄ conj R = N/(N − z̄q), hence
  N·T_z(f(z)) = q(1+|z|²) − Nz and 2∂V/∂z̄ = N T_z(f(z))/(1+|z|²) ✓ (recomputed).
* T_z(u) = (u − z)/(1 + z̄u) has matrix [[1, −z],[z̄, 1]] ∈ ℂ*·SU(2): a rotation, T_z(z) = 0, T_z′(z) = 1/(1+|z|²) > 0 ✓.
  Hence direction = arg T_z(f(z)), length (2/(1+|z|²))·((1+|z|²)²/4)·N|T_z f|/(1+|z|²) = (N/2)|T_z f| = (N/2)tan(d/2) ✓.
* d(x, f(x)) < π for x ∉ A: T_z(f(z)) = ∞ ⇔ 1 + z̄ f(z) = 0 ⇔ q = ∞ ⇔ z ∈ A ✓, so the shorter arc is unique.
* Second form: e(x→−y) = −e(x→y), tan(d(x,y)/2) = cot(d(x,−y)/2), −f = ι∘f = h ✓; h(z) = −1/R = z − Np/p′ ✓;
  h(∞) = e₁/N finite, so h(x) = x ⇔ x ∈ A ✓.
* Minor (no fix needed): the proof is written at finite points of a chart with ∞ ∉ A. Chart independence of h follows from the
  formula itself (for x ∉ A non-critical, X(x) determines h(x)), so h is rotation-equivariant and the formula holds at x = ∞ too.
* Independent check (`code_auditB/t1_formulas.py`): N = 3, 4, 5, 7, 1200 random (A, x): max relative error 7.0e−13 [numerical].

### §3: h for N = 3, Lemma 3.1, Proposition 2 — VALID
* h = (e₁z² − 2e₂z + 3e₃)/(3z² − 2e₁z + e₂) ✓ (recomputed: zp′ − 3p). No common root (a common root is a double root of p) ✓,
  deg h = 2 ✓, fixed points = zeros of p, h′ = 1 − N + N pp″/p′² = −2 at the zeros ✓.
* Lemma 3.1: three distinct fixed points of a degree-2 map exhaust the d + 1 = 3 fixed points, so ∞ is not fixed and
  deg(P − wQ) = 3, P − wQ = κ(w³ − 1); Q = −κw² + βw + γ, P = βw² + γw − κ ✓; P′ − wQ′ = Q + 3κw², so
  g′(ζ) = 1 + 3κζ²/Q(ζ) ✓ (Q(ζ) ≠ 0 since P, Q coprime); g′ = −2 at the three roots forces β = γ = 0 ✓.
* Proposition 2: multipliers are conjugation invariant ✓. (Remark for the record: a shorter proof is the Möbius covariance of
  h, see §5 Literature: h(z) is Laguerre's centre of mass of the zeros with respect to z, and for p = w³ − 1 one has
  h(w) = w − (w³ − 1)/w² = 1/w².)
* Independent check: 500 configurations × 20 points, max chordal |h(φ(w)) − φ(1/w²)| = 5.7e−14 [numerical].

### Proposition 2′ (potential in w-coordinates) — VALID
* Chordal distance |σM(w) − σM(a)| = 2|w − a|/√(Q(w)Q(a)), Q(w) = |αw+β|² + |γw+δ|² for M ∈ SL(2,ℂ) ✓ (recomputed).
* 2/Q = 2|M′|/(1+|M|²) ✓; λ_X(P) = 1/(−⟨X, p⟩) = (1 − |c|²)/|P − c|² ✓ (recomputed: |c|² = (x₀−1)/(x₀+1),
  |P − c|² = 2(x₀ − P·x)/(1+x₀)); hence Q_c(w) = −⟨X_c, n(w)⟩ ✓.
* Q_c(w) = (X₀−X₃)|w|² − 2Re(w̄(X₁+iX₂)) + (X₀+X₃) = A(|w − w_c|² + ρ²) using X₀² − |X|² = 1 ✓; (w_c, ρ) are the
  upper-half-space coordinates (boundary limit (X₁+iX₂)/(X₀−X₃) → w for X → n(w)) ✓.
* Independent checks: spread of U(φ(w)) − [log|w³−1| − (3/2)log Q_c(w)] within a configuration ≤ 5.4e−14; spherical
  derivative of φ vs (1−|c|²)/|P−c|²: relative error ≤ 1.0e−14 [numerical]. (c computed from the SL(2) matrix by my own
  formula X₀ = (|α|²+|γ|²+|β|²+|δ|²)/2, X₃ = (|β|²+|δ|²−|α|²−|γ|²)/2, X₁+iX₂ = −(ᾱβ+γ̄δ).)

### Moduli ≅ H³, D3h of order 12, walls, chamber Ch0 — VALID
* c = φ⁻¹(0_B) is rotation invariant, and φ₁⁻¹(0) = φ₂⁻¹(0) ⇒ φ₁φ₂⁻¹ fixes 0_B ⇒ rotation ✓; surjective ✓; the quotient map
  is a submersion ✓.
* Relabelling: φ′ = φ∘ψ, ψ ∈ S₃ = ⟨ωw, 1/w⟩ ✓; mirror image: φ′ = σ∘φ∘ρ, ρ = 1/w̄ fixes 1, ω, ω² ✓, c′ = ρ(c) ✓.
  All commute with h₀ ✓. I also checked U_{g(c)}∘g = U_c + const for g ∈ D3h (from Q_{g(c)}(g(w)) = |g′(w)|Q_c(w) and
  |g(w) − g(a)|² = |g′(w)||g′(a)||w − a|²), so g maps the w-picture of c onto that of g(c), with types preserved ✓.
* D3h = D₃ × ⟨1/w̄⟩; orientation-reversing elements: 1/w̄, ω/w̄, ω²/w̄ (the last two of order 6, no fixed circle) and the
  reflections w̄, ωw̄, ω²w̄. So exactly four mirrors: Π_C (C₀), Π_0, Π_60, Π_120 ✓. All pass through 0_B, D3h is the Coxeter group
  A₁ × A₂, 12 chambers permuted simply transitively ✓. Ch0 = {x₃ > 0, 0 < arg(x₁+ix₂) < π/3}; its walls are Π_C, Π_0, Π_60
  (Π_120 meets cl(Ch0) only along the axis) ✓. Meaning of walls ✓.

### Lemma 4.1 (critical points ⇔ geodesics; fold) — VALID
* (a) φ(w) critical ⇔ h(φ(w)) = ι(φ(w)) ⇔ h₀(w) = J_c(w) ⇔ c ∈ γ_w (h₀(w) ≠ w as w ∉ {1, ω, ω²}) ✓.
* (b) At a fixed point of f, |R(z)| = |z| so |R′(z)| = R^#(z) = h^#(z) (w ↦ −1/w is a rotation) ✓; conjugation by the isometry
  φ: (Ĉ_w, g_c) → S² gives h^#(φ(w)) = h₀^#₀(w)·λ_X(Q)/λ_X(P) ✓; for X(τ) = (e^{−τ}p + e^{τ}q)/√(−2⟨p,q⟩):
  ⟨X,X⟩ = −1, unit speed, λ_X(Q)/λ_X(P) = e^{2τ} ✓; h₀^#₀(w) = 2|w|(1+|w|²)/(1+|w|⁴) ✓.
* (c) from [paper, Thm crit(b)] ✓ (|R′| at a critical point is chart independent since it equals h^#).
* Independent checks: at c ∈ γ_w, |∇U(φ(w))| ≤ 5.4e−14; relative error of |R′| = h₀^#₀(w)e^{2τ} ≤ 5.2e−10; converse
  (h₀(w) = J_c(w) at all computed critical points of 300 random configurations) ≤ 1.1e−13 [numerical].

### Key Lemma 4.2 (c*(w) ∈ Ch0 ⇔ w ∈ S_0^in) — VALID
* Direction of the ball point of X(τ*) ∝ P + Q/h₀^#₀(w) ✓. Recomputed: (1+|w|²)V = (ρ(2e^{iθ} + e^{−2iθ}), −(ρ−1)³(ρ+1)/(2ρ)) ✓.
* ψ′(θ) = Re((2u−2)/(2u+1)) = (2 − 2cos 3θ)/|2u+1|² ✓; F(kπ/3) = 3e^{ikπ/3} (k even), e^{ikπ/3} (k odd) ✓ (for odd k,
  e^{−2iθ} = −e^{iθ}); the lift is nondecreasing, has degree 1 and fixes kπ/3, so it maps each (kπ/3, (k+1)π/3) onto itself ✓.
* Consequences: Σ0 = c*(S_0^in) (smooth image of a surface: null) ✓; every degenerate critical point of c ∈ Ch0 lies in S_0^in ✓.
* Independent check: 3000 random w, 0 mismatches [numerical].

### §5 Barrier Lemma 5.1 and Corollary 5.2 — VALID
* Lemma 5.1: D̄ in an open hemisphere ⇒ −x ∉ D̄ ⇒ h(x) ≠ −x ⇒ x not critical; g(t) = κ(cos t − 1) + (n·v)sin t < 0 on (0, π)
  if n·v ≤ 0 ✓. (Uses only Proposition 1.)
* h₀(K) ⊂ K for K = C₀, ℓ_0, ℓ_60, ℓ_120 ✓ (1/w² maps e^{iπ/3}ℝ̂ and e^{2iπ/3}ℝ̂ into themselves). Small sides for c ∈ Ch0 ✓.
* Crossing directions of the six rays: recomputed, all six correct. At 0 and ∞ the three inward cones intersect in the tangent
  cone of S_3; at −1, −ω² = e^{iπ/3}, −ω = e^{−iπ/3} the field points into S_3^in, S_1^in, S_4^in ✓ (h₀ maps these corner
  points to zeros, which lie on both circles, so the lemma applies to both circles).
* "At most once": the circles are not invariant, but every meeting is a strict crossing from the large to the small side, and the
  small side is forward-invariant ✓.
* Direct check via Prop. 2′: on C₀, Re(3w³/(w³−1)) = 3/2 and ∂_rΨ = 3/2 − 3(1−x)/(1+R²−2x) > 0 ⇔ R² > 1 ✓; on a mirror line
  the normal derivative of log|w³ − 1| vanishes (reflection symmetry) and −∂_nΨ = −3Re(n̄w_c)/D ✓.

### §6 Lemma 6.1 (exclusion) — VALID
* J_c maps the small cap D of a barrier into S² \ D̄ (−D ∩ D̄ = ∅ as κ > 0) ✓. arg h₀ = −2 arg: images of the sectors ✓.
  Small sides of the lines ✓. Each exclusion recomputed: S_1 (ℓ_60), S_3 (ℓ_0), S_4 (ℓ_120), and S_2: h₀(w) ∈ (0°, 120°)
  must avoid the closed small side [60°, 240°] of ℓ_60, so −2 arg w ∈ (−360°, −300°), i.e. 150° < arg w < 180° ✓.

### Lemma 6.2 (index counts) — VALID (presentation fix F5)
* Every listed down-set recomputed: boundary rays/arcs are crossed inwards (Cor. 5.2), corners at 0, ∞, −1, e^{±iπ/3} are
  handled by the corner statements of Cor. 5.2, 0 and ∞ are not critical, no critical points on the circles.
  Values: S_3^in: 1−1 = 0; S_2^in∪S_3^in: 1−2 ⇒ n(S_2^in) = −1; S_4^in∪S_3^in: 1−1 ⇒ 0; S_1^in∪S_2^in∪S_3^in: 1−2 ⇒ 0;
  S_5^in∪S_4^in∪S_3^in: 1−2 ⇒ −1; unit disc: 1−3 = −2 ⇒ n(S_0^in) = 0; sectors 0→∞ give n(S_j^out) = 0 (j = 1..5);
  sphere: 2−3 = −1 ⇒ n(S_0) = 1, n(S_0^out) = 1 ✓.
* Two presentation points (F5): (i) in the sector down-sets the zero ω can lie in the interior of D (e.g. S_1∪S_2∪S_3), which the
  formula 1 − #(zeros in D̄) already counts, but the text attaches discs only to zeros "on ∂D"; (ii) the indices of the zeros are
  those of the regularised field Y_A (sinks, index +1) [paper, Lemma Y]. Poincaré–Hopf/winding number for a piecewise smooth
  Jordan domain whose boundary the (regularised) field crosses strictly inwards, corners included, is standard.

### Theorem A — VALID WITH FIXES (F2: the meaning of M on Σ0)
* (i) For r ≠ S_0^in all critical points of every c ∈ Ch0 in r are nondegenerate (Key Lemma), none on ∂r (Cor. 5.2; 0, ∞ not
  critical), none accumulate at zeros (trapping discs uniform in c, as h in U = log|z − a_i| + h(z, A) is real-analytic in (z, A)).
  So N_r is locally constant on Ch0, including on Σ0 ✓; Ch0 is connected ✓.
* (ii) Reference: c on the axis at height s is the dipole a_k = e^{−s}ω^{k−1} ✓ (φ(w) = e^{−s}w); saddles at
  e^{−2s}e^{iπ(2k+1)/3}, |R′| = 2; maxima 0, ∞ ✓ [paper, dipoles with ρ* = r³]. Near c_ax exactly five critical points (F1 bound:
  at most five) ✓; the one near ∞ is alone in "out" and n(S_j^out) = 0 for j ≠ 0 forces S_0^out ✓; saddles forced into S_0^in,
  S_2^in, S_5^in by Lemma 6.1 ✓; the maximum near 0 cannot sit in S_2^in or S_5^in (index counts −1) ✓.
* (iii) ≤ 2 points in S_0^in, index sum 0 ⇒ ∅ or {max, saddle} ✓; types of m₀, s₂, s₅ constant ✓.
* (iv) D2 open (τ* and X_w(τ) continuous); fibres = (τ₀(w), τ*(w)) (geodesic convexity of Ch0, c*(w) ∈ Ch0) ✓; an open set
  with connected fibres and connected base is connected (the projection is open, fibres cannot split) ✓; Ω = Φ(D2) ✓; Ω open
  (nondegenerate maxima persist) ✓.
* Gap in wording (F2): "Ω := {c ∈ Ch0 : M = 2}" and "Conversely M = 2 gives m′ ∈ S_0^in" do not say whether a degenerate local
  maximum counts in M, which matters for "Ω ∩ Σ0 = ∅". It is true under either reading, by an argument not written: for c ∈ Σ0,
  S_0^in contains the degenerate point d and at most one other critical point x; x a maximum is excluded by (F1) (m₀, x, d);
  x a nondegenerate saddle is excluded because at c′ = X_{w_d}(τ*(w_d) + ε) ∈ Ch0 the points w_d (now a nondegenerate saddle,
  Lemma 4.1(c)), x(c′), s₂, s₅ would be four nondegenerate saddles, contradicting (F1) (at most 3N − 6 = 3); x degenerate is
  excluded by (F1). So S_0^in = {d}, ind(d) = n(S_0^in) = 0, and an isolated critical point of index 0 is not a local maximum.
  Fix: define M as the number of nondegenerate maxima, or add these three lines.

### §8 Tube Lemma 8.1 — VALID
* D′ forward invariant ✓; ascending separatrices of s leave D′ backwards and never return ✓; W = e_s ∩ D′ is a cross-cut ✓;
  the two components are forward invariant, each in one basin, contain their zero ✓; one descending separatrix into each ✓.
  (It uses that all critical points are isolated, true for N = 3.)

### Corollary 8.2 — VALID
* (a) The down-sets contain only s₂, resp. s₅ (Theorem A, Lemma 6.1) and exactly two zeros ✓.
* (b) M = 1 ⇒ all descending separatrices end at zeros ⇒ Morse–Smale; G = path ω—ω²—1; figure-eight ✓.
* (c) A down-set minus zeros is forward invariant and a trajectory from its interior never reaches its boundary, so
  δ(s₅) ⊂ int(S_3^in ∪ S_4^in ∪ S_5^in) ∪ {1, ω²}, δ(s₂) ⊂ int(S_2^in ∪ S_3^in) ∪ {ω, ω²}; the Jordan curve
  (C₀-arc from 1 to ω) ∪ δ(s₂) ∪ δ(s₅) bounds T0 ⊃ open sector (0°, 120°) of the disc ∋ s′ ✓; δ(s′) stays in T0 ✓.
* Table recomputed through the duals: {1, ω} triangle → theta; doubled edge → (3); loop at ω² enclosing no zero → B(ω²) bounded
  by a closed walk of length 1 + 1 + 2 = 4 → map (5); loop at 1 or ω → walks 3, 2, 1 → map (6) ✓. Loop interior ⊂ T0 has no
  zero ✓. Dumbbell: the zero-graph loop at the centre vertex separates the two leaves; here it encloses no zero ✓.

### Theorem 8.3 — VALID
* Every type of 𝒯₃ is realised by a Morse–Smale configuration off the walls (Morse–Smale is open, types locally constant), hence
  by one in Ch0 \ Σ0 after D3h; Corollary 8.2 then excludes the dumbbell. In fact no Morse–Smale configuration has the dumbbell
  type ✓.

### Theorem P3 (Conjecture P for N = 3) — VALID WITH FIXES (F3, wording)
* Step 1 ✓ (submersion is open; walls nowhere dense; D3h preserves nondegeneracy and saddle connections; Cor. 8.2(b),(c)).
* Step 2 (E closed in Ω) ✓: three cases (zero: trapping discs uniform in c; other saddle s_j: hyperbolicity + λ-lemma-type
  continuity, and δ(s_j) ends at a zero by Cor. 8.2(a); same saddle: c ∈ E).
* Step 3 ✓ with F3: the analytic splitting function of [paper, cor:conditional] is attached to a pair (b, σ) with σ a labelled
  ascending separatrix of s_k; near c, b can converge to s_k only through the separatrix it converges through at c (it enters a
  linearising box of s_k next to that branch), so "(b, s_k) connected ⇔ Δ = 0" is correct after this remark. At most two
  connected pairs at c (one per label b) ✓.
* Step 4 ✓: a nonempty open subset of Z(Δ₁) ∪ Z(Δ₂) contains an open subset of one Z(Δᵢ) (closed sets, Baire), so Δᵢ ≡ 0 on
  the connected B_c, B_c ⊂ E ✓. Ω connected (Theorem A) ⇒ V ∈ {∅, Ω} ✓.
* Step 5 ✓: at the dipole the ray-60° pieces are ascending (U increases towards the maxima 0 and ∞ along a critical-point-free
  segment), so the descending eigenline is across ℓ_60; endpoints {1, ω} (also directly from [paper, Thm families(a)]: G is the
  cycle) ✓; persistence near c_ax ✓.
* The Remark (E null, hence a.e. Morse–Smale directly) ✓. Measure: Σ0, walls, E null in H³; the quotient map Conf₃ → H³ is a
  submersion, so preimages of null sets are null ✓.

### §10: Statement B and the reduction — VALID WITH FIXES (F1, an overclaim of "equivalent")
* B is correctly tagged [open] ✓.
* B ⇒ Conjecture C ✓; Conjecture C ⇒ B on Ω \ E ✓; B ⇔ B′ (E = ∅) ✓ (B′ ⇒ B by local constancy on the connected Ω and
  Step 5; B ⇒ E = ∅ trivially).
* Overclaim (F1): the summary table (row 11) says "Statement B …, equivalently Conjecture C" and the STATUS line says "Statement B
  on all of Ω (equivalent to Conjecture C)". Only "B ⇒ C" and "C ⇔ (B on Ω \ E)" are proved. C does not obviously give B on E:
  at a point of E where the splitting function Δ has a zero without sign change (a tangential connection), the configurations on
  both sides can be theta, so C would hold while B fails at that point. Fix: replace "equivalently Conjecture C" by "B ⇔ B′ ⇒
  Conjecture C; Conjecture C is equivalent to B restricted to Ω \ E (the Morse–Smale part of Ω)".
* "Equivalent forms of theta" bullet [proved]: checked — degrees in maps (3), (5), (6) are (4, 2), (5, 1), (5, 1), so deg m′ = 3 ⇔
  theta; out is backward invariant with only m₀ in its closure, and descending separatrices stay in "in", so out ⊂ A(m₀) ✓.

### Proposition 10.1 (Statement B on the walls) — VALID
* Limit argument: nondegenerate critical points of c have unique continuations and every critical point of c_n accumulates at
  one of c, so c has exactly the five limits with the same types ✓. Barriers not containing c keep their small sides ✓.
  Restriction to the mirror circle: alternation of maxima/minima of U|L on each zero-free open arc, starting and ending with a
  maximum ✓.
* (a) 1/w̄ preserves sectors; s₂, s₅, s′ fixed ⇒ on C₀; strict concavity of Σ log|2 sin((θ−θ_j)/2)| on each arc ⇒ exactly one
  critical point per arc ⇒ s′, s₂, s₅ are those, m₀, m′ ∉ C₀; [paper, Lemma arc(i)] ⇒ theta ✓.
* (b) s₂ ∈ (−1, 0), m₀ ∈ (1, ∞), m′ ∈ (0, 1) (closures meet only at the zero 1) ✓; second case ⇒ five points on ℝ̂ \ {1} in
  the order m₀, s₂, then three on (0, 1) with pattern max–min–max ⇒ a saddle is a local maximum of U|L and the arc to the
  middle point is a saddle connection ✓; first case ⇒ δ(s′) = g(δ(s₅)) ends at {1, ω} ✓.
* (c) g(m₀) = m₀, g(m′) = m′, g(s′) = s′, g(s₂) = s₅ ✓; order m′, s′, m₀ on ray 60° forced by alternation (m′ is a maximum of
  U|L) ✓; so δ(s′) ends at {z, g(z)} ✓.
